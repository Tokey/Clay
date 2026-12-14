# Voice: Repair of Streaming Multimedia with Adaptive Forward Error Correction (C-Conf-2001_adaptive-fec)
claypool_lab | 2001 | Proceedings of SPIE Multimedia Systems and Applications (part of ITCOM)
Extract note: only the abstract, the 2.1 and 2.2 headings and the captions carry labels. P2 to P18 and P27 to P30 sit under the wrong or no heading, so the section map follows the text. Counts are rough.

## A. Section by section

### Abstract (P1, one paragraph)
- Problem: TCP is ill-suited to multimedia timing, so UDP is used, and UDP loses data. Gap: FEC is non-adaptive or adapts without watching burst loss. Proposal: "We propose a Forward Error Correction protocol that explicitly adapts the redundancy to the measured network burst loss rates." Claim: results in one clause, no numbers.
- Sentence shapes: 6 sentences, present tense. Openers: "Internet multimedia applications have timing" (topic first); "Since UDP does not guarantee data arrival" (causal subordinator); "Network data loss can be ameliorated by" (passive). Sentences run 20 to 30 words.
- Templates: "Since {mechanism} does not {guarantee}, {flows} often have {high problem}." / "We propose a {method} that explicitly adapts {parameter} to the {measured quantity}."
- Quotes: "Since UDP does not guarantee data arrival, UDP flows often have high data loss rates." [P1]; "Through evaluation under a variety of network conditions, we find our adaptive FEC approach achieves minimal endto-end delay" [P1]

### Introduction (P2 to P5, unheaded)
- Moves: background (text traffic needs guaranteed delivery, so TCP; UDP suits DNS and TFTP) [P2]; multimedia difference (a late packet equals a loss, "jitter" named in the same sentence) [P3]; TCP vs UDP trade-off, loss "often as high as 40%" [P4]; FEC defined, media-independent vs media-specific [P5].
- Sentence shapes: P2 opens with a noun phrase ("The increasing power and connectivity of today's computers"), then short declaratives ("Text-based applications have some characteristics and requirements in common."). Active for the authors' claims, passive for facts. Mean about 20 words, a few 6 to 9 word sentences.
- Templates: "{Applications} have {requirement} that are often not met by {protocol}." / "{Unlike traditional applications}, {class} can tolerate some {loss}."
- Quotes: "In many cases, a late data packet in a multimedia application contributes nothing to the playback and is equivalent to a loss." [P3]; "While small gaps may not significantly impair media quality, too much data loss can result in unacceptable media quality." [P4]

### Related work (inside P6 to P9 and P28, unheaded)
- Moves: media-independent FEC with its shortcoming [P6]; media-specific FEC with its mechanism [P7]; USF called "one approach", then criticized in one sentence [P9].
- Tense: present for existing systems; present perfect for the one finding ("other research has shown that audio can be repaired") [P8]. No past-tense "found" or "showed".
- Templates: "{Method} is used with many {applications} because {reason}." / "{Method} does not take into account {missing factor}, leaving it vulnerable to {problem}."
- Quotes: "The USF algorithm does not take into account the amount of delay added by the FEC" [P9]; "Media-specific FEC is used with many audio applications because the audio format has various quality levels" [P8]

### Methodology or system design (P10 to P18, unheaded)
- Moves: roadmap as one numbered sentence with four steps [P10]; simulator choice and why it suits ("plug-ins", OTCL) [P11]; packet layout and byte counts, Figure 2 pointer [P12]; repair_depth explained [P16]; code structure (FEC_class, FEC_Send_Timer) [P17 to P18].
- Sentence shapes: "We develop and evaluate" and "NS is an event driven simulator" open the tool sentences. Layout and code are past or present. Long, list-heavy sentences with inline numbers.
- Templates: "We apply the following methodology: {1) step}; {2) step}; {3) step}; {4) step}." / "We develop and evaluate our new protocol using the {tool} developed at {place}."
- Quotes: "The only real overhead in this system is the extra 160 bytes of repair information in each packet" [P12]; "Our protocol is designed to incorporate some basic features of the media dependant FEC." [P12]

### Experimental setup (2.1, P19 to P20)
- Moves: control loss by changing the number of TCP flows [P19]; topology and link specs (dumbbell, a 10-packet queue); run length and warm-up discard, "similar to other work" [P19]; metrics defined (raw loss, perceived loss) [P20].
- Sentence shapes: purpose clause opener, then we + past ("To evaluate our protocol, we devised a test environment"). Past passive for runs ("were run", "were discarded"). Parentheses define metrics ("(the raw loss)").
- Templates: "To evaluate {goal}, we devised {setup} where we could control {variable} by controlling {knob}." / "This configuration causes {effect} at {node} in order to evaluate {goal}."
- Quotes: "To evaluate our protocol, we devised a test environment where we could control the loss in the network" [P19]; "Similar to other work10, experimental runs are for 120 seconds each" [P19]

### Results (2.2, P21 to P26)
- Moves: raw loss with Figure 4 and the range 13 to 32 percent [P21]; positive finding, then the limit [P21]; fixed-depth table, each column defined in the paragraph [P22]; reading the optimum with two worked examples [P23]; bridge to adaptation [P24, P25]; adaptive scenario, loss 13% to 33% [P26].
- Sentence shapes: present for what figures and tables show, past for the runs. "We first examine" and "We next present" as signposts. Subject is the figure, the table or the protocol.
- Templates: "We first examine the {quantity} as {variable} increases." / "From the data in Figure {n}, it is clear that there is an optimal {parameter} where {metric} is at a minimum."
- Quotes: "We first examine the raw network loss (before repair) as the number of flows increases." [P21]; "For example, for 35 flows the best repair depth is 4 while for 50 flows the best repair depth is 6." [P23]

### Discussion and limitations
- No labeled discussion; interpretation sits in results prose (P21, P23) and captions.
- Limitation inline, causal: "If a network has a very high loss, the protocol may not be able to repair the packets" [P21]

### Conclusion and future work (P27 to P30)
- Moves: restated motivation [P27]; problem and gap [P28]; "In this paper, we present" the result, then a three-item numbered contribution list [P29]; future work with one open problem, one algorithm extension, one combination idea [P30].
- Sentence shapes: short and flat in future work; hedged with "can be", "may prove", "should also consider".
- Templates: "There are many areas for possible future work." / "{Analysis of problem} can be an interesting area of future research."
- Quotes: "In this paper, we present a FEC protocol that dynamically adjusts to the current burst loss conditions." [P29]; "Analysis on how much jitter FEC introduces to the display and how to solve this problem can be an interesting area of future research." [P30]

### Figure captions
- Static figures (1 to 4, 10): short noun-phrase fragments with final period. Loss-pattern figures (7 to 9): full sentences giving the pattern, then the recommended repair depth. Figures 6 and 11: long interpretive captions.
- Quote: "A repair depth of 3 would repair most of the data, except a few burst spikes, and achieve a low average delay." (Figure 7)

## B. Results reporting
- Step by step: caption names the content; body cites it ("Figure N shows", "From the data in Figure N"); the number or range comes in prose, not a table; a reading claim ("it is clear that", "the best ... is") with the value; a limit or recommendation closes the paragraph. Example: "Figure 4 shows the percentage of lost packets seen at the receiver with no FEC repair." [P21]; "Figure 10 shows the network loss rates over time for this new simulation" [P26]
- Formats (each once): "13% to 32%" (P20); "13 to 32 percent" (P21); "Loss %" table header (P22); "12,600 bytes per second" (P12); "10-flow experimental run" (caption); "5ms delay" (unit glued, P19); "a repair depth of 5" (P22).
- No inferential statistics: no means, SDs, tests, effect sizes or intervals; single-run sweeps reported as ranges.
- Tense and hedging: present for what the figure shows and for interpretation; past for runs. "we" or "our" for authors, "the protocol" as actor. Hedges "may not", "perhaps", "would ... except". Before a number, the setup; after it, the consequence.
- Number load: values in prose and captions, one table described column by column. Typical results sentence carries 1 or 2 numbers. Densest prose: "The header takes up 24 bytes, the audio payload takes 320 bytes, and the repair information takes up 160 bytes." [P12], about 6 numbers in 21 words, in the system section.

## C. Characteristic words (non-topic, ranked)
1. "Unfortunately" ("Unfortunately, today's FEC implementations do not adapt" [P28])
2. "Although" ("Although these numbers are high for most network conditions" [P21])
3. "Similar to other work" [P19]
4. "For example," ("For example, for 35 flows the best repair depth is 4" [P23])
5. "Thus," ("Thus, when network burst rates are high" [P25])
6. "Instead," ("Instead, many streaming multimedia applications use UDP" [P27])
7. "Unlike" ("Unlike the previous experiments that had a fixed number of flows" [P26])
8. "Since" (3 uses: [P1], [P19], [P27])
9. "in order to" ("in order to evaluate the effectiveness of the FEC-based protocol" [P19])
10. "such as" ("such as telnet, ftp, and http" [P2])
11. "clear that" ("it is clear that there is an optimal repair depth" [P23])
12. "In this paper," ("In this paper, we present a FEC protocol" [P29])
13. "explicitly" ("explicitly adapts the redundancy" [P1])
14. "dynamically" ("dynamically adjusts to the current burst loss conditions" [P29])
15. "typically" ("typically unsuitable for multimedia applications" [P4])
16. "nearly completely" ("able to nearly completely repair data" [P21])
17. "perhaps" (caption: "but perhaps part of a following burst")
18. "Notice that" (caption: "Notice that as the repair depth is increased above 5")
19. "as great as" (caption: "amounts as great as 5 packets in a row")
20. "as well" ("the techniques here should work for video as well" [P12]); "Based on" ("Based on preliminary testing" [P20])

## D. Against the reference profiles (rough; about 2.5k words)
- Mean sentence length | neither (about 20 to 22 words) | sampled sentences 15 to 28 words
- Short sentences (share) | matches student | "With UDP, potentially all data sent can be lost." [P4]; roughly 10 to 15 percent
- Paragraph | neither | about 60 to 110 words, 3 to 4 sentences
- One-sentence paragraphs | neither | none in the extract
- "we" per 1k words | neither (above both, about 4 to 5) | "we devised", "we first examine", "we present"
- "our" per 1k words | matches student (above both, about 9 to 11) | "Our approach is to develop a new protocol"
- Past-tense verb share | neither (between the two) | "were run at depth 5 in this table"
- Present-tense verb share | matches advisor | "Figure 4 shows", "Table 1 presents the data"
- Related work tense | matches advisor | "Media-specific FEC is used with many audio applications"
- Own earlier work | matches advisor | "as in our previous work12" [P30]
- Hedges per 1k | matches advisor (about 10 to 13) | "may not be able to repair the packets" [P21]
- Subordinator-initial sentences | matches advisor (about 5 percent) | "Since UDP does not guarantee data arrival" [P1]
- Transition-initial sentences | matches advisor (about 4 to 5 percent) | "Thus, when network burst rates are high" [P25]
- "since" per 1k | matches advisor (about 1.2 per 1k) | "Since most traffic on the Internet consists of TCP data flows" [P19]
- "while" per 1k | neither (about 2.4 per 1k) | "While small gaps may not significantly impair media quality" [P4]
- Citation rate per 1k | matches student (about 5 per 1k, 12 superscripts) | "other research has shown that audio can be repaired" [P8]
- Oxford comma share | matches student (5 of 5 serial lists) | "delay, jitter, and data loss" [P4]
- Spaced units ("25 ms") per 1k | matches student (about 8 to 10, heavy in P12, P19) | "The header takes up 24 bytes" [P12]; "120 seconds each" [P19]
- "ms" per 1k / "milliseconds" per 1k | neither (one "5ms", zero "milliseconds") | "a 5ms delay" [P19]
- Decimals per 1k | neither (no decimal data values) | none
- Headline N | no evidence (simulation, no participants) | none
- Person noun | neither (no human participant nouns) | "so that the user does not notice" [P3]
- Descriptives | no evidence (ranges only) | "range from 13 to 32 percent" [P21]
- Effect sizes | matches advisor (none) | none
- Caption style | matches student (noun-phrase fragments with final period) | "Figure 4 Percentage of Loss Before Repair." (caption list)
- Definition before use | matches student (column definitions in the table paragraph) | "“Loss %” is the unrepaired network loss percentage." [P22]
- Conclusion future work | matches neither | "There are many areas for possible future work." [P30]
- Roadmap | matches both (one semicolon-joined sentence) | "1) design and implement ...; 2) evaluate ..." [P10]
- Method sentence about the design | matches advisor | "We develop and evaluate our new protocol using the NS network simulator" [P11]
- Nominalizations per 1k | matches advisor (about 45 to 55) | "the effectiveness of the FEC-based protocol" [P19]
- Numbers per 100 words | matches student (about 3.5 to 4) | "a 6Mbps, 20ms delay link" [P19]

## E. If a writer with the student's habits imitated this paper
1. Would write "we designed and executed a user study". This paper: "We develop and evaluate our new protocol using the NS network simulator" [P11], "we devised a test environment" [P19].
2. Would use past tense for other work ("found", "showed"). This paper keeps other work in present, with "has shown" once [P8, P9].
3. Would space every unit and spell out "milliseconds". This paper glues "5ms" [P19], spaces bytes and seconds in P12 and P19, and mixes "13% to 32%" (P20) with "13 to 32 percent" (P21).
4. Would report figure-by-figure means and SDs. This paper gives ranges, single runs and worked examples, with no tests [P23].
5. Would open with "However," or "Moreover," in connective-heavy paragraphs. This paper opens with "Thus," "Instead," "Unfortunately," "Although," and subordinators [P1, P25, P27, P28].
6. Would write a separate Limitations heading with a flat list. This paper states the one limit inline with "because" [P21].
7. Would write "Future work could ..." or "Our future work is to ...". This paper writes "There are many areas for possible future work." [P30].
8. Would write every caption as a full sentence or a "Figure N: ..." label. This paper mixes a fragment with final period and full sentences for the loss-pattern figures [captions].

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists): ameliorated ("Network data loss can be ameliorated by the use of" [P1]; reduced); facilitate ("to facilitate conversion into and out of the FEC algorithm" [P17]; ease); encapsulated ("are encapsulated into the class" [P17]; wrapped); detrimental ("as detrimental to perceived quality as is data loss" [P30]; harmful); impair ("may not significantly impair media quality" [P4]; hurt); predominantly ("predominantly in the form of text-based Web traffic" [P2]; mostly); devised ("we devised a test environment" [P19]; built); preliminary ("Based on preliminary testing" [P20]; early); consists of ("most traffic on the Internet consists of TCP data flows" [P19]; is made of); de facto ("the de facto Internet transport protocol" [P1]; standard); in order to ("in order to evaluate the effectiveness" [P19]; to); the primary of which ("the primary of which is the added end-to-end delay" [P6]; the main one); unstability ("any unstability caused by startup" [P19]; instability); dynamically ("dynamically adjusts to the current burst loss conditions" [P29]; automatically); fueled ("have fueled the growth in Internet traffic" [P2]; driven).
- Nominal style (verbatim): "the burstiness of the current network" [P10]; "the effectiveness of FEC depends upon the network burst loss rates" [P1]; "Evaluation under network conditions with a variety of loss rates" [P29]; "This configuration causes congestion and loss at the N1 router" [P19]; "during the network transmission" [P7]; "without using retransmissions" [P28]; "today's FEC implementations do not adapt" [P28]; "our adaptation is done by changing the distance in units of packets" [P25].
- Plain spots: "The only real overhead in this system is" [P12]; "Notice that as the repair depth is increased above 5, the lines start to curve upward" (Figure 6 caption); "so that the user does not notice" [P3].
- Verbs, (a) what the authors do: develop, evaluate, present, propose, devise, run, examine, apply, adapt, monitor. (b) what the data show: show, present, demonstrate, achieve, range from, increase, decrease. Typical quotes: "We first examine the raw network loss (before repair)" [P21]; "We propose a Forward Error Correction protocol" [P1]; "Figure 4 shows the percentage of lost packets seen at the receiver" [P21]; "Table 1 presents the data." [P22].
- One-sentence fingerprint:
  1. "Since UDP does not guarantee data arrival, UDP flows often have high data loss rates." [P1]
  2. "With UDP, potentially all data sent can be lost." [P4]
  3. "The only real overhead in this system is the extra 160 bytes of repair information in each packet" [P12]
  4. "Thus, when network burst rates are high, our protocol increases the repair depth to better repair lost data" [P25]
  5. "There are many areas for possible future work." [P30]
