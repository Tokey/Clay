# Voice: Low Delay Marking for TCP in Wireless Ad Hoc Networks (C-TR-2003_03-34-low-delay-marking-for-tcp-in-wireless-ad)
claypool_lab | 2003 | Technical Report WPI-CS-TR-03-34
Basis: full text, P1 to P60, about 140 sentences including fragments. Counts are rough; extraction stripped equations and symbols (P15 to P23, P26 to P30, P33 to P38).

## A. Section by section
### Abstract
- Moves: P1 gap (TCP built for wired nets; prior work targets throughput only); P1 need (delay-sensitive games and multimedia); P1 proposal and headline result (LDM cuts round-trip time), no numbers.
- Shapes: one paragraph of six sentences. Openers: "End-hosts on wireless ad hoc", "Being designed for wired", "Work that has proposed", "In this paper, we propose". Present for claims, present perfect for prior work; active; LDM is the agent. 15 to 35 words per sentence; no numbers.
- Templates: "{System} was designed for {setting}, so it can perform poorly over {setting}." | "{Applications}, such as {examples}, require reduced {metric} at least as much as {metric2}." | "{Name} greatly reduces {metric} while {keeping} {other metric} under many configurations."
- Quotes: "Being designed for wired networks, TCP can perform poorly over wireless networks." [P1] | "LDM greatly reduces the round-trip time of TCP connections" [P1]

### Introduction
- Moves: P2 field (TCP is the de facto standard but "was designed for wired networks"); P3 mechanism as causal chain to named problems; P4 prior work by layer, then the two closest schemes; P5 gap (hard to deploy, throughput-only metric, delay rising); P6 proposal and deployment argument; P7 roadmap in one sentence.
- Shapes: openers "Wireless ad hoc networks currently carry", "However, TCP was designed", "Fu et al. [8] present a link layer approach", "We propose a technique we call", "The rest of this paper is organized". Present for cited work, future for projection ("will become increasingly important"). 15 to 40 words; acronym apposition and bracketed citations inside clauses.
- Templates: "{Author} [{n}] {verb} a {technique} that {does X} to {goal}." | "We propose a technique we call {Name} which {modifies component} to improve {metric}." | "The rest of this paper is organized as follows: Section II reviews {topic}; Section III {focus}."
- Quotes: "Most proposed improvements to TCP are link layer optimizations which are difficult to deploy" [P5] | "The goal is to improve round-trip times, loss rates and collisions with minimal degradation" [P6]

### Related work (II Background, A to C)
- Moves: P8 scope in one sentence; P9 mechanism (RTS/CTS fixes hidden terminal, NAV explained); P10 side effect (RTS collisions, backoff, retry limit); P11 own NS-2 motivating run with figure reference and RTT claim; P12 to P14 ECN logic and an assumption; P15 to P20 RED, LRED and AP, with critique at P18 and P20.
- Shapes: mechanisms in present ("IEEE 802.11 mandates"); history in past ("[11] proposed"); own run in past ("we ran NS-2 simulations"). Openers: "To mitigate the hidden terminal effect,", "Since RTS and CTS packets", "Moreover, TCP, left unconstrained,", "When a TCP sender receives". 20 to 35 words.
- Templates: "To mitigate {problem}, {standard} {verb} {mechanism} before {action}." | "{Scheme} can achieve {goal} for some configurations, but it shares {weakness}, noted in [{n}]." | "Our analysis in [{n}] indicates that {finding}."
- Quotes: "To mitigate the hidden terminal effect, IEEE 802.11 [1] mandates an RTS-CTS pre-exchange" [P9] | "Moreover, TCP, left unconstrained, can saturate the MAC layer and cause numerous RTS collisions" [P11] | "We assume that all future TCP sources will be ECN enabled." [P14]

### Methodology (III Proposed Mechanism, A to D)
- Moves: P21 overview (per-node flow count, hop state, window, marking; "Figure 3 summarizes the LDM algorithm"); P22 to P23 symbol key in running prose; P24 target window from cited derivations, then "Intuitively," correction for flows; P25 hop count from TTL with a worked example; P26 to P30 flow count (Morris, bit vector, reset, accuracy claim); P31 to P39 marking probability and per-node split, ending with a future-work note.
- Shapes: present for the algorithm ("each node computes"), past passive for the implementation ("have been hard-coded"). Openers: "For each arriving packet, the node computes", "To estimate the number of hops", "Since the default TTL values", "Using Equation 4, each node calculates". Equations cited by number, never shown. 15 to 35 words.
- Templates: "{Node} {verb} {quantity} for each {unit}, as described in Section {n}." | "Based on {source} calculations [{n}], the {quantity} can be counted using {structure}." | "We propose that each {unit} contributes to this total equally, although {alternative} is also possible."
- Quotes: "For each arriving packet, the node computes the optimal window size for the flow" [P21] | "We propose that each ad hoc node contributes to this total equally" [P35]

### Results (IV Evaluation, A to D)
- Moves: P40 scope; P41 to P43 setup (NS-2 extension, AP reimplemented, 2 Mbps, TCP-NewReno, five runs, error bars, throughput normalized); P44 and P48 figure frames ("Figure 4 presents..."); P45 to P47 and P49 to P52 readings, same metric order each time; P53 to P56 summary with inline symbol key and AP table.
- Shapes: openers are scope phrases ("Over the 7-hop chain", "With the 15 hop chain topology") or the condition name ("Restrained TCP reduces", "LDM stays around the same"). Subject is always a condition, never "we". Past only in setup ("was enhanced", "was run"); present for results ("achieves", "reduces", "offers"). 25 to 40 words, often 4 to 6 numbers.
- Templates: "Over the {n}-hop chain, {baseline} achieves {value} {unit}, {condition} {verb} {value} ({change})." | "{Condition} reduces the {metric} from {v1} {unit} to {v2} {unit} ({change})." | "Both {A} and {B} have slightly higher {metric} compared to {baseline}, but {B} offers a lower {metric}."
- Quotes: "Adaptive Pacing has about the same number of RTS collisions" [P46] | "LDM stays around the same as restrained TCP (9.8%)" [P50] | "Each simulation was run five times, with the graphs depicting the averages" [P43]

### Discussion
- absent as a section; interpretation sits in the summary paragraphs P53 and P56 ("These results are especially significant for applications that are sensitive to high delays." [P56]).

### Limitations
- absent as a heading; the one limitation sits in V (P60), where hop and flow counts are "known ahead of time".

### Conclusion and future work (V)
- Moves: P57 background (RTS/CTS side effects hidden from TCP, so TCP overestimates capacity); P58 contribution ("This paper presents"), causal chain to fewer collisions; P59 results ("The results show that") with parenthetical reductions, then AP comparison; P60 limitation and open work.
- Shapes: background past passive ("was designed to mitigate"); contribution present ("This paper presents"); own evaluation past active ("We simulated and evaluated"). Connectives open many sentences ("Consequently,", "Subsequently,", "Currently,"). 20 to 35 words.
- Templates: "This paper presents {Name}, an {level} approach to {goal} without {cost}." | "The results show that {mechanism} provides {benefit} (up to a {value} reduction)." | "{Limitation}. {Work} is our current ongoing investigation."
- Quotes: "This paper presents Low Delay Marking (LDM), an IP layer approach to enhance TCP performance" [P58] | "The results show that LDM provides significantly better round-trip times" [P59] | "Currently, our evaluation is done over with the number of hops" [P60]

## B. Results reporting
- Bringing in a figure: "Figure 4 presents the normalized throughput, the loss rate, the round-trip time and the number of RTS collisions." [P44]; "Figure 5 depicts the total throughput normalized to that of regular TCP" [P48].
- Reading order: (1) regular TCP value in Kbps; (2) each condition's throughput with a signed percent in parentheses; (3) RTS collisions; (4) round-trip time from-to in ms with a percent; (5) loss rate last, as lowest and highest; (6) one comparison sentence between AP and LDM (P45). Summary tables are referenced, not read: "We summarize the performance of LDM compared with regular TCP" [P53].
- Formats, each quoted once: "193 Kbps" [P45]; "(+29.5%)" [P45]; "from 464 ms to 148 ms (-68.1%)" [P50]; "+29.22%" [P49]; "(9.8%)" [P50]; "162ms" [P45] against "from 323 ms to 148 ms" [P45]; "0.76" [P33]; "window size of three" [P45] against "window size of 5" [P46]; "five times" [P43].
- Tense, person, hedging: results in present, setup in past, no "we" in results. Hedges are comparatives ("about the same", "slightly higher", "close to", "much closer to"). A number is preceded by the condition and its action, followed by a comparison clause. "Significantly" is used with no test ("significantly better round-trip times" [P59]).
- Number load: values live in prose only; tables and figures 4 to 7 are referenced, not repeated. A typical results sentence carries 4 to 6 numbers. Densest prose: "Adaptive Pacing increases the round-trip time to 489 ms (+51.4%)" [P45], inside a sentence with about seven numbers. Results run about 10 to 11 numbers per 100 words against 3 to 5 elsewhere (rough).

## C. Characteristic words
1. "Over the" - "Over the 7-hop chain, regular TCP flow achieves 193 Kbps throughput" [P45]
2. "Both ... and" - "Both Adaptive Pacing and LDM have slightly higher loss rates" [P45]
3. "slightly higher" - "LDM offers a slightly higher loss rate compared to the restrained TCP" [P52]
4. "about the same" - "Adaptive Pacing has about the same number of RTS collisions" [P46]
5. "close to" - "close to the restrained TCP" [P46]
6. "much closer to" - "much closer to that of restrained TCP" [P47]
7. "However," - "However, by constraining the window size to a maximum window size of about 3" [P11]
8. "Moreover," - "Moreover, TCP, left unconstrained, can saturate the MAC layer" [P11]
9. "Furthermore," - "Furthermore, improved throughput has been the most common metric" [P5]
10. "Thus," - "Thus, each flow should have a window size of one-fourth of the number of hops" [P24]
11. "Consequently," - "Consequently, transport layer protocols which do not account for MAC layer delays" [P57]
12. "Equally important," - "Equally important, we can see that the round-trip time also increases" [P11]
13. "Intuitively," - "Intuitively, the aggregate window size among all flows should be" [P24]
14. "Unfortunately," - "Unfortunately, the downside of AP is that the additional backoff time" [P20]
15. "Currently," - "Currently, our evaluation is done over with the number of hops" [P60]
16. "Additionally," - "Additionally, evaluations with more complex topologies such as crosses and grids" [P60]
17. "Due to" - "Due to the unavailability of Adaptive Pacing code from [8]" [P41]
18. "neither ... nor" - "neither [7] nor [8] take into account the number of flows" [P24]
19. "thereby" - "thereby reducing MAC layer congestion (RTS/CTS collisions)" [P24]
20. "as follows" - "The rest of this paper is organized as follows" [P7]

## D. Against the reference profiles
- Short sentences (share) | matches neither | about 6 of roughly 140 under 12 words (about 4%); e.g. "We assume that all future TCP sources will be ECN enabled." [P14]
- Paragraph | matches neither | results paragraphs run 110 to 150 words over 4 to 6 sentences (P45, P46)
- One-sentence paragraphs | matches neither | only about 3 real ones (P7, P8, P39), low against 20% and 24%
- "we" per 1k words | matches neither | rough 4 per 1k: "we ran NS-2 simulations" [P11]; above both profiles
- "our" per 1k words | matches student | rough 6 per 1k: "our proposed enhancements" [P11]
- Present-tense verb share | matches advisor (rough) | "regular TCP achieves 176 Kbps" [P47]
- Past-tense verb share | matches advisor (rough) | past only in setup and history: "was enhanced" [P41]
- Related work tense | matches advisor | "Chen et al. [5] attempt a similar improvement" [P4]; one past exception "[11] proposed" [P13]
- Own earlier work | matches neither | first person, not third: "Our analysis in [16] indicates that most of the throughput improvements" [P20]
- Hedges per 1k | matches student (rough) | about 8 per 1k: "perhaps even some improvement" [P6]
- Subordinator-initial sentences | matches neither | about 6% ("Since RTS and CTS packets are small" [P10]), above both
- Transition-initial sentences | matches neither | about 16 of roughly 140 (about 11%): "Furthermore," [P5], "Thus," [P24], "Consequently," [P57]
- "since" per 1k | matches advisor | about 1.4 per 1k: "Since the default TTL values set by modern operating system" [P25]
- "while" per 1k | matches neither (close to both) | about 2 per 1k: "While the graphs report performance in absolute terms" [P43]
- Citation rate per 1k | matches neither | about 18 per 1k (roughly 50 bracketed citations), far above 4.7 and 6.2
- Oxford comma share | matches neither | mixed: "round-trip time, loss rate, and total number of RTS collisions" [P43] against "the round-trip time and the number of RTS collisions" [P44]
- Spaced units ("25 ms") per 1k | matches student | "from 323 ms to 148 ms" [P45], one slip "162ms" [P45]
- "ms" per 1k / "milliseconds" per 1k | matches neither | "ms" about 12 per 1k in results, above both; "milliseconds" absent
- Decimals per 1k | matches student (direction) | about 12 per 1k ("+29.22%" [P49], "0.76" [P33]), above both
- Descriptives | matches neither | averages with min and max bars, no M or SD: "the graphs depicting the averages and minimum and maximum values" [P43]
- Effect sizes | matches advisor | none reported; "significantly better" [P59] is untested
- Caption style | matches advisor | noun phrase, no final period: "Fig. 4. Single Flow over Multihop Chain Topology"
- Definition before use | matches student | legend defined inside the figure paragraph: "A '+' denotes cases where LDM's performance is better by more than 10%" [P53]
- Conclusion future work | matches neither | "is our current ongoing investigation" [P60]; no "Our future work is to"
- Roadmap | matches both | one sentence, semicolon-joined: "Section III focuses on the LDM mechanisms; Section IV describes the simulation setup" [P7]
- Method sentence about the design | matches advisor frame | "We simulated and evaluated LDM over multiple chain topologies" [P59]; no user study
- Numbers per 100 words | matches neither | about 10 to 11 in results, about 5 overall; above both

## E. If a writer with the student's habits imitated this paper
1. Adds M, SD and dz with Bonferroni. This paper reports averages with min and max error bars only [P43].
2. Puts cited work in past ("Fu et al. showed"). This paper keeps it present: "Fu et al. [8] present a link layer approach" [P4].
3. Writes "Our future work is to ... Other future work could ...". This paper calls its open work "is our current ongoing investigation" [P60].
4. Writes full-sentence captions with final periods. This paper uses noun-phrase captions: "Fig. 4. Single Flow over Multihop Chain Topology".
5. Says "users" or "participants". This paper's units are nodes and flows: "All flows use TCP-NewReno with maximum window size of 32" [P42].
6. Writes "significantly" only after a test. This paper uses it untested: "LDM provides significantly better round-trip times" [P59].
7. Defines the +, 0 and - legend in a separate sentence before the figure. This paper defines it inline in the summary paragraph [P53].
8. Normalizes every number to one format. This paper mixes "162ms" with "323 ms" and signed with unsigned percents; copy the dominant pattern, not the slips.

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists): derive ("[7] and [8] derive expressions for the optimal TCP window size" [P24]; plain: give) | mandates ("IEEE 802.11 [1] mandates an RTS-CTS pre-exchange" [P9]; requires) | mitigate ("To mitigate the hidden terminal effect" [P9]; reduce) | illustrate ("To briefly illustrate that an unconstrained TCP produces" [P11]; show) | facilitate ("to facilitate easier deployment" [P6]; ease) | enhance ("an IP layer approach to enhance TCP performance" [P58]; improve) | degradation ("with minimal degradation" [P6]; loss) | approximation ("is an approximation of the number of active flows" [P29]; estimate) | prescribed ("as prescribed by the IEEE 802.11 standard" [P10]; set by) | distributes ("LDM distributes the probability evenly over" [P35]; spreads) | contributes ("each ad hoc node contributes to this total equally" [P35]; adds) | thereby ("thereby reducing MAC layer congestion" [P24]; so) | hence ("and hence motivate our proposed enhancements" [P11]; so) | Subsequently ("Subsequently, this will further congest the MAC layer" [P57]; then) | significantly ("LDM provides significantly better round-trip times" [P59]; better).
- Nominal style: "the improvement of TCP performance over wireless ad hoc networks" [P4] | "the investigation of link breakage and routing failure related problems" [P4] | "with minimal degradation (and perhaps even some improvement) to TCP throughput" [P6] | "Implementation of hop and flow counting techniques" [P60] | "with implementation and evaluation of the per-flow record keeping being future work" [P39] | "leading to an increase in packet loss and round-trip time and a decrease in throughput" [P57] | "a measure of performance that has not been examined" [P11] | "thus resulting in a less congestion at the MAC layer" [P58]
- Plain spots: "We assume that all future TCP sources will be ECN enabled." [P14] | "Equally important, we can see that the round-trip time also increases" [P11] | "Each simulation was run five times" [P43]
- Verbs: (a) what the authors do: propose, present, evaluate, simulate, implement, enhance, use, run, summarize, depict. (b) what the data show: achieves, reduces, increases, provides, offers, stays, improves, show, indicates. Typical quotes: propose "We propose a technique we call Low Delay Marking (LDM)" [P6]; achieves "Over the 24 hop chain, regular TCP achieves 176 Kbps" [P47]; reduces "Restrained TCP reduces the round-trip time from 491 ms to 265 ms" [P46]; provides "LDM provides about the same or less throughput compared to adaptive pacing" [P56]
- Fingerprint sentences:
  1. "Over the 7-hop chain, regular TCP flow achieves 193 Kbps throughput" [P45]
  2. "Equally important, we can see that the round-trip time also increases as the maximum TCP window size increases" [P11]
  3. "The critical point for our work is that for ad hoc networks with a small diameter (about 20 hops or fewer)" [P14]
  4. "Thus, each flow should have a window size of one-fourth of the number of hops divided by the number of flows" [P24]
  5. "Less MAC layer congestion leads to fewer collisions and therefore decreases round-trip times and loss rates for all flows in the network." [P58]
