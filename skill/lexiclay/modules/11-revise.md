# Module 11: Revise with ClayValuator

Purpose: take a draft that passes `scripts/check_paper.py` and revise it until it reads like the authors, using ClayValuator's report.
Revisions are local (one passage or one rule at a time), each is scored, and a revision is kept only if the score rises and nothing breaks.
It does not cover first drafting (05-08), figures (04) or the build (09).

## Contents

1. When to run it
2. Running ClayValuator
3. Reading the report
4. One round, in priority order
5. How to fix each kind of action
6. Accepting or rejecting a revision
7. What never to do for a score
8. Stopping and the final score
9. Short texts and single sections
10. Revision log
11. Checklist

---

## 1. When to run it

- Only after `python scripts/check_paper.py <paper_dir>` reports 0 errors. Style work on a draft with wrong numbers or missing citations is wasted: the fixes come first.
- On the whole paper once all sections exist. A paper under 1,500 words is marked `inconclusive` (Section 9).
- After every accepted revision, run `check_paper.py` again. A revision that breaks a check is rejected (Section 6).

## 2. Running ClayValuator

From the `evaluator/` folder of the repository:

```bash
python -m clayvaluator score <paper_dir>/main.tex --json <paper_dir>/eval/r0.json --md <paper_dir>/eval/r0.md
```

- Input: `main.tex` (with `\input{sections/...}` one level deep), or a `.md`, `.txt` or `.pdf` file. Line numbers in the report point to the `.tex` file and line.
- `--model auto` (default) uses the dev model, `models/clayvaluator_dev.joblib`. The revision loop always uses the dev model.
- `--html out.html` writes a view with every flagged sentence highlighted; useful for a human reader, not needed by an agent.
- `--exclude <doc_id>` is only for scoring one of the authors' own corpus papers. Never use it on a new paper.
- One run takes about 15 seconds. Save every report as `eval/r<round>.json`; Section 10 needs them.

## 3. Reading the report

The JSON report has these parts. Read `target` and `actions` first; the rest explains them.

| Key | What it holds | How to use it |
|---|---|---|
| `scores.blend` | 0.6 × student + 0.4 × advisor, with `score`, a 90% interval and `percentile` among the authors' genuine papers | The number the target is about |
| `scores.tokey` | Calibrated P(student wrote it) | Must reach 0.90 |
| `scores.claypool` | Calibrated P(advisor or his lab wrote it) | Must reach 0.90 |
| `scores.claypool_first` | Advisor's first-author papers only | Information only |
| `target` | `blend_ge_95`, `tokey_ge_90`, `claypool_ge_90`, `inside_genuine_band` (percentile at least 25), `copy_guard_ok`, and `met` | Stop when `met` is true |
| `copy_guard` | `status` (ok, reuse, copying), `max_containment`, `dropped` sentences | Any status other than ok is fixed first |
| `sections` | Score per section type with at least 150 words | Find the weakest section |
| `chunks` | Every 500-word window: `blend`, `tokey`, `claypool`, `sections`, `paras`, `first` words, and `pulls` (the features that lowered it, with signed z) | Find the weakest passages |
| `findings` | Every rule hit: `rule_id`, `severity`, `level`, `message`, `suggestion`, `why`, `section`, `para`, `sent`, `match`, `src` (file:line) | Exact places to fix |
| `advice_doc`, `advice_sections` | Interpretable features outside the authors' 5th-95th percentile band, with direction and severity | Global habits to change |
| `lexical` | `overused` words (rate here vs. the authors') and `missing` common author words | Word-level fixes, last |
| `actions` | All of the above merged and sorted by `priority` (0 = first) | The work list for a round |

Action kinds and priorities:

| Priority | Kind | Meaning |
|---|---|---|
| 0 | copy | Sentences overlap the authors' papers by 7-word runs. They were ignored for scoring. |
| 1 | rule (error) | A MUST rule fired, e.g. an em dash or a banned word. |
| 2 | chunk | A 500-word passage scores below 0.80 blend. |
| 3 / 5 | stat (document) | A document-level feature is far outside the authors' band (3 when the weighted severity is at least 3). |
| 4 / 6 | stat (section) | The same, inside one section. |
| 4 | rule (warning) | A SHOULD rule fired, e.g. a long sentence. |
| 5 | lexical (overused) | A general-English word used far more often than the authors use it. |
| 7 | rule (info) | Information, e.g. a one-sentence paragraph. |
| 8 | lexical (missing) | Common author words that are absent. Use only where they fit. |

A stat action with `conflict: true` means the student's and the advisor's bands point in opposite directions. Skip it.

## 4. One round, in priority order

A round handles one level of the list, from the top, and is scored as a whole:

1. Copy guard hits (priority 0).
2. All rule errors (priority 1), one rule at a time across the paper.
3. The lowest chunk (priority 2), one passage per round. Rewrite the next chunk in the next round.
4. Section and document stats with severity at least 3 (priorities 3 and 4).
5. Rule warnings (priority 4), then the remaining stats and lexical items.

Do not mix levels in one round: when a round mixes a passage rewrite with rule fixes, the score change cannot be attributed and a bad edit hides behind a good one. The first restyle of a passage (module 06 with exemplars) is round 0 and is scored as a whole; the one-level rule applies from round 1.

## 5. How to fix each kind of action

### 5.1 Copy

- Rewrite the flagged sentences in new words and keep every fact, number and citation. The guard ignores those sentences, so they add nothing to the score until rewritten.
- The cause is almost always an exemplar copied too closely. Re-read the exemplar for its moves and sentence shapes, close it, and write the sentence again.

### 5.2 Rules

Apply the rule's `suggestion` at the `src` location. The most frequent ones:

| Rule | Fix |
|---|---|
| VOICE-PUNCT-001 em dash | A comma, parentheses, or two sentences |
| TELL-SHAPE (label and colon opener, "This highlights", "not just X but Y") | State the content as a plain sentence with its subject first |
| NUM-STAT-001 "p < .05" | "p < 0.05" (leading zero) |
| NUM-UNIT-001 "fps" for frame rate | "f/s" ("FPS" stays only as first-person shooter) |
| VOICE-PERS-002 too many "we"/"our" | Use the passive for method steps ("Participants played ..."), or the study, game or figure as the subject |
| FIG-REF-001 "Fig." in running text | "Figure 4" |
| STRUCT-005 sentence over 48 words | Split at the "and", "which" or "while" that starts the second idea |
| STRUCT-001 no roadmap | Add the roadmap paragraph of module 05, Section 6 |
| TELL-LEXI-* banned or limited word | The replacement in the message; module 10 lists them all |

Fix a rule everywhere it fired in the same round. Then re-run the linter (the score run does it) and check that the count went to 0.

### 5.3 Low-scoring passages (chunks)

1. Find the passage: `where` gives the section(s), the paragraph range and the first words.
2. Read its `pulls`. A positive z means "too much" of a feature, a negative z "too little". Typical pulls: boosters, modal verbs, parentheses, sentence length, passive share, citations per sentence.
3. Open 2-3 exemplars of the same move: `exemplars/<section>.md` (student), and `exemplars/advisor_<section>.md` for the advisor's form. Use the plan's move label for that paragraph (module 05) to pick them.
4. Rewrite the passage paragraph by paragraph. Keep each paragraph's move, facts, numbers, citations and figure references. Change sentence shapes, openings, the order of information inside the sentence, hedges and connectives until they match the exemplars' habits.
5. Keep the length within 10% of the original. A rewrite that adds new claims or detail is not a style revision.

When `pulls` is empty ("no single feature stands out"), the passage differs in word choice and sentence shape as a whole. Rewrite it from the exemplars as in step 4, and pay most attention to how sentences open and how results are stated (module 06).

### 5.4 Feature bands (stats)

- The `detail` gives the band ("typical p05-p95 (median)") and the paper's value; the `message` says what to change.
- Change the habit across the whole section or document, not one sentence: for "too many parentheses", move asides into their own sentences throughout; for "sentences too long", split the longest ones.
- Move the value toward the median, not just inside the band edge.

### 5.5 Words (lexical)

- Overused: replace or cut the word everywhere it is not needed. Use the authors' plain choice (module 06, module 10).
- Missing: use an author word only where it is the natural choice. Never add a word only to raise its count.

## 6. Accepting or rejecting a revision

Keep a revision only if all of these hold. Otherwise restore the previous text.

1. `scores.blend.score` rose by at least 0.005, or a priority 0-1 item was fixed with the blend not lower than before.
2. Neither `scores.tokey.score` nor `scores.claypool.score` fell by more than 0.02.
3. The number of rule errors did not rise, and the copy guard is still ok.
4. `check_paper.py` still reports 0 errors.
5. The set of numbers, `\cite` keys and `\ref` labels in the revised text is the same as before (compare the before and after lists; `check_paper.py --json` lists none of them as new errors).

A revision that raises the score by changing content (a number, a claim, a citation) is rejected even if every check passes.

## 7. What never to do for a score

- Change, drop or add a fact, number, citation, figure or claim.
- Copy or closely paraphrase an exemplar sentence. The copy guard ignores such text, and the authors would recognize it.
- Insert the authors' topic words (game names, "QoE", "latency") where the study does not need them.
- Pad with filler, or cut needed content, to move a length feature.
- Score the text with any other tool or detector, or tune it against one. ClayValuator measures closeness to these two authors; nothing else is a target.

## 8. Stopping and the final score

Stop when the first of these happens:

- `target.met` is true on the dev model;
- 5 rounds are done;
- 2 rounds in a row gained less than 0.005 blend.

Then:

1. Run `check_paper.py` one last time and build the PDF (module 09).
2. Report the dev scores: blend, student and advisor with their 90% intervals, the percentile, `target`, and the top 5 remaining actions.
3. The final score comes from the sealed model, which the revision loop never sees: `python -m clayvaluator score <paper_dir>/main.tex --model sealed --json eval/final.json`. The lead or the user runs it after the loop ends; do not revise against it.
4. State the limits plainly: the evaluator separates the authors from other human researchers almost perfectly, but it does not yet reliably separate them from LLM text written in their style. A high score is necessary, not sufficient; the authors' own reading is the final judge.

## 9. Short texts and single sections

- Under 1,500 words the report sets `inconclusive: true`; the probability is unreliable. Use the rules and the stat advice, not the score.
- `sections` scores only section types with at least 150 words; `chunks` need about 500 words.
- To revise one section alone, score a file with only that section and treat the result as a guide. The paper-level score decides acceptance.
- On a text under 1,500 words, accept a revision only if the blend rises by at least 0.02 (smaller steps are within the noise of short texts), or a rule or stat item is fixed without lowering it.
- In an excerpt, the roadmap's semicolons inflate the semicolon rate, and the copy guard removes the fixed roadmap lead-in ("The rest of this paper is organized as follows"). Both are expected: in a whole paper they disappear into the totals. Do not reword the roadmap for an excerpt's score.
- Abstracts are too short to score alone: check them against module 05 (Section 5: one paragraph, 110-200 words, the move order) and the rules.

## 10. Revision log

Keep `eval/revisions.md`, one row per revision:

| Round | Kind | Where | Change in one line | Blend before | After | Student | Advisor | Kept |
|---|---|---|---|---|---|---|---|---|
| 1 | rule | all sections | 7 em dashes removed | 0.871 | 0.874 | 0.991 | 0.700 | yes |
| 2 | chunk | Results P31-P36 | rewrote 6 paragraphs from exemplar results moves | 0.874 | 0.902 | 0.995 | 0.762 | yes |

The figures in these two rows are an example of the format, not results. The log lets the user see what changed and why, and lets a later round avoid repeating a rejected edit.

## 11. Checklist

- [ ] `check_paper.py` reports 0 errors before round 1 and after every kept revision.
- [ ] Every round handles one priority level; each kept revision is in `eval/revisions.md` with before and after scores.
- [ ] Copy guard ok; 0 rule errors.
- [ ] No number, citation, reference or claim changed during revision.
- [ ] Stopped on `target.met`, 5 rounds, or 2 flat rounds; remaining top actions reported.
- [ ] Final sealed score run once, after the loop, and reported with its interval and percentile.
