# Voice: A Quality Planning Model for Distributed Multimedia in the Virtual Cockpit (C-Conf-1996_virtual-cockpit)
claypool_first | 1996 | Proceedings of the Fourth ACM International Multimedia Conference

Counts are hand estimates from one close read (about 94 paragraphs, roughly 200 to 230 sentences). "About" means within about 20 percent.

## A. Section by section

### Abstract ([P1], one paragraph)
- Moves: future-tense hook on stressed systems [P1]; new model built on user-perceived quality; applied to a DIS flight simulator; findings preview with a conditional about networks.
- Shapes: 6 sentences, "we" or a plain claim subject; openings "Tomorrow's multimedia applications will", "We have developed", "We have applied", "We investigate", "We find". Present for findings, present perfect for own contribution. Long comma-joined sentences (25 to 35 words). No citations.
- Templates: "We find {X} is the current bottleneck in {quality}, but {Y} will be needed to meet {requirement}." / "We have applied our model to {system}, a {domain} {tool}."
- Quotes: "We find processor performance is the current bottleneck in application quality" [P1]; "Tomorrow's multimedia applications will stress all parts of a computer system." [P1]

### Introduction ([P2] to [P7])
- Moves: scale hook with "Today," / "Tomorrow," / "Soon," anaphora and cited user counts [P2]; capacity-planning gap [P3]; contribution "We have developed a new capacity planning model" [P3]; process roadmap as five short "We ..." sentences, not semicolon-joined [P4]; application background [P5]; DIS background with one ARPA estimate [P6]; "Our objective is to enhance our understanding" [P7].
- Shapes: openings "Today, there are many", "Today, two to tens of users", "Soon, tens, hundreds and perhaps", "We start with a", "Our objective is to". Present tense, "we" as actor, 12 to 30 words; roadmap steps 6 to 10 words.
- Templates: "Today, {group} can {activity}. Tomorrow, {larger group} will {activity} in {setting}." / "We {verb} {model}, {verb} {components}, and {predict} {effect}."
- Quotes: "Today, two to tens of users can communicate through a computer audioconference." [P2]; "Soon, tens, hundreds and perhaps even thousands of soldiers will train for combat" [P2]; "Lastly, we change the model components to reflect alternate configurations" [P4]

### Related work ([P8] to [P19])
- Moves: one-sentence section roadmap "In this section, we show how..." [P8]; per-subsection survey then a positioning sentence ("We build upon", "We use quality planning to determine", "We use SPEC results to make predictions") [P10, P17, P19]; subsections Quality, GIS, Capacity Planning, Networks, Benchmarks.
- Shapes: groups take present perfect ("Researchers have studied"); a single named study takes simple past ("Lucas provided", "Swartz et al. did experiments"). Positioning sentences 8 to 15 words. Paragraphs 2 to 5 sentences.
- Templates: "{Group} researchers have studied {topic} [{cite}]." / "We use {resource} to {make prediction} in our {model}."
- Quotes: "Quality researchers have developed some models for measuring application quality" [P9]; "As early as 1971, Lucas provided a survey categorizing benchmarks" [P18]; "We expand upon the work of application quality researchers by extending quality models" [P10]

### Model ([P20] to [P45], methodology)
- Moves: model summary with "Figure 1 depicts our model." [P20]; one paragraph per component, each opening on the component as subject [P21 to P26]; "We call this the application quality." [P27]; measure definitions "Latency." / "Jitter." / "Data Loss." / "Missed Updates." [P28 to P35]; ideal versus real, "Ideally ... Unfortunately ..." [P36]; metric built on a cited author [P37]; enumerated "First, ... Second, ... Third, ..." caveat about user studies [P38]; scope limit [P39]; application-dependence caveat [P40]; numbered parameter list, each with a cited threshold and a decision [P41 to P45].
- Shapes: "The X is the Y that ..." openings; passive for established methods ("is determined by"); "We assume" and "We use" for choices. Present tense. 12 to 30 words. Semicolons essentially absent.
- Templates: "{Term} is {the time / the measure} that {does X}." / "We assume {threshold} is the maximum acceptable {measure} for the {application}." / "{Concern} may not {match} {user perception}, so we cannot be certain {claim}."
- Quotes: "Latency decreases the effectiveness of applications by making them less like real-life interaction." [P29]; "We assume 10% jitter is the maximum acceptable for the Virtual Cockpit." [P43]; "The user requirements are the user's interface to our model." [P23]

### Micro experiments ([P46] to [P54], methodology)
- Moves: term and purpose "we call micro experiments" [P46]; component list with frequencies [P48]; upper-bound choice [P49]; counting-loop method and "We did not use the Unix time command because" [P51]; baseline subtraction [P52]; specs in one sentence [P53]; assumption "We assume that processor performance will continue to reflect the workstation performance." [P54]
- Shapes: past for own procedure ("We used", "We did not use"); present for logic; list-style component clauses; "because" clauses justify method choices.
- Templates: "Experiments that {measure X} we call {term}." / "The difference between {baseline} and {condition} is the {component} load."
- Quotes: "Send is done once for each update packet sent." [P48]; "The difference between the bare count and the count with the component process" [P52]

### Macro experiments ([P55] to [P59], methodology)
- Moves: term and purpose [P55]; setup of 2 to 15 simulated soldiers on one workstation each, Ethernet, with a cited update rate [P56]; worked example "For example, in a 10 second, two-soldier simulation" then table pointer and column definitions [P57]; verdict with a 10% threshold [P58]; two-sentence summary [P59].
- Shapes: past for the runs ("We ran macro experiments"); present for claims; an omission sentence skips repeated runs.
- Templates: "All of the predicted {results} are within {10%} of the actual {results}." / "Other {runs} had similar results, but we do not show them here to avoid redundancy."
- Quotes: "All of the predicted performance results are within 10% of the actual performance results." [P58]; "Other macro experiments with 2-15 soldiers had similar results" [P57]

### Predictions (results, [P60] to [P81])
- Moves: framing and method "We modify ... then evaluate ..." [P60 to P61]; network bandwidth rule with two numeric cases and a usage rule [P62 to P64]; processor question, conversion with "Therefore, we assume a rate of 4 frames per second", figure reading guide, one-line verdict [P65 to P69]; latency and jitter by least-squares fit, tradeoff argument, figure pointer, self-correction "Notice that in Figure 8" [P70 to P75]; high-performance processor question and rounded counts [P76 to P79]; high-speed network setup, cited prior result, verdict on saturation [P80 to P81].
- Shapes: "We compare the quality of X with Y"; "X is unable to ..." / "X can deliver ... for up to N soldiers"; "Thus," and "Therefore," for consequences. Present tense. Subjects are hardware or network ("Indigo 2s", "The ATM").
- Templates: "{Hardware} is unable to {deliver} {quality}, but {hardware2} can {deliver} it for up to {N} {users}." / "{Measure} increases as the number of {users} increases."
- Quotes: "The processor is the bottleneck." [P69]; "Latency, jitter and missed updates all increase as the number of soldiers increase." [P75]; "Multicast is crucial for soldier scalability." [P64]

### Conclusions and Virtual Cockpit Quality ([P82] to [P90])
- Moves: restatement "We have developed a quality planning model" [P82]; objective, then a self-caveat "Our analysis at each stage is likely to overstate system performance" [P83]; "In applying our model to the Virtual Cockpit, we discovered:" then three one-sentence findings [P84 to P86]; figure pointer "We depict the above conclusions in Figure 14." and exclusion of an axis [P90].
- Shapes: present for findings; bare assertive subjects ("High-performance processors are crucial ..."); intensifiers "greatly", "crucial". Paragraphs 3 to 6 sentences.
- Templates: "{Factor} greatly benefits {quality}, primarily due to {mechanism}." / "{Option} is crucial for acceptable {quality}; {weaker option} is unable to deliver it."
- Quotes: "Only the Indigo 2s with Ethernet have acceptable application quality." [P90]; "Dead reckoning greatly benefits the Virtual Cockpit quality, primarily due to its reduction of network load." [P88]

### Limitations (no heading; inline only)
- Moves: metric limit "MOS testing is beyond the scope of this paper, so we cannot be certain..." [P38]; bounded-axis limit [P39]; optimism limit [P83]; assumption limits [P54, P94].
- Shapes: concession, then "However," or "Fortunately," then the bounded claim. Hedges sit on the scope of the claim, not on the numbers.
- Templates: "{Method} is beyond the scope of this paper, so we cannot be certain {claim}."
- Quotes: "Fortunately, this limitation only arises when comparing two unacceptable configurations." [P39]

### Future work ([P91] to [P94])
- Moves: tradeoff set-up among three factors and a model use [P91]; gap on changing user requirements with "One possible solution would be" [P92]; gap on interaction effects [P93]; gap on the data bus, "future work would include extending our model" [P94].
- Shapes: "Future work is needed to ..." / "future work would include ..."; modal "could" and "may"; conditional openers.
- Templates: "Future work is needed to {understand} the {tradeoff} between {A} and {B}." / "One possible solution would be to {apply} {method} to each {set}."
- Quotes: "Future research into new quality metrics appropriate for these applications may be required." [P93]; "Our model could be used to determine the affect on application quality" [P91] (paper's spelling)

## B. Results reporting
- Bring-in and reading, step by step: (1) a "depicts" or "shows" sentence naming the axes; (2) a reading key; (3) the reference lines; (4) the claim with a rounded number ("about", "nearly", "over", "up to"); (5) a correction against an earlier figure; (6) a one-line verdict.
- Example 1 [P68]: "Figure 8 depicts the predicted processor load in seconds on a SGI Personal Iris versus the number of soldiers." then "The graph reads from the bottom."
- Example 2 [P75]: "Notice that in Figure 8, we had predicted that the Indigo 2s could support 1000 soldiers" then the contrast with frame rate alone.
- Tables: "Table 3 gives the predicted versus actual count for all the Virtual Cockpit components" [P57]; column definitions sit in captions.
- Each distinct number format, quoted once: "95% confidence intervals around the lines" [P71]; "The correlation is 0.99." (Figure 9 caption); "within 10% of the actual performance results" [P58]; "2-15 simulated soldiers" [P56]; "The SPEC int92 value for a SGI Personal Iris is 22.4" [P66]; "Roughly, the Indigo 2 is 6.5 times faster" [P66]; "155 Mbits/second versus 10 Mbits/second" [P80]; "300 milliseconds as the maximum acceptable latency" [P42]; "3 frames per second as the minimum acceptable frame rate" [P44]; "in a 10 second, two-soldier simulation" [P57]; "10's of simulators, an Ethernet can support 100's of simulators" [P88]; "Both axes are in log base 10 scale." (Figure 8 caption).
- Tense and hedging: results are present ("Figure 9 shows the latency data" [P71]); own runs are past. Before a number: "about", "nearly", "over", "up to", "roughly". After a number: a plain unit, no SD, no test statistic. "significantly different" appears once as a rule with no test [P58]. Hedges cluster on predictions ("likely", "virtually", "roughly").
- Number load: numbers sit mostly in Predictions and Conclusions prose, plus tables and captions. A typical results sentence carries 1 to 3 numbers. Densest prose sentence: "With dead reckoning, a T1 can support 10's of simulators, an Ethernet can support 100's of simulators and an ATM can support 1000's of simulators." [P88] (3 numbers, about 25 words).

## C. Characteristic words
1. Ideally: "Ideally, we would like there to be no latency" [P36]
2. Unfortunately: "Unfortunately, on a variable delay network and non-dedicated computer this can not be achieved." [P36]
3. Fortunately: "Fortunately, this limitation only arises when comparing two unacceptable configurations." [P39]
4. However: "However, the metric we chose has several useful characteristics." [P38]
5. Thus: "Thus, the total processor load is indicated by the 'display' line at the top." [P68]
6. Therefore: "Therefore, we assume a rate of 4 frames per second in our processor load predictions." [P67]
7. For example: "For example, in a 10 second, two-soldier simulation" [P57]
8. For instance: "For instance, DIS simulators use 'dead reckoning' algorithms to compute position." [P32]
9. In fact: "In fact, there may be many quality metrics that agree with a user's perception" [P38]
10. In other words: "In other words, capacity planning is a method used for projecting computer workload" [P13]
11. Roughly: "Roughly, the Indigo 2 is 6.5 times faster than the Personal Iris" [P66]
12. Generally: "Generally, it is still easier to find that a configuration will not support" [P14]
13. likely: "Our analysis at each stage is likely to overstate system performance" [P83]
14. possibly: "possibly influencing training effectiveness" [P44]
15. Notice that: "Notice that in Figure 8, we had predicted that the Indigo 2s could support 1000 soldiers" [P75]
16. Note that: "Note that the user-defined acceptability limits along each axis are greatly dependent" [P40]
17. Moreover: "Moreover, we can investigate possible performance benefits from networks and processors" [P60]
18. Lastly: "Lastly, we change the model components to reflect alternate configurations" [P4]
19. depicts: "Figure 1 depicts our model." [P20]
20. about (rounding before counts): "a T1 network becomes saturated at about 50 soldiers" [P63]

## D. Against the reference profiles
- Short sentences (student 13.6%, advisor 8.4%) | matches advisor | about 15 to 20 sentences of 8 words or fewer, about 8%; "The processor is the bottleneck." [P69]
- One-sentence paragraphs (student 20%, advisor 24%) | matches neither | about 8 to 10 of 94, about 10%; e.g. [P8], [P17], [P33], [P41]
- "we" per 1k (student 2.8, advisor 3.26) | matches neither | far higher than both; "We start with a distributed, multimedia application." [P4]
- "our" per 1k (student 5.07, advisor 3.98) | matches neither | hand count about 8 to 10 per 1k, above both; "Our model for the quality" [P20]
- Past-tense share (student 0.174, advisor 0.0785) | matches neither | past for own procedures and single studies, present elsewhere; share not counted
- Present-tense share (student 0.306, advisor 0.364) | matches advisor | present dominates model and results; "Figure 1 depicts our model." [P20]
- Related work tense (student past, advisor present) | matches student | "Lucas provided a survey" [P18]; "The experiments found" [P67]; groups in present perfect [P16]
- Own earlier work (student third person or passive; advisor third person) | matches neither | "In past work, we have found SPEC results correlate inversely well" [P66]
- Hedges per 1k (student 9.6, advisor 12.0) | matches neither | about 4 to 6 per 1k (possibly, likely, may, perhaps, roughly); "possibly influencing training effectiveness" [P44]
- Subordinator-initial (student 2.7%, advisor 5.1%) | matches student | rough, about 3 to 4 percent; "Although we present only the measurements" [P54]
- Transition-initial (student 2.6%, advisor 4.4%) | matches advisor | rough, about 7 percent, above both; "However, the metric we chose" [P38]
- "since" per 1k (student 0.15, advisor 1.04) | matches student | one instance; "Since the largest Virtual Cockpit component" [P66]
- "while" per 1k (student 2.65, advisor 2.21) | matches neither | about 0.4 per 1k; "while they are identifying the location" [P92]
- Citation rate per 1k (student 4.7, advisor 6.2) | matches advisor | about 8 per 1k; bracketed numeric citations throughout
- Oxford comma (student 86%, advisor 68%) | matches neither | zero serial commas in about 25 lists; "latency, jitter, data loss or missed updates" [P36]
- Spaced units per 1k (student 9.6, advisor 3.4) | matches advisor | about 2 to 3 per 1k; "3 frames per second" [P44]
- "ms" / "milliseconds" per 1k (student 3.19 / 0.27, advisor 0.92 / 0.55) | matches neither | "ms" absent; "milliseconds" about 0.3 per 1k; "300 milliseconds" [P42]
- Decimals per 1k (student 5.9, advisor 3.7) | matches neither | about 1 per 1k; "22.4" [P66]
- Person noun (players / users) | matches advisor | "The users of the Virtual Cockpit are F-15 pilots" [P21]; simulated units are "soldiers"
- Descriptives (student and advisor both M and SD) | matches neither | no M or SD; uncertainty as "95% confidence intervals" [P71]
- Effect sizes (student dz with Bonferroni; advisor none) | matches advisor | none reported
- Caption style (student fragment with final period; advisor noun phrase, no period) | matches neither | title with period, then full sentences ("The above graph shows latency graphed versus")
- Conclusion future work (student "Future work could ...") | matches student | "Future work is needed to ..." [P73]; "future work would include" [P94]
- Roadmap (one sentence, semicolon-joined) | matches neither | "In this section, we show how" [P8] has no semicolons
- Method sentence about the design (student user study; advisor "We assess ... via a user study") | matches advisor | "We investigate the quality of the Virtual Cockpit on existing networks and processors" [P1]; model, not user study
- Headline N | absent (no participant study)

## E. If a writer with the student's habits imitated this paper
1. Serial comma before the last list item. The paper writes "latency, jitter, data loss or missed updates" [P36]; leave it out.
2. Abbreviated, spaced units ("25 ms", "3 fps"). The paper spells units out: "300 milliseconds" [P42], "3 frames per second" [P44].
3. Related work in simple past ("found", "showed"). The paper uses present perfect for groups ("Researchers have studied" [P16]) and simple past only for one named study ("Lucas provided a survey" [P18]).
4. M and SD with effect sizes (dz, Bonferroni). The paper reports "95% confidence intervals" [P71] and one caption correlation; no SD, no effect size.
5. "Players" or "participants". The paper says "users" for people [P21] and "soldiers" for simulated units [P56].
6. Bare-fragment captions. The paper uses a title with a period, then full explanatory sentences (Figure 9 caption).
7. Passive or third-person reference to own earlier results. The paper writes "In past work, we have found SPEC results correlate inversely well" [P66].
8. A separate Limitations section and a semicolon roadmap. The paper has no limitations heading; limits sit inline [P38], and its roadmap is one plain sentence [P8].

## F. Register and word choice
- Academic vocabulary (plainer word in brackets):
1. ameliorate (reduce): "should ameliorate these bottlenecks in practice" [P83]
2. overstate (overestimate): "is likely to overstate system performance" [P83]
3. instantiation (instance): "Each point is an instantiation of the application" [P90]
4. dependent upon (depends on): "greatly dependent upon the application" [P40]
5. inversely (negatively): "correlate inversely well with execution times" [P66]
6. adversely affect (hurt): "would adversely affect quality greater than dropping 1 frame" [P73]
7. virtually impossible (almost impossible): "task performance is virtually impossible below a threshold" [P44]
8. largely (mostly): "is largely processor-intensive" [P66]
9. scaled with (grown with): "workstation performance has scaled with processor performance" [P54]
10. tradeoff, verb (trade off): "enabling designers to tradeoff application performance" [P15]
11. non-convex (unusual shape): "may even have a non-convex region of acceptable quality" [P93]
12. pre-determined (set): "within a pre-determined threshold" [P32]
13. saturated (full): "a T1 network becomes saturated at about 50 soldiers" [P63]
14. in order to (to): "in order to reduce load or to reduce jitter" [P31]
15. reevaluated (re-examined): "must be reevaluated for each new" [P40]
- Nominal style (8, verbatim):
1. "the acceptability of the application to the user" [P27]
2. "Application quality research focuses on the user's perception" [P9]
3. "The quantity and timing of these events" [P28]
4. "Jitter is the variance in the latency" [P43]
5. "Latency decreases the effectiveness of applications" [P29]
6. "Multicast is crucial for soldier scalability." [P64]
7. "the potential performance benefits from expensive high-performance processors" [P60]
8. "Network utilization research includes the effects of delay jitter" [P16]
- Plain spots (3): "The processor is the bottleneck." [P69]; "Ideally, we would like there to be no latency, jitter, data loss or missed updates." [P36]; "Notice that in Figure 8, we had predicted that the Indigo 2s could support 1000 soldiers" [P75]
- Verbs, (a) what the study or authors do, top 10: assume, use, compare, predict, develop, measure, investigate, evaluate, validate, identify. Typical quotes: "We assume the network has sufficient bandwidth to handle all necessary updates" [P77]; "We use 300 milliseconds as the maximum acceptable latency" [P42]; "We compare the quality of the Virtual Cockpit with SGI Personal Irises" [P77]; "We validate the detailed experiments through larger experiments." [P4]
- Verbs, (b) what the data show, top 10: show, depict, indicate, correlate, saturate, exceed, support, increase, deliver, reach. Typical quotes: "Figure 9 shows the latency data" [P71]; "Figure 1 depicts our model." [P20]; "Latency, jitter and missed updates all increase as the number of soldiers increase." [P75]; "rapidly exceeds the bandwidth available on T1 and Ethernet networks" [P64]
- Fingerprint (5 sentences, verbatim):
1. "Tomorrow, tens to hundreds of neuroscientists will explore and contribute to a distributed brain database" [P2]
2. "Ideally, we would like there to be no latency, jitter, data loss or missed updates." [P36]
3. "MOS testing is beyond the scope of this paper, so we cannot be certain our quality metric fits user perceptions." [P38]
4. "Without dead reckoning, a T1 network becomes saturated at about 50 soldiers and an Ethernet at about 200 soldiers." [P63]
5. "High-speed networks are unimportant for the Virtual Cockpit quality until existing networks reach saturation." [P81]
