# Voice: Measurement of Cloud-based Game Streaming System Response to Competing TCP Cubic or TCP BBR Flows (C-Conf-2022_game-stream-imc-22)
claypool_lab | 2022 | Proceedings of the ACM Internet Measurement Conference (IMC)
Note: all counts below are rough estimates from reading, not tallies. The paper is a network measurement study (no participants, no inferential statistics, no Discussion section).
## A. Section by section
### Abstract
- Moves in order: context: cloud game streaming is convenient when the connection is good; problem: high bitrates and low latency must compete for capacity; gap: "missing are" comparative congestion responses; this paper: three systems measured against Cubic and BBR; findings: markedly different responses (no numbers).
- Sentence shapes: 5 sentences. Opens "Cloud-based game streaming is emerging", "However, high-quality game streams need", "While some network aspects of", "This paper presents results from", "Analysis of bitrates, loss rates". Present tense; actor is "This paper" (never "we"); one long 45-word sentence names the three systems inside en-dashes; zero numbers.
- Templates: "{Topic} is emerging as a convenient way to {do X} when {condition}." / "While some {aspect} have been studied, missing are {gap}." / "This paper presents results from experiments that measure how {systems} respond to {treatment}." / "Analysis of {metrics} show {systems} have markedly different {outcome}."
- Quotes: "missing are comparative performance and congestion responses to competing TCP flows" [P1]  "Analysis of bitrates, loss rates and round-trip times show the three systems have markedly different responses" [P1]
### Introduction
- Moves in order: market framing (P2): systems named, dollar market size with growth rate and citation; how streaming differs (P3): server renders, client lightweight, then "However" disadvantages; prior work and gap (P4): studies of single systems, "lacking are comparative aspects"; second gap (P5): earlier work only Cubic, BBR contrast defined, response/recovery speed missing; contribution (P6): "This paper presents an analysis", method novelty and 15 runs; preview of results (P7): one sentence per system, fair-share verdicts; roadmap (P8): one semicolon-joined sentence.
- Sentence shapes: opens "Cloud computing infrastructures combined with", "Cloud-based game streaming differs from", "Prior work has shown that", "While Cubic uses packet losses", "Moreover, missing in previous work", "The results show the three". Present tense for the paper and facts, present perfect for prior work. Sentences run 25-40 words with en-dash lists, "(e.g., ...)" and bracket citations. "we" appears once (P6) and "our" in the roadmap only.
- Templates: "{Prior work} has shown that {claim} [{refs}]." / "While {earlier studies} analyzed {X}, lacking are {comparative aspect}." / "{System A} takes more than its fair share, {B} shares fairly, and {C} defers." / "Section {n} {verb} {content}; Section {m} {verb} {content}; and Section {k} summarizes our conclusions."
- Quotes: "lacking are comparative aspects across systems, especially how cloud-based game streams respond to congestion." [P4]  "we designed a novel methodology that runs the game systems via a script" [P6]  "Stadia takes more than its fair share, Luna shares fairly equally, and GeForce defers to the competing flow more than necessary." [P7]
### Related work
- Moves in order: signpost (P9): one sentence listing subsections with section numbers; 2.1 protocols (P10-12): who developed Cubic/BBR, how each works, deployment dates, then own kernel version; 2.2 interactions (P13-16): one paragraph per paper or pair, each "Author [n] verb ... They find ..."; P17 own-position sentence ("Our work complements"); 2.3 game measurements (P18-19): chronological, old systems then current, with Mb/s figures; P20 gap sentence; P21 closest work and how this paper differs.
- Sentence shapes: "Ha et al. [15] develop", "Cardwell et al. [6] develop", "Cao et al. [5] analyze", "Ware et al. [26] model", "Turkovic et al. [23] study", "Xu et al. [30] measure". Present tense throughout ("find", "show", "observe"); the cited author is always the subject; the paper's own earlier work ("Claypool et al. [10]", "Claypool et al. [9]") is treated in the third person, same as everyone else's. Each paper gets 2-3 sentences. Numbers appear only when contrasting systems (25 Mb/s vs 6 Mb/s).
- Templates: "{Author} et al. [{n}] {measure/analyze} {object} and find {finding}." / "They find it is {factor} that dictates when {outcome}." / "Our work complements the above work by investigating {new thing}." / "While the above papers are helpful for {X}, they do not measure {Y}."
- Quotes: "Ha et al. [15] develop TCP Cubic as an incremental improvement to earlier congestion control algorithms." [P10]  "Our work complements the above work by investigating the interaction with cloud-based game streaming systems, heretofore untested" [P17]  "The closest work to our own that we are aware of is from Carrascosa and Bellalta [7]" [P21]
### Methodology (3.1 to 3.4)
- Moves in order: roadmap (P22): one sentence with section pointers; 3.1 system and game selection with justification ("for a fair comparison"); script rationale (P25); 3.2 network conditions: goal, then self-induced vs co-induced congestion, then three numbered capacity levels and three queue sizes with rule-of-thumb background (P26-27); 3.3 testbed: figure pointer, hardware specs, router, tc commands, campus baseline, server location, RTT equalization (P28-34); 3.4 experiments: pilot, steady state, baselines in Table 1, three conditions, numbered 11-step procedure, 15 repetitions, loop order, 48-hour duration (P35-42); Table 2 parameter summary (P43).
- Sentence shapes: opens "We selected three cloud-based", "For game selection, as for", "Since gameplay visuals (i.e., what", "Our goal is to assess", "Figure 1 depicts the general", "Based on ping measurements from", "Our pilot studies determined". Tense mixes past for choices ("selected", "developed", "measured", "verified") and present for setup ("The PC has", "Wireshark is used", "we use Chrome"); mostly active "we"/"our" (our testbed, our router, our campus network, our scripts), passive for apparatus. Every design choice carries a "to ensure/for a fair comparison" justification. Numbered lists inline "1) ... 2) ... 3)" and a numbered step list.
- Templates: "We selected {N} {things} based on {criterion}." / "To {goal}, we developed {tool} that {does X}, thus providing {property}." / "We consider {variable} that are: 1) {low}, 2) {mid}, and 3) {high}." / "For equal comparison across {groups}, our {device} adds {amount} to {each}."
- Quotes: "we developed innovative scripts to play the game automatically, thus providing identical, repeatable gameplay conditions across runs and across platforms." [P25]  "our focus is on a comparison of congestion response, not necessarily the quality of the individual connections." [P34]  "We repeat the above procedure 15 times for each network condition" [P41]
### Results (Section 4 Analysis)
- Moves in order: signpost (P44): "considering: 1) ...; 2) ...; and 3) ..."; 4.1 bitrates: one very long paragraph (about 400 words) with figure pointer, layout, axes, line meaning, reading by phase, then comparisons of queue size and BBR vs Cubic (P46); next analysis and heatmap reading (P47-50); 4.2 metric definitions (response time, recovery time, adaptiveness with equation, fairness) in separate paragraphs, then scatter reading system by system (P51-58); 4.3 QoE indicators: loss, then delay with tables, then frame rate with table (P59-65).
- Sentence shapes: opens "We start analysis with", "We next analyze", "Visually, when competing with", "When competing with TCP BBR,", "Note, however, that", "In general, game system", "In contrast, GeForce has". Present tense, systems as subjects ("GeForce defers", "Stadia dominates"); "we" only for procedure steps ("We call", "We combine"). Frequent subordinator openers ("When", "Before", "For all systems, when"). Findings are qualitative first; numbers sit in parentheses or tables. Hedges: "generally", "mostly", "tends to", "likely", "about".
- Templates: "Figure {n} depicts the results for {condition}. The top row is {A} and the bottom row is {B}." / "When competing with {X}, {system} {behaviour}, whereas {other} {behaviour}." / "This is likely because {mechanism}." / "{System} always gets less than {reference} (the {marks} are to the left of {line})."
- Quotes: "Figure 2 depicts the results for the 25 Mb/s capacity constraint." [P46]  "This last change is likely because BBR caps its sending rate to twice the computed BDP" [P50]  "We call the former response time and the latter recovery time." [P51]
### Discussion
- Absent. Interpretation is folded into the results ("which makes sense given that TCP Cubic generally increases sending rates until there is packet loss" [P63]) and into the Conclusion.
### Limitations and future work (Section 5)
- Moves in order: one game only and unknown for other systems (P66); drop-tail queue vs AQM (P67); QoE beyond rate/RTT/frame rate (P68); fairness vs harm-based analysis (P69); single bulk TCP flow, then "Our future work is to" (P70).
- Sentence shapes: five short paragraphs, each a limitation followed by a conditional. Opens "Our experiments are for one", "Our router uses only", "As analyzed in Section", "Our system comparisons focus on", "Our congestion scenarios are only". Present tense, "our" subject; modals "should", "might", "could".
- Templates: "Our {setup} is {narrow}, whereas {broader case} {might be considered}." / "Future work should see if {result} holds for {other case}." / "Future work might assess and compare {X} across {Y}." / "Our future work is to consider {A}, {B} and {C}."
- Quotes: "Our experiments are for one game only and prior work has shown that the bitrates for different games" [P66]  "Our future work is to consider HTTP-based streaming, live video conferencing and multiple flows and mixtures of flows." [P70]
### Conclusion
- Moves in order: restated promise and problem, then what the paper does (P71); results paragraph, system by system, fair-share verdicts with "about twice what is fair" (P72); QoE consequences, delay and frame rate with 22 f/s (P73); implications sentence ending "hopefully deter" (P74). Future work is not repeated here.
- Sentence shapes: opens "Emerging cloud-based game streaming systems", "Analysis of the results show", "When competing with a bulk-download", "Large bottleneck queues (buffer bloat)", "These results provide a better". Present tense; systems as subjects; a very long paragraph (P72, about 230 words); mirrors the introduction preview but with more detail.
- Templates: "{Systems} hold out the promise of {benefit}, as long as {condition}." / "This paper compares {N} {things} with {design}." / "{System} generally {verdict}, but {System2} {verdict}." / "These results provide a better understanding of {X} and should be useful to {Y}."
- Quotes: "These results provide a better understanding of game system interactions with constrained and competitive network links" [P74]  "This paper compares three commercial systems" [P71]
## B. Results reporting
- Figure intro, step by step: pointer sentence ("Figure 2 depicts ..."), then layout (rows, columns), axes and units, line/shading meaning, vertical and horizontal reference lines, then reading by phase (before, during, after the competing flow) and then cross-condition comparisons. Example 1: "The top row is for TCP Cubic and the bottom row is for TCP BBR." [P46]  Example 2 (table): "Table 5 shows the mean frame rates for the 3 systems under each network condition" [P64]. Heatmaps are read through color metaphors: "GeForce is entirely “cool”" [P49]; scatter plots through ovals: "(the pink ovals are to the left of the vertical center line)" [P57].
- Statistic formats: mean with SD in parentheses, stated in prose, never shown as "M=": "with standard deviations shown in parentheses" [P61]; confidence intervals as shading: "shading depicting 95% confidence intervals across the 15 runs" [P46]; percentages: "loss rates are well under one percent in all cases" [P60] and "about a 10% decrease in QoE" [P63]; ranges: "ranging from about 0.35 to 0.8" [P57]; normalized scale: "(thus ranging from -1 to 1)" [P54]; decimals with units: "22.3 f/s at low capacity (15 Mb/s)" [P65]; multipliers: "7x BDP", "0.5x BDP"; time marks unspaced: "time 185s" [P46]; one spelled-out unit: "16.5 millisecond round-trip time" [P36]. No p-values, no effect sizes, no tests.
- Tense, person, hedging: present tense throughout; systems or metrics are subjects, "we" only introduces a computation; hedges "generally", "mostly", "tends to", "likely", "albeit", "about". Before a number the paper names the condition ("When competing with TCP BBR,"); after it, it often gives a consequence ("which makes sense", "This illustrates how").
- Number load: most values live in Tables 1, 3, 4, 5 and in Figures 2-4; prose carries qualitative verdicts with 0-3 numbers per sentence, and whole paragraphs (P46, P49-50, P57-58) hold only reference values. Most number-dense prose sentence: "the Stadia servers have an average round-trip time of 11.9 ms, GeForce servers 4.5 ms and Luna servers 16.4 ms." [P34] (truncated at its opening)
## C. Characteristic words
1. "competing" (flow, traffic): "competing TCP flows" [P1] | 2. "congestion response" (and "recovery"): "congestion response and recovery" [P26] | 3. "fair share": "Stadia takes more than its fair share" [P7]
4. "generally" (top hedge, about 25 uses): "generally exacerbated by small queues" [P7] | 5. "i.e.," in parentheses: "(i.e., what is streamed to the client" [P25] | 6. "e.g.," in parentheses: "(e.g., TCP Cubic)" [P14]
7. "In particular,": "In particular, the bitrate requirements" [P3] | 8. "whereas" (contrast): "whereas an alternate TCP congestion control protocol" [P5] | 9. "While" opener: "While Luna and GeForce offer native applications" [P23]
10. "Moreover,": "Moreover, missing in previous work" [P5] | 11. "Note, however," / "Note that": "Note, however, that the bitrate" [P46] | 12. "which, in turn,": "which, in turn, limits queuing" [P50]
13. "as well": "likely to hold for other games, as well" (pattern) "Note that this holds for competing TCP BBR flows, as well" [P63] | 14. "particularly": "particularly for TCP BBR" [P72] | 15. "considerably": "differ considerably" [P7]
16. "respond" / "recover": "how quickly a game system adjusts" [P51] | 17. "defers" / "dominates" (anthropomorphic): "GeForce defers and lets the TCP flow" [P72] | 18. "indicating": "decrease, indicating they respond" [P46]
19. "such as": "such as On-Live [29] and Gaikai [28]" [P18] | 20. "provide(s) for": "providing for performance that accounts for any time-of-day affects" [P42]
## D. Against the reference profiles
- Mean sentence length | matches advisor (or longer) | many 25-40 word sentences, e.g. P3, P5, P46; mean seems above 24 (rough)
- Short sentences (share) | matches advisor | under 10 words is rare, about 3-5% (rough), e.g. "We call the former response time and the latter recovery time." is 12
- Paragraph | matches neither | intro paragraphs about 90-110 words; P46 about 400 words; P72 about 230
- "we" / "our" per 1k | matches advisor on "we", student on "our" | "we" about 15 uses; "our" about 20 uses, clustered in methodology and limitations (rough)
- Past-tense share | matches advisor (low) | past only for method choices ("we selected", "Data was gathered"); results and related work are present
- Related work tense | matches advisor | "Cao et al. [5] analyze ... They find"
- Own earlier work | matches advisor | "Claypool et al. [10] analyze" treated like other authors
- Hedges | matches advisor | "generally" about 25 times, plus "likely", "mostly", "tends to"
- Subordinator-initial | matches advisor | "When competing with", "Before the competing", "Since gameplay", "While Luna"; about 15% of results sentences
- Transition-initial | matches advisor | "However,", "Moreover,", "In contrast,", "Similarly,", "In particular,", "Thus,"
- "since" per 1k | matches advisor | "Since Internet conditions ... can change", "since all player input needs"
- Citation rate | matches advisor (higher) | about 10 bracket cites per 1k, heaviest in P4, P18-19
- Oxford comma | matches neither | "Google Stadia, NVidia GeForce Now, and Amazon Luna" [P1] vs "Google Stadia, NVidia GeForce Now and Amazon Luna" [P6]
- Spaced units | matches student | "16.5 ms", "35 Mb/s", "60 Hz" dense, but seconds unspaced "185s"
- "ms" vs "milliseconds" | matches student | "ms" many times, "milliseconds" once [P36]
- Decimals | matches student | "22.3 f/s", "11.9 ms", "0.5x", "0.35"
- Headline N | matches neither | "15 runs for each test condition" [P6]; no participants
- Person noun | matches neither | "game players" [P23] and "noticeable to users" [P62] both used
- Descriptives | matches neither | "standard deviations shown in parentheses" [P61], no "M=" notation
- Effect sizes | matches advisor | none; only 95% CI shading
- Caption style | matches student | "Figure 1: Measurement testbed." and "Table 3: Round-trip time (ms) without a competing TCP flow." fragments with final period
- Definition before use | matches advisor | metrics defined in separate paragraphs (P51-54) before the scatter-plot paragraph
- Future work | matches advisor | "Our future work is to consider HTTP-based streaming" [P70]; also "Future work should see if"
- Roadmap | matches both | P8 is one semicolon-joined sentence
- Method design sentence | matches advisor | "we designed a novel methodology that runs the game systems via a script" [P6]
- Nominalizations | matches advisor | heavy noun stacks such as "bitrate fairness combined with a measure of adaptiveness to congestion"
## E. If a writer with the student's habits imitated this paper
1. They would call the units of analysis "participants" or "players" with a spelled-out headline N; this paper reports "15 runs" per condition and treats the three systems as actors.
2. They would add tests, effect sizes or Bonferroni notes; this paper uses only means, SDs in parentheses and 95% confidence-interval shading, and reads patterns by eye.
3. They would put related work in past tense ("found", "showed"); this paper uses present ("Cao et al. [5] analyze ... They find").
4. They would use short, crisp sentences and spaced units everywhere; this paper uses 30-40 word sentences, en-dash lists and "185s" or "0.5x BDP" notation.
5. They would define a metric inside the figure paragraph; this paper gives response time, recovery time, adaptiveness and fairness their own paragraphs, with an equation, before the figure is read.
6. They would write "Future work could ..." once in the conclusion; this paper has a limitations-and-future-work section before the conclusion with "Our future work is to" and "Future work should see if".
7. They would describe heatmaps with numbers; this paper reads color metaphors ("cool", "warm", "hot", "hottest") and oval positions, with almost no numbers in the figure prose.
8. They would write a Discussion section and end with a call to action; this paper has none and ends with a general usefulness sentence ("hopefully deter, resulting network congestion"). They would also avoid anthropomorphic verbs; this paper says "GeForce defers" and "Stadia dominates".
## F. Register and word choice
- Academic vocabulary:
  1. capitalize on: "Systems that capitalize on this opportunity" [P2]
  2. exacerbated: "generally exacerbated by small queues" [P7]
  3. heretofore: "heretofore untested" [P17]
  4. markedly: "markedly different responses" [P1]
  5. coupled with: "coupled with BBR’s adjustment to the amount of data sent" [P16]
  6. akin to: "more akin to high-definition, live video" [P18]
  7. manifests: "delay (which manifests when the bottleneck router queue becomes filled" [P59]
  8. dictates: "that dictates when BBR performs well" [P13]
  9. appreciably: "not appreciably affect performance or QoE" [P62]
  10. gained traction: "has gained traction" [P5]
  11. hold out the promise of: "hold out the promise of providing a convenient gaming experience" [P71]
  12. deter: "hopefully deter, resulting network congestion" [P74]
  13. encompassing: "The encompassing colored circles represent the general areas of operation" [P56]
  14. deliberately: "deliberately not computing the bitrates during the initial response" [P47]
  15. resilient: "GeForce has more resilient frame rates" [P65]
- Nominal style (verbatim): "bitrate fairness combined with a measure of adaptiveness to congestion" [P44]; "the bitrate requirements for frequent, high-quality video frames" [P3]; "BBR’s bandwidth consumption" [P14]; "the interaction with cloud-based game streaming systems" [P17]; "indicators of player quality of experience" [P44]; "The time to respond to congestion caused by an arriving TCP flow" [P7]; "comparative performance and congestion responses to competing TCP flows" [P1]; "the relative difference between the bottleneck queue size and bandwidth-delay product" [P13].
- Plain spots: "our campus network is not the bottleneck" [P33]; "which makes sense given that TCP Cubic generally increases sending rates until there is packet loss" [P63]; "For consistency, all this is done by the scripts automatically, without manual intervention." [P41]
- Verbs: (a) authors: present, compare, analyze, measure, select, develop, compute, consider, call, repeat; (b) data: show, depict, differ, defer, take, share, respond, recover, decrease, depend upon, indicate. Typical quotes: present: "This paper presents an analysis of the network congestion response for three commercial cloud-based game streaming systems" [P6]; call: "We call the former response time and the latter recovery time." [P51]; show: "The results show the three game systems have similar bitrates when faced with capacity constraints" [P7]; indicate: "bitrates for all three systems decrease, indicating they respond to the presence of other traffic" [P46]
- One-sentence fingerprint:
  1. "Cloud-based game streaming is emerging as a convenient way to play games when clients have a good network connection." [P1]
  2. "Our work complements the above work by investigating the interaction with cloud-based game streaming systems, heretofore untested, first TCP Cubic and then TCP BBR." [P17]
  3. "Stadia takes more than its fair share, Luna shares fairly equally, and GeForce defers to the competing flow more than necessary." [P7]
  4. "Visually, when competing with TCP Cubic, GeForce is entirely “cool” and always gets less than its fair share of the capacity." [P49]
  5. "our focus is on a comparison of congestion response, not necessarily the quality of the individual connections." [P34]
