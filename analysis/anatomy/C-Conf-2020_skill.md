# Anatomy: 'Git Gud!' - Evaluation of Self-Rated Player Skill Compared to Actual Player Performance (C-Conf-2020_skill)
## 1. Study type and thinking process
- Study type: measurement study (secondary analysis of 4 earlier user studies); short conference paper (CHI PLAY, 2020).
- Research questions / goals (verbatim if stated, else inferred and marked "inferred"):
  - Stated as a question: "is asking directly, as was done in these prior studies, a good way to effectively categorize players of different skill levels, also considering gender?" [P2]
  - Stated hypothesis: "Our analysis is guided by our main hypotheses that self-rated player skills correlate with player performance." [P12]
  - Stated goal: "The goal of this research paper is to analyze the self-rating of gamer skill in relation to in-game performance." [P25]
  - No numbered RQs; the three numbered findings in the introduction act as the contribution list (inferred: RQ1 accuracy of self-rating, RQ2 scale granularity, RQ3 gender).
- Motivation chain:
  - Context: "Most video games take time to master both in understanding what tasks meet the game challenges and in executing the tasks well." [P2]
  - Origin: the paper "grew out of a planned study which needed to ascertain player skill for recruiting participants." [P2]
  - Prior work: elite gamers' self-perceptions align with performance [5].
  - Gap: gender research suggests "females may be under-recognized compared to males for the same skill" [8].
  - This paper: reanalyses data from 4 prior studies (181 users, 25% female, over 700 game rounds).
  - Approach: normalize time per study, pool, group by self-rating, ANOVA plus Mann-Whitney U with Bonferroni.
  - Findings: self-rating predicts median performance; 5-point scale gives only 3 tiers; genders comparable but unequal use of the scale extremes.
  - Implication: ask on a 5 point scale, group into 3 tiers in post-study analysis.
- Design decisions with their stated justification:
  - Reuse 4 prior datasets | all isolate one action | "a custom game with a focus on one player action" [P7]
  - Normalize by study mean | game conditions differ | "Since the games conditions are slightly different between the four studies, we normalize the data" [P13]
  - Mann-Whitney U with Bonferroni | skewed data, small groups | "Since elapsed times were observed to be skewed right and some self-rated skill groups had fewer than 30 participants" [P16]
  - Drop 4 users | too few for analysis | "Since four is too few to provide for any meaningful statistical analysis of that group, they are removed" [P11]
  - Merge groups 1-2 and 4-5 | no significant difference between them | "Hence, we explore combining self-rated skill groups 1-2 and self-rated skill groups 4-5" [P22]
  - Details deferred | space | "Space restricts the details provided, but more information is in our technical report [10]." [P12]
- If a user study: not a new user study. Pooled data: IVs self-rated skill (1-5), gender; DV normalized elapsed (target selection) time, lower is better. Between subjects. N = 181 (136 males, 45 females) after removing 4 unspecified. Games: Puck Hunt (Mouse-A, Mouse-B, Thumbstick) and Juke! (Motion/mouse). Targets 28 mm (Puck Hunt) or 8 mm (Juke!); delays 0 to 400 ms; each combination 5 times. Labs with adequate hardware, LCD monitors. Questionnaire item "rate yourself as a computer gamer", 5 point scale (1-low to 5-high); gender options male/female/other/prefer not to say. Recruitment, compensation, session length, practice rounds, exclusions beyond the 4 users: not reported.
- Analysis actually performed and order of results:
  - Normalization and pooling (3.1), boxplots by self-rating (Fig 1), one-way between-subjects ANOVA, pairwise Mann-Whitney U with Bonferroni (Table 2), linear regression on all users and on medians.
  - Gender split (3.2): ANOVA per gender, Mann-Whitney male vs female per skill group (Table 3), targeted comparison of females 4 vs males 5.
  - Combined groups (3.3): ANOVA with 3 groups, Mann-Whitney (Table 4), Fig 3.
  - Order: overall effect, then gender, then regrouping; related work placed after analysis.
- How claims are scoped, generalized and hedged:
  - Scope limited to "a basic game-task" and "a single game action"; conclusion admits "remains an open research question".
  - Hedges: "may help account for gender biases", "may be a weak predictor", "may be effective", "suggest".
  - Individual vs average distinction: "skill does not always reflect every individual performance".
  - Sample caveat: "All datasets are skewed towards young, male adults" (Table 1 text).
## 2. Section-by-section move map
### Abstract - purpose: summarize question, data, three findings, recommendation
[P1] Single-paragraph abstract: states purpose, data source, findings, recommendation | template: This paper evaluates {construct} as a method of {goal} by analyzing data gathered in {N} previous user studies. Analysis confirms ... but that ... and that ...
### 1 Introduction - purpose: motivate, state question, preview findings
[P2] Context + origin + prior work + gap + question: general claim, origin of study, prior finding, contrast with "However", question with "Thus" | template: Most {X} take time to ...; This paper grew out of {origin}. Past work ... showed ... [5]. However, there is research ... Thus, this study was born of ... : {question}?
[P3] Data and approach with headline numbers: "we use data gathered from ..." then "Analysis of {N} users ... shows:" | template: To answer our research questions, we use data gathered from {N} previous user studies that ...
[P4] Finding 1 (numbered): finding plus caveat "Note, ..." | template: 1) {Finding}. Note, {caveat}.
[P5] Finding 2: scale granularity and recommendation | template: 2) {Finding}. {Recommendation} may help account for {issue}.
[P6] Finding 3: gender comparison with "However" contrast | template: 3) In our datasets, {finding}. However, {contrast}, despite {fact}.
### 2 Datasets - purpose: describe the pooled data
[P7] Dataset list and shared task | template: We use {N} sets of data obtained from prior user studies [1-3]: {names}.
[P8] Game and parameters of three datasets | template: The {A}, {B} and {C} datasets were gathered with a custom game called {G} in which each round, the user tries to ...
[P9] Device differences | template: For the first two datasets, {A} and {B}, users played ... with {device}. For the third dataset, ...
[P10] Fourth dataset and game | template: For the fourth dataset, users played a custom game called {G} ... {G} is like {H} but ...
[P11] Common procedure and questionnaire; exclusion of 4 users | template: All user studies were conducted in ... Before playing, each participant completed ...
### 3 Analysis - purpose: framing
[P12] Hypothesis statement and pointer to technical report | template: Our analysis is guided by our main hypotheses that {X} correlate with {Y}. Space restricts the details provided, but ...
### 3.1 Player Performance - purpose: define measure, show overall relationship
[P13] Definition of performance measure and normalization | template: The performance of each user is the average of ... Users with normalized values below 1 are better than average ...
[P14] Purpose sentence, then figure introduction and boxplot legend | template: In order to assess if {X}, the ... are grouped by ... Figure N shows boxplots of {y} on the y-axis for users clustered by {x} on the x-axis.
[P15] Reading the figure: trend then "However" spread caveat | template: From the figure, the mean and median ... decrease (improve) approximately linearly with ... However, the spread ...
[P16] ANOVA result and post-hoc justification | template: A one-way between subjects ANOVA shows a significant effect of {X} on {Y} at the 0.05 significance level for the {k} conditions, F(df) = x, p < .001.
[P17-P18] Regression: correlation and prediction equations (paragraph split mid-sentence by PDF) | template: The correlation between ... was significant but only weakly negatively correlated, R2 = x, p < .001.
### 3.2 Player Performance by Gender - purpose: test gender effect
[P19] Per-gender ANOVA | template: A one-way between subjects ANOVA for both males and females shows ...
[P20] Male vs female Mann-Whitney, table pointer | template: ... were compared using Mann-Whitney U tests, the results shown in Table 3.
[P21] Observation about missing cell and targeted test | template: We note that there are no females that ..., whereas {n} males ({p}%) ... A Mann-Whitney U test indicates ..., U = 152, p = 0.114.
### 3.3 Combined Self-rated Skill Groups - purpose: justify and test 3 tiers
[P22] Reasoning from Table 2 to merge groups | template: From Table 2, there is no statistically significant difference between ... Hence, we explore combining ...
[P23] ANOVA on 3 groups and Table 4 | template: A one-way between subjects ANOVA shows ... for the three conditions, F(2, 176) = 33.12,p < .001. Table 4 has ...
### 4 Related Work - purpose: situate and explain findings
[P24] Single dense paragraph: grouped citations with explanatory function, closing "Our work builds upon" | template: {Author A} [x], {B} [y] and {C} [z] point out that ..., which might provide a way to interpret ...
### 5 Conclusion - purpose: restate and extend
[P25] Goal restatement and data summary with N | template: The goal of this research paper is to ... We use results from ... Analysis of {N} users ... shows:
[P26] Numbered finding 1 with caveat "For individual players, however" | template: 1) {Finding}. For {X}, however, {hedged finding}.
[P27] Numbered finding 2 | template: 2) A {scale} only provides {k} levels of differentiation: ...
[P28] Numbered finding 3 | template: 3) Very few ... and no ... However, ... comparable across ...
[P29] Recommendation | template: Our findings suggest that an effective way of ... is to ..., but to ...
[P30] Future work, open question, further suggestions in one paragraph | template: Future work is to {analyze X}, ... remains an open research question. {Prior finding} [9], {alternative} are also worth exploring.
## 3. Signature phrasing (verbatim quotes)
Section openers:
- "Most video games take time to master both in understanding what tasks meet the game challenges and in executing the tasks well." [P2]
- "We use 4 sets of data obtained from prior user studies [1–3]: Mouse-A, Mouse-B, Thumbstick and Motion." [P7]
- "Our analysis is guided by our main hypotheses that self-rated player skills correlate with player performance." [P12]
- "Work related to ours deals with self-efficacy ratings" [P24]
- "The goal of this research paper is to analyze the self-rating of gamer skill in relation to in-game performance." [P25]
Paragraph openers:
- "This paper grew out of a planned study which needed to ascertain player skill for recruiting participants." [P2]
- "The performance of each user is the average of their target selection time across all trials in their user study." [P13]
- "For the fourth dataset, users played a custom game called Juke! with a mouse." [P10]
- "We note that there are no females that self-rated their skills as 5, whereas 45 males (33%) self-rated their skills as 5." [P21]
- "From the figure, the mean and median normalized elapsed times decrease (improve) approximately linearly with self-rated skill." [P15]
Transitions:
- "However, there is research on gender and player performance that suggests females may be under-recognized" [P2]
- "Thus, this study was born of a practical motivation" [P2]
- "Hence, we explore combining self-rated skill groups 1-2 and self-rated skill groups 4-5" [P22]
- "However, the spread indicated by the boxes shows that some users with lower self-ratings performed better" [P15]
- "For individual players, however, self-rated skill may be a weak predictor" [P26]
Introducing figures/tables:
- "Figure 1 shows boxplots of normalized elapsed time on the y-axis for users clustered by self-rating on the x-axis." [P14]
- "Each box depicts quartiles and median with the mean shown with a ‘+’." [P14]
- "Table 4 has the corresponding Mann-Whitney U tests." [P23]
- "Figure 3 shows boxplots as in Figure 1, but with the 1-2 and 4-5 self-rated skill groups combined." [caption text]
- "Table 2 depicts the results of the Mann-Whitney U tests." [caption text]
Reporting results and numbers:
- "Analysis of 181 users (25% female) playing over 700 game rounds shows:" [P3]
- "Users’ predicted normalized elapsed time is equal to: 1.5 −0.14 × skill, where skill is the self-rated skill." [P17]
- "only two males self-rated at the lowest skill and no females self-rated at the highest skill" [P6]
- "Users with normalized values below 1 are better than average and values above 1 are worse than average." [P13]
- "All results are significant, indicating the median elapsed time is greater for skill group A than for skill group B" [P23]
Statistical reporting:
- "A one-way between subjects ANOVA shows a significant effect of self-rated skill on elapsed time at the 0.05 significance level" [P16]
- "F(4, 176) = 17.86, p < .001" [P16]
- "comparisons used the Mann-Whitney U test with Bonferroni correction" [P16]
- "for males F(4, 131)) = 5.20, p < .001, and for females F(3, 40) = 3.78, p = 0.018." [P19]
- "(median = 0.94) than for self-rated skill 5 males (median = 0.82), U = 152, p = 0.114." [P21]
- "was significant but only weakly negatively correlated, R2 = 0.28, p < .001." [P17]
Describing the game/system:
- "Each dataset was obtained from users playing a custom game with a focus on one player action" [P7]
- "Selecting a moving target is a player action common to several PC game genres (e.g., shooters)." [P7]
- "The user is scored via a timer that stops when the target is selected." [P8]
- "Juke! is like PuckHunt but the target moves with force-based physics (e.g., acceleration)" [P10]
Procedure/participants/hardware:
- "All user studies were conducted in dedicated computer labs with computer hardware more than adequate to support the games and LCD monitors." [P11]
- "Before playing, each participant completed informed consent forms and demographic questionnaires." [P11]
- "The questionnaire included the question “rate yourself as a computer gamer” with responses given on a 5 point scale (1-low to 5-high)." [P11]
- "with each combination of delay and speed played 5 times." [P8]
Citing prior work:
- "Past work analyzing elite gamers showed self-perceptions of skill tends to align with performance [5]." [P2]
- "Dunning [4], Simons [12] and Ocay [7] point out that people tend to overestimate skills at lower levels of mastery" [P24]
- "Nietfeld [6] and Ocay [7] indicate self-rated skill does not always translate globally into game success" [P24]
- "Our work builds upon this previous work by providing a specific evaluation" [P24]
Hedging/limiting:
- "Note, skill does not always reflect every individual performance since that can vary from game to game." [P4]
- "Shih [11] may help explain why women are more likely to self-rate at the lowest skill" [P24]
- "may help account for gender biases in the self-rating scale" [P5]
- "Visually, there is considerable overlap between the boxes" [P21]
Limitations:
- "Since four is too few to provide for any meaningful statistical analysis of that group, they are removed from user counts" [P11]
- "Note, however, that there are only 2 males in this group." [caption text]
- "All datasets are skewed towards young, male adults (similar to the university population drawn from)" [Table 1 text]
- "Space restricts the details provided" [P12]
Future work:
- "Future work is to analyze such data, comparing and combining accuracy with elapsed time for a richer measure of player performance." [P30]
- "remains an open research question" [P30]
- "are also worth exploring" [P30]
Conclusion closers:
- "This should allow future studies to effectively deploy player skill levels in the analysis, while helping account for gender biases" [P29]
- "Our findings suggest that an effective way of differentiating player skill is to administer the self-rated skill question on a 5 point scale" [P29]
Abstract sentences:
- "This paper evaluates the efficacy of self-rated skill as a method of differentiating player performance" [P1]
- "Analysis confirms that self-rated skill can be effective for differentiating actual performance on average" [P1]
## 4. Figures and tables
Table 1 | 2 Datasets | table of dataset variables (per-dataset N, gender, self-rated skill summary; image not opened) | caption "Summary of dataset variables" fragment, no final period | text "Table 1 provides a summary of the main variables in the datasets." | appears right after Section 2 (placed on page 2; in-text mention given in the caption block)
Figure 1 | 3.1 | boxplot; y normalized elapsed time, x self-rated skill 1-5, mean "+", outlier dots, n= labels | "Elapsed time versus self-rated skill" fragment, no final period | "Figure 1 shows boxplots of normalized elapsed time on the y-axis for users clustered by self-rating on the x-axis." | sits on page 2, before or at first reference
Table 2 | 3.1 | Mann-Whitney U pairwise tests, significant bold | "Mann-Whitney U test for self-rated skill" fragment, no period | "Table 2 depicts the results of the Mann-Whitney U tests." | first referenced after Fig 1 discussion
Figure 2 | 3.2 | boxplots by gender; x labels "M=" and "F=" | "Elapsed time versus self-rated skill by gender" no period | "Figure 2 shows boxplots as in Figure 1 but broken down by gender." | in 3.2, text P19-P21 never names Fig 2 in prose; reading is in caption block
Table 3 | 3.2 | Mann-Whitney male vs female per skill | "Mann-Whitney U test for gender" no period | "the results shown in Table 3" [P20] | after first reference
Figure 3 | 3.3 | boxplot with combined 1-2, 4-5 groups | "Elapsed time versus combined self-rated skill" no period | "Figure 3 shows boxplots as in Figure 1, but with the 1-2 and 4-5 self-rated skill groups combined." | 3.3 page 3
Table 4 | 3.3 | Mann-Whitney on 3 tiers | "Mann-Whitney U test for combined self-rated skill" no period | "Table 4 has the corresponding Mann-Whitney U tests." [P23] | after reference
Note: captions are short noun-phrase fragments; the figure-reading paragraphs seem to be partly placed in the extracted caption block, so the main text relies heavily on the figures for explanation.
## 5. Numbers, units and statistics conventions
- Numerals for all counts: "4 previous user studies", "181 users", "over 700 game rounds", "5 point scale"; spelled out only in "only two males", "three tiers"/"3 tiers" (mixed), "only four users".
- Spaced units: "28 mm", "400 ms", "154, 308 and 434 mm/s", "30, 90, and 150 ms".
- Percentages unspaced: "(25% female)", "45 males (33%)".
- Scale: "(1-low to 5-high)", "5 point scale" (no hyphen) vs "5-point scale" in P5; inconsistent.
- ANOVA: "F(4, 176) = 17.86, p < .001"; once "F(3, 40) = 3.78, p = 0.018" (p written with leading zero when exact); typo "F(4, 131)) = 5.20".
- Mann-Whitney: "U = 152, p = 0.114" with medians in parentheses "(median = 0.94)".
- Regression: "R2 = 0.28, p < .001" and "R2 = 0.99, p < .001"; equation "1.5 −0.14 × skill".
- Significance level stated: "at the 0.05 significance level"; correction named: "Bonferroni correction".
- No effect sizes (no Cohen's d or eta squared); no confidence intervals; no SDs reported in prose.
- Significance wording: "significant", "not significant", "not statistically different", "statistically significant difference".
- Outlier rule: "Points higher or lower than 1.4 × the inter-quartile range are outliers".
- Normalized time unit: "normalized seconds"; values around 1 = average.
- Decimal values: two decimals for medians, 0.01 precision in coefficients.
## 6. Notable absences (things this paper never does)
- No abstract number detail beyond "4 previous user studies" (no N, no p-values).
- No roadmap sentence, no explicit numbered RQs, no standalone "Contributions" heading.
- No Discussion or Limitations section; limitations are scattered in dataset text and conclusion.
- No participant recruitment, compensation, ethics approval details, or session length.
- No effect sizes, confidence intervals, SDs, or exact-test assumption checks beyond skewness remark.
- No first-person "I"; "our" appears sparingly; no "players" as the prime person noun (uses "users", "participants", "males/females").
- No figure for the regression; equations only in prose.
- No acknowledgments or references text in the extracted body.
- No detailed related work survey; a single paragraph.
- No hedging via "might" in results; hedges concentrated in intro, related work, conclusion.
## 7. The 12 most specific rules an imitator must follow
1. Open the introduction with a general claim about games ("Most video games take time to master ...") and then state the origin of the study in the second sentence.
2. Use "However," to introduce the gap and "Thus," to state the question, which is phrased as a direct question ending with "?".
3. Preview findings as a numbered list "1) ... 2) ... 3) ..." introduced by "Analysis of {N} users ... shows:", and repeat that list in the conclusion.
4. Say "users" for participants in methods and results, "males"/"females" for gender groups.
5. Describe data as "datasets" with capitalized names (Mouse-A, Thumbstick) and a sentence "For the {ordinal} dataset, users played ...".
6. Report ANOVA exactly as "A one-way between subjects ANOVA shows a significant effect of X on Y at the 0.05 significance level for the {k} conditions, F(df1, df2) = x, p < .001."
7. Justify nonparametric tests with a "Since ..." clause (skewed right, groups under 30) and name "Mann-Whitney U test with Bonferroni correction".
8. Introduce a figure with "Figure N shows boxplots of {y} on the y-axis for users clustered by {x} on the x-axis." and then read it with "From the figure, ...".
9. Follow a trend statement with an "However," sentence about spread or overlap.
10. Caption tables and figures with short noun-phrase fragments, no final period ("Elapsed time versus self-rated skill").
11. Write related work as one paragraph, present tense ("point out", "indicate", "may help explain"), ending with "Our work builds upon this previous work by ...".
12. End the conclusion with a recommendation paragraph ("Our findings suggest ...") and a final paragraph starting "Future work is to ..." and "remains an open research question".
