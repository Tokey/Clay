# Voice: How's My Network? - A Java Approach to Home Network Measurement (C-Conf-2009_hmn-java)
claypool_lab | 2009 | ICCCN (18th International Conference on Computer Communications and Networks)

## A. Section by section

### Abstract
- Moves: [P1] scope ("As part of a project ..., this work focuses on ..."), tool ("We have developed a Java applet tool"), contents ("This paper reports on the capabilities of the tool"). [P2] is a bare fragment listing measured items.
- Shapes: 3 long sentences (25-40 words), present perfect for the tool, present for the paper. Actors: "this work", "we", "this paper".
- Templates:
  - "As part of a project to {goal}, this work focuses on {approach} for {setting}."
  - "We have developed a {artifact} to understand the capabilities of {thing}."
- Quotes: "this work focuses on using the execution of a signed Java applet for home network measurement." [P1]; "We have developed a Java applet tool to understand the capabilities of such a tool" [P1].
- Numbers: none.

### Introduction (with research questions)
- Moves: [P3] problem ("Traditionally, ..."; "However, with the dramatic growth ..."). [P4] motivation from community reports and an incentive gap. [P5] gap in existing platforms, each group named with citations. [P6] project positioning ("Our initial work has focused on ..."). [P7] contribution preview ("This work is important because it demonstrates that ..."). [P8-P9] contributions as one running-text list, then the roadmap. [P10-P11] research questions as inline "1) ... 2) ..." in one paragraph.
- Related work is folded into [P4]-[P5]. No separate section.
- Shapes: P3 "Traditionally, Internet measurement has been done from points" (passive, present perfect). P4 "The need for a new network measurement paradigm" (noun subject). P5 "While existing network measurement platforms have several desirable features" (concessive). Long sentences, few short ones.
- Templates:
  - "{Old practice} has been done from {location}, but {shift} increasingly excludes {population}."
  - "While {existing platforms} have {feature}, they do not satisfy {need}."
  - "Our initial work has focused on {question} that can be obtained via {tool}."
  - "The rest of this paper is organized as follows: Section II ...; and Sections VII and VIII ..."
- Quotes: "Traditionally, Internet measurement has been done from points in the network infrastructure" [P3]; "Our initial work has focused on what performance measures can be obtained via a Web browser" [P6]; "The rest of this paper is organized as follows:" [P9].
- Roadmap [P9]: one sentence, semicolon-joined, ending "respectively".

### Testing framework
- Moves: [P12] framework purpose (modules easy to add). [P13] delivery model (self-signed applet, JRE, no install), benefit stated in one sentence. [P14] user-facing behavior (Start button, five-minute repeat, IP-based storage, certificate, fallback in sandbox).
- Shapes: passive and generic. "A testing framework tool was developed to allow for testing modules to be easily added." [P12]. Past for built things, present for what the applet does.
- Templates:
  - "This approach is beneficial for {users} as it allows {benefit} while not requiring {cost}."
  - "A user who does not accept the certificate will run the applet in {mode}."
- Quotes: "This approach is beneficial for users as it allows participation while not requiring the installation of any additional software on a user’s machine." [P13]; "Once the application is running it is set by default to repeat execution every five minutes." [P14].

### Methodology
- Moves: [P15] five modules mapped to the research questions. Subsections A-E, one paragraph each: [P16] configuration (browser, OS, NAT, DNS); [P17] wireless (wired vs wireless; a future module flagged); [P18] throughput as "a baseline for comparison"; [P19] DNS, where JDIG is defined inline; [P20]-[P21] local scan (ICMP sweep, ARP table, MAC vendor ranges, port fingerprinting).
- Shapes: present for how tests work, past for what was built. Definitions sit inside methods, not before results: "we created a Java-based tool, called JDIG" [P19]. "This module is only invoked on networks with non-routable IP addresses that are behind a NAT box." [P20].
- Templates:
  - "{Module} obtains {information} about {target}."
  - "{Module} is only invoked on {condition} that {constraint}."
  - "This approach works to determine {targets} such as {examples}."
- Quote: "This approach works to determine special-purpose devices such as printers or game consoles." [P21].

### Study (methodology, continued)
- Moves: [P22] server and logging. [P23] recruitment ("users on and off campus were invited to participate"), filtering by reverse DNS, final N. [P24] sessions vs tests (59 and 271). [P25] certificate acceptance, a small error note, and timing.
- Shapes: passive and "Thus,"/"Because" openers. "Because our immediate focus is on residential and public users, tests from commercial and educational sites are not reported in this paper." [P23].
- Templates:
  - "{N} {users} (based on {unit}) participated in the {period} timeframe."
  - "Thus, the results from {N} {population} are analyzed in this work."
- Quotes: "A total of 50 users (based on unique IP addresses) participated in the December 2008 timeframe." [P23]; "Table I shows that a total of 271 tests were performed by our set of residential users." [P24].

### Results
- Moves: [P26] one-sentence section roadmap. Then per module: configuration [P27]-[P29]; wireless [P30]-[P31]; throughput with Figures 1-3 [P32]-[P35]; speedtest comparison [P36]-[P37]; DNS [P38]-[P43]; device scan [P44]. Each block runs orientation, figure, reading, caveat or implication.
- Shapes: figure sentences open with the figure or the result ("Figure 5 shows", "The results in the figure show that"). Data prose opens with the subject: "Most of our HMN users fell in the 5Mb or less category" [P33]. Expectation and contrast words: "As expected," [P41]; "Despite" [P42].
- Templates:
  - "{Figure} shows {metric} for {subset} of the {N} {units}."
  - "The results in {figure} show that the median {metric} for {group} is on the order of {value}."
  - "{Group} {verb} {number}, while the remaining {number} {verb}."
  - "As expected, these results show {comparison} than for {reference}."
- Quotes: "Figure 5 shows the RTT results for cached queries of the 59 sessions in Table I." [P39]; "is less than 100ms in most cases" [P43]; "This clearly is a situation where users pay for download speeds and get nominal and/or obligatory upload speeds." [P35].
- Caveats are short: "While this is a sampling of data for one home network, similar results were found" [P36].

### Discussion
- absent as a heading. Interpretation sits inside results paragraphs, e.g., "ISPs can oversubscribe data lines by allowing lower bandwidth for upload than download." [P35].

### Limitations
- absent as a heading. One-line caveats only: "While this is a sampling of data for one home network" [P36]; "These results at the upper end require further study" [P42].

### Conclusion and future work
- Moves: [P45] "they indicate a number of directions for future work". [P46] primary goal. [P47]-[P52] one paragraph per direction. [P53]-[P55] summary and recap.
- Shapes: future work is passive or "will be"/"is planned". "Studies of DNS performance provided by ISPs using our JDIG tool will be extended." [P48]. "A graphing software module for the Java HMN applet is planned." [P50]. No "Future work could" and no "Our future work is to".
- Templates:
  - "{Item} will be extended to {scope}."
  - "A {module} for {tool} is planned."
  - "In this work, we have built and demonstrated the capabilities of {approach} for {purpose}."
- Quotes: "could potentially improve performance for servers regularly visited by users" [P52]; "In this work, we have built and demonstrated the capabilities of using a signed Java applet for network measurement." [P53].

## B. Results reporting
- How a figure is brought in and read:
  1. Name the figure and its scope: "Figure 1 shows a scatter plot of upload/download characteristics for each of the 36 HN users" [P32].
  2. Say what a mark or group means: "Each point in Figure 1 is characterized by the service provider from Table I." [P33].
  3. State the main contrast: "The fastest upload/download throughputs were those using Cable1 and FIOS service providers." [P34].
  4. Read the CDF and give values in Mbps or ms: "never receiving more than 0.5 Mbps in upload throughput" [P35].
  5. Add one implication, often with "clearly" or "indicating": "10-20% of the average values are over 200ms indicating much larger individual lookup times." [P41].
- Formats (each once):
  - Percent, no space: "More than 94% of HMN residential users ran a Windows-based OS" [P27].
  - Count with noun: "a total of 271 tests were performed" [P24].
  - Hyphen range: "10-20% of the average values" [P41].
  - Median with "on the order of": "the median lookup time for three of the ISPs is on the order of 20ms" [P39].
  - Unspaced bandwidth: "the 5Mb or less category" [P33]; "512KB for upload" [P37].
  - Spaced Mbps: "0.5 Mbps" [P35].
  - Seconds in words: "on the order of 40 seconds" [P25].
  - Averages and medians only; no SD or tests: "the average DNS RTT for a random set" [P19].
- Tense, person, hedging: present for what figures and tables show; past for procedures and sample facts ("was examined", "were found"). "our" possessive; "we" rare. Hedges: "likely" ("these numbers are likely conservative", Table III caption), "typically" [P29], "Based on experience" [P29], "clearly" [P35], "As expected" [P41]. Before a number: "shows", "is on the order of". After: an interpretation.
- Number load: values live mostly in prose; CDFs in figures; counts in Tables I-III. Results are denser than the intro (about 4-5 numeric tokens per 100 words, rough). Most number-dense prose: "Table I shows that a total of 271 tests were performed by our set of residential users." [P24]. Small counts are spelled: "Home users have an average of three active devices." [P44].

## C. Characteristic words
1. "Thus," opener: "Thus, the results from 36 residential and public hot spot users are analyzed" [P23]
2. "Finally," opener: "Finally, Gomez [7] and a variety of 'speedtest' services" [P5]
3. "However," opener: "However, with the dramatic growth in Internet access" [P3]
4. "On the other hand," contrast: "On the other hand, the upload throughput values in Figure 3" [P35]
5. "While" concessive: "While existing network measurement platforms have several desirable features" [P5]
6. "Although" concessive: "Although not available for this set of tests" [P17]
7. "Despite" concessive: "Despite the relatively low lookup time in most cases" [P42]
8. "As expected," expectation: "As expected, these results show much higher RTTs" [P41]
9. "clearly": "This clearly is a situation where users pay" [P35]
10. "typically": "these servers typically do not cache results" [P29]
11. "on the order of": "is on the order of 20ms" [P39]
12. "a small number of": "A small number of data collection errors occurred" [P25]
13. "much larger": "indicating much larger individual lookup times" [P41]
14. "Based on experience": "Based on experience, these servers typically do not cache" [P29]
15. "is planned": "A graphing software module ... is planned." [P50]
16. "will be extended": "Studies of DNS performance ... will be extended." [P48]
17. "a wealth of": "a wealth of information about the home network environment" [P7]
18. "this work": "This work is important because it demonstrates" [P7]
19. "users": "A total of 50 users (based on unique IP addresses)" [P23]
20. "as follows": "The rest of this paper is organized as follows" [P9]

## D. Against the reference profiles
Rough counts: about 165 sentences, about 3.5k words, 55 paragraphs.
- Mean sentence length | matches neither (about 22 words, no clear lean)
- Short sentences (share) | matches advisor (rough, about 5-8%: "Home users have an average of three active devices." [P44])
- Paragraph | matches both (about 50-90 words, 2-4 sentences)
- One-sentence paragraphs | matches neither (about 12%, below both)
- "we" per 1k words | matches neither (about 5 total, about 1.5 per 1k)
- "our" per 1k words | matches student (about 6-7 per 1k: "Most of our HMN users fell" [P33])
- Past-tense verb share | matches neither (past dominates Methods and Study; present dominates figure prose)
- Present-tense verb share | matches advisor (present for figures and the field)
- Related work tense | matches advisor ("Previous work [4] laments the widening gap" [P4]; "Platforms ... provide flexibility" [P5])
- Own earlier work | matches neither ("One of our projects examined network performance measures ..." [P6]: first person plus past)
- Hedges per 1k | matches neither (about 2-3 per 1k, below both)
- Subordinator-initial sentences | matches advisor (about 6-7%: "While existing ...", "Because our immediate focus ...")
- Transition-initial sentences | matches advisor (about 5%: "However,", "Finally,", "Thus,", "On the other hand,")
- "since" per 1k | matches student (one use, "Since our focus is on the DNS performance" [P38])
- "while" per 1k | matches advisor (about 2 per 1k, close to both; "while this work focuses on" [P6])
- Citation rate per 1k | matches advisor (about 18 citations, about 6 per 1k)
- Oxford comma share | matches neither (about 3 of 8 lists; "DNS performance and the number and type of devices" [P7] vs "home, business, resort, and hot spot WiFi locations" [P31])
- Spaced units per 1k | matches neither (about 1 per 1k: "0.5 Mbps", "40 seconds")
- "ms" / "milliseconds" per 1k | matches neither (ms about 1-2 per 1k: "20ms", "150ms"; "milliseconds" zero)
- Decimals per 1k | matches neither (one decimal, "0.5 Mbps" [P35])
- Headline N | matches neither (digits: "A total of 50 users" [P23])
- Person noun | matches advisor ("users" throughout: "residential users", "HN users")
- Descriptives | matches neither (medians, averages, CDFs; no M or SD)
- Effect sizes | matches advisor (none reported)
- Caption style | matches advisor ("CDF of All Download Throughput Tests by ISP": title-case noun phrase, no final period)
- Definition before use | matches neither (JDIG defined in methods [P19], not in the figure paragraph)
- Conclusion future work | matches neither ("a number of directions for future work" [P45]; "will be extended" [P48])
- Roadmap | matches advisor and student (same: one sentence, semicolon-joined [P9])
- Method sentence about the design | matches advisor loosely ("We have developed a Java applet tool to understand the capabilities" [P1])
- Nominalizations per 1k | matches advisor (rough; dense: "configuration", "connectivity", "representation", "installation")
- Numbers per 100 words | matches student (rough, about 4 per 100 overall; denser in results)

## E. If a writer with the student's habits imitated this paper
1. Would write "we designed and executed a user study" or "players". This paper says "We have developed a Java applet tool" [P1] and "50 users" [P23].
2. Would write past-tense related work ("found", "showed"). This paper uses present: "Platforms such as PlanetLab ... provide flexibility" [P5].
3. Would spell out the headline N ("Thirty-one participants"). This paper uses digits: "36 residential and public hot spot users" [P23]; words only for small counts ("three active devices" [P44]).
4. Would write spaced units ("25 ms") and "milliseconds". This paper writes unspaced "20ms", "150ms", "5Mb", "512KB" and never writes "milliseconds".
5. Would use the Oxford comma in every list. This paper drops it often: "DNS performance and the number and type of devices" [P7].
6. Would hedge every claim with "could" or "may". This paper states most results flatly ("Figure 5 shows the RTT results") and saves hedges for a few spots ("likely conservative", "typically").
7. Would write "Future work could ..." or "Our future work is to ...". This paper uses "will be extended" and "is planned" [P48, P50].
8. Would write captions as full sentences with a final period. This paper uses title-case noun phrases with no period: "CDF of DNS Cached Entry RTT per ISP".
9. Would report M and SD or effect sizes. This paper reports medians, averages, and CDFs with no SD or test: "the median lookup time for three of the ISPs is on the order of 20ms" [P39].
10. Would define the tool in the figure paragraph. This paper defines JDIG in methods [P19] first.

## F. Register and word choice
- Academic vocabulary (formal word [plainer alternative]):
  1. "obtainable" [available]: "performance measures obtainable via JavaScript and Flash" [P6]
  2. "laments" [complains about]: "Previous work [4] laments the widening gap" [P4]
  3. "oversubscribe" [sell beyond capacity]: "ISPs can oversubscribe data lines" [P35]
  4. "nominal and/or obligatory" [minimal and required]: "nominal and/or obligatory upload speeds" [P35]
  5. "ubiquitous" [common]: "via the ubiquitous Web browser" [P7]
  6. "is comprised of" [consists of]: "is comprised of a simple graphical user interface" [P14]
  7. "invoked" [run]: "This module is only invoked on networks" [P20]
  8. "enumerates" [lists]: "The following list enumerates some of these questions" [P10]
  9. "resides" [is on]: "The Java testing applet resides on a quad-core server" [P22]
  10. "amongst" [among]: "variation amongst the download throughput" [P35]
  11. "attached to" [connected to]: "have attached to at least one wireless network" [P31]
  12. "tailored" [adjusted]: "throughput to a particular server can be tailored" [P47]
  13. "pre-fetch" [preload]: "a pre-fetch cache service" [P52]
  14. "obtain" [get]: "for the applet to obtain the number and signal strength" [P49]
  15. "a wealth of" [a lot of]: "a wealth of information about the home network environment" [P7]
- Nominal style (verbatim):
  1. "the configuration of the user’s testing machine" [P7]
  2. "wireless connectivity of the testing machine" [P7]
  3. "DNS performance and the number and type of devices" [P7]
  4. "better representation of the user population" [P4]
  5. "the installation of any additional software" [P13]
  6. "Re-execution of the tests has shown to be valuable" [P14]
- Plain spots:
  1. "users pay for download speeds and get nominal and/or obligatory upload speeds" [P35]
  2. "Home users have an average of three active devices." [P44]
- Verbs:
  (a) what the study and authors do: developed, created, invited, classified, examined, conducted, deployed, reported, consisted, used. Quotes: "we created a Java-based tool, called JDIG" [P19]; "users on and off campus were invited to participate in testing" [P23]; "Using reverse DNS mappings each IP address was classified" [P23]; "The HMN applet used in this work consists of five modules" [P15].
  (b) what the data show: show, indicate, demonstrate, found, establish. Quotes: "Figure 5 shows the RTT results for cached queries" [P39]; "These results show that the RTT from the client" [P43]; "indicating much larger individual lookup times" [P41]; "This work is important because it demonstrates that" [P7].
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "this work focuses on using the execution of a signed Java applet for home network measurement." [P1]
  2. "This approach is beneficial for users as it allows participation while not requiring the installation of any additional software on a user’s machine." [P13]
  3. "This clearly is a situation where users pay for download speeds and get nominal and/or obligatory upload speeds." [P35]
  4. "Home users have an average of three active devices." [P44]
  5. "Figure 5 shows the RTT results for cached queries of the 59 sessions in Table I." [P39]
