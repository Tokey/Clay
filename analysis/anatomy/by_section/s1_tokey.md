# Anatomy section 1 (study type and thinking process), tokey papers

### C-Jour-2026_fps-500-tomm-26 (tokey_first)
Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26)

- Study type: user study + journal extension. It extends the NOSSDAV 2025 workshop paper [16] with "additional analysis of the user study results" and "a comparison of our findings with prior work" [P6]. It also includes system/implementation work: a bespoke Unity game, Lead Rush, with end-to-end latency measured by the NVIDIA Reflex Analyzer. Venue: ACM TOMM 2026.
- Research questions / goals: the paper has no numbered RQs or hypotheses. Verbatim goals: "What is not well-known is to what extent gamers benefit from ultra-high frame rates in terms of player performance and quality of experience." [P1]; "To identify where frame rate gains stop being meaningful" [P54]; "are results from previous experiments confirmed by our experiments?" [P85]. Inferred: RQ1, the effect of 7-500 f/s on score and accuracy; RQ2, the effect on perceived smoothness (QoE); RQ3, the effect on behavior (mouse movement, ADS, reloads) and whether mouse movement shapes how players perceive frame rate ("We conjecture ..." [P62]); RQ4, agreement with five prior frame-rate studies.
- Motivation chain:
  - Context: games "continue to drive many advances in computer technologies", and competitive esports FPS players seek out high frame rate monitors and GPUs [P2].
  - Mechanism: higher frame rates give smoother motion (Fig. 1) and make events visible sooner, i.e., lower latency (Fig. 2). The benefit is limited by the system's base latency [F1-body, P3].
  - Gap: "the extent to which high frame rates affect player performance and quality of experience (QoE) in FPS games remains underexplored" [P4].
  - Stakes: "1) system developers focus on technologies that matter to players, and 2) players decide on upgrades or settings" [P4].
  - This paper: a bespoke FPS game (Lead Rush), 12 frame rates from 7 to 500 f/s, and a 44-person within-subjects study. The journal version adds more analysis and a cross-study comparison against digitized prior results [P5, P6, P68].
  - Findings: performance rises sharply, then flattens. Statistically it "saturates by about 30 f/s"; visually the plateau starts at 60-90 f/s. Smoothness gains are significant "through about 75 f/s" and the trend keeps rising to 500 f/s. More mouse movement makes players more sensitive to frame rate [P55, P64, P91].
  - Implications: "diminishing returns for performance once latency becomes extremely low", but experience still improves above 90 f/s. Prior trends are confirmed "particularly in the 7–90 f/s region" [P91, P92].
- Design decisions (decision | reason given | quote):
  - Bespoke game, not a commercial title | control, and core mechanics only | "focuses on core FPS mechanics while supporting frame rates up to 500 f/s" [P5]
  - Manipulate frame rate only, with no injected latency | prior work mixed the two | "our research isolates frame rate as the primary factor of interest" [P24]
  - Unmodified Unity loop, using the engine's frame limiter (Application.targetFrameRate) | adds no latency | "rather than via manual frame pacing or sleep-based throttling in our code" [P33]
  - VSync off | no wait for the refresh; the 500 Hz panel prevents tearing | "avoiding additional wait time for the next display refresh interval" [P35]
  - 12 rates, each played twice, in 1-minute rounds | round length pilot-tested; the specific levels are not justified | "That was deemed long enough in our pilot tests" [P88]
  - Practice rounds at 500 f/s, then 7 f/s | show both extremes and the QoE item | "to familiarize participants with the highest and lowest frame rate conditions" [P43]
  - Latin square row chosen by a saved session ID | balance order | "to balance frame rate conditions across sessions" [P38]
  - High-end PC with a monitor overclocked to 500 Hz | sustain extreme rates | "This PC allowed Lead Rush to run consistently at extremely high frame rates." [P44]
  - Measure end-to-end latency at each rate | show latency beyond FT/2 | "characterize the actual hidden latency present in Lead Rush beyond the average render delay" [P36]
  - Plot every DV against both frame rate and frame time | each axis magnifies one end of the range | "The frame rate graph allows for closer scrutiny of the high frame rates (low frame times)" [F5-body]
  - Accuracy alongside score | a lower-level measure that rules out strategy | "accuracy, which provides a lower-level performance measure" [P49]
  - Welch's t-tests on adjacent pairs, with Bonferroni as a check | find where gains stop; variances are unequal | "Welch’s is used because variances differ across conditions" [P54]
  - Skill = mean session score, split into three groups | a proxy | "We categorized players based on their average score across the entire session as a proxy for skill" [P57]
  - Control readings from a still mouse | rule out sensor noise | "repeated readings of a still mouse at 500 f/s found all readings to be zero" [P56]
  - Prior curves digitized by an LLM, checked by hand, and normalized to the lowest common rate | make different metrics comparable | "with completion times inverted so that higher values mean better performance" [P68]
  - The most similar prior condition is chosen | comparability | "as it most closely matched our methodology" [P71]
- User study:
  - IV: frame rate, 12 levels (7, 15, 30, 45, 60, 75, 90, 120, 165, 240, 360, 500 f/s), within-subjects. Each level is played twice, for 24 one-minute main rounds. Order comes from a Latin square row picked by a session ID that is incremented and saved to a file.
  - Performance DVs: score (+10 per hit, +100 per kill, -100 per death; can be negative) and accuracy (shots hit / shots fired, %). Behavior DVs: mouse movement (degrees of camera rotation per round), ADS duration (s), tactical reload count.
  - QoE DV: one item after every round, "Rate the Smoothness of the Round - 1 (Very Choppy) to 5 (Very Smooth)", on a slider with 0.1 increments.
  - N = 44; age M = 21.6, SD = 5.5 (range 18-38); 68% male (Table 1: ♂30 ♀12 ⚥2). Self-ratings on 1-5 scales: gaming skill M = 3.3, FPS skill with mouse and keyboard M = 2.9, likes games M = 4.4. Reaction time M = 196.5 ms.
  - Recruitment: department emails and an official Discord playtesting channel; scheduling through Slottr; IRB approved; signed consent; optional demographic survey; reaction time test.
  - Compensation: a raffle for a $25 Amazon eGift card, plus a $10 eGift card for the highest scorer. Sessions took about 30 minutes. Practice: 2 one-minute rounds (500 f/s, then 7 f/s).
  - Hardware: ALIENWARE AW2524H overclocked to 500 Hz, 1920x1080; Intel Core i9-11900K; 32 GB DDR4; NVIDIA 4070 Super FE; Samsung 970 Evo SSD; Logitech G502; Unity 2023; VSync off.
  - Testbed check: NVIDIA Reflex Analyzer over 12 rounds (one per rate), using a box that changes color on click. Standard deviations of the achieved frame rates were 0.00-0.15.
  - Exclusions: none reported. Unit of analysis: per-round observations, 88 per rate (44 × 2). Table 2's df values of 117-174 imply that rounds were treated as independent samples.
- Analysis performed, in this order: (1) testbed validation inside Methods (Fig. 4, frame-rate SDs); (2) demographics (Table 1); (3) QoE vs frame rate and frame time (Fig. 5); (4) score (Fig. 6), then accuracy (Fig. 7); (5) Welch's t-tests on the 11 adjacent pairs for each metric, with Cohen's d and a Bonferroni check (Table 2); (6) behavior: mouse movement with a trendline (Fig. 8), skill groups (Fig. 9), linear fits of binned QoE vs mouse movement with R² at 7 and 500 f/s (Fig. 10), and the slope at each frame rate (Fig. 11); (7) cross-study comparison: a summary table (Table 3), a recap of each study's method, overlays of normalized % change in performance (Fig. 12a-e) and of playability vs smoothness (Fig. 13a-b), then a summary. Descriptives are always means with 95% CIs. There is no omnibus test or model. QoE comes before performance.
- Claims scoping and hedging:
  - Trend words carry the claims ("rises sharply", "flattens", "nearly linear", "slight upward slope"). Significance wording appears only in Section 4.4.
  - A non-significant QoE trend at the upper rates is kept but hedged: "suggests a meaningful improvement ... that warrants further investigation with a larger sample size" [P55].
  - Mechanisms are hedged ("This suggests", "likely", "may", "We conjecture"). System claims are limited to "within the conditions of our study" [P35].
  - The saturation point changes between sections: the Abstract says "levels out after about 90 f/s"; 4.3.1 says "almost no change from 60 f/s to 500 f/s"; 4.4 says "saturates by about 30 f/s"; the Conclusion says "little benefit for frame rates higher than 120 f/s".
  - Generalization relies on replication ("valuable for generalizing findings beyond the experience of any individual experiment" [P85]) and on three limitations (fixed rates, a single enemy and weapon, 1-minute rounds), each ending in "may" or "possibly".

### T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s- (tokey_first)
Demonstration of Network Latency and the Peeker's Advantage in First-person Shooter Games (T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s-)

- Study type: tool/demo (2-page FDG '24 demonstration paper) combined with a one-table summary of the user study from the companion full paper ("This demonstration accompanies our recently accepted paper on this topic [2]." [P3]; companion = corpus doc T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag).
  - Source check (PDF verified): ACM two-column, 12 paragraphs, 3 figures, 1 table, 1 footnote, 4 references. The heading "1 INTRODUCTION" exists (the extractor labelled it "Front"). There is NO abstract, CCS concepts or keywords block. The author block has two affiliations (5 WPI + 3 NVIDIA co-authors).
- Research questions / goals:
  - No RQs, hypotheses or contribution list are stated anywhere.
  - Goal (verbatim): "Our demonstration lets participant experience the peeker’s advantage." [P4]
  - Goal (verbatim): "Our demonstration is designed to let participants experience the FPS peeker’s advantage" [P12]
  - Inferred: let visitors feel, from both roles, how unequal client-server latency (and peeker distance) shifts who wins a corner encounter, and advertise the full paper.
- Motivation chain:
  - Context: FPS games "are among the most popular genres"; peeking "is part of the core FPS gameplay" [P1].
  - Problem/mechanism: the advantage "arises in part due to the FPS network architecture", narrated hop by hop on the Figure 1 timeline [P1].
  - Complication: "Independently of latency", corner geometry (relative distance to the corner) changes who is seen first [P2].
  - Gap: despite prevalence and player awareness (gaming-press citation [1]), "there are few studies measuring its effects" [P3].
  - Why it matters: confirms understanding of "a common tactical operation" and "may yield insights into how experts ... use computer interfaces" [P3].
  - This paper: a custom FPS game that "isolates the roles of a peeker and defender while controlling peeker distance and network latencies" [P4].
  - Key findings (imported from [2]): no-latency baseline slightly favors the defender (-5.4% ± 2.7%); at 60 ms defender latency "the peeker advantage is pronounced, nearly 30%" [P11].
  - Implication: "an appreciation and understanding of latency and FPS gaming, as well as latency and games research" [P12].
- Design decisions with their stated justification (decision | reason given | short quote):
  - Build on open-source FPSci and add networking | none beyond enabling multiplayer | "We extended an open-source FPS game – FirstPersonScience (FPSci)1 [3] – to support multi-player networking"
  - Authoritative server + client self-prediction | mirrors the Figure 1 architecture; cites lab survey [4] (implicit) | "with an authoritative server and self-prediction [4] on the clients, as in Figure 1."
  - Custom two-player map, stationary defender facing the corner | isolate the canonical encounter | "supports two players in a typical peeker-defender interaction"
  - Defender always 25 m from the corner, respawn jittered | unpredictability | "slightly randomized so as to not be predictable each encounter"
  - Defender cannot move but can aim | role isolation (implicit) | "The defender’s positional movement is disabled, but they can look around (aim) freely."
  - Peeker movement bounded | reach a firing spot but no closer | "so as to be able to get into position to see and shoot the defender but not approach closer."
  - Fixed peeker speed, jumping disabled | commercial-game realism | "similar to that of avatars in typical commercial FPS games"
  - Counter-strafing allowed | competitive realism | "a technique competitive players use when peeking to make their avatars harder to hit."
  - One-shot kill, unlimited ammo, 2 shots/s | none given | "one-shot-kill with unlimited ammo and a fire rate of 2 shots per second."
  - 15 s rounds won on hits; match won on rounds | none given | "The player that scores more hits in each 15 second-round wins that round."
  - Latency = fixed delay on outgoing client packets | none given (mechanism only) | "delaying outgoing packets in the game client by a fixed amount before sending."
  - Harness sets every IV per round; demo visitors randomly assigned | control; let visitors try every condition | "repeating to get experiences in both roles and for different latencies."
- User study (only summarized; protocol deferred to [2]):
  - IVs (verbatim): "role (peeker vs. defender), latency for each client-server connection, and peeker distance from the corner" [P10].
  - Levels shown: defender latency 0, 30, 60 ms (Table 1). Peeker distances are drawn as P1/P2/P3 in Figure 3 with no values given. The defender is fixed at "25 meters".
  - DVs: performance only: encounter win-percentage delta (peeker minus defender) with 95% CI. No QoE measure and no questionnaire.
  - Within/between: implied within (each player repeats "in both roles"). Counterbalancing is not stated here (the companion paper shuffles 54 rounds).
  - N: "Twenty-four (24) experienced FPS gamers" [P11]. Recruitment, compensation, session length, hardware, scales, practice rounds and exclusions are not reported.
- Analysis actually performed: descriptives only (mean delta ± 95% CI per defender latency, in one shaded table); no tests, no plots. Order inside [P11]: N -> table + metric definition -> worked example -> meaning of ± -> shading legend -> baseline cell + hedged cause -> trend -> extreme case (60 ms).
- Thinking process for a demo: condense the full paper. [P2], [P3], the Figure 1 sentence, the counter-strafe sentence and the [P11] walkthrough are near-verbatim reuse of the companion text. The Summary adapts the companion's conclusion opener. The 3x3 results table was cut to 1x3, but the wording was not re-edited ("top left corner", "regardless of the peeker’s latency"), and the colour legend got inverted (see Sec. 4).
- Figure plan (what goes where): mechanism diagram in the Intro -> what each player sees (screenshots) -> annotated map layout -> one results table in Example Results. No data charts.
- How claims are scoped, generalized and hedged: the mechanism holds "in part"; the gap is "few studies"; the value "can not only ... but may"; the cause is "likely due to ... may take a bit longer"; magnitudes are rounded ("about 5%", "nearly 30%") and graded ("slight", "pronounced"). The only generalization is in the Summary ("fundamental to most FPS games"). No limitation or validity caveat appears anywhere.

### T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho (tokey_first)
Effects of Adaptive Time Delay on First Person Shooter Games (T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho)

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

### T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag (tokey_first)
Effects of Network Latency on the Peekers Advantage in First-person Shooter Games (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

- Study type: user study. It has two linked studies: a traditional lab study, then a single-elimination tournament with the same users, game and settings. It also has system/implementation support: FP-Sci extended to two-player networking, a custom map, and a test harness. FDG 2024 full paper, ACM two-column format, 8 authors (student first, Claypool last).
- Research questions / goals: no numbered RQs or hypotheses. Stated gap and goal: "confirmation of (the size of) this advantage based on network latency and the distance from the corner has not been studied" [P1]; "Our paper seeks to address this by isolating the roles of a peeker and defender in an FPS game while controlling peeker distance and network latencies in a user study." [P6]; second study "in order to compare how player performance in a traditional study – with little at stake – differs from player performance in a competitive study where players have more to gain by winning" [P27].
  - RQ1 (inferred): Does one-way latency on the peeker vs. the defender (0/30/60 ms) create a peeker's advantage, and how large is it?
  - RQ2 (inferred): How does the peeker's distance from the corner (7/19/27 m) change that advantage?
  - RQ3 (inferred): Do performance and closeness of play differ between a no-stakes user study and a prize tournament?
- Motivation chain:
  - Context: shooter market grows from USD 8.8 billion (2020) to USD 16.8 billion (2027), CAGR 8.8% [P2].
  - Mechanism: the client->server->client relay means the defender sees the peeker late. Figures 1-3 walk through this [P3, C:Fig2+P4, C:Fig3].
  - Second factor: corner geometry (relative distance to the corner) changes who sees whom first (Figure 4) [P5].
  - Gap: "there are few studies measuring its effects" [P6]. Latency work covers whole games or single actions and never tournaments [P14].
  - This paper: isolate the peeker and defender roles in extended FP-Sci with a custom map; control both clients' latency and peeker distance [P6].
  - Second study: the same users compete in a bracket for a prize, to contrast casual and competitive play [P7-P8].
  - Findings: the advantage is confirmed but depends on whose latency it is; it grows with distance and shrinks in the tournament [P9].
  - Implication: FPS user studies with no stakes "should take this into consideration" [P67].
- Design decisions with stated justification (decision | reason | quote):
  - Extend open-source FP-Sci instead of a commercial game | low-latency research platform | "favoring fast frame rates and low latency over graphical quality" [P70]
  - Client self-prediction only, no server time manipulation | match a typical PC setup | "so as to represent a common FPS configuration playing on a PC" [P17]
  - Stationary defender | force fixed roles | "The restriction on movement for the defender was deliberate so as to force players into roles" [P68]
  - Defender always 25 m from the corner, respawn point slightly randomized | avoid predictability | "slightly randomized so as not be predictable each encounter" [P30]
  - Peeker movement bound; CS:GO-like speed; no jumping; counter-strafe allowed | reach a firing position but no closer; realism | "so as to be able to get into position to see and shoot the defender but not approach closer" [P30]
  - One-hit hit-scan weapon, unlimited ammo, 500 ms between shots | stop spam firing; emphasize controlled aim | "These characteristics are chosen to avoid allowing players to blindly “spam” firing without aiming." [P31]
  - Levels 0/30/60 ms one-way and 7/19/27 m | realism plus piloting | "typical in online FPS games and were confirmed through pilot studies" [P38]
  - Latency injected by delaying outgoing client packets | controlled lab latency | "delaying outgoing network packets in the client by a fixed amount before sending" [P36]
  - Full factorial: 27 combinations x 2 roles = 54 shuffled rounds | each setting once per role | "so that both players had a round with each setting and role exactly once" [P39]
  - Local latency measured with a 1000 frame/s camera; reaction-time test | describe the system; correct reaction time | "reduced by the local system latency (26.2 ms)" [P40]
  - Tournament identical except for its environment | isolate the effect of stakes | "is thus the only difference between the two conditions" [P47]
  - Twitch live-stream | recording plus audience pressure | "as well as to add the atmosphere of competing in front of an audience" [P32]
- User study details:
  - IVs: role (peeker, defender); peeker one-way latency (0, 30, 60 ms); defender one-way latency (0, 30, 60 ms); peeker distance from corner (7, 19, 27 m). Across studies: environment (user study vs. tournament).
  - DVs: performance only. Encounter win % delta (peeker - defender), hits, time to damage (ms, from first visibility to a hit), accuracy, encounters per round, round win delta per match (winner - loser). No QoE measures.
  - Design: within-subjects, head-to-head pairs, 54 rounds of 15 s per session (each player 27 as peeker, 27 as defender). Round order randomly shuffled; no other counterbalancing reported.
  - N = 24 experienced competitive PC FPS players (200-8000 h, ages 18-22, mean reaction time 200 ms, gender not collected). Tournament: 15 of them, unseeded bracket.
  - Recruitment: a screener asked for most-played FPS games, hours and skill ranking in each, preferred mouse sensitivity, and tournament interest [P42].
  - Compensation: $10 USD Amazon eGift card. Tournament: no pay; NVIDIA RTX 3090 prize. Session about 30 min. IRB approval noted.
  - Hardware: Windows 10, i7 8700, GTX 1080, 64 GB RAM, 240 Hz Lenovo Legion Y25-25 at 1920x1080, Logitech G502 at 800 DPI with pointer acceleration off, private LAN. Local latency 26.2 ms (20-32 ms, SD 3.2 ms).
  - Questionnaires: none in or after play (screener and reaction-time test only). Practice: 18 rounds, no added latency, 19 m peeker distance, mouse sensitivity adjustable. Exclusions: none reported.
- Analysis actually performed, in order of presentation:
  - (1) Unit of analysis defined as the "encounter" [P49]. (2) Table 2: 3x3 latency matrix of win delta with ±95% CI, descriptive only [C:Tab2].
  - (3) Figure 6: win delta vs. distance; one-way within-subjects ANOVA, F(2,11176) = 40.7 [C:Fig6, P50].
  - (4) Figure 7a: time to damage by role; unpaired t-test, d = 0.04 [P50-P51]. (5) Figure 7b: by role x distance; per-distance t-tests, significant only at 19 m (d = 0.09) [P52-P53].
  - (6) Section 4.3: Figure 8 bracket; Figure 9a encounters per round (d = 0.85), 9b time to damage (d = 0.13, 0.20), 9c accuracy (peeker n.s., defender d = 0.25), 9d round win delta (d = 0.74). All Bonferroni-corrected t-tests.
  - Ordering logic: main IV (latency) -> second IV (distance) -> secondary DV (time to damage) -> environment comparison, moving from encounter rate to match margin.
- How claims are scoped, generalized and hedged:
  - Results are framed as confirming folk knowledge ("confirms the “common knowledge”" [P65]), not as a surprising discovery.
  - Causes are hedged with "likely because", "presumably because", "most likely due to", "may be due to" [P50, P65, P66, P52]. The tipping point is flagged as needing further study.
  - The paper offers its own design (stationary defender) as an alternative explanation [P65]. Limitations name the scenario, weapon, graphics, hitboxes and audio, each "may be different" or "may change" [P68-P70].
  - The only broad generalization is methodological: FPS user studies "should take this into consideration" [P67]. Results are scoped to skilled players, and skill also explains a null result [P52].
  - Large encounter-level df make tiny gaps significant; "very small" Cohen's d labels temper these. The conclusion is modest: "To begin to address this" [P74].

### T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St (tokey_first)
Last Stand - A First Person Shooter Game for User Studies on the Effects of Network Delay on Players (T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St)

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

### T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc (tokey_first)
Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc)

- Study type: user study (three within-subjects lab studies, N = 35, 23, 38) + system/implementation (proposes adaptive time delay and implements it, plus fixed time delay, in three custom FPS games). Extends the authors' preliminary single-game Zombiefield paper [32].
- Research questions / goals: aim, verbatim: "The aim of this research is to evaluate adaptive time delay." RQs, verbatim: "R1 - does adaptive time delay preserve the fairness of time delay, and R2 - how does adaptive time delay affect player experience compared to time delay." [P9]. Per-study goals, verbatim: "The goal of Study 1 is to study potential improvement to QoE for adaptive time delay, along with adaptation strategies." [P35]; Study 2 "also study fairness along with adaptation strategies" [P43]; Study 3 "incorporate an additional game mechanic that encourages gameplay that does not necessarily interact with other players" [P54].
- Motivation chain:
  - Context: gamers grew from about 2 billion (2015) to over 3 billion (2024); online market $56 billion USD (2021) heading to $132 billion USD by 2030 [P2-P3]; FPS games run client-server with an authoritative server [P4].
  - Mechanism: response time and network latency defined through Figure 1; distance and "hops" raise latency and desync client and server state [Fig1-para, P5].
  - Problem: unequal latency gives lower-latency players an unfair advantage, shown with a Client A/Client B shooting scenario in Figure 2 [P6].
  - Existing fix and its cost: time delay [19] equalizes latency (Figure 3) but degrades QoE for the low-latency player [P7].
  - This paper: "We propose adaptive time delay"; delay is added only during player interactions [P8].
  - Open risk behind the RQs: adding and removing latency "may in itself degrade the gaming experience" [P9].
  - Approach: three studies: single-player Zombiefield (QoE), two-player Last Stand and Color Clash (QoE + fairness); interaction detected by line of sight/proximity; delay added abruptly or gradually; fixed time delay for comparison [P10].
  - Findings and implications: adaptive beats fixed on QoE when latency is high, keeps fairness over no delay, gradual adaptation matters [P11]; benefits only above 100 ms, and "care must be taken in the adaptation algorithm" [P84-P85].
- Design decisions with their stated justification:
  - Three separately designed studies with overlapping parameters | cross-study comparison and generalization | "the differences strengthen the potential that the analyzed results will hold beyond just the games and environments each tests individually" [P22]
  - Lab study with controlled latency | follows prior latency studies | "Many of these studies, including our approach in this paper, utilize games with controlled levels of network latency in a laboratory environment." [P14]
  - Custom games that differ on purpose | experience depends on game design | "The player experience in an FPS varies based on the game design." [P24]
  - One single-player and two multiplayer games | separate responsiveness from fairness | "One game was single player to evaluate the responsiveness, and two were multiplayer to evaluate fairness and responsiveness." [P24]
  - Emulated client-server with authoritative server | match how FPS servers resolve actions | "all player actions were transmitted to the server, acted upon and sent back before the player sees the outcome." [P25]
  - Latency added via a timestamped input queue | test with and without compensation | "in order to evaluate the effects of latency on the players with and without different compensation techniques." [P26]
  - "Network" zombies as stand-in opponents | single-player game needs interaction triggers | "interaction-like encounters triggered adaptive time delay were done by a special type of “network” zombie" [P36]
  - Tracers, laser pointer, aim down sight | help players see and aim | "tracers to make it easier for the player to see where the bullets were going." [P38]
  - Painting mechanic in Color Clash | create play time without interaction | "a unique ‘painting’ mechanic to encourage gameplay without interacting with the other player" [P55]
  - Fixed control player vs experimental player | isolate the treated client | "one client PC was always the control player and the other the experimental player." [P60]
  - Round lengths; varied interaction detection | pilot-tested pace; broader evaluation | "The round times were chosen based on pilot studies considering the pace of the game" [Table1-para]
  - Small close-quarters maps | concentrate action; later framed as a worst case | "intentionally encouraged closequarters combat to concentrate action as quickly as possible for the user study." [P90]
- If a user study:
  - IVs and levels. S1 Zombiefield: compensation {none; fixed time delay; adaptive Instant (from 0 ms or from half the target), Smooth (over 2 s), Keep on/off (held 2 s)} x target latency {50, 100, 150 ms}; 1 + 3 + 12 = 16 rounds of 75 s [P40-P41]. S2 Last Stand: no latency; unfair 0 vs 100/200 ms; fixed 100v100, 200v200, 100v200; adaptive Abrupt (3-6 frames) or Smooth ("a few seconds") from 0 to 100/200 ms; 10 rounds, repeated with Player 1/Player 2 swapped = 20 rounds of 80 s [P50-P52]. S3 Color Clash: control player fixed at 50/100/150 ms; experimental player gets no latency, fixed, or adaptive Smooth (1 s); extras: adaptive instant and smooth over 2 s at 150 ms; each configuration twice = 24 rounds of 50 s [P59-P62].
  - DVs: QoE 1-5 slider (S1), "Very Laggy" to "Very Smooth" 1-5 (S2), lag 1-5 inverted to QoE (S3) [P42, P53, P64, P72]; acceptable Yes/No (S1); fair Yes/No (S2) or -5 to 5 slider (S3); score (hit 1, headshot 5, kill 10 in S2; eliminations in S3) as the fairness measure [P74]; telemetry logs [P30].
  - Design: within-subjects [P22]; "randomization of experimental condition order across users" [P29]; Player 1/Player 2 swap (S2); each configuration repeated (S3).
  - N and recruitment: 35 / 23 (14 sessions: 9 pairs, 5 against "the study proctor") / 38 [P66-P68], "nearly 100 users" [P11]; IRB; "university mailing lists" with "class credit, gift card raffle" [P32]; no amounts.
  - Session length not stated (S1 practice round 4 min). Hardware: Intel/NVIDIA gaming PCs, >= 32 GB DDR4, Logitech G502 (1000 Hz), 240-360 Hz monitors at 1080p, local latency 25-31 ms (SD ~3 ms) measured with a 1000 Hz Casio EX-ZR100 or NVIDIA Reflex Latency Analyzer [P31].
  - Procedure: consent, demographics, reaction time test [35], control familiarization, 1 practice round (not analyzed), rounds, two post-round questions [P33, P39]. Exclusions: none reported.
- Analysis actually performed (descriptives, tests, models, plots) and the order in which results are presented: 4.1 demographics (M, SD, range, gender, self-rated skill; Table 2) -> 4.2 responsiveness: QoE vs latency per game (means, 95% CI; Fig 10a-c), relative % differences of means, an anomaly probed with a CDF of delay-on time (Fig 11) -> 4.3 fairness: score vs latency, "unfair" left panel vs "fair" right panel (Figs 12-13) -> 4.4 QoE by adaptation algorithm at highest latency (Fig 14) -> 4.5 pooled difference plots (Figs 15-16). Results reverse the RQ order (R2 experience first, then R1 fairness). Significance is stated in words only; no test is named.
- How claims are scoped, generalized and hedged: always relative to a baseline ("compared to fixed time delay", "compared to no time delay"); conditioned on latency ("when latency is high" [P11], "For 100 ms or higher latency" [P81], "only pronounced at latencies above 100 ms" [P84]); modals "can improve", "may", "seem to", "suggests"; "average" qualifies QoE claims; Zombiefield non-significance admitted [P70] but the pooled summary still claims a benefit from means [P81]; the abstract is unhedged ("shows ... improves"); generality argued from game diversity [P22]; limits on population [P88], player count [P86], constant latency [P87], one weapon [P89]; small maps reframed as a "worst case" [P90].

### T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual (tokey_first)
Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)

- Study type: user study (single-session lab experiment, fully within-subjects) with a small system/instrumentation part (modified open-source game; spike durations and input latency checked with a camera). FDG 2026 full paper, ACM two-column, 7 numbered sections, 8 figures, 6 tables, about 21 numbered references.
- Research questions / goals: no numbered RQs or hypotheses. Verbatim aims: "This work investigates how frametime spikes impact players performing navigation-focused tasks in a platformer game." [P1]; "Our study aims to bridge this gap by examining the effects of frametime spikes on 2D navigation-based tasks." [P5]
  - Inferred: (1) does spike magnitude lower success rate, and does that depend on how precise the task timing must be? (2) does it lower perceived visual smoothness (QoE) regardless of task? (3) what spike size keeps smoothness acceptable?
- Motivation chain:
  - Context: hardware/software advances enable "more visually impressive and immersive experiences [7]" [P2].
  - Problem: better graphics make frame rate less stable; dips "during a critical player's interaction being especially problematic" [P2]; network variation in cloud games causes similar stutter [P3].
  - Gap: frame rate "studied extensively, particularly in first-person shooter (FPS) games" [3, 4, 8, 14, 16], but spikes in navigation tasks "remain underexplored" [P4].
  - Why navigation: 2D platformers are "navigation-centric" ("from point A to point B") and navigation is "fundamental in many game genres" [P4-P5].
  - This paper: modified SuperTux Classic; 8 one-task levels × 4 spike sizes (0, 75, 150, 225 ms), each spike thrown after a random delay [P5-P6].
  - Findings: the effect on performance "depends on the task"; the effect on QoE is "largely independent of task" [P1]; acceptability flips between QoE 2 and 4 [X-F8].
  - Implications: keep spikes "below about 50 ms" [P59]; engines "defer non-critical computations ... away from high-impact actions like jumps" [P64].
- Design decisions (decision | reason given | quote):
  - SuperTux Classic as testbed | open source, used in earlier research | "SuperTux has also been used in other academic studies [1, 2, 6]." [P22]
  - One task per custom level | isolate tasks, control difficulty | "We designed custom levels to isolate specific tasks and control difficulty." [P24]
  - Spike fires a random time after a trigger | harder to predict | "in order to make them less predictable to the users" [P5]
  - Timer pauses when the player stands still and resets on re-entry | stop players avoiding spikes | "to prevent players from potentially “dodging” the effects of frametime spikes" [P28]
  - Longest timer shorter than the fastest completion time | spike must land within the task | "To ensure the spike occurred before the task ended" [P28]
  - Levels 0/75/150/225 ms | pilot tests + spread seen on real systems | "selected based on pilot tests" [P29]; "covers a higher spread of frametime spikes than occurs most often" [P29]
  - Fixed 60 f/s | none given | "The frame rate was set to 60 f/s for all rounds." [P29]
  - Spikes tied to the action | isolate the effect on the action | "this is to let us determine the effects of the spike on the action, compared to non-related spikes" [P60]
  - Practice at both extremes | anchor the scale | "to represent the smoothest condition ... to represent the choppiest condition" [P30]
  - Latin-square round order | balance order | "The order of rounds was balanced among participants using a Latin square." [P30]
  - Failure costs time, not points | none stated (successes counted in fixed time) | "a failed attempt results in a time penalty due to the death animation" [P25]
  - Music off, headphones on | hear interaction sounds | "Headphones were provided to ensure users could hear the interaction sounds" [P26]
  - Success rate = successes / maximum possible | normalize across tasks (inferred) | "if they completed the task without mistakes as fast as possible" [P42]
  - Yes/No acceptability item | tie tolerance to spikes | "whether frametime spikes make the gameplay unacceptable" [P36]
  - Camera check of spike durations | confirm the spikes are as programmed | "All measured values were within one 60 Hz frame (16.7 ms) of the expected lag." [X-T3]
  - Simple platformer as a stand-in | baseline for demanding games | "provides baseline data for computationally-demanding games with similar mechanics" [P60]
- User study:
  - IVs: spike magnitude (0, 75, 150, 225 ms) × task (8 levels of 3 types: interaction ×3, basic jumps ×3, complex jumps ×2); within-subjects, 32 rounds = 8 × 4.
  - DVs: performance = success rate (% of maximum possible successes; score +100 per success); QoE = visual smoothness on a 1-5 slider; acceptability on a Yes/No radio button.
  - Counterbalancing: Latin square on round order; a stored user ID, incremented each session, picks the order [P31].
  - N = 31; recruitment, compensation, ethics approval, age and gender not reported.
  - Session: 2 practice rounds (0 ms, 225 ms) + 32 main rounds; timers 15 s (interaction) and 30 s (jumps); total session length not reported; the intro says "approximately 30 seconds" per round [P6].
  - Hardware: Windows 11, i7 8700, GTX 1080, 64 GB RAM, 240 Hz 1920×1080 Lenovo Legion Y25-25, headphones; input latency 26.2 ms (20-32 ms, SD 3.2) over 10 trials with a 1000 f/s Casio EX-ZR100 [P39-P40].
  - Items asked after each round: "Rate the Visual Smoothness of the Round (Very Choppy) 1 to 5 (Very Smooth) via a slider." [P33]; "Was the Smoothness of the Round Acceptable? Yes / No via a radio button." [P35]
  - Demographics: play days/week, weekly hours, gaming exp. (1-5), 2D platformer exp. (1-5), reaction time (ms). Exclusions: none reported.
- Analysis actually performed (order presented):
  1. Performance: metric definition [P42] → what the figure shows [P43] → overall mean ± 95% CI (Fig 4) → one-way ANOVA F(3, 976) = 6.73 → one panel per task (Fig 5) → per-task linear-regression R² (Table 4), read as nearly 0 / moderate / high.
  2. QoE: definition [P45] → overall (Fig 6) + one-way ANOVA F(3, 1152) = 431.55 → per task (Fig 7) → R² (Table 5).
  3. Acceptability: fraction acceptable per 0.5 QoE bin ± 95% CI (Fig 8; Table 6 with mean, CI, n) → thresholds (QoE > 4 acceptable, < 2 unacceptable) → spike limit read off Fig 6 [P47].
  - Not done: post-hoc pairwise tests, effect sizes, task × spike interaction, repeated-measures or mixed model. The denominator df imply about 980 and 1156 observations, never matched to 31 × 32 = 992 rounds.
- How claims are scoped, generalized and hedged:
  - Softening words: "largely", "somewhat", "about", "comparatively", "potentially"; verbs "suggests", "indicates".
  - The threshold is absolute in Results ("will always be acceptable" [P47]) but softer in Discussion ("below about 50 ms" [P59]); 50 ms was not a tested level.
  - R² seems to be fit to condition means ("strongly explain the mean player performance" [X-T4]) and is read as how strongly spikes explain performance.
  - Generalization: platformer results as "baseline data" for games "like jumping over gaps in Assassin's Creed" [P60]; does not generalize to "fighting games, rhythm games, or ... racing" [P61].
  - Implications are aimed at named groups: developers, players, "game system developers (e.g., cloud gaming platforms)" [P64].

### T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte (tokey_first)
Impact of Graphical Fidelity and Frame-Time Stutter in a First-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

- Study type: user study (fully within-subjects 8 x 3 lab experiment) plus a small measurement component (manipulation check of injected spike durations and of frame rate per graphics setting). Built on the author's own research game Lead Rush [Tokey et al. 2025]. Venue: i3D 2026, ACM PACMCGIT layout, author-year citations, running head "Graphics Quality and Stutter".
- Research questions / goals: no numbered RQs, no hypotheses. The goal statements, verbatim:
  - [P4] "This setup enables analysis to determine if graphics settings make spikes easier to notice, and if either graphics or spikes (or both) affect performance and how players rate smoothness and quality."
  - [P14] "We also investigate whether higher graphics quality makes players more sensitive to frametime spikes, or if the two factors operate independently."
  - (inferred) RQ1: how graphics quality affects performance and QoE; RQ2: how spike magnitude affects them; RQ3: whether the two interact. RQ3 is judged only by looking at the curves and is never tested statistically.
- Motivation chain:
  - Context: rendering advances in "lighting, textures, and visual effects" contribute "heavily to player experience" [P2]. In FPS games, higher frame rates improve aiming [P2].
  - Problem: "a high frame rate by itself is not enough". Spikes "disrupt gameplay", and keeping both the visuals and frame pacing high is "increasingly difficult" [P2].
  - Gap: spikes and graphics "have each been studied independently", and their "combined influence on QoE ... remains less understood" [P3]. Sync technologies "cannot mitigate the effects of large frametime spikes" [P9].
  - Bridge premise: "increasing graphics quality can induce more frequent and larger frametime spikes" [P14].
  - This paper: "evaluating how graphics quality and frametime spikes jointly affect player performance and QoE in a controlled FPS setting" [P4].
  - Approach: Lead Rush with 3 toggle groups (8 settings) x aim-triggered spikes of 0/225/675 ms. 21 participants rate quality and smoothness after every round [P4, P26, P43].
  - Findings: graphics drive perceived visual quality. Spikes drive smoothness, score and, slightly, accuracy. Players slow their mouse movement when spikes occur [P1, P54, P55].
  - Implications: developers should avoid spikes and treat fidelity "as a separate lever" [P59]. Players gain more from reducing frametime deviations than from lowering graphics [P68].
- Design decisions with their stated justification (decision | reason | quote):
  - Reuse own game Lead Rush | built for frame-rate studies | "developed in Unity 2023 as a research tool for user studies on frame rates and frame-time variations" [P16]
  - Upgrade to Unity 6 + HDRP, new props, more VFX | no reason stated (implied: high-fidelity visuals) | "changed the pipeline to Unity’s high-definition render pipeline (HDRP)" [P16]
  - Cap at 120 f/s | no reason stated; verified later | "For this study, we capped the frame rate at 120 f/s." [P16]
  - 3 on/off groups (VFX, Textures, Lighting) giving 8 settings | change visuals without changing gameplay | "while keeping gameplay and game mechanics identical" [P17]
  - Laser, hit markers and UI always on; static smoke under the orb | keep feedback and depth cues constant | "always enabled to preserve clear shooting feedback"; "assisting with height and depth perception" [P25]
  - Spike levels 0/225/675 ms | pilot tests | "675 ms was “just playable” and 225 ms was an in-between “medium” condition" [P26]
  - "On Target" trigger using an oscillating invisible collider | make spike timing random | "introducing randomness to the spike timing" [P23]
  - 0.75 s cooldown between spikes | pilot | "determined through a pilot study" [P23]
  - Busy-loop injection | exact spike duration | "runs a busy loop for the difference between the selected duration and the main loop time" [P22]
  - Single full-auto hit-scan weapon with a laser | aiming aid (the restriction itself is not explained) | "provides a green laser pointer to assist the player with aiming" [P20]
  - Practice rounds All On (no spikes), All On (max spikes), All Off (no spikes) | anchor the rating range | "to give participants a reference for expected conditions during the main rounds" [P39]
  - Latin square indexed by a saved session ID | balance order | "so that graphics settings and spike magnitudes were balanced across participants" [P31]
  - Enemy visibility held constant | pilot | "deliberately kept enemy visibility consistent across all graphics combinations based on pilot studies" [P61]
- User study:
  - IVs: graphics setting with 8 levels (AllOff, Light, VFX, VFX/Light, Tex, Tex/Light, Tex/VFX, Tex/VFX/Light), ordered "from lowest to highest visual fidelity as reported by the players". Spike magnitude with 3 levels (0, 225, 675 ms), thrown "when the player’s reticle gets close to targeting an enemy orb". About 28 spikes per round (M = 27.96).
  - DVs, performance: score (+10 per hit, +100 per kill, -100 per death, -1 per miss) and accuracy ("percentage of fired shots that hit an enemy"). Secondary: mouse movement in degrees/s, and distance travelled (Discussion only, no numbers given).
  - DVs, QoE: two sliders after every round, "(Very Low) 1 to 5 (Very High)" for visual quality and "(Very Choppy) 1 to 5 (Very Smooth)" for smoothness.
  - Design: within-subjects. 24 conditions, each played once, in an order set by a Latin-square row. 3 practice rounds come first, for 27 rounds total. The limitations admit that "full balance was not achieved".
  - Participants: N = 21 students (age M = 20.1, SD = 1.6), recruited via mailing lists and a Discord play-testing channel and booked through Slottr. IRB approved. Consent, optional demographics, and a Human-Benchmark-style reaction-time test [Xu and Claypool 2025].
  - Session: "about 30 minutes", paid with "$10 Amazon e-gift card and play testing credit". Round length is never stated ("short rounds").
  - Hardware (Table 2, partly extracted): NVIDIA RTX 4070 Super FE, Samsung 970 EVO SSD. Data collected with NVIDIA GeForce Experience.
  - Exclusions: no participants excluded. Only reaction-time samples with |z| > 3 were removed.
- Analysis actually performed, in presentation order:
  1. Manipulation check: achieved spike durations and per-setting frame rates (Table 3).
  2. Demographics (Table 4, M/SD).
  3. Player experience, described only: quality (Figs 3-4), then smoothness (Figs 5-6), judged by overlap of the 95% CIs.
  4. Player performance: score (Figs 7-8), then accuracy (Figs 9-10) with one paired t-test (0 vs 675 ms, dz) and a post hoc mouse-movement t-test with Bonferroni correction.
  5. Summary paragraph plus Table 5 (paired t-tests: Spike vs. No Spike and AllOff vs. AllOn, for quality, smoothness and score).
  - There is no ANOVA and no interaction test.
- Scoping and hedging: hedges with "suggests", "may", "slightly", "largely", "mostly", "roughly the same", "One possible explanation". Yet some claims are categorical, e.g. "graphics will not change gameplay performance" [P59] and "graphics settings had no effect on perceived smoothness" [P55], resting on one non-significant AllOff vs. AllOn test. Internal tension: Table 5 shows Quality Spike vs. No Spike as significant (t = 5.2, dz = 1.4), while [P58] says spikes "did not degrade visual quality significantly". Section 6 limits generality to the FPS aiming task, the chosen settings, short rounds and two QoE items, and notes that the spikes may not match ones seen "in the wild". Implications are addressed to "game developers and competitive players".

### T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada (tokey_first)
Improving Player Experience and Fairness Using adaptive Time-Delay on First-Person Shooters (T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada)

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

### T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players- (tokey_first)
Pushing the Limits - Frame Rate Benefits to Players for up to 500 Hz in First Person Shooter Games (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)

- Study type: user study (primary; within-subjects, N = 44) + system/implementation (bespoke Unity FPS game "Lead Rush" with an experimental harness) + small measurement study (system latency and frame-rate stability checked with NVIDIA Reflex Analyzer). NOSSDAV 2025 short paper: 7 numbered sections, 16 numeric references, 7 figures, 1 table.
- Research questions / goals: no numbered RQs or hypotheses anywhere. Gap (verbatim, [P1]): "What is not well-known is to what extent gamers benefit from ultra-high frame rates in terms of player performance and quality of experience." Aim (verbatim, [P1]): "This paper studies the effects of frame rates – especially high frame rates – on FPS game players."
  - RQ1 (inferred): how does frame rate, 7 to 500 f/s, affect player performance (score, accuracy)?
  - RQ2 (inferred): how does it affect smoothness QoE, and does QoE level off at the same point as performance?
  - RQ3 (inferred): how does it affect player behavior (mouse movement)?
  - RQ4 (inferred; raised only in the Discussion as "We conjecture"): does mouse movement govern how readily players notice the frame rate?
- Motivation chain:
  - Context: games drive hardware; "high frame rate monitors driven by powerful GPUs are sought out by competitive esports players [11]" [P2].
  - Mechanism: higher frame rates give smoother motion and lower latency, e.g., "spotting an opponent emerging from cover earlier" [P3].
  - Gap: the effect on performance and QoE in FPS games "remains under-explored" [P4]; the closest prior work stops at 360 f/s [P16] and varies latency along with frame rate [P17].
  - Stakes: "1) system developers to focus on technologies that matter, and 2) players to decide on system upgrades or settings" [P4].
  - This paper / approach: bespoke FPS game with consistent rates up to 500 f/s; 12 rates x 2 one-minute rounds; logged performance plus one smoothness item per round [P5, P26].
  - Findings: score climbs steeply, then flattens (~60-90 f/s); QoE climbs to ~90 f/s, then keeps rising slightly to 500 f/s; mouse movement tracks score but stays near-linear in frame time [P1, F3-txt, F4-txt, P37].
  - Explanation: moving the mouse exposes the frame rate (negative QoE-mouse slope at 7 f/s, positive at 500 f/s) [P42-P44].
  - Implications: "systems that have both real and perceived benefits" and player "guidance for system purchases and upgrades" [P50].
- Design decisions | reason given | quote:
  - Build a custom game, not a commercial title | control frame rate; keep only core FPS mechanics | "focused on core FPS game elements while controlling frame rates to be consistent up to 500 f/s" [P5]
  - Unity engine with headroom far above the test maximum | ultra-high rates | "developed in Unity 2023 to run at ultra-high frame rates (1500+ Hz)" [P19]
  - Vary frame rate only; do not add latency separately | prior studies tangled the two | "our research isolates frame rate as the primary factor of interest" [P17]
  - Fixed, non-fluctuating frame rates | precision | "in order to assess the effects of frame rate precisely" [P46]
  - One enemy at a time, one fully automatic rifle | gameplay core only | "deliberately focused on only the gameplay core to a FPS game" [P47]
  - 12 levels (7-500 f/s), each played twice | none stated (levels run from choppy to past the 360 f/s ceiling of prior work) | "each played twice for a total of 24 main rounds" [P26]
  - Latin square order; row picked by a session ID saved to a file | balance | "to balance frame rate conditions across sessions" [P26]
  - Practice rounds at 500 f/s, then 7 f/s | anchor both ends of the scale | "to familiarize participants with the smoothest and choppiest frame rates" [P30]
  - 1-minute rounds | pilot-tested | "That was deemed long enough in our pilot tests" [P48]
  - Monitor overclocked to 500 Hz on a high-end PC | deliver the target rates | "This allowed Lead Rush to run consistently at extremely high frame rates." [P31]
  - Check latency and frame-rate SD before any user data | show the rates are controlled | "This shows the hardware maintained the intended frame rates." [P33]
  - Plot every DV against frame rate AND frame time | not stated; the frame-time panel shows near-linear trends and the high-rate tail | "the same QoE data, but plotted versus frame time on the x-axis" [F3-txt]
  - Still-mouse check at 500 f/s | rule out sensor noise | "repeated readings of a still mouse at 500 f/s found all readings to be zero" [P37]
  - Leave out the accuracy plot | page limit | "not shown here due to space constraints" [P36]
- User study details:
  - IV: frame rate, 12 levels: 7, 15, 30, 45, 60, 75, 90, 120, 165, 240, 360, 500 f/s; within-subjects; each level twice = 24 main 1-minute rounds; Latin square ordering.
  - DVs, performance: score (+10 per hit, +100 per kill, -100 per death; can go negative); accuracy (analyzed, not plotted); shots fired/hit logged. DV, QoE: one item after every round, 1 (Very Choppy) to 5 (Very Smooth) on a slider. DV, behavior: total mouse movement per round (degrees).
  - N = 44; age M = 21.6, SD = 5.5, range 18-38; Table 1 gender "♂30 ♀12 ⚥2" (68% male). Recruited by departmental emails and an official Discord playtesting channel; scheduled with Slottr; IRB-approved; consent form; optional demographic survey (gaming skill, FPS skill "with a mouse and keyboard", likes games; all 1-5); reaction time test (M = 196.5 ms).
  - Practice: 2 one-minute rounds (500 f/s, then 7 f/s). Session approximately 30 minutes. Compensation: raffle for a $25 Amazon eGift card, plus a $10 eGift card for the highest scorer.
  - Hardware: Alienware AW2524H overclocked to 500 Hz, 1920 x 1080; Intel Core i9-11900K; 32 GB DDR4; NVIDIA 4070 Super FE; Samsung 970 Evo SSD; Logitech G502. Latency: NVIDIA Reflex Analyzer, mouse plugged into the monitor, a box that changes color on click, 12 rounds.
  - Exclusions: none reported. Pilot tests: mentioned once (round length only).
- Analysis actually performed, in presentation order:
  - (1) In Methodology/Hardware: system and PC+display latency, means with 95% CI vs frame rate, against an FT/2 reference curve (Fig 2); frame-rate SDs 0.00-0.15.
  - (2) Demographics: Table 1 mean (SD), plus inline (M, SD) prose.
  - (3) QoE: mean with 95% CI vs frame rate (left) and frame time (right) (Fig 3). (4) Score: same layout (Fig 4); accuracy covered in one sentence. (5) Mouse movement: same layout (Fig 5), plus the noise check.
  - (6) In Discussion: QoE vs mouse movement over 10 equal clusters, linear fit with R², 7 and 500 f/s only (Fig 6). (7) Slope of that fit for all 12 levels (Fig 7). (8) Skill observation, text only.
  - No inferential tests at all (no ANOVA, t-test, p-value or effect size); every result is a description of a visual trend.
- How claims are scoped, generalized and hedged:
  - Scoped to "a FPS game played over a wide range of frame rates (7 f/s to 500 f/s)" [P39] and "the full range of frame rates tested (i.e., up to 500 f/s)" [P50].
  - Interpretations softened with "suggests", "likely", "do seem to", "may", "possibly"; the mechanism is framed as a conjecture, then a check ("To test this,") [P40-P42].
  - Generalized only in the last paragraph, to stakeholders (esports researchers, players); Limitations concede fixed rates, a simple game, one weapon and 1-minute exposure.
  - The level-off threshold shifts between sections: "levels out after about 90 f/s" [P1]; "rises sharply from 7 f/s to 60 f/s and then flattens" [F4-txt]; "little benefit for frame rates higher than 120 f/s" [P50]. The noisy slopes in Fig 7 are still called "the expected relationship" [P44].

### T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies- (tokey_first)
Lead Rush - A First-Person Shooter for User Studies and Understanding Effects of Frame Time Spikes (T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies-)

- Study type: tool/demo + system/implementation (a game plus a public dataset), with a short illustrative re-analysis of an earlier user study [11]. Short IEEE two-column QoMEX 2025 paper: 4 sections with Roman numerals, 3 figures, 1 table, 13 refs, about 3 pages of body. It accompanies the same authors' full papers [10] (NOSSDAV '25) and [11] (QoMEX '25). Its title reuses the frame of their FDG '24 demo "Last Stand - A First Person Shooter Game for User Studies on the Effects of Network Delay on Players" [9].
- Research questions / goals (the paper states no RQs or hypotheses; goals quoted verbatim):
  - "This paper introduces Lead Rush, a first-person shooter game designed for conducting user studies on the effects of frame timing and frame rate." [P1]
  - "This paper also introduces a dataset from a user study on the effects of frame time spikes on player performance gathered from Lead Rush" [P1]
  - "Some analysis of the dataset is presented to illustrate its use." [P1]
  - Section III aim: "both for illustrative purposes and to make this data available for analysis by other researchers" [P25]
- Motivation chain:
  - Context: FPS games attract "large online player bases [1, 4, 6, 8]" and are used to study "network latency and frame timing [3, 7, 13]" [P2].
  - Method: such research "is often conducted via user study" with controlled parameters and system logging [P3].
  - Problem: commercial titles are "too large and unwieldy for general use" and do not gather data "at sufficient granularity" [P3].
  - Gap: moddable games (Counter-strike [12]) and open-source games (Red Eclipse [5]) still lack configuration options and expose little internal data. Bespoke games mean one game "for each area of specific research interest" [P3].
  - This paper: Lead Rush, "specifically designed to operate at very high frame rates (e.g., 500 Hz)", with spike hooks on reload, mouse movement and targeting, plus configuration and logging. It also releases the dataset from the 38-participant spike study [11] [P4-P5].
  - Findings (illustrative): only targeting spikes reduce eliminations, but QoE drops for every trigger as spikes grow. "when a spike occurs matters as much as or more than spike duration for performance" [P30].
  - Implications: the game can be reused for "frame rate, frame time spike or even general user studies", and the dataset "for additional insights or comparative purposes" [P33].
- Design decisions with their stated justification (decision | reason given | quote):
  - Unity 2023, frame rates far above typical study needs | supports frame rate and frame timing studies (the paper's aim) | "designed and implemented to run at consistent, ultra-high frame rates (1500+ Hz)" [P8]
  - Animations tied to frame rate | none given | "fluid procedural animations that scale with frame rate" [P8]
  - One computer-controlled enemy at a time, destroyed by 5 hits | none given | "Enemies are computer-controlled and encountered one at a time." [P9]
  - Enemy slightly faster than the player (3.1 vs 3 m/s) | the player cannot escape the fight | "so that the player avatar cannot outrun the enemy over time" [P12]
  - Respawn inside a 4-6 m torus, moved if blocked | none beyond the spec | "with a minimum radius of 4 meters and a maximum radius of 6 meters" [P11]
  - HUD lights at the screen edge plus positional audio | show where an off-screen enemy is | "provides a visual indication of direction and proximity of the enemy" [P13]
  - Hit-scan weapons with a laser pointer | typical of commercial FPS games; helps aiming | "The gun has a green laser pointer to assist the player with aiming." [P14]
  - 31-shot magazine, automatic + manual reload, ~2 s reload that blocks shooting | none given (inferred: makes reload a frequent, discrete spike trigger) | "blocks shooting, regardless of its source" [P14]
  - Scoring +10 hit / +100 kill / -100 death / -1 miss | none given; configurable | "Each missed shot deducts 1 point and scores can drop below zero." [P15]
  - Spike = the main loop padded with a busy wait | precise control of frame time | "the game runs a busy loop for the remaining duration" [P16]
  - Mouse-speed threshold with a cool down | avoid triggering too often | "To avoid excessive triggering, a configurable cool down period is enforced between spikes." [P19]
  - On-target collider whose width oscillates | unpredictability; a cool down limits frequency | "with the collider’s x-scale oscillating over time to introduce unpredictability" [P20]
  - Four CSV configuration files, including LatinMap.csv | randomize and balance conditions | "work together to randomize and balance experimental conditions for each session" [P21]
  - Logs held in memory and written after the QoE rating | none given (inferred: avoids disk I/O during play) | "buffered in memory and saved to disk at the end of each round after the player provides QoE input" [P23]
  - Public dataset release | lets other researchers reuse the data | "to make this data available for analysis by other researchers" [P25]
- User study (data from [11], summarized here rather than re-run):
  - IVs: spike trigger event (Reload, Mouse speed, On Target) x spike magnitude. The text gives "(0–675 ms)". Fig. 2 shows No Spike (0), 75, 225 and 675 ms (each step x3), with one shared 0 ms baseline.
  - DVs: performance = "the number of enemies a player destroyed per round" (axis label "Kills/Round") [P29]. QoE = a per-round rating "based on a 5-point scale (1-low to 5-high)", described as "visual smoothness" [P31].
  - Design: within-subjects (inferred: every participant plays all conditions). Balancing is mentioned only through "LatinMap.csv" and "randomize and balance" [P21]. The words within-subjects and counterbalancing never appear.
  - N: "Thirty-eight (38) participants" [P25]. Recruitment, compensation, demographics and exclusions are not reported.
  - Session: "approximately 30 minutes"; "demographic and reaction time tests, two practice rounds, and 18 main experiment rounds", so 20 rounds in all [P25]. Round length and the mapping of conditions to rounds are not given.
  - Hardware and setting: "a high-end gaming PC (specs reported in Table I)" in "a controlled lab user study [11]" [P25].
  - Dataset: one folder per participant holding "three gameplay log files (player, round, and enemy data in CSV formats), and a text file recording reaction time test results" [P26]; https://tinyurl.com/FTLeadRush.
  - What was built: a Unity 2023 FPS with spike hooks, configuration CSVs in "Data/Configs/", round-level and "tick-level" logs, a repo at https://github.com/Tokey/Lead-Rush and a video at https://youtu.be/YOxMcQbLEcI. The system itself is never measured (achieved frame rate, spike accuracy, overhead).
- Analysis actually performed: descriptive statistics only. Each condition's mean over users, with a 95% CI, is drawn as a line chart (Fig. 2 performance, Fig. 3 QoE). There are no tests, models or effect sizes; those are in [11]. Order: study recap and hardware -> dataset layout and URL -> one-sentence preview of the analysis -> performance (Fig. 2) -> one-line takeaway -> QoE (Fig. 3) -> takeaway. The frame-rate results of [10] appear only in prose, in II-E [P24].
- How claims are scoped, generalized and hedged: the analysis is framed as an illustration ("To illustrate possible uses of the dataset" [P28]). The value of the data is hedged ("could yield additional insights" [P5]). Trends are softened with "much", "relatively", "visible", "albeit more gradually" and "minimally". Criticism of other games is softened too ("largely unsuitable", "With some effort", "for some studies"). The conclusion states findings without hedges but credits them to the cited studies ("Studies using Lead Rush show: 1) ... [10]; and 2) ... [11]" [P32]). The paper states no limitations or validity threats.

### T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet (tokey_first)
Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet)

- Study type: user study (within-subjects, custom-game testbed with injected frametime spikes) + model (sigmoid acceptability curve; per-condition exponential QoE models compared against a prior published model). Short IEEE-format QoMEX 2025 paper: 7 sections, 6 figures, 5 tables, 2 display equations.
- Research questions / goals: no numbered RQs or hypotheses. Goal (verbatim): "This paper examines how spikes during specific game events impact players." [P1]. Gap (verbatim): "the effects of frametime spikes that occur as a player tries to complete a task remain unexplored" [P3]. Secondary goal (verbatim): "We also used the data to model player QoE, including comparison to previously derived models [8]." [P4]. Inferred RQ1: does the effect of a spike on score/accuracy depend on the action it coincides with? Inferred RQ2: the same for visual-smoothness QoE and acceptability? Inferred RQ3: do per-action models predict QoE better than action-independent models? Expectations appear only as condition labels "(expected low impact)" / "(expected medium impact)" / "(expected high impact)" [P19].
- Motivation chain:
  - Context: games drive hardware/software advances; in FPS games "precision and responsiveness are essential" and high frame rates matter for esports [P2].
  - Problem: "a high average frame rate alone is insufficient"; fluctuations disrupt play, and steady frametimes get harder as high-framerate demand grows [P2].
  - Prior work: frametime variation and spikes degrade QoE and performance [4]–[7]; Xu et al. [8] modeled QoE from frametime variation over 11 games [P3, P10].
  - Gap: earlier work "used random or periodic stutters that were independent of game events" [P4]; task-coincident spikes "remain unexplored" [P3].
  - This paper: custom FPS Lead Rush at a fixed 500 frame/s; 75/225/675 ms spikes triggered by reload, fast mouse movement, or on-target aiming; 38 participants [P1, P4].
  - Approach: about 20 rounds each; logged score and accuracy; 1-5 smoothness + yes/no acceptability per round; sigmoid and per-action exponential models; comparison with the prior linear model [P4, P34].
  - Findings: targeting spikes lower accuracy and score; reload/mouse spikes leave performance intact but still lower QoE; per-action R2 0.91-0.99 vs pooled 0.51 vs prior model −0.01 [P1, P42].
  - Implication: "when a frametime spike happens during a game matters, not just how severe it is" [P51]; systems could act on "the expected player intent" [P44].
- Design decisions (decision | reason given | quote):
  - Spikes tied to game events | prior work used event-independent stutters | "in contrast to earlier work that used random or periodic stutters that were independent of game events" [P4]
  - Custom Unity game | control + instrumentation at very high frame rates | "developed in Unity 2023 to run at ultra-high frame rates (1500 frame/s)" [P13]
  - Three events with graded expected impact | span low/medium/high | "each with a different expected level of impact on player performance and quality of experience" [P4]
  - Magnitudes 0/75/225/675 ms (x3 steps) | pilot anchors | "selected based on pilot tests (75 ms was “just noticeable”, 675 ms was “just playable”" [P19]
  - Mouse threshold 1.3 degrees per frame; 0.75 s cooldown | pilot study | "determined through a pilot study" [P19]
  - Invisible collider oscillating 2.5-3.5 Unity units every 2 s | jitter on-target spike timing | "introducing randomness to the spike timing" [P19]
  - Busy-loop spike injection timed in ns | exact fixed-size spikes | "runs a busy loop for the difference between the set magnitude and the main loop time" [P18]
  - Fixed 500 frame/s base (2 ms frametime) | current PCs, future-proof | "it reflects current state-of-the-art PC performance, which makes the study more futureproof" [P48]
  - One fully automatic hitscan weapon + laser pointer | stated as restriction, no reason | "our user study restricted players to only have a fully automatic (hold click to fire) weapon" [P16]
  - Practice = no spike, then 675 ms on-target | anchor both ends of the scale | "These were shown as the best and worst cases to give participants clear reference points." [P27]
  - Latin-square order via saved session ID | counterbalancing (reason implicit) | "A session ID was used to track each row of the Latin square." [P20]
  - Separate exponential model per action | QoE non-linear and action-dependent | "QoE trends in our study are non-linear and strongly depend on the specific action" [P40]
  - Sigmoid for acceptability vs QoE | shape of the data | "The acceptability versus QoE relationship appears sigmoidal" [P37]
- User study details:
  - IVs/levels: spike event {Reload, Mouse Speed, On Target} x spike magnitude {75, 225, 675 ms}, plus a 0 ms control; frame rate fixed at 500 frame/s (base inter-frame time about 2 ms).
  - DVs: performance = score (+10 hit, +100 kill, −100 death, −1 miss) and accuracy (shots hit / shots fired, %); QoE = smoothness slider 1-5 + acceptable Yes/No after every round; spike count per round (Table IV).
  - Design: within-subjects; 2 practice + 15 main + 3 control = 20 one-minute rounds (Table I, not extracted); main + control "shuffled via a latin square", row chosen by a session ID saved to file.
  - Sample: N = 38 (♂30 ♀5 ☿3; age 18-24, µ = 20.4); students via mailing lists + an official Discord play-testing channel; Slottr booking; IRB approved; no exclusions reported.
  - Pre-measures: optional demographics; 1-5 general-game and FPS (mouse/keyboard) experience; Human Benchmark-style reaction time (µ = 194.5 ms).
  - Session/compensation: about 30 minutes; raffle for a $15 USD Amazon eGift card, same card for the top scorer.
  - Hardware: Table II (contents not extracted; caption names NVIDIA GeForce Experience); spike accuracy verified from game logs [P28].
- Analysis, in presentation order: (1) manipulation check: logged spike means/SD/min-max [P28]; (2) demographics table + µ/σ text [P30]; (3) score vs magnitude by action, means with 95% CI (Fig. 2); (4) accuracy, same format (Fig. 3); (5) QoE, same format (Fig. 4); (6) fraction acceptable vs QoE in 0.5 bins (Fig. 5) + sigmoid fit (k, R2); (7) QoE mapped to acceptability (Fig. 6); (8) per-action vs pooled exponential models vs Xu and Claypool linear model (Table V). No inferential tests; differences are read off graphs and CIs.
- Claim scoping: graph readings use soft verbs ("appears unaffected", "show little impact"); interpretations start "This suggests that" [P35, P43, P44]; one strong summary verb ("Together, these results confirm" [P43]); transfer limited to "games with actions with similar precision and deadline to those in our game" [P47]; frame-rate caveat "It is possible that ... may differ for lower frame rates" [P48]; design advice phrased with "could".
