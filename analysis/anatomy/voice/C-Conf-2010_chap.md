# Voice: A Credit-based Home Access Point (CHAP) to Improve Application Performance on IEEE 802.11 Networks (C-Conf-2010_chap)
claypool_lab | 2010 | Proceedings of the First ACM Multimedia Systems Conference (MMSys)

Counts below are rough (single close read, about 150 body sentences and about 5,000 words). Quotes are verbatim and 25 words or fewer.

## A. Section by section

### Abstract
- Moves in order:
  - Context: wireless access is shared by many residential apps, and they all get identical treatment [P1].
  - Gap: APs offer few tools beyond port or IP classification [P1].
  - Proposal: a credit-based queue manager that needs no per-app configuration [P1].
  - Result preview: comparison with DropTail and Strict Priority Queuing (SPQ) [P1].
- Sentence shapes: opens on a noun phrase or a connective. Quoted openers: "Expanded high speed Internet availability" [P1]; "Although delay sensitive applications can suffer" [P1]. Tense is present for the system, with no past tense. Active voice for "We propose" and "Preliminary comparisons ... demonstrate." Sentences are long, about 25 to 30 words, with one or two subordinate clauses. No parentheses except "(APs)". No numbers.
- Templates:
  - "{Context}, {problem} because {cause}." (for example "Although {group} can suffer {effect}, {device} contain few tools to {fix}.")
  - "We propose a {scheme} that {goal} without {cost}." (about 14 words)
  - "Preliminary comparisons with {baseline} and {rival} demonstrate the merits of our {scheme} approach." (about 15 words)
- Quotes:
  - "these applications receive identical treatment from most wireless access points (APs)" [P1]
  - "We propose a Credit-based Home Access Point (CHAP) that features credit-based queue management" [P1]
  - "Preliminary comparisons with DropTail and Strict Priority Queuing (SPQ) demonstrate the merits of our CHAP approach." [P1]

### Introduction
- Moves in order:
  - Motivation: home devices and their differing QoS needs [P2].
  - Concrete example of conflict: a VoIP call and a big download [P2].
  - Location of the bottleneck, with bandwidth figures and cited trends [P3].
  - Limits of existing AP QoS features (port based, protocol based) [P4].
  - Limits of automatic flow classification [P5].
  - Contribution statement [P6].
  - Credit cost metric in two parallel sentences [P7].
  - Result preview in a numbered list inside one sentence [P8].
  - Roadmap [P9].
- Sentence shapes: many open with a time or contrast clause or a discourse marker. Quoted openers: "Wireless APs have become popular" [P2]; "Increased latency for delay sensitive applications indicates" [P3]; "There have been solutions proposed" [P4]; "The limitations of static QoS assignments" [P5]. Tense is present for the general state and past perfect for prior work ("have been proposed and implemented"). Passive is used for prior work and for the bottleneck ("is likely to be"). "This paper" appears as subject in the contribution. Sentences are 20 to 30 words. Parentheses are used for acronyms and the link speeds. Numbers appear for bandwidth ("54 Mbps", "1 Gbps").
- Templates:
  - "For example, when {user A} is in {activity}, {user B} {action}, and {symptom} can suffer." (about 19 words)
  - "{Limits of prior approach} {reason}. However, {end user} already has difficulty {task}." (about 14 words)
  - "This mechanism focuses on improving {quality} over {setting} with minimal configuration and no explicit classification." (about 17 words)
- Quotes:
  - "Concurrent activities over the same Internet connection can cause congestion that induces degraded application performance" [P2]
  - "This mechanism focuses on improving overall application quality over home wireless networks" [P6]
  - "Thus, giving priority to a flow with poor connectivity reduces the overall QoS of wireless applications." [P5]
  - "The rest of this paper is organized as follows:" [P9]

### Related work
- absent. Prior work is cited in the introduction only ([P4], [P5]), with no separate survey.

### Methodology or system (design, sections 2.1 to 2.2)
- Moves in order:
  - Grouping of residential apps by bandwidth and delay [P10].
  - Footnote definition of bad wireless locations [P11].
  - Analogy to OS process scheduling, then the design tie to AP traffic [P12].
  - Credit update rule in words, then the reason it works [P13].
  - Credit boost rule, with the formula in running text [P14, P15].
  - Algorithms walked through step by step, numbered [P16 to P21].
  - Worked example of one figure, step by step [P22].
  - Set-up of the comparison with baselines [P23].
- Sentence shapes: definitions and rules are in present tense. Passive is common for the mechanism ("is responsible for", "is used to identify"). Quoted openers: "Modern operating system schedulers favor" [P12]; "To adjust credits, CHAP uses channel usage time" [P13]. Walkthroughs use "Step 1", "Steps 5-6", "Step 7" in sentence openings. Sentences are long, 20 to 35 words, with many "the ... the ..." comparatives ("The more frames a flow transmits, the fewer credits it retains."). Parentheses for alternatives and units.
- Templates:
  - "{Mechanism} draws upon the similarity of {source} to {target}." (about 12 words)
  - "The more {input}, the fewer {resource} it retains." (10 words)
  - "{Step number} finds the {thing} with the {property}." (about 11 words)
  - "{Algorithm} returns the first {unit} of the {group} with the most {resource} in the queue." (about 18 words)
- Quotes:
  - "Modern operating system schedulers favor interactive processes over CPU-bound processes." [P12]
  - "The more frames a flow transmits, the fewer credits it retains." [P13]
  - "CHAP::dequeue() returns the first packet of the flow with the most credits in the queue." [P20]

### Simulated applications (section 3.1) and performance metrics (section 3.2)
- Moves in order:
  - Simulator and built-in traffic models: FTP, CBR, FullTCP [P24].
  - Game traffic model with source, payload, and rate [P25].
  - Video trace and encoding parameters [P26].
  - Web browsing model: request and response steps [P27].
  - Metric per application: G-Model MOS for games [P28].
  - Metric for VoIP (E-Model) and for video (playable frame rate) [P29].
  - Metric for Web response time and FTP throughput [P30, P31].
- Sentence shapes: detailed specifications in present tense, with "is assumed" and "are tested" as passive. Numbers sit inside the sentence with units spaced ("25 updates per second", "33 ms"). Quoted openers: "NS-2 includes FTP, Constant Bit Rate (CBR) and FullTCP applications." [P24]; "Each application of interest has its own quality performance metric." [P28]. Sentences vary from 8 words to 30. Attribution is by bracketed number, not author name.
- Templates:
  - "The {app} uses a traffic model for {title}, a popular {genre}." (about 14 words)
  - "{Application} sends {n} {unit} every {t} ms, showing up in the network as a burst of {protocol} packets." (about 19 words)
  - "{Metric} varies greatly due to variability in {factor}." (about 9 words)
- Quotes:
  - "The video application sends a frame every 33 ms, showing up in the network as a burst of UDP packets." [P26]
  - "Loss is not included in the G-Model due to its negligible impact on gameplay [1]." [P28]
  - "Lost frames or packets are not retransmitted." [P26]

### Results or analysis (end of 3.2, paragraphs 32 to 34)
- Moves in order:
  - Headline numbers for the VoIP case, stated against the baseline [P32].
  - Video result as a multiple of the baseline [P32].
  - Web response time with three numbers [P32].
  - Game MOS with a percent and a figure walk-through [P33].
  - Figure-by-figure reading of the game case [P33].
  - Distance sweep for video and FTP, with a conclusion drawn from the sweep [P34].
  - Caveat paragraph: "However, video throughput is not the only measure" [P34].
- Sentence shapes: result sentences are in present tense ("achieves", "provide", "degrades"), with past reserved for the setup ("were run"). Subjects are the systems and the numbers ("CHAP and SPQ both", "DropTail video frame rate"). No "we" in results. Sentences are long, 20 to 30 words, often with a "because" or "although" clause that gives the cause.
- Templates:
  - "The {app} achieves a high {metric} of {value} with {baseline} because {cause}." (about 17 words)
  - "{Scheme} improves {metric} by {pct}% to {value}." (about 8 words)
  - "Although {baseline} maintains about the same {metric} as {scheme}, {baseline} {metric2} is far below {scheme} {metric2}." (about 20 words)
  - "Therefore, {action} beyond {distance} does not help the {app} quality for {users}." (about 15 words)
- Quotes:
  - "The VoIP application achieves a high MOS value of 4.37 with the DropTail queue because VoIP MOS is only degraded by packet loss." [P32]
  - "Although DropTail maintains about the same throughput as SPQ, DropTail video frame rate is far below SPQ video frame rate." [P34]
  - "Therefore, assisting the video traffic beyond 15 m does not help the video quality for users." [P34]

### Discussion
- absent as a section. Interpretation sits in the results paragraphs (for example "Although CHAP degrades video quality earlier, it ends up helping the FTP applications" [P34]).

### Limitations
- absent as a section. Limits are raised as plans in the conclusion ("Also planned is exploration of conditions where CHAP may be less effective" [P37]).

### Conclusion and future work
- Moves in order:
  - Restatement of the contribution [P35].
  - Summary of the simulation results in one paragraph [P36].
  - Future work in one paragraph: broader conditions, more apps, analysis, prototype [P37].
- Sentence shapes: "This paper introduces" opens the conclusion. Future work opens with "Our ongoing work involves" and then "Also planned is" and "A prototype implementation ... is planned". Tense is present for the claim and future-planned for the work.
- Templates:
  - "Our ongoing work involves evaluating {scheme} under a broader range of {conditions}." (about 14 words)
  - "Also planned is exploration of conditions where {scheme} may be less effective." (about 13 words)
  - "We are unaware of any other {area} techniques that can {benefit}." (about 13 words)
- Quotes:
  - "We are unaware of any other AP queue management techniques" [P35]
  - "CHAP retains and manages credits for all flows passing through a wireless AP." [P35]
  - "A prototype implementation of CHAP on a Linux-based AP is planned to validate the simulations" [P37]

## B. Results reporting
- How a figure is brought in and read:
  - Step 1, the figure number opens the sentence with a verb ("Figure 6 provides game performance results over the duration of the three simulations" [P33]).
  - Step 2, the panel letters are cited in the next sentence ("Figures 6d, 6e and 6f demonstrate that the jitter in packet arrivals for the game application has less variability" [P33]).
  - Step 3, one panel is then read with a number and a time point ("In Figure 6g, the MOS decreases once the first FTP application starts at 90 seconds." [P33]).
  - Step 4, the verdict is a single "show that" sentence ("Figures 6h and 6i show that both CHAP and SPQ provide nearly constant delay and jitter" [P33]).
  - Figure 7 and 8 are read the same way, with the distance sweep and a threshold ("Figure 8 graphs video playable frame rate across different distances" [P34]).
- Every distinct format used for statistics and numbers (each quoted once):
  - Two-decimal MOS: "achieves a high MOS value of 4.37" [P32].
  - Percent with a unit: "lowers Web response time by 67%" [P32].
  - Relative improvement in words: "This is about a 200% improvement over DropTail." [P32].
  - Time in ms: "one-way delay exceeds 177 ms" [P29].
  - Frame rate with an abbreviation: "plays at only 10 frames per second (fps)" [P32].
  - Percent gain stated as a range endpoint: "improve the MOS by 16% to 4.27" [P33].
  - Scale with bounds in parentheses: "ranges from 1.0 (worst) to 4.5 (best)" [P29].
  - No standard deviation, no confidence interval, no test statistic.
- Tense, person and hedging in results: present tense for the systems' results ("achieves", "provide"), past only for the simulation runs ("simulations were run" [P34]). No "we". Hedges are "about" and "approximately", used for comparisons ("about the same throughput" [P34]), and "nearly" for a visual reading ("nearly full queue" [P33]). "may" is used for conditions only ("may be less effective" [P37]). Before a number, the paper names the baseline ("DropTail" or "SPQ") so the reader has the reference point. After a number, it gives an interpretation with "Thus" or "Therefore".
- Number load: most values live in prose, not in tables. Table 1 is summarized in a caption-level sentence ("Table 1 summarizes the performance from the simulations of the four distinct applications of interest." [caption]). Figures 6 to 8 carry the time series and sweep values, read in prose. Overall rough load is about 3 to 4 numbers per 100 words; the results prose runs about 10 per 100 words.
- Most number-dense prose sentence [P32]: "SPQ lowers Web response time by 67% down to 34 ms and CHAP provides 39 ms Web response time, about a 65% improvement." (four numbers in about 23 words)

## C. Characteristic words
Non-topic words and phrases, ranked roughly by how often they recur:
1. Although (sentence-initial concession) [P1, P28, P34, P36]: "Although DropTail maintains about the same throughput" [P34]
2. While (sentence-initial contrast) [P1, P33]: "While the game application with DropTail achieves a 3.67 MOS" [P33]
3. However (contrast) [P4, P5, P34]: "However, the average home user already has difficulty" [P4]
4. Thus (conclusion from a result) [P5, P34]: "Thus, SPQ at 15 m provides no real benefit to the video" [P34]
5. Therefore (verdict after a sweep) [P34]: "Therefore, assisting the video traffic beyond 15 m does not help" [P34]; the same paragraph uses "However, all three video frame rates are near zero at 15 m" [P34]
6. Hence (result-to-cause) [P22]: "Hence video packets retain a higher priority than FTP packets." [P22]
7. Since (causal "because") [P12, P22, P23]: "Since the FTP flows always have data to send" [P22]
8. Furthermore (added point) [P10, P37]: "Furthermore, our plan is to evaluate more applications" [P37]
9. Additionally (added point) [P6]: "Additionally, flows in bad wireless locations automatically have reduced credits" [P6]
10. Namely (restating the setup) [P34]: "Namely, simulations were run with the same setup and settings" [P34]
11. Specifically (detail step) [P26]: "Specifically, an Indiana Jones movie is encoded using H.264" [P26]
12. Generally (pattern across cases) [P13]: "Generally, flows that drain credits slower have higher priority." [P13]
13. Approximately and about (approximate size or sameness) [P3, P22, P32]: "approximately 50 Mbps downstream and 20 Mbps upstream" [P3]
14. Overall (aggregate verdict) [P34]: "Overall performance is improved by lowering the priority of the application" [P34]
15. Also planned / Also (next items) [P37]: "Also planned is exploration of conditions" [P37]
16. Depending on (conditional scope) [P35]: "Depending on the flow characteristics of home wireless user activities" [P35]
17. Gracefully (degrade on purpose) [P6, P34]: "to gracefully mitigate degraded wireless conditions" [P6]
18. Unless otherwise noted (default assumption) [Figure 4 caption]: "Unless otherwise noted, all wireless nodes are 1 meter from the AP." [caption]
19. Such (demonstrative intensifier) [P34]: "Figure 7 depicts such behavior" [P34]
20. Nearly and near (approximate in a visual reading) [P33, P34]: "near zero at 15 m" [P34]

Note: the paper uses "CHAP" and "credits" as topic words and these are excluded.

## D. Against the reference profiles
- Mean sentence length (about 23 words, rough) | matches advisor | body sentences cluster near 20 to 30 words, so the 22.8 figure fits better than 21.3
- Short sentences (share) | matches neither | about 5% under 10 words (for example "Lost frames or packets are not retransmitted." [P26]), below both
- Paragraph | matches neither | body paragraphs run about 100 to 150 words with 4 to 6 sentences, longer than both reference profiles
- One-sentence paragraphs | matches neither | rare in the body (about 2 to 3 of 37), below both
- "we" per 1k words | matches neither | about 0.6 per 1k ("We propose" [P1]; "We implemented CHAP" [P23]); far below both
- "our" per 1k words | matches neither | about 0.7 per 1k ("Our simulation results show" [P8]; "Our ongoing work involves" [P37]); far below both
- Past-tense verb share | matches advisor | past used only for setup ("were run" [P34]); the overall share is low
- Present-tense verb share | matches advisor | description and results are present ("achieves" [P32])
- Related work tense | absent | no related work section
- Own earlier work | absent | no earlier work by the authors is cited
- Hedges per 1k | matches neither | about 3 per 1k ("about", "approximately", "likely", "may"), below both
- Subordinator-initial sentences | matches neither | about 8% ("Although", "While", "Since", "When"), above both
- Transition-initial sentences | matches neither | about 8% ("However", "Thus", "Therefore", "Furthermore"), above both
- "since" per 1k | matches advisor | about 0.6 per 1k ("Since SPQ uses predetermined flow priorities" [P23]), nearer 1.04 than 0.15
- "while" per 1k | matches advisor | about 1.2 per 1k (rough), nearer 2.21 than 2.65
- Citation rate per 1k | matches neither | about 2.5 per 1k (about 12 bracketed citations), below both
- Oxford comma share | matches neither | 0 of about 10 serial lists ("the ISP gateway, the broadband connection device, or the wireless AP" [P3] has none before "or")
- Spaced units ("25 ms") per 1k | matches advisor | about 5 per 1k ("54 Mbps", "1 Gbps", "90 seconds" [P33]), between the two
- "ms" per 1k / "milliseconds" per 1k | matches student | about 2.8 per 1k "ms" and 0.2 per 1k "milliseconds" ("tens of milliseconds" [P29])
- Decimals per 1k | matches neither | about 2.4 per 1k ("4.37", "4.42", "3.67", "4.27" [P32, P33]), below both
- Headline N | absent | simulation study, no participant count
- Person noun | matches advisor | "users" recurs ("home users" [P4]; "for users" [P34]); no "players"
- Descriptives | matches neither | single means with no SD ("a high MOS value of 4.37" [P32])
- Effect sizes | matches advisor | none reported; improvements are percent and ratio statements
- Caption style | matches advisor | titles are short fragments with no final period ("Figure 1: Characteristics of Network Applications")
- Definition before use | matches student | inline in the sentence ("a popular First-Person-Shooter (FPS) game" [P25])
- Conclusion future work | matches advisor | "Our ongoing work involves" [P37]; "Also planned is" [P37]
- Roadmap | matches both | one sentence with semicolon joins ("Section 2 focuses on ...; Section 3 describes ...; and Section 4 summarizes ..." [P9])
- Method sentence about the design | matches neither | "CHAP is evaluated using NS-2 [6] simulations" [P8], passive, no user study
- Nominalizations per 1k words | matches advisor | roughly 40 to 50 per 1k ("queue management scheme" [P6]; "packet transmission time" [P20])
- Numbers per 100 words | matches student | roughly 3.5, between the two profiles, nearer 3.7

## E. If a writer with the student's habits imitated this paper
1. Would write "We evaluate CHAP with a user study" or "we designed and executed". This paper instead says "CHAP is evaluated using NS-2 [6] simulations through a preliminary set of scenarios" [P8]. Use a passive simulation sentence with the simulator named in the first sentence.
2. Would drop the Oxford comma in lists of three or more, because the student profile favours it. This paper writes no serial comma even in lists of three or more, as in "source address, source port, destination address, destination port and protocol" [P12]. Match that.
3. Would open many sentences with "Since" or "Because" to state causes, because these are common in student prose. This paper uses "Since" only three times, and prefers "because" inside the sentence or "Thus," and "Therefore," for conclusions. Keep the causal clause at the end of the sentence.
4. Would use "we" and "our" for every action. This paper keeps "we" at under one per thousand words and uses "this paper" and "CHAP" as the grammatical subject ("This paper introduces" [P35]). Let the system or the paper be the subject.
5. Would write results in past tense ("CHAP achieved" or "DropTail was"). This paper writes results in present tense ("CHAP and SPQ both run at 30 fps" [P32]) and reserves past tense for the setup only ("simulations were run" [P34]).
6. Would hedge with many "might" and "possibly" sentences. This paper hedges with "about" and "approximately" for sizes and sameness only, and leaves claims unhedged ("DropTail video frame rate is far below SPQ video frame rate" [P34]). Report the claim plainly.
7. Would write "ms" as "milliseconds" in prose and attach a "+/-" or SD. This paper uses "ms" in prose and reports single means with no SD ("33 ms" [P22]; "a high MOS value of 4.37" [P32]). Do not add dispersion that the paper does not report.
8. Would write the future work as a list of what the student "will" do, or as "Future work could ...". This paper uses "Our ongoing work involves ..." and then "Also planned is ..." and "A prototype implementation of CHAP ... is planned" [P37]. Use the planned-by-construction form.

## F. Register and word choice
- Academic vocabulary (formal where a plainer word exists):
  1. amass (collect): "flows with good connectivity amass more credits" [P7]
  2. mitigate (reduce): "to gracefully mitigate degraded wireless conditions" [P6]
  3. prompted (led to): "The limitations of static QoS assignments has prompted research" [P5]
  4. ensures (makes sure): "This scheme ensures that nodes with poor connectivity" [P13]
  5. derivation (how it is derived): "The rest of this paper ... Section 2 focuses on the derivation and details" [P9]
  6. incarnation (version): "based on an earlier incarnation of the Linux process scheduler" [P14]
  7. negligible (small): "due to its negligible impact on gameplay" [P28]
  8. punishing (penalizing): "CHAP starts punishing the video application" [P34]
  9. unwatchable (cannot be watched): "in configurations where the video is unwatchable" [P34]
  10. prudent (sensible): "while still assisting the video application as much as is prudent" [P36]
  11. sustaining (keeping): "while sustaining the quality of delay insensitive activities" [P35]
  12. exploration (study): "Also planned is exploration of conditions" [P37]
  13. utilize (use): "the downstream and upstream queues utilize control information" [Figure 2 caption]
  14. burstiness (bursts): "The burstiness of Droptail packet drops causes a large degradation" [P34]
  15. unaware (do not know): "We are unaware of any other AP queue management techniques" [P35]
- Nominal style (nominalization-heavy phrases, verbatim):
  1. "queue management scheme" [P6]
  2. "static or dynamic flow classification and treatment" [P6]
  3. "packet transmission time" [P20]
  4. "significant quality improvement" [P36]
  5. "the burstiness of Droptail packet drops" [P34]
  6. "a large degradation in video frame rate" [P34]
  7. "variability in object sizes" [P30]
  8. "prototype implementation of CHAP" [P37]
- Plain spots (conversational or deliberately plain):
  1. "Thus, giving priority to a flow with poor connectivity reduces the overall QoS of wireless applications." [P5] is short and direct, with no hedge.
  2. "Lost frames or packets are not retransmitted." [P26] is a flat factual line.
  3. "This is about a 200% improvement over DropTail." [P32] is a plain comparison, with no dressing.
- Verbs:
  (a) What the study or authors do: propose, present, implement, evaluate, run, compare, plan, add, use, assume, introduce.
  Typical quotes: "We propose a Credit-based Home Access Point (CHAP)" [P1]; "this paper presents the Credit-based Home Access Point (CHAP)" [P6]; "We implemented CHAP and SPQ queuing" [P23]; "We are unaware of any other AP queue management techniques" [P35].
  (b) What the data show: show, achieve, provide, degrade, improve, lower, reduce, yield, maintain, help.
  Typical quotes: "Our simulation results show that CHAP" [P8]; "The VoIP application achieves a high MOS value" [P32]; "CHAP and SPQ both improve VoIP MOS" [P32]; "Therefore, assisting the video traffic beyond 15 m does not help the video quality" [P34].
- One-sentence fingerprint (five sentences, verbatim, 25 words or fewer):
  1. "Although DropTail maintains about the same throughput as SPQ, DropTail video frame rate is far below SPQ video frame rate." [P34]
  2. "The VoIP application achieves a high MOS value of 4.37 with the DropTail queue because VoIP MOS is only degraded by packet loss." [P32]
  3. "Therefore, assisting the video traffic beyond 15 m does not help the video quality for users." [P34]
  4. "Given the same bandwidth, flows with good connectivity amass more credits than flows with poor connectivity." [P7]
  5. "We are unaware of any other AP queue management techniques that can improve quality of delay sensitive applications without using prior configuration" [P35]
