"""Count lines of each writer bundle that carry text of the held-out paper (7-gram containment).
usage: leak.py <bundle.md> [...]"""
import pickle, re, sys
from pathlib import Path

CLAY = Path("H:/Project Clay/Clay")
DOC = "T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual"
words = lambda t: re.findall(r"[a-z0-9]+", t.lower())
paras = pickle.load(open(CLAY / "corpus/parsed" / f"{DOC}.pkl", "rb"))
if isinstance(paras, dict):
    paras = paras.get("paras") or paras.get("paragraphs") or []
ow = words(" ".join(p.get("raw", "") for p in paras if isinstance(p, dict)))
og = {tuple(ow[i:i + 7]) for i in range(len(ow) - 6)}
# 7-grams the held-out paper shares with the authors' other papers are habits, not leaks
other = set()
for f in (CLAY / "corpus/parsed").glob("*.pkl"):
    if f.stem == DOC or not f.stem.startswith(("T-", "C-")):
        continue
    try:
        P = pickle.load(open(f, "rb"))
    except Exception:
        continue
    if isinstance(P, dict):
        P = P.get("paras") or P.get("paragraphs") or []
    w = words(" ".join(p.get("raw", "") for p in P if isinstance(p, dict)))
    other.update(g for g in (tuple(w[i:i + 7]) for i in range(len(w) - 6)) if g in og)
only = og - other
print(f"held-out 7-grams: {len(og)}, also in other author papers: {len(og & other)}, unique to it: {len(only)}")
for b in sys.argv[1:]:
    n_lines, n_words, ex = 0, 0, []
    for ln in Path(b).read_text(encoding="utf-8").splitlines():
        w = words(ln)
        g = [tuple(w[i:i + 7]) for i in range(len(w) - 6)]
        if len(g) < 6:
            continue
        c = sum(x in only for x in g) / len(g)
        if c >= 0.3:
            n_lines += 1
            n_words += len(w)
            ex.append(f"{c:.2f} {ln[:110]}")
    print(f"{Path(b).name}: {n_lines} lines, {n_words} words with >=30% of their 7-grams unique to the held-out paper")
    for e in ex[:6]:
        print("    ", e)
