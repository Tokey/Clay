# Voice: SEARCH: Robust TCP Slow Start Performance over Satellite Networks (C-Conf-2023_search-lcn-23)
claypool_lab | 2023 | Proceedings of the 48th IEEE Conference on Local Computer Networks (LCN)
## A. Section by section
### Abstract (fragment only, P1)
- Moves in order: problem: two failure modes of current TCP; proposal: "We propose a novel technique"; evaluation setting: commercial satellite links; result: preliminary, hedged.
- Sentence shapes: "current TCP implementations can either:", "We propose a novel technique", "We evaluate our approach over", "Preliminary results show a high". Present tense, "We" as actor, 20-28 words, numbered inline list 1) 2), a dash apposition, no numbers.
- Templates:
  - We propose a novel {X} to {goal} while avoiding both {A} and {B}.
  - We evaluate our approach over {setting} - {descriptor} that pose challenges to {task}.
  - Preliminary results show a {adj} success rate for {task} over {setting}.
- Quotes: "We propose a novel technique to exit slow start while avoiding both premature and belated exits." [P1]; "Preliminary results show a high success rate for picking appropriate exit points over satellite links" [P1]
### Introduction
- Moves in order: context definition; link facts with citations; slow start mechanism and Figure 1 failure modes; cost asymmetry; prior approaches dismissed; alternative idea with Figure 2; requirements; algorithm summary plus preview of result.
- Sentence shapes: "The Transmission Control Protocol (TCP)", "However, TCP’s performance can", "Unfortunately, the default Linux", "However, without HyStart, TCP", "We propose an alternative approach", "Thus, detecting when bytes". Present tense; "we" appears only for "We propose"; most sentences have a system as subject; sentences 20-30 words; many "However,"; dashes for asides; citations as numbered brackets; numbers only in link facts.
- Templates:
  - {Protocol} is a cornerstone of {domain}, providing {benefit}.
  - However, {X} can be severely degraded in {condition}, such as {example}.
  - {Default} has been shown to be harmful over {links}, causing {failure} depicted in Figure {N}.
  - For instance, {technique} [{n}] has potential but is not robust enough in {condition}.
  - While fairly simple as a concept, the challenge is {hard part}.
- Quotes: "However, determining this optimal chokepoint exit is difficult in satellite networks due to their variable RTTs and capacities over time." [P3]; "In addition, the implementation must be scalable: a) server-side only for incremental deployment, and b) minimal per-flow resources." [P5]
### Related work
- Moves in order: group 1 "Round-trip Time:" (two works); group 2 "Bandwidth Estimate:" (four works); group 3 "Satellite-Specific:" (one work and a gap statement).
- Sentence shapes: "Ye et al. [8] propose", "Balasubramanian et al. [7] propose", "While promising, the evaluation", "However, BEST struggles where", "Their experiments find their", "Guo et al. [10] proposed". Mostly present tense reporting verbs (propose, introduce, develop, yield); one slip to "proposed" and "demonstrates"; actor is the cited author; every cited work gets a "However," or "While" critique; 15-30 words; no direct quotes of prior numbers.
- Templates:
  - {Author} et al. [{n}] propose {system} that {mechanism}.
  - While promising, the evaluation is based on {weak method} rather than {real setting}.
  - However, {approach} relies on {assumption}, challenging in {condition}.
  - {Their} experiments find {claim}, but likely also struggles over {our setting}.
- Quotes: "While promising, the evaluation is based on simulations rather than real network deployments." [P7]; "Their experiments find their approach improves TCP performance, but likely also struggles over satellite networks." [P8]
### Methodology (testbed and algorithm)
- Moves in order: testbed description (links, antennas, gateway, PEP, rates, kernel, iperf3); RTT-variance observation; design rationale (window, bins, shift); naming and parameters; pseudocode walk-through; overhead and failure modes.
- Sentence shapes: "We used a testbed", "The client is configured", "When using the Viasat", "To overcome baseline RTT variance,", "We dub our algorithm", "Each acknowledgment, the sent". Past tense for testbed ("We used"), present passive for system ("Ten bins are used", "is set to"); "We" in design choice ("we use a sliding window"); long equipment sentences with units; parentheses for abbreviations and defaults; numbers attached to hardware.
- Templates:
  - We used a testbed - shown in Figure {N} - with {n} {links} to evaluate {goal}.
  - When using {link}, the client connects through {antenna}.
  - To overcome {problem}, we use {mechanism}, thus smoothing over {X}.
  - We dub our algorithm {Expanded Name} ({ACRONYM}).
  - For overhead, {Name} runs {when}, but only with a constant, and limited, number of operations.
- Quotes: "The Viasat performance-enhancing proxy (PEP) was disabled for all experiments to pertain to cases where encryption or cost prevent PEP use." [P10]; "The window size is 3.5 × the minimum RTT to smooth out variation in link latency." [P13]
### Results / Evaluation
- Moves in order: framing sentence; Figure 5a reading; Figure 5b reading and threshold crossing; approximation accuracy GEO (Fig 6); LEO repeat (Fig 7); aggregate runs and Table I variable definitions; interpretation with headroom vs RTT.
- Sentence shapes: "We do preliminary evaluation", "The y-axis is the", "From the figure, the delivered", "Subsequently, the sent bytes", "To verify the accuracy", "We did the same evaluation", "Table I shows the results". Present tense for what a figure shows; past tense for what was run ("we conducted 213 runs"); "We" for actions, figures and lines as subjects for readings; 15-30 words; parentheses "(not shown due to space)"; one number per sentence.
- Templates:
  - The y-axis is {var} and the x-axis is {var}.
  - The {color} line indicates {event}.
  - From the figure, {observation}, indicating {meaning}.
  - We did the same evaluation over {other setting}, where {difference}.
  - Table {N} shows the results averaged across all runs for each {unit}: {v1} is {def}; {v2} is {def}.
- Quotes: "From the figure, the delivered bytes closely track the sent bytes until the link capacity is reached." [P18]; "The approximation error rates (not shown due to space) average a low 4 percent." [P23]
### Discussion / Limitations
- Absent as separate sections. Limits are one sentence inside the algorithm description: "SEARCH can fail with spurious (e.g., non-congestion) packet loss – but then so does traditional slow start." [P15] and the word "preliminary" throughout. Interpretation is one sentence after Table I [P26]: "suggesting TCP with SEARCH can exit slow start without incurring packet loss."
### Conclusion and future work
- Moves in order: restate contribution ("We propose SEARCH, a novel algorithm"); restate design features; preliminary result; broader potential; current work; planned comparisons.
- Sentence shapes: "We propose SEARCH, a", "SEARCH is server-side only,", "Preliminary evaluation over GEO", "The effectiveness of SEARCH in", "Our current work is", "We also plan to". Present tense; "We" actor; no numbers; two paragraphs.
- Templates:
  - We propose {Name}, a novel {X} that {does Y} via {mechanism}.
  - The effectiveness of {Name} in {hard setting} suggests potential to {broader benefit}.
  - Our current work is to {task}, including {detail}.
  - We also plan to compare our proposed {X} with {baselines}, e.g., {example}, and over {wider range}.
- Quotes: "The effectiveness of SEARCH in challenging GEO and LEO networks suggests potential to enhance TCP performance beyond only satellites." [P27]; "We also plan to compare our proposed algorithm with state-of-the-art approaches, e.g., HyStart++" [P28]
## B. Results reporting
- Figure step by step: (1) name the figure and the thing plotted ("The GEO satellite network’s sent and shifted (by one RTT) delivered bytes are shown in Figure 5a."); (2) state axes ("The y-axis is the sent/delivered MBytes and the x-axis is the time in seconds."); (3) decode colors ("The red vertical line indicates the first packet loss"); (4) "From the figure, ..." reading; (5) interpret with "indicating". Second example: "Figure 6a displays both normalized graphs, where the blue line represents the original data" [P19].
- Statistics and number formats used (one each): "average error of about 2 percent" [P23]; "average a low 4 percent" [P23]; "213 runs over the GEO satellite link and 131 runs" [P24]; "crosses the 0.25 threshold" [P18]; "3.5 × the minimum RTT" [P13]; "about 150 Mb/s" and "about 600 ms" [P10]; "only 200 milliseconds" [P23]; "Ten bins" [P13]; "two arrays of 10 integers each" [P15]; "randomly drop 25% of incoming packets" [P10]; "O(1)" [P15]. No SD, CI, p-value, effect size.
- Tense, person, hedging: present tense for figure readings ("the delivered bytes closely track"), past tense for what was done ("we conducted"). "We" appears only for actions; the data are the subject of findings. Hedges: "closely", "relatively small", "most of the time", "slightly larger", "suggesting". Before a number: a plain description of what is plotted; after it: "indicating" or "suggesting" clause.
- Number load: values live mostly in figures and Table I (not in prose); a typical results sentence carries 0-1 numbers; the most number-dense prose sentence: "In total, we conducted 213 runs over the GEO satellite link and 131 runs over the LEO satellite link." [P24] (dense hardware sentence in P10 holds 6 numbers).
## C. Characteristic words
1. "However," - sentence opener for each flaw or turn: "However, BEST struggles where" (about 7 uses)
2. "While" - concessive opener: "While promising, the evaluation is based on simulations" [P7]
3. "propose" - main verb for own and cited work: "We propose SEARCH" [P27]
4. "depicted in Figure" - figure link: "causing excessive packet loss depicted in Figure 1b" [P3]
5. "indicating" - reading clause: "indicating the approximation matches well" [P23]
6. "suggesting" - interpretation: "suggesting TCP with SEARCH can exit slow start" [P26]
7. "preliminary" - scoping hedge: "We do preliminary evaluation" [P16]
8. "about" - rounding: "about 300 milliseconds (ms) one-way" [P2]
9. "robust" - key virtue: "not robust enough in noisy environments" [P4]
10. "problematic" - mild critique: "make any RTT-based exit approach problematic" [P4]
11. "detrimental" - harm word: "especially detrimental in satellite networks" [P4]
12. "in addition" - additive transition: "In addition, the implementation must be scalable" [P5]
13. "thus" - inference: "thus smoothing over the observed variance" [P12]
14. "most of the time" - success hedge: "successfully detects an exit point ... most of the time" [P24-P26]
15. "relatively" - mild hedge: "All the error values are relatively small" [P23]
16. "e.g." - parenthetical examples: "(e.g., remote areas or during natural disasters)" [P2]
17. "challenging" - problem noun/adjective: "some of the most challenging in terms of capacity" [P6]
18. "likewise" - addition in method: "is likewise small" [P15]
19. "dub" - naming: "We dub our algorithm" [P13]
20. "approximate" - algorithm verb: "bins to accurately approximate with low overhead" [P27]
## D. Against the reference profiles
Mean sentence length | matches advisor | long sentences, about 20-30 words in intro and related work (rough estimate, about 22)
Short sentences (share) | matches advisor | very few under 10 words ("This continues until..." is mid-length); roughly 5-8%
One-sentence paragraphs | matches neither | none in the body; P28 is two sentences, P9 is three
"we" per 1k words | matches advisor | roughly 25 "we" in about 1,750 words, about 3 per 1k (rough count)
"our" per 1k words | matches advisor | "our approach" about 7 uses, about 4 per 1k
Past-tense verb share | matches advisor | present tense dominates; past only in setup ("We used", "we conducted")
Present-tense verb share | matches advisor | "propose", "uses", "relies", "indicates" throughout
Related work tense | matches advisor | "propose", "introduce", "develop", "find"; one "proposed" [P8]
Hedges per 1k | matches advisor | "likely", "potentially", "fairly", "relatively", "most of the time"
Subordinator-initial sentences | matches advisor | "While promising,", "While HyStart++ has", "Since data sent" about 4-5 of about 75 sentences (rough)
Transition-initial sentences | matches advisor | "However," about 7, plus "Thus", "In addition", "Subsequently", "Together", "Unfortunately"; much more than 4.4% (rough, about 15%)
"since" per 1k | matches neither | "Since data sent in one RTT" once and "since comparing bytes" once, about 1 per 1k, close to advisor
"while" per 1k | matches student | 6 in about 1,750 words, about 3.4 per 1k
Citation rate per 1k | matches neither | about 22 numeric citations in 1,750 words, about 12 per 1k, higher than both
Oxford comma share | matches student | "sent bytes, delivered bytes, RTTs, and congestion window sizes" [P10]
Spaced units per 1k | matches student | "40 ms", "150 Mb/s", "36 MBytes", "600 ms" about 10 uses, about 6 per 1k
"ms" vs "milliseconds" | matches neither | "ms" 6 times, "milliseconds" 2 times (both spelled once each for definition and LEO window)
Decimals per 1k | matches advisor | only "0.25", "0.1", "3.5", about 3 per 1k
Headline N | matches neither | no participants; "213 runs" in digits, not spelled
Person noun | matches neither | no players or users; "client", "server", "flows"
Descriptives | matches neither | none; "averaged across all runs"
Effect sizes | matches advisor | none
Caption style | matches student | fragments with final period: "TCP slow start exit points."
Definition before use | matches student | variable definitions inside the table-citing sentence: "cg is the average time when ..."
Conclusion future work | matches advisor | "Our current work is to ... We also plan to ..."
Roadmap | absent | no roadmap sentence
Method sentence about the design | matches student | "We used a testbed ... to evaluate the performance of TCP slow start"
Word length / nominalizations | matches advisor | heavy technical nouns ("implementation", "estimation", "deployment"); rough impression only
Numbers per 100 words | matches advisor | low; about 3 per 100 words (rough)
## E. If a writer with the student's habits imitated this paper
1. They would write in past tense for the algorithm ("SEARCH ran each time"); this paper uses present passive for the system ("SEARCH runs each time", "ssthresh is set").
2. They would use "players" or "participants"; this paper has no human actors, only "the client", "the server", "TCP flows".
3. They would add statistics (dz, Bonferroni, M and SD); this paper has none and reports "an average error of about 2 percent".
4. They would put every key number in the results prose; this paper puts values in Table I and describes graphs verbally.
5. They would use "%" and compact numerals; this paper writes "2 percent" and "a low 4 percent" with "about" almost everywhere.
6. They would add a roadmap or contribution list; this paper has neither and moves straight from algorithm summary to related work.
7. They would write "Thirty-one participants"-style spelled headline counts; this paper writes "213 runs" and "131 runs", spelling only "Ten bins" at sentence start.
8. They would use "Since" and "While" sparingly and add short punchy sentences; this paper stacks "However," openers and 20-30 word sentences, and attaches a critique to every prior work.
## F. Register and word choice
- Academic vocabulary (15):
  - "detrimental" - "especially detrimental to utilization on satellite links" [P1]
  - "premature" / "belated" - "avoiding both premature and belated exits" [P1]
  - "ascertain" - "logging values to ascertain SEARCH performance" [P24]
  - "pertain to" - "to pertain to cases where encryption" [P10]
  - "inherent in" - "variable RTTs inherent in satellite links" [P5]
  - "whereupon" - "whereupon TCP exits the slow start phase" [P3]
  - "subsequently" - "Subsequently, the sent bytes continue to increase" [P18]
  - "resilient to" - "being resilient to variations in bandwidth" [P7]
  - "mitigation" - "a mitigation to prevent jitter" [P7]
  - "forecasting" - "proposes forecasting TCP’s congestion control rate" [P8]
  - "approximating" - "approximating TCP congestion window thresholds" [P8]
  - "ineffective" - "the dependency on historical data is ineffective" [P8]
  - "spurious" - "SEARCH can fail with spurious" [P15]
  - "widespread deployment" - "has widespread deployment in Microsoft Windows" [P7]
  - "ramp up" / "robust" - "robust in the presence of the variable RTTs" [P5]
- Nominal style (8): "the dependency on historical data" [P8]; "bandwidth estimation through packet-pairs" [P4]; "utilization on satellite links" [P1]; "premature exit from slow start" [P3]; "an implementation that is robust" [P5]; "determining the ideal slow start exit point" [P6]; "analytical models for TCP Hybla" [P9]; "the approximation error rates" [P23]
- Plain spots (3): "but then so does traditional slow start" [P15]; "We dub our algorithm" [P13]; "Each acknowledgment, the sent and delivered bytes are updated" [P14]
- Verbs: authors do - propose, use, conduct, evaluate, compare, dub, aggregate, shift, normalize, plan. Data show - indicate, suggest, show, track, cross, align, display, exceed, find, depict. Four typical quotes:
  - propose: "We propose a new algorithm that monitors the sent and delivered bytes over a large time window" [P6]
  - conduct: "we conducted evenly-spaced downloads over a 24-hour period" [P24]
  - indicate: "indicating SEARCH is successful in finding an appropriate slow start exit point" [P23]
  - track: "the delivered bytes closely track the sent bytes" [P18]
- Fingerprint sentences (5):
  1. "However, determining this optimal chokepoint exit is difficult in satellite networks due to their variable RTTs and capacities over time." [P3]
  2. "While fairly simple as a concept, the challenge is an implementation that is robust in the presence of the variable RTTs inherent in satellite links." [P5]
  3. "We dub our algorithm Slow start Exit At Right CHokepoint (SEARCH)." [P13]
  4. "SEARCH can fail with spurious (e.g., non-congestion) packet loss – but then so does traditional slow start." [P15]
  5. "The effectiveness of SEARCH in challenging GEO and LEO networks suggests potential to enhance TCP performance beyond only satellites." [P27]
