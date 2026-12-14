# Voice: Packet Dispersion in IEEE 802.11 Wireless Networks (C-Conf-2006_wireless-model)
claypool_lab | 2006 | Second IEEE International Workshop on Performance and Management of Wireless and Mobile Networks

## A. Section by section

Note: the extraction puts the ns-2 extension and wireless-issues text under "II-A" and "II-B", but the roadmap [P4] places them in Section III. Counts below are rough estimates from reading (about 81 paragraphs, roughly 4,000 to 4,500 words, roughly 200 sentences).

### Abstract
- Moves in order: [P1] problem: dispersion tools built for wired networks give inaccurate results on wireless; [P1] approach: analytic model, checked with an extended ns-2 and an 802.11b testbed; [P1] findings: dispersion measures effective capacity and achievable throughput; [P1] scope: mean and variance under channel factors.
- Sentence shapes: 4 sentences, all long (about 15 to 50 words). Openers: "However, current packet dispersion techniques" [P1], "This paper develops an analytical model" [P1], "Utilizing the model, this study shows that" [P1]. Present tense for findings; "this paper" or "this study" is the actor; passive for setup ("is analyzed"). The last sentence stacks a list of factors. No numbers.
- Templates:
  - "However, current {technique} were developed for {original setting} and can provide inaccurate results in {new setting}." (16 words)
  - "This paper develops an analytical model to investigate {phenomenon} in {setting}."
  - "Utilizing the model, this study shows that {measure A} measures {quantity B} instead of {quantity C} as in {setting}."
  - "Additionally, {statistic} of {measure} is analyzed while considering the impact of {factors}."
- Quotes: [P1] "This paper develops an analytical model to investigate packet dispersion behavior in wireless networks." [P1] "Utilizing the model, this study shows that packet dispersion measures effective capacity and achievable throughput"

### Introduction
- Moves in order: [P2] problem: bandwidth estimation matters to applications, but wired-era tools err on wireless; [P2] causes: retries and rate adaptation under bad channels; [P3] gap: few WLAN models, and prior work simplifies conditions; [P3] contribution: analytic plus simulation model, two new measures, a fluid model is not applicable; [P3] validation and a "preliminary" self-label; [P4] roadmap.
- Sentence shapes: openers "Active bandwidth estimation involves end-host metrics" [P2], "The differences in wired and wireless" [P3], "Thus, reducing measurement errors and improving performance" [P3], "Therefore, this investigation puts forth" [P3]. Present tense. Actor is "this investigation" or "this paper", never "we". Sentences 20 to 45 words. Acronyms are introduced with parentheses or brackets ("Content Distribution Networks (CDN)", "wireless local area networks (WLANs)").
- Templates:
  - "{Mechanism} such as {retries} and {adaptation} cause {measure} errors when {condition} include {factor}." (about 16 words)
  - "While {prior work} has demonstrated {effect}, it is difficult to improve {tool} without {missing model}." (15 words)
  - "Therefore, this investigation puts forth both an analytic and a simulation model for {setting}."
  - "The paper is organized as follows." followed by one "Section N summarizes/discusses/uses ..." sentence per section.
- Quotes: [P2] "they can yield inaccurate results in wireless networks"; [P3] "Therefore, this investigation puts forth both an analytic and a simulation model for WLANs"; [P3] "Armed with analytic models, simulation tools and network measurements, this paper is a preliminary study"

### Related work (Section II, bandwidth estimation techniques)
- Moves in order: [P5] define end-to-end capacity and available bandwidth, each with a citation; [P5] list competing techniques and scope the paper to packet dispersion; [P6] prior packet-dispersion tools and their enhancements; [P7] mechanism of packet pair and packet train; [P8 to P9] equation and capacity estimate; [P10] deployment claim (a commercial tool).
- Sentence shapes: openers "Packet pair dispersion sends two equal-sized packets" [P7], "Since packet dispersion provides faster measurement times" [P10], "Packet dispersion techniques, including packet pair and packet trains," [P6]. Cited work is the grammatical subject in present tense ("Subsequent research and tools ... provide enhancements" [P6]). Definitions are appositives inside the sentence, with the citation attached ("Capacity, the maximum possible bandwidth that a link or end-to-end path can deliver [1], is usually determined by"). Passive for common practice ("is usually determined"). Sentence load is moderate.
- Templates:
  - "{Technique}, including {A} and {B}, measure the end-to-end {quantity} of a network path [{n}]."
  - "{Concept}, the {definition} [{n}], is usually determined by {method}."
  - "Since {technique} provides {advantage} and induces {cost} than {alternatives}, it has been adopted by {users}." (about 18 words)
- Quotes: [P7] "Packet pair dispersion sends two equal-sized packets back-to-back into the network." [P10] "Since packet dispersion provides faster measurement times and induces less network load"

### Wireless simulation and issues (Section III; labeled II-A and II-B in extraction)
- Moves in order: [P11] gap: ns-2 has 802.11 MAC pieces but no rate control; explains rate-control algorithms and ARF; [P12] RBAR mechanism and its limit in basic mode; [P13] implementation details, then a figure reading; [P14] fading extension, then a figure reading; [P15] one-sentence roadmap for the issues; [P16 to P18] causes: retries, cross traffic, contention, backoff; [P19] simulation setup with numbers; [P20] reading of Figure 4 and an interpretive closing.
- Sentence shapes: openers "While ns-2 provides IEEE 802.11 components" [P11], "Under most wired channel conditions, ARF outperforms" [P11], "Starting with an RBAR simulation module" [P13], "Dynamic rate adaptation impedes bandwidth estimation" [P19]. Present for mechanisms and results; past or passive for the authors' own build ("RBAR was re-implemented in NS 2.27" [P13]). "Figure N" is often the subject of simulation sentences. Sentences 15 to 30 words; dense with acronyms and labels (RBAR (labeled "Multiple Rate")).
- Templates:
  - "While {tool} provides {components}, it lacks {missing component}." (about 12 words)
  - "{Mechanism} {verb} {measure}, because {reason}."
  - "Figure {n} provides {measure} versus {variable} for {setup}."
  - "Average {metric} is measured using {size} packets for a single {flow} flow with {option} enabled."
- Quotes: [P11] "Under most wired channel conditions, ARF outperforms fixed-rate 802.11" [P13] "Average throughput is measured using 1000-byte packets for a single CBR flow with RTS/CTS enabled." [P19] "Each CDF curve represents estimates from 1000 packet pairs sent over the wireless network."

### Model (Section IV; validation in IV-B)
- Moves in order: [P21] section purpose; [P22] assumptions (last-hop WLAN is the bottleneck, no crossing traffic); [P23] goal stated as E[T] and V[T]; [P24 to P37] build from Bianchi and Chatzimisios et al. equations, with definitions after each equation; [P38 to P41] the new dispersion model, and a note that Cest is not throughput; [P42 to P43] contention and channel simplifications; [P44 to P51] variance model with Delta-method approximation; validation moves below.
- Sentence shapes: openers "This section develops an analytical model" [P21], "Our packet dispersion model is built from two Markov chain models" [P24], "From these previous models, we build a new model" [P38], "Capturing packet transmission delay is key" [P22]. Equations are introduced by a sentence ending in a colon ("is:", "is given by:") and followed by "where" or a symbol gloss. Symbols are defined in fragments ("where Wmin is the initial contention window size, m is the maximum number of backoff stages"). Present tense for equations; past for the authors' setup ("was modified", "were repeated").
- Templates:
  - "This section develops an analytical model based on existing {models} to explore the relationship between {A} and {B}." (about 18 words)
  - "The {quantity} is characterized by {mean} and {variance} for a given {system} that includes {factors}."
  - "{Symbol} is the {definition}, and {symbol2} is the {definition2}:"
  - "Assuming {condition}, the {quantity} can be approximated by {method} using second-order Taylor expansions."
- Quotes: [P22] "While not necessarily true for all flows, this assumption decouples wireless behavior from other issues" [P24] "Our packet dispersion model is built from two Markov chain models" [P38] "From these previous models, we build a new model for wireless packet dispersion."
- Validation (inside the model block; IV-B): [P52] two validation sets and Table I parameters; [P53] numerical solution because no closed form exists; [P54] ideal case and simplified equation; [P55] testbed description; [P56] explanation of the gap, attributed to the management-frame rate; [P57 to P59] random topology and saturation setup; [P60 to P61] error metric defined, then a qualitative summary and a pointer to an outside report ("Additional details ... are in [27]").
- Quotes: [P56] "With RTS/CTS enabled, the measurement results are slightly higher than the model and simulation." [P61] "shows a close match between the model and simulations for both ideal and bit error channels."

### Analysis (Section V; results on estimates and on variance)
- Moves in order: [P62] scope assumption (no crossing traffic, all dispersion at the AP); [P63] define effective capacity and split into non-saturated and saturated cases; [P64 to P65] effective capacity equations; [P66 to P67] define achievable throughput and the ordering A <= At <= Ce; [P68 to P70] saturated case and packet trains; [P71] admits the mixed-conditions problem; [P72 to P75] results: packet size, rate adaptation, BER, RTS/CTS crossover; [P76 to P79] variance results: load, packet size, BER.
- Sentence shapes: "Understanding packet dispersion in wireless networks, requires separating the non-saturated and saturated scenarios." [P63] (comma splice). "Hence, average packet pair dispersion represents the average time used to forward one single packet." [P66]. "Figure 8 shows that the packet pair estimates are nearly the same" [P69]. "Achievable throughput decreases as the BER increases." [P74]. "Larger packet sizes yield a relatively larger variance." [P78]. Present tense for results. Actors are "the model", "the simulation", "the packet pair estimates", "this figure". No "we" and no "users".
- Templates:
  - "{Factor} {verbs} {measure} because {mechanism}."
  - "Figure {n} shows {quantity} for {setup} as {factor} varies."
  - "As the {factor} increases, the {measure} decreases because {mechanism}."
  - "This figure demonstrates why {option} is {state} in most {setting}."
- Quotes: [P69] "Figure 8 shows that the packet pair estimates are nearly the same as the average CBR throughput for both the model and simulations." [P75] "This figure demonstrates why RTS/CTS is disabled in most wireless networks." [P76] "As the traffic load increases, the standard deviation decreases because more contending sources more evenly distribute backoff delay across multiple estimates."

### Conclusion and future work (Section VI)
- Moves in order: [P80] restate the model and validation; enumerated observations written inline ("1. ... 2. ...") with definitions and correlations; [P81] ongoing work (testbed evaluation under saturation, contention and rate adaptation); [P81] other future work (use the model in real networks).
- Sentence shapes: "This paper presents an analytic model to investigate packet dispersion behavior" [P80], "Our ongoing work involves further evaluation" [P81], "Other possible future work may include" [P81]. Present tense. Results are summarized as correlations ("have positive correlation with", "has a negative correlation with").
- Templates:
  - "{Study} presents an analytic model to investigate {phenomenon} in {setting}."
  - "{Factor} has a {positive or negative} correlation with {A} and a {positive or negative} correlation with {B}."
  - "Our ongoing work involves further evaluation of {model} in {setting} under a variety of {conditions}."
  - "Other possible future work may include {improvement} by utilizing {model} in actual {setting}."
- Quotes: [P80] "The packet size and link rate have positive correlation with both the bandwidth estimations and variances of the estimations." [P81] "Other possible future work may include the improvement to bandwidth estimation techniques by utilizing the model in actual wireless networks."

### Discussion: absent as a heading
- Interpretation sits inside Section V paragraphs (for example [P67] and [P71]). No separate discussion section.

### Limitations: absent as a heading; scope limits sit inside method paragraphs
- Limitation sentences appear in [P17] ("crossing traffic effects in WLANs are not considered further in this paper.") and [P43] ("Instead, our simplified model only uses BER to characterize the channel condition"). Limits are stated as design choices, not as a closing section.

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. The sentence names the figure and the axes: "Figure 2 provides ns-2 throughput results versus separation distance" [P13].
  2. The setup follows in the same paragraph, with numbers: "Each CDF curve represents estimates from 1000 packet pairs" [P19].
  3. The lines are read by label: "RBAR (labeled "Multiple Rate") dynamically adjusts the rate downward as distance increase" [P13].
  4. A causal clause or a second sentence gives the mechanism ("because", "due to").
  5. A generalizing closer follows ("This clearly shows", "This figure demonstrates why").
- Example 1 [P74]: "Figure 10 shows the packet dispersion results of the model and simulation for 1500-byte packets" then "Achievable throughput decreases as the BER increases."
- Example 2 [P75]: "Figure 11 uses the model to illustrate the crossover point for 1500-byte packets" then "This figure demonstrates why RTS/CTS is disabled in most wireless networks."
- Every distinct format for statistics and numbers (each quoted once):
  1. Spaced unit: "a 10 Mbps CBR flow" [P69]
  2. Hyphenated compound (number and unit): "1500-byte packets" [P59] (the paper also uses "1500 bytes" [P55], so the spacing is not consistent)
  3. Exponent notation, with inconsistent spacing: "a uniform bit error rate of 5.0×10−4" [P19] versus "1 × 10−5" [P60]
  4. Range: "varied the packet size from 100 to 1500 bytes" [P55]
  5. Approximation in prose: "at about 1.8 Mbps" [P20]
  6. Threshold in words plus numerals: "less than five nodes" [P76] and "more than 57 fully loaded nodes" [P75]
  7. Inequality chain: "A ≤At ≤Ce" [P67]
  8. Sample count: "from 500 packet pairs" [P58]
  No means with SD, no M(SD), no p-values and no effect sizes appear.
- Tense, person and hedging in results: present tense for what the figures show ("Figure 8 shows", "the packet pair estimates are"). The authors' own simulation setup is in past or passive ("was created", "were repeated"). "We" is almost absent in results. Hedges are light and are placed before the number ("at about", "approximately", "slightly", "almost", "nearly"). Strong intensifiers are used for claims ("clearly shows", "significantly impacted", "dramatically" [P72]). Validation is qualitative ("a close match") rather than numeric.
- Number load: values live mainly in prose (inline, many numerals), in about 14 figures (CDFs, curves, error bars), and in Table I (parameters) and Table II (validation errors, not restated in the text). A typical results sentence carries 1 to 3 numbers. Most number-dense prose sentence [P20]: "the estimated bandwidth of the ideal channel is uniformly distributed over the range of 3.1 Mbps to 4.1 Mbps". That sentence has 2 range endpoints; with "1.8 Mbps" in the next clause, the paragraph carries about 6 numbers in 4 sentences.

## C. Characteristic words
1. "Therefore," [P3]: "Therefore, this investigation puts forth both an analytic and a simulation model"
2. "However," [P12]: "However, RBAR is not available in basic mode where RTS/CTS is disabled."
3. "Since" (causal opener) [P10]: "Since packet dispersion provides faster measurement times"
4. "While" (concessive opener) [P22]: "While not necessarily true for all flows"
5. "Moreover," [P75]: "Moreover, BER increases the crossover point where RTS/CTS achieves higher throughput"
6. "Furthermore," [P77]: "Furthermore, packet dispersion variance also provides additional information"
7. "Hence," [P19]: "Hence, wireless bandwidth estimation changes with the same granularity."
8. "Namely," [P16]: "Namely, dispersion between packet pairs can be compressed or expanded"
9. "Thus" (mid-sentence) [P76]: "Thus the time slot variance dominates the overall variance"
10. "Emphasizing" (framing verb) [P63]: "Emphasizing this difference, the term effective capacity indicates"
11. "clearly" (intensifier) [P20]: "This clearly shows the packet dispersion technique is significantly impacted"
12. "significantly" (intensifier) [P72]: "packet size significantly impacts the measurement of wireless network throughput"
13. "relatively" (hedge) [P13]: "have a relatively fixed throughput as the distance increases"
14. "nearly" (hedge) [P69]: "the packet pair estimates are nearly the same as the average CBR throughput"
15. "in most" (scope hedge) [P75]: "This figure demonstrates why RTS/CTS is disabled in most wireless networks."
16. "can be used to predict" (modal) [P73]: "the model can be used to predict the effective capacity"
17. "may be needed" (modal hedge) [P71]: "other techniques may be needed to remove MAC layer retries"
18. "approximately" (hedge with number) [P74]: "As the BER reaches approximately 1 × 10−3"
19. "is left as future work" (deferral) [P43]: "modeling the effects of such channel conditions on packet dispersion is left as future work."
20. "a preliminary study" (self-label) [P3]: "this paper is a preliminary study of bandwidth estimation techniques"

## D. Against the reference profiles
Rough counts are marked "rough". Rows with no clear evidence are skipped.
- Mean sentence length | matches advisor | rough mean about 23 to 25 words; long clause chains such as [P63]
- Short sentences (share) | matches advisor | roughly 1 in 10; e.g. "Larger packet sizes yield a relatively larger variance." [P78]
- Paragraph | matches advisor | rough: most paragraphs 2 to 4 sentences, about 60 to 80 words
- One-sentence paragraphs | matches neither | about 8 to 10 of 81 (about 11%), below both; e.g. [P21] "This section develops an analytical model based on existing IEEE 802.11 wireless network models" (one sentence)
- "we" per 1k | matches neither | about 2 to 3 uses total, e.g. "we build a new model" [P38]; well under both
- "our" per 1k | matches neither | about 4 to 5 uses, e.g. "our simplified model only uses BER" [P43]; under both
- Past-tense share | matches advisor | past is limited to the authors' setup, e.g. "A random simulation topology was created" [P57]
- Present-tense share | matches advisor | present dominates background and results, e.g. "Bianchi [24] uses a Markov model" [P24]
- Related work tense | matches advisor | present for cited work: "Chatzimisios et al [25] extend this model to include transmission error effects" [P24]
- Own earlier work | matches student | passive or third person: "RBAR was re-implemented in NS 2.27" [P13]; one first-person exception ("Our documented RBAR implementation is available online")
- Hedges per 1k | matches advisor | rough, about 10 per 1k: "may", "can", "approximately", "relatively", "slightly", "generally"
- Subordinator-initial sentences | matches neither | roughly 15 to 20 of about 200 sentences (about 8%), above both; e.g. "While frame retries reduce packet loss" [P16]
- Transition-initial sentences | matches neither | roughly 25 of about 200 (about 12%), well above both; e.g. "Therefore, the model can be used to predict" [P73]
- "since" per 1k | matches advisor | about 9 uses in about 4,300 words (about 2 per 1k): far above the student's 0.15, near the advisor's 1.04
- "while" per 1k | matches advisor | about 8 to 10 uses (about 2 per 1k): close to the advisor's 2.21; e.g. "While frame retries reduce packet loss" [P16]
- Citation rate per 1k | matches neither | rough, about 60 bracketed citations in about 4,300 words (about 13 per 1k): above both; e.g. "[9], [10], [11]" [P6]
- Oxford comma | matches neither | no serial comma in any list: "packet size, link rate, bit error rate and RTS/CTS" [P1]
- Spaced units ("25 ms") per 1k | matches student | many spaced units: "a 10 Mbps CBR flow" [P69], "1.8 Mbps" [P20]
- Decimals per 1k | matches neither | about 2 per 1k, below both; e.g. "1.8 Mbps" [P20]
- Descriptives | matches neither | no M(SD) format: "the mean and standard deviation of error are defined as the average and standard deviation of the E values" [P61]
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | short noun-phrase captions, no final period: "Fig. 2. Throughput comparison as distance increases" (extraction)
- Definition before use | matches neither | definitions are inline appositives within the sentence, not a separate sentence before a figure: "Capacity, the maximum possible bandwidth that a link or end-to-end path can deliver [1]" [P5]
- Conclusion future work | matches advisor | "Other possible future work may include the improvement to bandwidth estimation techniques" [P81]
- Roadmap | matches neither | multi-sentence roadmap, not one semicolon-joined sentence: "Section V uses the model to analyze packet dispersion issues in wireless networks." [P4]
- Method sentence about the design | matches advisor (weak) | "This paper develops an analytical model to investigate packet dispersion behavior" [P1]; no "we designed and executed"
- Nominalizations per 1k | matches advisor | very dense: "packet dispersion inconsistencies and large variations in time measurements" [P16]
- Numbers per 100 words | matches student | rough, about 3 to 4 per 100 words, with many numerals in setup paragraphs [P19]
- Person noun | matches neither | "nodes", "stations", "clients" are used; no "users" or "players": "The number of sending nodes is increased from 2 to 50" [P59]

## E. If a writer with the student's habits imitated this paper
1. Heavy first person ("we designed", "our") in the framing. The paper says "This paper develops an analytical model" [P1] and uses "we" only about twice in the whole text. Use "this paper" or "the model" as the actor.
2. Too few transitions. The student's habit is about 2.6% transition-initial sentences; this paper uses one in about 8 sentences, e.g. "Hence, wireless bandwidth estimation changes with the same granularity." [P19]. Add connectives such as "Therefore," "Moreover," and "Hence," at sentence starts.
3. Short, punchy sentences. The student's habit is about 14% short sentences; this paper keeps sentences long and stacked, e.g. "Moreover, BER increases the crossover point where RTS/CTS achieves higher throughput than basic access." [P75]
4. Past tense for cited work ("Bianchi showed", "Chatzimisios found"). This paper uses present: "Chatzimisios et al [25] extend this model to include transmission error effects." [P24]
5. "Users" or "players" as person nouns. This paper uses "nodes", "stations" and "clients": "The number of sending nodes is increased from 2 to 50" [P59].
6. Serial commas in every list (student 86%). This paper has none: "packet size, link rate, bit error rate and RTS/CTS" [P1].
7. Statistics in M(SD) form or with effect sizes (dz, Bonferroni). This paper reports none and summarizes validation as "shows a close match between the model and simulations" [P61].
8. Tidy copyedited prose. The paper keeps rough edges that should not be copied: "Sections VI presents conclusions" [P4], "date rate" [P73], and a comma splice in "Understanding packet dispersion in wireless networks, requires separating" [P63].

## F. Register and word choice
- Academic vocabulary (formal, non-topic, with a plainer alternative in brackets):
  1. "puts forth" ["proposes"]: "this investigation puts forth both an analytic and a simulation model"
  2. "impedes" ["hinders"]: "Dynamic rate adaptation impedes bandwidth estimation methods"
  3. "decouples" ["separates"]: "this assumption decouples wireless behavior from other issues"
  4. "tractable" ["manageable"]: "to create tractable models"
  5. "Utilizing the model" ["Using the model"]: "Utilizing the model, this study shows"
  6. "Namely," ["That is,"]: "Namely, dispersion between packet pairs can be compressed or expanded"
  7. "Hence," ["So,"]: "Hence, average packet pair dispersion represents the average time"
  8. "thereby strongly impacts" ["and so strongly affects"]: "thereby strongly impacts bandwidth estimate accuracy"
  9. "aggressively takes bandwidth" ["grabs bandwidth"]: "it aggressively takes bandwidth from the crossing traffic"
  10. "Emphasizing this difference" ["Stressing"]: "Emphasizing this difference, the term effective capacity"
  11. "Subsequent research and tools" ["Later work"]: "Subsequent research and tools"
  12. "In-depth analysis" ["Detailed analysis"]: "In-depth analysis shows that this difference"
  13. "Armed with analytic models" ["With"]: "Armed with analytic models, simulation tools and network measurements"
  14. "can tolerate" ["withstand"]: "channel conditions can tolerate"
  15. "Moreover, BER increases" ["Also, BER raises"]: "Moreover, BER increases the crossover point"
- Nominal style (nominalizations, verbatim):
  1. "packet dispersion inconsistencies and large variations in time measurements" [P16]
  2. "wireless capacity variability over short time scales" [P1]
  3. "the measurement of wireless network throughput" [P72]
  4. "major sources of achievable throughput degradation" [P67]
  5. "the probability-based fairness for channel access" [P3]
  6. "the probability of MAC layer retries" [P78]
  7. "more packet pair estimation variance" [P78]
  8. "The impact of the channel condition on the bandwidth estimation" [P44]
- Plain spots (deliberately simple):
  1. "Larger packet sizes yield a relatively larger variance." [P78]
  2. "Achievable throughput decreases as the BER increases." [P74]
  3. "Figure 5 shows crossing traffic coming from the AP to associated clients (2)." (extraction, Fig. 5 text)
- Verbs:
  (a) What the study or authors do (top 10): develops, investigates, extends, validates, introduces, models, simulates, analyzes, compares, puts forth. Typical quotes: "This paper develops an analytical model" [P1]; "We extended the physical layer parameters" [P13]; "this investigation puts forth" [P3]; "validated" as passive ("The packet dispersion model is validated") [P1].
  (b) What the data show (top 10): shows, illustrates, depicts, demonstrates, indicates, yields, reduces, decreases, increases, clearly shows. Typical quotes: "Figure 8 shows that" [P69]; "This figure demonstrates why RTS/CTS is disabled" [P75]; "Figure 9 illustrates the relationship" [P73]; "Achievable throughput decreases as the BER increases." [P74]
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "Utilizing the model, this study shows that packet dispersion measures effective capacity and achievable throughput" [P1]
  2. "Dynamic rate adaptation impedes bandwidth estimation methods because these techniques assume a fixed capacity during the measurement." [P19]
  3. "Achievable throughput is greater than available bandwidth because it aggressively takes bandwidth from the crossing traffic" [P67]
  4. "This figure demonstrates why RTS/CTS is disabled in most wireless networks." [P75]
  5. "This clearly shows the packet dispersion technique is significantly impacted by wireless channel conditions." [P20]
