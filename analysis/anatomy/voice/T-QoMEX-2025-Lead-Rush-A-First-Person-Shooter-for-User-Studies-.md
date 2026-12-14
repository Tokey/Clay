# Voice: Lead Rush - A First-Person Shooter for User Studies and Understanding Effects of Frame Time Spikes (T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies-)
tokey_first | 2025 | QoMEX 2025
Note: short tool-and-dataset paper (about 2,050 words, about 98 sentences; all counts below are rough hand counts). It has no related work, discussion or limitations section.
## A. Section by section
### Abstract
- Moves in order (one paragraph, 7 sentences):
  - Field anchor: user studies matter for HCI, and especially for games.
  - Gap: commercial games cannot be customized and do not log enough ("Unfortunately, ...").
  - Artifact: "This paper introduces Lead Rush" plus what it is for.
  - Two capabilities: very high frame rates; hooks for frame time spikes.
  - What a researcher can do with it (three verbs in a list: configure, trigger, log).
  - Second contribution: a dataset from a user study, with what the logs contain.
  - Closing scope sentence: only "some analysis" is shown, as an illustration.
- Sentence shapes: openers "User studies are a cornerstone", "Unfortunately, commercial games have", "This paper introduces Lead Rush,", "Lead Rush is tuned to", "Researchers can configure Lead Rush’s", "This paper also introduces". All present tense. Agents are "This paper", "Lead Rush" and "Researchers"; no "we". One agentless passive (the last sentence). Lengths about 11 to 35 words; the first and sixth are the longest. One parenthesis, for the abbreviation "(QoE)". One spaced en dash aside. No numbers and no findings at all.
- Templates:
  - "{Method} are a cornerstone of {field} research, including measures of {X} and {Y}."
  - "Unfortunately, {existing tools} have limited {capability} and do not {log data} with sufficient detail for {purpose}."
  - "This paper introduces {System}, a {type} designed for conducting user studies on the effects of {factor}."
  - "{System} is tuned to {capability} and includes hooks to {manipulation}."
  - "This paper also introduces a dataset from a user study on the effects of {factor} on {outcome}."
  - "Some analysis of the dataset is presented to illustrate its use."
- Quotes:
  - "Lead Rush is tuned to run at extremely high frame rates and includes hooks to induce frame time “spikes”." [P1]
  - "Some analysis of the dataset is presented to illustrate its use." [P1]
  - "This paper introduces Lead Rush, a first-person shooter game designed for conducting user studies" [P1]
### Introduction
- Moves in order:
  - P2 Popularity anchor: games are major entertainment; FPS games have large player bases (4 citations), and are used in research (3 citations).
  - P3 Method and gap ladder: how user studies work; commercial titles unsuitable; moddable and open-source games partly usable; "Still, even these" fall short; researchers build bespoke games; flexible tools exist (own earlier tool cited only as a number, [9]); "However," each research area still needs its own game.
  - P4-P5 Contribution: "This work introduces" the game with its two design goals; further features; "In addition, this paper presents a dataset"; a closing sentence that sells the unused data.
  - P6 Roadmap: one sentence, three semicolon-joined clauses.
- Sentence shapes: openers "Computer games are a major", "Research assessing players’ gaming interactions", "Most commercial titles are largely", "With some effort, moddable FPS", "Still, even these do not", "As a result, many researchers". Present tense throughout, except the description of the earlier study ("was", "affected"). Passive for research practice ("is often conducted via user study", "can be used", "can be adapted"). Agents are games, researchers, "This work" and "this paper"; the only first-person word is "our conclusions" in the roadmap. Typical length 16 to 30 words; the contribution sentence runs about 41 words with a colon list. Citations sit at sentence end in groups. One number in the whole introduction: "(e.g., 500 Hz)".
- Templates:
  - "{Topic} are a major form of {domain} worldwide, with {subtype} ({ABBR}) attracting {large audience} [cites]."
  - "Research assessing {X} is often conducted via user study, where participants typically {task} while the system logs {data}."
  - "Most {existing options} are largely unsuitable for {purpose}, being too {flaw} and typically not {capability}."
  - "Still, even these do not provide enough {A} or readily expose {B} to make them generally usable."
  - "This work introduces {System}, specifically designed to {goal} (e.g., {value}) and with hooks to {manipulation}."
  - "The rest of this paper is organized as follows: Section II presents {A}; Section III describes {B}; and Section IV summarizes our conclusions."
- Quotes:
  - "As a result, many researchers turn to bespoke games designed and implemented for their specific study." [P3]
  - "However, the bespoke-game approach requires games for each area of specific research interest." [P3]
  - "Most commercial titles are largely unsuitable for user studies, being too large and unwieldy for general use" [P3]
  - "the wealth of data provided by Lead Rush could yield additional insights" [P5]
### Related work
- Absent as a section. Prior tools are covered in one introduction paragraph (P3), in present tense, as a ladder from commercial to moddable to open-source to bespoke games. The authors' own earlier studies appear in II-E (P24), in past tense and passive ("Lead Rush was also used in a study").
### System (II LEAD RUSH, subsections A to E)
- Moves in order:
  - P7 Section signpost: one sentence listing what the section covers.
  - P8 Overview: engine, design goal with a value, three feature nouns, the experimental harness, a video URL.
  - P9-P15 Five numbered run-in subheads (Core Gameplay Loop, Enemy Behavior, Heads Up Display, Weapon Dynamics, Scoring): each is a chain of plain rule statements with concrete parameter values.
  - P16 Mechanism: how a spike is produced in the main loop.
  - P17-P20 Bulleted list of three trigger events, each "Label: when the player ..." followed by the safeguard.
  - P21-P22 Configuration: file names, what they set, pointer to the repository URL on its own line.
  - P23 Logging: what is logged, at what granularity, when it is saved.
  - P24 Use in studies: two earlier studies, with the second study's result in one long sentence.
- Sentence shapes: openers "Lead Rush is an FPS", "The player controls their avatar", "The enemy avatar is a", "If the orb comes in", "The weapon has unlimited reloads,", "Frame time spikes can be". Simple present, third person; the grammatical subject is the game, the enemy, the player or the weapon, never "we". Passives for mechanisms ("is implemented", "is enforced", "is detected", "are buffered", "is shifted"). Many short declaratives (9 to 15 words) mixed with 25 to 38 word sentences. Three "If ..." conditionals. Parentheses give values and glosses: "(1500+ Hz)", "(i.e., do not propagate projectiles)", "(with nanosecond precision)". Numbers are design parameters with spelled-out units ("4 meters", "100 milliseconds").
- Templates:
  - "This section describes {System}, highlighting {A}, {B} and {C}."
  - "{System} is a {type} developed using {engine} and designed and implemented to {goal} ({value})."
  - "If {condition}, {object} {reacts}, {participial consequence}."
  - "{System} is instrumented to allow for the introduction of controlled {manipulation} during {events}."
  - "By default, players {earn X} but {lose Y} each time {event}."
  - "For a complete list of {options}, see the {System} git repository:"
- Quotes:
  - "Enemies are computer-controlled and encountered one at a time." [P9]
  - "Lead Rush is instrumented to allow for the introduction of controlled frame time spikes during key game events." [P16]
  - "The reload animation takes about 2 seconds to complete and blocks shooting, regardless of its source." [P14]
  - "Log values are buffered in memory and saved to disk at the end of each round" [P23]
### Results (III FRAME TIME ANALYSIS DATASET)
- Moves in order:
  - P25 Purpose of the section (illustration plus data release); study in one purpose-fronted sentence; headline N and conditions; session contents and equipment (pointer to Table I).
  - P26-P27 Dataset layout: folders, files, formats; URL on its own line.
  - P28 One-sentence bridge: two dependent variables will be shown.
  - P29 "Player Performance:" run-in label; figure and axes; what a data point is; main effect; null conditions; contrast; caveat.
  - P30 One-sentence takeaway paragraph.
  - P31 "Player QoE:" run-in label; figure by analogy to the previous one; findings; takeaway as the last sentence.
- Sentence shapes: openers "This section introduces a dataset", "To evaluate the effects of", "Thirty-eight (38) participants played", "For each participant, data was", "Only spikes during targeting caused", "In contrast, spikes during targeting". This is the only place with "we" ("we used", "we show"). Procedure and findings in simple past; figure description and takeaways in present. Subjects of finding sentences are the conditions ("Spikes during reload and mouse movement"), not the players. Lengths 11 to 38 words; finding sentences are short (11 to 18 words).
- Templates:
  - "To evaluate the effects of {factor} on {outcome}, we used {System} in a controlled lab user study [cite]."
  - "{Number-word} ({N}) participants played {k} rounds each, with {manipulation} ({range}) triggered during {A}, {B}, or {C}."
  - "To illustrate possible uses of the dataset, we show analysis of the impact of {factor} for {two measures}."
  - "Only {condition} caused a visible drop in {measure}."
  - "{Other conditions} did not impact {measure} much, as indicated by the relatively flat data trends."
  - "This highlights that {factor A} matters as much as or more than {factor B} for {outcome}."
- Quotes:
  - "Only spikes during targeting caused a visible drop in target eliminations." [P29]
  - "However, even for targeting, small 75 ms spikes did not degrade performance much." [P29]
  - "There was no clear flat region – QoE declined as spike magnitude increased" [P31]
  - "This shows that both spike timing and spike size impact perceived QoE." [P31]
### Discussion and limitations
- Absent. No limitation is stated anywhere; the closest is the scope remark that only the primary variables "have been analyzed" [P5].
### Conclusion and future work
- Moves in order:
  - P32 Restate the artifact in one definitional sentence; restate what it supports; two findings from studies using it, as an inline "1) ...; and 2) ..." list, each ending in a self-citation.
  - P33 Two future-work sentences, both starting "Future work can": reuse the game; reanalyze the dataset.
- Sentence shapes: openers "Lead Rush is a customize-able", "It supports configurable experimental conditions", "Studies using Lead Rush show:", "Future work can use Lead", "Future work can also analyze". All present tense, no "we" or "our". Numbers only as thresholds ("90 Hz", "500 Hz"). One hedging parenthesis: "(relative)".
- Templates:
  - "{System} is a {adjective} {type} designed for user studies on the effects of {factors} on players."
  - "It supports {A} and {B} for running experiments and logging data."
  - "Studies using {System} show: 1) {finding A} [cite]; and 2) {finding B} [cite]."
  - "Future work can use {System} for {A}, {B} or even {C}."
  - "Future work can also analyze the released {dataset} for additional insights or comparative purposes."
- Quotes:
  - "It supports configurable experimental conditions and a test harness for running experiments and logging data." [P32]
  - "the (relative) timing of frame time spikes, not just their duration, affects player performance and experience" [P32]
  - "Future work can also analyze the released public frame time spike dataset for additional insights or comparative purposes." [P33]
## B. Results reporting
- Bringing in a figure, step by step: (1) a run-in label names the dependent variable ("Player Performance:"); (2) the figure is the grammatical subject and both axes are named in parentheses; (3) one sentence says what a mark is and what its error bar is; (4) the main finding, fronted by "Only"; (5) the flat conditions, with the visual evidence named; (6) "In contrast," for the condition that moves; (7) "However, even for" a caveat at the smallest level; (8) a takeaway starting "This highlights that" or "This shows that".
  - "Figure 2 depicts the number of enemies a player destroyed per round (on the y-axis) versus the spike magnitude/duration (on the x-axis)." [P29]
  - "Figure 3 shows similar analysis as performance, but with the y-axis depicting QoE based on a 5-point scale (1-low to 5-high)." [P31]
- The second figure is read by analogy with the first, so only the axis that changed is described. Table I is never read; it is only pointed to: "(specs reported in Table I)".
- Formats used (each once): "Thirty-eight (38) participants"; "20 rounds each"; "(0–675 ms)"; "approximately 30 minutes"; "two practice rounds, and 18 main experiment rounds"; "a 95% confidence interval"; "small 75 ms spikes"; "a 5-point scale (1-low to 5-high)"; "from 7 Hz to 90 Hz"; "above 120 Hz"; "even up to 500 Hz"; "(1500+ Hz)"; "after 100 milliseconds"; "3.1 meters per second"; "about 2 seconds"; "10 points per hit".
- No test statistics, p-values, means, SDs or effect sizes anywhere; the only inferential device is the confidence interval drawn in the figures.
- Tense, person and hedging: figure sentence in present ("depicts", "shows", "is"); findings in simple past ("caused", "did not impact", "degraded", "declined"); takeaways in present ("matters", "impact"). No "we" in the finding sentences. Hedging is done with degree words, not modals: "a visible drop", "not ... much", "relatively flat", "no clear flat region". Before a finding comes the condition name; after it comes the visual evidence ("as indicated by the relatively flat data trends") or the takeaway.
- Number load: values live in the figures. The finding sentences in P29 to P31 carry 0 or 1 number each (only "75 ms" and the scale anchors). The numbers that do appear in prose are design values in the system and procedure text. Most number-dense prose sentence: "Thirty-eight (38) participants played 20 rounds each, with frame time spikes (0–675 ms) triggered during reloading, fast mouse movement, or targeting." [P25]
## C. Characteristic words
1. "Unfortunately," - "Unfortunately, commercial games have limited options for customization"
2. "Still, even" - "Still, even these do not provide enough configuration options"
3. "As a result," - "As a result, many researchers turn to bespoke games"
4. "However," - "However, even for targeting, small 75 ms spikes"
5. "In addition," - "In addition, this paper presents a dataset from a user study"
6. "In contrast," - "In contrast, spikes during targeting caused a degradation"
7. "some" (modest quantity) - "With some effort", "shows some analysis", "Some analysis of the dataset"
8. "typically" - "participants typically play parts of games with controlled parameters"
9. "largely" - "largely unsuitable for user studies"
10. "even" - "even up to 500 Hz", "or even general user studies"
11. "This paper introduces / presents" - "This paper also introduces a dataset"
12. "designed and implemented" - "designed and implemented to run at consistent, ultra-high frame rates"
13. "hooks" - "with hooks to trigger frame time “spikes”"
14. "key" - "key implementation details", "key game events", "Key parameters"
15. "specific" - "specific player actions", "specific types of experiments", "specific research interest"
16. "to illustrate" - "To illustrate possible uses of the dataset"
17. "not ... much" - "did not impact performance much"
18. "once again" - "Spikes during targeting once again show a drop"
19. "additional insights or comparative purposes" (used twice) - "could yield additional insights and be used for comparative purposes"
20. "via" and "along with" - "conducted via user study"; "along with key enemy status and angles"
## D. Against the reference profiles
- Mean sentence length | matches student | about 21 words (about 2,050 words over about 98 sentences, rough)
- Short sentences (share) | matches student | about 12 of 98 sentences are 12 words or fewer, e.g. "Enemies are computer-controlled and encountered one at a time."
- One-sentence paragraphs | matches student | about 5 of 27 paragraphs (P6, P7, P17, P28, P30), roughly 19%
- "we" per 1k words | matches neither | 2 uses in total ("we used", "we show"), about 1.0 per 1k; lower than both
- "our" per 1k words | matches neither | 1 use ("our conclusions"), about 0.5 per 1k; lower than both
- Past-tense verb share | matches neither | roughly 20 of 170 finite verbs are past, between the two; the system text is all present
- Related work tense | matches advisor | others' tools in present: "can be used for some studies", "many researchers turn to bespoke games"
- Own earlier work | matches student | passive: "Lead Rush was also used in a study assessing the impact of high frame rates"
- Hedges per 1k | matches student | about 20 hedges, roughly 10 per 1k ("largely", "typically", "about", "relatively", "could")
- Subordinator-initial sentences | matches advisor | about 5 of 98 ("If the orb comes in contact", "While the primary independent variables")
- Transition-initial sentences | matches neither | about 8 of 98, above both ("Unfortunately,", "Still,", "However,", "In contrast,")
- "since" per 1k | matches student | zero uses
- "while" per 1k | matches student | 6 uses, about 2.9 per 1k
- Citation rate per 1k | matches neither | 11 bracket groups, about 5.4 per 1k, midway between the two
- Oxford comma share | matches advisor | about 10 of 15 lists (67%); without: "player behavior, performance and perception"
- Spaced units | matches student | every unit is spaced: "75 ms", "500 Hz", "(0–675 ms)"
- "ms" / "milliseconds" | matches advisor | 2 "ms" and 2 "milliseconds"; long units spelled out ("3.1 meters per second")
- Decimals per 1k | matches neither | only 3 decimals (0.9, 1.1, 3.1), about 1.5 per 1k
- Headline N | matches advisor | "Thirty-eight (38) participants" (word plus numeral in parentheses), but with "participants"
- Person noun | matches student | "player(s)" throughout; "participants" for the study sample; "users" only 3 times
- Descriptives | matches neither | none reported; values are left to the figures
- Effect sizes | matches advisor | none (tool paper with illustrative analysis only)
- Caption style | matches student | fragments with a final period: "Eliminations vs. frame time spikes during actions."; Fig. 1 caption has four sentences
- Definition before use | matches student | inside the figure paragraph: "Each data point is the mean value for all users"
- Conclusion future work | matches student | impersonal, with "can" in place of "could": "Future work can use Lead Rush for"
- Roadmap | matches advisor and student | one sentence, semicolon-joined: "Section II presents Lead Rush; Section III describes"
- Method sentence about the design | matches student | past with "we": "we used Lead Rush in a controlled lab user study"
- Numbers per 100 words | matches neither | about 35 numerals, roughly 1.7 per 100 words; lower than both
## E. If a writer with the advisor's habits imitated this paper
1. They would write "we" throughout. This paper uses "we" twice and "our" once; the agents are "This paper", "This work", "Lead Rush", "The game" and "Researchers".
2. They would call the people "users". This paper says "the player" and "players" for anyone in the game and "participants" for the sample; "users" appears only three times.
3. They would drop the final period from captions. Every caption here ends in a period, and the screenshot caption explains the picture in four full sentences.
4. They would define the measure in a separate sentence before the figure paragraph. Here the axes and the data points are defined inside the figure paragraph, right after "Figure 2 depicts".
5. They would report findings in the present tense. Here findings are in simple past ("caused", "degraded", "declined"); present is kept for the figure sentence and the takeaway.
6. They would write "Our future work is to ...". Here both sentences are impersonal and start "Future work can".
7. They would use "since" for reasons. This paper never uses it; reasons come through "so that", "As a result," and participial phrases ("being too large and unwieldy").
8. They would write the study sentence in the present ("We assess ... via a user study"). Here it is purpose-first and past: "To evaluate the effects of ..., we used Lead Rush in a controlled lab user study".
## F. Register and word choice
- Academic vocabulary:
  1. "cornerstone" - "User studies are a cornerstone of human-computer interaction research"
  2. "sufficient" - "with sufficient detail for use in such studies"
  3. "granularity" - "not gathering data at sufficient granularity"
  4. "unwieldy" - "too large and unwieldy for general use"
  5. "bespoke" - "many researchers turn to bespoke games"
  6. "induce" - "includes hooks to induce frame time “spikes”"
  7. "facilitate" - "to facilitate user study experiments"
  8. "paradigms" - "many common core FPS gameplay paradigms"
  9. "instrumented" - "Lead Rush is instrumented to allow for the introduction"
  10. "initiates" - "when the player initiates a weapon reload"
  11. "proximity" - "direction and proximity of the enemy"
  12. "unpredictability" - "oscillating over time to introduce unpredictability"
  13. "albeit" - "albeit more gradually"
  14. "degradation" - "caused a degradation in performance correlating with spike size"
  15. "yield" - "could yield additional insights"
- Nominal style:
  1. "limited options for customization"
  2. "measures of user performance and quality of experience"
  3. "a visual indication of direction and proximity of the enemy"
  4. "the introduction of controlled frame time spikes"
  5. "the precise timing and occurrence of each spike"
  6. "a degradation in performance correlating with spike size"
  7. "a visible drop in target eliminations"
  8. "player perception of smoothness"
- Plain spots:
  1. "For example, if the bar is on the left, it means the enemy is offscreen" [P13]
  2. "so that the player avatar cannot outrun the enemy over time" [P12]
  3. "Spikes during reload and mouse movement did not impact performance much" [P29]
- Verbs:
  - (a) What the paper, authors or system do: introduces, presents, describes, shows, summarizes, used, designed, implemented, logs, supports. "This paper introduces Lead Rush" [P1]; "Section II presents Lead Rush" [P6].
  - (b) What the data show: depicts, shows, caused, did not impact, degraded, declined, highlights, impact, affects, benefit. "Only spikes during targeting caused a visible drop" [P29]; "QoE declined as spike magnitude increased" [P31].
- One-sentence fingerprint:
  1. "Some analysis of the dataset is presented to illustrate its use." [P1]
  2. "Still, even these do not provide enough configuration options or readily expose internal data to make them generally usable for user study-based research." [P3]
  3. "As a result, many researchers turn to bespoke games designed and implemented for their specific study." [P3]
  4. "Each data point is the mean value for all users, shown with a 95% confidence interval." [P29]
  5. "This highlights that when a spike occurs matters as much as or more than spike duration for performance." [P30]
