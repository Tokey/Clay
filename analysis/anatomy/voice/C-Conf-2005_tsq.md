# Voice: Traffic Sensitive Active Queue Management (C-Conf-2005_tsq)
claypool_first | 2005 | Proceedings of the 8th IEEE Global Internet Symposium

Counts below are rough (read by hand, not computed). Paragraph IDs are the [P#] tags in the deep-read text.

## A. Section by section

### Abstract
- Moves in order:
  - Problem: delay-sensitive apps trade throughput for delay, but all packets get the same best-effort service [P1].
  - Gap: the Internet does not let an application choose its delay or throughput [P1].
  - Contribution: names the mechanism (TSQ) and says what it does for delay- and throughput-sensitive apps [P1].
  - Second contribution: quality metrics for typical apps [P1].
  - Close: results are hedged ("suggest") and the design claim is "without complicated traffic monitoring or policing" [P1].
- Sentence shapes: about 5 sentences, all long (roughly 25-30 words). Openers are noun phrases ("Delay sensitive applications, such as voice over IP and network games, ...") or "This paper presents ...". Present tense throughout. One inverted opener ("Also contributed are quality metrics ...").
- Templates:
  - "{Problem applications}, such as {examples}, often sacrifice {resource A} for {benefit} to obtain better quality."
  - "This paper presents a new {mechanism name}, that provides {benefit} for {group A} and {benefit} for {group B}."
  - "Experiments suggest {system}'s benefits to {outcome} along with {retained property}."
- Quotes:
  - "often sacrifice throughput for lower delay to obtain better quality" [P1]
  - "Experiments suggest TSQ’s benefits to performance" [P1]

### Introduction (includes related work, P3-P4)
- Moves in order:
  - Context: emerging apps have stricter delay than loss limits; repair techniques hide losses, so delay is the main problem [P2].
  - Gap statement: "the current Internet does not support per application Quality of Service (QoS)" [P2].
  - Related work critique, class-based schemes: ABE, CBT and ChIPS are named with a bracketed number, then faulted for fixed classes [P3].
  - Related work critique, DiffServ/IntServ: complexity, scalability, per-flow signaling [P4].
  - Related work, one-sentence scheme summary and its gap ("does not consider the delay-sensitivity demands") [P4].
  - Contribution statement, split across [P5] and [P6] (the sentence breaks at "the" / "Traffic Sensitive QoS Controller").
  - Mechanism summary: delay hints, cut-in-line, drop probability, in one paragraph [P6].
  - Generality and contributions list [P7].
  - Roadmap, one sentence with semicolons [P8].
- Sentence shapes: openers are "Emerging applications such as ...", "Unfortunately, ...", "Moreover, ...", "Approaches such as CBT [20] ..." Present tense for prior work ("provides", "propose"). Long sentences with several bracketed citations. Transition-initial openers are frequent ("Unfortunately" x4, "Thus" and "Similarly" in P3).
- Templates:
  - "{Emerging applications}, unlike traditional applications, have more stringent {constraint A} than {constraint B}."
  - "{Prior system} [{n}] provides {feature} for {class}, but {limitation}."
  - "{Author} and {Author}[{n}] propose a related approach using {method}, whereby {effect}."
  - "However, this scheme does not consider {missing factor} that are important for {outcome}."
- Quotes:
  - "Unfortunately, the DiffServ architecture is very complicated" [P4]
  - "Liao and Campbell[16] propose a related approach" [P4]
  - "leaving end-to-end delays as the major impediment to acceptable quality" [P2]

### Related work
- Absent as its own section. Prior work sits in the introduction, [P3]-[P4].

### Methodology: II. Application quality metrics
- Moves in order:
  - Method claim: quality functions built on earlier work, defined as delay quality and throughput quality [P9].
  - Definition: the overall metric is the minimum of the two, followed by a colon and an equation [P9].
  - Definition of the scale: value 1 is best, 0 is useless [P10].
  - Per-application subsections (audio, file transfer): each gives a cited basis, a quality curve, and an equation [P11]-[P16].
- Sentence shapes: "we have devised quality functions" (present perfect, active). Definitions use "is a normalized metric such that ...". Paragraph-level equations are introduced with a colon.
- Templates:
  - "Utilizing previous work [{n}], [{n}], we have devised quality functions for {apps} in terms of {variable A} and {variable B}."
  - "{Metric} is a normalized metric such that a value of 1 represents {best case} and 0 represents {worst case}."
  - "{Application} is {sensitivity} to {factor}, so {quality claim}."
- Quotes:
  - "we have devised quality functions for several applications" [P9]
  - "a value of 1 represents the maximum quality that the application can receive" [P10]

### Methodology: III. TSQ mechanism
- Moves in order:
  - Summary: TSQ works with most AQMs and trades queue delay against drop probability [P17]-[P18].
  - Delay hints: the app marks each packet with a hint, low for delay-sensitive [P19]-[P20].
  - Cut-in-line: the problem (starvation) is stated before the fix [P21].
  - Weighted insertion: definition of the drain time inline with its first use [P22].
  - Weight formula and its properties (starvation guard, tie order) [P23].
  - Complexity note in one sentence [P24].
  - Drop probability: rationale, then a TCP throughput model cited to [19], then the derived rule [P25]-[P28].
  - Parameter choice and its effect, with the setting used in the experiments [P29].
- Sentence shapes: "Applications ... need to provide ..." and "TSQ adjusts ..." (system as subject). Present tense for the design. Reasons come after results with "Since" or "Hence". Parentheses hold symbol names: "drain time (td)", "(p)".
- Templates:
  - "{Mechanism} provides {benefit} by {action} based on {per-packet tag}."
  - "Since {reason}, {system} compensates by {adjustment} for those packets."
  - "To avoid {problem}, the {mechanism} is implemented by using {technique}."
  - "{Parameter} is kept as a constant, but is typically between {range} for many {things} [{n}]."
- Quotes:
  - "To avoid starvation, the TSQ cut-in-line mechanism is implemented by using a weighted insertion into the queue" [P22]
  - "Since some packets can have a decreased queuing delay by cutting in line, TSQ compensates" [P27]

### Methodology: IV. Experiments (setup, P30-P31)
- Moves in order:
  - Base AQM: PI described in two sentences, then "We implemented TSQ over" it [P30].
  - Simulator and topology in one paragraph with a figure reference [P31].
  - Parameter list inline with symbols and values [P31].
- Sentence shapes: first-person active past for what the authors did ("We implemented ...", "All implementation and experiments were done in ..."). Present tense for the design. Setup numbers are given as numerals with units.
- Templates:
  - "We implemented {system} over an existing {base technique} ({acronym})."
  - "{Figure} shows the generic network topology for all experiments."
  - "{Parameter} is configured with the values recommended in [{n}]: {symbol} = {value}."
- Quotes:
  - "We implemented TSQ over an existing Active Queue Management (AQM) technique" [P30]
  - "All implementation and experiments were done in the Network Simulator (NS-2)." [P31]

### Results: IV-A Audio quality (P32-P35)
- Moves in order:
  - Scenario: one audio flow against bulk TCP transfers; video case deferred to [3] [P32].
  - Run setup: flow counts, delay hints, simulated duration, sweep over hints [P33].
  - Queue-delay CDF, read in one sentence per hint [P34 opens with a caption fragment].
  - Inference from the CDF: "Hence, for delay sensitive applications an AQM with TSQ can provide a lower average queuing delay" [P34].
  - Quality model applied to throughput and delay, with a figure reference [P35].
  - Trade-off read: delay quality up, throughput quality down, with "In other words" restatement [P35].
  - Best-hint value and no-TSQ baseline, both as numbers in one sentence [P35].
- Sentence shapes: setup in past or passive ("is evaluated", "is run", "was"). Findings in present. Inferences open with "Hence" or "Thus". Results are stated plainly, not hedged.
- Templates:
  - "{Figure} shows the {metric A} and {metric B} of the {flow} with different {parameter}."
  - "{Metric} improves with a decrease in {parameter}, while {other metric} decreases."
  - "In other words, as {actor} indicates {preference}, {system} enables it to {action} more."
  - "Thus, the {app} gets its best overall quality ({value}) at {parameter value}."
- Quotes:
  - "The median queuing delay is lower for the lower delay hints" [P34]
  - "Figure 5 (left) shows the delay quality and throughput quality of the audio flow" [P35]

### Results: IV-B Mixed traffic (P36-P38)
- Moves in order:
  - Design: same setup, vary the share of audio versus file transfer flows, with a semicolon list of mixes [P36].
  - Normalization: average quality divided by the no-TSQ baseline, then the meaning of 1, above 1 and below 1 [P37].
  - Result by app type, with a trend sentence and a "However" turn [P38].
  - Global claim: "Thus, TSQ provides better or equal quality" for both app types [P38].
- Sentence shapes: long setup sentences with a numbered list in running text. The reading rule is given as a conditional ("If ... then ..."; "Conversely, if ..."). Claims are stated flatly.
- Templates:
  - "The {mix} include: {n} {type} flow, {n} {type} flows; {n} {type}, {n} {type}."
  - "If an application receives {better outcome} when {system} is enabled, then its normalized quality is {comparison} 1."
  - "However, as the number of {type} flows increases beyond {threshold}, the {metric} starts gradually decreasing."
- Quotes:
  - "If an application receives better QoS when TSQ is enabled, then its normalized quality is greater than 1" [P37]
  - "as the number of audio conference flows increases beyond 25 percent" [P38]

### Absent sections
- Discussion: absent. Results are read in place.
- Limitations: absent. The paper has no limitations paragraph.

### Conclusion and future work (V, P39)
- Moves in order:
  - Restatement: "This paper presents TSQ" with a noun-phrase apposition [P39].
  - Strength claim with the metric named: "Our evaluation ... demonstrates that TSQ can significantly improve" [P39].
  - Future work as a "potential research area" with a concrete example [P39].
  - Future work using "could", then one more option [P39].
- Sentence shapes: one paragraph, four sentences, present for the claims and "could" for future work. The "Our evaluation" sentence is a single long sentence with the metric named before the claim.
- Templates:
  - "This paper presents {system}, a {descriptive apposition}, that responds to {varying requirement}."
  - "One potential research area is {future area} for more {objects}."
  - "Future work could also include {future action} by {means}."
- Quotes:
  - "Future work could also include building applications to take advantage of TSQ" [P39]
  - "One potential research area is developing quality metrics for more Internet applications" [P39]

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure and its panel in parentheses: "Figure 5 (left) shows the delay quality and throughput quality of the audio flow with different delay hints." [P35]
  2. State the trend in one sentence with "improves" / "decreases", then give the mechanism in one sentence ("as the application indicates its preference ... enables it to 'cut' in line more").
  3. Restate in plain words with "In other words" [P35, P37].
  4. Give the key value in parentheses and the baseline in the next sentence [P35].
  - Second example, from a caption: "As is evident from the figure, the median throughput decreases as the delay hint decreases." (Fig. 4 right)
- Formats used (each once):
  - Two-decimal values with a leading zero, in parentheses: "(a 0.90)" [P35].
  - Bare decimals in prose: "overall quality of 0.73" [P35].
  - Percent written out: "beyond 25 percent" [P38].
  - Counts as numerals with a noun: "1 audio conference flow, 99 file transfer flows" [P36].
  - Ranges with a hyphen and unit: "150-400 ms" (Section II, [P11]).
  - Symbols with spaces: "N = 100" [P33].
  - Unit spacing: "64 Kbps", "15 Mbps", "100 seconds" (no hyphen, space before unit).
- Tense, person and hedging in results: setup is past or passive ("was run", "is evaluated"); findings are present ("improves", "decreases", "is greater than 1"). Authors appear as "we" only for the design and for "In our experiments" style remarks, not in the findings. Hedging is light: the only hedge is "suggest" in the abstract and conclusion; inside results the claim is flat ("TSQ provides better or equal quality"). Before a number, the sentence names what is measured. After a number, the paper gives the meaning ("Thus", "In other words").
- Number load: values live almost entirely in prose. There are no tables and no statistical tests. Figures carry the curves. A typical results sentence holds 2-3 numbers. The densest sentence in the text is [P33]: "The number of flows N = 100, with 99 TCP based FTP bulk transfer flows that are not delay sensitive and so provide the maximum delay hint of 16, and 1 audio conference flow simulated as a TCP-friendly source sending data at a rate of 128 Kbps." (five numbers in one sentence)

## C. Characteristic words
1. Thus (sentence opener, about 8 uses): "Thus, the audio conference gets its best overall quality" [P35].
2. Hence (about 4 uses): "Hence, TSQ increases the drop probability for packets" [P25].
3. However (about 4 uses): "However, as the number of audio conference flows increases" [P38].
4. Unfortunately (4 uses, mostly in the introduction): "Unfortunately, the DiffServ architecture is very complicated" [P4].
5. Since (about 5 sentence-initial uses): "Since, in our experiments, delays are all less than 1000 ms" [P14].
6. In other words (3 uses): "In other words, the normalized quality of an application" [P37].
7. Conversely (restatement of the opposite case): "Conversely, if an application receives lower quality" [P37].
8. Note, too, (conversational aside): "Note, too, that since the weight of the current packet includes the drain time" [P23].
9. Again (repetition marker): "Again, for all traffic mixes, the normalized file transfer quality" [P38].
10. Typically (generic claim): "Applications such as interactive multimedia and network games will typically provide low delay hints" [P19].
11. Generally (qualifier on a mechanism): "will generally be queued towards the front of the queue" [P21].
12. Approximate (for an estimate): "the approximate steady state throughput T of a TCP flow" [P26].
13. Relatively (softener): "Audio conferences are relatively sensitive to increased delays" [P11].
14. Potential (research area): "One potential research area is developing quality metrics" [P39].
15. Suggest / suggests (hedged finding): "Evaluation results suggest that TSQ with PI provides better quality" [P7].
16. Almost entirely (intensifier): "depends almost entirely on the throughput that it can get" [P15].
17. Greatly (intensifier in a negative): "does not greatly reduce quality" [P12].
18. Appropriate (justification): "This is appropriate because 4 Kbps is the lowest codec rate" [P12].
19. Dropped / gets dropped (a plain loss verb): "the audio flow gets dropped with a higher probability" [P35].
20. Proportionately (a scaling adverb): "TSQ proportionately increases the drop probability" [P6].

Note: word choice is plain at the sentence level; the connectives carry most of the argument.

## D. Against the reference profiles
Sample is one paper, so these are rough.
- Mean sentence length | matches neither | long, roughly 25-30 words; e.g. "To avoid starvation, the TSQ cut-in-line mechanism is implemented by using a weighted insertion into the queue" [P22] (about 20 words, but many sentences run past 30)
- Short sentences (share) | matches neither | about 5% (below both)
- Paragraph | matches neither | about 80-85 words, about 4 sentences; P6 has 8 sentences
- One-sentence paragraphs | matches student | about 12% (P8, P10, P14); nearer 20% than 24%
- "we" per 1k words | matches neither | about 1-2; "we have devised", "we call", "we use", "We propose" (below both)
- "our" per 1k words | matches neither | about 2; "In our current implementation of TSQ" (below both)
- Hedges per 1k | matches neither | about 4-5; "suggest", "typically", "generally", "may", "could" (below both)
- Subordinator-initial sentences | matches advisor | about 5%; "Since some packets can have a decreased queuing delay" [P27]
- Transition-initial sentences | matches neither | about 12%, far above both; "Thus", "Hence", "However" openers in most sections
- "since" per 1k | matches advisor | about 1.5; six uses (P6, P14, P21, P23, P27, P29)
- "while" per 1k | matches neither | about 1; "while a reduction in throughput below 64 Kbps does" [P12]
- Citation rate per 1k | matches advisor | about 7-8; e.g. "[9] suggests that audio conference quality" [P11]
- Oxford comma share | matches neither | about 1 in 6 serial lists; "interactive audio, interactive video and file transfer" [P7] (no comma)
- Spaced units ("25 ms") per 1k | matches student | about 7; "150 ms", "64 Kbps", "10 Mbps"
- "ms" per 1k / "milliseconds" per 1k | matches student | "ms" about 3.5; "milliseconds" 0
- Decimals per 1k | matches advisor | about 3-4; "(a 0.90)", "0.73", "0.83"
- Headline N | matches neither | numerals for counts: "99 file transfer flows" [P36]; no headline participant count
- Descriptives | matches neither | no M or SD anywhere; medians and normalized means only
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | "Fig. 2. TSQ Algorithm" (no final period); "Fig. 3. Network Topology." is the exception
- Definition before use | matches neither | mixed: "we call this queuing delay the drain time (td)" [P22] is inline; "Q(d, T) is a normalized metric" [P10] is a separate sentence
- Conclusion future work | matches student | "Future work could also include building applications" [P39]
- Roadmap | matches both | one sentence, semicolon-joined: "Section II presents ...; Section III discusses ..." [P8]
- Method sentence about the design | matches student | "We implemented TSQ over an existing Active Queue Management (AQM) technique" [P30]
- Nominalizations per 1k words | matches neither | about 25-35 (below both); "quality", "sensitivity", "application" dominate
- Numbers per 100 words | matches student | about 3-4; the setup paragraphs run denser
- Related work tense | matches advisor | present: "Liao and Campbell[16] propose"; "[9] suggests that" [P11]
- Own earlier work | matches student | passive and third person: "but can be found in [3]" [P32]; "has been evaluated" [P7]

## E. If a writer with the student's habits imitated this paper
1. Overusing "our" and "we" as sentence subjects. This paper uses the system as subject ("TSQ provides", "TSQ adjusts") and keeps "we" for the design and a few asides. Keep "we" to design steps and the odd "our experiments".
2. Writing prior work in past tense ("Liao and Campbell found", "ABE showed"). Here it is present: "Liao and Campbell[16] propose ..." and "[9] suggests that ...".
3. Adding a serial comma to every list. Here most lists have none: "interactive audio, interactive video and file transfer" [P7]. Only one list in the text uses it: "RED [8], Blue [7], PI [12], and SFC [10]" [P7].
4. Using too few connective openers. This paper opens about 1 sentence in 8 with "Thus", "Hence" or "However". Use them to chain the argument, as in "Thus, the audio conference gets its best overall quality" [P35].
5. Writing full-sentence captions with final periods. The paper uses short noun-phrase captions ("Fig. 2. TSQ Algorithm"), and it puts reading guidance in the body text, not the caption.
6. Reporting descriptives and effect sizes (M, SD, dz, Bonferroni). This paper reports medians, CDF curves and normalized ratios, with no tests and no SD.
7. Writing "players" or "users" as the actor. The paper uses "applications", "flows" and "sources" as actors and does not name people.
8. Adding a Discussion or Limitations section. This paper has neither. Results are read in place and the conclusion is one paragraph.

## F. Register and word choice
- Academic vocabulary (plainer word in brackets):
  - "Utilizing previous work" [P9] (using)
  - "TSQ accommodates delay-sensitive applications" [P17] (serves)
  - "retention of the current best-effort Internet environment" [P1] (keeping)
  - "not penalizing the throughput" [P17] (hurting)
  - "the major impediment to acceptable quality" [P2] (obstacle)
  - "we have devised quality functions" [P9] (made)
  - "a quality of 1 is attained from a throughput" [P15] (reached)
  - "Figure 4 (left) depicts a cumulative density function" [caption] (shows)
  - "Figure 1 (left) utilizes these results to graph" [caption] (uses)
  - "whereupon the delay hint of the audio flow is changed" [P33] (then)
  - "which implies that there is less variation" [P34] (means)
  - "Our evaluation ... demonstrates that TSQ" [P39] (shows)
  - "TSQ proportionately increases the drop probability" [P6] (in proportion to)
  - "may cause starvation of packets" [P21] (going unserved)
  - "apriori adaptation scripts" [P4] (prior, pre-set)
- Nominal style (noun-heavy, verbatim):
  - "many AQM techniques produce an aggregate drop probability" [P25]
  - "the delay-sensitivity demands that are important for the quality" [P4]
  - "a measure of their sensitivity to delay" [P19]
  - "a weighted insertion into the queue" [P22]
  - "All implementation and experiments" [P31]
  - "TSQ’s benefits to performance" [P1]
  - "the quality requirements of a file transfer" [P15]
  - "The increase in drop probability is related to the reduction in queuing delay" [P25]
- Plain spots (deliberately plain or conversational):
  - "an application which can tolerate some delay that chooses the maximum delay hint of 16" [P20]
  - "Note, too, that since the weight of the current packet" [P23]
  - "Again, for all traffic mixes, the normalized file transfer quality" [P38]
- Verbs:
  - (a) what the study or authors do: presents, propose, implemented, describes, devised
  - (b) what the data show: suggest, shows, implies, demonstrates, improves
  - Typical quotes: "This paper presents TSQ" [P39]; "We propose that a file transfer application has maximum quality" [P15]; "Experiments suggest TSQ’s benefits" [P1]; "Figure 5 (left) shows the delay quality" [P35]
- One-sentence fingerprint (verbatim):
  1. "Unfortunately, the current Internet does not support per application Quality of Service (QoS)." [P2]
  2. "Hence, for delay sensitive applications an AQM with TSQ can provide a lower average queuing delay" [P34]
  3. "Thus, the audio conference gets its best overall quality (a 0.90) at a delay hint of 6." [P35]
  4. "In other words, the normalized quality of an application when TSQ is switched off is 1." [P37]
  5. "Conversely, if an application receives lower quality when TSQ is enabled, then its normalized quality is less than 1." [P37]
