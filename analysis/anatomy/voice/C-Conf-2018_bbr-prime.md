# Voice: BBR' - An Implementation of Bottleneck Bandwidth and Round-trip Time Congestion Control for ns-3 (C-Conf-2018_bbr-prime)
claypool_first | 2018 | Proceedings of the Workshop on ns-3 (WNS3)
## A. Section by section
### Abstract
- Moves in order: problem: TCP underperforms over varied networks. Proposed fix: BBR promises higher throughput, lower delay. Gap: no ns-3 implementation. Contribution: this paper presents BBR'. Design: extends ns-3 like other algorithms. Preliminary validation and evaluation findings.
- Sentence shapes: 6 sentences, all present or present perfect. "The dominant Internet protocol, TCP, ..." opens with a noun phrase; "While BBR has been implemented..." opens with a subordinator; "This paper presents BBR'..." has the paper as actor. Long (30+ words) sentences carry the evaluation claim. No "we". The only numbers are none; results stay qualitative ("significantly lower round-trip times").
- Templates: "{Dominant thing} does not work as well as it could over {conditions}." / "While {X} has been implemented for {A}, unfortunately, there is not yet an implementation for {B}." / "This paper presents {name}, an implementation of {X} for {platform}." / "Preliminary validation shows {name} behaves and performs similarly to {X}."
- Quotes: "This paper presents BBR’, an implementation of BBR for ns-3." [P1]; "Preliminary validation shows BBR’ behaves and performs similarly to BBR" [P1]; "there is not yet an implementation for ns-3" [P1].
### Introduction
- Moves in order: background (P2): TCP history and why loss-as-congestion fails. Fix (P3): BBR explained in plain mechanism. Gap (P4): BBR not vetted over 4G LTE. Gap (P5): no ns-3 implementation. Contribution (P6): design, implementation, evaluation of BBR'. Findings preview (P7). Roadmap (P8).
- Sentence shapes: "As such, TCP was intentionally..."; "In addition, traditional TCP determines..."; "Fortunately, TCP has proven adaptable..."; "Despite a promising start, BBR has..."; "Unfortunately, there is not yet..."; "Compared to loss-based congestion control algorithms..." Present and present perfect; the cited objects (TCP, BBR) act, "we" is absent and "our" appears once ("our design, implementation and evaluation"). Sentences 25-45 words, with e.g. lists in parentheses. Citations as bracketed numbers, 2 to 3 per paragraph.
- Templates: "{X} has not been thoroughly vetted through the many {scenarios} facing {Y}." / "Unfortunately, there is not yet {an implementation} for {platform}, meaning {consequence}." / "{Name} seeks to {goal} by {mechanism}." / "Validation shows {name} behaves as does {X} under {conditions}."
- Quotes: "Despite a promising start, BBR has not been thoroughly vetted through the many network scenarios facing TCP connections in today’s networks." [P4]; "BBR seeks to keep router queues at the bottleneck link empty by sending at exactly the bottleneck link rate limit." [P3]; "Fortunately, TCP has proven adaptable to emerging networks" [P2]; roadmap, see Conclusion row of the table in D.
### Related work
- Absent as a section. Related systems (NewReno, CUBIC, Westwood, Vegas, Cardwell et al.) appear only inline as comparison targets. Cited authors are named in present or past tense ("Cardwell et al. published results depicting...").
### Background (Section 2, BBR)
- Moves in order: BBR goal and BDP (P9). How Rmin and Bmax are computed (P10-P12). Pacing and cwnd (P13). Per-ACK updates (P14). Four phases, numbered (1)-(5) (P15-P21).
- Sentence shapes: "BBR [4] attempts to run..."; "To compute the BDP, BBR determines..."; "To determine Rmin, BBR keeps..."; "Every time BBR receives a packet acknowledgment, it estimates..."; "If Bmax increases prior to this phase, ...". Present tense, active, the protocol is the subject. Purpose infinitives open many sentences. Formulas inline. Short one-sentence paragraphs.
- Templates: "To {compute X}, {system} {does Y} for the past {N units}." / "{X} is then selected as the {smallest} value in this window." / "When {condition}, it enters the {STATE} state to {purpose}." / "For example, when {parameter}, {system} {does Z}."
- Quotes: "To determine Rmin, BBR keeps a window of round-trip time estimates for the past 10 seconds." [P11]; "BBR’s state transition diagram is shown in Figure 1." [P15]; "For example, when the gain is 1.25, BBR deliberately sends 25% more packets than the BDP for one round-trip time." [P19].
### Methodology or system (Section 3, BBR')
- Moves in order: system overview with control-flow figure (P22). Numbered call sequence (P23-P27). Code placement among other TCP versions (P28). Pointer to report and repository (P29). Scope of ns-3 changes, "about 75 new lines" (P30). Each change explained (P31-P40), with listings.
- Sentence shapes: "BBR’ (pronounced BBR-prime) is an implementation..."; "Figure 2 depicts the control flow..."; "In terms of code, BBR’ resides..."; "The interested reader (and developer) is encouraged..."; "While BBR’ was designed to avoid modifications..."; "An unrelated change is needed...". Present tense, mostly passive for code changes ("is extended", "is stored"), code names in running prose. Circled step numbers inside sentences. Quote marks for informal coinages ("hijacking", "real").
- Templates: "{Name} resides at the same software layer as other {X}, such as {A}, {B}, and {C}." / "While {name} was designed to avoid {Y} as much as possible, some slight modifications are required." / "{Class} is extended with {thing} that is called at {place}." / "The interested reader is encouraged to read {report} for significantly more details."
- Quotes: "In total, the changes to support BBR’ require about 75 new lines of code to 3 different files." [P30]; "packet pacing ... is implemented by “hijacking” the normal TCP send" [P35]; "BBR’ (pronounced BBR-prime) is an implementation of BBR for ns-3." [P22].
### Validation (Section 4, 4.1-4.5)
- Moves in order: plan of three comparison scenarios (P41-P42). Basic bottleneck setup and state timeline (P43-P46). Figure 3 top: RTT read (P47-P48). Figure 3 bottom: BW read (P49). Published-result comparisons for steady state, increase, decrease (P50-P55). Summary with confidence and scope caveat (P56).
- Sentence shapes: "To validate BBR’, key protocol statistics are observed..."; "A bulk-download over BBR’ was run over..."; "As expected, given the relatively short round-time..."; "In Figure 3-top, the round-trip time..."; "Generally, the performance results for BBR and BBR’ look quite similar"; "From the graphs, BBR and BBR’ generally behave the same". Passive for procedure ("was run", "were analyzed"), active present for reading graphs. Agent is the protocol or the graph; no "we".
- Templates: "{Figure} shows {their graph} on the left, with a graph for an equivalent {name} flow on the right." / "From the graphs, {A} and {B} generally behave the same, {doing X}." / "As expected, given {reason}, {system} spends little time in {state}." / "Generally, the results look quite similar. More specifically, both {share structure}."
- Quotes: "As expected, given the relatively short round-time and modest bottleneck bandwidth" [P46]; "Generally, the performance results for BBR and BBR’ look quite similar" [P51]; "giving some confidence in the implementation" [P56].
### Results or analysis (Section 5, Evaluation)
- Moves in order: scope sentence (P57). Wired scenario rationale (P59). Topology and variables (P60). Run procedure, CUBIC source (P62). Throughput graph (P63). Queue graph, "However, a major difference" (P64). RTT graph with number (P65). LTE topology (P66). 5 km case (P67-P69). Versus-distance sweep (P70-P74), ending with link to real-life LTE results.
- Sentence shapes: "This section evaluates BBR’ (v1.7) compared with..."; "The intent is to represent the canonical..."; "The left graph shows the throughput, with both..."; "However, a major difference can be observed..."; "For throughput, both CUBIC and BBR’ perform..."; "Moreover, CUBIC’s round-trip time increases...". Present tense for graph reading, passive for setup. Explanations follow with "due to", "since", "as".
- Templates: "The {left} graph shows {metric}, with both {A} and {B} {doing X}." / "However, a major difference can be observed in the {middle} graph which shows {metric}." / "{A}, by {doing X}, has a {metric} that is consistently about {N unit} higher than that of {B}." / "{Result} is due to {mechanism}."
- Quotes: "The left graph shows the throughput, with both CUBIC and BBR’ quickly reaching and maintaining the maximum capacity of nearly 20 Mb/s." [P63]; "BBR’, on the other hand, after initially saturating the queue, drains the queue to nearly 0" [P64]; "For the round-trip time graph, however, there are marked differences" [P74].
### Discussion
- Absent as a section. Interpretation is folded into results through causal clauses ("This slightly lower CUBIC throughput is due to BBR’ more quickly ramping up", P68) and the closing link to real-life experiments (P74).
### Limitations
- Absent as a section. Scope caveats sit inline: "While the validation has only been undertaken for the steady-state behavior in the PROBE_BW state" [P56]; "Unfortunately, the corresponding eNodeB queue occupancy is not readily available" [P67]; "Preliminary" in abstract and conclusion.
### Conclusion and future work
- Moves in order: Conclusion P75 restates the problem (TCP, CUBIC, BBR promise, unvetted). P76 restates the contribution, integration and findings. Future work (Section 7): opening sentence (P77), then five short paragraphs, each one extension (P78-P82).
- Sentence shapes: "The evolution of networks demands..."; "Unfortunately, the predominant congestion control algorithm..."; "This paper presents BBR’, an implementation..."; "Preliminary validation of BBR’ shows..."; "While a promising start, there are several areas..."; "Future work also includes...". Present tense; the paper or BBR' is subject; future work uses "could be" passives and modals, no "we".
- Templates: "While a promising start, there are several areas of future work for extending {name} in {platform}." / "{Challenges}, such as {A}, {B}, and {C}, could be built and tested in {name}." / "Future work also includes {name} evaluation over a wider-range of {conditions}." / "Since many {uses} target {X}, the efficiency of {module} could be analyzed and improved, as necessary."
- Quotes: "This paper presents BBR’, an implementation of BBR for ns-3." [P76]; "Future work also includes BBR’ evaluation over a wider-range of network conditions" [P81]; "could be incorporated (and validated and evaluated) into BBR’" [P78].
## B. Results reporting
- Figure introduction: (1) location and what is plotted ("Figure 4 shows their graph on the left, with a graph for an equivalent BBR’ flow on the right", P50); (2) axes or panel roles; (3) overall reading ("look quite similar"); (4) specifics with "More specifically"; (5) mechanism for any difference. Second example: "In Figure 3-top, the round-trip time during BBR’ STARTUP overshoots the bottleneck bandwidth and fills the bottleneck queue" [P47].
- Statistics and number formats (no inferential tests at all): rate "about 11.5 Mb/s" [P68]; mean "The overall mean throughput for CUBIC is 10.8 Mb/s" [P68]; range "vary between 9.4 and 9.6 Mb/s" [P49]; interval notation "STARTUP [0.000, 0.134)" [P46]; fraction "(about 14.5 out of 15 seconds)" [P46]; percent "25% more packets" [P19]; worked arithmetic "(8 × 40 = 320) milliseconds" [P51]; setup tuple "(10 Mb/s, 22 ms RTT, queue size 100 packets)" [P43]; "about 75 new lines of code" [P30].
- Tense, person, hedging: present tense for what graphs show, past passive for runs ("was run", "were analyzed"); no "we", no "our" in results. Hedges are "about", "nearly", "generally", "fairly consistently", "relatively", "quite similar". Before a number: a graph pointer and a framing phrase ("As expected, given..."). After a number: a cause with "due to", "since", "owing to".
- Number load: values live in prose and figures; the state table is the only table. Typical sentence carries 0 to 2 numbers; the evaluation prose is largely qualitative. Densest: "the bandwidth estimates during STARTUP and DRAIN vary between about 0.3 and 9.7 Mb/s and during PROBE-_BW vary between 9.4 and 9.6 Mb/s" [P49] (4 numbers).
## C. Characteristic words
1. "unfortunately" - "Unfortunately, there is not yet an implementation for ns-3" [P5]
2. "however" - "However, a major difference can be observed" [P64]
3. "generally" - "Generally, the performance results ... look quite similar" [P51]
4. "more specifically" - "More specifically, both sets of graphs have the same vertical structures" [P51]
5. "as expected" - "As expected, given the relatively short round-time" [P46]
6. "about" - "about 150 milliseconds total" [P46]
7. "nearly" - "nearly 20 Mb/s" [P63]
8. "the interested reader" - [P29]
9. "in particular" - "In particular, the BBR has yet to be evaluated" [P4]
10. "fairly" / "relatively" - "fairly consistently with an increase in distance" [P74]
11. "on the other hand" - "BBR’, on the other hand, after initially saturating" [P64]
12. "moreover" - "Moreover, CUBIC’s round-trip time increases" [P74]
13. "also like" - "Also like BBR, BBR’ only requires changes to the sender side" [P6]
14. "such as" lists with e.g. - "(e.g., connections, retransmissions, and flow control)" [P6]
15. "due to" - "are due to the gain rate cycling" [P48]
16. "owing to" - "owing to BBR’s ability to keep bottleneck queue occupancy low" [P7]
17. "preliminary" - "Preliminary validation shows" [P1]
18. "promising" / "promises" - "While a promising start" [P77]
19. "in order to" - "in order to re-probe" style; "In order to support controlling the cwnd" [P31]
20. "equivalent" - "an equivalent BBR’ scenario" [P52]
## D. Against the reference profiles
- Paragraph | matches advisor | many one-sentence paragraphs (P9-P12, P24-P27, P73): roughly 20 of 82 paragraph labels
- "we" per 1k words | matches advisor or lower | "we" essentially absent; "our" once [P6, P8]
- Related work tense | matches advisor | present: "Cardwell et al. published..." mixed with present "BBR [4] attempts"
- Own earlier work | matches advisor | third person: "the technical report [7]"
- Hedges per 1k | matches advisor | "about", "nearly", "generally", "relatively" frequent
- Subordinator-initial sentences | matches advisor | "While...", "Since...", "Despite...", "Once...", about 8 of 80 sentences
- Transition-initial sentences | matches advisor | "However,", "Moreover,", "Unfortunately,", "Fortunately,", "In addition,"
- "since" per 1k | matches advisor | "Since the round-trip time is about 40 milliseconds" [P51]; "Since ns-3 does not come" [P62]
- Spaced units | matches advisor | "10 Mb/s", "22 ms RTT" but mostly spelled "milliseconds"
- "ms" vs "milliseconds" | matches advisor | "about 150 milliseconds total" [P46]; "ms" only in parenthesized setup
- Headline N | matches neither | no participants; simulation only
- Person noun | matches advisor | "users" absent but "the interested reader", "developer"; no "players"
- Descriptives | matches neither | "mean ... is 10.8 Mb/s" in words, no M/SD
- Effect sizes | matches advisor | none
- Caption style | matches advisor | "Figure 3: BBR’ RTT and BW Estimates" noun phrase, no final period
- Definition before use | matches advisor | "bandwidth-delay product (bandwidth× delay), or BDP" before Section 2 steps
- Roadmap | matches advisor | one semicolon-joined sentence [P8]
- Conclusion future work | matches advisor | "Future work also includes ..." and "could be analyzed"
- Method sentence about the design | matches advisor | "This paper presents our design, implementation and evaluation" [P6]
- Oxford comma share | matches student | "connections, retransmissions, and flow control"; also "implemented, evaluated and, eventually" (mixed)
## E. If a writer with the student's habits imitated this paper
1. They would write "we" ("we ran", "we compare"); this paper uses "this paper", the protocol, or passives, with "our" once.
2. They would use past-tense findings ("found", "showed"); this paper reads graphs in present ("BBR and BBR’ generally behave the same").
3. They would use "ms" in prose; this paper spells "milliseconds" and keeps "ms" for setup parentheses.
4. They would add statistical tests and effect sizes; this paper reports means and ranges only.
5. They would define terms inside the figure paragraph; this paper defines in a prior Background section.
6. They would use short punchy sentences; this paper writes 30-45 word sentences with e.g. lists and nested parentheses.
7. They would write the caption as a fragment with a final period; here captions are short noun phrases without one.
8. They would open with hypotheses or research questions; this paper opens with a problem and gap and ends with a one-sentence roadmap.
## F. Register and word choice
- Academic vocabulary: "predominant" ("the predominant congestion control algorithm", P75); "vetted" ("has not been thoroughly vetted", P4); "owing to" (P7); "correspondingly" ("increases correspondingly", P19); "subsequent" ("the subsequent phase", P19); "deliberately" ("BBR deliberately sends 25% more", P19); "persistently" ("persistently filling the router queue", P65); "marked" ("marked differences", P74); "abrupt" ("abrupt decrease in bandwidth", P55); "canonical" ("the canonical congestion scenario", P59); "depicting" ("results depicting BBR", P50); "readily" ("not readily available", P67); "reflect" ("reflect real-life experiments", P74); "demands" ("evolution of networks demands", P75); "bounded" ("small, bounded queue", P19).
- Nominal style: "evaluation of BBR’ over a wider-range of network conditions"; "queue occupancy"; "the evolution of networks"; "the efficiency of the BBR’ ns-3 module"; "interconnection mechanisms"; "congestion control algorithm"; "packet reordering, packet loss, and ACK loss"; "round-trip time measurements".
- Plain spots: "BBR’ (pronounced BBR-prime)" [P22]; "The interested reader (and developer) is encouraged to read the technical report" [P29]; the “hijacking” and “real” sending quote marks [P35, P38].
- Verbs (a) authors/study: presents, evaluates, validates, compares, examines, depicts, shows, describes, details, summarizes. Quote: "This section evaluates BBR’ (v1.7) compared with CUBIC" [P57]; "Section 3 details our BBR’ implementation" [P8].
- Verbs (b) data: show, match, behave, achieve, maintain, drain, settle, remain, increase, keep. Quote: "BBR’s BW measurements closely match the actual delivery rates." [P49]; "BBR’ achieves similar throughputs" [P7]; "BBR’ has settledinto its target empty-queue" [P69] (PDF artifact in source).
- One-sentence fingerprint:
  1. "Unfortunately, there is not yet an implementation of BBR for ns-3" [P5] (full sentence continues; opening quoted)
  2. "However, a major difference can be observed in the middle graph which shows queue occupancy." [P64]
  3. "Generally, the performance results for BBR and BBR’ look quite similar, with nearly the same round-trip times" [P51]
  4. "The interested reader (and developer) is encouraged to read the technical report [7]" [P29]
  5. "This paper presents our design, implementation and evaluation of BBR’, an implementation of BBR for ns-3." [P6]
