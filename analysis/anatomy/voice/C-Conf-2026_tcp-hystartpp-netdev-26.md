# Voice: Validation and Evaluation of HyStart++ for Linux (C-Conf-2026_tcp-hystartpp-netdev-26)
claypool_lab | 2026 | Proceedings of the 0x1A NetDev Conference
## A. Section by section
### Abstract
- Moves in order:
  - problem: names the default mechanism and its failure on variable-delay paths.
  - prior fix: HyStart++ adds Conservative Slow Start.
  - contribution: validates the Linux implementation against RFC 9406 and shows it through case studies.
  - evaluation: several network paths, with satellite links as the hard case.
  - result and caveat: improves early goodput in some cases, but restricts utilization.
- Sentence shapes: six sentences, all long (30 to 60 words). Openers: "Linux TCP CUBIC defaults to", "HyStart++ was designed to", "Our work validates an", "Then, we evaluate HyStart++", "Our results show that", "However, HyStart++'s reaction to". Present tense for the work and results, past passive for the design. Actor is "our work" or "our results". No numbers at all.
- Templates:
  - {Protocol} defaults to {mechanism}, but {mechanism} can perform poorly over {condition}.
  - Our work validates {X}, confirming adherence of {code} to {spec}.
  - Our results show that {X} improves upon {Y} by {mechanism} in some cases.
  - However, {X}'s reaction to {condition} restricts {metric}, motivating further {work}.
- Quotes:
  - "Then, we evaluate HyStart++ over several network paths, focusing on networks with high delay variation, including satellite links." [P1]
  - "Our work validates an implementation of HyStart++ for Linux" [P1]
### Introduction
- Moves in order:
  - background: defines slow start and why an exit mechanism exists.
  - problem: HyStart fails with delay variation, with consequences.
  - prior fix: HyStart++ and CSS.
  - this paper, validation: flowcharts and an instrumented trace.
  - this paper, evaluation: testbed and GEO satellite, with a preview of results.
  - contributions: five bullets.
  - roadmap: one semicolon-joined sentence inside the last bullet's paragraph.
- Sentence shapes: openers "TCP slow start rapidly increases", "However, unchecked slow start growth", "Linux CUBIC therefore uses", "However, HyStart can perform", "As a result, HyStart may", "This paper validates and evaluates". Present tense, active, "we" enters at P5 ("We first compare"). Sentences 20 to 40 words; a few two-clause "which" or "where" sentences. Citations are bracketed numbers placed before the period. No parentheses except to define abbreviations: "(cwnd)", "(RTTs)", "(CSS)".
- Templates:
  - {A} can perform poorly on {paths} [ref]. As a result, {A} may {failure}.
  - {X} was proposed to reduce this shortcoming of {Y} by adding {feature} [ref].
  - This paper validates and evaluates {X}. We first compare {A} against {B}.
  - The main contributions we make in this paper are: {bullets}.
  - The rest of the paper is organized as follows: Section II reviews {a}; Section III presents {b}.
- Quotes:
  - "This paper validates and evaluates a Linux implementation of HyStart++." [P5]
  - "The main contributions we make in this paper are:" [P7]
  - "However, HyStart++ can still be conservative under high delay variation" [P6]
### Related work
- Moves in order:
  - run-in bold headings (Slow Start and Slow Start Exit; HyStart; HyStart++; wireless and satellite paths; Relation to Prior Work).
  - chronological sketch of the idea, then the specific mechanism with its weakness.
  - closing paragraph states non-novelty.
- Sentence shapes: openers "Early work in congestion", "Later work attempted to", "For example, Limited Slow-Start", "Because loss-based slow start", "Instead of waiting for", "Prior work has shown". Mix of past tense for specific prior systems ("reduced", "used", "estimated") and present perfect or present for the state of knowledge. Subject is the mechanism or "prior work", rarely a named author. Compare-and-contrast with "while" ("TCP Vegas used ... [7], while TCP Westwood+ estimated"). Citation by number only.
- Templates:
  - Early work in {area} introduced {concept} [ref]. Later work attempted to {goal}.
  - {A} {did X} [ref], while {B} {did Y} [ref].
  - These approaches showed {value}, but they were {general} rather than {specific}.
  - This paper does not propose {new thing} - instead, it validates and evaluates {X}.
- Quotes:
  - "Prior work on the SEARCH algorithm studied slow start exit under delay-variable paths" [P17]
  - "Because loss-based slow start exit can be too aggressive, prior work explored non-loss signals" [P14]
### Methodology or system (Sections III and V-A)
- Moves in order:
  - plan of the section and color legend (III).
  - description of the specified algorithm, then of the Linux flow (III-A, III-B).
  - testbed scenario, hardware list, software setup, factor grid, run counts (V-A).
  - satellite testbed, scheduling logic, run counts.
- Sentence shapes: openers "This section validates the", "When HyStart++ detects a", "Instead, it transitions into", "The sender PC is", "We use a PC", "For each configuration, we perform". Present tense; "we" for decisions ("We consider bottleneck rates of"); passive-free hardware descriptions. Many facts per sentence (kernel version, CPU, RAM). Numbers always with a unit and a space. Parentheses hold abbreviations, "(10 s)" and "(0.7)".
- Templates:
  - The {role} is {device} running {OS}, configured with {specs}.
  - We consider {factor} of {a}, {b}, and {c}.
  - For each configuration, we perform {n} {tool} downloads with each {algorithm}.
  - Using a dedicated {unit} for each {factor} allows {benefit} without {cost}.
- Quotes:
  - "The router is a Raspberry Pi running Linux 5.10.63-v7l+ on a quad-core ARM Cortex-A72 processor." [P41]
  - "The testbed mimics a typical scenario in which a laptop downloads from a server" [P39]
### Results or analysis (Sections IV and V-B to V-F)
- Moves in order:
  - validation: matching behaviors, then Match* differences, then summary.
  - representative trace walked round by round.
  - per-algorithm completion-time paragraphs, then satellite repeat with interpretation.
  - tradeoff paragraphs (retransmissions, queue), synthesis sentence.
  - tables and exit classification with percentages.
  - Summary of Findings with First, Second, Third.
- Sentence shapes: openers "The initialization behavior in", "The round-transition behavior is", "Traditional slow start provides", "HyStart has the largest", "HyStart++ generally lies between", "Taken together, the controlled". Present tense throughout results; actor is the algorithm ("HyStart produces substantially fewer retransmissions"). Almost no "we". Explanation sentence following each claim begins with "Because", "Its", or "This". Numbers sparse: percentages and run counts.
- Templates:
  - {A} {metric} is marked Match* in Table II. Both {X}. However, the RFC {a}, whereas Linux {b}.
  - {A} provides the shortest {metric}. Because {reason}, it {behavior}.
  - {C} occupies an intermediate operating point. It {gains} while {costs}.
  - Taken together, the results show that {A}, {B}, and {C} occupy different operating points.
  - First, {A}. Second, {B}. Third, {C}.
- Quotes:
  - "HyStart++ generally lies between traditional and HyStart." [P55]
  - "HyStart++ occupies an intermediate operating point." [P60]
  - "The three algorithms are relatively close in download time for the smallest objects" [P52]
### Discussion
- Moves in order:
  - synthesis with "However" caveat on high-variability links.
  - failure-mode shift from premature to delayed exit.
  - direction 1: parameter tuning with a concrete example.
  - direction 2: delivery-based signal with conservative and aggressive designs.
  - overall verdict and "We leave ... to future work."
- Sentence shapes: openers "Our results show that", "At the same time, the", "One direction to improve", "A more fundamental direction", "Overall, the results suggest". Modal "could", "may", "would", "likely" appear in nearly every sentence. Subject: "our results", "the sender", mechanism names. Long sentences (35 to 55 words). No numbers.
- Templates:
  - One direction to improve {goal} could be to {action}. For example, {detail}.
  - A more fundamental direction change is to use {signal} as an additional {mechanism}.
  - {A} may benefit from {B}, while {C} may require {D}.
  - We leave the design and evaluation of {X} to future work.
- Quotes:
  - "Further adjustment should therefore address both false delay signals and overly long probing" [P72]
  - "We leave the design and evaluation of such delivery-aware slow start mechanisms to future work." [P75]
### Limitations
- Absent as a section. Scoping lives in P18 ("This paper does not propose a new slow start mechanism"), the satellite interpretation [P58] and the discussion caveats [P71].
### Conclusion and future work
- Moves in order:
  - recap of validation (past tense: "compared", "showed", "identified").
  - recap of evaluation (past tense "showed", present "achieves").
  - satellite recap with "Thus".
  - future work in two sentences, then rationale.
- Sentence shapes: openers "This paper validates and evaluates", "The validation compared the", "The evaluation showed that", "On the Viasat satellite", "Thus, HyStart++ improves", "Future work could consider". Mix of past for what was done and present for what the data show. 30 to 50 words each; lists in "including" phrases.
- Templates:
  - This paper validates and evaluates {X}. The validation compared {A} against {B} and showed that {C}.
  - Thus, {X} improves {Y} in some settings, but {Z} remains {problem}.
  - Future work could consider {A}. Other future work could investigate {B}.
- Quotes:
  - "Other future work could investigate slow start mechanisms that replace or augment delay-based detection with delivery-based behavior." [P79]
  - "delay alone remains an ambiguous congestion signal on wireless and satellite paths." [P78]
## B. Results reporting
- How a figure or table is brought in and read:
  - Sentence names the figure and says what it shows, then explains axes and encodings ("Each point is the mean value for that size"), then tells which direction is better, then the paragraphs interpret. Example: "Figure 8 shows download time as a function of object size over the controlled dataset." (Fig. 8 text)
  - Example 2: "Along both axes, lower is better, so the best performance is in the bottom left corner." (Fig. 10 text)
  - Tables: "Table III classifies each slow start exit as early, timely, or late." then definitions, then percentages (Table III text).
- Distinct formats for numbers and statistics:
  - Run counts: "This produces 2,430 runs per algorithm and 7,290 controlled runs overall." [P44]
  - Approximate shares: "exits early in approximately 65% of runs" (Table III text)
  - Fraction: "using roughly half of the normalized queue occupancy" [P63]
  - Interval band: "Shaded regions show 95% confidence intervals." (Fig. 8 caption)
  - Mean with SD in a table caption: "Values are reported as means with standard deviation in parentheses." (Table IV caption)
  - Growth rate: "(down from 2× to 1.25×)" [P51]
  - Range: "clamp it to 4-16 ms" [P30]
  - Size threshold: "for transfers above about 3 MB" [P57]
  - Formula: "(inflight -BDP)/BDP" (Fig. 11 text)
- Tense, person, hedging: present tense for results ("HyStart has the largest completion times"); past tense in the conclusion recap; third-person algorithm subjects; hedges "generally", "approximately", "can", "may", "in some cases". Before each number comes a qualitative claim; after comes a mechanism ("Because ...") or "This indicates ...".
- Number load: values live mostly in figures and tables; results prose uses ranks and adjectives ("substantially", "considerably", "a bit"). A typical results sentence carries 0 to 1 numbers. Most number-dense prose sentence: "HyStart exits early in approximately 65% of runs and exits within the timely region in about 32% of runs." (Table III text)
## C. Characteristic words
1. "However," - sentence opener for every caveat ("However, HyStart can perform poorly").
2. "Consequently," - consequence of a design ("Consequently, all three algorithms are sampled").
3. "Thus," - conclusion of a paragraph ("Thus, CSS prevents many premature exits").
4. "Instead," - contrast ("Instead, it transitions into Conservative Slow Start").
5. "Because" - mechanism explanation ("Because traditional slow start does not use").
6. "while" - contrast clause ("while TCP Westwood+ estimated").
7. "whereas" - RFC versus Linux ("whereas the Linux implementation uses").
8. "Both ... and" - matching ("both the RFC and the Linux implementation").
9. "substantially" - degree ("substantially fewer retransmissions").
10. "generally" - hedge ("HyStart++ generally lies between").
11. "approximately" - numeric hedge ("approximately 24 hours").
12. "in some cases" - scope ("better early goodput in some cases").
13. "premature" - problem word ("premature slow start exits").
14. "intermediate" - positioning ("an intermediate operating point").
15. "the sender" - person noun ("allows the sender to continue probing").
16. "For example," - specification ("For example, the delay threshold could be adapted").
17. "In particular," - focus ("In particular, the sender must distinguish").
18. "This indicates" - interpretation ("This indicates over the satellite network").
19. "marked" - status words ("is marked Match* in Table II").
20. "operating point" - tradeoff language ("occupy different operating points").
## D. Against the reference profiles
Mean sentence length | matches advisor | long, technical sentences of 25 to 40 words in abstract and discussion (rough impression)
Short sentences (share) | matches advisor | few short sentences; about 10% such as "HyStart has the largest completion times."
One-sentence paragraphs | matches advisor | Section IV and III-A single-sentence blocks, about 8 of 60 prose blocks
"we" per 1k words | matches advisor | "We" used about 15 times in 4,500 words (rough count)
"our" per 1k words | matches advisor | "Our results", "Our work", "Our validation" about 6 times
Past-tense verb share | matches advisor | present-tense results ("HyStart has the largest completion times"), past only in conclusion
Related work tense | matches neither | mixed: "introduced", "reduced" (past) beside "estimated" and "has shown"
Own earlier work | matches neither | not applicable; no self-citation of earlier work
Hedges per 1k | matches advisor | "may", "can", "generally", "likely", "roughly" frequent
Subordinator-initial sentences | matches advisor | "Because loss-based slow start exit..." [P14], "As a result,", "While in CSS" [P51]
Transition-initial sentences | matches advisor | "However," about 12 times, "Consequently,", "Thus,", "Finally,"
"since" per 1k | matches student | no "since" found; "Because" used instead
"while" per 1k | matches advisor | "while" about 8 times: "while TCP Westwood+ estimated"
Citation rate per 1k | matches advisor | bracketed numbers in Introduction and Related Work only (rough: 14 in 4,500 words)
Oxford comma share | matches student | "bottleneck rate, base RTT, queue size, and jitter" [P43]
Spaced units | matches student | "25 ms", "10 s", "5 MB", "144 Mb/s" always spaced
"ms" / "milliseconds" | matches student | "ms" used; "milliseconds" not used
Decimals per 1k | matches advisor | few decimals ("1.25×", "0.7", "6.14.0" version strings)
Headline N | matches neither | "2,430 runs per algorithm"; no participants
Person noun | matches neither | "the sender", "the receiver"; neither players nor users
Descriptives | matches neither | "means with standard deviation in parentheses" in table caption only
Effect sizes | matches advisor | none
Caption style | matches student | fragments with final period: "Overview of the TCP callbacks used by the Linux HyStart++ implementation."
Definition before use | matches student | early/timely/late defined inside the Table III paragraph
Conclusion future work | matches advisor | "Future work could consider ... Other future work could investigate"
Roadmap | matches advisor | one semicolon-joined sentence [P12]
Method sentence about the design | matches advisor | "We evaluate the Linux implementations of traditional slow start, HyStart, and HyStart++"
Nominalizations per 1k words | matches advisor | "implementation", "behavior", "validation", "utilization", "occupancy" very frequent
## E. If a writer with the student's habits imitated this paper
1. They would write "we found" in past tense for results; this paper uses present tense for what the data show ("HyStart has the largest completion times").
2. They would define a term in a separate sentence before a figure; this paper puts definitions inside the table paragraph after the "classifies" sentence.
3. They would put dz or M/SD in prose; this paper reports no tests and keeps SD only in a table.
4. They would give a participant-style N headline; this paper gives "2,430 runs per algorithm".
5. They would write "players" or "users"; this paper uses "the sender" and algorithm names as actors.
6. They would add "our" repeatedly ("our testbed"); this paper writes "The testbed mimics" and "The router applies".
7. They would add a limitations paragraph; this paper has none and scopes claims with "in some cases" and "does not eliminate".
8. They would write "Future work could ..." alone; this paper adds "Other future work could investigate ..." and first, a Discussion that ends "We leave ... to future work."
## F. Register and word choice
- Academic vocabulary (formal, non-topic):
  1. "adherence" - "confirming adherence of the code base to the Request for Comments"
  2. "premature" - "premature slow start exits"
  3. "intermediate" - "an intermediate phase between slow start"
  4. "irreversible" - "making the first delay signal irreversible"
  5. "transient" - "transient delay variation"
  6. "substantially" - "substantially fewer retransmissions"
  7. "overshoot" - "substantial overshoot beyond the path BDP"
  8. "persistent" - "whether the delay signal is persistent"
  9. "conservative" - "terminating slow start conservatively"
  10. "motivating" - "motivating further adjustments to HyStart++"
  11. "aggregate" - "In the aggregate result"
  12. "corresponding" - "the corresponding Linux implementation paths"
  13. "operating point" - "occupy different operating points"
  14. "restrict" - "restricts utilization"
  15. "incremental" - "provides an incremental path"
- Nominal style (verbatim): "validation outcome"; "slow start exit behavior"; "congestion window growth"; "completion time"; "queue occupancy"; "implementation-level differences"; "delay variation"; "premature exits".
- Plain spots:
  - "HyStart has the largest completion times." [P54]
  - "The sender runs Linux with the TCP stack configured to run one of" [P42]
  - "Each controlled run lasts 10 s." [P44]
- Verbs:
  - (a) authors: validate, evaluate, compare, examine, measure, present, report, show, collect, consider.
  - (b) data: show, indicate, illustrate, reach, provide, produce, occupy, reduce, exit, favor.
  - "Our results show that HyStart++ improves upon HyStart" [P1]
  - "This indicates over the satellite network, continuing aggressive slow start growth" [P56]
  - "we compare traditional slow start, HyStart, and HyStart++" [P6]
  - "HyStart produces substantially fewer retransmissions" [P60]
- One-sentence fingerprint:
  1. "HyStart++ generally lies between traditional and HyStart." [P55]
  2. "This paper does not propose a new slow start mechanism" [P18]
  3. "Traditional slow start provides the shortest average completion time across the evaluated object sizes." [P53]
  4. "HyStart++ occupies an intermediate operating point." [P60]
  5. "We leave the design and evaluation of such delivery-aware slow start mechanisms to future work." [P75]
