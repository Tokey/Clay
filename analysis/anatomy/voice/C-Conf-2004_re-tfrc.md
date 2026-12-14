# Voice: Performance Enhancement of TFRC in Wireless Ad Hoc Networks (C-Conf-2004_re-tfrc)
claypool_lab | 2004 | Proceedings of the 10th International Conference on Distributed Multimedia Systems (DMS)

Basis: one full read of the extracted text (about 2,600 words, roughly 70 sentences). Counts are rough. The abstract is cut off mid-sentence in the extraction, and the equations and some table cells are garbled, so the analysis covers the prose only.

## A. Section by section

### Abstract
- Moves in order:
  - Problem statement: TFRC is a rate-based protocol built for wired networks, and it fails in multihop wireless (P1).
  - Cut off in the extraction after "Specifically, MAC layer contention effects," so the rest is unknown.
- Sentence shapes: definition-first opener ("The TCP-Friendly Rate Control (TFRC) is ..."). Present tense for general claims. The "However, as ..." contrast opens the second sentence. Acronym expansions come before the acronym.
- Templates:
  - "{Protocol} is a {type} designed for {application} to provide {properties}." (20 words)
  - "However, as {system} was designed for {setting}, it does not perform well in {new setting}." (17 words)
- Quotes:
  - [P1] "However, as TFRC was designed for wired networks, it does not perform well in multihop ad hoc wireless networks."

### Introduction
- Moves in order:
  - Context: TCP is the default transport in ad hoc networks, and prior work cites seven studies on its poor 802.11 performance (P2). Cite-string of seven references in one sentence.
  - Gap: TFRC faces the same problem, and there is "very little TFRC-related performance research" for wireless (P3).
  - Mechanism: the 802.11 MAC layer (CSMA/CA, RTS/CTS) saturates; TFRC sees loss only after MAC contention, so it overestimates its rate and "exacerbates" congestion. Long causal chain in one paragraph (P4).
  - Related work, folded into the introduction: prior fixes are grouped by layer, then window-based fixes are dismissed as "not applicable" to a rate-based protocol, and the gap in round-trip time is named (P5).
  - Contribution and preview: the objective, the new RE algorithm, a one-sentence results summary with three numbers, and a significance claim (P6).
  - Roadmap: one sentence, sections joined by semicolons (P7).
- Sentence shapes: openers are the subject ("The Transmission Control Protocol (TCP) is ...", "At the core of ..."), a citation-plus-verb ("Recent research [1] ... has shown that ..."), a contrast ("However, ..."), or a cited author ("Fu et al [7] present ..."). Sentences run long (25 to 35 words) in P4 and P5. Most sentences carry one or two brackets or parentheses.
- Tense: present for established facts and for describing cited work ("Fu et al [7] present", "Cali et al [5] limit", "Fu et al [7] demonstrates", P5, P9). Present perfect for prior findings ("has shown", P2). One past-tense citation ("Bianchi [13] showed", P17).
- Who acts: prior studies, the protocol, "this research", "this investigation". "We" appears only in the contribution sentence. "our knowledge" in P3 is the only first-person hedge in the section.
- Templates:
  - "Recent research {citations} has shown that {system} can perform poorly in {setting}." (about 15 words)
  - "This investigation focuses on the problem of {mismatch} between {protocol A} and {protocol B}." (18 words)
  - "Furthermore, none of these studies attempt to {goal} which are of critical concern for {application}." (19 words)
  - "{Result} indicate a {x}% to {y}% reduction in {metric}." (about 15 words)
- Quotes:
  - [P3] "However, to the best of our knowledge, there has been very little TFRC-related performance research done for wireless networks."
  - [P5] "Furthermore, none of these studies attempt to minimize round-trip times which are of critical concern for interactive multimedia applications."
  - [P6] "This investigation focuses on the problem of the misinteraction between TFRC and the 802.11 MAC layer."
  - [P4] "Consequently, TFRC overestimates the maximum sending rate, overloads the MAC layer and exacerbates MAC layer congestion."

### Related work
- Absent as its own section. Prior work is folded into the introduction (P2, P5). The citation style is bracketed numbers, with author names only for a few systems ("Fu et al [7]", "Cali et al [5]").

### Methodology or system
- Moves in order (the paper calls these Sections II and III; the heading tags in the extraction are unreliable):
  - Motivation: MAC backoff and retransmission corrupt the RTT and loss signals that TCP-friendly protocols use (P8-P10).
  - Setup: the NS-2 chain topology, node spacing, transmission range and channel rate (P11-P12).
  - Equation: the TFRC throughput equation is given, as a version of TCP Reno's (P13-P16).
  - Interpretation: throughput falls short of capacity, attributed to RTS/CTS congestion, with a Bianchi citation (P17). Then all loss is attributed to MAC contention (P18).
  - Constrained-rate experiment: the authors "modified NS-2" to cap the rate and read off a divergence point (P19-P20).
  - Algorithm derivation: a Westwood-style bitrate estimate borrowed and adapted, then the TCP-friendly equation inverted for loss rate (P21-P34).
  - RTT model: a saturation delay model extended to multihop by splitting the chain into single-hop networks (P35-P54).
  - Algorithm summary: the combined rate estimator, with a sliding-window minimum RTT and a figure reference (P55-P61).
- Sentence shapes: the topic is the object of "This section shows ..." and "To simplify the analysis of ..." (purpose first). "We propose ..." is used for design moves. Assumptions are "we assume that ...". Many sentences are passive ("is used", "is estimated", "were needed").
- Tense: present for the setup and derivation ("is used", "is estimated"). Past only for the authors' own procedural steps ("we modified NS-2", P19; "were needed", P56).
- Templates:
  - "To simplify the analysis of {system}, the {setting} shown in Figure {n} is used in a series of simulations." (about 18 words)
  - "We propose a similar algorithm to estimate {quantity}." (10 words)
  - "This implies that {system} does not keep {quantity} below {threshold}." (about 14 words)
  - "{Quantity} is estimated by measuring {method}." (about 8 words)
- Quotes:
  - [P12] "To simplify the analysis of TFRC performance, the chain topology"
  - [P24] "We propose a similar algorithm to estimate the MAC layer saturation bitrate."
  - [P50] "we assume that under saturation conditions, the traffic at each hop is independent"
  - [P51] "is estimated by measuring the time elapsed between sending a data packet and receiving the acknowledgment"

### Results or analysis
- Sections IV and II-B carry the results (P19-P20, P62-P70). Sub-subsections A to D are labelled by scenario: performance improvement (seven hops), multi-hop (4 to 15 hops), multi-flow (three flows), and bit error rate.
- Sentence shapes: "Figure 2 shows ...", "Figure 8 shows that ...", "Table II shows ...", "As shown in Table III, ...". The subject is the figure or table, or the method ("RE TFRC performs ..."). Present tense for results ("reduces", "performs"). Past for the setup of the comparison ("was used to compare", P63; "were used to evaluate", P70).
- Templates:
  - "Figure {n} shows {metric} as {variable} is varied for {condition}." (about 20 words)
  - "{Method A} has a {x}% chance of {event} while {Method B} has a {y}% chance of {event}." (about 18 words)
  - "{Metric} is reduced by between {x}% to {y}% compared to {baseline}." (14 words)
  - "{Observed result} is due to {cause}." (9 words)
  - "As shown in Table {n}, {method} performs considerably better over most of metrics." (about 14 words)
- Quotes:
  - [P19] "Figure 2 shows the TFRC offered load and throughput as the constrained sending rate is varied for a seven hop network."
  - [P19] "The observed gap between offered load and throughput at high TFRC rates is due to lost packets."
  - [P64] "The MAC layer drop ratio is reduced by between 13% to 66% compared to TFRC."
  - [P63] "The reduced collisions result in a lower loss event rate and round-trip time and a smoother sending rate for RE TFRC"

### Discussion
- Absent as its own section. Interpretation appears inside the results and analysis paragraphs ("This implies that ...", P20; "Since the backoff algorithm causes exponential growth ...", P63).

### Limitations
- Absent as its own section. The paper defers detail instead of listing limits: "The details of this performance are not given here due to lack of space" (P18). The mobile and complex-topology limits are stated only as future goals (P75).

### Conclusion and future work
- Moves in order:
  - Summary of the contribution and its mechanism, restated with "This paper presents ..." and "The basic idea is to infer ..." (P71).
  - Results recap with "Our simulations confirm that ..." and the same "implies this scheme can improve performance" line used in P6 (P72-P74).
  - Future work: "Our current ongoing RE TFRC research is focused on ...", then "Other potential RE enhancements include ...", then an "Ultimately, the objective is to ..." goal (P75).
- Sentence shapes: a self-referencing opener for the research ("Our current ongoing ..."), a list after "include", then a one-line goal. Future tense is used only inside the goal ("will adapt", "will improve").
- Templates:
  - "Our current ongoing {project} research is focused on {task}." (about 12 words)
  - "Other potential {project} enhancements include {list}." (about 8 words)
  - "Ultimately, the objective is to {goal} on {setting}." (about 12 words)
  - "Our simulations confirm that {method} can significantly enhance {metric}." (about 11 words)
- Quotes:
  - [P75] "Our current ongoing RE TFRC research is focused on refining the sending rate, loss event rate and round-trip time estimation algorithm."
  - [P75] "Ultimately, the objective is to implement TFRC with wireless extensions on an operational ad hoc wireless network testbed"
  - [P72] "Our simulations confirm that the RE algorithm can significantly enhance TFRC performance with a reduced round trip"

## B. Results reporting

- How a figure or table is brought in and read (the same loop repeats for each one):
  1. Name the figure or table as the subject of a short sentence, with what it plots: "Figure 2 shows the TFRC offered load and throughput as the constrained sending rate is varied for a seven hop network." (P19)
  2. Describe the trend in words plus one number at the turn: "offered load and throughput increase linearly until a divergence occurs at approximately 300 Kbps." (P19)
  3. Report what happens after the turn with "Beyond this point,". Then give the cause with "is due to".
  4. Draw the implication with "This implies that ..." or "Thus, ..." (P20).
- Second example: "Figure 8 shows that TFRC has a 89% chance of not having to retransmit an RTS while RE TFRC, has a 93% chance of not having to retransmit an RTS, so RE TFRC will experience less backoff delay." (P63)
- The CDF is defined inside the figure sentence: "Figure 8 presents the Cumulative Density Function (CDF) for RTS retransmissions for the two simulations." (P63). This is the same paragraph as the figure reading, with no separate definition sentence.
- Every distinct number format, each quoted once:
  - Integer percent: "TFRC has a 89% chance" (P63). Note the article error "a 89%".
  - Percent range: "a 5% to 43% reduction in round-trip times" (P6).
  - Range with "between": "reduced by between 13% to 66% compared to TFRC" (P64).
  - Upper bound: "up to 7% improvement in overall throughput" (P6).
  - Less-than threshold: "the difference is less than 1%" (P66).
  - Spaced units with unit words: "approximately 300 Kbps" (P19), "2 Mbps" and "200 meters" (P12).
  - Hop counts as words and numerals: "a seven hop network" (P19) and "varied from 4 to 15" (P62).
  - No standard deviations, confidence intervals, p-values, effect sizes or tests appear in the prose.
- Tense, person and hedging in results:
  - Present for the figure and method ("shows", "reduces", "performs"). Past only for the procedure ("was used to compare", P63).
  - Person: the figure, the table, or the method is the subject. "We" is almost absent in results.
  - Hedging is light. "approximately" marks the threshold (P17, P19). "seemingly small differences" marks a judgment (P63). Some claims are asserted without a test: "significantly lower" (P17), "considerably better" (P70).
  - Before a number, the paper names the condition ("for a seven hop network", "when the number of hops is increased from 5 to 15"). After a number, it gives the consequence ("so RE TFRC will experience less backoff delay").
- Number load:
  - Numbers live in prose for the headline results, in figure curves for the trends, and in tables II and III (table cells are garbled in the extraction, so their values cannot be checked).
  - A typical results sentence carries one or two numbers. The densest prose sentence is in the introduction: "NS-2 simulation results presented in this report comparing RE TFRC with TFRC indicate a 5% to 43% reduction in round-trip times, a 8% to 75% reduction in the loss event rate, and up to 7% improvement in overall throughput." (P6) That is six numbers in one sentence.
  - Overall, the prose runs at about four numbers per 100 words, which is high.

## C. Characteristic words

Non-topic words and short phrases, most distinctive first, each with an example:
1. "Namely," (P20): "Namely, TFRC will select a sub-optimal transmission rate" introduces a restatement.
2. "Consequently," (P4): "Consequently, TFRC overestimates the maximum sending rate" introduces a causal result.
3. "Furthermore," (P5): "Furthermore, none of these studies attempt" adds a second, stronger point.
4. "Moreover," (P4): "Moreover, since TFRC observes loss events after the MAC contention phase" stacks a cause onto a result.
5. "Eventually," (P4): "Eventually, the wireless network reaches a sub-optimal stable state" marks the end of a chain.
6. "Thus," (P20): "Thus, the next section presents a new algorithm" closes a section and sets up the next.
7. "Hence," (P59): used in the algorithm summary as a plain logical link.
8. "Specifically," (P6): "Specifically, the objective is to make TFRC aware of RTS/CTS-induced congestion" narrows a general claim.
9. "approximately" (P17, P19): "approximately 300 Kbps" is the hedge on any threshold.
10. "seemingly" (P63): "the seemingly small differences in the CDF curves" is a judgment hedge.
11. "considerably" (P70): "performs considerably better over most of metrics" is an intensifier without a test.
12. "significantly" (P17, P66, P72): used for both "significantly lower" and "significantly enhance".
13. "can be attributed to" (P17): "this lower-than-expected throughput can be attributed to the RTS/CTS congestion" is the attribution frame.
14. "due to" (P18, P19): "due to lack of space" and "is due to lost packets" are the cause frames.
15. "As expected," (P18): opens a statement that matches a prior expectation.
16. "Since" (P17, P63): "Since Bianchi [13] showed ..." and "Since the backoff algorithm causes ..." open cause clauses.
17. "However," (P3, P4): contrast opener, used at paragraph start.
18. "exacerbates" (P4): a verb used for worsening, not "worsens".
19. "The goal is" (P11, P75): "The goal is a meaningful characterization of the effects of 802.11 on TFRC".
20. "Our simulations show" (P17): "Our simulations show the maximum achievable throughput for TFRC" is the standard results opener.

## D. Against the reference profiles

Rows with clear or rough evidence. The verdicts are only as good as the rough counts.

Mean sentence length | matches advisor | rough; most sentences run 17 to 30 words, and the long ones are in P4 and P5
Short sentences (share) | matches advisor | rough; about 5 of 70 sentences are under 12 words, for example "The “-” in the table means the difference is less than 1%."
Paragraph | matches advisor | rough; most paragraphs have 3 to 5 sentences and 40 to 90 words
One-sentence paragraphs | matches neither | about 3 of 40 paragraphs are one sentence (P55, P65); this is below both profiles
"we" per 1k words | matches student | about 2.3 per 1k; "We propose to enhance the performance of TFRC" (P23)
"our" per 1k words | matches neither | about 2 per 1k, below both profiles; "Our simulations show the maximum achievable throughput" (P17)
Past-tense verb share | matches advisor | past is rare; results and related work are in present tense, with past only for procedure ("was used to compare", P63)
Present-tense verb share | matches advisor | present dominates in every section
Related work tense | matches advisor | present: "Fu et al [7] present", "Cali et al [5] limit", "Fu et al [7] demonstrates" (P5, P9); one past "Bianchi [13] showed" (P17)
Own earlier work | matches student | passive for prior work: "the complete analysis can be found in [14]" (P18)
Hedges per 1k | matches neither | about 3 per 1k ("approximately", "seemingly", "can be"), below both profiles
Subordinator-initial sentences | matches neither | about 8 of 70 (about 11%), above both profiles; "While TFRC is supposed to react" (P18), "Whenever there is congestion" (P23)
Transition-initial sentences | matches neither | about 14 of 70 (about 20%), well above both profiles; "However," "Furthermore," "Thus," "Hence," "Consequently,"
"since" per 1k | matches advisor | about 1.5 per 1k; "Since Bianchi [13] showed" (P17)
"while" per 1k | matches advisor | about 2 per 1k; "While these previous efforts share a common goal" (P5)
Citation rate per 1k | matches neither | roughly 14 per 1k, above both profiles; "[1], [2], [3], [4], [5], [6], [7]" (P2)
Oxford comma share | matches student | all three series with a final "and" carry a comma: "reduce MAC layer congestion, reduce TFRC loss event rate and average round-trip time, and improve throughput" (P62)
Spaced units ("25 ms") per 1k | matches advisor | about 1.5 per 1k; "300 Kbps" (P19), "2 Mbps" (P12)
Effect sizes | matches advisor | none reported; the paper states no test, effect size or CI
Caption style | matches advisor | noun phrase, no final period: "Fig. 3. MAC layer drop fraction versus constrained sending rate"
Definition before use | matches student | defined inside the figure paragraph: "Figure 8 presents the Cumulative Density Function (CDF) for RTS retransmissions" (P63)
Conclusion future work | matches advisor | "Our current ongoing RE TFRC research is focused on ..." and "Other potential RE enhancements include ..." (P75)
Roadmap | matches advisor and student | one sentence, sections joined by semicolons: "Section II analyzes ...; Section III details ..." (P7)
Method sentence about the design | matches advisor | "This section evaluates RE TFRC using NS-2 simulations with the same wireless chain topology" (P62)
Nominalizations per 1k | matches advisor | rough; "saturation", "contention", "congestion", "estimation", "reduction" recur, at about 50 per 1k
Numbers per 100 words | matches student | rough; about 4 per 100 words, above the 3.7 reference

## E. If a writer with the student's habits imitated this paper

1. Past tense for their own results. The student profile uses past for results ("we found", "showed"). This paper states results in present tense ("Figure 8 shows that ...", "Our simulations confirm that ...", P63, P72).
2. Past tense for cited work. A student would write "Fu et al found ..." (P5). This paper writes "Fu et al [7] present ..." and "Cali et al [5] limit ..." in present tense.
3. "We" and "our" for every step. A student-style writer leans on "we designed" and "our" (5.07 per 1k). This paper frames most steps as "This section evaluates ...", "This investigation focuses on ...", or passive "is used" (P62, P6, P12).
4. Under-citation. The student profile cites about 4.7 per 1k words. This paper cites heavily, with strings like "[1], [2], [3], [4], [5], [6], [7]" in one sentence (P2), roughly 14 per 1k.
5. Full-sentence captions with a final period. This paper's captions are noun phrases with no period: "Fig. 2. Offered load and throughput versus the constrained sending rate" (caption list). A writer would turn these into sentences.
6. Stats and effect sizes. A writer would add descriptives, dz values or Bonferroni notes. This paper reports only percentages, threshold values, CDF curves, and tables, with no tests.
7. Limitations as a list of caveats. A writer would add a limitations section. This paper defers detail "due to lack of space" (P18) and points to a companion report (see [14]); it does not list limitations.
8. Framing the contribution as "we designed and executed a user study". This paper frames it as "A major contribution of this paper is the introduction of a new Rate Estimation (RE) algorithm" (P6).

## F. Register and word choice

Academic vocabulary (formal word where a plainer one exists):
1. exacerbates (plain: worsens): "and exacerbates MAC layer congestion" [P4]
2. overestimates (plain: overstates): "TFRC overestimates the maximum sending rate" [P4]
3. curtail (plain: reduce): "to curtail its offered load" [P21]
4. misinteraction (plain: interaction): "the problem of the misinteraction between TFRC" [P6]
5. Namely (plain: that is): "Namely, TFRC will select a sub-optimal" [P20]
6. attributed (plain: blamed on): "can be attributed to the RTS/CTS congestion" [P17]
7. jamming (plain: interference): "to infer the lower-layer MAC layer jamming" [P71]
8. infer (plain: detect): "The basic idea is to infer" [P71]
9. deriving (plain: computing): "deriving a composite TFRC loss event rate" [P6]
10. empirically evaluate (plain: test): "empirically evaluate its performance" [P75]
11. Eventually (plain: finally): "Eventually, the wireless network reaches" [P4]
12. sub-optimal (plain: poor): "reaches a sub-optimal stable state" [P4]
13. Furthermore (plain: also): "Furthermore, none of these studies attempt" [P5]
14. considerably (plain: much): "performs considerably better over most of metrics" [P70]
15. seemingly (plain: apparently): "the seemingly small differences" [P63]

Nominal style (noun-heavy phrases built on -tion, -ment, -ity, -ance, -ence nominalizations, verbatim):
1. "a model for round-trip time during MAC layer saturation" [P6]
2. "a 5% to 43% reduction in round-trip times" [P6]
3. "round-trip time estimation algorithm" [P75]
4. "MAC layer contention effects" [P1]
5. "the RTS/CTS congestion" [P17]
6. "a sub-optimal transmission rate" [P20]
7. "the MAC saturation point" [P20]
8. "acknowledgment rate" [P23]

Plain spots:
1. "so RE TFRC will experience less backoff delay" [P63], a flat, conversational clause.
2. "The “-” in the table means the difference is less than 1%." [P66], a plain definition of a table symbol.
3. "As expected, all transport layer packet loss in our simulations are caused by MAC layer contention" [P18], an unhedged plain opener.

Verbs used most:
(a) What the study or authors do: propose ("We propose to enhance", P23); evaluate ("This section evaluates", P62); modify ("we modified NS-2", P19); assume ("we assume that", P50); derive ("deriving", P6); estimate ("estimate the MAC layer saturation bitrate", P24); focus ("This investigation focuses", P6); present ("Fu et al [7] present", P5); implement ("to implement TFRC", P75); explore ("to explore the relationship", P11).
(b) What the data show: shows ("Figure 2 shows", P19); show ("Our simulations show", P17); indicate ("results ... indicate", P6); confirm ("Our simulations confirm", P72); demonstrates ("Fu et al [7] demonstrates", P9); reduces ("RE TFRC reduces the MAC layer drop rate", P66); performs ("RE TFRC performs considerably better", P70); represent ("represent significant changes", P63); has ("TFRC has a 89% chance", P63); reach ("reaches a sub-optimal stable state", P4).

Four most typical, one quote each:
- propose: "We propose a similar algorithm to estimate the MAC layer saturation bitrate." [P24]
- shows: "Figure 2 shows the TFRC offered load and throughput" [P19]
- indicate: "NS-2 simulation results ... indicate a 5% to 43% reduction in round-trip times" [P6]
- confirm: "Our simulations confirm that the RE algorithm can significantly enhance TFRC performance" [P72]

One-sentence fingerprint (five sentences, the most recognizable by this author):
1. "Consequently, TFRC overestimates the maximum sending rate, overloads the MAC layer and exacerbates MAC layer congestion." [P4]
2. "Namely, TFRC will select a sub-optimal transmission rate on wireless LANs when the MAC layer is saturated." [P20]
3. "The observed gap between offered load and throughput at high TFRC rates is due to lost packets." [P19]
4. "Figure 8 shows that TFRC has a 89% chance of not having to retransmit an RTS" [P63]
5. "The details of this performance are not given here due to lack of space" [P18]
