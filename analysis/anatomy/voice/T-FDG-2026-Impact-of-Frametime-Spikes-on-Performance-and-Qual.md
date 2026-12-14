# Voice: Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)
tokey_first | 2026 | FDG 2026
Notes: counts are rough hand counts on about 3,600 body words and about 170 sentences. Several results paragraphs (Tables 3-5, Figures 6 and 8) were extracted under "CAPTIONS"; they are cited as [C]. Quotes keep the paper's own slips (for example "effects ... depends", "Figures 4 and 5 presents").
## A. Section by section
### Abstract
- Moves in order (5 sentences, one paragraph):
  - Problem plus gap in one sentence: spikes disrupt play, "but" the effect on one task class "is not well-studied".
  - Aim: "This work investigates how {factor} impact {people} performing {task}".
  - Apparatus, passive: a named open-source game "was modified to deliberately create" the factor while logging outcomes.
  - Sample and design: spelled-out N, number of tasks, levels only described ("predetermined spike durations").
  - Finding: one contrast sentence (performance depends on task; QoE largely does not). No statistics, no numerals, no implication sentence.
- Sentence shapes: openers "Frametime spikes can disrupt gameplay", "This work investigates how", "An open-source platformer game,", "Thirtyone participants completed eight", "Analysis of the data shows". Present for aim and finding, past passive for the apparatus. Actor is "This work" or the data; no "we". Sentences run about 17-35 words. One parenthesis, used to define "(QoE)".
- Templates:
  - "{Factor} can disrupt {activity}, affecting both {A} and {B}, but the effects on {task class} is not well-studied."
  - "This work investigates how {factor} impact {people} performing {task type} in a {genre} game."
  - "{Game}, was modified to deliberately create {factor} when {trigger}, while recording {A} and assessing {B}."
  - "{N in words} participants completed {k} distinct {tasks}, each with predetermined {levels}."
  - "Analysis of the data shows that the effects on {A} depends on {X}, but the effects on {B} are largely independent of {X}."
- Quotes: "the effects of these spikes on navigation based tasks is not well-studied" [P1]; "Analysis of the data shows that the effects of frametime spikes on player performance depends on the task" [P1]; "the effects on QoE are largely independent of task" [P1].
### Introduction
- Moves in order:
  - P2 Broad industry opening: hardware advances enable richer games; "However" they cost performance; long mechanism sentence; closing restatement of the challenge.
  - P3 Second motivation: cloud gaming shows similar stutter; understanding it "can inform the design of" platforms.
  - P4 Gap: "While {related factor} ... studied extensively ..., the specific effects ... remain underexplored"; genre contrast ("Unlike FPS games"); Figure 1 brought in as an example of the task.
  - P5 Aim and approach: "Our study aims to bridge this gap by examining"; "We implemented ... and designed a user study" with levels in parentheses; one sentence on the spike method.
  - P6 Procedure summary in past tense (practice rounds, 32 rounds, round length, objective).
  - P7 Roadmap: one sentence, semicolon-joined, seven sections.
  - Absent: numbered research questions, contribution list, hypotheses, and any preview of results.
- Sentence shapes: openers "Advancements in computer hardware and", "However, these graphical improvements often", "As graphics become more complex,", "In cloud-based games, variation in", "While the effects of frame", "Our study aims to bridge". Present tense for background, past for what was built and run. "we" appears once ("We implemented"); "Our study" is the usual actor. Background sentences are long (one of about 50 words in P2); procedure sentences are 12-20 words. Citations cluster as "[3, 4, 8, 14, 16]".
- Templates:
  - "Advancements in {technology} continue to shape {industry}, allowing {actors} to create {better things} [cite]."
  - "While the effects of {known factor} have been studied extensively, the specific effects of {new factor} remain underexplored."
  - "Unlike {familiar genre}, which emphasize {mechanic}, {this genre} are predominantly {property}, focusing on {activity}."
  - "Our study aims to bridge this gap by examining the effects of {factor} on {tasks}."
  - "We implemented {instrument} and designed a user study with {factor} of varying {dimension} ({levels})."
  - "The rest of this paper is organized as follows: Section 2 summarizes related research; Section 3 outlines our methodology ..."
- Quotes: "However, these graphical improvements often come at the cost of performance" [P2]; "the specific effects of frametime spikes on navigation-based tasks in games remain underexplored" [P4]; "Our study aims to bridge this gap by examining the effects of frametime spikes on 2D navigation-based tasks." [P5]; "The objective was to complete as many tasks as possible within the time limit." [P6].
### Related Work
- Moves in order:
  - P8 One-sentence overview naming "three areas" after a colon.
  - 2.1 Topic opener ("Researchers have explored how"), then one study per sentence group: author as subject, past reporting verb, finding with f/s and a frame-time conversion in parentheses.
  - P10 Own earlier work in first person: "We [16] evaluated", "We found that", "We [18] further showed".
  - 2.2 Topic opener ("Several studies have examined"), then findings; a second strand opened with "QoE models have also incorporated".
  - 2.3 One prior study (the advisor's, in third person), then "These findings motivated our investigation", then a two-sentence positioning paragraph ("Unlike previous research ..., we focus on").
- Sentence shapes: openers "Claypool and Claypool [3] analyzed", "Janzen and Teather [8] showed", "Spjut et al. [14] studied", "They found that lower latency", "Rossi et al. [13] found", "Xu et al. [20] confirmed". Past tense in about 13 of 14 reporting verbs; one present ("Klein et al. [9] demonstrate") and two passives ("was shown by Quax et al. [12]", "have also been shown"). Each cited sentence carries one finding and often one or two values. Short one-sentence paragraphs occur (P11, P12, P14, P18). No critique of prior work.
- Templates:
  - "This section describes related work in three areas: {area 1}, {area 2}, and {area 3}."
  - "{Author} et al. [n] found that {factor} had a greater impact on {A} than {other factor}."
  - "We [n] evaluated effects of {factor} for up to {value} ({converted value}) in a {genre} game."
  - "{Author} [n] showed that {A} at {level 1} was about {x}% higher than at {level 2}."
  - "These findings motivated our investigation into how {factor} affect {tasks}."
  - "Unlike previous research that considered {X}, we focus on {Y}."
- Quotes: "Researchers have explored how frame rate impacts player performance and experience." [P9]; "We found that player performance did not improve significantly above 60 f/s" [P10]; "QoE models have also incorporated frametime variation to predict gaming quality." [P17]; "Unlike previous research that considered random stutters, we focus on their effects during specific in-game navigation tasks." [P20].
### Methodology
- Moves in order:
  - P21 One-sentence overview: purpose clause, "we conducted a user study", the game, a footnote.
  - 3.1 Game Overview: what the game is, precedent ("has also been used in other academic studies [1, 2, 6]"), eight tasks as a bulleted list with run-in labels and "(see Figure 2a)", scoring and UI, audio, then a figure walk-through paragraph.
  - 3.2 Modifications for Experiments: the spike mechanism step by step, why it resists "dodging", why the levels were chosen (pilot tests, preliminary measurements), fixed frame rate.
  - 3.3 User Study: practice rounds, 32 main rounds, timers, Latin square, pointer to Table 1, the two post-round questions as bullets, logging.
  - 3.4 Demographics: N sentence, pointer to Table 2, then M/SD prose.
  - 3.5 Hardware: PC and monitor in one sentence; latency measured with a high-speed camera, reported as mean, range and SD.
- Sentence shapes: openers "To investigate the effects of", "For our study, we designed", "The player must pick up", "Each task has a defined", "Once the timer hits zero,", "A total of 31 players". Tense is mixed: present for the game and the mechanism ("players control Tux", "Frametime spikes are thrown"), past for what was done ("was instrumented", "were provided", "was set"). Passive is heavy in 3.2, 3.3 and 3.5 (about half the sentences). "For our study," opens three sentences. Sentences are short to medium (9-25 words) with one or two numbers each.
- Templates:
  - "To investigate the effects of {factor} in {context}, we conducted a user study with a modified version of {game}."
  - "For our study, we designed {k} types of {levels} using {tool}, each {level} focusing on a single task."
  - "{Game} was instrumented to introduce controlled {factor} during several game events."
  - "The {factor} magnitudes were {a}, {b}, {c} and {d}, selected based on pilot tests."
  - "The order of rounds was balanced among participants using a Latin square."
  - "A total of {N} players participated in the study. Table {n} summarizes their demographics."
- Quotes: "Once the timer hits zero, a spike is thrown." [P28]; "The frame rate was set to 60 f/s for all rounds." [P29]; "Table 1 summarizes our experimental configuration." [P30]; "Reaction times were quick (M = 211.9 ms, SD = 47.6), typical of experienced gamers." [P38].
### Analysis (results)
- Moves in order:
  - P41 One-sentence section plan: N and the order of the two outcome subsections.
  - 4.1 Metric defined in its own paragraph (P42), then figures introduced with axes and point meaning (P43), then trend reading plus one ANOVA (P44), then a table of R2 read in qualitative bands [C].
  - 4.2 Measure named ("which we refer to as"), figures introduced by reference back to the earlier axes, overall trend plus ANOVA, per-task reading, R2 table, acceptability figure, then a practical threshold paragraph (P47).
- Sentence shapes: openers "To evaluate player performance, we", "Figures 4 and 5 presents", "Each point is the mean", "From Figure 4, small frametime", "A one-way ANOVA confirmed a", "Table 4 shows the linear". Present tense for reading figures; past only for the test verb ("confirmed") and the rating procedure. Figures and tables are the grammatical subjects; "we" appears three times ("we employ", "We then calculate", "which we refer to as"). Sentences are 12-25 words.
- Templates:
  - "To evaluate {outcome}, we employ a {metric} metric."
  - "The x-axes are the {factor levels} and the y-axes are the {measure}."
  - "Each point is the mean value across all users for that condition, shown with a 95% confidence interval."
  - "From Figure {n}, small {factor} (e.g., {value}) do not significantly impact {measure}, but larger {factor} do lower {outcome}."
  - "A one-way ANOVA confirmed a significant effect of {factor} on {measure}, F({df1}, {df2}) = {F}, p < 0.001."
  - "Table {n} shows the R2 values for {measure} versus {factor}."
- Quotes: "To evaluate player performance, we employ a success rate metric." [P42]; "The axes and data are as for Figures 4 and 5, but the data is the QoE rating instead." [P45]; "The high 𝑅2 values show a strong relationship between frametime spike magnitude and QoE regardless of the task." [C]; "frametime spikes smaller than 50 ms will always be acceptable" [P47].
### Discussion
- Moves in order: (1) headline claim in present tense, both outcomes, with the moderating condition; (2) performance depends on timing precision, with a contrast case; (3) "This indicates that while ..., the magnitude of the effect is closely tied to"; (4) "In contrast," QoE falls regardless of task; (5) qualification with "Still,"; (6) design guideline with a number, reasoned from two results with "Since".
- Sentence shapes: openers "Frametime spikes adversely affect both", "Whereas more loosely-timed tasks like", "This indicates that while frametime", "In contrast, player perception of", "Even in tasks where player", "Since QoE scores above 4". Present tense, third person, no "we", no citations, no comparison with prior work. One sentence is a "Whereas" fragment. Two short paragraphs, about 200 words in all.
- Templates:
  - "{Factor} adversely affect both {A} and {B}, particularly when they happen during {condition}."
  - "This indicates that while {factor} typically degrade {A}, the magnitude of the effect is closely tied to {moderator}."
  - "In contrast, {B} degrades regardless of {moderator}."
  - "Since {result 1}, and {result 2}, developers should aim to keep {factor} below about {threshold}."
- Quotes: "Whereas more loosely-timed tasks like collecting items are comparatively unaffected." [P52]; "In contrast, player perception of visual smoothness degrades regardless of the task’s timing precision requirements." [P59]; "developers should aim to keep frametime spikes below about 50 ms" [P59].
### Limitations
- Moves in order: scope statement ("Our study focuses on"); untested actions; fixed levels unlike real frequency; spikes tied to the action, with the reason given inside dashes; a defence of studying a simple game; a confound (spike location varied); single character; generalisation limit.
- Sentence shapes: openers "Our study focuses on frametime", "However, other platformer actions, such", "Additionally, we used fixed frametime", "Moreover, our spikes are deliberately", "Furthermore, the randomized, movement-dependent timer", "As a result, our findings". Five of eight sentences open with an additive or contrast connective. Mixed past ("were not tested", "we used") and present. Each limitation is one sentence; two get a justification, none gets a fix.
- Templates:
  - "Our study focuses on {factor} coupled to specific {tasks} in a {context}, like {examples}."
  - "However, other {things}, such as {a}, {b}, and {c}, among others, were not tested."
  - "Additionally, we used fixed {levels} ({values}), which is decoupled from {real-world property}."
  - "While {factor} are rare in {simple case}, evaluating them provides baseline data for {harder case}."
  - "As a result, our findings may not apply to other {contexts} with more diverse {property}, like {examples}."
- Quotes: "However, other platformer actions, such as wall-jumping, dashing, gliding, and shooting, among others, were not tested." [P60]; "We also used a single character with consistent movement" [P61]; "potentially introducing minor fluctuations in QoE" [P60].
### Conclusion and future work
- Moves in order: P62 context restated ("can occur in games due to various factors"), aim restated in present, method restated with "we designed and conducted a user study"; P63 sample and data in past, passive; P64 findings without any statistic, interpretation ("This suggests that"), implication for developers with a concrete engine suggestion after a colon; P65 three future directions.
- Sentence shapes: openers "Frametime spikes can occur in", "This study investigates the impact", "Using the open-source game SuperTux", "A total of 31 participants", "The results indicated a clear", "Future work could focus on". Findings in past ("indicated", "showed"), interpretation and implications in present. "we" once. "(e.g., ...)" appears four times in two paragraphs.
- Templates:
  - "This study investigates the impact of {factor} on {A} and {B} during {tasks} in a {genre} game."
  - "Using {game}, we designed and conducted a user study that isolates {tasks} from other gameplay elements."
  - "A total of {N} participants played {k} rounds of the modified game, each round featuring {task} with fixed {levels}."
  - "The results indicated a clear negative correlation between {factor} and {B} across all {task types}."
  - "These results can inform {audience} (e.g., {example}) of {targets}: since {reason}, {systems} could {action}."
  - "Future work could focus on {goal} by {means}, such as {example}. Other future work could study how {X}."
- Quotes: "This impact on player performance was task-dependent." [P64]; "This suggests that the impact of frametime spikes is more pronounced in tasks requiring precise timing." [P64]; "Future work could focus on reducing the impact of frametime spikes by smoothing performance or adjusting gameplay mechanics" [P65]; "Other future work could study how spikes affect actions in other game genres" [P65].
## B. Results reporting
- Bringing in and reading a figure, step by step:
  1. Define the metric in a separate paragraph before any figure is named (P42).
  2. Introduce the figure pair with a "presents" or "display" sentence: "Figures 4 and 5 presents the player performance analysis based on frametime spike magnitude." [P43]
  3. Explain the axes, then what a point is: "Each point is the mean value across all users for that condition, shown with a 95% confidence interval." [P43]
  4. Read the overall trend with "From Figure N,": "From Figure 4, small frametime spikes (e.g., 75 ms) do not significantly impact success rates" [P44]
  5. Back the trend with one omnibus test ("A one-way ANOVA confirmed").
  6. Read the per-task figure with one comparative sentence and one named example in parentheses.
  7. Bring in the table: "Table 4 shows the linear regression 𝑅2 values for each task." [C], then band the values in words ("nearly 0", "moderate", "high"), each followed by ", indicating".
  8. For the second outcome, reuse the frame: "The axes and data are as for Figures 4 and 5, but the data is the QoE rating instead." [P45]
- Formats for statistics and numbers:
  - ANOVA: "𝐹(3, 976) = 6.73, 𝑝< 0.001" [P44] and "𝐹(3, 1152) = 431.55, 𝑝< 0.001" [C]; set off by a comma after the claim, not in parentheses.
  - Descriptives: "(M = 5.4, SD = 1.2)" [P37]; with a unit, "(M = 211.9 ms, SD = 47.6)" [P38].
  - Interval: "shown with a 95% confidence interval" [P43]; captions repeat "Mean with 95% confidence interval."
  - Fit: R2 values sit in Tables 4 and 5 and are only characterised in prose: "The 𝑅2 value for ‘Collect Moving Collectable’ is nearly 0" [C].
  - Measured timing: "an average of 26.2 ms, ranging from a low of 20 ms to a high of 32 ms with a standard deviation of 3.2 ms" [P40].
  - Levels: "(0, 75, 150, and 225 ms)" [P5]; ranges "0–75 ms" [C], "15–30 f/s (33.3–66.6 ms frame time)" [P9]; thresholds "150 ms or more" [P44]; bins "(in 0.5 bins)" [C]; design "32 (8 tasks × 4 spike levels)" [P38].
  - Not used: effect sizes, post hoc tests, corrections, per-condition means in prose, exact p-values.
- Tense, person and hedging: present tense with the figure or table as subject ("shows", "suggests"); the test is past ("confirmed"). Before a number comes "e.g." or a comparative ("smaller than", "above"); after it comes the unit and then the meaning (", indicating that"). Hedges are mild and mostly adverbs: "fairly high", "nearly 0", "almost always", "nearly always", "suggests". Unhedged claims also occur: "will always be unacceptable" [P47].
- Number load: values live in figures and in Tables 3-6; results prose carries 0-2 numbers per sentence and never lists condition means. Method prose is denser than results prose. Most number-dense results sentence: "A one-way ANOVA confirmed a strong effect of spike magnitude on QoE, 𝐹(3, 1152) = 431.55, 𝑝< 0.001." [C]
## C. Characteristic words
1. "both ... and" (about 8 uses): "affecting both player performance and experience" [P1]
2. "such as" (about 7): "such as loading events or network issues" [P62]
3. "like" as an example marker (about 7): "like jumping gaps" [P52]
4. "(e.g., ...)" (about 8): "(e.g., perceived smoothness)" [P63]
5. "particularly" / "especially": "particularly when they happen during high-impact actions" [P48]
6. "For our study,": "For our study, SuperTux Classic was instrumented" [P28]
7. "Our study" as actor: "Our study examines the impact of large frametime variations" [P20]
8. "A total of": "A total of 31 players participated in the study." [P37]
9. "impact" as verb and noun: "how frametime spikes impact players" [P1]
10. "found that" / "showed": "Claypool et al. [4, 5] found that frame rate had a greater impact" [P9]
11. "confirmed": "A one-way ANOVA confirmed a significant effect" [P44]
12. "This suggests that" / "This indicates that": "This indicates that while frametime spikes typically degrade" [P52]
13. "However," / "In contrast,": "In contrast, for video playback, resolution was more critical." [P9]
14. "Moreover," / "Additionally," / "Furthermore,": "Additionally, we used fixed frametime spike durations" [P60]
15. "Unlike": "Unlike FPS games, which emphasize aiming and shooting mechanics" [P4]
16. "largely": "even in tasks where player performance remains largely unaffected" [P59]
17. "approximately" / "about": "Each round lasted approximately 30 seconds" [P6]
18. "players" / "participants" / "users" used interchangeably: "Our users participated on a PC" [P39]
19. "can inform": "These results can inform game developers and game system developers" [P64]
20. "to ensure": "To ensure the spike occurred before the task ended" [P28]
21. Hyphenated "-based" and "-ly" compounds: "navigation-based", "event-based", "precisely-timed", "computationally-demanding" [P48, P60]
## D. Against the reference profiles
- Short sentences | matches student | many 5-10 word sentences in the method: "Table 2 summarizes their demographics." "Once the timer hits zero, a spike is thrown."
- One-sentence paragraphs | matches student | about 9 of 45 paragraphs (P7, P8, P11, P12, P14, P18, P21, P39, P41), about 20%
- "our" per 1k | matches student | about 18 uses, about 5 per 1k ("our study" six times)
- "we" per 1k | matches neither | about 14 uses, about 3.9 per 1k, above both; four of them are in related work and the conclusion
- Related work tense | matches student | "analyzed", "found", "showed", "reported", "confirmed"; one present ("demonstrate")
- Own earlier work | matches neither | first person: "We [16] evaluated", "We [18] further showed"; one passive without a name ("have also been shown ... [17]")
- Hedges per 1k | matches student | rough count 30, about 8-9 per 1k; flat claims such as "will always be acceptable"
- Subordinator-initial sentences | matches advisor | about 8 of 170 (While x2, As, When, Once, Since, Whereas, After), about 5%
- Transition-initial sentences | matches neither | about 12 of 170, about 7%, above both; five sit in the limitations paragraph
- "since" per 1k | matches neither | 2 uses (P59, P64), about 0.55 per 1k, between the two profiles
- "while" per 1k | matches student | about 11 uses, about 3 per 1k
- Oxford comma share | matches student | about 11 of 13 lists; exceptions "0 ms, 75 ms, 150 ms and 225 ms", "GTX 1080 GPU and 64 GB of RAM"
- Spaced units | matches student | always spaced: "75 ms", "60 f/s", "240 Hz", "64 GB"
- "ms" vs "milliseconds" | matches student | "ms" throughout; "milliseconds" once, without a numeral ("a few milliseconds")
- Decimals per 1k | matches student | about 25 decimals, about 7 per 1k (66.6, 26.2, 6.73, 431.55)
- Headline N | matches student | "Thirtyone participants completed" (hyphen lost in extraction), "A total of 31 players"; no "(31)" doubling
- Person noun | matches student | "player(s)" dominates and "participants" is used for the sample; "users" survives about 8 times ("Our users", "across all users")
- Descriptives | matches student | "(M = 4.2, SD = 0.8)", spaced
- Effect sizes | matches advisor | none; one-way ANOVA only, no post hoc tests, no Bonferroni
- Caption style | matches student | fragments with final periods: "Figure 6: Overall QoE vs. spike magnitude. Mean with 95% confidence interval."; exception "Table 2: Participant Demographics"
- Definition before use | matches advisor | success rate is defined in its own paragraph (P42) before the figure paragraph (P43); QoE is named inside the figure paragraph (P45)
- Conclusion future work | matches student | "Future work could focus on"; then the advisor's second step, "Other future work could study"; no "Our future work is to"
- Roadmap | matches student and advisor | one sentence, seven clauses joined by semicolons (P7)
- Method sentence about the design | matches student | "we designed and conducted a user study" [P62]; "we conducted a user study with a modified version" [P21]
## E. If a writer with the advisor's habits imitated this paper
1. Present-tense related work ("investigate", "find"). This paper reports prior work in the past: "analyzed", "found", "showed", "reported".
2. "users" throughout. This paper says "players" for people in the game and "participants" for the sample; "users" is a leftover minority.
3. "Thirty-one (31) users". This paper spells the number once in the abstract and writes "A total of 31 players" or "A total of 31 participants" in the body.
4. Unspaced "M=3.9, SD=1.1". This paper writes "(M = 5.4, SD = 1.2)" in parentheses after a plain-language gloss ("approximately 5 days per week").
5. "milliseconds" or sparse units. This paper writes spaced "ms" every time and gives frame-time conversions in parentheses: "60 f/s (16.6 ms frame time)".
6. Short noun-phrase captions with no period. This paper uses two-part captions: content fragment, then "Mean with 95% confidence interval.", both with periods.
7. "Our future work is to ...". This paper opens with "Future work could focus on" and never commits the authors to a plan.
8. Third-person self-citation ("Liu et al. [n] find"). This paper uses "We [16] evaluated" and "We found that" for the first author's own earlier studies.
9. Limitations folded into the discussion or conclusion. This paper has a separate "6 Limitations" section built as one chain: "However, ... Additionally, ... Moreover, ... Furthermore, ... As a result,".
10. "We assess the effects of ... via a user study". This paper frames the aim as "Our study aims to bridge this gap by examining" and the method as "we conducted a user study".
## F. Register and word choice
- Academic vocabulary:
  1. exacerbated (worsened): "can be exacerbated by in-game computations" [P2]
  2. underexplored (little studied): "remain underexplored" [P4]
  3. predominantly (mostly): "2D platformers are predominantly navigation-centric" [P4]
  4. bridge this gap (fill): "Our study aims to bridge this gap" [P5]
  5. familiarize themselves (get used to): "to familiarize themselves with the best-case (0 ms)" [P6]
  6. instrumented (changed): "SuperTux Classic was instrumented to introduce controlled frametime spikes" [P28]
  7. deliberately (on purpose): "modified to deliberately create spikes in frametimes" [P1]
  8. predetermined (set): "each with predetermined spike durations" [P1]
  9. employ (use): "we employ a success rate metric" [P42]
  10. in conjunction with (together with): "can be used in conjunction with data from Figure 6" [P47]
  11. ascertain (find out): "to ascertain how frametime spikes must be limited" [P47]
  12. adversely affect (hurt): "Frametime spikes adversely affect both player performance" [P48]
  13. comparatively (fairly): "collecting items are comparatively unaffected" [P52]
  14. deteriorate (get worse): "both performance and enjoyment deteriorate noticeably" [P17]
  15. pronounced (strong): "is more pronounced in tasks requiring precise timing" [P64]
  16. subsequent (later): "For subsequent sessions, the stored ID was read" [P31]
- Nominal style: "Advancements in computer hardware and supporting software" [P2]; "variation in network conditions" [P3]; "the magnitude of the effect" [P58]; "player perception of visual smoothness" [P59]; "a degradation in visual smoothness" [P59]; "the task’s timing precision requirements" [P59]; "a clear negative correlation between frametime spike size and QoE" [P64]; "a significant decline in performance" [P64]; "minor fluctuations in QoE" [P60].
- Plain spots: "moving through the environment from point A to point B" [P4]; "Once the timer hits zero, a spike is thrown." [P28]; "to ensure their game(s) feel smooth to the player" [P59]; also the bare list lead-in "They are:" [P22].
- Verbs:
  - (a) Study or authors: investigate, examine, design, conduct, implement, modify, instrument, introduce, measure, use (also employ, calculate, focus). Typical: "This work investigates how frametime spikes impact players" [P1]; "we designed and conducted a user study" [P62]; "We implemented a task difficulty rubric" [P5]; "The local input latency was measured using a 1000 f/s camera" [P40].
  - (b) Data: show, confirm, indicate, suggest, affect, impact, degrade, lower, reduce, decline (also explain). Typical: "Table 5 shows the 𝑅2 values" [C]; "A one-way ANOVA confirmed a strong effect" [C]; "Figure 7 suggests tasks that require more precise timing" [C]; "larger spikes lead to lower success rates" [P52].
- One-sentence fingerprint:
  1. "Our study aims to bridge this gap by examining the effects of frametime spikes on 2D navigation-based tasks." [P5]
  2. "Unlike previous research that considered random stutters, we focus on their effects during specific in-game navigation tasks." [P20]
  3. "Each point is the mean value across all users for that condition, shown with a 95% confidence interval." [P43]
  4. "A one-way ANOVA confirmed a significant effect of spike magnitude on success rates, 𝐹(3, 976) = 6.73, 𝑝< 0.001." [P44]
  5. "This suggests that the impact of frametime spikes is more pronounced in tasks requiring precise timing." [P64]
