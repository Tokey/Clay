# Voice: The Impact of Latency on Navigation in a First-Person Perspective Game (C-Conf-2022_nav-chi-22)
claypool_lab | 2022 | Proceedings of the ACM Conference on Human Factors in Computing Systems (CHI)
## A. Section by section
### Abstract
- Moves in order: context: latency hurts networked FPS play; gap: moving and shooting studied separately, navigation not; method: 30-person study with custom game; finding: latency hurts performance and QoE.
- Sentence shapes: opens "Competitive first-person shooter games are played", "To better understand latency's impact", "While target selection (aiming and shooting", "This paper presents results from", "Analysis of the results shows". Present tense throughout, "this paper" as actor, 5 sentences, long (30-40 words) with parentheses that gloss terms. One number only (30-person); results stated in words, no statistics.
- Templates: "{Genre} games are played over a network, where latency can degrade {outcome}."
- Templates: "While {well-studied action} is fairly well studied, {target action} is not."
- Templates: "This paper presents results from a {N}-person user study that evaluates {effect} on {action} using {custom game}."
- Templates: "Analysis of the results shows {factor} has pronounced effects on {measures}, with {subjective outcome} following suit."
- Quotes: "While target selection (aiming and shooting at an opponent) is fairly well studied, navigation (moving an avatar into position) is not." [P1]
- Quotes: "Analysis of the results shows latency has pronounced effects on player performance (score and seek positioning)" [P1]
### Introduction
- Moves in order: P2 industry scale (sales, esports prize pools, viewers, all cited); P3 define FPS, latency, and the two sources (local, network); P4 prior latency/game studies and why user studies are costly; P5 alternate approach, per-action study with target-selection examples; P6 gap (navigation little studied; steering work lacks latency/adversary/keyboard); P7 one-sentence roadmap with semicolons. No numbered contributions or RQs.
- Sentence shapes: "Computer games are one of", "Among the myriad of game genres", "There have been numerous studies", "An alternate approach is to", "In regards to first-person shooter", "The rest of this paper". Present tense, "players" and "studies" as actors, "we" absent until later; defines terms with dashes: "Latency – delay between a player's input...". Enumeration inline "1) ... and 2)". Citations in dense numeric ranges [3-5, 24, 28, 30, 40].
- Templates: "{Term} – {definition} – makes {system} less responsive, degrading {outcome}."
- Templates: "An alternate approach is to study the effects of {factor} on individual {actions} {cites}."
- Templates: "While studies of {neighbor topic} {cites} may have a bearing on {topic}, most do not assess {gap}."
- Templates: "A better understanding of {topic} can provide insight into {broader topic}."
- Quotes: "Latency – delay between a player's input and the game responding with audible or visual output – makes first-person shooter games less responsive" [P3]
- Quotes: "However, the other first-person shooter action that has received little attention is navigation." [P6]
- Quotes: "The rest of this paper is organized as follows: Section 2 describes previous work on latency and games" [P7]
### Related work
- Moves in order: P8 section map; per subsection: define the topic; one dense paragraph of cited studies, one verb per study; then a "This related research shows ..." summary; then an "Our work complements/confirms/builds upon ..." positioning paragraph (P11, P13, P15, P18, P22-23).
- Sentence shapes: "Accot and Zhai [1] propose", "The same authors [2] evaluate", "Zhai et al. [47] evaluate", "Dick et al. [14] show via", "Holfeld et al. [20] find". Present tense nearly everywhere; cited authors act; one study per sentence, each 25-40 words with numbers ("greater than 0.98 correlation", "150-180 milliseconds"). Occasional "have been widely studied" present perfect.
- Templates: "{Author} [n] {propose/evaluate/find} {finding}, with {numeric detail}."
- Templates: "This related work shows {synthesis}. Our {study/work} {confirms/complements/builds upon} {it} by {novel focus}."
- Templates: "{Prior work} has not assessed {gap}, particularly as it relates to {focus}."
- Templates: "Our study uses some of the same {values} from this previous work to allow for comparison of results."
- Quotes: "Our work complements this work by examining first-person navigation in a computer game with latency" [P11]
- Quotes: "Our work builds upon this research by focusing on a first-person game with a single action" [P23]
- Quotes: "Our results reinforce this by showing navigation for a player avoiding being seen (hence, shot) is less affected" [P20]
### Methodology (3 Methodology: 3.1 game, 3.2 testbed, 3.3 procedure)
- Moves in order: P24 one-sentence overview in past tense with four verbs; game concept and roles (P25); scoring rules (P26); map (P27); architecture (P28); hardware spec and latency measurement (P29-30); how local vs network latency combine (P32); latency range justification with sources (P33-34); pilot, IRB, procedure (P35-37); opponent decision with reasoning (P38); rounds and MOS (P39); numbered procedure list (P43); incentives (P44).
- Sentence shapes: "In order to assess the", "We designed and implemented a", "Our game is a", "The update rate for", "Users first did a", "Since realistic opponent behavior was deemed". Mixed tense: present for the game ("The map is a single, square room"), past for apparatus actions and procedure ("We added latency", "was conducted"). "We" for design decisions, "users" for participants. Specs as run-on facts with spaced units ("4 GHz", "16 GB", "1 ms").
- Templates: "In order to assess {effect}, we built {instrument}, added {manipulation}, recruited participants, and measured {outcomes}."
- Templates: "Our intent is to assess {factor} over ranges that {might typically be found in practice}."
- Templates: "For consistency of {conditions}, all participants {did X}, who served as a control."
- Templates: "Since {design reason}, we only asked {minimal measure} to avoid fatigue."
- Templates: "Each {condition} was repeated {n} times, for a total of {N} rounds."
- Quotes: "We designed and implemented a custom first-person game in Unity that isolated the action of first-person navigation" [P25]
- Quotes: "Anecdotally, several users said, unprompted, that the game tension felt like a first-person shooter game, albeit without the weapons." [P25]
- Quotes: "Since users played a lot of game rounds (27) and each round was short (40 seconds), we only asked the one question" [P39]
### Results and analysis (4 Results demographics; 5 Analysis 5.1-5.7)
- Moves in order: P46/P48 section map; demographics (P47); opponent consistency check with Figure 4 (P49-51); local vs network test, Figure 5 and KS test (P52, caption text); metric definition (P53); score regression Fig 6, then comparison with prior work (P54-55); QoE Fig 7 and sub-range note (P56-57); seeker/hider times with explanation (P58-60); actions per minute (P61-62); Weibull modeling and validation caveat (P63-66).
- Sentence shapes: "Figure 6 depicts player", "From the graph, there is", "The linear regression fits", "As a take-away, an increase", "Based on our user study", "Put together, latency would appear". Present tense for analysis ("We measure", "we convert", "we fit"), "we" as analyst; hedged interpretation ("possibly because", "As a possible explanation"). Sentences 20-45 words, parentheses and "i.e." glosses.
- Templates: "From the graph, {metric} {trend} with {factor} - i.e., {plain restatement}."
- Templates: "The linear regression fits the means well, with R2 {value} and p {value}."
- Templates: "As a take-away, an increase in {factor} by {unit} {raises/lowers} {metric} by {amount}."
- Templates: "In other words, {plain-language conclusion}."
- Templates: "{Comparison} is considerably higher for {other work} than for {our case}, possibly because {reason}."
- Quotes: "In other words, the participants likely faced a similar challenge regardless of their participation order." [P50]
- Quotes: "Put together, latency would appear to have the strongest effect on navigation when a player is maneuvering to see an opponent" [P60]
- Quotes: "Assuming latency degrades performance for each keypress action, the cumulative effect of latency on the keypress actions means" [P60]
### Discussion
- absent as a section; interpretation is embedded in analysis ("As a possible explanation", P60) and prior-work comparisons (P55).
### Limitations and future work (6)
- Moves in order: sample size (P67); gender skew (P68); single opponent (P69); no latency compensation, with counter-argument (P70); locked settings (P71); future work, validate models (P72); other genres (P73).
- Sentence shapes: "As noted in Section 4", "Our sample is skewed", "Our methodology intentionally had", "Commercial first-person shooter games often", "Serious game players often". Present for claims, "may/could" modals, each limitation followed by "However, ..." or "While ..." defence. "our" dominates.
- Templates: "While this sample size was large enough for {result}, more {X} would tighten the confidence bounds."
- Templates: "Our {choice} intentionally {did X} in order to {goal}. This means, however, that {consequence}."
- Templates: "While we would expect that {trend} would hold for {other case}, the relative amounts may differ."
- Templates: "Thus, our results may not generalize to {setting}. However, since {reason}, our results should still be relevant."
- Templates: "Future work is to {validate X}, then combine {it} with {Y}. Other future work could {extend to Z}."
- Quotes: "Our use of the same human opponent for all users may limit the reproducibility of the study." [P69]
- Quotes: "As noted in Section 5.7, future work is to validate the hiding and seeking models" [P72]
- Quotes: "Other future work could apply the same methodology used in our paper to player actions in other games genres" [P73]
### Conclusion
- Moves in order: P74 restate context and gap (growth, networked play, target selection vs navigation unknown, value of understanding); P75 results recap with numbers (no difference local vs network; linear degradation; seeker vs hider; actions per minute). No separate future-work line in conclusion.
- Sentence shapes: "People are increasingly turning", "Many multi-player computer games", "While previous studies have assessed", "Analysis of results from our", "Across the range of total", "Specifically, player scores". Present tense; "analysis of results" and "player ability" as actors; heavy numbers (25 ms, 375 ms, 60%, 30%).
- Templates: "Analysis of results from our {study} shows that there is no significant difference in {X} versus {Y}."
- Templates: "Across the range of {factor} studied, {A} and {B} both degrade linearly as {factor} increases from {low} to {high}."
- Templates: "{Metric} at {low} is about {value}, falling to about {value} at {high}."
- Quotes: "Player ability to move into position to see opponents decreases with latency; however player ability to hide to avoid being seen does not vary much" [P75]
- Quotes: "While previous studies have assessed the impact of latency on computer games, in general" [P74]
## B. Results reporting
- Figure intro, step by step: (1) state "Figure N depicts Y versus latency"; (2) say how axes/markers read ("The x-axis is..., the y-axis is..., The circles are the score percent means bounded by 95% confidence intervals"); (3) "From the graph," plain trend; (4) regression with R2 and p; (5) "As a take-away" with per-100 ms effect. Later figures say "The axes, data and trendlines are as for Figure 6".
- Example 1: "Figure 6 depicts player score percent versus total latency." [Fig 6 caption text]
- Example 2: "From the graph, mean user QoE degrades with latency." [Fig 7 caption text]
- Stats formats: regression "an R2 of 0.93 and p< .001" [P54]; terse "R2 0.99 and RMSE of 0.01" [P65]; "The p value of the linear regression is 0.54" [P50]; "(p= 0.36)" in parentheses [Fig 5 caption text]; KS "a KS statistic (D) value of 0.08 and p value of 0.29" [Fig 5 caption text]; "R2 = 0.95 and p< .001" [Fig 10 caption text]; descriptives "mean 3.4" [P47]; "an average base latency of 22 milliseconds with a standard deviation of 5 milliseconds" [P30]; percent "about 62% of the time" [P59]; "95% confidence intervals"; "alpha of 0.05" in Table 3 caption. No effect sizes, no t-tests, no Bonferroni, no ANOVA.
- Tense, person, hedging: present tense for results and analysis ("fits", "degrades", "shows"); "we" for analyst actions ("we fit a Weibull distribution", "We compute"); hedges "appear", "suggest", "likely", "possibly", "As a possible explanation"; plain "In other words" restatement follows each number-bearing finding. Before a number: the trend in words; after: "As a take-away" or "This indicates".
- Number load: regression values live in prose and in Table 3 (slope, intercept, R2, p) and Table 4 (Weibull). Typical results sentence carries 1-3 numbers; per-group values are in figures. Most number-dense prose: "With 25 milliseconds of latency, a hider is hidden about 62% of the time, while a seeker sees the opponent about 38% of the time." [P59]. Conclusion P75 is denser (about 8 numbers across 2 sentences).
## C. Characteristic words
1. "As a take-away" - "As a take-away, an increase in total latency by 100 milliseconds" [P54]
2. "In other words" - "In other words, the participants likely faced a similar challenge" [P50]
3. "From the graph" - "From the graph, there is visible variation" [P50]
4. "i.e." - "(i.e., latency degrades player performance and QoE)" [P13]
5. "e.g." - "(e.g., target size and distance)" [P5]
6. "while" (contrast) - "While both sources of latency affect the player" [P3]
7. "since" (reason) - "Since the Hide and Seek server is authoritative" [P32]
8. "Moreover" - "Moreover, given the wide-variety of games" [P4]
9. "Plus" - "Plus, our previous work assessing user experience" [P39]
10. "However" - "However, the other first-person shooter action" [P6]
11. "Thus" - "Thus, our results may not generalize" [P70]
12. "Similarly" - "Similarly, our results for navigation can be directly compared" [P18]
13. "Note," - "Note, all analysis is done using the participant's data" [P51]
14. "in order to" - "In order to assess the effects of latency" [P24]
15. "users" / "players" - "users first did a custom reaction-time test" [P37]
16. "could/may/might" - "Future work could analyze if and how sub-ranges" [P57]
17. "intended" - "intended to be similar to movement in a first-person shooter game" [P1]
18. "pronounced" - "pronounced effect on performance" [P12]
19. "fairly / relatively / slightly" - "relatively unknown" [P74]
20. "has the potential to" - "has the potential to generalize to many games" [P5]
## D. Against the reference profiles
- Mean sentence length | matches advisor | most sentences 25-40 words, few under 10 words; P1 abstract sentences average about 35.
- Short sentences (share) | matches advisor | only a handful (about 8 of 330), e.g. "This data was not analyzed." [P39] (rough count).
- One-sentence paragraphs | matches advisor | P28, P40, P44, P45, P51, P56-ish, P66; roughly 20-25% (rough).
- "we" per 1k | matches neither | moderate, mostly "we" in method and analysis; "our" far commoner ("our game", "our results", "our study").
- "our" per 1k | matches student | "our study", "our game", "our results", "our sample", "our methodology" recur; many per page in limitations.
- Past-tense verb share | matches advisor | present dominates results ("fits", "degrades"); past only for procedure ("was conducted", "We added").
- Related work tense | matches advisor | "propose", "evaluate", "find", "show" ([P10], [P17], [P21]).
- Own earlier work | matches advisor | third person: "Claypool and Claypool [10] study", "Liu et al. [30] measure".
- Hedges per 1k | matches advisor | "possibly", "likely", "appear to", "may", "presumably" common.
- Subordinator-initial sentences | matches advisor | "While ..." and "Since ..." openers: P3, P6, P17, P32, P38, P39, P64, P67, P69.
- Transition-initial sentences | matches advisor | "Moreover", "Similarly", "However", "Thus", "Plus", "Specifically", "In contrast" (about 15).
- "since" per 1k | matches advisor | about 10 uses ("Since the Hide and Seek server is authoritative" [P32]).
- "while" per 1k | matches neither | frequent contrastive "While", about 15 uses.
- Citation rate per 1k | matches advisor | dense numeric brackets, higher in related work, e.g. "[3-5, 24, 28, 30, 40]" [P4].
- Oxford comma share | matches advisor | mixed; "25, 100 and 175 milliseconds" [P33] (no comma) and "Robotics Engineering, Computer Science, or Game Development" [P47] (comma).
- Spaced units per 1k | matches neither | units spaced ("4 GHz", "1 ms") but numbers mostly "N milliseconds".
- "ms" vs "milliseconds" | matches advisor | prose always "milliseconds" ("22 milliseconds" [P30]); "ms" only in table heading "Values (ms)" [P31].
- Decimals per 1k | matches advisor | decimals in R2 and p only; few elsewhere.
- Headline N | matches neither | "30-person user study" [P1]; "our user study had 30 users in total" [P67]; digits, no spelled-out form.
- Person noun | matches advisor | "users" most frequent ("Users first did", "users played"), "players" also common, "participants" for demographics.
- Descriptives | matches advisor | "mean 3.4" [P47]; table caption "mean values are given with standard deviations in parentheses".
- Effect sizes | matches advisor | none; regression R2 and p only.
- Caption style | matches student | "Opponent score versus player order." (fragment, final period) [Fig 4]; "Table 1: Latency values for the user study." mixed with full sentences.
- Definition before use | matches advisor | P58 defines "seeker time" and "hider time" in a separate paragraph before the figure paragraph.
- Conclusion future work | matches advisor | "future work is to validate the hiding and seeking models ... Other future work could apply" [P72-P73].
- Roadmap | matches advisor | one semicolon-joined sentence [P7].
- Method design sentence | matches student | "We designed and implemented a custom first-person game" [P25].
- Nominalizations per 1k | matches advisor | "consistency", "reproducibility", "implementation", "adherence" frequent.
- Numbers per 100 words | matches advisor | numbers concentrated in procedure and conclusion; modest in related work.
## E. If a writer with the student's habits imitated this paper
1. They would write "ms" and "25 ms"; this paper spells "25 milliseconds" in prose, and uses "ms" only in table headers.
2. They would write "players" and "participants" for the main noun; this paper favours "users", then "players", "participants" for demographics.
3. They would give Cohen's dz, ANOVA, or Bonferroni; this paper reports only R2, p, KS D, RMSE and regression slopes.
4. They would spell "Thirty participants"; this paper writes "30-person user study" and "30 users" with digits.
5. They would narrate related work in past tense ("found", "showed"); this paper uses present ("find", "propose", "evaluate").
6. They would drop the paired "This related work shows ... Our work builds upon" move; this paper ends every related-work block with it.
7. They would use "Future work could" only; this paper uses "future work is to ..." then "Other future work could ...".
8. They would write short punchy sentences and avoid "Since"-openers; this paper uses long 30-45 word sentences with "Since", "While", "Moreover", and "Plus".
## F. Register and word choice
- Academic vocabulary: "owing to the sensitivity of first-person shooter games to network latency" [P4]
- Academic vocabulary: "latency has pronounced effects on player performance" [P1]
- Academic vocabulary: "in an environment akin to a first-person shooter game" [P25]
- Academic vocabulary: "Among the myriad of game genres available" [P3]
- Academic vocabulary: "slower targets resilient to latencies as high as 150 milliseconds" [P17]
- Academic vocabulary: "competitive gamers more adept at compensating for impaired conditions" [P21]
- Academic vocabulary: "as a scrutiny of the consistency of play conditions" [P48]
- Academic vocabulary: "We analyze the converse" [P61]
- Academic vocabulary: "local latency manifests similarly to network latency" [P32]
- Academic vocabulary: "Since realistic opponent behavior was deemed essential" [P38]
- Academic vocabulary: "more users would tighten the confidence bounds" [P67]
- Academic vocabulary: "may have a bearing on navigation" [P6]
- Academic vocabulary: "can be used as a proxy for aiming" [P74]
- Academic vocabulary: "validate and ascertain if the model results hold" [P66]
- Academic vocabulary: "evidenced by the growth in the game and esports industries" [P74]
- Nominal style: "the sensitivity of first-person shooter games to network latency" [P4]
- Nominal style: "the adversarial nature of opponents in first-person shooter combat" [P6]
- Nominal style: "strict adherence to a fixed path" [P55]
- Nominal style: "the cumulative effect of latency on the keypress actions" [P60]
- Nominal style: "consistency of play conditions across players" [P48]
- Nominal style: "the reproducibility of the study" [P69]
- Nominal style: "deployment or development of algorithms that mitigate latency" [P19]
- Nominal style: "the degree to which latency impacts individual actions within a game" [P74]
- Plain spots: "We were slightly disappointed by the low number of female participants" [P47]
- Plain spots: "Anecdotally, several users said, unprompted, that the game tension felt like a first-person shooter game" [P25]
- Plain spots: "Study participants were solicited via university email lists." [P45]
- Verbs (a) study and authors do: assess, measure, study, evaluate, examine, analyze, compute, convert, fit, build.
- Verbs (b) data show: find, show, degrade, decrease, fit, suggest, indicate, depict, hold, vary.
- Verb quote (assess): "we built a custom game that isolates the navigation action" [P24]
- Verb quote (fit): "we fit a Weibull distribution to the data" [P64]
- Verb quote (find): "They find resolution has little impact on both tasks" [P12]
- Verb quote (degrade): "players perform worse with higher latency" [Fig 6 caption text]
- One-sentence fingerprint: "As a take-away, an increase in total latency by 100 milliseconds decreases score percent by 4.4." [P54]
- One-sentence fingerprint: "In other words, the participants likely faced a similar challenge regardless of their participation order." [P50]
- One-sentence fingerprint: "Our study confirms these effects (i.e., latency degrades player performance and QoE), while providing measurements specific to navigation in a first-person game." [P13]
- One-sentence fingerprint: "Anecdotally, several users said, unprompted, that the game tension felt like a first-person shooter game, albeit without the weapons." [P25]
- One-sentence fingerprint: "Future work could analyze if and how sub-ranges of latency deviate from the overall linear trend." [P57]
