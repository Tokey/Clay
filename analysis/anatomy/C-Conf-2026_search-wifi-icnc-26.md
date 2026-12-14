# Anatomy: Using SEARCH to Improve TCP Slow Start on Wireless Local Area Networks (C-Conf-2026_search-wifi-icnc-26)
Note on the source text: the extraction lost the opening of Section IV, the Table I/II lead-in paragraphs and the Fig. 4 paragraphs from the body and put them under "CAPTIONS"; I cite those as [CAP]. [P33] starts mid-sentence. Typos ("meium", "This pattern persists at t4", "Figures 2(c) and 2(d)") are PDF/author slips, not style.
## 1. Study type and thinking process
- Study type: measurement study (network performance evaluation of an algorithm already published by the lab; no human participants). Short IEEE conference paper (~2,300 words, 5 numbered sections, 3 figures + 1 multi-panel figure, 2 tables, 11 references).
- Research questions / goals (inferred; none numbered): (1) Does SEARCH, evaluated before only over GEO, LEO and 4G LTE, work on a busy campus Wi-Fi LAN? (2) How do signal strength (RSSI) and throughput vary across campus? (3) Does SEARCH exit slow start in a timely way more often than HyStart on or off? Stated aim: "we aim to evaluate the effectiveness of SEARCH in an ecologically valid Wi-Fi network setting." [P5]
- Motivation chain:
  - Context: Wi-Fi is the "last mile" and contention/interference/fluctuating signal complicate TCP [P2].
  - Problem: exiting slow start too early underutilizes the link, too late causes loss and congestion [P3].
  - Gap: SEARCH "has not yet been evaluated over more commonly used wireless local area networks" [P1]; prior TCP-on-Wi-Fi work targets congestion avoidance or slow start in general [P14].
  - This paper: a performance evaluation of SEARCH on a busy campus Wi-Fi LAN [P1, P5].
  - Approach: survey RSSI/throughput across campus, then pick high/medium/low RSSI locations; 300 iperf3 downloads each, three TCP configurations [P5, P27].
  - Findings: large spatial and temporal variation; SEARCH exits "after the congestion point is reached but before inducing congestion" [P6]; 76% timely exits [P34].
  - Implications: SEARCH "could potentially be adopted in Wi-Fi router firmware or operating-system TCP implementations" [P38].
- Design decisions with stated justification:
  - Real campus Wi-Fi, not simulation | ecological validity | "ecologically valid Wi-Fi network setting" [P5]
  - Compare SEARCH to HyStart on and HyStart off | HyStart on is the Linux default, off is "traditional TCP" | "(i.e., default Linux TCP)" [P5]
  - Pick three locations (high/medium/low RSSI) | RSSI survey and map showed strong/moderate/weak areas | "we selected three locations for a detailed examination" [P19]
  - Measure RSSI from the laptop driver before each download | RSSI is "a key indicator of the quality of wireless connections" [P16]
  - Fixed dedicated server, mobile laptop client, TCP configuration switched at server | control of the variable under test | "with the different TCP configurations controlled at the server" [P25]
  - 10-second pause between rounds | system stabilization | "the client paused 10 seconds to allow for system stabilization" [P27]
  - Run on weekdays during term | representative load | "while classes were in session and campus activity was at normal levels" [P27]
  - Use the median throughput over the first second as the "at capacity" point | the capacity is not visually clear in the trace | "it is not visually clear what the capacity is" [P33]
  - SEARCH smooths delivered-byte measurements | robustness to RTT variance on wireless | "To minimize false signals caused by RTT variance unrelated to congestion" [P22]
  - Three-way exit classification (early/timely/late) | operationalizes "right choke point" | defined in the Table II text [CAP]
- User-study items: not applicable (no participants, questionnaires, compensation, counterbalancing). Equivalent design facts: IV = TCP configuration (SEARCH, HyStart on, HyStart off) x RSSI location (high, medium, low); DVs = throughput, median throughput, exit bitrate (cwnd/RTT), packet loss count over 3 s, exit category; within-session interleaved order (SEARCH, HyStart off, HyStart); 100 repetitions per configuration per location (300 per session, 900 total); each download 3 s, 5 s pause, 10 s after a triple; hardware: server PC Intel i5-8500 @ 3GHz, 8 GB RAM, Mint-20.3, kernel 5.10.79; client MacBook Pro M2 Pro @ 3.4GHz, 16 GB; tool iperf3; capture via server-side tcpdump (Table I) and client Wireshark pcap (Fig. 4a); times: high RSSI 5-6 pm, medium 10-11 am, low 12-1 pm (location and time of day confounded, not discussed).
- Analysis actually performed: descriptives only (mean, standard deviation, median in Table I), scatter of RSSI vs throughput with visual correlation (no coefficient), one worked example run (throughput over time, CDF, cwnd, RTT), percentage tabulation of exit categories (Table II). Order: RSSI map -> RSSI vs throughput -> SEARCH overview -> Table I summary -> link-capacity/exit analysis (Fig. 4, Table II).
- How claims are scoped, generalized and hedged: claims stay comparative and descriptive ("SEARCH works better than TCP with HyStart"); hedges "generally", "mostly", "likely", "could potentially"; scope limited to one campus; generalization only as a possibility for firmware/OS adoption [P38]; no inferential statistics, so "similar, especially considering the standard deviations" [P30] carries the hedge.
## 2. Section-by-section move map
### Abstract - purpose: problem, gap, contribution, headline finding in four sentences
[P1] problem: wireless varies capacity and RTT | template: {Protocol} faces challenges when running over {network type} due to {causes}.
[P1] gap: algorithm works elsewhere, not here | template: {Algorithm} has been shown to improve {X} over {A}, but has not yet been evaluated over {B}.
[P1] contribution: names the evaluation | template: This paper presents a performance evaluation of {X} on {setting}, considering {range of conditions}.
[P1] finding: "Our data shows that..." improvement plus two comparators | template: Our data shows that {X} improves {behavior} in {setting} by {mechanism} compared to {baseline A} and {baseline B}.
### I Introduction - purpose: motivate Wi-Fi/TCP problem, introduce SEARCH (own prior work), state scope, preview findings, roadmap
[P2] context + problem: Wi-Fi as last mile; contention, interference, channel fluctuation, stacked with "Moreover" and "Additionally" | template: Despite its widespread use as {role}, {network} present unique challenges that can significantly impact {metric}.
[P3] mechanism: why slow-start exit matters; early vs late; define "timely" | template: Exiting {early} may result in {A}, while exiting {late} can lead to {B}.
[P4] own solution: "we developed" SEARCH with citations to own papers; how it works; prior evaluations | template: To meet this challenge, we developed {name} as an enhancement to {X} [refs].
[P5] study aim and design in miniature: location survey then three selected sites; baselines defined with "i.e." | template: In this study, we aim to evaluate {effectiveness of X} in {setting}.
[P6] findings preview (no numbers) | template: Our experiments show {variation} ..., even while {looks good}. Moreover, {...}.
[P7] roadmap: one sentence, comma-joined sections | template: The rest of this paper is organized as follows: Section II provides {...}, Section III outlines {...}, and Section V summarizes {...}.
### II Related Work - purpose: position against slow-start and Wi-Fi TCP work; single closing differentiation
[P8] HyStart: how it works, then limitation in wireless | template: {Method} [ref] tries to avoid {problem} by {mechanism}. While effective in {A}, it may {fail} in {B} [ref].
[P9] HyStart++: refinement, then "Nevertheless" limitation | template: {Method} [ref], a refinement to {Y}, attempts to {goal}. Nevertheless, ... may still struggle in {setting}.
[P10] Kabir et al.: four variants, NS-3, result sentence, takeaway | template: {Author} et al. [ref] evaluate {N variants} under {condition} using {tool}.
[P11] Nguyen et al.: BBR vs Cubic, finding, importance | template: {Author} et al. [ref] evaluate {X}. They find that {result} due to {reason}.
[P12] Grazia et al.: BBR inefficiency, propose BBRp, gain with caveat "albeit" | template: {Author} et al. [ref] demonstrate {problem}. To overcome this, they propose {fix}.
[P13] Aoyagi et al.: Mininet Wi-Fi emulator, 14 variants; results slip into past tense | template: {Author} et al. [ref] introduce {tool} for {purpose}. The study highlights {value}.
[P14] differentiation: "Our work complements..." | template: Our work complements the above research by providing {X}, but whereas prior works focus on {A}, our work focuses on {B}.
### III Methodology - purpose: describe measurement setup
[P15] overview: what is compared and the goal | template: This section describes our experimental setup and methodology for evaluating {X} on {setting} and comparing it with {baselines}.
### III.A Wi-Fi Connection Strength - purpose: RSSI definition, campus survey, location selection
[P16] definition of RSSI and its meaning (typically/may hedges) | template: For {X}, the {Term} represents {definition} and is a key indicator of {Y}.
[P17] survey procedure and Figure 1 introduction; colour legend; purpose of the map | template: Figure N charts {what}, superimposed on {background}. Each pin indicates {X}.
[P18] Figure 2 introduced, axes named, reading, caveat with likely cause | template: Figure N shows the results. The x-axis is {A}, and the y-axis is {B}. From the graph, there is {pattern}. However, ...
[P19] selection of three locations | template: Based on {evidence}, we selected {N} locations for {purpose}: one representing {A}, one representing {B}, and one representing {C}.
### III.B SEARCH Overview - purpose: self-contained explanation of the algorithm
[P20] mechanism in plain terms; slow start doubles each RTT; cites own work | template: Before discussing {X}, we present a concise overview of {Y}.
[P21] Figure 3 walk-through with t-labels, then the signal | template: This principle is depicted in Figure N, where {A} is compared with {B}. For instance, at {t}, ...
[P22] smoothing and robustness vs HyStart-type approaches | template: To minimize {problem}, {X} smooths {measurement} across {window}. This makes {X} more resilient to {Y}.
[P23] availability: open source, implementations | template: {X} is open source and has been implemented in {A, B, and C}, allowing {benefit}.
### III.C Testbed - purpose: environment and hardware
[P24] campus network description (controllers, APs, QoS, DDoS, interference); long, informal-technical | template: Our experimental evaluations were conducted on the {site} environment.
[P25] machines | template: For our performance measurements, we used {server} and {client}. The server is {spec}.
### III.D Download - purpose: protocol of runs
[P26] configurations and tool | template: During the experiments, we utilized {X}, comparing its performance with both {A} and {B}.
[P27] run schedule, timing, repetitions, locations, times of day | template: Each download session lasted {t}, followed by a {t2} pause. The process is repeated {N} times, for a total of {M}.
### IV Evaluation - purpose: report Table I and exit analysis (opening paragraph(s) lost in extraction)
[CAP] Table I lead-in: what the table holds, columns defined, how values are given | template: Table I provides a summary of the results derived from the {N} downloads conducted on {site}.
[P28] table layout: rows in blocks | template: The rows are in three blocks, one for each {condition}. Within each block, there is a row for {X}.
[P29] reading across RSSI levels: "From the table," ratios | template: From the table, {A} have about half the throughput as {B}, with slightly higher standard deviations.
[P30] reading across configurations: similar | template: Across the three configurations, {metric} are similar, especially considering the standard deviations.
[P31] packet loss: one sentence | template: For packet loss, {X} has the highest, and with all configurations having a large standard deviation.
### IV.A TCP Link Capacity over Wi-Fi - purpose: define and classify early/timely/late exits
[P32] restates aim, states the measurement approach | template: As mentioned earlier, {X} aims to {goal}. To assess whether {...}, we examined {measure}.
[CAP] Fig. 4 walk-through paragraphs: (a) trace, (b) CDF, (c)(d) cwnd and RTT; verdict "timely" | template: Figure 4(a) shows an example, depicting {measure} over time (in {unit} intervals).
[P33] capacity operationalization (opening lost) | template: So, we use {the median value over the first second} as a measure of the '{term}' point.
[CAP] Table II lead-in: categories defined with dashes | template: Table II compares the exit status for each {config} at each {location}.
[P34] percentage summary of exit categories per configuration | template: {Config} {verb} the lowest percentage of {A} (about {x}%) and the highest percentage of {B} ({y}%).
### V Conclusion - purpose: restate problem, method, findings, adoption, future work (no separate Discussion or Limitations)
[P35] problem restated, near-copy of intro | template: Despite their prevalence, {X} present unique challenges to {Y} due to {Z}, making it difficult for {W}.
[P36] SEARCH restated, prior results with citation, gap | template: {X} is designed to {goal}. Over {A and B}, {X} has been shown to {result} [ref], but has not yet been evaluated over {C}.
[P37] this paper's results summarized | template: This paper presents results characterizing {A}, with {B}. An in-depth performance evaluation ... shows that {X} works better than {Y}.
[P38] practical implication, hedged | template: Since {X} requires only modest modifications to {Y}, {X} could potentially be adopted in {Z}.
[P39] future work, four "can/could" sentences | template: In future work, {X} can be assessed in {...}. Other research efforts could consider {...}. Complementary future work could include {...}.
## 3. Signature phrasing (verbatim; <= 25 words)
**Section openers**
- "Despite its widespread use as a “last mile” connection to the Internet, Wi-Fi networks present unique challenges" [P2]
- "Improving the performance of TCP over Wi-Fi networks has the potential to benefit many Internet users." [P3]
- "In this study, we aim to evaluate the effectiveness of SEARCH in an ecologically valid Wi-Fi network setting." [P5]
- "The rest of this paper is organized as follows: Section II provides a review of related work," [P7]
- "This section describes our experimental setup and methodology for evaluating the performance of SEARCH on a campus Wi-Fi network" [P15]
- "Before discussing the experimental methodology, we present a concise overview of the SEARCH algorithm." [P20]
- "Despite their prevalence, Wi-Fi networks present unique challenges to TCP due to their susceptibility to congestion and interference" [P35]
**Paragraph openers**
- "Commonly deployed TCP variants focus on enhancing TCP’s slow start behavior." [P8]
- "Our experimental evaluations were conducted on the WPI campus Wi-Fi environment." [P24]
- "During the experiments, we utilized the SEARCH algorithm compiled in the server kernel" [P26]
- "Each download session lasted 3 seconds, followed by a 5-second pause." [P27]
- "As mentioned earlier, SEARCH aims to exit slow start after the congestion window has sufficiently grown to reach link capacity without inducing packet loss." [P32]
- "In future work, SEARCH can be assessed in other wireless networks, including 5G," [P39]
**Transitions**
- "Moreover, TCP throughput varies considerably over time, even for high signal strength, well-connected areas." [P6]
- "Additionally, the inherent characteristics of wireless channels, such as fluctuations in signal strength, quality, and propagation" [P2]
- "Nevertheless, like its predecessor HyStart, HyStart++ may still struggle in many wireless environments" [P9]
- "However, at higher RSSI values (better quality), the throughput gain is not uniform." [P18]
- "Hence, under uncongested network conditions," [P20]
- "So, we use the median value over the first second as a measure of the ‘at capacity’ point." [P33]
- "Notably, the exit time occurs after the ‘at capacity’ point, indicating slow start reached capacity." [CAP]
**Introducing figures/tables**
- "Figure 1 charts the distribution of RSSIs at different points, superimposed on our campus map." [P17]
- "Figure 2 shows the results. The x-axis is the RSSI recorded by the client" [P18]
- "This principle is depicted in Figure 3, where the number of delivered bytes" [P21]
- "From the graph, there is a visual correlation between throughput and RSSI." [P18]
- "From the table, the low Wi-Fi RSSI connections have about half the throughput as the meium RSSI Wi-Fi connections" [P29]
- "Table I provides a summary of the results derived from the 900 downloads conducted on the WPI campus Wi-Fi network." [CAP]
- "Figure 4(a) shows an example, depicting throughput over time (in 15 ms intervals)" [CAP]
**Reporting results and numbers**
- "HyStart on (default Linux TCP), mostly had timely exits but still had a modest (about 28%) percentage of late exits and some (5%) early exits." [P34]
- "SEARCH demonstrated the lowest percentage of early exits (about 2%) and the highest percentage of timely exits (76%)" [P34]
- "The strong RSSI Wi-Fi connections are about 50% higher than the medium RSSI Wi-Fi connections" [P29]
- "For packet loss, HyStart off has the highest, and with all configurations having a large standard deviation." [P31]
- "The exit bitrates (computed via cwnd/RTT) are all above the medians." [P30]
**Statistical reporting**
- "The values are the means of the 100 runs for that configuration, with standard deviations in parentheses." [CAP]
- "throughputs (both mean and median) are similar, especially considering the standard deviations" [P30]
- "The ‘Total’ category at the bottom is the average across all Wi-Fi configurations." [CAP]
**Describing the game/system**
- "SEARCH identifies the choke point for exiting slow start by analyzing the relationship between delivered bytes and expected delivery bytes" [P4]
- "SEARCH smooths the delivered-byte measurements across multiple RTTs." [P22]
- "SEARCH is open source and has been implemented in Linux, QUIC, and FreeBSD" [P23]
- "SEARCH runs during TCP slow start and tries to exit to the congestion avoidance phase after reaching the congestion point" [P20]
**Describing procedure/participants/hardware**
- "For our performance measurements, we used a fixed, dedicated on-campus server and mobile laptop client for bulk TCP downloads" [P25]
- "The server is a PC with an Intel i5-8500 CPU @ 3GHz and 8 GB RAM." [P25]
- "To conduct these comparisons, multiple downloads were performed using the iperf3 tool." [P26]
- "After completing one download with each of the three configurations, the client paused 10 seconds to allow for system stabilization" [P27]
- "All datasets were collected on weekdays during the academic year while classes were in session" [P27]
- "WPI has wireless coverage for virtually every building on the 95-acre urban campus." [P24]
**Citing prior work**
- "Kabir et al. [7] evaluate four TCP variants" [P10]
- "Nguyen et al. [8] evaluate TCP BBR’s fairness in a smart device Wi-Fi network compared to TCP Cubic." [P11]
- "Grazia et al. [9] demonstrate TCP BBR’s inefficiency in Wi-Fi bandwidth utilization" [P12]
- "HyStart [4] tries to avoid overshooting link capacity by monitoring RTT increases and inter-packet arrival patterns" [P8]
- "Our work complements the above research by providing additional performance evaluation of TCP" [P14]
**Hedging/limiting**
- "HyStart may trigger early exits in noisy wireless environments, leading to underutilization [5]." [P8]
- "This is likely because of additional factors that affect performance" [P18]
- "Higher RSSI values typically signify stronger signal reception and better network performance" [P16]
- "SEARCH could potentially be adopted in Wi-Fi router firmware or operating-system TCP implementations" [P38]
**Limitations** (no limitations section; only implicit)
- "it is not visually clear what the capacity is and where TCP should have exited slow start" [P33]
- "in environments where kernel updates are feasible" [P38]
- "but has not yet been evaluated over Wi-Fi" [P36]
**Future work**
- "Other research efforts could consider explicitly assessing the effects of contending and cross traffic on SEARCH." [P39]
- "Complementary future work could include performance comparisons between SEARCH and other TCP algorithms" [P39]
- "Other future work can include extending experiments with uplink flows" [P39]
**Conclusion closers**
- "SEARCH works better than TCP with HyStart, exiting slow start in a timely fashion more often" [P37]
- "Since SEARCH requires only modest modifications to CU-BIC slow-start in the Linux TCP stack" [P38]
**Abstract sentences**
- "This paper presents a performance evaluation of SEARCH on a busy campus Wi-Fi LAN, considering a range of network conditions." [P1]
- "Our data shows that SEARCH improves TCP’s initial bandwidth-probing behavior in a campus Wi-Fi environment" [P1]
- "TCP slow start faces challenges when running over wireless networks due to varying capacities and round-trip times" [P1]
## 4. Figures and tables
Fig. 1 | III.A | map with pins | pin location on campus map, colour green (strong) to red (weak) = RSSI | fragment, final period: "Wi-Fi RSSI on the WPI campus." | "Figure 1 charts the distribution of RSSIs at different points, superimposed on our campus map." | after the first reference sentence (same paragraph, caption by figure)
Fig. 2 | III.A | scatter plot | x = RSSI recorded by client, y = 3-s throughput; three selected points in red | fragment, final period: "RSSI versus throughput on the WPI campus." | "Figure 2 shows the results. The x-axis is the RSSI recorded by the client" | immediately after reference; referenced again in [P19] for red points
Fig. 3 | III.B | line chart | x = RTTs (t1...t5), y = delivered bytes; blue = delivered, green = twice delivered one RTT earlier | fragment, final period: "TCP acknowledged delivery of data over time." | "This principle is depicted in Figure 3, where the number of delivered bytes" | after reference
Table I | IV | numeric table in three RSSI blocks (rows SEARCH, HyStart on, HyStart off); columns throughput, median throughput, exit bitrate, packet loss; mean (SD) | long clause, no final period: "SEARCH, HyStart enabled, HyStart disabled over Wi-Fi (throughputs measured from the server-side tcpdump)" | "From the table, the low Wi-Fi RSSI connections have about half the throughput" | table follows its lead-in paragraph
Table II | IV.A | percentage table, rows config x location, columns Early/Timely/Late, "Total" row | clause, no final period: "Exit analysis for SEARCH, HyStart enabled, HyStart disabled over Wi-Fi" | "Table II compares the exit status for each TCP configuration" | after lead-in
Fig. 4 | IV.A | four panels: (a) throughput over time (15 ms bins), (b) CDF of throughput, (c) cwnd over time, (d) RTT over time; dashed lines for median ('at capacity'), exit time | fragment plus sentence, final period: "TCP download performance: (a) throughput over time, (b) throughput distribution, (c) cwnd over time, and (d) RTT over time." | "Figure 4(a) shows an example" | text walks (a), (b), (c)/(d) in order
Caption pattern: figures use short noun-phrase fragments with a final period; table captions carry the TABLE prefix in caps with a colon and no final period; the long definitional work is done in the body paragraph, not the caption (except Fig. 4's key sentence).
## 5. Numbers, units and statistics conventions
- Percentages as digits with "%": "about 28%", "(76%)", "(5%)", "about 50% higher"; approximation words "about" and "modest" in front.
- Units mixed: "3 seconds", "5-second pause", "10 seconds", "15 ms intervals", "first 100 milliseconds", "0.46 seconds", "200 Mb/s", "Mbits per second", "3GHz" and "3.4GHz" (unspaced), "8 GB RAM", "5-6 pm", "95-acre". "ms" once, "milliseconds" once.
- Counts: digits ("100 times", "300 downloads", "900 downloads", "14 Linux-based TCP variants"); words for small quantities ("three locations", "four TCP variants", "three configurations"); "dozens of on-campus locations".
- Descriptives: "The values are the means of the 100 runs for that configuration, with standard deviations in parentheses." Table cells hold mean (SD); prose says "standard deviations" or "large standard deviation", never "SD =".
- Tests: none reported; no p values, no CIs, no effect sizes, no multiple-comparison correction. "visual correlation" [P18] with no r. Significance wording absent; instead "similar, especially considering the standard deviations" [P30].
- Ratios stated loosely: "about half the throughput", "about 50% higher".
- Variable names: RSSI, RTT, cwnd, HyStart on/off, "exit bitrate (computed via cwnd/RTT)"; Wi-Fi hyphenated; "TCP SEARCH" sometimes.
- Time notation: t1-t5 for RTT index in the walkthrough; "2a bytes", "4a" symbolic quantities.
- Citations: IEEE numeric brackets, sometimes stacked "[2], [3]", "Kabir et al. [7]"; "~18 bracket groups in ~2,300 words" (rough).
## 6. Notable absences
- No participants, N, questionnaire, QoE rating, or ethics statement (not a user study).
- No inferential statistics, p values, CIs, effect sizes; no correlation coefficient.
- No Discussion section and no Limitations section; limits appear only as hedges in [P33], [P38].
- No numbered research questions and no contribution bullet list; roadmap is one sentence [P7].
- No Acknowledgments in the extracted text; no dataset or artifact statement besides "SEARCH is open source" [P23].
- No justification for the 3-second download length or for repeating exactly 100 times.
- No acknowledgement of the confound between location and time of day [P27].
- No numeric values quoted for Table I in prose (values live in the table), apart from percentages in [P34].
- No first-person "I"; no direct address; no rhetorical questions; no figures of speech beyond "last mile" and "choke point".
- No related-work tables or taxonomy; each prior paper gets a 2-3 sentence paragraph.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a problem sentence about the protocol or system "facing challenges ... due to" two causes, then "has been shown to ... but has not yet been evaluated over", then "This paper presents a performance evaluation of ...", then "Our data shows that ..." [P1].
2. Start the introduction with a "Despite ..." sentence about widespread use, followed by stacked "Moreover," and "Additionally," sentences listing causes [P2].
3. Introduce the lab's own system in the introduction in first person with citations to the earlier papers: "we developed the ... (SEARCH) algorithm as an enhancement to TCP [2], [3]" [P4].
4. State the aim as "In this study, we aim to evaluate ... in an ecologically valid ... setting", then "Specifically, we assess ..." [P5].
5. Gloss baselines with parenthetical "(i.e., ...)" and examples with "(e.g., ...)" at first use; use curly double quotes for coined terms ("last mile") and curly single quotes for defined labels (‘at capacity’, ‘timely’).
6. Write the roadmap as one sentence: "The rest of this paper is organized as follows: Section II provides ..., Section III outlines ..., ..." [P7].
7. In related work, give each prior paper a 2-3 sentence paragraph in the present tense ("evaluate", "find", "demonstrate", "propose") ending in an evaluative verb ("highlights"); finish with one "Our work complements ... whereas prior works focus on ... our work focuses on ..." paragraph [P10-P14].
8. In methodology, use a section overview paragraph, then lettered subsections; bring in a figure with "Figure N shows ..." then "The x-axis is ..., and the y-axis is ...", then "From the graph, there is ..." [P18].
9. Describe procedure with durations and counts in plain prose ("Each download session lasted 3 seconds, followed by a 5-second pause"; "for a total of 300 downloads") and give hardware as "The server is a PC with an Intel ... CPU @ 3GHz and 8 GB RAM." [P25, P27].
10. Report results from tables with "From the table, ..." and loose ratios ("about half", "about 50% higher"); put per-cell values in tables, not prose; mention "standard deviations" qualitatively [P29-P30].
11. Summarize categorical outcomes in one dense sentence with parenthetical percentages: "the lowest percentage of early exits (about 2%) and the highest percentage of timely exits (76%)" [P34]; no test statistics.
12. Close with a conclusion that re-uses the introduction's opening sentence nearly verbatim, restates results with "shows that", gives one hedged adoption sentence with "could potentially", and ends with four future-work sentences beginning "In future work", "Other research efforts could", "Complementary future work could", "Other future work can" [P35-P39].
