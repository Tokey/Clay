# Voice: Video Performance in Java (C-Conf-2000_java-perf)
claypool_first | 2000 | IRMA 2000 Multimedia Computing (MMC) Track

## A. Section by section

### Abstract
- Moves in order:
  - Hook: growth of Java and multimedia opens an opportunity [P1].
  - Gap: "little research has been done on Java multimedia performance" [P1].
  - Contribution: "In this paper, we present experiments that measure..." [P1].
  - Findings: three factors matter, three do not (one long sentence each) [P1].
  - Bottom line: Java still trails C++ [P1].
- Sentence shapes: 5 sentences, all present tense. Openers: "The tremendous growth in both" [P1]; "However, little research has been done" [P1]; "In this paper, we present" [P1]; "We find Just-In-Time compilation" [P1]; "Overall, Java still lags" [P1]. Active, first-person "we" for the study; the findings sentence carries about 25 words and a three-item list. No numbers, no parentheses, no hedges.
- Templates:
  - "We find {factor} significantly affect {measure}, while {factor} has a negligible effect."
  - "Overall, {system} still lags considerably behind {reference} in {measure}."
  - "In this paper, we present experiments that measure {measure} of {system}."
- Quotes:
  - "We find Just-In-Time compilation, local media access and processor type significantly affect multimedia performance" [P1]
  - "Overall, Java still lags considerably behind multimedia performance in C++." [P1]

### Introduction (P2-P8; also holds the related work, see below)
- Moves in order:
  - Opportunity: networks and computers enable streamed multimedia; Java is "equally promising" [P2].
  - Significance claim: "The use of Java for continuous media applications is inevitable." [P2].
  - Background: three ways to run bytecode (JVM, JIT, static native) [P3].
  - Prior work: benchmark and JIT studies [P4].
  - Turn: traditional benchmarks do not model multimedia; delay, jitter, loss defined [P5].
  - Problem: garbage collection costs time and likely adds jitter; own prior result [P6].
  - Variables: runtime options and configuration choices, with Figure 2 [P7].
  - Aim: "In this work we investigate..." and the three questions it answers [P8].
- Sentence shapes: mostly present tense for background; present perfect for prior work ("has shown", "has concentrated"). Openers: "Java is equally promising" [P2]; "Before Java can be executed" [P3]; "Related work on Java" [P4]; "However, traditional benchmarks tend" [P5]; "Moreover, our previous work" [P6]; "In this work we" [P8]. Transitions "However," "Moreover," "In addition" open about 8 of ~85 sentences in the paper. Long list sentences (20-30 words) alternate with short ones. Citations are bracket keys with no author names in text.
- Templates:
  - "{Technology} is {adjective}, with the potential to {verb} {object}."
  - "Related work on {topic} has concentrated on {benchmarks} in {environment}."
  - "Such research has shown that {technique} can provide {adjective} {gain} over {baseline}."
  - "This {benefit} comes at a {cost} price, however, as {system} often spends {share} on {task}."
  - "Moreover, our previous work shows {system} do suffer from {problem} versus {baseline} [{cite}]."
  - "In this work we investigate the {measure} of a {system} under {conditions}."
- Quotes:
  - "Such research has shown that JIT and static native compilation can provide impressive performance improvements over purely interpreted Java." [P4]
  - "However, traditional benchmarks tend to model traditional application performance." [P5]
  - "Java removes the burden of memory management from the programmer through runtime garbage collection." [P6]
  - "In this work we investigate the performance of a client Java MPEG-1 player under two different JVMs" [P8]

### Related work
- Absent as a heading. Prior-work material sits inside the introduction (P4-P6): benchmark studies [P4], "Such research has shown" [P4], the critique of benchmarks [P5], and the authors' own earlier result [P6].
- Sentence shapes: present ("CaffeineMark seeks to provide an indicator") and present perfect ("has concentrated"), i.e. the advisor-style present for literature.

### Methodology and system (section 2, P9-P17)
- Moves in order:
  - Overview: "we built a client-server video system" [P9].
  - Server: C++ console app, sliding window over MPEG frames, built to be fast [P10].
  - Client: extends an applet by another author, adds threads and timing hooks [P13].
  - Test setup: network, OS, JVM and factor levels, all named [P14].
  - Test video: one clip, statistics as a fragment list [P15-P16].
  - Measurement: four timestamps per frame, five runs averaged [P17].
- Sentence shapes: system description in present ("The server, written in C++, streams"); what was done in past or passive ("were run", "was recorded"). Openers: "In order to measure the performance" [P9]; "For accessing the remote file" [P10]; "All tests were run" [P14]; "During each experimental run" [P17]. Parenthetical labels for variants: "(called JVM)", "(called Jview)" [P14]; "(lighter.mpg)" [P15]. Numbers are dense: 10 Mbps, 64 byte, 5 runs, 670 frames, 22 sec.
- Templates:
  - "{Component} is {description}, in order to be as {quality} as possible."
  - "All tests were run on a {adjective} {network} network."
  - "We did experimental runs with {factor} enabled and disabled."
  - "Each experiment was run {n} times and the average {metric} for the {n} runs was recorded."
  - "The client has timing hooks to record {data} to a file."
- Quotes:
  - "Our C++ server is a Win32 console application in order to be as fast as possible" [P10]
  - "Each experiment was run 5 times and the average framerate and jitter for the 5 runs was recorded." [P17]
  - "The client has timing hooks to record performance data to a file." [P13]

### Results (sections 3.1-3.5, P18-P22; headed "methodology" in the extraction)
- Moves in order (one subsection per factor, each a short block):
  - JVM: "Sun's JVM was only 7% faster" [P18]; "subtle differences" [P18]; decision to use Jview for later tests [P18].
  - OS: two numbers side by side, then "also better" [P19].
  - Processor: a ratio ("twice as high") and "a large difference" [P20].
  - Location: "Surprisingly" verdict, ratio "over 2.5 times faster" [P21].
  - C++ comparison: frame rate and CPU use, extrapolated to a hedged maximum [P22].
- Sentence shapes: figure as subject with "depicts" or "shows" [P19, P20, P21]; values then a short verdict. Openers: "Figure 6 depicts" [P19]; "Figure 7 depicts" [P20]; "Figure 8 shows" [P21]; "Since the performance differences" [P18]; "Surprisingly," [P21]; "Moreover, the C++ player" [P22]. Mostly active ("the client", "we used"), with passive for setup. Sentences run about 15-20 words. Parentheses: almost none.
- Templates:
  - "Figure {n} {depicts|shows} the {impact} of {factor} on {measure}."
  - "{System A} provides {x} {unit} while {System B} provides {y} {unit}."
  - "{Condition A} is over {ratio} times faster than {condition B}."
  - "The {factor} that the tests were run on made a large difference on {measure}."
  - "Moreover, the {system} used approximately {x}% of the CPU, suggesting a possible {bound}."
- Quotes:
  - "Figure 8 shows the impact on framerate from the location of the video to be played out." [P21]
  - "Surprisingly, local playback is over 2.5 times faster than remote playback." [P21]
  - "Windows 98 provides 4.9 frames per second while Windows NT provides 6.8 frames per second." [P19]

### Discussion
- Absent as a heading. Interpretation is folded into result sentences and into the extracted caption text (for example "The use of JIT compilation makes a huge difference in performance." [Figure 4 caption]).

### Limitations
- Absent. No limitations paragraph or limitation hedges. The paper states its scope only through the design of the experiment (one clip, one LAN, one client).

### Conclusion and future work (section 4, P23-P26)
- Moves in order:
  - Novelty claim with a first-person "we" [P23].
  - Contribution: the server and client allow benchmarking [P23].
  - Ranked findings: which variables matter, which do not [P24].
  - Best achieved result against an ideal, then a gap statement [P25].
  - Future work: jitter, other video standards, newer Java technologies [P26].
- Sentence shapes: "Of the variables that we tested we found that" [P24] (topic-fronted); "This performance falls far below" [P25]; "Future continuations of this project include" [P26]. Mostly past for the study, present for the claim.
- Templates:
  - "To the best of our knowledge, we are the first to provide {contribution} for {object}."
  - "Of the variables that we tested we found that {A}, {B} and {C} influence {measure} the most."
  - "Future continuations of this project include {future work}."
  - "Other research that may prove useful is to investigate how {X} perform through {Y}."
- Quotes:
  - "To the best of our knowledge, we are the first to provide experiment-based Java performance for MPEG-1 players." [P23]
  - "This performance falls far below the full-motion video 30 frames per second." [P25]
  - "Future continuations of this project include in-depth exploration of the effect of Java on jitter." [P26]

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure as subject with a depiction verb: "Figure 6 depicts Java performance under two different operating systems" [P19].
  2. The caption gives the axes, in one sentence: "The vertical axis is in frames per second." (captions for Figures 3-9).
  3. State the numbers in prose, same sentence or the next: "Windows 98 provides 4.9 frames per second while Windows NT provides 6.8 frames per second." [P19].
  4. Give a ratio or a comparison for the reader: "local playback is over 2.5 times faster than remote playback" [P21].
  5. Close with a verdict word: "The use of JIT compilation makes a huge difference" (caption, Figure 4); "Surprisingly" [P21].
  - Two examples: Figure 8 in P21 ("Figure 8 shows the impact on framerate") and the Figure 4 caption text. Note: P22 cites Figure 8 for the C++ result, while the captions assign Figure 8 to video location and Figure 9 to the C++ comparison. Probably a slip; do not copy it.
- Every distinct format used for statistics and numbers:
  - Percent as a word: "15 percent to 20 percent" [P6].
  - Percent sign: "only 7% faster" [P18].
  - Decimal percent in a stats list: "Compression Rate: 1.98%" [P16].
  - Ratio in words: "over 2.5 times faster" [P21]; "twice as high a frame rate" [P20].
  - Frame rate spelled out: "7.5 frames per second" [P25]; abbreviated in the stats list: "30 frames/sec" [P16].
  - Spaced unit: "10 Mbps" [P14]; "22 sec" [P16]; unspaced "300MHz" [P20] against spaced "233 MHz" in the Figure 7 caption.
  - Bare integer count: "run 5 times" [P17]. Digits for every count.
  - Raw bytes with no separator: "4554 bytes" [P16].
  - Approximation: "approximately 15% of the CPU" [P22]; "slightly over 1 frame per second" [Figure 4 caption].
- Tense, person and hedging in results:
  - Setup and run results in past ("were run", "was recorded"). Figure-based claims in present ("Figure 8 shows", "provides").
  - Person: "we" for choices ("we used Microsoft's Jview" [P18]); the system or the client as actors for results.
  - Before a number: little or no lead-in; the figure is named first.
  - After a number: a verdict or a comparison, sometimes a bound: "This performance falls far below the full-motion video 30 frames per second." [P25].
  - Hedging is rare: "suggesting a possible maximum playback of 200 frames per second" [P22]; "could theoretically achieve" [P25]. The extrapolation to 200 frames is an unmeasured number, flagged as possible.
  - No significance tests, no SD, no effect sizes. "significantly affect" [P1] and "does not make a significant difference" (Figure 5 caption) are used loosely.
- Number load:
  - Values live mostly in prose, and only some in captions (Figures 4 and 5 carry frame rates). No tables. Figures carry the axes only.
  - Typical results sentence: about 2 numbers. Roughly 3-4 numbers per 100 words across the paper (rough).
  - Most number-dense prose sentence: "Windows 98 provides 4.9 frames per second while Windows NT provides 6.8 frames per second." [P19] (three numerals in 15 words). The stats list at P16 is denser but is a fragment, not a sentence.

## C. Characteristic words
1. Moreover, ("Moreover, the C++ player used approximately 15% of the CPU" [P22]).
2. However, ("However, we found that there were subtle differences between the two" [P18]).
3. Surprisingly, ("Surprisingly, local playback is over 2.5 times faster" [P21]).
4. Overall, ("Overall, Java still lags considerably behind" [P1]).
5. Most significantly, ("Most significantly, a chart of the memory usage" [P6]).
6. In addition, ("In addition, we provide performance using the multimedia server" [P23]).
7. For instance, ("For instance, Jview performs slightly better under Windows NT" [P18]).
8. Since (clause-initial, "Since the performance differences due to the VM are slight" [P18]).
9. likely ("garbage collection is intermittent and likely increases jitter" [P6]).
10. suggesting a possible ("suggesting a possible maximum playback" [P22]).
11. theoretically ("could theoretically achieve over 200 frames per second" [P25]).
12. slightly ("Jview performs slightly better" [P18]; "slightly over 1 frame" [Figure 4 caption]).
13. subtle ("there were subtle differences between the two" [P18]).
14. minimal difference ("make a minimal difference" [P24]).
15. large difference ("made a large difference on frame rate" [P20]).
16. far below ("falls far below the full-motion video" [P25]).
17. we are the first ("we are the first to provide" [P23]).
18. to the best of our knowledge ("To the best of our knowledge" [P23]).
19. as depicted in ("as depicted in Figure 8" [P22]).
20. twice as high ("twice as high a frame rate as the slowest system" [P20]).
- Also present: "depicts" (Figure captions and P19, P20), "lags", "negligible", "huge difference" (Figure 4 caption), "impressive", "framerate" next to "frame rate" (both spellings used, P17 vs P20).

## D. Against the reference profiles
Mean sentence length | matches neither | about 18 words per sentence over roughly 85 sentences (rough count), shorter than both
Short sentences (share) | matches advisor | about 8 of ~85 (about 9%), e.g. "Sun's JVM was only 7% faster." [P18]
Paragraph | matches neither | about 65 words and about 3.6 sentences per paragraph (rough); sentences per paragraph above both
One-sentence paragraphs | matches neither | 0 real one-sentence paragraphs out of ~24; P11 and P12 look like figure-label debris and were ignored
"we" per 1k words | matches neither | about 17 "we" in ~1,600 words (~10 per 1k), above both; e.g. "we built a client-server video system" [P9]
"our" per 1k words | matches student | about 8 (~5 per 1k), e.g. "Our MPEG client and server allow us" [P23]
Past-tense verb share | matches student | past dominates setup and results ("were run", "was recorded"); present only in abstract and intro (rough, not measured)
Present-tense verb share | matches neither | not measured reliably; present is confined to abstract, intro and figure descriptions
Related work tense | matches advisor | "Related work on Java performance has concentrated on" [P4]; "CaffeineMark seeks to provide" [P4]
Own earlier work | matches neither | "our previous work shows Java servers do suffer" [P6]: first-person possessive, which fits neither profile
Hedges per 1k | matches neither | about 3-4 per 1k, well below both (e.g. "likely increases jitter" [P6]; "suggesting a possible maximum" [P22])
Subordinator-initial sentences | matches student | about 3 of ~85 (~4%): "Since the performance differences" [P18]; "Although we often think" [P5]
Transition-initial sentences | matches neither | about 8 of ~85 (~9%), above both: "Moreover, our previous work" [P6]
"since" per 1k | matches neither | once in ~1,600 words (~0.6 per 1k): "Since the performance differences" [P18]
"while" per 1k | matches advisor | about 1 per 1k, weakly: "while Windows NT provides 6.8 frames" [P19]
Citation rate per 1k | matches advisor | about 12 citation keys in ~1,600 words (~7 per 1k): "versus native-code servers [CT98]" [P6]
Oxford comma share | matches neither | about half of the ~7 series lists have it: "... compilation, local access ..., and the client workstation processor type" [P24] against "local disk access and two operating systems" [P8]
Spaced units ("25 ms") per 1k | matches advisor | about 4-5 per 1k ("10 Mbps", "22 sec", "1.09 MBits/sec"), mixed with unspaced "300MHz" [P20]
"ms" per 1k / "milliseconds" per 1k | (no evidence: neither unit appears)
Decimals per 1k | matches neither | about 9-10 per 1k ("4.9", "6.8", "7.5", "1.98%"), above both
Headline N | (no evidence: no participants)
Person noun | (no evidence: no participants)
Descriptives | matches neither | means only, no SD: "the average framerate and jitter for the 5 runs was recorded" [P17]
Effect sizes | matches advisor | none reported; raw difference only: "Sun's JVM was only 7% faster" [P18]
Caption style | matches neither | two-part title plus a full sentence, both ending in a period: "Figure 7. Processor. This figure depicts the impact of processor on video performance." (caption list)
Definition before use | matches student | defined inside the figure paragraph: "Figure 3 compares the performance of two Java virtual machines on Windows NT." [P18] (weak)
Conclusion future work | matches advisor | loosely: "Future work also includes performance of new technologies" [P26]; "Other research that may prove useful is to investigate" [P26]
Roadmap | (no evidence: no roadmap sentence)
Method sentence about the design | matches advisor | "We compare these performance differences across three different processors" [P8]
Nominalizations per 1k | matches advisor | roughly 50 per 1k (rough), e.g. "memory management" [P6], "performance" used about 35 times
Numbers per 100 words | matches student | about 3.5 (rough count of ~55-60 numerals in ~1,600 words)

## E. If a writer with the student's habits imitated this paper
1. Adds mean plus SD to every result. This paper gives means only: "the average framerate and jitter for the 5 runs was recorded" [P17]. Report the averages, then the verdict.
2. Hedges everywhere (student rate about 9.6 per 1k). This paper hedges about 3-4 per 1k and makes firm claims: "Java still lags considerably behind" [P1]. Save hedges for the one extrapolation.
3. Writes passive and avoids "we". This paper uses "we" about 10 per 1k: "we tested", "we found", "we built" (P9, P15, P24). Active first-person for choices and findings.
4. Underuses transitions. This paper opens about 9% of sentences with "However," "Moreover," "In addition," "For instance," against about 2.6% in student papers. Use them to chain the argument.
5. Writes spaced abbreviations everywhere ("25 ms" style). This paper spells "frames per second" in prose and mixes "300MHz" unspaced with "233 MHz" in a caption. Spell units out in running text.
6. Puts a citation on every claim about prior work in past tense ("Such research showed..."). This paper uses present perfect for the field ("Such research has shown" [P4]) and present for a single prior system ("CaffeineMark seeks to provide" [P4]).
7. Writes fragment captions ending in a period. This paper uses a title, then a full "This figure depicts the impact of ..." sentence (captions 1-9); it is closer to a caption-as-paragraph than to a noun phrase.
8. Treats "significantly" as a statistical word. This paper uses "significantly affect" [P1] and "does not make a significant difference" (Figure 5 caption) with no test reported. An imitator would add p-values or dz; the paper does neither and says "huge difference" or "minimal difference" instead.

## F. Register and word choice
- Academic vocabulary (formal, non-topic, where a plainer word exists):
  1. considerably (for "a lot"): "Java still lags considerably behind multimedia performance in C++" [P1]
  2. negligible (for "small"): "a negligible effect on multimedia performance" [P1]
  3. inevitable (for "certain"): "The use of Java for continuous media applications is inevitable" [P2]
  4. impressive (for "large"): "provide impressive performance improvements over purely interpreted Java" [P4]
  5. minimal (for "small"): "found to make a minimal difference" [P24]
  6. fundamental (for "basic"): "jitter has been shown to be a fundamental concern" [P5]
  7. theoretically (for "in principle"): "could theoretically achieve over 200 frames" [P25]
  8. subsequent (for "later"): "for all subsequent tests we used" [P18]
  9. approximately (for "about"): "used approximately 15% of the CPU" [P22]
  10. explicitly (for "clearly"): "unless explicitly noted" [P18]
  11. intermittent (for "on and off"): "garbage collection is intermittent" [P6]
  12. bottlenecks (for "slow spots"): "the greatest bottlenecks to high-quality Java multimedia performance" [P8]
  13. extensively (for "a lot"): "that we tested extensively and found" [P24]
  14. continuations (for "next steps"): "Future continuations of this project include" [P26]
  15. dedicated (for "own"): "on a dedicated 10 Mbps Ethernet network" [P14]
- Nominal style (nominalizations, verbatim):
  1. "implementation wins" [P2]
  2. "memory management" [P6]
  3. "impressive performance improvements" [P4]
  4. "in-depth exploration of the effect of Java" [P26]
  5. "the variation in delay" [P5]
  6. "the performance differences due to the VM" [P18]
  7. "the greatest bottlenecks to high-quality Java multimedia performance" [P8]
  8. "the impact of processor on video performance" [Figure 7 caption]
- Plain spots (deliberately plain):
  1. "Sun's JVM was only 7% faster." [P18]
  2. "The server ran on a separate system." [P14]
  3. "The client doing local playback read the file from the hard drive." [P21]
- Verbs:
  - (a) What the study and authors do, top 10: built, tested, measured, compared, ran, used, found, varied, investigate, determine.
    Typical quotes: "we built a client-server video system" [P9]; "that we tested" [P24]; "we compare these performance differences" [P8]; "we used Microsoft's Jview" [P18].
  - (b) What the data show, top 10: shows, provides, depicts, lags, affects, influences, makes a difference, falls, suggests, achieves.
    Typical quotes: "Figure 8 shows the impact" [P21]; "Windows 98 provides 4.9 frames per second" [P19]; "Figure 7 depicts the Java performance" [P20]; "This performance falls far below" [P25].
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "Surprisingly, local playback is over 2.5 times faster than remote playback." [P21]
  2. "Overall, Java still lags considerably behind multimedia performance in C++." [P1]
  3. "Sun's JVM was only 7% faster." [P18]
  4. "The processor that the tests were run on made a large difference on frame rate." [P20]
  5. "This freedom comes at a performance price, however, as JVMs often spend 15 percent to 20 percent of their time on garbage collection [HG98]." [P6]
