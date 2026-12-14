# Voice: Playout Buffer and Rate Optimization for Streaming over IEEE 802.11 Wireless Networks (C-Jour-2009_buffer)
claypool_lab | 2009 | ACM Transactions on Multimedia Computing, Communications, and Applications (TOMCCAP)

Counts are rough, made by eye from the extracted text (about 85 to 90 prose sentences, about 7,000 words). Paragraph numbers are [P#].

## A. Section by section

### Abstract
- absent. No abstract in the extracted text; the opening block (P1–P5, headed "Front") does that work.

### Introduction (headed "Front", P1–P5)
- P1 problem framing: wired-designed tools "can perform poorly over wireless networks" (no citation).
- P2 prior rate-selection failure: loss and RTT signals mislead; cited work shows the limit.
- P3 buffer gap: fixed or jitter-only buffers "adapt infrequently"; cites 1996 and 2004 sources.
- P4 contribution: names the algorithm and its two parts (WBest estimate, Markov model).
- P5 evaluation summary with numbers, then a roadmap sentence.
- Sentence shapes: openers "However," (P1, P2), "Similarly," (P3), "For example," (P2), "This article presents" (P4), "The evaluation shows" (P5). Present tense. Actor is the mechanism or "this article"; "we" is absent. Sentences are long (about 25 to 35 words) with three- to five-item lists; parentheses carry acronyms.
- Templates:
  - "{Technique} is developed for {network} and can perform poorly over {new network}."
  - "This article presents the {Name} ({ABBR}) algorithm to {verb} {metric} in {setting}."
- Quotes:
  - "This mismatch in design leads to significant degradation in the effectiveness of rate selection and playout buffer techniques." [P1]
  - "Analysis indicates that BROS can reduce buffer underflow probability by nearly 100%" [P5]

### Related work (P6–P16; sections 2.1, 2.1.1 to 2.1.3, 2.2)
- P6 scope sentence: "This section reviews related work in the areas of rate selection and playout buffer optimization".
- P7–P11 rate selection by approach (transport, cross-layer, bandwidth estimation), each with a "However," objection; P9 positions the work: "In general, our work can complement transport protocol enhancements".
- P13–P16 buffer optimization: strategy list, Poisson-arrival critique, one prior model criticized in one sentence.
- Sentence shapes: about 8 of 30 open with the cited author ("Kazantzidis and Gerla [2003] propose", "Stockhammer et al. [2004] provide"); others open with "However,", "Therefore,", "Moreover,". Present tense for what prior work does ("propose", "adjusts", "provide", "show"); past only in a year-as-point clause. Actor is the cited author or the approach.
- Templates:
  - "{Author} [{Year}] {verb} a {approach} that {mechanism} based on {signal}."
  - "However, {approach} are difficult to deploy because they require {cost}."
- Quotes:
  - "using a TCP-friendly rate control provides only “trial-and-error” scaling" [P9]
  - "However, they provide an example specific to wide-area wireless networks only and solely validate their findings through simulation." [P16]

### Model (headed "MODEL", P17–P38; sections 3.1 to 3.3)
- P17 prior tool: "Our previous research developed a low-cost technique", then the WBest output; "the intent is to provide a quick snapshot of the network".
- P18 deferral: "This enhancement is left as future work."
- P19–P31 definitions, the state names defined in one short sentence before the math; the Poisson critique with a concrete example ("if the available bandwidth is less than the streaming rate"); assumptions ordinal-numbered ("First," "Second,") each with a "because" clause and a citation; "Therefore, ... becomes" introduces each closed form; MTBBU defined as a metric before use.
- P32–P38 validation and interpretation, each paragraph built on one figure.
- Sentence shapes: short "Therefore," and "Thus," sentences open each derived result. Past only for testbed setup ("was provided by WBest"). "We" appears for assumptions ("we can model"); elsewhere the actor is "the model". Numbers are symbolic (N, R, μ) and decimal (0.5).
- Templates:
  - "Therefore, {result} becomes where {symbol} = {expression}."
  - "This {choice} encourages a conservative estimate for selecting {quantity}."
- Quotes:
  - "the Mean Time Between Buffer Underflows (MTBBU) can be used as a measure of performance" [P29]
  - "For a modest buffer size (i.e., 5 seconds), a small decrease in the streaming rate selected results in a greatly increased MTBBU." [P37]

### Method and system (BROS P39–P51; EmuS and setup P52–P71)
- P39–P41 motivation: servers use "a seemingly arbitrary initial period", which sets up the trade-off; a roadmap sentence for the algorithm.
- P42–P51 algorithm walkthrough by line number, then the CDF approximation validated over 30 runs and four setups with an error table.
- P52–P54 testbed device by device, with hardware specs; P56 system: "To evaluate BROS, we developed an emulated streaming client-server system".
- P57–P58 parameter choice justified ("In light of this, for all experiments"; "The premise is that ...").
- P59–P62 design: four cases, session count, baselines, jitter-buffer derivation.
- P63–P71 metric choice: critique of PSNR, VQM, SSIM; a numbered list of five metrics; a trade-off paragraph admitting no single metric exists.
- Sentence shapes: passive for procedure ("is implemented and evaluated", "are run 30 times in sequence"). Actors: "we" (about 4 times here), "the client", "the server", "BROS". Dense parentheses.
- Templates:
  - "{Test sets} are executed to evaluate {system} running on {platform} in different {setups}."
  - "{Metric} ({n}): the {quantity} {event} before {endpoint}."
- Quotes:
  - "Four test cases are executed to evaluate BROS running on EmuS in different wireless network setups." [P59]
  - "Hence, delay is dominated by the playout buffer on the client." [P66]

### Results (headed "EVALUATION" and "RESULTS", P72–P80; captions and prose around P127–P130)
- P72 data scale: session counts, total hours, metric list with a citation. P73 buffer size result with a "because" explanation. P74 summary and reading key ("lower is better").
- P75–P77 one paragraph per baseline: what it does and why it fails. P78 pointer to tables with a one-line verdict; P79 rate selection; P80 quantified summary, one long sentence per baseline.
- Sentence shapes: open with the system name ("BROS significantly reduces", "BROS has a total buffer delay"), with "The jitter buffer sessions always have", or "Comparing BROS with" for baselines. Present tense. No "we". P80 is number-heavy.
- Templates:
  - "{System} {verb} the {metric} by {X}% and {Y}%, respectively."
  - "This demonstrates that {system} preserves {property} while {benefit}."
- Quotes:
  - "BROS effectively reduces the average buffer underflow fraction by 99% and 100%" [P80]
  - "As a quick visual summary, lower is better for all metrics depicted" [P74]

### Discussion
- absent as a section. Interpretation sits inside P35, P37, P57 (the 0.485 knee) and P73.

### Limitations
- absent as a section. Caveats are in-line: "wireless uncertainties such as bursty loss and black outs result in a small MTBBU" [P35].

### Conclusion (headed "CONCLUSION", P81–P85)
- P81 restatement of the algorithm and core contribution (the model); scope ("a wireless testbed that facilitated evaluation"); hand-off "The following conclusions can be drawn."
- P82–P84 numbered conclusions "(1)", "(2)", "(3)", each a full argument sentence; P85 one-sentence summary. Present tense; actors are "BROS" and "existing buffer models"; no "we".
- Quote: "This makes it easy to improve the bandwidth estimation techniques independently of the BROS algorithm." [P84]

### Future work (headed "FUTURE WORK", P86–P88)
- P86 limitation as motivation ("Strong interference or mobility may still impact the available bandwidth"), then a cited caution; a specific idea ("One possible area of future work would be to use the streaming multimedia data").
- P87 second area with an example; P88 limitation and fix ("Currently, BROS suggests not to stream when WBest reports no available bandwidth").
- Sentence shapes: "would" and "could" dominate; "may" for uncertain cases; "can" for proposals. Actor is "BROS" or "the streaming data".
- Quote: "This enhancement is left as future work." [P18]

## B. Results reporting

- How a figure or table is brought in and read:
  1. The reference comes first with the figure number: "As seen in Figure 6, the measured results fit well with our buffer model" [P35]; "Figure 14 depicts the rate selection results for the four test cases" (caption block).
  2. The main finding is a claim; the anomaly follows with a reason: "This is because in the streaming client-server system implemented" [P35].
  3. A relative comparison steers the reader: "the higher the streaming rate, the larger the buffer needed" [P36]; the paragraph closes on a design conclusion ("BROS selects the next lower encoding rate, 3.6Mbps, because the variance").
- Formats for statistics and numbers (each quoted once):
  - Paired percent reduction: "by 99% and 100%" [P80]; range of reduction: "by 55% to 83%" [P80].
  - Three-decimal fractions in tables: "0.82 1.06 2.06 2.06" (Table VI).
  - Digit count with a hyphenated unit: "120 two-minute video sessions" [P72].
  - Scientific notation: "π0 = 1×10−16" [P57]; spaced spec: "P4 3.0 GHz CPUs" [P53]; unspaced "6.4Mbps" in Table II.
- Tense, person, hedging: present for what results show; past for run-level events and setup; no "we". Hedges sit around numbers ("nearly 100%", "about 97%", "slightly"); the claim after the number is firm.
- Number load: headline percentages in prose (P5, P80); decimals in Tables IV to VII; figures carry curves with verbal readings in captions. A typical results sentence carries 1 to 2 numbers. Densest prose sentence: "BROS effectively reduces the average buffer underflow fraction by 99% and 100%, frame loss rates by 97% and 98%, and total buffer delay by 87% and 78%, respectively." [P80] (six numbers).

## C. Characteristic words

1. However, (about 12 sentence-initial): "However, cross-layer approaches are difficult to deploy" [P10].
2. Moreover, (about 9): "Moreover, the assumption of constant average arrival rate in previous research is not applicable" [P82].
3. Therefore, (about 6): "Therefore, jitter removal buffer algorithms are not sufficient" [P15].
4. Thus, (about 6): "Thus, wireless network conditions hidden from the application can cause bad media scaling decisions." [P2]
5. Hence, (2 to 3): "Hence, delay is dominated by the playout buffer on the client." [P66]
6. usually (about 8): "usually results in a high buffer underflow probability" [P28].
7. typically (about 3): "typically well under 10 milliseconds" [P66].
8. Generally, (2): "Generally, client-side buffering provides the essential functionality" [P3].
9. In general, (1): "In general, our work can complement transport protocol enhancements" [P9].
10. may (about 10): "may reduce the loss rate while increasing the round-trip times" [P2].
11. nearly (about 5): "the probability that a packet is received after a few retransmission attempts is nearly one" [P22].
12. since, causal (about 10): "Since BROS sensibly only selects a streaming rate lower than the median available bandwidth" [P51].
13. while, sentence-initial (about 8): "While the temporal properties of successive available bandwidth measurements" [P17].
14. even though (2): "even though the available bandwidth and the selected streaming are close" [P73].
15. Comparing ... with (results lead-in): "Comparing BROS with the low (L) streaming rate for a fixed buffer" [P80].
16. Instead, (1): "Instead, in our analysis, for a fixed streaming rate" [P71].
17. Unfortunately, (1): "Unfortunately, to the best of our knowledge there is no way to combine these individual metrics" [P71].
18. For example, (about 8): "For example, if the available bandwidth is less than the streaming rate" [P21].
19. the intent is to (framing): "the intent is to provide a quick snapshot of the network" [P17].
20. respectively (number pairing): "by 87% and 78%, respectively" [P80].

## D. Against the reference profiles

- "we" and "our" per 1k words | matches neither | "we" about 1 to 2 per 1k ("we can model"); "our" about 2 to 3 per 1k ("our previous research"); both below profiles.
- Past-tense and present-tense shares | matches advisor | past mainly in setup ("was provided by WBest"); present dominates in approach, related work and all results.
- Related work tense | matches advisor | "Kazantzidis and Gerla [2003] propose"; "Stockhammer et al. [2004] provide".
- Own earlier work | matches advisor | third-person "Li et al. [2008]" for WBest, with "Our previous research developed" once [P17].
- "since" per 1k | matches advisor | about 1.5 per 1k, causal use ("Since VBR streaming smoothers", "Since BROS sensibly").
- "while" per 1k | matches neither | about 1.2 per 1k, below both, mostly sentence-initial.
- Transition-initial sentences | matches neither | rough, about 8% open with However, Moreover, Therefore, Thus, Hence; above advisor.
- Citation rate per 1k | matches neither | rough, about 13 to 15 bracketed citation groups per 1k words; above both.
- Oxford comma share | matches student | serial comma throughout ("buffer size, streaming data rate, and available bandwidth" [P9]).
- Spaced units | matches advisor | no spaced "ms"; seconds spelled out ("5 seconds"); "6.4Mbps" unspaced.
- "ms" / "milliseconds" | matches neither | zero "ms", one "milliseconds" [P66].
- Decimals per 1k | matches advisor | rough, about 3 to 4 per 1k ("0.485", "1.12Mbps").
- Headline N | matches neither | digits, not words: "120 two-minute video sessions" [P72].
- Person noun | matches neither | no human participants; "user" only in "subjective user studies" [P63].
- Descriptives | matches neither | table cells only ("mean = 6.4Mbps, stdev = 0.4Mbps"); no M (SD) in prose.
- Effect sizes | matches advisor | none reported.
- Caption style | matches student | fragment with final period: "Fig. 16. Summary results for evaluation case 1 (Idle channel)."
- Definition before use | matches advisor | MTBBU defined in a separate sentence in P29, before the figure paragraphs.
- Conclusion future work | matches neither | "One possible area of future work would be to use" [P86]; not "Future work could" or "Our future work is to".
- Roadmap | matches both | one sentence, semicolon-joined: "Section 2 presents select related work; Section 3 explains ..." [P5].
- Method sentence about the design | matches student | "To evaluate BROS, we developed an emulated streaming client-server system" [P56].
- Nominalizations per 1k words | matches advisor | rough; very noun-heavy ("degradation", "estimation", "optimization", "variance"), at or above advisor.

## E. If a writer with the student's habits imitated this paper

1. Would keep "we" in every results sentence. This paper keeps the actor as "BROS" or "the buffer model" in results and uses "we" only in method and model sentences.
2. Would write "25 ms" with spaced abbreviations. This paper spells "5 seconds" and writes "6.4Mbps" unspaced; it never uses "ms".
3. Would write past-tense related work ("showed"). This paper uses present for prior work and past only for its own prior tool.
4. Would open many sentences with "Since" or other subordinators. This paper opens with "However," "Moreover," "Therefore," "Thus," and "For example,".
5. Would report "(M = 21.6, SD = 5.5)" in prose. This paper gives mean and SD only in table cells and carries prose with percentages and ranges.
6. Would write "Future work could ..." in one clause. This paper writes "One possible area of future work would be to ..." and adds a cited caution.
7. Would write headline counts in words ("Thirty-one participants"). This paper writes "120 two-minute video sessions" with digits.
8. Would write captions as full sentences or drop the period. This paper writes short fragments with a final period ("Fig. 1. Buffer model.") and puts the reading in the body text.

## F. Register and word choice

- Academic vocabulary (plainer alternative in brackets):
  1. degradation [drop]: "significant degradation in the effectiveness of rate selection" [P1].
  2. impractical [too hard]: "is often impractical" [P63].
  3. cumbersome [hard to use]: "it is cumbersome to use for real systems" [P25].
  4. sensibly [reasonably]: "BROS sensibly only selects a streaming rate lower than the median" [P51].
  5. premise [assumption]: "The premise is that these large, macroscopic effects" [P58].
  6. macroscopic [large-scale]: "these large, macroscopic effects on time variation" [P58].
  7. enhancement [improvement]: "This enhancement is left as future work." [P18].
  8. facilitated [enabled]: "a wireless testbed that facilitated evaluation" [P81].
  9. dominated [mostly set by]: "delay is dominated by the playout buffer" [P66].
  10. encourages [favors]: "this small error encourages a conservative estimate" [P33].
  11. inherent [built-in]: "this inherent trade-off" [P40].
  12. underpredict [underestimate]: "to underpredict the buffer size needed" [P82].
  13. attractive [appealing]: "a small buffer is attractive for reducing" [P73].
  14. volatility [variability]: "the volatility of the WLAN" [P18].
  15. approximate [estimate]: "can closely approximate the available bandwidth" [P51].
- Nominal style (8 noun-heavy phrases): "significant degradation in the effectiveness of rate selection" [P1]; "the higher variance in available bandwidth" [P73]; "The advantage of the bandwidth estimation approach" [P11]; "a reduction in available bandwidth" [P22]; "negative effects on perceived quality" [P86]; "due the approximation of" [P33]; "Buffer and Rate Optimization for Streaming" [P4]; "the rate adaptation" [P10].
- Plain spots (3): "As a quick visual summary, lower is better for all metrics depicted" [P74]; "BROS shows the best overall performance for the quality metrics." [P78]; "the higher the streaming rate, the larger the buffer needed" [P36].
- Verbs:
  - (a) What the authors do, top 6: presents, evaluate, develop(ed), implement(ed), compare, validate. Examples: "This article presents the Buffer and Rate Optimization for Streaming (BROS) algorithm" [P4]; "To evaluate BROS, we developed an emulated streaming client-server system" [P56].
  - (b) What the data show, top 4: shows, indicates, confirm, demonstrates. Examples: "the results confirm that using a normal distribution can closely approximate the available bandwidth" [P51]; "Analysis indicates that BROS can reduce buffer underflow probability by nearly 100%" [P5].
- One-sentence fingerprint:
  1. "This mismatch in design leads to significant degradation in the effectiveness of rate selection and playout buffer techniques." [P1]
  2. "As a quick visual summary, lower is better for all metrics depicted and BROS is the lowest or nearly the lowest for all graphs shown." [P74]
  3. "For a modest buffer size (i.e., 5 seconds), a small decrease in the streaming rate selected results in a greatly increased MTBBU." [P37]
  4. "Four test cases are executed to evaluate BROS running on EmuS in different wireless network setups." [P59]
  5. "Currently, BROS suggests not to stream when WBest reports no available bandwidth in the wireless networks." [P88]
