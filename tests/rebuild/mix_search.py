"""Paragraph-mix search for one section (module 11, Section 5.9), with the dev_ho model loaded once.

Every version of the section must have the same number of paragraphs (blocks split on blank lines,
the \\section block excluded). Stage A scores every mix of paragraphs as the section alone. Stage B
scores the best mixes of stage A inside the whole paper and picks one by the rule of select_round.py:
the lowest chunk of either author, then the capped blend, then the blend, with no author's score for
this section more than 0.02 under the current section's.

usage: mix_search.py <paper_dir> <section> <version.tex> [<version.tex> ...] [--top 8] [--apply]
The first version should be the current section file; the result is written to <paper_dir>/eval/mix_<section>.json.
"""
import itertools, json, re, shutil, sys, tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, "H:/Project Clay/Clay/evaluator")
from clayvaluator.score import Evaluator  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
paper, sec, versions = Path(args[0]), args[1], [Path(v) for v in args[2:]]
top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 8
if "--top" in sys.argv:
    versions = [v for v in versions if v.name != str(top)]
ev = Evaluator(Path("H:/Project Clay/Clay"), model="dev_ho")
CAP = 0.97


def blocks(p):
    bl = [b.strip("\n") for b in re.split(r"\n\s*\n", p.read_text(encoding="utf-8")) if b.strip()]
    head = [b for b in bl if "\\section" in b]
    return (head[0] if head else ""), [b for b in bl if "\\section" not in b]


head, _ = blocks(versions[0])
paras = [blocks(v)[1] for v in versions]
n = len(paras[0])
assert all(len(p) == n for p in paras), [len(p) for p in paras]


def text(mix):
    return head + "\n\n" + "\n\n".join(paras[v][i] for i, v in enumerate(mix)) + "\n"


def sec_score(rep):
    secs = rep.get("sections") or {}
    if len(secs) == 1:
        return next(iter(secs.values()))
    return {p: rep["scores"][p]["score"] for p in ("tokey", "claypool", "blend")}


# stage A: the section alone
A = []
with tempfile.TemporaryDirectory() as td:
    f = Path(td) / f"{sec}.tex"
    for mix in itertools.product(range(len(versions)), repeat=n):
        f.write_text(text(mix), encoding="utf-8")
        s = sec_score(ev.score(f, with_text=False))
        A.append({"mix": list(mix), "tokey": round(s["tokey"], 4), "claypool": round(s["claypool"], 4)})
base_a = A[0]
print(f"stage A: {len(A)} mixes; current section alone: S {base_a['tokey']:.3f} A {base_a['claypool']:.3f}", flush=True)
A.sort(key=lambda r: (-min(r["tokey"], r["claypool"]), -(0.6 * r["tokey"] + 0.4 * r["claypool"])))
cand = [r["mix"] for r in A[:top]]
if [0] * n not in cand:
    cand.insert(0, [0] * n)


def in_paper(mix):
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        shutil.copy(paper / "main.tex", td / "main.tex")
        shutil.copytree(paper / "sections", td / "sections")
        shutil.copytree(paper / "tables", td / "tables")
        (td / "sections" / f"{sec}.tex").write_text(text(mix), encoding="utf-8")
        rep = ev.score(td / "main.tex", with_text=False)
    ch = rep["chunks"]
    capped = {p: float(np.mean([min(c[p], CAP) for c in ch])) for p in ("tokey", "claypool")}
    return dict(mix=list(mix), doc={p: round(rep["scores"][p]["score"], 4) for p in ("tokey", "claypool", "blend")},
                capped_blend=round(0.6 * capped["tokey"] + 0.4 * capped["claypool"], 4),
                min_chunk={p: round(min(c[p] for c in ch), 3) for p in ("tokey", "claypool")},
                sections={k: {p: round(v[p], 3) for p in ("tokey", "claypool", "blend")} for k, v in rep["sections"].items()})


B = [in_paper(m) for m in cand]
base = next(r for r in B if r["mix"] == [0] * n)
st = next((k for k in base["sections"] if k.startswith(sec.split("-", 1)[1][:5])), None)
for r in B:
    s = r["sections"].get(st, {})
    print(f"{r['mix']} blend {r['doc']['blend']:.4f} capped {r['capped_blend']:.4f} minchunk {r['min_chunk']} section {s}", flush=True)


def ok(r):
    s, b = r["sections"].get(st), base["sections"].get(st)
    return not (s and b and (s["tokey"] < b["tokey"] - 0.02 or s["claypool"] < b["claypool"] - 0.02))


best = max((r for r in B if ok(r)), key=lambda r: (round(min(r["min_chunk"].values()), 2), r["capped_blend"], r["doc"]["blend"]))
print("best:", best["mix"], best["doc"], "section", best["sections"].get(st))
out = paper / "eval" / f"mix_{sec}.json"
json.dump({"versions": [str(v) for v in versions], "stage_a": A, "stage_b": B, "best": best}, open(out, "w"), indent=1)
if "--apply" in sys.argv and best["mix"] != [0] * n:
    shutil.copy(paper / "sections" / f"{sec}.tex", paper / "eval" / f"{sec}.before_mix.tex")
    (paper / "sections" / f"{sec}.tex").write_text(text(best["mix"]), encoding="utf-8")
    print("applied to", paper / "sections" / f"{sec}.tex")
