"""Word overlap between the rebuilt paper and the held-out original: share of the rebuild's
7-word sequences found in the original, and the longest shared word run.
usage: overlap.py <rebuild main.tex or .tex> [--json out.json]"""
import json, pickle, re, sys
from pathlib import Path

CLAY = Path("H:/Project Clay/Clay")
DOC = "T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual"


def words(t):
    return re.findall(r"[a-z0-9]+", t.lower())


def tex_text(p):
    p = Path(p)
    t = p.read_text(encoding="utf-8")
    if p.name == "main.tex":
        t = re.sub(r"\\input\{([^}]+)\}", lambda m: (p.parent / (m.group(1) + ("" if m.group(1).endswith(".tex") else ".tex"))).read_text(encoding="utf-8"), t)
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(cite|ref|label|includegraphics|input|bibliography\w*|Description)\{[^}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", " ", t)
    return t


paras = pickle.load(open(CLAY / "corpus/parsed" / f"{DOC}.pkl", "rb"))
if isinstance(paras, dict):
    paras = paras.get("paras") or paras.get("paragraphs") or []
orig = words(" ".join(p.get("raw", "") for p in paras if isinstance(p, dict)))
reb = words(tex_text(sys.argv[1]))
n = 7
og = {tuple(orig[i:i + n]) for i in range(len(orig) - n + 1)}
rg = [tuple(reb[i:i + n]) for i in range(len(reb) - n + 1)]
hit = sum(g in og for g in rg)
# longest common run of words
best, best_at = 0, ""
pos = {}
for i in range(len(orig) - 3):
    pos.setdefault(tuple(orig[i:i + 4]), []).append(i)
for j in range(len(reb) - 3):
    for i in pos.get(tuple(reb[j:j + 4]), []):
        k = 4
        while j + k < len(reb) and i + k < len(orig) and reb[j + k] == orig[i + k]:
            k += 1
        if k > best:
            best, best_at = k, " ".join(reb[j:j + k])
res = {"rebuild_words": len(reb), "original_words": len(orig), "ngram": n,
       "shared_7grams": hit, "share_of_rebuild_7grams": round(hit / max(1, len(rg)), 4),
       "longest_shared_run_words": best, "longest_shared_run": best_at}
print(json.dumps(res, indent=1))
if "--json" in sys.argv:
    json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
