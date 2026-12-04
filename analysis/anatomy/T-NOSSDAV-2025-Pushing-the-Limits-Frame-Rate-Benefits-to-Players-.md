# Anatomy: Pushing the Limits - Frame Rate Benefits to Players for up to 500 Hz in First Person Shooter Games (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)

## 1. Study type and thinking process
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

## 2. Section-by-section move map
Note: body paragraphs that the extractor moved into the CAPTIONS list are labeled [F1-txt]-[F4-txt]; [P23], [P33] and [P36] are their tails. [P41] continues [P40] after a Table 1 header artifact.
### Abstract - one 7-sentence paragraph: context -> gap -> aim -> method -> finding 1 -> contrasting finding 2
- [P1] s1 context: games framed as the force behind display hardware | template: "{Domain} – and {domain users} – often drive technology improvements, with {hardware A} and {hardware B} pushing the limits of {technology}."
- [P1] s2 promise: names the factor and its two benefits | template: "{Factor}, in particular, promise(s) to provide {benefit 1} and {benefit 2} to {users}, especially important for {population} ({ACR}) players."
- [P1] s3 gap: | template: "What is not well-known is to what extent {users} benefit from {extreme of factor} in terms of {DV1} and {DV2}."
- [P1] s4 aim: | template: "This paper studies the effects of {factor} – especially {focus} – on {population}."
- [P1] s5 method (passive voice): | template: "A custom {genre} game was developed to allow for consistent delivery of {factor} from {min} to {max}, while recording objective ({DV1}) and subjective ({DV2}) measures."
- [P1] s6 finding 1: | template: "Analysis of data from a {N}-person user study shows {DV1} (e.g., {metric}) improves sharply from {min}+ {unit}, but levels out after about {threshold} {unit}."
- [P1] s7 contrasting finding 2: | template: "However, {DV2} benefits over the full range of {factor} studied, rising sharply from {min}+ {unit}, but continuing to improve through the top {max}."
### 1 Introduction - motivate ultra-high frame rates, state the gap and who benefits, give the approach and a roadmap
- [P2] context with citations: | template: "{Domain} continue(s) to drive many advances in {field}, with {improvements} enhancing both {A} and {B} [N]. In {genre} ({ACR}) games, {X} and {Y} are essential, and {technology} are sought out by {users} [N]. {Technology} provide {b1} and {b2}, potentially boosting {outcomes}."
- [P3] mechanism with a gameplay example: | template: "Higher {factor} improve {benefit 1} by {mechanism}. They also reduce {benefit 2}, allowing players to {consequence}, such as {concrete in-game example}."
- [P4] gap + numbered stakeholders: | template: "Despite the availability of {technology} for consumers, the extent to which {factor} affect {DV1} and {DV2} in {genre} games remains under-explored. Understanding the impact of {factor} on {DVs} can help: 1) {stakeholder 1} to {action}, and 2) {stakeholder 2} to {action}."
- [P5] approach ("this paper"), no results preview: | template: "To study the effects of {factor} on {population}, we designed and implemented a bespoke {genre} game ({Name}) that focused on {core elements} while controlling {factor} to be consistent up to {max}. Participants played {Name} for {amount} at different {levels}, while recording {metrics} (e.g., {m1}, {m2}) and {subjective measure}. This approach allows analysis of the impact of {factor} on both {DV1} and {DV2}."
- [P6] roadmap naming every section: | template: "The rest of this paper is organized as follows: Section 2 provides background and research related to our paper; Section 3 outlines our methodology – {gloss}; Section 4 analyzes the results from the user study; Section 5 discusses our key findings and their implications; Section 6 identifies some study limitations; and Section 7 summarizes our conclusions and suggests possible future work."
### 2 Related Work - three run-in-labeled topic clusters, then a positioning paragraph
- [P7] overview listing the clusters: | template: "This section summarizes studies related to our work in {three} areas: {area 1}, {area 2}, and {area 3}."
- [P8] cluster 1, run-in "Frame Rate and Visual Quality:", two video studies + synthesis: | template: "{Label}: The relationships between {X} and {Y} has been studied for {media}. Early work by {Author} et al. [N] analyzed {topic}. They found that {finding}. {Author} and {Author} [N] studied {tradeoff} and concluded that {threshold}. Across both studies, {synthesis}."
- [P9] single study, trend shape + model: | template: "{Author} et al. [N] found that {DV} decreased as {factor} dropped, following {trend shape}, with {moderator}. They proposed a model to predict {DV} based on {features}, emphasizing {implication}."
- [P10] single study, cloud-gaming QoE threshold: | template: "{Author} et al. [N] developed a QoE model for {domain} that focused on {relationship}. They concluded that {recommendation}. However, at {factor} below {value}, {DV} significantly deteriorated due to {cause}, which could potentially lead to {harm}."
- [P11] cluster 2, run-in "Frame Time Variation & Adaptive Displays:", why it matters + two studies: | template: "{Label}: {Why this matters in the genre}. {Author} et al. [N] found that {finding}. {Author} et al. [N] showed that {manipulation} – induced by {method} in {Game 1}, {Game 2}, and {Game 3} – reduced {DV}."
- [P12] mitigation technologies, two findings joined by "while": | template: "Technologies like {T1} and {T2} help mitigate these effects. {Author} et al. [N] demonstrated that {finding}, while {Author} et al. [N] observed that {finding} in {Game}."
- [P13] model study with variance explained: | template: "{Author} et al. [N] developed a QoE model from {k} studies over {n} games considering {factors}. They found that {predictors} were strong predictors of {DV}, accounting for roughly {x}% of {variance}, though {caveat}."
- [P14] adaptive-refresh model with the tested range: | template: "{Author} et al. [N] developed a model to {goal}. Their experiments, ranging from {min} Hz to {max} Hz, showed that {finding}, especially for {content}. The study highlighted that {finding}, with practical applications for {devices}."
- [P15] cluster 3, run-in "Impact of Frame Rate on FPS Games:", the lab's own work in third person: | template: "{Label}: {Surname} and {Surname} [N] examined how varying {factor} impact {DV} through the lenses of {conditions}. Generally, when {factor} dropped below {value}, users performed worse, especially in {tasks}. In a comparative study between {A} and {B}, {Surname} et al. [N, M] found that {finding}. They also observed that {reversal}."
- [P16] closest prior work and its ceiling: | template: "{Author} et al. [N] studied the effects of {IV1} and {IV2} on {DV} using {population}. They found that {finding}. While higher {IV2} ({range}) helped, their impact was greater for {task A} and less critical for {task B}. The main benefit of {IV2} is {mechanism}, which is important in {context}."
- [P17] positioning, run-in "Our current paper:": | template: "Our current paper: extends previous research by focusing on {new range}, up to {max} in {genre rationale} – {genre}. Unlike prior studies that {confound} – {aside} – our research isolates {factor} as the primary factor of interest and evaluates the effects of {factor} on objective {DV1} (e.g., {m1}, {m2}), subjective {DV2} ({m3}), and {DV3} (e.g., {m4})."
### 3 Methodology - overview, then game, harness, procedure, hardware
- [P18] overview: | template: "To investigate the effects of {factor} in a {genre} game, we conducted a user study using a custom {genre} game called {Name}. The game was modified to fit our study, running each round at a controlled {factor} while recording objective {DV1} and subjective {DV2}."
### 3.1 Game Description - concrete, number-filled description of the custom game
- [P19] identity: engine, capability, features, footnoted URL: | template: "{Name}¹ is a {genre} game developed in {engine version} to run at {capability} ({value}). It features {f1}, {f2}, and {f3}. A logging system was added to record {metrics}."
- [P20] core loop: | template: "The game involves {player goal} while {constraint}. Enemies are {appearance} that require {n} hits to destroy. {Enemy behavior}. If {event}, {consequence}. After {event}, a new one respawns in {t} milliseconds."
- [P21] spawn and movement numbers: | template: "The {enemy}'s respawn location is dynamically set within {region}, {a} to {b} {units} from the player, {constraint}. The {enemy} {motion} and moves at {v} meters per second, slightly faster than the player's {v0} meters per second. {Tool}² is used for navigation."
- [P22] cues: | template: "The game provides visual and audio cues for {information}. {Visual cue sentence}. {Audio cue sentence}."
- [F1-txt]+[P23] screenshot walk-through + gameplay-video footnote: | template: "Figure {n} shows a screenshot of {Name}. The {UI element} at the {position} indicates {meaning}. {Feature} appear on {events}, though these are not shown in the figure. {Name} gameplay video³ shows {content}. It demonstrates the {list} in action. Each round ends with {QoE prompt}."
- [P24] weapon specification: | template: "The study used a {weapon} with a {r} rounds/minute fire rate. Hits are detected via {method}, and the gun features {f1}, {f2}, {f3}, and {f4}. {Aim aid}. The weapon has {magazine} and reloads {how} ('{key}'), with a {t}-second reload animation."
- [P25] scoring rule: | template: "Players earn {a} points per hit and {b} points per kill but lose {c} points per death. Scores can drop below zero."
### 3.2 Experimental Harness - conditions, repetitions, practice, ordering, QoE item
- [P26] design: | template: "The game consists of {t}-minute rounds played at different {factor}. For this study, we used {k as a word} {factor} – {list} {unit} – each played twice for a total of {2k} main rounds. Prior to the main rounds, participants played {p} practice rounds, each a minute long, with the first at {max} followed by a second round at {min}. The order of the main rounds was arranged using a Latin square to balance {factor} conditions across sessions."
- [P27] how the counterbalancing was implemented: | template: "A session ID tracked each row of the Latin square. After a user completed a session, the session ID was incremented and saved to a file. For a new session, the ID was read from the file, and the corresponding row of the Latin square used to determine the sequence of rounds."
- [P28] lead-in to the question: | template: "After the round ended, players were asked a question regarding their experience for that round:"
- [P29] single bulleted QoE item + logs: | template: "• Rate the {Attribute} of the Round - 1 (Very {Neg}) to 5 (Very {Pos}) via a slider." + "The game generated logs to track {list}, which were used in our analysis."
### 3.3 User study procedure - one chronological paragraph
- [P30] procedure: | template: "The user study procedure, approved by the university's institutional review board, began with recruitment through {channels}. Participants selected from availability time slots using {tool}. Before participating, they were provided with a consent form outlining the study details and completed an optional demographic survey. A reaction time test was conducted, followed by {practice} - {detail} - to familiarize participants with {extremes} and the QoE question presented after each round. Participants then completed {n} main rounds. Log files ... were collected and backed up by the study proctor. Each session lasted approximately {t} minutes, and participants were entered into a raffle for a ${x} {gift card}, with an additional ${y} eGift card awarded to the highest scorer."
### 3.4 Hardware - exact specs, then latency and frame-rate checks
- [P31] spec list: | template: "The participant's computer was a high-end gaming PC: a(n) {monitor} overclocked to {Hz}, {W} x {H} pixels, a(n) {CPU} CPU, {RAM}, a(n) {GPU} GPU, a(n) {SSD}, and a {mouse} mouse. This allowed {Name} to run consistently at extremely high {factor}."
- [P32] measurement method: | template: "The {tool} was used to measure the local latency of our system. For the purposes of latency measurements only, {Name} was modified to {modification}. {Setup}, and the game was played through {k} rounds with our {k} set of {factor}."
- [F2-txt]+[P33] check figure, explained line by line by color, then stability numbers: | template: "Figure {n} presents a comparison of {s1}, {s2}, and {s3} across different {factor}. The data was measured using {tool (version)} and reported as means with 95% confidence intervals. The blue line shows {s1}, which is {definition}. The red line represents {s2}, {definition}. The green dashed line shows {s3} ({symbol}), where {symbol} is {definition}. The plot shows {conclusion}. ... Lower {factor} ({range}) had standard deviations of {a} to {b}, while higher rates ({range}) showed slightly more variation, with deviations from {c} to {d}. This shows the hardware maintained the intended {factor}."
### 4 Analysis - roadmap sentence for the results section
- [P34] roadmap: | template: "This section provides the participant demographics, followed by an analysis of {DV family 1}, {DV family 2} and {DV family 3}."
### 4.1 Demographics - N, table pointer, M/SD prose
- [P35] demographics: | template: "A total of {N} players participated in the study. Table 1 summarizes their demographics. Numeric values are means with standard deviations in parentheses. The average participant age was about {a} years (M = {m}, SD = {sd}), ranging from {min} to {max} years old, with the majority identifying as {gender} ({p}%). Participants rated their experience in {X} and {Y} on a scale from 1 (low) to 5 (high). On average, participants had {adj} {X} experience (M = {m}, SD = {sd}) ... Reaction times were {adj} (M = {m} ms, SD = {sd}), typical of {population}."
### 4.2 [Player Experience - heading lost in extraction; inferred from the §4 roadmap] - QoE vs frame rate and frame time
- [F3-txt] figure-led result: two-panel walk-through, nuance, interpretation | template: "Figure {n} shows the {DV} for all players over all rounds, with means bounded by 95% confidence intervals. The graph on the left shows {DV} versus {factor} on the x-axis and the graph on the right shows the same {DV} data, but plotted versus {reciprocal} on the x-axis. From the graph on the left, there is a sharp increase in {DV} as {factor} go from {min} to about {t1} then a noticeable flattening of the {DV} trends from {t2} to {max}. From the graph on the right, {trend} is fairly linear across all {factor}, albeit with {deviation}. Note, in both graphs, while {trends} have flattened, there appears to be a slight upward slope even at the highest {factor} – {detail}. This suggests that {interpretation}."
### 4.3 Player Performance - score vs frame rate and frame time, compared against QoE
- [F4-txt]+[P36] figure-led result + comparison with the previous figure + a metric left out: | template: "Figure {n} shows the aggregated {DV} for all players averaged across all rounds with 95% confidence intervals. The left graph shows {DV} versus {factor} and the right graph shows the same data but versus {reciprocal}. From the graph on the left, {DV} rises sharply from {min} to {t} and then flattens, showing almost no change from {t} to {max}. ... In comparison to the {other} analysis (Figure {m}), ... level out a bit earlier compared to {other} ({x} versus {y}). Moreover, while {other trend}, there is no visual trend in {DV} for the same range. Note, {secondary metric} analysis followed similar trends as for {DV}, but is not shown here due to space constraints."
### 4.4 Player Behavior - mouse movement as the behavioral account of performance
- [P37] subsection opener + figure + trend + interpretation + artifact check: | template: "This subsection analyzes the effects of {factor} on {behavior}, here focusing on {metric}. Figure {n} shows an analysis of the {metric}, computed as {definition} averaged across all users and all rounds with 95% confidence intervals, plotted versus {factor} (graph on the left) and {reciprocal} (graph on the right). The trends in {metric} follow the trends in {DV} ... This suggests {interpretation}. ... Note, while there could have been {artifact}, this was not the case here – {check}."
### 5 Discussion - context, combined findings, then a conjecture checked with new analyses
- [P38] context restated with market numbers: | template: "While {factor} of {common value} are common among {devices}, many gamers seek systems with higher {factor} – {v1}, {v2} and even {v3}. This is especially true for serious gamers that {motive}. In particular, {genre} game players often drive technology improvements given {reason}."
- [P39] combined findings + hedged cause: | template: "Our study results for a {genre} game played over a wide range of {factor} ({min} to {max}) show that increasing {factor} does help {DV1} up to a point – specifically, {detail}. On the other hand, increasing {factor} above {t} does not noticeably improve {m1} nor {m2}. This is likely because {explanation}. However, even with the lack of benefit to {DV1}, {factor} higher than {t} do seem to improve {DV2}, with our data showing {trend} all the way to {max}."
- [P40]+[P41] conjecture (mechanism): | template: "We conjecture that in a(n) {genre} game, such as {Name}, how readily a player discerns {factor} – low or high – is largely impacted by {behavior}. The more a player {behavior}, the more {mechanism} and the more likely a player notices {factor} – {neg} for a low {factor} (e.g., {min}) and {pos} for a high {factor} (e.g., {max})."
- [P42] check: figure anatomy (axes, points, lines): | template: "To test this, Figure {n} shows the correlation between {DV} and {behavior}. The y-axes are {y} and the x-axes are {x} (in {unit}) in a round. Each point is the average for {k} equal clusters of {x}. The extremes are shown – the left graph has values for {min} and the right graph has values for {max}. The lines are linear trends with the coefficient of determination (R²) shown."
- [P43] read the two panels: | template: "At {min} (left), the trend line shows a negative slope, suggesting that {interpretation}. Conversely, at {max} (right), the trend line is positive, indicating that {interpretation}."
- [P44] extend to all levels: | template: "We do the same analysis for all {factor} and compute the slopes ({y} versus {x}) for the trendlines. Figure {n} shows these slopes with the y-axis the slope – {unit}. The slopes follow the expected relationship – {explanation}."
- [P45] leftover observation (skill), hedged: | template: "The slope, intercept, and R² values for the correlation between {y} and {x} varied across {factor}, with differences observed at {levels}. Higher skill players had greater {x} compared to lower skill players, indicating that {factor} may affect skilled players differently."
### 6 Limitation - three paragraphs, each a design choice set against real games
- [P46] fixed rates vs fluctuating real systems: | template: "Our study is designed to {choice} in order to {reason}. In practice, for many games and game systems, {real condition} due to factors such as {f1}, {f2}, and {f3}, which may outweigh or even mitigate the {effects} in our study."
- [P47] simple game, one weapon: | template: "Our game was also deliberately focused on only {scope} – {gloss}. However, most commercial {genre} games are more complex, with {list} that can influence {DVs}. Our study also only used {single condition}, while most {genre} games offer {variety} (e.g., {e1}, {e2}, {e3}), allowing players to {adapt}. {Alternative} (e.g., {example}) may be more sensitive to {low} and, possibly, may benefit from {high}."
- [P48] short exposure / getting used to a rate: | template: "Our study relied upon users providing truthful responses to {question} after only {duration} of gameplay, before {switch}. That was deemed long enough in our pilot tests, but in actual games, users may {effect}, possibly adjusting the {DV} up or down from those we record."
### 7 Conclusion - restate the study, results with implications, future work
- [P49] premise restated + study summary with N, rounds, levels: | template: "Higher {factor} provide for {b1} and {b2}, but likely have diminishing returns as technologies push the limits of human perception and performance. This study explores the effects of {factor} on {DV1}, {DV2}, and {DV3} using a bespoke {genre} game, {Name}. {Name} provides {core} and is specifically designed and implemented to provide {property} from a low of {min} to an ultra-high {max}. A total of {N} participants each played {r} one-minute rounds of {Name} at {k} different {factor}, ranging from {min} to {max}, with objective data collected on {DV1} (e.g., {m}) and subjective data gathered on {DV2} (e.g., {m})."
- [P50] results + stakeholder implications: | template: "The results show that {DV1} improves sharply from {min} through {t1}, but sees little benefit for {factor} higher than {t2}. {DV2} also has a dramatic rise from {min} through {t1}, but also increases slightly through the full range of {factor} tested (i.e., up to {max}). {Mechanism} is likely enhanced by {behavior} ... These results can help inform {stakeholder 1} towards {goal}, and provide {stakeholder 2} guidance for {decision}."
- [P51] future work, two items: | template: "Future research could look at how {factor} affect other game genres that need {property}, like {g1}, {g2}, or {g3}, to better understand impact on {DV1}, {DV2}, and {DV3}. {Factor 2} may have a confounding effect on {factor}, too, so studies with {variant A} as well as {variant B} could be worthwhile."

## 3. Signature phrasing
**Section openers**
- "Computer games continue to drive many advances in computer technologies, with improvements to hardware and supporting software enhancing both immersion and player performance [6]." [P2]
- "This section summarizes studies related to our work in three areas: frame rates and visual quality, frame time variability, and frame rates and FPS games." [P7]
- "To investigate the effects of frame rate in a first-person shooter (FPS) game, we conducted a user study using a custom FPS game..." [P18]
- "This section provides the participant demographics, followed by an analysis of player experience, performance and behavior." [P34]
- "This subsection analyzes the effects of frame rate on player behavior, here focusing on mouse movements." [P37]
- "While frame rates of 60 f/s are common among PCs and similar devices, many gamers seek systems with higher frame rates" [P38]
**Paragraph openers**
- "Despite the availability of high-end gaming systems for consumers, the extent to which high frame rates affect player performance and QoE ... remains under-explored." [P4]
- "To study the effects of high frame rates on FPS game players, we designed and implemented a bespoke FPS game (Lead Rush)" [P5]
- "Early work by Apteker et al. [1] analyzed the influence of network bitrates on video playback rates." [P8]
- "Our current paper: extends previous research by focusing on ultra-high framerates, up to 500 f/s" [P17]
- "A total of 44 players participated in the study." [P35]
- "We conjecture that in an FPS game, such as Lead Rush, how readily a player discerns the frame rate – low or high – is largely impacted..." [P40]
- "We do the same analysis for all frame rates and compute the slopes (QoE versus mouse movement) for the trendlines." [P44]
**Transitions**
- "This approach allows analysis of the impact of frame rates on both player performance and player quality of experience (QoE)." [P5]
- "Across both studies, playback rates for video content impacted performance and quality." [P8]
- "On the other hand, increasing frame rates above 90 f/s does not noticeably improve player score nor accuracy." [P39]
- "However, even with the lack of benefit to performance, frame rates higher than 90 f/s do seem to improve player experience" [P39]
- "Conversely, at 500 f/s (right), the trend line is positive, indicating that players that moved the mouse more perceived more smoothness" [P43]
- "In comparison to the QoE analysis (Figure 3), the benefits for high frame rates to player performance level out a bit earlier" [F4-txt]
**Introducing figures/tables**
- "Figure 1 shows a screenshot of Lead Rush. The yellow bar at the top indicates the enemy is in front." [F1-txt]
- "Figure 2 presents a comparison of system latency, PC + display latency, and the estimated average render delay across different frame rates." [F2-txt]
- "The green dashed line shows the estimated average render delay (FT/2), where FT is the frame time for a given frame rate." [F2-txt]
- "Table 1 summarizes their demographics. Numeric values are means with standard deviations in parentheses." [P35]
- "Figure 3 shows the QoE scores for all players over all rounds, with means bounded by 95% confidence intervals." [F3-txt]
- "The graph on the left shows QoE versus frame rate on the x-axis and the graph on the right shows the same QoE data" [F3-txt]
- "To test this, Figure 6 shows the correlation between perceived smoothness and mouse movement." [P42]
- "The y-axes are the QoE scores and the x-axes are the total mouse movements (in degrees) in a round." [P42]
- "Each point is the average for 10 equal clusters of mouse movements." [P42]
- "The lines are linear trends with the coefficient of determination (R²) shown." [P42]
- "Figure 7 shows these slopes with the y-axis the slope – QoE change per 10k degrees of mouse movement." [P44]
**Reporting results and numbers**
- "From the graph on the left, there is a sharp increase in QoE as frame rates go from 7 f/s to about 90 f/s" [F3-txt]
- "Note, in both graphs, while the QoE trends have flattened, there appears to be a slight upward slope even at the highest frame rates" [F3-txt]
- "player performance rises sharply from 7 f/s to 60 f/s and then flattens, showing almost no change from 60 f/s to 500 f/s." [F4-txt]
- "the trendline in the graph on the right shows a nearly linear relationship across the full range of frame times – 2 ms to 143 ms" [P37]
- "The results show that player performance improves sharply from 7 f/s through 90 f/s, but sees little benefit for frame rates higher than 120 f/s." [P50]
- "Lower frame rates (7 to 75 fps) had standard deviations of 0.00 to 0.01, while higher rates (90 to 500 fps) showed slightly more variation" [P33]
- "This shows the hardware maintained the intended frame rates." [P33]
**Statistical reporting**
- "The average participant age was about 21 years (M = 21.6, SD = 5.5), ranging from 18 to 38 years old" [P35]
- "On average, participants had moderate gaming experience (M = 3.3, SD = 0.9) and moderate FPS experience (M = 2.9, SD = 1.1)" [P35]
- "Reaction times were quick (M = 196.5 ms, SD = 72.0), typical of experienced gamers." [P35]
- "The data was measured using NVIDIA GeForce Experience (Version 3.28.0.412 - Experimental) and reported as means with 95% confidence intervals." [F2-txt]
- "computed as the total degrees moved averaged across all users and all rounds with 95% confidence intervals" [P37]
- "The slope, intercept, and R² values for the correlation between QoE and mouse movement varied across frame rates" [P45]
**Describing the game/system**
- "Lead Rush¹ is a first-person shooter game developed in Unity 2023 to run at ultra-high frame rates (1500+ Hz)." [P19]
- "It features procedural animations, positional audio for gunplay, and a configurable experimental harness for data collection." [P19]
- "Enemies are red floating orbs that require 5 hits to destroy." [P20]
- "After an orb is destroyed, a new one respawns in 100 milliseconds." [P20]
- "The study used a fully automatic assault rifle with a 750 rounds/minute fire rate." [P24]
- "Players earn 10 points per hit and 100 points per kill but lose 100 points per death. Scores can drop below zero." [P25]
**Describing procedure/participants/hardware**
- "For this study, we used twelve frame rates – 7, 15, 30, 45, 60, 75, 90, 120, 165, 240, 360 and 500 frames per second" [P26]
- "The order of the main rounds was arranged using a Latin square to balance frame rate conditions across sessions." [P26]
- "Rate the Smoothness of the Round - 1 (Very Choppy) to 5 (Very Smooth) via a slider." [P29]
- "The user study procedure, approved by the university’s institutional review board, began with recruitment through departmental emails and advertisements on an official Discord playtesting channel." [P30]
- "to familiarize participants with the smoothest and choppiest frame rates and the QoE question presented after each round." [P30]
- "Each session lasted approximately 30 minutes, and participants were entered into a raffle for a $25 Amazon eGift card" [P30]
- "The participant’s computer was a high-end gaming PC: an ALIEN-WARE AW2524H monitor overclocked to 500 Hz, 1920 x 1080 pixels" [P31]
- "For the purposes of latency measurements only, Lead Rush was modified to display a color-changing box on the side of the screen upon mouse click." [P32]
**Citing prior work**
- "Mazhar and Abdalla [10] studied the tradeoff between frame rate and resolution and concluded that at least 20 frames per second were needed" [P8]
- "Ou et al. [12] found that video quality decreased as frame rates dropped, following an inverted exponential trend" [P9]
- "Lee et al. [8] demonstrated that a higher server tick-rate and VSync improved player accuracy, while Watson et al. [14] observed that G-Sync enhanced performance" [P12]
- "Claypool and Claypool [2] examined how varying frame rates impact player performance through the lenses of first person, third person, and isometric avatar perspectives." [P15]
- "In a comparative study between frame rate and resolution, Claypool et al. [3, 4] found that frame rate had a greater impact" [P15]
- "Spjut et al. [13] studied the effects of latency and display refresh rates on FPS performance using skilled esports athletes." [P16]
- "Unlike prior studies that adjusted input latency – an aspect inherently tied to frame rate – our research isolates frame rate as the primary factor of interest" [P17]
**Hedging/limiting**
- "This suggests that users are able to notice the smoother experience afforded by the highest frame rates." [F3-txt]
- "This is likely because there are diminishing returns to performance with the reduced latency afforded by ultra-high frame rate displays." [P39]
- "suggesting player behaviors (actions) have not saturated at lower frame rates (e.g., 90 f/s) even if performance may have" [P37]
- "Note, accuracy analysis followed similar trends as for score, but is not shown here due to space constraints." [P36]
- "this was not the case here – repeated readings of a still mouse at 500 f/s found all readings to be zero." [P37]
- "indicating that frame rates may affect skilled players differently." [P45]
**Limitations**
- "Our study is designed to achieve consistent, fixed frame rates in order to assess the effects of frame rate precisely." [P46]
- "which may outweigh or even mitigate the fixed frame rate effects in our study." [P46]
- "Our game was also deliberately focused on only the gameplay core to a FPS game – moving and shooting in combat with a single enemy." [P47]
- "More precise weapons (e.g., sniper rifles) may be more sensitive to lower frame rates and, possibly, may benefit from higher frame rates." [P47]
- "That was deemed long enough in our pilot tests, but in actual games, users may become acclimated to a given frame rate" [P48]
**Future work**
- "Future research could look at how ultra high frame rates affect other game genres that need precise timing, like racing, rhythm, or fighting games" [P51]
- "Display sizes may have a confounding effect on frame rates, too, so studies with ... could be worthwhile." [P51]
**Conclusion closers**
- "This study explores the effects of frame rate on player experience, performance, and behavior using a bespoke first person shooter (FPS) game, Lead Rush." [P49]
- "A total of 44 participants each played 24 one-minute rounds of Lead Rush at 12 different frame rates, ranging from 7 f/s to 500 f/s" [P49]
- "These results can help inform esports researchers towards systems that have both real and perceived benefits, and provide players guidance for system purchases and upgrades." [P50]
- (intro mirror of the closer) "Understanding the impact of high frame rates on performance and experience can help: 1) system developers to focus on technologies that matter" [P4]
**Abstract sentences**
- "Computer games – and computer game players – often drive technology improvements, with graphics cards and monitors pushing the limits of display technologies." [P1]
- "High frame rates, in particular, promise to provide lower latencies and smoother game visuals to gamers" [P1]
- "What is not well-known is to what extent gamers benefit from ultra-high frame rates in terms of player performance and quality of experience." [P1]
- "This paper studies the effects of frame rates – especially high frame rates – on FPS game players." [P1]
- "A custom FPS game was developed to allow for consistent delivery of frame rates from 7 f/s to 500 f/s" [P1]
- "Analysis of data from a 44-person user study shows player performance (e.g., score) improves sharply from 7+ f/s, but levels out after about 90 f/s." [P1]
- "However, users perception benefits over the full range of frame rates studied, rising sharply from 7+ f/s, but continuing to improve..." [P1]

## 4. Figures and tables
- Fig 1 | 3.1 Game Description | in-game first-person screenshot (crop not opened; per the text: yellow edge bar marks enemy direction) | none | "Lead Rush in-game screenshot." - 4-word title-like fragment, final period | "Figure 1 shows a screenshot of Lead Rush. The yellow bar at the top indicates the enemy is in front." | column float on p.3, same page as the paragraph that describes it.
- Fig 2 | 3.4 Hardware | multi-series line chart | latency (ms, 0-80) vs linear x "Framerate (Frames/s)" with rotated ticks at the 12 tested levels; blue "System Latency" and red "PC + Display Latency" with markers and 95% CI error bars; green dashed "Average Render Delay (FT/2)" reference curve; legend upper right | "Latency of Lead Rush using NVIDIA Reflex Analyzer." - title-like fragment, final period | "Figure 2 presents a comparison of system latency, PC + display latency, and the estimated average render delay across different frame rates." then "The blue line shows ... The red line represents ... The green dashed line shows ..." | column float on p.3, next to the Methodology text.
- Table 1 | 4.1 Demographics | one-row booktabs table | 7 bold headers (Users, Age, Gender, Gaming Skill (1-5), FPS Skill (1-5), Reaction Time (ms), Likes Games (1-5)), with the scale or unit in roman type in parentheses; cells "21.6 (5.5)" = mean (SD); gender as "♂30 ♀12 ⚥2" | "Participant demographics." - 2-word fragment, final period | "Table 1 summarizes their demographics. Numeric values are means with standard deviations in parentheses." | full width at the top of p.5, stacked above Figs 3-5.
- Fig 3 | 4.2 (QoE) | two-panel line plot, full width | red line + markers, mean with 95% CI error bars; left: QoE (y 1-5) vs "Framerate (Frames/s)", ticks at all 12 levels; right: QoE vs "Frame Time (ms)", ticks 2, 6, 13, 22, 33, 66, 142; y-axis starts at the scale floor (1) | "Player experience (QoE) – mean and confidence interval – versus frame rate (left) and frame time (right)." - template fragment: family (metric) – statistic – versus x (left) and x' (right), final period | "Figure 3 shows the QoE scores for all players over all rounds, with means bounded by 95% confidence intervals." | p.5 full-width stack.
- Fig 4 | 4.3 Player Performance | same two-panel template for score | mean with 95% CI vs frame rate (left) and frame time (right) | "Player performance (score) – mean and confidence interval – versus frame rate (left) and frame time (right)." - same template, final period | "Figure 4 shows the aggregated player scores for all players averaged across all rounds with a 95% confidence intervals." | p.5 full-width stack.
- Fig 5 | 4.4 Player Behavior | same two-panel template | brown line; y "Mouse Movement (Degrees)" 0-4500, starting at zero; mean with 95% CI | "Player actions (mouse movement) – mean and confidence interval – versus frame rate (left) and frame time (right)." | "Figure 5 shows an analysis of the mouse movements, computed as the total degrees moved averaged across all users and all rounds with 95% confidence intervals" | p.5 full-width stack.
- Fig 6 | 5 Discussion | two-panel scatter + linear fit | y "QoE - 7 Frames/s" / "QoE - 500 Frames/s" (ticks 1 and 5 only), x "Mouse Movement" (0° to 7500°); 10 cluster-mean points (red at 7 f/s, green at 500 f/s), black fit line with a grey confidence band, boxed "R² = 0.70" / "R² = 0.46" | "Correlation of QoE with mouse movement for 7 f/s and 500 f/s." - fragment, final period | "To test this, Figure 6 shows the correlation between perceived smoothness and mouse movement." | column float on p.6, after the first reference.
- Fig 7 | 5 Discussion | single line plot | blue line, triangle markers; y "Slope of QoE / 10k Mouse Movement" (-1.0 to 2.5); x "Frames/s" (rotated ticks at the 12 levels); red dotted zero line; no error bars, no legend | "Slope of QoE and 10k total mouse movement with frame rate." - fragment, final period | "Figure 7 shows these slopes with the y-axis the slope – QoE change per 10k degrees of mouse movement." | column float on p.6, below Fig 6.
- Placement logic: screenshot -> Game Description; system check plot -> Hardware; demographics table -> head of Analysis; one two-panel figure per DV family in Analysis (experience, performance, behavior); mechanism figures (Figs 6-7) -> Discussion. Plot style: matplotlib defaults, no plot titles, no gridlines, axis labels with units in parentheses, linear frame-rate axis (low levels bunch up on the left). Captions stay short; the detail lives in body-text walk-throughs.

## 5. Numbers, units and statistics conventions
- Frame rate: "f/s" after a space is the dominant prose unit ("7 f/s", "500 f/s", "7+ f/s"); "fps" appears only in procedure/hardware ("one at 500 fps and another at 7 fps" [P30], "(7 to 75 fps)" [P33]); written out as "frames per second" in the level list [P26] and in [P8]; "Hz" for monitor, engine and title ("overclocked to 500 Hz", "(1500+ Hz)", "from 50 Hz to 165 Hz"); one lowercase slip "500 hz" [F4-txt]. Plot axes: "Framerate (Frames/s)", "Frames/s".
- "frame rate" (two words) dominates; "framerate(s)" appears in [P10], [P17], [P18] and on the axes. "first person shooter" and "first-person shooter" both occur.
- Ranges: "from 7 f/s to 500 f/s" (unit repeated) [P1]; "(7 f/s to 500 f/s)" [P39]; "(7 - 500 f/s)" [F2-txt]; "from 7 f/s through 90 f/s" [P50]; "from 2 to 13 ms" [F3-txt]; "ranging from 18 to 38 years old" [P35]; "(120 f/s to 360 f/s)" [P16].
- Time: "196.5 ms"; "2 ms to 143 ms" [P37] but "142 ms" elsewhere (rounding drift); "100 milliseconds" written out in the game description; "2-second reload animation"; "1-minute rounds" [P26] / "one-minute rounds" [P49] / "one minute of gameplay" [P48] / "each a minute long"; "approximately 30 minutes".
- Other units: "4 to 6 Unity meters", "3.1 meters per second", "750 rounds/minute", "1920 x 1080 pixels", "32 GB DDR4 RAM", "$25 Amazon eGift card", "10k degrees", "(in degrees)"; the Fig 6 axis uses "0°", "7500°".
- Percent with no space: "68%", "roughly 90%", "95% confidence intervals".
- Digits for nearly all counts, even small ones ("2 practice rounds", "5 hits", "12 rounds", "10 equal clusters"), but words in places: "twelve frame rates" [P26], "two practice rounds" [P30], "three areas" [P7], "four studies over 11 games" [P13], "about 2 dozen" [P5]. Hyphenated compound modifiers: "44-person user study", "1-minute rounds".
- Serial comma usually ("Valorant, Rocket League, and Strange Brigade"; "experience, performance, and behavior" [P49]) but dropped in "360 and 500" [P26], "experience, performance and behavior" [P34], "144 f/s and even 240 f/s" [P38].
- Means/SDs: inline "(M = 21.6, SD = 5.5)" with spaces around "=", one decimal; unit only after M: "(M = 196.5 ms, SD = 72.0)". Table cells "mean (SD)" with the sentence "Numeric values are means with standard deviations in parentheses." Likert range as "(1-5)" in headers and "on a scale from 1 (low) to 5 (high)" in text.
- CIs: always 95%, stated in prose ("with means bounded by 95% confidence intervals", "reported as means with 95% confidence intervals"); captions say only "mean and confidence interval"; no CI bounds are given as numbers.
- Fit statistics: "coefficient of determination (R²)" written out once [P42]; plot labels "R² = 0.70", "R² = 0.46" (two decimals); slope unit "QoE change per 10k degrees of mouse movement"; frame-rate stability "standard deviations of 0.00 to 0.01" (two decimals, no unit).
- No test statistics, p-values, degrees of freedom or effect sizes. "significantly" appears only when restating others' results ("video quality significantly deteriorated" [P10]; "lower latency significantly improved task times" [P16]).
- Trend words take the place of significance: "improves sharply", "levels out", "noticeable flattening", "fairly linear", "nearly linear", "slight upward slope", "markedly improved", "dramatic rise", "little benefit", "does not noticeably improve", "no visual trend".
- "e.g.," and "i.e.," sit inside parentheses with a comma ("(e.g., score)", "(i.e., up to 500 f/s)"); asides use spaced en dashes " – "; caveat sentences open with "Note," (x3).
- Acronyms re-expanded section by section: FPS in [P1], [P2], [P18], [P49]; QoE used in [P4] before its definition in [P5], redefined "Quality of Experience (QoE)" in [P18]. ACM numeric citations "[6]", "[3, 4]", placed before the period; URLs go in footnotes ("Lead Rush¹", "Navmesh²", "gameplay video³").

## 6. Notable absences (things this paper never does)
- No numbered RQs or hypotheses, no bulleted contributions list; the Introduction does not preview any result.
- No inferential statistics: no ANOVA, t-tests, regression on frame rate, p-values, effect sizes or power/sample-size justification.
- No exclusions, outlier handling or data-cleaning account; no per-participant spread plots (box plots, CDFs, histograms).
- No standardized instruments (no GEQ, NASA-TLX or ITU MOS wording); one 5-point smoothness item only.
- No log-scaled frame-rate axis; no fitted curve of QoE or score vs frame rate (the only fits are the linear ones in Fig 6).
- No figure in the Introduction or Related Work; no teaser, architecture diagram or procedure diagram.
- No related-work table; no numbered subsections in Related Work (bold run-in labels instead).
- No "I", and no "we previously showed": the lab's prior work is cited in third person.
- No accuracy figure (dropped "due to space constraints"); the skill finding in [P45] has no figure and no numbers.
- No per-level means given as numbers in the text (e.g., the mean QoE at 500 f/s); only curve shapes and threshold f/s values.
- No display equations (only inline "FT/2"); no discussion of learning or fatigue effects beyond the Latin square.

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Write the abstract as one 7-sentence paragraph in this order: domain-drives-technology opener with a spaced en-dash aside; "{X}, in particular, promise to provide ..."; "What is not well-known is to what extent ..."; "This paper studies the effects of {X} – especially {Y} – on {Z}."; a passive method sentence "A custom {genre} game was developed to allow for ... from {min} to {max}"; "Analysis of data from a {N}-person user study shows ..."; a contrasting "However, ..." sentence. No citations, no statistics.
2. The Introduction has 5 paragraphs: cited context; mechanism with an in-game example; "Despite ..., ... remains under-explored." plus "can help: 1) ..., and 2) ..."; "To study ..., we designed and implemented a bespoke {genre} game ({Name}) ..."; a roadmap naming every section number, ending "and Section 7 summarizes our conclusions and suggests possible future work." No results and no contribution bullets.
3. Related Work opens "This section summarizes studies related to our work in {N} areas: ...", uses bold run-in labels ending in ":", writes each study as "{Author} et al. [N] {found|showed|developed|studied} ... They {found|concluded} ...", cites the lab's own papers in third person ("Claypool and Claypool [2]"), and ends with a run-in "Our current paper:" paragraph containing "Unlike prior studies that ..., our research isolates ...".
4. Methodology = one overview paragraph, then subsections in the order Game Description -> Experimental Harness -> User study procedure -> Hardware. Every game rule is given as a number with a unit (hits to kill, respawn ms, speeds in meters per second, rounds/minute, magazine size, points per event); URLs go in footnotes.
5. List all condition levels in one sentence ("we used twelve frame rates – 7, 15, ... and 500 frames per second – each played twice for a total of 24 main rounds"); run practice at the two extremes (best first, then worst); order rounds with a Latin square "to balance ... across sessions"; give the QoE item as a bullet: "Rate the {Attribute} of the Round - 1 (Very {Neg}) to 5 (Very {Pos}) via a slider."
6. Write the procedure as one chronological paragraph: "approved by the university's institutional review board" -> recruitment channels -> scheduling tool -> consent + optional demographic survey -> reaction time test -> practice -> main rounds -> logs backed up -> "Each session lasted approximately {N} minutes" -> raffle "$25 Amazon eGift card" plus a bonus for the highest scorer.
7. The Hardware subsection gives exact model numbers in one colon-led sentence, then "This allowed {Game} to run consistently at ...", then a check figure (latency vs frame rate, means with 95% CIs, explained line by line by color) and frame-rate SDs, ending "This shows the hardware maintained the intended frame rates."
8. Title the results section "ANALYSIS" and open it with "This section provides the participant demographics, followed by an analysis of {experience}, {performance} and {behavior}." Demographics: a one-row table of mean (SD) cells plus inline "(M = x.x, SD = y.y)"; then one subsection per DV family in the order experience -> performance -> behavior.
9. Give each DV a full-width two-panel figure: mean with 95% CI error bars vs the IV (left, ticks at the exact tested levels) and vs its reciprocal in ms (right). Caption, exactly: "{Family} ({metric}) – mean and confidence interval – versus frame rate (left) and frame time (right)."
10. Write result paragraphs as: "Figure N shows ... with means bounded by 95% confidence intervals." -> "From the graph on the left, ..." -> "From the graph on the right, ..." -> a "Note, ..." caveat -> "This suggests ...". Describe the curve shape ("sharp increase", "noticeable flattening", "fairly linear", "slight upward slope") with threshold values in f/s; never report p-values or say "significant".
11. Use "f/s" after a space for frame rates and "ms" for frame times; keep "Hz" for monitor refresh; write ranges as "from 7 f/s to 500 f/s"; use digits for counts; put examples in "(e.g., score)" parentheses; set asides off with spaced en dashes.
12. Discussion: restate the hardware context, then findings joined by "On the other hand" / "However", then a "This is likely because ..." explanation, then "We conjecture that ..." checked by new analyses introduced with "To test this, Figure N shows ...". Limitation (3 paragraphs opening "Our study ..." / "Our game was also deliberately ...": design choice -> "In practice"/"However, most commercial ..." -> "may ... possibly"). Conclusion (3 paragraphs: restated study with N, rounds and levels -> "The results show that ..." + "These results can help inform ... and provide players guidance for ..." -> "Future research could look at ...").
