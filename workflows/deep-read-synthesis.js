export const meta = {
  name: 'deep-read-synthesis',
  description: 'Tally the 159 deep-read summaries by era, propose skill changes with later papers first, verify them',
  phases: [
    { title: 'Tally', detail: 'one cheap agent per era bundle' },
    { title: 'Synthesize', detail: 'compare tallies with the skill, propose changes' },
    { title: 'Verify', detail: 'try to refute each proposed change' },
  ],
}
const ROOT = 'H:/Project Clay/Clay'
const B = ROOT + '/analysis/anatomy/_synth/bundles/'
const BUNDLES = [
  { f: 'student_01.md', era: 'student first-author papers (highest weight)', model: 'sonnet', effort: 'medium' },
  { f: 'student_02.md', era: 'student first-author papers (highest weight)', model: 'sonnet', effort: 'medium' },
  { f: '2022plus_01.md', era: 'advisor and lab papers, 2022 and later', model: 'sonnet', effort: 'medium' },
  { f: '2022plus_02.md', era: 'advisor and lab papers, 2022 and later', model: 'sonnet', effort: 'medium' },
  { f: '2015-21_01.md', era: 'advisor and lab papers, 2015 to 2021', model: 'haiku', effort: 'medium' },
  { f: '2015-21_02.md', era: 'advisor and lab papers, 2015 to 2021', model: 'haiku', effort: 'medium' },
  { f: 'pre2015_01.md', era: 'advisor papers before 2015 (lowest weight)', model: 'haiku', effort: 'medium' },
  { f: 'pre2015_02.md', era: 'advisor papers before 2015 (lowest weight)', model: 'haiku', effort: 'medium' },
]
const TALLY = {
  type: 'object',
  properties: {
    bundle: { type: 'string' },
    n_docs: { type: 'integer' },
    patterns: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          topic: { type: 'string', description: 'one of: structure, abstract, introduction, related_work, method, results, discussion, limitations, conclusion, figures_tables, sentence, vocabulary, numbers_stats, typography, person_tense, title, other' },
          pattern: { type: 'string', description: 'the habit as one instruction a writer can follow' },
          kind: { type: 'string', description: 'do or avoid' },
          n_docs: { type: 'integer' },
          doc_ids: { type: 'array', items: { type: 'string' } },
          example: { type: 'string', description: 'one short verbatim quote from the bundle that shows it, or empty' },
        },
        required: ['topic', 'pattern', 'kind', 'n_docs', 'doc_ids'],
      },
    },
    exceptions: { type: 'array', items: { type: 'string' }, description: 'habits where the papers in this bundle disagree with each other, with doc ids and years' },
  },
  required: ['bundle', 'n_docs', 'patterns'],
}
phase('Tally')
const tallies = (await parallel(BUNDLES.map(b => () => agent(
  `Read the file ${B}${b.f} with the Read tool (read it whole). It holds short notes from a close reading of research papers: ${b.era}. Each paper has a heading "## <doc_id> (<year>)" followed by RULES (what a writer must do to sound like this paper), MISTAKES (what an imitator gets wrong) and, in some bundles, moves, vocabulary and fingerprint sentences.\n\n` +
  `Task: tally the habits that recur. Merge notes that say the same thing in different words into one pattern, count the papers that show it, and list their doc ids. Keep only patterns seen in at least 2 papers of this bundle, except a pattern from the newest 3 papers that is specific and checkable (keep it with n_docs 1). Write each pattern as one concrete instruction (for example "Open the results subsection with the figure: 'Figure N depicts ...'"), not as a general virtue. Give at most 45 patterns, the most frequent and the most specific first. For "example", copy a short quote exactly as it appears in the bundle; leave it empty if there is none. Under "exceptions", list habits where the papers disagree (say which doc ids and years go each way), since these show a change over time.\n\n` +
  `Do not use any other tool or file. Do not invent counts: count from the file. Return the structured result only.`,
  { label: 'tally:' + b.f, phase: 'Tally', model: b.model, effort: b.effort, schema: TALLY }
).then(r => r && ({ ...r, era: b.era, file: b.f }))))).filter(Boolean)
log(`tallies: ${tallies.length}/${BUNDLES.length}, patterns: ${tallies.reduce((a, t) => a + t.patterns.length, 0)}`)

const CHANGES = {
  type: 'object',
  properties: {
    changes: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          file: { type: 'string', description: 'path under skill/lexiclay, e.g. modules/06-voice.md' },
          where: { type: 'string', description: 'section heading or rule number the change belongs to' },
          type: { type: 'string', description: 'add | revise | conflict | remove' },
          current: { type: 'string', description: 'the exact current text being revised (short), or empty for add' },
          proposed: { type: 'string', description: 'the full new text to put in the skill, written as an instruction' },
          evidence: { type: 'string', description: 'eras, counts and doc ids from the tallies' },
          recency: { type: 'string', description: 'what the later papers do, if the habit changed over time' },
          priority: { type: 'string', description: 'high | medium | low' },
        },
        required: ['id', 'file', 'where', 'type', 'proposed', 'evidence', 'priority'],
      },
    },
    already_covered: { type: 'integer' },
    notes: { type: 'string' },
  },
  required: ['changes'],
}
phase('Synthesize')
const synth = await agent(
  `You maintain a paper-writing skill in ${ROOT}/skill/lexiclay (SKILL.md and modules/01..12-*.md, about 10,900 lines). The skill teaches a writer to sound like a PhD student (weight 0.6) and the student's advisor (weight 0.4). A close reading of all 159 of their papers has just been tallied by era. The tallies are below as JSON.\n\n` +
  `Task: find what the skill is missing or states wrongly, and propose changes. Rules of evidence:\n` +
  `1. Where a habit changed over time, the later papers win: student first-author papers first, then advisor and lab papers from 2022 on, then 2015 to 2021. Papers before 2015 only confirm a habit; they never justify a rule by themselves.\n` +
  `2. Propose a change only if at least 4 papers in the two newest groups support it, or if the two newest groups disagree with what the skill says now.\n` +
  `3. Before you propose anything, check the skill with Grep (search for 2 or 3 key words of the habit across ${ROOT}/skill/lexiclay/modules and SKILL.md) and Read only the matching passage. If the skill already states the habit, count it under already_covered and do not propose it. Do not read whole modules.\n` +
  `4. Where the student and the advisor differ, say so in the proposed text and give both forms; the default follows the student.\n` +
  `5. The proposed text must be a concrete instruction with one example. Use plain words. Do not mention any unpublished paper or study.\n` +
  `Give at most 40 changes, the highest priority first. Module guide: 01 study design, 03 analysis and statistics, 04 figures and tables, 05 structure, 06 voice, 07 phrasebank, 08 related work, 09 LaTeX and venues, 10 tells to avoid, 11 revise.\n\n` +
  `TALLIES:\n${JSON.stringify(tallies)}`,
  { label: 'synthesize', phase: 'Synthesize', model: 'sonnet', effort: 'high', schema: CHANGES })
if (!synth || !synth.changes.length) return { tallies, synth, verdicts: null }
log(`proposed changes: ${synth.changes.length}, already covered: ${synth.already_covered}`)

const VERDICTS = {
  type: 'object',
  properties: {
    verdicts: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          id: { type: 'string' },
          verdict: { type: 'string', description: 'keep | fix | drop' },
          reason: { type: 'string' },
          corpus_count: { type: 'string', description: 'what the count over the paper texts showed, if a count was run' },
          fixed_text: { type: 'string', description: 'for fix: the corrected proposed text' },
        },
        required: ['id', 'verdict', 'reason'],
      },
    },
  },
  required: ['verdicts'],
}
phase('Verify')
const half = Math.ceil(synth.changes.length / 2)
const parts = [synth.changes.slice(0, half), synth.changes.slice(half)].filter(p => p.length)
const verdicts = (await parallel(parts.map((p, i) => () => agent(
  `Below are proposed changes to a paper-writing skill in ${ROOT}/skill/lexiclay. Each claims that a set of research papers shows a writing habit. Try to refute each one. Default to "drop" if you cannot confirm it.\n\n` +
  `Checks for each change:\n` +
  `(a) Is it already in the skill, or does it contradict a rule there that has stronger evidence? Use Grep on ${ROOT}/skill/lexiclay/modules and Read only the matching passage.\n` +
  `(b) Does the evidence hold? The close-reading notes are in ${ROOT}/analysis/anatomy/voice/<doc_id>.md (one file per paper). Open 2 or 3 of the cited doc ids, the newest first, and check that the notes show the habit. Where a habit is a countable phrase, count it over the notes with Grep (output_mode "count") instead of reading.\n` +
  `(c) Recency: if the newest papers (doc ids that start with T-, and years 2022 or later) do the opposite, the change must follow the newest papers; verdict "fix" with the corrected text, or "drop".\n` +
  `(d) The text must be a concrete instruction and must not mention any unpublished paper.\n` +
  `Return one verdict per change id. Keep reasons to one or two sentences.\n\nCHANGES:\n${JSON.stringify(p)}`,
  { label: 'verify:' + (i + 1), phase: 'Verify', model: 'sonnet', effort: 'medium', schema: VERDICTS }
)))).filter(Boolean).flatMap(v => v.verdicts)
return { tallies, synth, verdicts }
