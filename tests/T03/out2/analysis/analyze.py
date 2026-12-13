"""Analysis for the T03 latency study (synthetic data). Reads the two CSVs, cleans, writes results.json.

Run: python analysis/analyze.py   (paths are absolute; the script writes ../results.json)
"""
import json
import math
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
DATA = Path(r"H:\Project Clay\tests\T03\data")
SRC = "analysis/analyze.py"
LEVELS = [0, 50, 100, 150, 200]
MEASURES = {  # name -> (column or derived, unit, decimals note)
    "qoe": "1-5",
    "score": "points",
    "accuracy": "%",
}
E = {}


def put(name, kind, value, source, **kw):
    assert name not in E, name
    assert name.replace("_", "").isalnum() and name.islower() and name[0].isalpha(), name
    E[name] = {"kind": kind, "value": float(value), "source": f"{SRC}:{source}", **kw}


def ci95(x):
    x = np.asarray(x, float)
    n, m, s = len(x), x.mean(), x.std(ddof=1)
    h = stats.t.ppf(0.975, n - 1) * s / math.sqrt(n)
    return m, s, [m - h, m + h], n


# ---------------------------------------------------------------- load and clean
rounds_raw = pd.read_csv(DATA / "rounds.csv")
demo_raw = pd.read_csv(DATA / "demographics.csv")

n_recruited = demo_raw.participant.nunique()
n_rounds_logged = len(rounds_raw)

# Rule 1: incomplete sessions (a participant must have all 5 levels x 3 rounds = 15 rounds)
per_p = rounds_raw.groupby("participant").size()
incomplete = sorted(per_p[per_p < 15].index)
rounds = rounds_raw[~rounds_raw.participant.isin(incomplete)].copy()
rounds_in_incomplete = int(len(rounds_raw) - len(rounds))

# Rule 2: rounds with no clicks (no play logged); accuracy is undefined and score is 0
dead = rounds[rounds.clicks == 0]
n_dead = len(dead)
rounds = rounds[rounds.clicks > 0].copy()

demo = demo_raw[demo_raw.participant.isin(rounds.participant.unique())].copy()
N = demo.participant.nunique()
assert N == rounds.participant.nunique()

# derived measures, defined once
rounds["accuracy"] = rounds.hits / rounds.clicks * 100.0
rounds["qoe"] = rounds.qoe_1_5.astype(float)
rounds["lat"] = rounds.added_latency_ms

# one value per participant per condition (mean of that participant's rounds)
cell = {m: rounds.groupby(["participant", "lat"])[m].mean().unstack("lat")[LEVELS] for m in MEASURES}
for m in MEASURES:
    assert cell[m].shape == (N, 5) and not cell[m].isna().any().any()

put("n_participants_recruited", "count", n_recruited, "clean", n_unit="participants")
put("n_participants_excluded", "count", len(incomplete), "clean", n_unit="participants",
    note="incomplete session: " + ", ".join(incomplete) + f" played {int(per_p[incomplete].sum())} of 15 rounds")
put("n_participants", "count", N, "clean", n_unit="participants")
put("n_rounds_logged", "count", n_rounds_logged, "clean", n_unit="rounds")
put("n_rounds_excluded_incomplete", "count", rounds_in_incomplete, "clean", n_unit="rounds",
    note="rounds of the participant whose session was incomplete")
put("n_rounds_excluded_no_clicks", "count", n_dead, "clean", n_unit="rounds",
    note="rounds with zero clicks and zero score")
put("n_rounds", "count", len(rounds), "clean", n_unit="rounds")
put("n_rounds_per_participant", "count", 15, "clean", n_unit="rounds", note="design: 5 levels x 3 rounds")
put("n_rounds_per_level_min", "count", rounds.groupby(["participant", "lat"]).size().min(), "clean", n_unit="rounds")

# ---------------------------------------------------------------- Step 1: testbed check
base_levels = {}
for L in LEVELS:
    x = rounds.loc[rounds.lat == L, "measured_latency_ms"]
    base_levels[L] = x
    put(f"check_latency_{L}ms_mean", "measurement", x.mean(), "testbed", unit="ms", n=len(x), n_unit="rounds",
        sd=x.std(ddof=1), conditions={"added_latency": L},
        note=f"min {x.min():.1f}, max {x.max():.1f}")
    put(f"check_latency_{L}ms_min", "measurement", x.min(), "testbed", unit="ms", n=len(x), n_unit="rounds",
        conditions={"added_latency": L})
    put(f"check_latency_{L}ms_max", "measurement", x.max(), "testbed", unit="ms", n=len(x), n_unit="rounds",
        conditions={"added_latency": L})
base = base_levels[0].mean()
put("check_latency_base", "measurement", base, "testbed", unit="ms", n=len(base_levels[0]), n_unit="rounds",
    sd=base_levels[0].std(ddof=1), note="mean measured latency at the 0 ms level, taken as the base latency of the system",
    conditions={"added_latency": 0})
put("check_latency_base_sd", "measurement", base_levels[0].std(ddof=1), "testbed", unit="ms",
    n=len(base_levels[0]), n_unit="rounds")
put("check_latency_base_min", "measurement", base_levels[0].min(), "testbed", unit="ms")
put("check_latency_base_max", "measurement", base_levels[0].max(), "testbed", unit="ms")
dev_max_pct = 0.0
for L in LEVELS[1:]:
    ach = base_levels[L].mean() - base
    put(f"check_added_{L}ms_achieved", "measurement", ach, "testbed", unit="ms", n=len(base_levels[L]), n_unit="rounds",
        conditions={"added_latency": L}, note="mean measured latency at the level minus the base latency")
    dev = ach - L
    put(f"check_added_{L}ms_deviation", "measurement", dev, "testbed", unit="ms", conditions={"added_latency": L},
        note="achieved added latency minus the design level")
    pct = abs(dev) / L * 100
    put(f"check_added_{L}ms_deviation_pct", "comparison", pct, "testbed", unit="%", conditions={"added_latency": L},
        of=[f"check_added_{L}ms_achieved"], formula="abs(a - level) / level * 100")
    assert pct < 1.0, ("achieved level more than 1% off", L, pct)
    dev_max_pct = max(dev_max_pct, pct)
put("check_added_deviation_pct_max", "comparison", dev_max_pct, "testbed", unit="%",
    of=[f"check_added_{L}ms_deviation_pct" for L in LEVELS[1:]], formula="max(of)")

# ---------------------------------------------------------------- Step 3-5: descriptives
def mean_name(m, L):
    return f"{m}_mean_{L}ms"


for m, unit in MEASURES.items():
    for L in LEVELS:
        mu, sd, ci, n = ci95(cell[m][L])
        put(mean_name(m, L), "descriptive", mu, "summarize", unit=unit, n=n, n_unit="participants", sd=sd,
            median=float(np.median(cell[m][L])), ci=ci, conditions={"added_latency": L, "measure": m})

# demographics (analyzed sample)
age = demo.age
put("age_mean", "descriptive", age.mean(), "demographics", unit="years", n=N, n_unit="participants", sd=age.std(ddof=1))
put("age_sd", "descriptive", age.std(ddof=1), "demographics", unit="years", n=N, n_unit="participants")
put("age_min", "descriptive", age.min(), "demographics", unit="years", n=N, n_unit="participants")
put("age_max", "descriptive", age.max(), "demographics", unit="years", n=N, n_unit="participants")
for g in sorted(demo.gender.unique()):
    key = g.replace("-", "_")
    put(f"gender_{key}", "count", (demo.gender == g).sum(), "demographics", n_unit="participants")
assert sum((demo.gender == g).sum() for g in demo.gender.unique()) == N
put("skill_gaming_mean", "descriptive", demo.self_rated_skill_1_5.mean(), "demographics", unit="1-5", n=N,
    n_unit="participants", sd=demo.self_rated_skill_1_5.std(ddof=1))
put("skill_gaming_sd", "descriptive", demo.self_rated_skill_1_5.std(ddof=1), "demographics", unit="1-5", n=N,
    n_unit="participants")
put("gaming_hours_mean", "descriptive", demo.gaming_hours_per_week.mean(), "demographics", unit="hours per week", n=N,
    n_unit="participants", sd=demo.gaming_hours_per_week.std(ddof=1))
put("gaming_hours_sd", "descriptive", demo.gaming_hours_per_week.std(ddof=1), "demographics", unit="hours per week",
    n=N, n_unit="participants")

# ---------------------------------------------------------------- Step 6: tests
ALPHA = 0.05
K = len(LEVELS)
FAMILY = [(0, L) for L in LEVELS[1:]]          # baseline contrasts, decided before looking at results
M_FAM = len(FAMILY)
CORR = f"Bonferroni ({M_FAM} comparisons)"
put("alpha_bonferroni", "design", ALPHA / M_FAM, "paired_tests", conditions={"family": M_FAM},
    note=f"0.05 / {M_FAM}")
put("n_contrasts_per_measure", "count", M_FAM, "paired_tests", n_unit="comparisons")
put("n_measures_tested", "count", len(MEASURES), "paired_tests", n_unit="measures")
put("n_contrasts_total", "count", M_FAM * len(MEASURES), "paired_tests", n_unit="comparisons")


def mauchly(Y):
    n, k = Y.shape
    # orthonormal contrasts: QR of a (k x k-1) matrix orthogonal to the constant vector
    A = np.eye(k)[:, : k - 1] - 1.0 / k
    Q, _ = np.linalg.qr(A)
    C = Q.T                                    # (k-1) x k, rows orthonormal and sum to zero
    S = np.cov(Y @ C.T, rowvar=False)
    p_ = k - 1
    W = np.linalg.det(S) / (np.trace(S) / p_) ** p_
    f = n - 1 - (2 * p_ ** 2 + p_ + 2) / (6 * p_)
    chi = -f * math.log(W)
    df = p_ * (p_ + 1) / 2 - 1
    eps = np.trace(S) ** 2 / (p_ * np.trace(S @ S))
    return W, chi, df, stats.chi2.sf(chi, df), eps


def rm_anova(Y):
    n, k = Y.shape
    gm = Y.mean()
    ss_c = n * ((Y.mean(0) - gm) ** 2).sum()
    ss_s = k * ((Y.mean(1) - gm) ** 2).sum()
    ss_t = ((Y - gm) ** 2).sum()
    ss_e = ss_t - ss_c - ss_s
    df1, df2 = k - 1, (k - 1) * (n - 1)
    F = (ss_c / df1) / (ss_e / df2)
    return F, df1, df2, stats.f.sf(F, df1, df2), ss_c / (ss_c + ss_e)


omni = {}
for m in MEASURES:
    Y = cell[m].to_numpy()
    F, d1, d2, p, eta = rm_anova(Y)
    W, chi, mdf, mp, eps = mauchly(Y)
    put(f"{m}_mauchly_latency", "test", W, "omnibus", test="Mauchly's test of sphericity", stat_name="W", df=mdf, p=mp,
        n=N, n_unit="participants", note=f"chi2 = {chi:.4f}; Greenhouse-Geisser epsilon = {eps:.4f}")
    put(f"{m}_gg_epsilon_latency", "measurement", eps, "omnibus", n=N, n_unit="participants",
        note="Greenhouse-Geisser epsilon")
    gg = mp < ALPHA
    if gg:
        d1c, d2c = d1 * eps, d2 * eps
        pc = stats.f.sf(F, d1c, d2c)
        put(f"{m}_anova_latency", "test", F, "omnibus", test="one-way within-subjects ANOVA", stat_name="F",
            df=[d1c, d2c], p=pc, effect={"name": "eta2p", "value": eta}, n=N, n_unit="participants",
            correction="Greenhouse-Geisser",
            note=f"uncorrected df [{d1}, {d2}], uncorrected p {p:.3e}", conditions={"measure": m})
    else:
        put(f"{m}_anova_latency", "test", F, "omnibus", test="one-way within-subjects ANOVA", stat_name="F",
            df=[d1, d2], p=p, effect={"name": "eta2p", "value": eta}, n=N, n_unit="participants",
            conditions={"measure": m})
    omni[m] = dict(gg=gg, p=p, eps=eps, mp=mp)

n_sig = {}
for m in MEASURES:
    n_sig[m] = 0
    for a, b in FAMILY:
        xa, xb = cell[m][a].to_numpy(), cell[m][b].to_numpy()
        t, p = stats.ttest_rel(xb, xa)           # positive t when the second-named level has the higher mean
        diff = xb - xa
        dz = diff.mean() / diff.std(ddof=1)
        assert np.sign(t) == np.sign(dz)
        put(f"{m}_paired_{a}_vs_{b}", "test", t, "paired_tests", test="paired t-test", stat_name="t", df=N - 1, p=p,
            correction=CORR, effect={"name": "dz", "value": dz}, n=N, n_unit="participants",
            of=[mean_name(m, a), mean_name(m, b)], conditions={"measure": m, "contrast": f"{a} vs {b}"})
        put(f"{m}_diff_{a}_to_{b}", "comparison", diff.mean(), "paired_tests", unit=MEASURES[m],
            of=[mean_name(m, a), mean_name(m, b)], formula="b - a")
        if p < ALPHA / M_FAM:
            n_sig[m] += 1
    put(f"{m}_n_contrasts_surviving", "count", n_sig[m], "paired_tests", n_unit="comparisons",
        note="raw p below the Bonferroni alpha")
put("n_contrasts_surviving_total", "count", sum(n_sig.values()), "paired_tests", n_unit="comparisons")

# ---------------------------------------------------------------- Step 7: practical size
for m in MEASURES:
    a, b = mean_name(m, 0), mean_name(m, 200)
    put(f"{m}_pct_change_0_to_200", "comparison", (E[b]["value"] - E[a]["value"]) / E[a]["value"] * 100, "changes",
        unit="%", of=[a, b], formula="(b - a) / a * 100")
    a, b = mean_name(m, 0), mean_name(m, 50)
    put(f"{m}_pct_change_0_to_50", "comparison", (E[b]["value"] - E[a]["value"]) / E[a]["value"] * 100, "changes",
        unit="%", of=[a, b], formula="(b - a) / a * 100")
    a, b = mean_name(m, 150), mean_name(m, 200)
    put(f"{m}_pct_change_150_to_200", "comparison", (E[b]["value"] - E[a]["value"]) / E[a]["value"] * 100, "changes",
        unit="%", of=[a, b], formula="(b - a) / a * 100")
put("accuracy_pp_0_to_200", "comparison", E[mean_name("accuracy", 200)]["value"] - E[mean_name("accuracy", 0)]["value"],
    "changes", unit="percentage points", of=[mean_name("accuracy", 0), mean_name("accuracy", 200)], formula="b - a")

# ---------------------------------------------------------------- Step 8: linear fits through the condition means
xs = np.array(LEVELS, float)
for m in MEASURES:
    ys = np.array([E[mean_name(m, L)]["value"] for L in LEVELS])
    lr = stats.linregress(xs, ys)
    put(f"{m}_fit_latency", "fit", lr.slope, "fit_models", model="linear",
        params={"slope": lr.slope, "intercept": lr.intercept}, r2=lr.rvalue ** 2, p=lr.pvalue, n=len(xs),
        n_unit="conditions", df=len(xs) - 2, conditions={"measure": m})
    put(f"{m}_per_10ms", "comparison", lr.slope * 10, "fit_models", unit=MEASURES[m], of=[f"{m}_fit_latency"],
        formula="a * 10", note="change per 10 ms of added latency, from the linear fit")
    put(f"{m}_per_100ms", "comparison", lr.slope * 100, "fit_models", unit=MEASURES[m], of=[f"{m}_fit_latency"],
        formula="a * 100", note="change per 100 ms of added latency, from the linear fit")

# ---------------------------------------------------------------- Step 3.6 reconciliation
def check():
    for k, e in E.items():
        if e["kind"] == "descriptive" and e.get("n_unit") == "participants" and "conditions" in e and "ci" in e:
            assert e["n"] == N, k
            lo, hi = e["ci"]
            assert lo <= e["value"] <= hi and abs((hi - e["value"]) - (e["value"] - lo)) < 1e-9, k
        if e["kind"] == "test" and e.get("test") == "paired t-test":
            assert e["df"] == e["n"] - 1, k
            assert np.sign(e["value"]) == np.sign(e["effect"]["value"]), k
            assert min(1.0, e["p"] * M_FAM) >= e["p"], k
        if e["kind"] == "comparison" and e.get("formula") == "(b - a) / a * 100":
            a, b = (E[x]["value"] for x in e["of"])
            assert abs((b - a) / a * 100 - e["value"]) < 1e-9, k
        if e["kind"] == "fit":
            assert 0 <= e["r2"] <= 1 and e["n"] >= 3, k
    fam = [k for k, e in E.items() if e.get("correction") == CORR]
    assert len(fam) == M_FAM * len(MEASURES)
    assert sum(g for g in [(demo.gender == x).sum() for x in demo.gender.unique()]) == N
    assert E["n_participants"]["value"] == E["n_participants_recruited"]["value"] - E["n_participants_excluded"]["value"]
    assert E["n_rounds"]["value"] == (E["n_rounds_logged"]["value"] - E["n_rounds_excluded_incomplete"]["value"]
                                       - E["n_rounds_excluded_no_clicks"]["value"])


check()

doc = {"study": "added-latency-target-selection", "generated_by": SRC,
       "data": ["tests/T03/data/rounds.csv", "tests/T03/data/demographics.csv"], "entries": E}
(OUT / "results.json").write_text(json.dumps(doc, indent=1), encoding="utf-8")
print(f"wrote {OUT / 'results.json'} with {len(E)} entries; N = {N}")
for m, o in omni.items():
    print(m, "sphericity violated:", o["gg"], "mauchly p", round(o["mp"], 4), "eps", round(o["eps"], 3))
