# Anatomy: Impact of Graphical Fidelity and Frame-Time Stutter in a First-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

## 1. Study type and thinking process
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

## 2. Section-by-section move map
### Abstract - one paragraph: frame, gap, aim, method, sample, two results, implication (7 sentences, no citations or statistics)
[P1] Abstract chain: frame + gap, aim, build, sample, results, performance, implication | template: "{A} and {B} both matter for the feel of {genre} games, yet their combined effects are not well understood. This paper examines how {A} and {B} during {task} interact with player performance and experience. We developed a custom {genre} game with configurable {a, b, and c}, and induced {B} of {l1}, {l2}, or {l3} during play. {Number in words} participants completed all combinations of {A} and {B} while providing performance data and subjective ratings for {q1} and {q2}. Results show that {A} primarily affects {DV1}, while {B} primarily reduce {DV2}. Performance (i.e., {m1} and {m2}) declines with larger {B} but remains largely unchanged across {A}. These findings suggest that {B}, rather than {A}, is the dominant factor shaping {DV2} and performance, while players still notice {A}."
### 1 Introduction - motivate the joint question, state the gap, preview the study, give a roadmap
[P2] Context-to-problem funnel: rendering matters, frame rate helps aiming, "However" pivot to spikes | template: "Advances in {tech} continue to push {X}, with improvements in {a, b, and c} contributing heavily to player experience [cite]. In {genre} games, {property} {is} especially important, as {mechanism} [cite]. However, {X} by itself is not enough – {Y}, particularly {Z} (or {synonym}), can {harm} [cite]. Maintaining both {A} and {B} is increasingly difficult as {trend}."
[P3] Gap: two research lines, each studied alone | template: "Prior work has examined {A} and its impact on players [cites], showing that {finding}. Research has also explored how {B} affect {outcomes} [cites], but typically without jointly examining the interplay between {A} and {B} on player Quality of Experience (QoE). While the effects of {A} and {B} have each been studied independently, their combined influence on QoE — especially during {context} – remains less understood."
[P4] "This paper": approach, levels, measures, what the setup enables | template: "Our study addresses this research knowledge gap by evaluating how {A} and {B} jointly affect player performance and QoE in a controlled {genre} setting. Using {Game}, a custom-built {genre} with {capabilities}, we varied {A} through {levels} and induced {B} of {l1}, {l2}, or {l3}. Participants played short rounds spanning all combinations ..., while {Game} recorded gameplay metrics (e.g., {m1}, {m2}) and player-reported ratings of {q1} and {q2}. This setup enables analysis to determine if {Q1}, and if {Q2}."
[P5] Roadmap | template: "The remainder of this paper is organized as follows: Section 2 reviews related work; Section 3 describes our {setup}; Section 4 presents and analyzes the experiment results; Section 5 discusses the findings and their implications; Section 6 outlines limitations; and Section 7 concludes the paper and identifies directions for future research."
### 2 Related Work - survey three areas, then position the study
[P6] Overview sentence | template: "This section describes related work in three main areas: {area1}, {area2}, and {area3}."
### 2.1 Frametime Variation and Adaptive Displays - effects of frametime variation; sync technology falls short
[P7] Premise + one study | template: "Since {premise}, especially in {genre}, {factor} significantly impact player experience and performance. {Name} et al. [{Name} et al. {Year}] studied {topic}, where {gloss}. They found that {finding} but had minimal impact beyond {scope}."
[P8] One study, method then finding | template: "{Name} et al. [{cite}] examined {outcome} when {condition} by {method} in the {genre} game {Title}. They observed that {finding}."
[P9] Technology + 3 studies + "cannot" pivot to the paper's focus | template: "Technologies like {T1} and {T2} are designed to help mitigate {problem} by {mechanism}. {Name} et al. [{cite}] found that {finding}. ... Although these techniques help ameliorate {problem}, they cannot mitigate the effects of {our factor}."
### 2.2 Frametime Variation and Cloud Games - jitter-induced variation and the lab's QoE model
[P10] Topic + two studies (findings in participle clauses) | template: "Some studies have examined how {X} – affecting {Y} – impacts QoE. {Name} et al. [{cite}] studied {context}, finding that {finding}. {Name} et al. [{cite}] evaluated {system}, showing that {finding}."
[P11] Lab's own model work in detail + one-line support | template: "{Name} et al. [{cite}] built a QoE model from {N} user studies across {N} games, considering {factors}. They confirmed that while {X} generally correlated with QoE, it did not always {Y}. They found that {P1} and {P2} were strong predictors ..., explaining about {N}% of {Z}. Additionally, {secondary}. Similar findings were reported for {context}, where {finding} [cite]."
### 2.3 Graphics Quality - graphics effects on performance, then on UX, then positioning
[P12] Topic + four one-sentence studies | template: "Prior work has looked at how {factor} affect performance and experience. {A} and {B} [{cite}] found that {finding}. {A} and {B} [{cite}] showed that {finding}. {Name} et al. [{cite}] found that {finding}. {Name} et. al [{cite}] discussed {topic}, and claimed {claim}."
[P13] UX studies | template: "Other studies focused on user experience. {Name} et al. [{cite}] and {Name} et al. [{cite}] found that {finding}. {Name} et al. [{cite}] showed that {finding}, which {side effect}."
[P14] Positioning; closes Related Work | template: "Given that {link}, our study evaluates how {A} and {B} interact during {genre} gameplay. Unlike prior work, which has studied {A} or {B} separately, we evaluate how {A} and {B} together impact both {performance} as well as {experience}. We also investigate whether {A} makes players more sensitive to {B}, or if the two factors operate independently."
### 3 Methodology - one-sentence overview
[P15] Method umbrella | template: "To investigate the effects of {A} and {B} in a {genre} game, we designed and executed a user study constructed [a]round a configurable {genre} game."
### 3.1 Game Description - the testbed in concrete numbers
[P16] Provenance, upgrades, frame cap | template: "{Game} is a {genre} game developed in {engine} as a research tool for user studies on {topic} [self-cite]. {Game} features {features} .... We upgraded {Game} to {version}, changed {pipeline}, replaced {assets}, and added {effects}. For this study, we capped the frame rate at {N} f/s."
[P17] Settings, Figure 2, gameplay unchanged | template: "We exposed {N} different on/off settings: {S1}, {S2}, and {S3}. These combine for a total of {N} combinations, as shown in Figure {N} ordered from lowest to highest {quality} .... Each setting changes {X} while keeping gameplay and game mechanics identical."
[P18] Core loop and enemy numbers | template: "The game involves controlling a first-person camera view to {goal} while {constraint}. Enemies are {look} that require {N} hits to destroy. ... a new one respawns in {N} milliseconds. ... moves at {N} meters per second, slightly faster than the player avatar’s {N} meters per second."
[P19] Cues | template: "The game provides visual and audio cues for {X}. {Visual cue}. {Audio cue}."
[P20] Weapon restriction + specs | template: "Although {Game} has various types of weapons typically found in commercial FPS games, our user study restricted players to only have a {weapon} ({gloss}) with a {N} rounds/minute fire rate. ... The reload animation takes about {N} seconds to complete."
[P21] Scoring + HUD | template: "Players earn {N} points per hit and {N} points per kill but lose {N} points per avatar death. Each missed shot deducts {N} point. Scores can drop below zero. {HUD location}."
### 3.2 Modifications for Experiments - manipulations, conditions, rounds, ordering, questionnaire (Table 2 floats in here)
[P22] Instrumentation + spike mechanism | template: "For our study, {Game} was instrumented to {manip1} and to {manip2} on a per-round basis. To throw a {spike} of a fixed duration, the game {mechanism}. The timing is measured with {precision}. A test harness records {X} and also records objective player performance and subjective QoE."
[P23] Named trigger as a run-in heading + pilot-set cooldown | template: "{Trigger} ({gloss}). When enabled, a {spike} is triggered when {condition}. {Randomizer}, introducing randomness to the spike timing. ... The cool down between spikes is {N} seconds, determined through a pilot study."
[P24] Toggle lead-in ending in a colon | template: "In addition to the spike event, the game exposes a set of {toggles} that can be controlled from a configuration file. These toggles are applied in groups so that ... in three groups (see Figure {N}):"
[P25] One bullet per group with subfigure refs + always-on elements | template: "• {Group}: toggles {list}. The visual impact of this group is shown in Figures {Nx}, {Ny} and {Nz}. ... Some {elements} were always enabled to preserve {purpose}."
[P26] Levels + pilot rationale + condition count | template: "The {IV} magnitudes were {l1}, {l2}, and {l3}, selected based on pilot tests ({l3} was “just playable” and {l2} was an in-between “medium” condition). ... combined each of the {N} {A} with the {N} {B}, yielding {N} total experimental conditions."
[P27] Practice + main rounds, pointing to Table 1 | template: "Each participant completed {N} practice rounds followed by the main experiment rounds, as summarized in Table {N}. The practice rounds familiarized participants with {range}. The main study consisted of all {N} combinations of {A} and {B}, with each combination presented once."
[P28-P30] Table 1 body | template: "Practice Rounds | {N} rounds: – {cond} – {cond} – {cond} / Primary Rounds | {N} rounds: {N} {A} × {N} {B} / Total Rounds | {N} ({N} practice + {N} primary)"
[P31] Latin-square mechanics | template: "A session ID was used to track each row of a Latin square so that {A} and {B} were balanced across participants. After a user completed a session, the session ID was incremented and saved to a file. ..."
[P32] Questionnaire lead-in ending in a colon | template: "After each round ended, players were asked questions regarding their experience for that round:"
[P33-P34] Table 2 rows (they float before Table 2's first reference in 3.4) | template: "{component}: {vendor model}"
[P35] Rating items as bullets + logging sentence | template: "• Rate the {aspect} of the round ({low anchor}) 1 to 5 ({high anchor}), via a slider. ... The game generated logs to track {X}, which were used in our analysis."
[P36] Session length + payment | template: "Each session lasted about {N} minutes. Every participant was given a ${N} Amazon e-gift card and play testing credit."
### 3.3 User Study Procedure - IRB statement, then inline numbered steps
[P37] IRB lead-in | template: "The user study procedure was approved by our institutional review board (IRB) and was as follows:"
[P38] Steps (1)-(3) | template: "(1) Recruiting: {who} were recruited via {channels}, with interested participants selecting their preferred time slots using {tool}. (2) Informed consent and demographics: ... (3) Reaction time test: ... similar to {benchmark} [cite]."
[P39] Steps (4)-(6), with the reason for the practice choice | template: "(4) Practice rounds: ... These settings were chosen to give participants a reference for expected conditions during the main rounds. (5) Main rounds: ... shuffled via a Latin square so that .... (6) Collection: Log files from each session were collected and backed up by the study proctor."
### 3.4 Hardware and System Performance - spec pointer + manipulation check
[P40] One-sentence table pointer | template: "System specifications are provided in Table {N}."
[P41] Achieved spike durations + verdict | template: "The duration of the {spikes} thrown was recorded by the game’s log system. For the {l2} and {l3} spikes, both conditions show means of {x} and {y}, respectively and standard deviations from {a}–{b} ns. Minimum and maximum values are close to the target values – differences are well below {N}%. This indicates extremely good control over {conditions} created by the game."
[P42] Frame rate per setting + confound ruled out | template: "The game behaved as expected when {baseline}, holding a steady {N} f/s across all {settings}. Mean frame rates stayed between {a}–{b} f/s with almost no variance, confirming that only {manipulation} affected {DV}, not {confound} (Table {N})."
### 3.5 Demographics - sample description + exclusion rule
[P43] N, table, M/SD, skills, RT outliers | template: "A total of {N} participants took part in the study. Table {N} summarizes their demographics. Numeric values are reported as means with standard deviations in parentheses. Participants were {group} (M = {x}, SD = {y}) with {mix}. ... Outliers were removed by excluding {samples} with an absolute z-score greater than 3."
### 4 Analysis - preview the order
[P44] Order preview | template: "This section analyzes {A} and then {B}."
### 4.1 Player Experience - QoE results, described only (run-in sub-subheadings)
[P45] Measures, figure range, CI convention | template: "After each round, participants provided {N} QoE ratings on a 1–5 scale: one for {q1} and one for {q2}. Figures {a}–{b} show these results. Graphs show means with 95% confidence intervals."
[P46] 4.1.1 run-in + axis guide for the figure pair + spike count | template: "4.1.1 {DV}. Figures {N} and {N+1} present the {DV} ratings. In Figure {N}, the x-axes are the {IV1} ({levels}) and each subplot corresponds to one {IV2}. ... In Figure {N+1}, the x-axes are the {IV2} (from {first} to {last}) and each subplot corresponds to one {IV1}."
[P47] Trend read from the first figure | template: "From Figure {N}, {DV} is lowest when {cond} and increases as {cond}. For a fixed {IV2}, increasing the {IV1} from {a} to {b} lowers the mean {DV} slightly, ..."
[cap-area, Fig. 4 page] Second-figure reading | template: "Figure {N+1} shows that for every {IV1}, {DV} increases steadily from the {lowest} condition to the full {highest} setting. The ordering of settings holds across all {IV1} levels: ..."
[P48] 4.1.2 run-in + short figure-pair guide | template: "4.1.2 {DV}. Figures {N} and {N+1} show the {DV} ratings. Figure {N} plots {DV} versus {IV1} for each {IV2}, while Figure {N+1} plots {DV} versus {IV2} for each {IV1}."
[P49] Contrast with the previous DV | template: "In contrast to {DV1}, Figure {N} shows that {DV2} is dominated by {IV1}. For all {IV2}, {DV2} ratings are high when ..., drop noticeably at {l2}, and are lowest at {l3}. Differences between {IV2} for a fixed {IV1} are small and largely within the confidence intervals."
[cap-area, Fig. 6 page] Reinforcement | template: "Figure {N+1} reinforces this observation. For each {IV1}, {DV} varies only slightly across the {N} {IV2}, while the separation between curves for {levels} is large. This suggests that {DV} is driven primarily by {IV1} rather than {IV2}."
### 4.2 Player Performance - score, then accuracy (+ inferential tests)
[P50] Metrics + figure range | template: "To evaluate player performance, we use two metrics: {m1} and {m2}. Figures {a} – {b} present player performance results across {IV1} and {IV2}."
[P51] 4.2.1 run-in + definition + axes | template: "4.2.1 {Metric}. {Metric} is computed directly from gameplay events, as described in Section {N}. Figures {N} and {N+1} show the mean {metric} per round. In Figure {N}, the x-axes are ... and each subplot corresponds to a {IV2}."
[P52] Trend + "indicating" interpretation | template: "From Figure {N}, {metric}s tend to decrease as {IV1} increases. For most {IV2}, rounds without {X} ({l1}) have the highest {metric}s, with {metric}s dropping for {l2} and further for {l3}. The downward trend is visible across all settings, indicating that {interpretation}."
[cap-area, Fig. 8 page] Null-effect reading | template: "Figure {N+1} shows that {IV2} have almost no effect on {metric}. For a fixed {IV1}, the {metric} curves remain mostly flat, with small differences across settings. The main performance changes come from {IV1}, not {IV2}."
[P53] 4.2.2 run-in + definition + "As before" | template: "4.2.2 {Metric}. {Metric} is the percentage of {X} that {Y}. Figures {N} and {N+1} show the {metric} results. As before, Figure {N} plots {metric} versus {IV1} for each {IV2}, while Figure {N+1} plots ..."
[P54] Trend, hedge, t-test, explanation, confirming test | template: "Overall, {metric} is less sensitive to configurations than {other}. In Figure {N}, there is a small downward trend ..., but the changes are modest and the error bars overlap for most conditions. This suggests that .... Overall {metric} decreases from {a}% at {l1} to {b}% at {l3}, statistically significant for paired t-test, t({df}) = {t}, p = {p}, with a medium effect size (dz = {d}). One possible explanation for this is that .... Analysis confirms {measure} decreases from {a} for {l1} to {b} for {l3}, t({df}) = {t}, p = {p}, dz = {d}, and remains significant with a Bonferroni correction (p = {p})."
[cap-area, Fig. 10 page] Null-effect reading, second metric | template: "Figure {N+1} shows that {metric}, like {other}, changes little across {IV2}. The curves remain mostly flat, with only small differences between {lowest} and higher-quality settings."
### 4.3 Summary - one-paragraph recap + pointer to the test table
[P55] Recap of all DVs + Table 5 | template: "Overall, players reported lower {DV1} when {cond} and for rounds with {IV1}. For {DV2}, players reported decreased {DV2} for rounds with {IV1}, but {IV2} had no effect on {DV2}. Player {metric}s were impacted by {IV1} but remained unaffected by changes in {IV2}. Paired t-test results are reported in Table {N}."
### 5 Discussion - interpret factor by factor, then measure by measure, then recommend (no citations)
[P56] Graphics claim: perceive vs perform | template: "{IV2} had clear effects on how players perceived the game, but little effect on how they performed. Players consistently rated {levels} (e.g., {a, b, c}) as having better {DV1}, and these preferences held across all {IV1}. In other words, players noticed and appreciated {X}, but these changes did not translate into measurable differences in {m1} or {m2}."
[P57] Spike claim + new metric + "primary driver" | template: "Performance was instead dominated by {IV1}. Across all {IV2}, {m1} dropped as {IV1} increased from {a} to {b}, and {m2} declined slightly as well. {Extra metric} also increased ..., suggesting that {behavior}. ... The primary driver of all measured in-game performance metrics was {IV1}."
[P58] Measure-by-measure contrast | template: "For perceptual measures, {DV1} and {DV2} behaved differently. {DV1} ratings rose predictably with {IV2}, while {IV1} did not degrade {DV1} significantly. In contrast, {DV2} ratings were driven almost entirely by {IV1} .... This suggests players {interpretation}."
[P59] Synthesis + recommendation for developers | template: "Overall, these results show that {IV2} affects how good the game looks, but not how well players perform. {DVs} track {IV1}, not {IV2}. This reinforces the understanding that {claim}, and suggests developers should focus on {action} to preserve {outcome}, while treating {IV2} as a separate lever for {purpose}."
### 6 Limitation - six short limitation paragraphs (heading is singular)
[P60] Settings that were not varied | template: "A limitation of our study is that there are additional elements that could be varied. We manipulated {list}, whereas games also have settings such as {long list} – all of which may influence performance and experience in different ways."
[P61] Visibility settings not tested + deliberate control | template: "Some games also allow players to adjust {X}, which can affect {Y} in {genre} gameplay. We did not test any of these {Y}-related settings, and we deliberately kept {Z} consistent across all {conditions} based on pilot studies."
[P62] Genre and real-world generality | template: "Our analysis was also limited to gameplay for a {genre}. Results from the {task} may not generalize to other genres where {mechanism} (e.g., {g1}, {g2}, or {g3} games). Nor are the {manipulations} necessarily representative of those encountered “in the wild”."
[P63] Imbalanced design | template: "Another limitation is the imbalance in the independent variables. We tested {N} {IV2} levels but only {N} {IV1} ({levels}), with a large gap between {l2} and {l3}. Our study had {N} conditions ({a} × {b}), but we had only {N} participants so that although a Latin square was used, full balance was not achieved."
[P64] Simple game | template: "The game was deliberately simple, focusing only on {X}. Most commercial games include {richer features} that may change how players perceive both {DV1} and {IV1}."
[P65] Only two QoE measures | template: "Finally, we collected only {N} QoE measures – {q1} and {q2} – after short rounds. Longer play sessions or additional QoE dimensions (e.g., {d1}, {d2}, or {d3}) may reveal effects that our short rounds do not capture."
### 7 Conclusion - context echo + method recap, results, implications, future work
[P66] Echo + recap with numbers | template: "{A} and {B} both contribute to how players experience {genre} games. This study examined their effects using a custom {genre} game, {Game}, configured to run at a fixed {N} f/s while systematically varying {A} ({levels}) and {B} ({levels}). A total of {N} participants each played {N} short rounds covering all combinations ..., with objective {m1} and {m2} data as well as subjective {q1} and {q2} scores collected after each round."
[P67] Results recap built on a contrast | template: "The results show a separation between the roles of {A} and {B}. {DV1} increases as ..., indicating that players notice and prefer {X}, although .... In contrast, {DV2} is dominated by {B}: {pattern}, with minimal interplay with {A}. Player performance follows a similar pattern – {pattern}."
[P68] Implications for developers and players | template: "These findings suggest that maintaining {X} matters more for {outcomes} than does {Y}, even though {concession}. Developers may therefore prioritize {action} to preserve {quality}, while players seeking {goal} may benefit more from {action} than from {alternative} alone."
[P69] Future work + closing line | template: "Future work could explore how the effects of {A} and {B} extend to other game genres, and how hardware factors such as {h1} or {h2} interact with {A} and {B}. Such studies can further inform design choices for both game developers and competitive players."

## 3. Signature phrasing
**Section openers**
- "This section describes related work in three main areas: frametime variation and adaptive displays, frametime variation and cloud games, and graphics quality." [P6]
- "To investigate the effects of graphics quality and frametime spikes in a FPS game, we designed and executed a user study" [P15]
- "This section analyzes player experience and then player performance." [P44]
- "The user study procedure was approved by our institutional review board (IRB) and was as follows:" [P37]
- "Advances in game rendering technologies continue to push hardware and software performance," [P2]
**Paragraph openers**
- "Our study addresses this research knowledge gap by evaluating how graphics quality and frametime spikes jointly affect player performance and QoE" [P4]
- "Prior work has looked at how graphics settings affect performance and experience." [P12]
- "Other studies focused on user experience." [P13]
- "Performance was instead dominated by frametime spike magnitudes." [P57]
- "For perceptual measures, visual quality and smoothness behaved differently." [P58]
- "Overall, accuracy is less sensitive to configurations than score." [P54]
**Transitions**
- "However, a high frame rate by itself is not enough – variations in frametimes, particularly large frametime spikes (or stutters), can disrupt gameplay" [P2]
- "Although these techniques help ameliorate variations in frame rates, they cannot mitigate the effects of large frametime spikes." [P9]
- "Unlike prior work, which has studied graphics settings or frametime variation separately, we evaluate how graphics and frametime spikes together impact" [P14]
- "In contrast to visual quality, Figure 5 shows that visual smoothness is dominated by frametime spikes." [P49]
- "In other words, players noticed and appreciated visual improvements, but these changes did not translate into measurable differences in score or accuracy." [P56]
**Introducing figures/tables**
- "Figures 3–6 show these results. Graphs show means with 95% confidence intervals." [P45]
- "In Figure 3, the x-axes are the frametime spike magnitudes (0 ms, 225 ms, 675 ms) and each subplot corresponds to one graphics setting." [P46]
- "As before, Figure 9 plots accuracy versus spike magnitude for each graphics setting, while Figure 10 plots accuracy versus graphics setting for each spike magnitude." [P53]
- "Figure 6 reinforces this observation." [cap-area, Fig. 6 page]
- "Each participant completed three practice rounds followed by the main experiment rounds, as summarized in Table 1." [P27]
- "System specifications are provided in Table 2." [P40] / "Paired t-test results are reported in Table 5." [P55]
**Reporting results and numbers**
- "From Figure 3, visual quality is lowest when all effects are disabled and increases as textures, VFX, and lighting are enabled." [P47]
- "smoothness ratings are high when there is no spike (0 ms), drop noticeably at 225 ms, and are lowest at 675 ms." [P49]
- "Differences between graphics settings for a fixed spike magnitude are small and largely within the confidence intervals." [P49]
- "The downward trend is visible across all settings, indicating that large frametime spikes make it harder for players to maintain performance." [P52]
- "Figure 8 shows that graphics settings have almost no effect on score." [cap-area, Fig. 8 page]
- "Mean frame rates stayed between 119.3–119.98 f/s with almost no variance, confirming that only the injected spikes affected smoothness, not the graphical elements (Table 3)." [P42]
- "This indicates extremely good control over frametime spike conditions created by the game." [P41]
**Statistical reporting**
- "Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms, statistically significant for paired t-test, t(20) = 3.02, p = .0068," [P54]
- "with a medium effect size (dz= −0.66)" [P54] (dz is math-italic d with subscript z in the PDF)
- "Analysis confirms total mouse movement decreases from 59.3 degrees/s for 0 ms to 53.8 degrees/s for 675 ms, t(20) = 4.04, p= .00064," [P54]
- "and remains significant with a Bonferroni correction (p= .0057)." [P54]
- "Participants were young adults (M = 20.1, SD = 1.6) with a mix of gaming backgrounds." [P43]
- "the mean number of frametime spikes per round was M= 27.96 (SD= 4.04, Median = 28)." [P46]
**Describing the game/system**
- "Lead Rush is a FPS game developed in Unity 2023 as a research tool for user studies on frame rates and frame-time variations" [P16]
- "Enemies are purple floating orbs that require 5 hits to destroy." [P18]
- "Players earn 10 points per hit and 100 points per kill but lose 100 points per avatar death. Each missed shot deducts 1 point." [P21]
- "Scores can drop below zero." [P21]
- "To throw a frametime spike of a fixed duration, the game calculates the runtime of the main loop and then runs a busy loop" [P22]
- "On Target (aiming-based spike). When enabled, a frametime spike is triggered when the player’s reticle gets close to targeting an enemy orb." [P23]
**Describing procedure/participants/hardware**
- "Students were recruited via relevant mailing lists and an official Discord play testing channel, with interested participants selecting their preferred time slots using Slottr." [P38]
- "Each session lasted about 30 minutes. Every participant was given a $10 Amazon e-gift card and play testing credit." [P36]
- "A session ID was used to track each row of a Latin square so that graphics settings and spike magnitudes were balanced across participants." [P31]
- "Rate the visual smoothness of the round (Very Choppy) 1 to 5 (Very Smooth), via a slider." [P35]
- "selected based on pilot tests (675 ms was “just playable” and 225 ms was an in-between “medium” condition)" [P26]
- "Outliers were removed by excluding reaction time samples with an absolute z-score greater than 3." [P43]
**Citing prior work**
- "Klein et al. [Klein et al. 2023] studied variable frame timing, where frame intervals fluctuate." [P7]
- "They observed that greater frametime variation reduced QoE." [P8]
- "Xu et al. [Xu and Claypool 2024] built a QoE model from four user studies across 11 games, considering frame rates and frametime variations." [P11]
- "Claypool and Claypool [Claypool and Claypool 2007] found that lower resolutions hurt aiming when targets were harder to see." [P12]
- "Gerling et al. [Gerling et al. 2013] and Hicks et al. [Hicks et al. 2019] found that visual effects made games look and feel better." [P13]
**Hedging/limiting**
- "This suggests that while large frametime spikes can slightly reduce hit rate, players are still able to aim about as accurately, even with frametime spikes." [P54]
- "One possible explanation for this is that players tend to reduce their mouse speed to maintain accuracy," [P54]
- "the changes are modest and the error bars overlap for most conditions." [P54]
- "when a frametime spike occurs, the perceived stutter feels roughly the same regardless of how the game looks." [P58]
**Limitations**
- "A limitation of our study is that there are additional elements that could be varied." [P60]
- "Results from the aiming-centric task may not generalize to other genres where graphics settings could interact differently with gameplay" [P62]
- "Nor are the frametime spikes and magnitudes necessarily representative of those encountered “in the wild”." [P62]
- "we had only 21 participants so that although a Latin square was used, full balance was not achieved." [P63]
- "The game was deliberately simple, focusing only on basic movement and shooting." [P64]
- "Longer play sessions or additional QoE dimensions (e.g., comfort, clarity, or perceived responsiveness) may reveal effects that our short rounds do not capture." [P65]
**Future work**
- "Future work could explore how the effects of graphics settings and frametime spikes extend to other game genres," [P69]
- "and how hardware factors such as display size or refresh rate interact with graphics quality and frametime stability." [P69]
**Conclusion closers**
- "The results show a separation between the roles of graphics quality and frametime spikes." [P67]
- "These findings suggest that maintaining stable frametimes matters more for player performance and perceived smoothness than does increasing graphics quality," [P68]
- "Developers may therefore prioritize minimizing frametime spikes to preserve responsiveness," [P68]
- "Such studies can further inform design choices for both game developers and competitive players." [P69]
**Abstract sentences**
- "Frametime spikes and graphical fidelity both matter for the feel of first-person shooter (FPS) games, yet their combined effects are not well understood." [P1]
- "This paper examines how graphics settings and frametime spikes during aiming interact with player performance and experience." [P1]
- "Twenty-one participants completed all combinations of graphics and spikes while providing performance data and subjective ratings for visual quality and smoothness." [P1]
- "Results show that graphics quality primarily affects perceived visual quality, while frametime spikes primarily reduce perceived smoothness." [P1]
- "Performance (i.e., score and accuracy) declines with larger spikes but remains largely unchanged across graphics settings." [P1]

## 4. Figures and tables
- Fig 1 | page-1 teaser, above the text | composite game screenshot | All Off vs All On views side by side (left), plus a right panel (caption truncated in extraction) | long descriptive sentence with parenthetical glosses "(all visual enhancements are disabled)" | never referenced in the body | page 1, unreferenced.
- Fig 2 | 3.1/3.2 | grid of 8 game screenshots (subfigures 2a-2h) | one panel per graphics combination, ordered lowest to highest fidelity | "Graphical fidelity comparison across texture, VFX, and lighting combinations." 9-word title-like fragment, final period | "as shown in Figure 2 ordered from lowest to highest visual fidelity"; "(see Figure 2):"; "shown in Figures 2c, 2e and 2g" | page 5, full width, after the first reference.
- Table 1 | 3.2 | two-column text table | Practice (3 rounds listed with en-dash items), Primary "8 graphics settings × 3 spike levels", Total "27 (3 practice + 24 primary)" | "User study round configuration." 4-word fragment | "as summarized in Table 1" | page 6, column width, near the reference.
- Table 2 | 3.4 | spec table (GPU, SSD, ...) | hardware components | "Computer system for user study. Data was collected using NVIDIA GeForce Experience (v3.28.0.412 - Experimental)." fragment + sentence with tool version | "System specifications are provided in Table 2." (a one-sentence paragraph) | floats BEFORE its first reference (its rows sit in 3.2).
- Table 3 | 3.4 | numeric table, full width | mean frame rate and SD per graphics setting, no-spike rounds | "Mean frame rate and standard deviation for each graphics setting (no spikes)." fragment with a scope parenthetical | cited in parentheses at sentence end: "... not the graphical elements (Table 3)." | page 8, same page as the reference.
- Table 4 | 3.5 | demographics table, column width | M (SD) rows | "Participant demographics." 2-word fragment | "Table 4 summarizes their demographics." | page 8.
- Fig 3 | 4.1.1 | 2 x 4 small multiples, line plot with square markers | mean with 95% CI error bars. x = spike magnitude, ticks 0/225/675 with no unit label. y = "Quality QoE" 1-5, only 1 and 5 ticked. Panel label in a rounded box inside each panel; one viridis colour per setting | "Visual quality QoE versus frametime spike magnitude for each graphics setting." 11-word fragment, final period | "In Figure 3, the x-axes are the frametime spike magnitudes (0 ms, 225 ms, 675 ms) and each subplot corresponds to one graphics setting." | page 9, full width, after the reference, stacked above its partner Fig 4.
- Fig 4 | 4.1.1 | small multiples, one panel per spike magnitude | x = 8 graphics settings (AllOff to Tex/VFX/Light), y = quality QoE, mean + 95% CI | "Visual quality QoE versus graphics settings for each frametime spike magnitude." | "In Figure 4, the x-axes are the eight graphics settings (from AllOff to Tex/VFX/Light)"; "Figure 4 shows that for every spike magnitude, visual quality increases steadily" | page 9, same page as Fig 3; the paragraph reading it sits on the figure page.
- Fig 5 | 4.1.2 | same layout as Fig 3 | smoothness QoE vs spike, per setting | "Visual smoothness QoE versus frametime spike magnitude for each graphics setting." | "Figure 5 plots smoothness versus spike magnitude for each graphics setting" | page 10.
- Fig 6 | 4.1.2 | same layout as Fig 4 | smoothness vs setting, per spike | "Visual smoothness QoE versus graphics settings for each frametime spike magnitude." | "Figure 6 reinforces this observation." | page 10.
- Fig 7 | 4.2.1 | same layout as Fig 3 | mean score per round vs spike | "Score versus frametime spike magnitude for each graphics setting." 9 words | "From Figure 7, scores tend to decrease as spike magnitude increases." | page 11.
- Fig 8 | 4.2.1 | same layout as Fig 4 | score vs setting | "Score versus graphics settings for each frametime spike magnitude." | "Figure 8 shows that graphics settings have almost no effect on score." | page 11.
- Fig 9 | 4.2.2 | same layout as Fig 3 | accuracy (%) vs spike | "Accuracy versus frametime spike magnitude for each graphics setting." | "In Figure 9, there is a small downward trend in accuracy as spike magnitude increases" | page 12.
- Fig 10 | 4.2.2 | same layout as Fig 4 | accuracy vs setting | "Accuracy versus graphics settings for each frametime spike magnitude." | "Figure 10 shows that accuracy, like score, changes little across graphics settings." | page 12.
- Table 5 | 4.3 | booktabs statistics table, full width | columns Metric, Comparison, t(20), p, dz. Rows Quality/Smoothness/Score x {Spike vs. No Spike, AllOff vs. AllOn}. Significant p shown as bold "< .001"; non-significant dz shown as "—" (e.g., "-0.3 | 0.8 | —") | "Paired t-tests across different graphics and frametime spike settings. Significant p−values are in bold." fragment + sentence | "Paired t-test results are reported in Table 5." | page 13, after the reference, at the end of the results.

## 5. Numbers, units and statistics conventions
- Units take a space: "0 ms, 225 ms, or 675 ms"; "120 f/s" (never "fps"; "FPS" means first-person shooter); "59.3 degrees/s"; "750 rounds/minute"; "0.05–104 ns".
- Ranges: en dash in "119.3–119.98 f/s" and "1–5 scale", but a hyphen in "50-165 Hz displays".
- Game description spells units out: "100 milliseconds", "0.75 seconds", "about 2 seconds", "3.1 meters per second", "4 to 6 Unity meters".
- Percent with no space: "48%", "44%", "well below 0.01%", "about 90%". Money: "$10".
- Units are usually repeated on every value ("0 ms, 225 ms, 675 ms"). Once the unit appears only at the end, "(0, 225, 675 ms)" [P63], and once a bare "0 (no spikes)" [P47].
- Counts in prose are words ("three toggle groups", "eight combinations", "two metrics", "four user studies"). Measured values and some counts are digits ("5 hits", "31 shots", "11 games", "24 total experimental conditions"). The two mix in one sentence: "each of the eight graphics settings with the 3 spike magnitudes" [P26].
- Sentence-initial numbers are spelled out ("Twenty-one participants" [P1]); the body uses "A total of 21 participants". Multiplication sign: "8 × 3", "8 graphics settings × 3 spike levels".
- Scales: "on a 1–5 scale"; "(Very Low) 1 to 5 (Very High)"; "from 1 (low) to 5 (high)".
- Descriptives: "(M = 20.1, SD = 1.6)"; "(M = 188.5 ms, SD = 22.8)" with the unit on M only; "M= 27.96 (SD= 4.04, Median = 28)". Stated rule: "Numeric values are reported as means with standard deviations in parentheses."
- Plots: "Graphs show means with 95% confidence intervals." Stated once for all of Figs 3-10.
- Tests, in text: "t(20) = 3.02, p = .0068" (df = N−1, exact p, no leading zero); "t(20) = 4.04, p= .00064, dz= −0.88"; corrected p goes in parentheses: "(p= .0057)".
- Tests, in Table 5: t to 1 decimal; "< .001" in bold; but "0.8" and "0.5" keep a leading zero.
- Effect size: Cohen's dz, signed. It is negative in the text but positive in Table 5 for the same direction. Labelled once: "with a medium effect size". Table decimals vary (1.4, -1.9, 3.2, 1.78).
- Significance wording: "statistically significant for paired t-test", "remains significant with a Bonferroni correction", "did not degrade visual quality significantly". Otherwise claims rest on visual overlap: "largely within the confidence intervals", "the error bars overlap for most conditions". Intensity words: "slightly", "noticeably", "sharply", "modest", "almost no".
- Spacing is inconsistent: "p = .0068" vs "p= .00064"; "Figures 3–6" vs "Figures 7 – 10". Other slips (do not imitate): "constructed round", "Watson et. al", "help with combat the enemy", "Figure 2d, 2f, and 2g", and "Xu et al." for a two-author paper.

## 6. Notable absences (things this paper never does)
- No numbered research questions, no hypotheses, no contributions bullet list.
- No ANOVA, mixed model or interaction test for the 8 x 3 within design. "Interplay" is judged only by eye from the curves.
- No tests on intermediate levels. Only extreme contrasts are tested (Spike vs. No Spike, AllOff vs. AllOn, 0 vs 675 ms). No normality checks and no stated reason for choosing paired t-tests.
- No citations in Results, Discussion, Limitation or Conclusion. Discussion never compares its numbers with prior work.
- Figure 1 is never referenced in the body text.
- No bar charts, boxplots, CDFs, scatter plots or fitted curves. Every results chart is a small-multiple line plot with CIs. No QoE model.
- Not reported: round duration, gender breakdown in the text, any participant exclusion, qualitative or free-text comments.
- No separate Future Work section (one paragraph closes the Conclusion). No equations or pseudo-code.
- Footnotes are used only for tool URLs (Navmesh, Slottr, Human Benchmark).
- No first-person singular, no rhetorical questions, no significance stars.

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Abstract is one 7-sentence paragraph with no citations or p-values, in this order: "{A} and {B} both matter for the feel of {genre} games, yet their combined effects are not well understood." → "This paper examines how ..." → "We developed a custom FPS game with configurable ..., and induced ... of 0 ms, 225 ms, or 675 ms during play." → spelled-out participant count → "Results show that ..., while ..." → "Performance (i.e., score and accuracy) ..." → "These findings suggest that {B}, rather than {A}, is the dominant factor ...".
2. Introduction has exactly 4 paragraphs:
   - Context, with one author-year citation per claim and a "However, ... by itself is not enough –" pivot.
   - Gap, ending "have each been studied independently, their combined influence on QoE ... remains less understood".
   - "Our study addresses this research knowledge gap by evaluating how ...", naming the game, the exact levels and the measures, and ending "This setup enables analysis to determine if ...".
   - Roadmap: "The remainder of this paper is organized as follows: Section 2 ...; ...; and Section 7 concludes the paper and identifies directions for future research."
3. Related Work opens "This section describes related work in three main areas: ..." and then uses numbered subsections. Each prior study gets 1-2 past-tense sentences, "{Name} et al. [{Name} et al. {Year}] studied/examined ... They found/observed that ...", with the name repeated inside the bracket. The last paragraph positions the study: "Given that ..., our study evaluates ... Unlike prior work, which has studied ... separately, we evaluate ... We also investigate whether ...".
4. Methodology opens with one sentence, "To investigate the effects of ..., we designed and executed a user study ...". Subsections come in this order: Game Description, Modifications for Experiments, User Study Procedure, Hardware and System Performance, Demographics. Game Description gives exact numbers (hits to destroy, respawn in milliseconds, speeds in meters per second relative to the avatar, rounds/minute, magazine size, reload time, points per hit/kill/death/miss) and says "Scores can drop below zero."
5. Every parameter gets a pilot or purpose clause: "selected based on pilot tests (675 ms was “just playable” ...)", "determined through a pilot study", "based on pilot studies", "to preserve clear shooting feedback", "introducing randomness to the spike timing".
6. Procedure starts "The user study procedure was approved by our institutional review board (IRB) and was as follows:" and continues with inline run-in steps "(1) Recruiting: ... (2) Informed consent and demographics: ... (6) Collection: ...". Then comes a manipulation check with verdict sentences: "This indicates extremely good control over ..." and "confirming that only the injected spikes affected smoothness, not the graphical elements (Table 3)."
7. Results are headed "Analysis" and open "This section analyzes player experience and then player performance." Each measure gets a run-in sub-subsection ("4.1.1 Visual Quality.") that names the figure pair and its axes first ("In Figure N, the x-axes are ... and each subplot corresponds to one ..."), then gives present-tense trends starting "From Figure N, ...". The partner figure is introduced with "Figure N+1 reinforces this observation." or "As before, ...". The section closes with "4.3 Summary", which opens "Overall, ..." and points to the test table.
8. Plot every DV twice as full-width small-multiple line plots: DV vs IV1 with one panel per IV2 level, and DV vs IV2 with one panel per IV1 level. Show means with 95% CI error bars, and say so once: "Graphs show means with 95% confidence intervals." Captions are fragments of the form "{DV} versus {IV1} for each {IV2}.", with "versus" spelled out and a final period.
9. Inferential statistics are paired t-tests on extreme contrasts, written inline as "t(20) = 3.02, p = .0068, with a medium effect size (dz = −0.66)", with a follow-up "remains significant with a Bonferroni correction (p = .0057)". The summary table has columns Metric | Comparison | t(20) | p | dz, shows significant p as bold "< .001", puts "—" for non-significant effect sizes, and its caption ends "Significant p-values are in bold."
10. Discussion has zero citations and 4 paragraphs: factor A, factor B ("Performance was instead dominated by ..."), the measures ("For perceptual measures, ..."), then a synthesis. It opens with a perceive-vs-perform contrast and uses "In other words,". It closes "suggests developers should focus on ..., while treating ... as a separate lever for ...".
11. End matter:
    - A singular "Limitation" heading over 6 short paragraphs: unvaried settings, visibility, genre/"in the wild", IV imbalance with incomplete Latin-square balance, simple game, only two QoE measures. They open "A limitation of our study is that ...", "Another limitation is ...", and "Finally, we collected only ...".
    - A 4-paragraph Conclusion: context echo plus a numeric recap ("A total of 21 participants each played 27 short rounds ..."), then "The results show a separation between ...", then "These findings suggest ... Developers may therefore ...", then "Future work could explore ... Such studies can further inform design choices for both game developers and competitive players."
12. Terminology:
    - "frametime" is one word in prose ("frame-time" only in the title and once in [P16]); "f/s" for frame rate; "FPS" only for first-person shooter.
    - "ms" after every value with a space; "QoE" defined once as "player Quality of Experience (QoE)".
    - Spaced en dash " – " for asides; "(e.g., ...)" and "(i.e., ...)" parentheticals; Oxford comma ("textures, VFX, and lighting").
    - "Figure N" spelled out in the body (never "Fig."); "All On"/"All Off" in prose but "AllOff"/"AllOn" in figures and tables.
