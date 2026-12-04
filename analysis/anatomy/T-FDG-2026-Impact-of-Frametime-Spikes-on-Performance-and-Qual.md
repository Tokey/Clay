# Anatomy: Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)

## 1. Study type and thinking process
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

## 2. Section-by-section move map
Note: [X-F1], [X-T3], [X-T4], [X-F6], [X-T5], [X-F8] are body paragraphs that the extractor put under CAPTIONS (each opens "Figure N shows" / "Table N shows"); where they sit is inferred.
### Abstract - problem/gap, aim, method, sample, two-part finding in one paragraph; no citations, no numbers except N
[P1] Five-move abstract: problem + gap → aim → passive method → sample → contrastive finding | template: "{X} can disrupt gameplay in games, affecting both player performance and experience, but the effects of {X} on {task type} {are} not well-studied. This work investigates how {X} impact players performing {task type} in a {genre} game. An open-source {genre} game, {Game}, was modified to deliberately {manipulation} when players {action}, while recording performance and assessing quality of experience (QoE). {N in words} participants completed {k} distinct {tasks}, each with predetermined {condition}. Analysis of the data shows that the effects of {X} on player performance depends on the {factor}, but the effects on QoE are largely independent of {factor}."
### 1 Introduction - narrows from hardware trends to the navigation gap, previews design and procedure, then a roadmap (no contribution list, no results)
[P2] Context → problem: graphics growth makes frame rate hard to keep steady | template: "Advancements in {technology} continue to shape the gaming industry, allowing developers to {benefit} [N]. However, these {improvements} often come at the cost of {cost}, especially in {setting}. ... As {trend}, {goal} becomes increasingly challenging."
[P3] Second context (cloud) + why it matters | template: "In {setting}, {cause} can introduce {effect} similar to {local effect} [N], disrupting {A} and affecting the player's quality of experience (QoE). Understanding the impact of {X} on player performance and QoE can inform the design of {systems}."
[P4] Gap + genre contrast + Figure 1 example | template: "While the effects of {factor} on player performance and QoE have been studied extensively, particularly in {genre} games where {reason} [N, N, N], the specific effects of {X} on {task type} in games remain underexplored. Unlike {genre}, which emphasize {mechanics}, {genre 2} are predominantly {focus}, ... For example, Figure 1 from {Game} shows {task}. The dotted arrows illustrate {path}."
[P5] Gap restated → aim → design preview with levels | template: "{Tasks} are fundamental in many game genres, yet their sensitivity to {X} has not been thoroughly investigated. Our study aims to bridge this gap by examining the effects of {X} on {Y}. We implemented {instrument} and designed a user study with {X} of varying durations ({a}, {b}, {c}, and {d} ms). The {X} were introduced using a "{method}" method, where {mechanism} in order to {reason}."
[P6] Procedure preview | template: "Participants played {n} practice rounds to familiarize themselves with the best-case ({a} ms) and worst-case ({d} ms) {X} conditions, followed by {m} collection rounds. Each round lasted approximately {t} seconds and featured one of {k} {tasks}, each tested with all {j} {X} durations. The objective was to {goal}."
[P7] Roadmap | template: "The rest of this paper is organized as follows: Section 2 summarizes related research; Section 3 outlines our methodology – {gloss}; Section 4 analyzes the results from the user study; Section 5 discusses our key findings and their implications; Section 6 identifies some study limitations; and Section 7 summarizes our conclusions and suggests possible future work."
### 2 Related Work - names three areas; short paragraphs that lead with author names; ends with positioning
[P8] Signpost | template: "This section describes related work in {three} areas: {A}, {B}, and {C}."
### 2.1 Impact of Frame Rate on Games - frame-rate findings with f/s → ms conversions; own-lab work included
[P9] Topic sentence + two studies with numbers + contrast | template: "Researchers have explored how {X} impacts {Y}. {Surname} and {Surname} [N] analyzed how {X} impact {Y} across {conditions}. Performance declined significantly below {v} f/s ({ms} ms frame time), particularly in {tasks}. ... {Surname} et al. [N, N] found that {X} had a greater impact on {Y} than {Z}. In contrast, for {domain}, {Z} was more critical."
[P10] Two self-citations | template: "We [N] evaluated effects of {X} for up to {v} f/s ({ms} ms frame time) in a {genre} game. We found that {finding}, even though {contrast}. We [N] further showed that {finding}, while {contrast}."
[P11] One study, numeric comparison | template: "{Surname} and {Surname} [N] showed that performance at {a} f/s ({ms} ms frame time) was about {p}% higher than at {b} f/s ({ms} ms frame time), while {c} f/s ({ms} ms) and {a} f/s did not differ significantly."
[P12] One-sentence follow-on | template: "They also found that {finding}."
[P13] Study + population + findings + takeaway | template: "{Surname} et al. [N] studied how {A} and {B} affect {Y}, focusing on {population}. They found that {finding}. {Finding 2}. The main advantage of {B} was {mechanism}, highlighting its importance in {domain}."
[P14] One-sentence VR study | template: "{Surname} et al. [N] showed that {X} in {platform} significantly affected both {A} and {B} in a “{Game}” game, with {side effects} across {range} f/s."
[P15] QoE-model topic + one study | template: "QoE models have incorporated {X} to predict gaming quality. {Surname} et al. [N] found that {finding}, while {contrast}."
### 2.2 Frametime Variation and Games - cloud and QoE-model evidence that variability, more than the average, drives QoE
[P16] Cloud studies | template: "Several studies have examined the impact of {X} on QoE in {setting}. {Surname} et al. [N] found that {finding} — all of which affect {X} — compared to {baseline}. {Surname} et al. [N] reported that {finding}."
[P17] QoE models, chained with "Similarly" | template: "QoE models have also incorporated {X} to predict gaming quality. {Surname} et al. [N] confirmed that while {A}, {B} are stronger predictors of {Y}, explaining about {p}% of the variation in {Z}. {Surname} et al. [N] demonstrate that {finding}. Similarly, {X} was shown by {Surname} et al. [N] to {finding}."
[P18] Self-citation, passive, citation at the end | template: "Event-specific {X} have also been shown to reduce {Y} in a {genre} game when they occur during high-impact events such as {event} [N]."
### 2.3 Navigation-Based Game Tasks - closest prior work, then positioning
[P19] Closest study → motivation | template: "{Surname} and {Surname} [N] examined the effects of {X} on {Y} in a {task}-focused {game}. They found that while {A}, there was no significant difference between them. These findings motivated our investigation into how {X} affect {tasks}."
[P20] Positioning | template: "Our study examines the impact of {X} in a {game}. Unlike previous research that considered {alternative}, we focus on their effects during {our scope}."
### 3 Methodology - one-sentence opener naming the study type and the modified game (footnote)
[P21] Opener | template: "To investigate the effects of {X} in a {game type}, we conducted a user study with a modified version of the open source {genre} game called {Game}.{footnote}"
### 3.1 Game Overview - game, prior research use, the 8 tasks as bullets, round/score rules, figure walkthrough
[P22] Game + prior use + list lead-in | template: "{Game} is a {genre} game where players control {avatar}, to {goal} (e.g., {task}, {task}). {Game} has also been used in other academic studies [N, N, N]. In the game, players {controls}. For our study, we designed {k} types of levels using {tool}, each level focusing on a single task. They are:"
[P23] Bulleted task definitions | template: "• {Task Name}. The player must {verb phrase} (see Figure {N}{x})."
[P24] Rationale + round goal + respawn | template: "We designed custom levels to isolate specific tasks and control difficulty. For our study, participants play {variations} with a goal of {goal} before the round timer reaches zero. When a task is successfully completed, {reset}."
[P25] UI, scoring, failure penalty | template: "The game user interface (UI) shows the {X}, which increases by {n} every time {event}. There are no direct score deductions for failure; instead, {penalty}. The {animation} plays for approximately {t} seconds. The UI also shows {Y}."
[P26] Audio settings | template: "The game includes {A} and {B}; however, the {B} was disabled for this study. {Equipment} were provided to ensure {reason}."
[P27] Figure walkthrough + legend | template: "Figures {N} and {M} illustrate the {k} level designs used in our study. In all levels, the player begins at {start} and must reach {goal} to complete the task. The red blocks are {meaning} (see Section {x}), ... The first set (Figure {N}) contains {group}, where the player must {a} (Figure {N}a), ..."
[X-F1] Screenshot description | template: "Figure {N} shows a screenshot of {Game}. In this screenshot player needs to {task}. The screenshot also demonstrates all the UI elements present during gameplay."
### 3.2 Modifications for Experiments - how spikes are injected and why each parameter was chosen
[P28] Mechanism + anti-avoidance rules + reusability + timing constraint | template: "For our study, {Game} was instrumented to introduce controlled {X} during several game events. {X} are thrown using a {design}. Each task has {trigger area}. ... The timer stops counting if {cond} and is reset if {cond} in order to prevent {threat}. Once the timer hits zero, a spike is thrown. This method ... is customizable in that {A} as well as {B}, making it useful for {scope}. To ensure {constraint}, {parameter} measured in pilot studies."
[P29] Level choice + real-world justification + fixed frame rate | template: "The {X} magnitudes were {a} ms, {b} ms, {c} ms and {d} ms, selected based on pilot tests. Moreover, based on preliminary measurements across {systems}, this range ({a} to {d} ms) covers {coverage}. The frame rate was set to {fps} f/s for all rounds."
### 3.3 User Study - session flow, conditions, counterbalancing, questions after each round, logging
[P30] Session flow + table pointer | template: "Each session began with {n} practice rounds – one with {cond} to represent the {best} condition and one with {cond} to represent the {worst} condition. Following the practice rounds, participants completed {m} main rounds. These rounds centered around {k} level designs ({list}), each played under {j} different {X} settings. The level timer was set to {t1} seconds for {tasks}, and to {t2} seconds for the remaining tasks. The order of rounds was balanced among participants using a Latin square. Table {N} summarizes our experimental configuration."
[P31] How the order was assigned | template: "A user ID was {used to select} the appropriate round order from our Latin Square design. After each session, the user ID was incremented and saved to a file. ..."
[P32] Item lead-in | template: "After the round ended, players were asked about their experience for that round via {n} questions:"
[P33] Item 1 bullet | template: "• Rate the {Construct} of the Round ({low anchor}) 1 to 5 ({high anchor}) via a slider."
[P34] (artifact: Fig 2/3 subcaptions)
[P35] Item 2 bullet | template: "• Was the {Construct} of the Round Acceptable? Yes / No via a radio button."
[P36] Item purpose + logging | template: "The acceptability question was tied to {X} as to whether {X} make the gameplay unacceptable. The game generated logs to record {list}, which were used in our analysis."
### 3.4 Demographics - N, table pointer, M/SD summary in prose, a one-line interpretation
[P37] Sample + table + prose | template: "A total of {N} players participated in the study. Table {N} summarizes their demographics. Numeric values are means with standard deviations in parentheses. Participants played video games approximately {x} days per week (M = {m}, SD = {sd}) and spent about {h} hours per week gaming (M = {m}, SD = {sd}). They rated {A} and {B} on a scale from 1 (low) to 5 (high). On average, participants had {level} {A} (M = {m}, SD = {sd}) and {level} {B} ..."
[P38] (Table 1 text mixed in) continuation + interpretation | template: "... experience (M = {m}, SD = {sd}). Reaction times were quick (M = {m} ms, SD = {sd}), typical of experienced gamers."
### 3.5 Hardware - one-sentence rig spec, camera latency measurement, table checking spike durations
[P39] Rig spec | template: "Our users participated on a PC running {OS} with {CPU} CPU, {GPU} GPU and {RAM} GB of RAM, with a {Hz} Hz, {W}×{H} {monitor} monitor."
[P40] Input latency | template: "The local input latency was measured using a {fps} f/s camera ({model}). The time between {event} and {event} was calculated by analyzing the recorded frames. This measurement method was done {n} times on our client, yielding an average of {m} ms, ranging from a low of {lo} ms to a high of {hi} ms with a standard deviation of {sd} ms."
[X-T3] Check that measured spikes match programmed ones | template: "Table {N} shows expected {X} vs. measured {X}. The expected {X} is {definition}. The measured {X} is {definition}. For each {level}, {n} measurements were taken using the {fps} f/s camera and averaged. All measured values were within one {Hz} Hz frame ({ms} ms) of the expected {X}."
### 4 Analysis - announces the order of the DVs
[P41] Overview | template: "This section presents an analysis of data from {N} participants, beginning with {DV1} and followed by {DV2}."
### 4.1 Performance - metric → what the figure shows → overall + ANOVA → per task → R² table
[P42] Metric definition | template: "To evaluate player performance, we employ a {metric}. In each round, players earn {reward} for every success (e.g., {ex}, {ex}). The maximum successes possible for each round was determined based on {rule}. We then calculate the {metric} for a player by converting the ratio of {A} to {B} into a percentage."
[P43] What the figure shows | template: "Figures {N} and {M} present the {DV} analysis based on {IV}. The x-axes are the {IV} and the y-axes are the {DV}. Each point is the mean value across all users for that condition, shown with a 95% confidence interval."
[P44] Read figure + test + per-task view | template: "From Figure {N}, small {X} (e.g., {a} ms) do not significantly impact {DV}, but larger {X} ({b} ms or more) do lower performance. A one-way ANOVA confirmed a significant effect of {IV} on {DV}, F({df1}, {df2}) = {F}, p < 0.001. From Figure {M}, tasks requiring {property} (e.g., {task}) are affected by {X} more so than tasks that do not."
[X-T4] Per-task R² | template: "Table {N} shows the linear regression R² values for each task. The R² value for '{task}' is nearly 0, indicating that {X} have little impact on {DV} on that task. '{task}' and '{task}' have moderate R², indicating {X} have some impact on {DV} for those tasks. For all the {group} tasks, R² values are high, indicating {X} strongly explain the mean {DV} for those tasks."
### 4.2 Visual Smoothness/Quality of Experience - same steps for QoE, then acceptability thresholds → a practical spike limit
[P45] DV definition + figure layout reused | template: "After each round, participants rated the {construct} of the round from 1 (low) to 5 (high), which we refer to as Quality of Experience (QoE). Figures {N} and {M} display these results. The axes and data are as for Figures {A} and {B}, but the data is the QoE rating instead."
[X-F6] Overall trend + test + per-task view | template: "Figure {N} shows that the average QoE is fairly high for {X} from {a}–{b} ms, then steadily decreases as {X} get larger. A one-way ANOVA confirmed a strong effect of {IV} on QoE, F({df1}, {df2}) = {F}, p < 0.001. Figure {M} suggests {interpretation} once {X} surpass {c} ms."
[X-T5] R² for QoE | template: "Table {N} shows the R² values for task QoE versus {IV}. The high R² values show a strong relationship between {IV} and QoE regardless of the task."
[X-F8] What the acceptability figure shows + reading | template: "Figure {N} shows the relationship between {A} and {B}. The x-axis is {X} and the y-axis is {Y}. Each point is the mean value averaged across all rounds in that {X} interval (in {w} bins), shown with a 95% confidence interval. Table {N} lists the numerical values for each bin (mean, confidence interval, and sample count). From the graph, rounds with a {X} above {a} were almost always acceptable, whereas those with a {X} below {b} were nearly always unacceptable, with a sharp change from unacceptable to acceptable in-between."
[P46] (artifact: Table 2 header)
[P47] Thresholds → spike limit → who benefits | template: "These thresholds can be used in conjunction with data from Figure {N} to ascertain how {X} must be limited by a game system in order to achieve acceptable QoE. For example, {X} smaller than {a} ms will always be acceptable, whereas {X} {b} ms or larger will always be unacceptable. This can be helpful for developers in {goal} and for players in {goal}."
### 5 Discussion - two paragraphs, no citations: performance depends on timing precision; QoE does not; a threshold for developers
[P48+P52+P58] Headline + contrast + interpretation (split by table-row artifacts P49-P51, P53-P57) | template: "{X} adversely affect both player performance and visual quality of experience (QoE), particularly when they happen during high-impact actions. In precisely-timed {tasks}, like {ex}, larger spikes lead to lower {DV}. Whereas more loosely-timed tasks like {ex} are comparatively unaffected. This indicates that while {X} typically degrade overall performance in {tasks}, the magnitude of the effect is closely tied to {property}."
[P59] QoE contrast + qualification + recommendation | template: "In contrast, player perception of {construct} degrades regardless of {property}. Even in tasks where player performance remains largely unaffected by {X}, players still noticed {effect}. Still, {qualification}. Since QoE scores above {a} were nearly always reported as acceptable, and {b} ms of delay had mean QoE scores just under {a}, developers should aim to keep {X} below about {c} ms to ensure {goal}."
### 6 Limitations - its own section: untested scope, design choices, how far results generalize
[P60] Scope + design caveats + baseline argument | template: "Our study focuses on {scope}, like {ex}. However, other {actions}, such as {a}, {b}, {c}, and {d}, among others, were not tested. Additionally, we used {choice}, which is decoupled from {reality}. Moreover, {choice} – this is to let us {rationale} – whereas in practice {reality}. While {caveat}, evaluating them provides baseline data for {target} with similar mechanics, like {example}. Furthermore, {noise source}, potentially introducing minor fluctuations in {DV}."
[P61] Single-character caveat + genres it may not apply to | template: "We also used {limitation}, while {richer games} often have {features}. As a result, our findings may not apply to other {games} with {property}, like {g1}, {g2}, or {g3}."
### 7 Conclusion - four paragraphs: context and aim, design and sample, results and implications, future work
[P62] Context + aim + method | template: "{X} can occur in games due to various factors, such as {f1} or {f2}, affecting both {A} and {B}. This study investigates the impact of {X} on {DV1} and {DV2} during {tasks} in a {game type}. Using the open-source game {Game}, we designed and conducted a user study that isolates {tasks} from other gameplay elements. Participants played {levels}, modified to throw {X} at {when}."
[P63] Recap of sample and design | template: "A total of {N} participants played {m} rounds of the modified game, each round featuring {task} with {condition}. Objective performance data (e.g., {ex}) and subjective QoE data (e.g., {ex}) were collected to assess the impact of these spikes."
[P64] Results + interpretation + practical implication | template: "The results indicated a clear negative correlation between {IV} and QoE across all task types, with {consequence}. This impact on player performance was task-dependent. {Hard tasks} showed {effect} as {IV} increased, while {easy tasks} did not show a clear correlation. This suggests that {interpretation}. These results can inform {stakeholders} (e.g., {ex}) of performance targets: since {reason}, {actor} could {action} (e.g., {ex}, {ex}) away from {critical actions}."
[P65] Three future directions | template: "Future work could focus on {direction 1} by {means}, such as {example}. Other future work could study {direction 2}, such as {genre}, where {reason}. Another approach is to {direction 3} by {means}, or to {direction 4}."

## 3. Signature phrasing
(PDF artifacts fixed: "navigation-focused", "Thirty-one", R², italic F/p.)
**Section openers**
- "This section describes related work in three areas: frame rates and games, frametime variation and games, and navigation-based tasks in games." [P8]
- "To investigate the effects of event-based frametime stutters in a 2D platformer game, we conducted a user study with a modified version..." [P21]
- "This section presents an analysis of data from 31 participants, beginning with player performance and followed by player experience." [P41]
- "Our study focuses on frametime spikes coupled to specific navigation tasks in a 2D platformer, like jumping and collecting items." [P60]
**Paragraph openers**
- "Advancements in computer hardware and supporting software continue to shape the gaming industry, allowing developers to create more visually impressive and immersive experiences [7]." [P2]
- "Navigation tasks are fundamental in many game genres, yet their sensitivity to frame stutters has not been thoroughly investigated." [P5]
- "For our study, SuperTux Classic was instrumented to introduce controlled frametime spikes during several game events." [P28]
- "To evaluate player performance, we employ a success rate metric." [P42]
- "These thresholds can be used in conjunction with data from Figure 6 to ascertain how frametime spikes must be limited by a game system..." [P47]
**Transitions**
- "However, these graphical improvements often come at the cost of performance, especially in modern games requiring high system specifications." [P2]
- "Unlike FPS games, which emphasize aiming and shooting mechanics, 2D platformers are predominantly navigation-centric..." [P4]
- "Our study aims to bridge this gap by examining the effects of frametime spikes on 2D navigation-based tasks." [P5]
- "Unlike previous research that considered random stutters, we focus on their effects during specific in-game navigation tasks." [P20]
- "In contrast, player perception of visual smoothness degrades regardless of the task’s timing precision requirements." [P59]
- "Whereas more loosely-timed tasks like collecting items are comparatively unaffected." [P52]
**Introducing figures/tables**
- "For example, Figure 1 from SuperTux Classic shows a task where the penguin (player) must jump across a gap to reach a bell." [P4]
- "Table 1 summarizes our experimental configuration." [P30]
- "Figures 4 and 5 presents [sic] the player performance analysis based on frametime spike magnitude." [P43]
- "The x-axes are the frametime spike magnitudes and the y-axes are the success rates." [P43]
- "Each point is the mean value across all users for that condition, shown with a 95% confidence interval." [P43]
- "The axes and data are as for Figures 4 and 5, but the data is the QoE rating instead." [P45]
- "From Figure 4, small frametime spikes (e.g., 75 ms) do not significantly impact success rates..." [P44]
- "Table 6 lists the numerical values for each bin (mean, confidence interval, and sample count)." [X-F8]
**Reporting results and numbers**
- "Figure 6 shows that the average QoE is fairly high for frametime spikes from 0–75 ms, then steadily decreases as spike sizes get larger." [X-F6]
- "From Figure 5, tasks requiring more precise timing (e.g., Small Gap, Medium Platform) are affected by frametime spikes more so than tasks that do not." [P44]
- "For all the jumping tasks, R² values are high, indicating frametime spike sizes strongly explain the mean player performance for those tasks." [X-T4]
- "From the graph, rounds with a QoE above 4 were almost always acceptable, whereas those with a QoE below 2 were nearly always unacceptable..." [X-F8]
- "For example, frametime spikes smaller than 50 ms will always be acceptable, whereas frametime spikes 225 ms or larger will always be unacceptable." [P47]
**Statistical reporting**
- "A one-way ANOVA confirmed a significant effect of spike magnitude on success rates, *F*(3, 976) = 6.73, *p* < 0.001." [P44]
- "A one-way ANOVA confirmed a strong effect of spike magnitude on QoE, *F*(3, 1152) = 431.55, *p* < 0.001." [X-F6]
- "The R² value for ‘Collect Moving Collectable’ is nearly 0, indicating that that [sic] frametime spikes have little impact on performance on that task." [X-T4]
- "Participants played video games approximately 5 days per week (M = 5.4, SD = 1.2)..." [P37]
- "Reaction times were quick (M = 211.9 ms, SD = 47.6), typical of experienced gamers." [P38]
**Describing the game/system**
- "SuperTux Classic is a 2D platformer game where players control Tux, a penguin avatar, to navigate through different levels full of smaller tasks..." [P22]
- "SuperTux has also been used in other academic studies [1, 2, 6]." [P22]
- "Collecting Item: Moving. The player must pick up an item that moves steadily before it disappears (see Figure 2a)." [P23]
- "Frametime spikes are thrown using a random delay design." [P28]
- "To ensure the spike occurred before the task ended, the maximum timer value was less than the minimum completion time measured in pilot studies." [P28]
**Describing procedure/participants/hardware**
- "Participants played two practice rounds to familiarize themselves with the best-case (0 ms) and worst-case (225 ms) frametime spike conditions, followed by 32 collection rounds." [P6]
- "The order of rounds was balanced among participants using a Latin square." [P30]
- "After the round ended, players were asked about their experience for that round via two questions:" [P32]
- "A total of 31 players participated in the study." [P37]
- "Our users participated on a PC running Windows 11 with Intel Core i7 8700 CPU, NVIDIA GTX 1080 GPU and 64 GB of RAM..." [P39]
- "This measurement method was done 10 times on our client, yielding an average of 26.2 ms, ranging from a low of 20 ms..." [P40]
**Citing prior work**
- "Claypool et al. [4, 5] found that frame rate had a greater impact on player performance and perceived game quality than resolution." [P9]
- "We [16] evaluated effects of frame rate for up to 500 f/s (2.0 ms frame time) in a first-person shooter game." [P10]
- "We [18] further showed that in FPS games, frametime spikes during aiming reduce perceived smoothness and player performance..." [P10]
- "Janzen and Teather [8] showed that performance at 60 f/s (16.6 ms frame time) was about 14% higher than at 30 f/s..." [P11]
- "Similarly, network jitter was shown by Quax et al. [12] to have minimal impact on player QoE in an FPS..." [P17]
- "These findings motivated our investigation into how frametime spikes affect navigation-based tasks." [P19]
**Hedging/limiting**
- "...the effects on QoE are largely independent of task." [P1]
- "Still, more precisely timed tasks, such as complex jumps with mid-air maneuvers, are somewhat more impacted by frametime spikes than less-precisely timed tasks in QoE." [P59]
- "Figure 7 suggests tasks that require more precise timing experience a more dramatic drop in QoE once spike magnitudes surpass 150 ms." [X-F6]
- "...developers should aim to keep frametime spikes below about 50 ms to ensure their game(s) feel smooth to the player." [P59]
**Limitations**
- "However, other platformer actions, such as wall-jumping, dashing, gliding, and shooting, among others, were not tested." [P60]
- "Moreover, our spikes are deliberately triggered by the action – this is to let us determine the effects of the spike on the action..." [P60]
- "While frametime spikes are rare in simple platformers, evaluating them provides baseline data for computationally-demanding games with similar mechanics..." [P60]
- "Furthermore, the randomized, movement-dependent timer caused exact spike locations to vary across participants, potentially introducing minor fluctuations in QoE." [P60]
- "As a result, our findings may not apply to other navigation-based games with more diverse movement, like fighting games, rhythm games..." [P61]
**Future work**
- "Future work could focus on reducing the impact of frametime spikes by smoothing performance or adjusting gameplay mechanics..." [P65]
- "Other future work could study how spikes affect actions in other game genres, such as racing games..." [P65]
- "Another approach is to prevent spikes during important gameplay moments by separating out visually-disruptive system tasks during potentially high-impact actions..." [P65]
**Conclusion closers**
- "A total of 31 participants played 32 rounds of the modified game, each round featuring a navigation-based task with fixed frametime spike sizes." [P63]
- "The results indicated a clear negative correlation between frametime spike size and QoE across all task types..." [P64]
- "These results can inform game developers and game system developers (e.g., cloud gaming platforms) of performance targets..." [P64]
- "...engines could defer non-critical computations (e.g., loading assets, garbage collection) away from high-impact actions like jumps." [P64]
**Abstract sentences**
- "Frametime spikes can disrupt gameplay in games, affecting both player performance and experience, but the effects of these spikes..." [P1]
- "This work investigates how frametime spikes impact players performing navigation-focused tasks in a platformer game." [P1]
- "An open-source platformer game, SuperTux Classic, was modified to deliberately create spikes in frametimes when players performed certain actions..." [P1]
- "Thirty-one participants completed eight distinct navigation-based tasks, each with predetermined spike durations." [P1]
- "Analysis of the data shows that the effects of frametime spikes on player performance depends on the task..." [P1]

## 4. Figures and tables
- Fig 1 | §1 (P4), described again in §3.1 [X-F1] | annotated in-game screenshot | full scene; dotted arrows + see-through "ghost" penguins trace the jump arc; on-screen counters visible (score "100", "Round 17/32") | 3 sentences: short label "Super Tux Classic in-game screenshot." + 2 explanatory sentences, final period; spells "Super Tux" | "For example, Figure 1 from SuperTux Classic shows a task where the penguin (player) must jump across a gap to reach a bell." | p2, column-width, on/near the page of the first reference.
- Fig 2 | §3.1 | level-layout screenshots, 3 subfigures (a)-(c) | level views; red blocks = spike trigger areas; flag = start, bell = goal | "Interaction task level layouts. Red blocks represent stutter areas." label + legend sentence, period; bold subcaptions "(a) Collecting Item: Moving" | "(see Figure 2a)"; "The first set (Figure 2) contains the three interaction tasks" | p4, full-width, after the first reference.
- Fig 3 | §3.1 | level-layout screenshots, 5 subfigures in 2 rows (3 wide basic jumps, 2 tall complex jumps) | red trigger blocks; red X tiles / dark-red pool = lava | "Top row: basic jumps. Bottom row: complex jumps. Red blocks represent stutter areas; red tiles with an X indicate lava." layout key + legend; subcaptions "(d) 7-Jump (complex pattern)" | "(see Figure 3c)"; "The second set (Figure 3) shows the jump-based tasks" | p4, full-width, directly under Fig 2; subfigure order differs from the bullet order in P23.
- Table 1 | §3.3 | 2-column parameter/value table | rows: Spike magnitudes; Frame rate; Practice rounds; Main rounds; Round Duration | "Experimental configuration." two-word label, final period | "Table 1 summarizes our experimental configuration." | p5, column.
- Table 2 | §3.4 | one-row summary table (booktabs rules), full-width | columns User, Play Frequency (days/week), Weekly Hours (hrs/week), Gaming Exp. (1-5), 2D Platformer Exp. (1-5), Reaction Time (ms); cells "5.38 (1.23)" = mean (SD); units on a second header line | "Participant Demographics" Title Case, no period | "Table 2 summarizes their demographics." | p6 top, the page after the first reference.
- Table 3 | §3.5 (inferred) | expected vs. measured spike duration per magnitude | measured = mean of 5 camera (1000 f/s) readings | "Expected vs. measured frametime spike lag." label, period | "Table 3 shows expected lag/stutter vs. measured lag." | p6, column.
- Fig 4 | §4.1 | line plot with markers + capped 95% CI error bars | x = Spike Magnitude (ms), ticks only at 0/75/150/225; y = Success Rate (%), fixed 0-100; one blue series; default matplotlib font; no grid, no legend | "Overall success rate vs. spike magnitude. Mean with 95% confidence interval." two short labels, "vs.", period | "From Figure 4, small frametime spikes (e.g., 75 ms) do not significantly impact success rates" | p5, column.
- Fig 5 | §4.1 | 2×4 small-multiple line plots, one per task | same encoding as Fig 4; y label on the left column only, x label on the bottom row only; panel title = short task name ("Moving Collectable", "Z-Jump"); background tint by task type (green/blue/purple) + marker shape (circle/triangle/square); complex jumps in the right column | "Success rate vs. spike magnitude for each task. Mean with 95% confidence interval. Shaded areas indicate task type: green for interaction, blue for basic jumps, and purple for complex jumps." | "From Figure 5, tasks requiring more precise timing (e.g., Small Gap, Medium Platform) are affected by frametime spikes more so than tasks that do not." | p6, full-width, under Table 2.
- Table 4 | §4.1 | task × R² | R² of a linear fit of success rate on spike magnitude, per task | "R² values for player performance across tasks." | "Table 4 shows the linear regression R² values for each task." | position not checked.
- Fig 6 | §4.2 | same plot type as Fig 4, y = QoE rating | per text, same axes and points as Fig 4 | "Overall QoE vs. spike magnitude. Mean with 95% confidence interval." | "Figure 6 shows that the average QoE is fairly high for frametime spikes from 0–75 ms" | p7, column.
- Table 5 | §4.2 | task × R² for QoE | per-task R² | "Task and R² value for player experience." | "Table 5 shows the R² values for task QoE versus spike magnitude." | position not checked.
- Fig 7 | §4.2 | same 2×4 small multiples as Fig 5, y = QoE | caption copies Fig 5 with "QoE" swapped in | "QoE vs. spike magnitude for each task. Mean with 95% confidence interval. Shaded areas indicate task type: ..." | "Figure 7 suggests tasks that require more precise timing experience a more dramatic drop in QoE once spike magnitudes surpass 150 ms." | p8, full-width.
- Fig 8 | §4.2 | line plot of a binned proportion + capped 95% CI error bars + 2 dashed vertical threshold lines | x = QoE (1-5, 0.5 bins); y = Fraction Acceptable (0-1, only 0 and 1 labelled); black series; red dashed line at 2 labelled "Almost always unacceptable", green dashed line at 4 labelled "Always always acceptable" (sic), labels rotated inside the plot | "Fraction acceptable versus QoE. Mean with 95% confidence interval." ("versus", not "vs.") | "Figure 8 shows the relationship between users’ acceptability ratings and their corresponding QoE scores." | p8, column.
- Table 6 | §4.2 | numbers behind Fig 8, per bin (mean, CI, n) | caption not in the extraction | "Table 6 lists the numerical values for each bin (mean, confidence interval, and sample count)." | position not checked.
- Pattern: for each DV, an overall plot (single column) → a per-task grid (full width) → an R² table; text describes what the figure shows before reading it.

## 5. Numbers, units and statistics conventions
- Time: "ms" after a space ("75 ms", "26.2 ms"); a list takes one unit at the end: "(0, 75, 150, and 225 ms)" [P5]; ranges with an en dash "0–75 ms" [X-F6] or in words "this range (0 to 225 ms)" [P29].
- Seconds are spelled out in prose ("approximately 30 seconds" [P6], "15 seconds" [P30], "approximately 2 seconds" [P25]) but written "15 s (interaction), 30 s (jump)" in Table 1.
- Frame rate is "f/s", never "fps": "60 f/s" [P29], "1000 f/s camera" [P40]; refresh rates in prior work are also given in f/s ("Higher refresh rates (120–360 f/s)" [P13]); the paper's own monitor is in Hz ("240 Hz" [P39]); "one 60 Hz frame (16.7 ms)" [X-T3].
- Each frame rate gets its frame time in parentheses: "15 f/s (66.6 ms frame time)" [P9], "60 f/s (16.6 ms frame time)" [P11], "45 f/s (22.2 ms)" [P11], "500 f/s (2.0 ms frame time)" [P10]; values are cut off (66.6, 16.6), not rounded, yet "16.7 ms" appears in [X-T3].
- "%" is written directly after the number: "14%", "about 90%", "95% confidence interval"; success rate = a ratio converted "into a percentage" [P42]; the Fig 8 axis is a fraction (0-1) while the text says "percent" [X-F8].
- Counts: small numbers in words ("two practice rounds", "eight level designs", "four different frametime spike settings", "five measurements"); 10 and up, and N, in digits ("10 times" [P40], "31 players", "32 main rounds"); N at the start of a sentence is spelled out ("Thirty-one participants" [P1]); "A total of 31" avoids starting a sentence with digits [P37, P63].
- Multiplication sign: "1920×1080" [P39], "32 (8 tasks × 4 spike levels)" [Table 1].
- Descriptive statistics in prose: "(M = 5.4, SD = 1.2)" with one decimal; the unit goes on M only: "(M = 211.9 ms, SD = 47.6)" [P38]; the table uses two decimals "5.38 (1.23)", explained once: "Numeric values are means with standard deviations in parentheses." [P37]
- Measurement summaries in words, not M/SD: "an average of 26.2 ms, ranging from a low of 20 ms to a high of 32 ms with a standard deviation of 3.2 ms" [P40].
- CIs: always "95% confidence interval", shown only as error bars; no CI numbers in the text (they are in Table 6).
- Tests: one sentence per one-way ANOVA, italic F and p, F to two decimals, p as a threshold: "F(3, 976) = 6.73, p < 0.001" [P44]; "F(3, 1152) = 431.55, p < 0.001" [X-F6]. Verb "confirmed"; "significant" for F = 6.73, "strong" for F = 431.55.
- Effect sizes: none (no η², no d); per-task R² sits in tables and is described only in words: "nearly 0", "moderate R²", "R² values are high" [X-T4].
- Significance wording: "do not significantly impact" [P44]; "did not differ significantly" [P11]; "a clear negative correlation" / "did not show a clear correlation" [P64]; "strongly explain" [X-T4].
- Abbreviations and quotes: "(e.g., 75 ms)" with a comma; "vs." in captions and text, but "versus" in the Fig 8 caption and [X-T5]; curly “dodging” [P28] vs. straight "random delay" [P5]; single quotes around task names [X-T4].
- Slips in the paper (record, do not imitate): "Figures 4 and 5 presents" [P43]; "the effects ... is" [P1]; "that that" [X-T4]; "Latin square"/"Latin Square" [P30/P31]; "SuperTux"/"Super Tux"; one task under four names ("Collecting Item: Moving", "Collect Moving Item", "Moving Collectable", "Collect Moving Collectable"); serial comma used inconsistently ("0 ms, 75 ms, 150 ms and 225 ms" [P29]); "Always always acceptable" label in Fig 8; [P26] has no final period; "A user ID was selected the appropriate round order" [P31].

## 6. Notable absences (things this paper never does)
- No numbered research questions, hypotheses or contribution bullets; the intro never previews results (findings appear only in the abstract and from §4 on).
- The "task difficulty rubric" mentioned in [P5] is never shown or defined.
- No ethics/IRB statement, recruitment channel, compensation, session length, age or gender.
- No exclusion criteria, data cleaning or missing-data handling; the ANOVA degrees of freedom are never explained.
- No post-hoc pairwise tests, although it makes pairwise claims ("small frametime spikes (e.g., 75 ms) do not significantly impact success rates" [P44]); no effect sizes; no task × spike interaction test; no repeated-measures or mixed-effects model; no assumption checks.
- No mean success rates or QoE values in the text: the numbers appear only in figures and tables.
- Points that break the trend are left unexplained (in Fig 5, Large Gap rises at 75 ms before falling).
- Demographics (experience, reaction time) are never used as covariates or for subgroups.
- No citations in Discussion, Limitations or Conclusion; results are not compared with prior work.
- No bar charts, box plots, CDFs, heatmaps, legends or grid lines; no system-architecture diagram.
- No separate Future Work section (it is part of the Conclusion); no first-person singular; no rhetorical questions.
- No limitation about sample size or how similar the participants were; no mention of order, fatigue or learning effects.

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Abstract = one 5-sentence paragraph in this order: "{X} can disrupt gameplay ..., affecting both player performance and experience, but the effects of ... {are} not well-studied." → "This work investigates how ..." → passive method sentence "An open-source {genre} game, {Game}, was modified to ..." → sample sentence opening with N spelled out ("Thirty-one participants completed ...") → "Analysis of the data shows that ... depends on ..., but ... largely independent of ...". No citations; no numbers except N.
2. Introduction = 6 paragraphs: two context paragraphs (hardware trend; cloud gaming) → gap "While the effects of {factor} ... have been studied extensively, particularly in {genre} games ... [3, 4, 8, 14, 16], the specific effects of {X} on {Y} remain underexplored" with a Figure 1 example → "Our study aims to bridge this gap by examining ..." with the actual ms levels → procedure preview (practice rounds, number and length of rounds) → roadmap of semicolon-joined clauses ending "and Section 7 summarizes our conclusions and suggests possible future work." No contribution list, no results.
3. Related Work opens "This section describes related work in three areas: A, B, and C." and has one subsection per area. Paragraphs run 1-4 sentences and lead with the cited authors ("{Surname} et al. [N] found/showed/studied/reported", "{A} and {B} [N] showed"); the authors' own lab appears as "We [N] evaluated" / "We [N] further showed"; every frame rate gets its frame time in parentheses ("60 f/s (16.6 ms frame time)"); citations are numeric, sorted, and joined by commas ("[3, 4, 8, 14, 16]"); the last subsection ends "Unlike previous research that considered ..., we focus on ...".
4. Methodology order: a one-sentence opener "To investigate the effects of {X} in a {game type}, we conducted a user study with a modified version of the open source {genre} game called {Game}." (footnote to the game) → Game Overview (with "{Game} has also been used in other academic studies [N, N, N].") → Modifications for Experiments → User Study → Demographics → Hardware. Tasks are bullets: "• {Task Name}. The player must {verb} ... (see Figure {N}{a})."
5. Give every manipulation parameter a purpose clause or a pilot-test source: "in order to make them less predictable to the users", "in order to prevent players from potentially “dodging” ...", "To ensure the spike occurred before the task ended, ...", "selected based on pilot tests", "measured in pilot studies".
6. Quote questionnaire items word for word as bullets, in Title Case, with anchors in parentheses and the input widget named: "Rate the Visual Smoothness of the Round (Very Choppy) 1 to 5 (Very Smooth) via a slider." / "Was the Smoothness of the Round Acceptable? Yes / No via a radio button.", then one sentence on why the acceptability item exists.
7. Demographics: "A total of {N} players participated in the study. Table {N} summarizes their demographics. Numeric values are means with standard deviations in parentheses." Then prose with "(M = x.x, SD = y.y)" while the table shows "x.xx (y.yy)", ending on a one-line interpretation ("typical of experienced gamers"). Hardware in one sentence ("Our users participated on a PC running ... with ... CPU, ... GPU and ... GB of RAM, with a ... Hz, ... monitor.") plus input latency measured 10 times with a 1000 f/s camera, given in words as average, low, high and standard deviation.
8. Title the results section "Analysis" and open it with "This section presents an analysis of data from {N} participants, beginning with {DV1} and followed by {DV2}." For each DV: define the metric → say what the figure shows ("The x-axes are ... and the y-axes are .... Each point is the mean value across all users for that condition, shown with a 95% confidence interval.") → read it ("From Figure {N}, ...") → "A one-way ANOVA confirmed a significant effect of {IV} on {DV}, F(df1, df2) = x.xx, p < 0.001." → per-task R² table described in words (nearly 0 / moderate / high). For the second DV reuse the layout: "The axes and data are as for Figures 4 and 5, but the data is the QoE rating instead."
9. Figures: matplotlib line plots of means with capped 95% CI error bars; x ticks only at the tested levels (0, 75, 150, 225); y over its full fixed range (0-100 % or 0-1); no legend or grid. For each DV: an overall single-column plot, then a full-width 2×4 grid of per-task panels tinted by task category. Captions: "{DV} vs. {IV}[ for each task]. Mean with 95% confidence interval." [+ "Shaded areas indicate task type: green for ..., blue for ..., and purple for ...."]
10. End the QoE analysis with an acceptability curve (fraction acceptable per 0.5 QoE bin, dashed threshold lines at QoE 2 and 4, a table with the numbers) and turn the thresholds into a spike limit for named groups: "This can be helpful for developers in achieving performance targets and for players in deciding upon system upgrades."; the Discussion repeats it as "developers should aim to keep frametime spikes below about 50 ms".
11. Discussion = 2 paragraphs with no citations: (1) headline + "particularly when ..." + precise vs. loosely timed tasks + "This indicates that while ..., the magnitude of the effect is closely tied to ..."; (2) opens "In contrast, ..." for QoE and ends with the threshold. Limitations is its own section of 2 paragraphs linked by "However, ... were not tested. Additionally, ... Moreover, ... – this is to let us ... – ... Furthermore, ..." and ends "As a result, our findings may not apply to other {games} ..., like {g1}, {g2}, or {g3}." Conclusion = 4 paragraphs: context + "This study investigates ..." → "A total of {N} participants played {m} rounds ..." → results + implication with "(e.g., ...)" examples → "Future work could focus on ... Other future work could study ... Another approach is to ...".
12. Keep the vocabulary fixed: "frametime" as one word (but "frame time" inside f/s conversions); "frametime spike(s)" with "magnitude/size/duration" in ms; spikes are "thrown"/"introduced"; "navigation-based tasks"; critical moments are "high-impact actions/events"; the QoE rating is "visual smoothness"; "quality of experience (QoE)" defined at first use in both the abstract and the intro; "players", "participants" and "users" used interchangeably.
