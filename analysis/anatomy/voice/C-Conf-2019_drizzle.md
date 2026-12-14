# Voice: Evaluating Streaming and Latency Compensation in a Cloud-based Game (C-Conf-2019_drizzle)
claypool_lab | 2019 | Proceedings of the 4th IARIA International Conference on Advances in Computation, Communications and Services (ACCSE)
## A. Section by section
### Abstract
- Moves in order:
  - context: growth in cloud and networks brings opportunity for cloud games, with client/server split described.
  - challenge: compared to traditional systems, latency and bitrate are hard.
  - goal: "This work uses Drizzle ... to evaluate: 1) ..., and 2) ...".
  - results: a 30-person user study and system experiments, one clause each.
- Sentence shapes: "The growth in cloud computing", "Compared to traditional game systems,", "This work uses Drizzle,", "A 30-person user study shows". Present tense, active, actor is "this work" or the study. Four sentences, one very long first sentence (about 55 words). Numbers: only "30-person" and "1) 2)".
- Templates:
  - The growth in {technology} brings the opportunity for {system} where {client/server split}.
  - Compared to {traditional systems}, {new systems} present challenges in {a} and {b}.
  - This work uses {system} to evaluate: 1) {A}, and 2) {B}.
  - A {N}-person user study shows {A} mitigates {effect}, and system experiments show {B} provides {gain}.
- Quotes: "This work uses Drizzle, a custom cloud-based game system, to evaluate" [P1]; "A 30-person user study shows time warp mitigates the effects of latency on player performance" [P1].
### Introduction
- Moves in order:
  - market context: growth and named companies.
  - definition: client versus server roles, advantages list.
  - two challenges, numbered with citations.
  - bitrate opportunity.
  - latency gap (limited evaluation, none in cloud games).
  - three numbered contributions.
  - results preview in three sentences.
  - one-sentence roadmap.
- Sentence shapes: "Although still an emerging", "Cloud-based games differ from traditional games in", "While promising, cloud-based games face", "Approaches to reduce bitrates can", "This work makes three contributions", "Results of a 30-person". Present tense, active; actors are "cloud-based games", "approaches", "this work". Long sentences (30-50 words) with em-dash asides and "e.g.," or "i.e.," parentheses; citations as [n].
- Templates:
  - {Systems} differ from {traditional systems} in that {clients} are {adj}, only {doing}.
  - While promising, {systems} face two major challenges when compared to {X}: 1) {a}; and 2) {b}.
  - However, there has been limited scientific evaluation of {X}.
  - This work makes three contributions to this area: 1) {a}; 2) {b}; and 3) {c}.
  - Results of a {N}-person user study show that {finding}, but with a cost in {Z}.
- Quotes: "Moreover, latency compensation techniques have not been studied with cloud-based game systems" [P6]; "The rest of this paper is organized as follows: Section II describes related work" [P9].
### Related Work
- Moves in order:
  - section scope sentence with subsection pointers.
  - architecture classification (framing).
  - one-paper-per-sentence summaries with "However, the authors did not ...".
  - lists of three or four papers.
  - closing gap sentence: "these papers do not compare ...".
  - own work positioned: "Our work applies ...".
- Sentence shapes: "Chen et al. [2] discuss", "Jarschel et al. [12] conducted", "Claypool and Finkel [13] present", "Bernier [15] describes", "While these papers are helpful". Present tense mostly ("discuss", "present", "analyze", "describes") with past for "conducted", "carried out", "evaluated". Cited author is the actor. Short to medium sentences (15-35 words), one citation per sentence.
- Templates:
  - {Author} et al. [n] discuss {topic}. However, the authors did not explicitly measure {Y}.
  - While more closely related to our work, these papers do not compare {X}.
  - {Author} [n] describes {methods}, but does not provide scientific evaluation of the techniques.
  - Our work applies {technique} to {setting} and evaluates it with {method}.
- Quotes: "While more closely related to our work, these papers do not compare cloud-based games" [P14]; "Our work applies a popular latency compensation technique, time warp, to a cloud-based game" [P17].
### Methodology and system
- Moves in order:
  - section scope.
  - three streaming approaches via Fig 1; tradeoffs via Fig 2.
  - time warp definition via Fig 3.
  - Drizzle engine, extension, server/client walk-through, modes.
  - game description (Cloud Saucer Shoot).
  - experiment setting, hardware, participants, procedure, practice, conditions, ratings, duration.
- Sentence shapes: "There are generally three approaches", "At the top left is", "Next down, is video streaming", "We extended Dragonfly to", "We created a Drizzle-compatible", "Users were told how to". Present tense for system, past tense passive or active for study ("was conducted", "ran", "were asked"). Actors: "the server", "the client", "users", "we". Sequence words: First, Next, Then, Immediately after. Dashes introduce glosses.
- Templates:
  - {X} is a {class} technique deployed at {place}, as depicted in Figure {N}.
  - At the top left is {a}, where {description}. Next down, is {b}, where {description}.
  - We extended {engine} to support {feature} - specifically {detail}.
  - Users were told how to play {game} and then played through a {t} version for practice.
  - After each of the {n} sessions, users were asked to rate {a} and {b} from 0 (low) to 5 (high).
- Quotes: "Participants were volunteers solicited among graduate students in the game development program." [P29]; "Results were not recorded for the practice session." [P30].
### Results or analysis
- Moves in order:
  - roadmap sentence of subsections.
  - demographics with counts and percentages.
  - figure introduced, axes explained, "From the graph" readings, trend and numeric difference.
  - table compared to commercial benchmarks.
  - explanation of cause (scene complexity), CPU breakdown list, threshold finding, implication.
- Sentence shapes: "Thirty users participated in", "Figures 5 and 6 depict", "From the graphs, the responsiveness", "From the table, traditional network games", "Once the CPU load exceeds". Present tense; actors are the figures or system ("Time warp and streaming have"). Medium sentences, few numbers, rounded.
- Templates:
  - Figure {N} depicts {DV} versus {IV}. The x-axis is {a} and the y-axis is {b}.
  - From the graph, {X} is about the same with and without {Y}, evidenced by {visual cue}.
  - Once {load} exceeds {value} (at about {n} {objects}), {consequence}.
  - From the table, {X} have the lowest {Y} since {reason}.
- Quotes: "From the graphs, the responsiveness of the game is about the same with and without time warp" [P37]; "From the graph, as expected, total CPU load increases with number of game objects." [P45].
### Discussion and limitations
- Absent as separate sections; interpretation is embedded in [P37] and [P45] ("This suggests the processing requirements ... are significantly higher"). No limitations section; limits only appear as future work.
### Conclusion and future work
- Moves in order:
  - restate context.
  - what the paper presents (the system).
  - "Addressing network bitrates, ..." results.
  - "Addressing latency, ..." results plus CPU.
  - three future work sentences.
- Sentence shapes: "The growth in games", "This paper presents Drizzle", "Addressing network bitrates, Drizzle is", "Results from our system experiments", "Future work might look to", "While Drizzle shows graphics streaming". Present tense; actors "this paper", "Drizzle", "results".
- Templates:
  - This paper presents {system}, a {adj} {description}.
  - Addressing {problem}, {system} is used to evaluate {X}.
  - Results from our {N}-participant user study show {A} can {verb} {B}.
  - Future work could also evaluate {X} rather than {Y}, as was done in this paper.
- Quotes: "Future work might look to optimize the processing of streaming as well as latency compensation." [P50]; "Addressing latency, Drizzle is used to evaluate a well-known (but not well-evaluated) latency compensation technique" [P49 start].
## B. Results reporting
- Figure intro: (1) name figure and what it plots, (2) define axes, (3) define each point and error bar, (4) "From the graph" reading, (5) trend or magnitude. Examples: "Figure 4 depicts user game performance, measured by game score, versus added latency" [captions]; "Each point is the mean score for all users at that latency, shown with standard error bars." [captions]. Repeat plots are cut short: "as for Figure 4" [P37].
- Statistics formats (all descriptive): "Sixty percent of the users played online games every day" [P36]; "about 20% of that of image streaming" [captions]; "from 0 (low) to 5 (high)" [P37]; "(at about 260 game objects)" [P45]; "5 kb/s to 124 kb/s [1]" [P20]; "(1 point)" [P37].
- Tense: present for what the graph shows, past for procedure. Person: no "we" in results. Hedges: "about", "around", "almost", "noticeable", "as expected". Before a number: the graph pointer; after: consequence, e.g., "Under these conditions, the player experience would degrade".
- Number load: values live mostly in figures and a table; prose carries 0-3 numbers per sentence. Most number-dense: "Once the CPU load exceeds 33 milliseconds (at about 260 game objects), the game engine can no longer keep up with the 30 Hz game loop rate." [P45]
## C. Characteristic words
1. "however" - "However, there has been limited scientific evaluation" [P6]
2. "moreover" - [P6]
3. "while" - "While promising, cloud-based games face" [P4]
4. "instead" - "instead of sending video" [P12]
5. "specifically" - "specifically, responsiveness and consistency" [P37]
6. "depict / depicted in" - "depicted in Figure 1" [P19]
7. "From the graph," - [P45]
8. "as expected" - [P45]
9. "i.e.," - "(i.e., visual glitches)" [P8]
10. "e.g.," - "(e.g., key presses and mouse actions)" [P3]
11. "heavyweight / lightweight" - "heavyweight game logic" [P3]
12. "significantly" - "significantly reduce network bitrates" [P8]
13. "about" - "about the same" [P37]
14. "users" - "users filled out an online demographics" [P29]
15. "traditional" - "traditional network games" [P38]
16. "compared to / versus" - "compared to video streaming" [P8]
17. "typically" - "typically took less than 15 minutes" [P34]
18. "generally" - "There are generally three approaches" [P19]
19. "widely used / well-known" - [P6, P49]
20. "Next, / Then," procedure steps - "Next, they were asked" [P29]
## D. Against the reference profiles
- Person noun | matches advisor | "users" throughout; "Thirty users participated" [P36]
- Headline N | matches neither (closer to advisor) | "30-person user study", "Thirty users participated in the study."
- Related work tense | matches advisor | "Chen et al. [2] discuss", "Sackl et al. [14] analyze"
- Own earlier work | no evidence
- Descriptives | matches neither | no M or SD; "standard error bars"
- Effect sizes | matches advisor | none; no tests at all
- Caption style | matches advisor | "Cloud-based game streaming tradeoffs." fragments; mostly period, so partial student match
- Definition before use | matches advisor | separate prose reading before figure caption
- Conclusion future work | matches advisor | "Future work could also evaluate"
- Roadmap | matches both | one semicolon-joined sentence [P9]
- Method sentence about the design | matches advisor | "Our user study was conducted in a windowless computer lab" [P27]
- Spaced units | matches student | "200 milliseconds", "30 Hz", "8 Mb/s"
- "ms" vs "milliseconds" | matches advisor | spelled out "milliseconds" nearly everywhere (one "ms" in none)
- Oxford comma | matches student | "image streaming, video streaming and graphics streaming" lacks it (advisor-like); mixed, about half
- Paragraph | rough match advisor | several one-sentence paragraphs ([P27], [P34], [P50])
- Subordinator-initial sentences | matches advisor | "While promising,", "Although still", "While these papers", "Once the CPU" (about 6 of 52)
- "since" | matches advisor | "since it reduces the workload" [P12], "since the heavyweight client" [P38]
## E. If a writer with the student's habits imitated this paper
1. They would report M and SD in parentheses; this paper gives no numbers, only plot readings ("about the same").
2. They would add Bonferroni and effect sizes; this paper uses descriptive plots only.
3. They would write "players" and "Thirty-one participants"; this paper uses "users".
4. They would put related work in past tense; this paper uses present ("discuss", "present").
5. They would use "ms"; this paper spells out "milliseconds".
6. They would define terms in the figure paragraph; this paper explains axes and points in a prose reading paragraph with "From the graph".
7. They would hedge with a limitations section; this paper has none and uses future work instead.
8. They would write results with "we found"; this paper uses neutral "From the graphs, ..." readings and zero "we" in results.
## F. Register and word choice
- Academic vocabulary:
  - "ameliorate" - "can ameliorate the effects of latency" [P8]
  - "mitigate" - "mitigates the effects of latency" [P1]
  - "owing to" - "owing to the only modest compression" [P20]
  - "leverage" - "can leverage innovations in image and video compression" [P5]
  - "whereupon" - "whereupon the client renders the images" [P19]
  - "a priori" - "have a priori knowledge" [P19]
  - "attained" - "bitrate reduction attained by the inter-encoding" [P20]
  - "commensurate" none; "considerable" - "considerable CPU cost" [P8]
  - "dominate" - "time warp and streaming dominate" [P49]
  - "accommodate" - "to accommodate the server-to-client latency" [P49]
  - "compensate" - "to compensate for this latency" [P21]
  - "evidenced by" - "evidenced by the overlapping red and blue trend lines" [P37]
  - "appreciably" - "does not decline appreciably" [captions]
  - "overall effectiveness" - [P6]
  - "no longer keep up" - [P45]
- Nominal style: "latency compensation"; "network bitrates"; "temporal redundancy"; "player performance"; "inconsistencies"; "processing requirements"; "client complexity"; "bitrate reduction".
- Plain spots: "The goal is to shoot as many saucers as possible before being destroyed." [P26]; "Playing through all game sessions typically took less than 15 minutes." [P34]; "Time warp and streaming have the highest processing load by far." [P45]
- Verbs: (a) authors: present, extended, created, use, evaluate, apply, conduct, ask, compare, analyze; (b) data: show, depict, increase, decline, suggest, provide, exceed, dominate, require, reduce. Typical: "Results ... show graphics streaming can significantly reduce network bitrates" [P8]; "We extended Dragonfly to support networking" [P23]; "Time warp and streaming have the highest processing load by far." [P45]; "user performance decreases with added latency" [captions].
- One-sentence fingerprint:
  1. "From the graph, as expected, total CPU load increases with number of game objects." [P45]
  2. "However, there has been limited scientific evaluation of their overall effectiveness" [P6]
  3. "This work makes three contributions to this area:" [P7]
  4. "We extended Dragonfly to support networking" [P23]
  5. "Results were not recorded for the practice session." [P30]
