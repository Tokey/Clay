"""Check that the quotes in a skill module occur in the authors' papers (catches invented or garbled quotes).

    python -I scripts/verify_quotes.py skill/lexiclay/modules/05-structure.md [--from-line 470] [--min-words 5]

A quote is any text in straight or curly double quotes with at least --min-words words and no {slot}. It counts as found
when its normalized form (lowercase, quotes, dashes and hyphenation unified, spaces collapsed) occurs in the extracted text
of any T-* or C-* paper in corpus/text/ (or in a file given with --also). Quotes that contain "..." are checked piece by piece.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def norm(s: str) -> str:
    s = s.lower()
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[‐-―−-]", "-", s)
    s = re.sub(r"-\s+", "-", s)
    s = re.sub(r"[^a-z0-9%.,;:'()\-<>=/ ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def corpus_text() -> str:
    parts = []
    for p in sorted((ROOT / "corpus" / "text").glob("*.json")):
        if not p.name.startswith(("T-", "C-")):
            continue
        d = json.loads(p.read_text(encoding="utf-8"))

        def walk(x):
            if isinstance(x, str):
                parts.append(x)
            elif isinstance(x, dict):
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk({k: d.get(k) for k in ("title", "abstract", "sections", "captions")})
    return norm(" ".join(parts))


def quotes(text: str, min_words: int) -> list[str]:
    found = re.findall(r'"([^"\n]{10,400})"|“([^”\n]{10,400})”', text)
    out = []
    for a, b in found:
        q = (a or b).strip()
        if "{" in q or len(q.split()) < min_words:
            continue
        out.append(q)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="verify_quotes")
    ap.add_argument("module")
    ap.add_argument("--from-line", type=int, default=1)
    ap.add_argument("--min-words", type=int, default=5)
    ap.add_argument("--also", nargs="*", default=[], help="extra source files (e.g. the writer's bundle, R4) a quote may come from")
    a = ap.parse_args(argv)
    lines = Path(a.module).read_text(encoding="utf-8").splitlines()[a.from_line - 1:]
    qs = quotes("\n".join(lines), a.min_words)
    corpus = corpus_text() + " " + " ".join(norm(Path(f).read_text(encoding="utf-8")) for f in a.also)
    missing = []
    for q in qs:
        pieces = [norm(x) for x in re.split(r"\.\.\.|…|\[[^\]]*\]", q) if len(x.split()) >= 3]
        if not pieces or not all(p.strip(" .,;:") in corpus for p in pieces):
            missing.append(q)
    n = len(qs)
    print(f"{n} quotes checked, {n - len(missing)} found ({(n - len(missing)) / max(n, 1):.0%}), {len(missing)} not found")
    for q in missing:
        print("  NOT FOUND:", q[:160])
    return 0


if __name__ == "__main__":
    sys.exit(main())
