# Voice: Comparing the Effects of Network Latency versus Local Latency on Competitive First Person Shooter Game Players (C-Conf-2021_csgo-net-local-21)
claypool_lab | 2021 | Proceedings of the ACM Esports and High Performance HCI Workshop (EHPHCI)
## A. Section by section
### Abstract
- Moves in order:
  - Desire: names the group and what it wants ("want lower latency").
  - Sources: two main sources of the problem.
  - Gap: "researchers have studied both" but no direct comparison.
  - Method: "This paper assesses" with data from two user studies.
  - Result: single ratio headline ("about a 2x higher impact").
- Sentence shapes: "Competitive gamers, and especially..." / "There are two main..." / "While researchers have studied..." / "This paper assesses the..." / "Analysis of the results..."; present tense, active with "this paper" or no actor; 5 sentences, 20-30 words each; one number only, no parentheses except none.
- Templates:
  - {Group} want {goal} to improve their chances of {outcome}.
  - There are two main sources of {X}: {A} and {B}.
  - While researchers have studied {both}, a direct comparison has not been done.
  - Analysis of the results shows that {A} has about {n}x higher impact on {Y} than {B}.
- Quotes: "This paper assesses the effects of local latency and network latency on experienced Counter-strike: Global Offensive players" [P1]; "a direct comparison has not been done, especially for competitive gamers and low-end latencies" [P1].
### Introduction
- Moves in order:
  - Context with statistics and citations.
  - Problem: define the two latency types and how they differ; "conventional wisdom".
  - Prior work and gap, with "However" and "to the best of our knowledge".
  - This paper: approach, N, game.
  - Headline results with numbers.
  - One-sentence roadmap.
- Sentence shapes: "Computer games are one..." / "There are two main..." / "While both sources of..." / "However, such studies often..." / "This paper compares the..." / "In short, local latency has..."; present tense, passive rare; actor is "this paper" or generic "players"; long sentences with dashes and "such as" lists; numbers in parentheses and citations in brackets.
- Templates:
  - {Domain} are one of the world's most popular {things}, with {stat} [n].
  - While both sources affect the player, they manifest differently - {A} {does x}, while {B} {does y}.
  - To the best of our knowledge, there has been no direct comparison between {A} and {B} for {group}.
  - A total of {n-word} ({n}) participants across both studies provide {measures} that are used to {purpose}.
  - The rest of this paper is organized as follows: Section {n} describes {x}; ...
- Quotes: "While both sources of latency affect the player, they manifest differently" [P3]; "to the best of our knowledge, there has been no direct comparison" [P4]; "In short, local latency has about twice the impact as network latency" [P6].
### Related Work
- Moves in order:
  - Local latency studies, one sentence per author.
  - Network latency studies in FPS, then other genres.
  - Differentiation sentence ("in contrast to our work").
- Sentence shapes: "For local latency, Ivkovic..." / "Long and Gutwin [15] find..." / "Claypool et al. [4] show..." / "Quax et al. [18] find..." / "While useful for understanding..."; present tense throughout; actor is the cited author ("et al. [n]"); 15-30 words; no parentheses except abbreviations and numbers.
- Templates:
  - {Author} et al. [n] find {effect} on {task}, with {contrast}.
  - For {topic}, {Author} et al. [n] estimate {threshold} for {game}.
  - {Author} et al. [n] show players of {game} are insensitive to {X} of up to {y}.
  - While useful for understanding {X}, in contrast to our work, these works do not {Y}.
- Quotes: "Dick et al. [6] show players find 150 ms acceptable for Counter-strike and Unreal Tournament 2003." [P9]; "Spjut et al. [21] show reduced local latencies have a clear benefit" [P8].
### User Studies (method/system)
- Moves in order:
  - Data source and similarity caveat, game setup, conditions per study, tools.
  - Base latency measurement and adjustment.
  - Screening criterion.
  - Round length, survey, Table 1 pointer.
- Sentence shapes: "We use data obtained..." / "The local latency study added..." / "For the PC's used..." / "For both studies, users..." / "After each round, users..."; past tense for what the studies did, present for "we use"; actor "the study" or "users"; long loaded sentences listing levels in parentheses; numbers with M and SD.
- Templates:
  - We use data obtained from {n} user studies, one focusing on {A} [n] and the other on {B} [n].
  - The {A} study added a different latency each round ({levels}), delaying {x} with {tool}.
  - The {A} study base was measured at M = {x} ms, SD = {y} ms.
  - For both studies, users were screened to ensure {criterion}.
- Quotes: "The studies themselves were not designed to be directly comparable, but the settings and methods are similar enough" [P11]; "There was no upper limit on player score" [P15].
### Results (participants)
- Moves in order:
  - Counts and Table 2 pointer, scale definitions.
  - Performance measures defined, Table 3 pointer.
  - Scoping decision: compare relative impact not raw performance.
- Sentence shapes: "Forty-three (43) users passed..." / "Table 2 summarizes the..." / "We measure user performance in..." / "The CS:GO log files..." / "Given the self-reported and..."; present tense mostly, passive for data processing; "users" is the person noun; short definitions in parentheses.
- Templates:
  - {Number-word} ({n}) users passed screening to participate in the {X} study.
  - We measure user performance in terms of {A} ({formula}) and {B} ({formula}).
  - Given the {difference}, for the rest of this paper, we do not directly compare {X} but instead compare {Y}.
- Quotes: "This difference in skill is born out via aggregate performance in the studies." [P17]; "FPS self-rating skill is on a five-point scale, 1 (low) to 5 (high)." [P16].
### Analysis (results)
- Moves in order:
  - Section roadmap with subsection cross-references.
  - Per measure: figure intro, axes, points, lines, colors, regression stats, visual reading, "As a take-away".
  - Effect size definition, thresholds, tables, per-study reading, sub-sampling check, take-away.
  - QoE definition, per-question regression, overall measure, figure reading, take-away.
- Sentence shapes: "Figure 2 depicts weapon..." / "The x axis is..." / "The points are the..." / "The regressions fit the..." / "As a take-away, a..." / "For local latency, all..."; present tense, active with figure or data as actor, "we" for computation; short descriptive sentences of 8-20 words, a few long stat sentences; parentheses for abbreviations.
- Templates:
  - Figure {n} depicts {y} versus {x}.
  - The {color} points and lines denote the {A} study, and the {color} the {B} study.
  - The regressions fit the mean values well, with an R2 of {x} and p = {y} for {study}.
  - As a take-away, a decrease in {A} by {x} improves {Y} by about {z}.
  - For {A}, {condition} is significant and {effect statement}.
- Quotes: "The dashed lines show a linear regression for the mean values." [P22]; "Visually, the local latency slope is steeper than the network latency slope." [P22]; "For each individual question, QoE degrades with network latency and local latency" [P26].
### Discussion
- absent as separate section; interpretation is folded into "As a take-away" sentences.
### Limitations
- absent as separate section; only the skill caveat [P19] and "only partly due to the smaller sample size" [P24].
### Conclusion and future work
- Moves in order:
  - Evidence-based claim with N and hours.
  - Numbered findings (1), (2) with per-100 ms gains.
  - Future work as one long "may compare" sentence with e.g. lists; second sentence on genres.
- Sentence shapes: "Based on results from..." / "In general, for a..." / "A decrease in 100..." / "Future work may compare..." / "Possible studies also include..."; present tense, hedged modal "may"; actor is the result; colon-led list.
- Templates:
  - Based on results from {n} users playing {h} hours of {game}, {A} has more impact than {B}.
  - A decrease in {x} of {A} improves {measures} by {values}.
  - Future work may compare {A} and {B} on additional {aspects}, such as {a}, {b}, to confirm that our results generalize.
- Quotes: "Possible studies also include alternate esports game genres" [P31]; "A decrease in 100 ms of local latency improves accuracy by" [P30].
## B. Results reporting
- Figure introduction, step by step: (1) "Figure N depicts {y} versus {x}." (2) define x axis, y axis, with a worked example (3) define points and CI (4) define line style and color coding (5) regression stats (6) visual comparison (7) "As a take-away". Examples: "Figure 3 depicts player score versus latency." [P23]; "The axes and points are as in Figure 2, but the data is the score" [P23].
- Statistics formats, each once:
  - "with an R2 of 0.98 and p = .001 for the local latency study" [P22]
  - "with an R2 of 0.99 and p < .001" [P23]
  - "R2 values from 0.901 to 0.999" [P26]
  - "paired t-tests (α = 0.05)" [P24]
  - "M = 25.2 ms, SD = 2.8 ms" [P12]
  - "(N = 25 versus N = 43)" [P24]
  - "bounded by 95% confidence intervals" [P22]
  - "about 2 percent", "6 percent", "1.6 points on a 5-point scale" [P22, P28]
- Tense, person, hedging: present tense for all results; "we" only for computing ("we compute the mean combined rating"); hedges are "about" and "Visually"; nothing said before a number except the figure and condition, after it a "take-away" in plain words.
- Number load: values sit in prose (regressions, take-aways), tables (means, SD, significance, d), and figures. A typical results sentence has 2-4 numbers. Most number-dense prose sentence: "For local latency, all the conditions are significant and reducing latency has a large effect on both accuracy and score, except for a medium effect at 100 ms." [P24] (the denser alternative is the P6 headline).
## C. Characteristic words
1. "depicts" - "Figure 2 depicts weapon accuracy versus latency."
2. "As a take-away" - "As a take-away, a decrease in network latency by 100 ms improves"
3. "Visually," - "Visually, the local latency slope is steeper"
4. "Again," - "Again, visually, the slope for the local latency study"
5. "fit the mean values well" - "The regressions fit the mean values well"
6. "about" - "improves player accuracy by an average of about 2 percent"
7. "For reference," - "For reference, often less than a single point"
8. "In short," - "In short, local latency has about twice the impact"
9. "users" - "Forty-three (43) users passed screening"
10. "players" - "competitive FPS game players"
11. "versus" - "weapon accuracy versus latency"
12. "i.e.," - "i.e., local latency plus network latency"
13. "For example," - "For example, an accuracy of 15 percent at 125 ms"
14. "to the best of our knowledge" - "to the best of our knowledge, there has been no direct comparison"
15. "especially" - "especially for competitive gamers and low-end latencies"
16. "Hereafter" - "Hereafter in this paper, 25 ms is added"
17. "such as" - "such as the mouse, OS and monitor"
18. "in contrast to our work" - "in contrast to our work, these works do not compare"
19. "Generally," - "Generally, small effect sizes are anything under 0.2"
20. "Possible" / "may" - "Future work may compare local latency and network latency"
## D. Against the reference profiles
- Mean sentence length | matches advisor | many sentences 20-35 words, e.g. P3 and P11 long (rough impression)
- Paragraph | matches advisor | most paragraphs 70-200 words in Sections 1 and 5 (rough)
- One-sentence paragraphs | matches advisor | P20, P21, P26 are single sentences (3 of about 25 real paragraphs)
- "we" per 1k | matches advisor | only about 6 "we" in about 2,000 words (rough), low
- Past-tense verb share | matches advisor | past only for study description ("added", "were screened"); results in present
- Related work tense | matches advisor | "find", "show", "estimate", "demonstrate" [P8, P9]
- Own earlier work | matches advisor | "one focusing on local latency [13]" cited in third person [P11]
- Transition-initial sentences | matches advisor | "However, such studies often evaluate" [P4]; "Again, visually," [P23]
- Oxford comma share | matches student | "the mouse, OS and monitor" [P3] no Oxford comma; matches advisor (68%)
- Spaced units | matches neither | "25 ms", "100 ms" spaced but "milliseconds" also used in headline [P6]
- Headline N | matches advisor | "sixty-eight (68) participants" [P5], "Forty-three (43) users" [P16]
- Person noun | matches advisor | "users" in results, "players" in intro/conclusion; mixed, leaning advisor
- Descriptives | matches advisor | "M = 25.2 ms, SD = 2.8 ms" [P12]
- Effect sizes | matches neither | Cohen's d reported without Bonferroni, with thresholds [P24]
- Caption style | matches advisor | "Accuracy improvement", "QoE", "Linear regression", no final period
- Definition before use | matches student | definitions inside the figure paragraph: "The x axis is the total latency" [P22]
- Conclusion future work | matches student | "Future work may compare ..." [P31]
- Roadmap | matches advisor | one sentence, semicolon-joined [P7]
- Method sentence about the design | matches advisor | "This paper compares the effects ... using data from two user studies" [P5]
- Hedges per 1k | matches advisor | "about" and "may" recur (rough count)
## E. If a writer with the student's habits imitated this paper
1. They would use more past tense in results ("improved", "was steeper"); this paper keeps the present: "The regressions fit the mean values well".
2. They would add Bonferroni-corrected tests with dz; this paper reports paired t-tests and Cohen's d with category words.
3. They would write "(M = 21.6, SD = 5.5)" style descriptives in every sentence; this paper puts them in tables ("standard deviations in parenthesis").
4. They would use "players" or "participants" consistently; this paper alternates "users" and "players" ("Forty-three (43) users").
5. They would use full "milliseconds" or "ms" with attached forms; this paper writes spaced "100 ms" and "125 milliseconds" in headline prose.
6. They would define terms in a separate paragraph; this paper embeds them: "i.e., local latency plus network latency".
7. They would write a limitations paragraph; this paper has none and keeps caveats in a single sentence [P19].
8. They would use "we designed and executed"; this paper reuses data: "We use data obtained from two user studies".
## F. Register and word choice
- Academic vocabulary:
  1. "manifest differently" - "they manifest differently"
  2. "resilient to" - "slower targets resilient to latencies as high as 150 ms"
  3. "adept at" - "competitive gamers more adept at compensating"
  4. "prevalence" - "the prevalence of FPS games"
  5. "owing to" - "owing to the sensitivity of FPS games"
  6. "conventional wisdom" - "the conventional wisdom being 'faster is better'"
  7. "aggregate" - "aggregate performance in the studies"
  8. "mined" - "log files are mined"
  9. "rearranged" - "data are rearranged so that a 1 is low"
  10. "bounded by" - "bounded by 95% confidence intervals"
  11. "denote" - "the blue points and lines denote"
  12. "pooled" - "in relation to the pooled standard deviation"
  13. "sub-sampling" - "Randomly sub-sampling 25 participants"
  14. "degrades" - "QoE degrades with network latency"
  15. "impaired" - "impaired network conditions" (paraphrase of P9 "impaired network conditions")
- Nominal style: "the sensitivity of FPS games to network latency" [P4]; "target acquisition time" [P8]; "the prevalence of FPS games" [P4]; "an improvement of 6 percent for accuracy" [P6]; "the magnitude of difference" [P24]; "the responsiveness and consistency of the game" [P3]; "the lack of significance" [P24]; "player experience determines network latency sensitivity" [P9].
- Plain spots: "As a take-away, a decrease in local latency by 100 ms improves" [P28]; "For reference, often less than a single point in a game separates the scores" [P23]; "In short, local latency has about twice the impact" [P6].
- Verbs: (a) authors/study: compare, use, measure, assess, compute, depict(s), add(ed), delay(ing), screen(ed), summarize(s). (b) data: find, show, improve(s), degrade(s), fit, affect, impact, denote.
  - "We measure user performance in terms of accuracy" [P17]
  - "We compare performance with latency to this condition by paired t-tests" [P24]
  - "The regressions fit the mean values well for both studies" [P22]
  - "QoE degrades with network latency and local latency" [P26]
- Fingerprint sentences:
  1. "As a take-away, a decrease in local latency by 100 ms improves QoE by about 1.6 points on a 5-point scale" [P28]
  2. "Visually, the local latency slope is steeper than the network latency slope." [P22]
  3. "In short, local latency has about twice the impact as network latency for competitive FPS game players." [P6]
  4. "The points are the means for all users for that latency condition, bounded by 95% confidence intervals." [P22]
  5. "While both sources of latency affect the player, they manifest differently" [P3]
