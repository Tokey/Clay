# Voice: Who is the King of the Hill? Traffic Analysis over a 4G Network (C-Conf-2018_lte-king)
claypool_lab | 2018 | Proceedings of the IEEE International Conference on Communications (ICC)
## A. Section by section
### Abstract
- Moves in order:
  - context-need: radio capacity growth drives app growth
  - need statement: providers and researchers need up-to-date understanding
  - study claim: "we conduct a deep study" with dataset sizes
  - novelty: first QUIC analysis from a carrier's perspective
  - results: multimedia dominates, video is "king of the hill"
  - implication: methods for identifying encrypted video
- Sentence shapes: "The increase in radio link..."; "To support these applications, ..."; "In this paper, we..."; "We collect data on..."; "To the best of..."; "Results show data from..."; present tense; "we" acts; 6 sentences, dense numbers (2.5+, 5000+).
- Templates:
  - In this paper, we conduct a {deep study} over {source} to measure and analyze {X}.
  - To the best of our knowledge, our {X} analysis is the first published from {perspective}.
  - Results show {X} dominate {Y}, with {Z}, in particular, being the "{nickname}".
  - Detailed analysis suggests methods for {goal}, potentially leading to {benefit}.
- Quotes: "Results show data from multimedia sources (audio, video and images) dominate link capacities" [P1]; "We collect data on 2.5+ million flows from 5000+ user devices" [P1].
### Introduction
- Moves in order:
  - context: LTE propels mobile services with QoS needs [P2]
  - problem: PEPs cannot classify encrypted content [P3]
  - gap and plea: repeat measurements, "report everywhere, report often" [P4]
  - this paper: scope, data, novelty [P5]
  - numbered findings, each with percentage [P6-P9]
  - roadmap sentence [P10]
- Sentence shapes: "The low latencies and..."; "To improve application throughputs..."; "However, growth in firewall..."; "In order to provide..."; "Given the rapid rate..."; "This paper presents analysis..."; present and present perfect; "carriers", "network providers" and "we/our" act; long sentences with bracketed refs; "e.g." and "i.e." in parentheses.
- Templates:
  - To improve {goal}, many {actors} have introduced {X} [refs].
  - However, growth in {X} makes it increasingly difficult for {Y} to {Z}.
  - Given the rapid rate of {change}, {study type} should be repeated frequently.
  - This paper presents analysis of {data} from {source} in {time}.
  - {N}) {Subject} accounts for {X}% of traffic volume, {comparison}.
- Quotes: "report everywhere, report often" [P4]; "Our analysis provides the following observations:" [P5]; "Confirmation of results that may appear elsewhere is valuable as it suggests stability" [P4].
### Related work
- Moves in order:
  - Huang et al.: summary, limitation, our addition [P11]
  - Xu et al.: summary, outdated method, our evidence [P12]
  - neither covers QUIC; novelty restated [P13]
  - mis-differentiation studies motivate classification [P14]
- Sentence shapes: "Huang et al. characterized..."; "While helpful to better..."; "Our work provides..."; "Neither Huang et al. nor..."; "Research has also illustrated..."; past for cited acts ("characterized", "analyzed", "found", "identified"), present for our contrast; cited authors named as subjects; short organization (4 paragraphs, about 2-4 sentences each).
- Templates:
  - {Author} et al. {past verb} {X} [ref]. While helpful to {Y}, their analysis only focused on {Z}.
  - Our work provides {a more recent trace} and adds understanding of {X}.
  - Neither {A} [ref] nor {B} [ref] provided results for {X}.
  - The above research motivates the need for {X}, since without which, {harm}.
- Quotes: "While effective for illustrating HTTP use in 2010, their method is ineffective" [P12]; "Our work provides a more recent trace" [P11].
### Methodology (and system)
- Moves in order:
  - section opener [P15]
  - capture dates, pool, volume, privacy [P16]
  - architecture and classifier explanation (figure text)
  - metric definitions in flow-statistics subsection [P20-P21]
- Sentence shapes: "This section describes our..."; "We use our architecture..."; "The carrier mirrored traffic..."; "Our architecture extracted 85..."; "Respecting customer privacy, we..."; active, past for data collection, present for definitions; very short section.
- Templates:
  - This section describes our methodology to {gather and analyze X}.
  - We use our architecture to gather data during {time} on {days}.
  - Respecting customer privacy, we did not collect {X}.
  - {Metric} is calculated from {formula}.
- Quotes: "Our architecture extracted 85 GB of data, containing over 2.5 million flows." [P16]; "Rate is the throughput, calculated from the volume divided by the duration." [P21].
### Results / analysis (Sections IV and V)
- Moves in order:
  - scope line [P17, P30]
  - totals and flow-count vs volume contrast [P19]
  - metric choice and definitions [P20-P21]
  - Duration, Size, Rate run-in labels with figure reading [P23-P26]
  - implication for performance treatment [P27]
  - latency: method, then numbered causes [P28-P29]
  - providers, apps, YouTube with caveats [P31-P45]
- Sentence shapes: "From the graph, most..."; "Although most flows are..."; "While 90% of TCP..."; "Surprisingly, 14% of TCP..."; "This suggests focusing throughput..."; present tense throughout; "we" appears for method only, data and figures act as subjects; sentences begin with a number ("90% of TCP flows...", "11% of TCP flows...").
- Templates:
  - {Fig} depicts CDFs of {X} (the x-axis, logscale).
  - From the graph, {finding} - {a}% of {A} and {b}% of {B} are {condition}.
  - This suggests {design implication}.
  - This may mean {speculative reading}.
  - Surprisingly, {x}% of {Y} ... - future work could investigate {Z}.
- Quotes: "Although most flows are small, the distributions of both UDP and TCP flow volumes show heavy-tailed tendencies." [P24]; "This may mean that Google has moved its default services to IPv6" [P31].
### Discussion
- absent as a separate section; interpretation sits inline after each numeric reading ("This suggests ...").
### Limitations
- absent; only scope notes and omissions ("(not shown)", "Due to space constraints") [P22, P34].
### Conclusion and future work
- Moves in order:
  - restate paper and scope [P46]
  - findings as implications [P47]
  - usefulness of snapshot to researchers and providers [P48]
  - acknowledgments [P49]
- Sentence shapes: "This paper presents cross-layer..."; "Based on our analysis, the..."; "In addition to providing..."; "We would like thank..."; present tense; "this paper" and "the results" act; no standalone future-work sentence.
- Templates:
  - This paper presents {analysis} from {source}, providing recent insight into {X}.
  - Based on our analysis, the high volumes of {X} suggest renewed focus on {Y}.
  - {X} warrants special attention since it greatly increases {Y}.
  - The results should be useful for researchers and network providers.
- Quotes: "QUIC comprises over 60% of UDP traffic and warrants special attention" [P47]; "can lead to improved wireless network services" [P48].
## B. Results reporting
- Bringing in a figure: name the figure and chart type, parenthesize the axis and scale, then read with "From the graph" or "Although", then give percentages, then interpret.
  - Example 1: "Figure 3(a) shows a cumulative distribution function (CDF) of TCP and UDP flow durations (the x-axis, logscale)." [P23]
  - Example 2: "Figure 3(c) depicts CDFs of flow rate (throughput, the x-axis in logscale)." [P26]
- Statistics and number formats (each once):
  - Percent of subset: "55% of TCP flows and 95% of UDP flows are less than 2 seconds" [P23]
  - Quantile: "90% of TCP flows are less than 27 KBytes" [P24]
  - Multiplicative: "9x higher than Google's IPv4 traffic (2.7 GBytes)" [P31]
  - Times factor: "7 times larger than the 11 KBytes IPv4 TCP mean" (Fig. 2 text)
  - Median: "The median is 79 ms" (Fig. 3d text)
  - Count with share: "990K (39%) are UDP DNS flows" [P19]
  - Share of total: "about 40 GBytes of traffic, 46% of the total traffic" [P36]
  - Rates: "285 Kbps down and 60 Kbps up" [P26]
- Tense, person, hedging: present tense for what the data show; "we" for estimates ("We estimate the RTT"); hedges "may", "might", "possibly", "likely", "perhaps"; before a number comes the figure and axis, after it comes "This suggests" or "This may mean".
- Number load: values live in prose (no results tables except the SNI table); typical results sentence carries 2-4 numbers; most dense: "90% of TCP flows have rates less than 285 Kbps down and 60 Kbps up, while 90% of UDP flows have rates less than 815 Kbps down and 379 Kbps up." [P26]
## C. Characteristic words
1. "From the graph," - "From the graph, most flows are "dragonflies"" [P23]
2. "depicts" - "Figure 3(b) depicts CDFs of flow volume" [P24]
3. "accounts for" - "YouTube accounts for 22% of traffic volume" [P7]
4. "This suggests" - "This suggests focusing throughput treatments on "elephant" flows" [P27]
5. "This may mean" - "This may mean that Google has moved its default services" [P31]
6. "Note," - "Note, at the time of this study" [P18]
7. "Surprisingly," - "Surprisingly, 14% of TCP flows are never successfully established" [P24]
8. "heavy-tailed tendencies" - "show heavy-tailed tendencies" [P24]
9. "in terms of" - "in terms of the number of flows" [P19]
10. "To the best of our knowledge" - [P1, P5, P13]
11. "Thus," - "Thus, we classify QUIC into two groups" [P42]
12. "hence" - "and, hence, choose traffic shaping strategies" [P3]
13. "e.g." - "(e.g., DASH clients)" [P3]
14. "Unfortunately," - "Unfortunately, QUIC does not provide any public header" [P42]
15. "mostly / mainly" - "mostly over IPv6" [P18]
16. "likely" - "flows ... are likely carrying video content" [P43]
17. "insignificant" - "contributing an insignificant 10 MBytes" [P19]
18. "dominate" - "dominate link capacities" [P1]
19. "Meanwhile," - "Meanwhile, the UDP flow volume CDF also shows" [P25]
20. "somewhat" - "The uplink TCP flows are somewhat smaller" [P24]
## D. Against the reference profiles
- Related work tense | matches advisor | present for contrast ("Our work provides") plus past for cited acts ("characterized", "found")
- Own earlier work | no evidence
- "we" per 1k | matches advisor | about 12 "we/our" across about 2,400 words, near 3-5 per 1k
- "our" per 1k | matches advisor (slightly) | "our architecture", "our analysis", "our work" about a dozen times
- Person noun | matches advisor | "subscribers" and "users"; "users" in "over 5000 users" [P16]
- Descriptives | matches neither | medians and means in prose without SD
- Effect sizes | matches advisor | none
- Caption style | matches advisor | "Traffic from Top 10 Applications" no final period
- Definition before use | matches student | metrics defined in a separate sentence ahead of figure paragraph [P21]
- Roadmap | matches advisor | one sentence semicolon-joined [P10]
- Oxford comma | matches advisor | "Google, Facebook and Apple"; "audio, video and images" (no serial comma)
- Spaced units | matches student | "27 KBytes", "79 ms" spaced
- "ms" vs "milliseconds" | matches student | "100 ms" and "900 ms"; no "milliseconds"
- Conclusion future work | matches neither | no future-work sentence
- Method design sentence | matches advisor | "we conduct a deep study" in abstract (present tense)
- "since" per 1k | matches advisor | "Since propagation delays over 100 ms are unlikely" [P29]; "Since video is projected" [P40]
- Subordinator-initial sentences | matches advisor | "Since...", "While...", "Because of...", "Although..." openers
- Transition-initial sentences | matches advisor | "However," "Thus," "Meanwhile," "Unfortunately,"
- Citation rate | matches advisor | bracketed numbers in nearly every paragraph
- Headline N | matches neither | "over 5000 devices", no spelled-out N
## E. If a writer with the student's habits imitated this paper
1. They would call the people "players" or "participants"; this paper says "subscribers", "users", "carriers".
2. They would report SD or CIs; this paper reports medians, percentages and quantiles only.
3. They would add effect sizes and tests; this paper has no inference.
4. They would write fragment captions with final period; this paper uses title-case noun phrases with no period.
5. They would write a "Future work could ..." closing; this paper has none in the conclusion.
6. They would put the metric definition inside the figure paragraph; here metric definitions come first [P21].
7. They would use "milliseconds" or past tense results; this paper uses "ms" and present tense.
8. They would hedge with "perhaps"-free declaratives; this paper hedges with "may mean", "might", "likely" after numbers.
## F. Register and word choice
- Academic vocabulary:
  - "propelled" - "have propelled subscribers to access many Internet services"
  - "protected by" - "is protected by TLS/SSL"
  - "differentiate" - "can differentiate QoS classes"
  - "constitutes" - "constitutes 25% of YouTube's overall traffic"
  - "warrants" - "warrants special attention"
  - "prolific" - "most prolific domains"
  - "mistakenly" - "mistakenly identify Netflix video traffic"
  - "ineffective" - "their method is ineffective"
  - "exhibit" - "exhibit heavy-tailed tendencies"
  - "comprises" - "QUIC comprises over 60% of UDP traffic"
  - "payload agnostic" - "classification that is payload agnostic"
  - "accrue" - "used to accrue statistics"
  - "illustrate" - "ineffective for illustrating HTTP use"
  - "per-flow" - "per-flow billing"
  - "vantage points" - "many different Internet vantage points"
- Nominal style:
  - "traffic differentiation through QoS Class Identifiers"
  - "analysis of the data takes considerable effort"
  - "Confirmation of results that may appear elsewhere"
  - "Retransmission of SYN/SYN-ACK"
  - "radio access network optimization"
  - "video detection over encrypted channels"
  - "growth in firewall and TLS/SSL use"
  - "the deployment of QUIC presents new challenges"
- Plain spots:
  - "Surprisingly, 14% of TCP flows are never successfully established" [P24]
  - "Who is the King of the Hill?" title and "king of the hill" [P1]
  - "most flows are "dragonflies"" with "tortoises" and "elephant" flows [P23, P27]
- Verbs:
  - (a) authors: present (conduct, collect, analyze, estimate, classify, differentiate, present, describe, focus, use); past for data collection (extracted, mirrored, gather).
  - (b) data: show, depict, account for, contribute, suggest, exhibit, dominate, constitute, comprise, deliver.
  - "we conduct a deep study over a tier-1 U.S. wireless carrier"
  - "Figure 3(b) depicts CDFs of flow volume"
  - "YouTube accounts for 22% of traffic volume"
  - "This suggests focusing throughput treatments"
- One-sentence fingerprint:
  1. "To the best of our knowledge, our QUIC traffic analysis is the first published from a carrier's perspective." [P1]
  2. "Confirmation of results that may appear elsewhere is valuable as it suggests stability" [P4]
  3. "From the graph, most flows are "dragonflies" (lasting less than 2 seconds) [13]" [P23]
  4. "Surprisingly, 14% of TCP flows are never successfully established" [P24]
  5. "This may mean that Google has moved its default services to IPv6 for the North American market." [P31]
