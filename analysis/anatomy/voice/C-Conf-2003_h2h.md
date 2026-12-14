# Voice: Measurement of the Congestion Responsiveness of RealPlayer Streaming Video Over UDP (C-Conf-2003_h2h)
claypool_lab | 2003 | Proceedings of the Packet Video Workshop (PV)
Source notes: no numbered section headings in the extracted text, so sections are inferred from the roadmap [P11] and cross-references. Equation fragments [P47]-[P51] are garbled and unused. Counts are rough, from a close read.
## A. Section by section
### Abstract
- Moves in order: hook (streaming growth, UDP threat) [P1]; gap ("few empirical studies") [P1]; approach (RealVideo over UDP vs TCP, many clips) [P1]; findings (most clips unconstrained; constrained UDP streams cut encoding rate) [P1]; implication (TCP API hides network information) [P1].
- Sentence shapes: about 8 of 11 open with a subject ("The growth", "We find") or "Unfortunately,". Present for claims; "we" is the agent. Long, 25-35 words, no parentheses, no numbers.
- Templates:
  - "In this work, we {measure} {the responsiveness} of {system} over {protocol}." (about 13 words)
  - "Unfortunately, there are few empirical studies that {analyze} {topic}." (about 12 words)
  - "We find that most {objects} are not {constraint} for {condition}." (about 14 words)
- Quotes:
  - "In this work, we measure the responsiveness of RealVideo over UDP" [P1]
  - "We find that most streaming RealVideo clips are not bandwidth constrained for typical broadband connections." [P1]
### Introduction
- Moves in order: scene (users click a link to start a player) [P2]; cited evidence (hours broadcast weekly) [P3]; bandwidth range with footnote markers [P4]; framing (TCP default, rate-based protocols not deployed, so UDP) [P5]; risk (repair lowers incentive to reduce rate) [P5, P6]; prior work and gap (router research models CBR) [P7]; second gap (vendors gave no scientific information) [P8]; study statement and contributions [P9, P10]; one-sentence roadmap [P11].
- Sentence shapes: openers "Web", "While", "For example,", "Thus,", "In analyzing our data,". Present for the field; active with "we"; long, with a clause after a comma.
- Templates:
  - "While {general case} {has a narrow range}, {specific case} operates over a much wider range." (about 17 words)
  - "{Field} has {proposed} {alternative}, but such {protocols} are not yet widely {adopted}." (about 14 words)
  - "The rest of this paper is organized as follows: Section {n} presents {topic}; Section {m} {verb} {topic}." (about 20 words)
- Quotes:
  - "Unlike typical Internet traffic, streaming video is sensitive to delay and jitter, but can tolerate some data loss." [P5]
  - "Increasingly, users can access online video clips through a Web browser" [P2]
### Related work
- Moves in order: no separate section; folded into [P5]-[P8] as bracketed citations, two or three at a time, then a gap sentence [P8]; own prior study in first person [P77].
- Sentence shapes: present perfect, not simple past. Subject is "recent research" or a passive.
- Templates:
  - "Recent research has {proposed} {approach} in the hope that {users} will {adopt} them." (about 16 words)
  - "{Target} has been shown to not be {property} [{cite}, {cite}]." (about 12 words)
- Quotes:
  - "Recent research has proposed rate-based TCP-Friendly protocols in the hope that streaming media applications will use them" [P5]
  - "We have conducted preliminary comparisons of RealPlayer and Media Player in [11]." [P77]
### Methodology
- Moves in order: procedure, four one-sentence paragraphs pointing to sections [P18-P21]; design rationale (real servers, since a lab would bias results) [P22]; playlist and clip statistics [P23, P24]; yardstick choice [P25]; testbed specs [P26]; tools and validation [P27]; bottleneck control at 600 to 75 Kbps [P28]; repetition and 35 Kbps scaling runs [P29-P31]; data cleaning (unusable, unavailable, silent servers) [P32, P33].
- Sentence shapes: past for what was done ("we searched", "we ran"). Equipment in serial lists with no serial comma. Openers "Since", "Instead", "Ideally". Parentheses hold section pointers.
- Templates:
  - "We {set up} a {testbed} where {n} {clients} {streamed} {content} through a {router} we control." (about 17 words)
  - "Instead, we used {proxy} as the yardstick with which to compare {target}." (about 14 words)
  - "Note, since we have {n} {flows} competing, their fair share is approximately {fraction}." (about 14 words)
- Quotes:
  - "We set up a network testbed where two clients, one using UDP and the other using TCP, streamed video" [P9]
  - "Instead, we used RealVideo over TCP as the yardstick with which to compare RealVideo over UDP." [P25]
### Results
- Moves in order: preview [P36]; ping results, medians by bottleneck [P34]; loss results, median under 2% [P35]; head-to-head with plot points and reference line defined in the figure paragraph [P38]; reading the figure, then a count or percent [P39]; normalized difference, then the CDF [P40]; per-setting percents [P41-P43]; summary with a qualifier [P44]; correlations as "modest", no coefficients [P45].
- Sentence shapes: present for figures ("Figure 4 depicts"); past for what streams did ("UDP was able to obtain"). Hedges precede numbers ("about", "approximately", "typically").
- Templates:
  - "{Figure N} depicts {quantity} for each {unit}." (about 9 words)
  - "From {Figure N}, while there are some {points} that {pattern}, there are many cases of {effect}." (about 18 words)
  - "About {p}% of the {units} {outcome}, while about {q}% {contrast}." (about 14 words)
- Quotes:
  - "Figure 4 depicts CDFs of the normalized bandwidth differences for each bottleneck bandwidth." [P40]
  - "However, UDP was able to obtain this application level rate much more quickly than did TCP." [P56]
### Discussion
- Moves in order: incentive argument [P67]; side effect ("rewarded" with bandwidth) [P67]; counterweight (social pressure, anecdotal pilots) [P68]; trade-off of buffering for users versus network [P69].
- Sentence shapes: openers "In the current Internet", "However, given", "Moreover,", "Anecdotally,". Hedged ("it is not clear as to exactly what degree"). Few or no numbers.
- Templates:
  - "In the current {system}, there are no concrete incentives for {actors} to {behavior}." (about 14 words)
  - "While it is not clear what degree {factor} are effective, there is evidence to suggest an impact." (about 19 words)
- Quotes:
  - "In the current Internet, there are no concrete incentives for applications that use UDP to initiate end-to-end congestion control." [P67]
  - "Anecdotally, in our pilot tests with severe congestion" [P68]
### Limitations
- Absent as a section. Limits sit in-line: unanswered pings dropped [P33]; pre-recorded content chosen on purpose [P78]; perceptual quality unmeasured [P79].
- Sentence shapes: short and flat: "The work in this paper did not explore" [P79].
- Templates:
  - "We intentionally selected {condition} to help ensure {consistency} across {runs}." (about 13 words)
- Quotes:
  - "We intentionally selected pre-recorded video clips to help ensure consistency in the videos played out during each set of experiments." [P78]
### Conclusion and future work
- Moves in order: summary, UDP typically fair with an exception at low bandwidth [P73]; scaling finding [P74]; scope ("This work is only another step") [P76]; future work, rival product then live content [P77, P78]; perceptual quality last [P79].
- Sentence shapes: summaries in present with "Overall,"; future work with "could" and "might".
- Templates:
  - "Future work could be to {measure} {variant} and compare it to that of {baseline}." (about 16 words)
  - "Measurement of {competitor} might help understand the differences in {property}." (about 12 words)
- Quotes:
  - "Future work could be to measure the performance of live RealVideo content on the Internet" [P78]
  - "This work is only another step in the analysis of streaming multimedia traffic on the Internet" [P76]
## B. Results reporting
- How a figure is brought in and read: (1) "Figure N depicts/shows" plus the plotted quantity [P40]; (2) define the reading key in the same paragraph [P38]; (3) read the pattern with "From Figure N, while ..." [P39]; (4) give the percent of plotted units, "For the 600 Kbps bottleneck bandwidth, about 40% of the clips shared the bandwidth equally" [P41]; (5) close with a pointer or flat evaluation, "refer the interested reader to [5]" [P35].
- Formats for statistics and numbers: hedged percent, "about 40% of the clips" [P41]; fraction with count, "Overall, 36% (120/330) of the UDP streams" [P52]; percent difference, "about 20% (55% - 35%) of the streams" [P60]; median list, "were 450, 340, 130 and 100 ms respectively" [P34]; spaced units, "the 10 Kbyte buffer at the bottleneck router" [P34]; per-step change, "increased about 1% for each decrease in bottleneck bandwidth" [P35]; ratio, "buffered at up to 6 times their average playout rate" [caption, Fig. 10]; rate range, "(32-64 Kbps)" [P4].
- Tense, person, hedging: present for figures and general patterns, past for stream behavior, "we" as reader ("in Figure 3 we plot") and runner. Hedge before the number, flat claim after; pointers in parentheses ("(see Section 5.3)" [P52]).
- Number load: mostly prose, some in Table 1 and caption text; a typical results sentence carries 2-3 numbers. Densest: "The median RTTs for the 75, 150, 300 and 600 Kbps configurations were 450, 340, 130 and 100 ms respectively" [P34], 8 numbers in 20 words.
## C. Characteristic words
1. however: "However, UDP was able to obtain this application level rate" [P56]
2. thus: "Thus, equal sharing of bandwidth has a value of zero" [P40]
3. overall: "Overall, we find RealVideo over UDP typically receives the same bandwidth" [P73]
4. in general: "In general, both RealVideo clips over UDP and RealVideo clips over TCP buffer data" [P66]
5. moreover: "Moreover, in all cases, streaming RealVideo over UDP sometimes receives less bandwidth" [P44]
6. while (concessive): "While beneficial to the user, this initial burst of traffic" [P75]
7. since (causal): "Since congestion control is fundamentally important to the health of the Internet" [P70]
8. likely: "it is likely that there is typically similarly strong locality" [P23]
9. perhaps: "perhaps because of server firewall restrictions" [P32]
10. possibly: "but possibly harmful to the network" [P69]
11. suggesting: "suggesting that potentially unresponsive streaming media over UDP will likely persist" [P10]
12. typically: "typically has different characteristics than does pre-recorded content" [P78]
13. approximately: "their fair bandwidth share is approximately half of each bottleneck bandwidth" [P28]
14. significantly: "does not significantly change the UDP vs. TCP bandwidth allocation ratio" [P44]
15. substantially: "The UDP clips got substantially more bandwidth than did their TCP counterparts" [P42]
16. clearly: "RealVideo over UDP clearly scales the application data rate" [P68]
17. unfortunately: "Unfortunately, there are few empirical studies" [P1]
18. in other words: "In other words, as round-trip times and loss rates increase" [P45]
19. in an effort to: "in an effort to provide acceptable media quality" [P54]
20. users (person noun): "Increasingly, users can access online video clips" [P2]
## D. Against the reference profiles
Rough counts by eye, not measured.
- Mean sentence length | matches advisor | sentences mostly 22-30 words (rough)
- Short sentences (share) | matches advisor | few under 10 words, mostly methodology list items (rough, about 5-8%)
- Paragraph | matches advisor | about 75 words, 3 to 4 sentences (rough)
- One-sentence paragraphs | matches neither | about 10 of 79 paragraphs, about 12%
- "we" per 1k words | matches neither | roughly 9-10 per 1k, above both (rough)
- "our" per 1k words | matches advisor | sparse: "In analyzing our data" [P10] (about 3 per 1k)
- Past-tense verb share | matches student | methodology and outcomes in past (rough, leaning student)
- Present-tense verb share | matches advisor | figures and claims in present (rough)
- Related work tense | matches neither | present perfect: "Recent research has proposed" [P5]
- Own earlier work | matches neither | first person: "We have conducted preliminary comparisons" [P77]
- Hedges per 1k | matches student | "may", "likely", "perhaps", "possibly" (rough, about 7-9 per 1k)
- Subordinator-initial sentences | matches advisor | "While our selection method" [P23] (rough, about 5-6%)
- Transition-initial sentences | matches advisor | "However," "Thus," "Moreover," "Overall," (rough, about 6%)
- "since" per 1k | matches advisor | about 10 uses, causal (rough, about 1.5 per 1k)
- "while" per 1k | matches student | about 15 uses (rough, about 2.5 per 1k)
- Citation rate per 1k | matches neither | about 9-10 per 1k (rough)
- Oxford comma share | matches neither | mixed: "from Italy, and 1 from Germany" [P23] vs "75, 150, 300 and 600 Kbps" [P34]
- Spaced units per 1k | matches student | "600 Kbps", "10 Kbyte buffer" throughout (rough, above 9 per 1k)
- "ms" / "milliseconds" per 1k | matches neither | "ms" once: "100 ms" [P34]; "milliseconds" absent
- Decimals per 1k | matches advisor | few, mostly version numbers: "Linux kernel version 2.4" [P26]
- Headline N | matches neither | numerals: "randomly selected 100 RTSP RealVideo URLs" [P23]
- Person noun | matches advisor | "users" [P2]; "clients" and "the user" also used
- Descriptives | matches neither | medians and percentages only; no M or SD
- Effect sizes | matches advisor | none; correlations "modest" [P45]
- Caption style | matches advisor | fragment, no final period: "Fig. 3. Head-to-Head Average Bandwidth (All Runs)"
- Definition before use | matches student | plot defined inside the figure paragraph: "in Figure 3 we plot" [P38]
- Conclusion future work | matches student | "Future work could be to measure" [P78]
- Roadmap | matches advisor | one semicolon-joined sentence [P11] (also matches student)
- Method sentence about design | matches advisor | "We set up a network testbed" [P9]
- Numbers per 100 words | matches student | dense in results (rough, about 4-5 per 100)
## E. If a writer with the student's habits imitated this paper
1. Related work in simple past ("found", "showed"). Here the present perfect: "Recent research has proposed" [P5].
2. Heavy "our" (about 5 per 1k). Here "we" carries every action and "our" marks the data: "In analyzing our data" [P10].
3. "players" for viewers. Here "users" and "the user": "Increasingly, users can access" [P2].
4. Spelled-out counts ("One hundred clips"). Here numerals: "randomly selected 100 RTSP RealVideo URLs" [P23].
5. M, SD and dz with Bonferroni. Here percentages with counts and "modest" correlations: "Overall, 36% (120/330)" [P52].
6. A serial comma in every list. Here none in number lists: "75, 150, 300 and 600 Kbps" [P34].
7. Avoiding causal "since". Here it opens background claims: "Since RealVideo applications are rate-based" [P25].
8. Own prior work in third person or passive. Here first person: "We have conducted preliminary comparisons" [P77].
## F. Register and word choice
Academic vocabulary (formal word, plainer alternative):
1. facilitated (helped): "The hub facilitated capturing network layer performance" [P27]
2. predominance (dominance): "the predominance of North American URLs" [P23]
3. volatile (changing): "Internet network conditions are volatile" [P25]
4. yardstick (benchmark): "as the yardstick with which to compare" [P25]
5. conformant (compliant): "the maximum arrival of a conformant TCP connection" [P46]
6. Anecdotally (from experience): "Anecdotally, in our pilot tests" [P68]
7. adequate (enough): "providing adequate, scientific information" [P8]
8. cumulative (total): "from a cumulative total of over 4000 video clips" [P32]
9. sparse (small): "the very sparse amount of RTSP control traffic" [P27]
10. ineffective (does not work): "is ineffective from the application standpoint" [P68]
11. sought (wanted): "we sought an environment in which" [P25]
12. approximately (about): "approximately half of each bottleneck bandwidth" [P28]
13. intentionally (on purpose): "We intentionally selected pre-recorded video clips" [P78]
14. coarser (rougher): "Application scaling tends to be coarser at higher levels" [P74]
15. concealed (hidden): "packet losses can be partially or fully concealed" [P5]
Nominal style:
1. "the stability of the Internet" [P1]
2. "the TCP-Friendliness of RealVideo over UDP" [P1]
3. "the responsiveness, or lack of it" [P1]
4. "The responsiveness of commercial streaming media products" [P8]
5. "leaving measurement as the next viable option" [P8]
6. "the predominance of North American URLs" [P23]
7. "the inability to detect network congestion when using TCP" [P58]
8. "the magnitude of the average bandwidth difference" [P38]
Plain spots:
1. "Data enters the buffer as it streams to RealPlayer" [P16]
2. "For the clips selected, the median clip length was about 3 minutes" [P24]
3. "there is no API that gives you available bandwidth" [P67], a conversational second-person aside.
Verbs:
(a) What the authors do (top 10): measure, analyze, compare, stream, set up, select, correlate, use, vary, remove.
- "In this work, we measure the responsiveness of RealVideo over UDP" [P1]
- "by comparing it to the data rates of TCP" [P9]
- "We set up a network testbed" [P9]
- "we randomly selected 100 RTSP RealVideo URLs" [P23]
(b) What the data show (top 10): show, indicate, suggest, imply, depict, find, receive, take, adapt, scale.
- "indicating UDP received more average bandwidth" [P38]
- "Figure 4 depicts CDFs of the normalized bandwidth differences" [P40]
- "The low loss rates ... implies that most of the RealVideo UDP streams adapted" [P35]
- "suggesting that potentially unresponsive streaming media over UDP will likely persist" [P10]
One-sentence fingerprint:
1. "We find that most streaming RealVideo clips are not bandwidth constrained for typical broadband connections." [P1]
2. "Unfortunately, there are few empirical studies that analyze the responsiveness, or lack of it, of commercial streaming media." [P1]
3. "Instead, we used RealVideo over TCP as the yardstick with which to compare RealVideo over UDP." [P25]
4. "Note, since we have two streaming flows, one TCP and one UDP, competing, their fair bandwidth share is approximately half of each bottleneck bandwidth." [P28]
5. "Overall, 36% (120/330) of the UDP streams had a maximum bandwidth less than their fair share" [P52]
