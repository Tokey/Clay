# Voice: A Comparison of Automatic versus Manual World Alteration for Network Game Latency Compensation (C-Conf-2020_world-alter)
claypool_lab | 2020 | ACM CHI PLAY (Annual Symposium on Computer-Human Interaction in Play)
## A. Section by section
### Abstract
- Moves in order:
  - problem: cloud streaming adds latency to single-player games
  - technique: world alteration's potential benefit
  - contribution: "This paper presents results from a user study"
  - findings: N users, limited but real gains
- Sentence shapes: "Cloud-based game streaming services add...", "World alteration has the...", "This paper presents results...", "Data from 18 users show..."; present tense; "this paper" acts; four sentences, 20-30 words each; one number (18).
- Templates:
  - {Services} add {problem} to even {case}, making them {consequence}.
  - {Technique} has the potential to {benefit} by {mechanism}.
  - This paper presents results from a {study} evaluating {X} as {role}.
  - Data from {N} users show {X} does not {limit}, but improves {A} and {B}.
- Quotes:
  - "Data from 18 users show world alteration does not totally overcome network latency" [P1]
  - "This paper presents results from a user study evaluating world alteration as a latency compensation technique." [P1]
### Introduction
- Moves in order:
  - context: latency in online games [P2]
  - background: compensation techniques, definition, example [P3]
  - problem-and-opportunity pivot [P4]
  - paper statement with numbered modifications [P5]
  - results preview [P6]
  - vision [P7]
  - roadmap [P8]
- Sentence shapes: "In online multiplayer games,", "In order to mitigate", "While many such techniques", "However, world alteration can", "But the emergence of", "This paper presents an". Present tense, "we" for modifications; long sentences (30+ words) with dashes and e.g. asides; numbers few.
- Templates:
  - While many such techniques are hidden - e.g., {example} - {technique} explicitly {X}.
  - For example, in a {game type}, the {objects} could be made {change}.
  - However, {X} can be difficult to {Y}... But the emergence of {Z} means that {opportunity}.
  - Analysis of the data shows that while {caveat}, both {A} and {B} improve {C}.
  - This work represents the first step in our goal of {goal}.
- Quotes:
  - "In world alteration, instead of hiding latency, the game is made easier" [P3]
  - "This rest of this paper is organized as follows" [P8]
  - "This work represents the first step in our goal of incorporating world alteration" [P7]
### Related work
- Moves in order:
  - prior QoE finding [P9]
  - methods and drawbacks [P10]
  - closest work and difference [P11]
  - game choice with description [P12]
- Sentence shapes: "Even small delays have", "Chang et al. [6] found", "Methods to combat network", "Experiments show a latency", "While their work focused"; present perfect and past for cited work, present for "experiments show"; cited authors act; short section (about 4 paragraphs); citations numeric, 1-2 per sentence.
- Templates:
  - {Author} et al. [{ref}] found {X} had {effect}, but that effect could be {mitigated}.
  - Experiments show {X} can still {benefit} [{ref}].
  - While their work focused on {A}, our work evaluates {B}.
  - We chose {game} as the game for our study.
- Quotes:
  - "Even small delays have been known to degrade player QoE [4]." [P9]
  - "our work evaluates the effect world alteration has on performance and QoE" [P11]
### Methodology
- Moves in order:
  - modifications as numbered list [P13]
  - pilot studies [P14-P15]
  - surveys with listed questions [P16-P19]
  - procedure [P20]
  - testing locations [P21]
- Sentence shapes: "We modified a Python-based", "Pilot studies were done", "In-game surveys were used", "Participants were first given", "The first 12 users"; past tense, passive heavy; numbered "1)" lists inside paragraphs; terse short subsections; numbers (ms values, counts) abundant.
- Templates:
  - {N} major modifications were made to study {X}: 1) {a}; 2) {b}; and 3) {c}.
  - Pilot studies were done to ascertain {range} that had {property}.
  - Users rated {N} aspects of the previous game on a scale from 1-low to 5-high.
  - Due to {event}, the {N} subsequent users were tested in {place}.
- Quotes:
  - "The first three games of FlapPy Bird were unaltered in order for participants to become acclimated" [P20]
  - "Due to the COVID-19 outbreak, the 6 subsequent users were tested in their homes without a test proctor." [P21]
### Results / analysis
- Moves in order:
  - participants and demographics [P22]
  - performance figure paragraph (axes, grouping, CIs, visual reading)
  - QoE figure paragraph with ANOVA [P23]
  - summary scatter and correlation [P24]
- Sentence shapes: "We had 18 users", "Most were gamers, with", "Figure 2 shows the", "Visually, the manual", "According to ANOVA tests", "From the graph, there"; past tense for sample, present for figure reading; "users" act; sentences of 15-30 words; few numbers per sentence (1-3).
- Templates:
  - We had {N} users participate in our study.
  - Figure {N} shows the {y} (y-axis) versus the {x} (x-axis).
  - Visually, {observation}, likely attributable to {reason}.
  - According to ANOVA tests [F(df)={F}, p={p}], there was no statistically significant {X} difference.
  - From the graph, there is a {trend} in {y} with an increase in {x} but no clear difference.
- Quotes:
  - "there was no statistically significant QoE difference between the compensation methods" [P23]
  - "Visually, there appears to be a positive relationship between QoE and performance" [P24]
### Discussion
- absent (interpretation lives inside figure paragraphs and conclusion).
### Limitations
- absent as a section; only the demographic skew remark [P22] and "broader demographics" in future work [P28].
### Conclusion and future work
- Moves in order:
  - restate problem and technique [P25]
  - what the paper did [P26]
  - results recap [P27]
  - future work and agenda [P28]
- Sentence shapes: "The growth in cloud-based", "This paper evaluates the", "The results show that", "Users perform much better", "Future work is to"; present tense; "this paper" and "the results" act; dashes gloss terms.
- Templates:
  - This paper evaluates {X} by comparing {a} to {b} - {gloss} - and {c} - {gloss}.
  - The results show that while {caveat}, {X} reduces {harm} by about {n}% on average.
  - There is a positive correlation between {A} and {B}, suggesting {implication}.
  - Future work is to continue evaluation with more users, perhaps with {broader sample}.
- Quotes:
  - "world alteration reduces the latency impact by about 50% on average" [P27]
  - "Future work is to continue evaluation with more users" [P28]
## B. Results reporting
- Figure introduction: "Figure N shows" + axes in parentheses + grouping and colors + CI level + "Visually," reading + explanation clause. Examples: "Figure 2 shows the average score (y-axis) versus the added latency (x-axis)." and "Figure 3 shows the QoE versus added latency." (caption block)
- Statistic formats: "[F(2,140)=0.615, p=0.542]"; "r = 0.64"; "95% confidence intervals"; "80% confidence intervals"; "an average of 2.85"; "67%"; "(up to 8x)"; "about +10%"; "10ms, 100ms, 200ms, and 400ms" [P14]; "1920x1080 resolution".
- Tense, person, hedging: past for sample, present for figure reading; "Visually" and "likely attributable to" hedge; interpretation follows the number; no first-person in results.
- Number load: values mostly in figures; prose carries 1-3 numbers a sentence. Most dense: "Most were gamers, with 67% reporting playing games more than 6 hours a week on average." [P22]
## C. Characteristic words
1. "while" - "while world alteration does not provide" [P6]
2. "however" - "however, automatic world alteration also improves" [P27]
3. "e.g." - "(e.g., Google Stadia [8])" [P4]
4. "such as" - "such as adding additional computation overhead" [P10]
5. "Visually," - "Visually, there appears to be" [P24]
6. "likely attributable to" - Fig 2 text
7. "on average" - "(about +10%), on average" [P6]
8. "users" - "Data from 18 users" [P1]
9. "participants" - "A user study with 18 participants" [P6]
10. "latency compensation" - repeated noun phrase [P3]
11. "even" - "even single-player games" [P1]
12. "explicitly" - "explicitly adjusts the game world" [P3]
13. "readily" - "readily learned by users" [P12]
14. "grouped" - "grouped by latency compensation" (Fig 2 caption)
15. "appears" - "there appears to be a positive relationship" [P24]
16. "about" - "(about 5%)" [P15]
17. "first step" - "the first step in our goal" [P7]
18. "In this vein" - [P11]
19. "akin to" - "an experience akin to that of no network latency" [P6]
20. "statistically significant" - [P23]
## D. Against the reference profiles
Headline N | matches neither | "A user study with 18 participants" (digit, no spelled-out N)
Person noun | matches advisor | "users" in abstract, results and method ("Data from 18 users")
Descriptives | matches advisor | "an average of 2.85" with no SD in extracted text
Effect sizes | matches advisor | none reported; only ANOVA and r
Caption style | matches advisor | "Figure 4: QoE versus score." (fragment, but with final period, student style)
Roadmap | matches advisor | one sentence, semicolon-joined [P8]
Related work tense | matches advisor | "Chang et al. [6] found" mixed with "Experiments show"
Method design sentence | matches advisor | "This paper presents an evaluation of world alteration"
Spaced units | matches student | "10ms, 100ms" unspaced, "ms" used, no "milliseconds"
Oxford comma | matches student | "10ms, 100ms, 200ms, and 400ms"; "gravity, the power..., and" absent: mixed
Conclusion future work | matches student | "Future work is to continue evaluation with more users"
Definition before use | matches advisor | figure paragraph states axes and grouping in sentences before reading
"we" | matches neither | "we" appears about 4 times; "our work" 2 times; low
## E. If a writer with the student's habits imitated this paper
1. Would write "Thirty-one participants" style spelled-out N; this paper uses "18 users" and even "A 18-person user study".
2. Would use "players"; this paper uses "users" throughout.
3. Would add SD and effect sizes; this paper reports means and ANOVA only.
4. Would use a Discussion and Limitations section; this paper has neither.
5. Would report "25 ms" spaced; this paper writes "10ms".
6. Would write long hedged related work in past tense; this paper has four terse paragraphs mixing tenses.
7. Would bring figures in with defined terms first; this paper opens each figure paragraph with "Figure N shows ... (y-axis) versus ... (x-axis)".
8. Would write many short sentences; this paper has long dash-and-e.g. sentences (about 30 words).
## F. Register and word choice
- Academic vocabulary:
  - "mitigate" - "mitigate the effects of latency" [P1]
  - "akin to" - "an experience akin to that of no network latency"
  - "ascertain" - "to first ascertain a range of latencies" [P14]
  - "emulate" - "emulate a cloud-based streaming version" [P5]
  - "acclimated" - "to become acclimated to the game" [P20]
  - "comparable to" - "difficulty with latency comparable to the game"
  - "attributable to" - "likely attributable to the default setting"
  - "administer" - "administer QoE surveys during experimentation" [P5]
  - "skewed" - "The sample skewed young and male" [P22]
  - "readily" - "readily learned by users" [P12]
  - "in the presence of" - "in the presence of latency" [P3]
  - "sacrificing consistency" - [P10]
  - "overcome" - "does not totally overcome network latency" [P1]
  - "emergence" - "the emergence of cloud-based game streaming" [P4]
  - "overhead" - "additional computation overhead" [P10]
- Nominal style:
  - "latency compensation techniques"
  - "world alteration"
  - "additional computation overhead"
  - "automated data collection"
  - "difficulty adjustments"
  - "informed consent form"
  - "quality of experience"
  - "compensation method"
- Plain spots:
  - "We played many games of the unaltered FlapPy Bird to get an average score" [P14]
  - "The exact text can be found online." [P19]
  - "The game ends when the bird crashes into the pipes or the ground." [P12]
- Verbs:
  - Authors: presents, modified, chose, evaluates, explored, played, tuned, assessed, administered, summarizes
  - Data: show, improves, provide, reduces, appears, skewed, suggesting, perform, owes, affected
  - "We modified a Python-based FlapPy Bird [12] for our user studies." [P13]
  - "Analysis of the data shows that while world alteration does not provide" [P6]
  - "This paper evaluates the potential benefits of world alteration" [P26]
  - "Users perform much better in manual world alteration" [P27]
- Fingerprints:
  - "In world alteration, instead of hiding latency, the game is made easier" [P3]
  - "Data from 18 users show world alteration does not totally overcome network latency" [P1]
  - "This rest of this paper is organized as follows" [P8]
  - "Visually, there appears to be a positive relationship between QoE and performance" [P24]
  - "Future work is to continue evaluation with more users" [P28]
