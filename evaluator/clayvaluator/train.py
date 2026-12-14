"""Train, validate and save the style models.

    python -m clayvaluator.train --root "H:/Project Clay/Clay" [--k 5] [--extra validation/generated/dev] [--tag dev]

Validation is leave-families-out: documents are grouped into work families (union-find over 7-gram
containment >= 0.05, so conference/journal/thesis versions of one study stay together), chunks are
split into k folds by family, every featurizer/model/stacker is fitted without the held-out families,
and the held-out chunks are scored. Writes (suffix _<tag> when --tag is given):
    evaluator/models/clayvaluator.joblib      final models fitted on everything
    validation/results/chunk_scores.csv     out-of-fold component + stacked scores per chunk
    validation/results/doc_scores.csv       out-of-fold document scores (mean chunk probability)
    validation/results/metrics.json         AUC / EER / TPR@5%FPR / Brier per profile and negative class,
                                            stacker weights, topic-shortcut probe
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import math
import pickle
import time
from pathlib import Path

import joblib
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, roc_curve

from .data import NEGATIVE_GROUPS, PROFILE_GROUPS, load_chunks
from .features import dvma_keep
from .models import Featurizer, ProfileModel, Stacker, components_for, work_folds


def labels_for(chunks, groups):
    y = []
    for c in chunks:
        if c["group"] in groups:
            y.append(1)
        elif c["group"] in NEGATIVE_GROUPS:
            y.append(0)
        else:
            y.append(-1)  # neither: scored, not trained on
    return np.array(y)


def unit_weights(chunks, key="family"):
    n = collections.Counter(c[key] for c in chunks)
    return np.array([1.0 / math.sqrt(n[c[key]]) for c in chunks])


def take(mats, idx):
    return {k: v[idx] for k, v in mats.items()}


def eer(y, s):
    fpr, tpr, _ = roc_curve(y, s)
    fnr = 1 - tpr
    i = np.nanargmin(np.abs(fnr - fpr))
    return float((fpr[i] + fnr[i]) / 2)


def tpr_at_fpr(y, s, target=0.05):
    fpr, tpr, _ = roc_curve(y, s)
    ok = fpr <= target
    return float(tpr[ok].max()) if ok.any() else 0.0


def assign_families(root: Path, chunks, threshold=0.05):
    """family = union-find over author documents by 7-gram containment; generated texts inherit the family
    of the genuine work they were derived from (their work_id); impostors are their own family."""
    from .copyguard import CopyIndex, families
    idx_path = root / "evaluator" / "models" / "copyguard.npz"
    doc_work = {c["doc_id"]: c["work_id"] for c in chunks}
    fam = {}
    if idx_path.exists():
        ci = CopyIndex.load(idx_path)
        author_docs = sorted({c["doc_id"] for c in chunks if c["doc_id"] in set(ci.doc_ids)})
        loader = lambda d: pickle.loads((root / "corpus" / "parsed" / f"{d}.pkl").read_bytes())  # noqa: E731
        fam = families(ci, author_docs, loader, threshold)
    # merge with the build-time work ids (containment >= 0.12) so a family is never split
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for d, w in doc_work.items():
        a, b = find("doc:" + d), find("work:" + w)
        if a != b:
            parent[a] = b
        if d in fam:
            a, b = find("doc:" + d), find("doc:" + fam[d])
            if a != b:
                parent[a] = b
    for c in chunks:
        c["family"] = find("doc:" + c["doc_id"])


def check_embeddings(chunks, allow_missing=False):
    """The embedding components exist only when EVERY chunk has a cached embedding (models.components_for).
    A document added without running scripts/embed_corpus.py used to drop all three components silently;
    stop instead, and name the documents."""
    from .models import EMB_KEYS
    for k in EMB_KEYS:
        have = sum(f"emb_{k}" in c for c in chunks)
        if 0 < have < len(chunks):
            missing = sorted({c["doc_id"] for c in chunks if f"emb_{k}" not in c})
            msg = (f"embedding '{k}' is missing for {len(missing)} documents (e.g. {', '.join(missing[:4])}). "
                   f"Run scripts/embed_corpus.py with the same --extra folders, or pass --allow-missing-emb "
                   f"to train without the embedding components.")
            if not allow_missing:
                raise SystemExit(msg)
            print("WARNING:", msg)


def topic_probe(chunks, folds, y, k):
    """Topic-shortcut probe: logistic regression on content words only (words outside the general-English
    top-1000 list). If it separates authors from negatives too well, the negatives are not topic-matched."""
    keep = dvma_keep()
    try:
        from pathlib import Path as _P
        p = _P(__file__).parent / "resources" / "dvma_keep_1000.txt"
        keep = set(p.read_text(encoding="utf-8").split()) | {"cite"}
    except OSError:
        pass
    texts = [" ".join(w for w in c["words"].split() if w not in keep and "#" not in w) for c in chunks]
    s = np.full(len(chunks), np.nan)
    for f in range(k):
        tr = np.where((folds != f) & (y >= 0))[0]
        te = np.where(folds == f)[0]
        v = TfidfVectorizer(min_df=3, max_features=20000, sublinear_tf=True)
        Xtr = v.fit_transform([texts[i] for i in tr])
        lr = LogisticRegression(C=1.0, class_weight="balanced", max_iter=2000).fit(Xtr, y[tr])
        s[te] = lr.predict_proba(v.transform([texts[i] for i in te]))[:, 1]
    lab = y >= 0
    return float(roc_auc_score(y[lab], s[lab]))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--extra", nargs="*", default=[])
    ap.add_argument("--min-year", type=int, default=2005)
    ap.add_argument("--tag", default="")
    ap.add_argument("--no-probe", action="store_true")
    ap.add_argument("--allow-missing-emb", action="store_true",
                    help="train without the embedding components when some documents have no cached embeddings")
    ap.add_argument("--exclude-work", nargs="*", default=[], metavar="DOC_ID",
                    help="hold out these works and their whole families (the papers, their other versions and the "
                         "drafts generated from them), e.g. to rebuild a published paper with models that never saw it")
    a = ap.parse_args(argv)
    root = Path(a.root)
    sfx = f"_{a.tag}" if a.tag else ""
    t0 = time.time()
    chunks = load_chunks(root, min_year=a.min_year, extra_dirs=[root / e for e in a.extra])
    print(f"{len(chunks)} chunks loaded in {time.time() - t0:.0f}s:", dict(collections.Counter(c["group"] for c in chunks)))
    check_embeddings(chunks, a.allow_missing_emb)
    assign_families(root, chunks)
    held_out = []
    if a.exclude_work:
        fams = {c["family"] for c in chunks
                if any(c["doc_id"].startswith(x) or c["work_id"].startswith(x) for x in a.exclude_work)}
        if not fams:
            raise SystemExit(f"--exclude-work matched no document: {a.exclude_work}")
        held_out = sorted({c["doc_id"] for c in chunks if c["family"] in fams})
        chunks = [c for c in chunks if c["family"] not in fams]
        print(f"held out {len(fams)} families, {len(held_out)} documents:", held_out)
    fam_by_group = collections.defaultdict(set)
    for c in chunks:
        fam_by_group[c["group"]].add(c["family"])
    print("families per group:", {g: len(v) for g, v in fam_by_group.items()})
    comps = components_for(chunks)
    print("components:", comps)
    folds = work_folds(chunks, a.k, key="family")
    W = unit_weights(chunks, "family")
    profiles = list(PROFILE_GROUPS)
    oof = {p: {c: np.full(len(chunks), np.nan) for c in comps} for p in profiles}
    for f in range(a.k):
        tr = np.where(folds != f)[0]
        te = np.where(folds == f)[0]
        fz = Featurizer().fit([chunks[i] for i in tr])
        Mtr = fz.transform([chunks[i] for i in tr])
        Mte = fz.transform([chunks[i] for i in te])
        for p in profiles:
            y = labels_for([chunks[i] for i in tr], PROFILE_GROUPS[p])
            lab = np.where(y >= 0)[0]
            pm = ProfileModel(p).fit(take(Mtr, lab), y[lab], W[tr][lab])
            cs = pm.components(Mte)
            for c in comps:
                oof[p][c][te] = cs[c]
        print(f"fold {f + 1}/{a.k} done ({time.time() - t0:.0f}s)", flush=True)

    # nested stacking: the stacker for fold f never sees fold f
    stacked = {p: np.full(len(chunks), np.nan) for p in profiles}
    metrics = {"components": comps, "n_chunks": len(chunks),
               "groups": dict(collections.Counter(c["group"] for c in chunks)),
               "families": {g: len(v) for g, v in fam_by_group.items()},
               "held_out": held_out}
    for p in profiles:
        y = labels_for(chunks, PROFILE_GROUPS[p])
        for f in range(a.k):
            tr = np.where((folds != f) & (y >= 0))[0]
            te = np.where(folds == f)[0]
            st = Stacker(comps).fit({c: oof[p][c][tr] for c in comps}, y[tr])
            stacked[p][te] = st.predict({c: oof[p][c][te] for c in comps})
        lab = y >= 0
        metrics[p] = {"chunk_auc": float(roc_auc_score(y[lab], stacked[p][lab])),
                      "component_chunk_auc": {c: float(roc_auc_score(y[lab], oof[p][c][lab])) for c in comps}}

    # documents: mean chunk probability
    docs = collections.OrderedDict()
    for i, c in enumerate(chunks):
        d = docs.setdefault(c["doc_id"], dict(doc_id=c["doc_id"], group=c["group"], work_id=c["work_id"],
                                              family=c["family"], year=c["year"], n_chunks=0, **{p: [] for p in profiles}))
        d["n_chunks"] += 1
        for p in profiles:
            d[p].append(stacked[p][i])
    doc_rows = []
    for d in docs.values():
        row = {k: d[k] for k in ("doc_id", "group", "work_id", "family", "year", "n_chunks")}
        for p in profiles:
            row[p] = float(np.mean(d[p]))
        row["blend"] = 0.6 * row["tokey"] + 0.4 * row["claypool"]
        doc_rows.append(row)
    neg_classes = sorted({r["group"] for r in doc_rows} & NEGATIVE_GROUPS)
    for p in profiles + ["blend"]:
        pos_groups = PROFILE_GROUPS.get(p, {"tokey_first"})
        mm = metrics.setdefault(p, {})
        sel = [r for r in doc_rows if r["group"] in pos_groups or r["group"] in NEGATIVE_GROUPS]
        yy = np.array([1 if r["group"] in pos_groups else 0 for r in sel])
        ss = np.array([r[p] for r in sel])
        if len(set(yy)) == 2:
            mm["doc_auc"] = float(roc_auc_score(yy, ss))
            mm["doc_eer"] = eer(yy, ss)
            mm["doc_acc_at_0.5"] = float(np.mean((ss >= 0.5) == yy.astype(bool)))
            mm["doc_tpr_at_5fpr"] = tpr_at_fpr(yy, ss)
            mm["doc_brier"] = float(np.mean((ss - yy) ** 2))
        # per negative class, and the other author as a diagnostic (how separable the two authors are)
        mm["doc_auc_vs"] = {}
        for g in neg_classes + sorted({"claypool_first", "claypool_lab", "tokey_first", "tokey_coauthor"} - pos_groups):
            s2 = [r for r in doc_rows if r["group"] in pos_groups or r["group"] == g]
            y2 = [1 if r["group"] in pos_groups else 0 for r in s2]
            if len(set(y2)) == 2:
                mm["doc_auc_vs"][g] = float(roc_auc_score(y2, [r[p] for r in s2]))
        by_group = collections.defaultdict(list)
        for r in doc_rows:
            by_group[r["group"]].append(r[p])
        mm["doc_score_by_group"] = {g: {"n": len(v), "median": float(np.median(v)), "p10": float(np.percentile(v, 10)),
                                        "p25": float(np.percentile(v, 25)), "p90": float(np.percentile(v, 90))}
                                    for g, v in sorted(by_group.items())}
    if not a.no_probe:
        y = labels_for(chunks, PROFILE_GROUPS["tokey"] | PROFILE_GROUPS["claypool"])
        metrics["topic_probe_chunk_auc"] = topic_probe(chunks, folds, y, a.k)
        print("topic probe AUC (content words only):", round(metrics["topic_probe_chunk_auc"], 3))

    out = root / "validation" / "results"
    out.mkdir(parents=True, exist_ok=True)
    with open(out / f"doc_scores{sfx}.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(doc_rows[0].keys()))
        w.writeheader()
        w.writerows(doc_rows)
    with open(out / f"chunk_scores{sfx}.csv", "w", newline="", encoding="utf-8") as fh:
        cols = ["doc_id", "group", "work_id", "family", "chunk", "fold", "sec_types"] + \
               [f"{p}_{c}" for p in profiles for c in comps] + [f"{p}_stacked" for p in profiles]
        w = csv.writer(fh)
        w.writerow(cols)
        for i, c in enumerate(chunks):
            w.writerow([c["doc_id"], c["group"], c["work_id"], c["family"], c["chunk"], int(folds[i]),
                        ";".join(c["sec_types"])] +
                       [round(float(oof[p][cc][i]), 5) for p in profiles for cc in comps] +
                       [round(float(stacked[p][i]), 5) for p in profiles])

    # final models on all data
    fz = Featurizer().fit(chunks)
    M = fz.transform(chunks)
    final = {"featurizer": fz, "profiles": {}, "stackers": {}, "profile_groups": PROFILE_GROUPS,
             "components": comps, "created": time.strftime("%Y-%m-%d %H:%M"), "tag": a.tag,
             "extra": a.extra, "held_out": held_out}
    for p in profiles:
        y = labels_for(chunks, PROFILE_GROUPS[p])
        lab = np.where(y >= 0)[0]
        final["profiles"][p] = ProfileModel(p).fit(take(M, lab), y[lab], W[lab])
        st = Stacker(comps).fit({c: oof[p][c][lab] for c in comps}, y[lab])
        final["stackers"][p] = st
        metrics[p]["stacker_weights"] = st.weights()
    final["feature_names"] = fz.names
    (root / "evaluator" / "models").mkdir(parents=True, exist_ok=True)
    joblib.dump(final, root / "evaluator" / "models" / f"clayvaluator{sfx}.joblib", compress=3)
    (out / f"metrics{sfx}.json").write_text(json.dumps(metrics, indent=1), encoding="utf-8")
    print(json.dumps({p: {k: (round(v, 3) if isinstance(v, float) else v) for k, v in metrics[p].items()
                          if k in ("chunk_auc", "doc_auc", "doc_eer", "doc_tpr_at_5fpr", "doc_auc_vs")}
                      for p in profiles + ["blend"]}, indent=1))
    print(f"done in {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
