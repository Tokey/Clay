"""Similarity components, stacking and calibration.

For each profile P (tokey, claypool, claypool_first) and each ~500-word chunk x:

  delta    Cosine Delta: cosine between x's z-scored most-frequent-word frequencies and P's centroid
           (Burrows 2002; Smith & Aldridge 2011; Evert et al. 2017); 500 MFW
  fw       the same on a fixed function-word list (topic-robust)
  char     cosine between x's character 2-4-gram TF-IDF vector and P's centroid (digits masked)
  dvma     the same on topic-masked text (Stamatatos 2017 text distortion, DV-MA, wordfreq top-300 kept), 3-5-grams
  pos      cosine between x's POS 1-3-gram TF-IDF vector and P's centroid (syntax, topic-free)
  typ      typicality of ~150 interpretable features under P's robust distribution
  gi       General Imposters (Koppel & Winter 2014): share of random feature subspaces in which x is
           closer to P's chunks than to every sampled impostor chunk (100 iterations, 50% of features)
  clf      L2 logistic regression on [char, pos, fw, interpretable] trained P vs. other authors
  clfdv    the same with topic-masked characters instead of raw characters
  emb_sd   StyleDistance embedding: cos(x, P centroid) - cos(x, negative centroid)       (if cached)
  emb_we   Wegmann Style-Embedding: same                                                  (if cached)
  clfemb   logistic regression on the concatenated style embeddings                       (if cached)

A stacked logistic regression maps the component scores to P(author = P | chunk), fitted on
out-of-fold scores (folds grouped by work family so versions of one paper never straddle a split).
The document score is the mean chunk probability.
"""
from __future__ import annotations

import math
import random

import numpy as np
import scipy.sparse as sp
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

from . import lexicons as L

BASE_COMPONENTS = ["delta", "fw", "char", "dvma", "pos", "typ", "gi", "clf", "clfdv"]
EMB_KEYS = ["sd", "we"]
COMPONENTS = BASE_COMPONENTS  # kept for backward compatibility; use components_for(chunks)

# interpretable features used by typicality/classifier (rates and shares; no absolute sizes)
# raw_curly_quotes depends on the file format (PDF versus LaTeX or Markdown source), not on the writer
EXCLUDE_FEATS = {"n_words", "n_sents", "raw_curly_quotes"}


def components_for(chunks) -> list[str]:
    comps = list(BASE_COMPONENTS)
    have = [k for k in EMB_KEYS if all(f"emb_{k}" in c for c in chunks)]
    comps += [f"emb_{k}" for k in have]
    if have:
        comps.append("clfemb")
    return comps


def feat_names(chunks):
    names = set()
    for c in chunks[:300]:
        names.update(k for k, v in c["feats"].items() if isinstance(v, (int, float)) and k not in EXCLUDE_FEATS)
    return sorted(names)


def feat_matrix(chunks, names, fill=None):
    X = np.zeros((len(chunks), len(names)))
    for i, c in enumerate(chunks):
        for j, n in enumerate(names):
            v = c["feats"].get(n, math.nan)
            X[i, j] = v if isinstance(v, (int, float)) else math.nan
    if fill is not None:
        idx = np.where(np.isnan(X))
        X[idx] = np.take(fill, idx[1])
    return X


def _l2(M):
    if sp.issparse(M):
        n = np.sqrt(np.asarray(M.multiply(M).sum(axis=1))).ravel()
        n[n == 0] = 1
        return sp.diags(1 / n) @ M
    n = np.linalg.norm(M, axis=1)
    n[n == 0] = 1
    return M / n[:, None]


def _cos_to(M, centroid):
    c = centroid / (np.linalg.norm(centroid) or 1)
    Mn = _l2(M)
    return np.asarray(Mn @ c).ravel()


TOKEN_PATTERN = r"[a-z#]+(?:[-'][a-z]+)*"


class Featurizer:
    """Fitted on a training set; transforms chunks into the matrices the components need."""

    def __init__(self, n_mfw=500):
        self.n_mfw = n_mfw

    def fit(self, chunks):
        cv = CountVectorizer(token_pattern=TOKEN_PATTERN, lowercase=True, min_df=5)
        counts = cv.fit_transform(c["words"] for c in chunks)
        freq = np.asarray(counts.sum(axis=0)).ravel()
        vocab = np.array(cv.get_feature_names_out())
        self.mfw = list(vocab[np.argsort(-freq)[: self.n_mfw]])
        self.mfw_cv = CountVectorizer(vocabulary=self.mfw, token_pattern=TOKEN_PATTERN)
        self.fw_cv = CountVectorizer(vocabulary=sorted(set(L.FUNCTION_WORDS)), token_pattern=TOKEN_PATTERN)
        R = self._rel(self.mfw_cv, chunks)
        self.mfw_mu, self.mfw_sd = R.mean(axis=0), R.std(axis=0) + 1e-9
        F = self._rel(self.fw_cv, chunks)
        self.fw_mu, self.fw_sd = F.mean(axis=0), F.std(axis=0) + 1e-9
        self.char = TfidfVectorizer(analyzer="char", ngram_range=(2, 4), min_df=5, max_features=40000,
                                    sublinear_tf=True, lowercase=False)
        self.char.fit(c["chars"] for c in chunks)
        self.dv = TfidfVectorizer(analyzer="char", ngram_range=(3, 5), min_df=5, max_features=40000,
                                  sublinear_tf=True, lowercase=False)
        self.dv.fit(c["dvma"] for c in chunks)
        self.posv = TfidfVectorizer(analyzer="word", ngram_range=(1, 3), token_pattern=r"\S+", min_df=5,
                                    lowercase=False, sublinear_tf=True, max_features=30000)
        self.posv.fit(c["pos"] for c in chunks)
        self.names = feat_names(chunks)
        X = feat_matrix(chunks, self.names)
        self.fill = np.nanmedian(X, axis=0)
        self.fill[np.isnan(self.fill)] = 0
        X = feat_matrix(chunks, self.names, self.fill)
        self.scaler = StandardScaler().fit(X)
        self.emb_keys = [k for k in EMB_KEYS if all(f"emb_{k}" in c for c in chunks)]
        return self

    @staticmethod
    def _rel(cv, chunks):
        C = cv.transform(c["words"] for c in chunks).toarray().astype(float)
        n = np.array([max(len(c["words"].split()), 1) for c in chunks], dtype=float)
        return C / n[:, None]

    def transform(self, chunks):
        mats = {}
        mats["mfw"] = (self._rel(self.mfw_cv, chunks) - self.mfw_mu) / self.mfw_sd
        mats["fw"] = (self._rel(self.fw_cv, chunks) - self.fw_mu) / self.fw_sd
        mats["char"] = self.char.transform(c["chars"] for c in chunks)
        mats["dvma"] = self.dv.transform(c["dvma"] for c in chunks)
        mats["pos"] = self.posv.transform(c["pos"] for c in chunks)
        X = feat_matrix(chunks, self.names, self.fill)
        mats["feat_raw"] = X
        mats["feat"] = np.clip(self.scaler.transform(X), -6, 6)
        for k in getattr(self, "emb_keys", []):
            if all(f"emb_{k}" in c for c in chunks):
                mats[f"emb_{k}"] = np.vstack([c[f"emb_{k}"] for c in chunks]).astype(float)
        return mats


class ProfileModel:
    """Components for one author profile, fitted on positive chunks vs. negative (other-author) chunks."""

    def __init__(self, name, gi_iters=100, gi_frac=0.5, gi_imp=40, seed=13):
        self.name = name
        self.gi_iters, self.gi_frac, self.gi_imp, self.seed = gi_iters, gi_frac, gi_imp, seed

    def fit(self, mats, y, weights=None):
        """mats: Featurizer.transform output for training chunks; y: 1 = profile, 0 = other authors."""
        y = np.asarray(y)
        pos = y == 1
        w = np.ones(len(y)) if weights is None else np.asarray(weights, dtype=float)
        wp = w[pos] / w[pos].sum()
        wn = w[~pos] / w[~pos].sum()
        self.centroids = {}
        for k in ("mfw", "fw"):
            self.centroids[k] = (mats[k][pos] * wp[:, None]).sum(axis=0)
        for k in ("char", "dvma", "pos"):
            M = _l2(mats[k][pos])
            self.centroids[k] = np.asarray(M.multiply(wp[:, None]).sum(axis=0)).ravel()
        self.emb_keys = [k for k in EMB_KEYS if f"emb_{k}" in mats]
        for k in self.emb_keys:
            E = _l2(mats[f"emb_{k}"])
            self.centroids[f"emb_{k}"] = (E[pos] * wp[:, None]).sum(axis=0)
            self.centroids[f"emb_{k}_neg"] = (E[~pos] * wn[:, None]).sum(axis=0)
        F = mats["feat_raw"][pos]
        self.f_med = np.median(F, axis=0)
        mad = np.median(np.abs(F - self.f_med), axis=0) * 1.4826
        sd = F.std(axis=0)
        self.f_scale = np.where(mad > 1e-9, mad, np.where(sd > 1e-9, sd, 1.0))
        # GI reference sets (MFW z-space)
        self.gi_auth = mats["mfw"][pos]
        self.gi_imps = mats["mfw"][~pos]
        # classifiers
        self.clf = LogisticRegression(C=0.5, max_iter=3000, class_weight="balanced", solver="liblinear")
        self.clf.fit(self._clf_matrix(mats), y, sample_weight=w)
        self.clfdv = LogisticRegression(C=0.5, max_iter=3000, class_weight="balanced", solver="liblinear")
        self.clfdv.fit(self._clfdv_matrix(mats), y, sample_weight=w)
        if self.emb_keys:
            E = self._emb_matrix(mats)
            self.emb_scaler = StandardScaler().fit(E)
            self.clfemb = LogisticRegression(C=0.05, max_iter=3000, class_weight="balanced")
            self.clfemb.fit(self.emb_scaler.transform(E), y, sample_weight=w)
        return self

    @staticmethod
    def _clf_matrix(mats):
        return sp.hstack([mats["char"], mats["pos"] * 0.7, sp.csr_matrix(mats["fw"] * 0.05),
                          sp.csr_matrix(mats["feat"] * 0.1)]).tocsr()

    @staticmethod
    def _clfdv_matrix(mats):
        return sp.hstack([mats["dvma"], mats["pos"] * 0.7, sp.csr_matrix(mats["fw"] * 0.05),
                          sp.csr_matrix(mats["feat"] * 0.1)]).tocsr()

    def _emb_matrix(self, mats):
        return np.hstack([mats[f"emb_{k}"] for k in self.emb_keys])

    def feature_z(self, mats):
        return (mats["feat_raw"] - self.f_med) / self.f_scale

    def components(self, mats):
        s = {}
        s["delta"] = _cos_to(mats["mfw"], self.centroids["mfw"])
        s["fw"] = _cos_to(mats["fw"], self.centroids["fw"])
        s["char"] = _cos_to(mats["char"], self.centroids["char"])
        s["dvma"] = _cos_to(mats["dvma"], self.centroids["dvma"])
        s["pos"] = _cos_to(mats["pos"], self.centroids["pos"])
        z = np.clip(self.feature_z(mats), -8, 8)
        s["typ"] = np.exp(-0.5 * np.minimum(z ** 2, 16)).mean(axis=1)
        s["gi"] = self._gi(mats["mfw"])
        s["clf"] = self.clf.predict_proba(self._clf_matrix(mats))[:, 1]
        s["clfdv"] = self.clfdv.predict_proba(self._clfdv_matrix(mats))[:, 1]
        if self.emb_keys and all(f"emb_{k}" in mats for k in self.emb_keys):
            for k in self.emb_keys:
                E = mats[f"emb_{k}"]
                s[f"emb_{k}"] = _cos_to(E, self.centroids[f"emb_{k}"]) - _cos_to(E, self.centroids[f"emb_{k}_neg"])
            s["clfemb"] = self.clfemb.predict_proba(self.emb_scaler.transform(self._emb_matrix(mats)))[:, 1]
        return s

    def _gi(self, Q):
        rng = np.random.default_rng(self.seed)
        nfeat = Q.shape[1]
        A, I = self.gi_auth, self.gi_imps
        if len(A) == 0 or len(I) == 0:
            return np.zeros(len(Q))
        wins = np.zeros(len(Q))
        for _ in range(self.gi_iters):
            f = rng.choice(nfeat, int(nfeat * self.gi_frac), replace=False)
            imp = I[rng.choice(len(I), min(self.gi_imp, len(I)), replace=False)][:, f]
            au = A[rng.choice(len(A), min(self.gi_imp, len(A)), replace=False)][:, f]
            Qf = _l2(Q[:, f])
            sa = np.sort(Qf @ _l2(au).T, axis=1)[:, -3:].mean(axis=1)
            si = (Qf @ _l2(imp).T).max(axis=1)
            wins += sa > si
        return wins / self.gi_iters


class Stacker:
    """Stacked logistic regression over the component scores, with non-negative weights.

    A plain logistic regression gave negative weights to good similarity components (collinear inputs and
    few positive work families), so a higher similarity could lower the score, and adding weak components
    (the style embeddings, for the student profile) made the stacked score worse than its best input.
    Non-negative weights (Breiman 1996, stacked regressions) with an L2 penalty keep every component
    monotone: it either raises the score or is ignored. nonneg=False gives the old unconstrained fit."""

    def __init__(self, comps=BASE_COMPONENTS, l2=0.01, nonneg=True):
        self.comps = list(comps)
        self.l2 = l2
        self.nonneg = nonneg

    def _X(self, scores):
        return np.column_stack([scores[c] for c in self.comps])

    def fit(self, scores, y):
        X = self._X(scores)
        y = np.asarray(y, dtype=float)
        self.scaler = StandardScaler().fit(X)
        Z = self.scaler.transform(X)
        if not self.nonneg:
            self.lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=2000)
            self.lr.fit(Z, y)
            self.coef_, self.intercept_ = self.lr.coef_.ravel(), float(self.lr.intercept_[0])
            return self
        from scipy.optimize import minimize
        # class-balanced log loss
        sw = np.where(y == 1, len(y) / (2 * max(y.sum(), 1)), len(y) / (2 * max((1 - y).sum(), 1)))
        tot = sw.sum()

        def loss(p):
            w, b = p[:-1], p[-1]
            m = Z @ w + b
            g = sw * (1.0 / (1.0 + np.exp(-m)) - y)
            return (float((sw * (np.logaddexp(0, m) - y * m)).sum() / tot + self.l2 * (w @ w)),
                    np.append(Z.T @ g / tot + 2 * self.l2 * w, g.sum() / tot))

        r = minimize(loss, np.zeros(Z.shape[1] + 1), jac=True, method="L-BFGS-B",
                     bounds=[(0, None)] * Z.shape[1] + [(None, None)])
        self.coef_, self.intercept_ = r.x[:-1], float(r.x[-1])
        return self

    def predict(self, scores):
        Z = self.scaler.transform(self._X(scores))
        if getattr(self, "coef_", None) is None:  # models saved before the non-negative stacker
            return self.lr.predict_proba(Z)[:, 1]
        return 1.0 / (1.0 + np.exp(-(Z @ self.coef_ + self.intercept_)))

    def weights(self):
        w = self.coef_ if getattr(self, "coef_", None) is not None else self.lr.coef_.ravel()
        return dict(zip(self.comps, np.asarray(w).round(3).tolist()))


def work_folds(chunks, k=5, seed=7, key="work_id"):
    """Fold per group unit (work family), stratified so every fold gets a share of each author group's units."""
    rnd = random.Random(seed)
    by_group = {}
    for c in chunks:
        by_group.setdefault(c["group"], set()).add(c[key])
    fold_of = {}
    for g, ws in sorted(by_group.items()):
        ws = sorted(ws)
        rnd.shuffle(ws)
        for i, w in enumerate(ws):
            fold_of.setdefault(w, i % k)
    return np.array([fold_of[c[key]] for c in chunks])
