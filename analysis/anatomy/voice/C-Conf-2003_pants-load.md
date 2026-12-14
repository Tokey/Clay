# Voice: Performance Evaluation of Load Sharing Policies with PANTS on Beowulf Cluster (C-Conf-2003_pants-load)
claypool_lab | 2003 | Proceedings of the ClusterWorld Conference

Counts are rough (about 44 numbered paragraphs, roughly 170 sentences). Heading tags in the source are unreliable: 2.1 and 3.1 are tagged [abstract] but are method text, so they are treated as methodology.

## A. Section by section

### Abstract [P1]
- Moves in order: (1) framing: Beowulf clusters enable distributed computation; (2) gap: transparency is still needed; (3) system: PANTS is named with its properties; (4) prior limit: the old load index used only CPU; (5) contribution: "In this work, we examine PANTS" and four activities; (6) headline result as a ratio.
- Sentence shapes: 7 sentences, mostly 20 to 30 words. Opens with a noun phrase ("Powerful, low-cost clusters...") or a subordinator ("While CPU usage is the typical metric..."). Present perfect for the field, present for the system, past for the prior version. Active "we" for the contribution; one sentence chains four verbs.
- Templates:
  - "In this work, we examine {system} in the context of {area}, build {artifacts}, develop {tests}, and evaluate performance."
  - "We find our {metric} can reduce {quantity} by {fraction} of the time of the original {baseline}."
  - "While {common practice} typically {does X}, there is still a need for {goal}."
- Quotes:
  - "In this work, we examine PANTS in the context of load distribution algorithms" [P1]
  - "We find our load indices can reduce workload running times by 1/2 of the time of the original PANTS indices." [P1]
  - "The system employs a fault-tolerant communication architecture based on multicast communication" [P1]

### Introduction
absent as a section; framing sits in the abstract and the opening of 2.1.

### Related work
absent as a heading; prior work is cited inline in 2.1 and 2.2.
- Moves in order: (1) survey pointer [P2]; (2) adoption of a cited design [P2, P5]; (3) cited compatibility study [P12].
- Sentence shapes: present perfect passive for the field; "Research has also been completed [STW01] which demonstrated..." is past tense, passive subject. Never "[Author] found" as the main verb. Citations are bare alpha labels at the end of the clause.
- Templates:
  - "Many {area} algorithms have been proposed; there is a summary in [{cite}]."
  - "We have implemented a variation of the {technique} proposed in [{cite}]."
  - "Research has also been completed [{cite}] which demonstrated that {system} is compatible with {tool}."
- Quotes:
  - "Many loaddistribution algorithms for distributed systems have been proposed; there is a summary in [FW95]." [P2]
  - "The actual implementation is a variation of the multi-leader policy described in [FW95] and implemented in [DHV00]." [P5]

### Methodology or system (Sections 2.1 to 3.3)
- Moves in order: 2.1 (P2 to P7): problem, roles, availability and faults, design rationale against broadcast, modification and its cost, old CPU measure. 2.2 (P8 to P12): components, multicast daemon, LD_PRELOAD interception, migration decision flow, cited compatibility and its transparency cost. 2.3 (P13 to P15): hardware, software and NFS setup with a cited pointer, new metric set. 3.1 (P16 to P17): metric list, threshold rule. 3.2 (P18 to P23): micro benchmark purpose, design, logging, CPU, I/O and memory specs. 3.3 (P24 to P28): application choice, required modifications, setup, baseline thresholds.
- Sentence shapes: long, 25 to 35 words, with embedded lists and parenthetical explanations. Opens with "The {noun} ...", a subordinator ("When programs call...", "If a node...", "Because PANTS works by...", "Since CPU usage..."), or "Using ..." Passive for procedures: "These numbers are read from /proc/stat", "The micro benchmarks were run on unloaded systems". Active "we" only for the authors' own actions ("we implemented", "we use", "we marked"). Present for how the system works, past for what was done to it.
- Templates:
  - "The {test} consists of a parent process that spawns {N} child processes at {interval} intervals."
  - "{Term} is the term used to describe the act of {action}."
  - "When {event}, {component} {verb}s {object} to {purpose}."
  - "{Component} is composed of {N} major software components, the {A} and {B}."
- Quotes:
  - "The CPU test consists of a parent process that spawns four child processes at five minute intervals." [P21]
  - "Because PANTS works by relocating processes before executing them, these benchmarks start a number of processes on one node" [P19]
  - "Several user-defined bits within the flag area of the ELF binary's header signal whether the process should be migrated." [P11]

### Results or analysis (Sections 4.1 and 4.2)
- Moves in order: (4.1) baseline note [P29]; CPU benchmark [P30]; memory benchmark without then with the metric [P31 to P32]; disk benchmark without then with the threshold [P33 to P34]. (4.2) five compile variants [P35]; default-policy behaviour with figure pointers [P36]; new-policy result with a figure range [P37].
- Sentence shapes: past tense for what happened in a run ("was spawned", "stayed", "became unavailable"); present for what a figure shows. Events chain with "which": "The second process was passed to another node, which immediately became unavailable." Numbers follow a cause clause: "The parent node never became unavailable, as CPU utilization stayed around 7%." Hedges qualify rather than claim: "rarely", "approximately", "fairly", "around".
- Templates:
  - "The {run} displayed the typical behavior of the {system}."
  - "The {metric} was then enabled for the {run} run, with the threshold set at {value}."
  - "{Condition} rarely goes above {threshold}, and only at these times {event}."
  - "In Figure {N}, we compare the average {measure} for each {condition}."
- Quotes:
  - "The CPU benchmark displayed the typical behavior of the PANTSD system." [P30]
  - "The parent node never became unavailable, as CPU utilization stayed around 7%." [P31]
  - "Five compile times were averaged to obtain the results shown." [P35]

### Discussion
- Moves in order: (1) oddity framed as expected, I/O and memory averages fell under the new policy [P38]; (2) explanation by hardware difference [P38]; (3) residual variance and its cause, load that cannot be migrated [P38]. Sentence shapes: about 3 of 4 sentences in P38 open with a plain noun subject; "This is due to the fact that" is the causal marker; the hedge is "may seem", not "suggests".
- Templates:
  - "This may seem counter intuitive, but can easily be explained by the fact that {cause}."
  - "There still remains some amount of {variance} in the {quantity}."
  - "This is due to the fact that there is some load that cannot be {verb}ed from the {origin}."
- Quotes:
  - "This may seem counter intuitive, but can easily be explained by the fact that" [P38]
  - "There still remains some amount of variance in the load between different machines in the cluster" [P38]

### Limitations
absent as a section; limits appear as "further analysis is required" and as the list of unbuilt features [P43, P44].

### Conclusion and future work
- Moves in order: (1) headline result restated with a percent [P39]; (2) "we designed and implemented" summary [P41]; (3) praise of the field, "Distributed computation has grown in popularity recently" [P40]; (4) three findings in one dense paragraph [P42]; (5) future work on preemptive migration, with the reason it is not yet done [P43]; (6) future work on network metrics and adaptive thresholds [P44]. Sentence shapes: future work is "may be beneficial", "is required", "is to investigate"; never "Future work could". Opens with "In this work we ..." or "When using ...".
- Templates:
  - "Including {addition} may be beneficial to {system}."
  - "The current work in progress is to investigate {topic} along with {related topic}."
  - "Finally, further analysis is required to compare {A} and {B}."
- Quotes:
  - "The current work in progress is to investigate adaptive thresholds along with some heuristic based load distribution" [P44]
  - "Including a network component of the load metrics may be beneficial to PANTS." [P44]
  - "Finally, further analysis is required to compare the relative cost of migration using preemption and non-preemption." [P43]

## B. Results reporting

- How a figure is brought in and read, step by step: (1) introduce by number and verb, "As shown in Figure 5, the CPU usage during a compile rarely goes above 95%" [P36]; (2) read the contrasting figure with the reading marker, "In Figure 6, it is clear that the disk is being heavily loaded" [P36]; (3) interpret with a cause and range-reference groups, "This lack of migration yields no throughput increase" [P36] and "Figures 6-10 show a system level perspective of the results" [P37]. Captions state the figure in one line ("Figure 4 depicts the CPU usage over time on one of the nodes").
- Two examples: "In Figure 11, we compare the average time it took for each compilation method." [P39]; "In these figures, the standard deviation is decreased considerably" [P37].
- Every distinct format used for statistics and numbers:
  - Whole-number percent: "95%", "54% reduction" [P36, P39].
  - Percent range with "and": "stayed between 4% and 8%" [P33].
  - Rate with comma thousands and slash unit: "10,000 pages/second" [P32].
  - Standard deviation in words, approximated: "The standard deviation ... is approximately 12,000 page faults/sec" [P31]. No M/SD notation.
  - Averages stated as "were averaged", never "M =".
  - Bounded counts: "over 400 rsh remote executions" [P38]; "by more than 50%" [P42].
  - Fraction: "1/2 of the time" [P1].
  - Spelled small counts: "seven 600MHz Alpha machines" [P13].
  - No effect sizes, tests, p-values or confidence intervals.
- Tense, person, hedging: past for runs ("was then enabled"); present for the reading of a figure ("is clear", "rarely goes above"); "we" for the team's analysis ("we verify", "we compare"); "our" for the team's metrics. Before a number, a context clause ("with the threshold set at 10,000 pages/second"); after it, an interpretation ("which is expected as", "as the load is more evenly distributed") [P31, P34].
- Number load: values live mostly in prose, plus Tables 1 and 2 (thresholds, baselines) and figures 3 and 5 to 11. A typical results sentence carries 1 to 2 numbers. Most number-dense prose sentence: "Furthermore, we decrease the time of the local disk compilation by 56%, and the NFS compilation by 56%." [P39] (2 numbers in 18 words). Roughly 3 to 4 numbers per 100 words, many in setup (MHz, MB, KB, file counts). The Figure 11 caption gives the summary, and a spaced-unit exception is "5 seconds longer out of a total of 1520 seconds" (Figure 4 caption).

## C. Characteristic words
Non-topic connectives, hedges, intensifiers and linking phrases, most characteristic first:
1. Furthermore: "Furthermore, we decrease the time of the local disk compilation" [P39]
2. However: "However, the use of DIPC does allow the programmer" [P12]
3. Thus: "Thus, the leader always knows which nodes are available at any time." [P4]
4. Subsequently: "Subsequently, there was no increase in throughput" [P42]
5. Finally: "Finally, we use a real world application to evaluate the performance" [P15]
6. Overall: "Overall, 432 files were compiled" [P27]
7. Because: "Because multicast is used to communicate with available nodes" [P6]
8. Since: "Since CPU usage is not the only applicable load metric" [P15]
9. Once: "Once we implemented our new load measurements" [P29]
10. Specifically: "Specifically, as noted in section 2.1, the CPU metric was the only one being used" [P36]
11. Approximately: "approximately 12,000 page faults/sec" [P31]
12. Rarely: "the CPU usage during a compile rarely goes above 95%" [P36]
13. Perhaps: "perhaps because no other nodes were free" [P43]
14. Still: "There still remains some amount of variance" [P38]
15. Just: "which just measured the load on the CPU" [P39]
16. Simply: "This script program simply made any file references" [P25]
17. Fairly: "The parent machine was fairly responsive to user input" [P33]
18. Dramatically: "the compile time is dramatically decreased because of load distribution" [P37]
19. Considerably: "the standard deviation is decreased considerably" [P37]
20. Clear: "In Figure 6, it is clear that the disk is being heavily loaded." [P36]

## D. Against the reference profiles
- Mean sentence length | matches advisor | long sentences, many 25 to 35 words (rough)
- Short sentences (share) | matches advisor | short ones are rare, e.g. "Thus, the leader always knows which nodes are available at any time." (rough)
- Paragraph | matches neither | paragraphs run longer than either reference, about 90 to 170 words by eye (P1, P13, P38)
- One-sentence paragraphs | matches neither | 0 of 44 paragraphs are one sentence
- "we" per 1k words | matches neither | about 6 per 1k by rough count, above both references
- "our" per 1k words | matches student | "our new load metrics", "our metrics are measuring" (about 5 per 1k, rough)
- Related work tense | matches student | "Research has also been completed [STW01] which demonstrated" (past)
- Own earlier work | matches student | "Previously, PANTS monitored the load at a node"; "see [JN02]" (third person, passive)
- Subordinator-initial sentences | matches advisor | roughly 1 in 8 open with If/When/Because/Since/While (rough; above 5.1%)
- Transition-initial sentences | matches advisor | "Finally", "However", "Thus", "Furthermore", "Subsequently", "Overall" (about 6%, rough)
- "since" per 1k | matches neither | about 0.5 per 1k (between the references)
- "while" per 1k | matches neither | about 1 per 1k (below both)
- Citation rate per 1k | matches neither | about 10 bracketed citations in the full text (below both)
- Oxford comma share | matches student | "user, system, and nice" [P7]; "CPU usage, I/O usage, context switches, interrupts, and memory usage" [P15]
- Spaced units | matches neither | mixed: "5 seconds" spaced; "100MB", "512MB", "19KB", "600MHz" unspaced
- Decimals per 1k | matches neither | no decimal numbers; "1/2" fraction only
- Headline N | matches neither | no participant headline; small counts spelled ("seven", "five", "four")
- Descriptives | matches neither | SD in prose ("standard deviation ... is approximately 12,000"), no M/SD
- Effect sizes | matches advisor | none; relative change only ("54% reduction")
- Caption style | matches advisor | noun phrases, no final period: "Figure 4: CPU Usage: Local Compilation"; "Fig. 3: CPU micro benchmark"
- Conclusion future work | matches advisor | "The current work in progress is to investigate adaptive thresholds" [P44]; no "Future work could"
- Method sentence about the design | matches student | "In this work we designed and implemented ways to measure additional types of load" [P41]
- Nominalizations per 1k | matches advisor | dense: "fault-tolerant communication architecture", "the availability of the node" (rough)
- Numbers per 100 words | matches student | about 3 to 4 per 100 words (rough, method-heavy)
- Person noun | matches neither | no participant noun; "users" appears once, "user control" [P31]

## E. If a writer with the student's habits imitated this paper
1. Would write "We ran the benchmarks" for every procedure. This paper uses passive for setup and states results as facts: "The micro benchmarks were run on unloaded systems" [P29]. Active "we" is kept for the authors' own design moves.
2. Would make related work the subject of past-tense verbs ("{Author} found ..."). This paper uses present perfect passive and a bare bracket: "have been proposed; there is a summary in [FW95]" [P2].
3. Would keep sentences short (about 14 words) with many one-sentence paragraphs. This paper runs long sentences with embedded lists and has none: "Several user-defined bits within the flag area of the ELF binary's header signal whether the process should be migrated." [P11]
4. Would space every unit ("512 MB", "600 MHz"). This paper writes "512MB", "600MHz", "19KB" unspaced, but "5 seconds" spaced in running text.
5. Would write a headline count as a word-numeral ("Thirty-one participants"). This paper spells small counts in running text ("seven 600MHz Alpha machines" [P13]) and uses numerals for measured values ("432 files", "1520 seconds").
6. Would add M and SD notation or effect sizes ("(M = 3.9, SD = 1.1)", "dz"). This paper gives SD in prose, "averaged" for means, and percent changes with no tests: "The standard deviation for the memory metric ... is approximately 12,000 page faults/sec" [P31].
7. Would write captions as full sentences with a final period. This paper's captions are mostly noun phrases with no final period ("Fig. 3: CPU micro benchmark"); only Figures 1, 2 and 4 are sentences.
8. Would open sentences with a transition plus a clause ("Because of this, ..."). This paper uses subordinator openers often ("When programs call the execve() function...", "If the local machine is busy...") and short transitions ("Thus,", "Overall,"). Its hedges target the system ("rarely", "may seem"), not its own claims.

## F. Register and word choice
- Academic vocabulary (formal where a plainer word exists):
  1. utilizes, for "uses": "it utilizes the election procedure" [P3]
  2. effect, as a verb, for "affect": "page faults by their nature effect the load on the I/O subsystem" [P31]
  3. subsequently, for "then": "Subsequently, there was no increase in throughput" [P42]
  4. furthermore, for "also": "furthermore some machines in the cluster have more memory" [P32]
  5. amongst, for "among": "variation in load amongst nodes in the cluster" [P34]
  6. is composed of, for "has": "PANTS is composed of two major software components" [P8]
  7. accompanied with, for "with": "Accompanied with the dramatic growth of Linux" [P40]
  8. minimizes, for "reduces": "that minimizes load on busy cluster nodes" [P1]
  9. facilitate, for "allow": "necessary to facilitate rsh execution of child processes" [P14]
  10. exemplifies, for "is an example of": "exemplifies an application which imparts significant load" [P24]
  11. imparts, for "puts": "imparts significant load" [P24]
  12. stress, as a verb, for "test": "develop micro benchmarks to stress the system" [P15]
  13. dramatically, for "greatly": "the compile time is dramatically decreased" [P37]
  14. considerably, for "much": "the standard deviation is decreased considerably" [P37]
  15. extremely, for "very": "memory usage on the parent node was extremely heavy" [P31]
- Nominal style (noun-heavy phrases built on nominalizations, verbatim):
  1. "a fault-tolerant communication architecture" [P1]
  2. "simplify the implementation and improve fault tolerance" [P6]
  3. "the availability of the node" [P17]
  4. "the measurement produced by the metric" [P17]
  5. "CPU utilization stayed around 7%" [P31]
  6. "the configuration of our cluster" [P14]
  7. "some amount of variance in the load" [P38]
  8. "load distribution throughout the cluster" [P36]
- Plain spots (deliberately plain or conversational):
  1. "in practical use we feel it is unnecessary" [P26]
  2. "From a user's perspective" [P39]
  3. "This may seem counter intuitive" [P38]
- Verbs:
  - (a) what the study or authors do: implemented (most frequent), modified, developed, examined, designed, compared, measured, verified, evaluated, created. Typical: "We modified the policy in [FW95] to simplify the implementation and improve fault tolerance" [P6]; "In Figure 11, we compare the average time it took for each compilation method." [P39]
  - (b) what the data show: displayed, stayed, show, became, decreased, increased, rarely goes, is clear. Typical: "The CPU benchmark displayed the typical behavior of the PANTSD system." [P30]; "Figures 6-10 show a system level perspective of the results with our new metrics and policies." [P37]
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "We modified the policy in [FW95] to simplify the implementation and improve fault tolerance" [P6]
  2. "Because multicast is used to communicate with available nodes, busy nodes are not even aware of the traffic." [P6]
  3. "The CPU benchmark displayed the typical behavior of the PANTSD system." [P30]
  4. "This lack of migration yields no throughput increase or load distribution throughout the cluster." [P36]
  5. "PANTS is designed to run on any system running a modern distribution of Linux regardless of the underlying hardware architecture." [P40]
