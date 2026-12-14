"""Reference statistics per author profile (document, chunk and section level).

    python -m clayvaluator.profiles --root "H:/Project Clay/Clay"

Reads analysis/features/{doc,chunk,section}_features.csv and writes
evaluator/models/profile_stats.json:
  {profile: {"doc": {feat: stats}, "chunk": {...}, "section": {sec_type: {feat: stats}}}}
with stats = n, median, mad, mean, sd, p05, p10, p25, p75, p90, p95.
It also writes the corpus-validated LLM-tell table (author vs other-author rates).
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import math
import re
from pathlib import Path

import numpy as np

PROFILES = {"tokey": {"tokey_first"}, "claypool": {"claypool_first", "claypool_lab"},
            "claypool_first": {"claypool_first"}, "impostor": {"impostor"}, "llm_generic": {"llm_generic"},
            "llm_imitation": {"llm_imitation"}, "llm": {"llm_generic", "llm_imitation"}}


def _stats(vals):
    v = np.array([x for x in vals if x is not None and not (isinstance(x, float) and math.isnan(x))], dtype=float)
    if len(v) == 0:
        return None
    med = float(np.median(v))
    return dict(n=int(len(v)), median=med, mad=float(np.median(np.abs(v - med)) * 1.4826), mean=float(v.mean()),
                sd=float(v.std()), **{f"p{q:02d}": float(np.percentile(v, q)) for q in (5, 10, 25, 75, 90, 95)})


def _num(x):
    try:
        f = float(x)
        return f
    except (TypeError, ValueError):
        return None


def load_rows(path, min_year=2005):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    out = []
    for r in rows:
        y = int(r["year"]) if r.get("year", "").isdigit() else 0
        if r["group"].startswith("claypool") and y and y < min_year:
            continue
        out.append(r)
    return out


def extra_rows(root: Path, extra):
    """Feature rows for generated documents (<dir>/<group>/<doc_id>.pkl)."""
    import pickle
    from .features import chunk_features, doc_features, make_chunks
    docs, chunks, secs = [], [], []
    for d in extra:
        for pk in sorted((root / d).glob("*/*.pkl")):
            parsed = pickle.loads(pk.read_bytes())
            base = dict(doc_id=pk.stem, group=pk.parent.name, work_id=parsed.get("work_id", pk.stem), year="2026")
            f = doc_features(parsed)
            docs.append({**base, **{k: v for k, v in f.items()}})
            for i, ch in enumerate(make_chunks(parsed, 500)):
                chunks.append({**base, "chunk": i, **chunk_features(ch)})
            for st in sorted({p.get("sec_type") for p in parsed["paragraphs"]}):
                ps = [p for p in parsed["paragraphs"] if p.get("sec_type") == st]
                if sum(s["n"] for p in ps for s in p["sents"]) >= 150:
                    secs.append({**base, "sec_type": st, **doc_features(parsed, {st})})
    return docs, chunks, secs


def build(root: Path, extra=()):
    fdir = root / "analysis" / "features"
    docs = load_rows(fdir / "doc_features.csv")
    chunks = load_rows(fdir / "chunk_features.csv")
    secs = load_rows(fdir / "section_features.csv")
    if extra:
        d2, c2, s2 = extra_rows(root, extra)
        docs, chunks, secs = docs + d2, chunks + c2, secs + s2
    skip = {"doc_id", "group", "work_id", "year", "source", "section_type", "first_author", "chunk", "sec_types", "sec_type"}
    feats = [k for k in docs[0].keys() if k not in skip]
    for r in docs + chunks + secs:  # generated rows lack n_words in the same place: make sure it is there
        r.setdefault("n_words", r.get("n_words", 0))
    out = {}
    for prof, groups in PROFILES.items():
        # one document per work for the doc-level statistics (avoid double-counting versions)
        seen, drows = set(), []
        for r in sorted(docs, key=lambda r: -float(r.get("n_words") or 0)):
            if r["group"] in groups and r["work_id"] not in seen:
                seen.add(r["work_id"])
                drows.append(r)
        crow = [r for r in chunks if r["group"] in groups]
        p = {"n_docs": len(drows), "n_chunks": len(crow), "doc": {}, "chunk": {}, "section": {}}
        for f in feats:
            s = _stats([_num(r.get(f)) for r in drows])
            if s:
                p["doc"][f] = s
            s = _stats([_num(r.get(f)) for r in crow])
            if s:
                p["chunk"][f] = s
        by_sec = collections.defaultdict(list)
        for r in secs:
            if r["group"] in groups:
                by_sec[r["sec_type"]].append(r)
        for st, rows in by_sec.items():
            p["section"][st] = {f: s for f in feats if (s := _stats([_num(r.get(f)) for r in rows]))}
            p["section"][st]["_n"] = len(rows)
        out[prof] = p
    (root / "evaluator" / "models").mkdir(parents=True, exist_ok=True)
    (root / "evaluator" / "models" / "profile_stats.json").write_text(json.dumps(out), encoding="utf-8")
    return out


def llm_tell_table(root: Path):
    """Rate of every candidate tell per 1,000 words in each group (from the parsed corpus raw text)."""
    import pickle
    from .lexicons import LLM_TELL_CANDIDATES
    idx = [r for r in csv.DictReader(open(root / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    groups = {"tokey": {"tokey_first"}, "claypool": {"claypool_first", "claypool_lab"}, "impostor": {"impostor"}}
    counts = {g: collections.Counter() for g in groups}
    words = {g: 0 for g in groups}
    docs_with = {g: collections.Counter() for g in groups}
    ndocs = {g: 0 for g in groups}
    res = [(rx, re.compile(rx, re.I)) for rx in LLM_TELL_CANDIDATES]
    for r in idx:
        y = int(r["year"]) if r["year"].isdigit() else 0
        g = next((k for k, v in groups.items() if r["group"] in v), None)
        if g is None or (g == "claypool" and y < 2005):
            continue
        pk = root / "corpus" / "parsed" / f"{r['doc_id']}.pkl"
        if not pk.exists():
            continue
        parsed = pickle.loads(pk.read_bytes())
        text = "\n".join(p["raw"] for p in parsed["paragraphs"])
        words[g] += len(text.split())
        ndocs[g] += 1
        for rx, c in res:
            n = len(c.findall(text))
            counts[g][rx] += n
            if n:
                docs_with[g][rx] += 1
    rows = []
    for rx, (cat, sugg) in LLM_TELL_CANDIDATES.items():
        row = dict(pattern=rx, category=cat, suggestion=sugg)
        for g in groups:
            row[f"{g}_per_1k"] = round(1000 * counts[g][rx] / max(words[g], 1), 4)
            row[f"{g}_doc_share"] = round(docs_with[g][rx] / max(ndocs[g], 1), 3)
        a = max(row["tokey_per_1k"], row["claypool_per_1k"])
        row["ratio_imp_to_author"] = round((row["impostor_per_1k"] + 0.005) / (a + 0.005), 2)
        row["verdict"] = ("ban" if a <= 0.02 and row["tokey_doc_share"] <= 0.1 else
                          "avoid" if row["ratio_imp_to_author"] >= 3 else
                          "limit" if row["ratio_imp_to_author"] >= 1.5 else "allowed")
        rows.append(row)
    path = root / "analysis" / "llm_tells_validated.csv"
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    return rows, words, ndocs


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--extra", nargs="*", default=[])
    a = ap.parse_args()
    prof = build(Path(a.root), a.extra)
    print({k: (v["n_docs"], v["n_chunks"]) for k, v in prof.items()})
    rows, words, ndocs = llm_tell_table(Path(a.root))
    print("words:", words, "docs:", ndocs)
    print(collections.Counter(r["verdict"] for r in rows))
