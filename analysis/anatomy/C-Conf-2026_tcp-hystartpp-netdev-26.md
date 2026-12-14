# Anatomy: Validation and Evaluation of HyStart++ for Linux (C-Conf-2026_tcp-hystartpp-netdev-26)
## 1. Study type and thinking process
- Study type: measurement study + system/implementation validation (code-versus-RFC conformance check, then a testbed and an operational-satellite measurement evaluation). No user study, no human participants.
- Research questions / goals (inferred; the paper states three "objectives" at the start of Section V and no numbered RQs):
  - (inferred) Does the Linux HyStart++ code follow RFC 9406? Stated: "This paper validates and evaluates a Linux implementation of HyStart++." [P5]
  - Objective 1: "we use a representative HyStart++ trace to illustrate how Conservative Slow Start (CSS) changes slow start behavior compared with HyStart." [P38]
  - Objective 2: "we compare the three algorithms over a broad range of controlled network conditions." [P38]
  - Objective 3: "we evaluate their behavior over an operational geosynchronous satellite connection" [P38]
- Motivation chain:
  - Context: slow start rapidly grows the rate; Linux CUBIC uses HyStart to leave slow start before loss [P2].
  - Problem: HyStart exits prematurely on paths with delay variation (wireless, satellite), hurting short and medium transfers [P3].
  - Fix proposed by others: HyStart++ adds Conservative Slow Start (CSS) as an intermediate phase [P4].
  - Gap: the Linux implementation has not been checked against the RFC, and HyStart++ has not been measured on high-delay-variation paths [P5-P6, P18].
  - This paper: validate by flowchart comparison plus an instrumented trace, then evaluate in a controlled testbed (7,290 runs) and on a Viasat GEO path (483 runs) [P5, P6, P44, P50].
  - Findings: HyStart++ reduces premature exits and sits between traditional slow start and HyStart; on the satellite path CSS still costs completion time [P69-P70].
  - Implications: adapt HyStart++ parameters or add delivery-based exit signals (SEARCH-like) for wireless and satellite paths [P73-P75].
- Design decisions with stated justification:
  - Flowcharts with color coding and line-number annotations | direct comparison of RFC and code | "The Linux flowcharts use the same color scheme to facilitate direct comparison." [P19]
  - Separate "Match" and "Match*" statuses | flag small timing or parameter differences | "'Match*' indicates that the main HyStart++ behavior is present, but the Linux implementation differs slightly" [P24]
  - One continuous 10 s transfer per run, completion time read off cumulative ACKs | one run yields many object sizes | "a single run provides completiontime measurements for multiple object sizes." [P45]
  - Three virtual servers, one per algorithm, on the satellite path | stripe iterations without reconfiguring | "allows temporarily striping iterations across servers without having to reconfigure a single server between runs." [P46]
  - Round-robin scheduling HyStart, HyStart++, traditional | same time-of-day conditions | "all three algorithms are sampled across the same range of timeof-day conditions" [P49]
  - One transfer at a time | no self-competition | "preventing the three experimental flows from competing with one another." [P49]
  - PEP disabled on the satellite terminal | emulate encrypted traffic | "the performance-enhancing proxy is intentionally disabled." [P48]
  - Completion time measured at 5 MB with retransmissions | expose the speed-versus-loss tradeoff | "we measure the number of retransmitted packets observed when 5 MB has been acknowledged." [P45]
  - Early / timely / late exit taxonomy | classify slow start exit quality | "An early exit occurs when slow start exits before the congestion window reaches the BDP." (Table III text)
- User study details: not applicable (no participants). Factors of the controlled testbed instead: bottleneck rate 50/100/150 Mb/s; base RTT 25/100/400 ms; queue 1/2/4 BDP; jitter 1/4, 1/2, 1 RTT; 3 algorithms; 30 iperf3 downloads per configuration; 2,430 runs per algorithm; 10 s per run [P43-P44]. Satellite: 161 runs per algorithm over about 24 h, 45 s each, Viasat-2 terminal, 144 Mb/s peak downlink [P47, P50]. DVs: completion time by object size, retransmitted packets at 5 MB, data downloaded and normalized queue occupancy at exit, time to BDP, exit class. Within-configuration comparison, all algorithms on identical configurations. No counterbalancing beyond round-robin; no exclusions stated.
- Analysis actually performed: descriptive means with 95% confidence-interval bands over object size; scatter of two tradeoff metrics; classification percentages (Table III); means with SD in parentheses (Table IV); no hypothesis tests, no effect sizes. Order of results: representative trace -> completion time (controlled, then satellite) -> performance tradeoffs -> aggregate tables -> summary of findings -> discussion.
- Claim scoping and hedging: findings are limited with "in some cases", "generally", "in the controlled dataset"; satellite result framed as showing "an important limitation of fixed RTT-based slow start heuristics" [P58]; explicit disclaimer "This paper does not propose a new slow start mechanism" [P18]; no dedicated limitations section; future directions framed with "could" and "may".
## 2. Section-by-section move map
### Abstract - purpose: problem, fix, what the paper does, results, motivated next step
[P1] Context+problem: names the default and its weakness | template: {Protocol} defaults to using {mechanism} to {goal}, but {mechanism} can perform poorly over {condition} by {failure}.
[P1] Prior fix: says what the proposed mechanism adds | template: {Mechanism} was designed to improve {old} by adding {feature}, an intermediate phase between {A} and {B}.
[P1] Contribution (1): validation | template: Our work validates an implementation of {X}, confirming adherence of the code base to {spec} and demonstrating functionality through case studies.
[P1] Contribution (2): evaluation | template: Then, we evaluate {X} over several network paths, focusing on {hard condition}.
[P1] Results: positive finding | template: Our results show that {X} improves upon {Y} by {mechanism}, leading to {outcome} in some cases.
[P1] Closing: limit plus motivation | template: However, {X}'s reaction to {condition} restricts {metric}, motivating further adjustments to {X} and other {mechanisms}.
### I INTRODUCTION - purpose: motivate HyStart++ validation, state contributions
[P2] Background: defines slow start and why HyStart exists | template: TCP {mechanism} {does function}, allowing the sender to {benefit} [ref].
[P3] Problem: HyStart fails on variable-delay paths, with consequences | template: However, {A} can perform poorly on {paths} [ref]. As a result, {A} may {failure}, {consequences}.
[P4] Prior fix: HyStart++ and CSS | template: {X} was proposed to reduce this shortcoming of {Y} by adding {feature} [ref].
[P5] This paper (validation): flowcharts and instrumented trace | template: This paper validates and evaluates {X}. We first compare {A} against {B} by {method}.
[P6] This paper (evaluation): testbed plus satellite, previewed results | template: Finally, we evaluate {X} in {testbed} across {factors}. The results show that {X} generally improves performance compared with {Y}.
[P7-P12] Contribution list: five bullets, then roadmap in the last bullet's paragraph | template: The main contributions we make in this paper are: {bullets}. The rest of the paper is organized as follows: Section II reviews {topic}; ...
### II RELATED WORK - purpose: situate slow start exit mechanisms; run-in bold headings per topic
[P13] Slow Start and Slow Start Exit: history | template: Early work in {area} introduced {concepts} [ref]. Later work attempted to {goal}. For example, {A} {did} [ref], while {B} {did} [ref].
[P14] Non-loss signals: delay and bandwidth estimation | template: Because {limitation}, prior work explored {signals}. {Name} {did} [ref], while {Name2} {did} [ref].
[P15] HyStart: description, failure on wireless/satellite paths | template: {X} was proposed to {goal} [ref] and is enabled by default in {system}.
[P16] HyStart++: RFC description and remaining weakness | template: {X} was specified in {RFC} to address some limitations of {Y} [ref]. Its main change is ...
[P17] Wireless and satellite paths, SEARCH | template: Prior work on {name} studied {topic} and showed that {finding} [ref].
[P18] Relation to Prior Work: explicit non-novelty statement | template: This paper does not propose a new {thing} - instead, it validates and evaluates {X}.
### III HYSTART++; RFC AND LINUX IMPLEMENTATION - purpose: explain the validation method and color scheme
[P19] Section plan and legend for colors | template: This section validates {X} by comparing {A} with {B}. We first present {C}, followed by {D}. We then summarize the resulting matches and differences.
### III-A RFC 9406 HyStart++ Flow - purpose: describe the specified algorithm
[P20] Trigger: what happens at a delay increase | template: When {X} detects {event}, it does not immediately {action}.
[P21] CSS behavior and key difference | template: Instead, it transitions into {state}, ... This additional {state} is the key difference between {X} and {Y}
### III-B Linux HyStart++ Implementation Flow - purpose: introduce Figures 2-6
[P22] Figure intro and source of code | template: Figures {a-b} show the corresponding {thing} extracted from {system}. The implementation is based on {source} [ref].
[P23] Function roles | template: The {function}() path captures {interaction} (Figure N), while {function2}() {does} (Figure M).
### IV LINUX HYSTART++ VALIDATION - purpose: report conformance results
[P24] Tables intro and status legend | template: Tables I and II summarize the validation results. A status of "Match" indicates {meaning}.
[P25-P26] Note on a split RFC state (PDF break) | template: The RFC combines {A} and {B} within the same "{state}" state. Linux performs these through {paths}; therefore, ...
[P27] Roadmap of subsections | template: The following discussion groups the validation results into three categories: 1) {a} (Section IV-A), 2) {b} (Section IV-B), and 3) {c} (Section IV-C).
### IV-A Matching Behaviors - purpose: list behaviors that match
[P28-P32] One paragraph per behavior | template: {Behavior} in the Linux implementation matches that in the RFC - both {detail}.
### IV-B Timing and State-handling Differences - purpose: Match* items
[P33-P34] Difference with consequence | template: The {behavior} is marked Match* in Table II. Both {X}. However, the RFC {does A}, whereas the Linux implementation {does B}.
### IV-C Congestion Window Growth Differences - purpose: byte-limit and ssthresh differences
[P35-P36] Same pattern with a variable definition sentence | template: In the RFC, {N} denotes {meaning}. Linux {does} without explicitly applying {limit}.
[P37] Summary | template: Overall, the Linux implementation follows the main RFC states, albeit with a few implementation-level differences: {list}.
### V EVALUATION - purpose: state three objectives
[P38] Objectives | template: Our evaluation has three objectives. First, we ... Second, we ... Third, we ...
### V-A Experimental Methodology - purpose: testbeds, parameters, run counts
[P39] Testbed scenario | template: The testbed mimics {scenario}. We use {devices}, both connected through {device} that applies {functions}.
[P40-P42] Hardware and software | template: The {role} is {device} running {OS}, configured with {specs}.
[P43] Parameter grid | template: The controlled testbed varies four network parameters: {a}, {b}, {c}, and {d}. We consider {a} of {levels}
[P44] Run counts | template: For each configuration, we perform {n} {tool} downloads with each {algorithm}. This produces {n} runs per algorithm
[P45] Measurement approach and metrics | template: First, we measure {A}. Second, we examine {B}.
[P46-P50] Satellite testbed, scheduling, run counts | template: For each algorithm, we collect {n} runs distributed over approximately {time}, resulting in {n} runs overall.
### V-B Representative HyStart++ Behavior - purpose: walk through Figure 7
[P51] One-paragraph narrative trace by round numbers | template: At the first sustained increase in RTT just after round {k}, {A} would immediately {x}. {B} instead {y}.
### V-C Object Completion Time - purpose: compare algorithms by object size (controlled, then satellite)
[P52] Overall pattern | template: The three algorithms are relatively close in {metric} for the smallest {units} because {reason}.
[P53] Traditional ranking plus mechanism | template: {A} provides the shortest average {metric}. Because {reason}, it {behavior}.
[P54] HyStart ranking plus mechanism | template: {B} has the largest completion times. Its {detector} can interpret {X} as {Y}
[P55] HyStart++ in the middle | template: {C} generally lies between {A} and {B}.
[P56-P57] Satellite results | template: As for the controlled testbed, {A} provides the shortest mean download times.
[P58] Interpretation | template: The satellite result highlights an important limitation of {approach}.
### V-D Performance Tradeoffs - purpose: Figures 10-11
[P59-P64] Tradeoff narrative per algorithm, then synthesis | template: {A} {does well}, but it also {costs}. {C} occupies an intermediate operating point.
### V-E Aggregate Metrics - purpose: Tables III-IV
[P65] Table intro | template: Tables III and IV summarize {topic} and aggregate performance of the three algorithms.
[P66-P68] Table fragments plus interpretation | template: {A} reaches {X} almost as quickly as {B} and remains in {state} for several RTTs afterward
### V-F Summary of Findings - purpose: three numbered-by-ordinal observations
[P69] Three observations | template: The controlled and satellite evaluations lead to three main observations. First, ... Second, ... Third, ...
[P70] Satellite caveat and motivation | template: However, the satellite results show that {X} does not eliminate {difficulty}.
### VI DISCUSSION - purpose: implications and improvement directions
[P71] Synthesis | template: Our results show that {X} improves over {Y} in {setting} by {mechanism}. However, ...
[P72] Failure-mode shift | template: At the same time, the {analysis} suggests that {X} can shift the dominant failure mode from {a} to {b}
[P73] Direction 1: parameter tuning | template: One direction to improve performance could be to {action}. For example, {detail}.
[P74] Direction 2: delivery signal | template: A more fundamental direction change is to use {signal} as an additional {mechanism}.
[P75] Overall verdict | template: Overall, the results suggest that {X} is a useful improvement over {Y}, but ... We leave the design and evaluation of such {mechanisms} to future work.
### VII CONCLUSION - purpose: restate, then future work
[P76] Validation recap (past tense) | template: This paper validates and evaluates {X}. The validation compared {A} against {B} and showed that {C}.
[P77] Evaluation recap | template: The evaluation showed that {A}, {B}, and {C} occupy different operating points.
[P78] Satellite recap | template: On the {path}, the results show that {X} remain challenging for {Y}.
[P79] Future work | template: Future work could consider {A}. Other future work could investigate {B}.
## 3. Signature phrasing (verbatim)
section openers
- "TCP slow start rapidly increases a sender's rate at the beginning of a connection or after an idle period" [P2]
- "This paper validates and evaluates a Linux implementation of HyStart++." [P5]
- "We evaluate the Linux implementations of traditional slow start, HyStart, and HyStart++ in both controlled and operational network environments." [P38] (over 25 words in full; first clause: "We evaluate the Linux implementations of traditional slow start, HyStart, and HyStart++")
- "This section validates the Linux implementation of HyStart++ by comparing the code control flow" [P19]
- "Tables I and II summarize the validation results." [P24]
- "Overall, the Linux implementation follows the main RFC states" [P37]
paragraph openers
- "However, HyStart can perform poorly on paths with high delay variation [3]." [P3]
- "The three algorithms are relatively close in download time for the smallest objects" [P52]
- "Traditional slow start provides the shortest average completion time across the evaluated object sizes." [P53]
- "HyStart has the largest completion times." [P54]
- "HyStart++ generally lies between traditional and HyStart." [P55]
- "HyStart++ again provides an intermediate tradeoff." [P63]
- "At the same time, the controlled exit classification suggests that HyStart++ can shift the dominant failure mode" [P72]
transitions
- "As a result, HyStart may exit slow start too early" [P3]
- "Consequently, Linux does not begin the new round" [P33]
- "Consequently, all three algorithms are sampled across the same range" [P49]
- "Thus, a single run provides completiontime measurements for multiple object sizes." [P45]
- "Taken together, the controlled results show that the three algorithms occupy different operating points." [P64]
- "In contrast, HyStart exits early in approximately 65% of runs" (Table III text)
introducing figures/tables
- "Figures 2-6 show the corresponding control flow extracted from the Linux implementation of HyStart++." [P22]
- "Figure 8 shows download time as a function of object size over the controlled dataset." (Fig. 8 text)
- "Figure 7 presents a representative HyStart++ run illustrating key variables used by the algorithm." (Fig. 7 text)
- "Tables III and IV summarize the controlled testbed slow start exit behavior and aggregate performance of the three algorithms." [P65]
- "Along both axes, lower is better, so the best performance is in the bottom left corner." (Fig. 10 text)
- "Table III classifies each slow start exit as early, timely, or late." (Table III text)
reporting results and numbers
- "HyStart++ substantially reduces the early-exit rate to about 11%; however, about 74% of its exits are classified as late." (Table III text)
- "HyStart exits early in approximately 65% of runs and exits within the timely region in about 32% of runs." (Table III text)
- "using roughly half of the normalized queue occupancy observed for traditional slow start" [P63]
- "for transfers above about 3 MB, HyStart++ is a bit slower than HyStart" [P57]
- "This produces 2,430 runs per algorithm and 7,290 controlled runs overall." [P44]
- "For each algorithm, we collect 161 runs distributed over approximately 24 hours, resulting in 483 runs overall." [P50]
statistical reporting
- "Shaded regions show 95% confidence intervals." (Fig. 8 caption)
- "Values are reported as means with standard deviation in parentheses." (Table IV caption)
- "Percentages are computed over the runs reported for each algorithm." (Table III caption)
describing the game/system
- "HyStart++ was proposed to reduce this shortcoming of HyStart by adding Conservative Slow Start (CSS)" [P4]
- "it does not immediately enter congestion avoidance." [P20]
- "This additional CSS state is the key difference between HyStart++ and the earlier HyStart design" [P21]
- "The CSS phase allows the sender to continue probing after an initial delay increase" [P71]
describing procedure/participants/hardware
- "The testbed mimics a typical scenario in which a laptop downloads from a server where the \"last mile\" is the bottleneck." [P39]
- "The sender PC is a virtual machine running Linux kernel 6.14.0, configured with four virtual CPUs" [P40]
- "The router is a Raspberry Pi running Linux 5.10.63-v7l+ on a quad-core ARM Cortex-A72 processor." [P41]
- "Only one transfer is run at a time, preventing the three experimental flows from competing with one another." [P49]
- "Each controlled run lasts 10 s." [P44]
citing prior work
- "TCP Vegas used delay changes to infer queue buildup before loss occurred [7]" [P14]
- "Prior work has shown that HyStart can exit slow start prematurely on such paths" [P15]
- "Limited Slow-Start reduced slow start growth once the congestion window became large [5]" [P13]
- "Prior work on the SEARCH algorithm studied slow start exit under delay-variable paths" [P17]
hedging/limiting
- "HyStart may exit slow start too early" [P3]
- "HyStart++ can still be conservative under high delay variation" [P6]
- "This indicates over the satellite network, continuing aggressive slow start growth provides a considerable completion time advantage." [P56]
- "HyStart++ may reduce its growth rate even though additional capacity remains available." [P71]
limitations
- "This paper does not propose a new slow start mechanism" [P18]
- "HyStart++ does not eliminate the difficulty of using an RTT increase as a congestion signal" [P71]
- "CSS does not eliminate the fundamental difficulty of using RTT increases as a congestion signal" [P70]
future work
- "We leave the design and evaluation of such delivery-aware slow start mechanisms to future work." [P75]
- "One direction to improve performance could be to tune HyStart++ parameters for paths with high RTT variability." [P73]
- "Other future work could investigate slow start mechanisms that replace or augment delay-based detection with delivery-based behavior." [P79]
conclusion closers
- "delay alone remains an ambiguous congestion signal on wireless and satellite paths." [P78]
- "Future work could consider adapting HyStart++ parameters, including CSS duration, CSS growth rate, and delay thresholds" [P79]
abstract sentences
- "Our work validates an implementation of HyStart++ for Linux, confirming adherence of the code base to the Request for Comments (RFC 9406)" [P1]
- "motivating further adjustments to HyStart++ and other slow start mechanisms to improve slow start for wireless access networks." [P1]
## 4. Figures and tables
Fig. 1 | III-A | flowchart (RFC logic) | colors: green SS, yellow CSS, red transition to CA, gray supporting | caption is a sentence, final period | "Figure 1 summarizes the HyStart++ behavior defined by RFC 9406 [4]." | before/near first reference (placed with the section)
Fig. 2 | III-B | overview diagram of TCP callbacks | boxes of Linux callbacks | fragment-like noun phrase with final period: "Overview of the TCP callbacks used by the Linux HyStart++ implementation." | "Figure 2 summarizes how the Linux TCP stack invokes the TCP CUBIC callbacks" | after reference
Fig. 3 | III-B | flowchart | same color scheme | fragment with final period | "(Figure 3)" parenthetical | after reference
Fig. 4 | III-B | flowchart | same color scheme | fragment with final period | "(Figure 4)" parenthetical | after reference
Fig. 5 | III-B | flowchart | same color scheme | fragment with final period | "(Figure 5)" parenthetical | after reference
Fig. 6 | III-B | flowchart | same color scheme | fragment with final period | "(Figure 6)" in [P23] | after reference
Table I | IV | mapping table | RFC behavior, flowchart state, Linux function | sentence-like fragment with final period: "Mapping of RFC 9406 HyStart++ behaviors and flowchart states to the corresponding Linux implementation." | "Table I maps each major RFC 9406 behavior to the corresponding state" | near first reference
Table II | IV | validation summary | Match/Match* status | fragment with final period | "Table II summarizes the validation outcome." | near first reference
Fig. 7 | V-B | two-panel time series | upper cwnd with state transitions and round markers; lower previous-round, current-round, baseline RTT; dashed vertical lines colored by transition | caption is label sentence plus two descriptive sentences | "Figure 7 presents a representative HyStart++ run illustrating key variables" | reading of colors given in the paragraph and caption
Fig. 8 | V-C | line plot with 95% CI bands | x object size, y download time, one curve per algorithm | caption: "Download time as a function of object size over the controlled dataset." plus two sentences | "Figure 8 shows download time as a function of object size over the controlled dataset." | text defines each point and shading
Fig. 9 | V-C | line plot with CI bands | same axes, satellite | caption with final period | "Figure 9 shows the corresponding object-size completion curves for the geosynchronous satellite dataset." | after reference
Fig. 10 | V-D | scatter, time to 5 MB vs retransmitted packets | one point per algorithm | caption: "Mean time to download 5 MB versus retransmitted packets at 5 MB completion over the controlled dataset." plus sentence | "so the best performance is in the bottom left corner" | with direction-of-better told in text
Fig. 11 | V-D | scatter, estimated normalized queue occupancy vs data downloaded at exit | per algorithm | caption: "Downloaded data and estimated queue occupancy when slow start exits." plus sentence | "so the best performance is in the upper left of the graph" | formula (inflight - BDP)/BDP defined in paragraph
Table III | V-E | classification table (early/timely/late percentages) | rows algorithms | caption is sentence with final period: "Classification of slow start exits over the controlled dataset." | "Table III classifies each slow start exit as early, timely, or late." | definitions of early, timely, late given immediately after
Table IV | V-E | averages table | time to BDP, exit time, etc., mean with SD in parentheses | caption includes formula "(texit - tBDP)/RTT" | "Table IV reinforces the tradeoff observed in the controlled experiments." | after
## 5. Numbers, units and statistics conventions
- Units spaced: "25 ms", "10 s", "45 s", "5 MB", "144 Mb/s", "1.80 GHz", "8 GB of RAM", "24 hours" (spelled out). Rate unit is "Mb/s", not "Mbps". Example: "bottleneck rates of 50, 100, and 150 Mb/s; base RTTs of 25, 100, and 400 ms" [P43].
- Run counts use a thousands comma: "2,430 runs per algorithm and 7,290 controlled runs overall" [P44]; the contribution bullet writes "over 2400 runs per algorithm" without comma [P10].
- Approximation words precede numbers: "about 160 runs", "approximately 24 hours", "approximately 36 MB", "about 11%", "roughly half".
- Percent sign attached: "25%", "about 74%".
- Inline fractions of RTT in words: "one-quarter RTT, one-half RTT, and one RTT" [P43]; ratio with times sign "1.25×", "2×" [P21, P51].
- Multiplicative decrease "(0.7)" in parentheses [P36].
- Ranges with en dash: "clamp it to 4-16 ms" [P30].
- Descriptives: Table IV "means with standard deviation in parentheses"; no inline M= or SD= forms in prose.
- Confidence intervals: "shaded regions show 95% confidence intervals"; no interval numbers in prose.
- Tests, p-values, effect sizes: none anywhere.
- Significance wording: none; magnitude wording used instead: "substantially", "considerably", "a bit faster", "a bit slower", "much larger".
- Ordinals and small counts: "five RTTs", "five rounds", "eight samples" in words; "9th" as "ninth"; formulas in math: "min(N, L × SMSS)".
- Numbers written in words below ten in prose; digits for hardware and run parameters.
- Code identifiers in prose without special wording: cubictcp_state(), snd_nxt, ssthresh = cwnd.
## 6. Notable absences
- No human participants, questionnaires, or user-study design.
- No inferential statistics, p-values, or effect sizes.
- No dedicated Limitations section; limitations appear inside Related Work (P18), Summary of Findings (P70) and Discussion (P71-P72).
- No numbered research questions; objectives given as First/Second/Third in P38.
- No first-person singular; no "our" in Introduction beyond "Our validation", "Our work", "Our results" (sparingly).
- No acknowledgments or ethics text in the body extracted.
- No numeric values for completion times in prose; numbers live in figures and tables.
- No hypotheses stated up front.
- No inline decimals with M and SD notation.
- Related work does not compare numerically to prior results.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a protocol default and its weakness joined by "but" (e.g., "defaults to using HyStart ... but HyStart can perform poorly").
2. State non-novelty plainly in a "Relation to Prior Work" run-in paragraph: "This paper does not propose a new slow start mechanism".
3. Give a bullet list of contributions after "The main contributions we make in this paper are:" and end with a one-sentence "The rest of the paper is organized as follows" roadmap joined by semicolons.
4. Use run-in bold headings in Related Work ("Slow Start and Slow Start Exit:", "HyStart:", "HyStart++:").
5. Use "Match" and "Match*" style status tags and explain the asterisk in the same paragraph as the table reference.
6. Describe matching behavior with "both ... and ..." constructions: "both the RFC and the Linux implementation initialize".
7. Write hardware specs as full sentences: "The router is a Raspberry Pi running Linux 5.10.63-v7l+ on a quad-core ARM Cortex-A72 processor."
8. Report run counts with explicit arithmetic: "This produces 2,430 runs per algorithm and 7,290 controlled runs overall."
9. Rank algorithms in short topic-sentence paragraphs, one per algorithm, each followed by a mechanism sentence starting with "Because" or "Its".
10. Tell the reader which direction is better when introducing a tradeoff scatter: "lower is better, so the best performance is in the bottom left corner."
11. Close each evaluation subsection with an interpretation ("This indicates ...", "This result is consistent with ...") rather than leaving numbers unread; keep numbers out of prose except percentages and run counts.
12. End the Conclusion with "Future work could consider ... Other future work could investigate ..." and, in the Discussion, finish with "We leave ... to future work."
