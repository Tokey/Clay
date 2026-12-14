# Anatomy: Compensating for Latency in Cloud-based Game Streaming using Attribute Scaling (C-Conf-2022_game-scale-qomex-22)
## 1. Study type and thinking process
- Study type: user study + system/implementation (two custom games, deployed on a commercial streaming service). Short paper (about 3 pages, IEEE two-column, QoMEX 2022). Applies models from the authors' earlier work [18].
- Research questions / goals: none stated as RQs (inferred): does attribute scaling, driven by the earlier models, keep player accuracy and QoE near the no-latency level in full games on real cloud streaming? Goal sentence: "This paper presents a step towards attribute scaling for latency compensation in a game engine." [P8]
- Motivation chain:
  - Context: cloud game streaming uses thin clients that are "only sending user input" and receiving video, so every action pays round-trip latency [P3].
  - Problem: "Prior work has shown even modest amounts of latency can impact player performance and Quality of Experience" [P3].
  - Gap: usual network-game compensation "cannot be applied" because the thin client lacks game state and render power [P3]; attribute scaling is promising but only tested via models [16]-[18], not in "actual, full-featured games" [P8].
  - This paper: builds two custom games with scaling models, deploys on Google Stadia, runs two user studies [P8].
  - Approach: spatial scaling (hitbox size, Catalyst) and temporal scaling (target window, Nova), driven by measured latency and a difficulty parameter [P11, P13, P16-P19].
  - Findings: compensation raises accuracy at every added latency level; QoE gains are small, significant for Nova only [P29-P33].
  - Implications: "additional tuning work needed for QoE"; build scaling into a game engine such as UE4 [P34].
- Design decisions with justification:
  - Two games with different attribute types | show spatial and temporal scaling | "each with a different attribute scaling technique" [P8]
  - Custom games from scratch in UE4 | need access to object attributes | "We designed and developed two custom games from scratch" [P9]
  - Deploy on Google Stadia | a commercial platform that supports developer-side changes | "others, such as Google Stadia, provide and encourage development targeted for their platform" [P5]
  - Custom router and Clumsy to add latency | control latency exactly | "used to add additional latency to the client network uplink and downlink" [P21]
  - AI bots for Catalyst | only one human per team needed | "we developed AI players (“bots”) so the user study could have only one human participant" [P22]
  - Only one player lagged | keep the opponent a constant | "Only one player had added latency while the opponent had no added latency" [P23]
  - Tutorial round discarded | practice | "After a tutorial (results discarded)" [P23]
  - Accuracy as main metric | fits the scaling models | "the main performance metric is accuracy" [P15]
  - Analyze Fireball only | space and coverage | "only Fireball is analyzed here due to space constraints and since it accounted for 60% of all spells cast" [P27]
  - Rounds with >= 5 casts only | stable accuracy estimate | "rounds were a player cast fireball 5 or more times" [P27]
  - EWMA smoothing of latency (alpha 0.9) | stable estimate from the API | "smoothed with an exponentially weighted moving average" [P14]
- User study details:
  - IVs: added latency (Catalyst 0, 100, 200 ms; Nova 0, 50, 100, 150 ms) x latency compensation (on/off). Game is a separate study (two studies).
  - DVs: accuracy (Catalyst shots hit / shots fired; Nova notes hit / notes spawned); QoE as MOS, 1.0-5.0 typed in a text box with a labelled scale (Excellent, Good, Fair, Poor, Bad), item "Please rate your experience" [P24].
  - Design: within-subject (paired t-test mentioned [P32]); order "randomly shuffled" for both games [P23]; no counterbalancing scheme named.
  - Rounds: Catalyst 7 rounds of 3 min; Nova 17 rounds of 45 s, after a discarded tutorial [P23].
  - N: Catalyst 26 recruited, proctor data dropped, "18 participants with latency conditions and 8 participants without"; Nova 27 [P26].
  - Recruitment: "University mailing lists"; course credit possible [P25]. No money. Session length not stated.
  - Hardware: 13" laptops, wired Ethernet, 1920x1080 @ 60 Hz, Windows 10, Stadia in Chrome; local latency 39.2 ms (sigma 6.9) / 39.6 ms (sigma 5.9) by 1000 f/s camera; Stadia base latency 11 ms (sigma 2.3) [P20-P21].
  - Questionnaire: MOS only after each round; Table I has demographics and a "Gamer score" self-rating, 1-low to 5-high [P26].
  - Exclusions: proctor data; rounds with fewer than 5 fireballs [P26-P27].
- Analysis actually performed: per-condition mean change in accuracy with 90% CI (Fig. 4); overall t-tests with and without compensation; per-latency significance at alpha 0.05; QoE means by latency in prose, plus overall t-test. No ANOVA, no effect sizes, no post-hoc correction. Order: participants, performance (figure then test), QoE (prose then test); Catalyst before Nova in each.
- Claim scoping: hedged verbs ("can improve", "may improve QoE", "potentially"); explicit sample-size caveat when a QoE effect is not significant ("given the relatively small sample size"); conclusion limited to "player performance" and "additional tuning work needed for QoE". Generalization is by design intent ("for all players, regardless of their clients’ latencies") not by data.
## 2. Section-by-section move map
### Abstract - purpose: problem, technique, method, finding in 3 sentences plus a heading-fused result clause
[P1] Problem-technique-method: states latency harm, the technique, then what was built and measured | template: {Technology} has the disadvantage of {harm}, {effect}. {Technique} can {benefit}, potentially {stronger claim}. We {verb} {technique} into {N systems}, deploy ... and evaluate ...
[P2] Finding (extraction fused with a heading): results claim with hedged QoE | template: Analysis through a user study shows that our {method} improve {DV1} and may improve {DV2} compared to {baseline}.
### I Introduction - purpose: motivate attribute scaling for cloud streaming and preview the study
[P3] Context + problem + prior work: define cloud streaming, name latency cost, cite 6 refs, note traditional fixes fail | template: {Topic} differs from {related topic} in that {defining feature}. While ..., it has the significant disadvantage of {cost}.
[P4] Technique introduction: names attribute scaling with 5 citations and how it would work | template: One promising technique for {domain} is {technique} [refs]. To {goal}, the {object attributes} can be scaled according to {input}.
[P5] Benefit + positioning: uniform experience; contrast with other platforms | template: This can provide for {benefit}, for all {users}, regardless of {factor}. While some {systems} ..., others, such as {X}, ...
[P6] Figure 1a subcaption leaked into text | template: (a) {Name} - a {genre} game.
[P7] Figure 1b subcaption leaked into text | template: (b) {Name} - a {genre} game.
[P8] This-paper paragraph: contribution, method, deployment, study, finding (cut by column break) | template: This paper presents a step towards {X}. We develop {N things} each with {feature}. We deploy ... and use them in {N} user studies to evaluate ...
### II (heading not extracted) A Games and Attribute Scaling - purpose: describe the two games, scaling methods and equations
[P9] Opener: design/development statement with tool and version | template: We designed and developed {N} custom games from scratch using {engine} ({version}).
[P10] Game 1 description + figure pointer | template: {Game} is a {genre} where players {action}. Figure {Na} shows a screen shot. The player {does} ...
[P11] Scaling method for game 1 with figure pointer and rationale | template: The {type} attribute scaling method for {Game} is shown in Figure {N}. The scaling factor increases with latency to keep {metric} at {baseline}.
[P12] Game 2 description + figure pointer | template: {Game} is a {genre} where players {action}. Figure {Nb} shows a screen shot.
[P13] Scaling method for game 2 | template: The {type} attribute scaling for {Game} is depicted in Figure {N}, with {axis note}. The {attribute} is scaled ({direction}) with latency.
[P14] Deployment and latency measurement | template: Both games are deployed to {platform}. Latency is computed using {API} ..., smoothed with {filter} ({param}).
[P15] Metric definitions + pointer to earlier work | template: For both games, the main performance metric is {metric}. For {A}, {metric} is {formula}. Our previous work took ... [ref].
[P16] Equation lead-in for game 1 | template: From [{ref}], for {Game}, the {factor} ({symbol}) is:
[P17] Equation 1 variable legend | template: where {l} is {meaning} (in {unit}) and {d} is {meaning} ({detail}, in {unit}).
[P18] Equation lead-in for game 2 | template: For {Game}, the {factor} ({symbol}) is:
[P19] Equation 2 legend + designer workflow | template: where ... Nova has several songs built-in, with cooldowns ranging between 0.75s (easy) and 0.5s (hard). For a given game level, the game designer chooses ...
### II.B User Study - purpose: testbed, conditions, QoE measure, recruitment
[P20] Testbed and client hardware | template: We setup a testbed where we deployed {X} to {Y} and added controlled amounts of latency. The clients were {hardware}, ... measured with {tool} was {value} ({sigma} {value}).
[P21] Network details and tool | template: The {server} mean base round-trip latency from our testbed was {value} ({sigma} {value}). {Tool} {version}, a {description}, was used to ...
[P22] Design accommodation | template: While {Game} is intended to be {format}, we developed {substitute} so the user study could have {constraint}.
[P23] Conditions and round structure for both games | template: For {Game}, users played {N} rounds total. After a tutorial (results discarded), users played {time} rounds with {levels} of added latency, and {technique} either on or off. Conditions were randomly shuffled.
[P24] QoE measure | template: After each round, participants filled out a survey to indicate their quality of experience via a Mean Opinion Score (MOS) "{item}". Input was via ...
[P25] Recruitment | template: Participants were recruited via {channel}. Students could receive {incentive}.
### III Analysis A Participants - purpose: N, exclusions, demographics
[P26] Participants: counts per game, exclusion, Table I pointer, Gamer score definition | template: {Game} had {N} users participate in the study. ... Table I summarizes, showing means with standard deviations in parentheses.
### III.B Performance - purpose: accuracy results per game
[P27] Analysis scope: what is analyzed and why (spell restriction, round filter) | template: {Game} has {N}, but only {X} is analyzed here due to {reason} and since {reason}. We computed {metric} only for ...
[P28] Figure 4a reading (opening cut by extraction): axes, series colors, CI, trend, contrast | template: Each point is the mean for all users for that condition, shown with a 90% confidence interval. From the data, without {X}, {metric} decreases with {IV}.
[P29] Catalyst test: per-level significance then overall t-test | template: Differences in {DV} with {X} were statistically significant (alpha 0.05) at all {levels}. Overall, there was a significant difference in {DV} for {A} (M=, SD=) and {B} (M=, SD=), t(df)=, p=.
[P30] Nova (second paragraph; sentence reused verbatim from P29, then Fig. 4b reading in caption text) | template: same as P29 with new numbers.
### III.C Quality of Experience - purpose: MOS trend and tests
[P31] One-sentence paragraph: shared trend | template: For both {A} and {B}, participant QoE decreased with added latency both with and without {X}.
[P32] Catalyst QoE: baseline, drop, percent lift, caveat, non-significant test | template: For {Game}, QoE values without added latency averaged {v}, ... However, given {caveats}, there was not a significant effect ...
[P33] Nova QoE: baseline, slope, percent lift, significant test | template: For {Game}, QoE values ... averaged {v}, and decreased about {x} points per {step}. Overall, there was a significant effect on the QoE for ...
### IV Conclusion - purpose: restate technique, method, finding, future work in one paragraph
[P34] Single-paragraph conclusion: claim, what was done, finding with caveat, future work | template: {Technique} can improve {domain} by {mechanism}. We incorporate ... Evaluation via {N} user studies shows ..., with {X} needed for {Y}. Future work is also to ...
## 3. Signature phrasing (verbatim, <= 25 words)
Section openers
1. "Cloud-based game streaming differs from traditional online games in that game streaming clients are relatively lightweight" [P3]
2. "We designed and developed two custom games from scratch using Unreal Engine (UE4 v4.25)." [P9]
3. "We setup a testbed where we deployed our games" [P20]
4. "Catalyst had 26 users participate in the study." [P26]
5. "For both Catalyst and Nova, participant QoE decreased with added latency both with and without latency compensation." [P31]
6. "Game attribute scaling can improve cloud-based game streaming by adjustments to keep the challenge as intended by the game designer." [P34]
Paragraph openers
7. "One promising technique for cloud-based game streaming is attribute scaling" [P4]
8. "This paper presents a step towards attribute scaling for latency compensation in a game engine." [P8]
9. "Nova is a first person rhythm game where players shoot invading asteroids at times aligned with the music." [P12]
10. "Both games are deployed to the Google Stadia cloud-based game streaming service." [P14]
11. "For both games, the main performance metric is accuracy." [P15]
12. "For Catalyst, users played 7 rounds total." [P23]
13. "Participants were recruited via University mailing lists." [P25]
Transitions
14. "However, given the relatively small sample size" [P32]
15. "In converse, with hitbox attribute scaling, accuracy remains high despite the latency." [P28]
16. "From the data, without latency compensation, accuracy decreases with latency" [P28]
17. "Overall, there was a significant difference in accuracy" [P29]
18. "While some cloud-based game streaming systems may seek to deliver single-player games without source-code changes, others" [P5]
19. "From [18], for Catalyst, the hitbox scaling factor (s) is:" [P16]
Introducing figures/tables
20. "Figure 1a shows a screen shot." [P10]
21. "The spatial attribute scaling method for Catalyst is shown in Figure 2." [P11]
22. "The temporal attribute scaling for Nova is depicted in Figure 3, with time progressing left to right." [P13]
23. "Table I summarizes, showing means with standard deviations in parentheses." [P26]
24. "Figure 4a depicts the accuracy of the fireball spell versus latency." [P28, opening as extracted in caption list]
25. "The horizontal axis is the added latency and the vertical axis is the change in accuracy from the base condition without added latency." [P28]
26. "Figure 4b shows the change in accuracy for Nova with added latency, with axes and data as for Figure 4a." [P30]
27. "The red data are for rounds with no latency compensation and the green data are with hitbox attribute scaling." [P28]
Reporting results and numbers
28. "degrading by almost half from 0 to 200 milliseconds of latency" [P28]
29. "dropping about 15% at 150 ms" [P30]
30. "accuracy is resilient through 100 ms of latency, and about 5% better at 150 ms" [P30]
31. "decreased slightly to 4.0 with latency 100 ms and then dropped sharply to about 2.8 with latency 200 ms" [P32]
32. "With latency compensation on, QoE values were about 10% higher at 100 ms but only about 5% higher at 200 ms." [P32]
33. "With latency compensation on, QoE values were 3% higher at 50 ms and 10% higher at 150 ms." [P33]
Statistical reporting
34. "Differences in accuracy with latency compensation were statistically significant (α 0.05) at all added latency values." [P29]
35. "Overall, there was a significant difference in accuracy for rounds using compensation (M=93.5, SD=9.9) and no compensation (M=89.1, SD=14.6), t(98)=3.03, p=0.003." [P30]
36. "there was not a significant effect on the difference in QoE for compensation on (M=3.7, SD=1.2) and compensation off (M=3.5, SD=1.1), t(53)=-0.73, p=0.23" [P32]
37. "Overall, there was a significant effect on the QoE for compensation on (M=3.9, SD=1.2) and compensation off (M=3.7, SD=1.2), t(197)=1.87, p=0.03." [P33]
38. "shown with a 90% confidence interval" [P28]
Describing the game/system
39. "Catalyst is a first person, team, capture-the-flag game where players cast spells (a total of 10 are available) instead of using weapons." [P10]
40. "The scaling factor increases with latency to keep player accuracy at the no latency condition." [P11]
41. "In the actual game, the hitboxes are invisible." [P11]
42. "The time window duration is scaled (lengthened) with latency." [P13]
43. "accuracy is shots hit divided by shots fired" [P15]
Procedure, participants, hardware
44. "The Google Stadia servers mean base round-trip latency from our testbed was 11 ms (σ 2.3 ms)." [P21]
45. "The local system latency measured with a 1000 f/s camera (a Casio EX-ZR100) was 39.2 ms (σ 6.9 ms)" [P20]
46. "After a tutorial (results discarded), users played 3-minute rounds with 0, 100, or 200 ms of added latency" [P23]
47. "Conditions were randomly shuffled for both games." [P23]
48. "Students could receive credit for game or psychology courses." [P25]
49. "The proctor data was discarded from our analysis." [P26]
Citing prior work
50. "Prior work has shown even modest amounts of latency can impact player performance and Quality of Experience (QoE) [2], [3], [4], [5], [6], [7]." [P3]
51. "Our previous work took user study data and derived models that relate attribute scaling to player performance, game difficulty and scale factor [18]." [P15]
52. "Approaches to compensate for network latency have been widely used in traditional multiplayer network games [8], [9]" [P3]
Hedging / limiting
53. "Attribute adjustments would not necessarily be appropriate for all game objects" [P4]
54. "This can provide for a consistent challenge for the player, regardless of the client’s latency." [P4]
55. "potentially exactly counteracting the difficulty added by the latency" [P1]
56. "our compensation methods improve player performance and may improve QoE" [P2]
Limitations
57. "given the relatively small sample size (only 18 participants for the paired t-test)" [P32]
58. "only Fireball is analyzed here due to space constraints and since it accounted for 60% of all spells cast" [P27]
Future work
59. "Future work is also to build attribute scaling into a game engine (e.g., UE4) to scale select game object attributes automatically." [P34]
Conclusion closers
60. "Evaluation via two user studies shows attribute scaling latency compensation can keep player performance high despite network latency" [P34]
61. "with additional tuning work needed for QoE" [P34]
Abstract sentences
62. "Attribute scaling can make the game easier, potentially exactly counteracting the difficulty added by the latency." [P1]
63. "Cloud-based game streaming has the disadvantage of added latency from the thin client to the cloud-based server and back" [P1]
## 4. Figures and tables
Fig. 1 | Introduction (placed on page 1 before text of II) | two screenshot panels (a) Catalyst (b) Nova | game screenshots | sentence-like fragment with final period: "Screen shots of custom-built games used in our study." | "Figure 1a shows a screen shot." [P10] | sits on page 1, before its first textual reference (references come in II.A); subcaptions "(a) Catalyst – a first person, capture-the-flag shooter game." [P6]
Fig. 2 | II.A | three rendered character images with red wireframe hitbox at 1.0, 1.5 and 2.0 Scale | red ovals/capsules grow with scale | fragment with final period, game name then en-dash: "Catalyst – attribute scaling by adjusting hitbox size." | "The spatial attribute scaling method for Catalyst is shown in Figure 2." [P11] | appears just after first reference
Fig. 3 | II.A | timeline diagram, time left to right, spawn / animate / targetable window | window duration lengthens | fragment with final period: "Nova – attribute scaling by adjusting window duration." | "depicted in Figure 3, with time progressing left to right" [P13] | just after first reference
Fig. 4 | III.B | two-panel line plot with error bars: (a) Catalyst, (b) Nova; x added latency (milliseconds), y change in accuracy (percent); red circles = no compensation, green x = compensation; dotted zero line; 90% CI bars | caption is a 3-word noun phrase with final period: "Accuracy versus latency." | "Figure 4a depicts the accuracy of the fireball spell versus latency." and "Figure 4b shows the change in accuracy for Nova" | reading text sits in the column below the figure on page 3; reference and figure are adjacent. Axes labels use words in Title Case, no unit abbreviations ("milliseconds", "percent").
Table I | III.A | demographics table (means with SD in parentheses per game; Gamer score row) | rows are attributes, columns are games (not visible in extraction) | title-case noun phrase, no final period: "Participant demographics" (IEEE TABLE heading style) | "Table I summarizes, showing means with standard deviations in parentheses." [P26] | right after the sentence that cites it
Equations 1 and 2 | II.A | displayed formulas for hitbox factor s and window factor s (graphics, not extracted) | variables l (ms) and d (difficulty) | introduced by "From [18], for Catalyst, the hitbox scaling factor (s) is:" | text later says "(Eq. 1 for Catalyst, Eq. 2 for Nova)" [P19] | legend sentence begins with "where"
## 5. Numbers, units and statistics conventions
- Units: space between number and unit: "11 ms", "200 ms", "0.75s" (one unspaced), "1000 f/s", "1920x1080 @ 60 Hz". "ms" is the default in prose; "milliseconds" appears in "0 to 200 milliseconds of latency" [P28] and axis labels. Hyphenated durations: "3-minute rounds", "forty-five-second rounds"; "7 rounds", "17 forty-five-second rounds" (digits and spelled words mixed).
- Counts: digits for participant counts ("26 users", "27 participants", "18 participants"), not spelled out at sentence start except by rewording ("Catalyst had 26 users").
- Percentages: "10% higher", "3% higher", "about 15%", "60% of all spells cast"; relative change used for QoE ("about 10% higher") and for accuracy ("dropping about 15%").
- Descriptives: "(M=3.7, SD=1.2)", "(M=93.5, SD=9.9)"; no spaces around "=", no italics; plus-minus not used. Hardware variability uses sigma: "(σ 6.9 ms)" with no equals sign. Table I uses "means with standard deviations in parentheses".
- Test reporting: "t(98)=3.03, p=0.003"; "t(53)=-0.73, p=0.23"; "t(197)=1.87, p=0.03"; p written "p<0.001" and "p=0.003" (exact when above .001; leading zero kept). Hyphen-minus used as sign.
- Alpha: "(α 0.05)" with no equals sign. CI level: "90% confidence interval" (not 95).
- Effect sizes: none. Multiple comparison correction: none. Sidedness not stated (p=0.03 for t=1.87 with df=197 implies one-sided; unexplained).
- Significance wording: "statistically significant", "a significant difference", "a significant effect", "not a significant effect". Non-significant results followed by a caveat, not by "no effect".
- Decimal conventions: MOS reported to one decimal ("averaged 4.3", "about 2.8"); accuracy means to one decimal in the Nova paragraph, whole numbers in the Catalyst paragraph.
- Approximations with "about", "almost", "roughly" placed before numbers: "about 10% higher", "almost half".
- Anomalies a careful reader would flag: the two accuracy paragraphs begin with an identical sentence; Catalyst "M=13, SD=17 vs M=9, SD=11" with t(44)=8.01 is not comparable to the Nova scale (M=93.5); df of 98 vs 95 rounds mentioned in P27.
## 6. Notable absences (things this paper never does)
- No numbered research questions, no hypotheses, no contribution bullet list, no roadmap sentence.
- No Related Work section (prior work lives in 3 introduction paragraphs and the equation source note).
- No Discussion section and no Limitations section; the single caveat is inside the QoE paragraph.
- No effect sizes, no multiple-comparison correction, no normality checks, no ANOVA.
- No demographics in prose (age, gender are only in Table I); no stated session length, no compensation amount, no ethics statement.
- No separate definition sentence for MOS beyond the survey wording; QoE is called "QoE" and "quality of experience" interchangeably.
- No numbered subsection for Discussion/Threats; no acknowledgments in the extracted text.
- No first-person "I"; no rhetorical questions; no exclamation or colloquial asides.
- No spelled-out "Thirty-six participants" style headline N.
- No table of per-condition results; all condition numbers are in prose or in the figure.
## 7. The 12 most specific rules an imitator must follow
1. Title is a gerund phrase: "Compensating for {problem} in {system} using {technique}"; capitalize every main word.
2. Abstract has three sentences: harm, the technique with a "potentially" clause, then "We {verb} ... deploy ... and evaluate ..."; keep it near 90 words.
3. Open the introduction with "{Topic} differs from {X} in that ..." and cite clustered numbered references "[2], [3], [4]", each in its own bracket, never a range.
4. Introduce the paper with "This paper presents a step towards ..." followed by "We develop ... We deploy ... and use them in {N} user studies".
5. Define each game or system in 3-4 short present-tense sentences, a pointer "Figure 1a shows a screen shot." in the second or third sentence.
6. Use present tense for the system and tools ("Latency is computed using ..."); past tense for procedure and participants ("users played", "Participants were recruited").
7. Write conditions as lists with "or": "0, 100, or 200 ms of added latency" and say "Conditions were randomly shuffled."
8. Write units with a space ("11 ms", "60 Hz") and sigma as "(σ 2.3 ms)"; write descriptives as "(M=3.7, SD=1.2)" with no spaces.
9. Report a test as "there was a significant difference in {DV} for {A} (M=, SD=) and {B} (M=, SD=), t(df)=x, p=y" and precede it with "Overall,".
10. Read a figure in the order: axes ("The horizontal axis is ... and the vertical axis is ..."), colors ("The red data are ... and the green data are ..."), then "From the data, without ..., ...".
11. Handle a non-significant result with "However, given {caveat}, there was not a significant effect ..." and keep the caveat to one clause list.
12. End with one paragraph (no subsection) of 4 sentences: claim, "We incorporate/deploy ...", "Evaluation via ... shows ... with additional tuning work needed for QoE", and "Future work is also to ...".
