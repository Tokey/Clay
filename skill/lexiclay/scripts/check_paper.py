"""Deterministic checks for a LexiClay paper, run before any style scoring.

    python scripts/check_paper.py <paper_dir> [--main main.tex] [--results results.json] [--facts facts.md]
                                  [--bib refs.bib] [--authors "Name One" "Name Two"] [--json out.json]

Checks
  numbers       every number in the text matches a value in results.json or facts.md at the precision written
  citations     every \\cite key is in the .bib; reports .bib entries never cited (info)
  references    every figure/table label is referenced; every \\ref has a label; floats referenced before they appear
  placeholders  [FACT: ...], [NUMBER: ...], [CITE: ...], TODO, XXX, ?? left in the text
  sections      duplicate headings and sections with almost no text
  anonymity     in review mode: author names from --authors or facts.md, and first-person self-citation

Exit code 1 when any error is found. Errors must be fixed; warnings should be; info is for the record.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

NUM = re.compile(r"(?<![\w.\\])[-−]?\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\w])|(?<![\w.\\])[-−]?\d+(?:\.\d+)?(?![\w])")
# Numbers that need no source: CI levels, alpha thresholds, scale ends, years, and small counts written as labels.
ALWAYS_OK = {0.0, 1.0, 0.05, 0.01, 0.001, 95.0, 0.95, 5.0, 7.0, 100.0}


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


def strip_comments(tex: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", tex)


def gather_tex(main: Path) -> list[tuple[Path, str]]:
    """main.tex plus every \\input / \\include file, in order."""
    out, seen = [], set()

    def visit(p: Path) -> None:
        if p in seen or not p.exists():
            return
        seen.add(p)
        t = strip_comments(read(p))
        out.append((p, t))
        for m in re.finditer(r"\\(?:input|include)\{([^}]+)\}", t):
            # LaTeX resolves \input against the main file's folder; fall back to the including file's folder
            for base in (main.parent, p.parent):
                q = base / m.group(1)
                q = q if q.suffix == ".tex" else q.with_suffix(".tex")
                if q.exists():
                    visit(q)
                    break
    visit(main)
    return out


def body_text(tex: str) -> str:
    """Remove commands whose arguments are not prose (labels, refs, cites, includes, environments' names, URLs)."""
    tex = re.sub(r"\\begin\{CCSXML\}.*?\\end\{CCSXML\}", " ", tex, flags=re.S)   # ACM concept ids are not numbers
    t = re.sub(r"\\(?:label|ref|autoref|cref|Cref|eqref|cite[tp]?|citep|citet|citeauthor|includegraphics|input|include|"
               r"bibliography|bibliographystyle|url|href|begin|end|usepackage|documentclass|setcopyright|acmConference|"
               r"acmYear|acmDOI|acmISBN|acmPrice|acmBooktitle|acmVolume|acmNumber|acmArticle|acmMonth|ccsdesc|"
               r"setlength|vspace|hspace|newcommand|renewcommand|definecolor|resizebox|scalebox|multicolumn|multirow|"
               r"cline|cmidrule|specialrule|arraystretch|fontsize)\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})*", " ", tex)
    t = re.sub(r"\\(?:tiny|small|footnotesize|normalsize|large|Large)\b", " ", t)
    return t


def line_of(tex: str, pos: int) -> int:
    return tex.count("\n", 0, pos) + 1


def allowed_values(results: dict, facts: str) -> list[float]:
    vals: list[float] = []

    def walk(x) -> None:
        if isinstance(x, bool):
            return
        if isinstance(x, (int, float)):
            vals.append(float(x))
        elif isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, str):
            for m in NUM.finditer(x):
                vals.append(to_float(m.group(0)))
    walk(results.get("entries", results))
    for m in NUM.finditer(facts):
        vals.append(to_float(m.group(0)))
    return vals


def to_float(s: str) -> float:
    return float(s.replace(",", "").replace("−", "-"))


def matches(x: float, decimals: int, vals: list[float], pct: bool) -> bool:
    tol = 0.5 * 10 ** (-decimals) + 1e-9
    for v in vals:
        for cand in ((v, v * 100) if pct else (v,)):
            if abs(abs(cand) - abs(x)) <= tol:
                return True
    return False


def check_numbers(files, vals, findings) -> None:
    for path, tex in files:
        body = body_text(tex)
        if "\\begin{document}" in tex and path.name == "main.tex":
            body = body_text(tex.split("\\begin{document}", 1)[1])
        for m in NUM.finditer(body):
            s = m.group(0)
            x = to_float(s)
            ctx = body[max(0, m.start() - 25): m.end() + 12].replace("\n", " ")
            if x in ALWAYS_OK or (1950 <= x <= 2100 and "." not in s):
                continue
            if re.search(r"(Section|Figure|Fig\.|Table|Eq\.|Equation|Appendix|Chapter|Step|Phase|Study|Experiment)~?\s*$",
                         body[max(0, m.start() - 14): m.start()]):
                continue
            if re.match(r"\s*(pt|em|ex|cm|mm|in|\\textwidth|\\linewidth|\\columnwidth)\b", body[m.end(): m.end() + 14]):
                continue
            decimals = len(s.split(".")[1]) if "." in s else 0
            pct = bool(re.match(r"\s*(\\%|%|percent)", body[m.end(): m.end() + 9]))
            if not matches(x, decimals, vals, pct):
                findings.append(("error", "numbers", f"{path.name}", f"'{s}' is not in results.json or facts.md: ...{ctx}..."))


def check_citations(files, bib: Path | None, findings) -> None:
    keys_used = []
    for path, tex in files:
        for m in re.finditer(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]+)\}", tex):
            for k in m.group(1).split(","):
                keys_used.append((path.name, line_of(tex, m.start()), k.strip()))
    if bib is None or not bib.exists():
        if keys_used:
            findings.append(("error", "citations", "-", "no .bib file found, but the text cites"))
        return
    keys_bib = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", read(bib)))
    for f, ln, k in keys_used:
        if k not in keys_bib:
            findings.append(("error", "citations", f"{f}:{ln}", f"\\cite key '{k}' is not in {bib.name}"))
    unused = keys_bib - {k for _, _, k in keys_used}
    if unused:
        findings.append(("info", "citations", bib.name, f"{len(unused)} entries never cited: {', '.join(sorted(unused)[:12])}"))


def check_references(files, findings) -> None:
    labels, refs = {}, []
    order = []
    for path, tex in files:
        events = []
        for m in re.finditer(r"\\label\{([^}]+)\}", tex):
            labels[m.group(1)] = (path.name, line_of(tex, m.start()))
            events.append((m.start(), "label", m.group(1)))
        for m in re.finditer(r"\\(?:ref|autoref|cref|Cref)\{([^}]+)\}", tex):
            for k in m.group(1).split(","):
                refs.append((path.name, line_of(tex, m.start()), k.strip()))
                events.append((m.start(), "ref", k.strip()))
        order += [(kind, k) for _, kind, k in sorted(events)]
    used = {k for _, _, k in refs}
    for k, (f, ln) in labels.items():
        if k.split(":")[0] in ("fig", "tab") and k not in used:
            findings.append(("error", "references", f"{f}:{ln}", f"{k} is never referenced in the text"))
    for f, ln, k in refs:
        if k not in labels:
            findings.append(("error", "references", f"{f}:{ln}", f"\\ref{{{k}}} has no \\label"))
    seen_ref = set()
    for kind, k in order:
        if kind == "ref":
            seen_ref.add(k)
        elif k.split(":")[0] in ("fig", "tab") and k not in seen_ref and k in used:
            findings.append(("warning", "references", labels[k][0], f"{k} appears before the text first refers to it"))


def check_placeholders(files, findings) -> None:
    pat = re.compile(r"\[(?:FACT|NUMBER|CITE)[^\]]*\]|\bTODO\b|\bXXX\b|\?\?|\\todo\{")
    for path, tex in files:
        for m in pat.finditer(tex):
            findings.append(("error", "placeholders", f"{path.name}:{line_of(tex, m.start())}", f"placeholder left: {m.group(0)[:60]}"))


def check_sections(files, findings) -> None:
    heads = []
    whole = "\n".join(re.sub(r"\\(?:input|include)\{[^}]+\}", " ", t) for _, t in files)
    for path, tex in [(Path("document"), whole)]:
        parts = re.split(r"(\\(?:sub)*section\*?\{[^}]*\})", tex)
        for i in range(1, len(parts), 2):
            name = re.sub(r"\\(?:sub)*section\*?\{|\}$", "", parts[i]).strip()
            nxt = parts[i + 1] if i + 1 < len(parts) else ""
            words = len(re.findall(r"[A-Za-z]{2,}", body_text(nxt)))
            heads.append(name.lower())
            depth = parts[i].count("sub")
            nxt_head = parts[i + 2] if i + 2 < len(parts) else ""
            opens_deeper = bool(nxt_head) and nxt_head.count("sub") > depth  # its text sits in its subsections
            if words < 20 and not opens_deeper:
                findings.append(("warning", "sections", path.name, f"section '{name}' has almost no text ({words} words)"))
    for h in {h for h in heads if heads.count(h) > 1}:
        findings.append(("error", "sections", "-", f"duplicate heading '{h}'"))


def check_anonymity(files, authors: list[str], findings) -> None:
    main_tex = files[0][1] if files else ""
    review = bool(re.search(r"\\documentclass\[[^\]]*(anonymous|review)", main_tex))
    if not review:
        findings.append(("info", "anonymity", files[0][0].name if files else "-", "not in review/anonymous mode; anonymity not checked"))
        return
    for path, tex in files:
        text = body_text(tex)
        for name in authors:
            for part in (name, name.split()[-1]):
                if len(part) > 2 and re.search(rf"\b{re.escape(part)}\b", text):
                    findings.append(("error", "anonymity", path.name, f"author name '{part}' appears in the review copy"))
                    break
        for m in re.finditer(r"\b(?:our|we)\s+(?:previous|prior|earlier)\s+(?:work|study|paper)s?\b|\bwe\s+previously\b", text, re.I):
            findings.append(("warning", "anonymity", f"{path.name}:{line_of(text, m.start())}",
                             f"'{m.group(0)}' reveals authorship; cite own work in the third person"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="check_paper")
    ap.add_argument("paper_dir")
    ap.add_argument("--main", default="main.tex")
    ap.add_argument("--results", default="results.json")
    ap.add_argument("--facts", default="facts.md")
    ap.add_argument("--bib", default=None)
    ap.add_argument("--authors", nargs="*", default=None)
    ap.add_argument("--json", default=None)
    a = ap.parse_args(argv)
    d = Path(a.paper_dir)
    files = gather_tex(d / a.main)
    if not files:
        print(f"no {a.main} in {d}")
        return 2
    findings: list[tuple[str, str, str, str]] = []
    res_p, facts_p = d / a.results, d / a.facts
    results = json.loads(read(res_p)) if res_p.exists() else {}
    facts = read(facts_p) if facts_p.exists() else ""
    if not res_p.exists():
        findings.append(("error", "numbers", "-", f"{a.results} not found; every number needs a source"))
    check_numbers(files, allowed_values(results, facts), findings)
    bib = Path(a.bib) if a.bib else next(iter(sorted(d.glob("*.bib"))), None)
    check_citations(files, bib, findings)
    check_references(files, findings)
    check_placeholders(files, findings)
    check_sections(files, findings)
    authors = a.authors
    if authors is None:
        m = re.search(r"(?im)^authors?:\s*(.+)$", facts)
        authors = [x.strip() for x in m.group(1).split(",")] if m else []
    check_anonymity(files, authors, findings)
    rank = {"error": 0, "warning": 1, "info": 2}
    findings.sort(key=lambda f: (rank[f[0]], f[1]))
    for sev, check, where, msg in findings:
        print(f"{sev:8s} {check:13s} {where:22s} {msg}")
    n_err = sum(f[0] == "error" for f in findings)
    print(f"\n{n_err} errors, {sum(f[0] == 'warning' for f in findings)} warnings, {sum(f[0] == 'info' for f in findings)} info")
    if a.json:
        Path(a.json).write_text(json.dumps([dict(zip(("severity", "check", "where", "message"), f)) for f in findings], indent=1),
                                encoding="utf-8")
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main())
