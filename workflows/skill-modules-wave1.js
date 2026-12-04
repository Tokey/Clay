export const meta = {
  name: 'skill-modules-wave1',
  description: 'Write five modules of the clay-paper-writer skill (study design, analysis/stats, figures/tables, structure, related work) from corpus digests',
  phases: [ { title: 'Modules', detail: 'one agent per module file in skill/clay-paper-writer/modules/' } ],
}
const P = 'H:\\Project Clay'
const SK = `${P}\\skill\\clay-paper-writer`
const COMMON = `You are writing ONE module of "clay-paper-writer", a skill that lets an LLM agent write complete research papers exactly the way two
authors write them: a games/QoE PhD student (the "student", PRIORITY: their own first-author papers) and their advisor Prof. Mark Claypool
(the "advisor"; his first-author papers and his lab's papers, which he edits). Their papers: user studies on latency, frame rate, frame-time
stutter and QoE in games (often first-person shooters built in Unity), measurement studies, testbed/game papers, demos, journal extensions.

The skill's modules (cross-reference them by number, do not duplicate their content):
 01-study-design (study types, thinking process, protocol) | 03-analysis-stats | 04-figures-tables | 05-structure (section order, move maps,
 budgets) | 06-voice (sentence-level style, lexicon, numbers) | 07-phrasebank (verbatim phrases, already built) | 08-related-work |
 09-latex-venues | 10-avoid-tells (banned AI-sounding words/structures) | 11-revise (evaluator loop). Exemplar paragraphs live in
 ${SK}\\exemplars\\<section>.md (student) and advisor_<section>.md.

Requirements for your module:
- Reader: an LLM agent about to plan or write a paper. Make every rule concrete and checkable (numbers, counts, ranges, exact forms),
  give the positive form ("write X") rather than only bans, give short real examples (<= 25 words, quoted, with the source paper id), and
  {slot} templates. Mark student vs. advisor differences explicitly ("Student:" / "Advisor:"); when they differ, the student's way is the default.
- Base everything on the input files; when you generalize from few papers say so ("in 3 of 12 student papers"). Mark guesses "(inferred)".
- Start the file with "# Module NN: <name>", a 3-line purpose statement, and a table of contents. End with a checklist an agent can run.
- The module's own prose: plain and dense, no marketing words, no em dashes.
- WRITE IN PARTS so work survives interruptions: create the file with the Write tool once you have the first ~30% (TOC + first sections),
  then append each further part with the Bash tool:  cat >> "<path>" << 'CLAYEOF'  ...  CLAYEOF
  Finish with a final check that the file has all sections in the TOC.
- Return a short JSON summary.`

const MODULES = [
  { key: '01-study-design', lines: '900-1300', prompt: `Module 01: study design and the thinking process for each kind of study.
Inputs (read fully): ${P}\\analysis\\anatomy\\by_section\\s1_tokey.md and ${P}\\analysis\\anatomy\\by_section\\s1_claypool.md
(section 1 "Study type and thinking process" of 27 deep-read papers: RQs, motivation chains, design decisions with stated reasons, user-study
parameters, analysis order, how claims are scoped). Also read ${P}\\analysis\\digests\\structure_stats.md and, in
${P}\\research\\R3_paper_writer_architecture.md, the part "The advisor's own recipes" under F5 (Claypool's methodology one-pager).
Content: (1) a taxonomy of the study types these authors write (user study on a network/system condition, frame-rate/stutter study,
testbed or research game paper, demo paper, measurement/crawler study, model/analysis paper, journal extension, thesis) and how to tell which
one a project is; (2) for EACH type, the thinking process as a step-by-step recipe: from the phenomenon to the question, to IVs and their
levels (how levels are chosen and justified, e.g. ranges from prior work or commercial systems), DVs (performance + QoE measures), within vs
between, rounds, practice, randomization/counterbalancing, N, session length, what is held constant, what goes in a pilot, and which analysis
and figures follow; (3) the design-rationale sentences they write (decision | reason) with templates; (4) protocol details as they report them
(recruitment, compensation, IRB, demographics, hardware, questionnaires and scales); (5) worked examples from 4-5 real papers in a compact form;
(6) how they scope and hedge claims. Target ${'${LINES}'} lines.
Save to ${SK}\\modules\\01-study-design.md` },
  { key: '03-analysis-stats', lines: '600-900', prompt: `Module 03: analysis and statistics: what they compute, in what order, and exactly how they report it.
Inputs: ${P}\\analysis\\anatomy\\by_section\\s5_tokey.md and s5_claypool.md (numbers, units and statistics conventions of 27 papers; read fully);
then use the Grep tool (output_mode content, -A 5) on ${P}\\analysis\\anatomy\\by_section\\s1_tokey.md and s1_claypool.md for the pattern
"Analysis actually performed" to get the analysis each paper ran and the order results are presented. Also skim the "Statistical reporting" and
"Reporting results and numbers" sections of ${SK}\\modules\\07-phrasebank.md (Grep for those headings; read about 150 lines after each).
Content: (1) the analysis pipeline they actually run (data cleaning, exclusions, per-participant aggregation, normalization, means with 95% CI,
ANOVA / t-tests / regression / correlation / mixed models, effect sizes, fits and R^2, thresholds such as JND or acceptability), with when each
is used; (2) results.json contract: every number the text may cite must exist in a machine-readable results file produced by code (fields:
name, value, unit, ci, n, test, df, p, effect, source script); comparisons ("23% lower") computed in code; (3) exact reporting formats with
examples (how p-values, F, t, chi-square, R^2, CIs, SDs, percents, ms vs f/s are written; digits vs words; decimals), student vs advisor;
(4) the order results are presented and how each result paragraph is built (point to figure -> describe axes -> state trend with numbers ->
test -> take-away); (5) significance wording and hedging; (6) a checklist. Target ${'${LINES}'} lines. Save to ${SK}\\modules\\03-analysis-stats.md` },
  { key: '04-figures-tables', lines: '800-1100', prompt: `Module 04: figures and tables: which chart for which data, where figures go, how they look, how captions and the text refer to them.
Inputs (read fully): ${P}\\analysis\\anatomy\\by_section\\s4_tokey.md, s4_claypool.md (every figure/table of 27 papers: section, chart type,
encoding, caption style, how the text refers to it, placement), ${P}\\analysis\\digests\\figures_summary.md, and
${P}\\research\\R4_figures_claypool_chiplay.md sections A (Claypool's own graph and table rules, quoted from his one-pagers) and B (CI error
bars, bar vs line, QoE plots, palettes, matplotlib rcParams, alt text). Also read the docstring and function list of the plotting helper
${SK}\\scripts\\clayplot.py (the module must tell agents to use it: use_style("student"|"advisor"), line_ci, small_multiples, grouped_bars,
threshold_line, likert_bars, cdf, fit_line, save).
Visual facts measured by the lead from the contact sheets (use them): STUDENT 2024-2026 plots are matplotlib with default DejaVu Sans font, full
box frame, no grid; one series per panel in pure blue (performance: success rate, score) or green (QoE), black for derived curves (fraction
acceptable); circle markers with capped 95% CI error bars; x ticks only at the tested levels (e.g. 0/75/150/225 ms); fixed y ranges (0-100 for
%, 1-5 for QoE); multi-series plots use black o / firebrick s / blue D / green ^ with a framed legend inside the axes; small multiples (2x4)
with tinted panel backgrounds per task category (light green / blue / purple) and panel titles; dashed vertical threshold lines with rotated
labels ("Almost always unacceptable"); grouped bars navy/green with hatching for the second condition; dual-axis plot (QoE left, score right)
in an early paper; many icon-based client-server timing diagrams (message boxes, dotted arrows, colored message text), flowcharts with filled
boxes, and game screenshots; captions "Figure N: <fragment>." often two fragments: "Overall QoE vs. spike magnitude. Mean with 95% confidence
interval." (IEEE: "Fig. N: ..."). ADVISOR plots: gnuplot look, Helvetica, thin lines with point markers (+, x, *, squares), many series per plot,
unframed legend, units spelled out ("Delay (milliseconds)"), Likert bars in salmon with end labels, older plots with cream backgrounds, longer
explanatory captions; lab papers: testbed diagrams with device icons, screenshots of games with (a)-(d) subcaptions, photos of participants.
Content: (1) decision table: data shape -> chart (categorical IV x continuous DV, two IVs, distributions, time series, relationships, Likert,
acceptability/threshold curves, demographics); (2) figure plan of a typical paper: which figures, how many, in which section, in what order
(game screenshot or system diagram early, setup table, results figures by DV, summary/threshold figure); (3) the student look and the advisor
look as concrete settings and as clayplot calls; (4) captions: form, length, period, what the second sentence says; (5) how the text introduces
and reads a figure ("Figure 4 shows ... The x-axis is ... Each point is the mean ... with 95% CI"); (6) tables: when, form (booktabs, caption
above, mean (SD) cells, units in header), typical tables (experimental configuration, demographics, expected vs measured); (7) Claypool's graph
checklist; (8) a pre-submission figure checklist. Target ${'${LINES}'} lines. Save to ${SK}\\modules\\04-figures-tables.md` },
  { key: '05-structure', lines: '900-1300', prompt: `Module 05: paper structure: section order, paragraph-level move maps with templates, and word/paragraph budgets.
Inputs (read fully): ${P}\\analysis\\digests\\moves_tokey.md (per student paper and section: purpose + per paragraph "[P#] move label | template")
and ${P}\\analysis\\digests\\structure_stats.md (corpus counts: paragraphs, words, sentences per paragraph per section, section orders, figures per
paper). Also read ${P}\\analysis\\anatomy\\by_section\\s6_tokey.md (what the student's papers never do) and, in
${P}\\research\\R3_paper_writer_architecture.md, F5 (Swales CARS moves and the advisor's one-pager recipes for introduction, abstract,
methodology, conclusion, related work, outline). For the advisor's variants use the Grep tool on ${P}\\analysis\\digests\\moves_claypool.md
(e.g. for "### 1 Introduction", "Conclusion", "Abstract", "-A 12") rather than reading all of it.
Content: (1) the canonical section sequence per paper type (full user-study paper, short/demo paper, testbed/game paper, journal extension,
thesis chapter) with paragraph and word budgets from the stats (median and 10th-90th band); (2) for EACH section (abstract, introduction,
related work, methodology and its subsections, results/analysis, discussion, limitations, conclusion, future work) the canonical move sequence:
move label, what it does, 2-3 templates with {slots} taken from the move maps, typical length, and variants; include the exact roadmap
paragraph form; (3) subsection naming patterns (e.g. "3.1 Game Overview", "3.3 User Study", "4.1 Performance"); (4) what never appears
(contribution bullet lists? numbered RQs? etc., from the data); (5) an outline template (plan.yaml-like, paragraph level, with move labels and
word budgets) for a CHI PLAY-length user-study paper. Target ${'${LINES}'} lines. Save to ${SK}\\modules\\05-structure.md` },
  { key: '08-related-work', lines: '450-700', prompt: `Module 08: related work: how it is grouped, how each paragraph is built, how prior work is cited, and how the section ends.
Inputs: ${SK}\\exemplars\\related_work.md (all student related-work paragraphs with move labels; read fully) and
${SK}\\exemplars\\advisor_related_work.md (read the first ~600 lines); the "Citing prior work" part of ${SK}\\modules\\07-phrasebank.md
(Grep for "## Citing prior work" and read ~200 lines from there); Grep ${P}\\analysis\\digests\\moves_tokey.md for "Related" with -A 15.
Content: (1) section signpost and grouping (how many areas, how they are named as subsections); (2) paragraph anatomy (lead with authors:
"Lastname et al. [N] studied ..."; what each summary sentence includes: who, what system/game, N, manipulation, finding with numbers; how
own-lab work is cited); (3) contrast and positioning sentences that end subsections and the section ("Our work complements ...", "Unlike
previous research ..."), with templates; (4) citation mechanics: numeric [N], et al. rules, multiple citations, citing a game or product,
footnotes for URLs; (5) bibliography discipline for an agent: never invent a reference; cite only entries present in the supplied .bib or
resolved by a script; how to mark a needed citation ("[CITE: topic]") when none is available; (6) student vs advisor differences;
(7) a checklist. Target ${'${LINES}'} lines. Save to ${SK}\\modules\\08-related-work.md` },
]
const SCHEMA = { type: 'object', properties: { file: { type: 'string' }, lines: { type: 'number' }, sections: { type: 'array', items: { type: 'string' } } }, required: ['file'] }
const res = await parallel(MODULES.map(m => () => agent(`${COMMON}\n\n${m.prompt.replace('${LINES}', m.lines)}`,
  { label: `module:${m.key}`, phase: 'Modules', schema: SCHEMA })))
return res.map((r, i) => ({ module: MODULES[i].key, ok: !!r, lines: r ? r.lines : 0 }))