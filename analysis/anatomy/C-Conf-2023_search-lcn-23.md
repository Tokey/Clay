# Anatomy: SEARCH: Robust TCP Slow Start Performance over Satellite Networks (C-Conf-2023_search-lcn-23)
Note: this is a short (about 4-page, about 1,750-word) IEEE LCN 2023 networking paper. The text file has no abstract heading (the abstract survives only as a truncated fragment, P1), no author list, no figure crops, and Table I values are not in the extract. Figure/table chart types below are inferred from captions and text and marked "inferred". Sub-captions and Algorithm 1 are scattered into P11, P16-P17, P19-P22, P24-P25 by the PDF extraction.
## 1. Study type and thinking process
- Study type: system/implementation (a new TCP slow-start exit algorithm, SEARCH) combined with a measurement study (testbed runs over commercial Viasat GEO and Starlink LEO links). No human participants.
- Research questions / goals (inferred; none stated as RQs): (1) Can slow start exit be detected from the gap between bytes sent and bytes delivered one RTT earlier? (2) Is the approach robust to variable RTTs on GEO and LEO links? (3) Does the exit fall between "capacity reached" and "first packet loss"?
- Motivation chain:
  - Context: TCP is a cornerstone of the Internet, but suffers on high-BDP satellite links (GEO about 300 ms one-way, LEO about 40 ms one-way, both variable) [P2].
  - Problem: Linux default (Cubic with HyStart) exits slow start prematurely over satellite; without HyStart it exits too late and loses packets [P3].
  - Gap: packet-pair and RTT-based detection (BEST, HyStart++) are not robust to noisy, variable satellite RTTs [P4, P7-P9].
  - This paper: SEARCH, "Slow start Exit At Right CHokepoint", compares bytes sent with bytes delivered one RTT earlier [P5, P13].
  - Approach: large sliding window (3.5 x min RTT), 10 bins, normalized difference, threshold 0.25, server-side only, O(1) per ACK [P6, P12-P15].
  - Key findings: normalized difference crosses 0.25 between capacity and first loss; approximation error about 2 percent (GEO) and 4 percent (LEO); exit before loss most of the time over 213 GEO and 131 LEO runs [P18, P23, P24, P26].
  - Implications: "suggests potential to enhance TCP performance beyond only satellites" [P27]; kernel implementation and sensitivity analysis to follow [P28].
- Design decisions with stated justification:
  - Disable HyStart in baseline | to show where default slow start would incur loss | "with HyStart disabled (it is typically on by default in Linux)" [P10]
  - Disable Viasat PEP | to pertain to encrypted or costly cases | "to pertain to cases where encryption or cost prevent PEP use" [P10]
  - Large sliding window | RTT variance makes sent/delivered comparison noisy | "To overcome baseline RTT variance, we use a sliding window of data that is much larger than an RTT" [P12]
  - Bins instead of per-packet state | scalability | "To avoid storing per-packet information, we aggregate sent and delivered bytes over a much smaller time period" [P12]
  - Shift delivered bytes by one RTT | data sent in one RTT is acked in the next | "the delivered bytes are shifted back in time by the current RTT before comparison" [P12]
  - Server-side only, minimal per-flow state | incremental deployment | "the implementation must be scalable: a) server-side only for incremental deployment" [P5]
  - Threshold 0.25, window 3.5 x min RTT, ten bins | smoothing; no sensitivity analysis yet | "The window size is 3.5 × the minimum RTT to smooth out variation in link latency." [P13]
  - Two real commercial links, not emulation | related work faulted for simulation/emulation | "the evaluation is based on simulations rather than real network deployments" [P7]
  - Even-spaced downloads over 24 hours | cover time variation of satellite links | "we conducted evenly-spaced downloads over a 24-hour period" [P24]
- User-study details: not applicable (no participants, questionnaires, counterbalancing, compensation, exclusions). Experimental setup instead: testbed with client and server; Viasat Ka-band outdoor antenna (max about 150 Mb/s, min RTT about 600 ms; gateway queue up to 36 MBytes, AQM drops 25% at 18 MBytes); Starlink phased array (peak about 100 Mb/s, min RTT about 40 ms); Linux kernel 5.10.79 instrumented to log sent bytes, delivered bytes, RTTs, cwnd; iperf3 download with TCP Cubic, HyStart disabled; 213 GEO runs, 131 LEO runs. IV = link type (GEO, LEO); DVs = cg, ex, dp, hr times, approximation error.
- Analysis actually performed and order of results: (1) one illustrative GEO run, sent vs shifted delivered bytes then normalized difference (Fig 5); (2) accuracy of the 10-bin approximation against the best case 2000 ms window, GEO (Fig 6), error about 2 percent; (3) same for LEO (Fig 7), window 200 ms, error about 4 percent; (4) aggregate means across all runs in Table I (cg, ex, dp, hr). No inferential tests, CIs, SDs, or effect sizes.
- How claims are scoped, generalized and hedged: the word "preliminary" frames abstract, evaluation and conclusion ("Preliminary results show", "We do preliminary evaluation", "Preliminary evaluation over GEO and LEO links shows"). Success is stated as "most of the time", not a number. Generalization is cautious: "with potentially being applicable to other types of networks" [P1]. Failure modes admitted in one sentence [P15]. Interpretation uses "suggesting", "indicating", "suggests potential".
## 2. Section-by-section move map
### Abstract (fragment, P1) - purpose: state problem, proposal, evaluation setting, preliminary result in 4 sentences
[P1] problem/gap: current TCP exits slow start too early or too late | template: current {system} implementations can either: 1) {failure A}, or 2) {failure B}.
[P1] proposal: announces technique | template: We propose a novel technique to {goal} while avoiding both {A} and {B}.
[P1] evaluation setting: names links, defines them by dash apposition | template: We evaluate our approach over {setting} - {descriptor} that pose challenges to {task}.
[P1] result: hedged headline | template: Preliminary results show a {quality} success rate for {task} over {setting}, with potentially being applicable to {wider scope}.
### I Introduction - purpose: motivate the problem on satellite links, show why prior fixes fail, sketch the idea and algorithm
[P2] context + problem: defines TCP, then high-BDP degradation, then GEO/LEO numbers | template: {Protocol} is a cornerstone of {domain}, providing {benefit}. However, {protocol}'s performance can be severely degraded in {condition}.
[P2] background facts: GEO and LEO latency and variability with citations | template: {Link A} have {property} - about {N} ms one-way - which can negatively impact {use} [{n}].
[P3] mechanism and failure modes: slow start defined, HyStart harm, no-HyStart harm, optimal exit, all pointing to Figure 1a-c | template: {Default} has been shown to be harmful over {links}, causing {failure} depicted in Figure {N}.
[P3] difficulty: why optimum is hard | template: However, determining this optimal {X} is difficult in {setting} due to their variable {Y} over time.
[P4] cost asymmetry: early exit worse than late exit | template: {Failure A} is especially detrimental in {setting} due to how long it takes to {recover}.
[P4] prior approaches rejected: packet-pairs, HyStart++ | template: For instance, {technique} [{n}] has potential but is not robust enough in {condition}.
[P5] proposal with figure: states idea, walks through Figure 2 with t1..t5, then challenge and requirements | template: We propose an alternative approach based on {principle}. Figure {N} depicts the idea with {x} on the x-axes and {y} on the y-axes.
[P5] requirements list: a) b) inline | template: In addition, the implementation must be scalable: a) {req 1}, and b) {req 2}.
[P6] algorithm summary and preview of result (no roadmap) | template: We propose a new algorithm that {does X} to account for {variation}, using {mechanism} to reduce {cost}.
### II Related Work - purpose: sort prior slow-start exit work into three labeled groups and fault each for satellites
[P7] group "Round-trip Time:" run-in label; Ye et al., Balasubramanian et al. | template: {Author} et al. [{n}] propose {system} that {mechanism}. While promising, {limitation}.
[P8] group "Bandwidth Estimate:" four works, each followed by "However" critique | template: {Author} [{n}] proposes {approach}. However, {weakness in satellite setting}.
[P9] group "Satellite-Specific:" Utsumi et al.; ends with advice-style gap statement | template: These approaches would benefit from further analysis beyond {X} to evaluate {Y} in {real setting}.
### III Methodology - purpose: describe testbed, then the algorithm and its overhead
[P10] testbed description in one dense paragraph: links, antennas, gateway queue, PEP, data rates, kernel, iperf3 | template: We used a testbed - shown in Figure {N} - with {n} different {links} to evaluate {goal}.
[P11] figure-reading of RTT variation (text is truncated in extract; Fig 4 sub-captions precede it) | template: These RTT variations pose a challenge to our approach since {reason}.
[P12] design rationale: sliding window, bins, shift by one RTT | template: To overcome {problem}, we use {mechanism}, thus smoothing over {X}.
[P13] naming + parameter table in prose | template: We dub our algorithm {Name} ({Acronym}). Pseudocode for {Name} is shown in Algorithm 1.
[P14] step-by-step pseudocode walk-through, "Each acknowledgment, ..." | template: Each {event}, the {A} and {B} are updated and stored in {structure}.
[P15] overhead and failure modes | template: For overhead, {Name} runs {when}, but only with a constant, and limited, number of operations.
### IV Evaluation - purpose: show preliminary evidence on GEO and LEO
[P16] evaluation framing | template: We do preliminary evaluation of {Name} over both {A} and {B} links using our testbed.
[P18] reading Figure 5a then 5b: axes, colored lines, tracking, divergence, threshold crossing | template: The y-axis is {var} and the x-axis is {var}. The {color} line indicates {event}.
[P19] approximation check: what was compared | template: To verify the accuracy of {approximation}, we compared {A} with {B}.
[P23] reads Fig 6a/6b, states mean error, repeats on LEO with Fig 7a | template: The two lines closely align, indicating the approximation matches well.
[P24] aggregate runs: counts, then Table I variables defined as semicolon-separated list | template: Table I shows the results averaged across all runs for each link: {v1} is {def}; {v2} is {def}.
[P26] interpretation of Table I with headroom vs RTT | template: For the {A} link, {metric} is much greater than {ref} while for the {B} link it is slightly larger than {ref}, suggesting {claim}.
### V Conclusion - purpose: restate contribution and give current work
[P27] contribution restated + preliminary result + broader potential | template: We propose {Name}, a novel algorithm that {does X} via {mechanism}.
[P28] current and planned work | template: Our current work is to {task}, including {detail}. We also plan to {task}.
## 3. Signature phrasing (verbatim quotes)
### section openers
- "The Transmission Control Protocol (TCP) is a cornerstone of the Internet’s communication infrastructure" [P2]
- "We propose an alternative approach based on TCP’s delivery of one window of packets each RTT." [P5]
- "We used a testbed – shown in Figure 3 – with two different bottleneck links" [P10]
- "We do preliminary evaluation of SEARCH over both GEO and LEO satellite links using our testbed." [P16]
- "We propose SEARCH, a novel algorithm that accurately detects a good slow start exit point" [P27]
### paragraph openers
- "The slow start phase in TCP is designed to ramp up to the available bandwidth quickly" [P3]
- "Exiting slow start early is especially detrimental in satellite networks" [P4]
- "To overcome baseline RTT variance, we use a sliding window of data" [P12]
- "Each acknowledgment, the sent and delivered bytes are updated and stored in an array" [P14]
- "For overhead, SEARCH runs each time an acknowledgment is received" [P15]
### transitions
- "However, without HyStart, TCP exits too late, causing excessive packet loss depicted in Figure 1b." [P3]
- "Thus, detecting when bytes delivered are significantly lower than bytes sent one round-trip earlier" [P5]
- "In addition, the implementation must be scalable" [P5]
- "Subsequently, the sent bytes continue to increase, but the delivered bytes do not." [P18]
- "Together, between the green dashed line and the red dashed line is when slow start should exit." [P18]
### introducing figures/tables
- "Figure 2 depicts the idea with RTTs depicted on the x-axes and bytes sent/delivered on the y-axes." [P5]
- "Pseudocode for SEARCH is shown in Algorithm 1" [P13]
- "The normalized difference in sent and delivered bytes is shown in Figure 5b." [P18]
- "Figure 6a displays both normalized graphs, where the blue line represents the original data" [P19]
- "Table I shows the results averaged across all runs for each link" [P24]
### reporting results and numbers
- "All the error values are relatively small, with an average error of about 2 percent." [P23]
- "The approximation error rates (not shown due to space) average a low 4 percent." [P23]
- "In total, we conducted 213 runs over the GEO satellite link and 131 runs over the LEO satellite link." [P24]
- "From the figure, the delivered bytes closely track the sent bytes until the link capacity is reached." [P18]
- "The two lines closely align, indicating the approximation matches well." [P23]
### statistical reporting
- "the normalized difference crosses the 0.25 threshold between the green and red vertical lines" [P18]
- "average a low 4 percent" [P23]
- "Table I shows the results averaged across all runs for each link" [P24]
- "defined as where the normalized difference exceeds 0.1" [P24]
- "The threshold (THRESH) is the limit (0.25) in the difference in the normalized sent minus delivered bytes" [P13]
### describing the game/system
- "We dub our algorithm Slow start Exit At Right CHokepoint (SEARCH)." [P13]
- "Ten bins are used to approximate the sent and delivered rates over the window size, each bin of equal duration." [P13]
- "ssthresh is set to the current cwnd which causes slow start to exit." [P14]
- "SEARCH is server-side only, and uses a large window to account for link variance" [P27]
- "The additional memory needed by SEARCH is likewise small, with only two arrays of 10 integers each" [P15]
### describing procedure/participants/hardware
- "The Viasat link provides a maximum data rate of about 150 Mb/s with a minimum RTT of about 600 ms." [P10]
- "Starlink provides a peak downlink data rate of about 100 Mb/s with a minimum RTT of about 40 ms." [P10]
- "the client connects through an electronic phased array outdoor antenna" [P10]
- "Each run does an iperf3 download using the default TCP slow start with HyStart disabled" [P24]
- "The client is configured with the satellite link as the “last mile” connection downloading from a server" [P10]
### citing prior work
- "Ye et al. [8] propose Personalized FAST TCP that uses link buffers to judge slow start exit times" [P7]
- "Kachooei et al. [5] introduce the BEST algorithm that estimates bandwidth" [P8]
- "Guo et al. [10] proposed a stateful S-Cubic which estimates bandwidth based on a previous flow" [P8]
- "Hystart++ [7] uses increases in RTT to find an exit point" [P4]
- "has been shown to be harmful over LEO and GEO links, causing premature exit from slow start [5]" [P3]
### hedging/limiting
- "Their experiments find their approach improves TCP performance, but likely also struggles over satellite networks." [P8]
- "While promising, the evaluation is based on simulations rather than real network deployments." [P7]
- "with potentially being applicable to other types of networks, more generally" [P1]
- "While fairly simple as a concept, the challenge is an implementation that is robust" [P5]
- "the variations in satellite network RTTs make any RTT-based exit approach problematic" [P4]
### limitations
- "SEARCH can fail with spurious (e.g., non-congestion) packet loss – but then so does traditional slow start." [P15]
- "The effectiveness of SEARCH relies on adequate queue capacity at the bottleneck" [P15]
- "(not shown due to space limits)" [P11]
- "Preliminary evaluation over GEO and LEO satellite networks shows SEARCH can determine a slow start exit point" [P27]
### future work
- "Our current work is to finalize our Linux kernel implementation" [P28]
- "We also plan to compare our proposed algorithm with state-of-the-art approaches, e.g., HyStart++" [P28]
- "and over a wider range of network conditions" [P28]
### conclusion closers
- "The effectiveness of SEARCH in challenging GEO and LEO networks suggests potential to enhance TCP performance beyond only satellites." [P27]
- "suggesting TCP with SEARCH can exit slow start without incurring packet loss." [P26]
### abstract sentences
- "We propose a novel technique to exit slow start while avoiding both premature and belated exits." [P1]
- "We evaluate our approach over commercial satellite links – long, fat networks that pose challenges to determining the right slow start exit time." [P1]
- "Preliminary results show a high success rate for picking appropriate exit points over satellite links" [P1]
## 4. Figures and tables
Fig. 1 | Introduction (P3) | schematic time series of cwnd with three panels a-c (inferred) | premature exit, late exit with loss, optimal exit at chokepoint | fragment, final period: "TCP slow start exit points." | "depicted in Figure 1a", "depicted in Figure 1b", "depicted in Figure 1c" | referenced in P3; sits within the introduction page
Fig. 2 | Introduction (P5) | two-panel schematic of bytes sent (left) and bytes delivered (right) vs RTTs, times t1..t5 (inferred line plot) | x = RTTs, y = bytes | fragment with colon, final period: "Theoretical transmission: sent and delivered bytes." | "Figure 2 depicts the idea with RTTs depicted on the x-axes and bytes sent/delivered on the y-axes." | right after first reference
Fig. 3 | Methodology (P10) | testbed diagram (inferred) | client, server, satellite links | fragment, final period: "GEO and LEO satellite measurement testbed." | "a testbed – shown in Figure 3 –" | first mention inside the sentence, figure on same page
Fig. 4 | Methodology (P11) | (a) cwnd vs time, (b) RTT vs time, GEO (inferred line plots) | sub-captions "(b) Round-trip time." | caption "GEO satellite network." (noun phrase, final period) | text: "Figure 4a shows the congestion window size (cwnd) versus time during a download via the GEO satellite link." | text of reading is in the running paragraph under the figure
Fig. 5 | Evaluation (P18) | (a) sent and shifted delivered bytes (MBytes) vs time (s); (b) normalized difference with 0.25 threshold; red and green vertical lines (inferred line plots) | sub-captions "(a) Sent and delivered bytes." "(b) Normalized difference in (a)." | caption "GEO satellite network." | "The y-axis is the sent/delivered MBytes and the x-axis is the time in seconds." | first reference opens the evaluation paragraph
Fig. 6 | Evaluation (P19) | (a) overlay of best-case and approximated normalized difference, blue and orange; (b) error (inferred) | "(a) Normalized best case and approximated difference." "(b) Error in best case and approximated from (a)." | "Best case and approximated - GEO satellite network." (hyphen, final period) | "Figure 6a displays both normalized graphs, where the blue line represents the original data" | after first reference
Fig. 7 | Evaluation (P23) | (a) approximated sent and delivered, (b) normalized difference, LEO (inferred) | "(a) Approx. sent and delivered." "(b) Normalized difference in (a)." | "SEARCH – LEO satellite network." | "Figure 7a depicts the approximation results, with data and axes as for Figure 5." | after first reference
Table I | Evaluation (P24) | numeric table of per-link averages: cg, ex, dp, hr for GEO and LEO (values not in extract) | rows = links, columns = times in seconds (inferred) | "TABLE I: SEARCH evaluation." (roman numeral, fragment, final period) | "Table I shows the results averaged across all runs for each link: cg is the average time ..." | variables defined in the same sentence as first reference
Algorithm 1 | Methodology (P13, P17) | boxed pseudocode with parameter initialization at top | title "Algorithm 1 SEARCH: Slow start Exit At Right CHokepoint." | "Pseudocode for SEARCH is shown in Algorithm 1, initialized with the parameters at the top" | after first reference
## 5. Numbers, units and statistics conventions
- Units are spaced and abbreviated or spelled out inconsistently: "about 300 milliseconds (ms) one-way" [P2] (first use spelled with abbreviation), then "about 40 ms one-way", "about 600 ms", "only 200 milliseconds" [P23]. Data rates "150 Mb/s", "100 Mb/s". Sizes "36 MBytes", "18 MBytes". Time "24-hour period", "time in seconds".
- Percent is spelled out in prose: "about 2 percent", "a low 4 percent"; but "25%" appears once in the testbed description: "randomly drop 25% of incoming packets at 18 MBytes" [P10].
- Approximation language: "about" before almost every measured quantity (about 300, about 40, about 150, about 600, about 100, about 2 percent).
- Counts use digits: "213 runs", "131 runs", "10 integers", but "Ten bins" is spelled at sentence start [P13] and "two different bottleneck links" is spelled.
- Decimal parameters: threshold "0.25", cg defined "exceeds 0.1", window "3.5 × the minimum RTT" with the multiplication sign.
- Means: "averaged across all runs for each link"; no SDs, no CIs, no M= notation, no p-values, no effect sizes. Significance wording absent.
- Statistics-like reporting is verbal: "The two lines closely align, indicating the approximation matches well." [P23]
- Symbols for Table I are typeset as bare variable names: "cg", "ex", "dp", "hr", introduced by "is" in a semicolon-joined list.
- Complexity notation "O(1)" and code identifiers "ssthresh", "cwnd", "THRESH" appear in running prose.
- Citations are IEEE numeric, bracketed, sometimes stacked "[2], [3]", "[5], [6]".
## 6. Notable absences (things this paper never does)
- No participants, questionnaires, hypotheses, or inferential statistics (no t-tests, ANOVA, p-values, CIs, SD).
- No numbered research questions or contribution bullet list; no roadmap sentence ("The rest of the paper is organized...").
- No separate Discussion or Limitations section; limits sit inside P15 and in "preliminary" framing.
- No headline numerical result in the abstract or conclusion; success is "most of the time".
- No numeric values for Table I results in prose; the reader must open the table.
- No first-person singular, no "players" or "users"; no personified "the study".
- No contrast of own result against baseline numbers (HyStart++ comparison is deferred to future work).
- No acknowledgments of per-run variability (no ranges, no spread).
- No definition boxes; terms ("bin", "headroom") are defined inline with quotes and a dash or comma.
## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Open the introduction with a one-sentence definition of the protocol as "a cornerstone of ..." followed by "However," and the specific degradation condition, then give 2 quantified link facts using "about N ms one-way".
2. Use "However," as the sentence opener for every limitation of prior work and every turn in the problem statement (about 7 times in under 1,800 words), plus "Unfortunately," once.
3. Introduce the proposal with "We propose" in the abstract, introduction (P5, P6), and conclusion, and name it with "We dub our algorithm {Expanded Name} ({ACRONYM})", capitalizing letters to spell the acronym.
4. Organize related work into 2-4 run-in labeled groups ("Round-trip Time:", "Bandwidth Estimate:", "Satellite-Specific:"), present-tense "{Author} et al. [n] propose ...", then a one-sentence "While promising, ..." or "However, ..." critique tied to the present problem.
5. Use spaced en dashes " – " for apposition and for parenthetical asides ("long, fat networks", "shown in Figure 3"); about 10 dash pairs in the paper.
6. Describe the system in present tense and passive/impersonal ("Ten bins are used", "ssthresh is set to the current cwnd"); describe procedure in past tense with "We" ("We used a testbed", "we conducted 213 runs").
7. Bring in each figure with a sentence naming the figure, then axes ("The y-axis is ... and the x-axis is ..."), then line colors ("The red vertical line indicates ..."), then a "From the figure, ..." reading sentence.
8. Report results as verbal readings plus "indicating"/"suggesting" clauses, with sparse numbers: one number per sentence ("an average error of about 2 percent"), spelled "percent".
9. Define table variables in the first sentence that cites the table, as a colon-led semicolon list "cg is the average time when ...; ex is ...".
10. Hedge with "preliminary", "most of the time", "likely", "potentially", "relatively", and admit failure modes briefly with "but then so does traditional slow start".
11. Use fragment captions with colon or dash and a final period ("Theoretical transmission: sent and delivered bytes."); sub-captions "(a) ... (b) ...", and "GEO satellite network." reused across figures.
12. End with a two-paragraph conclusion: first "We propose X, a novel algorithm that ..." plus one broader-potential sentence; second "Our current work is to ... We also plan to ..." with "e.g." in parentheses or after commas.
