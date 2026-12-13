"""Analysis for T03 (synthetic latency / QoE study). Writes ../results.json.

Run: python analyze.py
"""
import json
import math
import os
import sys

import numpy as np
import pandas as pd
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
DATA = os.path.join(os.path.dirname(OUT), "data")
SRC = "analysis/analyze.py"
LEVELS = [0, 50, 100, 150, 200]
ALPHA = 0.05
E = {}


def put(name, kind, value, source, **kw):
    assert name not in E, name
    assert name[0].isalpha() and name == name.lower() and name.replace("_", "").isalnum(), name
    E[name] = {"kind": kind, "value": float(value), "source": f"{SRC}:{source}", **kw}


def ci95(x):
    x = np.asarray(x, float)
    n = len(x)
    m = x.mean()
    s = x.std(ddof=1)
    h = stats.t.ppf(0.975, n - 1) * s / math.sqrt(n)
    return m, s, [m - h, m + h], n


# ------------------------------------------------------------------ load and clean
rounds = pd.read_csv(os.path.join(DATA, "rounds.csv"))
demo = pd.read_csv(os.path.join(DATA, "demographics.csv"))
n_recruited = demo.participant.nunique()
n_rows_all = len(rounds)

# Rule 1: incomplete sessions (fewer than 15 rounds, or a level never played).
per_p = rounds.groupby("participant").size()
incomplete = per_p[per_p < 15].index.tolist()
rows_incomplete = int(rounds.participant.isin(incomplete).sum())
rounds = rounds[~rounds.participant.isin(incomplete)].copy()
demo_an = demo[~demo.participant.isin(incomplete)].copy()

# Rule 2: rounds with no clicks logged (no play recorded).
bad = rounds.clicks == 0
n_bad = int(bad.sum())
rounds = rounds[~bad].copy()
n_rounds = len(rounds)
participants = sorted(rounds.participant.unique())
N = len(participants)

rounds["accuracy"] = rounds.hits / rounds.clicks * 100.0
MEASURES = {"qoe": ("qoe_1_5", "1-5"), "score": ("score", "points"), "accuracy": ("accuracy", "%")}

put("n_recruited", "count", n_recruited, "clean", n_unit="participants")
put("n_participants_excluded", "count", len(incomplete), "clean", n=n_recruited, n_unit="participants",
    note="incomplete session: " + ",".join(incomplete) + f" completed {rows_incomplete} of 15 rounds and never played 200 ms")
put("n_rounds_excluded_incomplete", "count", rows_incomplete, "clean", n=n_rows_all, n_unit="rounds",
    note="rounds of the participant with an incomplete session")
put("n_rounds_excluded_noclicks", "count", n_bad, "clean", n=n_rows_all - rows_incomplete, n_unit="rounds",
    note="rounds with 0 clicks logged, so no play was recorded")
put("n_participants", "count", N, "clean", n_unit="participants")
put("n_rounds_analyzed", "count", n_rounds, "clean", n_unit="rounds")
put("n_levels", "design", len(LEVELS), "design")
put("n_rounds_per_level", "design", 3, "design")
put("n_rounds_per_participant", "design", 15, "design")
for L in LEVELS:
    put(f"design_latency_ms_{L}", "design", L, "design", unit="ms", conditions={"added_latency": L})

# ------------------------------------------------------------------ testbed check (Step 1)
chk = rounds.groupby("added_latency_ms").measured_latency_ms
base_mean = float(rounds[rounds.added_latency_ms == 0].measured_latency_ms.mean())
sds = []
devs = []
for L in LEVELS:
    x = rounds[rounds.added_latency_ms == L].measured_latency_ms.values
    cond = {"added_latency": L}
    put(f"check_latency_{L}ms_mean", "measurement", x.mean(), "testbed", unit="ms", n=len(x), n_unit="rounds",
        sd=x.std(ddof=1), conditions=cond)
    put(f"check_latency_{L}ms_sd", "measurement", x.std(ddof=1), "testbed", unit="ms", n=len(x), n_unit="rounds",
        conditions=cond)
    put(f"check_latency_{L}ms_min", "measurement", x.min(), "testbed", unit="ms", n=len(x), n_unit="rounds", conditions=cond)
    put(f"check_latency_{L}ms_max", "measurement", x.max(), "testbed", unit="ms", n=len(x), n_unit="rounds", conditions=cond)
    sds.append(x.std(ddof=1))
    if L > 0:
        dev = abs((x.mean() - base_mean) - L) / L * 100
        devs.append(dev)
        put(f"check_latency_{L}ms_dev_pct", "comparison", dev, "testbed", unit="%",
            note="deviation of (measured mean minus the 0 ms mean) from the added level, percent of the level",
            conditions=cond)
        assert dev < 1.0, ("reconciliation 7", L, dev)
put("check_latency_sd_lowest", "measurement", min(sds), "testbed", unit="ms", n_unit="rounds",
    note="lowest SD of measured latency across the five levels")
put("check_latency_sd_highest", "measurement", max(sds), "testbed", unit="ms", n_unit="rounds",
    note="highest SD of measured latency across the five levels")
put("check_latency_dev_pct_max", "comparison", max(devs), "testbed", unit="%",
    note="largest deviation across the four non-zero levels")
put("check_frame_rate", "design", 144, "design", unit="f/s")
put("check_frame_time", "design", 1000 / 144, "design", unit="ms", note="1000 / 144")

# ------------------------------------------------------------------ demographics
d = demo_an
put("age_mean", "descriptive", d.age.mean(), "demographics", unit="years", n=N, n_unit="participants", sd=d.age.std(ddof=1))
put("age_sd", "descriptive", d.age.std(ddof=1), "demographics", unit="years", n=N, n_unit="participants")
put("age_min", "descriptive", d.age.min(), "demographics", unit="years", n=N, n_unit="participants")
put("age_max", "descriptive", d.age.max(), "demographics", unit="years", n=N, n_unit="participants")
for g in ["male", "female", "non-binary"]:
    put("gender_" + g.replace("-", "_"), "count", (d.gender == g).sum(), "demographics", n_unit="participants")
put("skill_mean", "descriptive", d.self_rated_skill_1_5.mean(), "demographics", unit="1-5", n=N, n_unit="participants",
    sd=d.self_rated_skill_1_5.std(ddof=1))
put("skill_sd", "descriptive", d.self_rated_skill_1_5.std(ddof=1), "demographics", unit="1-5", n=N, n_unit="participants")
put("gaming_hours_mean", "descriptive", d.gaming_hours_per_week.mean(), "demographics", unit="hours per week", n=N,
    n_unit="participants", sd=d.gaming_hours_per_week.std(ddof=1), median=d.gaming_hours_per_week.median())
put("gaming_hours_sd", "descriptive", d.gaming_hours_per_week.std(ddof=1), "demographics", unit="hours per week",
    n=N, n_unit="participants")
put("gaming_hours_median", "descriptive", d.gaming_hours_per_week.median(), "demographics", unit="hours per week",
    n=N, n_unit="participants")

# ------------------------------------------------------------------ aggregate: one value per participant per level
PM = {}  # measure -> DataFrame participants x levels
for m, (col, unit) in MEASURES.items():
    PM[m] = rounds.pivot_table(index="participant", columns="added_latency_ms", values=col, aggfunc="mean").loc[participants, LEVELS]
    assert PM[m].notna().all().all()

for m, (col, unit) in MEASURES.items():
    for L in LEVELS:
        x = PM[m][L].values
        mean, sd, ci, n = ci95(x)
        put(f"{m}_mean_{L}ms", "descriptive", mean, "summarize", unit=unit, n=n, n_unit="participants", sd=sd,
            median=float(np.median(x)), ci=ci, conditions={"added_latency": L, "measure": m})
        assert ci[0] <= mean <= ci[1] and abs((mean - ci[0]) - (ci[1] - mean)) < 1e-9
        assert n == N


# ------------------------------------------------------------------ omnibus, sphericity
def mauchly_gg(Y):
    n, k = Y.shape
    p = k - 1
    # Helmert contrasts, orthonormal
    C = np.zeros((p, k))
    for i in range(p):
        C[i, : i + 1] = 1.0
        C[i, i + 1] = -(i + 1)
        C[i] /= np.linalg.norm(C[i])
    S = np.cov(Y, rowvar=False)
    A = C @ S @ C.T
    W = np.linalg.det(A) / (np.trace(A) / p) ** p
    f = 1 - (2 * p * p + p + 2) / (6 * p * (n - 1))
    chi2 = -(n - 1) * f * math.log(W)
    df = p * (p + 1) / 2 - 1
    pv = stats.chi2.sf(chi2, df)
    eps = np.trace(A) ** 2 / (p * np.trace(A @ A))
    return W, chi2, df, pv, eps


def rm_anova(Y):
    n, k = Y.shape
    gm = Y.mean()
    ss_cond = n * ((Y.mean(0) - gm) ** 2).sum()
    ss_subj = k * ((Y.mean(1) - gm) ** 2).sum()
    ss_tot = ((Y - gm) ** 2).sum()
    ss_err = ss_tot - ss_cond - ss_subj
    df1, df2 = k - 1, (k - 1) * (n - 1)
    F = (ss_cond / df1) / (ss_err / df2)
    return F, df1, df2, ss_cond / (ss_cond + ss_err)


SPH = {}
for m in MEASURES:
    Y = PM[m].values
    F, df1, df2, eta = rm_anova(Y)
    W, mchi, mdf, mp, eps = mauchly_gg(Y)
    SPH[m] = mp < ALPHA
    p_unc = stats.f.sf(F, df1, df2)
    put(f"{m}_mauchly_latency", "test", W, "omnibus", test="Mauchly's test of sphericity", stat_name="W", df=mdf,
        p=mp, n=N, n_unit="participants", note=f"chi2 = {mchi:.2f}")
    put(f"{m}_gg_epsilon_latency", "effect", eps, "omnibus",
        note="Greenhouse-Geisser epsilon", n=N, n_unit="participants")
    if SPH[m]:
        d1, d2 = df1 * eps, df2 * eps
        p_rep = stats.f.sf(F, d1, d2)
        note = "Greenhouse-Geisser corrected df and p (Mauchly p < 0.05); uncorrected p = %.6f" % p_unc
        df_rep = [d1, d2]
    else:
        p_rep, df_rep, note = p_unc, [df1, df2], "sphericity not rejected; uncorrected df"
    put(f"{m}_anova_latency", "test", F, "omnibus", test="one-way within-subjects ANOVA", stat_name="F", df=df_rep, p=p_rep,
        effect={"name": "eta2p", "value": eta}, n=N, n_unit="participants", note=note,
        conditions={"measure": m})

# ------------------------------------------------------------------ Friedman for QoE (rating, robustness)
chi, pf = stats.friedmanchisquare(*[PM["qoe"][L].values for L in LEVELS])
put("qoe_friedman_latency", "test", chi, "omnibus", test="Friedman test", stat_name="chi2", df=len(LEVELS) - 1, p=pf,
    n=N, n_unit="participants", note="robustness check on per-participant mean QoE")

# ------------------------------------------------------------------ baseline contrasts (0 ms vs each level)
FAM = [L for L in LEVELS if L > 0]
K = len(FAM)
corr = f"Bonferroni ({K} comparisons)"
put("alpha_bonferroni_4", "design", ALPHA / K, "paired_tests", note="0.05 / 4")
put("alpha", "design", ALPHA, "paired_tests")
SIGN = {}
for m, (col, unit) in MEASURES.items():
    a = PM[m][0].values
    nsig = 0
    for L in FAM:
        b = PM[m][L].values
        diff = b - a
        t, p = stats.ttest_rel(b, a)
        dz = diff.mean() / diff.std(ddof=1)
        pc = min(1.0, p * K)
        assert pc >= p
        sig = p < ALPHA / K
        SIGN[(m, L)] = sig
        nsig += sig
        ea, eb = f"{m}_mean_0ms", f"{m}_mean_{L}ms"
        assert math.copysign(1, t) == math.copysign(1, dz)
        put(f"{m}_paired_0_vs_{L}", "test", t, "paired_tests", test="paired t-test", stat_name="t", df=N - 1, p=p,
            correction=corr, effect={"name": "dz", "value": dz}, of=[ea, eb], n=N, n_unit="participants",
            conditions={"measure": m, "added_latency": L},
            note=f"Bonferroni-adjusted p = {pc:.6f}; dz = mean(b - a) / SD(b - a)")
        put(f"{m}_p_bonferroni_0_vs_{L}", "test", pc, "paired_tests", p=pc, test="paired t-test", stat_name="t",
            correction=corr, note="Bonferroni-adjusted p stored as value", of=[ea, eb])
        put(f"{m}_diff_0_to_{L}", "comparison", diff.mean(), "changes", unit=unit if m != "accuracy" else "percentage points",
            of=[ea, eb], formula="b - a", n=N, n_unit="participants")
        pct = (E[eb]["value"] - E[ea]["value"]) / E[ea]["value"] * 100
        put(f"{m}_pct_change_0_to_{L}", "comparison", pct, "changes", unit="%", of=[ea, eb],
            formula="(b - a) / a * 100")
        assert abs(pct - (E[eb]["value"] - E[ea]["value"]) / E[ea]["value"] * 100) < 1e-9
        pct_abs = abs(pct)
        put(f"{m}_pct_change_abs_0_to_{L}", "comparison", pct_abs, "changes", unit="%", of=[ea, eb],
            formula="abs((b - a) / a * 100)", note="positive number for 'lower' wording")
    put(f"{m}_n_sig_baseline", "count", nsig, "paired_tests", n=K, n_unit="comparisons",
        note="contrasts with raw p below 0.05 / 4")
    # adjacent step of the manipulation: does the drop continue? (descriptive only)

# adjacent steps (descriptive size of each step of the manipulation)
for m, (col, unit) in MEASURES.items():
    for a_, b_ in zip(LEVELS[:-1], LEVELS[1:]):
        ea, eb = f"{m}_mean_{a_}ms", f"{m}_mean_{b_}ms"
        put(f"{m}_step_abs_{a_}_to_{b_}", "comparison", abs(E[eb]["value"] - E[ea]["value"]),
            "changes", unit=unit if m != "accuracy" else "percentage points", of=[ea, eb],
            formula="abs(b - a)", note="size of the drop between adjacent levels")

# ------------------------------------------------------------------ fits through condition means
xs = np.array(LEVELS, float)
for m, (col, unit) in MEASURES.items():
    ys = np.array([E[f"{m}_mean_{L}ms"]["value"] for L in LEVELS])
    r = stats.linregress(xs, ys)
    put(f"{m}_fit_latency", "fit", r.slope, "fit_models", model="linear",
        params={"slope": r.slope, "intercept": r.intercept}, r2=r.rvalue ** 2, p=r.pvalue, n=len(xs), n_unit="conditions",
        df=len(xs) - 2, conditions={"measure": m})
    put(f"{m}_slope_per_10ms", "comparison", r.slope * 10, "fit_models",
        unit=unit if m != "accuracy" else "percentage points", of=[f"{m}_fit_latency"], formula="slope * 10")
    put(f"{m}_slope_per_10ms_abs", "comparison", abs(r.slope * 10), "fit_models",
        unit=unit if m != "accuracy" else "percentage points", of=[f"{m}_fit_latency"], formula="abs(slope * 10)")
    put(f"{m}_intercept_latency", "fit", r.intercept, "fit_models", model="linear", n=len(xs), n_unit="conditions",
        params={"intercept": r.intercept}, note="intercept of the linear fit (value at 0 ms added)")

# ------------------------------------------------------------------ reconciliation
for name, e in E.items():
    if e["kind"] == "test" and e.get("test") == "paired t-test" and "df" in e:
        assert e["df"] == N - 1, name
    if e["kind"] == "test" and "effect" in e and e.get("stat_name") == "t":
        assert math.copysign(1, e["value"]) == math.copysign(1, e["effect"]["value"]), name
    if e["kind"] == "comparison" and e.get("formula") == "(b - a) / a * 100":
        a, b = (E[k]["value"] for k in e["of"])
        assert abs((b - a) / a * 100 - e["value"]) < 1e-9, name
    if e["kind"] == "fit" and "r2" in e:
        assert 0 <= e["r2"] <= 1 and e["n"] >= 3, name
assert N + len(incomplete) == n_recruited
assert E["n_rounds_analyzed"]["value"] == n_rows_all - rows_incomplete - n_bad
assert sum(int(E[f"gender_{g}"]["value"]) for g in ["male", "female", "non_binary"]) == N

out = {"study": "added-latency-qoe-synthetic", "generated_by": SRC,
       "data": ["data/rounds.csv", "data/demographics.csv"], "entries": E}
with open(os.path.join(OUT, "results.json"), "w") as f:
    json.dump(out, f, indent=1)
print("wrote", len(E), "entries; N =", N, "rounds =", n_rounds)
