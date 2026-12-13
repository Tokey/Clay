import sys
sys.path.insert(0, r"H:\Project Clay\skill\lexiclay\scripts")
import clayplot as cp
import numpy as np, pandas as pd

D = r"H:\Project Clay\tests\T03\data"
OUT = r"H:\Project Clay\tests\T04\out\figures"
cp.use_style("student")

r = pd.read_csv(f"{D}/rounds.csv")
r = r[(r.participant != "P07") & (r.clicks > 0)].copy()
r["accuracy"] = 100 * r.hits / r.clicks
r = r.rename(columns={"added_latency_ms": "lat", "qoe_1_5": "qoe"})
print("rounds", len(r), "participants", r.participant.nunique())

# per participant per latency level first
p = r.groupby(["participant", "lat"], as_index=False)[["qoe", "score", "accuracy"]].mean()
LV = sorted(p.lat.unique())

# 1. QoE vs latency with linear fit through the five means
fig, ax = cp.new(w=5.0, h=3.3)
s = cp.line_ci(ax, p, x="lat", y="qoe", color=cp.QOE)
coef, r2 = cp.fit_line(ax, s.lat, s["mean"], label_fmt="Linear fit, R$^2$ = {r2:.3f}")
for ln in ax.lines:
    if ln.get_linestyle() == "--":
        ln.set_zorder(5); ln.set_linewidth(1.5)
ax.legend(loc="lower left")
cp.labels(ax, "Added Latency (ms)", "QoE", ylim=(1, 5))
cp.save(fig, f"{OUT}/qoe_latency")
print(s, coef, r2)

# 2. score and accuracy: two panels, one y-axis each
fig, (a1, a2) = cp.new(1, 2, w=10.0, h=3.6)
s1 = cp.line_ci(a1, p, x="lat", y="score", color=cp.PERF)
cp.labels(a1, "Added Latency (ms)", "Score (Points)", ylim=(0, None))
s2 = cp.line_ci(a2, p, x="lat", y="accuracy", color=cp.PERF)
cp.labels(a2, "Added Latency (ms)", "Accuracy (%)", ylim=(0, 100))
cp.save(fig, f"{OUT}/performance_latency")
print(s1, s2)

# 3. QoE versus score: ten binned means, least-squares fit
b = (p.assign(bin=pd.qcut(p.score, 10)).groupby("bin", observed=True)
       .agg(x=("score", "mean"), y=("qoe", "mean")))
fig, ax = cp.new(w=5.0, h=3.3)
ax.plot(b.x, b.y, "o", color=cp.QOE)
coef, r2 = cp.fit_line(ax, b.x, b.y)
ax.legend(loc="lower right")
cp.labels(ax, "Score (Points)", "QoE", ylim=(1, 5))
cp.save(fig, f"{OUT}/qoe_vs_score")
print(coef, r2)
