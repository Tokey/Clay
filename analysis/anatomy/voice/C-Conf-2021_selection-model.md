# Voice: Game Input with Delay - A Model of the Time Distribution for Selecting a Moving Target with a Mouse (C-Conf-2021_selection-model)
claypool_lab | 2021 | Proceedings of the 27th International Conference on MultiMedia Modeling (MMM)
## A. Section by section
### Abstract
- Moves in order:
  - Problem: performance degrades with delay from system and network.
  - Opportunity: models and simulations as alternatives to time-intensive studies.
  - Contribution: presents an analytic model derived from prior user studies.
  - Method and demo: develop, validate, then demonstrate via simulation.
- Sentence shapes: "Computer game player performance can ...", "Analytic models and simulations have ...", "This paper presents ...", "We develop and validate ..."; present tense, active, 4 sentences, no numbers, no parentheses except none.
- Templates:
  - {Subject} performance can degrade with {factor}.
  - {Methods} have the potential to enable {X} as an alternative to {costly Y}.
  - This paper presents {a model} for {Z}, derived from {prior studies}.
  - We develop and validate our model, then demonstrate {use}.
- Quotes: "This paper presents an analytic model for the distributions of elapsed times" [P1]; "have the potential to enable exploration of player performance with delay" [P1].
### Introduction
- Moves in order:
  - Context: why timely response matters, with delay ranges.
  - Problem: user studies are time-intensive and limited.
  - Alternative: models and simulations, with condition ("can only be effective if ...").
  - Contribution statement with dash.
  - Data used (two previous studies, over 80 people).
  - Method and what models enable.
  - Roadmap, one semicolon-joined sentence.
- Sentence shapes: "Computer games require timely ...", "Unfortunately, computer input hardware ...", "While these studies can ...", "Moreover, user studies often ...", "As an alternative approach, analytic ...", "We use data gathered ..."; present tense, "we" for the authors, long sentences with embedded lists, parentheses for examples "(e.g., ...)".
- Templates:
  - Unfortunately, {X} always have some delay from when {A} until {B}.
  - While these studies can be effective for {X}, they are {time-intensive}.
  - However, such an approach can only be effective if {condition}.
  - This paper makes just such a contribution - {summary}.
  - The rest of this paper is organized as follows: Section {n} {verb}s {X}; ...
- Quotes: "they are time-intensive, requiring months of time to design, setup, conduct and analyze" [P3]; "This paper makes just such a contribution" [P4].
### Related Work
- Moves in order:
  - Section opener "This section describes work related to ...".
  - Seminal model and its limit (Fitts' law).
  - Extensions by author groups, each with a finding.
  - Gap: no distributions.
  - Overlapping area: atomic game actions, one-sentence topic paragraph.
  - Study-by-study summaries with "They found".
  - Gap summary "In general, while ...".
- Sentence shapes: "Fitts' law is a ...", "Jagacinski et al. [12], Hajri ...", "Raaen and Eg [22] conducted ...", "They found users ...", "Long and Gutwin [15] studied ..."; past tense for single studies' actions, present for established claims ("describes"), cited author as subject, bracket numbers, moderate length.
- Templates:
  - {Author} et al. [n] {studied/measured} {X}. They found {Y}.
  - {Law} has been shown to be applicable to {X}.
  - The models proposed provide for {X}, but do not model {Y}.
  - In general, while these approaches have helped {X}, they generally have not {Y}.
- Quotes: "They found tracking errors increase quickly for delays over 110 ms" [P13]; "The models proposed provide for expected elapsed times" [P11].
### Methodology / Datasets (Sections 3, 3.1, 3.2)
- Moves in order:
  - Datasets named (Set-A, Set-B) and relevance of the action.
  - Game described with figure.
  - Conditions per dataset in one list sentence.
  - Measures recorded.
  - Setting and forms, demographic question.
- Sentence shapes: "We use two sets ...", "Both datasets are obtained ...", "In Puck Hunt, depicted ...", "In dataset Set-A, users ...", "All user studies were ...", "For each study, participants ..."; mixed active and passive, present for the game, past for the earlier studies; numbers in parentheses lists.
- Templates:
  - Both datasets are obtained from users playing {game} that allows for {X}.
  - In dataset {Set}, users select targets with {n} different speeds ({list}) under {n} delays ({range}).
  - The game records objective measures of performance, including {X}.
  - For each study, participants first completed {forms} before starting the game.
- Quotes: "The game settings and parameters were chosen based on pilot tests" [P16]; "The self-rating question was mandatory." [P20].
### Modeling (Sections 4.1-4.4)
- Moves in order:
  - Section overview.
  - Pre-processing: timeouts, standardization, log-normality.
  - Regression method and model-selection criterion.
  - Equation and fit statistics.
  - Skill: intent, grouping, normalization with example, test, result.
  - Validation: split, fits, figure descriptions.
- Sentence shapes: "We use multivariate, multiple regression ...", "Since the elapsed time data ...", "Before modeling, we standardized ...", "Thus, we look to replace ...", "Our model has excellent fit ..."; present tense mostly with some past for completed steps; "we" subject; explanatory "since" clauses; parentheses for definitions.
- Templates:
  - Since {reason}, we {action}.
  - We compare {options} by using {metric} as a measurement of {X}.
  - The test results indicate that {X} was larger for {A} than for {B}, with {stat}.
  - To validate our model, we randomly select {20%} of {data} and train on {80%}.
- Quotes: "which makes sense since human actions are impacted by many individual factors" [P24]; "See our technical report for details [14]." [P22].
### Results / Evaluation (Section 5)
- Moves in order:
  - Demo framing.
  - Comparison setup.
  - Figure introduced, axes read, lines read, "From the figure" interpretation.
  - Simulation setup and iteration count.
- Sentence shapes: "We begin by comparing ...", "We simulate a shooter ...", "The x-axis is ...", "The dashed blue line shows ...", "From the figure, ..."; present tense, "we" then figure as subject; short declarative.
- Templates:
  - We simulate {scenario} where {description}.
  - The x-axis is {X}, and the y-axis is {Y}.
  - The {dashed blue} line is {A}, while the {solid orange} line is {B}.
  - From the figure, {observation}, indicating {meaning}.
- Quotes: "indicating that delay has more impact on selection actions than on reaction actions" [P41]; "even a modest delay difference of 100 ms makes it about 50% harder" [P42].
### Discussion
- absent (no separate discussion; interpretation sits inside the Evaluation paragraphs).
### Limitations
- Moves in order:
  - Range of validity.
  - 2D versus 3D.
  - Coarse skill measure.
  - Demographic skew.
- Sentence shapes: "The model is limited ...", "While target selection is ...", "The self-rated skill is ...", "The studies including 66 males ..."; present tense, modal "may"; short paragraphs.
- Templates:
  - The model is limited by {X}. As such, it is only accurate over {range}.
  - {Measure} is a coarse measure of {X}, and {better measure} may provide more accuracy.
  - While {X} is common in {A}, the studies were for {B} only so the model may not be accurate in {C}.
- Quotes: "the model is only accurate over the range of target speeds and delays tested" [P43]; "a coarse measure of player experience" [P45].
### Conclusion and future work
- Moves in order:
  - Context restatement.
  - Argument recap (studies vs models).
  - "This work leverages ..." summary.
  - Data count sentence.
  - Method and fit summary.
  - Demo findings as numbered list.
  - Future work: accuracy; other atomic actions.
- Sentence shapes: "With the growth in ...", "While user studies are ...", "This work leverages ...", "Eighty-three users playing ...", "Future work could ..."; present tense, "we" for method, "Future work" as subject.
- Templates:
  - While {studies} are effective for {X}, they are {time intensive}.
  - This work leverages data gathered from {X} to build {model}.
  - Future work could {verb} {X}, possibly {Y}.
  - Such studies could provide data for {Z}, allowing for {W}.
- Quotes: "There are several areas of potential future work." [P54]; "Future work could model accuracy in a manner similar" [P54].
## B. Results reporting
- How a figure or table is brought in and read, step by step: (1) "Figure N depicts X" with axes named; (2) line or color encoding named; (3) "From the figure," plus the finding; (4) "indicating" plus interpretation. Examples: "Figure 3 depicts the resulting model fit to the training data, showing the elapsed time on the x-axis" [P37]; "From the figure, both actions have degraded by about 25% at a modest delay of 100 ms." [P41]
- Every distinct format used for statistics and numbers:
  - Mean and SD in prose: "The mean value for delay is 206 ms and the standard deviation is 122 ms." [P23]
  - Fit: "R2 of 0.99 and root mean square error (RMSE) of 0.03" [P31]
  - Test: "with U = 321, and p < .001" [P35]
  - Median in parentheses: "(median = 1.22)" [P35]
  - Approximate mean: "The mean self-rating is about 3.9" [P33]
  - Percent comparison: "about 50% harder" [P42]
  - Counts of users: "24 users with self-rating 1-3" [P33]
  - Spelled-out N: "Eighty-three users playing 334 rounds" [P50]
- Tense, person and hedging: present tense for fits and figure reading; "we" for choices; "indicates" and "appears" as mild hedges; claims after a number are scoped to "for the evaluated game". Before a number: the metric name and method; after: an evaluative word ("excellent", "well") or an implication.
- Number load: values live mostly in prose and equations, with tables for dataset summaries and model coefficients. A typical results sentence carries 1-2 numbers. Most number-dense prose sentence: "Using Equation 1 on our standardized user study data yields an adjusted R2 for mean and standard deviation of 0.96 for both." [P30]
## C. Characteristic words
1. "Moreover," - second limitation: "Moreover, user studies often can only gather data" [P3]
2. "However," - turn to gap: "However, such an approach can only be effective" [P4]
3. "Thus," - consequence: "Thus, we look to replace values" [P22]
4. "Since" - justification: "Since the elapsed time data is skewed right" [P35]
5. "As such," - limits: "As such, the model is only accurate" [P43]
6. "From the figure," - figure reading [P41]
7. "indicating" - interpretation: "indicating delay impacts games with higher skill players less" [P42]
8. "depicts" - figure verb: "Figure 4 depicts the trained model fit" [P37]
9. "They found" - prior work: "They found users are capable of perceiving" [P13]
10. "has the potential to" / "have the potential to" - hedge [P1, P4]
11. "can" - permissive: "can be used both to predict performance directly" [P6]
12. "typically" - "typically conducts user studies" [P3]
13. "generally" - "they generally have not applied a model" [P14]
14. "atomic" / "atoms" - key concept [P4, P12]
15. "just such a" - "just such a contribution" [P4]
16. "excellent fit" - evaluative [P31]
17. "modest" - "a modest delay of 100 ms" [P41]
18. "the rest of this paper is organized as follows" [P7]
19. "(e.g., ...)" parentheticals for examples [P3]
20. "Effectively," - rephrase: "Effectively, this tests whether two independent" [P35]
## D. Against the reference profiles
- Person noun | matches neither (mixed) | "players" [P1] and "users" [P5, P33] alternate
- Headline N | matches neither | "Eighty-three users playing 334 rounds" [P50], no parenthetical digits
- Descriptives | matches neither | "(median = 1.22)" and prose mean/SD; no M=, SD= pattern
- Effect sizes | matches advisor | none reported; no dz or Bonferroni
- Related work tense | matches neither | past for single studies ("conducted", "found"), present for general claims ("describes", "studies")
- Roadmap | matches both | one semicolon-joined sentence [P7]
- Method sentence about the design | matches advisor | "We use data gathered from two previous users studies" [P5]
- Conclusion future work | matches student | "Future work could model accuracy" [P54]
- Caption style | matches advisor (mostly) | "Fig. 3. Training", "Table 2. Self-rated skill", no final period on fragments
- Oxford comma share | matches neither | "(150, 300 and 450 pixels/s)" no Oxford comma [P17]
- Spaced units | matches both | "206 ms", "28 mm"
- "ms" vs "milliseconds" | matches advisor | "ms" in numerics, "milliseconds" in prose [P2]
- Definition before use | matches advisor | "Effectively, this tests whether ..." [P35]; separate definition sentences precede results
- "since" per 1k | matches advisor | at least 6 "since" in about 2.9k words ([P22, P24, P34, P35, P36, P44])
- Own earlier work | matches advisor | "previously derived models [6]" third person [P22]
- Paragraph length / one-sentence paragraphs | matches advisor | roughly 8 of 50 paragraphs one sentence (e.g., [P8], [P12], [P18]), rough count
- Transition-initial sentences | matches advisor | "Moreover," "However," "Thus," "In general," several
- Past-tense verb share | matches advisor | low past use; mostly present
## E. If a writer with the student's habits imitated this paper
1. They would write "Thirty-one participants" style digit-plus-word headline N; this paper gives counts in plain digits in Methods and spells out only in the conclusion.
2. They would report M and SD in parentheses (M = 21.6, SD = 5.5); this paper writes "The mean value ... is 206 ms and the standard deviation is 122 ms."
3. They would add effect sizes and Bonferroni; this paper reports only U and p.
4. They would use the Oxford comma; this paper writes "(150, 300 and 450 pixels/s)".
5. They would use past tense in related work for all studies; this paper uses present for general statements ("Fitts' law ... describes").
6. They would state a designed-and-executed user study; this paper states "We use data gathered from two previous users studies".
7. They would use short, fragment-with-period captions; this paper uses no final period on short captions.
8. They would write "players" throughout; this paper alternates "players" and "users" and uses "since" justifications freely.
## F. Register and word choice
- Academic vocabulary:
  - "ascertaining" - "effective for ascertaining player performance" [P3]
  - "parsimonious" - "the most parsimonious in providing the desired prediction" [P26]
  - "seminal" - "is a seminal work in human-computer interaction" [P9]
  - "exacerbated" - "effects of delay are exacerbated by fast target speeds" [P13]
  - "resilient" - "slower targets resilient to delays as high as 150 ms" [P13]
  - "foundation" - "provide the foundation for accurate analytic models" [P4]
  - "resultant" - "resultant simulations that use them" [P4]
  - "coupled with" - "coupled with a player-provided self-rating of skill" [P5]
  - "leverages" - "This work leverages data gathered" [P49]
  - "by necessity" - "by necessity, typically have a limited range" [P48]
  - "pronounced" - "a pronounced multiplicative effect" [P10]
  - "incorporates" - "a modification to Fitts' law that incorporates delay" [P10]
  - "mimic" - "simulations that mimic the behavior of players" [P48]
  - "artificially" - "artificially impact any model of selection time" [P22]
  - "surpasses" - "if the user's time to select the target surpasses 30 seconds" [P22]
- Nominal style:
  - "the derivation and validation of our models" [P7]
  - "player Quality of Experience (QoE)" [P2]
  - "the coefficient of determination" [P26]
  - "the distribution of the elapsed times" [P11]
  - "an immersive, interactive experience" [P2]
  - "analytic analysis and simulations of player performance" [P6]
  - "a broad exploration of the impact of delay" [P4]
  - "the destination of mouse input" is not present; use "the impact of delay on game input" [P47]
- Plain spots:
  - "The self-rating question was mandatory." [P20]
  - "Unfortunately, computer input hardware and software always have some delay" [P2]
  - "The game records objective measures of performance" [P18]
- Verbs:
  - (a) authors/study: use, derive, model, develop, validate, demonstrate, simulate, compare, divide, normalize.
  - (b) data show: indicate, show, fit, yield, depict, increase, decay, degrade, decrease, make.
  - Typical: "We use multivariate, multiple regression to model the mean and standard deviation" [P25]; "We replace these 30 second values with randomly generated points" [P22]; "The test results indicate that the elapsed time was larger" [P35]; "Our model has excellent fit for the data" [P31].
- One-sentence fingerprint:
  1. "Computer games require timely responses to player actions in order to provide for an immersive, interactive experience." [P2]
  2. "This paper makes just such a contribution" [P4]
  3. "From the figure, both actions have degraded by about 25% at a modest delay of 100 ms." [P41]
  4. "Our model has excellent fit for the data with R2 of 0.99 and root mean square error (RMSE) of 0.03." [P31]
  5. "Future work could design and conduct user studies to gather data on the effects of delay on other atomic actions" [P55]
