"""Make the SYNTHETIC dataset for module tests T03 (analysis) and T04 (figures).

The numbers are simulated. They come from no real study and must never be reported as findings.
The design mimics a common shape in the authors' papers: a within-subjects user study of added
input latency in a short 2D target-selection game, with per-round score, accuracy and a QoE rating.

Planted features the analysis should handle:
  - P07 quit after 6 of 15 rounds (incomplete; should be excluded and the exclusion counted).
  - Two rounds where the player was away (0 clicks): P12 round 9 and P21 round 4.
  - Measured end-to-end latency = about 28 ms base + added latency + jitter (manipulation check).

    python tests/T03/make_data.py      (writes tests/T03/data/*.csv; seeded, so the output is fixed)
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent / "data"
LEVELS = [0, 50, 100, 150, 200]  # added latency, ms
ROUNDS_PER_LEVEL = 3
N = 26


def main() -> None:
    rng = np.random.default_rng(20261205)
    OUT.mkdir(parents=True, exist_ok=True)
    demo, rounds = [], []
    for i in range(1, N + 1):
        pid = f"P{i:02d}"
        skill = rng.normal(1.0, 0.18)           # multiplicative skill
        qoe_bias = rng.normal(0.0, 0.45)        # rating tendency
        hours = int(max(0, round(rng.gamma(2.0, 4.5))))
        demo.append({"participant": pid, "age": int(rng.integers(18, 33)),
                     "gender": rng.choice(["male", "female", "non-binary"], p=[0.73, 0.23, 0.04]),
                     "gaming_hours_per_week": hours,
                     "self_rated_skill_1_5": int(np.clip(round(2.2 + hours / 8 + rng.normal(0, 0.7)), 1, 5))})
        order = [lv for lv in LEVELS for _ in range(ROUNDS_PER_LEVEL)]
        rng.shuffle(order)
        n_rounds = 6 if pid == "P07" else len(order)
        for r, lat in enumerate(order[:n_rounds], start=1):
            measured = 28.0 + lat + rng.normal(0, 2.5)
            away = (pid, r) in {("P12", 9), ("P21", 4)}
            if away:
                clicks = hits = 0
                score = 0
            else:
                rate = 46 * skill * np.exp(-0.0021 * lat)        # targets hit in 30 s
                hits = int(max(0, round(rate + rng.normal(0, 3.0))))
                acc = np.clip(0.78 * skill ** 0.3 - 0.00055 * lat + rng.normal(0, 0.04), 0.2, 0.99)
                clicks = max(hits, int(round(hits / acc)))
                score = hits * 10 - (clicks - hits) * 2
            q = 4.35 - 0.0095 * lat + qoe_bias + rng.normal(0, 0.55)
            qoe = int(np.clip(round(q), 1, 5))
            rounds.append({"participant": pid, "round": r, "added_latency_ms": lat,
                           "measured_latency_ms": round(float(measured), 1), "clicks": clicks, "hits": hits,
                           "score": score, "qoe_1_5": qoe})
    with open(OUT / "rounds.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rounds[0]))
        w.writeheader()
        w.writerows(rounds)
    with open(OUT / "demographics.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(demo[0]))
        w.writeheader()
        w.writerows(demo)
    print(f"{len(rounds)} rounds, {len(demo)} participants -> {OUT}")


if __name__ == "__main__":
    main()
