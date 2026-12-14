# Voice: Silence is Golden? - The Effects of Silence Deletion on the CPU Load of an Audioconference (C-Conf-1994_silence)
claypool_first | 1994 | Proceedings of the IEEE Multimedia Systems Conference
(Counts are rough, from a close read of about 4,300 words. [P#] = paragraph tags in the deep-read text.)

## A. Section by section

### Abstract
- Moves in order: Problem: "This paper seeks to identify improvements that reduce audioconference CPU load." [P1] / Contribution: five improvements in one sentence, "a major contribution" [P1] / Approach: "To compare audioconference CPU load, we develop a model ..." [P1] / Hypothesis: "We hypothesize that silence deletion will improve the scalability of audio more than any of the above four improvements." [P1] / Findings: "Overall, we find ..." then a DSP contrast, then a robustness claim [P1]
- Sentence shapes: opens "This paper", "To compare", "We hypothesize", "Overall, we find". Present tense, "we" as actor, numbers spelled out, no digits.
- Templates: "This paper seeks to identify {improvements} that reduce {metric}." / "We hypothesize that {technique} will improve {outcome} more than any of the above {n} {alternatives}." / "These results hold even when {complication} and even for {scale} faster {components}."
- Quotes: "These results hold even when using compression and even for ten times faster processors, networks and DSP hardware." [P1] / "Techniques based on DSP hardware alone do not scale as well as silence deletion alone." [P1]

### Introduction (Section 1)
- Moves in order: Hook by list: "Electronic mail includes audio along with text [Thom85]." then one cited example per sentence [P2] / Rhetorical question: "Why are audioconferences becoming so important?" then "Thus" answer [P3] / Need: "Therefore, efficient CPU use is essential." [P4] / Contribution list: "The major contribution of this paper is ..." then five bulleted "How much do ...?" questions [P4] / Hypothesis: "Therefore, we hypothesize silence deletion will improve the scalability of audioconferences ..." [P5] / Implications: "Our analysis can help direct research in networks, multimedia and operating systems ..." [P6] / Roadmap: one sentence per section, "Section N ...", not semicolon-joined [P7]
- Sentence shapes: opens "Today,", "Why", "Therefore,", "Although", "Section 2 of this paper". Present tense, 8 to 25 words, one-line transition paragraphs.
- Templates: "{Field} is becoming important because {reason}." / "Therefore, {consequence} is essential." / "Section {n} of this paper describes {content}."
- Quotes: "Silence deletion detects silence, only transmitting the sound of the person who is presently speaking." [P5] / "Section 2 of this paper describes related work in distributed multimedia." [P7]

### Related work (Section 2, subsections 2.1 to 2.5)
- Moves in order: Author-led summary, cited group as subject, present tense: "Casner and Deering perform a wide-area network audioconference using UDP multicast [Casn92]." [P10] / Finding: "They find ..." or "He uses ..." [P10, P15] / Relevance: "Our model may be one of the tools they seek." [P10] / Own earlier work by name, third person: "Riedl, Mashayekhi, Schnepf, Frankowski and Claypool measure network loads ..." [P13] / Own extension: "We analyze how silence deletion affects CPU loads." [P13] / Method borrowed: "We use their analysis of their kernel buffering techniques in defining our experiment." [P19]
- Sentence shapes: author name opens about 9 of 13 paragraphs. Present tense for cited work ("measures", "views", "describes"). Citations end a clause with no space before the tag ("[Rabi75]").
- Templates: "{Author} {present verb} a {system or study} [{Cite}]." / "They find {finding} and {second finding}." / "We use their {method} in defining our experiment."
- Quotes: "They find disabling silence suppression increases average bandwidth and eliminates the gaps between packets that give routers a chance to empty their queues." [P10] / "He uses a counter process to measure CPU loads." [P15]

### Model (Section 3)
- Moves in order: Statement: "Figure 1 depicts our model of an audioconference CPU load." [P22] / Component definitions, one "X is the CPU load for ..." sentence each [P22] / Assertion: "Our model asserts we can predict audioconference CPU load from the sum of the above components." [P22] / Background with cited evidence and a two-item reason list [P23] / Four algorithms as numbered items, each with method and quality verdict [P25-P31]
- Sentence shapes: definitions parallel ("{Component} is the CPU load for {task}"). Algorithms present tense; evidence "Pilot tests suggest" or past.
- Templates: "{Component} is the CPU load for {task}." / "We consider {n} common {thing} [{Cite}]:" / "{Algorithm} is effective when {condition}, but it is not practical in real-world situations [{Cite}]."
- Quotes: "Our pilot tests indicate that this algorithm often yields poor sound quality." [P28] / "Experiments have shown that silence deletion substantially reduces network load for two reasons:" [P23]

### Micro experiments (Section 4)
- Moves in order: Purpose: "Our micro experiments were designed to measure the CPU load of audioconference components." [P32] / Method and why not the Unix time command [P33] / Validation with a number: "a factor of 30 discrepancy" [P33] / Baseline: "To obtain a baseline, we ran the counter process on a bare machine." [P34] / Validation result: "The predicted values were within the confidence intervals for the measured values." [P34] / Run length from a pilot: "Thus, we chose one 200 second counter run as one iteration." [P37] / Controls: "Since the counter process measurements are sensitive to other processes, we performed the experiments on machines in single user mode." [P36]
- Sentence shapes: past for what was done ("we ran", "we recorded"); present for what a method or table is. Longer sentences (20 to 35 words).
- Templates: "To obtain a baseline, we ran {procedure} on {condition}." / "Since {reason}, we {action} {control}." / "{Run length} was chosen to amortize {cost}; pilot tests indicated {n} iterations were needed."
- Quotes: "In our experimental runs, this situation never occurred." [P38] / "We confirmed that the speech with the sound deleted was still very understandable." [P39]

### Macro experiments (Section 5)
- Moves in order: Purpose: "In order to test the ability of our model to predict audioconference CPU loads, we measured the performance of a simple audioconferencer, Speak." [P44] / Input and reason: "We used Internet Talk Radio (ITR) files rather than real conversants." [P45] / Benefit: "This made our experiments more reproducible and gave us a large conversation sample space from which to chose." [P45] / Protocol: "We repeated each data point 5 times." [P46] / Prediction: "We predict the load from the speak processes by using the micro experiment results." [P46] / Threshold: "We therefore consider the projected results presented in Section 6 to be significant only if the differences are larger than 10%." [P48]
- Sentence shapes: procedure past, prediction present. Short declaratives; "Since" and "Because" for reasons.
- Templates: "We used {input} rather than {the realistic alternative}." / "We repeated each data point {n} times." / "We therefore consider {result} to be significant only if {threshold}."
- Quotes: "In most cases, the predicted values are within 10% of the actual values." [P48]

### Analysis (Section 6)
- Moves in order: Hedged opening claim: "suggests that our model may be a reasonable way to predict the CPU load of audioconferences." [P49] / Scope limit: "It is difficult and expensive to run experiments with many people on a large number of workstations." [P49] / Representative case: "To avoid repetition, we do our extrapolations on one machine type (IPX) with one deletion algorithm (Differential)." [P50] / Generalization: "Our results are largely independent of the type of silence deletion." [P50] / Each subsection (6.1 to 6.3.5): "What happens when ...?", then "Figure N shows ...", a reading, a one-line verdict [P51-P62]
- Sentence shapes: questions open nearly every subsection. Figure sentences present tense. Verdicts with "Thus," or "Since".
- Templates: "What happens when {condition changes}?" / "{Figure} shows the predicted effect of {change} on {measure}." / "{Option A} {verb} {quantity} compared to {Option B}."
- Quotes: "What happens when the processor becomes faster?" [P55] / "Hardware silence deletion always reduces CPU load compared to no silence deletion." [P59]

### Conclusions and future work (Section 7)
- Moves in order: Restated goal: "Our goal was to identify improvements that reduce audioconference CPU load." [P63] / Main claim with "appears" hedge: "silence deletion appears to improve the scalability of audio more than all other improvements." [P64] / Why simple algorithms suffice: "Simple silence deletion algorithms are sufficient because ..." [P64] / Weaker options, then numeric benefits [P65] / Future work as one list of open issues [P66]
- Sentence shapes: present for findings, past for goal and method. Numbers at paragraph end.
- Quotes: "There are important issues still to explore in the CPU performance of multimedia on packet-switched networks," [P66] / "Silence deletion done in a DSP chip can reduce CPU load by 50%." [P65]

### Discussion and limitations
- absent. Caveats sit inline, e.g., "The discrepancy in predicted and actual values may be due to the unforeseen costs ..." [P48].

## B. Results reporting
- How a figure or table is brought in and read: (1) pointer in present tense: "Figure 9 shows the predicted effect of an 8 times faster network protocol." [P56]; (2) setup in the same or next sentence: "Figure 8 shows the effects of faster processors for a 6-person audioconference." [P55]; (3) reading with "Notice that ...": "Notice that even the conversations without silence deletion use less than 5% of the CPU with an 8 times faster processor." [P55]; (4) number-free verdict: "Since the CPU load of the network protocol is so slight, the audioconference CPU load does not improve much" [P56]; (5) optional numeric summary: "Having both silence deletion and compression in hardware decreases total CPU load by 60%." [P60]
- Captions carry their own reading: "The graph reads from the bottom. Each piece is the sum of the pieces below it." (FIGURE 4). Fragments with a final period; scale given ("Maximum load is 200 seconds.").
- Formats (each once): confidence intervals in captions, "with 95% confidence intervals" (FIGURE 2); percentage of a whole, "decreases total CPU load by 60%" [P60]; threshold percentage, "within 10% of the actual values" [P48]; fraction in a formula, "(count on bare machine) × 1/(N+1)" [P34]; factor as words, "a factor of 30 discrepancy" [P33]; small decimal percentage, "0.001% of the mean" [P37]; units in table captions, "Units are in milliseconds." (TABLE 2).
- Tense, person, hedging: results present ("Figure 8 shows"), methods past ("we chose"). "we" for analysis, "our" for model and measures. Hedges sit on predictions: "Perhaps the audio device will eventually be made to read and write as efficiently as sending and receiving packets" [P61]. Numbers come after a comparator ("compared to", "only approximately").
- Number load: values live in prose (analysis), captions (axes, run lengths) and tables (Table 2 line fits, Table 3 macro loads). Rough density 3 to 4 numerals per 100 words in results prose. Most number-dense prose: "For 4 and 8 person audioconferences, the load without silence deletion is always greater than the load with silence deletion." [P53]

## C. Characteristic words
1. Thus, (causal opener): "Thus, if our results show what is needed to enable the CPUs to handle the conversation loads, the networks can." [P12]
2. Therefore, (causal opener): "Therefore, efficient CPU use is essential." [P4]
3. Although (concessive opener): "Although silence deletion algorithms take additional processing time, they may yield a net savings" [P5]
4. since (causal, sentence-initial): "Since the counter process measurements are sensitive to other processes," [P36]
5. may (hedge): "Our results may indicate methods that can trim audioconference CPU loads" [P14]
6. suggests / suggest (hedge): "Pilot tests suggest about 1/3 to 2/3 of the digitized speech data can be identified as pauses" [P23]
7. appears (hedge): "silence deletion appears to improve the scalability of audio" [P64]
8. approximately (approximation): "improves the CPU load by only approximately 10%." [P62]
9. only (limiter): "doing better than that improves CPU load only a little." [P62]
10. Notice that (reading cue): "Notice that even the conversations without silence deletion use less than 5%" [P55]
11. even (emphasis): "These results hold even when using compression" [P1]
12. largely (scope): "Our results are largely independent of the type of silence deletion." [P50]
13. In most cases (frequency): "In most cases, the predicted values are within 10%" [P48]
14. We confirmed (validation verb): "We confirmed that the speech with the sound deleted was still very understandable." [P39]
15. To avoid (purpose): "To avoid repetition, we do our extrapolations on one machine type" [P50]
16. indeed (emphasis): "this algorithm does, indeed, often yield poor sound quality." [P29]
17. significantly (non-statistical): "They find silence deletion significantly reduces network loads." [P13]
18. Perhaps (speculative hedge): "Perhaps the audio device will eventually be made to read and write" [P61]
19. still (continuation): "There are important issues still to explore" [P66]
20. The largest part (emphasis): "The largest part of this effect is that there is only one person speaking" [P53]

## D. Against the reference profiles
- Related work tense | matches advisor | "Casner and Deering perform a wide-area network audioconference" [P10]; present throughout 2.1 to 2.5
- Own earlier work | matches advisor | "Riedl, Mashayekhi, Schnepf, Frankowski and Claypool measure network loads" [P13]
- Effect sizes | matches advisor | none; only 95% confidence intervals (FIGURE 2, FIGURE 3)
- Caption style | matches student | "FIGURE 4. The IPX CPU load without silence deletion." (fragment, final period)
- Since per 1k | matches advisor | about 8 "since" in about 4,300 words (rough, about 1.9 per 1k)
- Citation rate per 1k | matches advisor | about 45 to 55 tags (rough, about 11 per 1k)
- Hedges per 1k | matches student | about 25 hedges (rough, about 6 per 1k; student 9.6, advisor 12.0)
- Spaced units | matches student | "a 200 second counter run" [P37]; "20 Mhz" [P32]
- Future work | matches neither | "There are important issues still to explore" [P66]
- Roadmap | matches neither | one sentence per section, not semicolon-joined [P7]
- Method sentence about design | matches neither | "Our micro experiments were designed to measure the CPU load" [P32]
- Person noun | matches neither | "participants" [P51]; "two person" [P44]; "users" only as "single user mode" [P36]

## E. If a writer with the student's habits imitated this paper
1. Would say "users" or "players" for the people in the study. This paper says "participants" and "person": "In a typical N person conversation" [P23].
2. Would write "we designed and executed a user study". This paper says what was designed and measured: "Our micro experiments were designed to measure ..." [P32].
3. Would close with "Future work could ...". This paper lists open issues: "There are important issues still to explore" [P66].
4. Would write the roadmap as one semicolon-joined sentence. This paper uses one sentence per section [P7].
5. Would report M, SD or effect sizes. This paper reports percentages, confidence intervals and loads in seconds ("Loads are in seconds." TABLE 3).
6. Would write results in past tense ("Figure 8 showed"). This paper uses "Figure 8 shows" [P55].
7. Would open results with a plain topic label. This paper opens with a question: "What happens when multicasting is used in place of unicasting?" [P57]
8. Would hedge the headline claim or state it weakly. This paper states the main claim firmly ("we find ... scale better") and hedges only the extrapolation [P49].

## F. Register and word choice
- Academic vocabulary (formal, with plainer alternative): identify ("find"), "seeks to identify improvements" [P1]; parameterize ("set"), "We parameterize our model with measurements" [P1]; amortize ("spread"), "to amortize start-up costs" [P37]; extrapolate ("project"), "we extrapolate our results to conversations" [P49]; conjecture ("suggest"), "They conjecture that ubiquitous multicast routing support" [P10]
- More academic vocabulary: utilizing ("using"), "through utilizing close to eighty percent of the CPU" [P14]; inconsequential ("small"), "has an inconsequential effect on CPU load" [P52]; nonlinearities ("unevenness"), "To avoid possible nonlinearities" [P40]; prohibitive ("too high"), "the CPU loads quickly become prohibitive" [P16]; dominate ("take most"), "checksumming and copying dominate the processing time" [P18]
- Further academic vocabulary: disproportionately ("unevenly"), "improving disproportionately to CPU speed" [P61]; reproducible ("repeatable"), "This made our experiments more reproducible" [P45]; discrepancy ("gap"), "a factor of 30 discrepancy" [P33]; insignificant ("small"), "the load from audioconferences may be insignificant" [P55]; pertain ("apply"), "pertain to the equations" [P42]
- Nominal style (verbatim): "improve the scalability of audio" [P1]; "the CPU performance benefits of five potential audioconference improvements" [P4]; "the reporting of per-process CPU consumption" [P33]; "the confidence intervals for the measured values" [P34]; "a significant decrease in network protocol load" [P56]; "Sun's implementation of UDP/IP" [P19]; "the audio device efficiency" [P61]; "results in a reduction in CPU load" [P53]
- Plain spots: "Why are audioconferences becoming so important?" [P3]; "Thus, sound is one of our most powerful forms of communication." [P3]; "are starting to grace consoles everywhere" [P2]
- Verbs: (a) what the study and authors do: measure, predict, use, develop, test, identify, compare, project, model, run. (b) what the data show: show, find, suggest, indicate, reduce, decrease, increase, scale, improve, hold. Typical quotes: "We predict the load from the speak processes by using the micro experiment results." [P46]; "They find silence deletion significantly reduces network loads." [P13]; "Pilot tests suggest about 1/3 to 2/3 of the digitized speech data can be identified as pauses" [P23]; "Figure 9 shows the predicted effect of an 8 times faster network protocol." [P56]
- One-sentence fingerprint:
  1. "What happens when the processor becomes faster?" [P55]
  2. "This is because it takes less CPU time to send a packet once than it does to remove silence from it." [P53]
  3. "Thus, we chose one 200 second counter run as one iteration." [P37]
  4. "Our analysis can help direct research in networks, multimedia and operating systems to techniques that will have a significant impact on audioconferences." [P6]
  5. "Techniques based on DSP hardware alone do not scale as well as silence deletion alone." [P1]
