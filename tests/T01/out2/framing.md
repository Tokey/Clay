# Framing for T01: 3D target selection with local latency, network latency and latency compensation

## 1. Study type (module 01, Section 1)

Primary type: U-NET, a user study on a network or system condition. Q1 of Section 1.2 is yes (people play and then rate and are scored). Q2 is yes for delay: the manipulated factors are local latency, network latency and two latency compensation techniques (compensation is the "second factor" that counters delay, as Section 1.1 describes for U-NET). The frame rate question (U-FPS) does not apply because frame rate is not manipulated.

Secondary types, which decide the short subsections added:
- MODEL: an exponential CDF model of first-hit elapsed time with total latency (Section 3.6, student-light form, but the facts give a fitted equation, so a model subsection is kept).
- A small instrumentation check: the base local latency measured by high-speed camera (Section 4.9).
- System work: the purpose-built Unity game with two compensation techniques (kept short; the facts describe it as a custom isolating game, Section 3.1 step 2).

Why: people play a custom game at several delay levels, the factor is delay, and the paper's spine is performance and QoE against latency. The design is partly crossed (four condition families), so the figure plan has one figure per family (Section 4.11, U-NET row). Voice default: student. The facts come from a lab paper, so an advisor-led plan is possible [FACT: whether the paper is student-led or advisor-led]. This plan follows the student default except where the facts fix the choice (order of conditions is a random shuffle, which is the advisor form, because that is what was done).

## 2. The question the paper asks

One goal sentence, no numbered research questions. Proposed: "This paper presents a user study of how local latency, network latency, latency compensation and target motion affect first-person target selection, measured as elapsed time, accuracy and quality of experience." Sub-questions are shown by the order of the Results: how performance and QoE fall with added latency when nothing compensates; how much self-prediction and time warp, alone and together, win back when network latency is added; how much compensation helps when local latency is also high; whether target motion changes the picture; and whether one equation describes the distribution of elapsed times across latency.

## 3. Motivation chain

1. Phenomenon: latency between a player's input and the screen response makes aiming at a moving target slower and less accurate. [CITE: prior work showing latency lowers shooting performance and QoE in games]
2. Mechanism: in a client-server game with an authoritative server, input goes to the server and the client renders the server's state, so network latency sits between a click and its visible effect; local latency (input device, engine, display) adds to it. Self-prediction and time warp are designed to hide part of the network delay. This is the figure-1 mechanism (client-server timeline) [FACT: timeline or architecture figure content].
3. Context claim: online first-person games have large player bases and latency arises in homes and networks [CITE: popularity of online shooters; typical network latency ranges]. No source in the facts.
4. What is known: delay hurts selection, and techniques exist to mask network delay [CITE: prior studies of delay and target selection; CITE: latency compensation techniques]. Local and network latency have an equivalent effect when nothing compensates [CITE: earlier study by the same lab; the facts say "prior lab work showed" this, but give no reference].
5. Gap: [FACT: gap: what prior work has not measured]. Candidate forms the facts support, to be confirmed by the authors: a missing comparison (self-prediction, time warp and both, at the same latency, in one 3D selection task), a missing combination (compensation when local latency is also high, since compensation does not act on local latency), and a missing action detail (target motion, jumping). The facts do not say which of these prior work lacks, so none is asserted.
6. Study: a custom game that isolates 3D target selection, played by 39 people at local latency 25 to 100 ms, network latency 0 to 150 ms, four compensation settings and three motion levels; results are one linear trend per condition family plus a model of the elapsed-time distribution.

Stakes (two audiences, module 01 checklist item 6): players and game developers who must decide how much latency to tolerate, and system developers who build compensation techniques and cloud or networked game platforms [CITE or FACT: who the stakeholders are].

## 4. Contributions, in prose

The paper reports a 39-participant within-subjects study in which latency was added locally and on the network, with and without two compensation techniques, in a custom 3D target selection game. It shows that, without compensation, elapsed time and accuracy fall linearly with total latency (accuracy about 13% lower per extra 100 ms for the first hit and about 8% for the second hit). It shows that self-prediction and time warp each mitigate about the same amount of network latency and that both together nearly remove its effect on elapsed time, accuracy and QoE, while compensation does not remove the cost of high local latency. It shows that a stationary target takes about half the elapsed time of a moving one and that jumping does not significantly degrade performance. It also gives an exponential model of the elapsed-time distribution with an average R^2 of 0.98, and the game and the study design for reuse [FACT: whether the game or data are released and where]. All numbers in this paragraph are to be taken from results.json; they are copied here from facts.md only to plan the paragraph.

## 5. Variables

Independent variables (module 01, Section 4.1; baseline levels included):

| IV | Levels | Reason for the level set |
|---|---|---|
| Local latency | total 25, 50, 75, 100 ms (base 22 ms measured plus 0, 3, 28, 53 or 78 ms... see note) | [FACT: why these levels] |
| Network latency (round trip, split equally on uplink and downlink) | 0, 50, 100, 150 ms | [FACT: why these levels] |
| Latency compensation | none, time warp, self-prediction, both | the techniques that exist in the game |
| Opponent motion | stationary, normal without jumping, normal | isolates the effect of target motion |

Note on local latency levels: the facts say the base is 22 ms and EvLag adds +3, +28, +53 or +78 ms, giving totals 25, 50, 75, 100 ms. The levels are reported as totals; the added amounts go in the levels table. The 25 ms level is the baseline (no added network latency, no compensation, normal motion).

Derived factor: total latency (local plus network) for the no-compensation conditions: 25, 50, 75, 100, 125, 175, 200 ms.

Dependent variables:
- Elapsed time to the first hit (s), from the bot spawning. Primary performance measure.
- Elapsed time to the second hit (s). Reported once; later analysis uses the first hit only because the 250 ms firing rate also sets the second-hit time.
- Accuracy (% of shots that hit), for the first and second hit. Lower-level measure. [FACT: formula for first-hit accuracy, i.e. which shots count]
- QoE rating, 1 to 5: "Rate the quality of the previous game round" (Excellent 5, Good 4, Fair 3, Poor 2, Bad 1) [FACT: numeric coding of the labels, assumed 5 to 1], asked after every round.
- Reaction time (ms), a covariate measured once per participant (about 200 ms on average).
- No acceptability Yes/No item was collected, so no threshold analysis is planned.

## 6. Design

- Within-subjects: every participant played every condition. Stated in the Methods in those words.
- Conditions, four families, not fully crossed:
  A) local latency 50, 75, 100 ms (network 0, no compensation, normal motion): 3 conditions.
  B) network 50, 100, 150 ms x 4 compensation settings (local 25 ms, normal motion): 12 conditions.
  C) time warp, self-prediction, both (network 100 ms, local 100 ms, normal motion): 3 conditions. The no-compensation comparator is condition D "normal".
  D) target motion: normal, normal without jumping, stationary (network 100 ms, local 100 ms, no compensation): 3 conditions.
- Rounds and repetitions: each of the 21 conditions repeated 3 times, 63 rounds; plus 5 baseline rounds (no added latency, no compensation, normal motion) spread uniformly through the session to check consistency and fatigue; plus 1 unanalyzed practice round with no added latency. 69 rounds per participant, 68 analyzed. A round ends at a kill (2 hits) or at 40 s. [FACT: whether the baseline rounds feed the 25 ms level; round length otherwise varies]
- Order: random shuffle of the rounds. [FACT: whether the baseline rounds were placed after the shuffle or shuffled in]
- Practice: one round with no added latency (the facts give a single round and no extreme-condition practice). Data not analyzed.
- Session: about 1 hour with a proctor present. [FACT: rest rule]
- N: 39 recruited and completed; unit of analysis [FACT: participants or rounds; the linear fits are over condition means, the family comparisons use rounds or participant means]. Observation count to be computed by the analysis script (39 x 3 per condition before any exclusions) [FACT: exclusions, none stated].
- Held constant: one custom game; fixed player position in one 36 m by 36 m room with no cover; pistol with unlimited ammunition and a 250 ms firing interval; 2 hits kill; 50 Hz update rate; same Alienware PCs, i7-4790K, 16 GB, Intel HD 4600, Ubuntu 20.04 (kernel 5.4), LAN; 25-inch 1920x1080 240 Hz monitor; Logitech G502 at 12k DPI and 1000 Hz; one dedicated lab; proctor present. [FACT: VSync state, headphones, in-game settings locked, mouse sensitivity, engine version]
- Manipulation validation: base local latency measured with a 1000 f/s camera, mouse click to screen change, 10 measurements, mean 22 ms, SD 5 ms. Added local latency (EvLag) and network latency (tc/netem) are set by tools; [FACT: whether the added latency was verified, for example by ping or a camera check at an added level].
- Recruitment, ethics: IRB approved, screener on FPS experience, consent, reaction-time test (JavaScript in Chrome, 10 trials averaged), university email lists, $25 Amazon gift card raffle, many on course credit. [FACT: age, gender counts, exclusion counts, screener threshold, how many took course credit]

## 7. Analysis plan

In the module's order (Section 4.11, checklist item 21):
1. Manipulation check and testbed: base local latency (22 ms, SD 5 ms), levels table.
2. Participants: demographics, reaction time, self-rated expertise, hours of play (table); skill against first-hit time and QoE per participant (table or text).
3. Baseline consistency: the 5 baseline rounds against time in the session, as a check for fatigue and consistency. [FACT: result of this check]
4. No-compensation conditions combined by total latency (25 to 200 ms): descriptives with 95% CI per level for first-hit elapsed time, accuracy (first and second hit) and QoE; linear fits per DV with R^2 and p; percent change in accuracy per extra 100 ms; correlation of QoE with first-hit elapsed time. Second-hit elapsed time is dropped from the rest of the analysis, with the firing-rate reason.
5. Compensation with network latency 0 to 150 ms at local 25 ms (family B): linear fit of elapsed time on network latency per compensation setting, with R^2 and p; same for accuracy and QoE; slope comparison across settings.
6. Compensation with high local latency (family C against D "normal" and the 25 ms comparison): 25 versus 100 ms local latency tests per setting for elapsed time, accuracy and QoE; the test type is chosen in module 03 [FACT: which test produced the p values].
7. Target motion (family D): stationary, normal without jumping and normal; ratio of elapsed time and accuracy; whether jumping matters.
8. Model: exponential CDF of first-hit elapsed time T with total latency L and constants a, b, c (the equation is in the project files [FACT: the equation]); fit per latency, report R^2 and RMSE averages and the parameters per latency (table).
9. Per-participant skill and reaction time as a grouping variable. [FACT: whether a skill split was analyzed; the facts say only that skill against first-hit time and QoE are available]

Every collected item is analyzed or its omission is stated: the second-hit elapsed time is reported once and then dropped, with the reason. Hedging: mechanism sentences use "may" or "likely"; measured numbers carry no hedge.

## 8. Figure and table plan

Figures (a concise paper; 6 figures, 4 tables; a family gets one figure with the DVs as panels):

1. Figure 1. Mechanism and game. Diagram plus screenshot [FACT: screenshot and the client-server timeline with self-prediction and time warp]. Section 3 Methodology, subsection Game and Latency Compensation. Point: shows the room, the fixed player, the bot and how input reaches the server with and without compensation.
2. Figure 2. Line plot with 95% CI error bars and linear fit; x = total latency (ms: 25, 50, 75, 100, 125, 175, 200), y = first-hit elapsed time (s); panels (b) accuracy (%) with two series (first hit, second hit) and (c) QoE (1 to 5); no compensation. Section 4 Results, subsection Effect of Total Latency. Point: elapsed time rises and accuracy and QoE fall linearly with latency.
3. Figure 3. Line plot with 95% CI; x = network latency (ms: 0, 50, 100, 150), y = first-hit elapsed time (s); series = none, self-prediction, time warp, both; panels (b) accuracy (%), (c) QoE. Local 25 ms, normal motion. Results, subsection Latency Compensation. Point: each technique alone flattens the line about equally and both together flatten it nearly completely.
4. Figure 4. Grouped bar plot with 95% CI; x = compensation setting (none, self-prediction, time warp, both), y = first-hit elapsed time (s), series = local latency 25 ms and 100 ms; panels (b) accuracy, (c) QoE. Network 100 ms. Results, subsection Compensation with High Local Latency. Point: compensation helps at 100 ms local latency but does not return performance to the 25 ms level. (Bars are used because the x levels are categorical.)
5. Figure 5. Bar plot with 95% CI; x = target motion (stationary, normal without jumping, normal), y = first-hit elapsed time (s); panel (b) accuracy (%). Results, subsection Target Motion. Point: a stationary target takes about half the time and gets about twice the accuracy; jumping makes little difference.
6. Figure 6. CDF plot; x = first-hit elapsed time (s), y = cumulative fraction of rounds; series = one curve per total latency level, with the fitted model as lines over the data points. Results, subsection Model of Elapsed Time. Point: the distribution shifts to longer times with latency and one exponential model with three constants describes all levels.

Tables:
1. Table 1. Conditions and levels by family A to D, with local, network, compensation, motion and the 3 repetitions. Methodology, Study Design. Point: shows the partly crossed design, 21 conditions and 69 rounds.
2. Table 2. Hardware and software of server and client, and the latency tools. Methodology, Testbed. Point: reproducibility.
3. Table 3. Participants: N, age [FACT: age M, SD, range], gender counts [FACT], time spent playing, self-rated expertise (1 to 5) [FACT], reaction time (about 200 ms mean). Methodology, Participants. Point: who took part.
4. Table 4. Model parameters a, b, c per total latency, R^2 and RMSE, plus average. Results, Model of Elapsed Time. Point: the fit quality and how parameters change with latency.
Optional (text or small table): linear fit R^2 and p per compensation setting; per-participant skill against first-hit time and QoE.

## 9. Design-rationale sentences

1. (Form D, isolation) The player was fixed in one corner of an empty room and could rotate but not move so that 3D target selection is the only task that varies.
2. (Form C, prior-work anchor, with a placeholder where the source is missing) The bot's direction changes and jumps follow patterns extracted from player data in an earlier CS:GO user study [CITE: earlier CS:GO user study by the same lab], so that its motion resembles that of human opponents in a commercial game.
3. (Form B, because-clause) The client computed the outcome of each shot and then notified the server because a proctor was present and cheating was therefore ruled out.
4. (Form A, purpose clause) Five baseline rounds with no added latency were spread uniformly through each session to check consistency and fatigue.
5. (Rejected alternative, advisor rule) We did not analyze second-hit elapsed time beyond its first report because it also depends on the 250 ms firing interval.
6. (Form C, prior-work anchor, for combining latencies) Local and network latency were combined into total latency when no compensation was used since earlier work from the lab found their effects equivalent [CITE: earlier lab paper on local and network latency].

Unexplained decisions, written bare: "Network latency was split equally on the uplink and the downlink." "Each condition was repeated 3 times." The reasons for the specific latency levels, for leaving the design partly crossed, and for the 40 s round limit are missing; the paper states them bare or marks [FACT: reason for the level set], [FACT: reason for not fully crossing the factors], [FACT: reason for the 40 s round limit]. No pilot is claimed, since the facts do not mention one.
