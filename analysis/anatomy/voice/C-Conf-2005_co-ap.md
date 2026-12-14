# Voice: Performance Analysis of the Intertwined Effects between Network Layers for 802.11g Transmissions (C-Conf-2005_co-ap)
claypool_lab | 2005 | Proceedings of the 1st ACM Workshop on Wireless Multimedia Networking and Performance Modeling (WMuNeP)

Counts are rough, read by eye from the extracted text (about 53 paragraphs, about 150 sentences, about 2,600 words including captions).

## A. Section by section

### Abstract
- Moves in order:
  - Context: home users share one WLAN connection to the Internet [P1].
  - Gap: prior studies focus on wireless channel characteristics [P1].
  - Aim: "This paper examines the intertwined effects on performance of the user applications" [P1].
  - Finding: the overall WLAN performance depends on the interaction of layers, not only channel quality [P1].
  - Implication: "These results imply that effective WLAN performance modeling needs to include details on multiple network layers." [P1]
- Sentence shapes: 5 sentences, each 25 to 40 words. Openers: "While the canonical behavior", "Recent research has attempted", "This paper examines the", "The study provides empirical", "These results imply that". Present tense throughout. Actor is "this paper" or "the study". No "we".
- Templates:
  - "While {common setting}, the most common configuration is {setup}." (about 15 words)
  - "Recent research has attempted to assess {effect} by employing {methods}." (about 12 words)
  - "This paper examines the intertwined effects on {outcome} of {factors}." (about 12 words)
  - "The study provides empirical evidence that suggests {finding}." (about 9 words)
  - "These results imply that effective {model} needs to include details on {factors}." (about 14 words)
- Quotes: [P1] "The study provides empirical evidence that suggests the overall performance of a WLAN" ; [P1] "These results imply that effective WLAN performance modeling needs to include details on multiple network layers."

### Introduction
- Moves in order:
  - Context: home WLANs on one broadband link [P2]. "Such a configuration allows several home residents to concurrently access the Internet" [P2].
  - Growth trend with citation: "growth in WLAN deployment at universities [9]" [P2].
  - Literature sweep: modeling and measuring work [P3].
  - Gap: "However, the results thus far focus only on analyzing [10] and measuring performance at the wireless MAC layer [2]" [P4].
  - Scope of this paper: "This paper provides insight into the performance interconnection of simultaneous applications" [P5].
  - Numbered contributions, one clause each, closed by a summary sentence: "The sum of these contributions illustrate the intertwined effects between network layers" [P6].
- Sentence shapes: openers "It is increasingly common", "Furthermore, growth in WLAN", "This growth in WLAN use", "Recent research has investigated", "This research has shown that", "However, the results thus far". Present and present perfect. Cited work is the subject ("Heusse et al. [10]", "Previous work [13] indicates"). Contributions are inline numbered "1) ... 2) ..." with semicolons. No roadmap sentence.
- Templates:
  - "It is increasingly common for {users} to {action} via {technology}." (about 12 words)
  - "{Prior work} has shown that when {condition}, the performance of all hosts can degrade considerably." (about 17 words)
  - "The contributions of this paper include: 1) {result}; 2) {result}." (about 12 words)
  - "The sum of these contributions illustrate {claim}." (about 10 words)
- Quotes: [P2] "Such a configuration allows several home residents to concurrently access the Internet"; [P6] "The contributions of this paper include: 1) confirmation of the performance anomaly"

### Related work
- Moves in order:
  - Scope: "Understanding the performance of a flow traversing over a wired Internet environment" is the topic [P7].
  - Filter: "this section considers only related work that focuses on capturing the interactions between wireless hosts" [P8].
  - Analytic models, one clause each: "Cali focuses on theoretical WLAN efficiency" and "Bianchi extends this analytic model" [P9].
  - Limit of analytic models: "they fail to account for significant aspects of newer wireless schemes" [P10].
  - Measurement study as the turn: "However, recent WLAN measurement studies provide new insights into these issues." [P10]
  - Subject-verb summary of each cited study: "Heusse et al. [10] introduce the term performance anomaly" [P11]; "Bai and Williamson [2] measure the performance of two hosts" [P12].
  - Critique: "While they assume degraded wireless capacities are actually due to bad transmission quality" [P11].
  - Closing contrast: "Note, both of these studies ([17] and [1]) involve individual constant rate transmissions" [P14].
- Sentence shapes: cited work in present tense ("introduce", "measure", "examine", "focuses", "extends"). Literature as a whole in present perfect ("Recent research has investigated"). A few specific results in simple present ("Their results show that"). Sentences often open on the author name or "Note,". Surname plus bracketed number is the grammatical subject.
- Templates:
  - "{Author} et al. [n] introduce the term {term} to characterize {phenomenon}." (about 14 words)
  - "{Author} and {Author} [n] measure {metric} of {hosts} streaming {traffic}." (about 14 words)
  - "While these {models} emphasize {claim}, they fail to account for {gap}." (about 15 words)
  - "Note, both of these studies ([n] and [m]) involve {scope}." (about 12 words)
- Quotes: [P11] "Heusse et al. [10] introduce the term performance anomaly"; [P12] "Their results show that a mobile host streaming over UDP can suddenly enter a location with bad wireless connectivity" (19 words); [P10] "they fail to account for significant aspects of newer wireless schemes"

### Methodology (Sections 3.1 to 3.3)
- Moves in order:
  - Purpose: "This section discusses the experimental methodology used to investigate the multi-layered impact" [P15].
  - Tool inventory, pointed to a table: "Table 1 lists the tools employed in this study" [P16].
  - Justified custom tool after a failure: "Preliminary experiments revealed that since the standard ICMP ping" [P21], then "Thus, a customized ping tool using UDP packets was built" [P21].
  - Hardware and software specification, with overhead check: "the assumption is the measurement tools do not significantly impact wireless performance" [P25].
  - Setup and location classification with dBm thresholds [P26].
  - Workload choice with reasons [P28]. Environment control [P30]. Repeat-run consistency check [P31].
- Sentence shapes: method facts in past tense or passive ("were installed", "was enhanced", "were placed", "were conducted"). Figure sentences and general statements in present ("Figure 1 shows", "the tools together consume"). Subordinate openers for constraints: "Since host mobility", "Although these tools", "To verify", "To reduce". Subjects are things, not people: "the tools", "this study", "all experiments", "a single server". Long sentences that stack clauses with commas, and a few agreement slips ("Each of the nine cases in Table 2 were repeated three times" [P31]).
- Templates:
  - "This section discusses the experimental methodology used to investigate {phenomenon}." (about 12 words)
  - "{Tool} was enhanced to collect {metric list} at the {layer} layer." (about 14 words)
  - "Since {constraint}, all experiments involve {setup}." (about 8 words)
  - "To reduce the potential variability of {source} (as noted in [n]), the {devices} were placed in exactly the same locations." (about 20 words)
- Quotes: [P26] "Since host mobility is not part of this study"; [P30] "All experiments were conducted at night when no moving people were around"; [P26] "Location identification and classification come from previous experiments [13]"

### Results and analysis (Section 4, 4.1 to 4.3; no separate discussion section)
- Moves in order:
  - Figure entry point: "The analysis begins with Figure 3 where the application layer throughputs" [P33].
  - Single-host baseline with a number and a comparison to theory: "the average throughput of 18.8 Mbps for the single host is significantly lower than the 54 Mbps maximum" [P33].
  - Comparison across cases, with a "Comparing ... shows that" sentence: [P34].
  - Mechanism: "The drop in the throughput of the host in the good location in case 3 is due to" the 802.11 DCF [P35].
  - Consistency with prior work: "These results are consistent with the anomaly discussed by Heusse et al. [10]" [P35].
  - Hand-off to the next layer: "Wireless retry behavior alone cannot explain the performance difference" [P36]; "To get more insight into the recorded performance, it is necessary to also consider packet behavior at higher layers" [P36].
  - Layer-by-layer argument, each step with a contrasting sentence: "However, Figure 8(b) presents a completely different picture" [P39].
  - Section closes with a refinement of prior work: "This suggests a refinement of the results in [2]" [P41].
- Sentence shapes: figures are the subject, present tense ("Figure 3(a) displays", "Figure 8(b) presents"). Hosts and the AP queue are subjects with present verbs ("host B ... records", "the AP queue does not fill up"). "Thus," and "However," open many paragraphs. Some sentences are long chains with "while" clauses.
- Templates:
  - "{Figure N} shows {measure} for case {N}." (about 8 words)
  - "{Host} in {location} records an average {metric} of about {number}, while {host} at {location} has {number}." (about 18 words)
  - "{Effect} is due to {mechanism}." (about 6 words)
  - "These results are consistent with {prior result} [n]." (about 9 words)
  - "This suggests a refinement of the results in [n], showing {claim}." (about 11 words)
- Quotes: [P36] "Wireless retry behavior alone cannot explain the performance difference between case 3 and case 4."; [P39] "The 5 Mbps UDP stream is unresponsive to the limited wireless capacity and overflows the AP queue"; [P41] "This suggests a refinement of the results in [2]"

### Discussion
- Absent as a section. Interpretation sits inline in Section 4 ("Thus", "This suggests", "The critical point is that"). The most explicit interpretive sentence: [P44] "The critical point is that the performance is not simply explained by the host being at a bad location".

### Limitations
- Absent as a section. One hedged sentence in the conclusion [P53]: "While the performance measurements in this paper are from a real 802.11 network" ; "the effects of cross traffic such as AP beacons and WLAN traffic to other APs were not controlled" [P53].
- Template: "While the {measurements} in this paper are from {setting}, the effects of {factor} were not controlled." (about 20 words)

### Conclusion and future work
- Moves in order:
  - Restatement of scope: "This paper takes a step towards providing a better understanding of 802.11 networks" [P46].
  - Method summary: "Carefully designed experiments with previously developed tools induce heavy load on a real 802.11g wireless network" [P46].
  - Findings: "Our experiments demonstrate that multiple 802.11g conversations sent through a common wireless access point" [P47], then numbered findings, each a topic sentence ("1. Network layer queues...", "2. The choice of transport protocol impacts performance.", "3. Application layer behavior also impacts wireless performance.") [P48-50].
  - Comparison to other work: "The significance of the above observations can be seen in recent work by Yoo et al. [11]" [P51].
  - Limitation: see Limitations above [P53].
  - Future work: "Future work includes building an analytic model that encompasses wireless contention, the AP queue, and an application" [P52].
- Sentence shapes: present tense for findings, "Future work includes ..." for future work, and "As a starting point, ..." before a simplifying suggestion. Declarative topic sentences: "The choice of transport protocol impacts performance."
- Templates:
  - "This paper takes a step towards {goal}." (about 10 words)
  - "Our experiments demonstrate that {finding} {cause}." (about 10 words)
  - "{Factor} impacts {outcome}." (about 4 words)
  - "Future work includes building {model} that encompasses {factors}." (about 11 words)
  - "As a starting point, {component} can likely be modeled as {simple case}." (about 13 words)
- Quotes: [P46] "This paper takes a step towards providing a better understanding of 802.11 networks"; [P52] "As a starting point, the application can likely be modeled as a bulk download"; [P49] "TCP flows self-contend with their own acknowledgments"

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure and panel, then state what it shows: "For comparison, Figure 3(a) displays 50 seconds of measured throughput for case 1" [P33].
  2. Give the value with its unit: "the average throughput of 18.8 Mbps for the single host" [P33].
  3. Turn to the contrasting case or figure: "Comparing the wireless signal strength (received signal strength indicator, or RSSI) in case 2" [P34].
  4. Say where the same effect shows up in a second figure: "This is reflected in the wireless target channel capacities in Figure 5" [P34].
  5. Interpret with a mechanism or a citation.
  - Captions do the same work in shorter form, for example "Figure 6(b) graphs throughput for case 4 where host A at a good location downloads a file" (caption text).
- Every distinct format used for statistics and numbers (each quoted once):
  - Decimal mean with spaced unit: "the average throughput of 18.8 Mbps" [P33].
  - Percent with about: "a retry fraction of about 0.2" [P36] (proportions as decimals, not percent).
  - Percent sign: "about 3% of the processor time" [P25].
  - Spelled ordinal range: "between the 50th and 100th second" [P30].
  - Threshold, unspaced unit: "an average SignalStrength ≥−70dBm" [P26].
  - Resolution with multiplication sign: "352 × 288" [P29].
  - Compound adjective spelled out: "a two minute video clip" [P31] (text: "two minute video clip").
  - No standard deviations, confidence intervals, p-values or effect sizes. "significantly lower" is used in the plain sense [P33].
- Tense, person and hedging in results: results and figure statements in present tense ("shows", "displays", "presents", "is reflected"). Methods in past. "This paper" as actor, hosts as the other actors. Hedges are "about", "approximately", "nearly", "slightly", "clearly", "suggests". Before a number: "the average ... of" or "receives an average throughput of". After a number: a contrast or an interpretive "Thus," sentence. The paper says "approximately half the throughput obtained by the single host" in a caption.
- Number load: values live mostly in the prose and in the figure captions. Tables hold cases. Figures carry the CDFs and time series. A typical results sentence carries 2 numbers. The most number-dense prose sentence: "a good location has an average SignalStrength ≥−70dBm and a bad location has an average SignalStrength ≤−75dBm" [P26]. A caption-level example: "host A receives an average throughput of 9.3 Mbps and host B receives 9.6 Mbps" (Figure 3(b) caption).

## C. Characteristic words
1. However, — "However, when host B is at a bad location its average target channel capacity falls below 11 Mbps." [P34]
2. Thus, — "Thus, the average throughput of all hosts is reduced to the throughput of the host" [P35]
3. Note, — "Note, both of these studies ([17] and [1])" [P14]
4. While (subordinator) — "While these analytic models emphasize that wireless link layer contention" [P10]
5. Since (cause) — "Since DCF provides all hosts with an equal probability" [P35]
6. Although — "Although these tools are deployed concurrently" [P25]
7. consistent with — "These results are consistent with the results from [2]" [P41]
8. demonstrate — "The six graphs in the figure demonstrate that the performance patterns" [P31]
9. suggests — "This suggests a refinement of the results in [2]" [P41]
10. alone — "Wireless retry behavior alone cannot explain the performance difference" [P36]
11. stark contrast — "This lies in stark contrast to the previously analyzed UDP stream" [P43]
12. critical point — "The critical point is that the performance is not simply explained" [P44]
13. indicative of — "The initial throughput spikes ... are indicative of the streaming servers" [P44]
14. regardless of — "regardless of the location of host B" [P34]
15. approximately — "approximately half the throughput obtained by the single host" (Figure 3 caption)
16. about (hedge) — "records an average retry fraction of about 0.2" [P36]
17. in an attempt to — "in an attempt to “thin” the stream to match the observed capacity" [P44]
18. namely — "namely when one host has good wireless connectivity" [P46]
19. home users / users (person noun) — "the canonical behavior of today's home Internet users" [P1]
20. can be attributed to — "This moderate increase in round-trip time can be attributed to" (Figure 9 caption)

## D. Against the reference profiles
Rows are judged from this paper alone, with rough counts. "Matches neither" means the paper is clearly off both profiles.
- Paragraph (sentences per paragraph) | matches advisor | body paragraphs about 60 to 100 words and 3 to 4 sentences, close to 71 words and 3.1 sentences
- One-sentence paragraphs | matches student | about 6 of 53 paragraphs (about 11%) are one sentence, well under the advisor's 24%
- "we" per 1k words | matches neither | almost none; "This paper" carries the actor role, "we" is absent in the body
- "our" per 1k words | matches neither | rare; "Our experiments demonstrate that" [P47] is the main use
- Past-tense verb share | matches student | methods section is heavily past ("were installed", "was built", "were conducted") with a long tail of present in results (rough)
- Present-tense verb share | matches advisor | results, related work and the conclusion are present throughout
- Related work tense | matches advisor | present for cited work: "Heusse et al. [10] introduce the term performance anomaly" [P11]
- Own earlier work | matches student | passive or third-person citation: "previously developed [13] measurement tools" [P16]
- Hedges per 1k | matches advisor | roughly 10 to 14 per 1k ("about", "approximately", "suggests", "likely", "may")
- Subordinator-initial sentences | matches advisor | about 8% of sentences open with "While", "Since", "Although", "When" (rough, about 12 of 150)
- Transition-initial sentences | matches advisor | about 10% open with "However,", "Thus,", "Note," (rough)
- "since" per 1k | matches advisor | about 4 uses ("since the standard ICMP ping", "Since host mobility"), about 1.5 per 1k
- "while" per 1k | matches student | about 8 uses, about 3 per 1k (closer to the student's 2.65 than to 2.21; weak)
- Citation rate per 1k | matches neither | about 10 per 1k, above both profiles
- Oxford comma share | matches student | used in every list: "network layer, transport layer, and application layer" [P5]
- Spaced units per 1k | matches student | "5 Mbps", "200 ms", "500 ms", "18.8 Mbps" (about 10 per 1k)
- "ms" / "milliseconds" per 1k | matches student | "500 ms" and "200 ms" are the main forms; "milliseconds" once [P21]
- Decimals per 1k | matches student | about 6 per 1k ("18.8", "9.3", "0.05", "0.2")
- Person noun | matches advisor | "home users" [P2], "Internet users" [P1]; "hosts" and "clients" also
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | noun phrase with no final period: "Table 1: Measurement Tools", "Figure 5: Wireless Channel Capacities"
- Definition before use | matches student | RSSI defined inside the figure paragraph: "(received signal strength indicator, or RSSI)" [P34]
- Conclusion future work | matches student | "Future work includes building an analytic model" [P52], opens with "Future work", no "Our future work is to"
- Method sentence about the design | matches advisor | "This paper examines the intertwined effects ... via carefully designed experiments" [P1]
- Numbers per 100 words | matches student | results prose is number-dense, about 3 to 4 per 100 words (rough)

## E. If a writer with the student's habits imitated this paper
1. Writing "we designed and executed" or "we show". This paper uses "This paper examines ... via carefully designed experiments" [P1]; the body avoids "we".
2. Writing "our" as the default actor. The paper uses "this paper" and "the study"; "Our experiments demonstrate" [P47] is the only real use.
3. Writing cited work in past tense ("Heusse et al. found"). The paper writes "Heusse et al. [10] introduce" and "Bai and Williamson [2] measure" [P11, P12].
4. Using "players" or "participants" for the people in the study. The paper says "users" and "hosts" (for example "home users" [P2]).
5. Explaining RSSI or other measures in a separate definition sentence. This paper defines it inline, inside the figure paragraph [P34].
6. Writing captions as full sentences with a final period. Captions here are noun phrases with no final period ("Figure 5: Wireless Channel Capacities").
7. Adding significance tests, SD, or effect sizes after a mean. The paper states "18.8 Mbps" and calls it "significantly lower" with no test [P33].
8. Opening many sentences with short, punchy declaratives. The paper's sentences are long and chained with "Thus," and "However," [P36, P39] and it rarely writes a standalone one-line claim.

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists):
  1. interconnection for "connection": "the performance interconnection of simultaneous applications" [P5]
  2. exacerbated for "made worse": "is exacerbated when one client has bad wireless connectivity" [P48]
  3. insulates for "shields": "The wireless MAC layer thus insulates the IP layer above" [P37]
  4. unresponsive for "does not back off": "is unresponsive to the limited wireless capacity" [P39]
  5. contention for "competition": "channel contention that lowers effective throughput" [P47]
  6. backlog as a verb for "pile up": "causes the UDP traffic to backlog" [P13]
  7. degrade for "make worse": "can degrade considerably" [P4]
  8. intertwined for "connected": "the intertwined effects between network layers" [P6]
  9. stark contrast for "very different": "This lies in stark contrast to" [P43]
  10. indicative of for "a sign of": "are indicative of the streaming servers" [P44]
  11. dominates for "is the main factor": "the anomaly dominates performance only when" [P6]
  12. heterogenous for "mixed": "heterogenous host protocols can push the performance bottleneck" [P6]
  13. approximately half for "about half": "approximately half the throughput" (Figure 3 caption)
  14. encompasses for "covers": "an analytic model that encompasses wireless contention" [P52]
  15. sparse for "few": "the data points are sparse for the tail of the CDFs" [P40]
- Nominal style (noun-heavy, built on nominalizations):
  1. "channel contention that lowers effective throughput" [P47]
  2. "capturing the interactions between wireless hosts" [P8]
  3. "the wireless target channel capacities" [P34]
  4. "the performance measurements in this paper" [P53]
  5. "Location identification and classification come from previous experiments" [P26]
  6. "the performance interconnection of simultaneous applications" [P5]
  7. "wireless link layer contention impacts performance" [P10]
  8. "the effective capacity at the wireless link" [P48]
- Plain spots (deliberately plain):
  1. "Figure 1 shows the experimental setup." [P24]
  2. "The analysis begins with Figure 3 where the application layer throughputs" [P33]
  3. "All experiments were conducted at night when no moving people were around" [P30]
- Verbs:
  - (a) What the study or authors do: examines, provides, introduce, measure, investigate (roughly 5 main verbs; "investigate", "conduct", "leverage", "extend", "focus" are also used).
    - Quote, typical 1: "This paper examines the intertwined effects" [P1]
    - Quote, typical 2: "Heusse et al. [10] introduce the term performance anomaly" [P11]
  - (b) What the data show: show, demonstrate, suggest, imply, indicate (also "reflect", "illustrate", "reveal").
    - Quote, typical 3: "The six graphs in the figure demonstrate that the performance patterns" [P31]
    - Quote, typical 4: "This suggests a refinement of the results in [2]" [P41]
- One-sentence fingerprint (5 sentences a reader would most easily recognize as this author):
  1. "These results imply that effective WLAN performance modeling needs to include details on multiple network layers." [P1]
  2. "Host B in a bad location has many wireless frames retransmitted, but the UDP packet loss is near zero, comparable to that of host A." [P37]
  3. "The critical point is that the performance is not simply explained by the host being at a bad location" [P44]
  4. "Thus, the average throughput of all hosts is reduced to the throughput of the host with the lowest channel capacity." [P35]
  5. "This lies in stark contrast to the previously analyzed UDP stream in a bad location" [P43]
