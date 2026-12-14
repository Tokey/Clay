# Voice: Modeling User Performance for Moving Target Selection with a Delayed Mouse (C-Conf-2017_delay-action-mmm)
claypool_first | 2017 | MMM 2017, 23rd International Conference on MultiMedia Modeling (Springer LNCS conference paper)

## A. Section by section
### Abstract
- Moves in order:
  - Trend and challenge: cloud hosting brings delay that degrades interactivity.
  - Fundamental action: selecting a moving target with the mouse.
  - Gap: each part has been modeled, never the combination.
  - This work: a user study measuring the effects of delay and speed, with trends and a model.
  - Findings: exponential effects; a three-term model with an interaction.
- Sentence shapes: openers "The growth in networking and", "A fundamental action for many", "While previous research has modeled", "Our work presents a user study", "The analysis shows delay and". All present tense and active; "Our work" and "The analysis" act, no "we". Five long sentences (about 29 words on average), no numbers, no citations, no parentheses.
- Templates:
  - The growth in {trend} provides opportunities to {benefit}, but also brings challenges to {who} who must deal with {problem}.
  - While previous research has modeled {A} and {B}, there have not been models of {A with B}.
  - Our work presents a user study that measures the effects of {IV1} and {IV2} on {DV}.
- Quotes: "A fundamental action for many computer-based multimedia applications is selecting a moving target with the mouse." [P1]; "The analysis shows delay and speed impact target selection time exponentially" [P1]
### Introduction
- Moves in order:
  - [P2] Ubiquity: applications vary, but one action is nearly ubiquitous; from-to examples.
  - [P3] Gap: selection with delay not explored or modeled; where delay comes from; two numbered harms.
  - [P4] Prior work: seminal model, extensions, shared failure, mismatched delay model, ideal, "first step".
  - [P5] Approach: we design a game; both measures defined; N and IV ranges.
  - [P6] Findings set against earlier works; model proposed; one QoE sentence.
  - [P7] Roadmap: one sentence joined by semicolons.
- Sentence shapes: openers "Interactive multimedia applications vary in", "Although target selection is commonly", "Fitts’ early seminal work in", "Ideally, real-time, multimedia developers would", "We design and implement a", "The rest of this paper". Present tense for own work, past for what prior work did; actors "we", "Our work", "Our model", and works as subjects. About 25 words a sentence; inline "1) ... 2) ..." lists; "(e.g., computer games)"; a spaced en dash before a contrast.
- Templates:
  - Although {action} is commonly in use already, {action} with {factor} has not been thoroughly explored or modeled.
  - These {factors} may affect {X} in at least two ways: 1) {A}, and 2) {B}.
  - We design and implement a {system} that isolates {action} and allows for control of {IV}.
- Quotes: "Interactive multimedia applications vary in purpose and content, but some user actions are nearly ubiquitous." [P2]; "Our work takes a first step towards providing such a model." [P4]; "The combination of delay and speed results in higher times than either alone would suggest." [P6]
### Related work (no section; one intro paragraph [P4] plus scattered cites)
- Moves in order:
  - [P4] Seminal model, then extensions, then "While effective ..., the models fail to ...", then the delay model's mismatch, the ideal, and the first step.
  - [P6, P24, P40] Later cites only contrast a finding, justify a measurement, or support a model term.
- Sentence shapes: openers "Fitts’ early seminal work in", "Extensions to this work expanded", "While effective for modeling target", "A model that does incorporate", "Moreover, previous work has suggested". Works, not authors, are subjects (Fitts is the only name); past for what work did ("provided", "expanded", "showed"), present for what models lack ("fail to incorporate", "concentrates on"), present perfect for general claims. Numeric bracket cites close a noun phrase.
- Templates:
  - {Author}’s early seminal work in {area} [n] provided a robust model ({Law}) for {X}.
  - While effective for {A}, the models fail to incorporate {B} present in {setting}.
  - A model that does incorporate {factor} [n] concentrates on {mismatch} and does not combine {A} with {B}.
- Quotes: "While effective for modeling target selection, the models fail to incorporate delays present in Internet multimedia applications." [P4]; "Extensions to this work expanded the model to two dimensions (such as for a computer mouse) [7]" [P4]
### Methodology (2 plan, 2.1 Application for Experiments, 2.2 User studies)
- Moves in order:
  - [P8] Numbered three-step plan with section pointers.
  - [P10-P11] Why a game, the objective, coding for low delay; round mechanics, performance definition, 30 s cap.
  - [P12-P16] Two versions and sites; delay levels, repetitions, shuffle; breaks; screen and sizes.
  - [P17-P19] Sites in parallel; recruitment and incentives per site; lab, consent, comfort, questionnaire, Table 2.
  - [P21-P24] Practice rounds, trial order, QoE item, totals, base delay measured at each site.
- Sentence shapes: openers "In order to avoid the", "Puck Hunt consists of a", "Since rounds with fast pucks", "At WPI, 32 participants were", "Once participants were seated at", "Note, the delays in Table". Present tense for the game ("Puck Hunt adds"), past passive for procedure ("were solicited", "were conducted", "were asked"); "we" only for choices and measurement ("we designed", "we measured"). Site-led sentence pairs "At WPI, ... At WO, ...". Digits for parameters; glosses in parentheses "(the target)", "(1920x1080 pixels)".
- Templates:
  - In order to avoid {problem}, we designed the experimental task as a game that requires {skill}.
  - At {site}, {N} participants were solicited through {channel}. Incentives included {incentive}.
  - The measurement method was repeated {k} times, resulting in a mean base delay of {d} milliseconds.
- Quotes: "the objective is simple – move the cursor and click on the target as quickly as possible." [P10]; "Conditions and procedures for the participants were matched as closely as possible, but practicalities necessitate some differences." [P17]; "A bag of candy was offered as incentive." [P18]
### Results or analysis (3 roadmap, 3.1 performance, 3.2 model)
- Moves in order:
  - [P26] Subsection roadmap with section pointers.
  - [P27] Measure defined; Fig. 2 axis walk; two numbered trends.
  - [P28-P31] Why means; skew from the cap (Fig. 3 left); failure rates with thresholds (Fig. 3 right); implication.
  - [P32-P34] Fix: CDF fits integrated into means (Table 3); illustration (Fig. 4).
  - [P35-P36] Means vs delay (Fig. 5) with a threshold inference; means vs speed (Fig. 6).
  - [P37-P45] Why a model; evidence per term; prior support; model form; standardization; fit statistics.
- Sentence shapes: openers "Participant performance is defined by", "Figure 2 depicts two graphs", "Unfortunately, the mean values recorded", "For delays under 100 milliseconds,", "Using the mean values both", "Here, the x-axis defines". Present tense; figures, graphs, trend-lines and times are subjects; "we" only for analysis steps ("we model", "we fit", "we propose"). Sentences of 15-25 words; panel tags "(left)"; "(e.g., Figure 5)"; transition-led sentences ("Again,", "Also similar,", "Hence,", "Thus,").
- Templates:
  - Figure {n} depicts two graphs of {Y} versus {X}. The x-axis corresponds to {X} and the y-axis the {Y}.
  - From the graphs, there are two clear trends: 1) {trend}, a trend that appears {shape}; and 2) {trend}.
  - This observation suggests that {claim} once {condition}.
- Quotes: "From the graphs, there are two clear trends:" [P27]; "This observation suggests that moving target selection is only impacted by delays once delays exceed 100 ms." [P35]; "Hence, we model the mean time to select a moving target with a delayed mouse." [P37]
### Discussion (no section; 3.3 QoE is the only interpretive passage)
- Moves in order:
  - [P48] Bridge: the model misses QoE; data and scale; Fig. 7 axis walk; QoE falls with delay, with no clear speed effect.
  - [P48] Hedged reading, then "further study is warranted".
- Sentence shapes: openers "Our presented model for moving", "The user study experiments gathered", "As before, the six trend-lines", "These data could indicate a", "However, given the variance in". Present tense; one "we" ("which we analyzed and then graphed"); hedges "could indicate", "predominantly", "further study".
- Templates:
  - Our presented model for {X} provides insights into {A}, but does not capture {B}.
  - These data could indicate {claim}. However, given the variance in {data}, further study is warranted.
- Quotes: "The QoE decreases with increasing delay values without a clear trend with puck speed." [P48]; "However, given the variance in the trend-lines, further study is warranted." [P48]
### Limitations
- Absent. Weak points are reframed ("the results do provide for analysis of a wider speed spread" [P12]) or hedged inside 3.3 and the conclusion.
### Conclusion and future work (4)
- Moves in order:
  - [P49] Context restated; contribution "This work presents ...".
  - [P50] Method recap in present tense with N, sessions and ranges.
  - [P51] Findings with thresholds and the interaction; hedged QoE.
  - [P52] Model recap, fit, "should be relatively simple to use".
  - [P53] Future work: validate, user-background predictors, other interactions/devices/measures, joint performance-QoE model.
- Sentence shapes: openers "Many multimedia applications involve target", "With the growth in networking", "We design and develop a", "Our findings reveal a rise", "Based on the trends, we", "Applying this work to practical". Mostly present, past for specific effects ("yielded", "extended"); actors "This work", "We", "Our findings", "the model". Numbers return: "over 80 participants", "150–1550 pixels/second", "(550+ pixels/second)".
- Templates:
  - This work presents a user study and analysis that provides the foundation for {model}.
  - Our findings reveal a rise in {DV} that is {shape} with both {IV1} and {IV2}.
  - Future investigations could examine other {A}, {B}, or {C}.
- Quotes: "Our findings reveal a rise in target selection time that is exponential with both delay and target speed." [P51]; "This last term is critical for accuracy as models tried without delay & speed interaction fit poorly." [P52]; "Future investigations could examine other forms of interactions, input devices, or measures of performance." [P53]

## B. Results reporting
- Bringing in and reading a figure: define or motivate the measure, then "Figure N depicts/presents/illustrates ...", an axis walk, what each trend-line is, a same-data/logscale note, "From the graphs, ..." trends (numbered and hedged), condition-led numbers, and "This illustrates/suggests that ...".
  - Example 1 [P27]: "Figure 2 depicts two graphs of selection time versus delay." -> "The x-axes correspond the input delay and the y-axes the median time to select the puck, recorded for all participants." -> "The two graphs use the same data, where the right-hand graph applies logscale to both axes." -> "From the graphs, there are two clear trends:"
  - Example 2 [P31]: "Figure 3 (right) illustrates the rate of failure for the three fastest puck speeds." -> "For delays under 100 milliseconds, users always hit the puck within 30 seconds." -> "However, for delays of 125 milliseconds and above, increasingly more users failed to hit the pucks moving at 1100 and 1550 px/s." -> "This illustrates that the combination of speed and delay can severely impact selecting a moving target with delay"
- Formats used:
  - Fit: "(R2 0.93 or above)" [P33]; "adjusted R2 0.99, F-stat 3151 and p < 2.511 × 10−16" [P43-P44, as extracted]; "(adjusted R2 of 0.99)" [P52].
  - Tables: "20.9 (1.9)", mean (SD) (Table 2); "0.39 · ln(x) − 0.11" (Table 3).
  - Prose: "more than 40%" [P31]; "a mean base delay of 20 milliseconds" [P24]; "total delays are 410 ms" [P33, fn 6]; "550 pixels/second (px/s), 1100 px/s and 1550 px/s" [P31].
  - Ranges and scales: "from 150–1550 pixels/second" [P50]; "15-30 minutes" [P23]; "Fast speeds (550+ pixels/second)" [P51]; "over 32k game sessions" [P50]; "(1 to 5)" [P22]; "from 1 (worst) to 5 (best)" [P48].
- Tense, person, hedging: present for figures and trends ("increases", "shows", "appears"), past only for what users did ("users always hit", "failed to hit"); "we" only for analysis steps. A condition phrase comes before the number ("For delays under 100 milliseconds,"; "At the highest added delays, 300 and 400 milliseconds,") and an implication sentence follows ("This illustrates that ..."). Hedges: "appears", "suggests", "could indicate", "approximately". No p-values for factor effects; most numbers are thresholds read off the charts.

## C. Characteristic words
1. "While" (sentence-initial in 8 of 10 uses) - "While effective for modeling target selection, the models fail" [P4]
2. "appears" - "a trend that appears exponential" [P27]
3. "depicts" - "Figure 2 depicts two graphs" [P27]
4. "illustrates" - "This illustrates that the combination of speed and delay" [P31]
5. "corresponds to" - "The x-axis corresponds to input delay" [P48]
6. "clear" - "there are two clear trends" [P27]; "a clear upward trend" [P38]
7. "Hence," - "Hence, we model the mean time" [P37]
8. "Thus," - "Thus, we propose modeling" [P41]
9. "Moreover," - "Moreover, previous work has suggested" [P40]
10. "Again," - "Again, the six trend-lines correspond" [P29]
11. "As such," - "As such, we propose a model" [P6]
12. "Note," - "Note, the delays in Table 1b" [P24]
13. "Importantly," - "Importantly, participants were encouraged" [P19]
14. "In order to" - "In order to obtain representative means" [P32]
15. "Based on" - "Based on the trends, we model" [P52]
16. "suggests" - "This observation suggests that" [P35]
17. "provide(s) (for)" - "the results do provide for analysis of a wider speed spread" [P12]
18. "fundamental" - "the fundamental action of selecting a moving target" [P5]
19. "in the presence of" - "a model of target selection in the presence of delay" [P49]
20. "warranted" - "further study is warranted" [P48]

## D. Against the reference profiles
- Mean sentence length | matches advisor | about 24 words (about 3,700 words over about 156 sentences)
- Short sentences (share) | matches advisor | about 6-8%, e.g. "Both axes are logscale." [P36]
- Paragraph | matches neither | prose paragraphs average about 80 words and 3.5 sentences
- One-sentence paragraphs | matches student | about 8 of 45 (~18%): roadmap [P7], [P22], [P23], [P28]
- "we" per 1k / "our" per 1k | matches advisor | about 15 "we" (~4 per 1k) and 14 "our" (~3.8 per 1k)
- Past-tense / present-tense verb share | matches advisor | present dominates ("We design and implement a game" [P5]); past mainly in procedure ("were solicited")
- Related work tense | matches neither | mixed: "Fitts’ early seminal work ... provided" vs "the models fail to incorporate delays"
- Hedges per 1k | matches neither | roughly 20-25 hedges, about 6 per 1k ("appears" x4, "may", "could indicate", "likely")
- Subordinator-initial sentences | matches advisor | about 15 of 156 (~9%): "While" x8, "Since" x2, "Although", "Because", "Once"
- Transition-initial sentences | matches advisor | about 18 of 156 (~11%): "However," x3, "Moreover," x2, "Again," x2, "Hence,", "Thus,"
- "since" per 1k | matches neither | 2 uses (~0.5 per 1k), both sentence-initial and causal: "Since such base delays have been shown"
- "while" per 1k | matches student | 10 uses (~2.7 per 1k), 8 of them sentence-initial
- Citation rate per 1k | matches neither | about 9 citation instances (~2.4 per 1k); 8 references
- Oxford comma share | matches advisor | about 1 of 7 lists: "client, network and remote server" vs "input devices, or measures"
- Spaced units | matches advisor | about 15 abbreviated units ("ms", "px/s"), ~4 per 1k, always spaced
- "ms" / "milliseconds" | matches advisor | about 9 "ms" vs about 14 "milliseconds"; the spelled form dominates
- Decimals per 1k | matches advisor | about 5 decimals in prose (~1.3 per 1k); the rest sit in tables
- Headline N | matches neither | "over 80 total participants" [P5]; "At WPI, 32 participants were solicited" [P18]
- Person noun | matches advisor | "users"/"the user" for performance, "participants" for procedure; "Players" only in the Fig. 1 caption
- Descriptives | matches neither | mean (SD) only in Table 2: "20.9 (1.9)"
- Effect sizes | matches advisor | none
- Caption style | matches student | "Mean time to hit puck versus delay. Trend-lines are in order of decreasing puck speed, top to bottom."
- Definition before use | matches student | "Participant performance is defined by ..." opens the Figure 2 paragraph [P27] (also defined earlier, [P5], [P11])
- Conclusion future work | matches student | "Future investigations could examine other forms of interactions, input devices, or measures of performance." [P53]
- Roadmap | matches advisor | one semicolon-joined sentence [P7]; both profiles share this
- Method sentence about the design | matches advisor | "Our work presents a user study that measures the effects of delay and target speed" [P1]

## E. If a writer with the student's habits imitated this paper
1. They would add a Related Work section; this paper has none, only one intro paragraph [P4] and 8 references.
2. They would write "we designed and executed a user study"; this paper uses the present: "We design and implement a game that isolates ..." [P5].
3. They would report "(M = 21.6, SD = 5.5)" with tests and dz; this paper tests no factors, giving only "adjusted R2 0.99, F-stat 3151" and table cells "20.9 (1.9)".
4. They would say "players" and "Thirty-one participants"; this paper says "participants" and "users", and "over 80 total participants".
5. They would write "ms" everywhere with decimals in prose; this paper mostly spells out "milliseconds" and keeps decimals in tables.
6. They would use the Oxford comma; this paper almost never does: "from the local client, network and remote server [1]".
7. They would list the site differences as limitations; this paper reframes them ("do provide for analysis of a wider speed spread") and hedges only QoE.
8. They would state chart findings at once; this paper walks the axes first ("The x-axis corresponds to input delay and the y-axis the QoE.") and hedges shapes with "appears".
