"""Where in a text the author scores are won and lost.

Two views, for each author profile:
  * sentence occlusion: logit P(author | chunk) minus logit P(author | chunk without the sentence), with
    the full stacked model (all components). A negative value means the sentence pulls its chunk away
    from the author; removing it would raise the score.
  * word contributions: for the two linear classifiers (character 2-4-grams, and character 3-5-grams of
    the distorted text), coefficient x tf-idf value of each n-gram, spread over the characters it covers
    and summed per word. The words of a chunk sum to the n-gram block's share of the classifier logits.

python -m clayvaluator attribute PAPER [--model dev|sealed] [--root R] [--json F] [--md F] [--profile claypool]
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import numpy as np

from .data import chunk_record
from .features import _ALPHA_RE, dvma_keep, norm_typo, parse_document
from .ingest import load_document
from .score import NAMES, WEIGHTS, Evaluator

_WS = re.compile(r"\s\s+")  # the char analyzer of scikit-learn collapses runs of white space the same way
META = dict(doc_id="query", group="query", work_id="query", year=2026, source="")


def _logit(p):
    p = np.clip(np.asarray(p, dtype=float), 1e-6, 1 - 1e-6)
    return np.log(p / (1 - p))


def _ablate(ch: dict, j: int) -> dict:
    s = ch["sents"][j]
    paras = [[x for x in p if x is not s] for p in ch["paragraphs"]]
    paras = [p for p in paras if p]
    return dict(sents=ch["sents"][:j] + ch["sents"][j + 1:], raw=" ".join(" ".join(x["text"] for x in p) for p in paras),
                n_words=ch["n_words"] - s["n"], locs=ch["locs"][:j] + ch["locs"][j + 1:], sec_types=ch["sec_types"],
                paragraphs=paras)


def _embed(chunks, key, cache):
    """embed.embed_chunks with a cache of window vectors: occluded chunks share most of their windows."""
    from .embed import get_model, windows
    wins = [windows(ch["sents"]) for ch in chunks]
    new = sorted({w for ws in wins for w in ws if w not in cache})
    if new:
        E = get_model(key).encode(new, batch_size=64, normalize_embeddings=True, show_progress_bar=False,
                                  convert_to_numpy=True)
        cache.update(zip(new, E))
    out = []
    for ws in wins:
        v = np.mean([cache[w] for w in ws], axis=0)
        out.append(v / (np.linalg.norm(v) or 1.0))
    return np.vstack(out).astype(np.float32)


def _probs(ev: Evaluator, chunks, caches):
    recs = [chunk_record(ch, META, i) for i, ch in enumerate(chunks)]
    fz = ev.M["featurizer"]
    for key in getattr(fz, "emb_keys", []):
        for r, e in zip(recs, _embed(chunks, key, caches.setdefault(key, {}))):
            r[f"emb_{key}"] = e
    mats = fz.transform(recs)
    return {p: np.asarray(ev.M["stackers"][p].predict(pm.components(mats))) for p, pm in ev.M["profiles"].items()}


def _char_contrib(vec, coef, text):
    """Per-character share of the n-gram block in a linear classifier's logit for one chunk text."""
    x = vec.transform([text])
    val = dict(zip(x.indices.tolist(), (x.data * coef[x.indices]).tolist()))
    lo, hi = vec.ngram_range
    vocab, occ = vec.vocabulary_, {}
    for n in range(lo, hi + 1):
        for i in range(len(text) - n + 1):
            f = vocab.get(text[i:i + n])
            if f is not None and f in val:
                occ.setdefault(f, []).append((i, n))
    out = np.zeros(len(text))
    for f, places in occ.items():
        share = val[f] / len(places)
        for i, n in places:
            out[i:i + n] += share / n
    return out


def _word_contrib(ev: Evaluator, ch: dict, profiles):
    """For each sentence of a chunk: [(word, {profile: contribution})], clf plus clfdv n-gram blocks."""
    keep = dvma_keep()
    plain = [_WS.sub(" ", norm_typo(s["text"])).strip() for s in ch["sents"]]
    chars = " ".join(re.sub(r"\d", "#", t) for t in plain)
    dv = " ".join(re.sub(r"\d", "#", _ALPHA_RE.sub(lambda m: m.group(0) if m.group(0).lower() in keep
                                                   else "*" * len(m.group(0)), t)) for t in plain)
    fz = ev.M["featurizer"]
    per = {}
    for p in profiles:
        pm = ev.M["profiles"][p]
        per[p] = (_char_contrib(fz.char, pm.clf.coef_[0], chars) + _char_contrib(fz.dv, pm.clfdv.coef_[0], dv))
    out, pos = [], 0
    for t in plain:
        words = []
        for m in re.finditer(r"\S+", t):
            a, b = pos + m.start(), min(pos + m.end() + 1, len(chars))  # the following space goes with the word
            words.append((m.group(0), {p: float(per[p][a:b].sum()) for p in profiles}))
        out.append(words)
        pos += len(t) + 1
    return out


def attribute(ev: Evaluator, parsed: dict, source: str = "", occlude: bool = True, exclude: set | None = None) -> dict:
    if ev.copy is not None:
        from .copyguard import guard
        parsed, _ = guard(parsed, ev.copy, exclude=exclude)
    chunks = ev._chunks(parsed)
    profiles = [p for p, _ in WEIGHTS]
    caches = {}
    base = _probs(ev, chunks, caches)
    jobs = [(ci, j) for ci, ch in enumerate(chunks) if len(ch["sents"]) >= 3 for j in range(len(ch["sents"]))]
    occ = _probs(ev, [_ablate(chunks[ci], j) for ci, j in jobs], caches) if occlude and jobs else None
    delta = {}
    for k, (ci, j) in enumerate(jobs if occ else []):
        d = {p: float(_logit(base[p][ci]) - _logit(occ[p][k])) for p in profiles}
        d["blend"] = float(sum(w * (base[p][ci] - occ[p][k]) for p, w in WEIGHTS))
        delta[(ci, j)] = d
    rep = dict(source=source, model=ev.tag or "default", profiles=profiles, chunks=[])
    for ci, ch in enumerate(chunks):
        words = _word_contrib(ev, ch, profiles)
        sents = []
        for j, s in enumerate(ch["sents"]):
            pi, si, sec, head = ch["locs"][j]
            sents.append(dict(i=j, para=pi, sent=si, sec_type=sec, heading=head, n=s["n"], text=s["text"],
                              d=delta.get((ci, j)), lin={p: float(sum(w[1][p] for w in words[j])) for p in profiles},
                              words=[[w, *(round(c[p], 4) for p in profiles)] for w, c in words[j]]))
        row = dict(chunk=ci, n_words=ch["n_words"], sec_types=ch["sec_types"],
                   prob={p: float(base[p][ci]) for p in profiles}, sents=sents)
        row["prob"]["blend"] = float(sum(w * base[p][ci] for p, w in WEIGHTS))
        rep["chunks"].append(row)
    return rep


def flagged(rep: dict, profile: str = "claypool", share: float = 0.2):
    """The sentences that pull furthest from one author: the lowest `share` by occlusion (word sum if none)."""
    rows = [(s["d"][profile] if s.get("d") else s["lin"][profile], c["chunk"], s["i"])
            for c in rep["chunks"] for s in c["sents"] if s["n"] >= 4]
    rows.sort()
    cut = [r for r in rows[: max(1, int(len(rows) * share))] if r[0] < 0]
    return {(c, i) for _, c, i in cut}


def to_markdown(rep: dict, profile: str = "claypool", share: float = 0.2, top: int = 6) -> str:
    pi = rep["profiles"].index(profile) + 1
    flags = flagged(rep, profile, share)
    L = [f"# Sentence and word attribution ({NAMES.get(profile, profile)} profile, {rep['model']} model)", "",
         "Each sentence is prefixed with its effect on the chunk's score for this author (logit; negative = "
         f"pulls away). `>>` marks the {int(share * 100)}% of sentences that pull furthest away. Under a marked "
         "sentence: the words that pull away (-) and toward (+) the author in the two n-gram classifiers. "
         "These point at wording and punctuation habits, not at content.", ""]
    for c in rep["chunks"]:
        pr = c["prob"]
        L += [f"## Chunk {c['chunk']} ({', '.join(c['sec_types'])}): student {pr['tokey']:.2f}, "
              f"advisor {pr['claypool']:.2f}, blend {pr['blend']:.2f}", ""]
        for s in c["sents"]:
            d = s["d"][profile] if s.get("d") else None
            mark = ">>" if (c["chunk"], s["i"]) in flags else "  "
            L.append(f"{mark} [{d:+.2f}] {s['text']}" if d is not None else f"{mark} [  n/a] {s['text']}")
            if mark == ">>":
                ws = sorted(s["words"], key=lambda w: w[pi])
                neg = [f"{w[0]} ({w[pi]:+.3f})" for w in ws[:top] if w[pi] < 0]
                pos = [f"{w[0]} ({w[pi]:+.3f})" for w in ws[::-1][:3] if w[pi] > 0]
                L.append(f"      - away: {'; '.join(neg) or 'none'} | toward: {'; '.join(pos) or 'none'}")
        L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="clayvaluator attribute", description=__doc__.split("\n")[0])
    ap.add_argument("paper")
    ap.add_argument("--root", default=None)
    ap.add_argument("--model", default="auto")
    ap.add_argument("--profile", default="claypool", choices=["claypool", "tokey"])
    ap.add_argument("--share", type=float, default=0.2)
    ap.add_argument("--json", default=None)
    ap.add_argument("--md", default=None)
    ap.add_argument("--no-occlusion", action="store_true", help="word contributions only (fast)")
    a = ap.parse_args(argv)
    ev = Evaluator(Path(a.root) if a.root else None, a.model)
    rep = attribute(ev, parse_document(load_document(a.paper)), source=a.paper, occlude=not a.no_occlusion)
    if a.json:
        Path(a.json).write_text(json.dumps(rep), encoding="utf-8")
    md = to_markdown(rep, a.profile, a.share)
    if a.md:
        Path(a.md).write_text(md, encoding="utf-8")
    else:
        print(md)


if __name__ == "__main__":
    main()
