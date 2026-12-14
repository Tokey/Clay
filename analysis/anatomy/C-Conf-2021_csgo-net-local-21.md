# Anatomy: Comparing the Effects of Network Latency versus Local Latency on Competitive First Person Shooter Game Players (C-Conf-2021_csgo-net-local-21)
## 1. Study type and thinking process
- Study type: measurement study / secondary comparative analysis of two earlier user studies (a short workshop paper, about 4 pages, EHPHCI 2021).
- Research questions / goals (inferred; none stated as numbered RQs): Which hurts competitive FPS players more, local latency or network latency, per equal amount of added delay? Stated goal sentence: "This paper compares the effects of network latency and local latency using data from two user studies" [P5].
- Motivation chain:
  - Context: games and esports are big business ("global sales increasing at an annual rate of 10% or more") [P2].
  - Problem: competitive gamers want lower latency, but there are two sources (local system, network) that "manifest differently" [P3].
  - Gap: prior work studies one source at a time, non-expert players or high-end latencies; "no direct comparison" [P4].
  - This paper: pool data from a local-latency study [13] and a network-latency study [14] on CS:GO [P5, P11].
  - Approach: express every outcome as improvement relative to the 125 ms total latency condition, regress on total latency, compare slopes, effect sizes [P22-P24].
  - Key finding: local latency has "about twice the impact" of network latency (accuracy 6 vs 2 percent, score 3 vs 2 points/min, QoE 1.6 vs 0.7) [P6].
  - Implication: competitive players and designers should weight local latency more; future work extends to other skills, weapons, games, genres [P31].
- Design decisions with justification:
  - Reuse two existing datasets | settings "similar enough" although not designed to be comparable | "The studies themselves were not designed to be directly comparable" [P11].
  - Add 25 ms base local latency to all conditions | measured base latency, camera method | "Hereafter in this paper, 25 ms is added to all latency analysis." [P12].
  - Compare relative improvement vs 125 ms, not raw performance | the groups differ in skill | "we do not directly compare user performance for each group" [P19].
  - Plot against total latency | puts both studies on one axis | "The x axis is the total latency, i.e., local latency plus network latency." [P22].
  - Cohen's d plus paired t-tests against the 125 ms condition | quantify magnitude | "An effect size provides a measure of the magnitude of difference" [P24].
  - Equal weighting of QoE questions | simple overall measure | "weighting all questions equally" [P27].
  - Reverse-code Q2 and Q3 | same direction for all questions | "rearranged so that a 1 is low (worse) and a 5 is high (better)" [P25].
- User study details (as summarized; the studies themselves are cited, not described in depth):
  - IVs: latency type (local vs network, between studies); level: local 0, 25, 50, 75, 100 ms; network 25, 50, 100, 150 ms [P11]; base 25 ms added.
  - DVs: accuracy (shots hit / shots fired, percent), score (2 x kills + assists, points per minute), QoE ratings Q1-Q4 on 1-5 Likert [P17, P14, P25].
  - Within-subject across latency conditions inside each study (paired t-tests) [P24]; between-study for type. Counterbalancing: not stated.
  - N: 43 local, 25 network, total 68 [P16, P5]. Recruitment/compensation/hardware: not given (only 100+ hours CS:GO screening) [P13].
  - Session: round length 4 min (local) and 3.5 min (network); 20 AI bots, free-for-all, AK-47, Mirage map [P11, P15]. Over 60 hours of play in total [P29].
  - Questionnaire: Table 1 items Q1 responsiveness (Long), Q2 annoyance (GEQ), Q3 frustration (iGEQ), Q4 attribution; "Rate (low 1 to 5 high)" [P14]. Practice rounds, exclusions: not stated beyond screening.
- Analysis performed and order: demographics (Table 2, Fig 1), performance summary (Table 3) -> accuracy regression (Fig 2) -> score regression (Fig 3) -> effect size (Tables 4-5) -> QoE per question then overall (Fig 4) -> regression summary (Table 6) -> conclusion bullets.
- Claim scoping: heavy numeric scoping to "competitive FPS game players", "baseline system with 125 total milliseconds"; "about" before all point estimates; hedges limited ("only partly due to the smaller sample size"); generalization deferred to future work "to confirm that our results generalize" [P31].
## 2. Section-by-section move map
### Abstract - purpose: state problem, gap, method, headline result in one paragraph
[P1] Gap-and-result block: sentence 1 claim of desire, 2 two sources, 3 gap, 4 "This paper assesses", 5 headline ratio | template: {Group} want {goal}. There are two main sources of {X}: {A} and {B}. While researchers have studied {both}, a direct comparison has not been done.
### 1 Introduction - purpose: motivate, position, preview result
[P2] Context with numbers: market and esports statistics with citations | template: {Domain} are one of the world's most popular forms of entertainment, with {stat} [n].
[P3] Problem definition: define the two latency sources and how they differ, conventional wisdom, unknown extent | template: There are two main sources of {X} in {domain} - from {A} and from {B}.
[P4] Prior work and gap: lists studies, "However" limits, "to the best of our knowledge" no direct comparison | template: There have been studies on {X} [refs]. However, such studies often {limit}.
[P5] This paper + approach: what compares, with N | template: This paper compares the effects of {A} and {B} using data from {n} user studies that measure {Y}.
[P6] Headline results: baseline, per-100 ms improvements for three measures, "In short" ratio | template: Analysis of the results shows that from a baseline of {x}, reducing {A} by {y} results in {gains}.
[P7] Roadmap: one sentence, semicolon-joined, numbered sections | template: The rest of this paper is organized as follows: Section {n} describes {x}; ... and Section {m} summarizes our conclusions and presents possible future work.
### 2 Related Work - purpose: survey by latency type, then differentiate
[P8] Local latency studies: one sentence per cited author, present tense reporting verbs | template: {Author} et al. [n] find {effect} on {task}.
[P9] Network latency and FPS, then other genres: same pattern, genre by genre | template: For {topic}, {Author} et al. [n] show {finding}.
[P10] Differentiation: "in contrast to our work" these do not compare nor represent competitive players | template: While useful for understanding {X}, in contrast to our work, these works do not {Y}.
### 3 User Studies - purpose: summarize the two datasets compactly
[P11] Common setup and differences between studies, tools named | template: We use data obtained from {two} user studies, one focusing on {A} [n] and the other on {B} [n].
[P12] Base latency measurement and adjustment | template: base local latency was measured the same way: using {method}, repeated {n} times.
[P13] Screening criterion | template: For both studies, users were screened to ensure {skill} - a minimum of {n} hours ... was required.
[P14] Table 1 content leaked into text (questions list) | template: Rate (low 1 to 5 high): Source Q1 ...
[P15] Scoring/round end, survey, table pointer | template: The questions in common for both studies are shown in Table 1.
### 4 Results - purpose: participants and skill difference
[P16] Participant counts and Table 2 pointer, definitions of scale | template: {Number-word} ({n}) users passed screening to participate in the {X} study.
[P17] Performance measures defined and Table 3 pointer | template: We measure user performance in terms of {A} ({definition}) and {B} ({definition}).
[P18] Fig 1 subpanel label leaked (artifact).
[P19] Scoping decision: do not compare groups directly | template: Given the {difference}, for the rest of this paper, we do not directly compare {X} but instead compare {Y}.
### 5 Analysis - purpose: head-to-head comparisons
[P20] Section roadmap: two subsections with cross-refs | template: This section compares {A} (Section 5.1) and {B} (Section 5.2) for {X}.
### 5.1 Performance
[P21] Define the measures in parentheses | template: {X} is assessed by {measure} (i.e., ...) and {measure}.
[P22] 5.1.1 Accuracy: figure intro, axes, worked example, encodings, regression stats, visual comparison, take-away | template: Figure {n} depicts {y} versus {x}. The x axis is ... The y axis is ... As a take-away, ...
[P23] 5.1.2 Score: "axes as in Figure 2", stats, "Again, visually", take-away, reference sentence | template: The axes and points are as in Figure {n}, but the data is ...
[P24] 5.1.3 Effect Size: definition, tests, thresholds, tables, per-study reading, sub-sampling check, take-away | template: An effect size provides a measure of ... We compare ... by paired t-tests (alpha = 0.05).
### 5.2 Quality of Experience
[P25] QoE measure definition and reverse coding | template: QoE is assessed from user responses to the {n} survey questions ...
[P26] Per-question regression statement | template: For each individual question, QoE degrades with {A} and {B} - the linear regressions fit the means well ...
[P27] Overall QoE and Figure 4 reading | template: For an overall measure of QoE, we compute the mean combined rating, weighting all questions equally.
[P28] Regression stats and take-away | template: As a take-away, a decrease in {A} by {x} improves {Y} by about {z}.
### 6 Conclusion - purpose: restate, enumerate, future work
[P29] Evidence-based closing claim with N and hours | template: Based on results from {n} users playing over {h} hours of {game} under controlled conditions, {A} has more impact than {B}.
[P30-P31] Numbered findings (1), (2) in prose, then "Future work may compare ..." with e.g. lists | template: Future work may compare {X} on additional {aspects}, such as {a}, {b}, as well as {c} to confirm that our results generalize.
## 3. Signature phrasing (verbatim)
section openers
- "Computer games are one of the world's most popular forms of entertainment, with global sales increasing at an annual rate of 10% or more [19]." [P2]
- "For local latency, Ivkovic et al. [11] find significant main effects for local latency on target tracking and acquisition tasks" [P8]
- "We use data obtained from two user studies, one focusing on local latency [13] and the other on network latency [14]." [P11]
- "This section compares user performance (Section 5.1) and Quality of Experience (Section 5.2) for network and local latencies." [P20]
paragraph openers
- "There have been studies on network latency and commercial games [8, 10]" [P4]
- "For network latency and FPS games, Armitage et al. [2] estimate the network latency tolerance threshold for Quake 3" [P9]
- "For both studies, users were screened to ensure a high-level of skill in CS:GO" [P13]
- "This difference in skill is born out via aggregate performance in the studies." [P17]
- "Player performance is assessed by weapon accuracy" [P21]
- "For each individual question, QoE degrades with network latency and local latency" [P26]
transitions
- "However, such studies often evaluate non-expert gamers or high-end latencies" [P4]
- "In short, local latency has about twice the impact as network latency for competitive FPS game players." [P6]
- "Again, visually, the slope for the local latency study is steeper than the slope for the network latency study." [P23]
- "Given the self-reported and observed difference in CS:GO skill between the two groups" [P19]
- "This means local latency makes game controls feel unresponsive" [P3]
introducing figures/tables
- "Figure 2 depicts weapon accuracy versus latency." [P22]
- "Figure 3 depicts player score versus latency." [P23]
- "The results are shown in Table 4 and Table 5." [P24]
- "Table 2 summarizes the participant demographics." [P16]
- "The questions in common for both studies are shown in Table 1." [P15]
- "Figure 4 depicts the results." [P27]
reporting results and numbers
- "As a take-away, a decrease in local latency by 100 ms improves QoE by about 1.6 points on a 5-point scale" [P28]
- "The points are the means for all users for that latency condition, bounded by 95% confidence intervals." [P22]
- "The regressions fit the mean values well for both studies" [P22]
- "Visually, the local latency slope is steeper than the network latency slope." [P22]
- "For reference, often less than a single point in a game separates the scores of top CS:GO players." [P23]
statistical reporting
- "with an R2 of 0.98 and p = .001 for the local latency study" [P22]
- "with an R2 of 0.99 and p < .001 for the local latency study" [P23]
- "paired t-tests (α = 0.05) for participants within each study" [P24]
- "The Cohen's d effect size assesses the differences in means in relation to the pooled standard deviation." [P24]
- "small effect sizes are anything under 0.2, medium is 0.2 to 0.5, large 0.5 to 0.8, and very large above 0.8" [P24]
describing the game/system
- "automatic AK-47 rifle on the small Mirage map in short, free-for-all rounds with 20 AI-controlled bots" [P11]
- "delaying the mouse and the keyboard with a custom tool called evlag" [P11]
- "in CS:GO, score = 2 × kills + assists, reported as points per minute" [P17]
describing procedure/participants/hardware
- "Forty-three (43) users passed screening to participate in the local latency user study" [P16]
- "a minimum of 100 hours of previous CS:GO play was required in order to participate" [P13]
- "using a high-framerate camera to capture and count the frames between the moment a user presses the mouse button" [P12]
- "The CS:GO log files are mined to determine number of hits, kills and assists by each user for each round" [P17]
citing prior work
- "Long and Gutwin [15] find target speed affects how much local latency increases target acquisition time" [P8]
- "Claypool et al. [4] show local latency and target speed exponentially impact target selection time." [P8]
- "Hoßfeld et al. [10] show players of the casual game Minecraft are insensitive to network latencies of up to 1 second." [P9]
- "in contrast to our work, these works do not compare local latency to network latency" [P10]
hedging/limiting
- "to the best of our knowledge, there has been no direct comparison between local latency and network latency" [P4]
- "The studies themselves were not designed to be directly comparable" [P11]
- "the lack of significance in the network latency study is only partly due to the smaller sample size" [P24]
limitations
- "we do not directly compare user performance for each group but instead compare the relative impact of latency on performance" [P19]
- "(not shown)" [P24]
future work
- "Future work may compare local latency and network latency on additional game aspects" [P31]
- "as well as other FPS games to confirm that our results generalize" [P31]
- "Possible studies also include alternate esports game genres" [P31]
conclusion closers
- "local latency has more impact on competitive FPS game players than does the same amount of network latency" [P29]
- "In general, for a baseline system with 125 total milliseconds of network latency and local system latency:" [P29]
abstract sentences
- "This paper assesses the effects of local latency and network latency on experienced Counter-strike: Global Offensive players" [P1]
- "Analysis of the results shows that local latency has about a 2x higher impact on player performance" [P1]
- "While researchers have studied the effects of both, a direct comparison has not been done" [P1]
## 4. Figures and tables
- Table 1 | 3 User Studies | table (3 columns: item, text, source) | questions Q1-Q4 with sources | fragment, no period: "Subjective questions per round" | "The questions in common for both studies are shown in Table 1." [P15] | after the reference
- Table 2 | 4 Results | table (demographics: age, skill, hours per study) | means with SD in parentheses | fragment: "Demographics" | "Table 2 summarizes the participant demographics." [P16] | immediately after
- Figure 1 | 4 Results | boxplot (1a, hours) plus mean/SD point plot (skill) | gray/blue boxes, outliers red pluses; points with SD bars | fragment "Self-reporting for CSGO"; long extra explanatory text in extracted caption | "Based on Figure 1a and Figure 1" (caption text) | no body-text reference found; sits before first reference
- Figure 2 | 5.1.1 | scatter with error bars plus dashed regression lines | x total latency, y accuracy percent improvement over 125 ms; blue network, black local; 95% CI | "Accuracy improvement" | "Figure 2 depicts weapon accuracy versus latency." [P22] | after
- Table 3 | 4 Results | table | mean accuracy and score with SDs in parentheses per study | "User performance summary" | "Table 3 gives the mean weapon accuracy and score from both studies, with standard deviations in parenthesis." [P17] | after
- Figure 3 | 5.1.2 | same as Fig 2 | y = score improvement per minute | "Score improvement" | "Figure 3 depicts player score versus latency." [P23] | after
- Table 4 | 5.1.3 | table of significance vs 125 ms | per condition | "Significance (compared to 125 ms)" | "The results are shown in Table 4 and Table 5." [P24] | after
- Table 5 | 5.1.3 | table of Cohen's d | per condition | "Effect size (compared to 125 ms)" | same sentence | after
- Figure 4 | 5.2 | scatter with CI and regression lines | y mean combined QoE rating (1-5) vs total latency | "QoE" | "Figure 4 depicts the results." [P27] | after
- Table 6 | after 5.2 | table of regressions | slopes per measure and study | "Linear regression" | "Table 6 summarizes the linear regressions from the above analysis in tabluar form." (caption text) | no body reference in extracted text
- Caption style overall: 1-4 word fragments, no final period; one long descriptive paragraph text for Fig 1a ended up in the caption block, with periods.
## 5. Numbers, units and statistics conventions
- Units: spaced ms ("100 ms", "25 ms"), but "125 milliseconds of total latency" in headline prose [P6]; "percent" spelled out in running prose ("6 percent") but "%" for 95% CI and sales ("10% or more").
- Number words: "sixty-eight (68) participants" [P5], "Forty-three (43) users" [P16]; digits for small counts in measurements ("4 survey questions", "20 AI-controlled bots", "10 times").
- Means and SD: "M = 25.2 ms, SD = 2.8 ms" [P12]; tables give "standard deviations in parenthesis" [P17]; "mean values are given with standard deviations in parentheses" [P16].
- Regression: "R2 of 0.98 and p = .001"; "R2 values from 0.901 to 0.999" [P26]; p written without leading zero.
- Test format: "paired t-tests (α = 0.05)"; no t, df values in prose; significance only in Table 4.
- Effect sizes: Cohen's d with thresholds; wording "small ... medium ... large ... very large"; no Bonferroni.
- Significance wording: "all the conditions are significant" [P24]; "the lack of significance".
- Rates and formulas: "score = 2 × kills + assists, reported as points per minute"; scale spelled "5-point scale", "(1-low to 5-high)", "(low 1 to 5 high)".
- Headline ratio: "about 2x", "about twice the impact".
## 6. Notable absences (things this paper never does)
- No numbered RQs or hypotheses; no contribution bullet list.
- No separate discussion or limitations section; no "Limitations" sentence beyond skill-difference caveat.
- No participant recruitment, compensation, ethics approval, apparatus detail (re-described only by citation).
- No t or df values, no Bonferroni, no ANOVA, no confidence interval numbers in prose.
- No first-person "I"; "we" used sparingly (about 6 times); "our" about 2 times.
- No acknowledgment of causal confounds between studies beyond skill difference and sample size.
- No figure-by-figure subcaptions with periods; no equations numbered.
- No qualitative comments from players; no tables in prose of raw means.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with the user group's desire and a "two main sources" sentence, then "While researchers have studied ..., a direct comparison has not been done."
2. Write "This paper assesses ..." / "This paper compares ..." as the method sentence (third-person paper actor).
3. Give a headline numerical result in both abstract and introduction, ending with "In short, ... about twice the impact".
4. State N as number word plus digits in parentheses: "sixty-eight (68) participants".
5. Close the introduction with a one-sentence, semicolon-joined roadmap: "The rest of this paper is organized as follows: Section 2 describes ...".
6. Cite prior work one sentence per author in present tense: "{Author} et al. [n] find/show/estimate ...", grouped by topic with "For {topic}," openers.
7. End related work with "in contrast to our work, these works do not ..." in one sentence.
8. Introduce every figure with "Figure N depicts {y} versus {x}." then define axes, points, error bars, lines, colors in separate short sentences.
9. Give regression stats as "with an R2 of 0.98 and p = .001 for the {X} study" and add "Visually, the {X} slope is steeper".
10. Mark the reading with "As a take-away, ..." at the end of each results subsection.
11. Spell "percent" in prose, "ms" with a space for units, "points per minute" for rates, "x axis"/"y axis" without hyphens.
12. Keep captions to short noun fragments without final periods, and end the paper with a numbered findings list in prose followed by "Future work may compare ... to confirm that our results generalize."
