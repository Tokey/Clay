# Voice: Tools and Techniques for Measurement of IEEE 802.11 Wireless Networks (C-Conf-2006_tools)
claypool_lab | 2006 | Proceedings of the Second International Workshop On Wireless Network Measurement (WiNMee)
Counts are rough (one close read, about 4,000 words, about 110 sentences). [P2] is an extraction fragment and is ignored.

## A. Section by section

### Abstract
- Moves in order:
  - Context and contribution: WLAN growth creates a need for real-world measurement, and this paper presents tools and techniques ([P1]).
  - Component list and openness: a host AP, a sniffer and layer tools, all open source on off-the-shelf hardware ([P1]).
  - Value and preview: the tools "facilitate WLAN performance analysis across network layers", then three case studies are listed ([P1]).
- Sentence shapes: 6 sentences, 20 to 45 words each. Openings: "With the growing popularity of" [P1]; "This paper presents tools and techniques" [P1]; "Together, these tools and techniques facilitate" [P1]. Present tense, with passive "three case studies are presented". Subjects are the artifacts ("these tools"), not "we". No parentheses.
- Templates:
  - "This paper presents {artifacts} for measuring {network type} in {setting}."
  - "To illustrate the usefulness of these {artifacts}, {n} case studies are presented."
- Quotes:
  - "This paper presents tools and techniques for measuring IEEE 802.11 WLANs." [P1]
  - "Together, these tools and techniques facilitate WLAN performance analysis across network layers" [P1]

### Introduction
- Moves in order:
  - Growth and prior work: WLAN growth, then research split into analytic models and simulation, with measurement only "Only recently" ([P3]).
  - Difficulty and need: measurement is harder than on wired LANs, so multi-layer observation matters ([P4]).
  - Gap: testbeds need custom solutions, commercial tools are black boxes or closed sniffers ([P5]).
  - Contribution: "This paper presents useful tools and techniques" for real-world 802.11 measurement, listed by layer ([P6]).
  - Roadmap: one sentence with semicolon-joined section items ([P7]).
- Sentence shapes: about 14 sentences, mostly 25 to 35 words, with citation-heavy clauses. Openings: "Initially, much of the WLAN research" [P3]; "However, accurate WLAN measurements have" [P4]; "Building network testbeds, a common approach" [P5]. Past for research history ("was conducted"), present for claims, present perfect for prior work ("There have been numerous studies" [P40]). Actors: "researchers", "engineers", "this paper". No "we".
- Templates:
  - "However, {topic} measurements have proven more elusive than {comparison}."
  - "Initially, much of the {field} research was conducted primarily through {method}."
- Quotes:
  - "However, accurate WLAN measurements have proven more elusive than measurements for wired LANs" [P4]
  - "This paper is organized as follows: Section II presents tools and techniques" [P7]
  - "are typically expensive and closed-source devices" [P5]

### Methodology or system (Section II, Techniques and Tools)
- Moves in order:
  - Overhead evidence: earlier baselines show the tools are cheap to run, cited to prior work ([P8]).
  - Sniffer rationale and build: sniffers are costly and closed, so a numbered Linux, card and driver recipe ([P9]-[P14]).
  - Host AP rationale and build: prior studies show buffers matter, so an open AP on a PC, with numbered steps ([P15]-[P16]).
  - Wireless and network tools: WRAPI+ by purpose and limits, then UDP Ping and UDP Heartbeat designs ([P17]-[P21]).
  - Application tools: existing tools named and what they report ([P22]-[P23]).
- Sentence shapes: long and list-heavy, 25 to 50 words in recipe paragraphs. Openings: "Our first wireless measurement technique is to turn a PC" [P10]; "Thus sniffers can be used to measure" [P9]; "Hence, the goal is an open source AP" [P15]; "Preliminary experiments revealed that the system ping" [P19]. Tools act as subjects ("the sniffer captures", "WRAPI+ periodically reports"). Construction is passive ("was developed", "was built"). Parentheses are frequent for asides and specs ("(De)authentication", "(every 500 ms, by default)").
- Templates:
  - "{Instrument} is provided with source code to maximize reuse and enable {purpose}."
  - "Hence, a {tool} cannot always be maintained under {condition} where {effect} can be encountered."
  - "Since {reason}, a customized {tool}, {name}, was built using {mechanism}."
- Quotes:
  - "Our first wireless measurement technique is to turn a PC into an IEEE 802.11 wireless sniffer" [P10]
  - "Hence, a constant ping rate cannot always be maintained under poor wireless conditions" [P19]
  - "a customized ping tool, UDP Ping, was built using application-layer UDP packets" [P20]

### Results or analysis (Section III, Case Studies)
- Moves in order:
  - Roadmap and setup: "This section presents three case studies"; the video stream, the volunteer walking away from the AP ([P24]-[P26]).
  - Case A reading: buffer, loss, frame rate and signal, one time point per paragraph ([P27]-[P31]).
  - Case A implication: "The use of these measurement tools suggest possible improvements" ([P32]).
  - Case B setup and reading: two hand-held games, the two phases, frame size and timing vs prior game traffic ([P33]-[P38]).
  - Case B interpretation: frames are small because acknowledgments dominate; implications for modeling ([P39]-[P40]).
  - Case C method and result: QFind steps, a kernel check, two runs, then defaults and an open question ([P41]-[P48]).
- Sentence shapes: observation sentences are short to medium (12 to 20 words); interpretation sentences are long and hedged. Openings: "Initially, the highest quality encoding layer" [P27]; "Near the 10 second mark, video frame playout begins" [P28]; "Note that the QFind and Kernel data sets" [P47]. Tense: past for the run ("was streamed", "were used"), present for figures ("shows", "provides"). Actors are the data and graphs ("the graph labeled"), with "these tools" as the authors. Parentheses give panel positions ("(4th from the bottom)") and units ("(in Kbps)").
- Templates:
  - "At approximately {time} seconds, there is a {adj} spike in {metric} reported by {tool}."
  - "This suggests that {mechanism} {verb}s {object} {location}."
  - "Note that the {A} and {B} data sets track each other very closely."
- Quotes:
  - "Consistent with results in [20], the client buffers from 2 seconds until about 18 seconds" [P27]
  - "One can conjecture that at 142 seconds, the streaming system mistakenly switches to the original 2.4 Mbps encoding rate" [P31]
  - "This illustrates the efficacy of QFind as a methodology to determine queue sizes" [P47]

### Discussion
absent. Each case ends with a one-sentence implication inside its last paragraph ([P32], [P40], [P48]).

### Limitations
absent. The nearest hedge is "are likely acknowledgments" [P39].

### Related work
absent as a section. Prior work is cited in the introduction ([P3]-[P5]) and inline in each tool subsection ([P8], [P20], [P34], [P40]).

### Conclusion and future work
- Moves in order:
  - Restatement: "This paper presents open-source software tools and techniques," with three numbered example results ([P49]).
  - Value claim: "These tools and techniques are useful for gathering real data" ([P49]).
  - Future capability: new 802.11 standards and ad hoc mode, as a single subject ([P50]).
- Sentence shapes: 4 sentences, present for claims, "will allow" for future capability.
- Templates:
  - "{Future item} will allow exploration of {technology}."
  - "{Technique} can expand the research scope of the tools and techniques presented here."
- Quotes:
  - "Future tool development such as incorporating new IEEE 802.11 standards" [P50]
  - "will allow exploration of state-of-the-art WLAN technology" [P50]

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure with its content: "Figures 5 and 6, show the queue size (in packets) computed by QFind" [P47].
  2. Point to a graph by quoted label and panel position: "the graph labeled “Frame Rate” (3rd from the top)" [P28].
  3. State the trend, then the time points: "As the volunteer moves the client laptop away from the AP, the wireless signal strength steadily degrades" [P28].
  4. Interpret with a hedge or a prior-work comparison: "This suggests that the high playout rate overflows a downstream buffer" [P27].
  5. Close with an implication that names the tool's use: "This illustrates the efficacy of QFind" [P47].
- Formats for statistics and numbers, each once:
  - Parenthetical average and std dev: "(104 Kbps average, 15.6 std dev)" [P36].
  - Percent with no space: "approximately 50% of all frames recorded" [P39].
  - Hyphen range with spaced unit: "40-50 ms" [P38].
  - Seconds in digits with the word: "from 2 seconds until about 18 seconds" [P27].
  - Small counts in words, in a table caption: "Rogue Agent had only 1 while Super Mario had 17" [Table III].
- Tense, person and hedging: past for the run, present for the figure reading. Before a number the paper sets context ("After approximately 10 seconds"); after it, a reading ("This yields numerous IP packet drops" [P31]). Hedges are "suggests", "conjecture", "possibly", "likely", "approximately". No "we".
- Number load: values live in prose, in time-series figures (Figs. 2 to 4), queue-size figures (Figs. 5, 6) and Tables I to III. A typical results sentence carries 2 to 3 numbers. Densest prose: "One can conjecture that at 142 seconds, the streaming system mistakenly switches to the original 2.4 Mbps encoding rate" [P31]. About 3 to 4 numbers per 100 words overall, higher in the case studies.

## C. Characteristic words
1. Moreover: "Moreover, this brief analysis demonstrates the value of being able to collect" [P32]
2. Thus: "Thus sniffers can be used to measure black-box devices" [P9]
3. Hence: "Hence, the goal is an open source AP that runs on a PC" [P15]
4. However: "However, accurate WLAN measurements have proven more elusive" [P4]
5. Since: "Since the play phase is normally significantly longer than the setup phase" [P37]
6. Note that: "Note that the QFind and Kernel data sets track each other very closely" [P47]
7. Consistent with: "Consistent with results in [20], the client buffers" [P27]
8. Despite: "Despite the importance of queue size to achievable throughput and delay" [P41]
9. Given: "Given the bursty nature of Internet traffic [15]" [P41]
10. Briefly: "Briefly, the steps include:" [P10]
11. Generally: "Generally, capturing aspects of WLAN performance requires more than" [P4]
12. Instead: "Instead, measurement tools and techniques that enable the researcher" [P4]
13. likely: "are likely acknowledgments and account for approximately 50%" [P39]
14. suggests: "This suggests that the high playout rate overflows" [P27]
15. one can conjecture: "One can conjecture that at 142 seconds" [P31]
16. approximately: "approximately 50% of all frames recorded" [P39]
17. in practice: "there is in practice little documentation on AP queue size settings" [P41]
18. notice: "Notice, however, that the wireless streaming system has reached a volatile state" [P31]
19. preliminary: "Preliminary experiments revealed that the system ping" [P19]
20. specifically: "Specifically, when there is a WLAN host with weak wireless connectivity" [P34]

## D. Against the reference profiles
- Paragraph, one-sentence paragraphs | matches advisor | several in II-A ([P10], [P11], [P19]), but many are numbered steps; low confidence.
- "we" per 1k | matches neither | about 2 uses in about 4,000 words: "the tools we developed" [P25]; far below both.
- "our" per 1k | matches neither | about 2 uses, below both: "Our first wireless measurement technique" [P10].
- Past and present tense shares | matches neither | mixed: past for construction ("was built" [P20]), present for framing ("This paper presents" [P6]).
- Related work tense | matches advisor | "Results from prior WLAN measurement studies [1], [12], [18], [22] indicate that" [P15] (present); "was conducted" [P3] (past); leans present.
- Own earlier work | matches advisor | third person with citations: "these tools consume only about 3%" [P8]; low confidence.
- Hedges per 1k | matches neither | about 12 to 15 in 4,000 words (about 3 to 4 per 1k), below both: "may", "likely", "possibly".
- "since" per 1k | matches neither | 2 uses ([P20], [P37]), about 0.5 per 1k, between the two.
- "while" per 1k | matches neither | a few uses ([P5], [P41]), about 1 per 1k, below both.
- Citation rate per 1k | matches neither | about 50 bracketed citations, well above 4.7 and 6.2: "[14], [21], [24]" [P3].
- Oxford comma share | matches neither | mixed: "channel number and current capacity" [P14] has none; "entire cities" [P3] follows a serial list with one.
- Spaced units ("25 ms") | matches student | "every 500 ms" [P18]; "2.4 Mbps" [P31]; spaced throughout.
- "ms" per 1k | matches advisor | about 1 per 1k ("500 ms" [P18], "200 ms" [P46]); "milliseconds" once ([P39]).
- Decimals per 1k | matches advisor | about 3 to 4 per 1k: "3.75 Mbps" [P27].
- Headline N | matches student | words for small counts: "Three hand-held Nintendo DSes were used" [P35].
- Person noun | matches student | "players responds to the game state" [P36]; "users" never appears.
- Descriptives | matches neither | "(104 Kbps average, 15.6 std dev)" [P36]; no M= or SD=.
- Effect sizes | matches advisor | none; all results are descriptive.
- Caption style | matches student | "Fig. 3. Bitrate comparison for two Nintendo hand-held games." (fragment, final period).
- Definition before use | matches student | inline in the method paragraph: "Let Dt be the total delay" [P42].
- Conclusion future work | matches neither | "Future tool development ... will allow exploration" [P50].
- Roadmap | matches student and advisor | one sentence, semicolon-joined: "Section II presents ...; Section III illustrates ..." [P7].
- Method sentence about the design | matches neither | passive, no "we": "Sniffing of the 802.11 traffic ... was performed" [P35].

## E. If a writer with the student's habits imitated this paper
1. Writing "we designed and executed a user study" for the case studies. The paper uses "This section presents" and passive "was performed" ([P24], [P35]).
2. Opening sentences with "Since ..." as the causal link. The paper uses "Thus", "Hence", "Moreover" ([P9], [P15], [P32]); "Since" appears twice.
3. Writing "users" for study participants. The paper says "volunteer" ([P26]) and "players" ([P36]).
4. Giving "M = 104 Kbps, SD = 15.6". The paper writes "(104 Kbps average, 15.6 std dev)" ([P36]).
5. Adding dz and Bonferroni tests. The paper reports only descriptives, with no tests or effect sizes.
6. Stacking hedges like "it seems that" or "may possibly". The paper uses single hedge words and one "One can conjecture" ([P31]).
7. Captions as noun phrases with no period, or multi-sentence captions. The paper's captions are fragments with a final period ([Fig. 3], [Fig. 5]).
8. Writing "Future work could ..." or "Our future work is to ...". The paper writes "Future tool development ... will allow exploration of ..." ([P50]).

## F. Register and word choice
- Academic vocabulary, formal word where a plainer one exists:
  - elusive ("hard"): "have proven more elusive than measurements" [P4]; facilitates ("helps"): "Having a host AP facilitates the ability" [P6]; befitting ("suited to"): "befitting the interactive nature of computer games" [P38]
  - efficacy ("effectiveness"): "This illustrates the efficacy of QFind" [P47]; intertwined ("linked"): "the intertwined effects between network layers" [P4]; ramifications ("effects"): "the ramifications of internal AP resource allocation decisions" [P16]
  - conjecture ("guess"): "One can conjecture that at 142 seconds" [P31]; adverse ("harmful"): "may have adverse affects on throughput" [P34]; utilizes ("uses"): "a second case study utilizes a wireless sniffer" [P24]
  - employs ("uses"): "The final case study employs a host AP" [P24]; instrumenting ("adding monitoring to"): "by instrumenting the Linux kernel in the host AP" [P46]; subsequently ("then"): "and subsequently a low-quality video frame rate" [P31]
  - volatile ("unstable"): "has reached a volatile state" [P31]; inferred ("estimated"): "the means by which network performance is inferred" [P20]; adequately ("properly"): "To adequately plan WLAN network infrastructures" [P34]
- Nominal style (verbatim):
  - "measurement customization" [P18]; "traffic characterization" [P33]; "internal AP resource allocation decisions" [P16]; "exploration of state-of-the-art WLAN technology" [P50]
  - "possible improvements to the streaming system" [P32]; "the implications of installation choices" [P3]; "wireless layer performance measurements" [Fig. 2 caption]; "few wireless frame retransmissions" [Table III caption]
- Plain spots:
  - "Many of the frames are quite small, around 100 bytes" [P39]
  - "Note that the QFind and Kernel data sets track each other very closely." [P47]
  - "The volunteer was initially standing very close to a wireless AP." [P26]
- Verbs: (a) what the study does: presents, developed, built, applied, used. (b) what data show: indicate, suggests, illustrates, demonstrates, track.
  - presents: "This paper presents useful tools and techniques for measuring IEEE 802.11 WLANs" [P6]
  - built: "was built using application-layer UDP packets" [P20]
  - suggests: "This suggests that the high playout rate overflows a downstream buffer" [P27]
  - illustrates: "This illustrates the efficacy of QFind as a methodology" [P47]
- One-sentence fingerprint:
  1. "This paper presents useful tools and techniques for measuring IEEE 802.11 WLANs in real-world environments." [P6]
  2. "Thus sniffers can be used to measure black-box devices such as hand-held game consoles" [P9]
  3. "WRAPI+ is provided with source code to maximize reuse and enable measurement customization." [P18]
  4. "Moreover, this brief analysis demonstrates the value of being able to collect wireless measurements concurrently at multiple layers of the protocol stack." [P32]
  5. "Note that the QFind and Kernel data sets track each other very closely." [P47]
