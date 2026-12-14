# Voice: On Models for Game Input with Delay - Moving Target Selection with a Mouse (C-Conf-2016_delay-action-ism)
claypool_first | 2016 | Proceedings of the IEEE International Symposium on Multimedia (ISM)
## A. Section by section
### Abstract
- Moves in order: context: delays add time between input and rendering. Gap 1: top-down studies do not generalize. Gap 2: bottom-up studies not yet applied to games. Contribution: custom game. Finding: exponential time, plus model.
- Sentence shapes: 5 sentences, all present tense. Opens "Networks and local systems add", "Top-down studies using games", "Bottom-up studies isolating user input", "Our work builds a", "Analysis of data from". Actors are "our work" and "analysis". No numbers at all, no parentheses.
- Templates: "{Systems} add {problem}, increasing {consequence}."; "{Approach A} have helped understand {X}, but often do not generalize."; "Our work builds a {artifact} for studying {X}."; "Analysis of data from {study} shows {finding}, and provides for {model}."
- Quotes: "Our work builds a custom game for studying delay and the fundamental user input of selecting a moving target with a mouse." [P1]; "Top-down studies using games have helped understand the impact of delays" [P1]
### Introduction
- Moves in order: P2 stakes: real-time games need timely actions, with a concrete shooter example. P3 existing compensation methods, then "understanding ... is needed". P4 two approaches (Figure 1), top-down with cites. P5 bottom-up approach and its promise. P6 prior input studies lack game actions and delay ranges, ideal Fitts-like model, "Our work takes a step". P7 what we did (game, study, findings). P8 model contribution. P9 roadmap.
- Sentence shapes: present tense throughout; plain active. Opens "Real-time games require players", "While there are established", "Broadly, there two", "An alternate approach is", "While foundational studies of", "Lastly, we derive". "We" appears only in P7-P8; the rest is topic-subject. Sentences 25-45 words with e.g. parentheses for examples; bracketed numeric cites [2]–[7].
- Templates: "While {prior work} {has shown X}, such studies have not {focused on Y} nor {Z}."; "Ideally, {users} would have a model as {adj} as {classic law} but accurate for {X}."; "We design and implement a {artifact} that isolates {action} and controls {variables}."; "Our work takes a step towards providing {X}."; "Section {N} describes {X}; Section {M} analyzes {Y}."
- Quotes: "Our work takes a step towards providing such a model." [P6]; "The rest of this paper is organized as follows:" [P9]; "Even delays as small as milliseconds can hamper the interplay between players’ actions and intended results." [P2]
### Related work
- Moves in order: P10 one-line section purpose. Subsections A-D chain a lineage: Fitts' Law with equations, two dimensions, moving targets (Jagacinski, Hoffmann, Hajri), transmission delay (Hoffman, Brady). Each paragraph: who extended what, equation, "Note," observation on its implication.
- Sentence shapes: cited author as subject plus present or past mix: "Jagacinski et al. [18] extended", "Hoffmann [19] refined", "Brady [13] experimented", "Hoffman’s experiments ... shows". Opens "Paul Fitts pioneered early", "Fitts’ Law also only", "Since many modern uses", "Suitable for this environment,". Equations introduced by colon, then "where {symbol} is ...". Footnote markers inline.
- Templates: "{Author} [N] refined {model} with: {equation} where {symbols} are {meaning}."; "Note, {model} suggests {outcome} increases {linearly} with {variable}."; "The above models have assumed {condition}."; "{Author} showed {new model} fit the data, but lost {simplicity}."
- Quotes: "Note, Jagacinski’s model suggests target selection time increases linearly with target speed." [P20]; "Hoffman’s experiments found the delay inflection point around 700 milliseconds." [P29]
### Methodology (Game, User Study)
- Moves in order: P31 numbered three-step plan with section pointers. Game: what it is, action chosen and why generic, tech stack, round structure, delay and speed sets, rating, rests. Study: setting, hardware, recruiting, procedure (first, next, then), 165 rounds, base delay measurement with camera and LED, 100 ms added.
- Sentence shapes: "we" in plan and design ("We designed and developed a custom game"), then game as subject in present ("Puck Hunt is written in C++"), study sections past passive ("Our user study was conducted"). Opens "To model user input and", "Each round, the target", "Exactly once for each", "First, users heard a", "Next, users were asked", "Note, the delays in". Hardware specs listed in dense run-ons. Parenthetical examples (e.g., Call of Duty).
- Templates: "To {goal}, we: 1) {step} (Section X); 2) {step}; and 3) {step}."; "The set of delays is chosen so as to explore {range}, while allowing {extra}."; "Participants were volunteers solicited through {channel}, incentivized with {reward}."; "Since {fact} has been shown to be significant [N], we measured {X} using {method}."
- Quotes: "In total, users played 165 recorded rounds each, which took about 15 minutes including answering questions and pausing." [P41]; "Hence, 100 milliseconds is added to all delay analysis." [P44]
### Results / Analysis (Sections IV A-E)
- Moves in order: P45 participants (headline N, age, gender, self-rating). A: "We first assess" selection time, figure read, skill grouping. B: model motivation, equation, regression fit, significance. C: clicks and comparison to UT 2003. D: comparison with genres, perspective definitions, normalization. E: QoE, deferred to the caption.
- Sentence shapes: present tense for data ("there is an increase"), past for participants. "We" rare; figures and trends act ("This increase appears mostly linear"). Opens "Thirty-two users participated in", "We first assess the", "Overall, there is an", "Thus, we propose modeling", "Fitting a regression model", "All terms are significant". Hedges: "appears", "perhaps exponential", "likely", "somewhat".
- Templates: "{Figure} depicts {Y} versus {X}, analyzed by {factor}."; "Overall, there is an increase in {Y} as {X} increases."; "{Variable} impacts {Y} for all {groups}, but is most pronounced for {group}."; "Fitting a regression model to {data} yields an adjusted R2 of {v}."; "Thus, we propose modeling {Y} with {terms}, as well as an interaction term."
- Quotes: "We first assess the time it takes for the player to select a moving target with a mouse in the presence of delay." [P46]; "All terms are significant at p < 0.001, except the main effect of speed (p < 0.2)." [P56]
### Discussion
- Moves in order: P66 compare linear versus exponential with Hoffman, explain difference by range. P67 reconcile Jagacinski and Hoffman ("they may both be right"). P68 Brady confirmed. P69 scope of model, unified model suggested. P70-71 skill matters. P72 relevance to cloud and network games.
- Sentence shapes: cited author in present tense ("Hoffman [12] suggests"), then "Our results confirm". Opens "Hoffman [12] suggests target", "However, our observed curvature", "Based on Figure 5,", "Thus, low delay systems", "Our final model as", "An additional concern of". Modal hedges: "may", "likely", "would better".
- Templates: "{Author} suggests {X}. However, our {data} more likely corresponds to {Y}."; "The difference may be because {explanation}."; "Our results confirm {Author}’s, showing {relation} (correlation {r})."; "Our final model likely holds primarily for {tested conditions}, since {reason}."
- Quotes: "Based on Figure 5, they may both be right." [P67]; "Thus, for many practical delay ranges, the effects of skill may dominate the effects of delay." [P71]
### Limitations
- Moves in order: no limitations section; limits sit inside the discussion as P69 (target size, resolution, distance) and P70 (skill). Hedged with "likely holds primarily".
- Sentence shapes: long single sentences with "since" clause. Present tense, passive "is known to be affected".
- Templates: "Our model likely holds primarily for {tested value}, since {factor} is known to affect {Y}."; "An additional concern of any unified model is {factor}."
- Quotes: "Our final model as presented (Equation 9) likely holds primarily for the size of the target tested" [P69]
### Conclusion and future work
- Moves in order: P73 why delay understanding matters, gaps in prior work. P74 "Our work provides a step", what was done, counts (over 30 users, over 5000 observations). P75 findings restated. P76 future work in four sentences (inflection point, skill, other models, other inputs).
- Sentence shapes: present tense, "we present", "Analysis of the results shows". Opens "Understanding the effects of", "Our work provides a", "Analysis of the results", "Subjective opinions show users", "Since user skill significantly". Future work hedged with "could", "may look to".
- Templates: "Our work provides a step towards understanding {X}."; "We present results of a user study with {artifact} wherein {players} {did Y}."; "Future work could explore {X} for {other applications}."; "Since {factor} significantly impacts {Y}, future work may look to first quantify it."
- Quotes: "Subjective opinions show users are sensitive to even modest delays." [P75]; "future work could explore this inflection point for other applications." [P76]
## B. Results reporting
- Figure bridge: caption-text pattern: "Figure N depicts {Y} versus {X}, analyzed by {factor}." then axes, line count, point definition, then trend reading. Examples: "Figure 4 depicts selection time versus delay, analyzed by target speed." (caption text); "As seen in alternate form in Figure 5, for delays of 200 milliseconds and under, the lines are flat" [P47]. Steps: define axes, say what each point and line is (with 95% CI), "Overall" trend, then exceptions ("However, starting at delays of 225 milliseconds"), then extreme values as ratios.
- Stat formats used: "adjusted R2 of 0.97, F-stat 328 and p < 2.2 × 10−16" [P54]; "p < 0.001" and "(p < 0.2)" [P56]; "(correlation -0.88)" [P68]; ratios "5x longer", "3-fold increase", "10-fold increase"; "shown with a 95% confidence interval"; counts "(6 users with rating 1-2)" [P49]; mean/median "a mean and median of 21" [P45]; spaced units "100 milliseconds", "150 to 450 pixels/second"; "mean self-rating ... was 3.6". No M/SD, no effect sizes, no t-tests.
- Tense, person, hedging: present tense for trends, past for participants; "we" only to open a step ("We first assess"); hedges "appears", "perhaps exponential", "somewhat non-linear", "likely". Before a number: a trend sentence; after: a short interpretive "Thus" or "This points to ...".
- Number load: values live in figures and captions; prose carries about 1-3 numbers a sentence. Units spelled as "milliseconds" (almost never "ms"). Most number-dense: "Ages ranged from 18-26 years with a mean and median of 21." [P45]; also "Fitting a regression model to the standardized data8 yields an adjusted R2 of 0.97, F-stat 328 and p < 2.2 × 10−16." [P54]
## C. Characteristic words
1. "Overall," - "Overall, there is an increase" [P47]
2. "Note," - "Note, Jagacinski’s model suggests" [P20]
3. "Thus," - "Thus, we propose modeling" [P52]
4. "However," - "However, our observed curvature" [P66]
5. "While" - "While foundational studies of user input" [P6]
6. "e.g." in parentheses - "(e.g., target selection)" [P5]
7. "i.e." - "(i.e., −) or away from (i.e., +)" [P25]
8. "Hence," - "Hence, 100 milliseconds is added" [P44]
9. "likely" - "more likely an exponential distribution" [P51]
10. "may" / "may be because" - "The difference may be because" [P66]
11. "pronounced" - "most pronounced for the highest target speeds" [P47]
12. "fundamental" - "fundamental user input" [P1]
13. "Broadly," - "Broadly, there two different approaches" [P4]
14. "Ideally," - "Ideally, game designers and system developers would have a model" [P6]
15. "Lastly," - "Lastly, we derive an accurate analytic model" [P8]
16. "analytic model" - "lend themselves to analytic modeling" [P1]
17. "users" (person noun) - "Thirty-two users participated" [P45]
18. "suggests" - "Hoffmann’s model suggests" [P28]
19. "Since" - "Since many modern uses of Fitts’ Law" [P17]
20. "Suitable for" / "In order to" - "In order to compare the effects of delay across games" [P62]
## D. Against the reference profiles
- Mean sentence length | matches advisor | many 25-40 word sentences in intro and discussion
- "we" per 1k words | matches neither | "we" is sparse (about 20 uses in about 3,700 words), roughly 5 per 1k, with "our" about 10 uses
- Related work tense | matches advisor | "Hoffman’s experiments ... shows"; "Jagacinski et al. [18] extended" (mixed, present-leaning)
- Own earlier work | matches advisor | not self-cited in prose; cited as third person ("A previous study [7]")
- "since" per 1k | matches advisor | "Since many modern uses", "Since such base delays", "since target selection time" (about 5)
- "while" per 1k | matches advisor | "While there are established", "While foundational studies", "While Hoffman showed" (about 6)
- Subordinator-initial sentences | matches advisor | While/Since openers appear about 8 of 76 paragraphs
- Transition-initial sentences | matches advisor | "Thus," "However," "Hence," "Overall," "Lastly," frequent
- Spaced units | matches student | "100 milliseconds", "150 to 450 pixels/second", "4 GHz", "16 GB"
- "ms" vs "milliseconds" | matches advisor | "milliseconds" dominates; "ms" once ("200 ms") [P35]
- Headline N | matches neither | "Thirty-two users participated in the study." [P45]
- Person noun | matches advisor | "users" dominant, "players" in motivation
- Descriptives | matches neither | "a mean and median of 21", no SD
- Effect sizes | matches advisor | none; regression R2 and p only
- Caption style | matches student | fragment with final period: "Selection time versus delay, grouped by target speed." (Fig. 4)
- Definition before use | matches advisor | game perspective definitions in separate paragraphs P59-P61
- Conclusion future work | matches student | "future work could explore this inflection point"
- Roadmap | matches advisor | one sentence, semicolon-joined [P9]
- Method sentence about the design | matches advisor | "We design and implement a game that isolates ..." [P7]
- Oxford comma | matches advisor | "Delay, speed, and" avoided: "target speed (S) and width (W)" plus "5, 5 and 112" style, mostly no Oxford comma (e.g., "93, 99, 101, 101 and 112")
- Numbers per 100 words | matches student | dense numerals in methods and results, roughly 3-4 per 100
## E. If a writer with the student's habits imitated this paper
1. They would write "players" for the participants; this paper writes "users" in methods and results.
2. They would write "ms"; this paper spells out "milliseconds" nearly always.
3. They would report M and SD; this paper reports a mean, median and ranges only.
4. They would add effect sizes with corrections; this paper gives adjusted R2, F and p only.
5. They would write related work in past tense ("found", "showed"); this paper mixes present ("suggests", "refines") with past.
6. They would put the definition inside the figure paragraph; this paper defines perspectives in their own paragraphs (P59-P61).
7. They would use "we" and "our" heavily; this paper names the artifact or "this analysis" as subject and leaves "we" for key steps.
8. They would avoid long equation-led paragraphs and "Note," asides; this paper uses both and stacks "where {symbol}" definitions after each equation.
## F. Register and word choice
- Academic vocabulary:
  - "obfuscate" - "game engines may obfuscate important system details" [P4]
  - "pertain to" - "difficult to pertain to other games" [P4]
  - "pioneered" - "Paul Fitts pioneered early seminal work" [P11]
  - "seminal" - "early seminal work" [P11]
  - "triaged" - "we triaged users into low skill" [P49]
  - "confounding effect" - "one confounding effect to any model" [P48]
  - "attuned to" - "most closely attuned to the exact actions" [P64]
  - "mitigated" - "effects of delay are mitigated" [P64]
  - "commenced" - "Play commenced immediately" [P41]
  - "ascertain" - "subjective measures can ascertain the quality" [P65]
  - "poised" - "The mouse is poised over the QoE prompt" [caption]
  - "incentivized" - "incentivized with a raffle" [P38]
  - "inherent" - "delays inherent in the base computer system" [P42]
  - "dexterous" - "requires dexterous hand-eye coordination" [P48]
  - "hamper" - "can hamper the interplay" [P2]
  - "robust" - "as far reaching and robust as Fitts’ Law" [P6]
- Nominal style: "target selection time"; "the interplay between players’ actions and intended results"; "latency compensation algorithms"; "the interaction between delay and target speed"; "user input modeling"; "an analytic model based on delay"; "the quality of experience"; "the index of difficulty".
- Plain spots: "Note, although it is not immediately obvious, Hoffman’s model suggests" [P22]; "Based on Figure 5, they may both be right." [P67]; "In our case, all clicks above one per target are misses." [P57]
- Verbs: (a) authors do: design, implement, develop, deploy, derive, propose, assess, analyze, present, measure. (b) data show: show, increase, suggest, confirm, follow, correspond, impact, yield, fit, depict. Typical: "We design and implement a game" [P7]; "Analysis of the results shows" [P75]; "Fitting a regression model ... yields" [P54]; "Our results (Figure 10) confirm Brady’s" [P68].
- One-sentence fingerprint:
  1. "Our work takes a step towards providing such a model." [P6]
  2. "Based on Figure 5, they may both be right." [P67]
  3. "Delay impacts the selection time for all target speeds, but is most pronounced for the highest target speeds as seen by the diverging lines." [P47]
  4. "Thus, for many practical delay ranges, the effects of skill may dominate the effects of delay." [P71]
  5. "Ideally, game designers and system developers would have a model as far reaching and robust as Fitts’ Law [8]" [P6]
