# Anatomy: A Comparison of Automatic versus Manual World Alteration for Network Game Latency Compensation (C-Conf-2020_world-alter)
## 1. Study type and thinking process
- Study type: user study (short 4-page CHI PLAY paper, with a small system/implementation component: a modified Flappy Bird)
- Research questions / goals (inferred; none stated as RQs):
  - Does world alteration as a latency compensation technique improve player performance and QoE under added network latency?
  - Does automatic world alteration differ from manual world alteration (player picks difficulty)?
  - Stated goal, verbatim: "This paper presents an evaluation of world alteration on a game with latency, specifically measuring player performance and QoE" [P5]
- Motivation chain:
  - Context: cloud game streaming adds latency "to even single-player games, making them harder to play" [P1]
  - Problem: latency degrades performance and QoE; many compensation techniques hide latency, with drawbacks [P2, P10]
  - Gap: prior work on world alteration [5] looked at objective scores, not QoE [P11]
  - Opportunity: cloud streaming makes world alteration usable in single-player games [P4]
  - This paper: compare no compensation, automatic and manual world alteration in a Flappy Bird user study [P5]
  - Approach: modified open-source game, 4 latencies x 3 compensation modes, in-game QoE surveys, 18 users [P5, P20]
  - Findings: not equal to no latency, but "up to 8x" performance and "about +10%" QoE improvement [P6]
  - Implications: first step toward world alteration supported in a game engine (UE4) for designers [P7, P28]
- Design decisions with justification:
  - Game = Flappy Bird | simple and time-sensitive | "The gameplay in Flappy Bird is simple, so readily learned by users for our study." [P12]
  - Latency levels 10, 100, 200, 400 ms | noticeable impact and realistic | "readily encountered in real-world networking environments [3]" [P14]
  - Latency emulated by delaying button press | emulate cloud streaming | "adding a controlled amount of delay before applying a button press" [P13]
  - World altered via gravity, flap power, gap size | reduce accuracy and actions per second needed | [P13]
  - Settings tuned in pilots | keep difficulty comparable to no latency | "within one point (about 5%) of the unaltered game" [P15]
  - Manual mode has 5 difficulty levels, default easiest | mimic easy/medium/hard settings [P5, P13, Fig 2 text]
  - QoE = enjoyment question only | other questions "also analyzed [9]" [P18]
  - Home testing for last 6 users | "Due to the COVID-19 outbreak" [P21]
- User study details:
  - IVs: compensation (none, automatic, manual; 3 levels) x added latency (10, 100, 200, 400 ms; 4 levels); 12 conditions; within-subjects
  - DVs: performance = game score; QoE = 1-5 enjoyment rating; also challenge, latency impact, rhythm ratings (4 items) [P16-P17]
  - Counterbalancing: random order of the 12 versions; each version played three times [P20]
  - N = 18 (12 male, 6 female; 10 under 21); recruitment not stated beyond home university demographics; compensation not stated
  - Session length: not stated; 3 unaltered acclimation games, then 36 games
  - Hardware: lab computers (first 12 users); own home machines (6 users); score measurements for a 15.5" 1920x1080 screen (Table 1 text)
  - Questionnaire: 4 items on 1-low to 5-high; post-game demographic survey (age, gender, habits, experience)
  - Practice: first three games unaltered "to become acclimated" [P20]
  - Exclusions: none stated
- Analysis actually performed: demographics, score vs latency by mode with 80% CIs (Fig 2), QoE vs latency (Fig 3), ANOVA on QoE by compensation, QoE vs score scatter with 95% CIs and correlation (Fig 4). Order: demographics -> score -> QoE -> summary. (Section 4.1 and parts of text are missing in the extraction.)
- Claim scoping: hedged with "Visually", "likely attributable to", "appears to be", "suggesting"; sample limits named in future work ("perhaps with broader demographics"); no causal claim about QoE; nonsignificant QoE difference reported plainly.
## 2. Section-by-section move map
### Abstract - purpose: compress problem, method, headline result
[P1] problem: cloud streaming adds latency | template: {Service type} add {problem} to even {case}, making them {consequence}.
[P1] technique definition: what world alteration does | template: {Technique} has the potential to {benefit} by {mechanism}.
[P1] contribution: "This paper presents results from..." | template: This paper presents results from a user study evaluating {technique} as {role}.
[P1] findings with N: "Data from 18 users show..." | template: Data from {N} users show {technique} does not {limit}, but improves {A} and {B} over {baseline}.
### 1 INTRODUCTION - purpose: motivate world alteration for cloud games and state study
[P2] context: latency in online games | template: In {setting}, {data} must travel across {path}, degrading {outcomes} [{ref}].
[P3] background: compensation techniques and definition | template: While many such techniques are hidden from the player - e.g., {example} - {technique} [{ref}] explicitly {does X}.
[P3] concrete example and analogy: shooting gallery; difficulty settings | template: For example, in a {game type}, the {object} could be made {change} in the presence of latency.
[P4] problem and opportunity: "However ... But ..." | template: However, {technique} can be difficult to {X}... But the emergence of {trend} means that {opportunity}.
[P5] paper statement: two methods, game modifications in numbered list | template: This paper presents an evaluation of {X}, specifically measuring {A} and {B}. Two methods are explored: {m1}, where..., and {m2}, where...
[P5] implementation list: "We modified ... to: 1) ..., 2) ..., and 3) ..." | template: We modified {base} to: 1) {a}, 2) {b}, and 3) {c}.
[P6] results preview: study size and headline gains | template: A user study with {N} participants provided {data} on {topic}. Analysis shows that while {caveat}, both {A} and {B} improve {C} (up to {x}x).
[P7] vision: first step of agenda | template: This work represents the first step in our goal of {goal}.
[P8] roadmap: single semicolon-joined sentence | template: This rest of this paper is organized as follows: Section 2 describes {X}; Section 3 details {Y}; Section 4 analyzes {Z}; and Section 5 summarizes {W}.
### 2 RELATED WORK - purpose: short grounding, then game choice (merged in extraction)
[P9] prior finding: latency hurts QoE | template: Even small delays have been known to degrade {outcome} [{ref}]. {Author} et al. [{ref}] found {finding}.
[P10] prior methods and drawbacks | template: Methods to {goal} have often incorporated {approach}, either {a} or {b} [{ref}].
[P11] closest work and differentiation | template: While their work focused on {X}, our work evaluates {Y}.
[P12] game choice and justification (placed in related work) | template: We chose {game} as the game for our study. In {game}, the player tries to {goal}.
### 3.2 Modifications - purpose: describe the implementation
[P13] numbered modifications in one paragraph: four items with rationale | template: {N} major modifications were made to study {X}: 1) {a}; 2) {b}; 3) {c}; and 4) {d}.
### 3.3 Pilot Studies - purpose: justify latency range and tuning
[P14] pilot 1: choose latencies | template: Pilot studies were done to first ascertain {range} that had {property}: {values}.
[P14-P15] pilot 2: tune settings | template: We played many games of {X} to get an average score, then repeatedly played {X} with {changes} until {criterion}.
### 3.4 Surveys - purpose: define measures
[P16] survey mode and scale | template: In-game surveys were used to assess {QoE}, provided only once for each {condition}.
[P17] four items listed inline with numbers | template: (1) How {adj} was it to {X}? (2) ...
[P18] what counts as QoE | template: QoE was assessed from the {nth} question, though other questions were also analyzed [{ref}].
[P19] demographics | template: A post-game demographic survey ascertained {items}. The exact text can be found online.
### 3.5 Test Procedure - purpose: sequence of a session
[P20] one paragraph: consent, briefing, acclimation, 12 versions x 3, surveys | template: Participants were first given {X} and signed {Y}. After that, the participants played through {N} versions ({a}, {b}) in a random order.
### 3.6 Testing Locations - purpose: disclose deviation
[P21] lab vs home | template: The first {N} users all tested in {place}. Due to {event}, the {M} subsequent users were tested in {place2}.
### 4 RESULTS (4.1 heading absent in extraction) - purpose: report participants, then performance
[P22] demographics and playtime effect | template: We had {N} users participate in our study. The sample skewed {x} - {counts} - similar to {reference population}.
[figure paragraphs for Fig 2 in captions block] describe axes, grouping, CIs, then visual reading | template: Figure {N} shows the {y} (y-axis) versus the {x} (x-axis). ... Visually, {observation}.
### 4.2 QoE - purpose: QoE results
[P23] (text partly lost) means and ANOVA | template: According to ANOVA tests [F(2,140)=0.615, p=0.542], there was no statistically significant {X} difference between {groups}.
[Fig 3 paragraph] axes, trend reading: "From the graph, there is a downward trend ..." 
### 4.3 Summary Results - purpose: relate QoE and score
[P24] (text partly lost) CIs, pattern, correlation | template: Visually, there appears to be a positive relationship between {A} and {B}, and statistically, the correlation is moderate r = {x}.
### 5 CONCLUSION - purpose: recap, results, future
[P25] problem restated | template: The growth in {trend} bring the challenge of {X} but opportunities for {Y}.
[P26] what the paper did | template: This paper evaluates {X} by comparing {a} to {b} - {gloss} - and {c} - {gloss}.
[P27] results recap | template: The results show that while {caveat}, {technique} reduces {harm} by about {x}% on average.
[P28] future work | template: Future work is to {continue}, perhaps with {broader}. The work is also the first step in {agenda}.
## 3. Signature phrasing
Section openers
- "In online multiplayer games, game data must travel across networks to servers and other clients" [P2]
- "Even small delays have been known to degrade player QoE [4]." [P9]
- "We had 18 users participate in our study." [P22]
- "The growth in cloud-based streaming game systems bring the challenge of latency but opportunities for new latency compensation techniques." [P25]
Paragraph openers
- "In order to mitigate the effects latency on QoE, game developers typically use latency compensation techniques [1]." [P3]
- "However, world alteration can be difficult to implement, and even inappropriate, in a multiplayer network game" [P4]
- "This paper presents an evaluation of world alteration on a game with latency" [P5]
- "A user study with 18 participants provided performance and QoE data" [P6]
- "We chose Flappy Bird as the game for our study." [P12]
- "Participants were first given a brief verbal explanation of the test and signed an informed consent form." [P20]
Transitions
- "But the emergence of cloud-based game streaming services (e.g., Google Stadia [8]) means that even single player games are affected" [P4]
- "Moreover, the game action is time-sensitive and so is affected by latency." [P12]
- "Then, additional pilot studies were done to tune the world alternation settings" [P14]
- "After that, the participants played through 12 versions of the game" [P20]
- "however, automatic world alteration also improves performance over no compensation" [P27]
Introducing figures and tables
- "Table 1 shows the final world alterations used." (caption block)
- "Figure 1 shows two screenshots of the modified FlaPy Bird" (caption block)
- "Figure 2 shows the average score (y-axis) versus the added latency (x-axis)." (caption block)
- "Figure 4 summarizes the QoE and player performance in one graph." (caption block)
Reporting results and numbers
- "both manual and automatic world alternation do improve player performance (up to 8x) and provide a better QoE (about +10%), on average." [P6]
- "Most were gamers, with 67% reporting playing games more than 6 hours a week on average." [P22]
- "The games with no added latency had an average user rating of 3.4" (Fig 3 text)
- "world alteration reduces the latency impact by about 50% on average" [P27]
- "often (35% of the time) users did not change the game from this setting" (Fig 2 text)
Statistical reporting
- "According to ANOVA tests [F(2,140)=0.615, p=0.542], there was no statistically significant QoE difference between the compensation methods." [P23]
- "statistically, the correlation is moderate r = 0.64." [P24]
- "bars around each point are 95% confidence intervals." [P24]
- "shown with 80% confidence intervals" (Fig 2 text)
Describing the game/system
- "In Flappy Bird [2], the player tries to steer a bird through a series of openings narrowed with pipes" [P12]
- "The game ends when the bird crashes into the pipes or the ground." [P12]
- "Network latency was emulated by adding a controlled amount of delay before applying a button press" [P13]
- "changing the strength of gravity, the power of the flapping wings and the size of the gaps between the pipes" [P13]
Procedure / participants / hardware
- "The first 12 users all tested in dedicated computer labs on campus, with hardware more than adequate to support the game." [P21]
- "Due to the COVID-19 outbreak, the 6 subsequent users were tested in their homes without a test proctor." [P21]
- "Users rated four aspects of the previous game on a scale from 1-low to 5-high:" [P16]
- "The sample skewed young and male" [P22]
Citing prior work
- "Chang et al. [6] found latency had a negative effect on a game's QoE, but that effect could be mitigated through compensation." [P9]
- "In this vein, other work [5] explores the potential for world alteration to compensate for latency." [P11]
- "While their work focused on the objective scores players achieved with world alteration, our work evaluates the effect" [P11]
Hedging / limiting
- "Visually, there appears to be a positive relationship between QoE and performance" [P24]
- "likely attributable to the default setting that was as easy as possible" (Fig 2 text)
- "the game is made easier so that the difficulty is similar to that with no network latency" [P3]
Limitations
- "The sample skewed young and male – 12 males and 6 females, 10 users under the age of 21" [P22]
- "while world alteration does not provide for an experience akin to that of no network latency" [P6]
Future work
- "Future work is to continue evaluation with more users, perhaps with broader demographics that better represents gamers." [P28]
- "allowing game designers to enable world alteration for cloud-based games" [P28]
Conclusion closers
- "There is a positive correlation between player performance and QoE, suggesting the benefits to world alteration" [P27]
- "the first step in a research agenda to support world alteration in a game engine (e.g., UE4)" [P28]
Abstract sentences
- "World alteration has the potential to mitigate the effects of latency by adjusting the game world" [P1]
- "This paper presents results from a user study evaluating world alteration as a latency compensation technique." [P1]
- "Data from 18 users show world alteration does not totally overcome network latency" [P1]
## 4. Figures and tables
Table 1 | 3 Modifications | table of world alteration settings per latency, last row manual initial settings; two columns in screen units for 15.5" 1920x1080 | caption "Table 1: World alteration by latency amount." (fragment, final period) | "Table 1 shows the final world alterations used." | after first reference (text said before table in a column)
Figure 1 | 3 Modifications | two screenshots (left minimal latency, right manual starting settings) | "Figure 1: FlaPy Bird with minimal latency (left) and starting manual settings (right)." (fragment, period) | "Figure 1 shows two screenshots of the modified FlaPy Bird" | on page 2 next to description
Figure 2 | 4 Results | line plot with points: score (y) vs added latency (x), grouped none/automatic/manual, 80% CIs | "Figure 2: Score versus latency, grouped by latency compensation." (fragment, period) | "Figure 2 shows the average score (y-axis) versus the added latency (x-axis)." | after reference, page 3
Figure 3 | 4.2 QoE | line plot: QoE (1-5) vs latency, same colors | "Figure 3: QoE versus latency, grouped by compensation method." | "Figure 3 shows the QoE versus added latency." | after reference
Figure 4 | 4.3 Summary | scatter: x = average score, y = average QoE, each point a latency x mode, 95% CI bars | "Figure 4: QoE versus score." (4-word fragment, period) | "Figure 4 summarizes the QoE and player performance in one graph." | after reference
Note: all captions follow "Y versus X, grouped by Z." pattern and end in a period; the figure paragraph itself states axes, then encoding, then the visual reading.
## 5. Numbers, units and statistics conventions
- Latencies written unspaced: "10ms, 100ms, 200ms, and 400ms" [P14]; "added latency" in prose otherwise
- Percent attached to numbers: "67%", "about 5%", "about 50%", "(35% of the time)"; "about +10%"
- Multipliers: "(up to 8x)"
- Counts as digits even at start: "18 users", "12 males and 6 females", "A 18-person user study" [P26]
- Means: "an average of 2.85" and "an average user rating of 3.4" (no SD reported in extracted text)
- ANOVA: "[F(2,140)=0.615, p=0.542]" in square brackets, no spaces around "="
- Correlation: "r = 0.64" with spaces around "="; labeled "moderate"
- CIs: "95% confidence intervals" in Fig 4, "80% confidence intervals" in Figs 2-3; no effect sizes
- Significance wording: "no statistically significant QoE difference"
- Rating scale: "1-low to 5-high"
- Screen specs: "15.5" screen at 1920x1080 resolution"
## 6. Notable absences
- No numbered research questions or contribution bullet list
- No hypotheses and no stated statistical power or alpha
- No effect sizes, no post-hoc tests, no SDs in extracted text
- No dedicated limitations section; limits appear only in future work and demographic remark
- No discussion section; findings go straight to conclusion
- No recruitment, compensation, session-length or exclusion details
- No tables of results; all results in figures and prose
- No definition of QoE or latency terms beyond the intro
- Related work is only about 4 short paragraphs, no subsections
- No "we found" style discussion of why results occurred beyond one-clause explanations ("owing to the easier mode")
- No acknowledgement of manual mode confound as a limitation (only noted "likely attributable")
- No footnote-free reproducibility statement beyond "The exact text can be found online."
- No participant IDs, no quotes from participants, no qualitative data
- No equations, no pseudo-code, no algorithm description of the automatic mapping (given only as Table 1)
- No explicit hypothesis-to-result mapping; results paragraphs are figure-driven
## 7. The 12 rules
1. Open the abstract with the problem in a plain declarative: "Cloud-based game streaming services add network latency to even single-player games".
2. State the headline result with the user count: "Data from 18 users show ..." followed by "does not totally ... but improves ...".
3. Define a technique by an "e.g." example in a dash-set aside, then a concrete game example ("in a shooting gallery game").
4. Use "However ... But ..." in the problem paragraph to pivot to the opportunity.
5. List system modifications inline as "1) ..., 2) ..., and 3) ..." in one sentence or paragraph.
6. Preview results in the introduction with a number and "on average", including a caveat with "while".
7. End the introduction with a one-sentence semicolon-joined roadmap: "Section 2 describes ...; Section 3 details ...; and Section 5 summarizes ...".
8. Use "users" as the person noun, not "players" or "participants" (mixed: "participants" in method, "users" in results).
9. Introduce each figure with "Figure N shows the Y (y-axis) versus the X (x-axis)." then explain grouping, CIs, then "Visually, ...".
10. Caption as a fragment "Y versus X, grouped by Z." ending in a period.
11. Report ANOVA in brackets: "[F(2,140)=0.615, p=0.542]" after "According to ANOVA tests".
12. Close with future work as "Future work is to ..., perhaps with ..." plus a research-agenda sentence ("the first step in ...").
