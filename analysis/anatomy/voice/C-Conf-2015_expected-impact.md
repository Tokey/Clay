# Voice: A Taxonomy for Player Actions with Latency in Network Games (C-Conf-2015_expected-impact)
claypool_first | 2015 | NOSSDAV (ACM Workshop on Network and Operating Systems Support for Digital Audio and Video)
## A. Section by section
### Abstract
- Moves in order: known fact: states established result; gap: "However" unmet challenge; need: developers need tools; contribution: "This paper presents"; analysis: experiments with custom game; evidence: efficacy shown.
- Sentence shapes: "The degradation of player...", "However, quantifying the effects...", "Under constrained bitrate conditions...", "This paper presents a...", "Efficacy of the taxonomy in game...". Present tense, passive for analysis ("are analyzed"), 6 sentences, no numbers, one ampersand list "precision, deadline & impact".
- Templates:
  - {Known effect} is well documented.
  - However, {quantifying X} is an unmet challenge.
  - This paper presents {contribution}, where {terms} are defined by {dimensions}.
  - Efficacy of {approach} is illustrated by experiments that show {result}.
- Quotes: "The degradation of player performance in network games with latency is well documented." [P1]; "This paper presents a taxonomy for player actions with latency in network games" [P1]
### Introduction
- Moves in order: context with mechanism and cited number; constraint (uplink); own prior taxonomy; gap with numeric example; "In this paper, we extend"; findings preview; blueprint and scale; one-sentence roadmap.
- Sentence shapes: "Network games are affected by...", "Studies have shown network...", "Unfortunately for game developers, there...", "In this paper, we...", "For example, if a...", "The rest of this...". Present tense for facts, past for own prior work ("we proposed"); active "we"; long sentences with "since" and "because of"; numbers sparse (25%, 100 ms, 50 ms).
- Templates:
  - {System} is affected by {problem} since {mechanism}.
  - Unfortunately for {audience}, there are currently no {technique} to {goal}.
  - In this paper, we extend our {earlier work} with {element}, called {name}.
  - The rest of this paper is organized as follows: Section {n} provides {x}; Section {m} introduces {y}.
- Quotes: "Unfortunately for game developers, there are currently no practical techniques to prioritize player actions" [P5]; "In this paper, we extend our precision-deadline taxonomy with a third dimension, called impact" [P6]
### Related work
- Moves in order: traditional games and genre list with a limitation; cloud games, same limitation; lower-level HCI tasks, not applied to games; own previous work and its limit.
- Sentence shapes: "The effects of latency...", "Recent efforts have focused...", "Lower level studies have...", "Our previous work has...", "While such work has...", "Similar to earlier studies...". Present perfect and present, citations bracketed numerals, many "While X, results have not Y" pivots; short section, no per-paper detail.
- Templates:
  - {Topic} has been studied for {list}, including {a} [n], {b} [n].
  - While {work} has helped {benefit}, the results have generally not {gap}.
  - Our previous work has {done x}. However, such work has not {gap}.
- Quotes: "While such work has helped better understand the impact of latency on traditional games" [P10]; "However, such work has not generalized the effects of latency on player actions" [P13]
### Taxonomy and system (methodology)
- Moves in order: define terms; present earlier figure; state taxonomy limits; worked example with two weapons; propose new dimension; hypothetical figure walk-through; game description; mapping of dimensions to parameters; simulation of delay; AI player; headless speed; experiment sweep.
- Sentence shapes: "Deadline is the length...", "As first presented in...", "For example, consider...", "However, suppose the...", "Thus, we propose to...", "The x axis is...", "To determine the impact...". Present tense for taxonomy; passive past for experiments ("were tested", "was created"); "we designed and developed"; explicit worked arithmetic.
- Templates:
  - {Term} is {definition}, and {term} is {definition}.
  - For example, consider {scenario}. However, suppose {twist}. In this case, {consequence}.
  - The {feature} indicates {meaning}. The steeper the {x}, the more {y}.
  - {Parameter} determines {effect}, so is the {dimension}.
- Quotes: "Impact is the effect that the player action has on the game world." [P18]; "The steeper the slope, the more sensitive the weapon is to delay." [P24]; "we designed and developed a configurable computer game called Saucer Hunt" [P27]
### Results and analysis
- Moves in order: define expected impact; summarize regression with percentages; disclose subset; per exemplar figure: intro, axes, points, direction, comparison, reason, takeaway; second experiment: purpose, config, queue types, replication; summarize null cases; plot damage; general rule.
- Sentence shapes: "Figure 4 depicts the...", "Both weapons show a...", "The expected impact of...", "Due to space constraints...", "Thus, any added delay...", "From Figure 7, prioritizing...". Present tense for reading figures, past passive for procedure; explanation via "since"; short numeric content; "As expected".
- Templates:
  - Figure {n} depicts {y} versus {x} for two {units} that have the same {a} but differ in their {b}.
  - The {y} of the {A} is higher than that of the {B} since {reason}.
  - The higher the {x}, the greater the {y}.
  - {Figure} shows {pattern}. This is explainable from Figure {m} that shows {x}.
- Quotes: "Both weapons show a downward trend in expected impact with an increase in delay." [P38]; "80% of the weapons have a linear correlation of -0.9 or stronger and 95% are -0.8 or stronger." [P36]
### Discussion
- Moves in order: caveat on averaging; infeasibility and proposed 3-step method; non-linearity and defense of linear fit.
- Sentence shapes: "The expected impact as...", "Exhaustively measuring the impact...", "The relationship between player...", "In fact, as suggested...", "However, for many actions...". Present tense, modal "could", "can", parenthetical definition of parsimony.
- Templates:
  - {Quantity} is the average of many {items}; the impact of any one can be {extreme}.
  - {Task} is not feasible for most {things}. While doing so is left as future work, {results} suggest {method}.
  - Since {reason}, and {principle}, using {choice} has merits.
- Quotes: "the impact of any individual action can be tremendous ... or nothing at all" [P55]; "models should be parsimonious (explain the relationship with as few predictor variables as possible)" [P57]
### Limitations
- Absent as a section. Limits appear in Discussion [P55-P57] and Conclusion [P61]: "The approach used in this paper was applied to a specific game, but the results may generalize".
### Conclusion and future work
- Moves in order: importance and gap; "This paper takes a step"; numbered contributions; findings per dimension; generalization caveat and future work.
- Sentence shapes: "The study of the...", "This paper takes a...", "For the game tested, a...", "The steeper the slope...", "The approach used in...", "Application to another game...". Present tense; passive "is left as future work"; contribution list 1) 2) 3) in one sentence.
- Templates:
  - This paper takes a step towards {goal}. The contributions include: 1) {a}; 2) {b}; 3) {c}.
  - For the game tested, {result}.
  - {Extension} is left as future work, particularly {case}.
  - In addition, {extension} is also possible future work.
- Quotes: "This paper takes a step towards better understanding and quantifying the effects of latency on player actions." [P59]; "Application to another game is left as future work" [P61]
## B. Results reporting
- Figure introduction steps: (1) "Figure N depicts {y} versus {x} for two ..."; (2) state axes and points; (3) say what both show; (4) compare levels; (5) give reason with "since"; (6) one-line takeaway. Examples: "Figure 4 depicts the expected impact versus delay for two weapons that have the same speed (0.5)" [P38]; "From Figure 7, prioritizing player actions based on differences in weapon damage can have a significant impact" [P51]. Later figures: "The axes, data points and trendlines are as for Figure 4." [P39]
- Statistics formats, once each: "a linear correlation of -0.9 or stronger" [P36]; "around -0.6" [P36]; "95% confidence intervals" [P47]; "computing mean values of the total points" [P47]; "Each point is the average of 1000 experimental runs" [P38]; "(a total of 77 combinations)" [P35]; "over 55,000 hours of gameplay" [P35]; "up to 25% for every 100 milliseconds" [P2]. No p, t, F, SD, or effect sizes.
- Tense, person and hedging: figure readings in present; procedure in passive past; findings with "As expected", "In general", "likely", "may". Before a number: a definition or reason. After: a "Thus" or "In other words" interpretation. Almost no "we" in results; "our" appears in "our approach" and "our experiments".
- Number load: values live in figures; prose carries one or two numbers per sentence. Most number-dense prose sentence: "80% of the weapons have a linear correlation of -0.9 or stronger and 95% are -0.8 or stronger." [P36]
## C. Characteristic words
1. "Thus," - "Thus, we propose to extend the taxonomy" [P18]
2. "However," - "However, suppose the damage from a Weapon A bullet" [P17]
3. "Moreover," - "Moreover, the slopes of both lines are nearly the same." [P40]
4. "In fact," - "In fact, the line for the damage 3 weapon is scaled 3 times" [P38]
5. "In general," - "In general, it is most important to prioritize" [P52]
6. "For example, consider" - "For example, consider an arcade-style game" [P17]
7. "since" - "since a larger area of effect is likely to do more damage" [P40]
8. "While" (concessive) - "While the taxonomy is descriptive for most player actions" [P16]
9. "depicts" - "Figure 4 depicts the expected impact versus delay" [P38]
10. "the higher the..., the greater the..." - "The higher the weapon damage, the greater the sensitivity to delay." [P38]
11. "i.e.," / "e.g.," - "i.e., the expected impact decreases with an increase in delay" [P36]
12. "player actions" - "prioritize player actions" [P5]
13. "mitigate" - "mitigating the effects of delay on player performance" [P18]
14. "Due to space constraints" - [P37, P48]
15. "In order to" - "In order to minimize the impact of delay on player performance" [P42]
16. "so as to" - "so as to mitigate the effects of latency" [P58]
17. "in the absence of" - "In the absence of this information, the average expected impact can be used." [P55]
18. "generally" - "the results have generally not analyzed" [P10]
19. "left as future work" - [P56, P61]
20. "&" in lists - "precision, deadline & impact" [P1]
## D. Against the reference profiles
- Related work tense | matches advisor | "Recent efforts have focused on latency and cloud-based games" [P11] present perfect, not past "found"
- Own earlier work | matches advisor | "Our previous work has isolated player actions within games" [P13] and "we proposed a taxonomy" [P4] (first person here, not third)
- Citation rate | matches neither (low) | about 12 bracketed citations in about 3,300 words, roughly 3.6 per 1k
- Spaced units ("25 ms") | matches advisor | units written out: "100 milliseconds", "ms" never used in prose
- "milliseconds" over "ms" | matches advisor (long form) | "milliseconds" about 10 times, "ms" essentially 0
- Descriptives | matches advisor | no SD; only "95% confidence intervals" and means
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | "Expected Impact Due to Delay" noun phrase, no final period
- Definition before use | matches advisor | "Impact is the effect that the player action has on the game world." [P18] before the figure paragraph
- Conclusion future work | matches advisor | "is left as future work" and "also possible future work" [P61]
- Roadmap | matches advisor | one sentence, semicolons [P9]
- Method sentence about design | matches advisor | "we designed and developed a configurable computer game" [P27]
- Person noun | matches advisor | "player" and "player actions" throughout; no human participants, so users not tested
- "since" per 1k | matches advisor | about 9 uses in about 3,300 words, roughly 2.7 per 1k
- Oxford comma | matches student | "speeds 0.25, 0.5, 0.75, 1, 2, 3 and 4" [P35] mostly without; mixed, "car racing [9], role playing games [7], and first person shooters" [P10] has Oxford
- Hedges | matches advisor | "likely", "may", "generally", "suggests"
## E. If a writer with the student's habits imitated this paper
1. They would write "Thirty-one participants"; this paper has no participants and reports "1000 games were played".
2. They would use "ms" with a space; this paper spells out "milliseconds".
3. They would add Bonferroni and dz; this paper gives only 95% confidence intervals.
4. They would write fragment captions with a final period; this paper uses title-case noun phrases without a period.
5. They would put definitions inside figure paragraphs; this paper defines terms in standalone sentences first ("Impact is ...").
6. They would write related work in past tense ("found"); this paper uses present perfect and present ("Recent efforts have focused").
7. They would say "our" often; this paper says "our approach" rarely and leans on "the taxonomy", "the game", "Saucer Hunt".
8. They would write a "Future work could ..." closing; this paper uses "is left as future work" and "is also possible future work".
## F. Register and word choice
- Academic vocabulary:
  - "mitigate" - "mitigate the effects of latency on player performance" [P4]
  - "typify" - "results that best typify weapon precision" [P37]
  - "quantify" - "measure, analyze and quantify the effects" [P6]
  - "efficacy" - "test the efficacy of the proposed taxonomy" [P27]
  - "tremendous" - "can be tremendous ... or nothing at all" [P55]
  - "disastrous" - "may be disastrous" [P55]
  - "parsimonious" - "models should be parsimonious" [P57]
  - "authoritative server" - [P2]
  - "indiscernible" - "so small ... as to be indiscernible" [P53]
  - "exhaustive" - "an exhaustive set of player actions" [P35]
  - "readily" - "readily affected by latency" [P6]
  - "blueprint" - "a blueprint that other network games can follow" [P8]
  - "refined" - "more refined temporal processing" [P12]
  - "illustrated" - "Efficacy of the taxonomy ... is illustrated" [P1]
  - "explainable" - "This is explainable from Figure 4" [P51]
- Nominal style: "the degradation of player performance" [P1]; "the effects of latency on player actions" [P18]; "bitrate limitations" [P3]; "transmission prioritization" [P18]; "the precision required to complete the action" [P4]; "the responsiveness of the game" [P2]; "an increase in network latency means a decrease in the responsiveness" [P2]; "the sensitivity of the weapon to delay" [P24]
- Plain spots: "Hunt AoE), differentiating between them is not important – basically, player performance is the same" [P54]; "two points make a line" [P57]; "Based on the popular Nintendo game Duck Hunt." [P28]
- Verbs: (a) authors/study: extend, propose, present, depict, design, develop, run, measure, compute, summarize; (b) data: show, degrade, decrease, scale, depend, indicate, fit, improve, benefit, differ. Typical quotes: "Extensive experiments ... allows us to measure, analyze and quantify" [P6]; "Both weapons show a downward trend" [P38]; "Figure 4 depicts the expected impact" [P38]; "the line ... is scaled 3 times" [P38].
- One-sentence fingerprint:
  1. "Unfortunately for game developers, there are currently no practical techniques to prioritize player actions and help determine packet order." [P5]
  2. "The higher the weapon damage, the greater the sensitivity to delay." [P38]
  3. "In an attempt to explain previous research that shows that not all player actions are equally sensitive to latency, we proposed a taxonomy" [P4]
  4. "Both weapons show a downward trend in expected impact with an increase in delay." [P40]
  5. "Exhaustively measuring the impact of delay on all player actions is not feasible for most games." [P56]
