"""Parse generated texts (Markdown or LaTeX) into the corpus format, with the copy guard applied.

    python -I scripts/ingest_generated.py "H:/Project Clay/Clay" validation/generated/dev [validation/generated/sealed ...]

For every <dir>/<group>/<name>.md (or .tex) writes <dir>/<group>/<name>.pkl: the parsed document after
removing sentences copied from the corpus (copyguard.guard), with "work_id" set to the work the text was
derived from (validation/briefs/plan.json), so cross-validation keeps it in the same fold as that work.
A summary goes to <dir>/ingest_report.csv.
"""
import csv
import json
import pickle
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / "evaluator"))

from clayvaluator.copyguard import CopyIndex, guard  # noqa: E402
from clayvaluator.features import parse_document  # noqa: E402
from clayvaluator.ingest import load_document  # noqa: E402


def main():
    plan = json.loads((ROOT / "validation" / "briefs" / "plan.json").read_text(encoding="utf-8"))
    work_of = {p["key"]: p["work_id"] for p in plan}
    ci = CopyIndex.load(ROOT / "evaluator" / "models" / "copyguard.npz")
    for d in sys.argv[2:]:
        d = ROOT / d
        rows = []
        for f in sorted(list(d.glob("*/*.md")) + list(d.glob("*/*.tex"))):
            if f.parent.name.startswith("_"):
                continue
            parsed = parse_document(load_document(f))
            masked, rep = guard(parsed, ci)
            key = f.stem.split("__")[0]
            masked["work_id"] = work_of.get(key, f.stem)
            masked["copy_report"] = rep
            f.with_suffix(".pkl").write_bytes(pickle.dumps(masked))
            n = sum(s["n"] for p in masked["paragraphs"] for s in p["sents"])
            rows.append(dict(file=f.name, group=f.parent.name, work_id=masked["work_id"], words=n,
                             sections=len({p.get("sec_type") for p in masked["paragraphs"]}),
                             max_containment=rep["max_containment"], dropped=len(rep["dropped"]), status=rep["status"]))
        if rows:
            with open(d / "ingest_report.csv", "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
                w.writeheader()
                w.writerows(rows)
        print(d, len(rows), "files;", sum(r["dropped"] for r in rows), "sentences dropped by the copy guard")


if __name__ == "__main__":
    main()
