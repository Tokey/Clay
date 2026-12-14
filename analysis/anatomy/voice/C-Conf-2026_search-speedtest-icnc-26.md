# Voice: Fast and Effective Bandwidth Estimation Using TCP Slow Start (C-Conf-2026_search-speedtest-icnc-26)
claypool_lab | 2026 | Proceedings of the International Conference on Computing, Networking and Communications (ICNC)
## A. Section by section
### Abstract
- Moves in order:
  - value claim: why accurate bandwidth estimation matters
  - problem: traditional speed tests need prolonged transfers
  - alternative: slow start plus an exit enhancement
  - evaluation set-up: SS+ against three tools over various access links
  - result: comparable accuracy, much less time and data
- Sentence shapes: "Accurately estimating available bandwidth ...", "Traditional "speed test" bandwidth ...", "As an alternative, we ...", "We evaluate this TCP ...", "Results show that the ...". Present tense, active, "we" once; 5 sentences; no numbers except "three"; one "(e.g., video streaming)".
- Templates:
  - {Doing X} helps {goal} and {goal} for {application class} (e.g., {example}).
  - As an alternative, we evaluate using {technique} as a {adjective} {tool}.
  - Results show that {system} achieves {property} comparable to {baseline}, while significantly reducing {A} and {B}.
- Quotes: "Results show that the SS+ achieves accuracy comparable to traditional methods" [P1]; "over various access links" [P1].
### Introduction
- Moves in order: importance claim [P2]; tool survey with limitation [P3]; proposal and mechanism [P4]; evaluation preview and headline result [P5]; roadmap [P6].
- Sentence shapes: "Accurate estimation of available ...", "Several tools are widely ...", "We propose a lightweight ...", "However, determining the capacity ...", "Fortunately, heuristics have been proposed ...", "We evaluate SS+ against ...". Present tense, active "we"; sentences of 20-45 words with parenthetical "(i.e., ...)" and dash asides; tool descriptions use present tense even for cited tools.
- Templates:
  - {Tool} [{n}] is a {adjective} {solution} that {action} and {action}.
  - While effective, these tools all rely on {X}, resulting in {cost}.
  - Fortunately, {fixes} have been proposed that aim to {goal}.
  - We evaluate {system} against {A}, {B}, and {C} across {n} {conditions}.
  - The remainder of this paper is organized as follows: Section {II} reviews {X}; ... and Section {VI} summarizes {Y}.
- Quotes: "We propose a lightweight alternative that leverages TCP slow start as a natural bandwidth probing mechanism." [P4]; "While effective, these tools all rely on sustained data transfers to saturate the link" [P3].
### Related work
- Moves in order: two-way split of the field [P7]; five cited-work paragraphs in series (FastBTS, FastUpBTS, CUP, SABES, then two measurement studies) [P8]-[P13]; positioning paragraph [P14].
- Sentence shapes: "Yang et al. [6] introduced ...", "Building on this, Li ...", "Song et al. [10] presented ...", "Ciaccia et al. [11] proposed ...", "They found that Speedtest's ...", "Despite advances in bandwidth ...". Past tense for cited work (introduced, proposed, presented, conducted, found); cited authors act; each paragraph 2-3 sentences; citation as "{Author} et al. [{n}]".
- Templates:
  - {Author} et al. [{n}] {verb} {Name}, a {adj} {thing} that {does X}.
  - {Name} {leveraged} {A} alongside {B} to {goal}.
  - Despite advances in {X}, existing {tools} often involve trade-offs between {a}, {b}, and {c}.
  - Our work takes a different direction by {-ing phrase}.
- Quotes: "Building on this, Li et al. [9] proposed FastUpBTS for efficient uplink testing." [P9]; "They argued for more context-aware and equityfocused interpretations" [P13].
### Methodology (system and testbed)
- Moves in order: section preview [P15]; mechanism explanation [P16]; SEARCH parameters [P17]; benefit [P18]; metric definitions [P19]-[P25]; server and fairness rationale [P26]; Speedtest limitation and reframing [P27]; scope [P28]; networks and client [P29]; run protocol [P30]; iperf3 settings [P31].
- Sentence shapes: "This section describes our ...", "TCP slow start provides a ...", "To improve the accuracy ...", "To ensure a fair ...", "Unfortunately, Ookla Speedtest does ...", "Each tool was executed ...", "Note that TCP segmentation ...". Mix of present (mechanism) and past (what we did, "we deployed", "we conducted"); passive for procedure ("tests were interleaved"); "we" for design choices; hardware spelled out with specifications.
- Templates:
  - To {goal}, we {verb} {X}.
  - Unfortunately, {tool} does not support {X}. As a result, {consequence}.
  - While we mitigated {concern} by {action}, some {issue} remains.
  - Despite these limitations, we include {X} because {reason}.
  - Each {unit} was executed {n} times per {condition} within {window}.
- Quotes: "Hosting all tools on the same machine eliminated variability due to server location, routing paths, and backend load" [P26]; "Also, Ookla's Speedtest inclusion in our experiments is a feature" [P27].
### Results
- Moves in order: roadmap of subsections [P32]; per-network reading of panel pairs [P33]-[P35]; "In summary" synthesis [P36]; accuracy definition and reference computation [P37]-[P39]; per-network CDF and table reading; "In summary" [P41]; trade-off counterexamples [P42]; verdict [P43].
- Sentence shapes: "Figures 1a and 1b focus ...", "Figure 1a shows that SS+ ...", "In contrast, NDT7 sends ...", "Speedtest, in contrast, exhibits ...", "Both NDT7 and LibreSpeed ...", "In summary, SS+ generally ...". Present tense for what the figure shows; "we" only in the accuracy method [P37], [P39]; tool names as subjects; sentences 12-30 words; ranges in digits.
- Templates:
  - Figure {N}{a} shows that {tool} {verb} in {range}, {comparative} than {tool}.
  - {Tool} shows {property}, with about {p}% of {items} {condition}.
  - In contrast, {tool} {verb} between {a}-{b} {unit}.
  - In summary, {finding}, but {caveat}.
  - These graphs reinforce that {system} generally offers {claim}.
- Quotes: "Figure 1b shows that SS+ consistently transmits less than 11 MB of data." [P33]; "Both NDT7 and LibreSpeed send slightly over 200 MB per test." [P35]; "All tools are considerably more accurate for the cable networks than either the GEO or 4G LTE networks." [P41].
### Discussion
- Moves in order: restated finding as capability [P44]; "key strength" of controlled environment with lesson on endpoints [P45]; use case passive measurement [P46]; extension to repeated probes [P47]; QUIC application [P48]; alternative exit rules plus future work [P49].
- Sentence shapes: "Our evaluation shows that ...", "A key strength of ...", "For some applications, SS+ ...", "Another extension to SS+ ...", "Another application for this ...", "Another consideration is that ...". Present and conditional ("could be", "would yield"); "this illustrates" style; examples introduced with "For example,".
- Templates:
  - A key strength of our study is {design feature}, which {benefit}.
  - Another {extension|application} {to X} could be to {action}.
  - Rather than {A}, {system} could be configured to {B}.
  - This modification would allow {system} to {benefit} without {cost}.
- Quotes: "in other words, the choice of endpoint matters for accurate bandwidth estimation." [P45]; "Another application for this work could be for QUIC." [P48].
### Limitations
- Moves in order: no separate section; Speedtest variability [P27], [P36]; absent statistics and visualizations as future work [P52]; hedged scope throughout.
- Sentence shapes: "Unfortunately, Ookla Speedtest ...", "As a result, Speedtest measurements ...", "While we mitigated these ...", "Additional visualizations, such as ...". Limits stated plainly with a mitigation, then converted into a benefit ("is a feature").
- Templates:
  - {Tool} may be subject to {variability} across runs, including {a}, {b}, or {c}.
  - Additional {analysis}, such as {X}, could further characterize {Y}.
- Quotes: "some server-induced variability remains inherent to Ookla's architecture" [P27].
### Conclusion and future work
- Moves in order: restatement of what the paper presents [P50]; quantified findings [P51]; future-work paragraph with five directions joined by "as well as", "Beyond", "also", "Finally" [P52].
- Sentence shapes: "This paper presents SS+, ...", "In contrast to traditional tools ...", "Results measuring performance via ...", "Future work includes testing ...", "Beyond TCP, SS+ can ...", "Finally, while our study ...". Present tense; "Our implementation uses"; future work mixes "includes", "may also", "could".
- Templates:
  - This paper presents {system}, a {adj} {thing} that {mechanism}.
  - {System} completes {tasks} up to {n}x faster and with {m}x lower {cost}.
  - Future work includes {A}, as well as {B}.
  - Finally, while our study focused on {X}, alternative {Y} could also be evaluated.
- Quotes: "SS+ completes tests up to 6× faster and with 10-20× lower data usage" [P51]; "Future work may also incorporate user-centric metrics" [P52].
## B. Results reporting
- Bring-in steps: (1) name the figure panels and network ("Figures 1a and 1b focus on the GEO satellite network."); (2) state the fastest tool first with a numeric range; (3) contrast with the slower tools in a single "In contrast" sentence; (4) close with the worst-overhead tools; (5) end with "In summary". Two examples: "Figures 1c and 1d present results for the 4G LTE network." [P34]; "Figure 1e shows SS+ completing all runs in under 1 second" [P35].
- Statistics and number formats used: range in seconds "5-16 seconds" [P33]; bound "less than 11 MB" [P33]; "about 25% of tests completing in about a second" [P35]; parenthetical means "(0.54)" [Table II intro]; "up to 6×" [P51]; "1.46 s for GEO (Viasat)" [P39]; "(0.35)" threshold [P17]; "within 10% of the other tools" [P51]; table-prose "mean errors below 0.1 for SS+ (0.04)".
- Tense, person and hedging: present tense for readings of figures; past for procedure; no "we" in readings; hedges "about", "generally", "typically", "frequently", "nearly all", "likely due to". Before a number: figure pointer and subject. After a number: an "in contrast" comparison or "making it the fastest tool by a wide margin" [P34].
- Number load: values live in prose (ranges) and in two tables (not extracted); typical sentence carries 1-3 numbers; no CIs. Most number-dense prose sentence: "Speedtest has about 60% of its estimates at about 1.0, with about 40% of the values uniformly distributed between 0 and 1.0." [P40]
## C. Characteristic words
1. "generally" - "SS+ generally sends less data" [P36]
2. "about" - "about 25% of tests" [P35]
3. "In summary," - "In summary, SS+ generally sends less data" [P36]
4. "In contrast," - "In contrast, NDT7 sends between 10-50 MB" [P33]
5. "Again," - "Again, NDT7 and LibreSpeed show the highest overhead" [P34]
6. "lightweight" - "a lightweight alternative" [P4]
7. "leverages / leveraging" - "leverages TCP slow start" [P4]
8. "overhead" - "incurs the highest overhead" [P33]
9. "significantly" - "significantly faster than Speedtest" [P33]
10. "typically" - "typically sending 12-25 MB" [P34]
11. "(i.e., ...)" - "(i.e., packet loss)" [P4]
12. "(e.g., ...)" - "(e.g., video streaming)" [P1]
13. "Another ..." - "Another application for this work" [P48]
14. "could" - "could be considered for SS+" [P49]
15. "Unfortunately," - [P27]
16. "While" - "While effective, these tools" [P3]
17. "the previously developed" - "the previously developed SEARCH algorithm" [P50]
18. "approach" - "an SS+ approach that combines the practicality of slow start" [P14]
19. "natural / naturally" - "naturally reveals the bottleneck capacity" [P14]
20. "comparable / comparably" - "perform comparably" [Fig. 2b intro]
## D. Against the reference profiles
- Related work tense | matches neither (past: "introduced", "proposed", "reached") though advisor-group papers use present | "Yang et al. [6] introduced FastBTS"
- Person noun | matches advisor (users, not "players"; "end-users and network operators") | "familiar to both end-users and network operators" [P27]
- Descriptives | matches advisor (no M/SD notation) | "mean error (0.54)" parentheses only
- Effect sizes | matches advisor (none) | no inferential stats at all
- Caption style | matches advisor mostly (noun phrase) but with final period | "Fig. 1: Distributions of download duration and bytes sent."
- Roadmap | matches advisor and student (one sentence, semicolon-joined) | "Section II reviews ...; Section III describes ...; and Section VI summarizes"
- Conclusion future work | matches student more ("Future work includes ... may also ... could") | "Future work may also incorporate user-centric metrics"
- Oxford comma | matches student (rough count: every list of 3+ checked has it) | "Linux, QUIC, and FreeBSD"
- Method sentence about the design | matches advisor ("We evaluate ... against ...") | "We evaluate SS+ against Ookla Speedtest, M-Lab NDT7, and LibreSpeed"
- Subordinator-initial sentences | matches advisor (rough: "While", "Since", "Despite", "Upon" starts, about 5 of 55 sentences) | "While effective, these tools all rely on sustained data transfers"
- Transition-initial sentences | matches advisor (rough: "However", "Fortunately", "Unfortunately", "Also", "Again", "In contrast", "In summary", about 12 of 160) | "Fortunately, heuristics have been proposed"
- Spaced units | matches student partly ("1.46 s", "10 MB", "3 GHz") | "0.08 s for 4G LTE"
- "ms" vs "milliseconds" | matches neither (neither appears; "seconds" spelled out) | "5-16 seconds"
- Definition before use | matches advisor (separate definition sentence/subsection before results) | metrics defined in III-B before IV [P19]-[P24]
- Own earlier work | matches advisor/student third-person (SEARCH cited as [7] in third person) | "the previously developed SEARCH algorithm [7]"
- "since" per 1k | matches student-low (about 1 use, "Since QUIC encrypts" [P48])
- "while" per 1k | matches either (rough 3 per 1k) | "while significantly reducing measurement time"
- Hedges per 1k | matches advisor (high, rough 12-15) | "generally", "about", "likely", "typically"
- Numbers per 100 words | matches advisor or lower in intro/related, higher in results (rough 3-4) | "5-16 seconds", "about 25%"
- Paragraph | matches advisor with several long single-source paragraphs; one-sentence paragraphs rare in body (P15, P18, P43)
## E. If a writer with the student's habits imitated this paper
1. They would call participants "players" and give N; here the "subjects" are tools and runs ("Each tool was executed 50 times").
2. They would write "(M = ..., SD = ...)" with dz; this paper uses only hedged ranges and a parenthetical mean "(0.54)".
3. They would write related work in past-tense, student-style sentences about authors; this paper keeps one cited work per paragraph, "{Author} et al. [{n}] {verb} {Name}, ..." in a two-to-three-sentence series.
4. They would define terms inside the figure paragraph; this paper defines B, bytes sent, duration and N in separate methods subsections.
5. They would use "ms" and spaced short units; this paper writes "seconds" in results and "s" only for RTT window sizes.
6. They would add Bonferroni-corrected tests; here there are none and the claim rests on "generally" and CDF shapes.
7. They would end the paper with "Future work could ..."; this one uses "Future work includes ... as well as ...", then "Beyond TCP ...", "Finally, ...".
8. They would give figure captions that contain readings; this paper puts the reading guide ("Better values ... left") in the body and keeps captions short plus a one-sentence "Lower values indicate more accurate bandwidth estimates."
## F. Register and word choice
- Academic vocabulary (15):
  - "leverages" - "leverages TCP slow start as a natural"
  - "inherent to" - "remains inherent to Ookla's architecture"
  - "mitigated" - "we mitigated these concerns"
  - "refinement" - "this SEARCH algorithm refinement (SS+)"
  - "overshoot" - "avoid overshoot"
  - "exceeds a threshold" - "exceeds a threshold (0.35)"
  - "disparities" - "infrastructure-driven disparities"
  - "augments" - "SEARCH augments slow start"
  - "incurs" - "LibreSpeed incurs the highest overhead"
  - "reinforce" - "These graphs reinforce that SS+"
  - "well-suited" - "making it well-suited for real-time applications"
  - "reflecting" - "reflecting their generally higher test durations"
  - "emulate" - "emulate the temporal coverage"
  - "subject to" - "may be subject to external variability"
  - "advocate" - "we advocate enhancing slow start"
- Nominal style (8): "accurate estimation of available bandwidth" [P2]; "measurement time and data usage" [P3]; "bandwidth estimation accuracy" [P41 area]; "the normalized absolute difference" [P37]; "temporal bias" [P30]; "congestion control decisions" [P2]; "estimation accuracy" [Fig. 3 intro]; "traffic behavior and delivery rate dynamics" [P30].
- Plain spots (3): "Unfortunately, Ookla Speedtest does not support private server deployment" [P27]; "Fortunately, heuristics have been proposed" [P4]; "Also, Ookla's Speedtest inclusion in our experiments is a feature" [P27].
- Verbs: (a) authors/study: evaluate, propose, leverage, deploy, conduct, compute, calculate, use, include, recorded. (b) data: show, complete(s), send(s), exhibit(s), cluster, achieve, perform(s), incur(s), present, reinforce. Four typical quotes: "we evaluate using TCP slow start" [P1]; "Figure 1a shows that SS+ completes in 5-16 seconds" [P33]; "NDT7 sends between 10-50 MB" [P33]; "LibreSpeed incurs the highest overhead" [P33].
- One-sentence fingerprint (5):
  - "We propose a lightweight alternative that leverages TCP slow start as a natural bandwidth probing mechanism." [P4]
  - "Despite these limitations, we include Ookla Speedtest in our evaluation because it is one of the most widely used" [P27]
  - "Figure 1b shows that SS+ consistently transmits less than 11 MB of data." [P33]
  - "In summary, SS+ generally sends less data and arrives at a bandwidth estimate faster than Speedtest, NDT7, and LibreSpeed." [P36]
  - "Another application for this work could be for QUIC." [P48]
