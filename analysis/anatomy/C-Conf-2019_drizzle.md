# Anatomy: Evaluating Streaming and Latency Compensation in a Cloud-based Game (C-Conf-2019_drizzle)
## 1. Study type and thinking process
- Study type: system/implementation + user study + measurement study (combined; a 30-person user study of time warp plus system experiments on streaming bitrates and CPU load)
- Research questions / goals (inferred; none stated as RQs, but the abstract gives two evaluation goals): "to evaluate: 1) time warp to compensate for latency, and 2) graphics streaming to reduce network bitrates" [P1]. Contributions are numbered in [P7]: "1) the evaluation of a latency compensation technique, time warp, in a cloud-based game system; 2) exploration of approaches to cloud-based game streaming to reduce network bitrates; and 3) evaluation using Drizzle".
- Motivation chain:
  - Context: cloud-based games are "growing rapidly" with more gamers and wider Internet and smartphone penetration; Sony, NVidia, Google, Microsoft are invested [P2].
  - Definition: lightweight client sends input and shows frames; heavyweight server does logic and rendering; advantages listed as a colon list [P3].
  - Problem: two challenges, 1) bitrates and 2) latency, each backed by a numbered citation [P4].
  - Gap (bitrate): graphics-based nature of games allows sending drawing information instead of video [P5].
  - Gap (latency): compensation widely used commercially, but "limited scientific evaluation" and never studied in cloud games [P6].
  - This paper: Drizzle, a custom system built from scratch on the Dragonfly engine, used to run the user study and system experiments [P7].
  - Findings: time warp ameliorates latency effects on performance at a cost in visual inconsistency; graphics streaming cuts bitrate vs video but above traditional games; CPU cost high [P8].
  - Implications: cloud servers need more resources than traditional servers [P45]; future work on optimization, hit-scan weapons, other compensation techniques [P50-P52].
- Design decisions with stated justification (decision | reason | quote):
  - Build own system Drizzle | needed control of streaming and latency compensation | "designed and developed from scratch using the Dragonfly [5] game engine" [P7]
  - Support image, video and graphics streaming | to compare bitrate and client complexity | "Drizzle can be configured to do image streaming, video streaming or graphics streaming." [P25]
  - Custom arcade game, Cloud Saucer Shoot | lightweight, compatible with text-based engine | "We created a Drizzle-compatible game called Cloud Saucer Shoot" [P26]
  - Latency levels 0-800 ms, 5 time warp on / 5 off | cover range of latency; time warp on/off comparison | "each with an added latency selected from the range [0, 100, 200, 400, 800 milliseconds]" [P31]
  - Shuffled sessions, blind participants | avoid order and expectation effects (justification implicit) | "The game sessions were shuffled and users were blind to the amount of added latency and time warp." [P32]
  - Practice round, unrecorded | learn the game | "played through a 15 second version of the game for practice" [P30]
  - Same laptop for server and client | game is light enough (justification stated) | "Given the lightweight nature of both the server, game and game client, the hardware was more than sufficient" [P28]
  - Projectile (not hit-scan) weapons | stated only as limitation in future work | "rather than for projectile weapons, as was done in this paper" [P51]
- User study details:
  - IVs: added latency (0, 100, 200, 400, 800 ms; five levels) x time warp (on, off); both within-subject (every user played all 10 sessions).
  - DVs: performance = game score (saucers destroyed plus seconds alive: 10 points per saucer, 1 point per second alive); QoE = responsiveness and graphics consistency, each rated "from 0 (low) to 5 (high)" after each session.
  - Counterbalancing: sessions "shuffled" (random order); blind to latency and time warp.
  - N = 30; "20 to 30 years old"; 25 male, 5 female; 60% played online games daily, 25% weekly, 15% monthly or less.
  - Recruitment: "volunteers solicited among graduate students in the game development program". No compensation stated.
  - Session length: "typically took less than 15 minutes"; 10 sessions plus 15 s practice.
  - Hardware: one laptop, 14" display, Intel i7 4 GHz, 8 GB, Windows 10, 30 f/s playout; windowless lab with fluorescent lighting; latency added with the Clumsy utility.
  - Procedure: scripted brief, IRB consent, adjust chair and screen tilt, online demographics and gaming survey, instructions, practice, 10 sessions with ratings.
  - Exclusions: none stated.
- Analysis actually performed: descriptive only. Mean score per latency with standard error bars and trend lines (Fig 4-6); bitrate bar chart (Fig 7), table comparing commercial/traditional/conferencing bitrates (Table I), bitrate vs object count with trendlines (Fig 8), stacked CPU breakdown vs objects (Fig 9). No inferential tests, no p-values, no effect sizes. Order: demographics, user experience (performance Fig 4, then responsiveness Fig 5, consistency Fig 6), then system impact (bitrate, objects, CPU).
- Claim scoping and hedging: modest verbs ("can ameliorate", "can mitigate some of the effects", "suggests"); readings from graphs ("about the same", "evidenced by the overlapping red and blue trend lines"); limits acknowledged only through future work (hit-scan, other games, other compensation techniques). Single game, one lab, single laptop; generalization claim hedged as "suggesting cloud-based game servers need more resources".
## 2. Section-by-section move map
### Abstract - purpose: state context, problem, method, findings in one paragraph
[P1] context-problem-method-result: growth sentence; challenge sentence; "This work uses Drizzle ... to evaluate: 1) ..., and 2) ..."; result sentence with numbers | template: The growth in {technology} brings the opportunity for {system} where {description}. This work uses {system} to evaluate: 1) {A}, and 2) {B}. A {N}-person user study shows {finding}.
### I Introduction (P2-P9) - purpose: motivate cloud games, define two challenges, state gap, contributions, findings, roadmap
[P2] market context: growing commercial market, named companies | template: Although still an emerging {market}, {thing} are growing rapidly with {drivers}.
[P3] definition and advantages: how cloud games differ, e.g.-lists, advantages colon list | template: {X} differ from {Y} in that {clients} are {adj}, only {doing}. A {system} offers advantages ... including: {a}, {b}, {c}, and {d}.
[P4] two challenges: numbered 1) 2) with citations | template: While promising, {X} face two major challenges when compared to {Y}: 1) {c1}; and 2) {c2} [n].
[P5] bitrate approach and opportunity | template: Approaches to {goal} can leverage {existing}. However, {opportunity} [n].
[P6] latency gap: widely used but not evaluated; not studied in cloud | template: Approaches to {goal} have been widely used in {setting}. However, there has been limited scientific evaluation ...
[P7] contributions: three numbered | template: This work makes three contributions to this area: 1) ...; 2) ...; and 3) ...
[P8] preview of results | template: Results of a {N}-person user study show that {finding}, but with a cost in {x}.
[P9] roadmap: one sentence, semicolon-joined | template: The rest of this paper is organized as follows: Section II describes ...; Section III presents ...; Section IV ...; and Section V ...
### II Related Work - purpose: three subtopics with scope sentence
[P10] section scope with subsection pointers | template: This section describes research related to this work: {a} (Section II-A), {b} (Section II-B), and {c} (Section II-C).
### II-A Cloud-based Game Systems
[P11] architecture framing: no single standard; four-layer model | template: While there is no single agreed-upon {X}, a {Y} defined by {Author} [n] has often been used.
[P12] classification and contrast of graphics vs video streaming, ties to Drizzle | template: {X} can broadly be classified into {a} and {b} [n]. In {a}, as done by {Author} [n], ...
### II-B Latency and Cloud-based Games
[P13] single-paper summary with gap | template: {Author} et al. [n] discuss {topic}. However, the authors did not explicitly measure {Y}.
[P14] three papers in a row then contrast with this work | template: While more closely related to our work, these papers do not compare {X}.
### II-C Latency Compensation
[P15] practitioner description lacking evaluation | template: {Author} [n] describes methods ... but does not provide scientific evaluation.
[P16] controlled studies of compensation | template: {Author} [n] carried out a controlled study of ...
[P17] gap and own contribution | template: While these papers are helpful in ..., {X} have not been applied to {Y}. Our work applies ...
### III Methodology
[P18] section scope | template: This section presents our methodology to evaluate {X}.
### III-A Cloud-based Game Streaming
[P19] three approaches walked through Fig 1 with "At the top left", "Next down", "At the bottom" | template: There are generally three approaches to {X}, depicted in Figure N. At the top left is {a}, where ...
[P20] tradeoffs per Fig 2 plus traditional baseline | template: The three approaches have tradeoffs depicted in Figure N in {axis1} and {axis2}.
### III-B Time Warp
[P21] technique definition with Fig 3 | template: {X} is a {class} technique deployed at {place}, as depicted in Figure N.
### III-C Drizzle
[P22] engine background | template: {System} is based on {Engine} - a {description}.
[P23] extension with "We extended" | template: We extended {X} to support {Y} - specifically {Z}.
[P24] server/client walk-through narrative | template: The server starts up ... The client connects ... Once the client connects, ...
[P25] three configurable modes with implementation facts | template: {System} can be configured to do {a}, {b} or {c}. {a} is provided by ...
### III-D Cloud Saucer Shoot
[P26] game description, controls, scoring, goal | template: We created a {System}-compatible game called {Name} - {genre} set in {setting}, where the player ...
### III-E Experiments
[P27] setting | template: Our user study was conducted in {location}.
[P28] hardware | template: Both the server and client ran on a laptop equipped with ...
[P29] participants and procedure start | template: Participants were volunteers solicited among ... First, ... Next, ... Then ...
[P30] practice | template: Users were told how to play ... and then played through a {t} version for practice.
[P31-P32] conditions, shuffling, blinding (sentence split across PDF line break)
[P33] ratings | template: After each of the {n} game sessions, users were asked to rate {a} and {b} from 0 (low) to 5 (high).
[P34] duration | template: Playing through all game sessions typically took less than {t}.
### IV Analysis
[P35] roadmap by subsection | template: This section summarizes {a} (Section IV-A), presents analysis of {b} (Section IV-B), and analyzes {c} (Section IV-C).
### IV-A Demographics
[P36] counts and percentages | template: {Number-word} users participated in the study. All users were {a} to {b} years old.
### IV-B User Experience
[P37] introduces Figs 5-6 with scale; reading from graphs; "From the graphs, ..."; difference of 1 point | template: Figures 5 and 6 depict {X}. In both graphs, the x-axis, data points, error bars and trend lines are as for Figure 4.
### IV-C System Impact
[P38] Table I comparison "From the table, ..." | template: In order to provide a perspective on {X}, Table I compares {a} to {b}.
[P39] cause explanation of frame size
[P40-P44] CPU breakdown list of four components (Time warp, Update, Copy, Stream), each "X - the server ..."
[P45] reading Fig 9, threshold at 33 ms (~260 objects), implication | template: From the graph, as expected, {X} increases with {Y}. Once {A} exceeds {v}, {consequence}.
### V Conclusion and Future Work
[P46] restate context | [P47] what the paper presents | [P48] bitrate results | [P49] latency results and CPU | [P50-P52] three future work sentences | template: Future work could also evaluate {X} rather than {Y}, as was done in this paper.
(Figure captions placed in text paragraphs: Fig 4, 7, 8 each have a descriptive prose reading paragraph "Figure N depicts ...".)
## 3. Signature phrasing (verbatim)
section openers:
- "This section describes research related to this work" [P10]
- "This section presents our methodology to evaluate graphics streaming and latency compensation in cloud-based games." [P18]
- "This section summarizes participant demographics (Section IV-A)" [P35]
- "While there is no single agreed-upon cloud system architecture" [P11]
paragraph openers:
- "Although still an emerging commercial market, cloud-based games are growing rapidly" [P2]
- "While promising, cloud-based games face two major challenges when compared to traditional games" [P4]
- "Approaches to compensate for latency [4] have been widely used in commercial games." [P6]
- "Time warp is a latency compensation technique deployed at a game server, as depicted in Figure 3." [P21]
- "There are generally three approaches to cloud-based game streaming, depicted in Figure 1." [P19]
- "Our user study was conducted in a windowless computer lab with bright, fluorescent lighting." [P27]
transitions:
- "However, there has been limited scientific evaluation of their overall effectiveness" [P6]
- "Moreover, latency compensation techniques have not been studied with cloud-based game systems" [P6]
- "However, unlike in a traditional game, there is no player sitting at the console" [P24]
- "First, the users heard a scripted brief" [P29]
- "Immediately after the practice, users played 10 game sessions" [P31]
- "Instead, the server composes the game stream" [P24]
introducing figures/tables:
- "Figures 5 and 6 depict user opinions of the game sessions in the presence of latency" [P37]
- "From the graphs, the responsiveness of the game is about the same with and without time warp" [P37]
- "In both graphs, the x-axis, data points, error bars and trend lines are as for Figure 4." [P37]
- "From the table, traditional network games have the lowest network bitrates" [P38]
- "From the graph, as expected, total CPU load increases with number of game objects." [P45]
- "Figure 7 depicts the average downstream (server to client) network bitrate (the y-axis)" [captions]
reporting results and numbers:
- "Thirty users participated in the study." [P36]
- "Twenty-five identified as male and 5 as female." [P36]
- "Sixty percent of the users played online games every day, 25 percent once per week" [P36]
- "The absolute difference in consistency between time warp on and time warp off stays about the same (1 point)" [P37]
- "about 20% of that of image streaming" [captions Fig 7]
- "at about 260 game objects" [P45]
statistical reporting (no tests; descriptive):
- "Each point is the mean score for all users at that latency, shown with standard error bars." [captions Fig 4]
- "User opinions are on a 6 point scale, from 0 (low) to 5 (high)." [P37]
- "Once the CPU load exceeds 33 milliseconds" [P45]
describing the game/system:
- "Drizzle is based on Dragonfly - a text-based, 2d game engine" [P22]
- "We extended Dragonfly to support networking" [P23]
- "The goal is to shoot as many saucers as possible before being destroyed." [P26]
- "a heavyweight server that does the game computations and a “thin” client that displays frames and transmits user input" [P23]
describing procedure/participants/hardware:
- "Participants were volunteers solicited among graduate students in the game development program." [P29]
- "Results were not recorded for the practice session." [P30]
- "Playing through all game sessions typically took less than 15 minutes." [P34]
citing prior work:
- "Chen et al. [2] discuss the effects of network latency" [P13]
- "Jarschel et al. [12] conducted a user study in an emulated cloud game system" [P14]
- "Ivkovic et al. [16] carried out a controlled study of aiming in a first person shooter game" [P16]
- "these papers do not compare cloud-based games with and without latency compensation" [P14]
hedging/limiting:
- "time warp for projectile weapons can ameliorate the effects of latency on player performance" [P8]
- "This suggests the processing requirements for cloud-based servers are significantly higher" [P45]
- "the player experience would degrade from a reduced frame rate and overall sluggish performance" [P45]
limitations (only indirect):
- "rather than for projectile weapons, as was done in this paper" [P51]
- "explore the benefits for a wider range of games and game conditions" [P52]
future work:
- "Future work might look to optimize the processing of streaming as well as latency compensation." [P50]
- "Future work could also evaluate time warp for hit scan (i.e., instant effect) weapons" [P51]
conclusion closers:
- "This paper presents Drizzle, a lightweight cloud-based game system" [P47]
- "suggesting cloud-based game servers need more resources than traditional game servers" [P49]
abstract sentences:
- "This work uses Drizzle, a custom cloud-based game system, to evaluate" [P1]
- "A 30-person user study shows time warp mitigates the effects of latency on player performance" [P1]
## 4. Figures and tables
- Fig 1 | III-A | diagram of three streaming pipelines | stacked top-middle-bottom | fragment with period; truncated in extraction ("Top: image streaming, Middle: video") | "depicted in Figure 1" [P19] | after first reference
- Fig 2 | III-A | conceptual tradeoff plot of bitrate vs client complexity | two axes | fragment with period "Cloud-based game streaming tradeoffs." | "tradeoffs depicted in Figure 2" [P20] | after
- Fig 3 | III-B | timeline diagram | server rolls back by delta t | fragment with period "Time warp - server rolls back game world ∆t." | "as depicted in Figure 3" [P21] | after
- Fig 4 | IV-B | line plot with trendlines, error bars | x added latency (ms), y score; two lines time warp on/off; mean with standard error | "User game score versus added latency." (fragment, period) | prose "Figure 4 depicts user game performance, measured by game score" | text reading paragraph precedes the caption
- Fig 5 | IV-B | line plot | responsiveness 0-5 vs latency | "Responsiveness versus added latency." | "Figures 5 and 6 depict user opinions" [P37] | after
- Fig 6 | IV-B | line plot | consistency 0-5 vs latency | "Consistency versus added latency." | "seen by the clearly higher blue trend line in Figure 6" | after
- Fig 7 | IV-C | bar chart | average downstream bitrate per streaming approach | long fragment "Network bitrates for Drizzle streaming approaches for Cloud Saucer Shoot" (truncated), period | "Figure 7 depicts the average downstream (server to client) network bitrate" | reading paragraph first
- Table I | IV-C | table | bitrates of Drizzle vs commercial, traditional, conferencing | "NETWORK BITRATE COMPARISON" (IEEE caps, no period) | "Table I compares Drizzle bitrates to a commercial cloud-based game service" [P38] | after
- Fig 8 | IV-C | scatter/line with trendlines | bitrate vs number of game objects | "Network bitrates versus number of game objects with trendlines" | "Figure 8 depicts the average network bitrate versus number of game objects" | reading first
- Fig 9 | IV-C | stacked breakdown | CPU load vs objects by component | "CPU load breakdown versus number of game objects." | "From the graph" [P45] | after
- Pattern: each reading paragraph is written as description of variables, "From the graph, ..." reading, then trend sentence; captions are short noun phrases (3-10 words) ending with a period.
## 5. Numbers, units and statistics conventions
- Units spaced and mostly spelled out for time: "200 milliseconds", "250 milliseconds", "33 milliseconds", but "15 minutes", "15 second version"; rates "30 f/s", "30 Hz", "8 Mb/s", "5 kb/s to 124 kb/s [1]"; "4 GHz", "8 GB", 14” display.
- Number words: "Thirty users", "Twenty-five identified as male and 5 as female", "Sixty percent ... 25 percent ... 15 percent"; digits in other places ("10 game sessions", "30-person user study").
- "percent" spelled out in the demographic prose, but "20%" and "5%" in figure-reading text.
- Means with standard error bars in plots; no SD, CI, or reported M values in prose; no tests, no p-values, no effect sizes, no "significant" in statistical sense ("significantly reduce" used loosely: "can significantly reduce network bitrates" [P8]).
- Approximation language: "about 260 game objects", "almost 8 Mb/s", "about 20% of that", "around that of video conferencing".
- Scale statement: "6 point scale, from 0 (low) to 5 (high)".
- Latency list in brackets: "[0, 100, 200, 400, 800 milliseconds]".
- Section references: Roman numerals "Section IV-C"; citations numeric brackets [n], also [8], [9].
## 6. Notable absences
- No inferential statistics (no ANOVA, t tests, p-values, effect sizes, CIs).
- No explicit RQs or hypotheses.
- No separate Discussion or Limitations section; no threats to validity.
- No participant compensation, no exclusions, no counterbalancing detail beyond "shuffled".
- No statement of ethics approval besides IRB consent form mention.
- No acknowledgments or data availability content in text.
- No QoE questionnaire beyond two single-item ratings.
- No tables of per-condition values for the user study; values only in plots.
- No first-person singular; no first-person "we" in analysis, only "our user study", "our methodology", "We extended", "We created".
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a growth sentence ("The growth in ... brings the opportunity for ...") then a "Compared to ..." challenge sentence.
2. State goals in the abstract as "This work uses X ... to evaluate: 1) ..., and 2) ...".
3. In the introduction, list advantages with a colon and comma list, and challenges as numbered "1) ...; and 2) ..." with citation brackets.
4. Use the gap pattern "However, there has been limited scientific evaluation ..." followed by "Moreover, ...".
5. Give contributions in one sentence: "This work makes three contributions to this area: 1) ...; 2) ...; and 3) ...".
6. Give the roadmap as a single semicolon-joined sentence with Roman-numeral Sections; open each main section with "This section ..." and a Section IV-A style pointer list.
7. In related work, use present tense for cited work ("Chen et al. [2] discuss") with some past ("conducted", "carried out") and close each subsection with a "do not ..." gap.
8. Describe figures in prose "Figure N depicts X versus Y", name the axes, then "From the graph, ..." with a trend reading; reuse earlier figures with "as for Figure 4".
9. Spell out small counts in demographic sentences ("Thirty users", "Twenty-five") and use "percent" in prose.
10. Express time as "200 milliseconds" in prose and "30 Hz" or "30 f/s" for rates; report approximate numbers ("about 20%", "almost 8 Mb/s").
11. Call participants "users" and "players", keep the procedure to a sequence ("First, ... Next, ... Then ...") with the IRB consent mention.
12. Conclude by restating system and results in paragraphs beginning "Addressing network bitrates, ..." and "Addressing latency, ...", then three "Future work could ..." sentences with "e.g." examples.
