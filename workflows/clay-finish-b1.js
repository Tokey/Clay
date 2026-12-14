export const meta = {
  name: 'clay-finish-b1',
  description: 'Write the contrastive-pair explanations into the skill and the R4 summary',
  phases: [
    { title: 'Pairs', detail: 'explanations for 24 generic-vs-author pairs (Sonnet medium)' },
    { title: 'R4', detail: 'summary paragraph (Sonnet low)' },
  ],
}
const S = '<scratchpad>/fin'
const R = 'H:/Project Clay/Clay'
const PUBLIC = 'Rules: this repository is public. Never mention the private test paper or its topic, any file under H:/Project Clay/Papers, any <data-drive> path, or the owner\'s personal name or email; call the two authors "the student" and "the advisor" (Mark Claypool may be named). Do not run git. Do not browse the web.'
const SUMMARY = { type: 'object', properties: { summary: { type: 'string' } }, required: ['summary'] }

const pairs = agent(`${PUBLIC}

Write the file ${R}/skill/lexiclay/exemplars/contrastive_pairs.md from the data in ${S}/pairs_lint.json (24 pairs). Each pair holds a generic paragraph that an LLM wrote from fact notes alone, without the skill (field generic; the model in generic_model), and the paragraph the authors published with the same facts (field author; with doc, year, section and voice). The fields author_rules and generic_rules list the skill's rule hits on each side, and habit_diffs lists word-habit counts that differ between the two.

Format:
- First line: "# Contrastive pairs: a generic draft and the authors' paragraph". Second block: the single line "<!-- HEADER -->" (the introduction is written separately).
- Then one entry per pair, grouped by section in this order: abstract, introduction, related work, methodology, results, discussion, limitations, conclusion. Each entry:
### CPnn · <Section> · <student or advisor> (<doc>, <year>)
**Generic draft** (<Haiku or Sonnet>, written from the same facts without the skill):
> <generic text>
**The authors' paragraph:**
> <author text>
**What changed:** then 3 to 5 bullets. Each bullet names one concrete difference a writer can act on (a sentence opening, a connective, how a number or a comparison is phrased, how a figure is read, a hedge, a citation move, the order of the moves, the register) and ties it to the skill: a module section (for example 06 §4, 03 §5.2, 05 §6, 08 §5), a rule id from the rule hits, or a habit from habit_diffs with both counts. Quote the words that differ, briefly.

Rules:
- Copy both paragraphs exactly as given; they are the data.
- Where the authors' paragraph breaks a rule of the skill (see author_rules; for example a p-value without its leading zero such as "p = .0068", or a sentence over 48 words), say so in one bullet and tell the writer not to copy that form (module 06 §1: where the authors' style changed, the later papers win).
- State differences; do not praise. No bold inside bullets.
- Cite only module sections that exist: open ${R}/skill/lexiclay/modules/06-voice.md, 03-analysis-stats.md, 05-structure.md, 08-related-work.md and 10-avoid-tells.md to check the numbers you cite.
Return a summary: pairs written, bullets in total, and any pair you judge a weak example, with the reason.`,
  { label: 'contrastive pairs', phase: 'Pairs', model: 'sonnet', effort: 'medium', schema: SUMMARY })

const r4 = agent(`${PUBLIC}

In ${R}/research/R4_figures_claypool_chiplay.md the Summary section holds only a placeholder ("(see end of file; filled in last)"). Replace that placeholder with a summary of 150 to 250 words of the report's findings and of its "DECISIONS for Project Clay" section at the end of the file. Plain prose, no bullets. Change nothing else in the file (edit in place).`,
  { label: 'R4 summary', phase: 'R4', model: 'sonnet', effort: 'low', schema: SUMMARY })

const [p, s] = await Promise.all([pairs, r4])
return { pairs: p, r4: s }
