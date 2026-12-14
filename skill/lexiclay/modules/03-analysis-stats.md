# Module 03: Analysis and statistics

Tells an agent what to compute from a study's data, in what order, and how to write every number the student's way (default) or the advisor's way.
Every number the paper cites must come from code through analysis/results.json (Section 3); the prose never computes, rounds from memory or invents a value.
Evidence: anatomy notes on 27 papers (12 student first-author, 15 advisor first-author or lab); counts such as "4 of 12" refer to these papers, and "(inferred)" marks a rule the papers do not show directly.

## Contents

0. How to use this module
1. Evidence base, paper key and defaults
   - 1.1 Paper key
   - 1.2 What the 27 papers compute
   - 1.3 Analysis package by study type
   - 1.4 Defaults this module sets
2. The analysis pipeline
   - 2.1 Step 1: Check the manipulation and the testbed
   - 2.2 Step 2: Clean the data and record exclusions
   - 2.3 Step 3: Compute derived measures
   - 2.4 Step 4: Aggregate to the unit of analysis
   - 2.5 Step 5: Descriptive statistics
   - 2.6 Step 6: Inferential tests
   - 2.7 Step 7: Effect sizes and practical size
   - 2.8 Step 8: Fits, models and R²
   - 2.9 Step 9: Thresholds: knee, acceptability, JND
   - 2.10 Step 10: Secondary analyses
   - 2.11 What the corpus never does
3. The results.json contract
   - 3.1 The rule
   - 3.2 File layout and schema
   - 3.3 Entry kinds with examples
   - 3.4 Comparisons computed in code
   - 3.5 Rounding and approximators
   - 3.6 Reconciliation checks
   - 3.7 Minimal helper and trace check
4. Reporting formats
   - 4.1 Master table
   - 4.2 p-values
   - 4.3 Test statistics
   - 4.4 Effect sizes and take-aways
   - 4.5 Fits, model parameters and correlation
   - 4.6 Means, SDs and CIs
   - 4.7 Percents, differences and multiples
   - 4.8 Units in results text
   - 4.9 Digits and words in results
   - 4.10 Tables of statistics
5. Order of results and how a result paragraph is built
   - 5.1 Section order
   - 5.2 The student result paragraph
   - 5.3 The advisor result paragraph
   - 5.4 Significance subsection
   - 5.5 Demographics paragraph
   - 5.6 Acceptability and threshold paragraph
   - 5.7 Model paragraph
   - 5.8 Comparison with prior work
   - 5.9 How many numbers go in the prose
6. Significance wording and hedging
   - 6.1 When "significant" may appear
   - 6.2 Significant results
   - 6.3 Non-significant results
   - 6.4 Readings from plots without tests
   - 6.5 Magnitude words
   - 6.6 Hedging causes, scope and generality
   - 6.7 Corpus errors not to copy
7. Checklist

## 0. How to use this module

- Inputs: facts.md and the study config (design, N, levels, rounds, measures; Module 01), the raw logs (one CSV per participant or per round), and the figure slots in plan.yaml (Module 05).
- Outputs: analysis scripts, analysis/results.json, figures drawn from the same summaries (scripts/clayplot.py, Module 04), and the Results text (Sections 4-6 here; move map in Module 05; sentence style in Module 06).
- Work order: run the steps of Section 2 in order; write each number into results.json when it is computed; draft Results only after results.json is complete; run the Section 7 checklist; then hand over to Module 11.
- Look elsewhere for: verbatim phrases (Module 07, headings "Reporting results and numbers" and "Statistical reporting"), chart types and captions (Module 04), section budgets (Module 05), number style outside Results (Module 06), banned words (Module 10).
- Student vs advisor: write the student's form unless the user says the advisor is first author or the paper extends an advisor paper (inferred). When the student's own papers disagree, the 2026 papers decide (S-fps500, S-spike26, S-i3d26).
- Templates use {slots}. Fill the slots from results.json; never paste a quoted example into a paper (Module 11 removes 7-word overlaps with the corpus).

## 1. Evidence base, paper key and defaults

### 1.1 Paper key

Short ids used in every example below. [P#] in a citation is the paragraph id in the anatomy notes.

Student (first author), 12 papers:

| Short id | Paper id | Kind | Analysis it reports |
|---|---|---|---|
| S-fps500 | C-Jour-2026_fps-500-tomm-26 | journal extension | Welch's t-tests on adjacent pairs, Cohen's d, Bonferroni, linear fits with R², cross-study overlay |
| S-demopeek | T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s- | demo | one table of mean ± 95% CI, no tests |
| S-atd24 | T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho | user study | unpaired t-tests, CDF, fraction acceptable |
| S-peek24 | T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag | user study | one-way ANOVA, t-tests, Cohen's d with word labels, Bonferroni |
| S-laststand | T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St | demo | one plot of means with 95% CI |
| S-atd26 | T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc | three user studies | means with 95% CI, relative percent of means, CDF, no named tests |
| S-spike26 | T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual | user study | one-way ANOVA, per-task R², acceptability thresholds |
| S-i3d26 | T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte | user study | paired t-tests, dz, Bonferroni, z-score trimming |
| S-thesis | T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada | MS thesis | means with 95% CI, CDF, no tests |
| S-nossdav25 | T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players- | workshop paper | means with 95% CI, linear fits with R² |
| S-leadrush | T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies- | game and dataset | means with 95% CI, no tests |
| S-timing25 | T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet | user study | means with 95% CI, sigmoid and exponential fits with R² |

Advisor (first author or lab), 15 papers:

| Short id | Paper id | Kind | Analysis it reports |
|---|---|---|---|
| A-persp09 | C-Conf-2009_perspective | user study | 90% CIs, significance read from CI overlap |
| A-deadline10 | C-Conf-2010_precision-deadline-mmsys | bot experiment | descriptive tables and lines only |
| A-cloud14 | C-Conf-2014_cloud-games | two user studies | Friedman test, linear fits with R², normalized overlay |
| A-twitch15 | C-Conf-2015_twitch-tv | measurement | medians, CDF and CCDF |
| A-delay16 | C-Conf-2016_delay-action-ism | user study | regression on standardized data (adjusted R², F, p), correlation |
| A-bbr18 | C-Conf-2018_bbr-prime | simulation | descriptive only |
| A-csgo21 | C-Conf-2021_csgo-lag-21 (lab) | user study | data cleaning, regressions on condition means (R², p), Pearson R |
| A-stream22 | C-Conf-2022_game-stream-imc-22 (lab) | measurement | means with SD, CI shading across runs |
| A-nav22 | C-Conf-2022_nav-chi-22 (lab) | user study | regressions (R², p), two-sample KS test, Weibull fits |
| A-fvar23 | C-Conf-2023_frame-variation-chi-23 (lab) | user study | one-way ANOVA, Bonferroni t-tests, linear fits, acceptability |
| A-fvar24 | C-Conf-2024_frame-variation-mmsys-24 (lab) | QoE models | adjusted R², 10-fold and leave-one-out validation |
| A-load24 | C-Conf-2024_game-load-fdg-24 (lab) | user study and measurement | Pearson R, R², RMSE, acceptability threshold |
| A-reflex25 | C-Conf-2025_reflex-qomex-25 (lab) | tool | per-user means, boxplots |
| A-dragon13 | C-Jour-2013_dragonfly-projects | course evaluation | percentages and means |
| A-motion20 | C-Jour-2020_delay-motion-tomm | user study and comparison | 3-factor ANOVA table, R² of fits |

### 1.2 What the 27 papers compute

| Technique | Student (of 12) | Advisor (of 15) | Papers |
|---|---|---|---|
| Means with 95% CI as error bars or shading | 12 | 8 | advisor exceptions: 90% CI (A-persp09), standard error bars (A-cloud14), no intervals (A-deadline10, A-twitch15, A-bbr18, A-reflex25, A-dragon13) |
| Mean (SD) table with a legend sentence | 8 | 6 | S-fps500, S-atd24, S-atd26, S-spike26, S-i3d26, S-thesis, S-nossdav25, S-timing25; A-csgo21, A-stream22, A-nav22, A-fvar23, A-fvar24, A-load24 |
| Inline (M = x, SD = y) | 9 | 1 | the advisor writes "(mean 3.4)"; A-fvar23 is the one exception |
| Any named test or p-value | 5 | 6 | S-fps500, S-atd24, S-peek24, S-spike26, S-i3d26; A-cloud14, A-delay16, A-motion20, A-csgo21, A-nav22, A-fvar23 |
| t-tests | 4 | 1 | Welch (S-fps500), unpaired (S-atd24, S-peek24), paired (S-i3d26); pairwise with Bonferroni (A-fvar23) |
| ANOVA | 2 | 2 | one-way (S-peek24, S-spike26, A-fvar23), 3-factor (A-motion20) |
| Fit with R² | 4 | 8 | S-fps500, S-spike26, S-nossdav25, S-timing25; A-cloud14, A-delay16, A-motion20, A-csgo21, A-nav22, A-fvar23, A-fvar24, A-load24 |
| p-value for a regression | 0 | 3 | A-delay16, A-csgo21, A-nav22 |
| Correlation coefficient | 0 | 3 | A-delay16, A-csgo21, A-load24 |
| Standardized effect size | 3 | 0 | S-fps500 (d), S-peek24 (d with labels), S-i3d26 (dz) |
| Change per 10 ms, per 100 ms or per minute | 0 | 4 | A-cloud14, A-csgo21, A-nav22, A-load24 |
| Bonferroni correction | 3 | 1 | S-fps500, S-peek24, S-i3d26; A-fvar23 |
| Acceptability analysis with thresholds | 3 | 2 | S-atd24, S-spike26, S-timing25; A-fvar23, A-load24 |
| CDF or CCDF of a measure | 3 | 3 | S-atd24, S-atd26, S-thesis; A-twitch15, A-nav22, A-motion20 |
| CI bounds printed as numbers | 2 | 0 | "±" tables in S-demopeek and S-peek24 |
| Exclusions with counts | 2 | 2 | S-i3d26, S-thesis; A-csgo21, A-motion20 |
| Measured testbed or manipulation values | 7 | 3 | achieved levels (S-fps500, S-nossdav25, S-i3d26, S-timing25), system latency (S-peek24, S-spike26, S-thesis); base latency (A-csgo21, A-nav22, A-fvar23) |
| Normalization across games, studies or weapons | 2 | 5 | S-fps500, S-spike26; A-cloud14, A-delay16, A-csgo21, A-stream22, A-fvar23 |
| "significant" with no reported test | 3 | 5 | S-atd26, S-thesis, S-spike26 (pairwise claim); A-deadline10, A-delay16, A-bbr18, A-dragon13, A-motion20 |
| No test of any kind | 7 | 9 | S-demopeek, S-laststand, S-atd26, S-thesis, S-nossdav25, S-leadrush, S-timing25; A-persp09, A-deadline10, A-twitch15, A-bbr18, A-stream22, A-fvar24, A-load24, A-reflex25, A-dragon13 |
| Mixed model, power analysis, normality check, chi-square | 0 | 0 | none |

### 1.3 Analysis package by study type

Study types are defined in Module 01. Pick the row, then run the steps it names.

| Study type | Compute | Corpus basis |
|---|---|---|
| Controlled user study, full paper or journal | Steps 1-10 with tests, effect sizes and at least one fit | tests in S-fps500, S-peek24, S-spike26, S-i3d26; A-csgo21, A-nav22, A-fvar23 |
| Game or system demo with example results | means with 95% CI in one figure or table, metric definitions, one trend sentence; no tests; never "significant" | S-demopeek, S-laststand, S-leadrush (3 of 3) |
| Short or workshop study | Steps 1-5, fits with R², thresholds; tests optional | S-nossdav25, S-timing25 |
| Journal extension | the conference analysis, plus tests on every adjacent pair, effect sizes, behavior and a cross-study comparison | S-fps500 extends S-nossdav25 |
| Measurement study | medians, means with SD, CDF or CCDF, CI shading across runs; no tests | A-twitch15, A-stream22, A-bbr18 |
| QoE model paper | fits per game and pooled, adjusted R², RMSE, 10-fold and leave-one-out validation | A-fvar24, A-load24 |
| Tool paper | per-user means, boxplots per study; no tests | A-reflex25 |

### 1.4 Defaults this module sets

- Confidence level: 95%, t-based, across participants. Never 90% CIs or standard-error bars (the student uses 95% in 12 of 12 papers).
- Unit of analysis: one mean per participant per condition (inferred; the S-i3d26 tests have df = N - 1 = 20, and clayplot.summarize averages per participant first).
- Tests: required for a controlled user study with a Results section; left out of demos (Section 1.3).
- Inferential statistics are limited (2025-2026 default, see Section 4.4): at most one or two headline tests per paper in the prose, every other test in one table. The full package for a primary DV (an omnibus ANOVA, planned paired contrasts with a Bonferroni correction, Cohen's d or dz for each significant contrast; S-spike26, S-fps500, S-i3d26, inferred) is the 2024 and journal-extension form: use it only for a student user-study paper that needs a contrast family, and put its numbers in a table. Network, tool and system papers and advisor-voice drafts use medians, quartiles, ratios, R² of a fit, 95% confidence intervals and graded words instead.
- Trend summary: a linear or exponential fit through the condition means, with R².
- Practical size: a band word or shape word with the x-axis breakpoints named (2025-2026 student default; Section 5.2); a relative percent of means or both endpoint values only for a threshold or a ratio, rounded with "about"; change per 10 ms or per 100 ms (advisor).
- Formats follow Section 4; wording follows Section 6.

## 2. The analysis pipeline

Run the steps in order. Each step says what to compute, when it applies, and which results.json entries it writes (Section 3). Steps 1-5 apply to every paper with data; Steps 6-10 depend on the design (Module 01).

### 2.1 Step 1: Check the manipulation and the testbed

Compute, for each condition, the achieved mean, SD, minimum and maximum of the manipulated variable from the game logs (frame rate, frame time, spike duration, added latency), and the measured base latency of the system (10 trials with a 1000 f/s camera in S-peek24, P35).

- Placement. Student: the Hardware part of Methods (S-fps500, S-nossdav25, S-timing25) or the first item of the Analysis section (S-i3d26, Table 3). Advisor: Methods (A-csgo21, A-nav22, A-fvar23).
- Achieved levels, one decimal, in the level's unit: "For the 75 ms, 225 ms and 675 ms spikes, all three conditions show means of 75.0 ms, 225.0 ms, and 675.0 ms, respectively." (S-timing25, P28)
- Spread as an SD range across levels: "Lower frame rates (7 to 75 f/s) had standard deviations of 0.00 to 0.01" (S-fps500, P46)
- Deviation from target as a percent: "differences are 0.007% for reload 75 ms" (S-timing25, P28)
- End with what the check rules out: "Mean frame rates stayed between 119.3–119.98 f/s with almost no variance, confirming that only the injected spikes affected smoothness" (S-i3d26, P42), or "This shows the hardware maintained the intended frame rates." (S-nossdav25, P33)
- System latency, student template: "The input latency of the hardware was measured {k} times, yielding an average of {m} ms, ranging from a low of {lo} ms to a high of {hi} ms with a standard deviation of {sd} ms." (the form of S-peek24 P35, S-spike26 P40, S-thesis P122)
- System latency, advisor (lab 2022-2023 form with milliseconds spelled out; from 2024 write "ms", Section 4.8): "an average base latency of 25.2 milliseconds (ms), with a standard deviation of 2.8 milliseconds" (A-csgo21, P31)
- Confederate check (advisor; use it when one human opponent plays every participant): regress the opponent's score on participant order and report p, "The p value of the linear regression is 0.54" (A-nav22, P50).
- Logged end-to-end values. When the logs hold the total latency (base plus added) and the design level is the added part, compare like with like: take the base as the mean at the 0 ms level (or the separate base measurement), subtract it from each level's mean, and report the deviation from the added level. Store the base, the per-level means and the deviations as entries, and say in one clause how the base was taken.
- results.json: check.{variable}.{level}.mean, .sd, .min, .max; check.latency.mean, .min, .max, .sd with n = trials.

### 2.2 Step 2: Clean the data and record exclusions

Corpus: excluded data are counted in 2 of 12 student papers (S-i3d26, S-thesis) and 2 of 15 advisor papers (A-csgo21, A-motion20). The other 23 say nothing.

- Drop practice rounds and say so in Methods: "Data from the practice round was discarded." (A-csgo21, P49)
- Drop incomplete sessions with a count and a reason: "38 participants completed the study but 3 user sessions were discarded due to the incompleteness of the testing play" (S-thesis, P169)
- Trim reaction-time samples by z-score (student): "Outliers were removed by excluding reaction time samples with an absolute z-score greater than 3." (S-i3d26, P43)
- Or by a fixed cut-off with a guessed cause (advisor): "out of the 430 reaction time trials, 3 were extremely long – over 700 milliseconds – perhaps because the user’s attention wandered." (A-csgo21, P58)
- Drop rounds whose logs are cut short (A-csgo21: 17 of 1075 rounds "considerably shorter than the 4 minute round time", P59).
- Take failed trials out of the main analysis and analyze them as errors elsewhere: "removed from analysis in this section, but are analyzed in Section 5" (A-motion20, P54).
- Template: "For the {data}, out of {total} {units}, {k} {criterion}. These {k} {units} are removed from the {analysis}." Add ", possibly because {reason}" only when facts.md or the logs give the reason (hard rule 1). A guessed cause that no source supports is an invented fact: state the criterion and stop.
- When nothing is removed, write it: "No participants or rounds were excluded." (inferred; 10 of 12 student papers leave it unsaid, and reviewers ask).
- Placement. Student: one or two sentences in Demographics (S-thesis P169, S-i3d26 P43). Advisor: a "Data Cleaning" subsection before the results (A-csgo21, Section 4.2). Default: the student placement; a subsection only when 3 or more rules apply (inferred).
- results.json: one count entry per rule (value, of, criterion, reason), plus design.n_analyzed.

### 2.3 Step 3: Compute derived measures

Define each measure once in code and reuse that function for figures, tests and text.

| Measure | Compute | Define it in the text as | Source |
|---|---|---|---|
| Accuracy | hits / shots fired × 100 | "shots hit versus shots fired, reported as a percent" | S-fps500, P53 |
| Score | the game's scoring rule | "Players earn 10 points per hit and 100 points per kill but lose 100 points per death." | S-fps500, P32 |
| Score (commercial game) | the game's formula | "score = 2 × kills + assists" | A-csgo21, P60 |
| Success rate | successes / maximum possible × 100 | "converting the ratio of actual successes to maximum possible successes into a percentage" | S-spike26, P42 |
| Score percent | points / maximum points × 100 | "A score percent above 50 means the participant won" | A-nav22, P53 |
| Win delta | win % of role A minus win % of role B | "calculated as the peeker’s win percentage minus the defender’s win percentage" | S-demopeek, P11 |
| Mouse movement | camera rotation summed over the round, in degrees (or degrees/s) | "degrees of in-game camera rotation accumulated over the round" | S-fps500, P63 |
| Per-minute rate | count / round length in seconds × 60 | "divided by the round length (40 seconds) multiplied by 60" | A-nav22, P61 |
| Reaction time | mean of 10 trials minus the measured local latency | "averaged then reduced by the local system latency (26.2 ms)" | S-peek24, P40 |
| Composite QoE | reverse-code the negative items, then average | "we flip the ratings of question 1 and 2 ... and compute an overall average" | A-csgo21, P71 |
| Inverted rating | 6 minus the rating on a 1-5 scale (formula inferred) | "which is then inverted to calculate the QoE" | S-atd26, P72 |
| Frame time | 1000 / frame rate, in ms, rounded to 1 decimal | "45 f/s (22.2 ms)" | S-spike26, P11 |
| Frame rate floor | 95th-percentile frame time converted to f/s | "selecting the top 5th-percentile value and converting that to a frame rate" | A-fvar23, P49 |
| Fraction acceptable | yes answers / all answers, per bin | "An acceptable fraction of 1 means the experience was acceptable to all users" | A-fvar23, P54 |

Rules:
- Give the unit, and give the direction when lower is better: "Note, for Neverball, the lower the time, the better." (A-cloud14, P43)
- Normalize only to compare across games, studies or weapons (5 of 15 advisor and 2 of 12 student papers). Forms: 0 (worst) to 1 (best) (A-cloud14 P47, A-delay16); percent of the target frame rate (A-fvar23, P50); ratio to the overall mean with a worked example, "So, a user with a value of 1.2 is 20% better than average with that weapon" (A-csgo21, P75); percent change from a reference level, "with completion times inverted so that higher values mean better performance" (S-fps500, P68).
- Do not normalize when baselines agree, and say why: base QoE means of 4.2-4.3 "do not need to be normalized to an individual game baseline" (A-fvar24, P56).
- Skill groups: split players by average session score into three groups (S-fps500, P57). Compute the cut points in code (tertiles, inferred) and store each group's n.
- Bins: 10 equal-width bins for a continuous predictor (S-fps500, P63 and P65); 0.5-point QoE bins for acceptability (S-spike26, S-timing25, A-load24).

### 2.4 Step 4: Aggregate to the unit of analysis

- Default (inferred; follows S-i3d26 and clayplot.summarize(unit="participant")): average the rounds of one participant in one condition into one value; compute condition means, SDs and 95% CIs across participants; run paired tests on these values (df = N - 1).
- Corpus practice not to copy: 4 of the 5 student papers with tests treated rounds or encounters as independent samples (S-fps500, df 117-174 from 88 rounds per level; S-peek24, df up to 12258 from pooled encounters; S-spike26, F(3, 976); S-atd24, unpaired tests pooled over latency levels). A reviewer can recompute df from N and see it.
- Exception: when each trial is an event of interest and the paper defines it as the unit (S-peek24 defines the "encounter" as the unit, P49), test on trials and add the per-participant result in one sentence (inferred).
- Advisor regressions use one point per condition (5 means in A-csgo21, 9 in A-nav22, 30 in A-fvar24). Write "fits the mean values" (A-csgo21, P62), not "fits the data", and give the number of points (inferred).
- Give n and its unit wherever a statistic appears: "Each slope is fit from 88 per-round observations (44 players × 2 rounds) at that frame rate" (S-fps500, P65)
- Comparisons between studies or games use one value per participant: "We compute the reaction time for each user as the mean of their Reflex samples." (A-reflex25, P33)

### 2.5 Step 5: Descriptive statistics

Compute these for every measure before any test. They feed the figures (Module 04), the tables and the text.

- Per condition, from the per-participant values of Step 4: n, mean, SD, median, and the 95% CI of the mean. The CI is t-based: mean ± t(0.975, N - 1) × SD / sqrt(N). Never a standard error bar, never a 90% CI (the student uses 95% in 12 of 12 papers; A-persp09 uses 90%, A-cloud14 standard error: do not copy).
- Store each as one descriptive entry with value, sd, ci, n and n_unit (Section 3.3). The text may cite the mean and SD; the CI is drawn, and its bounds go into a table only when a reader needs them (S-demopeek and S-peek24 print them as "x ± y" with the gloss "The ± after each is a 95% confidence interval bound.").
- Measures that are ratios (accuracy, success rate, win percentage): average the per-participant ratios, not the pooled hits over pooled shots (inferred; keeps the unit of analysis the participant). Say which in the metric definition.
- Median: report it only beside a skewed count or a duration (S-i3d26 gives the spikes per round as "M= 27.96 (SD= 4.04, Median = 28)"); for heavy-tailed measurements the median replaces the mean (A-twitch15, measurement study).
- Distribution plots: CDF of a per-participant or per-round measure when a mean hides a split (S-atd24, S-atd26, S-thesis: QoE and delay-on time); CCDF with log axes for heavy tails (A-twitch15). The long-tail test is visual: "By visual inspection, the duration distribution in Figure 2 appears to be long-tailed." (A-twitch15, P20)
- Boxplots when the point is the population spread across studies or games (A-reflex25, A-csgo21 demographics): quartiles, median, whiskers to min-max, a marker for the mean.

Demographics (always, for a user study).
- Compute N, age M, SD, min and max, gender counts, self-rated gaming and FPS skill (1-5) M and SD, and the sample's own reaction-time mean. Student form: "The average participant age was about 21 years (M = 21.6, SD = 5.5), ranging from 18 to 38 years old" (S-fps500, P48).
- Reaction time as a sample check: "Reaction times were quick (M = 211.9 ms, SD = 47.6), typical of experienced gamers." (S-spike26, P38)
- Advisor form drops the SD: "(mean 3.6)" (A-fvar23, P38); a mean and median are acceptable for age (A-delay16).
- results.json: n_participants (count), age_mean, age_sd, age_min, age_max, gender_male, gender_female, skill_gaming_mean (all descriptive or count).

Measurement and bot studies (no participants).
- Descriptive unit is the run or the trace: mean with SD across runs, with the CI shaded across runs (A-stream22); medians and CDFs per stream (A-twitch15). State the number of runs on every curve (inferred).

What a descriptive step must not do: no p-value, no "significant", no causal word. Those come in Step 6 and Section 6.

### 2.6 Step 6: Inferential tests

Run tests only for a controlled user study (Section 1.3). Decide the family of tests before looking at results and write it into the analysis script as a list; the paper then states the count.

Choose the test by design (the corpus mostly shows unpaired tests on within-subjects data, so the within-subjects defaults below are inferred from S-i3d26, the one paper that tests paired values).

| Design and data | Omnibus | Follow-up contrasts | Corpus basis |
|---|---|---|---|
| Within-subjects, 3 or more levels, interval-like DV | one-way within-subjects (repeated-measures) ANOVA, F(k - 1, (k - 1)(N - 1)) | paired t-tests, Bonferroni | S-peek24 names "one-way within-subjects ANOVA"; S-i3d26 paired t-tests (inferred combination) |
| Within-subjects, 2 levels | none | one paired t-test, df = N - 1 | S-i3d26, t(20) |
| Between-subjects groups or independent runs | one-way ANOVA | Welch t-tests, Bonferroni | S-fps500 (Welch), S-spike26 (one-way ANOVA) |
| Ordinal QoE ratings, repeated | Friedman test | pairwise Wilcoxon signed-rank with correction (inferred) | A-cloud14 reports only the Friedman p |
| Two samples of a continuous measure, shape comparison | two-sample Kolmogorov-Smirnov | none | A-nav22 |
| Several factors crossed | factorial ANOVA table (F, p per factor and interaction) | none required | A-motion20, 3 factors |
| Measure is a trend over levels | linear or exponential fit (Step 8) | none | A-csgo21, A-nav22 |

Rules.
- Welch, not Student, for any unpaired comparison. Reason given in the paper: "variances differ across conditions" (S-fps500, P54). State it in one sentence.
- Alpha is 0.05 and is stated once in the analysis paragraph; add "at α = 0.05" after the first test (S-atd24 and S-peek24 repeat it after every test; once is enough).
- Contrast families. Adjacent pairs of an ordered scale (S-fps500: 11 pairs per metric, so the Bonferroni alpha is 0.05 / 11 ≈ 0.0045); or every level against the baseline (S-i3d26: 0 ms vs 675 ms). Adjacent pairs find where the curve stops improving (Step 9); baseline contrasts find the first level that hurts. Pick one per DV and say which.
- Bonferroni: multiply p by the number of contrasts in the family (cap at 1) or divide alpha; store the family size in correction ("Bonferroni (11 comparisons)"). Report which results survive: "With 11 comparisons per metric, a Bonferroni correction (α≈0.0045) only drops the 45 vs. 60 f/s QoE result, while the rest still stand." (S-fps500, P55) A corrected p goes in parentheses: "and remains significant with a Bonferroni correction (p= .0057)." (S-i3d26, P54)
- Run the same family on every primary DV (QoE, score, accuracy), so Table 2 of the paper has one block per metric (S-fps500).
- Test one DV per sentence, in the order the figures show them (Section 5).
- Friedman wording: "The Friedman test was applied to the results, using a null hypothesis that the means for every trial are equal" (A-cloud14, P41); then "The test was statistically significant at p=0.002, indicating latency affected user QoE." (A-cloud14, P41)
- KS wording (A-nav22): a statistic D, a p, and the reading that the samples are consistent with one distribution at the 5% level.
- Confederate or order checks use a regression p (A-nav22: "The p value of the linear regression is 0.54", P50).
- Test on per-participant values (Step 4). When a corpus paper used pooled rounds, its df came out at 117-174 or 12258; ours is N - 1 or, for F, (k - 1) and (k - 1)(N - 1).
- One test package per DV. A QoE rating averaged over 2 or more rounds per participant per condition is analyzed with the default ANOVA package, as S-spike26 and S-fps500 do. Use the Friedman row only when each participant gives a single ordinal rating per condition. Do not run both families on one DV: a second family doubles the tests the paper must report.
- Sphericity (inferred, the corpus never reports it): when Mauchly's test has p < 0.05, report the Greenhouse-Geisser corrected df and say so in one clause.
- Never run a test whose result the paper will not report. Never report a test that code did not write to results.json.
- results.json: one test entry per contrast (value = the statistic, stat_name, df, p, test, correction, of = the two condition means); one test entry per omnibus F. Name: {measure}_{test}_{a}_vs_{b}, e.g. score_welch_45_vs_60 (Section 3.2).

### 2.7 Step 7: Effect sizes and practical size

Two kinds. A standardized effect says how large the difference is against the spread; a practical effect says what it means in the game's own units. The student's 2024 papers use both (d plus relative percent of means); the 2025-2026 student papers and the advisor mostly use only the practical one, and print a standardized effect only for the one headline test of a user-study paper (Section 4.4). Compute and store the standardized effect for every tested contrast, but do not print it for every test.

Standardized.
- Paired contrast: dz = mean of the paired differences / SD of the paired differences (S-i3d26). Independent contrast: Cohen's d with the pooled SD (S-fps500, S-peek24). ANOVA: partial eta squared, eta2p (inferred; no corpus paper reports one). Write it in the ANOVA's statistics, "F(4, 96) = 111.81, p < 0.001, η²p = 0.82" (LaTeX $\eta^2_p$), two decimals, never spelled out as "a partial eta squared of". Bands for its word label (Cohen): 0.01 small, 0.06 medium, 0.14 and above large; a label is optional, since the omnibus effect is rarely the point of the paragraph. Correlation and fits: r or R².
- Compute for every tested contrast and store it; print it in a table for significant contrasts (S-fps500 table shows "-" for the rest) and in the prose only for the headline test (Section 4.4).
- Sign: positive when the second-named condition has the higher mean, and the same sign in text and table (S-i3d26 prints dz negative in the text and positive in Table 5 for one direction; do not copy).
- Word labels (S-peek24 uses them; S-fps500 and S-i3d26 label rarely): use fixed bands, so labels are checkable. |d| below 0.2 very small; 0.2 to below 0.5 small; 0.5 to below 0.8 medium; 0.8 and above large. These are Cohen's conventions (inferred as the default; S-peek24 labels 0.74 medium and 0.85 large and 0.13 small, which is close but not the same).
- Form: "The effect size was {label}, with a Cohen's d of {d}." (S-peek24, P50-P51 and P57, d to 2 decimals) or "with a medium effect size (dz= −0.66)" (S-i3d26, P54).
- Tiny effects on huge N: label them as such. S-peek24 pairs a significant p = 0.03 with "very small" (d = 0.04); keep that pairing, it is honest.

Practical.
- Relative percent of means between two levels: (b - a) / a × 100, as a comparison entry (Section 3.4). Student sentence: "is 25% greater than the mean QoE with fixed time delay" (S-atd26, P72).
- Both endpoints with the unit: "Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms" (S-i3d26, P54); this is the 2024 student form when a test follows. In 2025-2026 results prose name only the x-axis breakpoints (Section 5.2) and keep the y-values in the figure or table.
- Slope per unit of the manipulation, as a take-away (advisor): "a decrease in latency by 10 ms improves overall accuracy by 0.8 percent" (A-csgo21, P67); "decreases player QoE by 0.5 points on a 5-point scale" (A-nav22, per 100 ms). Compute the slope times the step (10 ms or 100 ms or one minute) in code.
- Translate into game terms once per paper: "an equivalent of 5 additional kills or 10 additional assists in a 4 minute game" (A-csgo21, P82). Compute from the scoring rule, not from memory.
- Fold changes for large ratios: "3-fold", "5x longer" (A-delay16, A-motion20). Use only when the ratio is 2 or more.
- Percent versus percentage points: an accuracy drop from 48% to 44% is 4 points absolute and 8.3% relative; the endpoints form avoids the ambiguity, and otherwise write which one with the % sign (Section 3.5) (A-csgo21 calls a percentage-point gain "percent improvement" and defines it; do not leave it undefined).
- results.json: effect entries use kind "test" with the effect object (name, value) on the test, or kind "effect" for one on its own; practical effects are comparison entries.

### 2.8 Step 8: Fits, models and R²

Fit through the condition means, one point per level (advisor practice: 5 points in A-csgo21, 9 in A-nav22, 30 in A-fvar24; student practice in S-nossdav25, S-timing25, S-fps500). Store the number of points.

Pick the model by the shape of the curve, not by the best R² (inferred):

| Shape | Model | Corpus use |
|---|---|---|
| Steady change per unit | linear: y = a + b x | latency vs accuracy, score, QoE (A-csgo21, A-nav22, A-cloud14); QoE vs mouse movement (S-nossdav25, S-fps500) |
| Fast change then flattening | exponential, or logarithmic | spike magnitude vs QoE (S-timing25, R² 0.99 for reload, 0.93 for mouse speed); prior-work curves (A-cloud14) |
| Step between two plateaus | sigmoid or logistic | spike duration (S-timing25: "The sigmoid model has a steep slope, with k = 3.47 and a high R2 of 0.998.") |
| Distribution of a measure | Weibull | A-nav22 |
| Several predictors | multiple linear regression, adjusted R² | A-delay16 ("Fitting a regression model to the standardized data yields an adjusted R2 of 0.97, F-stat 328 and p < 2.2 × 10−16."), A-fvar23, A-fvar24, A-load24 |

Rules.
- Report R² to two decimals (three only when the value is 0.995 or above and the extra digit matters: "0.998", S-timing25). Report adjusted R² when there are 2 or more predictors (A-load24, A-fvar24, A-delay16).
- Report a regression p only for a linear fit through condition means, and state the points: "with an R2 of 0.93 and p < .001" (A-nav22, P54). With 5 points, p is fragile; say so in one clause when df = 3 (inferred).
- Report bad fits as they are: "(R2 = −0.01 where slope = -0.004 and intercept = 4.0)" (S-timing25, P42); a negative R² is kept with its sign (A-fvar23). A bad fit is a result: it says the predictor does not explain the measure ("nearly 0", S-spike26).
- Compare a pooled model with per-condition models by R²: "a combined exponential model that pools all actions performs much worse, with an R2 of 0.51" (S-timing25, P42). Always fit both when the paper pools.
- Models for prediction (QoE model papers): compute adjusted R², RMSE and a validation. A-fvar24 uses 10-fold and leave-one-out cross-validation; A-load24 ranks five model variants by adjusted R² and RMSE (Table 3). Report training and validation values side by side and name the folds.
- Standardize predictors when units differ (A-delay16) and say so; do not normalize when baselines agree (Step 3).
- Slope units: per step of the manipulation that readers use ("per 10 ms", "per minute", "per 10k degrees of mouse movement", S-nossdav25). Store params in the entry (slope, intercept, k) at the precision of Section 3.5.
- Show the fit on the figure with its R² in the legend (S-nossdav25, A-fvar23: "R²=0.99"), and cite the same value in the text. One entry, two uses.
- Cross-study overlays: rescale each curve (0 to 1 in A-cloud14, % change from the best level in S-fps500), then plot on one axis. The rescaling function lives in code.
- results.json: one fit entry per fit (model, params, r2, n = points, n_unit "conditions", conditions); a regression p goes in p; an effect object {name: "R2"} is optional because r2 exists.

### 2.9 Step 9: Thresholds: knee, acceptability, JND

Three threshold questions, three computations. Each result is a threshold entry (value, unit, conditions, note on the rule used).

Knee (the level beyond which more of the manipulation brings no gain).
- Corpus practice is a verbal reading of the curve ("improves sharply", "levels out", "noticeable flattening", S-nossdav25) backed by the adjacent-pair tests: "30 vs. 45 f/s is close (p = 0.055), and nothing above it has a statistically significant difference." (S-fps500, P55)
- Compute it as a rule in code (inferred): the lowest level from which all adjacent contrasts are non-significant after correction; or the level where the fitted curve reaches 90% of its asymptote. State which rule you used. Report the knee with its unit and what lies above it ("statistically significant through five consecutive transitions", S-fps500).
- Read it from the means, not from a single noisy pair; mention the nearest non-significant pair's p.

Acceptability (the QoE or rating below which players find the experience unacceptable).
- Data: each rating paired with the acceptable or unacceptable answer (S-atd24, S-spike26, S-timing25, A-fvar23, A-load24).
- Compute the fraction acceptable (or unacceptable) in 0.5-point QoE bins, with a 95% CI and n per bin (A-fvar23, Fig. 16). The fraction is a proportion 0 to 1 (S-atd24: "Fraction Acceptable"; "Acceptance rates increased from 0 to 0.6").
- Threshold: the QoE at which the fraction acceptable crosses 0.5, or a fixed QoE of 3.5 (A-load24 uses "(average QoE 3.5+)"). Project the threshold onto the manipulation through the fitted model: A-load24 converts the 3.5 threshold to 27 s and 33 s of load time; A-fvar23 projects thresholds onto the floor model.
- Report the manipulation value, not only the QoE: "QoE of 3.5 is reached at {x} {unit} ({lo} to {hi} {unit} across {games})" (inferred template).

JND (just-noticeable difference; not in the 27 papers' analyses, so every rule here is inferred).
- Data: forced-choice or same-different trials per level pair, per participant.
- Compute the proportion detected at each difference, fit a logistic or Weibull psychometric function, and take the difference at 75% detection (2AFC) or the level halfway between chance and 1 as the JND, with a bootstrap 95% CI over participants.
- Report as "{x} {unit}, 95% CI [{lo}, {hi}]", with the criterion named and n participants. Give the JND in the same unit as the manipulation, and as a percent of the baseline when levels are multiplicative. A figure of the psychometric curve with the criterion line accompanies it (Module 04).
- Do not call an acceptability threshold or a knee a JND.

### 2.10 Step 10: Secondary analyses

Run these after the primary DVs, in this order, only when the design supports them. Each gets its own paragraph and figure (Section 5).

1. Secondary measures of the same manipulation: score after QoE, accuracy after score (S-fps500); fairness as score then accuracy (S-thesis); per-item QoE (A-csgo21 plots each survey item by weapon and reads the CI overlap by eye).
2. Behavior: total mouse movement per round in degrees (or degrees/s) against the manipulation; a trendline; the slope of QoE on mouse movement at each level (S-fps500, S-nossdav25). "computed as the total degrees moved averaged across all users and all rounds with 95% confidence intervals" (S-nossdav25, P37).
3. Player groups: tertile split of players by average session score (S-fps500, Step 3); plot each group's curve and compare them; report group n. Play-style groups appear as means with CIs without a fit (A-csgo21).
4. Per-game or per-task breakdowns: one fit per game or task with its R² (S-spike26 per-task R²; A-fvar23 per game), then the pooled fit.
5. Order or learning checks (inferred): a regression of the DV on round index to show no drift.
6. Hardware or system effects when the measurement study includes them: bars with 95% CI for CPU generation, GPU and storage (A-load24).
7. Cross-study comparison: tabulate each study's design and key numbers (S-fps500, Table 3), rescale the results, overlay them (S-fps500 Fig. 12-13, A-cloud14 Fig. 8, A-delay16 Fig. 9), and state where the new curve agrees or differs. Compute from the prior studies' published numbers or data; every digitized value goes in facts.md with its source (inferred).
8. Normalization across games, weapons or users: per-user normalized scatter with Pearson R (A-csgo21); say what is divided by what.
9. Likert items and yes/no items: report each item's mean or fraction per condition; the thesis left Yes/No items unanalyzed, which a reviewer notices.

Each analysis writes entries in the same naming pattern (Section 3.2) and the same comparison entries (Section 3.4).

### 2.11 What the corpus never does

None of the 27 papers uses a mixed-effects model, a power analysis, a normality check, a chi-square test, or a sphericity correction. None reports a confidence interval for an effect size, a Bayes factor or an odds ratio. Student papers print CI bounds as numbers in 2 of 12 papers only.

For each, the default is below; follow the default unless the study type needs more (inferred).
- Normality: do not report a Shapiro-Wilk test. Welch and paired t-tests on N of 20 or more are robust; when N is under 20 or the DV is a bounded rating, use the Wilcoxon signed-rank or Friedman test and say why in one sentence.
- Power: do not report a post-hoc power. If the design chose N in advance, give the reasoning in Module 01's protocol (pilot, similar N in prior studies).
- Mixed models: not needed when Step 4 aggregates to one value per participant per condition.
- Chi-square: use only for a count table (for example gender by group); then report chi2(df) = x.xx, p = x. The schema supports it (stat_name chi2).
- Omitting these is a limit. The paper acknowledges the power and the sample in the limitations (Module 05), in the corpus's own hedge style (Section 6.6).

Also never do, as a matter of this module: report a statistic that results.json lacks; use a test's name in the text when the code ran another; write "significant" without a test; round a p-value to 0; report effect sizes for contrasts not in the family; print more than three decimals for a statistic other than a p-value.

## 3. The results.json contract

### 3.1 The rule

- Every number the paper's text may cite comes from analysis/results.json, written by the analysis script. No number is typed by hand, recomputed from memory, or copied from an earlier draft.
- The text cites entries. scripts/check_paper.py matches each number in the text against the entry values, at the precision shown in the text (a text value of 3.9 matches an entry of 3.92 but not 4.1), and against facts.md for numbers that are not computed (design constants, hardware, prior-work figures; Module 11 describes the loop).
- A comparison such as "23% lower" is its own entry (kind "comparison"), never a mental subtraction.
- If the text needs a number the file lacks, add the computation to the script and rerun; do not edit the file by hand.
- Corpus slips this rule prevents: "about 20% more encounters" beside means that give about 33% (S-peek24); R² of 0.85 in one place and 0.95 in another for the same fit (A-fvar23); "the 300 participants" beside Ns that sum to 310 (A-reflex25); "2 ms to 143 ms" and "142 ms" for one range (S-nossdav25).

### 3.2 File layout and schema

The file is one JSON object. Top-level fields (no others are allowed):

| Field | Required | Type | Content |
|---|---|---|---|
| study | yes | string | short study name, e.g. frame-rate-500 |
| generated_by | yes | string | path of the script that wrote the file, e.g. analysis/analyze.py |
| data | no | array of strings | input data files the script read |
| entries | yes | object | entry name to entry |

Entry names match ^[a-z][a-z0-9_]*$ (lower snake case, starts with a letter). Pattern: {measure}_{condition-or-statistic}_{level}, so the name says the measure, the condition and the statistic:
- qoe_mean_60fps (a mean)
- score_welch_45_vs_60 (a test; the two levels in reading order)
- accuracy_pct_change_7_to_45 (a comparison, low level to high level)
- n_participants, n_rounds_excluded (counts)
- check_frame_rate_60fps_mean, check_latency_mean (testbed checks; the dotted names such as check.latency.mean in Sections 2.1 to 2.4 are shorthand, write them with underscores)
Use one spelling of a measure everywhere (qoe, never qoe in one entry and quality in another). Put decimals in names as p, e.g. 16p7ms, or use the integer level; no dots, no capitals.

Each entry is an object with required fields kind, value and source, and these optional fields only (additional fields are rejected):

| Field | Type | Meaning |
|---|---|---|
| kind | enum | count, descriptive, test, effect, fit, comparison, threshold, design, measurement |
| value | number | the main value: the mean, the statistic, the slope, the difference, the threshold |
| unit | string | as written in the paper: ms, f/s, %, points, s, deg, 1-5; empty for unitless |
| n | integer >= 0 | observations behind the value |
| n_unit | string | what n counts: participants, rounds, encounters, trials |
| sd | number >= 0 | standard deviation |
| median | number | median |
| ci | [low, high] | interval bounds |
| ci_level | number in (0, 1) | default 0.95 |
| test | string | Welch t-test, paired t-test, one-way within-subjects ANOVA, Wilcoxon signed-rank, Pearson correlation |
| stat_name | string | t, F, chi2, z, W, r |
| df | number, or [df1, df2] | degrees of freedom; a pair for F |
| p | number in [0, 1] | the exact p; the text writes p < 0.001 when p is below 0.001 |
| alpha | number | default 0.05 |
| correction | string | Bonferroni (11 comparisons), Holm |
| effect | object | name (d, dz, r, eta2p, W, R2), value, optional ci; no other keys |
| model | string | linear, logarithmic, exponential, logistic, Weibull |
| params | object of numbers | fit parameters by name, e.g. slope, intercept |
| r2 | number in [0, 1] | R squared of a fit |
| of | array of strings | for comparisons: the entry names compared, in order |
| formula | string | for comparisons: how value follows from of, e.g. (b - a) / a * 100 |
| conditions | object | the condition the value belongs to, e.g. {"frame_rate": 60, "task": "aim"} |
| display | string | preferred rendering in the text, e.g. about 30 f/s or 23% |
| note | string | free text |
| source | string | script and function that computed it, e.g. analysis/analyze.py:summarize |

Notes on the fields.
- value and r2 are stored at full precision; rounding happens in the text (Section 3.5).
- r2 is bounded to 0 to 1 by the schema. A negative R² (as in S-timing25, "R2 = −0.01") cannot be stored in r2; store it as the entry value and say so in note, with kind fit.
- unit is the paper's unit string: f/s, not fps; ms, not milliseconds.
- conditions is how the checker and the figure code find the entry; fill it for every descriptive, test and fit entry.

### 3.3 Entry kinds with examples

Values below come from the corpus papers named; the entry names follow Section 3.2.

count: sample sizes, rounds, exclusions. Needs value, n_unit, source.
```json
"n_participants": {"kind": "count", "value": 21, "n_unit": "participants", "source": "analysis/analyze.py:demographics"}
```

descriptive: a mean, median, SD or percent, with its spread and n.
```json
"reaction_mean": {"kind": "descriptive", "value": 196.5, "unit": "ms", "n": 44, "n_unit": "participants", "sd": 72.0,
  "source": "analysis/analyze.py:demographics"}
"qoe_mean_60fps": {"kind": "descriptive", "value": 3.9, "unit": "1-5", "n": 44, "n_unit": "participants", "sd": 0.6,
  "ci": [3.7, 4.1], "conditions": {"frame_rate": 60}, "source": "analysis/analyze.py:summarize"}
```
(The first echoes S-nossdav25's reaction-time mean; the second is the schema's own example.)

test: one significance test, with the effect size on the entry.
```json
"accuracy_paired_0_vs_675": {"kind": "test", "value": 3.02, "test": "paired t-test", "stat_name": "t", "df": 20, "p": 0.0068,
  "correction": "Bonferroni (3 comparisons)", "effect": {"name": "dz", "value": -0.66},
  "of": ["accuracy_mean_0ms", "accuracy_mean_675ms"], "source": "analysis/analyze.py:paired_tests"}
"qoe_anova_spike": {"kind": "test", "value": 431.55, "test": "one-way ANOVA", "stat_name": "F", "df": [3, 1152], "p": 0.0000001,
  "source": "analysis/analyze.py:omnibus"}
```
(The values follow S-i3d26 P54 and S-spike26; the p of the second is "p < 0.001" in the text. The correction label is an illustration.)

effect: an effect size that stands alone, such as dz for a contrast reported without its test, or eta2p.
```json
"accuracy_dz_0_vs_675": {"kind": "effect", "value": -0.66, "effect": {"name": "dz", "value": -0.66}, "source": "analysis/analyze.py:paired_tests"}
```

fit: a model or trend line.
```json
"qoe_fit_mouse_500fps": {"kind": "fit", "value": -0.004, "model": "linear", "params": {"slope": -0.004, "intercept": 4.0}, "r2": 0.46,
  "n": 10, "n_unit": "bins", "conditions": {"frame_rate": 500}, "source": "analysis/analyze.py:fit_models"}
```
(The slope and intercept echo S-timing25 P42 and the r2 echoes an S-nossdav25 plot label; they are shape illustrations, not one fit.) Use n_unit values that name the points: bins, conditions, levels.

comparison: a difference, ratio or percent change computed from other entries. Needs of and formula (Section 3.4).

threshold: a knee, acceptability or detection point, with unit and conditions.
```json
"load_threshold_qoe35_game_a": {"kind": "threshold", "value": 27, "unit": "s", "conditions": {"qoe": 3.5},
  "note": "QoE 3.5 projected through the per-game linear model", "source": "analysis/analyze.py:thresholds"}
```
(The 27 s echoes A-load24's conversion of the 3.5 threshold; the game name is a placeholder.)

design: a level of the manipulation (the nominal value) so the text and figures use one list.
```json
"design_spike_ms_225": {"kind": "design", "value": 225, "unit": "ms", "conditions": {"spike": "medium"}, "source": "analysis/design.py:levels"}
```

measurement: a testbed check, such as the measured latency or the achieved frame rate.
```json
"check_latency_mean": {"kind": "measurement", "value": 26.2, "unit": "ms", "n": 10, "n_unit": "trials", "sd": 3.2,
  "note": "minimum 20 ms, maximum 32 ms", "source": "analysis/analyze.py:testbed"}
```
(S-peek24, S-spike26 and S-thesis report this check; the min and max have their own check_latency_min and check_latency_max measurement entries, as the schema has no min or max field.)

Rules by kind.
- The schema has no min, max, range or list fields; make one entry per number.
- A test entry carries p; the exact p is stored, the text applies the threshold form (Section 4.2).
- A pair test names both contributing means in of, so the checker and the reader can trace it.

### 3.4 Comparisons computed in code

Every difference, ratio, percent change, slope-times-step and conversion that the text states is a comparison entry with of (the entries compared, in order a, b) and formula (using a and b for the first and second of).

| Statement in the text | formula | Name pattern |
|---|---|---|
| "{x}% higher at {b} than at {a}" | (b - a) / a * 100 | {measure}_pct_change_{a}_to_{b} |
| a difference in the measure's unit | b - a | {measure}_diff_{a}_to_{b} |
| "{x}-fold", "{x}x longer" | b / a | {measure}_ratio_{a}_to_{b} |
| gap in percentage points | b - a, with unit "percentage points" | {measure}_pp_{a}_to_{b} |
| change per 10 ms, per 100 ms, per minute | slope * step (slope is an entry in of) | {measure}_per_10ms |
| a threshold in another unit (QoE 3.5 as 27 s) | the model inverted, noted in note | {measure}_threshold_{unit} |
| relative to a baseline, several levels | (b - a) / a * 100 for each level | one entry per level |

Rules.
- Direction: a is the reference (baseline, the lower level, the earlier condition) and b the one compared. A negative value is a decrease; the text writes "lower" or "decreases" and the positive number, "23% lower", not "-23%" (Section 4.7).
- The text states the percent and also names both endpoints when the percent is the headline: "decreases from 48% at 0 ms to 44% at 675 ms" (S-i3d26, P54). Both endpoints are descriptive entries; the percent change is a comparison entry listing them in of.
- Percent of means, not mean of percents: compute from the two condition means.
- Approximate phrases ("about 10 ms, or 3%", S-peek24) still come from entries: the entries hold 9.7 ms and 3.1%, the text rounds. Never write an approximation the entries do not support within the rounding shown.
- When the text says "doubling" or "nearly 30%", the matching entry exists and the number rounds to it (30% entry of 27.6 allows "nearly 30%").
- Overlay normalizations (A-cloud14 rescaling to 0 to 1; S-fps500 % change from the best level) are functions in the script; the normalized curve values are descriptive entries named with _norm.

### 3.5 Rounding and approximators

- Round once, in the text writer, from the full-precision value. Use round half away from zero (Python's decimal module with ROUND_HALF_UP), not truncation. The corpus cut values off ("66.6 ms frame time" for 66.67, S-spike26), then wrote 16.7 elsewhere; do not copy.
- Decimals by kind (Section 4.1 has the full table): means and SDs one decimal for times and points on a 1-5 scale, two for proportions and counts per round (S-peek24: "M = 9.85, SD = 3.31"); t and F two decimals; df one decimal for Welch, integer otherwise; p three decimals; d and dz two decimals; R² two decimals; slopes at the precision that leaves two significant digits.
- The text's precision decides the match: the checker compares the number as printed with the entry rounded to the same decimals. So 3.9 in the text requires an entry rounding to 3.9. A number printed with more digits than the entry's meaningful precision (a mean of 3.92 printed as 3.920) is a defect.
- Approximators (about, around, nearly, roughly, over, approximately) go before a rounded value, never before an exact count or a test statistic. A value gets one approximator, and the entry it points to is within 10% relative of the printed value (inferred writer rule; it keeps "about 20% more" from standing beside 33%).
- Use the display field when the preferred rendering is not the bare rounded number: display "about 30 f/s" for a knee read from a curve, "23%" for a percent. If display is set, use it in the text.
- Sentence-initial numbers and counts of things are not matched as results, but they must still equal a count entry (Section 4.9).
- Percent changes and shares (comparison entries: "42% lower", "68% of rounds") are rounded to whole numbers when 10 or above, one decimal below 10 (inferred; the corpus has "68%", "8.8%", "0.007%"). A measure that is itself a percent (accuracy, success rate) is a mean: it takes one decimal like other means ("78.6%"), and its change is best shown by both endpoints ("falls from 78.6% to 68.7%", the student default, Section 2.7). When the difference itself must be written, use the % sign and say once that it is absolute ("a drop of 9.9% (absolute)" or "9.9 points of accuracy"); do not spell out "percent" or "percentage points" in running text, which the authors rarely do (ClayValuator flags it).
- Never round p to 0; print "p < 0.001" instead. Never print R² as 1.00 for a fit that is not exact; give a third decimal (0.998, as S-timing25 does).

### 3.6 Reconciliation checks

Run these assertions at the end of analyze.py and fail the run on any miss. They catch the corpus inconsistencies listed in 3.1.
1. Ns: the per-condition n of every descriptive equals n_participants unless an exclusion entry explains the gap; df of every paired test equals n - 1; Welch df is within 1 of n1 + n2 - 2 for similar variances.
2. A percent change recomputed from its of entries matches value to 1e-9.
3. A mean lies inside its ci; the ci is symmetric around the mean (t-based).
4. A p-value of a test with an effect object: sign of the statistic equals sign of the effect value (same direction in text and table).
5. Every fit has r2 between 0 and 1 or a note explaining a negative value; every regression has at least 3 points.
6. Corrected p is at least the raw p; the family size in correction equals the number of tests that share that label.
7. Achieved levels in check entries are within 1% of the design entries (S-timing25 reports 0.007% deviation).
8. The sum of the group Ns equals N (A-reflex25 counted 300 in text and 310 in the figure).
9. Every number in tables.tex and the text appears as an entry or in facts.md (run scripts/check_paper.py).
10. No entry is unused: list entries never cited and decide to cite or drop them (inferred; a dropped result is a choice, not an oversight).

### 3.7 Minimal helper and trace check

Smallest helper (Python); copy the shape, not the exact code.
```python
import json, math
from scipy import stats
E, SRC = {}, "analysis/analyze.py"

def put(name, kind, value, source, **kw):
    assert name not in E and name.replace("_", "").isalnum() and name.islower()
    E[name] = {"kind": kind, "value": float(value), "source": f"{SRC}:{source}", **kw}

def ci95(x):                      # x: per-participant values
    n, m, s = len(x), sum(x) / len(x), stats.tstd(x)
    h = stats.t.ppf(0.975, n - 1) * s / math.sqrt(n)
    return m, s, [m - h, m + h], n

def pct_change(name, a, b, source="changes"):
    put(name, "comparison", (E[b]["value"] - E[a]["value"]) / E[a]["value"] * 100,
        source, unit="%", of=[a, b], formula="(b - a) / a * 100")

def write(path, study, data):
    json.dump({"study": study, "generated_by": SRC, "data": data, "entries": E}, open(path, "w"), indent=1)
```
Trace check before every draft handoff:
1. Run scripts/check_paper.py on the .tex files; it lists each number it could not match to an entry or to facts.md.
2. For each miss: add the entry (computed), or add the fact to facts.md with its source, or delete the number from the text. Never change the text number to dodge the check.
3. Re-run after any change to data, exclusions or rounding; stale results.json is the main cause of mismatched numbers.

## 4. Reporting formats

Student form is the default. Where the corpus is inconsistent, this section picks one form (marked "default") so the whole paper is consistent. Every number comes from results.json (Section 3).

### 4.1 Master table

| Item | Student (default) | Advisor | Source of the form |
|---|---|---|---|
| Mean and SD, inline | (M = 21.6, SD = 5.5); unit on M only: (M = 196.5 ms, SD = 72.0) | (mean 3.4); SD in words: "with a standard deviation of 2.8 milliseconds" | S-fps500 P48, S-nossdav25 P35; A-fvar23 P38, A-csgo21 P31 |
| Mean and SD, table | cell 21.6 (5.5), legend "Numeric values are means with standard deviations in parentheses." | same, "mean values, with standard deviations in parentheses" | S-spike26 P37; A-csgo21 |
| Decimals, inline | one for times, ratings, ages; two for proportions and per-round counts | one; often none for ms | S-peek24 P36; A-reflex25 uses no decimals |
| CI | "95% confidence interval", in caption or text once; bounds only in tables | "bounded by 95% confidence intervals" | S-i3d26, S-nossdav25; A-csgo21 P62 |
| t-test | t(df) = x.xx, p = x.xxx | (t = -2.08, p = 0.04) | S-i3d26 P54; A-fvar23 P41 |
| ANOVA | F(df1, df2) = x.xx, p < 0.001 | not reported in prose (A-motion20 table) | S-spike26 P44 |
| p, exact | p = 0.055 (three decimals, leading zero) | p = 0.002, p = 0.04 | S-fps500 P55; A-cloud14 P41 |
| p, small | p < 0.001 | p < .001 | S-atd24 P26; A-nav22 P54 |
| Effect size | only for the one headline test of a user-study paper: d or dz, two decimals, word label; otherwise none (2024 form: next to every significant test) | none; slope per 10 or 100 ms | S-peek24; A-csgo21 |
| R² | R² of 0.93; coefficient of determination (R²) defined once | R² of 0.93 and p < .001 | S-timing25 P42; A-nav22 P54 |
| Percent | 68%, no space; "percentage points" for gaps | 5 percent (A-csgo21) or 5% | S-fps500 P53; A-csgo21 P9 |
| Latency, frame time | 75 ms, 26.2 ms | 75 ms, 26.2 ms from 2024 on; 25.2 milliseconds (ms) is the lab's 2022-2023 form | S-spike26; A-csgo21 P31 |
| Frame rate | 60 f/s; Hz for refresh rate | 60 f/s; Hz for target rate | S-fps500; A-fvar23 P21 |
| Counts | digits for data, words for design counts; headline N may be "Thirty-five (35)" | digits for most, "Thirty-three (33) users" | Section 4.9 |
| Comparisons | "7 vs. 15 f/s" | same | S-fps500 |

### 4.2 p-values

- Exact p to three decimals, leading zero kept: "30 vs. 45 f/s is close (p = 0.055)" (S-fps500, P55). Below 0.001 write "p < 0.001" (the threshold form), never "p = 0.000" or "p = 0".
- Italic p, spaces around =, <, and after commas: "t(20) = 3.02, p = 0.007". S-i3d26 writes "p= .0068" with no leading zero and mixed spacing; S-peek24 keeps the zero for exact values and drops it only in "p < .001". Default: keep the zero everywhere, one spacing form.
- Alpha: say "α = 0.05" once, in the analysis paragraph (Section 5.4); do not repeat it after the first test. With a correction, the default is the S-fps500 form: give the corrected alpha once ("a Bonferroni correction for 4 comparisons gives α = 0.0125"), print the exact uncorrected p for every contrast, and say which results do not survive. The S-i3d26 form (corrected p in parentheses, "(p= .0057)") is the alternative; never mix the two in one paper, and never store a corrected p as the value of an extra test entry: keep the raw p and the correction string on the contrast's own entry, and compute the corrected p from them in the analysis script only if the paper prints it.
- A p between 0.05 and 0.10 is called close, not trending: "is close (p = 0.055)" (S-fps500).
- Advisor floor: "p < 2.2 × 10−16" (A-delay16, R's default) is a printout, not a convention. Floor all at p < 0.001.
- Regression p belongs to the fit sentence: "with an R2 of 0.93 and p < .001" (A-nav22, P54), Student and advisor alike.
- Several p-values for several fits in one sentence: pair them in order, "(p = 0.002, p = 0.008, and p = 0.004)" (A-csgo21 caption, Fig. 12).
- Do not write "p value" with a hyphen; "p value" is two words in running text (A-nav22).

### 4.3 Test statistics

- Minus signs: in LaTeX write a negative statistic or difference in math mode, "$t(24) = -4.45$", "$-46.9$", so it prints as a minus, not a hyphen. In tables put every signed number in math mode.
- t: t(df) = x.xx with the sign kept. Welch df has one decimal (173.3); paired df is an integer (N - 1). "t(20) = 3.02, p = 0.007" for paired values.
- F: F(df1, df2) = x.xx, space after the comma: "F(3, 976) = 6.73" (S-spike26, P44); "F(2,11176) = 40.7" (S-peek24) has no space and one decimal; default is the S-spike26 form. Two decimals.
- Chi-square (Friedman or count tables): chi2(df) = x.xx, p = x.xxx; A-cloud14 prints only "p=0.002", so a statistic is an upgrade (inferred). Write χ² in LaTeX math.
- Order inside a sentence. Student: name the test, give the condition values, state the verdict, then a semicolon or comma and the statistics: "An unpaired t-test for the QoE between without time delay (M=4.2, SD=0.6) and with fixed time delay (M=3.5, SD=1.1) conditions shows a significant difference" (S-atd24, P26), then the statistic line. Default order: "{DV} {verb} from {a} to {b}, statistically significant for {test}, t({df}) = {t}, p = {p}" (the S-i3d26 form, P54).
- One sentence per ANOVA: "A one-way ANOVA confirmed a strong effect of spike magnitude on QoE" (S-spike26), then F and p.
- Report every degree of freedom (S-atd24 gives none; do not copy). Report n and its unit where df does not show it (Step 4).
- Advisor: statistics sit in parentheses at the end of the claim; most results rest on R² and a figure.
- Do not cite a test statistic that the table also shows unless the paragraph needs it: tests of the adjacent-pair family (11 per metric) go in a table (4.10) with at most the boundary pair in prose.

### 4.4 Effect sizes and take-aways

- Template: "The effect size was {very small|small|medium|large}, with a Cohen's d of {d}." (S-peek24, P50-P51). Bands in Section 2.7.
- Paired variant: "with a medium effect size (dz= −0.66)" (S-i3d26, P54). Write dz for paired values, d for independent.
- Default (2025-2026 papers): limit inferential statistics in prose. Report at most one or two headline tests per paper, inline right after the figure reading: "A one-way ANOVA confirmed a significant effect of spike magnitude on QoE, F(3, 976) = 6.73, p < 0.001." Put every other test in one table (4.10).
- Add an effect size (d or dz with a word label) or a Bonferroni note only to that headline test, and only in a user-study paper written in the student voice. The 2024 student papers (S-peek24, S-fps500) printed an effect size next to every significant test; keep that only when the paper is a journal extension built on a contrast family, and say so in the table note.
- Never add effect sizes, Bonferroni notes, M/SD pairs or p-values to network, tool or system papers or to advisor-voice drafts; use medians, quartiles, ratios, R² of a fit, 95% confidence intervals and graded words instead.
- Keep "(M = 21.6, SD = 5.5)" for the sample description (age, skill, reaction time), not for outcomes. The abstract, discussion and conclusion carry no statistics.
- For non-significant tests write nothing about size.
- Practical size next to the percent, when the percent is the headline (2024-2026 user-study form; otherwise Section 5.2 default): "Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms" (S-i3d26). Take-away per step (advisor): "a decrease in latency by 10 ms improves overall accuracy by 0.8 percent" (A-csgo21, P67).
- Take-away unit is the one readers recognize: per 10 ms for local latency, per 100 ms for network latency, per minute for load time, per 10k degrees for mouse movement.
- Word the size without hype: "slightly", "noticeably", "sharply" (S-i3d26); not "huge" or "dramatic" except where the corpus does ("dramatic rise", S-nossdav25, with a number beside it).

### 4.5 Fits, model parameters and correlation

- R²: "with an R2 of 0.93" (A-nav22), "a high R2 of 0.998" (S-timing25). Two decimals. In LaTeX: R$^2$. Write "coefficient of determination (R²)" once at first use (S-nossdav25, P42). Adjusted R² named in full: "adjusted R2 of 0.70" (A-load24).
- Parameters: "k = 3.47" (S-timing25); equation inline or displayed with a where-clause that names each variable and its unit, for example the base encoding time in seconds and the actual encoded time in seconds (A-load24, P50). Define each symbol once, with its unit. Number displayed equations (1), (2) when they are referred to (A-load24).
- Slope with its unit, and intercept only when the reader needs the baseline: "slope = -0.004 and intercept = 4.0" (S-timing25).
- Pearson correlation: "(R = 0.86)" or "(correlation -0.88)" (A-csgo21, A-delay16); strength in words when the value is not extreme ("a medium strength of downward trend", A-load24). Student default: "r = 0.86" in math italic r, with n; the advisor writes capital R. Give the sign.
- RMSE with its unit in the model table: "R2 0.99 and RMSE of 0.01" (A-nav22, P65).
- Say what the R² explains: "fits the mean values well" (A-csgo21, P62). Fit quality words in Section 6.5.
- Never "fits the data" for a fit through condition means.

### 4.6 Means, SDs and CIs

- Inline: (M = x, SD = y), capital M and SD, spaces around =, comma between. S-fps500 P48, S-spike26 P38. Unit on the mean only: "(M = 211.9 ms, SD = 47.6)". Greek µ and σ appear in S-timing25; M and SD is the default (9 of 12 student papers).
- One decimal; two for proportions and per-round counts. SD at the same decimals as the mean. Keep trailing zeros ("72.0").
- Percent measures: "M = 0.65, SD = 0.44" for a proportion in a statistics bracket, "65%" in prose (S-peek24 shows both; use one form per DV and say which, "accuracy is reported as a percent").
- Tables: mean (SD) cells with the legend sentence above; a "±" table only for CI bounds, with the gloss "The ± after each is a 95% confidence interval bound." (S-demopeek, S-peek24).
- CI in prose: never numbers in running text for a figure's CI (the student never prints them). State once per figure or once for all figures: "Graphs show means with 95% confidence intervals." (S-i3d26); "All points are means with 95% confidence intervals." (S-atd26, P79); "Each data point is the mean value for all users, shown with a 95% confidence interval." (S-leadrush, P29).
- Advisor words: "means bounded by 95% confidence intervals" (A-nav22), "bounded by 95% confidence intervals" (A-csgo21).
- When a CI is a result, give it as "[lo, hi]" in a table or after the value: "{value} {unit}, 95% CI [{lo}, {hi}]" (inferred; use for thresholds and JND).
- Median plus mean for skew: "(SD= 4.04, Median = 28)" (S-i3d26, P46).
- A statement of a spread in words: "with a standard deviation of 3.2 ms" (S-thesis, P122).

### 4.7 Percents, differences and multiples

- No space before %: "68%", "about 14% higher", "roughly 90%" (S-fps500). Keep the % on every number in a list: "10% and 20%".
- Percent change from means: "{x}% {higher|lower|greater|less} than {condition}", positive number with a direction word: "is 25% greater than the mean QoE with fixed time delay" (S-atd26, P72). The corpus never prints a negative percent in prose except "-5.4%" in S-peek24 deltas; default is the word.
- Absolute plus relative: "about 10 ms, or 3%" (S-peek24); put both when a reader cannot judge the ms.
- Percentage points: "4 percentage points" for a difference between two percents; A-csgo21's "percent improvement" is such a difference and needs the definition. State "percent" or "percentage points", not both loosely.
- Multiples: "3-fold increase", "5x longer" (A-delay16, A-motion20): use only for ratios of 2 or more; compute them (Section 3.4). Do not use "doubling" for 1.7.
- Ranges of effect: "about 30% and 50%, respectively, for 100 milliseconds of latency" (A-nav22, P55); give the unit and the order.
- Percent of a target: S-fps500 and A-fvar23 give floors as percent of the target rate (A-fvar23, Fig. 13); name the base (percent of the target frame rate).
- Approximators before the number (Section 3.5): "about", "nearly", "roughly", "over".

### 4.8 Units in results text

- Frame rate: "f/s" with a space ("60 f/s", "7 vs. 15 f/s"); never "fps" (FPS means first-person shooter); Hz for the display or the engine ("240 Hz", "overclocked to 500 Hz"). Axis label "Frame rate (Frames/s)". Give the frame time beside a f/s value when it matters, as computed and rounded: "{f} f/s ({ft} ms frame time)" (S-spike26 P9, P11).
- Time: write latency and frame time as a number, a space and "ms" in prose, lists, captions and tables, in the student voice and in the advisor voice for lab papers from 2024 on: "from 0 ms to 200 ms", "75 ms, 225 ms, and 675 ms". Repeat the unit on every item (one unit after a list, "(0, 75, 150, and 225 ms)", S-spike26 P5, is the less common form). Axis "Latency (ms)". Spell "milliseconds" only when you deliberately copy the lab's 2022-2023 user-study style (the older advisor form); then spell it out in running prose and keep "ms" in tables and figures. Example: "Playout adds about 220 ms of delay."
- Seconds and minutes: spelled out in prose ("75 seconds", "4 minutes"); "s" in tables and axis labels.
- Degrees: "degrees/s" (S-i3d26, P54); "10k degrees" on slopes.
- Ranges: en dash for compact "7–90 f/s" and "1–5 scale"; "from X to Y" with the unit on both ends in prose ("from 7 f/s to 500 f/s", S-fps500). Not a hyphen between numbers when typesetting.
- Scales: "on a scale from 1 (low) to 5 (high)"; anchors named once; headers "(1-5)" in tables.
- Pairs: "7 vs. 15 f/s", with "vs." and a period, in running text and captions (not "versus").
- Accuracy, success and score: "reported as a percent" at first use; axis fraction or percent as defined.
- Hardware: number + space + unit ("32 GB", "1000 Hz"), × between dimensions ("1920×1080", "44 players × 2 rounds").

### 4.9 Digits and words in results

- Digits for every measured value, statistic, level, sample size and any count with a unit: "44 players", "5 hits", "10 times", "21 participants".
- Words for small design or structural counts, one to nine, when no unit follows: "two practice rounds", "three categories", "four user studies" (S-fps500, S-timing25). Digits at 10 and above.
- Sentence-initial numbers are spelled out: "Thirty-two participants", "Twenty-one participants" (S-i3d26, P1); or reword as "A total of 21 participants" (S-i3d26, S-spike26). Headline N: both authors use the paired form, word plus digits, at first mention in the abstract or participants section ("Thirty-three (33) users", A-fvar23, P36; the student's 2024-2026 papers, "Thirty-five (35) participants completed the study.", S-atd26). Pick one form per paper and never write the same count both ways.
- One form per noun in a paper (S-atd26 writes "all three studies" and "all 3 studies"): decide at the start.
- Compound modifiers with digits: "44-person user study", "1-minute rounds"; hyphenate every time.
- Large numbers: no separator up to four digits ("5000 observations"); a comma from five digits ("13,000 rounds", A-motion20). F's df keeps what the code gives.
- Study and figure labels: "Study 4", "Figure 5", "Table 2"; ranges "Figures 3–6". Abbreviate "Fig." only in captions.
- Decimals: always a leading zero in prose ("0.65").
- Use × for products and "vs." for contrasts.

### 4.10 Tables of statistics

- One table per DV family or one table with a block per metric. S-fps500's Table 2 columns: pair, Mean Diff, t, df, p, d, Sig. Rows are the adjacent pairs in ascending order.
- Format: Mean Diff signed ("+690.6", "+10.85"); t signed, two decimals ("-5.87"); df one decimal for Welch ("173.3"); p three decimals or "<0.001"; d two decimals for significant rows and "-" otherwise; stars in a Sig. column, defined in the note (* p < 0.05, ** p < 0.01, *** p < 0.001; inferred legend).
- Bold the surviving rows after correction, and say in the note what the correction was (inferred). When every row survives, bold nothing and say so in the note ("all 12 contrasts remain significant with a Bonferroni correction"). When every p is below 0.001, drop the Sig. column and print "<0.001" in the p column, with the note saying so.
- Table of means: cells mean (SD), legend "Numeric values are means with standard deviations in parentheses." (S-fps500, S-spike26, S-i3d26, S-timing25). Put units in column or row labels ("Latency (ms)", "Reload duration (s)", S-atd26 Table 1), not in the cells.
- Tests and fits share a column order across tables, with the same decimals as the text (the paper cites rounded entries only).
- Cite each table before it appears: "Table 2 shows ..." and mention only the boundary results in the prose.

## 5. Order of results and how a result paragraph is built

### 5.1 Section order

Student default (follows S-fps500, S-atd26, S-thesis, S-i3d26; the placement of each step in the paper is Module 05's job, this is the order of content):
1. Testbed check (inside Methods or the first item of the analysis; Step 1). S-i3d26 puts it first in the analysis section.
2. Demographics (Section 5.5), with exclusions (Step 2).
3. Primary experience measure: QoE against the manipulation (S-fps500 Fig. 5; S-atd26 puts "responsiveness" first and reverses the order of the research questions; S-thesis QoE before fairness). Means with 95% CI, one figure per game or per task.
4. Performance measures: score, then accuracy (S-fps500 Fig. 6, 7), each with its figure.
5. Significance subsection: the contrast family and its table (Section 5.4). In S-fps500 it follows both performance figures; in S-i3d26 the tests sit in the paragraph of each measure.
6. Behavior: mouse movement, then QoE against mouse movement, per-skill-group curves (S-fps500 Fig. 8-11).
7. Fits and models (Section 5.7), when the study has them.
8. Thresholds and acceptability (Section 5.6).
9. Comparison with prior work (Section 5.8).
10. Summary (one paragraph of the results, answering the question or questions the Introduction asks in prose, in the order asked; there are no numbered research questions, hard rule 7; the full Discussion belongs to Module 05).

The analysis-method paragraph (unit of analysis, CI statement, tests, contrast family, alpha, correction, sphericity) has one home. Student default: the first paragraph of the significance subsection (Section 5.4) when the tests are gathered there, or the paragraph right after the section roadmap (Module 05, AN0) when each measure's paragraph carries its own test. It is never a subsection of its own.

Rules.
- QoE comes before performance in the 3 student papers whose order is shown here (S-fps500, S-atd26, S-thesis): use QoE first unless the research questions put performance first (inferred).
- Advisor order varies: A-csgo21 gives performance (accuracy, score, per weapon, pooled), then QoE; A-cloud14 gives subjective, then objective; A-fvar23 gives per-game QoE, then QoE against frame rate average, then against frame time SD, then against the 95% floor. Pattern: simple predictor first, derived predictor later.
- Within a family, take the levels in ascending order of the manipulation and the games in a fixed order (the same in every figure and table).
- Aggregate before individual in measurement papers (A-twitch15: stream counts, then per-stream distributions).
- Each paragraph answers one question; the figure it points to carries the result.

### 5.2 The student result paragraph

Move order: (1) point to the figure and name what it plots; (2) describe the axes and glyphs when the figure is new; (3) the trend, read in words with the x-axis breakpoints named; (4) the test, only for a headline result (Section 4.4); (5) the take-away; (6) a hedged reason when the trend is surprising. Length: 3 to 6 sentences (inferred). Not every paragraph has all moves; the order is fixed.

Default for a results paragraph (the 2025-2026 student habit): read the shape in words and name only the x-axis breakpoints (the condition levels) with spaced units. Do not print y-values (means, scores, percentages, CI bounds); the figure or table carries them. Use a band word or shape word for size: "rises sharply", "flattens", "a slight drop", "nearly linear", "about half". Print one y-value only when the claim itself is a threshold or a ratio, and round it with "about" (rule NUM-YVAL-001 flags the 2024 "from 48% at 0 ms to 44% at 675 ms" form in results prose). The advisor prints a few rounded y-values with "about" and a take-away per 10 or 100 ms. Where the two differ, follow the student. Example: "Figure 4 shows player score versus frametime spike magnitude. The x-axis is spike magnitude and the y-axis is score. From the graph, score is mostly flat for spikes up to 75 ms, then drops steadily as spikes grow to 225 ms and 675 ms. This suggests that large spikes hurt timing-critical actions."

Template (slots from results.json):
- Move 1: Figure {n} shows {measure} against {manipulation} for {condition}, as means with 95% confidence intervals. (S-thesis P178 has "In Figure 18, player accuracy is shown as a mean with a 95% confidence interval.")
- Move 2: The x-axis is {manipulation} in {unit}; the y-axis is {measure} on {scale or unit}. (first figure only)
- Move 3: {Measure} {is mostly flat|rises sharply|falls steadily|flattens} from {a} {unit} to {b} {unit}. {Where it flattens, with the level.} (Older 2024 form with y-values: {Measure} {rises|falls} from {value_a} {unit} at {a} to {value_b} {unit} at {b}, {x}% {higher|lower}. Use it only for a threshold or a ratio, rounded with "about".)
- Move 4 (headline test only): {Verdict}, {test}, {stat}({df}) = {stat value}, p = {p}. (2024 form, student user-study paper: add {effect label} (d = {d}) and "remains significant with a Bonferroni correction (p = {p_corr})" for the headline test only.)
- Move 5: {What this means for players or designers, one sentence.}

Older worked example with every statistic, the 2026 user-study form for a headline test, assembled from the corpus's numbers (S-i3d26, P54): "Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms, statistically significant for paired t-test, t(20) = 3.02, p = .0068," followed by "with a medium effect size (dz= −0.66)" and "and remains significant with a Bonferroni correction (p= .0057)." In this module's formats the same sentence reads: accuracy decreases from 48% at 0 ms to 44% at 675 ms, statistically significant for a paired t-test, t(20) = 3.02, p = 0.007, with a medium effect size (dz = -0.66); the result remains significant with a Bonferroni correction (p = 0.006).

More corpus shapes.
- Trend plus boundary: "30 vs. 45 f/s is close (p = 0.055), and nothing above it has a statistically significant difference." (S-fps500, P55)
- Test, then the sentence for the non-significant pair, same format, "However, there was no statistically significant difference for fixed time delay (M=3.5, SD=1.1) and adaptive time delay (M=3.7, SD=1.0)" (S-atd24, P26).
- Fairness version: "The user with higher latency scored significantly lower, indicating that the game was less fair as the higher-latency users were disadvantaged." (S-atd26, P76)
- Without tests (S-atd26, S-thesis, S-nossdav25): trend words and relative percents carry the claim; never "significant".

### 5.3 The advisor result paragraph

Move order: (1) name the figure and what it depicts; (2) axes and glyphs; (3) the trend in words and the regression (R², p); (4) the per-step take-away; (5) a reason or a comparison with an earlier study.
- Opener (A-reflex25, P33 style): "Figure 2 depicts" followed by the axes and glyphs; then "From the graph" begins the reading, with a reason in the same sentence ("because", "due to").
- Reading with a fit (A-csgo21, A-nav22): the fit sentence is "{Measure} decreases with latency, fitting the mean values well, with an R2 of {r2} and p {p}." Then the take-away: "{x} {unit} of latency decreases player {measure} by {y} {unit}."
- Take-aways per step: "a decrease in latency by 10 ms improves overall accuracy by 0.8 percent" (A-csgo21, P67); "decreases player QoE by 0.5 points on a 5-point scale" (A-nav22, F7 text).
- CI overlap as the significance reading (A-persp09, A-load24): see Section 6.4. A student paper does not do this.
- Mechanism sentence for measurement papers (A-bbr18): what the graph shows, then similar or different, then the mechanism ("due to", "since", "owing to").
- "For instance" opens one concrete case (A-reflex25).

### 5.4 Significance subsection

For a controlled user study with a contrast family (S-fps500, Table 2).
Content, in order: (1) what was tested and how many comparisons; (2) which test and why; (3) the correction; (4) where significance stops; (5) what survives the correction; (6) the pointer to the table.

Template: Table {n} gives {test} for the {m} adjacent pairs of frame rates for each of {k} metrics. {Reason for the test}. With {m} comparisons per metric, a Bonferroni correction (α≈{alpha_corr}) {only drops the {a} vs. {b} {measure} result | leaves all results}, while the rest still stand. {Boundary sentence}.

Corpus sentences: "With 11 comparisons per metric, a Bonferroni correction (α≈0.0045) only drops the 45 vs. 60 f/s QoE result, while the rest still stand." (S-fps500, P55). Boundary: "nothing above it has a statistically significant difference." (S-fps500, P55)
- Omnibus first, when there is one: F, p, then the contrasts (S-peek24: one-way ANOVA, then t-tests with Bonferroni).
- Report the number of significant pairs by metric from entries ("significant for 9 of 11 pairs", count computed).
- Put effect sizes in the table, not in the prose (Section 4.4); at most one of them, for the headline pair, may appear in the sentence.

### 5.5 Demographics paragraph

Order: N and recruitment count (Module 01 has recruitment) -> age (M, SD, range) -> gender counts -> self-rated gaming and FPS skill (M, SD, scale) -> reaction time (M, SD) -> table pointer -> exclusions.
- Template: "The average participant age was about {age} years (M = {m}, SD = {sd}), ranging from {lo} to {hi} years old" (S-fps500, P48), then "{k} of them were male and {j} female." (S-atd26, P66: "The average age was 20 (M=20.2, SD=3.8) years, ranging from 17 to 37 years and 33 of them were male and 2 female.")
- Skills: "On average, participants had moderate gaming experience (M = 3.3, SD = 0.9) and moderate FPS experience (M = 2.9, SD = 1.1)" (S-nossdav25, P35).
- Reaction time: "Reaction times were quick (M = 211.9 ms, SD = 47.6), typical of experienced gamers." (S-spike26, P38). Use the verdict "typical of experienced gamers" only when the value is below about 250 ms (inferred) and add the citation Module 08 supplies.
- Table 1 holds the full set as mean (SD) cells with the legend sentence; the prose gives 3 or 4 numbers, not all.
- Exclusions in one sentence (Step 2).
- Leave out any item the study did not collect (no reaction-time test, no skill question). Never write that something "was not measured": the order above lists what to report when it exists.
- S-i3d26 gives the age as "Participants were young adults (M = 20.1, SD = 1.6) with a mix of gaming backgrounds." (P43): use this short form when the table carries the rest.

### 5.6 Acceptability and threshold paragraph

Order: define acceptability once -> the figure of fraction acceptable by QoE bin -> where the fraction crosses 0.5 or the fixed QoE -> projection onto the manipulation -> what it means for design.
- Template: Figure {n} shows the fraction of {ratings} rated acceptable in {0.5}-point QoE bins, with 95% confidence intervals and n per bin. The fraction reaches 0.5 at a QoE of {q}. With the {model} model, a QoE of {3.5} corresponds to {x} {unit} for {game_a} and {y} {unit} for {game_b}.
- Corpus basis: A-fvar23 (Fig. 16, 17), A-load24 (Fig. 4, "3.5 threshold converted to 27 s / 33 s"), S-spike26, S-timing25, S-atd24 ("Acceptance rates increased from 0 to 0.6").
- Knee paragraph: the figure, the level where the curve flattens, the boundary adjacent-pair p, and the practical meaning: "levels out", "noticeable flattening" (S-nossdav25) with the level named.
- JND paragraph (inferred): the psychometric figure, the criterion, the JND with CI and unit.

### 5.7 Model paragraph

Order: why a model -> definition (displayed equation, symbols with units) -> parameters -> R², adjusted R², RMSE -> comparison across variants -> validation.
- Template: To predict {QoE} from {predictor}, we fit {a linear model}, {Q = a + b x}, where {x is ...}. The model has {R² = ..., RMSE = ...}.
- Variants ranked in a table (A-load24 Table 3: per-game, unified, plus a feature, combined) by adjusted R² and RMSE; the text states the best variant and its margin over the per-game models, in percent (A-load24 reports the unified models as within 10% of the best-case per-game load models).
- Pooled against per-condition: "In contrast, a combined exponential model that pools all actions performs much worse, with an R2 of 0.51." (S-timing25, P42)
- Poor model: "was not a good fit for our data (R2 = −0.01 where slope = -0.004 and intercept = 4.0)." (S-timing25)
- Validation: 10-fold and leave-one-out values next to the training value (A-fvar24).
- Do not tabulate parameters to six digits: a to two decimals, b to five (S-timing25 Table).

### 5.8 Comparison with prior work

Order: summary table of prior studies' design and key numbers -> a recap of each prior study's method in one sentence -> the overlay figure (normalized) -> where the curves agree or differ -> the likely reason -> what the new study adds.
- Rescale before overlaying: normalized percent change in performance (S-fps500 Fig. 12a-e) or 0 to 1 (A-cloud14, Fig. 8); say which and give the formula in the text or caption.
- State whether the new data fall inside the earlier confidence intervals ("not significantly different" for prior work, S-nossdav25; Section 6.1).
- Wording for others' results uses the same significance forms: "not significantly different", "significantly deteriorated" (S-fps500, prior work). Tests of a prior study's numbers need its data; without them use "reported".
- Citations to the earlier papers follow Module 08. The numbers of prior studies go in facts.md with their source.

### 5.9 How many numbers go in the prose

The results text carries the reading of each figure and the key values; the tables and figures carry the rest. Measured on the authors' papers (numbers per 100 words, median and 5th-95th percentile):

| Section | Student | Advisor |
|---|---|---|
| Results | 6.3 [4.1-8.6] | 4.3 [2.3-7.8] |
| Methodology | 5.3 [2.0-7.0] | 3.9 [0.9-6.1] |
| Introduction | 2.3 [0.3-4.6] | 1.8 [0.5-4.0] |
| Related work | 2.5 [1.5-3.1] | 1.9 [0.4-4.5] |
| Discussion | 3.4 [1.0-6.4] | 1.2 [0.2-4.5] |
| Conclusion | 2.6 [0.8-5.6] | 1.5 [0.2-4.4] |
| Whole paper | 3.9 [2.7-4.6] | 3.1 [1.3-4.4] |

1. A results paragraph gives the trend in words with the x-axis breakpoints named, then at most one value that carries the claim (a threshold or a ratio, rounded with "about"), and the test only for a headline result. The medians in the table above come from all student papers; the 2025-2026 results sections sit below the student median because they keep y-values in figures and tables. A results section at 14 numbers per 100 words is a table written as sentences.
2. Put the full set (every mean with its interval, every pairwise test, every n) in a table and point to it: "Table 3 gives the test results." The text then names only what is significant and how large it is.
3. Do not repeat a number that the same paragraph already gave in another form (the mean, then the difference, then the percent change): choose the one the claim needs.
4. The discussion, limitations and conclusion restate findings in words with one or two anchoring values each ("about 100 ms", "about 20% lower"), not the statistics.
5. Rule VOICE-REG-001 flags a paper above 5.0 numbers per 100 words; ClayValuator's register table shows the value per section.

## 6. Significance wording and hedging

### 6.1 When "significant" may appear

- Student rule: "significant" and "significantly" appear only with a test that ran and is in results.json, with the statistic in the same sentence or in a table cited in that sentence. For prior work, the word may restate a cited result ("video quality significantly deteriorated", S-nossdav25).
- Demos, game papers and dataset papers (S-demopeek, S-laststand, S-leadrush) use none: "caused a degradation in performance correlating with spike size." (S-leadrush, P29).
- Papers with no tests (S-atd26, S-thesis, S-nossdav25, S-timing25) describe size and shape with graded words (Section 6.5). S-atd26 does say "statistically significant difference" and "scored significantly lower" with no test: that is a corpus lapse (3 of 12 student papers, 5 of 15 advisor papers). Do not copy it; either run the test or use a graded word.
- Advisor exception: a gap read from non-overlapping 95% CIs may be called statistically significant if the paper defines the reading once: "statistically significant difference (the confidence intervals do not overlap)" (A-load24). Student papers run the test instead (inferred).
- Informal "significant" (a large effect on the game outcome, "significant since matches are decided by the first team to win 16 rounds", A-csgo21) is avoided; use "large" or "meaningful".
- Use "significant" for p < 0.05 after correction. Mark a result that survives only before correction as such ("only before correction", 5.4).

### 6.2 Significant results

Student forms (verbatim from the corpus):
- "shows a significant difference" (S-atd24); "There was a significant difference in ... conditions" (S-peek24).
- "A one-way within-subjects ANOVA conducted to compare the effect of distance on encounter win delta ... shows a significant effect" (S-peek24, P50)
- "A one-way ANOVA confirmed a strong effect of spike magnitude on QoE" (S-spike26); verb "confirmed".
- "statistically significant for paired t-test" and "remains significant with a Bonferroni correction" (S-i3d26, P54).
- "significant only at the two lowest transitions"; "statistically significant through five consecutive transitions"; "statistically meaningful gains" (S-fps500).
Form: {Measure} {changes} {from a to b}; {the test} {verdict word}, {statistic}.
- Verdict words by strength: significant (p below 0.05), strong or large (F in the hundreds, S-spike26), only with the statistic beside it; "clear" for correlations ("a clear negative correlation", S-spike26, P64).
- Advisor: "The test was statistically significant at p=0.002, indicating latency affected user QoE." (A-cloud14, P41); "All values are statistically significant" (A-csgo21, Fig. 12 caption).

### 6.3 Non-significant results

- Plain statement, with the statistics: "However, there was no statistically significant difference for fixed time delay (M=3.5, SD=1.1) and adaptive time delay (M=3.7, SD=1.0)" (S-atd24, P26); "There was not a significant difference in time to damage with peeker's distance from the corner at 7 meters" (S-peek24, P53); "Nor at 27 meters" for the next level.
- Close results: "30 vs. 45 f/s is close (p = 0.055)" (S-fps500). Do not call p = 0.06 a trend or "almost significant".
- Wording: "do not reach statistical significance"; "did not differ significantly" (S-spike26); "do not significantly impact" (S-spike26, P44).
- Hedge a visible non-significant trend: "Despite the lack of statistically significant difference, in the CDFs it appears that adaptive time delay has a slightly better QoE overall" (S-atd24, P-F6). Keep "appears" and a graded word.
- Never "no effect", "no difference" or "the same" for a non-significant result; say "no statistically significant difference" and, where the CI is wide, that the sample is small (inferred).
- Do not report an effect size for a non-significant test (table cell "-").
- A failed fit is stated as a failed fit, with its R² (Section 2.8).
- Missing tests for an effect the paper wants to claim: run the contrast; do not use a graded word to imply significance.

### 6.4 Readings from plots without tests

- Student default: describe the plot with a graded word and the numbers; do not claim significance from overlap. Corpus forms for a stated overlap: "largely within the confidence intervals", "the error bars overlap for most conditions" (S-i3d26). Say "overlap" as a fact about the figure, not as a test.
- Advisor reading from CI overlap (A-persp09; the corpus's way to read significance from a figure): "There is a slight upward slope as resolution increases from 800x600 to 1280x1024 pixels, but the confidence intervals overlap making the difference statistically insignificant." (A-persp09, P38) and "The scores for third-person isometric are generally higher than the other two perspectives and the confidence intervals do not overlap." (A-persp09, P34).
- If the paper reads overlap this way, say it once in the section and use 95% CIs only (A-persp09's 90% CIs are not the default).
- Visual trend words are free; test-like words are not (6.1).
- "By visual inspection ... appears" is the form for a visual test with no p (A-twitch15, P20).
- Name the figure and the visual feature: "with separation in the confidence intervals at 7 frames per second and 30 frames per second" (A-persp09, PX2).

### 6.5 Magnitude words

Use the word for its band and put the number beside it. Bands are a default (inferred; the corpus gives words, no cut-offs).

| Word | Relative change between endpoints | Corpus use |
|---|---|---|
| slightly, slight | under 5% | "slightly better" (S-atd24), "slight upward slope" (S-nossdav25) |
| modest, little | 5-10% | "modest" (S-i3d26), "little benefit" (S-nossdav25) |
| noticeably, clearly | 10-25% | "noticeably" (S-i3d26) |
| sharply, markedly | over 25% | "improves sharply", "markedly improved" (S-nossdav25) |
| dramatic | over 100%, or a fold change | "dramatic rise" (S-nossdav25) |
| almost no, no visual trend | under 1% | "almost no" (S-i3d26), "no visual trend" (S-nossdav25) |

- Shape words: "levels out", "noticeable flattening", "fairly linear", "nearly linear" (S-nossdav25), "observable downward trend", "no noticeable separation", "the lines are flat" (A-delay16), "Overall, there is an increase".
- Fit quality words tied to R² (inferred bands): "fits the mean values well" or "very well" at 0.90 and above; "decent predictors" or "slightly more accurate" at 0.70 to 0.90; "rather poorly" under 0.70; "nearly 0" under 0.05 (S-spike26: "nearly 0"). Always give the R² beside the word.
- Population comparison words in untested tool papers (A-reflex25): "low compared to", "slightly skewed", "somewhat higher", "similar"; each with its reason sentence.
- Correlation strength: "a medium strength of downward trend" (A-load24); "R2 near 1".
- The bands apply to any two values compared in one claim: the endpoints, an adjacent pair, or the baseline against the first level ("Already at 50 ms, QoE is noticeably lower, by 10%").
- Do not stack: one graded word per claim ("slightly" or "somewhat", not "somewhat slightly").
- Hype words not used: huge, enormous, game-changing (not in the corpus).

### 6.6 Hedging causes, scope and generality

- Every cause, hedged or not, must have a source: facts.md, the logs, or a cited paper. "Possibly because" marks uncertainty about a cause the sources suggest; it is not a license to guess. With no source, describe the pattern and stop ("Score drops less between 150 and 200 ms than between 0 and 50 ms."), or leave a [FACT: why] placeholder for the authors.
- Cause claims. The student states cause only for the manipulation and hedges every other explanation: "possibly because", "perhaps because" (S-demopeek baseline cell, A-csgo21 trimmed trials). A-cloud14 introduces an unproven explanation with "We surmise". Use these three forms and put the reason after the result.
- Mechanism claims (measurement papers, A-bbr18): what the graph shows, similar or different, then the mechanism with "due to", "since" or "owing to"; only when the mechanism is known from the system.
- Surprising results: state the number first, then "a possible cause", then a check if one was done (S-atd26: the anomaly probed with a CDF of delay-on time).
- Scope: say "for these games", "at these levels", "for these participants" once per section when the claim could be read as general; students recruited young adults (M = 20.1, SD = 1.6, S-i3d26).
- Limits of tests: say that rounds or encounters were the unit when they were (S-peek24 defines the encounter as the unit).
- Approximators carry hedges for numbers: "about", "around", "nearly" (Section 3.5).
- "Appears", "suggests" and "indicates" for results read from figures; "confirmed" and "shows" for results with a test.
- Do not write "proves", "demonstrates conclusively" or "will" for a player population.
- Hypothesis wording: results answer each hypothesis by number (the thesis never revisited hypotheses: do not copy).

### 6.7 Corpus errors not to copy

- Test mismatches: unpaired tests on pooled rounds or encounters (S-fps500, S-peek24, S-spike26, S-atd24); a test named by the text that the data cannot support.
- Missing df, no per-test n (S-atd24); df placeholders left unfilled in print: "F(X, Y) = 23.12" (A-fvar23).
- Mixed p forms in one paper ("p = .0068" and "p= .00064", S-i3d26); p printed as "< 2.2 × 10−16" (A-delay16).
- A mislabelled measure: time to damage called accuracy (S-peek24, P62-P63).
- Approximations that contradict the means ("about 20% more encounters" for roughly 33%, S-peek24).
- Internal inconsistencies: R² of 0.85 and 0.95 for the same fit (A-fvar23); "the 300 participants" beside Ns that sum to 310 (A-reflex25); "SD=0" for a game whose frame rate varied (A-fvar23).
- "Significant" without a test (3 student, 5 advisor papers).
- Sign differences between text and table for the same effect (S-i3d26).
- Typos and slips recorded in the bundle: "that that", "Figures 4 and 5 presents", "stistically".

## 7. Checklist

Run before the first draft is handed to ClayValuator; each item can be checked by reading the script, results.json or the text.

Pipeline
1. Testbed check computed and reported: achieved levels, SD, system latency with n trials (Section 2.1).
2. Exclusions counted with a reason, or the sentence that none were excluded (2.2).
3. Every derived measure defined once in code and once in the text (2.3).
4. One value per participant per condition; n and its unit given wherever a statistic appears (2.4).
5. Descriptives: mean, SD, 95% t-based CI; no 90% CI, no standard-error bars (2.5).
6. Demographics paragraph with N, age M, SD and range, gender, skill, reaction time (2.5, 5.5).
7. Tests chosen by design; Welch for unpaired; family size stated; when a correction is used, its alpha or corrected p stated, in the table note (2.6, 4.4).
8. Omnibus test before contrasts when there are 3 or more levels (2.6).
9. Effect size stored for every tested contrast, printed in a table for significant ones and in the prose only for the headline test of a student user-study paper, same sign in text and table (2.7, 4.4).
10. Practical size: band or shape word with the x breakpoints named (student); a rounded y-value only for a threshold or ratio; slope per 10 ms or 100 ms (advisor) (2.7, 5.2).
11. Fits through condition means with n points, R² to two decimals, and a pooled fit when pooling (2.8).
12. Thresholds computed by a stated rule: knee, acceptability at QoE 3.5, JND with CI (2.9).
13. Secondary analyses in order: secondary measures, behavior, groups, per-game, prior work (2.10).

results.json
14. File has study, generated_by, entries; entry names match the lower_snake_case pattern.
15. Every entry has kind, value and source; only schema fields are used.
16. Every number in the text is an entry or a fact; comparisons ("23% lower") are comparison entries with of and formula (3.4).
17. Reconciliation asserts pass: Ns, df, percent recomputed, direction and sign, family size (3.6).
18. scripts/check_paper.py reports no unmatched number (3.7).

Formats
19. Means and SDs inline as (M = x, SD = y), unit on M only; tables mean (SD) with the legend sentence (4.6).
20. 95% confidence intervals stated once per figure or for all figures; no CI numbers in running text (4.6).
21. p exact to three decimals with a leading zero, or p < 0.001; alpha stated (4.2).
22. t(df) = x.xx, F(df1, df2) = x.xx with all df; Welch df one decimal (4.3).
23. Effect size sentence, only if the paper has a headline test to attach it to: label plus d or dz to two decimals (4.4).
24. R² two decimals, R² defined once, adjusted R² for multiple predictors (4.5).
25. No space before %; "percentage points" for differences of percents; fold changes only 2 or more (4.7).
26. f/s never fps; ms with a space; frame time beside f/s when it matters; "vs." in pairs (4.8).
27. Digits for data, words for small design counts; sentence-initial numbers spelled out; one form per noun (4.9).
28. Tables of statistics: signed Mean Diff, signed t, df, p, d for significant rows only, Sig. column (4.10).

Structure and wording
29. Results order follows 5.1; levels and games in the same order in every figure and table.
30. Every result paragraph follows its moves: figure, axes, trend with numbers, test, take-away (5.2 or 5.3).
31. Significance subsection states the count of comparisons, the correction, where significance stops and what survives (5.4).
32. "Significant" appears only beside a test that ran (6.1); no trend language for p between 0.05 and 0.10 other than "close" (6.3).
33. Plot readings use overlap as a fact, not as a test (student) or defined once (advisor) (6.4).
34. Magnitude words carry numbers; fit-quality words carry R² (6.5).
35. Causes hedged with "possibly because", "perhaps because" or "We surmise"; scope stated (6.6).
36. None of the errors in 6.7 appear.

Cross-modules: figure design and captions are Module 04; section placement and budgets Module 05; sentence style and number lexicon Module 06; verbatim phrases Module 07; citations of prior work Module 08; the revise loop with ClayValuator Module 11.
