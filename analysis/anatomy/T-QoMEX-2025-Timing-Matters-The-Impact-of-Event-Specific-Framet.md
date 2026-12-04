# Anatomy: Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet)

## 1. Study type and thinking process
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

## 2. Section-by-section move map
### Abstract - one paragraph, 7 sentences: problem, purpose, method, sample, results, implication, model
[P1] Problem > purpose > method > sample > results > implication > model: whole paper, no citations, no statistics | template: "{X} can disrupt gameplay in {genre} games, affecting both performance and player experience. This paper examines how {X} during {condition} impact players. We developed a custom {genre} game that maintains a steady {fps} while inducing {X} during {e1}, {e2}, or {e3}. {Number-word} ({N}) participants played the game in a user study, providing both performance data and user-reported {construct}. Results show that {cond A} lowered {DV1} and {DV2}, while {cond B} did not affect performance but still degraded user experience. These results suggest that both {f1} and {f2} matter in {genre} gameplay. {Model sentence}."
### I INTRODUCTION - context, gap, "our study" preview, roadmap
[P2] Context > problem: broad games claim narrowed to FPS frame rates, "However" problem, challenge | template: "Games continue to influence {broad}, with {developments} improving both player experience and performance [n]. In {genre} games, {qualities} are essential, and {factor} are especially important for {group} [n]. However, {common metric} alone is insufficient as {variation} can disrupt gameplay and degrade the overall experience [n]. Achieving {goal} is challenging, especially as {demand} increases."
[P3] Prior work > definition > gap | template: "Previous studies have looked at the effects of {X} on player performance and experience [a]–[b]. {Term} – {definition} – can degrade {outcomes}. Although the effects of {X} in general have been studied, the effects of {X} that {specific case} remain unexplored."
[P4] This paper + design preview: contrast, game, events, levels, rounds, measures, modeling | template: "Our study focuses on {X} during {condition} in a {genre} game, in contrast to earlier work that used {prior approach}. We design a user study with a custom {genre} game called {Name} that included {features}. We selected {k} game events, each with a different expected level of impact on {DVs}: {e1}, {e2}, and {e3}. ... their magnitudes were varied between {l1}, {l2}, and {l3}. Participants played {Name} for about {n} short game rounds ... while recording performance metrics (e.g., {m1}, {m2}) and {subjective}. This approach allows analysis of ... We also used the data to model player QoE, including comparison to previously derived models [n]."
[P5] Roadmap: one semicolon sentence naming every section | template: "The rest of this paper is organized as follows: Section II summarizes related research; Section III outlines our methodology – {gloss}; Section IV analyzes the results from the user study; Section V discusses our key findings and their implications; Section VI identifies some study limitations; and Section VII summarizes our conclusions and suggests possible future work."
### II-A Frametime Variation and Adaptive Displays (the "II Related Work" heading is lost in extraction) - frametime/display prior work
[P6] Topic rationale > first study | template: "Since {mechanism}, especially in {context}, {factor} significantly impact player experience and performance. {Author} et al. [n] studied {topic} ({ABBR}), where {gloss}. They found that {finding} but {qualifier}."
[P7] Two-study chain incl. third-person self-citation | template: "{Author} et al. [n] examined {construct} by {method} in the {genre} game {Title}. They observed that {finding}. Tokey et al. [n] used {apparatus} to evaluate {IV} up to {value} on {genre} games. They found that {A}, but {B}."
[P8] Technology > studies > limitation of that line of work | template: "Technologies like {T1} and {T2} are designed to help mitigate {problem} by {mechanism}. {Author} et al. [n] found that {finding}. ... Although these techniques help with {problem}, they cannot mitigate the effects of {our X}."
### II-B Frametime Variation and Cloud Games - network-induced variation and the closest QoE model
[P9] Topic sentence > two studies with participle findings | template: "Some studies have examined how {factor} – which affects {our variable} – affects QoE in {domain}. {Author} et al. [n] studied {X}, finding that {finding}. {Author} et al. [n] evaluated {system} under {conditions}, showing that {finding}."
[P10] Closest prior model in detail (later used as comparison) | template: "{Author} et al. [n] built a QoE model from {k} user studies across {m} games, considering {factors}. They confirmed that while {A}, {B}. They found that {predictors} were strong predictors of player experience, explaining about {p}% of {variance}. Additionally, {secondary}. Similar findings were reported for {domain}, where {predictors} were found to be key predictors of QoE [n]."
[P11] Positioning: focus, "Unlike past research", promised model + comparison | template: "Our study examines the impact of {X}, known as {synonyms}, in a {genre} game. Unlike past research that studied {X} that occurred independently of {Y}, we focus on the effects of {X} that are triggered by {Y}. We also develop a QoE model that accounts for {X} and compare it to general models, similar to those developed in a previous study."
### III METHODOLOGY - one-sentence opener, then game, manipulation, procedure, hardware
[P12] Section opener: purpose + method | template: "To investigate the effects of {X} in a {genre} game, we conducted a user study using our custom game {Name}."
### III-A Game Description - quantified description of the testbed game
[P13] System identity: name + footnote URL, engine, fps, features | template: "{Name}{fn} is a {genre} game developed in {engine} to run at ultra-high frame rates ({fps}). It features {f1}, {f2}, and a configurable experimental harness for data collection, extended with a logging system to record performance metrics."
[P14] Core loop + enemy mechanics, every value with a unit | template: "The game involves controlling {view} to {goal} while {constraint}. Enemies are {look} that require {n} hits to destroy. ... After an orb is destroyed, a new one respawns in {t} milliseconds. ... moves at {v} meters per second, slightly faster than the player avatar’s {v2} meters per second."
[P15] Cues | template: "The game provides visual and audio cues for {info}. {Visual cue}, growing brighter as {condition}. Positional audio indicates {info}, with distinct sounds for {events}."
[P16] Weapon restriction + parameters | template: "Although {Name} has various types of {X} typically found in commercial {genre} games, our user study restricted players to only have {one option} with a {rate} fire rate. The game detects hits via {method}, not {alternative}, and provides {aid}. ... with {n} shots before a reload is required. ... The reload animation takes about {t} seconds to complete."
[P17] Scoring rules, three short sentences | template: "Players earn {a} points per hit and {b} points per kill but lose {c} points per avatar death. Each missed shot deducts {d} point. Scores can drop below zero."
### III-B Modifications for Experiments - spike implementation, conditions, rating items
[P18] Instrumentation mechanism > precision > list lead-in ending in colon | template: "For our study, {Name} was instrumented to introduce controlled {X} during several game events. To throw a {X} of a fixed size, the game {mechanism}. The timing is measured with {precision}. A test harness records {X} ..., as well as recording objective player performance and subjective QoE. For our study, we used {k} spike events ..., each with a different expected impact from the spikes:"
[P19] Numbered conditions with expected impact, pilot-justified values, levels, base fps, rounds > Table I | template: "1) {Event} (expected {low} impact). When enabled, a frametime spike occurs when {trigger}. 2) ... with a spike threshold of {v}, determined through a pilot study. ... The spike magnitudes were {levels}, selected based on pilot tests ({l1} was “just noticeable”, {l3} was “just playable” ...). The framerate was set to {fps} for all rounds. ... Each participant completed {n} rounds, consisting of practice, main, and control rounds as summarized in Table I."
[P20] Counterbalancing implementation | template: "A session ID was used to track each row of the Latin square. After a user completed a session, {mechanism}. For a new session, {mechanism}."
[P21] Logging one-liner | template: "The game generated logs to track {list}, which were used in our analysis."
[P22] Questionnaire lead-in | template: "After the round ended, players were asked a question regarding their experience for that round:"
[P23] QoE item (bullet) | template: "• Rate the {attribute} of the round ({low anchor}) 1 to 5 ({high anchor}), via a slider."
[P24] Acceptability item (bullet) | template: "• Was the {attribute} of the round acceptable? Yes / No, via radio buttons."
### III-C User Study Procedure - IRB + numbered run-in steps
[P25] IRB + lead-in | template: "The user study procedure was approved by our university’s institute review board and was as follows:"
[P26] Step 1 | template: "1) Recruiting: {Population} were recruited via {channels}, with interested participants selecting their preferred time slots using {tool}.{fn}"
[P27] Steps 2-6: consent, reaction test, anchored practice + rationale, main rounds, collection, length, reward | template: "2) Informed consent and demographics: Before starting, ... (all questions optional). 3) Reaction time test: ... similar to {benchmark}{fn} [n]. 4) Practice rounds: ... The first round had {best}, and the second round had {worst}. These were shown as the best and worst cases to give participants clear reference points. 5) Main rounds: ... shuffled via a latin square. 6) Collection: ... Each session lasted about {t} minutes. Participants were entered into a raffle for a {$} ... and the highest scorer received the same as a reward."
### III-D Hardware - system table + manipulation check of spike accuracy
[P28] Table pointer > spike validation | template: "System specifications are provided in Table II. The duration of the {X} thrown was recorded by the game’s log system. For the {l1}, {l2} and {l3} spikes, all three conditions show means of {m1}, {m2}, and {m3}, respectively. Standard deviations range from {a} - {b} ns. Minimum and maximum values are close to the target values – differences are {p}% for {cond} and approximately 0% for the others."
### IV ANALYSIS - roadmap + open data
[P29] Section roadmap + data footnote | template: "This section summarizes participant demographics and provides an analysis of player experience and performance. The complete dataset, including all session folders, is available online for reference and analysis.{fn}"
### IV-A Demographics - sample description
[P30] N > table + statistic legend > µ/σ inline > literature comparison | template: "A total of {N} players participated in the study. Table III summarizes their demographics. Values are means with standard deviations in parentheses. The average participant age was approximately {a} years old (µ = {m}, σ = {s}), ranging from {min} to {max} years old, with the majority identifying as male ({p}%). ... Average reaction times were quick (µ = {m} ms, σ = {s}), typical of experienced gamers [n]."
### IV-B Player Performance - score then accuracy, read from figures
[P31] Subsection roadmap with order rationale (broad > low-level) | template: "This subsection first analyzes {DV1}, which gives a broad view of {construct}, followed by {DV2} which provides a more low-level measure of {construct}."
[P32] "1) Score:" figure, axes, reading, contrast | template: "1) {DV}: Figure {n} shows the average {DV} for all users averaged across all rounds for different conditions. The y-axis is the {DV} and the x-axis is the {IV}, with data colored by {factor}. In the graph, {DV} appears unaffected by {low level} for any {factor}. However, for {critical cond}, performance declines at both {l2} and even more at {l3}, while {others} do not have a similar effect."
[P33] "2) Accuracy:" reuses Fig. 2 format, defines DV, "similar trends" | template: "2) {DV}: Figure {n} shows the {DV} vs. {IV} with the same statistics as in Figure {m}, but with the y-axis as {definition}, as a percent. This graph demonstrates similar trends for {DV} as for {prev DV}, where {cond} reduce {DV} at {levels}, while {others} show little impact on {DV}."
### IV-C Player Experience - QoE, acceptability, mapping, modeling
[P34] Subsection roadmap incl. model comparison | template: "This subsection analyzes the effects of {IV1} and {IV2} on player-reported QoE ({construct}) and acceptability at the end of each round. A QoE model was developed using our data and compared to a model derived from previous user studies."
[P35] "1) Quality of Experience (QoE):" define, figure, reading, "This suggests" vs performance | template: "At the end of each round, users provided an assessment of {construct} (1-low to 5-high), which we call QoE. Figure {n} shows the QoE analysis, with the same statistics as in Figure {m} but for player-reported QoE. From the graph, players reported degraded QoE for {conds}. This suggests that although {X} do not have much impact on player performance (see Figures {a} and {b}), these spikes are still noticeable and degrade QoE, although less so than {critical case}."
[P36] "2) Acceptability:" figure, axes with binning, statistic, thresholds | template: "Figure {n} shows the relationship between {A} and their corresponding {B}. The x-axis is {X} (in {w} unit bins) and the y-axis is {Y}. Each point is the mean value averaged across all rounds shown with a 95% confidence interval. From the graph, rounds with a QoE above {a} were always acceptable, whereas those with a QoE below {b} were nearly always unacceptable, with a sharp change ... in-between."
[P37] Model introduction (display equation follows) | template: "The {Y} versus {X} relationship appears {shape}, and can be modeled with the function:"
[P38] Parameter gloss + fit | template: "where {k} controls the slope and {x0} is the midpoint. The {shape} model has a steep slope, with k = {v} and a high R2 of {r}."
[P39] Mapped figure + rounded % readings per level | template: "Using this function and the reported QoE scores, Figure {n} shows a mapping of acceptability replacing the y-axis (QoE) in Figure {m}. From the graph, {l1} are generally always acceptable, except when {cond} where they are unacceptable about {p}% of the time. For {l2} during {cond}, acceptability drops to about {p}% ... {l3} ... are almost never acceptable ..."
[P40] "3) QoE Modeling:" observation > "therefore" model choice > equation | template: "We observed that QoE trends in our study are {shape} and strongly depend on {factor}. We therefore developed separate {type} models of average QoE for each {factor} – {levels} – using {IV} as the independent variable. Our models are given by:"
[P41] Parameter gloss | template: "where x denotes the {IV} and a and b are parameters derived from our data."
[P42] Fit comparison: per-condition vs pooled vs prior model > table | template: "For {IV}, the per-action {type} models fit the mean QoE values well, with R2 values of {r1} for {l1}, {r2} for {l2}, and {r3} for {l3}. In contrast, a combined {type} model that pools all actions performs much worse, with an R2 of {r}. We also fit the {type} model from {Authors} [n] ..., but found that it was not a good fit for our data (R2 = {r} where slope = {s} and intercept = {i}). These values are summarized in Table {N}."
### V DISCUSSION - two-paragraph synthesis + implication
[P43] Synthesis > interpretation > "Together ... confirm" > perception nuance | template: "{X} during high-impact events, such as {e}, affect both performance and player experience. {X} while {e} had the strongest impact, lowering {DVs} as magnitude increased. In contrast, ... This suggests that while {A}, {B}. Together, these results confirm that {claim}, with {X} during critical actions (e.g., {e}) impacting {DVs} much more than ... (e.g., {e2}). This may be expected for {A}, but our results also demonstrate this holds for {B} – i.e., {gloss}."
[P44] Modeling implication > design implication | template: "Since {X} depends upon {factor}, our per-{factor} QoE models capture these effects better than models derived for {general}. This suggests that monitoring {A} independently of {factor} does not as effectively predict QoE as does monitoring {B}. Correspondingly, treatments in the game or game system that seek to ameliorate the impact of {X} could take corrective action based on {intent} (e.g., {example})."
### VI LIMITATIONS - actions, mechanics, genre, frame rate
[P45] Scope of manipulated actions + real-world spike sources | template: "Our study focused on {X} during {k} specific in-game player actions: {list}. While these represent core actions in {genre} games, many other in-game actions, such as {list}, ... could also be affected by {X}. According to our preliminary testing, {X} in commercial {genre} games are often encountered during {causes}. These spikes may not always happen during {critical events} but can still degrade the quality of experience."
[P46] Simplified mechanics + consequence | template: "We designed our study around the core mechanics of an {genre} game – {list}. Most commercial {genre} games include additional mechanics, such as {list}, which could influence ... Our study used {choice}, but {alternatives}, particularly {case}, may be more sensitive to {X}. Also, our {element} did not {behavior} – {gloss} – unlike {commercial}. In a scenario with {alt}, {consequence} ..."
[P47] Genre limit + hedged transfer | template: "Additionally, our study focused only on {genre} games. Other genres, such as {list}, may experience {X} differently. However, our findings do suggest {factors} are relevant to understanding and predicting the effect of {X}, and games with actions with similar {properties} to those in our game could show similar effects."
[P48] Parameter choice justified + caveat | template: "Our study used {value} because it reflects current state-of-the-art {platform} performance, which makes the study more futureproof as {trend}. It is possible that {DV} may differ for {other values}."
### VII CONCLUSION - context, numeric recap, results, future work
[P49] Context restated > purpose > method | template: "{X} can occur in games due to {causes}, affecting how smooth a game feels and how well players perform. This study examines how these spikes impact player experience and performance in a {genre} ({ABBR}) game when they occur during {condition}. Using a custom {genre} game, {Name}, we designed and conducted a user study assessing the effects of {X} during {condition} while keeping experimental conditions consistent across independent variables."
[P50] Numeric design recap | template: "A total of {N} participants each played {n} {duration} rounds of {Name} at a fixed {fps}. {X} were introduced during {k} different in-game events – {list} – at {k} {X} magnitudes ({levels}). Objective data on player performance (e.g., {DVs}) and subjective data on player QoE (e.g., {measures}) were collected to assess the impact of these spikes."
[P51] Results recap > headline > model claim | template: "The results show that {X} while {e} reduce {DVs}, with stronger effects as {IV} increases. {X} during {others} did not impact player performance but still degraded QoE, ... This shows that when {X} happens during a game matters, not just how severe it is, and that {nuance}. Our per-action QoE models capture these effects better than models derived for {general} {X}."
[P52] Future work: three "could" directions with concrete examples | template: "Future work could focus on reducing the impact of {X} by {approach}, such as {example}. Other future work could study how {X} affect actions in other game genres, such as {g1}, where {mechanism}, or {g2}, where {mechanism}. Another approach could try to prevent {X} during important gameplay moments by {approach}."

## 3. Signature phrasing
**Section openers**
- "To investigate the effects of event-based frametime spikes in a FPS game, we conducted a user study using our custom game Lead Rush." [P12]
- "This section summarizes participant demographics and provides an analysis of player experience and performance." [P29]
- "This subsection first analyzes player score, which gives a broad view of player performance, followed by accuracy which provides a more low-level measure of performance." [P31]
- "This subsection analyzes the effects of frametime spikes and action on player-reported QoE (visual smoothness) and acceptability at the end of each round." [P34]
- "Games continue to influence numerous advances in computer technologies, with developments in hardware and software improving both player experience and performance [1]." [P2]
- "Frametime spikes during high-impact events, such as targeting, affect both performance and player experience." [P43]

**Paragraph openers**
- "Previous studies have looked at the effects of frametime variation on player performance and experience [4]–[7]." [P3]
- "Our study focuses on the effects of frametime spikes during specific game events in a FPS game, in contrast to earlier work..." [P4]
- "Since player input relies on real-time visual cues, especially in fast-paced FPS games, framerates and frametime variability significantly impact player experience and performance." [P6]
- "Some studies have examined how network jitter – which affects frametime variation – affects QoE in cloud gaming." [P9]
- "Our study examines the impact of large frametime variations, known as stutters or spikes, in a FPS game." [P11]
- "For our study, Lead Rush was instrumented to introduce controlled frametime spikes during several game events." [P18]
- "We designed our study around the core mechanics of an FPS game – aiming, shooting, and movement in combat with a single enemy." [P46]

**Transitions**
- "However, a high average frame rate alone is insufficient as fluctuations in frame rate can disrupt gameplay and degrade the overall experience [3]." [P2]
- "Although the effects of frametime spikes in general have been studied, the effects of frametime spikes that occur as a player tries ... remain unexplored." [P3]
- "Although these techniques help with variation in framerate, they cannot mitigate the effects of large frametime spikes." [P8]
- "Unlike past research that studied frametime spikes that occurred independently of in-game events, we focus on the effects of frametime spikes that are triggered..." [P11]
- "We therefore developed separate exponential models of average QoE for each action – reload, mouse speed, and on target – using spike magnitude as the independent variable." [P40]
- "Together, these results confirm that the impact of frametime spikes depends upon when they occur..." [P43]
- "Correspondingly, treatments in the game or game system that seek to ameliorate the impact of frametime spikes could take corrective action..." [P44]

**Introducing figures/tables**
- "Figure 2 shows the average player scores for all users averaged across all rounds for different conditions." [P32]
- "The y-axis is the score and the x-axis is the frametime spike magnitude, with data colored by action." [P32]
- "Figure 3 shows the accuracy vs. spike magnitude with the same statistics as in Figure 2..." [P33]
- "Figure 4 shows the QoE analysis, with the same statistics as in Figure 2 but for player-reported QoE." [P35]
- "The x-axis is the QoE rating (in 0.5 unit bins) and the y-axis is the percent that users found rounds with that QoE acceptable." [P36]
- "Each point is the mean value averaged across all rounds shown with a 95% confidence interval." [P36]
- "Using this function and the reported QoE scores, Figure 6 shows a mapping of acceptability replacing the y-axis (QoE) in Figure 4." [P39]
- "Table III summarizes their demographics. Values are means with standard deviations in parentheses." [P30]
- "Table IV shows mean frametime spike count taken across all users and all rounds, with min, max and standard deviation." [body sentence, P# not captured]
- "System specifications are provided in Table II." [P28] / "These values are summarized in Table V." [P42]

**Reporting results and numbers**
- "In the graph, player performance appears unaffected by 75 ms frametime spikes for any action." [P32]
- "However, for frametime spikes during targeting, performance declines at both 225 ms and even more at 675 ms..." [P32]
- "This graph demonstrates similar trends for accuracy as for score, where frametime spikes during targeting reduce player accuracy at 225 ms and 675 ms..." [P33]
- "From the graph, players reported degraded QoE for frametime spikes during targeting at 75 ms..." [P35]
- "From the graph, rounds with a QoE above 4 were always acceptable, whereas those with a QoE below 2 were nearly always unacceptable..." [P36]
- "For frametime spikes of 225 ms during targeting, acceptability drops to about 20% and degrades for all actions by about 10%." [P39]
- "Frametime spikes during targeting at 675 ms are almost never acceptable, and even when they happen during other actions, degrade acceptability by about 25%." [P39]

**Statistical reporting**
- "The average participant age was approximately 20 years old (µ = 20.4, σ = 2.7), ranging from 18 to 24 years old..." [P30]
- "Average reaction times were quick (µ = 194.5 ms, σ = 78.9), typical of experienced gamers [14]." [P30]
- "The sigmoid model has a steep slope, with k = 3.47 and a high R2 of 0.998." [P38]
- "For spike magnitude, the per-action exponential models fit the mean QoE values well, with R2 values of 0.99 for reload, 0.93 for mouse speed..." [P42]
- "In contrast, a combined exponential model that pools all actions performs much worse, with an R2 of 0.51." [P42]
- "...but found that it was not a good fit for our data (R2 = −0.01 where slope = -0.004 and intercept = 4.0)." [P42]
- "For the 75 ms, 225 ms and 675 ms spikes, all three conditions show means of 75.0 ms, 225.0 ms, and 675.0 ms, respectively." [P28]
- "Minimum and maximum values are close to the target values – differences are 0.007% for reload 75 ms and approximately 0% for the the others." [P28]

**Describing the game/system**
- "Lead Rush1 is a FPS game developed in Unity 2023 to run at ultra-high frame rates (1500 frame/s)." [P13] ("1" = footnote marker)
- "It features procedural animations, positional audio, and a configurable experimental harness for data collection, extended with a logging system to record performance metrics." [P13]
- "Enemies are red floating orbs that require 5 hits to destroy." [P14] / "After an orb is destroyed, a new one respawns in 100 milliseconds." [P14]
- "The game detects hits via hitscan, not propagated projectiles, and provides a green laser pointer to assist the player with aiming." [P16]
- "Players earn 10 points per hit and 100 points per kill but lose 100 points per avatar death." [P17]
- "To throw a frametime spike of a fixed size, the game calculates the duration of the main loop and then runs a busy loop..." [P18]
- "1) Reload (expected low impact). When enabled, a frametime spike occurs when a weapon reload is initiated..." [P19]
- "selected based on pilot tests (75 ms was “just noticeable”, 675 ms was “just playable” and 225 ms was and in-between “medium”)" [P19]

**Describing procedure/participants/hardware**
- "The user study procedure was approved by our university’s institute review board and was as follows:" [P25]
- "1) Recruiting: Students were recruited via relevant mailing lists and an official Discord play testing channel..." [P26]
- "These were shown as the best and worst cases to give participants clear reference points." [P27]
- "This provided a baseline for the full range of the QoE slider instead of evolving ratings based on the order in which spikes were encountered." [P27]
- "5) Main rounds: After the practice rounds, participants completed the 15 main rounds and 3 control rounds, shuffled via a latin square." [P27]
- "Each session lasted about 30 minutes." [P27] / "Participants were entered into a raffle for a $15 USD Amazon eGift card and the highest scorer received the same as a reward." [P27]
- "• Rate the visual smoothness of the round (Very Choppy) 1 to 5 (Very Smooth), via a slider." [P23]
- "The complete dataset, including all session folders, is available online for reference and analysis.5" [P29]

**Citing prior work**
- "Klein et al. [4] studied variable frame timing (VFT), where frame intervals fluctuate." [P6] / "They found that large deviations affected motion smoothness but had minimal impact beyond perception." [P6]
- "Liu et al. [3] examined quality of experience by artificially increasing CPU load to induce frametime variations in the FPS game Valorant." [P7]
- "Tokey et al. [9] used high refresh rate displays to evaluate the effects of framerate up to 500 frame/s on FPS games." [P7]
- "Watson et al. [6] found G-Sync improved player performance in Battlefield 4, an FPS game." [P8]
- "Xu et al. [8] built a QoE model from four user studies across 11 games, considering framerates and frametime variations." [P10]
- "Similar findings were reported for VR cloud FPS games, where network jitter and RTT were found to be key predictors of QoE [12]." [P10]
- "We also fit the linear model from Xu and Claypool [8] that predicted QoE for random frametime variation..." [P42]

**Hedging/limiting**
- "This suggests that although frametime spikes triggered by mouse speed and weapon reload do not have much impact on player performance..." [P35]
- "...these spikes are still noticeable and degrade QoE, although less so than spikes that happen at more sensitive times, like when targeting." [P35]
- "This may be expected for player performance, but our results also demonstrate this holds for player perception of visual smoothness..." [P43]
- "This suggests that monitoring spike magnitudes independently of player action does not as effectively predict QoE..." [P44]

**Limitations**
- "Our study focused on frametime spikes during three specific in-game player actions: reloading, fast mouse movement, and targeting an enemy." [P45]
- "According to our preliminary testing, frametime spikes in commercial FPS games are often encountered during loading processes..." [P45]
- "Our study used a single fully-automatic weapon, but different weapon types, particularly those requiring precise aiming, may be more sensitive to frametime spikes." [P46]
- "Also, our enemy did not shoot back – it only moved toward the player before exploding – unlike opponents in may FPS games." [P46]
- "However, our findings do suggest player action and game task are relevant to understanding and predicting the effect of frametime spikes..." [P47]
- "It is possible that the degradation to visual smoothness may differ for lower frame rates." [P48]

**Future work**
- "Future work could focus on reducing the impact of frametime spikes by smoothing performance or adjusting gameplay mechanics..." [P52]
- "Other future work could study how spikes affect actions in other game genres, such as racing games..." [P52]
- "Another approach could try to prevent frametime spikes during important gameplay moments by separating out visually-disruptive system tasks during high-impact actions like aiming and shooting." [P52]

**Conclusion closers**
- "A total of 38 participants each played 20 one-minute rounds of Lead Rush at a fixed 500 frame/s." [P50]
- "The results show that frametime spikes while targeting reduce accuracy and score, with stronger effects as spike magnitude increases." [P51]
- "This shows that when a frametime spike happens during a game matters, not just how severe it is..." [P51]
- "Our per-action QoE models capture these effects better than models derived for action-independent frametime spikes." [P51]

**Abstract sentences**
- "Frametime spikes can disrupt gameplay in first-person shooter (FPS) games, affecting both performance and player experience." [P1]
- "This paper examines how spikes during specific game events impact players." [P1]
- "We developed a custom FPS game that maintains a steady 500 frames/s while inducing frametime spikes during weapon reloading, fast mouse movement, or targeting." [P1]
- "Thirty-eight (38) participants played the game in a user study, providing both performance data and user-reported visual smoothness." [P1]
- "These results suggest that both the relative timing and size of frametime spikes matter in FPS gameplay." [P1]
- "Per-action models better account for average QoE when spikes happen, (independent of action)." [P1]

## 4. Figures and tables
- Fig. 1 | III-A (p. 2) | screenshot | first-person view: red orb enemy, yellow arc on top screen edge, rifle with muzzle flash, stone pillars; no overlays or labels | two parts: title fragment "Lead Rush screenshot." + full sentence ("The enemy is the red orb in front of the player, indicated by the yellow arc at the top."), final period | "Figure 1 shows a screenshot of Lead Rush. Hit markers appear on successful hits (yellow) and enemy destructions (red), though these are not shown in the figure." (body sentence, P# not captured) | beside the game description.
- Table I | III-B | round-configuration table (not cropped) | practice/main/control rounds x event x magnitude | "User study round configuration": fragment, no final period | "...as summarized in Table I." [P19] | near its reference.
- Table II | III-D | system-spec table (not cropped) | hardware/software | fragment + sentence: "System for user study. Data was collected using NVIDIA GeForce Experience (v3.28.0.412 - Experimental)." | "System specifications are provided in Table II." [P28] | n/a.
- Table III | IV-A (p. 4) | one-row booktabs table | Users, Age, Gender (♂30 ♀5 ☿3), Gaming Skill (1-5), FPS Skill (1-5), Reaction Time (ms); cells "mean (SD)"; bold two-line headers, scale/unit non-bold in parentheses | "Participant demographics.": fragment + period | "Table III summarizes their demographics. Values are means with standard deviations in parentheses." [P30] | floated at top of column directly above the "A. Demographics" heading, i.e., before its reference.
- Table IV | III (p. 4) | descriptive table | spike count per round: mean, min, max, SD over all users and rounds | "Frametime spike count statistics per round.": fragment + period | "Table IV shows mean frametime spike count taken across all users and all rounds, with min, max and standard deviation." (P# not captured) | p. 4 next to Table III.
- Fig. 2 | IV-B (p. 4) | line + marker chart (matplotlib default look, full box frame, no grid) | x "Spike Magnitude (ms)", linear axis ticked only at 0, 75, 225, 675; y "Score" 0-2500; one series per action: No Spike black circle, Reload red square, Mouse speed blue diamond, On Target green triangle; all lines start at the shared 0 ms point; points slightly dodged; means with capped 95% CI bars; legend inside, lower-left | title fragment + stats sentence: "Score for frametime spikes during different actions. Values are means with 95% confidence intervals as error bars." | "Figure 2 shows the average player scores for all users averaged across all rounds for different conditions." [P32] | same page as its reference.
- Fig. 3 | IV-B (p. 4) | same as Fig. 2, y = accuracy (%) | "Accuracy for frametime spikes during different actions. Values are means with 95% confidence intervals as error bars." | "Figure 3 shows the accuracy vs. spike magnitude with the same statistics as in Figure 2..." [P33] | same page.
- Fig. 4 | IV-C (p. 5) | same as Fig. 2, y = QoE (1-5) | "QoE for frametime spikes for different actions. Values are means with 95% confidence intervals as error bars." ("for" replaces "during") | "Figure 4 shows the QoE analysis, with the same statistics as in Figure 2 but for player-reported QoE." [P35] | same page.
- Fig. 5 | IV-C (p. 5) | black points joined by a dotted line, capped 95% CI bars | x "QoE" 1.0-5.0 in 0.5 bins; y "Fraction Acceptable" 0.0-1.0; fitted sigmoid NOT overlaid | short "Y versus X" fragment, period, no stats sentence: "Fraction acceptable versus QoE." | "Figure 5 shows the relationship between users’ acceptability ratings and their corresponding QoE scores." [P36] | same page.
- Fig. 6 | IV-C (p. 5) | same as Fig. 2, y "Mapped Acceptability" 0-1 | "Mapped acceptability versus frametime spikes for different actions. Values are means with 95% confidence intervals as error bars." | "Using this function and the reported QoE scores, Figure 6 shows a mapping of acceptability replacing the y-axis (QoE) in Figure 4." [P39] | same page.
- Table V | IV-C (p. 5) | booktabs model table | Condition, a, b, R2 (italic a, b); Reload 4.26/-0.00050/0.99; Mouse speed 4.25/-0.00057/0.93; On target 3.83/-0.00159/0.91; dashed rule; All (combined) 4.02/-0.00084/0.51 | "Exponential models of QoE (smoothness) for spike magnitude.": fragment + period | "These values are summarized in Table V." [P42] | after its reference.
- Equations (2) | IV-C | display equations: sigmoid acceptability with k, x0 [P37-P38]; per-action exponential QoE(x) with a, b [P40-P41] | each introduced by a sentence ending in ":" and followed by a "where ..." paragraph.
- Conventions: IEEE labels "Fig. N:" (below figure) and "TABLE N:" (Roman numerals, above table); body text spells "Figure N", plural "(see Figures 2 and 3)"; every figure is referenced and described in prose.

## 5. Numbers, units and statistics conventions
- Spike magnitudes: integer ms with a space, unit repeated on each value: "75 ms, 225 ms, and 675 ms" [P4]; one decimal in the validation: "75.0 ms, 225.0 ms, and 675.0 ms" [P28].
- Frame rate: "frame/s" ("500 frame/s", "1500 frame/s", "60 frame/s") with "frames/s" also used [P1, P48]; never "fps", since FPS means first-person shooter. Refresh rate: "50-165 Hz" [P8].
- Time: "ms" for frametimes but "100 milliseconds" spelled out in the game description [P14]; "0.75 seconds", "about 2 seconds", "about 30 minutes", "one-minute rounds"; "nanosecond precision" in prose, "ns" in values ("0.05 - 104 ns").
- Game units spelled out: "4 to 6 Unity meters", "3.1 meters per second", "1.3 degrees per frame", "750 rounds/minute fire rate", "31 shots", "2.5 and 3.5 Unity units".
- Counts: words in narrative ("three game events", "two practice", "four user studies"), digits in design and scoring ("3 spike events", "5 hits", "15 main rounds and 3 control rounds", "20 rounds", "38 players", "11 games"); the abstract opens with "Thirty-eight (38) participants".
- Percent attached to the number: "79%", "about 10%", "0.007%", "about 90%"; approximations with "about", "approximately", "around", "nearly always", "almost never".
- Ranges: "18 to 24 years old", "between 0.9 and 1.1", hyphen "50-165 Hz", spaced hyphen "0.05 - 104 ns".
- Descriptives: text "(µ = 20.4, σ = 2.7)", unit on the mean only "(µ = 194.5 ms, σ = 78.9)", one decimal; tables "20.4 (2.7)" with the legend "Values are means with standard deviations in parentheses."
- Scales: "(Very Choppy) 1 to 5 (Very Smooth)", "on a scale from 1 (low) to 5 (high)", "(1-low to 5-high)", headers "Gaming Skill (1-5)".
- CIs: always 95%, drawn as error bars: "Values are means with 95% confidence intervals as error bars."; in prose "shown with a 95% confidence interval".
- Model fit: "a high R2 of 0.998", "R2 values of 0.99 for reload, 0.93 for mouse speed, and 0.91 for on-targeting", "(R2 = −0.01 where slope = -0.004 and intercept = 4.0)", "k = 3.47"; table gives a to 2 decimals, b to 5, R2 to 2.
- Tests, effect sizes, significance: none (no p, F, t, χ2, η2, d). "significantly" appears once, non-statistically ("frametime variability significantly impact player experience" [P6]); differences worded as "declines", "reduce", "little impact", "much worse", "strongest impact".
- Acronyms: FPS defined in the abstract, again in P2 and P49; QoE defined in P4 and again in the run-in "1) Quality of Experience (QoE):" [P35]; VFT defined; RTT and VR/AR left undefined. URLs go in footnotes (game, Navmesh, Slottr, Human Benchmark, dataset).
- Punctuation: spaced en dash for asides ("Frametime spikes or stutters – large deviations from target frametimes – can..."); "e.g.," and "i.e.," inside parentheses; serial comma used inconsistently.

## 6. Notable absences (things this paper never does)
- No inferential statistics: no ANOVA, t-test, p-value, effect size, post-hoc test or "statistically significant"; every comparison comes from mean ±95% CI plots and R2 values.
- No numbered RQs, hypotheses or bulleted contribution list; never says "to the best of our knowledge", "novel" or "first".
- No exclusions, outlier handling, data cleaning, power analysis or justification of N = 38.
- Demographics, skill ratings and reaction times are collected but never used as covariates or for subgroups.
- Round length is never given in Methodology (only "about 20 short game rounds" [P4] and "20 one-minute rounds" [P50]).
- Only one non-data figure (the game screenshot): no apparatus photo, no procedure timeline, no harness architecture diagram.
- No overlay of the fitted sigmoid on Fig. 5; no CIs on model parameters; models are fit to condition means, not to individual ratings.
- No qualitative or free-text player feedback.
- No "our previous work" or "we [N]": the authors' own papers are cited in third person ("Tokey et al. [9]", "Xu and Claypool [8]").
- No subsections in Discussion; no closing summary paragraph in Analysis; no acknowledgments in the extraction.
- No bold or italic emphasis in running prose; lists are inline "1) ..." except the two questionnaire bullets.
- Not fully copy-edited ("playing two practice during which", "225 ms was and in-between", "the the others", "may FPS games", "is used navigation", "indicated players felt"). Imitators should not copy these slips.

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Title = "<two-word claim> - The Impact of <specific X> in <genre> Games", in Title Case with a spaced hyphen (e.g., "Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games").
2. Abstract = one 7-sentence paragraph with no citations or statistics, in this order: problem ("... can disrupt gameplay in first-person shooter (FPS) games, affecting both performance and player experience.") > "This paper examines how ..." > "We developed a custom FPS game that ..." > "{Number-word} ({N}) participants played the game in a user study, providing both ..." > "Results show that ..., while ..." > "These results suggest that ..." > model sentence.
3. Introduction = exactly 4 paragraphs: context then a "However," problem; prior work [a]–[b] + en-dash definition + "Although ... remain unexplored"; "Our study focuses on ..., in contrast to earlier work that ..." with game name, events, levels in ms, "about 20 short game rounds", "(e.g., score, accuracy)" and a closing modeling sentence; a one-sentence roadmap "The rest of this paper is organized as follows: Section II ...; ...; and Section VII summarizes our conclusions and suggests possible future work."
4. Related work = two lettered subsections with a shared stem ("Frametime Variation and Adaptive Displays", "Frametime Variation and Cloud Games"); each study written as "{Surname} et al. [N] {studied|examined|used|evaluated|built} ..." + "They found/observed/confirmed that ..."; self-citations in third person; end with a positioning paragraph "Our study examines ... Unlike past research that ..., we focus on ... We also develop a QoE model ... and compare it to ...".
5. Methodology = one-sentence opener "To investigate the effects of {X} in a FPS game, we conducted a user study using our custom game {Name}." then A Game Description, B Modifications for Experiments, C User Study Procedure, D Hardware. Every game mechanic gets a number + unit (hits to destroy, respawn ms, m/s, rounds/minute, magazine size, reload seconds, points), and Hardware closes with a manipulation check (achieved spike means to one decimal, SD range in ns, min/max deviation in %).
6. Conditions are an inline numbered list "1) {Name} (expected low impact). When enabled, a frametime spike occurs when ..."; every threshold, cooldown and level is justified by "determined through a pilot study" or pilot anchors ("just noticeable", "just playable", in-between "medium"); state the base frame rate and how the 0 ms control works.
7. Procedure = numbered run-in steps after "The user study procedure was approved by our university’s institute review board and was as follows:" ("1) Recruiting:", "2) Informed consent and demographics:", "3) Reaction time test:", "4) Practice rounds:", "5) Main rounds:", "6) Collection:"), including best/worst-case practice anchors with their rationale, Latin-square order, "Each session lasted about 30 minutes." and a USD raffle reward.
8. The results section is titled "ANALYSIS" and opens "This section summarizes participant demographics and provides an analysis of ..." with a dataset-online footnote. Subsections run Demographics > Player Performance > Player Experience, each opening "This subsection (first) analyzes ...". Each measure gets a run-in label ("1) Score:", "2) Accuracy:", "1) Quality of Experience (QoE):", "2) Acceptability:", "3) QoE Modeling:").
9. Every figure paragraph = "Figure N shows ..." + an axis sentence ("The y-axis is ... and the x-axis is ..., with data colored by action.") + a reading ("In the graph, ..." / "From the graph, ...") + "This suggests that ..."; later figures in the same format say "with the same statistics as in Figure 2, but ..."; readings use rounded numbers ("about 20%") and never p-values.
10. Plots show means with 95% CI error bars against the manipulated level on a linear x-axis ticked only at the tested levels ("Spike Magnitude (ms)"), one color+marker line per condition (black No Spike circle, red Reload square, blue Mouse speed diamond, green On Target triangle), all starting at the shared 0 ms point. Caption: "<DV> for frametime spikes during different actions. Values are means with 95% confidence intervals as error bars." Tables use booktabs with bold headers and units in parentheses.
11. QoE pipeline: 1-5 smoothness + Yes/No acceptability > fraction acceptable vs QoE in 0.5 bins > sigmoid fit "with k = 3.47 and a high R2 of 0.998" > map QoE to acceptability > per-condition exponential models vs pooled model vs a prior published model, with R2 written as "R2 values of 0.99 for reload, 0.93 for mouse speed, and 0.91 for ..." and a "Condition | a | b | R2" table with a dashed rule above "All (combined)". Descriptives are "(µ = 20.4, σ = 2.7)" in text and "mean (SD)" in tables.
12. Back matter: Discussion = 2 paragraphs ("This suggests that ...", "Together, these results confirm that ...", then "Correspondingly, ... could take corrective action based on ... (e.g., ...)"). LIMITATIONS is a separate section of 4 paragraphs (actions, mechanics, genre, frame-rate choice), each ending in may/could/"It is possible that". CONCLUSION = 4 paragraphs: context > numeric recap "A total of 38 participants each played 20 one-minute rounds ..." > "The results show that ..." > "Future work could ... Other future work could ... Another approach could ...".
