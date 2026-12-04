# Anatomy: Latency Can Kill: Precision and Deadline in Online Games (C-Conf-2010_precision-deadline-mmsys)

## 1. Study type and thinking process
- Study type: model + measurement study (controlled bot-vs-bot experiments in a modified open-source game) with a system/implementation component (BZFlag source changes). Empirical follow-up to the authors' own position paper [3]. No human participants. MMSys 2010 full paper, 8 pages, two-column ACM, 7 references.
- Research questions / goals: no RQs or hypotheses are labeled. Verbatim goals: "This paper describes game genres and player actions and revisits the proposed precision-deadline model to provide a clear point of reference through which to view player actions. The paper also provides experimental data to support the proposed precision-deadline model." [P8]; "Our approach to evaluate and empirically validate our precision-deadline model (Section 4) and insights (Section 5) was to modify an open source, online game to allow for controlled precision-deadline experiments over a range of latencies." [P34]. The two "insights" work as hypotheses: "For a given game action, the higher the precision required the greater the impact of latency on performance." [P31]; "For a given game action, the tighter the deadline the greater the impact of latency on performance." [P33]. Inferred RQ: does latency hurt performance more for actions that need higher precision and have tighter deadlines?
- Motivation chain:
  - Context: network growth "has spurred the development of online games" and widened genre variety [P2].
  - Problem: on the best-effort Internet, bitrate and loss are handled, so delay "remains as the primary bottleneck for online game performance" [P3]; latency spans "10s of milliseconds into the 100s of milliseconds and even 1 second" [P4].
  - Narrowing: setup, synchronization and transition phases are immune and only play is vulnerable [P5]; demands differ across and even within genres [P6].
  - Gap: specific games have been studied, but "knowledge about the effects of latency on classes of games and about the effects of latency on different player actions is lacking" [P1]; the folk 100 ms threshold ignores genre [P13].
  - This paper: revisits the model from "our position paper [3]" and grounds it in a perspective-based classification (avatar/omnipresent x first/third person) [P7, P8, P14].
  - Approach: modify BZFlag so that tank size = precision, bullet speed = deadline, plus per-tank induced latency; "Hours of experiments" [P8].
  - Findings: smaller tanks and faster bullets "were generally more affected by latencies", but player variance can outweigh latency [P9].
  - Implications: game designers (latency compensation), network designers (QoS), players (connection choices) [P10, P60]; next step is latency compensation [P61].
- Design decisions (decision | reason given | quote):
  - Bots only, no humans | remove skill differences | "in order to decrease differences in performance that might be caused by differences in skill" [P45]
  - BZFlag as testbed | open source third person avatar game that is still played | "met our criteria for game selection" + "an average of 20 servers with 2+ players" [P35]
  - Score = kills - deaths | evenly matched bots score zero, so differences come from latency | "any observed differences in scores between players can be attributed to differences in latencies" [P36]
  - Precision = tank size; deadline = bullet speed | one game knob per model axis | "Smaller tanks are a smaller target requiring more precision to hit" / "Faster bullets reached their targets more quickly and so had tighter deadlines" [P39]
  - Bot firing threshold cut from 1/2 to 1/8 tank length | bots played poorly with small tanks | "produced better bot performance at all bullet speeds and reasonable performance even with small tank sizes" [P40]
  - Millisecond timer added | native timing too coarse (fidelity still bounded by the ~60 Hz engine) | "insufficient for our measurement purposes" [P41]
  - LatencyManager proxy lags only shot messages | real games detect collisions on the trusted server | "Since our intent was to explore the effects of latency for more typical game architectures, only shooting messages were lagged." [P43]
  - Six-hour 1v1 pilot tests | check the code changes first | "pilot tests used to validate our code changes" [P44]
  - 8 bots in 4 teams of 2 | enough action, uncrowded map, tournament norm | "Eight is also a common limit for online, FPS game tournaments." [P45]
  - Two-hour games | between-tank variance levels off by 2 h (Fig 12); short-vs-long trade-off | "Thus, two-hours was chosen as the test duration for all subsequent tests." [P47]
  - Binary increments around defaults | defaults assumed balanced | "Assuming BZFlag had been balanced for fair and fun gameplay in its latest incarnation" [P48]
  - Latency levels 0/100/500/1000 ms | each level tied to a meaning or a citation | "A latency of 500 milliseconds provides a measurable degradation for third person avatar games [5]." [P49]
  - Extreme combinations (0.25x, 4x) at 1000 ms | look for interaction | "in order to observe any compound effects" [P52]
- If a user study: not one (no humans). The bot-experiment equivalent: IVs = induced latency on one tank (0, 100, 500, 1000 ms; the other 7 tanks at 0) crossed with tank size (precision: 0.25x, 0.5x, default, 2x, 4x) or bullet speed (deadline: same multipliers). These run as two one-factor sweeps, plus a 2x2 of the extremes at 1000 ms (Tables 3-4). DVs: score (kills - deaths), with hit rate and shots fired also recorded; per-tank hit fraction is used to choose game duration; no QoE measure. Each condition is a separate 2-hour game, compared within the game against 7 unlagged bots in 4 teams of 2 (pilots: 6 h, 1v1; duration probes up to 12 h). Hardware: only "machines that more than met the modest hardware requirements" [P50]. Not reported: repetitions per condition, counterbalancing, exclusions. Not applicable: questionnaires, practice, recruitment, compensation.
- Analysis performed, in order (descriptive only): (1) pilot tables of Hit%, Kills, Deaths and Score (Tables 1-2, inside 6.2); (2) per-tank hit fraction vs duration with a line through the means, used to choose 2 h (Fig 12, 6.4); (3) factor table (Table 3); (4) Results: score vs latency by tank size (Fig 13), then by bullet speed (Fig 14), then the 2x2 extremes table (Table 4). Claims rest on the visual "fan" of lines and on the table corners. There are no tests, CIs, error bars or fitted parameters.
- Scoping and hedging: the verbs are "support" (abstract [P1], conclusions [P59]), "generally support" [P9] and "suggests" [P51]; only the intro says "validate" [P10]. Caveats: variance "can, at times, be more pronounced than the effects of latency itself" [P9]; the classification "really only provides tendencies" [P58]; "individual games may vary" [P22]. Method limits are stated inline in Methods: 15 ms fidelity [P41], shot-only lag [P43], assumed balance [P48]. The paper generalizes from 8 bots in one game to "online games" and three stakeholder groups, and never flags the gap between bots and humans.

## 2. Section-by-section move map
### 0 Abstract - one funnel paragraph: context, gap, contribution, validation, utility
[P1] Funnel abstract: growth -> latency harm -> depends on game type and actions -> gap -> classification -> precision/deadline foundation -> experiments -> stakeholders | template: "The growth in {X} has been accompanied by {Y}. While {Y} perform well under many {conditions}, {problem} can often degrade {performance}. The precise impact ... depends upon {A} and {B}. While {narrow case} has been studied, knowledge about {broad case} is lacking. This paper presents {contribution}. The foundation of {contribution} are {units}, each of which is defined by {props}. Experiments with controlled {factors} support the {contribution}. This {contribution} should prove useful for {S1}, {S2} and {S3} themselves as they {activity}."
### 1 Introduction - funnel from network growth to the precision-deadline model; preview results, utility, roadmap
[P2] Context/growth with a history arc (Doom on a LAN in the 1990s -> thousands online today) | template: "The growth in {availability and capacity of X} has spurred the development of {Y}. Correspondingly, {Y} have seen an equivalent growth in {Z}. While early {Y} featured {past}, today {present}."
[P3] Problem: best-effort Internet; bitrate and loss are handled, delay remains | template: "The best-effort nature of the Internet poses several challenges for {app} – there are no guarantees of {A}, {B} or even {C}. ... The lack of {D}, manifesting as {symptom}, remains as the primary bottleneck for {performance}."
[P4] Quantify latency by access type (LAN, WLAN, dialup, cable/DSL, continent); one summary citation; stakes | template: "Previous studies have empirically determined {bounds} for {types}. Typical {T} latencies, for example, are {value}. ... Overall latencies can, thus, vary from {low} into {high} [N]. This delay ... can severely degrade {performance} and ruin the fun for the players."
[P5] Concession/narrowing: non-play phases are insensitive | template: "Fortunately, not all {interactions} are sensitive to latency. In particular, {games} go through phases, where {list}. None of these phases are sensitive to latency. However, upon completion of the above phases, {game} proceeds to the {phase} where {players} ... are vulnerable to network latencies."
[P6] Contrast across genres (three-clause parallel), then within a genre | template: "A {genre1} requires {demand1}, a {genre2} requires {demand2}, while a {genre3} requires {demand3}. Even within a single genre, not all games are the same. For example, one {genre} may have {A}, while another may require {B}."
[P7] Own prior model as the explanation; extreme examples; link to the classification | template: "Not all {actions} are equally tolerant to latency. Some actions such as {X} are greatly impacted by latency, while other actions such as {Y} tend to be less sensitive to latency. To explain these differences, our position paper [N] proposed {model} based on two properties core to each {action}: {P1} and {P2}."
[P8] "This paper" + approach (game, knobs, hours of experiments) | template: "This paper describes {A} and revisits {model} to provide {B}. The paper also provides experimental data to support {model}. To provide this support, {game} was modified to allow {measurement} with controlled, known amounts of {factor}. ... {P1} and {P2} were emulated by changing the {knob1} (affecting {P1}) and {knob2} (affecting {P2})."
[P9] Results preview + caveat | template: "The results presented in this paper generally support the idea that {claim}. Games that had {higher P1} (through {knob1}) and games that had {tighter P2} (through {knob2}) were generally more affected by {factor} than {others}. However, it should be noted that {caveat}."
[P10] Contribution claim + inline numbered stakeholder list | template: "This paper clarifies {X} by {Y}. The results presented in the paper validate {model} ... The results presented in this paper are useful for: 1) {S1}, so they may {benefit}; 2) {S2}, to {benefit}; and 3) {S3} themselves, enabling {benefit}."
[P11-P12] Roadmap: one sentence of semicolon-separated clauses (P12 opens with a footnote-URL artifact) | template: "The rest of this article is organized as follows: Section 2 presents {X}; Section 3 describes {Y}, with the goal of {Z}; ...; Section 7 presents the results of the experiments; and Section 8 highlights our conclusions and mentions some possible future work."
### 2 [Game Classification, heading not extracted, inferred] - interaction model x perspective
[P13] Refute a folk belief; name the two classification factors | template: "A common conception among {group} is that {belief} [N], regardless of {dimension}. However, as not all {X} have the same {Y}, it follows that {factor} does not and should not effect all {X} equally. ... These two factors, {F1} and {F2}, provide the basis for {classification}."
[P14] Define class 1 (Avatar), its perspectives and genre examples; screenshots | template: "Our game classification, based on [N], broadly organizes games into either the {A} model or the {B} model. In the {A} model, {definition}. ... {genres} are all examples of game genres that have an {A} interaction model. ... For reference, Figure 1 is a screen shot of {game} showing {class}, while Figure 2 is a screen shot of {game} showing {perspective}."
[P15] Define class 2 (Omnipresent) in parallel | template: "In the {B} model, the player has the ability to {definition}. ... {genres} are examples of game genres with the {B} interaction model. Figure 3 is a screen shot of {game} showing {class}, while Figure 4 shows a screenshot of {game}, also with {class}."
### 3 [Game Phases, inferred] - isolate the play phase as the only latency-sensitive phase
[P16] Lead-in to the bullet list | template: "{Games} go through phases that differ both in {A} and in {B}. Although {variation}, fundamental phases common to most {games} include:"
[P17] Bullet: Setup | template: "• {Phase} – During the {Phase} phase, {activity}. For instance, in a {genre}, {example}. In a {genre}, {example}. ... Thus, the {Phase} phase is marked by {traffic} and is not significantly affected by latency."
[P18] Bullet: Synchronization | template: "• {Phase} – After the {prior} phase but before {next}, many games {action}. For example, {example}. The {Phase} phase is generally marked by {bitrate} ... Players do not interact at all during {Phase} and so are unaffected by latency."
[P19] Bullet: Play, declared the core subject | template: "• {Phase} – During the {Phase} phase, {activity}. For example, ... The {Phase} phase is generally characterized by {traffic}. It is during the {Phase} phase that {effects} are of most interest and it is the core subject of this paper."
[P20] Bullet: Transition | template: same bullet frame, ending "Players do not interact during the {Phase} phase and so are unaffected by network latency."
[F5-txt] (body text that extraction moved into the caption list; position inferred) Walk through a measured traffic trace phase by phase | template: "Figure 5 depicts an example of {data} during {phases} for the {platform} game {game}, a {genre} where {desc} (a screenshot is shown in Figure 6). During the {Phase} phase, {..}. During the {Phase} phase, {..}. ..."
[P21] Phase length varies by game | template: "The length and frequency of each phase depends upon {X}. For example, {A} or {B} directly determine {C}."
### 4 [Player Actions: Precision and Deadline, inferred] - taxonomy of play-phase actions on two axes
[P22] Break the play phase into actions per genre; summary figure; caveat | template: "The {phase} of a game can be further categorized by {X}. For example, in {genre} the two most common types of {X} are {A} and {B}, with {A} {gloss} and {B} {gloss}. Similarly, ... Figure 7 summarizes {X} for {genres}. It should be noted that {caveat}. For example, ..."
[P23] Define the two axes, each with a named-game example | template: "Across all genres, {X} vary along two primary axes, {D} and {P}. {D} is {definition}, that is {restatement}. For example, in {game} {D} for {action} is {instance}. {P} is {definition}. For example, in {game} {P} is {instance}."
[P24] Disparity across genres, within a genre and within a game; weapon gradient | template: "Different {X} have disparate {D} and {P} requirements. This disparity can be observed across {L1}, within {L2} and even within {L3}. For example, {action} generally has {req}, implying that {consequence}. However, ... can vary with {Z}. For example, {a} requires ..., {b} relaxes both ..., and {c} imposes relatively lower ..."
[P25] Compare two actions on both axes | template: "{Action1} in {genre1} requires {req} but has a relatively looser {D} requirement than does {action2}, implying {consequence}. ... are similar player actions, but have different {P} ... However, the two interactions often have comparable {D} requirements since {reason}."
[P26] Footnote 2: exposition uses genres, which map onto the classification | template: "For clearer exposition, this section uses {A} rather than {B} introduced in Section 2. This can be directly translated to {B}, as appropriate."
[F8-txt] (moved into the caption list) Describe the taxonomy figure: axes first, then placements | template: "Figure 8 shows a taxonomy of {X} along the {P} and {D} axes. The x-axis is {D} and the y-axis is {1-P} (indicated as 1 - Precision). The {item1} has {..}, {item2} has {..}, {item3} has {..}."
[P27] General rule read off the plane | template: "In general, the further an action is from the origin in the {P}-{D} plane, the less the impact that latency has on {performance}. Thus, {A} and {B} are sensitive to latency, while {C} and {D} are less sensitive to latency."
### 5 [Latency and Player Actions, inferred] - mechanism and the two insights
[P28] Explain the client-server loop; deal with the "host" exception | template: "Most modern-day games run on {architecture} typically with {detail}. When a player performs an action, the client sends {..}. The server processes {..}. The client then renders {..} and the process repeats. Note, in cases where {exception}, {..}. This is still fundamentally {architecture}, in-spite of {surface view}."
[P29] Latency delays every action; the two properties decide the impact | template: "All {actions} in this {architecture} are delayed by {latency}. If {condition}, the player is not only aware of {delay} ..., but {delay} can also degrade {performance}. How much {X} is impacted by the latency is determined by the {D} and {P} requirements of a given {action}."
[P30] Run-in "Precision." thought experiment on Fig 9(a)/(b) | template: "Precision. Consider a {action} where {scenario}, depicted in Figure 9. With a {high-P instance} (see Figure 9(a)), for example a {weapon}, ... resulting in a miss. However, when {low-P instance} (see Figure 9(b)), such as a {weapon}, ... enabling the player to score a hit."
[P31] Insight 1 as a one-sentence paragraph | template: "This example illustrates our first insight: For a given game action, the higher the {P} required the greater the impact of latency on performance."
[P32] Run-in "Deadline." thought experiment on Fig 10(a)/(b) | template: "Deadline. Consider a {genre} where a player must {task}, as depicted in Figure 10. ... When the {D} is tight as in Figure 10(a), {..}. However, when the {D} is loose as in Figure 10(b), {..}."
[P33] Insight 2 as a one-sentence paragraph | template: "This example illustrates our second insight: For a given game action, the tighter the {D} the greater the impact of latency on performance."
### 6 [Methodology, inferred] - approach and game choice, then one subsection per design question
[P34] One-sentence approach statement that points back to Sections 4-5 | template: "Our approach to evaluate and empirically validate our {model} (Section 4) and {insights} (Section 5) was to modify an open source, online game to allow for controlled {X} experiments over a range of {factor}."
[P35] Game selection, class, description, popularity evidence (footnoted URLs) | template: "The game {G}, a {description}, met our criteria for game selection. As per the genre classification in Section 2, {G} is a {class}. Players {actions}, as depicted in Figure 11. ... {G} is still popular in the online community, with an average of {N} servers with {M}+ players when sampled during {time}."
### 6.1 Player Performance - define and justify the metric
[P36] Metric formula; why differences can be attributed to latency; secondary measures; typical rates | template: "The performance of a player is measured in terms of the {metric}, calculated as {formula}. {Players} are all evenly matched ... and generally accrue a score of zero under {baseline}. Thus, any observed differences in {metric} between players can be attributed to differences in {factor}. The {m2} and {m3} were recorded, as well. As a rough approximation of {X}, ... {rate} is about {v} with {m2} of about {v}."
[P37] Footnotes 3-4 (origin of the name; stats URL) | template: "The name {G} originates from “{expansion}.” {URL}"
### 6.2 Modifications - code changes, surprises found in testing, validation
[P38] Numbered goals, inline | template: "The goals of our game modifications were 1) {goal1}, and 2) {goal2}."
[P39] One game knob per model axis; verification | template: "{P}, {gloss}, was controlled by changing the {knob}. {Mechanism}, and vice versa for {opposite}. {D}, {gloss}, was controlled by changing the {knob}. ... Changes to the code were verified visually and via log messages."
[P40] Problem seen in testing, fixed empirically | template: "In the course of testing these modifications, it was observed that {problem}. In {G}, {rule}. By default, {default}. After careful experiments, it was determined that {new value} produced better {X} at all {Y} and reasonable {X} even with {Z}."
[P41] Timer precision added; fidelity bound stated | template: "The granularity of {X} in {G} was insufficient for our measurement purposes. New {functionality} that allowed {precision} was added. However, since {constraint} (about {v}), the fidelity of {induced factor} is only within about {v}."
[P42] Named class; modified method | template: "A new class called a {Class} was added to the code to act as {role}, {function}. The original {Class::method()} in the code was modified to invoke the {Class} to {action}, if necessary."
[P43] Initial plan revised after code inspection; realism argument; trade-off | template: "The initial intent had been to {plan}. However, testing and code inspection determined that {finding}. For our experiments, {consequence}. Since {risk}, most online games {practice}. Since our intent was to {goal}, only {X} were lagged. {Trade-off sentence}."
[P44] Pilot validation via Tables 1-2 | template: "Tables 1 and 2 depict some of the results from pilot tests used to validate our code changes. Table 1 shows the result of a {duration}, {config} baseline test where {condition}. After {duration}, {outcome}. Table 2 shows ... After {duration}, {outcome}."
### 6.3 Baseline - the fixed game configuration
[P45] Configuration plus three reasons | template: "Our baseline had {N} {players} (also known as {term}), divided into {k} competing teams of {m} players each. Only {X} were used, as opposed to {Y}, in order to {reason}. {N} {players} provided {benefit} without {drawback}. {N} is also a common limit for {context}."
### 6.4 Duration - choose game length empirically
[P46] State the decision and its trade-off | template: "{G} can be played without {X}, so a decision needed to be made as to {Y}. Short {Z} are preferred, if possible, since {reason}. Long {Z}, however, {reason}."
[P47] Read Fig 12 (encoding first), then decide | template: "Tests with the baseline game were run for durations of up to {N} hours, depicted in Figure 12. Each cluster represents {..} and each dot shows {..}. A line connects {..}. From the figure, {observation}. {Observation}. Thus, {value} was chosen as the test duration for all subsequent tests."
### 6.5 Factors - levels and their justification
[P48] Binary increments centred on the defaults | template: "Assuming {G} had been balanced for {X}, the experiments were designed to investigate {Y}. Thus, the baseline values had the default {P} and {D} with binary increments (both higher and lower) used for all factors."
[P49] Justify each latency level with a meaning or citation; point to Table 3 | template: "For induced latency values, a latency of {v1} represents {meaning}. A latency of {v2} is approximately {meaning} [N]. A latency of {v3} provides {meaning} [N]. A latency of {v4} is considered {meaning} [N] ... Table 3 presents the factors used in the experiments."
[P50] Hardware sufficiency in one sentence | template: "All games were run on machines that more than met the modest hardware requirements for {G}, easily allowing {N} {players} to play at once with no noticeable performance degradation."
### 7 Results - precision, then deadline, then combinations
[P51] Fig 13 walk-through: purpose -> axes -> data point -> lines -> baseline variance -> shape -> interpretation | template: "Figure 13 shows the analysis of the data to evaluate {F1} and {F2}. The x-axis is {X} (in {unit}) induced, and the y-axis is {Y} ({formula}). Each data point is {..}. The trend lines are for {..}. With no {F1} (0 on the x-axis) {..}. For {F1} above 0, there is a general “fan” shape ..., with {group1} on the bottom and {group2} on the top. This shape suggests that {interpretation}."
[F14-txt] (moved into the caption list) Same template for Fig 14, opened with "As before,". Its last sentence repeats P51's precision wording word for word, a copy slip | template: "Figure 14 shows the analysis of the data to evaluate {F1} and {F3}. As before, the x-axis is {..}, the y-axis is {..} and each data point is {..}. The trend lines are for {..}. For {F1} above 0, there is again a general fanning of the trend lines ... This shape suggests that ..."
[P52-P53] Compound-effect run; table laid out to mirror Fig 8; read-off | template: "Combinations of {knob2} and {knob1} were run for the extremes ({v1} and {v2} for each) in order to observe any compound effects. For each run, {condition}. Table 4 presents the results, setup to align with Figure 8 in that {mapping}. From the table, {observation}."
[P54] Residue of the Table 4 header ("Tank Size (precision)"), an extraction artifact rather than prose.
### 8 Conclusions - re-walk the argument; findings, utility, ongoing work
[P55] Restate context and bottleneck | template: "With the growth in {X} has come the proliferation in {Y}. Since most {Y} have {property} and are somewhat resistant to {Z}, {latency} is often the primary bottleneck for {performance}."
[P56] Restate phases | template: "However, not all {interactions} are equally sensitive to latency. In particular, {phases} are quite resistant to {latency}. Unfortunately, the {phase}, where {..}, can be quite vulnerable to {latency}."
[P57] Restate genres, prior work and the classification | template: "Within the {phase}, different {genres} are impacted differently by {latency}. For example, {..}. Previous work [N] has looked at {X}. This paper provides a general model for {Y} based on a classification that emphasizes {F1} ({a} or {b}) and {F2} ({c} or {d})."
[P58] Hedge the classification; restate the model | template: "However, this {classification} really only provides tendencies for {X}. Even within a single {genre} not all actions are uniform since, for example, {..}. The exact effects of {latency} on {games} depends upon two properties core to each {action}: {P} and {D}. Actions with higher {P} and tighter {D} are more sensitive to latencies than actions with lower {P} and looser {D}."
[P59] Restate method and result | template: "To validate the proposed {model}, {game} was modified to enable measurement of {metric} with controlled amounts of {factor}. Modifications of {knob1} and {knob2} allowed for variation in {P} and {D}. Hours of experimental data shows {finding}. Overall, these results provide quantifiable data that support the {model}."
[P60] Stakeholder utility (mirrors P10) | template: "The work presented here should be useful for {S1} {doing}, {S2} {doing}, and {S3} {doing}."
[P61] Ongoing work; expected effect on Fig 8; caveat | template: "Our ongoing work studies how {model} is impacted by {technique}. {Technique} are designed to {purpose} by {mechanism}. In general, {technique} should {shift} of Figure 8, but {caveat}."

## 3. Signature phrasing
**Section openers**
- "The growth in availability and capacity of access networks to the home has spurred the development of online games." [P2]
- "A common conception among game players is that network latencies below 100 milliseconds are essential for unimpaired game play" [P13]
- "Online games go through phases that differ both in the player’s interactions with the game and in the network traffic that is generated." [P16]
- "Most modern-day games run on a client-server architecture typically with a single, authoritative server that handles the game logic." [P28]
- "Our approach to evaluate and empirically validate our precision-deadline model (Section 4) and insights (Section 5) was to modify an open source, online game" [P34]
- "With the growth in network capacities and broadband access to the home has come the proliferation in development and deployment of multi-player, online games." [P55]
**Paragraph openers**
- "Fortunately, not all forms of player-to-game interactions are sensitive to latency." [P5]
- "The play phase, arguably the most important and interesting aspect of online games, has different types of interactions between the player and the game." [P6]
- "Across all genres, player actions vary along two primary axes, deadline and precision." [P23]
- "Different player actions have disparate deadline and precision requirements." [P24]
- "Precision. Consider a shooting action where the player targets an opponent moving across the field of view from left to right, depicted in Figure 9." [P30]
- "In the course of testing these modifications, it was observed that smaller tank sizes made the bots perform particularly poorly." [P40]
- "The initial intent had been to add latency for all packets sent to/from the server for a particular node." [P43]
- "BZFlag can be played without an end-game condition, so a decision needed to be made as to how long to run each game." [P46]
**Transitions**
- "However, upon completion of the above phases, the online game proceeds to the play phase where players actually interact with the game world" [P5]
- "Even within a single genre, not all games are the same." [P6]
- "This example illustrates our first insight: For a given game action, the higher the precision required the greater the impact of latency on performance." [P31]
- "However, testing and code inspection determined that BZFlag clients determine whether or not bullets collide with their tanks." [P43]
- "Thus, two-hours was chosen as the test duration for all subsequent tests." [P47]
- "The rest of this article is organized as follows: Section 2 presents our game classification based on player perspective" [P11]
**Introducing figures/tables**
- "For reference, Figure 1 is a screen shot of Doom 3 showing an Avatar interaction model with a first person perspective" [P14]
- "Figure 7 summarizes the primary player actions for the Play phase of different game genres (FPS, RTS, Sports, and Racing)." [P22]
- "The x-axis is the deadline requirement and the y-axis is the imprecision (indicated as 1 - Precision)." [F8-txt]
- "Tables 1 and 2 depict some of the results from pilot tests used to validate our code changes." [P44]
- "each dot shows the hit fraction on the y-axis for a single tank during that game." [P47]
- "Figure 13 shows the analysis of the data to evaluate latency and precision." [P51]
- "The x-axis is the latency (in milliseconds) induced, and the y-axis is the score (kills-deaths)." [P51]
- "As before, the x-axis is the latency, the y-axis is the score and each data point is the score achieved by the player" [F14-txt]
- "align with Figure 8 in that actions that are the most sensitive to latency (high precision and tight deadlines) are in the bottom left" [P53]
**Reporting results and numbers**
- "After six hours, the scores and hit percentage are nearly the same." [P44]
- "After six hours, player 2 has a substantially higher score and better hit percentage." [P44]
- "From the figure, durations less than one hour have noticeably more variance across tanks than higher durations." [P47]
- "For latencies above 0, there is a general “fan” shape depicted by the trend lines from left to right" [P51]
- "This shape suggests that the games that have actions that require more precision (i.e. smaller tanks) are more affected by latency" [P51]
- "From the table, actions that have a higher precision and tighter deadline (bottom left) result in a lower score for the lagged player" [P53]
**Statistical reporting** (no inferential statistics anywhere; this is the closest wording)
- "With no induced latency (0 on the x-axis) the scores for the player vary, caused by the variance in performance across all tanks." [P51]
- "Game durations of two-hours and above have little difference in the hit-fraction of the tanks." [P47]
- "A line connects the average hit fraction for each cluster." [P47]
- "the kill and/or death rate is about 1.5 per minute with a hit rate of about 25%." [P36]
**Describing the game/system**
- "a free online multiplayer 3D tank battle game, met our criteria for game selection." [P35]
- "Players command a single tank shown with a third person camera, driving around a fixed-size map and shooting opposing tanks, as depicted in Figure 11." [P35]
- "BZFlag is still popular in the online community, with an average of 20 servers with 2+ players when sampled during the late morning" [P35]
- "Precision, the accuracy required for an action, was controlled by changing the tank size." [P39]
- "A new class called a LatencyManager was added to the code to act as a proxy between the bots and the server" [P42]
- "In the Avatar model, the player interacts with the game through a single representative character" [P14]
**Describing procedure/participants/hardware**
- "Our baseline had eight computer-controlled tanks (also known as bots), divided into four competing teams of two players each." [P45]
- "Only these uniform, computer-controlled tanks were used, as opposed to human-controlled tanks, in order to decrease differences in performance" [P45]
- "Changes to the code were verified visually and via log messages." [P39]
- "Since our intent was to explore the effects of latency for more typical game architectures, only shooting messages were lagged." [P43]
- "For each run, the lagged tank was given the extreme latency of 1000 milliseconds." [P52]
- "All games were run on machines that more than met the modest hardware requirements for BZFlag" [P50]
**Citing prior work**
- "To explain these differences, our position paper [3] proposed a novel categorization of the effects of latency on different player actions" [P7]
- "Overall latencies can, thus, vary from 10s of milliseconds into the 100s of milliseconds and even 1 second for some Internet connections [6]." [P4]
- "Our game classification, based on [7], broadly organizes games into either the Avatar model or the Omnipresent model." [P14]
- "A latency of 100 milliseconds is approximately the tolerable threshold measured for some first person shooter games [1]." [P49]
- "Previous work [3] has looked at the relative impact of latency across game genres." [P57]
- "Previous studies have empirically determined the lower bounds for network latency for different types of networks." [P4]
**Hedging/limiting**
- "The results presented in this paper generally support the idea that game actions are affected differently by latency depending upon their precision and deadline requirements." [P9]
- "However, it should be noted that the variance in player performance can, at times, be more pronounced than the effects of latency itself." [P9]
- "However, this game classification really only provides tendencies for the effects of latency on the specific game." [P58]
- "It should be noted that individual games may vary in the quantities of each type of interaction." [P22]
- "Assuming BZFlag had been balanced for fair and fun gameplay in its latest incarnation" [P48]
**Limitations** (inline in Methods only)
- "the fidelity of induced latencies is only within about 15 milliseconds." [P41]
- "but makes the distant opponent slow to react to closer players." [P43]
- "Long games, however, minimize any variance that might be caused by startup conditions." [P46]
**Future work**
- "Our ongoing work studies how the precision-deadline model is impacted by latency compensation techniques." [P61]
- "In general, latency compensation techniques should shift game actions further from the origin (bottom left) of Figure 8" [P61]
**Conclusion closers**
- "Hours of experimental data shows lagged players fighting with small tanks (higher precision) and fast bullets (tighter deadline) have lower scores" [P59]
- "Overall, these results provide quantifiable data that support the precision-deadline model." [P59]
- "The work presented here should be useful for online game designers choosing latency compensation techniques, network designers seeking to provide appropriate QoS for online games" [P60]
**Abstract sentences**
- "While online games perform well under many network conditions, Internet delays can often degrade online game performance." [P1]
- "knowledge about the effects of latency on classes of games and about the effects of latency on different player actions is lacking." [P1]
- "The foundation of the game classification are player actions, each of which is defined by its precision and deadline requirements." [P1]
- "Experiments with controlled amount of precision, deadline and latency support the classification." [P1]
- "This classification of games should prove useful for game designers, network engineers and game players themselves as they build and play on tomorrow’s networks." [P1]

## 4. Figures and tables
Overall: 6 screenshots, 4 concept diagrams, 4 data plots, 4 tables, all single-column width. Concept figures (Figs 1-10) fill Sections 2-5; data appear only from Section 6 on. Page numbers come from the crops; placement is estimated as on or after the page of first mention.
- Fig 1 | Sec 2 | screenshot (Doom 3), no annotation | game image | "Doom 3, An Avatar Game with a First Person Perspective." Title-Case fragment "{Game}, An {Class} Game with a {Perspective}.", final period | "For reference, Figure 1 is a screen shot of Doom 3 showing an Avatar interaction model with a first person perspective" | p2, same page as first mention (est.)
- Fig 2 | Sec 2 | screenshot (Madden NFL) | game image | "Madden NFL, An Avatar Game with a Third Person Perspective." same pattern | "while Figure 2 is a screen shot of Madden NFL showing a third person perspective" | p3, after first mention
- Fig 3 | Sec 2 | screenshot (Warcraft III) | game image | "Warcraft III, An Omnipresent Game Featuring Real-Time Strategic Resource Management." | "Figure 3 is a screen shot of Warcraft III showing the Omnipresent interaction model with an aerial perspective" | p3
- Fig 4 | Sec 2 | screenshot (Simcity 4) | game image | "Simcity 4, An Omnipresent Game Centered on Construction and Simulation." | "Figure 4 shows a screenshot of Simcity 4, also with an Omnipresent interaction model and an aerial perspective" | p3
- Fig 5 | Sec 3 | time-series line plot (gnuplot) | x "Time (Seconds)" 0-180, y "Bitrate (Kbps)" 0-450; one red trace; green dashed arrows plus text labels mark Setup/Synchronization/Transition/Play | "Example of Game Phases (Untold Legends)." fragment, game in parentheses, period | "Figure 5 depicts an example of the network traffic during game phases for the Sony PSP game Untold Legends" | p4
- Fig 6 | Sec 3 | screenshot (Untold Legends) | game image | "Screenshot of Untold Legends, an Avatar Model, Third Person Perspective Game." | parenthetical "(a screenshot is shown in Figure 6)" | p4
- Fig 7 | Sec 4 | concept diagram: 3-column graph | models (Avatar, Omnipresent) -> genres (FPS, RPG, Sports, Racing, RTS, CMS) -> actions (Movement/Explore, Shooting/Combat, Inventory, Build), color-coded edges, rounded boxes, Comic-Sans-like font | "Primary Player Actions during the Play Phase of Different Game Genres." | "Figure 7 summarizes the primary player actions for the Play phase of different game genres" | p5
- Fig 8 | Sec 4 | conceptual 2-D plane, no tick values | x "Deadline", y "1 - Precision"; shaded rectangles for Avatar First Person / Avatar Third Person / Omnipresent; labeled dots colored by class (red/blue/green) | "Taxonomy of Different Player Actions along the Precision and Deadline Axes." | "Figure 8 shows a taxonomy of the different player interactions along the precision and deadline axes." | p5; cited again for the Table 4 layout and in future work
- Fig 9 | Sec 5 | two-panel (a)/(b) schematic (not viewed; per text: solid vs dashed opponent outline, target circle) | precision thought experiment | "(a) Targeting Opponent with High Precision Weapon. (b) Targeting Opponent with Low Precision Weapon." Title-Case sentence per panel | "depicted in Figure 9. With a high precision weapon (see Figure 9(a))" | p5
- Fig 10 | Sec 5 | two-panel (a)/(b) schematic of build time with and without latency (not viewed) | deadline thought experiment | "(a) Constructing a Building with a Tight Deadline. (b) Constructing a Building with a Loose Deadline." | "When the deadline to complete the building is tight as in Figure 10(a)" | p6
- Fig 11 | Sec 6 | screenshot (BZFlag) | game image | "BZFlag, A Third Person Avatar Game in which Players Drive a Tank and Shoot Opposing Tanks." | "as depicted in Figure 11" | p6
- Table 1 | Sec 6.2 | small table with full grid | Player, Hit%, Kills, Deaths, Score; 2 rows; integer percent "26%"; signed scores "+337"/"-337" | "Six-Hour 1-vs-1 Control Test. Neither player is lagged." Title-Case fragment + sentence-case sentence | "Table 1 shows the result of a six-hour, 1v1 baseline test where neither player is lagged." | p7
- Table 2 | Sec 6.2 | same layout | same columns | "Six-Hour 1-vs-1 Latency Test. Player 1 is lagged." | "Table 2 shows the result of a six-hour, 1v1 baseline test where player 1 is lagged by 1000 milliseconds." | p7
- Fig 12 | Sec 6.4 | strip/scatter + mean line (gnuplot, grayscale) | grey "+" per tank at each duration, black mean markers joined by a dashed line; x "Duration (hours)" 0-12, y "Hit Fraction" 0-0.5; no error bars | "Hit Percentage versus Duration." "{Y} versus {X}." (caption says Percentage; axis and text say fraction) | "Tests with the baseline game were run for durations of up to 12 hours, depicted in Figure 12." | p7
- Table 3 | Sec 6.5 | factor/level table (no crop; per text: latency 0/100/500/1000 ms, size and speed multipliers) | factors x values | "Experimental Factors and Values." | "Table 3 presents the factors used in the experiments." | page unknown
- Fig 13 | Sec 7 | line plot with markers (gnuplot, grayscale) | x "Latency (msec)" with points at 0/100/500/1000, y "Score (kills - deaths)" -350 to 50; one series per tank size (.25x, .50x, default, 2x, 4x), each with its own marker and dash; legend inside, lower left; points joined by segments that the text calls "trend lines"; no error bars | "Score versus Latency for Different Precision Requirements (i.e. Tank Sizes)." | "Figure 13 shows the analysis of the data to evaluate latency and precision." | p7
- Fig 14 | Sec 7 | same design as Fig 13, series = bullet speeds (not viewed) | score vs latency | "Score versus Latency for Different Deadline Requirements (i.e. Bullet Speeds)." | "Figure 14 shows the analysis of the data to evaluate latency and deadline." | p8
- Table 4 | Sec 7 | 2x2 score matrix | tank size (precision) x bullet speed (deadline) at the extremes, oriented like Fig 8 with the most sensitive cell at bottom left | "Scores for Combinations of Precision (i.e. Tank Size) and Deadline (i.e. Bullet Speeds). In all cases, the lagged tank has a latency of 1000 milliseconds." | "Table 4 presents the results, setup to align with Figure 8" (sentence split by a footnote in the extraction) | page unknown

## 5. Numbers, units and statistics conventions
- Latency is always "milliseconds" in prose, digits, no thousands comma: "lagged by 1000 milliseconds" [P44], "A latency of 100 milliseconds" [P49]. Never "ms"; the axis label is "Latency (msec)".
- Ranges use informal plurals: "from 10s of milliseconds into the 100s of milliseconds and even 1 second" [P4]; "can add 100s of milliseconds of latency" [P4].
- Rough values use "about", "approximately", "roughly": "roughly a lower bound of approximately 50 milliseconds" [P4]; "(about 3.5 seconds)" [P40]; "(about 60 times per second)" [P41]; "only within about 15 milliseconds" [P41].
- Rates and percents: "about 1.5 per minute with a hit rate of about 25%" [P36]; table cells "26%", "32%"; column header "Hit%".
- Counts: words for small counts in prose ("eight computer-controlled tanks", "four competing teams of two players each" [P45]), but digits also appear ("easily allowing 8 bots" [P50]; "20 servers with 2+ players" [P35]).
- Durations: hyphenated words, "a six-hour, 1v1 baseline test" [P44], "two-hours was chosen" [P47] (hyphenated even as a noun); digits for 12: "up to 12 hours" [P47].
- Fractions in words: "one-half a tank length", "one-eighth the tank length" [P40]. Multipliers: "(0.25x and 4x for each)" [P52]; legend ".25x", ".50x", "default", "2x", "4x"; "binary increments (both higher and lower)" [P48].
- Notation: "1v1" in prose vs "1-vs-1" in captions; "bot-vs-bot" [P36]; "kills-deaths" [P51] vs axis "kills - deaths"; signed table scores "+337"/"-337".
- Axis labels are "{Variable} ({unit})": "Latency (msec)", "Bitrate (Kbps)", "Time (Seconds)", "Duration (hours)", "Score (kills - deaths)"; unitless "Hit Fraction".
- "i.e." takes no comma and sits in parentheses: "(i.e. smaller tanks)" [P51]; captions "(i.e. Tank Sizes)".
- Abbreviations are defined at first use: "First person shooter (FPS) games, role-playing games (RPGs)" [P14]; "Quality of Service (QoS)" [P10].
- Statistics: none. No mean ± SD, CIs, tests, p-values, effect sizes or run counts. "significantly" appears once, in a non-statistical sense: "is not significantly affected by latency" [P17].
- Comparative words carry the results: "substantially higher score" [P44], "noticeably more variance" [P47], "little difference" [P47], "nearly the same" [P44], "generally more affected" [P9].

## 6. Notable absences (things this paper never does)
- Never uses "we" or "us" (0 occurrences); has 18 "our" and 7 "this paper"; actions are passive.
- No Related Work or Background section; only 7 numeric references, each cited once or twice, all inline; never "X et al.".
- No user study: no human players, demographics, IRB, questionnaires, QoE/MOS or subjective data.
- No inferential statistics, CIs, error bars, SDs, regression equations, R² or repetition counts.
- No labeled RQs or hypotheses, no contributions bullet list, no "In this paper, we".
- No Discussion, Limitations or Threats-to-validity section; caveats are embedded in Methods.
- No absolute tank sizes or bullet speeds (multipliers only), no BZFlag version, no CPU/OS specs.
- No color in result plots, no plot titles, no multi-panel data figures; color appears only in concept figures and the Fig 5 trace.
- No equations, algorithm boxes or code listings (class and method names appear only in prose).
- No "To the best of our knowledge"; "novel" appears once, for the prior model [P7].

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Zero "we"/"us". The agent is "This paper" (~7 uses) or "our {approach|baseline|intent|game modifications}" (~18 "our"); procedures go in agentless passive ("was modified", "was controlled", "it was observed that", "it was determined that", "was chosen").
2. The abstract is one paragraph of 8 sentences, with no numbers, in this order: growth -> "While {X} perform well under many ..., {Y} can often degrade ..." -> "The precise impact ... depends upon ..." -> gap "While ... has been studied, knowledge about ... is lacking." -> "This paper presents ..." -> "The foundation of ... are ..." -> "Experiments with controlled ... support the ..." -> "... should prove useful for {S1}, {S2} and {S3} themselves as they ...".
3. The introduction (~11 paragraphs) funnels: growth -> best-effort Internet -> latency numbers per access-network type with one citation -> "Fortunately, not all ..." -> genre contrasts -> "our position paper [N] proposed" -> "This paper describes ... The paper also provides experimental data ..." -> preview with "generally support" + "However, it should be noted that ..." -> "useful for: 1) ...; 2) ...; and 3) ..." -> one-sentence semicolon roadmap "The rest of this article is organized as follows: Section 2 ...; ...; and Section N ...".
4. No Related Work section. Use ≤ ~10 numeric references, each cited inline where a fact or parameter needs support, especially one cited sentence per factor level ("A latency of {N} milliseconds {meaning} [k]."). Self-cite as "our position paper [3]" or "Previous work [3]"; never "X et al.".
5. Build the concepts before any experiment: (a) a two-class classification ("In the {A} model, ..."), each class shown by screenshots captioned "{Game}, An {Class} Game ..."; (b) phases as "• {Phase} – During the {Phase} phase, ..." bullets, each ending with its latency sensitivity; (c) a two-axis taxonomy figure with each axis defined as "{Axis} is the ..., that is ..." + "For example, in {named game} ...".
6. Call testable claims "insights" and derive them from thought experiments: a run-in heading ("Precision." / "Deadline."), a "Consider a ..." scenario walking a two-panel (a)/(b) schematic, then a one-sentence paragraph "This example illustrates our {first|second} insight: For a given game action, the {higher the precision required|tighter the deadline} the greater the impact of latency on performance."
7. Methods: open with one sentence "Our approach to evaluate and empirically validate ...", then numbered subsections that each settle one design question (Player Performance, Modifications, Baseline, Duration, Factors). Give every choice an explicit reason ("in order to ...", "Since our intent was ..."). Name code entities (LatencyManager, ServerLink::send()), state fidelity limits ("only within about 15 milliseconds") and show pilot-validation tables before results. End empirical choices with "Thus, {value} was chosen as the {parameter} for all subsequent tests."
8. Factor levels are binary multiples of the game default ("binary increments (both higher and lower)": 0.25x, 0.5x, default, 2x, 4x). Latency levels are 0/100/500/1000 ms, each justified in its own "A latency of {N} milliseconds ..." sentence, closed by "Table 3 presents the factors used in the experiments."
9. Results paragraphs follow a fixed order: "Figure N shows the analysis of the data to evaluate {A} and {B}." -> axes ("The x-axis is ... (in milliseconds) ..., and the y-axis is ... ({formula}).") -> "Each data point is ..." -> "The trend lines are for ..." -> behavior at 0 -> shape ("a general “fan” shape") -> "This shape suggests that ...". The sibling figure reuses the order with "As before," and "again". Results are descriptive only: no tests or error bars, just "substantially higher", "noticeably more variance", "little difference", "nearly the same".
10. Numbers and units: spell out "milliseconds" in prose, with digits and no comma ("1000 milliseconds"), never "ms". Use "msec", "Kbps" and "(hours)" only in axis labels, as "{Variable} ({unit})". Use "about"/"approximately" for rough values; words for small counts and durations ("eight", "six-hour", "two-hours"); "25%"; "0.25x"/"4x"; "i.e." with no comma.
11. Figures are all column-width. Data plots are grayscale gnuplot line+marker plots with an in-plot legend, axis units in parentheses and no error bars; color is reserved for concept diagrams. Captions are Title-Case fragments ending in a period: "{Y} versus {X} for Different {Z} (i.e. {W})."; screenshots "{Game}, A/An {Class} Game ..."; tables add a sentence-case condition sentence ("Neither player is lagged.").
12. Conclusions re-walk the whole argument one paragraph per step (growth -> "However, not all ..." phases -> genres + "Previous work [3]" -> "However, this game classification really only provides tendencies" -> "To validate the proposed ..., ... was modified ..."). Then close with "Overall, these results provide quantifiable data that support the ...", "The work presented here should be useful for {3 stakeholders}", and one "Our ongoing work studies how ..." paragraph that refers back to a figure.
