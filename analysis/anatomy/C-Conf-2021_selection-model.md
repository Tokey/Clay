# Anatomy: Game Input with Delay - A Model of the Time Distribution for Selecting a Moving Target with a Mouse (C-Conf-2021_selection-model)
## 1. Study type and thinking process
- Study type: model (secondary analysis of two prior user studies, plus simulation demo)
- Research questions / goals (inferred; none stated as RQs): (1) derive a model of expected elapsed time to select a moving target with delay; (2) derive a model of the distribution of elapsed times; (3) check whether self-rated skill changes the models; (4) validate on held-out data; (5) demonstrate use via analytic comparison and a two-player shooter simulation. Stated contribution: "an analytic model of a game action, based on user studies, validated and then demonstrated through simulation." [P4]
- Motivation chain:
  - Context: games need timely response; local delay is at least 20 ms and up to about 250 ms, network adds more [P2].
  - Problem: delay degrades performance and QoE, but user studies take months and cover few configurations [P3].
  - Extra problem: pandemic conditions can make user studies impossible [P3].
  - Gap: existing models give expected times, not distributions, and simulators need distributions [P11, P14].
  - This paper: model of one "atomic" game action built from earlier study data [P4-P6].
  - Approach: multivariate multiple regression on ln(elapsed time) mean and SD, by delay, speed, and interaction [P25-P26].
  - Findings: R2 0.99 / RMSE 0.03 fit; 0.98 on validation; skill matters (Mann-Whitney) [P31, P35, P37].
  - Implications: a 100 ms delay difference makes winning about 50% harder; high skill less affected; fast targets more affected [P42, P53].
- Design decisions with stated justification:
  - Use data of two earlier studies | gives over 80 users, wide range | "We use data gathered from two previous users studies with over 80 people" [P5]
  - Log-transform elapsed time | distribution appears log-normal | "We take the natural logarithm of the elapsed time to obtain a probability distribution that appears normal." [P24]
  - Replace 30 s timeouts with generated larger values | capped values bias the model | "artificially impact any model of selection time that includes them" [P22]
  - Standardize delay and speed | (subtract mean, divide by SD) for regression | "we standardized the delay and target speed by subtracting the means" [P23]
  - Pick model with delay, speed, delay-speed terms | parsimony by adjusted R2 | "the most parsimonious in providing the desired prediction with as few terms as possible" [P26]
  - Normalize per dataset for skill comparison | games and conditions slightly differ | "we normalize the data based on the average performance of all users in the same dataset" [P34]
  - Mann-Whitney U | data skewed right | "Since the elapsed time data is skewed right" [P35]
  - 80/20 train-validation split per difficulty level | validate model | "we randomly select 20% of data from each difficulty level" [P37]
  - Details deferred to technical report | space | "See our technical report for details [14]." [P22, P26]
- User study details (the paper reuses prior data, does not run a new study):
  - IVs: delay (11 levels per set; Set-A 100 to 500 ms, Set-B 20 to 420 ms), target speed (3 per set; 150/300/450 and 550/1100/1550 px/s), self-rated skill (1-5, grouped low 1-3 vs high 4-5).
  - DV: elapsed time to select target (seconds); within-subject, 5 repeats per delay-speed combination [P17].
  - N: 83 users (24 low skill, 59 high skill; 66 male, 16 female, 1 unspecified) [P33, P46, P50]. Recruitment, compensation, session length, counterbalancing, hardware details: not given (only "dedicated computer labs" and "LCD monitors") [P19].
  - Questionnaire: "rate yourself as a computer gamer", 5-point scale, mandatory; gender optional [P20]. No practice rounds or exclusions reported; 30 s timeouts handled in preprocessing.
- Analysis actually performed and order: dataset description -> game description -> procedure -> preprocessing (timeouts, standardization, log-normality) -> regression for mean and SD -> model equations and R2 -> skill difference (normalization, boxplot, Mann-Whitney) -> skill-specific models (Table 3) -> train/validation fit plots -> simulation: performance vs delay (selection vs reaction) -> win rate vs delay by skill -> win rate vs delay by speed.
- How claims are scoped, generalized and hedged: "excellent fit" is stated flatly, but a Limitations section scopes the model: "the model is only accurate over the range of target speeds and delays tested." [P43]; "may not be accurate" for 3D, very low delay, small or fast targets; skill self-rating called "a coarse measure"; sample skewed male and young [P46]. Simulation claims are scoped as "for the evaluated game" [P52].
## 2. Section-by-section move map
### Abstract - purpose
[P1] Problem+gap+contribution+method+demo in one paragraph (4 sentences) | template: {Population} performance can degrade with {delays}. {Models/simulations} have the potential to enable exploration of {X} as an alternative to {time-intensive studies}. This paper presents {a model} for {Y}, derived from {prior studies}. We develop and validate our model, then demonstrate {use}.
### 1 Introduction - purpose
[P2] Context: why delay matters, with ranges | template: {Games} require {timely responses} in order to provide {experience}. Unfortunately, {X} always have some delay ...
[P3] Problem: user studies are costly/limited | template: Research that studies {delay and games} typically conducts user studies ... While these studies can be effective for {X}, they are time-intensive, requiring {months}.
[P4] Alternative approach and gap, contribution statement | template: As an alternative approach, {models} can provide for {broad exploration} without {costly user studies}. However, such an approach can only be effective if {condition}. This paper makes just such a contribution - {summary}.
[P5] Data used: previous studies | template: We use data gathered from {two previous user studies} with over {80} people that measured {X}.
[P6] Method and what the models enable | template: We use {the data} in {method} to derive models of: 1) {A}, and 2) {B}. Used together, these models ...
[P7] Roadmap, one semicolon-joined sentence | template: The rest of this paper is organized as follows: Section {n} presents {X}; Section {n} describes {Y}; ... and Section {n} summarizes {Z}.
### 2 Related Work - purpose
[P8] Section opener | template: This section describes work related to the problem of {topic}.
### 2.1 Models of User Input - purpose
[P9] Seminal model and its limitation | template: {Law} is a seminal work in {field} that describes {X}. ... However, {law} by itself accounts for neither {A} nor {B}.
[P10] Chain of extensions, one sentence per cited group | template: {Author} et al. [n] extended {law} to {X}, adding {Y} to the model.
[P11] Gap: expected times but not distributions | template: The models proposed provide for {X}, but do not model {Y}. The latter is needed for {Z}.
### 2.2 Game Actions - purpose
[P12] Topic sentence, one-sentence paragraph | template: An overlapping research area studies {X}.
[P13] Study-by-study summary with "They found" | template: {Author} [n] studied {X}. They found {finding}.
[P14] Gap summary | template: In general, while these approaches have helped {X}, they generally have not {Y}, or if they have, {Z}.
### 3 Datasets - purpose
[P15] Datasets and why the action is relevant | template: We use two sets of data obtained from prior user studies [n]: {Set-A} and {Set-B}.
### 3.1 Game - purpose
[P16] Game description with Figure 1 | template: Both datasets are obtained from users playing a custom game called {name} that allows for {X}. In {name}, depicted in Figure 1, the user ...
[P17] Conditions per dataset | template: In dataset {Set}, users select targets with {n} different speeds ({list}) under {n} different delays ({range}), with each combination encountered {n} times.
[P18] Measures | template: The game records objective measures of performance, including {X}.
### 3.2 Procedure - purpose
[P19] Setting | template: All user studies were conducted in {setting} with {hardware}.
[P20] Consent, demographics, skill question | template: For each study, participants first completed {forms} before starting the game.
### 4 Modeling Selection Time - purpose
[P21] Section overview | template: This section describes our methods used to: a) {X}, and then, b) {Y}.
### 4.1 Pre-processing - purpose
[P22] Timeout issue and fix | template: In {game}, if {condition}, {consequence}. ... Thus, we look to replace {X} with {Y}. We replace ... See our technical report for details [n].
[P23] Standardization with mean and SD values | template: Before modeling, we standardized {X} by subtracting the means and dividing by the standard deviations.
[P24] Log-normal justification | template: The distribution of {X} appears log-normal, which makes sense since {reason}.
### 4.2 Modeling - purpose
[P25] Method and what it allows | template: We use {method} to model {X}. This will allow {Y}.
[P26] Model selection by adjusted R2 | template: There are many possible models that fit the data. We compare different models by using {metric}.
[P27-P30] Equations and definitions; fit stat | template: Using Equation 1 on our standardized user study data yields an adjusted R2 for {X} of {value}.
[P31] How to use the model; final fit | template: Our model has excellent fit for the data with R2 of {x} and root mean square error (RMSE) of {y}.
### 4.3 Player Skills - purpose
[P32] Intent sentence | template: Before modeling player skill, we assess if there is a difference in performance based on {X}.
[P33] Skill distribution and grouping | template: The mean self-rating is about {x}, showing {skew}. Based on our user sample, we divided users into {groups}.
[P34] Normalization explained with worked example | template: Since {reason}, we normalize the data based on {X}. For example, ...
[P35] Test, rationale, result | template: Since {data skewed}, comparisons ... was done using {test} - {definition}. The test results indicate that {X} was larger for {A} than {B}, with U = {n}, and p < .001.
[P36] Transition to models | template: Since {finding}, we derive models ... as we did for all users before. The final models are shown in Table 3.
### 4.4 Validation - purpose
[P37] Split, fit figures, R2/RMSE (single paragraph) | template: To validate our model, we randomly select {20%} ... Figure {n} depicts {X}, showing {axes}. The model fits ... well with an R2 of {x}.
### 5 Evaluation - purpose
[P38] Demo framing | template: As a demonstration of our model's use, we use the model to {X}. This allows us to explore {Y}.
### 5.1 Player Performance versus Delay - purpose
[P39-P40] Comparison setup, normalization T(0)/T(n) | template: We begin by comparing {A} compared to {B}.
[P41] Figure reading: axes, lines, "From the figure" | template: The dashed blue line shows {X}. ... From the figure, {finding}.
### 5.2 Win Rate versus Delay - Skill - purpose
[P42] Simulation setup, figure, interpretation (single paragraph) | template: We simulate {scenario}. We simulate 100k iterations ... Figure 6 depicts the results. The x-axis is {X}, and the y-axis is {Y}.
### 6 Limitations - purpose
[P43] Range limit | template: The model is limited by {X}. As such, the model is only accurate over {range}.
[P44] 2D vs 3D | template: While {X} is common in {A}, the user studies were for {B} only so the model may not be accurate in {C}.
[P45] Coarse skill measure | template: The {measure} is a coarse measure of {X} and a more detailed ... may provide for more accuracy.
[P46] Demographics | template: The studies including {n} males, but only {n} females and the vast majority are relatively young.
### 7 Conclusion - purpose
[P47] Context restated | template: With the growth in {X}, {Y}. Understanding {Z} can help build systems that ...
[P48] Argument recap | template: While user studies are effective for {X}, they are time intensive ... Analytic models ... can complement user studies.
[P49] This work leverages | template: This work leverages data gathered from {X} to build a model that can be used for just such approaches.
[P50] Data summary sentence | template: {Number-word} users playing {n} rounds ... provided data on {X}.
[P51] Method and fit summary | template: We use {method} to derive ... Our derived models have an excellent fit.
[P52-P53] Demo findings as numbered list | template: The analytic modeling and simulation results show that for the evaluated game: 1 {A}. 2 {B}. 3 {C}.
[P54-P55] Future work | template: There are several areas of potential future work. ... Future work could {X}.
## 3. Signature phrasing (verbatim)
Section openers
- "This section describes work related to the problem of modeling distributions for the time needed for users to select moving targets with delay." [P8]
- "This section describes our methods used to: a) process and analyze the user study data, and then, b) derive models" [P21]
- "We use two sets of data obtained from prior user studies [6]: Set-A and Set-B." [P15]
- "As a demonstration of our model's use, we use the model to analytically model and simulate player performance" [P38]
- "Before modeling player skill, we assess if there is a difference in performance based on self-rated skills." [P32]
Paragraph openers
- "Computer games require timely responses to player actions in order to provide for an immersive, interactive experience." [P2]
- "As an alternative approach, analytic models of player performance and simulations of computer games can provide for a broad exploration" [P4]
- "An overlapping research area studies the effects of delay on individual (aka atomic) game actions." [P12]
- "There are many possible models that fit the elapsed time data." [P26]
- "We begin by comparing the impact of delay on performance for target selection" [P39]
- "We simulate a shooter game where two players try to select (shoot) a target before their opponent." [P42]
Transitions
- "Moreover, user studies often can only gather data over the small range of game and system configurations tested" [P3]
- "However, such an approach can only be effective if it accurately represents player performance." [P4]
- "Thus, we look to replace values of exactly 30 seconds" [P22]
- "In general, while these approaches have helped understand delay and fundamental game actions" [P14]
- "As such, the model is only accurate over the range of target speeds and delays tested." [P43]
Introducing figures/tables
- "In Puck Hunt, depicted in Figure 1, the user proceeds through a series of short rounds" [P16]
- "Figure 3 depicts the resulting model fit to the training data, showing the elapsed time on the x-axis" [P37]
- "Figure 4 depicts the trained model fit to the validation data." [P37]
- "The final models are shown in Table 3." [P36]
- "Figure 6 depicts the results. The x-axis is the delay difference for the two players" [P42]
Reporting results and numbers
- "The mean value for delay is 206 ms and the standard deviation is 122 ms." [P23]
- "The mean self-rating is about 3.9, showing a slight skew towards having “high ability”." [P33]
- "From the figure, both actions have degraded by about 25% at a modest delay of 100 ms." [P41]
- "even a modest delay difference of 100 ms makes it about 50% harder for the delayed player to win." [P42]
- "The dashed blue line increases faster than the solid orange line, indicating delay impacts games with higher skill players less." [P42]
Statistical reporting
- "Our model has excellent fit for the data with R2 of 0.99 and root mean square error (RMSE) of 0.03." [P31]
- "yields an adjusted R2 for mean and standard deviation of 0.96 for both" [P30]
- "(median = 1.22) than for high skill players (median = 0.91), with U = 321, and p < .001." [P35]
- "The model also fits the validation data well with R2 at 0.98 and RMSE at 0.03." [P37]
Describing the game/system
- "a large black ball, the puck/target, that moves with kinematics, bouncing offthe edges of the screen" [P16]
- "The user moves the mouse to control the small red ball (a.k.a., the cursor)" [P16]
- "The size of the target is a constant 28 mm, not dissimilar to the size of a “duck” in the video game Duck Hunt" [P16]
Describing procedure/participants/hardware
- "All user studies were conducted in dedicated computer labs with computer hardware more than adequate to support the games" [P19]
- "participants first completed informed consent and demographic questionnaire forms before starting the game." [P20]
- "The self-rating question was mandatory." [P20]
Citing prior work
- "Fitts’ law is a seminal work in human-computer interaction and ergonomics that describes the time to select a stationary target" [P9]
- "Jagacinski et al. [12], Hajri et al. [9], and Hoffmann [10] extended Fitts’ law to moving targets" [P10]
- "They found users are capable of perceiving even low amounts of delay (around 66 milliseconds)." [P13]
- "They found that the effects of delay are exacerbated by fast target speeds." [P13]
Hedging/limiting
- "Analytic models and simulations have the potential to enable exploration of player performance with delay" [P1]
- "Data from studies that isolate “atoms” of game actions have the potential to provide the foundation" [P4]
- "The distribution of all elapsed times appears log-normal, which makes sense since human actions are impacted by many individual factors" [P24]
Limitations
- "the model may not be accurate in extrapolating results to very low delays" [P43]
- "The self-rated skill is a coarse measure of player experience" [P45]
- "Gamer demographics are much more evenly split across gender and more widely distributed by age." [P46]
Future work
- "There are several areas of potential future work." [P54]
- "Future work could model accuracy in a manner similar to the elapsed time models in this work" [P54]
- "Future work could design and conduct user studies to gather data on the effects of delay on other atomic actions, for example, navigation." [P55]
Conclusion closers
- "allowing for richer simulations that can predict the effects of delay for a broader set of games." [P55]
- "Understanding the impact of delay on game input can help build systems that better deal with the avoidable delays." [P47]
Abstract sentences
- "We develop and validate our model, then demonstrate the use of our model via simulation" [P1]
- "This paper presents an analytic model for the distributions of elapsed times for players doing a common game action" [P1]
## 4. Figures and tables
- Table 1 | 3 Datasets (Sec 3.1) | summary table of dataset variables (users, gender, rounds, conditions; "Both" row) | rows = datasets | caption "Table 1. Summary of dataset variables" - fragment, no final period | text ref not captured in extracted text | placement unknown (page 5).
- Table 2 | 3 Datasets | table of self-rated skill counts with mean and SD ("¯x", "s") | caption "Table 2. Self-rated skill" - fragment, no final period; also a long descriptive caption in extraction: "Table 2 shows the breakdown of self-rated skills for each dataset" | text ref not in extracted text | page 5.
- Fig. 1 | 3.1 Game | screenshot of Puck Hunt | caption "Fig. 1. Puck Hunt. Users click on a moving target (the puck) with the mouse cursor (a red ball)." - label fragment then 2 sentences, final period | "In Puck Hunt, depicted in Figure 1, the user proceeds" | figure appears at page 4 right after first reference.
- Fig. 2 | 4.3 Player Skills | boxplots of normalized elapsed time by skill group (mean as +, outliers beyond 1.4 x IQR) | caption "Fig. 2. Combined skill groups" - fragment, no period | extracted body text: "From the figure, the mean and median of normalized elapsed times decrease (improve) with self-rated skill." | reference text lives in an in-text-style caption block.
- Table 3 | 4.3 | models of mean and SD of ln(T) by skill group | caption "Table 3. Models of moving target selection time with delay" - noun phrase, no period | "The final models are shown in Table 3." [P36]; also "(Table 3)" [P37].
- Fig. 3 | 4.4 Validation | distribution plot of model vs training data, blue and pink with purple overlap | caption "Fig. 3. Training" - single word, no period | "Figure 3 depicts the resulting model fit to the training data" [P37].
- Fig. 4 | 4.4 | same for validation data | caption "Fig. 4. Validation" - single word, no period | "Figure 4 depicts the trained model fit to the validation data." [P37].
- Fig. 5 | 5.1 | line chart, x = delay (ms), y = normalized performance; dashed blue selection, solid orange reaction | caption "Fig. 5. Player performance versus delay" - fragment, no period | "Figure 5 depicts the effects of delay on player performance for both actions." | figure follows the paragraph start.
- Fig. 6 | 5.2 | line chart, x = delay difference, y = win rate of lower-delay player; dashed blue low skill, solid orange high skill | caption "Fig. 6. Win rate versus delay – Skill" - fragment, no period | "Figure 6 depicts the results." [P42].
- Fig. 7 | 5.2 | line chart, win rate vs delay difference for 150 vs 1150 px/s | caption "Fig. 7. Win rate versus delay for difference target speeds" (typo "difference") - fragment, no period | "Figure 7 depicts how delay impacts win rate with different target speeds." (caption block).
## 5. Numbers, units and statistics conventions
- Units spaced and abbreviated in numeric contexts: "206 ms", "683 px/s", "100 ms", "28 mm"; "milliseconds" spelled out in prose generalities: "at least 20 milliseconds" [P2], "around 66 milliseconds" [P13]; "ms" also in the same paragraph ("as low as 50 ms") [P13].
- Seconds spelled "30 seconds", "1.6 seconds" [P34]; "30 second values" [P22].
- Speeds as "(150, 300 and 450 pixels/s)" [P17] and "450 px/s" [P40]: both forms.
- Headline N in conclusion as words: "Eighty-three users playing 334 rounds" [P50]; digits elsewhere "24 users", "59 users" [P33].
- R2 reported bare: "R2 of 0.99 and root mean square error (RMSE) of 0.03" [P31]; "R2 at 0.98 and RMSE at 0.03" [P37]. No leading zero removal for R2; p reported as "p < .001" (no leading zero).
- Central tendency: "(median = 1.22)", "(median = 0.91)" [P35]; mean and SD in running prose: "The mean value for delay is 206 ms and the standard deviation is 122 ms." [P23].
- Test format: "with U = 321, and p < .001" [P35]. Null hypothesis defined in words; no effect size, no CI, no multiple-comparison correction.
- Percent: "20%", "about 25%", "about 50% harder", "10% better" [P34, P37, P41, P42].
- Hedged approximate numbers: "about 3.9", "R2 around 0.98" [P33, P51], "over 80 people" [P5].
- Significance wording: "The test results indicate that the elapsed time was larger for low skill players".
- Large counts: "100k iterations" [P42].
## 6. Notable absences (things this paper never does)
- No new user study; no recruitment, compensation, session length, hardware specs or counterbalancing details.
- No stated research questions or hypotheses; no numbered contributions list (a numbered list of results appears only in the conclusion).
- No Discussion section; limitations are a separate short section.
- No effect sizes, confidence intervals, Bonferroni corrections or ANOVAs.
- No first-person "I"; no direct quotes of participants; no subjective QoE questionnaires.
- No equation numbers discussed in prose beyond "Equation 1"; equations absent from extraction.
- No references to future hardware beyond one clause; no hedging adverbs like "arguably".
- No acknowledgments or ethical approval statement in extracted text.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a statement that performance "can degrade" under the focal factor, then say the paper "presents" the model, then "We develop and validate ... then demonstrate" (4 sentences, 1 paragraph).
2. State the problem with user studies as "time-intensive, requiring months of time to design, setup, conduct and analyze" and follow with "Moreover" for the second limitation.
3. State the contribution with "This paper makes just such a contribution - ..." using a hyphen/dash clause.
4. End the introduction with one semicolon-joined roadmap sentence "The rest of this paper is organized as follows: Section 2 presents ...".
5. Open each major section with one sentence "This section describes ..." and keep short paragraphs as one-sentence topic lines (e.g., [P8], [P12]).
6. Summarize prior work as "{Author} et al. [n] studied X. They found Y." with numbers (e.g., "as low as 50 ms") and close with a gap sentence beginning "In general, while ...".
7. Bring in figures as "Figure N depicts ..." then "The x-axis is ..., and the y-axis is ...", then name line styles ("The dashed blue line ... The solid orange line ..."), then "From the figure, ...".
8. Justify every modeling decision with "Since {reason}, we ..." (appears at [P34], [P35], [P36]).
9. Report fit as "R2 of 0.99 and root mean square error (RMSE) of 0.03", abbreviating RMSE only on first use, with no CIs.
10. Give mean and SD in running prose with spaced units: "The mean value for delay is 206 ms and the standard deviation is 122 ms."
11. Use "See our technical report for details [14]." to defer detail rather than adding method prose.
12. Add a short Limitations section (4 one-paragraph items starting with scope of validity "only accurate over the range ...") and end with "Future work could ..." sentences, preceded by "There are several areas of potential future work."
