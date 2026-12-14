"""Calibrate the statistical advice on the authors' own papers.

    python -m clayvaluator.calibrate --root "H:/Project Clay/Clay" [--extra validation/generated/dev ...]

For every interpretable feature (diagnose.FEATURE_ADVICE) and level (whole document, or one
section type), a profile's band is the 5th-95th percentile of its genuine values. A value outside
the band gets a severity: the distance beyond the band divided by the band's half-width
(p95 - median above, median - p05 below), plus one, so severity 1 means "just outside the band".
Rate features (counts per 1k words) are only reported high when the text has at least two
occurrences, so a single em dash in a 300-word section is not an action.

The two profiles are weighted 0.6 (student) / 0.4 (advisor), the user's priority. A feature is
reported when the weighted severity reaches T. T is chosen so that genuine papers, judged against
bands built without their own work family (leave-one-family-out), get about two reports or fewer
on average; the same T is then applied to the LLM texts to check that the advice points at real
differences (they should get many more reports).

Writes evaluator/models/advice_calib.json (bands per profile, level and feature; T; the
validation numbers) and validation/results/advice_calibration.csv (reports per document).
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import math
from pathlib import Path

import numpy as np

from .diagnose import FEATURE_ADVICE

PROFILES = {"tokey": {"tokey_first"}, "claypool": {"claypool_first", "claypool_lab"}}
WEIGHTS = (("tokey", 0.6), ("claypool", 0.4))
GENUINE = {"tokey_first", "claypool_first", "claypool_lab"}
MIN_SEC_WORDS = 300
QS = (5, 50, 95)


def is_rate(f: str) -> bool:
    return f.startswith("raw_") or f.endswith("_rate") or f.startswith("trans_")


def _num(x):
    try:
        v = float(x)
        return None if math.isnan(v) else v
    except (TypeError, ValueError):
        return None


def band(vals):
    v = np.array([x for x in vals if x is not None], dtype=float)
    if len(v) < 4:
        return None
    p05, p50, p95 = (float(np.percentile(v, q)) for q in QS)
    return dict(n=int(len(v)), p05=p05, p50=p50, p95=p95)


def severity(x: float, b: dict, f: str, n_words: float) -> float:
    """Signed severity: 0 inside the band, >= 1 above it, <= -1 below it."""
    if b is None or x is None:
        return 0.0
    if x > b["p95"]:
        if is_rate(f) and n_words:
            if x * n_words / 1000.0 < 1.5:  # fewer than two occurrences
                return 0.0
            floor = 1000.0 / n_words  # one occurrence, as a rate
        else:
            floor = 1e-9
        half = max(b["p95"] - b["p50"], floor, 1e-9)
        return 1.0 + (x - b["p95"]) / half
    if x < b["p05"]:
        half = max(b["p50"] - b["p05"], 1e-9)
        return -(1.0 + (b["p05"] - x) / half)
    return 0.0


def weighted(sev: dict) -> float:
    tot = sum(w for p, w in WEIGHTS if p in sev)
    if not tot:
        return 0.0
    s = sum(w * sev[p] for p, w in WEIGHTS if p in sev) / tot
    # only report when the profiles agree on the direction (or one is silent)
    signs = {math.copysign(1, v) for v in sev.values() if v}
    return s if len(signs) <= 1 else 0.0


def load(root: Path, extra=()):
    fdir = root / "analysis" / "features"
    docs = list(csv.DictReader(open(fdir / "doc_features.csv", encoding="utf-8")))
    secs = list(csv.DictReader(open(fdir / "section_features.csv", encoding="utf-8")))
    if extra:
        from .profiles import extra_rows
        d2, _, s2 = extra_rows(root, extra)
        docs += d2
        secs += s2
    return docs, secs


def family_map(root: Path) -> dict:
    fam = {}
    p = root / "validation" / "results" / "doc_scores_dev.csv"
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8")):
            fam[r["doc_id"]] = r["family"]
    return fam


def build_bands(docs, secs, groups, feats, exclude_family=None, fam=None):
    def keep(r):
        return r["group"] in groups and (exclude_family is None or fam.get(r["doc_id"], r["work_id"]) != exclude_family)
    seen, drows = set(), []
    for r in sorted(docs, key=lambda r: -float(r.get("n_words") or 0)):
        if keep(r) and r["work_id"] not in seen:
            seen.add(r["work_id"])
            drows.append(r)
    out = {"doc": {}, "section": collections.defaultdict(dict)}
    for f in feats:
        b = band([_num(r.get(f)) for r in drows])
        if b:
            out["doc"][f] = b
    by_sec = collections.defaultdict(list)
    for r in secs:
        if keep(r) and float(r.get("n_words") or 0) >= MIN_SEC_WORDS:
            by_sec[r["sec_type"]].append(r)
    for st, rows in by_sec.items():
        for f in feats:
            b = band([_num(r.get(f)) for r in rows])
            if b:
                out["section"][st][f] = b
    out["section"] = dict(out["section"])
    return out


def doc_reports(doc_row, sec_rows, bands_by_prof, feats):
    """List of (level, feature, weighted severity) for one document."""
    rep = []
    nw = float(doc_row.get("n_words") or 0)
    for f in feats:
        x = _num(doc_row.get(f))
        sev = {p: severity(x, bands_by_prof[p]["doc"].get(f), f, nw) for p, _ in WEIGHTS if bands_by_prof.get(p)}
        rep.append(("document", f, weighted(sev)))
    for s in sec_rows:
        sw = float(s.get("n_words") or 0)
        if sw < MIN_SEC_WORDS:
            continue
        st = s["sec_type"]
        for f in feats:
            x = _num(s.get(f))
            sev = {p: severity(x, bands_by_prof[p]["section"].get(st, {}).get(f), f, sw)
                   for p, _ in WEIGHTS if bands_by_prof.get(p)}
            rep.append((st, f, weighted(sev)))
    return rep


def main(argv=None):
    ap = argparse.ArgumentParser(prog="clayvaluator.calibrate")
    ap.add_argument("--root", required=True)
    ap.add_argument("--extra", nargs="*", default=[])
    ap.add_argument("--target", type=float, default=2.0, help="mean reports per genuine paper")
    a = ap.parse_args(argv)
    root = Path(a.root)
    docs, secs = load(root, a.extra)
    fam = family_map(root)
    feats = [f for f, v in FEATURE_ADVICE.items() if (v[2] or v[3])]
    full = {p: build_bands(docs, secs, g, feats) for p, g in PROFILES.items()}
    secs_by_doc = collections.defaultdict(list)
    for s in secs:
        secs_by_doc[s["doc_id"]].append(s)
    # one document per work (the longest) for validation
    seen, vdocs = set(), []
    for r in sorted(docs, key=lambda r: -float(r.get("n_words") or 0)):
        key = (r["group"].startswith("llm") and r["doc_id"]) or r["work_id"]
        if key in seen or float(r.get("n_words") or 0) < 1500:
            continue
        if r["group"] in GENUINE or r["group"].startswith("llm") or r["group"] == "impostor":
            seen.add(key)
            vdocs.append(r)
    sev_lists = {}
    cache = {}
    for r in vdocs:
        if r["group"] in GENUINE:
            f_ = fam.get(r["doc_id"], "work:" + r["work_id"])
            if f_ not in cache:
                cache[f_] = {p: build_bands(docs, secs, g, feats, exclude_family=f_, fam=fam) for p, g in PROFILES.items()}
            bands = cache[f_]
        else:
            bands = full
        sev_lists[r["doc_id"]] = [abs(s) for _, _, s in doc_reports(r, secs_by_doc[r["doc_id"]], bands, feats)]
    gen_ids = [r["doc_id"] for r in vdocs if r["group"] in GENUINE]
    tok_ids = [r["doc_id"] for r in vdocs if r["group"] == "tokey_first"]

    def mean_reports(ids, T):
        return float(np.mean([sum(1 for s in sev_lists[i] if s >= T) for i in ids])) if ids else float("nan")

    T = 1.0
    while T < 20 and max(mean_reports(gen_ids, T), mean_reports(tok_ids, T)) > a.target:
        T = round(T + 0.05, 2)
    groups = collections.defaultdict(list)
    for r in vdocs:
        groups[r["group"]].append(r["doc_id"])
    summary = {g: dict(n=len(ids), mean_reports=round(mean_reports(ids, T), 2),
                       median_reports=float(np.median([sum(1 for s in sev_lists[i] if s >= T) for i in ids])))
               for g, ids in sorted(groups.items())}
    out = dict(T=T, weights=dict(WEIGHTS), min_section_words=MIN_SEC_WORDS, quantiles=list(QS),
               validation=summary, bands=full,
               note="severity = 1 + distance beyond the 5-95% band / band half-width; reported when weighted severity >= T")
    (root / "evaluator" / "models" / "advice_calib.json").write_text(json.dumps(out), encoding="utf-8")
    with open(root / "validation" / "results" / "advice_calibration.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["doc_id", "group", "reports_at_T"])
        for r in vdocs:
            w.writerow([r["doc_id"], r["group"], sum(1 for s in sev_lists[r["doc_id"]] if s >= T)])
    print("mean reports per paper at several thresholds:")
    print("  T     " + "  ".join(f"{g[:13]:>13}" for g in sorted(groups)))
    for t in (1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0):
        print(f"  {t:<5} " + "  ".join(f"{mean_reports(groups[g], t):>13.2f}" for g in sorted(groups)))
    print(f"T = {T}")
    for g, s in summary.items():
        print(f"  {g:<16} n={s['n']:<4} mean reports {s['mean_reports']:<6} median {s['median_reports']}")


if __name__ == "__main__":
    main()
