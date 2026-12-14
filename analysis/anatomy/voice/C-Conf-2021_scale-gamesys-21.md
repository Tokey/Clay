# Voice: Towards Usable Attribute Scaling for Latency Compensation in Cloud-based Games (C-Conf-2021_scale-gamesys-21)
claypool_lab | 2021 | Proceedings of the Game Systems Workshop (GameSys)
## A. Section by section
### Abstract
- Moves in order:
  - Context: cloud games have advantages but add latency.
  - Prior finding: latency decreases performance.
  - Solution: attribute scaling counteracts difficulty.
  - Study: user study on two games with two scaling methods.
  - Findings: accuracy falls with latency and difficulty, rises with scaling.
  - Model: "More importantly", a model outputs the scale factor for a target accuracy.
- Sentence shapes: "Cloud-based games have", "This added latency has", "New latency compensation techniques", "We conduct a user study", "Data from the study", "More importantly, we derive". Present tense, "we" once, six sentences, no numbers except "two".
- Templates:
  - {System} have advantages in {X} over {Y}, but have the disadvantage of {Z}.
  - We conduct a user study measuring {X} for {N} {things} – {a} and {b}.
  - More importantly, we derive a model from the data whereby {use}.
- Quotes: "This added latency has been shown to decrease player performance." [P1]; "More importantly, we derive a model from the data" [P1]
### Introduction
- Moves in order: define the system by contrast; state latency problem with citations; why old techniques fail; goal and flow concept; developer control; contribution; roadmap.
- Sentence shapes: "Cloud-based games differ from", "Unfortunately, such systems have", "Approaches to compensate for", "We seek to develop", "One promising technique is", "This paper presents some". Present tense for facts, "we" for goals, lists in parentheses with e.g. and i.e., em-dash asides, 25-40 word sentences.
- Templates:
  - {A} differ from {B} in that {property}.
  - Unfortunately, many of these established techniques cannot be applied to {X} since {reason}.
  - We seek to develop {X} that {goal}.
  - This paper presents some first steps towards {X}.
  - The rest of this paper is organized as follows: Section 2 briefly describes {X}; Section 3 details {Y}.
- Quotes: "One promising technique is attribute scaling." [P5]; "This can provide for a uniform game experience, the game experience envisioned by the game designer" [P6]
### Related work
- Moves in order: one-sentence overview of four topics; four run-in-heading paragraphs, each a string of one-sentence summaries of cited papers; synthesis sentence closing the first group.
- Sentence shapes: "Chen et al. [2] discuss", "Jarschel et al. [7] conducted", "Claypool and Finkel [5] present", "Sackl et al. [11] analyze", "Lee et al. [8] demonstrate". Mostly present tense (one "conducted"), cited author as subject, results given in parentheses "(in their case, ...)".
- Templates:
  - {Author} et al. [n] demonstrate that {X} is effective for {Y}.
  - {Author} [n] propose {X} and {Y} as parameters to {Z}.
  - These papers show {synthesis}.
  - {Author} show {X} (in their case, {detail}) with latency can {result}.
- Quotes: "Sabet et al. [10] show attribute scaling (game target sizes, spawn rates, and predictability) can improve player performance" [P13]; "These papers show latency impacts player performance and degrades player quality of experience." [P11]
### Methodology and system
- Moves in order: numbered four-step method; game descriptions with figure pointers and a worked "For example, if" scaling case; lab and hardware; latency measurement; latency injection; round and difficulty design; survey; procedure list; consent; practice; IRB; pilot; recruitment; participants; outlier rule.
- Sentence shapes: "Two custom-made games were", "Catalyst is a", "The test computer was", "The measurement method was repeated", "Prior to the start, each", "Study participants were solicited". Past tense, mostly passive; "our study" and "we" sparingly; short sentences with hardware numbers; numbered lists inline.
- Templates:
  - To assess how {X} affects {Y}, the following methodology was deployed: 1) ...; 2) ...
  - {Game} is a {genre} where players {action}.
  - For example, if {condition} with {n} ms of latency, the {X} can be scaled {larger} to {goal}.
  - {Item} was controlled by {parameter}.
  - To allow users to get familiar with the games, the first two rounds were practice.
- Quotes: "Difficulty was controlled by changing the speed of the opponent." [P27]; "In the actual game, the hitboxes are invisible." [P18]; "Data from all practice rounds was discarded." [P31]
### Results and analysis
- Moves in order: metric definitions as equations; reading of three boxplot figures; ANOVA; model justification; model per game with parameter reading; model limit; inversion to scale; designer workflow; concept figure walk-through.
- Sentence shapes: "From the graphs for both", "There is considerable variation", "We conducted a one-way", "There are significant effects", "For the range of", "From the equation, accuracy". Present tense for graph reading and equations, past ("conducted") for the test, "we" for actions, "the game designer would" for the workflow.
- Templates:
  - From the graphs for both games, based on the median and mean values {DV} generally {trend}.
  - We conducted a {test} for each parameter: {a}, {b} and {c}.
  - From the equation, {DV} decreases by {x}% for each {unit} of {IV}.
  - While {fuller model} could be applied, more data should be obtained prior.
  - The game designer would choose {X} based on the challenge they envision.
- Quotes: "There is considerable variation in accuracy at each latency value as evidenced by the height of the boxes" [P41]; "There are significant effects at the 푝< .05 level for all parameters for both games." [P42]
### Discussion
- absent (interpretation is folded into 4.3 and 4.4).
### Limitations
- absent as a section; one line: "While a more complex model could be applied, more data should be obtained prior" [P48].
### Conclusion and future work
- Moves in order: restate problem and technique; restate study and model; ongoing work; future work list; acknowledgments.
- Sentence shapes: "Cloud-based games face challenges", "We present results from", "Our ongoing work is", "Future work is to", "Models could developed for" (typo), "Other future work may". Present tense, "we", "may" and "should".
- Templates:
  - We present results from a user study that takes a step towards {X} by {Y}.
  - Our ongoing work is to {evaluate X}. We are deploying {Y} in {system}.
  - Future work is to see how well {X} work for {Y}.
  - Other future work may explore {X}, particularly in {condition}.
- Quotes: "Our ongoing work is to evaluate the use of the latency compensation methods in the full games." [P55]; "Multi-player games where each player may have a different latency may need particular attention." [P56]
## B. Results reporting
- Figure introduction steps: name the figure and what it depicts, define symbols or colors, say what is plotted, give a general trend ("generally"), note variation, close with a hedged takeaway. Examples: "Figure 5 depicts boxplot distributions for the accuracy scores versus latency." and "Figure 8 illustrates this functionality for Nova." (caption text). Methodology uses "The attribute scaling for Nova is depicted in Figure 3." [P20]
- Statistics formats:
  - Test naming: "a one-way, within-subjects ANOVA for each parameter" [P42]
  - Significance: "significant effects at the 푝< .05 level" [P42]
  - Model fit: "The 푅2 is 0.95." [P45]; "adjusted 푅2 of 0.99" [P14]
  - Percent effects: "accuracy decreases by 0.08% for each millisecond of latency" [P45]
  - Approximation: "dropping about 10% from latency 0 ms to latency 125 ms" [P41]
  - Rates: "7.5% for Nova and 2.4% for Catalyst" [P36]
  - Descriptives: "mean values are given with standard deviations in parentheses" [P35]
  - Counts: "Twenty-three (23) users" [P35]
- Tense, person, hedging: present tense for what the graphs and equations show ("accuracy generally decreases"); "We conducted" for the test; hedges "generally", "appears", "can", "considerable". Before a number: a pointer to the table or equation; after: a short interpretation ("This is to be expected, however").
- Number load: values live in tables, figures and equations; prose carries 1-3 numbers per sentence; very few result numbers in prose (only the 10% drop, model coefficients, Fig 8 scale values). Most number-dense: "At 50 ms of latency, the scale value is set to 1.36, at 100 ms scale is 1.71 and at 125 ms scale is 1.89."
## C. Characteristic words
1. "Unfortunately," | "Unfortunately, such systems have the significant disadvantage" [P3]
2. "thus" | "Thus, we fit a linear regression" [P43]
3. "however" mid-sentence | "This is to be expected, however" [P41]
4. "such as" / "e.g." | "(e.g., keyboard, mouse and controller actions)" [P2]
5. "i.e." | "(i.e., game images and sounds)" [P2]
6. "in order to" | "In order to test the effects of latencies above the baseline" [P25]
7. "players" and "users" interchangeably | "users were presented with" [P28]
8. "for example" | "For example, if the player misses 15% more often" [P18]
9. "generally" | "accuracy generally decreases with latency" [P41]
10. "appears" | "the degradation to player performance appears linear" [P43]
11. "can" | "the attribute scale factor can be set" [P50]
12. "while" (concessive) | "While a more complex model could be applied" [P48]
13. "promising" | "One promising technique is attribute scaling." [P5]
14. "just right" | "keep the challenge 'just right'" [P53]
15. "first steps" | "some first steps towards attribute scaling" [P8]
16. "(in their case, ...)" | "(in their case, the size of the game objects)" [P12]
17. "based on" | "based on each player's latency" [P5]
18. "Prior work has shown" | [P3]
19. "considerable" | "considerable variation in accuracy" [P41]
20. "envisioned by the game designer" | [P6]
## D. Against the reference profiles
- Mean sentence length | matches advisor | sentences of 25-40 words common in P2-P6; about 22-25 average (rough).
- Short sentences share | matches advisor | few short sentences outside methods; about 1 in 10 (rough).
- Paragraph | matches neither | methods paragraphs are 1-2 sentences, about 12 of 38 one-sentence paragraphs; related-work paragraphs 3-4 sentences.
- One-sentence paragraphs | matches advisor | P16, P21, P24, P26, P36 and others; about 25-30% (rough).
- we per 1k | matches advisor | "we" only about 12 times in ~3000 words; passive methods.
- our per 1k | matches advisor | "our study", "our system", "our user study" few.
- Past vs present tense | matches advisor | methods past passive; results and related work present.
- Related work tense | matches advisor | "Chen et al. [2] discuss", "Lee et al. [8] demonstrate".
- Own earlier work | matches advisor | "Claypool and Finkel [5] present", "Claypool et al. [4] confirm" in third person.
- Hedges per 1k | matches advisor | "appears", "generally", "may", "can" frequent.
- Subordinator-initial sentences | matches advisor | "While some cloud-based game systems", "While a more complex model", "While Equation 4 and Equation 3".
- Transition-initial sentences | matches advisor | "Thus,", "Unfortunately,", "However,", "More importantly,", "Specifically,".
- since per 1k | matches advisor | "since the client is 'thin,'" [P4].
- Oxford comma share | matches advisor | "latency, difficulty and scale" without comma.
- Spaced units | matches advisor | "100 ms", "50 milliseconds"; also "1000 f/s".
- ms vs milliseconds | matches advisor | both used; "milliseconds" in method prose.
- Headline N | matches advisor | "Twenty-three (23) users participated in the user study."
- Person noun | matches advisor | "users" dominant.
- Descriptives | matches advisor | no M/SD in prose.
- Effect sizes | matches advisor | none.
- Caption style | matches advisor | "Accuracy versus Latency" noun phrases, some with final period.
- Definition before use | matches advisor | metrics defined before the figures.
- Conclusion future work | matches advisor | "Our ongoing work is to ... Future work is to ..."
- Roadmap | matches advisor | one semicolon-joined sentence [P9].
- Method design sentence | matches student/advisor mix | "We develop two custom games ... and conduct a 23-person user study."
- Nominalizations | matches advisor | "latency compensation", "attribute scaling", "quality of experience".
## E. If a writer with the student's habits imitated this paper
1. Would write "Thirty-one"-style first-person study sentences with "we designed"; this paper uses passives ("was conducted in a dedicated, on-campus computer lab").
2. Would report M and SD and effect sizes with Bonferroni; this paper reports a test name and "significant at p < .05" with tables.
3. Would use past-tense related work ("found", "showed"); this paper uses present ("discuss", "demonstrate").
4. Would use "players"; this paper uses "users" and "players" mixed, mostly "users" in methods.
5. Would add Oxford commas; this paper omits them ("latency, difficulty and scale").
6. Would write fragment captions with periods and define terms inside figure paragraphs; this paper uses short noun-phrase captions and defines metrics beforehand with equations.
7. Would write a discussion and limitations section; this paper has none.
8. Would use many short sentences and "our"; this paper favors long, list-laden sentences and one-line paragraphs in methods.
## F. Register and word choice
- Academic vocabulary:
  - "relatively lightweight" [P2]
  - "heavyweight game logic" [P2]
  - "modest client hardware requirements" [P2]
  - "to compensate for network latency" [P4]
  - "envisioned by the game designer" [P6]
  - "attribute scaling" [P5]
  - "albeit without having done so dynamically" [P13]
  - "yield higher gamer scores" [P12]
  - "as evidenced by the height of the boxes" [P41]
  - "to accommodate for latency" [P43]
  - "in the presence of latency" [P49]
  - "establishing use" [P54]
  - "to mitigate the performance hit" [P53]
  - "regardless of their clients' latencies" [P6]
  - "prior to the start" [P30]
- Nominal style:
  - "round-trip latency from client to server" [P3]
  - "latency compensation mechanism" [P43]
  - "the degradation to player performance" [P43]
  - "prevention of software piracy" is phrased "easier software piracy prevention" [P2]
  - "frequency for gathering round-trip time measurements" [P56]
  - "game accessibility and game quality" [P3]
  - "a latency compensation mechanism" [P43]
  - "deployment in a game engine" [P56]
- Plain spots:
  - "In the actual game, the hitboxes are invisible." [P18]
  - "Upon completion of each user's study, we carefully sanitized the keyboard, mouse and earphones." [P32]
  - "Most were computer science or game development majors." [P35]
- Verbs:
  - Study/authors: develop, conduct, derive, fit, measure, present, scale, solicit, assess, deploy.
  - Data show: decrease, increase, drop, yield, degrade, confirm, depict, appear, vary, impact.
  - "We develop two custom games each with a different attribute scaling technique" [P8]
  - "Thus, we fit a linear regression to the means for each game condition" [P43]
  - "accuracy decreases by 0.08% for each millisecond of latency" [P45]
  - "Analysis of the results confirms decreasing player performance with increasing latency" [P8]
- One-sentence fingerprint:
  1. "Unfortunately, such systems have the significant disadvantage of round-trip latency from client to server for all game actions." [P3]
  2. "This paper presents some first steps towards attribute scaling for latency compensation in a game engine." [P8]
  3. "This is to be expected, however, as players' performances vary from game to game." [P41]
  4. "Until then, a linear model appears a reasonable fit." [P48]
  5. "Our ongoing work is to evaluate the use of the latency compensation methods in the full games." [P55]
