"""Signature and anti-signature words/phrases per profile (lexical advice).

Weighted log-odds with an informative Dirichlet prior (Monroe, Colaresi & Quinn 2008) compare each
profile's word and phrase rates with the negatives (topic-matched human impostors and LLM text). To keep
style words and drop one-paper topic words, a signature term must occur in at least 40% of the profile's
work families; an anti-signature term must occur in at least 10% of negative documents.

    python -m clayvaluator.lexical --root "H:/Project Clay/Clay" [--extra validation/generated/dev]

Writes evaluator/models/lexical.json:
  {profile: {"signature": [{term, z, rate_author, rate_neg, family_share}], "anti": [...]}}
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import re
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import CountVectorizer

from .data import NEGATIVE_GROUPS, PROFILE_GROUPS, load_chunks

TOKEN_PATTERN = r"[a-z]+(?:[-'][a-z]+)*"
STOP_PHRASE = re.compile(r"^(cite|#)|\b(cite)\b")


def build(root: Path, extra=(), top=400, min_family_share=0.4, min_neg_doc_share=0.10):
    chunks = load_chunks(root, extra_dirs=[root / e for e in extra])
    cv = CountVectorizer(token_pattern=TOKEN_PATTERN, ngram_range=(1, 3), min_df=8, max_features=120000)
    X = cv.fit_transform(c["words"] for c in chunks).tocsr()
    vocab = np.array(cv.get_feature_names_out())
    keep_term = np.array([not STOP_PHRASE.search(t) for t in vocab])
    groups = np.array([c["group"] for c in chunks])
    fam = np.array([c.get("work_id", c["doc_id"]) for c in chunks])
    docs = np.array([c["doc_id"] for c in chunks])
    n_words = np.array([max(len(c["words"].split()), 1) for c in chunks], dtype=float)
    neg = np.isin(groups, list(NEGATIVE_GROUPS))
    out = {}
    tot = np.asarray(X.sum(axis=0)).ravel().astype(float)
    alpha0 = 5000.0
    alpha = alpha0 * tot / tot.sum()
    for p, gs in PROFILE_GROUPS.items():
        pos = np.isin(groups, list(gs))
        ya = np.asarray(X[pos].sum(axis=0)).ravel().astype(float)
        yb = np.asarray(X[neg].sum(axis=0)).ravel().astype(float)
        na, nb = ya.sum(), yb.sum()
        d = (np.log((ya + alpha) / (na + alpha0 - ya - alpha)) - np.log((yb + alpha) / (nb + alpha0 - yb - alpha)))
        z = d / np.sqrt(1.0 / (ya + alpha) + 1.0 / (yb + alpha))
        # family coverage for the profile, document coverage for negatives
        fams = sorted(set(fam[pos]))
        fam_hits = np.zeros(len(vocab))
        for f in fams:
            rows = np.where(pos & (fam == f))[0]
            fam_hits += (np.asarray(X[rows].sum(axis=0)).ravel() > 0)
        fam_share = fam_hits / max(len(fams), 1)
        neg_docs = sorted(set(docs[neg]))
        neg_hits = np.zeros(len(vocab))
        doc_rows = collections.defaultdict(list)
        for i in np.where(neg)[0]:
            doc_rows[docs[i]].append(i)
        for dd, rows in doc_rows.items():
            neg_hits += (np.asarray(X[rows].sum(axis=0)).ravel() > 0)
        neg_share = neg_hits / max(len(neg_docs), 1)
        wa, wb = n_words[pos].sum(), n_words[neg].sum()

        def rec(i):
            return dict(term=str(vocab[i]), z=round(float(z[i]), 2), rate_author=round(1000 * ya[i] / wa, 4),
                        rate_neg=round(1000 * yb[i] / wb, 4), family_share=round(float(fam_share[i]), 2),
                        neg_doc_share=round(float(neg_share[i]), 2))

        sig_idx = [i for i in np.argsort(-z) if keep_term[i] and fam_share[i] >= min_family_share and z[i] > 2.5][:top]
        anti_idx = [i for i in np.argsort(z) if keep_term[i] and neg_share[i] >= min_neg_doc_share and z[i] < -2.5][:top]
        out[p] = {"signature": [rec(i) for i in sig_idx], "anti": [rec(i) for i in anti_idx],
                  "n_families": len(fams), "words_author": int(wa), "words_neg": int(wb)}
    path = root / "evaluator" / "models" / "lexical.json"
    path.write_text(json.dumps(out, indent=0), encoding="utf-8")
    return out


def _rates(words_text: str, terms: list[str]) -> dict:
    toks = re.findall(TOKEN_PATTERN, words_text.lower())
    n = max(len(toks), 1)
    joined = " " + " ".join(toks) + " "
    return {t: 1000.0 * joined.count(" " + t + " ") / n for t in terms}, n


_GENERAL = None


def _general_words() -> set:
    """General-English words (wordfreq top 1,000). Topic words outside it are never advice: a paper on
    a new study must use its own nouns, and the authors' other topics are no reason to add theirs."""
    global _GENERAL
    if _GENERAL is None:
        from .features import dvma_keep
        _GENERAL = set(dvma_keep(1000))
    return _GENERAL


def _is_style_term(term: str) -> bool:
    g = _general_words()
    return all(t in g for t in term.split())


def advise(words_text: str, lex: dict, weights=(("tokey", 0.6), ("claypool", 0.4)), top=12, min_count=3) -> dict:
    """Overused anti-signature terms (present far above the authors' rate) and absent signature terms.

    Only general-English terms count (see _general_words); an overused term needs at least
    `min_count` occurrences."""
    over, missing = {}, {}
    for prof, w in weights:
        L = lex.get(prof)
        if not L:
            continue
        anti = [r for r in L["anti"] if _is_style_term(r["term"])]
        rates, n = _rates(words_text, [r["term"] for r in anti])
        for r in anti:
            x = rates[r["term"]]
            if x > 0 and x * n / 1000.0 >= min_count and x > 3 * r["rate_author"] + 0.15:
                k = r["term"]
                score = w * (x - r["rate_author"]) * min(-r["z"], 30) / 10
                if k not in over or over[k]["score"] < score:
                    over[k] = dict(term=k, rate=round(x, 2), rate_author=r["rate_author"], rate_neg=r["rate_neg"],
                                   profile=prof, score=round(score, 3))
        sig = [r for r in L["signature"] if r["family_share"] >= 0.6 and r["rate_author"] >= 0.3 and _is_style_term(r["term"])]
        rates, n = _rates(words_text, [r["term"] for r in sig])
        for r in sig:
            if r["term"] in rates and rates[r["term"]] == 0 and n >= 800:
                k = r["term"]
                score = w * r["rate_author"] * r["family_share"]
                if k not in missing or missing[k]["score"] < score:
                    missing[k] = dict(term=k, rate_author=r["rate_author"], family_share=r["family_share"],
                                      profile=prof, score=round(score, 3))
    return {"overused": sorted(over.values(), key=lambda d: -d["score"])[:top],
            "missing": sorted(missing.values(), key=lambda d: -d["score"])[:top]}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--extra", nargs="*", default=[])
    a = ap.parse_args()
    res = build(Path(a.root), a.extra)
    for p, v in res.items():
        print(p, v["n_families"], "families; signature:", [r["term"] for r in v["signature"][:25]])
        print("   anti:", [r["term"] for r in v["anti"][:25]])
