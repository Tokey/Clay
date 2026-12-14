# Voice: TCP CUBIC versus BBR on the Highway (C-Conf-2018_driving-bbr)
claypool_lab | 2018 | Proceedings of the Passive and Active Measurement Conference (PAM)
## A. Section by section
### Abstract
- Moves in order: context: technology and features; gap: understanding missing; approach: "we conduct a detailed measurement study"; result: similarity in throughput, difference in delay.
- Sentence shapes: "4G Long Term Evolution (LTE)", "These challenges have led to", "To further understanding, we", "Our results show CUBIC". Present tense, "we" and "our results"; 20-45 words; parentheses define acronyms.
- Templates:
  - {Technology} present{s} new features of {X} together with {Y}.
  - To further understanding, we conduct a detailed {study type} comparing {A} with {B}.
  - Our results show {A} and {B} generally have {X}, but {B} has significantly {Y}.
- Quotes: "Our results show CUBIC and BBR generally have similar throughputs, but BBR has significantly lower self-inflicted delays than CUBIC." [P1]
### Introduction
- Moves in order: importance claim; "unfortunately" gap with cited prior; consequence; second gap ("Moreover"); approach with route and miles; numbered results; roadmap.
- Sentence shapes: "Access between urban towers is", "While studies have helped", "This lack of knowledge", "To better understand TCP", "Our traces include", "The rest of paper". Present tense, "we", long sentences with parenthetical examples "(e.g., ...)".
- Templates:
  - While studies have helped to better understand {X} [refs], unfortunately, there has been little research on {Y}.
  - This lack of knowledge makes {task} difficult and slows {progress}.
  - To better understand {Y}, we collect {data} while {activity}.
  - Our results show that: 1) {a}; 2) {b}; ... 6) {f}.
  - The rest of paper is organized as follows: Section {n} {verb}s {x}; ...
- Quotes: "This lack of knowledge makes modeling and simulating TCP over LTE networks difficult" [P2]; "Our traces include physical and medium access control layer measurements" [P3]
### Related work
- Moves in order: cluster of prior studies each with a limitation; closest work with simulation caveat; differentiation and confirmation opportunity.
- Sentence shapes: "Huang et al. [5] studied", "Xiao et al. [12] measured", "Merz et al. [7] conducted", "Most closely related to our study", "Although they used", "Our work differs from". Past tense for what authors did, present for "their results show/confirm"; third person; named author + et al. + bracket.
- Templates:
  - {Author} et al. [{n}] {studied} {topic}.
  - While their results {show} {x}, {limitation}.
  - Although they used {X}, their {Y} makes it difficult to determine {Z}.
  - Our work differs from the above by providing {contribution}.
- Quotes: "Merz et al. [7] conducted a measurement study focusing on the performance of LTE in high-speed conditions" [P6]; "Plus, we have an opportunity to confirm some of the simulated results" [P8]
### Methodology
- Moves in order: define the three CCAs; when/where; hardware; configuration deviations; software and logging; phone; band choice; test suite; route and speed.
- Sentence shapes: "Our study focuses on", "We perform measurements on", "All three servers are", "The client smart phone is", "Since no U.S. carrier", "Our measurement test suite contains". Present tense, active "we"/"our", spec-dense with units, i)/ii) enumerations, a "Note," aside.
- Templates:
  - Our study focuses on {N} {items}: {list}.
  - We {enable} {setting} on {server} only (such settings are not known to impact {X}).
  - All {params} are set to default, except for {n}: i) {a}; and ii) {b}.
  - Since {reason}, the {device} is {configuration} for this study.
  - Each iteration {does a}, pauses {t}, and then {does b}.
- Quotes: "Note, the three servers are dedicated to our performance study" [P18]; "In total, one test suite run takes about 1 hour" [P21]
### Results or analysis
- Moves in order: define metric/axes; show figure; read pattern ("From the figure"); numbers; compare to prior work "For comparison"; hedge with "suggesting".
- Sentence shapes: "Figure 4 shows a", "The x-axis is", "From the figures, BBR", "CUBIC, on the other hand,", "At the highest, BBR achieves", "For the full downloads". Present tense for figures; past for the single trial ("Both trials had"); active with the figure or algorithm as subject, not "we"; medium-length with parenthetical clarifications.
- Templates:
  - Figure {n} shows {chart} of {var}. The x-axis is {a}, and the y-axis is {b}.
  - From the figure, {A} {verb}s {x}, suggesting {interpretation}.
  - {A}, on the other hand, {verb}s {y}.
  - For comparison, {Author} et al. [{n}] report {value}, showing {inference}.
  - For {condition}, {A} has {x} ({v1} versus {v2}).
- Quotes: "From the figure, throughput correlates strongly with SINR." [Fig 9 block]; "For the 1 MB download, BBR has a slightly higher median delay (50 ms versus 25 ms)" [P47]
### Discussion
- absent as a separate section; interpretations are inline in results ("suggesting", "which should further aid BBR's RTT measurements" [P48]).
### Limitations
- absent as a section; scattered hedges and a scope note ("making it difficult to determine how well their results match" [P7], about others). Future work: "We leave more detailed analysis ... as future work." [Fig 10 block]
### Conclusion
- Moves in order: "This paper presents" summary with scale; novelty claim; results recap; implications (bufferbloat vs. buffering); data usefulness.
- Sentence shapes: "This paper presents the", "While driving 800 miles", "Analysis shows the driving", "Since large buffers can", "However, buffering allows", "The data from this study". Present tense, "this paper" as actor, long.
- Templates:
  - This paper presents the first of its kind {study} comparing {A} and {B} under {condition}.
  - To the best of our knowledge, not only is this the first {X}, but is also the first {Y}.
  - Analysis shows {finding}, but {caveat}.
  - The data from this study should be helpful for future {models} that further develop {protocols}.
- Quotes: "Since large buffers can lead to "bufferbloat" and degrade TCP performance" [P53]; "Performance metrics include throughput, round-trip time, and retransmissions" [P51]
## B. Results reporting
- Figure intro: define what is plotted, axes, series, then read. Example 1: "Figure 4 shows a histogram of the downlink modulations used for different SINRs." [P26] Example 2: "For a core measure of performance, Figure 6 shows the cumulative distribution of TCP throughputs over all trials" [P30]. Then "From Figure 6 and Table 1, the throughput ranges considerably" [P31].
- Statistics formats:
  - "Table 1 summarizes the means, standard deviations, medians and 95% confidence intervals (CI) of the means." [P30]
  - "median less than 1% versus about 5-10%" [P4]
  - "Q1 (the first quartile) at about 7 Mbps and Q3 (the third quartile) at about 20 Mbps" [P31]
  - "the overlapping confidence intervals mean the measured difference is not statistically significant" [P50]
  - "about 50% higher in both cases" [P50]
  - "2x to 25x greater throughputs" [P34]
  - "(50 ms versus 25 ms)" [P47]
- Tense, person, hedging: present tense for what figures show; "we" rarely in results; hedges "suggesting", "likely", "possibly", "should", "may not". Before a number: "about", "around", "slightly more than". After: a comparison or "suggesting ...".
- Number load: values mostly in prose and a single Table 1; typical results sentence carries 1-3 numbers. Most dense: "The BBR flow averaged 45 Mbps and the CUBIC flow averaged 36 Mbps." [P28]; also "Nguyen et al. [8] only report a throughgput of 2-4 Mbps when simulating vehicle mobility in ns-3" [P34]
## C. Characteristic words
1. "For comparison" - "For comparison, Nguyen et al. [8] only report" [P34]
2. "suggesting" - "suggesting comparable performance" [P34]
3. "on the other hand" - "CUBIC, on the other hand, exits" [P29]
4. "From the figure(s)" - "From the figures, BBR transmits aggressively" [P29]
5. "significantly" - "significantly fewer duplicate ACKs" [P48]
6. "generally" - "generally have similar throughputs" [P1]
7. "about / around" - "about 8 hours and 400 miles" [P3]
8. "Although / While" - "Although their results confirm" [P6]
9. "Plus," - "Plus, we have an opportunity" [P8]
10. "Moreover" - "Moreover, the new" [P2]
11. "unfortunately" - "unfortunately, there has been little" [P2]
12. "Since" (reason opener) - "Since no U.S. carrier provides" [P20]
13. "Note," - "Note, the three servers are dedicated" [P18]
14. "e.g." parenthetical - "(e.g., signal strength and tower handover)" [P3]
15. "i) / ii)" enumeration - "i) Ethernet transmission queue size" [P15]
16. "most" / "mostly" - "mostly ranging from 40-80 milliseconds" [P4]
17. "should" (soft prediction) - "which should further aid" [P48]
18. "to the best of our knowledge" [P51]
19. "the story is reversed" [P50]
20. "versus" - "BBR versus CUBIC" [P34]
## D. Against the reference profiles
- Mean sentence length | matches neither clearly | many 30-45-word sentences in intro and methods (rough impression)
- Related work tense | matches advisor | "investigated ... Although they used"; "report", "measure" in present [P34]
- Own earlier work | no evidence
- "we" per 1k | matches advisor | "we collect", "we perform", "we enable"; "our" frequent (our servers, our study)
- Hedges | matches advisor | "suggesting", "likely", "possibly", "may not"
- Subordinator-initial sentences | matches advisor | "Since no U.S. carrier...", "While 3GPP standards...", "Although they used...", about 8 of ~55 paragraphs open so
- Transition-initial sentences | matches advisor | "However,", "Moreover,", "Plus,"
- "since" per 1k | matches advisor | at least 3 uses ("Since 90% of flows", "Since large buffers")
- "while" per 1k | matches advisor | "while driving", "While their results"
- Oxford comma | matches advisor (mixed) | "throughput, round-trip time, and retransmissions" [P51] but "means, standard deviations, medians and 95%" [P30]
- Spaced units | matches student (spaced) | "45 Mbps", "80 ms", "1 MB"; also "20dB" unspaced
- ms vs milliseconds | matches advisor | "40-80 milliseconds" in abstract; "80 ms" in body
- Headline N | no participants
- Person noun | matches advisor | "end users", "users" ("mobile users")
- Descriptives | matches neither | table-based mean/SD/CI, no "M =" in prose
- Effect sizes | matches advisor | none
- Caption style | matches advisor | "Driving Route", "SINR Distribution", no final period
- Definition before use | matches advisor | "(the first quartile)", "bytes in flight (the as-yet unacknowledged transmitted bytes)" inline
- Conclusion future work | matches neither | no conclusion future-work sentence; one "We leave ... as future work" elsewhere
- Roadmap | matches advisor | one sentence, semicolons [P5]
- Method sentence about the design | matches advisor | "we conduct a detailed measurement study comparing"
- Nominalizations | matches advisor | "congestion control", "bottleneck bandwidth estimation", "differentiation", "utilization" (rough)
- Numbers per 100 words | matches neither | number-dense in methods (rough)
## E. If a writer with the student's habits imitated this paper
1. They would write "participants" or "players"; this paper has no humans and uses "users"/"end users".
2. They would report "(M = ..., SD = ...)" and tests with dz; this paper uses a table and CI-overlap significance.
3. They would put the definition inside the figure paragraph; this paper defines inline in parentheses or in methods.
4. They would use past tense in related work ("found", "showed"); this paper uses "studied" then present "their results show".
5. They would end the conclusion with "Future work could ..."; this paper ends with implications and no future-work sentence.
6. They would use short sentences; this paper uses long, clause-laden sentences with "(e.g., ...)" parentheses.
7. They would write "ms" everywhere and decimals; this paper uses "milliseconds" in the abstract and round approximations "about", "around".
8. They would add captions as fragments with periods; this paper uses title-case noun phrases without a period, and often "Dist.", "Tput.".
## F. Register and word choice
- Academic vocabulary:
  1. "utilize" - "unlikely to fully utilize the radio link" [P29]
  2. "equitable" - "allowing for an equitable comparison" [Fig 3 block]
  3. "aggressively" - "BBR transmits aggressively" [P29]
  4. "depict" - "Figures 12 and 13 depict CDFs" [P46]
  5. "correlated with" - "correlated with higher-layer TCP performance" [P3]
  6. "comparable" - "perform comparably with each other" [Fig 11 block]
  7. "considerably" - "ranges considerably" [P31]
  8. "insignificant" - "is likely insignificant" [Fig 10 block]
  9. "serially" - "serially downloads a 20 MB file" [P21]
  10. "accommodate" - "to accommodate GTP headers" [P15]
  11. "illustration" - "For illustration" [P28]
  12. "exits from" - "exits from slow start early" [P29]
  13. "aggregate" - "radio conditions on aggregate" [Fig 3 block]
  14. "differentiation" - "this lack of differentiation" [Fig 3 block]
  15. "valuable" - "provide valuable mobility performance data" [P3]
- Nominal style:
  1. "the effectiveness of TCP congestion control algorithms" [P1]
  2. "the performance of TCP over LTE" [P6]
  3. "modeling and simulating TCP over LTE networks" [P2]
  4. "the impact of handovers on TCP performance" [Fig 10 block]
  5. "bottleneck link capacity estimation algorithms" [P43]
  6. "the modulation (or encoding scheme) selection in LTE" [P26]
  7. "physical and medium access control layer analysis" [P6]
  8. "RTT-based bandwidth estimation" [Fig 8 block]
- Plain spots: "Plus, we have an opportunity to confirm" [P8]; "the story is reversed" [P50]; "So, one testbed server runs CUBIC on a 3.19.0-25-generic kernel" [P12].
- Verbs: (a) authors: conduct, collect, perform, focus, compare, enable, analyze, present, leave, calculate. (b) data: show, achieve, report, have, experience, correlate, depict, suggest, confirm, differ.
  - "we conduct a detailed measurement study" [P1]
  - "BBR achieves slightly more than 44 Mbps" [P34]
  - "Figure 14 shows the distribution of duplicate ACKs" [P48]
  - "our results confirm metropolitan LTE measurements by Huang et al. [5]" [Fig 8 block]
- One-sentence fingerprint:
  1. "Our work differs from the above by providing comparative TCP performance in a highway driving scenario" [P8]
  2. "CUBIC, on the other hand, exits from slow start early in the download (around 0.5 seconds)" [P29]
  3. "Note, the three servers are dedicated to our performance study" [P18]
  4. "the overlapping confidence intervals mean the measured difference is not statistically significant." [P50]
  5. "This paper presents the first of its kind measurement study comparing TCP CUBIC (x2) and BBR" [P51]
