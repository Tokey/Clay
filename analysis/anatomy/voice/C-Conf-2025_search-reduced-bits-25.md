# Voice: Reducing Per-flow Memory Use in TCP SEARCH (C-Conf-2025_search-reduced-bits-25)
claypool_lab | 2025 | Proceedings of the IEEE World of Wireless, Mobile and Multimedia Networks (WoWMoM)
## A. Section by section
### Abstract
- Moves in order: Define: names the algorithm and what it is "designed to" do. Mechanism: "To do this," says how it works. Problem: "Unfortunately," names the per-flow memory cost. Approach: "We address ... by observing that ... and propose ..." Result: one quantified sentence (50% or even 75%). Generalization: one short sentence with "too".
- Sentence shapes: openers "The Slow start Exit", "To do this,", "Unfortunately, this delivery", "We address this per-flow", "Evaluation of our approach", "Our approach is". Present tense, active with "SEARCH" or "our approach" as subject; one "we". Sentences run 15 to 35 words; one parenthetical (the acronym); numbers only in the result sentence.
- Templates: The {ALGORITHM} is designed to {goal} after {X} but before {Y}. | We address {problem} by observing that {X} only needs {Y}. | Evaluation over {network} shows {metric} can be reduced by {x}% or even {y}%.
- Quotes: "Unfortunately, this delivery history must be kept per-flow, adding additional memory load for each TCP connection." [P1] | "Our approach is generalizable to other network algorithms, too, and historical data tracking." [P1]
### Introduction
- Moves in order: define the algorithm and mechanism in two sentences [P2]; explain slow start with a Figure 1 walk-through, left then right panel [P3-P4]; status (IETF draft, open source) [P5]; problem: bins and u32 memory overhead [P6]; motivation by scale of concurrent flows with cited evidence [P7]; proposal "To address this challenge, we propose" [P8]; two-item contribution list [P9-P10]; one-sentence semicolon roadmap [P11].
- Sentence shapes: "The Slow start Exit At", "During the slow start phase,", "However, when the network", "Note, if the sent", "Since SEARCH benefits from", "To address this challenge,". Present tense; "we" only in proposal and contributions; subjects are the algorithm, TCP, the network. Sentences 20 to 45 words in [P6]-[P7]; spaced en-dashes and parentheses for glosses; few numbers (25 bins, 4 bytes).
- Templates: To address this challenge, we propose {technique} to {effect} while preserving {quality}. | Although demonstrated in {X}, this optimization can also be applied to {Y}. | Since {X} benefits from {Y}, the window requires {Z}. | The remainder of this paper is organized as follows: Section {N} {verb}s {X}; ...
- Quotes: "Although demonstrated in SEARCH, this optimization can also be applied to other network protocols that use historical data tracking." [P8] | "The contributions of this paper are two-fold:" [P9]
### Related work
- Moves in order: one-sentence framing claim [P12]; prior work 1 with gap "it does not address" [P13]; prior work 2 with limit "However, their approach requires" [P14]; prior work 3 (BBR) with cross-benefit remark [P15-P16]; positioning "Our work complements these studies" [P17].
- Sentence shapes: "Tangwongsan et al. [6] provide", "While their work explores", "Oge et al. [7] propose", "However, their approach requires", "Cardwell et al. [8] introduce", "Our work complements these". Present tense for cited work; cited authors as subjects with "et al."; numeric bracket after the name; one to two sentences per work.
- Templates: {Author} et al. [n] propose {X}, focusing on {Y}. | While their work explores {X}, it does not address {gap}. | However, their approach requires {limit}, making it less practical for {context}. | Our work complements these studies by {introducing} {X}.
- Quotes: "Oge et al. [7] propose scalable hardware implementations of sliding-window aggregates, focusing on performance optimization." [P14] | "BBR could perhaps benefit from the reduced memory afforded by the bit-shifting techniques in our paper." [P16]
### Methodology (SEARCH overview and bit-shifting technique)
- Moves in order: restate what SEARCH does and its principle [P18]; sliding window and bins [P19]; default settings and 100-byte total [P20]; worked example u32 versus u8 with arithmetic bullets [P21-P27]; pseudo-code then line-by-line walkthrough [P28-P30]; property summary [P31].
- Sentence shapes: "SEARCH identifies the congestion", "Rather than tracking individual", "In total, the latest", "By default, each bin", "In the case where", "Finally, Line 26 stores". Present tense, system-as-subject or passive ("the value is scaled"); authors do not appear; code identifiers in running text (MAX SIZE, curr index); numbers are concrete example values.
- Templates: In the case where {X} is too large to be stored, {operation}. This repeats ({step}) until {condition}. | Line {n} {verb}s {X} by {Y} and stores this in {Z}. | This ensures that {all items} remain {property} relative to each other. | Computing {X} for {a} yields {v} and for {b} yields {v}.
- Quotes: "The bit-shifting algorithm only acts when a bin is being updated" [P29] | "This approach dynamically adjusts bin values only when needed, ensuring minimal overhead" [P31]
### Evaluation (results)
- Moves in order: preview of what is evaluated and the exit criterion [P32]; testbed and hardware with spaced units [P33, P40]; simulation and data collection [P41]; Figure 6 legend then reading for one run [P42-P43]; 45-run MSE (Figure 7) with rationale and recommendation [P44-P47]; memory scaling (Figure 8) [P48-P49]; Table I definitions, reading, synthesis [P50-P52].
- Sentence shapes: "This section describes how", "All configurations, including the", "The left side graphs", "From the figure, comparing", "Note, while Figure 7", "From the table, as the". Present tense throughout including results; "we" only for methods ("we compute"); passive for setup ("is collected", "are simulated"). 25 to 60 words per figure-reading sentence; numbers concentrated in the table-reading paragraph [P51].
- Templates: The {left/right} graphs in {Fig} show {X} ({color} line), which {role}. | From the {table/figure}, as {X} decreases, {Y} remain {pattern}. | For instance, the average {X} for {a} is slightly higher at {v} compared to {w} for {b}. | Overall, the analysis suggests {X} can be reduced from {a} to {b} with {outcome}.
- Quotes: "In fact, the SEARCH exit points are the same for all bin sizes, except for u4" [P43] | "Overall, the analysis suggests SEARCH bin sizes can be reduced from u32 to u16 with identical algorithm performance" [P52]
### Discussion
- Moves in order: interpretation, only relative amounts needed [P53]; tunability with two contrasting server types [P54]; generalization to other history-keeping algorithms [P55].
- Sentence shapes: "From our analysis, storing", "This means fewer bytes", "Moreover, the approach presented", "Conversely, TCP servers on", "The bit-shifting approach as". Present tense with modals "may choose", "could make use"; subjects are the technique and servers; dashes for asides; no numbers beyond u-sizes.
- Templates: From our analysis, {X} is not needed -- {Y} only needs {Z}. | {Servers A} may choose {X} since {reason}. Conversely, {servers B} may use {Y}. | Potentially any algorithm that {property} could make use of {technique}.
- Quotes: "TCP servers on resource-constrained devices may use small bins – u8 or even smaller" [P54] | "This means fewer bytes – u16 or even u8 – can be used without sacrificing SEARCH accuracy." [P53]
### Limitations
- Moves in order: processing overhead not evaluated, mitigated by typical shift count [P56]; only SEARCH memory counted, remedy suggested [P57].
- Sentence shapes: "Our work does not", "While the number of", "When bit-shifting is required", "The analysis of overhead", "There is still per-flow". Present tense; "Our work" as subject; plain statement then mitigating "While" or "in practice".
- Templates: Our work does not evaluate {X}. While {mitigation}, this could still be significant for {Y}. | The analysis presented only considers {X}. {Further analysis} could put this in perspective.
- Quotes: "Our work does not evaluate the processing overhead for bit shifting." [P56] | "Analysis of the relative per-flow overhead for SEARCH (with and without smaller bins) could put this in perspective." [P57]
### Conclusion and future work
- Moves in order: recap the technique with its trade-off [P58]; recap the result with a concrete implication [P59]; future work: more evaluation, combine with BBR, broader link types [P60].
- Sentence shapes: "To dynamically reduce per-flow", "This reduces data fidelity", "Evaluation shows that compared", "For example, a u16", "Future work could do". Present tense; "we propose" once; "could" for forward claims; one number-light example.
- Templates: To {goal}, we propose {technique} that {effect}. | Evaluation shows that compared to {default}, {a} or even {b} have {outcome}. | Future work could do {X}, beyond {limit}. | {X} could be combined with {Y}, perhaps improving upon {Z}.
- Quotes: "Future work could do a more detailed evaluation of SEARCH with different bin sizes" [P60] | "could help support and refine SEARCH deployment" [P60]
## B. Results reporting
- How a figure or table is brought in and read: (1) "Figure N illustrates/shows ..." or "The results presented in Table I highlight ..."; (2) name axes and lines with colors in parentheses; (3) define markers or columns; (4) "From the figure/table," read the pattern; (5) "For instance," numbers; (6) "Overall," verdict.
  - "The left side graphs in Figure 6 show the cumulative delivered bytes (blue line) and twice the previously delivered bytes (green line)" [P42]
  - "The x-axis is the bin size (in bits) and the y-axis is the per-flow memory overhead." [P48]
- Formats for statistics and numbers:
  - Percent: "The percentage of runs exiting slow start early is consistent at 4.4% for all bin sizes." [P51]
  - Time with unit word: "slightly higher at 11.5 seconds compared to 11.3 seconds for u8" [P51]
  - Spread by definition only: "averaged over all runs with the standard deviation in parentheses" [P50]
  - Sample size: "We do so for 45 runs over the same Viasat link as in Figure 6 (which has 1 run)." [P45]
  - Metric: "we compute the mean squared error (MSE)" [P45]; computed value: "yields 0.375 and for the u8 bins yields 0.375" [P27]
  - Threshold: "(0.35 by default)" [P42]; memory: "the 25 bin window needs to be 100 bytes" [P20]
- Tense, person and hedging: present tense for results; agentless; "we" appears for analysis steps only; hedges are "slightly", "somewhat", "almost identical", "about the same", "typically". Before a number: "For instance," or "From the table,"; after a number: contrast ("However, late exits increase from ... to ...") then a verdict.
- Number load: values live in Table I and figures; prose carries 4 to 8 numbers in [P51]; a typical results sentence carries 2 to 4 numbers. Most number-dense prose sentence: "For instance, the average exit time for u4 is slightly higher at 11.5 seconds compared to 11.3 seconds for u8 and 11.2 seconds for u16 and u32." [P51]
## C. Characteristic words
1. "Unfortunately," - problem flag: "Unfortunately, this delivery history must be kept per-flow" [P1] | 2. "However," - contrast: "However, when the network reaches its capacity" [P3]
3. "Note," - side remark: "Note, SEARCH with u16 bins can fit" [P49] | 4. "i.e.," - gloss: "(i.e., it has stopped doubling)" [P18]
5. "e.g.," - example: "(e.g., with u8 bins, the MAX SIZE would be 255)" [P28] | 6. "significantly" - intensifier: "significantly lowering the memory footprint" [P8]
7. "even" - extension: "u16 or even u8" [P53] | 8. "too" - sentence-final additive: "reducing processing overhead, too" [P19]
9. "perhaps" - hedge: "perhaps improving upon their default start-up exit conditions" [P60] | 10. "potentially" - hedge: "potentially any algorithm that keeps historical data" [P55]
11. "somewhat" - hedge: "somewhat similar to that used by SEARCH" [P15] | 12. "typically" - frequency hedge: "typically only one shift or at most two" [P56]
13. "Moreover," - addition: "Moreover, the approach presented" [P54] | 14. "Conversely," - contrast: "Conversely, TCP servers on resource-constrained devices" [P54]
15. "Overall," - verdict: "Overall, the analysis suggests" [P52] | 16. "As expected," - confirmation: "As expected, Cubic has the lowest memory overhead" [P49]
17. "Since" (sentence-initial reason): "Since SEARCH benefits from fine-grained tracking" [P6] | 18. "per-flow" - recurring modifier: "per-flow memory use" [P48]
19. "tunable" - property word: "is tunable to different environments" [P54] | 20. "From the table/figure," - reading cue: "From the table, as the bin size decreases" [P51]
## D. Against the reference profiles
- Mean sentence length | matches advisor | roughly 22-25 words by estimate; long compound sentences in [P6], [P7], [P43]
- Short sentences (share) | matches advisor | few under 8 words; "Figure 1 illustrates this behavior." [P3] is one of a handful
- One-sentence paragraphs | matches advisor | about 8 of 30 prose paragraphs, rough, inflated by extraction fragments
- "we" and "our" per 1k | matches advisor | about 10 "we" and 10 "our" in about 2,800 words, roughly 3.5 each per 1k
- Past versus present verb share | matches advisor | nearly all present; "was presented" [P5] is the rare past
- Related work tense and own earlier work | matches advisor | "provide", "propose", "introduce" [P13-P15]; "SEARCH has demonstrated its effectiveness in wireless networks [1]" [P19]
- Hedges per 1k | matches advisor | dense: perhaps, potentially, somewhat, typically, mostly, about, may, could
- Subordinator-initial and "since" | matches advisor | about 10 of about 150 sentences open "Since", "While", "Although", "When"; five "since" (about 1.8 per 1k)
- Transition-initial sentences | matches advisor | "Unfortunately," "However," "Moreover," "Conversely," "Overall," "In fact,"; roughly 8 to 10 percent
- "while" per 1k | matches advisor | "While SEARCH has demonstrated" [P19], "While 100 bytes" [P20]
- Citation rate per 1k | matches student | 8 numeric citations in about 2,800 words, about 3 per 1k
- Oxford comma share | matches student | every list has it: "gateways, embedded systems, and middleboxes" [P7]
- Spaced units and "ms" | matches advisor | "32 GB", "10 Gb/s", "36 MB"; seconds spelled out; no "ms"
- Decimals per 1k | matches student | 4.4%, 22.2%, 11.5 seconds, 0.375
- Headline N, person noun, descriptives | matches neither | "45 runs"; servers and flows, no people; SD only in a table
- Effect sizes | matches advisor | none, no tests
- Caption style | matches student | "Fig. 3: Bit-shifting applied to u8 bins." fragment with final period (IEEE template)
- Definition before use | matches student | defined inside the figure paragraph: "which serves as the key metric" [P42]
- Conclusion future work | matches student | "Future work could do ..." [P60]
- Roadmap | matches both | one semicolon-joined sentence [P11]
- Method sentence about the design | matches advisor | "we propose a key optimization"; "This section describes how we evaluate" [P8, P32]
- Nominalizations per 1k | matches advisor | "memory management", "performance optimization", "implementation", "deployment"
## E. If a writer with the student's habits imitated this paper
1. They would say "players" or "participants"; this paper writes about "servers", "flows" and "TCP connections", never people.
2. They would write results in past tense ("we found"); this paper reports in present ("the exit times remain exactly the same") [P51].
3. They would use "ms" and spaced time units; this paper spells out "seconds" and puts spread in a table.
4. They would report M and SD with symbols; this paper gives "standard deviation in parentheses" [P50] in a table only.
5. They would add Bonferroni or dz effect sizes; this paper has no tests and uses "without any significant sacrifice" informally.
6. They would keep "since" and subordinator-initial sentences rare; this paper opens many sentences with "Since", "While", "Although", "When".
7. They would write an introduction with a stated RQ and hypothesis; this paper has a two-item contribution list and a roadmap.
8. They would write related work in past tense ("showed"); this paper writes "propose", "provide", then a gap with "While ... it does not address".
## F. Register and word choice
- Academic vocabulary (formal non-topic words):
  - "inherent in": "fluctuations in RTT inherent in many wireless networks" [P19] | "leveraging": "by leveraging the principle that" [P18]
  - "complements": "Our work complements these studies" [P17] | "fidelity": "preserving data fidelity for SEARCH effectiveness" [P58]
  - "encouraged": "critique, deployment and improvements to SEARCH are encouraged" [P5] | "aggregate": "aggregate TCP memory usage" [P7]
  - "prompting efforts to": "prompting efforts to reduce buffer sizes" [P7] | "streamline": "streamline connection metadata" [P7]
  - "afforded by": "reduced memory afforded by the bit-shifting techniques" [P16] | "memory footprint": "lowering the memory footprint of the bins" [P8]
  - "accommodate": "to accommodate the cumulative bytes acked by TCP" [P20] | "Correspondingly": "Correspondingly, the Chokepoint exit percentage decreases" [P51]
  - "mimic": "designed to mimic common scenarios" [P40] | "at a premium": "if memory is at a premium" [P49]
  - "scales linearly": "memory use scales linearly with the bit size" [P48]
- Nominal style (verbatim): "memory-use reduction required" [P1]; "Efficient memory management" [P12]; "performance optimization" [P14]; "the implementation of the bit-shifting technique" [P11]; "RTT variation" [P20]; "a broader evaluation of SEARCH" [P60]; "SEARCH deployment" [P60]; "per-flow memory overhead" [P48]
- Plain spots: "this is mostly an academic exercise." [P46]; "While 100 bytes may not seem like a lot given memory sizes on many devices" [P20]; "a “safer” choice" [P47]
- Verbs, (a) what the authors do: propose, introduce, demonstrate, compute, evaluate, address, incorporate, simulate, collect, present. (b) what the data show: show, illustrate, highlight, suggest, deviate, remain, increase, decrease, exhibit, yield.
  - "we propose a key optimization" [P8]; "we compute the mean squared error (MSE)" [P45]
  - "Figure 8 illustrates this relationship." [P48]; "the analysis suggests SEARCH bin sizes can be reduced" [P52]
- One-sentence fingerprint:
  1. "Unfortunately, this delivery history must be kept per-flow, adding additional memory load for each TCP connection." [P1]
  2. "Note, while Figure 7 shows analysis of non-standard variable sizes (e.g., 5 bits, 13 bits) this is mostly an academic exercise." [P46]
  3. "Practically, only bin sizes of 8 bits (u8) and 16 bits (u16) should be considered as alternatives to 32-bit bins." [P47]
  4. "BBR could perhaps benefit from the reduced memory afforded by the bit-shifting techniques in our paper." [P16]
  5. "Decreasing the bin size to u4 somewhat degrades algorithm performance." [P52]
