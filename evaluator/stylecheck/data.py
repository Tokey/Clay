"""Load the parsed corpus as ~500-word chunks with labels and metadata."""
from __future__ import annotations

import csv
import pickle
from pathlib import Path

import numpy as np

from .features import char_text, chunk_features, dvma_text, make_chunks, text_for_vectors

PROFILE_GROUPS = {
    "tokey": {"tokey_first"},
    "claypool": {"claypool_first", "claypool_lab"},
    "claypool_first": {"claypool_first"},
}
NEGATIVE_GROUPS = {"impostor", "llm_generic", "llm_imitation"}
# scored and reported, never trained on: the skill's own outputs and the paper being written
SCORED_ONLY_GROUPS = {"skill_output", "tokey_coauthor"}
EMB_MODELS = {"sd": "StyleDistance/styledistance", "we": "AnnaWegmann/Style-Embedding"}


def chunk_record(ch: dict, meta: dict, idx: int) -> dict:
    words, pos = text_for_vectors(ch["sents"])
    rec = dict(meta)
    rec.update(chunk=idx, n_words=ch["n_words"], sec_types=ch["sec_types"], words=words, pos=pos,
               chars=char_text(ch["sents"]), dvma=dvma_text(ch["sents"]), feats=chunk_features(ch), locs=ch["locs"])
    return rec


def _attach_emb(recs: list[dict], emb_dir: Path, doc_id: str):
    """Cached chunk embeddings (scripts/embed_corpus.py): <emb_dir>/<key>/<doc_id>.npy, one row per chunk."""
    for key in EMB_MODELS:
        f = emb_dir / key / f"{doc_id}.npy"
        if f.exists():
            E = np.load(f)
            if len(E) == len(recs):
                for r, e in zip(recs, E):
                    r[f"emb_{key}"] = e


def load_chunks(root: str | Path, size: int = 500, min_year: int = 2005, extra_dirs=None) -> list[dict]:
    root = Path(root)
    rows = [r for r in csv.DictReader(open(root / "corpus" / "corpus_index.csv", encoding="utf-8")) if r["usable"] == "True"]
    emb_dir = root / "corpus" / "emb"
    out = []
    for r in rows:
        y = int(r["year"]) if r["year"].isdigit() else 0
        if r["group"].startswith("claypool") and y and y < min_year:
            continue
        pk = root / "corpus" / "parsed" / f"{r['doc_id']}.pkl"
        if not pk.exists():
            continue
        parsed = pickle.loads(pk.read_bytes())
        meta = dict(doc_id=r["doc_id"], group=r["group"], work_id=r["work_id"], year=y, source=r["source"])
        recs = [chunk_record(ch, meta, i) for i, ch in enumerate(make_chunks(parsed, size))]
        _attach_emb(recs, emb_dir, r["doc_id"])
        out.extend(recs)
    for d in extra_dirs or []:  # e.g. generated LLM texts: <dir>/<group>/<doc_id>.pkl
        d = Path(d)
        for pk in sorted(d.glob("*/*.pkl")):
            parsed = pickle.loads(pk.read_bytes())
            meta = dict(doc_id=pk.stem, group=pk.parent.name, work_id=parsed.get("work_id", pk.stem), year=2026,
                        source=str(d))
            recs = [chunk_record(ch, meta, i) for i, ch in enumerate(make_chunks(parsed, size))]
            _attach_emb(recs, d / "_emb", pk.stem)
            out.extend(recs)
    return out
