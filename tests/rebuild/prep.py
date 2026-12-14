"""Build the writer bundles, the LaTeX skeleton and the figure placeholders for the held-out rebuild.

The bundles carry the parts of the skill each writer needs, with every line that quotes or names the
held-out paper removed, plus the study notes. Writers see their bundle and nothing of the paper.
"""
import json
import re
import shutil
from pathlib import Path

R = Path(r"H:/Project Clay/Clay")
SK = R / "skill/lexiclay"
RB = Path(r"H:/Project Clay/Papers/rebuild-fdg26-spikes")
DOC = "T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual"
BAD = re.compile(r"spikes-P|spikes26|Frametime-Spikes|SuperTux|Super ?Tux|platformer|penguin|Collectable|7-Jump|Z-Jump", re.I)
removed = {}


def clean(text, where):
    keep, n = [], 0
    for ln in text.splitlines():
        if BAD.search(ln):
            n += 1
            continue
        keep.append(ln)
    removed[where] = removed.get(where, 0) + n
    return "\n".join(keep)


def sec(module, numbers):
    """Top-level sections ('## N. ...') of a module, by number."""
    s = (SK / "modules" / module).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^(?=## )", s)
    out = [p for p in parts if any(re.match(rf"## {n}\. ", p) for n in numbers)]
    return clean("\n".join(out).strip(), module)


def exemplars(name, k):
    s = (SK / "exemplars" / name).read_text(encoding="utf-8")
    ents = [e for e in re.split(r"(?m)^(?=### )", s)[1:] if not BAD.search(e) and DOC not in e]
    return f"#### Exemplars from {name} (read for rhythm and moves; never copy a run of 7 or more words)\n\n" + "\n\n".join(e.strip() for e in ents[:k])


def facts_part(heads):
    s = (RB / "facts.md").read_text(encoding="utf-8")
    parts = re.split(r"(?m)^(?=## )", s)
    return "\n".join(p for p in parts if any(p.startswith("## " + h) for h in heads)).strip()


skill_head = clean("\n".join((SK / "SKILL.md").read_text(encoding="utf-8").splitlines()[:58]), "SKILL.md")
common = (f"## LexiClay router, first part (hard rules and defaults)\n\n{skill_head}\n\n"
          f"## Module 06 (voice), sections 3, 4 and 9\n\n{sec('06-voice.md', [3, 4, 9])}")
notes = {n: (RB / n).read_text(encoding="utf-8") for n in ("facts.md", "results.json", "figures.md", "tables.md", "plan.md")}
bibkeys = "\n".join(f"{m.group(1)}: {m.group(2)[:110]}" for m in
                    re.finditer(r"@\w+\{(r\d+),.*?title\s*=\s*[{\"](.+?)[}\"],", (RB / "refs.bib").read_text(encoding="utf-8"), re.S))

LABELS = """Labels to use (the figure files are placeholders made from the study's own plots):
- Figure 1 \\label{fig:screenshot} file fig1.png (game screenshot; placed in the Introduction or Section 3.1)
- Figure 2 \\label{fig:interaction-levels} file fig2.png; Figure 3 \\label{fig:jump-levels} file fig3.png (method)
- Figure 4 \\label{fig:success-overall} fig4.png; Figure 5 \\label{fig:success-task} fig5.png;
  Figure 6 \\label{fig:qoe-overall} fig6.png; Figure 7 \\label{fig:qoe-task} fig7.png; Figure 8 \\label{fig:acceptable} fig8.png (results)
- Table 1 \\label{tab:config} (experimental configuration), Table 2 \\label{tab:demographics}, Table 3 \\label{tab:lag} (expected vs measured lag): method
- Table 4 \\label{tab:r2-performance}, Table 5 \\label{tab:r2-qoe}: results
- Sections: \\label{sec:intro}, \\label{sec:related}, \\label{sec:method}, \\label{sec:results}, \\label{sec:discussion}, \\label{sec:limitations}, \\label{sec:conclusion}
Cite with \\cite{rN}, where N is the citation number in the notes (refs.bib has keys r1 to r21)."""

W = {
    "w1a-method": dict(
        task="Section 3 (Methodology), about 1,350 words, with subsections 3.1 Game Overview, 3.2 Modifications for Experiments, "
             "3.3 User Study, 3.4 Demographics, 3.5 Hardware (names may follow the skill), the figure environments for Figures 2 and 3 "
             "(and Figure 1 if you place it in 3.1), and Tables 1 to 3 as booktabs LaTeX. Files: sections/03-method.tex, "
             "tables/tab-config.tex, tables/tab-demographics.tex, tables/tab-lag.tex (input the tables from the section).",
        parts=[common, "## Module 05, section 8 (methodology and its subsections)\n\n" + sec("05-structure.md", [8]),
               "## Module 04, section 12 (tables)\n\n" + sec("04-figures-tables.md", [12]),
               "## Module 09, section 8 (figure and table LaTeX)\n\n" + sec("09-latex-venues.md", [8]),
               exemplars("both_methodology.md", 2)],
        notes=["facts.md", "tables.md", "figures.md", "plan.md"]),
    "w1b-results": dict(
        task="Section 4 (Analysis: the results), about 350 to 450 words plus figure and table environments: 4.1 Performance "
             "(Figures 4 and 5, Table 4), 4.2 Visual Smoothness/Quality of Experience (Figures 6 to 8, Table 5). "
             "Files: sections/04-results.tex, tables/tab-r2-performance.tex, tables/tab-r2-qoe.tex.",
        parts=[common, "## Module 03, section 5 (order of results and how a result paragraph is built)\n\n" + sec("03-analysis-stats.md", [5]),
               "## Module 06, section 8 (phrasing results, comparisons and hedged claims)\n\n" + sec("06-voice.md", [8]),
               "## Module 04, section 10 (captions)\n\n" + sec("04-figures-tables.md", [10]),
               exemplars("both_results.md", 2)],
        notes=["results.json", "figures.md", "tables.md", "plan.md"], facts=["Measures", "Analysis methods", "Results"]),
    "w2-intro-related": dict(
        task="Section 1 (Introduction, about 500 words, ending with the roadmap paragraph) and Section 2 (Related Work, about 700 "
             "words: a one-line signpost, then 2.1 Impact of Frame Rate on Games, 2.2 Frametime Variation and Games, 2.3 "
             "Navigation-Based Game Tasks; names may follow the skill). Files: sections/01-introduction.tex, sections/02-related-work.tex.",
        parts=[common, "## Module 05, sections 6 and 7 (introduction, related work)\n\n" + sec("05-structure.md", [6, 7]),
               "## Module 08, sections 2 and 5 (paragraph anatomy; contrast, gap and positioning moves)\n\n" + sec("08-related-work.md", [2, 5]),
               exemplars("both_introduction.md", 2), exemplars("both_related_work.md", 1)],
        notes=["facts.md", "plan.md"], bib=True),
    "w3-discussion-end": dict(
        task="The title, the abstract (one paragraph, about 110 to 150 words, no citations), Section 5 (Discussion, about 220 words), "
             "Section 6 (Limitations, about 200 words) and Section 7 (Conclusion, about 350 words, ending with future work). "
             "Files: sections/title.tex (only \\title{...}), sections/00-abstract.tex (only the abstract environment), "
             "sections/05-discussion.tex, sections/06-limitations.tex, sections/07-conclusion.tex.",
        parts=[common, "## Module 05, sections 4, 5, 10, 11 and 12 (title, abstract, discussion, limitations, conclusion)\n\n"
               + sec("05-structure.md", [4, 5, 10, 11, 12]),
               "## Module 06, section 8 (phrasing results, comparisons and hedged claims)\n\n" + sec("06-voice.md", [8]),
               exemplars("abstract.md", 2), exemplars("both_discussion.md", 1), exemplars("both_limitations.md", 1),
               exemplars("both_conclusion.md", 2)],
        notes=["facts.md", "results.json", "plan.md"]),
}
(RB / "bundles").mkdir(exist_ok=True)
sizes = {}
for k, w in W.items():
    body = [f"# Writer bundle: {k}\n\nYour task: {w['task']}\n\n{LABELS}\n"] + w["parts"]
    for n in w["notes"]:
        body.append(f"## Study notes: {n}\n\n{notes[n]}")
    if w.get("facts"):
        body.append("## Study notes: facts.md (the parts on measures, analysis and results)\n\n" + facts_part(w["facts"]))
    if w.get("bib"):
        body.append("## refs.bib keys and titles\n\n" + bibkeys)
    text = "\n\n".join(body) + "\n"
    assert not BAD.search(text.replace(notes["facts.md"], "").replace(notes["figures.md"], "").replace(notes["tables.md"], "")
                          .replace(notes["results.json"], "").replace(facts_part(w.get("facts") or ["-"]), "").replace(bibkeys, "")), k
    (RB / "bundles" / f"{k}.md").write_text(text, encoding="utf-8")
    sizes[k] = len(text.encode()) // 1024
print("bundle KB:", sizes)
print("lines removed (held-out paper):", removed)

# skeleton: main.tex from the template, figures as placeholders, empty folders
for d in ("sections", "tables", "figures"):
    (RB / d).mkdir(exist_ok=True)
src = R / "analysis/figures" / DOC
for i, f in enumerate(sorted(src.glob("figure*_p*.png"), key=lambda p: int(re.search(r"figure(\d+)", p.name).group(1))), 1):
    shutil.copy(f, RB / "figures" / f"fig{i}.png")
shutil.copy(SK / "templates/chiplay/main.tex", RB / "main.tex")
m = (RB / "main.tex").read_text(encoding="utf-8")
m = m.replace("\\documentclass[manuscript,review,anonymous]{acmart}", "\\documentclass[sigconf,review,anonymous]{acmart}")
m = re.sub(r"\\title\{\{Title of the Paper: Subtitle if Needed\}\}", r"\\input{sections/title}", m)
m = re.sub(r"\\begin\{abstract\}.*?\\end\{abstract\}", r"\\input{sections/00-abstract}", m, flags=re.S)
m = m.replace("\\nocite{placeholder2025a,placeholder2025b}\n", "")
m = m.replace("{keyword one}, {keyword two}, {keyword three}, {keyword four}", "frametime spikes, platformer games, player performance, quality of experience")
(RB / "main.tex").write_text(m, encoding="utf-8")
print("figures:", sorted(p.name for p in (RB / "figures").glob("*.png")))
print([ln for ln in m.splitlines() if "input" in ln or "documentclass" in ln])
