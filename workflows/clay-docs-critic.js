export const meta = {
  name: 'clay-docs-critic',
  description: 'Cross-check numbers and facts across the Clay documents before release (2 Sonnet readers)',
  phases: [{ title: 'Check', detail: 'two readers, one bundle each' }],
}
const FIND = {
  type: 'object',
  properties: {
    findings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          severity: { type: 'string', enum: ['high', 'medium', 'low'] },
          files: { type: 'string' },
          quote_a: { type: 'string' },
          quote_b: { type: 'string' },
          issue: { type: 'string' },
          right_value: { type: 'string' },
          fix: { type: 'string' },
        },
        required: ['severity', 'files', 'quote_a', 'issue', 'fix'],
      },
    },
  },
  required: ['findings'],
}
const COMMON = `You are checking the public documents of a software project for consistency before release.
Read the bundle file at BUNDLE with the Read tool (read all of it, in parts if needed). Do not open any other file.
The bundle holds several documents; each starts with a line "===== FILE: <name> =====".

Find every place where two documents, or two places in one document, state the same fact differently, and every statement that the source-of-truth JSON (when present) contradicts. Facts include: scores, AUCs, EERs, token counts, agent counts, run counts, minutes, line counts, file counts, rule counts, test counts, prompt counts, dates and times, model names, round outcomes, and table or figure references that point to the wrong table or figure.

Not findings:
- Placeholders such as {{RUNS}}, {{TOKENS}}, {{TOKM}}, {{FINM}}, {{CRITIC_TOKENS}} and {{CRITIC_ROW}}; they are filled in later.
- Differences the text explains: dev versus sealed model, before versus after the dev retrain with hard negatives, the held-out models (dev_ho, sealed_ho) versus the regular models, the first versus the second sealed read.
- Rounding (0.855 vs 0.86, 1,887,944 vs 1.89 million) and different but compatible groupings (runs merged into one row).
- Older log entries that describe an earlier, dated state.

FOCUS

Report at most 25 findings, the most important first. For each one, quote the exact short text from each place, name the files, give the right value when the bundle shows it, and propose the exact fix. If you find nothing, return an empty list. Return only the structured result.`
const jobs = [
  { label: 'check:rebuild-evaluator', bundle: args.a, focus: 'Focus on the held-out rebuild (scores per stage, sections, overlap, leaks, rounds, costs of the rebuild), the evaluator validation numbers, the ClayMark numbers and the test descriptions. Compare README.md, tests/rebuild/README.md, the project-log entry, R3 D5, tests/README.md and marker/README.md against the JSON.' },
  { label: 'check:cost-prompts-story', bundle: args.b, focus: 'Focus on workflow runs, agents, tokens, minutes, models and efforts per run, prompt counts and prompt texts, the lead-agent model history, the step-by-step story, the lessons and the limitations. Compare the AI-collaboration page, the web page text and its data arrays (RUNS, TOK, AUC, DEV, SEALED, MARKS), PROMPTS.md, the project-log entry, workflows/README.md and the README sections. Check that sums stated in prose match the rows they sum.' },
]
phase('Check')
const res = await parallel(jobs.map(j => () =>
  agent(COMMON.replace('BUNDLE', j.bundle).replace('FOCUS', j.focus), { label: j.label, phase: 'Check', schema: FIND, model: 'sonnet', effort: 'medium' })
    .then(r => ({ job: j.label, findings: (r && r.findings) || [] }), e => ({ job: j.label, error: String(e) }))))
return res
