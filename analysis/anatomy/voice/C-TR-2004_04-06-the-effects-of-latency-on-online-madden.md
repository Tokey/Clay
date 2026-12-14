# Voice: The Effects of Latency on Online Madden NFL Football (C-TR-2004_04-06-the-effects-of-latency-on-online-madden)
claypool_lab | 2004 | Technical Report WPI-CS-TR-04-06
Counts are rough hand counts (about 34 numbered paragraphs, about 2,300 body words, about 120 sentences).

## A. Section by section

### Abstract [P1]
- Moves in order:
  - Gap: "there has been no systematic investigation of the effects of latency on sports games".
  - Study statement: "In this work, we study the effects of latency on online Madden NFL football".
  - Mechanism claim: "Our experiments illustrate the mechanisms Madden NFL uses to compensate for latency."
  - Headline result: "Our user studies show there is little impact from latency on user performance", then the threshold and "almost 30%".
  - Network result: "Our network measurements show periodic data rates during game-play".
- Sentence shapes: six sentences, all present tense; openers "With the growth in", "While previous work has measured", "In this work, we study", "Our experiments illustrate". Active, subject-verb-object, long (25-40 words).
- Templates:
  - "In this work, we study the effects of {factor} on {game} through {design}."
  - "Our {data} show there is little impact from {factor} on {outcome} over {typical range}."
- Quote: "However, for latencies higher than 500 ms, there is a significant impact on user performance" [P1]

### Introduction [P2-P6]
- Moves in order: market context with sales and industry growth [P2]; online share and traffic [P2]; beneficiaries of the work [P3]; gap, with prior work on racing, custom, FPS and RTS games folded in as related work ("quantitative studies of the effects of latency on sports games have been lacking") [P4]; game-genre contrast ("more forgiving") [P4]; platform and game choice with sales figures [P5]; numbered contributions ("First," "Second," "And third," each tied to a section) [P6].
- Sentence shapes: long contextual openers ("In 2000, the U.S. economy grew only 7.4%"); connectives "Furthermore," "Moreover," "For example,". Citations mid-sentence in brackets. Past tense for sales events, present for claims.
- Templates:
  - "{First/Second/Third}, in Section {N}, this paper {verb} {result}."
  - "{Metric} grew {value}, out-pacing {other sector}."
- Quote: "This paper makes three main contributions to the study of online sports games." [P6]

### Network game testbed (methodology/system) [P7-P10]
- Moves in order: purpose ("We constructed a testbed that allows systematic control of latency"); inventory (two consoles, Ethernet, proxy-ARP router, NIST Net); path; validation ("less than 5 ms" of base latency); display (picture-in-picture).
- Sentence shapes: short, setup-focused, "we" or the object as subject. One-sentence paragraphs (P10).
- Template: "Ping packets sent from {A} to {B} show {device} add less than {value} of base latency."
- Quote: "Ping packets sent from the router to the console show the router and switch add less than 5 ms of base latency." [P9]

### Latency compensation technique (section III; behaves as results) [P11-P19]
- Moves in order: framing [P11]; experiment 1 with figure pointer [P12]; dumb-client interpretation, hedged [P13]; experiment 2, reversed lag [P14]; client-side prediction, explained then rejected [P15]; experiment 3, symmetric lag [P16]; inferred technique [P17]; check against experiments 1-2 [P18]; limit to symmetric links [P19].
- Sentence shapes: connectives open many sentences ("Thus," "However," "This second experiment suggests"). Experiment narration in past ("Alpha waits"), inference in present. "we" as subject for experiments ("we induce", "we set", "we reverse").
- Template: "Thus, while {model} explains the results of {experiment}, it does not appear to be {verb}."
- Quote: "That Alpha waits to render the player movement suggests that online Madden NFL football may be using" [P13]

### Impact of latency on user performance (results) [P20-P30]
- Moves in order: component list from pilot play [P20]; focus on running and passing ("Thus, we focus on the two most common, fundamental components") [P20]; measures with justification [P21]; isolation problem [P22]; forced-defense design [P25]; procedure (3 full games, 8 latencies, 24 data points, shuffled order) [P26]; qualitative observations with thresholds [P27]; instant-replay example [P28]; passing expectation [P29]; deferral to [NC04] [P30].
- Sentence shapes: procedure sentences open with the study ("Our experiments to evaluate ... consisted of"); qualitative openers "First," "Second," "Third,"; short declaratives mid-section.
- Templates:
  - "We determine ways to quantitatively measure {outcome} in regards to {activity}."
  - "Our experiments to evaluate the impact of {factor} on {outcome} consisted of {design} for a total of {N} data points."
- Quote: "We shuffle induced latencies from experiment to experiment in attempt to avoid any recency affects." [P26]

### Network-level measurements (results) [P31-P32]
- Moves in order: motivation [P31]; procedure with and without 1000 ms induced latency [P31]; one-sentence finding [P32].
- Template: "This suggests {system} does {mechanism} in the presence of {condition}, which results in {effect}."
- Quote: "This suggests online Madden NFL does some command aggregation in the presence of higher latency" [P32]

### Conclusion and future work [P33-P34]
- Moves in order: restated mechanism with "suggest" [P33]; results with 500 ms and "almost 30%" [P33]; trade-off ("Overall, we surmize latency artifacts from asymmetric connections are typically dwarfed by") [P33]; QoS placement [P33]; ongoing work [P34]; other work closing with "as future work" [P34].
- Template: "Our ongoing work is to determine {more effective ways} to evaluate {factor} on {outcome}."
- Quote: "Our ongoing work is to determine more effective ways to evaluate latency on passing" [P34]

### Captions (extracted; read as results)
- Fragments with final periods ("Fig. 1. Experimental Testbed."), a few full sentences ("Fig. 13. Running back goes out of bounds! User curses."). Long caption paragraphs (Figures 10, 14-15, 17-22) carry results prose and numbers; Figure 19 defines its term inside its caption paragraph.
- Quote: "Figure 17 and Figure 18 show the bitrate versus time for the five plays" [caption Fig. 17-18]

## B. Results reporting
- How a figure is brought in and read:
  1. Introduce with "Figure N shows/depicts" plus the content: "Figure 2 shows the results of this experiment." [P12]
  2. Point to the panel and mark the item: "We have drawn a box around the man in motion on each display in Figure 2" [P12]
  3. State the result in present tense, often in the caption: "The steep line at 1 indicates that online Madden NFL does not send traffic in bursts." [caption Fig. 19]
- Figure 10 is read through its caption (plotted quantity, error bars, then "about 30%"); the body text does not repeat it.
- Statistic formats (each quoted once):
  - Percent with "about" or "almost": "degrading performance by almost 30%" [P1]
  - Spaced milliseconds: "a delay of 1500 ms from Beta to Alpha" [P12]
  - Unspaced milliseconds (a slip): "latencies as high as 500ms being noticeable" [P33]
  - Range: "the range 0 to 500 ms" [P26]
  - Count plus unit: "24 data points" [P26]
  - Median: "have a median of about 77 bytes" [caption Fig. 22]
  - Fraction for the timing rule: "1/2 of the estimated round-trip time" [P17]
  - Data rate: "less than 20 Kbps" [caption Fig. 17-18]
  - Share: "90% of the packets are larger than 90 bytes" [caption Fig. 22]
- No descriptives (no M, SD, n per cell), no tests, no p-values, no effect sizes. Error bars are mentioned without values ("the standard deviation of for each average shown with error bars") [caption Fig. 10].
- Tense, person, hedges: present for what figures show; "we" for authors' actions. Hedges before numbers ("approximately", "roughly", "about", "almost"); after numbers, an interpretation ("suggests", "is not noticeable").
- Number load: values sit in prose and captions, not tables. A typical results sentence carries one or two numbers. Most number-dense sentence: "However, for the 1000 ms round-trip time, 90% of the packets are larger than 90 bytes and have a median of about 112 bytes." (four numbers in 24 words) [caption Fig. 22]. Overall about 3-4 numbers per 100 words. Small counts in prose are often spelled out ("two games"); experimental counts are numerals ("3 full games", "8 different latencies").

## C. Characteristic words
1. however: "However, our second experiment reveals that the dumb-client model is not used" [P13]
2. thus: "Thus, movement is lagged by the round-trip latency between client and server." [P13]
3. suggests: "This second experiment suggests that online Madden NFL football is using" [P15]
4. while (contrast): "while client-side prediction explains the results of this second experiment" [P15]
5. since (causal): "Since statistics are an integral part of sports" [P21]
6. furthermore: "Furthermore, we study game consoles, as opposed to games on a PC" [P5]
7. carefully designed: "through a series of carefully designed experiments" [P1]
8. almost: "degrading performance by almost 30%" [P1]
9. approximately: "assuming that at approximately 1/s the round-trip time" [P17]
10. roughly: "player movements are roughly synchronized on both Alpha's and Beta's displays" [P16]
11. perhaps: "perhaps right after executing a particular pass route" [P29]
12. relatively: "Plays that involve kicking are relatively infrequent." [P20]
13. anecdotally: "Anecdotally, if we turn on the NIST Net induced latency" [P27]
14. overall: "Overall, we surmize latency artifacts from asymmetric connections" [P33]
15. preliminary: "Based on these preliminary measurements, we suggest" [P33]
16. ongoing: "Our ongoing work is to determine more effective ways" [P34]
17. a typical (tool): "a typical tool for evaluating network research" [P3]
18. in the presence of: "does some command aggregation in the presence of higher latency" [P32]
19. in regards to: "measure user performance in regards to running and passing" [P21]
20. may be (hedge): "may be using a 'dumb-client' client-server model" [P13]

## D. Against the reference profiles
Rows with clear evidence only; counts are rough.
- Mean sentence length | matches advisor (rough, about 22-25 words) | long sentences in P1 and P5
- Short sentences (share) | matches student (rough, about 12%) | "Plays that involve kicking are relatively infrequent." [P20]
- Paragraph | matches neither clearly (about 70 words, about 3.3 sentences) | body paragraphs P11-P19
- One-sentence paragraphs | matches student (about 15%) | P10 and P32 are single sentences
- "we" per 1k words | matches neither (about 9 per 1k, above both) | "we constructed" / "we study" / "we run"
- "our" per 1k words | matches advisor (about 4 per 1k) | "Our user studies show" [P1]
- Present-tense verb share | matches advisor (results and conclusion mostly present) | "Figure 2 shows the results of this experiment." [P12]
- Related work tense | matches neither | "While previous work has measured the effects of latency" [P1]
- Hedges per 1k | matches advisor (about 10-12 per 1k) | "This suggests", "may be using", "perhaps", "approximately"
- Subordinator-initial sentences | matches advisor (rough, visible share) | "Since this range is even broader than typically found" [P26]
- Transition-initial sentences | matches advisor in direction (about 1 in 8, above both) | "Thus," [P13, P14, P15]; "However," [P13, P18]
- "since" per 1k | matches advisor (about 2 per 1k) | "Since statistics are an integral part of sports" [P21]
- "while" per 1k | matches advisor (about 2 per 1k) | "while client-side prediction explains" [P15]
- Citation rate per 1k | matches advisor (about 10 per 1k, above both) | "[Int01]", "[Ber01]", "[SGB 03]"
- Oxford comma share | matches advisor (one clear serial list: "...manufacturers, Internet Service Providers (ISPs), and the research community") | sample too small to be firm
- Spaced units per 1k | matches student (about 8-10 per 1k) | "1500 ms" [P12]; "less than 5 ms" [P9]
- "ms" / "milliseconds" per 1k | matches student (ms about 8 per 1k; "milliseconds" once) | "1500 milliseconds" [P18]
- Decimals per 1k | matches neither (about 1 per 1k) | "7.4%" [P2]
- Person noun | matches advisor ("user", "users") | "the user was subjected to induced latencies" [P26]
- Effect sizes | matches advisor (none) | none reported
- Caption style | matches student (fragment with final period) | "Fig. 1. Experimental Testbed."
- Definition before use | matches student (defined inside the figure paragraph) | "which we define as the number of packets" [caption Fig. 19]
- Conclusion future work | matches advisor ("Our ongoing work is to ...") | "Our ongoing work is to determine more effective ways" [P34]
- Method sentence about design | matches advisor ("we study ... through ... experiments") | "we study the effects of latency on online Madden NFL football" [P1]
- Nominalizations per 1k | matches advisor (rough, about 45-50 per 1k) | "a systematic investigation", "command aggregation" [P1, P32]
- Numbers per 100 words | matches student (rough, about 3-4) | results and caption paragraphs

## E. If a writer with the student's habits imitated this paper
1. Writes "players" for the human at the controller. This paper uses "user" for the human ("the user was subjected to induced latencies" [P26]) and "player" for the on-screen character ("the player of interest" [P12]).
2. Writes "we designed and executed a user study" as the study statement. This paper writes "we study the effects of latency on online Madden NFL football ... through a series of carefully designed experiments" [P1].
3. Reports results in past tense ("found", "showed"). This paper writes "Figure 10 depicts the experimental results" and "The steep line at 1 indicates" (captions).
4. Writes related work as "X found Y". This paper uses present perfect: "While previous work has measured the effects of latency" [P1].
5. Adds M, SD, dz, or Bonferroni. This paper reports relative change ("almost 30%") and mentions error bars without values.
6. Writes "Future work could ...". This paper writes "Our ongoing work is to determine more effective ways" [P34].
7. States inferred mechanisms flatly. This paper attaches "suggests", "may be using", or "appears": "This suggests online Madden NFL does some command aggregation" [P32].
8. Writes "milliseconds" or unspaced "500ms" throughout. This paper uses spaced "ms" in prose ("1500 ms" [P12]; "less than 5 ms" [P9]); the spelled-out and unspaced forms are slips.

## F. Register and word choice
- Academic vocabulary (15):
  1. degrading (for "worsening"): "degrading performance by almost 30%" [P1]
  2. reveals (for "shows"): "our second experiment reveals that the dumb-client model" [P13]
  3. denoted (for "labeled"): "the PlayStation 2 names denoted in Figure 1" [P12]
  4. incorporates (for "has"): "the game incorporates many non-deterministic components" [P22]
  5. facilitate (for "help"): "serves to facilitate users finding each other" [P8]
  6. in attempt to (for "trying to"): "in attempt to avoid any recency affects" [P26]
  7. integral part (for "important"): "Since statistics are an integral part of sports" [P21]
  8. quantify (for "measure"): "to precisely quantify the timing aspects critical to passing" [P30]
  9. investigate (for "look at"): "We next investigate the effect of latency on user performance" [P29]
  10. anecdotally (for "from anecdote"): "Anecdotally, if we turn on the NIST Net" [P27]
  11. preliminary (for "early"): "Based on these preliminary measurements" [P33]
  12. dependence upon (for "depends on"): "to determine their dependence upon latency" [P34]
  13. perceptible (for "noticeable"): "the lagginess is almost immediately perceptible" [P27]
  14. subsequently (for "later"): "subsequently, the player is one or two steps ahead" [P12]
  15. dwarfed (for "overshadowed"): "are typically dwarfed by the importance of proper play selection" [P33]
- Nominal style (8): "a better understanding of the effects of latency" [P1]; "a systematic investigation of the effects" [P1]; "command aggregation" [P32]; "latency compensation technique" [P11]; "the impact of delay on user performance" [P26]; "careful empirical measurements of network games" [P31]; "the dependence upon latency" [P34]; "client-side prediction" [P15]
- Plain spots (3):
  1. "Plays that involve kicking are relatively infrequent." [P20]
  2. "Figure 2 shows the results of this experiment." [P12]
  3. "Anecdotally, if we turn on the NIST Net induced latency during the middle of a play the lagginess is almost immediately perceptible." [P27] (conversational aside)
- Verbs:
  (a) What the study or authors do (10): study, examine, propose, determine, select, measure, focus, force, investigate, construct. Quotes:
     - "we study the effects of latency on online Madden NFL football" [P1]
     - "We determine ways to quantitatively measure user performance" [P21]
     - "We select yards per attempt as a fundamental measure" [P21]
     - "We constructed a testbed that allows systematic control of latency" [P7]
  (b) What the data show (10): show, suggest, indicate, illustrate, depict, reveal, degrade, lag, decline, support. Quotes:
     - "Figure 2 shows the results of this experiment." [P12]
     - "Figure 10 depicts the experimental results" (caption)
     - "The steep line at 1 indicates that online Madden NFL does not send traffic in bursts." (caption, Fig. 19)
     - "This suggests online Madden NFL does some command aggregation" [P32]
- One-sentence fingerprint (5, verbatim):
  1. "Our experiments illustrate the mechanisms Madden NFL uses to compensate for latency." [P1]
  2. "Thus, we focus on the two most common, fundamental components of offense in this study: running and passing." [P20]
  3. "Plays that involve kicking are relatively infrequent." [P20]
  4. "Thus, movement is lagged by the round-trip latency between client and server." [P13]
  5. "This suggests online Madden NFL does some command aggregation in the presence of higher latency" [P32]

## JSON summary
Fields are returned via StructuredOutput; the voice file above is the full analysis.
