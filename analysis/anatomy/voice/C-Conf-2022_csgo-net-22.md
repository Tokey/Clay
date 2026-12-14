# Voice: The Effects of Network Latency on Counter-strike: Global Offensive Players (C-Conf-2022_csgo-net-22)
claypool_lab | 2022 | Proceedings of the 14th International Conference on Quality of Multimedia Experience (QoMEX)
## A. Section by section
### Abstract
- Moves in order:
  - Context claim: FPS players seek low latency.
  - Preview claim: tiny latencies degrade accuracy, score and QoE, worse for some weapons.
  - Announce study with N and game.
  - Method: testbed, rounds, two weapons.
  - Findings: one sentence, one threshold, no effect numbers.
- Sentence shapes: five sentences; "Players of first-person shooter", "Even network latencies as small", "This paper presents results", "We setup a testbed", "Analysis of the results shows". Present tense for claims, past for what participants did ("participants played"). Actor is "this paper" once, "we" once. Parentheses expand acronyms and list measures. Only numbers are "10 milliseconds", "40+", "20+", "100 milliseconds".
- Templates:
  - Players of {genre} games, such as {game}, seek {X} in order to {play well and have fun}.
  - Even {small value} may {decrease A, B, and C}.
  - This paper presents results from {N+} person user study that measures {impact of X}.
  - Analysis of the results shows {threshold} degrade {A}, {B}, and {C}.
- Quotes: "seek low latencies in order to play well and have fun" [P1]; "Analysis of the results shows even network latencies under 100 milliseconds degrade player performance" [P1].
### Introduction
- Moves in order:
  - Popularity context: games, then FPS, then CS:GO with player counts.
  - Prior work claim, then "However" gap about weapon types and high latency ranges; own past work cited.
  - Hook: new providers deliver under 10 ms, benefit unknown.
  - Contribution: study with focus, screening, N, rounds per weapon.
  - Findings preview as inline "1) ... 2) ..." list with numbers per 100 ms.
  - Roadmap, one semicolon-joined sentence.
- Sentence shapes: "Computer games are one", "Prior work has shown", "However, most previous work", "Furthermore, most previous work", "This paper presents the results", "Analysis of the results shows". Present perfect for prior work, present for contribution; "our" ("our past work") and "we" sparse; two to four clauses per sentence, 20-35 words in P3; parenthetical "(e.g., ...)" often; numbers appear first in P4 and P5.
- Templates:
  - Prior work has shown {claim}. However, most previous work has not {gap}.
  - Our past work [N] posits that {hypothesis}.
  - This paper presents the results from a user study that measures {X}, with a focus on {Y}.
  - The rest of this paper is organized as follows: Section II describes {A}; Section III describes {B}.
- Quotes: "How much such ultra-low network latencies might benefit CS:GO players is not yet known." [P3]; "The latter translates to about an extra kill per minute" [P5].
### Related work
- Moves in order:
  - Subsection per theme (FPS games, other games, latency compensation).
  - Author-by-author sentences, one finding each.
  - Closing contrast paragraph ("While beneficial, these works...").
  - Compensation subsection: technique definitions, own prior work, then what this study uses.
- Sentence shapes: "Lee and Chang [3] analyze", "Quax et al. [4] show", "Hohlfeld et al. [11] find", "Our previous work [19] evaluates". Present tense throughout, active, cited authors are the subject, 15-30 words, no parentheses except "(e.g., ...)". Reporting verbs rotate: analyze, find, show, indicate, observe, assert, conclude, evaluate, suggest.
- Templates:
  - {Author} et al. [N] find {claim} for {game}.
  - {Author} et al. [N] {show/indicate} that {claim}.
  - While {beneficial/useful}, these works {typically studied X}, and do not {isolate Y}, as we do in our paper.
  - Our previous work [N] evaluates {X}, showing {result}.
- Quotes: "Fritsch et al. [12] observe players of the role-playing game Everquest 2 can tolerate hundreds of milliseconds of network latency." [P9]; "Schmidt et al. [15] assert that game genre itself" [P9].
### Methodology
- Moves in order:
  - One-sentence overview of the whole pipeline.
  - Testbed and baseline measures (Figure 1, Table I).
  - Bulleted procedure, one step per bullet, with pay and duration.
  - MOS item, latency implementation and conditions, logging rate.
  - Game mode, bots, weapons, map, compensation settings, each with its justification.
- Sentence shapes: "To evaluate the effects", "Potential participants were screened", "Additional latency was added", "To assess the effects", "To maximize combat time compared", "While CS:GO matches often". Mostly past tense passive for procedure and choices ("was chosen", "was set"), present for hardware ("The client has", "The mouse is"). Purpose clauses ("To ...") front-load the reason. Hardware sentences are short and spec-dense; parentheses give model details and rationale.
- Templates:
  - To {achieve goal}, {design choice} was used.
  - {Participants} were screened for {X} to reduce {Y}.
  - The added {X} were {list}, presented in shuffled order.
  - While {game} often includes {X}, the focus of this study is on {Y}.
- Quotes: "The bot difficulty level was set to 3 (hard) out of 4." [P25]; "Players were equipped with only one weapon at a time and had unlimited ammunition." [P26].
### Results (Analysis)
- Moves in order:
  - Roadmap sentence for the section.
  - Demographics with table pointer and typical-ness remarks.
  - Per measure: figure intro with axis definitions, regression fit with R2 and p, "As a take-away" with percent per 100 ms.
  - Short hedged mechanism sentence for movement.
  - QoE with scale definition, same pattern.
- Sentence shapes: "Figure 4 depicts weapon", "The circles are the means", "Table IV gives the linear", "Both linear regressions fit", "As a take-away, an", "Overall, network latency decreases". Present tense for figures and findings; past tense for participants ("participated"). Impersonal; "we" does not occur in the subsection text. Lengths 12-40 words; "Figure N depicts" sentences are the longest.
- Templates:
  - Figure N depicts {DV} on the y-axis versus {IV} on the x axis.
  - The axes and points are as in Figure N, but the data is {DV}.
  - The regression fits the mean values well for {A}, with an R2 of {x} and p = {y}.
  - As a take-away, an increase in {IV} by {k} degrades {A} by {x}%.
- Quotes: "The circles are the means for all users for that latency condition, bounded by 95% confidence intervals." [P32]; "Both regressions fit the means well" [P35].
### Discussion
- absent. Interpretation sits in the movement paragraph ("This, in turn, suggests ...") and in the conclusion.
### Limitations
- Moves in order:
  - Sample (sex, age).
  - Individual versus team play.
  - Setting customization.
  - Bots versus humans.
- Sentence shapes: "Only 5 of the participants", "More importantly, our results", "Our user study intentionally assess", "However, we did not allow", "However, the relative effects". Present and past mixed; first-person "our"; hedges "may", "presumably", "perhaps". Each paragraph states the limit, a "However" counterweight, and why it matters little. No numbers beyond the 5 and 5 per team.
- Templates:
  - Only {N} of the participants in our study were {group}. This is fairly representative of {pool}.
  - More importantly, our results may not represent {X}.
  - However, {relative effects} should be similar since {reason}.
  - {X} was not assessed.
- Quotes: "More importantly, our results may not represent the performance of female players in CS:GO." [P36]; "The impact of latency on CS:GO team efforts, perhaps even team strategies, was not assessed." [P37].
### Conclusion and future work
- Moves in order:
  - Importance restated with an a) players and b) developers list.
  - Restated study and design.
  - Restated findings with "As a take-away".
  - Future work: new weapons, new games, compensation.
- Sentence shapes: "Network latency has been shown", "This paper presents results", "Analysis of the results shows", "As a take-away, an", "Future work could explore". Present perfect then present; "we" appears once ("We setup a testbed"); numbers return (42, 11, 15%, 4.5).
- Templates:
  - Understanding {X} is important for: a) {players} to {A} and b) {developers} in order to {B}.
  - This paper presents results of a {N} person user study that evaluates {X}.
  - Future work could explore {X}, such as {A}, {B} or {C}.
  - In both cases, there is also merit in {Z}.
- Quotes: "Future work could explore the effects of latency on other weapon types common to FPS games" [P43]; "As a take-away, an additional 100 milliseconds of network latency reduces both score and accuracy by about 15%" [P42].
## B. Results reporting
- How a figure or table is brought in and read:
  - Step 1 name the figure and what the axes are; step 2 define marks (circles are means, bounded by CIs, dashed lines are regressions); step 3 point to the regression table; step 4 judge fit with R2 and p; step 5 "As a take-away" sentence with a percent per 100 ms.
  - Example 1: "Figure 4 depicts weapon accuracy on the y-axis (shots hit divided by shots fired) versus network latency on the x axis." [P32]
  - Example 2: "The axes and points are as in Figure 4, but the data is the score (2 × kills + assists) per minute instead of accuracy." [P33]
- Statistics and number formats, each once:
  - Regression fit: "with an R2 of 0.88 and p = 0.02" [P33]
  - Weak fit: "with R2 of 0.56 and p = 0.15" [P32]
  - Percent effect: "degrades AK-47 assault rifle score by 12%" [P33]
  - Slope per unit: "by 0.5 points on a 5-point scale for each 100 ms" [P35]
  - Mean from table: "The average age was 20" [P31]
  - Percent sample: "larger fraction of males (65%)" [P31]
  - Scale: "5 point scale (1-low to 5-high)" [P31]
  - Latency set: "0, 12.5, 25, 50 and 100 milliseconds" [P24]
  - Ratio effect: "about 1/3rd as much as for an assault rifle" [P5]
- Tense, person and hedging: present tense for figures and effects ("depicts", "degrades", "decreases"); past for who participated. No "we" in results. Hedge only for mechanisms ("likely because", "suggests"). Before a number: "As a take-away" or "with an R2 of"; after a number: a plain judgment ("fit ... well") or a small explanation. Weak statistics are called "moderately" but still summarized as "negligible".
- Number load: values live in prose, in Tables IV-VI and as figure points; typical results sentence carries 2-3 numbers; the fit sentences carry 4-6. Most number-dense prose sentence: "Both linear regressions fit the mean values well, with an R2 of 0.59 and p = 0.13 for the AK-47 and an R2 of 0.85 and p = 0.03 for the Nova." [P34]
## C. Characteristic words
1. "As a take-away," - "As a take-away, an increase in network latency by 100 milliseconds degrades ..." [P32]
2. "depicts" - "Figure 5 depicts player score versus latency." [P33]
3. "network latency" - repeated as the subject noun, rarely "delay" or "lag" (lag only in citations).
4. "degrade" - "latency degrades player QoE" [P35]
5. "However," - "However, most previous work has not teased out" [P3]
6. "While beneficial," - "While beneficial, these works typically studied higher latencies" [P8]
7. "typically/typical" - "typical of our university undergraduates" [P31]
8. "even" - "Even network latencies under 100 milliseconds matter" [P5]
9. "e.g.," - "(e.g., as high as 150 milliseconds or more)" [P3]
10. "such as" - "such as an assault rifle"/"such as a sniper rifle" [P43]
11. "likely" - "players move about 20% more, likely because" [P34]
12. "Overall," - "Overall, network latency decreases player avatar movements." [P34]
13. "setup" (as verb) - "We setup a testbed" [P1]
14. "significant/significantly" - "significantly impacted by network latency" [P42]
15. "In fact," - "In fact, new networking technology providers can deliver" [P3]
16. "Furthermore," - "Furthermore, most previous work studies higher-end" [P3]
17. "as in" - "The axes and points are as in Figure 4" [P33]
18. "the focus of" - "the focus of this study is on" [P25]
19. "in order to" - "in order to play well and have fun" [P1]
20. "common" - "common to FPS games"; "common for players at home" [P5, P11]
## D. Against the reference profiles
Mean sentence length | matches advisor | long multi-clause sentences in P3, P5, P40 (rough, about 22-25 words)
One-sentence paragraphs | matches neither | few; bullets P16-P23 are one-line steps (about 8 of 43)
"we" per 1k | matches advisor | "we setup", "as we do", "we did not allow" - only about 8 uses in about 3400 words
"our" per 1k | matches student | "our paper", "our study", "our past work" about 15 uses
Past-tense verb share | matches student | methodology is all past ("was added", "were screened")
Related work tense | matches advisor | "Lee and Chang [3] analyze", "Gutwin et al. [6] find"
Own earlier work | matches neither | "Our past work [2] posits", first-person "our" in present tense
Subordinator-initial sentences | matches advisor | "While beneficial", "While useful", "With time warp", "To maximize" - about 6 of 43
Transition-initial sentences | matches advisor | "However," about 7 times, "Furthermore", "Overall", "Similarly", "As such"
"since" per 1k | matches advisor | "since a player has", "since customizations", "since the AI-controlled" about 5 uses
"while" per 1k | matches advisor | sentence-initial "While ..." 5 times, none mid-sentence
Citation rate | matches advisor | dense in related work, about 25 cited authors
Spaced units / "ms" | matches advisor | "milliseconds" dominates; "ms" only in a few places
Decimals | matches advisor | few decimals in prose (12.5, 0.7, 0.5, 3.8)
Headline N | matches advisor | "Forty-two (42) students"
Person noun | matches neither | "players" and "participants" in comparable numbers; "users" in places
Descriptives | matches neither | "means with standard deviations in parentheses" but values in tables
Effect sizes | matches advisor | none; percent change per 100 ms only
Caption style | matches student | "Accuracy (means with 95% confidence intervals)." fragment with final period
Definition before use | matches student | marks defined inside the figure paragraph
Conclusion future work | matches student | "Future work could explore ..."
Roadmap | matches advisor and student | "The rest of this paper is organized as follows: ... ; Section III ..."
Method sentence about the design | matches advisor | "This paper presents the results from a user study that measures"
Nominalizations per 1k | matches advisor | "degradation", "compensation", "sensitivity", "perception"
Numbers per 100 words | matches advisor | most numbers sit in tables and figures, prose moderate
## E. If a writer with the student's habits imitated this paper
1. They would write "we designed and executed a user study"; this paper says "This paper presents results ... user study that measures".
2. They would cite related work in past tense ("found", "showed"); this paper uses present ("find", "show", "indicate").
3. They would use "ms" with spaced numbers throughout; this paper mostly writes "milliseconds" in prose.
4. They would report Bonferroni-corrected tests with dz; this paper gives only linear fits with R2 and p and never an effect size.
5. They would write "Thirty-one participants"; this paper writes "Forty-two (42) students".
6. They would define a term in a sentence before the figure paragraph; this paper defines marks inside the figure paragraph itself.
7. They would write a discussion section; this paper has none, and moves from results to a limitations section.
8. They would hedge broadly; this paper states results flatly ("latency degrades player QoE") and hedges only the mechanisms.
## F. Register and word choice
- Academic vocabulary:
  - "teased out" - "has not teased out the impact of latency"
  - "posits" - "Our past work [2] posits that"
  - "exacerbated" - "may be exacerbated for some weapons"
  - "pertain to" - "these works generally pertain to games"
  - "adept at" - "more adept at compensating for impaired conditions"
  - "tremendous" - "consistently has a tremendous online population"
  - "encompassed by" - "encompassed by accuracy, score and movement"
  - "cascading effects" - "cascading effects on the game outcome"
  - "remuneration" - "They received $15 remuneration."
  - "sanitized" - "sanitized and reset the equipment"
  - "negligible" - "negligible impact on Nova shotgun accuracy"
  - "there is also merit in" - "there is also merit in additional study"
  - "appealing" - "which may be appealing to competitive gamers"
  - "presumably" - "These custom changes presumably improve"
  - "motivate" - "motivate engineering that might decrease network latency"
- Nominal style:
  - "significant and substantial degradation in performance"
  - "latency compensation techniques"
  - "the sensitivity to latency"
  - "the precision required to hit a target"
  - "customizations create a difference in test conditions"
  - "the perception of lag for the opponent"
  - "Understanding the effects of latency on a game"
  - "the statistical significance and R2 values"
- Plain spots:
  - "which means less dodging to avoid being shot and less re-positioning to make a shot" [P5]
  - "a single kill can create a huge advantage in a competitive game" [P5]
  - "a player has a harder time avoiding being shot" [P34]
- Verbs:
  - (a) What the study or authors do: present, setup, measure, assess, screen, recruit, gather, analyze, evaluate, use, chose. Typical: "We setup a testbed where participants played 20+ rounds of CS:GO" [P1]; "Potential participants were screened for CS:GO experience" [P16].
  - (b) What the data show: degrade, depict, show, decrease, fit, impact, reduce, translate, suggest, matter. Typical: "latency degrades player QoE by 0.5 points" [P35]; "the regression fits the mean values well" [P32]; "Figure 4 depicts weapon accuracy" [P32].
- One-sentence fingerprint:
  1. "As a take-away, latency degrades player QoE by 0.5 points on a 5-point scale for each 100 ms" [P35]
  2. "While beneficial, these works typically studied higher latencies than those in our paper" [P8]
  3. "Figure 5 depicts player score versus latency." [P33]
  4. "Only 5 of the participants in our study were female, and the rest were male." [P36]
  5. "Even network latencies under 100 milliseconds matter for player performance and player QoE." [P5]
