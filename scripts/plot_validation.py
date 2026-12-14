"""Validation plots for ClayValuator, from the cross-validated scores that training writes.

    python -X utf8 scripts/plot_validation.py "H:/Project Clay/Clay" [--models dev sealed]

Reads validation/results/doc_scores_<model>.csv and chunk_scores_<model>.csv (every score there is
out of fold: a document is scored by models that never saw its family) and writes, in the student's
figure style (skill/lexiclay/scripts/clayplot.py), to validation/plots/:
  roc_by_negative_class   ROC of each author profile against each kind of negative text
  score_cdf_by_group      distribution of the document score for each group of texts
  reliability             chunk probability against the observed share of author chunks
  auc_vs_length           document AUC when only the first k chunks (500 words each) are scored
and validation/plots/summary.json with the numbers behind them.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from sklearn.metrics import roc_auc_score, roc_curve

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else Path(".")
sys.path.insert(0, str(ROOT / "skill/lexiclay/scripts"))
import clayplot as cp  # noqa: E402

POS = {"tokey": {"tokey_first"}, "claypool": {"claypool_first", "claypool_lab"}}
NAME = {"tokey": "Student profile", "claypool": "Advisor profile"}
NEG = [("impostor", "Other researchers"), ("llm_generic", "LLM, generic"), ("llm_imitation", "LLM, imitation")]
LINES = ["-", "--", ":"]


def read(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def roc_panel(ax, docs, prof):
    out = {}
    pos = [float(d[prof]) for d in docs if d["group"] in POS[prof]]
    for i, (g, label) in enumerate(NEG):
        neg = [float(d[prof]) for d in docs if d["group"] == g]
        if not neg:
            continue
        y = [1] * len(pos) + [0] * len(neg)
        s = pos + neg
        fpr, tpr, _ = roc_curve(y, s)
        auc = roc_auc_score(y, s)
        out[g] = dict(auc=round(float(auc), 4), n_pos=len(pos), n_neg=len(neg))
        c, m = cp.SERIES[i]
        ax.plot(fpr, tpr, color=c, linestyle=LINES[i], label=f"{label} (AUC {auc:.3f})")
    ax.plot([0, 1], [0, 1], color="0.7", linewidth=0.8, linestyle=":")
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1.01)
    ax.legend(loc="lower right", fontsize=8)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root", nargs="?", default=".")
    ap.add_argument("--models", nargs="*", default=["dev", "sealed"])
    a = ap.parse_args()
    res = ROOT / "validation/results"
    out = ROOT / "validation/plots"
    out.mkdir(parents=True, exist_ok=True)
    cp.use_style("student")
    docs = {m: read(res / f"doc_scores_{m}.csv") for m in a.models}
    summary = {"models": a.models, "roc": {}, "groups": {}, "reliability": {}, "auc_vs_chunks": {}}

    # 1. ROC per negative class: rows = model, columns = profile
    fig, axes = cp.new(len(a.models), 2, w=9.0, h=3.6 * len(a.models), sharex=True, sharey=True)
    axes = np.atleast_2d(axes)
    for r, m in enumerate(a.models):
        for c, prof in enumerate(("tokey", "claypool")):
            ax = axes[r, c]
            summary["roc"].setdefault(m, {})[prof] = roc_panel(ax, docs[m], prof)
            ax.set_title(f"{NAME[prof]}, {m} model")
            if r == len(a.models) - 1:
                ax.set_xlabel("False Positive Rate")
            if c == 0:
                ax.set_ylabel("True Positive Rate")
    cp.save(fig, out / "roc_by_negative_class")

    # 2. CDF of the document score per group, for the profile each group is judged against
    fig, axes = cp.new(len(a.models), 2, w=9.0, h=3.6 * len(a.models), sharex=True, sharey=True)
    axes = np.atleast_2d(axes)
    for r, m in enumerate(a.models):
        for c, prof in enumerate(("tokey", "claypool")):
            samples = {"Author's papers": [float(d[prof]) for d in docs[m] if d["group"] in POS[prof]]}
            for g, label in NEG:
                v = [float(d[prof]) for d in docs[m] if d["group"] == g]
                if v:
                    samples[label] = v
            cp.cdf(axes[r, c], samples, xlabel="Document Score" if r == len(a.models) - 1 else "")
            axes[r, c].set_title(f"{NAME[prof]}, {m} model")
            axes[r, c].set_xlim(0, 1)
            axes[r, c].legend(loc="upper left", fontsize=8)
            if c:
                axes[r, c].set_ylabel("")
            summary["groups"].setdefault(m, {})[prof] = {k: dict(n=len(v), median=round(float(np.median(v)), 3),
                                                                 p10=round(float(np.percentile(v, 10)), 3))
                                                         for k, v in samples.items()}
    cp.save(fig, out / "score_cdf_by_group")

    # 3. reliability of the chunk probabilities (stacked, out of fold)
    chunks = {m: read(res / f"chunk_scores_{m}.csv") for m in a.models}
    fig, axes = cp.new(1, len(a.models), w=4.6 * len(a.models), h=3.8, sharey=True)
    axes = np.atleast_1d(axes)
    bins = np.linspace(0, 1, 11)
    for i, m in enumerate(a.models):
        ax = axes[i]
        for j, prof in enumerate(("tokey", "claypool")):
            rows = [ch for ch in chunks[m] if ch["group"] in POS[prof] or ch["group"] in {g for g, _ in NEG}]
            p = np.array([float(ch[f"{prof}_stacked"]) for ch in rows])
            y = np.array([1.0 if ch["group"] in POS[prof] else 0.0 for ch in rows])
            idx = np.clip(np.digitize(p, bins) - 1, 0, 9)
            xs, ys, ns = [], [], []
            for b in range(10):
                k = idx == b
                if k.sum() >= 10:
                    xs.append(float(p[k].mean()))
                    ys.append(float(y[k].mean()))
                    ns.append(int(k.sum()))
            c, mk = cp.SERIES[j]
            ax.plot(xs, ys, color=c, marker=mk, label=NAME[prof])
            summary["reliability"].setdefault(m, {})[prof] = dict(
                bins=[dict(mean_p=round(x, 3), observed=round(yv, 3), n=n) for x, yv, n in zip(xs, ys, ns)],
                ece=round(float(sum(n * abs(x - yv) for x, yv, n in zip(xs, ys, ns)) / max(sum(ns), 1)), 4))
        ax.plot([0, 1], [0, 1], color="0.7", linewidth=0.8, linestyle=":")
        cp.labels(ax, "Predicted Probability (chunk)", "Observed Share of Author Chunks" if i == 0 else "",
                  ylim=(0, 1), xlim=(0, 1), title=f"{m} model")
        ax.legend(loc="upper left", fontsize=8)
    cp.save(fig, out / "reliability")

    # 4. document AUC against the number of 500-word chunks scored (the first k chunks of each document)
    fig, ax = cp.new(w=5.6, h=3.8)
    ks = list(range(1, 9))
    style = 0
    for m in a.models:
        per_doc = defaultdict(list)
        for ch in chunks[m]:
            per_doc[ch["doc_id"]].append((int(ch["chunk"]), ch))
        for prof in ("tokey", "claypool"):
            aucs = []
            for k in ks:
                y, s = [], []
                for d, lst in per_doc.items():
                    g = lst[0][1]["group"]
                    if g in POS[prof]:
                        y.append(1)
                    elif g in {n for n, _ in NEG}:
                        y.append(0)
                    else:
                        continue
                    first = [float(c[f"{prof}_stacked"]) for _, c in sorted(lst, key=lambda t: t[0])[:k]]
                    s.append(float(np.mean(first)))
                aucs.append(float(roc_auc_score(y, s)))
            c, mk = cp.SERIES[style % len(cp.SERIES)]
            ax.plot(ks, aucs, color=c, marker=mk, linestyle="-" if m == a.models[0] else "--", label=f"{NAME[prof]}, {m}")
            summary["auc_vs_chunks"].setdefault(m, {})[prof] = [round(v, 4) for v in aucs]
            style += 1
    ax.set_xticks(ks)
    cp.labels(ax, "Chunks Scored (500 words each)", "Document AUC", ylim=(0.9, 1.0))
    ax.legend(loc="lower right", fontsize=8)
    cp.save(fig, out / "auc_vs_length")
    (out / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps({m: {p: {g: v["auc"] for g, v in summary["roc"][m][p].items()} for p in summary["roc"][m]}
                      for m in summary["roc"]}, indent=1))
    print("reliability ECE:", {m: {p: summary["reliability"][m][p]["ece"] for p in summary["reliability"][m]} for m in a.models})
    print("AUC vs chunks:", summary["auc_vs_chunks"])


if __name__ == "__main__":
    main()
