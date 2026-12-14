# Anatomy: TCP CUBIC versus BBR on the Highway (C-Conf-2018_driving-bbr)
Note: the extracted text lacks numbered headings for several sections (Introduction, Section 5 opener, 5.1/5.2); figure captions are in a separate block. Section numbers below follow the text where visible.
## 1. Study type and thinking process
- Study type: measurement study (field/"in the wild" network measurement; no human participants)
- Research questions / goals (inferred): (1) What are the radio conditions (SINR, modulation, handovers) of highway driving on a US LTE network? (2) How do CUBIC (two kernels) and BBR compare in throughput, RTT, self-inflicted delay and duplicate ACKs while driving? Stated goal: "To better understand TCP performance in highway driving conditions and provide valuable mobility performance data on U.S. LTE networks" [P3]
- Motivation chain:
  - Context: 4G LTE brings "high capacities together with end-user mobility" [P1]
  - Problem: gap in understanding of TCP congestion control for mobile LTE users [P1]
  - Gap: "little systematic research on 'in the wild' TCP performance for driving at high speeds" [P2]; BBR "has yet to be evaluated over 4G LTE" [P2]
  - This paper: detailed measurement study, CUBIC vs BBR, tier-1 US carrier, interstate driving [P1, P3]
  - Approach: servers inside carrier AS, one per CCA, LG G2 phone downloading 20 MB files, 40 iterations per suite, two days of driving [P14-P23]
  - Findings: similar throughput, BBR much lower self-inflicted delay; for 1 MB BBR higher throughput and higher delay [P4]
  - Implications: queue-limiting algorithms help, yet buffering exploits LTE variation; data useful for models and simulations [P53]
- Design decisions with justification:
  - Three servers, one per CCA | same hardware/switch for fair comparison | "connected to the Internet through the same HPE 6120XG 10 Gbps switch" [P14]
  - Treat CUBIC k3.19 and k4.8 as separate CCAs | kernel difference | "treating each as separate CCAs for this study" [P12]
  - Fair queuing and pacing only on BBR server | recommendation of BBR authors | "Based on recommendations by Cardwell et al. [4], we enable fair queuing and pacing" [P15]
  - Random-content 20 MB files | avoid caching | "(to avoid any possible caching)" [P18]
  - tcpdump 300 bytes/packet | full TCP headers | "to provide complete TCP headers" [P18]
  - Lock phone to Band XIII | no continuous AWS coverage on highways | "Since no U.S. carrier provides continuous AWS coverage along highways, the smart phone is locked to Band XIII" [P20]
  - Also analyze first 1 MB of flows | most LTE flows are small | "to represent small downloads, we also analyze our packet traces truncated" [P36]
  - No per-CCA radio breakdown | SINR distributions overlap | "we do not present breakdown by CCA for further physical and medium access control layer analysis" [Fig 3 caption block]
  - MTU 1428 | GTP headers | "avoiding fragmentation on the LTE network" [P15]
- User study details: not applicable (no participants; one driver, one phone; "driver break between suite runs" [P21]). IV = CCA (3 levels: CUBIC k3.19, CUBIC k4.8, BBR); download size (20 MB, first 1 MB). DVs: throughput, RTT, self-inflicted delay, duplicate ACK share, retransmission share, SINR, modulation, handovers. Within-trial serial order of servers; 40 iterations/suite, 3 suites per trip, 2 trips; "700+ 20 MB files" [P51]. No questionnaires, no exclusions stated.
- Analysis performed and order: radio characteristics first (SINR distribution, modulation vs SINR, RTT ping vs TCP, throughput vs SINR, cell towers, throughput vs handovers), then single-trial time series (bytes in flight, RTT), then throughput CDF + Table 1 (mean, SD, median, 95% CI), 1 MB truncation, self-inflicted delay CDFs, duplicate ACK and retransmission CDFs, final throughput-vs-delay scatter with CI error bars (Figs 16-17). No hypothesis tests; significance judged by overlapping 95% CIs.
- Claim scoping: results scoped to one carrier, one route, Band XIII, one phone; hedges "suggesting", "likely insignificant", "may not carry over to LTE"; comparisons with prior work to "confirm" or contrast; "To the best of our knowledge" for novelty.
## 2. Section-by-section move map
### Abstract - purpose
[P1] context-gap-method-result: 4 sentences | template: {Technology} presents {features}. These challenges have led to a gap in {understanding}. To further understanding, we conduct {study} comparing {A} with {B}. Our results show {A} and {B} generally have {finding}, but {B} has significantly {finding}.
### 1 Introduction (heading missing in extract) - purpose
[P2] importance + gap: states why LTE matters, cites studies in a bracket list, "unfortunately" gap, consequence, "Moreover" second gap | template: {Feature} is one of the most important features of {tech}, providing {benefit}. While studies have helped to better understand {X} [refs], unfortunately, there has been little systematic research on {Y}.
[P3] approach statement: "To better understand ... we collect real-world network traces" with route, hours, miles (km) | template: To better understand {Y} and provide {value}, we collect {data} while {doing} {route}, about {N} hours and {M} miles ({K} km).
[P4] numbered results list: six findings in one semicolon-joined sentence with 1) ... 6) | template: Our results show that: 1) {finding}; 2) {finding}; ... 
[P5] roadmap: one semicolon-joined sentence over Sections 2-6 | template: The rest of paper is organized as follows: Section {n} {verb}s {x}; Section {n} {verb}s {y}; and Section {n} concludes.
### 2 Related Work - purpose
[P6] prior-work cluster with limitation: three authors, each "Author et al. [n] studied X. Although/While their results..., they do not..." | template: {Author} et al. [{n}] {studied} {topic}. While their results {show}, {limitation}.
[P7] closest work: "Most closely related to our study" | template: Most closely related to our study, {A} et al. [n] and {B} et al. [n] investigated {X}. Although they used {Y}, their {limitation}.
[P8] differentiation: "Our work differs from the above by providing..." plus confirmation opportunity | template: Our work differs from the above by providing {contrib}. Plus, we have an opportunity to confirm {prior} with {ours}.
### 3 Methodology (3.1 Congestion Control Algorithms, 3.2 Experiment Setup, 3.3 Driving Scenario) - purpose
[P10-P11] lead-in: "Our study focuses on three TCP CCAs:" | template: Our study focuses on {N} {items}:
[P12] bullet-style definition of CUBIC with kernel versions | template: {Name} – {description}. So, {design decision}.
[P13] BBR definition and server configuration | template: {Name} [n] – {description}. One of our testbed servers runs {config}.
[P14] overview of when/where + hardware | template: We perform measurements on {network} while {activity} on {dates}. Before starting, we setup {servers}...
[P15, P17] server configuration deviations with i) ii) enumeration | template: All {params} are set to default, except for {n}: i) {a}; and ii) {b}.
[P18] software and logging; note on dedicated servers | template: Note, {servers} are dedicated to our performance study.
[P19] client phone spec | template: The client smart phone is {model} with {specs}, running {OS}.
[P20] spectrum and band lock with "Since" justification
[P21] test suite structure: iterations, pings, pauses, total time
[P22-P23] driving route/schedule: "As shown in Figure 2", dates, speed, distance, repetitions
### 4 Radio Network Characteristics - purpose
[P25] section lead-in: one sentence | template: This section analyzes select {X} as one aspect of {Y}.
[P26] figure paragraph: background fact, Figure 4 intro, axes, three bins described | template: {Fact}. Figure {n} shows {chart} of {x} used for {y}. The x-axis is {var}, and the y-axis is {var}. For {best}, {result}. For {worst}, {result}.
(Caption-block paragraphs: Figs 3, 9, 10, 11 each "Figure N shows ... From the figure, ... suggesting ..." plus comparison with prior work and a future-work sentence for handovers.)
### 5 TCP Performance (5.1 single trial/bytes in flight, 5.2 throughput distribution, 5.3 RTT, 5.4 throughput and SINR, 5.5 handovers, 5.6 self-inflicted delay) - purpose
[P28] illustration: single trial, conditions, Figure 5 left/right, averages, confirmation of prior simulation | template: For illustration, this section compares {A} and {B}. In Figure {n}, the left figure compares {x}, while the right figure shows {y}.
[P29] reading time series: "From the figures, {A} ...; {B}, on the other hand, ..." | template: From the figures, {A} {does X}. {B}, on the other hand, {does Y}. Although {B} can {z}, it is unlikely to {w}.
[P30] CDF intro: "For a core measure of performance, Figure 6 shows ..." and Table 1 | template: For a core measure of performance, Figure {n} shows {chart}, with the x-axis {var}.
[P31, P34] reading CDF/Table: Q1/Q3, max vs theoretical, overlapping CIs, comparison to Nguyen, Xiao, Cardwell using "For comparison"
[P36] 1 MB truncation justification with "Since" and Huang et al. [5]
[P38] RTT measurement methods enumerated i) ii)
[P40] SINR as key metric with citation
[P42-P43] handover definition (two reasons i, ii) and standards caveat
[P45] self-inflicted delay definition and calculation
[P46-P47] reading CDFs of delay: 20 MB then 1 MB with "(50 ms versus 25 ms)"
[P48] duplicate ACK/retransmission figs with "should further aid"
[P49-P50] Figures 16-17 scatter reading: statistical significance by CI overlap; "the story is reversed"
### 6 Conclusions and Future Work - purpose
[P51] summary of what paper presents: "This paper presents the first of its kind..." + scale numbers + novelty claim
[P52] summary of results ("Analysis shows ...")
[P53] implications: bufferbloat, buffering benefit, data useful for models; future work only in captions ("We leave ... as future work")
### Acknowledgments
[P54] thanks shepherd, reviewers, colleagues | template: We would like thank our {role}, {name}, and the anonymous {venue} reviewers for their valuable feedback.
## 3. Signature phrasing
Section openers
- "This section analyzes select radio network characteristics as one aspect of LTE performance." [P25]
- "Our study focuses on three TCP CCAs:" [P11]
- "The rest of paper is organized as follows:" [P5]
- "This paper presents the first of its kind measurement study comparing TCP CUBIC (x2) and BBR" [P51]
Paragraph openers
- "For illustration, this section compares a single trial of BBR and CUBIC (k4.8)5 over time." [P28]
- "For a core measure of performance, Figure 6 shows the cumulative distribution of TCP throughputs over all trials" [P30]
- "Most closely related to our study, Eneko et al. [2] and Remi et al. [10] investigated performance" [P7]
- "Traditionally, TCP increases data rates until it saturates the bottleneck queue." [P45]
- "We perform measurements on a tier-1 wireless carrier while driving in Southern New England (U.S.)" [P14]
Transitions
- "CUBIC, on the other hand, exits from slow start early in the download (around 0.5 seconds)" [P29]
- "On the other hand, the lower self-inflicted delay for BBR is about one-third that of CUBIC" [P50]
- "However, most of the BBR distribution is similar to that of CUBIC, with overlapping confidence intervals" [P34]
- "Plus, we have an opportunity to confirm some of the simulated results" [P8]
- "Moreover, the new Bottleneck Bandwidth and Round-trip propagation time (BBR)" [P2]
Introducing figures/tables
- "Figure 4 shows a histogram of the downlink modulations used for different SINRs." [P26]
- "Table 1 summarizes the means, standard deviations, medians and 95% confidence intervals (CI) of the means." [P30]
- "Figures 12 and 13 depict CDFs of the self-inflicted delays." [P46]
- "In Figure 5, the left figure compares the bytes in flight" [P28]
- "The x-axis is the recorded SINR (in dB) clustered into 5dB bins" [P26]
Reporting results and numbers
- "The BBR flow averaged 45 Mbps and the CUBIC flow averaged 36 Mbps." [P28]
- "From the figures, BBR transmits aggressively during its initial probing phase showing a packet and RTT burst" [P29]
- "For the 1 MB download, BBR has a slightly higher median delay (50 ms versus 25 ms)" [P47]
- "For the best radio conditions (SINRs greater than 20dB), more than 90% of TBs are transmitted in 64 QAM" [P26]
- "From the figure, throughput correlates strongly with SINR." [Fig 9 caption block]
Statistical reporting
- "the overlapping confidence intervals mean the measured difference is not statistically significant." [P50]
- "BBR has significantly fewer duplicate ACKs than either version of CUBIC" [P48]
- "with Q1 (the first quartile) at about 7 Mbps and Q3 (the third quartile) at about 20 Mbps" [P31]
- "with error bars (vertical and horizontal) showing 95% confidence intervals on the means." [P49]
Describing the game/system
- "A custom PHP script dynamically generates 20 MB files with random content (to avoid any possible caching)" [P18]
- "BBR [4] – a new congestion control algorithm which calculates the congestion window size" [P13]
- "All three servers run Apache 2.4.7 with PHP 5.5." [P18]
Procedure/participants/hardware
- "Our measurement test suite contains 40 test iterations." [P21]
- "The suite pauses about 10 seconds between iterations." [P21]
- "The client smart phone is an LG G2 VS980 with 2GB RAM" [P19]
- "The average driving speed is 65-70 mph (about 30 m/sec)." [P23]
Citing prior work
- "Huang et al. [5] studied the performance of TCP over LTE through packet traces collected from a carrier's network." [P6]
- "Although their results confirm shorter round-trip times over LTE compared to 3G, they do not provide physical nor medium access control layer analysis." [P6]
- "For comparison, Nguyen et al. [8] only report a throughgput of 2-4 Mbps when simulating vehicle mobility in ns-3" [P34]
Hedging/limiting
- "suggesting BBR's throughput benefits may not carry over to LTE." [P34]
- "it is unlikely to fully utilize the radio link resources for the duration." [P29]
- "possibly due to timers on the end systems" [Fig 8 caption block]
Limitations
- "making it difficult to determine how well their results match real highway driving conditions." [P7]
- "(such settings are not known to impact CUBIC performance and generally are not enabled)" [P17]
Future work
- "We leave more detailed analysis of the impact of handovers on TCP performance as future work." [Fig 10 caption block]
Conclusion closers
- "The data from this study should be helpful for future models and simulations of LTE networks" [P53]
- "To the best of our knowledge, not only is this the first study analyzing BBR" [P51]
Abstract sentences
- "Our results show CUBIC and BBR generally have similar throughputs, but BBR has significantly lower self-inflicted delays than CUBIC." [P1]
- "These challenges have led to a gap in the understanding of the effectiveness of TCP congestion control algorithms" [P1]
## 4. Figures and tables
- Fig 1 | 3 Methodology | diagram of setup and driving scenario | CCAs, servers, route | "Measurement Setup and Driving Scenario" title-case noun phrase, no period | "Figure 1 depicts details of our measurement methodology." | opens the section, text first
- Fig 2 | 3.3 | map | route Worcester-Morristown | "Driving Route" | "As shown in Figure 2, our highway driving measurements are between Worcester, MA and Morristown, NJ" | before/at first reference
- Fig 3 | 4 | CDF/trendlines of SINR per CCA | x SINR, line per CCA | "SINR Distribution" no period | "Figure 3 shows the distribution of Signal to Interference-plus-Noise Ratios" | after text
- Fig 4 | 4 | histogram stacked by modulation | x SINR 5 dB bins, y % TBs | "Downlink modulation vs. SINR" | "Figure 4 shows a histogram of the downlink modulations used for different SINRs." | after
- Fig 5 | 5.1 | two time series (bytes in flight; RTT) | left/right panels | "Single Trial Downlink for BBR and CUBIC (k4.8)" | "In Figure 5, the left figure compares the bytes in flight" | after
- Table 1 | 5.2 | summary table | mean, SD, median, 95% CI per CCA | "Summary Statistics of TCP Throughputs" | "Table 1 summarizes the means, standard deviations, medians" | with Fig 6
- Fig 6/7 | 5.2 | CDF of throughput; full and 1 MB | x throughput, line per CCA | (caption not in extract) | "Figure 6 shows the cumulative distribution of TCP throughputs over all trials" | after
- Fig 8 | 5.3 | CDF of RTT, ICMP vs TCP | | "TCP/Ping RTT Distribution" | "Figure 8 compares the cumulative distributions of RTTs" | after
- Fig 9 | 5.4 | boxplots | y throughput, x SINR 5 dB bins | "TCP Throughput vs. SINR" | "Figure 9 compares the TCP throughputs (the y-axis) for different SINRs (the x-axis)" | after
- Fig 10 | 5.5 | distribution of serving/detected cell towers | | "Cell Sector Distributions" | "Figure 10 shows distributions of the number of serving and detected cell towers" | after
- Fig 11 | 5.5 | boxplots throughput vs handovers | | "TCP Tput. with Handovers" | "Figure 11 shows distributions of throughputs (y-axis) versus number of handovers (x-axis)" | after
- Figs 12-13 | 5.6 | CDFs of self-inflicted delay | | (caption partial: "Self-inflicted Delay Distribution") | "Figures 12 and 13 depict CDFs of the self-inflicted delays." | after
- Figs 14-15 | 5.6 | duplicate ACK and retransmission distributions | | "Duplicate ACK Dist.", "TCP Retransmission Dist." | "Figure 14 shows the distribution of duplicate ACKs (x-axis)" | after
- Figs 16-17 | 5.6 | scatter, one point per CCA with CI error bars | y throughput, x self-inflicted delay | "Throughput vs. Self-inflicted Delay with error bars (vertical and horizontal) showing 95% confidence intervals on the means." | "For the full downloads, Figure 16, BBR has higher average throughput" | after
- Observation: captions are short noun-phrase titles (2-8 words, abbreviations like "Tput.", "Dist."), no final period; the reading of the figure goes in the body text (the extract places those reading paragraphs in a caption block).
## 5. Numbers, units and statistics conventions
- Units: Mbps, KB/MB/GBytes ("20 MBytes", "20 MB"), dB with and without space ("5dB bins", "0 to 30 dB", "20dB"), "ms" for times ("40-80 milliseconds" in abstract, "80 ms" in body), "mph" with km in parentheses: "400 miles (675 km)"; "65-70 mph (about 30 m/sec)"; "100 kph".
- Ranges with hyphen: "40-80", "5-10%", "2-4 Mbps"; multiples "2x to 25x".
- Percentages: "more than 90%", "median less than 1% versus about 5-10%", "only 35% of the TCP downloads"; "about 50% higher".
- Means/CIs: reported in Table 1 as mean, SD, median, 95% CI; prose gives "95% confidence intervals on the means"; no "M =" or "SD =" notation in prose.
- Tests: none; "overlapping confidence intervals mean the measured difference is not statistically significant" [P50]; "significantly" used for CI-separated differences ("significantly lower", "significantly fewer").
- No effect sizes, no p-values.
- Approximate counts with "about", "around": "about 8 hours", "around 500 KB", "about 1 hour".
- Comparison idiom "(50 ms versus 25 ms)", "(median less than 1% versus about 5-10%)".
- Numbers under ten spelled in prose ("three servers", "two consecutive weekdays") but "40 test iterations", "3 seconds" and "3 ICMP pings" appear as digits for measurements.
## 6. Notable absences
- No participants, questionnaires, QoE ratings, or ethics statement.
- No formal hypothesis tests, p-values, or effect sizes.
- No "Limitations" section; no explicit threats-to-validity paragraph.
- No first-person "I"; no contribution bullet list (numbered findings instead).
- No discussion section separate from the conclusion; future work lives in one caption-block sentence, not the conclusion.
- No equations in the extract; no related-work subsection headings.
- No statement of research questions or hypotheses.
## 7. Twelve rules for an imitator
1. Open the abstract with the technology and its features, then a gap sentence beginning "These challenges have led to a gap", then "we conduct a detailed measurement study comparing".
2. End the abstract with "Our results show" plus one finding and a "but" contrast, using "significantly" for the key difference.
3. In the introduction, name the gap with "unfortunately, there has been little systematic research on", and bracket several citations "[2, 5, 7, 10, 13]".
4. Give the results as one numbered list inside a sentence: "Our results show that: 1) ...; 2) ...".
5. Write the roadmap as one semicolon-joined sentence: "Section 2 summarizes ...; Section 3 describes ...".
6. In related work, write "Author et al. [n] studied X. Although/While their results ..., they do not ..." and end with "Our work differs from the above by providing".
7. Describe the testbed in first-person present: "We perform ...", "Our measurement test suite contains 40 test iterations", and enumerate deviations with "i) ... ii) ...".
8. Introduce each figure with "Figure N shows {chart} of {var}. The x-axis is ..., and the y-axis is ...", then read it with "From the figure, ...".
9. Compare two systems with "{A}, on the other hand, ..." and give paired numbers "(50 ms versus 25 ms)".
10. Call a difference significant only when 95% confidence intervals do not overlap, and say so: "the overlapping confidence intervals mean the measured difference is not statistically significant".
11. Tie your numbers to prior work with "For comparison, {Author} et al. [n] report ...", using present-tense report verbs.
12. Close with "This paper presents the first of its kind ..." then "To the best of our knowledge", then implications ("should be helpful for future models"), keeping captions as short title-case noun phrases without final periods.
