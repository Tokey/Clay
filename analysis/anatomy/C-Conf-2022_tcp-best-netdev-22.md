# Anatomy: Fixing TCP Slow Start for Slow Fat Links (C-Conf-2022_tcp-best-netdev-22)
## 1. Study type and thinking process
- Study type: measurement study + system/implementation (a new kernel-level algorithm, BEST, tested on real GEO satellite links; LEO only characterised). No human participants; short NetDev conference paper (45 numbered paragraphs, 13 figures, 1 table, no equations).
- Research questions / goals (inferred; none stated as RQs): (1) why does HyStart exit slow start prematurely over LEO and GEO links? (2) can a bandwidth estimate from Ack pairs set ssthresh so slow start neither overshoots nor exits early? Closest verbatim goal: "Our paper investigates the reasons for premature exit of slow start over satellite networks, both for LEO links and GEO links." [P8]
- Motivation chain:
  - Context: satellite networks matter for emergencies and coverage ("Satellite networks are a crucial part of modern networks" [P2]); LEO and GEO differ in altitude, delay and capacity.
  - Problem 1: Linux default socket buffers are smaller than the BDP of a 150 Mb/s GEO link (11.25 MBytes needed, 4.2 MBytes default) [P3].
  - Problem 2: with buffers fixed, plain slow start overshoots and loses packets; HyStart exits early and under-utilizes the link [P1, P5-P7].
  - Gap: related work estimates bandwidth or models TCP, but nobody gives performance analysis on a commercial satellite network ("Our work extends the above by providing performance analysis over a commercial satellite Internet network." [P19]).
  - This paper: BEST, "Bandwidth Estimate Slow starT", uses timing of Ack pairs to estimate bandwidth each RTT and sets ssthresh to the BDP [P8, P39].
  - Approach: two testbeds (Viasat GEO, Starlink LEO), iperf3 bulk downloads, 10 repeats, compare HyStart on, HyStart off, BEST [P20-P28, P40].
  - Findings: HyStart on is up to 2x slower; HyStart off causes more than 8000 retransmissions; BEST has shortest download times and about half HyStart-off losses; best for small queues [P31, P40-P41].
  - Implications: ask for larger buffers and a bandwidth-based exit; future work on LEO and wired, memory cost [P45].
- Design decisions with stated justification:
  - Recommend 26 MByte max buffers | removes buffer limit on slow, fat links | "For the rest of our paper, we assume Linux settings with our recommended defaults." [P4]
  - PEP disabled | isolate congestion control from proxy and cover encrypted flows | "disabled for all experiments in order to assess congestion control performance independent of the PEP implementation" [P25]
  - Cubic with iperf3 downloads | default Linux CC; bulk transfer | "the default Linux TCP congestion control algorithm (Cubic) is used" [P28]
  - 1 minute pause between 10 repeats | separate runs | "the client pauses for 1 minute, repeating the download 10 times" [P28]
  - Ack-pair estimator at sender | only the sender is controlled | "Since we only have access to information on the sender, we use receiver-sent Ack packets" [P35]
  - Median of samples | samples are both too low and too high | "many too low as noted, but many too high – we filter them by taking the median" [P37]
  - Viasat AQM disabled (tail drop) for queue sweep | to vary queue size cleanly | "with the Viasat AQM disabled (i.e., using only tail drop)" [P41]
  - 80 MByte object for BEST tests | long enough for slow start to matter (justification not stated) [P37, P40]
- If a user study: not applicable (no human participants, no questionnaires). Equivalent design: IV = slow start exit policy (HyStart on, HyStart off, BEST) and, in Fig 13, forced exit time and queue size (100%, 50%, 25% BDP); DVs = download time (avg, 95% CI), retransmissions, throughput, RTT, cwnd at exit; within-testbed repeated runs (10 per condition); hardware: Intel i7-1065G7 client, Xeon E312xx server, Ubuntu 18.04.4, kernel 5.10.79, Wireshark, Viasat-2 Ka-band modem; Starlink dish for LEO.
- Analysis actually performed: descriptive means with 95% CI bars (Fig 12), retransmission counts (Table 1), time-series of throughput and RTT (Figs 5, 6), CDFs (Figs 8, 11), scatter of cwnd vs exit time (Fig 7), line plot of download time vs exit time per queue size (Fig 13). No significance tests, no effect sizes. Order: buffer limits (Fig 1) -> HyStart problem on GEO (Figs 4, 5) -> LEO (Figs 6-8) -> BEST design (Figs 9-11) -> BEST vs alternatives (Fig 12, Table 1) -> queue-size sweep (Fig 13).
- Scoping and hedging: results are "preliminary" [P1]; BEST evaluated only on GEO, with an 80 MByte object; LEO and wired explicitly left to future work [P45]; hedges on numbers ("about", "approximately", "up to"); causal explanations signalled with "suggests" and "is evident by". No limitations section; scope stated in abstract and future work.
## 2. Section-by-section move map
### Abstract - purpose
- [P1] Six-sentence abstract in moves: background claim | template: {Protocol} is designed to {goal}, but {ideal}. / problem 1 | template: Unfortunately, current default {system} {settings} impede {metric} on {condition}. / problem 2 | template: However, even with our {fix} in place, {baseline} does not work well on {condition}, often {failure}. / contrast problem 3 | template: Conversely, {feature}, intended to {goal}, can {failure} which is especially detrimental to {metric}. / contribution | template: This paper proposes {adjustments} that {benefit} while also avoiding {harm}. / evaluation and hedge | template: We evaluate {proposal} over {real system} and our preliminary results indicate that {claim}, outperforming {baselines}.
### Introduction - purpose
- [P2] Importance and background: why satellites matter, then LEO vs GEO facts with citations | template: {Technology} are a crucial part of {context}, {benefit}.
- [P3] Problem mechanics: how slow start and buffers limit TCP, with numbers | template: During {phase}, TCP {does X}, so {consequence}. / Specifically, to utilize {a link}, {buffer} need to be {value}, whereas {default} is only {value}.
- [P4] Own earlier fix and Figure 1 reading: recommendation, axes, dashed lines, what falls inside | template: Figure {N} depicts the impact of {change}. The x-axis is {X} and the y-axis is {Y}.
- [P5-P7] Remaining problem (HyStart) with earlier-work citation; paragraph is split across a footnote by PDF extraction | template: {Mechanism} [7] was designed to {goal}. However, our earlier work demonstrated that {failure} [11].
- [P6] Footnote 1: the exact kernel parameter changes | template: Changing the maximum {param} from {old} to {new}.
- [P8] Aims and contribution in prose: investigates, proposes, names BEST, measures | template: Our paper investigates {topic}. We then propose {thing}, called {Name}, which uses {mechanism}.
- [P9] Roadmap, one sentence, colon plus comma-joined clauses | template: The remainder of this paper is organized as follows: {Section} summarizes {x}, {Section} describes {y}, and {Section} {z}.
### Related Work - purpose
- [P10] Section opener naming two topic groups | template: This section reviews {topic A} and {topic B} related to our work.
#### TCP slow start
- [P11-P12] Cited work 1 (Guo): method, then evaluation with three numbers | template: {Author} et al. [n] proposed {approach} where {detail}. They evaluated {X} through {Y}.
- [P13] Cited work 2 (Arghavani) | template: {Author} et al. [n] introduced {mechanism} to {goal}. The results of {setup} showed {comparison}.
- [P14] Cited work 3 (Zhang), with a limitation of the cited work | template: {Author} et al. [n] introduced {algorithm} that {benefit}. If {cond}, this algorithm {action}, but {drawback}.
- [P15] Gap/extension statement | template: Our work extends the above by {difference}, comparing performance to {baselines}.
#### TCP performance over satellite networks
- [P16-P18] Three cited works (Liu, Liu, Utsumi): study, comparison, outcome | template: {Author} et al. [n] {show/introduced/proposed} {object}. The results showed {outcome}.
- [P19] Gap/extension statement | template: Our work extends the above by providing {contribution} over {context}.
### Methodology - purpose
- [P20] Overview of the two testbeds | template: We used two testbeds to evaluate {X} - one with {A} and another with {B}.
#### GEO Testbed
- [P21] Figure introduction with topology | template: Figure {N} shows the testbed with {link} provided via {device} for {client}.
- [P22-P23] Hardware and software list | template: The client is a {OS} PC with {CPU} and {RAM}. The server {...}.
- [P24] Satellite terminal radio details | template: The terminal communicates through {part} to {part}.
- [P25] Gateway queue management and PEP decision with rationale | template: {Device} performs {function}, where {detail}. {X} is disabled for all experiments in order to {reason}.
- [P26] Peak rate and minimum RTT | template: The maximum data rate provided is about {R} with a minimum round-trip time of about {T}.
#### LEO Testbed
- [P27] Delta from GEO testbed | template: Figure {N} shows the testbed with {link}, configured similarly to {other} except that {difference}.
#### Download
- [P28] Workload, tools, repeats | template: {Algorithm} is compared to {baselines} by performing multiple bulk downloads. After the download is complete, the client pauses for {t}.
#### HyStart for Satellite Network
- [P30] Restates the problem as motivation | template: As previously mentioned, {mechanism} {fails}, which harms {metric} since {reason}.
- [P31] GEO download times, Fig 4 | template: Figure {N} depicts {y} on the {axis}. From the graph, {value} take {X}% longer with {condition}.
- [P32] GEO throughput and RTT, Fig 5, causal explanation | template: Figure {N} shows {x}. As the magnification shows, {observation}. {Mechanism} considers this as {misreading}.
- [P33] LEO, Fig 6, lack of correlation | template: Figure {N} depicts {x} and {y}. As shown in this figure, {range}. The lack of correlation illustrates {point}.
- (Fig 7 and 8 paragraph, misplaced into the caption list by extraction) LEO exit time and CDF reading, ending with "which suggests" inference.
#### BEST Algorithm
- [P34] Proposal sentence with acronym | template: As an alternative to {A} (flaw) and {B} (flaw) we propose {algorithm} based on {idea} called {Name}.
- [P35] Packet-pair concept via Fig 9 | template: Figure {N} shows {scene}. The wide part represents {a}, while the narrow part represents {b}.
- [P36] Pseudocode walk-through, Fig 10, with formula in words | template: The pseudocode of {algorithm} is shown in Figure {N}, called each time {event}.
- [P37] Pilot measurement and Fig 11 reading (CDFs per RTT round, dashed line = capacity), explanation, then median filter decision | template: Using this part of the code, we downloaded {object} and recorded {measure}. Given {distribution}, we filter them by {method}.
- [P38] One-sentence paragraph: how the estimate is used | template: This estimate coupled with {X} is used to set {param}.
- [P39] Second half of pseudocode explained | template: The bottom half of the algorithm code in Figure {N} shows {part}. If {cond}, {action}. Otherwise, {action}.
### Result - purpose
- [P40] Setup, then Figure 12 and Table 1 introduced, then one-sentence summary per condition (on, off, BEST) | template: We download {object} {n} times and compare {conditions}. Figure {N} and Table {M} show {measures}, respectively.
- [P41] Queue-size experiment setup, Fig 13 reading in steps (early, middle, late), BEST dashed lines, verdict | template: Figure {N} shows the results. When {cond}, {outcome}. However, when {cond2}, {outcome2}.
### Conclusion - purpose
- [P42] Recap of problem and findings | template: {Context} are an important part of {X}. However, {property} present challenges for {Y}.
- [P43] Recap of proposal | template: To improve {metric}, we propose {algorithm} that uses {mechanism}.
- [P44] Headline result sentence | template: Our performance results show {Name} provides {benefit} for {setup} than {baselines}.
- [P45] Future work in two sentences | template: Future work is to evaluate {X} as well as {Y}. Additional future work is to consider {Z}.
## 3. Signature phrasing (verbatim)
- section openers
  - "This section reviews improvements to TCP slow start and TCP performance over satellite networks related to our work." [P10]
  - "We used two testbeds to evaluate network performance of TCP slow start" [P20]
  - "This section analyzes the performance of TCP using BEST over a GEO satellite link." [P40]
  - "The remainder of this paper is organized as follows: Related Work summarizes work related to our paper" [P9]
  - "Satellite networks are a crucial part of modern networks, covering large areas of the earth without the need for supporting towers and wires." [P2]
- paragraph openers
  - "The high latency of the satellite network can impact TCP bitrates and degrade the performance of the network [4, 3]." [P3]
  - "The client is a Linux PC with an Intel i7-1065G7 CPU @ 1.30GHz and 32 GB RAM." [P22]
  - "The maximum data rate provided is about 150 Mb/s with a minimum round-trip time of about 600 ms." [P26]
  - "BEST uses a variant of packet-pair bandwidth estimation." [P35]
  - "LEO and GEO satellite networks are an important part of today’s Internet." [P42]
- transitions
  - "As previously mentioned, HyStart exits slow start before throughput has ramped up to meet the available capacity of the satellite link" [P30]
  - "In other words, network connections between this dashed line can be fully utilized while network connections beyond this cannot." [P4]
  - "Moreover, our experiments show that the default TCP HyStart algorithm exits slow start prematurely, causing unnecessary underutilization." [P42]
  - "Unfortunately, disabling HyStart causes slow start to exit too late, resulting in unnecessary packet losses." [P42]
  - "Given the distribution of values – many too low as noted, but many too high – we filter them by taking the median" [P37]
- introducing figures/tables
  - "Figure 1 depicts the impact of this proposed change." [P4]
  - "Figure 4 depicts the download time for the the first N bytes on the x-axis and time on the y-axis." [P31]
  - "Figure 5 shows the average throughput and RTT for these tests." [P32]
  - "Figure 12 and Table show the download times (average with 95% confidence interval) and the number of packet retransmissions, respectively." [P40]
  - "The pseudocode of the BEST algorithm is shown in Figure 10, called each time an Ack packet arrives at the sender." [P36]
  - "Figure 7 depicts the slow start exit time for the LEO network downloads with HyStart on and HyStart off." [after P33, in caption block]
- reporting results and numbers
  - "From the graph, 1 MB downloads take 50% longer with HyStart enabled." [P31]
  - "As shown in this figure, the RTT varies from 20 to 60 ms" [P33]
  - "BEST has the shortest download times and about half the packet losses of HyStart." [P40]
  - "By turning off HyStart, the download time is reduced, but with more packet retransmissions (more than 8000)" [P40]
  - "The BEST results are near the optimal exit points for different queue sizes." [P41]
  - "When TCP exits slow start too early, the download times are high for all three queue sizes." [P41]
- statistical reporting
  - "the download times (average with 95% confidence interval)" [P40]
  - "This found the average efficiencies of S-Cubic are" ... "96.3%, 98.8%, and 99.3% for 10 ms, 50 ms, and 100 ms round-trip times, respectively" [P11-P12]
  - "a high average download time (about 30 seconds)" [P40]
  - "significant improvements in throughput over TCP Reno for loss rates above 0.0001%" [P18]
- describing the game/system
  - "Figure 2 shows the testbed with a GEO satellite link provided via a Viasat modem for our client and our server" [P21]
  - "The server and client both run Ubuntu 18.04.4 LTS, Linux kernel version 5.10.79" [P23]
  - "For downloads, the servers and client are configured to use iperf3." [P28]
  - "Packets are sent back-to-back from the sender, but due to the queue at the bottleneck, a space (a temporal gap) appears" [P35]
- describing procedure/participants/hardware
  - "After the download is complete, the client pauses for 1 minute, repeating the download 10 times." [P28]
  - "To understand why HyStart does not work well for GEO satellite networks, several 30-second downloads of the same object were performed." [P32]
  - "We repeat the experiment with the BEST algorithm, shown with the dashed horizontal lines." [P41]
- citing prior work
  - "Guo et al. [6] proposed a stateful-TCP approach where the path bandwidth is estimated from a previous flow" [P11]
  - "Arghavani et al. [2] introduced the StopEG mechanism to find the best point for stopping the exponential growth of cwnd" [P13]
  - "Liu et al. [8] show the impact of using a Performance Enhancing Proxy (PEP) in a commercial satellite Internet network." [P16]
  - "Our work extends the above by providing performance analysis over a commercial satellite Internet network." [P19]
  - "our earlier work demonstrated that HyStart over GEO links causes TCP to prematurely exit slow start" [P7]
- hedging/limiting
  - "our preliminary results indicate that our proposed slow start adjustments improve start-up performance" [P1]
  - "the link is not saturated despite the early increases in RTT" [P32]
  - "more packets are lost when HyStart is off, which suggests slow start is overshooting the ideal congestion window size." [after P33]
  - "so the cwnd size approximately doubles for each round-trip time" [P3]
- limitations
  - "The results showed throughput improvements, but could not adapt to satellite networks with a high BDP." [P17] (limitation of cited work only; paper has no limitations section)
  - "a sudden rise in cwnd could consume all available capacity and cause congestion for other traffic" [P14]
- future work
  - "Future work is to evaluate BEST for LEO satellite links as well as a wide range of wired network conditions." [P45]
  - "Additional future work is to consider implementation efficiency in terms of memory needed to store bandwidth estimates each round" [P45]
- conclusion closers
  - "The penalty for exiting slow start too early and exiting slow start too late is exacerbated for small bottleneck queue capacities." [P42]
  - "Our performance results show BEST provides shorter download times for 80 MByte objects over a GEO satellite link" [P44]
- abstract sentences
  - "TCP slow start is designed to begin at a conservative bitrate, but quickly ramp up to the available bandwidth." [P1]
  - "Conversely, TCP HyStart (on by default in Linux), intended to avoid overshooting during slow start, can exit from slow start prematurely" [P1]
  - "This paper proposes adjustments to TCP slow start that find a safe point to enter congestion avoidance without overshooting" [P1]
## 4. Figures and tables
- Fig 1 | Introduction | log-log line/region plot | x = link capacity, y = round-trip time, two dashed boundary lines (default vs recommended buffers), points for LEO, 4G, GEO, 5G (inferred from text) | full-phrase fragment with final period: "Bandwidth-Delay Product limitations for the default and recommended maximum Linux buffer sizes." | "Figure 1 depicts the impact of this proposed change." | cited inside the paragraph that presents the recommendation, read in the same paragraph (axes, dashed lines, region membership).
- Fig 2 | Methodology (GEO Testbed) | topology diagram | client, Viasat modem, satellite, gateway, campus server | Title Case fragment, no period: "Geo Satellite Measurement Testbed" | "Figure 2 shows the testbed with a GEO satellite link provided via a Viasat modem" | first sentence of the subsection.
- Fig 3 | Methodology (LEO Testbed) | topology diagram | same, with Starlink | "LEO Satellite Measurement Testbed" (Title Case, no period) | "Figure 3 shows the testbed with a LEO satellite, configured similarly to the GEO testbed" | first sentence of the subsection.
- Fig 4 | HyStart for Satellite Network | line plot | x = first N bytes downloaded, y = time, HyStart on vs off | "Time to Download Objects of Different Sizes" (Title Case, no period) | "Figure 4 depicts the download time for the the first N bytes on the x-axis and time on the y-axis." | after axes sentence, then "From the graph, ..." reading.
- Fig 5 | same | time series, throughput and RTT, with magnified inset of early RTT | "RTT and throughput for GEO satellite network with HyStart on" (sentence-case fragment, no period) | "As the magnification in the first part of the RTT graph shows" | introduced by "Figure 5 shows the average throughput and RTT for these tests."
- Fig 6 | same | time series, LEO throughput and RTT | "RTT and throughput for LEO satellite network with HyStart on" | "As shown in this figure, the RTT varies from 20 to 60 ms" | introduced with "Figure 6 depicts throughput and RTT graphs for these experiments."
- Fig 7 | same | scatter, purple plus = HyStart on, green square = HyStart off; x = exit time, y = cwnd | "Congestion window size versus slow start exit time for LEO satellite network" | "The purple plus points show the slow start exit times when HyStart is on" | the text explains the colour/marker encoding first, then the pattern.
- Fig 8 | same | CDF of throughput and of total retransmissions | "Cumulative distribution function of throughout and total retransmissions for LEO satellite network" (typo "throughout" in caption and text) | "Figure 8 shows the corresponding cumulative distribution function (CDF)" | follows Fig 7 paragraph; "From the graph, more packets are lost..."
- Fig 9 | BEST Algorithm | schematic of a pipe with wide and narrow parts, two packets | "Illustration of packet temporal spacing through a bottleneck link" | "Figure 9 shows two packets of the same size traveling from source to destination." | numbered 9 but first referenced before Fig 10 in the BEST section; encoding explained in the following sentences.
- Fig 10 | BEST Algorithm | pseudocode listing (top half = bandwidth estimate, bottom half = ssthresh) | "Pseudocode of BEST algorithm" | "The pseudocode of the BEST algorithm is shown in Figure 10" | text restates the formula in words, then code halves referenced separately in P39.
- Fig 11 | BEST Algorithm | five CDF panels (RTT rounds 1 to 5), dashed vertical line = link capacity 150 Mb/s | "Estimated bandwidth for each RTT (rounds 1 to 5)" | "Figure 11 depicts the estimated bandwidth for one run" | text describes panel structure and dashed line, then reads rounds 1, 2-3, 4-5.
- Table 1 | Result | table of retransmission counts by condition | "Number of retransmissions" (noun phrase, no period) | "Figure 12 and Table show the download times ... and the number of packet retransmissions, respectively." (table number missing in the text) | referenced together with Fig 12 in a single sentence.
- Fig 12 | Result | bar chart with 95% CI error bars | download time for HyStart on, HyStart off, BEST | "Time to download 80 MB for HyStart on, HyStart off, and BEST" | as above | read in prose as three conditions in sequence.
- Fig 13 | Result | line plot; x = forced slow start exit time, y = download time; one line per queue size (100%, 50%, 25% BDP); BEST as dashed horizontal lines | "Performance of BEST for different queue sizes" | "Figure 13 shows the results." | follows the setup sentence; text reads early, middle, late exit, then BEST dashed lines.
## 5. Numbers, units and statistics conventions
- Units are spaced and slash-style for rates: "150 Mb/s", "10 Gb/s", "100 Mb/s", "350 Mb/s"; sizes: "26 MBytes", "80 MByte object", "36 MBytes", "1 MB downloads", "32 GB RAM". Time: "600 ms", "20 to 60 ms", "about 2 seconds", "30 seconds", "1 minute". One unspaced slip: "20-40ms" [P2], "1.30GHz" [P22].
- Counts are digits even at 1 or 10: "10 times", "two testbeds" (word for two), "three queue sizes" (word), "5 groups", "RTT rounds 1 to 5".
- Percentages with symbol and no space: "50% longer", "25% of incoming packets", "56.8%", "0.0001%", "100% BDP". Multipliers: "3x improvement", "up to 2x longer".
- Approximation words, not tilde: "about 11.25 MBytes", "about 30 seconds", "about half the packet losses", "more than 8000".
- Means: "average with 95% confidence interval" in prose and error bars; no SD, no M=, no t, F, p, df, no effect sizes, no significance wording (only "significant packet loss" and "significant improvements" as plain adjectives, e.g. "often overshooting and causing significant packet loss" [P1]).
- Cited-work numbers copied with their comma list: "96.3%, 98.8%, and 99.3% for 10 ms, 50 ms, and 100 ms round-trip times, respectively" [P11-P12].
- Variable names in running text without code font: cwnd, ssthresh, wmem, rmem, "diff bytes acked"; formula in words with ÷: "bandwidth estimate = diff bytes acked ÷ diff time" [P36].
- Citations are numeric brackets, single or paired: "[1]", "[4, 3]"; author-with-et-al. before the bracket: "Guo et al. [6]". Footnotes carry the kernel settings and URL.
- Decimal numbers appear in hardware and cited results ("18.04.4", "5.10.79", "2.5 GHz", "0.625 to 20 MSym/s"); results prose in the authors' own experiments uses rounded or approximate numbers only.
## 6. Notable absences
- No human participants, no questionnaire, no hypotheses, no RQ list, no contribution bullet list.
- No inferential statistics, p-values, effect sizes or test names; only a 95% CI mention.
- No Discussion section, no Limitations section, no threats to validity; the only scope remark is "preliminary" [P1] and the future-work list.
- No title-case section numbering visible in the extract; no "Contributions" paragraph; no "In this paper we" sentence (uses "Our paper investigates", "This paper proposes").
- No semicolons in the roadmap (colon and commas instead); no equations other than an inline formula; no tilde for approximation.
- No definitions list or glossary; acronyms are defined inline on first use (BDP, cwnd, ACK, AQM, PEP) and sometimes mixed ("Ack" vs "ACK").
- No related work comparison table; related work is two short subsections of 3-4 single-paragraph summaries, each ending with an "Our work extends the above" sentence.
- No ablation of the median filter, no sensitivity analysis, no LEO evaluation of BEST.
- No acknowledgement of cost or overhead of BEST in the results (only deferred to future work).
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a general design statement about the protocol ("TCP slow start is designed to ..."), then run Unfortunately / However / Conversely sentences for each failure, then "This paper proposes ...", then "We evaluate ... our preliminary results indicate ...".
2. State the roadmap as one sentence: "The remainder of this paper is organized as follows: X summarizes ..., Y describes ..., and Z ...", using commas, not semicolons.
3. Keep related work to one-paragraph summaries per cited work, opening with "{Surname} et al. [n] proposed/introduced ..." and closing each subsection with "Our work extends the above by ...".
4. Narrate each figure with "Figure N depicts/shows {y} on the y-axis ..." followed by "From the graph," or "As shown in this figure," and then a single concrete number.
5. Report measured values as rounded approximations with a spaced unit ("about 600 ms", "about 150 Mb/s", "more than 8000") and percent or multiplier changes ("50% longer", "up to 2x longer").
6. Describe the setup in plain present-tense declaratives ("The client is a Linux PC with ... and 32 GB RAM.") and list kernel version, OS, CPU, RAM and capture tool; keep past tense ("were performed", "we downloaded") only for already-completed pilot runs.
7. Justify a design choice in the same sentence with "in order to" or "since" ("in order to assess congestion control performance independent of the PEP implementation").
8. Summarize results condition by condition in a single sentence chain: "When X is on, ... lowest, but ...; By turning off X, ... reduced, but ...; BEST has the shortest ...".
9. Give causal readings with light verbs, "which suggests ..." or "is due to ...", directly after the figure reading.
10. Name the contribution with a spelled-out acronym with a capitalized last letter, "Bandwidth Estimate Slow starT (BEST)", and repeat the acronym, not the full name, afterwards.
11. Conclude with four short paragraphs: recap of problem and findings, "we propose" recap, "Our performance results show ...", and "Future work is to ... Additional future work is to ...".
12. Use fragment captions without final period, mostly Title Case for system diagrams and sentence case for data plots, 4-12 words, starting with the measure ("Time to Download Objects of Different Sizes").
