# Anatomy: Sharing but not Caring - Performance of TCP BBR and TCP CUBIC at the Network Bottleneck (C-Conf-2019_bbr)
## 1. Study type and thinking process
- Study type: measurement study (hardware-testbed experiments) + system/implementation (testbed) + model-style suggestions (proposed BBR fixes, proof of concept). No human participants.
- Research questions / goals (P6-P8 are partly cut in extraction; only C is verbatim, A and B are recovered from the conclusion P68, marked inferred):
  - "This study seeks to answer the following questions:" [P6]
  - A (inferred): can a low-cost Raspberry Pi testbed be used for "evaluating state of the art congestion control protocols?" [P7, fragment]
  - B (inferred): does BBR induce high loss in shallow buffers, and how does loss vary with buffer size? (answered in P68 B)
  - C (verbatim): "C) Is BBR unfair when run with competing CUBIC flows?" [P8]
- Motivation chain:
  - Context: TCP carries most traffic; "for video, will account for 80% of all global traffic in 2019" [P2].
  - Problem: loss-based CUBIC fills buffers, so RTTs go from milliseconds to seconds and video QoS drops [P2].
  - Prior fix: Google's BBR estimates BtlBw and RTprop to sit at the BDP and avoid bufferbloat [P3]; deployed at YouTube, Spotify, Dropbox [P4].
  - Gap: BBR "may not operate well" in shallow buffers and against CUBIC, per three prior papers [P5].
  - This paper: a controlled hardware testbed with wide parameter sweeps (capacity, RTT, queue length, protocol, flow count) [P9].
  - Findings: static CWND cap and wrong minimum RTprop estimates cause the loss and the throughput cycling [P10]; 20-second cycles with CUBIC [P50].
  - Implications: feedback loop on CWND cap, and RTprop estimate that rarely increases [P59, P64]; streaming apps need consistent throughput [P65].
- Design decisions with stated justification:
  - Real hardware, not simulation | runs mainline Linux BBR/CUBIC code | "thus ensuring adherence to implemented protocol behavior" [P33].
  - 8 Raspberry Pis, separate host per flow | cheap enough to remove confounds | "removing any confounding factors from multiple flows originating from a single machine" [P33].
  - Dumbbell topology | traditional standard | "configured in a traditional dumbbell topology shown in Figure 3" [P34].
  - Cap hosts below 225 Mb/s | USB 2.0 limit found in pilots | "limited by the USB 2.0 bus speed" [P35].
  - Fixed 25 ms RTprop (24 ms NetEm delay) | align with earlier work | "to align with previous research [5]" [P36].
  - Two small-bucket token bucket filters | stop token bursts disturbing BBR bandwidth estimates | "to limit instantaneous bursts [20]" [P36].
  - Validate before experimenting | science needs reproducibility | "it is vital to confirm that prior work is reproducible" [P38].
  - Queue size expressed in BDP | comparability across link speeds | "analysis of router queue size is relative to the BDP" [P47].
  - Show only steady state (minutes 2 to 4 of 5) | avoid startup transients | caption text near Fig 7: "steady state (minutes 2 to 4 of a 5 minute connection)".
  - Fixes tested only as proof of concept | not a full implementation | "meant as an inspiration, not as a vigorous implementation" [P58].
- If a user study: not applicable (no participants, questionnaires or compensation). Experimental factors instead:
  - IVs: flows (2, 4, 8), protocol (BBR, CUBIC, mixed 2+2), capacity (40, 80, 120 Mb/s), router queue 0.25 to 8 BDP; fixed RTprop 25 ms; duration 5 minutes; 3 identical trials per queue size [P40, P45].
  - DVs: loss rate (router drops, 500 ms intervals), throughput per protocol, queue occupancy, RTT, inflight packets from pcap [P36, P44].
  - Hardware: Raspberry Pi 3B+, Linux kernel v4.17; router Intel i7, 12 GB RAM, Broadcom BCM5722 Gigabit cards [P35-P36]. No exclusions; no practice rounds, but a validation run [P38].
- Analysis actually performed and order of results:
  - Order: validate testbed vs Cardwell (IV-A) -> single-protocol loss in shallow buffers (IV-B) -> loss across queue sizes (IV-C) -> BBR vs CUBIC (IV-D: shallow, then medium/large with cycle walk-through) -> proposed fixes (IV-E).
  - Descriptives only: time-series, mean with 25th/75th percentile lines (Fig 10); averages of 3 trials; no inferential tests, no CIs, no SDs.
  - Verbal mechanism analysis annotated onto a time-series figure ("CUBIC Dominates", "BBR takes over").
- How claims are scoped, generalized and hedged:
  - Heavy reliance on prior-work confirmation: "We confirm these prior BBR results but in a broader range of network scenarios" [P31].
  - Omitted results are deferred: "not shown due to lack of space, but can be found in the full report [21]" [P47].
  - Fixes hedged with modals: "BBR could instead always use the historical minimum RTT" [P64]; "This could allow BBR to detect a route change" [P64].
  - Future work: other buffer-filling protocols and 4G, 5G, satellite [P69].
## 2. Section-by-section move map
### Abstract - purpose: problem, method, finding, suggestion in 4 sentences
[P1] Problem-with-incumbent: CUBIC fills buffers, harms video | template: {Class of protocols}, such as {X}, can unnecessarily {harm}, adding {cost} that degrade {application}.
[P1] Introduce-newcomer: BBR and what it estimates | template: Newcomer {Acronym expanded} uses estimates of {A} and {B} to try to operate at {ideal}.
[P1] Present-results: experimental findings of misestimation | template: We present detailed experimental results showing that, in practice, {X} can {fail}, causing {effect A} and {effect B}.
[P1] Suggest: improvement | template: We suggest methods for improving {X}'s {mechanism} to provide more {goal}.
### I Introduction - purpose: motivate BBR evaluation, pose questions, list contributions
[P2] Context + problem: TCP and video, CUBIC bufferbloat, cites [1]-[4] | template: {Protocol} is the most commonly used {thing} and, for {use}, will account for {N}% of {total} in {year} [1].
[P3] Describe subject: what BBR does and why optimal | template: {X}, a new {thing} developed by {org} [5], aims to combat {problem} by estimating {A} and {B}.
[P4] Evidence of success: three deployments | template: In practice, {X} has been successfully deployed in {place}, increasing {measure} [5].
[P5] Gap statement: where BBR fails | template: Despite promising performance, {X} may not operate well on {condition A} and when in {condition B} [5], [9], [10].
[P6-P8] Research questions: lettered list (A-C), partly lost in extraction | template: This study seeks to answer the following questions:
[P9] Approach summary: testbed plus varied parameters | template: We set up a {testbed} for controlled experiments ... These tests vary: {a}, {b}, {c}, and {d}.
[P10] Findings preview + justification of replication | template: Analysis of the results verifies prior work regarding {X}. ... Specifically, we find that {finding A} and {finding B} are due to {cause}.
[P11-P14] Contribution list: bullets starting with nouns, each "validating {cite}" plus "new observations" | template: Extension to understanding {X}, validating {Author} et al. [n], with new observations on {Y} versus {Z}.
[P15] Roadmap: one semicolon-joined sentence | template: The rest of this paper is organized as follows: Section II discusses {A}; Section III describes {B}; Section IV analyzes {C}; and Section V summarizes {D}.
### II Related Work (intro) - purpose: subsection map
[P16] Roadmap: parenthetical section pointers | template: This section defines {A} (Section II-A), and describes {B} (Section II-B), including {C} (Section II-C).
### II-A The Optimal Operating Point - purpose: define the theory
[P17] Define concept: BtlBw, RTprop, BDP, Kleinrock's point | template: The theoretical optimal operating point for a network flow using TCP is when exactly one {unit} of {thing} is in flight at all times.
[P18] Read Figure 1: axes, then regions, then consequence | template: This relationship can be seen in Figure 1, with {X} depicted on the x-axes and {Y} on the y-axis.
### II-B Recent Congestion Control Protocols - purpose: taxonomy
[P19] Taxonomy intro: three families with forward pointers | template: The different approaches include: {family} (Section II-B1) that {does}, {family} (Section II-B2) that {does}, and ...
[P20] Loss-based definition | template: {Family} protocols treat {signal} as {meaning}, increasing {x} until {event} whereupon they decrease {x}, and repeat the cycle.
[P21] CUBIC description | template: TCP CUBIC [3], the de facto standard {class} protocol, aims to {goal} by controlling {param} with a {function}.
[P22] Utility-based definition and contrast | template: Unlike {family A} protocols (such as {X}), {family B} protocols do not have {feature}, but rather have just {feature}.
[P23] PCC description | template: The {family} {Name} [14] works under the assumption that {assumption}.
[P24] Copa description and contrast with Vegas | template: {Name} [15], another {family} protocol, uses a simple set of rules to {do}.
[P25] Measurement-based definition by contrast with the other two | template: Conversely, {family} protocols attempt to estimate {X} and explicitly adjust {Y} to try to meet the optimal.
[P26] Vegas mechanism | template: {Name} [16] measures {A} and {B} to estimate {C}.
[P27] Theory vs practice critique | template: In theory, this scheme should let {X} {do}, but in practice {X} tends to be {flaw}.
### II-C Bottleneck Bandwidth and Round-trip propagation time - purpose: BBR mechanism and known faults
[P28] Mechanism walk-through by state; foreshadows own results | template: However, as we show in Section IV, {design choice} can cause {problems}.
[P29] Known fault 1 (Hock et al.) | template: {Author} et al. [11] find that when {condition}, {X} pathologically over-estimates {Y}.
[P30] Known fault 2 (Scholz, Miyazawa) | template: {A} et al. [9] and {B} et al. [10] show that {X} also produces {problem} when {condition}.
[P31] Bridge to own work | template: We confirm these prior {X} results but in {broader scope} and provide additional explanations in Section IV.
### III Experiments - purpose: describe testbed and parameters
[P32] Overview plus cost argument | template: We set up a {hardware} and develop a set of custom tools that enable {experiments}.
[P33] Testbed inventory and justification of hardware vs simulation | template: The use of hardware (versus simulation) allows us to {benefit}, thus ensuring {property}.
[P34] Topology | template: The hardware is configured in a traditional {topology} shown in Figure 3.
[P35] Host spec, pilot tests, scripts, repository | template: Pilot tests (not shown) reveal {finding}, limited by {cause}.
[P36] Router spec, delay, shaping, capture | template: The router uses {tool} [n] to add {parameter}.
[P37] Table pointer | template: Our experiments vary {a}, {b}, and {c}, as shown in Table I.
[P38] Validation paragraph with run-in label | template: Validation: When creating a novel {thing}, it is important to validate {x} against known results.
### IV Results (intro) - purpose: subsection map with semicolons
[P39] Roadmap | template: This section: validates {A} (Section IV-A); extends {B} (Section IV-B); evaluates {C} (Section IV-D); and proposes {D} (Section IV-E).
### IV-A Standard BBR Behavior - purpose: confirm base behavior
[P40] Replicate a known result: setup with numbers | template: Prior work has shown that {claim} [11]. We verify this by running {N} flows for {duration} at {rates}.
[P41] Read figure with reference line, contrast CUBIC vs BBR (paragraph body leaked into caption block in extraction) | template: In contrast, {X} creates {result} of about {value}.
[P42] Generalize across table range, defer to full report, interpret | template: Over the full range of {factors} listed in Table I, analysis confirms that {result}.
### IV-B BBR in Shallow Buffers - purpose: show loss with small queue
[P43] Reasoning from prior result to prediction | template: Since {fact}, when {condition} {X} has the potential to {harm}.
[P44] Single scenario and graph reading | template: We evaluate a {scenario} with {parameters}. Figure 6 depicts {measure} averaged over {window}.
### IV-C BBR over Different Router Queue Sizes - purpose: sweep queue size
[P45] Sweep design | template: We evaluate {X} over a range of {factor}. Specifically, we run {n} identical trials at {values}.
[P46] Result with confirmation of prior work | template: This result confirms the findings of {Author} et al. that {claim}, while providing specific analysis of {new}.
[P47] Definitions of shallow/medium/large, caveat | template: From here on, we refer to {range} as {label}, {range} as {label} and {range} as {label}.
### IV-D BBR's Interplay with CUBIC - purpose: fairness
[P48] Motivate concern | template: Another concern with {X} is when it competes with {Y}.
[P49] Shallow buffers: figure reading, causal "because ... whereas" | template: ... relative throughput for {A} is much lower than {B} because, again, {A} responds to {C} whereas {B} does not.
[P50] Medium buffers: setup and cyclic behavior | template: {A} and {B} exhibit cyclic performance - they alternate which flows dominate the connection over a regular {N} second period.
[P51] Phase 1 (bold run-in "CUBIC Dominates.") | template: When {X} has an accurate estimate, it caps {y} at {z}.
[P52] Positive feedback loop explanation | template: Since {a} is proportional to {b}, as {c} gets more, {d} observes less and thus decreases.
[P53] Phase 2 ("BBR takes over.") with time stamps from Fig 9 | template: ... (e.g., time 28 seconds of Figure 9a).
[P54] Consequence: loss | template: Because {state}, {X}'s increased {y} causes a large amount of packet loss for both.
[P55] Cycle closes | template: This continues for 10 seconds, whereupon BBR again probes ... and the cycle repeats.
[P56] Full sweep figure: axes, thick/thin lines, then reading | template: The x-axis depicts {A}, and the y-axis {B}. The thick lines depict the mean ... with the thinner colored lines showing the 25th and 75th percentiles.
[P57] Trend sentence pair | template: As {factor} gets larger, {X} becomes more limited by {Y}. This causes {Z} to progressively {effect}.
### IV-E Improving BBR's Performance - purpose: propose fixes
[P58] Summarize two weaknesses and disclaim evaluation | template: We have identified two performance weaknesses in {X}: {a}, and {b}.
[P59] CWND cap: too large vs too small, suggestion, analogy to Copa | template: These results indicate that this {param} is sometimes too {large} to suit the network conditions.
[P60] Rule sketch with "can infer" | template: When {observation}, {X} can infer {state}, and in response {X} can {action}.
[P61] Manual modification test | template: We demonstrate that {X} is responsible for {Y} by manually adjusting {Z}.
[P62] Result of modification | template: Thus, the {param} helps determine {property} by {mechanism}.
[P63] RTprop problem statement | template: The {X} should be nearly constant for the same {path}, only changing after {event}.
[P64] Alternative design with trade-off | template: With this change, {X} would no longer be responsive to {Y}.
### V Conclusions and Future Work - purpose: restate importance, contributions, answers, future
[P65] Importance framing | template: As {X} becomes more widely adopted in {domain}, it is important that {X} provides {property}.
[P66] Contribution list (a-f) inline | template: Contributions of our work include: a) {item}; b) {item}; ...
[P67-P68] RQ answers lettered A-C with numbers | template: In response to the questions posed in the Section I: A) ... B) ... C) ...
[P69] Suggestions and future work | template: Future work is needed to implement and test these proposed changes. Future work could also verify that ...
## 3. Signature phrasing (verbatim)
- Section openers
  - "This section: validates BBR's behavior (Section IV-A); extends previous work in shallow buffers (Section IV-B)" [P39]
  - "This study seeks to answer the following questions:" [P6]
  - "We set up a hardware testbed and develop a set of custom tools" [P32]
  - "This section defines the optimal network operating point (Section II-A)" [P16]
  - "The contributions of this work include:" [P11]
- Paragraph openers
  - "In theory, this scheme should let Vegas operate near Kleinrock's operating point" [P27]
  - "Another concern with BBR is when it competes with CUBIC and other loss-based congestion control." [P48]
  - "Because BBR relies on an estimated RTprop and BtlBw, BBR has inconsistent behavior" [P29]
  - "We evaluate BBR's loss rate over a range of router queue sizes." [P45]
  - "Since multiple BBR flows competing at a bottleneck create about a BDP queue" [P43]
- Transitions
  - "In contrast, BBR creates a persistent queue of about 1.1 BDP" [P41]
  - "Thus every congestion control protocol seeks a "good" operating point" [P19]
  - "However, as we show in Section IV, the larger CWND can cause high packet loss" [P28]
  - "In other words, even when BBR decreases its inflight packets, the queue stays relatively filled." [P53]
  - "Thus, the CWND cap helps determine inter-protocol fairness by limiting throughputs." [P62]
- Introducing figures/tables
  - "This relationship can be seen in Figure 1, with the packets inflight depicted on the x-axes" [P18]
  - "Figure 6 depicts the loss rate at the router averaged over 500 ms intervals." [P44]
  - "Figure 9 shows the results, annotated to match the explanations that follow." [P50]
  - "Our experiments vary flows, protocols, network capacities and router queue sizes, as shown in Table I." [P37]
  - "The x-axis depicts the queue size for each trial, and the y-axis the throughput utilized by the flows" [P56]
- Reporting results and numbers
  - "From the graph, loss varies considerably over time, but persists and averages over 10 percent." [P44]
  - "BBR creates a persistent queue of about 1.1 BDP, increasing to roughly 1.5 BDP during bandwidth probing." [P41]
  - "Loss rates are 5.5% for a router buffer size of 1 BDP, doubling to about 11%" [P68]
  - "around time 28 seconds, the RTT is still much higher than the true RTprop - around 60 ms rather than 25 ms." [P53]
- Statistical reporting
  - "The thick lines depict the mean throughput of BBR (red) and CUBIC (blue)" [P56]
  - "the thinner colored lines showing the 25th and 75th percentiles, averaged over half second intervals" [P56]
  - (no tests; only "averaged over the 3 trials" in the Fig 7 caption-block text)
- Describing the game/system (here: testbed)
  - "Our testbed, named "Panaderia" which translates to "bakery" or "bread shop" in Spanish" [P33]
  - "The router uses NetEm [18] to add a fixed propagation delay of 24 ms" [P36]
  - "Each Raspberry Pi is a model 3B+ running the Linux kernel v4.17." [P35]
- Describing procedure/participants/hardware
  - "We verify this by running 2, 4, and 8 BBR flows for 5 minutes at 40, 80, and 120 Mb/s" [P40]
  - "Pilot tests (not shown) reveal an individual Raspberry Pi has a maximum sending rate of about 225 Mb/s" [P35]
  - "We developed a series of Python scripts to allow us to nimbly run experiments" [P35]
- Citing prior work
  - "Hock et al. [11] find that when multiple BBR flows share a bottleneck" [P29]
  - "confirming prior results by Scholz et al. [9] and Miyazawa et al. [10]" [P50]
  - "This result confirms the findings of Hock et al. that in practice BBR's inflight is 2.5 BDP [11]" [P46]
  - "Spotify AB, an audio streaming platform, has found that BBR helps reduce streaming stutters [7]" [P4]
- Hedging/limiting
  - "Despite promising performance, BBR may not operate well on pathways with shallow router buffers" [P5]
  - "This could allow BBR to detect a route change without increasing its CWND erroneously." [P64]
  - "Note that the evaluation is meant as an inspiration, not as a vigorous implementation." [P58]
  - "Results are not shown due to lack of space, but can be found in the full report [21]." [P42]
- Limitations
  - "with a limited proof of concept evaluation" [P58]
  - "These results are omitted due to lack of space" [P49]
  - "Pilot tests (not shown)" [P35]
- Future work
  - "Future work is needed to implement and test these proposed changes." [P69]
  - "Future work could also verify that BBR's unstable behavior is present in competition with any buffer-filling congestion control." [P69]
  - "BBR evaluation over broader network conditions such as 4G, 5G and satellite is important." [P69]
- Conclusion closers
  - "Currently, BBR's high loss rates in shallow buffers ... can be inefficient for throughput and disastrous for streaming audio and video" [P65]
  - "In response to the questions posed in the Section I:" [P67]
- Abstract sentences
  - "We present detailed experimental results showing that, in practice, BBR can misestimate the bottleneck bandwidth and RTT" [P1]
  - "We suggest methods for improving BBR's estimation mechanisms to provide more stability and fairness." [P1]
  - "Newcomer Transport Control Protocol (TCP) BBR (Bottleneck Bandwidth and Round-trip propagation time)" [P1]
- Other fingerprints
  - "It is crucial for experimental results to be reproduced by others within the scientific community" [P10]
  - "Our work goes further than previous research since our wide variety of tests allows us" [P10]
  - "a first-class scientific contribution" (Fig 4 caption-block text)
## 4. Figures and tables
Figure 1 | II-A | line charts (two stacked): x packets inflight; y RTT (top) and delivery rate (bottom); labels RTprop, BDP, BtlBw | "Optimal operating point [9]." fragment, final period, with citation | "This relationship can be seen in Figure 1" [P18] | right after the first reference paragraph.
Figure 2 | II-C | state-transition diagram of BBR (startup, drain, PROBE BW, PROBE RTT) | "BBR state transition diagram." fragment, final period | "BBR operates using a series of states shown in Figure 2." [P28] | next to the reference.
Figure 3 | III | network topology diagram: Raspberry Pis, switches, router | "Hardware testbed topology." fragment, final period | "configured in a traditional dumbbell topology shown in Figure 3" [P34] | after reference.
Table I | III | parameter table: flows, protocols, capacities, queue sizes | "TABLE I. EXPERIMENT PARAMETERS." (IEEE capitals) | "as shown in Table I." [P37] | after reference.
Figure 4 (a, b) | IV-A | time-series of per-flow throughput; Cardwell et al. vs Panaderia | "Comparison of Cardwell et al. [5] to our Panaderia testbed." fragment with final period | extracted caption block reads "Figure 4a depicts the throughputs of 5 simultaneous BBR flows" (long caption-like paragraph, text body) | the caption paragraph carries its own reading.
Figure 5 | IV-A | time-series of queue size, BBR and CUBIC, 80 Mb/s, 8 BDP queue | "BBR and CUBIC in a large router queue." | "similar to what is shown in Figure 5" [P42] | text begins "Figure 5 depicts 4 BBR flows competing for an 80 Mb/s link" in the extracted block.
Figure 6 | IV-B | loss-rate time series, 0.5 BDP queue | "BBR's loss rate in a small router queue." | "Figure 6 depicts the loss rate at the router averaged over 500 ms intervals." [P44] | first referenced in P44; re-referenced in P49.
Figure 7 | IV-C | loss rate vs queue size in BDP, averaged over 3 trials | "BBR's loss versus router queue size." | extracted: "Figure 7 depicts the results. The x-axis is the maximum router queue length in terms of the BDP" | text immediately after P45-P46.
Figure 8 | IV-D | relative throughput BBR vs CUBIC, shallow | "Throughput utilization." (2 words) | "Figure 8 depicts the relative throughputs of BBR and CUBIC competing over a shallow (0.5 BDP) buffer" [P49] | in-paragraph.
Figure 9 (a-d) | IV-D | annotated multi-panel time-series: throughput, queue, loss, RTT | "BBR and CUBIC show cyclic performance in medium buffers." full verb phrase | "Figure 9 shows the results, annotated to match the explanations that follow." [P50] | before subpoints; subpanels cited as "Figure 9b".
Figure 10 | IV-D | mean line (red BBR, blue CUBIC) plus 25th/75th percentile lines vs queue size | "BBR and CUBIC's interplay versus router queue length." | "visualizing this interplay ... in Figure 10" [P56] | after.
Figure 11 | IV-E | loss vs queue length for modified BBR | "Modified BBR Shallow's loss versus router queue length." | "Figure 11 depicts loss rate at the router calculated with a 500 ms sliding window as in Figure 7." | in-section.
Figure 12 | IV-E | same format as Fig 10 for BBR Shallow vs CUBIC | "BBR Shallow and CUBIC's interplay versus router queue length." | "as shown in Figure 12, following the format of Figure 10" [P62] | note [P49] cites Figure 12 before Figure 11 and 10 (out-of-order forward reference).
## 5. Numbers, units and statistics conventions
- Units spaced: "80 Mb/s", "25 ms", "24 ms", "225 Mb/s", "500 ms", "2 MBytes (8BDP)". Capital-M "MB/s" appears once in Fig 4 text ("80 MB/s link"), a probable slip.
- Percent written two ways: "80%", "5.5%", "about 11%" and "averages over 10 percent", "about 10 percent".
- Time: "5 minutes", "20 second period", "20-second throughput cycles" (hyphen when adjective in P68), "10 seconds", "time 28 seconds", "time 0 to 10 sec."
- Counts as digits: "2, 4, and 8 BBR flows"; "8 Raspberry Pi computers"; "3 identical trials"; "two network switches" and "two token bucket filters" spelled out (small counts in noun phrases); "just 4 packets".
- Oxford comma in numeric lists: "40, 80, and 120 Mb/s" [P40]; but missing in "40, 80 and 120 Mb/s" [P49] (inconsistent).
- BDP multiples: "0.5 BDP", "1.5 BDP", "2 BDP", "8 BDP maximum", "1 to 1.5 BDP".
- Queue sizes listed to two decimals: "0.25, 0.50, 0.75, 1.25, 1.50, 2.00, 4.00, and 8.00 BDP" [P45].
- Approximation words: "about", "roughly", "around", "over", "almost": "about 1.1 BDP", "roughly 0.25 CUBIC's", "around 60 ms rather than 25 ms".
- Means and spread: "The thick lines depict the mean throughput" and "25th and 75th percentiles" [P56]; no SD, no CI, no "M =" format.
- Test reporting: none; no p-values, no effect sizes, no significance wording. Strength words instead: "considerably", "drastically", "extremely unfair", "massive packet loss".
- Citation format: IEEE bracket numerals "[5]", "[5], [9], [10]", "Hock et al. [11]"; typo "Cardwell et. al [5]" [P38].
- Headline N: not applicable; the equivalent headline is "8 Raspberry Pi computers".
## 6. Notable absences (things this paper never does)
- No human participants, no questionnaire, no ethics statement, no QoE measurement (QoE only motivates; "video streaming Quality of Service (QoS)" is the only named quality term).
- No inferential statistics, no confidence intervals, no error bars described, no effect sizes.
- No separate Discussion or Limitations section; limitations appear only as "limited proof of concept" and "not shown due to lack of space".
- No numbered research hypotheses; RQs are lettered A-C.
- No related-work comparison table; no "Our contributions are three-fold" phrase (uses "The contributions of this work include:").
- No "players", "users" or "participants"; "users" never appears; agents are protocols ("BBR", "CUBIC").
- Captions are never full descriptive sentences with numbers; they are short fragments.
- No Oxford-comma discipline, no "ms" vs "milliseconds" contrast (only "ms" and "seconds"); no first-person "I".
- No em-dash-free style: this paper uses spaced hyphens as dashes ("- video streaming has real-time constraints", extracted as an en dash).
## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Open the abstract with a general problem sentence on a class of systems ("{Class}, such as {X}, can unnecessarily {harm}"), then a "Newcomer {X}" sentence, then "We present detailed experimental results showing that, in practice, ...".
2. In the introduction, use paragraphs of 3-5 sentences: context with a percentage and citation, then the new system, then deployments, then "Despite promising performance, X may not ...".
3. Pose study questions as lettered items A), B), C) after "This study seeks to answer the following questions:", and answer them in the conclusion with "In response to the questions posed in the Section I:" and the same letters.
4. List contributions as bullets that each name a confirmation and an extension: "validating {Author} et al. [n], with new observations on ...".
5. End the introduction with one semicolon-joined roadmap sentence beginning "The rest of this paper is organized as follows: Section II discusses ...".
6. Open each Related Work subsection with a definition-style sentence "{Family} protocols {verb} ..." and cite each protocol on first mention in brackets; present tense for others' work ("find", "show", "treat").
7. Introduce every figure with "Figure N depicts {what}" then read the axes ("The x-axis depicts ..., and the y-axis ...") then give the trend sentence beginning "From the figure, ...".
8. Write results as present-tense time-ordered mechanism prose with italic/bold run-in labels (e.g. "CUBIC Dominates.", "BBR takes over.") and tie each claim to a time stamp in a figure.
9. Defer extra data with "not shown due to lack of space, but can be found in the full report [21]".
10. Explain causes with "Since ..., " and "Because ..., " sentence openers and "This causes ..." / "Thus, ..." follow-ups; use "in practice" vs "in theory" contrasts.
11. Number format: "80 Mb/s", "25 ms", "5 minutes", queue sizes in BDP, lists with digits and "and"; approximations with "about", "roughly", "around"; no statistical tests.
12. Close with a conclusion of importance + contributions list a)-f) + lettered answers with numbers + "Future work is needed to ..." then "Future work could also ...", ending on a broader-conditions item.
