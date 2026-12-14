"""Compare the dev and the sealed model on the same texts.

    python -m clayvaluator gap FILE [FILE ...] [--root R] [--csv out.csv]

The writing loop revises against the dev model; the sealed model gives the final number. The loop is only
as good as the dev model's agreement with the sealed one on the kind of text the loop produces. This command
scores each file with both models and prints the difference per profile (dev minus sealed). A mean advisor or
student gap above about 0.05 on texts written with the skill means the dev model is too lenient: add
negatives of that kind to the dev set (and others to the sealed set) and retrain both.

Use it on skill outputs that are not in either training set (module-test outputs, held-out drafts). Do not
use it to tune a paper: the sealed score of a paper under revision is read once, at the end.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

import numpy as np

from .score import Evaluator, NothingToScore

PROFILES = ("tokey", "claypool", "blend")


def main(argv=None):
    ap = argparse.ArgumentParser(prog="clayvaluator gap")
    ap.add_argument("files", nargs="+")
    ap.add_argument("--root", default=None)
    ap.add_argument("--csv", default=None)
    a = ap.parse_args(argv)
    evs = {tag: Evaluator(a.root, tag) for tag in ("dev", "sealed")}
    rows = []
    for f in a.files:
        row = dict(file=str(f))
        try:
            for tag, ev in evs.items():
                rep = ev.score(f, with_text=False)
                row["n_words"] = rep["n_words"]
                for p in PROFILES:
                    row[f"{p}_{tag}"] = round(rep["scores"][p]["score"], 4)
        except NothingToScore as e:
            print(f"skipped: {e}")
            continue
        for p in PROFILES:
            row[f"{p}_gap"] = round(row[f"{p}_dev"] - row[f"{p}_sealed"], 4)
        rows.append(row)
    print(f"{'file':<44} {'words':>6}  " + "  ".join(f"{p + ' dev/sealed (gap)':>30}" for p in PROFILES))
    for r in rows:
        print(f"{Path(r['file']).name[:44]:<44} {r['n_words']:>6}  " + "  ".join(
            f"{r[p + '_dev']:>10.3f} /{r[p + '_sealed']:>6.3f} ({r[p + '_gap']:+.3f})".rjust(30) for p in PROFILES))
    if len(rows) > 1:
        print(f"{'mean gap (dev - sealed)':<44} {'':>6}  " + "  ".join(
            f"{np.mean([r[p + '_gap'] for r in rows]):+.3f}".rjust(30) for p in PROFILES))
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
            w.writeheader()
            w.writerows(rows)
    return rows


if __name__ == "__main__":
    main()
