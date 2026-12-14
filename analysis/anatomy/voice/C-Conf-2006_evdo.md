# Voice: Characterization by Measurement of a CDMA 1x EVDO Network (C-Conf-2006_evdo)
claypool_first | 2006 | Proceedings of the Wireless Internet Conference (WICON), Conference

Counts below are rough (about N of M) from one close read of about 65 paragraphs. Quotes are verbatim and 25 words or fewer. Paragraph IDs are [P#].

## A. Section by section

### Abstract
- Moves in order:
  - Context: cellular networks now carry email, web, VoIP, games and video [P1].
  - Gap: few measurement studies of the latest EVDO protocol, for the three application classes [P1].
  - Method: one-line statement of what was measured, with the tools listed [P1].
  - Findings: one sentence per application class, ending on the verdict [P1].
- Sentence shapes: 6 sentences, all declarative. Openers are "Cellular networks are increasingly...", "While there have been...", "This paper provides...", "A week's worth of active measurement data reveals...". Mostly present tense. "This paper" is the actor. No "we". Sentences run 20 to 40 words.
- Templates:
  - "{Subject} are increasingly {verb}ing {traffic}, including {app list}."
  - "While there have been some studies {verb}ing {metric}, there has been few {studies} focusing on {new thing}."
  - "This paper provides a measurement-based characterization of {system}, using measures of {metrics}."
  - "A week's worth of active measurement data reveals {result} satisfactory for {apps}, but {result2} too high for {apps2}."
- Quotes:
  - "This paper provides a measurement-based characterization of an EVDO network" [P1]
  - "there has been few measurement studies focusing on the latest Evolution-Data Optimized (EVDO) cellular protocol" [P1]
  - "A week's worth of active measurement data reveals throughputs satisfactory for Email and Web browsing" [P1]

### Introduction (includes 2.1 CDMA and EVDO and 2.2 Bandwidth Estimation)
- Moves in order:
  - Motivation: the market for mobile Internet and streaming, with a citation to the commercial interest [P2].
  - Problem: new networking challenges for video, with bitrate numbers for 1xRTT against a typical stored video [P3].
  - Candidate solution: EVDO, with its advertised bandwidth range and the countries that adopted it [P4].
  - Background hook: how streaming adapts quality and estimates bandwidth [P5].
  - Prior work and gap: theory and simulation, then measurement studies that missed latency and bandwidth estimation [P6].
  - Scope: the three application classes, the tools, and the one-week design [P7].
  - Preview of results: one paragraph of headline numbers, then a one-line verdict per class [P9].
  - Roadmap: one sentence, semicolon-joined, one clause per section [P10].
  - Background subsections: a neutral explanatory paragraph per topic, cited [P11, P12, P14, P18, P19].
- Sentence shapes: long, 25 to 45 words, with parenthetical glosses and acronyms expanded in place. Openers are "Cellular networks are increasingly used...", "The advent of the third generation (3G) networks has provided...", "However, round-trip times (nearly 200 milliseconds) are still prohibitive...". Present tense for general facts ("is", "allows", "specifies"). Past perfect and present perfect for prior work ("have used", "have not characterized"). Passive is used for definitions ("is defined as").
- Templates:
  - "{Technology} is {a means of / a standard for} {function}, not by {old way}, but instead by {new way} [{cite}]."
  - "Previous studies of {system} have used {method} with various {parameters} [{cites}]."
  - "Although there have been some measurement studies of {tech} [{cites}], these studies have primarily focused on {X}."
  - "In this paper, the term {term} is used to mean {definition}."
  - "The rest of this paper is laid out as follows: Section 2 provides {x}; Section 3 describes {y}; and Section 5 summarizes {z}."
- Quotes:
  - "Cellular networks are increasingly used to carry Internet traffic" [P2]
  - "Previous studies of CDMA 1x EVDO networks have used theoretical analysis or simulations with various link parameters" [P6]
  - "The rest of this paper is laid out as follows:" [P10]
  - "In this paper, the term bandwidth is used to mean the maximum possible throughput that a link or end-to-end path can deliver." [P14]

### Related work
- absent as a section. Prior work sits in the introduction [P6] and in the bandwidth estimation background [P18] ("first introduced in [5, 12, 13] and improved via various research approaches in tools such as bprobe/cprobe [6]").

### Methodology (3 Methodology, 3.1 to 3.3)
- Moves in order:
  - Purpose: one sentence naming the four measured quantities, with a pointer to the figure [P25].
  - Testbed: the two hosts, one wired and one on EVDO, with specs given in full [P26, P27].
  - Tools: open-source tools, then the custom tool, each in one short paragraph [P28 to P35].
  - Protocol: the test cycle and its timing, as a numbered list inside one sentence [P36].
  - Controls: signal strength fixed and reported, with the out-of-scope item sent to future work [P37].
  - Per-measure procedure: TCP, ICMP, bandwidth, each one paragraph, with the rationale for the choices [P38, P39, P40, P41].
- Sentence shapes: heavily passive, past tense. "Tests were run every thirty minutes for seven days", "The server pauses for one second", "Wget was used to transfer a 20 MB file via FTP". Subject is the thing measured or the tool, not the authors. Causal clauses open with "Since" or "If" ("Since WPI's network infrastructure drops all incoming ICMP traffic, it was necessary to send..." [P39]).
- Templates:
  - "{Tool} was used to {verb} a {size} {file} via {protocol} from {server} to {client}."
  - "{Tests} were run every {interval} for {duration} with all output logged on {host} for later analysis."
  - "Since {constraint}, it was necessary to {workaround} {target}."
  - "The {param} was initially determined by {method}, so a {value} was used to {reason}."
  - "The {design choice} were designed to ascertain the impact of {factor} on {outcome}."
- Quotes:
  - "Tests were run every thirty minutes for seven days with all output logged on Sakura for later analysis." [P36]
  - "Since the intent was not to characterize the performance of the EVDO network under alternate wireless conditions (this is left as future work)" [P37]
  - "The different packet sizes were designed to ascertain the impact of packet size on bandwidth estimation results." [P40]

### Results or analysis (4 Analysis, 4.1 to 4.4)
- Moves in order:
  - Scope of the analysis: the days chosen and the reason they stand in for the week [P42].
  - Per-measure block, in this order: setup sentence, then the figure reading, then a "Impact." paragraph [P43 to P48], [P49 to P54], [P55 to P59].
  - Figure reading: "Figure N shows / indicates / depicts ..." followed by the axes and what to look for [P44, P53].
  - Specific values: two or three concrete readings of time points or values, to illustrate the pattern [P47, P50].
  - Comparison: weekday against weekend, one sentence per comparison [P46, P48, P52].
  - Impact paragraph: a run-in label "Impact." then what the number means for the application class [P48, P54, P59].
  - Summary: one table, then a closing paragraph about FEC and retransmissions [P60].
- Sentence shapes: a mix of past ("was measured", "were sent") and present for what the figure shows ("indicates", "shows", "suggests"). Subjects are figures, results and the network ("the network effectively has more available capacity"), not "we". The sentence after a figure reference is usually a claim about the pattern.
- Templates:
  - "The {shape} in Figure {n} indicates that {metric} is {adjective} throughout the day."
  - "There is no visual-apparent {metric} pattern over the course of the day, and no visual correlation between {x} and {y}."
  - "{Metric} {verb}ed {value} {unit} {when}, but was followed by a drop to {value2} {unit2} at {time}."
  - "{Condition A} has {higher / slightly higher} {metric} than does {condition B}, most likely because {cause}."
  - "Impact. {Metric} have the largest impact on {app class} that require {property}."
- Quotes:
  - "The relatively steep shape with a small horizontal spread in throughput in Figure 3 indicates that the TCP bitrates are fairly consistent throughout the day." [P44]
  - "There is no visual-apparent throughput pattern over the course of the day, and no visual correlation between the average throughput and the time of day." [P47]
  - "Impact. Round-trip times have the largest impact on interactive applications that require low-latency to be responsive to user input." [P54]

### Discussion
- absent as a section. The "Impact." paragraphs at the end of 4.1, 4.2 and 4.3 do the discussion work in-line [P48, P54, P59].

### Limitations
- absent as a section. Scope limits appear in-line, with a pointer to future work: "(this is left as future work)" [P37], and "The study was for Sprint's EVDO network" [P63]. No limitation paragraph.

### Conclusion and future work (4.4 Summary; Conclusions)
- Moves in order:
  - Summary table: "Table 1 summarizes ..." then the one-line verdict per metric [P60].
  - Recap of the application classes and their needs [P61].
  - Restatement of contribution and design: "This paper presents a study ... " [P62].
  - Verdict per class, one sentence each, closing with "Neither ... correlates with time of day" [P62].
  - Future work, as a numbered-by-prose list: competitor networks, GSM networks [P63].
  - Future work, technology: EVDO Revision A and the range of connection conditions and mobility [P64, P65].
- Sentence shapes: present tense for the conclusions ("presents", "suggests", "correlates"). Future work is stated with "There are several areas for future work." and modal "may" or "would". "Measuring the performance of this new standard ... may be useful for gauging..." [P64].
- Templates:
  - "There are several areas for future work."
  - "{Study of X} would provide useful data to more fully characterize {X}."
  - "{Metric} {verb} with {thing}, suggesting {small thing} {is sufficient}."
  - "Neither {metric A}, {metric B}, nor {metric C} correlates with {time variable}."
- Quotes:
  - "Overall, throughputs are adequate for Email and Web browsing" [P62]
  - "Neither throughput, round-trip time, nor bandwidth estimation correlates with time of day or the day of the week." [P62]
  - "Study of EVDO performance over a range of connection conditions would provide useful data" [P65]

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. The setup sentence names the figure and its subject, usually as "Figure 5 shows no visual correlation between time of day and round-trip times" [P50] or "Figure 7 provides the complementary CDF (CCDF)..." [P53].
  2. The axes are defined in the following sentence or inside the figure paragraph: "The x-axis is the round-trip time in milliseconds, and y-axis is the complimentary cumulative distribution" [P53].
  3. The pattern is read in one sentence, then one or two specific points are given with times and values [P47].
  4. A comparison with another day or condition closes the reading [P52].
  5. "Impact." run-in paragraph states what it means for applications [P54].
  Example 1: "Comparing Figures 5 and 6, there is no significant difference in round-trip time performance between weekday and weekend." [P52]
  Example 2: "The median bandwidth estimates are remarkably consistent, appearing as a flat line at 520 Kb/s." [P58]
- Every distinct format used for statistics and numbers (each quoted once):
  - Percent spelled out: "Ninety percent of throughput values for the weekday were below 375 Kb/s" [P44]
  - Percent with symbol: "Approximately 5% of the bandwidth estimates" [P56]
  - Percentile with ordinal: "The 5th percentile is typically at just under 500 Kb/s" [P58]
  - Range in parentheses: "(from 0.3 to 1.0)" [P56]
  - Rate with unit spaced: "about 350 Kb/s" [P9]
  - Spelled-out time unit: "nearly 200 milliseconds" [P9]
  - Clock time, with "am/pm": "at 12:30am" [P50]; "5:30pm" in the Figure 8 caption
  - Dates: "from November 28, 2005 to December 4, 2005" [P42]
  - Dispersion with decimals and a tilde: "approximately 500 Kb/s" with no SD or CI anywhere
  - No means with SD, no effect sizes, no test statistics; medians and percentiles stand in.
- Tense, person and hedging in results: "was" and "were" for what was done, "shows", "indicates" and "suggests" for what the figure says. No "we". Hedges are light and mostly in the impact paragraphs: "probably", "most likely", "possibly", "somewhat", "slightly". Before a number, the paper gives a frame ("For example", "Peaks of around", "for example") and after it, a comparison ("than their weekday counterparts"). Causes are offered as "most likely because..." [P46] and "probably co-incidental with the large round-trip times" [P56].
- Number load:
  - Values live in prose, mostly. Table 1 is the one summary table. Most figures are CDFs or time plots read by description, with values in the text.
  - A typical results sentence carries 2 to 4 numbers (for example, a value, a time, a unit and a comparison). The densest sentence in prose is: "For example, even during the early hours of the weekday an average throughput of 376 Kb/s was reached at 5:30, but was followed by a drop in throughput to 360 Kb/s at 6:00 and down to 328 Kb/s at 6:30." [P47] (about 6 numbers in about 45 words).
  - Count-style numbers spell out small counts ("thirty packet pair trains" [P35], "Ninety percent" [P44]) but use digits for measured quantities ("30 trains of 25 packets" [P40]). Inconsistency is visible: "every thirty minutes" [P36] and "every 30 minutes" [P42] in the same paper.

## C. Characteristic words
Non-topic words and short phrases most characteristic of this paper:
1. "however" (sentence-initial, contrast): "However, round-trip times (nearly 200 milliseconds) are still prohibitive" [P9]
2. "Impact." (run-in label): "Impact. Round-trip times have the largest impact" [P54]
3. "additionally" (sentence-initial): "Additionally, maximum round-trip times of around 1 second have a seriously detrimental effect" [P54]
4. "moreover": "Moreover, the impact of mobility on network characteristics" [P65]
5. "overall": "Overall, throughputs are adequate for Email and Web browsing" [P62]
6. "in general": "In general, the throughputs measured (about 350 Kb/s)" [P9]
7. "remarkably" (intensifier): "The bandwidth estimates ... are remarkably consistent" [P56]
8. "consistent" (as a judgment on spread): "the TCP bitrates are fairly consistent throughout the day" [P44]
9. "slightly" (small difference): "the weekend has slightly higher average TCP throughputs" [P48]
10. "somewhat" (hedged comparison): "throughputs are somewhat lower than can theoretically be achieved" [P48]
11. "approximately" and "about" (hedged number): "approximately 200 milliseconds" [P50] and "about 500 Kb/s" [P9]
12. "probably" (hedged cause): "probably co-incidental with the large round-trip times" [P56]
13. "most likely because" (hedged cause): "most likely because there are fewer users" [P46]
14. "suggests" and "suggesting" (reporting verb for pattern): "the results suggest that many pairs ... are not needed" [P59]
15. "indicates that" (reporting verb for figure): "indicates that the TCP bitrates are fairly consistent" [P44]
16. "neither ... nor" (summary frame): "Neither throughput, round-trip time, nor bandwidth estimation correlates" [P62]
17. "the rest of this paper is laid out as follows" (roadmap): [P10]
18. "there is no visual correlation" (null reading): "there is no visual correlation between time of day and round-trip times" [P50]
19. "In order to better depict" (purpose frame): [P53]
20. "is left as future work" (scope deferral): "(this is left as future work)" [P37]

## D. Against the reference profiles
Rough counts for this paper only. Matches are only given where the paper has clear evidence.

- Mean sentence length | matches student | sentences sampled run about 15 to 30 words, mean around 21 (rough)
- Short sentences (share) | matches neither | very few sentences under 10 words, most are "Impact." or fragments in captions (below both)
- Paragraph | matches neither | paragraphs are about 60 to 90 words, with some very short footnote-style fragments (rough)
- One-sentence paragraphs | matches neither | extraction creates several one-sentence fragments (footnote and figure-caption text), not a stylistic choice (unclear)
- "we" per 1k words | matches neither | 0 "we" found; the paper says "this paper" and "the study" (below both)
- "our" per 1k words | matches neither | about 3 "our" in total, e.g. "Section 5 summarizes our conclusions" [P10], "For our experiments" [P29] (below both, about 0.8 per 1k)
- Past-tense verb share | matches student | methods and "was measured / were sent" dominate; past share is high in Sections 3 and 4 (rough)
- Present-tense verb share | matches advisor | "This paper provides", "indicates", "suggests" in intro and conclusion (rough)
- Related work tense | matches neither | "Previous studies ... have used" [P6] is present perfect; not simple past ("found") and not simple present ("investigate")
- Own earlier work | skip | no own earlier work cited; own tool is described with "npath is a bandwidth estimation tool created specifically for this project" [P33]
- Hedges per 1k | matches neither | about 25 hedges (probably, most likely, somewhat, slightly, about, approximately, possibly, may), about 6 per 1k (below both)
- Subordinator-initial sentences | matches advisor | about 9 of about 190 sentences ("While", "Although", "Since", "If", "After", "Despite") (rough, about 5%)
- Transition-initial sentences | matches advisor | about 12 of about 190 ("However,", "Moreover,", "Additionally,", "Overall,", "Thus", "Therefore,") (rough, about 6%)
- "since" per 1k | matches neither | 2 "Since" in about 3,800 words, about 0.5 per 1k (between the two)
- "while" per 1k | matches neither | about 5 uses, about 1.3 per 1k (below both)
- Citation rate per 1k | matches advisor | about 30 bracketed citations in about 3,800 words, about 8 per 1k (rough)
- Oxford comma share | matches neither | serial lists with a final "and" comma in about 2 of 5 lists ("Email and Web browsing, Voice over IP and online games, and streaming video" [P61]), otherwise none
- Spaced units ("25 ms") per 1k | matches student | "about 350 Kb/s", "20 MB", "30 minutes", "1 second", "500 Kb/s" (about 50 uses, about 13 per 1k)
- "ms" per 1k / "milliseconds" per 1k | matches neither | "ms" never used; "milliseconds" about 13 uses, about 3 per 1k (above both on the spelled-out form)
- Decimals per 1k | matches neither | about 6 decimals ("2.4 Mb/s" [P4], "0.3 to 1.0" [P56], "1.8 GHz"), about 1.5 per 1k (below both)
- Headline N | matches neither | "After thirty packet pair trains" [P35] spelled, but "The npath tool sent 30 trains" [P40] numerals; no participant headline
- Person noun | matches advisor | "users" for end users: "fewer users on the EVDO network" [P46]; "Internet users" [P2]
- Descriptives | matches neither | medians and percentiles ("median ... same at about 180 milliseconds" [P53]); no M(SD) pairs
- Effect sizes | matches advisor | none; significance is only asserted ("no significant difference" [P52])
- Caption style | matches advisor | noun-phrase captions with no final period: "Figure 1: Packet Dispersion", "Figure 3: Cumulative Distribution of Average Throughput for a Single Day"
- Definition before use | matches student | axes and CCDF defined inside the figure paragraph [P53]; the bandwidth formula is defined in the background, not separately (mixed)
- Conclusion future work | matches neither | "There are several areas for future work." [P63]; no "Future work could" and no "Our future work is to"
- Roadmap | matches advisor | one sentence, semicolon-joined [P10] (same as both)
- Method sentence about the design | matches neither | "Tests were run every thirty minutes for seven days" [P36] is passive, no "we designed" and no "We assess ... via a user study"
- Word length (letters per word) | skip | not measured
- Nominalizations per 1k words | matches advisor | heavy use of "estimation", "characterization", "measurement", "performance", "correlation" (rough, about 40 to 50 per 1k)
- Numbers per 100 words | matches student | digits in measured results ("1200-byte", "1472 bytes", "30 trains of 25 packets") (rough, about 3 to 4 per 100)

## E. If a writer with the student's habits imitated this paper
1. Mistake: writing "we" and "our" throughout (student rate is high). This paper uses "this paper" and "the study", and "our" only about three times [P10, P29]. Fix: write "This paper measures ..." or "the study ..." and keep "our" rare.
2. Mistake: using "milliseconds" in running text and "ms" in tables. The paper spells "milliseconds" in full throughout and never uses "ms" [P9, P50]. Fix: spell out the unit in prose and keep the same form everywhere.
3. Mistake: keeping the student's past-tense reporting in the results with "found" and "showed". This paper uses "shows", "indicates", "suggests" for what the figure says, and reserves the past for what was done [P44, P47]. Fix: report the figure in present tense and the procedure in past.
4. Mistake: giving means with SD and effect sizes with dz. This paper uses medians, percentiles and a CCDF, and asserts significance without a statistic [P53, P58, P52]. Fix: report medians and percentiles, and show the distribution as a figure.
5. Mistake: a "Future work could ..." sentence, or a separate limitations paragraph. This paper states "There are several areas for future work." and names specific competitors and standards [P63, P64]. Fix: name the specific networks and the new standard.
6. Mistake: a hedge-free results paragraph. This paper hedges causes ("most likely because", "probably co-incidental with") and comparisons ("somewhat lower", "slightly higher") [P46, P48, P56]. Fix: hedge the cause and keep the observed difference plain.
7. Mistake: a long chain of "Impact." prose that repeats the number. This paper uses a run-in "Impact." label, then one sentence about the applications the number matters for, with no new data [P54, P59]. Fix: add one "Impact." sentence per measure, tied to the application class.
8. Mistake: writing a figure reading in active voice with the authors as subject ("We observe ..."). This paper opens with the figure or the network as subject ("Figure 5 shows no visual correlation ...", "the network effectively has more available capacity" [P46, P50]). Fix: put the figure or the network in subject position and drop the authors.

## F. Register and word choice
- Academic vocabulary (formal, non-topic words, where a plainer word exists):
  1. "ascertain" (for "find out"): "to ascertain the impact of packet size" [P40]
  2. "purports" (for "claims"): "EVDO purports to support bandwidths ranging from 500 Kb/s" [P4]
  3. "prohibitive" (for "too high"): "round-trip times ... are still prohibitive for highly interactive applications" [P9]
  4. "detrimental" (for "harmful"): "a seriously detrimental effect on interactive application performance" [P54]
  5. "conducive" (for "good for"): "not conducive to these interactive applications" [P62]
  6. "gauge" (for "test"): "in order to gauge the ability of EVDO to support" [P1]
  7. "induce" (for "put"): "induce less load on the network path" [P24]
  8. "lucrative" (for "profitable"): "the potentially lucrative market in streaming video content" [P2]
  9. "prior to" (for "before"): "measured prior to each run" [P37]
  10. "encouraging" (for "good"): "Loss rates are similarly encouraging" [P9]
  11. "oscillating around" (for "hovering near"): "oscillating around the 160 millisecond range" [P50]
  12. "co-incidental" (for "coinciding"): "probably co-incidental with the large round-trip times" [P56]
  13. "laid out as follows" (for "organized as"): "is laid out as follows" [P10]
  14. "elastic nature" (for "adaptive"): "due to its elastic nature" [P62]
  15. "purported" (for "claimed"): "the purported maximum capacity for EVDO networks" [P56]
- Nominal style (noun-heavy phrases built on nominalizations):
  1. "measurement-based characterization of an EVDO network" [P1]
  2. "no visual correlation between time of day and round-trip times" [P50]
  3. "round-trip time performance between weekday and weekend" [P52]
  4. "the complementary cumulative distribution" [P53]
  5. "bandwidth estimation results" [P40]
  6. "the received signal strength of the EVDO card" [P37]
  7. "the impact of mobility on network characteristics" [P65]
  8. "a faster measurement time" [P24]
- Plain spots (deliberately plain):
  1. "Wget was used to transfer a 20 MB file via FTP from Elaine to Sakura." [P31]
  2. "All additional services not required for network connections were turned off" [P27]
  3. "Since WPI's network infrastructure drops all incoming ICMP traffic" [P39]
- Verbs:
  - (a) What the study or authors do: provides, characterize, gauge, measure, estimate, gather, transfer, send, design (as "were designed to ascertain"), log. Typical quotes: "This paper provides a measurement-based characterization" [P1]; "Network characterization is done via ICMP and TCP downloads" [P7]; "npath sent packet trains from Elaine to Sakura" [P40].
  - (b) What the data show: shows, indicates, suggests, reveals, remains, appears, correlates, vary, oscillate. Typical quotes: "Figure 5 shows no visual correlation" [P50]; "indicates that the TCP bitrates are fairly consistent" [P44]; "the results suggest that many pairs" [P59]; "reveals throughputs satisfactory" [P1].
- One-sentence fingerprint (5 sentences, verbatim, 25 words or fewer):
  1. "Loss rates are similarly encouraging, being effectively zero at all times of the day and week." [P9]
  2. "Impact. Round-trip times have the largest impact on interactive applications that require low-latency to be responsive to user input." [P54]
  3. "The bandwidth estimates, each the result of a single packet-pair, are remarkably consistent" [P56]
  4. "Note that the median of the weekday and weekend round-trip time measurements are the same at about 180 milliseconds" [P53]
  5. "Neither throughput, round-trip time, nor bandwidth estimation correlates with time of day or the day of the week." [P62]
