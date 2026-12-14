# Voice: Rate-Based Active Queue Management with Priority Classes for Better Video Transmission (C-Conf-2002_rb-rio)
claypool_lab | 2002 | Proceedings of the Seventh IEEE Symposium on Computers and Communications (ISCC)
Counts are rough (about 100 sentences, 35 paragraphs, eyeballed). Some paragraph breaks are PDF column splits.

## A. Section by section
### Abstract
- Moves: problem, frame loss from fragmentation and dependencies [P1]; proposal, lightweight priority queue management in routers [P1]; evaluation, Rb-RED with three classes measured against Drop-Tail and RED, then a gain claim [P1]
- Sentence shapes: 5 declarative sentences of about 25-30 words. Openers are the topic noun, then "We propose...", then a passive. Serial lists use ", and" before the last item.
- Templates: "{Problem} on {setting} often suffers from {metric} due to {cause}." (12 words); "Extensive simulation shows that our approach improves {metric} over {baseline}." (11 words)
- Quotes: "Video streaming on the Internet often suffers from high frame loss rates" [P1]; "We propose adding lightweight, priority-based queue management to Internet routers" [P1]

### Introduction
- Moves: context, multimedia on the Internet with its own requirements [P2]; contrast, streaming tolerates loss so it avoids TCP [P2]; gap, video loses more frames than audio because of frame size and dependencies [P3-P4]; problem, routers ignore dependencies, compression trades loss for frame size [P5]; related service and AQM work in present tense, DiffServ and Rb-RED [P6-P8]; contribution and roadmap in one sentence [P7, P9]
- Sentence shapes: long (about 25 words), about 4 sentences per paragraph. Openers: "Therefore," (P2, P12), "Moreover," (P4), "Thus," (P4), "However," (P3, P5). "We" appears only in contribution sentences (P7, P9). Cited work is the subject in present tense.
- Templates: "{Applications} have {requirements} that are different than {traditional applications}, such as {examples}." (16 words); "{Cause} will result in consecutive {effect} as seen by the user, which we call {term}." (16 words); "[{ref}] illustrates an example use of {technique} in {application}." (10 words)
- Quotes: "Therefore, streaming media applications tend not to use TCP" [P2]; "The loss of a primary frame will result in consecutive frame losses" [P4]; "In this paper, we propose IP router support for video streaming" [P7]

### Related work
- Absent as a section; folded into P6-P8 with the prior AQM described in present tense.
- Template: "[{ref}] also proposes, but does not thoroughly evaluate, support for {feature}." (13 words)

### Methodology or system (Section 2 Rate-Based RIO; Section 3 Simulation)
- Moves: design statement, Rb-RIO as an extension with three classes [P10]; rationale, rate-based control "may better manage congestion" [P10]; mechanism, per-class EAR compared to SR, rule cited to the figure [P11]; priority rationale with an MPEG frame example [P12]; simulation setup, three sets of runs, parameter choices [P16]; workload, MPEG generators and unresponsive flows [P17-P20]
- Sentence shapes: design is present and often passive ("is calculated", "is applied"). Simulation shifts to past for runs ("We ran 3 sets of simulations") and present for settings. Parentheses gloss symbols ("(EAR/SR)", "(AP)").
- Templates: "{Mechanism} maintains the {quantity}, which is a {definition}, for each {unit}." (14 words); "We ran {n} sets of simulations to measure {metric} of {mechanism}." (12 words); "{Parameter} is chosen from [{ref}], except for {parameter} that is set to {value} instead of {value}." (16 words)
- Quotes: "Rb-RIO maintains the EAR, which is a weighted-average of the incoming packet rate, for each class." [P11]; "We assign TCP packets to class3 and class2 in a 7:3 ratio based on a likely policy" [P16]; "These frame sizes are the mean frame size of each type obtained while playing an 1.1 Mbps MPEG-1 news clip." [P19]

### Results and analysis (Section 4; 4.1 TCP, 4.2 MPEG, 4.3 mixed)
- Moves: orientation, "In this section, we compare..." [P21]; queue statistics read against thresholds, then a hedged interpretation [P22-P23]; TCP verdict, "comparable with well-configured RED" [P24]; MPEG fairness by period, Jain's index [P25]; mechanism, fragmentation and dependency compounding [P26]; frame counts, decodable versus received [P27]; visual evidence, Figure 7 [P29]; unresponsive flows, bandwidth and goodput as percentages [P30]; mixed traffic with an in-line limitation [P31-P32]; policy note on the 7:3 mapping [P33]
- Sentence shapes: past for measured outcomes ("Rb-RIO used only 68%..."); present for figures ("Figure 6 shows..."). The mechanism or a queue is the active subject ("Rb-RIO provided significant benefit..."). Sentences run 25-35 words with parenthetical raw counts.
- Templates: "Figure {n} shows the {metric} of {system} for {periods}." (10 words); "{Baseline} used only {percent} of the {resource} used by {reference} ({value} vs. {value} {unit})." (16 words); "{Effect} is even more dramatic for {condition} as depicted in Table {n}." (12 words)
- Quotes: "Rb-RIO used only 68% of the bandwidth used by Drop-Tail for the 20 unresponsive MPEG video flows" [P30]; "In Figure 7, the top 3 lines depict the sequence of successfully decoded frames" [P29]; "An interesting observation is that the RED queue oscillates periodically" [P23]

### Discussion
- Absent as a section; interpretation sits in results ("This indicates that video" [P27]; "this could be evidence suggesting an advantage" [P23]) and the policy paragraph [P33].

### Limitations
- Absent as a section; limits are in-line sentences: "This test is not a complete evaluation of feasibility of using Rb-RIO" [P31]; "Although further investigation is required, this could be evidence suggesting" [P23].

### Conclusion and future work
- Moves: restatement in present perfect, "In this paper, we have presented Rb-RIO" [P34]; findings, "We find that..." [P34]; broader claim, future work as "Future work includes..." then "Other future work may compare..." [P35]
- Sentence shapes: findings present; future work present with "includes" and "may compare".
- Templates: "Future work includes applying {mechanism} to improve the performance of {traffic type}." (13 words); "Other future work may compare the performance of {A} under {mechanism} to that of {B}." (16 words)
- Quotes: "We find that Rb-RIO can dramatically improve MPEG video frame loss as perceived by the user" [P34]; "Other future work may compare the performance of multimedia and TCP flows" [P35]

## B. Results reporting
- How a figure is read, step by step: (1) a sentence names the figure and its plotted quantities, "Figure 5 shows the congested link utilization, network packet drop rate and the system fairness of Drop-Tail, RED and Rb-RIO" (caption text); (2) the metric is defined inline with its range, "where 0 indicates the greatest unfairness and 1 indicates the greatest fairness" (caption text); (3) the reading goes period by period with graded comparatives ("comparable", "slightly better than", "much more unfair"); (4) a figure pointer, "In Figure 7, the top 3 lines depict the sequence of successfully decoded frames" [P29]; (5) a hedged interpretation, "this could be evidence suggesting an advantage" [P23]
- Formats (each once): whole-number percentage, "about 27% of the frames received were not decodable" [P27]; raw counts in parentheses, "(10369 vs. 7620 frames)" [P27]; Mbps with raw value first, "(14.272 vs. 9.696 Mbps)" [P30]; ratio for a mapping, "a 7:3 ratio" [P16]; en-dash time range, "during 10-20 seconds" [P25]; normalized index, "gives a normalized number between 0 and 1" (caption text); threshold in parentheses, "the maximum threshold (60)" [P22]; significance by adjective with no test, "was significantly worse than that of Drop-Tail" [P27]
- Tense, person, hedging: past for what the runs produced, present for what a figure shows; "we" only in setup and transitions. Before a number the paper names the period or condition, after it the consequence in one clause. Hedges sit on interpretation ("could be evidence", "may better"), not on the numbers.
- Number load: values live in prose, with Tables 1-2 and Figures 4-8 cited for detail. A typical results sentence has 2-3 numbers. Most number-dense prose sentence, P27: "Moreover, the application layer throughput and goodput of RED (10369 vs. 7706 frames for throughput and 7620 vs 5054 frames for goodput) was significantly worse than that of Drop-Tail," with 4 numbers.

## C. Characteristic words
1. "Therefore," (P2): "Therefore, streaming media applications tend not to use TCP"
2. "Moreover," (P4): "Moreover, video streams have inter-frame dependencies"
3. "Thus," (P4): "Thus, all incoming packets that belong to a lower priority class are dropped"
4. "Furthermore," (P10, P26): "Furthermore, most P- and I-frames are fragmented by the router"
5. "However," (P3): "However, video streaming quality is typically of much lower quality"
6. "Similarly," (P27, P29): "Similarly, with RED, about 34% of the frames received were not decodable"
7. "In contrast," (P32): "In contrast, Rb-RIO was able to best protect the responsive flows"
8. "since" as causal "because" (P2, P5, P16, P26, P27): "since it provides fully reliable data transmission"
9. "while" as contrast or concurrence (P23, P27, P29, P34): "while Drop-Tail delivered the largest number of video frames"
10. "Although" as concession (P6, P15, P23): "Although no agreement has been made yet on the requirements"
11. "may" as hedge (P10): "may better manage congestion over RED-like AQMs"
12. "could" as hedge (P23, P33): "this could be evidence suggesting an advantage"
13. "believe" as hedge (P10, P13, P35): "We believe that rate-based AQMs"
14. "suggests" for own data (P24): "our result suggests that Rb-RIO has performance comparable"
15. "far" as intensifier (P29, P30, P32): "producing far smoother video streams"
16. "dramatically" (P9, P12, P30, P34): "can drastically reduce user-perceived frame loss"
17. "significantly" with no test (P25, P27): "fairness degrade significantly as all the unresponsive flows"
18. "reasonably" as soft positive (P25): "reasonably fair allocation of outgoing bandwidth"
19. "An interesting observation is that" (P23): opener for an unexpected result
20. "i.e.," as inline restatement (P20): "i.e., we replace the 20 responsive MPEG-1 flows"

## D. Against the reference profiles
- Mean sentence length | matches advisor | about 25 words, few short sentences (rough)
- Short sentences (share) | matches advisor | about 5 of ~100 sentences under 12 words (rough)
- Paragraph | matches neither | many paragraphs run 100-190 words and 4-7 sentences (P12, P26)
- "we" per 1k words | matches neither | about 25-30 "we" in about 3,000 words, above both
- "our" per 1k words | matches neither | about 8 "our" in about 3,000 words, below both; "Our results show that" [P9]
- Past-tense verb share | matches student | past dominates simulation and results ("we ran", "Drop-Tail delivered") (rough)
- Present-tense verb share | matches advisor | present dominates abstract, introduction, design, conclusion
- Related work tense | matches advisor | "[11] illustrates an example use"; "[7] also proposes"
- Own earlier work | matches student | passive or third person: "MPEG APP (described in [4] in detail)"
- Hedges per 1k | matches advisor | about 10-12 per 1k (may, could, believe, suggests) (rough)
- Subordinator-initial sentences | matches advisor | "Since the successful decoding of P- and B-frames depends upon..." [P26]
- Transition-initial sentences | matches advisor | "Therefore," "Moreover," "Thus," "Furthermore," "Similarly," open many sentences
- "since" per 1k | matches advisor | about 2 per 1k, causal, above advisor value (rough)
- "while" per 1k | matches student | about 2.5 per 1k (rough)
- Citation rate per 1k | matches neither | about 30 citations in about 3,000 words, about 10 per 1k (rough)
- Oxford comma share | matches neither | mixed: "system fairness, application layer throughput and goodput, and video stream quality" versus "Drop-Tail, RED and Rb-RIO"
- Effect sizes | matches advisor | none reported
- Caption style | matches student | fragments with final period: "Figure 4. Queue Statistics of RED (top) and Rb-RIO (bottom) with TCP Flows."; some without: "Figure 2. Rb-RIO Algorithm from [7]"
- Definition before use | matches student | inline in the paragraph or caption: "TEAR (Total EAR) is the sum of all class' EAR" [P11]
- Conclusion future work | matches advisor | "Other future work may compare..." [P35]
- Roadmap | matches neither | one long sentence, no semicolon: "The rest of paper describes the design of Rb-RIO..." [P9]
- Method sentence about the design | matches student | verb pair: "We implement Rb-RIO in NS (version 2) and evaluated it with..." [P9]
- Person noun | matches neither | flows and the router are the actors; the human side is "the user" (about 6 times), not "users" or "players"

## E. If a writer with the student's habits imitated this paper
1. Would keep "we" as the subject of every results sentence. This paper hands results to the mechanism: "Rb-RIO provided significant benefit to the video application."
2. Would open results with "We found" and skip the figure. This paper names the figure, then the metric and period: "Figure 6 shows the average per-flow throughput ... during 10-20 seconds."
3. Would cite once at sentence end. This paper makes citations grammatical subjects in related work ("[11] illustrates...", "[7] also proposes...") at about 10 per 1k words.
4. Would hedge with one "may" and stop. This paper hedges the interpretation in a specific clause ("Although further investigation is required, this could be evidence suggesting...") and states the number plainly.
5. Would give a percentage alone. This paper adds the raw count in parentheses: "(14.272 vs. 9.696 Mbps)".
6. Would write "significantly" for any gap. This paper grades smaller gaps ("slightly", "comparable", "much more unfair") and uses "significantly" with no test.
7. Would move a limitation into its own section. This paper states it inside results ("This test is not a complete evaluation of feasibility...") and continues.
8. Would write short 2-3 sentence paragraphs. This paper's paragraphs run 100-190 words, and its roadmap is one long sentence, not semicolon-joined.

## F. Register and word choice
- Academic vocabulary (formal, where a plainer word exists): "exacerbate" for "make worse": "further exacerbating the problem" [P26]; "inherent" for "built in": "dependencies inherent in video compression schemes" [P3]; "illustrates" for "shows": "[11] illustrates an example use" [P6]; "thoroughly" for "fully": "does not thoroughly evaluate" [P8]; "probabilistically" for "randomly": "probabilistically drops packets" [P8]; "compounded" for "add up": "can be compounded when decoded" [P26]; "exhibit" for "show": "we exhibit an in depth analysis" [P21]; "depicts" for "shows": "the top 3 lines depict the sequence" [P29]; "oscillates" for "swings": "the RED queue oscillates periodically" [P23]; "comparably" for "about as": "were comparably poor" [P29]; "dominant" for "main": "the typical dominant traffic in Internet routers" [P16]; "feasibility" for "whether it works": "to test the feasibility of using it" [P20]; "aggressiveness" for "how hard it pushes": "the aggressiveness parameter" [P16]; "degrade" for "get worse": "fairness degrade significantly" [P25]; "outperform" for "beat": "configured to outperform Drop-Tail and RED" [P34]
- Nominal style (verbatim): "fragmentation of large frames" [P1]; "congestion notification decisions" [P10]; "fewer configuration parameters" [P10]; "fair allocation of outgoing bandwidth" [P25]; "the uniform packet drop distribution" [P27]; "fairness among flows" [P13]; "system fairness" [P1]; "a lower bound on fairness determined by priority class packet ratios" [P13]
- Plain spots: "producing far smoother video streams" [P29]; "Drop-Tail and RED provided more broken video streams" [P29]; "An interesting observation is that the RED queue oscillates periodically" [P23]
- Verbs: (a) study or authors: propose, extend, implement, evaluate, test, measure, compare, replace, set, verify; (b) data: show, indicate, provide, depict, suggest, degrade, deliver, protect. Most typical: propose, "We propose adding lightweight, priority-based queue management" [P1]; extend, "We extend Rb-RED to support 3 priority classes" [P9]; show, "Our results show that rate-based AQM" [P9]; indicate, "This indicates that video" [P27]
- One-sentence fingerprint (verbatim):
  1. "An interesting observation is that the RED queue oscillates periodically while the rate-based mechanism does not" [P23]
  2. "Dropping all lower priority class packets before starting to drop the next priority class packets is a desired feature" [P12]
  3. "Rb-RIO provided significant benefit to the video application by producing far smoother video streams" [P29]
  4. "The benefits of using Rb-RIO is even more dramatic for the unresponsive video streams as depicted in Table 2." [P30]
  5. "Moreover, video streams have inter-frame dependencies since typical video compression makes use of temporal" [P4]
