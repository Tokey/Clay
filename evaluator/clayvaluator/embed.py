"""Frozen neural style embeddings (R1 decision D9).

Models: StyleDistance (Patel et al.) and Style-Embedding (Wegmann et al. 2022), both RoBERTa-base
sentence-transformers trained to encode style independently of content. Neither is fine-tuned here
(too few positive documents). A chunk is split into windows of whole sentences of at most ~110 words
(the models were trained on short texts), each window is embedded, and the unit-normalized mean is the
chunk vector. Profiles use the cosine to the author centroid minus the cosine to the negative centroid.
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np

from .features import norm_typo

MODELS = {"sd": "StyleDistance/styledistance", "we": "AnnaWegmann/Style-Embedding"}


@lru_cache(maxsize=4)
def get_model(key: str):
    import torch
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(MODELS[key], device="cuda" if torch.cuda.is_available() else "cpu")
    m.max_seq_length = 160
    return m


def windows(sents: list[dict], max_words: int = 110) -> list[str]:
    out, cur, n = [], [], 0
    for s in sents:
        t = norm_typo(s["text"]).replace(" CITE", " [1]").replace("CITE", "[1]")
        if cur and n + s["n"] > max_words:
            out.append(" ".join(cur))
            cur, n = [], 0
        cur.append(t)
        n += s["n"]
    if cur:
        out.append(" ".join(cur))
    return out


def embed_chunks(chunks: list[dict], key: str, batch_size: int = 64) -> np.ndarray:
    """chunks: make_chunks() output (dicts with 'sents'). Returns (n_chunks, dim) unit vectors."""
    if not chunks:
        return np.zeros((0, 768), dtype=np.float32)
    wins, owner = [], []
    for i, ch in enumerate(chunks):
        w = windows(ch["sents"])
        wins.extend(w)
        owner.extend([i] * len(w))
    E = get_model(key).encode(wins, batch_size=batch_size, normalize_embeddings=True, show_progress_bar=False,
                              convert_to_numpy=True)
    owner = np.array(owner)
    out = np.zeros((len(chunks), E.shape[1]), dtype=np.float32)
    for i in range(len(chunks)):
        v = E[owner == i].mean(axis=0)
        out[i] = v / (np.linalg.norm(v) or 1.0)
    return out
