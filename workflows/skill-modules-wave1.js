export const meta = {
  name: 'skill-modules-wave1',
  description: 'Write or finish LexiClay modules 01, 03, 04, 05, 08, each from one pre-trimmed input bundle (Sonnet, medium effort)',
  phases: [ { title: 'Modules', detail: 'one Sonnet agent per module; args.modules picks which modules run', model: 'sonnet' } ],
}
// Version 2 (2026-12-04). Version 1 ran five Opus writers at xhigh effort on 100-370 KB of digests each and hit the usage
// limit before any file was finished. Now each writer reads one bundle of at most 90 KB built by scripts/make_module_inputs.py,
// runs on Sonnet at medium effort, and a 1-agent pilot comes before the rest (two at a time).
// Run: Workflow({scriptPath: 'workflows/skill-modules-wave1.js', args: {modules: ['05-structure']}})
const P = 'H:\\Project Clay\\Clay'
const SK = `${P}\\skill\\lexiclay`
const IN = `${P}\\analysis\\module_inputs`
const COMMON = `You are writing ONE module of "LexiClay", a skill that lets an LLM agent write complete research papers exactly the way two
authors write them: a games/QoE PhD student (the "student"; PRIORITY: their own first-author papers) and their advisor Prof. Mark Claypool
(the "advisor"; his first-author papers and his lab's papers, which he edits). Their papers: user studies on latency, frame rate, frame-time
stutter and QoE in games (often first-person shooters built in Unity), measurement studies, testbed/game papers, demos, journal extensions.
The evaluator that scores drafts is called ClayValuator.

The skill's modules (cross-reference them by number, do not duplicate their content):
 01-study-design (study types, thinking process, protocol) | 03-analysis-stats | 04-figures-tables | 05-structure (section order, move maps,
 budgets) | 06-voice (sentence-level style, lexicon, numbers) | 07-phrasebank (verbatim phrases, already built) | 08-related-work |
 09-latex-venues | 10-avoid-tells (banned AI-sounding words/structures) | 11-revise (ClayValuator loop). Exemplar paragraphs live in
 ${SK}\\exemplars\\<section>.md (student) and advisor_<section>.md.

INPUT: your bundle file (named below) is your only input. Read it fully, in parts if needed. Do not open any other input file.
It lists at its end what was left out for size; do not guess about papers you have not seen.

Requirements for your module:
- Reader: an LLM agent about to plan or write a paper. Make every rule concrete and checkable (numbers, counts, ranges, exact forms),
  give the positive form ("write X") rather than only bans, give short real examples (<= 25 words, quoted, with the source paper id), and
  {slot} templates. Mark student vs. advisor differences explicitly ("Student:" / "Advisor:"); when they differ, the student's way is the default.
- Base everything on the bundle; when you generalize from few papers say so ("in 3 of 12 student papers"). Mark guesses "(inferred)".
- Examples come only from the papers in the bundle. Never mention or invent any other study.
- Double quotes are only for the papers' own words (the quoted text inside the bundle). Paraphrase the bundle's analyst notes
  (move labels, observations, descriptions) without quote marks, so every quote can be found in the papers.
- The module's own prose: plain and dense, no marketing words, no em dashes.
- WRITE IN PARTS so work survives interruptions: one section per Bash append,  cat >> "<path>" << 'CLAYEOF'  ...  CLAYEOF
  (a new file is first created with the Write tool holding the title, purpose and contents). Finish by running
  grep -n "^## " on the file and checking that every entry of its Contents has a heading; append any that is missing.
- Return a short JSON summary.`

const NEW = (k) => `Your bundle: ${IN}\\${k}.md
Create ${SK}\\modules\\${k}.md. Start it with "# Module NN: <name>", a 3-line purpose statement, and a table of contents.
End it with a checklist an agent can run.`

const CONTINUE = (k, todo) => `Your bundle: ${IN}\\${k}.md
The module file ${SK}\\modules\\${k}.md ALREADY EXISTS and its finished sections are good. Part 1 of the bundle shows its title,
contents, the sections you must stay consistent with (paper key / aliases, defaults) and its last lines.
Do NOT read the whole file, and do NOT rewrite, reorder or repeat existing text. Run  tail -n 5  on the file first to see where it ends,
then APPEND the missing sections (${todo}) in order, with the numbering and titles exactly as in its Contents, one section per append.
Use the same paper aliases and the same style as the existing sections.`

const MODULES = {
  '01-study-design': { lines: '900-1300 lines', head: NEW('01-study-design'), spec: `Module 01: study design and the thinking process for each kind of study.
Content: (1) a taxonomy of the study types these authors write (user study on a network/system condition, frame-rate/stutter study,
testbed or research game paper, demo paper, measurement/crawler study, model/analysis paper, journal extension, thesis) and how to tell which
one a project is; (2) for EACH type, the thinking process as a step-by-step recipe: from the phenomenon to the question, to IVs and their
levels (how levels are chosen and justified, e.g. ranges from prior work or commercial systems), DVs (performance + QoE measures), within vs
between, rounds, practice, randomization/counterbalancing, N, session length, what is held constant, what goes in a pilot, and which analysis
and figures follow; (3) the design-rationale sentences they write (decision | reason) with templates; (4) protocol details as they report them
(recruitment, compensation, IRB, demographics, hardware, questionnaires and scales); (5) worked examples from 4-5 real papers in a compact form;
(6) how they scope and hedge claims.` },
  '03-analysis-stats': { lines: 'about 450-650 appended lines', head: CONTINUE('03-analysis-stats', 'sections 2.5 to 2.11, then 3, 4, 5, 6 and 7'),
    spec: `Module 03: analysis and statistics: what they compute, in what order, and exactly how they report it.
Still to cover, per the Contents: the rest of the analysis pipeline (descriptives, tests, effect sizes, fits and R^2, thresholds such as knee,
acceptability or JND, secondary analyses, what the corpus never does); the results.json contract: document EXACTLY the schema given in
the bundle (templates/results.schema.json; same field names, entry kinds and naming pattern; do not invent other fields), with every
number the text may cite produced by code, comparisons such as "23% lower" as their own entries, rounding rules, and how
scripts/check_paper.py matches numbers in the text to entries and to facts.md; exact reporting formats with examples (p, F, t, chi-square, R^2, CIs, SDs,
percents, ms vs f/s, digits vs words, decimals), student vs advisor; the order results are presented and how each result paragraph is built
(point to figure -> describe axes -> trend with numbers -> test -> take-away); significance wording and hedging; the checklist.` },
  '04-figures-tables': { lines: 'about 350-550 appended lines', head: CONTINUE('04-figures-tables', 'sections 9 to 16'),
    spec: `Module 04: figures and tables.
Still to cover, per the Contents: 9 diagrams, screenshots, photos and listings (client-server timing diagrams, flowcharts, testbed diagrams,
game screenshots with (a)-(d) subcaptions); 10 captions (form, length, period, what the second sentence says; ACM "Figure N:" vs IEEE
"Fig. N:"; table captions above); 11 how the text introduces and reads a figure ("Figure 4 shows ... The x-axis is ... Each point is the mean
... with 95% CI"); 12 tables (when, booktabs, mean (SD) cells, units in the header; typical tables: experimental configuration,
demographics, expected vs measured, summary of prior work); 13 Claypool's graph rules and checklist (from his one-pagers in the bundle);
14 accessibility and color (alt text, palettes, grayscale); 15 corpus defects not to copy (from the "Defect" lines); 16 the pre-submission
figure and table checklist. Tell agents to make every chart with clayplot (functions listed in the bundle).` },
  '05-structure': { lines: 'about 550-800 appended lines', head: CONTINUE('05-structure', 'sections 4 to 17'),
    spec: `Module 05: paper structure: section order, paragraph-level move maps with templates, and word/paragraph budgets.
Still to cover, per the Contents: for EACH section (title, abstract, introduction, related work, methodology and its subsections, analysis,
discussion, limitations, conclusion, future work) the canonical move sequence: move label, what it does, 2-3 templates with {slots} taken from
the move maps, typical length from the statistics (median and 10th-90th band), and student vs advisor variants; include the exact roadmap
paragraph form; then heading and subsection naming patterns (e.g. "3.1 Game Overview", "3.3 User Study", "4.1 Performance"); what never
appears and what is rare (contribution bullet lists? numbered RQs? from the data); an outline template (plan.yaml, paragraph level, with
move labels and word budgets) for a CHI PLAY-length user-study paper; and the checklist.` },
  '08-related-work': { lines: '450-700 lines', head: NEW('08-related-work'), spec: `Module 08: related work: how it is grouped, how each paragraph is built, how prior work is cited, and how the section ends.
Content: (1) section signpost and grouping (how many areas, how they are named as subsections); (2) paragraph anatomy (lead with authors:
"Lastname et al. [N] studied ..."; what each summary sentence includes: who, what system/game, N, manipulation, finding with numbers; how
own-lab work is cited); (3) contrast and positioning sentences that end subsections and the section ("Our work complements ...", "Unlike
previous research ..."), with templates; (4) citation mechanics: numeric [N], et al. rules, multiple citations, citing a game or product,
footnotes for URLs; (5) bibliography discipline for an agent: never invent a reference; cite only entries present in the supplied .bib or
resolved by a script; how to mark a needed citation ("[CITE: topic]") when none is available; (6) student vs advisor differences;
(7) a checklist.` },
  '06-voice': { lines: '700-1000 lines', head: NEW('06-voice'), spec: `Module 06: voice: sentence-level style with corpus numbers.
Content: (1) the measured profile as targets an agent can check: sentence length (mean, 10th/90th), paragraph length and sentences per
paragraph, passive share, person ("we", "our"; never "I" or "you"), tense by section, modals, hedges and boosters, nominalization, citation
density; give student and advisor values side by side and the band to stay in; (2) how sentences open (shares from the open_* features)
and which openers to prefer, with examples; (3) transitions: which connectives they use and how often ("However," vs "Thus,"), which
they avoid; (4) punctuation: commas, semicolons, colons, parentheses, en dashes for ranges, no em dashes, Oxford comma, quotes,
e.g./i.e.; (5) numbers and units: digits vs words, "ms", "f/s", "FPS" as the genre, percent, decimals, ranges, "vs." forms; (6) lexicon:
preferred words and the plain choice for each avoided word (from the signature/anti lists and the imitator rules), with examples;
(7) how results, comparisons and hedged claims are phrased at sentence level (cross-reference 03 for statistics and 07 for verbatim
phrases); (8) student vs advisor differences in one table; (9) a before/after pair for 3 paragraph types, written by you, marked
"constructed example"; (10) a checklist with numeric targets.` },
  '09-latex-venues': { lines: '400-650 lines plus the template files', head: NEW('09-latex-venues'), spec: `Module 09: LaTeX and venues.
Content: (1) the venues these authors publish in (from the bundle) and the class each uses: ACM acmart (CHI PLAY: PACMHCI, sigconf vs
manuscript/review formats; FDG; MMSys) and IEEEtran (QoMEX, NOSSDAV and others), with caption forms ("Figure N:" / "Fig. N."), heading case
and numbering, reference style, float placement; (2) CHI PLAY full papers from R4 part C: length rules, anonymization for review
(\\documentclass[manuscript,review,anonymous]{acmart}, \\author blocks hidden, self-citation in the third person, no acknowledgments, no
identifying URLs or repository links), required ACM metadata (CCS concepts, keywords, rights block), figure description/alt text;
(3) preamble the authors' papers need (booktabs, graphicx, siunitx only if used, hyperref handled by acmart), units and number
formatting in LaTeX (e.g. "75~ms", "500~f/s"), non-breaking spaces before \\ref and \\cite, "Figure~\\ref{fig:x}"; (4) figure and table
LaTeX for the student look (width, placement [t], caption below figures and above tables, \\Description for ACM); (5) bibliography: BibTeX,
ACM-Reference-Format, entry hygiene; (6) building: scripts/build_pdf.py with Tectonic, the Overleaf zip, common build errors and fixes;
(7) a checklist. ALSO create the CHI PLAY template folder ${SK}\\templates\\chiplay\\ with: main.tex (acmart, manuscript,review,anonymous,
title, anonymous author placeholder, abstract, CCS concepts and keywords placeholders, \\input of each section file, bibliography),
sections\\01-introduction.tex ... sections\\07-conclusion.tex (one per section of the student's full user-study paper, each holding only
its \\section heading, a \\label and a LaTeX comment listing the section's moves from module 05), figures\\README.md (put PDFs from
clayplot here), and refs.bib with two clearly fake placeholder entries keyed placeholder2025a/b that the agent must replace. Do not run
LaTeX; the lead builds it.` },
  '10-avoid-tells': { lines: '500-800 lines', head: NEW('10-avoid-tells'), spec: `Module 10: avoid tells: words, phrases and sentence shapes that do not occur in the authors' papers, each with the authors' replacement.
Content: (1) the principle: the target is the authors' measured habits, not a ban list; every item gives the positive form; (2) the
banned and limited words (from the validated tells table and the TELL-LEXI rules) as a table: word | author rate vs other researchers |
verdict | write instead; (3) phrases (TELL-PHRA) and transitions (TELL-TRAN) the same way; (4) sentence and paragraph shapes LLM drafts
produce and these authors do not (label-colon openers, "This highlights", "not just X but Y", triplets, rhetorical questions, summary
sentences closing every paragraph, bold inline labels, bullet lists in prose sections, em dashes), each with an author-style rewrite
drawn from the bundle's examples or constructed and marked "constructed example"; (5) document-level habits: "we" density, hedging and
boosting rates, signposting, contribution lists, numbered RQs, "In summary"/"Overall" closers, with the authors' rates from the bundle;
(6) which tells actually separate LLM drafts in this corpus and which barely occur (from the validation shares), so an agent knows where
to spend effort; (7) how the linter reports each item (rule ids) and how to fix a report; (8) a pre-submission checklist. Do not write
anything about detectors or about hiding machine authorship: the goal is to write the way these authors write.` },
}

const SCHEMA = { type: 'object', properties: { file: { type: 'string' }, lines: { type: 'number' }, sections: { type: 'array', items: { type: 'string' } } }, required: ['file'] }
const picked = (args && Array.isArray(args.modules)) ? args.modules : Object.keys(MODULES)
for (const k of picked) if (!MODULES[k]) throw new Error(`unknown module ${k}`)
log(`modules: ${picked.join(', ')} (Sonnet, medium effort, one bundle each)`)
const res = await parallel(picked.map(k => () => agent(
  `${COMMON}\n\n${MODULES[k].head}\n\n${MODULES[k].spec}\nTarget: ${MODULES[k].lines}.`,
  { label: `module:${k}`, phase: 'Modules', model: 'sonnet', effort: 'medium', schema: SCHEMA })))
return res.map((r, i) => ({ module: picked[i], ok: !!r, lines: r ? r.lines : 0, sections: r ? r.sections : [] }))
