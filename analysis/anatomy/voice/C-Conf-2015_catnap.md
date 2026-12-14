# Voice: Treatment-Based Traffic Classification for Residential Wireless Networks (C-Conf-2015_catnap)
claypool_lab | 2015 | ICNC (International Conference on Computing, Networking and Communications)
## A. Section by section
### Abstract
- Moves in order: trend+problem: broadband grows, users see degradation; presents: names CATNAP; classification: three dimensions; treatment: rate limit, delay, drop; evaluation: NS-2 vs DropTail and SPQ; result: better QoS.
- Sentence shapes: "As broadband connection capacities...", "This paper presents Classification...", "Then, based on the classification...", "CATNAP is implemented in...", "Analysis of the results show...". Present tense, active with system as subject, one passive for the evaluation; 6 sentences, about 20-30 words each; one parenthetical acronym; no numbers.
- Templates: "As {trend}, {users} can experience {problem} when {condition}."; "This paper presents {Name}, a {descriptor} for {device} that {does X}."; "{Name} is implemented in {tool} and evaluated against {A} and {B} under {conditions}."
- Quotes: "This paper presents Classification and Treatment iN an AP (CATNAP), a plug-and-play solution for an AP" [P1]; "Analysis of the results show CATNAP provides better QoS support for VoIP, games and streaming video applications." [P1]
### Introduction
- Moves in order: context: AP and rates; problem: no traffic differentiation; gap: port, payload, statistics methods fail; this paper: CATNAP; roadmap.
- Sentence shapes: "The wireless access point (AP)...", "Wireless APs typically do not...", "Having studied various QoS mechanisms...", "Recent studies demonstrate that...", "Since APs have limited ability...", "This paper presents a...". Present tense for facts, present-perfect for researchers; citations in IEEE brackets; long sentences (30-50 words) with "e.g." parentheticals; "While ..., they ..." concessive structure.
- Templates: "While {method} {does X} [n], they are {flaw}."; "By treating {X} equally, {Y} cause {harm}."; "{Recent studies} demonstrate that {claim} [n], [n]."; "The paper is organized as follows: Section II describes {A}; Section III discusses {B}; ... and Section V summarizes our conclusions."
- Quotes: "Wireless APs typically do not differentiate traffic." [P3]; "Since APs have limited ability to detect the application types running over their networks, they cannot easily shape traffic" [P4]
### Related work
- absent as a section; prior work sits in Introduction [P3-P4] in present tense ("Recent studies demonstrate", "statistics-based classification methods use machine learning").
- Quotes: "Recent studies demonstrate that port-based traffic identification is error-prone [13], [15]" [P4]
### System (Section II Treatment-Based Classification)
- Moves in order: overview of two components; dimension by dimension rule; algorithm with equation; treatments; worked SSH example narrated by time.
- Sentence shapes: "CATNAP consists of two...", "CATNAP classifies TCP flows...", "CATNAP uses as an...", "After classifying a flow, CATNAP maps...", "Through 40 seconds of small packets, CATNAP classifies...". Present tense, active, system as subject (about 40% of sentences begin "CATNAP"); fronted "As/Since" clauses give reasons; "(e.g., ...)" for examples; equations with "where" clauses.
- Templates: "{System} classifies {X} as {A} and {Y} as {B}."; "Since {apps} are sensitive to {X}, {System} {does Y}."; "When {state}, {System} {does A} and when {other}, {System} {does B}."; "{System} only {does X} on {class} that {property}."
- Quotes: "CATNAP consists of two major components: the classifier and the treater." [P7]; "CATNAP “tames” greedy TCP applications by reducing the advertised window in TCP ACK packets" [P9]; "The CATNAP treater pushes interactive flows to the head of the transmit queue" [P17]
### Methodology (Section III Experiments)
- Moves in order: what was implemented and scope cut; baselines; topology; wired side; flow timing; one paragraph per application with traffic model and metric.
- Sentence shapes: "We implemented CATNAP in...", "The simulation experiments evaluate...", "In our simulated topology...", "The wireless AP connects to...", "Using a traffic generator simulating...". Present tense (simulation described in present), "we" once, "our" twice; long parameter lists in one sentence; numbers dense (5-8 per sentence).
- Templates: "We implemented {System} in {tool} [n] and evaluated it over {range}."; "Using {generator} based on {model}, the experiments simulate {traffic} ..."; "The quality metric for the {app} session is the {metric} [n]."; "{Event} starts at the {n}th second and ends at the {m}th second."
- Quotes: "Due to space limitations, this paper presents partial results using VoIP, network games, streaming video, Web and FTP applications" [P21]; "The analysis covers from the 15th second to the 105th second to measure performance during steady-state." [P25]
### Results (Section IV)
- Moves in order: setup recap and caveats; per-application comparison anchored to a figure; (tables summary in caption block).
- Sentence shapes: "This section presents results...", "The experiment shown in Figure...", "In this case, DropTail yields...", "DropTail has noticeably larger...", "CATNAP produces performance similar...". Present tense; active; AP names as subject; no numbers in prose; comparative verbs; "in all cases" scope.
- Templates: "In this case, {baseline} yields {poor X} compared to {A} and {B} when {condition}."; "{System} produces performance similar to {A} in {conditions} and yields the best {metric} in {condition}."; "The {app} quality degrades severely under {conditions} in all cases, however {System} is able to {...}."
- Quotes: "DropTail has noticeably larger response times than SPQ or CATNAP in all cases." [P32]; "The game quality degrades severely under mixed and long latencies in all cases" [P31]
### Discussion
- absent; interpretation is folded into results sentences and into the table paragraph.
### Limitations
- absent as a section; only scope disclaimers: "Although not described here due to lack of space" [P19]; "Due to space constraints, this paper reports only on experiments" [P24].
### Conclusion and future work
- Moves in order: restate system and design target; summarize findings vs baselines; one-sentence future work.
- Sentence shapes: "This paper introduces...", "Designed for low-end devices...", "Extensive simulation experiments of...", "In all experiment cases...", "Future work could include...". Present tense; "this paper" as actor; no numbers; closing future-work sentence ends with a tool name.
- Templates: "This paper introduces {System} as a mechanism designed to {X}."; "In all experiment cases, {System} provides better performance than {A} and similar performance to {B}."; "Future work could include {implementation} in {real setting}, perhaps using {tool}."
- Quotes: "CATNAP consumes a small amount of resources and requires no manual user configuration." [P33]; "Future work could include implementation and evaluation of CATNAP in an actual AP" [P35]
## B. Results reporting
- Figure or table intro, step by step: (1) name the figure and what it graphs, (2) say what the axes or clusters are, (3) give the baseline's behavior, (4) say what CATNAP does relative to it. Example 1: "Figure 9 graphs cumulative throughput for two simultaneous FTP flows on the y-axis." [captions]. Example 2: "The experiment shown in Figure 11 replaces the VoIP flow from Figure 10 with a network game flow." [P31]
- Statistics and number formats (each once): "α = 0.6 for non-interactive regions and α = 0.05 for interactive regions" [P12]; "10th percentile of the G-Model Mean Opinion Score (MOS) value [18]" [P26]; "average payload size of 69.5 bytes, excluding headers, every 50 ms" [P26]; "D1 = 5m and D2 = 5m" [P23]; "Differences greater than 10% are shown in bold." [captions]; "time 40-65 seconds" [P19]; "(Massachusetts, New Jersey and Maryland)" for lists [P2].
- Tense, person, hedging: present tense, third person ("CATNAP provides"), no "we"; hedges are adverbs and comparatives ("slightly better", "noticeably larger", "particularly high benefits"), while the table paragraph asserts "always provides better performance"; before a result comes the condition ("under mixed latencies"), after it comes a comparison with the baseline.
- Number load: values live in figures and two tables; results prose carries 0 numbers per sentence. Most number-dense prose sentence (setup): "The wireless AP connects to the gateway via a 100 Mbps duplex Ethernet link with 1 ms latency" [P24]. Also "The Group of Pictures (GoP) consists of 16 frames with three B-frames between each pair of I/P frames." [P28]
## C. Characteristic words
1. "typically" - "Wireless APs typically do not differentiate traffic." [P3]
2. "e.g." - "(e.g., FTP)" [P9]
3. "Since" (fronted reason) - "Since interactive applications ... are sensitive to network delay" [P8]
4. "As" (fronted reason) - "As dropping a packet triggers a TCP retransmission" [P10]
5. "While" (concessive) - "While statistics-based classification methods use machine learning" [P4]
6. "Due to space limitations/constraints" - [P21], [P24]
7. "in all cases" - "larger response times than SPQ or CATNAP in all cases" [P32]
8. "various" - "under various network and traffic conditions" [P5]
9. "automatically" - "automatically classifies and treats flows" [P1]
10. "better QoS" - "better QoS support for multimedia applications" [P5]
11. "tend to / usually / generally" - "Interactive applications tend to transmit data in smaller packets" [P11]
12. "however" (mid-sentence) - "in all cases, however CATNAP is able to provide better QoS" [P31]
13. "Note" - "Note SPQ always gives priority to flow 1" [P30]
14. "always" - "CATNAP always classifies the SSH flow as response-based" [P18]
15. "mimic" - "To mimic typical APs in homes" [P23]
16. "induce" - "to induce congestion into the simulation experiments" [P24]
17. "mitigating" - "mitigating the effects of wireless media" [P5]
18. "(see [n] for details)" - [P12]
19. "respectively" - "TCP-based video flows, respectively" [P24]
20. "dramatically" - "increases Web response times dramatically" [P32]
## D. Against the reference profiles
- Person noun | matches advisor | "residential network users", "users" in abstract; "applications" and "flows" dominate; no "players"
- "we" per 1k | matches neither (very low) | one "We implemented" in about 1,800 words
- "our" per 1k | matches neither | "In our simulated topology", "Our experiments set" (2 uses)
- Related work tense | matches advisor | "Recent studies demonstrate", "methods use machine learning"
- Own earlier work | matches advisor | third person: "mitigating the effects of wireless media [4]"
- Roadmap | matches advisor and student | one sentence, semicolon-joined [P6]
- Headline N | no evidence | simulation only
- Descriptives | matches neither | no M or SD reported
- Effect sizes | matches advisor | none
- Caption style | matches advisor | "Typical Residential Wireless Network" noun phrase, no final period
- Definition before use | matches advisor | metric defined in method paragraphs before results [P26]
- Conclusion future work | matches student | "Future work could include implementation..." [P35]
- Method sentence about the design | matches advisor | "We implemented CATNAP ... and evaluated it" [P21]
- Spaced units | matches student | "54 Mbps", "50 ms", "100 milliseconds (ms)" mixing ms and milliseconds
- Transition-initial sentences | matches neither (low) | "Conversely," once, "Then," once in abstract
- Subordinator-initial sentences | matches advisor | "Since...", "As...", "While...", "Having..." open several sentences in P4, P7, P8, P10
- "since" per 1k | matches advisor | about 3 of about 1,800 words (above 1.04)
- Citation rate per 1k | matches advisor | about 25 citations in 1,800 words (above 6.2)
- Past tense verb share | matches advisor | present tense dominates in nearly all paragraphs
- One-sentence paragraphs | matches advisor | P6, P35 and others (several)
## E. If a writer with the student's habits imitated this paper
1. Would write "we" and "our" often; this paper lets "CATNAP" be the subject.
2. Would report means, SDs and tests; this paper offers percent-difference tables and visual comparisons only.
3. Would write past-tense related work ("found", "showed"); this paper uses present ("Recent studies demonstrate").
4. Would add a standalone related work section; this paper critiques prior art inside the introduction.
5. Would use fragment captions with a final period; this paper uses title-case noun phrases without a period.
6. Would use "players" or "participants"; this paper uses "users", "applications" and "flows".
7. Would put numbers into results sentences; this paper leaves them in figures and tables.
8. Would include an explicit limitations paragraph; this paper has only "Due to space limitations" disclaimers.
## F. Register and word choice
- Academic vocabulary (formal where plainer word exists):
  - "hampered" - "real attainable AP throughputs are hampered by the shared medium" [P2]
  - "differentiate" - "APs typically do not differentiate traffic" [P3]
  - "mitigating" - "mitigating the effects of wireless media" [P5]
  - "ineffectiveness" - "ineffectiveness for encrypted packet payloads" [P4]
  - "impractical" - "make this approach impractical for real-time classification" [P4]
  - "nominal" - "nominal link rates" [P2]
  - "apriori" - "only effective with apriori knowledge and configuration" [P34]
  - "induce" - "to induce congestion" [P24]
  - "tolerate" - "can tolerate being delayed" [P8]
  - "yields" - "yields the best response time" [P32]
  - "steady-state" - "to measure performance during steady-state" [P25]
  - "intentionally avoid" - "applications often intentionally avoid using well-known" [P4]
  - "epoch" - "sent packets during the past epoch" [P19]
  - "summation" - "the summation of bitrates" [P14]
  - "nominal" and "proportion to" - "in proportion to their bitrate excess" [P17]
- Nominal style: "computational complexity" [P4]; "QoS functionality" [P4]; "traffic classification technique" [P5]; "treatment-based classification approach" [P6 roadmap]; "bitrate greediness and interactivity" [P1]; "lack of suitable mappings" [P4]; "classification and treatment" [P33]; "resource requirements" [P35].
- Plain spots: "tames" in quotation marks [P9]; "grab as much network capacity as possible" [P9]; "yields any SSH reserved capacity to the remaining active flows" [P20] (colloquial yield).
- Verbs (a) authors/system: classifies, treats, pushes, delays, drops, limits, reserves, implemented, evaluate, computes. Most typical: "CATNAP classifies TCP flows as response-based" [P10]; "CATNAP pushes interactive applications to the front of the AP queue" [P8]; "We implemented CATNAP in the NS-2 network simulator [1]" [P21]; "the CATNAP treater uses four non-CPU-intensive operations" [P7].
- Verbs (b) data show: provides, yields, produces, degrades, increases, demonstrate, shows. Typical: "CATNAP produces performance similar to SPQ" [P32]; "DropTail yields poor game quality" [P31]; "The game quality degrades severely" [P31].
- One-sentence fingerprint:
  1. "Wireless APs typically do not differentiate traffic." [P3]
  2. "CATNAP consists of two major components: the classifier and the treater." [P7]
  3. "CATNAP “tames” greedy TCP applications by reducing the advertised window in TCP ACK packets" [P9]
  4. "DropTail has noticeably larger response times than SPQ or CATNAP in all cases." [P32]
  5. "Due to space limitations, this paper presents partial results using VoIP, network games, streaming video, Web and FTP applications" [P21]
