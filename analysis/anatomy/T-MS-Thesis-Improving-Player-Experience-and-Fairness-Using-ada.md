# Anatomy: Improving Player Experience and Fairness Using adaptive Time-Delay on First-Person Shooters (T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada)
## 1. Study type and thinking process
- Study type: thesis (MS, 2024) = system/implementation (two purpose-built FPS games with input-queue latency simulation and raycast-triggered adaptive time delay, ATD) + two user studies (single-player Zombiefield; 1v1 Last Stand) + a replot comparison against one prior study.
- Research questions / goals (verbatim; framed as an aim + "two primary research areas" + three hypotheses; no RQ labels):
  - Aim: "The aim of this research is to evaluate adaptive time delay." [P11] Areas: "First, to evaluate how adaptive time delay affects player experience and second how adaptive time delay affects fairness." [P12]
  - H1: "There will be improvement in fairness with time delay on compared to time delay off than off for players with a large difference in latency." [P46] (sic)
  - H2: "For players having a large latency difference, adaptive time delay will result in better player experience for the player with lower latency compared to regular time delay." [P48]
  - H3: "Avoiding frequent and abrupt transitions in latency for adaptive time delay will result in a better player experience." [P50]. Zombiefield tests "hypothesis 2 and 3" [P56]; Last Stand "all 3 hypotheses" [P124].
- Motivation chain:
  - Context: gamers grew "from 2.03 billion in 2015 to 3.32 billion in 2024 [1]"; online market in USD billions; FPS among the most popular genres [P4-P5].
  - Mechanism: FPS games are client-server with an authoritative server; distance, congestion and routing raise latency [P6-P7].
  - Problem: high latency hurts responsiveness, desynchronizes state, puts high-latency players "at a significant disadvantage" [P8].
  - Existing fix and its cost: time delay equalizes latency for fairness but degrades the low-latency player's experience [P9, P43].
  - Gap: closest prior adaptive scheme (Paik et al.) used proximity only and simulation; most prior work used pre-existing games, third-party software or bots [P44].
  - This thesis: "We propose adaptive time delay" that turns delay on only while players can interact (unobstructed ray), abruptly or gradually [P10, P13].
  - Approach and findings: two custom-game studies (38 and 23 users); ATD beat fixed delay on QoE at high latency, beat no delay on fairness; smooth onset may help further [P12-P14].
  - Implication: ATD "especially when applied smoothly" makes games more enjoyable and fairer; next: larger modes, other genres, combining with other compensation [P193, P205-P207].
- Design decisions (decision | reason given | short quote):
  - Build own games, test humans | control + real-player insight | "developing our own game gave us greater control over the testing environment" [P44]
  - Single-player QoE study first | frequent latency switching might itself hurt QoE | "Therefore, we first evaluate the impact of adaptive time delay on player experience." [P53]
  - Latency = client input delay through a timestamped queue | accepts any fixed or dynamic latency | "As the queue can dynamically take in any latency and delay the inputs by that latency" [P73]
  - Interaction = unobstructed ray (chest-to-zombie; head-to-head in Last Stand) | adds possibility of interaction beyond proximity | "our approach considers not only proximity, but also the possibility of interaction" [P44]
  - Networked vs local zombies | only networked enemies trigger ATD in single player | "networked – which simulated adaptive time delay on interaction for the player, and local zombie" [P56]
  - Onset modes smooth / abrupt (instant) / keep on-off | smooth softens change, abrupt keeps maximum fairness, inertia limits switching | "Keeping adaptive time delay on or off for a certain amount of time ensures that the latency does not change too frequently." [P75]
  - Tracer bullets; one semi-auto DMR with laser | shot visibility / control | "The bullets are projectile tracers, making it easier to see where the bullets are going." [P61]
  - Respawn at farthest of six points + 1.5 s invincibility | separate players after a kill | "chosen to be as far away from the other player as possible" [P126]
  - Seat swap of configurations | both seats get every condition | "10 more configurations were used with Player 1 and Player 2 configuration values swapped" [P151]
  - Benchmark against prior study | external check of fairness result | "can be directly compared with a study done by Zander et al." [P187]
- User study (two within-subjects, round-based studies, two post-round questions each):
  - Zombiefield design: IVs = simulated latency (0/50/100/150 ms, Fig 15) x condition (Base no delay; Group 1 ADT; Group 2 constant delay; Group 3 regular+ATD with "base delay set at half"; Groups 4-5 activation variants smooth/instant/keep on-off; Table 1). DVs = "Rate your Quality of Experience for this round - (1) Low to (5) High – A slider was used." + "Was this experience acceptable? (Yes/No)" + per-tick/round/projectile/enemy logs. 4-minute practice, 16 rounds x 75 s; round order/counterbalancing not reported.
  - Zombiefield logistics: 38 completed, 3 sessions discarded (incomplete/inactive); age M=20.2 SD=3.8 (17-37), "36 of them were male with 6 female" (sic, exceeds N); recruited from CS, robotics, ECE, IMGD majors via Calendly; playtesting credits + $10 gift card (high score or raffle); IRB consent, demographic survey, ten-round reaction test, training video [24]; 20-minute sessions; run by an undergraduate IQP team [22]; RTX 2080 / i9 11900K / 32 GB / Lenovo Legion 240 Hz; input latency 26.2 ms (SD 3.2, 10 measurements).
  - Last Stand design: IVs = per-player base/max latency (0/100/200 ms) x ATD rate (2000 = abrupt, 75 = smooth): Base, Unfair (Rows 2-3), Latency (Rows 4-6), ATD Abrupt (7-8), ATD Smooth (9-10) + 10 seat-swapped configs (Table 2). DVs = "Rate how laggy did you feel the round was - (1) Very Laggy to (5) Very Smooth" (reported as QoE) + "Was the round fair? (Yes/No)" + accuracy + score (hit 1, headshot 5, kill 10). 1 practice + 20 rounds x 80 s.
  - Last Stand logistics: 23 users in 14 sessions (5 lone participants played the proctor); age M=24.6 SD=4.9 (19-38), 16 male, 6 female, 1 non-binary; IRB-approved; recruitment email + slotter; IMGD playtesting credit "if asked for"; consent, optional demographics, web reaction test, proctor briefing; about 30 minutes; Unity 2023 + Unity netcode, 60 Hz server tick; GTX 1080 / i7 8700K / 64 GB / Alienware AW2524HF at 360 Hz, headphones; Reflex-measured 31.27 ms (SD 3.5), mouse 2.5 ms; no exclusions stated.
- Analysis actually performed and order of results: descriptives only - demographics tables of mean (SD) -> QoE mean with 95% CI line plots by latency (Fig 15, 17) + CDF of QoE (Fig 16) -> fairness (Last Stand only) as accuracy then score, two-panel unfair vs ATD (Fig 18-19) -> adaptation strategies (Fig 20-22) -> side-by-side replot vs Zander et al. (Fig 23-24) -> Summary -> Limitations. No inferential tests; hypotheses never revisited by number; Yes/No items never analyzed.
- How claims are scoped, generalized and hedged: scoped by game, latency band and comparator ("in two FPS games, Zombiefield and Last Stand for latencies above 50 ms", "more fair compared to no latency" [P192-P193]); hedged with "suggests", "may", "has the potential", "promising", "slightly", "could be attributed" [P14, P185-P186, P198]; generalization pushed to Limitations (2 players, simulated network, one weapon, one map) and three-horizon Future Work.
## 2. Section-by-section move map
### 1 Introduction (heading inferred; P1-P3 = TOC dot leader + title artifacts) - market hook, latency problem, time-delay trade-off, proposal, aims, studies, findings, roadmap
- [P4-P5] industry-scale hook: gamer counts, market value and growth forecast, narrowed to FPS | template: "The {industry} has seen significant growth in recent years, with {metric} increasing from {X} in {year} to {Y} in {year} [N]. ... Among the most popular genres ... is the {genre} ..."
- [P6] architecture context: client-server with authoritative server | template: "{Genre} games use a client-server architecture with an authoritative server that coordinates and manages {what}."
- [P7] definition + causes of latency | template: "Latency is the time it takes for {data} to travel from {A} to {B} and back. ... As a result, players who are further away ... may experience higher latencies ..."
- [P8] problem: responsiveness, desync, competitive disadvantage | template: "High latency means {effect}, making it difficult for the player to {act} in {game type}. ... In competitive {genre} games, high latency can thus put the player at a significant disadvantage ..."
- [P9] existing remedy + drawback | template: "{Technique} is a technique used in {domain} to improve {goal} by {mechanism}. The basic idea behind this technique is to {..}. However, {technique} has the disadvantage that {cost}."
- [P10] proposal | template: "We propose {technique} as {a} potential improvement over {baseline}. Instead of {old behavior}, {technique} {new behavior}. This means that {..}."
- [P11] aim + risk | template: "The aim of this research is to evaluate {technique}. {Technique} has the potential of {benefit} ... However, this adaptation may {risk}."
- [P12-P13] two research areas, two case studies, implementation gist | template: "Thus, we have two primary research areas to explore. First, to evaluate how {X} affects {A} and second how {X} affects {B}. This was achieved by doing two separate case studies. We built {G1}, where we evaluated {A}. We then built {G2} ..."
- [P14] Ns, sample profile, hedged headline results | template: "The {G1} user study had {n1} users and {G2} user study had {n2} users. Most of the players were {profile}. ... Analysis of the results show promising results where {technique} improved {DV} over {baseline} ... Our results also suggest that {..}."
- [P15] chapter roadmap | template: "This report is structured as follows: Chapter 2 offers {..}. Chapter 3 details {..}. Next, chapter 4 presents {..}. Chapter 5 encapsulates {..}. Finally, chapter 6 talks about {..}."
### 2 Background (heading inferred: latency, its effects, compensation) - define terms general-to-specific, diagram each effect, walk a 4-class taxonomy
- [P16] definition, two kinds | template: "Latency in computer games is the delay between {action} and {result}. This delay can be {kind1} or {kind2}."
- [P17] definition + causes + platform numbers | template: "{Term} is the delay between when {..} and when {..}. This delay is caused by {..}. For {platform1} the system can have local latency as low as {X}ms [N] and for {platform2} ... above {Y}ms [N] [M]."
- [P18] contrastive definition + Figure 1 walkthrough | template: "{Term} on the other hand is {definition}. ... Figure {N} shows {scene}. Players further away have much higher RTT (depicted in ms) ... This is because {reason}."
- [P19] bridge | template: "For networked games, this {X} is added on top of {Y}. This can affect {A}, and it can also {B} [N]."
- [P20] effect 1 via shot example + Fig 2 | template: "Increasing latency leads to reduced {property}, as shown in Figure {N}. When a player {action}, the input ({info}) is sent to the server ... This results in {..}."
- [P21-P23] effect 2 via two-client numeric example + Fig 3 | template: "Increased latency can cause {problem} [N], as illustrated in Figure {N}. In this scenario, ... However, if client 1 has a latency of {X}ms and client 2 has a latency of only {Y}ms, ..."
- [P24] taxonomy announcement | template: "To mitigate these issues, various {techniques} are introduced in games. These can mainly be divided into {n} classes: {a}, {b}, {c} and {d} [N]."
- [P25] class 1 + examples | template: "{Class} offers the player {cues}, without altering {state}. An instance of this approach is {ex1}. Another example could be {ex2}."
- [P26] class 2, quantified sub-technique, citation cluster | template: "{Class} involves {definition}. {Sub} is a form of {class} method that can enhance {metric} by {X}% [N] ... Several studies have shown that {..} [N] [N] [N]."
- [P27-P29] class 3 + percent gains | template: "{Class} alters {..}. {Ex} is an example of {class} technique where {..}. Studies have shown that this technique can enhance {A} by {X}% [N] and {B} by {Y}% [N]."
- [P30-P31] class 4 + time warp numbers | template: "{Class} indicates the techniques that {..}. {Ex} is a {class} technique that involves {..}. In an FPS game, this technique can enhance {metric} by {X}% for up to {Y} ms of latency [N] [N]."
- [P32-P33] focal technique placed in taxonomy, two variants | template: "{Technique} is also a {class} technique. ... There are two methods for implementing {technique}: {v1} and {v2}."
### 2 Related Work on time delay (heading inferred) - one paragraph per prior system (who, mechanism, evaluation, finding), then synthesis and differentiation
- [P34-P35] Paik et al.: mechanism, simulation, finding, their suggestion | template: "{Author} et al. implemented {mechanism} ... To evaluate they {method}. They found that {..}. They also suggested that {..} [N]."
- [P36] Zander et al.: bots | template: "{Author} et al. used a {tool} that added {delay} to a server. They conducted their experiments using {bots} instead of {humans}, which allowed for {benefit}."
- [P37-P38] Kaiser et al.: Quake 3 | template: "{Author} et al. utilized a technique for {..}, which involved {..}. This approach was tested in {game}. The study found that {..} [N]."
- [P39-P40] Brun et al.: heuristic + trade-off | template: "{Author} et al. implemented {..}. They proposed a heuristic to {..}. The process ends when {..}. The heuristic method described can enhance {A} while only slightly increasing {B}, in contrast to {..} [N]."
- [P41] Savery et al.: conditional recommendation | template: "{Author} et al. tested {..}. They found that, when {conditions}, using {approach} is a suitable option. This method is particularly well-suited for {genre} ... [N]."
- [P42] cross-domain evidence (teleoperation) | template: "{Technique} has been known to help {..} in {domain} as well. {Author} et al. conducted a study using {app}, in which they introduced {X}ms ... The study found that {..} [N]."
- [P43] synthesis -> our approach | template: "The utilization of {technique} as {role} is widely recognized as {..}. However, a significant drawback of this approach is {..}. Our proposed approach seeks to address both {A} and {B} by {..}."
- [P44] differentiation | template: "While {Author} et al have previously investigated a similar approach based on {..} [N], our approach considers not only {..}, but also {..}. ... Unlike many other studies that {..}, we developed our own game ..."
### 3 Methodology (chapter opener, hypotheses, study plan) - announce structure, state hypotheses each with an idealized chart, justify two studies
- [P45] chapter roadmap | template: "This chapter presents the methodology used to conduct our study, focusing on {n} primary sections: {a}, {b} and {c}."
- [P46-P47] H1 + Fig 4 reading | template: "There will be improvement in {DV} with {treatment} on compared to {treatment} off for players with {condition}." + "Figure {N} depicts the hypothesis that if {technique} is not used (left), ..."
- [P48-P49] H2 + Fig 5 reading | template: "For players having {condition}, {technique} will result in better {DV} for {subgroup} compared to {baseline}."
- [P50-P52] H3 + Fig 6 + mechanism | template: "Avoiding {X} for {technique} will result in a better {DV}." + "Figure {N} depicts the hypothesis that {A} will provide improved QoE over {B}."
- [P53-P55] two-study plan with ordering rationale | template: "To test our hypothesis, we conducted two separate user studies. ... {Risk} may be detrimental to player experience. Therefore, we first evaluate {..}. Another second user study was conducted to study {..} alongside QoE."
### 3.1.1 Overview (3.1 Zombiefield, single player) - name game, engine, purpose, hypotheses tested
- [P56] game intro | template: "{Game} is a single player first person shooter developed with {engine} to study {technique}. Our goal with {Game} was to test hypothesis {i} and {j}."
### 3.1.2 Gameplay - game rules with exact numbers
- [P57-P58] enemies, health, spawn probabilities | template: "{Game} has {types}. ... The player has {n} health ... {Event} occurs in cycles, each lasting between {a} to {b} seconds ... there's a {p}% chance of {..}."
- [P59] demo link | template: "A video of the game can be found here: {URL}"
- [P60-P61] animation rig + weapon | template: "{Game} uses a custom-built {component} to control {..}. This makes {..} procedural. The gun used in {Game} is {weapon}."
- [P62] scoring | template: "Player's score increases by {n} point as {..}. When player kills any zombie, {m} points are awarded. However, if the player dies, the score resets back to 0."
- [P63-P64] controls + text UI -> Fig 7 | template: "Player was able to {verbs}. ... The game has text based UI for {list}. These are shown in Figure {N}."
### 3.1.3 Latency Simulation (extracted as "3.2.3") - input-queue mechanism with flowchart
- [P65-P68] step-by-step mechanism | template: "We added functionality to simulate latency in game by introducing input delay to all player actions. Figure {N} shows {process}. ... These input queues are checked every tick."
- [P69-P72] artifact: Fig 8 flowchart box labels
### 3.1.4 Simulating Fixed Time Delay Conditions - reuse queue for fixed condition
- [P73] reuse | template: "To simulate {condition} in {Game}, the {mechanism} was used. As the queue can dynamically take in any latency ..., we were able to {..}."
### 3.1.5 Adaptive Time Delay - define ATD and raycast trigger
- [P74] definition + trigger | template: "{Technique} is an improvement over {baseline} aimed at providing {goal}. This system is designed to only activate during {..} ... In {Game}, this activation is done by {..}. Otherwise, time delay is kept off."
### 3.1.6 Adaptive Time Delay Activation System - onset modes and what each buys
- [P75-P76] modes, purposes, admitted limit | template: "In {Game}, the activation of {system} can be {m1}, {m2} or {m3}, depending on the desired effect. ... {m2}, on the other hand, can be used to {..}. ... As {Game} is a single player game, we had no way of assessing fairness."
### 3.1.7 Configuration Files - every parameter as a bullet glossary
- [P77] intro | template: "There were two types of configuration files that controlled various aspects of {Game} gameplay. ... These configs are:"
- [P78-P93] global .ini bullets then per-round .csv columns | template: "• {ParamName} – {what it controls}." / "Each row in that file represented a possible round setting."
### 3.1.8 Logging System - one bullet per log file
- [P94-P95] purpose + count | template: "A logging system was developed to collect performance data in the back end as well as in game QoE survey answers. The logging system generated {n} files in each session. They are:"
- [P96-P99] log bullets | template: "• {LogName} logs {metrics} ... Each row of this file is created whenever {event}." + "Most of the data analysis was done using this log file."
### 3.1.9 Experiment Design - condition groups (Table 1) + post-round questions
- [P100-P103] groups | template: "Table {N} outlines {..}. The Base group provided a baseline assessment with no delay ... Group 1, labeled {name}, experienced {..}. Groups 4 and 5 explored {..}."
- [P104-P108] round structure + two questions (P107-P108 table artifacts) | template: "Players played fixed length rounds. After the round ended, players were asked two questions regarding their experience in that round. They are: • Rate your {construct} for this round - (1) {low} to (5) {high} ..."
### 3.1.10 User Study - study team, recruitment/compensation, collected data, procedure
- [P109-P110] attribution to undergraduate project team [22] | template: "A User study using {Game} experimental config was conducted and finalized by {team} [N]."
- [P111] recruitment, scheduling, compensation | template: "Users were recruited from majors in {list}. A {tool} link was provided for scheduling participation times. Participants were offered {credit} and a chance to win a ${amt} gift card ..."
- [P112-P118] collected data as run-in labeled items | template: "{Label}: {what was collected} to understand {..}."
- [P119] procedure chronology | template: "Procedure: ... Each session began with {consent}, followed by {survey}. ... This was followed by a {k}-minute practice round ... participants completed {n} rounds, each lasting {s} seconds ... Each session lasted {m} minutes."
### 3.1.11 Hardware Used - spec list, then measured input latency
- [P120-P121] spec inventory | template: "The experimental system was equipped with top-tier hardware, including {GPU}, {CPU}, and {RAM}. Storage was handled by {SSD} ... visual output was provided by a {monitor} {Hz} Hz monitor."
- [P122] latency stats | template: "The input latency of the hardware was measured {10} times, yielding an average latency of {m} ms. The measurements ranged from a low of {a} ms to a high of {b} ms, with a standard deviation of {s} ms."
### 3.2 Last Stand – Two Player Study + 3.2.1 Overview - goal, hypotheses, engine; feature list
- [P123-P124] goal | template: "The goal of this two player study is to study {technique} effect on {A} and {B}. This study also evaluated all {n} hypotheses. A multiplayer game called {Game} was built using {engine} to support this study."
- [P125] features, harness, logs | template: "{Game} has {features}. The game has a configurable experimental harness which was used to setup our experiment."
### 3.2.2 Gameplay - rules, weapon choice, animation, controls, map, UI, scoring, video
- [P126] format + respawn + invincibility | template: "Players were pitted against each other in a 1v1 setting with rounds of {mode}. ... There is also {t} seconds of {..} on respawn, which is indicated by {..}."
- [P127] weapon restriction | template: "Although the main game had {..}, for our study we chose {weapon} with {n} bullets and {..}."
- [P128-P130] animation framework [23], controls, map | template: "The {framework} [N] was used to animate {..}. ... For our study, the players were able to {verbs}. ... The gameplay takes place in {setting} ..."
- [P131] UI by color/position -> Fig 10 | template: "{Color} indicators light up when {..}. For example, {..}. Figure {N} shows a screenshot of {Game}, highlighting some of its UI elements stated above."
- [P132] scoring | template: "For each confirmed hit, players get {a} point, headshots are {b} points and kills are {c} points."
- [P133] timestamped video walkthrough | template: "A video of the game can be found here: {URL}. The video demo illustrates {..}. Starting from {m:ss}, {..}. At {m:ss}, {..}."
### 3.2.3 Networking and Latency Simulation (heading inferred) - netcode, tick rate, input delay
- [P134] stack | template: "{Netcode} was used to enable client server networking in {Game}. ... The server runs at a fixed ticket [sic] rate of {60}hz. The client framerate is uncapped."
- [P135] latency method reused | template: "After basic networking we implemented ways of simulating latency conditions in game. ... This procedure of adding input delay is identical to {G1} as shown in Figure {N}."
### 3.2.4 / 3.2.4.1 Implementing Time Delay: Fixed Time Delay - diagram walkthrough with concrete latencies
- [P136-P139] | template: "In Figure {N}, player 1 has a network latency of {100}ms, while player 2 has a network latency of {200}ms. To mitigate the unfairness caused by these differences in latency, ... both players have a level playing field ..."
### 3.2.4.2 Adaptive Time Delay - definition, Fig 13 example, head-to-head ray
- [P140-P141] definition + purpose | template: "{Technique} is a technique that adjusts {..} during gameplay based on {..}. It activates to {..} when players interact and turns off when they do not ... (as shown in Figure {N}) ..."
- [P142] trigger mechanics + contrast with game 1 | template: "The system was only activated when {..}, which is determined by {..}. If the ray does not intersect ..., If the ray does intersect ... Unlike {G1}, ..."
### 3.2.4.3 Adaptive Time Delay Activation System - gradual vs abrupt with timescales
- [P143-P144] | template: "In {Game}, the activation ... can be gradual or abrupt depending on the desired effect. Gradual ... (within a few seconds) ... Abrupt activation, on the other hand, ... (within a few frames) ..."
### 3.2.5 Log System - three logs per client, near-copy of 3.1.8
- [P145-P149] reused text | template: "The logging system generated {n} files in each session for each client. They are: • {LogName} logs {..} ..."
### 3.2.6 User Study - design summary, Table 2 semantics, condition bullets, questions, ethics, procedure
- [P150] design summary | template: "This user study provides an evaluation of the impact of {X} on {Y}. The main comparison was between {A} and {B} ... Our user study had {1} practice round and {20} rounds with different sets of latency configurations."
- [P151] Table 2 + parameter semantics | template: "Table {N} lists the experimental configurations that were used. Here the {param} indicates {..}. So, when {..}, it works as {..}. For increase (or decrease) rate of {2000}, {formula} ..."
- [P152-P156] condition glossary | template: "• {Condition}: {definition}. (Row {i},{j})"
- [P157-P159] repetitions, total rounds, two questions | template: "These conditions were repeated twice for both players, with a practice round in the beginning, making a total of {n} rounds each lasting {s} seconds."
- [P160-P163] IRB, recruitment, consent, survey, reaction test, briefing, duration | template: "The user study for {Game} was approved by the IRB. ... Afterwards they played {n} rounds with each other, which lasted about {m} minutes."
### 3.2.15 [sic] Hardware Used - client specs + Reflex-measured latency
- [P164-P166] | template: "Both of the clients used a system was equipped with {GPU}, {CPU}, and {RAM}. ... The input latency of the hardware was measured {10} times using {tool} ..., yielding an average latency of {m} ms."
### 4 Results (chapter opener) - announce four aspects
- [P167-P168] | template: "This chapter presents an analysis of user studies for {G1} and {G2}, focusing on four primary aspects: {a}, {b}, {c}, and {d}."
### 4.1.1 / 4.1.2 Zombiefield and Last Stand User Study (demographics) - N, exclusions, sessions, table, gamer remark
- [P169] | template: "For the {Game} study, {N} participants completed the study but {k} user sessions were discarded due to {reason}. Table {N} summarizes the demographics of the users analyzed. Numeric values are means with standard deviation in parentheses."
- [P170-P171] | template: "A total of {N} users participated in the {Game} user study. ... The average age of the participants was about {x} years (M={m}, SD={s}), with a range of {a} to {b} years ... typical of experienced gamers."
### 4.2.1 Quality of Experience – Zombiefield - mean/CI plot, then CDF, each read in prose
- [P172] figure anatomy | template: "Figure {N} illustrates player QoE across latencies of {l1}, {l2}, ... for both {A} and {B}. The X axis shows {..}, and the Y axis shows {..}. The plot shows mean QoE value with a 95% confidence interval. The green line represents {A} and the blue {B}."
- [P173] one-sentence takeaway | template: "From the graph {technique} provides better QoE, as per the mean values for latencies above {X} ms."
- [P174] CDF anatomy + reading | template: "Figure {N} shows the cumulative distribution function (CDF) of QoE. There are two lines in the graph: one for {A} ({color}) and the other for {B} ({color}). The {color} line is mostly to the right ..., which means {..}."
### 4.2.2 Quality of Experience – Last Stand - same axes as earlier figure, takeaway
- [P175] | template: "Figure {N} shows player reported {DV} for {conditions}. The axes of the data presented are the same as Figure {M} but refer to the {Game} game. ... This suggests that {..}."
### 4.3 Fairness (4.3.1 Accuracy; 4.3.2 Score, inferred) - Last Stand only; two-panel unfair vs ATD readings
- [P176-P177] scope note | template: "For {Game}, we can evaluate fairness between the participants. All the results in the subsections are from the {Game} user study."
- [P178] two-panel anatomy | template: "In Figure {N}, player {DV} is shown as a mean with a 95% confidence interval. The X axis is {..} and the Y axis is {..}. Here On left, {..}. On the right {..}."
- [P179] unfair-panel reading | template: "In the case where one player had {..} and the other had a fixed {X} ms of latency, there is a noticeable difference in {DV}. The player with higher latency had significantly lower {DV}, indicating that ..."
- [P180] ATD-panel reading | template: "The graph on the right, compares {A} to {B}. The {DV} difference between these two groups is small, indicating that {technique} helps make the game fairer for the players."
- [P181] parallel figure, second metric | template: "Figure {N} shows results for similar conditions as Figure {M}, but for {DV2} instead of {DV1}. There is a consistent trend ... On the contrary the graph on the right indicates that ..."
### 4.4 Comparison of Adaptation Strategies (4.4.1 Zombiefield; 4.4.2 Last Stand) - onset variants vs fixed delay
- [P182] frame | template: "In both of our studies we had different types of {technique} based on {..}. The following results show comparison between these adaptation strategies."
- [P183-P184] extension of earlier figure | template: "Figure {N} is similar to Figure {M}, but instead of just showing {A} and {B}, all the other types of {technique} results are also shown here. {Variant} provides the best QoE, especially above {X} ms of latency."
- [P185] QoE at two latencies | template: "Figure {N} compares the QoE between {A} and {B} with {C}. At a latency of {X} ms, {A} provides better QoE than {B}. However, the difference between the two is less noticeable at {Y} ms. This suggests that ..."
- [P186] performance counterpoint + attribution | template: "Figure {N} shows the performance scores under the same conditions. ... Overall, while {A} may slightly enhance QoE, it may have reduced game fairness. This could be attributed to {mechanism} ..."
### 4.5 Comparison with Previous Work - recap prior study, show its plot beside ours, parallel conclusion
- [P187-P188] prior study recap | template: "Our findings related to {DV} in {Game} can be directly compared with a study done by {Author} et al. studying {..} [N]. They {method}."
- [P189-P191] side-by-side anatomy + parallel conclusion | template: "Figure {N} shows their graph on the left ... On the right is our graph which is identical to Figure {M} (left) but scaled to {X} ms on the X axis. ... Both studies show {..}."
### 4.6 Summary - restate results with scope qualifiers
- [P192-P193] | template: "Based on the results {technique} improved {DV} compared to {baseline} in two FPS games, {G1} and {G2} for latencies above {X} ms. ... This suggests that {technique}, especially when {..}, can make games more {..}."
### 4.7 Limitations - player count, network realism, skill gaps, weapon, map
- [P194] | template: "One of the main limitations of our study is that we couldn't test {..}. ... Network conditions used in both studies were simulated, and we did not implement {..}. ... Moreover, we also had only {..}."
### 5 Conclusion (heading inferred) - abstract-like recap: problem, remedy cost, proposal, studies, findings
- [P195] problem + remedy trade-off | template: "Network latency significantly impacts {..} in {genre} games. To address unfairness, {technique} adds {..}. This can make the game fairer but it degrades {..}."
- [P196] proposal | template: "We propose {technique} with adds latency to {..} only when {..}. This has the potential to make {..}."
- [P197-P198] studies, procedure, findings | template: "A {N} person study was conducted with {G1} to evaluate {..}. Another {M} person study was conducted with {G2} ... After analyzing the result, we found that {..} performs slightly better than the other techniques, in terms of QoE."
### 6 Future Work (6.1 Short Term; 6.2 Medium Term; 6.3 Long Term) - horizon-ordered extensions grounded in own limitations
- [P199-P202] frame + horizon definitions | template: "{Technique} in both studies showed promising results. However, its effectiveness can be further evaluated. ... Future work is split into • Short term - {..}. • Medium term - {..}. • Long term - {..}."
- [P203] tune smooth ramp | template: "Results suggest that {variant} provides better QoE ... We can further evaluate this adaptation strategy by {..}. Our implementation of {variant} is linear. We could use {..}."
- [P204] better detection | template: "In both of our studies, we shot only one ray to {..}. This detection method is very efficient, but it may have issues {..}. In future work, this detection method can be further improved by {..}."
- [P205] larger modes, area of interest, weapons | template: "Our multiplayer study using {Game} has a {format} format. Larger game modes such as {list} involve {..}. In these scenarios, {idea} could allow for {..}."
- [P206] other genres | template: "We used {n} {genre} games to evaluate {..}, in our studies. Our long-term goal can be to test {..} for other genres of multiplayer games, such as {list}."
- [P207] combine with other techniques | template: "We did not use any other {techniques} in our studies. ... {Technique} could be combined with {..} to enhance player experience."
## 3. Signature phrasing (verbatim quotes, each <= 25 words, with [P#])
**Section openers**
- "The video gaming industry has seen significant growth in recent years, with the number of video gamers increasing from" [P4]
- "This chapter presents the methodology used to conduct our study, focusing on 3 primary sections: hypothesis, single player user study and multi-player user study." [P45]
- "This chapter presents an analysis of user studies for Zombiefield and Last Stand, focusing on four primary aspects:" [P167]
**Paragraph openers**
- "To mitigate these issues, various latency compensation techniques are introduced in games." [P24]
- "To test our hypothesis, we conducted two separate user studies." [P53]
- "Our findings related to fairness in Last Stand can be directly compared with a study done by Zander et al. studying fixed time delay [16]." [P187]
**Transitions**
- "However, time delay has the disadvantage that, increasing the latency of a player with low latency degrade their gaming experience, making the game less enjoyable." [P9]
- "Thus, we have two primary research areas to explore." [P12]
- "However, a significant drawback of this approach is its negative impact on response time, which can degrade quality of experience." [P43]
**Introducing figures/tables**
- "Increasing latency leads to reduced responsiveness, as shown in Figure 2." [P20]
- "Figure 6 depicts the hypothesis that smooth adaptive time delay will provide improved QoE over abrupt adaptive time delay." [P51]
- "Table 3 summarizes the demographics of the users analyzed. Numeric values are means with standard deviation in parentheses." [P169]
- "The X axis shows the latency, and the Y axis shows the reported QoE where a higher score means the player had a better experience." [P172]
**Reporting results and numbers**
- "From the graph adaptive time delay provides better QoE, as per the mean values for latencies above 50 ms." [P173]
- "When the players had adaptive time delay, they reported a better QoE compared to fixed time delay especially at the higher latency ranges." [P175]
- "The accuracy difference between these two groups is small, indicating that adaptive time delay helps make the game fairer for the players." [P180]
- "However, the difference between the two is less noticeable at 100 ms." [P185]
**Statistical reporting**
- "The average age was 20 (M=20.2, SD=3.8) years, ranging from 17 to 37 years and 36 of them were male with 6 female." [P169]
- "In Figure 18, player accuracy is shown as a mean with a 95% confidence interval." [P178]
- "The input latency of the hardware was measured 10 times, yielding an average latency of 26.2 ms." [P122]
- "The measurements ranged from a low of 20 ms to a high of 32 ms, with a standard deviation of 3.2 ms." [P122]
**Describing the game/system**
- "there's a 50% chance of spawning three weak (non-networked) zombies, which are the slowest and have 2 HP each" [P58]
- "Rays from the players chest are fired to all the networked zombies, and if any of those rays are unobstructed, the game activates time delay." [P74]
- "For increase (or decrease) rate of 2000, frame time * 2000 is added to the base latency per game tick until the latency reaches max." [P151]
- "The server runs at a fixed ticket rate of 60hz. The client framerate is uncapped." [P134]
**Describing procedure/participants/hardware**
- "Players played fixed length rounds. After the round ended, players were asked two questions regarding their experience in that round." [P104]
- "Participants were offered credits for playtesting and a chance to win a $10 gift card either through high scores or a raffle." [P111]
- "This was followed by a 4-minute practice round to familiarize them with the game mechanics." [P119]
- "These conditions were repeated twice for both players, with a practice round in the beginning, making a total of 21 rounds each lasting 80 seconds." [P157]
**Citing prior work**
- "Paik et al. implemented incoming delay or waiting period to their server based and adjusted it based on the player count and their proximity." [P34]
- "The study found that their implementation of time-delay led to an increase in fairness among players [17]." [P38]
- "Studies have shown that this technique can enhance both the quality of experience by 20% [15] and player performance by 50% [14]." [P28-P29]
- "Unlike many other studies that have evaluated their methodology using pre-existing games or third-party software and computer simulations, we developed our own game" [P44]
**Hedging/limiting**
- "This suggests that for higher latencies, smooth adaptive time delay may be preferable over abrupt adaptive time delay." [P185]
- "Overall, while adaptive smooth may slightly enhance QoE, it may have reduced game fairness." [P186]
- "As Zombiefield is a single player game, we had no way of assessing fairness." [P75]
**Limitations**
- "One of the main limitations of our study is that we couldn't test our technique in scenarios where more than two players ..." [P194]
- "Network conditions used in both studies were simulated, and we did not implement network jitter, packet loss or dynamically changing latency." [P194]
- "Moreover, we also had only one type of map designed which only promoted close combat" [P194]
**Future work**
- "Adaptive time delay in both studies showed promising results. However, its effectiveness can be further evaluated." [P199]
- "Short term - immediate parts of the work that could be started." [P200]
- "In future work, this detection method can be further improved by shooting multiple rays, to cover the entirety of the opponent." [P204]
**Conclusion closers**
- "This suggests that adaptive time delay, especially when applied smoothly, can make games more enjoyable compared to fixed time delay ..." [P193]
- "After analyzing the result, we found that smooth adaptive time delay performs slightly better than the other techniques, in terms of QoE." [P198]
**Abstract sentences** (abstract absent from extraction; abstract-like lines from Introduction/Conclusion)
- "Network latency significantly impacts player experience degrading fairness and responsiveness in first-person shooter games." [P195]
- "We propose adaptive time delay with adds latency to the low latency player only when they have a chance of interacting with each other." [P196]
- "Analysis of the results show promising results where adaptive time delay improved player QoE over fixed time delay in both studies when latency was high" [P14]
## 4. Figures and tables
- Fig 1 | 2 Background | diagram: server with 4 players at different distances, RTT labels in ms | "Latency due to geographic location of players." noun-phrase fragment, title-like, final period | "Figure 1 shows 4 players on a client-server network model with different latencies due to their geographic location." [P18] | p.7, after ref (inferred)
- Fig 2 | 2 Background | timing diagram: shot input -> server verification -> confirmation | "Response time with client-server latency." fragment, period | "Increasing latency leads to reduced responsiveness, as shown in Figure 2." [P20] | p.8, after ref
- Fig 3 | 2 Background | diagram: server NPC seen at different positions by 200 ms and 20 ms clients | "Inconsistency in game world due to latency." fragment, period | "as illustrated in Figure 3" [P21] | p.8, with Fig 2
- Fig 4 | 3 Hypotheses | conceptual (non-data) two-panel line chart (viewed): straight idealized lines, Score 0-120 vs Latency (ms) 0-200, arrowed axes; No Delay / Adaptive Time Delay blue, Fixed Delay green | "Performance difference between players with no delay versus fixed delay and adaptive time delay versus [fixed delay]." fragment with "versus" | "Figure 4 depicts the hypothesis that if adaptive time delay is not used (left), players with high latency differences may" [P47] | directly below referencing paragraph (crop shows its tail "difference in latency.")
- Fig 5 | 3 Hypotheses | conceptual chart (not viewed; hypothesis style) | "Improvement of player experience due to adaptive time delay." | "Figure 5 depicts the hypothesis that with regular time delay, the player who had lower latency, will have higher latency" [P49] | p.12, after ref
- Fig 6 | 3 Hypotheses | conceptual QoE chart: adaptive smooth, adaptive abrupt, fixed (not viewed) | "QoE for adaptive smooth, adaptive abrupt and fixed delay." | "Figure 6 depicts the hypothesis that smooth adaptive time delay will provide improved QoE over abrupt adaptive time delay." [P51] | p.12, under Fig 5
- Fig 7 | 3.1.2 | in-game screenshot with text UI | "Zombiefield in game screenshot." | "These are shown in [Figure 7]" [P64] | p.14
- Fig 8 | 3.1.3 | flowchart of input queue ("Input put into Queue", "Queue checked each tick", "Queue has Input value and time to execute") | "Latency Simulation for Player Inputs." Title Case | "Figure 8 shows the latency simulation process." [P65]; miscited as "figure 6" [P75] and "Figure 6" [P144] | p.14, same page as ref
- Fig 9 | 3.1.5 | paired screenshots, ray clear vs blocked | "Time Delay Activated (Left) versus Time Delay Deactivated (Right)." Title Case, capitalized panel tags | no numbered reference in extraction | p.15
- Table 1 | 3.1.9 | per-round config table (before/after TD latency, ADT kick-in/let-off, TD stay on/off; inferred from P87-P93, P107-P108) | "Zombiefield experimental configurations." | "Table 1 outlines the specific latency values assigned to different rounds, as well as values affecting how adaptive time delay is implemented." [P100] | p.18
- Fig 10 | 3.2.2 | annotated screenshot of UI | "Last Stand screenshot." | "Figure 10 shows a screenshot of Last Stand, highlighting some of its UI elements stated above." [P131] | p.21, after ref
- Fig 11 | 3.2.4.1 | client-server diagram, player 1 at 100 ms vs player 2 at 200 ms | "Server and client model without time delay." | "In Figure 11, player 1 has a network latency of 100ms, while player 2 has a network latency of 200ms." [P138-P139] | p.22
- Fig 12 | 3.2.4.1 | same diagram with added delay (before/after pair) | "Server and client model with time delay." | no numbered reference in extraction | p.22, under Fig 11
- Fig 13 | 3.2.4.2 | paired views, line of sight open vs blocked | "Players can interact (left); players cannot interact (right)." semicolon, lower-case tags | "(as shown in Figure 13), time delay is activated" [P140] | p.23
- Fig 14 | 3.2.4.2 | paired screenshots of head-to-head ray | "Ray shot from head for Time Delay Enabled (Left) versus Time Delay Disabled (Right)." | no numbered reference in extraction | p.23, under Fig 13
- Table 2 | 3.2.6 | full-grid table (viewed): spanners "Player 1"/"Player 2"; columns "Base Latency", "Max Latency", "ATD Increase Rate", "ATD Decrease Rate"; values 0/100/200, 2000; "." row + italic note "Player 1 and Player 2 configuration values swapped" | "Experimental Parameters for Last Stand Clients." Title Case | "Table 2 lists the experimental configurations that were used." [P151] | p.24
- Table 3 | 4.1.1 | one-row demographics table (viewed); headers carry scales/units "General Gaming Skill (1-5)", "Reaction Time (ms)"; cells "3.7 (0.9)", "2.9 (1.1)", "195.6 (24.1)" | "Zombiefield participant demographics." | "Table 3 summarizes the demographics of the users analyzed." [P169] | p.26
- Table 4 | 4.1.2 | same format, adds FPS hours | "Last Stand participant demographics." | "Table 4 summarizes the participants demographics." [P170] | p.27
- Fig 15 | 4.2.1 | line plot (viewed): mean QoE with 95% CI error bars at 0/50/100/150 ms; Fixed Delay green dash-dot, Adaptive Time Delay navy dashed, shared 0 ms point magenta, points dodged horizontally; y "Quality of Experience (QoE)" 1-5; legend lower-left; boxed matplotlib axes | "QoE comparison between adaptive time delay and fixed delay for Zombiefield." | "Figure 15 illustrates player QoE across latencies of 0 ms, 50 ms, 100 ms, and 150 ms for both fixed and adaptive time delays." [P172] | p.27, after ref
- Fig 16 | 4.2.1 | empirical CDF (viewed): x "Quality of Experience (QoE)" 1-5, y "Cumulative distribution" 0-1; green fixed vs navy ATD; legend upper-left | "CDF of QoE for adaptive time delay and fixed delay." | "Figure 16 shows the cumulative distribution function (CDF) of QoE." [P174]; text says "The green line is mostly to the right" but the plot shows ATD to the right | p.28
- Fig 17 | 4.2.2 | mean QoE with 95% CI vs latency: no latency, fixed, ATD (not viewed) | "QoE comparison between adaptive time delay and fixed delay for Last Stand." | "Figure 17 shows player reported quality of experience (QoE) for no latency, fixed latency and adaptive time delay." [P175] | p.28
- Fig 18 | 4.3.1 | two-panel line plots (viewed): "Accuracy (%)" 0-45 vs "Latency (ms)" 0/100/200, mean with 95% CI; left No Delay blue vs Fixed Delay green; right ATD blue vs Fixed Delay green | "Accuracy for no delay versus fixed delay (left) and adaptive time delay versus fixed delay (right)." | "In Figure 18, player accuracy is shown as a mean with a 95% confidence interval." [P178] | p.29
- Fig 19 | 4.3.2 | same two-panel layout for score | "Score for no delay versus fixed delay (left) and adaptive time delay versus fixed delay (right)." | "Figure 19 shows results for similar conditions as Figure 18, but for score instead of accuracy." [P181] | p.29, under Fig 18
- Fig 20 | 4.4.1 | multi-line mean/95% CI QoE: ATD smooth, instant, keep on/off, fixed (not viewed) | "QoE for Adaptive time delay smooth, instant and keep on/off with fixed delay." | "Figure 20 is similar to Figure 15, but instead of just showing fixed time delay and adaptive time delay, all the other types" [P183] | p.30
- Fig 21 | 4.4.2 | mean/95% CI QoE: ATD abrupt, ATD smooth, fixed | "QoE for adaptive time delay abrupt and smooth with fixed delay." | "Figure 21 compares the QoE between adaptive abrupt and adaptive smooth with fixed time delay." [P185] | p.30
- Fig 22 | 4.4.2 | mean/95% CI score, same conditions | "Score for adaptive time delay abrupt and smooth with fixed time delay." | "Figure 22 shows the performance scores under the same conditions." [P186] | p.31
- Fig 23 | 4.5 | side-by-side: prior paper's plot (mean kill rate, 99% CI, red no latency vs blue fixed) left; own score plot rescaled to 400 ms right | "Performance comparison between no delay versus fixed delay for Zandar et al. (left) and Last Stand (Right)." (author misspelled; mixed tag case) | "Figure 23 shows their graph on the left, which has SAGLU disabled." [P189] | p.31
- Fig 24 | 4.5 | same pairing with regular time delay enabled | "Performance comparison between regular time delay versus fixed delay for Zandar et al. (left) and Last [Stand (Right).]" | "Figure 24 is similar to Figure 23 but with regular time delay enabled." [P191] | p.32
## 5. Numbers, units and statistics conventions
- ms spacing inconsistent: "25ms" [P17], "200ms" [P22], "100ms" [P139], "100-200ms" [P42] vs "26.2 ms" [P122], "above 50 ms" [P173], "fixed 200 ms of latency" [P179]; axis label "Latency (ms)".
- Frequency: "240 Hz monitor" [P121], "set to 360 Hz" [P165], "500Hz Gaming Monitor" [P165], "60hz" [P134].
- Percent attached to number: "10.2% annual growth rate" [P5], "player accuracy by 2% [7]" [P26], "by 5% for up to 150 ms of latency" [P31], "50% chance" [P58]; "accuracy as percentage" [P178], axis "Accuracy (%)".
- Money: "$56 billion USD in 2021" [P5], "$132 billion USD by the year 2030" [P5], "$10 gift card" [P111].
- Digits for most counts, even below ten: "4 players" [P18], "4 classes" [P24], "3 primary sections" [P45], "4 files" [P95], "3 user sessions" [P169], "1 practice round and 20 rounds" [P150]; words sometimes: "two separate case studies" [P12], "six predetermined spawn points" [P126] vs "6 spawn points" [P130], "four primary aspects" [P167], "ten-round reaction time test" [P116] vs "measured 10 times" [P122].
- Durations: "16 rounds, each lasting 75 seconds" [P119], "4-minute practice round" [P119], "Each session lasted 20 minutes." [P119], "about 30 minutes" [P163], "1.5 seconds of invincibility period" [P126], "(within a few frames)" [P143].
- Mean/SD inline with no spaces around "=", rounded value first: "The average age was 20 (M=20.2, SD=3.8) years" [P169], "about 24 years (M=24.6, SD=4.9)" [P170]; tables use "mean (SD)": "3.7 (0.9)", "195.6 (24.1)" (Table 3); "Numeric values are means with standard deviation in parentheses." [P169, P170].
- Hardware latency trio (mean, range, SD): "yielding an average latency of 31.27 ms. The measurements ranged from a low of 23.7 ms to a high of 36.3 ms" [P166]; decimals vary (1-2 places).
- CIs are graphical only, never numeric: "The plot shows mean QoE value with a 95% confidence interval." [P172], "Points are mean values and with 95% confidence interval." [P172]; prior work "with 99% confidence interval" [P189].
- No tests, p-values or effect sizes; "significant" used without a test: "had significantly lower accuracy" [P179], "scored significantly lower" [P181]; magnitude words instead: "noticeable difference in accuracy" [P179], "is small" [P180], "remains largely unchanged" [P186], "slightly better" [P198].
- Scale anchors: "(1) Low to (5) High" [P105], "(1) Very Laggy to (5) Very Smooth" [P158], "(1 low to 5 high)" [P169]; binary "(Yes/No)" [P106, P159]; formula in prose "frame time * 2000" [P151]; "2500 participants" and "100x100" [P35]; "1v1" [P55, P126].
## 6. Notable absences (things this paper never does)
- No abstract in the extracted text (P1 is a TOC dot leader); the Conclusion [P195-P198] carries the abstract-like summary.
- No inferential statistics: no p-values, test statistics, ANOVA/t-tests, regressions, effect sizes; claims rest on mean/95% CI plots and one CDF.
- No numbered RQs and no bulleted contributions list; hypotheses are never revisited or marked supported/refuted in Results.
- The Yes/No items ("Was this experience acceptable?", "Was the round fair?") are collected but never analyzed; Zombiefield performance logs are never reported.
- No round-order randomization, Latin square, power analysis or pilot is described (only the Player 1/Player 2 swap).
- No curve or model fits (no QoE-vs-latency regression), no per-skill or per-participant breakdowns.
- No (a)/(b) subfigure letters ("(left)"/"(right)" instead), no equations, pseudocode, footnotes, or data/code availability statement.
- No separate Discussion chapter: interpretation sits beside each figure; 4.6 Summary and 4.7 Limitations close the Results chapter.
- Cross-references unchecked: Fig 8 cited as "Figure 6" [P144], "identical to Figure 22 (left)" [P190] (no left panel), "Zandar" in captions vs "Zander" in text, heading "3.2.15".
## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style (each rule concrete and checkable)
1. Open Chapter 1 with an industry-size sentence ("{metric} increasing from {X} in {year} to {Y} in {year} [N]", "$N billion USD"), then narrow: genre -> client-server architecture -> latency definition -> problem -> existing technique -> "However, {technique} has the disadvantage that ..." -> "We propose {X} as a potential improvement over {Y}"; end with "This report is structured as follows: Chapter 2 ...".
2. Define each core term as "{Term} is the delay between ..." or "... is the time it takes for ..." before discussing it; illustrate each latency effect with its own schematic, introduced "as shown in Figure N" / "as illustrated in Figure N", with a two-value ms example (200ms vs 20ms).
3. Organize background by the four classes "feedback, prediction, world adjustment and time manipulation [6]", one paragraph per class opening "{Class} offers/involves/alters/indicates ...", with percent gains plus citation ("by 20% [15]").
4. Related work: one paragraph per prior system opening "{Author} et al. implemented/used/utilized/tested ...", ending "They found that ..." / "The study found that ... [N]"; then a synthesis ("widely recognized ... However, a significant drawback ...") and a differentiation ("While {Author} et al have previously investigated ...", "Unlike many other studies ..., we developed our own game").
5. State each hypothesis as a standalone "will result in better player experience" sentence, followed by an idealized (non-data) line chart of Score or QoE vs "Latency (ms)" and the sentence "Figure N depicts the hypothesis that ...".
6. Give each custom game the subsection sequence Overview -> Gameplay -> Latency Simulation -> Fixed/Adaptive Time Delay -> Activation System -> Configuration/Log System -> Experiment Design/User Study -> Hardware Used, with exact rule numbers (HP, spawn %, points per hit/headshot/kill, tick rate) and "A video of the game can be found here:".
7. Document configs and logs as bullet glossaries ("• {Name} – {definition}", "• {LogName} logs {metrics} ... Each row of this file is created whenever {event}") and add "Most of the data analysis was done using this log file."
8. Hardware Used: list GPU, CPU, RAM, storage, keyboard/mouse, monitor with refresh rate, then "The input latency of the hardware was measured 10 times, yielding an average latency of X ms. The measurements ranged from a low of A ms to a high of B ms, with a standard deviation of S ms."
9. Demographics per study: "{N} participants completed the study but {k} user sessions were discarded due to ..."; "Table N summarizes ..."; "Numeric values are means with standard deviation in parentheses."; age "(M=24.6, SD=4.9), with a range of 19 to 38 years"; skills "(1 low to 5 high)"; end "typical of experienced gamers".
10. Give every results figure a prose anatomy (X axis, Y axis, "mean ... with a 95% confidence interval", "The green line represents fixed time delay and the blue ... adaptive time delay"), then a one-sentence takeaway starting "From the graph ..." or "This suggests that ..."; state differences with "noticeable", "small", "slightly", never with p-values.
11. Plot style: matplotlib line plots, markers + 95% CI error bars at the tested latencies (0/50/100/150 or 0/100/200 ms), fixed delay green dash-dot vs adaptive/no delay blue dashed, shared 0 ms point, two-panel left/right comparisons, a CDF for QoE; captions are short title-like noun phrases ending in a period with "(left)"/"(right)" tags.
12. Results order: demographics -> QoE per game -> fairness (accuracy, then score) -> adaptation strategies -> comparison with previous work (their plot beside yours, "scaled to 400 ms") -> Summary -> Limitations (player count, "network jitter, packet loss", skill gaps, one weapon, one map); then Conclusion recap and Future Work as "Short term" / "Medium term" / "Long term" bullets.
