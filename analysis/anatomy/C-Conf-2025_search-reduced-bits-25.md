# Anatomy: Reducing Per-flow Memory Use in TCP SEARCH (C-Conf-2025_search-reduced-bits-25)
## 1. Study type and thinking process
- Study type: system/implementation (a bit-shifting technique) with a trace-driven simulation and measurement evaluation. No human participants. IEEE WoWMoM conference format, short (about 2,800 words).
- Research questions / goals (inferred; none are stated as RQs): (1) Can SEARCH's per-flow bin memory be cut by storing bins in fewer bits? (2) How few bits keep SEARCH's slow-start exit decision accurate? The goal appears as a contribution list: "We introduce a bit-shifting technique to reduce memory use for algorithms that require historical data tracking." [P10]
- Motivation chain:
  - Context: SEARCH exits TCP slow start after link capacity but before loss, using a sliding window of delivered bytes [P2].
  - Problem: the window needs 25 bins of 32 bits, so 100 bytes per flow, kernel memory that limits scalability [P6, P20].
  - Gap: prior work on sliding-window aggregation does not reduce memory while keeping precision over a large history [P13].
  - This paper: SEARCH only needs relative delivered bytes, so bins can be compressed on demand [P1, P53].
  - Approach: shift the incoming value and all stored bins right, and record the scale factor (Algorithm 1) [P22, P28-P30].
  - Findings: u16 gives identical exit behaviour and u8 similar; u4 degrades; u16 fits Linux's 104-byte ICSK_CA_PRIV block [P49, P52].
  - Implications: tunable by environment, and applicable to BBR and other history-keeping algorithms [P54, P55, P60].
- Design decisions with stated justification:
  - Bit-shift on demand, all bins together | keeps relative scale, minimal overhead | "This ensures that all bin values remain scaled consistently relative to each other." [P30]
  - Shift only when a value overflows | avoids needless loss of precision | "dynamically adjusts bin values only when needed, ensuring minimal overhead" [P31]
  - Geostationary Viasat link | hardest case for capacity detection | "among the most challenging for determining link capacity over time" [P45]
  - GEO PEP disabled | emulate encrypted/constrained paths | "the GEO PEP is intentionally disabled" [P40]
  - Python simulation fed by kernel ack logs, Cubic with HyStart and SEARCH disabled | one captured trace is replayed at every bin size | "The original data is collected with default TCP Cubic" [P41]
  - Bin sizes u32, u16, u8, u4 in the main comparison | practical sizes only | "this is mostly an academic exercise" for 5- or 13-bit bins [P46]
  - MSE of the normalized difference against u32 | gives a quantitative comparison beyond one run | "we compute the mean squared error (MSE)" [P45]
  - Recommend u16 over u8 | u8 sits at the edge of the MSE trend | "a “safer” choice that has fidelity to the u32 bin size computations" [P47]
  - Compare memory to BBR, Cubic + HyStart, Cubic | puts SEARCH overhead in context | "provide a comparison of the per-flow memory overhead" [P48]
- If a user study: not applicable. Closest analogue (measurement design):
  - IV: bin size (u32, u16, u8, u4 in Fig. 6 and Table I; 4 to 32 bits in Fig. 7). Within-trace (same logs replayed), no counterbalancing.
  - DVs: MSE of normalized difference; exit time in seconds (mean, SD); Early, Late, Chokepoint percentages; per-flow memory in bytes.
  - N: 45 runs over one Viasat-2 GEO link (Fig. 6 shows 1 of them). No participants, no questionnaires, no practice rounds, no exclusions.
  - Hardware: client Intel i7-5820K, 32 GB, Ubuntu 20.04 kernel 5.4.0; server Intel i5-8500, 8 GB, Linux Mint 20.3 kernel 5.10.79; 1 Gb/s links; terminal 144 Mb/s peak downlink [P40].
- Analysis actually performed and order of presentation: (1) one illustrative download, delivered bytes and normalized difference per bin size (Fig. 6); (2) MSE over 45 runs (Fig. 7); (3) memory versus bin bits and versus other TCP variants (Fig. 8); (4) exit-time and exit-category table (Table I); (5) one-paragraph synthesis [P52]. No inferential tests, no CIs, no effect sizes.
- How claims are scoped, generalized and hedged: scope is stated in the closing sections ("the single (if large) dataset tested in this paper" [P60]); recommendations are conditional ("may choose", "could be considered") [P54, P49]; generalization is flagged as potential ("potentially any algorithm that keeps historical data") [P55]; "For this download" limits the single-run reading [P43]; limits listed are processing overhead and base-TCP memory [P56, P57].
## 2. Section-by-section move map
Note: the extraction labels headings oddly. Per the roadmap [P11], "A Overview of SEARCH Algorithm" and "B Dynamic Bit-Shifting" belong to Section III (Methodology); the heading text is missing from the file.
### Abstract - purpose: compress problem, technique and result in one paragraph (6 sentences)
- [P1] Define algorithm: names SEARCH and what it does | template: The {ALGORITHM} is designed to {goal} after {condition} but before {condition}.
- [P1] Mechanism: says how it works | template: To do this, {ALGORITHM} keeps {data} over {window}, aggregated into bins.
- [P1] Problem: "Unfortunately" flag | template: Unfortunately, this {data} must be kept per-flow, adding {cost} for each {unit}.
- [P1] Approach: observation plus proposal | template: We address {problem} by observing that {X} only needs {Y} and propose {technique} that {effect}.
- [P1] Result: quantified range | template: Evaluation of our approach over a {network} shows {metric} can be reduced by {x}% or even {y}% without any significant sacrifice in {quality}.
- [P1] Generalization: one short closing claim | template: Our approach is generalizable to {other}, too, and {other}.
### I INTRODUCTION - purpose: explain SEARCH, the memory problem, the proposal and the paper layout
- [P2] Define: names SEARCH, its aim and mechanism | template: The {ALGORITHM} [ref] is designed to {goal}. To do this, {ALGORITHM} {mechanism}.
- [P3] Background with Figure 1: TCP slow start behaviour | template: {Fig} illustrates this behavior. The left panel shows {X} (blue line) and {Y} (green line) up to {event}.
- [P4] Figure reading, right panel | template: The right panel highlights {quantity}. When {quantity} rises above zero, this indicates that {meaning}.
- [P5] Status: IETF RFC draft and open source versions | template: The {ALGORITHM} RFC draft [ref] was presented at the {body} and critique, deployment and improvements are encouraged.
- [P6] Problem: bins and 32-bit integers (text cut off mid-sentence in the extraction) | template: Since {reason}, the window requires {many}. Unfortunately, the combination of {A} and {B} introduces {cost}.
- [P7] Motivation by prior evidence: scale of flows in gateways and cloud | template: Prior work has shown that {systems} can {fail} at scale due to {cause} [ref].
- [P8] Proposal: key optimization and generalization | template: To address this challenge, we propose {technique} to {effect}, significantly {lowering} {cost} while preserving {quality}.
- [P9-P10] Contributions: two-fold list, numbered inline | template: The contributions of this paper are two-fold: 1) We introduce {X}. 2) We demonstrate {Y}.
- [P11] Roadmap: one sentence joined by semicolons, one clause per section | template: The remainder of this paper is organized as follows: Section II reviews {X}; Section III details {Y}; ... Section VII summarizes {Z}.
### II RELATED WORK - purpose: position the work against sliding-window aggregation and BBR (very short, 6 paragraphs)
- [P12] Topic claim: one-sentence framing | template: Efficient {X} is critical in {systems} that rely on {Y}.
- [P13] Prior work 1: summary then gap | template: {Author} et al. [n] provide {summary}. While their work explores {X}, it does not address {gap}.
- [P14] Prior work 2: propose, then limitation | template: {Author} et al. [n] propose {X}, focusing on {Y}. However, their approach requires {limit}, making it less practical for {context}.
- [P15-P16] Prior work 3 and cross-application: BBR also keeps delivered bytes; could benefit | template: {Author} et al. [n] introduce {system}, that uses {X}, somewhat similar to {ours} -- {Y} could perhaps benefit from {our technique}.
- [P17] Positioning: complement | template: Our work complements these studies by introducing {technique}, significantly reducing {cost} without necessarily compromising {quality}.
### III.A Overview of SEARCH Algorithm - purpose: explain SEARCH enough to follow the bits discussion
- [P18] Mechanism: expectation of doubling per RTT, compare current to expected | template: {ALGORITHM} identifies {X} by leveraging the principle that {Y}. When {Z} (i.e., {gloss}), that suggests {conclusion}.
- [P19] Design: sliding window with bins, bin-by-bin slide | template: Rather than tracking {fine}, the data within {window} is aggregated into {unit} that represent {Z}, significantly reducing {cost}.
- [P20] Default settings: 10 + 15 = 25 bins of u32 = 100 bytes | template: In total, the latest {ALGORITHM} default settings have {n} {units} ..., resulting in a total of {N}.
### III.B Dynamic Bit-Shifting for Compact Data Representation - purpose: describe the technique with a worked example and pseudo-code
- [P21] Worked example (u32 versus u8; text partly lost to extraction): "even the largest value, 280, placed into bin 6" | template: However, if fewer bits were used in each bin, such as {u8}, the {value} would be too large to store.
- [P22] Rule: scale by halving and record | template: In the case where {value} is too large to be stored, the value is scaled by {operation} ... This repeats ({step}) until {condition}.
- [P23-P26] Worked arithmetic with bullets: current and previous windows for u32 and u8 | template: Current window = {a} - {b} = {c} bytes.
- [P27] Check: norm identical (0.375 in both) | template: Computing the norm for the {X} yields {v} and for the {Y} yields {v} -- i.e., the norm is consistent, demonstrating that {claim}.
- [P28] Pseudo-code intro: Algorithm 1 with inputs | template: Algorithm {n} shows pseudo-code for {technique}. The algorithm's inputs ... assume {constant} is defined as {const}.
- [P29-P30] Line-by-line walkthrough | template: Line {n} {verb}s {X} by {Y} and stores this in {Z}. Finally, Line {n} stores {W}.
- [P31] Property summary: on demand, preserves relative values | template: This approach dynamically adjusts {X} only when needed, ensuring {benefit}.
### IV EVALUATION - purpose: testbed, simulation, results
- [P32] Section preview: what is evaluated and the one criterion | template: This section describes how we evaluate {X} with {technique}. The evaluation examines how {IV} impact {DV}.
- [P33, P40] Testbed: mimics last-mile satellite client; hardware, networks, queue, AQM, PEP | template: Evaluation of {X} is on a testbed designed to mimic {scenario}. The client system is {hardware}, running {OS}.
- [P34-P39] Algorithm 1 listing (code lines, extraction fragments, no prose).
### IV.A Delivered Bytes and Normalized Difference - purpose: results for one run, 45 runs, memory and table
- [P41] Method: simulation and data collection | template: All configurations ... are simulated using {tool} to replicate {X}. The original data is collected with {conditions}.
- [P42] Figure 6 legend: line colors, dashed markers C, E, L | template: The left side graphs in {Fig} show {X} (blue line) and {Y} (green line) ... The top pair of graphs is for {default}.
- [P43] Figure 6 reading and takeaway for this download | template: From the figure, comparing {X} shows {pattern}. ... For this download, {variable} can be safely reduced from {a} to {b} without negatively affecting {criterion}.
- [P44-P45] 45-run MSE method and rationale for GEO link | template: To quantitatively compare {X}, we compute {metric}. We do so for {n} runs over the same {link} as in {Fig} (which has 1 run).
- [P46-P47] Fig. 7 reading and practical recommendation | template: Note, while {Fig} shows {X} this is mostly an academic exercise. Practically, only {a} and {b} should be considered.
- [P48] Fig. 8 axes and lines | template: The per-flow memory use scales linearly with {X}. {Fig} illustrates this relationship. The x-axis is {X}.
- [P49] Fig. 8 reading and practical implications | template: As expected, {A} has the lowest {cost} due to {reason}, while {B} has more. Note, {config} can fit into {limit}.
- [P50] Table I definitions of columns | template: The results presented in {Table} highlight {X}. '{Col}' is {definition}. Times are shown in seconds, averaged over all runs with the standard deviation in parentheses.
- [P51] Table I reading with numbers | template: From the table, as {X} decreases, {Y} remain {pattern}. For instance, {numbers}. However, {numbers}.
- [P52] Synthesis: Overall | template: Overall, the analysis suggests {X} can be reduced from {a} to {b} with {outcome}, and to {c} with {outcome}.
### V DISCUSSION - purpose: interpret and generalize (3 paragraphs)
- [P53] Interpretation: relative amounts suffice | template: From our analysis, {storage} is not needed -- {X} compares {a} to {b}, so the relative amounts are all {X} really needs.
- [P54] Tunability: two environments | template: Moreover, the approach presented is tunable to different environments. {Servers A} may choose {X}. Conversely, {servers B} may use {Y}.
- [P55] Generalization to other algorithms | template: The approach as presented is targeted for {X}, but potentially any algorithm that {property} could make use of {technique}.
### VI LIMITATIONS - purpose: two stated limits
- [P56] Limit 1: processing overhead not evaluated, mitigated by typical shift count | template: Our work does not evaluate {X}. While {mitigation}, this could still be significant for {some systems}.
- [P57] Limit 2: only SEARCH memory counted, remedy | template: The analysis ... only considers {X}. {Further analysis} could put this in perspective.
### VII CONCLUSION - purpose: recap, findings, future work (3 paragraphs)
- [P58] Recap of technique | template: To {goal}, we propose {technique} that {effect}. This reduces {cost} but allows {benefit}.
- [P59] Recap of result with example | template: Evaluation shows that compared to {default}, {a} or even {b} have {outcome} while significantly {effect}. For example, {concrete}.
- [P60] Future work: three "could" sentences | template: Future work could do {X}, beyond {limit}. {Y} could be combined with {Z}, perhaps improving upon {W}.
## 3. Signature phrasing (verbatim, with [P#])
section openers
- "Efficient memory management is critical in network protocols that rely on historical data for decision-making." [P12]
- "This section describes how we evaluate the performance of the SEARCH algorithm" [P32]
- "Our work does not evaluate the processing overhead for bit shifting." [P56]
- "The contributions of this paper are two-fold:" [P9]
- "The remainder of this paper is organized as follows: Section II reviews related work;" [P11]
paragraph openers
- "To address this challenge, we propose a key optimization" [P8]
- "The right panel highlights the normalized difference between the sent bytes and the delivered bytes." [P4]
- "Moreover, the approach presented – bit-shifting on demand, only when values get too large – is tunable to different environments." [P54]
- "As expected, Cubic has the lowest memory overhead due to its minimal per-flow data use" [P49]
- "Overall, the analysis suggests SEARCH bin sizes can be reduced from u32 to u16" [P52]
- "From our analysis, storing delivered bytes in a u32 is not needed" [P53]
transitions
- "Unfortunately, this delivery history must be kept per-flow" [P1]
- "However, when the network reaches its capacity, the delivery rate stops doubling" [P3]
- "In fact, the SEARCH exit points are the same for all bin sizes" [P43]
- "Conversely, TCP servers on resource-constrained devices may use small bins" [P54]
- "Correspondingly, the Chokepoint exit percentage decreases from 73.4% for the larger bin sizes" [P51]
- "Practically, only bin sizes of 8 bits (u8) and 16 bits (u16) should be considered" [P47]
introducing figures/tables
- "Figure 1 illustrates this behavior." [P3]
- "Figure 8 illustrates this relationship." [P48]
- "Algorithm 1 shows pseudo-code for the dynamic bit-shifting technique used in SEARCH." [P28]
- "Our testbed is illustrated in Figure 5." [P40]
- "The left side graphs in Figure 6 show the cumulative delivered bytes (blue line)" [P42]
- "From the figure, comparing the graphs on the left top to bottom shows differences" [P43]
- "The results presented in Table I highlight the impact of different bin sizes" [P50]
reporting results and numbers
- "The percentage of runs exiting slow start early is consistent at 4.4% for all bin sizes." [P51]
- "the average exit time for u4 is slightly higher at 11.5 seconds compared to 11.3 seconds for u8" [P51]
- "late exits increase from 22.2% for the larger bin sizes to 25% for the u4 bin size" [P51]
- "Computing the norm for the u32 bins yields 0.375 and for the u8 bins yields 0.375" [P27]
- "The per-flow SEARCH memory use scales linearly with the bit size." [P48]
statistical reporting
- "Times are shown in seconds, averaged over all runs with the standard deviation in parentheses." [P50]
- "we compute the mean squared error (MSE) between the normalized difference with u32 bits" [P45]
- "We do so for 45 runs over the same Viasat link as in Figure 6 (which has 1 run)." [P45]
describing the game/system
- "SEARCH tracks the delivered bytes over time via a sliding window" [P2]
- "the sliding window of delivered bytes over time is broken into smaller intervals, called bins" [P6]
- "By default, each bin in SEARCH is represented as a 32-bit integer (u32)" [P20]
- "the value is scaled by bit-shifting, dividing the value in half and recording that the value was scaled" [P22]
- "The bit-shifting algorithm only acts when a bin is being updated" [P29]
describing procedure/participants/hardware
- "The client system is a PC equipped with an Intel i7-5820K CPU @ 3.30GHz and 32 GB of RAM" [P40]
- "The campus network is connected to the broader Internet through multiple 10 Gb/s uplinks, throttled to 1 Gb/s." [P40]
- "the GEO PEP is intentionally disabled" [P40]
- "The original data is collected with default TCP Cubic – HyStart and SEARCH disabled" [P41]
citing prior work
- "Tangwongsan et al. [6] provide an overview of sliding-window aggregation algorithms" [P13]
- "Prior work has shown that standard TCP stacks like Linux can exhaust memory and fail at scale" [P7]
- "We use a Geo satellite link since prior work has shown these to be among the most challenging" [P45]
- "Our work complements these studies by introducing a bit-shifting technique" [P17]
hedging/limiting
- "BBR could perhaps benefit from the reduced memory afforded by the bit-shifting techniques in our paper." [P16]
- "significantly reducing memory usage without necessarily compromising accuracy" [P17]
- "potentially any algorithm that keeps historical data over time" [P55]
- "this could still be significant for some systems" [P56]
limitations
- "in practice, there is typically only one shift or at most two." [P56]
- "The analysis of overhead presented only considers the additional memory used by the SEARCH algorithm." [P57]
future work
- "Future work could do a more detailed evaluation of SEARCH with different bin sizes" [P60]
- "SEARCH could be combined with other TCP versions (e.g., BBR), perhaps improving upon their default start-up exit conditions." [P60]
- "could help support and refine SEARCH deployment" [P60]
conclusion closers
- "Evaluation shows that compared to the default (u32), u16 or even u8 bins have minimal error" [P59]
- "a u16 bin has about the same overhead at TCP BBR and allows TCP with SEARCH to fit into the Linux kernel without recompilation." [P59]
abstract sentences
- "Unfortunately, this delivery history must be kept per-flow, adding additional memory load for each TCP connection." [P1]
- "Our approach is tunable to the memory-use reduction required compared to the delivery precision needed." [P1]
- "Evaluation of our approach over a satellite network shows SEARCH bin memory use can be reduced by 50% or even 75%" [P1]
- "Our approach is generalizable to other network algorithms, too, and historical data tracking." [P1]
## 4. Figures and tables
- Fig. 1 | Introduction | two-panel line chart | left: sent (green) and delivered (blue) bytes over time with capacity line (dashed blue); right: normalized difference with loss line (dashed red) | "Fig. 1: SEARCH: (left) sent and delivered rates over time, and (right) normalized difference over time." sentence-like fragment, final period | "Figure 1 illustrates this behavior." [P3] | first reference precedes the figure in the paragraph.
- Fig. 2 | Methodology | array diagram of bins | bin index on top, cumulative acked values left to right | "Fig. 2: Bins in SEARCH with default bin size (u32)." fragment, final period | caption-text paragraph "Figure 2 illustrates how SEARCH fills bins with cumulative delivered bytes over time." (inline in the extraction) | figure sits at the section start before the explanatory text.
- Fig. 3 | Methodology | array diagram | same bins with u8 bit-shifting: 280 becomes 140, 20 becomes 10 | "Fig. 3: Bit-shifting applied to u8 bins." fragment, final period | "Figure 3 illustrates bit-shifting for our current example." | text follows the figure.
- Fig. 4 | Methodology | calculation diagram | window = last bin minus earliest bin, u32 top and u8 bottom | "Fig. 4: Window calculations for u32 (top) and u8 (bottom) bin sizes." final period | "Figure 4 depicts the SEARCH window calculations if u32 bins are used (top) compared to u8 bins (bottom)." | followed by bulleted arithmetic.
- Fig. 5 | Evaluation | testbed diagram | client, Viasat terminal, satellite, gateway, server | "Fig. 5: GEO satellite measurement testbed." final period | "Our testbed is illustrated in Figure 5." [P40] | reference in the middle of the hardware paragraph.
- Fig. 6 | Evaluation | 4 x 2 panel line charts | left: delivered bytes (blue) and twice previous (green); right: normalized difference (pink); dashed C, E, L markers; rows are u32, u16, u8, u4 | long caption with "Left:" and "Right:" labels and a note on y-axis ranges, final period | "The left side graphs in Figure 6 show the cumulative delivered bytes (blue line)" [P42] | text follows the figure paragraph and cites it first as "Figure 6 shows the results".
- Fig. 7 | Evaluation | line chart | MSE of normalized difference (y) versus bin bits 4-32 (x) | "Fig. 7: MSE of normalized difference versus bin size." final period | "Note, while Figure 7 shows analysis of non-standard variable sizes" [P46] | text with the "u8 and up exhibit minimal error" reading is attached to the caption block.
- Fig. 8 | Evaluation | line chart plus dashed horizontal lines | x: bin bits; y: per-flow memory; angled blue SEARCH line; dashed BBR, Cubic + HyStart, Cubic | "Fig. 8: Per-flow memory overhead versus bin size. Horizontal dashed lines show BBR, Cubic + HyStart, and Cubic for comparison." two sentences, final periods | "Figure 8 illustrates this relationship. The x-axis is the bin size (in bits)" [P48] | reference then axes then lines.
- Table I | Evaluation | results table | rows bin sizes; columns Exit (mean, SD), Early, Late, Chokepoint percentages | "TABLE I: SEARCH evaluation with different bin sizes." final period | "The results presented in Table I highlight the impact of different bin sizes" [P50] | text defines columns after the table is introduced, then reads the numbers.
- Algorithm 1 | Methodology/Evaluation | numbered pseudo-code listing | Lines 1-26, comments with // | "Algorithm 1 Dynamic bit shifting for memory optimization." | "Algorithm 1 shows pseudo-code for the dynamic bit-shifting technique used in SEARCH." [P28] | walked through line by line in [P29-P30].
## 5. Numbers, units and statistics conventions
- Units are spaced: "32 GB of RAM", "10 Gb/s uplinks", "144 Mb/s", "36 MB", "104 bytes". CPU clock is unspaced: "@ 3.30GHz". Time is spelled out: "11.5 seconds". Percentages are unspaced: "4.4%", "22.2%".
- Bin sizes are written in code style with u prefix: "u32, u16, u8, and u4"; also in words: "8 bits (u8) and 16 bits (u16)", "32-bit integer (u32)".
- Decimals: one decimal for times and percentages ("11.2 seconds", "73.4%"); three for the norm ("0.375"); threshold "0.35 by default".
- Descriptives are in a table, not prose: "Times are shown in seconds, averaged over all runs with the standard deviation in parentheses." [P50] No M/SD notation in prose.
- Counts: numerals ("45 runs", "45 test cases", "25 bins"); "two-fold" is spelled out; "only one shift or at most two".
- Approximation words around numbers: "about the same", "somewhat less", "almost identical", "slightly higher".
- Percent reductions in the abstract are round: "50% or even 75%".
- No test statistics, p-values, CIs or effect sizes. Significance wording is informal: "without any significant sacrifice" [P1] and "deviate significantly for only the u4 bin size" [P43] use "significant" non-statistically.
- Comparative wording pattern: "from X to Y": "increase from 22.2% for the larger bin sizes to 25% for the u4 bin size" [P51].
- Equation or arithmetic written inline with bullets: "Current window = 280 - 60 = 220 bytes" [P23].
## 6. Notable absences (things this paper never does)
- No human participants, questionnaires, QoE ratings, or ethics statement.
- No inferential statistics, p-values, confidence intervals, effect sizes or error bars in the text.
- No numbered research questions or hypotheses.
- No first-person-plural "we found" results sentences; results are mostly agentless ("the exit times remain exactly the same").
- No separate Methodology paragraph on participants or procedure; the testbed paragraph is the only procedure text.
- No units "ms"; no latency numbers.
- No discussion of related work in detail (3 prior-work paragraphs only) and no summary table of related work.
- No future-work phrase "Our future work is"; it uses "Future work could ...".
- No acknowledgment-of-effect-size style or Bonferroni corrections.
- No bullet lists in the prose beyond the two-item contributions and the worked arithmetic.
- No terminology table or definitions section; terms are defined inline with "called", "i.e." and parentheses.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a definition sentence that spells out the acronym with capitals highlighted ("Slow start Exit At Right CHokepoint (SEARCH)") and says what it "is designed to" do.
2. Mark the problem with sentence-initial "Unfortunately," in both the abstract and the introduction.
3. State the contributions as "The contributions of this paper are two-fold:" with 1) and 2) in running text, each starting "We introduce" and "We demonstrate".
4. Write the roadmap as one sentence with semicolons, one "Section N verb" clause per section, ending "and Section VII summarizes our conclusions and possible future work."
5. Use spaced en-dashes ( – ) for parenthetical asides and glosses, and "i.e.," or "e.g.," inside parentheses to define terms in place.
6. Introduce every figure with "Figure N illustrates ..." or "The left side graphs in Figure N show ... (blue line)", then name the line colors, then give a "From the figure," reading.
7. Keep related work to one-sentence-per-work, present tense ("provide", "propose", "introduce"), then a gap sentence with "While ..., it does not address" or "However, their approach requires".
8. Hedge claims with "could perhaps", "potentially", "may", "somewhat", "typically", "mostly" and "about", especially for generalization and recommendations.
9. Put numbers in a table and read them with "From the table," then "For instance," then "However," pattern, using "from X to Y" for each change, one decimal place.
10. Label evaluation outcomes with a one-line overall verdict starting "Overall, the analysis suggests ..." with graded wording (identical, similar, somewhat degrades).
11. Describe the testbed with one hardware sentence per machine, units spaced ("32 GB", "10 Gb/s"), and state a justification for each non-default choice ("is intentionally disabled", "since prior work has shown").
12. End with Limitations as its own numbered section of two short paragraphs ("Our work does not evaluate ..."), and Conclusion future work using "Future work could ..." plus "perhaps improving upon".
