# Voice: WBest: a Bandwidth Estimation Tool for IEEE 802.11 Wireless Networks (C-Conf-2008_wbest)
claypool_lab | 2008 | Proceedings of the 33rd IEEE Conference on Local Computer Networks (LCN)
## A. Section by section
### Abstract
- Moves in order: problem, wired-tool gap [P1]; "However, most current techniques were designed for wired networks and produce relatively inaccurate results" [P1]; contribution and its two stages [P1]; why it is fast [P1]; one comparison sentence with a result list [P1]; closing application claim [P1].
- Sentence shapes: one paragraph of about 9 sentences, mostly 25-30 words. Openers are noun phrases or the system name ("WBest parameters are optimized", "WBest is implemented"). The tool is the subject in about 6 of 9 sentences. Present tense; passive for the testbed. No parentheses, no numbers.
- Templates: "{Problem} {verb} {result} on {network} where {condition}." / "{Tool} is implemented and evaluated on {testbed}." / "Comparisons with {baselines} shows {tool} to have {metric list}."
- Quotes: [P1] "WBest is implemented and evaluated on an 802.11 wireless testbed." / [P1] "Thus, WBest demonstrates the potential for improving the performance of applications"
### Introduction (related work sits inside P4-P7; no separate heading)
- Moves in order: difficulty of wireless estimation [P2]; prior tools "have been shown [1]–[4] to be adversely impacted" [P2]; streaming needs fast convergence, capacity-only tools "are not useful" [P3]; wired tools explained by mechanism and one clause per tool [P4]; wireless related work, one sentence per tool, present tense [P5]; gap sentence [P5]; packet dispersion background and its impairments [P6]; own prior work as the basis [P7]; contribution, then roadmap [P8].
- Sentence shapes: long, 25-30 words, with appositives and abbreviations in parentheses ("bit error rates (BER)"). Openers: "Due to", "Fluctuating", "Packet dispersion techniques", "Introduced in [14]–[16]". Present for background; present perfect passive for prior findings. Authors appear as "our" only once or twice.
- Templates: "{Factor} {verb} variability in {quantity}." / "{Prior tool} [{n}] {verb} {mechanism} to {goal}." / "Our previous work in {topic} [{n}] provides {contribution}."
- Quotes: [P2] "Fluctuating wireless channel conditions cause variability in wireless capacity and available bandwidth." / [P5] "CapProbe [12] tries to avoid the effects of crossing traffic in only estimating capacity." / [P8] "This paper introduces and analyzes WBest with respect to tradeoffs in accuracy and convergence time."
### Methodology and system (II WBest Algorithm, III Experiments; P9-P44)
- Moves in order: scope [P9]; definition of available bandwidth with its WLAN consequence [P10]; three numbered assumptions, each with a justification and a consequence [P12-P14]; stage one (packet pairs), then the equation [P15-P21]; design choice (median over minimum) with its reason [P21, P23]; loss handling contrasted with a rival tool [P28]; argument for the design [P29]; parameter trade-off, then formula and worked number [P31-P35]; buffer limit with a cited range [P36]; packet size rationale [P37]; error handling [P38-P39]; testbed, one long passive paragraph [P40]; comparison tools and their settings [P41]; ground truth and wait times [P42]; case list and repetitions [P43-P44].
- Sentence shapes: passive and past for the protocol ("was used", "were selected", "were tested"); present for the algorithm ("WBest estimates", "WBest inserts"). Subjects are the system, the tools, or "the author" (cited). "We" is rare. Equations follow a colon.
- Templates: "{Tool} is implemented in {environment} and evaluated by varying {condition}." / "{Quantity} is defined as {definition}." / "Since {constraint}, {tool} {action} {parameter} to {goal}."
- Quotes: [P40] "WBest is implemented in Linux and evaluated by varying network conditions in an IEEE 802.11 wireless testbed." / [P36] "Thus, WBest simply limits the packet train to less than 40 packets." / [P41] "Although IGI/PTR converges with two results, the PTR results are used as the author suggests."
### Results or analysis (IV Analysis, P45-P53; Figs 5-6 and Tables II-III in captions)
- Moves in order: Table II brought in with "lists" [P45]; column explanation, then an exception with its cause and the decision to set ground truth to unknown [P45]; general claim [P45]; Table III cost metrics with a one-sentence verdict [P46]; case selection and pointer to a longer report [P47]; case reading: value, tool-by-tool result, explanation [P48]; single-case reading with a caveat on which error is preferable [P49]; scatter figures: axes defined, then a "Thus" takeaway [P50]; tool-by-tool summary, one clause each [P51]; mechanism for why rivals fail [P52]; design advantage restated [P53].
- Sentence shapes: present for tables and the tool ("Table II shows that", "WBest generally provides", "Table III gives"); past only for run history. Subject is the table, the figure, or WBest, almost never "we". Causes marked with "caused by" and "because".
- Templates: "Table {n} lists the median {quantity} for {N} evaluation runs of each {unit}." / "Table {n} shows that {tool} {direction} {quantity}." / "In these figures, on the x-axis, {X} represents {Y}; and on the y-axis, {Z}." / "Thus, {good outcome} lie in {region} of the two figures."
- Quotes: [P45] "Table II lists the median estimated available bandwidth for 30 evaluations runs" [sic] / [P48] "Table II shows that IGI/PTR and pathload significantly under-estimate available bandwidth." / [P50] "In these figures, on the x-axis, a negative error represents an under-estimation and a positive error represents an overestimation;"
### Discussion (absent as a heading)
- Moves in order: interpretation folded into IV; rival-tool mechanism [P52]; design argument closes the section [P53].
- Sentence shapes: "Unfortunately," and "Moreover," openers; causal chains.
- Templates: "{Mechanism} also introduces {effect} that disturbs {algorithm}." / "{Outcome} is poor because {tool} relies on {signal}."
- Quotes: [P52] "Unfortunately, queuing delay is not the only source of wireless delay." / [P53] "This makes WBest robust even when packet dispersion is affected by wireless conditions."
### Limitations (absent as a heading)
- Moves in order: limits appear as assumptions [P12-P14], as approximation [P33], and as probe-compression error [P39]; no closing limitations paragraph.
- Sentence shapes: short qualifiers attached to a formula. Hedge verbs "may", "only approximates", "can be".
- Templates: "As {real condition} may change unexpectedly, {equation} only approximates {quantity}."
- Quotes: [P33] "As real network conditions may change unexpectedly, Equation 7 only approximates the number of samples needed."
### Conclusion and future work (V, P54-P56)
- Moves in order: contribution restated [P54]; mechanism recap [P54]; two findings, "First," and "Second," [P55]; verdict for streaming [P55]; ongoing work [P56]; other future work [P56]; broader open problem [P56].
- Sentence shapes: "Thus," and ordinals for findings; present for claims, future for plans.
- Templates: "Our ongoing work includes applying {tool} to {application}." / "Other possible future work includes the improvement to {tool} evaluations under {conditions}."
- Quotes: [P56] "Our ongoing work includes applying WBest to multimedia streaming applications" / [P56] "Other possible future work includes the improvement to WBest evaluations under more complex wireless conditions" / [P55] "Thus, current tools are generally impractical for applications such as streaming multimedia"
## B. Results reporting
- Bringing in and reading a table or figure, step by step: (1) verb of listing plus item number [P45]; (2) name the column or axis that matters: "The 'ground truth' column gives the available bandwidth measured as CBR UDP throughput" [P45]; (3) exception and cause, then the decision: "Thus, ground truth is set to unknown for case 6." [P45]; (4) claim: "For all other cases in Table II, WBest generally provides the most accurate estimation" [P45]; (5) scatter figures: define both axes and the good region, then "Thus," [P50]. Figures 1-4 show setup and mechanism; Figures 5-6 are parameter sweeps that justify chosen values; Figures 7-8 summarize all cases.
- Formats (each once): median over runs, "the median and quartiles reported for all runs" [P44]; percent with no space before the sign, "with 95% confidence" [P33]; parameter list, "Z = 1.96 and CI = 500 Kbps" [P33]; SD with units, "σ = 0.59 Mbps" [P33]; rounded value with exact in parentheses, "at least 6 (5.34) samples are needed" [P33]; dBm range, "between -38 dbm and -42 dbm" [P44]; factor in words, "varying by a factor of 20 times" [P51].
- Absent from the statistics: no p-values, no means with SD, no effect sizes; "significantly" is descriptive: "significantly under-estimate available bandwidth" [P48].
- Tense, person, hedging: present for tables and WBest; past for run history only. Hedges before a conclusion ("generally", "in most cases", "approximately"); after a number the paper states the comparison.
- Number load: values live in Tables II-III and in prose for the four cases and parameter choices; figures are read by eye. A typical results sentence carries 1-3 numbers. Densest prose sentence: "Allowing for reduced maximum throughput of 19.2 Mbps and 11.4 Mbps with 500 byte and 200 byte probe packets, respectively, IGI/PTR and pathload still significantly under-estimate available bandwidth." [P48]
## C. Characteristic words
1. Thus, / Hence, / Namely, : "Thus, WBest simply limits the packet train" [P36]; "Hence, effective capacity is a function of time and packet size:" [P15]; "Namely, we have the relationship:" [P12]
2. However, / Furthermore, / Moreover, : "However, none of these wireless schemes address" [P5]; "Furthermore, rather than relying on delay measurements" [P53]; "Moreover, with higher packet loss rates in WLANs" [P52]
3. Remember, / Unfortunately, : "Remember, it is much better for applications such as multimedia streaming" [P49]; "Unfortunately, queuing delay is not the only source of wireless delay." [P52]
4. Note, / Similarly, : "Note, for a WLAN, achievable throughput [21] is R" [P27]; "Similarly, the number of packets m in the packet train can also be computed." [P33]
5. Unlike / Since (opener) : "Unlike in wired networks, wireless dynamic rate adaptation alters effective capacity" [P15]; "Since available bandwidth is defined as the maximum amount of capacity" [P10]
6. typically / generally / approximately : "a better outcome for most applications than an aggressive, over-estimate" [P13]; "WBest generally provides the most accurate estimation" [P45]; "(approximately 6 Mbps in our testbed)" [P41]
7. may / tends to / in terms of : "Packet loss observed at a wireless receiver may be attributed to" [P38]; "pathChirp tends to overestimate the available bandwidth" [P48]; "performs better in terms of accuracy, intrusiveness and convergence time" [P8]
8. Also frequent: "in most cases" [P51]; "a consistent" [P51]; "significantly" (descriptive) [P48].
9. close to / Allowing for / Instead of : "get an available bandwidth estimate close to the ground truth" [P48]; "Allowing for reduced maximum throughput of 19.2 Mbps" [P48]; "Instead of discarding estimates when packet losses occur" [P28]
## D. Against the reference profiles
- Mean sentence length | matches advisor | rough, about 23-26 words; "Thus, WBest demonstrates the potential for improving the performance of applications" [P1]
- Short sentences (share) | matches advisor | rough 8-10%; "This further increases convergence time and intrusiveness." [P52]
- Paragraph | matches neither | rough, body paragraphs run about 90-120 words in 3-5 sentences
- One-sentence paragraphs | matches neither | rough, about 3-4 of about 45 body paragraphs; "The WBest algorithm estimates available bandwidth on a network path where the last hop is over a wireless network." [P9]
- "we" per 1k words | matches neither | rough, under 1 per 1k; "Namely, we have the relationship:" [P12]
- "our" per 1k words | matches neither | rough, about 2 per 1k; "1500 bytes is used as our probe packet size" [P37]
- Past-tense verb share | matches student | rough, about 0.15, concentrated in Section III ("were selected", "were tested")
- Present-tense verb share | matches advisor | rough, about 0.35; "WBest provides" and "Table II shows" [P48]
- Related work tense | matches advisor | present throughout: "CapProbe [12] tries to avoid the effects of crossing traffic" [P5]
- Own earlier work | matches advisor | third-person subject, present: "Our previous work in packet dispersion [21] provides a detailed analytic model" [P7]
- Hedges per 1k | matches student | rough, about 9 per 1k ("may", "generally", "typically", "approximately")
- Subordinator-initial sentences | matches neither | rough, about 20 of 130 sentences (about 15%); "While most packet dispersion techniques use the smallest gap" [P21]
- Transition-initial sentences | matches neither | rough, about 12%; "However, using packet dispersion for capacity estimation is impaired" [P6]
- "since" per 1k | matches advisor | rough 1.4 per 1k; "Since available bandwidth is defined as the maximum amount of capacity" [P10]
- "while" per 1k | matches neither | rough 1.5 per 1k, between the two profiles; "While all the tools were setup using their default configuration" [P41]
- Citation rate per 1k | matches neither | rough, well above 10 per 1k; "Introduced in [14]–[16], packet pair dispersion techniques" [P6]
- Oxford comma share | matches neither | none in about 10 three-item lists; "accuracy, intrusiveness and convergence time" [P8]
- Spaced units ("25 ms") per 1k | matches student | rough, about 11 per 1k; "a wired 100 Mbps LAN" [P40]
- "ms" / "milliseconds" per 1k | matches advisor | "ms" absent; "milliseconds" about 0.5 per 1k: "given algorithm convergence times of milliseconds" [P13]
- Decimals per 1k | matches student | rough, about 8 per 1k including version numbers; "With a measured ground truth throughput of 28.94 Mbps" [P48]
- Headline N | matches neither | "Each of the fourteen cases were tested 30 times" [P44]
- Person noun | matches neither | no human participants; "clients" dominates; "users" appears once: "satisfy users waiting to use the application" [P3]
- Descriptives | matches neither | "with the median and quartiles reported for all runs" [P44]
- Effect sizes | matches advisor | none; "significantly under-estimate" used with no test [P48]
- Caption style | matches student | noun-phrase fragment with final period: "Fig. 3. Estimating Available Bandwidth using Average Dispersion Rate." [caption list]
- Definition before use | matches advisor | separate definition sentence before use: "Since available bandwidth is defined as ..." [P10]
- Conclusion future work | matches advisor | "Other possible future work includes the improvement to WBest evaluations" [P56]
- Roadmap | matches advisor and student | one sentence, semicolon-joined: "Section II discusses the WBest algorithm and related issues" [P8]
- Method sentence about the design | matches neither | passive, no "we": "WBest is implemented in Linux and evaluated by varying network conditions" [P40]
- Nominalizations per 1k | matches neither | rough, well above 49 per 1k (estimation, convergence, intrusiveness, variability)
- Numbers per 100 words | matches neither | rough, about 6-7 per 100 words, above both profiles
## E. If a writer with the student's habits imitated this paper
1. Writing "we designed and executed" design sentences. This paper states the design as a system fact: "WBest is implemented in Linux and evaluated by varying network conditions" [P40].
2. Putting related work in past tense ("pathChirp used", "showed"). This paper uses present: "pathChirp uses an exponentially increasing probing rate" [P4].
3. Writing "10 ms" or "25 ms" in prose. This paper writes "a 10 millisecond gap" [P36] and spaces units only for Mbps, Kbps and bytes.
4. Adding an Oxford comma in lists of three. This paper never does: "accuracy, intrusiveness and convergence time" [P8].
5. Reporting means with SD and effect sizes. This paper reports medians and quartiles with no test [P44].
6. Writing short "we" sentences throughout. This paper runs 25-30 word sentences with "which means" clauses: "WBest estimates the available bandwidth without using searching algorithms which means a low, consistent convergence time and intrusiveness." [P53]
7. Giving a parameter choice as a bare value. This paper gives the rule, the reason and the number: "30 packet pairs were used in all the WBest evaluations" [caption list].
8. Writing future work as "Future work could ...". This paper uses the lab frame: "Our ongoing work includes applying WBest to multimedia streaming applications" [P56].
## F. Register and word choice
- Academic vocabulary (plainer word in brackets): adversely [badly] "adversely impacted by IEEE 802.11 wireless network conditions" [P2]; tractable [manageable] "To make the WBest bandwidth estimation algorithm tractable" [P11]; impaired [hurt] "is impaired by crossing traffic that interferes with probe packets" [P6]; impedes [hinders] "dynamic rate adaptation on WLANs impedes capacity estimation methods" [P6]; disturb [disrupt] "disturb the searching algorithms" [P52]; intruding [affecting] "without excessively intruding on existing traffic" [P54]; stem from [come from] "The advantage of WBest stems from avoiding a search algorithm" [P1]; mitigate [reduce] "to mitigate the impact of outliers in the arrival distribution" [P23]; Namely [that is] "Namely, we have the relationship:" [P12]; approximates [estimates roughly] "Equation 7 only approximates the number of samples needed" [P33]; philosophical [broader] "A more philosophical future work is to develop" [P56]; deliberately [on purpose] "experiments that deliberately cause pre-dispersion and pre-compression" [P56]; robust [stable] "This makes WBest robust even when packet dispersion is affected" [P53]; effectively [well] "to effectively estimate bandwidth" [P37]; relatively [fairly] "produce relatively inaccurate results" [P1]
- Nominal style (verbatim): "bandwidth estimation tools" [P1]; "faster convergence times" [P1]; "lower intrusiveness" [P1]; "measurement time" [P36]; "variability in wireless capacity" [P2]; "Last hop probe packet compression" [P39]; "available bandwidth reduction" [P25]; "The WBest error correction adjusts for wireless losses." [P38]
- Plain spots: "Remember, it is much better for applications such as multimedia streaming to receive an underestimate" [P49]; "Unfortunately, queuing delay is not the only source of wireless delay." [P52]; "A more philosophical future work is to develop and study a new metric" [P56]
- Verbs, what the authors do: tested, evaluated, used, run, sent, selected, set up, halted, implemented, compared.
- Verbs, what the data show: shows, lists, indicates, provides, gives, converges, under-estimates, overestimates.
- Four most typical, one quote each:
  - "tested" (a): "Each of the fourteen cases were tested 30 times" [P44]
  - "used" (a): "the PTR results are used as the author suggests" [P41]
  - "lists" (b): "Table II lists the median estimated available bandwidth" [P45]
  - "shows" (b): "Table II shows that IGI/PTR and pathload significantly under-estimate available bandwidth." [P48]
- One-sentence fingerprint (verbatim):
  1. "Fluctuating wireless channel conditions cause variability in wireless capacity and available bandwidth." [P2]
  2. "As real network conditions may change unexpectedly, Equation 7 only approximates the number of samples needed." [P33]
  3. "WBest provides the closest available bandwidth estimate below the ground truth." [P49]
  4. "WBest estimates the available bandwidth without using searching algorithms which means a low, consistent convergence time and intrusiveness." [P53]
  5. "Thus, good, fast estimates lie in the bottom center of the two figures." [P50]
