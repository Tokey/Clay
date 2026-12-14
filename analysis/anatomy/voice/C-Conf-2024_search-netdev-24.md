# Voice: Implementation of the SEARCH Slow Start Algorithm in the Linux Kernel (C-Conf-2024_search-netdev-24)
claypool_lab | 2024 | Proceedings of the 0x18 NetDev Conference
## A. Section by section
### Abstract
- Moves in order: mechanism: states what slow start is designed to do; default flaw: "Unfortunately" the Linux default exits early; alternative flaw: "However, without HyStart" it exits late; own method: "we developed" the algorithm with a one-clause mechanism; prior work: where it was evaluated; this paper: three verbs (implemented, illustrate, evaluate); headline result: one sentence; availability: open-source.
- Sentence shapes: "TCP slow start is designed ..." (present, passive, subject = the mechanism); "Unfortunately, the default Linux ..."; "However, without HyStart, TCP ..."; "To improve TCP performance during ..."; "In prior work, we implemented ..."; "Over all networks, SEARCH reliably ...". Eight sentences, about 195 words; sentence 4 is about 50 words. "we" in 3 of 8 sentences; no numbers apart from [4], [8], "4G", "v5.16".
- Templates: {Mechanism} is designed to {goal}, {how}. Unfortunately, {default} can {flaw}, especially over {condition}. However, without {X}, {system} {flaw2}. To improve {metric}, we developed the {Name} ({ACRONYM}) algorithm [n]. In this paper, we implemented {X} as a {platform} module and evaluate it over {network}.
- Quotes: "However, without HyStart, TCP exits too late, causing unnecessary packet loss." [P1]; "Our Linux kernel module is open-source and available for general use and further evaluation." [P1]
### Introduction
- Moves in order: mechanism and problem (two failure modes); approach, principle, normalization and smoothing; version note, "organized as follows" roadmap, one sentence per section.
- Sentence shapes: "The TCP slow start mechanism starts ..."; "Exiting slow start too early curtails ..."; "Conversely, exiting slow start too late ..."; "To determine the slow start ..."; "We call our approach ..."; "However, when the network surpasses ...". Present tense, mostly active with "the TCP sender" or the algorithm as actor; long sentences (25-40 words) with "(e.g., GEO satellites)" parentheticals; a footnote for the project URL.
- Templates: Exiting {X} too {early} curtails {ability}, a setback particularly pronounced in {condition}. To determine {X}, the {actor} can monitor {Y} and compare that to {Z}. We call our approach the {Expansion} ({ACRONYM}) algorithm. The paper is organized as follows: The {Section} section {verb} {content}.
- Quotes: "We call our approach the Slow start Exit At Right CHokepoint (SEARCH) algorithm." [P3]; "Active work on the SEARCH algorithm is continuing." [P4]
### Related Work
- Moves in order: one paragraph per cited work: "Author et al. [n] propose ..." then "find"/"show" result; a contrast with loss-based vs delay-based; a Hystart++ comparison with inferred weakness ("Thus, ... likely exits ... prematurely"); gap sentence ("they do not focus on the fundamental problem"); own prior work and contribution of this paper.
- Sentence shapes: "Jasim et al. [1] propose ..."; "Kachooei et al [6] present ..."; "Li et al. [10] present ..."; "Huang and Olson propose ..."; "While the above approaches are ..."; "Our previous work on SEARCH ...". Present tense for cited authors ("propose", "find", "present"), past/passive only for own v1 ("Experiments used an instrumented kernel"). Citations appear as author + [n] in subject position. Organization is a flat list in roughly chronological/arbitrary order, not by theme.
- Templates: {Author} et al. [{n}] propose {technique} for {goal} by using {method}. The authors {verb} experiments ... and find that {result}. While showing promise, {Name} encounters challenges in {condition}. While the above approaches are alternatives to {X}, unlike {Ours} they do not focus on {problem}. Our previous work on {Name} first explored {X} [{n}].
- Quotes: "Unlike these loss-based algorithms, delay-based algorithms preemptively adjust to network conditions." [P8]; "This paper continues to contribute to SEARCH with a Linux kernel implementation and preliminary evaluation over WiFi." [P14]
### System description (SEARCH section and Algorithm 1)
- Moves in order: core concept; challenge (latency variability); solution (sliding window, bins); listing; one-sentence-per-variable glossary; constants walk-through; control flow by line number; decision rule and exit action.
- Sentence shapes: "The concept that ... is core to ..."; "One challenge in monitoring ..."; "To counteract link latency variability, ..."; "The variable cwnd on Line 22 ..."; "Once the bins are updated, ..."; "In function update bins() ...". Present tense, active with "SEARCH" as subject; "Line n" and CAPS names with the identifier in parentheses; parenthetical clauses explain the "why" (since ...). Several one-sentence paragraphs (glossary).
- Templates: The variable {v} on Line {n} is {meaning}. Once {step} is done, Lines {a} - {b} check if {condition}. If {metric} is larger than {THRESH}, that means {interpretation} and {action}. {Name} only acts when {event} and even then, only when {condition}.
- Quotes: "The parameters in CAPS (Lines 1 - 5) are constants." [P33]; "Slow start exit is acheived by setting the slow start threshold (ssthresh) to the congestion window in Line 22." [P44]
### Parameter selection (analysis)
- Moves in order: roadmap with deferral to earlier paper; trade-off statement; evidence (FFT peak, worked doubling example, sensitivity sweep); synthesis across links; chosen value.
- Sentence shapes: "The SEARCH window smooths over ..."; "For GEO satellites, the primary peak is ..."; "While the RTT periodicity for LEO ..."; "Similarly to the LEO link, ..."; "For example, consider a window ..."; "Using a window size of ..., we varied ...". Present tense for reasoning, past for the sweep ("we varied", "observed"); "we" for the analyst; numbers carried by arithmetic in prose.
- Templates: The {parameter} must be large enough to {A}, yet small in order to {B}. For {link}, the primary peak is at {f} Hz, meaning ... about every {t} seconds. Thus, a {param} of about {v} should smooth out {issue} for this type of link. This supports using {v} as a balance across {cases}. Using {settings}, we varied {x} from {a} to {b} and observed the impact on {y}.
- Quotes: "This supports using a window factor of 3.5 as a balance across the factors measured so far" [P50]; "Thus, SEARCH would compute the normalized difference as zero." [P52]
### Results (GEO example, comparison, Wi-Fi evaluation)
- Moves in order: scope sentence for the section; testbed and setup; configurations compared; per-configuration walk-through of figure panels; contrast with previous configuration; transient-state note; ranking summary; (Wi-Fi) campus description, hardware, procedure, RSSI survey, location choice, operational definition; verbal summary; caption paragraphs carry the numeric comparison.
- Sentence shapes: "This section compares ..."; "Figure 2(a-d) illustrates ..."; "Because HyStart is designed for ..."; "Meanwhile, the goodput and ..."; "Unlike TCP Cubic with HyStart ..."; "Performance measurements were conducted ...". Present tense for results, past passive for hardware/procedure ("TSO was disabled"), "We" for actions ("We instrumented"). Causal because/since clauses; "Note, ..." asides.
- Templates: Figure {N}({a-d}) illustrates the behavior of {config} over {link}. Because {design reason}, {outcome} around the {n}th second. Unlike {B}, {A} {behavior} because {mechanism}. {A} strikes a favorable balance, achieving {x} while maintaining {y}. Each {unit} lasted {t} seconds, followed by a {u}-second pause.
- Quotes: "Because HyStart is designed for wired links with low RTT variance, TCP exits from slow start prematurely around the 5th second" [P66]; "TCP with SEARCH strikes a favorable balance, achieving lower download times while maintaining low packet loss." [P90]
### Discussion
- absent. Interpretation is folded into results paragraphs ("Because ...") and the conclusion.
### Limitations
- absent. Only hedges: "preliminary" [P4, P14] and "competes with our experiments" [P80].
### Conclusion and future work
- Moves in order: "In this study, we evaluated ..."; illustration over GEO; Wi-Fi evaluation scope; headline result; ongoing development; plans (upstream, QUIC); other networks.
- Sentence shapes: "In this study, we evaluated ..."; "We illustrated SEARCH ..."; "The examples demonstrate that ..."; "We also did extensive evaluation ..."; "Results of 200 downloads ... show ..."; "Additionally, our intent is ..."; "Furthermore, we plan ...". Past tense for finished work, present for findings, first person plural throughout.
- Templates: In this study, we evaluated {X} implemented as {Y}. Results of {n} downloads at each location over {t} show {Name} consistently has {better} than {A}. Additionally, our intent is to {A}. Furthermore, we plan to evaluate {X} over {other conditions}.
- Quotes: "Furthermore, we plan to evaluate the performance of TCP SEARCH implemented in the Linux kernel over other network environments" [P92]; "Current ongoing development of SEARCH algorithm is focused on refining the slow start exit strategy" [P92]
## B. Results reporting
- Figure intro, step by step: name figure and panel range with a verb of display, state the axis variables if new, then walk panels in order with the explanation attached. Example 1: "Figure 2(a-d) illustrates the behavior of TCP CUBIC with HyStart over a GEO satellite link during peak busy hours." [P66]. Example 2: "Figure 7 shows the results, where the x-axis is the RSSI measured by the client and the y-axis is the throughput" [P86].
- Statistic/number formats (each once): "(60-44)/60 = 0.27" [P53]; "peak is at 0.5 Hz" [P47]; "a median improvement of up to 3 seconds (14%)" [P59]; "The lines are mean values with the shading showing 95% confidence intervals around the mean." [caption 4]; "The shaded areas denote the standard error around the mean." [caption 9]; "nearly 20% of the SEARCH flows have no loss compared to only 5%" [caption 4b]; "strong signal strength (-53dBm)" [P88]; "approximately 2600 packets" [caption 9]; "up to 44% against well-known algorithms" [P10].
- Tense, person, hedging: results in present tense with the figure or system as subject ("SEARCH has fewer retransmitted packets"); before a number comes a qualitative claim and a figure pointer; after it comes an explanation ("because ..."). Hedges: "likely", "generally", "approximately", "almost always", "nearly identical".
- Number load: values live mostly in prose and caption paragraphs, none in tables; a typical results sentence carries 1-2 numbers; no inferential statistics. Most number-dense prose sentence: "Given the minimum RTT for a GEO connection of about 600 ms, this means the RTT cycle occurs about every 3.33 RTTs." [P47]
## C. Characteristic words
- "Thus," | "Thus, a window size of about 3.5 times the minimum RTT" [P47]
- "Unfortunately," | "Unfortunately, default implementations of TCP slow start" [P2]
- "However," | "However, without HyStart, TCP exits too late" [P1]
- "Unlike" | "Unlike TCP Cubic with HyStart disabled" [P69]
- "While" (concessive opener) | "While showing promise, BEST encounters challenges" [P9]
- "Additionally," / "Furthermore," | "Furthermore, we plan to evaluate" [P92]
- "Because" | "Because HyStart is designed for wired links" [P66]
- "Since" | "Since TCP exits slow start near capacity" [P69]
- "Note," | "Note, around 22 seconds, TCP enters a transient" [P72]
- "meaning" | "meaning there is a large, periodic cycle" [P47]
- "that means" | "that means the current delivered bytes is lower than expected" [P44]
- "approximately / about / roughly / around" | "exits slow start at roughly 0.04 seconds" [caption 9]
- "likely" | "likely due to the access point being shared" [P87]
- "generally" | "There is a general correlation" [P87]
- "propose / present / introduce" | "Kachooei et al [6] present the BEST algorithm" [P9]
- "(i.e., ...)" and "(e.g., ...)" | "(e.g., GEO satellites)" [P2]
- "premature / prematurely" | "premature exit from slow start" [P1]
- "congestion point" / "chokepoint" | "reaches the network congestion point" [P3]
- "strikes a favorable balance" | [P90]
- "Specifically," | "Specifically, the current delivered bytes should be twice" [P3]
## D. Against the reference profiles
- Mean sentence length | matches advisor | rough: many 25-40 word sentences, abstract sentence 4 about 50 words
- One-sentence paragraphs | matches advisor | rough: about 14 of 92 numbered units (P60, P61, P65, P73, P75 ...)
- "we" per 1k / "our" per 1k | matches advisor | rough: about 20 "we" and 20 "our" in about 4,500 words
- Past-tense verb share | matches advisor | present dominates: "propose", "show", "exits"; past only in setup
- Related work tense | matches advisor | "Jasim et al. [1] propose", "find that their approach"
- Own earlier work | matches advisor | "Our previous work on SEARCH first explored the algorithm"
- Subordinator-initial sentences | matches advisor | "Because", "Since", "Once", "If", "While" openers, about 12 of 150 sentences
- Transition-initial sentences | matches advisor (higher) | "Thus," "However," "Unfortunately," about 25 of 150
- "since" per 1k | matches advisor | 4 uses ("Since tracking individual segment delivery times")
- Oxford comma share | matches neither | mixed: "GEO, LEO, and 4G LTE" [P46] vs "GEO, LEO and 4G LTE" [P57]
- Spaced units | matches advisor | "36 MBytes", "70 MB", "600 ms", "0.5 Hz"; few per 1k
- Person noun | matches advisor | "other users traffic", "users connecting through guest"
- Descriptives | matches neither | only "mean values", "standard error", "95% confidence intervals"
- Effect sizes | matches advisor | none
- Caption style | matches neither | "GEO satellite measurement testbed." with period; "TCP Cubic Search Example" without; some paragraph captions
- Roadmap | matches neither | one sentence per section, not semicolon-joined
- Method sentence about the design | matches advisor | "We create a measurement testbed to evaluate SEARCH"
- Conclusion future work | matches advisor | "Additionally, our intent is to ..." / "Furthermore, we plan to ..."
- Nominalizations per 1k | matches advisor | "utilization", "variability", "implementation", "estimation", "comparison"
## E. If a writer with the student's habits imitated this paper
- They would write "Thirty-one participants" style headline N; this paper states counts of runs as digits ("200 downloads", "800 downloads per session") and has no human participants.
- They would use past tense for related work ("showed"); this paper uses present ("propose", "find", "present").
- They would put every definition in the figure paragraph and use short "players" prose; this paper uses "users" and CAPS-named constants with line numbers.
- They would report (M = ..., SD = ...) and dz with Bonferroni; this paper reports only mean with 95% CI or standard error in captions and ordinal comparisons in prose.
- They would use unspaced "ms" and many spaced units; this paper uses "600 ms", "36 MBytes" sparingly and spells out "seconds".
- They would write short, crisp sentences; this paper strings clauses with "that means", "meaning", "so", "since" in 30-word sentences.
- They would end captions with a final period; this paper mixes noun phrases without a period ("TCP Cubic Search Example") and long caption paragraphs.
- They would write a numbered contributions list or RQs; this paper has none and instead a one-sentence-per-section roadmap.
## F. Register and word choice
- Academic vocabulary (formal, non-topic): "curtails" ("curtails TCP’s ability to capitalize"); "capitalize on" ("capitalize on unused link capacity"); "preemptively" ("delay-based algorithms preemptively adjust"); "pronounced" ("particularly pronounced in high bandwidth-delay"); "overshoots" ("overshoots the link’s capacity"); "preclude" ("constraints preclude PEP usage"); "encapsulate" ("large enough to encapsulate meaningful link variation"); "prohibitive" ("prohibitive in terms of memory use"); "counteract" ("To counteract link latency variability"); "underpinnings" ("the theoretical underpinnings of this behavior"); "stabilization" ("to allow system stabilization"); "corresponds" ("how RSSI levels correspond to network performance"); "exhibit" ("may exhibit RTT fairness issues"); "comparable" ("comparable download times"); "mirrors" ("which mirrors common satellite user scenarios").
- Nominal style: "premature exit from the slow start phase" [P2]; "link utilization" [P1]; "latency variability" [P16]; "the computational load" [P17]; "the memory requirements" [P17]; "the delivery rate" [P3]; "sensitivity analysis" [P45]; "post-experiment analysis" [P64].
- Plain spots: "Note, because of the shared nature of satellite links" [P67]; "Thus, SEARCH would compute the normalized difference as zero." [P52]; "There is a general correlation between higher RSSI values and increased throughput." [P87].
- Verbs. (a) study/authors: propose, present, evaluate, implement, compare, illustrate, instrument, vary, observe, analyze. (b) data: show, exit, reach, increase, achieve, exhibit, indicate, require. Quotes: "we evaluated the SEARCH algorithm implemented as a congestion control module" [P91]; "We instrumented the TCP search module to report the kernel-level socket statistics." [P70]; "SEARCH has fewer retransmitted packets" [caption 4b]; "TCP with SEARCH strikes a favorable balance" [P90].
- One-sentence fingerprint:
  - "We call our approach the Slow start Exit At Right CHokepoint (SEARCH) algorithm." [P3]
  - "Unfortunately, this technique is not effective for networks with low RTT, such as Wi-Fi." [P89]
  - "The parameters in CAPS (Lines 1 - 5) are constants." [P33]
  - "Details can be found in our previous paper [8]." [P45]
  - "Additionally, our intent is to upstream SEARCH into the Linux mainstream kernel" [P92]
