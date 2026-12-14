# Voice: Datasets - Moving Target Selection with Delay (C-Conf-2021_selection-datasets)
claypool_lab | 2021 | Proceedings of the ACM Multimedia Systems Conference (MMSys)
## A. Section by section
### Abstract
- Moves in order: harm-of-delay opener: general consequence statement; games narrowing: delay effects in games; prior findings: negative impact; gap: further research; contribution: datasets from four studies; contents: performance and demographic data; example analyses: devices, demographics, modeling.
- Sentence shapes: "When software and hardware processes"; "In games, this type of"; "Studies on delayed game actions"; "This paper describes publicly available"; "They include performance data, such"; "Example analysis illustrating the use". Present tense, "this paper" as actor, passive for the last sentence ("is shown"), 20-30 words, one parenthesis-free abstract, no numbers except "four".
- Templates:
  - When {causes} cause {delay}, consequences can be both {adj} and {adj}.
  - Studies on {X} show {negative impact} on both {A} and {B}.
  - This paper describes publicly available datasets from {N} user studies on {topic}.
  - They include {data type}, such as {X}, and {data type}, such as {Y}.
- Quotes: "This paper describes publicly available datasets from four user studies" [P1]; "Example analysis illustrating the use of the datasets is shown" [P1].
### Introduction
- Moves in order: context: multimedia and cloud games; problem: delay sources and effects; prior work: super-linear selection effect, adaptation, individual differences; gap list: generalization, experience, jitter, demographics; value of open data; contribution: four datasets; roadmap.
- Sentence shapes: "Interactive multimedia applications are pervasive"; "With a cloud-based streaming game"; "On the one hand, players"; "Despite recent progress, future endeavours"; "All these research areas"; "This paper contributes four". Present tense with past for cited findings; "this paper" acts; cited authors are numbers in brackets; sentences 20-30 words with lists of three; numbers rare (240 ms, 9%).
- Templates:
  - With a {service}, all {inputs} are delayed by {cause} [{cite}].
  - On the one hand, {A} [{cite}]. On the other hand, {B} [{cite}].
  - {Topic} would benefit from access to {datasets} in order to {do X}, {Y}, or {Z}.
  - This paper contributes {N} datasets from {studies} with over {N} users.
  - The rest of this paper is organized as follows: Section {n} {verb} {X}, and Section {n} {verb} {Y}.
- Quotes: "it is important to understand how delay effects vary across fundamental game actions" [P3]; "The effect of delay in games is clearly a multi-faceted challenge" [P5]; "This paper contributes four datasets from user studies with over 175 users" [P7].
### Related work
- absent: prior work appears in the Introduction [P4] and in Section 3.3 [P31] only.
### Methodology or system (Section 2 Datasets, 2.1 Games, 2.2 Users)
- Moves in order: overview of datasets and prior studies; repository URL; common design and genre examples; baseline delay definition; per-game description (objective, flow, scoring, cap); parameters (speed, delay, repetitions, QoE question, measures); table summary with column definitions; sites and ethics; age, gender, skill with figure/table.
- Sentence shapes: "The datasets are obtained from"; "In Puck Hunt, depicted"; "The user proceeds through"; "Each combination of speed"; "Players use a mouse"; "All user studies were conducted". Present tense for the game, past passive for studies ("were conducted"), "the user" and "users" as people, "players" for roles; parentheses carry units, lists and examples; parameter sentences carry 3-8 numbers.
- Templates:
  - The datasets are obtained from {N} custom games: {G1} for {sets}, and {G2} for {set}.
  - In {game}, depicted in Figure {n}, the objective is to {goal}.
  - Each combination of {A} and {B} is repeated {n} times, completely randomized.
  - Table {n} provides a summary of {X}, with the columns as follows: "{Col}" refers to {def}.
  - All user studies were conducted in {setting} where users played {thing} in isolation.
- Quotes: "The game is scored via a timer that counts up from zero at the beginning of each round." [P13]; "To avoid user frustration, if the user fails to select the target within 30 seconds" [P13]; "Each combination of speed and delay is repeated five times, completely randomized." [P14].
### Results or analysis (Section 3 Example Analyses)
- Moves in order: section map; setup rationale; figure guide with axes, points and CI; "Overall," finding; qualifying sentence ("However, ..."); test result; comparison with prior work; anomaly and likely reason; implication; modeling with standardization, regression rationale, fit.
- Sentence shapes: "Overall, there is an"; "Comparing the thumbstick data"; "From the figure, the mean"; "A one-way between subjects"; "The one anomalous result"; "We illustrate this by". Present tense; mostly "the data/figure/models" as subject, "we" only for procedures ("We grouped", "we use"); passive in "is shown"; sentences 15-35 words; few numbers per sentence (1-3).
- Templates:
  - Figure {n} shows {plot} of {Y} on the y-axis for {groups} on the x-axis.
  - Overall, there is {an increase/decrease} in {measure} as {factor} increases.
  - Comparing {A} to {B} shows {A} takes about {ratio} as long as {B}.
  - A {test} shows there was a significant effect of {X} on {Y} at the {alpha} significance level, {stat}.
  - The likely reason for this difference is that {explanation}.
- Quotes: "Overall, there is an increase in mean selection time as delay increases." [P26]; "The one anomalous result is the “Motion 13 mm/s” line" [P33]; "The models have an adjusted R2 of 0.96 for both." [P42].
### Discussion
- absent: interpretation sits in the "Overall," paragraphs of Section 3 and in the Summary.
### Limitations
- Moves in order: pool differences (university, country, year, hardware); QoE limited to one question with two reasons.
- Sentence shapes: "When comparing or combining"; "In addition, the Norway"; "The QoE assessment was". Past and present mixed; the datasets as subject; parenthetical asides including "(obviously)"; year/site list in parentheses.
- Templates:
  - When comparing or combining the {N} datasets, the samples are {X} but a limitation is that {Y}.
  - The {measure} assessment was limited to {Z} for each study.
  - Partly, this was because {A}, but also {B}.
- Quotes: "but a limitation is that they are from different pools" [P22]; "the Norway study was not (obviously)" [P22].
### Conclusion and future work (Summary)
- Moves in order: context recap; need for datasets; what the paper presented with scale; repository address; future work (other actions, comparative and combined modeling).
- Sentence shapes: "Interactive applications, and games in"; "Delay has been demonstrated"; "This paper presents four"; "Nearly 200 users played"; "Accompanying this paper, we make"; "The potential for future work". Present perfect and present; "this paper" acts; "we" once; closes on a general statement, no "Future work could".
- Templates:
  - {Domain}, and {subdomain} in particular, are growing in popularity, fueled by {cause}.
  - This paper presents {N} datasets from prior user studies that measure {X}.
  - Accompanying this paper, we make the datasets available for use through {repo}.
  - The potential for future work in this area is great.
- Quotes: "Nearly 200 users played about one hundred hours of games" [P45]; "Few studies look at isolated game actions, implying that there are several other interactions modes" [P46].
## B. Results reporting
- Bringing in a figure: (1) name the figure and what kind of plot, (2) axes and what each point and line is, (3) CI, (4) separate paragraph "Overall," with the reading. Examples: "Figure 3(a) and Figure 3(b) depict graphs of selection time versus delay, with data grouped by target speed." [P25]; "Figure 4 shows boxplots (as in Figure 2(a)) of normalized elapsed time on the y-axis" [P28].
- Statistics formats: "F(4, 176) = 17.86, p < .001." [P29]; "shown with a 95% confidence interval" [P25]; "adjusted R2 of 0.96" [P42]; "R2 of 0.99 and RMSE of 0.03" [Fig 6 text]; "mean and standard deviation (SD)" [P21]; "(Delay 206 ms, Speed 683 px/s)" [P37]; "about twice as long" [P26]; "28 mm target" [P14].
- Tense, person, hedging: present tense, data as subject; "we" only for actions; hedges "appears", "approximately linearly", "likely reason", "may indicate"; before a number a setup sentence, after it a qualifying "However," or reason.
- Number load: values mostly in Tables 1-3 and figures; prose carries 1-3 numbers per results sentence, up to 8 in parameter sentences. Most number-dense: "The 28 mm target (the puck) moves at three different speeds (42, 84, 126 mm/s for the Mouse-A and Thumbstick datasets and 154, 308 and 434 mm/s for the Mouse-B dataset)." [P14]
## C. Characteristic words
1. "Overall," - "Overall, there is an increase in mean selection time" [P26]
2. "On the one hand / On the other hand" [P4]
3. "Moreover," - "Moreover, the effect of delay varies" [P4]
4. "In addition," [P22]
5. "However," - "However, the spread indicated by the boxes" [P29]
6. "This allows for" - "This allows for a comparison" [P25]
7. "depicted" - "depicted by the dots" [P19]
8. "obtained from" - "obtained from users playing" [P11]
9. "controlled amounts of delay" [P11]
10. "fundamental game action" [P1]
11. "Since" at sentence start - "Since each dataset included the question" [P28]
12. "approximately" / "about" - "about twice as long" [P26]
13. "likely reason" [P33]
14. "e.g.," in parentheses - "(e.g., modeling)" [P6]
15. "such as" - "such as prior gaming experience" [P5]
16. "users" / "players" / "participants" for people [P18, P13, P20]
17. "Each ... depicts" - "Each box depicts quartiles and median" [P19]
18. "can be used to" - "can be used to answer queries" [P27]
19. "warranted" - "additional study ... is warranted" [P5]
20. "clearly" - "clearly a multi-faceted challenge" [P5]
## D. Against the reference profiles
- Related work tense | matches advisor | present for general claims, past for "Long and Gutwin ... measured ... found" [P31]; mostly folded into intro
- Own earlier work | matches advisor | "prior user studies [5, 7, 9]" [P9], "the researchers measured" [P11]
- Person noun | matches advisor | "users" dominates ("over 175 users", "Nearly 200 users")
- Descriptives | matches advisor | "the mean and standard deviation (SD)" spelled out, no M= SD= notation
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | "Mean selection time versus delay" noun fragment, no final period
- Definition before use | matches advisor | "Baseline delay is the delay between input and output when no delay is added" [P11] as separate sentence
- Conclusion future work | matches neither | "The potential for future work in this area is great." [P46]
- Roadmap | matches advisor | one sentence, comma-joined not semicolon [P8]
- Method sentence about the design | matches advisor | "This paper contributes four datasets" [P7]
- Headline N | matches advisor | "over 175 users", "Nearly 200 users"
- "since" per 1k | matches advisor | "Since each dataset included the question" [P28], "Since the distribution" [P38]
- Subordinator-initial sentences | matches advisor | "While", "When", "Since", "Although" openers, about 6 of 46 paragraphs' sentences
- Transition-initial sentences | matches advisor | "Overall," "Moreover," "In addition," "However," about 6 sentences
- Spaced units | matches student | "28 mm", "240 milliseconds", "206 ms" spaced; small sample
- "we" per 1k | matches advisor | few "we", about 6 in ~3000 words
- Oxford comma | matches advisor | "Sony, NVidia, Google and Microsoft" [P2], no serial comma in most lists
## E. If a writer with the student's habits imitated this paper
1. They would write "players" throughout; this paper says "users" and "participants".
2. They would use "we designed and executed"; this paper makes the paper the actor ("This paper contributes").
3. They would use M = , SD = notation; this paper writes "mean and standard deviation (SD)".
4. They would report effect sizes (dz, Bonferroni); this paper reports only F and p.
5. They would write "Future work could ..."; this paper ends "The potential for future work in this area is great."
6. They would use Oxford commas; this paper omits them ("Sony, NVidia, Google and Microsoft").
7. They would put definitions inside the figure paragraph; this paper gives separate definition sentences and column-by-column table explanations.
8. They would add a numbered contribution/RQ list; this paper uses a single contribution sentence and a roadmap sentence.
## F. Register and word choice
- Academic vocabulary:
  1. "pervasive" - "applications are pervasive"
  2. "fueled" - "has fueled the growth of cloud-based games"
  3. "endeavours" - "future endeavours need to generalize"
  4. "exacerbated" - "effects of delay are exacerbated by fast target speeds"
  5. "super-linear" - "found a super-linear relationship"
  6. "irrespective of" - "holds irrespective of target speed"
  7. "parsimonious" - "most parsimonious models of mean elapsed time"
  8. "anomalous" - "The one anomalous result"
  9. "resultant" - "user input and resultant output"
  10. "deemed" - "are deemed outliers"
  11. "ascertaining" - "prior work ascertaining the most parsimonious"
  12. "warranted" - "delay jitter ... is warranted"
  13. "adhered to" - "adhered to national ethical regulations"
  14. "multi-faceted" - "a multi-faceted challenge"
  15. "groundwork" - "lay the groundwork for a broad exploration"
- Nominal style: "the global penetration of the Internet" [P2]; "reproducibility of published papers" [P6]; "comparative and repeatable experimentation" [P6]; "the availability of open datasets" [P6]; "the effects of delay jitter on game action" [P5]; "correlation analysis" [P7]; "ascertaining the most parsimonious models" [P39]; "reproduction of prior experiments" [P44].
- Plain spots: "the Norway study was not (obviously)" [P22]; "The one anomalous result" is followed by plain "despite having slow targets" [P33]; "Most users were relatively young" [P19].
- Verbs: (a) authors/study: describes, contributes, presents, illustrates, provides, gathered, obtained, conducted, measured, recorded; (b) data: show, increase, decrease, depict, indicate, appear, hold, take. Typical quotes: "This paper describes publicly available datasets" [P1]; "This section describes four sets of data" [P9]; "shows there was a significant effect of self-rated skill" [P29]; "This increase appears exponential over the range of delays tested." [P26]
- One-sentence fingerprint:
  1. "The effect of delay in games is clearly a multi-faceted challenge" [P5]
  2. "Each combination of speed and delay is repeated five times, completely randomized." [P14]
  3. "the Norway study was not (obviously)" [P22]
  4. "The potential for future work in this area is great." [P46]
  5. "Table 1 provides a summary of the main variables for the game in each dataset, with the columns as follows" [P17]
