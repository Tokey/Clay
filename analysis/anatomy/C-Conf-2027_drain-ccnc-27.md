# Anatomy: Draining Bytes in Flight to Reduce Queuing before TCP Slow Start Exit (C-Conf-2027_drain-ccnc-27)
## 1. Study type and thinking process
- Study type: system/implementation + measurement study (a sender-side TCP mechanism, built in Linux and measured on a three-machine testbed). No human participants.
- Research questions / goals (inferred; none stated as RQs): (1) Can a controlled drain after slow start saturation detection cut excess in-flight data and queuing delay? (2) Does it cost goodput or data delivery? (3) How sensitive is it to the drain rate K, queue size and jitter?
- Stated goal sentence: "Performance evaluation focuses on queuing delay, congestion window behavior, retransmissions, and data delivery to illuminate the benefits and tradeoffs of controlled draining." [P7]
- Motivation chain:
  - Context: many Internet transfers are short, so slow start dominates their performance [P2].
  - Problem: slow start exits only after exceeding capacity, so the bottleneck queue bloats and latency rises for all flows sharing the path [P2].
  - Gap: exit mechanisms (HyStart, HyStart++, SEARCH) get feedback at least one RTT late, so excess data is already queued; only BBR drains, and its drain is bound to its model [P4, P5].
  - "This paper": a controlled drain mechanism decoupled from saturation detection, usable with different exit algorithms [P6].
  - Approach: estimate a target cwnd Wd = gamma * W_BDP, shrink cwnd gradually using an acknowledgment accumulator, implemented on Cubic+SEARCH in Linux 6.13.3 [P21, P28, P32].
  - Key findings: about 40% lower mean excess RTT, about 48% for 4x and 8xBDP queues, retransmission overhead halved at 4xBDP, goodput kept or improved [P1, P64].
  - Implications: sender-only change that needs no AQM; benefit grows with queue size; insensitive to K; next steps are adaptive target/rate and real paths [P17, P62, P64].
- Design decisions with stated justification:
  - Decouple drain from detection | so it can complement any exit algorithm | "The mechanism is decoupled from the saturation detection logic" [P6]
  - Drain gradually, not roll back | rollback restricts new transmissions and risks timeouts | "leaving the approach vulnerable to timeouts" [P13]
  - Target margin gamma = 1.25 | estimate is noisy; undershooting BDP is worse than overshooting | "which is preferable to a target below the BDP" [P22]
  - Drain only if W > Wd and F > Wd | avoid extra reduction after loss recovery or app-limited sending | "These conditions may not hold following congestion window reductions" [P23]
  - Loss recovery keeps priority | avoid double reduction | "the congestion control response to loss must retain priority over the drain adjustment" [P31]
  - K = 16 default | one new segment per 16 acked; later shown not to matter | "The results in Subsections V-A to V-D use K = 16." [P62]
  - Compare against SEARCH without drain | isolate the drain effect | "allowing us to isolate the effect of the drain mechanism" [P32]
  - Window [0, 2Ts] | focus on slow start and its aftermath | "To focus on the effects of slow start and its immediate aftermath" [P40]
  - Aggregate over four jitter settings | readability of per-queue results | "results are aggregated across the four jitter settings" [P52]
  - Continuous transfers for threshold times | not object downloads (flagged scope) | "rather than from independent object downloads" [P57]
- If a user study: not applicable. Experimental design analog: factors = queue capacity (2, 4, 8 x BDP), jitter (0, 26, 50, 100 ms), variant (SEARCH vs SEARCH+Drain); K in {4, 8, 16, 32} for sensitivity; 12 configurations x 30 iperf3 runs x 10 s per variant; fixed 100 Mb/s, 100 ms base RTT; sender VM (Debian 13, Linux 6.13.3 modified), receiver laptop (Core Ultra 7 155U, 15 GB, Ubuntu 24.04.2), Raspberry Pi router (Cortex-A72, tc). DVs: excess RTT, cwnd/BDP, retransmitted bytes % of acked, goodput utilization, drain target / BDP, data transfer threshold time (0.1 to 20 MB). No participants, no questionnaires, no exclusions stated.
- Analysis actually performed: preliminary BDP-estimate distribution (500 runs, fitted normal) -> one representative session (Fig. 2) -> drain-target table (322 runs) -> mean excess RTT with 95% CIs -> retransmission overhead -> combined overhead/RTT trade-off plot -> goodput (text) -> threshold times -> K sensitivity table. No hypothesis tests, no effect sizes; overlapping 95% CIs used to call differences absent.
- Order of results: mechanism behavior (Fig. 1, 2, Table I) -> queuing delay -> retransmission and goodput -> data delivery across sizes -> sensitivity to drain rate.
- Scoping and hedging: "approximately", "about", "relatively", "generally"; benefits explicitly tied to queue size ("The benefits are particularly pronounced for larger queues"); caveat "albeit, the effectiveness of draining depends on network conditions" [P64]; applicability to other exit algorithms claimed only as "can potentially complement ... provided the required sender-side measurements are available" [P6]; no limitations section; scope limits appear inline (testbed, continuous transfers).
## 2. Section-by-section move map
Note: the extracted headings are partly garbled (Section II and subsection letters lost numbering; V-A and parts of V-B and V-C text appear only in the captions block). Section numbers below follow the roadmap in [P8].
### Abstract - purpose: state problem, proposal, implementation, evaluation and headline numbers in one paragraph
- [P1] one-paragraph abstract (6 sentences): problem -> propose -> how it works -> implement/evaluate -> general result -> specific result | template: {Problem phrase}. We propose {mechanism} that {complements X} by {doing Y}. ... Evaluation across {N} {configurations} finds {X} reduces {metric} by about {n}%.
### I Introduction - purpose: motivate, state gap, state contribution, preview evaluation, roadmap
- [P2] Context + problem: short transfers make slow start matter; exit overshoots and queues | template: Many {transfers} are {property}, making {mechanism} an important determinant in {outcome} [1], [2].
- [P3] Background on exit mechanisms: traditional slow start loses packets; HyStart, HyStart++, SEARCH described one sentence each | template: {Mechanism} uses {signal} to {detect X} [n].
- [P4] Gap: all exits depend on delayed feedback, so excess data is already queued; reframes two challenges | template: Although {A use different signals}, {they all} rely on {limitation}. Thus, {consequence}. {X} and {Y} are therefore distinct challenges.
- [P5] Existing handling of the transition; BBR drain is model-bound; motivates the work | template: In contrast, {BBR} {does X} [n]. However, {limit}. This motivates {proposal} without requiring {change}.
- [P6] Contribution: the mechanism and how it operates, decoupling claim | template: In this paper, we propose {mechanism} that operates between {A} and {B}.
- [P7] Implementation and evaluation scope | template: We implement {X} using {Y} in {platform} and compare its performance with {baseline} under varying {factors}.
- [P8] Roadmap, one sentence, semicolon-joined | template: The remainder of this paper is organized as follows: Section II reviews {A}; Section III presents {B}; ...
### II Related Work (subsections A-D) - purpose: position the drain against exit mechanisms, drain/rollback, window-reduction and AQM work
- [P9] A. Slow start exit: define traditional slow start and why it exits late | template: {Mechanism} increases {X} until {Y} [n], but since {reason}, {consequence}.
- [P10] Catalogue of detect-before-loss mechanisms, one clause each | template: {Name} {verb}s {feature} [n], while {Name2} {verb}s {feature2} [n].
- [P11] Delivery-information signals (BBR, SEARCH) | template: Other approaches use {signal} as a congestion signal: {A} {does X} [n], while {B} {does Y} [n].
- [P12] Synthesis: these only decide when to end growth; queue build-up is a separate concern | template: These mechanisms primarily determine {X}. However, even {improvements} have {limit}, making {Y} a separate concern.
- [P13] B. Managing excess data: loss-based recovery; previous SEARCH 3.0 rollback and its flaw; revised approach | template: Previous {work} [n] considered {X}. However, {flaw}. Our revised approach instead {does Y}.
- [P14] BBR drain state and why it does not generalize; contrast sentence | template: In contrast, our mechanism is decoupled from {X} and is designed to complement {Y}.
- [P15] C. Window reduction: PRR, CWV, Careful Resume, one sentence each | template: {Name} {verb}s {behavior} [n].
- [P16] One-sentence differentiation | template: Unlike these mechanisms, our work focuses on {X}, before {Y}.
- [P17] D. AQM: complements sender control but needs network support; ours is sender-only | template: These approaches complement {X} but require {Y}. In contrast, our proposed mechanism operates entirely at {Z}.
### III Drain Design - purpose: specify the mechanism
- [P18] Overview: what the mechanism is, what inputs it uses | template: We propose {mechanism} that operates between {A} and {B}. It also uses {inputs} to control {phase}.
- [P19] Behavior in plain words (gradual, not immediate) | template: Following {event}, the sender enters {phase} rather than immediately {doing X}.
- [P20] Portability condition and what SEARCH supplies in this implementation | template: The mechanism can complement {algorithms} provided that {conditions}. In our implementation, {X} supplies {Y}, while {Z} computes {W}.
- [P21] A. Target cwnd: definition with symbols, gamma, chosen value | template: The {mechanism} estimates {W} from {data}. To account for {uncertainty}, the target is defined as {formula}, where {condition}.
- [P22] Justification of gamma with a number (83% of runs); Fig. 1 evidence in caption block | template: With this margin, the target {Wd} is at or above {BDP} in {n}% of the runs, which is preferable to {alternative}.
- [P23] B. Initiation conditions (W > Wd and F > Wd) and skip case | template: Draining begins only when {cond1} and {cond2}. The first condition ensures {X}, while the second ensures {Y}.
- [P24-P29] C. Controlled draining: definitions of accumulator A, drain rate K, sending allowance, cwnd update (equations lost in extraction), interpretation | template: Let {A} represent {X} and let {K} denote {Y}. / This adjustment relates {X} to {Y} while providing {Z}.
- [P30-P31] D. Completion and loss recovery: end condition, ssthresh set to target, loss priority | template: The drain phase completes when {condition}. When recovery is active, {X} must retain priority over {Y}.
### IV Implementation and Experimental Methodology (A Implementation, B Testbed, C Network Conditions, D Evaluation Metrics, E Experimental Procedure)
- [P32] Implementation base: Cubic with SEARCH, with and without drain | template: We implement {X} in {platform} as an extension to {Y}. The implementation supports {A} with and without {B}, allowing us to isolate {effect}.
- [P33] Behavior with drain on; K = 16 with parenthetical gloss | template: The implementation uses {parameter} of {K = n} (i.e., {plain-language meaning}).
- [P34] B. Testbed topology, purpose clause | template: Our testbed consists of {A} acting as {role} and {B} acting as {role}, connected through {C}. This setup enables {X} while keeping {Y} fixed.
- [P35-P37] Per-machine specification: OS, kernel, CPU, role | template: The {role} runs {OS} with {kernel}. / The {role} is a {device} equipped with {CPU}, running {OS}.
- [P38] C. Network conditions: fixed and varied factors with values; purpose clause | template: The {X} is fixed at {v}, with {Y} of {v}. We vary {A} across {values}, and {B} across {values}. These configurations allow us to investigate {Q}.
- [P39-P40] D. Metrics: focus and analysis window [0, 2Ts] | template: To focus on {X}, we analyze the interval [0, 2Ts], where Ts denotes {def}.
- [P41-P47] Bulleted metric list: "{Name} - {definition}" with rationale sentence after some | template: {Metric} - {definition}. {Why/what it normalizes}.
- [P48-P50] E. Procedure: variants, runs, duration, logging | template: For each {config}, we conduct {n} independent {tool} transfers for each variant, with each transfer lasting {t}.
### V Results (A drain behavior [Fig. 1, 2, Table I, text only in caption block]; B Queuing Delay; C Retransmission Overhead; D Data Delivery; E Sensitivity)
- [P51] Section preview: what is compared, and what is outcome | template: We compare {A} with and without {B} to evaluate {impact} on {metrics}, as well as {sensitivity}.
- [P52] (truncated in extraction) aggregation statement for Fig. 3 | template: For each queue capacity, results are aggregated across the four jitter settings.
- [P53] B. Queuing delay: small-queue similarity, then larger-queue reduction with numbers | template: For the {2xBDP} queue, {A} and {B} have similar {metric} (approximately {v} and {v}). For larger queues, the difference is substantial: {metric} decreases from approximately {v} to {v}.
- [P54] Explanation of mechanism behind the pattern | template: Without drain, {metric} grows with {factor}, as {reason}. With drain, {metric} stays between {a} and {b}.
- [P55-P56] C. Retransmission overhead then goodput (first sentence of P55 lost); table cited; roundup sentence | template: Drain also does not reduce {metric}, computed as {def}. Overall, {intervention} reduces {A} without sacrificing {B}.
- [P57-P58] D. Delivery across sizes: method sentence, then interpretive sentence (Fig. 6 reading in caption block) | template: These observations suggest that {A} do not come at the expense of {B}.
- [P59] E. Sensitivity setup: values of K, runs, pointer to table | template: We evaluate {param} {values} across the same 12 network configurations, with 30 runs per configuration. Table II summarizes the results.
- [P60] Mechanism-level explanation with graded numbers by queue size | template: A smaller K therefore lengthens the drain: in the {queue}, the median ... lasts {v} with K = 4, compared with {v} with K = 16.
- [P61] Concession then equivalence claim | template: Despite these differences, performance changes little with K. {Metric} remains between {a} and {b} for all values of K.
- [P62] Why, then summary and pointer back | template: This limited effect follows from the {design}: {reason}. Overall, the benefits of {X} are relatively insensitive to {Y}.
### VI Conclusion and Future Work - purpose: restate, summarize numbers, qualify, list future work
- [P63] Restate problem, proposal, mechanism, implementation | template: {Context} ... but frequently overshoots. We propose {mechanism}... We implemented {X} and evaluated ... across {factors}.
- [P64] Results summary with numbers, qualification, sensitivity, future work (two sentences) | template: Experimental results show that {X} reduces {Y} by about {n}%. Future work could investigate {Z}.
Absent sections: separate discussion, limitations, acknowledgments, ethics (none in extract).
## 3. Signature phrasing
### section openers
- "Many Internet transfers are short, including requests for web page objects and HTTP video chunks" [P2]
- "In this paper, we propose a controlled drain mechanism that operates between slow start saturation detection and the transition to congestion avoidance." [P6]
- "The remainder of this paper is organized as follows: Section II reviews related work; Section III presents the drain mechanism;" [P8]
- "We propose a controlled drain mechanism that operates between slow start saturation detection and the transition to congestion avoidance." [P18]
- "Our testbed consists of a virtual machine acting as the TCP sender and a laptop acting as the TCP receiver" [P34]
- "Our evaluation focuses on latency, congestion behavior, and data delivery during slow start and immediately after slow start exit." [P39]
- "We compare two configurations: SEARCH without draining and SEARCH with the proposed drain mechanism (SEARCH+Drain)." [P48]
### paragraph openers
- "Existing approaches handle the transition from slow start to congestion avoidance differently." [P5]
- "Several mechanisms detect approaching congestion before packet loss." [P10]
- "Other congestion control mechanisms also regulate outstanding data." [P15]
- "Loss recovery may overlap with the drain phase." [P31]
- "The drain rate determines how many new segments are transmitted during draining." [P59]
- "Despite these differences, performance changes little with K." [P61]
### transitions
- "However, slow start typically only exits after exceeding the available bandwidth" [P2]
- "Thus, even when an exit mechanism detects saturation before loss, excess data has typically already bloated the bottleneck queue." [P4]
- "This motivates a drain mechanism that can complement existing slow start exit algorithms without requiring changes to their saturation detection logic." [P5]
- "Unlike these mechanisms, our work focuses on controlled draining triggered by slow start saturation detection" [P16]
- "Overall, controlled draining reduces delay and retransmission overhead without sacrificing goodput." [P56]
- "This limited effect follows from the drain design" [P62]
### introducing figures/tables
- "Table II summarizes the results." [P59]
- "For K = 16 (Table II), goodput utilization is nearly unchanged for the 2×BDP queue (62% and 63%)" [P56]
- "Figure 3 compares the mean excess RTT, computed as the difference between observed RTT and the configured base RTT (100 ms)" [caption block]
- "Figure 5 combines retransmission overhead and mean excess RTT, with one point per queue capacity" [caption block]
- "Table I reports the drain target normalized by the true path BDP at drain initiation, based on 322 testbed runs." [caption block]
### reporting results and numbers
- "mean excess RTT decreases from approximately 233 ms to 120 ms for the 4×BDP queue" [P53]
- "a reduction of about 48% in both cases." [P53]
- "increases from 58% to 69% for the 4×BDP queue and from 67% to 72% for the 8×BDP queue" [P56]
- "Mean excess RTT remains between 119 and 144 ms for all values of K" [P61]
- "the median completed drain lasts 535 ms with K = 4, compared with 449 ms with K = 16" [P60]
- "Without drain, the RTT rises to about 450 ms and remains there during congestion avoidance." [caption block, Fig. 2 text]
- "peaks at 511 ms, then drops within 30 ms to near the base RTT (about 120 ms)" [caption block]
### statistical reporting
- "Retransmission overhead and goodput utilization have overlapping 95% confidence intervals for all K" [P61]
- "Error bars show 95% confidence intervals." [Fig. 3 caption]
- "the target Wd is at or above the BDP in 83% of the runs" [P22]
- "(mean ± standard deviation). Numbers in parentheses indicate sample count N." [Table I caption]
- "A normal distribution fitted to the measurements has mean µ = 1.01 and standard deviation σ = 0.25." [Fig. 1 text]
- "with standard deviations below 0.01" [Table I text]
### describing the game/system
- "The sender runs Debian GNU/Linux 13 with a modified Linux 6.13.3 kernel supporting SEARCH and the proposed drain mechanism." [P35]
- "It uses Linux traffic control (tc) to configure the bottleneck bandwidth, propagation delay, queue capacity, and jitter." [P37]
- "The implementation uses a drain rate of K = 16 (i.e., decrease 15 packets for every 16 packets received)." [P33]
- "Draining begins only when W > Wd and F > Wd." [P23]
### describing procedure/participants/hardware
- "we conduct 30 independent iperf3 transfers for each variant, with each transfer lasting 10 seconds." [P49]
- "The bottleneck bandwidth is fixed at 100 Mb/s, with a baseline RTT of 100 ms." [P38]
- "We collect kernel-level congestion control logs to analyze saturation detection" [P50]
- "Excess RTT – the difference between the observed RTT and the configured base RTT (i.e., the minimum link latency)." [P42]
### citing prior work
- "HyStart uses increases in round-trip time (RTT) and acknowledgment-train (ACK-train) measurements to identify congestion [6]." [P3]
- "Limited Slow-Start reduces window growth beyond a configured threshold but does not adapt this limit to path capacity [11]." [P10]
- "Previous SEARCH work (version 3.0) [12] considered an optional congestion window rollback following saturation detection." [P13]
- "Proportional Rate Reduction (PRR) controls transmissions during loss recovery" [P15]
### hedging/limiting
- "can potentially complement different slow start exit algorithms, provided the required sender-side measurements are available" [P6]
- "These observations suggest that the reductions in RTT and retransmission overhead achieved by drain do not come at the expense of data delivery" [P58]
- "Overall, the benefits of draining are relatively insensitive to the drain rate K chosen." [P62]
- "albeit, the effectiveness of draining depends on network conditions, particularly queue capacity and jitter" [P64]
### limitations
- "These conditions may not hold following congestion window reductions, during loss recovery, or under application-limited transmission." [P23]
- "These thresholds are measured during continuous transfers rather than independent object downloads." [P47]
- "excess RTT reflects both queuing delay induced by slow start and delay variation added by the network configuration" [P42]
### future work
- "Future work could investigate adaptive selection of the drain target and drain rate to improve robustness under varying network conditions." [P64]
- "Evaluation over real-world paths, including Wi-Fi and satellite networks" [P64]
- "are also possible future work." [P64]
### conclusion closers
- "We implemented the mechanism in Linux TCP using SEARCH and evaluated its performance across different queue capacities and jitter conditions." [P63]
- "A sensitivity analysis shows that these benefits are relatively the same for drain rates K from 4 to 32." [P64]
### abstract sentences
- "TCP slow start exit often occurs after the sender surpasses the available capacity" [P1]
- "We propose a drain mechanism that complements slow start exit algorithms by draining excess in-flight data to a target congestion window" [P1]
- "We implement and evaluate the mechanism in SEARCH, a rate-based slow start exit algorithm, in the Linux TCP stack." [P1]
- "The latency benefit grows with queue size, reaching about 48% for 4× and 8×BDP queues" [P1]
## 4. Figures and tables
(No figure crops were supplied; chart types are inferred from the caption text.)
- Fig. 1 | V-A / III-A (preliminary) | distribution plot (histogram or density) with fitted normal curve (inferred) | x = W_BDP normalized by configured BDP, y = frequency, 500 runs | "Distribution of the estimated BDP window normalized by the configured BDP, with the fitted normal distribution." noun-phrase fragment with final period | text: "Figure 1 presents preliminary BDP-estimation measurements collected during the development of the drain mechanism." | text sits in the Design section, near gamma [P22]; first reference unknown (extraction).
- Fig. 2 | V-A | two-column time series, cwnd (top) and RTT (bottom), left no drain, right drain | green line marks drain start, gray marks slow start exit | "Left: without drain, Right: with drain. Representative runs showing congestion window (top) and RTT (bottom) for a 4×BDP queue with 50 ms jitter. The green line marks the start of draining; ..." fragments plus full sentences, final period | "Figure 2 illustrates a representative session with a 4×BDP queue and 50 ms jitter." | after first reference.
- Table I | V-A | table, drain target / true BDP by queue x jitter, mean ± SD, N in parentheses | "TABLE I: Drain target normalized by true BDP at drain initiation (mean ± standard deviation). Numbers in parentheses indicate sample count N." | "Table I reports the drain target normalized by the true path BDP at drain initiation, based on 322 testbed runs." | after the reference.
- Fig. 3 | V-B | bar chart (inferred) of mean excess RTT, without vs with drain, per queue capacity, 95% CI error bars | "Mean excess RTT without and with drain across three queue capacities, aggregated over the four jitter settings. Error bars show 95% confidence intervals. Excess RTT is measured relative to the configured 100 ms base RTT." | "Figure 3 compares the mean excess RTT, computed as the difference between observed RTT and the configured base RTT (100 ms), showin with 95% confidence intervals." (sic) | after first reference.
- Fig. 4 | V-C | bar chart (inferred) of retransmission overhead % | "Retransmission overhead without and with drain, across three queue capacities, aggregated over the four jitter settings. Error bars show 95% confidence intervals. Metrics are computed over [0, 2Ts]." | "Figure 4 compares retransmissions, expressed as retransmitted bytes relative to acknowledged bytes, aggregated across the four jitter settings for each queue capacity." | after reference.
- Fig. 5 | V-C | scatter, x = retransmission overhead, y = mean excess RTT, marker shape = queue capacity, error bars both axes | "Retransmission overhead versus mean excess RTT without and with drain (K = 16), one point per queue capacity (indicated by marker shape)." | "Figure 5 combines retransmission overhead and mean excess RTT, with one point per queue capacity" | after reference.
- Fig. 6 | V-D | line chart (inferred), elapsed time vs data threshold 0.1 to 20 MB, with and without drain | "Mean elapsed time to reach acknowledged data thresholds from 0.1 to 20 MB, measured relative to the start of the connection." fragment with period | "Figure 6 presents the mean elapsed time required to reach each acknowledged-data threshold" | after reference.
- Table II | V-E | table of metrics by K (4, 8, 16, 32) and queue capacity | "TABLE II: Sensitivity to the drain rate K. Means over [0, 2Ts], aggregated over the four jitter settings." | "Table II summarizes the results." [P59]; also "(Table II)" in V-C [P56] | cited in V-C before V-E.
- Caption convention: "Fig. N:" and "TABLE N:" with colon; first words are the quantity; ends with a period; metadata sentences follow (error bars, aggregation, window); the "Figure N presents ..." paragraph is a separate reading paragraph.
## 5. Numbers, units and statistics conventions
- Units: spaced ("100 ms", "100 Mb/s", "10 seconds", "0.1 to 20 MB", "15 GB"); "ms" always abbreviated; no "milliseconds" in extracted text.
- Percentages attached: "about 48%", "62% and 63%", "24% to 21%", "9.1% to 4.5%" (one decimal only where small).
- Queue sizes as multiples: "2×BDP queue", "4× and 8×BDP queues"; ranges "between 119 and 144 ms", "from approximately 233 ms to 120 ms".
- Rounding words in front of values: "approximately 141 ms and 134 ms", "about a second", "about 450 ms", "roughly halved".
- Counts as digits: "30 independent iperf3 transfers", "12 network configurations", "500 runs", "322 testbed runs".
- Dispersion: "(mean ± standard deviation)" in table caption; "µ = 1.01 and standard deviation σ = 0.25"; "standard deviations below 0.01".
- Inference: "95% confidence intervals", "overlapping 95% confidence intervals"; no p-values, no effect sizes, no test names.
- Symbols: italic-style variables W, F, Wd, WBDP, K, gamma, Ts; "K = 16" with spaces around "=".
- Significance wording: "the difference is substantial", "performance changes little", "nearly unchanged"; never "significant".
- Test format examples: none; closest is "Retransmission overhead and goodput utilization have overlapping 95% confidence intervals for all K" [P61].
## 6. Notable absences (things this paper never does)
- No participants, questionnaires, or user-experience measures; no "we" about people.
- No p-values, t-tests, ANOVA or effect sizes.
- No separate discussion or limitations section; no "Limitations" heading.
- No numbered research questions or contribution bullets.
- No "Our contributions are" list; the contribution is a single "we propose" paragraph.
- No first-person plural in results prose beyond "we evaluate"; results sentences use the metric as subject.
- No since-clauses and few "while" contrasts in the results.
- No explicit threats-to-validity discussion; scope limits are embedded in method sentences.
- No dedicated figure-introduction sentence in the metrics section; figures come in the results.
- No acknowledgments or ethics text in the extracted body.
## 7. The 12 most specific rules an imitator must follow
1. Open the introduction with a fact about how the Internet is used, ending with a bracketed citation pair "[1], [2]" (as in [P2]).
2. State the gap as a contrast chain: "Although ..., ... rely on ...", then "Thus, ...", then "... are therefore distinct challenges." [P4].
3. Introduce the contribution with "In this paper, we propose ..." and claim decoupling or generality in the next sentence [P6].
4. Put the roadmap in one sentence with "Section N verb ..." clauses separated by semicolons [P8].
5. In related work, use present tense and one sentence per cited mechanism: "{Name} {verb}s {feature} [n]."; end each subsection with "In contrast, our ..." or "Unlike these mechanisms, our work ..." [P14-P17].
6. Describe the mechanism with "the sender" or "the mechanism" as subject, in present tense, mixing passive ("the congestion window is decreased gradually").
7. Describe hardware with one sentence per machine in the form "The {role} is a {device} equipped with {CPU}, running {OS}." [P36].
8. Define each metric in a bullet "{Name} – {definition}" (en dash) before any result, and add a normalization remark [P42-P47].
9. Report results by queue capacity, small case first, then "For larger queues, the difference is substantial:" with "from approximately X ms to Y ms" [P53].
10. Follow numbers with a mechanism explanation sentence ("as excess in-flight data remains in the larger queue") [P54].
11. Use "95% confidence intervals" and "overlapping" instead of significance tests; give no p-values [P61].
12. Close with "Future work could investigate ..." and a second sentence adding "are also possible future work", after a numeric recap that includes one "albeit" qualification [P64].
