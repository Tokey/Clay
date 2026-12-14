# Anatomy: Treatment-Based Traffic Classification for Residential Wireless Networks (C-Conf-2015_catnap)
## 1. Study type and thinking process
- Study type: system/implementation (simulation-based evaluation; no human participants). Conference paper (ICNC 2015), short format with "Due to space limitations" cuts.
- Research questions / goals (inferred; none stated as RQs): can an AP classify flows without ports, payloads or training, and treat them so that games, VoIP and video get better QoS than DropTail and close to Strict Priority Queuing (SPQ)?
- Motivation chain:
  - Context: faster broadband, but the wireless AP link "often leaves the wireless AP link as the network bottleneck" [P2].
  - Problem: APs treat all traffic equally, so games, video and VoIP degrade when a file download shares the AP [P3].
  - Gap: port, payload and statistics-based classification are each impractical for residential APs; QoS needs "complicated manual configuration" [P4].
  - This paper: CATNAP, a classifier plus a "treater" in the AP [P5].
  - Approach: classify on three dimensions (response, interactivity, greediness) using header, packet length (EWMA) and fair-share thresholds; four cheap treatments (push, delay, drop, limit) [P7-P17].
  - Findings: better than DropTail everywhere, similar to SPQ; biggest gains for games and VoIP under high latency [P34].
  - Implication: deployable on low-end APs; next step is a real AP (OpenWrt) [P35].
- Design decisions with stated justification:
  - Classify without ports/payloads/training | ports are error-prone, payloads costly and fail with encryption | "without prior training and without relying upon ports or payloads" [P7].
  - Only four non-CPU-intensive treatments | APs have weak hardware | "As wireless APs have limited processors and memory" [P7].
  - Drop only non-response-based flows | dropping TCP triggers retransmission | "As dropping a packet triggers a TCP retransmission" [P10].
  - Packet length for interactivity | interactive apps send small packets | "uses packet length to infer flow type" [P11].
  - EWMA with two weights | quick reaction and stability | "To meet the requirements of quick reaction time and stability" [P12].
  - Greedy threshold at half the fair share | separates non-greedy from greedy flows | "less than Rnint/2 are classified as non-greedy" [P14].
  - Compare to DropTail and SPQ | default AP vs "best case" | "serves as a pre-configured 'best case' competitor" [P22].
  - Disable RTS/CTS, 4 retries, etc. | mimic homes with rooms | "To mimic typical APs in homes partitioned into several rooms" [P23].
  - Report only one foreground flow vs FTP | space | "Due to space constraints, this paper reports only on experiments" [P24].
  - Analysis window 15-105 s | steady state | "to measure performance during steady-state" [P25].
- User study details: not a user study. Simulated (NS-2). Factors: AP (CATNAP, DropTail, SPQ), link rate (11 or 54 Mbps), latency (short 10 ms, mixed, long 102.5 ms one-way), foreground application (VoIP, game, video, Web, FTP). Background: one FTP download. DVs: 10th percentile G-Model MOS (game), 10th percentile E-Model MOS (VoIP), average frame rate (video), response time (Web), throughput (FTP). No participants, questionnaires, practice rounds or exclusions; AP position D1 = D2 = 5 m, 54 Mbps 802.11g or 11 Mbps 802.11b.
- Analysis actually performed: bar-chart comparisons of three APs per latency cluster; two summary tables of percent improvement over DropTail (bold if >10%). No statistical tests, no CIs, no repeated-run counts reported. Order: FTP fairness (Fig. 9), VoIP (Fig. 10), game (Fig. 11), Web (Fig. 12), summary tables I-II (order inferred from captions; video only in tables).
- How claims are scoped, generalized and hedged: scope by omission ("partial results", "see [9] for the full set"); strong verbs ("CATNAP always provides better performance than DropTail"); mild hedges ("slightly better", "noticeably larger", "particularly high benefits"); "a wide range of network conditions"; the conclusion concedes only simulation scope via future work.
## 2. Section-by-section move map
### Abstract - purpose
- [P1] problem+solution+method+result in one paragraph, 6 sentences: context -> "This paper presents X" -> classification -> treatment -> evaluation -> result | template: "As {trend}, {users} can experience {problem} when {condition}. This paper presents {system}, a {descriptor}..."
### I Introduction - purpose
- [P2] context/background with numbers: AP connects home; nominal vs real rates; broadband growth | template: "While {standard} have improved {metric} (e.g., {value}), they rarely reach {top}."
- [P3] problem statement: undifferentiated treatment hurts QoS | template: "By treating {X} equally, {Y} cause {harm} for {apps} when {condition} [n], [n]."
- [P4] gap/prior-work critique: QoS mechanisms, port, payload, statistics methods each fail | template: "While {method} {does X} [n], [n], they are {limit}."; ends with consequence and current product examples
- [P5] this paper + approach + evaluation | template: "This paper presents {technique} that {does X} while {Y}."
- [P6] roadmap, one sentence, semicolon-joined | template: "The paper is organized as follows: Section II describes {A}; Section III discusses {B}; ... and Section V summarizes our conclusions."
### II Treatment-Based Classification - purpose
- [P7] overview: two components, requirements | template: "{System} consists of two major components: the {A} and the {B}."
- [P8] interactivity dimension with justification | template: "Since {apps} are sensitive to {X}, {System} {does Y} while {others} can tolerate {Z}."
- [P9] greediness dimension, refers to Figure 2, treatment of TCP vs UDP | template: "The final dimension in Figure {n} distinguishes {A} (e.g., {x}) that {behavior} from {B}."
### A Identifying response-based/non-response-based flows - purpose
- [P10] rule statement: TCP response-based, UDP not; DNS exception; reason for drop restriction | template: "{System} classifies {X} as {A} and most {Y} as {B}."
### B Identifying interactive/non-interactive flows - purpose
- [P11] principle + Figure 3 walk-through of an SSH trace, with timeline in seconds, then requirement of classifier | template: "Some applications like {X} shown in Figure {n} change their nature from {A} to {B} and back."
- [P12] algorithm: EWMA, weights, pointer to [9], Figure 4 | template: "Figure {n} shows the {metric} for the {flow} in Figure {m}."
### C Identifying greedy/non-greedy flows - purpose
- [P13] equation introduction | template: "The {System} {classifier} first computes {X} ... as the threshold to differentiate {A}/{B}:"
- [P14] where-clause defining symbols; threshold rule | template: "where {C} is {def}, {N} is {def}..."
- [P15] second equation intro | template: "After classifying flows as {A}/{B}, {System} calculates {X} ({symbol}):"
- [P16] where-clause for second equation
### D Treatments - purpose
- [P17] mapping classes to treatments, referring to Figure 5 | template: "After classifying a flow, {System} maps that flow into one of the treatment methods highlighted by {x} in Figure {n}."
### E Example - purpose
- [P18] example set-up referencing Fig. 6 (top repeats Fig. 3, bottom shows bars) | template: "The top of Figure {n} repeats Figure {m} while the bottom provides {encoding}."
- [P19] timeline narration with second marks | template: "Through {t} seconds of {x}, {System} classifies the flow as {A}, but changes ... at time {t}."
- [P20] (text cut by extraction) treatment narration for Fig. 7 | template: "When {X} is {A}, {System} {does Y} and when {B}, {System} {does Z}."
### III Experiments - purpose
- [P21] what was implemented, scope with space limit | template: "We implemented {System} in {tool} [n] and evaluated it over {range}."
- [P22] comparison conditions and queue sizes | template: "The simulation experiments evaluate {System} against {A} (the default {x}) and {B} which serves as {role}."
- [P23] topology (Fig. 8), nodes, distances, rates, parameter settings | template: "In our simulated topology (see Figure {n}), {nodes} connect to {X} from distances ... "
- [P24] wired side, latencies, background client, space-limited scope | template: "Our experiments set {short}, one-way latencies to {n} ms (half of {x} [n])."
- [P25] timing of flows and analysis window | template: "The {background} flow starts at the {n}th second and ends at the {m}th second."
- [P26] game traffic and quality metric | template: "The quality metric for the {app} session is the {metric} [n]."
- [P27] VoIP traffic and metric | template: "Using a traffic generator simulating {x}, {app} traffic is simulated by sending {y}."
- [P28] video traffic and metric
- [P29] Web traffic and metric | template: "The {measure} between {event} and {event} is the {app} session quality."
### IV Results - purpose
- [P30] results intro and caveat on SPQ/FTP | template: "This section presents results for {setup} where {flow} is always {x}."
- [P31] game result vs Fig. 11 | template: "The experiment shown in Figure {n} replaces {A} from Figure {m} with {B}."
- [P32] (starts cut) Web result for Fig. 12 | template: "{AP} has noticeably larger response times than {B} or {C} in all cases."
### V Conclusions - purpose
- [P33] restate system and properties | template: "This paper introduces {System} as a mechanism designed to {do X}."
- [P34] summary of findings | template: "{Extensive experiments} demonstrate it improves {X}, especially benefiting {Y} under {condition}."
- [P35] future work, one sentence | template: "Future work could include {implementation} in {real device}, perhaps using {tool}..."
## 3. Signature phrasing (verbatim)
Section openers
- "This paper presents Classification and Treatment iN an AP (CATNAP), a plug-and-play solution for an AP" [P1]
- "The wireless access point (AP) (see Figure 1) connects residential computers and entertainment devices inside the home" [P2]
- "CATNAP consists of two major components: the classifier and the treater." [P7]
- "This section presents results for two-client NS-2 experiments where flow 2 is always an FTP running in the background." [P30]
- "This paper introduces Classification And Treatment iN an Access Point (CATNAP) as a mechanism" [P33]
Paragraph openers
- "Wireless APs typically do not differentiate traffic." [P3]
- "CATNAP further separates applications into interactive and non-interactive flows based on their delay tolerance." [P8]
- "We implemented CATNAP in the NS-2 network simulator [1]" [P21]
- "The game traffic uses the NS-2 traffic generator for Quake 4 [5]" [P26]
- "CATNAP classifies TCP flows as response-based and most UDP flows as non-response-based." [P10]
Transitions
- "Conversely, residential broadband connection capacities have grown" [P2]
- "While statistics-based classification methods use machine learning techniques" [P4]
- "Since APs have limited ability to detect the application types running over their networks" [P4]
- "As dropping a packet triggers a TCP retransmission" [P10]
- "In general, the remaining wireless clients serve as destinations" [P24]
Introducing figures/tables
- "The final dimension in Figure 2 distinguishes greedy applications" [P9]
- "Figure 4 shows the EMWA packet length for the SSH flow in Figure 3." [P12]
- "The top of Figure 6 repeats Figure 3 while the bottom provides colored horizontal bars" [P18]
- "In the figure, the x-axis is time and the y-axis is packet length in bytes." [P11]
- "Each ‘+’ depicts packet length for one packet." [P11]
- "Figure 9 graphs cumulative throughput for two simultaneous FTP flows on the y-axis." [captions]
- "Differences greater than 10% are shown in bold." [captions]
Reporting results and numbers
- "In this case, DropTail yields poor game quality compared to CATNAP and SPQ" [P31]
- "DropTail has noticeably larger response times than SPQ or CATNAP in all cases." [P32]
- "CATNAP produces performance similar to SPQ in mixed and long latency cases" [P32]
- "The tables show that CATNAP always provides better performance than DropTail" [captions]
- "the video QoS results are less impressive" [captions]
Statistical reporting
- "The quality metric for the game session is the 10th percentile of the G-Model Mean Opinion Score (MOS) value [18]." [P26]
- "The average frame rate is the video session quality metric." [P28]
- "α = 0.6 for non-interactive regions and α = 0.05 for interactive regions" [P12]
- "Each cell in each row in both tables indicates the percentage improvement of CATNAP compared with DropTail" [captions]
Describing the system
- "CATNAP automatically differentiates flow traffic into eight categories" [P5]
- "CATNAP “tames” greedy TCP applications by reducing the advertised window in TCP ACK packets" [P9]
- "The CATNAP treater pushes interactive flows to the head of the transmit queue" [P17]
- "CATNAP reserves without limiting the needed capacity of non-greedy flows." [P17]
Describing procedure/hardware
- "we disable RTS/CTS, set MAC layer retransmissions to 4, set beacon frames to be sent every 100 milliseconds (ms)" [P23]
- "The background flow starts at the 5th second and ends at the 115th second." [P25]
- "The analysis covers from the 15th second to the 105th second to measure performance during steady-state." [P25]
- "One wireless background client runs an FTP download from a server to induce congestion" [P24]
Citing prior work
- "Akamai Technologies reports that the top four countries have more than 50 Mbps peak connections" [P2]
- "Recent studies demonstrate that port-based traffic identification is error-prone [13], [15]" [P4]
- "Using a third-party plugin [2] based on frame sizes extracted from traces" [P28]
Hedging/limiting
- "they rarely reach these top speeds [16]" [P2]
- "Interactive applications tend to transmit data in smaller packets" [P11]
- "most residential wireless APs provide no QoS support" [P4]
- "slightly better performance under long latencies" [P31]
Limitations
- "Although not described here due to lack of space" [P19]
- "Due to space limitations, this paper presents partial results" [P21]
- "Due to space constraints, this paper reports only on experiments where a single foreground application competes" [P24]
Future work
- "Future work could include implementation and evaluation of CATNAP in an actual AP, perhaps using OpenWrt" [P35]
Conclusion closers
- "CATNAP provides better performance than DropTail and similar performance to SPQ" [P34]
- "CATNAP consumes a small amount of resources and requires no manual user configuration." [P33]
Abstract sentences
- "CATNAP is implemented in NS-2 and evaluated against DropTail and Strict Priority Queuing under various network and traffic conditions." [P1]
- "Analysis of the results show CATNAP provides better QoS support for VoIP, games and streaming video applications." [P1]
## 4. Figures and tables
- Fig. 1 | Intro | network topology diagram | residential nodes, AP, Internet | "Typical Residential Wireless Network" (noun phrase, no period) | "The wireless access point (AP) (see Figure 1)" | parenthetical in first sentence of paper
- Fig. 2 | II | 3-D dimension diagram | response, interactivity, greediness | "QoS Dimensions for Most Home Applications" (no period); long descriptive paragraph also in caption area | "The final dimension in Figure 2 distinguishes greedy applications" | reference after the first sentences of II, figure floats near
- Fig. 3 | II.B | scatter of packet length vs time | x = time, y = bytes, '+' per packet | "Packet Length versus Time for SSH Flow" (no period) | "shown in Figure 3" then axes explained in text | first reference mid-paragraph, axes explained after
- Fig. 4 | II.B | line plot, EWMA packet length vs time | time, EWMA length | "EWMA Packet Length versus Time for Classifying Interactive Flows" | "Figure 4 shows the EMWA packet length for the SSH flow in Figure 3." | after
- Fig. 5 | II.D | flowchart of classes to treatments | blue text marks treatments | "Treatment-Based Traffic Classification" | "highlighted by the blue text in Figure 5" | after
- Fig. 6 | II.E | time series with colored bars | classification over time | "CATNAP Classification Example" | "The top of Figure 6 repeats Figure 3" | after
- Fig. 7 | II.E | throughput lines plus treatment bars | FTP green, SSH red, bars = treatment | "CATNAP Treatment Example" | "Figure 7 extends the previous SSH example by adding a concurrent FTP flow" | text sits partly in the caption block
- Fig. 8 | III | topology diagram | W1, W2, AP, gateway, servers | "Experiment Setup" | "(see Figure 8)" | parenthetical
- Fig. 9 | IV | clustered bars | y = throughput; x clusters = latency; bars = CATNAP, DropTail, SPQ | "Average Throughput for Two FTP Flows (54 Mbps link)" | "Figure 9 graphs cumulative throughput for two simultaneous FTP flows" | before analysis
- Fig. 10 | IV | clustered bars | 10th pct MOS | "10th percentile of MOS for UDP-based VoIP (11 Mbps link)" | "Figure 10 displays performance as the 10th percentile MOS" | before analysis
- Fig. 11 | IV | clustered bars | MOS for game | "10th percentile of MOS for Network Game (11 Mbps link)" | "The experiment shown in Figure 11 replaces the VoIP flow from Figure 10" | after text starts
- Fig. 12 | IV | clustered bars | response time | "Average Response Time for Web (52 Mbps link)" | "Figure 12 displays the average response time for a Web flow" | before analysis
- Table I | IV | summary table | percent improvement at 11 Mbps; bold >10% | "QOS IMPROVEMENT FOR CATNAP OVER DROPTAIL (11 MBPS)" (IEEE small-caps, no period) | "Table I (11 Mbps) and Table II (54 Mbps) provide a condensed summary" | first reference precedes tables
- Table II | IV | same at 54 Mbps | as above | "QOS IMPROVEMENT FOR CATNAP OVER DROPTAIL (54 MBPS)" | same | same
- Captions are title-case noun phrases (IEEE style), without final period; the explanation of the figure lives in a descriptive paragraph beginning "Figure N displays/graphs ..." (Figs. 2, 7, 9, 10, 12). Note: Fig. 12 says 52 Mbps while text says 54 Mbps (a likely typo).
## 5. Numbers, units and statistics conventions
- Units spaced: "54 Mbps", "100 Mbps", "69.5 bytes", "30 MB", "1 ms latency", "5m" (once unspaced, "D1 = 5m"), "100 milliseconds (ms)" defined once then "10 ms".
- Ordinals for time points: "the 5th second", "the 115th second", "at the 40th second"; ranges with hyphen: "time 40-65 seconds".
- Spell out small counts in prose: "two dozen", "four non-CPU-intensive operations", "three dimensions"; digits for parameters ("4.0", "7.0", "α = 0.6").
- Symbols in equations: "Rnint/2"; "D1 = 5m"; "L1 to Ln".
- Metrics: "10th percentile of the G-Model Mean Opinion Score (MOS)"; "more than 50 Mbps peak connections".
- No means, SDs, CIs, p-values, effect sizes. Significance wording is non-statistical: "significantly higher frame rate" [captions] used loosely; "noticeably", "dramatically", "slightly".
- Percent: "Differences greater than 10% are shown in bold." Results numbers live in figures and tables, not prose.
- Parameters set in a list of "set X to Y" clauses.
- Citations as bracketed numbers: "[7], [14]" (IEEE separate brackets); "(see [9] for details)".
- Abbreviations defined at first use: "access points (APs)", "Mean Opinion Score (MOS)", "round-trip time (RTT)".
## 6. Notable absences (things this paper never does)
- No numbered research questions or contribution bullet list.
- No related-work section (prior work is only in the Introduction).
- No discussion or limitations section; limitation only as "due to space".
- No human participants, questionnaires, statistical tests, variance or confidence intervals.
- No numbers in the results prose; no effect sizes.
- No first-person "I"; "we" appears only once ("We implemented").
- No hedging in abstract or conclusion about the simulation not being real traffic.
- No cross-reference to Table numbers in the text beyond the one caption-block sentence.
- No acknowledgement or ethical statement in the text extracted.
- No explicit reporting of repeated runs or random seeds.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a trend clause ("As broadband connection capacities increase,") then "This paper presents {Name}, a ..." with an expanded acronym.
2. Make the system the grammatical subject: "CATNAP classifies", "CATNAP pushes", in present tense and active voice; avoid "we" except for implementation ("We implemented").
3. Close the introduction with one semicolon-joined roadmap sentence listing roman-numeral sections.
4. Put prior-work critique in the introduction as "While {method} ... [n], they are {flaw}." with IEEE bracket citations, no related-work section.
5. Define each classification dimension with an "(e.g., ...)" example pair and a "Since ... , {System} ..." justification sentence.
6. Walk through figures with axes spelled out: "the x-axis is time and the y-axis is packet length in bytes."
7. Describe the experiment setup as a chain of present-tense parameter statements ("we disable RTS/CTS, set ...") and state exact numbers with spaced units.
8. Give each application a quality metric sentence: "The quality metric for the {app} session is the {metric} [n]."
9. Mark scope cuts honestly with "Due to space limitations, this paper presents partial results ... (see [9] for the full set of results)."
10. Report results comparatively in words, naming all baselines: "DropTail has noticeably larger response times than SPQ or CATNAP in all cases."; leave numbers to figures and tables.
11. Use title-case noun-phrase captions without periods; put explanatory description in a "Figure N displays ..." paragraph.
12. End with a conclusion in three short paragraphs (restate system, summarize results with "In all experiment cases,", one-sentence "Future work could include ...").
