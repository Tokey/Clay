# Voice: An Analytic Comparison of RPS Video Repair (C-Conf-2008_media-repair)
claypool_lab | 2008 | Proceedings ACM/SPIE Multimedia Computing and Networking (MMCN) Conference

Note: the extraction has no heading for the introduction (P2-P10 sit under the abstract heading block), so it is treated as its own section. Absent: related work (no section; citations sit in P3-P4), discussion (folded into Section 3, e.g. P30), limitations (only in P34, under conclusion). Counts below are rough (about 120 sentences in total).

## A. Section by section

### Abstract (P1, one paragraph, about 7 moves)
- Problem: states the challenge and its cause, "Transmitting high-quality, real-time interactive video over lossy networks is challenging" [P1].
- Technique: defines the method in one sentence with an inline gloss, "A promising feedback technique for low-latency video repair is Reference Picture Selection (RPS)" [P1].
- Two modes: contrasts the two variants and what each relies on (NACK "optimistic", ACK "conservative") [P1].
- Dependencies: says what the choice depends on, "The choice between RPS NACK and RPS ACK depends on network conditions" [P1].
- Approach: "This paper derives two analytical models to predict the quality of videos" [P1].
- Findings: "Analysis shows that the best choice of ACK or NACK greatly depends upon the round-trip time and packet loss" [P1]; findings are numbered inline (1)-(5).
- Implication: "These insights derived from our models can help determine appropriate choices" [P1].
- Sentence shapes: 6 sentences, mostly 15-30 words; openers are "Transmitting", "A promising", "RPS operates", "Analysis shows", "These insights" (inanimate or noun subjects, no "we").
- Tense: present throughout; no past tense. Passive light ("are used" in "These models are used to study").
- Parentheses: acronym glosses ("(PSNR)", "(GOP)") and the numbered list.
- Templates:
  - "{Task} is challenging because {cause} can severely degrade {outcome}."
  - "A promising {technique} is {name} ({ABBR}), whereby {mechanism}."
  - "This paper derives {n} analytical models to predict {outcome} using {metric}."
  - "{Analysis} shows that the best choice of {A} or {B} greatly depends upon {factor1} and {factor2}."
  - "These insights derived from our models can help determine appropriate choices for {X} under various scenarios."
- Quotes: "Transmitting high-quality, real-time interactive video over lossy networks is challenging" [P1]; "This paper derives two analytical models to predict the quality of videos" [P1].

### Introduction (P2-P10, untitled in extraction; about 9 moves)
- Context: "Despite improvements in networking and video display technologies, network connections still lose data packets" [P2].
- Consequence: "Lost packets are especially detrimental to streaming video" [P2]; "one lost video packet can propagate errors to many subsequent video frames" [P2].
- Prior options and their costs: server feedback "adds too much latency to the video session"; FEC "requires additional channel capacity" [P2].
- Background on RPS with citations: "A promising feedback technique ... is Reference Picture Selection (RPS) [3- 5]" [P3]; two modes defined with parenthetical labels "(called RPS NACK mode)" and "(called RPS ACK mode)" [P3].
- Dependence: "The performance difference between RPS ACK and RPS NACK modes depends upon the latency and loss pattern" [P3].
- Gap: "to the best of our knowledge, there has been no systematic exploration of the impact of video and network conditions" [P4]. This is the only "our knowledge" gap claim in the paper.
- Approach and data: "A set of high-quality videos with a wide variety of scene complexity and motion characteristics are selected" [P4]; codec and bandwidth constraint stated in one sentence [P4].
- Findings as a bulleted list (P5-P8), each bullet one or two sentences of the form "As {x} increase, {y} degrades. However, {A} performs better than {B} when {x} is low."
- Implication: "These insights derived from our models are useful for helping select the repair technique" [P9].
- Roadmap: one sentence with semicolon-joined sections [P10].
- Sentence shapes: opens with "Despite", "Lost", "While", "A promising", "Although" (concessive openers), then a main clause with a gloss. Tense present for general facts, present perfect for prior work ("have detailed").
- Templates:
  - "Despite {advance}, {problem} still {verb} {object}."
  - "{Problem} is especially detrimental to {application} where {mechanism} means that {event} can {effect}."
  - "While {alternative} can {partial fix}, {limit} is limited." (verbatim form: "While video clients can use local concealment ... the ability ... is limited" [P2])
  - "To the best of our knowledge, there has been no systematic exploration of {topic}."
  - "The rest of this paper is organized as follows: Section {n} describes {x}; Section {m} analyzes {y}; and Section {k} draws conclusions."
- Quotes: "Lost packets are especially detrimental to streaming video" [P2]; "server feedback to request retransmission of lost packets adds too much latency to the video session" [P2].

### Analytical Model (Section 2; subsections 2.2 and 2.3, P11-P23; the "methodology or system" block)
- Scope: "This section derives analytical models for RPS ACK and RPS NACK" [P11].
- Assumptions, stated up front, in one paragraph: "The models target H.264 videos since this standard incorporates RPS ACK and RPS NACK" [P12]; "Since errors inside a GOB do not propagate to other GOBs" [P12]; "Our model assumes that each GOB is carried in a single network packet" [P12].
- Assumptions about feedback and concealment: "Both models assume reliable transmission of feedback messages since feedback is usually not part of the video syntax" [P13]; "Instead, constant quality for all locally concealed GOBs is assumed" [P13].
- Deferral to prior work: "Due to limited space, this paper does not provide the complete details for the analytical models; the reader is referred to [15] for more details" [P13].
- Equations are introduced with a colon-ending sentence and set off: "The expected PSNR for the n-th GOB is as follows:" [P19]; "The expected PSNR for GOB n:" [P23].
- Mechanism sentences use the model's own nouns as subjects, not the authors: "RPS ACK uses acknowledged frames as references" [P14]; "The age of the GOB selected as a reference GOB grows linearly with the length of the round-trip time" [P14].
- Consequence sentences use "Thus", "Therefore", "When ... uses ..., video quality is inherently lowered" [P14, P18].
- Parameters are sourced to prior work: "The values for i U are obtained from our previous work [13]" [P21] (first person possessive for own work).
- Tense: present for the model and assumptions; past only for the one-off setup ("the first δ GOBs have to be encoded in intra mode").
- Parentheses: symbol glosses and sub-cases, e.g. "(1-p) is the probability of GOB n being successfully received" [P17].
- Templates:
  - "This section derives analytical models for {A} and {B}, which aim at capturing {relationship}."
  - "The models target {standard} videos since this standard incorporates {mechanism}."
  - "Both models assume {condition} since {reason} is usually not part of {scope}."
  - "Due to limited space, this paper does not provide the complete details for {model}; the reader is referred to [{n}] for more details."
  - "{Method} uses {object} as a reference, and {condition} means that {consequence}."
- Quotes: "Due to limited space, this paper does not provide the complete details" [P13]; "The use of older reference GOBs for prediction degrades the effectiveness of compression for a GOB" [P18] (17 words; the paper's typical "use of X degrades Y").

### Results / Analysis (Section 3, P24-P32; the "results" block)
- Setup: "This section analyzes RPS performance under a variety of network conditions over a range of video contents" [P24]; clip facts in one sentence "Each video sequence contains 300 video frames with a frame rate of 25 frames/second (fps)" [P24].
- Clip grouping: "The content of these video clips can be roughly categorized into three groups" [P24].
- Move 1, RTT effect: "First, the impact of round-trip time on RPS video quality is examined" [P25]; figure named with the subject clip [P25].
- Move 2, loss effect: "Changes in RPS video quality as loss probability varies are investigated next" [P27].
- Move 3, mechanism: "This is due to the fact that with RPS NACK, larger round-trip times imply longer error propagation periods that causes video quality to degrade" [P27].
- Move 4, cross-over analysis (P29-P30): "Figures 5-7 compare RPS NACK and RPS ACK under different round-trip times by graphing PSNR versus packet loss" [P29].
- Move 5, content effect: "Figure 8 shows crossover point versus round-trip time for six distinct videos" [P30]; "For a fixed round-trip time, the crossover points for low-motion videos are higher than for high-motion videos" [P30].
- Move 6, GOP effect (P31-P32): "Finally, the RPS ACK and NACK models are used to investigate the impact of GOP size on video quality" [P31]; mechanism closes the paragraph with "This is because ..." [P32].
- Omitted data: "Similar trends were observed for five other tested video clips ... Due to space limitations, those results are not presented in this paper" [P28].
- Sentence shapes: 60-70% of sentences open with a figure name, a subordinator ("As", "When", "For", "Since", "With"), or a transition ("However", "Furthermore", "Finally"). Subject is "the video quality", "RPS NACK", "the cross-over point", "this", or "Analysis"; the authors ("we") never appear as the actor.
- Tense: present ("depicts", "degrades", "outperforms"); passive for procedure ("are investigated", "is examined", "were observed", "are selected").
- Length: long sentences, 20-35 words, with stacked clauses ("with an 80 ms round-trip time, when loss probability is less than 0.092").
- Templates:
  - "Figure {n} depicts {metric} versus {x} for {condition}."
  - "For all {conditions} in Figure {n}, as {x} increases, {metric} degrades."
  - "However, {the trend} is not uniform."
  - "For {mechanism}, each {event} propagates for a period of {duration}, so {cause} induces {effect}."
  - "This suggests that {A} does more harm to {metric} than does {B}."
- Quotes: "For all loss rates in Figure 1, as round-trip time increases, average PSNR degrades" [P25]; "This suggests that regardless of video content, increasing the error propagation is more harmful to video quality" [P30] (cut at 17 words).

### Conclusion and Future Work (Section 4, P33-P34)
- Restatement: "Reference Picture Selection (RPS) is an established video repair technique that allows the encoder to select one of several previous GOBs" [P33]. Opens by restating the technique with the full gloss again.
- Mechanism summary in short plain sentences: "RPS NACK cannot eliminate error propagation since a packet loss results in error propagation for approximately one round-trip time" [P33]; "RPS ACK always uses acknowledged GOBs as reference and thus eliminates error propagation entirely" [P33].
- Verdict: "Therefore, both RPS NACK and RPS ACK have merits and drawbacks" [P33].
- Findings in a colon-introduced list in one paragraph, semicolon-joined: "Analysis using the models shows: RPS ACK is more sensitive to round-trip times whereas RPS NACK is more sensitive to packet loss rates; ..." [P33].
- Limitations in one sentence: "This study uses PSNR to measure video quality" [P34]; "Our experiments use a fixed network capacity constraint" [P34].
- Future work: "Future work involves analyzing RPS performance further by utilizing the reportedly more accurate Video Quality Metric (VQM) [14]" [P34]; "Future work could explore the impact of network capacity constraints" [P34].
- Templates:
  - "{Technique} is an established {kind} that allows {agent} to select {object} for {purpose}."
  - "{Mode} cannot eliminate {problem} since {event} results in {problem} for approximately {duration}."
  - "Therefore, both {A} and {B} have merits and drawbacks."
  - "This study uses {metric} to measure {quality}."
  - "Future work could explore the impact of {factor} on {outcome}."

## B. Results reporting

- Bringing in a figure: the figure number and the plotted quantity come first in the sentence, then the condition, then the trend. Example 1: "Figure 1 depicts PSNR versus round-trip time for videos with RPS NACK under varying loss rates" [P25]. Example 2: "Figure 8 shows crossover point versus round-trip time for six distinct videos" [P30].
- Reading a figure, step by step (P25, P29): (1) name the figure and axes; (2) name the clip and its settings ("The video clip for this set of experiments is News with a GOP size of 22" [P25]); (3) state the trend with the figure cited again ("For all loss rates in Figure 1, as round-trip time increases, average PSNR degrades" [P25]); (4) qualify ("However, the degrees of quality degradations are not uniform" [P25]); (5) give the mechanism ("For RPS NACK, each transmission error propagates for a period of one round-trip time" [P25]).
- Crossover numbers (P29): "When round-trip time is increased to 160 ms in Figure 6, the cross-over point is reduced to 0.082" [P29]. The figure is cited before the number, and the number is the object of "reduced to".
- Formats (quote each once):
  - Probability thresholds to three decimals: "when loss probability is less than 0.092" [P29].
  - Spaced units in prose: "with an 80 ms round-trip time" [P29].
  - Unit spelled with a slash: "a frame rate of 25 frames/second (fps)" [P24].
  - Integer settings in prose: "with a GOP size of 22" [P25].
  - Figure ranges: "Figures 5-7" [P29]; unspaced caption units: "RTT= 80ms" (Fig. 5 caption).
  - Citations in square brackets with ranges: "[3- 5]" [P3] (with a stray space).
- Tense, person and hedging in results: present for figures and trends; no first-person "we" anywhere in the paper; "this paper" and "the models" as actors; hedges are mild and attached to inference, not to numbers ("This suggests", "This implies", "This is primarily due to the fact that").
- What is said before and after a number: before, the figure and the condition ("with RPS NACK under varying loss rates"); after, the direction ("is reduced to", "is lowered"), and the interpretation in the next sentence. No confidence language, no test, no interval.
- Number load: the numbers live in the figures; prose carries only the cross-over points (0.092, 0.082, 0.075), RTTs (80, 160, 240, 320, 500 ms), GOP sizes (5, 8, 22), and loss values (0.05). A typical results sentence carries 0-2 numbers; the most number-dense prose sentence is "Furthermore, in Figure 7 with a round-trip time of 500 ms, the cross-over point is further reduced to 0.075" [P29] (4 numbers). Roughly 2-3 numbers per 100 words in Section 3, about 1 per 100 words in the introduction.
- No descriptive statistics (no means, SDs), no effect sizes, no significance tests, and no sample counts in the paper; results are curves and crossover points.

## C. Characteristic words

1. "This suggests that" - the main inference opener, P29, P30, P33 ("This suggests that as round-trip time increases").
2. "This implies that" - a stronger inference, P30 ("This implies that RPS ACK outperforms RPS NACK").
3. "However," - contrast after each trend sentence, P5, P6, P25, P27 ("However, the degrees of quality degradations are not uniform").
4. "whereas" - contrast within a clause, P25, P29, P31, P32 ("whereas RPS ACK always uses older GOBs").
5. "unlike" - contrast with the other mode, P27 ("However, unlike RPS NACK, for RPS ACK ...").
6. "Since" - causal opener, P12, P14, P22 ("Since it takes at least one round-trip time").
7. "Thus" / "Therefore" - consequence, P18, P33 ("Therefore, both RPS NACK and RPS ACK have merits and drawbacks").
8. "Furthermore," - additive step in results, P29 ("Furthermore, in Figure 7 with a round-trip time of 500 ms").
9. "Clearly" - emphasis on a trend, P25 ("Clearly with RPS NACK, video quality under higher packet loss degrades faster").
10. "roughly" - hedge on grouping, P24 ("can be roughly categorized into three groups").
11. "generally" - hedge on scope, P12 ("the models can generally represent any video standard").
12. "approximately" - hedge on a duration, P33 ("for approximately one round-trip time").
13. "primarily" - hedge on cause, P30 ("This is primarily due to the fact that").
14. "due to the fact that" - causal bridge, P27, P30 ("This is due to the fact that with RPS NACK").
15. "regardless of" - generalization, P30 ("regardless of video content").
16. "Note that" - a pointed caveat, P12, P15, P21 ("Note that the first δ GOBs have to be encoded in intra mode").
17. "Similar trends were observed" - pointer to omitted data, P28.
18. "the reader is referred to" - deferral, P13 ("the reader is referred to [15] for more details").
19. "Broadly," - scope opener, P3 ("Broadly, the reference frame can be the previous frame").
20. "for a given round-trip time" - fixed-condition frame used three times, P7, P30 ("For a given round-trip time, the loss rate where RPS NACK performs worse").

## D. Against the reference profiles

- Mean sentence length | matches advisor (rough, about 20-25 words in Sections 2-3) | "Figure 1 depicts PSNR versus round-trip time for videos with RPS NACK under varying loss rates" (15 words); mostly 20+ elsewhere.
- Short sentences (share) | matches advisor (rough, few short sentences) | "This study uses PSNR to measure video quality" [P34] is among the few under 10 words.
- Paragraph | matches advisor (rough, 4-5 sentences in Section 3) | P24, P25, P31 each run 4-6 sentences.
- One-sentence paragraphs | matches advisor (rough) | P9, P10, P11 and display-only paragraphs P19, P20, P23.
- "we" per 1k words | matches neither | zero "we" in the paper; "This paper" and "the models" carry the agency.
- "our" per 1k words | matches advisor (rough, about 4 per 1k) | "to the best of our knowledge", "Our model assumes", "our previous work", "Our experiments use".
- Past-tense verb share | matches advisor | results and conclusion are mostly present; past only in "were observed" [P28] and "were" in a setup clause.
- Present-tense verb share | matches advisor | "Figure 1 depicts", "RPS NACK cannot eliminate", "the video quality degrades".
- Related work tense | matches neither | no related-work section; the intro cites are present or present perfect: "numerous studies have detailed the benefits" [P4].
- Own earlier work | matches neither | "obtained from our previous work [13]" [P21] (first person possessive).
- Hedges per 1k | matches student (low, rough, about 5 per 1k) | "may decrease" [P18], "can generally represent" [P12]; most inference is stated flatly with "suggests".
- Subordinator-initial sentences | matches neither (well above both, rough, about 1 in 5) | "As round-trip times increase, video quality ... degrades" [P5]; "When the encoder uses an older reference GOB" [P14].
- Transition-initial sentences | matches neither (above both, rough, about 1 in 8) | "However," [P5]; "Therefore," [P33]; "Furthermore," [P29]; "Finally," [P31].
- "since" per 1k | matches advisor (about 2-3 per 1k vs 1.04 and 0.15) | "Since errors inside a GOB do not propagate" [P12]; "Since none of the first δ GOBs" [P22].
- "while" per 1k | matches advisor (marginal, about 1 per 1k) | "While video clients can use local concealment" [P2].
- Citation rate per 1k | matches advisor (rough, about 6-7 per 1k) | "[5-7, 11, 12]" [P4], "[8, 9]" [P4], "[15]" [P13].
- Oxford comma share | matches neither (no serial comma seen) | "Container, Silent, Mom-Daughter, Foreman and Mobile" [P28]; "video content and Group of Pictures (GOP) size" [P1].
- Spaced units ("25 ms") per 1k | matches student (rough, about 3-4 per 1k) | "with an 80 ms round-trip time" [P29]; "320 ms" [P31].
- "ms" per 1k / "milliseconds" per 1k | matches student on "ms" (rough, about 3-4 per 1k); "milliseconds" absent | "round-trip time of 500 ms" [P29].
- Decimals per 1k | matches advisor (about 2-3 per 1k vs 3.7 and 5.9) | "0.092", "0.082", "0.075", "0.05" [P29, P31].
- Effect sizes | matches advisor (none reported; the paper reports no statistics at all) | no d, r, or eta-squared anywhere.
- Caption style | matches advisor | "Fig. 5 RPS NACK vs. ACK with RTT= 80ms"; "Table 1. Model Parameters" (noun phrases, no final period).
- Definition before use | matches neither | acronyms glossed inline at first use: "Peak Signal to Noise Ration, PSNR" [P1]; "Group of Pictures (GOP)" [P1].
- Conclusion future work | matches student | "Future work could explore the impact of network capacity constraints" [P34]; "Future work involves analyzing RPS performance further" [P34].
- Roadmap | matches both (same) | "Section 2 describes the analytical models for RPS in detail; Section 3 analyzes the experimental results" [P10].
- Method sentence about the design | matches neither | "This paper derives two analytical models to predict the quality of videos" [P1] (neither "we designed" nor "We assess ... via").
- Nominalizations per 1k | matches advisor (rough; "degradation", "propagation", "exploration" dominate) | "increased packet loss induces more frequent GOB error propagation" [P25].
- Numbers per 100 words | matches advisor (rough, 2-3 in Section 3, about 1 in the introduction) | "0.092" and "80 ms" [P29].

## E. If a writer with the student's habits imitated this paper

1. Would write "we" and "we find" for the analysis; this paper never uses "we" and gives the models or "this paper" as the agent ("This paper derives...", "Analysis shows that..."). Keep the agent as the model or the analysis.
2. Would narrate results in the past tense ("RPS NACK degraded", "the crossover shifted"); this paper narrates results in present tense ("Figure 1 depicts", "video quality degrades quickly") and uses past only for omitted data ("were observed").
3. Would write "as shown in [13]" for their own earlier work; this paper writes "obtained from our previous work [13]", a possessive first-person form, so keep that rather than the passive.
4. Would add Oxford commas to the series; this paper has none ("Container, Silent, Mom-Daughter, Foreman and Mobile"). Drop the serial comma to match.
5. Would give descriptives and effect sizes (M, SD, dz); this paper reports only curves and cross-over points with no means, SDs, or tests. Do not add statistics the paper does not compute.
6. Would hedge with "may" or "might" on each claim (student hedges at 9.6 per 1k); this paper states inferences flatly with "suggests", "implies", "is due to the fact that", and reserves "may" for rare cases.
7. Would write full-sentence captions with a final period ("Figure 5 shows the RPS NACK vs ACK results at 80 ms."); this paper uses short noun-phrase captions with no final period ("Fig. 5 RPS NACK vs. ACK with RTT= 80ms"). Note the paper also mixes "80 ms" in prose with "80ms" in captions; prefer spaced units in prose.
8. Would copy the paper's slips: the sentence "RPS NACK outperforms RPS ACK ... and when loss probability is larger than 0.092, RPS NACK performs better than RPS ACK" [P29] has the wrong mode in the second clause; the caption "400ms" and text "500 ms" disagree for the same figure; "previouslyacknowledged" and "vise" are typos. Do not reproduce these; check each mode and value against the figure.

## F. Register and word choice

- Academic vocabulary (15, with quotes of 12 words or fewer):
  1. ameliorate (for "reduce"): "to ameliorate the effects of packet loss" [P2].
  2. detrimental (for "harmful"): "Lost packets are especially detrimental to streaming video" [P2].
  3. inherently (for "naturally"): "video quality is inherently lowered" [P14].
  4. whereby (for "in which"): "whereby the encoder selects one of several previous frames" [P1].
  5. via (for "through"): "transmitted via a separate network connection" [P13].
  6. partitioned into (for "split into"): "can be partitioned into independent video sub-sequences" [P12].
  7. Furthermore (for "also"): "Furthermore, in Figure 7 with a round-trip time of 500 ms" [P29].
  8. reportedly (for "supposedly"): "the reportedly more accurate Video Quality Metric" [P34].
  9. dominant cause (for "main reason"): "packet loss is the dominant cause of video quality degradation" [P27].
  10. asymptotically steady (for "levels off"): "PSNR increases and becomes asymptotically steady" [P31].
  11. Due to limited space (for "because of space"): "Due to limited space, this paper does not provide" [P13].
  12. Broadly (for "in general"): "Broadly, the reference frame can be the previous frame" [P3].
  13. systematic exploration (for "systematic study"): "no systematic exploration of the impact of video" [P4].
  14. rely on intra coding (for "use intra frames"): "rely on intra coding (the presence of an I block)" [P32].
  15. the reader is referred to (for "see"): "the reader is referred to [15] for more details" [P13].
- Nominal style (8 noun-heavy phrases, verbatim):
  1. "Despite improvements in networking and video display technologies" [P2].
  2. "no systematic exploration of the impact of video" [P4].
  3. "the ability to adequately repair video without video server cooperation" [P2].
  4. "the degrees of quality degradations are not uniform" [P25].
  5. "increased packet loss induces more frequent GOB error propagation" [P25].
  6. "the effectiveness of compression for a GOB" [P18].
  7. "the successful decoding of each subsequent GOB" [P22].
  8. "increasing the error propagation is more harmful to video quality" [P30].
- Plain spots (3):
  1. "network connections still lose data packets" [P2].
  2. "RPS ACK always uses acknowledged GOBs as reference" [P33].
  3. "When the GOP size is small, error propagation can be stopped quickly" [P32].
- Verbs for (a) what the study or authors do (10): derives, analyzes, investigates, examines, compares, assumes, targets, uses, graphs, provides.
  - Typical quotes: "This paper derives two analytical models" [P1]; "Figures 5-7 compare RPS NACK and RPS ACK" [P29]; "Changes in RPS video quality ... are investigated next" [P27]; "The models target H.264 videos" [P12].
- Verbs for (b) what the data show (10): degrades, outperforms, performs better, shows, suggests, implies, demonstrates, depicts, is attributed to, is reduced to.
  - Typical quotes: "For all loss rates in Figure 1, as round-trip time increases, average PSNR degrades" [P25]; "This suggests that as round-trip time increases" [P29]; "This implies that RPS ACK outperforms RPS NACK" [P30]; "The prior analysis demonstrates that RPS video quality for both ACK and NACK is affected" [P27].
- One-sentence fingerprint (5 sentences, verbatim, 25 words or fewer):
  1. "Since errors inside a GOB do not propagate to other GOBs, the video sequence can be partitioned into independent video sub-sequences." [P12]
  2. "This suggests that regardless of video content, increasing the error propagation is more harmful to video quality than increasing reference distance." [P30]
  3. "Thus to maintain a constant frame rate and bit rate, the encoder uses a coarser quantization and overall video quality may decrease." [P18]
  4. "Therefore, both RPS NACK and RPS ACK have merits and drawbacks." [P33]
  5. "Clearly with RPS NACK, video quality under higher packet loss degrades faster versus round-trip time than under lower packet loss." [P25]
