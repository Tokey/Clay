# Anatomy: The Interplay Between Delay and Device in a Moving Target Selection Game (C-Conf-2024_lag-vr-pc-tab-cog-24)
## 1. Study type and thinking process
- Study type: user study (controlled experiment with a purpose-built cross-platform game; within-subjects; 3 devices x 3 delays x 3 speeds x 3 sizes)
- Research questions / goals (verbatim): [P12] "R1 How does player performance differ according to the level of delay? R2 How does player performance differ according to the device's interaction mode, and does it mediate the effect of delay on performance? R3 How does QoE vary across delays and devices?"
  - Lead-in sentence [P11]: "In line with our aim to compare the potentially variable impact of delay on performance and user experience, we posed three research questions:"
  - Note: in the extracted text the R1/R2 headings in Results and Discussion are fragmentary ("level of delay?", "of delay on performance?"), so the answer blocks are headed by the repeated RQ; R3 is restated in full at the start of the QoE answer [P44] and Discussion [P50].
- Motivation chain:
  - Context: games run on PCs, tablets, VR, and cloud streaming makes them reachable from any device [P1, P2].
  - Problem: cloud streaming adds network latency, "dire to player performance" [P2]; delay hurts performance and QoE [P3].
  - Gap: most delay work uses mouse on a PC or commercial FPS "black boxes"; the interaction mode of the device has "received little attention" [P3, P4, P6, P8].
  - This paper: a cross-device Web-browser game with explicit delay control, comparing PC (mouse), tablet (touch + cursor), VR (controller) [P10].
  - Approach: 30 participants, 3 devices, 81 conditions x 2 repeats (162 trials), added delay of 0/75/150 ms on a matched 69 ms base [P18, P21].
  - Findings: delay matters only at highest level (219 ms); PC worst, tablet best, VR between; significant Device x Delay interaction; QoE stable, VR most immersive [P46, P61].
  - Implications: interaction mode mediates delay's effect; results "should generalize" to games with moving-target selection (top-down shooters, FPS, MOBAs) [P51].
- Design decisions with stated justification:
  - Custom game rather than commercial game | commercial games are "black box", confounded by latency compensation, no experimental control | "the game is treated as a "black box" and the results are likely to be confounded by their latency compensation" [P4]
  - Web-browser implementation | same game on PC, tablet and VR | "By running in a Web browser, the same game can be played on a PC, tablet, or in VR." [P10]
  - Cursor/reticle on tablet instead of bare finger | equal comparison of pointing and selection | "to afford an equal comparison of pointing and selection across devices" [P9]
  - Measure base delay per device and equalize to 69 ms | accurate assessment of delays | "To provide for accurate assessment of the delays participants experienced in the study, the base system delay was measured on each device." [P18]
  - Pilot-determined difficulty levels | avoid frustration and triviality | "so as not to be too frustrating that users would quit" [P21]
  - 30 s round timeout | avoid fatigue and frustration | "To avoid fatigue and potential player frustration, each round is stopped after 30 seconds" [P20]
  - Single-item in-game MOS question instead of long questionnaire | short sessions, many conditions | "prohibitive for user studies measuring the effects of several parameters" [P23]
  - Collapse across target speed and size | focus on device x delay | "Adhering to the current study's focus on the interplay between device and delay, we collapsed the data" [P30]
  - MANOVA rather than separate ANOVAs | coupled DVs, more power | "limits the combined error and provides greater statistical power" [P32]
  - No post hoc for interaction; show graphs with 95% CIs | too many comparisons | "We opted not to run the numerous post hoc tests" [P33]
  - No inferential stats for device questionnaire | few scores | "we refrained from carrying out any statistical analysis beyond means and standard deviations" [P34]
- User study details:
  - IVs: device (PC mouse, tablet touch with cursor, VR controller; within); delay (69, 144, 219 ms total; within); target speed (0, 400, 500 px/s) and target size (50, 60, 70 px) as game-difficulty parameters (collapsed in analysis).
  - DVs: target selection time (s), number of clicks (performance); in-game QoE single-item MOS "How was the previous game session?" Bad/Poor/Fair/Good/Excellent (1-5); post-device questionnaire on interaction experience, ease of use, feeling of control, immersiveness (Likert 1 Low to 5 High).
  - Design: fully within; device order random; condition order shuffled each round; repeats shuffled. 81 conditions x 2 = 162 trials (168 rounds with 2 practice per device; text also says 56 rounds per device, 54 non-practice).
  - Counterbalancing: random device order and shuffled conditions (no formal Latin square mentioned).
  - N = 30 (19 male, 10 female, 1 other); mean age 20.7 (SD = 4.0); University email lists; raffle for $25 USD Amazon gift card plus course credit; gaming experience 3.6 (SD = 1.2).
  - Session length: "short period of time (e.g., 30 minutes)" is cited as the design target [P23]; no actual session length reported.
  - Hardware: Lenovo Ideapad 510 laptop with external mouse; Samsung Galaxy Tab S3; Oculus Go; full specs given in [P15]-[P17]; base delay measured with 250 fps camera.
  - Practice: 2 practice rounds per device. Exclusions: no participants excluded; 29 measurements (<1%) missing, 4 timed-out rounds set to 30 s.
  - IRB: "The procedure was approved by our university's Institute Review Board (IRB)." [P27]
- Analysis actually performed (order): data sets defined [P30]; data cleaning and SPSS [P31]; MANOVA (device, delay on time and clicks) with F, df, p, partial eta squared [P32, P35]; Tukey HSD post hoc (Table I) [P33, P36]; Fig. 2 main effects, Fig. 3 interaction with 95% CI [P36]; Friedman rank tests for in-game QoE (Table II, Fig. 4 boxplots) [P34, P42]; device questionnaire means and SDs (Table III) [P43]. Results are presented RQ by RQ in a summary after the numbers [P37-P41, P44].
- How claims are scoped, generalized and hedged: explicit scope paragraph in Discussion naming genres where results should generalize but "may not hold" for other actions [P51]; speculation flagged "we can only speculate" [P49]; non-significance at low delays explained by few measurements per condition [P59]; limitations in a dedicated section with a future-work sentence closing most paragraphs.

## 2. Section-by-section move map
### Abstract - purpose: one-paragraph summary, no numbers
[P1] context: games and devices evolve | template: {Computer games} have evolved alongside {technologies such as A, B, and C}.
[P1] affordances: devices have different interaction modes | template: The devices have different interaction modes with distinct affordances, including {X} and {Y}.
[P1] problem + gap: delay persists, interplay unknown | template: The negative impact of {delay} is well-documented, but less is known about how its effect may interplay with {Z}.
[P1] approach: this study applies a game with controlled levels | template: This study applies a {cross-platform game} with controlled levels of {delay}, where players ...
[P1] findings: findings highlight rank order and QoE stability | template: The findings highlight how {the effect} varies across devices ({worst on A compared to B and C, and best on C}) even while ...
### I Introduction (opening, no number in extract) - purpose: set context and state focus
[P2] context + problem + focus: devices, cloud streaming, delay | template: Despite its many benefits, {X} comes with the downside of {Y}, the consequences of which can be dire to {Z}.
[P2] aim sentence | template: This work targets the effects of {delay} on {game performance}, focusing on potential differences across {...}.
### I.A Delay and Games - purpose: prior work on delay in games
[P3] prior delay work: tens of ms are detrimental; compensation; FPS studies; VR gap; Slivar exception | template: Many of the studies that explore {topic} center on {commercial FPS games} [1], [2], [4], owing to their delay sensitivity.
[P4] limitation of commercial games and alternative approach | template: An alternative approach to {the study of X} is to avoid the complexity of {Y} and aim instead for {controlled and measurable actions}.
### I.B Target Selection - purpose: prior work with target-selection games
[P5] cited findings and mediators | template: Armed with the knowledge that {fact} [7], researchers have tested {effect} in games that involve {task}.
[P6] synthesis and gap | template: These studies on {topic} converge in their aim to understand how {X} can influence {Y}.
### I.C Multi-Device Studies - purpose: device-comparison prior work and build on it
[P7] MacKenzie study described | template: The device in use has implications for {X}, according to the findings of {Author} et al. [16].
[P8] mouse superiority may change under delay; Gutwin study | template: Yet, the majority of research on {topic} focuses on {X}, disregarding potential differences that may arise from {Y}.
[P9] positioning: what this work adds | template: Our work builds upon the previous work [10] by incorporating {VR} for a comparative study of {...}.
### I.D Motivation and Aim - purpose: state approach and RQs
[P10] approach in one paragraph: browser game, three devices | template: To investigate {X}, we developed a {cross-device game} that runs in a Web browser with explicit control of {delay}.
[P11] RQ lead-in | template: In line with our aim to {compare ...}, we posed three research questions:
[P12] RQs listed inline (R1, R2, R3) | template: R{n} How does {outcome} differ according to {factor}?
### II Methodology - purpose: describe the app and user study
[P13] overview | template: In order to study {X}, we created a {cross platform application} and conducted a user study.
### II.A Devices
[P14] devices overview | template: The study included three devices with distinct interaction modes: {A} with {input}, ...
[P15]-[P17] specs per device | template: The {device} was a {model} running {OS} with a {processor} @ {GHz}, with {RAM} of RAM.
[P18] base delay measurement and equalization | template: After 5 measurements for each device, the {A} had a local delay of {x} ms (SD = {y}), compared to ...
### II.B Target Selection Game
[P19] game aim, implementation, cross-platform consistency | template: The aim of the studied game is to {control X to select Y}, as illustrated in Figure 1.
[P20] how to play, scoring, timeout | template: To play the game, the participant {controls ...} and attempts to {select ...}.
[P21] difficulty parameters and pilot | template: The difficulty of the game is determined by {A, B, and C}, with levels established through pilot studies.
[P22] list of levels | template: - {n} {factor}: {levels}
### II.C Quality of Experience (QoE)
[P23] in-game MOS single-item; justification vs long questionnaires | template: We should note that there are more comprehensive evaluations of {X} that can be ascertained with {longer questionnaires} [19].
[P24] device questionnaire items | template: Participants also completed a {QoE questionnaire} for each device, addressing {items} on a Likert scale ranging from 1 (Low) to 5 (High).
### II.D Procedure
[P25] arrival, briefing, consent, demographics | template: Participants were invited to our dedicated, on-campus computer lab at a scheduled time.
[P26] order and randomization | template: Participants played the game on the three devices in a random order, ...
[P27] IRB | template: The procedure was approved by our university's Institute Review Board (IRB).
### II.E Participants
[P28] recruitment, demographics, incentives, experience | template: We recruited {N} participants through {channel}, comprising predominantly {group} of average age {x} years (SD = {y}).
[P29] device-use list | template: - {Activity}: {x} hours per week (SD = {y})
### III Results
[P30] data sets and collapse | template: To address our research questions on {X}, we collated the data into three data sets.
### III.A Analysis
[P31] data counts and cleaning | template: The performance data comprised {n} measurements of {X}. {n} measurements ({<1%}) were missing due to technical issues.
[P32] MANOVA rationale and glossary of statistics | template: We first analyzed the effects of the independent variables, {A} and {B}, on the dependent variables, {C} and {D}, with a {test}.
[P33] Tukey HSD rationale | template: Since the {test} does not identify {X}, we followed up significant effects with {post hoc}.
[P34] Friedman for QoE, no stats for questionnaire | template: We applied the Friedman rank test to analyze differences between {X}, yielding ...
### III.B Performance
[P35] MANOVA main effects (text truncated in extraction) | template: The MANOVA revealed significant main effects for both {A} (F(4, 9500) = 37.89, p<.001, ...
[P36] Table I/Fig. 2/Fig. 3 reading | template: Results from the {post hoc tests} following up the two main effects are summarized in Table I, ...
[P37]-[P38] RQ1 answer on delay | template: The results revealed significant effects of {X} only for the highest level.
[P39]-[P40] RQ2 answer on device | template: Our findings showed that participants' performances were significantly worse on {A} than on {B}, ...
[P41] interaction interpretation | template: The significant interaction between {A} and {B} suggests that the effect of {B} on {Y} is mediated by {A}.
### III.C Quality of Experience
[P42] Friedman results, Table II, Fig. 4 | template: The results from the Friedman rank tests, outlined in Table II, revealed significant effects for both independent variables.
[P43] Table III questionnaire | template: The results from the QoE questionnaire for each device are presented in Table III.
[P44] RQ3 answer | template: R3. How does QoE vary across delays and devices? QoE does not vary much across ...
### IV Discussion
[P45] restate motivation | template: The presented study was motivated by {X}, and the related consequences of {Y}.
[P46] summary of findings; laptop screen caveat | template: Our results revealed {X} – with the latter yielding the best results.
[P47] RQ transition | template: In line with our aim, we defined three research questions centered on ... We address the implications of the findings for each separately.
[P48] RQ1 discussion: comparison to earlier work | template: It is difficult to compare this level to that of earlier studies since ...
[P49] RQ2 discussion: tablet best, contradict earlier work, speculation | template: However, this finding does go against earlier studies that have found {X}.
[P50] RQ3 discussion: QoE small differences | template: The differences were found to be statistically significant, ... but the effects are small enough to be negligible.
[P51] scope/generalization of task | template: Our results should generalize to games with these, and similar, actions, but may not hold for {other}.
### V Limitations and Future Work
[P52] lead-in | template: There are several ways in which our study can be expanded to provide for more general application.
[P53]-[P59] one limitation per paragraph (delay type, target motion, tracking, multiplayer, delay measurement samples, participant experience, non-significance at low delays); future work sentence in P53, P54, P55 | template: Future work {can/could} {expand/elaborate on} {X}.
### VI Conclusion
[P60] context and gap | template: Unfortunately, delay can degrade performance and subjective experience during gameplay on any device, and there is still a lack of knowledge on ...
[P61] what was done and found | template: In our user study, we ran a controlled experiment where {N} participants played over {n} rounds on ...

## 3. Signature phrasing (verbatim)
Section openers
- [P2] "Computer games are a popular form of entertainment that has evolved together with consumer technology."
- [P13] "In order to study game player performance for target selection with delay and different devices, we created a cross platform application and conducted a user study."
- [P30] "To address our research questions on player performance and user experience across delay and device, we collated the data into three data sets."
- [P45] "The presented study was motivated by the pervasiveness of system and network delays"
- [P52] "There are several ways in which our study can be expanded to provide for more general application."
- [P60] "Game players have a variety of devices to choose from, from the traditional PC to the handheld tablet"
Paragraph openers
- [P3] "Real-time games require players to make numerous time-sensitive actions, such as aiming for a moving target"
- [P5] "Armed with the knowledge that both size and distance affect the difficulty of moving a pointer to a target area [7]"
- [P7] "The device in use has implications for how accurately a task can be performed, according to the findings of Mackenzie et al. [16]."
- [P25] "Participants were invited to our dedicated, on-campus computer lab at a scheduled time."
- [P28] "We recruited 30 participants through University email lists"
Transitions
- [P4] "An alternative approach to the study of in-game delay is to avoid the complexity of commercial games"
- [P8] "Yet, the majority of research on game delay focuses on mouse interactions on a PC"
- [P36] "Nevertheless, as seen in Figure 2, both measures show better performance for a tablet compared to a PC"
- [P43] "With that said, the means are slightly lower for a PC than for a tablet or VR"
- [P43] "Conversely, the difference between VR and the other two devices is quite distinct for immersiveness"
- [P48] "Yet our results show that performance decreased gradually with higher delay"
Introducing figures/tables
- [P19] "as illustrated in Figure 1"
- [P36] "Results from the Tukey's HSD post hoc tests following up the two main effects are summarized in Table I"
- [P36] "Figure 3 illustrates how selecting the target requires more time and clicks on a PC"
- [P42] "The results from the Friedman rank tests, outlined in Table II, revealed significant effects for both independent variables."
- [P43] "The results from the QoE questionnaire for each device are presented in Table III."
Reporting results and numbers
- [P38] "The results revealed significant effects of delay only for the highest level."
- [P40] "On average, participants spent more than 1.5 seconds longer to select the target on a PC than on a tablet."
- [P42] "However, the means and medians plotted in Figure 4 demonstrate that the differences are small."
- [P44] "QoE does not vary much across delay levels or devices."
- [P46] "QoE remained fairly stable across all conditions"
Statistical reporting
- [P35] "significant main effects for both device (F(4, 9500) = 37.89, p<.001"
- [P18] "the PC had a local delay of 69.0 ms (SD = 11.8), compared to the tablet at 31.4 (SD = 10.8)"
- [P32] "The reported MANOVA statistics include the F-value, which represents a ratio of variance attributed to the manipulated independent variables"
- [P33] "Tukey's Honest Significant Difference (HSD) post hoc tests that controls for multiple comparisons"
- [P33] "which is presented as the difference between their means (∆)"
- [P28] "average age 20.7 years (SD = 4.0)"
Describing the game/system
- [P19] "The aim of the studied game is to control a wedge-shaped reticle to select a circular target bouncing around in an enclosed space"
- [P19] "The target moves according to kinematic physics, bouncing off the sides of the screen/window"
- [P20] "To play the game, the participant controls and moves the reticle with the input device"
- [P21] "The difficulty of the game is determined by the target speed, target size, and delay, with levels established through pilot studies."
Describing procedure/participants/hardware
- [P15] "The PC was a Lenovo Ideapad 510 running Windows 10 with a dual-core Intel i7 processor @ 2.5 GHz"
- [P26] "Participants played the game on the three devices in a random order"
- [P28] "All participants were eligible for a raffle to win a $25 USD Amazon gift card upon completion of the study"
- [P31] "Twenty-nine (29) measurements (less than 1%) were missing due to technical issues (no systematic bias, just random)"
- [P23] "players chose from 5 options: Bad, Poor, Fair, Good or Excellent"
Citing prior work
- [P3] "One prominent exception is a study by Slivar et al. [6] where they investigated user experiences while playing two-person commercial games in VR."
- [P8] "In line with most delay research, their results demonstrated a negative impact of delay on both performance and player experience."
- [P9] "Following their example, the starting point for the current investigation of interaction modes and in-game delay is earlier works"
- [P48] "which is in line with related studies [9], [10], [11]"
Hedging/limiting
- [P41] "The significant interaction between device and delay suggests that the effect of delay on performance is mediated by the device's input mode."
- [P49] "we can only speculate that the reason for our contrasting findings may be related to an interaction"
- [P36] "the findings indicating that target selection time may be a more sensitive measure of performance than clicks"
- [P46] "may be at least partially responsible for the relatively poor PC performance"
Limitations
- [P53] "traditional network games often experience network delay differently"
- [P57] "Our local delay measurements only used 5 samples on each device due to the difficulty of the high speed camera approach."
- [P58] "Hence, the findings may be different for population groups that are more experienced with VR and/or tablets."
- [P59] "differences at low delays may be dominated by noise from the other controlled variables"
Future work
- [P53] "Future work can expand the type of delays tested with different latency compensation techniques."
- [P54] "Future work could elaborate on the game parameters, such as target selection motion [9]"
- [P55] "additional studies could try out other game-related tasks"
Conclusion closers
- [P61] "Although the subjective experience remained more or less the same across all conditions, VR did stand out as the most immersive device."
- [P61] "Analyses of the results uncovered significant effects of delay and device on player performance"
Abstract sentences
- [P1] "The negative impact of delay is well-documented, but less is known about how its effect may interplay with a device's interaction mode."
- [P1] "This study applies a cross-platform game with controlled levels of delay, where players use different interaction modes to select moving targets."

## 4. Figures and tables
- Fig. 1 | II.B | screenshot of game (wedge reticle, circular target, Time and Rounds left) | n/a | sentence, final period; explains on-screen labels | "as illustrated in Figure 1" | after first reference (column, page 3)
- Table I | III.B | Tukey HSD table: mean differences (Δ) and p between levels, for time and clicks | rows level pairs | fragment-plus-clause, final period: "Tukey's HSD post hoc tests for target selection time and clicks required to select the target, with mean differences between variable levels (∆) and statistical significance (p)." | "summarized in Table I" | after first reference (page 5)
- Table II | III.C | Friedman rank test table (mean rank sums, chi-square, p) for device and delay | | "Friedman rank tests for QoE scores, ranging from 1 (Bad) to 5 (Excellent)." fragment with final period | "outlined in Table II" | after
- Table III | III.C | mean (SD) of four questionnaire items per device | | "Summary of participants' QoE across devices, ranging from 1 (Low) to 5 (High). Mean values are shown with standard deviations in parentheses." | "are presented in Table III" | after
- Fig. 2 | III.B | line/bar chart with dual y-axes (time left, clicks right) for the two main effects | | sentence-like fragment "Average target selection time (left y-axis) and number of clicks ... for both main effects. Error bars represent 95% confidence intervals." final period | "as seen in Figure 2" | after (full width, page 6)
- Fig. 3 | III.B | two panels (a) Time: Device x Delay, (b) Clicks: Device x Delay; line chart; x = delay (69, 144, 219 ms), y = mean selection time or clicks, colour = device (PC blue, Tablet green, VR purple), 95% CI error bars | | "Average target selection time and number of clicks to select target for two-way interaction between device and delay. Error bars represent 95% confidence intervals." | "Figure 3 illustrates how selecting the target requires more time and clicks" | after
- Fig. 4 | III.C | boxplots with mean (red dot) and median (purple bar), panels (a) Device (b) Delay; y = QoE 1-5 | | "Boxplots with mean (red dot) and median (purple bar) QoE scores on a Likert scale ranging from 1 (Bad) to 5 (Excellent). The boxes cover ..." | "plotted in Figure 4" | after
- Captions use "TABLE I:" roman numerals above tables (IEEE style) and "Fig. 1:" below figures; sub-panel captions "(a) Time: Device×Delay".

## 5. Numbers, units and statistics conventions
- Units: spaced "69 ms", "250 frames per second", "1000 DPI", "2.5 GHz", "20 GB", "15.6"", "60 Hz"; "milliseconds" spelled out sometimes: "base delay ... 69 milliseconds"; "pixels/s" and "pixels (diameter)"; "30 seconds" / "1.5 seconds" in prose.
- Means: "20.7 years (SD = 4.0)", "(SD = 11.8)"; pattern "{M} (SD = {x})", with spaces around "=". Lists use "x hours per week (SD = 10.3)".
- Resolution written "1920x1080 pixels @ 60 Hz" (no spaces around x).
- Test reporting: "F(4, 9500) = 37.89, p<.001, η2 p" (extract truncated); df in parentheses with comma space; p written as "p<.001" without leading zero; effect size η2 p (partial eta squared).
- Post hoc: differences presented as "(∆)"; CIs described as "95 % confidence intervals" in text and "95% confidence intervals" in captions.
- Headline N: "We recruited 30 participants" (numerals); "Twenty-nine (29) measurements (less than 1%)" at sentence start (word plus numeral).
- Significance wording: "significant main effects", "significant only for the highest level", "statistically significant", "nonsignificant effects"; effects "small enough to be negligible".
- Scales spelled "from 1 (Low) to 5 (High)" and "from 1 (Bad) to 5 (Excellent)".
- Delay levels: "69, 144, 219 ms" with "(0 added delay)" and "(75 ms of added delay)" parentheticals.

## 6. Notable absences (things this paper never does)
- No numbered contribution list; no roadmap sentence at the end of the introduction.
- No separate Related Work section; prior work sits in introduction subsections A-C.
- No explicit hypotheses; only three RQs.
- No numeric results in the abstract.
- No Cohen's d or Bonferroni; effect size only as partial eta squared in the MANOVA.
- No participant-level qualitative comments or open-ended responses.
- No formal Latin square, no stated session duration, no exclusions of participants.
- No in-text mean values for the main time/clicks results beyond a single "more than 1.5 seconds" (values live in figures and tables).
- No acknowledgments or ethics beyond a one-line IRB sentence in the extract.
- Does not use "Thus"/"Therefore" heavily; few "we found" claims in results (uses "The results revealed", "Our findings showed").

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a general sentence on technology evolution, then a "well-documented, but less is known" gap sentence, then "This study applies ..."; no numbers in the abstract.
2. Use roman-numeral headings (I INTRODUCTION ... VI CONCLUSION) with lettered subsections (A, B, C) inside Introduction, Methodology and Results.
3. Put prior work in Introduction subsections ("Delay and Games", "Target Selection", "Multi-Device Studies") in present-tense summaries of cited studies, with bracketed numeric citations [10], [11].
4. End the introduction with "Motivation and Aim", an approach paragraph, "we posed three research questions:" and R1-R3 as full questions.
5. Describe each device in its own paragraph with exact model, OS, processor "@ GHz", RAM, screen size and resolution "@ 60 Hz".
6. Write the game and procedure in present tense for the system ("The target moves ...") and past tense for the study ("Participants were invited ...").
7. Justify each design choice in the same paragraph with "so as not to", "in order to", or "To avoid ...".
8. Explain each statistical test in a methods paragraph before results: why chosen, what it yields ("The HSD yields a p-value ...").
9. Report statistics as "F(df1, df2) = value, p<.001, η2 p" and descriptives as "20.7 years (SD = 4.0)".
10. Refer to figures with "as seen in Figure 2" or "Figure 3 illustrates how ..." and let prose describe pattern direction, with numbers kept in tables and figures.
11. Answer each RQ in its own block restating the question, then in the Discussion restate it again and compare to earlier work with "which is in line with related studies [9], [10], [11]".
12. In Limitations, give one limitation per paragraph and close with "Future work can/could ..."; Conclusion has two paragraphs (gap, then study and findings) ending on the most striking secondary finding.
