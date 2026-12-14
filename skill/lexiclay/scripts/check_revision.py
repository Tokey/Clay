"""Check that a revised LaTeX section changed wording only: same numbers, citations, labels and references.

    python check_revision.py <original.tex> <revised.tex> [--tables a.tex b.tex ...] [--json out.json]

A number that left the running text is accepted when the same value stands in one of the --tables files
(the tables the section inputs). Exit code 0: nothing lost or added; 1: something to repair.
The check is mechanical. It does not judge claims or hedges: read the two versions for that.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

CMD_ARG = re.compile(r"\\(label|ref|autoref|cref|Cref|eqref|pageref|input|include|includegraphics|bibliographystyle|bibliography)"
                     r"(\[[^\]]*\])?\{[^}]*\}")
CITE = re.compile(r"\\(?:cite|citep|citet|citeauthor|citeyear)\*?(?:\[[^\]]*\])*\{([^}]*)\}")
NUM = re.compile(r"(?<![A-Za-z\d.,])(\d+(?:,\d{3})+|\d*\.\d+|\d+)(?![\d]|\.\d)")
WORD_NUM = re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|half|twice|double|third|quarter)\b", re.I)


def strip_comments(s: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", s)


def keys(pattern: str, s: str) -> Counter:
    return Counter(k.strip() for m in re.finditer(pattern, s) for k in m.group(1).split(","))


def numbers(s: str) -> Counter:
    s = CITE.sub(" ", CMD_ARG.sub(" ", s))
    s = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?(\{[^}]*\})?", " ", s)
    out = Counter()
    for m in NUM.finditer(s):
        t = m.group(1).replace(",", "")
        t = t.lstrip("0") or "0"
        if t.startswith("."):
            t = "0" + t
        if "." in t:
            t = t.rstrip("0").rstrip(".") or "0"
        out[t] += 1
    return out


def balance(s: str) -> list[str]:
    out = []
    body = re.sub(r"\\[{}$%&_#]", "", s)
    if body.count("{") != body.count("}"):
        out.append(f"braces: {body.count('{')} open, {body.count('}')} close")
    if body.count("$") % 2:
        out.append("odd number of $")
    env = Counter()
    for m in re.finditer(r"\\(begin|end)\{([^}]*)\}", s):
        env[m.group(2)] += 1 if m.group(1) == "begin" else -1
    out += [f"environment {k}: begin/end differ by {v}" for k, v in env.items() if v]
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("original")
    ap.add_argument("revised")
    ap.add_argument("--tables", nargs="*", default=[])
    ap.add_argument("--json", default="")
    a = ap.parse_args()
    o = strip_comments(Path(a.original).read_text(encoding="utf-8", errors="replace"))
    r = strip_comments(Path(a.revised).read_text(encoding="utf-8", errors="replace"))
    tab = Counter()
    for t in a.tables:
        tab += numbers(strip_comments(Path(t).read_text(encoding="utf-8", errors="replace")))
    no, nr = numbers(o), numbers(r)
    missing = sorted(k for k in no if k not in nr)
    rep = dict(
        numbers_missing=[k for k in missing if k not in tab],
        numbers_moved_to_table=[k for k in missing if k in tab],
        numbers_new=sorted(k for k in nr if k not in no),
        cite_missing=sorted(set(keys(CITE.pattern, o)) - set(keys(CITE.pattern, r))),
        cite_new=sorted(set(keys(CITE.pattern, r)) - set(keys(CITE.pattern, o))),
        latex=balance(r), style=[],
    )
    for name, pat in (("label", r"\\label\{([^}]*)\}"), ("ref", r"\\(?:ref|autoref|cref|Cref|eqref)\{([^}]*)\}"),
                      ("input", r"\\input\{([^}]*)\}"), ("section", r"\\(?:sub)*section\*?\{([^}]*)\}")):
        ko, kr = keys(pat, o), keys(pat, r)
        if name == "section":
            ko, kr = Counter(re.findall(pat, o)), Counter(re.findall(pat, r))
        rep[f"{name}_missing"] = sorted(set(ko) - set(kr))
        rep[f"{name}_new"] = sorted(set(kr) - set(ko))
    wo, wr = Counter(w.lower() for w in WORD_NUM.findall(o)), Counter(w.lower() for w in WORD_NUM.findall(r))
    rep["number_words_changed"] = {k: [wo[k], wr[k]] for k in sorted(set(wo) | set(wr)) if wo[k] != wr[k]}
    text = CITE.sub(" ", CMD_ARG.sub(" ", r))
    for name, pat in (("em dash", r"---|\u2014"), ("contraction", r"\b\w+n't\b|\b(it|that|there|let)'s\b|\bwe'(re|ve|ll)\b"),
                      ("exclamation mark", r"!"), ("question mark", r"\?"), ("second person", r"\b[Yy]ou(r)?\b"),
                      ("first person singular", r"\bI\b(?!\.)|\bmy\b")):
        n = len(re.findall(pat, text))
        if n:
            rep["style"].append(f"{name}: {n}")
    rep["words"] = [len(re.findall(r"[A-Za-z]{2,}", CITE.sub(" ", CMD_ARG.sub(" ", x)))) for x in (o, r)]
    bad = any(rep[k] for k in rep if k.endswith(("_missing", "_new")) and k != "numbers_moved_to_table") or rep["latex"] or rep["style"]
    rep["ok"] = not bad
    if a.json:
        Path(a.json).write_text(json.dumps(rep, indent=1), encoding="utf-8")
    for k, v in rep.items():
        if v and k not in ("ok", "words", "numbers_moved_to_table", "number_words_changed"):
            print(f"{k}: {v}")
    print(f"moved to a table: {rep['numbers_moved_to_table']}" if rep["numbers_moved_to_table"] else "moved to a table: none")
    if rep["number_words_changed"]:
        print(f"number words changed (check by reading): {rep['number_words_changed']}")
    print(f"words {rep['words'][0]} -> {rep['words'][1]} | {'OK' if rep['ok'] else 'REPAIR NEEDED'}")
    return 0 if rep["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
