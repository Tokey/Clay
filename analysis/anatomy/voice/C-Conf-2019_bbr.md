# Voice: Sharing but not Caring - Performance of TCP BBR and TCP CUBIC at the Network Bottleneck (C-Conf-2019_bbr)
claypool_lab | 2019 | Proceedings of the 4th IARIA International Conference on Advances in Computation, Communications and Services (ACCSE)
## A. Section by section
### Abstract
- Moves in order:
  - Problem: names the incumbent class and its harm.
  - Newcomer: introduces BBR with expanded acronyms.
  - Findings: "We present detailed experimental results" with two failure modes.
  - Suggestion: improvement of estimation mechanisms.
- Sentence shapes: "Loss-based congestion control protocols, such as", "Newcomer Transport Control Protocol (TCP)", "We present detailed experimental results", "We suggest methods for improving". Present tense, one "we" sentence per two; 4 sentences, long (25-40 words); acronyms expanded in parentheses; no numbers.
- Templates:
  - {Class}, such as {X}, can unnecessarily {harm}, adding {cost} that degrade {app}.
  - Newcomer {X} uses estimates of {A} and {B} to try to {goal}.
  - We present detailed experimental results showing that, in practice, {X} can {fail}.
  - We suggest methods for improving {X}'s {mechanism} to provide more {goal}.
- Quotes:
  - "We suggest methods for improving BBR's estimation mechanisms to provide more stability and fairness." [P1]
  - "just enough data to fully utilize the network without excess queuing" [P1]
### Introduction
- Moves in order:
  - Context: TCP prevalence with a percentage and citation.
  - Problem: CUBIC bufferbloat raises RTT from milliseconds to seconds.
  - New protocol: BBR mechanism and theory.
  - Deployment evidence: YouTube, Spotify, Dropbox.
  - Gap: shallow buffers and CUBIC competition.
  - Questions A-C, approach, findings preview, contributions bullets, roadmap.
- Sentence shapes: "TCP is the most commonly", "Despite its prevalence, TCP", "In contrast, TCP blocks", "This increased RTT can", "We set up a", "Our work goes further". Present tense, active with "we" and "this study"; mid-length sentences (20-35 words); numerals only for the 80% statistic; citations at sentence end.
- Templates:
  - Despite promising performance, {X} may not operate well on {condition} and when {condition2} [n].
  - This study seeks to answer the following questions:
  - Our work goes further than previous research since {reason}.
  - The rest of this paper is organized as follows: Section {II} {verb}s {topic}; Section {III} ...
  - Specifically, we find that {A} and {B} are due to {cause}.
- Quotes:
  - "Despite promising performance, BBR may not operate well on pathways with shallow router buffers" [P5]
  - "It is crucial for experimental results to be reproduced by others within the scientific community" [P10]
### Related work
- Moves in order:
  - Define the ideal (operating point, BDP).
  - Read Figure 1.
  - Taxonomy of three families with forward pointers.
  - One paragraph per protocol: CUBIC, PCC, Copa, Vegas.
  - BBR mechanism and known faults from Hock, Scholz, Miyazawa.
  - Bridge: "We confirm these prior BBR results".
- Sentence shapes: "Loss-based congestion control protocols treat", "TCP CUBIC [3], the de facto", "Unlike loss-based congestion control protocols", "In theory, this scheme should", "Hock et al. [11] find". Present tense throughout, including for cited authors ("find", "show"); protocols as subjects; sentence length 25-40 words; long chains with "whereupon", "thus".
- Templates:
  - {Author} et al. [n] find that when {condition}, {X} {fault}.
  - {Family} protocols treat {signal} as {meaning}, {behavior}, and repeat the cycle.
  - In theory, {X} should {ideal}, but in practice {X} tends to {flaw}.
  - Unlike {A} (such as {X}), {B} do not have {feature}.
- Quotes:
  - "Hock et al. [11] find that when multiple BBR flows share a bottleneck" [P29]
  - "This operating point has been coined Kleinrock's operating point after researcher Leonard Kleinrock." [P17]
### Methodology (III Experiments)
- Moves in order: overview with cost argument; testbed inventory with hardware-vs-simulation reason; topology; host spec with pilot result; router spec; Table I pointer; validation.
- Sentence shapes: "Our testbed, named", "The use of hardware", "Each Raspberry Pi is", "The router uses NetEm", "We validate the Raspberry". Present tense for setup, past for development ("We developed a series of Python scripts"); "we" and "our" dominate; medium sentences; units spaced with digits.
- Templates:
  - Our testbed, named "{name}", consists of {n} {devices} and {n2} {router}.
  - The use of {X} (versus {Y}) allows us to {benefit}, thus ensuring {property}.
  - Pilot tests (not shown) reveal {finding}, limited by {cause}.
  - Our experiments vary {a}, {b}, and {c}, as shown in Table I.
- Quotes:
  - "Further, the low cost allows us to afford separate hosts for each flow" [P33]
  - "Pilot tests (not shown) reveal an individual Raspberry Pi has a maximum sending rate of about 225 Mb/s" [P35]
### Results / analysis (IV-A to IV-D)
- Moves in order: replicate known result with parameters; read figure; contrast BBR with CUBIC; generalize across Table I; defer extras; interpret; shallow-buffer result; sweep; fairness; cycle phases.
- Sentence shapes: "We verify this by", "Figure 6 depicts the", "From the graph, loss", "Since BBR does not respond", "Because the router queue", "This causes the". Present tense; "we" for actions, protocol as subject for findings; sentences 20-40 words; causal "Since/Because" first; 2-5 numbers per paragraph.
- Templates:
  - We evaluate {scenario} with {parameters}. Figure N depicts {measure} averaged over {window}.
  - From the {graph}, {measure} varies {adverb} over time, but persists and averages over {value}.
  - Since {fact}, {X} {result}; this {confirms} {Author} et al. [n].
  - Over the full range of {factors} listed in Table I, analysis confirms that {result}.
- Quotes:
  - "BBR and CUBIC exhibit cyclic performance - they alternate which flows dominate the connection over a regular 20 second period" [P50]
  - "This creates a positive feedback loop allowing CUBIC to continue to increase its CWND" [P52]
### Discussion
- absent as a section; interpretation is folded into results (see IV-D, IV-E) and the conclusion.
### Proposed improvements (IV-E)
- Moves in order: name two weaknesses; disclaim evaluation; suggest feedback loop; sketch rules; manual modification test; alternate RTprop policy with trade-off.
- Sentence shapes: "We have identified two", "These results indicate that", "We suggest a feedback loop", "BBR could instead always", "With this change, BBR would". Modal "can/could/would"; "we" for suggestions; medium length.
- Templates:
  - These results indicate that {param} is sometimes too {large} to suit the network conditions.
  - When {observation}, {X} can infer {state}, and in response can {action}.
  - With this change, {X} would no longer be {property}.
- Quotes:
  - "Note that the evaluation is meant as an inspiration, not as a vigorous implementation." [P58]
  - "This could allow BBR to detect a route change without increasing its CWND erroneously." [P64]
### Limitations
- absent as a section; only "limited proof of concept evaluation" [P58] and "not shown due to lack of space" [P42].
### Conclusion and future work
- Moves in order: importance framing; contributions a)-f); lettered answers to questions with numbers; suggestions; three future-work sentences.
- Sentence shapes: "As TCP BBR becomes", "Currently, BBR's high loss", "Contributions of our work include", "In response to the questions", "We suggest heuristics to". Present tense; "our" and "we"; very long answer sentences.
- Templates:
  - As {X} becomes more widely adopted in {domain}, it is important that {X} provides {property}.
  - In response to the questions posed in the Section I: A) ... B) ... C) ...
  - Future work is needed to {implement and test} these proposed changes.
  - Future work could also verify that {behavior} is present in {broader case}.
- Quotes:
  - "Future work is needed to implement and test these proposed changes." [P69]
  - "BBR evaluation over broader network conditions such as 4G, 5G and satellite is important." [P69]
## B. Results reporting
- Bringing in a figure: (1) name the figure and what it depicts with parameters, (2) say how the measure is averaged, (3) read the axes, (4) give the trend, (5) give the cause with "because".
  - "Figure 6 depicts the loss rate at the router averaged over 500 ms intervals." [P44]
  - "The x-axis depicts the queue size for each trial, and the y-axis the throughput utilized by the flows" [P56]
- Distinct number formats:
  - Rate: "80 Mb/s"; delay: "25 ms"; duration: "5 minutes", "20 second period"; BDP multiple: "1.5 BDP".
  - Percent symbol: "Loss rates are 5.5% for a router buffer size of 1 BDP"; written percent: "averages over 10 percent".
  - Approximation: "around 60 ms rather than 25 ms"; "about 1.1 BDP"; "roughly 0.25 CUBIC's".
  - Percentiles: "the thinner colored lines showing the 25th and 75th percentiles".
  - Lists: "40, 80, and 120 Mb/s"; "0.25, 0.50, 0.75, 1.25, 1.50, 2.00, 4.00, and 8.00 BDP".
- Tense, person, hedging: present tense for results ("BBR creates"), past for actions ("we ran", "we analyzed"); "we" for experiments, protocols for findings; hedges "about", "roughly", "relatively", "sometimes"; before a number comes the figure name and condition; after it comes a "because" cause or "This confirms [n]".
- Number load: values live in prose and figures; no results tables; a typical results sentence carries 1-3 numbers. Most number-dense prose sentence:
  - "We verify this by running 2, 4, and 8 BBR flows for 5 minutes at 40, 80, and 120 Mb/s with a 25 ms RTprop and a large bottleneck queue." [P40]
## C. Characteristic words
1. "Specifically," - introduces concrete detail after a general claim ("Specifically, we run 3 identical trials") [P45]
2. "In practice" - theory vs practice contrast ("in practice, BBR can misestimate") [P1]
3. "In theory" - ("In theory, having a single BDP of packets inflight is optimal") [P3]
4. "Thus" - consequence ("Thus, the optimal operating point achieves the maximum throughput") [P18]
5. "Since" - causal opener ("Since BBR does not respond to loss as a congestion signal") [P47]
6. "Because" - causal opener ("Because CUBIC treats such loss as congestion") [P49]
7. "whereupon" - sequence ("increasing ... until packet loss occurs ... whereupon they decrease") [P20]
8. "confirms / confirming" - replication ("confirming prior results by Scholz et al.") [P50]
9. "validating" - ("validating Cardwell et al. [5]") [P13]
10. "depicts" - figure verb ("Figure 8 depicts the relative throughputs") [P49]
11. "persistent" - queue/loss ("persistent queue of about 1.1 BDP") [P41]
12. "In contrast," - contrast opener [P2, P41]
13. "However," - turn ("However, as we show in Section IV") [P28]
14. "This causes" - effect chain ("This causes CUBIC to progressively obtain more") [P57]
15. "especially" - emphasis ("especially problematic") [P5]
16. "significant / massive / drastically" - intensifiers ("massive throughput variations") [P1]
17. "inflight" - one word, domain noun ("caps its inflight packets") [P3]
18. "can infer" - rule sketch ("BBR can infer that it is over saturating") [P60]
19. "Note that" - caveat ("Note that while BBR's RTT is low") [P42]
20. "not shown due to lack of space" - deferral [P42]
## D. Against the reference profiles
Mean sentence length | matches advisor (or longer) | many 25-40 word sentences, e.g. P29 and P50 run 40+ words.
Paragraph | matches advisor | related-work and result paragraphs about 4-8 sentences (about 100 words), longer than 71.
One-sentence paragraphs | matches advisor | several: P37, P39, P47 heading-like items (about 6 of 55).
"we" per 1k words | matches advisor | frequent in method and conclusion ("We set up", "We verify", "We suggest").
"our" per 1k words | matches neither | moderate: "Our testbed", "Our work goes further", about 3 per 1k.
Related work tense | matches advisor | "Hock et al. [11] find", "Scholz et al. [9] and Miyazawa et al. [10] show".
Own earlier work | matches neither | no earlier own work cited; "full report [21]" cited in third person.
Hedges per 1k | matches advisor | "may", "can", "could", "about", "roughly", "sometimes".
Subordinator-initial sentences | matches advisor | "Since ...", "Because ...", "When ...", "If ..." openers appear in about 15 of 69 paragraphs.
Transition-initial sentences | matches advisor | "Thus", "However", "In contrast", "Specifically", "Similarly".
"since" per 1k | matches advisor | at least 10 uses ("Since a flow's throughput is proportional").
"while" per 1k | matches student | few uses ("Note that while BBR's RTT is low").
Citation rate per 1k | matches advisor | dense bracket citations ("[5], [9], [10]").
Oxford comma share | matches student | "40, 80, and 120 Mb/s" mostly, but "40, 80 and 120 Mb/s" once.
Spaced units | matches student | "80 Mb/s", "25 ms", "24 ms" always spaced.
"ms" vs "milliseconds" | matches student | "25 ms"; "milliseconds" once in generic prose [P2].
Headline N | matches neither | "8 Raspberry Pi computers"; no participants.
Person noun | matches neither | no people; protocols, "flows", "hosts".
Descriptives | matches neither | "mean throughput", "25th and 75th percentiles"; no M/SD.
Effect sizes | matches advisor | none.
Caption style | matches advisor | "Hardware testbed topology." short fragments, but with final period.
Definition before use | matches advisor | separate definition paragraph (II-A) before figure reading.
Conclusion future work | matches student | "Future work is needed ... Future work could also ..." (no "Our future work is").
Roadmap | matches both | one sentence, semicolon-joined [P15].
Method sentence about the design | matches advisor | "We set up a hardware testbed and develop a set of custom tools".
Nominalizations per 1k | matches advisor | "estimation", "congestion", "utilization", "adherence", "confirmation".
Numbers per 100 words | matches student | about 3-4 (rates, queue sizes in lists).
## E. If a writer with the student's habits imitated this paper
1. They would write results in past tense ("BBR created a queue"); this paper uses present tense ("BBR creates a persistent queue").
2. They would use "players" or "users"; this paper has protocols and flows as the actors.
3. They would report M and SD or dz; this paper reports means with 25th/75th percentile lines and no tests.
4. They would put a figure definition inside the figure paragraph; this paper defines in a prior subsection (II-A) and then reads the figure.
5. They would write short sentences (10-15 words); this paper chains 35-45 word sentences with "whereupon", "thus", "since".
6. They would use "Future work could ..." only; this paper opens with "Future work is needed to implement and test".
7. They would avoid "Since/Because" openers; this paper opens many sentences with them.
8. They would write full-sentence captions; this paper uses short fragments ("Hardware testbed topology.").
## F. Register and word choice
- Academic vocabulary:
  - "pathologically over-estimates": "BBR pathologically over-estimates its fair-share" [P29]
  - "coined": "This operating point has been coined Kleinrock's" [P17]
  - "de facto": "the de facto standard" [P21]
  - "adherence to": "ensuring adherence to implemented protocol behavior" [P33]
  - "confounding factors": [P33]
  - "nimbly": "to nimbly run experiments" [P35]
  - "whereupon": [P20]
  - "erroneously": "increasing its CWND erroneously" [P64]
  - "persistence despite lost packets": [P5]
  - "disastrous for": "disastrous for streaming audio and video" [P65]
  - "cedes capacity": "cedes capacity to loss-based" [P27]
  - "decoupling": "This decoupling of congestion events and actions" [P23]
  - "ambient loss": "high amounts of ambient loss" [P49]
  - "concave manner": "increases in a concave manner" [P21]
  - "contemporary improvement suggestions": [P66]
- Nominal style:
  - "adherence to implemented protocol behavior" [P33]
  - "the cubic function's convex nature" [P21]
  - "bottleneck bandwidth estimation" (cf. "BBR's estimation mechanisms") [P1]
  - "Configuration, software framework and validation of an inexpensive testbed" [P12]
  - "quantification of fluctuation and unfairness versus buffer size" [P14]
  - "the observation informs its next action" [P23]
  - "inter-protocol fairness" [P62]
  - "RTprop estimation" [P63]
- Plain spots:
  - "Our testbed, named "Panaderia" which translates to "bakery" or "bread shop" in Spanish" [P33]
  - "This operating point has been coined Kleinrock's operating point after researcher Leonard Kleinrock." [P17]
  - "In other words, even when BBR decreases its inflight packets, the queue stays relatively filled." [P53]
- Verbs:
  - (a) authors: set up, develop, verify, evaluate, validate, confirm, suggest, identify, demonstrate, run.
  - (b) data: depict, show, create, cause, exhibit, induce, confirm, vary, remain, respond.
  - "We verify this by running 2, 4, and 8 BBR flows for 5 minutes" [P40]
  - "We evaluate a shallow buffer scenario with a bottleneck bandwidth of 80 Mb/s" [P44]
  - "BBR and CUBIC exhibit cyclic performance" [P50]
  - "BBR induces packet loss on congested links with a router buffer sized smaller than 1.5 BDP" [P68]
- One-sentence fingerprint:
  - "Our work goes further than previous research since our wide variety of tests allows us to more precisely define" [P10]
  - "Because our testbed relies on off-the-shelf hardware and software, it provides an attractive environment for congestion control research" [P32]
  - "From the graph, loss varies considerably over time, but persists and averages over 10 percent." [P44]
  - "In other words, even when BBR decreases its inflight packets, the queue stays relatively filled." [P53]
  - "Note that the evaluation is meant as an inspiration, not as a vigorous implementation." [P58]
