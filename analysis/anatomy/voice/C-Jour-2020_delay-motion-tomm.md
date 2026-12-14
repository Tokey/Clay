# Voice: The Impact of Motion and Delay on Selecting Game Targets with a Mouse (C-Jour-2020_delay-motion-tomm)
claypool_first | 2020 | ACM Transactions on Multimedia Computing, Communications and Applications (TOMM), journal extension of an MMSys paper
## A. Section by section
(Counts below are rough; I read the whole text once.)
### Abstract
- Moves in order: problem: all games have delay; effect: delay hurts performance and QoE; gap: moving targets with realistic motion are understudied; contribution: in-depth study of mouse selection of a moving target; method: custom game, 56-person study; findings: time and accuracy degrade, yet turning helps; extension: comparison with seven earlier papers.
- Sentence shapes: opens "All real-time computer games, particularly..."; "While previous work has studied..."; "This paper presents an in-depth..."; "We design and implement a custom..."; "Analysis of data gathered in...". Present tense, "we" and "this paper" act. 8 sentences, each long (30-60 words), e.g.-parentheses twice, one number (56).
- Templates: "{All X}, particularly {Y}, have a {problem} from {A} until {B}."; "While previous work has studied {X}, a more detailed understanding is needed of {Y}."; "We set these results in the context of {other studies} by comparing {findings} to those in {N} other papers."
- Quotes: "While previous work has studied the effects of delay on commercial games and individual game actions" [P1]; "Analysis of data gathered in a 56-person user study shows both target selection time and accuracy degrade with delay." [P1]
### Introduction
- Moves in order: market statistics opener (P2); cloud-game relevance (P2); why delay arises (P3); existing compensation and its limits (P4); numbered need list (1)(2)(3) (P4); prior work on commercial games and its blind spot (P5); prior work on local delay and gap, constant-velocity targets (P6); "We design and implement" contribution (P7); headline findings (P8); relation to the earlier MMSys paper (P9); one-sentence roadmap (P10).
- Sentence shapes: "The computer games market is expected..."; "Online games must deal with delay since..."; "There are established methods to..."; "Previous work has studied the effects..."; "Other related work has looked at..."; "We deploy our custom game in...". Present perfect and present; "we" appears only in the contribution paragraph; sentences 25-50 words; heavy "(e.g., ...)" and en-dash asides; citations numeric [n] clustered by genre; numbers are market figures and study parameters.
- Templates: "{Topic} must deal with {X} since {cause}."; "A detailed understanding of {X} is needed in order to: (1) {a}, (2) {b}, and (3) {c}."; "Analysis of the results shows {metric} degrades {shape} over the range of {X} tested."; "The results presented in Section {n} were first published in {venue} [{n}]. This paper adds {X}."
- Quotes: "Previous work has studied the effects of delay on commercial games, often clustering work based on genre" [P5]; "The rest of this paper is organized as follows: Section 2 describes" [P10]
### Related work
- Moves in order: scope sentence naming the three areas (P11); user-input models, Fitts' law and its extensions (P12-P14); network games, one cited study per sentence pair (P15-P17); critique "black box" (P18); cloud games (P19-P22); game actions, precision-deadline, Raaen, Long, Pavlovych (P23-P28); closing gap statement per subsection.
- Sentence shapes: "Fitts' law is a seminal..."; "Quax et al. [33] studied the effect..."; "Their results suggest that delay jitter..."; "Broadly, all these approaches treat..."; "Cloud-based game research is closer to..."; "In general, while these approaches have...". Cited studies in past tense ("studied", "examined", "found", "showed"), the framing and critique in present; cited authors act (named subject). Each subsection ends with a "however/in general" gap sentence. Short 2-sentence entries; numbers are the cited findings (100 ms, 1250 milliseconds, 66 milliseconds).
- Templates: "{Author} et al. [n] studied {X} in {game}. They found {finding}."; "While helpful for {purpose}, {work} does not quantify {gap}."; "{Group} is closer to our work than {other group} since {reason}."; "In general, the prior work in {area} does not account for {X}."
- Quotes: "Broadly, all these approaches treat an existing game as a “black box”" [P18]; "However, these papers did not analyze individual game actions with delay." [P22]
### Methodology
- Moves in order: numbered plan sentence with section pointers (P29); game description Juke! (P30); instructions quote (P31); genre relevance with figure examples (P32-P33); implementation details (P34); target physics and parameters (P35-P38); parameter table pointer and design meaning (P39); delay and justification of no jitter (P40); randomization and counts (P41-P42); lab and apparatus (P43); recruitment and incentives (P44); procedure steps (P45-P48); base delay measurement (P49-P51).
- Sentence shapes: "To study moving target selection..., we: (1)..."; "Our custom game is called..."; "Juke! is written in Python..."; "The game adds a controlled amount..."; "Our user study was conducted in..."; "Upon arrival in the lab, users were read...". Game and stimuli in present tense; the study procedure in past passive; "we" in design and measurement. Many numbers (resolution, frame rate, 223 rounds worked arithmetic); parentheses with e.g. and units.
- Templates: "To study {X}, we: (1) {step} ({Section}); (2) {step}; (3) {step}."; "The game adds {X} to all {input}; only {fixed} is used since {reason}."; "{N} rounds = {arithmetic} = {total}."; "Note, the {values} are in addition to {baseline}, so we measured {baseline}."
- Quotes: "Juke! allows study of a single user action, target selection, with controlled amounts of delay" [P30]; "Hence, 50 milliseconds is added to all delay analysis." [P51]
### Analysis (user-study results, Sections 4.1-4.2)
- Moves in order: roadmap (P52); demographics in short sentences (P53); metric definitions a) and b), exclusion note (P54); figure walk-through, axes then reading then caveat (P55); jink-angle figure and mechanism (P56); inference "We surmise" plus figure support (P57); interval result (P58); ANOVA summary (P59).
- Sentence shapes: "The study had fifty-six participants..."; "There are two primary metrics..."; "Figure 4 depicts graphs of..."; "For both graphs, there is..."; "Overall, there is a linear..."; "This is in contrast to our previous work...". Present tense for what a figure shows, past for the demographic facts and ANOVA ("there were significant main effects"); "we" rare; the data or figure is the subject; one hedge per paragraph (we surmise, suggests, likely).
- Templates: "Figure {n} depicts {y} versus {x}. For the left graph, the y-axis is {A}."; "Each point is the mean {metric} for all users, shown with a 95% confidence interval."; "There were significant main effects of {A}, {B} and {C}, and significant interaction effects for {A-B}."; "This is in contrast to {earlier work} that showed {X}, albeit {reason}."
- Quotes: "Each point is the mean time for all users for that delay, shown with a 95% confidence interval" [P55]; "For both selection time and accuracy, there were significant main effects of delay, jink angle and jink interval" [P59]
### Comparative analysis (Section 5, results of re-analysis)
- Moves in order: purpose and map (P60); selection criteria (P61); one paragraph per prior study with fixed pattern: measured, factors varied, N participants, apparatus, findings (P62-P68); dimensions compared (P69-P78); stationary targets with Fitts' ID and R2 (P79-P85); moving targets with figure comparison (P86-P91); errors and path complexity (P92-P99); interpretation and boundary condition (P100-P102).
- Sentence shapes: "MacKenzie and Ware. [28] measured selection time..."; "The factors varied were delay (8.3, 25, 75...)"; "Their user study had 8 participants."; "Participants used a 24′′ LCD monitor..."; "They found significant main effects for..."; "Overall, the results across the three studies present...". Past tense for cited studies, present for our reading; named authors act; lists of values in parentheses; ms abbreviated here.
- Templates: "{Author} [n] measured {metric} for {targets}. The factors varied were {A} ({values}) and {B} ({values})."; "Their user study had {N} participants. Participants used {apparatus}."; "The likely reason for this difference is that {X}, and {mechanism}."; "{Only A and B} have: {bullet list}."
- Quotes: "Their user study had 16 participants." [P68]; "The likely reason for this difference is that the target width for the Juke! study" [P90]
### Discussion and conclusion (Section 6)
- Moves in order: three goals restated (P103); "First, Second, Third" implications as bullets with bold-style lead phrases (P104-P108); problem restated (P109); what was done (P110); numeric headline results (P111); comparison findings summarised (P112).
- Sentence shapes: "Our three goals in this research were..."; "First, our study and comparison provide..."; "Second, although we did not explicitly study..."; "This paper presents the results of..."; "The analysis shows that both..."; "Comparison of results from five studies...". Present tense, "our results" as subject, a recommendation for designers in each bullet.
- Templates: "Our {n} goals were to {A}, to {B}, and to {C}. First, {finding} can be used by {audience}."; "{Short claim}. {Finding} -- {designer implication}."; "Comparison of results from {N} studies with {X} provides {strong/mixed} support for {claim}."
- Quotes: "Delay matters, and more is worse." [P104]; "Complex target motion is not always harder to select." [P104]
### Future work (Section 7; limitations folded in)
- Moves in order: extend parameter ranges (P113); unvaried factor, force (P114); target speed and size (P115); jitter (P116); steering action (P117); sample limitation, students only (P118). No separate limitations section.
- Sentence shapes: "As noted in Section 4, in order to...", "While our study controlled for...", "Future work could explore...", "Thus, future work might examine...", "Since another common game action is...", "Last, but not least,...". Modal verbs could/might/may be warranted; one limitation stated by "While ... the acceleration force applied was constant".
- Templates: "While our study controlled for {X}, {Y} was constant. Future work could explore {range}."; "Since {fact}, future work might examine {X}, particularly relevant for {context}."; "{All studies} have sample pools drawn from {group}. Future work could {broaden}."
- Quotes: "Future work could explore a range of forces, perhaps coupled with different maximum speeds." [P114]; "Last, but not least, all studies, ours as well as the seven examined" [P118]
## B. Results reporting
- Figure intro: define the metric, name the figure, then x-axis, y-axis, point meaning, then the visible pattern, then a one-line interpretation. Example 1: "Figure 4 depicts graphs of selection time and accuracy versus delay." [P55]. Example 2: "Figure 7 shows analysis that supports this idea." [P57].
- Stat formats: percentage in prose "(less than 5% of the time)"; CI "shown with a 95% confidence interval"; mean "had a mean of 3.5"; range-with-mean "(mean and median 20)"; fold change "decreasing 4-fold"; relative difference "(40% difference)"; "up to 15% difference"; error increase "increase more than 200% for a delay of 225 milliseconds"; counts as words "Fifty-two were right-handed, 3 left-handed"; list of replicates "50, 49, 52, 53 and 48 milliseconds"; arithmetic "3 + (36 + 4 + 4) × 5 = 223 rounds"; formula "T = a + (b + c × D)ID"; R2 pointed to captions. ANOVA values live in Table 3; prose gives only "significant main effects".
- Tense, person, hedging: present for what the figure shows ("there is a clear separation"), past for study facts; "we" scarce, the data are the subject; hedges: "We surmise", "likely", "appears linear", "may have led to", "suggest". Before a number: definition and axis; after: contrast with earlier work or mechanism ("because turning slows targets").
- Number load: values live in figures and tables, prose carries about 1-3 numbers per sentence in the results and 6-12 in the comparative paragraphs. Most dense: "The factors varied were delay (8.3, 25, 75, and 225 ms), target distance (96, 192, and 384 pixels), and target width (6, 12, 24 and 48 pixels)." [P62]
## C. Characteristic words
- "Note," (aside opener): "Note, the delays in Table 2(c) added by Juke!" [P49]; "However," / "Moreover," (contrast and addition): "Moreover, commercial games often deploy" [P5].
- "Overall," / "In general," (summarising): "Overall, there is a linear increase" [P55]; "In general, the prior work" [P14].
- "since" (causal, frequent): "since more frequent turning decreases average target speed" [P8]; "Hence," : "Hence, we cluster IDs that are close." [P82].
- "e.g.," / "i.e.," parenthetical examples: "(e.g., clicking the mouse)" [P1]; "(i.e., jink)" [P30].
- "particularly" (intensifier): "particularly networked computer games" [P1]; "albeit": "albeit the ranges of delays" [P55].
- "Unlike" (contrast opener): "Unlike previous studies" [P30]; "While" opener: "While helpful for providing insights" [P5].
- "Effectively," (restating): "Effectively, these parameters provide for a range" [P39]; "In particular," : "In particular, what is needed" [P109].
- "suggest" / "suggests" (hedged reporting): "These findings suggest a connection" [P100]; "appear(s)": "appears linear with delay" [P83].
- "likely" (hedge): "likely due to the difference in the measured variable" [P94]; "We surmise": [P57].
- "a clear" (intensifier): "there is a clear separation of the CDF lines" [P55]; "significantly/substantially": "substantially smaller than" [P90].
- "Only ... have:" list intro: "Only Pavlovych and Gutwin [31] and our work" [P92]; "Last, but not least,": [P118].
- "users" (person noun): "users are instructed to select the target" [P31]; "participants" for counts: "56 participants" [P7].
- "super-linear" / "linearly" shape words: "increase linearly over the range" [P111].
- "approach"/"technique" for mitigation: "delay-mitigation technique" [P106]; "Third," ordinal framing: [P107].
## D. Against the reference profiles
- Mean sentence length | matches advisor | many sentences of 30-50 words (P3, P5, P12), rough.
- Short sentences share | matches advisor | few short sentences; "Users immediately started playing." [P48] is rare, about 5 percent.
- One-sentence paragraphs | matches advisor | about 12 of 118 numbered paragraphs, e.g. [P15], [P31], [P47]; some are PDF fragments.
- Related work tense | matches student | "studied", "found", "showed" for each cited study; present only for framing.
- Own earlier work | matches advisor | third person with names: "Claypool, Cockburn and Gutwin [11]" [P89].
- Hedges per 1k | matches advisor | "likely", "may", "suggest", "appear", "perhaps" in nearly every analytic paragraph.
- Subordinator-initial and transition-initial | matches advisor | "While...", "Since...", "Unlike...", "Moreover,", "However,", "Hence,".
- "since" per 1k | matches advisor | "since" in many causal clauses, at least 12 uses; "while" also frequent.
- Citation rate | matches advisor | dense bracketed [n], clusters like [2, 4, 33] [P5].
- Oxford comma | matches neither | mixed: "Robotics Engineering, Computer Science, or Game Development" [P53] but "50, 49, 52, 53 and 48 milliseconds" [P51].
- Spaced units and ms | matches neither | "50 milliseconds" in prose, "150 ms" in lists; both in one paragraph.
- Headline N | matches neither | "The study had fifty-six participants" [P53], spelled out without a parenthetical numeral.
- Person noun | matches advisor | "users" throughout; "players" only for game roles.
- Descriptives and effect sizes | matches advisor | no M=, SD or dz; "a mean of 3.5" [P53]; ANOVA only in Table 3.
- Caption style | matches student | "Fig. 4. User performance averaged across all users." with final period; Table captions have none.
- Definition before use | matches advisor | "a) selection time - the elapsed time ...; b) accuracy ..." [P54] before the figures.
- Conclusion future work | matches student | "Future work could explore a range of forces" [P114]; no "Our future work is".
- Roadmap | matches advisor and student | one semicolon-joined sentence [P10].
- Method design sentence | matches advisor | "We design and implement a game that isolates..." [P7].
## E. If a writer with the student's habits imitated this paper
- They would call participants "players"; this paper writes "users" almost everywhere, "participants" only for counts.
- They would report M, SD and dz in prose; this paper puts ANOVA in Table 3 and says only "significant main effects".
- They would use "ms" with spaced units everywhere; this paper spells "milliseconds" in prose and uses "ms" in lists.
- They would use past tense for results; this paper uses present ("there is a clear separation").
- They would give each cited study a short past-tense note; this paper has a fixed seven-part pattern ("The factors varied were...", "Their user study had N participants").
- They would put the figure definition inside the figure paragraph; this paper defines metrics first in a separate a)/b) sentence.
- They would refer to prior own work with "we"; this paper uses named third person plus venue label "MMSys".
- They would keep sentences short and crisp; this paper chains clauses with en-dashes, semicolons and "(e.g., ...)" asides, and opens with "While", "Since", "Note,".
## F. Register and word choice
- Academic vocabulary: "obfuscate" ("further obfuscate the true effects of delay"); "tease out" ("cannot tease out specifics"); "surmise" ("We surmise there is one jink angle"); "albeit" ("albeit the ranges of delays"); "exacerbated" ("effects of delay are exacerbated by fast"); "underscore" ("underscore the importance of mitigating delay"); "manifest" ("network delays can manifest in inconsistent state"); "seminal" ("a seminal work in human-computer interaction"); "resilient to" ("slower targets resilient to delays"); "pronounced" ("a pronounced multiplicative effect"); "hamper" ("can hamper the interplay"); "negligible" ("was negligible"); "anomalous" ("The one anomalous result"); "substantially" ("substantially smaller than the targets"); "inferring" ("inferring network congestion levels").
- Nominal style: "delay compensation algorithms" [P4]; "the manifestation of delays in our work" [P22]; "model fit and validation" [P13]; "the difficulty of predicting a target’s motion" [P100]; "the importance of mitigating delay" [P105]; "a clear separation of the CDF lines with delay" [P55]; "increased path complexity led to a reduction in target speed" [P100]; "the interplay between players’ actions and intended results" [P3].
- Plain spots: "Users immediately started playing." [P48]; "Delay matters, and more is worse." [P104]; "Last, but not least, all studies, ours as well as..." [P118].
- Verbs (a) authors: present, design, implement, deploy, measure, compare, analyze, describe, provide, consider. Quotes: "We design and implement a game that isolates the fundamental action" [P7]; "we measured the base delay in Juke! on our lab computers" [P49].
- Verbs (b) data: show, suggest, indicate, find, degrade, increase, appear, support, confirm, lead to. Quotes: "indicating target jink angle affects user selection time and accuracy" [Fig. 5 caption text]; "These findings suggest a connection between the difficulty of predicting" [P100].
- Fingerprint sentences: "Delay matters, and more is worse." [P104]
- "Hence, 50 milliseconds is added to all delay analysis." [P51]
- "We surmise there is one jink angle where users are most inaccurate when selecting and another where users are slowest to select the target." [P57]
- "Overall, there is a linear increase in selection time, and a linear decrease in accuracy, with increasing delay over the range of delays tested." [P55]
- "Last, but not least, all studies, ours as well as the seven examined for comparative analysis, have sample pools drawn from university students." [P118]
