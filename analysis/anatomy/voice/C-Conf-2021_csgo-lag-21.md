# Voice: Lower is Better? The Effects of Local Latencies on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-lag-21)
claypool_lab | 2021 | Proceedings of the ACM Conference on Human Factors in Computing Systems (CHI)
## A. Section by section
### Abstract
- Moves in order: context: games and eSports are huge; need: competitive gamers want fast systems; gap: "not known" how much small reductions help; method: "43-person user study"; result: pronounced benefits for accuracy, score, QoE.
- Sentence shapes: opens "Video game play is among", "Esports gamers, and competitive gamers", "In general, the faster", "But how much small", "This paper presents results", "Analysis of the results show". Present tense, "this paper" as actor, 6 sentences, no "we". One number-bearing sentence (43, 125 ms); the findings stay qualitative.
- Templates:
  - "{Group} want {fast systems} to maximize their chances of {outcome}."
  - "But how much {small change} benefits {group} is not known."
  - "This paper presents results from a {N}-person user study that evaluates the impact of {X} on {population}."
  - "Analysis of the results show pronounced benefits to {outcome} for even small reductions in {X}."
- Quotes:
  - "But how much small reductions in local latencies benefit competitive players is not known." [P1]
  - "This paper presents results from a 43-person user study that evaluates the impact of system latencies" [P1]
### Introduction
- Moves in order: P2 industry scale with citations and dollar figures; P3 define latency and how gamers reduce it; P4 "conventional wisdom" then network-latency literature and its confound; P5 input-device literature and the skill gap; P6 gap: no studies of local latency on complete games; P7 population and genre rationale; P8 this paper and COVID-adapted design; P9 headline results with numbers and a stakes translation (an extra kill per game); P10 one-sentence roadmap.
- Sentence shapes: opens "Computer games are one", "The largest esport prize pools", "Despite the conventional wisdom that", "There have also been", "In general, there have", "Of particular interest are", "Analysis of the results shows". Mostly present tense and present perfect ("There have been numerous studies"); "this paper" and "the user study" act, "we" rare in the intro. Long sentences, some past 40 words; dashes for definition and aside; numbers carry citations [38].
- Templates:
  - "Despite the conventional wisdom that {claim}, the degree to which {X} is not well-known."
  - "There have been numerous studies on {topic} [refs], especially {narrower topic}, owing to {reason}."
  - "While studies such as these have been helpful for {purpose}, the degree to which {effect} translates to {target} is not well known."
  - "Analysis of the results shows {delta in X} results in {delta in Y} - significant since {reason}."
  - "The rest of this paper is organized as follows: Section {n} describes {topic}; ..."
- Quotes:
  - "Despite the conventional wisdom that “faster is better”, the degree to which the reduced latencies" [P4]
  - "In general, there have not been studies of local latencies on complete games." [P6]
  - "Analysis of the results shows 10 ms of latency reduction results in 0.8 percent improvement to accuracy" [P9]
### Related work
- Moves in order: P11 section preview listing subsections; per subsection (CS:GO, configurations, network latency, cloud games, local latency) one paragraph of cited findings, one in-paragraph gap statement ("While helpful for ... these papers do not"), contrast with "our paper".
- Sentence shapes: opens "Frostling-Henningsson [16] show", "Spjut et al. [40] show", "Dick et al. [12] show via", "Claypool and Claypool [5] show", "Long and Gutwin [28] find", "While helpful for ascertaining the". Present tense throughout ("show", "find", "estimate", "indicate"); cited author is the actor and the citation is the subject; own earlier work appears in third person ("Claypool et al. [8] show"). Long chained citation sentences; each subsection closes with a gap-and-contrast sentence.
- Templates:
  - "{Author} et al. [n] show {finding} for {game or task}."
  - "While helpful for {purpose}, these papers do not {delimit gap} as does the work in our paper."
  - "As with {our focus}, {related setting} often cannot apply {technique}."
  - "In contrast, our work studies {broader condition} where {users do more}, while {condition}."
- Quotes:
  - "Based on this body of work, Claypool and Claypool [6] suggest game action sensitivity to latency can be classified" [P20]
  - "In contrast, local latencies, such as those studied in this paper, cannot be overcome by traditional latency compensation techniques." [P21]
### Methodology
- Moves in order: P28 numbered 4-step plan; P29 COVID motivation and IRB; P30 hardware (specs list); P31 latency measurement with camera; P32 EvLag tool; P33 latency levels; P35-P39 game, mode, bots, map choice with a/b/c rationale; P40 test harness as a 7-step list; P41-42 delivery logistics; P43-P49 procedure (reaction test, sessions, survey, weapons, breaks, practice); P50 pilot; P51-P54 recruitment and screening; P55-56 numbered summary procedure.
- Sentence shapes: opens "To investigate how low amounts", "The COVID-19 pandemic created many", "A high-end gaming laptop", "In order to test the", "After considering a number of", "Before any sessions started". Past tense and passive dominate ("were selected", "was measured", "were configured"); "we" appears for design acts ("we designed a user study", "we assembled a set of 11"). Many "In order to" purpose clauses; enumerations inside sentences with 1) 2) 3); exact specs and units.
- Templates:
  - "To investigate how {X} affects {population}, the following methodology was deployed: 1) ...; 2) ...; and 3) ..."
  - "{Item} was selected as it is: a) {reason}, b) {reason}, but c) {reason}."
  - "In order to {purpose}, {additional manipulation} was {done} with {tool}."
  - "{Participants} were solicited via {channel}. Qualification criteria included: 1) ...; 2) ..."
  - "Since {A is lower than B}, we had {design change} to get more {data}."
- Quotes:
  - "we designed a user study that, instead of bringing participants to the lab, brought the lab to the participants." [P29]
  - "Forty-three (43) users were selected to participate in the user study out of 248 initial responses." [P53]
  - "The pilot study results helped adjust weapon choices, latency values, number of rounds, number of sessions" [P50]
### Results or analysis
- Moves in order: P57 roadmap of the section; P58-59 data cleaning with counts removed; P60 operationalize measures; per figure: depict, axes, points, regression, R2 and p, "As a take-away" sentence, compare slopes across weapons; QoE with flipped-scale composite; play style (firing rate, movement) with speculation; comparative weapon performance with normalization.
- Sentence shapes: opens "Figure 5 depicts weapon", "The circles are the", "The dashed line shows", "The regression fits the", "As a take-away, for", "Considering the slopes of". Present tense for figures, past tense in data cleaning ("were removed"); "we" for measures ("We measure user performance"); figure is the actor. Hedges: "possibly because", "perhaps because", "may not follow".
- Templates:
  - "Figure {n} depicts {Y} versus {X} for {condition}. The x axis is {X}."
  - "The linear regression fits the mean values well, with an R2 of {R2} and p = {p}."
  - "As a take-away, a decrease in {X} by {delta} improves {Y} by {delta Y} on average."
  - "Considering the slopes of the regression lines in both Figure {a} and Figure {b}, {X} has a larger effect on {Y} for {group}."
  - "From Figure {n}, users generally {behavior} for higher {X}, possibly trying to {reason}."
- Quotes:
  - "As a take-away, for an automatic rifle, a decrease in latency by 10 ms improves accuracy by 0.6 percent on average." [P62]
  - "From Figure 14, users generally fire automatic rifles more often for higher latencies, possibly trying to compensate" [P73]
  - "These three trials are removed from the reaction time analysis (and from Figure 4)." [P58]
### Discussion
- absent as a section; interpretation lives in take-away sentences, speculative "possibly because" clauses, and the stakes sentence in P9 and the conclusion.
### Limitations
- Moves in order: P76 uncontrolled home environment; P77 individual play only, not team; P78 gender skew; P79 customization not allowed.
- Sentence shapes: opens "While our methodology described in", "Our user study intentionally focused", "As noted in Section 4.1", "Serious game players often customize". Own work in first person ("our study", "we did not allow"); hedged modals ("may have added", "may not be indicative"); each limitation is first countered by a design rationale, then conceded.
- Templates:
  - "While our methodology is designed to {control}, {uncontrolled factor} was not controlled."
  - "As such, {factor} may have added unknown confounding effects."
  - "While this may reflect {mitigating fact}, the results reported may not be indicative of {group}."
- Quotes:
  - "As such, differences in seating, lighting and noise levels across test locations may have added unknown confounding effects." [P76]
  - "the results reported may not be indicative of female performance." [P78]
### Conclusion and future work
- Moves in order: P80 context and the stakes (who benefits); P81 restate study and design; P82 findings with percentages; P83 future work (low end, skill, weapons, PvP); P84 other genres and extensions.
- Sentence shapes: opens "With the growth in", "This paper presents results from", "Analysis of the results shows", "Future work may investigate", "Other future work could apply". Present tense for findings, "may" and "could" for future; "this paper" acts; summary repeats numbers.
- Templates:
  - "Future work may investigate {aspect}. Specifically, {range} can be investigated to better understand {X}."
  - "We intentionally sought out {group}, but further analysis of {factor} may help {goal}."
  - "Other future work could apply the same methodology used in our paper to {other settings}."
  - "Understanding the impact of {X} may help inform {audiences} and motivate {developers}."
- Quotes:
  - "Future work may investigate additional aspects of First-Person Shooter games." [P83]
  - "Other future work could apply the same methodology used in our paper to other game genres" [P84]
## B. Results reporting
- Figure intro, step by step: sentence "Figure N depicts Y versus X for {condition}"; then the axes; then what circles, bars and lines are; then regression fit with R2 and p; then a "take-away"; then cross-figure comparison. Examples: "Figure 5 depicts weapon accuracy versus latency for the automatic rifle (the AK-47)." [P62]; "Figure 9 depicts the results for accuracy, with axes and data as for Figures 5 and 6." [P67]. A worked example ("an accuracy of 20 percent at 25 ms ... 5 percent improvement") explains the dual axis [P62].
- Statistic formats: "R2 of 0.98 and p = 0.001" [P62]; "R2 of 0.99 and p < .001" [P65]; "95% confidence intervals" [P62]; "average base latency of 25.2 milliseconds (ms), with a standard deviation of 2.8 milliseconds" [P31]; "(R = 0.21)" for correlation in caption text; "mean values with standard deviations in parentheses" (Table 4 text); "improves accuracy by 0.6 percent on average"; "out of 1075 rounds, 17 had" [P59]; "20% better than average" [P75]; "mean of 664 hours and a large standard deviation of 827". No effect sizes, no t-tests, no ANOVA, no Bonferroni; inference is regression.
- Tense, person, hedging: present tense for what figures show, past passive for data handling; "we" is rare, figures and "the regression" act. Before a number: the figure and axes; after: "As a take-away" plus interpretation. Hedges are "possibly", "perhaps", "may not follow", "roughly", "generally".
- Number load: values live in prose, tables 5-7 and figures. Typical results sentence has 2-4 numbers. Most dense: "The regression fits the mean values well, with an R2 of 0.98 and p = 0.001." [P62]; or "Figure 10 depicts the results for score ... R2 of 0.98 and p = 0.001. ... 1.2 points per 4 minutes" [P67].
## C. Characteristic words
1. "As a take-away," - "As a take-away, a decrease in latency by 10 ms improves" [P62]
2. "depicts" - "Figure 5 depicts weapon accuracy"
3. "In order to" - "In order to assess the effects of latency" [P46]
4. "In general," - "In general, there have not been studies" [P6]
5. "In contrast," - "In contrast, our work studies play in a complete" [P27]
6. "While" (concessive opener) - "While helpful for ascertaining the impact" [P18]
7. "Moreover," - "Moreover, the latency experienced by the player" [P4]
8. "As such," - "As such, they typically deal with a much higher range" [P21]
9. "perhaps" / "possibly" - "possibly because the user stopped playing" [P59]
10. "not well-known" - "is not well-known" [P4]
11. "the degree to which" - [P4, P5, P80]
12. "intentionally" - "Our user study intentionally focused on" [P77]
13. "carefully" - "carefully configured and instrumented gaming laptops" [P8]
14. "generally" - "players generally think about 120 ms" [P20]
15. "particularly" - "particularly for commercial games" [P4]
16. "show" / "find" (reporting verbs) - "Spjut et al. [40] show a reduction"
17. "Thus," - "Thus, each round had open combat" [P36]
18. "users" - "Users were screened for their skill" [P8]
19. "Specifically," - "Specifically, the low-end of our latency range" [P83]
20. "best case" / "low-end" - "assess “best case” latency conditions" [P30]
## D. Against the reference profiles
- Related work tense | matches advisor | "Dick et al. [12] show via a survey", "Armitage et al. [2] estimate"
- Own earlier work | matches advisor | "Claypool et al. [8] show local latency and target speed exponentially impact"
- Person noun | matches advisor | "users" about 40 times vs "players" in generic statements; "participants" rarer
- Headline N | matches advisor | "Forty-three (43) users were selected" [P53]
- Descriptives | matches neither | prose gives "mean of 664 hours and a large standard deviation of 827"; tables use parentheses
- Effect sizes | matches advisor | none; R2 and p only
- Caption style | matches advisor | "Accuracy – Automatic", "Measuring local latency", no final period on most; fragments
- Definition before use | matches advisor | "(accuracy (shots hit divided by shots fired) and score" [P60] defined in a separate paragraph before figures
- Conclusion future work | matches advisor | "Future work may investigate ... Other future work can explore" [P83]
- Roadmap | matches advisor | one semicolon-joined sentence [P10]
- Method sentence about the design | matches advisor | "we designed a user study that ... brought the lab to the participants" [P29]
- Units | matches advisor | "ms" and "milliseconds" both ("125 ms", "25 milliseconds" [P31]); spaced units common
- "since" | matches advisor | "since matches are decided by the first team" [P9]; "since they combine local latency" [P21]
- "while" | matches advisor | concessive sentence openers "While useful for understanding" [P27]
- Subordinator-initial sentences | matches advisor | "While...", "Since...", "As with..." openers, roughly 8 of 80 sentences (rough)
- Past-tense verb share | matches student | methodology is past passive ("were selected"), unlike advisor profile (rough impression)
- "our" per 1k | matches advisor | "our paper", "our study", "our approach" used in contrast sentences, moderate
## E. If a writer with the student's habits imitated this paper
1. Would lead results with the statistic; this paper opens with the figure and axes, then fit, then "As a take-away".
2. Would use "players" and "participants"; this paper says "users" for its subjects and "players" for the general population.
3. Would report effect sizes and corrected tests; this paper gives only R2 and p of regression, no effect sizes.
4. Would state related work in past tense ("found", "showed"); this paper keeps "show", "find", "estimate".
5. Would write "Thirty-one participants" style spelled-out N; this paper writes "Forty-three (43) users" and "43-person user study".
6. Would put descriptives as (M = x, SD = y); this paper writes "mean of 664 hours and a large standard deviation of 827" and "(SD)" in tables.
7. Would write full-sentence captions with final period; this paper uses short noun fragments ("Score - Sniper versus Automatic").
8. Would write a short paragraph tail for limitations as "could"; this paper pairs each limit with a design rationale ("intentionally", "we did not allow") then concedes with "may".
9. Would avoid "As a take-away" and sentence-initial "While ..." contrasts; this paper uses both repeatedly.
## F. Register and word choice
- Academic vocabulary:
  - "confounding" - "include confounding latency compensation techniques" [P4]
  - "owing to" - "owing to the sensitivity of FPS games" [P4]
  - "prevalence" - "the prevalence of FPS games in the competitive" [P4]
  - "mitigate" - "that try to mitigate the effects of network latency" [P4]
  - "conventional wisdom" - "Despite the conventional wisdom" [P4]
  - "adhere to" - "to adhere to constraints imposed by" [P8]
  - "ascertaining" - "helpful for ascertaining the impact" [P18]
  - "instrumental" - "have been instrumental in better understanding" [P21]
  - "resilient to" - "slower targets resilient to latencies" [P26]
  - "pertain to" - "They also pertain to cloud-based game" [P82]
  - "warranted" - "are warranted" [P83]
  - "delve into" - "do not delve into the effects of latency" [P15]
  - "pitted against" - "users pitted against human players" [P36]
  - "remuneration" - "receive remuneration" [P56]
  - "manifest in" - "this may manifest in a different firing rate" [P72]
- Nominal style: "latency compensation techniques"; "the degree to which the reduced latencies"; "the coefficient of determination"; "statistical significance"; "target speed"; "player performance"; "game responsiveness"; "Quality of Experience" ; also "reaction-time test"; "the prevalence of CS:GO in the esports scene" [P12]. (Drawn from [P4], [P12], [P68].)
- Plain spots:
  - "We were slightly disappointed by the low number of female participants" (Table 4 text)
  - "to bring the lab to the participants" [P29]
  - "perhaps because the user’s attention wandered" [P58]
- Verbs:
  - (a) authors/study: present, measure, analyze, designed, conducted, selected, configured, assess, study, compare. Quotes: "We measure user performance by effectiveness with each weapon" [P60]; "we assembled a set of 11 identical laptops and mice" [P30].
  - (b) data: show, find, improve, impact, fit, depict, degrade, translate, follow, correlate. Quotes: "The regression fits the mean values well" [P62]; "mean user perceptions get worse with latency" [P70].
- One-sentence fingerprint:
  - "As a take-away, a decrease in latency by 10 ms improves score by 1.2 points per 4 minutes of gameplay." [P67]
  - "In general, there have not been studies of local latencies on complete games." [P6]
  - "The circles are the means for all users for that weapon and latency condition, bounded by 95% confidence intervals." [P62]
  - "we designed a user study that, instead of bringing participants to the lab, brought the lab to the participants." [P29]
  - "Despite the conventional wisdom that “faster is better”, the degree to which the reduced latencies" [P4]
