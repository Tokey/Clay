export const meta = {
  name: 'clay-pairs-redo',
  description: 'Fact notes and generic drafts for the 11 replaced contrastive pairs',
  phases: [{ title: 'Notes', detail: 'Haiku' }, { title: 'Drafts', detail: 'Haiku and Sonnet, no style guidance' }],
}
const S = '<scratchpad>/fin'
const NOTES = { type: 'object', properties: { items: { type: 'array', items: { type: 'object',
  properties: { id: { type: 'string' }, section: { type: 'string' }, words: { type: 'integer' }, notes: { type: 'array', items: { type: 'string' } } },
  required: ['id', 'section', 'words', 'notes'] } } }, required: ['items'] }
const DRAFTS = { type: 'object', properties: { items: { type: 'array', items: { type: 'object',
  properties: { id: { type: 'string' }, text: { type: 'string' } }, required: ['id', 'text'] } } }, required: ['items'] }

const facts = await agent(`Read ${S}/pairs_src_v2.json: a list of 24 paragraphs from research papers. Use ONLY the entries that have "replaced": true (11 of them). For each of those, list what it says as 3 to 8 short notes: its claims, numbers, named systems, games or methods, definitions, and citations (write a citation as [cite]). Use your own plain words and do not keep the paragraph's phrasing; fragments are fine. Return each of the 11 ids with its section and words copied from the file.`,
  { label: 'notes (11)', phase: 'Notes', model: 'haiku', effort: 'low', schema: NOTES })
if (!facts || !facts.items) return null
const ask = (items) => `For each item below, write one paragraph of about the given number of words for the given section of a research paper on games, networks or quality of experience, using only its notes. Write it the way you normally would. Keep [cite] where a note has one. Return every id.\n\n${JSON.stringify(items, null, 1)}`
const [a, b] = await parallel([
  () => agent(ask(facts.items.filter((_, i) => i % 2 === 0)), { label: 'drafts (haiku)', phase: 'Drafts', model: 'haiku', effort: 'low', schema: DRAFTS }),
  () => agent(ask(facts.items.filter((_, i) => i % 2 === 1)), { label: 'drafts (sonnet)', phase: 'Drafts', model: 'sonnet', effort: 'low', schema: DRAFTS }),
])
return { notes: facts.items, haiku: a && a.items, sonnet: b && b.items }
