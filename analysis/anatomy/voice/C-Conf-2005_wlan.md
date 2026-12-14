# Voice: Application, Network and Link Layer Measurements of Streaming Video over a Wireless Campus Network (C-Conf-2005_wlan)
claypool_lab | 2005 | Proceedings of the 6th Passive and Active Network Measurement Conference (PAM)

Counts below are rough (read by hand from the extracted text, body only; footnotes, table cells and caption list excluded).

## A. Section by section

### Abstract [P1]
- Moves in order:
  - Context: wireless LAN growth raises demand for high-bitrate video. Quote: "The growth of wireless LANs has brought the expectation for high-bitrate streaming video to wireless PCs." [P1]
  - Gap: how to adapt video to degrading channels is unknown. Quote: "However, it remains unknown how to best adapt video to wireless channel characteristics as they degrade." [P1]
  - Scope: experiments streaming commercial video across three layers. Quote: "This paper presents results from experiments that stream commercial video over a wireless campus network" [P1]
  - Findings: a numbered list of four comparative findings packed into one sentence.
- Sentence shapes: 4 sentences. Openers: "The growth of wireless", "However, it remains unknown", "This paper presents results", "Some of the key findings include". Present tense for claims. Actor is "This paper" or the network itself, never "we". The findings sentence is very long (about 190 words) with inline "1) ... ; 2) ..." numbering.
- Templates:
  - "The growth of {technology} has brought the expectation for {demand} to {users}."
  - "However, it remains unknown how to best {adapt} {content} to {condition}."
  - "This paper presents results from experiments that {stream} {content} over {network}."
  - "Some of the key findings include: 1) {finding}; 2) {finding}; 3) {finding}."
- Quotes: "Wireless LANs make it difficult for streaming video to gracefully degrade as network performance decreases" [P1]; "Some of the key findings include" [P1].

### Introduction [P2-P6] (no heading in extraction)
- Moves in order:
  - P2 trend: cheaper access points and faster links increase wireless networks, so users expect streaming. Quote: "The promise of up to 54 Mbps capacity from a wireless AP means that users now expect" [P2]
  - P3 gap: little work joins link-layer measures with application choices, plus practitioner value. Quote: "there has been little effort to integrate measures of wireless link layer performance with streaming media application layer choices." [P3]
  - P4 prior work and open question. Quote: "Previous work [8] has shown that streaming products such as RealNetworks and Windows Streaming Media make important decisions" [P4] (shortened); then "However, it remains unclear which wireless channel characteristics" [P4].
  - P5 aim and method: "A primary goal of this investigation is to correlate wireless link layer behavior and network layer performance with streaming media application layer performance." [P5]
  - P6 four numbered hypotheses inline ("1. ... 2. ... 3. ... 4. ..."), each with a one-line reason and a citation.
- Sentence shapes: P2 opens with a noun subject ("The combination of the decrease"); P3 uses a concessive opener ("Although much is already known"); P4 uses "Previous work [8] has shown" (present perfect, cited). Tense: present for field facts and claims, present perfect for prior work. Active for the authors' own method, passive for tools ("Application layer measurement tools [6] were combined"). The actor is "this investigation" or "this active measurement study", never "we". Sentences run 20-35 words; P6 sentences carry embedded lists.
- Templates:
  - "Although much is already known about {topic}, there has been little effort to {integrate} {gap}."
  - "Previous work [{cite}] has shown that {system} make {decision} based on {estimates}."
  - "However, it remains unclear which {factors} are the most useful for {goal}."
  - "A primary goal of this investigation is to {verb} {X} with {Y}."
  - "{Hypothesis} {rationale}. {Prior support} [{cite}] suggests {claim}."
- Quotes: "Such knowledge can facilitate the redesign of streaming media systems" [P3]; "this active measurement study considers four hypothesis:" [P5] (the typo "hypothesis" is verbatim).

### Related work
- Absent as a section. Prior work appears inline in present tense: "Past work [8] indicates", "recent work [4, 5, 11] suggests TCP and TCP-like protocols can be at least as effective" [P6], "Previous experience with Windows Streaming Media UDP streams [6, 8] suggests" [P36].
- Citation density is moderate (about 7-8 per 1k words, rough), concentrated in P4, P6, P12, P36 and P41.

### Methodology (Sections 2 and 3.1, P7-P23)
- Moves in order:
  - P7 roadmap for tools: "This section discusses the tools employed in this study." Then a pointer to Table 1.
  - P12 application-layer tool with lab credibility: "the WPI Wireless Multimedia Streaming Lab has experience measuring video client and server performance [4, 6, 8, 12]."
  - P13 network-layer tool, built because a standard tool failed. Quote: "Preliminary experiments revealed that because the standard ICMP ping provided by Windows XP waits" [P13]
  - P14 link-layer library and OS monitor, listed by what each collects.
  - P15 overhead check: "baseline measurements indicated these tools consume only about 3% of the processor time." Then "the assumption is the measurement tools do not significantly effect the performance of the streaming downloads" [P15].
  - P16 topology and hardware in one long paragraph, with a footnote for vendor URLs.
  - P18 clips and their properties, with a parenthetical number: "Coast Guard is a high-motion video clip (5.4% skipped macro blocks)" [P18].
  - P19 conditions: single versus multiple encoding levels, each streamed over TCP and UDP.
  - P20 procedure: the sequence of downloads, a factorial breakdown in parentheses, then ping interval and packet size with a justification.
  - P21 variability control: dates, repetitions, locations. Quote: "To reduce the variability in the network conditions, all the experiments were conducted during the Winter Break" [P21]
  - P22 location selection and an admitted difficulty: "It turned out to be difficult to make a clear distinction between bad and fair locations" [P22]
  - P23 exclusion and final N: "Thus, 350 video instances (see Table 2) are included in the analysis of the results." [P23]
- Sentence shapes: setup of the server and client in past ("were streamed", "was built"), but the general procedure in present ("video clips are streamed" [P16]). Passive for own tools; "This investigation conducts" as the active subject. Openers: "At the application layer,", "For network layer performance measures", "At the wireless data link layer,", "Although the above four tools", "Two distinct video clips". Sentences are long (25-40 words), with parentheses carrying clip IDs and factorial breakdowns.
- Templates:
  - "{Tool} was used to measure {metric} along the {path}."
  - "Preliminary experiments revealed that because {standard tool} {limitation}, a customized {tool} was built to {provide}."
  - "Although the above {n} tools were deployed concurrently on the {client}, baseline measurements indicated {overhead}."
  - "To reduce the variability in the {conditions}, all the experiments were conducted during {period}."
  - "Thus, {n} {items} ({breakdown}) are included in the analysis of the results."
- Quotes: "Thus, a customized ping tool using application-layer UDP packets was built to provide constant ping rates" [P13]; "Each experiment was repeated five times at three distinct locations" [P21] (note: words, not digits, for small counts).

### Results and analysis (Sections 3.2 to 3.4, P26-P39)
- Moves in order:
  - P26 null result for the clip factor: "This suggests that the differences in motion between the low-motion Paris video and the high-motion Coast Guard video did not impact performance" [P26]; then the consequence "Thus, all subsequent analysis combines the data".
  - P27 classification: "To provide a clearer picture of streaming video behavior, the experiments were classified by the average signal strength" [P27]; three regions as a semicolon list with dBm thresholds.
  - P29 figure introduction for the CDF, with the share of points per region. Quote: "Figure 3 shows a cumulative distribution function (CDF) of the average signal strengths gathered" [P29]
  - P31 Good-location result: "These figures indicate that when the client is at a Good location, the number of encoded levels has little effect" [P31], followed by a causal reason ("Since a Good wireless connection can generally support both the single level and the highest level").
  - P32 Bad-location result, contrastive "However, at Bad locations", medians in spelled-out units.
  - P34 TCP versus UDP at Good, then Bad, with medians in parentheses. Quote: "However, Figure 6 demonstrates that at Bad wireless locations" [P34]
  - P35 mechanism with a cited number from [3] and a figure-based share. Quote: "Under Bad wireless conditions, nearly 1/3 of the time the network loss rate is about 15%." [P35]
  - P36 mechanism conjecture about queues: "the conjecture is that the downstream wireless AP queues are large" [P36].
  - P37 normalized measure defined inline (one = encoded duration, 2 = twice as long). Quote: "while a 2 implies the clip took twice as long to play as the encoded duration" [P37]
  - P39 acceptability threshold and a proportion. Quote: "to consider a stream duration extended by more than 10% to be unacceptable to users" [P39]
- Sentence shapes: "However, at Bad locations", "Figure 6 demonstrates that", "These figures indicate that", "Similarly, in Figure 7", "Moreover, the TCP streams", "TCP video streams may be able to", "In the presence of loss,". Present for results and interpretation; past only for procedure. Figure as subject ("Figure 8 graphs the CDF"). Medium-long sentences (20-35 words), often with a second clause after a comma.
- Templates:
  - "These figures indicate that when {condition}, {factor} has little effect on {metric}."
  - "However, at {bad} locations, {factor A} provides better {metric} than {factor B}."
  - "{Figure} demonstrates that at {condition}, {group} have a higher median {metric} ({value} {unit}) than {alt} ({value} {unit})."
  - "{Figure} graphs the CDF of {metric} for {groups}."
  - "Using this criteria, approximately {x}% of the {group} streams in {Figure} are unacceptable."
- Quotes: "More than 2/3 of the time, the multiple level clip has a higher frame rate than the single level clip" [P32]; "Using this criteria, approximately 40% of the TCP Bad streams in Figure 11 are unacceptable." [P39]

### Challenges of streaming over wireless (Section 4, P40-P45; functions as discussion)
- Moves in order:
  - P41 mechanism: "it is likely that a client will indicate an optimistically high average capacity" near the "cliff"; then a figure walk-through of a scatter plot, with "Points below the diagonal represent runs where" [P41].
  - P42 definition by apposition: "A conservative measure of effective capacity is the TCP-Friendly rate, namely, the data rate does not exceed" [P42]; the equation is cited to [9].
  - P43 computation in passive voice: "Equation (1) is used to compute the TCP-Friendly rate (T)" [P43], with packet sizes and loss rates inline.
  - P44 reading of two figures: "This is depicted in Figure 14 and Figure 15 which show scatter-plots" [P44]; then the modest benefit.
  - P45 one-sentence implication: "This data suggests a need for more effective techniques to estimate the effective capacity" [P45].
- Sentence shapes: present for claims; "is used", "was" for method. "Past work [8] indicates" anchors the mechanism. Sentences 15-30 words.
- Templates:
  - "A conservative measure of {X} is the {Y}, namely, the {definition}."
  - "This is depicted in {Figure A} and {Figure B} which show {result}."
  - "This data suggests a need for more effective techniques to {goal}."
- Quotes: "Videos encoded with multiple levels provide modest performance improvement" [P44]

### Discussion
- Absent as a labelled section. Interpretive discussion sits in Section 4 (above) and in the conjectures of P35-P36 and P48.

### Limitations
- Absent as a labelled section. Limitations appear as plain statements inside the conclusion: "Unfortunately, our tool set was unable to capture error bursts across layers." [P50]; and as stated assumptions in P15 and P26.

### Conclusions and future work (P46-P51)
- Moves in order:
  - P47 restatement of the support for the main claim: "This investigation reinforces the notion that IEEE 802.11 wireless networks can support streaming of high-quality video to wireless clients at high signal strength reception locations." (Quote shortened to 12 words: "This investigation reinforces the notion that IEEE 802.11 wireless networks can support" [P47])
  - P47 contrast, opened by "However, these experiments produce a noticeable cliff".
  - P48 TCP versus UDP recap with numbers, then "Unfortunately, this higher TCP frame rate comes at a price".
  - P49 implication, then "may require new techniques".
  - P50 limitation, then future work: "Ongoing research is to measure the media scaling reaction of media players" [P50]
  - P51 closing future work: "investigations with customized measurement tools for these two application suites are also possible future work." [P51]
- Sentence shapes: findings in present with past for test-based comparisons ("did not significantly impact performance"). Actor is "this investigation", "these experiments", "our tool set".
- Templates:
  - "This investigation reinforces the notion that {technology} can support {application} at {condition}."
  - "Unfortunately, our tool set was unable to {capture} {phenomenon}."
  - "{Phenomenon} remains an important item for future research."
  - "Ongoing research is to {measure} {object} during {event}."

## B. Results reporting
- How a figure is brought in and read (step by step):
  1. The figure is the grammatical subject with a plain verb: "Figure 3 shows a cumulative distribution function (CDF) of the average signal strengths gathered" [P29].
  2. The reader is told what the curves or points mean: "Points below the diagonal represent runs where the average encoding rate chosen for streaming is below the average capacity" [P41].
  3. The claim for the first condition comes next, usually with "at Good ... locations" and "little effect": "These figures show that at Good wireless locations, the choice of TCP or UDP has little effect" [P34].
  4. The contrasting condition follows with values in parentheses: "Figure 6 demonstrates that at Bad wireless locations, streams received by TCP streaming clients have a higher median frame rate (24 fps)" [P34].
  5. A mechanism or conjecture closes the paragraph, often with a citation or "may": "TCP video streams may be able to achieve better application frame rates under Bad conditions" [P35].
- Every distinct format used for statistics and numbers:
  - Median with spelled-out unit: "a median frame rate of 22 frames per second compared to a median of 11 frames per second" [P32].
  - Parenthetical abbreviated unit: "(24 fps)" and "(15 fps)" [P34].
  - Fraction in running text: "approximately 1/3 of all wireless layer frames need to be retransmitted" [P35].
  - Percent with no space: "approximately 40%" [P39]; "5.4% skipped macro blocks" [P18].
  - Threshold in dBm with spacing varying: "less than -75 dBm" [P27] but "-75dBm" [P47].
  - Range: "between -75 and -70 dBm" [P27].
  - Multiplier: "approximately double the median application frame rate" [P47] and "twice as long" [P37].
  - Normalized value: "a normalized duration of one" with "a 2 implies" [P37].
  - Caption-only: "root mean square value of the deviation" with "0.49 Mbps and 1.47 Mbps" [Fig. 2 caption].
  - Counts: "Ten data sets were removed from the 360 video streaming runs" [P23].
  - Statistics: no p-values and no effect sizes; one test is named only in words: "produced no statistically significant differences" [P26]; one footnote mentions a gnuplot fit (stdfit). No means with SD.
- Tense, person and hedging in results: present for results ("demonstrates", "indicate"), past for procedure and exclusions ("were removed", "were classified"). No "we". Hedges wrap numbers: "approximately", "about", "nearly", "more than", "it is likely that", "the conjecture is that". Before a number: a frame or hedge ("Under Bad conditions, approximately 1/3..."). After a number: an evaluative judgment ("are unacceptable", "were intolerable", "is critical").
- Number load: values sit mostly in prose, with a few in captions (Fig. 2 carries RMS values and a dBm range) and in Table 1 and Table 2 (not read). Figures 4-15 give CDFs without value labels, so the prose must carry the medians. A typical results sentence carries 1-2 numbers.
- Most number-dense prose sentence [P32]: "the multiple level clip has a median frame rate of 22 frames per second compared to a median of 11 frames per second for the single level clip" (about 22 words, 2 numbers plus a fraction in the same paragraph).

## C. Characteristic words (20)
1. "However," - "However, at Bad locations, multiple level encoding provides better streaming performance" [P32]
2. "Moreover," - "Moreover, the TCP streams have a higher frame rate about 2/3 of the time." [P34]
3. "Thus," - "Thus, all subsequent analysis combines the data obtained for both clips" [P26]
4. "Unfortunately," - "Unfortunately, our tool set was unable to capture error bursts across layers." [P50]
5. "Clearly," - "Clearly, wireless networking transmission performance is dependent on current network conditions." [P21]
6. "Finally," - "Finally, two other commercial applications, Real Media and QuickTime, are also major contributors" [P51]
7. "demonstrates" - "Figure 6 demonstrates that at Bad wireless locations" [P34]
8. "indicate" - "These figures indicate that when the client is at a Good location" [P31]
9. "depicted" - "This is depicted in Figure 14 and Figure 15" [P44]
10. "graphs" - "Figure 8 graphs the CDF of wireless layer retry fraction" [P35] (figure as subject)
11. "conjecture" - "the conjecture is that the downstream wireless AP queues are large" [P36]
12. "likely" - "it is likely that a client will indicate an optimistically high average capacity" [P41]
13. "approximately" - "approximately 40% of the TCP Bad streams in Figure 11 are unacceptable" [P39]
14. "nearly" - "Under Bad wireless conditions, nearly 1/3 of the time" [P35]
15. "namely," - "the TCP-Friendly rate, namely, the data rate does not exceed" [P42]
16. "Since" (causal) - "Since a Good wireless connection can generally support both the single level" [P31]
17. "Under such" - "Under such good conditions, nearly all video clips in this study played out at high frame rates." [P47]
18. "the assumption is" - "the assumption is the measurement tools do not significantly effect" [P15]
19. "This investigation" - "This investigation conducts a series of experiments where video clips are streamed" [P16]
20. "a clearer picture" - "To provide a clearer picture of streaming video behavior" [P27]

## D. Against the reference profiles
Rough counts; sample sizes are small, so treat these as direction, not measurement.
- Mean sentence length | matches advisor | roughly 22 words; long multi-clause sentences in P6, P16, P19-P20 (rough)
- Short sentences (share) | matches student | rare short sentences, about 1 in 8 body sentences under 12 words; "Severe loss causes TCP timeouts that delay video playout further." [P37] (rough)
- Paragraph | matches advisor | body paragraphs of 3-6 sentences and roughly 80-130 words (rough)
- One-sentence paragraphs | matches neither | almost none in the body; "This data suggests a need for more effective techniques to estimate the effective capacity" [P45] is one of the few (rough, well under 20%)
- "we" per 1k | matches neither | zero uses in the body; the authors are never "we" (only "this investigation", "this active measurement study")
- "our" per 1k | matches neither | one use: "our tool set" [P50] (well below both profiles)
- Past-tense verb share | matches student | methods and procedure are past ("was built", "were streamed") while results are present (rough)
- Present-tense verb share | matches advisor | results and claims are present: "Figure 6 demonstrates" [P34] (rough)
- Related work tense | matches advisor | present for the literature: "Past work [8] indicates", "recent work [4, 5, 11] suggests" [P6]
- Own earlier work | matches student | passive and institutional: "An internally developed measurement tool, called Media Tracker [6]" [P12]
- Hedges per 1k | matches student | roughly 8 per 1k: "approximately", "about", "likely", "conjecture", "probably" [P36]
- Subordinator-initial sentences | matches advisor | rough 5%: "Although much is already known" [P3]; "While UDP streams also experienced extensions" [P48]
- Transition-initial sentences | matches neither | above both profiles (rough 12%): "However,", "Moreover,", "Thus,", "Finally,", "Unfortunately,"
- "since" per 1k | matches advisor | about 1 per 1k: "Since a Good wireless connection" [P31]
- "while" per 1k | matches neither | about 1 per 1k, below both: "While each video was streamed" [P20]
- Citation rate per 1k | matches advisor | roughly 7-8 per 1k: "[4, 5, 11]" [P6]
- Oxford comma share | matches neither | mixed: with it, "homes, corporate enterprise networks, and academic campus networks" [P2]; without it, "application, network and wireless link layers" [P1]
- Spaced units ("25 ms") per 1k | matches advisor | roughly 4-5 per 1k: "2.5 Mbps" [P19], "10 second" [P13], "24 fps" [P34]
- "ms" per 1k / "milliseconds" per 1k | matches neither | "ms" never; "milliseconds" once: "The UDP ping requests were 200 milliseconds apart" [P20]
- Decimals per 1k | matches neither | few decimals, below both: "5.4%" and "41.2%" [P18]; "0.49 Mbps" in the Fig. 2 caption
- Headline N | matches student | spelled-out opener: "Ten data sets were removed" [P23]; no participant headline
- Person noun | matches advisor | "users" and "clients": "unacceptable to users" [P39]; "wireless clients" [P2]
- Descriptives | matches neither | medians and percentages only, no M or SD: "a median frame rate of 22 frames per second" [P32]
- Effect sizes | matches advisor | none reported; significance named only in words [P26]
- Caption style | matches advisor | noun phrase with no final period: "Average Wireless Signal Strength versus Average Throughput" (Fig. 2 caption; 7-16 words, longer than the advisor range)
- Definition before use | matches student | inline inside the figure paragraph: "a cumulative distribution function (CDF)" [P29]
- Conclusion future work | matches neither | "Ongoing research is to measure" [P50]; "investigations ... are also possible future work" [P51]; no "Future work could" and no "Our future work is to"
- Roadmap | matches neither | one plain sentence, no semicolon-joined list: "This section discusses the tools employed in this study." [P7]
- Method sentence about the design | matches advisor | "This investigation conducts a series of experiments where video clips are streamed" [P16]
- Nominalizations per 1k | matches advisor | dense, rough 45-50 per 1k: "the variability in the network conditions" [P21]
- Numbers per 100 words | matches student | rough 3-4 per 100 words: "Thus, 350 video instances" [P23]

## E. If a writer with the student's habits imitated this paper
1. Would write "we designed" and "we found" throughout. This paper never uses "we"; it uses "this investigation conducts" and "this active measurement study considers" as the subject.
2. Would use "our" for the authors' work as a habit. This paper uses "our" once ("our tool set" [P50]) and otherwise names the object ("the tool set", "this investigation").
3. Would write past-tense results ("Figure 6 showed"). This paper uses present for results ("Figure 6 demonstrates" [P34]) and past only for procedure and exclusions ("Ten data sets were removed" [P23]).
4. Would state results with bare numbers and no hedge. This paper wraps numbers in "approximately", "about", "nearly", "likely" and "the conjecture is that" [P35-P36].
5. Would write "25 ms" and "ms" everywhere. This paper spells "200 milliseconds" once and uses "2.5 Mbps" and "24 fps" in the parenthetical style.
6. Would add an Oxford comma in every list. This paper drops it in "application, network and wireless link layers" [P1] and "packets lost and packets recovered" [P12], but keeps it in "homes, corporate enterprise networks, and academic campus networks" [P2].
7. Would write "good" and "bad" in lower case. This paper capitalizes its region labels as names ("Good", "Bad", "Edge") in P27-P39 but drops to lower case in the conclusion ("bad wireless environments" [P47]).
8. Would report M and SD plus a Bonferroni-corrected dz for every comparison. This paper reports medians, percentages and CDFs, names significance only in words [P26], and reports no effect sizes.

## F. Register and word choice
- Academic vocabulary (15, with plainer alternatives):
  1. "characterize" (for describe): "Seeking to characterize the impact of wireless network conditions" [P5]
  2. "concurrently" (for at the same time): "deployed concurrently on the wireless streaming client" [P15]
  3. "degrade" (for get worse): "as they degrade" [P1]
  4. "conjecture" (for guess): "the conjecture is that the downstream wireless AP queues are large" [P36]
  5. "conservative" (for cautious): "A conservative measure of effective capacity" [P42]
  6. "namely" (for that is): "namely, the data rate does not exceed" [P42]
  7. "alleviates" (for eases): "partially alleviates this problem" [P49]
  8. "optimistically" (for overly): "an optimistically high average capacity" [P41]
  9. "reinforces the notion" (for supports the idea): "This investigation reinforces the notion that" [P47]
  10. "facilitate" (for help): "Such knowledge can facilitate the redesign" [P3]
  11. "reaction" (for response): "the media scaling reaction of media players" [P50]
  12. "unplayable" (for not playable): "30% of application frames being unplayable" [P35]
  13. "intolerable" (for unacceptable): "only 25% of the UDP durations were intolerable" [P48]
  14. "in the presence of loss" (for with loss): "In the presence of loss, the TCP stream may take longer" [P37]
  15. "investigation" (for study): "A primary goal of this investigation is to correlate" [P5]
- Nominal style (8, verbatim):
  1. "the variability in the network conditions" [P21]
  2. "a clear distinction between bad and fair locations" [P22]
  3. "processor utilization" [P14]
  4. "transmission conditions" [P6]
  5. "modest performance improvement" [P44]
  6. "due to retransmissions" [P37]
  7. "the media scaling reaction" [P50]
  8. "high signal strength reception locations" [P47]
- Plain spots (3): "It turned out to be difficult to make a clear distinction between bad and fair locations" [P22]; "Unfortunately, our tool set was unable to capture error bursts across layers." [P50]; "This data suggests a need for more effective techniques" [P45] (short, direct, almost conversational next to the nominal sentences around it).
- Verbs for (a) what the study or authors do (10): conducts [P16], considers [P5], combined [P5], classified [P27], removed [P23], collected [P14], built [P13], used [P13], computed [P43], streamed [P16].
  Quote for the four most typical: "This investigation conducts a series of experiments" [P16]; "the experiments were classified by the average signal strength" [P27]; "Ten data sets were removed" [P23]; "Equation (1) is used to compute the TCP-Friendly rate" [P43].
- Verbs for (b) what the data show (10): demonstrates [P34], indicate [P31], illustrates [P37], depicts [P29], graphs [P35], shows [P29], suggests [P26], represent [P41], reinforces [P47], revealed [P13].
  Quote for the four most typical: "Figure 6 demonstrates that at Bad wireless locations" [P34]; "These figures indicate that when the client is at a Good location" [P31]; "Figure 11 illustrates this behavior" [P37]; "This is depicted in Figure 14" [P44].
- One-sentence fingerprint (verbatim, each 25 words or fewer):
  1. "These figures indicate that when the client is at a Good location, the number of encoded levels has little effect" [P31]
  2. "Clearly, wireless networking transmission performance is dependent on current network conditions." [P21]
  3. "the conjecture is that the downstream wireless AP queues are large." [P36]
  4. "Unfortunately, our tool set was unable to capture error bursts across layers." [P50]
  5. "A conservative measure of effective capacity is the TCP-Friendly rate, namely, the data rate does not exceed" [P42]
