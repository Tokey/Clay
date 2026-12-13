# Framing for the 3D target selection with latency study

Source: facts.md only. Missing facts are marked [FACT: ...].

## 1. Study type (module 01, Section 1)

Primary type: U-NET, a user study on a system condition. Secondary types: MODEL (an exponential CDF model of first-hit elapsed time fitted per total latency, plus linear fits on condition means) and a small measurement check (base local latency by 1000 f/s camera, 22 ms, SD 5 ms). The latency compensation techniques (self-prediction and time warp) are also implemented system work, but the taxonomy has no code for that, so they stay inside the Methodology as a subsection.

Why, following the Section 1.2 questions in order:
- Q1: people play and are scored and rate, so the primary type is a user study.
- Q2: the manipulated factors are local latency, network latency and latency compensation, all delay conditions, so U-NET and not U-FPS. Frame rate is not manipulated (engine update rate 50 Hz is held).
- Q3: the game is a custom instrument that isolates one action; the paper's point is the effect on that action, not releasing the game or data. [FACT: whether the game or data are released.] So not TEST.
- Q4 to Q8: no booth demo, no measurement-only study, no earlier paper to extend [FACT: whether an earlier conference version exists], no thesis. MODEL is secondary because the facts report a fitted equation, not only a model-free comparison.

Voice and venue: the facts come from a lab paper, so the advisor-led variant may apply. [FACT: venue, page limit and whether the paper is advisor-led.] Until stated, student defaults apply except where the facts show the lab's design (random shuffle, one custom game).

Page-limit check (checklist item 2): [FACT: page limit]; the content size (4 condition sets, 8 or more figures) fits a full paper.

## 2. The question the paper asks

The paper asks how much local latency, network latency, latency compensation and target motion change a player's first and second hits on a moving 3D target, and how far the two compensation techniques, self-prediction and time warp, win back the performance and quality of experience that network latency takes away. Goal sentence for the Introduction (module 01, Section 2.1 step 4, no numbered questions): "This paper presents a 39-person user study that evaluates the effect of local latency, network latency and latency compensation on 3D target selection in a first-person shooter-type game." The Results order then carries the sub-questions: whether performance degrades with total latency when no compensation is used; whether each technique, alone and together, mitigates network latency; whether compensation helps when local latency is also high; whether target motion changes the effect; whether elapsed time can be modeled as a function of total latency.

## 3. Motivation chain

Phenomenon, mechanism, gap, question, stakes (module 01, Section 2.1 and 4.12 skeleton):

1. Broad context: players of first-person shooters and other online games aim at moving targets, and target selection (shooting) is a fundamental action in many genres. [CITE: target selection in games, genres]
2. Phenomenon: delay between a player's input and the screen showing the result makes aiming slower and less accurate and lowers the player's rating of the game.
3. Mechanism: delay has two sources. Local latency comes from input device, game and display. Network latency comes from the client-server round trip, because in an authoritative server architecture the input goes to the server and the client renders the server's state. This is the mechanism figure (client-server timeline) and it decides the two latency variables.
4. Existing fix and its cost: latency compensation. Self-prediction lets the client predict its own orientation changes; time warp lets a shot be resolved against the game state at the time it was fired. Both address network latency and neither addresses local latency. [CITE: compensation techniques in commercial games] [FACT: what prior work measured about compensation on target selection]
5. Gap: the facts name only that prior lab work showed local and network latency have an equivalent effect when there is no compensation. [FACT: the gap sentence; which prior studies measured compensation, local latency and target motion, and what is missing: variable, action, range or comparison.] The likely form, to confirm from the project, is a missing comparison: compensation techniques alone and together, under both latency sources, with target motion controlled.
6. This study: a custom game that isolates 3D target selection, with a 39-person within-subjects study over four condition sets, and a model of the elapsed-time distribution. Stakes: players (what latency costs and which settings help), game developers (whether to implement self-prediction, time warp or both), and system developers such as cloud game platforms. [FACT: stated audiences of the paper]

## 4. Contributions

Prose, no bullet list (hard rule 7). The paper contributes a user study of 39 participants who each played 69 rounds of a purpose-built 3D target selection game, with local latency, network latency, compensation and target motion varied in four condition sets. It quantifies the linear cost of total latency on first-hit elapsed time and accuracy (an extra 100 ms lowers first-hit accuracy by about 13%) and shows that self-prediction and time warp each mitigate about the same amount of the effect of network latency, while using both nearly removes it. It shows that compensation does not remove the cost of local latency, and that a stationary target takes about half the time and gets about twice the accuracy of a moving target while jumping does not significantly degrade shooting performance. It adds an exponential CDF model of first-hit elapsed time with total latency (average R² 0.98). Numbers in the final text come from results.json, not from this plan.

## 5. Variables

Independent variables:

| Variable | Levels | Reason for the level set |
|---|---|---|
| Local latency (total) | 25, 50, 75, 100 ms (base 22 ms measured, plus 3, 28, 53 or 78 ms with EvLag) | [FACT: reason] |
| Network latency (round trip, split equally uplink and downlink) | 0, 50, 100, 150 ms | [FACT: reason] |
| Latency compensation | none, time warp, self-prediction, both | the two techniques implemented in the game |
| Opponent motion | stationary, normal without jumping, normal | stationary and no-jump isolate how much movement matters |

Baseline levels: 25 ms local, 0 ms network, no compensation, normal motion (the 5 baseline rounds). Derived factor for the no-compensation analysis: total latency = local + network, levels 25, 50, 75, 100, 125, 175, 200 ms.

Dependent variables:

| Variable | Unit or scale |
|---|---|
| Elapsed time to first hit, and to second hit | s, from bot spawn |
| Accuracy, first hit and second hit | percent of shots that hit |
| QoE rating | 5-point item, "Rate the quality of the previous game round", Excellent, Good, Fair, Poor, Bad (scored 1 to 5; [FACT: which end is 5, assumed Excellent = 5]) |
| Reaction time (covariate) | ms, 10 trials averaged (about 200 ms) |
| Demographics | time spent playing games, self-rated game expertise [FACT: scales] |

Validation measures (system): base local latency 22 ms (SD 5 ms), 10 camera measurements.
No acceptability Yes/No item was collected, so no threshold-by-bin analysis is planned.

## 6. Design

- Within-subjects: all 39 participants played all conditions. State the word in Methods (module 01, Section 4.3).
- Conditions, not fully crossed: A) local latency only, 3 conditions; B) network latency 50, 100, 150 ms x 4 compensation settings at 25 ms local, 12 conditions; C) compensation with 100 ms local and 100 ms network, 3 conditions (time warp, self-prediction, both); D) target motion at 100 ms local and 100 ms network, no compensation, 3 conditions. The non-crossed design needs a design table (Table 1).
- Rounds and repetitions: each of the 21 conditions 3 times = 63 rounds, plus 5 baseline rounds spread uniformly through the session (no added latency, no compensation, normal motion), plus 1 practice round (no added latency, not analyzed) = 69 rounds. Round ends at a kill or 40 s.
- Order: random shuffle of rounds (advisor pattern; no Latin square in the facts). [FACT: whether the shuffle was per participant; whether baseline and practice positions were fixed.]
- Practice: 1 round, no added latency, not analyzed. The student default is 2 practice rounds at the two extremes; the facts give 1 at no latency. [FACT: instruction content]
- Rest rule: session is about 1 hour, over the 15 minute threshold. [FACT: rest breaks]
- Held constant: custom Unity game, one square room 36 m by 36 m with no cover, fixed player position in a corner (rotation only), pistol with unlimited ammunition at 1 shot per 250 ms, 2 hits to kill, engine update rate 50 Hz, same two Alienware PCs on a LAN, same 240 Hz monitor and mouse, one on-campus lab, proctor present. [FACT: VSync state, headphones and sound, game and Unity version, display settings, whether players could change settings.]
- Manipulation validation: base local latency by 1000 f/s camera (22 ms, SD 5 ms, 10 trials), five-round baseline for consistency and fatigue. [FACT: any check of netem delay, EvLag added delay or compensation behavior; results of the baseline-round check.]
- Pilot: [FACT: whether a pilot ran]. None is claimed.
- N and unit of analysis: N = 39. Observations: 39 x 63 analyzed rounds plus baseline rounds if included. [FACT: unit of analysis, number of observations, whether means are per participant or per round, exclusions.]
- Participants: recruited by university email lists after an FPS-familiarity screener; IRB approved; consent; $25 Amazon raffle and course credit for many. [FACT: age, gender counts, skill distribution, number of screened-out people.]
- Hardware: server and client Alienware, Intel i7-4790K at 4 GHz, 16 GB, Intel HD 4600, Ubuntu 20.04 (kernel 5.4), LAN; 25 inch Lenovo Legion 1920x1080 240 Hz FreeSync 1 ms; Logitech G502 12k DPI 1000 Hz; tools EvLag and tc/netem.

## 7. Analysis plan

Order (module 01, Section 2.1 step 8 and checklist item 21): manipulation check, demographics, then each DV, then grouping variables, then model.

1. Manipulation check and demographics: camera latency mean and SD; participants' age, gender, game time, expertise, reaction time. Descriptives, table.
2. Condition set A plus the no-compensation part of B and D at total latency 25 to 200 ms: means of first-hit and second-hit elapsed time and accuracy with 95% CI per total latency; linear fits on condition means with R² and p (reported: accuracy first hit R² 0.92, p = 0.001; second hit R² 0.87, p = 0.002); percent change in accuracy per extra 100 ms. Second-hit analysis stops here because second-hit time depends on the 250 ms firing rate.
3. QoE: mean rating with 95% CI per total latency; correlation of QoE with first-hit elapsed time (R = -0.32).
4. Set B, network latency x compensation: means with 95% CI for elapsed time, accuracy and QoE per network latency and technique; linear fit per technique on condition means (R², p) for elapsed time, accuracy and QoE.
5. Sets B and C, local latency interaction with compensation: 25 vs 100 ms local at 100 ms network, per technique, for elapsed time, accuracy and QoE (p values reported). [FACT: which test produced these p values, one-way ANOVA, t test, Welch or other; the correction for multiple tests; effect sizes.]
6. Set D, target motion: means with 95% CI per motion type; test for stationary vs moving and for jumping vs no jumping. [FACT: test used.]
7. Grouping variable: skill versus first-hit time and QoE per participant (data available). [FACT: how skill groups were formed.]
8. Model: exponential CDF of first-hit elapsed time T with total latency L and constants a, b, c fitted per latency; report average R² and RMSE (0.98, 0.041), parameters per latency in a table. [FACT: the equation; whether fits are per latency or global.]
9. Baseline-round consistency and fatigue check across the session. [FACT: result.]

Every comparison (the percent changes, "about half", "about twice", 13%, 8%) must be a results.json entry produced by code (hard rule 2).

## 8. Figure and table plan

Ordered by where each is first cited. Chart conventions: x with units, y with units, 95% CI on means, origin at zero for elapsed time and accuracy.

1. Figure 1, game screenshot (image with HUD, health bar, reticle, bot near and far), Methodology, Game. Point: the player's view of the bot at 1.6 cm² to 2105 cm² on screen.
2. Figure 2, client-server timeline (diagram), Methodology, Latency compensation subsection (or Introduction if it carries the mechanism). Series: no compensation, self-prediction, time warp. Point: where local and network latency enter and what each technique changes.
3. Table 1, design table (table: condition sets A to D by local latency, network latency, compensation, motion, number of conditions), Methodology, Conditions. Point: the design is not fully crossed and which levels belong to which set.
4. Table 2, hardware and tools (table), Methodology, Testbed. Point: all equipment and software versions in one place.
5. Table 3, participants (table: N, age, gender, game time, expertise, reaction time), Methodology, Participants. [FACT: values]
6. Figure 3, first-hit elapsed time versus total latency (line plot with linear fit, x total latency in ms 25 to 200, y elapsed time in s, one line or panel set per DV is not needed here), Results, Latency without compensation. Point: elapsed time rises linearly with total latency.
7. Figure 4, first-hit and second-hit accuracy versus total latency (line plot with linear fit and 95% CI, x total latency in ms, y accuracy in percent, two series first and second hit), Results, Latency without compensation. Point: accuracy falls linearly, by about 13% (first) and 8% (second) per extra 100 ms.
8. Table 4, linear fit summary (table: DV, series, R², p, slope), Results, Latency without compensation and Compensation. Point: fit quality of every line at a glance, including the one that vanishes with both techniques.
9. Figure 5, QoE versus total latency (line plot, x total latency, y mean QoE 1 to 5 with 95% CI), Results, Quality of experience; with a text mention of R = -0.32 between QoE and first-hit time. Point: QoE falls with latency but only weakly tracks elapsed time.
10. Figure 6, elapsed time versus network latency by compensation (line plot, x network latency 0 to 150 ms, y first-hit elapsed time in s, four series none, self-prediction, time warp, both, 95% CI), Results, Compensation. Point: each technique alone helps about equally; both nearly flatten the line.
11. Figure 7, accuracy versus network latency by compensation (same layout, y accuracy in percent), Results, Compensation. Point: accuracy follows the elapsed-time pattern.
12. Figure 8, QoE versus network latency by compensation (same layout, y QoE), Results, Compensation. Point: QoE with both techniques shows no trend (R² 0.25, p = 0.67).
13. Figure 9, effect of high local latency under compensation (grouped bars or two-panel plot, x compensation setting, y elapsed time in s, series 25 ms and 100 ms local, 95% CI; panels for elapsed time, accuracy, QoE), Results, Local latency with compensation. Point: compensation does not remove the cost of local latency.
14. Figure 10, target motion (bars, x motion type stationary, no jumping, normal, y elapsed time in s and accuracy in percent as two panels, 95% CI), Results, Target motion. Point: stationary takes about half the time; jumping adds little.
15. Figure 11, first-hit elapsed-time CDFs with model fits (CDF plot, x elapsed time in s, y cumulative fraction, series one curve per total latency, model as dashed lines), Results, Model. Point: the distribution shifts with latency and the exponential CDF fits.
16. Table 5, model parameters a, b, c per latency with R² and RMSE (table), Results, Model. Point: constants for reuse.
17. Figure 12 (optional), per-participant skill versus first-hit time and QoE (scatter, x self-rated expertise or skill group, y first-hit time and QoE, two panels), Results, Skill. [FACT: skill measure] Point: whether skill changes the latency effect.

Figure total 12 and tables 5, inside the student and advisor medians (13 and 4; 12 and 4). Baseline-round consistency check goes in the text unless the project wants a figure.

## 9. Design-rationale sentences

Each uses a form from module 01, Section 5.1 and only a reason that the facts give.

1. Form A (purpose clause): "Five baseline rounds with no added latency were spread uniformly through each session to check consistency and fatigue."
2. Form C (prior-work anchor): "The bot's changes of direction and jumps follow movement patterns extracted from player data in an earlier CS:GO user study by our lab."
3. Form D (isolation): "The player stayed at a fixed position in a square room without cover and could rotate but not move, so that target selection is the only action under test."
4. Form B (because-clause): "In the analysis without compensation, local and network latency were combined into total latency because prior work from our lab showed that they have an equivalent effect when there is no compensation."
5. Form A: "The client computed the outcome of each shot and notified the server, since a proctor was present and rules out cheating."
6. Rejected alternative: "We did not analyze second-hit elapsed time beyond its relationship to latency because it also depends on the 250 ms firing rate, so the remaining analysis uses the first hit only."

Decisions with no reason in the facts, to be written bare or filled from the project: the four level sets of local and network latency [FACT: reason], 3 repetitions per condition [FACT: reason], 40 s round limit [FACT: reason], random shuffle order [FACT: reason], 1 practice round [FACT: reason].
