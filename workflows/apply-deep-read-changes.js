export const meta = {
  name: 'apply-deep-read-changes',
  description: 'Apply the 10 verified deep-read changes to the skill modules, then review the diff',
  phases: [
    { title: 'Edit', detail: 'one editor applies the verified changes' },
    { title: 'Review', detail: 'one reviewer reads the diff for contradictions and errors' },
  ],
}
const ROOT = 'H:/Project Clay/Clay'
const SK = ROOT + '/skill/lexiclay'
const SYN = ROOT + '/analysis/anatomy/_synth/synthesis.json'
const EDITS = {
  type: 'object',
  properties: {
    applied: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, file: { type: 'string' }, where: { type: 'string' }, summary: { type: 'string' }, also_changed: { type: 'string', description: 'other passages changed so the skill does not contradict itself' } }, required: ['id', 'file', 'summary'] } },
    not_applied: { type: 'array', items: { type: 'string' } },
    rules_yaml_notes: { type: 'array', items: { type: 'string' }, description: 'rule ids in rules/rules.yaml or checks in scripts/check_paper.py that now disagree with the changed text; do not edit them, report them' },
  },
  required: ['applied', 'not_applied', 'rules_yaml_notes'],
}
phase('Edit')
const edits = await agent(
  `You edit a paper-writing skill in ${SK} (SKILL.md, modules/*.md). A close reading of all 159 papers of the two authors produced 15 proposed changes; an independent check kept 5, corrected 5 and dropped 5. Apply the 10 that survived.\n\n` +
  `1. Run this to print them (do not Read the JSON file whole, it is large):\n` +
  `"${ROOT}/.venv/Scripts/python.exe" -X utf8 -c "import json;d=json.load(open(r'${SYN}',encoding='utf-8'));V={v['id']:v for v in d['verdicts']};[print('\\n=====',c['id'],V[c['id']]['verdict'],'|',c['file'],'|',c['where'],'\\nCURRENT:',c.get('current',''),'\\nTEXT:',V[c['id']].get('fixed_text') or c['proposed'],'\\nEVIDENCE:',c['evidence'],'\\nRECENCY:',c.get('recency',''),'\\nCHECK:',V[c['id']]['reason']) for c in d['synth']['changes'] if V[c['id']]['verdict']!='drop']"\n` +
  `2. For each change: find the passage with Grep (the "where" field names the section and sometimes line numbers, which may have moved), Read only that passage, and change it with the Edit tool. For verdict "fix", TEXT is already the corrected version; also obey what CHECK says (for example: replace an example that comes from a 2027 paper with a neutral constructed example; soften "do not" to a default). Write in the module's own format (numbered rule, table row or bullet, as its neighbours are). Keep each instruction concrete, with one example. Where the student and the advisor differ, give both forms and say the default follows the student.\n` +
  `3. Remove contradictions: Grep the other modules and SKILL.md for statements that now disagree with the change (for example every place that gives "Our future work is to" or spelled-out "milliseconds" as the advisor's current form, or that tells the writer to put Cohen's d and a Bonferroni note on every test) and bring them in line; where an older form is kept, label it as the lab's 2022-2023 form. Module 07 (phrasebank) holds verbatim quotes: never change a quote, only its label or the note beside it.\n` +
  `4. Do not touch rules/rules.yaml or the scripts. Grep rules/rules.yaml and scripts/check_paper.py for rules that now disagree with the changed text and report them under rules_yaml_notes.\n` +
  `5. Use plain words, no em dashes. Never mention an unpublished paper, and do not add doc ids of papers dated 2027.\n` +
  `Return the structured result only.`,
  { label: 'apply-changes', phase: 'Edit', model: 'sonnet', effort: 'high', schema: EDITS })
if (!edits) return { edits: null }
const REVIEW = {
  type: 'object',
  properties: {
    problems: { type: 'array', items: { type: 'object', properties: { file: { type: 'string' }, problem: { type: 'string' }, fixed: { type: 'boolean' } }, required: ['file', 'problem', 'fixed'] } },
    ok: { type: 'boolean' },
  },
  required: ['problems', 'ok'],
}
phase('Review')
const review = await agent(
  `Review an edit to the paper-writing skill in ${SK}. Another agent applied these changes: ${JSON.stringify(edits.applied)}\n\n` +
  `Run \`git -C "${ROOT}" diff -U2 -- skill/lexiclay/modules/01-study-design.md skill/lexiclay/modules/03-analysis-stats.md skill/lexiclay/modules/05-structure.md skill/lexiclay/modules/06-voice.md skill/lexiclay/modules/07-phrasebank.md skill/lexiclay/modules/08-related-work.md\` and read the diff. The diff also contains older uncommitted edits; judge only hunks that belong to the changes listed above.\n` +
  `Look for: (a) a changed passage that now contradicts another passage in the same module or in SKILL.md (Grep for 2 or 3 key words to check); (b) a verbatim quote in modules/07-phrasebank.md that was altered (quotes must stay as they were); (c) broken Markdown (a table row with the wrong number of cells, a numbered list that skips); (d) an instruction without an example, or with an em dash; (e) any mention of an unpublished paper or a 2027 doc id. Fix each problem with the Edit tool and report it. Do not rewrite for taste. Return the structured result only.`,
  { label: 'review-diff', phase: 'Review', model: 'sonnet', effort: 'medium', schema: REVIEW })
return { edits, review }
