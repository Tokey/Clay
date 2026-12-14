export const meta = {
  name: 'clay-finish-a',
  description: 'Finish Clay: research report sections, ClayMark suggestions, contrastive-pair drafts, dev hard negatives, rebuild notes',
  phases: [
    { title: 'Research', detail: 'R2, R3, R4 missing sections (Sonnet medium)' },
    { title: 'Marker', detail: 'suggestions for the final private PDF (Sonnet medium)' },
    { title: 'Pairs', detail: 'fact notes (Haiku) then generic drafts (Haiku, Sonnet)' },
    { title: 'Hard negatives', detail: '8 skill-guided drafts for the dev model (Sonnet medium)' },
    { title: 'Rebuild notes', detail: 'study notes and BibTeX of the held-out paper (Sonnet, Haiku)' },
  ],
}

const R = 'H:/Project Clay/Clay'
const S = '<scratchpad>/fin'
const RB = 'H:/Project Clay/Papers/rebuild-fdg26-spikes'
const HELD = 'T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual'
const PUBLIC = 'Rules: this repository is public. Never mention the private test paper or its topic, any file under H:/Project Clay/Papers, any <data-drive> path, or the owner\'s personal name or email; call the two authors "the student" and "the advisor" (Mark Claypool may be named). Do not run git. Edit only the file named. Do not browse the web.'
const PRIVATE = 'Private work, local only: what you read under H:/Project Clay/Papers stays there. Write only the files named. Do not run git. Do not browse the web.'

const SUMMARY = { type: 'object', properties: { summary: { type: 'string' } }, required: ['summary'] }

function research() {
  const r1 = `${R}/research/R1_evaluator_methods.md`
  return [
    agent(`${PUBLIC}

Finish the research report ${R}/research/R2_llm_tells_and_feedback.md. It has a Summary and Findings but lacks two sections that R1 (${r1}) has; copy R1's format for both and append them at the end:
1. "## DECISIONS", numbered D1., D2., ...: 5 to 10 decisions the project took from R2's findings. Each must be true of the built project: open the file that carries it before you write it, and cite its repo path (candidates: skill/lexiclay/modules/10-avoid-tells.md, skill/lexiclay/modules/11-revise.md, skill/lexiclay/modules/06-voice.md, evaluator/clayvaluator/habits.py, evaluator/clayvaluator/rules.py, evaluator/clayvaluator/attribute.py, scripts/build_rules.py). If a finding was not acted on, one decision may say so and why.
2. "## References": only the sources R2's text names, in R1's tagged form ([web] with the URL when the text gives one, [disk] for files in the repo, [unverified] otherwise). Add no source the text does not name.
Also remove any "draft" or "TODO" marker in the header. Keep all other text unchanged; edit in place.`,
      { label: 'R2 decisions+refs', phase: 'Research', model: 'sonnet', effort: 'medium', schema: SUMMARY }),
    agent(`${PUBLIC}

Finish the research report ${R}/research/R3_paper_writer_architecture.md:
1. Replace the status line that says "DRAFT IN PROGRESS" with: Status: complete (2026-12-14); "As built" notes record where the build differs from the plan.
2. Write the Summary (it now says "TODO (written last)."): 150 to 250 words on what the report found and decided.
3. Write the section "## Existing tools and code" (now a TODO): the third-party tools the report names, then the project's own code they led to, as a list with repo paths (skill/lexiclay/SKILL.md, skill/lexiclay/modules/, skill/lexiclay/scripts/, skill/lexiclay/exemplars/, evaluator/clayvaluator/, marker/claymark/). Check each path exists before you list it.
4. Check each D decision against the built project. Under any decision built differently or not built, add one line "As built: ..." citing the file. The file skill/lexiclay/exemplars/contrastive_pairs.md is being added in this same round and holds the contrastive pairs the report asks for; cite it as built.
5. Write "## References" in R1's tagged form (see the References section of ${r1}) with only the sources R3's text names.
Remove every remaining TODO. Keep all other text unchanged; edit in place.`,
      { label: 'R3 summary+tools+refs', phase: 'Research', model: 'sonnet', effort: 'medium', schema: SUMMARY }),
    agent(`${PUBLIC}

Finish the research report ${R}/research/R4_figures_claypool_chiplay.md. It has a Summary and Findings with its sources inline (about 33 URLs). Append, in R1's format (${r1}):
1. "## DECISIONS", numbered D1., D2., ...: 5 to 10 decisions the project took from R4's findings on figures and tables. Each must be true of the built project: open the file that carries it before you write it, and cite its repo path (candidates: skill/lexiclay/modules/04-figures-tables.md, skill/lexiclay/scripts/clayplot.py, marker/claymark/figures.py, scripts/build_rules.py).
2. "## References": every source the text cites, deduplicated, tagged [web] with its URL as given inline. Do not re-fetch them; say once, under the heading, that the links were not re-checked on 2026-12-14.
Keep all other text unchanged; edit in place.`,
      { label: 'R4 decisions+refs', phase: 'Research', model: 'sonnet', effort: 'medium', schema: SUMMARY }),
  ]
}

function marker() {
  const d = 'H:/Project Clay/Papers/<private-paper>/claymark_final'
  return agent(`${PRIVATE}

Follow ${R}/skill/lexiclay/modules/12-mark-pdf.md, the part on writing suggestions. The marker has run on the final PDF of a paper. Its marks are listed in ${d}/marks.md; the paper's LaTeX sections are in H:/Project Clay/Papers/<private-paper>/sections/.
Fill ${d}/suggestions.json, keeping its structure (marks.<id>.suggestion and marks.<id>.note; sections.<sec>.suggestion and sections.<sec>.note):
- each sentence, word or rule mark: a rewrite of the marked text in the voice the mark names (student or advisor; see module 06 of the skill), keeping every fact, number and citation, plus a one-line note on what changed;
- the section mark: a note of 2 or 3 sentences on what to change in that section;
- figure and table marks: a one-line note only if module 04 or the mark finds a problem, otherwise leave both fields empty.
Add no new facts. Then run:
cd "${R}/marker" && ../.venv/Scripts/python.exe -X utf8 -m claymark render "H:/Project Clay/Papers/<private-paper>/main.pdf" "${d}"
and check that it wrote the marked PDF. Summarize in 3 lines: marks answered, render result, anything skipped.`,
    { label: 'ClayMark suggestions', phase: 'Marker', model: 'sonnet', effort: 'medium', schema: SUMMARY })
}

const NOTES = { type: 'object', properties: { items: { type: 'array', items: { type: 'object',
  properties: { id: { type: 'string' }, section: { type: 'string' }, words: { type: 'integer' }, notes: { type: 'array', items: { type: 'string' } } },
  required: ['id', 'section', 'words', 'notes'] } } }, required: ['items'] }
const DRAFTS = { type: 'object', properties: { items: { type: 'array', items: { type: 'object',
  properties: { id: { type: 'string' }, text: { type: 'string' } }, required: ['id', 'text'] } } }, required: ['items'] }

async function pairs() {
  const facts = await agent(`Read ${S}/pairs_src.json: a list of 24 paragraphs from research papers, each with id, section, words and text. For each paragraph, list what it says as 3 to 8 short notes: its claims, numbers, named systems or games, definitions, and citations (write a citation as [cite]). Use your own plain words and do not keep the paragraph's phrasing; fragments are fine. Return every id with its section and words copied from the file.`,
    { label: 'pair notes', phase: 'Pairs', model: 'haiku', effort: 'low', schema: NOTES })
  if (!facts || !facts.items) return null
  const half = (k) => facts.items.filter((_, i) => i % 2 === k)
  const ask = (items) => `For each item below, write one paragraph of about the given number of words for the given section of a research paper on games, networks or quality of experience, using only its notes. Write it the way you normally would. Keep [cite] where a note has one. Return every id.\n\n${JSON.stringify(items, null, 1)}`
  const [a, b] = await parallel([
    () => agent(ask(half(0)), { label: 'generic drafts (haiku)', phase: 'Pairs', model: 'haiku', effort: 'low', schema: DRAFTS }),
    () => agent(ask(half(1)), { label: 'generic drafts (sonnet)', phase: 'Pairs', model: 'sonnet', effort: 'low', schema: DRAFTS }),
  ])
  return { notes: facts.items, haiku: a && a.items, sonnet: b && b.items }
}

const HN = [
  ['T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutt', 'tokey'],
  ['T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Exp', 'tokey'],
  ['T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-', 'tokey'],
  ['T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Ad', 'tokey'],
  ['C-Conf-2022-game-stream-imc-22', 'claypool'],
  ['C-Conf-2026-search-wifi-icnc-26', 'claypool'],
  ['C-Jour-2020-delay-motion-tomm', 'claypool'],
  ['C-Conf-2021-csgo-net-local-21', 'claypool'],
]
const HNRES = { type: 'object', properties: { key: { type: 'string' }, words: { type: 'integer' }, voice_score_before: { type: 'number' },
  blend_before: { type: 'number' }, revised_passage_start: { type: 'string' } }, required: ['key', 'words', 'voice_score_before'] }

function hardNegatives(manifest) {
  return manifest.map(([key, who]) => {
    const out = `${R}/validation/generated/dev_hard/llm_imitation/${key}__skill_sonnet.md`
    return agent(`Write one practice draft for the training set of a style evaluator, then revise it once.
1. Read the bundle ${S}/hn/${key}.md: a brief of a real study, the first part of the LexiClay router, sections 3, 4, 8 and 9 of the voice module, and one exemplar passage per section. Write in the voice the bundle names (${who === 'tokey' ? 'the student' : 'the advisor'}).
2. Write a paper of 1,700 to 1,900 words in Markdown: "# <title>", then "## Abstract", "## Introduction", "## Related Work" (short), "## Methodology", "## Results", "## Discussion", "## Conclusion". Use only the brief's facts and numbers. Cite with [1], [2], ... placeholders. No tables, figures or code. Never copy a sentence from the brief or the exemplars.
3. Save it as ${out} (create the folders).
4. Score it once on the dev model:
cd "${R}/evaluator" && ../.venv/Scripts/python.exe -X utf8 -m clayvaluator score "${out}" --root .. --model dev --md "${S}/hn/${key}.score.md" --quiet
5. Open the score report. Take the passage with the lowest score for the ${who} profile and rewrite that passage once, following the report's advice for it. Save the file. Do not score again.
Return key, words (after revision), voice_score_before (the document's ${who} score from step 4), blend_before, and the first 8 words of the passage you rewrote.`,
      { label: `hard neg ${key.slice(0, 28)}`, phase: 'Hard negatives', model: 'sonnet', effort: 'medium', schema: HNRES })
  })
}

function rebuildNotes() {
  const txt = `${R}/analysis/papers_txt/${HELD}.txt`
  const figs = `${R}/analysis/figures/${HELD}/`
  return [
    agent(`${PRIVATE}

We will test the LexiClay skill by rebuilding a published paper from study notes alone: the writers will see your notes, never the paper. Read the paper text ${txt} and view the crops in ${figs} (figure1_p2.png to figure8_p8.png, table1_p5.png to table3_p6.png). Write, in ${RB}/:
- facts.md: everything a writer needs, as terse notes in your own words: the problem and why it matters; what prior work found, with the citation numbers [n] the paper uses; the gap; the research questions or hypotheses; the game and its tasks; how frametime spikes were injected and their levels; design, procedure, participants and demographics, hardware and software; measures; analysis methods; every result with its numbers and statistics; the discussion's interpretations; limitations; future work; contributions. Never copy a sentence; no run of more than 6 words from the paper except names, titles, numbers and terms.
- results.json: a list of every number the paper reports, each {id, quantity, value, unit, condition, section}.
- figures.md: for each figure and table (Figures 1 to 8, Tables 1 to 3): what it shows (type, axes, series, units), the key values a reader takes away, which section refers to it, and its crop file name. Use the facts in the captions, not their wording.
- tables.md: the content of Tables 1 to 3 as Markdown tables (data only).
Do not write the paper. Summarize in 3 lines with counts (notes, numbers, figures).`,
      { label: 'rebuild facts', phase: 'Rebuild notes', model: 'sonnet', effort: 'medium', schema: SUMMARY }),
    agent(`${PRIVATE}

Convert the reference list in ${RB}/refs_original.txt (text extracted from a PDF; entries numbered [1], [2], ...) into BibTeX at ${RB}/refs.bib. One entry per reference, with keys r1, r2, ... matching the numbers, so the in-text [n] maps to r<n>. Fields: author, title, booktitle or journal, year, publisher, pages and doi when present. Join words split by line-break hyphens. Write only that file and report the number of entries.`,
      { label: 'rebuild refs.bib', phase: 'Rebuild notes', model: 'haiku', effort: 'low', schema: SUMMARY }),
  ]
}

const [res, mk, pr, hn, rb] = await Promise.all([
  Promise.all(research()),
  marker(),
  pairs(),
  Promise.all(hardNegatives(HN)),
  Promise.all(rebuildNotes()),
])
return { research: res, marker: mk, pairs: pr, hard_negatives: hn, rebuild: rb }
