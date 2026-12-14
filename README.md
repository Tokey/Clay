# Clay

Clay is a toolkit for writing research papers in the style of two specific authors. The first is Tokey, a games and quality-of-experience (QoE) PhD student at WPI, whose first-author papers define the main voice. The second is Mark Claypool, their advisor, together with the papers of his lab, which he edits. Clay has three modules. LexiClay is a skill for LLM agents that covers the whole paper, including the study design, the statistical analysis, the figures, the structure and the voice. ClayValuator is a stylometric evaluator that scores the similarity of a text to both authors and reports where a revision is needed. ClayMark marks the passages of a PDF that deviate from the authors' style and suggests replacements.

The evaluation favors the student, with a weight of 0.6 for the student's voice and 0.4 for the advisor's. The target is a calibrated similarity of at least 95% for the blend and at least 90% for each author, as judged by a sealed model that the writing loop never sees. To test the complete pipeline, we wrote a full paper of approximately 5,000 words with the skill from real study data and revised the paper with the evaluator. For the final text, the sealed model provides 0.969 for the student, 0.936 for the advisor and 0.956 for the blend, thus all three bars are met. This is the second sealed read: at the first read, one round earlier, the blend was 0.940 and missed the bar of 0.95 by 0.010. In a second test, agents rebuilt one of the student's published papers from its study notes alone, with both models retrained without that paper. At its single sealed read, the rebuild scores 0.991 for the student, 0.970 for the advisor and 0.983 for the blend, while the original paper scores 0.773 for the blend on the same model. The [project log](docs/PROJECT_LOG.md) records all steps and decisions, [How AI was used to build Clay](docs/AI_Collaboration/README.md) describes the prompts, the agents and the cost, and [`docs/index.html`](docs/index.html) provides an illustrated overview.

## Status

All parts of Clay were completed on 2026-12-14. Table 1 shows the parts and their state.

Table 1. Parts of the project and their state on 2026-12-14.

| Part | Done | State |
|---|---|---|
| Corpus | 100% | 546 documents in 482 distinct works, with 506 documents usable after parsing |
| Research | 100% | 4 reports, each with its decisions and references |
| Deep read | 100% | All 159 distinct works by both authors read in four tiers |
| Evaluator (ClayValuator) | 100% | Dev and sealed models retrained after the format-parity fix, the dev model also with 8 hard negatives. Attribution, word-habit and gap commands, and validation plots in `validation/plots/`. |
| Skill (LexiClay) | 100% | The router, 11 modules, 25 exemplar files (one of them holds 24 contrastive pairs), 121 rules, templates and scripts |
| PDF marker (ClayMark) | 100% | Marks and renders a PDF. Tested on two papers, by a fresh agent and by 11 tests that need no model. |
| Module tests | 100% | T01, T03-T06, T08-T10 run and graded. Each test meets its bar (see [Module Tests](#8-module-tests)). |
| End-to-end test paper | 100% | Written and revised in 3 rounds. All bars met on the sealed model for the final text (blend 0.956), at the second sealed read. Kept private until the study is published. |
| Held-out rebuild | 100% | A published paper rebuilt from its study notes and revised in 3 rounds. All bars met at the single sealed read of held-out models (blend 0.983). See [`tests/rebuild/`](tests/rebuild/README.md). |
| Docs | 100% | This README, the project log, the page on AI use and the illustrated overview |

## Pipeline

Figure 1 depicts the pipeline. In the upper path, the corpus is read and measured, the measurements feed the skill and the evaluator, and each draft is revised with the dev model. The sealed model provides the final evaluation and is read once. The lower path starts from an existing PDF and produces a marked copy with suggested replacements.

```mermaid
flowchart LR
    A["Corpus"] --> B["Deep read and features"]
    B --> C["LexiClay (skill)"]
    B --> D["ClayValuator (dev and sealed models)"]
    C --> E["Draft"]
    E --> F["Revise loop on the dev model"]
    D --> F
    F -->|"next round"| E
    F --> G["Sealed read, once"]
    P["Paper as PDF"] --> M["ClayMark"]
    D --> M
    M --> Q["Marked PDF with suggestions"]
```

Figure 1. The Clay pipeline. The upper path writes and revises a paper, and the lower path marks an existing PDF.

## Contents

Table 2 shows the location of the parts in the repository. Papers written with the skill are kept outside the repository, in a sibling folder, and are not published.

Table 2. Contents of the repository.

| Path | What it holds |
|---|---|
| `skill/lexiclay/` | LexiClay, the paper-writer skill, with `SKILL.md`, `modules/`, `exemplars/`, `rules/`, `templates/` and `scripts/` |
| `evaluator/clayvaluator/` | ClayValuator, the evaluator package (`python -m clayvaluator ...`), 4,609 lines of Python |
| `evaluator/models/` | Trained models. `clayvaluator_dev.joblib` is the dev model used while writing, and `clayvaluator_sealed.joblib` is the sealed final judge. The JSON files hold the profile statistics, lexical lists and advice calibration. `copyguard.npz` is a hashed index of 7-word sequences. |
| `marker/claymark/` | ClayMark, the PDF marker (`python -m claymark ...`), 847 lines of Python, with its own [README](marker/README.md) |
| `analysis/anatomy/` | A full anatomy file for 82 works and a voice file for each work in `voice/` (159 files). Also compilations by section (`by_section/`), 2,017 categorized quotes (`phrases.json`) and a table of 330 figures and tables (`figures_table.csv`). |
| `analysis/digests/` | Move maps of the papers (`moves_*.md`), structure statistics, figure summary |
| `analysis/features/` | About 230 interpretable style features per document, per 500-word chunk and per section |
| `analysis/llm_tells_validated.csv` | 86 candidate LLM "tells", measured in the authors' papers and in other researchers' papers, with a verdict (ban / avoid / limit / allow) |
| `research/` | Four research reports written before development (R1 evaluator methods, R2 LLM tells and feedback, R3 paper-writer architecture, R4 figures and Claypool's own rules plus the venue template) |
| `scripts/` | Corpus download and build, parsing, digests, briefs for LLM negatives, rule building, embedding, input bundles for the module writers (`make_module_inputs.py`), quote verification (`verify_quotes.py`) |
| `validation/` | Results (metrics, per-document and per-chunk scores, calibration, rule validation, self-tests, the rebuild summary `rebuild_heldout.json`), validation plots (`plots/`) and the plan for LLM negatives, with the briefs |
| `tests/` | LexiClay module tests, with the bundle builder, inputs, agent outputs and graders (see [`tests/README.md`](tests/README.md)), and the held-out rebuild test in `tests/rebuild/` |
| `workflows/` | The multi-agent workflow scripts (see [`workflows/README.md`](workflows/README.md)) |
| `docs/PROJECT_LOG.md` | Chronological log of the work, with numbers and decisions |
| `docs/AI_Collaboration/` | [How AI was used to build Clay](docs/AI_Collaboration/README.md), with the sessions, developer prompts, workflow runs and cost rules |
| `docs/index.html` | An illustrated overview of the project, with a second view on how AI was used ([rendered page](https://htmlpreview.github.io/?https://github.com/Tokey/Clay/blob/main/docs/index.html)) |

## 1. Corpus

The corpus contains the papers of both authors and the papers used for comparison. Table 3 shows the five groups of documents. The index lists 546 documents in 482 distinct works, of which 506 documents are usable after parsing. The papers by other researchers provide the human negatives (the "impostors").

Table 3. Documents in the corpus by group.

| Group | Documents | Usable | Notes |
|---|---|---|---|
| Student, first author (`tokey_first`) | 19 | 19 | About 10 distinct works (conference, journal and thesis versions) |
| Student, co-author (`tokey_coauthor`) | 5 | 4 | Scored but not part of the student profile |
| Claypool, first author (`claypool_first`) | 64 | 46 | Downloaded from his publication page |
| Claypool's lab (`claypool_lab`) | 172 | 151 | Student-first papers that he co-wrote and edited |
| Other researchers (`impostor`) | 286 | 286 | 260 topic-matched arXiv papers and 26 related-work papers |

Different versions of a work (technical report, conference paper and journal paper) are linked into a single work ID by text overlap. Text extraction is done per section, with de-hyphenation, heading detection and caption separation. Advisor papers published before 2005 are excluded from the profiles. Due to publisher copyright, the PDFs and the full texts are not in the repository, but the scripts in `scripts/` can rebuild them.

The corpus also includes negatives written by LLMs under two conditions. A generic draft is written as the model normally would, while an imitation draft is written by a model instructed to imitate the authors. Each draft is matched in topic and content to a study by the authors and inherits the work family of that study for cross-validation. The sealed model was trained with more LLM families than the dev model (12 imitation families compared with 7).

## 2. Research

Four research reports were written before development, and their decisions determined the design of the evaluator and the skill. R1 examines evaluator methods (449 lines, decisions D1-D15), including Burrows' and Cosine Delta, General Imposters, topic masking, frozen style embeddings, cross-validation by work family, calibration, and the separation into a dev model and a sealed model. R2 examines what makes text read as machine-written and how findings can become edits. R3 surveys LLM paper-writing pipelines and defines the architecture, with a single skill divided into modules and module tests in addition to a full-paper test. R4 examines figures, including Claypool's own one-pagers on graphs, tables and wording, measurements of the figures in the corpus, and the ACM template rules. All four reports end with their decisions (R1: D1-D15, R2: D1-D9, R3: D1-D5, R4: D1-D10) and their references, and R3 notes with "As built" where the build differs from its plan.

## 3. Deep Read

Agents closely read all 159 distinct works by both authors. The works were divided into four tiers according to how much a paper should count as evidence, and the strongest model was assigned to the papers with the highest importance. Table 4 shows the tiers. Where the authors' style changed over time, the later papers have priority.

Table 4. Tiers of the deep read.

| Tier | Works | Model | Effort | Input |
|---|---|---|---|---|
| 1 | The student's first-author papers | Fable | high | Full text and 4 figures |
| 2 | Papers from 2022 on | Sonnet | high | 2 figures |
| 3 | 2015 to 2021 | Sonnet | medium | No figures |
| 4 | Before 2015 | Haiku | medium | Voice notes only |

The deep read produced a voice file for each work (159 files in `analysis/anatomy/voice/`) and a full anatomy file for 82 works. An anatomy file describes the study type, the move map of each paragraph, signature phrasing, figures and tables, conventions for numbers and statistics, and 12 rules for an imitator. Our tiered run required 154 agents, 12.1 million subagent tokens and 32.7 minutes, with no failures. An earlier attempt with a single model at maximum effort for all 159 works died at the usage limit with only 3 works completed.

The summaries were then tallied by era (8 cheap agents) and compared with the skill (1 agent), and each proposed change was checked against the notes (2 agents). The tally gave 266 recurring habits. The skill already stated 34 of the habits that were checked, and 15 changes were proposed; the check kept 5, corrected 5 and dropped 5. One agent then applied the 10 surviving changes to the modules, and a second agent reviewed the diff.

## 4. ClayValuator

### 4.1 Method

ClayValuator is a stylometric evaluator. The text is divided into chunks of approximately 500 words, and each chunk receives 12 component scores. The components are Burrows' delta, function words, character n-grams, a variant with content words masked, part-of-speech patterns, typography, a general-impostors score, two linear classifiers on character n-grams, two sentence-embedding scores and a classifier on embeddings. A non-negative stacker combines the components into a single probability per author profile. The profiles are `tokey` (student), `claypool` (advisor and lab) and `claypool_first` (advisor first-author). The blend is 0.6 × student + 0.4 × advisor, and the document score is the mean chunk probability.

The dev model is used during writing and revision, while the sealed model provides the final evaluation. A copy guard of hashed 7-word sequences flags text copied from the authors' own papers, preventing a draft from passing by copying. The evaluation report contains the document and section scores, a register table, rule findings, a word-habit table and a prioritized list of actions.

Three commands were added on 2026-12-14. The `attribute` command identifies the sentences and words that lower the score of a chunk, using sentence occlusion and per-word contributions of the character n-gram classifiers. The `habits` command reports the rates per 1,000 words of approximately 35 small word habits (e.g., ", so", "it", "we", colons and numbers in running text). Each rate is compared with the 10th to 90th percentile range of the student's first-author papers and of the advisor and lab papers from 2018 on. The `gap` command reports the dev score minus the sealed score for the same texts.

### 4.2 Validation

Table 5 shows the validation results for both models, using 5-fold cross-validation grouped by work family. Works that share text across versions or series are held out together, and no paper is evaluated by a model trained on its sibling. Both models separate the authors' papers from other researchers' papers with a blend AUC of 1.00, and from generic LLM drafts with an AUC of 0.99 or above. LLM imitation drafts are the most difficult condition. The dev model was retrained on 2026-12-14 with 8 hard negatives: drafts that Sonnet wrote with the skill itself for 8 of the authors' studies, and that the previous dev model scored at 0.85 to 0.99 for the author they imitate. The hard negatives raised the blend AUC against imitation drafts from 0.763 to 0.855, while the AUC for genuine papers changed little (0.994 to 0.992). Out of fold, the hard negatives still score 0.65 to 0.99 for the author they imitate, so a draft written with the skill is difficult to tell from the authors on style alone. The sealed model was not given the hard negatives. In addition, the advisor profile only weakly separates the advisor's papers from the student's first-author papers (AUC 0.69), as both authors write alike.

Table 5. Validation of the 2026-12-14 models, held out by work family. The EER of the retrained dev model includes the hard negatives.

| Model | Student doc AUC | Advisor doc AUC | Blend doc AUC | Blend EER | Blend AUC vs. LLM imitation drafts |
|---|---|---|---|---|---|
| Dev, before the hard negatives | 0.992 | 0.983 | 0.994 | 0.012 | 0.763 |
| Dev, with 8 hard negatives | 0.990 | 0.979 | 0.992 | 0.044 | 0.855 |
| Sealed | 0.991 | 0.983 | 0.994 | 0.042 | 0.867 |

Four validation plots are in `validation/plots/` (PDF and PNG, made by `scripts/plot_validation.py`): ROC curves by negative class, score distributions by group, a reliability diagram, and AUC versus text length. On the sealed model, the AUC for each author is 0.99 to 1.00 against other researchers, 0.97 against generic LLM drafts and 0.86 against imitation drafts. The AUC remains between 0.98 and 0.99 from 1 to 8 chunks (500 to 4,000 words), and thus a single section is ranked nearly as well as a whole paper. The reliability diagram shows that a score is a ranking and not a frequency. The expected calibration error is low (0.04 to 0.05), but chunks with a dev student score of about 0.86 came from the student in only 16% of cases, as genuine student chunks are rare among all the chunks. For this reason, the report gives each score together with its percentile among the authors' own papers.

### 4.3 Format Parity

The genuine papers reach the evaluator as PDFs, while drafts and LLM negatives arrive as LaTeX or Markdown. The two formats differed in ways unrelated to writing style, and the model had learned these differences. We identified four differences:

- The genuine papers have 49 curly quotes and apostrophes per 100,000 characters, while the LLM drafts have 0. A feature that counted curly quotes was in the model.
- In LaTeX input, a `\ref` became the token `REF` and an inline formula became `MATH`, giving 47 and 58 tokens per 10,000 words in a draft and 0 in all training groups.
- In PDFs, a paragraph that opens "Figure 3 shows ..." was dropped as if the paragraph were a caption.
- A review manuscript with line numbers produced a separate text block per line, and half of the paper was lost (2,470 of about 4,900 words).

Typography is now normalized before feature extraction (curly quotes, primes, dashes and minus signs are mapped one for one to ASCII), and the curly-quote feature is excluded. LaTeX references, citations and inline math are rendered as they appear in a PDF, single-line blocks are merged back into paragraphs, and a paragraph that opens "Figure 3 shows ..." is treated as body text. All 506 documents were parsed again, 1,122 files were embedded again and both models were retrained. After the correction, the LaTeX and the PDF versions of the same paper produce nearly the same word sequence (similarity 0.984) and nearly identical scores (blend 0.937 and 0.935).

The differences were discovered through a measurement that appeared incorrect. A count of possessives suggested the authors never use them, but the count had considered only straight apostrophes. With curly apostrophes included, all authors use 1.8 to 2.8 possessives per 1,000 words.

### 4.4 Dev Versus Sealed

The dev model is more lenient than the sealed model. For 10 test outputs of the skill, the difference between the dev score and the sealed score averages +0.047 for the student, +0.112 for the advisor and +0.073 for the blend. The difference is small when the dev advisor score is at least 0.94 (+0.016) but large for mid-range text (0.12 to 0.24). The revision loop therefore requires a dev advisor score of at least 0.96 for each section. After the dev model was retrained with the hard negatives, the difference for the same 10 texts was halved, to +0.024 for the student, +0.054 for the advisor and +0.036 for the blend, with the sealed scores unchanged.

## 5. LexiClay

LexiClay is a skill for LLM agents that writes the whole paper. `SKILL.md` is the router and contains seven hard rules that are always active, the eight stages (intake, frame, analyze, figures, draft, build, check and revise) with the module required at each stage, and the defaults (CHI PLAY, student voice and a concise full paper). The router refers to 11 module files (numbered 01 and 03 to 12, since the study-type and study-design modules became one file) with a total of 10,950 lines, and an agent reads a module only when the corresponding stage runs. Table 6 shows the modules.

Table 6. Modules of the skill.

| Module | Holds |
|---|---|
| 01 study design | Study types, the thinking process and a recipe per type, design-rationale sentences, protocol reporting, 5 worked examples |
| 03 analysis and statistics | The analysis pipeline, the `results.json` contract, exact reporting formats, the result-paragraph build, significance wording |
| 04 figures and tables | Chart decision table, figure plan, student and advisor looks with clayplot recipes, captions, tables, Claypool's graph checklist |
| 05 structure | Section sequence per paper type, budgets, move maps with templates, the roadmap paragraph, the `plan.yaml` outline |
| 06 voice | Measured sentence-level targets with bands, openers, connectives, punctuation, numbers and units, lexicon |
| 07 phrasebank | Verbatim phrases by move and author, with slot templates by section |
| 08 related work | Grouping, paragraph and sentence anatomy, positioning, citation mechanics, bibliography discipline |
| 09 LaTeX and venues | ACM and IEEE classes, CHI PLAY rules, the anonymous review copy, the build |
| 10 avoid tells | Words, phrases and sentence shapes the authors do not use, with their replacements, and which ones matter |
| 11 revise | The ClayValuator loop, with reading the report, a single priority level per round, and keeping a revision only if the score rises |
| 12 mark a PDF | ClayMark, with marking where a given PDF departs from the authors, writing the suggested rewrites and rendering the marked PDF |

The skill writes in the authors' voice from the first draft. Each section is seeded with genuine paragraphs with the same moves, taken from 24 exemplar files. The exemplars for a section type include a file for the student, a file for the advisor, and a `both_<section>.md` file with passages that score high for both authors. A 25th file, `exemplars/contrastive_pairs.md`, places a generic LLM draft next to a genuine paragraph with the same facts for 24 paragraphs (three per section type), with notes on what changed. Together, the 24 generic drafts score 0.935 for the student but 0.328 for the advisor on the dev model, and thus the blend separates them from the authors. The 121 machine-checked rules in `rules/rules.yaml` are derived from the validated tells table and from measured conventions (e.g., "f/s" for frame rate, "p < 0.05" with the leading zero, no contractions, no second person and no em dashes). An error-level rule that fires on more than 15% of genuine papers is demoted to a warning. Two rules were added on 2026-12-14. NUM-YVAL-001 flags a results sentence that steps through y-values ("from 80% at 0 ms to 60% at 225 ms"), since the authors name the x-axis breakpoints and leave the y-values to the figure. VOICE-FUT-001 flags "Our future work is to", a lab form from 2020 to 2024 that no paper from 2025 or 2026 uses.

Five scripts support the stages:

- `check_paper.py` checks a draft before any style scoring, including numbers compared with `results.json` and `facts.md`, citations compared with the `.bib`, figure and table references, placeholders, and the anonymity of the review copy.
- `check_revision.py` compares all numbers, citation keys and labels of a revised section with the original.
- `revise_bundle.py` builds the revision input files, with a separate file per section.
- `build_pdf.py` runs the Tectonic build and packs an Overleaf zip.
- `clayplot.py` is a matplotlib helper that reproduces the figures of both authors (a student look and an advisor look).

The templates contain `plan.yaml` (a paragraph-level outline), `results.schema.json` (the contract for all numbers in the text) and the CHI PLAY `acmart` template.

## 6. ClayMark

ClayMark is the third module, added on 2026-12-14. The marker identifies the passages of a PDF that deviate from the authors' style, writes the marks onto a copy of the PDF and appends report pages with suggested replacements. The `mark` command scores the PDF and places the marks (approximately 25 seconds for a 20-page paper), the skill (module 12) writes the suggestions, and the `render` command produces the final PDF. An unpublished paper remains on the user's machine, as the marker makes no network calls.

The marker places six kinds of marks, each with an identifier in the right margin:

- Sentences that lower the chunk score receive a highlight, colored by the author whose score they hurt (`S12`).
- Words inside those sentences receive a squiggly underline (`S12w`).
- Rule findings receive an underline (`R3`).
- Paragraphs receive a line in the margin (`P4`).
- Sections receive a note icon (`X-results`).
- Figures and tables receive a dashed box (`F2`, `T1`).

A sentence is marked for an author only if its removal raises that author's log-odds for the chunk by more than 0.40, and at most 30% of the sentences in a section are marked. A chunk that scores 0.95 or above for an author receives no marks for that author. For each figure, the marker locates the caption and the figure region, and checks the caption length, the smallest label size (6 pt minimum), the label count and the share of raster content. A table caption is placed above the table, and the table's horizontal rules indicate where the table ends. The marker follows rules of the same width downward from the caption, so that the text in a table is not marked as prose, and a figure under a table ends at the table. `marker/README.md` documents the marks, the thresholds, the outputs and the format of the suggestions, and `marker/tests/` holds 4 smoke tests and 7 tests of the selection logic, none of which require a model.

Table 7 shows the marks placed in four runs. For the private test paper, the sentence marks decreased from 37 before revision to 14 after revision round 1, and only 1 mark in the first run could not be placed. With the dev model used in the revision, the final text had 3 sentence marks. The last run marks the final text again with the retrained dev model and places 4 sentence marks; its single rule mark is a 49-word sentence, and no sentence or rule mark falls inside a table. For a published two-column lab paper, all marks were placed on the correct lines. In an acceptance test, a fresh agent followed module 12 alone, wrote suggestions and rendered the final PDF. The agent reported 12 problems with the procedure, all of which were corrected.

Table 7. Marks placed by ClayMark.

| Paper | Sentence | Word | Rule | Paragraph | Section | Figure | Table |
|---|---|---|---|---|---|---|---|
| Private test paper, before revision | 37 | 47 | 4 | 7 | 7 | 7 | 3 |
| Private test paper, after revision round 1 | 14 | 14 | 2 | 3 | 3 | | |
| Published two-column lab paper | 16 | 36 | 25 | 1 | 5 | 5 | 3 |
| Private test paper, final text, retrained dev model | 4 | 7 | 1 | 0 | 1 | 7 | 3 |

## 7. End-to-End Test

### 7.1 The Private Test Paper

To evaluate the complete pipeline, a full paper (8 sections, 7 figures and 3 tables) was written with LexiClay from real study data and revised with the evaluator. The paper is an unpublished user study written for CHI PLAY and is kept outside the repository. Table 8 shows the scores of the whole paper after each step.

Table 8. Scores of the private test paper.

| Text | Model | Student | Advisor | Blend |
|---|---|---|---|---|
| First complete draft | sealed | 0.976 | 0.749 | 0.885 |
| First complete draft | dev | 0.987 | 0.862 | 0.937 |
| After revision round 1 | dev | 0.980 | 0.939 | 0.964 |
| After round 2 | dev | 0.971 | 0.963 | 0.968 |
| After round 2 | sealed (first read) | 0.945 | 0.933 | 0.940 |
| After round 3 (final text) | dev | 0.982 | 0.962 | 0.974 |
| After round 3 (final text) | sealed (second read) | 0.969 | 0.936 | 0.956 |

Both author bars were met at the first sealed read, with 0.945 for the student and 0.933 for the advisor compared with a requirement of at least 0.90, while the blend bar of at least 0.95 was missed by 0.010. The final text (round 3) was then selected with the dev model only. Since the rule permits one sealed read, the developer approved a second read for the final text, which provides 0.969 for the student, 0.936 for the advisor and 0.956 for the blend. All three bars are thus met, and no 500-word chunk of the final text is under 0.86 for either author on the sealed model. The copy guard found no copying, and the mechanical paper check reported 0 errors and 0 warnings.

The revision required three rounds. Round 1 had 8 section writers (Fable), each followed by a claim checker (Sonnet) that compared all numbers and claims with the original, and 7 of 8 sections were accepted. The discussion was rejected because the student score fell under 0.90. Round 2 had 4 writers and 4 checkers for the 4 weakest sections. The methodology was accepted, while the results section lost student voice (0.946 to 0.847) and gained advisor voice (0.899 to 0.950). Round 3 required no model tokens. A script scored 33 mixes of round 1 and round 2 paragraphs of the results section with the dev model. The best mix raised the lowest student chunk from 0.89 to 0.96 with the advisor score unchanged.

The word-habit table identified several small habits outside the authors' ranges in the first draft, such as ", so" at 3.1 per 1,000 words (0 to 0.4 for the authors). After round 1, only the number load remained outside the ranges of both authors.

### 7.2 A Held-Out Published Paper

The private test paper has no published text to compare with. As a second test, agents rebuilt one of the student's published papers, an FDG 2026 user study of frametime spikes in a 2D platformer game, from its study notes alone. Both models were first retrained without the paper and the LLM drafts written from it (`dev_ho` and `sealed_ho`). An agent wrote the study notes from the paper (66 notes and 54 values), and four writers (Fable) wrote the paper from the notes and the skill, each followed by a claim checker (Sonnet). The writers never saw the paper, and the lines of the skill that quote it were removed from their bundles. The revision then followed module 11 on the held-out dev model for three rounds, and the held-out sealed model was read once. [`tests/rebuild/`](tests/rebuild/README.md) describes the protocol and the scripts. Table 9 shows the scores.

Table 9. Scores of the rebuilt paper and of the original.

| Text | Model | Student | Advisor | Blend |
|---|---|---|---|---|
| First complete draft | dev_ho | 0.988 | 0.952 | 0.974 |
| After round 3 (final text) | dev_ho | 0.992 | 0.973 | 0.985 |
| Final text, single read | sealed_ho | 0.991 | 0.970 | 0.983 |
| The original paper | sealed_ho | 0.887 | 0.601 | 0.773 |

The first draft was already above all three bars on the dev model, and the final text meets them at the single sealed read, with no 500-word chunk under 0.94 for either author. The dev and sealed scores of the final text differ by 0.003 or less. Of the rebuild's 7-word sequences, 1.5% appear in the original, and the longest shared run (15 words) comes from a slot template of the skill. The original paper scores lower than the rebuild, at the 20th percentile of the authors' papers for the blend. The copy guard ignores 19 of its sentences that repeat the student's earlier papers word for word, and a text revised against the dev model moves toward the center of the measured profile, while a real paper varies around that center. A score therefore measures closeness to the profile, not authorship.

Two leaks were found during the test. The bundles of the first writers held about 6 lines from the paper that did not name it (4 slot templates and 2 quoted sentences), and the bundle of one round-1 revision held 3 paragraphs of the paper's own discussion. That revision was discarded, and later bundles were filtered by 7-word overlap with the paper instead of by keywords. In addition, the skill's measured targets and exemplars include the paper, since only the models were retrained without it. The test used 3 workflow runs with 24 agents and 1.89 million subagent tokens.

## 8. Module Tests

Each module test provides a fresh agent (Sonnet, medium effort) with a single bundle of at most 90 KB that contains the router, the module under test and the test inputs. Grading is done outside the agent, by script, by ClayValuator or by a separate grading agent, and all bars were set before the runs. Table 10 shows the tests and their results.

Table 10. Module tests of the skill.

| Test | Module | What was checked | Result |
|---|---|---|---|
| T01 | 01 study design | Framing of a published lab study (MMSys 2023) from its facts alone, graded against the paper (9 elements, 1-5) | Mean 4.0, then 4.4 after fixes; 6 of 9 elements at 5 |
| T03 | 03 analysis | Synthetic dataset to analysis script, `results.json` and a Results section; independent recompute | Reproducible, schema-valid, 0 `check_paper` errors; every statistic matches the recompute (182-228 numbers) |
| T04 | 04 figures | Three figures with `clayplot`, inspected as rendered PNGs | Student look throughout; found the R² rounding bug |
| T05 | 05 structure | `plan.yaml` from the same facts | Every section inside the student 10th-90th band; 4,600 words, 9 figures, 3 tables |
| T06 | 06 voice | Restyle 4 generic LLM passages; ClayValuator, dev and sealed | Module 06 alone: 0-1 of 4 passages in the genuine band on the sealed model. With exemplars and the module 11 loop (T06c): 3 of 4, mean sealed blend 0.22 to 0.61, no rule errors |
| T08 | 08 related work | Related Work from 12 real `.bib` entries with abstracts | Citations clean; sealed blend 0.97 (83rd percentile) |
| T09 | 09 LaTeX | Template build and anonymity, inline | Builds in 12 s; planted author hidden in the PDF and caught in the source |
| T10 | 10 avoid tells | Discussion, Limitations, Conclusion | No avoid-tells rule fires; sealed blend 0.96 (83rd percentile) |

The tests led to changes in four parts of the skill:

- Module 03 gained rules on no invented causes for exclusions or patterns, logged latency minus the base, a single test package per measure, and formats for η²p, minus signs, alpha and tables.
- Module 06 gained a function-word budget, a contrast-word cap, short-text counts, a rule to measure and not estimate, and the tense of Results without figures.
- Modules 01, 04, 05, 08 and 11 were revised, and the router gained a note on restyling existing text (exemplars first, then the dev-model loop).
- Two script errors were corrected, a false "section has no text" warning in `check_paper.py` and `clayplot.fit_line` printing R² = 0.998 as 1.00.

The module tests do not evaluate whole papers, which is the purpose of the end-to-end test. In addition, the voice result holds for only one author at a time. A restyled Discussion about an advisor-lab study (T06 p4) reached the advisor band but not the student band.

## 9. Cost Control

A single developer directs the project, and a lead agent (Claude Code) starts subagents through the workflow scripts in `workflows/`. In total, 40 workflow runs consumed 30,605,994 subagent tokens. The cost rules were established in two steps.

The first step was on 2026-12-04, after a run of five module-writing agents consumed approximately 1.24M tokens and reached the 5-hour usage limit with none of the five modules finished. Since then, each `agent()` call names its model and effort, each agent reads a single input bundle, and at most 5 agents run at a time after a 1-agent pilot. Module writing moved from Opus to Sonnet at medium effort, reducing consumption from approximately 248,000 to approximately 104,000 tokens per writer agent.

The second step was on 2026-12-14, after two fan-outs at maximum effort died at the 5-hour usage limit with almost no completed work (2.10 million tokens). The additional rules are as follows:

- Mechanical checks are Python scripts. The revision check, the paper check, the quote check and the mix search require no model tokens.
- The most difficult writing is assigned to Fable at high effort, not maximum effort.
- Mid-level work is assigned to Sonnet, and old papers and extraction to Haiku.
- An input bundle is approximately 45 KB, and an agent makes at most 2 scoring runs.

With these rules, the tiered deep read required approximately 79,000 tokens per work. [How AI was used to build Clay](docs/AI_Collaboration/README.md) lists the sessions, the developer prompts and the workflow runs.

## 10. Using Clay

The evaluator and the marker run locally as Python packages, and the skill is used by pointing an agent at `skill/lexiclay/SKILL.md`. The installation is as follows:

```bash
python -m venv .venv && .venv/Scripts/pip install -r evaluator/requirements.txt   # or: uv pip install -r ...
python -m spacy download en_core_web_sm
```

From the evaluator folder, a paper (`.tex`, `.pdf`, `.md` or `.txt`) can be scored, attributed and compared with the authors' word habits:

```bash
cd evaluator
python -m clayvaluator score paper/main.tex --root .. --model dev --md report.md
python -m clayvaluator attribute paper/main.tex --root .. --model dev --md attr.md
python -m clayvaluator habits --root ..
python -m clayvaluator gap draft1.tex draft2.tex --root .. --csv gap.csv
```

From the marker folder, a PDF can be marked and rendered, with the suggestions written by the skill (module 12) between the two commands:

```bash
cd ../marker
python -m claymark mark paper.pdf --out out
python -m claymark render paper.pdf out
```

The option `--exclude <doc_id>` removes a corpus paper from the copy guard and the percentiles. The training and profile commands require the local corpus (see Section 11):

```bash
python -m clayvaluator.train --root .. --extra validation/generated/dev --tag dev                                   # dev model: the writing loop
python -m clayvaluator.train --root .. --extra validation/generated/dev validation/generated/sealed --tag sealed     # sealed model: final judge only
python -m clayvaluator.profiles --root .. --extra validation/generated/dev       # advice uses dev drafts only
python -m clayvaluator.lexical --root .. --extra validation/generated/dev
python -m clayvaluator.calibrate --root .. --extra validation/generated/dev
python ../scripts/build_rules.py ..
```

## 11. Not in This Repository

Some material is excluded from the repository due to copyright, size or privacy. Table 11 shows the excluded material and the scripts that can rebuild it. The superseded first model and local tools are also excluded. The quoted excerpts in `skill/` and `analysis/` come from the authors' published papers, and their copyright stays with the authors and publishers.

Table 11. Material that is not in the repository.

| Left out | Why | How to rebuild |
|---|---|---|
| Paper PDFs and extracted full texts (`corpus/*`, `analysis/papers_txt/`), 1.7 GB | Size; publisher copyright | Claypool's papers: `scripts/download_claypool.py` (from his public publication page). Other researchers' papers: `scripts/download_impostors.py`. Your own PDFs go in `corpus/tokey/`. Then run `build_corpus.py` and `parse_corpus.py`. |
| Figures cropped from the papers (`analysis/figures/`) | Copyright | `scripts/extract_figures.py` |
| Text embeddings (`corpus/emb/`) | Derived and large | `scripts/embed_corpus.py` |
| LLM-written negative drafts (`validation/generated/`) | Machine-written texts about real studies; not meant to circulate | Regenerate with `workflows/llm-negatives.js` from `validation/briefs/` |
| The private test paper, its data and its fact sheet | Unpublished study | Added after publication |

## 12. Limitations

The evaluator measures writing habits, and a high score has a limited interpretation. A similarity of 95% indicates that the text matches the measured habits of both authors, but a reader may still notice a difference. LLM imitation drafts remain the most difficult condition for both models. The advisor profile also has difficulty separating the advisor's papers from the student's first-author papers. In addition, the dev model is more lenient than the sealed model, particularly for the advisor, and a dev score can overestimate the final score.

A limitation of our end-to-end test is that the result depends on a single paper and on two sealed reads. The blend bar was missed by 0.010 at the first read and met at the second (0.956, with a 90% interval from 0.944 to 0.968), and a second read makes the sealed score slightly less independent, although the text between the reads was selected with the dev model only. The score of a section in isolation also differs from the score of the same section inside the paper, because chunks cross section borders. In the discussion section, two revision attempts moved the scores of the authors in opposite directions, and the original text was kept. Advice to write in plain words was also unsuccessful, since the resulting draft was simpler than any paper by the authors and the stricter model penalized the draft. The held-out rebuild has limits of its own. The skill was built with the rebuilt paper in its corpus, so the rebuild is blind to the paper's text but not to the skill's statistics, and a few lines of the paper reached the writers despite the filter (Section 7.2). The rebuild also scores higher than the original paper, which shows that a high score marks a text close to the authors' profile and does not identify the author.

## 13. Next Steps

The four steps planned earlier are done: the held-out rebuild, the hard negatives for the dev model, the validation plots and the contrastive pairs. Four steps could follow.

1. Repeat the held-out test with the skill's statistics, exemplars and phrasebank rebuilt without the paper, or with a paper that is newer than the skill.
2. Add more LLM imitation drafts, including drafts written with the skill, since imitation remains the hardest case for both models (blend AUC 0.855 and 0.867).
3. Ask the authors to pick their own paragraphs from mixed sets of genuine and generated paragraphs, which would measure what a score means to a reader.
4. Publish the private test paper and its scores once the study is published.
