# Clay

Clay is a toolkit for writing research papers the way two specific authors write them:

- **Tokey**: a games and quality-of-experience (QoE) PhD student at WPI (Interactive Media and Game Development). Their first-author papers define the main voice.
- **Mark Claypool**: their advisor, plus the papers of his lab, which he edits.

It has two parts.

1. **LexiClay** (`skill/lexiclay/`), a skill for LLM agents. It covers the whole paper: how the study is designed and reasoned about, how the analysis is run and reported, which figures go where and how they look, the section structure, the voice, and a final revision loop.
2. **ClayValuator** (`evaluator/clayvaluator/`), an evaluator. It scores how close a text is to the two authors and says where to change what. It favors the student's style (weights 0.6 student, 0.4 advisor), and it was validated on the authors' own papers.

The goal is a paper that reads like the authors wrote it, as judged by the authors and by a sealed version of the evaluator. The target is a calibrated similarity of at least 95%.

> **Status: work in progress, about 76% done.** The [project log](docs/PROJECT_LOG.md) records every step, number and decision in order.

| Part | Weight | Done | State |
|---|---|---|---|
| Corpus | 10% | 100% | 546 documents, 482 distinct works |
| Research | 5% | 85% | 4 reports. R2-R4 still need their decision and reference sections. |
| Corpus deep-read | 10% | 95% | 27 of 28 papers dissected (see below) |
| Evaluator (ClayValuator) | 20% | 80% | Dev and sealed models trained on 55 LLM drafts and validated; advice calibrated; 118 rules built and validated. Still missing: validation plots. |
| Skill (LexiClay) | 25% | 88% | All ten modules, the router, exemplars, phrasebank, plotting helper, rules, templates (plan, results schema, CHI PLAY) and the check and build scripts are done, and revised after the module tests. Still missing: contrastive example pairs. |
| Module tests | 8% | 100% | T01, T03-T06, T08-T10 run and graded; every test meets its bar (see [Module tests](#9-module-tests-tests)) |
| End-to-end test paper | 15% | 8% | Fact sheet only. Kept private until the study is published. |
| Docs and GitHub | 7% | 70% | This README, the project log and `tests/README.md` |

## Contents

| Path | What it holds |
|---|---|
| `skill/lexiclay/` | LexiClay, the paper-writer skill (see [Skill](#the-paper-writer-skill)) |
| `evaluator/clayvaluator/` | ClayValuator, the evaluator package (`python -m clayvaluator ...`), 3,749 lines of Python |
| `evaluator/models/` | Trained models. `clayvaluator_dev.joblib` is the dev model used while writing; `clayvaluator_sealed.joblib` is the sealed final judge. The JSON files hold the profile statistics, lexical lists and advice calibration. `copyguard.npz` is a hashed index of 7-word sequences. |
| `analysis/anatomy/` | One file per deep-read paper (study type, move map, phrasing, figures, numbers, absences, imitator rules). Also compilations by section (`by_section/`), 2,017 categorized quotes (`phrases.json`) and a table of 330 figures and tables (`figures_table.csv`). |
| `analysis/digests/` | Move maps of every paper (`moves_*.md`), structure statistics, figure summary |
| `analysis/features/` | About 230 interpretable style features per document, per 500-word chunk and per section, for every document |
| `analysis/llm_tells_validated.csv` | 86 candidate LLM "tells", each measured in the authors' papers and in other researchers' papers, with a verdict (ban / avoid / limit / allow) |
| `research/` | Four research reports written before any building: R1 evaluator methods, R2 LLM tells and feedback, R3 paper-writer architecture, R4 figures and Claypool's own rules plus the venue template |
| `scripts/` | Corpus download and build, parsing, digests, briefs for LLM negatives, rule building, embedding, input bundles for the module writers (`make_module_inputs.py`), quote verification (`verify_quotes.py`) |
| `validation/` | Results (metrics, per-document and per-chunk scores, calibration, rule validation, self-tests) and the plan for LLM negatives, with the briefs |
| `tests/` | LexiClay module tests: bundle builder, inputs (a synthetic dataset, a facts sheet, a .bib), agent outputs and graders (see [`tests/README.md`](tests/README.md)) |
| `workflows/` | The multi-agent workflow scripts used to research, dissect papers, generate negatives and write modules (see [`workflows/README.md`](workflows/README.md)) |
| `docs/PROJECT_LOG.md` | Chronological log of everything done, with numbers and decisions |

## What has been done

### 1. Corpus

Built with `scripts/download_claypool.py`, `build_corpus.py`, `download_impostors.py` and `parse_corpus.py`. Each document belongs to one group:

| Group | Documents | Usable | Notes |
|---|---|---|---|
| Student, first author (`tokey_first`) | 19 | 19 | About 10 distinct works (conference, journal and thesis versions) |
| Student, co-author (`tokey_coauthor`) | 5 | 4 | Scored but not part of the student profile |
| Claypool, first author (`claypool_first`) | 64 | 46 | Downloaded from his publication page |
| Claypool's lab (`claypool_lab`) | 172 | 151 | Student-first papers that he co-wrote and edited |
| Other researchers (`impostor`) | 286 | 286 | 260 topic-matched arXiv papers and 26 related-work papers. These are the human negatives. |

- **Work linking:** versions of one work (tech report, conference, journal) are linked into one work ID by text overlap. 7-word containment of at least 0.12, merged with union-find.
- **Text extraction:** PDF text is extracted per section with de-hyphenation, heading detection and caption separation. Advisor papers before 2005 are excluded from the profiles.

### 2. Research before building (`research/`)

- **R1 Evaluator methods** (449 lines, decisions D1-D15). Covers:
  - Burrows/Cosine Delta, General Imposters and topic-masking text distortion (DV-MA);
  - frozen neural style embeddings and leakage-safe cross-validation by work family;
  - calibration, and reporting "% similarity" as a calibrated probability with an interval and a percentile among genuine papers;
  - a dev/sealed split, so the writing loop never sees the final judge.
- **R2 LLM tells and feedback:** what makes text read as machine-written, and how to turn findings into edits.
- **R3 Paper-writer architecture:** a survey of LLM paper-writing pipelines. Decisions D1-D5:
  - one skill with modules 01-11;
  - the process: intake, plan, `results.json`, figures, section-by-section drafting with exemplars, deterministic checks, the evaluator loop;
  - module tests T01-T10 plus an end-to-end test.
- **R4 Figures:** Claypool's own one-pagers on graphs, tables and wording, measurements of the figures in the corpus, error-bar and chart-type practice, palettes, and the ACM journal template rules.

### 3. Deep reading of 27 papers (`analysis/anatomy/`)

- **Coverage:** every student first-author paper and a sample of advisor and lab papers.
- **Seven parts per paper:**
  1. study type and thinking process;
  2. paragraph-by-paragraph move map;
  3. signature phrasing;
  4. figures and tables;
  5. numbers and statistics conventions;
  6. what the paper never does;
  7. 12 rules for an imitator.
- **Compilations** (`scripts/compile_anatomy.py`, `build_digests.py`): per-section files for each author, 2,017 quotes in categories, a 330-row figure table, move maps and structure statistics.
- **Typical student paper:**
  - about 4,460 words, 13 figures and 4 tables;
  - abstract of one paragraph, about 147 words;
  - an introduction of about 9 paragraphs ending with a roadmap paragraph;
  - the method section is the longest part.

### 4. Evaluator: ClayValuator (`evaluator/clayvaluator/`)

**Components.** A 500-word chunk of text is scored by 12 components. A stacked logistic regression combines them into P(author):

| Component | What it uses |
|---|---|
| Delta | Cosine Delta, 500 most frequent words |
| Function words | Function-word profile |
| Character n-grams | Character 2-4-grams |
| DV-MA | Topic-masked character n-grams: words outside the 300 most common English words are masked |
| POS n-grams | Part-of-speech 1-3-grams |
| Typicality | About 150 interpretable features |
| General Imposters | 100 iterations |
| Two classifiers | Logistic regressions on raw and on topic-masked text |
| Two style embeddings | `StyleDistance/styledistance` and `AnnaWegmann/Style-Embedding`, frozen; no remote code |
| Embedding classifier | Logistic regression on the embeddings |

- **Profiles:** student (`tokey`), advisor and lab (`claypool`), and advisor first-author only. The blend is 0.6 × student + 0.4 × advisor.
- **Validation:** 5-fold cross-validation grouped by **work family**. Works that share text across versions or series are held out together, so no paper is judged by a model that saw its sibling.
- **Copy guard:** a hashed index of 7-word sequences over the authors' papers. Copied sentences are ignored for scoring and flagged as reuse or copying, so a text cannot score high by pasting the authors' sentences.
- **Report (`python -m clayvaluator score`):**
  - scores with 90% intervals and the percentile among genuine papers;
  - a target check;
  - scores per section and per passage;
  - prioritized actions: copied text, rule errors, low-scoring passages with the features that pulled them down, statistical deviations, vocabulary;
  - a terminal, Markdown or HTML view. In the HTML view, highlighted sentences link to rule messages, and with LaTeX input findings point to `file:line`.
- **Advice calibration** (`clayvaluator/calibrate.py`):
  - **Bands:** each feature's band is the 5th to 95th percentile of the authors' own documents and sections, built leave-one-family-out.
  - **Threshold:** set so a genuine paper gets about two statistical actions or fewer. The result is T = 4.45: genuine papers get 1.4-2.0 actions on average, papers by other researchers get 4.6.
  - **Before calibration**, one of the student's own papers got 33 actions; after it, 6.
  - **Lexical advice** uses only general-English words, never topic words.
- **Rules** (`skill/lexiclay/rules/rules.yaml`, built by `scripts/build_rules.py`): 118 machine-checkable rules.
  - **Sources:** the validated tells table (ban → error, avoid → warning, limit → a per-1,000-word cap) and measured conventions.
  - **Measured conventions:** "f/s" for frame rate, "ms" after numbers, "Figure N", "p < 0.05" with the leading zero, no contractions, no second person, no em dashes.
  - **Structure checks:** roadmap, abstract length, sections, heading case, figure references.
  - **Validation:** every rule is measured on the authors' papers and on LLM drafts. An error-level rule that fires on more than 15% of genuine papers is demoted to a warning.

### 5. Results so far (held-out by work family)

Two models, both trained on the corpus plus LLM negatives:

- **dev:** sees only the 38 dev drafts. The writing loop uses it.
- **sealed:** sees all 55 drafts. It is the final judge, and the writing loop never sees it.

Document AUC (dev / sealed):

| Measure | Student profile | Advisor profile | Blend |
|---|---|---|---|
| All negatives | 0.992 / 0.990 | 0.979 / 0.979 | 0.993 / 0.993 |
| vs. other researchers | 1.000 / 0.999 | 0.987 / 0.987 | 1.000 / 1.000 |
| vs. LLM generic drafts (n = 30 / 40) | 0.968 / 0.967 | 0.967 / 0.964 | 0.995 / 0.988 |
| vs. LLM drafts imitating the authors (n = 8 / 15) | 0.809 / 0.881 | 0.769 / 0.862 | 0.737 / 0.870 |
| Genuine student papers: median (10th percentile), dev | 0.992 (0.738) | 0.895 (0.747) | 0.931 (0.784) |

Median blend by group: genuine student papers 0.931 (dev) and 0.919 (sealed); imitation drafts 0.567 and 0.302; generic drafts 0.025 and 0.020.

What these numbers mean:

- **Human writing:** the evaluator separates the authors from other researchers almost perfectly.
- **LLM imitation:** this got better (the blend AUC rose from 0.667 to 0.737 on dev and to 0.870 on sealed) but it is not solved. Haiku imitations score 0.12-0.32. Some Opus and Sonnet imitations still score 0.95-0.98 on the dev model. A score of 95% means the text matches the authors' measured habits, not that a reader could never tell. The sealed model is the stricter judge.
- **Regression check:** the student's FDG 2026 paper, held out, scores 84.3% blend on the new dev model (student 99.7%, advisor 61.3%); the old model gave 87.7%. The student profile is unchanged. The advisor profile is now stricter.
- **Topic:** a probe on content words alone reaches a chunk AUC of 0.976. Topic carries much of the signal, which is another reason for topic-matched LLM negatives.
- **Rules check:** classic tell words (delve, tapestry, ...) almost never appear in current LLM drafts. What separates the drafts is the shape of the writing:
  - sentences that open with a label and a colon;
  - "p < .05" written without the leading zero;
  - density of the word "we" (about 2 per 1,000 words for both authors, about 10 for the drafts).
- **Rules fixed:** the roadmap and section checks misfired on short papers, demos, theses and non-games papers. They now skip documents under 3,000 words and are warnings. The roadmap check fires on 31% of student papers (was 54%).

### 6. LexiClay skill content so far (`skill/lexiclay/`)

- **`modules/07-phrasebank.md`** (3,590 lines, generated): verbatim phrases by move category and author, plus slot templates by section.
- **`exemplars/`**: real paragraphs from both authors for every section type (abstract, introduction, related work, method, results, discussion, limitations, conclusion, future work), labelled with their moves.
- **`scripts/clayplot.py`**: a matplotlib helper that reproduces each author's figures. The student style uses DejaVu Sans, a full box, no grid, blue for performance and green for QoE, and capped 95% CI error bars. The advisor style has the gnuplot look. Functions: `line_ci`, `small_multiples`, `grouped_bars`, `threshold_line`, `likert_bars`, `cdf`, `fit_line` and `save`.
- **`rules/rules.yaml`**: the 118 rules above.
- **`SKILL.md`**: the router.
  - Seven hard rules that are always active.
  - The eight stages (intake, frame, analyze, figures, draft, build, check, revise), with the module to read at each stage.
  - Defaults: CHI PLAY, student voice, a concise full paper.
- **`modules/05-structure.md`** (1,423 lines):
  - the section sequence per paper type, with corpus budgets (median and 10th-90th band);
  - a move map with templates for every section, and the exact roadmap paragraph;
  - heading patterns, what never appears, and a `plan.yaml` outline for a CHI PLAY-length paper;
  - written by one Sonnet agent from a 89 KB bundle, using about 131k tokens.
- **`templates/`**: `plan.yaml` (paragraph-level outline with move labels and word budgets) and `results.schema.json`. The schema is the contract that every number in the text must come from.
- **`scripts/check_paper.py`**: checks a draft before any style scoring:
  - every number against `results.json` and `facts.md`, at the precision written;
  - every citation against the `.bib`;
  - figure and table references, placeholders, and empty or duplicate sections;
  - anonymity of the review copy.
- **`scripts/build_pdf.py`**: Tectonic build and an Overleaf zip.
- **All ten modules** (`modules/`), each from one bundle of at most 90 KB, written by Sonnet at medium effort:

  | Module | Lines | Holds |
  |---|---|---|
  | 01 study design | 910 | Study types, the thinking process and a recipe per type, design-rationale sentences, protocol reporting, 5 worked examples |
  | 03 analysis and statistics | 950 | The analysis pipeline, the `results.json` contract, exact reporting formats, the result-paragraph build, significance wording |
  | 04 figures and tables | 938 | Chart decision table, figure plan, student and advisor looks with clayplot recipes, captions, tables, Claypool's graph checklist |
  | 05 structure | 1,423 | Section sequence per paper type, budgets, move maps with templates, the roadmap paragraph, the `plan.yaml` outline |
  | 06 voice | 715 | Measured sentence-level targets with bands, openers, connectives, punctuation, numbers and units, lexicon |
  | 07 phrasebank | 3,590 | Verbatim phrases by move and author |
  | 08 related work | 765 | Grouping, paragraph and sentence anatomy, positioning, citation mechanics, bibliography discipline |
  | 09 LaTeX and venues | 533 | ACM and IEEE classes, CHI PLAY rules, the anonymous review copy, the build |
  | 10 avoid tells | 506 | Words, phrases and sentence shapes the authors do not use, each with their replacement, and which ones matter |
  | 11 revise | 196 | The ClayValuator loop: reading the report, one priority level per round, keeping a revision only if the score rises |

- **Quality checks on every module:**
  - the existing parts were kept unchanged;
  - every Contents entry has a heading;
  - no em dashes, and nothing from outside the bundle;
  - every quote of at least 5 words was searched for in the papers' text (`scripts/verify_quotes.py`). On 2026-12-13, 97%, 86%, 70%, 69% and 61% were found in modules 01, 08, 03, 06 and 04 (the counts given here before, 99/91/81/79%, were out of date). The rest are fragments, slot templates, analyst notes and constructed examples; one misattributed quote was fixed.
- **`templates/chiplay/`:** the CHI PLAY `acmart` template (anonymous review copy), one file per section with its moves as comments. It builds with Tectonic and packs into an Overleaf zip.
- **Cost:** the nine writers used about 835k tokens in total (131k, 213k, 199k, 182k and 110k per run). The earlier run used 1.24M tokens without finishing a module.
- **LexiClay size:** 15,649 lines across modules, rules, templates and scripts.

### 7. LLM-written negatives (`validation/`)

- **Design:** topic- and content-matched drafts of about 2,500 words, generated from briefs of the authors' own studies, under two conditions:
  - "generic": write it as you normally would;
  - "imitation": with writing samples of the target author.
- **Models:** three (Opus, Sonnet, Haiku), split into dev and sealed sets. Drafts inherit their source work's family, so they are cross-validated with it.
- **Plan:** 55 drafts (`validation/briefs/plan.json`), all written by 2026-12-04: 38 in the dev set, 17 in the sealed set.
- **Not committed:** the drafts themselves (see below).

### 8. Cost control for agents (2026-12-04)

A run of five module-writing agents used about 1.24M tokens and hit the 5-hour usage limit before saving anything. All 91 agents so far had been built-in workflow subagents. 81 of them ran on the session model (Opus) at the session effort (xhigh), because the scripts named no model. Changes approved by the user:

1. Every `agent()` call names its model and effort:
   - Haiku, low effort: mechanical tasks;
   - Sonnet, medium effort: drafting, negatives, module tests;
   - Opus: only the end-to-end test and the final rules review.
2. Each agent reads one input bundle of at most 90 KB, trimmed by Python. Writers save in parts. At most 5 agents run at a time, after a 1-agent pilot.
3. **Generic negatives move from Opus to Sonnet or Haiku.**
   - Imitation drafts keep their models, because they are closest to the skill's own output.
   - Sealed generic drafts stay on Opus: the same brief is written by Sonnet in the dev set, and the sealed set must use a different model.
   - Two dev drafts moved to Haiku so that no brief and model pair appears in both sets.
4. User settings: `CLAUDE_CODE_SUBAGENT_MODEL=sonnet` and `CLAUDE_CODE_SUBAGENT_EFFORT=medium` are the defaults for any subagent that does not name its own.

**Result:** the first writer under these rules, the module 05 pilot, finished all 14 missing sections in 6.4 minutes with about 131k tokens. The earlier run spent 1.24M tokens and finished nothing. The bundles are built by `scripts/make_module_inputs.py`.

### 9. Module tests (`tests/`)

Each test gives one fresh agent (Sonnet, medium effort) a single bundle of at most 90 KB: the router, the module under test and the test
inputs. Grading happens outside the agent, by script, by ClayValuator or by a separate grading agent. Every bar was set before its run.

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

**What the tests changed in the skill:**

- module 03: no invented causes for exclusions or patterns; logged latency minus the base; one test package per measure; formats for η²p, minus signs, alpha and tables;
- module 06: function-word budget, contrast-word cap, short-text counts, measure-don't-estimate rule, tense of Results without figures;
- modules 01, 04, 05, 08 and 11: plus the router's note on restyling existing text (exemplars first, then the dev-model loop);
- scripts: a false "section has no text" warning in `check_paper.py`, and `clayplot.fit_line` printing R² = 0.998 as 1.00.

**Not covered:** the module tests do not test whole papers. The end-to-end test does. The voice result holds for one of the two
authors at a time: a restyled Discussion about an advisor-lab study (T06 p4) reached the advisor band but not the student's.

## Using the evaluator

```bash
python -m venv .venv && .venv/Scripts/pip install -r evaluator/requirements.txt   # or: uv pip install -r ...
python -m spacy download en_core_web_sm
cd evaluator
python -m clayvaluator score path/to/paper.tex --md report.md --html report.html     # also .pdf, .md, .txt
```

`--exclude <doc_id>` leaves a corpus paper out of the copy guard and the percentiles, for scoring the authors' own papers. Training and profile commands need the local corpus (see below):

```bash
python -m clayvaluator.train --root .. --extra validation/generated/dev --tag dev                                   # dev model: the writing loop
python -m clayvaluator.train --root .. --extra validation/generated/dev validation/generated/sealed --tag sealed     # sealed model: final judge only
python -m clayvaluator.profiles --root .. --extra validation/generated/dev       # advice uses dev drafts only
python -m clayvaluator.lexical --root .. --extra validation/generated/dev
python -m clayvaluator.calibrate --root .. --extra validation/generated/dev
python ../scripts/build_rules.py ..
```

## Not in this repository

| Left out | Why | How to rebuild |
|---|---|---|
| Paper PDFs and extracted full texts (`corpus/*`, `analysis/papers_txt/`), 1.7 GB | Size; publisher copyright | Claypool's papers: `scripts/download_claypool.py` (from his public publication page). Other researchers' papers: `scripts/download_impostors.py`. Your own PDFs go in `corpus/tokey/`. Then run `build_corpus.py` and `parse_corpus.py`. |
| Figures cropped from the papers (`analysis/figures/`) | Copyright | `scripts/extract_figures.py` |
| Text embeddings (`corpus/emb/`) | Derived and large | `scripts/embed_corpus.py` |
| LLM-written negative drafts (`validation/generated/`) | Machine-written texts about real studies; not meant to circulate | Regenerate with `workflows/llm-negatives.js` from `validation/briefs/` |
| The end-to-end test paper and its study material | Unpublished study | Added after publication |

The quoted excerpts in `skill/` and `analysis/` come from the authors' published papers, and their copyright stays with the authors and publishers.

## Next steps

1. Run the end-to-end test (Opus): rebuild a held-out paper with the whole skill and score it on the sealed model.
2. Revise the skill until its output reaches the target on the sealed model (blend at least 0.95, each author at least 0.90).
3. Add validation plots: ROC by negative class, score distributions by group, reliability, and score against text length.
4. Add contrastive example pairs to `exemplars/`, and finish the decision and reference sections of research reports R2-R4.
