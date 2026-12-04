"""Build one input bundle (at most 90 KB) per skill-module writer.

Each writer agent reads only its bundle, analysis/module_inputs/<module>.md.
A bundle holds whole blocks (one paper, one heading or one quoted line), taken
in priority order until each source's byte budget is spent. The blocks left out
are listed at the end of the bundle, so the writer knows what it did not see.

For a module that already exists in part, the bundle starts with the parts of
that file the writer must stay consistent with (title, contents, paper key) and
its last lines, and says which sections are still to be written.

Usage (from the repository root):
    python scripts/make_module_inputs.py [module ...]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AN = ROOT / "analysis" / "anatomy" / "by_section"
DG = ROOT / "analysis" / "digests"
SK = ROOT / "skill" / "lexiclay"
MOD = SK / "modules"
OUT = ROOT / "analysis" / "module_inputs"
LIMIT = 90_000  # bytes per bundle
HEADROOM = 4_000  # bundle header, part titles and the omitted list

# Papers in priority order. The first entries are the most recent full papers;
# entries are matched as substrings of the block heading.
T_DEFAULT = ["fps-500-tomm-26", "T-FDG-2026-Impact-of-Frametime", "T-i3D-2026", "T-QoMEX-2025-Timing",
             "Effects-of-Network-Latency-on-the-Peekers", "T-FDG-2026-Adaptive-Time-Delay", "T-NOSSDAV-2025",
             "T-FDG-2024-Effects-of-Adaptive", "T-QoMEX-2025-Lead-Rush", "Last-Stand", "Demonstration", "T-MS-Thesis"]
# Study design needs every paper type early: testbed game, demo and thesis.
T_DESIGN = ["fps-500-tomm-26", "T-FDG-2026-Impact-of-Frametime", "T-QoMEX-2025-Lead-Rush", "Demonstration",
            "T-MS-Thesis", "T-i3D-2026", "T-QoMEX-2025-Timing", "Effects-of-Network-Latency-on-the-Peekers",
            "T-FDG-2026-Adaptive-Time-Delay", "T-NOSSDAV-2025", "T-FDG-2024-Effects-of-Adaptive", "Last-Stand"]
C_DEFAULT = ["frame-variation-chi-23", "delay-action-ism", "delay-motion-tomm", "nav-chi-22", "reflex-qomex-25",
             "csgo-lag-21", "frame-variation-mmsys-24", "game-load-fdg-24", "cloud-games", "game-stream-imc-22",
             "twitch-tv", "bbr-prime", "precision-deadline", "perspective", "dragonfly"]
C_DESIGN = ["frame-variation-chi-23", "delay-action-ism", "game-stream-imc-22", "cloud-games", "bbr-prime",
            "csgo-lag-21", "nav-chi-22", "delay-motion-tomm", "reflex-qomex-25", "twitch-tv",
            "frame-variation-mmsys-24", "game-load-fdg-24", "precision-deadline", "perspective", "dragonfly"]


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def nbytes(s: str) -> int:
    return len(s.encode("utf-8"))


def blocks(text: str, marker: str) -> tuple[str, list[tuple[str, str]]]:
    """Split text at lines starting with marker; return (preamble, [(heading, block)])."""
    parts = re.split(rf"(?m)^(?={re.escape(marker)})", text)
    pre = "" if parts[0].startswith(marker) else parts[0]
    out = [(b.splitlines()[0][len(marker):].strip(), b) for b in parts if b.startswith(marker)]
    return pre, out


def ordered(items: list[tuple[str, str]], priority: list[str]) -> list[tuple[str, str]]:
    def rank(h: str) -> int:
        return next((i for i, key in enumerate(priority) if key in h), len(priority))
    return sorted(items, key=lambda kv: rank(kv[0]))


def take(items: list[tuple[str, str]], budget: int) -> tuple[str, list[str]]:
    """Greedy: keep whole blocks in the given order while they fit; list the rest."""
    kept, left, used = [], [], 0
    for head, body in items:
        n = nbytes(body)
        if used + n <= budget:
            kept.append(body)
            used += n
        else:
            left.append(head)
    return "".join(kept), left


def take_lines(text: str, budget: int) -> tuple[str, int]:
    """Keep whole lines from the start; return (text, number of lines dropped)."""
    out, used = [], 0
    lines = text.splitlines(keepends=True)
    for i, ln in enumerate(lines):
        if used + nbytes(ln) > budget:
            return "".join(out), len(lines) - i
        out.append(ln)
        used += nbytes(ln)
    return "".join(out), 0


def section(text: str, heading: str) -> str:
    """Return a Markdown section: from the line starting with heading to the next heading of the same or a higher level."""
    lines = text.splitlines(keepends=True)
    level = len(heading) - len(heading.lstrip("#"))
    start = next(i for i, ln in enumerate(lines) if ln.startswith(heading))
    end = len(lines)
    for j in range(start + 1, len(lines)):
        m = re.match(r"^(#+) ", lines[j])
        if m and len(m.group(1)) <= level:
            end = j
            break
    return "".join(lines[start:end])


def skeleton(block: str, only: str | None = None) -> str:
    """Move-map block without templates: one line per section, 'heading - purpose: label / label / ...'.

    With only (a regex), keep just the sections whose heading matches it."""
    out, sec, labels = [], None, []

    def flush() -> None:
        if sec is not None and (only is None or re.search(only, sec)):
            out.append(f"- {sec}: " + " / ".join(labels))

    for ln in block.splitlines():
        if ln.startswith("## ") or ln.startswith("#### "):
            out.append(ln)
        elif ln.startswith("### "):
            flush()
            sec, labels = ln[4:].strip(), []
        elif ln.startswith("[P"):
            labels.append(ln.split(" | ")[0].split("] ", 1)[-1].strip())
    flush()
    return "\n".join(out) + "\n\n"


def lines_from(items: list[tuple[str, str]], heads: list[str], pattern: str, budget: int) -> tuple[str, list[str]]:
    """For blocks left out of a bundle, keep only their lines matching pattern (one short entry per paper)."""
    entries = []
    for head, body in items:
        if head in heads:
            hits = [ln for ln in body.splitlines() if re.match(pattern, ln)]
            if hits:
                entries.append((head, f"#### {head}\n" + "\n".join(hits) + "\n\n"))
    return take(entries, budget)


class Bundle:
    def __init__(self, module: str, purpose: str):
        self.module, self.purpose = module, purpose
        self.parts: list[tuple[str, str]] = []
        self.omitted: list[str] = []

    def add(self, title: str, body: str, omitted: list[str] | None = None, note: str = "") -> None:
        self.parts.append((title, body.strip() + "\n"))
        if omitted:
            self.omitted.append(f"- {title}: {', '.join(omitted)}")
        if note:
            self.omitted.append(f"- {title}: {note}")

    def text(self) -> str:
        head = [f"# Input bundle for module {self.module}", "",
                f"{self.purpose}", "",
                "This file is the writer's only input. It was cut to at most 90 KB by scripts/make_module_inputs.py,",
                "which keeps whole blocks in priority order (recent full papers first). Parts:", ""]
        head += [f"{i}. {t}" for i, (t, _) in enumerate(self.parts, 1)]
        body = [f"\n\n---\n\n## Part {i}. {t}\n\n{b}" for i, (t, b) in enumerate(self.parts, 1)]
        tail = ["\n\n---\n\n## Omitted for size\n"]
        tail += self.omitted or ["- Nothing."]
        return "\n".join(head) + "".join(body) + "\n".join(tail) + "\n"


def partial_head(path: Path, keep: list[str], todo: str) -> str:
    """Title and contents of a partial module, chosen sections, its last 12 lines, and what is left to write."""
    t = read(path)
    contents = t[: t.index("\n---", t.index("## Contents"))] if "\n---" in t else section(t, "## Contents")
    out = [contents.strip(), ""]
    for h in keep:
        out.append(section(t, h).strip())
        out.append("")
    out.append("Last lines of the file as it stands:\n\n```markdown\n" + "".join(t.splitlines(keepends=True)[-12:]).rstrip() + "\n```")
    out.append(f"\nSTILL TO WRITE: {todo}")
    return "\n".join(out)


def b01() -> Bundle:
    b = Bundle("01-study-design", "Sources: anatomy section 1 (study type and thinking process) of the student's and the advisor's papers, "
               "corpus structure statistics, and the advisor's own recipes from research report R3.")
    b.add("Corpus structure statistics (analysis/digests/structure_stats.md)", read(DG / "structure_stats.md"))
    r3 = read(ROOT / "research" / "R3_paper_writer_architecture.md")
    m = re.search(r"(?ms)^- \*\*The advisor's own recipes\*\*.*?(?=^- \*\*|^#{2,3} |\Z)", r3)
    b.add("The advisor's own recipes (R3, F5)", m.group(0) if m else "(not found)")
    _, t_items = blocks(read(AN / "s1_tokey.md"), "### ")
    txt, t_left = take(ordered(t_items, T_DESIGN), 46_000)
    b.add("Student papers: study type and thinking process (anatomy s1)", txt, t_left)
    _, c_items = blocks(read(AN / "s1_claypool.md"), "### ")
    used = sum(nbytes(p[1]) for p in b.parts)
    txt, c_left = take(ordered(c_items, C_DESIGN), LIMIT - HEADROOM - used - 11_000)
    b.add("Advisor and lab papers: study type and thinking process (anatomy s1)", txt, c_left)
    used = sum(nbytes(p[1]) for p in b.parts)
    txt, left = lines_from(t_items + c_items, t_left + c_left, r"- Study type", LIMIT - HEADROOM - used)
    b.add("Papers left out above: study type only", txt, left)
    return b


def analysis_lines() -> str:
    out = []
    for f in ("s1_tokey.md", "s1_claypool.md"):
        _, items = blocks(read(AN / f), "### ")
        for head, body in items:
            for ln in body.splitlines():
                if ln.startswith("- Analysis performed") or ln.startswith("- Analysis actually performed"):
                    out.append(f"- {head}: {ln[2:]}")
    return "\n".join(out)


def b03() -> Bundle:
    path = MOD / "03-analysis-stats.md"
    b = Bundle("03-analysis-stats", "Sources: the partial module, anatomy section 5 (numbers, units and statistics), the analysis each paper "
               "ran (from anatomy section 1), and the phrasebank's statistical-reporting quotes.")
    b.add("The module as it stands (keep it; append the rest)",
          partial_head(path, ["### 1.1 Paper key", "### 1.4 Defaults this module sets"],
                       "sections 2.5 to 2.11, then 3, 4, 5, 6 and 7, exactly as listed in the Contents."))
    b.add("The results.json schema (templates/results.schema.json). Section 3 must document exactly this schema",
          "```json\n" + read(SK / "templates" / "results.schema.json").strip() + "\n```")
    b.add("Analysis each paper ran, in order (anatomy s1)", analysis_lines())
    pb = read(MOD / "07-phrasebank.md")
    txt, drop = take_lines(section(pb, "## Statistical reporting"), 11_000)
    b.add("Phrasebank: Statistical reporting", txt, note=f"{drop} more quote lines" if drop else "")
    used = sum(nbytes(p[1]) for p in b.parts)
    _, items = blocks(read(AN / "s5_tokey.md"), "### ")
    txt, left = take(ordered(items, T_DEFAULT), int((LIMIT - HEADROOM - used) * 0.6))
    b.add("Student papers: numbers, units and statistics (anatomy s5)", txt, left)
    used = sum(nbytes(p[1]) for p in b.parts)
    _, items = blocks(read(AN / "s5_claypool.md"), "### ")
    txt, left = take(ordered(items, C_DEFAULT), LIMIT - HEADROOM - used)
    b.add("Advisor and lab papers: numbers, units and statistics (anatomy s5)", txt, left)
    return b


def clayplot_api() -> str:
    src = read(SK / "scripts" / "clayplot.py")
    doc = re.match(r'(?s)\s*"""(.*?)"""', src)
    sigs = re.findall(r"(?m)^def ([a-z]\w*\(.*?\)).*?:", src)
    return (doc.group(1).strip() if doc else "") + "\n\nFunctions:\n" + "\n".join(f"- {s}" for s in sigs)


def b04() -> Bundle:
    path = MOD / "04-figures-tables.md"
    b = Bundle("04-figures-tables", "Sources: the partial module, anatomy section 4 (every figure and table), the figure summary, Claypool's own "
               "graph and table rules (R4 part A), accessibility notes (R4 part B) and the clayplot API.")
    b.add("The module as it stands (keep it; append the rest)",
          partial_head(path, ["## 1. Quick rules", "## 2. Evidence base and paper ids"],
                       "sections 9 to 16, exactly as listed in the Contents."))
    b.add("Figure summary (analysis/digests/figures_summary.md)", read(DG / "figures_summary.md"))
    b.add("clayplot API (skill/lexiclay/scripts/clayplot.py)", clayplot_api())
    r4 = read(ROOT / "research" / "R4_figures_claypool_chiplay.md")
    txt, drop = take_lines(section(r4, "### A."), 17_500)
    b.add("Claypool's own graph and table rules (R4, part A)", txt, note=f"{drop} more lines" if drop else "")
    partb = section(r4, "### B.")
    acc = [p for p in re.split(r"(?m)^(?=- \*\*|#### )", partb) if re.search(r"(?i)alt text|accessib|colou?r|palette|grayscale|colorblind", p)]
    txt, drop = take_lines("".join(acc), 5_000)
    b.add("Accessibility and color (R4, part B, excerpts)", txt, note=f"{drop} more lines" if drop else "")
    used = sum(nbytes(p[1]) for p in b.parts)
    room = LIMIT - HEADROOM - used
    _, t_items = blocks(read(AN / "s4_tokey.md"), "### ")
    txt, t_left = take(ordered(t_items, T_DEFAULT), int((room - 6_000) * 0.62))
    b.add("Student papers: figures and tables (anatomy s4)", txt, t_left)
    used = sum(nbytes(p[1]) for p in b.parts)
    _, c_items = blocks(read(AN / "s4_claypool.md"), "### ")
    txt, c_left = take(ordered(c_items, C_DEFAULT), LIMIT - HEADROOM - used - 6_000)
    b.add("Advisor and lab papers: figures and tables (anatomy s4)", txt, c_left)
    used = sum(nbytes(p[1]) for p in b.parts)
    txt, left = lines_from(t_items + c_items, t_left + c_left, r"(General:|- Conventions|- Defect|- Caption)", LIMIT - HEADROOM - used)
    b.add("Papers left out above: caption conventions and defects only", txt, left)
    return b


FULL_MOVES_T = ["fps-500-tomm-26", "T-FDG-2026-Impact-of-Frametime", "T-QoMEX-2025-Timing", "T-i3D-2026"]


def b05() -> Bundle:
    path = MOD / "05-structure.md"
    b = Bundle("05-structure", "Sources: the partial module, structure statistics, the student's move maps (full templates for the four most "
               "recent full papers, move labels for the rest), the advisor's move labels, what the student's papers never do, "
               "and R3 F5 (Swales moves and the advisor's recipes).")
    b.add("The module as it stands (keep it; append the rest)",
          partial_head(path, ["### 1.4 Move labels", "### 1.6 Paper aliases"],
                       "sections 4 to 17, exactly as listed in the Contents."))
    b.add("Corpus structure statistics (analysis/digests/structure_stats.md)", read(DG / "structure_stats.md"))
    r3 = read(ROOT / "research" / "R3_paper_writer_architecture.md")
    b.add("Genre moves and the advisor's recipes (R3, F5)", section(r3, "### F5."))
    _, items = blocks(read(DG / "moves_tokey.md"), "## ")
    full = ordered([kv for kv in items if any(k in kv[0] for k in FULL_MOVES_T)], FULL_MOVES_T)
    txt, left = take(full, 46_000)
    b.add("Student move maps with templates: " + ", ".join(h for h, _ in full if h not in left), txt, left)
    rest = [(h, skeleton(body)) for h, body in ordered(items, T_DEFAULT) if not any(k in h for k in FULL_MOVES_T)] + \
           [(h + " (labels only)", skeleton(body)) for h, body in full if h in left]
    txt, left = take(rest, 13_000)
    b.add("Student move maps, move labels only (other papers)", txt, left)
    _, items = blocks(read(DG / "moves_claypool.md"), "## ")
    txt, left = take([(h, skeleton(body, r"(?i)abstract|introduction|conclusion")) for h, body in ordered(items, C_DEFAULT)], 9_000)
    b.add("Advisor and lab move maps, move labels only (abstract, introduction, conclusion)", txt, left)
    used = sum(nbytes(p[1]) for p in b.parts)
    _, items = blocks(read(AN / "s6_tokey.md"), "### ")
    txt, left = take(ordered(items, T_DEFAULT), LIMIT - HEADROOM - used)
    b.add("What the student's papers never do (anatomy s6)", txt, left)
    return b


def b08() -> Bundle:
    b = Bundle("08-related-work", "Sources: every student related-work paragraph with move labels, the first advisor related-work "
               "exemplars, the phrasebank's citing quotes and the related-work move maps.")
    b.add("Student related-work exemplars (exemplars/related_work.md)", read(SK / "exemplars" / "related_work.md"))
    pb = read(MOD / "07-phrasebank.md")
    txt, drop = take_lines(section(pb, "## Citing prior work"), 14_000)
    b.add("Phrasebank: Citing prior work", txt, note=f"{drop} more quote lines" if drop else "")
    moves = []
    for f in ("moves_tokey.md", "moves_claypool.md"):
        _, items = blocks(read(DG / f), "## ")
        for head, body in ordered(items, T_DEFAULT if "tokey" in f else C_DEFAULT):
            _, secs = blocks(body, "### ")
            rel = [s for h, s in secs if re.search(r"(?i)related|background|prior work", h)]
            if rel:
                moves.append((head, f"#### {head}\n" + "".join(rel if "tokey" in f else [skeleton(s) for s in rel])))
    txt, left = take(moves, 12_000)
    b.add("Related-work move maps (student with templates, advisor labels only)", txt, left)
    used = sum(nbytes(p[1]) for p in b.parts)
    _, items = blocks(read(SK / "exemplars" / "advisor_related_work.md"), "### ")
    txt, left = take(ordered(items, C_DEFAULT), LIMIT - HEADROOM - used)
    b.add("Advisor related-work exemplars (exemplars/advisor_related_work.md)", txt, left)
    return b


BUILDERS = {"01-study-design": b01, "03-analysis-stats": b03, "04-figures-tables": b04, "05-structure": b05, "08-related-work": b08}


def main(argv: list[str]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    names = argv or list(BUILDERS)
    bad = 0
    for name in names:
        text = BUILDERS[name]().text()
        n = nbytes(text)
        (OUT / f"{name}.md").write_text(text, encoding="utf-8")
        flag = "OK" if n <= LIMIT else "OVER LIMIT"
        bad += n > LIMIT
        print(f"{name}: {n:,} bytes {flag}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
