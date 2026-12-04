# Anatomy: Lead Rush - A First-Person Shooter for User Studies and Understanding Effects of Frame Time Spikes (T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies-)

## 1. Study type and thinking process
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

## 2. Section-by-section move map
Extraction notes: [P4]+[P5] are one paragraph split at a column break. The last two sentences of [P20] are probably a paragraph after the bullet list. [P30] may be the end of [P29], split off by the Fig. 2 float.

### Abstract - purpose: one-paragraph pitch of the game and dataset; 7 sentences, ~165 words, no numbers, no citations
- [P1] Pitch (importance -> "Unfortunately" problem -> "This paper introduces" -> tuning/hooks -> "Researchers can" -> dataset -> illustration): sells the game and the dataset | template: "User studies are a cornerstone of {field} research, including measures of {perf} and {QoE} – particularly important for {domain} where {factors} can impact {perf}. Unfortunately, {existing tools} have limited options for {X} and do not log {Y} with sufficient detail for use in such studies. This paper introduces {Name}, a {genre} game designed for conducting user studies on the effects of {IV1} and {IV2}. {Name} is tuned to {capability} and includes hooks to induce {manipulation}. Researchers can configure {A}, trigger {B}, and log {C}. This paper also introduces a dataset from a user study on {topic} gathered from {Name}, and includes {contents}. Some analysis of the dataset is presented to illustrate its use."

### I INTRODUCTION - purpose: why research FPS games matter, why existing games fall short, what Lead Rush and the dataset add, roadmap
- [P2] Context: a popularity claim backed by 4 grouped web citations, then a research-use claim with 3 | template: "Computer games are a major form of entertainment worldwide, with {genre} ({ABBR}) games attracting large online player bases [{a, b, c, d}]. These games are also used in research to study player {x, y and z} for technical factors such as {f1} and {f2} [{refs}]."
- [P3] Gap ladder: method -> commercial games unsuitable -> modding and open source only partly work -> "Still" -> bespoke games -> "However" | template: "Research assessing {X} is often conducted via user study, where participants typically {activity} with controlled parameters while the system logs relevant user data. Most commercial titles are largely unsuitable for user studies, being {flaw1} and typically not {flaw2}. With some effort, moddable {genre} games like {G1} [{n}] can be used for some studies, and open-source {genre} games like {G2} [{n}] can be adapted for other studies. Still, even these do not {need}. As a result, many researchers turn to bespoke games designed and implemented for their specific study. More flexible versions of these tools are useful for {use} [{refs}]. However, the bespoke-game approach requires games for each area of specific research interest."
- [P4-P5] Contribution: the game, its features, the dataset and why the data is worth reusing | template: "This work introduces a custom user study-focused {genre} game {Name}, specifically designed to {capability} (e.g., {value}) and with hooks to trigger {manipulation} during specific player actions: {a}, {b} and {c}. Further features include {feature} (including {list}), and {feature}. In addition, this paper presents a dataset from a user study conducted with {Name} [{ref}] where the research focus was on studying how {IV} affected {DV1} and {DV2}. While the primary independent variables from the study design have been analyzed, the wealth of data provided by {Name} could yield additional insights and be used for comparative purposes by other studies."
- [P6] Roadmap: one sentence, sections in Roman numerals, separated by semicolons | template: "The rest of this paper is organized as follows: Section II presents {Name}; Section III describes {the dataset} and shows some analysis; and Section IV summarizes our conclusions."

### II LEAD RUSH - purpose: introduce the game section and its subsections
- [P7] Section preview | template: "This section describes the {Name} game, highlighting {aspect1}, {aspect2} and {aspect3}."

### II-A Game Description - purpose: engine, gameplay, enemy, HUD, weapons and scoring, each with concrete parameters
- [P8] Overview: engine, frame-rate capability, features, test harness, video link | template: "{Name} is an {genre} game developed using {engine version} and designed and implemented to run at consistent, ultra-high frame rates ({N}+ Hz). The game features {f1}, {f2}, and {f3}. {Name} supports a configurable experimental harness to facilitate user study experiments, including a logging system to collect {data}. A gameplay video showing {Name} is available at: {URL}"
- [P9] "1) Core Gameplay Loop:" genre conventions -> player actions -> enemy pacing -> kill rule | template: "1) Core Gameplay Loop: {Name} includes many common core {genre} gameplay paradigms. The player controls their avatar from a first-person perspective, {actions} while avoiding being hit themselves. Enemies are {control} and encountered {pacing}. The player tries to destroy each enemy by shooting it {N} times, triggering the spawn of a new enemy."
- [P10] "2) Enemy Behavior:" appearance and movement -> what happens on contact -> reset and respawn rules | template: "2) Enemy Behavior: The enemy avatar is a {look} that moves {how}, going around any obstacles that it encounters. If {event}, it {outcome}, eliminating both {a} and {b}. The player’s avatar is reset to {place}, and the orb respawns in {rule}. If the player manages to {action}, another orb respawns after {N} milliseconds in {rule}."
- [P11] Spawn geometry: numeric radii + fallback rule | template: "The enemy’s respawn location is dynamic within a {shape} region centered on the player, with a minimum radius of {r1} meters and a maximum radius of {r2} meters. If the respawn point is blocked by an obstacle on the map, {entity} is shifted to the nearest unobstructed location."
- [P12] Motion parameters: numbers, a "so that" reason and an engine component with a footnote | template: "The enemy continuously {motion}, oscillating between a height of {h1} and {h2} meters once per second. The enemy moves at a speed of {v1} meters per second, while the player avatar moves at {v2} meters per second so that {reason}. The enemy uses a {engine feature}{footnote} to {purpose}."
- [P13] "3) Heads Up Display (HUD):" introduces Fig. 1 -> what the HUD shows -> "For example" -> how it changes -> audio | template: "Figure 1 shows a screenshot of the game with {contents}. The heads-up display (HUD) provides a visual indication of {info} through {mechanism}. For example, if {state}, it means {meaning}. {How it changes as the enemy approaches}. In addition to {standard feedback}, there is also {extra feedback}."
- [P14] "4) Weapon Dynamics:" weapon class with an i.e. gloss -> animations -> aiming aid -> hit markers -> reload rules with defaults | template: "{Name} has various types of weapons typically found in commercial {genre} games, and all are {property} (i.e., {gloss}). The weapon has {animations}. The gun has {aid} to assist the player with aiming. {Marker} appears {where} after {event}, and {marker2} is displayed when {event2}. The weapon has {reload policy}, with {N} shots available after each reload by default. The game automatically {action}, but the player can also press ‘{key}’ to {action}. The reload animation takes about {N} seconds to complete and blocks shooting, regardless of its source."
- [P15] "5) Scoring:" default point values -> edge case -> how to change them | template: "By default, players earn {a} points per {event} and {b} points per {event} but lose {c} points each time {event}. Each {event} deducts {d} point and scores can drop below zero. Game scoring can be modified using the game’s global configuration settings."

### II-B Frame Time Spike Implementation - purpose: how spikes are induced and which events trigger them
- [P16] Mechanism | template: "{Name} is instrumented to allow for the introduction of controlled {manipulation} during key game events. A {manipulation} is implemented in the game by measuring {quantity} (with {precision}) and, if {condition}, the game runs {mechanism} for the remaining duration."
- [P17] List lead-in ending in a colon | template: "{Manipulation}s can be configured to trigger for several in-game events:"
- [P18] Bullet: defines the event, with two modes in parentheses | template: "• {Event}: when the player {action}, either {mode1} ({condition}) or {mode2} ({condition})."
- [P19] Bullet: threshold event + safeguard, with the purpose clause first | template: "• {Event}: when {measure} exceeds a configurable threshold within a frame. To avoid {problem}, a configurable cool down period is enforced between spikes."
- [P20] Bullet: detection + unpredictability + cool down; then what is configurable and what is logged | template: "• {Event}: when {condition}. This is detected using {mechanism}, with {parameter} oscillating over time to introduce unpredictability. A configurable cool down is applied after each spike to limit frequency. {Parameters} (in milliseconds) and {targets} are configurable. The game also records {what}, along with {related data}, for later analysis."

### II-C Configuration - purpose: configuration files and a pointer to the repository
- [P21] Loading the configuration -> parameters set in named CSV files -> balancing -> repo pointer ending in a colon | template: "Before used in an experiment, {Name} loads configuration parameters from the {path} directory. Key parameters, including {list}, and the experimental design for each round (e.g., {examples}) are set via {f1}, {f2}, {f3}, and {f4} configuration files. The {A} and {B} configuration files work together to randomize and balance experimental conditions for each session. For a complete list of configuration options and formats, see the {Name} git repository:"
- [P22] URL alone on its line | template: "{repository URL}"

### II-D Log System - purpose: what is logged and when it is written
- [P23] Round-level logs -> tick-level logs -> when logs are written | template: "{Name} logs {list} each round. Detailed tick-level data on {list} is also captured, along with {list}. Log values are buffered in memory and saved to disk at the end of each round after the player provides QoE input."

### II-E Use in User Studies - purpose: show the game is useful by citing the authors' two studies
- [P24] Evidence of use: two self-citations, a pointer to the next section, a summary of [10] with a spaced en-dash aside | template: "{Name} was used to assess the impact of {IV1} on player performance and QoE [{n1}], detailed in the next section. {Name} was also used in a study assessing the impact of {IV2} on player performance and QoE [{n2}]. Users playing {Name} saw performance improvements for frame rates from {a} Hz to {b} Hz but showed little benefit above {c} Hz, while users perceived {QoE dimension} (QoE) – albeit more gradually – even up to {d} Hz."

### III FRAME TIME ANALYSIS DATASET - purpose: recap the study, release the data, illustrate it with two analyses
- [P25] Two-part section purpose -> study goal ("we used") -> N, rounds, IV range and triggers -> session contents + hardware pointer | template: "This section introduces a dataset gathered with {Name} both for illustrative purposes and to make this data available for analysis by other researchers. To evaluate the effects of {IV} on {DV2} and {DV1}, we used {Name} in a controlled lab user study [{n}]. {Word} ({N}) participants played {R} rounds each, with {IV} ({min}–{max} ms) triggered during {a}, {b}, or {c}. Each of the participant sessions lasted approximately {T} minutes and included {pre-tests}, {k as a word} practice rounds, and {M} main experiment rounds, all played on {hardware} (specs reported in Table I)."
- [P26] How the data is organized -> files in each folder -> availability, ending in a colon | template: "For each participant, data was collected and organized in individual session folders. Each folder contains {k as a word} gameplay log files ({types} in CSV formats), and {extra file}. The complete dataset, including all session folders, is available online for reference and analysis at:"
- [P27] Short URL alone on its line | template: "{tinyurl}"
- [P28] Analysis preview naming the two DVs after a colon | template: "To illustrate possible uses of the dataset, we show analysis of the impact of {IV} for two types of dependent variables: {DV1} and {DV2}."
- [P29] Run-in "Player Performance:" -> axes -> what a data point is -> main finding -> null cases -> contrast -> qualification | template: "{DV1 label}: Figure {n} depicts {DV1} (on the y-axis) versus {IV} (on the x-axis). Each data point is the mean value for all users, shown with a 95% confidence interval. Only {condition} caused a visible drop in {DV1}. {Others} did not impact {DV1} much, as indicated by the relatively flat data trends. In contrast, {condition} caused a degradation in {DV1} correlating with {IV}. However, even for {condition}, small {v} ms {IV} did not degrade {DV1} much."
- [P30] One-sentence takeaway | template: "This highlights that {when X occurs} matters as much as or more than {X magnitude} for {DV1}."
- [P31] Run-in "Player QoE:" -> "similar analysis" pointer -> scale -> repeated + new finding -> en-dash elaboration -> takeaway | template: "{DV2 label}: Figure {n} shows similar analysis as {DV1}, but with the y-axis depicting {DV2} based on a {k}-point scale (1-low to {k}-high). {Condition} once again show a drop, but also {others} degraded {QoE dimension}. There was no clear flat region – {DV2} declined as {IV} increased, with {condition} having the strongest effect. This shows that both {factor1} and {factor2} impact perceived {DV2}."

### IV CONCLUSION - purpose: restate the game, list cited findings, give two future-work sentences
- [P32] Restates the game -> its harness -> numbered findings from the cited studies | template: "{Name} is a {adj} {genre} game designed for user studies on the effects of {IV1} and {IV2} on players. It supports configurable experimental conditions and a test harness for running experiments and logging data. Studies using {Name} show: 1) {finding1} [{n1}]; and 2) {finding2} [{n2}]."
- [P33] Future work: reuse the game; reanalyze the dataset | template: "Future work can use {Name} for {type1}, {type2} or even general user studies that need {genre} gameplay with logging. Future work can also analyze the released public {dataset} for additional insights or comparative purposes."

### References - purpose: 13 numeric IEEE refs
- [P34-P35] Refs are not in order of first citation (the first in-text cite is [1, 4, 6, 8]). About 6 are web or industry sources (player counts, Reuters, NVIDIA, SteamDB, Red Eclipse) with "Accessed:" dates in mixed formats. There are 3 self-citations, [9]-[11], plus one Claypool lab paper [13]. Authors' full names are given, with "et al." for 3 or more authors.

## 3. Signature phrasing
### section openers
- "Computer games are a major form of entertainment worldwide, with first-person shooter (FPS) games attracting large online player bases [1, 4, 6, 8]." [P2]
- "This section describes the Lead Rush game, highlighting key implementation details, the log system and configuration options." [P7]
- "Lead Rush is an FPS game developed using Unity 2023 and designed and implemented to run at consistent, ultra-high frame rates (1500+ Hz)." [P8]
- "Lead Rush is instrumented to allow for the introduction of controlled frame time spikes during key game events." [P16]
- "Before used in an experiment, Lead Rush loads configuration parameters from the Data/Configs/ directory." [P21]
- "Lead Rush logs player actions, gameplay performance, mouse and movement data, aiming, and QoE ratings each round." [P23]
- "Lead Rush was used to assess the impact of frame time spikes on player performance and QoE [11], detailed in the next section." [P24]
- "This section introduces a dataset gathered with Lead Rush both for illustrative purposes and to make this data available for analysis by other researchers." [P25]
### paragraph openers
- "Research assessing players’ gaming interactions is often conducted via user study, where participants typically play parts of games with controlled parameters..." [P3]
- "This work introduces a custom user study-focused FPS game Lead Rush, specifically designed to operate at very high frame rates (e.g., 500 Hz)..." [P4]
- "1) Core Gameplay Loop: Lead Rush includes many common core FPS gameplay paradigms." [P9]
- "2) Enemy Behavior: The enemy avatar is a pink floating orb that moves straight towards the player, going around any obstacles that it encounters." [P10]
- "The enemy’s respawn location is dynamic within a torus-shaped region centered on the player..." [P11]
- "5) Scoring: By default, players earn 10 points per hit and 100 points per enemy destroyed..." [P15]
- "For each participant, data was collected and organized in individual session folders." [P26]
- "To illustrate possible uses of the dataset, we show analysis of the impact of frame spike duration for two types of dependent variables..." [P28]
### transitions
- "Unfortunately, commercial games have limited options for customization and do not log player performance data with sufficient detail for use in such studies." [P1]
- "With some effort, moddable FPS games like Counter-strike [12] can be used for some studies..." [P3]
- "Still, even these do not provide enough configuration options or readily expose internal data to make them generally usable for user study-based research." [P3]
- "As a result, many researchers turn to bespoke games designed and implemented for their specific study." [P3]
- "However, the bespoke-game approach requires games for each area of specific research interest." [P3]
- "In addition, this paper presents a dataset from a user study conducted with Lead Rush [11]..." [P5]
- "The rest of this paper is organized as follows: Section II presents Lead Rush; Section III describes the dataset and shows some analysis;..." [P6]
- "For example, if the bar is on the left, it means the enemy is offscreen to the left of the player." [P13]
- "In contrast, spikes during targeting caused a degradation in performance correlating with spike size." [P29]
### introducing figures/tables
- "Figure 1 shows a screenshot of the game with an enemy and some of the UI elements in the scene." [P13]
- "Player Performance: Figure 2 depicts the number of enemies a player destroyed per round (on the y-axis) versus the spike magnitude/duration (on the x-axis)." [P29]
- "Player QoE: Figure 3 shows similar analysis as performance, but with the y-axis depicting QoE based on a 5-point scale (1-low to 5-high)." [P31]
- "...all played on a high-end gaming PC (specs reported in Table I)." [P25]
### reporting results and numbers
- "Only spikes during targeting caused a visible drop in target eliminations." [P29]
- "Spikes during reload and mouse movement did not impact performance much, as indicated by the relatively flat data trends." [P29]
- "However, even for targeting, small 75 ms spikes did not degrade performance much." [P29]
- "This highlights that when a spike occurs matters as much as or more than spike duration for performance." [P30]
- "Spikes during targeting once again show a drop, but also spikes during reload and mouse movement degraded visual smoothness." [P31]
- "There was no clear flat region – QoE declined as spike magnitude increased, with spikes during targeting having the strongest effect." [P31]
- "This shows that both spike timing and spike size impact perceived QoE." [P31]
- "Users playing Lead Rush saw performance improvements for frame rates from 7 Hz to 90 Hz but showed little benefit above 120 Hz..." [P24]
### statistical reporting
- "Each data point is the mean value for all users, shown with a 95% confidence interval." [P29]
- "...caused a degradation in performance correlating with spike size." [P29] (no coefficient is given)
- (No test statistic, p-value or effect size appears anywhere in the paper.)
### describing the game/system
- "The game features fluid procedural animations that scale with frame rate, tactile gunplay, and positional audio." [P8]
- "A gameplay video showing Lead Rush is available at: https://youtu.be/YOxMcQbLEcI" [P8]
- "The player controls their avatar from a first-person perspective, aiming and shooting projectiles at an enemy using a reticle while avoiding being hit themselves." [P9]
- "The player tries to destroy each enemy by shooting it 5 times, triggering the spawn of a new enemy." [P9]
- "If the orb comes in contact with the player, it explodes, eliminating both the player avatar and the orb." [P10]
- "...while the player avatar moves at 3 meters per second so that the player avatar cannot outrun the enemy over time." [P12]
- "Lead Rush has various types of weapons typically found in commercial FPS games, and all are hit scanned (i.e., do not propagate projectiles)." [P14]
- "The weapon has unlimited reloads, with 31 shots available after each reload by default." [P14]
- "The reload animation takes about 2 seconds to complete and blocks shooting, regardless of its source." [P14]
- "Game scoring can be modified using the game’s global configuration settings." [P15]
- "A frame spike is implemented in the game by measuring the duration of each main loop (with nanosecond precision)..." [P16]
- "Frame time spikes can be configured to trigger for several in-game events:" [P17]
- "• Reload: when the player initiates a weapon reload, either automatically (when the magazine is empty) or manually (by pressing R)." [P18]
- "To avoid excessive triggering, a configurable cool down period is enforced between spikes." [P19]
- "The session and round configuration files work together to randomize and balance experimental conditions for each session." [P21]
- "For a complete list of configuration options and formats, see the Lead Rush git repository:" [P21]
- "Log values are buffered in memory and saved to disk at the end of each round after the player provides QoE input." [P23]
### describing procedure/participants/hardware
- "To evaluate the effects of event-based frame time spikes on player experience and performance, we used Lead Rush in a controlled lab user study [11]." [P25]
- "Thirty-eight (38) participants played 20 rounds each, with frame time spikes (0–675 ms) triggered during reloading, fast mouse movement, or targeting." [P25]
- "Each of the participant sessions lasted approximately 30 minutes and included demographic and reaction time tests, two practice rounds, and 18 main experiment rounds..." [P25]
- "Each folder contains three gameplay log files (player, round, and enemy data in CSV formats), and a text file recording reaction time test results." [P26]
- "The complete dataset, including all session folders, is available online for reference and analysis at:" [P26]
### citing prior work
- "...used in research to study player behavior, performance and perception for technical factors such as network latency and frame timing [3, 7, 13]." [P2]
- "...and open-source FPS games like Red Eclipse [5] can be adapted for other studies." [P3]
- "More flexible versions of these tools are useful for many implementations of specific types of experiments [2, 9]." [P3]
- "Lead Rush was also used in a study assessing the impact of high frame rates on player performance and QoE [10]." [P24]
- (Never "X et al. [N] found" or "We [N] showed": the authors' own work [9]-[11] is cited by number alone, like any other source.)
### hedging/limiting
- "Some analysis of the dataset is presented to illustrate its use." [P1]
- "While the primary independent variables from the study design have been analyzed, the wealth of data provided by Lead Rush could yield additional insights..." [P5]
- "Most commercial titles are largely unsuitable for user studies, being too large and unwieldy for general use..." [P3]
- "...while users perceived visual smoothness (QoE) – albeit more gradually – even up to 500 Hz." [P24]
- "Studies using Lead Rush show: 1) frame rates greather than 90 Hz minimally benefit player performance..." [P32] (sic)
### limitations
- (None: the paper has no limitation sentence. The closest scoping is the "could yield additional insights" clause in [P5].)
### future work
- "Future work can use Lead Rush for frame rate, frame time spike or even general user studies that need FPS gameplay with logging." [P33]
- "Future work can also analyze the released public frame time spike dataset for additional insights or comparative purposes." [P33]
### conclusion closers
- "Lead Rush is a customize-able FPS game designed for users studies on the effects of frame timing and frame rates on players." [P32] (sic)
- "It supports configurable experimental conditions and a test harness for running experiments and logging data." [P32]
- "and 2) the (relative) timing of frame time spikes, not just their duration, affects player performance and experience [11]." [P32]
### abstract sentences
- "User studies are a cornerstone of human-computer interaction research, including measures of user performance and quality of experience (QoE)..." [P1]
- "This paper introduces Lead Rush, a first-person shooter game designed for conducting user studies on the effects of frame timing and frame rate." [P1]
- "Lead Rush is tuned to run at extremely high frame rates and includes hooks to induce frame time “spikes”." [P1]
- "Researchers can configure Lead Rush’s gameplay, trigger frame time spikes during specific actions, and log player data per game round and per study session." [P1]
- "This paper also introduces a dataset from a user study on the effects of frame time spikes on player performance gathered from Lead Rush..." [P1]

## 4. Figures and tables
- Fig. 1 | II-A, under "3) Heads Up Display (HUD)" (p. 2, one column) | in-game screenshot (crop not opened; contents taken from the caption) | game frame showing the pink orb enemy and its steam trail, the yellow HUD arc, gray obstacle blocks and the arena wall | caption: title fragment "Lead Rush in-game screenshot." followed by 3 complete explanatory sentences with final periods, e.g. "The gray blocks are obstacles, and at the horizon is a low wall that prevents the player from leaving the circular arena." | "Figure 1 shows a screenshot of the game with an enemy and some of the UI elements in the scene." [P13] | same page (p. 2) as its only mention.
- Table I | III (p. 3) | specifications table for the "high-end gaming PC" | contents unknown: the crop shows only the "E. Use in User Studies" heading, which suggests the table sits near the end of Sec. II | caption "TABLE I: System used for studies." - a 4-word fragment with a final period; plural "studies" (the same PC served [10] and [11]) | "(specs reported in Table I)" [P25] | p. 3, apparently just before its first mention.
- Fig. 2 | III, "Player Performance" (p. 3) | line chart with markers in matplotlib default style | x "Spike Magnitude (ms)" with ticks 0/75/225/675 on a linear axis; y "Kills/Round" (~10-18). Series are told apart by color and marker: "No Spike" black circle (a single 0 ms point where all lines start), "Reload" red square, "Mouse speed" blue diamond, "On Target" green triangle. Means with capped 95% CI error bars; legend at lower left; no grid; no title inside the plot | caption "Eliminations vs. frame time spikes during actions." - a "Y vs. X" fragment with a final period | "Figure 2 depicts the number of enemies a player destroyed per round (on the y-axis) versus the spike magnitude/duration (on the x-axis)." [P29] | same page (p. 3). Values visible in the plot but never stated in the text: On Target falls from ~16.7 to ~13.7 (225 ms) and ~10.1 (675 ms); Reload and Mouse speed stay around 16.3-17.4.
- Fig. 3 | III, "Player QoE" (p. 3) | line chart (crop not opened; the text calls it "similar analysis as performance") | x = spike magnitude, y = QoE on the 1-5 scale; presumably the same 4 series and 95% CI convention | caption "QoE vs. frame time spikes during actions." - parallel to the Fig. 2 caption | "Figure 3 shows similar analysis as performance, but with the y-axis depicting QoE based on a 5-point scale (1-low to 5-high)." [P31] | p. 3, same page as its mention.
- Overall: each figure and the table is referenced exactly once. The body text spells out "Figure N" and "Table I"; captions use the IEEE "Fig. N:" and "TABLE I:" labels. The DV has three names: "Kills/Round" on the axis, "Eliminations" in the caption, "enemies a player destroyed per round" in the text.

## 5. Numbers, units and statistics conventions
- Frame rate is always given in Hz, with a space before the unit, never as fps or f/s (FPS means the genre): "very high frame rates (e.g., 500 Hz)" [P4]; "ultra-high frame rates (1500+ Hz)" [P8]; "from 7 Hz to 90 Hz but showed little benefit above 120 Hz" [P24]. In "from ... to ..." ranges the unit is repeated on both numbers.
- Time is spelled out in the game description: "after 100 milliseconds" [P10], "about 2 seconds" [P14], "Spike durations (in milliseconds)" [P20], "approximately 30 minutes" [P25]. The study and analysis use the abbreviation: "(0–675 ms)" [P25], "small 75 ms spikes" [P29]; the axis label is "Spike Magnitude (ms)". Precision is worded as "(with nanosecond precision)" [P16].
- Distance and speed are spelled out, with decimals: "between a height of 0.9 and 1.1 meters once per second" [P12], "a speed of 3.1 meters per second" [P12], "a minimum radius of 4 meters" [P11].
- Ranges: an en dash with one trailing unit, "(0–675 ms)"; in prose, "between a height of 0.9 and 1.1 meters"; lower bounds with a plus sign, "1500+ Hz".
- Digits vs words: a count that starts a sentence is written as word + numeral, "Thirty-eight (38) participants" [P25]. Small counts of study items are words: "two practice rounds", "three gameplay log files", "two types of dependent variables". Game parameters and round counts are digits: "shooting it 5 times", "31 shots", "10 points per hit", "Each missed shot deducts 1 point", "20 rounds each", "18 main experiment rounds".
- Scales and percentages: "a 5-point scale (1-low to 5-high)" [P31] (hyphens, anchors in parentheses); "95% confidence interval" [P29] (no space before %).
- Means, CIs and SDs never appear as numbers. The paper states only how the plots are drawn: "Each data point is the mean value for all users, shown with a 95% confidence interval." [P29]. SDs are never mentioned.
- Tests and effect sizes: none. There is no p, F, t, chi-square, r or eta; "correlating with spike size" [P29] comes with no coefficient.
- Significance wording: "significant" never appears. Effects are read off the plots: "a visible drop" [P29], "did not impact performance much" [P29], "relatively flat data trends" [P29], "no clear flat region" [P31], "the strongest effect" [P31], "little benefit above 120 Hz" [P24], "minimally benefit" [P32].
- Abbreviations: e.g. and i.e. sit inside parentheses followed by a comma: "(e.g., 500 Hz)", "(i.e., do not propagate projectiles)", "(e.g., frame rates and frame time spike durations)". "vs." appears only in captions; the body uses "versus" [P29]. Parenthetical asides use a spaced en dash: "(QoE) – albeit more gradually –" [P24].
- Inline list of findings: "1) ...; and 2) ..." [P32]. Sections are cross-referenced with Roman numerals: "Section II presents Lead Rush" [P6].

## 6. Notable absences (things this paper never does)
- No Related Work section: prior work is about 5 sentences inside the Introduction [P2-P3].
- No research questions, hypotheses or bulleted list of contributions.
- No inferential statistics (no ANOVA, regression, p-values or effect sizes) and never the word "significant(ly)".
- No numbers in the text for results: no means, CIs, percentages or differences. Every result is a trend read off Fig. 2 or Fig. 3.
- No Discussion, Limitations or threats-to-validity text; the Conclusion follows the results directly.
- No participant demographics, recruitment, compensation, ethics/IRB approval or exclusion criteria.
- No QoE question wording, round length or condition schedule; these are left to [11] and the repo.
- No check of the system itself (measured frame rate, spike accuracy, overhead), despite the "1500+ Hz" claim.
- No architecture diagram, pseudocode, code listing or equations; the only system figure is a screenshot.
- No citations by author name ("X et al. [N] found") and no "we previously showed"; the authors' own studies are cited by number like any other source [P24, P32].
- No "fps" or "f/s" for frame rate, and no em dashes without spaces (asides use a spaced " – ").
- Almost no first person: "we" twice ([P25], [P28]) and "our" once ([P6]); never "I".
- No acknowledgments in the extracted text, and only one footnote ("Unity Navmesh1" [P12]).
- Do NOT copy these surface errors: "greather", "users studies", "customize-able" [P32], "Before used in an experiment" [P21], and the three names for one DV.

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. The title is "<Game Name> - A First-Person Shooter for User Studies and <purpose>", with a spaced ASCII hyphen as the separator (no colon). This mirrors the lab's earlier "Last Stand - A First Person Shooter Game for User Studies on ..." [9].
2. The abstract is one paragraph of 7 sentences and ~165 words with no numbers and no citations, in this order: "User studies are a cornerstone of ..." -> "Unfortunately, ..." -> "This paper introduces <Name>, a first-person shooter game designed for conducting user studies on the effects of ..." -> "<Name> is tuned to ... and includes hooks to ..." -> "Researchers can configure ..., trigger ..., and log ..." -> "This paper also introduces a dataset ..." -> "Some analysis of the dataset is presented to illustrate its use."
3. The introduction has 4 paragraphs with numeric citations only, several refs per bracket in ascending order ("[1, 4, 6, 8]", "[3, 7, 13]"). Paragraph 2 is a gap ladder with these connectives, in order: "Most commercial titles are largely unsuitable ..." -> "With some effort, ..." -> "Still, even these do not ..." -> "As a result, many researchers turn to bespoke games ..." -> "However, the bespoke-game approach requires ...".
4. The contribution paragraph opens "This work introduces a custom user study-focused FPS game <Name>, specifically designed to ..." and lists the trigger actions after a colon. The dataset is added with "In addition, this paper presents a dataset ...". The intro ends with a one-sentence roadmap: "The rest of this paper is organized as follows: Section II presents ...; Section III describes ...; and Section IV summarizes our conclusions."
5. The game name is the grammatical subject. Section II opens "This section describes the <Name> game, highlighting ...", and at least 6 sentences start "<Name> is/has/supports/is instrumented/loads/logs/was used ...". Use present tense for the system and past tense for the study ("participants played", "spikes ... caused", "QoE declined").
6. Describe the mechanics in IEEE run-in sub-subsections: "1) Core Gameplay Loop:", "2) Enemy Behavior:", "3) Heads Up Display (HUD):", "4) Weapon Dynamics:", "5) Scoring:". Give each mechanic a number with the unit spelled out ("3.1 meters per second", "after 100 milliseconds", "about 2 seconds") and mark defaults with "by default". End with a sentence on configurability ("Game scoring can be modified using the game’s global configuration settings."). Add purpose clauses where a choice needs a reason ("so that the player avatar cannot outrun the enemy over time", "To avoid excessive triggering, ...", "to introduce unpredictability", "to limit frequency").
7. Present the manipulation as one mechanism sentence ("A frame spike is implemented in the game by measuring ... and, if ..., the game runs a busy loop for the remaining duration."). Follow it with a bullet list, introduced by a colon, of the form "• <Event>: when the player ...", with operational definitions in parentheses.
8. Give each released artifact as a bare URL on its own line, after a sentence ending in a colon ("see the Lead Rush git repository:", "is available online for reference and analysis at:"). The gameplay video URL follows "is available at:" inline.
9. Units: frame rate only in "Hz" ("500 Hz", "1500+ Hz", "7 Hz to 90 Hz"), never fps or f/s. Spikes in "ms" in the analysis, with a space ("75 ms"). Ranges use an en dash and one unit, "(0–675 ms)". A sentence-initial N is written "Thirty-eight (38) participants". QoE is "a 5-point scale (1-low to 5-high)". Small study counts are words ("two practice rounds").
10. Results paragraph recipe: run-in label ("Player Performance:" / "Player QoE:") -> "Figure N depicts <DV> (on the y-axis) versus <IV> (on the x-axis)." -> "Each data point is the mean value for all users, shown with a 95% confidence interval." -> "Only <condition> caused a visible drop ..." -> "<Others> did not impact <DV> much, as indicated by the relatively flat data trends." -> "In contrast, ..." -> "However, even for ..., small ... did not ... much." -> a separate takeaway "This highlights/shows that ...". No numbers, no tests, no "significant".
11. The conclusion is 2 short paragraphs (~100 words). First restate the game ("<Name> is a ... FPS game designed for user studies on the effects of ...") and its harness. Then give the cited findings as an inline list: "Studies using <Name> show: 1) ... [10]; and 2) ... [11]." Close with exactly two future-work sentences: "Future work can use <Name> for ..." and "Future work can also analyze the released public ... dataset for additional insights or comparative purposes." No limitations paragraph.
12. Captions: plot captions read "<DV> vs. <IV> during actions." (a fragment with "vs." and a final period). The screenshot caption is a title fragment ("Lead Rush in-game screenshot.") followed by full sentences explaining each visible element. The table caption is a short fragment ("System used for studies."). In the body, spell out "Figure 2" and "Table I", and refer to the table in a parenthetical "(specs reported in Table I)".
