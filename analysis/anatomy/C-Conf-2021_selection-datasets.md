# Anatomy: Datasets - Moving Target Selection with Delay (C-Conf-2021_selection-datasets)
## 1. Study type and thinking process
- Study type: measurement study / dataset (data-descriptor) paper with example analyses (user-study data reused from prior studies); also light model (regression) illustration.
- Research questions / goals (inferred, none numbered): (1) describe four public datasets of moving-target selection under controlled delay; (2) show how the data can be analysed (devices, demographics, comparison with prior work, modeling). Stated goal: "This paper describes publicly available datasets from four user studies on the effects of delay on the fundamental game action of selecting a moving target with a pointing device." [P1]
- Motivation chain:
  - Context: interactive multimedia and cloud games are growing; "Computer games are among the most popular interactive applications" [P2].
  - Problem: input delay (network RTT plus local delay) hurts performance and QoE [P3].
  - Known: super-linear delay effect on target selection; adaptation, repetition, individual/game/device/difficulty differences [P4].
  - Gap: need to generalize beyond narrow ranges, examine experience factors, jitter, broader demographics [P5].
  - "This paper": all of these would "benefit from access to datasets already gathered in prior studies" [P6]; open data supports replication.
  - Approach: contribute four datasets, 175+ users, two custom games (Puck Hunt, Juke!) [P7, P12].
  - Findings (illustrative): thumbstick takes about twice as long as mouse; self-rated skill relates to time (F(4, 176) = 17.86); super-linear delay effect; log-normal model with adjusted R2 0.96 [P26, P29, P35, P42].
  - Implications: more datasets for reproduction, modeling, comparison; other actions such as navigation [P44, P46].
- Design decisions with stated justification:
  - Single QoE question | minimize time and interruptions with hundreds of rounds | "each participant played hundreds of rounds so time and interruptions needed to be minimized" [P23]
  - 30-second cap per round | avoid frustration | "To avoid user frustration, if the user fails to select the target within 30 seconds" [P13]
  - Green start circle in Juke! | consistent starting position | "to ensure a consistent starting position" [P15]
  - Standardize delay and speed before modeling | regression on comparable scales | "we standardized the delay and speed by subtracting the means" [P37]
  - Log transform | distribution appears log-normal | "Since the distribution of elapsed times appears log-normal (not shown)" [P38]
  - Report baseline delay in README, add to added delay | user experience = base + added | "baseline delay has to be added to the added delay values reported in the data" [P11]
  - Use only Mouse-A and Mouse-B for the model | same device, lab-comparable | stated: "using the Mouse-A and Mouse-B datasets [14]" [P36]
- User study details (reported at dataset level):
  - IVs: added delay (11 levels 0-400 ms for Puck Hunt; 4 levels 0-250 ms for Juke!), target speed (3 levels, two ranges), device (mouse vs thumbstick), turn interval (3) and turn angle (4) in Juke!.
  - DVs: elapsed time to select, number of clicks (Puck Hunt), distance to target when clicked (Juke!), single 5-point Likert QoE question ("Rate the quality of experience of the last round"; "How much lag did you experience").
  - Design: each combination repeated 5 times, "completely randomized" (within subjects implied); counterbalancing not discussed.
  - N: "over 175 users" [P7], "Nearly 200 users" [P45]; ANOVA df implies 181 in Figure 4 data. Per-dataset N sits in Table 3 only.
  - Recruitment: university students at Westerdals (Norway) and WPI (U.S.); compensation not stated; session length only implied ("about one hundred hours of games" total).
  - Hardware: dedicated computer labs, LCD monitors; Mac OS/Apple in Norway, Windows PCs in U.S.; local delay in README.
  - Practice rounds, exclusions: not mentioned.
  - Demographics: age, gender ("male", "female", "other", "prefer not to say"), "rate yourself as a computer gamer" 1-5.
- Analysis actually performed and order: (1) device comparison Mouse-B vs Thumbstick, line plots with 95% CI; (2) demographics: boxplots of normalized time by self-rating, one-way between-subjects ANOVA; (3) comparison with Long and Gutwin via plotted lines; (4) log-normal regression models and PDF/CDF fit (R2 0.99, RMSE 0.03).
- Claim scoping/hedging: heavy use of "can", "could", "may indicate", "appears", "likely reason"; limits stated in own subsection 2.3; analyses framed as "illustrates by example" [P24].

## 2. Section-by-section move map
### Abstract - purpose: announce data contribution and example uses
[P1] Context-problem: harm of delay | template: When {process} cause {delay}, consequences can be both {adj} and {adj}.
[P1] Domain narrowing: games | template: In games, this type of delay can cause {effect}.
[P1] Prior findings: studies show negative impact | template: Studies on {topic} show {effect} on both {X} and {Y}.
[P1] Gap: further research | template: Further research could expand upon this knowledge with {more X}, as well as {comparison}.
[P1] Contribution: datasets | template: This paper describes publicly available datasets from {N} user studies on {topic}.
[P1] Contents and example analyses | template: They include {performance data}, such as {X}, and {demographic data}, such as {Y}.
### 1 INTRODUCTION - purpose: motivate open data
[P2] Context: multimedia ubiquity, games market | template: {Domain} are pervasive, with {features} available on devices ranging from {A} to {B} to {C}.
[P3] Problem: delay sources, cloud RTT, local delay | template: With a {system}, all {inputs} are delayed by {cause} [{cite}].
[P3] Importance claim | template: it is important to understand how {X} vary across {Y}.
[P4] Prior work synthesis | template: Studies of {action}, an action common to many games, found {result} [{cite}].
[P4] Contrast pair | template: On the one hand, {A} [cite]. On the other hand, {B} [cite].
[P5] Gap list | template: Despite recent progress, future endeavours need to {generalize}.
[P6] Value of data | template: All these research areas, and more, would benefit from access to {datasets}.
[P7] Contribution statement | template: This paper contributes {N} datasets from {studies} with over {N} users.
[P8] Roadmap (one sentence) | template: The rest of this paper is organized as follows: Section {n} {verb} {X}, Section {n} {verb} {Y}, and Section {n} {verb} {Z}.
### 2 DATASETS - purpose: overview and access
[P9] Overview of datasets with refs to prior studies | template: This section describes {N} sets of data obtained from prior user studies [cites]: {names}.
[P10] Repository URL, displayed alone.
[P11] Common design, relevance to game genres (enumerated 1) 2) 3) with examples), baseline delay definition | template: Target selection is a player action common to many game genres, including: 1) ...
### 2.1 Games - purpose: describe the two games
[P12] Mapping datasets to games | template: The datasets are obtained from two custom games: {G1} for {sets}, and {G2} for {set}.
[P13] Puck Hunt description (run-in subsubsection heading), objective, flow, scoring, cap | template: In {game}, depicted in Figure {n}(a), the objective is to {goal}.
[P14] Parameters: devices, target size/speed, delay levels, repetitions, QoE question, measures.
[P15] Juke! description, contrast with Puck Hunt | template: {Game} has the same objective, to {goal}. However, {game}'s {X} is governed by {Y}.
[P16] Juke! parameters.
[P17] Summary: Table 1 column-by-column explanation | template: Table {n} provides a summary of {X}, with the columns as follows: "{Col}" refers to {def}.
### 2.2 Users - purpose: participants and ethics
[P18] Setting, sites, ethics, consent.
[P19] Age boxplots, how to read the boxplot, interpretation.
[P20] Gender counts.
[P21] Self-rated skill, Table 2, mean/SD, skew sentence in parentheses.
### 2.3 Limitations - purpose: caveats on combining data
[P22] Pool differences (site, year, platform) | template: When comparing or combining the {N} datasets, ... but a limitation is that ...
[P23] QoE limited to one question, reasons.
### 3 EXAMPLE ANALYSES - purpose: preview of four uses
[P24] Section map | template: This section illustrates by example the use of the datasets in {N} different ways: {A} (Section n), {B} (Section n).
### 3.1 Devices - purpose: compare mouse vs thumbstick
[P25] Rationale for pair, figure reading guide (axes, trendlines, points, CI).
[P26] Findings: trend, exponential-looking, 2x ratio, holds across speeds.
### 3.2 Demographics - purpose: skill vs performance
[P27] Use statement | template: Responses to {X} can be used to answer queries related to {Y}.
[P28] Why test, grouping, Figure 4 explanation.
[P29] Reading figure, caveat on spread, ANOVA result.
### 3.3 Comparisons - purpose: compare to Long and Gutwin
[P30] One-line opener.
[P31] Prior study summary.
[P32] Which datasets comparable; Figure 5 axes.
[P33] Overall consistency, anomaly and likely reason.
[P35] Super-linear pattern, implication for fast targets.
### 3.4 Modeling - purpose: show analytic modeling
[P36] Value of models; "We illustrate this by ...".
[P37] Standardization.
[P38] Regression rationale.
[P39-P42] Models and R2 (equations lost in extraction).
[P43] Use of the model to generate times.
### 4 SUMMARY - purpose: recap, availability, future work
[P44] Context recap and need for datasets.
[P45] What paper presents; scale ("Nearly 200 users played about one hundred hours of games"); repo again.
[P46] Future work: isolated actions, navigation, comparative analysis and combined modeling.

## 3. Signature phrasing (verbatim)
Section openers
- "This section describes four sets of data obtained from prior user studies [5, 7, 9]" [P9]
- "This section illustrates by example the use of the datasets in 4 different ways" [P24]
- "The rest of this paper is organized as follows" [P8]
- "Responses to the datasets' demographics questions can be used to answer queries related to user background" [P27]
Paragraph openers
- "The effect of delay in games is clearly a multi-faceted challenge" [P5]
- "Each dataset was obtained from users playing a game with controlled amounts of delay" [P11]
- "Results from the target selection datasets can be compared to prior studies." [P30]
- "Analytic models of player performance lay the groundwork for a broad exploration of the impact of delay in games." [P36]
- "The demographic questionnaire also included a gender question" [P20]
Transitions
- "On the one hand, players are able to adapt when the delay is constant and actions are predictable [21]." [P4]
- "On the other hand, repeated motor-visual interactions are typical of games" [P4]
- "Moreover, the effect of delay varies across individuals [19]" [P4]
- "In addition, the Norway study used Mac OS and Apple computers and hardware" [P22]
- "However, the spread indicated by the boxes shows that some individuals" [P29]
- "This, in turn, can help improve the performance of multimedia systems" [P6]
Introducing figures/tables
- "Table 1 provides a summary of the main variables for the game in each dataset, with the columns as follows" [P17]
- "Figure 2(a) shows boxplots depicting the age distribution for each dataset." [P19]
- "Figure 4 shows boxplots (as in Figure 2(a)) of normalized elapsed time on the y-axis" [P28]
- "This allows for a direct, visual comparison of results, shown in Figure 5." [P32]
- "Figure 3(a) and Figure 3(b) depict graphs of selection time versus delay, with data grouped by target speed." [P25]
Reporting results and numbers
- "Comparing the thumbstick data to the mouse data shows the thumbstick as a selection device takes about twice as long" [P26]
- "Overall, there is an increase in mean selection time as delay increases." [P26]
- "The models have an adjusted R2 of 0.96 for both." [P42]
- "The model has an excellent fit for the data with R2 of 0.99 and RMSE of 0.03." [caption Fig 6]
- "The x-axes are the total input delays (added delay + base delay)" [P25]
Statistical reporting
- "A one-way between subjects ANOVA test shows there was a significant effect of self-rated skill on elapsed time at the 0.05 significance level" [P29]
- "F(4, 176) = 17.86, p < .001." [P29]
- "shown with a 95% confidence interval" [P25]
- "with the mean and standard deviation (SD) reported by in the last two columns" [P21]
Describing the game/system
- "the objective is to select the moving target, a bouncing black ball (the puck) that moves with kinematics (velocity)" [P13]
- "The game is scored via a timer that counts up from zero at the beginning of each round" [P13]
- "Juke!'s target movement is governed by force-based physics (acceleration), turn angle and turn frequency." [P15]
- "Each combination of speed and delay is repeated five times, completely randomized." [P14]
Describing procedure/participants/hardware
- "All user studies were conducted in dedicated computer labs where users played the game in isolation" [P18]
- "The studies conducted in the U.S. received IRB approval prior to user recruiting." [P18]
- "Most users were relatively young, reflecting the typical ages of undergraduate and graduate students" [P19]
- "a single 5-point Likert-scale question (“Rate the quality of experience of the last round”)" [P14]
Citing prior work
- "Long and Gutwin [17] measured selection time for two different sized targets (40 mm and 80 mm)" [P31]
- "They found significant main effects for delay on selection time" [P31]
- "Based on prior work ascertaining the most parsimonious models of mean elapsed time [9], we propose the following models" [P39]
Hedging/limiting
- "The likely reason for this difference is that the target width for the Juke! study was 8 mm" [P33]
- "This increase appears exponential over the range of delays tested." [P26]
- "may indicate if self-rated game skills are reasonable indicators of actual game performance" [P28]
Limitations
- "but a limitation is that they are from different pools" [P22]
- "the Norway study was not (obviously)" [P22]
- "The QoE assessment was limited to a single question on responsiveness for each study." [P23]
Future work
- "The potential for future work in this area is great." [P46]
- "Few studies look at isolated game actions, implying that there are several other interactions modes to explore" [P46]
- "thus additional study of the effects of delay jitter on game action is warranted" [P5]
Conclusion closers
- "Additional studies would also extend the grounds for comparative analyses and combined modeling and simulation." [P46]
- "Accompanying this paper, we make the datasets available for use through a public git repository" [P45]
Abstract sentences
- "Example analysis illustrating the use of the datasets is shown, including comparison of pointing devices, demographic analysis with performance, and analytic modeling." [P1]
- "When software and hardware processes cause delay between user input and resultant output, consequences can be both harmful and annoying." [P1]

## 4. Figures and tables
Figure 1 | 2.1 Games | screenshots (a) Puck Hunt, (b) Juke! | game scenes | "Users click on the moving target with a cursor. The game adds delay..." two sentences, final period | "depicted in Figure 1(a)" [P13] | at start of 2.1 page 2, near first reference
Table 1 | 2.1.3 | summary table, rows = datasets | Rounds, Performance Measures, Test Conditions, Local Delay, Input Device | "Summary of dataset game variables" noun phrase, no period | "Table 1 provides a summary of the main variables" [P17] | right after first reference
Table 2 | 2.2 | counts of self-rated skill 1-5 per dataset with mean, SD | "Dataset breakdown of self-rated skill" no period | "Table 2 shows the breakdown of self-rated skills for each dataset" [P21] | after reference
Figure 2 | 2.2 | (a) boxplots of age per dataset (mean '+', outlier dots), (b) stacked bar of gender (blue males, pink females) | "Dataset user demographics" no period | "Figure 2(a) shows boxplots depicting the age distribution" [P19]; panel (b) described in an extracted caption "Figure 2(b) shows a stacked bar chart..." | near reference
Table 3 | 2.2 | dataset, age mean (SD), gender, skill | "Summary of dataset participant variables" no period; long column-by-column explanation as separate text | column explanation: "“Age” is the mean participant age in years, with the standard deviation in parentheses" | placed page 4
Figure 3 | 3.1 | (a)/(b) line plots delay (x) vs time (y), trendlines per device, 95% CI points, grouped by target speed | "Mean selection time versus delay" no period | "Figure 3(a) and Figure 3(b) depict graphs of selection time versus delay" [P25]; "Comparing Figure 3(a) to Figure 3(b)" [P26] | same page as reference
Figure 4 | 3.2 | boxplots normalized time by self-rating, "n=" labels | "Elapsed time versus self-rated skill" no period | "Figure 4 shows boxplots (as in Figure 2(a))" [P28] | after reference
Figure 5 | 3.3 | lines, delay (ms) vs elapsed time (ms), five groups by target speed (mm/s) | "Selection time, targets moving in a line, data grouped by target speed" no period | "shown in Figure 5" [P32]; "(e.g., “Mouse-B 418 mm/s” in Figure 5)" [P35] | after reference
Figure 6 | 3.4 | PDF/CDF of empirical (blue) vs model (red) | "PDF of modeled data and empirical data" no period | "Figure 6 shows the model generated data compared to the actual data." (text in caption extraction) | after modeling text
Caption style: mostly short noun-phrase fragments, no final period (Fig 2-6, Table 1-3); Figure 1 is two full sentences with periods.

## 5. Numbers, units and statistics conventions
- Units are spaced and abbreviated: "28 mm", "30 seconds", "(0, 25, 50 ... and 400 ms)", "42, 84, 126 mm/s", "240 milliseconds" once spelled out in the intro [P3]; "ms" otherwise. Axis label "Elapsed Time (milliseconds)" [P34].
- Counts: small numbers spelled as digits in parameters ("5 times" [P16]) but "repeated five times" [P14]: inconsistent. "over 175 users" [P7], "Nearly 200 users" [P45].
- Percent: "9%" and "$120 Billion USD" [P2]; "95% confidence interval" [P25].
- Mean and SD named in words: "mean and standard deviation (SD)" [P21]; Table 3 uses "mean ... with the standard deviation in parentheses".
- Test report: "F(4, 176) = 17.86, p < .001." [P29]; significance level stated: "at the 0.05 significance level".
- Model fit: "adjusted R2 of 0.96"; "R2 of 0.99 and RMSE of 0.03".
- Standardization constants given inline: "(Delay 206 ms, Speed 683 px/s)".
- Ratios in prose: "about twice as long", "this 2x elapsed time".
- Effect sizes: none. No Bonferroni or post hoc. Significance wording: "significant effect".
- Speed-unit inconsistencies (mm/s in Table/Games vs px/s in modeling; "Mouse-B 418 mm/s" vs "434 mm/s") are in the paper.

## 6. Notable absences (things this paper never does)
- No numbered research questions or hypotheses; no contribution bullet list.
- No related work section (prior work woven into Introduction and 3.3).
- No effect sizes, post hoc tests or corrections.
- No discussion section; no conclusion titled "Conclusion" (it is "Summary").
- No Oxford-style hedging counts; no "we found" for new empirical results.
- No participant compensation, session length, practice rounds or exclusion criteria.
- No counterbalancing statement beyond "completely randomized".
- No "our" ownership of the studies; they are "prior user studies" by "the researchers".
- No first-person "we" in sections 1 and 2; "we" only in 3.2 ("We grouped"), 3.4, and the repository sentence.
- No colored emphasis or bullet lists in prose except one inline 1) 2) 3) enumeration.

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a general harm sentence about delay, then narrow to games, then name the paper's contribution with "This paper describes ...".
2. Write the intro as context, problem, "On the one hand ... On the other hand", gap list, value statement, contribution sentence, then a one-sentence roadmap with "Section n provides ..., Section n gives ..., and Section n summarizes".
3. Use "This paper contributes {N} ..." and "This section describes ..." as section openers; refer to the paper as "this paper".
4. Cite prior work as bracketed numbers, with the cited author as the subject and past tense for findings ("Long and Gutwin [17] measured ... They found ...") but present tense for general claims.
5. Describe data by dataset name (Mouse-A, Thumbstick) in code-like proper nouns, and describe each game with "the objective is to ..." plus parameters and "completely randomized".
6. Explain every table by quoting its column names in curly quotes with "refers to", "is", or "denotes".
7. Introduce each figure with "Figure N shows/depicts ..." then give axes ("The x-axis is ..., the y-axis is ..."), what each point is, and the error bars (95% CI), then interpret in a separate "Overall," paragraph.
8. Use a "Limitations" subsection inside the data description with "but a limitation is that ..." and parenthetical asides such as "(obviously)".
9. Report ANOVA in the form "A one-way between subjects ANOVA test shows there was a significant effect of X on Y at the 0.05 significance level, F(4, 176) = 17.86, p < .001."
10. Hedge interpretation with "appears", "likely reason", "may indicate", and give the explanation in a following sentence.
11. Caption with short noun-phrase fragments without a final period ("Mean selection time versus delay").
12. Close with a "Summary" that restates scale ("Nearly 200 users played about one hundred hours of games"), repeats the repository address, and ends on "The potential for future work in this area is great."
