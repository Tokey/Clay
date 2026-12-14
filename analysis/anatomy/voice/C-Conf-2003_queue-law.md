# Voice: Analysis of Active Queue Management (C-Conf-2003_queue-law)
claypool_lab | 2003 | Proceedings of the 2nd IEEE International Symposium on Network Computing and Applications (NCA)

Counts below are rough, read by hand from the extracted text (about 52 paragraphs, roughly 4,000 words of body text, roughly 150 sentences). Quotes are verbatim from the extraction, which has broken equation symbols; those are skipped in quotes.

## A. Section by section

### Abstract
- Moves in order: [P1] one long paragraph. (1) field framing: "Active Queue Management (AQM) is intended to achieve high link utilization with a low queuing delay." (2) prior-work claim: RED is hard to configure and gains little. (3) gap: Adaptive-RED is designed for robustness "but have not yet been evaluated." (4) contribution: a queue law model for TCP dropping and marking. (5) findings: drop-based AQM does not beat drop-tail; ECN marking can give significant goodput and delay gains.
- Sentence shapes: about 7 sentences, 25-30 words each on average (rough). Openers are the subject noun phrase ("Active Queue Management (AQM) is", "Recent studies show that", "Through queue law analysis"). Present tense for claims; the paper is the actor ("this paper confirms"). Parentheses carry acronyms ("(AQM)", "(ECN)"). No numbers.
- Templates: "{Method} is intended to achieve {goal} with a low {cost}." | "Recent studies show that {system}, one of the most well-known {class}, is difficult to configure." | "Through {method} and simulation, this paper confirms that {finding}."
- Quotes: "Recent studies show that RED, one of the most well-known AQMs, is difficult to configure" [P1]. "this paper confirms that RED-like AQM techniques that employ packet dropping do not significantly improve performance" [P1].

### Introduction
- Moves in order: [P2] background: end-to-end congestion control, FIFO drop-tail queues, their harm under persistent congestion. [P3] AQM definition and benefits, including ECN marking. [P4] theory gap: TCP AIMD response, [6] feedback model, the queue law, and what the queue law "does not clearly illustrate". [P5] contribution list in prose: model, extended queue law, ECN vs non-ECN, RED analysis. [P6] justification for studying RED-family AQM as enumerated "First ... Second ... Third ... Fourth ... Lastly". [P7] roadmap, one sentence with semicolons.
- Sentence shapes: about 28 sentences. Openers: "To prevent congestion collapse, the current Internet uses", "Active Queue Management (AQM) proposes to replace", "Understanding AQM congestion control requires knowledge", "We choose to study and evaluate RED-family AQM", "The rest of the paper is organized as follows:". Present tense for the field and for [6] claims ("[6] shows" style); past for the single prior act ("Firoiu and Borden used a feedback control model"). Authors act as "we" and "this paper" (about 5 "we" in intro). Enumerated reasons are the most structured move in the paper.
- Templates: "{Problem} can be {effect} when {condition}." | "{Prior authors} used {method} to derive {object} called {name}." | "Yet, the {prior model} in [{n}] does not clearly illustrate how {factor} affects {aspect}." | "We choose to study {method} for the several reasons: First, {reason}. Second, {reason}."
- Quotes: "Firoiu and Borden used a feedback control model for long-lived TCP flows to derive a router queue behavior model called a queue law" [P4]. "This paper develops a model for load at a router from TCP traffic" [P5]. "The rest of the paper is organized as follows:" [P7].

### Related work (absent as its own section)
- Moves in order: none as a heading. The AQM and RED background is in Section 5 (P28-P34, labelled "other"); the competing AQMs (REM, PI, AVQ) are dismissed in one sentence in [P6].
- Sentence shapes: the RED background is in present tense for the mechanism and cited findings ("Random Early Detection (RED) [10] monitors impending congestion by keeping an exponential weighted moving average"). Cited studies are reported in present tense ("studies show that RED is hard to configure").
- Templates: "{Mechanism} ({ABBR}) [{n}] {verb}s {process} by {technique}." | "{Study} shows that {system} is {property} for {condition} [{n}, {n}]."
- Quotes: "Unfortunately, studies show that RED is hard to configure for a wide-range of traffic mixes and loads" [P29]. "As an attempted to fix the problems with RED configuration over a wide-range of traffic conditions" [P30].

### Methodology or system (Sections 2, 4, 5)
- Moves in order: [P8] roadmap of the section ("In this section, we develop a simple model of traffic load"). [P9] model assumptions (one congested router, TCP only) and the prior queue law from [6]. [P10]-[P11] the stable-load equation and the RTT decomposition, with "Thus:" leading into the equation. [P14] validation setup: NS3, long-lived TCP model, bulk FTP over NewReno, an infinite queue with a fixed notification probability.
- Sentence shapes: method sentences are first person plural and active: "we ran a series of NS3 simulations", "we used bulk transfer FTP applications", "we implemented a theoretically infinite queue". Equations are introduced by a short sentence ending in a colon or "Thus:". Sentences are long (30+ words) with embedded definitions in apposition.
- Templates: "To validate {new model}, we ran a series of {n} {tool} simulations using {setup} shown in Figure {n}." | "For {component}, we used {source}, which models {property} and always has {condition}."
- Quotes: "To validate this new queue law, we ran a series of NS3 simulations using the network setup shown in Figure 1" [P14]. "we implemented a theoretically infinite queue that randomly drops or ECN marks incoming packets" [P14].

### Results or analysis (Sections 3 and 6; Section 4 comparisons)
- Moves in order: [P15]-[P16] point to the figure that shows the relationship under simulation. [P17] one sweep per figure panel, with the condition and the direction of the effect. [P18] states the limitation of the unlimited-window assumption and predicts the effect of short flows. [P19]-[P20] the variant simulation (window limits 12 and 6 packets) with a concrete count and an effect size. [P21]-[P22] implication for routers and a pointer to "ongoing work". Section 6 [P35]-[P49] repeats the pattern: prediction from the queue law, observed curve in a figure, a stated cause, and a comparison.
- Sentence shapes: Figure-led openers ("Figure 3 (middle) shows the queue law of the congested router"). Past tense for what the authors' runs did ("RED's average queue was stable up to a traffic load of 150 flows"), present tense for what the figure and the theory show ("Figure 10 shows this clearly."). Active voice with the figure or the queue law as subject. Numbers are the grammatical object of "set to", "is", "at".
- Templates: "Figure {n} ({panel}) shows {measure} for {condition}." | "At a given {x} where all of the {y} are greater than {z}, the {measure} {increases} linearly with {factor}." | "For {system}, the queue law indicates that {system} will stably manage {load} up to about {n} flows."
- Quotes: "At a given drop rate where all of the queue averages are greater than 0" [P17]. "For RED-ECN, shown in Figure 9 (left), the average queue becomes unstable at a load of 150 flows, as the queue law indicated." [P39]. "Comparing the queue behavior of each RED family AQM with the queue law shown in Figure 7 demonstrates that" [P38].

### Discussion (absent as its own section)
- Moves in order: none as a heading. The closest material is [P45] (granularity of notification probability adjustment as an extra AQM design issue, with a recommendation: "It is desirable to consider congestion level information") and [P49] (the "price" of ECN notification versus drops). [P24] gives one practical recommendation to researchers.
- Sentence shapes: recommendations in modal or evaluative form ("should be configured", "is desirable to consider", "may need to use heuristics"). Comparison sentences use "compared with" and "than" heavily.
- Templates: "{Practice} should be configured to {action} than {baseline} in order to {goal}." | "It is desirable to consider {factor} in determining {parameter}."
- Quotes: "an ECN enabled AQM should be configured to apply a significantly higher marking rate than the same AQM using packet drops" [P24]. "We believe that a common mistake that many researchers make is in using the same AQM settings for both packet drops and ECN marks" [P24].

### Limitations (absent)
- Moves in order: none as a section. Limits appear only in passing, in the figure captions and in the body: "We believe that this is because the TCP model used does not accurately model the TCP window behavior" (caption, Figure 2) and "Results from other configurations [3] show similar accuracy ... but are not presented here due to space limitations" (caption, Figure 2).
- Sentence shapes: limits are stated with "We believe that" plus a cause, never as "limitation".
- Templates: "We believe that this is because {model} does not accurately model {behavior}." | "{Result} from other configurations [{n}] show similar {property} but are not presented here due to space limitations."
- Quotes: "We believe that this is because the TCP model used does not accurately model the TCP window behavior" [Figure 2 caption].

### Conclusion and future work
- Moves in order: [P50] restates the contribution and the three TCP traffic parameters that matter. [P51] restates the RED evaluation and the headline result ("We conclude that RED family AQMs using ECN can be well-configured"). [P52] two future-work sentences: an extension to mixed ECN and non-ECN flows, and an adaptive AQM built on the queue law.
- Sentence shapes: "In this paper, we develop" opens the conclusion; "We confirmed that" and "We show that" report findings in past or present. Future work is a "Future work includes ..." sentence with no "could" or "is to" form.
- Templates: "Future work includes {extension} of our study to {condition}." | "We conclude that {system} using {mechanism} can be well-configured over a wide range of {condition}."
- Quotes: "We conclude that RED family AQMs using ECN can be well-configured over a wide-range of TCP traffic mixes" [P51]. "Future work includes extending our study to a mixture of ECN and non-ECN TCP flows." [P52].

## B. Results reporting

- How a figure is brought in and read (four steps, as in Section 3):
  1. Figure as the grammatical subject with its panel in parentheses: "Figure 3 (middle) shows the queue law of the congested router for simulations that differ only in the average round trip link delay of each source" [P17].
  2. The condition under which the reading holds, with "where": "At a given drop rate where all of the queue averages are greater than 0" [P17].
  3. The direction with the measured quantity and the sweep variable: "the average queue size increases linearly with the round trip link delay" [P17].
  4. Comparison to the predicted curve, in a trailing clause: "as the queue law indicated" [P39].
  Second example, Section 6: "In Figure 8 (left), RED's average queue was stable up to a traffic load of 150 flows, but at 200 flows it hit the maximum threshold" [P38]. The pattern is prediction first, observation second, cause third ([P41]: "We believe that the steepness of the gentle RED control function causes the unstable queue oscillation").
- Formats used for numbers (each quoted once):
  - Decimal probability: "at a drop rate of 0.01" [P19].
  - Comma list with unit at the end: "40, 80, 120 and 160 ms" [P17].
  - Range with "from ... to": "from 100 to 300 flows" [P23].
  - Ratio in words: "has to apply about twice as high a drop rate" [P20].
  - Default value in parentheses: "is set to 0.5 (the default value)" [P37].
  - Plus-sign bound: "250+ flows, in our simulations" [P40].
  - No statistical tests, no confidence intervals, no p-values, no effect sizes.
- Tense, person and hedging in results: "we" is used for what the authors did ("we set"), past tense for what runs produced, present tense for what figures show and what the queue law predicts. Hedging is light and concentrated in explanation: "We believe that", "suggests", "may need to". Numbers come after the prediction: "the queue law indicates that RED will stably manage TCP traffic up to about 200 flows" [P38], then "In Figure 8 (left) ..." gives the observed number. Ordering is always prediction, figure, observed number, cause.
- Number load: values live in prose and in the caption text (for example the "Figure 2 ... 300 TCP flows ... 20 Mbps ... 80 ms" caption). There are no tables in the text. A typical results sentence carries 1-3 numbers. The most number-dense prose sentence is [P36]: "Each simulation starts with 50 FTP-TCP flows, and 50 more FTP-TCP flows are added every 50 seconds." (four numbers in 17 words).

## C. Characteristic words

1. "Thus," (transition, sentence-initial) [P18]: "Thus, the average TCP window may not behave the same from one TCP traffic mix to another."
2. "Yet," (contrast) [P4]: "Yet, the queue law in [6] does not clearly illustrate how different TCP traffic parameters affect the traffic control aspect of AQM."
3. "However," (contrast) [P23]: "However, as the congestion notification probability increases, the average queue length for TCP with ECN decreases noticeably less."
4. "Unfortunately," (problem marker) [P29]: "Unfortunately, studies show that RED is hard to configure for a wide-range of traffic mixes and loads."
5. "Moreover," (additive) [P4]: "Moreover, the queue law does not fully address congestion control with ECN."
6. "Furthermore," (additive, claim-strengthening) [P49]: "Furthermore, Adaptive RED-ECN is able to achieve a packet loss rate very close to zero."
7. "In addition," (additive) [P49]: "In addition, as mentioned in Section 4, ECN enabled AQM can be more stable than AQMs without ECN."
8. "In turn," (causal chain) [P6]: "In turn, a general queue law can be revalidated through evaluation with RED configurations."
9. "suggests" / "suggesting" (reporting verb, hedge) [P25]: "suggesting that there exists a mark rate that can keep the average queue length low."
10. "believe" (hedge on own claim) [P24]: "We believe that a common mistake that many researchers make is in using the same AQM settings."
11. "clearly" (intensifier on figure claims) [P43]: "with non-adaptive versions of RED clearly shows the benefits of adjusting."
12. "Although" (concessive opener) [P29]: "Although it is possible to make an ill-configured RED queue a well-configured RED queue for a certain range of traffic."
13. "since" (causal, mid-sentence) [P6]: "since RED congestion control mechanisms are relatively well-understood and are commonly used as a benchmark."
14. "such as" (exemplification) [P21]: "the number of flows ( ), round-trip link delay for each flow ( ), service rate ( ), and average TCP window size" (the list is introduced with "such as" in [P45]: "number of active flows and average RTT").
15. "in terms of" (dimension marker) [P3]: "improve network performance in terms of delay, link utilization, packet loss rate and system fairness."
16. "for example," (exemplification) [P20]: "For example, the simulation with smaller cwnds (6 packet limit) has to apply about twice as high a drop rate."
17. "as shown in Section" (cross-reference) [P32]: "Yet, as shown in Section 6, the gentle slope can still be too steep, making the control system unstable."
18. "well-configured" (in quotes, term of art) [P29]: "a “well-configured” RED queue may be stabilized if there exists a".
19. "Recent studies show that" (reporting frame) [P1]: "Recent studies show that RED, one of the most well-known AQMs, is difficult to configure."
20. "First, ... Second, ... Third," (enumerated sequence) [P24, P25, P26]: "First, an ECN enabled AQM should be configured to apply a significantly higher marking rate."
Also present, not counted: "ongoing work" [P22] ("Such changes are part of our ongoing work."), "in order to" [P24], "a common mistake" [P24], "Figure 10 shows this clearly." [P49].

## D. Against the reference profiles

Rough counts from the extracted text; "matches" is only given where the paper gives clear evidence. Rows with no evidence are skipped.

- Mean sentence length | matches advisor | sentences average about 24-26 words (rough); many 25-35 word sentences, e.g. [P9] with its long relationship clause.
- Short sentences (share) | matches advisor | about 8-10% of sentences under 10 words: "Figure 10 shows this clearly." [P49], "Such changes are part of our ongoing work." [P22].
- Paragraph | matches neither | paragraphs average roughly 100 words and 4-5 sentences (longer than both profiles).
- One-sentence paragraphs | matches neither | about 6 of 45 paragraphs (about 13%), below both profiles. Examples: [P8], [P22], [P27].
- "we" per 1k words | matches student (rough) | about 20 "we" in the body (rough, low double digits per 1k at most); "we ran", "we used", "we implemented".
- "our" per 1k words | matches student (rough) | "our" recurs in phrases like "our queue law", "our TCP traffic load model", "our ongoing work", about 30 in the body (rough).
- Past-tense verb share | matches neither | mixed: past for the authors' runs ("was stable", "hit") and cited work ("Firoiu and Borden used"), present for figures and theory ("shows", "indicates").
- Present-tense verb share | matches advisor (rough) | present dominates the figure-reading and cited-claim sentences ("Figure 10 shows", "studies show", "[6] shows").
- Related work tense | matches advisor | cited claims use present: "Recent studies show that RED" [P1], "[6] shows that a 'well-configured' RED queue" [P29]; one past "used" [P4] is the single exception.
- Own earlier work | matches advisor (weak) | "Results from other configurations [3] show similar accuracy" (caption); cited with third person.
- Hedges per 1k | matches student (rough) | about 10 per 1k: "may", "can", "suggests", "believe", "may need to".
- Subordinator-initial sentences | matches advisor (rough) | about 5% open with "When", "Although", "As", "Since", "While" (e.g. "When congestion is detected", "Although not shown in Figure 7").
- Transition-initial sentences | matches neither | about 15% open with "However", "Thus", "Yet", "Unfortunately", "Moreover", "Furthermore", "Second", "Third" (well above both profiles).
- "since" per 1k | matches advisor | about 1 per 1k (about 5 uses in body), e.g. [P6] "since RED is already implemented".
- "while" per 1k | matches neither | about 0.5 per 1k (2 uses), below both profiles, e.g. [P6] "while recently proposed AQM mechanisms".
- Citation rate per 1k | matches advisor (rough) | about 7 per 1k (about 30 bracketed citations, e.g. [6], [9], [4, 2]).
- Oxford comma share | matches neither | one Oxford comma ("queue size stability, throughput, and packet loss rates" [P35]) against two lists without ("packet loss rate, delay and queue oscillation" [P7]).
- Spaced units ("25 ms") per 1k | matches advisor (rough) | about 2 per 1k ("80 ms", "160 ms", "20 Mbps", "1 Kbyte"); low against both profiles.
- "ms" per 1k | matches advisor | about 1 per 1k ("40, 80, 120 and 160 ms" [P17]).
- "milliseconds" per 1k | matches neither | 0 uses.
- Decimals per 1k | matches neither | about 1 per 1k ("0.01", "0.5", "0.1"), below both profiles.
- Headline N | matches neither | no headline participant count; numerals only ("50 FTP-TCP flows" [P36]).
- Person noun | matches neither | "researchers" [P24]; no "users" or "players".
- Effect sizes | matches advisor | none reported; no test statistics.
- Caption style | matches advisor | short figure titles are noun phrases with no final period ("Figure 10. Packet Loss Rate", "Figure 5. Queue Law: Drop vs. Mark"); Figure 1 is the one exception ("Figure 1. Simulation Network Setup.").
- Definition before use | matches advisor | "queue law" is defined in a separate sentence before the results, e.g. [P4] "a router queue behavior model called a queue law."
- Conclusion future work | matches neither | "Future work includes ..." with no "could" and no "our future work is to".
- Roadmap | matches advisor and student (both) | one sentence, semicolon-joined: [P7] "Section 2 derives ...; Section 3 illustrates ...".
- Method sentence about the design | matches student | "we ran a series of NS3 simulations" [P14].
- Nominalizations per 1k words | matches advisor (rough) | dense -tion and -ity nouns ("congestion notification probability", "stability of the control system"), roughly 45-55 per 1k.
- Numbers per 100 words | matches student (rough) | about 3-4 per 100 words, counting figure and section numbers.

## E. If a writer with the student's habits imitated this paper

1. Heavy "our" and passive-free first-person plural with a fixed "in this section, we" opener: this paper uses "we" sparingly and leans on "this paper" and "the queue law" as the actor ("this paper confirms", "the queue law indicates"). Instead of "we show", write "the queue law illustrates" or "this paper develops".
2. Writing "we designed and executed" for the method: this paper says "we ran a series of NS3 simulations using the network setup shown in Figure 1" [P14], which is terser and attaches the method to the figure.
3. Using short, punchy one-line paragraphs and "Yes/Interestingly" openers: this paper rarely does this. Its one-line paragraphs are declarative and carry the claim ("Such changes are part of our ongoing work." [P22]), and most paragraphs run 4-5 sentences.
4. Treating the figure as a passive background: this paper makes the figure the subject with panel in parentheses ("Figure 8 (left), RED's average queue was stable up to a traffic load of 150 flows" [P38]), then states the condition with "where" and ends on a comparison to the queue law.
5. Leaving numbers as plain numerals with no units spacing and no decimal patterns: the paper keeps "80 ms" and "20 Mbps" with a space, and the few decimals are bare ("0.01"). Instead of "40 ms and 80 ms", it uses a single list "40, 80, 120 and 160 ms" [P17].
6. Writing "limitations" as a separate section or as a hedged clause at the end: this paper has none. It places caveats in figure captions ("We believe that this is because the TCP model used does not accurately model the TCP window behavior") and in the body.
7. Using "Future work could" or "Our future work is to": this paper writes "Future work includes extending our study to a mixture of ECN and non-ECN TCP flows." [P52], with no modal.
8. Heavy hedging ("could", "might", "possibly") in the results: this paper uses a few flat claims ("Figure 10 shows this clearly." [P49], "clearly shows the benefits" [P43]) and reserves "We believe" for causes and recommendations ([P24], [P41]).

## F. Register and word choice

- Academic vocabulary (formal, non-topic words where a plainer word exists):
  1. "thoroughly" for "fully": "has not yet been thoroughly evaluated" [P6].
  2. "viable" for "workable": "shows promise as a viable AQM" [P6].
  3. "heuristics" for "rules of thumb": "AQM mechanism may need to use heuristics to estimate" [P45].
  4. "stabilized" for "steadied": "the average queue length can be more easily stabilized" [P26].
  5. "intersect" for "meet": "a feedback control slope that can intersect the queue law curve" [P33].
  6. "loosens the bound" for "relaxes the limit": "This modification loosens the bound on the average queue length" [P32].
  7. "proper" for "right": "by finding the proper drop/marking slope" [P44].
  8. "degrading" for "worsening": "degrading system instability and bandwidth fairness" [P2].
  9. "correspondingly" for "respectively": "700 and 1300 correspondingly" [P19].
  10. "in conjunction with" for "with": "used in conjunction with ECN over AQM with packet drops" [P5].
  11. "attempted" for "attempt": "As an attempted to fix the problems" [P30].
  12. "ensure" for "keep": "RED drops all incoming packets to ensure a low average queuing delay" [P29].
  13. "depict" for "show": "we depict additional congestion signaling issues" [P5].
  14. "carefully analyze" for "examine closely": "carefully analyze the performance of RED-family router queue management mechanisms" [P5].
  15. "substantial" for "large": "demonstrating the substantial benefits of AQM" [P5].
- Nominal style (noun-heavy phrases built on nominalizations, verbatim):
  1. "congestion notification probability and capacity of the router" [P9].
  2. "the difference between the stable state mark rate and the stable state drop rate" [P25].
  3. "the granularity of congestion notification probability adjustment" [P45].
  4. "the steepness of the gentle RED control function" [P41].
  5. "degrading network performance in terms of packet loss rate and fairness" [P48].
  6. "affects the stability of the control system" [P45].
  7. "queue size stability, throughput, and packet loss rates" [P35].
  8. "the complexity for AQM design is high compared with the potential gain" [P49].
- Plain spots (deliberately plain or conversational):
  1. "Drop-tail does not actively drop packets, so the drop distribution that results from buffer overflow" [P47].
  2. "Figure 10 shows this clearly." [P49].
  3. "a common mistake that many researchers make is in using the same AQM settings" [P24] (conversational, with the scare-quoted "price" in [P49] as a second example).
- Verbs:
  (a) what the study or authors do: develop(s), derive, illustrate, evaluate, compare, extend, configure, depict, analyze, confirm. Most typical four with one quote each: "develops" ("This paper develops a model for load at a router from TCP traffic" [P5]); "illustrate" ("We illustrate the effect of limited TCP window growth" [P19]); "compare" ("Comparing the queue behavior of each RED family AQM with the queue law" [P38]); "confirm" ("this paper confirms that RED-like AQM techniques" [P1]).
  (b) what the data show: show(s), indicates, suggests, demonstrates, reveals, predicts, stabilizes. Most typical four with one quote each: "shows" ("Figure 10 shows this clearly." [P49]); "indicates" ("the queue law indicated" [P39]); "suggests" ("and suggests that all the RED family queue mechanisms" [P47]); "reveal" ("reveal interesting AQM congestion feedback control issues" [P6]).
- One-sentence fingerprint (the sentences a reader would most easily attribute to this author):
  1. "Figure 10 shows this clearly." [P49]
  2. "We believe that a common mistake that many researchers make is in using the same AQM settings for both packet drops and ECN marks" [P24]
  3. "Thus, the benefits of ECN should still be effective, even under a heavy TCP traffic load." [P25]
  4. "Such changes are part of our ongoing work." [P22]
  5. "We illustrate the 2nd and 3rd points further in Section 6." [P27]
