# Voice: Network Performance Evaluation in a Web Browser (C-Conf-2009_hmn-flash)
claypool_lab | 2009 | Proceedings of the 21st IASTED International Conference on Parallel and Distributed Computing and Systems (PDCS)

Reading note: the paper has no related work, discussion or limitations heading. Counts below are rough (the paper has about 63 numbered paragraphs and roughly 230 sentences).

## A. Section by section

### Abstract
- Moves in order:
  - Context: the browser as platform for emerging apps, and the user need [P1].
  - Aim: this work investigates methods for measuring network performance through a browser [P1].
  - Contribution: implicit techniques that reach arbitrary servers and measure jitter [P1].
  - Results: techniques compared against existing ones for download, upload, RTT and jitter [P2].
  - Implication: a customized test and report for multimedia and game sites [P2].
- Sentence shapes: 4 sentences, all declarative. Openings quoted: "The Web browser is increasingly used" [P1]; "This work investigates methods" [P1]; "A focus of the work" [P1]; "The results show that" [P2]. Present tense for the aim and results. Active voice with "this work" and "the results" as subject. Sentences run 20 to 35 words. No parentheses. No numbers.
- Templates:
  - "{Topic} is increasingly used for {emerging applications} such as {examples}." (about 13 words)
  - "This work investigates methods for {measuring X} through {platform}." (about 10 words)
  - "The results show that {technique} can be used to reliably estimate {metric} to {targets}." (about 17 words)
- Quotes:
  - "End users seeking better quality for these applications need methods to ascertain network performance in a simple manner." [P1]
  - "The results show that JavaScript and Flash techniques can be used to reliably estimate client download throughput" [P2]
  - Keyword line: "network measurement, Web browsers." [P3]

### Introduction
- Moves in order:
  - Trend: growth of home bandwidth and emerging apps (streaming, games) [P4].
  - Need: traditional and multimedia apps have different latency and jitter needs [P4].
  - Gap: existing platforms are not representative of user vantage points [P5].
  - Related platform: PlanetLab, NETI@-home, DIMES, DipZoom are described and their limits stated [P5].
  - Project: a user-centred platform (How's My Network) with incentives [P6].
  - Design choice: browser as platform, because installing software is "too big of an impediment" [P7].
  - Challenge: whether the browser has enough capability [P8].
  - Prior work: a signed Java applet study is cited as "related work" in one sentence [P8].
  - Constraint: JavaScript and Flash sandbox limits are listed as a numbered list (1, 2, 3) in one paragraph [P9].
  - Goals: two goals, stated as "First, ..." and "Second, ..." [P10 to P12].
  - Contributions: a quoted block and a numbered list of five items, each one sentence [P13 to P18].
  - Roadmap: one sentence, semicolon-joined, naming Sections 2 to 5 [P19].
- Sentence shapes: long opening paragraphs. Openings quoted: "The increase in network capacity" [P4]; "However, as the use of" [P5]; "As an alternate, we have" [P6]; "Providing appropriate incentives while" [P7]; "Our assumption is that" [P7]; "In this work, we examine" [P9]. Present tense for trends and the paper's own goals; "we have developed" (present perfect) for prior work. Sentence length 20 to 35 words. Two to four sentences per paragraph.
- Templates:
  - "{Trend} has prompted the growth of {new application} such as {examples}." (about 15 words)
  - "{Existing platform} allow {measurements} from {vantage points}, but the platforms provide little {X}." (about 16 words)
  - "Our assumption is that {approach} is too big of an impediment for {users}." (about 15 words)
  - "The remainder of this paper is organized as follows: Section 2 outlines ...; Section 3 describes ...; and Section 5 concludes ..." (roadmap pattern, one sentence)
- Quotes:
  - "Network researchers have means to measure performance from well-known platforms such as PlanetLab" [P5]
  - "Therefore we have chosen to focus on the Web browser as a platform for performance measurement." [P7]
  - "In contrast, we have developed solutions that overcome these limitations." [P11]

### Related work
- Absent as a heading. Related work is folded into the introduction: platform description [P5], commercial speedtest services and their limits [P11], and a sentence on the Java applet study [P8].
- Moves: prior platforms [P5]; commercial services ("speedtest") and what they miss [P11]; "In contrast" contrast sentence closing the comparison [P11].
- Sentence shapes: present tense for the cited work. Quote: "Platforms such as NETI@-home [11], DIMES [10] and DipZoom [14] allow measurements from any node in the Internet" (present tense, citation in brackets). Commercial services "typically use Flash, are available but report only download and upload throughput".
- Templates:
  - "{Service} typically use {technology}, are available, but report only {metrics}." (about 12 words)
  - "However these services do not provide {X} to the {servers} actually being accessed by users." (about 16 words)
- Quotes:
  - "Commercial “speedtest” services [3, 6], which typically use Flash, are available but report only download and upload throughput" [P11]
  - "However these services do not provide measurements to the Web, streaming and game servers actually being accessed by users" [P11]

### Methodology (Sections 2, 2.1 to 2.3)
- Moves in order:
  - Scope: JavaScript and Flash are ubiquitous, with adoption over 95% [P20].
  - Taxonomy: explicit versus implicit methods, defined in one sentence each [P21].
  - Definition before use: "We refer to this family of functions and objects as URLRequest." [P22].
  - Procedure: four phases listed in one long sentence with numbered items [P23].
  - Timing: two timestamps and an RTT method (small object first, then again) [P24].
  - Limitation: same-origin policy restricts explicit methods [P25].
  - Motivation for implicit methods: "If measurement techniques can be developed..." [P26].
  - Implicit method 1 (DOM): three numbered steps [P27].
  - Implicit method 2 (Flash loadPolicyFile): four numbered steps [P28].
  - Cost of implicit methods: harder to implement, error-prone, but able to reach external domains [P29].
  - Jitter: a new section; UDP is unavailable, so TCP with chunks is used [P30 to P36].
- Sentence shapes: a mix of present ("This study focuses on", "Investigation ... enables") and past ("we successfully developed"). Openings quoted: "This study focuses on the capabilities" [P20]; "Both JavaScript and Flash go" [P23]; "By recording two timestamps," [P24]; "An important limitation of XHR and URLRequest is that" [P25]; "Flash provides a similar method" [P28]; "In addition to analyzing" [P30]. Numbered inline steps "1) ...; 2) ...; 3) ..." are common (P23, P27, P28). Passive is used for prior art and standards ("mandated by a W3C standard"). Active "we" for own choices.
- Templates:
  - "{Method} can be {developed/used} to {measure X} through {steps}: 1) {step}; 2) {step}; and 3) {step}." (about 18 words)
  - "{Mechanism} are not as obvious to implement and are more susceptible to {errors} than {alternatives}." (about 17 words)
  - "However, a significant advantage of {A} over {B} is their ability to {do X}." (about 16 words)
- Quotes:
  - "Such objects are commonly used to request data from the server “in the background”" [P22]
  - "These implicit communication mechanisms are not as obvious to implement and are more susceptible to programming errors" [P29]
  - "While browsers have no mechanism for sending or receiving UDP traffic to emulate a streaming UDP protocol" [P31]

### Measurement platform (Section 3)
- Moves in order:
  - System: a Web-based test on a campus server, with script files and an HTML results page [P37].
  - Schedule and tests: repeat every five minutes; sizes (2MB, 1 byte) and the four techniques listed [P38].
  - Long-term goal: a user-facing interpretation of results, stated as a goal, not a result [P38].
  - Jitter platform: client sends timestamps, server combines logs and shows statistics [P40].
- Sentence shapes: present tense for the system ("is implemented", "are served"); "tests are set to repeat" as a passive state. Openings quoted: "As shown in Figure 1, our measurement test system is implemented" [P37]; "For throughput and RTT measurements, tests are set" [P38]; "For jitter tests, the client initiates the request" [P40]. "Browser and Version" is a stray table-like heading [P39].
- Templates:
  - "As shown in Figure {n}, our {system} is implemented as a {type} application {where}." (about 15 words)
  - "{Tests} are set to repeat every {interval} to allow for {benefit}." (about 13 words)
- Quotes:
  - "tests are set to repeat every five minutes" [P38]
  - "A long-term goal of our work is to provide this information" [P38]
  - "After the download process is complete, the client sends a list of timestamps corresponding to these events to the server." [P40]

### Results: controlled tests (Section 4.1)
- Moves in order:
  - Purpose: initial validation against "true" values from non-browser tools [P42].
  - Setup: client location and four browser/OS combinations (Table 2) [P43].
  - Schedule: tests every 12 minutes for three hours, staggered so tests do not overlap [P44].
  - Download: four techniques, four platforms; wget as the baseline; figure reference [P45].
  - Reading the download figure: "Examination of the individual results indicates that ..." then "It is also noteworthy that ..." then a claim about third-party equivalence [P46].
  - Upload: two explicit techniques, 2MB POST; wget with --post-file as baseline [P47].
  - Upload explanation: a TCP window size difference, then "Ongoing work is to better understand these differences." [P48].
  - RTT: four mechanisms against tcpping, which is named as a baseline [P49].
  - RTT reading: "predictably" the lowest; Flash higher than JavaScript; the sum is "within a 20% margin"; conclusion "generally useful" [P50].
- Sentence shapes: past tense for what was done ("were obtained", "was done", "were repeated"); present for what the results show ("indicate", "suggest"). Openings quoted: "Tests were repeated every 12 minutes" [P44]; "Download throughput results were obtained" [P45]; "Examination of the individual results indicates that" [P46]; "The results, while consistent for each technique" [P48]. Passive "Validation was done by using ..." is repeated almost verbatim across P45 and P47. Sentences run 15 to 30 words.
- Templates:
  - "Validation was done by using {tool} to {measure} the same {object} from the {server}." (about 16 words)
  - "The mean results for each method and their 95% confidence intervals are shown in Figure {n}." (about 16 words)
  - "The results, while {consistent} for each {technique}, show {significant} differences between {X}." (about 15 words)
  - "{Technique} reports, on average, higher {metric} than {other technique}." (about 11 words)
- Quotes:
  - "Validation was done by using the wget tool" [P45]
  - "It is also noteworthy that the implicit techniques do not show significant differences" [P46]
  - "However, those results are still within a 20% margin (about 25ms) from the minimum RTT reported by tcpping." [P50]

### Results: open tests (Section 4.2)
- Moves in order:
  - Purpose: after validation, compare methods against each other across real client environments [P51].
  - Recruitment: volunteers via WPI and ISPs; repeat every five minutes; incomplete runs discarded [P52].
  - Sample: counts given inline in one long sentence with parenthetical subcounts [P52].
  - Download reading: slope with confidence interval; "indicating that there are no systematic differences" [P53].
  - Upload reading: one ratio with CI, and a small effect called "slightly higher" [P54].
  - RTT reading: "no significant difference" between mechanisms, then a large JavaScript versus Flash gap as a slope [P55].
  - Third-party hosts: three named servers, chosen for geography; implicit methods only [P56].
  - Explanation: "We suspect that a large part of the discrepancy is caused by a constant overhead" [P57].
- Sentence shapes: past tense for the study ("were invited", "were discarded", "were gathered"); present for the findings ("indicate", "show", "reports"). Openings quoted: "Users were invited to participate in the study" [P52]; "In analyzing results we examined the correlation" [P53]; "The upload throughput comparison" [P54]; "Comparisons between explicit and implicit methods" [P55]. Sentences are long and dense in numbers (see B).
- Templates:
  - "{Figure n} shows the comparison of all {metric} values obtained with {A} and {B}." (about 13 words)
  - "{Result} indicates that for {group} there are no {significant} differences in the {metric}." (about 15 words)
  - "{A} reports {value} on average than {B}, with a best-fit slope of {slope}." (about 14 words)
- Quotes:
  - "The results indicate that for broadband clients, URLRequest upload reports slightly higher upload rates" [P54]
  - "RTT results reported by JavaScript are on average almost 30% lower than by Flash techniques" [P55]
  - "We suspect that a large part of the discrepancy is caused by a constant overhead" [P57]

### Jitter (Section 4.3)
- Moves in order:
  - Setup: a 10KB file in 40 chunks of 250 bytes, spaced 100ms; two conditions [P58].
  - No-interference result: "there is almost no variation in the reception times" [P59].
  - Interference result: "about 30% of packets were delayed, with 15% delayed by over 50ms" [P59].
  - Caveat and value: "The specific results here are not necessarily important, but they show that" [P59].
- Sentence shapes: past for the setup ("was divided", "was performed"); present for results ("show", "indicate"). Quoted opening: "A 10KB file was divided into 40 chunks of 250 bytes" [P58]. The reading of Figures 9 and 10 uses "As the results in Figure 9 show for the no-interference scenario" [P59].
- Templates:
  - "As the results in Figure {n} show for the {condition}, there is almost no {variation} in {quantity}." (about 18 words)
  - "The specific results here are not necessarily important, but they show that {technique} has potential for {use}." (about 18 words)
- Quotes:
  - "The specific results here are not necessarily important, but they show that the jitter measurement technique has potential" [P59]
  - "the results with interference show that about 30% of packets were delayed" [P59]

### Conclusion and future work (Section 5)
- Moves in order:
  - Summary of contributions: "In summary, we developed new implicit techniques" [P60].
  - Finding restated: implicit techniques "perform on par with explicit techniques" [P60].
  - Implication: "which could lead to customized tests and reports" [P60].
  - Jitter restated: "We also developed a technique for measuring delay jitter over TCP" [P60].
  - Comparison across environments: "We found the throughput and RTT measurements within 20% of expected baseline values" [P61].
  - Limit: upload differences mean the techniques are "not generally sufficient" for upload bandwidth [P61].
  - Summary by user type: "For broadband users, all developed techniques perform equally well" [P62].
  - Future work: "There are a number of directions for future work." then two items: more clients; interface with games and videos [P63].
- Sentence shapes: past for the work done ("we developed", "we found"); present for the implication. Openings quoted: "In summary, we developed new implicit techniques" [P60]; "We were also able to compare the performance" [P61]; "For broadband users, all developed techniques perform" [P62]; "There are a number of directions" [P63]. Future-work sentence uses "would" and "can be built upon", not "Future work could".
- Templates:
  - "In summary, we developed {new technique} for {measuring X} that can be used between {A} and {B}." (about 17 words)
  - "{Further work} would provide even stronger validation and may yield a better understanding of {X}." (about 15 words)
  - "There are a number of directions for future work." (fixed, 9 words)
- Quotes:
  - "Further measurements of the techniques with more clients would provide even stronger validation" [P63]
  - "Longer term, this work can be built upon to provide an interface" [P63]
  - "We found that these implicit techniques perform on par with explicit techniques." [P60]

## B. Results reporting
- How a figure or table is brought in and read, step by step:
  1. Introduce the figure in a plain sentence with the figure number last or in a "Figure n shows" pattern. Examples: "The mean results for each method and their 95% confidence intervals are shown in Figure 2." [P45]; "Figure 7 shows there exists a large difference" [P55].
  2. Say what was compared and how it was validated, then give the number. Example: "Figure 5 shows the comparison of all download throughput values obtained with both JavaScript and Flash" [P53] followed by the slope.
  3. Read the figure as a relation between the two sides (equal, higher, lower), then say what the pattern means for the claim. Example: "These results suggest that download throughput to third-party hosts can be determined as accurately as to the origin server." [P46]
  4. Close with a "therefore" style reading, not a restated number: "The results indicate that all techniques are generally useful for determining the RTT." [P50]
- Tables and figures are never discussed in depth in prose. Table 2 is referenced once [P43]. Figures 2 to 10 each get one or two sentences.
- Every distinct format used for statistics and numbers (each quoted once):
  - Slope with CI: "slope of 1.02 +/- 0.07 (95% confidence interval)" [P53]
  - Slope with CI, short: "(1.13 +/- 0.08)" [P54]
  - Percent with parenthetical ms: "within a 20% margin (about 25ms)" [P50]
  - Percent delayed with threshold: "with 15% delayed by over 50ms" [P59]
  - Sample sizes with breakdown: "(1441 download, 731 upload, and 1438 RTT measurements)" [P52]
  - Setup sizes with mixed units: "2MB of data in each case" and "a 1 byte file" [P38]
  - Time with spelled-out number: "for a three-hour period" and "every 12 minutes" [P44]
- Tense, person and hedging in results: past for what the team did and what happened in the study ("were repeated", "was done"); present for what the figures show ("indicate", "show", "reports"). Person: "we" appears only in the abstract, intro and conclusion ("we examined", "we found"); results prose uses passive or the figure as subject. Hedges cluster around interpretation: "suggest", "suspect", "generally", "appears" less often. What is said before a number: the figure or method, sometimes with a confidence label. What is said after a number: a verdict about similarity ("no systematic differences", "no significant differences") or a note about the method ("This difference helps explains", in a typo'd form).
- Number load: values live in prose and in figure captions (inline). Tables are not used for numbers except the sample breakdown in prose. A typical results sentence carries 2 to 4 numbers. The most number-dense prose sentence: "A total of 3610 individual measurements were obtained from WPI-based users (1441 download, 731 upload, and 1438 RTT measurements)." [P52] (about 9 numbers, counting the ones in parentheses)

## C. Characteristic words
The words below are the 20 most characteristic non-topic items for this paper, with a short example each.
1. "However" (sentence-initial contrast): "However, a significant advantage of implicit techniques" [P29]
2. "Therefore" (sentence-initial inference): "Therefore we have chosen to focus" [P7]
3. "Despite" (concession opener): "Despite these challenges, this paper presents the design" [P10]
4. "In contrast" (contrast): "In contrast, we have developed solutions" [P11]
5. "Specifically" (listing a problem set): "Specifically, they have: 1) a lack of direct access" [P9]
6. "Unfortunately" (framing a limit): "Unfortunately, the sandbox environment of JavaScript and Flash present several challenges" [P9]
7. "Moreover" (adding a limit): "Moreover, these methods do not provide any information" [P29]
8. "noteworthy" (adjective for a finding): "It is also noteworthy that the implicit techniques" [P46]
9. "predictably" (adverb for an expected result): "shows, predictably, the lowest RTT" [P50]
10. "indicate" (reporting verb for results): "The results indicate that all techniques are generally useful" [P50]
11. "suggest" (hedged reporting verb): "These results suggest that download throughput" [P46]
12. "suspect" (hedged reporting verb for cause): "We suspect that a large part of the discrepancy" [P57]
13. "generally" (hedge on claims): "all techniques are generally useful" [P50]
14. "not necessarily" (hedge on significance): "The specific results here are not necessarily important" [P59]
15. "Ongoing work" (noun phrase for open items): "Ongoing work is to better understand these differences." [P48]
16. "a number of" (vague count): "There are a number of directions for future work." [P63]
17. "Examination of" (nominal opener for reading a figure): "Examination of the individual results indicates that" [P46]
18. "Care was taken to ensure" (passive method note): "Care was taken to ensure that no two tests" [P44]
19. "in place" (setup phrase): "With the measurement platform in place, two sets of tests are performed" [P41]
20. "ruled out" (eliminating a rival explanation): "ruled out errors in our techniques or overhead in the browser" [P48]

Additional items seen several times and worth tracking: "about" as a rounding word ("about 20 users", "about 30% of packets"), "in summary" [P60], "as well as" [P52], "amongst" [P12], "a larger-scale study" [P51], "Similar to" [P53], "As with" [P50].

## D. Against the reference profiles
Rows where this paper gives clear evidence:
- Headline N | matches neither | numerals, not words: "about 20 users on the WPI network and 15 non-WPI broadband users" [P52]
- Person noun | matches advisor | "Users were invited to participate in the study" [P52]; "Users access the Internet via a variety of environments" [P12]
- Descriptives | matches neither | slopes and CIs only; no M and SD pairs: "slope of 1.02 +/- 0.07 (95% confidence interval)" [P53]
- Effect sizes | matches advisor | no effect size reported; the paper reads significance and slopes only [P53, P54]
- Caption style | matches advisor | "Means and Confidence Intervals for Controlled Download Throughput" (8 words, no final period); "Test Platform System Design" (4 words) [Figures 1 to 4]
- Definition before use | matches advisor | "We refer to this family of functions and objects as URLRequest." [P22]
- Conclusion future work | matches neither | "There are a number of directions for future work." and "this work can be built upon" [P63]; no "Future work could" pattern
- Roadmap | matches student and advisor (both) | one sentence, semicolon-joined: "Section 2 outlines the approaches developed for measurement; Section 3 describes ..." [P19]
- Method sentence about the design | matches student | "we executed a test in several browsers" [P42]
- "we" per 1k words | matches neither | about 7 per 1k (roughly 25 to 30 uses over about 3,800 words), above both profiles (2.8 and 3.26)
- "our" per 1k words | matches neither | about 2 per 1k (for example "our measurement test system" [P37], "our work" [P38]), below both profiles (5.07 and 3.98)
- Oxford comma share | matches neither | no list of three or more with a final "and" is visible; the four-browser list has no "and" comma [P20]
- Spaced units ("25 ms") per 1k | matches advisor | units attached: "about 25ms" [P50], "100ms" [P58], "50ms" [P59]; "1 byte" and "250 bytes" are spelled out, not ms
- "ms" per 1k / "milliseconds" per 1k | matches advisor | about 0.8 "ms" per 1k; zero "milliseconds"
- Decimals per 1k | matches student | many slopes with two decimals: "1.04 +/- 0.10", "0.74 +/- 0.06", "0.83 +/- 0.08" [P53, P55, P57], about 8 per 1k, between the two profiles
- Hedges per 1k | matches neither | about 4 per 1k ("generally", "suggest", "suspect", "not necessarily"), below both profiles (9.6 and 12.0)
- Related work tense | matches advisor | present tense for cited work: "Platforms such as NETI@-home [11], DIMES [10] and DipZoom [14] allow measurements" [P5]
- Own earlier work | matches neither | no earlier-work self-citation in the third person; first person progressive: "we are investigating the potential of a signed Java applet" [P8]
- Citation rate per 1k | matches neither | about 15 citations in about 3,800 words, about 4 per 1k, lower than advisor (6.2) and slightly above student (4.7)
- Numbers per 100 words | matches neither | about 5 per 100 words in results (high), above both profiles (3.7 and 3.1)
- Nominalizations per 1k words | matches neither | about 60 per 1k (for example "the measurement of delay jitter" [P1]), above both profiles (41 and 49)
- Past-tense verb share | matches student | past tense dominates Sections 2 to 4 ("were repeated", "was done"); present dominates the abstract and introduction
- Present-tense verb share | matches advisor | present tense for the aim, the system, and the findings ("indicate", "show", "suggest")
- Transition-initial sentences | matches advisor | "However", "Therefore", "Despite", "In contrast", "Moreover", "Specifically" open many sentences; roughly 1 in 12 sentences
- Subordinator-initial sentences | matches advisor | "As shown in Figure 1", "While browsers have no mechanism" [P31], "Because" none; roughly 1 in 15 sentences
- "since" per 1k | matches neither | not used
- "while" per 1k | matches advisor | "While traditional applications are relatively forgiving" [P4]; "While browsers have no mechanism" [P31]; about 2 per 1k
- One-sentence paragraphs | matches neither | very few; most paragraphs run 3 to 5 sentences
- Paragraph length | matches advisor | about 70 to 90 words per paragraph, 3 to 4 sentences
- Method sentence about the design | matches student | see the row above
- Word length | matches neither | long, Latinate vocabulary ("implementation", "interoperability"-type nouns); median above 5.1 letters per word (rough estimate)

Rows skipped for lack of evidence: "Caption style" was covered; "Descriptives" was covered.

## E. If a writer with the student's habits imitated this paper
1. Would write "we designed and executed a user study" style sentences with "we" throughout. This paper uses "we" heavily but puts results in passive and figure-as-subject form: "Validation was done by using the wget tool" [P45]. Keep results passive where the paper does.
2. Would say "our" a lot and call the team's system "our" on every mention. This paper says "our" only about 2 per 1k and uses "the measurement platform" or "the system" for the rest [P41, P37].
3. Would round numbers in words ("Thirty-one participants"). This paper uses numerals for every count, including "3610 individual measurements" [P52] and "15 non-WPI broadband users" [P52].
4. Would report M and SD (M = 21.6, SD = 5.5). This paper reports slopes with 95% CIs and means with CIs, never M and SD [P53, Figure 2 caption].
5. Would hedge with "may" and "might" often. This paper hedges sparingly (about 4 per 1k) and states results flatly: "The results show that" [P2] and "We found the throughput and RTT measurements within 20% of expected baseline values" [P61].
6. Would write units with a space and spelled-out "milliseconds". This paper writes "25ms" and "100ms" with no space [P50, P58].
7. Would write Oxford commas in every list. This paper has almost no three-item lists with a final "and" comma, and uses semicolons in the numbered contribution list [P9, P19].
8. Would write present-tense reviews of the related work in past tense ("found", "showed"). This paper keeps the platform descriptions in present tense ("allow", "report", "provide") [P5, P11], and only the own-study results in past tense.

## F. Register and word choice
- Academic vocabulary (formal, non-topic words where a plainer word exists):
  1. "ascertain" for "find out": "need methods to ascertain network performance" [P1]
  2. "mandated by" for "required by": "mandated by a W3C standard" [P22]
  3. "susceptible to" for "prone to": "more susceptible to programming errors" [P29]
  4. "noteworthy" for "notable": "It is also noteworthy that" [P46]
  5. "emulate" for "imitate": "to emulate a streaming UDP protocol" [P31]
  6. "predictably" for "as expected": "shows, predictably, the lowest RTT" [P50]
  7. "inherent in" for "part of": "a constant overhead inherent in the Flash LPF technique" [P57]
  8. "lessens" for "decreases": "The effect of this overhead lessens as the RTT increases" [P57]
  9. "prohibits" for "does not allow": "the same-origin policy prohibits making explicit requests" [P56]
  10. "amongst" for "among": "consistency in measurements amongst these environments" [P12]
  11. "facilitate" for "help": "objects that facilitate asynchronous retrieval" [P22]
  12. "ruled out" for "excluded": "ruled out errors in our techniques" [P48]
  13. "sufficient to determine" for "enough to tell": "not generally sufficient to determine a connecting client's network upload bandwidth" [P61]
  14. "built upon" for "extended": "this work can be built upon" [P63]
  15. "in place" for "ready": "With the measurement platform in place" [P41]
- Nominal style (noun-heavy phrases built on -tion, -ment, -ance, -ence, -ity, -ness):
  1. "packet reception variability" [P32]
  2. "the implementation of events" [P35]
  3. "the communication duration" [P24]
  4. "correspondence between throughput and RTT metrics" [P51]
  5. "a large part of the discrepancy" [P57]
  6. "the reception times" [P59]
  7. "consistency in measurements" [P12]
  8. "browser incompatibilities" [P35]
- Plain spots (deliberately conversational):
  1. "Our assumption is that any approach requiring the installation and use of a software tool is too big of an impediment for most users." [P7]
  2. "The specific results here are not necessarily important, but they show that" [P59]
  3. "Ongoing work is to better understand these differences." [P48]
- Verbs:
  (a) For what the study or authors do: develop(ed) (most typical, e.g. "we have developed solutions" [P11]); implement(ed) ("we implemented a basic Web server in Python" [P33]); execute(d) ("we executed a test in several browsers" [P42]); investigate ("This work investigates methods" [P1]); evaluate(d) ("we also evaluated its capability" [P30]); examine ("we examined the correlation" [P53]); measure(d) ("Round-trip time was measured" [P49]); compare ("compared against existing techniques" [P2]); present ("this paper presents the design" [P10]); test ("we ... tested a technique" [P17]).
  (b) For what the data show: show ("The results show that JavaScript and Flash techniques" [P2]); indicate ("The results indicate that all techniques are generally useful" [P50]); suggest ("These results suggest that download throughput" [P46]); report ("RTT results reported by JavaScript are on average almost 30% lower" [P55]); found ("We found the throughput and RTT measurements" [P61]); perform ("perform on par with explicit techniques" [P60]); lessen ("The effect of this overhead lessens" [P57]); rule out ("ruled out errors" [P48]).
- One-sentence fingerprint (5 sentences, 25 words or fewer, verbatim):
  1. "Our assumption is that any approach requiring the installation and use of a software tool is too big of an impediment for most users." [P7]
  2. "Therefore we have chosen to focus on the Web browser as a platform for performance measurement." [P7]
  3. "It is also noteworthy that the implicit techniques do not show significant differences" [P46]
  4. "The specific results here are not necessarily important, but they show that" [P59]
  5. "Ongoing work is to better understand these differences." [P48]
