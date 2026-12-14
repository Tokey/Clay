"""python -m claymark <command> ...

Commands:
  mark PAPER.pdf --out DIR [--model dev|sealed] [--root R] [--exclude DOC_ID ...]
        Score the PDF with ClayValuator, find the sentences, words, paragraphs, sections and figures that
        depart from the authors, and write DIR/marks.json, DIR/figures/*.png, DIR/suggestions.json (empty,
        to fill in) and DIR/<name>.marked.pdf (the PDF with the marks and a report, no rewrites yet).
  render PAPER.pdf DIR [--out F]
        Read DIR/marks.json and DIR/suggestions.json and write the final PDF: the marks, each with its
        suggested rewrite as a note, and report pages that list every suggestion.
"""
import argparse
import json
import sys
from pathlib import Path


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = argv[0], argv[1:]
    ap = argparse.ArgumentParser(prog=f"claymark {cmd}")
    ap.add_argument("paper")
    if cmd == "mark":
        ap.add_argument("--out", required=True)
        ap.add_argument("--root", default=None)
        ap.add_argument("--model", default="auto")
        ap.add_argument("--exclude", nargs="*", default=[])
        a = ap.parse_args(rest)
        from .mark import run
        data, pdf = run(a.paper, a.out, a.root, a.model, set(a.exclude) or None)
        S = data["summary"]
        print(f"scores: student {S['scores']['tokey']:.3f}, advisor {S['scores']['claypool']:.3f}, blend {S['scores']['blend']:.3f}")
        print("marks:", ", ".join(f"{v} {k}" for k, v in S["counts"].items() if v), f"| not placed: {S['not_located']}")
        print("wrote", pdf)
    elif cmd == "render":
        ap.add_argument("dir")
        ap.add_argument("--out", default=None)
        a = ap.parse_args(rest)
        from .render import build_pdf
        d = Path(a.dir)
        data = json.loads((d / "marks.json").read_text(encoding="utf-8"))
        sug = json.loads((d / "suggestions.json").read_text(encoding="utf-8")) if (d / "suggestions.json").exists() else None
        out = Path(a.out) if a.out else d / (Path(a.paper).stem + ".claymark.pdf")
        print("wrote", build_pdf(a.paper, data, sug, out))
    else:
        print(f"unknown command {cmd}\n{__doc__}")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
