# Voice: Latency Can Kill: Precision and Deadline in Online Games (C-Conf-2010_precision-deadline-mmsys)
claypool_first | 2010 | Proceedings of the First ACM Multimedia Systems Conference (MMSys)
## A. Section by section

### Abstract
- Moves in order: [P1] background (network growth, latency "can often degrade" play); gap ("knowledge about the effects of latency on classes of games ... is lacking"); contribution ("This paper presents a broad" classification); method (controlled experiments); benefit (designers, network engineers, players).
- Sentence shapes: one paragraph, 8 sentences, all declarative, about 15-35 words each, no first person, no numbers. Openers: "The growth in network capacities" [P1]; "While online games perform well" [P1]; "The precise impact that latency has" [P1]; "This paper presents a broad" [P1]; "The foundation of the game classification" [P1]; "Experiments with controlled amount of" [P1]. Present for claims, present perfect for prior work ("has been studied"). Subjects are the topic (latency, the classification) more often than the authors.
- Templates:
  - "While {class} perform well under many {conditions}, {factor} can often degrade {outcome}."
  - "The precise impact that {factor} has on {outcome} depends upon {moderator}."
  - "This paper presents a {adjective} classification of {objects} based on {criteria}."
  - "Experiments with controlled amount of {A}, {B} and {C} support the {model}."
- Quotes: "The precise impact that latency has on online gameplay depends upon the game type and the actions within the game." [P1]; "Experiments with controlled amount of precision, deadline and latency support the classification." [P1]; "game designers, network engineers and game players themselves" [P1].

### Introduction (P2-P12; the classification, phase and action material P13-P33 is unheaded, see next block)
- Moves in order:
  - growth: [P2] access-network growth spurred online games ("The growth in availability and capacity of access networks to the home has spurred").
  - challenge: [P3] best-effort network problems; latency as bottleneck ("remains as the primary bottleneck for online game performance").
  - prior numbers: [P4] latency ranges from earlier measurement work, all in milliseconds, closing on an effect claim ("can severely degrade the performance of online games and ruin the fun for the players").
  - phases: [P5] "Fortunately, not all forms" turn from background to the play phase.
  - play phase: [P6] genre examples as a parallel list.
  - hook: [P7] the model is introduced through "our position paper [3] proposed" and two properties.
  - scope: [P8] "This paper describes game genres and player actions", plus the experimental design in one sentence.
  - results preview: [P9] hedged result with a caveat ("it should be noted that").
  - contributions: [P10] numbered 1) 2) 3) audience list.
  - roadmap: [P11-P12] one semicolon-joined sentence, split by a footnote.
- Sentence shapes: P2 has 4 long sentences (about 20-37 words); P3 has 4; P4 has about 9. Openers: "The growth in availability" [P2]; "Correspondingly, online games have seen an equivalent growth" [P2]; "The best-effort nature of the Internet" [P3]; "Most online games are designed" [P3]; "Typical LAN latencies, for example," [P4]; "Fortunately, not all forms of" [P5]. Present for background, present perfect for prior studies, past only for the own position paper ("proposed"). Actors are "online games", "players", "this paper". Parenthetical abbreviation "(QoS)" [P10]. Numbers: digits for measurements ("100s of milliseconds"), words for small counts.
- Templates:
  - "{Thing} has spurred {growth} of {X}, and {Y} have seen an equivalent growth in {Z}."
  - "Previous studies have empirically determined the {bounds} for {network type}."
  - "This paper describes {A} and {B} and revisits {model} to provide a clear point of reference."
  - "The results presented in this paper are useful for: 1) {audience}, ...; and 2) {audience}."
- Quotes: "The best-effort nature of the Internet poses several challenges for the real-time interaction required for online games" [P3]; "Typical LAN latencies, for example, are quite small, usually only a few milliseconds." [P4]; "The results presented in this paper are useful for" [P10].

### Background: classification, phases and actions (P13-P33; no heading in the extract)
- Moves in order: [P13] common belief with a citation ("[4]") set against the claim that latency should not affect all games equally; [P14-P15] two interaction models defined, each with a figure callout; [P16-P20] phases as a bullet list (Setup, Synchronization, Play, Transition), each with an example and a bitrate claim; [P21] length caveat; [P22] action types per genre; [P23] two definitions; [P24] disparity claim with weapon examples; [P25] FPS-versus-RTS comparison; [P27] summary principle; [P28-P29] client-server mechanism; [P30-P33] one worked example per dimension, each closed by a one-sentence "insight" paragraph.
- Sentence shapes: definitional openers "Deadline is the time required to complete the action" [P23]; "Precision is the degree of accuracy" [P23]; model definitions "Games with the Avatar interaction model typically have either" [P14]; bullet openers "During the Setup phase, players hosting a game" [P17]; "Different player actions have disparate deadline and precision requirements." [P24]. Present for models, past or present for examples. About 8 "For example" openers across P16-P25.
- Templates:
  - "Games with the {model} interaction model typically have either {A} or {B}."
  - "{Term} is the {degree} required to {verb} the {object} successfully."
  - "{Action} in {genre} generally has {high} precision and {tight} deadline requirements."
  - "This example illustrates our {ordinal} insight: For a given {action}, the {x} the {p}, the {y} the {effect}."
- Quotes: "Games with the Avatar interaction model typically have either a first person perspective" [P14]; "Precision is the degree of accuracy required to complete the interaction successfully." [P23]; "This example illustrates our first insight: For a given game action, the higher the precision required the greater the impact of latency on performance." [P31]

### Related work
- Absent as a section. Prior work sits inside the Introduction [P4], the unheaded background [P13], the captioned method [P49] and the Conclusions [P57].
- Moves in order: [P4] earlier latency measurements; [P57] "Previous work [3] has looked at the relative impact of latency across game genres." (the authors' own prior paper).
- Sentence shapes: prior work is written in present perfect ("have empirically determined", "has looked at"); "found" and "showed" never appear. Citations are bracketed numerals placed at the end of the clause.
- Templates:
  - "Previous studies have empirically determined the {bounds} for {scope}."
  - "Previous work [{n}] has looked at the {relative impact} of {factor} across {groups}."
- Quotes: "Previous studies have empirically determined the lower bounds for network latency" [P4]; "Previous work [3] has looked at the relative impact of latency across game genres." [P57]

### Methodology (P34-P50; Sections 6.1-6.5)
- Moves in order: [P34] approach summary, a one-sentence paragraph; [P35] game selection with criteria and a popularity figure ("an average of 20 servers with 2+ players"); [P36] performance measure and a rough activity rate; [P38] two goals as numbered items; [P39] precision and deadline manipulations; [P40] bot tuning found during pilots; [P41] timing fix; [P42] code mechanism; [P43] design decision with its reason; [P44] pilot tables read qualitatively; [P45] baseline choice; [P46-P47] duration choice with a figure; [P48] factor design; [P49] latency levels tied to cited thresholds; [P50] hardware note.
- Sentence shapes: procedural past passive ("was modified", "were run", "was determined"): "Tests with the baseline game were run for durations of up to 12 hours" [P47]; "All games were run on machines that more than met" [P50]. Subject-first present for system description: "Players command a single tank" [P35]. "Our baseline had eight computer-controlled tanks" [P45]. Person: "our" in about 10 sentences, no "we", agent usually the object or the procedure.
- Templates:
  - "{Variable}, {definition}, was controlled by changing the {manipulated object}."
  - "After {condition}, it was determined that {value} produced better {outcome}."
  - "{Option} was chosen as the test duration for all subsequent tests."
  - "Our approach to {evaluate} and {validate} {model} was to modify {object} to allow {controlled experiments}."
- Quotes: "Precision, the accuracy required for an action, was controlled by changing the tank size." [P39]; "Thus, two-hours was chosen as the test duration for all subsequent tests." [P47]; "Since our intent was to explore the effects of latency for more typical game architectures" [P43]

### Results or analysis (P51-P53; Figure 13 and 14 text in the captions block)
- Moves in order: [P51] figure callout and purpose; axes with units; what a data point and a trend line are; the control condition; the pattern; interpretation. [P52] extreme-combination run and its reason. [P53] table reading with direction and corner labels. Captions block: Figure 14 repeats the same structure ("As before, the x-axis is the latency").
- Sentence shapes: "Figure 13 shows the analysis of the data to evaluate latency and precision." [P51]; "Table 4 presents the results, setup to align with Figure 8" [P52]; "From the table, actions that have a higher precision and tighter deadline" [P53]; "With no induced latency (0 on the x-axis) the scores for the player vary" [P51]; "Each data point is the score achieved by one player (bot)" [P51]. Present for what a figure shows, past for what a run did. Subjects are "the figure", "this shape", "the table", "the games", "the player", not the authors.
- Templates:
  - "Figure {n} shows the analysis of the data to evaluate {factor} and {factor}."
  - "The x-axis is the {measure} ({unit}) induced, and the y-axis is the {score} ({definition})."
  - "This shape suggests that {group} with {condition} are more affected by {factor} than are {group}."
  - "From the table, {condition A} result in a lower score for {player} than {condition B}."
- Quotes: "Figure 13 shows the analysis of the data to evaluate latency and precision." [P51]; "This shape suggests that the games that have actions that require more precision" [P51]; "From the table, actions that have a higher precision and tighter deadline" [P53]

### Discussion
- Absent as a separate section. Interpretation is folded into Results [P51, P53] and the opening of Conclusions [P57-P59].

### Limitations
- Absent as a labelled section. Scope limits appear in Conclusions: "this game classification really only provides tendencies for the effects of latency on the specific game" [P58]. Single-game and bot-only caveats appear unlabelled in methods [P45, P50].

### Conclusion and future work
- Moves in order: [P55] restates topic and bitrate argument; [P56] phase summary; [P57] genre contrast and framing; [P58] scope caveat, then the model restated; [P59] validation summary; [P60] audience list; [P61] future work in one sentence.
- Sentence shapes: "Since most online games have a relatively low bitrate and are somewhat resistant to network loss" [P55]; "However, not all player-to-game interactions are equally sensitive to latency." [P56]; "Our ongoing work studies how the precision-deadline model is impacted" [P61]. Present for claims, past for the experiment only when recalling it.
- Templates:
  - "Overall, these results provide quantifiable data that support the {model}."
  - "Our ongoing work studies how the {model} is impacted by {factor}."
  - "However, this {thing} really only provides tendencies for the effects of {factor} on the specific {thing}."
- Quotes: "Overall, these results provide quantifiable data that support the precision-deadline model." [P59]; "Our ongoing work studies how the precision-deadline model is impacted by latency compensation techniques." [P61]; "this game classification really only provides tendencies for the effects of latency on the specific game" [P58]

## B. Results reporting
- Figure intake, step by step:
  1. Name the figure in a sentence that states its purpose: "Figure 13 shows the analysis of the data to evaluate latency and precision." [P51]
  2. Give axes with units in brackets: "The x-axis is the latency (in milliseconds) induced, and the y-axis is the score (kills-deaths)." [P51]
  3. Define a data point and what the trend lines split on: "Each data point is the score achieved by one player (bot) with induced latency" [P51].
  4. Read the control condition first: "With no induced latency (0 on the x-axis) the scores for the player vary" [P51].
  5. Describe the shape in plain words ("a general fan shape"), then interpret it in one "This shape suggests that" sentence [P51].
  6. Tables are read by direction and corner, not cell by cell: "actions that have a higher precision and tighter deadline (bottom left) result in a lower score" [P53].
  - Second example, from the captions block: "Figure 14 shows the analysis of the data to evaluate latency and deadline." followed by "As before, the x-axis is the latency."
- Formats for statistics and numbers (each quoted once):
  - Integer score difference: "calculated as the difference between the number of kills and the number of deaths" [P36].
  - Approximate rate: "with a hit rate of about 25%" [P36].
  - Multiplier pairs: "(0.25x and 4x for each)" [P52].
  - Durations in words with a hyphen: "a six-hour, 1v1 baseline test" [P44].
  - Latency ranges with digits and plural: "10s of milliseconds into the 100s of milliseconds" [P4].
  - Tolerance with "within about": "the fidelity of induced latencies is only within about 15 milliseconds" [P41].
  - Parenthetical duration: "(about 3.5 seconds)" [P40].
  - Qualitative comparison with no number: "player 2 has a substantially higher score and better hit percentage" [P44].
  - No test statistics, no M and SD, no p values, no effect sizes or confidence intervals anywhere in the extract.
- Tense, person and hedging: present for showing ("Table 1 shows", "Figure 13 shows", "Table 4 presents"); past for procedures and pilot runs ("were run", "was observed", "it was determined"). No "we"; "our" only in purpose clauses ("for our measurement purposes" [P41]). Hedges sit before the claim: "generally", "about", "approximately", "suggests". Before a number comes a condition clause ("where player 1 is lagged by 1000 milliseconds" [P44]). After a number comes a comparative ("higher", "lower", "less sensitive") and an interpretation, rarely a second number.
- Number load: most values sit in Tables 1-4 and Figures 12-14, not in prose. Prose carries a few run parameters (eight tanks, two-hour tests, 1000 milliseconds, 0.25x and 4x). A typical results paragraph (P51, about 150 words) carries about 2 numerals, roughly 1 per 100 words; methods carry about 3 per 100 words. Most number-dense prose sentence: "the kill and/or death rate is about 1.5 per minute with a hit rate of about 25%" [P36] (two numerals and a decimal in 17 words).

## C. Characteristic words
1. this paper: "This paper describes game genres and player actions" [P8]
2. depends upon: "depends upon an understanding of the interactions required" [P7]
3. For example,: "For example, shooting in an FPS game generally has high precision" [P24]
4. However, it should be noted that: "However, it should be noted that the variance in player performance" [P9]
5. Thus,: "Thus, FPS Sniper and Racing are sensitive to latency" [P27]
6. In general,: "In general, the further an action is from the origin" [P27]
7. generally: "were generally more affected by latencies than games with lower precision" [P9]
8. relatively: "have a relatively low bitrate" [P55]
9. quite: "Typical LAN latencies, for example, are quite small" [P4]
10. substantially: "player 2 has a substantially higher score" [P44]
11. particularly: "made the bots perform particularly poorly" [P40]
12. in order to: "in order to observe any compound effects" [P52]
13. as opposed to: "as opposed to an exact location for an FPS movement" [P25]
14. tend to be: "tend to be less sensitive to latency" [P7]
15. while (mid-sentence contrast): "while other actions such as selecting a set of troops" [P7]
16. Since (clause opener): "Since most online games have a relatively low bitrate" [P55]
17. fairly: "were fairly straightforward" [P39]
18. noticeably: "have noticeably more variance across tanks" [P47]
19. approximately: "is approximately the tolerable threshold measured" [P49]
20. arguably / really only: "arguably the most important and interesting aspect" [P6]; "really only provides tendencies" [P58]
- People nouns: "players" and "the player" dominate; "game players themselves" [P1]; "bots" for computer players.
- Hedge cluster: may ("a tank may only fire one bullet" [P40]), can, often, generally, roughly ("roughly a lower bound of approximately 50 milliseconds" [P4]), about.

## D. Against the reference profiles
Mean sentence length | matches advisor | rough, not counted: most body sentences run 18-30 words
Short sentences (share) | matches neither | about 3-5% under 10 words (rough): "Thus, FPS Sniper and Racing are sensitive to latency" [P27]
Paragraph | matches neither | intro and results paragraphs about 90-150 words, longer than the 70-word norm (rough)
One-sentence paragraphs | matches advisor | about 5 of about 60 body paragraphs: "This example illustrates our first insight" [P31]; also P33, P34, P50, P60
we per 1k | matches neither | no "we" found in the extract; self-reference is "our", "this paper" and passive
our per 1k | matches advisor | roughly 3-4 per 1k: "Our game classification, based on [7]" [P14]; "Our ongoing work studies" [P61]
Past-tense share | matches neither | rough: past dominates Methods and Results (P36-P53), near zero in Introduction; overall between the two profiles
Present-tense share | matches advisor | rough: present dominates Abstract, Introduction, background and Conclusions (P1-P33, P55-P61)
Related work tense | matches neither | present perfect, not past or present simple: "Previous studies have empirically determined" [P4]
Own earlier work | matches neither | first person with a past verb: "our position paper [3] proposed a novel categorization" [P7]
Hedges per 1k | matches advisor | rough, about 10-13 per 1k: "generally", "often", "roughly", "approximately", "about" ([P4])
Subordinator-initial | matches advisor | rough, about 4-5% of sentences: "While early online games featured" [P2]; "Since most online games" [P55]; "When the deadline to complete" [P32]
Transition-initial | matches neither | above both, about 1 in 8 sentences: "For example, shooting in an FPS game" [P24]; "However, this game classification" [P58]
since per 1k | matches advisor | about 1-1.5 per 1k: "since moving across the virtual world" [P25]
while per 1k | matches neither | about 5 per 1k, above both: "while other actions such as selecting a set of troops" [P7]
Citation rate per 1k | matches neither | about 3-4 per 1k, below both (rough): "[5]" three times in P49 alone
Oxford comma share | matches neither | no serial comma in any list found: "build, combat and explore" [P22]
Spaced units per 1k | matches advisor | about 3 per 1k, always spelled out: "A latency of 100 milliseconds is approximately the tolerable threshold" [P49]
ms per 1k / milliseconds per 1k | matches neither | "ms" 0 per 1k; "milliseconds" about 4 per 1k, above both: "1000 milliseconds" [P44]
Decimals per 1k | matches neither | below both, about 4 in the body: "(about 3.5 seconds)" [P40]
Headline N | matches student | spelled-out count with no digit or parenthetical: "Eight tanks provided enough action" [P45] (weak; one instance)
Person noun | matches student | "players" throughout, "users" never appears: "game players themselves" [P1]
Descriptives | matches neither | no M or SD anywhere; both profiles report them: "nearly the same" [P44]
Effect sizes | matches advisor | none reported: no dz, eta or d
Caption style | matches student | fragment with final period: "Figure 11: BZFlag, A Third Person Avatar Game in which Players Drive a Tank and Shoot Opposing Tanks." (captions block)
Definition before use | matches advisor | weak: separate definition sentence before the example: "Deadline is the time required to complete the action" [P23]; an inline appositive also appears ("Precision, the accuracy required for an action," [P39])
Conclusion future work | matches advisor | "Our ongoing work studies how the precision-deadline model is impacted" [P61]
Roadmap | matches student and advisor (both) | one semicolon-joined sentence split by a footnote: "Section 2 presents our game classification based on player perspective" [P11]
Method sentence about the design | matches advisor | "Our approach to evaluate and empirically validate" [P34], then passive "was to modify"; no "we designed"
Nominalizations per 1k | matches advisor | rough, heavy: "the proliferation in development and deployment" [P55]
Numbers per 100 words | matches advisor | rough: about 1 per 100 in background, about 3 per 100 in methods

## E. If a writer with the student's habits imitated this paper
1. Writes "we designed and executed" and uses "we" throughout. This paper never uses "we"; it writes "Our approach ... was to modify" [P34] and passive "were run" [P47].
2. Reports prior work in past tense ("found", "showed"). This paper uses present perfect: "Previous studies have empirically determined" [P4], "Previous work [3] has looked at" [P57].
3. Writes "25 ms" and "ms". This paper spells "milliseconds" in full ("A latency of 100 milliseconds" [P49]), writes small counts as words ("Eight tanks" [P45]) and "six-hour" [P44].
4. Adds serial commas. This paper writes "build, combat and explore" [P22] and "setup, synchronization and transition" [P56].
5. Adds M, SD, dz or Bonferroni. This paper reports only qualitative gaps: "player 2 has a substantially higher score and better hit percentage" [P44].
6. Keeps sentences short and punchy with a high share of one-line paragraphs. This paper runs long, clause-stacked sentences with glosses such as "(i.e. smaller tanks)" [P51] and only about 8% one-sentence paragraphs.
7. Closes with "Future work could ...". This paper says "Our ongoing work studies how" [P61].
8. Writes number-first results prose that restates values. This paper goes figure, axes, data point, control, pattern, then one "This shape suggests that" interpretation [P51], and seldom restates a value.

## F. Register and word choice
- Academic vocabulary (15, each where a plainer word exists):
  - ameliorate (reduce): "designed to ameliorate the effects of network latency" [P61]
  - fidelity (accuracy): "the fidelity of induced latencies is only within" [P41]
  - disparate (different): "have disparate deadline and precision requirements" [P24]
  - proliferation (growth): "proliferation in development and deployment" [P55]
  - escalation (increase): "The escalation in the popularity of online games" [P2]
  - empirically (by measurement): "Previous studies have empirically determined" [P4]
  - proxy (middleman): "to act as a proxy between the bots and the server" [P42]
  - granularity (detail): "The granularity of time keeping in BZFlag" [P41]
  - emulated (simulated): "were emulated by changing the tank size" [P8]
  - resilient (resistant): "are resilient to even high Internet latencies" [P7]
  - authoritative (central): "with a single, authoritative server" [P28]
  - insufficient (not enough): "was insufficient for our measurement purposes" [P41]
  - substantially (greatly): "has a substantially higher score" [P44]
  - compound (combined): "in order to observe any compound effects" [P52]
  - in-spite of (despite): "in-spite of the client-client (or peer-to-peer)" [P28]
- Nominal style (8, verbatim):
  1. "the proliferation in development and deployment of multi-player, online games" [P55]
  2. "The escalation in the popularity of online games" [P2]
  3. "The foundation of the game classification are player actions" [P1]
  4. "the fidelity of induced latencies" [P41]
  5. "The granularity of time keeping in BZFlag" [P41]
  6. "a novel categorization of the effects of latency" [P7]
  7. "the variance in player performance" [P9]
  8. "The categorization of actions is related to games" [P7]
- Plain spots (3):
  1. "and ruin the fun for the players" [P4]
  2. "Eight tanks provided enough action" [P45]
  3. "a player may lob a grenade rather imprecisely at one moment" [P58]
- Verbs:
  - (a) what the study or authors do: presents, describes, provides, proposed, modified, validate, emulated, investigate, revisits, examining.
  - (b) what the data show: shows, presents (for tables), suggests, depicts, illustrates, supports, result in, observed.
  - Four most typical, with quotes: "This paper describes game genres and player actions" [P8]; "was modified to allow performance measurements of actual online games" [P8]; "Table 1 shows the result of a six-hour, 1v1 baseline test" [P44]; "This example illustrates our first insight" [P31].
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "This example illustrates our first insight: For a given game action, the higher the precision required the greater the impact of latency on performance." [P31]
  2. "Precision is the degree of accuracy required to complete the interaction successfully." [P23]
  3. "Computer players are all evenly matched with each other and generally accrue a score of zero under equal latency conditions." [P36]
  4. "Eight tanks provided enough action (shots and kills) in a short amount of time without having a map that was too crowded." [P45]
  5. "However, this game classification really only provides tendencies for the effects of latency on the specific game." [P58]
