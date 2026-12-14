# Voice: The Effects of a Performance Enhancing Proxy on TCP Congestion Control over a Satellite Network (C-Conf-2022_sat-pep-22)
claypool_lab | 2022 | Proceedings of the 26th IEEE International Performance, Computing, and Communications Conference (IPCCC)
## A. Section by section
Counts below are rough. The paper has about 3,500 words and about 120 sentences.
### Abstract
- Moves in order:
  - background: why satellites use PEPs.
  - gap: measurements are lacking.
  - contribution: "This paper presents results from experiments".
  - baseline result: algorithms similar without PEP, with a number.
  - headline result: "In particular" plus a multiplier.
  - summary: "Overall" equalization claim.
- Sentence shapes: six sentences, one paragraph. Openers "Satellite networks often", "Measurements of TCP performance", "This paper presents", "Without the PEP,", "In particular, the", "Overall, the PEP". Present tense, active, subject is "this paper" or the thing studied. Sentences run 20-40 words. One parenthesis with number "(about 70 Mb/s)" and one "(3x)". Two numbers in total.
- Templates:
  - {Systems} often use {technique} in order to overcome {problem}.
  - {Measurements} of {X} over {Y} are lacking, both for {A} and for {B}.
  - This paper presents results from experiments that assess {Z}, considering {N} {items}.
  - Overall, {Z} equalizes performance irrespective of {factor} chosen.
- Quotes:
  - "Measurements of TCP performance over Satellite PEPs are lacking" [P1]
  - "Without the PEP, the four algorithms have similar steady state throughputs (about 70 Mb/s)" [P1]
  - "In particular, the PEP dramatically improves (3x) start-up throughputs for TCP Cubic" [P1]
### Introduction
- Moves in order:
  - context: satellite importance with cited stat.
  - physics problem: latency, PEP mechanism, Fig. 1.
  - second factor: CC algorithms and defaults.
  - gap: "However, while ... explored ..., studies have been limited".
  - this paper: approach and ecological validity.
  - findings preview with "3x".
  - roadmap sentence.
- Sentence shapes: "Satellite networks are an", "The number of satellites", "GSO satellites orbit about", "To mitigate these latencies", "A better understanding of", "However, while the types". Present tense, mostly passive or subject-as-thing; "we compare" once, "this paper presents" once. Long sentences (25-45 words) with spaced en dashes and parenthetical glosses "(i.e., wired)", "(or PEPs)". Numbers appear with citations "[2]", "[8]".
- Templates:
  - {Systems} are an essential part of {domain}, providing {benefit} even in {situation}.
  - To mitigate {problem}, many {actors} use {technique}, known as "{term}".
  - However, while {covered} has been explored [n], {narrow} studies have been limited to {X} only [n].
  - The rest of this report is organized as follows: Section {II} gives..., and Section {V} summarizes...
- Quotes:
  - "To mitigate these latencies that can limit TCP throughput, many satellite operators use middle-boxes" [P3]
  - "The end system hosts use standard, unmodified TCP (TCP 1 and TCP 3)" [P3]
  - "satellite PEP studies have been limited to Web caches only [14]" [P5]
  - "With the PEP, performance is about the same regardless of the type of TCP congestion control algorithm." [P7]
### Related Work
- Moves in order:
  - section preview with cross references (II-A, II-B, II-C).
  - one paragraph per cited study: author, verb, scope, result.
  - critique paragraph "the above papers do not focus ...".
  - scope note "most relevant ... in chronological order".
  - algorithm descriptions with release dates.
  - closing positioning sentence "Our current work extends".
- Sentence shapes: "Ehsan et al. [14] evaluate", "They show performances gains", "Xu et al. [27] assess", "They find split connection", "Caini and Firrinielli [4] propose", "Unlike our paper, all". Present tense throughout; cited authors act ("they find"); one past ("Previous work [9] assessed"). Entries are 2-3 sentences, 40-60 words. Parentheses carry experimental conditions "(capacities 1 Mb/s and 10 Mb/s, RTTs 200, 400 and 1000 ms ...)".
- Templates:
  - {Author} et al. [n] {evaluate/present/assess} {X}. They {show/find} {result}.
  - Unlike our paper, all their experiments are without {Z}.
  - Our current work extends the above work by using {A}, not {B}, considering {N}, not {M}.
  - {Algo} is available for Linux as of kernel {v} (in {year}).
- Quotes:
  - "Pavur et al. [22] design and implement QPEP, an open-source PEP/VPN hybrid" [P14]
  - "While helpful to understand the scope of PEP features and use" [P15]
  - "Our paper seeks to start remedying these shortcomings." [P15]
  - "Our current work extends the above work by using a commercial satellite network, not simulation" [P25]
### Methodology
- Moves in order:
  - section roadmap with cross-references.
  - testbed purpose.
  - controlled conditions, numbered 1) and 2).
  - hardware and software inventory with Fig. 1.
  - network path and gateway AQM.
  - baseline from earlier lab paper.
  - BDP calculation.
  - PEP on/off definition.
  - algorithm choice and configuration.
  - buffer settings with reason.
  - download loop with totals and duration.
- Sentence shapes: "We setup a Viasat2", "Our servers are configured", "The client is a", "The servers connect to", "Wireshark captures all packet", "The client turns the PEP on". Present tense, active, subjects are machines and the client; "we" only for choices ("We compare", "We analyze"). Sentences are short to medium (10-30 words) and spec-heavy, with parentheses for models and definitions. Numbers with units in nearly every sentence.
- Templates:
  - To evaluate {X}, we setup {A} (Section III-A), {do B} (Section III-B), and analyze the results (Section IV).
  - Our servers are configured to allow for {aim} with all conditions the same except for: 1) {A}, and 2) {B}.
  - The {part} can be enabled (on) or disabled (off) at {place}.
  - The process repeats a total of {n} times - thus, providing {m} traces.
- Quotes:
  - "Our testbed is depicted in Figure 1." [P29]
  - "The client turns the PEP on, initiates a connection to one server via iperf, downloads 1 GByte" [P37]
  - "so that the downloads are not flow-controlled and instead are governed by TCP’s congestion window [23]" [P36]
  - "We analyze results for a weekday." [P37]
### Results (Section IV, heading missing in extraction; subsections Overall, Steady State, Start-Up, Summary, Comparison)
- Moves in order:
  - metric computation and figure definition.
  - visual comparison PEP on vs off.
  - phase definition (steady state, start-up).
  - context numbers for object sizes.
  - PEP-off vs PEP-on reading with times.
  - effect-size definition and thresholds.
  - per-protocol reading of the table.
  - explanation of discrepancies.
  - comparison to related work.
- Sentence shapes: "Figure 2 depicts the", "For the PEP on versus", "When the PEP is on,", "Comparing PEP-off (Figure 4a)", "From the table, overall,", "At start-up, the benefits". Present tense, active; the PEP and the protocols are the subjects, "we" rare ("we call", "we examine"). Mid-length sentences (20-35 words) with lists of protocols. Numbers are rounded with "about".
- Templates:
  - {Figure n} depicts {chart} {of metric} grouped by {factor}.
  - Comparing {A} (Figure {n}a) to {B} (Figure {n}b), the {Z} has {adjective} benefit to {metric} for {X}, {change}.
  - From the table, overall, the {Z} provides the greatest benefit to {X} with a {class} effect.
  - {Effect} is {smaller} for {X}, likely because {reason}.
  - This may be due to {factor} on our {link}.
- Quotes:
  - "From the table, overall, the PEP provides the greatest benefit to PCC with a large effect." [P48]
  - "At start-up, the benefits of the PEP are very large for all protocols, particularly so for Cubic and PCC." [P48]
  - "This may be due to the larger capacity on our satellite Internet link" [P50]
  - "The PEP has little effect on Hybla." [P48]
### Discussion
- absent as a section. IV-D Summary and IV-E Comparison to Related Work serve the same function (interpretation, "likely because", "may be due to"). See Results.
### Limitations
- absent. Hedges inside results and conclusion ("probably", "likely", "should apply") are the only scoping. Quote: "Since a direct comparison is not possible as the studies cover different network conditions and protocol versions" [P49].
### Conclusion and future work
- Moves in order:
  - gap restated and what was done.
  - results by phase (overall, steady, start-up).
  - "Moreover" summary of equal start-up.
  - scope of generalization.
  - future work list of four items.
- Sentence shapes: "While satellite Internet connections", "This paper presents results", "For overall throughput, the", "The proxy has little", "During steady state, the", "However, during startup,", "There are several areas". Present tense, active; "this paper" and "the PEP" act. Long sentences (30-50 words) joined by dashes.
- Templates:
  - While {importance}, to date, there are few published research papers {measuring X}.
  - During {phase}, the {Z} has much less benefit to all {items} since {reason}.
  - The results pertain to {class}, but should apply to {wider class}.
  - Since {reason}, future work is to {task}.
- Quotes:
  - "Moreover, with the proxy, start-up performance is similar for all protocols" [P52]
  - "There are several areas we are keen to pursue as future work." [P54]
  - "Video streams using HTTP are also of interest given their TCP dynamics and prevalence on many network links." [P54]
## B. Results reporting
- Bring-in and reading of figures, step by step: (1) say what the metric is and how computed, (2) "Figure N depicts {chart} ... grouped by {factor}", (3) define the visual elements (quadrants, boxes, whiskers, outliers) in the same paragraph, (4) read the biggest visual difference, (5) read the similarities, (6) give rounded numbers and a multiplier.
  - Example 1: "Figure 2 depicts the overall throughput boxplot distributions at different percentiles taken across all flows and grouped by protocol." [P38]
  - Example 2: "Comparing PEP-off (Figure 4a) to PEP-on (Figure 4b), the PEP has a dramatic benefit to download times for PCC and Cubic" [P45]
- Distinct formats for statistics and numbers (one each):
  - rounded rate: "about 70 Mb/s" [P1]
  - multiplier: "decreasing times by about 3x" [P45]
  - percentage: "(less than 1%)" [P7]
  - time per object: "Hybla and BBR take an average of about 5 seconds, PCC 11 seconds, and Cubic 13 seconds." [P46]
  - fraction: "1/4 to 1/2 as much" [P39]
  - effect size class: "large (shown with italics) 0.5 to 0.8" [P47]
  - CI: "shown with a 95% confidence interval" [Fig. 4 paragraph]
  - formula: "140 Mb/sec × 0.6 sec = 10.5 MBytes" [P33]
  - outlier rule: "Points higher or lower than 1.4 × the inter-quartile range are outliers" [P38]
- Tense, person and hedging in results: present tense ("take", "has", "provides"); no first person for findings; evaluative adjectives (dramatic, pronounced, very large); interpretive causes hedged with "likely" and "may be due to". Before a number: the comparison frame ("For an average Web page download (5 MBytes)"). After a number: a ranking, a multiplier or a "regardless" sentence.
- Number load: most values are in figures and tables (Table I, Table II not in extracted prose). Prose gives about 3-8 numbers in the object-size sentences and 0-2 in interpretive ones. Most number-dense prose sentence: "For 90% of all videos and the largest Web pages (30 MBytes), Hybla and BBR take about 8 seconds, Cubic about twice that and PCC about thrice." [P46]
## C. Characteristic words
1. "about" - "about 70 Mb/s", "about 4 seconds" [P1, P46] (very frequent)
2. "PEP on / PEP off" - "with the PEP on, the startup performance" [P45]
3. "protocols" - "all protocols have visually similar throughput distributions" [P39]
4. "benefit(s)" - "the greatest benefit to PCC" [P48]
5. "start-up" / "steady state" - "Without the PEP, ... similar steady state throughputs" [P1]
6. "In particular" - "In particular, TCP Cubic, the default" [P7]
7. "Overall" - "Overall, the PEP equalizes performance" [P1]
8. "However" - "However, during startup" [P52]
9. "Moreover" - "Moreover, with the proxy" [P52]
10. "In fact" - "In fact, with the PEP on" [P45]
11. "Since" (sentence opener) - "Since each cycle takes about 15 minutes" [P37]
12. "While" (concessive opener) - "While throughput gains for satellite Internet are promising" [P3]
13. "likely" - "likely because the PEP avoids the low bitrates" [P48]
14. "owing to" - "owing to PCC’s relatively low throughput" [P52]
15. "regardless of / irrespective of" - "irrespective of the TCP congestion control algorithm chosen" [P1]
16. "visually similar" - "visually similar throughput distributions" [P39]
17. "i.e. / e.g." in parentheses - "(i.e., wired)" [P2]
18. "dramatic(ally)" - "dramatically improves (3x)" [P1]
19. "From the table," - "From the table, overall," [P48]
20. "thus," and spaced en dash asides - "– thus, providing 80 network traces" [P37]
## D. Against the reference profiles
Mean sentence length | matches advisor (or longer) | many 25-45 word sentences in intro and conclusion; rough impression
Short sentences (share) | matches advisor | about 8-10 of 120 sentences under 10 words, e.g. "We analyze results for a weekday."
One-sentence paragraphs | matches advisor | related-work paragraphs run 2-3 sentences; single-sentence paragraphs in methodology [P27, P36, P40]
"we" per 1k words | matches advisor | about 11 "we" in 3,500 words (about 3/1k)
"our" per 1k words | matches advisor | about 20 "our" (about 5-6/1k), mostly "our paper", "our work", "our testbed"
Past-tense verb share | matches advisor | nearly all present: "evaluate", "show", "find"
Present-tense verb share | matches advisor | methods and results in present ("The client turns the PEP on")
Related work tense | matches advisor | "Ehsan et al. [14] evaluate ... They show"
Own earlier work | matches advisor | "Claypool et al. [9] provide comparative performance"; "Previous work [9] assessed"
Hedges per 1k | matches advisor | "likely", "may be due to", "probably", "should apply", "about"
Subordinator-initial sentences | matches advisor | While, Since (5x), Given, When, "However, while", about 10 of 120
Transition-initial sentences | matches advisor | In particular, Overall, However, Moreover, In fact, In contrast
"since" per 1k | matches advisor | five sentences open with "Since" [P37, P49, P54]
"while" per 1k | matches advisor | "While throughput gains", "While helpful", "While satellite Internet"
Citation rate per 1k | matches advisor | numbered [n] citations, about 70 in 3,500 words (about 15-20/1k in related work, high)
Oxford comma share | matches advisor | "Cubic, BBR and Hybla", "1%, 2% and 3%" (no comma); one exception "PCC 11 seconds, and Cubic 13 seconds"
Spaced units per 1k | matches student | "70 Mb/s", "144 Mb/s", "10.5 MBytes" very frequent
"ms" vs "milliseconds" | mixed | "560 and 625 milliseconds" vs "1000 ms" and "about 50 ms"
Decimals per 1k | matches neither | mostly rounded integers with some "0.2", "0.05%"; low decimals in prose
Headline N | matches neither | no participants; "80 network traces", "40 times"
Person noun | matches neither | "hosts", "clients", "operators"; no "users" or "players"
Descriptives | matches neither | none in prose; "mean µ, standard deviation s" in caption
Effect sizes | matches neither | Glass' Delta with class thresholds, no Bonferroni, no dz
Caption style | matches student | fragment with final period: "Download time versus download object size."
Definition before use | matches student | boxplot legend and effect size defined in the same paragraph as the figure or table
Conclusion future work | matches advisor | "future work is to run multiple flow combinations"
Roadmap | matches neither | one sentence but comma-joined, not semicolon
Method sentence about the design | matches advisor | "we setup a testbed ... serially bulk-download data"; "This paper presents results from experiments"
Nominalizations per 1k | matches advisor | "improvements to", "performance evaluation of", "management"
## E. If a writer with the student's habits imitated this paper
1. They would use "players" or "participants"; this paper uses "hosts", "clients" and "operators" and has no human subjects.
2. They would report past tense for related work ("found", "showed"); this paper uses "evaluate ... They show ...".
3. They would pair the effect size with dz and Bonferroni; this paper gives Glass' Delta against the PEP-off control, no p-values.
4. They would use a semicolon roadmap; this paper uses "Section II gives ..., Section III describes ..., and Section V summarizes ...".
5. They would write short sentences and "our" heavy prose; this paper has 30-45 word sentences with spaced en dashes and parenthetical glosses.
6. They would use the Oxford comma and "ms"; this paper writes "Cubic, BBR and Hybla" and mixes "milliseconds" with "ms".
7. They would avoid sentence-initial "Since"; this paper uses it as a causal opener five times.
8. They would add a contribution list or numbered RQs; this paper gives a single "This paper presents results from experiments" sentence.
## F. Register and word choice
- Academic vocabulary (15):
  1. ubiquitous - "providing ubiquitous network connectivity" [P2]
  2. detrimental - "high latencies that are detrimental to TCP throughputs" [P1]
  3. inherent - "overcome the inherent high latencies" [P1]
  4. mitigate - "To mitigate these latencies" [P3]
  5. short-circuit - "to short-circuit the round-trip time communication" [P3]
  6. irrespective of - "irrespective of the TCP congestion control algorithm" [P1]
  7. owing to - "owing to BBR’s lower standard deviation" [P48]
  8. pertain to - "The results pertain to geosynchronous" [P53]
  9. the merits of - "one of the merits of our work" [P49]
  10. pronounced - "pronounced benefits to TCP start-up" [P7]
  11. equalizes - "the PEP equalizes performance" [P1]
  12. indicative of - "This is indicative of algorithm performance" [P41]
  13. dictates - "that dictates when BBR performs well" [P23]
  14. save (except) - "save BBR which benefits with a medium effect" [P48]
  15. keen to pursue - "areas we are keen to pursue" [P54]
- Nominal style (8):
  - "Measurements of TCP performance over Satellite PEPs" [P1]
  - "interactions between PEPs and TCP congestion control algorithms" [P1]
  - "numerous proposals for improvements to TCP’s congestion control algorithm" [P16]
  - "a high-level comparison of our results to some previously published results" [P49]
  - "preliminary performance evaluation of QUIC with BBR" [P21]
  - "per-client queue management" [P31]
  - "adaptive coding and modulation" [P30]
  - "a measure of the magnitude of difference" [Table I paragraph]
- Plain spots (3):
  - "In short, the effect size quantifies how much having the PEP on matters." [Table I paragraph]
  - "We analyze results for a weekday." [P37]
  - "The PEP has little effect on Hybla." [P48]
- Verbs:
  - (a) study/authors: present, compare, evaluate, analyze, assess, setup, measure, provide, examine, extend.
  - (b) data show: improves, benefits, has (an effect), boosts/gets, look similar, take, decreasing, show, find, provides.
  - Typical: "This paper presents results from experiments" [P1]; "We compare the performance of four congestion control algorithms" [P35]; "Analysis of the results shows the PEP improves performance" [P7]; "They find 14% of Netalyzer-analyzed clients hint at the presence of Web proxies." [P13]
- One-sentence fingerprint (5):
  - "Overall, the PEP equalizes performance irrespective of the TCP congestion control algorithm chosen." [P1]
  - "Our paper seeks to start remedying these shortcomings." [P15]
  - "We analyze results for a weekday." [P37]
  - "Hybla and BBR take about 8 seconds, Cubic about twice that and PCC about thrice." [P46]
  - "There are several areas we are keen to pursue as future work." [P54]
