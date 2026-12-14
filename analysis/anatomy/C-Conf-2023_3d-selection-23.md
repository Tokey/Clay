# Anatomy: The Impact of Latency on Target Selection in First-Person Shooter Games (C-Conf-2023_3d-selection-23)
## 1. Study type and thinking process
- Study type: user study + model (analytic distribution model for selection times); implementation of a bespoke game and two latency compensation techniques. MMSys 2023 conference paper, 7 numbered sections, no separate discussion of "results" apart from "Analysis".
- Research questions / goals (no numbered RQs; inferred from [P5], [P6], [P22]): (1) inferred: how do local latency and network latency affect 3D target selection time, accuracy and QoE; (2) inferred: how much do time warp and self-prediction recover; (3) inferred: does target motion (jumping, standing still) change this; (4) inferred: can selection-time distributions be modeled. Stated goal sentence: "We isolate the target selection action in a first-person shooter game and study the impact of local latency, network latency and latency compensation techniques on player performance and quality of experience." [P5]
- Motivation chain:
  - Context: games and esports are big business (10% annual sales growth, $25 million prize pools, 300 million viewers) [P2]; FPS is a top genre [P3].
  - Problem: latency (local and network) degrades FPS performance and QoE; user studies are expensive and cannot cover every game configuration [P3, P4].
  - Gap: 2D target selection is well studied; 3D selection (target 2D size changes with distance) and the benefit of latency compensation are not [P5, P12, P22].
  - "This paper": isolate one game action (shooting) in a custom Unity game and run a 39-person study [P6].
  - Approach: 25-100 ms local x 0-150 ms network x 4 compensation conditions x 3 motion types, MOS after each round [P6, P42-P48].
  - Findings: performance and QoE degrade linearly with total latency; 100 ms costs about 2 s and 0.4 QoE; time warp plus self-prediction nearly cancel network latency; jumping does not hurt the shooter [P7, P73].
  - Implications: exponential-CDF models can feed FPS simulations combined with a navigation model; jumping as a dodge is doubtful; possible revised Fitts-type law for 3D [P86, P87].
- Design decisions with justification:
  - Custom game isolating the shooting action | generalize beyond one commercial game | "isolates the shooting action" [P23]; "may not generalize" for commercial-game work [P19].
  - Fixed player position, bot moves on three linear paths | control and isolate aiming from navigation | "cannot move or otherwise change positions" [P24].
  - Bot movement parameters taken from CS:GO user-study data | realism of dodging | "we extracted player movements patterns from data from a previous user study" [P25].
  - Health bar drains over time | give the player urgency | "to provide some urgency for the player to shoot the bot quickly" [P25].
  - Add local latency with EvLag, network latency with tc/Netem | range found on typical PCs and the Internet | "ranges that might typically be found in personal computers" [P33].
  - Time warp implemented on the client side | no cheating risk because a proctor is present | "Since our game is monitored by a proctor, cheating is not an issue" [P36].
  - Single-player bot is valid for compensation | opponent action does not change latency experienced | "neither the client notification nor rollback state would change" [P37].
  - Combine local and network latency into totals in 4.2 | prior work shows equal impact without compensation | "we combine the conditions of local latency and network latency into seven different total latencies" [P55].
  - Analyze first hit only afterwards | second hit confounded by firing rate and recoil | "Hence, for all subsequent analysis, we analyze the first hit only." [P58]
  - Five baseline rounds spread through the session | check consistency and fatigue | "to ensure the consistency of player performance and test if there is fatigue" [P47].
  - No settings changes allowed | keep conditions equal across users | "we did not allow any changes to the computer settings" [P92].
- User study details:
  - IVs: local latency (25, 50, 75, 100 ms); network latency (0, 50, 100, 150 ms round trip); latency compensation (none, time warp, self-prediction, both); opponent motion (stationary, normal without jump, normal). Not fully crossed: four sub-sets A-D (3 + 12 + 3 + 3 = 21 conditions) [P43-P46].
  - DVs: elapsed time to first and second hit (s); accuracy (shots fired divided by shots taken, as percent, per caption text); QoE as MOS, one item "Rate the quality of the previous game round", 5-point Likert (Excellent..Bad), analyzed 1-5 [P48]. Game logs per frame at 50 Hz [P26].
  - Design: within-subjects; conditions "randomly shuffled" [P42]; each condition 3 repeats; 63 rounds + 1 practice + 5 baseline = 69 rounds [P47]; round ends at 2 hits or 40 s [P27].
  - N: 39 (31 males; ages 18-32; majors Robotics Engineering, CS, Game Development) [P53, Table 2 text]. Recruitment by university email lists after an FPS screener [P40, P51]. Compensation: raffle for a $25 USD Amazon gift card, academic credit for many [P51]. Session: about one hour [P49].
  - Hardware: two Alienware PCs (i7-4790K, 16 GB), 25" Lenovo Legion 240 Hz, Logitech G502 mouse (1000 Hz), Ubuntu 20.04; base local latency 22 ms (SD 5) by 1000 frame/s camera, 10 measurements [P30, P31].
  - Other instruments: custom JavaScript reaction-time test (10 trials; mean about 200 ms); post-study demographics (hours per week, self-rated gamer and FPS skill on 1-5) [P41, P50].
  - Practice: one round with no added latency, "This data was not analyzed" [P42]. Exclusions: none reported for participants.
- Analysis actually performed: descriptive demographics table; means with 95% CIs plotted against total latency with linear regression (R2, p) for elapsed time, accuracy, QoE; correlation of QoE with first hit time (R -0.32, "medium"); per-compensation regressions against network latency; pairwise 25 vs 100 ms comparisons with p values only (test never named); target-motion bars; skill groups table (low/medium/high from FPS self-rating, per [27]); CDF plots of first-hit times and exponential fits (a, b, c as functions of L) with R2 and RMSE (Table 4). Order of presentation: demographics -> no compensation (time, accuracy, QoE) -> with compensation -> local plus network -> target motion -> models.
- Claim scoping: results framed as "the range of latencies studied" [P7]; generalization hedged with "likely", "may", "can potentially" [P5, P73]; limits made explicit in a separate section (bot, one weapon, young male sample, learning, fixed settings) [P88-P92]; simulations "would need to be validated" [P87, P95].

## 2. Section-by-section move map
### Abstract - purpose: gap, study, headline findings, model
[P1] gap: contrast well-studied 2D vs unstudied 3D selection | template: While {well-known area} is fairly well-studied, {target area} is not, nor are {related benefits}.
[P1] study statement: "This paper presents results from a user study that evaluates ..." | template: This paper presents results from a user study that evaluates the impact of {IV} on {task} via {testbed}.
[P1] findings: Analysis shows X degrades Y, QoE following suit; combined techniques overcome latency | template: Analysis of the results shows {IV} degrades {performance}, with subjective opinions on {QoE} following suit.
[P1] contribution: model | template: We derive a basic analytic model for {quantity} which can be part of {use}.
### 1 Introduction - purpose: motivate, narrow to gap, state study, summarize findings, roadmap
[P2] context: industry and esports statistics with citations | template: {Domain} is one of the world's most popular forms of {x}, with {figure} [n].
[P3] narrowing: genre, latency definition (dash-set), two sources, compensation | template: {Term} - {definition} - makes {genre} less responsive, degrading {performance} and hurting {QoE}.
[P4] prior work and limits of user studies | template: There have been numerous studies on {x} [refs], owing to {reason}. The most common approach ... but these can be expensive and time-consuming.
[P5] alternate approach (action-level) + gap + "we isolate" + models | template: An alternate approach is to study the effects of {x} on individual {actions} [refs]. But these approaches have generally fallen short in {y}.
[P6] study overview with ranges | template: This paper presents the results of a {N}-person user study where each participant plays {game} with controlled amounts of {IV}.
[P7] findings summary with quantified slopes | template: Analysis of the results indicates both {A} and {B} degrade linearly with {x} over the range of {x} studied.
[P8] roadmap, one sentence with semicolons | template: The rest of this paper is organized as follows: Section 2 describes ...; Section 3 details ...; and Section 7 summarizes ...
### 2 Related Work - purpose: four-area survey ending each time with a gap
[P9] signpost for subsections | template: This section describes related work in four main areas: {a} (Section 2.1), {b} (Section 2.2), ...
### 2.1 Target Selection
[P10] definition: what target selection is | template: {Term} in games is when a player {does x} and then "{clicks}" on it.
[P11] survey: one sentence per author, present tense, finding | template: {Author} et al. [n] {study/investigate/conduct} ... They find {result}.
[P12] gap: models of distributions missing; 2D vs 3D contrast | template: In general, while these approaches ... have helped understand {x}, they have not derived {y}. In contrast, for {our case}, ...
### 2.2 Local Latency and Games
[P13] why it matters (one sentence) | template: Understanding the effects of {x} can help motivate the design of {systems}.
[P14] survey of three studies, including quantified 20% loss | template: {Author} et al. [n] find {effect} for {x}, both with and without {y}.
[P15] gap sentence | template: While useful for understanding ... the impact of {x} on {y} has not been isolated and studied.
### 2.3 Network Latency and Games
[P16] why it matters; scope | template: This section concentrates on {genre}.
[P17-P18] survey: thresholds and sensitivity per game, with game and publisher-year in parentheses | template: {Author} et al. [n] estimate the latency tolerance threshold for {game} ({Publisher}, {year}) to be about {x} ms.
[P19] gap: game-specific, may not generalize | template: While such work has been instrumental in ..., their results are for specific games and may not generalize.
### 2.4 Latency compensation Techniques
[P20] taxonomy in one sentence list (self-prediction, extrapolation, interpolation, time warp) | template: Techniques common to {genre} include: {A} where {definition}; {B} where {definition}; and {C} where {definition}.
[P21] two evaluations | template: {Author} evaluate how {technique} in {game} improves {x}.
[P22] gap + "Our paper takes steps" | template: There is little formal evaluation of {x}. Our paper takes steps to start to address these shortcomings.
### 3 Methodology - purpose: game, testbed, latency generation, compensation, procedure
[P23] overview sentence listing all steps | template: To assess {x}, we built {game}, implemented {techniques}, added {IV}, recruited participants, and measured {DVs}.
[P24] game description; Fitts' Law contrast; size range in cm2 | template: We designed and implemented a custom game in Unity that isolated the action of {x}.
[P25] bot behaviour from earlier data (ranges, SDs), pistol, 2 hits, health | template: To mimic {x}, we extracted {patterns} from data from a previous user study on {game} [n].
[P26-P27] logging and round end rules | template: Each frame, the game logs {a}, {b}, and {c}. A game round is over after {event} or after {t}, whichever comes first.
[P28] map and Figure 1 | template: Figure 1 shows a screenshot of the game where {description}.
[P29] client-server architecture default state | template: The game has a {architecture} typical of most {x} where {role}.
### 3.2 Testbed Setup
[P30] lab, Figure 2, hardware list | template: We setup the game for our user study in {location}. The testbed setup is depicted in Figure 2.
[P31] latency measurement method (camera, 10 runs, mean and SD) | template: This measurement method was done {n} times on our client, yielding an average base latency of {x}, with a standard deviation of {y}.
[P32] local vs network latency explained | template: {A} delays all input until {x}, whereas {B} delays {y}. Thus, ... manifests similarly to ...
[P33-P35] range choice and tool for local then network latency, "Similarly, our intent is" | template: Our intent is to assess {x} over ranges that might typically be found in {y}. We added {z} using {tool} - {description}.
[P36] four compensation conditions and implementation | template: To better understand and quantify how much each helps users in {task}, we investigated four different {x} conditions: ...
[P37] validity argument for single-player bot | template: While the game is single player in that ..., the {x} are experienced by the player as they would if ...
[P38] motion conditions | template: Target movement can change the game difficulty and affect player experience [n]. To better understand ..., we studied three forms of motion
[P39] Table 1 inline text (parameter list) | template: {IV} {levels} ({unit})
### 3.3 User Study Procedure
[P40] IRB, screener, consent | template: The study was approved by our University's Institute Review Board (IRB).
[P41] reaction-time test | template: Users first did a custom {test} written in {language}.
[P42] practice round, shuffled rounds | template: Users started by playing a practice round ... This data was not analyzed.
[P43-P46] four condition groups A-D, each with count and fixed parameters in parentheses | template: {Letter}) {Name}: There are {n} conditions investigating {x} ({fixed values}): {levels}.
[P47] rounds arithmetic and baselines | template: Each condition above was repeated 3 times, for a total (3 + 12 + 3 + 3) x 3 = 63 rounds plus the practice round.
[P48] MOS question and options | template: After each round, users provided a subjective Mean Opinion Score (MOS) rating on a discrete 5-point Likert scale
[P49-P51] duration, post-questionnaire, recruitment and compensation | template: It took each user about one hour to complete all the tasks in the study.
### 4 Analysis - purpose: results in order demographics, no compensation, compensation, mixed, motion, models
[P52] section roadmap with "first ... then ... followed by ... and lastly" | template: This section first summarizes ..., then analyzes ..., followed by ..., and lastly, ...
### 4.1 Demographics
[P53-P54] N sentence, pointer to Table 2, reaction time comment | template: Thirty-nine (39) users were recruited and participated in total.
### 4.2 Without Latency Compensation
[P55] scope and rationale for combining latencies | template: We first analyze {x}. Since previous work [n] shows {y}, we combine {a} and {b} into {k} total latencies.
[P56-P57] figure reading: trend, R2 and p, "As a take-away" | template: The linear regressions fit the means well, with R2 {x} and p = {y} for {series}.
[P58] caveat explaining why only first hit is analyzed | template: Note, {x} is affected by {y}. ... Hence, for all subsequent analysis, we ...
[P59] QoE-time correlation | template: {A} and {B} has a medium correlation with an R at {r}.
### 4.3 With Latency Compensation
[P60-P62] definitions (self-prediction, time warp) then condition list | template: {Technique} [n] {definition}. In first-person shooter games, ...
[P63-P65] figure reading: lines by colour, slopes, R2 and p per line | template: The blue, red and purple lines fit their respective mean values well, with R2 {a}, {b} and {c} and p = ...
[P66] take-away | template: As a take away, with both ... together, latency does not appreciably affect {x} nor {y}.
### 4.4 Local Latency and Network Latency
[P67-P68] purpose and fixed parameter | template: ... can only mitigate the network latencies ... but cannot help with the local latencies.
[P69] pattern across panels | template: From these graphs, the relative trends in player performance are the same - ... However, ...
[P70] long p-value paragraph, panel by panel | template: In Figure 5a, without latency compensation, there is a significant difference between {x} with p {op} {value}.
### 4.5 Target Motion
[P71-P73] motivation from real play, condition D, result and hedged generalization | template: While we believe these results likely hold in other {games}, the degree to which they hold will depend upon {factors}.
### 4.6 Models
[P74] why analytic models (generalize, design, simulation) | template: Analytic models can help generalize results beyond the necessarily narrow range of conditions tested.
[P75-P81] scope, CDF figure reading, exponential choice, equation, fit quality, Table 4 pointer | template: Since the CDF distributions appear have an exponential shape, we fit an exponential function to the data.
### 5 Discussion - purpose: tie results back to theory and practice
[P82] first vs second hit explained via Fitts' Law | template: The analysis of {x} matches expectations based on {law}.
[P83] compensation results match expectations | template: The performance of the player with latency compensation somewhat matches expectations, as well.
[P84] unexpected: individual techniques give little QoE benefit, with a speculative reason | template: ... which is somewhat surprising. This lack of ... may be because ...
[P85] jumping advice to players | template: ... this casts doubt on {x} ... players should consider {x} carefully before using in-game.
[P86] heavy-tailed models and a revised Fitts' Law idea | template: Our results could provide a foundation for a revised law that relates {a} to {b}.
[P87] simulation recipe | template: Combat could be simulated as follows: ... The simulations should be validated using actual {data}.
### 6 Limitations - purpose: five paragraphs, one threat each
[P88-P92] bot target, single weapon, skewed sample, learning effects, fixed settings | template: {Design choice}. However, {why it might matter}, which may result in {effect}.
### 7 Conclusion - purpose: restate study, results, future work
[P93] why it matters + what was done + N/rounds/conditions | template: This paper presents results from a user study on {x} under controlled {y}. Thirty-nine (39) participants played ...
[P94] results with numbers | template: Analysis of the results shows that across the range of {x} studied, {A} and {B} both degrade linearly as {x} increases from {lo} to {hi}.
[P95] future work: "Our future work is to ... Other future work could ..." | template: Our future work is to {x}. Once developed, such {y} would need to be validated before being used.

## 3. Signature phrasing (verbatim)
section openers
- [P9] "This section describes related work in four main areas:"
- [P52] "This section first summarizes the demographics of our participants, then analyzes player performance and QoE"
- [P23] "To assess the effects of latency on 3D target selection in a first-person game, we built a custom game"
- [P13] "Understanding the effects of local latency on games and game-like actions can help motivate the design and development of end-host systems"
- [P74] "Analytic models can help generalize results beyond the necessarily narrow range of conditions tested in a user study."
paragraph openers
- [P55] "We first analyze player performance without latency compensation."
- [P82] "The analysis of the first versus second shot matches expectations based on Fitts’ Law [11]."
- [P88] "Our methodology intentionally had users play against a bot."
- [P3] "Among the myriad game genres available and played with esports, the first-person shooter is one of the most popular."
- [P10] "In most cases, selecting a target as fast as possible is desirable, but accuracy is often considered, too."
transitions
- [P12] "In contrast, for 3D target selection, the focus of our work, the 2D size of the target changes over the round"
- [P58] "Hence, for all subsequent analysis, we analyze the first hit only."
- [P5] "But these approaches have generally fallen short in evaluating the impact of latency compensation techniques"
- [P69] "However, even when using both latency compensation techniques together, performance with a local latency of 100 ms is still worse"
- [P32] "Thus, for the selection game without latency compensation techniques"
introducing figures and tables
- [P28] "Figure 1 shows a screenshot of the game where the player is aiming at the target."
- [P30] "The testbed setup is depicted in Figure 2."
- Fig 3 text: "Figure 3a depicts the elapsed time required to select (hit) the target versus the total latency."
- Fig 3 text: "From the graph, the elapsed times increase with latency, indicating that latency makes it harder for players to shoot an opponent."
- [P68] "For Figure 5 the network latency is fixed at 100 ms"
- Table 2 text: "Table 2 summarizes the demographic information for the user study participants."
reporting results and numbers
- [P7] "A 100 ms increase in latency results in about an 2 second increase in time to select (shoot a target)"
- [P94] "elapsed times to select at 25 ms of latency average about 60% shorter than elapsed times at 200 ms."
- [P54] "Reaction times are mostly fast (with an average of about 200 ms), typical of computer game players [9]."
- [P63] "The black line is almost flat, indicating that both techniques together can nearly completely overcome the effects of network latency on elapsed time."
- [P73] "about 1/2 the elapsed time and twice the accuracy"
- [P57] "As a take-away, an increase in total latency by 100 ms degrades accuracy percent by about 13% for the first hit"
statistical reporting
- [P56] "The linear regressions fit the means well, with 𝑅2 0.92 and 𝑝= 0.001 for the first hit (blue)."
- [P81] "The exponential functions fit the distribution data well, with an average 𝑅2 0.98 and average root mean-square error (RMSE) of 0.041."
- [P70] "there is a significant difference between player elapsed time for 25 ms and 100 ms with 𝑝< 0.001"
- [P63] "latency does not have statistically significant effect on elapsed time"
- [P59] "Player QoE and first hit elapsed time has a medium correlation with an 𝑅at -0.32."
describing the game or system
- [P24] "In the game, the player stays at a fixed position at a corner of the map and can rotate to change orientation and aim"
- [P25] "It takes two hits to kill the bot."
- [P28] "The game has one map – a single, square room, 36 meters in length and width, without any cover or obstacles."
- [P29] "The game has a client-server architecture typical of most network games where an authoritative server keeps the master world state"
describing procedure, participants, hardware
- [P40] "The study was approved by our University’s Institute Review Board (IRB)."
- [P42] "Users started by playing a practice round without any added latency to get familiar with the game."
- [P47] "In total, each participant played 64 + 5 = 69 rounds."
- [P51] "Study participants were solicited via university email lists."
- [P53] "Thirty-nine (39) users were recruited and participated in total."
- [P30] "The mouse is a Logitech G502 12k DPI with a 1000 Hz polling rate."
citing prior work
- [P11] "Long and Gutwin [32] study the effects of latency on selecting a moving target."
- [P11] "They find target speed directly affects the impact of latency"
- [P12] "they have not derived models of the distributions of the selection times."
- [P55] "Since previous work [28] shows that local latency and network latency have an equivalent impact on players"
- [P25] "we extracted player movements patterns from data from a previous user study on Counter Strike: Global Offensive"
hedging
- [P84] "This lack of QoE benefit when used individually may be because even a little bit of latency has a detrimental effect"
- [P73] "While we believe these results likely hold in other first-person shooter games"
- [P86] "The analytic models provided, although simple, reveal that selection times are heavy-tailed"
- [P83] "The performance of the player with latency compensation somewhat matches expectations, as well."
limitations
- [P90] "the results reported may not be indicative of players outside of this demographic."
- [P91] "There might be learning effects where players become more familiar with the game and perform better at later rounds"
- [P92] "we did not allow any changes to the computer settings."
- [P88] "the results may not generalize to all FPS games which may differ in their target motion parameters."
future work
- [P95] "Our future work is to investigate the impact of latency on first-person shooter games by simulating first-person shooter behavior"
- [P95] "Other future work could explore how first-person selection performance varies by player skill"
- [P95] "Once developed, such simulations would need to be validated before being used"
conclusion closers
- [P93] "This paper presents results from a user study on first-person selection under controlled latency conditions."
- [P94] "players can feel and perform as if there is no network latency when time warp and self-prediction are both used."
- [P95] "Our methodology could be used for gaming actions in other games genres"
abstract sentences
- [P1] "This paper presents results from a user study that evaluates the impact of latency and latency compensation techniques on 3D target selection"
- [P1] "Individual latency compensation techniques cannot fully overcome the effects of latency but combined techniques can"
- [P1] "We derive a basic analytic model for the distribution of the player selection times"
- [P1] "While target selection in a 2D space is fairly well-studied"

## 4. Figures and tables
(Note: the figure-reading paragraphs sit in the "captions as extracted" block, so their [P#] are missing; they are body text, not captions.)
- Figure 1 | 3 | game screenshot with reticle, health, score, kill, time | image of game HUD | long multi-sentence caption ("3D target selection game screenshot. The player tries to shoot ...") with final period | "Figure 1 shows a screenshot of the game where the player is aiming at the target." [P28] | after the first reference paragraph.
- Figure 2 | 3.2 | client-server configuration diagram | boxes and links | "Client and server configuration." noun phrase, final period | "The testbed setup is depicted in Figure 2." [P30] | referenced before it appears.
- Table 1 | 3.2 | experimental parameters (IV, levels in ms) | 4-row list | "Experimental parameters for the user study." (a text line "Table 1 summarizes the user study parameters." precedes) | cited in prose with "summarizes" | near the procedure.
- Table 2 | 4.1 | demographics, mean (SD) in parentheses | table | "Demographic information" no period | "Table 2 summarizes the demographic information for the user study participants." | after the reference.
- Table 3 | 4.1/4.2 | first-hit time and QoE per skill group | table | "Player skill, first hit time and QoE" fragment, no period | "Table 3 summarizes first hit elapsed time and QoE of players from different skill groups." | after reference.
- Figure 3 | 4.2 | three panels (a) elapsed time, (b) accuracy, (c) QoE vs total latency; circles = means with 95% CI, dashed = linear regression, blue first hit, green second | scatter + line | "Versus network latency without latency compensation" (the paper's own caption, though the text says total latency), no period; subcaptions "(a) Elapsed time" | "Figure 3a depicts the elapsed time required to select (hit) the target versus the total latency." | figure on page 7, text first.
- Figure 4 | 4.3 | same three panels vs network latency, four coloured lines (blue none, red self-prediction, purple time warp, black both) | scatter + line | "Versus network latency with latency compensation" no period | "Figure 4a depicts elapsed time versus network latency where the axes and data are as for Figure 3a." | after.
- Figure 5 | 4.4 | panels a-c: elapsed time, accuracy, QoE vs local latency (25, 100 ms), 4 compensation lines, 95% CI bars | line plot | "Versus local latency with 100 ms network latency" no period | "In Figure 5a, without latency compensation, there is a significant difference ..." [P70] | after.
- Figure 6 | 4.5 | elapsed time and accuracy by motion condition, means with 95% CI | point plot | "Versus target motion" | "Figure 6a depicts elapsed time versus the target motion condition." | after.
- Figure 7 | 4.6 | CDFs of first-hit elapsed time, (a) by total latency, (b) by compensation at 175 ms | CDF lines | "Distributions of first hits" | "Figure 7a depicts the cumulative distribution functions (CDFs) of elapsed time." | after.
- Table 4 | 4.6 | exponential model parameters a, b, c per total latency, R2, RMSE | table | "Models for elapsed time distributions (Equation 1)" | "For reference, the model parameters are provided by Table 4." [P81] | after.
- Pattern: each multi-panel figure gets a prose block of: depicts -> axes -> encoding -> "From the graph" -> fit -> "As a take-away".

## 5. Numbers, units and statistics conventions
- Units spaced with ms in analysis and results ("25 ms", "100 ms"); "milliseconds" spelled out in methodology ("an average base latency of 22 milliseconds, with a standard deviation of 5 milliseconds" [P31]). Rates "f/s" ("15 to 60 f/s" [P11]); "Hz", "GB", "cm2", "frame/s" unspaced ratio style ("1000 frame/s camera").
- Ranges with "to" or hyphen: "from 25 ms to 100 ms", "3.0 - 8.7 seconds", "about 150-180 ms".
- Counts: "Thirty-nine (39) users" at section start; numerals in body ("39-person user study", "69 rounds"); "two hits", "three possible linear paths" spelled out when small.
- Percentages: "about 13%", "about 60% shorter", "about 20%".
- Means and SDs in prose: "with a standard deviation of 1.4 seconds"; table caption text "mean values are given with standard deviations in parentheses"; "mean 3.4" in prose.
- Confidence intervals: described as "bounded by 95% confidence intervals" in figure text, never as numeric intervals.
- Test format: "R2 0.96 and p < 0.001" (R2 without equals; p with "=" or "<"), "𝑝= 0.001". Multiple lines: "𝑅2 0.95, 0.89 and 0.88 and 𝑝= 0.025, 0.057, 0.061 respectively". Three decimals for p; two for R2; RMSE "0.041".
- Effect sizes: none; the "take-away" slope per 100 ms stands in for effect size ("increases elapsed time by about 2 seconds").
- Significance wording: "significant difference", "does not have statistically significant effect", "does not significantly degrade"; no alpha stated; p = 0.057 or 0.061 still called a good fit.
- Slopes are rounded and verbal: "dropping about 0.4 points (on a 5-point scale) every 100 ms".

## 6. Notable absences
- No numbered research questions, hypotheses or contribution bullet list.
- No ANOVA, t-test, or post-hoc test named; no effect size (Cohen's d, eta squared) and no Bonferroni mention.
- No numeric confidence intervals in prose; no SDs for outcome measures in the text (only in demographics).
- No participant exclusions or dropouts discussed; no power analysis.
- No equation-by-equation derivation in prose beyond one CDF form; no code or data-availability statement.
- No separate "Results" heading ("Analysis" is used); no "Threats to validity" label ("Limitations").
- No first-person plural in related work except "our work" in gap sentences; no "we" in Results (impersonal "the blue line").
- No acknowledgments of funding in the extracted text; no "contributions" paragraph.
- No explicit questionnaire beyond the single MOS item; no NASA-TLX or presence scales.
- No emphasis (bold or italic) rhetoric; no exclamation or question sentences.

## 7. The 12 most specific rules for reproducing this paper's style
1. Open the abstract with a contrast sentence "While {2D case} is fairly well-studied, {3D case} is not" and follow with "This paper presents results from a user study that evaluates ..."
2. Close the introduction with the single semicolon-joined roadmap "The rest of this paper is organized as follows: Section 2 describes ...; ... and Section 7 summarizes ..."
3. Write related work in the present tense, one author per sentence ("Long and Gutwin [32] study ...; They find ..."), then end each subsection with a gap sentence beginning "While useful ..." or "In general, while ...".
4. Define a technical term in a dash-set clause on first use ("Latency – delay between a player’s input and the game responding with audible or visual output – makes ...").
5. State the participant count as "Thirty-nine (39) users were recruited and participated in total." at the start of the demographics section.
6. Describe conditions as lettered groups A) to D), each with a count and the fixed parameters in parentheses, and show the arithmetic "(3 + 12 + 3 + 3) × 3 = 63 rounds".
7. Introduce every figure panel with "Figure Na depicts {y} versus {x}", then axes, then colour encoding, then "From the graph, ...", then fit statistics, then "As a take-away, ...".
8. Report regressions as "with R2 0.92 and p = 0.001" (no equals after R2), and never name a significance test; state means with 95% CI only in figure text.
9. Use "players" in game and results sentences, "users" in procedure and N sentences, and "participants" in demographics.
10. Join lists without the Oxford comma ("local latency, network latency and latency compensation techniques").
11. Give hedges in explanations rather than in results: "may be because", "likely hold", "somewhat surprising"; keep results sentences declarative ("latency does not appreciably affect ...").
12. Put limitations in their own section as short paragraphs, each of the form "{Design choice}. {Why it could matter}, which may result in ...", and end with "Our future work is to ... Other future work could ... ".
