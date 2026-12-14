export const meta = {
  name: 'clay-docs-in-voice',
  description: 'Write the README and the AI-collaboration page in the authors voice, then check each against the facts',
  phases: [
    { title: 'Write', detail: 'one Fable writer per document' },
    { title: 'Check', detail: 'one Sonnet checker per document: facts, private strings, rule hits' },
  ],
}
const ROOT = 'H:/Project Clay/Clay'
const FACTS = '<path to the facts sheet>/docs_facts_public.md'
const PY = `cd "${ROOT}/evaluator" && ../.venv/Scripts/python.exe -X utf8 -m clayvaluator score "<FILE>" --root .. --model dev --md "<FILE>.eval.md" --quiet`
const VOICE = `VOICE. The document must read as the two authors write their papers (a games and QoE PhD student and their advisor), since the developer asked for "the same words". Before writing:\n` +
  `1. Read ${ROOT}/skill/lexiclay/SKILL.md (the hard rules and defaults).\n` +
  `2. Read the first two passages of ${ROOT}/skill/lexiclay/exemplars/both_methodology.md and of both_results.md, for sentence shape and rhythm. Never copy a sentence from them.\n` +
  `3. In ${ROOT}/skill/lexiclay/modules/06-voice.md read the contents list, then only the sections on sentence length, tense, hedging, punctuation and lexicon (about 300 lines in total; do not read the whole module). In modules/10-avoid-tells.md read only the summary of banned words and sentence shapes near the top.\n` +
  `What that means here: prose in full paragraphs of 3 to 6 medium-length sentences, as in a paper (an overview that states the problem, the approach and the result; a method part; a results part with the figures or tables introduced by "Table 1 shows ..." or "Figure 1 depicts ..."; limitations; future work). Present tense for what a table shows. "We" is used sparingly; the system, the evaluator or the table is the usual subject. Academic register (participants, performance, evaluation, approximately, significantly), no chatty tone, no rhetorical questions, no em dashes, no bold-label-colon openers in the prose, no "not just X but Y", no emoji. Numbers with units; "f/s" style care for units; percentages as in the facts. Lists and tables are welcome for facts (file lists, metrics, runs), and commands go in code blocks, but each section opens with at least one real paragraph, since lists carry no voice.\n` +
  `SCORING. When a full draft exists, score it at most 2 times with the dev model: ${PY} (replace <FILE> with the absolute path of your document; about 20 seconds). Read the .eval.md report: fix rule errors and register findings, and revise the lowest passage once. The topic (software, not a game study) keeps the score below a paper's, so the score is a guide and not a bar; report it honestly. Delete the .eval.md file at the end.\n` +
  `FACTS. Every number and claim must come from ${FACTS} (read it whole first) or, for the README, from the current README where the facts file does not contradict it. Do not round differently and do not invent. Never write the topic or title of the private test paper, any path outside the repository, or an email address. Where the facts file says "[The lead agent adds the counts here.]" or "[added by the lead agent]", write the literal marker [SYNTH] in that place.`
const OUT = {
  type: 'object',
  properties: {
    file: { type: 'string' }, words: { type: 'integer' },
    dev_scores: { type: 'string', description: 'student / advisor / blend of each scoring run, in order' },
    open_points: { type: 'array', items: { type: 'string' } },
  },
  required: ['file', 'words', 'dev_scores'],
}
const DOCS = [
  {
    key: 'readme', file: `${ROOT}/README.md`,
    task: `Rewrite ${ROOT}/README.md, the front page of the public GitHub repository "Clay". Read the current file first: keep what is still true (the contents table, the corpus and research parts, the module tests, "Not in this repository"), update everything the facts file changes, and add the new parts: ClayMark as the third module, the format-parity fix, the attribution and word-habit commands, the deep read of all 159 works, the dev-against-sealed gap, the end-to-end test with its score table (state plainly that the blend bar was missed by 0.010 at the one sealed read and that both author bars were met), and a link to docs/AI_Collaboration/README.md ("How AI was used to build Clay") and to docs/index.html (an illustrated overview). ` +
      `Structure: title and a 2-paragraph overview; status table (parts with percent done: Corpus 100, Research 85, Deep read 100, Evaluator 90, Skill 92, PDF marker 90, Module tests 100, End-to-end test paper 90, Docs 90; overall about 93%); one mermaid flowchart of the pipeline (corpus -> deep read and features -> skill and evaluator -> draft -> revise loop on dev -> sealed read; and PDF -> ClayMark -> marked PDF); Contents table; then sections in paper order: Corpus, Research, Deep read, ClayValuator (method, validation table, format parity, dev versus sealed), LexiClay, ClayMark, End-to-end test, Module tests (keep the current numbers), Cost control, Using Clay (commands), Not in this repository, Limitations, Next steps. Length: 2,200 to 3,000 words of prose plus tables. Write the file with the Write tool.`,
  },
  {
    key: 'ai', file: `${ROOT}/docs/AI_Collaboration/README.md`,
    task: `Write ${ROOT}/docs/AI_Collaboration/README.md, titled "How AI was used to build Clay". It is modelled on a page of another project by the same developer, which has this outline: an opening paragraph (one developer directs, agents do nearly everything else); a small two-column fact table (developer, agents and models, prompt archive, runs, usage-limit stops); "The team" with a mermaid flowchart (developer -> lead agent -> workflow scripts -> subagents by model tier; the lead agent reads and writes the repository, the project log and the handoff file; the evaluator's dev model feeds the loop and the sealed model stands apart); how the work is handed over (here: workflow scripts with a named model and effort per agent, the journal of each run, the project log, the handoff file across context resets, input bundles of about 45 KB); "Step by step" as numbered steps with dates, each quoting the developer's real prompt that started it (from section 7 of the facts file, verbatim with typos) and saying what the agents did and what it cost; "Who did what" as a table by model (Opus 5.5, Fable 5.2, Sonnet, Haiku: when, what work, tokens); "Cost" with the workflow-run table and the cost rules; "What worked, and what did not" (use the facts, in prose plus short lists); and "Files" (PROMPTS.md in the same folder, ../PROJECT_LOG.md, ../../workflows/, ../../skill/lexiclay/scripts/check_revision.py, ../../tests/README.md). ` +
      `The steps to tell, in order: 1 the brief (12-03), 2 research before building and the first deep analysis, 3 the evaluator and the LLM negatives, 4 the skill modules and the cost rule of 12-04, 5 module tests (12-05 and 12-13), 6 the first end-to-end paper and the missed advisor bar (12-13), 7 fixing the evaluator: the format-parity finding (12-13 to 12-14), 8 two fan-outs die at the usage limit, 9 the tiered deep read, 10 revision rounds 1 to 3 and the one sealed read, 11 ClayMark and its acceptance test, 12 these documents (written by an agent with the skill, checked by a second agent). Length: 1,800 to 2,600 words of prose plus tables. Write the file with the Write tool.`,
  },
]
const CHECK = {
  type: 'object',
  properties: {
    file: { type: 'string' },
    problems_fixed: { type: 'array', items: { type: 'string' } },
    problems_left: { type: 'array', items: { type: 'string' } },
    private_hits: { type: 'array', items: { type: 'string' } },
    ok: { type: 'boolean' },
  },
  required: ['file', 'problems_fixed', 'problems_left', 'private_hits', 'ok'],
}
const results = await pipeline(DOCS,
  d => agent(`${d.task}\n\n${VOICE}\n\nReturn the structured result only.`,
    { label: 'write:' + d.key, phase: 'Write', model: 'fable', effort: 'high', schema: OUT }),
  (w, d) => agent(
    `Check the document ${d.file} against the facts file ${FACTS}. You did not write it; try to find errors. Read both files whole.\n` +
    `1. Numbers and claims: every number, date, model name, count and claim in the document must match the facts file${d.key === 'readme' ? ' (numbers about the corpus, research reports and module tests may instead come from the previous README: run `git -C "' + ROOT + '" show HEAD:README.md` to see it)' : ''}. List each mismatch and fix it in the file with the Edit tool. Quoted developer prompts must be verbatim from the facts file.\n` +
    `2. Private strings: use Grep (case-insensitive) on the document for the private terms listed in the handoff file, for drive paths and for "@". Any hit that is not a GitHub handle in a URL must be removed; report it under private_hits.\n` +
    `3. Style bans: use Grep for the em dash character, for "—", for "delve|leverage|utilize|crucial|pivotal|seamless|robust|comprehensive|moreover|furthermore", and for lines that start with a bold label and a colon inside prose paragraphs. Fix each hit with a plain wording that keeps the meaning (tables and the quoted developer prompts are exempt).\n` +
    `4. Markdown: tables have a header row and equal column counts; mermaid blocks open with \`\`\`mermaid and close; relative links point to paths that exist under ${ROOT} (docs/index.html may not exist yet: allowed).\n` +
    `Keep [SYNTH] markers as they are. Do not rewrite for taste. Return the structured result only.`,
    { label: 'check:' + d.key, phase: 'Check', model: 'sonnet', effort: 'medium', schema: CHECK }
  ).then(c => ({ doc: d.key, write: w, check: c }), e => ({ doc: d.key, write: w, check: null, error: String(e) })))
return results
