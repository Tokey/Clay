# Anatomy: Towards Usable Attribute Scaling for Latency Compensation in Cloud-based Games (C-Conf-2021_scale-gamesys-21)
## 1. Study type and thinking process
- Study type: user study + model (a short workshop paper; custom-built games, a 23-person study, a fitted regression, and a derived scaling equation).
- Research questions / goals (inferred; none stated as RQs): (1) how do latency, game difficulty and attribute scaling affect accuracy in two custom games; (2) can a model of accuracy be inverted to give the scale factor that restores a designer-chosen accuracy. Closest stated goal: "This paper presents some first steps towards attribute scaling for latency compensation in a game engine." [P8]
- Motivation chain:
  - Context: cloud-based games have thin clients, with game logic and rendering on the server [P2].
  - Problem: round-trip latency harms player performance and QoE [P3].
  - Gap: established multiplayer latency compensation (prediction, time manipulation) cannot run on a thin client [P4].
  - "This paper": "We seek to develop new latency compensation techniques that can be used by game developers" [P5]; attribute scaling and flow are the idea.
  - Approach: two custom Unreal Engine games, each with a different scaling method (spatial hitboxes, temporal windows), plus a 23-person study over latency x difficulty x scale [P8, P16].
  - Findings: accuracy falls with latency and difficulty and rises with scale; linear models (R2 0.95 and 0.69) [P45, P47].
  - Implications: a designer picks a target accuracy and the engine solves for the scale factor [P52]; ongoing deployment on Stadia [P55].
- Design decisions with stated justification:
  - Custom games built from scratch | tunable scaling, difficulty and latency | "both with tunable scaling, difficulty and latency" [P15]
  - Two games, two scaling methods (spatial, temporal) | cover different action types | "each having a different attribute scaling method: spatial and temporal" [P1]
  - Core gameplay only, 20 s rounds | test many conditions | "to facilitate testing the effects of latency over a range of game conditions" [P27]
  - Measure base system latency by 1000 f/s camera | accurate assessment of experienced latency | "To provide for accurate assessment of the latencies user experienced" [P23]
  - Practice rounds at the easiest setting, discarded | familiarity | "To allow users to get familiar with the games" [P31]
  - Pilot study | tune the settings | "to test the viability of the procedure and tune the study settings" [P33]
  - Linear regression on condition means | degradation looks linear in tested range | "the degradation to player performance appears linear" [P43]
  - Outlier rule by shots fired (1.5 x IQR) | remove atypical rounds | no reason beyond the rule [P36]
  - Minimal instructions, auto-launched sessions | reduce user error | "with minimal instructions so as to reduce user error" [P29]
- User study details:
  - IVs: added latency (0, 50, 100, 125 ms), difficulty (easy/hard; Nova cooldown between notes, Catalyst opponent speed), attribute scale factor (e.g. 1.0, 1.5, 2.0 for Nova windows; levels are in Table 2, not in the text); game (Catalyst, Nova).
  - DVs: accuracy (Catalyst: shots hit / shots fired; Nova: notes hit / notes); four 5-point Likert questions per round (Table 1; no results reported in the text).
  - Design: within-subjects ("one-way, within-subjects ANOVA"); conditions shuffled per game; random choice of starting game; all rounds of one game before the other. No formal counterbalancing statement beyond this.
  - N = 23 ("Twenty-three (23) users"); recruited by University email lists and the Social Science participant pool; course credit plus a Stadia code raffle.
  - Session length not stated; rounds 20 s, self-paced breaks. Hardware: i7-4789k, GTX 960, Logitech G203 at 1000 Hz, 24" Dell U2412M 1920x1200 @ 60 Hz, headphones. Base latency 80 ms.
  - Practice: first two rounds per game, discarded. Exclusions: outlier rounds, 7.5% Nova and 2.4% Catalyst. IRB-approved, COVID masks and sanitizing.
- Analysis actually performed: boxplots of accuracy vs latency, difficulty, scale (Figs 5-7); one-way within-subjects ANOVA per parameter (Table 4); linear regression with R2; algebraic inversion to scale-factor equations; concept figure (Fig 8). Order: descriptives/graphs, ANOVA, model, scaling equations, worked example.
- Claims scoping: models limited to "For the range of game conditions tested" [P43]; "a linear model appears a reasonable fit" [P48]; "some first steps" [P8]; generalization to other genres is pushed to future work [P56]. Hedge verbs: appears, can, may, generally.
## 2. Section-by-section move map
### Abstract - purpose: compress problem, study, findings, model
[P1] Context sentence: cloud games have advantages but added latency | template: {System} have advantages in {X} over {baseline}, but have the disadvantage of {Y}.
[P1] Prior finding: latency hurts | template: This added latency has been shown to {effect}.
[P1] Solution gesture: new technique | template: New {technique} can help by {mechanism}.
[P1] Study statement | template: We conduct a user study measuring {X} for {N items} – {a} and {b} – each having {property}.
[P1] Findings | template: Data from the study shows a decrease in {DV} with an increase in {IV}.
[P1] Contribution emphasis | template: More importantly, we derive a model from the data whereby {use}.
### 1 Introduction - purpose: define cloud games, motivate, state contribution
[P2] Definition: contrasts cloud and traditional | template: {A} differ from {B} in that {property}; lists with e.g./i.e. and em-dash asides.
[P3] Problem + prior work: latency cost, cited [2, 5, 6] | template: Unfortunately, such systems have the significant disadvantage of {problem}.
[P4] Existing techniques and why they fail | template: Approaches to {X} have been widely used in {context}. Unfortunately, many ... cannot be applied to {new context} since {reason}.
[P5] Goal and concept: "We seek to develop ..."; flow explained | template: We seek to develop {thing} that {goal}. One promising technique is {X}.
[P6-P7] Application of the technique and industry link (Stadia); text broken by Figure 1 caption extraction | template: While some {systems} may seek to {A}, others, such as {B}, provide and encourage {C}.
[P8] Contribution paragraph | template: This paper presents some first steps towards {X}. We develop {N} ... and conduct a {N}-person user study ...
[P9] Roadmap, one semicolon-joined sentence | template: The rest of this paper is organized as follows: Section 2 briefly describes {X}; Section 3 details {Y}; ...
### 2 Related Work - purpose: four topical groups, run-in headings
[P10] Overview: lists the four topics | template: Work related to ours includes: {a}, {b}, {c}, and {d}.
[P11] Latency and Cloud-based Games: one sentence per cited paper, present tense, summary sentence | template: {Author} et al. [n] {verb} {finding}. These papers show {synthesis}.
[P12] Game Actions and Latency | template: {Author} [n] propose {X} as parameters to {Y}.
[P13] Attribute Scaling Based on Latency: closest work | template: {Author} et al. [n] demonstrate that {X} is effective for {Y}.
[P14] Models of Game Actions | template: {Author} et al. [n] confirm {X} (adjusted R2 of 0.99) ...
### 3 Methodology - purpose: numbered overview of the method
[P15] Four-step numbered method list in one sentence | template: To assess how {X} affects {Y}, the following methodology was deployed: 1) ...; 2) ...; and 4) ...
### 3.1 Games and Attribute Scaling - purpose: describe two games and scaling
[P16] Build statement, passive | template: Two custom-made games were designed and developed from scratch using {engine} for use in our study.
[P17] Catalyst description, then figure ref | template: {Game} is a {genre} where players {action}. Figure 1a shows a screen shot.
[P18] Catalyst scaling with worked example | template: The attribute scaling method for {game} is shown in Figure N. ... For example, if {condition}, the {X} can be scaled {larger} to {goal}.
[P19] Nova description | template: {Game} is a first person rhythm game where players {action}.
[P20] Nova scaling, figure read | template: The attribute scaling for {game} is depicted in Figure N. {Axis} is indicated on the {axis}.
### 3.2 User Study - purpose: setting, hardware, procedure, participants
[P21] Setting one-liner | template: Our user study was conducted in {place}.
[P22] Hardware as four short sentences | template: The test computer was a PC with {specs}.
[P23-P24] Latency measurement method and result (80 ms) | template: The measurement method was repeated {n} times ..., resulting in an average ...
[P25-P26] Latency injection and levels | template: The added latencies in this user study were {list}.
[P27] Game adjustments and difficulty control | template: Difficulty was controlled by {parameter}.
[P28] Survey per round, Table 1 | template: After each round, users were presented with {survey} ... The questions are shown in Table 1.
[P29] Numbered procedure inside prose | template: The game itself: 1) ..., 2) ..., 6) repeated the process ...
[P30] Consent and setup; footnote 2
[P31] Practice rounds
[P32] IRB and COVID
[P33] Pilot studies
[P34] Recruitment and incentives
[P35] Participants and Table 3
[P36] Outlier rule
### 4.2 Performance (section 4 has no 4.1 heading in extraction; graphs Figs 5-7 sit before it) - purpose: define accuracy, read graphs, test
[P37-P40] Metric definitions as displayed equations (extraction lost the fractions).
[P41] Reading graphs: trend, variation, summary | template: From the graphs for both games, based on the median and mean values {DV} generally {trend}.
[P42] ANOVA with Table 4 | template: We conducted a one-way, within-subjects ANOVA for each parameter: {a}, {b} and {c}. The results are shown in Table 4.
### 4.3 Model - purpose: derive linear model
[P43] Justification and approach | template: In order to provide {goal}, we first derive {X}. ... Thus, we fit a linear regression to the means ...
[P44-P45] Catalyst equation and reading | template: where {sym} is the {var} (in {unit}) ... From the equation, accuracy decreases by {x}% for each millisecond of latency ...
[P46-P47] Nova equation and reading, same frame
[P48] Limits of model | template: While a more complex model could be applied, more data should be obtained prior ... Until then, ...
### 4.4 Attribute Scaling - purpose: invert models, show use
[P49] Inversion idea | template: While Equation 4 and Equation 3 provide {X}, they can also be used to {Y} by solving for {Z}.
[P50-P51] Scale-factor equations (displayed)
[P52] Designer workflow | template: For each game, ... the game designer would choose {X}. The game system could then adjust {Y} using Equation 5.
[Fig 8 text, as extracted] Concept figure with worked values (1.36, 1.71, 1.89)
### 5 Conclusion - purpose: recap, ongoing and future work
[P53] Restate problem and technique
[P54] Restate study and model | template: We present results from a user study that takes a step towards {X} by establishing {Y}.
[P55] Ongoing work | template: Our ongoing work is to {X}. We are deploying {Y} in {system}.
[P56] Future work, six sentences, hedged with may/should | template: Future work is to see how well {X} work for {Y}. Other future work may explore {Z}.
[P57] Acknowledgments, thanks to sponsor and student developers
## 3. Signature phrasing (verbatim)
Section openers
- "Cloud-based games differ from traditional online games in that game clients are relatively lightweight" [P2]
- "Work related to ours includes: latency and cloud-based games, game actions and latency" [P10]
- "Our user study was conducted in a dedicated, on-campus computer lab." [P21]
- "For Catalyst, the main performance metric is accuracy:" [P37]
- "Cloud-based games face challenges from latencies from the thinclients to the server" [P53]
Paragraph openers
- "Unfortunately, such systems have the significant disadvantage of round-trip latency from client to server for all game actions." [P3]
- "We seek to develop new latency compensation techniques that can be used by game developers" [P5]
- "This paper presents some first steps towards attribute scaling for latency compensation in a game engine." [P8]
- "Catalyst is a first-person, team capture-the-flag game where players cast spells" [P17]
- "The test computer was a PC with an Intel i7-4789k CPU @ 4GHz with 8 cores" [P22]
- "After each round, users were presented with a subjective survey about their experience" [P28]
Transitions
- "Thus, to realize their potential benefits to game accessibility and game quality" [P3]
- "Unfortunately, many of these established techniques cannot be applied to cloud-based game systems" [P4]
- "This is to be expected, however, as players' performances vary from game to game." [P41]
- "Thus, we fit a linear regression to the means for each game condition" [P43]
- "More importantly, we derive a model from the data" [P1]
- "However, users could take as much time as they wanted before starting the following round." [P28]
Introducing figures/tables
- "Figure 1a shows a screen shot." [P17]
- "The attribute scaling method for Catalyst is shown in Figure 2." [P18]
- "The attribute scaling for Nova is depicted in Figure 3." [P20]
- "The measurement method is depicted in Figure 4." [P23]
- "The questions are shown in Table 1." [P28]
- "Table 3 summarizes the user demographics." [P35]
- "The results are shown in Table 4." [P42]
- "Figure 5 depicts boxplot distributions for the accuracy scores versus latency." [caption text]
Reporting results and numbers
- "In general, however, player performance decreases with latency, with accuracies for both games dropping about 10% from latency 0 ms to latency 125 ms." [P41]
- "accuracy decreases by 0.08% for each millisecond of latency, but can be increased 20% for each scale factor increase" [P45]
- "At 50 ms of latency, the scale value is set to 1.36, at 100 ms scale is 1.71 and at 125 ms scale is 1.89." [Fig 8 text]
- "removed – 7.5% for Nova and 2.4% for Catalyst." [P36]
Statistical reporting
- "We conducted a one-way, within-subjects ANOVA for each parameter: latency, difficulty and scale." [P42]
- "There are significant effects at the 푝< .05 level for all parameters for both games." [P42]
- "The 푅2 is 0.95." [P45]
- "adjusted 푅2 of 0.99" [P14]
Describing the game/system
- "The player chooses combinations of the three elements in the bottom of the screen to determine the spell cast." [P17]
- "In the actual game, the hitboxes are invisible." [P18]
- "Difficulty was controlled by changing the speed of the opponent." [P27]
Procedure/participants/hardware
- "Twenty-three (23) users participated in the user study." [P35]
- "Incentives included course credit for students that needed it and a raffle for Google Stadia subscription codes" [P34]
- "The measurement method was repeated 10 times on our system, resulting in an average base latency of 80 milliseconds." [P24]
- "Data from all practice rounds was discarded." [P31]
Citing prior work
- "Prior work has shown even modest amounts of latency can impact player performance" [P3]
- "Claypool and Finkel [5] present the results of two user studies" [P11]
- "These papers show latency impacts player performance and degrades player quality of experience." [P11]
- "Lee et al. [8] demonstrate that geometric compensation – scaling the size of a game object – is effective" [P13]
Hedging/limiting
- "For the range of game conditions tested, the degradation to player performance appears linear." [P43]
- "Until then, a linear model appears a reasonable fit." [P48]
- "Such adjustments would not necessarily be appropriate for all game objects and attributes" [P6]
Limitations
- "While a more complex model could be applied, more data should be obtained prior" [P48]
Future work
- "Future work is to see how well the attribute scaling equations work for games with similar genres" [P56]
- "Other future work may explore the needed frequency for gathering round-trip time measurements" [P56]
- "Multi-player games where each player may have a different latency may need particular attention." [P56]
Conclusion closers
- "Our ongoing work is to evaluate the use of the latency compensation methods in the full games." [P55]
- "We derive a mathematical model that can be used to determine the exact scaling value needed" [P54]
Abstract sentences
- "This added latency has been shown to decrease player performance." [P1]
- "New latency compensation techniques can help by scaling game attributes to make the game easier" [P1]
## 4. Figures and tables
Figure 1 | 3.1 | two game screenshots (a, b) | none; panels (a) Catalyst, (b) Nova | "Screen shots of custom-built games used in our study", fragment, no period (panel labels inline) | "Figure 1a shows a screen shot." | after first reference (placed beside intro, page 2).
Figure 2 | 3.1 | annotated screenshot | hitboxes as light blue ovals at several scale values | "Catalyst – attribute scaling by adjusting hitbox size.", fragment with final period | "The attribute scaling method for Catalyst is shown in Figure 2." | after.
Figure 3 | 3.1 | timeline diagram | time on x axis; green "valid", red "invalid" boxes; 1.0, 1.5, 2.0 scales | "Nova – attribute scaling by adjusting time window.", fragment, period | "The attribute scaling for Nova is depicted in Figure 3." | after.
Figure 4 | 3.2 | video-frame strip | frame numbers 327 and 377 | "Measuring local system latency", fragment, no period | "The measurement method is depicted in Figure 4." | after.
Table 1 | 3.2 | list table | four Likert questions | "Subjective questions per round" | "The questions are shown in Table 1." | after.
Table 2 | 3.2 | table | independent variables and levels | "Independent variables" | no explicit in-text reference found | n/a.
Table 3 | 3.2 | table | demographics, mean (SD) | "Demographics" | "Table 3 summarizes the user demographics." | after.
Table 4 | 4 | ANOVA table | parameters x games | "ANOVA results for accuracy" | "The results are shown in Table 4." | after.
Figure 5 | 4 | boxplot, per game | accuracy (y) vs latency (x); green Catalyst, blue Nova; dots mean | "Accuracy versus Latency", no period | "From the graphs for both games, based on the median and mean values accuracy generally decreases with latency." | text paragraph [P41] appears after figures; long explanation of boxplot in the first figure's caption: "The boxes depicts quartiles and medians for the distributions."
Figure 6 | 4 | boxplot | accuracy vs difficulty | "Accuracy versus Difficulty" | caption: "For both games, the hard rounds result in lower accuracy than the easy rounds." | with Fig 5.
Figure 7 | 4 | boxplot | accuracy vs scale | "Accuracy versus Scale" | caption: "for both games higher scale values generally yield higher accuracies" | with Fig 5.
Figure 8 | 4.4 | line concept chart | x client latency, y accuracy; blue measured, orange intended; scale factors labeled | "Concept of adaptive attribute scaling for Nova" | "Figure 8 illustrates this functionality for Nova." (in caption block) | after the model sections.
Note: the extraction places long descriptive captions for Figs 5-8 (interpretation within the caption); short titles are separate.
## 5. Numbers, units and statistics conventions
- Spaced units with mixed forms: "100 ms of latency", "50 milliseconds", "1000 f/s", "@ 4GHz", "16 GB RAM". "ms" in figures-of-merit, "milliseconds" in method prose.
- Numbers: "Twenty-three (23) users"; "A twenty-three (23) person user study" [P54]; "23-person user study" [P8]; digits for counts with units ("10 times").
- Percentages: "15% more often", "7.5% for Nova", "about 10%"; "50% larger"; "twice as large".
- Model values in prose: "accuracy decreases by 0.08% for each millisecond of latency"; "The 푅2 is 0.95."
- Descriptives: "mean values are given with standard deviations in parentheses" [P35]; no inline M and SD in prose.
- Tests: "one-way, within-subjects ANOVA"; "significant effects at the 푝< .05 level"; no F or p values in prose (in Table 4). No effect sizes, no post hoc, no corrections.
- Outliers: "1.5x the inter-quartile range below the first quartile or 1.5x above the third quartile"; caption uses "1.4 x" (inconsistent with 1.5x in the text for a different purpose).
- Equations are displayed and referred to as "Equation 4 and Equation 3" (numbers in running prose, order not ascending).
## 6. Notable absences
- No numbered research questions or hypotheses; no bulleted contribution list.
- No Discussion, Limitations or Threats section; the model limit is one sentence in 4.3.
- No Likert results reported though the survey is described; no QoE analysis.
- No effect sizes, post hoc tests, confidence intervals, or M/SD in prose results.
- No Oxford-comma dependence: lists like "latency, difficulty and scale" drop the comma before "and".
- No participant-level counts (gender) in text; no session duration.
- No first-person "I"; no direct quotes of participants.
- No figure-by-figure results narration beyond one paragraph; no per-game numeric table in prose.
- No explicit mention of counterbalancing procedure beyond shuffling.
## 7. The 12 most specific rules an imitator must follow
1. Open the introduction by contrasting the system with its traditional counterpart: "differ from ... in that ...", with e.g. and i.e. lists in parentheses.
2. Pivot to the problem with a sentence-initial "Unfortunately," and a "significant disadvantage".
3. State the purpose with "We seek to develop ..." and the contribution with "This paper presents some first steps towards ...".
4. End the introduction with one roadmap sentence of semicolon-joined "Section N ..." clauses.
5. In related work use run-in italic headings and one present-tense sentence per cited work ("X et al. [n] demonstrate that ..."), ending with a synthesis sentence starting "These papers show".
6. Open the methodology with a numbered overview in one sentence ("1) ...; 2) ...").
7. Write methods in short past-tense passive sentences ("The test computer was a PC with ..."); give hardware in one sentence per device.
8. Introduce every figure with "Figure N shows/depicts ..." right after the description it supports; keep titles as fragments ("Accuracy versus Latency", no period).
9. Report statistics minimally: name the test ("one-way, within-subjects ANOVA"), say "The results are shown in Table 4", state "significant effects at the p < .05 level"; keep values in tables.
10. Read models as "From the equation, accuracy decreases by X% for each ... but can be increased Y% for each ...".
11. Hedge model claims with "appears", "for the range of ... tested", and "Until then, ... a reasonable fit".
12. Close with "Our ongoing work is to ..." and "Future work is to ...", add "may" or "should" for secondary items; acknowledge sponsor and developers.
