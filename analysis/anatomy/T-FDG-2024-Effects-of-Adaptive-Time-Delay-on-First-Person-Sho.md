# Anatomy: Effects of Adaptive Time Delay on First Person Shooter Games (T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho)

Group: tokey_first | FDG 2024, work-in-progress short paper (ACM two-column, about 4 pages) | 6 numbered sections, 7 figures, 1 table, references [1]-[10].
Extraction notes: the headings for "2", "2.1", "4" and "4.1" were lost. Two body paragraphs that begin "Figure 5 depicts" and "Figure 6 shows" were misfiled under CAPTIONS, so they are cited here as [P-F5] and [P-F6]. The first sentence of [P9] ("Figure 2 depicts ...") was misfiled the same way and is restored to [P9]. The running head uses a longer short title: "Effects of Adaptive Time Delay on Quality of Experience in First Person Shooter Games".

## 1. Study type and thinking process
- Study type: user study + system/implementation. The paper proposes a technique ("adaptive time delay") and builds a testbed game (Zombiefield) for it. It calls itself a "work-in-progress paper" [P4].
- Research questions / goals (verbatim if stated, else inferred and marked "inferred"):
  - Goal (verbatim [P1]): "This study assesses QoE for adaptive time delay with latency with a focus on the potential benefits of dynamically adding latency compared to always having a fixed latency for the round."
  - Two-aspect framing (verbatim [P4]): "There are two aspects of adaptive time delay that need to be assessed: 1) how adaptation of added latency ... impacts QoE, and 2) how unfair unequal latencies are ..."
  - Scope (verbatim [P4]): "This work-in-progress paper studies the first of these: the impact of adaptive latency on QoE."
  - inferred RQ1: How much does QoE drop as added latency rises from 0 to 150 ms? inferred RQ2: Does adaptive time delay give higher QoE and acceptability than fixed time delay? The paper has no numbered RQs or hypotheses.
- Motivation chain (5-8 bullets: context -> problem -> gap -> "this paper" -> approach -> key findings -> implications):
  - Context: FPS games are "among the most popular in esports" and demand precision and reflexes, so latency is "a critical concern" [P2].
  - Problem: network latency is "unavoidable" and unequal latencies "can cause unfairness" [P2]. Latency also lowers QoE: Quax et al. (around 100 ms) and Liu et al. (125 ms to 25 ms gives about 20% better QoE) [P5].
  - Existing fix: time delay equalizes latency [P3, P8], shown with the Client A/B treasure example (Fig 1 -> Fig 2) [P7, P9].
  - Gap: under time delay, low-latency players get added latency "even when they are not interacting with the other players" [P3].
  - This paper: "We propose adaptive time delay as a potential improvement over (fixed) time delay" [P3]. Latency is added only while players interact (Fig 3) [P10].
  - Approach: a purpose-built single-player FPS whose "network zombies" emulate player interactions, plus a 38-person within-subjects study that collects QoE and acceptability inside the game [P4, P11-P24].
  - Findings: QoE drops with latency, and adaptive time delay rates above fixed. That second point rests on the plots; the fixed-vs-adaptive t-test is not significant [P4, P-F5, P26, P-F6].
  - Implication: the first aspect "can be realized". Fairness in PvP is "our current, ongoing work" [P29, P32].
- Design decisions with their stated justification (bullet per decision: decision | reason given | short quote):
  - Custom game instead of a commercial title | features needed for the test | "build a custom FPS game named Zombiefield with features to support assessment" [P11]
  - Single player, with AI "network zombies" standing in for remote opponents | emulate interactions that trigger added latency | "some of which emulate an interaction thereby triggering adding additional latency when adaptive time delay is enabled" [P4]
  - Interaction defined as visibility | mirrors the line-of-sight example in Fig 3 | "interactions with zombies are only lagged when network zombies are visible" [P13]
  - Study QoE only and leave fairness for later | work-in-progress scope | "This work-in-progress paper studies the first of these" [P4]
  - Control, fixed and adaptive conditions | separate the effect of each compensation technique | "to assess the effects of the latency compensation techniques" [P15]
  - Latency levels 0/50/100/150 ms | none stated (the prior work cited uses 100 ms and 125 -> 25 ms [P5]) | "Latency: 0 ms, 50 ms, 100 ms, 150 ms." [P18]
  - 75 s rounds | none stated | "fixed-length rounds (75 seconds)" [P15]
  - Tutorial plus 4 min of practice with no added latency | none stated (familiarization implied) | "4 minutes of practice with no added latency before the main game rounds" [P20]
  - Round order randomized per participant | none stated (order effects implied) | "The round order was shuffled randomly for each participant." [P20]
  - QoE slider and Yes/No acceptability asked inside the game between rounds | to measure QoE and acceptability | "using a Likert scale to assess QoE and a binary question to assess acceptability" [P21]
  - Recruit players with mixed FPS experience | a spread of skill | "targeting individuals with varying amounts of FPS gaming experience" [P23]
  - Reaction time from a custom browser tool | describe the sample (later read as "typical of experienced gamers" [P25]) | "measures user response time to color changes in a web browser" [P23]
  - High-end PC with a 240 Hz monitor | none stated | "1920x1080 pixels at 240 Hz" [P19]
  - Unpaired t-tests, then a CDF | none stated for the tests; the CDF shows a difference the test did not | "Despite the lack of statistically significant difference" [P-F6]
- If a user study:
  - IVs and levels: Latency (0, 50, 100, 150 ms) x Compensation (none, fixed time delay, adaptive time delay) [P18]. The named conditions are "Control Condition", "Fixed Time Delay" and "Adaptive Time Delay" [P16].
  - Rounds: 10 per participant, "going through all combinations of the experimental parameters" [P20]. The 10 are never listed; 1 control + 3 latencies x 3 compensations = 10 is the reading that fits (inferred).
  - DVs: QoE only. "Slider from (low) 1-5 (high), how was your experience?" and "Was the round acceptable? (Yes/No)" [P22]. The slider seems to allow 0.5 steps, since Fig 7 bins at 1.0, 1.5, ... 5.0 (inferred). No performance DV is analyzed, even though score and kills appear on the HUD (Fig 4).
  - Within-subjects. Counterbalancing is a random shuffle per participant, with no Latin square [P20].
  - N = 38: 36 men and 2 women; age M=20.2, SD=3.8, range 17-37; Gamer 3.7 (0.9); FPS 2.9 (1.1); reaction time 195.6 (24.1) ms [P25, Table 1].
  - Recruitment: "university mailing lists" [P23]. Compensation: not stated. Session length: not stated (inferred: gameplay alone is 4 min practice + 10 x 75 s = 16.5 min).
  - Hardware: RTX 2080, Intel Core i9 11900K, 32 GB DDR4, Samsung 970 EVO SSD, Logitech keyboard and mouse, Lenovo legion monitor at 1920x1080 and 240 Hz [P19].
  - Questionnaires: optional pre-game questions on age, gender and self-rated gaming skill ("Gamer" and "FPS", 1-5); reaction time from a custom web tool (footnote 2) [P23]. The tutorial is in footnote 1 [P20].
  - Practice: a brief tutorial, then 4 min with no added latency [P20]. Exclusions: none reported. Ethics: IRB approval, informed consent, right to withdraw [P24].
- Analysis actually performed (descriptives, tests, models, plots) and the order in which results are presented (where [P-F5] falls relative to [P26] is inferred):
  1. Demographic descriptives in Table 1, as mean (SD) [P25].
  2. Fig 5: mean QoE against added latency for each technique, with 95% CIs. The trend is called "consistent with expectations and prior work" [P-F5].
  3. Three pairwise unpaired t-tests, pooled over latency levels: none vs fixed (significant), none vs adaptive (significant), fixed vs adaptive (not significant, p = 0.13) [P26].
  4. Fig 6: QoE CDFs for fixed and adaptive, used to argue for a shift despite the non-significant test [P-F6].
  5. Fig 7: fraction rating the round acceptable at each QoE value. This maps QoE to an acceptability threshold at about 3.0 [P27].
  6. The Discussion re-reads the results against the two aspects [P28-P29]. No ANOVA, regression, effect size, df or correction appears anywhere.
- How claims are scoped, generalized and hedged:
  - The paper is framed as work in progress and defers fairness explicitly: "leaving the impacts on fairness as future work" [P31].
  - Modal "should" carries the proposal's expected benefits: "This should preserve" [P3], "should provide" [P10], "should be better" [P28].
  - "Potential" appears throughout: "potential improvement" [P3, P10], "potential benefits" [P1, P31], "has the potential to improve" [P32].
  - The CDF evidence is flagged as visual ("in the CDFs it appears" [P-F6]). The abstract and intro, however, state the benefit without that hedge: "adaptive time delay provides an overall better player experience" [P4].
  - Generalization is limited only on testbed realism: single player, one weapon, one map [P30]. The sample (young, 94.7% male) is never named as a limitation.
  - Agreement with the literature is asserted without a citation: "consistent with expectations and prior work" [P-F5].

## 2. Section-by-section move map
Voice (global): first-person plural ("We propose", "We implement", "Our methodology", "our Institute Review Board"). Present tense for the technique, the game and the findings ("Zombiefield solicits", "shows", "indicates"); past tense for procedure ("participants played", "were recruited"). People are "users", "participants" and "players" interchangeably. Asides sit between spaced en dashes ("– i.e., ... –"). QoE is spelled out again in [P1], [P3], [P5] and [P31].

### Abstract - one paragraph of five sentences: problem, baseline and its drawback, proposal, study aim, study and headline result
[P1] Problem -> baseline -> proposal -> aim -> result: no citations, and N is the only number | template: "{Factor} impacts {property A} and {property B} in {genre} ({ABBR}) games, degrading the quality of experience (QoE). {Baseline} {mechanism} to {goal}, but has the drawback of {cost}. {Proposal} dynamically {mechanism} only when {condition}, improving {benefit} while preserving {property}. This study assesses QoE for {proposal} with {factor} with a focus on {comparison}. A {N}-person user study with a custom {genre} game shows {effect}, but less so for {proposal}."

### 1 INTRODUCTION - context, problem, proposal, two-aspect scoping, approach, headline result (3 paragraphs; no contribution list, no roadmap)
[P2] Context + problem: popular genre -> latency matters -> latency unavoidable -> unequal latency is unfair, with the mechanism after an en dash | template: "{Genre} ({ABBR}) games are among the most popular in esports, demanding {skill 1}, {skill 2}, and {skill 3}, making latency a critical concern for both developers and players [{n}, {m}]. Unfortunately, {problem} is unavoidable and {difference} can cause unfairness – {mechanism}, potentially gaining a competitive advantage [{k}]."
[P3] Baseline -> drawback -> proposal -> expected gain hedged with "should" | template: "{Baseline} is a latency compensation technique [{n}] that {mechanism}, thereby {benefit}. However, with {baseline}, {cost}. We propose {proposal} as a potential improvement over ({qualifier}) {baseline}. {Proposal} dynamically {mechanism}, only {action} when {condition}. This should preserve {kept benefit}, while improving {metric} and, hence, overall quality of experience (QoE) of {group}."
[P4] Scoping + approach + finding | template: "There are two aspects of {proposal} that need to be assessed: 1) {aspect 1 – i.e., gloss –}, and 2) {aspect 2}. This work-in-progress paper studies the first of these: {aspect 1 short}. We implement a custom {genre} game called {Name} that {premise}, {emulation detail}. We designed and conducted a user study with {Name} where users played with {conditions}, the game soliciting QoE opinions between rounds. Analysis of data from {N} users shows {effect}, but {proposal} provides {relative benefit} compared to {baseline}."

### 2 [heading lost; likely BACKGROUND] / 2.1 [heading lost; likely Responsiveness] - prior evidence that latency lowers QoE
[P5] Prior-work evidence: one mechanism sentence, then one "et al." sentence per study with ms values and the full game title | template: "Latency in {genre} games can impact {property}, affecting the player's experience. In {genre} games, {mechanism} can degrade a player's quality of experience (QoE). {Surname} et al. [{n}] showed that even {factor} around {x} ms can negatively impact QoE for players of the {genre} game {Title Year}. {Surname} et al. [{m}] observed that reducing latencies from {a} ms to {b} ms improves QoE by around {p}% for the {genre} game {Title}."

### 2.2 Fairness - defines unfairness through one concrete two-client example
[P6] Parallel opener ("also") + one-sentence definition with citation | template: "Latency in {genre} games can also impact {property} between competing players. Specifically, {cause} can provide an advantage to players with lower latencies [{n}]."
[P7] Step-by-step example on Figure 1, ending with a moral | template: "Consider the example in Figure {k} where {setup}, and Client A has a higher network latency than Client B. {Event}. However, due to Client A's higher network latency, {consequence}. Consequently, {outcome}. This scenario highlights {problem} to Client A who loses out due to having higher network latency."

### 2.3 Time Delay - applies the baseline technique to the same example, then introduces the proposal
[P8] Industry relevance + definition with a citation cluster | template: "Competitive {genre} games implement latency compensation techniques to mitigate some of the effects of network latency, showing the industry's interest in {goal} [{n}]. {Baseline} aims to address {problem} by {mechanism}, thereby {effect} [{a}, {b}, {c}, {d}]."
[P9] Example continued on Figure 2, plus a cost caveat opened by "Note, that" | template: "Figure {k} depicts an example of using {baseline} for the example in Figure {k-1}. Here, {mechanism} so that {equalized outcome}. This way, {fair outcome}. Note, that this adjustment increases {cost}, thereby decreasing {property}."
[P10] Proposal restated on Figure 3 (left and right panels) + benefit hedged with "should" | template: "We propose {proposal} as a potential improvement over ({qualifier}) {baseline} by {mechanism}, rather than {baseline behaviour}. Figure {k} illustrates an example, where {technique} is activated on the left when {condition} but is deactivated on the right when {condition}. {Proposal} should provide {group} improved {property} when {condition}, while preserving {property} when {condition}."

### 3 METHODOLOGY - one-sentence roadmap of the method
[P11] Roadmap: build, design and conduct, analyze | template: "Our methodology to evaluate the impact of {proposal} on player QoE is to build a custom {genre} game named {Name} with features to support assessment, design and conduct a user study, and analyze the results."

### 3.1 Game Environment - describes the purpose-built testbed game and how it produces each condition
[P12] Game identity, engine, screenshot, goal, list of actions | template: "{Name} is a single-player {genre} game developed in {Engine} to evaluate the effects of {factor} on {genre} game players. Figure {k} shows a screenshot of {Name}. The player interacts with the game from a {perspective}, viewing {world}, scoring points by {scoring}. {Name} supports fundamental {genre} actions – {a} and {b} – as well as {c} and {d}, in addition to settings for experimental conditions."
[P13] How the manipulation works: two entity types, then one "With {condition}, ..." sentence per condition | template: "{Name} has two distinct types of {entities}: {type 1} that {property} (i.e., {gloss}) and {type 2} that {property}. With no {factor}, {effect}. With {factor}, {effect}. With {baseline}, {effect}. With {proposal}, {effect}."
[P14] Game constants in digits: spawn cycles, probabilities, HP, damage | template: "{Entity} spawning occurs in cycles, each lasting between {a} to {b} seconds, during which {entities} are randomly spawned based on specific probabilities: there's a {p}% chance of {X}, or {Y}, along with a {q}% chance for {Z}. Each bullet inflicts {d} damage on any type of {entity}."

### 3.2 Experimental Design - conditions, parameters, hardware, procedure, questions, recruitment, ethics
[P15] Modification made for the study + lead-in ending in a colon | template: "For our study, {Name} was modified to have fixed-length rounds ({T} seconds) with configurable {factor} and {technique} parameters. The experiment has three distinct gameplay conditions to assess the effects of the {techniques}:"
[P16] Inline numbered conditions with Title-Case names and fragment definitions | template: "(1) {Condition}: {fragment}. (2) {Condition}: {fragment}, representing the standard {technique}. (3) {Condition}: {fragment}."
[P17] Lead-in line | template: "The experimental parameters are:"
[P18] Bulleted IV levels, with the unit after every value | template: "• {IV 1}: {v1} ms, {v2} ms, {v3} ms, {v4} ms. • {IV 2}: none, {level}, {level}."
[P19] Hardware in one sentence | template: "Our experimental setup had a high-performance computer equipped with an {GPU} graphics card, an {CPU} processor, {n} GB of {brand} RAM, a {SSD}, a {brand} gaming keyboard and mouse, along with a {brand} monitor with {W}x{H} pixels at {f} Hz."
[P20] Procedure: tutorial footnote, practice, rounds, randomization | template: "After a brief tutorial,{fn} participants played for {m} minutes of practice with no added latency before the main game rounds. Then, each participant played {R} rounds of the game, each round {T} seconds long, going through all combinations of the experimental parameters. The round order was shuffled randomly for each participant."
[P21] Lead-in to the in-game questions | template: "{Name} solicits in-game feedback from players between each round, using a Likert scale to assess QoE and a binary question to assess acceptability of the round conditions. The questions were:"
[P22] Bulleted questions, quoted verbatim | template: "• Slider from (low) 1-5 (high), {question}? • {Question}? (Yes/No)"
[P23] Recruitment, pre-game survey, reaction-time tool (footnote) | template: "Participants were recruited using university mailing lists targeting individuals with varying amounts of {genre} gaming experience. Pre-game data collection had optional questions about participant {a}, {b}, and {c}. We also collected participants' reaction times using a custom tool that {does}{fn}."
[P24] Ethics boilerplate | template: "The study was approved by our Institute Review Board (IRB). Participants gave informed consent prior to starting and were told they could withdraw at any time."

### 4 [heading lost; likely RESULTS] / 4.1 [heading lost; likely Demographics] - who took part
[P25] N, table pointer, how to read the table, one interpreted clause per column | template: "A total of {N} users participated in the study. Table {k} summarizes their demographics. Numeric values are means with standard deviations in parentheses. The average age was about {a} years (M={m}, SD={s}), with a range of {lo} to {hi} years and nearly all reported as male ({p}%). “{Col}” and “{Col}” were self-rated answers (1 low to 5 high) for {meaning}, respectively – {interpretation}. “{Col}” was {meaning}, in milliseconds – {interpretation}."

### 4.2 Quality of Experience - QoE by latency and technique, tests, distribution, acceptability (paragraph order partly inferred)
[P-F5] Result led by its figure: axes, series colours, CI, trend, agreement with prior work, comparison | template: "Figure {k} depicts {Y} versus {X} for the different techniques. The x-axis is the {X} in {unit} and the y-axis is the {Y} ({scale}). There are two sets of data: {colour 1} is {A} and {colour 2} is {B}. Each point is the mean value across all users for that condition, bounded by a 95% confidence interval. The graph indicates that {trend}, which is consistent with expectations and prior work. The slight separation in the {colour 1} and {colour 2} trendlines indicates that overall, {comparison}."
[P26] Three pairwise tests: significant, significant ("as does"), then "However" not significant | template: "An unpaired t-test for the {DV} between {A} (M={m}, SD={s}) and {B} (M={m}, SD={s}) conditions shows a significant difference; t = {t}, p < 0.001 at 𝛼 = 0.05, as does a comparison between {A} (...) and {C} (...); t = {t}, p < 0.001 at 𝛼 = 0.05. However, there was no statistically significant difference for {B} (...) and {C} (...); t = {t}, p = {p} at 𝛼 = 0.05."
[P-F6] Distribution figure used to keep a non-significant difference in play | template: "Figure {k} shows {DV} CDFs for {B} and {C}. Despite the lack of statistically significant difference, in the CDFs it appears that {C} has a slightly better {DV} overall (the distribution is shifted down and to the right)."
[P27] Secondary measure against the primary one, read range by range | template: "After each round, users rated {DV 1} on a scale of 1-5 and indicated if {DV 2}. Figure {k} shows {DV 2} versus {DV 1} rating. From the graph, there's more variation in {DV 2} for lower {DV 1} scores ({range}). {DV 2} rates increased from {a} to {b} as {DV 1} scores rose from {c} to {d}, suggesting {interpretation}. Most users found the experience acceptable as {DV 1} increased above {e}."

### 5 DISCUSSION AND LIMITATIONS - sets expectation against results, ties back to the two aspects, lists testbed limits
[P28] Expectation vs complication | template: "On the surface, {proposal} should be better for {outcomes} than {baseline} since {reason}. However, since {complication – i.e., gloss –} as players interact, the actual benefits are less clear. In some cases, {risk} may be worse for players than {alternative}."
[P29] Results settle it: first aspect realized, second ongoing | template: "The results show both of these aspects. {Proposal} provides for better {DV} than does {baseline}. However, the benefits are slightly worse than would be for {comparison}. This indicates that the first aspect of {proposal} – {aspect 1} – can be realized. The second aspect of {proposal} – {aspect 2} – is our current, ongoing work."
[P30] Limits of testbed realism, each set against "typical FPS games" | template: "A limitation of the current work is that the {Name} game is {limitation}. Thus, while it does provide for {what it supports}, it only emulates {real setting}. Moreover, {Name} has only one {thing} – {gloss} – whereas typical {genre} games have {variety}, which {consequence}. {Name} has only one {thing 2}, too, whereas typical {genre} games {variety}, {consequence}."

### 6 CONCLUSION - restates problem and proposal, restates study and hedged result, ongoing work
[P31] Problem -> baseline -> drawback -> proposal -> scope | template: "{Factor} significantly affects player experience in {genre} games, degrading {p1} and {p2} for {context}. To address {problem}, {baseline} {mechanism}. While {benefit}, this {drawback}. We propose {proposal}, a form of {baseline} where {mechanism}. We evaluate the potential benefits of {proposal} to player Quality of Experience (QoE), leaving the impacts on {aspect 2} as future work."
[P32] Study recap -> hedged result -> ongoing work with an e.g. | template: "A {N}-person user study had participants play short rounds of our bespoke {genre} game {Name}, each round with different amounts of {factor} and {technique} ({levels}). Analysis of the results indicates {proposal} has the potential to improve {DV} over {baseline}. Our current ongoing work is to assess {proposal} in a {setting}, where {mechanism} (e.g., {example})."

## 3. Signature phrasing (verbatim quotes, each <= 25 words, with [P#])
**Section openers**
- "First-Person Shooter (FPS) games are among the most popular in esports, demanding high levels of precision, quick reflexes, and split-second decision-making" [P2]
- "Latency in FPS games can also impact fairness between competing players." [P6]
- "Competitive FPS games implement latency compensation techniques to mitigate some of the effects of network latency" [P8]
- "Our methodology to evaluate the impact of adaptive time delay on player QoE is to build a custom FPS game named Zombiefield" [P11]
- "Zombiefield is a single-player FPS game developed in Unreal Engine to evaluate the effects of latency on FPS game players." [P12]
- "For our study, Zombiefield was modified to have fixed-length rounds (75 seconds) with configurable latency and time delay parameters." [P15]
- "A total of 38 users participated in the study." [P25]
- "On the surface, adaptive time delay should be better for player performance and experience than fixed time delay since the average latency is lower." [P28]
- "Network latency significantly affects player experience in FPS games, degrading responsiveness and fairness for PvP encounters." [P31]

**Paragraph openers**
- "Time delay is a latency compensation technique [5] that equalizes latency across clients" [P3]
- "There are two aspects of adaptive time delay that need to be assessed:" [P4]
- "Zombiefield has two distinct types of AI-controlled zombies:" [P13]
- "Zombie spawning occurs in cycles, each lasting between 5 to 10 seconds" [P14]
- "The experimental parameters are:" [P17]
- "After a brief tutorial,[fn 1] participants played for 4 minutes of practice with no added latency before the main game rounds." [P20]
- "Participants were recruited using university mailing lists targeting individuals with varying amounts of FPS gaming experience." [P23]
- "After each round, users rated their experience on a scale of 1-5 and indicated if they found the round acceptable." [P27]
- "The results show both of these aspects." [P29]

**Transitions**
- "Unfortunately, latency from the network in online multiplayer environments is unavoidable" [P2]
- "However, with time delay, players with a lower latency have their latency increased even when they are not interacting with the other players." [P3]
- "Specifically, disparities in network latencies can provide an advantage to players with lower latencies [9]." [P6]
- "Consequently, the player on Client B secures the treasure, leaving the player on Client A empty-handed." [P7]
- "This scenario highlights unfairness to Client A who loses out due to having higher network latency." [P7]
- "Note, that this adjustment increases Client B’s response time over their base network latency, thereby decreasing their responsiveness." [P9]
- "Then, each participant played 10 rounds of the game, each round 75 seconds long, going through all combinations of the experimental parameters." [P20]
- "However, since the latency adapts frequently – i.e., goes from low to high and back – as players interact, the actual benefits are less clear." [P28]
- "Thus, while it does provide for assessment of adaptive versus fixed time delay, it only emulates an FPS game with player-to-player interactions." [P30]

**Introducing figures/tables**
- "Consider the example in Figure 1 where two players are connected to the same server" [P7]
- "Figure 2 depicts an example of using time delay for the example in Figure 1." [P9]
- "Figure 3 illustrates an example, where time delay is activated on the left when opposing players can see each other" [P10]
- "Figure 4 shows a screenshot of Zombiefield." [P12]
- "Table 1 summarizes their demographics. Numeric values are means with standard deviations in parentheses." [P25]
- "Figure 5 depicts QoE versus latency for the different techniques." [P-F5]
- "The x-axis is the added latency in milliseconds and the y-axis is the QoE (1-low to 5-high)." [P-F5]
- "There are two sets of data: blue is fixed time delay and green is adaptive time delay." [P-F5]
- "Each point is the mean value across all users for that condition, bounded by a 95% confidence interval." [P-F5]
- "Figure 6 shows QOE CDFs for fixed time delay and adaptive time delay." [P-F6]
- "Figure 7 shows user acceptance versus QoE rating. From the graph, there’s more variation in acceptability for lower QOE scores (1-2.5)." [P27]

**Reporting results and numbers**
- "The graph indicates that the QOE generally decreases as latency increases, which is consistent with expectations and prior work." [P-F5]
- "The slight separation in the blue and green trendlines indicates that overall, users reported a better experience with adaptive time delay" [P-F5]
- "Acceptance rates increased from 0 to 0.6 as QoE scores rose from 1 to 2.5" [P27]
- "Most users found the experience acceptable as QoE increased above 3.0." [P27]
- "The average age was about 20 years (M=20.2, SD=3.8), with a range of 17 to 37 years and nearly all reported as male (94.7%)." [P25]
- "“Reactions” was the average reaction time, in milliseconds – reactions were fast, on average, typical of experienced gamers." [P25]
- "Analysis of data from 38 users shows a degradation in QoE with latency, but adaptive time delay provides an overall better player experience" [P4]
- "Adaptive time delay provides for better QoE than does fixed time delay." [P29]
- "However, the benefits are slightly worse than would be for a fixed (i.e., constant) latency at the average adaptive value." [P29]

**Statistical reporting**
- "An unpaired t-test for the QoE between without time delay (M=4.2, SD=0.6) and with fixed time delay (M=3.5, SD=1.1) conditions shows a significant difference" [P26]
- "t = 4.99, p < 0.001 at 𝛼= 0.05" [P26]
- "as does a comparison between without time delay (M=4.2, SD=0.6) and adaptive time delay (M=3.7, SD=1.0); t = 3.77, p < 0.001" [P26]
- "However, there was no statistically significant difference for fixed time delay (M=3.5, SD=1.1) and adaptive time delay (M=3.7, SD=1.0)" [P26]
- "t = -1.53, p = 0.13 at 𝛼= 0.05." [P26]
- "Despite the lack of statistically significant difference, in the CDFs it appears that adaptive time delay has a slightly better QoE overall" [P-F6]

**Describing the game/system**
- "We implement a custom FPS game called Zombiefield that pits players against endless hordes of computer-controlled zombies" [P4]
- "Zombiefield supports fundamental FPS actions – moving and shooting – as well as sprinting and scoped aiming, in addition to settings for experimental conditions." [P12]
- "standard zombies that do not require player interactions to go to the server (i.e., no network latency is required to resolve interactions with them)" [P13]
- "With no network latency, interactions with all zombies is minimally delayed. With network latency, interactions with network zombies gets less responsive." [P13]
- "With adaptive time delay, interactions with zombies are only lagged when network zombies are visible." [P13]
- "there’s a 50% chance of spawning three weak (standard) zombies, which are the slowest and have 2 HP each" [P14]
- "Each bullet inflicts 1 damage on any type of zombie." [P14]
- "Adaptive time delay dynamically adjusts when to equalize latencies, only adding latency to the lower latency player" [P3]

**Describing procedure/participants/hardware**
- "Our experimental setup had a high-performance computer equipped with an RTX 2080 graphics card, an Intel Core i9 11900K processor" [P19]
- "a Logitech gaming keyboard and mouse, along with a Lenovo legion monitor with 1920x1080 pixels at 240 Hz." [P19]
- "(1) Control Condition: Gameplay with no added latency. (2) Fixed Time Delay: Fixed amount of added latency for the entire round" [P16]
- "• Latency: 0 ms, 50 ms, 100 ms, 150 ms. • Compensation: none, fixed time delay, adaptive time delay." [P18]
- "The round order was shuffled randomly for each participant." [P20]
- "Zombiefield solicits in-game feedback from players between each round, using a Likert scale to assess QoE and a binary question to assess acceptability" [P21]
- "• Slider from (low) 1-5 (high), how was your experience? • Was the round acceptable? (Yes/No)" [P22]
- "Pre-game data collection had optional questions about participant age, gender, and self-rated gaming skill." [P23]
- "We also collected participants’ reaction times using a custom tool that measures user response time to color changes in a web browser" [P23]
- "The study was approved by our Institute Review Board (IRB)." [P24]
- "Participants gave informed consent prior to starting and were told they could withdraw at any time." [P24]
- "“Gamer” and “FPS” were self-rated answers (1 low to 5 high) for experience as a gamer and FPS player, respectively" [P25]

**Citing prior work**
- "Quax et al. [7] showed that even network latencies around 100 ms can negatively impact QoE for players of the FPS game Unreal Tournament 2003." [P5]
- "Liu et al. [4] observed that reducing latencies from 125 ms to 25 ms improves QoE by around 20%" [P5]
- "making latency a critical concern for both developers and players [2, 10]." [P2]
- "showing the industry’s interest in improving competitive play in the presence of network latency [5]." [P8]
- "by artificially adding delay to messages for players with lower network latency, thereby equalizing latencies [1, 3, 6, 8]." [P8]

**Hedging/limiting**
- "This should preserve the fairness gain from fixed time delay, while improving the average responsiveness and, hence, overall quality of experience (QoE)" [P3]
- "Adaptive time delay should provide players with lower network latencies improved responsiveness when not interacting with other players" [P10]
- "This work-in-progress paper studies the first of these: the impact of adaptive latency on QoE." [P4]
- "In some cases, the varying latency values caused by adaptation may be worse for players than a fixed latency." [P28]
- "suggesting users were more likely to view the game favorably as QOE improved from low to mid-range." [P27]
- "This indicates that the first aspect of adaptive time delay – that the player experience for fixed time delay can be improved – can be realized." [P29]

**Limitations**
- "A limitation of the current work is that the Zombiefield game is single player." [P30]
- "Moreover, Zombiefield has only one weapon – a fully automatic rifle – whereas typical FPS games have multiple weapon choices" [P30]
- "which players may switch to based on their network latency." [P30]
- "Zombiefield has only one map, too, whereas typical FPS games are played over a range of maps styles" [P30]

**Future work**
- "The second aspect of adaptive time delay – that players with different network latencies can have a fair gaming experience – is our current, ongoing work." [P29]
- "leaving the impacts on fairness as future work." [P31]
- "Our current ongoing work is to assess adaptive time delay in a PvP FPS game setting" [P32]

**Conclusion closers**
- "To address unfairness, time delay adds a fixed amount of latency to players with low latency" [P31]
- "While fair, this degrades the low-latency player experience even when they are not interacting with high-latency players." [P31]
- "We propose adaptive time delay, a form of time delay where equalizing latency is only added to a low-latency player" [P31]
- "A 38-person user study had participants play short rounds of our bespoke FPS game Zombiefield, each round with different amounts of latency and compensation" [P32]
- "Analysis of the results indicates adaptive time delay has the potential to improve player quality of experience over fixed time delay." [P32]

**Abstract sentences**
- "Latency impacts individual responsiveness and player-versus-player fairness in first-person shooter (FPS) games, degrading the quality of experience (QoE)." [P1]
- "Time delay applies a fixed latency to players with lower latency to make the game fair, but has the drawback of adding latency" [P1]
- "Adaptive time delay dynamically adds latency only when players interact, improving average responsiveness while preserving fairness." [P1]
- "This study assesses QoE for adaptive time delay with latency with a focus on the potential benefits of dynamically adding latency" [P1]
- "A 38-person user study with a custom FPS game shows degredations to QoE with latency, but less so for adaptive time delay." [P1]

## 4. Figures and tables
- Fig 1 | 2.2 Fairness | conceptual network diagram (crop not opened; the text describes a server, Client A with higher latency, Client B, and a "treasure") | "Unfairness due to latency in a network game." - title-like noun phrase, ends with a period | "Consider the example in Figure 1 where two players are connected to the same server" [P7] | p2, near its first mention.
- Fig 2 | 2.3 Time Delay | conceptual diagram of the same scenario, with the server delaying messages to Client B (crop not opened) | "Fixed time delay to improve fairness." - fragment of the form "{Technique} to improve {property}.", ends with a period | "Figure 2 depicts an example of using time delay for the example in Figure 1." [P9] | p2, next to Fig 1.
- Fig 3 | 2.3 Time Delay | two-panel schematic. Left, "Time Delay Enabled": a green check box above two black silhouettes of soldiers aiming at each other, joined by a thin grey sight line. Right, "Time Delay Disabled": a dark-red X box and a thick black bar labelled "Obstacle". Serif labels; no (a)/(b) letters | "Adaptive time delay to improve responsiveness while maintaining fixed time delay fairness." - long fragment, ends with a period | "Figure 3 illustrates an example, where time delay is activated on the left ... but is deactivated on the right" [P10] | p2, near its first mention.
- Fig 4 | 3.1 Game Environment | full-column game screenshot: dark night scene, a glowing orange zombie, a first-person rifle with a red-dot sight, small-caps HUD counters in both top corners (score/kills; round time/rounds, partly legible) | "Zombiefield screenshot showing the player in first-person combat with AI-controlled zombies." - fragment with a participle, ends with a period | "Figure 4 shows a screenshot of Zombiefield." [P12] | top of a p3 column (the running head shows in the crop).
- Table 1 | 4.1 demographics | one-row booktabs table with a bold header: Users | Age | Gender | Gamer | FPS | Reactions = "38 | 20.2 (3.8) | ♂36 ♀2 | 3.7 (0.9) | 2.9 (1.1) | 195.6 (24.1)". Mean (SD) to one decimal; no units in the header | "Participant demographics" - two-word title-like label with no period, set above the table | "Table 1 summarizes their demographics." [P25] | p3, in the text flow right after the paragraph that cites it and directly before the "4.2 Quality of Experience" heading.
- Fig 5 | 4.2 | line chart. x "Latency (ms)" at 0/50/100/150; y "QoE" from 1.0 to 5.0 (the full scale, ticks every 0.5). Blue dash-dot "Fixed Time Delay" and green dashed "Adaptive Time Delay", both with circle markers; both lines start from a shared red 0 ms control point that has no legend entry. Each point is a mean with capped 95% CI bars, the two series nudged apart on x; legend lower-left; matplotlib defaults with no grid or title | "QoE versus latency." - "{Y} versus {X}." fragment, ends with a period | "Figure 5 depicts QoE versus latency for the different techniques." [P-F5] | top of a p4 column (the running head shows in the crop).
- Fig 6 | 4.2 | empirical CDF drawn as step lines with no markers. x "Quality of Experience (QoE)" 1.0-5.0; y "CDF" 0.0-1.0. Same colours and line styles as Fig 5; legend upper-left | "Distribution of QoE scores." - fragment, ends with a period | "Figure 6 shows QOE CDFs for fixed time delay and adaptive time delay." [P-F6] | p4, below Fig 5.
- Fig 7 | 4.2 | point-and-line chart. x "QoE" 1.0-5.0 in 0.5 bins; y "Fraction Acceptable" 0.0-1.0. One black dotted line with black circle markers and capped error bars; the bar type is not stated, and the lowest bar runs below 0 (not clipped); no legend | "Acceptable fraction versus QoE." - "{Y} versus {X}." fragment, ends with a period. The caption wording differs from the axis label "Fraction Acceptable" | "Figure 7 shows user acceptance versus QoE rating." [P27] | p4, below Fig 6.
- Overall: three schematics in Background, one screenshot in Method, one table, three result plots in matplotlib. Everything is single-column; figure captions go below and the table caption above. Every float is introduced as "Figure N {depicts|shows|illustrates} ...", and the colours are spelled out in prose ("blue is fixed time delay and green is adaptive time delay").

## 5. Numbers, units and statistics conventions
- Latency is digits + space + "ms", with the unit repeated for every item in a list: "0 ms, 50 ms, 100 ms, 150 ms." [P18]; "around 100 ms" and "from 125 ms to 25 ms" [P5]. It is spelled out when narrating an axis or a column: "the added latency in milliseconds" [P-F5], "in milliseconds" [P25]. Axis label: "Latency (ms)".
- Durations use digits with the unit spelled out: "(75 seconds)" [P15], "75 seconds long" and "4 minutes of practice" [P20], "between 5 to 10 seconds" [P14]. There are no "s" or "min" abbreviations.
- Hardware: "32 GB" and "1920x1080 pixels at 240 Hz" (lowercase x, no spaces) [P19]. Model names appear as sold: "RTX 2080", "Intel Core i9 11900K", "Samsung 970 EVO SSD".
- Percent has no space before %: "50% chance", "10% chance" [P14], "around 20%" [P5], "(94.7%)" [P25], "95% confidence interval" [P-F5].
- Every measured quantity is in digits, even small ones: "2 HP", "15 HP", "1 damage" [P14], "10 rounds" and "4 minutes" [P20]. The participant count becomes a hyphenated compound: "38-person user study" [P1, P32].
- Counts of kinds of things are spelled out: "two aspects" [P4], "two distinct types" [P13], "three distinct gameplay conditions" [P15], "one strong (networked) zombie" [P14], "only one weapon", "only one map" [P30], "two sets of data" [P-F5].
- The rating scale is written several ways, always with a hyphen rather than an en dash: "(low) 1-5 (high)" [P22], "(1 low to 5 high)" [P25], "(1-low to 5-high)" [P-F5], "on a scale of 1-5" [P27]. Rating ranges: "(1-2.5)", "from 1 to 2.5", "above 3.0" [P27].
- Proportions are 0-1 decimals, not percentages: "Acceptance rates increased from 0 to 0.6" [P27]; axis "Fraction Acceptable".
- Means and SDs in prose: "(M=20.2, SD=3.8)" [P25], "(M=4.2, SD=0.6)" [P26]. Capital M and SD, no spaces around "=", one decimal. They follow the condition name, or a rounded value: "about 20 years (M=20.2, SD=3.8)".
- Means and SDs in tables: "20.2 (3.8)", "195.6 (24.1)", explained by "Numeric values are means with standard deviations in parentheses." [P25]. Gender is given as symbol counts, "♂36 ♀2" (Table 1).
- Confidence intervals appear only in plots: "bounded by a 95% confidence interval" [P-F5]. No numeric CI bounds are given anywhere.
- Test format: name the test, give each condition's (M, SD), state the verdict, then a semicolon and the statistics: "shows a significant difference; t = 4.99, p < 0.001 at 𝛼= 0.05" [P26]. t has 2 decimals and keeps its sign ("t = -1.53"). p is either "p < 0.001" or exact to 2 decimals ("p = 0.13"). Alpha is restated after every test (typeset as math; the extraction drops a space). There are no df, no per-test n and no assumption checks.
- There are no effect sizes; size is described in words: "slight separation" [P-F5], "slightly better QoE overall" [P-F6], "slightly worse" [P29].
- Significance wording: "shows a significant difference", "there was no statistically significant difference" [P26], "Despite the lack of statistically significant difference" [P-F6].
- Approximators come before rounded values: "about 20 years" [P25], "around 100 ms", "around 20%" [P5].
- Citations are ACM numeric brackets placed before the period, with multiple references in ascending order and comma-separated: "[2, 10]" [P2], "[1, 3, 6, 8]" [P8]. Numbers follow the alphabetical reference list, not order of appearance (the first citations are [2, 10], then [9], then [5]).
- The metric's spelling drifts: mostly "QoE", but "QOE" in [P-F5], [P-F6] and [P27]. Other slips include "degredations" [P1] and "experience gamers" [P25]. These are not conventions to copy.

## 6. Notable absences (things this paper never does)
- No numbered RQs or hypotheses, even though predictions are made with "should" [P3, P10, P28].
- No contribution bullet list and no "rest of this paper" roadmap; the intro ends on the headline finding [P4].
- No standalone related-work survey. Two QoE studies get one sentence each [P5], and time-delay work is only a citation cluster [P8]. Nothing is cited after Section 2, not even the "prior work" in "consistent with expectations and prior work" [P-F5].
- No objective performance analysis (score, kills, deaths, accuracy), although the HUD shows these (Fig 4) and [P28] speaks of "player performance".
- Never reports how much latency adaptive time delay actually added, or how often it was triggered, although [P29] compares against "the average adaptive value".
- No implementation detail on how latency is injected or how quickly adaptation switches. "Added gradually" appears only as ongoing work [P32].
- No ANOVA, regression or mixed model; no effect sizes, df, multiple-comparison correction or normality check. The t-tests are unpaired despite the within-subjects design, and they pool all latency levels.
- No per-latency statistical comparison; latency effects are read off Fig 5 only.
- No participant compensation, total session length, exclusions or outlier handling. Counterbalancing is a random shuffle, not a Latin square.
- No free-text or qualitative feedback.
- No limitation about the sample (young; 36 of 38 male; recruited from university lists). The limitations cover the testbed only [P30].
- No separate Future Work section. Future work appears in [P29] and [P31]-[P32] as "our current, ongoing work".
- No equations, pseudocode or architecture diagram. No subfigure letters; the Fig 3 panels are "on the left" and "on the right".
- No plot titles, grid lines or annotations inside plots. The abstract has no number other than N and no p-values.

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style (each rule concrete and checkable)
1. Abstract: one paragraph of exactly five sentences, with no citations or statistics and N as the only number. The five moves are:
   - the problem -> QoE;
   - the baseline, "..., but has the drawback of ...";
   - the proposal, "dynamically ... only when ..., improving ... while preserving ...";
   - "This study assesses QoE for ... with a focus on ...";
   - "A {N}-person user study with a custom {genre} game shows ..., but less so for {proposal}."
2. Introduction: three paragraphs, with no contribution list and no roadmap.
   - (a) Genre importance -> latency -> unfairness, ending on a citation.
   - (b) The baseline; "However, with {baseline}, ..."; "We propose {X} as a potential improvement over ({qualifier}) {baseline}."; "This should preserve ..., while improving ...".
   - (c) "There are two aspects of {X} that need to be assessed: 1) ..., and 2) .... This work-in-progress paper studies the first of these: ...". Then "We implement ...", "We designed and conducted a user study with {Game} where ...", and "Analysis of data from {N} users shows ..., but ...".
3. Explain the problem with one concrete two-client story: Client A has higher latency than Client B, and both race for an item the server drops. Carry it across sequential schematic figures:
   - "Consider the example in Figure 1 where ...";
   - "Figure 2 depicts an example of using {technique} for the example in Figure 1.";
   - "Figure 3 illustrates an example, where ... on the left ... on the right ...".
   End the story with "This scenario highlights {problem} to Client A who ...".
4. Cite prior user studies one sentence each, in the form "{Surname} et al. [n] showed/observed that {effect in ms and/or %} for (players of) the FPS game {full title}". Cite a family of techniques as an ascending cluster at the end of the sentence ("thereby equalizing latencies [1, 3, 6, 8].").
5. Methodology:
   - Open with a one-sentence roadmap: "Our methodology to evaluate ... is to build a custom {genre} game named {Name} with features to support assessment, design and conduct a user study, and analyze the results."
   - Split into "Game Environment" and "Experimental Design".
   - The game paragraph gives the engine, perspective, scoring and an en-dash list of actions ("– moving and shooting –"). Then one "With {condition}, ..." sentence per condition. Then the exact constants (%, HP, damage) in digits.
6. Conditions and questions:
   - Conditions are an inline numbered list: "(1) Control Condition: ... (2) Fixed Time Delay: ... (3) Adaptive Time Delay: ...".
   - Then "The experimental parameters are:" with bullets such as "• Latency: 0 ms, 50 ms, 100 ms, 150 ms.", the unit after each value.
   - In-game questions are quoted verbatim as bullets after "The questions were:".
7. Hardware, procedure and ethics:
   - Hardware is one sentence starting "Our experimental setup had a high-performance computer equipped with ...": GPU, CPU, RAM with brand, SSD, keyboard/mouse brand, then "along with" the monitor at "{W}x{H} pixels at {f} Hz".
   - The procedure runs tutorial (footnote) -> "{m} minutes of practice with no added latency" -> "{R} rounds ..., each round {T} seconds long, going through all combinations of the experimental parameters" -> "The round order was shuffled randomly for each participant."
   - Then recruitment ("using university mailing lists targeting ..."), then the two-sentence IRB boilerplate, verbatim.
8. Demographics:
   - Open with "A total of {N} users participated in the study. Table 1 summarizes their demographics. Numeric values are means with standard deviations in parentheses."
   - Use a one-row table (Users | Age | Gender | Gamer | FPS | Reactions) with "mean (SD)" to one decimal and gender as "♂n ♀n".
   - Gloss each column in curly quotes followed by an en-dash verdict ("– reactions were fast, on average, typical of experienced gamers").
9. Each result paragraph starts from its figure and describes the encoding before the finding: "Figure N depicts {Y} versus {X} for the different techniques. The x-axis is ... and the y-axis is .... There are two sets of data: blue is {A} and green is {B}. Each point is the mean value across all users for that condition, bounded by a 95% confidence interval. The graph indicates that ..., which is consistent with expectations and prior work."
10. Tests:
   - Format: "An unpaired t-test for the {DV} between {A} (M=x.x, SD=x.x) and {B} (M=x.x, SD=x.x) conditions shows a significant difference; t = x.xx, p < 0.001 at 𝛼 = 0.05".
   - Chain the next test with ", as does a comparison between ...", and the null result with "However, there was no statistically significant difference for ...".
   - Follow a null result with a CDF figure and "Despite the lack of statistically significant difference, in the CDFs it appears that ...".
   - Never give df or effect sizes.
11. Figures:
   - Captions are short noun-phrase fragments ending in a period ("QoE versus latency.", "Distribution of QoE scores.", "Acceptable fraction versus QoE."). The table caption sits above the table with no period ("Participant demographics").
   - Plots use matplotlib defaults: no grid, no title, legend inside the axes. The y-axis spans the whole 1.0-5.0 rating scale.
   - The baseline is blue dash-dot and the proposal green dashed, with circle markers and capped 95% CI bars nudged apart on x.
   - Axis labels carry units in parentheses ("Latency (ms)").
12. Ending:
   - One "DISCUSSION AND LIMITATIONS" section of three paragraphs:
     - "On the surface, {X} should be better ... since .... However, ... the actual benefits are less clear."
     - "The results show both of these aspects. ... first aspect ... can be realized. The second aspect ... is our current, ongoing work."
     - "A limitation of the current work is that ... Moreover, ... whereas typical FPS games ... too, whereas typical FPS games ...".
   - Then a two-paragraph "CONCLUSION":
     - Problem, baseline, "While fair, this degrades ...", "We propose {X}, a form of {baseline} where ...", and "leaving ... as future work."
     - "A {N}-person user study had participants play short rounds of our bespoke {genre} game {Name}, ...", "Analysis of the results indicates {X} has the potential to improve ...", and "Our current ongoing work is to ...".
