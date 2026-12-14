"""Build a LexiClay paper with Tectonic, and optionally pack an Overleaf zip.

    python scripts/build_pdf.py <paper_dir>/main.tex [--overleaf out.zip]

Tectonic is found on PATH, in $TECTONIC, or in <repo>/tools/. It downloads the LaTeX packages it needs on the first run.
The Overleaf zip holds the .tex, .bib, .bst/.cls and figure files the build used, with paths kept relative, so it can be
uploaded as a new Overleaf project and built there with pdfLaTeX.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

INSTALL = ("Tectonic was not found. Install it (https://tectonic-typesetting.github.io), e.g. download the Windows zip from the "
           "project's GitHub releases and put tectonic.exe in <repo>/tools/, or set TECTONIC=<path to tectonic>.")


def find_tectonic() -> str | None:
    if os.environ.get("TECTONIC") and Path(os.environ["TECTONIC"]).exists():
        return os.environ["TECTONIC"]
    hit = shutil.which("tectonic")
    if hit:
        return hit
    here = Path(__file__).resolve()
    for up in here.parents:
        for name in ("tectonic.exe", "tectonic"):
            cand = up / "tools" / name
            if cand.exists():
                return str(cand)
    return None


def used_files(main: Path) -> list[Path]:
    """The .tex inputs, .bib, class/style files and graphics that main.tex refers to."""
    root = main.parent
    out, todo, seen = [], [main], set()
    # \graphicspath{{figures/}{img/}}: graphics names are looked up in these folders too (the templates set figures/)
    gp = re.search(r"\\graphicspath\{((?:\{[^}]*\})+)\}", re.sub(r"(?<!\\)%.*", "", main.read_text(encoding="utf-8",
                                                                                                errors="replace")))
    gdirs = [root] + ([root / d for d in re.findall(r"\{([^}]*)\}", gp.group(1))] if gp else [])
    while todo:
        p = todo.pop()
        if p in seen or not p.exists():
            continue
        seen.add(p)
        out.append(p)
        t = re.sub(r"(?<!\\)%.*", "", p.read_text(encoding="utf-8", errors="replace"))
        for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", t):
            q = root / m.group(1)
            todo.append(q if q.suffix == ".tex" else q.with_suffix(".tex"))
        for m in re.finditer(r"\\bibliography\{([^}]+)\}", t):
            for b in m.group(1).split(","):
                todo.append((root / b.strip()).with_suffix(".bib"))
        for m in re.finditer(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", t):
            cands = []
            for d in gdirs:
                g = d / m.group(1)
                cands += [g] if g.suffix else [g.with_suffix(s) for s in (".pdf", ".png", ".jpg", ".jpeg", ".eps")]
            out += [c for c in cands if c.exists()][:1]
    out += [p for p in root.glob("*") if p.suffix in (".cls", ".bst", ".sty")]
    return sorted(set(out))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="build_pdf")
    ap.add_argument("main")
    ap.add_argument("--overleaf", default=None, help="write an Overleaf-ready zip to this path")
    a = ap.parse_args(argv)
    main_tex = Path(a.main).resolve()
    if not main_tex.exists():
        print(f"{main_tex} not found")
        return 2
    if a.overleaf:
        with zipfile.ZipFile(a.overleaf, "w", zipfile.ZIP_DEFLATED) as z:
            for f in used_files(main_tex):
                z.write(f, f.relative_to(main_tex.parent).as_posix())
        print(f"Overleaf zip: {a.overleaf}")
    tec = find_tectonic()
    if not tec:
        print(INSTALL)
        return 3
    r = subprocess.run([tec, "--keep-logs", main_tex.name], cwd=main_tex.parent)
    if r.returncode == 0:
        print(f"PDF: {main_tex.with_suffix('.pdf')}")
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
