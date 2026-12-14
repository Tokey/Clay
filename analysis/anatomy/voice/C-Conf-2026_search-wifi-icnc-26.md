# Voice: Using SEARCH to Improve TCP Slow Start on Wireless Local Area Networks (C-Conf-2026_search-wifi-icnc-26)
claypool_lab | 2026 | Proceedings of the International Conference on Computing, Networking and Communications (ICNC)
Counts below are rough (about N). Text-extraction lost the start of Section IV; [CAP] marks body text that surfaced in the caption block.
## A. Section by section
### Abstract
- Problem: names the protocol and why wireless makes it hard.
- Gap: the algorithm works on satellite, not yet on Wi-Fi LANs.
- Contribution: "This paper presents a performance evaluation".
- Finding: "Our data shows that" improvement and reduced loss against two baselines.
- Sentence shapes: "TCP slow start faces..."; "The TCP Slow start Exit..."; "This paper presents a..."; "Our data shows that..."; four sentences, about 25 words each; present tense, "this paper" and "our data" as actors; no numbers.
- Templates:
  - {Protocol} faces challenges when running over {network} due to {causes}.
  - {Algorithm} has been shown to improve {X} over {A}, but has not yet been evaluated over {B}.
  - This paper presents a performance evaluation of {X} on {setting}, considering {range}.
  - Our data shows that {X} improves {behavior} by {mechanism} compared to {A} and {B}.
- Quotes: "has not yet been evaluated over more commonly used wireless local area networks (LANs)" [P1]; "Our data shows that SEARCH improves TCP’s initial bandwidth-probing behavior in a campus Wi-Fi environment" [P1].
### Introduction
- Context and problem: Wi-Fi challenges to TCP, stacked causes.
- Why it matters: early versus late slow-start exit, "timely" defined.
- Own solution: "we developed" SEARCH, mechanism in two sentences, prior evaluations.
- Aim and design: "we aim to evaluate", baselines glossed, location selection.
- Findings preview without numbers.
- Roadmap: one sentence.
- Sentence shapes: "Despite its widespread use..."; "Moreover, interference from..."; "Additionally, the inherent..."; "Exiting slow start too early..."; "To meet this challenge, we..."; "In this study, we aim..."; present tense with "we"; heavy parenthetical "(i.e., ...)"; first sentence about 38 words, later ones 15-25.
- Templates:
  - Despite its widespread use as {role}, {X} present unique challenges that can significantly impact {Y}.
  - Exiting {early} may result in {A}, while exiting {late} can lead to {B}.
  - To meet this challenge, we developed {name} as an enhancement to {X} [refs].
  - In this study, we aim to evaluate {X} in {setting}. Specifically, we assess {Y}.
  - The rest of this paper is organized as follows: Section II provides {..}, Section III outlines {..}.
- Quotes: "These disruptions not only hinder TCP’s congestion control mechanisms but also impair overall data transmission efficiency." [P2]; "Exiting in a timely manner means reaching the available bandwidth but not overshooting enough to cause packet loss and congestion." [P3]; "Our experiments show considerable variation in signal strength and TCP download performance across campus" [P6].
### Related work
- Background methods: HyStart and HyStart++ described by mechanism, then a "While ..." / "Nevertheless" limitation.
- Per-paper paragraphs: Kabir, Nguyen, Grazia, Aoyagi, each "{Author} et al. [n] evaluate/demonstrate/introduce ...".
- Differentiation: single closing paragraph, "Our work complements".
- Sentence shapes: "Commonly deployed TCP variants..."; "HyStart [4] tries to..."; "While effective in many..."; "Nguyen et al. [8] evaluate..."; "They find that..."; "Their discussion highlights..."; present tense nearly throughout (one slip into "delivered", "showed" in [P13]); cited author as actor; sentences 14-25 words, one comma-joined contrast per paragraph.
- Templates:
  - {Author} et al. [n] evaluate {X} under {condition} using {tool}.
  - They find that {A} often outperforms {B} due to {reason}.
  - {Method} [n] tries to avoid {problem} by {mechanism}.
  - While effective in {A}, {method} may {fail} in {B} [n].
  - Our work complements the above research by providing {X}, but whereas prior works focus on {A}, our work focuses on {B}.
- Quotes: "HyStart++ may still struggle in many wireless environments" [P9]; "Cubic achieves the highest throughput and lowest packet loss, while Vegas maintains stable but limited performance." [P10]; "The study highlights emulation as a practical tool for analyzing TCP behavior in wireless settings." [P13].
### Methodology (III)
- Overview paragraph of goal and comparison.
- III.A: RSSI definition, survey with Figure 1, throughput relation with Figure 2, three-location selection.
- III.B: concise SEARCH overview, Figure 3 walkthrough with t-labels, smoothing, open-source availability.
- III.C: campus network description and hardware specs.
- III.D: runs, timing, repetitions, locations, time of day.
- Sentence shapes: "This section describes our..."; "For Wi-Fi connections, the..."; "We assess the wireless..."; "Based on the RSSI..."; "Before discussing the experimental..."; "Each download session lasted..."; shifts between past ("were conducted", "lasted") and present ("The process is repeated", "The server is"); "we" about 1 in 3 sentences; numbers as digits with spaced units; many parentheses with "e.g." and "i.e.".
- Templates:
  - Figure {N} charts {what}, superimposed on {background}.
  - The x-axis is {A}, and the y-axis is {B}.
  - Based on {evidence}, we selected {N} locations for {purpose}.
  - Each {unit} lasted {t}, followed by a {t2} pause.
  - The {machine} is {spec}. It runs {OS}.
- Quotes: "Each pin indicates a location where we did a TCP download, but first measured the RSSI" [P17]; "The process is repeated 100 times, for a total of 300 downloads for a session." [P27]; "To minimize false signals caused by RTT variance unrelated to congestion, SEARCH smooths the delivered-byte measurements" [P22].
### Results / Evaluation (IV)
- Table I: layout of rows, then three reading paragraphs (across RSSI, across configurations, packet loss), each opened by "From the table," or "Across".
- IV.A: restate aim, define "at capacity" by median over first second, walk Fig. 4 on one example, then summarize Table II percentages.
- Sentence shapes: "From the table, the low..."; "Across the three configurations..."; "For packet loss, HyStart..."; "For all Wi-Fi conditions, HyStart..."; "Notably, the exit time..."; present tense for tables, past for outcomes ("exited", "had", "demonstrated"); no first person except "we examined", "we use"; sentences 12-25 words; two to four numbers in the dense sentence.
- Templates:
  - From the table, {A} have about half the {metric} of {B}, with slightly higher standard deviations.
  - Across the {N} configurations, {metric} are similar, especially considering the standard deviations.
  - For {metric}, {X} has the highest.
  - {Config} demonstrated the lowest percentage of {A} (about {x}%) and the highest percentage of {B} ({y}%).
- Quotes: "The exit bitrates (computed via cwnd/RTT) are all above the medians." [P30]; "HyStart off (traditional TCP) nearly always exited late, upon encountering packet loss." [P34]; "As this is before packet loss (at 0.46 seconds), this is a ‘timely’ exit." [CAP].
### Discussion
- absent (findings are interpreted inline; one likely-cause sentence in [P18]).
### Limitations
- absent as a section; hedged scope in [P33] and [P38] only.
### Conclusion and future work
- Problem restated (near-copy of intro opening).
- System restated with prior results and the gap.
- This paper's results, with locations and comparison.
- Hedged adoption implication.
- Future work: four sentences, passive-modal ("can be assessed", "could include").
- Sentence shapes: "Despite their prevalence, Wi-Fi..."; "Over satellite and 4G..."; "This paper presents results..."; "Since SEARCH requires only..."; "In future work, SEARCH..."; "Other research efforts could..."; present perfect and present; "this paper" and SEARCH as actors; long sentences (25-40 words).
- Templates:
  - {X} is designed to {goal}, but has not yet been evaluated over {B}.
  - An in-depth performance evaluation for {N} {locations} shows that {X} works better than {Y}.
  - Since {X} requires only modest modifications to {Y}, {X} could potentially be adopted in {Z}.
  - Other future work can include {A}, as well as {B}.
- Quotes: "SEARCH could potentially be adopted in Wi-Fi router firmware or operating-system TCP implementations" [P38]; "Complementary future work could include performance comparisons between SEARCH and other TCP algorithms" [P39]; "works far better than TCP without HyStart, which nearly always exits TCP late" [P37].
## B. Results reporting
- A figure or table is brought in by a lead-in sentence naming its content ("Figure 2 shows the results."), then axes or rows are named ("The x-axis is ..., and the y-axis is ..."; "The rows are in three blocks"), then a reading starting "From the graph," / "From the table,".
  - Example 1: "Figure 2 shows the results. The x-axis is the RSSI recorded by the client" [P18].
  - Example 2: "Figure 4(a) shows an example, depicting throughput over time (in 15 ms intervals)" [CAP].
- Distinct statistics and number formats (each once):
  - Mean (SD) in a table: "The values are the means of the 100 runs for that configuration, with standard deviations in parentheses." [CAP]
  - Parenthetical percent: "(about 28%)", "(76%)" [P34]
  - Ratio: "about 50% higher" [P29]
  - Time with unit: "0.46 seconds" [CAP]; "15 ms intervals" [CAP]; "5-6 pm" [P27]
  - Rate: "200 Mb/s" [P33]; "(in Mbits per second)" [CAP]
  - Count: "900 downloads" [CAP]; "300 downloads for a session" [P27]
  - Formula: "(computed via cwnd/RTT)" [P30]
  - Hardware: "@ 3GHz", "8 GB RAM" [P25]
- Tense, person, hedging: results sentences are present when reading a table and past for what a configuration did ("exited", "had", "demonstrated"); person is mostly impersonal with the configuration as subject; hedges are "about", "mostly", "modest", "slightly", "nearly always"; before a number comes an interpretive frame ("From the table,"), after it a qualifier ("but with a much higher standard deviation").
- Number load: values live in Tables I and II and Fig. 4; prose carries ratios and percentages (about 1 number per results sentence; the dense one carries 4). Most number-dense prose sentence: "HyStart on (default Linux TCP), mostly had timely exits but still had a modest (about 28%) percentage of late exits and some (5%) early exits." [P34]
## C. Characteristic words
1. "Moreover," - added cause or finding ("Moreover, TCP throughput varies considerably over time") [P6]
2. "Additionally," - stacking causes [P2]
3. "Specifically," - narrows the aim [P5]
4. "Nevertheless," - turns a limitation [P9]
5. "Hence," - consequence in the mechanism [P20]
6. "Notably," - flags the key observation [CAP]
7. "So," - sentence-initial decision ("So, we use the median value") [P33]
8. "While" - contrast ("While effective in many wired settings") [P8]
9. "whereas" - contrast with prior work [P14]
10. "albeit" - concession ("albeit with slightly increased latency") [P12]
11. "i.e." - gloss ("(i.e., traditional TCP)") [P5]
12. "e.g." - example ("(e.g., link capacity)") [P20]
13. "considerable/considerably" - "considerable variation" [P6]
14. "modest" - "a modest (about 28%) percentage" [P34]
15. "timely" - the paper's key evaluative term ("timely exit") [P34]
16. "unique challenges" - "present unique challenges" [P2, P35]
17. "significantly" - "can significantly impact" [P2]
18. "likely" / "potentially" - hedges ("This is likely because") [P18]
19. "ascertaining" - formal reporting verb [P5]
20. "highlights" - evaluative reporting verb for prior work ("highlights the importance") [P11]
## D. Against the reference profiles
Mean sentence length | matches advisor | long sentences of 20-38 words dominate; short sentences rare (about 3 of 120)
Short sentences (share) | matches advisor | about 3-5%, below both profiles
Paragraph | matches advisor | related-work and method paragraphs 60-130 words; about 3-5 sentences
One-sentence paragraphs | matches neither | about 4 of 38 paragraphs (about 10%)
"we" per 1k words | matches advisor | about 25 "we" in about 2,300 words, roughly 10 per 1k (rough)
"our" per 1k words | matches student | "our campus", "our work", "our experiments" about 10 uses, roughly 4 per 1k
Past-tense verb share | matches neither | mixed: methods in [P24]-[P27] and [P34] past, rest present
Present-tense verb share | matches advisor | related work, overview and conclusion mostly present
Related work tense | matches advisor | "evaluate", "find", "demonstrate", "propose"; one slip "delivered", "showed" [P13]
Own earlier work | matches neither | first person with citation: "we developed ... [2], [3]"; then third person "SEARCH has been shown ... [3]"
Hedges per 1k | matches advisor | about 25 hedges ("may", "likely", "typically", "potentially", "about") in about 2,300 words
Subordinator-initial sentences | matches advisor | "While effective", "Since SEARCH requires", "As mentioned earlier", "Despite", "Before discussing" about 8%
Transition-initial sentences | matches advisor | "Moreover", "Additionally", "However", "Nevertheless", "Hence", "Notably", "So" about 7%
"since" per 1k | matches student | one use ([P38]), about 0.4 per 1k
"while" per 1k | matches advisor | "While effective", "while exiting too late", "while Vegas", "while Reno" about 2 per 1k
Citation rate per 1k | matches advisor | about 18 bracket groups in about 2,300 words, roughly 8 per 1k
Oxford comma share | matches student | "GEO, LEO, and 4G LTE"; "Linux, QUIC, and FreeBSD"; every series seen has it
Spaced units | matches student | "3 seconds", "10 seconds", "8 GB RAM", "15 ms"; two unspaced ("3GHz")
"ms" / "milliseconds" | matches advisor | one "ms", one "milliseconds"
Decimals per 1k | matches advisor | few: "0.46 seconds", "3.4GHz", "10151.81.1"
Headline N | matches neither | "the 900 downloads", "100 times"; no participants
Person noun | matches advisor | "users" ("many Internet users", "seems good for users")
Descriptives | matches neither | means and standard deviations only in table; "standard deviations in parentheses"
Effect sizes | matches advisor | none
Caption style | matches student | Fig. 1-3 are fragments with final period; table captions have no final period
Definition before use | matches student | exit bitrate and categories defined inside the table/figure lead-in paragraphs
Conclusion future work | matches advisor | "Other future work can include", "Complementary future work could include"
Roadmap | matches advisor | one sentence, comma-joined (not semicolon)
Method sentence about the design | matches advisor | "we aim to evaluate the effectiveness of SEARCH ... Specifically, we assess"
Nominalizations per 1k words | matches advisor | dense: "underutilization", "classification", "authentication", "management", "congestion" (rough)
Numbers per 100 words | matches advisor | low in prose, about 2-3 (rough)
## E. If a writer with the student's habits imitated this paper
1. They would open the abstract with the study ("We conducted ...") and add numbers; this paper opens on the problem, adds "has not yet been evaluated", and keeps the abstract free of numbers.
2. They would use past-tense literature summaries ("found", "showed"); this paper uses present ("evaluate", "find", "demonstrate", "propose").
3. They would call the subject "players" or "participants"; this paper says "users" and treats "the client" and "the server" as actors.
4. They would report test statistics and effect sizes; this paper gives only means, SDs in a table and the phrase "especially considering the standard deviations".
5. They would define terms in separate sentences or captions; this paper glosses in parentheses with "(i.e., ...)" and "(e.g., ...)".
6. They would end with one "Future work could ..." sentence; this paper ends with four sentences ("In future work", "Other research efforts could", "Complementary future work could", "Other future work can").
7. They would write a Discussion and Limitations; this paper has neither and puts interpretation in the Conclusion and hedges ("likely", "could potentially").
8. They would keep sentences short and varied; this paper holds 25-40-word sentences stacked with "Moreover," and "Additionally," and a spaced en dash for appositives ("slow start – a phase during which").
## F. Register and word choice
- Academic vocabulary (15):
  - "ascertaining" ("ascertaining TCP throughput for Wi-Fi connections") [P5]
  - "pronounced" ("particularly pronounced") [P2]
  - "impair" ("impair overall data transmission efficiency") [P2]
  - "hinder" [P2]
  - "contending" ("multiple devices contending for limited bandwidth") [P2]
  - "employs" ("SEARCH employs smoothing techniques") [P4]
  - "accommodate" ("to accommodate variations in link latency") [P4]
  - "short-circuiting" [P8]
  - "plague" ("false positives that can plague HyStart") [P9]
  - "albeit" [P12]
  - "pertinent" ("especially pertinent with the emergence of 5G") [P11]
  - "superimposed" ("superimposed on our campus map") [P17]
  - "utilized" ("we utilized the SEARCH algorithm") [P26]
  - "inducing" ("without inducing packet loss") [P32]
  - "susceptibility" ("their susceptibility to congestion and interference") [P35]
- Nominal style (8): "link underutilization" [P3]; "transmission efficiency" [P2]; "performance evaluation" [P1]; "classification" ("traffic type classification") [P24]; "authentication" [P24]; "stabilization" [P27]; "inflation" ("RTT inflation") [P22]; "variability of wireless links" [P22].
- Plain spots (3): "The rows are in three blocks, one for each RSSI condition" [P28]; "HyStart off has the highest" [P31]; "The server is a PC with an Intel i5-8500 CPU @ 3GHz and 8 GB RAM." [P25]
- Verbs:
  - (a) authors do: "assess" ("we assess performance in an active campus Wi-Fi environment") [P5]; "evaluate"; "present"; "select/selected"; "examined"; "utilized"; "analyzed"; "focus"; "compare/comparing"; "developed".
  - (b) data show: "show" ("Our experiments show considerable variation") [P6]; "improves"; "exit/exited" ("nearly always exited late") [P34]; "demonstrated" ("SEARCH demonstrated the lowest percentage") [P34]; "indicates/indicating"; "varies"; "achieves"; "outperforms"; "signify"; "highlights".
- One-sentence fingerprint:
  1. "This paper presents a performance evaluation of SEARCH on a busy campus Wi-Fi LAN, considering a range of network conditions." [P1]
  2. "Exiting in a timely manner means reaching the available bandwidth but not overshooting enough to cause packet loss and congestion." [P3]
  3. "Our work complements the above research by providing additional performance evaluation of TCP" [P14]
  4. "From the graph, there is a visual correlation between throughput and RSSI." [P18]
  5. "Other future work can include extending experiments with uplink flows, as well as conducting deeper analysis of throughput and loss variability." [P39]
