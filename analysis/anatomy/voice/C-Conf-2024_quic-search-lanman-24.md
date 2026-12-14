# Voice: Improving QUIC Slow Start Behavior in Wireless Networks with SEARCH (C-Conf-2024_quic-search-lanman-24)
claypool_lab | 2024 | Proceedings of the IEEE International Symposium on Local and Metropolitan Area Networks (LANMAN)
Note: Results text is scrambled in the extraction; unnumbered Section IV paragraphs are cited as [IV-a] (Fig 4/5), [IV-c] (Fig 6), [IV-d] (Fig 7/8), [IV-e] (Fig 9). Estimates are rough.
## A. Section by section
### Abstract
- Moves in order:
  - Context claim: the protocol is spreading.
  - Problem turn: "However," satellite RTTs block capacity discovery.
  - Existing method failure: exits too early or too late.
  - Proposed method: named, acronym expanded, mechanism in one clause.
  - Gap: shown for TCP, not yet for QUIC.
  - Contribution: design, implementation, public code.
  - Result: exits before loss in most cases, goodput up.
- Sentence shapes: opens "QUIC is increasingly being", "However, QUIC over satellite", "Standard slow start algorithms to", "The Slow start Exit At", "SEARCH has shown benefits", "This paper presents the". Present tense, active or "has shown"; actor is the protocol or the paper. 7 sentences, 18-45 words each, one long sentence of about 45 words. Numbers: none.
- Templates:
  - {Technology} is increasingly being deployed on {venue} as an alternative to {old}.
  - However, {tech} over {link} faces particular challenges as {factors} make it difficult to {goal}.
  - {Method} has shown benefits over {baseline} for {setting} but has yet to be implemented in {new}.
  - This paper presents the design and implementation of {method} in {library}, with the code publicly available.
- Quotes:
  - "QUIC is increasingly being deployed on the Internet as an alternative to TCP." [P1]
  - "SEARCH has shown benefits over traditional slow start for TCP connections but has yet to be implemented and evaluated in QUIC." [P1]
### Introduction
- Moves in order:
  - Define the protocol: origin, features, adoption share, why study it.
  - Characterize the link: RTT, bandwidth, BDP, TCP difficulty.
  - Existing workaround (PEP, Split TCP) and why encryption defeats it.
  - Mechanism background: slow start, overshoot, bufferbloat.
  - Contribution: implement, modify, contribute code, evaluate on a commercial link.
  - One-sentence roadmap.
- Sentence shapes: "QUIC is a relatively", "Satellites in Geostationary Equatorial", "A typical solution for", "Since QUIC is encrypted", "To address this issue, we", "The rest of this paper". Mostly present tense, "we" appears once in the contribution paragraph ("we implement", "We contribute"); otherwise impersonal technical subjects. Sentences about 20-35 words, heavy with parenthetical acronyms and ref brackets; en-dash clauses for asides.
- Templates:
  - {Link} have high baseline {metric} of about {value}, compared to {smaller value} for {contrast}.
  - Since {new property}, this solution is no longer feasible as {reason}.
  - To address this issue, we implement {method} [ref] in {system} to {goal}.
  - While {method} has been implemented and evaluated in {A}, it has yet to be shown to be effective for {B}.
  - The rest of this paper is organized as follows: Section {N} discusses {X}; Section {N} describes {Y}.
- Quotes:
  - "Studies of QUIC implementations over a wide range of network conditions are important for assessing and verifying behavior of the protocol." [P2]
  - "Since QUIC is encrypted, this solution is no longer feasible" [P4]
  - "We contribute the code to the open-source library as well as evaluate the implementation's performance" [P6]
### Related work
- Moves in order:
  - Evaluation studies of QUIC over GEO.
  - Congestion-control comparisons with a result clause.
  - ACK frequency work, joined by "Further,".
  - Slow-start replacements (Jump Start, Hybla, HyStart, HyStart++), each with a limitation.
  - SEARCH described, then "We implement" pivot.
- Sentence shapes: "Endres et al. [4] evaluate", "Martin and Khademi [10] compare", "Custura et al. [11] study", "Liu et al. [13] propose", "Ha and Rhee [15] propose". Present tense throughout; cited authors are subjects; 20-35 words; organization by topic cluster, not chronology. One-sentence-per-work, then one limitation clause after "though" or "but". The lab's own work (SEARCH, [8]) is cited in third person, "Ataei Kachooei et al. [8] propose".
- Templates:
  - {Author} et al. [ref] {evaluate|study|compare} {object} over {link}.
  - {Author} [ref] propose {Name}, a replacement for {phases}, though it suffers {problem}.
  - {Name} may perform well on {setting}, but can mistake {X} as {Y}.
  - {Author} et al. [ref] propose {Name}, {description}. We implement {Name} in {system}.
- Quotes:
  - "Liu et al. [13] propose Jump Start, a replacement slow start mechanism that bypasses the exponential growth phase" [P11]
  - "though their case study does not assess the algorithm's overall performance." [P11]
  - "Ataei Kachooei et al. [8] propose SEARCH, a modification to the slow start mechanism" [P14]
### Methodology / system
- Moves in order:
  - Algorithm idea and figure pointer, window size, exit rule.
  - Our modification, reasoned from the delay of two RTTs.
  - Implementation choice (Quicly, Qperf), forks.
  - Software refactor for modular slow start.
  - Configuration obstacle (max window) and the value chosen.
  - Emulated Docker testbed with hardware.
  - Real GEO testbed: server side, then client and gateway.
  - Measurement procedure and the three run sets.
- Sentence shapes: "During slow start, typical", "At its core, the", "One significant modification we", "Rather than duplicating a", "By default, Quicly initializes", "In our experiments, we", "After our Quicly implementation". Mixed: present for how the system works, "we + present" for design ("we select", "we extend"), "we + past" or passive past for testing ("we performed", "were performed", "Runs were capped"). Paragraphs of 80-150 words (long), 4-7 sentences; many numbers and hardware specifics, parenthetical glosses "(i.e., 18 MBytes)".
- Templates:
  - At its core, the {Name} algorithm uses this idea by {mechanism}.
  - Rather than {obvious option}, we refactored the {code} to support {goal}.
  - By default, {system} initializes {parameter} to {value}. In our experiments, we set it to {value}.
  - After our {system} was validated, we performed tests over a real {link} to assess {X}.
  - Runs were capped at {time} and alternated between {A} and {B}.
- Quotes:
  - "Rather than duplicating a single congestion control algorithm and adding our slow start modification into it, we refactored the Quicly code" [P28]
  - "Quicly is actively deployed and has been utilized for previous QUIC research." [P27]
  - "Three sets of runs are analyzed: 1) 20 hours, from a Sunday night to a Monday afternoon;" [P33]
### Results / analysis
- Moves in order:
  - Behavior walk-through in the quiet Docker case (axes, exit, loss).
  - Anomaly report and exclusion rule; dataset table pointer.
  - Median and quartile curves with MB landmarks.
  - Median savings, then percent improvement.
  - Distribution view (CDF) with shares 45/40/15.
  - Final comparison: CWND reduction vs ECN-style reduction.
- Sentence shapes: "Figure 4 depicts the", "The x-axis is the", "Prior to delivering 130", "At approximately 135 MB, the", "The greatest separation occurs", "Finally, we present analysis". Present tense, active, figure or algorithm as subject ("Figure 6 compares", "SEARCH provides benefit"); "we" rare (only "we present", "we define"). Sentences 18-35 words, causal "as" and "since" clauses explaining the data; 2-4 numbers per sentence.
- Templates:
  - Figure {N} depicts {what} in {setting}. The x-axis is {var} and the y-axis {var}.
  - Prior to {landmark}, {A} and {B} perform nearly identically, as {reason}.
  - The greatest separation occurs at {landmark}, as {X} reaches about {value}.
  - {Number word} percent ({N}%) of runs have no significant difference in {metric}.
  - By {action}, {Method} is able to {benefit} that should be closer to {target}.
- Quotes:
  - "The greatest separation occurs at 160 MB, as the median time saved by SEARCH reaches about 3s." [IV-c]
  - "There is no benefit to goodput before this point" [P34]
  - "The percentage improvement over the baseline is shown in Figure 8, and peaks at a 14%" [IV-d]
### Discussion
- absent; interpretation is folded into Analysis sentences and the Limitations paragraph [P37].
### Limitations and future work
- Moves in order:
  - Negative scope statement (no competing flows).
  - "Future work could" list of conditions (BBR, TCP, other links).
  - Side-finding recommendation about Quicly defaults.
- Sentence shapes: "This work does not", "Future work could study", "Similarly, SEARCH in QUIC", "Our Docker testbed findings", "We recommend that Quicly". Present tense, modal "could", active "we recommend"; two short paragraphs, 40-60 words.
- Templates:
  - This work does not analyze {X}. Future work could study how {Y} behaves when {condition}.
  - Similarly, {Y} could also be studied over {other settings}.
  - We recommend that {behavior} be studied to better apply {remedy}.
- Quotes:
  - "This work does not analyze the behavior of SEARCH in QUIC with competing flows." [P36]
  - "We recommend that Quicly (and QUIC as a whole) behavior as it relates to the maximum window parameter be studied" [P37]
### Conclusion
- Moves in order:
  - Restate contribution ("presents an implementation").
  - What was built ("We extended ... implemented").
  - Validation result on the emulated link.
  - Headline number on the commercial link.
- Sentence shapes: "This work presents an", "We extended the Quicly", "Evaluation over an emulated", "Evaluation over a commercial". One paragraph, 4 sentences, mostly 20-30 words, past for build, present for findings; one number cluster at the end.
- Templates:
  - This work presents {contribution}. We extended {X} to support {Y} and implemented {Z} as one such module.
  - Evaluation over {link} shows {Method} can improve {metric} by about {value} ({pct}%) compared to {baseline}.
- Quotes:
  - "Evaluation over a commercial GEO satellite link shows SEARCH can improve median download time by about 3 seconds (14%)" [P38]
  - "We extended the Quicly open-source library to support generalized slow start modules" [P38]
## B. Results reporting
- Figure or table is brought in by a verb of showing in the same sentence ("Figure 4 depicts", "Table II lists"), then axes are named, then landmark x-values are read with the effect, then a cause is given with "as" or "since".
  - Example 1: "The x-axis is the time in seconds since the download starts and the y-axis the throughput computed in 500 ms intervals." [IV-a]
  - Example 2: "At approximately 135 MB, the median run without SEARCH begins deviating from the median run with SEARCH enabled" [IV-c]
- Statistic and number formats, one each:
  - Percent in parentheses after a quantity: "about 3 seconds (14%)" [P38]
  - Number word plus numeral: "Fourty-five percent (45%) of runs" [IV-e]
  - Unspaced seconds: "reaches about 3s" [IV-c]
  - Spaced units: "a 300 ms one-way delay" [P30]
  - Decimal parameter: "CUBIC defines β=0.3" [P35]
  - Multiplier: "set to a size of 3.5x the initial RTT" [P15]
  - Quartile pair: "the median, 25%, and 75% time quartiles" [IV-c]
  - Enumerated sets: "1) 20 hours, from a Sunday night to a Monday afternoon;" [P33]
  - No means, SDs, p values, CIs or effect sizes.
- Tense, person, hedging: present tense for what figures show, active with figure as subject; "we" almost absent in results. Hedges: "about", "approximately", "nearly identically", "several seconds", "should be closer". Before a number: a landmark or setting ("At approximately 135 MB"); after a number: an explanation clause ("as SEARCH does not modify the behavior of standard slow start").
- Number load: values live in prose and figures; tables hold run counts only (Tables I-III); a typical results sentence carries 1-3 numbers. Most number-dense prose sentence: "Fourty-five percent (45%) of runs have no significant difference in the time to download the 150 MB" [IV-e] (and the Section III sentence "The router is configured with Linux traffic control (tc) to implement a 150 Mbit/s link with a 300 ms one-way delay" [P30]).
## C. Characteristic words
1. "typically" - "typically before packet loss occurs" [P15]
2. "approximately" / "about" - "about 600 milliseconds (ms)" [P3]
3. "Further," - "Further, QUIC encrypts all communications" [P2]
4. "Similarly," - "Similarly, SEARCH in QUIC could also be studied" [P36]
5. "Finally," - "Finally, we present analysis comparing" [P35]
6. "However," - "However, since SEARCH is general-purpose" [P6]
7. "Thus," - "Thus, the number of bytes excess" [P16]
8. "since" - "since it shares many similarities with TCP" [P3]
9. "as" (causal) - "as SEARCH does not modify the behavior" [IV-c]
10. "though" - "though it suffers the same chokepoint overshoot problem" [P12]
11. "while" - "While SEARCH has been implemented and evaluated in TCP" [P6]
12. "baseline" - "improving goodput compared to the baseline" [P1]
13. "propose" - "Ha and Rhee [15] propose HyStart" [P13]
14. "implement" - "we implement a new slow start algorithm" [P6]
15. "(i.e., ...)" - "(i.e., baseline minus SEARCH)" [IV-d]
16. "such as" / "(e.g., ...)" - "other congestion controllers (e.g., BBR)" [P36]
17. "can" / "could" - "SEARCH can improve median download time" [P38]
18. "shown in Figure N" - "shown in Figure 2" [P30]
19. "as well as" - "as well as evaluate the implementation's performance" [P6]
20. "limited by" / "capacity" - "limited by the link capacity" [P15]
## D. Against the reference profiles
Mean sentence length | matches advisor | roughly 24-26 words per sentence in prose (about 40 sentences sampled), near 22.8 or above
Paragraph | matches neither | Method paragraphs 100-150 words, Related Work 30-60 words; mean about 80-90 words
One-sentence paragraphs | matches neither | none in the body; Limitations and Conclusion paragraphs have 2-4 sentences
"we" per 1k | matches advisor | about 14 uses in roughly 2,700 words (about 5 per 1k, rough)
"our" per 1k | matches neither | about 8 uses: "our implementation", "our Docker testbed" (about 3 per 1k)
Past-tense verb share | matches advisor | related work present; procedure passive past ("were performed") in about 6 sentences only
Present-tense verb share | matches advisor | most sentences present ("propose", "shows", "depicts")
Related work tense | matches advisor | "evaluate", "propose", "compare", "show" [P8-P14]
Own earlier work | matches advisor | "Ataei Kachooei et al. [8] propose SEARCH" [P14]
Hedges per 1k | matches advisor | "typically", "about", "approximately", "may", "can" about 30 in 2,700 words (rough)
Subordinator-initial sentences | matches advisor | "Since QUIC is encrypted", "While SEARCH has been", "After our Quicly" about 7 of 70 sentences
Transition-initial sentences | matches advisor | "Further,", "However,", "Thus,", "Finally,", "Similarly," about 6 of 70
"since" per 1k | matches advisor | about 5 uses in roughly 2,700 words (about 1.8 per 1k)
"while" per 1k | matches advisor | 3 uses (about 1 per 1k)
Citation rate per 1k | matches advisor | about 25 bracketed refs in 2,700 words (about 9 per 1k, citation-heavy)
Oxford comma share | matches student | "BBRv1, BBRv2, and CUBIC"; "CUBIC, BBR, and other"
Spaced units per 1k | matches student | "150 Mbit/s", "300 ms", "36 MB", "144 Mb/s", "60 seconds"
"ms" / "milliseconds" | matches neither | "milliseconds (ms)" once then "ms"
Decimals per 1k | matches advisor | few decimals ("3.5x", "0.35", "β=0.3")
Headline N | matches advisor | "Fourty-five percent (45%) of runs" mirrors "Thirty-three (33) users" pattern
Person noun | matches neither | endpoints, hosts, servers, operators; no users or players
Descriptives | matches advisor | medians and quartiles, no M/SD notation
Effect sizes | matches advisor | none
Caption style | matches student | fragments with final period: "GEO satellite testbed used for performance evaluation."
Definition before use | matches student | acronyms defined inline in the same sentence, e.g. "round-trip times (RTTs)"
Conclusion future work | matches student | "Future work could study how SEARCH in QUIC behaves" [P36]
Roadmap | matches advisor | one semicolon-joined sentence [P7]
Method sentence about the design | matches advisor | "we implement a new slow start algorithm called ..." [P6]; "we refactored the Quicly code" [P28]
Nominalizations per 1k | matches advisor | "implementation", "congestion", "connection", "modification", "evaluation" very frequent
Numbers per 100 words | matches advisor | dense in Methodology, sparse in Introduction and Limitations
## E. If a writer with the student's habits imitated this paper
1. They would write "our study" or "we designed and executed"; this paper writes "This paper presents", "This work presents", and "we implement".
2. They would use past tense for related work ("found", "showed"); this paper uses present ("propose", "evaluate", "show").
3. They would write "players" or "participants"; this paper has "endpoints", "hosts", "server", "client", "operators".
4. They would add effect sizes and test statistics; this paper reports medians, quartiles and percent with no tests.
5. They would define a metric in a separate sentence before the figure paragraph; this paper explains inside the figure paragraph ("The x-axis is ...").
6. They would write short hedged sentences and many "Next," transitions; this paper uses 25-35-word sentences with "as" and "since" clauses.
7. They would use "while" for contrast; this paper uses "though", "but", and "as" for contrast and cause.
8. They would put units as "ms" throughout; this paper spells "milliseconds (ms)" first and mixes "9s", "9 s", "Mb/s", "Mbit/s".
## F. Register and word choice
- Academic vocabulary (formal non-topic words):
  1. "exacerbates" - "which exacerbates the impact of packet loss" [P5]
  2. "amortized" - "is amortized by the congestion avoidance phase" [P34]
  3. "preempts" - "This preempts the congestion controller" [P29]
  4. "stifling" - "stifling the sending rate" [P29]
  5. "decouples" - "decouples the slow start phase from the congestion avoidance phase" [P28]
  6. "mirroring" - "mirroring the ACK-driven loss detection" [P3]
  7. "bypasses" - "bypasses the exponential growth phase" [P11]
  8. "ascertain" - "unable to ascertain the cause" [IV-a]
  9. "amortized" aside, "feasible" - "no longer feasible" [P4]
  10. "overshoot" - "slow start overshoot" [P5]
  11. "premature" - "premature exits from slow start" [P13]
  12. "deviation" - "detect deviation between sending and delivery rates" [P14]
  13. "relevant" - "remain relevant for analysis with QUIC" [P3]
  14. "substantially" - "perform substantially better than CUBIC" [P9]
  15. "utilize" - "utilize the slow start function pointer" [P28]
- Nominal style:
  - "the design and implementation of SEARCH" [P1]
  - "Evaluation over an emulated GEO satellite link" [P38]
  - "the implementation of SEARCH in QUIC" [P3 region, P38]
  - "congestion control implementations" [P3]
  - "middlebox intervention" [P4, "without the possibility of middlebox intervention"]
  - "the possibility of middlebox intervention" [P4]
  - "SEARCH CWND reduction" [P35]
  - "Queue management" ("Active Queue Management") [P32]
- Plain spots:
  - "In our experiments, we set the maximum window parameter to 256 MB" [P29]
  - "Runs were capped at 60 seconds" [P33]
  - "Quicly is actively deployed" [P27]
- Verbs:
  - (a) study or authors do: implement, propose, evaluate, compare, present, select, extend, refactor, perform, record.
  - (b) data show: show, depict, compare, list, reach, peak, deviate, perform, exit, improve.
  - "we implement a new slow start algorithm called Slow start Exit At Right CHokepoint (SEARCH)" [P6]
  - "we record time taken to download a number of bytes" [P33]
  - "Figure 7 depicts the median time savings (i.e., baseline minus SEARCH) by enabling SEARCH" [IV-d]
  - "SEARCH provides benefit by reducing the download time of files over 125 MB" [IV-d]
- One-sentence fingerprint:
  1. "SEARCH has shown benefits over traditional slow start for TCP connections but has yet to be implemented and evaluated in QUIC." [P1]
  2. "Since QUIC is encrypted, this solution is no longer feasible as endpoints are cryptographically verified during the handshake" [P4]
  3. "One significant modification we make to the SEARCH algorithm as it was previously published is as follows." [P16]
  4. "Prior to delivering 130 MB, SEARCH and the baseline perform nearly identically, as SEARCH does not modify the behavior of standard slow start." [IV-c]
  5. "This work does not analyze the behavior of SEARCH in QUIC with competing flows." [P36]
