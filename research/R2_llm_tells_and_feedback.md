# R2: LLM tells in academic prose, and diagnostics design for the Project Clay evaluator

Scope: features of the TEXT only, used to match the authors' genuine papers. No detector-evasion or watermark work (project rule).
Sources: 34 documents already on disk from the earlier run (`research_dl/llm_tells`, `research_dl/r4_linters`), plus 1 new fetch
(write-good README). 0 web searches used. Local corpus measurements were made with
`<scratchpad>\r2b_scripts\tell_rates.py` and `...\tell_by_year.py`
on `H:\Project Clay\corpus` (usable docs: claypool_first 43 docs / 203k words, all <= 2022; claypool_lab 147 / 715k;
tokey_first 19 / 73k, all 2023+; impostor 25 / 162k). Rates are per 10k words unless stated.

## Summary

- Corpus studies agree that the post-2023 LLM signature in science writing is mostly STYLE words (verbs, adjectives, adverbs),
  not content words. Kobak et al. (2025) found 379 excess style words in 2024 PubMed abstracts (66% verbs, 14% adjectives) and
  a >= 13.5% lower bound on LLM-processed abstracts. Holzwarth et al. (2026) estimate that 89% of 2025 PMC full texts carry LLM
  vocabulary, with Discussion paragraphs twice as affected as Methods (68% vs 32%).
- Beyond single words, the replicated tells are syntactic and rhetorical. These include present-participle "analysis" clauses
  at sentence end (GPT-4o 5.3x human rate, Reinhart et al. 2025), nominalizations (2.1x), phrasal coordination (1.9x),
  negative parallelism ("it's not X, it's Y", up to 6.3x; Paech et al. 2025), rule-of-three lists, and copula avoidance
  ("serves as"; is/are down > 10%). Recap endings, vague attributions, and low variance in sentence and paragraph length
  (Desaire et al. 2023) round out the list.
- Tells drift. "Delve" collapsed after it was publicized (Geng & Trotta 2025). Late-2026 models that are blocked from using
  em dashes over-use commas and periods (Wikipedia). Only a lexicon that is versioned and re-measured stays useful.
- Measured on our corpus, generic "AI-slop" rules collide with the authors' real habits. Claypool's first-author papers use
  "in order to" 8.1, "insights" 3.2, "moreover" 2.7, "robust" 1.7, "Overall," 1.7, "perhaps" 1.7, and "novel" 1.5 times per 10k words.
  Off-the-shelf rules flag these words as errors (Vale Voices: robust->strong, line-initial "Overall" = recap; our own
  `lexicons.py` maps moreover->also). So every rule must be gated by author rates and tested for precision on genuine text.
- Also measured: a 30-term tell index in the lab's own papers rises from 1.7-2.9 per 10k words (<= 2022) to 4.5 (2023-24) and
  7.1 (2025-26). The user's first-author papers, all from 2023 or later, score 4.6-5.0, close to the arXiv impostors (5.6). Lexical
  exemptions ("the author uses it") must therefore be anchored on pre-2023 text.
- For diagnostics, Vale supplies the rule vocabulary: existence, substitution, occurrence, repetition, consistency,
  conditional, capitalization, metric, and sequence. It also has 3 alert levels, scopes, fix actions, inline tests, JSON output,
  and (since v3.29) native LaTeX with source mapping. Proselint's lintscore and Google's < 10% "effective false positive" rule
  give acceptance criteria. The feedback literature (Shute 2008; Hattie & Timperley 2007; Fleckenstein et al. 2023, g = 0.55)
  says good feedback is about the task, specific, elaborated (what/why/how), given in small units, and not just a grade.
- Decision in one line: a Vale-compatible `rules.yaml` superset that records author baselines, evidence, fixes, and tests;
  4 severity levels; statistical deviations turned into ranked, localized advice with an estimated score gain; output to the
  terminal, a self-contained HTML page, and JSON/SARIF, with file:line:col pointing back into the .tex source.

## Findings

### A. Lexical tells: what the corpus studies measured

A1. Kobak, Gonzalez-Marquez, Horvat & Lause (2025), Science Advances 11(27):eadt3813 (arXiv 2406.07016).
- Method: more than 15M PubMed abstracts from 2010-2024, with binary word occurrence per abstract (sklearn `CountVectorizer(binary=True)`).
  The counterfactual 2024 frequency is q = p2022 + 2*max(p2022 - p2021, 0). Two measures follow: the gap delta = p - q (suits common
  words) and the ratio r = p/q (suits rare words). Excess words in 2024: 454 (343 lemmas), against 190 at the Covid peak.
- Numbers: delves r=28.0, underscores 13.8, showcasing 10.7; potential delta=0.052, findings 0.041, crucial 0.037. Of the 2024 excess
  words, 379 are style words (66% verbs, 14% adjectives). The lower bound is 13.5%: a rare set of 291 words with p < 0.02 gives
  delta=0.136, and a common set of 10 words gives delta=0.134. The bound reaches 40% in some subcorpora and 20% in computational fields.
- The common 10-word set: across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within.
- `results/excess_words.csv` (900 words; 407 labeled `style`). The high-signal style words are listed below, grouped by part of
  speech; the full list is loaded programmatically.
  - verbs: delve(s/d/ing), underscore(s/d/ing), showcase(s/d/ing), unveil(s/ed/ing), bolster(ed/ing), garner(ed/ing), harness(es/ing),
    leverage(s/ing), foster(s/ing), elucidate(s/ing), encompass(es/ing), streamline(s/d/ing), surpass(es/ed/ing), pinpoint(ed/ing),
    scrutinize(d/ing), necessitate(s/ing), revolutionize/ing, propelling, paving, shedding, grappling, unraveling, unlocking,
    orchestrating, culminating, accentuates, delineates, illuminates, encapsulates, empowers, augmenting, exacerbating, expedite,
    heighten, hinges, poised, align(s/ing), emphasize(s/ing), highlight(s/ing), enhance(s/d/ing), ensuring, facilitating, utilizing, exhibit(s/ed)
  - adjectives: intricate, meticulous, pivotal, notable, noteworthy, nuanced, multifaceted, invaluable, commendable, compelling,
    comprehensive, crucial, groundbreaking, transformative, unparalleled, uncharted, unexplored, seamless, formidable, foundational,
    impactful, imperative, inherent, innovative, pressing, pronounced, remarkable, renowned, substantial, thorough, valuable, distinctive
  - adverbs: additionally, notably, meticulously, intricately, seamlessly, strategically, swiftly, predominantly, particularly,
    potentially, subsequently, thereby, ultimately, effectively, exceptionally, conversely
  - nouns: realm(s), avenue(s), interplay, intricacies, nuances, insights, endeavors, groundwork, advancement(s), capabilities,
    methodologies, versatility, interconnectedness
  - function words (count only as rates, never as single hits): across, alongside, amid(st), within, despite, including, both, these

A2. Holzwarth, Gonzalez-Marquez & Kobak (2026), arXiv 2608.10715.
- Data and method: 1.19M PMC full texts from 2017-2025, split by IMRaD section. A regression on 2018-2022 frequencies of the 379
  markers yields an estimate rather than a lower bound.
- End of 2025: 89% of papers show excess LLM vocabulary. Per paragraph, Discussion reaches 68% and Methods 32%, though more than
  50% of papers show some use in Methods.
- For 2024 the estimates are 31% (abstracts) and 52% (full texts). Earlier frequency-gap lower bounds were 12-16%.
- Countries: South Korea 0.85, China 0.82, UK 0.28. Usage is lower where pre-LLM marker use was already high, a rough proxy for
  English mastery.

A3. Liang, Izzo, Zhang et al. (2024), ICML, PMLR 235 (arXiv 2403.07183).
- Method: a corpus-level MLE mixture over adjective occurrence, called "distributional GPT quantification".
- Results: 10.6% of ICLR 2024 review sentences were substantially LLM-modified, and 16.9% for EMNLP 2023 (NeurIPS 9.1%,
  CoRL 6.5%, Nature none). In ICLR 2024, "commendable" rose 9.8x, "meticulous" 34.7x, and "intricate" 11.2x.
- Associated factors: reviews filed within 3 days of the deadline show more LLM use; reviews containing "et al." show less;
  LLM-modified reviews are more homogeneous.
- Appendix top-100 lists (first items shown):
  - adjectives: commendable, versatile, fresh, profound, fascinating, intriguing, prevalent, proactive, vital, authentic, insightful,
    beneficial, strategic, manageable, replicable, instrumental, innovative, noteworthy, ingenious, methodical, adaptable,
    thoughtful, pragmatic, foundational, expansive, unprecedented, substantive, demonstrable, meticulous, invaluable, cogent,
    laudable, admirable, remarkable, intricate, pivotal, lucid, seamless, holistic, tangible.
  - adverbs: meticulously, methodically, hitherto, creatively, distinctly, chiefly, predominantly, subtly, elegantly, immensely,
    exceptionally, thoroughly, neatly, strategically, thoughtfully, judiciously, coherently, synergistically, starkly, robustly,
    soundly, definitively, herein, lucidly, compellingly, markedly, notably, comprehensively, seamlessly, undeniably, aptly.

A4. Liang, Zhang, Wu et al. (2024), arXiv 2404.01268 ("Mapping the increasing use of LLMs in scientific papers").
- By February 2024, 17.5% of computer science abstract sentences were LLM-modified, against 2.3% in November 2022; the figure for
  introductions was 15.5%.
- The top log-odds words were realm, intricate, showcasing, and pivotal.
- Use is higher in papers whose first authors post many preprints (19.3% vs 15.6%), in shorter papers, and in crowded fields.

A5. Juzek & Ward (2025), COLING, pp. 6397-6411 (arXiv 2412.11385).
- 21 "focal words": words that spiked in PubMed between 2020 and 2024 and that ChatGPT also over-uses. Increases: delves +6697%,
  delved +2240%, delving +1817%, showcasing +1396%, delve +1375%, boasts +918%, underscores +904%, comprehending +899%,
  intricacies +773%, surpassing +667%, intricate +611%, underscoring +537%, garnered +437%, showcases +422%, emphasizing +397%,
  underscore +391%, realm +381%, surpasses +368%, groundbreaking +330%, advancements +278%, aligns +267%.
- Comparing Llama-2-Chat with Llama-2-Base points to post-training as the source. In a follow-up (Juzek & Ward 2025b,
  arXiv 2508.01930), an emulated preference task showed raters prefer the variants that contain these words.
- Galpin, Anderson & Juzek (2025, arXiv 2506.21817) found that whole synonym clusters rise together ("crucial" with "essential"
  and "key"), while the adjective "important" falls. The shift is semantic and pragmatic (more emphatic evaluation), so swapping
  in a synonym keeps the signal.

A6. Spread and drift.
- Gray (2024, arXiv 2403.16887): at least 60,000 papers from 2023 (about 1%) were LLM-assisted.
- Geng & Trotta (2024, ICML NextGenAISafety workshop; arXiv 2404.08627): about 1M arXiv abstracts, with is/are declining.
  Geng & Trotta (2025, arXiv 2502.09606): "delve" fell right after it was publicized in spring 2024, while "significant" and
  "additionally" kept rising; common words survive because they do not look suspicious.
- Wikipedia editors' "era" lists (community observation, not peer-reviewed):
  - 2023-24 (GPT-4): additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate, interplay, key,
    landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant.
  - 2024-25 (GPT-4o): align with, enhance, fostering, highlighting, showcasing.
  - 2025-26 (GPT-5): emphasizing, enhance, highlighting, showcasing.
  - mid-2026 on (GPT-6): challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize,
    quietly, steady, universally, plus more periods and commas and sentences of about 8-20 words.

A7. Russell, Karpinska & Iyyer (2025), ACL.
- Five annotators who use LLMs often misclassified only 1 of 300 articles by majority vote, even with paraphrased or humanized text.
- Cues they cited: vocabulary (53.1% of explanations), sentence structure (35.9%), grammar (24.8%), originality (23.7%), plus
  formality, tone, and "optimistically vague conclusions".
- Their guide's AI vocabulary (Table 12) adds: aspect, roadmap, toolkit, significance, testament; elevate, embrace, empower,
  navigate, resonate, transcend, tailor; meaningful, paramount, profound, robust, straightforward; and the phrases "it's important
  to note", "it's not about _ it's about _", "not only _ but also", "paving the way", "in a world where", "simple yet _", "the rise of".

### B. Syntactic, rhetorical and typographic tells

B1. Reinhart et al. (2025), PNAS 122(8):e2422455122. Using Biber's 66 features, instruction-tuned models differ from humans:
present participial clauses 2-5x (GPT-4o 5.3x, d=1.38), "that"-clauses as subject 2.6x (d=0.77), nominalizations 2.1x (d=1.23),
phrasal coordination 1.9x (d=0.81), and about half the human rate of agentless passives. A random forest separates human text
from a specific model with 93-98% accuracy. Base models write close to human rates, so instruction tuning creates the gap.

B2. Desaire et al. (2023), Cell Reports Physical Science 4(6). Twenty hand-made features and XGBoost classify 94% of paragraphs and
more than 99% of documents. The human signals:
- more sentences and words per paragraph;
- larger SD of sentence length and larger length changes between consecutive sentences;
- more sentences under 11 words and over 34 words;
- more question marks, colons, semicolons, parentheses, and dashes;
- more numbers and capitals (names, acronyms);
- more "however", "but", "although", "because", and "this".
ChatGPT uses more single quotes and more vague groups ("others", "researchers").

B3. Shaib et al. (2024), EMNLP. A syntactic template is a POS n-gram (n = 4-8) that repeats. The metrics are CR-POS (gzip
compression ratio of the POS stream), template rate, and templates per token, all available in the `diversity` pip package.
Chakrabarty et al. (2025, CHI) found that 15 of the top 50 LLM templates (n = 5-8) are rare in human seed text; they map to
cliche, redundant exposition, and poor sentence structure.

B4. Linguistic profiles in other studies:
- Herbold et al. (2023, arXiv 2304.14276): LLM essays use more nominalizations and deeper syntax; humans use more modal and epistemic
  markers.
- Munoz-Ortiz et al. (2024, Artificial Intelligence Review 57:265): human sentence lengths are more scattered, the vocabulary more
  varied, and constituents shorter.
- Miletic & Falk (2026, arXiv 2605.19936; 37k ACL papers from 2020-2024 plus 3k LLM-rewritten passages): LLM-edited text uses longer,
  more complex words (enhance over improve) and has lower lexical diversity. Twenty experts rated it more understandable and more
  exciting, but they disliked it.

B5. Paech et al. (2025, arXiv 2510.15061) profile over-representation as f_LLM(p)/f_human(p) for words, bigrams, and trigrams
(2,000 outputs per model against a wordfreq-plus-corpus baseline). "It's not X, it's Y" appears 6.3x more often than in human text
for some models, and the fingerprints cluster by model family. Sun et al. (2025, arXiv 2502.12150) identify which of five chat LLMs
wrote a text with 97.1% accuracy; shuffling the words barely lowers accuracy, so the word distribution carries most of the signal.

B6. Em dashes.
- Freeburg (2026, arXiv 2603.27006; single-author preprint) reports rates per 1k words: GPT-4.1 10.62, Claude Opus 4.6 9.09,
  DeepSeek V3 6.95, Gemini 2.5 Pro 3.53, Llama 0. Eight human essays average 3.23 (range 0.33-17.12). A "prose only" instruction cut
  Opus 4.6 to 0.19, but GPT-4.1 only to 9.10.
- Wikipedia: LLM em dashes are often spaced and appear where humans use commas, parentheses, or colons. Late-2026 models blocked
  from dashes over-use commas and periods instead, and that is a new tell.
- Our corpus: Claypool first-author 1.23 per 10k words, user 0.41, impostors 7.01. The user's en dashes are high (47/10k), almost
  surely numeric ranges in LaTeX `--`; dash rules must separate range dashes from clause dashes.

B7. "Signs of human writing" and false tells (Wikipedia).
- Human text keeps simple is/has phrases, plain verbs (used, not utilized), superlatives, qualifiers ("very", "perhaps",
  "tends to"), and wordy forms ("in order to", "the fact that").
- Perfect grammar, formal register, transition words on their own, and curly quotes are weak evidence.
- Generic checkers (write-good, Voices) delete exactly these "human" features. Claypool's rates: "in order to" 8.11, "very" 1.92,
  "perhaps" 1.72, "tend(s) to" 1.13.

### C. Expert taxonomies (span level)

C1. Wikipedia:Signs of AI writing (WikiProject AI Cleanup, read 2026-12-03). Categories and their "words to watch":
1. Undue emphasis on significance: "stands/serves as", "is a testament", "a crucial/pivotal/vital/key role/moment",
   "underscores/highlights its importance", "reflects broader", "setting the stage for", "evolving landscape", "indelible mark",
   "deeply rooted".
2. Puffery about notability and media coverage.
3. Superficial analysis in trailing -ing clauses: "highlighting/underscoring/emphasizing ...", "ensuring ...",
   "reflecting/symbolizing ...", "contributing to ...", "fostering ...", "valuable insights", "align/resonate with".
4. Vague connection: "associated with", "in connection with".
5. Vague attribution: "experts argue", "observers have cited", "several sources" when one is cited.
6. Formulaic "challenges and future prospects" endings: "Despite its ..., faces several challenges".
7. Density of AI vocabulary.
8. Copula avoidance: "serves as / stands as / marks / represents", "boasts / features / offers".
9. Negative parallelism: "not just X, but also Y"; "not X, but Y"; "no ..., no ..., just ..."; "Y rather than X".
10. Rule of three.
11. Formatting: Title Case headings, too much bold, "**Label:** text" lists, wrong heading levels, emoji, curly quotes.
12. Text addressed to the user ("I hope this helps", "Certainly!"), knowledge-cutoff disclaimers, placeholders.
13. Historical signs: promotional tone, section summaries ("In summary", "In conclusion", "Overall"), em dashes, and elegant
    variation caused by repetition penalties.

C2. Chakrabarty, Laban & Wu (2025), CHI. The LAMP corpus holds 1,057 LLM paragraphs with 8,035 edits by 18 writers. Seven edit
categories: cliche, unnecessary or redundant exposition, purple prose, poor sentence structure, lack of specificity, awkward word
choice, and tense inconsistency. Every edit is a span (insert, delete, or replace).

C3. Shaib, Chakrabarty, Garcia-Olano & Wallace (2025), COLM 2026 (arXiv 2509.19163). Their "slop" taxonomy covers information
utility (density, relevance), information quality (factuality, bias), and style quality (repetition, templatedness, coherence,
fluency, verbosity, word complexity, tone). Agreement on spans was moderate (pairwise span precision 0.64-0.80), but agreement on
whole-document "slop" labels was near zero (Cohen's kappa -0.12 to 0.11). Localized spans are reliable; global verdicts are not.

## DECISIONS for Project Clay

D1. Gate every tell by the authors' measured rates, not by "sounds like AI". `scripts/build_rules.py` builds the TELL rules from
    `analysis/llm_tells_validated.csv`: ban -> error, avoid -> warning, limit -> a per-1k cap at about three times the authors'
    rate, allow -> no rule. Module `skill/lexiclay/modules/10-avoid-tells.md` (rule 1 and the tables in sections 2-3) tells the writer
    to check the rate columns before deleting a word.

D2. Keep the words the authors really use. "In order to", "moreover", "insights" (alone), "robust" (technical sense), "perhaps"
    and "tends to" are allowed or capped, not banned: see `skill/lexiclay/modules/10-avoid-tells.md` (the `robust`, `moreover` and
    `insights` entries, and the hedging list) and the allow rows that `scripts/build_rules.py` skips. The pair "valuable insights"
    stays banned.

D3. Validate each rule for precision on genuine text. `scripts/build_rules.py` (`validate`, `main`) runs every rule over the
    authors' papers and over LLM texts, writes `validation/results/rules_validation.csv`, and demotes an error that fires on more
    than 15% of genuine papers to a warning. This is looser than the < 10% false-positive criterion R2 cites from Google, and it
    is the stated reason the em dash rule (`VOICE-PUNCT-001`) is a warning in `skill/lexiclay/modules/10-avoid-tells.md`
    (section 4.10).

D4. Use R2's syntactic and rhetorical tells as sentence-shape rules. `scripts/build_rules.py` holds TELL-SHAPE-001 to 008:
    "highlights/underscores" summaries, "not just X but Y" negative parallelism, restating frames, "whether it is X, Y or Z"
    lists, evaluative openers, "a crucial role", and "provides valuable insights". They are documented in
    `skill/lexiclay/modules/10-avoid-tells.md` (section 4). Participial analysis clauses and nominalizations are covered
    only as document-level profile habits there, not as a hit-by-hit rule.

D5. Fix a tell by rewriting around a fact, not by swapping a synonym. `skill/lexiclay/modules/10-avoid-tells.md` (rules 2 and 5)
    follows the synonym-cluster finding of Galpin et al.: replacing `utilize` with `employ` or `crucial` with `essential` keeps
    the signal, so each ban lists a plain replacement and the module warns against adding a different tell.

D6. Turn statistical deviations into advice the writer can act on. `evaluator/clayvaluator/habits.py` reports about 35 small word
    and punctuation habits (", so", "it", "that", "=", colons, numbers) in uses per 1,000 words against each author's 10th, 50th and
    90th percentile, with a "too many" and a "too few" action per habit. `evaluator/clayvaluator/attribute.py` adds sentence
    occlusion (the score change when one sentence is removed) and per-word contributions. The loop that uses them is in
    `skill/lexiclay/modules/11-revise.md` (sections 3 and 4). This follows the feedback finding that advice should be local, specific,
    and say what, why and how.

D7. Let later papers win where the style drifted. `evaluator/clayvaluator/habits.py` takes the advisor's reference from papers
    dated `RECENT_YEAR = 2018` on, and `skill/lexiclay/modules/11-revise.md` (the `habits` row of the report table) states it. R2's
    stricter point, that lexical exemptions must be anchored on pre-2023 text, was not adopted as a separate rule: the student's
    papers are all from 2023 or later, so the cut is applied to the advisor only.

D8. Guard against over-correction. R2 found that generic checkers delete the human features. `evaluator/clayvaluator/rules.py`
    and `scripts/build_rules.py` (`REGISTER`, `register_rule`) flag text that is too simple (short words, high Flesch score), and
    `skill/lexiclay/modules/10-avoid-tells.md` (rule 8) says that removing tells is not the same as simplifying.

D9. Not acted on. R2's proposed Vale-compatible `rules.yaml` superset, four severity levels, SARIF output and a versioned,
    re-measured tell lexicon were not built. `evaluator/clayvaluator/rules.py` uses its own schema with the Vale-style rule types
    (existence, substitution, occurrence, metric) plus a structure type, three severities (error, warning, info), and
    `python -m clayvaluator score` writes markdown, HTML and JSON. The reason is cost: the loop needs only the report that
    `skill/lexiclay/modules/11-revise.md` reads, and no tool re-measures the tell table over time.

## References

Tags: [web] = seen with a URL in the text; [disk] = a file in this repository; [unverified] = named in the text, not confirmed here.
- Kobak, Gonzalez-Marquez, Horvat & Lause (2025). Science Advances 11(27):eadt3813; arXiv 2406.07016; `results/excess_words.csv`. [unverified]
- Holzwarth, Gonzalez-Marquez & Kobak (2026). arXiv 2608.10715. [unverified]
- Liang, Izzo, Zhang et al. (2024). ICML, PMLR 235; arXiv 2403.07183. [unverified]
- Liang, Zhang, Wu et al. (2024). Mapping the increasing use of LLMs in scientific papers. arXiv 2404.01268. [unverified]
- Juzek & Ward (2025). COLING, pp. 6397-6411; arXiv 2412.11385; follow-up arXiv 2508.01930. [unverified]
- Galpin, Anderson & Juzek (2025). arXiv 2506.21817. [unverified]
- Gray (2024). arXiv 2403.16887. [unverified]
- Geng & Trotta (2024). arXiv 2404.08627; Geng & Trotta (2025). arXiv 2502.09606. [unverified]
- Wikipedia, WikiProject AI Cleanup: "Signs of AI writing" and the "signs of human writing" notes (read 2026-12-03). [unverified]
- Russell, Karpinska & Iyyer (2025). ACL. [unverified]
- Reinhart et al. (2025). PNAS 122(8):e2422455122. [unverified]
- Desaire et al. (2023). Cell Reports Physical Science 4(6). [unverified]
- Shaib et al. (2024). EMNLP. [unverified]
- Chakrabarty, Laban & Wu (2025). CHI (LAMP corpus). [unverified]
- Herbold et al. (2023). arXiv 2304.14276. [unverified]
- Munoz-Ortiz et al. (2024). Artificial Intelligence Review 57:265. [unverified]
- Miletic & Falk (2026). arXiv 2605.19936. [unverified]
- Paech et al. (2025). arXiv 2510.15061. [unverified]
- Sun et al. (2025). arXiv 2502.12150. [unverified]
- Freeburg (2026). arXiv 2603.27006. [unverified]
- Shaib, Chakrabarty, Garcia-Olano & Wallace (2025). arXiv 2509.19163. [unverified]
- Vale (prose linter, including the native LaTeX support of v3.29), proselint (lintscore), and write-good README. [unverified]
- Shute (2008); Hattie & Timperley (2007); Fleckenstein et al. (2023). Feedback literature. [unverified]
- `evaluator/clayvaluator/lexicons.py`, the lexicon that maps moreover->also. [disk]
- Local corpus scripts `tell_rates.py` and `tell_by_year.py` (run on the corpus; not in this repository). [unverified]
