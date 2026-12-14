# Anatomy: Implementation of the SEARCH Slow Start Algorithm in the Linux Kernel (C-Conf-2024_search-netdev-24)
## 1. Study type and thinking process
- Study type: system/implementation + measurement study (short conference paper, NetDev 0x18; no human participants).
- Research questions / goals (inferred; none are numbered or stated as questions). Closest stated goals: "In this paper, we implemented search as a Linux kernel v5.16 module, illustrate its performance over GEO satellite links by example, and evaluate SEARCH over Wi-Fi." [P1]; "This paper continues to contribute to SEARCH with a Linux kernel implementation and preliminary evaluation over WiFi." [P14]
- Motivation chain:
  - Context: slow start should double cwnd each RTT until the congestion point, then exit [P1, P2].
  - Problem: default Linux TCP Cubic with HyStart exits prematurely (especially wireless/GEO); without HyStart it exits too late and loses packets [P1, P2].
  - Gap: other slow-start work does not "focus on the fundamental problem of avoiding an early exit" before capacity yet exits before congestion [P13].
  - This paper: describes SEARCH version 2 as a Linux kernel module, "Active work on the SEARCH algorithm is continuing" [P4].
  - Approach: compare delivered bytes against expected (doubled previous-RTT) bytes, smoothed by a sliding window of bins, normalized, with a threshold [P3, P17, P44].
  - Findings: over GEO the exit happens near capacity with far fewer retransmissions; over Wi-Fi SEARCH is faster than HyStart-on and loses less than HyStart-off and BBR [P69, P90, P91].
  - Implications: open-source module; plan to upstream into mainline Linux and QUIC libraries [P92].
- Design decisions with stated justification:
  - Sliding window of bins | memory and compute cost | "Since tracking individual segment delivery times is prohibitive in terms of memory use" [P17]
  - WINDOW FACTOR 3.5 | FFT of RTT peaks across GEO, LEO, LTE, WiFi give factors 3.33/2.8/3.75 | "This supports using a window factor of 3.5 as a balance across the factors" [P50]
  - THRESH 0.35 | small to exit near capacity but large enough to avoid noise | "must be large enough not to trigger an exit from slow start prematurely" [P51]
  - 10 bins (W) | sensitivity sweep 5 to 40 bins | "a bin size 10 of provides nearly identical performance as SEARCH running with more bins" [P57]
  - GEO PEP deactivated | simulate encryption cases | "deliberately deactivated to simulate conditions where encryption or other constraints preclude PEP usage" [P63]
  - Median throughput after slow start as congestion-point bitrate | one-way delay technique fails at low RTT | "this technique is not effective for networks with low RTT, such as Wi-Fi" [P89]
  - Two RSSI locations (strong -53 dBm, weak -64 dBm) | chosen from a campus-wide RSSI survey | "To find two different locations with suitably-different signal strenghts" [P85]
  - 6-minute pause between rounds | system stabilization | "the client paused for about 6 minutes to allow system stabilization" [P84]
  - TSO off at server, GRO off at client | not justified in text [P82]
- User-study fields: not applicable (no participants). Experimental factors instead: IV = TCP configuration (HyStart on, HyStart off, BBR v1.0, SEARCH), 4 levels; second IV = RSSI location (strong, weak). DVs = download time, slow-start exit time, retransmitted packets, throughput/goodput, RTT, cwnd. Repeated measures: 200 cycles in 24 hours, 800 downloads per session, each download 3 s then 7 s pause, configuration order fixed sequentially (1 to 4, no randomization stated). Hardware: server i5-8500 3 GHz, 8 GB, Mint-20.3 kernel 5.10.79; client Core Ultra 7 155U, 16 GB, Ubuntu 22.04 kernel 6.8.0; iperf3 [P81-P84]. GEO: Viasat-2 beam, EC2 server (Fig. 1 caption). No questionnaires, practice rounds, exclusions, compensation.
- Analysis actually performed: FFT of RTT time series for window size [P47-P50]; worked numerical example for threshold [P52-P53]; sensitivity sweep over bins [P57]; single-run example time series over GEO (Figs. 2-3); mean download time vs file size with 95% CIs (Fig. 4a); CDF of retransmissions (Fig. 4b); RSSI map and scatter (Figs. 6-7); CDF of median throughput (Fig. 8); means with standard error (Figs. 9-10). No inferential tests, no p-values. Order: algorithm, parameter justification, previous results, GEO example, GEO comparison, Wi-Fi setup, Wi-Fi results, conclusions.
- Scoping/hedging: "preliminary test results" [P4]; "preliminary evaluation" [P14]; results qualified with "likely", "generally", "approximately", "almost always"; examples framed as single illustrations ("by example"); previous full results delegated to [8]. Generalization is claimed cautiously: "shows the approach effective beyond the TCP stack" [P14]; "consistently has lower download times" [P91].
## 2. Section-by-section move map
### Abstract - purpose
- [P1] Problem-solution-evidence summary in 8 sentences: states mechanism, flaw of default, flaw of alternative, own algorithm, prior work, present contribution, headline result, availability | template: {Mechanism} is designed to {goal}. Unfortunately, {default} can {flaw}. However, without {X}, {flaw2}.
### 1 Introduction - purpose
- [P2] Background and problem: explains slow start, then both failure modes (early exit, late exit) | template: Exiting slow start too {early} curtails {ability}, a setback that is particularly pronounced in {condition}.
- [P3] Approach: names the algorithm, gives the principle, adds normalization and smoothing | template: To determine {X}, the {actor} can monitor {Y} and compare that to {Z}. We call our approach {Name} ({ACRONYM}).
- [P4] Scope plus roadmap: version statement, ongoing work, section-by-section sentences | template: The paper is organized as follows: The {Section} section {verb} {content}.
### 2 Related Work - purpose
- [P5] Cited-work summary: propose, perform, find, compare | template: {Author} et al. [{n}] propose {technique} for {goal} by using {method}.
- [P6-P7] Cited work (Ye et al.), split by a footnote artifact: algorithm, mechanism, result | template: {Author} et al. [{n}] propose {name}, which improves {X}. With this method, they find {result}.
- [P8] Cited work (Gal et al.) plus contrast of loss-based vs delay-based | template: {Author} [{n}] introduce {A} and {B} as solutions to {goal}. Unlike these {class}, {class2} {property}.
- [P9] Cited work with limitation | template: {Author} [{n}] present {Name}, {description}. While showing promise, {Name} encounters challenges in {condition}.
- [P10] Cited work with quantitative result | template: {Author} et al. [{n}] present {Name}, a solution designed to {goal}. Comparative experiments show {Name} outperforms ... by up to {n}%.
- [P11] Cited work, short | template: {Author} et al. [{n}] propose {Name}, a method that combines {A} and {B}.
- [P12] Cited work, detailed comparison to default (HyStart++) with inferred weakness | template: Thus, {Name} likely exits slow start prematurely for the same scenarios that {Base} does.
- [P13] Gap statement | template: While the above approaches are all alternatives ... to {X}, unlike {Ours} they do not focus on {fundamental problem}.
- [P14] Own prior work: v1, v2, QUIC, then this paper's contribution | template: Our previous work on {Name} first explored {X} over {Y} [{n}]. This paper continues to contribute to {Name} with {Z}.
### 3 SEARCH - purpose
- [P15] Core concept | template: The concept that {principle} is core to the {Name} algorithm.
- [P16] Challenge (latency variability) | template: One challenge in {task} is {difficulty}. {Explanation of consequence}.
- [P17] Solution (sliding window of bins) with justification in "since" and "(since ...)" clauses | template: To counteract {problem}, {Name} tracks {X} over {Y} in {structure} providing {benefit}.
- [P18-P31] Algorithm 1 pseudocode listing (extraction artifact; line numbers 1-40 with comments such as "// Enough data for SEARCH?").
- [P32] Pointer to listing | template: The {Name} algorithm for {OS} (that runs on the TCP sender only) is shown in Algorithm 1.
- [P33-P36] Variable glossary, one sentence per variable | template: The variable {v} on Line {n} is {meaning}.
- [P37] Constants walk-through (window factor 3.5, 10 bins, 15 extra bins, 25 total, THRESH 0.35) | template: The {param} ({NAME}) is {value}, which is used to {purpose}.
- [P38] Trigger condition | template: After initialization, {Name} only acts when {event} and even then, only when {condition}.
- [P39] update bins explanation by line number, with edge case | template: In function {f}() (Lines {a} to {b}), Line {n} computes {X}.
- [P40-P41] Enough-data check and sums | template: Once the bins are updated, Lines {a} - {b} check if {condition}.
- [P43] sum bins explanation | template: In the function {f}(), {a} and {b} are the indices into {array} for {role}.
- [P44] Decision rule and exit mechanism | template: If {metric} is larger than {THRESH}, that means {interpretation} and slow start exits.
### 4 Parameter Selection - purpose
- [P45] Section roadmap plus deferral to earlier paper | template: This section provides justification and some sensitivity analysis for key {Name} algorithm constants. Details can be found in our previous paper [{n}].
### 4.1 Window Factor (WINDOW FACTOR) - purpose
- [P46] Purpose and tension (large enough yet small) | template: The window size must be large enough to {A}, yet small in order to {B}.
- [P47] GEO FFT analysis with numbers | template: For {link}, the primary peak is at {f} Hz, meaning ... about every {t} seconds.
- [P48] LEO analysis, parallel structure | template: While the RTT periodicity for {link} is not as pronounced as ..., the analysis yields a similar window size.
- [P49] LTE analysis | template: Similarly to the {link}, the {link2} does not have a strong RTT periodicity.
- [P50] WiFi analysis and synthesis of the four factors | template: This supports using a window factor of {v} as a balance across the factors measured so far.
### 4.2 Threshold (THRESH) - purpose
- [P51] Trade-off statement | template: A small threshold is desirable to {A}, but the threshold must be large enough not to {B}.
- [P52] Worked doubling example (1, 2, 4, 8, 16) | template: For example, consider {setup}. ... Thus, {Name} would compute the normalized difference as zero.
- [P53] Worked plateau example with arithmetic in prose | template: The current delivered window is 4+8+16+16 = 44, while the previously delivered window is 2+4+8+16 = 30.
- [P54] Range summary | template: Thus, the norm values typically range from {a} to {b}.
- [P55] Generalization and chosen value | template: The {v} threshold value chosen does this and can be detected about {n} RTTs after reaching capacity.
### 4.3 Number of Bins (NUM BINS) - purpose
- [P56] Trade-off statement (memory vs fidelity) | template: Dividing {X} into bins reduces {Y}. However, more bins provide more {Z}, but require more memory.
- [P57] Sensitivity sweep result | template: Using {settings}, we varied the number of bins from {a} to {b} and observed the impact on {metric}.
### 5 Previous Performance Evaluation - purpose
- [P58] Summary of earlier evaluation [8] | template: Evaluation of hundreds of downloads ... shows {Name} almost always exits after capacity ... [8].
- [P59] Summary of QUIC evaluation [2] with one number | template: Evaluation over a commercial GEO satellite link shows {Name} can provide a median improvement of up to {n} seconds ({p}%).
### 6 Evaluation over GEO Satellite by Example - purpose
- [P60] Section scope sentence (contains typo "shows and example") | template: This section primarily shows an example of {X}, describes {Y}, and compares {A} to {B}.
### 6.1 Measurement Setup - purpose
- [P61] Testbed creation | template: We create a measurement testbed to evaluate {Name} where the client utilizes {link} as {role}.
- [P62-P63] Gateway behaviour and queue parameters | template: The {device} performs {function}, where the queue for each client can grow up to {n} MBytes.
- [P64] Instrumentation and configurations | template: Both the client and server are instrumented to run {tool} for post-experiment analysis.
### 6.2 Results - purpose
- [P65] Collection-time caveat (one sentence paragraph) | template: All examples are collected during local "peak" busy hours.
### 6.2.1 TCP Cubic with HyStart Enabled - purpose
- [P66] Figure walk-through, panel by panel with causal explanation | template: Figure 2(a-d) illustrates the behavior of {X}. Figure 2(a) shows {y} versus time. Because {design reason}, {outcome}.
### 6.2.2 TCP Cubic with HyStart Disabled - purpose
- [P67] Figure walk-through with numbers and consequence for other users | template: Meanwhile, {metric} reach more than {n} Mbps in about the same time period (Figure 2(g)). However, {consequence}.
- [P68] Footnote 3 definition | template: In this report, {term} is interchangeable with "{term2}".
### 6.2.3 TCP Cubic with SEARCH - purpose
- [P69] Contrast with previous case (Like / Unlike) | template: Unlike {B}, the {metric} growth stops being exponential around the {n}th second because {mechanism}.
- [P70] Kernel-level instrumentation figure | template: We instrumented the {module} to report {data}. Figure 3(b) shows {a}, {b} and {c}.
- [P71-P72] Figure legend read and transient state note | template: Note, around {n} seconds, TCP enters a transient "{State}" state, because {cause}.
### 6.3 Comparative Download Performance - purpose
- [P73] Section scope | template: This section compares {metric} over time for {A} versus {B}.
- [P74] Panel label artifact "(b) Bytes in Flight".
- [P75] Summary statement | template: {A} and {B} have similar performance – e.g., both deliver a {n} MB file in around {t} seconds.
### 7 Evaluation over WiFi - purpose
- [P76] Section scope with design summary | template: This section evaluates the performance of our Linux implementation of {Name} over {network}, comparing {A}, {B} and {C} to {D} over {duration}.
### 7.1 Measurement Setup - purpose
- [P78-P80] Campus network description (size, controllers, QoS, DDoS protection, competing use) | template: Figure 5 depicts our Wi-Fi testbed on the {site} campus.
- [P81-P83] Hardware, kernel, tool, configurations, passive voice | template: Performance measurements were conducted using {server} and {client} for bulk TCP downloads.
- [P84] Procedure and counts (3 s, 7 s, 6 min, 200 cycles, 800 downloads) | template: This cycle was repeated {n} times during {t} hours, resulting in a total of {m} downloads per session.
- [P85] RSSI definition, then location selection with map | template: For Wi-Fi connections, the RSSI measures {X}, serving as a crucial indicator of {Y}.
- [P86-P87] RSSI vs throughput relation and variability | template: There is a general correlation between {A} and {B}. However, ... likely due to {cause}.
- [P88] Chosen locations | template: We identified two key locations ... one with strong signal strength (-53dBm) and one with weak ... (-64dBm).
- [P89] Operational definition of congestion-point bitrate | template: Unfortunately, this technique is not effective for networks with {property}. Instead, we use {X} as {Y}.
- [P90] Result summary (verbal ranking of four configurations; figures 8-10 captions carry numbers) | template: Based on these results, {A} results in {best on X} but requires {worst on Y}.
### 8 Conclusions - purpose
- [P91] Summary of what was done and found, with the headline numbers | template: In this study, we evaluated {X}. We illustrated {Y}. Results of {n} downloads ... show {finding}.
- [P92] Ongoing and future work in three sentences | template: Additionally, our intent is to {A}. Furthermore, we plan to evaluate {X} over {Y}.
## 3. Signature phrasing (verbatim; no limitations section exists, so that heading is thin)
### section openers
- "This section provides justification and some sensitivity analysis for key SEARCH algorithm constants." [P45]
- "This section compares download performance over time for SEARCH versus TCP with HyStart enabled and disabled." [P73]
- "This section evaluates the performance of our Linux implementation of SEARCH over WiFi" [P76]
- "This section primarily shows and example of our Linux implementation of SEARCH" [P60]
- "This paper describes the current version of the SEARCH algorithm, version 2." [P4]
### paragraph openers
- "One challenge in monitoring delivered data across multiple RTTs is latency variability for some links." [P16]
- "During slow start, the congestion window doubles each RTT." [P52]
- "After initialization, SEARCH only acts when acknowledgments (ACKS) are received" [P38]
- "We create a measurement testbed to evaluate SEARCH" [P61]
- "All examples are collected during local “peak” busy hours." [P65]
### transitions
- "Unlike TCP Cubic with HyStart disabled, the CWND growth stops being exponential around the 12th second" [P69]
- "Thus, a window size of about 3.5 times the minimum RTT should smooth out the latency variation for this type of link." [P47]
- "Meanwhile, the goodput and throughput reach more than 100 Mbps in about the same time period (Figure 2(g))." [P67]
- "Once the bins are updated, Lines 14 - 16 check if enough bins have been filled to run SEARCH." [P40]
- "Instead, we use the median throughput after slow start as the bitrate at the congestion point." [P89]
- "Additionally, our intent is to upstream SEARCH into the Linux mainstream kernel" [P92]
### introducing figures/tables
- "Figure 2(a-d) illustrates the behavior of TCP CUBIC with HyStart over a GEO satellite link during peak busy hours." [P66]
- "Figure 5 depicts our Wi-Fi testbed on the WPI campus." [P78]
- "Figure 6 illustrates the distribution of RSSI values across different locations on our campus map." [P85]
- "Figure 3(b) shows the congestion window (cwnd), slow start threshold (ssthresh) and corresponding TCP congestion states" [P70]
- "The SEARCH algorithm for Linux (that runs on the TCP sender only) is shown in Algorithm 1." [P32]
### reporting results and numbers
- "the “bytes in flight” reach 70 MB in less than 15 seconds" [P67]
- "SEARCH and TCP Cubic with HyStart disabled have similar performance – e.g., both deliver a 60 MB file in around 17 seconds." [P75]
- "The current delivered window is 4+8+16+16 = 44" [P53]
- "TCP Cubic with SEARCH has far fewer retransmitted packets (Figure 2(l)) than TCP Cubic with HyStart disabled." [P69]
- "HyStart off shows the highest number of retransmissions, approximately 2600 packets" [Fig. 9 text]
### statistical reporting
- "The lines are mean values with the shading showing 95% confidence intervals around the mean." [Fig. 4 text]
- "The shaded areas denote the standard error around the mean." [Fig. 9 text]
- "nearly 20% of the SEARCH flows have no loss compared to only 5% for HyStart disabled flows" [Fig. 4b text]
- "the median throughput for strong RSSI locations is generally higher than for weak RSSI locations" [Fig. 8 text]
- "shows SEARCH can provide a median improvement of up to 3 seconds (14%) compared to the baseline" [P59]
### describing the game/system
- "SEARCH is based on the principle that during slow start, the congestion window expands by one maximum segment size (MSS) for each acknowledgment" [P3]
- "The parameters in CAPS (Lines 1 - 5) are constants." [P33]
- "In function update bins() (Lines 26 to 33), Line 26 computes how many bins have passed." [P39]
- "If norm diff is larger than THRESH, that means the current delivered bytes is lower than expected" [P44]
- "Slow start exit is acheived by setting the slow start threshold (ssthresh) to the congestion window in Line 22." [P44]
### describing procedure/participants/hardware
- "Performance measurements were conducted using a fixed, dedicated on-campus server and a mobile laptop client for bulk TCP downloads" [P81]
- "TCP Segmentation Offload (TSO) was disabled on the server, and Generic Receive Offload (GRO) was disabled on the client." [P82]
- "Each download session lasted 3 seconds, followed by a 7-second pause." [P84]
- "This cycle was repeated 200 times during 24 hours, resulting in a total of 800 downloads per session." [P84]
- "Both the client and server are instrumented to run tcpdump for post-experiment analysis." [P64]
### citing prior work
- "Jasim et al. [1] propose a technique for approximating the TCP congestion window thresholds for high latency connections" [P5]
- "While showing promise, BEST encounters challenges in environments with high variability in estimated bandwidth and RTT" [P9]
- "Our previous work on SEARCH first explored the algorithm (version 1) over GEO and LEO satellite networks [7]." [P14]
- "Unlike these loss-based algorithms, delay-based algorithms preemptively adjust to network conditions." [P8]
- "Details can be found in our previous paper [8]." [P45]
### hedging/limiting
- "Thus, HyStart++ likely exits slow start prematurely for the same scenarios that HyStart does" [P12]
- "However, at higher RSSI values the throughput shows significant variability likely due to the access point being shared" [P87]
- "shows SEARCH almost always exits after capacity has been reached but before packet loss has occurred [8]" [P58]
- "Thus, the norm values typically range from 0 (before the congestion point) to 0.5 (well after the congestion point)" [P54]
### limitations
- "preliminary test results over production GEO satellite networks and WiFi environments" [P4]
- "There is considerable, legitimate on campus use that competes with our experiments" [P80]
- "All examples are collected during local “peak” busy hours." [P65]
### future work
- "Additionally, our intent is to upstream SEARCH into the Linux mainstream kernel" [P92]
- "Furthermore, we plan to evaluate the performance of TCP SEARCH implemented in the Linux kernel over other network environments" [P92]
- "Current ongoing development of SEARCH algorithm is focused on refining the slow start exit strategy" [P92]
### conclusion closers
- "In this study, we evaluated the SEARCH algorithm implemented as a congestion control module in the Linux kernel." [P91]
- "TCP with SEARCH strikes a favorable balance, achieving lower download times while maintaining low packet loss." [P90]
- "We illustrated SEARCH performance compared to TCP Cubic with and without HyStart over a GEO satetellite network." [P91]
### abstract sentences
- "TCP slow start is designed to ramp up to the network congestion point quickly, doubling the congestion window each round-trip time" [P1]
- "However, without HyStart, TCP exits too late, causing unnecessary packet loss." [P1]
- "In prior work, we implemented SEARCH and evaluated it over 4G LTE, low earth orbit (LEO), and geosynchronous (GEO) satellite links." [P1]
- "Over all networks, SEARCH reliably exits from slow after the congestion point is reached but before inducing packet loss." [P1]
- "Our Linux kernel module is open-source and available for general use and further evaluation." [P1]
## 4. Figures and tables
- Figure 1 | 6.1 Measurement Setup | testbed diagram (client, Viasat terminal, satellite, server) | components and links | "GEO satellite measurement testbed." fragment, final period; setup text sits in extracted caption body | text: no explicit reference quoted in extraction | placed with the setup section.
- Figure 2 | 6.2 Results | 12-panel time-series grid (a-d HyStart on, e-h off, i-l SEARCH): cwnd or bytes in flight, RTT, throughput/goodput, retransmissions vs time | rows by configuration, columns by metric | "TCP performance over a GEO link during peak busy hours. (a-d): ..." fragment plus panel key, final period | "Figure 2(a-d) illustrates the behavior of TCP CUBIC with HyStart" [P66] | figure after first reference.
- Figure 3 | 6.2.3 | line plots (a) cwnd, ssthresh, CA state dots; (b) normalized difference with threshold line | colour dots for TCP states; horizontal threshold line | "TCP Cubic Search Example" title case, no final period | "Figure 3(b) shows the congestion window (cwnd), slow start threshold (ssthresh)" [P70] (panel letters (a)/(b) appear swapped between text and caption) | after reference.
- Figure 4 | 6.3 | (a) time vs file size lines with 95% CI shading; (b) CDFs of retransmissions | colour by configuration | "Comparative TCP Download Performance" title case, no final period | "Figure 4(a) shows the time to download a given size file with TCP Cubic with SEARCH" | after reference.
- Figure 5 | 7.1 | Wi-Fi testbed diagram | components | "WiFi measurement testbed." fragment, period | "Figure 5 depicts our Wi-Fi testbed on the WPI campus." [P78] | after reference.
- Figure 6 | 7.1 | campus map with pins coloured green (strong) and red (weak) | colour = signal strength | "RSSI on WPI campus." fragment, period | "Figure 6 illustrates the distribution of RSSI values across different locations on our campus map." [P85] | after reference.
- Figure 7 | 7.1 | scatter, x RSSI, y 3-second throughput; red points mark chosen locations | position | "Relationship between throughput and Wi-Fi RSSI across WPI" no period | "Figure 7 shows the results, where the x-axis is the RSSI measured by the client" [P86] | after reference.
- Figure 8 | 7.1 | CDF of median throughput (Mbps) for strong vs weak locations | colour by location | "Distribution of median throughputs for strong and weak RSSI locations." period | "Figure 8 displays the CDF of median throughput values aggregated from 200 cases per location" (extracted caption body) | after.
- Figure 9 | 7.2 | (a) download time vs size 0-4 MB lines with SE shading and dashed exit-time lines; (b) exit times bars with SE; (c) retransmissions bars with SE | colours SEARCH green, HyStart on red, off purple, BBR blue | long descriptive caption paragraph, sentences, period | "Figure 9 shows the performance for the 200 downloads at the strong RSSI location." | after.
- Figure 10 | 7.2 | same panels at the weak location | same encoding | descriptive paragraph | "Figure 10 shows the same results from 200 download cases conducted at the weak RSSI location." | after.
- Algorithm 1 | 3 SEARCH | pseudocode, 40 numbered lines with // comments | "Algorithm 1 SEARCH 2.0 Algorithm for Linux" | referenced "is shown in Algorithm 1." [P32] | listing precedes the prose that explains it by line number.
- No tables. Caption style is mixed: short fragments (about 5 of 8 end in a period, 3 do not) plus paragraph-length figure captions for Figs. 3-4, 8-10 where the figure walkthrough lives in the caption.
## 5. Numbers, units and statistics conventions
- Digits for all numbers including small ones: "3 seconds", "7-second pause", "6 minutes", "200 times", "5 to 40". Ordinals as digits: "around the 5th second", "12th second".
- Units are spaced and mostly spelled: "36 MBytes", "70 MB", "100 Mbps", "600 ms", "0.5 Hz", "3.30GHz" (unspaced in caption), "-53dBm" (unspaced), "4 ms". "seconds" spelled out far more than "s" ("about 2 seconds", "0.02 seconds"). "MBytes" and "MB" both appear.
- Percent attached: "14%", "44%", "25%", "95% confidence intervals". Decimals: "0.27", "0.35", "3.5", "0.5 Hz".
- Arithmetic shown in prose: "(60-44)/60 = 0.27" [P53]; "(128 - 64) / 64 = 0.5".
- Means and variability: "mean values", "standard error", "95% confidence intervals"; never "M = ..., SD = ...".
- Medians: "median improvement of up to 3 seconds (14%)"; "a median of about 9600 retransmitted packets compared to about 13800".
- Approximation words mark nearly every number: "about", "approximately", "roughly", "around", "nearly", "more than".
- Test reporting: none. No t-tests, ANOVA, p-values, effect sizes. "significantly" used informally: "it takes significantly longer (about 2x over this range)".
- Counts of trials stated flatly: "200 downloads", "800 downloads per session", "hundreds of downloads".
- Significance wording is comparative and ordinal: "SEARCH consistently has lower download times than HyStart enabled, and comparable download times to HyStart disabled and BBR".
## 6. Notable absences (things this paper never does)
- No numbered research questions or contribution bullet list; no "Our contributions are".
- No participants, ethics statement, questionnaires or QoE ratings.
- No inferential statistics, p-values or effect sizes; no mean (SD) notation.
- No Discussion section and no separate Limitations section; the only caveats are "preliminary" and one note about competing campus use.
- No Related Work organized by theme; it is a flat sequence of one-author summaries.
- No tables of results; numeric values live in prose and figure captions.
- No abstract numbers except version names (v5.16, 4G).
- No definitions section for TCP terms beyond inline parentheticals.
- No acknowledgments or ethics text in the extracted body.
- No hedged "we believe" or first-person opinion; no rhetorical questions.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a present-tense statement of how the mechanism is "designed to" work, then "Unfortunately, ..." and "However, without ...", then "we developed the ... (ACRONYM) algorithm [n]".
2. Name the algorithm with a capitalized-letter expansion and acronym on first use: "Slow start Exit At Right CHokepoint (SEARCH)".
3. End the introduction with a roadmap written as a colon plus one sentence per section ("The Related Work section provides ...").
4. In related work, write one or two paragraphs per cited paper using present-tense "propose/present/introduce" followed by "find" or "show", with a closing contrast "unlike SEARCH they do not focus on ...".
5. Refer to own earlier work as "Our previous work on SEARCH first explored ... [7]" and cite it by number, deferring detail: "Details can be found in our previous paper [8]."
6. Describe algorithms line by line using "Line {n}" and "Lines {a} - {b}", one glossary sentence per variable, and constants in CAPS with the name in parentheses.
7. Justify each constant by a stated trade-off ("large enough to ... yet small ..."), a worked numeric example in prose, or a sweep ("we varied ... from 5 to 40").
8. Introduce each figure with "Figure N(a-d) illustrates/shows ..." and read it panel by panel with a causal "Because ..." clause.
9. Describe setup in past passive ("were conducted", "was disabled") but experiment actions in present active ("We create a measurement testbed").
10. State quantities as digits plus spaced unit with an approximator ("about 6 minutes", "approximately 0.02 seconds").
11. Report comparisons as ordinal prose summaries ("lowest ... but requires the most time"), with means plus standard error or 95% CI only in figure captions; no hypothesis tests.
12. Close with "In this study, we evaluated ...", a result sentence with run counts, then ongoing work via "Additionally, our intent is to ..." and "Furthermore, we plan to evaluate ...".
