# Voice: Characterization of a 3G EV-DO Network - a Measurement Study (C-Conf-2012_evdo-sniff)
claypool_lab | 2012 | Proceedings of the 12th IEEE International Workshop on Wireless Local Networks (WLN)

Counts below are rough (read by hand from about 55 numbered paragraphs, roughly 140 sentences). Quotes are verbatim and 25 words or fewer.

## A. Section by section

### Abstract
- Moves in order: [P1] problem and gap (EV-DO performance matters for streaming) -> scope ("This paper provides performance measurements") -> list of topics covered -> "Key results are:" followed by a semicolon-joined list of findings.
- Sentence shapes: sentences open with the subject or with "This paper". Quoted openers: "This paper provides performance", "Insights are provided for", "Key results are: data". Tense is present for findings and the paper's own actions. Voice is active for "This paper provides" and passive for "Insights are provided". Sentences are long (30+ words for the first sentence). Parentheses carry examples: "(e.g., advanced queue management)".
- Templates:
  - "This paper provides {measurements} for a series of experiments that offer {an in-depth understanding} of {system}."
  - "Key results are: {finding 1}; {finding 2}; and {finding 3}."
  - "{Factor} can obfuscate {system} behavior relative to {specification}."
- Quotes:
  - [P1] "This paper provides performance measurements for a series of experiments that offer an in-depth, cross-layer understanding of EV-DO."
  - [P1] "Key results are: data rates for non-mobile EV-DO users are more stable than previously reported"
  - [P1] "custom service provider configurations (e.g., advanced queue management), and operating system differences"

### Introduction
- Moves in order: [P2] motivation (smart phones and cellular cards drive demand for capacity and streaming); [P3] why streaming needs bandwidth estimation, with a "However, historically" turn to wired and 802.11 last hops, then the list of reasons measurement is hard, cited [1], [2]; [P4] the study ("This paper presents measurement studies") and the list of characteristics; [P5] a findings preview with numbers in short sentences; [P6] roadmap in one sentence.
- Sentence shapes: P2 is a single long sentence. P3 and P4 open with the subject or the paper ("Effective mobile video streaming requires", "This paper presents"). Quoted openers: "However, historically, bandwidth estimation explorations", "By investigating low-level EV-DO characteristics, this research assists". P5 is the most list-like and uses short declarative sentences: "Only relatively short sampling periods (less than 1 second) are needed". Present tense throughout.
- Templates:
  - "{Technique} has been proposed and investigated as a technique to {goal}."
  - "{Problem} is challenging, with only sparse published measurements, due to: {cause 1}, {cause 2}, and {cause 3}."
  - "This paper presents {study type} of the widely deployed {system}."
- Quotes:
  - [P3] "Bandwidth estimation research for cellular networks is challenging, with only sparse published measurements"
  - [P4] "By investigating low-level EV-DO characteristics, this research assists in the ultimate goal of developing effective bandwidth estimation techniques"
  - [P6] "The paper is organized as follows: Section II provides an overview of previous related research; Section III introduces EV-DO networks"

### Related work (Section II)
- Moves in order: [P7] gap statement ("To the best of our knowledge, there are no bandwidth estimation techniques designed specifically for 3G EV-DO networks") plus why existing tools fail; [P8] one-sentence pointer to the literature; [P9] three prior studies described one at a time with critiques ("The authors do not find...", "While the authors do not comment..."); [P10] a fourth study and its conclusion; [P11] comparison of two earlier studies with an explanation for the difference; [P12] what both agree on, and why it matters for streaming.
- Sentence shapes: cited author as subject, present tense: "Castellanos et al. [2] compare three bandwidth estimation tools", "Claypool et al. [5] compare TCP throughput", "[5] observes TCP throughput being in the 300 to 350 kbps range". Subject is the cited work or "The authors" / "The study". Results are reported in present ("The study concludes that..."). The critique sentence often comes after a "However," or "While" clause. Sentences run about 20 to 35 words.
- Templates:
  - "{Author} et al. [{n}] {compare/use} {method} {to measure/estimate} {quantity}."
  - "While the authors do not comment on {difference}, the result shows {tool} does not {estimate} {quantity} accurately."
  - "{Author} and {Author} [{n}] find that {quantity} stays relatively steady for {duration}."
- Quotes:
  - [P9] "The authors do not find any of these estimation tools to be more outstanding than the others"
  - [P9] "Claypool et al. [5] compare TCP throughput with the bandwidth estimation results from a tool called npath [6]."
  - [P12] "both [5] and [1] find that the achievable throughput measurement by sending TCP/UDP flows stays relatively steady"

### Background (Section III, tagged related_work)
- Moves in order: [P13] scope of terms ("Packet used alone refers to an EV-DO packet"); [P14] mechanism (DRC index, time slot, SINR); [P15] mapping to transmission formats; [P16] early completion defined with "This event, known as early completion"; [P17] PPP and IP encapsulation; [P18] scheduler with a concessive "While" turn; [P19] packet error rate defined in one short paragraph.
- Sentence shapes: textbook present tense. Definitions use "refers to", "is the", "known as". Parentheses for abbreviations: "Data Rate Control" and "Signal to Interference and Noise Ratio (SINR)".
- Templates:
  - "{Term} used alone refers to {definition}, whereas {term} together with {term} refers to {definition}."
  - "{Event}, known as {term}, helps compensate for {cause}."
  - "While a {scheduler} tends to improve {goal} [{n}], it increases {cost}."
- Quotes:
  - [P13] "In this paper, Packet used alone refers to an EV-DO packet, whereas protocol together with packet refers to packets"
  - [P16] "This event, known as early completion, helps compensate for an AT's inaccurate DRC estimation"
  - [P18] "While a PF scheduler tends to improve overall system throughput [11], it increases the variability of IP packet response times."

### Methodology (Section IV)
- Moves in order: [P20] setup and what the setup measures ("By carefully controlling the IP packet size and packet rate"); [P21] tools and their behavior, with the "Since" reason for a keep-alive; [P22] limitations of the tools (the limitations are here, not in a separate section); [P23] one further limitation (packet loss at high load) with a "Namely," explanation.
- Sentence shapes: mixed. "Our EV-DO experiments utilized a laptop" is active with "our". "UDP packets are sent" and "experiments ... are examined" are passive. Tense in P20 and P21 is present or simple past for the setup. Quoted openers: "The EV-DO sniffer runs on Windows", "Since the sniffer receives no information", "Without EV-DO packet-level granularity, these experiments only observe". Limitations are stated flatly: "there are several capabilities not supported by the tools."
- Templates:
  - "{Setup} utilized {equipment} to measure {traffic} captured by {system}."
  - "Without {capability}, these experiments only observe {quantity} indirectly."
  - "{Tool} {runs/exports} {output} for {purpose}."
- Quotes:
  - [P20] "Our EV-DO experiments utilized a laptop with a 3G EV-DO Rev. A card as a mobile wireless client"
  - [P22] "Without EV-DO packet-level granularity, these experiments only observe packet encapsulation, overhead and interarrival times indirectly."
  - [P22] "The lack of automated support by the sniffer (e.g., command-line arguments) meant experimental runs could not be scheduled and human intervention was required to repeat runs."

### Results (Section V, with subsections A to G)
- Moves in order: [P24] scope (dates, the three locations, "we refer to these locations by their labels"); [P25] stationary versus mobile setup; [P26] a general limitation paragraph with "We are aware that" and "However," and a forward pointer to future work; then one subsection per topic, each with a figure or table pointer, a reading of the figure, and a short takeaway. Subsections: DRC analysis (P27 to P31: definition, a figure with a "Thus, we provide no further analysis" close, steadiness), throughput versus sample time (P32, a single setup sentence with three numbers), EV-DO packet analysis (P33 to P36), application packet analysis (P37 to P39), PER and out-of-order packets (P40 to P43), early completion (P44 and P45), queue management (P46 and P47).
- Sentence shapes: present tense for findings and figure reading ("Figure 5 graphs the CDF", "Figure 11 plots the CDF"). Past tense only for the study dates and events ("routing changes occurred"). Quoted openers: "In the stationary experiment, DRC values remain constant", "Almost 10% of the time, the DRCs belong to", "From the figure, 90% of the time the PER is between". Mix of active and passive; "are chosen", "is recorded", "are extracted" in methods-of-analysis sentences.
- Templates:
  - "Figure {n} graphs the CDF of {quantity} for the same {conditions}."
  - "{Condition}, {quantity} remains {adjective} over {time scale}, {comparison} than reported previously [{n}]."
  - "Although {observed pattern}, there is no visual correlation between {x} and {y} over this time scale. Thus, we provide no further analysis of {topic}."
- Quotes:
  - [P30] "Figure 5 graphs the CDF of this DRC steadiness for the same stationary and mobile experiments."
  - [P28] "Although the DRC fluctuates among 2, 3, and 5, there is no visual correlation between SINR and DRC over this time scale."
  - [P31] "For the stationary AT, over half the time the DRC stays in steady regions of 1000+ time slots (approximately 1.5 seconds)"

### Discussion
- absent as a heading. Interpretation is folded into the results subsections and the conclusion (for example, [P39] "Thus, any application-level packet dispersion techniques ... may not be able to ascertain EV-DO packet arrivals accurately").

### Limitations
- absent as a heading. Limitations sit in [P22] (tool gaps) and [P26] (scale and representativeness). Template from P26: "We are aware that the limited scale of our experiments may not yield {ideal} results. However, {prior work} has been {presented} mostly only from {vantage}." Quote: [P26] "We are aware that the limited scale of our experiments may not yield ubiquitously representative results."

### Conclusion and future work (Section VI)
- Moves in order: [P48] restates the gap and the contribution ("this paper provides insights into EV-DO performance not previously reported or demonstrated") and says what the results are useful for, followed by "both areas of our future work"; [P49] findings restated in present tense, starting "Our preliminary investigations show"; [P50] EV-DO packing behaviour; [P51] OS granularity caveat; [P52] PER and burst summary in one plain sentence; [P53] early completion gains; [P54] queue management hypothesis; [P55] one-sentence future work.
- Sentence shapes: findings in present tense ("DRCs observed are steadier than reported in previous work"). Future work is a single "Possible future work includes" sentence, with no "could" or "our future work is to" pattern. Quoted openers: "Our preliminary investigations show Data Rate Controls", "Early completion can achieve significant gains.", "EV-DO networks may use queue management".
- Templates:
  - "{Result} should be useful for those {building X} or {building Y}, both areas of our future work."
  - "Possible future work includes {more measurements}, particularly with {factor 1} and {factor 2} characteristics."
  - "{Finding} is {comparative} than reported in previous work."
- Quotes:
  - [P48] "The results should be useful for those building EV-DO simulators or building bandwidth estimation tools for streaming applications over EV-DO"
  - [P49] "In all cases, DRCs observed are steadier than reported in previous work."
  - [P55] "Possible future work includes more measurements, particularly with different environmental (e.g., urban versus suburban) and end-host (e.g., mobile versus stationary) characteristics."

## B. Results reporting

- Bringing in a figure or table: first a sentence stating what the figure shows and the metric, then the numbers, then a "From the figure," or "suggests" reading, then a take-home. Two examples:
  - [P40] "Figure 11 plots the CDF and CCDF of PER observed when there are errors. From the figure, 90% of the time the PER is between 0.15 to 0.40, with the bulk of PERs around 0.20."
  - [P34] "At DRC 14, EV-DO sends 640 bytes per slot and Figure 7 implies the EV-DO header is 24 bytes."
- Tables are introduced by a "shown in Table {n}" clause (P24 "are shown in Table III") or by "can be observed in" (P44 "EV-DO early completion can be observed in Table IV"). Table content is then explained in one sentence ("From the table, early completion is prevalent for low DRCs.").
- Captions are short and fragmentary (see Section D). The Figure 4 and Figure 6 caption text carries most of the reading, so the body and captions repeat each other.
- Statistics and number formats, each quoted once:
  - Percent with "of the time": [P31] "Almost 10% of the time, the DRCs belong to steady regions of 3000+ time slots (more than 5 seconds)."
  - Range with "to" and no en dash: [P40] "between 0.15 to 0.40"
  - Count with a unit spelled out: [P44] "DRC 3 with 1024 bit EV-DO packets has 113 packets complete in slot 1 and 17 in slot 2"
  - Averages as a list of values: [P32] "The average throughputs are: 285 kbps for Location C, 441 kbps for Location B, and 813 kbps for Location A."
  - Percent with exact raw count: [P42] "accounting for 0.04% of all 379198 packets that are received." (no thousands separator)
  - Ratio: [Fig. 9 caption] "The EV-DO overhead converges from about 15:1 at a low packet per second rate, to close to 1"
  - Parenthetical unit conversion: [P31] "(approximately 1.5 seconds)"
- Tense, person and hedging in results: present for findings ("the bulk of PERs", "DRC values remain constant"), past only for dated events. "We" appears only in analytic moves ("Thus, we provide no further analysis"). Hedges wrap interpretation, not the numbers: "suggests", "implies", "likely", "could be". Before a number, the paper usually states the setup ("experiments run at Location A that elicited predominantly a 14 DRC"). After a number, it gives a reading ("This suggests that at 617 bytes the IP packet size is too big").
- Number load: numbers live mostly in prose and in figure/table pointers; the tables carry the raw DRC counts (Table IV) and the captions carry the few precise values (Figure 9). A typical results sentence carries 2 to 3 numbers. The most number-dense prose sentence is [P44] "DRC 3 with 1024 bit EV-DO packets has 113 packets complete in slot 1 and 17 in slot 2" (about six numeric values in one sentence). Numbers per 100 words are about 4 in Section V and 1 or 2 in the abstract and introduction.
- Numbers as digits everywhere (1, 2, 3, 14, 1500 bytes), and numbers in words only at sentence start or in "Three" / "three distinct" phrases ("three distinct IP packet sizes").

## C. Characteristic words

1. Although - "Although service providers may have built additional network infrastructure" [P11]
2. While (concessive) - "While the authors do not comment on the difference" [P9]
3. Since (causal, sentence-initial) - "Since the sniffer receives no information when the Aircard goes dormant" [P21]
4. However - "However, historically, bandwidth estimation explorations have only considered" [P3]
5. Thus - "Thus, we provide no further analysis of performance based on SINR." [P28]
6. Namely - "Namely, an observed mismatch in byte count between the application layer and the EV-DO layer" [P23]
7. Generally - "Generally, a more stable DRC distribution should yield steadier streaming data rates" [P29]
8. Overall - "Overall, the results offer a practical instance of an AT-side perspective" [P26]
9. In contrast - "In contrast, in some cases, particularly for higher DRCs, none of the packets are received" [P53]
10. For example - "For example, Castellanos et al. [2] compare three bandwidth estimation tools" [P9]
11. Despite - "Despite the difference between observed achievable throughput" [P12]
12. Suggests / suggesting - "The bursty nature of the packet drops suggests queue management" [P46]
13. Implies - "Figure 7 implies the EV-DO header is 24 bytes." [P34]
14. May / could (hedge) - "These route changes, and not the EV-DO link, could be the cause of the out-of-order packets" [P43]
15. Likely - "The timing clusters observed are likely due to distinct buffering schemes" [P39]
16. Relatively - "stays relatively steady for several minutes at a time" [P12]
17. Significantly - "the packet interarrival times are significantly affected by the operating system" [P38]
18. Approximately - "steady regions of 1000+ time slots (approximately 1.5 seconds)" [P31]
19. Preliminary - "The next experiments offer a preliminary view of packet dispersion in EV-DO networks." [P37]
20. A little (hedged degree) - "though at DRC 10 the PER is a little higher" [P45]

Other hedge and reporting phrases in the paper: "perhaps employing an algorithm such as" [P46], "seems to increase less" [P35], "appears to vary" [P50], "the authors do not comment" [P9].

## D. Against the reference profiles

- Paragraph (70 words, 3.1 sentences) | matches both (rough) | paragraphs run about 70 to 90 words and 2 to 4 sentences; for example [P9] has five sentences and [P41] is a fragment.
- One-sentence paragraphs (20% / 24%) | matches neither | only about 4 of 55 (about 7%): [P2], [P6], [P8], [P55].
- "we" per 1k words (2.8 / 3.26) | matches neither | about 1 per 1k, below both: "Thus, we provide no further analysis" [P28].
- "our" per 1k words (5.07 / 3.98) | matches advisor (closer, weakly) | about 2 per 1k: "To the best of our knowledge" [P7].
- Past-tense verb share (0.174 / 0.0785) | matches advisor | past tense is rare; "routing changes occurred" [P43], dated runs "between May and November 2011" [P24].
- Present-tense verb share (0.306 / 0.364) | matches advisor | "Figure 11 plots the CDF" [P40], "the bulk of PERs around 0.20" [P40].
- Related work tense (past / present) | matches advisor | "Castellanos et al. [2] compare three bandwidth estimation tools" [P9].
- Own earlier work (third person or passive / third person) | matches advisor | "Claypool et al. [5] compare TCP throughput with the bandwidth estimation results" [P9].
- Hedges per 1k (9.6 / 12.0) | matches neither | about 7 per 1k, below both: "may not yield ubiquitously representative results" [P26].
- Subordinator-initial sentences (2.7% / 5.1%) | matches neither | about 7% (rough), above both: "Although the DRC fluctuates" [P28].
- Transition-initial sentences (2.6% / 4.4%) | matches advisor (weakly) | about 6 to 8% (rough): "However, previous mobile network data" [P26], "Thus, any application-level packet dispersion" [P39].
- "since" per 1k (0.15 / 1.04) | matches neither | about 0.5 per 1k (2 or 3 uses): "Since the sniffer receives no information" [P21].
- "while" per 1k (2.65 / 2.21) | matches both | about 2 per 1k: "While a PF scheduler tends to improve overall system throughput" [P18].
- Citation rate per 1k (4.7 / 6.2) | matches advisor | about 7 per 1k (rough count of bracketed citations): "[5] observes TCP throughput being in the 300 to 350 kbps range" [P11].
- Oxford comma share (86% / 68%) | matches neither | about 2 of 9 three-plus lists use it: "packet loss pattern and queue management" [P1] (no comma) versus "Location C, 441 kbps for Location B, and 813 kbps" [P32] (comma).
- Spaced units ("25 ms") per 1k (9.6 / 3.4) | matches student | about 8 per 1k: "1 millisecond" [P38], "100 kbps" [P42], "5 seconds" [P31].
- "ms" per 1k / "milliseconds" per 1k (3.19 / 0.27 and 0.92 / 0.55) | matches neither | "ms" never used; "milliseconds" about 2 per 1k: "1.667 milliseconds" [P30].
- Decimals per 1k (5.9 / 3.7) | matches advisor (weakly) | about 2 to 3 per 1k: "0.04% of all 379198 packets" [P42].
- Person noun (players / users) | matches advisor (weakly) | "users" appears 2 or 3 times ("EV-DO users" [P1], "number of users" [P11]); devices are mostly "clients" and "end hosts" ("mobile wireless clients" [P20]).
- Descriptives ((M = 21.6, SD = 5.5) / M=3.9, SD=1.1) | matches neither | no M (SD) pairs; "The average throughputs are: 285 kbps for Location C" [P32].
- Effect sizes (dz with Bonferroni / none) | matches advisor | no tests or effect sizes; variability reported as "the coefficient of variation ... is approximately 1" (Fig. 6 text).
- Caption style (fragment with final period / 2-9-word noun phrase, no final period) | matches advisor | "Fig. 4. CDF of DRCs", "Fig. 6. Standard deviation versus sampling interval" (no final periods, 4 to 7 words).
- Definition before use (inside the figure paragraph / separate sentence) | matches student | [P30] "referred to as ”steady region” in the rest of the text" sits inside the figure paragraph, though [P13] also gives a separate definition sentence.
- Roadmap (one sentence, semicolon-joined) | matches both | [P6] "The paper is organized as follows: Section II provides an overview...; Section III introduces EV-DO networks".
- Method sentence about the design | matches neither | [P20] "Our EV-DO experiments utilized a laptop"; [P35] "experiments with three distinct IP packet sizes ... are conducted" (passive).
- Conclusion future work ("Future work could ..." / "Our future work is to ...") | matches advisor (partly) | [P48] "both areas of our future work" and [P55] "Possible future work includes more measurements" (neither template exactly).
- Numbers per 100 words (3.7 / 3.1) | matches student (rough) | about 4 per 100 words in Section V; 1 or 2 per 100 in the abstract and introduction.

## E. If a writer with the student's habits imitated this paper

1. Adding "we" and "our" throughout. This paper says "This paper provides" and "Our EV-DO experiments utilized", and passive "experiments ... are run". Use the paper's own noun, or a passive method sentence, and keep "we" to analytic moves like [P28] "Thus, we provide no further analysis."
2. Writing "ms" and "25 ms". This paper spells out "milliseconds" (about 2 per 1k) and never writes "ms", but does space units: "1 millisecond", "100 kbps", "3 seconds". Match the spelled-out unit and keep the space.
3. Using past tense for prior work or for findings ("Castellanos et al. found", "the PER was"). This paper uses present tense for cited work ("[5] observes") and for results ("Figure 11 plots"); past only for dated runs and events.
4. Hedging every claim with a bare "may". This paper pairs hedges with a reason or a figure: "These route changes ... could be the cause" [P43], and reserves flat statements for things it measured ("DRC 14 packets have 24-byte headers" [P50]).
5. Ending lists with an Oxford comma by default. This paper mostly drops it in verbal lists ("packet interarrival time, packet loss pattern and queue management" [P1]) but keeps it in value triples with "and" ("285 kbps for Location C, 441 kbps for Location B, and 813 kbps for Location A" [P32]).
6. Writing full-sentence captions with final periods, and defining terms only in the body. This paper's captions are noun-phrase fragments with no final period ("Fig. 4. CDF of DRCs"), and the caption text is itself a reading ("Both cases yield nearly a full-range of DRC values").
7. Opening paragraphs with short punchy sentences and a "Key" or "Crucially" frame. This paper keeps its sentences long and layered with "Although", "While", "Since", and parenthesised examples, and uses a single long sentence for motivation ([P2]).
8. Calling test subjects "users" or "players". This paper's units are devices: "clients", "end hosts", "ATs", "end device". Only "users" appears for the subscriber population ("EV-DO users" [P1]).

## F. Register and word choice

Academic vocabulary (formal word where a plainer one exists):
1. obfuscate (for "hide") - "often obfuscate EV-DO network behavior" [P5]
2. ascertain (for "find out") - "may not be able to ascertain EV-DO packet arrivals accurately" [P39]
3. elicited (for "produced") - "experiments run at Location A that elicited predominantly a 14 DRC" [P33]
4. utilized (for "used") - "Our EV-DO experiments utilized a laptop" [P20]
5. implies (for "shows") - "Figure 7 implies the EV-DO header is 24 bytes." [P34]
6. fueled (for "driven") - "has fueled the pressure for cellular network providers" [P2]
7. ubiquitously (for "widely") - "may not yield ubiquitously representative results" [P26]
8. prevalent (for "common") - "early completion is prevalent for low DRCs" [P44]
9. subsequent (for "next") - "the subsequent EV-DO packet sent" [P22]
10. facilitate (for "help") - "these low-level characteristics facilitate the development of an EV-DO simulator" [P4]
11. exhibit (for "show") - "exhibit different properties" [P11]
12. Additionally (for "also") - "Additionally, there is evidence of EV-DO packet loss" [P23]
13. Namely (for "specifically") - "Namely, an observed mismatch in byte count" [P23]
14. wide-spread (for "common") - "Though wide-spread in deployment" [P48]
15. in correspondence to (for "in response to") - "In correspondence to the doubling of IP packets sending rate" [P35]

Nominal style (nominalizations, verbatim):
1. "packet fragmentation occurs within EV-DO" [P33]
2. "bandwidth estimation techniques" [P4]
3. "high variability in transmission rates" [P10]
4. "queue management" [P46]
5. "DRC steadiness" [P30]
6. "the throughput variability observed" [P11]
7. "the increased density of the EV-DO user population" [P11]
8. "Despite the difference between observed achievable throughput" [P12]

Plain spots (deliberately plain or conversational):
1. "human intervention was required to repeat runs" [P22]
2. "At high sending rate, EV-DO combines IP packet to help keep overhead low." [P36] (plain verb, plain purpose clause)
3. "losses tend to be bursty" [P52]

Verbs:
(a) What the study or authors do (top 10 with the four most typical quoted): presents ("This paper presents measurement studies" [P4]), provides, examined ("are examined over a range of IP packet sizes" [P33]), compare ("Castellanos et al. [2] compare" [P9]), utilized, conducted, run, sent, measured, investigate.
(b) What the data show (top 10): show, demonstrate ("The graphs demonstrate that" [P38]), suggests ("suggests queue management" [P46]), implies ("Figure 7 implies" [P34]), exhibit ("exhibits an increasing trend" [P45]), observed, remain, stays, reported, appears.

One-sentence fingerprint (five sentences a reader would most easily recognize this author by):
1. "For the stationary AT, over half the time the DRC stays in steady regions of 1000+ time slots (approximately 1.5 seconds)" [P31]
2. "Although the DRC fluctuates among 2, 3, and 5, there is no visual correlation between SINR and DRC over this time scale." [P28]
3. "While the authors do not comment on the difference, the result shows npath does not estimate the achievable throughput accurately." [P9]
4. "All losses are in bursts of 3 or more packets, with most losses in bursts 400-1000 packets in a row." [P46]
5. "We are aware that the limited scale of our experiments may not yield ubiquitously representative results." [P26]
