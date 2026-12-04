"""Parse every usable corpus document with spaCy and compute features.

Usage: python parse_corpus.py <project_root> [--force]

Writes:
  corpus/parsed/<doc_id>.pkl            parsed document (paragraphs, sentence records, section types)
  analysis/features/doc_features.csv    one row of interpretable features per document
  analysis/features/section_features.csv  features per (document, section type)
  analysis/features/chunk_features.csv  features per ~500-word chunk (for classifiers/calibration)
"""
import concurrent.futures as cf
import csv
import json
import pickle
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
FORCE = "--force" in sys.argv
sys.path.insert(0, str(ROOT / "evaluator"))


def work(args):
    doc_id, meta = args
    from clayvaluator.features import chunk_features, doc_features, make_chunks, parse_document
    out = ROOT / "corpus" / "parsed" / f"{doc_id}.pkl"
    if out.exists() and not FORCE:
        parsed = pickle.loads(out.read_bytes())
    else:
        doc = json.loads((ROOT / "corpus" / "text" / f"{doc_id}.json").read_text(encoding="utf-8"))
        parsed = parse_document(doc)
        parsed["doc_id"] = doc_id
        out.write_bytes(pickle.dumps(parsed, protocol=pickle.HIGHEST_PROTOCOL))
    df = doc_features(parsed)
    secs = {}
    for st in sorted({p.get("sec_type", "other") for p in parsed["paragraphs"]}):
        sf = doc_features(parsed, {st})
        if sf["n_words"] >= 150:
            secs[st] = sf
    chunks = []
    for i, ch in enumerate(make_chunks(parsed, 500)):
        cf_ = chunk_features(ch)
        cf_["chunk"] = i
        cf_["sec_types"] = ";".join(ch["sec_types"])
        chunks.append(cf_)
    return doc_id, meta, df, secs, chunks


def main():
    (ROOT / "corpus" / "parsed").mkdir(parents=True, exist_ok=True)
    fdir = ROOT / "analysis" / "features"
    fdir.mkdir(parents=True, exist_ok=True)
    rows = [r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    meta_keys = ["doc_id", "group", "work_id", "year", "source", "section_type", "first_author"]
    jobs = [(r["doc_id"], {k: r[k] for k in meta_keys}) for r in rows]
    docs, secs_rows, chunk_rows = [], [], []
    with cf.ProcessPoolExecutor(max_workers=6) as ex:
        for n, (doc_id, meta, df, secs, chunks) in enumerate(ex.map(work, jobs, chunksize=2), 1):
            docs.append({**meta, **df})
            for st, sf in secs.items():
                secs_rows.append({**meta, "sec_type": st, **sf})
            for c in chunks:
                chunk_rows.append({**meta, **c})
            if n % 25 == 0:
                print(f"{n}/{len(jobs)}", flush=True)

    def dump(name, rows_):
        keys = []
        for r in rows_:
            for k in r:
                if k not in keys:
                    keys.append(k)
        with open(fdir / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=keys)
            w.writeheader()
            w.writerows(rows_)
    dump("doc_features.csv", docs)
    dump("section_features.csv", secs_rows)
    dump("chunk_features.csv", chunk_rows)
    print("docs", len(docs), "section rows", len(secs_rows), "chunks", len(chunk_rows))


if __name__ == "__main__":
    main()
