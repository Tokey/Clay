"""Remove the held-out paper's wording from revise bundles: drop every line in the reference parts
(from "## 3." on) that holds 2 or more 7-word sequences found in the held-out paper and in no other
paper by the authors. Parts 1 and 2 (the section and its report) are the rebuild's own text and stay.
Optionally join two bundles into one, keeping one copy of the shared parts 3, 6, 7 and 9.

usage: clean_bundles.py <in_dir> <out_dir> [--join A.md B.md OUT.md]
"""
import pickle, re, sys
from pathlib import Path

CLAY = Path("H:/Project Clay/Clay")
DOC = "T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual"
words = lambda t: re.findall(r"[a-z0-9]+", t.lower())


def load(f):
    P = pickle.load(open(f, "rb"))
    if isinstance(P, dict):
        P = P.get("paras") or P.get("paragraphs") or []
    return words(" ".join(p.get("raw", "") for p in P if isinstance(p, dict)))


ow = load(CLAY / "corpus/parsed" / f"{DOC}.pkl")
og = {tuple(ow[i:i + 7]) for i in range(len(ow) - 6)}
other = set()
for f in (CLAY / "corpus/parsed").glob("*.pkl"):
    if f.stem == DOC or not f.stem.startswith(("T-", "C-")):
        continue
    try:
        w = load(f)
    except Exception:
        continue
    other.update(g for g in (tuple(w[i:i + 7]) for i in range(len(w) - 6)) if g in og)
ONLY = og - other


def clean(lines):
    cut = next((i for i, l in enumerate(lines) if l.startswith("## 3.")), len(lines))
    keep, n = lines[:cut], 0
    for l in lines[cut:]:
        w = words(l)
        if sum(tuple(w[i:i + 7]) in ONLY for i in range(len(w) - 6)) >= 2:
            n += 1
            continue
        keep.append(l)
    return keep, n


def parts(lines):
    """Split a bundle into (heading, lines) parts at '## ' headings of the top level."""
    out, cur = [], ("", [])
    for l in lines:
        if re.match(r"^## \d+\. ", l):
            out.append(cur)
            cur = (l, [l])
        else:
            cur[1].append(l)
    out.append(cur)
    return out


src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
for b in sorted(src.glob("*.md")):
    keep, n = clean(b.read_text(encoding="utf-8").splitlines())
    (dst / b.name).write_text("\n".join(keep) + "\n", encoding="utf-8")
    print(f"{b.name}: removed {n}")

if "--join" in sys.argv:
    i = sys.argv.index("--join")
    a, b, out = (dst / sys.argv[i + 1]), (dst / sys.argv[i + 2]), (dst / sys.argv[i + 3])
    pa, pb = parts(a.read_text(encoding="utf-8").splitlines()), parts(b.read_text(encoding="utf-8").splitlines())
    shared = ("## 3.", "## 6.", "## 7.", "## 9.")
    lines = [f"# Revision input: {a.stem} and {b.stem}, revised together", ""]
    for tag, pp in ((a.stem, pa), (b.stem, pb)):
        for h, body in pp:
            if h.startswith(("## 1.", "## 2.")):
                lines += [l.replace(h, f"{h} [{tag}]") if l == h else l for l in body]
    for h, body in pa:
        if h.startswith(shared):
            lines += body
    for tag, pp in ((a.stem, pa), (b.stem, pb)):
        for h, body in pp:
            if h.startswith("## 4."):
                lines += [l.replace(h, f"{h} [{tag}]") if l == h else l for l in body]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"joined -> {out.name}: {out.stat().st_size // 1024} KB")
