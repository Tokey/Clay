# Voice: The Impact of Latency on Target Selection in First-Person Shooter Games (C-Conf-2023_3d-selection-23)
claypool_lab | 2023 | Proceedings of the ACM Multimedia Systems Conference (MMSys)
## A. Section by section
### Abstract
- Moves in order: gap: 2D selection studied, 3D not; study: user study via bespoke FPS; findings: latency degrades performance and QoE, combined techniques cancel it; contribution: analytic model.
- Sentence shapes: 4 sentences, 120 words; openers "While target selection in", "This paper presents results", "Analysis of the results shows", "We derive a basic"; present tense; actor is "this paper" then "we"; no numbers.
- Templates: While {2D case} is fairly well-studied, {3D case} is not. | This paper presents results from a user study that evaluates {IV} on {task}. | We derive a basic analytic model for {quantity}.
- Quotes: "letting players perform and feel as if there is no network latency" [P1]; "Individual latency compensation techniques cannot fully overcome the effects of latency but combined techniques can" [P1].
### Introduction
- Moves in order: market context with statistics; genre and latency definition; prior studies and limits of user studies; action-level alternative and gap; study overview; findings with slopes; roadmap.
- Sentence shapes: "Computer games are one", "Among the myriad game", "There have been numerous", "An alternate approach is", "This paper presents the results", "The rest of this paper"; present tense with "we isolate"; long sentences (25-40 words) with dash-set definitions and bracketed citation lists; parentheses for "e.g.," examples; numbers: percentages and dollar figures early.
- Templates: {Term} - {definition} - makes {genre} less responsive, degrading {performance}. | An alternate approach is to study {x} on individual {actions} [refs]. | But these approaches have generally fallen short in {y}. | We isolate {action} and study the impact of {IV} on {DV}.
- Quotes: "Latency compensation techniques can mitigate the effects of network latency on players and may improve player performance" [P3]; "The rest of this paper is organized as follows" [P8].
### Related Work
- Moves in order: signpost of four areas; per area, one-line why-it-matters, author-by-author survey, gap sentence; compensation techniques taxonomy.
- Sentence shapes: "Long and Gutwin [32] study", "They find target speed", "Claypool et al. [6] investigate", "Janzen and Teather [17] conduct", "Liu et al. [24] combine"; present tense; third person including lab's own work; one sentence per study, 15-30 words; game titles with (Publisher, year) parentheses.
- Templates: {Author} et al. [n] {study/find/show} {result}. | {Author} [n] estimate {threshold} for {game} ({Publisher}, {year}) to be about {x}. | While such work has been instrumental in {y}, their results are for {limit}.
- Quotes: "Their work reveals low frame rates have a significant performance cost" [P11]; "Our paper takes steps to start to address these shortcomings." [P22].
### Methodology
- Moves in order: overview sentence; game design; bot data; logging and rules; architecture; testbed hardware; latency measurement; latency ranges and tools; compensation conditions and validity; target motion; procedure; conditions A-D; rounds count; MOS item; duration; recruitment.
- Sentence shapes: "We designed and implemented", "To mimic opponent movement", "The update rate for", "Each frame, the game", "We added latency to"; mixed past and present (study actions past, game properties present); "we" for design choices, passive for equipment; long hardware lists; numbers dense in parentheses.
- Templates: To {goal}, we {built / extracted / added} {thing}. | The {hardware} is {model} with {spec}. | There are {n} conditions investigating {x} ({fixed values}): {levels}. | Each condition above was repeated {n} times, for a total of {arithmetic}.
- Quotes: "In the game, the player stays at a fixed position at a corner of the map" [P24]; "Since our game is monitored by a proctor, cheating is not an issue" [P36].
### Analysis (Results)
- Moves in order: roadmap; demographics; no-compensation analysis; compensation definitions then lines; local plus network; target motion; model derivation and fit.
- Sentence shapes: "We first analyze player", "Since previous work [28]", "The linear regressions fit", "From the graph", "As a take-away", "In Figure 5a, without"; present tense; figure objects as subjects ("The black line is almost flat"); medium sentences with R2 and p inline; numbers in prose plus figures.
- Templates: Figure {n} depicts {y} versus {x}. | From the graph, {trend}, indicating that {interpretation}. | The linear regressions fit the means well, with R2 {a} and p = {b}. | As a take-away, an increase in {x} by {k} {unit} {changes} {y} by about {z}.
- Quotes: "As a take away, with both self-prediction and time warp together, latency does not appreciably affect player performance nor QoE" [P66]; "Note, the second hit times are affected by the weapon firing rate" [P58].
### Discussion
- Moves in order: match to Fitts' Law; compensation matches expectation; surprising QoE result with speculation; practical advice on jumping; heavy-tailed models and law idea; simulation recipe.
- Sentence shapes: "The analysis of the first", "The performance of the player", "However, the fact that", "As noted, FPS players often", "Considering moving and shooting"; present tense with "may" and "could"; mixed "our results" and player-oriented advice.
- Templates: {Result} matches expectations based on {theory}. | This lack of {x} may be because {reason}. | Our results could provide a foundation for {y}.
- Quotes: "so this casts doubt on jumping as a dodging technique" [P85]; "which is somewhat surprising" [P84].
### Limitations
- Moves in order: one paragraph per threat (bot, single weapon, skewed sample, learning, fixed settings), each design-then-impact.
- Sentence shapes: "Our methodology intentionally had", "In our custom game, the player", "As noted in Section", "There might be learning", "Serious game players often"; past for choices, "may" for impact; 20-30 words.
- Templates: {Design choice}. However, {why it matters}. | While this may reflect {x}, the results may not be indicative of {y}. | We did not {action}, since {reason}.
- Quotes: "our sample is skewed towards young males" [P90]; "our shuffled test conditions across all rounds should minimize any learning effects" [P91].
### Conclusion and future work
- Moves in order: why it matters; what was done with counts; findings with numbers; future work (own, others, other genres).
- Sentence shapes: "Understanding the effects of", "This paper presents results", "Analysis of the results shows", "Our future work is", "Other future work could", "Our methodology could be"; present and past; long.
- Templates: This paper presents results from a user study on {x} under controlled {y}. | Our future work is to {x}. | Other future work could explore {y}. | Our methodology could be used for {other context}.
- Quotes: "Our future work is to investigate the impact of latency on first-person shooter games" [P95]; "Other future work can investigate first-person selection with different types of weapons" [P95].
## B. Results reporting
- Figure intro, step by step: (1) "Figure Na depicts {y} versus {x}"; (2) axes sentence; (3) encoding (circles = means, bounds = 95% CIs, colours); (4) "From the graph, {trend}"; (5) fit stats; (6) "As a take-away". Examples: "Figure 3a depicts the elapsed time required to select (hit) the target versus the total latency." ; "From the graph, the elapsed times increase with latency, indicating that latency makes it harder for players to shoot an opponent."
- Statistic formats: "with 𝑅2 0.92 and 𝑝= 0.001 for the first hit (blue)"; "𝑝< 0.001"; "average root mean-square error (RMSE) of 0.041" [P81]; "a medium correlation with an 𝑅at -0.32" [P59]; "a total (3 + 12 + 3 + 3) × 3 = 63 rounds" [P47]; "average base latency of 22 milliseconds, with a standard deviation of 5 milliseconds" [P31]; "about 60% shorter" [P94]; "1/2 the elapsed time and twice the accuracy" [P73].
- Tense, person, hedging: present tense, impersonal ("the blue line", "the data"), "we" appears only to open an analysis ("We first analyze"); results are declarative, hedges ("may", "somewhat", "likely") appear in discussion; before a number comes the figure pointer, after it a plain-language reading ("indicating that ...").
- Number load: values in prose (R2, p, slopes), with means in figures and Table 2-4; typical results sentence carries 2-4 numbers; densest: "The blue, red and purple lines fit their respective mean values well, with 𝑅2 0.95, 0.89 and 0.88 and 𝑝= 0.025, 0.057, 0.061 respectively." [P63]
## C. Characteristic words
1. "While" (concessive opener): "While useful for understanding ..." [P15]
2. "Since" (causal opener): "Since previous work [28] shows" [P55]
3. "Moreover": "Moreover, the previous work is for target selection in a 2D environment" [P12]
4. "However": "However, even when using both" [P69]
5. "Thus": "Thus, the analysis in this section pertains" [P55]
6. "Hence": "Hence, for all subsequent analysis" [P58]
7. "In contrast": "In contrast, for 3D target selection" [P12]
8. "Specifically": "Specifically, movements away from the player" [P24]
9. "Similarly": "Similarly, our intent is to assess" [P34]
10. "find / show / reveal": "They find target speed directly affects" [P11]
11. "isolate": "isolates the shooting action" [P23]
12. "mitigate": "can mitigate the effects of network latency" [P3]
13. "somewhat": "somewhat matches expectations" [P83]
14. "likely": "likely hold in other first-person shooter games" [P73]
15. "about": "about 13% for the first hit" [P57]
16. "As a take-away": "As a take-away, an increase in total latency" [P57]
17. "From the graph": "From the graph, latency degrades" (figure text)
18. "In other words": "In other words, neither the client notification" [P37]
19. "players / users": "players ... users" as in [P3] and [P40]
20. "the focus of our work": "the focus of our work" [P12]
## D. Against the reference profiles
Mean sentence length | matches advisor | long sentences of 25-40 words common in intro and methodology
Short sentences (share) | matches advisor | few under 8 words ("It takes two hits to kill the bot.")
One-sentence paragraphs | matches advisor | about 15 of 95 paragraphs
"we" per 1k words | matches advisor | about 2-3 per 1k; "we built", "we derive", "We first analyze"
"our" per 1k words | matches advisor | "our game", "our methodology", "our work" about 4 per 1k, rough
Past-tense verb share | matches advisor | methodology mixed but analysis and related work present
Related work tense | matches advisor | "They find", "investigate", "conduct", "show"
Own earlier work | matches advisor | "Liu et al. [29] measure"; "our previous work [25]" also appears once
Subordinator-initial sentences | matches advisor | "While", "Since", "Given", "Although" initial sentences common, about 10+
Transition-initial sentences | matches advisor | "Moreover,", "Thus,", "Hence,", "However,", "Similarly,"
"since" per 1k | matches advisor | "Since the game server is authoritative", "Since our game is monitored", four or more uses
"while" per 1k | matches advisor | 15 or more uses, rough
Oxford comma share | matches advisor | "Excellent, Good, Fair, Poor or Bad"; "mouse, OS and monitor"
Spaced units | matches neither | "25 ms" but also "22 milliseconds" in methodology
"ms" vs "milliseconds" | matches neither | "ms" in analysis, "milliseconds" throughout methodology
Headline N | matches advisor | "Thirty-nine (39) users were recruited"
Person noun | matches neither | players and users used about equally, "participants" in demographics
Descriptives | matches advisor | "mean 3.4" and table text, no M= SD= in results prose
Effect sizes | matches advisor | none reported
Caption style | matches advisor | "Client and server configuration." and "Versus target motion" noun phrases; period varies
Definition before use | matches advisor | self-prediction and time warp defined in a separate paragraph before figure reading
Conclusion future work | matches advisor | "Our future work is to ... Other future work could explore"
Roadmap | matches advisor | one sentence with semicolons [P8]
Method sentence about design | matches advisor | "This paper presents ... a user study that evaluates" and "we built a custom game"
Nominalizations | matches advisor | "the sensitivity of first-person shooter games to network latency"
## E. If a writer with the student's habits imitated this paper
1. Past tense in related work ("found", "showed"); this paper writes "They find", "Their analysis shows".
2. Oxford commas; this paper writes lists without them ("local latency, network latency and latency compensation techniques").
3. "M = 3.4, SD = 1.1" descriptives; this paper gives means in plain words ("mean 3.4") and slopes per 100 ms.
4. Effect sizes with Bonferroni correction; this paper reports only R2 and p and never names the test.
5. "Thirty-one participants" and "players" everywhere; this paper uses "Thirty-nine (39) users" and mixes users, players, participants.
6. Mostly "ms" with spaced units; this paper spells out "milliseconds" in methodology.
7. Separate definition sentence placed after figure; this paper defines techniques in their own paragraph before the figure reading.
8. A "contributions" list or numbered RQs; this paper has none, only one overview paragraph and one findings paragraph.
## F. Register and word choice
- Academic vocabulary:
  1. "exacerbated": "effects of latency on selection are exacerbated by fast target speeds" [P11]
  2. "ameliorate": "both ameliorate the effects of network latency on QoE" (Fig 4c text)
  3. "mitigate": "can mitigate the effects of network latency on players" [P3]
  4. "akin to": "in a matter akin to first-person shooter games" [P93]
  5. "manifest": "they manifest differently" [P3]
  6. "resilient to": "slower targets resilient to latency as high as 150 ms" [P11]
  7. "owing to": "owing to the sensitivity of first-person shooter games" [P4]
  8. "pertains to": "the analysis in this section pertains to selecting" [P55]
  9. "instrumental in": "such work has been instrumental in better understanding" [P19]
  10. "myriad": "Among the myriad game genres available" [P3]
  11. "albeit": "albeit neither provides much in the way of QoE benefit" [P84]
  12. "casts doubt on": "this casts doubt on jumping as a dodging technique" [P85]
  13. "indicative of": "may not be indicative of players outside of this demographic" [P90]
  14. "whereupon": "a countdown timer whereupon a bot spawns" [P28]
  15. "adept at": "competitive gamers more adept at compensating for impaired conditions" [P17]
- Nominal style: "the sensitivity of first-person shooter games to network latency" [P4]; "the popularity of first-person shooter games" [P4]; "Understanding the effects of local latency on games" [P13]; "the frequency of direction changes and jumps" [P25]; "the consistency of player performance" [P47]; "shot resolution as if there is no additional network latency" [P83]; "the degree to which they hold" [P73]; "the frequency and height of the jumping" [P73].
- Plain spots: "Basically, each technique provides about “half” the performance benefit of the combined pair" [P84]; "In other words, neither the client notification nor rollback state would change" [P37]; "Note, the second hit times are affected by the weapon firing rate" [P58].
- Verbs: (a) study and authors: present, isolate, derive, investigate, analyze, compare, implement, add, recruit, fit; (b) data show: show, indicate, degrade, improve, mitigate, increase, decrease, depict, overcome, fit well. Typical quotes: "We derive a basic analytic model" [P1]; "Analysis of the results indicates both subjective Quality of Experience (QoE) and objective player performance degrade linearly" [P7]; "we fit an exponential function to the data" [P77]; "The linear regressions fit the means well" [P56].
- One-sentence fingerprint:
  1. "Our paper takes steps to start to address these shortcomings." [P22]
  2. "In most cases, selecting a target as fast as possible is desirable, but accuracy is often considered, too." [P10]
  3. "This means local latency makes game controls feel unresponsive, while network latency makes player actions resolve later by the server." [P3]
  4. "As a take away, with both self-prediction and time warp together, latency does not appreciably affect player performance nor QoE for 3D target selection." [P66]
  5. "Moreover, jumping – a commonly used tactic by first-person shooter opponents – does not significantly degrade the shooting performance of players shooting at the jumper." [P73]
