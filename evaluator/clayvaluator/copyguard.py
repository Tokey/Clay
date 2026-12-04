"""Copy guard and work families (R1 decisions D3 and D14).

Copy guard: an index of word 7-grams over every author document (both authors and the lab). A text
that copies sentences from the corpus would otherwise score as the author's own writing. Before
scoring, sentences whose tokens are mostly covered by shared 7-grams are removed, and the document's
maximum containment against any single corpus document is reported:
    > 0.036  "verbatim reuse"  (p99 of same-author cross-work pairs)
    > 0.158  "copying"         (p99.9)
Short signature phrases (fewer than 7 words) are never affected.

Families: union-find over documents whose pairwise 7-gram containment is >= 0.05, used as the
grouping unit for cross-validation so that versions and extensions of one study never straddle folds.
"""
from __future__ import annotations

import csv
import hashlib
import pickle
import re
from pathlib import Path

import numpy as np

TOK = re.compile(r"[a-z0-9]+")
N = 7
REUSE, COPYING = 0.036, 0.158
AUTHOR_GROUPS = {"tokey_first", "tokey_coauthor", "claypool_first", "claypool_lab"}


def tokens(text: str) -> list[str]:
    return [t for t in TOK.findall(text.lower()) if t != "cite"]


def _h(gram) -> int:
    return int.from_bytes(hashlib.blake2b(" ".join(gram).encode(), digest_size=8).digest(), "little", signed=False)


def gram_hashes(toks: list[str], n: int = N) -> np.ndarray:
    if len(toks) < n:
        return np.zeros(0, dtype=np.uint64)
    return np.fromiter((_h(toks[i:i + n]) for i in range(len(toks) - n + 1)), dtype=np.uint64,
                       count=len(toks) - n + 1)


def doc_sentences(parsed: dict) -> list[str]:
    return [s["text"] for p in parsed["paragraphs"] for s in p["sents"]]


def doc_hashes(parsed: dict) -> np.ndarray:
    # 7-grams run across sentence boundaries inside a paragraph, as in running text
    out = []
    for p in parsed["paragraphs"]:
        out.append(gram_hashes(tokens(" ".join(s["text"] for s in p["sents"]))))
    return np.unique(np.concatenate(out)) if out else np.zeros(0, dtype=np.uint64)


class CopyIndex:
    def __init__(self, hashes: np.ndarray, docs: np.ndarray, doc_ids: list[str], groups: list[str]):
        o = np.argsort(hashes, kind="stable")
        self.h, self.d = hashes[o], docs[o]
        self.doc_ids, self.groups = doc_ids, groups

    @classmethod
    def build(cls, root: Path, groups=AUTHOR_GROUPS):
        root = Path(root)
        idx = [r for r in csv.DictReader(open(root / "corpus" / "corpus_index.csv", encoding="utf-8"))
               if r["usable"] == "True" and r["group"] in groups]
        hs, ds, ids, gs = [], [], [], []
        for r in idx:
            pk = root / "corpus" / "parsed" / f"{r['doc_id']}.pkl"
            if not pk.exists():
                continue
            h = doc_hashes(pickle.loads(pk.read_bytes()))
            hs.append(h)
            ds.append(np.full(len(h), len(ids), dtype=np.int32))
            ids.append(r["doc_id"])
            gs.append(r["group"])
        return cls(np.concatenate(hs), np.concatenate(ds), ids, gs)

    def save(self, path: Path):
        np.savez_compressed(path, h=self.h, d=self.d, ids=np.array(self.doc_ids), groups=np.array(self.groups))

    @classmethod
    def load(cls, path: Path):
        z = np.load(path, allow_pickle=False)
        return cls(z["h"], z["d"], [str(x) for x in z["ids"]], [str(x) for x in z["groups"]])

    def lookup(self, q: np.ndarray):
        """For each query hash: (found mask, list of doc indices per found hash)."""
        lo = np.searchsorted(self.h, q, side="left")
        hi = np.searchsorted(self.h, q, side="right")
        found = hi > lo
        return found, lo, hi

    def containment(self, q: np.ndarray, exclude: set | None = None) -> dict:
        """Share of the query's distinct 7-grams that occur in each corpus document."""
        q = np.unique(q)
        if len(q) == 0:
            return {}
        found, lo, hi = self.lookup(q)
        counts = {}
        for a, b in zip(lo[found], hi[found]):
            for di in set(self.d[a:b].tolist()):
                counts[di] = counts.get(di, 0) + 1
        out = {self.doc_ids[k]: v / len(q) for k, v in counts.items()}
        if exclude:
            out = {k: v for k, v in out.items() if k not in exclude}
        return out


def guard(parsed: dict, index: CopyIndex, exclude: set | None = None, min_cover: float = 0.5):
    """Returns (masked parsed copy, report). Sentences with >= min_cover of tokens inside shared 7-grams are dropped."""
    report = dict(max_containment=0.0, top_docs=[], dropped=[], status="ok")
    allq = doc_hashes(parsed)
    cont = index.containment(allq, exclude)
    if cont:
        top = sorted(cont.items(), key=lambda kv: -kv[1])[:5]
        report["top_docs"] = [(k, round(v, 4)) for k, v in top]
        report["max_containment"] = round(top[0][1], 4)
    report["status"] = ("copying" if report["max_containment"] > COPYING else
                        "verbatim reuse" if report["max_containment"] > REUSE else "ok")
    excl_idx = {i for i, d in enumerate(index.doc_ids) if exclude and d in exclude}
    new_paras = []
    for pi, p in enumerate(parsed["paragraphs"]):
        keep = []
        for si, s in enumerate(p["sents"]):
            toks = tokens(s["text"])
            if len(toks) < N:
                keep.append(s)
                continue
            q = gram_hashes(toks)
            found, lo, hi = index.lookup(q)
            if excl_idx:
                for j in np.where(found)[0]:
                    if set(index.d[lo[j]:hi[j]].tolist()) <= excl_idx:
                        found[j] = False
            covered = np.zeros(len(toks), dtype=bool)
            for j in np.where(found)[0]:
                covered[j:j + N] = True
            if covered.mean() >= min_cover:
                report["dropped"].append(dict(para=pi, sent=si, cover=round(float(covered.mean()), 2), text=s["text"][:200]))
            else:
                keep.append(s)
        q = dict(p)
        q["sents"] = keep
        new_paras.append(q)
    masked = dict(parsed)
    masked["paragraphs"] = [p for p in new_paras if p["sents"]]
    return masked, report


def families(index: CopyIndex, doc_ids: list[str], parsed_loader, threshold: float = 0.05) -> dict:
    """Union-find over documents with pairwise containment >= threshold. parsed_loader(doc_id) -> parsed."""
    parent = {d: d for d in doc_ids}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    known = set(index.doc_ids)
    for d in doc_ids:
        if d not in known:
            continue
        cont = index.containment(doc_hashes(parsed_loader(d)), exclude={d})
        for other, c in cont.items():
            if c >= threshold and other in parent:
                ra, rb = find(d), find(other)
                if ra != rb:
                    parent[ra] = rb
    return {d: find(d) for d in doc_ids}


if __name__ == "__main__":
    import argparse
    import time
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    a = ap.parse_args()
    t = time.time()
    root = Path(a.root)
    ci = CopyIndex.build(root)
    (root / "evaluator" / "models").mkdir(parents=True, exist_ok=True)
    ci.save(root / "evaluator" / "models" / "copyguard.npz")
    print(f"{len(ci.doc_ids)} docs, {len(ci.h)} 7-grams, {time.time() - t:.0f}s")
