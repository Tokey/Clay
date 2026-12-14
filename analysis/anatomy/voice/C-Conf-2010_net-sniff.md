# Voice: Analysis of an IEEE 802.11 Network Activity during a Small Workshop (C-Conf-2010_net-sniff)
claypool_lab | 2010 | Proceedings of the 6th International Workshop on Wireless Network Measurements (WiNMee)

Basis: one full read of the deep-read text (87 lines, not cut). Counts are rough, by eye, over about 33 numbered paragraphs and roughly 75 prose sentences. The paper has no "we" anywhere in the body; its first person is "our" and "this paper" / "this study".

## A. Section by section

### Abstract
- Moves in order:
  - Context: why current 802.11 performance and usage matter [P1].
  - Present study: one trace from NetGames'08, compared with prior work [P1].
  - Findings: three findings in a row, joined by commas and "and" [P1].
  - Setting effect: schedule and room occupancy shape RSSI and usage [P1].
- Sentence shapes: 6 sentences, about 130 words, one paragraph. Openers are abstract nouns or "This paper": "Understanding current...", "This paper analyzes...", "The analysis indicates...", "The workshop schedule...". Present tense throughout. Active voice with inanimate subjects ("The analysis", "The workshop schedule"). Long sentences (25-35 words). No parentheses. Only numbers are "IEEE 802.11" and "NetGames'08".
- Templates:
  - "{Topic} is valuable for {goal} in the future."
  - "This paper analyzes {data} from {venue} and compares the results with {prior work}."
  - "The analysis indicates {trend} of {object}, {finding}, and {difference}."
  - "The {setting} greatly influences {outcome} with {factor} significantly affecting {measure}."
- Quotes:
  - "Understanding current performance and usage of IEEE 802.11 networks is valuable for effectively managing and deploying wireless networks in the future." [P1]
  - "The workshop schedule greatly influences network usage with the number of people in the room significantly affecting the received signal strength." [P1]

### Introduction
- Moves in order:
  - Background: wireless access is common at conferences and workshops [P2].
  - Gap: earlier trace studies were older or from larger forums, so they do not fit small gatherings [P3].
  - Contribution: "The merits of this trace are:" followed by an inline numbered list of three merits [P4].
  - Setting: the NetGames'08 workshop, its size, and what was gathered [P5].
  - Research questions with answers given at once: "1. ... Answer: ..." for three questions [P6-P7].
  - Roadmap: one semicolon-joined sentence [P8].
- Sentence shapes: openers "Advances in...", "Business and academic institutions...", "Currently,", "One of the earliest...", "Similarly,", "While these works...", "This paper examines...", "The rest of this paper...". Present tense for the general state and the paper; past tense for the cited earlier studies ("analyzed", "were deployed" style). Passive is common in the setting ("was held", "was single-track"). Sentences run 25-50 words; the gap sentence in P3 is about 50 words. Parentheses are used for acronyms and asides ("(WLANs)", "(NetGames'08),1"). Numbers are mixed: "8 years old", "about 30-40 participants", "2.7 GBytes", "20 million" in the methods.
- Templates:
  - "{Trend} coupled with {factor} has made {access} more common than ever."
  - "While {prior works} have been valuable for {goal}, {gap}."
  - "The merits of this {data} are: 1) {claim}; 2) {claim}; and 3) {claim}."
  - "{Question}? Answer: {finding}, but {contrast}."
- Quotes:
  - "coupled with decreasing costs have made wireless Internet access more common than ever." [P2]
  - "While these works have been valuable for better understanding WLAN usage, the former case is now 8 years old" [P3]
  - "both IEEE 802.11a and 802.11g are heavily used by two-thirds of the participants." [P6]
  - "Section II presents related work; Section III describes the methodology to gather and analyze the wireless traces" [P8]

### Related work
- Moves in order:
  - Earliest study and what it measured, told in past tense with the author as subject [P9].
  - Dartmouth study summarized as a run of past-tense verbs: "They characterized", "They also showed", "They compared" [P9].
  - Conference trace noted as similar in method but different in scale [P10].
  - Direction contrast: an earlier finding about p2p, then the Dartmouth finding, then "Our study also notices" [P11].
  - Web-traffic trend contrast: earlier studies saw Web dominance, our trace shows it grew [P12].
  - Performance-focused studies and the gap they leave, ending on a list of what they examined [P13].
- Sentence shapes: author-name openers ("Tang and Baker used", "Balachandran et al. studied", "Saroiu and Gummadi characterized", "Jardosh et al. analyzed") or "They" plus a past verb. Past tense for cited work (the student-style pattern). Present tense only for this paper's own claims ("Our studies reveals", "our paper looks"). Numbered bracket citations after the claim. Passive for one finding ("was observed"). Sentences 20-35 words. Numbers are plain: "74 users", "12 weeks", "2 Mbps and 5.5 Mbps".
- Templates:
  - "{Authors} {past verb} {object} in {setting} [{n}]."
  - "They {past verb} that {claim} [{n}]."
  - "However, in the study at {venue} [{n}], the {finding} was observed."
  - "All studies aforementioned either {verb-ed} {A} or {B}, while our paper looks at {C}."
- Quotes:
  - "Tang and Baker used tcpdump and SNMP to trace 74 users in the Stanford Computer Science Department for 12 weeks [7]." [P9]
  - "They observed that outbound p2p traffic dominated." [P11]
  - "All studies aforementioned either examined IEEE 802.11b networks or investigated 802.11g networks" [P13]
  - "Our studies reveals that Web traffic continues to dominate" [P12] (the subject-verb slip is in the source)

### Methodology (network configuration and trace collection)
- Note: the extracted headings tag these subsections as "related_work", but the content is the methods (the roadmap calls it Section III; the Section III heading is missing from the text). Trust the content.
- Moves in order:
  - Venue and deployment: where the workshop was, and a pointer to the floor plan [P14].
  - Mechanism: how clients pick an AP mode and how APs balance load [P15].
  - Collection and scope: when, how many frames, and a stated reason for narrowing to one day [P16].
  - Table pointer closing the section: "Table I provides an overview of the trace statistics." [P16]
- Sentence shapes: present tense for how the system works ("Each individual AP simultaneously supports", "Clients negotiate"), past tense for the event ("was held", "collected"). Openers name the thing: "NetGames'08 was held in...", "The two-day workshop was held in...", "Since the first day had...". Justification opens with "Since" plus a clause, then a comma and "this study focuses on...". Parenthetical examples: "(e.g., the location of power outlets)".
- Templates:
  - "{Venue} was held in {place} in {month year} during {context}."
  - "Figure {n} illustrates the {object} showing {elements}."
  - "Since {atypical condition}, this study focuses on {subset}."
  - "{Table} provides an overview of {content}."
- Quotes:
  - "Figure 1 illustrates the floor plan showing the locations of wireless access points (APs)" [P14]
  - "Since the first day had atypical network behavior in that wireless was not immediately available" [P16]
  - "this study focuses on the second day’s traffic." [P16]

### Results or analysis (Section IV, subsections A-E)
- Moves in order:
  - Roadmap for the analysis, bottom-up by layer, as a colon list of subsections [P17].
  - Subsection opener that is a single sentence: "This section examines the physical layer aspect..." [P18].
  - Fact, then the authors' assumption, then a figure reading with "While the graph shows... it indicates..." [P19-P21].
  - Table reads: "Since X, only Y is analyzed in Table III", then short plain facts ("Most frames are data and acknowledgments.") [P22-P23].
  - Application comparison: method first, then the table, then "Clearly, this data confirms..." and a caveat [P24-P26].
  - Time-series narration: figure pointer, then per-application readings, then timestamped events with causal participles [P28-P31].
  - Client definitions: thresholds stated as "active if it sends/receives a frame at least once a minute" [P32].
- Sentence shapes: present tense for displays and interpretation ("Table V provides", "Figure 7 aligns", "indicates", "shows"). Past tense for specific observed events and procedure ("was set to monitor channel 60", "dropped", "was due to the authentication"). Inanimate subjects carry the verbs: "Email throughput remains", "Web traffic shows", "the analysis ... suggests". Hedges: "likely", "most likely", "possibly", "perhaps", "suggests", "assumption". Mid to long sentences (20-40 words).
- Templates:
  - "{Subject} {shows/plots/aligns} {measure} over {axis} (Figure {n})."
  - "{Subject} {verb-ing} {effect}, indicating {implication}."
  - "Since {condition}, only {subset} is analyzed in Table {n}."
  - "{Quantity} is {value} {unit}, {relative comparison} {reference}."
  - "{Result} is most likely due to {explanation}."
- Quotes:
  - "Our assumption is that when client laptops support 802.11a and have a good RSSI, 802.11a is employed to load balance the 802.11g channels." [P19]
  - "the analysis in Section IV-D suggests this increased UDP component is most likely due to the one p2p file sharing application." [P24]
  - "The continuous, horizontal band at about 300 Kbps indicates periodic email synchronization." [P29]
  - "the overall throughput of Web and p2p dropped, indicating people left the room." [P31]

### Discussion
- Absent as a heading. Interpretation sits inside the analysis: the caveat and the "Clearly, this data confirms" reading in [P25-P27], and the causal readings of the figures in [P31].

### Limitations
- Absent as a section; the limits are stated in the middle of the analysis.
- Moves in order:
  - Caveat about what a port number means: "An important caveat here is that the applications in Table VI..." [P26].
  - Restriction from a single client: the p2p result cannot support general claims [P27].
  - Scope, stated in methods: one day only, for a stated reason [P16].
- Sentence shapes: "However," or "Yet," opens the turn to the limit. A nominal subject carries the restriction ("the fact that the p2p traffic is generated by a single client").
- Templates:
  - "An important caveat here is that {data} are not likely to {limit}."
  - "The fact that {condition} restricts our ability to draw general conclusions about {scope}."
- Quote: "restricts our ability to draw general conclusions about current p2p impact" [P27]

### Conclusion and future work
- Moves in order:
  - Motivation restated: "Growth in wireless networks has led to the increasing availability of wireless Internet access" [P33].
  - Gap and scope: previous work is outdated or large-scale, this paper is small-scale [P33].
  - Method recap: "Our analysis examines the physical, link, transport, application and client layers." [P33]
  - Findings as one colon-and-semicolon list [P33].
  - Implication for researchers: use the traces for synthetic workloads or deployment planning [P33].
- No future-work paragraph. The paper ends on what others can do with the traces.
- Sentence shapes: long opening sentence with an abstract noun subject; "Our analysis" as the only first-person phrase; no "we". Findings are stated in a semicolon list after "The findings show:".
- Templates:
  - "{Trend} has led to {consequence} in {venue}."
  - "The findings show: {f1}; {f2}; {f3}; and {f4}."
  - "{Audience} can use this analysis and these traces to {goal}."
- Quotes:
  - "The findings show: Web remains and is perhaps increasing as the dominant application;" [P33]
  - "Researchers can use this analysis and these traces to build synthetic workloads for experiments" [P33]

## B. Results reporting

### How a figure or table is brought in and read (step by step)
1. Pointer sentence with a display verb, figure number first: "Figure 9 plots the inbound and outbound traffic volume for each client" (figure-caption extract, Fig. 9).
2. Purpose clause before the pointer for time-series figures: "To better understand application usage during the conference, Figure 7 aligns the throughput of the major applications over time." [P28]
3. Read by subject noun, then an interpretive verb: "Web traffic shows a wide range in load, with periods of low, medium and high throughput easily identifiable." [P29]
4. Interpret a feature with a participle and a time stamp, not a test: "...the overall throughput of Web and p2p dropped, indicating people left the room." [P31]
5. Contrast a figure with what it does not show: "While the graph shows RSSI does not correlate directly with the traffic, it indicates that RSSI is affected by the people..." [P21]
- Captions are noun phrases, 2-6 words, no final period: "Fig. 6. Application Statistics (in Mbps)", "Fig. 9. Inbound & Outbound". Some long caption-list entries are really body sentences that the extraction pulled in.
- Tables are introduced with a verb ("Table V provides the top 10 applications classified by port number"), and table definitions follow in a separate sentence: "'Average bytes' is the average number of bytes sent and received per user per hour." [P25]

### Every distinct format used for statistics and numbers (quoted once each)
1. Mean and SD in words, not symbols: "the standard deviation was 1.36 Mbps with a maximum of 8.73 Mbps" [P6]. No "M =" or "SD =" notation anywhere.
2. Share as a fraction word: "two-thirds of the participants" [P6].
3. Percent with numeral and %: "contributing 73% of the traffic volume" [P25].
4. Approximate count: "about 35 participants" [P5].
5. Numeric range with "to": "in a range of -50 dBm to -35 dBm" [P21].
6. Upper bound: "fewer than 18 clients connected" (figure-caption extract, Fig. 8).
7. Abbreviated spread measure, defined at first use: "the coefficient of variation (CoV)" [P28]; later "Ssh has the largest CoV" [P31].
8. Clock times with a spaced hyphen or "am": "9:00 - 10:30" [P31]; "9:20am" [P31].
- No p-values, no effect sizes, no confidence intervals, no tests. Descriptives appear only as one clause of prose.

### Tense, person and hedging in results
- Tense: present for displays and interpretation, past for events and procedure. Descriptive mix within one paragraph is common (P31).
- Person: "our" only (about 4 per 1k words, e.g., "Our assumption is that"); no "we"; "this paper", "this study", "this section" as subjects; participants are "they" or "people".
- Hedges: "likely", "most likely", "possibly", "perhaps", "may", "suggests". Used sparingly (rough, about 3-4 per 1k words).
- Before a number: "about", "over", "only", "fewer than" set the frame. After a number: a "which" or "but" clause or an interpretive participle, e.g., "...with a maximum of 8.73 Mbps." and "...indicating more bursty traffic."

### Number load
- Values live in three places: prose (most of the abstract-level and intro numbers), tables I-VI (values not repeated in prose), and figures 3-10 (values read from axes, often approximated as "about 300 Kbps").
- A typical results sentence carries 1-2 numbers. Rough density: about 3.5-4.5 numbers per 100 words.
- Densest prose sentence: "The average aggregate bandwidth usage was only 700 Kbps, but the standard deviation was 1.36 Mbps with a maximum of 8.73 Mbps." [P6] (three numbers, units spaced).

## C. Characteristic words (non-topic, most characteristic first)
1. "Clearly," opens a confident reading: "Clearly, this data confirms that..." [P25]
2. "However," opens a contrast: "However, in the study at Dartmouth [2], the dominance of inbound traffic was observed." [P11]
3. "Yet," opens a concession: "Yet, it is noteworthy that the lone p2p client..." [P27]
4. "While" as sentence opener: "While control traffic, such as broadcast beacons, was sent..." [P19]
5. "Since" as justification opener: "Since channel 60 traffic resembles channel 11 traffic" [P22]
6. "Note that" before a range or fact: "Note that -50 dBm to -35 dBm typically provides for good signal strength" [P21]
7. "Most prominently," for the strongest event: "Most prominently, the lunch break at 12:00 provided a quiet period" [P31]
8. "An important caveat here is that" for limits [P26]
9. "it is noteworthy that" for an observation the authors want to flag [P27]
10. "testifies to" for showing a trend by example [P27]
11. "in fact" for emphasis on a finding [P12]
12. "likely" in "most likely due to" [P24]
13. "may be attributed to" for an explanation [P6]
14. "Our assumption is that" for an unverified premise [P19]
15. "suggests" for what an analysis implies [P24, P25]
16. "indicating" as a participle that gives the meaning of an observation [P31]
17. "showing" as a participle that names a pattern [P31]
18. "For instance," and "For example," for illustration [P26]
19. "Thus," for a scope consequence [P25]
20. "In particular," before the operational definition [P32]
- Also frequent: "Generally," [P19]; "the resultant" [P19]; "the proliferation of" [P26].

## D. Against the reference profiles
Rows follow the reference table order. Counts are rough.

Mean sentence length | matches neither | 25-35 word sentences common in P1-P5, P17, P33; above both profiles (rough)
Short sentences (share) | matches student | about 12-15% at or under 10 words: "Most frames are data and acknowledgments." [P22]
Paragraph | matches both | 60-100 words, 2-5 sentences, e.g., P9 and P29
One-sentence paragraphs | matches neither | about 3 of ~33, around 10%, below both (P18, P30, P32 opener)
"we" per 1k words | matches neither | zero "we" in the body; student 2.8, advisor 3.26
"our" per 1k words | matches advisor | about 4 per 1k; "Our assumption is that" [P19]
Past-tense verb share | matches student | cited work and event narration are past: "was held in October 2008" [P16] (rough)
Present-tense verb share | matches advisor | displays and claims are present: "This paper analyzes" [P1], "Table V provides" [P25] (rough)
Related work tense | matches student | "They found wireless rate adaptation rarely used the 2 Mbps..." [P13]; "Tang and Baker used" [P9]
Hedges per 1k | matches neither | about 3-4 per 1k, below both profiles (rough)
Subordinator-initial sentences | matches advisor | about 8-10% of sentences open with While/Since/Although-type clauses; higher than both, nearer advisor's 5.1%
Transition-initial sentences | matches neither | about 15% open with However/Yet/Clearly/Thus/Generally, well above both
"since" per 1k | matches advisor | about 1.3 per 1k; "Since smart p2p applications such as Skype" [P24]
"while" per 1k | matches both | about 2 per 1k; "While these works" [P3]
Citation rate per 1k | matches advisor | roughly 7-8 per 1k with bracket citations [1]-[7] (rough)
Oxford comma share | matches neither | lists mostly without it: "physical, link, transport, application and client layers" [P33]
Spaced units per 1k | matches advisor | about 5 per 1k: "2 Mbps", "700 Kbps", "300 Kbps", "-50 dBm"
"ms" / "milliseconds" | skipped | no time-in-ms values in the text
Decimals per 1k | matches neither | low, about 2 per 1k: "1.36 Mbps", "8.73 Mbps", "19.3 MBytes"
Headline N | matches neither | "about 35 participants" [P5], "about 30-40 participants" [P4]
Person noun | matches advisor | "users" in P9 and P16 ("users were not familiar with the environment"); "participants" also used for the workshop attendees
Descriptives | matches neither | prose clause, no M/SD notation: "the standard deviation was 1.36 Mbps" [P6]
Effect sizes | matches advisor | none reported
Caption style | matches advisor | 2-6 word noun phrases, no final period: "Fig. 3. RSSI Variation over Time"
Definition before use | matches student | CoV defined inline in the figure paragraph: "the coefficient of variation (CoV)" [P28]
Conclusion future work | matches neither | no future-work sentence; closes with "Researchers can use..." [P33]
Roadmap | matches both | one semicolon-joined sentence [P8]
Method sentence about design | matches neither | "This paper examines wireless, network and application level characteristics" [P4]; no "we"
Numbers per 100 words | matches student | about 3.5-4.5 per 100 words (rough)

## E. If a writer with the student's habits imitated this paper
1. Adds Oxford commas to every list. This paper mostly does not: "physical, link, transport, application and client layers" [P33]. Keep the list as written.
2. Uses "we" for the study. This paper never does: "This paper examines..." [P4], "this study focuses on..." [P16]. Use "this paper" or "this study" as the subject.
3. Spells out the sample headline as "Thirty-one participants" and writes it as a fixed number. This paper writes "about 35 participants" [P5]; it marks the count as approximate and keeps numerals.
4. Writes descriptives as "(M = 21.6, SD = 5.5)". This paper writes the spread as a clause: "the standard deviation was 1.36 Mbps" [P6].
5. Adds effect sizes and a multiple-comparison correction. This paper reports no tests and no effect sizes; it reports ranges, counts and shares.
6. Writes figure captions as full sentences with a final period. This paper uses short noun-phrase captions with no final period: "Fig. 9. Inbound & Outbound".
7. Closes with "Future work could..." This paper has no future-work sentence; it ends with "Researchers can use this analysis and these traces to build synthetic workloads".
8. Calls the people "players". This paper uses "participants", "people", and "users" for attendees and clients: "two-thirds of the participants" [P6]; "the number of users in the room" [P7].

## F. Register and word choice

### Academic vocabulary (formal, non-topic; plainer word in brackets)
1. testifies to [shows]: "testifies to the popularity of such applications" [P27]
2. proliferation [spread]: "the proliferation of Web-based applications" [P26]
3. plethora [many]: "despite the plethora of applications available to users" [P6]
4. ubiquitous [everywhere]: "provide participants with free wireless Internet access" (ubiquitous used at [P2]: "provide ubiquitous wireless access")
5. vicinity [near]: "in the vicinity of the wireless access point" [P33]
6. aforementioned [earlier]: "All studies aforementioned either examined" [P13]
7. detrimental [harmful]: "these lower rates were detrimental to network performance" [P13]
8. caveat [limit]: "An important caveat here is that" [P26]
9. resultant [resulting]: "the resultant strong signal strengths yielded more traffic" [P19]
10. diversified [became varied]: "While Internet use has diversified [2]" [P26]
11. prevalence [how common]: "has, in fact, expanded in its prevalence" [P12]
12. characterized [described]: "Saroiu and Gummadi characterized Web and p2p traffic" [P11]
13. negotiate to determine [choose]: "Clients negotiate with the AP to determine which mode" [P15]
14. dominance [main share]: "the dominance of inbound traffic was observed" [P11]
15. lone [only]: "the lone p2p client in the NetGames trace" [P27]

### Nominal style (noun-heavy phrases on nominalizations, verbatim)
1. "the proliferation of Web-based applications" [P26]
2. "the popularity of such applications" [P27]
3. "our ability to draw general conclusions" [P27]
4. "the increasing availability of wireless Internet access" [P33]
5. "the coefficient of variation (CoV)" [P28]
6. "the diminishing existence of email traffic" (verbatim: "diminishing existence of email traffic") [P26]
7. "the dominance of inbound traffic" [P11]
8. "the classification, frequency and duration of wireless network use" [P6]

### Plain spots
1. "Most frames are data and acknowledgments." [P22]
2. "Ssh activities are more scattered and have high variability." [P29]
3. "Email also had a burst in the late afternoon, possibly indicating some end-of-day checking and sending of email" [P31]

### Verbs
(a) What the study or authors do, top 10: analyzes, examines, compares, focuses, seeks, presents, describes, classifies, gathered, characterized.
(b) What the data show, top 10: shows, indicates, suggests, confirms, reveals, illustrates, plots, aligns, remains, stays.
Four most typical with one quote each:
- analyzes: "This paper analyzes a wireless trace from NetGames’08" [P1]
- examines: "This paper examines wireless, network and application level characteristics" [P4]
- confirms: "Clearly, this data confirms that Web traffic (http and https) dominate" [P25]
- indicates: "The continuous, horizontal band at about 300 Kbps indicates periodic email synchronization." [P29]

### One-sentence fingerprint (five sentences a reader would most easily match to this author)
1. "Clearly, this data confirms that Web traffic (http and https) dominate, contributing 73% of the traffic volume." [P25]
2. "Our analysis proceeds in a bottom-up fashion based on network layers:" [P17]
3. "Our studies reveals that Web traffic continues to dominate and has, in fact, expanded in its prevalence." [P12]
4. "Our assumption is that when client laptops support 802.11a and have a good RSSI, 802.11a is employed to load balance the 802.11g channels." [P19]
5. "The findings show: Web remains and is perhaps increasing as the dominant application;" [P33]
