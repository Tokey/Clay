"""Cache style embeddings for every corpus chunk (and for generated-text folders).

    python -I scripts/embed_corpus.py "H:/Project Clay/Clay" [--extra validation/generated] [--force]

Writes corpus/emb/<key>/<doc_id>.npy (one row per make_chunks() chunk, same order as data.load_chunks),
and <extra>/_emb/<key>/<doc_id>.npy for generated folders laid out as <extra>/<group>/<doc_id>.pkl.
"""
import csv
import pickle
import sys
import time
from pathlib import Path

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else Path(".")
sys.path.insert(0, str(ROOT / "evaluator"))

import numpy as np  # noqa: E402

from clayvaluator.embed import MODELS, embed_chunks  # noqa: E402
from clayvaluator.features import make_chunks  # noqa: E402

FORCE = "--force" in sys.argv
EXTRA = [sys.argv[i + 1] for i, a in enumerate(sys.argv) if a == "--extra" and i + 1 < len(sys.argv)]


def jobs():
    idx = [r for r in csv.DictReader(open(ROOT / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    for r in idx:
        yield ROOT / "corpus" / "parsed" / f"{r['doc_id']}.pkl", ROOT / "corpus" / "emb", r["doc_id"]
    for e in EXTRA:
        d = ROOT / e
        for pk in sorted(d.glob("*/*.pkl")):
            yield pk, d / "_emb", pk.stem


def main():
    t0 = time.time()
    n = 0
    for key in MODELS:
        for pk, out_dir, doc_id in jobs():
            f = out_dir / key / f"{doc_id}.npy"
            if f.exists() and not FORCE:
                continue
            if not pk.exists():
                continue
            parsed = pickle.loads(pk.read_bytes())
            E = embed_chunks(make_chunks(parsed, 500), key)
            f.parent.mkdir(parents=True, exist_ok=True)
            np.save(f, E)
            n += 1
            if n % 50 == 0:
                print(f"{key}: {n} docs ({time.time() - t0:.0f}s)", flush=True)
    print(f"done: {n} files in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
