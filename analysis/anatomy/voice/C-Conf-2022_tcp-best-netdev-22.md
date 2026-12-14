# Voice: Fixing TCP Slow Start for Slow Fat Links (C-Conf-2022_tcp-best-netdev-22)
claypool_lab | 2022 | Proceedings of the 0x16 NetDev Conference
## A. Section by section
### Abstract
- Moves in order:
  - design claim: states how slow start is meant to behave.
  - problem 1: Linux default buffers impede slow start on large BDP links.
  - problem 2: even with recommended buffers, plain slow start overshoots.
  - problem 3: HyStart exits early.
  - contribution: proposes adjustments that find a safe exit point.
  - evaluation and hedge: commercial GEO link, preliminary results, outperforming alternatives.
- Sentence shapes: "TCP slow start is designed", "Unfortunately, current default Linux", "However, even with our", "Conversely, TCP HyStart (on", "This paper proposes adjustments", "We evaluate the proposed". Present tense throughout; "This paper" and "We" as actors; 6 sentences of 18-45 words; one parenthesis; no numbers.
- Templates:
  - {Protocol} is designed to {goal}, but {ideal behavior}.
  - Unfortunately, current default {system} {settings} impede {metric} on {condition}.
  - Conversely, {feature}, intended to {goal}, can {fail}, which is especially detrimental to {metric}.
  - We evaluate {proposal} over {real system} and our preliminary results indicate {claim}.
- Quotes: "Unfortunately, current default Linux TCP socket buffer sizes impede slow start bitrates on large bandwidth-delay product (BDP) links." [P1]; "outperforming the measured alternatives" [P1].
### Introduction
- Moves in order:
  - importance claim: satellites matter, with LEO vs GEO numbers and citations [P2].
  - mechanism explanation: slow start, buffers, BDP shortfall with numbers [P3].
  - own earlier fix: buffer recommendation, Figure 1 reading [P4].
  - remaining problem: HyStart premature exit, own earlier work cited [P5-P7].
  - aim and contribution: investigates, proposes BEST, measures [P8].
  - roadmap: one sentence [P9].
- Sentence shapes: "Satellite networks are a", "During slow start, TCP", "Unfortunately, the Linux defaults", "Specifically, to utilized a", "In other words, network", "Our paper investigates the". Present tense, active; actors are "TCP", "Linux", "we", "our paper"; sentences 20-40 words; heavy acronyms (cwnd, wmem, rmem, ssthresh, BDP); numbers in prose for facts, bracket citations.
- Templates:
  - During {phase}, TCP {does X}, so {consequence}.
  - Unfortunately, the {system} defaults for {param} are too small to fully utilize {link}.
  - Specifically, to utilize {link}, {param} need to be {value}, whereas {system} has only {value}.
  - Our paper investigates {topic}. We then propose {thing}, called {Name}.
- Quotes: "Unfortunately, the Linux defaults for sender and receiver buffer sizes are too small to fully utilize GEO satellite links." [P3]; "For the rest of our paper, we assume Linux settings with our recommended defaults." [P4]; "The remainder of this paper is organized as follows" [P9].
### Related Work
- Moves in order:
  - section opener naming two topics [P10].
  - one cited work per paragraph: method then outcome [P11-P14, P16-P18].
  - extension statement closing each subsection [P15, P19].
- Sentence shapes: "Guo et al. [6] proposed", "Arghavani et al. [2] introduced", "Zhang et al. [13] introduced", "Liu et al. [8] show", "They evaluated the performance", "The results showed". Mixed tense: mostly past (proposed, introduced, evaluated, showed), once present ("show", "use"); cited author acts; 20-40 words; numbers from cited work copied exactly.
- Templates:
  - {Author} et al. [n] proposed {approach} where {detail}.
  - {Author} et al. [n] introduced {mechanism} to {goal}.
  - The results showed {outcome}, but {drawback}.
  - Our work extends the above by {difference}.
- Quotes: "Our work extends the above by providing performance analysis over a commercial satellite Internet network." [P19]; "The results of the ns-3 implementation of StopEG in BBR showed lower delay and higher throughput than the original BBR." [P13].
### Methodology and System
- Moves in order:
  - two-testbed overview [P20]; GEO testbed with Figure 2, hardware, radio, gateway, PEP rationale, rates [P21-P26]; LEO delta [P27]; workload [P28].
  - problem demonstration: HyStart on GEO and LEO with Figs 4-8 [P30-P33].
  - BEST design: proposal, packet-pair concept (Fig 9), pseudocode (Fig 10), pilot data (Fig 11), median filter, ssthresh rule [P34-P39].
- Sentence shapes: "Figure 2 shows the", "The client is a", "The server has an", "The terminal communicates through", "During the experiments, the", "BEST uses a variant", "Using this part of". Present tense, active or passive ("is disabled", "are configured"); "we" for design choices; short factual sentences interleaved with 40-word explanations; parentheses for glosses and units.
- Templates:
  - Figure {N} shows the testbed with {link} provided via {device}.
  - The {device} is disabled for all experiments in order to {reason}.
  - As an alternative to {A} and {B}, we propose {algorithm} based on {idea}.
  - Since we only have access to {X}, we use {Y} to {purpose}.
  - If {condition}, it is used with {Y} to set {param}. Otherwise, {action}.
- Quotes: "The maximum data rate provided is about 150 Mb/s with a minimum round-trip time of about 600 ms." [P26]; "BEST uses a variant of packet-pair bandwidth estimation." [P35]; "This estimate coupled with the round-trip time is used to set the slow start exit threshold (ssthresh)." [P38].
### Results
- Moves in order:
  - setup and figure/table introduction in one sentence [P40].
  - per-condition outcome chain (on, off, BEST) [P40].
  - second experiment setup, figure introduction, stepwise reading, BEST dashed lines, verdict [P41].
- Sentence shapes: "We download an 80", "Figure 12 and Table", "When HyStart is on,", "By turning off HyStart,", "BEST has the shortest", "When TCP exits slow", "The object download time". Present tense, active; "we" for actions, "BEST" or "TCP" as subject of findings; sentences 20-40 words; "but" clauses contrast conditions.
- Templates:
  - We {download X} {n} times and compare {conditions}.
  - When {condition}, {metric} is {value}, but {consequence}.
  - By turning off {X}, {metric} is reduced, but with more {Y}.
  - {Name} has the shortest {metric} and about half the {Y} of {baseline}.
- Quotes: "BEST has the shortest download times and about half the packet losses of HyStart." [P40]; "The BEST results are near the optimal exit points for different queue sizes." [P41].
### Discussion and Limitations
- absent; no discussion and no limitations section. The only hedge on scope is "preliminary results" [P1] and the future-work sentences [P45].
### Conclusion and Future Work
- Moves in order:
  - recap of problem and findings [P42]; proposal recap [P43]; headline result [P44]; future work in two sentences [P45].
- Sentence shapes: "LEO and GEO satellite", "However, their high latencies", "Moreover, our experiments show", "Unfortunately, disabling HyStart causes", "Our performance results show", "Future work is to". Present tense; "our experiments" and "our performance results" as actors; 15-30 words; no new numbers except "80 MByte" and "1 MB/s".
- Templates:
  - {Context} are an important part of {X}. However, {property} present challenges for {Y}.
  - To improve {metric}, we propose {algorithm} that uses {mechanism}.
  - Our performance results show {Name} provides {benefit} for {setup}.
  - Future work is to evaluate {X}. Additional future work is to consider {Y}.
- Quotes: "Future work is to evaluate BEST for LEO satellite links as well as a wide range of wired network conditions." [P45]; "Moreover, our experiments show that the default TCP HyStart algorithm exits slow start prematurely" [P42].
## B. Results reporting
- How a figure or table is brought in and read, step by step: (1) name the figure and axes ("depicts ... on the x-axis and ... on the y-axis"); (2) cue the reader ("From the graph," / "As shown in this figure,"); (3) give one number or range; (4) give the mechanism or inference. Examples: "Figure 4 depicts the download time for the the first N bytes on the x-axis and time on the y-axis." [P31]; "Figure 11 depicts the estimated bandwidth for one run, where the estimated bandwidth is seperated into 5 groups based on RTT round" [P37].
- Distinct formats used for statistics and numbers:
  - mean with CI: "the download times (average with 95% confidence interval)" [P40]
  - approximate value: "a high average download time (about 30 seconds)" [P40]
  - threshold count: "more packet retransmissions (more than 8000)" [P40]
  - relative increase: "1 MB downloads take 50% longer with HyStart enabled" [P31]; multiplier: "taking up to 2x longer for HyStart on" [P31]
  - range: "the RTT varies from 20 to 60 ms" [P33]
  - list with respectively: "96.3%, 98.8%, and 99.3% for 10 ms, 50 ms, and 100 ms round-trip times, respectively" [P12]
  - rate with slash unit: "sometimes increasing to 350 Mb/s and sometimes dropping to 200 Mb/s" [P33]
  - fraction word: "about half the packet losses of HyStart" [P40]
- Tense, person, hedging: present for findings ("BEST has the shortest download times"), past for completed pilot runs ("several 30-second downloads ... were performed", "we downloaded an 80 MByte object"). "We" appears in setup sentences ("We download", "we turn HyStart off"), not in findings. Before a number: a cue phrase ("From the graph,", "As shown in this figure,"); after: a causal clause ("since slow start overshoots the desired exit point"). Hedges: "about", "which suggests", "is evident by".
- Number load: values live in figures (never tables except retransmissions in Table 1) and sparse prose; typical results sentence carries 0-2 numbers. Most number-dense prose sentence: "Queue lengths are controlled at the gateway by Active Queue Management (AQM) that randomly drops 25% of incoming packets when the queue is over a half of the limit (i.e., 18 MBytes)." [P25]
## C. Characteristic words
1. "Unfortunately," | "Unfortunately, the Linux defaults for sender and receiver buffer sizes are too small" [P3]
2. "However," | "However, even with our recommended socket buffer sizes in place" [P1]
3. "Moreover," | "Moreover, our experiments show that the default TCP HyStart" [P42]
4. "In other words," | "In other words, network connections between this dashed line can be fully utilized" [P4]
5. "Specifically," | "Specifically, to utilized a 150 Mb/s GEO link" [P3]
6. "especially" | "especially detrimental to utilization on large BDP links" [P1]
7. "too early / too late" | "exits slow start too early and exiting slow start too late" [P42]
8. "premature(ly)" | "causes TCP to prematurely exit slow start" [P7]
9. "depicts" | "Figure 1 depicts the impact of this proposed change." [P4]
10. "From the graph," | "From the graph, 1 MB downloads take 50% longer" [P31]
11. "As shown in this figure," | "As shown in this figure, the RTT varies from 20 to 60 ms" [P33]
12. "about" | "about 11.25 MBytes", "about half the packet losses" [P3, P40]
13. "which" clauses | "which suggests slow start is overshooting the ideal congestion window size" [after P33]
14. "the proposed" / "our proposed" | "our proposed slow start adjustments improve start-up performance" [P1]
15. "Our work extends the above by" | [P15, P19]
16. "in order to" | "in order to assess congestion control performance" [P25]
17. "since" | "since it then takes a long time for the TCP congestion windows to grow" [P30]
18. "whereas" / "while" | "while the narrow part represents a low bandwidth link" [P35]
19. "respectively" | "the number of packet retransmissions, respectively" [P40]
20. "slow, fat links" | "i.e., slow, fat links such as for satellite networks" [P3]
## D. Against the reference profiles
- Mean sentence length | matches advisor | long, explanatory sentences of 20-45 words, e.g. P3 and P37 (rough impression, not counted)
- Short sentences (share) | matches advisor | few under 8 words ("BEST uses a variant of packet-pair bandwidth estimation." is 8); rough share under 10%
- One-sentence paragraphs | matches advisor | [P26], [P38], [P44] and [P10] are single sentences, about 5 of 45 paragraphs
- "we" per 1k words | matches neither | about 17 "we" in roughly 2,900 words, about 6 per 1k, above both profiles (rough count)
- "our" per 1k words | matches advisor | "our work", "our paper", "our testbed", "our client"; about 8 per 1k, rough
- Past-tense verb share | matches advisor | mostly present ("BEST has", "TCP exits"); past only in related work and pilots
- Related work tense | matches neither | mixed: "proposed", "introduced", "showed" (past) with "show", "use" (present) for Liu [8]
- Own earlier work | matches neither | first person: "our earlier work demonstrated" [P7]; "we recommended ... [11]" [P4]
- Subordinator-initial sentences | matches advisor | "Since packets lost...", "When the sender buffer...", "Upon packet loss", "When HyStart is on"; about 8-10%
- Transition-initial sentences | matches advisor | Unfortunately, However, Conversely, Specifically, Moreover, Otherwise; about 10% (rough)
- "since" per 1k | matches advisor | about 4 uses in 2,900 words (P5, P30, P35, P40), about 1.4 per 1k
- "while" per 1k | matches advisor | "while" appears about 4 times (P1, P4, P35), roughly 1.4 per 1k
- Citation rate per 1k | matches advisor | about 17 bracket citations in about 2,900 words, about 6 per 1k
- Oxford comma share | matches advisor | mixed: "Cubic, BBR, PCC, and Hybla" yes, "reflector and feed" no, "QPSK and BPSK" no; roughly 60%
- Spaced units | matches student | "600 ms", "150 Mb/s", "10 Gb/s", "32 GB RAM"; two unspaced slips ("20-40ms", "1.30GHz")
- "ms" vs "milliseconds" | matches student | "ms" only, "milliseconds" absent
- Decimals per 1k | matches advisor | about 11 decimal numbers in 2,900 words, about 4 per 1k, mostly hardware and cited values
- Headline N | matches neither | no participants; headline is "an 80 MByte object" and "10 times"
- Person noun | matches neither | no person noun; "the client", "the sender", "TCP" act
- Descriptives | matches neither | "average with 95% confidence interval", no SD or M=
- Effect sizes | matches advisor | none, and no test statistics
- Caption style | matches advisor | fragments, no final period in 12 of 13 captions; Fig 1 has a period
- Definition before use | matches student | acronyms and axes defined inside the same paragraph as the figure (e.g. [P4], [P35])
- Conclusion future work | matches advisor | "Future work is to ... Additional future work is to ..."
- Roadmap | matches advisor | one sentence, colon plus comma-joined, not semicolon
- Method sentence about the design | matches advisor | "We used two testbeds to evaluate network performance of TCP slow start"; "We evaluate the proposed slow start algorithm"
- Numbers per 100 words | matches advisor | rough estimate 3 per 100 words
## E. If a writer with the student's habits imitated this paper
1. They would write a formal participant sentence and a "Thirty-one participants" headline; this paper has none and its headline is "an 80 MByte object 10 times".
2. They would report dz or Cohen's d with Bonferroni; this paper reports only mean with 95% CI and counts.
3. They would use many short sentences and "players"; this paper uses long compound sentences and "TCP", "the client", "the sender".
4. They would write related work in past tense about findings; this paper mixes past and present and ends each subsection with "Our work extends the above by ...".
5. They would use "since" rarely and subordinator openers sparingly; this paper opens many sentences with "Since", "When", "Upon", "As".
6. They would add a Discussion and a Limitations section; this paper has neither and ends with a four-paragraph Conclusion.
7. They would use semicolons in a roadmap and Oxford commas everywhere; this paper uses a colon and mixes Oxford and non-Oxford lists.
8. They would give caption sentences with a final period and results in Table form; this paper uses unpunctuated fragments and keeps numbers in prose and figures.
## F. Register and word choice
- Academic vocabulary:
  - impede | "buffer sizes impede slow start bitrates" [P1]
  - detrimental | "especially detrimental to utilization on large BDP links" [P1]
  - degrade | "degrade the performance of the network" [P3]
  - encompass | "to more than encompass GEO and 5G links" [P4]
  - exacerbated | "is exacerbated for small bottleneck queue capacities" [P42]
  - prematurely | "exits slow start prematurely" [P42]
  - substantial | "more substantial improvements for smaller bottleneck queue sizes" [P44]
  - utilize | "too small to fully utilize GEO satellite links" [P3]
  - correspondingly | "which correspondingly has much higher delays" [P2]
  - coupled with | "This estimate coupled with the round-trip time" [P38]
  - independent of | "independent of the PEP implementation" [P25]
  - in proportion to | "ramp up bitrates in proportion to round-trip times" [P42]
  - outperforming | "outperforming the measured alternatives" [P1]
  - accordingly | "sets the ssthresh accordingly" [P8]
  - illustrates | "illustrates the challenges in exiting slow start" [P33]
- Nominal style (verbatim):
  - "premature exit of slow start" [P8]
  - "bandwidth estimation" [P35]
  - "implementation efficiency" [P45]
  - "performance analysis" [P19]
  - "the lack of correlation in RTT and throughput" [P33]
  - "scheduling of the Ack packets" [P37]
  - "underutilization" [P42]
  - "Active Queue Management" [P25]
- Plain spots:
  - "From the graph, 1 MB downloads take 50% longer with HyStart enabled." [P31]
  - "Otherwise, the array is cleared for the next RTT round." [P39]
  - "In other words, network connections between this dashed line can be fully utilized" [P4]
- Verbs:
  - (a) what the study or authors do: propose, evaluate, measure, investigate, compare, download, use, estimate, recommend, repeat. Typical: "We download an 80 MByte object 10 times using our testbed" [P40]; "we propose a new algorithm based on bandwidth estimation" [P34].
  - (b) what the data show: show, depict, indicate, take, increase, decrease, vary, suggest, result in, illustrate. Typical: "Figure 5 shows the average throughput and RTT for these tests." [P32]; "From the graph, 1 MB downloads take 50% longer" [P31].
- One-sentence fingerprint:
  - "Unfortunately, the Linux defaults for sender and receiver buffer sizes are too small to fully utilize GEO satellite links." [P3]
  - "Our work extends the above by providing performance analysis over a commercial satellite Internet network." [P19]
  - "From the graph, 1 MB downloads take 50% longer with HyStart enabled." [P31]
  - "BEST has the shortest download times and about half the packet losses of HyStart." [P40]
  - "Future work is to evaluate BEST for LEO satellite links as well as a wide range of wired network conditions." [P45]
