# Voice: Finding Parameters which Influence the Performance of Java for Streaming Video over the Network (C-TR-2000_00-20-finding-parameters-which-influence-the-p)
claypool_first | 2000 | Technical Report WPI-CS-TR-00-20

## A. Section by section

### Abstract [P1]
- Moves in order:
  - Hype: Java's growth and platform appeal, two sentences.
  - Gap: "However, there is still a lot of work that needs to be done".
  - Approach: "In this paper, we present experiments that measure..." (MPEG-1 client, frame rate, jitter).
  - Findings: "We find that..." then plain result sentences (local vs network jitter; files differ).
  - Hedged bottom line: "Although, overall Java lags behind C++..." then "we believe" JIT can help.
  - Keywords line.
- Sentence shapes: about 8 sentences, roughly 190 words. Openings: "Java has been growing tremendously..." [P1]; "Multimedia applications written in Java..." [P1]; "We find that Just in Time..." [P1]; "Local media access shows less jitter..." [P1]. Present perfect for framing, past-leaning claims. "we" is the actor. Sentences run long (often 25+ words) with embedded lists.
- Templates:
  - "In this paper, we present experiments that measure {outcome} of {system}, considering {metric} and {metric}."
  - "We find that {factor}, {factor} and {factor} have implications on {outcome}."
  - "Although overall {system} lags behind {baseline}, we believe {improvement} can be achieved through {feature}."
- Quotes: "Local media access shows less jitter than the network access" [P1]; "Although, overall Java lags behind C++, as far as multimedia performance is concerned" [P1]

### Introduction [P2-P3]
- Moves in order:
  - Language background: interpreted, slower than C++, but wins on portability and security [P2].
  - Mechanism: bytecode, JVM, JIT versus static native compiler, in short declaratives [P2].
  - Scope: "We restrict our definition of multimedia to video only." [P3].
  - Metric definitions, one sentence each: "Frame Rate is the number of frames displayed per second." [P3].
  - Why jitter matters more than loss for video [P3].
  - Test plan: "Our first parameter is..." then "The second parameter is..." [P3].
  - Roadmap: one sentence, colon then comma list [P3].
- Sentence shapes: P2 is dense and declarative. P3 mixes long causal sentences with very short ones. Openings: "Java, being an interpreted language, lacks..." [P2]; "Before a Java application can be executed..." [P2]; "Since the client and server are at remote locations..." [P3]. Present for general facts; "we" for own choices.
- Templates:
  - "{Metric} is the {quantity} {per unit}."
  - "Since {constraint}, hence we use {proxy} to measure {quantity}."
- Quotes: "Java doesn’t use pointers, which are a major source of bugs and security leaks in C or C++." [P2]; "It is passable to have a few lost frames" [P3]

### Related work [P4]
- Moves in order:
  - Prior work by the same group: "Claypool et al. designed a client-server..." citing [1].
  - Prior design: C++ server to avoid degradation, Java client.
  - Prior timing hooks and what they logged.
  - Prior findings, attributed: "Their results, as stated in [1], point out that..."
  - Handover: "We shall continue their work and test other possible variables..."
- Sentence shapes: about 7 sentences, roughly 150 words. Past for what the prior team did ("designed", "modified", "were performed"); present for what they found ("point out"). Own earlier work in third person ("Claypool et al."). "we" appears only for the next step.
- Templates:
  - "{Authors} et al. designed a {system} using {protocol} [1]."
  - "Their results, as stated in [1], point out that {factor} mostly influence {outcome}."
  - "We shall continue their work and test other possible variables involved that could affect {outcome}."
- Quotes: "Claypool et al. designed a client-server using the TCP/IP protocol [1]." [P4]; "Although the client was written in Java, the server was written in C++" [P4]

### Methodology or system [P5-P9]
- Moves in order:
  - Setup: porting the server to Linux, what changed and why [P5].
  - Hardware: machines, kernel, network, each given in one sentence [P5].
  - Four subsections, one variable each: network, file type, Java version, JIT [P6-P9].
  - Network: "So we designed different network setups in the following hierarchical manner" [P6].
  - File type: static vs dynamic defined with examples, then "the normal setup" [P7].
  - Java version: JDK 1.1.7, 1.1.8, 1.2.2, JIT on or off, ShuJIT [P8].
  - JIT: toggle on and off, one-sentence pointer to results [P9].
- Sentence shapes: short descriptive sentences, past for what was done, little hedging. Openings: "Our first task was to port the code for Linux operating system." [P5]; "The next goal was to test the effect of the type of MPEG file on jitter." [P7]; "Our final variable was to toggle the JIT on and off." [P9]. Specs use "@" and spaced units.
- Templates:
  - "Our first task was to port the {component} to {platform}."
  - "To perform {this test}, we used the {condition} i.e. {client} and {server} running on {setup}."
  - "According to the documentation, {version} have {feature} on by default."
- Quotes: "To perform this test, we used the “normal setup”" [P7]; "According to the documentation, JDK 1.1.7 and 1.1.8 have JIT on by default." [P8]

### Results or analysis [P10-P24]
- Moves in order:
  - Section 4.1 (no heading in text, P10-P13): lead finding; "The following histogram shows these results" [P10]; jitter follows the same pattern [P11]; "Test I :" run-in label [P12]; second reading and an unexplained setup failure [P13].
  - Section 4.2 (P14-P16): content type matters; four MPEG files with a frame-type classification; frame-rate list; hypothesis paragraph with "possible" and "unclear" [P16].
  - Section 4.3 (P17-P20): newer JDK helps; Borland JIT not working; ShuJIT helps; "Test III :" label [P18]; JDK 1.2.2 "wins", sets future-work default [P20].
  - Section 4.4 (P21-P24): JIT doubles frame rate and cuts jitter; "Test IV :" label [P23]; summary with percents, closing "We can safely conclude" [P24].
- Sentence shapes: openings name the figure or the finding ("The following graph shows...", "For each MPEG file, the frame rate almost doubled..."). Past for measurements ("We could not find..."), present for figures ("The graph depicts..."). "where as" and "though" join clauses.
- Templates:
  - "The following {figure} shows {result} when {condition} is {setting}."
  - "We could not find any difference in {measure} after {manipulation}."
  - "{Result} was consistent for {group A} and {group B}, as seen from the following {figures}."
  - "This is just a possible {explanation} and we do not have any concrete result to prove it."
- Quotes: "Our first set of tests shows that the access to local media is faster than access to media over the network." [P10]; "Clearly, the jitter is less with JIT turned on." [P22]

### Discussion and limitations
- Absent as sections. Interpretation sits in results (JIT summary and "we suspect" [P24]); limits appear as inline admissions (a setup whose results "cannot furnish" [P13]; "we do not have any concrete result" [P16]).

### Conclusion and future work [P25]
- Moves in order: summary of tested variables; priority future item ("Firstly there should be a code evaluation..."); one item per "we would like to try" or "Other variables can be..."; closing value claim ("We believe that our current work...").
- Sentence shapes: long, present or modal ("should", "would", "can"). Subject is "we" or the study item.
- Templates:
  - "Firstly there should be {evaluation} for {components}, which is necessary for {goal}."
  - "We would also like to try {variation} for {parameter}."
  - "{Option} is another possible variable, though it should not vary the results much."
- Quotes: "We would also like to try our experiments for different network buffer size for the client." [P25]

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Lead-in names the figure and the comparison: "The following graph shows the jitter when the MPEG file is accessed under different types of network settings" [P12].
  2. Plain reading with a direction: "The Jitter for local access is less than access over network." [P12].
  3. Consistency check: "These results were consistent for two different MPEG files" [P12].
  4. Second figure reread: "However, if we see the histogram above, we see that..." [P13].
  5. Section summary: "Hence, the effect of JIT on jitter is quite consistent." [P23].
  - Second example: "For each MPEG file, the frame rate almost doubled when JIT was turned on, as seen from the following histograms." [P21], then "The left side histograms have JIT on and the right side has JIT off." [P21].
- Every distinct format used for numbers (each once):
  - Two-decimal frame rate with unit: "Genesisp.mpg 21.69 frames/sec." [P15]
  - Whole percent, relative: "shows 5% improvement for the frame rate and 25% less jitter" [P24]
  - Ratio in words: "the increase in performance has been twice what we had achieved before" [P13]
  - Doubling in words: "the frame rate almost doubled" [P21]
  - Qualitative size, no test: "Each showed a significant improvement in performance by the same scale." [P21]
  - Run-in figure label, fragment with period: "Test I : Varying the distance between the client and server." [P12]
  - Jitter defined by a statistic, no M or SD given: "Jitter (Measured as the standard deviation in" [P19] (cut off in the text).
- Tense, person and hedging: past for what was done and found, present for figure reading. "we" for the team, "our" for its tests. No participants or users; the actors are the client and the server. Lead-in before a number ("The following histograms make it evident that..."); direction or conclusion after it ("...with JIT on", "We can safely conclude..."). Hedges are few and sit on open questions: "seems" [P18], "unclear" [P16], "we suspect" [P24].
- Number load: headline values live in prose (percents, frame rates in a run); the rest sits in histograms and graphs referenced but not shown. A typical results sentence carries 0-2 numbers. Most number-dense prose: "The server was a Pentium MMX @ 233 MHz PC with 64MB of RAM" [P5].

## C. Characteristic words
1. "we" (very frequent; "we used", "we designed", "we noticed").
2. "our" (frequent; "our first task", "our final variable").
3. "Clearly," as a conclusion opener: "Clearly, the jitter is less with JIT turned on." [P22].
4. "Hence," / "Hence we concluded" for a short causal step: "Hence we concluded that Borland’s JIT was not working" [P17].
5. "So" to justify a design: "So we designed different network setups" [P6].
6. "However," for a gap: "However, there is still a lot of work that needs to be done" [P1].
7. "Although" for a concession: "Although the client was written in Java" [P4].
8. "Since" for cause: "Since the client and server are at remote locations" [P3].
9. "shall" as future: "We shall discuss this in detail in the next section." [P9].
10. "substantial" as the size word: "a substantial performance increase" [P9].
11. "The following" as the figure lead-in: "The following histogram shows these results." [P10].
12. "seems" as a hedge: "It seems that the JIT is still on in the older versions." [P18].
13. "possible" as a hedge: "This is just a possible hypothesis" [P16].
14. "unclear" as a hedge: "So it is unclear that whether the type of frame is responsible" [P16].
15. "quite" as an intensifier: "is quite consistent" [P23].
16. "a lot of work" as the gap phrase: "A lot of work needs to be done on this issue" [P16].
17. "as far as" as a scope phrase: "as far as multimedia performance is concerned" [P1].
18. "i.e." inline definition: "the reflection of delay i.e. the frame inter-arrival time" [P3].
19. "etc" in lists, no Oxford comma: "JBuilder, TYA etc." [P25].
20. "Basically," as a plain opener: "Basically, the write once - run anywhere nature of Java" [P1].

## D. Against the reference profiles
- Mean sentence length | matches advisor (rough) | many 20-25 word sentences, e.g. the 25-word "Since the client..." [P3]; no count run
- Short sentences (share) | matches student (rough) | short claims recur: "We restrict our definition of multimedia to video only." [P3]; about 1 in 5
- Paragraph | matches neither | long: P3 about 15 sentences; P1 about 190 words; P9 only 3 sentences
- One-sentence paragraphs | matches neither | none, except the fragment "Jitter (Measured as the standard deviation in" [P19]
- "we" per 1k words | matches neither | very frequent (rough, by eye, well above 3.26 per 1k)
- "our" per 1k words | matches student (rough) | "our approach that talks about our test strategy" [P3]
- Past-tense verb share | matches student (rough) | results mostly past: "We could not find any difference..." [P8]
- Related work tense | matches neither | mixed: "Claypool et al. designed" (past), "point out" (present) [P4]
- Own earlier work | matches advisor | third person: "Claypool et al. designed a client-server..." [P4]
- Hedges per 1k | matches neither (rough) | under 12 per 1k; "seems", "possible", "unclear", "suspect" once or twice each
- Subordinator- and transition-initial sentences | matches advisor (rough) | "Although", "Since" and "However,", "Hence,", "Clearly," open several each
- "since" per 1k | matches advisor | 2 uses in about 2,400 words [P3], [P16]
- "while" per 1k | matches neither | 0 uses
- Citation rate per 1k | matches neither | about 4-5 markers total; "[1]" three times in P4
- Oxford comma share | matches neither | 0 serial commas: "Frame Rate, Delay and Jitter are critical parameters" [P3]
- Spaced units per 1k | matches advisor (rough) | "233 MHz", "300 MHz", "frames/sec"; "64MB" unspaced
- "ms" / "milliseconds" per 1k | matches advisor (rough) | 0 "ms"; "milliseconds" once [P4], about 0.4 per 1k
- Decimals per 1k | matches advisor (rough) | "21.69", "25.02" [P15]; version decimals too; about 3 per 1k
- Headline N | matches student | count spelled out, no numerals: "Our sample set consisted of four mpg files" [P14]
- Person noun | matches neither | no "users" or "participants"; "the client" and "the server" act
- Descriptives (M, SD) | matches neither | none; raw frame rates and percents only
- Effect sizes | matches neither | none; only "significant improvement" [P21]
- Caption style | matches student | run-in fragment with final period: "Test I : Varying the distance..." [P12]
- Definition before use | matches advisor | separate sentence: "Frame Rate is the number of frames displayed per second." [P3]
- Conclusion future work | matches advisor | "We would also like to try..." [P25]; "Other variables can be..." [P25]
- Roadmap | matches neither | one sentence, colon and comma list, not semicolons [P3]
- Method sentence about the design | matches student | "So we designed different network setups..." [P6]
- Nominalizations per 1k | matches advisor (rough) | heavy: "the presence of jitter" [P3], "performance degradation" [P4]

## E. If a writer with the student's habits imitated this paper
1. Adds the Oxford comma. This paper writes "Frame Rate, Delay and Jitter" [P3] and "such as using UDP, RMI or CORBA" [P25], no comma before the last item.
2. Abbreviates units and writes "ms". This paper spells out "in milliseconds" [P4] and never writes "ms"; units are mixed ("233 MHz" spaced, "64MB" not).
3. Adds M, SD and effect sizes to each comparison. This paper reports raw frame rates and whole percents: "There is 100% improvement in the frame rate and 25% decrease in jitter with JIT on." [P24].
4. Hedges every claim. This paper is firm on JIT ("We can safely conclude that JIT significantly improves...") [P24] and hedges only the open questions ("This is just a possible hypothesis") [P16].
5. Writes "participants" or "users". This paper has no human subjects; "The client did not require any change" [P5].
6. Opens future work with "Future work could...". This paper leads with "We would also like to try..." [P25].
7. Splits long paragraphs into one claim each. This paper keeps multi-claim paragraphs (P3 about 15 sentences).
8. Writes polished "Figure" captions. This paper uses run-in labels with a colon and a fragment: "Test IV : Toggling the JIT on and off :" [P23].

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists):
  1. substantial (for "big"): "We noticed a substantial performance increase" [P9]
  2. tremendously (for "greatly"): "Java has been growing tremendously as a language" [P1]
  3. implications (for "effects"): "have implications on multimedia performance" [P1]
  4. degradation (for "slowdown"): "any performance degradation on the server side" [P4]
  5. pinpoint (for "find"): "We have not been able to pinpoint the cause" [P13]
  6. irrespective of (for "regardless of"): "irrespective of the distance between the client and the server" [P12]
  7. passable (for "acceptable"): "it is passable to have a few lost frames" [P3]
  8. tolerable (for "acceptable"): "the presence of jitter is not tolerable" [P3]
  9. evident (for "clear"): "make it evident that Java still lags" [P15]
  10. probe (for "test"): "We still need to probe the proposed setup" [P13]
  11. furnish (for "report"): "cannot furnish the results that we obtained" [P13]
  12. hierarchical manner (for "in order"): "in the following hierarchical manner" [P6]
  13. contender (for "competitor"): "a very serious contender for developing multimedia-streaming applications" [P2]
  14. crack down (for "work out"): "to crack down the real variables involved" [P16]
  15. inherent (for "built-in"): "its inherent features like JIT" [P1]
- Nominal style (verbatim):
  1. "the presence of jitter" [P3]
  2. "performance degradation on the server side" [P4]
  3. "a classification of the types of frames" [P14]
  4. "the variation in the interarrival delay" [P13]
  5. "the variance in this delay" [P3]
  6. "the difference in performance" [P8]
  7. "the reflection of delay" [P3]
  8. "improvement in the performance" [P17]
- Plain spots:
  1. "We also encountered a minor problem whereby we had to change the monitor for the Linux box." [P13]
  2. "Looking at the numbers, we suspect that it was always on." [P24]
  3. "Static videos are like news clips or interviews" [P7]
- Verbs:
  - (a) What the study or authors do, top 10: use, test, design, perform, measure, toggle, switch, port, present, evaluate.
  - (b) What the data show, top 10: show, find, notice, see, depict, suggest, follow, reduce, lag, improve.
  - Four typical, one quote each: "use" ("we used the “normal setup”" [P7]); "show" ("The following graph shows the jitter..." [P12]); "notice" ("We noticed a substantial performance increase..." [P9]); "find" ("We could not find any difference..." [P8]).
- One-sentence fingerprint (verbatim, 25 words or fewer each):
  1. "Java doesn’t use pointers, which are a major source of bugs and security leaks in C or C++." [P2]
  2. "Since the client and server are at remote locations, hence we use the reflection of delay i.e. the frame inter-arrival time to measure the delay." [P3] (exactly 25 words)
  3. "Clearly, the jitter is less with JIT turned on." [P22]
  4. "So it is unclear that whether the type of frame is responsible for all these results." [P16]
  5. "Hence, the effect of JIT on jitter is quite consistent." [P23]
