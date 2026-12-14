"""Pick which revised sections of a round to keep (module 11, Sections 5.9 and 6): score every
combination of the candidates inside the whole paper with the dev_ho model loaded once, and keep
the combination with the best capped blend (chunk values capped at 0.97 so that weak chunks
decide) after the lowest chunk of either author, subject to no author's section score falling below its current value by more than 0.02.

usage: select_round.py <paper_dir> <round_dir> <sec> [<sec> ...] [--apply]
"""
import itertools, json, shutil, sys, tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, "H:/Project Clay/Clay/evaluator")
from clayvaluator.score import Evaluator  # noqa: E402

paper, rnd = Path(sys.argv[1]), Path(sys.argv[2])
secs = [s for s in sys.argv[3:] if not s.startswith("--")]
ev = Evaluator(Path("H:/Project Clay/Clay"), model="dev_ho")
CAP = 0.97


def score(swap):
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        shutil.copy(paper / "main.tex", td / "main.tex")
        shutil.copytree(paper / "sections", td / "sections")
        shutil.copytree(paper / "tables", td / "tables")
        for s in swap:
            shutil.copy(rnd / f"{s}.tex", td / "sections" / f"{s}.tex")
        rep = ev.score(td / "main.tex", with_text=False)
    ch = rep["chunks"]
    capped = {p: float(np.mean([min(c[p], CAP) for c in ch])) for p in ("tokey", "claypool")}
    return dict(swap=list(swap),
                doc={p: round(rep["scores"][p]["score"], 4) for p in ("tokey", "claypool", "blend")},
                capped_blend=round(0.6 * capped["tokey"] + 0.4 * capped["claypool"], 4),
                min_chunk={p: round(min(c[p] for c in ch), 3) for p in ("tokey", "claypool")},
                sections={k: {p: round(v[p], 3) for p in ("tokey", "claypool", "blend")} for k, v in rep["sections"].items()},
                copy_guard=rep.get("copy_guard", {}).get("status") if isinstance(rep.get("copy_guard"), dict) else None)


rows = []
for k in range(len(secs) + 1):
    for combo in itertools.combinations(secs, k):
        r = score(combo)
        rows.append(r)
        print(f"{'+'.join(combo) or '(none)':<60} blend {r['doc']['blend']:.4f} capped {r['capped_blend']:.4f} "
              f"S {r['doc']['tokey']:.3f} A {r['doc']['claypool']:.3f} minchunk S {r['min_chunk']['tokey']:.2f} A {r['min_chunk']['claypool']:.2f}", flush=True)
base = rows[0]


def ok(r):
    for st, v in r["sections"].items():
        b = base["sections"].get(st)
        if b and (v["tokey"] < b["tokey"] - 0.02 or v["claypool"] < b["claypool"] - 0.02):
            return False
    return True


# module 11: the weakest chunk decides first (no chunk under 0.92), then the capped blend
best = max((r for r in rows if ok(r)), key=lambda r: (round(min(r["min_chunk"].values()), 2), r["capped_blend"], r["doc"]["blend"]))
print("\nbest:", "+".join(best["swap"]) or "(none)", json.dumps(best["doc"]), "capped", best["capped_blend"])
print("sections:", json.dumps(best["sections"]))
json.dump({"rows": rows, "best": best}, open(rnd / "selection.json", "w"), indent=1)
if "--apply" in sys.argv and best["swap"]:
    for s in best["swap"]:
        shutil.copy(paper / "sections" / f"{s}.tex", rnd / f"{s}.before.tex")
        shutil.copy(rnd / f"{s}.tex", paper / "sections" / f"{s}.tex")
    print("applied:", best["swap"])
