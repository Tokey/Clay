# Voice: Compensating for Latency in Cloud-based Game Streaming using Attribute Scaling (C-Conf-2022_game-scale-qomex-22)
claypool_lab | 2022 | Proceedings of the 14th International Conference on Quality of Multimedia Experience (QoMEX), short conference paper
## A. Section by section
### Abstract
- Moves in order:
  - Problem: names the cost of the technology (latency, worse performance and experience).
  - Technique: claims the remedy with a hedge ("potentially exactly counteracting").
  - Method: "We" incorporate, deploy, evaluate in one long coordinated sentence.
  - Result: one clause, hedged for QoE ("may improve QoE") and firm for performance.
- Sentence shapes: opens "Cloud-based game streaming has", "Attribute scaling can make", "We incorporate attribute scaling", "Analysis through a user study"; present tense throughout; "we/our" appears once each; no numbers at all; 4 sentences, about 90 words.
- Templates:
  - {Technology} has the disadvantage of {cost}, {worse outcomes}.
  - {Technique} can {benefit}, potentially {stronger effect}.
  - We {incorporate X into N systems}, deploy them on {platform} and evaluate their efficacy by measuring {DVs}.
  - Analysis through a user study shows that our {methods} improve {DV1} and may improve {DV2}.
- Quotes: "Attribute scaling can make the game easier, potentially exactly counteracting the difficulty added by the latency." [P1]; "our compensation methods improve player performance and may improve QoE" [P2].
### Introduction
- Moves in order: define the technology by contrast (P3); name latency cost with a six-reference cluster (P3); say traditional fixes do not apply (P3); introduce attribute scaling (P4); describe how a designer would use it (P4); state the benefit and contrast platforms (P5); "This paper presents..." contribution paragraph (P8).
- Sentence shapes: "Cloud-based game streaming differs from", "Prior work has shown even", "One promising technique for", "To compensate for latency, the", "This can provide for", "We develop two custom"; present tense and present perfect for prior work; "we" only in the contribution paragraph; sentences 20-40 words, long with parenthetical e.g. lists "(e.g., keyboard, mouse)"; modal verbs "can", "could", "would" dominate.
- Templates:
  - {Topic} differs from {X} in that {feature}.
  - Prior work has shown {claim} [r1], [r2], [r3].
  - One promising technique for {domain} is {technique} [r].
  - This can provide for {benefit}, regardless of {factor}.
  - This paper presents a step towards {X}. We develop {N} ... We deploy ... and use them in {N} user studies to evaluate ...
- Quotes: "While this architecture offers advantages over traditional game systems, it has the significant disadvantage of client-server round-trip latency for all game actions." [P3]; "The cloud-based game engine would then make automatic adjustments on the fly" [P4].
### Related work
- absent. Prior work is cited in the introduction and in P15-P16 as "Our previous work took user study data and derived models" [P15] (past tense, first-person possessive).
### Methodology or system (II.A Games and Attribute Scaling, II.B User Study)
- Moves in order: designed-and-built statement (P9); game 1 description with figure pointer (P10); scaling method with figure (P11); game 2 description and scaling (P12-P13); deployment and latency API (P14); metric definitions and earlier-model pointer (P15); equations (P16-P19); testbed (P20-P21); design accommodation (P22); conditions (P23); MOS survey (P24); recruitment (P25).
- Sentence shapes: "We designed and developed", "Catalyst is a first", "Figure 1a shows a", "The hitboxes are highlighted", "Both games are deployed", "We setup a testbed"; present tense for the games and tools, past tense for procedure; mostly active with "we" and "users"; passives for tools ("was used to add"); short sentences of 10-20 words in game description, long specification sentences in P20; parentheses carry specs "(a Casio EX-ZR100)", "(64-bit)", "(σ 6.9 ms)".
- Templates:
  - We designed and developed {N} custom games from scratch using {engine}.
  - {Game} is a {genre} where players {action}. Figure {N} shows a screen shot.
  - The {type} attribute scaling for {Game} is depicted in Figure {N}.
  - After a tutorial (results discarded), users played {time} rounds with {levels} of added latency.
  - Participants were recruited via {channel}.
- Quotes: "Only one player had added latency while the opponent had no added latency nor latency compensation." [P23]; "Clumsy2 v0.2 (64-bit), a network manipulation tool, was used to add additional latency" [P21].
### Results or analysis (III A Participants, B Performance, C Quality of Experience)
- Moves in order: participant counts and exclusion (P26); scope restriction (P27); figure reading (P28); per-level significance plus overall t-test (P29-P30); shared QoE trend (P31); Catalyst QoE with caveat (P32); Nova QoE with significant result (P33).
- Sentence shapes: "Catalyst had 26 users", "We computed hit accuracy only", "From the data, without", "Differences in accuracy with", "Overall, there was a", "With latency compensation on,", "For Nova, QoE values"; past tense for what happened, present for what the figure shows ("Each point is the mean"); "there was" existential frames for tests; hedging with "about", "almost", "only about"; 15-30 words per sentence.
- Templates:
  - {Game} had {N} users participate in the study.
  - Differences in {DV} with {X} were statistically significant (α 0.05) at all {levels}.
  - Overall, there was a significant difference in {DV} for {A} (M=, SD=) and {B} (M=, SD=), t(df)=, p=.
  - With {X} on, {DV} values were {n}% higher at {level} and {m}% higher at {level}.
  - However, given {caveat}, there was not a significant effect on {DV}.
- Quotes: "In converse, with hitbox attribute scaling, accuracy remains high despite the latency." [P28]; "For both Catalyst and Nova, participant QoE decreased with added latency both with and without latency compensation." [P31].
### Discussion
- absent. Interpretation is a clause inside the results ("given the relatively small sample size ... there was not a significant effect") [P32].
### Limitations
- absent as a section; limits appear as scope sentences ("only Fireball is analyzed here due to space constraints" [P27]) and one sample-size caveat [P32].
### Conclusion and future work
- Moves in order: claim sentence; what we did ("We incorporate ... and deploy ..."); evaluation finding with QoE caveat; future work (one sentence, last).
- Sentence shapes: "Game attribute scaling can", "We incorporate mathematical models", "Evaluation via two user studies", "Future work is also to"; present tense; "we" once; 4 sentences, one paragraph.
- Templates:
  - {Technique} can improve {domain} by {mechanism}.
  - We incorporate {X} into {N} {systems} and deploy them on {platform}.
  - Evaluation via {N} user studies shows {technique} can keep {DV} high despite {factor}, with additional {work} needed for {DV2}.
  - Future work is also to {build X into Y}.
- Quotes: "Evaluation via two user studies shows attribute scaling latency compensation can keep player performance high despite network latency" [P34]; "Future work is also to build attribute scaling into a game engine (e.g., UE4) to scale select game object attributes automatically." [P34].
## B. Results reporting
- Figure intro step by step: (1) name the figure and what it plots ("Figure 4a depicts the accuracy of the fireball spell versus latency"); (2) axes ("The horizontal axis is the added latency and the vertical axis is the change in accuracy from the base condition without added latency."); (3) what a point is and the error bars ("Each point is the mean for all users for that condition, shown with a 90% confidence interval."); (4) colors ("The red data are for rounds with no latency compensation and the green data are with hitbox attribute scaling."); (5) reading with "From the data, ..." then magnitude then contrast "In converse, ...". Second example: "Figure 4b shows the change in accuracy for Nova with added latency, with axes and data as for Figure 4a." [P30].
- Statistics formats, one each:
  - Per-level test: "statistically significant (α 0.05) at all added latency values" [P29]
  - Overall t-test: "(M=93.5, SD=9.9) ... (M=89.1, SD=14.6), t(98)=3.03, p=0.003" [P30]
  - Small p: "t(44)=8.01, p<0.001" [P29]
  - Negative t: "t(53)=-0.73, p=0.23" [P32]
  - CI: "shown with a 90% confidence interval" [P28]
  - Percent lift: "QoE values were 3% higher at 50 ms and 10% higher at 150 ms" [P33]
  - Slope: "decreased about 0.5 points per 50 ms of latency" [P33]
  - Hardware sigma: "39.2 ms (σ 6.9 ms)" [P20]
- Tense, person, hedging: results narrated in past ("accuracy decreased", "was not a significant effect") with present for what the figure shows ("accuracy decreases with latency"); no "we" in results except "We computed"; hedges "about", "almost", "only about", "relatively small"; before a number comes the level ("at 100 ms"), after it the contrast or the caveat.
- Number load: values live in prose (QoE means, percent lifts, t-tests), in Fig. 4 (accuracy change) and Table I (demographics). A typical results sentence carries 2-4 numbers; the two test sentences carry 8-9.
- Most number-dense prose sentence: "Overall, there was a significant effect on the QoE for compensation on (M=3.9, SD=1.2) and compensation off (M=3.7, SD=1.2), t(197)=1.87, p=0.03." [P33]
## C. Characteristic words
1. "can" (hedged capability) - "attribute scaling can improve cloud-based game streaming" [P34]
2. "may" - "may improve QoE" [P2]
3. "potentially" - "potentially exactly counteracting the difficulty" [P1]
4. "regardless of" - "regardless of the client’s latency" [P4]
5. "despite" - "accuracy remains high despite the latency" [P28]
6. "However," - "However, given the relatively small sample size" [P32]
7. "Overall," - "Overall, there was a significant difference" [P29]
8. "From the data," - "From the data, without latency compensation" [P28]
9. "In converse," - "In converse, with hitbox attribute scaling" [P28]
10. "both" - "for both games", "both with and without" [P15, P31]
11. "about" / "almost" - "about 10% higher", "almost half" [P32, P28]
12. "users" / "participants" - "users played", "participants filled out a survey" [P23, P24]
13. "players" - "player performance", "players cast spells" [P10]
14. "Overall" paired with "significant" - "a significant effect on the QoE" [P33]
15. "relatively" - "relatively lightweight", "relatively small sample size" [P3, P32]
16. "scaled" / "scaling" - "The time window duration is scaled (lengthened)" [P13]
17. "e.g.," in parentheses - "(e.g., keyboard, mouse)" [P3]
18. "provide for" - "This can provide for a uniform game experience" [P5]
19. "via" - "recruited via University mailing lists" [P25]
20. "intended / envisioned" - "the game experience envisioned by the game designer" [P5]
## D. Against the reference profiles
Mean sentence length | matches advisor | long specification and claim sentences of 25-40 words in P3, P20, P32 (rough)
Short sentences (share) | matches advisor | few under 10 words; "In the actual game, the hitboxes are invisible." among the exceptions
Paragraph | matches advisor | most paragraphs 3-5 sentences; P5, P25 shorter
One-sentence paragraphs | matches advisor | P31 and P17-P18 (about 4-5 of 34)
"we" per 1k words | matches advisor | about 7 "We" sentences in about 1,700 words (rough 3-4 per 1k)
"our" per 1k words | matches advisor | "our games", "our testbed", "our analysis", about 6 in the paper
Past-tense verb share | matches neither | methods past ("users played") but system and intro present; mixed
Present-tense verb share | matches advisor | abstract, introduction, conclusion all present
Related work tense | matches advisor | present ("Prior work has shown"), no section
Own earlier work | matches neither | "Our previous work took user study data" (first-person possessive, past)
Hedges per 1k | matches advisor | "can", "may", "potentially", "about", "almost", "relatively" are frequent
"since" per 1k | matches advisor | "since the client is “thin,”" [P3]; "since it accounted for 60%" [P27]
"while" per 1k | matches advisor | "While some cloud-based ... others" [P5]; "While Catalyst is intended" [P22]
Citation rate per 1k | matches advisor | 18 distinct references in about 1,700 words
Oxford comma share | matches advisor | "water, fire and air elements"; "player performance, game difficulty and scale factor" (no serial comma); one "0, 100, or 200 ms"
Spaced units | matches student | "11 ms", "200 ms", "60 Hz" all spaced
"ms" vs "milliseconds" | matches student | "ms" nearly always, "milliseconds" in two places
Decimals per 1k | matches student | many decimals (MOS, p-values, latencies)
Headline N | matches neither | "Catalyst had 26 users participate" (digits, per game)
Person noun | matches advisor | "users" most often, "participants" in procedure
Descriptives | matches advisor | "(M=3.7, SD=1.2)" no spaces
Effect sizes | matches advisor | none reported
Caption style | matches advisor | short noun-phrase captions ("Accuracy versus latency.") but with a final period, which matches student
Definition before use | matches advisor | metrics defined in a separate sentence in P15, before results
Conclusion future work | matches advisor | "Future work is also to build ..."
Roadmap | matches neither | absent
Method sentence about the design | matches advisor | "We deploy both games ... and use them in two user studies to evaluate"
Numbers per 100 words | matches student | many numbers in methods and results (rough 4-5 per 100)
## E. If a writer with the student's habits imitated this paper
1. They would state RQs or hypotheses; this paper has none and states only the goal "a step towards".
2. They would add Bonferroni and dz; this paper reports a bare t-test with M and SD.
3. They would write "Twenty-six participants"; this paper writes "Catalyst had 26 users participate in the study."
4. They would use "players" in methods; this paper uses "users" and "participants".
5. They would put limitations in a section; this paper puts one caveat inside the QoE sentence ("However, given the relatively small sample size").
6. They would use past-tense for related work and self-citation as "we showed"; this paper uses "Prior work has shown" and "Our previous work took".
7. They would write a roadmap and a contribution list; this paper has none, only "This paper presents a step towards".
8. They would use "Future work could ..."; this paper writes "Future work is also to build ...".
## F. Register and word choice
- Academic vocabulary:
  - efficacy: "evaluate their efficacy by measuring impact"
  - incorporate: "We incorporate attribute scaling models into two different games"
  - counteracting: "potentially exactly counteracting the difficulty"
  - regardless of: "regardless of the client’s latency"
  - envisioned: "the game experience envisioned by the game designer"
  - resilient: "accuracy is resilient through 100 ms of latency"
  - accounted for: "it accounted for 60% of all spells cast"
  - yielding: "yielding a total of 95 rounds for accuracy analysis"
  - derived: "derived models that relate attribute scaling to player performance"
  - resulted in: "This resulted in 18 participants with latency conditions"
  - in converse: "In converse, with hitbox attribute scaling"
  - aligned with: "at times aligned with the music"
  - targeted for: "development targeted for their platform"
  - uniform: "This can provide for a uniform game experience"
  - on the fly: "make automatic adjustments on the fly"
- Nominal style (verbatim):
  - "Evaluation via two user studies"
  - "Differences in accuracy with latency compensation"
  - "Attribute adjustments would not necessarily be appropriate"
  - "Analysis of the results"
  - "client-server round-trip latency for all game actions"
  - "temporal window scaling latency compensation"
  - "additional tuning work needed for QoE"
  - "automatic adjustments on the fly"
- Plain spots:
  - "In the actual game, the hitboxes are invisible." [P11]
  - "Conditions were randomly shuffled for both games." [P23]
  - "Students could receive credit for game or psychology courses." [P25]
- Verbs: authors do (develop, deploy, incorporate, evaluate, present, design, setup, compute, recruit, discard); data show (decrease, degrade, remain, drop, average, improve, accounted for, was significant).
  - "We develop two custom games each with a different attribute scaling technique" [P8]
  - "We computed hit accuracy only for rounds were a player cast fireball 5 or more times" [P27]
  - "accuracy decreases with latency, degrading by almost half" [P28]
  - "decreased slightly to 4.0 with latency 100 ms and then dropped sharply to about 2.8" [P32]
- One-sentence fingerprint:
  1. "This paper presents a step towards attribute scaling for latency compensation in a game engine." [P8]
  2. "In converse, with hitbox attribute scaling, accuracy remains high despite the latency." [P28]
  3. "Attribute scaling can make the game easier, potentially exactly counteracting the difficulty added by the latency." [P1]
  4. "Future work is also to build attribute scaling into a game engine (e.g., UE4) to scale select game object attributes automatically." [P34]
  5. "However, given the relatively small sample size" [P32]
