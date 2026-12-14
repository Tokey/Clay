export const meta = {
  name: 'clay-rebuild-revise-r1',
  description: 'Revision round 1 of the blind rebuild: 5 Fable section writers on dev_ho, then a Sonnet claim checker per section',
  phases: [
    { title: 'Revise', detail: 'one writer per weak section; at most 3 dev_ho runs; check_revision must end OK', model: 'fable' },
    { title: 'Check', detail: 'claims, numbers and citations unchanged against the original section', model: 'sonnet' },
  ],
}

const RB = 'H:/Project Clay/Papers/rebuild-fdg26-spikes'
const PRIVATE = 'Private work, local only: write only under H:/Project Clay/Papers/rebuild-fdg26-spikes/revise/r1. Do not run git. Do not browse the web or search for any paper.'
const SCORE = (inFile, out) => `cd "H:/Project Clay/Clay/evaluator" && ../.venv/Scripts/python.exe -X utf8 -m clayvaluator score "${inFile}" --root .. --model dev_ho --quiet --md "${out}"`
const CHECKREV = (orig, rev, tables) => `cd "H:/Project Clay/Clay/skill/lexiclay" && ../../.venv/Scripts/python.exe -X utf8 scripts/check_revision.py "${orig}" "${rev}"${tables.length ? ' --tables ' + tables.map(t => `"${RB}/${t}"`).join(' ') : ''}`

const S = [
  { sec: '06-limitations', kb: 89, now: 'student 85.4%, advisor 38.3% (192 words; the weakest section)', tables: [] },
  { sec: '02-related-work', kb: 90, now: 'student 99.8%, advisor 86.9% (648 words)', tables: [] },
  { sec: '03-method', kb: 90, now: 'student 87.7%, advisor 93.1% (1,273 words; the passage from the opener through the Game Overview is the weak one for the student)', tables: ['tables/tab-config.tex', 'tables/tab-demographics.tex', 'tables/tab-lag.tex'] },
  { sec: '05-discussion', kb: 83, now: 'student 98.0%, advisor 91.9% (207 words)', tables: [] },
  { sec: '04-results', kb: 90, now: 'student 98.6%, advisor 93.9% (391 words)', tables: ['tables/tab-r2-performance.tex', 'tables/tab-r2-qoe.tex'] },
]

const WRES = { type: 'object', properties: {
  file: { type: 'string' }, words: { type: 'integer' },
  runs: { type: 'array', items: { type: 'object', properties: { run: { type: 'integer' }, tokey: { type: 'number' }, claypool: { type: 'number' }, blend: { type: 'number' } }, required: ['run', 'tokey', 'claypool'] } },
  kept_run: { type: 'integer' }, check_revision: { type: 'string' }, notes: { type: 'string' } },
  required: ['file', 'words', 'runs', 'kept_run', 'check_revision'] }
const CRES = { type: 'object', properties: { checked: { type: 'integer' }, fixes: { type: 'array', items: { type: 'string' } },
  open: { type: 'array', items: { type: 'string' } } }, required: ['checked', 'fixes'] }

const REVISE = (s) => {
  const orig = `${RB}/sections/${s.sec}.tex`
  const rev = `${RB}/revise/r1/${s.sec}.tex`
  return `${PRIVATE}

This is revision round 1 of a blind rebuild test of the LexiClay paper-writing skill. A research paper was written from study notes in the voice of two authors at once: the student (first author, the main voice) and the student's advisor, Mark Claypool. You revise ONE section, ${s.sec}, so that it reads more like the two authors, measured by the ClayValuator development model. A published paper exists for this study and you must not see it.

Read ONLY these files: your bundle ${RB}/eval/bundles/${s.sec}.md (about ${s.kb} KB; if a Read result is cut, continue with offset until you have read all of it) and the section itself, ${orig}. The bundle holds the section as it stands, what the evaluator reports for it (scores, flagged sentences with the words counted against each author, word habits, register), the revision rules of modules 11 and 06, the student-versus-advisor table and exemplar paragraphs of the same section type by both authors. Open no other file on this machine except the files you write and your score reports.

Now: ${s.now}. Target on dev: the advisor at least 0.96 and the student at least 0.96 for the section, without lowering either author.

Steps
1. Copy the section to ${rev} (Write tool) and revise only that copy. Never edit ${orig}.
2. Revise by the rules in the bundle: work on the sentences the report flags, with the advice it gives (word habits, register, the student-versus-advisor table, the exemplars' sentence shapes). Where the two authors differ, a change that helps the advisor must not cost the student more than it gains. Never copy a run of 7 or more words from an exemplar.
3. Keep every claim. The set of numbers, \\cite keys and \\ref labels stays the same; no claim gets stronger or weaker; a hedge stays a hedge; labels, \\input lines, figure and table environments and section titles stay. A number may leave a sentence only if a table or figure holds it.
4. Score the copy (30 to 60 seconds):
   ${SCORE(rev, `${RB}/revise/r1/${s.sec}_1.md`)}
   Read the report. If a target is not met, revise again and score into ${s.sec}_2.md, and if needed a third time into ${s.sec}_3.md. At most 3 scoring runs. Before each new version, save the previous one as ${RB}/revise/r1/${s.sec}_v<run>.tex so you can go back. At the end, ${rev} must hold the version with the best scores (judge by the lower of the two authors, then the blend). Use no model other than dev_ho.
5. Run the revision check on the kept version; it must end with OK, and if it does not, fix the revision (not the check) and run it again:
   ${CHECKREV(orig, rev, s.tables)}

Return the kept file path, its prose word count, every scoring run (student = tokey, advisor = claypool, blend), which run you kept, the last line of the revision check, and short notes on what you changed and what the report still flags.`
}

const CHECK = (s, res) => `${PRIVATE} You may only read files; make no edits outside ${RB}/revise/r1/${s.sec}.tex.

Compare the revised section ${RB}/revise/r1/${s.sec}.tex with the original ${RB}/sections/${s.sec}.tex, and check the revised text against the study notes ${RB}/facts.md and ${RB}/results.json. This is a blind rebuild test: open no other file (nothing under H:/Project Clay/Clay/analysis or H:/Project Clay/Clay/corpus, and no PDF).
1. For each sentence of the revision with a fact, a number, a comparison or a citation: does it say the same as the original, with the same value, unit, precision, citation and strength (a hedge stays a hedge, no cause where the original reports a correlation, nothing added)? Is it still supported by the notes?
2. Is any claim of the original missing from the revision without a table or figure holding it?
3. Fix each wrong, added or lost claim in the revised file with the smallest edit (Edit tool). Do not restyle correct sentences: their wording is tuned to a style model.
Return the number of statements checked, the fixes (old -> new, short) and anything you could not settle.`

async function revise(s) {
  let r = await agent(REVISE(s), { label: `revise ${s.sec}`, phase: 'Revise', model: 'fable', effort: 'high', schema: WRES })
  if (!r) {
    log(`${s.sec}: no result from Fable, retrying on Opus`)
    r = await agent(REVISE(s), { label: `revise ${s.sec} (opus)`, phase: 'Revise', model: 'opus', effort: 'high', schema: WRES })
  }
  return r
}

return await pipeline(
  S,
  (s) => revise(s),
  (res, s) => agent(CHECK(s, res), { label: `check ${s.sec}`, phase: 'Check', model: 'sonnet', effort: 'medium', schema: CRES })
    .then((c) => ({ sec: s.sec, revise: res, check: c }), (e) => ({ sec: s.sec, revise: res, check_error: String(e) })),
)
