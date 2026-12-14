# Module 11: Revise with ClayValuator

Purpose: take a draft that passes `scripts/check_paper.py` and revise it until it reads like the authors, using ClayValuator's report.
Revisions are local (one passage or one rule at a time), each is scored, and a revision is kept only if the score rises and nothing breaks.
It does not cover first drafting (05-08), figures (04) or the build (09).

## Contents

1. When to run it
2. Running ClayValuator
3. Reading the report
4. One round, in priority order
5. How to fix each kind of action (5.6 a lagging author, 5.7 register)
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

Two more commands support a round:

```bash
python -m clayvaluator attribute <paper_dir>/main.tex --model dev --json eval/attr.json --md eval/attr.md
python scripts/revise_bundle.py ... --attr eval/attr.json
```

- `attribute` removes one sentence at a time from its 500-word chunk and scores the chunk again with the full model. A sentence with a negative value for an author lowers that author's score; the words listed under it are the ones the character n-gram classifiers count against the author. It takes about 20 seconds for a paper. `--profile claypool` or `--profile tokey` sorts by one author.
- `revise_bundle.py --attr` puts the sentence map and the word-habit table (Section 5.8) into the bundle for a section writer, so the writer needs no scoring run to find the weak sentences.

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
| `chunks` | Every 500-word window: `blend`, `tokey`, `claypool`, `sections`, `paras`, `first` words, `pulls` (the features that lowered it, with signed z, weighted 0.6 student and 0.4 advisor) and `pulls_by_profile` (the same for each author alone) | Find the weakest passages |
| `findings` | Every rule hit: `rule_id`, `severity`, `level`, `message`, `suggestion`, `why`, `section`, `para`, `sent`, `match`, `src` (file:line) | Exact places to fix |
| `advice_doc`, `advice_sections` | Interpretable features outside the authors' 5th-95th percentile band, with direction and severity | Global habits to change |
| `advice_profile` | Present when one author is under 0.90: features outside THAT author's band, for the document and for each section where that author is under 0.90, with the range that fits both authors ("aim for") | What to change for the lagging author (Section 5.6) |
| `habits` | Rates per 1,000 words of about 35 small word habits (", so", "it", "each", "we", "show", "that", "=", colons, numbers in running text) that lie outside the 10th-90th percentile of the student's first-author papers or of the advisor's papers from 2018 on, for the document and for each section | Habits to change across a section (Section 5.8) |
| `lexical` | `overused` words (rate here vs. the authors') and `missing` common author words | Word-level fixes, last |
| `actions` | All of the above merged and sorted by `priority` (0 = first) | The work list for a round |

Action kinds and priorities:

| Priority | Kind | Meaning |
|---|---|---|
| 0 | copy | Sentences overlap the authors' papers by 7-word runs. They were ignored for scoring. |
| 1 | rule (error) | A MUST rule fired, e.g. an em dash or a banned word. |
| 2 | chunk | A 500-word passage scores below 0.80 blend, or either author is under 0.90 in it. The advice is for the lagging author. |
| 3 | stat-advisor, stat-student | A feature outside the lagging author's own band (from `advice_profile`). |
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
3. Register findings (VOICE-REG-001), across the whole paper in one round (Section 5.7). They are warnings, but they come first: a draft outside the authors' register scores low in every passage, and passage rewrites cannot fix it.
4. The lowest chunk (priority 2), one passage per round. Rewrite the next chunk in the next round.
5. Section and document stats with severity at least 3 (priorities 3 and 4), the lagging author's items first.
6. Rule warnings (priority 4), then the remaining stats and lexical items.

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
| VOICE-REG-001 register outside the authors' range | Section 5.7: restore the authors' academic register across the paper |
| TELL-LEXI-* banned or limited word | The replacement in the message; module 10 lists them all |

Fix a rule everywhere it fired in the same round. Then re-run the linter (the score run does it) and check that the count went to 0.

### 5.3 Low-scoring passages (chunks)

1. Find the passage: `where` gives the section(s), the paragraph range and the first words.
2. Read its `pulls`. A positive z means "too much" of a feature, a negative z "too little". Typical pulls: boosters, modal verbs, parentheses, sentence length, passive share, citations per sentence.
3. Open 2-3 exemplars of the same move: `exemplars/both_<section>.md` first (passages that score high for both authors), then `exemplars/<section>.md` (student) and `exemplars/advisor_<section>.md` for the advisor's form. Use the plan's move label for that paragraph (module 05) to pick them.
   Where an attribution map exists (Section 2), start with the sentences that have the most negative values and leave the sentences with positive values as they are.
4. Rewrite the passage paragraph by paragraph. Keep each paragraph's move, facts, numbers, citations and figure references. Change sentence shapes, openings, the order of information inside the sentence, hedges and connectives until they match the exemplars' habits.
5. Keep the length within 10% of the original. A rewrite that adds new claims or detail is not a style revision.

When `pulls` is empty ("no single feature stands out"), the passage differs in word choice and sentence shape as a whole. Rewrite it from the exemplars as in step 4, and pay most attention to how sentences open and how results are stated (module 06). `exemplars/contrastive_pairs.md` puts a generic draft next to an authors' paragraph for each section type; if the passage shares the generic draft's habits, those are the ones to change.

### 5.4 Feature bands (stats)

- The `detail` gives the band ("typical p05-p95 (median)") and the paper's value; the `message` says what to change.
- Change the habit across the whole section or document, not one sentence: for "too many parentheses", move asides into their own sentences throughout; for "sentences too long", split the longest ones.
- Move the value toward the median, not just inside the band edge.

### 5.5 Words (lexical)

- Overused: replace or cut the word everywhere it is not needed. Use the authors' plain choice (module 06, module 10).
- Missing: use an author word only where it is the natural choice. Never add a word only to raise its count.

### 5.6 A lagging author

The usual case: the student score is at 0.95 or more and the advisor score is under 0.90. The blend hides it (0.6 x 0.99 + 0.4 x 0.60 = 0.83), and so does the blend-weighted advice, because the student's band dominates.

1. Read `sections` for the advisor score per section and `chunks` for the passages where `claypool` is under 0.90. Work on the lowest section first.
2. Use `advice_profile` and each chunk's `pulls_by_profile.claypool`. They list only changes that do not cost the student score: a feature is skipped when the student's band points the other way. Move each value into the "aim for" range, which lies inside both authors' bands.
3. Open `exemplars/both_<section>.md` first, then `exemplars/advisor_<section>.md` next to the student exemplars. Keep the student's structure and moves (module 05); take from the advisor what the two share and the draft lacks. Module 06, Section 9 lists where the two differ: present tense for what a figure shows and for prior work, a definition sentence before a figure paragraph, "since" and sentence-initial subordinators, more citations per paragraph, fewer decimals.
4. Do not turn the paper into the advisor's: the student score must stay at or above 0.90 (Section 6).
5. Aim higher than the bar on the dev model. On the skill's own test outputs the dev model scored the advisor 0.11 higher than the sealed model on average, and 0.12 to 0.24 higher for mid-range text; the gap shrank to 0.02 once the dev advisor score reached 0.94. Revise until the advisor score is at least 0.96 on dev in every section and no 500-word chunk is under 0.92 for either author.

### 5.7 Register (VOICE-REG-001)

The finding names the feature, its value and the authors' range. The usual cause is over-simplified prose: every long word swapped for a short one, every noun phrase turned into a clause, and every statistic written into the running text.

| Finding | Fix across the whole paper |
|---|---|
| Word length or long-word share too low; reading ease too high | Write in the authors' academic register. Keep "performance", "significantly", "participants", "evaluation", "degradation", "approximately". Join clipped sentences into the authors' medium-length ones (module 06, Section 2.1). |
| Nominalizations too low | Use the noun forms the authors use: "the selection of ...", "the improvement in ...", "the evaluation shows ...". |
| Numbers per 100 words too high | Keep the key values in the prose (the size of the main effect, the test for the headline result) and move the rest to a table or a figure. Outside Results, a paragraph rarely needs more than two or three numbers. |
| Adjectives too low | Describe conditions and effects with the authors' adjectives: higher, lower, significant, average, different, overall, subjective. |

After the rewrite, the numbers, citations and claims must be unchanged (Section 6), and the register finding must be gone.

### 5.8 Word habits

The `habits` table lists small words and marks whose rate is outside the authors' ranges. A draft can pass every rule and still carry them, since each one is ordinary English. In one first draft the table showed ", so" at 3.1 per 1,000 words (the authors: 0 to 0.4), "it" at 5.1 (0.6 to 3.4), "each" at 8.2 (advisor: 1.8 to 5.2), "we" at 0.5 (1.5 to 6.1) and numbers in the running text at 86.5 (21 to 50).

- Fix a habit across the whole section, not in one sentence, and move the rate toward the middle of the range.
- ", so" becomes "thus" or "hence" at the start of the clause, or a sentence that opens with "Since"; "it" becomes the noun; "each" becomes "every", "the individual" or a plural; a method step in the passive becomes "we" plus an active verb where the authors would write it.
- A flag marked "for advisor" or "for student" applies to that author only. Skip it when the other author's range points the other way.
- A high number load is fixed as in Section 5.7: keep the headline values in the prose and move the rest to a table.

### 5.9 Two versions of a section

When two revisions of a section each help one author and cost the other (for example, round 1 keeps the student at 0.95 with the advisor at 0.90, and round 2 lifts the advisor to 0.95 while the student falls to 0.85), do not ask for a third rewrite. Mix the two by paragraph:

1. Check that both versions have the same paragraphs in the same order.
2. Load the dev model once in a script (`Evaluator(root, model="dev")`), start from one version, and swap one paragraph at a time for its counterpart; keep a swap when the whole-paper score rises. Score with the chunk values capped at 0.97, so the weak chunks decide and not the strong ones.
3. Two passes over the paragraphs are enough. The search uses no model tokens; 33 mixes took about 12 minutes on one paper.
4. Read the winning mix once for consistency (the same notation for statistics in neighboring paragraphs), run `check_revision.py` and `check_paper.py`, and accept it by the rules of Section 6.

In the test paper, the mix raised the lowest student chunk from 0.89 to 0.96 with the advisor score unchanged.

## 6. Accepting or rejecting a revision

Keep a revision only if all of these hold. Otherwise restore the previous text.

1. `scores.blend.score` rose by at least 0.005, or a priority 0-1 item was fixed with the blend not lower than before. When one author is under 0.90 (Section 5.6), the lagging author's score must rise by at least 0.01 with the blend not lower than before.
2. Neither `scores.tokey.score` nor `scores.claypool.score` fell by more than 0.02, and an author that was at or above 0.90 stays there.
3. The number of rule errors did not rise, and the copy guard is still ok.
4. `check_paper.py` still reports 0 errors.
5. The set of numbers, `\cite` keys and `\ref` labels in the revised text is the same as before. `python scripts/check_revision.py <original.tex> <revised.tex> --tables <table files>` compares them and also checks labels, `\input` lines, section titles, brace and environment balance, and the style bans; it must end with `OK`. A number may leave a sentence only if a table or figure holds it (`--tables` allows these).
6. A second agent that did not write the revision compares it with the original, claim by claim: a hedge that was dropped ("likely", "approximately"), a strength word that was added ("very", "clearly"), or a cause stated where the original gave an association is restored before the revision is scored.

A revision that raises the score by changing content (a number, a claim, a citation) is rejected even if every check passes.

## 7. What never to do for a score

- Change, drop or add a fact, number, citation, figure or claim.
- Copy or closely paraphrase an exemplar sentence. The copy guard ignores such text, and the authors would recognize it.
- Insert the authors' topic words (game names, "QoE", "latency") where the study does not need them.
- Pad with filler, or cut needed content, to move a length feature.
- Score the text with any other tool or detector, or tune it against one. ClayValuator measures closeness to these two authors; nothing else is a target.

## 8. Stopping and the final score

Stop when the first of these happens:

- `target.met` is true on the dev model and the margin of Section 5.6, step 5 is reached (advisor at least 0.96 on dev in every section, no chunk under 0.92);
- 5 rounds are done;
- 2 rounds in a row gained less than 0.005 blend.

Then:

1. Run `check_paper.py` one last time and build the PDF (module 09).
2. Report the dev scores: blend, student and advisor with their 90% intervals, the percentile, `target`, and the top 5 remaining actions.
3. The final score comes from the sealed model, which the revision loop never sees: `python -m clayvaluator score <paper_dir>/main.tex --model sealed --json eval/final.json`. The lead or the user runs it once, after the loop ends; do not revise against it. A second sealed read after more revision is a new decision for the user, since every extra read makes the sealed score a little less independent.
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
- [ ] Copy guard ok; 0 rule errors; no register finding (VOICE-REG-001).
- [ ] Each author at or above 0.90, or the lagging author's remaining `advice_profile` items reported.
- [ ] No number, citation, reference or claim changed during revision: `check_revision.py` ends with `OK` for every revised section, and a second agent compared the claims.
- [ ] No word habit outside both authors' ranges (Section 5.8).
- [ ] Stopped on `target.met`, 5 rounds, or 2 flat rounds; remaining top actions reported.
- [ ] Final sealed score run once, after the loop, and reported with its interval and percentile.
