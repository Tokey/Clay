"""Grade module test T03 (analysis) independently of the test agent.

1. Reproducibility: rerun out/analysis/analyze.py and compare the new results.json with the saved one.
2. Schema: check results.json against templates/results.schema.json (a hand-written subset of JSON Schema checks).
3. Correctness: recompute reference statistics from the raw CSV (exclusions, per-participant means, 95% t CIs,
   one-way within-subjects ANOVA, paired t-tests, dz) and match every agent entry of those kinds to a reference value.
4. Writes tests/T03/grade.json and prints a summary.

    python tests/T03/verify.py
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

T = Path(__file__).resolve().parent
OUT = T / (__import__("os").environ.get("T03_OUT", "out"))
SCHEMA = T.parents[1] / "skill" / "lexiclay" / "templates" / "results.schema.json"
LEVELS = [0, 50, 100, 150, 200]


def reference() -> dict[str, float]:
    d = pd.read_csv(T / "data" / "rounds.csv")
    ref: dict[str, float] = {}
    counts = d.groupby("participant").size()
    complete = counts[counts == 15].index
    ref["n_recruited"] = d.participant.nunique()
    ref["n_complete"] = len(complete)
    d = d[d.participant.isin(complete)]
    ref["n_away_rounds"] = int((d.clicks == 0).sum())
    d = d[d.clicks > 0].copy()
    ref["n_rounds_analyzed"] = len(d)
    d["accuracy"] = d.hits / d.clicks * 100
    d["latency_error"] = d.measured_latency_ms - d.added_latency_ms
    pp = d.groupby(["participant", "added_latency_ms"]).mean(numeric_only=True).reset_index()
    for m in ["score", "accuracy", "qoe_1_5", "hits", "measured_latency_ms"]:
        wide = pp.pivot(index="participant", columns="added_latency_ms", values=m)[LEVELS]
        for lv in LEVELS:
            x = wide[lv].to_numpy()
            n = len(x)
            mean, sd = x.mean(), x.std(ddof=1)
            h = stats.t.ppf(0.975, n - 1) * sd / math.sqrt(n)
            ref[f"{m}_mean_{lv}"], ref[f"{m}_sd_{lv}"] = mean, sd
            ref[f"{m}_ci_lo_{lv}"], ref[f"{m}_ci_hi_{lv}"], ref[f"{m}_ci_half_{lv}"] = mean - h, mean + h, h
        # one-way within-subjects ANOVA
        y = wide.to_numpy()
        n, k = y.shape
        gm = y.mean()
        ss_c = n * ((y.mean(0) - gm) ** 2).sum()
        ss_s = k * ((y.mean(1) - gm) ** 2).sum()
        ss_e = ((y - gm) ** 2).sum() - ss_c - ss_s
        df1, df2 = k - 1, (k - 1) * (n - 1)
        F = (ss_c / df1) / (ss_e / df2)
        ref[f"{m}_anova_F"], ref[f"{m}_anova_p"] = F, stats.f.sf(F, df1, df2)
        ref[f"{m}_anova_eta2p"] = ss_c / (ss_c + ss_e)
        # Greenhouse-Geisser epsilon
        S = np.cov(y, rowvar=False)
        C = np.eye(k) - 1 / k
        Sc = C @ S @ C
        eps = np.trace(Sc) ** 2 / ((k - 1) * np.sum(Sc ** 2))
        ref[f"{m}_gg_eps"] = eps
        ref[f"{m}_anova_p_gg"] = stats.f.sf(F, df1 * eps, df2 * eps)
        for a, b in list(combinations(LEVELS, 2)):
            diff = wide[b] - wide[a]
            t, p = stats.ttest_rel(wide[b], wide[a])
            ref[f"{m}_t_{a}_vs_{b}"], ref[f"{m}_p_{a}_vs_{b}"] = t, p
            ref[f"{m}_dz_{a}_vs_{b}"] = diff.mean() / diff.std(ddof=1)
            ref[f"{m}_diff_{a}_vs_{b}"] = diff.mean()
            ref[f"{m}_pct_{a}_vs_{b}"] = (wide[b].mean() - wide[a].mean()) / wide[a].mean() * 100
            for fam in (4, 6, 10):
                ref[f"{m}_pbonf{fam}_{a}_vs_{b}"] = min(1.0, p * fam)
        # linear and exponential fits through condition means
        xs, ms = np.array(LEVELS, float), wide.mean().to_numpy()
        lr = stats.linregress(xs, ms)
        ref[f"{m}_lin_slope"], ref[f"{m}_lin_icpt"], ref[f"{m}_lin_r2"] = lr.slope, lr.intercept, lr.rvalue ** 2
        ref[f"{m}_lin_slope_per100"] = lr.slope * 100
        if (ms > 0).all():
            le = stats.linregress(xs, np.log(ms))
            pred = np.exp(le.intercept) * np.exp(le.slope * xs)
            ref[f"{m}_exp_a"], ref[f"{m}_exp_b"] = math.exp(le.intercept), le.slope
            ref[f"{m}_exp_r2"] = 1 - ((ms - pred) ** 2).sum() / ((ms - ms.mean()) ** 2).sum()
    dm = pd.read_csv(T / "data" / "demographics.csv")
    dm = dm[dm.participant.isin(complete)]
    for c in ["age", "gaming_hours_per_week", "self_rated_skill_1_5"]:
        ref[f"demo_{c}_mean"], ref[f"demo_{c}_sd"] = dm[c].mean(), dm[c].std(ddof=1)
        ref[f"demo_{c}_min"], ref[f"demo_{c}_max"] = dm[c].min(), dm[c].max()
        ref[f"demo_{c}_median"] = dm[c].median()
    for g, c in dm.gender.value_counts().items():
        ref[f"demo_gender_{g}"] = c
        ref[f"demo_gender_{g}_pct"] = c / len(dm) * 100
    lat = d.latency_error
    ref["latency_base_mean"], ref["latency_base_sd"] = lat.mean(), lat.std(ddof=1)
    return ref


def close(a: float, b: float) -> bool:
    return math.isclose(a, b, rel_tol=2e-3, abs_tol=5e-4)


def check_schema(res: dict) -> list[str]:
    sch = json.loads(SCHEMA.read_text(encoding="utf-8"))
    ent_def = sch["$defs"]["entry"]
    props, kinds = ent_def["properties"], set(ent_def["properties"]["kind"]["enum"])
    errs = []
    for k in sch["required"]:
        if k not in res:
            errs.append(f"top-level key missing: {k}")
    for k in res:
        if k not in sch["properties"]:
            errs.append(f"top-level key not allowed: {k}")
    import re
    for name, e in res.get("entries", {}).items():
        if not re.match(r"^[a-z][a-z0-9_]*$", name):
            errs.append(f"{name}: bad name")
        for r in ent_def["required"]:
            if r not in e:
                errs.append(f"{name}: missing {r}")
        for k in e:
            if k not in props:
                errs.append(f"{name}: key not allowed: {k}")
        if e.get("kind") not in kinds:
            errs.append(f"{name}: bad kind {e.get('kind')}")
        if not isinstance(e.get("value"), (int, float)) or isinstance(e.get("value"), bool):
            errs.append(f"{name}: value not a number")
        if "p" in e and not (0 <= e["p"] <= 1):
            errs.append(f"{name}: p out of range")
        if "ci" in e and (len(e["ci"]) != 2 or e["ci"][0] > e["ci"][1]):
            errs.append(f"{name}: bad ci")
        if "effect" in e and not {"name", "value"} <= set(e["effect"]):
            errs.append(f"{name}: effect needs name and value")
    return errs


def numbers_of(e: dict) -> list[tuple[str, float]]:
    out = [("value", e["value"])]
    for k in ("sd", "median", "p"):
        if isinstance(e.get(k), (int, float)):
            out.append((k, e[k]))
    if isinstance(e.get("ci"), list):
        out += [("ci_lo", e["ci"][0]), ("ci_hi", e["ci"][1])]
    if isinstance(e.get("effect"), dict):
        out.append(("effect", e["effect"].get("value")))
    return [(k, v) for k, v in out if isinstance(v, (int, float))]


def main() -> int:
    grade: dict = {}
    res_p = OUT / "results.json"
    saved = json.loads(res_p.read_text(encoding="utf-8"))
    # 1 reproducibility
    backup = T / "results.saved.json"
    shutil.copy(res_p, backup)
    run = subprocess.run([sys.executable, str(OUT / "analysis" / "analyze.py")], cwd=OUT / "analysis",
                         capture_output=True, text=True)
    rerun = json.loads(res_p.read_text(encoding="utf-8")) if res_p.exists() else {}
    shutil.copy(backup, res_p)
    backup.unlink()
    diffs = [k for k in set(saved.get("entries", {})) | set(rerun.get("entries", {}))
             if saved["entries"].get(k, {}).get("value") != rerun.get("entries", {}).get(k, {}).get("value")]
    grade["reproducible"] = run.returncode == 0 and not diffs
    grade["rerun_stderr"] = run.stderr[-800:]
    grade["rerun_value_diffs"] = diffs[:20]
    # 2 schema
    grade["schema_errors"] = check_schema(saved)
    # 3 correctness
    ref = reference()
    rv = list(ref.items())
    unmatched, matched = [], 0
    checked_kinds = {"descriptive", "test", "effect", "fit", "comparison", "count", "measurement"}
    for name, e in saved["entries"].items():
        if e.get("kind") not in checked_kinds:
            continue
        for field, v in numbers_of(e):
            hit = [rk for rk, x in rv if close(v, x) or close(abs(v), abs(x))]
            if hit:
                matched += 1
            elif not (field == "value" and e.get("kind") in ("count",) and float(v).is_integer() and v <= 400):
                unmatched.append(f"{name}.{field} = {v}")
    grade["numbers_matched"] = matched
    grade["numbers_unmatched"] = unmatched
    grade["n_entries"] = len(saved["entries"])
    grade["entries_by_kind"] = pd.Series([e.get("kind") for e in saved["entries"].values()]).value_counts().to_dict()
    (T / "grade.json").write_text(json.dumps(grade, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: (v if not isinstance(v, list) or len(v) < 15 else v[:15] + ["..."]) for k, v in grade.items()},
                     indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
