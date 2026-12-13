"""Build a module-test input bundle: SKILL.md plus the module under test, trimmed to at most 90 KB.

Each test agent reads only its bundle and its test inputs (never corpus/ or analysis/). When a module
is too large, whole subsections are dropped and listed at the end, so the agent knows what it did not see.

    python tests/make_bundle.py <test_id> <module_file> [--drop "2.9" "5.6" ...] [--keep-only "4" "5"] [--extra path ...]

--drop takes section numbers ("1.1", "2", ...); a subsection is dropped when its number equals or starts
with an entry followed by a dot. --keep-only keeps only those top-level sections (plus the title and section 0).
Writes tests/<test_id>/input/bundle.md and prints its size.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SK = ROOT / "skill" / "lexiclay"
LIMIT = 90_000


def blocks(text: str) -> list[tuple[str, str]]:
    """Split a module into (section number, text) blocks at ## and ### headings."""
    out = []
    for part in re.split(r"(?m)^(?=#{2,3} )", text):
        m = re.match(r"#{2,3} (\d+(?:\.\d+)*)\.?\s", part)
        out.append((m.group(1) if m else "", part))
    return out


def dropped(num: str, drops: list[str], keep_only: list[str]) -> bool:
    if not num:
        return False
    if keep_only and num.split(".")[0] not in keep_only + ["0"]:
        return True
    return any(num == d or num.startswith(d + ".") for d in drops)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("test_id")
    ap.add_argument("module")
    ap.add_argument("--drop", nargs="*", default=[])
    ap.add_argument("--keep-only", nargs="*", default=[])
    ap.add_argument("--no-contents", action="store_true", help="drop the module's Contents list")
    ap.add_argument("--extra", nargs="*", default=[], help="more input files (repository paths) appended whole")
    a = ap.parse_args(argv)
    mod = (SK / "modules" / a.module).read_text(encoding="utf-8")
    kept, omitted = [], []
    for num, part in blocks(mod):
        head = part.splitlines()[0]
        if dropped(num, a.drop, a.keep_only) or (a.no_contents and head.strip() == "## Contents"):
            omitted.append(head.lstrip("# ").strip())
        else:
            kept.append(part)
    skill = (SK / "SKILL.md").read_text(encoding="utf-8")
    body = (f"# Test bundle for {a.test_id}\n\nThis bundle holds two files: the LexiClay router `SKILL.md` and the module "
            f"`modules/{a.module}`. Paths inside them are relative to the skill folder `skill/lexiclay/`.\n\n"
            f"=== FILE: SKILL.md ===\n\n{skill}\n\n=== FILE: modules/{a.module} ===\n\n" + "".join(kept))
    if omitted:
        body += ("\n\n=== Omitted from this bundle to stay under 90 KB (not relevant to this test) ===\n\n"
                 + "\n".join(f"- {h}" for h in omitted) + "\n")
    for x in a.extra:
        body += f"\n\n=== FILE: {x} ===\n\n" + (ROOT / x).read_text(encoding="utf-8")
    out = ROOT / "tests" / a.test_id / "input" / "bundle.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(body, encoding="utf-8")
    size = len(body.encode("utf-8"))
    print(f"{out.relative_to(ROOT)}: {size:,} bytes, {len(omitted)} sections omitted")
    return 0 if size <= LIMIT else 1


if __name__ == "__main__":
    sys.exit(main())
