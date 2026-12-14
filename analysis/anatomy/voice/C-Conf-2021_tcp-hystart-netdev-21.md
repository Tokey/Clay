# Voice: TCP HyStart Performance over a Satellite Network (C-Conf-2021_tcp-hystart-netdev-21)
claypool_lab | 2021 | Proceedings of the 0x15 NetDev Conference
## A. Section by section
### Abstract
- Moves in order: Background: how slow start is designed; Mechanism: HyStart and its default; Problem: premature exit; Stakes: high-bandwidth high-latency links; Method: buffers then HyStart on/off, isolated and simultaneous; Finding: about half the throughput.
- Sentence shapes: "TCP slow start is designed", "To avoid overshooting, TCP", "Unfortunately, HyStart may also", "This is especially problematic", "This paper evaluates TCP", "Analysis shows HyStart on". Present tense, active with the paper or the protocol as actor; one paragraph of 6 sentences, long sentences (25-40 words); one parenthetical "(on by default in Linux)"; one number ("about half").
- Templates: "{Protocol} is designed to {goal}, but {contrast}." | "Unfortunately, {X} may also {failure}, making it {consequence}." | "This paper evaluates {X} over {setting}." | "Analysis shows {X} significantly degrades {Y}, with {number}."
- Quotes: "Unfortunately, HyStart may also exit slow start prematurely, making it take longer for TCP to reach intended bitrates." [P1]; "This is especially problematic for links with high bandwidth and high latency" [P1]
### Introduction
- Moves in order: Mechanism and tradeoff: slow start and HyStart explained; Default and importance: Linux default, satellite growth; Gap: few real studies; Contribution: experiments; Findings preview; Roadmap.
- Sentence shapes: "During slow start, TCP increases", "Since packet losses are harmful", "Unfortunately, exiting early can", "Despite this, the original HyStart", "Of particular interest are satellite", "To the best of our". Present tense, "we" rare in the introduction (appears in P5 only); mixture of long sentences with since-clauses; numbers cited with brackets [17].
- Templates: "Since {harm}, {X} seeks to avoid {harm} by {action}." | "Despite their importance, there are few published studies measuring {X} [{n}]." | "To the best of our knowledge, there is no prior work assessing {X}." | "The rest of this report is organized as follows: {S1} describes {X}, ..."
- Quotes: "In other words, slow start has a double-edged sword" [P2]; "To the best of our knowledge, there is no prior work" [P4]
### Related Work
- Moves in order: Section intro; per-paper summaries grouped under "TCP Slow Start" and "TCP over Satellite Networks"; "Our Work" differentiation.
- Sentence shapes: "Ha and Rhee [10] identify", "They propose Hybrid Slow Start", "Zong et al. [20] propose", "Li et al. [14] look to", "Their results confirm", "Simulation results show". Present tense throughout; cited authors act; "They" opens second sentence; parentheses hold evaluation parameters; each paper takes 2-3 sentences.
- Templates: "{Authors} [{n}] propose {X} that {does}." | "They evaluate {X} in {setting} and show {result}." | "Evaluation shows some promise to their approach, but implementation is only via simulation." | "Our work extends the above work by {A}, {B} and {C}."
- Quotes: "Ha and Rhee [11] continue their work with evaluation over a broader set of systems" [P10]; "Our work extends the above work by using a commercial satellite Internet network, not simulation" [P16]
### Methodology
- Moves in order: Overview sentence; Testbed rationale; hardware; network path; gateway and PEP; own earlier work; download procedure.
- Sentence shapes: "We setup a Viasat satellite", "Our servers are configured", "The client is a Linux", "The servers connect to our", "The performance enhancing proxy", "We compare the performance". Present tense, active "we"/"our"; short declarative hardware sentences; numerous units and parenthetical glosses "(i.e., wired)".
- Templates: "We setup {X} so as to represent {role}." | "The {A} connects to {B} via {link}." | "{X} is disabled for all experiments in order to {reason}." | "The client initiates a connection to {server} via {tool}, downloading {size}."
- Quotes: "Our testbed is depicted in Figure 1." [P19]; "After cycling through each setting, the client pauses for 1 minute." [P24]
### Results
- Moves in order: Section intro; background on kernel buffers; figure introduction with reading guide; "From the graphs" reading; next-step motivation; recommendation; HyStart analysis; competing flows; recommendation.
- Sentence shapes: "Keeping the wmem default settings", "Figure 2 depicts the results", "From the graphs, the throughput", "Noting that throughputs are limited", "However, when the maximum", "Computing Jain's fairness index". Present tense for what the figure shows, "we" for actions; sentences long, many embedded clauses; numbers inline in parentheses.
- Templates: "Figure {N} depicts the results." | "From the graph, {cond} has a significant benefit to {metric}." | "For {size} ({n} MBytes), {A} takes about {ratio} ({x} versus {y} seconds)." | "Since we observed {X}, we recommend {Y}."
- Quotes: "From the graph, HyStart off has a significant benefit to download times." [P42]; "Both graphs show the means for 5 runs bounded by 95% confidence intervals." [P44]
### Discussion
- absent (interpretation is folded into results paragraphs and "Recommendation" subsections).
### Limitations
- absent as a section; scoping appears in "Further tests over a wide range of network conditions" [P48] and "Over our satellite link" [P52].
### Conclusion and future work
- Moves in order: Restates design vs failure; This paper presents; buffer findings; HyStart findings with numbers; usefulness claim; future work.
- Sentence shapes: "HyStart is designed to", "This paper presents results", "Analysis of the results shows", "Over our satellite link, TCP", "The insights on buffer", "There are several areas". Present tense; "this paper" as actor; numbers restated ("7 seconds versus 14 seconds").
- Templates: "{X} is designed to {A}, but {X} itself can degrade performance if {B}." | "Analysis of the results shows {finding}, owing to {cause}." | "The insights on {A} should be useful for improving {B}." | "There are several areas we are keen to pursue as future work."
- Quotes: "The insights on buffer sizes and HyStart should be useful for improving TCP performance" [P53]; "There are several areas we are keen to pursue as future work." [P54]
## B. Results reporting
- Figure introduction: (1) state the setup held constant, (2) "Figure N depicts the results.", (3) describe layout/axes/colors, (4) "From the graphs, ..." reading. Examples: "Keeping the wmem default settings, we evaluate the effects of manually changing rmem" [P30]; "The graphs are as for Figure 2, but here the wmem settings have all been increased." [P32]
- Number formats: "(6 versus 9 seconds)" [P42]; "about 50% longer" [P42]; "about 2x longer" [P42]; "95% confidence intervals around the mean" [P30]; "a fairness of 0.56 for the first 15 seconds" [P45]; "(median 597 ms, mean 597.5 ms, standard deviation 16.9 ms)" [P23]; "140Mb/sec × 0.6sec = 10.5MBytes" [P24].
- Tense, person, hedging: present tense for what graphs show, past for what was observed ("we did not observe"); "we" for actions; hedges "about", "approximately", "appears", "probably". Before a number: a "From the graph" frame; after a number: interpretation ("which translates to faster Web page downloads").
- Number load: values live in prose and figures; no tables; a typical results sentence carries 2-4 numbers. Most dense: "For the smallest objects (1 MByte), HyStart on takes about 50% longer (6 versus 9 seconds)." [P42]
## C. Characteristic words
1. "From the graph(s)" - "From the graphs, the throughput for receiver auto-tuning is similar" [P31]
2. "about" - "about half that of HyStart off" [P1]
3. "Unfortunately" - "Unfortunately, HyStart may also exit" [P1]
4. "However" - "However, when the maximum is doubled" [P33]
5. "Conversely" - "Conversely, when one of the TCP flows has HyStart off" [P46]
6. "versus" - "HyStart on versus HyStart off" [P5]
7. "we next" - "we next investigate increasing sender-side limits" [P32]
8. "depicts" - "Figure 2 depicts the results." [P30]
9. "significantly" - "significantly limits start-up performance" [P6]
10. "approximately" - "approximately long enough to download 50 MBytes" [P39]
11. "To the best of our knowledge" [P4]
12. "In other words" [P2]
13. "Despite" - "Despite this, the original HyStart" [P3]
14. "Of particular interest" [P3]
15. "we recommend" - "we recommend auto-tuning remain enabled by default" [P36]
16. "i.e." in parentheses - "(i.e., wired)" [P3]
17. "Lastly" - "Lastly, we analyze the effects" [P44]
18. "translating to" - "translating to faster Web page downloads" [P6]
19. "particularly" - "particularly damaging" style: "This can be particularly damaging" [P2]
20. "as comparable ... as possible" - [P5]
## D. Against the reference profiles
Mean sentence length | matches advisor | many sentences 25-40 words, e.g. P2, P3
One-sentence paragraphs | matches advisor | P8, P17, P25, P26, P38, P53 (about 6 of 54)
"we" per 1k | matches advisor | we appears mostly in methods; roughly 3-4 per 1k
Related work tense | matches advisor | "identify", "propose", "show", "evaluate"
Own earlier work | matches advisor | "Our previous work [6] assessed" with third-person verbs
Headline N | matches neither | no participants
Person noun | matches neither | no users or players; "client" and "flows"
Descriptives | matches advisor | "median 597 ms, mean 597.5 ms, standard deviation 16.9 ms"
Effect sizes | matches advisor | none
Caption style | matches advisor | "HyStart on/off start-up" no final period; "HyStart on/off overall." with one
Roadmap | matches advisor | one sentence, comma-joined
Spaced units | matches student | "1 GByte", "144 Mb/s", "1.30GHz" mixed
"ms" vs "milliseconds" | matches advisor | "about 550 milliseconds" used more than "ms"
Oxford comma | matches student | "Linux, FreeBSD and Windows XP" does not use it; "Intel, ... " mixed, matches advisor
"since" per 1k | matches advisor | "Since packet losses are harmful", "Since HyStart primarily affects" (about 4 uses in 2.5k words)
Conclusion future work | matches advisor | "There are several areas we are keen to pursue"
Method sentence about the design | matches advisor | "we setup a testbed, serially bulk-download data"
## E. If a writer with the student's habits imitated this paper
1. They would add numbered research questions; this paper states goals as one "This paper evaluates" sentence.
2. They would use past tense for related work ("found"); this paper uses present ("identify", "propose").
3. They would report effect sizes and test statistics; this paper reports only means with 95% confidence intervals and ratios.
4. They would define terms in a separate sentence before figures; this paper defines within figure paragraphs ("The text in bold at the top highlights...").
5. They would write a Limitations paragraph; this paper only notes "Further tests ... are needed".
6. They would say "players" or "participants"; this paper talks about flows, clients, servers.
7. They would write fragment captions with periods throughout; this paper mixes fragments with and without periods.
8. They would use a Discussion section; this paper puts "Recommendation" subsections right after results.
## F. Register and word choice
- Academic vocabulary: "overshoot" ("potential for low throughput caused by loss from a slow start overshoot"); "ubiquitous" ("their ubiquitous network connectivity"); "subsequently" ("and subsequently assessing"); "prematurely" ("exit slow start prematurely"); "impede" ("does not impede exponential window growth"); "substantial" ("Their analysis shows substantial improvements"); "indicative of" ("This is indicative of algorithm performance"); "persist" ("These effects persist when TCP flows compete"); "owing to" ("owing to buffer limits that are reached"); "in tandem" ("individually and in tandem"); "degrade" ("significantly degrades TCP start-up performance"); "conservative" ("begin at a conservative bitrate"); "shortcoming" ("To address this shortcoming"); "corresponding" ("with corresponding unfairness"); "essential" ("an essential part of modern network infrastructures").
- Nominal style: "management of queue lengths" not present; actual phrases: "congestion window"; "queue management"; "adaptive coding and modulation"; "transmission capacities"; "buffer sizing"; "performance enhancing proxy"; "round-trip time Internet communication"; "implementation is only via simulation"; "bandwidth-delay product".
- Plain spots: "Despite this, the original HyStart has been enabled by default" [P3]; "In other words, slow start has a double-edged sword" [P2]; "Lastly, we analyze the effects" [P44].
- Verbs: study/authors: evaluate, assess, compare, analyze, recommend, explore, investigate, setup, present, extend. Data: show, depict, limit, degrade, translate, persist, perform, exit, grow, ramp up.
  - evaluate: "This paper evaluates TCP HyStart performance" [P1]
  - show: "Simulation results show improvements to throughput over TCP Reno." [P12]
  - recommend: "we recommend auto-tuning remain enabled by default" [P36]
  - limit: "TCP sender and receiver buffer settings limit performance" [P6]
- Fingerprint sentences:
  1. "In other words, slow start has a double-edged sword" [P2]
  2. "To the best of our knowledge, there is no prior work assessing the performance of TCP HyStart over actual satellite networks." (over 25 words; fragment: "there is no prior work assessing the performance of TCP HyStart") [P4]
  3. "From the graph, HyStart off has a significant benefit to download times." [P42]
  4. "Noting that throughputs are limited even for large rmem settings, we next investigate increasing sender-side limits" [P32]
  5. "There are several areas we are keen to pursue as future work." [P54]
