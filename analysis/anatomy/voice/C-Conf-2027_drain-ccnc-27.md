# Voice: Draining Bytes in Flight to Reduce Queuing before TCP Slow Start Exit (C-Conf-2027_drain-ccnc-27)
claypool_lab | 2027 | Proceedings of the IEEE Consumer Communications & Networking Conference (CCNC)
## A. Section by section
### Abstract
- Moves in order: problem: slow start exit overshoots; proposal: "We propose" drain mechanism; how it works: gradual cwnd reduction; implementation: SEARCH in Linux; evaluation: 12 configurations with headline percentages; trend: benefit grows with queue size.
- Sentence shapes: "TCP slow start exit often..." / "We propose a drain..." / "The drain gradually reduces..." / "We implement and evaluate..." / "Evaluation across 12 network..." Present tense throughout; "we" acts once or twice; sentences 20-40 words; one parenthetical of factors; four numbers.
- Templates: "{Process} often occurs after {condition}, resulting in {harm}."; "We propose {mechanism} that complements {X} by {doing Y}."; "Evaluation across {N} {configs} ({factors}) finds {X} reduces {metric} by about {n}%."; "The {benefit} grows with {factor}, reaching about {n}% for {levels}."
- Quotes: "We propose a drain mechanism that complements slow start exit algorithms" [P1]; "finds draining reduces mean excess RTT by about 40%" [P1].
### Introduction
- Moves in order: context: short transfers make slow start matter; problem: exit after overshoot builds queue; background: three exit mechanisms; gap: delayed feedback so excess data already queued; contrast: BBR drain is model-bound; contribution: controlled drain; implementation and evaluation scope; roadmap.
- Sentence shapes: "Many Internet transfers are..."; "During slow start, the TCP..."; "However, slow start typically..."; "Although these mechanisms use..."; "Thus, even when an..."; "In this paper, we propose..."; "We implement the proposed..."; present tense; mechanism or algorithm as subject; 20-35 words; heavy bracketed citations; parentheses only to define abbreviations.
- Templates: "Many {X} are {property}, making {Y} an important determinant in {Z} [n]."; "{Name} uses {signal} to {detect Q} [n]."; "Thus, even when {A}, {consequence}."; "{A} and {B} are therefore distinct challenges."; "This motivates {proposal} without requiring {change}."
- Quotes: "Detecting saturation and managing the resulting excess in-flight data are therefore distinct challenges." [P4]; "However, BBR's drain phase is integrated into its model-based congestion control design." [P5].
### Related work (Section II, subsections A-D, tagged introduction in the extract)
- Moves in order: define and list exit mechanisms; separate delivery-signal approaches; synthesis ("only decide when to end growth"); drain/rollback prior work; BBR contrast; window-reduction mechanisms; differentiation sentence; AQM contrast.
- Sentence shapes: "HyStart uses RTT increases..."; "SUSS accelerates initial window..."; "Limited Slow-Start reduces window..."; "Previous SEARCH work (version..."; "Unlike these mechanisms, our..."; "In contrast, our proposed..."; present tense for all cited work except "considered" for the authors' own earlier version; cited systems are subjects; one clause per work, citation at the end.
- Templates: "{Name} {verb}s {feature} [n], while {Name2} {verb}s {feature2} [n]."; "Previous {work} [n] considered {X}. However, {flaw}."; "In contrast, our mechanism is decoupled from {X} and is designed to {Y}."; "Unlike these mechanisms, our work focuses on {X}."
- Quotes: "Congestion Window Validation adjusts the window following application-limited periods" [P15]; "These approaches complement sender-side congestion control but require support within the network." [P17].
### Methodology: Drain design (Section III)
- Moves in order: overview with inputs; plain-language behavior; portability condition; target definition with symbols; margin justification; initiation conditions; accumulator and drain rate definitions; interpretation; completion; loss-recovery priority.
- Sentence shapes: "We propose a controlled..."; "Following saturation detection, the sender..."; "The mechanism can complement..."; "Draining begins only when..."; "Let A represent an..."; "This prevents the drain mechanism..."; present tense; "the sender" and "the mechanism" as actors; passive voice for parameters ("is defined as", "is updated as"); 15-30 words; math inline.
- Templates: "Following {event}, the sender {does X} rather than {Y}."; "{X} is defined as {formula}, where {condition}."; "Let {A} represent {X} and let {K} denote {Y}."; "{Condition1} ensures {X}, while {condition2} ensures {Y}."; "When {state}, {X} must retain priority over {Y}."
- Quotes: "Draining begins only when W > Wd and F > Wd." [P23]; "This prevents the drain mechanism from continuing to reduce the window after recovery" [P31].
### Methodology: Implementation, testbed, metrics, procedure (Section IV)
- Moves in order: implementation base; K setting; testbed topology; per-machine specification; fixed and varied conditions; evaluation window; bulleted metric definitions; compared variants; run counts; logging.
- Sentence shapes: "We implement the proposed..."; "Our testbed consists of..."; "The sender runs Debian..."; "The router is a..."; "We vary the router..."; "To focus on the..."; present tense, "we" for actions, descriptions with the machine as subject; 15-30 words; parentheses for abbreviations and "(i.e., ...)" glosses; digits with spaced units.
- Templates: "We implement {X} in {platform} as an extension to {Y}."; "Our testbed consists of {A} acting as {role} and {B} acting as {role}."; "The {role} is a {device} equipped with {CPU}, running {OS}."; "{Metric} - {definition}."; "For each {config}, we conduct {n} independent {tool} transfers for each variant."
- Quotes: "This setup enables controlled evaluation of different network conditions" [P34]; "Both use the same saturation detection algorithm, allowing us to isolate the effects of draining" [P48].
### Results (Section V)
- Moves in order: section preview; aggregation note; small-queue baseline similarity; large-queue reduction with numbers; explanation; goodput check; roundup ("Overall"); delivery-time method; interpretation; sensitivity setup; mechanism explanation with graded numbers; concession and range claim; reason; pointer to default K.
- Sentence shapes: "For the 2xBDP queue, SEARCH..."; "Without drain, mean excess RTT..."; "Drain also does not..."; "Overall, controlled draining reduces..."; "Despite these differences, performance..."; "This limited effect follows..."; present tense; the metric or "drain" as subject; 20-45 words; numbers in running clauses; parentheses for paired values "(62% and 63%)".
- Templates: "For the {queue}, {A} and {B} have similar {metric} (approximately {v} and {v})."; "{Metric} decreases from approximately {v} to {v} for the {queue}, a reduction of about {n}%."; "Without {X}, {metric} grows with {factor}, as {reason}."; "Despite these differences, {X} changes little with {Y}."; "This limited effect follows from {design fact}."
- Quotes: "For larger queues, the difference is substantial" [P53]; "Overall, controlled draining reduces delay and retransmission overhead without sacrificing goodput." [P56].
### Discussion and limitations
- Absent as sections. Caveats are inline: "These conditions may not hold following congestion window reductions" [P23]; "rather than independent object downloads" [P47]; "albeit, the effectiveness of draining depends on network conditions" [P64].
### Conclusion and future work
- Moves in order: restate problem; proposal; mechanism; implementation and evaluation scope; numeric results; qualification with "albeit"; sensitivity result; future work; additional future work.
- Sentence shapes: "TCP slow start quickly increases..."; "We propose a drain..."; "The mechanism estimates a..."; "We implemented the mechanism..."; "Experimental results show that..."; "Future work could investigate..."; mix of present and past ("We implemented"); "we" twice; 25-45 words.
- Templates: "{Mechanism} frequently overshoots, leaving {harm}."; "Experimental results show that {X} reduces {metric} by about {n}%."; "Future work could investigate {X} to improve robustness under {Y}."; "{Evaluation over Z} and {investigation of W} are also possible future work."
- Quotes: "Future work could investigate adaptive selection of the drain target and drain rate" [P64]; "A sensitivity analysis shows that these benefits are relatively the same for drain rates K from 4 to 32." [P64].
## B. Results reporting
- Introduction of figures and tables: the results paragraph or figure paragraph names the figure, states what it plots, defines the measure, then reads values per queue capacity (small queue first), then a one-line takeaway. Examples: "Figure 3 compares the mean excess RTT, computed as the difference between observed RTT and the configured base RTT (100 ms)" [caption block]; "Table II summarizes the results." [P59].
- Second pattern: "Figure 5 combines retransmission overhead and mean excess RTT, with one point per queue capacity" then a "Without drain, ... With drain, ..." contrast [caption block].
- Statistic formats, one each: "overlapping 95% confidence intervals" [P61]; "(mean ± standard deviation)" [Table I caption]; "mean µ = 1.01 and standard deviation σ = 0.25" [Fig. 1 text]; "between 119 and 144 ms" [P61]; "from approximately 233 ms to 120 ms" [P53]; "(approximately 141 ms and 134 ms)" [P53]; "from 24% to 21%, ... from 9.1% to 4.5%" [Fig. 4 text]; "the target Wd is at or above the BDP in 83% of the runs" [P22]; "based on 322 testbed runs" [Table I text].
- Tense, person and hedging: present tense for results ("mean excess RTT decreases"), past for conclusion; no first person in results; hedges "approximately", "about", "roughly", "nearly", "relatively", "generally"; before a number comes the comparison frame ("For the 4xBDP queue"), after it comes a mechanism explanation ("as excess in-flight data remains").
- Number load: values live in prose and captions, with two tables for detail; a typical results sentence carries 2-6 numbers; the densest: "mean excess RTT decreases from approximately 233 ms to 120 ms for the 4×BDP queue" [P53]; also P60 "the median completed drain lasts 535 ms with K = 4, compared with 449 ms with K = 16".
## C. Characteristic words
1. "however" - "However, slow start typically only exits" [P2]
2. "thus" - "Thus, even when an exit mechanism detects saturation" [P4]
3. "in contrast" - "In contrast, BBR incorporates a drain phase" [P5]
4. "overall" - "Overall, controlled draining reduces delay" [P56]
5. "therefore" - "A smaller K therefore lengthens the drain" [P60]
6. "primarily" - "primarily determine when to end or modify" [P12]
7. "while" - "while SEARCH compares sent and delivered data" [P11]
8. "also" - "Drain also does not reduce goodput utilization" [P56]
9. "rather than" - "rather than immediately reducing the congestion window" [P19]
10. "provided (that)" - "provided that a saturation signal ... are available" [P20]
11. "approximately / about" - "approximately 141 ms and 134 ms" [P53]
12. "relatively" - "relatively insensitive to the drain rate K chosen" [P62]
13. "typically" - "excess data has typically already bloated" [P4]
14. "often" - "slow start often exits after" [P9]
15. "complement" - "can complement existing slow start exit algorithms" [P5]
16. "allowing us to" - "allowing us to isolate the effect" [P32]
17. "particularly" - "particularly pronounced for larger queues" [P64]
18. "albeit" - "albeit, the effectiveness of draining depends" [P64]
19. "Despite these differences" - [P61]
20. "decoupled from" - "decoupled from the saturation detection logic" [P6]
## D. Against the reference profiles
- Mean sentence length | matches advisor | most sentences 20-35 words; P2 sentences about 25-30 (rough impression).
- Short sentences (share) | matches advisor | few under 10 words ("Table II summarizes the results.", "Loss recovery may overlap...").
- One-sentence paragraphs | matches advisor | about 8 of 64 numbered paragraphs (P11, P16, P24, P26, P39, P41, P46, P51).
- "we" / "our" per 1k | matches neither clearly | "we propose", "we implement", "our testbed", "our mechanism"; about 3-4 per 1k each (rough).
- Past vs present tense | matches advisor | present throughout; past only in "We implemented" [P63] and "considered" [P13].
- Related work tense | matches advisor | "HyStart uses ...", "HyStart++ refines ...".
- Own earlier work | matches advisor | "Previous SEARCH work (version 3.0) [12] considered" third person.
- Hedges per 1k | matches advisor | "approximately", "about", "typically", "relatively"; heavy use.
- Transition-initial sentences | matches advisor | "However," "Thus," "In contrast," "Overall," about 10 of roughly 110 sentences.
- Subordinator-initial sentences | matches advisor | "Once saturation is detected" absent, but "Following ..." and "During this phase" openers common.
- "since" / "while" | matches advisor | no "since"; "while" about 3 times as a contrast conjunction.
- Citation rate | matches advisor (higher) | about 27 bracketed citations in about 2,800 words (rough).
- Oxford comma | matches student | "latency, congestion behavior, and data delivery" [P39].
- Spaced units / "ms" | matches student | "100 Mb/s", "100 ms", "ms" never spelled out.
- Headline N | matches neither | digits: "30 independent iperf3 transfers", "12 network configurations".
- Person noun | matches neither | no people; "the sender", "the receiver".
- Descriptives | matches neither | "(mean ± standard deviation)" and "approximately 141 ms".
- Effect sizes | matches advisor | none; only 95% confidence intervals.
- Caption style | matches student | fragment captions with final period: "Fig. 3: Mean excess RTT without and with drain across three queue capacities, ..."
- Definition before use | matches advisor | metrics defined in a bullet list in Section IV-D before any figure.
- Conclusion future work | matches student | "Future work could investigate ..."; "are also possible future work."
- Roadmap | matches both | "Section II reviews related work; Section III presents the drain mechanism;".
- Method design sentence | matches advisor | "We evaluate the drain mechanism under different network conditions to examine queuing behavior" [P38].
- Nominalizations per 1k | matches advisor | dense: "saturation detection", "congestion avoidance", "utilization", "estimation uncertainty".
- Numbers per 100 words | matches advisor or higher | results paragraphs are number-dense (rough).
## E. If a writer with the student's habits imitated this paper
1. They would write "players" or "participants" and a user study; this paper has no people and names "the sender" or "the mechanism" as actors.
2. They would use past tense for related work ("HyStart found..."); this paper writes "HyStart uses increases in round-trip time (RTT)".
3. They would add Cohen's d, Bonferroni or p-values; this paper gives only "overlapping 95% confidence intervals".
4. They would introduce metrics inside the figure paragraph; this paper defines each metric in a bullet list before results.
5. They would use a first-person "we found" in results; this paper keeps the metric as subject: "mean excess RTT decreases from approximately 233 ms to 120 ms".
6. They would put "Limitations" in its own section; this paper embeds scope limits in method sentences ("rather than independent object downloads").
7. They would state future work as "Our future work is to ..." or a list; this paper uses "Future work could investigate adaptive selection of the drain target".
8. They would use short punchy sentences; this paper packs 25-40 words with an "approximately" clause and a mechanism explanation after each number.
## F. Register and word choice
- Academic vocabulary:
  - "decoupled from" - "The mechanism is decoupled from the saturation detection logic" [P6]
  - "complement" - "can complement existing slow start exit algorithms" [P5]
  - "illuminate" - "to illuminate the benefits and tradeoffs" [P7]
  - "determinant" - "an important determinant in their performance" [P2]
  - "accumulating" - "accumulating excess in-flight data" [P4]
  - "bloated" - "already bloated the bottleneck queue" [P4]
  - "surpasses" - "after the sender surpasses the available capacity" [P1]
  - "regulate" - "also regulate outstanding data" [P15]
  - "persistent" - "reduce persistent queuing delay" [P17]
  - "robustness" - "to improve robustness under varying network conditions" [P64]
  - "pronounced" - "particularly pronounced for larger queues" [P64]
  - "substantial" - "the difference is substantial" [P53]
  - "retain priority" - "must retain priority over the drain adjustment" [P31]
  - "relative to" - "relative to no draining" [P64]
  - "insensitive to" - "relatively insensitive to the drain rate K" [P62]
- Nominal style (verbatim):
  - "slow start exit decisions" [P4]
  - "saturation detection logic" [P5]
  - "estimation uncertainty" [P21]
  - "congestion window reductions" [P23]
  - "drain initiation and completion" [P50]
  - "retransmission overhead" [P44]
  - "goodput utilization" [P45]
  - "queue capacity and jitter" [P64]
- Plain spots: "Smaller values permit more transmissions, while larger values restrict them." [P27]; "which is preferable to a target below the BDP" [P22]; "the target varies a bit more" [Table I text].
- Verbs. Authors: propose, implement, evaluate, compare, estimate, consider, focus, collect. Data: reduce, decrease, remain, grow, keep, change, increase, halve, show. Typical quotes: "We propose a controlled drain mechanism" [P6]; "We implement the proposed drain mechanism" [P32]; "Mean excess RTT remains between 119 and 144 ms" [P61]; "drain reduces mean excess RTT by about 40%" [P64].
- One-sentence fingerprint:
  - "Detecting saturation and managing the resulting excess in-flight data are therefore distinct challenges." [P4]
  - "Thus, even when an exit mechanism detects saturation before loss, excess data has typically already bloated the bottleneck queue." [P4]
  - "In contrast, our proposed mechanism operates entirely at the sender without requiring AQM in intermediate devices." [P17]
  - "Overall, controlled draining reduces delay and retransmission overhead without sacrificing goodput." [P56]
  - "Overall, the benefits of draining are relatively insensitive to the drain rate K chosen." [P62]
