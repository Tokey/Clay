export const meta = {
  name: 'clay-rebuild-revise-r2',
  description: 'Revision round 2 of the blind rebuild: discussion+limitations jointly and method on Fable, related work on Sonnet; a Sonnet claim checker after each',
  phases: [
    { title: 'Revise', detail: 'clean bundles from the round 1 paper; at most 3 dev_ho runs; check_revision must end OK', model: 'fable' },
    { title: 'Check', detail: 'claims, numbers and citations unchanged against the current sections', model: 'sonnet' },
  ],
}

const RB = 'H:/Project Clay/Papers/rebuild-fdg26-spikes'
const R2 = `${RB}/revise/r2`
const PRIVATE = `Private work, local only: write only under ${R2}. Do not run git. Do not browse the web or search for any paper.`
const SCORE = (inFile, out) => `cd "H:/Project Clay/Clay/evaluator" && ../.venv/Scripts/python.exe -X utf8 -m clayvaluator score "${inFile}" --root .. --model dev_ho --quiet --md "${out}"`
const CHECKREV = (orig, rev, tables) => `cd "H:/Project Clay/Clay/skill/lexiclay" && ../../.venv/Scripts/python.exe -X utf8 scripts/check_revision.py "${orig}" "${rev}"${tables.length ? ' --tables ' + tables.map(t => `"${RB}/${t}"`).join(' ') : ''}`

const W = [
  {
    key: '05-06', model: 'fable', effort: 'high', kb: 106,
    bundle: `${RB}/eval/bundles_r1_clean/05-06-discussion-limitations.md`,
    secs: ['05-discussion', '06-limitations'], tables: [],
    now: 'Discussion: student 98.0%, advisor 91.9% (207 words). Limitations: student 85.4%, advisor 38.3% (192 words). In the paper the two sections share one 500-word chunk, so revise them as one block of about 400 words.',
    history: `Round 1 revised Limitations alone (three versions, all in ${RB}/revise/r1/: 06-limitations_v1.tex scored student 0.720 / advisor 0.718; _v2.tex 0.494 / 0.914; _v3.tex 0.729 / 0.822; their reports are 06-limitations_1.md to _3.md). The advisor rose each time, but the student fell: changes that removed "A limitation of our study is that", cut 'our' and 'also', dropped Oxford commas and moved verbs to the present tense helped the advisor and cost the student. You may read those three versions and reports (they hold only this paper's own text). Do not read any file named 05-discussion* in revise/r1.`,
    goal: 'Raise the advisor on both sections toward 0.96 while the student stays at or above its current value minus 0.02 on each (discussion at least 0.96, limitations at least 0.834). If the two authors cannot both be served in Limitations, prefer a version where neither author is under 0.80 and the block as a whole (the concatenated file) scores higher on the blend.',
  },
  {
    key: '03-method', model: 'fable', effort: 'high', kb: 91,
    bundle: `${RB}/eval/bundles_r1_clean/03-method.md`,
    secs: ['03-method'], tables: ['tables/tab-config.tex', 'tables/tab-demographics.tex', 'tables/tab-lag.tex'],
    now: 'Methodology: student 94.5%, advisor 93.3% (1,351 words). The first chunk (the opener through the Game Overview) is the weakest for both authors.',
    history: `Round 1 produced ${RB}/revise/r1/03-method_v1.tex (student 0.858 / advisor 0.945), _v2.tex (0.946 / 0.933; this is the current section) and _v3.tex (0.946 / 0.931), with reports 03-method_1.md to _3.md. The advisor stayed between 0.93 and 0.95 in all three. You may read them; they hold only this paper's own text.`,
    goal: 'Raise the advisor to at least 0.96 without lowering the student below 0.93.',
  },
  {
    key: '02-related-work', model: 'sonnet', effort: 'high', kb: 90,
    bundle: `${RB}/eval/bundles_r1_clean/02-related-work.md`,
    secs: ['02-related-work'], tables: [],
    now: 'Related work: student 99.9%, advisor 95.4% (691 words).',
    history: `Round 1 raised the advisor from 0.869 to 0.954 by moving prior-work verbs to the present tense, joining short sentences and replacing flagged words. Its reports are ${RB}/revise/r1/02-related-work_1.md to _3.md.`,
    goal: 'Raise the advisor to at least 0.96 with the student at 0.98 or above. Small, targeted edits only: the section is close to the target.',
  },
]

const WRES = { type: 'object', properties: {
  files: { type: 'array', items: { type: 'string' } }, words: { type: 'integer' },
  runs: { type: 'array', items: { type: 'object', properties: { run: { type: 'integer' }, scope: { type: 'string' }, tokey: { type: 'number' }, claypool: { type: 'number' }, blend: { type: 'number' } }, required: ['run', 'tokey', 'claypool'] } },
  kept_run: { type: 'integer' }, check_revision: { type: 'array', items: { type: 'string' } }, notes: { type: 'string' } },
  required: ['files', 'words', 'runs', 'kept_run', 'check_revision'] }
const CRES = { type: 'object', properties: { checked: { type: 'integer' }, fixes: { type: 'array', items: { type: 'string' } },
  open: { type: 'array', items: { type: 'string' } } }, required: ['checked', 'fixes'] }

const REVISE = (w) => {
  const multi = w.secs.length > 1
  const revs = w.secs.map(s => `${R2}/${s}.tex`)
  const target = multi ? `${R2}/${w.key}.tex` : revs[0]
  const cat = multi ? `cat ${revs.map(f => `"${f}"`).join(' ')} > "${target}" && ` : ''
  return `${PRIVATE}

This is revision round 2 of a blind rebuild test of the LexiClay paper-writing skill. A research paper was written from study notes in the voice of two authors at once: the student (first author, the main voice) and the student's advisor, Mark Claypool. You revise ${multi ? 'two adjacent sections together' : 'one section'}: ${w.secs.join(' and ')}, so that the text reads more like the two authors, measured by the ClayValuator development model. A published paper exists for this study and you must not see it.

Read: your bundle ${w.bundle} (about ${w.kb} KB; if a Read result is cut, continue with offset until you have read all of it) and the current section file${multi ? 's' : ''} ${w.secs.map(s => `${RB}/sections/${s}.tex`).join(' and ')}. The bundle holds the section${multi ? 's' : ''} as ${multi ? 'they stand' : 'it stands'}, what the evaluator reports (scores, flagged sentences with the words counted against each author, word habits, register), the revision rules of modules 11 and 06, the student-versus-advisor table and exemplar paragraphs by both authors. ${w.history} Open no other file on this machine except these and the files you write and your score reports.

Now: ${w.now}
Goal: ${w.goal}

Steps
1. Copy ${multi ? 'each section' : 'the section'} to ${revs.join(' and ')} (Write tool) and revise only the copies. Never edit anything under ${RB}/sections.
2. Revise by the rules in the bundle: work on the sentences the report flags, with the advice it gives. Where the two authors differ, a change that helps the advisor must not cost the student more than it gains. Never copy a run of 7 or more words from an exemplar.
3. Keep every claim. The set of numbers, \\cite keys and \\ref labels stays the same; no claim gets stronger or weaker; a hedge stays a hedge; labels, \\input lines, figure and table environments and section titles stay. A number may leave a sentence only if a table or figure holds it.
4. Score (30 to 60 seconds):
   ${cat}${SCORE(target, `${R2}/${w.key}_1.md`)}
   Read the section rows of the report${multi ? ' (one row per section) and the whole-file score' : ''}. If the goal is not met, revise again and score into ${w.key}_2.md, and if needed a third time into ${w.key}_3.md${multi ? ' (rebuild the concatenated file each time)' : ''}. At most 3 scoring runs. Before each new version, save the previous one with the suffix _v<run> (for example ${w.secs[0]}_v1.tex) so you can go back. At the end, the file${multi ? 's' : ''} ${revs.join(' and ')} must hold the best version (judge by the lower of the two authors on the weaker section, then the blend). Use no model other than dev_ho.
5. Run the revision check on each kept file; each must end with OK, and if one does not, fix the revision (not the check) and run it again:
${w.secs.map((s, i) => `   ${CHECKREV(`${RB}/sections/${s}.tex`, revs[i], w.tables)}`).join('\n')}

Return the kept file paths, the prose word count, every scoring run (student = tokey, advisor = claypool, blend; set scope to the section name or "whole file"), which run you kept, the last line of each revision check, and short notes on what you changed and what the report still flags.`
}

const CHECK = (w) => `${PRIVATE} You may only read files; make no edits outside ${w.secs.map(s => `${R2}/${s}.tex`).join(' and ')}.

Compare the revised section${w.secs.length > 1 ? 's' : ''} ${w.secs.map(s => `${R2}/${s}.tex`).join(' and ')} with the current ${w.secs.map(s => `${RB}/sections/${s}.tex`).join(' and ')}, and check the revised text against the study notes ${RB}/facts.md and ${RB}/results.json. This is a blind rebuild test: open no other file (nothing under H:/Project Clay/Clay/analysis or H:/Project Clay/Clay/corpus, and no PDF).
1. For each sentence of the revision with a fact, a number, a comparison or a citation: does it say the same as the current text, with the same value, unit, precision, citation and strength (a hedge stays a hedge, no cause where the current text reports a correlation, nothing added)? Is it still supported by the notes?
2. Is any claim of the current text missing from the revision without a table or figure holding it?
3. Fix each wrong, added or lost claim in the revised file with the smallest edit (Edit tool). Do not restyle correct sentences: their wording is tuned to a style model.
Return the number of statements checked, the fixes (old -> new, short) and anything you could not settle.`

async function revise(w) {
  let r = await agent(REVISE(w), { label: `revise ${w.key}`, phase: 'Revise', model: w.model, effort: w.effort, schema: WRES })
  if (!r) {
    log(`${w.key}: no result, retrying on Opus`)
    r = await agent(REVISE(w), { label: `revise ${w.key} (opus)`, phase: 'Revise', model: 'opus', effort: 'high', schema: WRES })
  }
  return r
}

return await pipeline(
  W,
  (w) => revise(w),
  (res, w) => agent(CHECK(w), { label: `check ${w.key}`, phase: 'Check', model: 'sonnet', effort: 'medium', schema: CRES })
    .then((c) => ({ key: w.key, revise: res, check: c }), (e) => ({ key: w.key, revise: res, check_error: String(e) })),
)
