export const meta = {
  name: 'deep-read-full',
  description: 'Deep-read the remaining author works in tiers: student papers on the strongest model, 2015+ advisor papers on a mid model, older papers on the cheapest',
  phases: [{ title: 'Deep read', detail: 'one agent per work: anatomy/<doc>.md (new works, 2015+) and anatomy/voice/<doc>.md' }],
}

const P = 'H:\\Project Clay\\Clay'
const GROUP_NAME = { tf: 'tokey_first', tc: 'tokey_coauthor', cf: 'claypool_first', cl: 'claypool_lab' }
const GROUPS = `Groups: tokey_first = the PhD student's own first-author paper (the student is the main voice of the project);
tokey_coauthor = a paper the student co-authored but did not lead; claypool_first = Prof. Mark Claypool is first author;
claypool_lab = a paper by one of Claypool's students or colleagues with Claypool as co-author and editor.`

const REF = `Reference profiles (measured earlier on a SAMPLE of papers; the "Advisor" column was built from Claypool-first and lab papers):
| Dimension | Student | Advisor |
| Mean sentence length | 21.3 words | 22.8 words |
| Short sentences (share) | 13.6% | 8.4% |
| Paragraph | 70 words, 3.1 sentences | 71 words, 3.1 sentences |
| One-sentence paragraphs | 20% | 24% |
| "we" per 1k words | 2.8 | 3.26 |
| "our" per 1k words | 5.07 | 3.98 |
| Past-tense verb share | 0.174 | 0.0785 |
| Present-tense verb share | 0.306 | 0.364 |
| Related work tense | past ("found", "showed") | present ("investigate", "find") |
| Own earlier work | third person or passive | third person |
| Hedges per 1k | 9.6 | 12.0 |
| Subordinator-initial sentences | 2.7% | 5.1% |
| Transition-initial sentences | 2.6% | 4.4% |
| "since" per 1k | 0.15 | 1.04 |
| "while" per 1k | 2.65 | 2.21 |
| Citation rate per 1k | 4.7 | 6.2 |
| Oxford comma share | 86% | 68% |
| Spaced units ("25 ms") per 1k | 9.6 | 3.4 |
| "ms" per 1k / "milliseconds" per 1k | 3.19 / 0.27 | 0.92 / 0.55 |
| Decimals per 1k | 5.9 | 3.7 |
| Headline N | "Thirty-one participants" | "Thirty-three (33) users" |
| Person noun | players | users |
| Descriptives | (M = 21.6, SD = 5.5) | M=3.9, SD=1.1 |
| Effect sizes | dz with Bonferroni | none |
| Caption style | fragment with final period | 2-9-word noun phrase, no final period |
| Definition before use | inside the figure paragraph | separate definition sentence before the figure paragraph |
| Conclusion future work | "Future work could ..." | "Our future work is to ... Other future work could ..." |
| Roadmap | one sentence, semicolon-joined | same |
| Method sentence about the design | "we designed and executed a user study" | "We assess the effects of ... via a user study" |
| Word length (letters per word, median paper) | 5.0 | 5.1 |
| Nominalizations per 1k words | 41 | 49 |
| Numbers per 100 words | 3.7 | 3.1 |`

const ANATOMY = (it) => `Then write the FULL ANATOMY file with the Write tool: ${P}\\analysis\\anatomy\\${it.doc_id}.md using EXACTLY this template:

# Anatomy: <title> (${it.doc_id})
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
 describing the game/system | describing procedure/participants/hardware | citing prior work | hedging/limiting | limitations | future work | conclusion closers | abstract sentences
## 4. Figures and tables
One line each: <Fig/Table N> | section | chart type | variables and encoding | caption style (words, fragment or sentence, final period?) | how the text refers to it (quote) | where it sits relative to the first reference.
## 5. Numbers, units and statistics conventions
Units and number formats, how means/CIs/SDs are written, test reporting format (quote examples), effect sizes, significance wording.
## 6. Notable absences (things this paper never does)
## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style (each rule concrete and checkable)

Keep the anatomy file between 180 and 320 lines. Quote, do not paraphrase, in sections 3-5.

`

const VOICE = (it) => `Write the VOICE file with the Write tool: ${P}\\analysis\\anatomy\\voice\\${it.doc_id}.md using EXACTLY this template:

# Voice: <title> (${it.doc_id})
${it.group} | ${it.year} | <venue>
## A. Section by section
For each section the paper has (abstract, introduction, related work, methodology or system, results or analysis, discussion, limitations, conclusion and future work), one block:
### <section name>
- Moves in order: one line per paragraph or move, "<move label>: <what it does>".
- Sentence shapes: how sentences open (quote the first 3-6 words of 4-6 sentences), tense, active or passive, who acts ("we", "this paper", "the study", "users", a cited author), sentence length and load, parentheses, numbers.
- Templates: 3-6 sentence patterns with {slots}, each 20 words or fewer, general enough to fit any study.
- Quotes: 2-4 verbatim sentences or fragments of 20 words or fewer, with [P#].
## B. Results reporting
- How a figure or table is brought in and read, step by step (quote 2 examples).
- Every distinct format used for statistics and numbers (quote each once).
- Tense, person and hedging in results; what is said before and after a number.
- Number load: where the values live (prose, tables, figures); how many numbers a typical results sentence carries; quote the most number-dense prose sentence.
## C. Characteristic words
The 20 most characteristic NON-topic words and short phrases (connectives, reporting verbs, nouns for people, hedges, intensifiers, linking phrases), each with a short example from the paper.
## D. Against the reference profiles
For each row of the reference table below where this paper gives clear evidence, one line: "<row> | matches advisor / matches student / matches neither | evidence (short quote or rough count)". Skip rows with no evidence.
## E. ${it.g === 'tf' || it.g === 'tc'
    ? 'If a writer with the advisor\'s habits imitated this paper\n8 concrete things they would most likely get wrong, each with what this paper does instead.'
    : 'If a writer with the student\'s habits imitated this paper\n8 concrete things they would most likely get wrong, each with what this paper does instead.'}
## F. Register and word choice
- Academic vocabulary: 15 formal, non-topic words or phrases this paper uses where a plainer word exists (for example "exacerbate" for "worsen", "commensurate with" for "matching"), each with a quote of 12 words or fewer.
- Nominal style: 8 noun-heavy phrases built on nominalizations (words ending in -tion, -ment, -ness, -ity, -ance, -ence), verbatim.
- Plain spots: 3 places where the paper is deliberately plain or conversational (quote), or "none".
- Verbs: the 10 verbs this paper uses most for (a) what the study or authors do and (b) what the data show, with one quote each for the 4 most typical.
- One-sentence fingerprint: the 5 sentences (25 words or fewer each, verbatim, with [P#]) by which a reader would most easily recognize this author.

Keep the voice file between 110 and 200 lines.

${REF}
`

const PROMPT = (it) => `You are deep-reading ONE academic paper to help build a skill that writes papers exactly like a games/QoE PhD student and their advisor, Prof. Mark Claypool (prose voice, register, structure, study reasoning, figures, statistics).
${GROUPS}
This paper: ${it.doc_id} | group ${it.group} | ${it.year} | ${it.type}. Its title is at the top of the text file.

Read the paper text: ${P}\\analysis\\module_inputs\\deepread\\${it.doc_id}.txt
(One Read call; if the result says it was cut, read the rest with offset. Paragraphs are numbered [P#]; headings show [section_type], which can be wrong, so trust the heading text; ignore small PDF artifacts.)
${it.mode === 'full' ? (it.figs ? `The file may end with a list of figure crop PNGs: open at most ${it.figs} of the most informative ones with Read to see how the figures look.` : 'Do not open the figure files listed at the end of the text.') : it.lite ? 'Do the voice pass only (no anatomy file) and do not open figures.' : `This paper already has a full anatomy (${P}\\analysis\\anatomy\\${it.doc_id}.md; do not read or change it); do the voice pass only and do not open figures.`}

Rules: do not run code or shell commands; read nothing else; write only the file(s) named below. If a file you must write already exists, it is an incomplete leftover of an interrupted run: read it, then overwrite it with your own complete version. Be faithful: every quote verbatim and 25 words or fewer. Counts may be rough ("about 5 of 30 sentences"), but say so. Read the whole paper closely before you write; the value of this pass is in exact quotes and in patterns a quick reader would miss.

${it.mode === 'full' ? ANATOMY(it) : ''}${VOICE(it)}
Finally return the JSON summary (fields describe THIS paper; use "absent" or [] where a section does not exist).`

const S = { type: 'string' }
const B = { type: 'boolean' }
const SA = { type: 'array', items: { type: 'string' } }
const SCHEMA = {
  type: 'object',
  properties: {
    doc_id: S, group: S, study_type: S, title_pattern: S,
    section_headings: SA, sections_present: SA,
    abstract_n_sentences: { type: 'number' }, abstract_moves: SA, abstract_first_sentence_template: S,
    abstract_actor: S, abstract_has_numbers: B,
    intro_moves: SA, intro_first_sentence_template: S, intro_roadmap: B, intro_numbered_rqs_or_contribution_list: B,
    related_work_tense: S, related_work_organisation: S,
    method_tense: S, method_layout: S, headline_n_quote: S,
    results_tense: S, results_figure_reading_pattern: S, results_stat_formats: SA, numbers_in_results_prose: S,
    discussion_present: B, discussion_moves: SA, limitations_where: S, limitation_templates: SA,
    conclusion_moves: SA, conclusion_first_sentence_template: S, future_work_template: S,
    person_noun: S, we_usage: S, passive_usage: S, parentheses_usage: S, time_unit_style: S,
    sentence_initial_connectives: SA, characteristic_words: SA,
    academic_vocabulary: SA, nominal_phrases: SA, study_verbs: SA, data_verbs: SA, fingerprint_sentences: SA,
    reference_rows: { type: 'array', items: { type: 'object', properties: { row: S, verdict: S, evidence: S }, required: ['row', 'verdict'] } },
    imitator_rules: SA, imitator_mistakes: SA,
    files_written: SA,
  },
  required: ['doc_id', 'group', 'study_type', 'sections_present', 'abstract_moves', 'intro_moves', 'results_tense',
             'person_noun', 'academic_vocabulary', 'fingerprint_sentences', 'reference_rows', 'imitator_rules',
             'imitator_mistakes', 'files_written'],
}

// [[doc_id, group code, year, type, mode code], ...]: the student's papers first, then newest first
const ITEMS = [["T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc","tf","2026","Paper","v"],["T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual","tf","2026","Paper","v"],["T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte","tf","2026","Paper","v"],["T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-","tf","2025","Paper","v"],["T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies-","tf","2025","Paper","v"],["T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet","tf","2025","Paper","v"],["T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s-","tf","2024","Paper","v"],["T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho","tf","2024","Paper","v"],["T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St","tf","2024","Paper","v"],["T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada","tf","2024","Thesis","v"],["C-Conf-2027_drain-ccnc-27","cl","2027","Conference","f"],["T-FDG-2026-Attune-for-You-Exploring-Solarpunk-Through-Decolon","tc","2026","Paper","f"],["C-Conf-2026_search-speedtest-icnc-26","cl","2026","Conference","f"],["C-Conf-2026_search-wifi-icnc-26","cl","2026","Conference","f"],["C-Conf-2026_tcp-hystartpp-netdev-26","cl","2026","Conference","f"],["C-Conf-2025_cushion-qomex-25","cl","2025","Conference","f"],["C-Conf-2025_reflex-qomex-25","cl","2025","Conference","v"],["C-Conf-2025_search-reduced-bits-25","cl","2025","Conference","f"],["C-Conf-2024_frame-variation-mmsys-24","cl","2024","Conference","v"],["C-Conf-2024_game-load-fdg-24","cl","2024","Conference","v"],["C-Conf-2024_lag-vr-pc-tab-cog-24","cl","2024","Conference","f"],["C-Conf-2024_quic-search-lanman-24","cl","2024","Conference","f"],["C-Conf-2024_search-netdev-24","cl","2024","Conference","f"],["C-Conf-2023_3d-selection-23","cl","2023","Conference","f"],["C-Conf-2023_cypress-23","cl","2023","Conference","f"],["C-Conf-2023_frame-variation-chi-23","cl","2023","Conference","v"],["C-Conf-2023_search-lcn-23","cl","2023","Conference","f"],["C-Jour-2023_stroke-game-22","cl","2023","Journal","f"],["C-Conf-2022_csgo-net-22","cl","2022","Conference","f"],["C-Conf-2022_game-scale-qomex-22","cl","2022","Conference","f"],["C-Conf-2022_game-stream-imc-22","cl","2022","Conference","v"],["C-Conf-2022_nav-chi-22","cl","2022","Conference","v"],["C-Conf-2022_sat-pep-22","cl","2022","Conference","f"],["C-Conf-2022_tcp-best-netdev-22","cl","2022","Conference","f"],["C-Jour-2022_lag-taxonomy","cl","2022","Journal","f"],["C-Jour-2022_spaz-22","cl","2022","Journal","f"],["C-Book-2021_sports-esports-21","cl","2021","Book","f"],["C-Conf-2021_csgo-lag-21","cl","2021","Conference","v"],["C-Conf-2021_csgo-net-21","cl","2021","Conference","f"],["C-Conf-2021_csgo-net-local-21","cl","2021","Conference","f"],["C-Conf-2021_evlag","cl","2021","Conference","f"],["C-Conf-2021_scale-gamesys-21","cl","2021","Conference","f"],["C-Conf-2021_selection-datasets","cl","2021","Conference","f"],["C-Conf-2021_selection-model","cl","2021","Conference","f"],["C-Conf-2021_stadia-net-gi-21","cl","2021","Conference","f"],["C-Conf-2021_tcp-hystart-netdev-21","cl","2021","Conference","f"],["C-Conf-2021_youtube-crawler-21","cl","2021","Conference","f"],["C-Jour-2020_delay-motion-tomm","cf","2020","Journal","v"],["C-Conf-2020_buff-int","cl","2020","Conference","f"],["C-Conf-2020_eeq","cl","2020","Conference","f"],["C-Conf-2020_reaction-time","cl","2020","Conference","f"],["C-Conf-2020_skill","cl","2020","Conference","f"],["C-Conf-2020_world-alter","cl","2020","Conference","f"],["C-TR-2020_20-02-a-survey-of-player-opinions-of-network-l","cl","2020","TR","f"],["T-ICCIT-2019-Grayscale-Portrait-Colorization-using-CNNs-and-Pre","tc","2019","Paper","f"],["C-Conf-2019_bbr","cl","2019","Conference","f"],["C-Conf-2019_drizzle","cl","2019","Conference","f"],["C-Conf-2018_bbr-prime","cf","2018","Conference","v"],["C-Conf-2018_delay-action-qoe","cl","2018","Conference","f"],["C-Conf-2018_driving-bbr","cl","2018","Conference","f"],["C-Conf-2018_lte-king","cl","2018","Conference","f"],["C-Conf-2018_yt-crawler","cl","2018","Conference","f"],["C-Conf-2017_delay-action-mmm","cf","2017","Conference","f"],["C-Jour-2017_lol-crawler-journal","cf","2017","Journal","f"],["C-Conf-2016_delay-action-ism","cf","2016","Conference","v"],["C-Conf-2016_cypress-recsys","cl","2016","Conference","f"],["C-Conf-2016_exerwall","cl","2016","Conference","f"],["C-Conf-2016_lol-crawler","cl","2016","Conference","f"],["C-Conf-2015_expected-impact","cf","2015","Conference","f"],["C-Conf-2015_lol-matchmaking","cf","2015","Conference","f"],["C-Conf-2015_twitch-tv","cf","2015","Conference","v"],["C-Jour-2015_dragonfly-networking","cf","2015","Journal","f"],["C-Conf-2015_4g-lte","cl","2015","Conference","f"],["C-Conf-2015_catnap","cl","2015","Conference","f"],["C-Conf-2015_uniquitous","cl","2015","Conference","f"],["C-Conf-2014_cloud-games","cf","2014","Conference","v"],["C-Conf-2014_onlive-servers","cl","2014","Conference","f"],["C-Conf-2014_tcp-cubic","cl","2014","Conference","f"],["C-Jour-2014_cstream","cl","2014","Journal","f"],["C-Jour-2013_dragonfly-projects","cf","2013","Journal","v"],["C-Conf-2012_onlive","cf","2012","Conference","f"],["C-Conf-2012_evdo-sniff","cl","2012","Conference","f"],["C-Conf-2012_hmn-web","cl","2012","Conference","f"],["C-TR-2012_10-14-javascript-and-flash-overhead-in-the-web","cl","2012","TR","f"],["C-Conf-2011_ssd","cf","2011","Conference","f"],["C-Conf-2011_security-game","cl","2011","Conference","f"],["C-Conf-2010_precision-deadline-mmsys","cf","2010","Conference","v"],["C-Conf-2010_chap","cl","2010","Conference","f"],["C-Conf-2010_chap-mm","cl","2010","Conference","f"],["C-Conf-2010_net-sniff","cl","2010","Conference","f"],["C-Conf-2010_orb","cl","2010","Conference","f"],["C-TR-2010_10-13-1x-ev-do-forward-link-physical-and-mac-l","cl","2010","TR","f"],["C-Conf-2009_game-motion","cf","2009","Conference","f"],["C-Conf-2009_perspective","cf","2009","Conference","v"],["C-Conf-2009_game-fun","cl","2009","Conference","f"],["C-Conf-2009_hmn-flash","cl","2009","Conference","f"],["C-Conf-2009_hmn-java","cl","2009","Conference","f"],["C-Jour-2009_buffer","cl","2009","Journal","f"],["C-Conf-2008_game-server","cf","2008","Conference","f"],["C-Conf-2008_media-repair","cl","2008","Conference","f"],["C-Conf-2008_second-life","cl","2008","Conference","f"],["C-Conf-2008_teddies","cl","2008","Conference","f"],["C-Conf-2008_wbest","cl","2008","Conference","f"],["C-Conf-2007_cube","cf","2007","Conference","f"],["C-TR-2007_07-03-research-resources-for-network-applicati","cf","2007","TR","f"],["C-TR-2007_07-08-user-centered-network-measurement","cf","2007","TR","f"],["C-Conf-2007_apq","cl","2007","Conference","f"],["C-Conf-2007_encoding-dist","cl","2007","Conference","f"],["C-Conf-2007_rez","cl","2007","Conference","f"],["C-Conf-2007_sfg","cl","2007","Conference","f"],["C-Jour-2007_fr","cl","2007","Journal","f"],["C-TR-2007_07-05-teaching-technology-fellowship-report-on","cl","2007","TR","f"],["C-Conf-2006_evdo","cf","2006","Conference","f"],["C-Conf-2006_fr-rez","cf","2006","Conference","f"],["C-Jour-2006_precision-deadline","cf","2006","Journal","f"],["C-Conf-2006_adaptive-fec-tsqs","cl","2006","Conference","f"],["C-Conf-2006_practical-gop","cl","2006","Conference","f"],["C-Conf-2006_tools","cl","2006","Conference","f"],["C-Conf-2006_wireless-model","cl","2006","Conference","f"],["C-TR-2006_06-02-survey-of-objective-video-quality-measur","cl","2006","TR","f"],["C-TR-2006_06-03-modeling-and-simulating-packet-dispersio","cl","2006","TR","f"],["C-TR-2006_06-04-a-new-undergraduate-major-interactive-me","cl","2006","TR","f"],["C-Conf-2005_hand-held","cf","2005","Conference","f"],["C-Conf-2005_tsq","cf","2005","Conference","f"],["C-Jour-2005_rts","cf","2005","Journal","f"],["C-Conf-2005_adaptive-fec-qual","cl","2005","Conference","f"],["C-Conf-2005_co-ap","cl","2005","Conference","f"],["C-Conf-2005_game-se","cl","2005","Conference","f"],["C-Conf-2005_musst","cl","2005","Conference","f"],["C-Conf-2005_weather","cl","2005","Conference","f"],["C-Conf-2005_wlan","cl","2005","Conference","f"],["C-Jour-2005_adaptive-fec-tomccap","cl","2005","Journal","f"],["C-Jour-2005_video-crawler","cl","2005","Journal","f"],["C-TR-2005_05-10-mtp-a-streaming-friendly-transport-proto","cl","2005","TR","f"],["C-Conf-2004_re-tfrc","cl","2004","Conference","f"],["C-Conf-2004_ut2003","cl","2004","Conference","f"],["C-TR-2004_04-03-aggregate-rate-control-for-efficient-and","cl","2004","TR","f"],["C-TR-2004_04-06-the-effects-of-latency-on-online-madden","cl","2004","TR","f"],["C-TR-2004_04-11-the-effects-of-loss-and-latency-on-user","cl","2004","TR","f"],["C-Conf-2003_h2h","cl","2003","Conference","f"],["C-Conf-2003_pants-load","cl","2003","Conference","f"],["C-Conf-2003_queue-law","cl","2003","Conference","f"],["C-TR-2003_03-34-low-delay-marking-for-tcp-in-wireless-ad","cl","2003","TR","f"],["C-Conf-2002_pants","cf","2002","Conference","f"],["C-Conf-2002_rb-rio","cl","2002","Conference","f"],["C-Conf-2002_turbulence","cl","2002","Conference","f"],["C-TR-2002_02-14-an-adaptable-benchmark-for-mpfs-performa","cl","2002","TR","f"],["C-Conf-2001_fossil","cf","2001","Conference","f"],["C-Conf-2001_adaptive-fec","cl","2001","Conference","f"],["C-Conf-2001_real-tracer","cl","2001","Conference","f"],["C-Conf-2000_java-perf","cf","2000","Conference","f"],["C-TR-2000_00-20-finding-parameters-which-influence-the-p","cf","2000","TR","f"],["C-Conf-2000_dcbt","cl","2000","Conference","f"],["C-Conf-2000_mm-flow","cl","2000","Conference","f"],["C-Conf-2000_video-redundancy","cl","2000","Conference","f"],["C-Conf-1996_virtual-cockpit","cf","1996","Conference","f"],["C-Conf-1994_silence","cf","1994","Conference","f"],["T-Entertainment-Computing-Exploring-player-agency-in-educational-video-games","tc","","Paper","f"],["T-Tech-Trends-Exploring-Content-Integration-in-Educational-Video","tc","","Paper","f"]]
const ONLY = args && args.only ? new Set(args.only) : null   // rerun a subset: args = {only: [doc_id, ...]}
const SKIP = new Set((args && args.skip) || [])                // works already read: args = {skip: [doc_id, ...]}
// Tiers (later papers and the student's own papers get the stronger model; see the recency rule):
//   1 student first-author: fable/high, full, 4 figures      2 2022 and later: sonnet/high, full, 2 figures
//   3 2015-2021: sonnet/medium, full, no figures             4 before 2015: haiku/medium, voice file only
const tier = (g, year) => g === 'tf' ? { t: 1, model: 'fable', effort: 'high', figs: 4 }
  : year >= 2022 ? { t: 2, model: 'sonnet', effort: 'high', figs: 2 }
  : year >= 2015 ? { t: 3, model: 'sonnet', effort: 'medium', figs: 0 }
  : { t: 4, model: 'haiku', effort: 'medium', figs: 0, lite: true }
const items = ITEMS.filter(a => (!ONLY || ONLY.has(a[0])) && !SKIP.has(a[0])).map(a => {
  const tr = tier(a[1], parseInt(a[2], 10) || 0)
  return { doc_id: a[0], g: a[1], group: GROUP_NAME[a[1]], year: a[2], type: a[3],
           mode: a[4] === 'f' && !tr.lite ? 'full' : 'voice', lite: !!tr.lite && a[4] === 'f', figs: tr.figs, tr }
})
log(`${items.length} works: ` + [1, 2, 3, 4].map(t => `tier ${t}: ${items.filter(i => i.tr.t === t).length}`).join(', '))
let done = 0
const out = await pipeline(items, (it) => agent(PROMPT(it), {
  label: `t${it.tr.t}:${it.doc_id.slice(0, 44)}`, phase: 'Deep read', schema: SCHEMA, model: it.tr.model, effort: it.tr.effort,
}).then(r => { done += 1; if (done % 10 === 0) log(`${done}/${items.length} works read`); return r }))
const missing = items.filter((it, i) => !out[i]).map(it => it.doc_id)
if (missing.length) log(`no result for ${missing.length}: ${missing.join(', ')}`)
// the full summaries are in the run's journal.jsonl; return only the counts
return { n_items: items.length, n_ok: out.filter(Boolean).length, missing,
         by_tier: Object.fromEntries([1, 2, 3, 4].map(t => [t, items.filter((it, i) => it.tr.t === t && out[i]).length + '/' + items.filter(it => it.tr.t === t).length])) }
