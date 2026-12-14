# Anatomy: The Effects of a Performance Enhancing Proxy on TCP Congestion Control over a Satellite Network (C-Conf-2022_sat-pep-22)
## 1. Study type and thinking process
- Study type: measurement study (controlled bulk-download experiments on a live commercial satellite link; no human participants)
- Research questions / goals (no numbered RQs; inferred from [P1] and [P6]; marked "inferred"):
  - inferred RQ1: How much does a PEP improve TCP throughput over a commercial GSO satellite link?
  - inferred RQ2: Does the benefit depend on the TCP congestion control algorithm (Cubic, BBR, Hybla, PCC)?
  - inferred RQ3: Is the benefit larger at start-up than at steady state?
  - Goal sentence [P6]: "This paper presents results from experiments that measure the impact of a performance enhancing proxy in a commercial satellite Internet network"
- Motivation chain:
  - Context: satellites give ubiquitous connectivity, even in disasters; capacity is growing (spot beams, over 5 Tb/s planned) [P2].
  - Problem: GSO round-trip time of about 550 ms hurts TCP, which relies on round-trip communication to advance its window [P3].
  - Existing fix: operators deploy PEPs that split the TCP connection in 3; hosts do not know [P3, Fig. 1].
  - Added variable: congestion control algorithms (Cubic default, BBR from Google, QUIC option) also shape throughput [P4].
  - Gap: PEP studies limited to Web caches; few measurements on actual satellite networks; most use simulation or emulation [P5].
  - This paper: four algorithms x PEP on/off, 80 bulk downloads per protocol over 24 hours, on Viasat [P6].
  - Findings: PEP helps all protocols, small at steady state, large at start-up (Cubic about 3x); with the PEP all protocols perform about the same [P7].
  - Implication: results should hold for other high-BDP networks and perhaps LEO [P53]; next steps are initial window, video, fairness, QUIC [P54].
- Design decisions with their stated justification (decision | reason given | short quote):
  - Real commercial Viasat link over the Internet | ecological validity | "done over the Internet for ecological validity"
  - Interlaced serial runs of the four protocols | minimize temporal differences | "interlacing runs of each protocol serially to minimize temporal differences"
  - 80 runs per protocol over 24 hours | large sample | "to provide for a large sample"
  - Four algorithms | represent different approaches to CC | "chosen as representatives of different congestion control approaches" [P35]
  - TCP buffers set to 60 MBytes | avoid flow control, so the congestion window governs | "so that the downloads are not flow-controlled" [P36]
  - PCC with Vivace-Latency coefficients 1, 10, 2 | follows cited configuration [13] | "throughput, loss, and round-trip time coefficients set to 1, 10, and 2" [P35]
  - Start-up = first 30 s of a trace | about 50 MBytes; where throughput growth flattens | "approximately long enough to download 50 MBytes on our satellite link" [P41]
  - Steady state = last half of bytes | stated as definition only, no reason | "based on the last half (in terms of bytes) of each trace" [P40]
  - Object sizes 1 to 30 MBytes | typical Web page and YouTube video sizes (cited) | "about 90% of YouTube videos are less than 30 MBytes" [P44]
  - Glass' Delta effect size with PEP off as control | scale difference by control SD | "standard deviation of the control group (here, the PEP off)" [P47]
  - Comparison to related work uses closest conditions | direct comparison impossible | "we examine the closest experimental conditions reported in each paper" [P49]
  - Analyze one weekday only | no reason given | "We analyze results for a weekday." [P37]
- If a user study: not a user study. Controlled-experiment frame: IV1 PEP (on, off); IV2 algorithm (Cubic, BBR, Hybla, PCC); DVs throughput (overall at 10th/50th/90th percentile and mean, steady-state mean, start-up download time vs object size 1-30 MB, effect size). Within-run pairing (on then off, same server, back to back). 40 cycles = 80 traces per protocol (40 on, 40 off), 1 GByte each, 1 minute pause per cycle, about 15 min per cycle. Hardware: Linux client i7-1065G7, 32 GB; 4 servers Xeon E312xx 2.5 GHz, 32 GB; Ubuntu 18.04.4, kernel 4.15.0; iperf3 v3.3.1; Wireshark; Viasat-2, 144 Mb/s plan. No participants, questionnaires, QoE ratings, practice rounds or exclusions.
- Analysis actually performed (descriptives, tests, models, plots) and order of presentation:
  - Order: overall percentile boxplots (Fig. 2, 3a/3b-style) -> steady-state boxplots (Fig. 3) -> start-up time vs size with 95% CI (Fig. 4) -> Table I of mean differences, SD and Glass' Delta -> prose summary per protocol -> Table II comparison to related-work gains.
  - Descriptives only: percentiles, mean, SD, quartiles, 95% confidence intervals; effect sizes classed small (<0.2), medium (0.2-0.5), large (0.5-0.8), very large (>0.8).
  - No hypothesis tests, no p-values, no corrections, no regression.
  - Readings are mostly visual ("visually similar") with a few numbers.
- How claims are scoped, generalized and hedged:
  - Hedged causal reasons: "likely because the PEP avoids the low bitrates caused when BBR probes" [P48]; "This may be due to the larger capacity" [P50].
  - Scope statement: "The results pertain to geosynchronous satellite networks, but should apply to other networks with high bandwidth-delay products." [P53]
  - Weak generalization to LEO: "may also be relevant" [P53].
  - Novelty claim turned into merit: "one of the merits of our work is results for a previously untested set of network conditions" [P49].
  - No standalone limitations section; one provider, one weekday and one object type are never named as limits.

## 2. Section-by-section move map
(Headings for Section IV and its subsections are garbled in the extraction; the IV label and letters below are inferred from the roadmap in [P8].)
### Abstract - purpose: one-paragraph problem, gap, method, findings
[P1] background: states why satellites use PEPs | template: {Network type} often use {technique} in order to overcome {problem} that {harm} {metric}.
[P1] gap: says measurements are lacking | template: Measurements of {X} over {Y} are lacking, both for {A} and for {B}.
[P1] contribution: names scope and algorithms | template: This paper presents results from experiments that assess {Z}, considering {N} {items}: {list}.
[P1] baseline result: no-PEP similarity with number | template: Without the {Z}, the {N} {items} have similar {metric} (about {value}), but significant differences in {metric2}.
[P1] headline result: in particular sentence with factor | template: In particular, the {Z} dramatically improves ({k}x) {metric} for {item} - {gloss}.
[P1] summary: overall equalizes | template: Overall, the {Z} equalizes performance irrespective of the {factor} chosen.
### I Introduction - purpose: motivate PEPs and CC, show gap, state approach and findings, give roadmap
[P2] context: importance of satellites with stats | template: {Technology} are an essential part of {domain}, providing {benefit} even in {situation}.
[P2] scale facts: number with cited growth | template: The number of {things} is over {N}, a {p}% increase from {y1} to {y2} [ref].
[P3] problem: latency physics | template: While {gains} are promising, {problem} remains an issue. {Physics} means about {value} at a minimum [ref] - {consequence}.
[P3] mechanism + Fig. 1: explains PEP split | template: As depicted in Figure {n}, with {Z}, {thing} is split into {k} separate {parts}, with the {part} tuned for {condition}.
[P4] second factor: CC algorithms and defaults | template: In addition to {A}, {B} play a critical role in {effect}. {X} [ref] is the default ..., but {Y} [ref] has been widely deployed...
[P4] need statement | template: A better understanding of {X} with and without {Z} is needed in order {to assess} challenges and opportunities...
[P5] gap: contrastive literature sweep | template: However, while {covered} has been explored [ref], ..., {narrow} studies have been limited to {X} only [ref].
[P6] this paper + design: approach and rigour | template: This paper presents results from experiments that measure {X}, considering {interaction}. We compare {N} algorithms with different approaches: {list with refs}.
[P6] validity statement | template: The {testbed} and experiments are done over the Internet for ecological validity, but designed to be as comparable across runs as possible by {means}.
[P7] findings preview | template: Analysis of the results shows {Z} improves {metric} on average for all {items}, with {small} effects on {A} but pronounced benefits to {B}.
[P8] roadmap | template: The rest of this report is organized as follows: Section {II} gives..., Section {III} describes..., Section {IV} analyzes..., and Section {V} summarizes...
### II Related Work - purpose: place prior PEP, CC and satellite work against this paper
[P9] section preview | template: This section describes work related to our paper, including {A} (Section II-A), {B} (Section II-B), and {C} (Section II-C).
### II-A Performance Enhancing Proxies
[P10-P14] one paragraph per study: author, verb, method, result, limit | template: {Author} et al. [n] {evaluate/present/assess/detect/design} {X}. They {show/find} {result}.
[P15] critique + positioning: "the above papers do not..." | template: While helpful to understand {scope}, the above papers do not {focus on gap} - ...Our paper seeks to start remedying these shortcomings.
### II-B TCP Congestion Control (CC)
[P16] scope sentence: "most relevant... in chronological order" | template: There have been numerous proposals for {X}. Those most relevant to our work are highlighted here, in chronological order.
[P17-P19] algorithm descriptions: who proposed it, how it works, availability | template: {Author} et al. [n] {propose} {algo} to overcome {limit}. {algo} is available for Linux as of kernel {v} (in {year}).
### II-C TCP over Satellite Networks
[P20-P24] study entries with conditions in parentheses | template: {Author} et al. [n] {evaluate} {X} on {network} ({capacity}, {RTTs}, {loss}). Their results confirm...
[P20] self-positioning aside | template: We evaluate {algo}, but there is no public Linux implementation of {other} available.
[P24] closest prior work, own lab | template: {Name} et al. [9] provide comparative performance for... Unlike our paper, all their experiments are without a PEP.
[P25] closing contrast, three-part | template: Our current work extends the above work by using {A}, not {B}, considering {N}, not {M}, and directly assessing {C}.
### III Methodology - purpose: testbed, download procedure
[P26] section roadmap with cross refs | template: To evaluate {X} with and without {Z}, we setup {A} (Section III-A), serially {do B} (Section III-B), and analyze the results (Section IV).
### III-A Testbed
[P27] purpose of link | template: We setup {provider} link so as to represent {use case}.
[P28] design principle: all conditions equal except two, numbered | template: Our servers are configured to allow for {aim} by using ... with all conditions the same except for: 1) {A}, and 2) {B}.
[P29] hardware inventory + Fig. 1 | template: Our testbed is depicted in Figure 1. The client is {spec}. There are four servers, each with {variant}.
[P30] network path, capture and plan | template: The {part} connect to {part} via {link}. {Tool} captures all packet header data on each server and the client.
[P31] gateway queue and AQM details | template: The {gateway} performs {function}, where {limit}, allowing {consequence}.
[P32] baseline from earlier lab paper [9] | template: Previous work [9] assessed link baseline (i.e., ...) performance and shows {numbers}.
[P33] BDP computation shown inline | template: Given {A} and {B}, the {BDP} of our link is approximately {a} x {b} = {c}.
[P34] PEP on/off definition with 3 legs | template: The PEP ({product}) can be enabled (on) or disabled (off) at {place}. When enabled, ... In contrast, when ... disabled (off), ...
### III-B Downloads
[P35] algorithm choice, server config, PCC settings | template: We compare the performance of {N} algorithms, chosen as representatives of {classes}: {A}; {B}; {C}; and {D}.
[P36] TCP buffer settings and reason | template: For all hosts, the default {settings} are changed ... so that {condition}.
[P37] procedure loop, totals, duration | template: The client {does A}, then {B}. After ..., the client proceeds to ... The process repeats a total of {n} times - thus, providing {m} traces...
### IV Results [heading inferred]
### IV-A Overall
[P38] metric definition + Fig. 2 + boxplot legend | template: The {metric} is computed from {source}. Figure {n} depicts {chart} ... Each box depicts {stats}. The whiskers span from...
[P39] visual reading, PEP on vs off | template: For the {A} versus the {B}, the biggest visual difference is in {X}... When the {Z} is on, all {items} have visually similar...
### IV-B Steady State
[P40] definition + operationalization | template: {Phase} includes both {A} and {B} phases - the latter we call "{term}". We analyze {X} based on {rule}.
[caption paragraph, extracted at end] Figure 3 reading: same boxes as before, PEP-off vs PEP-on shift | template: Comparing Figure {a} to Figure {b}, the {X} with the PEP off are similar to those with the PEP on, with the latter slightly shifted upwards.
### IV-C Start-Up
[P41] operationalization: first 30 s | template: We compare the {X} for each protocol by analyzing the {first 30 seconds}, approximately long enough to {...}.
[P42-P44] context numbers for object sizes (Web page sizes, video sizes) with refs | template: The average {object} size ... was around {N} MBytes as of {year} [ref].
[caption paragraph] Figure 4 axes and CI | template: Figure 4 depicts the {y} on the y-axis (in {unit}) to {task} for the given {x} on the x-axis (in {unit}).
[P45-P46] comparison PEP-off to PEP-on with numbers per object size | template: Comparing PEP-off (Figure 4a) to PEP-on (Figure 4b), the {Z} has {a dramatic benefit} for {A} and {B}, decreasing times by about {k}x.
### IV-D Summary
[Table I paragraph] table intro and effect size definition | template: Table I shows summary statistics (...) for ... An effect size provides a measure of ... In short, the effect size quantifies how much {Z} matters.
[P47] Glass' Delta definition and thresholds | template: Generally small effect sizes are anything under {a}, medium are {a} to {b}, large (shown with italics)..., and very large (shown with bold) above {c}.
[P48] per-protocol reading of the table, then steady state, then start-up | template: From the table, overall, the {Z} provides the greatest benefit to {X} with a large effect. ... At start-up, the benefits ... are very large for all...
### IV-E Comparison to Related Work
[P49] aim and selection rule for the comparison | template: We provide a high-level comparison of our results to some previously published results. Since a direct comparison is not possible as {reason}, we examine {rule}.
[Table II paragraph] table structure and column definitions | template: Table II depicts the results, broken into two parts: 1) {A}, ... and 2) {B}... "{Col}" is ...
[P50] explanation of larger gains and the PCC exception | template: From the table, the gains in our experiments ... are generally larger than those reported in other works. This may be due to {reason}.
### V Conclusion - purpose: restate gap and results, scope, future work
[P51] gap restated + what the paper did | template: While {importance}, to date, there are few published research papers {measuring X}. This paper presents results from experiments on {Y}, comparing ...
[P52] results by metric: overall, steady, start-up, moreover | template: For overall throughput, the {Z} benefits {X} the most owing to {reason}. During steady state, ... However, during startup, ... Moreover, with the proxy, ...
[P53] generalization scope | template: The results pertain to {class}, but should apply to {wider class}. The results may also be relevant to {other}, as {reason}.
[P54] future work: "several areas we are keen to pursue", 4 items with "Since... future work is to" | template: There are several areas we are keen to pursue as future work. {Item}... Since {reason}, future work is to {task}.

## 3. Signature phrasing (verbatim)
### section openers
- "Satellite networks are an essential part of modern network infrastructures, providing ubiquitous network connectivity even in times of disaster." [P2]
- "This section describes work related to our paper" [P9]
- "There have been numerous proposals for improvements to TCP’s congestion control algorithm since its inception." [P16]
- "We setup a Viasat2 satellite Internet link so as to represent download to a client with a “last mile” satellite connection." [P27]
- "While satellite Internet connections are important for providing reliable connectivity, to date, there are few published research papers" [P51]
### paragraph openers
- "While throughput gains for satellite Internet are promising, satellite latencies remain an issue." [P3]
- "In addition to the presence (or absence) of a PEP" [P4]
- "However, while the types and prevalence of PEPs on the Internet has been explored [26]" [P5]
- "Analysis of the results shows the PEP improves performance on average for all protocols" [P7]
- "The results pertain to geosynchronous satellite networks, but should apply to other networks with high bandwidth-delay products." [P53]
### transitions
- "In particular, the PEP dramatically improves (3x) start-up throughputs for TCP Cubic" [P1]
- "In fact, with the PEP on, the startup performance for all protocols is about the same." [P45]
- "Moreover, with the proxy, start-up performance is similar for all protocols" [P52]
- "However, during startup, the benefits of the PEP are at least large for all protocols" [P52]
- "In contrast, when the PEP is disabled (off), there is a single TCP flow from the server to the client." [P34]
### introducing figures/tables
- "As depicted in Figure 1, with a satellite PEP, the end-to-end TCP connection is split into 3 separate TCP connections" [P3]
- "Our testbed is depicted in Figure 1." [P29]
- "Figure 2 depicts the overall throughput boxplot distributions at different percentiles taken across all flows and grouped by protocol." [P38]
- "Comparing PEP-off (Figure 4a) to PEP-on (Figure 4b), the PEP has a dramatic benefit to download times for PCC and Cubic" [P45]
- "Table II depicts the results, broken into two parts" [caption paragraph]
### reporting results and numbers
- "Without the PEP, the four algorithms have similar steady state throughputs (about 70 Mb/s)" [P1]
- "Hybla and BBR take an average of about 5 seconds, PCC 11 seconds, and Cubic 13 seconds." [P46]
- "Hybla and BBR take about 8 seconds, Cubic about twice that and PCC about thrice." [P46]
- "From the table, overall, the PEP provides the greatest benefit to PCC with a large effect." [P48]
- "The PEP has little effect on Hybla." [P48]
- "When the PEP is on, all protocols have visually similar throughput distributions at each percentile and for the mean." [P39]
### statistical reporting
- "Generally small effect sizes are anything under 0.2, medium are 0.2 to 0.5, large (shown with italics) 0.5 to 0.8" [P47]
- "In short, the effect size quantifies how much having the PEP on matters." [Table I paragraph]
- "Each point is the mean time required by a protocol to download an object of the indicated size, shown with a 95% confidence interval." [Fig. 4 paragraph]
- "Points higher or lower than 1.4 × the inter-quartile range are outliers, depicted by the circles." [P38]
### describing the game/system
- "The PEP (the Viasat Web Accelerator) can be enabled (on) or disabled (off) at the terminal." [P34]
- "The Viasat gateway performs per-client queue management" [P31]
- "The servers and client all run Ubuntu 18.04.4 LTS, Linux kernel version 4.15.0." [P29]
- "the bandwidth-delay product (BDP) of our satellite link is approximately 140 Mb/sec × 0.6 sec = 10.5 MBytes." [P33]
### describing procedure/participants/hardware
- "The client is a Linux PC with an Intel i7-1065G7 CPU @ 1.30GHz and 32 GB RAM." [P29]
- "Wireshark captures all packet header data on each server and the client." [P30]
- "The process repeats a total of 40 times" [P37]
- "Since each cycle takes about 15 minutes, the throughput tests run for about a day total." [P37]
- "We analyze results for a weekday." [P37]
### citing prior work
- "Ehsan et al. [14] evaluate the benefits to performance for a satellite Internet network using a Web cache PEP based on log analysis." [P10]
- "Weaver et al. [26] detect PEPs based on Netalyzr logs, identifying proxy locations and their intended use." [P13]
- "Unlike our paper, all their experiments are without a PEP." [P24]
- "They do not, however, assess the effects of the PEPs on performance." [P13]
- "Previous work [9] assessed link baseline (i.e., without any induced traffic) performance" [P32]
### hedging/limiting
- "likely because the PEP avoids the low bitrates caused when BBR probes for the minimum round-trip time for several seconds" [P48]
- "This may be due to the larger capacity on our satellite Internet link" [P50]
- "are likely due to their small buffer size at the bottleneck" [P50]
- "Today’s average total Web page size is probably about 5 MBytes [15]" [P43]
### limitations
- "Since a direct comparison is not possible as the studies cover different network conditions and protocol versions" [P49]
- "We evaluate TCP Hybla, but there is no public Linux implementation of TCP STAR available." [P20]
- (No explicit limitations section or sentence on the study's own validity; see section 6.)
### future work
- "There are several areas we are keen to pursue as future work." [P54]
- "future work is to run multiple flow combinations over the satellite link with the PEP on and off." [P54]
- "Since encrypted flows cannot be split by a PEP, future work is to evaluate the performance of implementations of QUIC [6]" [P54]
- "Video streams using HTTP are also of interest given their TCP dynamics and prevalence on many network links." [P54]
### conclusion closers
- "Moreover, with the proxy, start-up performance is similar for all protocols" [P52]
- "The results may also be relevant to other satellite networks, such as low earth orbit satellites [21]" [P53]
### abstract sentences
- "Measurements of TCP performance over Satellite PEPs are lacking, both for actual PEP benefits and for interactions between PEPs and TCP congestion control algorithms." [P1]
- "Overall, the PEP equalizes performance irrespective of the TCP congestion control algorithm chosen." [P1]
- "This paper presents results from experiments that assess the benefits of a PEP for a commercial satellite network" [P1]

## 4. Figures and tables
Fig. 1 | Introduction (referred again in III-A) | schematic of end-to-end TCP with and without a PEP (3 TCP legs) | hosts, satellite, PEP; connection legs TCP 1/2/3 | fragment, 11 words, final period: "TCP over a satellite with and without a performance enhancing proxy." | "As depicted in Figure 1, with a satellite PEP" | after the first reference in P3 (probably same page).
Fig. 2 | IV-A Overall | four-quadrant boxplot panels (10th pct, median, 90th pct, mean) for PEP off and PEP on, grouped by protocol | x protocol; y throughput (Mb/s); box quartiles, whiskers min-max non-outlier, circles outliers | fragment, final period: "Overall throughput distributions for 10%, 50%, 90% and mean." | "Figure 2 depicts the overall throughput boxplot distributions" | after the first reference. (Text mislabels the panels as "Figure 3a" and "Figure 3b" in [P38].)
Fig. 3 | IV-B Steady State | boxplots, PEP-off (a) and PEP-on (b) | per protocol mean steady-state throughput distribution | fragment, final period: "Steady state mean throughput distributions." | "Comparing Figure 3a to Figure 3b" | after text introduces it.
Fig. 4 | IV-C Start-Up | line charts with 95% CI, subfigures a (PEP off) and b (PEP on) | x object size (MBytes, step 1); y time (seconds); one line per protocol, points are means | fragment, final period: "Download time versus download object size." | "Comparing PEP-off (Figure 4a) to PEP-on (Figure 4b)" | after the definition paragraph.
Table I | IV-D Summary | summary table | per protocol and phase (overall, steady, start-up): mean difference, SD, Glass' Delta; italics = large, bold = very large | sentence-like fragment with final period: "Throughput summary statistics (in Mb/s) for mean (µ), standard deviation (s) and effect size (∆)." plus a second sentence on sign | "Table I shows summary statistics (mean µ, standard deviation s)" | after intro paragraph; values not in extracted text.
Table II | IV-E Comparison | comparison table | rows are related studies; columns Capacity, RTT, Gain, Notes; two parts (PEP comparison, Protocol comparison) | 3-word title case, no final period: "TABLE II: Performance Comparison Summary" | "Table II depicts the results, broken into two parts" | after text sets out the selection rule.
Note: no figure crop PNGs were listed for this paper, so the visual look of the plots could not be checked.

## 5. Numbers, units and statistics conventions
- Units are spaced: "70 Mb/s", "144 Mb/s", "10.5 MBytes", "1 GByte", "32 GB RAM", "1.30GHz" (one unspaced case). Data rate "Mb/s", "Gb/s", "Tb/s", and once "Mb/sec".
- Time: spelled "seconds" and "minutes" in prose ("about 5 seconds", "about 15 minutes"); "milliseconds" ("560 and 625 milliseconds") and "ms" both occur ("RTTs 200, 400 and 1000 ms", "about 50 ms").
- Multipliers unspaced "3x", "20x", "1.2x", "2x BDP"; percentages unspaced "99%", "25%", "0.05%"; fractions "1/4 to 1/2".
- Rough values with "about" or "around" dominate: "about 70 Mb/s", "about 4 seconds", "around 2 MBytes".
- Small numbers: "four" and "four servers" spelled out in running text but "3 separate TCP connections", "3 legs", "40 times", "80 network traces" in digits.
- Decimal times in formulas: "140 Mb/sec × 0.6 sec = 10.5 MBytes" with the × sign.
- Means, SD, CIs: only in tables and captions: "mean µ, standard deviation s", "shown with a 95% confidence interval". No "M = x, SD = y" in prose.
- Test reporting: none (no t, F, p, df).
- Effect sizes: Glass' Delta, thresholds in prose: "Generally small effect sizes are anything under 0.2, medium are 0.2 to 0.5"; classes marked by typography (italics, bold) in the table.
- Significance wording: none; instead "significant differences in start-up throughputs" [P1] used non-technically, "dramatic", "pronounced", "very large".
- Percent increases cite sources: "a 67% increase from 2014 to 2019 [2]".
- Section cross references: "Section III-A", "Figure 4a".
- Dash style: spaced en dash for asides: "– a challenge for TCP-based protocols".

## 6. Notable absences (things this paper never does)
- No numbered research questions, hypotheses or contribution bullet list.
- No inferential statistics: no p-values, t-tests, ANOVA, post hoc corrections.
- No participants, QoE ratings or questionnaires.
- No standalone Discussion or Limitations section; the closest are IV-D Summary and IV-E Comparison.
- No explicit statement of the study's own limits (one operator, one weekday, one size range, one PEP).
- No first-person "I"; no "our results show" in prose headlines; "we" used sparingly.
- No semicolon-joined roadmap: the roadmap uses commas.
- No "Future work could" modal; uses "future work is to".
- No numbers in the introduction findings preview beyond "3x" and "less than 1%".
- No code or algorithm listing, only inline formulas for Hybla.
- No acknowledgments or ethics statement in the extracted text; no appendix.
- No footnote text beyond superscripts (provider names).

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with "{Technology} often use {technique} in order to overcome {problem}", then a gap sentence "Measurements of ... are lacking, both for ... and for ...".
2. Make the abstract six sentences with exactly one "In particular" sentence carrying a bracketed multiplier "(3x)" and a last "Overall, ... irrespective of ..." sentence.
3. Write in present tense for own results and for related work ("Ehsan et al. [14] evaluate ... They show ..."); use past only for earlier lab work ("Previous work [9] assessed").
4. State the gap in the introduction with "However, while {covered} has been explored [n], ... studies have been limited to {X} only [n]".
5. Give the contribution as "This paper presents results from experiments that {assess/measure} ..." and avoid a contribution list or RQs.
6. End the introduction with one comma-joined roadmap: "The rest of this report is organized as follows: Section II gives ..., Section III describes ..., ... and Section V summarizes ...".
7. Justify each design choice in the same sentence with "for ecological validity", "to minimize ...", "so that ..." and keep method sentences active and present ("The client turns the PEP on ... then does a repeat but with the PEP off").
8. Define a plot or statistic inside the paragraph that introduces it (boxplot legend in [P38], effect size thresholds in [P47]) and then read the plot as "Comparing X (Figure 4a) to Y (Figure 4b), ...".
9. Report numbers in prose as rounded "about" values with spaced units ("about 5 seconds", "140 Mb/s") and keep SDs, means and CIs in tables or captions.
10. Interpret with hedged cause clauses ("likely because", "This may be due to") and use evaluative adjectives "dramatic", "pronounced", "very large" instead of p-values.
11. Write figure captions as fragments with a final period ("Download time versus download object size.") and table captions as "TABLE I: ...".
12. Close with a conclusion in four moves: gap restated ("to date, there are few published research papers"), results per phase using "owing to", scope sentence ("should apply to"), and "There are several areas we are keen to pursue as future work" with "Since ..., future work is to ..." items.
