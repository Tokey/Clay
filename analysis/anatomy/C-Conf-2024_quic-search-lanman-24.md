# Anatomy: Improving QUIC Slow Start Behavior in Wireless Networks with SEARCH (C-Conf-2024_quic-search-lanman-24)
Note on the source text: the extraction scrambles the Results section. Only [P34] and [P35] are numbered paragraphs; the rest of Section IV sits unnumbered under "CAPTIONS (as extracted)" and is cited below as [IV-a] to [IV-g] in reading order (a = Fig 4/5 paragraph, b = Table II line, c = Fig 6 paragraph, d = Fig 7/8 paragraph, e = Fig 9 paragraph). The algorithm listing [P17]-[P26] is pseudocode debris.
## 1. Study type and thinking process
- Study type: system/implementation + measurement study (network experiment on an emulated and a real GEO satellite link). No human participants.
- Research questions / goals (verbatim if stated, else inferred and marked "inferred"):
  - Goal (stated): "This paper describes our SEARCH implementation in an open-source QUIC library" [P6]
  - Goal (stated): "We contribute the code to the open-source library as well as evaluate the implementation's performance compared to baseline" [P6]
  - Inferred RQ1: does SEARCH, ported to QUIC, exit slow start before packet loss on a long fat link?
  - Inferred RQ2: does exiting early improve goodput / download time over a commercial GEO link?
  - Inferred RQ3: does lowering CWND by only the excess bytes beat a CUBIC-style beta reduction at exit?
  - No numbered RQs, no hypotheses.
- Motivation chain:
  - Context: QUIC is new, widely used (about 30% of web traffic) and runs in userspace over UDP [P2].
  - Problem: GEO links have about 600 ms RTT and BDPs in the megabytes, so slow start overshoots or exits early [P3, P5].
  - Gap 1: PEP / Split TCP no longer works because QUIC is encrypted [P4].
  - Gap 2: SEARCH is evaluated in TCP only; "it has yet to be shown to be effective for QUIC" [P6].
  - This paper: implement SEARCH in Quicly, modify its exit (CWND reduction), contribute code [P6, P16].
  - Approach: Docker emulated link to validate, then a Viasat GEO link, runs alternating SEARCH vs baseline [P30-P33].
  - Findings: SEARCH exits before loss; median download time improves by about 3 s (14%) [P38].
  - Implications: Quicly defaults (max window) hurt high-BDP links; study the max-window parameter [P37].
- Design decisions with stated justification:
  - Modular slow start in Quicly | avoid duplicating a controller, decouple phases | "Rather than duplicating a single congestion control algorithm" [P28]
  - Sliding window of 3.5x initial RTT | reduce jitter impact | "to reduce the impact of jitter" [P15]
  - Reduce CWND by excess bytes | SEARCH is two RTTs late and knows the deviation | "the number of bytes excess added to the congestion window (CWND)" [P16]
  - Max window set to 256 MB | Quicly default 16 MB and non-BDP-aware growth stifle sending | "stifling the sending rate" [P29]
  - Docker emulation before real link | verify behavior first | "To verify the implementation of SEARCH in QUIC" [P30]
  - Server link limited to 200 Mb/s, MTU 1360 | operators drop high-bandwidth UDP | "To address issues of network operators dropping high-bandwidth UDP traffic" [P32 region, P31]
  - Alternate SEARCH and baseline runs with sleep | pair conditions over time of day | "alternated between SEARCH enabled and standard slow start" [P33]
  - Exclude early-loss runs | loss occurs with or without SEARCH, cause unknown | "they occur whether or not SEARCH is enabled" [IV-a]
- If a user study: not applicable. Measurement design instead: IV = slow start algorithm (SEARCH vs standard), plus a second condition (SEARCH with CWND lowering); DV = time to deliver each 1 MB chunk of a 200 MB download, goodput, exit point, loss time; within-run alternation; three run sets (20 h, 24 h, 24 h); runs capped at 60 s; 60 s sleep between runs; hardware: Thinkpad T14 Ryzen 7 PRO 4750U, 32 GB, Fedora 35, Docker 20.10.17; Viasat 2 Ka-band, 144 Mb/s plan; no questionnaire, no practice, no participants; exclusions = runs with loss in first RTT or before 9 s ("early loss").
- Analysis actually performed (descriptives, tests, models, plots) and order of results:
  - Order: (1) Docker behavior (Fig 4, 5) -> (2) dataset breakdown (Table I) -> (3) runs delivering bytes (Table II) -> (4) median and quartile time vs MB (Fig 6) -> (5) median savings (Fig 7) -> (6) percent savings (Fig 8) -> (7) CDF at 150 MB (Fig 9) -> (8) CWND-reduction CDF (Fig 10, Table III).
  - Descriptives only: medians, 25%/75% quartiles, percent improvement, CDF shares. No significance tests, no CIs, no effect sizes.
- How claims are scoped, generalized and hedged:
  - Scope stated as "a commercial GEO satellite link" and "the majority of cases"; limitations name competing flows, other links [P36].
  - Hedges are modal and approximate: "typically before packet loss occurs", "about three seconds", "should be closer to the link capacity".
  - Unexplained anomaly is admitted: "unable to ascertain the cause" [IV-a].
## 2. Section-by-section move map
### Abstract - purpose: compress problem, gap, contribution, result in one paragraph
[P1] Context claim: QUIC is spreading as TCP alternative | template: {Protocol} is increasingly being deployed on {venue} as an alternative to {older protocol}.
[P1] Problem (However-turn): satellite RTTs make capacity hard to reach | template: However, {protocol} over {link} faces particular challenges as {property} make it difficult to {goal}.
[P1] Existing methods fail: slow start exits too early or too late | template: {Standard method} can perform poorly over {link}, often {failure A} or {failure B}.
[P1] Proposed method defined with expanded acronym and mechanism | template: The {Name Expansion} ({ACRONYM}) algorithm aims to {goal} by {mechanism}.
[P1] Gap: prior TCP-only evidence | template: {Method} has shown benefits over {baseline} for {setting} but has yet to be implemented and evaluated in {new setting}.
[P1] Contribution + artifact: design, implementation, public code | template: This paper presents the design and implementation of {Method} in {library}, with the code publicly available as a contribution.
[P1] Result: success in majority of cases, goodput gain | template: Evaluation of {Method} over {link} show {Method} successfully {behavior} in the majority of cases.
### I Introduction - purpose: motivate QUIC-over-GEO problem, state gap, state contribution, roadmap
[P2] Background definition: what QUIC is, features, share of traffic | template: {Protocol} is a relatively new {category}, developed by {org} since {year} and standardized by {body} in {year} [ref].
[P2] Importance statement closing the paragraph | template: Studies of {topic} over a wide range of {conditions} are important for assessing and verifying {object}.
[P3] Link characterization: RTT and BDP numbers, TCP difficulties, carry-over to QUIC | template: {Link type} have high baseline {metric} of about {value} and {value}; issues which have been shown to carry over to {new} [ref].
[P4] Existing workaround and why it breaks (PEP, Split TCP, encryption) | template: A typical solution for {goal} is to {solution}. Since {new property}, this solution is no longer feasible as {reason}.
[P5] Mechanism background: slow start, 150 MB in slow start, bufferbloat | template: The {phase} implements {function}; {condition}, the {factor} impacts the {effect}.
[P6] Contribution statement: implement SEARCH in QUIC, contribute code, evaluate on commercial link | template: To address this issue, we implement {method} [ref] in {system} to {goal}.
[P7] Roadmap: one semicolon-joined sentence | template: The rest of this paper is organized as follows: Section {II} discusses {topic}; Section {III} describes {topic}; ... and Section {VI} summarizes our conclusions.
### II Related Work - purpose: list prior QUIC/satellite evaluations and slow start replacements, position SEARCH
[P8] Evaluation studies (QUIC implementations over GEO) | template: {Author} et al. [ref] evaluate {object} over {link} and present {artifact}.
[P9] Congestion control comparison with result clause | template: {Author} and {Author} [ref] compare {A}, {B}, and {C} in {setting}, and show that while {X}, {Y}.
[P10] ACK frequency studies, "Further," link | template: {Author} et al. [ref] study the impact of {factor} on {metric}. Further, {Author} [ref] implement {method} and show {gain}.
[P11] Jump Start + critical caveat on evidence | template: {Author} et al. [ref] propose {Name}, {description}; {X} has demonstrated {gain}, though their case study does not assess {aspect}.
[P12] Hybla, with named residual flaw | template: {Author} [ref] propose {Name}, a replacement for {parts}, though it suffers the same {problem}.
[P13] HyStart and HyStart++ with failure on satellite | template: {Name} may perform well on {setting}, but can mistake {X} as {Y} and {failure} [ref].
[P14] SEARCH description and "we implement" pivot | template: {Author} et al. [ref] propose {Name}, {description}. We implement the {Name} algorithm in {system}.
### III Methodology - purpose: explain algorithm, modification, software, two testbeds, measurement procedure
[P15] Algorithm idea with figure/algorithm pointers | template: At its core, the {Name} algorithm uses this idea by {mechanism}, as shown in Figure {N}.
[P16] Novel modification and its justification, test plan | template: One significant modification we make to {algorithm} as it was previously published is as follows.
[P17]-[P26] Algorithm 1 pseudocode (debris) | template: none.
[P27] Implementation selection with ownership of forks | template: To test {X} in {Y}, we select the {Project} as our {role}, developed by {org}.
[P28] Software refactor: modular slow start | template: Rather than {obvious option}, we refactored the {code} to support {goal}. We extend {structure} with {field}.
[P29] Configuration obstacle and parameter choice | template: By default, {system} initializes {parameter} to {value}. ... In our experiments, we set {parameter} to {value}.
[P30] Docker emulated testbed with hardware | template: To verify {X}, we create a emulated test network consisting of {parts}, shown in Figure {N}.
[P31] Real satellite testbed, server side | template: After our {system} was validated, we performed tests over a real {link} to assess {X}.
[P32] Terminal, gateway, AQM details | template: The client connects to {device} via {link}. The {service plan} provides a peak data rate of {value}.
[P33] Measurement procedure and run sets | template: To test the behavior and performance of {X}, we record {measure} with and without {X} enabled.
### IV Analysis - purpose: show validation in Docker, clean dataset, time-saving curves, CWND-reduction comparison
[IV-a] Fig 4/5 reading, anomaly, exclusion rule, Table I pointer | template: Figure {N} depicts the behavior of {X} in {setting}. The x-axis is {var} and the y-axis {var}.
[IV-b] Table II pointer | template: Table {N} lists the number of runs that succeed in {outcome} within the time limit.
[IV-c] Fig 6 reading with MB landmarks (130, 135, 160, 175 MB) | template: Figure {N} compares the median, 25%, and 75% time quartiles required to {task}.
[IV-d] Fig 7 and 8: savings and peak percentage | template: Figure {N} depicts the median time savings (i.e., {A} minus {B}) by enabling {X}.
[P34] Tail of Fig 8 paragraph: amortization explanation | template: There is no benefit to {metric} before this point, and the benefit after this particular point is amortized by {phase}.
[IV-e] Fig 9 CDF shares 45% / 40% / 15% | template: Figure {N} shows the time to {task} for all included runs. {Number word} percent ({N}%) of runs have no significant difference.
[P35] Finally: CWND reduction vs ECN-style loss reduction, Fig 10, Table III, interpretive close | template: Finally, we present analysis comparing {X} to the equivalent {Y} if {condition}.
### V Limitations and Future Work - purpose: scope boundary and next steps
[P36] Negative scope statement, then "Future work could" with examples; "Similarly" extension | template: This work does not analyze {X}. Future work could study how {X} behaves when {condition}.
[P37] Side-finding recommendation about Quicly defaults | template: Our {testbed} findings indicate that {defaults} degrade its performance when deployed over {setting}. We recommend that {X} be studied.
### VI Conclusion - purpose: recap contribution, validation, headline number
[P38] Four-sentence recap: "presents", "extended", "validates", "shows ... (14%)" | template: This work presents {contribution}. We extended {X} to support {Y}. Evaluation over {Z} shows {Method} can improve {metric} by about {value} ({pct}%).
## 3. Signature phrasing (verbatim, each <= 25 words)
### section openers
- "QUIC is a relatively new transport-layer protocol, developed by Google since 2012 and standardized by IETF in 2021 [1]." [P2]
- "During slow start, typical congestion control algorithms operate by approximately doubling the number of packets in flight every RTT" [P15]
- "To test SEARCH in QUIC, we select the Quicly project1 as our QUIC implementation, developed by Fastly for the H2O webserver." [P27]
- "This work does not analyze the behavior of SEARCH in QUIC with competing flows." [P36]
- "This work presents an implementation of the SEARCH algorithm [8] in QUIC." [P38]
### paragraph openers
- "A typical solution for increasing the performance of TCP in satellite network environments is to implement a performance enhancing proxy (PEP) using middleboxes." [P4]
- "One significant modification we make to the SEARCH algorithm as it was previously published is as follows." [P16]
- "By default, Quicly initializes the QUIC maximum window parameter to 16 MB." [P29]
- "After our Quicly implementation with SEARCH was validated, we performed tests over a real satellite link to assess the SEARCH algorithm." [P31]
- "The client connects to a Viasat GEO satellite terminal (with a dish and modem) via a Gb/s Ethernet connection." [P32]
### transitions
- "Further, QUIC encrypts all communications on the link as a fundamental part of the protocol" [P2]
- "However, since SEARCH is general-purpose and does not rely on TCP or QUIC-specific behaviors, it is a good candidate" [P6]
- "Thus, the number of bytes excess added to the congestion window (CWND) since it bypassed the BDP of the link can be computed" [P16]
- "Finally, we present analysis comparing SEARCH CWND reduction to the equivalent CWND reduction" [P35]
- "Similarly, SEARCH in QUIC could also be studied over other network links" [P36]
### introducing figures/tables
- "as shown in Figure 1." [P15]
- "shown in Figure 2." [P30]
- "Table I shows the breakdown of the dataset." [IV-a]
- "Figure 4 depicts the behavior of SEARCH in a quiet environment using the Docker testbed." [IV-a]
- "This analysis is presented in Figure 10 as a CDF." [P35]
### reporting results and numbers
- "SEARCH infers by about time 9s (shown with the left vertical dashed line) that the link capacity has been reached" [IV-a]
- "The greatest separation occurs at 160 MB, as the median time saved by SEARCH reaches about 3s." [IV-c]
- "Prior to delivering 130 MB, SEARCH and the baseline perform nearly identically, as SEARCH does not modify the behavior of standard slow start." [IV-c]
- "The percentage improvement over the baseline is shown in Figure 8, and peaks at a 14%" [IV-d]
- "an additional 40% of runs perform better with SEARCH by several seconds" [IV-e]
- "Evaluation over a commercial GEO satellite link shows SEARCH can improve median download time by about 3 seconds (14%)" [P38]
### statistical reporting
- "Fourty-five percent (45%) of runs have no significant difference in the time to download the 150 MB" [IV-e]
- "Figure 6 compares the median, 25%, and 75% time quartiles required to deliver the specified byte count for each set of runs." [IV-c]
- "with the difference of the quartiles depicted by the shaded area" [IV-d]
- "This analysis is from the third set of runs, with statistics presented in Table III." [P35]
### describing the game/system
- "We extend the congestion controller structure definition with a new field, which points to a slow start function" [P28]
- "This method reduces the time required to implement alternative slow start algorithms for existing congestion controllers" [P28]
- "The router is configured with Linux traffic control (tc) to implement a 150 Mbit/s link with a 300 ms one-way delay" [P30]
- "Queue lengths are controlled at the gateway by Active Queue Management (AQM) that randomly drops 25% of incoming packets" [P32]
### describing procedure/participants/hardware
- "Tests using this configuration were performed on a Thinkpad T14 AMD Ryzen 7 PRO 4750U with 32 GB DDR4 RAM running Fedora 35" [P30]
- "we record time taken to download a number of bytes for a measure of goodput with and without SEARCH enabled." [P33]
- "Runs were capped at 60 seconds and alternated between SEARCH enabled and standard slow start" [P33]
- "Three sets of runs are analyzed: 1) 20 hours, from a Sunday night to a Monday afternoon;" [P33]
### citing prior work
- "Endres et al. [4] evaluate the performance of multiple QUIC implementations over a simulated GEO satellite link" [P8]
- "Martin and Khademi [10] compare the performance of the BBRv1, BBRv2, and CUBIC congestion control algorithms" [P9]
- "Liu et al. [13] propose Jump Start, a replacement slow start mechanism that bypasses the exponential growth phase" [P11]
- "though their case study does not assess the algorithm's overall performance." [P11]
- "SEARCH is shown in Algorithm 1 with more details and theoretical evaluation provided in Ataei Kachooei et al. [8]." [P15]
### hedging/limiting
- "When these rates deviate by a measurable amount, SEARCH exits the slow start and moves to congestion avoidance, typically before packet loss occurs." [P15]
- "TCP HyStart may perform well on terrestrial links, but can mistake the variation in RTT" [P13]
- "SEARCH is able to maintain a higher sending rate that should be closer to the link capacity" [P35]
### limitations
- "While were were unable to ascertain the cause of these reported losses, they occur whether or not SEARCH is enabled" [IV-a]
- "Our Docker testbed findings indicate that several of Quicly's default settings degrade its performance when deployed over high-BDP networks." [P37]
### future work
- "Future work could study how SEARCH in QUIC behaves when competing with SEARCHenabled and baseline flows" [P36]
- "We recommend that Quicly (and QUIC as a whole) behavior as it relates to the maximum window parameter be studied" [P37]
### conclusion closers
- "We extended the Quicly open-source library to support generalized slow start modules and implemented SEARCH as one such module." [P38]
- "Evaluation over an emulated GEO satellite link validates our implementation, illustrating how SEARCH detects the congestion point" [P38]
### abstract sentences
- "QUIC is increasingly being deployed on the Internet as an alternative to TCP." [P1]
- "SEARCH has shown benefits over traditional slow start for TCP connections but has yet to be implemented and evaluated in QUIC." [P1]
- "This paper presents the design and implementation of SEARCH in an open-source QUIC library, with the code publicly available as a contribution." [P1]
- "show SEARCH successfully exits slow start before loss in the majority of cases" [P1]
## 4. Figures and tables
Fig. 1 | III | schematic line chart of delivered bytes over time, solid vs dashed | solid = bytes delivered in one RTT, dashed = expected next RTT | one long sentence, ends with period (fragment with participle "displaying deviation at link capacity...") | "as shown in Figure 1." [P15] | after the first reference in the same paragraph.
Fig. 2 | III | network diagram of Docker testbed | router and server containers, subnets | "Docker testbed used for verifying implementation behavior and performance." fragment, final period | "shown in Figure 2." [P30] | follows reference.
Fig. 3 | III | network/hardware diagram of GEO satellite testbed | server, campus network, Viasat terminal, gateway | "GEO satellite testbed used for performance evaluation." fragment, final period | "shown in Figure 3." [P31] | follows reference.
Fig. 4 | IV | line plot, bytes sent and delivered | x = time (s), y = throughput in 500 ms intervals, dashed lines = exit and first loss | "Bytes sent/bytes delivered in the Docker testbed with SEARCH exit point and first packet loss marked." fragment, final period | "Figure 4 depicts the behavior of SEARCH in a quiet environment" [IV-a] | after reference; axes spelled out in text.
Fig. 5 | IV | line plot of delivered and estimated (shifted) bin sums | vertical dashed line = exit | "Delivered and estimated delivered sums in the Docker testbed with SEARCH exit point marked, ends at packet loss." | "Figure 5 shows the internal workings of SEARCH" [IV-a] | after reference.
Table I | IV | counts table, Initial vs Clean runs per run set | "Clean" column used | "Initial dataset. The “Clean” column is used for evaluation." two short sentences | "Table I shows the breakdown of the dataset." [IV-a] | after reference.
Table II | IV | counts of runs delivering N MB | per byte count | "Number of runs delivering indicated Mbytes." fragment | "Table II lists the number of runs that succeed in delivering the specified byte counts" [IV-b] | after reference.
Fig. 6 | IV | line plot with shading | x = MB delivered, y = time, median line, 25%-75% shading, panels per run set | "Median time to download the indicated Mbytes with shading depicting the range between the 25% and 75% quartiles." | "Figure 6 compares the median, 25%, and 75% time quartiles" [IV-c] | after reference.
Fig. 7 | IV | line plot of difference | y = baseline minus SEARCH median time, shaded quartile difference | "Difference in median run timing, shading depicts absolute difference between quartiles." | "Figure 7 depicts the median time savings (i.e., baseline minus SEARCH)" [IV-d] | after reference.
Fig. 8 | IV | line plot of percentage | y = percent time savings | "Percent time savings of the median runs when SEARCH is enabled compared to the baseline performance." | "The percentage improvement over the baseline is shown in Figure 8" [IV-d] | after reference.
Fig. 9 | IV | CDF | x = time to deliver 150 MB | "CDF of time to deliver 150 MB for full dataset." fragment, final period | "Figure 9 shows the time to download 150 MB for all included runs." [IV-e] | after reference.
Table III | IV | counts table, SEARCH with CWND lowering | dataset makeup | "SEARCH with CWND lowering dataset makeup." fragment | "with statistics presented in Table III" [P35] | after reference.
Fig. 10 | IV | CDF | x = ratio of CWND reduction to original CWND exit | "Ratio of CWND reduction at SEARCH exit point to the original CWND exit (i.e., a β multiplicative decrease)." | "This analysis is presented in Figure 10 as a CDF." [P35] | after reference.
Algorithm 1 | III | pseudocode listing with line numbers | referenced by line number ("lines 25-27") | "SEARCH: Slow start Exit At Right CHokepoint." | "SEARCH is shown in Algorithm 1" [P15] | after reference.
Caption pattern: table captions use "TABLE I:" upper-case; figure captions "Fig. N:"; mostly 7-20-word fragments or noun phrases with final period; a few use a trailing participial clause.
## 5. Numbers, units and statistics conventions
- Units spaced: "150 Mbit/s", "300 ms", "36 MB", "144 Mb/s", "1360 bytes", "500 ms intervals"; unspaced in results: "9s", "3s", "9 s" and "11 s" both appear (inconsistent).
- Unit forms vary: "Mb/s", "Mbit/s", "Gb/s", "MBytes", "Mbytes", "MB". First use of RTT spelled "600 milliseconds (ms)", later "ms".
- Abbreviations are defined on first use with parentheses: "round-trip times (RTTs)", "bandwidth-delay products (BDP)", "congestion window (CWND)".
- Percentages: "nearly 30% of web traffic", "randomly drops 25% of incoming packets", "(14%)"; word form at sentence start: "Fourty-five percent (45%) of runs" [IV-e].
- Decimals: "3.5x the initial RTT", "THRESH = 0.35", "β=0.3" (no spaces around equals in prose).
- Quartiles written "25% and 75% quartiles"; medians stated in prose; no means, SDs, CIs.
- Test format: none. "no significant difference" [IV-e] used descriptively without test or p value.
- Effect sizes: none; effect expressed as seconds saved and percent ("about 3 seconds (14%)").
- Counts: "Three sets of runs", "1) 20 hours ... 2) 24 hours ... 3) 24 hours" inline enumeration with semicolons.
- "about" and "approximately" precede most numbers: "about 600 milliseconds", "about time 9s", "about 3 seconds".
- Citations: bracketed numerals "[8]", "Endres et al. [4]"; about 17 citation brackets in roughly 2,700 words.
- Typographical slips present: "Fourty-five", "While were were", "are are", "a emulated", "show" for "shows".
## 6. Notable absences (things this paper never does)
- No participants, questionnaire, QoE rating, or human-subject statistics.
- No hypothesis tests, p-values, confidence intervals, effect sizes, SDs.
- No numbered research questions and no bulleted contribution list; contribution given in prose [P6].
- No separate Discussion section; interpretation sits inside Analysis sentences.
- No related-work comparison table; no closing "in contrast to" positioning paragraph beyond [P14].
- No acknowledgments or ethics text in this extract; no figure-by-figure subsection headings.
- No first-person singular; "I" never appears.
- No "In this paper, we show that" headline sentence; uses "This paper presents" / "This work presents".
- No exclamations, rhetorical questions, or second person.
- No explicit definition of "goodput" or "CDF"; assumed network-audience knowledge.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a present-progressive claim about the technology ("is increasingly being deployed") and turn with "However," in sentence two.
2. Define every protocol or algorithm with an expanded acronym on first use: "Slow start Exit At Right CHokepoint (SEARCH)".
3. State the gap as "has yet to be implemented and evaluated in {X}" and the contribution as "design and implementation ... with the code publicly available".
4. Write the roadmap as one sentence: "Section II discusses ...; Section III describes ...; and Section VI summarizes our conclusions."
5. Related work: one to three sentences per cited work, present tense (propose, evaluate, compare, show), cite as "{Surname} et al. [N]", add a limiting clause beginning "though" or "but".
6. Use "we" plus action verb for design choices ("we select", "we refactored", "we set") and passive past for procedure ("Tests ... were performed", "Runs were capped").
7. Justify each configuration choice in the same or next sentence with "to {goal}" or "since {reason}".
8. Give hardware and link numbers with spaced units (150 Mbit/s, 300 ms, 36 MB) and parenthetical glosses such as "(i.e., 18 MBytes)".
9. Introduce each figure with "Figure N {depicts|shows|compares} ..." then name the axes and landmarks; follow with a one-clause cause using "as" or "since".
10. Report outcomes as medians, quartiles and percent with "about"; no tests; spell the share as "Fourty-five percent (45%)" at sentence start.
11. Captions are noun-phrase fragments ending in a period, prefixed "Fig. N:" or "TABLE I:"; tables get an extra sentence about which column is used.
12. Close with a Limitations section that opens "This work does not analyze ...", uses "Future work could study ...", and a four-sentence conclusion ending on the number "(14%)".
