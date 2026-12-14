# Voice: Teddies: Trained Eddies for Reactive Stream Processing (C-Conf-2008_teddies)
claypool_lab | 2008 | Proceedings of the 13th International Conference on Database Systems for Advanced Applications (DASFAA)

Counts below are rough, from one close read of the extracted text (about 39 numbered paragraphs, roughly 4,000 words). Treat "about N" as an estimate.

## A. Section by section

### Abstract
- Moves in order:
  - Contribution: names the system and its hybrid claim [P1].
  - Mechanism: adaptive packetization of tuples, then a packet-level scheduler [P1].
  - Fallback: the scheduler "degrades to the Eddies scheduler in the worst case scenario" [P1].
  - Evaluation: what is compared, then a classification of when the simple strategy wins [P1].
- Sentence shapes: opens with "In this paper, we present ..." or with the system as subject ("The Teddies optimizer groups tuples ..."). Present tense throughout. Long sentences, often 30 or more words. Three sentences carry the whole abstract; no parentheses, no numbers.
- Templates:
  - "In this paper, we present {system}, that combines the key advantages of {A} with the scalability of {B}."
  - "The {system} scheduler degrades to the {baseline} scheduler in the worst case scenario."
  - "We present experimental results that compare {metric} of {system} with {baseline}."
- Quotes:
  - "In this paper, we present an adaptive stream query processor, Teddies" [P1]
  - "The scheduler degrades to the Eddies scheduler in the worst case scenario." [P1]

### Introduction (includes Section 2, Background, which the extraction tags as introduction)
- Moves in order:
  - Hook: the spread of streaming applications, with a list of examples [P2].
  - Problem: query plans must adapt to turbulence in the data; a static optimizer is inadequate [P4].
  - Two strategies: data flow is rigid, Eddies is fine-grained but costly in memory and scheduling [P5].
  - Contribution: "we propose Teddies, Trained eddies, - a hybrid system" [P6].
  - Mechanism and a fair-sounding cost statement: latency is the price [P6, P7].
  - Preview of experiments, then a plain outcome claim [P7].
  - Roadmap, one sentence with semicolons [P8].
  - Section 2.1 (data flow) [P9]: describes the architecture, then the blocking problem, then the motivation for Eddies.
  - Section 2.2 (Eddies) [P10-P13]: describes tuple routing, SteMs, a worked join example, the lottery scheduler.
- Sentence shapes: sentence openers are mostly "The ..." noun phrases or "In this paper, we ...". Subordinate-clause openers appear several times in the background ("While the data flow optimizer ...", "Since each tuple need not ...", "As its scheduler operates ..."). Transition openers ("However,", "Thus,", "Moreover,") are common. Mostly active voice; background passives ("are scheduled", "is adjusted") in the mechanics. Present tense for general claims.
- Templates:
  - "{Phenomenon} is the main motivation for the introduction of the {system} framework."
  - "The cost of the {system} is the introduction of latency into the system since {reason}."
  - "In this paper, we propose {system}, a hybrid system that incorporates the {A} of {B} with the {C} of {D}."
- Quotes:
  - "A stream query optimizer must, thus, be able to adapt to changing conditions" [P4]
  - "The cost of the Teddies system is the introduction of latency into the system" [P7]
  - "The rest of the paper is organized as follows" [P8]

### Related Work
- Moves in order:
  - Field overview with a citation cluster for static and stream systems [P31].
  - Static-database re-optimization strategies, and why they "have limited direct applicability for stream systems" [P32].
  - Stream migration strategies, each with a named drawback (for example, stateful joins) [P33].
  - Eddies as the authors' central reference: the cited author as subject, then design choices [P34].
  - Implementation detail (bitmaps, SteM vs STAIR) and a note on what it complicates [P35].
  - Routing-policy alternatives, ending on a closely related approach [P36].
- Sentence shapes: the citation is the subject-adjacent item ("Madden et al. [AH00,MSHR02] have developed ..."; "Zhu et al. [ZRH04] have developed ..."). Present and present-perfect tense for prior work ("has been studied", "has been adapted"). Citations sit inside sentences as bracketed keys, not author-year. Sentences are long; one paragraph is a single sentence [P31].
- Templates:
  - "{Author} et al. [{cite}] have developed a {adjective} {technique} called {name}."
  - "{Strategy} has limited direct applicability for {setting}, as {reason}."
  - "An approach similar to ours that provides {feature} has also been proposed [{cite}]."
- Quotes:
  - "Madden et al. [AH00,MSHR02] have developed a novel tuple-based routing called Eddies" [P34]
  - "These approaches have limited direct applicability for stream systems." [P32]
  - "An approach similar to ours that provides virtual batching of tuples has also been proposed" [P36]

### Methodology or System (Sections 3 and 4.1)
- Moves in order:
  - Motivation: Eddies is "limited in its scalability by the fine granularity of its routing decisions" [P14].
  - Concept: the packet, tuples grouped by shared history; the trade-off stated as reduced adaptivity and added latency [P15].
  - Design overview in one sentence [P16].
  - Data structures: scheduler queue and metaqueues, with the state variables enumerated in parentheses [P17].
  - Correctness invariant, with a contrast to Eddies [P18].
  - Algorithm: packet threshold adaptation, then the router step [P19-P22].
  - Setup: implementation sharing, a three-way join on uniform random integers, a random router to equalize costs [P23-P24].
  - Batch-driven input model and what it measures [P25].
- Sentence shapes: system description in present tense ("The Teddies scheduler thus works at the granularity of packets"). The experimental setup switches to past or present perfect for what was done ("we implemented", "we ensured", "we modified"). Mechanics in passive. "Thus" and "since" carry the causal links.
- Templates:
  - "To evaluate the {design}, we implemented both the {A} and the {B} and ran sample queries."
  - "Consequently, each of the possible {paths} through the {query} have the same cost."
  - "Since all possible {plans} have the same cost, the {policy} was not exercised."
  - "The {data structure} maintains references to those {units} which are currently eligible for scheduling."
- Quotes:
  - "To evaluate the Teddies design, we implemented both the Teddies and the Eddies architectures and ran sample queries" [P23]
  - "we ensured that all routing decisions have equal cost by using a simple random routing policy" [P24]
  - "This is in contrast to the policy employed by the Eddies system." [P18]

### Results or Analysis (Section 4.2, plus the figure-reading text in the caption block)
- Moves in order:
  - Focus: what is compared, stated plainly [P26].
  - Experiment 1: join selectivity swept by doubling a window; low-cost router chosen on purpose [P27].
  - Experiment 2: occupancy instrumentation, with the figure cited as "affirming" the earlier result [P28].
  - Experiment 3: simulated scheduler cost by adding dummy instructions [P29].
  - Synthesis: a "Collectively" paragraph that reads the three figures together and states the regime boundary [P30].
- Sentence shapes: "The first set of experiments compared ..." (past). "Figures 6 and 7, show that ..." (present, for what the figures show). "We ran a series of experiments to measure ..." (past, for the author's action). "However, we point out in Figure 8 that ..." (present, for interpretation).
- Templates:
  - "The {first, second, last} set of experiments {compared, targeted, geared} {towards} {measure}."
  - "Figure {n} shows the results of our experiments."
  - "As can be seen from Figure {n}, the total {metric} of {A} is better than {B} for {range}."
- Quotes:
  - "The focus of our experiments was to compare the cost of the Teddies system with that of the Eddies system." [P26]
  - "Figures 6 and 7, show that the Teddies system performs better when the metaqueues are large" [P30]
  - "However, the Teddies system outperforms the Eddies system at higher selectivities (greater than 32.0)." [caption block, Fig. 6]

### Discussion
- absent as a section. Interpretation is folded into the last results paragraph [P30] and the figure sentences in the caption block (for example "At lower selectivities the opportunities for packetization are fewer").

### Limitations
- absent as a section. The closest thing is the cost framing in [P15] (reduced adaptivity, increased latency), which reads as a design trade-off, not a limitations paragraph.

### Conclusion and Future Work
- Moves in order:
  - Restatement of the contribution, with "In this paper we have introduced ..." (no comma after "paper") [P37].
  - Findings as "Our experiments have shown that ..." followed by three short findings, each opened by "Our experiments" or "Finally," [P37].
  - Future work, one sentence: "In the future, we plan on investigating the adaptivity of the Teddies architecture" [P38].
  - Last sentence restates the one condition for benefit [P38].
- Sentence shapes: present perfect for results of the paper ("have introduced", "have shown"), simple future for plans. Active, "we" or "our experiments" as subject.
- Templates:
  - "In this paper we have introduced {a new type of} {system}."
  - "Our experiments have shown that the {algorithm} is able to produce {outcome} in the case of {condition}."
  - "In the future, we plan on investigating the {topic} of the {system}."
- Quotes:
  - "Our experiments have shown that the packetization algorithm is able to produce large packets" [P37]
  - "In the future, we plan on investigating the adaptivity of the Teddies architecture." [P38]

## B. Results reporting

- How a figure is brought in and read, step by step:
  1. A figure-number sentence states what the figure shows: "Figure 6 shows the results of our experiments."
  2. Axes are defined in the same paragraph, inside the figure text: "The x-axis depicts the join selectivity and the y-axis the runtime ratio."
  3. The metric is normalized and explained: "The runtime ratios are normalized by dividing the Teddies runtime cost by the total Eddies runtimes."
  4. A range-bounded comparison is stated: "As can be seen from Figure 6, the total runtime cost of the Eddies system is better" (then "for lower join selectivities").
  5. A mechanism gives the reason, in a sentence starting "At lower selectivities ..." or "However, higher selectivities result in ...".
  6. Figures are cited as a set ("Figures 6 and 7", "Figure 6-8"), with a range reading ("the metaqueues are large").
  The axis and normalization sentences sit in the extracted caption block, but they read as the body paragraph for the figure.
- Every distinct format used for statistics and numbers:
  - Decimal with a trailing zero for integer-valued selectivity: "(between 1.0 and 16.0)" [caption block, Fig. 6].
  - Spelled-out counts in prose: "three input streams", "the five metaqueues" (caption block, Fig. 7), "the first three metaqueues".
  - Parenthetical enumeration: "(1) occupancy - which counts the total number of tuples" [P17].
  - Section cross-reference: "Section 3.2".
  - Figure range with a dash: "Figure 6-8" [P30].
  - No descriptive statistics (no M, SD, or CI), no test statistics, no p-values, no effect sizes. Results are runtime ratios and "the resulting running average".
- Tense, person and hedging in results:
  - Past for what was done: "The experiments measured", "we instrumented the code as follows".
  - Present for what the figures show: "Figures 6 and 7, show that ..."; "Figure 8 shows that ...".
  - Person: "we" for the authors' actions, "our experiments" as the usual subject of findings.
  - Before a number: the condition is set first ("we start with a window size that yields an average selectivity of 1.0").
  - After a number: a short interpretive sentence, often with "thus" or "However,".
  - Hedging is rare: one "presumably" [P30] and one "may" [P7]. Results are stated flatly.
- Number load:
  - Values live in figures. Prose has almost no numeric values; roughly 1 to 2 numerals per 100 words, with counts written as words.
  - A typical results sentence carries 0 to 1 number.
  - Most number-dense prose sentence: "for lower join selectivities (between 1.0 and 16.0)" (caption block, Fig. 6), with "greater than 32.0" in the next sentence.

## C. Characteristic words

1. thus: "The Eddies system, thus, routes tuples through the SteM operators" [P12]
2. however: "However, the topology of the query plan is difficult to change" [P9]
3. moreover: "Moreover, it should be noted that although all other steps are common" [P22]
4. hence: "Hence, a change to a potentially more advantageous query topology" [P9]
5. consequently: "Consequently, each of the possible paths through the three-way join" [P24]
6. additionally: "Additionally, the threshold value for each packet type is adjusted dynamically" [P6]
7. in addition: "In addition, for the Teddies system, we modified the query operators" [P23]
8. i.e.,: "the criterion used to decide the eligibility of a given metaqueue" [P21] and "the scheduling cost" [P29] (used after an en dash or as "i.e., the criterion")
9. that is: "by the fine granularity of its routing decisions - that is by its tuple routing" [P14]
10. en masse: "the entire train of tuples in the metaqueue are processed en masse" [P20]
11. trade-off: "the trade-off of grouping tuples into packets is that of a reduced adaptivity" [P15]
12. amortize: "allows Teddies to amortize the cost of maintaining the metaqueues across many tuples" [P30]
13. since (clause opener): "Since all possible query plans have the same cost" [P24]
14. while (contrast clause): "while highly reactive, is limited in its scalability" [P14]
15. depicts: "The x-axis depicts the join selectivity" [caption block, Fig. 6]
16. significant: "the adaptive packetization of Teddies can provide significant performance benefits" [P30]
17. highly: "is a highly adaptive architecture for computing stream queries" [P10]
18. overall: "Collectively the above graphs present an overall picture" [P30]
19. in theory: "While the data flow optimizer is adaptive in theory" [P5]
20. as opposed to: "making routing decisions per packet as opposed to the per tuple routing decisions" [P15]

Other recurring items that did not make the list: "Here," as a sentence opener ("Here, we varied the join selectivities") [P28]; "explicitly" [P34]; "in essence" [P22]; "en masse" also at [P9].

## D. Against the reference profiles

- Mean sentence length | matches advisor | roughly 22-25 words (rough estimate); long, multi-clause sentences
- Short sentences (share) | matches advisor | about 1 in 12 sentences under 10 words, e.g. "These approaches have limited direct applicability for stream systems." [P32]
- Paragraph | matches neither | paragraphs run about 100-160 words and 4-6 sentences, longer than both profiles
- One-sentence paragraphs | matches neither | about 3 of 39 ([P3] footnote, [P16], [P31]); well under 20%
- "we" per 1k words | matches neither | about 4-5 per 1k (rough); "we" is frequent in the setup and results (for example [P27], [P28], [P29])
- "our" per 1k words | matches advisor | about 4 per 1k (rough); "our experiments" in [P26], [P37]
- Past-tense verb share | matches neither | mixed: system and background in present, experiments in past (rough)
- Present-tense verb share | matches advisor | system description and background in present ("The Teddies scheduler thus works at the granularity of packets")
- Related work tense | matches advisor | present or present perfect: "Madden et al. [AH00,MSHR02] have developed ..." [P34]
- Own earlier work | absent | no prior work of the authors is cited as own work; the Eddies work is cited as others'
- Hedges per 1k | matches neither | very few, about 2 per 1k (rough); "presumably" [P30], "may have to remain" [P7]
- Subordinator-initial sentences | matches neither | roughly 7 percent (rough): "While the data flow optimizer ...", "Since each tuple need not ...", "As its scheduler operates ..."
- Transition-initial sentences | matches neither | roughly 8 percent (rough): "However,", "Thus,", "Moreover,", "Hence,", "Additionally,", "Finally,"
- "since" per 1k | matches advisor | about 1 per 1k (rough): "Since all possible query plans have the same cost" [P24]
- "while" per 1k | matches advisor (loosely) | about 2 per 1k (rough): "while highly reactive" [P14]
- Citation rate per 1k | matches neither | about 8 to 9 bracketed citation groups per 1k (rough), above both profiles; citations cluster in [P31-P36]
- Oxford comma share | matches student | used in nearly every list of three or more: "SELECT, PROJECT, and JOIN" [P10]
- Spaced units ("25 ms") per 1k | absent | no measured units in the text
- "ms" / "milliseconds" | absent | no units
- Decimals per 1k | matches neither | low, about 1 to 2 per 1k (rough): "selectivity of 1.0" [P27]
- Headline N | absent | no human participants; no sample size
- Person noun | absent | no participants; "the authors" only in acknowledgments [P39]
- Descriptives | absent | no M or SD reported
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | noun phrase, no final period: "Fig. 6. A Comparison of the Runtimes of Teddies with the Eddies Baseline"
- Definition before use | matches student | axes and terms are defined inside the figure paragraph: "Here, the x-axis represents the delay in terms of the total number of extra instructions" [caption block, Fig. 8]
- Conclusion future work | matches neither | "In the future, we plan on investigating ..." [P38]; not "Future work could ..." or "Our future work is to ..."
- Roadmap | matches both | one sentence, semicolon-joined: "Section 4 outlines our experimental methodology and presents our preliminary experimental results" [P8]
- Method sentence about the design | matches student (loosely) | "we implemented both the Teddies and the Eddies architectures and ran sample queries" [P23]
- Word length (letters per word) | absent | not measured
- Nominalizations per 1k words | matches advisor (rough) | dense -tion and -ity nouns, e.g. "the difficulty of handling stateful operators" [P33]; not counted exactly
- Numbers per 100 words | matches neither | about 1 to 2 numerals per 100 words in prose (rough); most numbers live in figures

## E. If a writer with the student's habits imitated this paper

1. Would write "we designed and executed a user study" style method sentences. This paper's method sentence is "we implemented both ... and ran sample queries" [P23]. Imitators would add user-study verbs and a participant count that do not exist here; the paper has no participants.
2. Would write past tense for background work ("found", "showed"). The paper uses present perfect for prior work: "Zhu et al. [ZRH04] have developed a moving state and a parallel track strategy" [P33].
3. Would open with a subordinate clause or a transition in most paragraphs. This paper opens many paragraphs with a noun phrase subject ("The Eddies system ...", "The scheduler ...") and uses "thus" mid-sentence between commas [P12].
4. Would cut the citation cluster down to one per claim. This paper stacks bracketed keys, for example "[AH00,MSHR02,Des04,DH04]" [P5], and uses them as the subject of a sentence.
5. Would hedge results ("might", "could") and make the claim soft. This paper states results flatly: "Figures 6 and 7, show that the Teddies system performs better" [P30]; hedges are rare.
6. Would give descriptive statistics, effect sizes, and an explicit limitations section. This paper has none of these; a limitations-like note appears only as a cost trade-off [P15].
7. Would write "Future work could ..." or add a multi-part future work list. This paper gives one plan sentence: "In the future, we plan on investigating the adaptivity of the Teddies architecture" [P38].
8. Would write spaced-out prose numbers and long figure-free result paragraphs. This paper keeps numbers in figures, writes counts as words ("three input streams", "five metaqueues"), and uses short numeric ranges only inside figure text ("between 1.0 and 16.0").

## F. Register and word choice

- Academic vocabulary (formal, non-topic; plainer alternative in brackets):
  1. "The most egregious problem faced by stream query optimizers" [worst] [P4]
  2. "prohibitively expensive in terms of the memory requirements" [too expensive] [P5]
  3. "The potential gains of this amortization is harnessed by the scheduler" [used] [P15]
  4. "amortize the cost of maintaining the metaqueues across many tuples" [spread] [P30]
  5. "The scheduler degrades to the Eddies scheduler" [gets worse] [P1]
  6. "it is near impossible to apriori define a set of plans" [very hard] [P32]
  7. "but in of itself is technically infeasible" [impossible] [P32]
  8. "need not compute apriori the optimal query plan topology" [in advance] [P5]
  9. "turbulence exhibited by most data streams" [seen in] [P4]
  10. "may no longer be prudent at a later time" [wise] [P4]
  11. "to deal with this dynamicity" [change] [P4]
  12. "have fueled the development of applications" [driven] [P2]
  13. "When a tuple bubbles to the top of the queue" [moves] [P12]
  14. "This ensures that there is no starvation" [nothing is ignored forever] [P6]
  15. "Operating in the high selectivity regime" [range] [P30]
- Nominal style (verbatim, -tion, -ment, -ity, -ance, -ence nominalizations):
  1. "the development of applications" [P2]
  2. "adaptive packetization of tuples" [P1]
  3. "the overhead of our adaptive packetization algorithm" [P7]
  4. "the difficulty of handling stateful operators" [P33]
  5. "the reduction of repeated probing" [P35]
  6. "the adaptivity of the Teddies architecture" [P38]
  7. "the fluctuations in the internal packet sizes" [P6]
  8. "the introduction of this second dimension" [P1]
- Plain spots (deliberately plain):
  1. "The focus of our experiments was to compare the cost of the Teddies system with that of the Eddies system." [P26]
  2. "In this paper we have introduced a new type of adaptive query processor." [P37]
  3. "Figures 6 and 7, show that the Teddies system performs better when the metaqueues are large" [P30]
- Verbs:
  - (a) What the study or authors do: present, propose, introduce, implement, ran, measure, compare, vary, instrument, simulate, ensure, plan.
  - (b) What the data show: show, perform (better), outperform, highlight, affirm, point out, depict.
  - Typical quotes (4):
    1. "we propose the Teddies system" [P14]
    2. "We ran a series of experiments to measure the overhead of our adaptive packetization algorithm" [P7]
    3. "Figures 6 and 7, show that the Teddies system performs better" [P30]
    4. "the Teddies system outperforms the Eddies system at higher selectivities" [caption block, Fig. 6]
- One-sentence fingerprint (5 sentences, verbatim, 25 words or fewer):
  1. "The scheduler degrades to the Eddies scheduler in the worst case scenario." [P1]
  2. "When a tuple bubbles to the top of the queue it is eligible for routing." [P12]
  3. "Consequently, each of the possible paths through the three-way join query tree have the same cost." [P24]
  4. "Operating in the high selectivity regime allows Teddies to amortize the cost of maintaining the metaqueues across many tuples." [P30]
  5. "The most egregious problem faced by stream query optimizers is the need for query plan adaptation" [P4]
