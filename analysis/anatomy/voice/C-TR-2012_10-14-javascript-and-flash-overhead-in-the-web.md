# Voice: JavaScript and Flash Overhead in the Web Browser Sandbox (C-TR-2012_10-14-javascript-and-flash-overhead-in-the-web)
claypool_lab | 2012 | Technical Report WPI-CS-TR-10-14

Counts below are rough (about 75 sentences and about 1,500 words of body text; captions and headings excluded).

## A. Section by section

Sections present: Front (P1, P2, P8, filed as introduction), technique descriptions 1.1 to 1.4 (P3 to P7), Experiment Design and Methodology (P9 to P14), Results 4.1 to 4.3 (P15 to P18), Conclusion and Future Work (P19 to P21). Absent: abstract, related work, discussion, limitations (no such headings). P7 and P8 sit physically under heading 1.4 but are read here as background and introduction.

### Introduction (Front: P1, P2, P8)
- Moves in order:
  - Method anchor: P1 borrows the sandbox method from [1] and says what it will estimate.
  - Aim: P1 says the report measures overhead "to establish a baseline for later work" [P1].
  - Inventory: P2 counts the techniques and splits them into explicit and implicit.
  - Pointer: P2 defers detail to [1] inside the same sentence as the roadmap.
  - Aim restated: P8 names the comparison (JavaScript and Flash against a C "ground truth").
- Sentence shapes: openings "We use the Web browser" [P1], "There are four measurement techniques" [P2], "In this report, we compare" [P8]. Present tense for what the report does. Active; "we" or "this report" as actor. Two to three sentences per paragraph, about 20 to 45 words each paragraph. Numbers as words ("four", "two").
- Templates:
  - "We use the {method} from [1] to estimate {metric}."
  - "In this report, we measure {overhead} of using {methods} to establish a baseline for {goal}."
  - "There are {n} {techniques} we use, {k} {type} and {m} {type2}."
- Quotes: "We use the Web browser sandbox methodology from [1]" [P1]; "There are four measurement techniques we use, two explicit and two implicit." [P2]; "to establish a baseline for later work" [P1].

### Background: the four techniques (1.1 to 1.4: P3 to P7)
- Moves in order:
  - Definition: P3 defines the XHR method as timing a GET or PUT of a known URL.
  - Mechanism: P4 walks through the DOM timing, start event to "onload" event.
  - Why it matters: P4 says the method reaches any server, not only the origin.
  - Constraint: P5 and P6 state what each method cannot do, then how the policy file works around it.
  - Trick: P6 explains the timing trick (time an exception) as the measurement.
  - Theory: P7 places the overhead between the packet layers and lists the factors.
- Sentence shapes: openings "The explicit technique for JavaScript" [P3], "This technique is implicit because" [P4], "Flash is restricted by" [P6], "In network communication, a client" [P7]. Present tense throughout. Mostly active with "this technique" or "we" as actor; one passive "is restricted by" [P6]. Longer paragraphs (P6 has six sentences). No numbers in this block. Parentheses rare (one, in P7).
- Templates:
  - "The {explicit} technique for {language} is to {action} and record the duration of {process}."
  - "This technique can only be used with {objects} obtained from {source}."
  - "We use this mechanism to measure {metric} for {object} from {server}."
- Quotes: "This technique can only be used with objects obtained from the origin server." [P5]; "It is of particular interest to our project because it can be used in conjunction with known objects" [P4]; "We use this mechanism to measure the download time for an object from an arbitrary server" [P6].

### Methodology and system (Experiment Design P9; Methodology P10 to P11; tests 3.1 to 3.3: P12 to P14)
- Moves in order:
  - Setup: P9 describes the emulated residential link and the three browsers.
  - Pointer: P9 sends the reader to the hardware table ("Table 1 shows...").
  - Test matrix: P10 lists the three tests and which methods apply to each.
  - Baseline: P11 introduces the C program as the reference, with a reason for its design.
  - Download protocol: P12 gives the size range, order, cache clearing, repeats and statistics.
  - Upload protocol: P13 is a shorthand back-reference ("Same as the download test").
  - Jitter protocol: P14 gives the object size, the reason for it, and the run count.
- Sentence shapes: openings "We set up environments" [P9], "Only the XHR and URL" [P10], "We compared our result" [P11], "We chose a range of object sizes" [P12], "Same as the download test" [P13], "In this test, we download" [P14]. Past tense for procedure actually done ("We downloaded objects of each size once" [P12]); present for setup and design ("The code works on the transport layer" [P11]). Active, first person. Sentences medium to long, 15 to 30 words. Numbers dense (sizes, repeats, rates).
- Templates:
  - "We set up {environments} to control {factor} and compare {predicted} to {actual} over {range}."
  - "We chose a range of object sizes from {low} to {high}."
  - "We repeated this approach {n} times for each {unit}, each {unit}, and each {unit}."
  - "Same as the {earlier} test, we {action} {object}."
- Quotes: "We set up environments to control bandwidth and delay" [P9]; "This approach caused the cache to be cleaned each time" [P12]; "Only the XHR and URL techniques can be used to upload objects to a server." [P10].

### Results (4.1: P15; 4.2: P16; 4.3: P17 to P18)
- Moves in order:
  - Figure map: P15 names the figures by OS and machine before the reading.
  - Averaging rule: P15 "For consistency, all results are shown in terms of median values."
  - Robustness check: P15 gives the mean-median gap as "about 6%" of the median.
  - Axis definition: P15 and P17 define both axes inside the figure paragraph.
  - Reading: P15 gives the pattern, with "As can be seen," before a browser or method comparison.
  - Exception: P15 names the file size where one OS behaves differently.
  - Missing data: P16 drops a whole OS and gives the reason ("experienced difficulties").
  - Jitter verdict: P18 states one general result in a single sentence.
- Sentence shapes: openings "Figures 2 – 5 show" [P15], "As can be seen," [P15], "As previously mentioned," [P16], "The Y axis is" [P15], "In general, the JavaScript" [P18]. Present tense for what figures show; past only for own actions in the run. Subject is "the JavaScript methods" or "we". Parenthetical glosses used once ("(incur less overhead)" [P15]). Paragraph P15 runs to eight sentences.
- Templates:
  - "Figures {a} – {b} show the median of {metric} for {condition}."
  - "The Y axis is the median {metric} of {n} runs for each {unit}."
  - "As can be seen, in {OS} the {methodA} methods outperform the {methodB} methods."
  - "{Method} is the best for being closest to the ground truth, although {exception}."
- Quotes: "As can be seen, in Windows 7 the JavaScript methods outperform" [P15]; "In Ubuntu we generally see more consistent performance except on files larger than 100KB" [P15]; "We did not include results from the Ubuntu machines as we experienced difficulties" [P16].

### Conclusion and future work (P19 to P21)
- Moves in order:
  - Restatement: P19 restates the method ("In this work we systematically measure the overhead").
  - Verdict: P19 says the methods "largely provide accurate measurements".
  - Ranking claim: P20 gives the overall order (JavaScript over Flash).
  - Per-metric finding: P20 names the best method for each metric.
  - Caveat: P20 concedes Flash can be close to ground truth but does not beat XHR.
  - Plan: P21 has one future-work sentence ("We plan to") tied to the Web site.
  - Stake: P21 says why the arbitrary-server methods matter.
- Sentence shapes: openings "In this work we systematically measure" [P19], "Our results showed that" [P20], "We saw that JavaScript XHR" [P20], "We plan to these results" [P21]. Past for findings ("showed", "saw"); present for claims about the methods. Hedges "generally", "largely", "can be close to". No "Future work could" sentence.
- Templates:
  - "Our results showed that {methodA} generally give better results than {methodB}."
  - "We saw that {method} is closest to the ground truth for measuring {metric}."
  - "{Method} can be close to the ground truth for {metric}, but they do not outperform {best}."
  - "We plan to {use results} as a basis for {goal}."
- Quotes: "Our results showed that JavaScript methods generally give better results than Flash methods." [P20]; "these sandbox methods largely provide accurate measurements of the network performance" [P19]; "We plan to these results as a basis for providing estimates of application-level to users" [P21].

## B. Results reporting

- Bringing in a figure, step by step:
  - Step 1, figure numbers and content in one sentence: "Figures 2 – 5 show the median of the download throughput for the Ubuntu operating system on the two machines" [P15].
  - Step 2, axes defined next: "The Y axis is the median throughput of the five runs for each object size" [P15].
  - Step 3, the pattern, with a comparison: "As can be seen, in Windows 7 the JavaScript methods outperform" [P15].
  - Step 4, exception: "In Ubuntu we generally see more consistent performance except on files larger than 100KB" [P15].
  - Second example (CDF, jitter): "The Y axis is the cumulative distribution of the 50 round-trip time measurements to the server" [P17].
- Formats for statistics and numbers (each once):
  - Median only, no spread in prose: "all results are shown in terms of median values" [P15].
  - Percent gap, hedged: "about 6% of the reported median" [P15].
  - Magnitude, hedged: "within a few percent of the corresponding median value" [P15].
  - Figure ranges, mixed styles: "Figures 2 – 5" [P15] and "Figures 6 to 11" [P15], caption "Figure 6 – 11."
  - Units, mixed spacing: "1 Mb/s download and 256 Kb/s upload with 50msec delay" [P9]; "1KB object" [P14].
  - Counts, word or numeral: "four methods", "five runs", "11 object sizes", "50 times".
  - No M(SD), no p-values, no effect sizes anywhere in the prose.
- Tense, person, hedging: results prose is present ("show", "see", "outperform"). First person for observations ("We can see better performance for all methods in Chrome" [P15]). Past only for own actions ("we experienced difficulties" [P16]). Hedges wrap numbers: "are generally within a few percent of the corresponding median value" [P15]. Before the number, a condition or a hedge; after the number, "about" or "reported".
- Number load: values live in figures, not prose. Prose gives no throughput, latency or p values. A typical results sentence carries one or two numerals (figure numbers, OS name, run count). About 2 numerals per 100 words, rough.
- Most number-dense prose sentence (methods, but the densest in the paper): "1 Mb/s download and 256 Kb/s upload with 50msec delay." [P9] (three values in nine words).

## C. Characteristic words

1. can be used to: "This technique can be used to GET or PUT an object" [P3]
2. in conjunction with: "can be used in conjunction with known objects" [P4]
3. As can be seen: "As can be seen, in Windows 7 the JavaScript methods outperform" [P15]
4. As previously mentioned: "As previously mentioned, we only have two methods" [P16]
5. In general: "In general, the JavaScript methods are the best" [P18]
6. generally: "Our results showed that JavaScript methods generally give better results" [P20]
7. largely: "these sandbox methods largely provide accurate measurements" [P19]
8. For consistency: "For consistency, all results are shown in terms of median values." [P15]
9. For each: "For each configuration, we ran the four methods" [P10]
10. Again,: "Again, we see better performance for Chrome" [P16]
11. We found out that: "We found out that this time depends on many factors" [P7]
12. show (reporting verb for figures): "Figures 2 – 5 show the median of the download throughput" [P15]
13. exhibits: "Internet Explorer exhibits a constant overhead when compared to the baseline" [P18]
14. not just: "not just from the origin server" [P4]
15. rather than: "rather than being restricted to just the origin server" [P21]
16. closest to: "being closest to the ground truth" [P18]
17. In this report / In this work: "In this report, we measure the browser sandbox overhead" [P1]; "In this work we systematically measure" [P19]
18. We want to: "We want to determine the difference of the actual time" [P8]
19. Only the: "Only the XHR and URL techniques can be used to upload objects" [P10]
20. Same as: "Same as the download test, we chose a range of object sizes" [P13]

## D. Against the reference profiles

- Mean sentence length | matches student | rough, about 20 words per sentence across about 75 sentences
- Short sentences (share) | matches advisor | rough, about 6 of 75 under 12 words (about 8%)
- Paragraph | matches neither | about 3.5 sentences per paragraph; P15 alone has eight
- One-sentence paragraphs | matches neither | 1 of 21 paragraphs (P18), about 5%
- "we" per 1k words | matches neither | far above both profiles (rough, about 25 per 1k)
- "our" per 1k words | matches advisor | about 4 per 1k, e.g. "using our C code" [P16]
- Past-tense verb share | matches student | rough; procedure in past, e.g. "We downloaded objects of each size once" [P12]
- Present-tense verb share | matches advisor | intro, setup and results in present, e.g. "Figures 2 – 5 show" [P15]
- Own earlier work | matches student | passive, "Web browser sandbox methods introduced in previous work" [P19]
- Hedges per 1k | matches neither | about 6 per 1k ("generally" x3, "largely", "may"), below both
- Subordinator-initial sentences | matches advisor | about 7 of 75 (about 9%), e.g. "When trying to retrieve a file" [P6]
- Transition-initial sentences | matches advisor | about 4 of 75, e.g. "Again, we see better performance" [P16]
- "since" per 1k | matches student | none
- "while" per 1k | matches neither | none, below both
- Citation rate per 1k | matches neither | [1] twice in about 1,500 words, well below both
- Oxford comma share | matches advisor | 4 of 6 serial lists, e.g. "operating system, method (JavaScript or Flash), and hardware" [P7]
- Spaced units per 1k | matches advisor | mixed; "1 KB", "1 Mb/s" spaced; "50msec", "1MB", "100KB" unspaced
- "ms" per 1k / "milliseconds" per 1k | matches neither | no "ms"; "msec" once [P9]; "milliseconds" once [P17]
- Decimals per 1k | matches neither | none
- Person noun | matches advisor | "users" once: "estimates of application-level to users" [P21]
- Descriptives | matches neither | medians only; "average, median, and standard deviation" computed [P12], not reported as M(SD)
- Effect sizes | matches advisor | none
- Caption style | matches advisor | "Figure 1. Experiment Setup", "Table 1. Machines Specifications"; noun phrases, no final period
- Definition before use | matches student | axes defined inside the figure paragraph, "The Y axis is the median throughput" [P15]
- Conclusion future work | matches neither | "We plan to" [P21]; no "Future work could" or "Our future work is to"
- Roadmap | matches neither | one sentence, no semicolon-joined list: "Brief descriptions of these techniques are given in the following" [P2]
- Method sentence about the design | matches advisor | "We use the Web browser sandbox methodology from [1] to estimate" [P1]
- Numbers per 100 words | matches neither | about 2 per 100 words, below both

## E. If a writer with the student's habits imitated this paper

1. Would report M(SD) and dz with Bonferroni. This paper reports only medians in prose, even though "average, median, and standard deviation" were computed [P12]. Use medians and point to figures.
2. Would write "we designed and executed a user study". This paper opens the method with "We use the Web browser sandbox methodology from [1] to estimate" [P1]: a cited method, then the goal.
3. Would write "players" or "participants" for the people in the study. This paper's one person noun is "users" [P21].
4. Would write "25 ms" throughout. This paper mixes "50msec", "1MB", "1KB" with "1 KB" and "256 Kb/s". Pick one rule per paper, and do not default to spaced ms.
5. Would avoid sentence openers with subordinators. This paper opens about 9% of sentences that way: "As can be seen," [P15]; "If not, an exception will be thrown" [P6]. Use them for figure reading.
6. Would hedge with "appears" or "seems" and add "may". This paper hedges with "generally" and "largely" and states the winner flatly: "JavaScript XHR is closest to the ground truth" [P20].
7. Would write "Future work could ...". This paper writes "We plan to these results as a basis for providing estimates" [P21], with a stated use case, and no list of future directions.
8. Would write decimals and precise percentages (for example 5.9 per 1k). This paper uses integers and "about 6%" [P15], and "a few percent" when it is not sure.

## F. Register and word choice

Academic vocabulary (formal word where a plainer one exists):
- methodology, where "method" is enough: "We use the Web browser sandbox methodology from [1]" [P1]
- establish a baseline, for "set": "to establish a baseline for later work" [P1]
- in conjunction with, for "with": "can be used in conjunction with known objects" [P4]
- indirectly, for "not directly": "it indirectly measures the download time of the object" [P4]
- signified by, for "marked by": "signified by the execution of the JavaScript" [P4]
- mechanism, for "method": "We use this mechanism to measure the download time" [P6]
- minimize, for "reduce": "designed to minimize any overhead that may be caused" [P11]
- exhibits, for "shows": "Internet Explorer exhibits a constant overhead" [P18]
- outperform, for "beat": "JavaScript methods outperform (incur less overhead) than" [P15]
- retrieving, for "getting": "to make sure that the browsers are retrieving the objects" [P12]
- of particular interest, for "interesting": "It is of particular interest to our project" [P4]
- particularly attractive, for "useful": "are particularly attractive as they allow us" [P21]
- largely, for "mostly": "these sandbox methods largely provide accurate measurements" [P19]
- For consistency, for "To be consistent": "For consistency, all results are shown in terms of median values" [P15]
- approach, for "way": "This approach caused the cache to be cleaned each time" [P12]

Nominal style (noun-heavy phrases built on nominalizations):
- "four measurement techniques" [P2]
- "For each configuration" [P10]
- "the difference of the actual time" [P8]
- "compare the predicted performance times to actual times" [P9]
- "accurate measurements of the network performance" [P19]
- "the cumulative distribution of the 50 round-trip time measurements" [P17]
- "the largest discrepancy between mean and median" [P15]
- "This limitation can be changed by placing a policy file" [P6]

Plain spots (deliberately conversational or simple):
- "We found out that this time depends on many factors" [P7]
- "to make sure that it would be carried in one IP packet" [P14]
- "After downloading the 1MB object we restarted the browser" [P12]

Verbs:
- (a) What the study or authors do, top 10: use, measure, compare, record, choose, repeat, run, calculate, write, establish. Typical quotes: "We use the Web browser sandbox methodology" [P1]; "In this report, we measure the browser sandbox overhead" [P1]; "We record the start time" [P4]; "We chose a range of object sizes" [P12].
- (b) What the data show, top 10: show, outperform, see, exhibit, produce, give, provide, be close to, be the best, showed. Typical quotes: "Figures 2 – 5 show the median of the download throughput" [P15]; "JavaScript methods outperform (incur less overhead) than" [P15]; "We can see better performance for all methods in Chrome" [P15]; "JavaScript DOM produces constant results for round-trip time" [P20].

One-sentence fingerprint (five sentences that identify this author):
1. "We want to determine the difference of the actual time and the one that is obtained by a Web browser." [P8]
2. "It is of particular interest to our project because it can be used in conjunction with known objects" [P4]
3. "As can be seen, in Windows 7 the JavaScript methods outperform (incur less overhead) than the Flash methods" [P15]
4. "This technique is implicit because it indirectly measures the download time of the object." [P4]
5. "We found out that this time depends on many factors including web browser type and version" [P7]
