# Anatomy: Evaluating the Impact of Playout Buffer Policies on Cloud Gaming QoE (C-Conf-2025_cushion-qomex-25)

## 1. Study type and thinking process
- Study type: measurement study (trace-driven simulation of playout buffer policies) + model (applies two earlier Claypool-lab QoE models). The input traces come from an earlier lab user study. There is light system/implementation work (the Cushion simulator). QoMEX 2025, short IEEE two-column paper (about 5 pages; pilot deep-read).
- Research questions / goals: no numbered RQs. Stated goal: "This paper investigates playout buffer policies on cloud gaming QoE by employing a trace-driven simulation framework" [P1]; "we explore how playout buffer policies affect cloud gaming QoE by analyzing delay and frame jitter using trace-driven simulation" [P4].
  Inferred RQs (inferred): (1) How do LLR and QM settings change interrupt frequency (IF), interrupt magnitude (IM) and playback delay under low vs. high jitter? (2) Which policy and setting gives the best modeled QoE, compared with no buffer?
- Motivation chain:
  - Context: cloud gaming renders on remote servers and streams to low-end devices [P2].
  - Problem: congestion, variable delay and fluctuating bandwidth "can cause delayed responses and frame stuttering, degrading QoE" [P2]; buffers smooth jitter but add latency, "This technique introduces a trade-off:" [P2].
  - Gap: buffer research targets traditional media and interactive audio/video [P3]; "systematic investigations into tailored playout buffer policies are scarce" [P8].
  - This paper: simulation "with over 300 traces from real cloud gaming systems" [P4].
  - Approach: Cushion simulator, two policies (LLR, QM), brute-force settings, earlier QoE models combined by min() [P17]-[P36].
  - Key findings: in low jitter both buffers lower QoE; in high jitter LLR helps while QM adds too much delay [P38]-[P40].
  - Implications: "These insights can help inform system upgrades and network improvements" [P4]; platforms "should carefully tune buffering mechanisms" [P47].
- Design decisions with their stated justification:
  - Four games varying camera and spatial/temporal complexity | genre labels are not enough | "they are insufficient for assessing QoE, which also depends on visual effects" [P12]
  - Standardized mission per game | comparability | "to ensure a consistent basis for evaluating QoE across varied interactive environments" [P12]
  - Lab testbed | control | "to isolate participants and their game systems from uncontrolled variation" [P13]
  - PCs above recommended specs | attribute jitter to the network | "to ensure that any frame jitter or delay resulted solely from network conditions" [P13]
  - Two jitter levels | pilot tested | "determined through pilot tests of various interrupt frequency and magnitude combinations" [P15]
  - Trace-driven simulation | same conditions for every policy | "directly compare a variety of buffering strategies under the exact same network conditions" [P9]
  - LLR and QM | provenance (WebRTC/Stadia vs. videoconferencing) | "adapted from WebRTC used for Google’s Stadia system" [P17]
  - LLR analysis on jitter only | delay alone does not hurt smoothness | "Since consistent delay does not impact video smoothness, we focus on the LLR policy under low and high jitter." [P23]
  - Plot only H = 6 | L matters more | "(since L has a greater impact than H)" [P24]
  - Drop IF from the QoE model | earlier lab finding | "Xu and Claypool [32] found that interrupt frequency (IF) has little correlation with QoE in cloud gaming" [P30]
  - Combine the two models with min() | worst factor dominates | "This approach reflects the worst-case impact principle" [P36]
- User study (only the source of the traces; described briefly in the numbered method list):
  - IVs: game (BTD6, Hollow Knight, Hades, CS:GO); frame jitter (low, high; Table I also lists a LAN baseline: frequency 0/0.5/3.5 per s, magnitude 0/20/150 ms/s, delay 1/30/100 ms). Simulation IVs: policy (none, LLR, QM); LLR L and H from 1 to 6; QM thresholds 60, 120, 600, 900, 1800, 3600 with decay factor 2.
  - DVs: IF (frame gaps per second), IM (extra delay, ms/s), playback delay (ms); modeled QoE on 1-5 (QIM, Qd, Qfinal). No questionnaire is described, though "subjective QoE ratings" are mentioned once [P17] and never reported.
  - Design: within-subjects; "The order of games and frame jitter conditions was randomly shuffled for each participant" [P16]; all rounds of one game before the next.
  - N participants: never reported (only "over 300 traces" [P4]). Recruitment: university mailing lists and game-centric groups; IRB approved. Compensation: "$10 and were eligible for class credit, as appropriate" [P16]. Session: 50-second rounds, hour-long session. Practice: "practice sessions" [P16]. Exclusions: none reported.
  - Hardware: Moonlight/Sunshine at 60 f/s and 1080p; Windows 10 PCs (i7 eight-core @ 2.0 GHz, 64 GB RAM, 60 Hz 1920x1080 monitor); Raspberry Pi 4 netem router; Presentmon frame logging; about 1 ms LAN ping.
- Analysis actually performed, in presentation order: (1) definitions of frametime jitter, IF and IM [P22]; (2) LLR table of IF/IM/delay for every L-H pair under low and high jitter (Table II), then line plots for H = 6 (Fig. 3); (3) QM table by threshold (Table III), then line plots (Fig. 4); (4) head-to-head comparison of defaults in prose with numbers [P27]-[P29]; (5) QoE equations (1)-(3) [P30]-[P36]; (6) heatmaps of no buffer vs. default vs. optimal (Fig. 5) [P37]-[P39]; (7) "In summary" verdict [P40]. Descriptives only: no tests, no SD/CI, no error bars.
- How claims are scoped, generalized and hedged: the abstract hedges ("may need to be adjusted", "may suffice", "showing potential benefits"); results carry participle tails ("indicating", "suggesting") and graded adverbs ("slightly", "marginally"). The verdict is not hedged: "LLR is the more effective choice for maintaining good QoE for cloud gaming in jittery network environments." [P40]. The conclusion stretches to game genre, which was never analyzed ("even based on game genre" [P47]). Limitations cover model simplicity, two policies and missing key frames, not N or trace selection.

## 2. Section-by-section move map

### 0 Abstract (extracted as "Front"; first words cut off) - context, gap, approach, finding
[P1] Abstract: low-delay need -> "While ... has long been used" contrast -> gap "under-researched" -> "In particular" models differ -> "This paper investigates ... by employing ..." -> "By integrating established QoE models, our study quantifies ..." -> "Our results reveal ..." | template: "While {technique} has long been used in {old domain} to {purpose}, {technique} for {new domain} are under-researched. This paper investigates {topic} by employing {method}. Our results reveal that {outcome} is highly dependent on {moderator}, with {A} showing {benefit} in {condition}, while {B} may suffice under {condition}."

### I Introduction - motivate trade-off, gap, this paper, roadmap
[P2] Context + problem + remedy + trade-off: defines cloud gaming, lists impairments, introduces buffers, states the trade-off with paired dash asides | template: "{System} {does X}, offering {benefit}. However, {impairments} can cause {symptoms}, degrading QoE. To counteract this, {mechanism} {action}. This technique introduces a trade-off: while {benefit} – {aside} – {cost} – {aside}."
[P3] Prior work + gap: old media vs. interactive A/V, then "However, cloud gaming has distinct QoE requirements" | template: "Previous research on {topic} has primarily focused on {domain A} (e.g., {ex}) and {domain B} (e.g., {ex}). Studies in {A} have shown {finding} [n]–[m], while research on {B} has highlighted {finding}. However, {new domain} has distinct QoE requirements, indicating a need for {investigation}."
[P4] This paper + approach + findings + implications | template: "In this paper, we explore how {IV} affect {DV} by analyzing {measures} using {method}. We simulated {scenarios} with over {N} {traces} – {aside} – to {goal}. Using {models}, we compare {trade-offs}, finding that {result}. These insights can help inform {X} and also guide {Y}."
[P5] Roadmap: one sentence, colon then semicolon-separated clauses | template: "The remainder of this paper is organized as follows: Section II reviews {…}; Section III outlines {…}; Section IV presents {…}; Section V discusses {…}; and Section VI summarizes our conclusions."

### II-A Jitter and Video Streaming (section II heading lost in extraction) - prior jitter-QoE findings, limit for games
[P6] Topic claim -> named-author examples in past tense -> "However, ... may not fully apply to gaming" | template: "Prior research shows that {X} degrades QoE by {mechanism}. For example, {A} et al. [n] linked {X} to {Y}, while {B} et al. [m] noted {Z}. {C} et al. [k] further identified {X} as {role}. However, these findings may not fully apply to {domain}, which demands {property}."

### II-B Playout Buffer Policies and Video Streaming - range of buffer strategies
[P7] Mechanism definition -> range of fixed to adaptive strategies with citation cluster -> synthesis | template: "{Mechanism} in {domain} {function} by {means}. Strategies range from {fixed} – which {trade-off} – to {adaptive} that {behavior} [n], [m]–[k]. These studies highlight {balance}, and that {limitation}."

### II-C Playout Buffer Policies in Cloud-based Game Streaming - gap and positioning
[P8] Contrast + need + "scarce" gap | template: "{Traditional mechanism} {does X}, but may not suit {domain} where {constraint}. {Balancing A with B} is needed for {domain}. Although some studies have examined {topic} [n], [m], systematic investigations into {gap} are scarce, underscoring the need for {analysis}."
[P9] Positioning: "In our work, we address this gap" | template: "In our work, we address this gap by employing {tool} which allows us to directly compare {options} under {identical conditions}. Our evaluation uses {metrics} to compare tradeoffs that are specific to {domain}."

### III Methodology - overview, then numbered steps (1)-(6) and (8)
[P10] Overview: purpose infinitive -> traces from a user study (colon gloss) -> "Subsequently" simulator | template: "To investigate the effects of {IV} on {DV}, we took traces gathered from a user study: participants {did X} over {conditions}, all while the system gathered {traces}. Subsequently, these traces were fed into {tool} that provided key metrics – {m1} and {m2} – for {evaluation}."
[P11] List lead-in | template: "The overall methodology is as follows:"
[P12] Step (1) Select games: literature justification -> four games, each "{Game} [n] (Figure 1x) is a {genre}" -> standardized missions + purpose | template: "(1) Select games. While {genres} provide {X}, they are insufficient for {Y}, which also depends on {factors} [n]–[m]. To address these factors, we selected {N} games with {diversity}: {Game} [n] (Figure 1d) is a {description}; ... In each game, participants completed a standardized mission – {list} – to ensure {consistency}."
[P13] Step (2) Setup testbed: lab (passive) -> built system -> stream settings -> over-spec rationale -> hardware in parentheses -> router -> baseline ping | template: "(2) Setup testbed. A laboratory setting was used to {purpose}, depicted in Figure {n}. We built {setup} using {systems} [n], with {A} as {role}. The system streamed at {fps} and {res}. The {client} was a {OS} PC ({CPU}, {RAM}, {NIC}, {monitor}) ..."
[P14] Step (3) Induce frame jitter: passive control + recording tool | template: "(3) Induce {impairment}. {Impairments}, quantified by {m1} and {m2}, were controlled using {tool} [n]. {Files} manipulated {X} to achieve {Y}, while {logger} [n] recorded {Z}."
[P15] Step (4) Select parameters: levels from pilots, table pointer | template: "(4) Select parameters. The study used {k} levels of {IV} – {levels} – determined through pilot tests of {combinations} (see Table I)."
[P16] Step (5) Recruit users and conduct study: IRB -> recruitment -> round and session length -> pay -> consent and practice -> randomized order -> pause/quit | template: "(5) Recruit users and conduct study. The study was approved by our University’s Institute Review Board (IRB), and volunteers were recruited via {channels}. Each {T}-second round contributed to an {T}-long session per participant, who received ${X} ..."
[P17] Step (6) playout buffer simulation: traces -> named simulator -> two policies with provenance | template: "(6) {Step}. After each {session}, {traces} captured by {logger} were converted into input files for our {tool}, {Name}, which {function}. We simulated {k} policies: {A} [n] – {provenance} – and {B} [m], {description}."
[P18] Policy A (LLR) parameters, modes, tested range | template: "For {policy}, {tool} uses a {method} with {k} parameters: {p1} ({sym}) to {role}, {p2} ({sym}) {role}, and {p3} ({sym}). ... We tested {sym} and {sym} values from {a} to {b}."
[P19] Policy B (QM) mechanism, decay, counters, tested thresholds | template: "The {policy} employs a “{name}” mechanism where {behavior}. Each {element} has {threshold} that {behavior}. We tested thresholds of {v1}, {v2}, ..., and {vn}."
[P20] Step (8) Analyze data (step 7 missing): metrics as inputs to earlier QoE models | template: "(8) Analyze data. Our data analysis focuses on using {metrics} derived from {source} – {m1}, {m2}, and {m3} – as inputs to previously-derived QoE models."

### IV Analysis - section roadmap
[P21] Roadmap with subsection cross-references in parentheses | template: "This section examines {topic A} (Section IV-A), followed by a comparison of {topic B} across {conditions} (Section IV-B)."

### IV-A Jitter and Delay - definitions, per-policy table then figure, numbered trends, head-to-head
[P22] Definitions: frametime jitter with worked example, IF and IM | template: "{Measure}, which causes {effect} (e.g., {worked example with numbers}), is used as an indicator of {quality} in {domain} [n]. {Measure A} ({abbr}) is {definition}, and {measure B} ({abbr}) is {definition}."
[P23] Run-in heading "1) LLR Performance ...:" -> "Since" justification -> Table II intro -> default -> trend lead-in | template: "1) {Policy} Performance Across {Settings}: Since {X}, we focus on {policy} under {conditions}. Table {N} shows how varying {p1} and {p2} affects {m1}, {m2}, and {m3}. The default {policy} configuration uses {values}. From the table, we observe the following key trends:"
[P24] Inline numbered trends 1)-3) -> Figure 3 as re-plot -> low- then high-jitter reading | template: "1) Increasing {p} significantly reduces {m} – especially in {condition} – by {mechanism}, although this comes at the cost of {cost}. 2) ... 3) ..., highlighting a trade-off between {A} and {B}. Figure {n} shows the same data as Table {N} in graph form, focusing on {subset}. Under {condition}, ..."
[P25] Run-in "2) Queue Monitoring Performance ...:" -> Table III intro -> parameter recap -> bold default row | template: "Table {N} shows the {policy} evaluation. {Policy} dynamically adjusts {X} based on {k} parameters: {p1} ({gloss}) and {p2} ({gloss}). The table details {effects} under {conditions}, with the default configuration indicated by the bold row (setting {v})."
[P26] Numbered trends -> "For example" with numbers -> Figure 4 re-plot -> "Under low jitter ... In contrast, under high jitter" | template: "From the table, we observe the following key trends: 1) Raising {p} {effect}, but it also {cost}. ... For example, increasing {p} from {a} to {b} raises {m} from {x} ms to {y} ms, indicating that {implication}. Figure {n} shows the same data as Table {N} ..."
[P27] Run-in "3) Comparison of LLR and QM Policies:" lead sentence | template: "The simulation results for both {A} and {B} reveal key differences in how each {strategy} affects {m1}, {m2} and {m3} under {conditions}."
[P28] Numbered comparison 1) with inline "=" values -> "Conversely" (paragraph split by extraction) | template: "1) In {condition}, {A} slightly outperforms {B} by achieving {m1} = {x} and {m2} = {y} ms versus {B}’s {m1} = {x'} and {m2} = {y'} ms, indicating {reading}. Conversely, under {condition 2}, ..."
[P29] Comparisons 2)-3): delay numbers in parentheses -> "This suggests" -> if-then decision rules per condition | template: "Under {condition}, {B} achieves a significantly lower {m} ({x} ms) compared to {A} ({y} ms), making it {benefit}. ... If the primary concern is {goal}, {A} is the better choice. However, if {goal 2} is the priority, {B} performs much better."

### IV-B QoE-based Results - QoE models, min rule, heatmaps, default vs. optimal, verdict
[P30] Limitation of previous analysis -> earlier lab finding justifies dropping IF -> adopt model, colon to equation | template: "Previous analysis compares {X} but does not quantify their impact on QoE. {Author} and Claypool [n] found that {m} has little correlation with QoE in {domain}, so our evaluation focuses on {m2}. We adopt their {model} ({sym}) for {m2}:"
[P31] Equation gloss | template: "where {sym} represents the QoE value (ranging from {a} to {b}) based on {m} (in {unit})."
[P32] Second model provenance (earlier lab user study), colon to equation | template: "For the {X} model ({sym}), {Author} and Claypool [n] proposed a similar {model} based on a controlled user study where {design}. The model is given by:"
[P33] Equation gloss, same frame as [P31] | template: "where {sym} represents the QoE value (ranging from {a} to {b}) based on {m} (in {unit})."
[P34] Combination rule lead-in | template: "To compute the final QoE ({sym}) for each {configuration}, we take the minimum value between {A} and {B}:"
[P35] Display equation numbered (3) | template: "{Qfinal} = min({QA}, {QB}) (3)"
[P36] Justify rule, then worked "If ... and vice versa" | template: "This approach reflects the {principle}, meaning that {explanation}. If {A} is high but {B} is low, QoE will be constrained by {A}, and vice versa."
[P37] Heatmap reading (starts in text extracted with captions: "Figure 5 uses heatmaps to depict the results."): axes, colors, panels | template: "Figure {n} uses heatmaps to depict the results. The x-axis represents {m1}, and the y-axis shows {m2}. Each square indicates {cell}, with a {color} gradient where {c1} signifies {high} and {c2} {low}. Each large section corresponds to {grouping}:"
[P38] Numbered panel definitions 1)-3) -> low-jitter result with numbers -> high-jitter result | template: "1) {Panel}: {definition}. 2) ... In {condition}, both {policies} reduce QoE compared to {baseline} – dropping from {x} ({level}) and {y} ({level}) – indicating that {interpretation}. In {condition 2}, {A} consistently improves QoE ..., whereas {B} ..."
[P39] Default vs. optimal comparison with "In contrast" and closing hedge | template: "When comparing {A} and {B} settings, {effectiveness} differs between {X} and {Y}. {X} generally {problem}, making {setting} optimal for {goal}. In contrast, {Y}’s {setting} offers a balanced trade-off ..., though further fine-tuning could improve {Z}."
[P40] Verdict: "In summary" -> "In contrast" -> cause ("This difference stems from") -> "As a result" | template: "In summary, {A} generally enhances QoE for {domain} in {condition} by {mechanism}. In contrast, {B}, designed for {origin}, tends to {problem}. This difference stems from their intended applications; ... As a result, {A} is the more effective choice for {goal}."

### V Limitations and Future Work - three limitation-plus-remedy paragraphs
[P41] Limitation 1 (min model) -> "While this captures ..., it overlooks ..." -> "Future work should" | template: "One limitation of our study is {X} used in analysis, which {simplification}. While this captures {benefit}, it overlooks {missed effects}. Future work should develop {better model} that considers {factors}."
[P42] Limitation 2 (only two policies) -> "Future work could" | template: "Another limitation is that {tool} currently supports only {k} {items} – {A} and {B} – even though other {items}, such as {C} [n], offer {trade-offs}. Future work could expand {tool} to include {more}, enabling {benefit}."
[P43] Limitation 3 (no key frames) -> consequence hedge -> "Future work should" | template: "{Tool} currently lacks {feature}, which is crucial for {purpose}. Without {feature}, {output} may not accurately reflect {reality}, potentially affecting {accuracy}. Future work should add {feature} to improve {realism}."

### VI Conclusions - restate, findings by condition, settings, recommendation and future research
[P44] Restate context + gap + "This study examines" | template: "{Domain} presents unique challenges compared to {baseline} due to {cause}. While {technique} are commonly used in {domain A} to {purpose}, their role in {domain B} is less understood. This study examines how {IV} affect {DV} under {conditions} by {method}."
[P45] Findings by condition | template: "Our results reveal that {IV} significantly affect {DV}, with their impact depending on {moderator}. In {condition A}, both {A} and {B} tend to {effect} due to {cause}. However, in {condition B}, {effect}. The {A} policy, designed specifically for {domain}, strikes a better balance ..."
[P46] Default vs. optimal settings | template: "When comparing default and optimal {settings}, {B}’s {setting} performs best in most scenarios as it {reason}, while {A}’s default setting of {v} provides {balance}. However, for {extreme case}, optimized {A} settings outperform its default configuration, demonstrating {potential}."
[P47] Big picture -> "Our findings suggest that ... should" -> "Future research could further explore" | template: "Overall, {IV} play a crucial role in {DV}, influencing {aspect}. Our findings suggest that {stakeholders} should carefully {action} based on {factor}. Future research could further explore {direction}, leading to {benefit}."

## 3. Signature phrasing (verbatim, each <= 25 words)

**Section openers**
- "Cloud-based game streaming (cloud gaming) renders games on powerful remote servers and streams them to low-end devices" [P2]
- "Prior research shows that packet-level delay jitter degrades QoE by disrupting video transmission and causing frame jitter." [P6]
- "Playout buffers in video streaming smooth packet arrival variations and reduce playback interruptions by temporarily storing frames." [P7]
- "To investigate the effects of playout buffer policies on cloud game QoE, we took traces gathered from a user study" [P10]
- "This section examines the impact of playout buffer policies on jitter and delay (Section IV-A), followed by a comparison" [P21]
- "Previous analysis compares interrupts and delay but does not quantify their impact on QoE." [P30]
- "One limitation of our study is the simplified QoE model used in analysis" [P41]
- "Cloud-based game streaming presents unique challenges compared to traditional gaming due to network-induced frame jitter and delay." [P44]

**Paragraph openers**
- "Previous research on playout buffers has primarily focused on traditional media (e.g., video-on-demand streaming)" [P3]
- "In this paper, we explore how playout buffer policies affect cloud gaming QoE" [P4]
- "The remainder of this paper is organized as follows:" [P5]
- "In our work, we address this gap by employing a trace-driven playout buffer simulator" [P9]
- "The overall methodology is as follows:" [P11]
- "(1) Select games." [P12] / "(2) Setup testbed." [P13] / "(5) Recruit users and conduct study." [P16]
- "1) LLR Performance Across Different Buffer Settings:" [P23]
- "When comparing default and optimal settings, buffering effectiveness differs between QM and LLR." [P39]
- "Another limitation is that Cushion currently supports only two policies" [P42]
- "Overall, playout buffer policies play a crucial role in cloud gaming QoE" [P47]

**Transitions**
- "However, network congestion, variable delays, and fluctuating bandwidth can cause delayed responses and frame stuttering, degrading QoE." [P2]
- "To counteract this, client-side playout buffers are used to smooth out network-induced jitter" [P2]
- "This technique introduces a trade-off:" [P2]
- "Subsequently, these traces were fed into our playout buffer simulator" [P10]
- "Conversely, under high jitter, QM achieves marginally better performance" [P28]
- "In contrast, under high jitter, higher thresholds markedly reduce interruptions but cause rapid increases in delay" [P26]
- "This difference stems from their intended applications;" [P40]
- "As a result, LLR is the more effective choice for maintaining good QoE for cloud gaming in jittery network environments." [P40]

**Introducing figures/tables**
- "Table II shows how varying the Low Water Mark (L) and High Water Mark (H) affects IF, IM, and playback delay." [P23]
- "From the table, we observe the following key trends:" [P23]
- "Figure 3 shows the same data as Table II in graph form, focusing on H = 6 values" [P24]
- "Table III shows the Queue Monitoring (QM) buffer policy evaluation." [P25]
- "with the default configuration indicated by the bold row (setting 600)." [P25]
- "Figure 4 shows the same data as Table III with y-axes scaled separately for low and high jitter." [P26]
- "Figure 5 uses heatmaps to depict the results." [Fig. 5 paragraph, extracted with captions]
- "with a blue-red gradient where blue signifies higher QoE and red lower QoE." [P37]
- "A laboratory setting was used to isolate participants and their game systems from uncontrolled variation, depicted in Figure 2." [P13]

**Reporting results and numbers**
- "Increasing the Low Water Mark (L) significantly reduces IF and IM – especially in high jitter –" [P24]
- "Under low jitter, IF and IM are naturally low, so changes in L yields only minor improvements without much extra delay." [P24]
- "For example, increasing the threshold from 60 to 3600 raises the delay from 44.6 ms to 73.0 ms" [P26]
- "LLR slightly outperforms QM by achieving IF = 0.23 and IM = 17.3 ms versus QM’s IF = 0.26 and IM = 18.1 ms" [P28]
- "Under low jitter, QM achieves a significantly lower delay (21.1 ms) compared to LLR (29.4 ms)" [P29]
- "dropping from 3.88 (low delay) and 3.53 (high delay)" [P38]
- "If the primary concern is minimizing interruptions, LLR is the better choice." [P29]

**Statistical reporting** (no inferential statistics; definition and model sentences stand in)
- "Interrupt frequency (IF) is the number of frame gaps per second, and interruption magnitude (IM) is the total extra delay per second." [P22]
- "where QIM represents the QoE value (ranging from 1 to 5) based on IM (in ms/s)." [P31]
- "To compute the final QoE (Qfinal) for each buffering configuration, we take the minimum value between QIM and Qd:" [P34]
- "This approach reflects the worst-case impact principle, meaning that the most limiting factor between interrupt magnitude and delay determines the user’s perceived QoE." [P36]

**Describing the game/system**
- "Hollow Knight [22] (Figure 1c) is a 2D side-scrolling platformer" [P12]
- "Hades [23] (Figure 1b) is a rogue-like fighting game with an isometric view" [P12]
- "with Sunshine as the host and encoder, and Moonlight as the decoding client." [P13]
- "For LLR, Cushion uses a watermark-based method with three parameters:" [P18]
- "The QM policy employs a “clawback” mechanism where late frames build up the buffer until persistent excess triggers aggressive discarding." [P19]

**Describing procedure/participants/hardware**
- "The system streamed at 60 f/s and 1080p, with controlled network conditions to study their impact on performance." [P13]
- "The cloud-game client was a Windows 10 PC (Intel i7 eight-core @ 2.0 GHz, 64 GB RAM, Gb/s Ethernet" [P13]
- "With both systems on the same LAN, baseline ping round-trip times were consistently around 1 ms." [P13]
- "The study was approved by our University’s Institute Review Board (IRB), and volunteers were recruited via university mailing lists and game-centric groups." [P16]
- "Each 50-second round contributed to an hour-long session per participant, who received $10 and were eligible for class credit, as appropriate." [P16]
- "Participants could pause between rounds as needed and were free to quit at any time." [P16]

**Citing prior work**
- "For example, Orosz et al. [8] linked QoS metrics such as jitter, packet loss, and reordering to Mean Opinion Score (MOS)" [P6]
- "Rao et al. [10] further identified delay jitter as a key factor in quality degradation." [P6]
- "Although some studies have examined network impairments in cloud gaming [15], [16], systematic investigations into tailored playout buffer policies are scarce" [P8]
- "Xu and Claypool [32] found that interrupt frequency (IF) has little correlation with QoE in cloud gaming" [P30]
- "Liu and Claypool [33] proposed a similar linear model based on a controlled user study" [P32]

**Hedging/limiting**
- "suggesting algorithms that have been widely used and proposed may need to be adjusted for cloud gaming." [P1]
- "However, these findings may not fully apply to gaming, which demands higher interactivity and real-time responsiveness." [P6]
- "suggesting that QM handles severe jitter slightly more effectively." [P29]
- "though further fine-tuning could improve performance under specific jitter and delay scenarios." [P39]

**Limitations**
- "While this captures the dominant factor, it overlooks possible confounding effects when both jitter and delay are high" [P41]
- "Cushion currently lacks key frame support, which is crucial for handling frame drops and resynchronization in real-world scenarios." [P43]
- "Without key frames, simulated buffering may not accurately reflect actual behavior, potentially affecting result accuracy." [P43]

**Future work**
- "Future work should develop a more comprehensive model with weighted, nonlinear interactions between delay and jitter" [P41]
- "Future work could expand Cushion to include additional buffer policies, enabling a broader evaluation of strategies" [P42]
- "Future work should add key frame handling to improve simulation realism" [P43]

**Conclusion closers**
- "Our findings suggest that cloud gaming platforms should carefully tune buffering mechanisms based on network conditions and even based on game genre" [P47]
- "Future research could further explore adaptive buffering strategies that dynamically adjust settings based on real-time network variations and game type" [P47]
- "demonstrating the potential for adaptive buffering strategies." [P46]

**Abstract sentences**
- "algorithms for playout buffering for cloud game streams are under-researched." [P1]
- "This paper investigates playout buffer policies on cloud gaming QoE by employing a trace-driven simulation framework" [P1]
- "By integrating established QoE models, our study quantifies how these technical parameters affect perceived gaming quality." [P1]
- "Our results reveal that the effectiveness of a buffer policy is highly dependent on the network conditions" [P1]

## 4. Figures and tables
- Fig. 1 | III (step 1) | grid of four game screenshots, panels (a)-(d) (crop not opened) | CS:GO, Hades, Hollow Knight, BTD6 | 12-word noun phrase, final period: "Screenshots of games selected for the four user studies (S1 to S4)." (says four studies; the text describes one) | inline parenthetical per game: "Hollow Knight [22] (Figure 1c)" | page 2, same page as first reference.
- Fig. 2 | III (step 2) | testbed diagram (crop not opened) | client, Pi router, server | 4-word fragment, final period: "Testbed for user study." | "depicted in Figure 2" [P13] | page 2, same page.
- Table I | III (step 4) | 3-row x 4-column table, horizontal rules only | rows "frequency (/s)", "magnitude (ms/s)", "delay (ms)"; columns LAN, Low, High; units in row labels | 4-word fragment, final period: "Target frametime jitter conditions." | "(see Table I)" [P15]; Fig. 5 caption also points to it | page 2.
- Table II | IV-A | 21-row grid table with full vertical and horizontal rules | LLR Settings (Low, High) x Low Jitter (IF, IM, Delay) and High Jitter (IF, IM, Delay); default row "1 3" in bold; IF to 3 decimals (0.283), IM and delay to 1 decimal (18.8, 17.6) | 4-word fragment, final period: "LLR policy simulation results." | "Table II shows how varying the Low Water Mark (L) and High Water Mark (H) affects IF, IM, and playback delay." | floats to the top of a page-3 column above methodology text, i.e., before its first reference [P23].
- Fig. 3 | IV-A | 3x2 grid of line plots with point markers | x = Low Water Mark (L) 1-6; y = "IF (Interrupts/s)", "IM (ms/s)", "Delay (ms)"; one color per metric (blue, red, green); panel titles "(a) Low Jitter - IF" to "(f) High Jitter - Delay"; separate y-scales | fragment with colon, final period: "LLR buffer policy results: fixed high water marker (H=6), low water mark in range 1-6." | "Figure 3 shows the same data as Table II in graph form" [P24] | page 3, next to Table II.
- Table III | IV-A | threshold rows x low/high jitter IF, IM, delay (crop not opened); default row 600 in bold | 4-word fragment, final period: "QM policy simulation results." | "Table III shows the Queue Monitoring (QM) buffer policy evaluation." [P25] | page 4.
- Fig. 4 | IV-A | line-plot grid like Fig. 3, by threshold (crop not opened) | same caption as Table III: "QM policy simulation results." | "Figure 4 shows the same data as Table III with y-axes scaled separately for low and high jitter." [P26] | page 4.
- Fig. 5 | IV-B | full-width grid of 2x2 heatmaps: rows LLR and "Queue Monitoring (QM)", columns "(a) Without Buffer", "(b) Default (1_3)" or "(600,2)", "(c) Optimal Settings" | x = "IM (ms/s)" low/high, y = "Delay(ms)" low/high; cell prints QoE to 2 decimals plus the optimal setting in parentheses, e.g., "(1_1)", "(60)"; diverging blue-red colorbar about 3.3-3.8 | long caption: title sentence + "(a) Without a buffer, (b) ..., (c) ..." + "For IM low and high, delay low and high, refer to Table I" (no final period) | "Figure 5 uses heatmaps to depict the results." then axes, colors, panels [P37] | page 5, full-width float after the text that reads it.

## 5. Numbers, units and statistics conventions
- Spaced units: "60 Hz with a frametime of 16.7 ms" [P22]; "Intel i7 eight-core @ 2.0 GHz, 64 GB RAM" [P13]; "around 1 ms" [P13]. Frame rate as "60 f/s and 1080p" [P13], never "fps".
- Hyphenated durations and other forms: "Each 50-second round", "an hour-long session", "$10" [P16]; "1920x1080 LED monitor at 60 Hz" [P13]; "Gb/s Ethernet" [P13].
- Inline metric values with spaced equals: "IF = 0.23 and IM = 17.3 ms" [P28]. IF has 2 decimals in prose but 3 in Table II (0.283); IM is written with "ms" in prose although defined "(in ms/s)" [P31].
- Value in parentheses after the noun: "a significantly lower delay (21.1 ms) compared to LLR (29.4 ms)" [P29]; "LLR maintains a lower delay (43.8 ms) than QM (73.0 ms)" [P29].
- From-to: "raises the delay from 44.6 ms to 73.0 ms" [P26]; ranges "values from 1 to 6" [P18], "(ranging from 1 to 5)" [P31], "beyond 60-120" [P26].
- Number lists: "thresholds of 60, 120, 600, 900, 1800, and 3600" [P19] (no thousands comma, Oxford comma).
- QoE values to 2 decimals with the level in parentheses: "dropping from 3.88 (low delay) and 3.53 (high delay)" [P38].
- Setting labels: "LLR (1 3) or QM (600)" and "LLR (1 1, 6 6) or QM ((60), (3600))" [P38]; the figure writes "(1_3)", "(600,2)".
- Symbols: spaced in prose "focusing on H = 6 values" [P24], unspaced in the caption "(H=6)".
- Equations: numbered (1)-(3), introduced with a colon ("The model is given by:" [P32]); "Qfinal = min(QIM, Qd) (3)" [P35].
- Counts: small numbers spelled out ("two levels", "four games", "three parameters"); large in digits ("over 300 traces" [P4]).
- Means, SDs, CIs, test statistics, p-values, effect sizes: none anywhere.
- "Significant" without tests: "significantly reduces IF and IM" [P24]; "QM significantly reduces delay" [P29]; "buffering strategies significantly affect QoE" [P45]. Other grading words: "slightly", "marginally", "notably", "markedly", "much better".
- Acronyms expanded again in later sections: "Queue Monitoring (QM)" in [P17], [P25], [P27], [P44].

## 6. Notable absences (things this paper never does)
- No participant count, demographics, gaming experience or exclusions; the only size is "over 300 traces" [P4].
- No inferential statistics, p-values, SDs, CIs, error bars or effect sizes.
- No numbered RQs, hypotheses or contribution list.
- No separate Discussion section; interpretation sits in IV-B and the Conclusions.
- No questionnaire items or rating scales; the "subjective QoE ratings" [P17] are never reported.
- No figures in the Introduction or Related Work; no teaser figure.
- No participant quotes or qualitative data.
- No "we" in the Abstract, Limitations or Conclusions ("our study", "This study", "Our findings" instead).
- No "Our future work is to ..." sentence.
- No check of simulated QoE against real ratings; no account of how the 300 traces were chosen.
- Slips not to imitate: step (7) missing, the list jumps from (6) to (8) [P20]; "(6) playout buffer simulation" in lower case [P17]; "Section IV presents analysis ... and discuss" [P5]; "highjitter" and "changes in L yields" [P24]; "simulator" [P10] vs. "emulator" [P17]; Fig. 5 shows "(1800)" where the text says "(3600)" [P38]; the Fig. 1 caption says "four user studies".

## 7. The 12 most specific rules an imitator must follow
1. Methodology = one overview paragraph ("To investigate the effects of {IV} on {DV}, we took ...") + "The overall methodology is as follows:" + numbered steps "(1) Select games." "(2) Setup testbed." "(3) Induce frame jitter.", each opening with a 2-5-word imperative label ending in a period.
2. Open the results section with a one-sentence roadmap that cites subsections in parentheses ("(Section IV-A)"), and use run-in numbered subheadings that end with a colon ("1) LLR Performance Across Different Buffer Settings:").
3. Show each result block as a table first, then "Figure N shows the same data as Table N ..."; bold the default configuration row and say so; captions are 3-5-word noun phrases with a final period ("LLR policy simulation results.").
4. After "From the table, we observe the following key trends:" give inline numbered findings "1) ... 2) ... 3) ..." inside one paragraph, then read the figure condition by condition: "Under low jitter, ..." then "In contrast, under high jitter, ...", ending with "highlighting/illustrating a trade-off between {A} and {B}".
5. Write numbers inline as "{symbol} = {value} {unit}" with spaces ("IM = 17.3 ms") or as a parenthesized value after the noun ("delay (21.1 ms) compared to LLR (29.4 ms)"); use "f/s", spaced units and hyphenated durations ("50-second round").
6. Use no tests and no M/SD: grade differences with adverbs (slightly, marginally, notably, markedly, significantly) and put a participle reading after each number ("indicating ...", "suggesting that ...", "making it ...").
7. Define every metric in its own sentence before the first table ("Interrupt frequency (IF) is the number of frame gaps per second, and ..."), and expand key acronyms again in later sections.
8. Use spaced en-dash asides (" – e.g., streaming video and VoIP – ") and "(e.g., ...)" parentheticals in long sentences; aim for about one dash aside per long paragraph.
9. Related work: short lettered subsections of about one paragraph; generic claims in present ("Prior research shows"), named authors in past ("Orosz et al. [8] linked"); end with a gap ("However, these findings may not fully apply to gaming" / "... are scarce"), then "In our work, we address this gap by ...".
10. Cite the lab's own earlier models in third person by name ("Xu and Claypool [32] found", "Liu and Claypool [33] proposed"); introduce each equation with a colon and gloss it "where {sym} represents the QoE value (ranging from 1 to 5) based on {m} (in {unit})."
11. Title the section "Limitations and Future Work"; each paragraph = one limitation ("One limitation of our study is ...", "Another limitation is that ...", "{Tool} currently lacks ...") + one "Future work should/could ..." sentence.
12. Keep "we" out of the Abstract and Conclusions ("This paper investigates", "our study quantifies", "Our results reveal", "This study examines"); end the Conclusions with "Overall, ...", "Our findings suggest that {stakeholders} should ...", then "Future research could further explore ...".
