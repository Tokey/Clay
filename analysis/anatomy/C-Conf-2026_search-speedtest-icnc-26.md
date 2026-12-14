# Anatomy: Fast and Effective Bandwidth Estimation Using TCP Slow Start (C-Conf-2026_search-speedtest-icnc-26)
## 1. Study type and thinking process
- Study type: measurement study + system/implementation (a proposed estimator, SS+ = TCP slow start plus the SEARCH exit rule, benchmarked against three commercial/open speed-test tools). No human participants; no QoE ratings.
- Research questions / goals (inferred; no numbered RQs): (1) Can TCP slow start with an early-exit rule estimate available bandwidth as accurately as Speedtest, NDT7 and LibreSpeed? (2) How much less time and data does it need? (3) Does the accuracy/overhead trade-off hold on GEO satellite, 4G LTE and cable? The goal sentence is stated as "We propose a lightweight alternative that leverages TCP slow start as a natural bandwidth probing mechanism." [P4]
- Motivation chain:
  - Context: rate-based apps (video streaming, cloud gaming) need timely capacity knowledge for bitrate and congestion control [P2].
  - Problem: popular speed tests "rely on sustained data transfers", so cost "considerable measurement time and data usage" [P3].
  - Gap: slow start overshoots; "determining the capacity upon overshoot ... is challenging" because heuristics use a hard-coded fraction [P4]; related tools (FastBTS, CUP, SABES) trade accuracy, efficiency and deployment [P14].
  - This paper: SS+ = slow start enhanced with the previously published SEARCH exit algorithm [P4], [P14].
  - Approach: 50 runs per tool per network over GEO, 4G LTE, cable, one client, private servers for SS+, NDT7, LibreSpeed; Speedtest on public servers [P26]-[P30].
  - Findings: SS+ needs the least time and data; accuracy "comparable"; best trade-off in Fig. 3 [P43], [P51].
  - Implications: passive in-app estimation, repeated probes, QUIC, HyStart variants [P46]-[P49].
- Design decisions with stated justification:
  - Private server for NDT7/LibreSpeed/SS+ | remove server variability | "eliminated variability due to server location, routing paths, and backend load" [P26]
  - Keep Ookla Speedtest on public servers anyway | most widely used, familiar to users and operators; contrast of private vs. public paths | "Ookla's Speedtest inclusion in our experiments is a feature" [P27]
  - Download-only | scope | "only the download (server to the client) results are used and reported in this paper" [P28]
  - Same client device for all runs | consistency | "All tests were performed from the same client device to ensure consistency across runs." [P29]
  - 50 runs, interleaved, 11:00 a.m.-7:00 p.m. | limit temporal bias, represent busy hours | "To minimize temporal bias, tests were interleaved across tools" [P30]
  - iperf3 duration 10 s (cable, LTE), 35 s (GEO) | enough traffic to see slow start and a baseline | "These durations ensured sufficient traffic to observe slow start behavior" [P31]
  - Reference = median iperf3 throughput over a sliding window of one average slow-start RTT | windows within a magnitude of base RTT gave similar median | [P39]
  - Normalized absolute difference N as accuracy metric (formula image-only) | compare each tool to reference | [P37]-[P38]
  - Back-to-back measurements for Speedtest | mitigate server drift | "we mitigated these concerns by conducting all measurements back-to-back" [P27]
- If a user study: not a user study. Instead: IVs = tool (SS+, Speedtest, NDT7, LibreSpeed) x access network (GEO/Viasat, 4G LTE/Verizon via iPhone 15 Pro hotspot, cable/Spectrum); DVs = link bandwidth B, bytes sent, download duration, derived normalized absolute difference N; within-condition 50 runs each (4 x 3 x 50 = 600 runs, computed); interleaving as the counterbalancing analogue; hardware: server Intel i5-8500, 8 GB, Linux Mint 20.3, kernel 6.13.10, gigabit Ethernet; client Intel Core Ultra 7 155U, 15 GB, Ubuntu 24.04.2 LTS, kernel 6.11.0 [P26], [P29]; logs plus pcap at client and server [P30]; no questionnaires, practice rounds or exclusions mentioned.
- Analysis actually performed: per-network CDFs of duration and bytes (Fig. 1), summary table (Table I); CDFs of normalized absolute difference (Fig. 2), summary table with mean/std/min/max (Table II); scatter of mean error vs. mean overhead with hand-drawn ellipses (Fig. 3). Order: overhead -> accuracy -> trade-off; within each, GEO -> 4G LTE -> cable. No inferential tests, no CIs, no effect sizes.
- How claims are scoped, generalized and hedged: hedged by "generally", "about", "likely", "comparable"; a controlled-server "key strength" is claimed [P45] while Speedtest variability is conceded and explained with a hedge ("likely due to choosing different servers") [P36]; limits listed as future work (WiFi, 5G, more statistics, user-centric metrics) [P52]; claim of "up to 6x faster" and "10-20x lower data" is stated as upper range.
## 2. Section-by-section move map
### Abstract - purpose
[P1] Five-sentence structure: value statement -> problem with existing tools -> proposed alternative -> evaluation set-up -> result | template: {Accurately doing X} helps {goal} and {goal} for {application class} (e.g., {example}).; Results show that {system} achieves {property} comparable to {baseline}, while significantly reducing {costs}.
### I INTRODUCTION - purpose
[P2] Importance claim: why accurate estimation matters for apps, plus diagnostics | template: Accurate {noun} of {X} is important for {goal} of {application class} such as {a}, {b}, and {c}.
[P3] Existing tools survey in three one-clause descriptions plus limitation | template: {Tool} [{n}] is a {adjective} {kind} that {does what}. / While effective, these tools all rely on {X}, resulting in {cost}.
[P4] Proposal and mechanism: how slow start works, why overshoot is a problem, SEARCH as the fix, claimed benefit | template: We propose a {adjective} alternative that leverages {X} as {role}.; Fortunately, {fix} have been proposed ... One such technique is {name} [{n}] that {does}.
[P5] Evaluation preview with networks and headline result | template: We evaluate {system} against {A}, {B}, and {C} across {n} {conditions}: {list}. Results show that ... by up to an order of magnitude
[P6] Roadmap in one semicolon-joined sentence | template: The remainder of this paper is organized as follows: Section {II} {verb}s {topic}; Section {III} ...; and Section {VI} summarizes our conclusions and possible future work.
### II RELATED WORK - purpose
[P7] Opening framing: topic and two-way split (active vs. passive) | template: {Topic} has been researched as a tool for {goal}. Research approaches typically rely on either {A} or {B}.
[P8]-[P13] One paragraph per cited work, author-as-subject, past tense: "{Author} et al. [{n}] {introduced/proposed/presented/conducted} {Name}, {description}." then 1-2 detail sentences | template: {Author} et al. [{n}] {verb} {Name}, a {adj} {thing} that {does}. {Name} {leveraged/combined} ...
[P8] FastBTS: replaced flooding; Elastic Bandwidth Probing; kept accuracy.
[P9] FastUpBTS: "Building on this" connector; about 90% accuracy.
[P10] CUP: wireless properties plus Bayesian changepoint detection.
[P11] SABES: passive, ACK inter-arrival, neural network.
[P12] MacMillan et al.: side-by-side Speedtest vs. NDT7; "They found that ...".
[P13] Mangla et al.: misinterpretation, equity; "They argued for ...".
[P14] Positioning move: "Despite advances ..." summary of gap, then "Our work takes a different direction" | template: Despite advances in {X}, existing {tools} often involve trade-offs between {a}, {b}, and {c}. Our work takes a different direction by {verb}-ing ...
### III METHODOLOGY - purpose
[P15] Section preview, one sentence | template: This section describes our approach for {doing X}, comparing performance to {baseline}.
### III-A TCP Slow Start for Bandwidth Probing - purpose
[P16] Mechanism explanation in present tense (doubling per RTT, queue, loss, coarse reduction)
[P17] Algorithm description: SEARCH parameters (3.5 x initial RTT window, 10 bins, 0.35 threshold), open source note with footnote | template: To {goal}, we incorporate the previously developed {Name} algorithm [{n}]. {Name} {does}.
[P18] Benefit sentence: near-capacity estimate, less underestimation and less waste
### III-B Metrics and Measurement Approach - purpose
[P19] Lead-in sentence ending in colon | template: To evaluate ..., we recorded the following three metrics during each test:
[P20]-[P22] Link bandwidth (B) with formula; SS+ definition versus other tools | template: {Metric} ({symbol}): {definition}. For {system}, this is ...; for the other tools, we use ...
[P23] Bytes sent definition
[P24] Download duration definition
[P25] Purpose wrap-up: "These metrics allow us to assess ..."
### III-C Testbed and Tool Comparison - purpose
[P26] Server hardware and rationale (private server, same machine for all) | template: To ensure a fair and controlled comparison where possible, we deployed {X} on {machine}.
[P27] Speedtest limitation, mitigation and reframing as feature (long paragraph, "Unfortunately", "Despite", "Also")
[P28] Scope restriction (download only)
[P29] Access networks and client hardware | template: We conducted {measurements} over {n} types of {environment} to capture {range}.
[P30] Run count, interleaving, time window, logging
[P31] iperf3 setup with durations and TSO/GRO note
### IV RESULTS - purpose
[P32] Roadmap of the section with cross-references | template: This section analyzes the results from ... in terms of {A} (Section IV-A), and {B} (Section IV-B), with a summary provided of {C} (Section IV-C).
### IV-A Download Duration and Bytes Sent - purpose
[Caption block, inferred placement before P33] Figure 1 intro paragraph: what plotted, axes, reading direction ("Better values ... left").
[P33] GEO network: "Figures 1a and 1b focus on ..."; duration ranges per tool, bytes per tool
[P34] 4G LTE: same order
[P35] Cable: same order
[P36] "In summary" paragraph with causal hedge for Speedtest
[Table I paragraph, inferred] Table I summarizes; "The numerical results align with the trends".
### IV-B Bandwidth Estimation Accuracy - purpose
[P37]-[P38] Definition of N with equation and variable gloss | template: We calculate the normalized absolute difference (N) as: ... where T is {..}, and B is {..}.
[P39] Reference throughput method and window-size sensitivity check with values
[Fig. 2 intro, inferred] CDFs; "Again, better values ... left"; x-axis clip note.
[P40] GEO description (start truncated: "and 0.8"), Speedtest and NDT7 reading
[Fig. 2b, 2c, Table II paragraphs, inferred] per-network reading, then mean/std/min/max reading
[P41] "In summary" cross-network synthesis
### IV-C Trade-Off Between Accuracy and Overhead - purpose
[Fig. 3 intro, inferred] Each point = network-tool pair; "bottom left corner is better"
[P42] Counter-examples ("NDT7 on the GEO link shows both high error and long durations")
[P43] One-sentence verdict: "These graphs reinforce that ..."
### V DISCUSSION - purpose
[P44] Restate evaluation finding as capability claim, with contrast to long-duration tools
[P45] "A key strength" paragraph: controlled servers vs. Ookla; lesson on endpoints
[P46] Application 1: passive measurement, streaming first chunk
[P47] Extension: periodic re-entry into slow start, aggregation
[P48] Application: QUIC ("Since QUIC encrypts transport headers")
[P49] Alternative exit rules (HyStart, HyStart++) and future work sentence
### VI CONCLUSION - purpose
[P50] Restates what the paper presents and the implementation | template: This paper presents {System}, a {adj} {thing} that {mechanism}.
[P51] Quantified findings: up to 6x faster, 10-20x lower data, error within 10% of other tools
[P52] Future work in one long paragraph: more networks, multi-phase tool, QUIC, user-centric metrics, visualizations, HyStart
## 3. Signature phrasing (verbatim quotes, each <= 25 words, with [P#])
### section openers
- "Accurate estimation of available bandwidth is important for optimizing the performance of rate-based applications" [P2]
- "Several tools are widely used for bandwidth estimation." [P3]
- "We propose a lightweight alternative that leverages TCP slow start as a natural bandwidth probing mechanism." [P4]
- "Research approaches typically rely on either active probing or passive monitoring." [P7]
- "This section describes our approach for evaluating TCP slow start + SEARCH (SS+) as a lightweight bandwidth probing method" [P15]
- "TCP slow start provides a natural mechanism for bandwidth probing." [P16]
- "Our evaluation shows that TCP slow start enhanced so as to exit upon reaching capacity can serve as an efficient bandwidth probing mechanism" [P44]
- "This paper presents SS+, a lightweight TCP-based bandwidth estimation approach" [P50]
### paragraph openers
- "Building on this, Li et al. [9] proposed FastUpBTS for efficient uplink testing." [P9]
- "Figures 1c and 1d present results for the 4G LTE network." [P34]
- "Another extension to SS+ could be to repeat bandwidth estimates periodically over a longer interval" [P47]
- "Another application for this work could be for QUIC." [P48]
- "Another consideration is that SEARCH is not the only refinement that can be combined with slow start." [P49]
- "A key strength of our study is the controlled server environment shared by SS+, NDT7, and LibreSpeed" [P45]
### transitions
- "However, determining the capacity upon overshoot (i.e., packet loss) is challenging" [P4]
- "Fortunately, heuristics have been proposed for traditional TCP slow start that aim to avoid overshoot" [P4]
- "Unfortunately, Ookla Speedtest does not support private server deployment without participating in their commercial hosting program." [P27]
- "Despite these limitations, we include Ookla Speedtest in our evaluation" [P27]
- "In summary, SS+ generally sends less data and arrives at a bandwidth estimate faster than Speedtest, NDT7, and LibreSpeed." [P36]
- "In contrast, NDT7 sends between 10-50 MB" [P33]
- "Again, NDT7 and LibreSpeed show the highest overhead" [P34]
### introducing figures/tables
- "Figures 1a and 1b focus on the GEO satellite network." [P33]
- "Figure 1 presents the cumulative distributions of download duration (left) and bytes sent (right)" [Fig. 1 intro]
- "Table I summarizes the results across all networks for both bytes sent and test duration." [Table I intro]
- "Table II provides a statistical summary of normalized absolute difference values across tools and networks." [Table II intro]
- "Figure 3 presents the trade-off between estimation accuracy (computed as error, the normalized difference) and the overhead" [Fig. 3 intro]
- "Better values (i.e., lower overhead) are on the left side of the graph" [Fig. 1 intro]
### reporting results and numbers
- "Figure 1a shows that SS+ completes in 5-16 seconds, significantly faster than Speedtest and LibreSpeed" [P33]
- "Figure 1b shows that SS+ consistently transmits less than 11 MB of data." [P33]
- "Figure 1e shows SS+ completing all runs in under 1 second, with most finishing in about 0.5 seconds." [P35]
- "Both NDT7 and LibreSpeed send slightly over 200 MB per test." [P35]
- "Speedtest has about 60% of its estimates at about 1.0, with about 40% of the values uniformly distributed between 0 and 1.0." [P40]
- "SS+ completes tests up to 6× faster and with 10-20× lower data usage" [P51]
- "SS+ has the lowest mean error (0.54), followed by Libre (0.73) and Speedtest (0.79)" [Table II intro]
### statistical reporting
- "we compute the normalized absolute difference between each tool's reported bandwidth and the median throughput recorded by the iperf3 download" [P37]
- "were 1.46 s for GEO (Viasat), 0.08 s for 4G LTE (Verizon), and 0.05 s for cable (Spectrum)" [P39]
- "all tools perform well, with mean errors below 0.1 for SS+ (0.04), NDT7 (0.03), and Libre (0.02)" [Table II intro]
- "Each tool was executed 50 times per access network within a one-hour window." [P30]
### describing the game/system
- "SEARCH augments slow start by adding an explicit exit condition" [P17]
- "The SEARCH algorithm is open source and has been implemented in Linux, QUIC, and FreeBSD." [P17]
- "Current TCP implementations reduce the sending rate by a fixed fraction as a coarse estimate of the bottleneck bandwidth." [P16]
- "SS+ then terminates its probing phase and reports the delivered rate." [P17]
### describing procedure/participants/hardware
- "To ensure a fair and controlled comparison where possible, we deployed a private server for both M-Lab NDT7 and LibreSpeed" [P26]
- "To minimize temporal bias, tests were interleaved across tools and conducted between 11:00 a.m. and 7:00 p.m." [P30]
- "All tests were performed from the same client device to ensure consistency across runs." [P29]
- "Note that TCP segmentation offload (TSO) and generic receive offload (GRO) were enabled by default during all tests." [P31]
### citing prior work
- "Yang et al. [6] introduced FastBTS, a lightweight bandwidth test that replaces flooding-based probing with a fuzzy rejection sampling framework." [P8]
- "Song et al. [10] presented CUP, a lightweight bandwidth estimator for cellular and Wi-Fi networks" [P10]
- "They argued for more context-aware and equityfocused interpretations" [P13]
- "One such technique is the Slow start Exit at CHoke point (SEARCH) algorithm [7]" [P4]
### hedging/limiting
- "some server-induced variability remains inherent to Ookla's architecture" [P27]
- "some of that variability is likely due to choosing different servers across the set of runs" [P36]
- "These graphs reinforce that SS+ generally offers a good trade-off in accuracy and overhead" [P43]
- "SS+ generally sends less data and arrives at a bandwidth estimate faster" [P36]
### limitations
- "While we mitigated these concerns by conducting all measurements back-to-back, some server-induced variability remains inherent" [P27]
- "Speedtest measurements may be subject to external variability across runs" [P27]
- "Additional visualizations, such as standard-deviation distributions for duration and overhead, could further characterize cross-run variability." [P52]
### future work
- "Future work includes testing across more access network types (e.g., WiFi, 5G)" [P52]
- "Future work may also incorporate user-centric metrics, such as startup delay or adaptive bitrate behavior" [P52]
- "Future work could extend the evaluation to include these variants" [P49]
### conclusion closers
- "Our implementation uses the previously developed SEARCH algorithm [7] as the '+' to refine the exit condition and improve accuracy." [P50]
- "Finally, while our study focused on SEARCH as a refinement, alternative exit strategies such as HyStart and HyStart++ could also be evaluated" [P52]
### abstract sentences
- "Traditional "speed test" bandwidth estimation tools often rely on prolonged data transfers" [P1]
- "As an alternative, we evaluate using TCP slow start as a lightweight bandwidth probing tool" [P1]
- "Results show that the SS+ achieves accuracy comparable to traditional methods, while significantly reducing measurement time and data transmitted." [P1]
## 4. Figures and tables
(Captions are partly extracted out of order; long "Figure N presents ..." paragraphs are in-body text that precede the short caption.)
- Fig. 1 (panels a-f) | IV-A | CDF line plots, six panels (GEO, 4G LTE, cable x duration, bytes) | x = seconds or MBytes, y = cumulative distribution, one curve per tool | caption "Fig. 1: Distributions of download duration and bytes sent." sentence-case noun-phrase fragment with final period | "Figures 1a and 1b focus on the GEO satellite network." | sits before first in-section reference (long intro paragraph precedes the caption)
- Table I | IV-A | summary table of mean bytes and duration per tool and network | caption "TABLE I: Summary of bytes sent and test duration." fragment, final period | "Table I summarizes the results across all networks for both bytes sent and test duration." | after Fig. 1 discussion
- Fig. 2 (panels a-c) | IV-B | CDFs of normalized absolute difference, x clipped at 2 | y cumulative, one curve per tool | "Fig. 2: Distributions of normalized absolute error. Lower values indicate more accurate bandwidth estimates." two sentences, final periods | "Figure 2a shows the results for the GEO link." | caption after intro paragraph
- Table II | IV-B | statistical summary (mean, std, min, max) per tool and network | "TABLE II: Summary of normalized absolute difference between median throughput and estimated bandwidth." fragment, final period | "Table II provides a statistical summary of normalized absolute difference values across tools and networks." | after panel paragraphs
- Fig. 3 (panels a-b) | IV-C | scatter of mean error vs. mean duration (a) and mean bytes (b), colored by tool, hand-drawn ellipses | "Fig. 3: Trade-off between estimation error and overhead. Each colored point represents a tool-network pair. The ellipses were manually added to cluster tests to aid visual comparison." three short sentences | "SS+ (purple) consistently appears near the bottom left corner in both graphs" | intro precedes caption
- Equations (unnumbered in extraction) | III-B and IV-B | bandwidth B from D, D', R; normalized difference N from T and B | "where T is the median throughput observed during the iperf3 download test" [P38]
## 5. Numbers, units and statistics conventions
- Units: spaced symbols in methods ("1.46 s", "3 GHz", "8 GB", "10 Gb/s", "1 Gb/s"); words and spaced abbreviations in results ("5-16 seconds", "under 1 second", "10-50 MB", "200 MB per test"). No "ms" appears. Caption axis wording "MBytes".
- Ranges: hyphen and en dash mixed ("5-16 seconds", "15–17 seconds", "12–25 MB ... 13-48 MB").
- Percentages unspaced and hedged: "about 90% of estimates below a normalized 1.0"; "over 90% of its tests finishing within 10 seconds".
- Multipliers: "6×", "10-20×" (conclusion only). "an order of magnitude" in intro [P5].
- Parenthetical means in table prose: "SS+ has the lowest mean error (0.54), followed by Libre (0.73)". No "M =" or "SD =" notation; "std" and "min/max" named in prose ("based on the std and min/max values").
- No tests, p-values, CIs, effect sizes or "significant" in a statistical sense; "significantly" is used descriptively ("significantly faster", "significantly reducing").
- Quantities: N = 50 runs per tool per network; three networks; four tools. Written numerals for counts above ten and digits with units; "three metrics", "three access networks" spelled out.
- Decimals: 1-2 places ("0.35", "0.54", "1.46"); thresholds "(0.35)".
- Times "11:00 a.m." and "7:00 p.m."
- Hedge-numbers: "about", "under", "over", "slightly over", "nearly all", "most between".
## 6. Notable absences (things this paper never does)
- No participants, questionnaire, QoE rating or user-study design; no ethics note.
- No inferential statistics, confidence intervals, p-values, effect sizes, Bonferroni.
- No numbered research questions or bulleted contribution list; contribution implied by "We propose".
- No separate Limitations section; limitations are woven into methodology [P27] and future work [P52].
- No "Threats to validity" heading, no data/code availability statement in the text (only a footnote on SEARCH).
- No definitions of "tool" outcomes in a table; error symbol N has no "(M, SD)" form.
- No "ms" unit; no per-run raw table; Table contents absent from extracted text.
- No acknowledgments or funding sentence in the extract.
- Never uses first-person "I"; never addresses reader as "you".
- Does not rank with "p < .05"; uses "performs best", "worst", "comparably".
## 7. The 12 most specific rules an imitator must follow
1. Open every cited-work paragraph with "{Author} et al. [{n}] {introduced|proposed|presented|conducted} {Name}, ..." in past tense, one work per paragraph, then a second sentence with "{Name} {leveraged|combined|reached} ...".
2. Use "Building on this," as the link into a follow-on cited work, and "They found that ..." / "They argued for ..." for findings and positions.
3. Close the related-work section with a "Despite advances in {X}, existing {tools} often involve trade-offs between {a}, {b}, and {c}" paragraph followed by "Our work takes a different direction by ..."
4. State the contribution as "We propose a lightweight alternative that leverages ..." and the evaluation as "We evaluate {system} against {A}, {B}, and {C} across {n} ..." in consecutive introduction paragraphs.
5. Write the roadmap as one sentence: "The remainder of this paper is organized as follows: Section II reviews ...; Section III describes ...; and Section VI summarizes ..."
6. Start each method subsection with a rationale clause ("To ensure a fair and controlled comparison where possible, we deployed ...") and put known limitations in the same paragraph with "Unfortunately," then "While we mitigated ..., some ... remains", then "Despite these limitations, we include ..."
7. Introduce each metric as "{Name} ({symbol}): {definition}. For {system}, this ...; for the other tools, ..." with a colon after the lead-in "we recorded the following three metrics during each test:".
8. Read figures panel-pair by panel-pair: "Figures 1a and 1b focus on the {network}." then "Figure 1a shows that {tool} ..." in the fixed network order GEO, 4G LTE, cable and tool order SS+, Speedtest, NDT7, LibreSpeed.
9. Report values as hedged ranges or shares ("about 25% of tests", "most finishing in about 0.5 seconds", "frequently exceeding 50 MB"), not as M and SD; reserve exact decimals for table-prose ("(0.54)").
10. End each results subsection with "In summary, ..." and the whole results with one sentence starting "These graphs reinforce that ..." (no inferential statistics).
11. Make captions short noun-phrase fragments with a final period ("Distributions of download duration and bytes sent.") and place the longer explanatory reading guide ("Better values ... are on the left side of the graph") in the text before the figure.
12. Write the Discussion as a sequence of "Another {extension|application|consideration} ... could be ..." paragraphs, then repeat future work as a "Future work includes ..." / "Future work may also ..." paragraph in the conclusion; use en dashes with spaces for parentheticals and "(e.g., ...)" / "(i.e., ...)" freely.
