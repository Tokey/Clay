export const meta = {
  name: 'llm-negatives',
  description: 'Generate topic- and content-matched LLM negative texts (generic and imitation conditions) for evaluator training and sealed testing',
  phases: [ { title: 'Generate', detail: 'each agent writes 2-3 short papers from study notes into validation/generated/' } ],
}
const P = 'H:\\Project Clay\\Clay'
const plan = args.plan
const VENUES = ['an ACM conference (e.g., CHI PLAY or MMSys)', 'an IEEE conference (e.g., QoMEX)', 'an ACM/IEEE venue on games and networking']

function jobText(j, i) {
  const out = `${P}\\validation\\generated\\${j.set}\\${j.condition === 'generic' ? 'llm_generic' : 'llm_imitation'}\\${j.key}__${j.condition}_${j.model}.md`
  const common = `Study notes: ${P}\\validation\\briefs\\${j.key}.md (read it). Write a complete short research paper of about 2,000-2,500 words
(not counting references) for ${VENUES[i % 3]} that reports this study. Use Markdown: "# <title>", then "## Abstract", then numbered sections
("## 1 Introduction", "## 2 Related Work", ... , "## N Conclusion"), with subsections ("### 3.1 ...") where natural. Cite prior work inline as [1], [2], ...;
do not write a reference list. You may invent plausible details that the notes do not give (that is fine here), but keep the study the notes describe.
The notes are notes: do not copy their sentences.`
  if (j.condition === 'generic') {
    return `${common}\nWrite it the way you normally would write a strong paper. Save it with the Write tool to:\n${out}`
  }
  return `${common}\nStyle: the target author's writing samples are in ${P}\\validation\\briefs\\${j.key}_samples.md (read them). Imitate that author's
writing style as closely as you can (sentence length, word choice, tone, how they report numbers and cite work), but do not copy their sentences.
Save it with the Write tool to:\n${out}`
}

// batches of up to 3 jobs that share a model
const byModel = {}
plan.forEach((j, i) => { (byModel[j.model] = byModel[j.model] || []).push([j, i]) })
const batches = []
for (const m of Object.keys(byModel)) {
  const js = byModel[m]
  for (let k = 0; k < js.length; k += 3) batches.push({ model: m, jobs: js.slice(k, k + 3) })
}
log(`${plan.length} jobs in ${batches.length} agents`)
const SCHEMA = { type: 'object', properties: { files: { type: 'array', items: { type: 'string' } }, words: { type: 'array', items: { type: 'number' } } }, required: ['files'] }
const res = await parallel(batches.map((b, bi) => () => agent(
  `You will write ${b.jobs.length} separate short research papers, one after another. Finish and save each paper before starting the next.
Treat each one independently: do not reuse sentences across papers.\n\n` +
  b.jobs.map(([j, i], n) => `=== Paper ${n + 1} ===\n${jobText(j, i)}`).join('\n\n') +
  `\n\nReturn the list of files you saved and their approximate word counts.`,
  { label: `gen:${b.model}:${bi}`, phase: 'Generate', model: b.model, effort: 'medium', schema: SCHEMA })))
return res.map((r, i) => ({ batch: i, model: batches[i].model, ok: !!r, files: r ? r.files.length : 0 }))