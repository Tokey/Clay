# Project log

This log records what was done, in order, with the numbers and the decisions behind them. "User" is the repository owner (the student). Times are US Eastern.

## 2026-12-03

### Scope set by the user

**Build:**

- A ruleset/skill that lets any LLM agent write like "us, especially me": the student first, the advisor close behind ("both are quite similar").
- An evaluator that scores similarity, says where to change what, and is tested on the authors' other papers.

**Decisions:**

- First-author papers define the student's voice.
- The target is 95% similarity.
- No AI-detector components, and no disclosure-line or watermark tooling. The text must read like the authors, and the evaluator must not be tuneable against third-party detectors.
- Research comes before building.
- The ruleset may be as long as needed, but it must work.

### Corpus

- **Claypool:** all PDFs from his publication page (`scripts/download_claypool.py`, manifest kept).
- **The student's papers:** copied from their archive.
- **Human negatives:** 260 topic-matched arXiv papers (`download_impostors.py`) and 26 related-work papers.
- **Build** (`build_corpus.py`):
  - 546 documents and 482 works;
  - versions linked by 7-word containment of at least 0.12 (union-find);
  - groups: `tokey_first` 19, `tokey_coauthor` 5, `claypool_first` 64, `claypool_lab` 172, `impostor` 286.
- **Parsing:** `parse_corpus.py` splits each PDF into paragraphs and sentences, with a section type per paragraph.
- **Features:** about 230 interpretable features per document, chunk and section, in `analysis/features/`.

### Research (multi-agent workflows `style-research`, `style-research-v2`)

- **Four reports in `research/`:**
  - R1: evaluator methods, decisions D1-D15;
  - R2: LLM tells and feedback;
  - R3: paper-writer architecture;
  - R4: figures, Claypool's one-pagers, venue template.
- **Key R1 decisions:**
  - "% similarity" is a calibrated P(author) with a 90% interval and a percentile among genuine papers.
  - Cross-validation groups whole work families.
  - The writing loop sees only a dev model; a sealed model is the final judge.
  - A copy guard stops scoring by pasting.
  - LLM negatives are topic- and content-matched.

### First evaluator (baseline, human negatives only)

- **Components:** Delta, function words, character n-grams, POS n-grams, typicality, General Imposters and a classifier, stacked.
- **Student profile:** document AUC 1.00, chunk AUC 0.994.
- **Advisor profile:** document AUC 0.990.
- **Genuine student papers:** median blend 0.992.

### Deep reading (workflows `corpus-deep-analysis`, `corpus-analysis-completion`)

- **Anatomies:** 27 of 28 target papers dissected into seven parts each (`analysis/anatomy/`).
- **First usage limit:** the completion run used 26 agents and hit the 5-hour limit. Its remaining work was moved to scripts and to fewer agents.
- **Compilations** (`compile_anatomy.py`): per-section files, 2,017 categorized quotes, a 330-row figure table and the imitator rules.
- **Fixes:**
  - The quote-category parser missed two label formats, which left 468 quotes uncategorized; it was fixed.
  - Briefs from IEEE papers without an abstract fall back to the conclusion; captions are filtered.

### LLM negatives (workflow `llm-negatives`)

- **Briefs:** 55 jobs generated from the authors' own studies (`make_briefs.py`).
  - Conditions: generic and imitation.
  - Models: Opus, Sonnet, Haiku.
  - Sets: dev and sealed.
- **First run** (19 agents) hit the usage limit after 7 drafts.
- **New policy:** at most 5 agents per workflow, run in sequence, and agents write in parts.

## 2026-12-04

### Evaluator, version 2 (dev model)

**Components added:**

- DV-MA text distortion (wordfreq top-300 keep list);
- a topic-masked character-n-gram classifier;
- two frozen style embeddings (StyleDistance, Wegmann Style-Embedding; LUAR skipped because it needs remote code) and a classifier on them;
- work families (7-gram containment of at least 0.05, merged with work IDs; generated drafts inherit their source's family).

**Data:** trained on 4,736 chunks; 12 components; 5 folds.

| Measure | Student profile | Advisor profile | Blend |
|---|---|---|---|
| Document AUC | 0.996 | 0.988 | 0.997 |
| vs. other researchers | 1.000 | 0.991 | 1.000 |
| vs. LLM generic (n = 2) | 0.868 | 0.963 | 1.000 |
| vs. LLM imitation (n = 3) | 0.684 | 0.698 | 0.667 |
| Genuine student papers, median (p10) | 0.996 (0.838) | 0.984 (0.852) | 0.985 (0.847) |

- **Topic probe:** content words alone give chunk AUC 0.976.
- **Conclusion:** LLM imitation is not yet separated, since the imitation drafts score a median blend of 0.97. More negatives are needed before 95% means anything.

### Scoring CLI self-test

- **Paper:** the student's FDG 2026 paper, scored with its own document excluded from the copy guard.
- **Result:** student 99.7%, advisor 69.8%, blend 87.7%. Its held-out score from training was similar (0.94 / 0.62 / 0.81). This paper is one of the student's least advisor-like, so the result is not a bug.
- **Problem found:** the paper got 33 actions. The section-level robust z-scores fired on any single em dash or "clearly" whenever the authors' median was 0.

### Advice calibration (`clayvaluator/calibrate.py`)

- **Bands:** each feature's band is the 5th to 95th percentile of the authors' own documents and sections (sections of at least 300 words), built leave-one-family-out.
- **Severity:** 1 + the distance beyond the band, divided by the band's half-width.
- **Rate features:** at least two occurrences are needed before "too high" is reported.
- **Combining the profiles:** weighted 0.6 / 0.4, and only reported when both profiles agree on the direction.
- **Threshold:** T = 4.45, chosen so that genuine papers average 2 actions or fewer.

| Group | Mean actions per paper |
|---|---|
| Advisor first-author | 1.50 |
| Lab | 1.54 |
| Student | 2.00 |
| Other researchers | 4.58 |
| LLM generic | 1.0 |
| LLM imitation | 1.75 |

- **Effect:** the interpretable statistics separate human outsiders but not LLM imitation, so the classifier and the rules carry that load.
- **Lexical advice:** now only general-English words (wordfreq top 1,000) with at least 3 occurrences, so topic words such as "tasks", "QoE" or "server" are never advice.
- **Self-test result:** the student's paper went from 33 actions to 6.

### Rules (`scripts/build_rules.py` → `skill/lexiclay/rules/rules.yaml`)

**118 rules from three sources:**

1. **Validated tells:** 63 ban (error), 6 avoid (warning), 9 limit (cap per 1,000 words at about 3 times the authors' rate).
2. **Measured conventions**, from 15 student papers and 111 advisor/lab papers since 2012:

| Convention | Student | Advisor |
|---|---|---|
| "f/s" for frame rate (per 1k words) | 1.0 | 0.5 |
| "FPS" (means first-person shooter) | 3.2 | 0.7 |
| Numbers with "ms" | 3.9 | 1.8 |
| "milliseconds" spelled out | 0.2 | 1.1 |
| "Figure N" | 1.6 | 1.9 |
| "Fig. N" | 0.2 | 0.0 |
| "p < 0.05" (leading zero) | 0.18 | 0.11 |
| "p < .05" | 0.02 | 0.09 |
| "we" | 2.1 | 1.9 |
| "our" | 2.5 | 2.9 |
| Roadmap paragraph | about one per full paper | about one per full paper |
| "However," | 0.9 | 1.0 |
| "Furthermore" | 0.05 | 0.03 |

The rules also cover contractions, second person, exclamation marks, em dashes, and LLM sentence shapes such as "this highlights", "not just X but Y" and "Key result:" labels.

3. **Structure checks:** roadmap, abstract length (110-200 words, one paragraph), required sections, title-case headings, figure references, and sentence and paragraph length.

**Validation:** every rule was measured on the authors' papers and on the 7 LLM drafts. An error-level rule that fires on more than 15% of genuine papers is demoted to a warning (second person and questions were demoted: they come from questionnaire items quoted in the papers).

**Findings:**

- Classic tell words almost never appear in current LLM drafts.
- The best separators are sentences that open with a label and a colon (LLM 1.5 per 1,000 words vs. 0.3-0.6), "p < .05" without the leading zero (0.77 vs. 0.02-0.09) and 'we' density.
- **To fix:** the roadmap check fails on 54% of student papers, because short, demo, design and journal papers have no roadmap. The full conference papers all end the introduction with one. The required-sections check misfires for the same reason.

### Usage limit and cost changes (approved by the user one by one)

**What happened:**

- The five module writers (`workflows/skill-modules-wave1.js`) ran in parallel on the session model (Opus) at xhigh effort.
- Each read 100-370 KB of digests, re-sent on every turn.
- Together they used about 1.24M tokens and all hit the 5-hour limit, leaving only partial drafts of modules 03, 04 and 05.

**Audit:** all 91 agents so far were built-in workflow subagents; 81 ran on inherited Opus at xhigh. No agent files or skills define subagents.

**Changes:**

1. **Module writers:** Sonnet at medium effort, one input bundle of at most 90 KB built by Python, a 1-agent pilot (05-structure) and then two at a time.
2. **LLM negatives** (`validation/briefs/plan.json`; the previous plan is kept as `plan.before-cost-change.json`):

| Group | Before | After |
|---|---|---|
| Dev generic | 8 Opus, 10 Sonnet, 10 Haiku | 16 Sonnet, 12 Haiku |
| Sealed generic | 9 Opus | 9 Opus (kept) |
| Imitation | unchanged | unchanged |

   - Effort is medium on every job.
   - **Sealed generic stays on Opus:** the plan writes the same brief with Sonnet in the dev set, so a Sonnet sealed draft would only repeat dev data. The user chose Opus.
   - **Two dev drafts moved to Haiku** (NOSSDAV 2025 and a 2020 tech report), so that no brief and model pair appears in both sets.
3. **Standing rule for every workflow:** each `agent()` call names its model and effort.

| Model, effort | Used for |
|---|---|
| Haiku, low | Mechanical work |
| Sonnet, medium | Drafting, negatives, module tests |
| Opus, high | Only the end-to-end test and the final rules review |

4. **User settings:** `CLAUDE_CODE_SUBAGENT_MODEL=sonnet` and `CLAUDE_CODE_SUBAGENT_EFFORT=medium` set the default for subagents that name no model. `..._FORCE` is not set, so models named in scripts still win.

### Publishing to GitHub (this commit)

**The repository is public. Decisions:**

- All quoted material from the authors' papers is published (user's choice; the papers are public).
- Paper PDFs, full texts, cropped figures, embeddings and the LLM drafts are not published; scripts rebuild them.
- An unpublished study used for the end-to-end test is kept out, and the four places that named it were reworded:
  - a sentence in R1;
  - two notes in R4;
  - the literature-folder path and label in the corpus builder and the corpus index, now `$CLAY_LIT_DIR` and `related_literature`.

### Names (user's decision)

- The evaluator is now **ClayValuator** and the writer skill is **LexiClay**. They were called `stylecheck` and `clay-paper-writer`.
- Code and paths follow suit:
  - `evaluator/stylecheck/` became `evaluator/clayvaluator/`, run as `python -m clayvaluator ...`;
  - `skill/clay-paper-writer/` became `skill/lexiclay/`, skill name `lexiclay`.
- **Saved models:** the dev model pickles classes from the package, so it was loaded once under an alias of the old package name and saved again as `clayvaluator_dev.joblib`. It loads in a clean process with no alias.
- **Check:** after the rename, the student's FDG 2026 paper scores exactly as before (student 99.7%, advisor 69.8%, blend 87.7%).
- The superseded first model is now `legacy_v1.joblib` and stays out of git.

### Input bundles for the module writers (`scripts/make_module_inputs.py`)

**What it builds:** one file per writer, `analysis/module_inputs/<module>.md`, each at most 90 KB (budget for the third approved change).

**How it fills a bundle:**

- **Whole blocks only:** one paper, one heading or one quoted line, taken in priority order (recent full papers first) until each source's byte budget is spent.
- **Every paper type early:** for study design the order puts the testbed game, the demo and the thesis near the front.
- **Left-out papers:** they still appear as one short line each (their study type, or their caption conventions and defects). The bundle ends with a list of what was left out.
- **Move maps:** templates are kept for the two most recent full student papers. As many other papers as fit keep only their move labels, one line per section; for the advisor, only the abstract, introduction and conclusion.
- **Partial modules:** for 03, 04 and 05 the bundle starts with the module's contents, the sections the writer must stay consistent with (paper key, aliases), its last lines, and the sections still to write.

| Bundle | Size | Kept in full |
|---|---|---|
| 01 study design | 83 KB | 5 of 12 student and 4 of 15 advisor papers; the study-type line of the other 18 |
| 03 analysis and statistics | 87 KB | 9 of 12 student and 8 of 15 advisor papers; the analysis order of all 27 |
| 04 figures and tables | 83 KB | 5 of 12 student and 3 of 15 advisor papers; Claypool's rules; the clayplot API |
| 05 structure | 89 KB | Templates of 2 student papers; move labels of 3 more student and 11 advisor papers; absences of 5 student papers |
| 08 related work | 85 KB | Every student related-work paragraph; related-work move maps of 12 papers; exemplars of 4 advisor papers |

The bundles are derived files and are not committed; the script rebuilds them.

### Module writers, version 2 (`workflows/skill-modules-wave1.js`)

- **Setup:** Sonnet at medium effort, one bundle per writer, and no other input files.
- **Partial modules:** for 03, 04 and 05 the writer appends only the missing sections of the existing contents, one section per append, and does not reread or rewrite the finished parts.
- **Order:** `args.modules` picks which modules run. The pilot is 05 structure alone; then the other four run two at a time.
- **Negatives workflow:** `workflows/llm-negatives.js` now sets `effort: 'medium'` on every job (approved change 2).

### Rules fix: roadmap and required sections

**Measured on documents of at least 1,000 words:**

- The roadmap check failed on 3 of 4 student papers under 3,000 words.
- It also failed on long papers outside the user-study genre: the thesis, two education and design papers, and advisor systems, survey and report papers whose sections are named by topic.

**Changes:**

- A rule can now carry `min_doc_words`. The rule engine skips the rule for shorter documents.
- STRUCT-001 (roadmap) and STRUCT-003 (required sections) apply from 3,000 words and are warnings instead of errors.
- A roadmap that exists but is not the last paragraph of the Introduction is reported as info.

| Rule | Student papers | Advisor papers | LLM drafts |
|---|---|---|---|
| STRUCT-001 roadmap (before) | 54% | n/a | n/a |
| STRUCT-001 roadmap (after) | 31% | 20% | 0% |
| STRUCT-003 sections (after) | 23% | 37% | 14% |

### Module writers: pilot (05 structure)

**Run:** one Sonnet agent at medium effort, with the 89 KB bundle.

- It appended sections 4-17 (954 lines; the module is now 1,423 lines) in 6.4 minutes, with 25 tool calls and about 131k tokens. The previous five Opus writers used 1.24M tokens without finishing a file.
- It kept sections 1-3. Its one edit there was to correct a cross-reference ("Section 8.4" became "8.6", the new procedure subsection).
- **Checks on the result:**
  - every Contents entry has a heading;
  - no em dashes;
  - no mention of any study outside the bundle;
  - the outline in Section 16 parses as YAML and is now `templates/plan.yaml`.
- **Quote check** (`scripts/verify_quotes.py`):
  - Each quote of at least 5 words is searched for in the papers' extracted text. 27 of 48 were found.
  - None of the other 21 is an invented paper quote. They are section titles, analyst notes from the anatomy files written in quotes, or quote-pairing fragments.
  - **Fix:** writers now quote only the papers' own words and paraphrase analyst notes without quote marks.
- **Next:** 03 and 04 run together, then 01 and 08.

### LexiClay router, templates and checks

- **`skill/lexiclay/SKILL.md`** (the router):
  - seven hard rules: invent nothing, numbers only from code, voice from the first draft, student first, units and references, plain prose, shape of the paper;
  - the eight stages, each with the module to read and the file it produces;
  - drafting order (methodology first, introduction and abstract last), defaults and a final checklist.
- **`templates/results.schema.json`:** the contract every number in the text must come from.
  - Fields: kind, value, unit, n, sd, ci, test, df, p, effect, fit parameters, compared entries and formula, conditions, source script.
  - Module 03's writer is told to document exactly this schema.
- **`templates/plan.yaml`:** the paragraph-level outline from module 05.
- **`scripts/check_paper.py`:** checks numbers (against `results.json` and `facts.md`, at the precision written), citations against the `.bib`, figure and table references and their order, placeholders, empty or duplicate sections, and the review copy's anonymity.
  - **Fixture test:** a test paper with one planted error per check. All of them were caught.
  - Three false alarms were fixed: reference order, a section spanning two files, and an author name reported twice.
- **`scripts/build_pdf.py`:** Tectonic build (from PATH, `$TECTONIC` or `tools/`) and an Overleaf zip of the files the build uses. Tectonic is not installed yet.

### Module writers: 03 and 04

**Run:** two Sonnet agents at medium effort, about 213k tokens together, 5.6 minutes.

**Module 03, analysis and statistics** (235 → 950 lines):

- appended sections 2.5-7; every subsection in its Contents exists;
- section 3 documents `results.json` with the schema's own field names;
- 112 of 139 quotes found in the papers or the bundle. The rest are fragments between quote pairs or reformatted examples, such as the i3D 2026 t-test shown in the recommended p format.

**Module 04, figures and tables** (514 → 938 lines):

- appended sections 9-16;
- 60 of 76 quotes found in the papers or in Claypool's one-pagers (R4). `verify_quotes.py --also` now accepts other source files.
- **One misattributed quote fixed:** a sentence labelled "the exact wording of the student" is not in any paper. It was replaced by the student's real caption sentence, "Mean with 95% confidence interval.", and the longer sentence is kept as a marked template.

**Both modules:** the original parts were unchanged, and neither has em dashes or mentions any study outside the bundle.

**Bundles for modules 06 (voice), 09 (LaTeX and venues) and 10 (avoid tells):**

| Bundle | Size | Holds |
|---|---|---|
| 06 voice | 88 KB | Measured features (median and 10th-90th band) for the student, the advisor since 2012 and other researchers; the rules with their validation; signature and avoided words (general English only); imitator rules and signature phrasing |
| 09 LaTeX and venues | 20 KB | CHI PLAY rules, the venues of the corpus papers, caption conventions, the build and check stages |
| 10 avoid tells | 87 KB | The validated tells table, the tell rules with their validation, tell-like habit rates by group, R2, and what both authors never do |

**Router:** the "we" target is now "about 2-3 per 1,000 words", from the measured student median of 2.8 per document (10th-90th: 1.2-3.5). Other researchers run near 10.

**Tectonic 0.17.0** is installed in `tools/`, which is not committed.

### Module writers: 01 and 08

**Run:** two Sonnet agents at medium effort, about 199k tokens together, 4.4 minutes.

**01 study design** (910 lines):

- a taxonomy of study types;
- a shared thinking pipeline, and recipes for 8 study types;
- design parameters, design-rationale sentences and protocol reporting;
- 5 worked examples, scoping and hedging, and gaps in the student corpus;
- 100 of 101 quotes found in the papers or the bundle.

**08 related work** (765 lines):

- grouping, and the anatomy of paragraphs and sentences;
- citing own-lab work, and positioning moves;
- citation mechanics and bibliography discipline (the `[CITE: topic]` marker that `check_paper.py` blocks on);
- student vs. advisor differences, and templates by study type;
- 121 of 133 quotes found; the rest are fragments and slot templates.

**Both:** no em dashes, nothing from outside the bundle, and every Contents entry has a heading.

**Tectonic check:** an anonymous `acmart` review document builds in 52 s on the first run, including package downloads.

### Module writers: 06 and 09, and the CHI PLAY template

**Run:** two Sonnet agents at medium effort, about 182k tokens together, 4.9 minutes.

**06 voice** (715 lines):

- measured targets with bands for the student and the advisor;
- sentence openers, connectives, punctuation, numbers and units;
- the lexicon with plain replacements, and how results and hedged claims are phrased;
- a student vs. advisor table, constructed before/after pairs, and a checklist with numeric targets;
- 160 of 222 quotes found. The module quotes many single words ("we", "our"), which breaks quote pairing. Among the sentence-like unmatched strings, the only ones are patterns of the "First, ... Next, ..." kind.

**09 LaTeX and venues** (533 lines):

- venue classes, caption and reference forms, and the CHI PLAY rules;
- the anonymized review copy and ACM metadata;
- the preamble, units in LaTeX, and figure and table code in the student look;
- the bibliography, and building with Tectonic and Overleaf.

**`templates/chiplay/`** (written by the 09 agent):

- **Files:** `main.tex` (`acmart`, `manuscript,review,anonymous`), one file per section holding its moves from module 05 as comments, `refs.bib` with two clearly fake placeholder entries, and `figures/`.
- **Fix:** the template's abstract range now matches module 05 (110-200 words).
- **Build test:** `build_pdf.py` builds it with Tectonic: one anonymous page with line numbers, CCS concepts and the ACM review footer. The Overleaf zip holds all 9 source files.
- **Check test:** `check_paper.py` blocks the empty template with 6 errors, as it should: the TODO markers and no `results.json`.

### Module writer: 10 avoid tells, and the wave summary

**10 avoid tells** (506 lines, about 110k tokens):

- the principle (measured habits, not a ban list);
- words, phrases and transitions with the authors' replacements;
- sentence and paragraph shapes;
- document-level habits;
- where the effort pays (the separators the validation found) and where it does not;
- linter rule ids and fixes, and a checklist.

Checks: no em dashes, no detector talk, and 9 of 10 quotes found.

**Wave summary:**

| | This wave | Earlier run |
|---|---|---|
| Writers | 9, all on Sonnet at medium effort | 5 |
| Tokens | about 835k | 1.24M |
| Modules finished | 9 | none |

- Every module the router names now exists.
- LexiClay totals 15,649 lines across modules, rules, templates and scripts.
- **Next:** the module tests T01-T10 (Sonnet), the remaining LLM negatives, then the end-to-end test (Opus).

### LLM negatives: all 55 drafts

**Runs:** four runs of `workflows/llm-negatives.js`, each with at most 5 agents, medium effort, 3 jobs per agent:

| Run | Jobs | Model | Tokens | Draft length (words) |
|---|---|---|---|---|
| 1 | 15 | Sonnet | about 260k | 1,988-3,151 |
| 2 | 15 | Haiku | about 252k | 1,789-2,151 |
| 3 | 14 | Opus | about 280k | 2,139-2,889 |
| 4 | 4 | 2 Sonnet, 2 Haiku | about 95k | |

**Totals:**

| Set | Generic | Imitation |
|---|---|---|
| Dev | 30 | 8 |
| Sealed | 10 | 7 |

- No brief and model pair appears in both sets.
- **Ingest** (`scripts/ingest_generated.py`, about 16 s): the copy guard removed 53 sentences from the dev drafts and 31 from the sealed drafts. Most come from imitation drafts that reused the authors' sentences from the writing samples.

### Retrain: dev and sealed models (2026-12-04)

**What changed:**

- The profile statistics, lexical lists and advice calibration were rebuilt from the dev drafts only. They had used the sealed drafts too, which leaked into the writing loop.
- **dev model** (`clayvaluator_dev.joblib`): corpus plus the 38 dev drafts. The writing loop uses it.
- **sealed model** (`clayvaluator_sealed.joblib`): corpus plus all 55 drafts. It is the final judge only.
- Advice temperature after recalibration: T = 4.45.

**Held-out document AUC, blend** (work-family grouped 5-fold CV):

| Against | Before (5 drafts) | dev (38) | sealed (55) |
|---|---|---|---|
| All negatives | 0.997 | 0.993 | 0.993 |
| LLM generic drafts | 1.000 | 0.995 | 0.988 |
| LLM imitation drafts | 0.667 | 0.737 | 0.870 |

- Imitation AUC per profile, dev / sealed: student 0.809 / 0.881, advisor 0.769 / 0.862.
- **Median blend:**

  | Group | dev | sealed |
  |---|---|---|
  | Genuine student papers | 0.931 | 0.919 |
  | Imitation drafts | 0.567 | 0.302 |
  | Generic drafts | 0.025 | 0.020 |

- The genuine student median fell from 0.985 to 0.931 because the model is stricter now. The target of 0.95 therefore sits above the median genuine paper on dev. It stays as the user set it.
- **Not solved:** Haiku imitations score 0.12-0.32. Some Opus and Sonnet imitations still reach 0.95-0.98 on the dev model (three drafts). The sealed model is stricter, and it is the number reported for the final paper.

**Regression check:** the FDG 2026 paper, held out of training:

| Model | Blend | Student | Advisor |
|---|---|---|---|
| Old | 87.7% | 99.7% | 69.8% |
| New dev | 84.3% | 99.7% | 61.3% |

- The student profile is unchanged. The lowest passage is the game overview (boosters, modals and parentheses above the student's norm).

**Progress:** Evaluator 80%; overall about 66%.

**Next:** the module tests T01-T10 on Sonnet (pilot first), then the end-to-end test on Opus.

### Module tests T01-T10 (2026-12-05 to 2026-12-13)

**Setup** (`tests/`, design in R3 D5):

- One fresh agent per test, Sonnet at medium effort, reading a single bundle of at most 90 KB built by `tests/make_bundle.py`: the router, the module under test (sections dropped when needed and listed) and the test's inputs. The agents may not open `corpus/`, `analysis/` or other modules; their transcripts were checked for this.
- Grading happens outside the agent: by script, by ClayValuator, or by a separate grading agent. Each pass bar was written before the run.
- **Held-out paper for T01 and T05:** "The Impact of Latency on Target Selection in First-Person Shooter Games" (Claypool lab, MMSys 2023). No module, exemplar or rule cites it. Every student paper appears in some module, so none was clean.
- **Synthetic data for T03, T04 and T10:** a seeded simulation (`tests/T03/make_data.py`) of a within-subjects study of added input latency (0-200 ms) in a 2D target-selection game. It has 26 participants, 381 rounds, and planted problems: one incomplete participant, two away rounds, and base latency in the logs.
- **Runs:**

  | Run | Agents | Tokens |
  |---|---|---|
  | T03 pilot | 1 | about 106k |
  | Wave A | 5 | about 374k (two agents hit the weekly limit; one had already saved its files) |
  | Wave B | 5 | about 426k |
  | Confirmation | 2 | unknown (cut off by a session end after saving its files) |
  | T01 regrade | 1 | about 65k |
  | T06b | 1 | about 78k |
  | T06c | 2 | about 193k |

**Results:**

| Test | Bar | Result |
|---|---|---|
| T01 study design | Rubric of 9 elements vs the real paper | Pass. Mean 4.0, then 4.44 after the module 01 fixes (study type 4, question 5, motivation 3, contributions 4, IVs/DVs 5, design 5, analysis 5, figure plan 4, rationale 5). Unsupported statements fell from 10 to 8, mostly framing choices. The gap is now a [FACT:] placeholder instead of a guess. |
| T03 analysis | Reproducible; schema-valid; numbers match an independent recompute; 0 check errors | Pass. 169 entries; 228 numbers match `tests/T03/verify.py`'s own recompute (means, SDs, CIs, repeated-measures ANOVA, paired t, dz, fits); Mauchly and Friedman checked separately. The rerun after the fixes matched too (182 numbers). |
| T04 figures | Student look, read from the rendered PNGs | Pass, with findings (below) |
| T05 structure | Each section inside the module 05 band | Pass. Every section inside the student 10th-90th band; 4,600 body words (student median 4,459), 9 figures, 3 tables |
| T06 voice | Every blend rises; at least 3 of 4 passages in the genuine band on both profiles; no MUST rule | Module 06 alone: fail (0 or 1 of 4 on the sealed model, 0-2 of 4 on dev). The skill's full procedure, T06c (exemplars and the module 11 dev loop, at most 3 rounds): pass on the sealed model, 3 of 4. |
| T08 related work | Citations only from the .bib, positioning, rules | Pass. 0 citation or reference errors. Blend dev 0.98 (100th percentile), sealed 0.97 (83rd). |
| T09 LaTeX | Builds; anonymous | Pass. 12 s build; planted author and institution hidden in the PDF and flagged in the source; first-person self-citation flagged |
| T10 avoid tells | No avoid-tells findings | Pass. 1 SHOULD only. Blend dev 0.98, sealed 0.96 (83rd percentile). |

**T06 in detail** (blend; an asterisk marks in band on both profiles, sealed model):

| Passage | Before | Module 06 alone, best round | T06c |
|---|---|---|---|
| p1 introduction | 0.61 | 0.87* | 0.91* |
| p2 methodology | 0.16 | 0.55 | 0.58* |
| p3 results | 0.08 | 0.60 | 0.76* |
| p4 discussion | 0.03 | 0.27 | 0.20 |

- **Rewrite noise:** independent rewrites of one passage differ by up to 0.2.
- **p4:** a discussion of an advisor-lab study (world alteration) reaches the advisor band but not the student's in every round. Masking content words (the DVMA classifier) does not change this, so the cause is style rather than topic.
- **Held-out genuine chunks (dev)** show the student profile rejects the advisor's own writing:

  | Genuine chunks | Student profile, median |
  |---|---|
  | Claypool first-author | 0.26 |
  | Claypool lab | 0.01 |
  | Student first-author | 1.00 |

- **Exemplars on their own (T06b, p3 and p4 only)** moved p3 into the band (0.85 dev) but not p4.

**Other sealed scores:** the T03 Results prose scored 0.69 (pilot) and 0.52 (rerun) on the sealed model. T03's bar is analysis correctness, which passed. That prose was written with module 03 only (no module 06, exemplars or loop), so its style score is for the record. The rerun's main pull was "percent" spelled out, from a rule added after the pilot; that rule is now fixed.

**Fixes made from the findings:**

- **Module 03:**
  - no guessed cause for an exclusion or a pattern ("possibly because" only with a source; the old template invited a guess);
  - subtract the base from logged end-to-end latency;
  - one test package per measure (no Friedman next to the ANOVA);
  - η²p format and bands;
  - minus signs in math mode;
  - alpha stated once, with the S-fps500 form as the default;
  - tables: no all-bold rows, no dead Sig. column;
  - percent measures take one decimal, and their changes use the % sign;
  - a home for the analysis-method paragraph;
  - leave out items not collected;
  - magnitude words apply to any compared pair;
  - Summary answers prose questions (no numbered RQs).
- **Module 06:**
  - the function-word budget (Section 7.6: that, that the, which, and the, it, between, we/our/us, contrast words), with counts for short texts;
  - "which" no longer advised as "that";
  - Results tense with and without a figure;
  - a modal cap in Discussion;
  - measure, do not estimate.
- **Module 01:**
  - gaps and context claims need a source or a [FACT:]/[CITE:] marker;
  - group figures by question (DVs as panels; about 7-10 figures in a concise paper);
  - compensation techniques belong under U-NET;
  - partly crossed designs.
- **Module 04:** subfigures with "Figure 3a" references; CI exemption for single-participant and binned points; keep fixed axes; trend lines through means.
- **Module 05:** the figure budget matches the concise default.
- **Module 08:**
  - numbers only from the supplied abstracts, recorded in facts.md;
  - single-author back-references;
  - thin bibliographies are not padded.
- **Module 11:**
  - the first restyle is round 0;
  - short texts accept a revision only on a 0.02 rise;
  - roadmap semicolons and the copy guard in excerpts.
- **Router:** restyling existing text means exemplars first, then module 06, then the dev-model loop; "first" is banned only as a novelty claim.
- **`check_paper.py`:** "section has no text" no longer fires on a section whose text sits in its subsections. It was tested on the T03 output and on a synthetic case. The T03 agent also claimed that `\input` files were not checked; a planted bad number was caught in all three places, so that claim was wrong.
- **`clayplot.fit_line`:** printed R² = 0.998 as 1.00. It now offers `{r2s}`, with three decimals when two would print 1.00; `{r2}` stays numeric for custom formats, and the T04 script still runs.
- **Quote check rerun:** 97%, 86%, 70%, 69% and 61% of quotes found in modules 01, 08, 03, 06 and 04 (README numbers corrected). The found counts did not change; the edits added only constructed examples.

**Not published:** T06's passages and rewrites come from the gitignored LLM drafts, so `tests/T06*` stays local. The scores above are the record.

**Progress:**

| Part | Done |
|---|---|
| Module tests | 100% |
| Skill | 88% |
| Docs | 70% |
| Overall | about 76% |

**Next:** the end-to-end test on Opus.

## 2026-12-13 and 2026-12-14

### Layout (user's decision)

`Clay/` is the repository and holds everything that belongs to Clay. Papers written with it live outside the repository, in a sibling folder `Papers/<paper>/`, and are not published. The end-to-end test paper is called "the private test paper" in every public file.

### End-to-end test, first result

- A complete paper (about 5,000 words, 8 sections, 7 figures, 3 tables) was written with LexiClay from the data of an unpublished user study.
- The student voice passed on the sealed model, but the advisor voice did not (0.78 against the bar of 0.90), and the blend was under 0.95.
- **User:** each author must reach 90% on the sealed model, and the evaluator is to be fixed where it misleads.

### Evaluator: format parity (`ingest.py`, `features.py`, `embed.py`, `models.py`)

**Finding.** The authors' papers are parsed from PDFs, while drafts and LLM negatives are parsed from LaTeX or Markdown. The two forms differed in ways that are unrelated to style:

| Difference | Genuine papers (PDF) | Drafts (LaTeX, Markdown) |
|---|---|---|
| Curly quotes and apostrophes | 49 per 100,000 characters | 0 |
| `REF` and `MATH` tokens | 0 | 47 and 58 per 10,000 words |
| Paragraphs that open "Figure 3 shows ..." | dropped as captions | kept |
| Line-numbered review manuscripts | one block per line; 2,470 of about 4,900 words lost | not affected |

`raw_curly_quotes` was a model feature. The finding started from a count that seemed to show the authors never use possessives; the count had looked only for straight apostrophes (with curly ones: 1.8 to 2.8 per 1,000 words for all authors).

**Fixes.**

- `norm_typo()` maps curly quotes, primes, the backtick, the minus sign, the en dash and hyphen variants to ASCII, one for one, before the vector features, the character features and the embeddings.
- `raw_curly_quotes` is excluded from the models.
- LaTeX ingest renders `\ref` as a number, `\autoref` and `\cref` as "Figure 1", `\cite{a,b}` as "[1, 2]", and inline math as a PDF shows it (`MATH` only for long formulas); `\input` is expanded three levels deep.
- PDF ingest merges single-line blocks back into paragraphs when at least half of the text blocks are single lines, and treats "Figure 3 shows ..." as body text ("Fig. 3. Title" stays a caption).
- Mathematical alphanumeric characters are normalized (NFKC).

**Rebuild** (`logs/rebuild_20261214.sh`, exit 0): 506 documents parsed again, copy guard index rebuilt, 1,122 files embedded again, dev and sealed models retrained, profiles, lexical lists, advice calibration and rules rebuilt.

**Check.** The LaTeX and the PDF of the same paper give a word-sequence similarity of 0.984 (digits masked) and the same scores (blend 0.937 and 0.935).

**Validation after the retrain** (held out by work family):

| Model | Student doc AUC | Advisor doc AUC | Blend doc AUC | Blend EER | Blend AUC vs LLM imitation |
|---|---|---|---|---|---|
| Dev | 0.992 | 0.983 | 0.994 | 0.012 | 0.763 |
| Sealed | 0.991 | 0.983 | 0.994 | 0.042 | 0.867 |

### Evaluator: attribution, word habits, gap

- `python -m clayvaluator attribute`: sentence occlusion with the full stacked model (logit of the chunk minus the logit without the sentence), plus per-word contributions of the two character n-gram classifiers. About 20 seconds for a paper.
- `python -m clayvaluator habits`: builds `models/habits.json`, the rates per 1,000 words of about 35 small word habits, with the 10th, 50th and 90th percentile of the student's first-author papers (19 documents) and of the advisor and lab papers from 2018 on (73 documents). The score report now has a section "Word habits outside the authors' ranges".
- `python -m clayvaluator gap`: dev score minus sealed score on the same texts. On 10 skill test outputs: +0.047 student, +0.112 advisor, +0.073 blend (`validation/results/gap_tests_20261214.csv`). The gap is +0.016 when the dev advisor score is at least 0.94 and 0.12 to 0.24 for mid-range text. Module 11 now asks for a dev advisor score of at least 0.96 in every section.

### Deep read of all 159 works

- **User:** read all papers closely; where the style changed over time, later papers win.
- Pilot: 2 works on Opus at max effort (about 292k tokens, 29.9 minutes).
- A run with one model at max effort for all 159 works ended at the 5-hour usage limit with 3 works done (1.43 million tokens).
- Tiered run (`workflows/deep-read-tiered.js`): 154 of 154 works, 12.1 million tokens, 32.7 minutes, no failures.

  | Tier | Papers | Works | Model, effort | Input |
  |---|---|---|---|---|
  | 1 | Student first-author | 7 | Fable, high | full text, 4 figures |
  | 2 | 2022 and later | 25 | Sonnet, high | full text, 2 figures |
  | 3 | 2015 to 2021 | 38 | Sonnet, medium | full text |
  | 4 | Before 2015 | 84 | Haiku, medium | voice notes only |

- Output: `analysis/anatomy/voice/<doc>.md` for all 159 works and `analysis/anatomy/<doc>.md` for 82 works.
- Synthesis (11 agents, about 696k tokens, 8.8 minutes): 8 tally agents (Sonnet for the two newest groups, Haiku for the rest) merged the notes into 266 recurring habits; one Sonnet agent compared them with the skill (34 habits already covered, 15 changes proposed); two Sonnet agents tried to refute each change against the notes (5 kept, 5 corrected, 5 dropped).
- The 10 surviving changes, applied to the modules by one Sonnet agent and reviewed by a second (about 194k tokens, 4.5 minutes; the review fixed 3 problems):
  - results prose names the x-axis breakpoints and leaves the y-values to figures and tables (module 03);
  - at most one or two headline tests in the prose, the rest in one table (module 03);
  - "ms" with a space in both voices for lab papers from 2024 on; spelled-out "milliseconds" is the lab's 2022-2023 form (module 06);
  - "Future work could ..." in both voices; "Our future work is to ..." is the older lab form (modules 06 and 07);
  - a recipe for papers that propose a network mechanism (module 01);
  - actor nouns for papers without human subjects (module 06);
  - the default outline for lab network and tool papers has no stand-alone Discussion (module 05);
  - related-work tense for the student: past for findings, present for what a technique does (module 08);
  - tool and demo titles use a spaced hyphen (module 05);
  - the paired form of the headline N, "Thirty-five (35) participants", is also the student's (module 06).

### Revision of the private test paper

Scores of the whole paper:

| Text | Model | Student | Advisor | Blend |
|---|---|---|---|---|
| First complete draft | sealed (retrained) | 0.976 | 0.749 | 0.885 |
| First complete draft | dev | 0.987 | 0.862 | 0.937 |
| After round 1 | dev | 0.980 | 0.939 | 0.964 |
| After round 2 | dev | 0.971 | 0.963 | 0.968 |
| After round 2 | sealed, the one read | 0.945 | 0.933 | 0.940 |
| After round 3 (final text) | dev | 0.982 | 0.962 | 0.974 |
| After round 3 (final text) | sealed, second read | 0.969 | 0.936 | 0.956 |

- A first attempt (8 writers at max effort) ended at the usage limit with nothing saved (about 668k tokens).
- **Round 1:** 8 section writers (Fable, high), each followed by a claim checker (Sonnet, medium); 16 of 16 agents finished; about 900k tokens; 10.3 minutes. 7 of 8 sections accepted. The discussion was rejected (student score under 0.90) and the original kept. The checkers restored hedges and removed added words in 4 sections.
- **Round 2:** 4 writers and 4 checkers on the 4 weakest sections; about 487k tokens; 9 minutes. Method accepted. Results gained advisor voice and lost student voice, so the round 1 and round 2 texts were mixed by paragraph.
- **Round 3, no model tokens:** a script loads the dev model once and tries paragraph mixes of the two results versions (33 mixes, about 12 minutes). The best mix raised the lowest student chunk from 0.89 to 0.96 with the advisor score unchanged.
- **Bars at the first sealed read (after round 2):** each author at least 0.90: met (0.945 and 0.933). Blend at least 0.95: missed by 0.010.
- **Second sealed read (user's approval, "sorry allow all"):** round 3 was chosen on dev only, and the rule is one sealed read, so the permission system blocked the second read until the user allowed it. The final text scores student 0.969, advisor 0.936, blend 0.956 (90% interval 0.944 to 0.968; percentile 66.7 among the authors' papers). `target.met` is true: all three bars, inside the genuine band, copy guard ok. Lowest chunk on sealed: advisor 0.86, student 0.94. Two reads make the sealed score a little less independent; the text between the reads was chosen without it.
- Mechanical checks on the final text: `check_revision.py` OK for every revised section, `check_paper.py` 0 errors, copy guard ok.
- Word habits of the first draft outside the authors' ranges: ", so" 3.1 per 1,000 words (authors 0 to 0.4), "it" 5.1 (0.6 to 3.4), "each" 8.2 (advisor 1.8 to 5.2), "we" 0.5 (1.5 to 6.1), numbers in running text 86.5 (21 to 50).

### ClayMark, the PDF marker (`marker/claymark/`, skill module 12)

- **User:** a third module that takes a PDF, marks the parts that deviate from Clay on a new copy of the PDF, and suggests new words, sentences, paragraphs and sections, figures included.
- `python -m claymark mark <pdf> --out <dir>` writes `marks.json`, `marks.md`, `report.json`, `suggestions.json`, `text/<section>.txt` and `figures/*.png`; the skill (module 12) fills `suggestions.json`; `python -m claymark render <pdf> <dir>` writes the marked PDF with report pages.
- Marks: sentence (highlight), word (squiggle), rule (underline), paragraph (margin line), section (note), figure and table (dashed box). Defaults: a sentence needs a log-odds effect of at least 0.40; at most 30% of a section; chunks at 0.95 or above are left alone; labels under 6 pt and captions under 6 words are flagged.
- Tests: the private test paper before revision (37 sentence, 47 word, 4 rule, 7 paragraph, 7 section, 7 figure, 3 table marks; 1 not placed), after round 1 (14 sentence marks) and the final text (3 sentence, 5 word, 2 rule, 1 section marks; 0 not placed); a published two-column lab paper with `--exclude` (91 marks, all on the right lines).
- Acceptance test: one fresh agent (Sonnet, medium; about 68k tokens) followed module 12 alone, wrote suggestions for 14 sentences, 7 paragraphs and 4 figures and rendered the PDF. It reported 12 problems with the procedure; all were addressed (paragraph numbers from a text index, full rule-mark text, text read out of tables skipped, section text files, figure facts, citation form, working folder).
- `marker/tests/test_claymark.py`: smoke tests on a PDF built in memory (locate, figure region, annotation); no model needed.

### Skill changes besides the deep-read changes

- `scripts/check_revision.py`: compares an original and a revised LaTeX section (numbers, with an allowance for numbers held by a table; cite keys; labels; refs; inputs; section titles; brace and environment balance; style bans).
- `scripts/revise_bundle.py --attr`: adds the sentence map and the word-habit table to a writer's bundle.
- `exemplars/both_<section>.md`: passages that score high for both authors.
- Module 11: attribution and bundles (Section 2), word habits (5.8), mixing two versions of a section by paragraph (5.9), the claim check by a second agent (6), the dev margin (5.6), one sealed read (8).

### Cost rule (user, 2026-12-14)

"try to save as much token as possible ... delegate easier task to cheaper models." Applied since: mechanical checks are scripts; Fable at high effort only for the hardest writing; Sonnet for mid work; Haiku for old papers and extraction; bundles of about 45 KB; at most 2 scoring runs inside an agent.

### Documents

- The README and `docs/AI_Collaboration/README.md` were written by agents that read the skill first (Fable, high) and checked against a sheet of facts by a second agent (Sonnet, medium). The run took 4 agents, about 446k tokens and 11.2 minutes. Dev scores of the drafts at the second scoring run: README blend 0.366 (student 0.170, advisor 0.660); AI-collaboration page blend 0.344 (student 0.236, advisor 0.506). The scores stay far below a paper's: the topic is software, and the pages hold tables, commands and verbatim prompts. The previous README scored 0.105.
- Workflow runs since the start: 32, with 27,095,276 subagent tokens. The user wrote 29 prompts. `docs/AI_Collaboration/PROMPTS.md` lists every developer prompt. `docs/index.html` is an illustrated overview with a second view on how AI was used.

**Progress:**

| Part | Done |
|---|---|
| Corpus | 100% |
| Deep read | 100% |
| Evaluator | 90% |
| Skill | 92% |
| PDF marker | 90% |
| Module tests | 100% |
| End-to-end test paper | 100% |
| Docs | 95% |
| Overall | about 94% |

**Next:** validation plots; hard negatives for the dev model only; rebuilding a held-out published paper end to end.

## 2026-12-14, finishing

**User:** "why is the projet not done 100% ... f=finish". The four next steps and the open items of every part were finished.

### Dev model: hard negatives (`evaluator/`)

- 8 hard negatives: drafts that Sonnet wrote with the skill itself for 8 of the authors' studies, which the previous dev model scored at 0.85 to 0.99 for the author they imitate. They go to the dev model only; the sealed model is unchanged.
- Retrained dev model, held out by work family:

| Profile | Doc AUC before | Doc AUC after | AUC vs. imitation before | AUC vs. imitation after |
|---|---|---|---|---|
| Student | 0.992 | 0.990 | 0.816 | 0.859 |
| Advisor | 0.983 | 0.979 | 0.784 | 0.779 |
| Blend | 0.994 | 0.992 | 0.763 | 0.855 |

- The blend EER rose from 0.012 to 0.044, as it now includes the hard negatives. Out of fold, the hard negatives still score 0.65 to 0.99 for the author they imitate: a draft written with the skill is hard to tell from the authors on style alone.
- Dev minus sealed for the same 10 test outputs halved: student +0.047 to +0.024, advisor +0.112 to +0.054, blend +0.073 to +0.036. The sealed means did not change.
- `train.py --exclude-work <doc>` holds out a whole work family (the paper and the drafts written from it); `score.py` raises a clear error when a text has nothing to score.

### Validation plots

- `scripts/plot_validation.py` writes four plots to `validation/plots/`: ROC by negative class, score distributions by group, reliability, AUC against text length.
- Sealed AUC per author: 0.99 to 1.00 against other researchers, 0.97 against generic drafts, 0.86 against imitation drafts. AUC 0.98 to 0.99 from 1 to 8 chunks, so a single section is ranked nearly as well as a whole paper.
- Expected calibration error 0.04 to 0.05, but a chunk with a dev student score of about 0.86 is the student's in only 16% of cases. Scores are rankings; the report gives each score with its percentile among the authors' papers.

### Research reports

- R2, R3 and R4 got their decision and reference sections (R2: D1-D9, R3: D1-D5, R4: D1-D10), and R3 notes "As built" where the build differs from the plan.

### Contrastive pairs (`exemplars/contrastive_pairs.md`)

- 24 pairs, three per section type: a generic LLM draft next to a genuine paragraph with the same facts, with notes on what changed. 16 pairs are the student's, 5 the advisor's and 3 the advisor's lab.
- The first notes had 7 of 24 pairs with a wrong section or voice. 11 pairs were replaced, and a second version was written. A script then checked every quote against its source, every voice against the corpus groups and all 48 module references, stripped corpus markup, and found one more voice label wrong (now the advisor's lab).
- The generic sides score student 0.935, advisor 0.328 and blend 0.693 on dev: the generic text passes the student profile but not the advisor's, and the blend catches it.
- Modules 06 and 11 and `SKILL.md` point to the pairs.

### Rules and modules

- 121 rules. NUM-YVAL-001 flags a results sentence that steps through y-values; VOICE-FUT-001 flags "Our future work is to", a lab form from 2020 to 2024 that no paper from 2025 or 2026 uses.
- Modules 06 and 10 disagreed on spaced en-dash asides. Measured, counting only asides with a word on both sides: the student's median is 4.4 per 1,000 words (1.6 to 3.0 in the 2026 papers) and the advisor's first-author median is 0.7. Both modules now say 2 to 3 per 1,000 words for a student-first paper and once or twice for an advisor-first paper.

### ClayMark

- Tables: the marker follows the table's horizontal rules down from the caption, so table text is not marked as prose and a figure under a table ends at the table.
- `marker/README.md` documents the marks, thresholds, outputs and the suggestion format. `marker/tests/`: 4 smoke tests and 7 tests of the selection logic, none needing a model.
- An agent wrote suggestions for the marks of the final text of the private test paper (5 rewrites, a discussion note and 5 general lines) and rendered the marked PDF. Marking the final text again, with the retrained dev model and the table fix, gives 4 sentence, 7 word, 1 rule, 0 paragraph, 1 section, 7 figure and 3 table marks; no sentence or rule mark falls inside a table.

### Held-out rebuild (`tests/rebuild/`)

- The student's FDG 2026 paper on frametime spikes in a 2D platformer was held out from both models (`dev_ho`, `sealed_ho`: the paper and its LLM drafts excluded). Held-out sealed: blend doc AUC 0.993.
- Study notes by an agent (Sonnet): 66 notes, 54 values, 21 references. Four writers (Fable, high) wrote the paper from the notes and the skill, each followed by a claim checker (Sonnet). The lead agent assembled the paper, cropped the paper's own figures and ran `check_paper.py`: 0 errors and 0 warnings once the 16 R² values of the paper's tables and the monitor resolution were added to `results.json` (71 values) and two citations of the authors' earlier work were made third person for anonymity.
- Three revision rounds on dev_ho, then one read on sealed_ho:

| Text | Model | Student | Advisor | Blend | Lowest chunk (S, A) |
|---|---|---|---|---|---|
| First complete draft | dev_ho | 0.988 | 0.952 | 0.974 | 0.955, 0.887 |
| After round 1 | dev_ho | 0.992 | 0.963 | 0.980 | 0.976, 0.945 |
| After round 2 | dev_ho | 0.992 | 0.971 | 0.984 | 0.981, 0.951 |
| After round 3, final | dev_ho | 0.992 | 0.973 | 0.985 | 0.981, 0.951 |
| Final, the single read | sealed_ho | 0.991 | 0.970 | 0.983 | 0.978, 0.944 |
| The original paper | dev_ho | 0.883 | 0.638 | 0.785 | |
| The original paper | sealed_ho | 0.887 | 0.601 | 0.773 | |

- Round 1 kept the related work, method and results; the limitations were rejected (student score fell by 0.125). Round 2 kept the related work, method and discussion. Round 3 used no model tokens: `mix_search.py` scored 343 paragraph mixes of the limitations and 256 of the discussion; one limitations mix raised the advisor score from 0.383 to 0.813 with the student score unchanged. The stop rule ended the loop (gains 0.0036 and 0.0006).
- `select_round.py` first ranked by the capped blend alone and picked a combination with a worse lowest chunk by 0.0002 of blend; it now ranks by the lowest chunk first, and no author's section score may fall by more than 0.02.
- The original scores lower than the rebuild (20th percentile of the authors' papers for the blend): the copy guard ignores 19 of its sentences that repeat the student's earlier papers word for word, and a text revised against the dev model moves toward the center of the profile. A score measures closeness to the profile, not authorship.
- Overlap with the original: 66 shared 7-word sequences (1.5%); the longest run is 15 words, from a slot template of module 05.
- **Leaks.** The keyword filter removed 124 lines that named the paper, but about 6 lines of the paper without its name reached the first writers (4 slot templates, 2 quotes). In round 1, the discussion bundle held 3 paragraphs (162 words) of the original's discussion; the writer reported it, and the revision was discarded. Every later bundle went through `clean_bundles.py`, which drops a line with 2 or more 7-word sequences found in the paper and in no other paper by the authors. The skill's own statistics and exemplars still include the paper.

### Consistency check of the documents

- Two readers (Sonnet, medium), one bundle each: 130,199 tokens in 1.6 minutes (`workflows/clay-docs-critic.js`). They reported 11 inconsistencies; each was checked against the run records and this log, and all 11 were fixed.
- Three runs of 2026-12-04 had stopped at the usage limit (the corpus-analysis completion, the first LLM-negatives run and the first module wave), so the AI-collaboration page now counts 5 usage-limit stops and not 2. The two LLM-negatives runs used Opus, Sonnet and Haiku per job, so their 1,444,473 tokens move to the mixed runs in its Table 3. The second module wave had 8 agents in 5 runs (1, 1, 2, 2, 2; 834,942 tokens), not the 9 writers of the wave summary above.
- Smaller fixes: the prompt count (32 with P32 "cont"), the step count (13), the ClayMark mark rule (an effect of more than 0.40, per author), the T05 band in R3 (10th-90th), the date labels of two steps on the web page, and two wordings.
- The private-string scan before the commit found two marker test strings taken from the private test paper. They were replaced with synthetic text; neither was ever committed.

### Cost

- 7 workflow runs with 47 agents used 3,380,519 subagent tokens: finishing 1,033,563 (17 agents), pair notes 237,939, replaced pairs 101,777, pairs second version 119,296, rebuild 584,796, rebuild round 1 744,477, rebuild round 2 558,671. The consistency check used 130,199 more (2 agents).
- Workflow runs since the start: 40, with 30,605,994 subagent tokens. The user wrote 32 prompts.

**Progress:**

| Part | Done |
|---|---|
| Corpus | 100% |
| Deep read | 100% |
| Evaluator | 100% |
| Skill | 100% |
| PDF marker | 100% |
| Module tests | 100% |
| End-to-end test paper | 100% |
| Held-out rebuild | 100% |
| Docs | 100% |
| Overall | 100% |
