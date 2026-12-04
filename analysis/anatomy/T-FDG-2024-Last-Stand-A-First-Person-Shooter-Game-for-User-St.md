# Anatomy: Last Stand - A First Person Shooter Game for User Studies on the Effects of Network Delay on Players (T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St)

## 1. Study type and thinking process
- Study type: tool/demo + system/implementation. This is a short FDG 2024 demo paper (15 paragraphs, one figure on p. 2) with a companion demo video. A preliminary user study is shown only to illustrate the kind of data the tool produces.
  - Demo-paper recipe (the order of sections): context and harm -> research gap -> tool gap -> requirements list -> artifact features mapped to the requirements -> "we have used it" + open source -> timestamped video walkthrough -> implementation (networking, how delay is injected) -> configuration how-to -> example results figure -> 2-sentence summary.
- Research questions / goals (verbatim if stated, else inferred and marked "inferred"):
  - No RQs or hypotheses are stated.
  - Purpose (verbatim): "specifically designed to study the impacts of latency and latency compensation techniques on player performance and QoE" [P5].
  - Goal (inferred): give latency researchers an open-source, configurable client-server FPS so they stop "reinventing the wheel" [P3].
  - Results goal (verbatim): "The results are meant to illustrate a type of data and analysis that can come from user studies using Last Stand" [P12].
- Motivation chain:
  - Context: FPS games need split-second decisions. Delay makes them "less enjoyable and unfair [3]", comes from local devices or the network, and degrades performance and experience [2, 5]. Unequal delays create unfair advantages, and latency compensation is widely deployed [1, 4] (P1).
  - Problem: even for FPS games "there is more research to be done", over "the broad range of player-game interactions and in-game conditions" (P2).
  - Gap 1 (knowledge): commercial developers' internal latency-compensation analyses are "rarely disseminated to the broader public" (P2).
  - Gap 2 (tools): commercial games are opaque ("black box"), so researchers build their own games. Existing research games are single-player (FPSci) or lack high-end graphics (P3).
  - Requirements: client-server with an authoritative server, basic FPS actions, high-end graphics and sound, configurable parameters, a per-round framework, extensive logging, and configurable opinion prompts (P4).
  - This paper: "Last Stand", a two-player Unity FPS whose features map one-to-one onto the requirements. It was already used in a time-delay study and is released on GitHub (P5-P6).
  - Example finding: "player performance and QoE drop as latency increases" (26 pairs, 0-200 ms) (P13-P14).
  - Implication: delay research helps "design better games and game systems, improve latency compensation techniques" and reaches beyond entertainment (P15).
- Design decisions with their stated justification (decision | reason given | short quote):
  - Client-server with an authoritative server | matches commercial games | "to mimic typical commercial game architectures" [P4]
  - Networked two-player game, not single-player | single-player tools cannot study client-server latency | "this poses a challenge to researching network latency where client-server interactions are required" [P3]
  - High-end graphics, sound, procedural animations (Unity) | immersion and realism compared with commercial games | "with high-end graphics and sound that provide for an immersive experience" [P4]
  - Configurable game parameters (magazine size, fire rate) | cover many FPS conditions | "to support the breadth of FPS game conditions" [P4]
  - Per-round experimental harness with per-player delay | easy setup of conditions | "to allow designers to easily set per-round parameters for a range of possible experimental conditions" [P4]
  - Per-tick logs, round summaries, per-projectile records | detailed analysis | "facilitating detailed analysis of player performance under different latency conditions" [P5]
  - Configurable post-round prompts (defaults: perceived lag, acceptability) | measure QoE | "essential for assessing Quality of Experience (QoE) effectively" [P4]
  - Delay added by queuing inputs and running them later | gives a fixed added delay (a mechanism; no rationale given) | "only execute them at scheduled times (i.e., after fixed added delay)" [P9]
  - Host is authoritative; config is read only on the host | no reason stated | "This file is read only on the host side" [P11]
  - Hit detection on the client; projectiles controlled by the server | no reason stated | "Hit detection is done on the client and then replicated over the network." [P9]
  - First config row played twice (practice, then at a random point) | practice round; the reason for repeating it is not stated | "initially as the “Practice Round” and then again at a random point in the session" [P11]
  - Round order shuffled each session | variety for players (in effect, randomized order) | "to ensure variability in the experiences of the players" [P11]
  - Yellow on-screen indicators point to the opponent | lets players find each other | "detect the proximity and direction of the other player" [P8]
  - Open-source release | useful to other researchers | "it can be beneficial for other researchers, too" [P6]
  - 80-second rounds; scoring of hit 1, head-shot 5, kill 10 | no reason given | "short (80 seconds) rounds" [P13]
- User study (preliminary and ongoing; reported only as example results):
  - IV: added delay per player per round, "ranging from 0 ms to 200 ms" [P13]. The figure shows 5 levels (0, 50, 100, 150, 200; inferred from the ticks). The harness also supports start/end delay and adaptive time-delay rates [P11], but these are not analyzed here.
  - DVs: performance = Score (hit 1, head-shot 5, kill 10 points) [P14]. QoE = in-game rating "(1-low to 5-high)" [P14]. The default prompts ask "about perceived lag and acceptability" [P5].
  - Design: within-subjects (inferred: each pair plays several rounds at different delays). Counterbalancing: round settings "shuffled" before each session; a practice round is repeated at a random point [P11].
  - N: "26 pairs of users (so far)" = 52 players (inferred). Not reported: recruitment, compensation, demographics, consent/IRB, session length.
  - Task: 1v1 deathmatch, unlimited lives, default rifle (11 bullets per magazine, 250 rounds per minute), 80-second rounds [P5, P13].
  - Hardware: "At least 2 computers" (host/server + client) [P10]. No CPU, GPU, monitor, mouse, frame-rate, or network specs.
  - Questionnaire: two post-round questions in a row (demo at 1:22) [P8]. Only QoE (1-5) is plotted. Practice: 1 round. Exclusions: none reported.
- Analysis actually performed (descriptives, tests, models, plots) and the order in which results are presented:
  - Descriptive only: mean Score and mean QoE per latency level across all users, with 95% CIs, in one dual-axis line chart (Fig. 1). No tests, models, or effect sizes.
  - Order: framing hedge (P12) -> sample and conditions (P13) -> figure introduced, axes explained, points and CIs explained (P13) -> score formula and QoE scale defined (P14) -> one qualitative trend sentence (P14).
- How claims are scoped, generalized and hedged:
  - Results are called "preliminary results from an ongoing study" with N "(so far)". Their purpose is "to illustrate", and "we note there is far more analysis that could be done" [P12-P13].
  - The tool's value rests on experience: "Our experience suggests it can be beneficial for other researchers" [P6].
  - Claims about prior work use "can"/"might": "can make FPS games less enjoyable", "might come from local sources", "can lead to unfair advantages" [P1].
  - The critique of bespoke games is hedged twice: "making it possible that they may not accurately represent player experience" [P3].
  - The trend claim itself has no hedge and no test [P14]. The Summary generalizes broadly: "apply technologies beyond just games for entertainment" [P15].

## 2. Section-by-section move map
### 1 Front (Introduction; no heading in the extracted text) - purpose: motivate delay research in FPS games, argue a tool is needed, list requirements, introduce and release Last Stand
- [P1] Establish territory: genre demands; delay hurts enjoyment and fairness; delay sources; unfairness; latency compensation exists | template: "{Genre} ({ABBR}) games demand players to {X} and {Y}. Delays from {start} until {end} can make {genre} games less {adj} and {adj} [N]. ... Higher {IV} can make {thing} feel less {adj}, degrading their {DV1} and overall {DV2} [N, M]. ... {Technique} can mitigate some of the adverse effects of {problem} and are deployed by many commercial games [N, M]."
- [P2] Gap 1 (research): more studies are needed; commercial analyses are private | template: "Despite numerous studies of {topic} and wide-spread deployment of {technique} ..., there is more research to be done. Additional studies are needed to understand {X} over the broad range of {Y} even with a well-studied genre (e.g., {genre}). While {actors} may {act} internally, their analysis is rarely disseminated to the broader public, ... In order to better understand and improve upon {tech}, we need studies of {X} over a range of {A} and {B}."
- [P3] Gap 2 (tools): black-box commercial games; reinventing the wheel; single-player or low-fidelity alternatives | template: "Despite the prevalence of {X}, better tools are needed for {community}. ... This leads to many researchers “reinventing the wheel” to {act}. While some of these are {limitation} by design ({tool}{fn}), this poses a challenge to {goal} where {need} are required. Moreover, most bespoke {artifacts} lack {feature}, making it possible that they may not accurately represent {target}."
- [P4] Requirements list: one need per sentence, ending with "Lastly" | template: "{Community} need a {system} featuring {feature} to mimic typical {real architecture}. Basic {domain} actions need to be supported (e.g., {a} and {b}) with {quality}. {Parameters} need to be configurable to support {breadth}. A framework is needed to allow {users} to easily set {per-round parameters} ... Extensive logging is needed for {data} as well as {summary}. Lastly, {feature} are essential for assessing {construct} effectively."
- [P5] Introduce the artifact, mapping features onto the requirements in order | template: "To meet these requirements, we have designed and developed “{Name}” – a {n}-player networked {genre} game implemented with {engine}, specifically designed to study the impacts of {IV} on {DV1} and {DV2}. The gameplay features {mode}. ... a customizable {param} (default {v}) ... A central feature of the game is {feature}. This feature allows for {capability}. Also included is {feature} that {captures}, facilitating {analysis}. After each round, the game shows {prompts} – the defaults {ask} about {X} and {Y}."
- [P6] Validation by use + open-source release | template: "We have used {Name} in a study of {topic} ({technique}). Our experience suggests it can be beneficial for other researchers, too, in their {topic} studies and so we have made {Name} available as open source on GitHub{fn}."
### 2 LAST STAND - purpose: roadmap of the system section
- [P7] Roadmap: lists the subsections in order | template: "This section describes {subsection 1}, {subsection 2}, and {subsection 3}."
### 2.1 Demonstration - purpose: narrate the demo video with timestamps
- [P8] Timestamped video walkthrough + UI explanation | template: "The game demo{fn} illustrates {n} rounds of {Name}. The demo starts by showing {X}. Each player can {ability} by looking at {UI element}. If {condition}, it means {meaning}, and similarly for {others}. Starting from {m:ss}, {event}, indicating that {technical property}. At {m:ss}, the player {event}, increasing {counters}. After that {events}, highlighting {list}. After the end of the round players are presented with {prompts} at {m:ss}."
### 2.2 Implementation - purpose: network architecture, who has authority, how delay is injected
- [P9] Architecture + delay mechanism | template: "The networking of {Name} is done using {library}{fn}. The game runs in a {topology} configuration, where {role A} and {role B}. {State} are continuously replicated for both. {Function} is done on the {side} and then replicated over the network. The server controls {X}. Latency is added to each player action by {mechanism} (i.e., {plain restatement}). All of the {config} are read, transferred, and executed by the {role}."
### 2.3 Configuration - purpose: how adopters set up the machines and the two CSV files
- [P10] Prerequisites + first config file | template: "After downloading,{fn} {Name} needs to be configured before experiments are run. At least {n} computers are required to run the game, where {n} will act as {role} and {n} as {role}. Inside the {folder} folder there are {n} configuration files. The first ({file}) is for setting {X} and takes in {n} row of data, each with {n} columns defining {Y}: {c1}, {c2}, {c3}, {c4}."
- [P11] Second config file: rows to rounds, practice round, shuffling, column list | template: "The second file ({file}) defines {X} each round. It can have 𝑛 rows, indicating 𝑛+1 rounds. The first row of the game is played twice: initially as the “Practice Round” and then again at a random point in the session. Before each session, {settings} are shuffled to ensure {goal}. ... There are {n} columns in each row. For the columns, these are: {list}. The next {n} columns are similar, but for the {role}."
### 3 EXAMPLE RESULTS - purpose: show the kind of data the tool yields; explicitly preliminary
- [P12] Framing + hedge | template: "This section shows preliminary results from an ongoing study using {Name}. The results are meant to illustrate a type of data and analysis that can come from user studies using {Name}, but we note there is far more analysis that could be done."
- [P13] Sample, conditions, figure walkthrough | template: "We had {N} pairs of users (so far) play short ({n} seconds) rounds of {Name} using {condition}. Players had different amounts of {IV} added each round, ranging from {min} ms to {max} ms. Figure {n} shows {DV1} and {DV2} versus {IV}. The x-axis shows {IV} the y axis on the left shows {DV2} and right shows {DV1}. Each point is the mean value of all users across the indicated conditions, shown bound by 95% confidence intervals."
- [P14] Metric definitions + one qualitative finding | template: "For calculating the score, each {event1} gives the player {n} point, {event2} are {n} points and each {event3} is {n} points. {DV} ({low}-low to {high}-high) was provided from {source} at the end of each round. From the graph, {DV1} and {DV2} drop as {IV} increases."
### 4 SUMMARY - purpose: restate the need and the contribution in two sentences
- [P15] Need + contribution restated | template: "Research on {topic} is needed to {goal 1}, {goal 2}, and {goal 3}. To that end, we have developed {Name} a {adjective} {genre} game specifically designed for {purpose}."

## 3. Signature phrasing
Note: digits stuck to words (demo3, Objects4, downloading,5, (FPSci)1, GitHub2) are footnote markers. Typos are kept verbatim and marked [sic].
### Section openers
1. "First-person shooter (FPS) games demand players to make split-second decisions and have quick reflexes." [P1]
2. "This section describes a demonstration video, key implementation details, and configuration options." [P7]
3. "The game demo3 illustrates two rounds of Last Stand." [P8]
4. "The networking of Last Stand is done using Unity’s Netcode for Game Objects4." [P9]
5. "After downloading,5 Last Stand needs to be configured before experiments are run." [P10]
6. "This section shows preliminary results from an ongoing study using Last Stand." [P12]
7. "Research on delay and FPS games is needed to design better games and game systems, improve latency compensation techniques, ..." [P15]
### Paragraph openers
8. "Despite numerous studies of delay and games and wide-spread deployment of latency compensation techniques ..., there is more research to be done." [P2]
9. "Despite the prevalence of previous research and commercial games supporting network gameplay, better tools are needed for latency researchers." [P3]
10. "Latency researchers need a client-server networked FPS game featuring a client for each player connected to an authoritative server to mimic typical commercial game architectures." [P4]
11. "To meet these rquirements [sic], we have designed and developed “Last Stand” – a two-player networked FPS game implemented with the Unity game engine" [P5]
12. "We have used Last Stand in a study of FPS games and a latency compensation technique (time delay)." [P6]
13. "The second file (PlayerConfig.csv) defines the configuration for both of the players’ delay settings each round." [P11]
14. "We had 26 pairs of users (so far) play short (80 seconds) rounds of Last Stand using a weapon with the default settings." [P13]
15. "For calculating the score, each confirmed hit gives the player 1 point, head-shots are 5 points and each confirmed kill is 10 points." [P14]
### Transitions
16. "Additional studies are needed to understand the impact of delay over the broad range of player-game interactions and in-game conditions ..." [P2]
17. "While commercial game developers may assess implemented latency compensation techniques internally, their analysis is rarely disseminated to the broader public" [P2]
18. "In order to better understand and improve upon latency compensation technologies, we need studies of these techniques over a range of latencies and game conditions." [P2]
19. "This leads to many researchers “reinventing the wheel” to make new games for their studies." [P3]
20. "Moreover, most bespoke games lack high-end graphics and animations, making it possible that they may not accurately represent player experience with commercial games." [P3]
21. "Lastly, configurable subjective opinion prompts are essential for assessing Quality of Experience (QoE) effectively." [P4]
22. "After that regular combat takes place, highlighting death events, respawns, and headshots." [P8]
23. "During round 2, regular combat is shown followed by the same questionnaire at the end." [P8]
24. "The next 4 columns are similar, but for the Client." [P11]
### Introducing figures/tables
25. "Figure 1 shows the performance of players and QoE versus latency." [P13]
26. "The x-axis shows latency the y axis on the left shows QoE and right shows Score." [P13]
27. "Each point is the mean value of all users across the indicated conditions, shown bound by 95% confidence intervals." [P13]
28. "Mean Score and QoE versus latency." [Fig. 1 caption]
### Reporting results and numbers
29. "From the graph, player performance and QoE drop as latency increases." [P14]
30. "Players had different amounts of delay added each round, ranging from 0 ms to 200 ms." [P13]
31. "QoE (1-low to 5-high) was provided from the in-game prompts at the end of each round." [P14]
32. "The results are meant to illustrate a type of data and analysis that can come from user studies using Last Stand" [P12]
### Statistical reporting
- No test statistics appear. The only statistical wording is inside quote 27: "the mean value of all users" and "shown bound by 95% confidence intervals" [P13].
### Describing the game/system
33. "The gameplay features rounds of deathmatch 1v1 play with unlimited lives." [P5]
34. "The player character is equipped with fluid procedural animations for actions such as sprinting, jumping, aiming, and leaning." [P5]
35. "The game equips players with a single-fire rifle that holds a customizable number (default 11) of bullets per magazine (unlimited magazines)" [P5]
36. "and a customizable fire rate (default 250 rounds per minute)." [P5]
37. "A central feature of the game is the configurable experimental harness." [P5]
38. "This feature allows for launching game rounds with different amounts of delay for each player." [P5]
39. "Also included is a logging system that captures player data every game tick, provides round summaries, and records details of each projectile shot" [P5]
40. "facilitating detailed analysis of player performance under different latency conditions." [P5]
41. "After each round, the game shows customizable qualitative questions to players – the defaults inquires [sic] about perceived lag and acceptability." [P5]
42. "User answers are logged in the round summary." [P5]
43. "The game runs in a peer-to-peer configuration, where one computer acts as the host and authoritative server and the other is the client." [P9]
44. "Animations and player positions are continuously replicated for both." [P9]
45. "Hit detection is done on the client and then replicated over the network." [P9]
46. "The server controls the projectile spawning and projectile control." [P9]
47. "Latency is added to each player action by delaying the player input by that set latency" [P9]
48. "only execute them at scheduled times (i.e., after fixed added delay)." [P9]
49. "All of the round configurations and session control are read, transferred, and executed by the host/server." [P9]
50. "Each player can detect the proximity and direction of the other player by looking at the yellow indicators on the sides of the screen." [P8]
51. "The indicator also grows larger as the player approaches the opponent." [P8]
52. "Starting from 0:28, the opponent’s animations are displayed, indicating that animations are replicated across the network." [P8]
53. "At 0:44, the player secures a confirmed kill, increasing both the kill count and score." [P8]
54. "Basic FPS actions need to be supported (e.g., moving and shooting) with high-end graphics and sound that provide for an immersive experience." [P4]
55. "Game parameters need to be configurable to support the breadth of FPS game conditions." [P4]
56. "Extensive logging is needed for all player actions as well as summary performance statistics each round." [P4]
### Describing procedure/participants/hardware
57. "At least 2 computers are required to run the game, where 1 will act as server/host and 1 as a client." [P10]
58. "Inside the Data/ folder there are two configuration files." [P10]
59. "The first (GameConfig.csv) is for setting the game parameters and takes in 1 row of data, each with 4 columns" [P10]
60. "It can have 𝑛 rows, indicating 𝑛+ 1 rounds." [P11]
61. "The first row of the game is played twice: initially as the “Practice Round” and then again at a random point in the session." [P11]
62. "Before each session, the round settings are shuffled to ensure variability in the experiences of the players." [P11]
63. "This file is read only on the host side and the settings are propagated to the client at the start of each round." [P11]
64. "For the columns, these are: host start delay, host end delay, host adaptive time delay increase rate, host adaptive time delay decrease rate." [P11]
65. "After the end of the round players are presented with two consecutive qualitative questions at 1:22." [P8]
### Citing prior work
66. "Delays from player input until game result output can make FPS games less enjoyable and unfair [3]." [P1]
67. "Higher delay can make the game feel less responsive for players, degrading their performance and overall gaming experience [2, 5]." [P1]
68. "Latency compensation techniques can mitigate some of the adverse effects of network delay on gaming and are deployed by many commercial games [1, 4]." [P1]
69. "While some of these are single-player by design (FPSci)1, this poses a challenge to researching network latency where client-server interactions are required." [P3]
70. "Study of commercial games obfuscate latencies effects [sic] with latency compensation and opaque (“black box”) implementations." [P3]
### Hedging/limiting
71. "These delays might come from local sources, like input or output devices, or from network delays" [P1]
72. "In multiplayer online games, differences in network delays among players, often due to their geographic proximity to the server, can lead to unfair advantages" [P1]
73. "particularly disadvantaging those with higher delay." [P1]
74. "Our experience suggests it can be beneficial for other researchers, too, in their latency studies" [P6]
### Limitations
75. "but we note there is far more analysis that could be done." [P12] (there is no limitations section; see also "(so far)" in 14 and "preliminary ... ongoing" in 6)
### Future work
76. "and so we have made Last Stand available as open source on GitHub2." [P6] (an implied invitation to reuse; there is no explicit future-work sentence)
### Conclusion closers
77. "To that end, we have developed Last Stand a customizable FPS game specifically designed for user studies with delay." [P15]
78. "and apply technologies beyond just games for entertainment." [P15]
### Abstract sentences
- None: no abstract appears in the extracted text, which starts directly at P1. Check the PDF before treating this as a style choice.

## 4. Figures and tables
- Fig 1 | 3 EXAMPLE RESULTS | dual-y-axis line chart with markers and error bars | x = latency (ticks 0, 50, 100, 150, 200; axis label "Latency" with no unit); left y = QoE (0-5); right y = Score (0-40, step 5). Each point is the mean across all users at one latency level; vertical bars are 95% CIs. QoE is a blue dotted line with round markers; Score is a green dashed line. Legend at upper right ("QoE", "Score"). Default matplotlib look, no grid, no in-plot title | caption "Mean Score and QoE versus latency.": a 6-word title-like noun-phrase fragment with a final period; "versus" spelled out; DV names capitalized, IV lowercase | text: "Figure 1 shows the performance of players and QoE versus latency." [P13], then the axes sentence; P14 reads it as "From the graph, ..." | p. 2, column width, the same page as its only reference (P13); whether it sits above or below that text cannot be recovered from the extraction.
- Values read off the plot, never stated in the text: QoE about 3.9 at 0 falling to about 2.65 at 200. Score about 37 at 0, about 23 at 50 and 100 (a plateau the text does not mention), about 16 at 200.
- Tables: none. Config columns are listed inline in prose ("Is Host, IP, Port, Enable Ping Display" [P10]).

## 5. Numbers, units and statistics conventions
- Latency: digits, a space, then "ms", with the unit repeated on both ends of a range: "ranging from 0 ms to 200 ms" [P13]. The figure's axis label drops the unit ("Latency").
- Duration and rate units are spelled out in parentheses: "short (80 seconds) rounds" [P13]; "(default 250 rounds per minute)" [P5]. Never "s" or "rpm".
- Video timestamps use m:ss: "Starting from 0:28", "At 0:44", "at 1:22" [P8].
- Percent has no space: "95% confidence intervals" [P13]. The abbreviation "CI" is never used.
- Rating-scale anchors go inline: "QoE (1-low to 5-high)" [P14].
- Counts are mixed. Digits for technical or config counts: "At least 2 computers", "1 will act as server/host and 1 as a client" [P10]; "1 row of data, each with 4 columns" [P10]; "There are 8 columns in each row." [P11]; "26 pairs of users" [P13]; "1 point ... 5 points ... 10 points" [P14]; "round 2" [P8].
- Words for narrative counts: "two configuration files" [P10]; "two rounds of Last Stand" [P8]; "two consecutive qualitative questions" [P8]; "two-player" [P5]; "one computer acts as the host" [P9]. P10 mixes "2 computers" with "two configuration files".
- Defaults and side facts go in parentheses: "(default 11)", "(unlimited magazines)" [P5]. A generic count is in math italics: "𝑛 rows, indicating 𝑛+ 1 rounds" [P11]. The compact token "1v1" appears in [P5].
- Abbreviations are defined at first use: "First-person shooter (FPS)" [P1]; "Quality of Experience (QoE)" [P4]. Latin abbreviations sit inside parentheses with a comma: "(e.g., FPS games)" [P2]; "(i.e., after fixed added delay)" [P9].
- Means and CIs are shown only in the plot: "Each point is the mean value of all users across the indicated conditions, shown bound by 95% confidence intervals." [P13]. The prose gives no means, SDs, CI bounds, or percentages.
- Test reporting: none (no F, t, p, chi-square, R²). Effect sizes: none. Significance wording: none; "significant" never appears. The trend verb is "drop" [P14].
- Spelling and punctuation drift: "head-shots" [P14] vs "headshots" [P8]; "x-axis" vs "y axis" [P13]. The Oxford comma is usually used ("sprinting, jumping, aiming, and leaning" [P5]) but dropped in [P14]. Spaced en dash for an appositive: "“Last Stand” – a two-player networked FPS game" [P5].

## 6. Notable absences (things this paper never does)
- No abstract and no "1 Introduction" heading in the extracted text (it starts under "Front"). Verify in the PDF.
- No RQs, no hypotheses, no bulleted contribution list.
- No "In this paper" sentence and no "The rest of this paper is organized as follows" paragraph. The only roadmap is the "This section describes ..." line that opens Section 2.
- No Related Work section. All 5 numbered citations are in P1, and none appear after it.
- No author names in citations ("X et al. [N]") and no self-citation wording ("We [N] showed"). The authors' own time-delay study is mentioned without any citation [P6].
- No inferential statistics, p-values, effect sizes, or "significant", and no numbers in the results prose.
- No demographics, recruitment, compensation, IRB/consent, session length, or hardware/network specs.
- No tables, and no game screenshot or architecture diagram despite being a game demo paper. The demo video (in a footnote) carries all the visuals.
- No Discussion, Limitations, Future Work, or Acknowledgments sections. The Summary is two sentences.
- No unit on Figure 1's x-axis label.
- No final copy-edit: typos survive ("rquirements" [P5], "An framework" [P4], "researchers from learn from" [P2], "the defaults inquires" [P5]). Do not imitate these.

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Open with "{Genre} ({ABBR}) games demand players to {X} and {Y}." Follow it with a delay-harm sentence that ends in one bracketed citation before the period ("... less enjoyable and unfair [3]."). Keep all prior-work citations in this first paragraph.
2. Cite only with bracketed numbers at the end of a sentence, joining several as "[2, 5]". Never use author names or "et al.". Cite tools, libraries, code, and the demo video by footnote (FPSci, Netcode, GitHub, video, download link), not by reference.
3. Start both gap paragraphs with "Despite": "Despite numerous studies of {X} ..., there is more research to be done." and "Despite the prevalence of {X}, better tools are needed for {community}."
4. Write the requirements as one paragraph of 5-6 sentences, one need each, using "need", "needed", or "essential", with "(e.g., ...)" examples. End with "Lastly, {feature} are essential for assessing {construct} effectively."
5. Introduce the artifact with "To meet these requirements, we have designed and developed “{Name}” – a {two-player networked FPS game} implemented with {the Unity game engine}, specifically designed to study ...". Then write one feature sentence per requirement, in the same order.
6. Use the present perfect for contributions ("we have designed and developed", "We have used", "we have made {Name} available as open source on GitHub", "we have developed"). Use the present tense for system behavior ("The game runs", "The server controls", "Hit detection is done on the client").
7. Write each tunable parameter as "a customizable {parameter} (default {value})". Name config files in parentheses ("The first (GameConfig.csv)"), give row and column counts in digits, and list the columns after a colon in prose, never in a table.
8. Open every top-level section after the intro with "This section {describes|shows} ...". Section 2's opener lists its three subsections in order ("a demonstration video, key implementation details, and configuration options").
9. In the demo subsection, tie events to m:ss video timestamps ("Starting from 0:28,", "At 0:44,", "at 1:22") and say what each event shows ("indicating that animations are replicated across the network").
10. Frame the results as an illustration: "preliminary results from an ongoing study", "meant to illustrate a type of data and analysis", "(so far)", and "but we note there is far more analysis that could be done". Give the sample as "{N} pairs of users".
11. Present results in this order: sample and range ("ranging from 0 ms to 200 ms"); "Figure 1 shows {DVs} versus latency."; the axes described in prose; "Each point is the mean value of all users across the indicated conditions, shown bound by 95% confidence intervals."; metric definitions; then one sentence, "From the graph, {DV1} and {DV2} drop as latency increases." No tests, p-values, or numbers.
12. Caption the plot with a short title-like fragment ending in a period, "Mean {DV1} and {DV2} versus {IV}.", with "versus" spelled out. End the paper with a two-sentence Summary: "Research on {topic} is needed to {goal 1}, {goal 2}, and {goal 3}. To that end, we have developed {Name} ..."
