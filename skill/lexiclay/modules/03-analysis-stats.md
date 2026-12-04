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
- Test package for each primary DV: an omnibus ANOVA, then planned paired contrasts with a Bonferroni correction, then Cohen's d or dz for each significant contrast. This joins S-spike26, S-fps500 and S-i3d26 into one package (inferred).
- Trend summary: a linear or exponential fit through the condition means, with R².
- Practical size: relative percent of means or both endpoint values (student); change per 10 ms or per 100 ms (advisor).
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
- System latency, advisor: "an average base latency of 25.2 milliseconds (ms), with a standard deviation of 2.8 milliseconds" (A-csgo21, P31)
- Confederate check (advisor; use it when one human opponent plays every participant): regress the opponent's score on participant order and report p, "The p value of the linear regression is 0.54" (A-nav22, P50).
- results.json: check.{variable}.{level}.mean, .sd, .min, .max; check.latency.mean, .min, .max, .sd with n = trials.

### 2.2 Step 2: Clean the data and record exclusions

Corpus: excluded data are counted in 2 of 12 student papers (S-i3d26, S-thesis) and 2 of 15 advisor papers (A-csgo21, A-motion20). The other 23 say nothing.

- Drop practice rounds and say so in Methods: "Data from the practice round was discarded." (A-csgo21, P49)
- Drop incomplete sessions with a count and a reason: "38 participants completed the study but 3 user sessions were discarded due to the incompleteness of the testing play" (S-thesis, P169)
- Trim reaction-time samples by z-score (student): "Outliers were removed by excluding reaction time samples with an absolute z-score greater than 3." (S-i3d26, P43)
- Or by a fixed cut-off with a guessed cause (advisor): "out of the 430 reaction time trials, 3 were extremely long – over 700 milliseconds – perhaps because the user’s attention wandered." (A-csgo21, P58)
- Drop rounds whose logs are cut short (A-csgo21: 17 of 1075 rounds "considerably shorter than the 4 minute round time", P59).
- Take failed trials out of the main analysis and analyze them as errors elsewhere: "removed from analysis in this section, but are analyzed in Section 5" (A-motion20, P54).
- Template: "For the {data}, out of {total} {units}, {k} {criterion}, possibly because {reason}. These {k} {units} are removed from the {analysis}."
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
