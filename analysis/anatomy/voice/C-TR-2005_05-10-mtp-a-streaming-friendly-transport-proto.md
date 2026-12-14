# Voice: MTP: A Streaming-Friendly Transport Protocol (C-TR-2005_05-10-mtp-a-streaming-friendly-transport-proto)
claypool_lab | 2005 | Technical Report WPI-CS-TR-05-10
Counts are rough, read by hand from the extracted text (about 340 body sentences, about 8k words). [P#] is the file's paragraph numbering. Figure-discussion paragraphs sit in the captions block (P89–P117).

## A. Section by section

### Abstract (8 sentences, one paragraph) [P1]
- Moves: problem (UDP blocked by firewalls and unresponsive; TCP's API and in-order delivery hurt media) → gap (TCP-Friendly protocols lack deployment) → proposal ("this paper proposes the Multimedia Transport Protocol (MTP)") → feature claims → simulation result.
- Shapes: 6 of 8 open with the subject; present for the paper's claims, present perfect for prior work ("have faced"); MTP is the active subject ("MTP gracefully disables"); sentences 30–50 words with 2–3 clauses joined by "because", "since", "while".
- Templates: "{Technique} is problematic due to {reason} and because of {second reason}." | "To enhance {area} support for {domain}, this paper proposes the {Name} ({ABBR})." | "Through a simulation study that includes {build} and {validation}, this paper shows that {result}." (P1)
- Quotes: "Streaming over TCP is also troublesome because media scaling is difficult" [P1] | "this paper shows that MTP offers streaming performance comparable to that provided by UDP" [P1] | "MTP is simple to implement, has the proven stability of TCP" [P1]

### Introduction (12 paragraphs, about 40 sentences; holds the related work) [P2–P13]
- Moves: opener refuting a "myth" with one cited measurement [P2] → cited finding ("Merwe, Sen and Kalmanek [1] report that video on demand") → problem 1: firewalls and NAT block UDP, unresponsive UDP congests [P3] → problem 2: media scaling poorly done, cited [2], [3] → related TCP-Friendly protocols and their two shortcomings [P4] → TCP streaming problems as a numbered list "1) ... 2) ... 3)" [P5] → ECN and sender-buffer delay [P6] → contribution sentence "This paper presents Multimedia Transport Protocol (MTP)" [P7] → API modes [P8] → numbered advantages, DCCP, claim of value [P9] → Linux dropped, NS used [P10–P11] → results preview [P12] → roadmap [P13].
- Shapes: about 1 in 4 sentences opens with a connective ("However,", "Thus", "Since", "Nevertheless,"); cited work in present ("report", "analyzes", "proposes"); the dropped plan in passive ("this approach was dropped"); 25–50 words per sentence.
- Templates: "{Cited authors} [{n}] report that {finding}." | "{Technique} is problematic due to {reason}, and {reason} remains an open issue." | "While {alternative} can {benefit}, the {limit} alone does not resolve {problem}." (P5–P6, adapted)
- Quotes: "Recent research has proposed TCP-Friendly streaming transport protocols" [P4] | "Nevertheless, TCP streaming remains problematic due to following reasons" [P5] | "does avoid TCP packet losses that cause media frame reception jitter" [P6]

### II. Multimedia Transport Protocol (design; subsections A–D) [P14–P29]
- Moves: definition and claim [P14] → mechanism: retransmission replaced by a new packet, window inflated then deflated [P15] → receiver side and replacement bit [P16] → implementation note [P17] → A duplicate ACKs (identical to TCP, then the difference) [P18–P19] → B timeout recovery, long walk-through citing Figure 3 [P20–P24] → C TCP-friendliness: concern raised, rebutted with "In practice" and "Moreover" [P25] → D API and drop-front queueing [P26–P29].
- Shapes: long sentences (35–60 words); subjects are mechanisms ("the MTP sender"); present for behavior, passive for design choices ("is set to", "is left", "is marked"); connectives "However, unlike TCP", "Yet, unlike TCP which restarts", "In general".
- Templates: "{System} performs {mechanism} as does {base}, yet offers {feature}." | "{Mechanism} is marked in the {header} by the {sender} to distinguish it from {other}." | "In general, {A} and {B} timings are identical for {case}." (P14, P16, P24)
- Quotes: "Multimedia Transport Protocol (MTP) is a TCP modification that disables retransmissions" [P14] | "We implemented MTP in NS by extending the built-in TCP Reno code." [P17] | "Evaluation of such a combination is left as future work." [P28]

### III. Goddard streaming client and server (design) [P30–P35]
- Moves: introduce the tool ("We design and implement in NS a streaming system ... called Goddard") [P30] → basis in observed commercial behavior, cited → own contribution in one sentence → configuration levels [P31] → handshake and packet-pair step in one long sentence [P32] → buffering and playout states, defaults with a citation [P33] → upscale rule and its observed range [P34] → closing "Thus, Goddard simulates a realistic streaming video application" [P35].
- Shapes: "the Goddard server" and "Gplayer" as subjects; present for behavior, passive for defaults ("is set to 0.05 according to [3]"); 30–50 words per sentence.
- Templates: "We design and implement in {simulator} a {system} ({parts}) called {Name}." | "The default value for {parameter} is set to {value} according to [{n}]." | "{System} is designed based on the behaviors of {reference} as observed in {source} [{n}]." (P30, P33)
- Quotes: "To the best of our knowledge, Goddard is the first and only realistic streaming system available in NS." [P30] | "Our contribution of Goddard to the research community" [P30] | "The default for upscale interval is set to 60 seconds" [P34]

### IV. Evaluation of MTP (setup, methodology) [P36–P40]
- Moves: purpose and two configurations (limited local link; congested backbone) [P36] → topology and link parameters, one dense paragraph of numerals with units [P37] → background traffic and a tie to a cited measurement [P38] → server and client configuration [P39] → metrics list and jitter definition [P40].
- Shapes: passive and present for setup ("are set to", "uses"); "we" absent from P37–P39; P37 carries about 15 numeric values.
- Templates: "The simulations use an extended {topology} topology that adds {element} for each {unit}." | "{Metric} is measured in terms of {list of measures}." | "When there are lost {unit}s, {metric} is computed by {formula}." (P37, P40)
- Quotes: "The simulations use an extended dumbbell network topology that adds an intermediate node" [P37] | "All the links use drop-tail queues." [P37] | "The streaming performance is measured in terms of average sustained scale level, frame rate" [P40]

### IV.A. Limited local bandwidth (results) [P41–P47]
- Moves: experiment purpose and typical DSL capacity [P41] → why backbone load stays low, arithmetic in a parenthesis [P41] → repetition statement [P41] → mechanism per sentence, then outcome per stream [P42–P44] → per-stream results with figure cross-references [P45–P46] → summary "This section showed that" [P47].
- Shapes: present for figure content, past for specific simulation events ("experiences", "causes"); hedges "about", "almost exactly", "scarcely".
- Templates: "This experiment shows the {scale adaptation} of the {system} streams over {A}, {B} and {C}." | "{Event} causes {effect}, which {consequence}." | "{Mechanism} can be avoided by using {fix}, which is supported by most {products} [{n}]." (P41–P44)
- Quotes: "We run the simulation 7 times with different random seeds to avoid biases in any one measurement." [P41] | "The MTP stream scales down the media bitrate like the TCP stream" [P44] | "MTP immediately delivers received packets to the application" [P44]

### IV.B. Backbone link congestion (results) [P48–P54]
- Moves: load description with counts ("with 300 Web sessions ... and 24 FTP flows") [P48] → repetition [P48] → fair-share computation and scale-level verdict [P49] → UDP result and its TCP-unfriendliness, interpreted [P50] → MTP as a synthesis of TCP and UDP [P51] → jitter CDF with a derived buffering claim [P52] → per-stream summary [P53–P54].
- Shapes: stream name opens the sentence ("The UDP streams are extremely TCP-unfriendly"); figure references open about a third of sentences; interpretive sentences open "This means that", "This illustrates", "these results suggest".
- Templates: "{Stream} finishes {task} with {quality}; however, it {streams} {quantity}, since {reason}." | "This means that {player} can play {percent} of the received {unit} after {delay}." | "The {A} streams {verb} {quantity}, while the {B} streams {verb} {quantity}." (P50, P52, P53)
- Quotes: "The MTP stream shown in Figure 15 inherits the good characteristics of both the TCP and UDP streams." [P51] | "UDP finishes streaming and playout of the media with no delay." [P50] | "The MTP streams quickly adapt their media scale bitrate to the TCP-Friendly rate" [P54]

### V. Summary (conclusion and future work) [P55–P58]
- Moves: restatement "This paper presents the design and evaluation of Multimedia Transport Protocol (MTP)" [P55] → position statement [P55] → recap of mechanisms and Goddard [P56] → results recap with "Our simulation results show that" [P57] → future work in two sentences: "Future work includes ..." then "Other future work is to ..." [P58].
- Shapes: results restated in present; "Our simulation results show" is the only first-person plural claim in the section; future work in present ("includes", "is to").
- Templates: "This paper presents the design and evaluation of {system} ({ABBR})." | "Future work includes {task} and {task}." | "Other future work is to {implement} and {evaluate} {system} under {platform}." (P55, P58)
- Quotes: "Future work includes enhancing the MTP API to provide useful network information" [P58] | "Other future work is to implement and evaluate MTP under Linux" [P58] | "MTP dramatically reduces media frame reception jitter" [P57]

### Related work, discussion, limitations (no separate headings)
- Related work: inside the introduction [P2–P6, P9], present tense for others' work. Discussion: interpretive sentences close each results paragraph [P42, P52, P117]. Limitations: stated in passing in results, e.g. "This huge TCP sender queue size is due to the unrealistic NS TCP implementation" [P112].

## B. Results reporting
- How a figure is brought in and read: (1) name and describe what it plots, e.g. "Figure 9 shows the media scaling dynamics of the TCP, UDP and MTP streams from one of the simulations" [P101]; (2) state the result, e.g. "Figure 11 shows that the UDP streams stay at level 4" [P106]; (3) compare, "Comparing the MTP and UDP streams, the UDP jitter is lower than that of MTP" [P117]; (4) interpret with "This confirms that" or "This illustrates how" [P50, P117]; (5) read panels, "Figure 14 (top) shows that all the TCP streams incur one or two re-buffering events, while the UDP and MTP streams have none" [P46].
- Formats (each once): symbolic mean and SD "(µ = 52 ms, θ = 11 ms)" [P44]; parameter equals "pf = 0.014" [Fig. 2 caption]; decimal percent "the average packet loss rate is 0.44%" [P52]; "about" plus integer percent "about 85% of the times" [P106]; ratio range "about 6 to 9 times the throughput" [P54]; spelled small counts "one or two re-buffering events" [P46]; numeral repeat "We run the simulation 7 times" [P41]; multiplier "two times the playout interval (67 ms)" [P52].
- Tense, person, hedging: present for figure content ("shows", "confirms"); past for simulation events; "we" almost absent from results; hedges "about", "approximately", "almost exactly". Before a number the text defines the measure ("computed as the number of played frames divided by the play durations") [P46]; after, a reading ("This means that").
- Number load: values live mostly in figures (CDFs, time-series panels) and setup prose, not in tables; a typical results sentence carries 1–3 numbers. Most number-dense prose: "The maximum expected traffic rate is 8.75 Mbps (7×0.75 Mbps + 3 Mbps of Web and acknowledgments traffic)." [P41] (four numbers in 17 words).

## C. Characteristic words
1. "Thus," — "Thus, Goddard simulates a realistic streaming video application" [P35]
2. "However," — "However, Merwe, Sen and Kalmanek [1] report that" [P2]
3. "In addition," — "In addition, the Goddard server has an option for setting the maximum fragment size" [P31]
4. "Nevertheless," — "Nevertheless, TCP streaming remains problematic" [P5]
5. "Moreover," — "Moreover, newer versions of TCP have option to use selective acknowledgment" [P25]
6. "Namely," — "Namely, MTP does not offer guaranteed or in-order packet delivery." [P14]
7. "Yet," — "Yet, unlike TCP which restarts the transmission from one below the highest" [P21]
8. "Lastly," — "Lastly, Figure 14 shows the re-buffering event count" [P46]
9. "illustrates" — "This illustrates how a UDP stream can be TCP-unfriendly during congestion" [P50]
10. "confirms" — "Figure 12 confirms that that the frame reception jitter" [Fig. 12 paragraph]
11. "verifies" — "verifies the TCP-Friendliness of MTP flows" [Fig. 5 paragraph]
12. "scarcely" — "scarcely affect the performance of the stream" [P44]
13. "dramatically" — "MTP dramatically reduces media frame reception jitter" [P57]
14. "significantly" — "can significantly degrade stream quality when the streaming system is downscaling" [P6]
15. "gracefully" — "MTP gracefully disables TCP retransmissions" [P1]
16. "inherits" — "MTP video streams inherit the good characteristics" [P57]
17. "unfriendly" (compound) — "The UDP streams are extremely TCP-unfriendly" [P54]
18. "approximately" — "approximately equal to the bandwidth-delay product" [P37]
19. "to the best of our knowledge" — "To the best of our knowledge, Goddard is the first" [P30]
20. "realistic" — "the first and only realistic streaming system available in NS" [P30]
Also: "In practice," [P25]; "In general," [P24]; "Although exaggerated," [P112]; "a valuable contribution" [P9].

## D. Against the reference profiles
- we per 1k | matches neither | about 5 uses in the whole body (P10, P17, P30, P64), under 1 per 1k.
- our per 1k | matches neither | "Our contribution", "Our simulation results show" [P30, P57]; under 1 per 1k.
- Past-tense verb share | matches advisor | results and setup in present ("shows", "achieve"); past only for events and "was dropped" [P10]. Rough.
- Present-tense verb share | matches advisor | "Figure 9 shows", "Figure 11 shows", "Figure 16 shows" dominate.
- Related work tense | matches advisor | "Merwe, Sen and Kalmanek [1] report that" [P2]; "recent research analyzes cases" [P5].
- Hedges per 1k | matches neither | about 4 per 1k by a loose count of may/can/often/typically.
- Subordinator-initial sentences | matches advisor | about 4–5% of sentences, e.g. "Since high-quality media frames can block" [P6].
- Transition-initial sentences | matches advisor | about 7%, "However,", "Thus,", "In addition," [P2, P17, P31]; leans above 4.4%.
- since per 1k | matches advisor | about 1.2 per 1k, e.g. "since the Goddard streams are configured to support" [P41].
- while per 1k | matches neither | about 1 per 1k, e.g. "while preserving the transmission timings" [P14].
- Citation rate per 1k | matches advisor | about 6 per 1k, e.g. "[2], [3]" [P30].
- Oxford comma share | matches neither | mixed: "TCP, UDP and MTP" with no serial comma [P47] but a serial comma in "TCP-Friendly rate adaptation time, and frame reception jitter" [P40].
- Spaced units per 1k | matches student | about 7 per 1k, e.g. "set to 70 ms giving 140 ms" [P37].
- ms per 1k / milliseconds per 1k | matches student | "ms" dominant, "milliseconds" never used, e.g. "(67 ms)" [P52].
- Decimals per 1k | matches neither | about 2 per 1k, e.g. "0.005" [P50].
- Headline N | matches neither | "seven media scale levels" [P39] spelled, "7 times" [P41] numeral; no headline participant count.
- Person noun | matches advisor | rare; "for the home user" [P36]; no "players".
- Descriptives | matches neither | symbolic "(µ = 52 ms, θ = 11 ms)" [P44]; no M/SD.
- Effect sizes | matches advisor | none reported.
- Caption style | matches advisor | short noun phrases, no final period: "Sample Media Scale Levels" [Fig. 6], "Network Topology" [Fig. 8]; the clause captions of Figs. 2–4 are the exception.
- Definition before use | matches neither | defined inline: "Multimedia Transport Protocol (MTP)" [P1].
- Conclusion future work | matches advisor | "Other future work is to implement and evaluate MTP under Linux" [P58].
- Roadmap | matches student and advisor | one sentence, semicolon-joined: "Section II presents the design of MTP;" [P13].
- Method sentence about the design | matches advisor | "We design and implement in NS a streaming system" [P30].
- Nominalizations per 1k | matches advisor | dense, e.g. "congestion avoidance mechanism" [P9]; rough level near 49 per 1k.
- Numbers per 100 words | matches student | rough, about 4–6 per 100 in P36–P41; above both profile values there.
- Not scored (no clear evidence): mean sentence length, short-sentence share, paragraph length, one-sentence paragraphs, word length, own earlier work.

## E. If a writer with the student's habits imitated this paper
1. Writes "we designed and executed a user study" or first-person narration; the paper writes "We design and implement in NS a streaming system" [P30] and uses passive for setup ("is left as future work").
2. Writes "Future work could ..."; the paper writes "Other future work is to implement and evaluate MTP under Linux" [P58] after "Future work includes ...".
3. Uses past tense for cited work ("found", "showed"); the paper uses present: "Merwe, Sen and Kalmanek [1] report that" [P2].
4. Leans on "while" for contrast (student about 2.65 per 1k); the paper uses "However," "In addition," "Thus," and "Yet," and "while" about once per 1k.
5. Adds serial commas to every list ("TCP, UDP, and MTP"); the paper writes "TCP, UDP and MTP" [P47] with no serial comma.
6. Writes "milliseconds", "(M = 52, SD = 11)", or dz effect sizes; the paper writes "ms" only and symbolic "(µ = 52 ms, θ = 11 ms)" with no test statistics [P44].
7. Writes full-sentence captions ending with a period; the paper uses short title-case noun phrases, e.g. "Aggregate Throughput of 25 TCP and 25 MTP Flows" (Fig. 5).
8. Defines acronyms in a separate sentence before the figure; the paper defines them inline, e.g. "Explicit Congestion Notification (ECN)" [P6], and says "This paper" rather than "our".

## F. Register and word choice
- Academic vocabulary (plainer word in brackets):
  1. "limit the penetration of streaming traffic" [P3] (use)
  2. "the unresponsiveness of UDP streams" [P3] (lack of response)
  3. "scarcely affect the performance of the stream" [P44] (hardly)
  4. "the MTP sender temporally inflates its transmission window" [P15] (temporarily)
  5. "inflates the transmission window size" [P18] (increases)
  6. "This illustrates how a UDP stream can be TCP-unfriendly" [P50] (shows)
  7. "verifies the TCP-Friendliness of MTP flows" [Fig. 5 paragraph] (confirms)
  8. "MTP dramatically reduces media frame reception jitter" [P57] (greatly)
  9. "approximately equal to the bandwidth-delay product" [P37] (about)
  10. "transmission characteristics are equivalent" [Fig. 2 paragraph] (the same)
  11. "the subsequent discussion describes the behavior" [P17] (next)
  12. "an average utilization of about 2.5 to 3 Mbps" [P38] (use)
  13. "heuristically relaxed by one scale level" [P34] (loosened)
  14. "inherits the good characteristics of both" [P51] (has)
  15. "Namely, MTP does not offer guaranteed" [P14] (that is)
- Nominal style (verbatim): "congestion avoidance mechanism" [P9]; "media scale adaptation" [P41]; "packet reception window" [P16]; "delay-aware sender buffer queue management" [P1]; "the TCP-Friendliness of MTP" [P25]; "the MTP frame reception jitter" [P52]; "streaming performance" [P40]; "retransmission-replacement packet" [P15].
- Plain spots: "If the media buffer runs out of frames, Gplayer stops media playout" [P33]; "The UDP streams are extremely TCP-unfriendly" [P54]; "The MTP streams also require more time for initial buffering" [P45].
- Verbs. (a) Study or authors: presents, implements, uses, simulates, designs, sets, runs, extends, compares, evaluates. Quotes: "This paper presents the design and evaluation" [P55]; "Goddard simulates a realistic streaming video application" [P35]. (b) Data: shows, confirms, illustrates, verifies, reveals, suggests, achieve. Quotes: "Figure 16 shows that the TCP stream has the highest frame reception jitter" [P117]; "This illustrates how a UDP stream can be TCP-unfriendly" [P50].
- Fingerprint (verbatim, 25 words or fewer):
  1. "Streaming over UDP is undesirable when firewalls block UDP to limit the penetration of streaming traffic." [P3]
  2. "MTP has the proven stability of TCP since it has the exact congestion avoidance mechanism of TCP" [P9]
  3. "The MTP stream shown in Figure 15 inherits the good characteristics of both the TCP and UDP streams." [P51]
  4. "The small number of packet losses (or frame losses) during MTP bandwidth probing scarcely affect the performance of the stream" [P44]
  5. "This means that Gplayer can play 95% of the received video frames after a buffering delay of only 67 ms" [P52]
