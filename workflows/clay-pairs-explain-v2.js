export const meta = {
  name: 'clay-pairs-explain-v2',
  description: 'Rewrite the contrastive pairs file with correct sections and voices',
  phases: [{ title: 'Pairs', detail: 'Sonnet medium' }],
}
const S = '<scratchpad>/fin'
const R = 'H:/Project Clay/Clay'
const SUMMARY = { type: 'object', properties: { summary: { type: 'string' } }, required: ['summary'] }
return await agent(`Rules: this repository is public. Never mention the private test paper or its topic, any file under H:/Project Clay/Papers, any <data-drive> path, or the owner's personal name or email; call the two authors "the student" and "the advisor" (Mark Claypool may be named). Do not run git. Do not browse the web.

Rewrite the file ${R}/skill/lexiclay/exemplars/contrastive_pairs.md completely (replace its content with the Write tool) from the data in ${S}/pairs_lint.json (24 pairs). An earlier version of the file had wrong section and voice labels; this data set is corrected. Each pair holds a generic paragraph that an LLM wrote from fact notes alone, without the skill (field generic; the model in generic_model), and the paragraph the authors published with the same facts (field author; with doc, year, section and voice). voice is "student" (the student's first-author papers), "advisor" (the advisor's first-author papers) or "advisor's lab" (the advisor's lab papers, which count toward the advisor's profile). The fields author_rules and generic_rules list the skill's rule hits on each side, and habit_diffs lists word-habit counts that differ.

Format:
- First line: "# Contrastive pairs: a generic draft and the authors' paragraph". Second block: the single line "<!-- HEADER -->" (the introduction is written separately).
- Then one entry per pair, grouped by section in this order: abstract, introduction, related work, methodology, results, discussion, limitations, conclusion. Each entry:
### CPnn · <Section> · <voice> (<doc>, <year>)
**Generic draft** (<Haiku or Sonnet>, written from the same facts without the skill):
> <generic text>
**The authors' paragraph:**
> <author text>
**What changed:** then 3 to 5 bullets. Each bullet names one concrete difference a writer can act on (a sentence opening, a connective, how a number or a comparison is phrased, how a figure or a model is read, a hedge, a citation move, the order of the moves, the register) and ties it to the skill: a module section (for example 06 §4, 03 §5.2, 05 §6, 08 §5), a rule id from the rule hits, or a habit from habit_diffs with both counts. Quote the words that differ, briefly. Where the voice is the advisor's, say what is typical of the advisor (module 06 §9 lists where the two authors differ).

Rules:
- Copy both paragraphs exactly as given; they are the data.
- Where the authors' paragraph breaks a rule of the skill (see author_rules; for example a p-value without its leading zero such as "p = .0068", a y-value pair in results prose, or a sentence over 48 words), say so in one bullet and tell the writer not to copy that form (module 06 §1: where the authors' style changed, the later papers win).
- State differences; do not praise. No bold inside bullets. No em dashes.
- Cite only module sections that exist: open ${R}/skill/lexiclay/modules/06-voice.md, 03-analysis-stats.md, 05-structure.md, 08-related-work.md and 10-avoid-tells.md to check every section number you cite.
Return a summary: pairs written, bullets in total, and any pair you judge a weak example, with the reason.`,
  { label: 'contrastive pairs v2', phase: 'Pairs', model: 'sonnet', effort: 'medium', schema: SUMMARY })
