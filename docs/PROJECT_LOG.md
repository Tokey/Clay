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

### Advice calibration (`stylecheck/calibrate.py`)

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

### Rules (`scripts/build_rules.py` → `skill/clay-paper-writer/rules/rules.yaml`)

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
