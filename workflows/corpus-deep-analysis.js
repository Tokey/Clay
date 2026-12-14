export const meta = {
  name: 'corpus-deep-analysis',
  description: 'Deep-read 28 papers (moves, study reasoning, phrasing, figures, stats) and classify ~300 figures from contact sheets',
  phases: [
    { title: 'Anatomy', detail: 'one agent per paper writes analysis/anatomy/<doc_id>.md' },
    { title: 'Figures', detail: '5 vision agents classify figures on contact sheets -> analysis/figures/vision/*.json' },
  ],
}

const P = 'H:\\Project Clay\\Clay'
const ANATOMY = (docId, group) => `You are analyzing ONE academic paper to help build an exhaustive "write exactly like these authors" skill
(prose voice, structure, study-design reasoning, figures, statistics). The paper belongs to group "${group}"
(tokey_first = the PhD student's own first-author paper; claypool_first = Prof. Mark Claypool first author; claypool_lab = Claypool's student first author, edited by Claypool).

Read the paper text in ONE Read call: ${P}\\analysis\\papers_txt\\${docId}.txt
(paragraphs are numbered [P#]; section headings show [section_type]; extraction may contain small PDF artifacts - ignore them).
The file ends with a list of figure/table crop PNGs: open at most 6 of the most informative ones with Read to see how the figures look.

Then write ONE Markdown file with the Write tool: ${P}\\analysis\\anatomy\\${docId}.md  using EXACTLY this template:

# Anatomy: <title> (${docId})
## 1. Study type and thinking process
- Study type: one of user study | measurement study | system/implementation | model | tool/demo | survey/taxonomy | education | thesis | journal extension (may combine)
- Research questions / goals (verbatim if stated, else inferred and marked "inferred"):
- Motivation chain (5-8 bullets: context -> problem -> gap -> "this paper" -> approach -> key findings -> implications):
- Design decisions with their stated justification (bullet per decision: decision | reason given | short quote):
- If a user study: IVs, levels, DVs (performance + QoE measures), within/between, counterbalancing, N participants, recruitment,
  compensation, session length, hardware, questionnaire items and scales, practice rounds, exclusions.
- Analysis actually performed (descriptives, tests, models, plots) and the order in which results are presented:
- How claims are scoped, generalized and hedged:
## 2. Section-by-section move map
For EVERY section: "### <number> <heading> - purpose" then one line per paragraph: "[P#] <move label>: <what it does> | template: <the sentence pattern with {slots}>"
## 3. Signature phrasing (verbatim quotes, each <= 25 words, with [P#]); give AT LEAST 40, grouped under:
 section openers | paragraph openers | transitions | introducing figures/tables | reporting results and numbers | statistical reporting |
 describing the game/system | describing procedure/participants/hardware | citing prior work (e.g. "X et al. [N] found", "We [N] showed") |
 hedging/limiting | limitations | future work | conclusion closers | abstract sentences
## 4. Figures and tables
One line each: <Fig/Table N> | section | chart type | variables and encoding (e.g. mean with 95% CI error bars, CDF, scatter + fit line, screenshot, diagram)
 | caption style (words, fragment or sentence, final period?, title-like?) | how the text refers to it (quote) | where it sits relative to the first reference.
## 5. Numbers, units and statistics conventions
Units and number formats (ms, f/s, Hz, %, decimals, digits vs words), how means/CIs/SDs are written, test reporting format (quote examples), effect sizes, significance wording.
## 6. Notable absences (things this paper never does)
## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style (each rule concrete and checkable)

Be faithful: quote, don't paraphrase, in sections 3-5. Keep the file between 180 and 320 lines. Return the JSON summary.`

const ANA_SCHEMA = { type: 'object', properties: {
  doc_id: { type: 'string' }, study_type: { type: 'string' }, n_quotes: { type: 'number' }, top_rules: { type: 'array', items: { type: 'string' } } },
  required: ['doc_id', 'study_type', 'top_rules'] }

const FIG_SHEETS = [
  { key: 'tokey_fig_A', sheets: ['tokey_fig_01','tokey_fig_02','tokey_fig_03','tokey_fig_04','tokey_fig_05','tokey_fig_06'] },
  { key: 'tokey_fig_B', sheets: ['tokey_fig_07','tokey_fig_08','tokey_fig_09','tokey_fig_10','tokey_fig_11','tokey_fig_12'] },
  { key: 'tables', sheets: ['tokey_tab_01','tokey_tab_02','tokey_tab_03','clab_tab_01','clab_tab_02','clab_tab_03'] },
  { key: 'cfirst_fig', sheets: ['cfirst_fig_01','cfirst_fig_02','cfirst_fig_03','cfirst_fig_04','cfirst_fig_05','cfirst_fig_06','cfirst_fig_07','cfirst_fig_08'] },
  { key: 'clab_fig', sheets: ['clab_fig_01','clab_fig_02','clab_fig_03','clab_fig_04','clab_fig_05','clab_fig_06','clab_fig_07','clab_fig_08'] },
]
const FIGPROMPT = (s) => `You are classifying figures/tables from academic papers to learn exactly how these authors draw them.
Each contact sheet is a PNG with up to 9 cells; each cell has a red ID (e.g. tokey_fig-012), the cropped figure, and its caption below.
Crops may include stray body text or neighbouring material; judge the figure itself. Open each sheet with the Read tool:
${s.sheets.map(x => `  ${P}\\analysis\\figures\\sheets\\${x}.png`).join('\n')}
(ID prefixes: tokey = the PhD student's papers; cfirst = Mark Claypool first-author papers; clab = Claypool's students' papers.)

For EVERY cell write one JSON object with these keys:
 id, chart_type (bar | grouped_bar | stacked_bar | line | line_with_markers | scatter | scatter_with_fit | box | violin | cdf | histogram |
   heatmap | screenshot | photo | diagram | flowchart | timeline | table | multi_panel | other),
 n_panels, data_encoding (e.g. "mean + 95% CI error bars", "individual points + mean", "median + IQR box", "CDF lines"),
 error_bars (none | CI | SD | SE | range | unknown), markers (none | filled | hollow | mixed), line_styles (solid | dashed | dotted | mixed | none),
 colors (short description, e.g. "matplotlib default blue/orange", "gnuplot red/green/blue", "grayscale", "seaborn pastel", "custom"),
 n_series, gridlines (none | light | heavy), legend (none | inside-top-left | inside-top-right | inside-bottom | outside-right | below | above),
 legend_frame (yes | no | n/a), axis_label_units ("units in parentheses" e.g. "Latency (ms)", | "no units" | "n/a"),
 x_axis (categorical | continuous | n/a), x_label, y_label, title_inside_plot (yes | no), annotations (none | text | arrows | significance stars | other),
 font (sans | serif | n/a), font_size_vs_caption (smaller | similar | larger), aspect (wide | square | tall), background (white | gray | other),
 plotting_tool_guess (matplotlib | seaborn | gnuplot | excel | R/ggplot | pgfplots | unknown), caption_style (short fragment | full sentence(s); ends with period yes/no),
 table_style (for tables only: booktabs-like | full grid | minimal lines | n/a), notes (anything distinctive, <= 25 words).

Write the full JSON array to ${P}\\analysis\\figures\\vision\\${s.key}.json with the Write tool (valid JSON, one object per cell),
then return a short summary: how many cells, and the 8 most distinctive conventions you saw.`
const FIG_SCHEMA = { type: 'object', properties: { file: { type: 'string' }, n_cells: { type: 'number' }, conventions: { type: 'array', items: { type: 'string' } } }, required: ['file', 'n_cells', 'conventions'] }

const targets = args
const papers = [
  ...targets.tokey.map(d => ({ id: d, group: 'tokey_first' })),
  ...targets.claypool.map(d => ({ id: d, group: d.match(/2009_perspective|2010_precision|2014_cloud|2015_twitch|2020_delay-motion|2018_bbr-prime|2013_dragonfly|2016_delay-action-ism/) ? 'claypool_first' : 'claypool_lab' })),
]
log(`${papers.length} papers, ${FIG_SHEETS.length} figure batches`)
const [ana, figs] = await Promise.all([
  parallel(papers.map(p => () => agent(ANATOMY(p.id, p.group), { label: `anatomy:${p.id.slice(0, 40)}`, phase: 'Anatomy', schema: ANA_SCHEMA }))),
  parallel(FIG_SHEETS.map(s => () => agent(FIGPROMPT(s), { label: `figures:${s.key}`, phase: 'Figures', schema: FIG_SCHEMA }))),
])
return {
  anatomy: ana.map((a, i) => ({ id: papers[i].id, ok: !!a, type: a ? a.study_type : null })),
  figures: figs.map((f, i) => ({ key: FIG_SHEETS[i].key, ok: !!f, n: f ? f.n_cells : 0, conventions: f ? f.conventions : null })),
}
