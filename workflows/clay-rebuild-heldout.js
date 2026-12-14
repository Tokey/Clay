export const meta = {
  name: 'clay-rebuild-heldout',
  description: 'Blind rebuild of a held-out published paper from study notes: 4 Fable writers, then a Sonnet claim checker per writer',
  phases: [
    { title: 'Write', detail: 'four writers from filtered skill bundles; score on dev_ho at most twice', model: 'fable' },
    { title: 'Check', detail: 'claims, numbers, citations and LaTeX against the notes', model: 'sonnet' },
  ],
}

const RB = 'H:/Project Clay/Papers/rebuild-fdg26-spikes'
const PRIVATE = 'Private work, local only: write only under H:/Project Clay/Papers/rebuild-fdg26-spikes. Do not run git. Do not browse the web or search for any paper.'
const SCORE = (inFile, out) => `cd "H:/Project Clay/Clay/evaluator" && ../.venv/Scripts/python.exe -X utf8 -m clayvaluator score "${inFile}" --root .. --model dev_ho --quiet --md "${out}"`

const W = [
  { key: 'w1a-method', kb: 63, files: ['sections/03-method.tex', 'tables/tab-config.tex', 'tables/tab-demographics.tex', 'tables/tab-lag.tex'], scoreFiles: ['sections/03-method.tex'] },
  { key: 'w1b-results', kb: 71, files: ['sections/04-results.tex', 'tables/tab-r2-performance.tex', 'tables/tab-r2-qoe.tex'], scoreFiles: ['sections/04-results.tex'] },
  { key: 'w2-intro-related', kb: 75, files: ['sections/01-introduction.tex', 'sections/02-related-work.tex'], scoreFiles: ['sections/01-introduction.tex', 'sections/02-related-work.tex'] },
  { key: 'w3-discussion-end', kb: 78, files: ['sections/title.tex', 'sections/00-abstract.tex', 'sections/05-discussion.tex', 'sections/06-limitations.tex', 'sections/07-conclusion.tex'], scoreFiles: ['sections/00-abstract.tex', 'sections/05-discussion.tex', 'sections/06-limitations.tex', 'sections/07-conclusion.tex'] },
]

const WRES = { type: 'object', properties: {
  files: { type: 'array', items: { type: 'string' } }, words: { type: 'integer' },
  runs: { type: 'array', items: { type: 'object', properties: { run: { type: 'integer' }, tokey: { type: 'number' }, claypool: { type: 'number' }, blend: { type: 'number' } }, required: ['run', 'tokey', 'claypool'] } },
  notes: { type: 'string' } }, required: ['files', 'words', 'runs'] }
const CRES = { type: 'object', properties: { checked: { type: 'integer' }, fixes: { type: 'array', items: { type: 'string' } },
  open: { type: 'array', items: { type: 'string' } } }, required: ['checked', 'fixes'] }

const WRITE = (w) => {
  const multi = w.scoreFiles.length > 1
  const target = multi ? `${RB}/score/${w.key}.tex` : `${RB}/${w.scoreFiles[0]}`
  const cat = multi ? `cat ${w.scoreFiles.map(f => `"${RB}/${f}"`).join(' ')} > "${RB}/score/${w.key}.tex" && ` : ''
  return `${PRIVATE}

This is a blind rebuild test of the LexiClay paper-writing skill. You write part of a research paper from study notes, in the voice of two authors at once: the student (first author, the main voice) and the student's advisor, Mark Claypool. A published paper exists for this study and you must not see it: read ONLY your bundle, ${RB}/bundles/${w.key}.md (about ${w.kb} KB; if a Read result is cut, continue with offset until you have read all of it). It holds your task, the labels, the parts of the skill you need and the study notes. Open no other file on this machine except the files you write and your score reports.

Write the files your task names under ${RB}/ (the folders sections/, tables/ and score/ exist) with the Write tool, as LaTeX for the ACM acmart class: main.tex inputs sections/*.tex; a section inputs its own tables with \\input{tables/<name>}; figures use \\includegraphics with the file names given in the bundle.

Rules
1. Facts: every fact, number and citation comes from the study notes in the bundle. Add none, and leave out none that your sections need. Keep units and precision as in the notes; round only with "about". Cite with \\cite{rN}, where N is the citation number in the notes.
2. Structure and length: the sections and subsections of the plan, each within about 15% of its word count.
3. Voice: follow the module text in the bundle. Where the two authors differ, follow the student. Never copy a run of 7 or more words from the exemplars.
4. LaTeX: \\section{...}\\label{...} with the labels in the bundle. A figure: \\begin{figure}[t] \\centering \\includegraphics[width=\\columnwidth]{figN} \\caption{...} \\Description{...} \\label{fig:...} \\end{figure} (figure* and \\textwidth for a wide multi-panel figure). A table: booktabs (\\toprule, \\midrule, \\bottomrule) with the caption above. Refer to each figure and table you place in the text before it appears. No \\usepackage and no \\documentclass lines.

Then score your text once on the held-out development model (30 to 60 seconds):
${cat}${SCORE(target, `${RB}/score/${w.key}_1.md`)}
Read the report. A short text scores noisily, but if the student or the advisor score is under 0.90, revise the passages the report flags, following its advice (its actions, word-habit rows and register rows), ${multi ? 'rebuild the concatenated file, ' : ''}and score once more into ${w.key}_2.md. At most 2 scoring runs; keep the better version in your files. Use no model other than dev_ho.

Return the files you wrote, the total word count of your prose, and the scores of each run.`
}

const CHECK = (w, res) => {
  const files = (res && res.files && res.files.length ? res.files : w.files).map(f => (f.startsWith('H:') ? f : `${RB}/${f}`))
  return `${PRIVATE}

Check the LaTeX files ${files.join(', ')} against the study notes in ${RB}/: facts.md, results.json, tables.md, figures.md and refs.bib. This is a blind rebuild test: open no other file (nothing under H:/Project Clay/Clay/analysis or H:/Project Clay/Clay/corpus, and no PDF).
1. For every sentence with a fact, a number, a comparison or a citation: is it supported by the notes, with the same value, unit and precision, and the same strength (a hedge stays a hedge; no cause where the notes report a correlation; no claim of significance the notes do not give)? Is each \\cite{rN} the source the notes give for that claim ([N] in the notes is \\cite{rN})?
2. Fix each unsupported or wrong statement with the smallest edit (Edit tool). Do not restyle correct sentences: their wording is tuned to a style model.
3. Fix LaTeX errors you see: unbalanced braces or environments, a \\label used twice, a figure file other than fig1.png to fig8.png, a figure without \\Description.
Return the number of statements checked, the fixes (old -> new, short) and anything you could not settle.`
}

async function write(w) {
  let r = await agent(WRITE(w), { label: `write ${w.key}`, phase: 'Write', model: 'fable', effort: 'high', schema: WRES })
  if (!r) {
    log(`${w.key}: no result from Fable, retrying on Opus`)
    r = await agent(WRITE(w), { label: `write ${w.key} (opus)`, phase: 'Write', model: 'opus', effort: 'high', schema: WRES })
  }
  return r
}

const results = await pipeline(
  W,
  (w) => write(w),
  (res, w) => agent(CHECK(w, res), { label: `check ${w.key}`, phase: 'Check', model: 'sonnet', effort: 'medium', schema: CRES })
    .then((c) => ({ key: w.key, write: res, check: c }), (e) => ({ key: w.key, write: res, check_error: String(e) })),
)
return results
