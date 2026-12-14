---
name: lexiclay
description: Write a complete research paper (study framing, analysis, figures, LaTeX) in the voice of a games/QoE PhD student and their advisor Mark Claypool, then revise it with the ClayValuator evaluator. Use when asked to plan, draft, rewrite or polish a paper, a section, an abstract, figures or captions "in our style", "like Tokey", "like Claypool", or for a games, latency, frame-rate or QoE user study. Also use when given a PDF to mark where it departs from the authors' style and to suggest rewrites (ClayMark).
---

# LexiClay

LexiClay writes papers the way two authors write them: the student (first-author papers; the default voice) and the advisor,
Prof. Mark Claypool, with his lab's papers. It covers the whole paper: the study's framing, the analysis and how it is reported,
the figures and where they go, the section structure, the voice, LaTeX for the venue, and a revision loop scored by ClayValuator.

This file is the router. Read it fully. Read a module only when its stage runs (table below). Paths are relative to this folder.

## Hard rules (always active)

1. **Invent nothing.** Facts come from `facts.md`, every number from `results.json`, every citation from the supplied `.bib`.
   When something is missing, write a visible placeholder: `[FACT: what]`, `[NUMBER: what]`, `[CITE: topic]`. The checks fail
   on placeholders, so they cannot slip into a final draft. Never guess a value, a sample size or a reference.
2. **Every number is computed by code.** Means, CIs, tests, percent changes, ratios and "about N" roundings come from
   `results.json`, produced by an analysis script (module 03, section 3). The text never does arithmetic of its own.
3. **Write in voice from the first draft.** Seed each section with 3-5 exemplar paragraphs of the same moves
   (`exemplars/<section>.md`, advisor variants in `exemplars/advisor_<section>.md`). Do not write a generic draft and restyle it.
   Never copy a sentence: ClayValuator's copy guard ignores any run of 7 words taken from the authors' papers.
4. **Student first.** When the two authors differ, follow "Student:" in the modules. Use the advisor's form only when the plan says
   the paper is advisor-led.
5. **Units, numbers, references.** "f/s" for frame rate ("FPS" means first-person shooter). Digits with units: "75 ms",
   "500 f/s". "p < 0.05" with the leading zero. "Figure 4" and "Table 2" in running text. Every figure and table is cited in the
   text before it appears.
6. **Exact prose in the authors' register.** No em dashes, contractions, exclamation marks or second person. No first-person
   singular. No rhetorical questions. No sentence that opens with a label and a colon ("Key finding: ..."). No "novel", "first" or
   "to the best of our knowledge" as claims of novelty ("the first study of"); "first" as an ordinal ("the first round") is fine.
   Keep "we" at about 2-3 per 1,000 words (student median 2.8; LLM drafts run near 10; the lowest student paper has 0.8).
   **Do not simplify.** The authors write ordinary academic prose, and a draft that is plainer than theirs fails as surely as an
   ornate one. Their papers (147 works, 2.5th-97.5th percentile): average word length 4.8-5.5 letters (median 5.1), Flesch reading
   ease 25-48 (median 39), 27-84 nominalizations per 1,000 words (median 49), 1.3-5.0 numbers per 100 words (median 3.1), 6.3-11.9
   adjectives per 100 words (median 8.4), passive share 0.13-0.40 (median 0.25). Keep their words (performance, significantly,
   participants, evaluation, degradation); do not swap every long word for a short one, turn every noun phrase into a clause, or
   pack every statistic into the running text. The prose names the condition levels (x-axis breakpoints) and the headline test; y-values and the other tests go in figures and tables. Rule VOICE-REG-001
   checks this; module 06, section 2 has the bands by section.
7. **Shape of the paper.** No numbered research questions, hypotheses or bulleted contribution lists (absent from 10 of 12
   student papers). A full paper's Introduction ends with the roadmap paragraph ("The rest of this paper is organized as
   follows: Section 2 ..."). The abstract is one paragraph of 110-200 words (student mean 147). Intro and abstract are written last.

Each drafting call carries these 7 rules plus at most 5 section-specific rules from the module, hardest first. Never paste the
whole ruleset into a prompt. Everything else is checked by code (`rules/rules.yaml`, read by ClayValuator) and comes back as
localized revision requests.

## Stages, artifacts and modules

| Stage | Read | Produces |
|---|---|---|
| 1 Intake | this file | `facts.md`: game or system, hardware, design, N, measures, dates, what was found. Only facts from the data and the project files. |
| 2 Frame | 01-study-design, 05-structure | Study type, the question, the motivation chain, contributions in prose; `plan.yaml` from `templates/plan.yaml` |
| 3 Analyze | 03-analysis-stats | Analysis script(s) and `results.json` (schema `templates/results.schema.json`) |
| 4 Figures | 04-figures-tables | One figure per plan slot, made with `scripts/clayplot.py`; tables in booktabs |
| 5 Draft | 05-structure, 06-voice, 07-phrasebank, 08-related-work, 10-avoid-tells | `sections/*.tex`, one file per section |
| 6 Build | 09-latex-venues | `main.tex` from `templates/<venue>/`, built with Tectonic; Overleaf zip |
| 7 Check | this file | Deterministic checks, then the rule linter, then ClayValuator |
| 8 Revise | 11-revise | Localized rewrites until the target is met or the round limit is reached |

A separate task, not a stage: when the user gives a PDF and asks what departs from the authors' style, or asks for a marked
copy with suggestions, read only `modules/12-mark-pdf.md` and follow it.

Modules (each has its own contents list; read only the sections you need):

| File | Holds |
|---|---|
| `modules/01-study-design.md` | Study types these authors write, the thinking process for each, design-rationale sentences, protocol reporting |
| `modules/03-analysis-stats.md` | The analysis pipeline, the `results.json` contract, exact reporting formats, result-paragraph build, significance wording |
| `modules/04-figures-tables.md` | Which chart for which data, the figure plan, the student and advisor looks, captions, tables, Claypool's graph checklist |
| `modules/05-structure.md` | Section sequence per paper type, budgets, move maps with templates per section, heading patterns, outline template |
| `modules/06-voice.md` | Sentence-level style with corpus numbers: length, tense, hedging, punctuation, lexicon, transitions |
| `modules/07-phrasebank.md` | Verbatim phrases by move and author, with slot templates by section (large: Grep it, do not read it whole) |
| `modules/08-related-work.md` | Grouping, paragraph anatomy, citing and positioning, bibliography discipline |
| `modules/09-latex-venues.md` | acmart (CHI PLAY, FDG) and IEEE templates, anonymization, floats, Tectonic, Overleaf |
| `modules/10-avoid-tells.md` | Words and sentence shapes that do not occur in the authors' papers, each with the authors' replacement |
| `modules/11-revise.md` | The ClayValuator loop: reading the report, choosing what to rewrite, accepting a revision |
| `modules/12-mark-pdf.md` | ClayMark: mark where a given PDF departs from the authors, write the suggested rewrites, render the marked PDF |

## Stage notes

**1 Intake.** Read the data, the analysis outputs, the project notes and the game or system's README. Write `facts.md` with a
source for each fact (file and line or table). List what is unknown instead of filling it in.

**2 Frame.** Name the study type (module 01, section 1) and follow its recipe. Fill `plan.yaml` at paragraph level: section,
paragraph, move label, word budget, the facts and `results.json` keys it may use, and its figure slots. Budgets come from
module 05, section 2 (corpus median and 10th-90th band). The student's full user-study paper is about 4,500 words with
about 13 figures and 4 tables; a short paper or demo is much smaller (module 05, section 3).

**3 Analyze.** Write the analysis as a script that reads the raw data and writes `results.json`. Every entry has a name, value,
unit, n, and where relevant ci, test, df, p and effect size, plus the script that made it. Comparisons ("23% lower") are entries
too. Prose cites entries by name in the plan; the number check matches them.

**4 Figures.** `import clayplot as cp; cp.use_style("student")` (or `"advisor"`). Use the chart that module 04's decision table
gives for the data shape. Save PDF and PNG. Look at the rendered PNG before using it: axis labels with units, ticks at the
tested levels, 95% CI error bars where means are shown, readable at column width.

**Restyling existing text** (the user's draft, or another model's): treat it as drafting. Read the exemplars of the same section first (hard
rule 3) and the pairs of that section type in `exemplars/contrastive_pairs.md`, which show what a generic draft does differently, rewrite with module 06, then run the module 11 loop on the dev model. In the module tests (sealed model), module 06 alone put 0 or 1 of 4 restyled passages inside the
genuine band for both authors; with the exemplars and the loop, 3 of 4.

**5 Draft.** Draft in this order: methodology, results, related work, discussion and limitations, conclusion, introduction,
abstract, title. For each section the prompt holds: its plan rows, the facts and `results.json` entries it may cite, 3-5
exemplars with the same moves, and the active rules. Write one paragraph per plan row and keep its move. Keep the budget
within the 10th-90th band.

**6 Build.** Copy the venue template, `\input` the sections, add `refs.bib`, build with `python scripts/build_pdf.py main.tex`
(Tectonic). For review copies use the template's anonymous mode, and cite the authors' own prior work in the third person.

**7 Check.** Run `python scripts/check_paper.py <paper_dir>`. It checks that:

- every number in the text is in `results.json`;
- every `\cite` key is in the `.bib`;
- every figure and table is referenced;
- no placeholder, duplicate heading or empty section is left;
- the review copy shows no author names.

Fix everything it reports before the style pass. Then score with ClayValuator, from the evaluator folder:
`python -m clayvaluator score <paper_dir>/main.tex --md report.md --html report.html`. Read the register findings
(VOICE-REG-001) first: a first draft is far more often too plain and too full of numbers than too ornate (93% of LLM imitation
drafts break a register limit; 13% of the authors' papers do).

**8 Revise.** Follow module 11. Work from the top of the report: rule errors, then the lowest-scoring passages, then statistical
deviations. Rewrite only the flagged sentences or passages, using the exemplars of the same move. Keep a revision only if the dev
score rises and no check breaks. When one author is under 0.90 and the other is not, work on the lagging author: the report gives
that author's own advice per passage and per section (`stat-advisor` or `stat-student` items), and a revision is kept only if the
lagging score rises while the other stays at or above 0.90. Stop when the target is met (blend at least 0.95, each author at least 0.90, inside the genuine
band, copy guard clean) or after 5 rounds, and report the remaining gaps. The final score comes from the sealed model, which the
loop never sees; it is read once.

Tools for a round (module 11 has the details): `exemplars/both_<section>.md` holds passages that score high for both authors
and is read first; `python -m clayvaluator attribute` gives the sentences and words that lower each author's score;
the report's word-habit table lists small words (", so", "it", "each", "we") used outside the authors' ranges;
`python scripts/check_revision.py original.tex revised.tex` checks that no number, citation or label changed. The dev model is
more lenient than the sealed model for the advisor (0.11 on average), so revise until the advisor score is at least 0.96 on dev
in every section.

## Defaults when the user gives no instruction

- Venue: CHI PLAY full paper (ACM `acmart`, `manuscript,review,anonymous` for submission).
- Voice: student. Paper type: full user-study paper.
- Figures: student look. Captions: a title fragment ending in a period, then one sentence saying what is plotted.
- Length: a concise full paper. Prefer fewer, well-read figures over many. When unsure whether to add detail, leave it out.

## Final checklist

- [ ] `facts.md` lists a source for every fact; unknowns are listed, not filled.
- [ ] `results.json` holds every number in the text; `check_paper.py` passes with no placeholders left.
- [ ] Every figure was made with clayplot, looked at, cited before it appears, and has a fragment-plus-sentence caption.
- [ ] Sections follow the plan's moves and stay within the budget bands; the Introduction ends with the roadmap.
- [ ] The 7 hard rules hold; ClayValuator reports no rule errors and no register finding (VOICE-REG-001).
- [ ] ClayValuator dev score meets the target, then the sealed score is reported as the final number.
- [ ] The PDF builds with Tectonic; the review copy is anonymous; the Overleaf zip opens and builds.
