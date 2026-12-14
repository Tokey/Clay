# Voice: Measuring Queue Capacities of IEEE 802.11 Wireless Access Points (C-Conf-2007_apq)
claypool_lab | 2007 | Proceedings of the Fourth IEEE International conference on Broadband Communications, Networks and Systems (BROADNETS)
Counts are rough hand counts (about 55 paragraphs, about 4,000 words). Quotes are verbatim; [P#] is the paragraph tag.

## A. Section by section
### Abstract
- Move: gap and method; queue capacities matter, little is known, APQ estimates them in four steps [P1].
- Move: scope and result; seven APs (three commercial, four residential, spelled out); packet-based, 50 to over 350 packets [P1].
- Move: close; points to future work on the right queue size [P1].
- Shapes: 6 long sentences (25-35 words); openers "While queue capacities have", "This paper presents and deploys", "APQ determines", "The fact that queue capacities vary". No "we". Present for claims, present passive for results.
- Template: "While {problem} have a direct impact on {outcome}, {context} continue to spread."
- Template: "The {quantity} are shown to be {property} and to range from {low} to {high}."
- Quotes: "little is publicly known about the queue capacities of wireless access points (APs)" [P1]; "suggests future work to determine the most appropriate queue capacity" [P1].

### Introduction
- Move: bottleneck and gap; last hop is the bottleneck, bursty traffic cited, capacities "remain unknown" [P2].
- Move: tradeoff; small queues hurt throughput, large queues hurt delay, games and telephony as the example [P3].
- Move: field and critique; wired queue work, a mailing-list rule of thumb, why it fails for wireless [P4].
- Move: prior work; QFind limited by TCP and ICMP choices; Hirabaru's similar wired work [P5]-[P6].
- Move: contribution and roadmap; APQ applied to seven APs; one semicolon-joined sentence of sections [P7]-[P8].
- Shapes: 25-30 word sentences led by a clause. Openers "Since most Internet traffic is bursty [10]", "If the AP queue capacity is too small", "Actual queue measurement and analysis has focused on". Field claims present perfect; cited studies past.
- Template: "If the {queue} is too {small|large}, a {flow}'s {metric} can be {effect}."
- Template: "{Field} has focused on {objects} [cite], but {limit} remains unknown."
- Quotes: "Since most Internet traffic is bursty [10]" [P2]; "QFind's accuracy was hampered by using TCP bulk transfers" [P5].

### Related work
- Absent as a section; the prior work sits in the Introduction [P4]-[P6].

### Methodology: II (APQ method)
- Move: definition; basic steps, then the queue formula with symbols defined beforehand [P9].
- Move: contribution; credits QFind, names the Saturation Rate algorithm [P10]-[P11].
- Move: search rule and justification; fixed rate steps, 20% loss threshold, three-rate rule set by pilot studies [P12].
- Move: packet sizes and protocol; 750 and 1500 bytes, 30 repeats, timeline t = 0, 30, 90, 120 [P14], [P16]-[P21].
- Move: sampling and caveat; median windows for Dh and Dl; backoff cost ignored [P22]-[P25].
- Shapes: 20-35 words, heavy passive ("was chosen", "is removed"). Openers "The basic steps in the Access Point Queue technique" [P9]; "Hence, a major contribution of APQ is" [P10]; "At time t = 30 seconds, the UDP saturation flow" [P21]; "This precludes simply using the largest observed delay" [P23]. Past for own procedure, present for how it works.
- Template: "The basic steps in the {technique} are to {verb one}, to {verb two} and to {verb three}."
- Template: "After numerous pilot studies, the concept of {rule} was chosen to avoid {error}."
- Quotes: "Starting from a sending rate of S0 = 50 packets/sec" [P12]; "This precludes simply using the largest observed delay as the maximum queuing delay" [P23].

### Methodology: III (validation) and A (setup)
- Move: testbed and tools; Host AP lets the team vary queue size; fixed 11 Mbps, RTS/CTS off; MGEN [P26]-[P28].
- Move: figure reading and validation; axes first, then phases; eight queue sizes in Figure 4 with 95% intervals [P31]-[P32].
- Move: discrepancy attribution; over-estimate blamed on a driver queue, under-estimate on keeping a large queue full [P33]-[P34].
- Move: real-AP setup; seven APs, sender and receiver hardware, both packet sizes [P35]-[P36].
- Shapes: validation past ("were used"); figure statements present ("The x-axis is time"). Subjects are tools and testbeds. Units in parentheses: "(in seconds)".
- Template: "{Tool} was used to {measure} {quantity} for the {n} {objects} in {table}."
- Template: "This is attributed to {cause}, using the {component} in the {device}."
- Quotes: "APQ was used to measure queue capacities for the seven wireless APs in Table I" [P35]; "Generally, APQ accurately estimates the actual Host AP queue capacities" [P32].

### Results: B (measurements) and C (capacities)
- Move: throughput; saturation lifts throughput to a plateau; cross-AP gap explained by 802.11g versus 802.11b [P37].
- Move: delay and outliers; one CDF consistent, one with a tail that motivates the median [P38].
- Move: problem APs; two APs unstable, runs discarded [P39].
- Move: loss and delay curves; Figure 10 read top, middle, bottom [P41].
- Move: capacities; range across seven APs, class contrast, one AP's jump [P42].
- Shapes: openers are the figure or the observed thing: "UDP baseline flow is running" [P37]; "In Figure 10 (top), the throughput for each AP increases linearly" [P41]. Past for own runs ("were recorded"); present for figures.
- Template: "Figure {n} {shows|demonstrates} {quantity} for {series}, and the {quantity} {levels off} {shape}."
- Template: "The higher {series} {quantity} of {value} {unit} can be attributed to the fact that {reason}."
- Quotes: "The figure clearly shows the higher throughput of the Cisco AP during the 30-90 second interval" [P37]; "Clearly, Netgear and D-link believe a commercial AP requires a larger AP queue" [P42].

### Discussion (V)
- Move: question; one-sentence paragraph asking what capacity queues should be [P43].
- Move: harm of over-provisioning; VoIP and game delay numbers, then the bandwidth-delay guideline gives about 300 packets [P44].
- Move: caveats; TCP window limits shrink the target to about 60 packets [P45]; many flows shrink it further [P46].
- Move: bursts, UDP, design options, Linux defaults, class and stability [P47]-[P51].
- Shapes: opens with a claim or concession ("However, in the presence of congestion,"). Present for general claims, past for prior studies; citation-dense.
- Template: "However, this {guideline} assumes {condition} can grow to reach the {limit}."
- Template: "Practically, this suggests {quantity} may not need to be larger than about {value}."
- Quotes: "However, in the presence of congestion, large queue capacities will produce large average delay times" [P44]; "This implies the instability of two of the commercial D-Link AP evaluated in this study" [P51].

### Limitations
- Absent as a section; limits are inline ("assumes" TCP windows can grow [P45]; one AP shuts down, so its data stop there [P39]).

### Conclusion and future work (VI)
- Move: context and problem; WLAN growth, vendor secrecy, blind queue choices in simulations [P52]-[P53].
- Move: summary; restates APQ, two-step process, validation, seven APs [P54].
- Move: future work and use; "suggest future work"; results as a starting point; bandwidth tools as complement [P55].
- Shapes: openers "The rapid growth of", "This paper presents APQ, a methodology". Present for the summary.
- Template: "These observations suggest future work that {verb} {object} over a range of {variables}."
- Template: "Furthermore, {tool} could be employed in a complementary fashion to {goal}."
- Quotes: "This paper presents APQ, a methodology that accurately measures AP queue capacity" [P54]; "Furthermore, bandwidth estimation tools could be employed in a complementary fashion" [P55].

## B. Results reporting
- Step 1: name the figure with a short verb phrase, "In Figure 10 (top), the throughput for each AP increases linearly" [P41].
- Step 2: state axes or series, "The x-axis is time (in seconds) and the y-axis is queue capacity (in packets)" [P31].
- Step 3: read the shape, with an intensifier for a large effect, "The figure clearly shows the higher throughput of the Cisco AP" [P37].
- Step 4: point to a table for numbers, "Table II gives the numeric values for the seven APs" [captions].
- Step 5: give a cause and a citation, "This is attributed to using the IP layer queue setting in the Host AP" [P33].
- Format, spaced unit: "higher average Cisco AP throughput of 8.2 Mbps" [P37]. Format, interval and percent: "with 95% confidence intervals" [P32]; "packet loss rates of 20% or more" [P12].
- Format, spelled-out gap and decimal: "nearly 300 milliseconds larger" [P38]; "the 0.584 second Netgear delays" [captions].
- Format, ranges: "during the 30-90 second interval" [P37]; "from 40 to 338 packets" [P42]; "time [5:25]" [P24].
- Format, parentheses: "(121 packet queue)" [P42]; panel label "Figure 10 (middle)" [P41].
- Tense and hedging: past for own runs, present for figures; no first person. After a number, a mechanism ("can be attributed to"), hedged with "may also be that", "appear to be", "approximately".
- Number load: values sit in prose (headline values), figures 4, 8-11 (per-AP) and Table II (seven capacities). A typical results sentence carries one or two numbers. Most number-dense prose: "Host AP queue capacities of 30, 50, 100, 250, 500, 1000, 1500 and 2000 packets" [P32], eight numerals in one clause.

## C. Characteristic words
1. Hence: "Hence, a major contribution of APQ is" [P10]
2. Clearly: "Clearly, Netgear and D-link believe" [P42]
3. Moreover: "Moreover, the pilot studies indicated not using" [P12]
4. However: "However, simply over-provisioning the AP with a large queue" [P3]
5. Note: "Note, the new Linksys AP is double the capacity" [P42]
6. attributed: "This is attributed to using the IP layer queue setting" [P33]
7. suggests: "This suggests that either the individual AP designs" [P7]
8. approximately: "can vary from approximately 5 to 7 Mbps" [P11]
9. negligible: "shows negligible loss rates until the offered load nears saturation" [P41]
10. precludes: "This precludes simply using the largest observed delay" [P23]
11. motivates: "This motivates the use of the median delay" [P38]
12. problematic: "is problematic for interactive applications" [P44]
13. Generally: "Generally, APQ accurately estimates the actual Host AP queue capacities" [P32]
14. Practically: "Practically, this suggests AP queue capacities may not need" [P45]
15. Unfortunately: "Unfortunately, since wireless data rates vary with connection quality" [P4]
16. Since (causal opener): "Since prior research [14] has shown that" [P11]
17. While (contrast): "While sufficient for single TCP flows, small AP queues" [P54]
18. spurious: "due to spurious wireless errors" [P12]
19. numerous: "After numerous pilot studies" [P12]
20. Furthermore: "Furthermore, bandwidth estimation tools could be employed" [P55]

## D. Against the reference profiles
- Subordinator-initial sentences | matches advisor | roughly 8% open with If, Since, While, After, To; "If a TCP sender window size is limited" [P45]
- Transition-initial sentences | matches neither | roughly 10% open with However, Moreover, Hence, Note, Clearly; above both
- "since" per 1k | matches advisor | about 7 uses, e.g. "since this additional delay is small" [P25]
- "while" per 1k | matches advisor | about 7 uses, rough; "while still measuring the delay of a full queue" [P24]
- "we" / "our" per 1k | matches neither | zero of each in the paper
- Past-tense verb share | matches student | method and results narrated in past: "was chosen", "were recorded"
- Related work tense | matches neither | mixed: "Appenzeller et al. [1] show" beside "Henderson et al. [5] reported"
- Citation rate per 1k | matches neither | roughly 40-50 brackets, above 6.2 per 1k (rough)
- Oxford comma share | matches neither | mixed: "security, centralized management, and rogue access point detection" [P51] beside "throughput, loss rate and queuing delay" [P40]
- Spaced units ("25 ms") per 1k | matches advisor | about 4 per 1k; "fixed at 11 Mbps" [P36]
- "milliseconds" per 1k | matches neither | about 2.5 per 1k; "ms" nearly absent (one use, "10 ms" [P4])
- Decimals per 1k | matches advisor | about 2 per 1k, below both, nearer 3.7; "8.2 Mbps" [P37]
- Headline N | matches student | spelled out: "three commercial class and four residential class APs" [P1]
- Person noun | matches advisor | "users": "broad participation of end-users" [P5]; "200 to 500 users" [P46]
- Effect sizes | matches advisor | none; only "95% confidence intervals" [P32]
- Descriptives | matches neither | "average" and "median" only; no SD form
- Caption style | matches advisor | fragments, no final period: "Fig. 4. APQ Validation Results (shown with 95% confidence intervals)" [captions]; two captions do end in a period
- Definition before use | matches advisor | separate sentence before the equation: "Let Dh be the delay measured with a full queue" [P9]
- Conclusion future work | matches neither | "These observations suggest future work that rigorously evaluates" [P55]
- Roadmap | matches advisor | one semicolon-joined sentence: "Sections II and III explain and validate the APQ method, respectively" [P8]
- Method sentence about the design | matches neither | "This paper presents and deploys the Access Point Queue (APQ) methodology" [P1]

## E. If a writer with the student's habits imitated this paper
1. Writes "we designed" and "our results". This paper has no first person; APQ or "this paper" is the subject, e.g. "APQ was used to measure queue capacities" [P35].
2. Writes "7 APs" or "Thirty-one participants" as a headline. This paper spells counts ("three commercial class and four residential class APs" [P1]) and keeps numerals for settings ("30 times" [P14]).
3. Writes "25 ms" everywhere. This paper uses "milliseconds" and "seconds" in prose ("nearly 300 milliseconds larger" [P38]).
4. Adds "(M = 21.6, SD = 5.5)" and "dz with Bonferroni". This paper reports medians and "95% confidence intervals", e.g. "The median of the delay samples during t2" [P24].
5. Writes captions as full sentences with a final period. This paper writes fragments, e.g. "Fig. 2. Testbed Setup" [captions].
6. Ends with "Future work could ...". This paper frames it as an observation: "These observations suggest future work that rigorously evaluates" [P55].
7. Calls the people in the data "players". This paper uses "users" and "clients", e.g. "200 to 500 users associated with a wireless AP" [P46].
8. Decorates with "very" and "clearly". This paper uses "clearly" for a visual point ("clearly shows" [P37]) and states the cause after each number.

## F. Register and word choice
- Academic vocabulary (plainer word in brackets):
- 1. precludes [rules out]: "This precludes simply using the largest observed delay" [P23]
- 2. stifled [slowed]: "has stifled active performance analysis of commercial AP products" [P52]
- 3. motivates [leads to]: "This motivates the use of the median delay" [P38]
- 4. attributed [caused by]: "This is attributed to using the IP layer queue setting" [P33]
- 5. secretive [closed]: "the secretive nature of the major AP providers" [P52]
- 6. robustness [stability]: "to provide robustness in the face of spurious system events" [P24]
- 7. approximately [about]: "can vary from approximately 5 to 7 Mbps" [P11]
- 8. negligible [small]: "shows negligible loss rates until the offered load nears saturation" [P41]
- 9. problematic [a problem]: "is problematic for interactive applications" [P44]
- 10. Consensus [agreement]: "Consensus suggests the reasonable range for queue capacity" [P4]
- 11. subsequent [later]: "is set to Si for subsequent APQ sessions" [P12]
- 12. numerous [many]: "After numerous pilot studies" [P12]
- 13. Moreover [also]: "Moreover, the pilot studies indicated not using" [P12]
- 14. Furthermore [also]: "Furthermore, bandwidth estimation tools could be employed" [P55]
- 15. utilize [use]: "users that utilize Linux in a PC acting as a Host AP" [P50]
- Nominal style (noun-heavy):
- 1. "Actual queue measurement and analysis" [P4]; 2. "due to specific 802.11b AP implementation variances" [P11]
- 3. "experimental run variability" [P14]; 4. "robustness in the face of spurious system events" [P24]
- 5. "the queue dominance of long-lived flows" [P47]; 6. "the instability of two of the commercial D-Link AP" [P51]
- 7. "the blackbox nature of AP details" [P53]; 8. "the approximate half second difference" [captions]
- Plain spots (deliberately plain):
- 1. "The paper is organized as follows:" [P8]
- 2. "However stability is frequently mentioned as important." [P51]
- 3. "Note, the new Linksys AP is double the capacity of the old Linksys AP." [P42]
- Verbs:
- (a) What the authors do: presents, deploys, determines, measures, estimates, explains, computes, validates, uses ("was used"), sets ("is set").
- (b) What the data show: shows, demonstrates, suggests, reveals, indicates, provides ("provide clear evidence"), depicts.
- Typical quotes:
- presents: "This paper presents APQ, a methodology that accurately measures AP queue capacity" [P54]
- estimates: "Generally, APQ accurately estimates the actual Host AP queue capacities" [P32]
- shows: "The figure clearly shows the higher throughput of the Cisco AP" [P37]
- demonstrates: "The measurements demonstrate that current AP queue capacities vary across vendors" [P54]
- One-sentence fingerprint:
- 1. "little is publicly known about the queue capacities of wireless access points (APs)." [P1]
- 2. "Note that the queue capacities chosen for illustration in Section III, 100 packets and 1000 packets, reflect default choices in recent Linux kernels." [P50]
- 3. "Putting this round-trip time and this bandwidth together in the guideline suggests queue capacities should be about 300 packets." [P44]
- 4. "Clearly, Netgear and D-link believe a commercial AP requires a larger AP queue than a residential class AP." [P42]
- 5. "The APQ methodology went smoothly for five of the APs but problems were encountered" [P39]
