# Anatomy: A Taxonomy for Player Actions with Latency in Network Games (C-Conf-2015_expected-impact)
## 1. Study type and thinking process
- Study type: model + measurement study (simulation with an AI player) + system/implementation (custom game Saucer Hunt, priority queue). No human participants.
- Research questions / goals (inferred, none numbered): (1) extend the precision-deadline taxonomy with a third dimension, impact; (2) quantify how latency degrades actions along each dimension; (3) show that prioritizing actions by expected impact improves player performance. Contribution list is given in the conclusion [P59].
- Motivation chain:
  - Context: latency degrades player performance and uplink bitrate is limited, so actions queue at the client [P2-P3].
  - Problem: developers have "no practical techniques to prioritize player actions" [P5].
  - Gap: precision and deadline are "not quantified nor comparable with each other" [P5]; the taxonomy ignores effect on the game world [P16].
  - This paper: extend the taxonomy with impact [P6].
  - Approach: custom 2d game Saucer Hunt, AI player, exhaustive sweep (77 weapon combinations x 31 delays x 1000 games), then FIFO vs priority queue [P35, P46].
  - Findings: roughly linear degradation, exponential only slightly better; impact scales slope, speed changes slope, AoE changes base only [P6, P60].
  - Implications: a blueprint for other games; priority queue improves performance for damage, not for AoE or speed here [P8, P48-P51].
- Design decisions with stated justification:
  - Custom 2d game | full control of precision, deadline, impact | "Saucer Hunt is customizable so as to allow exploration of the space of precision, deadline & impact" [P30]
  - AI player | many experiments needed | "To enable running many Saucer Hunt experiments, an AI player was created to emulate a human player" [P32]
  - Headless, loop time 0 | speed | "compresses a 90 second game session with AI to less than one second" [P33]
  - Delay in game-loop steps of 33 ms | engine granularity | "configurable in increments of the game loop" [P31]
  - 99 ms gap, 66 ms latency | typical uplink about 10 packets/s | "This suggests a gap between sequential packets of about 100 milliseconds" [P45]
  - Linear prediction in the queue | simple and parsimonious | "a linear fit is easy to construct (two points make a line) and understand" [P57]
  - Report only subset of plots | space | "Due to space constraints, Sections 5.2-5.4 show only a small subset of the analysis" [P37]
- User study fields: none (no participants, no questionnaire, no compensation). Hardware not stated. IVs: delay 0-990 ms in 33 ms steps; weapon damage (1, 2, 4, 8, 16), speed (0.25-4), AoE (0-12); queue type (FIFO vs priority). DVs: expected impact (accuracy x damage), total points per 90 s game. Within-subject by design (same AI). 1000 games per config (section 5), 100 games per config (section 6).
- Analysis actually performed: linear regression and exponential fits of expected impact vs delay for all 77 configurations; correlation strengths summarized as percentages of weapons; three exemplar plots (damage, speed, AoE) each contrasting two weapons; mean points with 95% CIs for FIFO vs priority. Order: global fit summary, then damage, speed, AoE, then queue experiment in same order reversed to AoE, speed (summarized), damage (plotted).
- Claim scoping: hedged to the game tested: "For the game tested, a 2d arcade style shooting game" [P60]; generalization pushed to future work [P56, P61]; AI "does comparable, but a bit better, than most human players" [P32].

## 2. Section-by-section move map
### Abstract - purpose
[P1] Background-gap-solution-evidence: states known fact, "However" gap, bitrate motivation, "This paper presents", analysis, efficacy | template: {Known fact} is well documented. However, {gap} is an unmet challenge. This paper presents {contribution}.
### 1 Introduction - purpose
[P2] Context: how latency arises in client-server games, with cited percentage | template: {Systems} are affected by {problem} since {mechanism}. Studies have shown {effect size} [n].
[P3] Constraint: uplink limited, queued packets, Demonware footnote | template: {Resource} is often limited by {cause}. This means that {consequence}.
[P4] Own prior work: earlier taxonomy | template: In an attempt to explain {prior finding}, we proposed {earlier work} [n].
[P5] Gap: "Unfortunately for game developers" plus worked example with actions A and B | template: Unfortunately for {audience}, there are currently no {technique}. For example, if {scenario}...
[P6] This paper: extend taxonomy; findings in three clauses | template: In this paper, we extend {earlier work} with {new element}, called {name}, that {definition}.
[P7] Footnote URL (PDF artifact).
[P8] Blueprint and efficacy claim with scale (thousands of hours) | template: Detailed experiments with {scale} show the efficacy of our approach, with {result}.
[P9] Roadmap, one semicolon-joined sentence | template: The rest of this paper is organized as follows: Section 2 provides {x}; Section 3 introduces {y}; ...
### 2 Related Work - purpose
[P10] Traditional games: genres listed with cites, then "While such work..." limitation | template: {Topic} has been studied for {list} [n]. While such work has helped {x}, the results have generally not {gap}.
[P11] Cloud games, same gap | template: Recent efforts have focused on {topic}... Similar to earlier studies, the results have generally not {gap}.
[P12] Lower-level HCI studies; not applied to games | template: Lower level studies have examined {x}... While helpful to {y}, the results have not been applied to {z}.
[P13] Own previous work and its limit | template: Our previous work has {done x}, and has attempted to {y}. However, such work has not {gap}.
### 3 Taxonomy (extends precision-deadline taxonomy) - purpose
[P14] Definition of deadline and precision | template: {Term} is {definition}, and {term} is {definition}.
[P15] Figure 1 introduced, axis reading, general rule, two example actions | template: As first presented in [n], Figure N shows {x}. The x-axis is {a} and the y-axis is {b}.
[P16] Limitation of taxonomy by itself (units, no world effect) | template: While the taxonomy is {strength}, by itself the taxonomy is not sufficient for {goal}.
[P17] Worked example, Weapon A vs Weapon B | template: For example, consider {scenario}. However, suppose {twist}. In this case, {consequence}.
[P18] Proposal of impact with definition | template: Thus, we propose to extend {x} by a third dimension called {name}. {Name} is {definition}.
[P19] Setup for Figure 2 example.
[P20] Figure 2 introduced as hypothesized effect; axis definitions | template: The hypothesized effects of {x} is depicted in Figure N. The x axis is {a}. The y axis is {b}.
[P21-P26] Reading the figure line by line: line = weapon, equation, B1/B2 distances, slope, intercept, scaling | template: The {feature} indicates {meaning}. The steeper the slope, the more sensitive...
### 4 Saucer Hunt (game) - purpose
[P27-P28] Game design and engine, Figure 3 screenshot, footnotes | template: In order to test {x} in a controlled fashion, we designed and developed {game}, using {engine}.
[P29] Rules: one saucer, one bullet per weapon per saucer, 90 s game.
[P30] Mapping of taxonomy dimensions to game parameters | template: The {parameter} is the {dimension}.
[P31] Simulation of latency and gap in game-loop increments, worked example 4 x 33 = 132 ms.
[P32] AI player and pilot comparison with humans.
[P33] Headless mode, speed, statistics reported.
[P34] Link to code.
### 5 Experiments: expected impact - purpose
[P35] Design of sweep, counts, compute-equivalent years | template: All combinations of {x} (a total of N combinations) were tested. In all, over {N} hours were emulated.
### 5.1 Results
[P36] Definition of expected impact, regression summary with percentages, weakest case.
[P37] Space-constraint disclosure for the subsections.
### 5.2 Damage
[P38] Figure 4 read: axes, points, lines, ordering, scale factor, takeaway | template: Figure N depicts {y} versus {x} for two weapons that have the same {a} but differ in their {b}, {v1} and {v2}.
### 5.3 Speed
[P39] Same pattern; "axes, data points and trendlines are as for Figure 4".
### 5.4 Area of Effect
[P40] Same pattern plus "Moreover" slopes similar; "Thus" implication.
### 6 Player performance (prioritization) - purpose
[P41] Section opener describing what the section shows.
### 6.1 Predicting Expected Impact
[P42] Decision problem and goal.
[P43] Worked example through Figure 2 with WR/WB, choices A and B, FIFO contrast.
### 6.2 Experiments
[P44] Purpose sentence "We ran experiments to measure the efficacy of..."
[P45] Configuration, values, justification of gap and latency.
[P46] Two queue types a) and b).
[P47] Replication count and CIs.
[P48] AoE summarized, no benefit, reason.
[P49] Speed summarized, no benefit, reason, caveat for other games.
[P50] Figure 7 line description (caption leak).
[P51] Damage result with explanation from Figure 4.
[P52, P54] General rule: prioritize by slope (split by PDF footnote P53).
[P53] Footnote on CIs too small.
### 7 Discussion - purpose
[P55] Average vs context-specific impact, side scroller example.
[P56] Generalization not feasible; three-step method; future work.
[P57] Non-linearity; exponential; parsimony defense of linear fit.
### 8 Conclusion - purpose
[P58] Importance and gap restated.
[P59] "This paper takes a step towards..." contributions list 1) 2) 3).
[P60] Findings summary per dimension.
[P61] Generalization caveat and future work.

## 3. Signature phrasing (verbatim)
### section openers
- "Network games are affected by network latency since with most game architectures, a player’s action must be transmitted" [P2]
- "The rest of this paper is organized as follows: Section 2 provides related work;" [P9]
- "The effects of latency on traditional games has been studied for many game genres, including car racing [9]" [P10]
- "In order to test the efficacy of the proposed taxonomy in a controlled fashion, we designed and developed" [P27]
- "Experiments with Saucer Hunt were run for a single weapon over an exhaustive set of player actions." [P35]
- "We ran experiments to measure the efficacy of using knowledge of the precision, deadline & impact" [P44]
- "The expected impact as measured for Saucer Hunt in Section 6 is the average of many actions." [P55]
- "The study of the effects of latency on network and online games is increasingly important" [P58]
### paragraph openers
- "Unfortunately for game developers, there are currently no practical techniques to prioritize player actions" [P5]
- "Recent efforts have focused on latency and cloud-based games" [P11]
- "Lower level studies have examined the effects of latency on user interactivity" [P12]
- "For example, consider an arcade-style game where a player has two weapons" [P17]
- "There is only one saucer on the screen at a time." [P29]
- "In general, it is most important to prioritize player actions based on the slope" [P52]
### transitions
- "However, suppose the damage from a Weapon A bullet is far less than the damage from a Weapon B bomb." [P17]
- "Thus, we propose to extend the taxonomy of player actions by a third dimension called impact." [P18]
- "Moreover, the uplink must be shared by other in-game features" [P3]
- "Moreover, the slopes of both lines are nearly the same." [P40]
- "In other words, when the second weapon is fired, there is no queue" [P49]
- "In fact, the line for the damage 3 weapon is scaled 3 times" [P38]
### introducing figures/tables
- "As first presented in [4], Figure 1 shows a taxonomy of the different player interactions" [P15]
- "Figure 4 depicts the expected impact versus delay for two weapons that have the same speed (0.5)" [P38]
- "The axes, data points and trendlines are as for Figure 4." [P39]
- "From Figure 7, prioritizing player actions based on differences in weapon damage can have a significant impact" [P51]
- "Visually from Figure 2, the second option is considerably smaller than the first" [P43]
### reporting results and numbers
- "80% of the weapons have a linear correlation of -0.9 or stronger and 95% are -0.8 or stronger." [P36]
- "Each point is the average of 1000 experimental runs with the lines showing a linear regression fit" [P38]
- "In all, over 55,000 hours of gameplay were emulated, equivalent to more than 6 years" [P35]
- "The weakest correlations, around -0.6, are all for loose deadlines (speeds less than 1)" [P36]
- "The higher the weapon damage, the greater the sensitivity to delay." [P38]
### statistical reporting
- "Saucer Hunt was played 100 times, computing mean values of the total points with 95% confidence intervals." [P47]
- "The confidence intervals are so small for most points as to be indiscernible." [P53]
- "doing both linear regression and exponential fits of the data" [P36]
### describing the game/system
- "The player controls a space ship at the bottom of the" [P27]
- "A game lasts for 90 seconds, with the player trying to score as many points as possible in that time." [P29]
- "Network latency is simulated by delaying player actions to fire by a fixed amount of time." [P31]
### describing procedure/participants/hardware
- "For each weapon configuration at each delay, 1000 games were played." [P35]
- "The player was AI controlled, the game run in “headless” mode and the game loop time set to 0" [P35]
- "Thus, a minimum gap of 99 milliseconds (the equivalent 3 game loops) is used between packets" [P45]
### citing prior work
- "Studies have shown network latencies can decrease player performance by up to 25% for every 100 milliseconds" [P2]
- "Our previous work has isolated player actions within games, exploring the effects of latency for specific actions" [P13]
- "As suggested by [4] and data on Saucer Hunt with high speed weapons" [P57]
### hedging/limiting
- "Pilot studies suggest the AI does comparable, but a bit better, than most human players." [P32]
- "In such cases, an exponential curve likely fits better." [P57]
- "the results generally not analyzed the effects of latency on specific actions" [P10]
### limitations
- "Exhaustively measuring the impact of delay on all player actions is not feasible for most games." [P56]
- "The relationship between player actions and latency is not linear in all cases." [P57]
### future work
- "While doing so is left as future work, the results from Saucer Hunt suggest a possible method" [P56]
- "Application to another game is left as future work, particularly games with different kinds of actions" [P61]
### conclusion closers
- "This paper takes a step towards better understanding and quantifying the effects of latency on player actions." [P59]
- "prioritizing player actions using the taxonomy of precision, deadline & impact can show significant improvements to player performance." [P60]
### abstract sentences
- "The degradation of player performance in network games with latency is well documented." [P1]
- "quantifying the effects of latency on player individual actions is an unmet challenge." [P1]
- "This paper presents a taxonomy for player actions with latency in network games" [P1]

## 4. Figures and tables
Fig 1 | Section 3 | conceptual 2-axis plane (deadline x, precision y) with labeled action types | action names positioned; genre regions labeled | title-case noun phrase, no final period: "Taxonomy of Player Actions along the Precision and Deadline Axes" | "As first presented in [4], Figure 1 shows a taxonomy" [P15] | placed right after first reference
Fig 2 | Section 3 | hypothetical line chart, delay x, expected impact y, two dashed lines (red small dashes, blue large dashes), points B1, B2, R1, R2 | "Expected Impact Due to Delay" | "The hypothesized effects of delay on player actions in such a game is depicted in Figure 2." [P20] | after first reference; reused in 6.1 [P43]
Fig 3 | Section 4 | screenshot | "Saucer Hunt Screenshot" | "Figure 3 depicts a screenshot of Saucer Hunt." [P27] | after reference
Fig 4 | 5.2 | scatter with linear fit lines, delay (ms) x, expected impact (accuracy x damage) y, two weapons | "Expected Impact versus Damage" | "Figure 4 depicts the expected impact versus delay for two weapons" [P38] | near reference
Fig 5 | 5.3 | same encoding, speed contrast | "Expected Impact versus Speed" | "Figure 5 depicts the expected impact versus delay for two weapons that have the same area of effect (7)" [P39] | near reference
Fig 6 | 5.4 | same encoding, AoE contrast | "Expected Impact versus Area of Effect" | "Figure 6 depicts the expected impact versus delay" [P40]; re-cited in [P48] "As seen from Figure 6" | near reference
Fig 7 | 6.2 | points with 95% CI error bars, damage of second weapon x, total points y, FIFO blue '*' vs priority green 'x' | "Player Performance" (fragment, no period); its description paragraph leaked into captions as a long sentence-style note ending with footnote 4 | "From Figure 7, prioritizing player actions based on differences in weapon damage can have a significant impact" [P51] | caption-like description [P50] appears after first mention region
No tables in the paper.

## 5. Numbers, units and statistics conventions
- Units spelled out, never abbreviated: "100 milliseconds", "99 milliseconds", "90 seconds"; "uplink is about 10 packets/second" is the only slash unit [P45].
- Percent as symbol: "25%", "80%", "95%". Correlations as plain signed decimals: "-0.9 or stronger", "around -0.6" [P36].
- Large counts with comma: "55,000 hours"; small counts as numerals, e.g. "1000 games" (no comma) [P35].
- Game parameters in italic-free plain numerals: "damage 1, speeds 0.25, 0.5, 0.75, 1, 2, 3 and 4" [P35].
- Mean with CI: "computing mean values of the total points with 95% confidence intervals" [P47]; no SD, no t or F tests, no p values, no effect sizes.
- Regression described by shape and correlation only; equation generic "(e.g., y = ax + b)" [P22]; "y = 5×(ax+b)" [P26].
- Significance wording: "can have a significant impact" [P51] used non-statistically; "does not have much benefit" [P48].
- Approximations: "approximately linearly", "only slightly better", "nearly the same" [P6, P40].
- Counts in headline: "77 combinations", "thousands of hours" [P8, P35].

## 6. Notable absences (things this paper never does)
- No human participants, recruitment, compensation, questionnaire, or ethics statement.
- No p-values, t-tests, ANOVA, effect sizes, SDs, or R-squared figures.
- No tables; no numbered research questions or hypotheses.
- No limitations section; limits are folded into Discussion and Conclusion.
- No acknowledgments or reference to threats to validity in formal terms.
- No first-person "I"; no contractions; no rhetorical questions.
- No separate "Methodology" heading; the game section and experiment sections serve as methods.
- No results table of regression coefficients; no per-weapon numbers beyond the summarized percentages.
- No related-work comparison table; no explicit "novelty" claim phrase like "to our knowledge".
- No exclamation or intensifier-heavy language ("very", "extremely"); "considerably" and "tremendous" are the strongest [P43, P55].

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a well-documented fact, then "However," a gap, then "This paper presents ..." in present tense.
2. Write the roadmap as one semicolon-joined sentence beginning "The rest of this paper is organized as follows:".
3. Introduce the gap with "Unfortunately for ..." plus a worked A/B numeric example in the introduction.
4. Use "While [prior strength], the results have generally not [gap]" at the end of each related-work paragraph.
5. Refer to own earlier work as "Our previous work has ..." or "we proposed ... [4]", present perfect or simple past.
6. Define each new term in a short sentence "X is the Y that ..." immediately before using it, then walk the figure axis by axis ("The x axis is ...").
7. Use "For example, consider ..." followed by "However, suppose ..." and "In this case, ..." for worked scenarios.
8. Introduce each results figure with "Figure N depicts the {y} versus {x} for two ... that have the same ... but differ in their ..."; for repeats say "The axes, data points and trendlines are as for Figure 4."
9. Spell out units ("milliseconds", "seconds"), write percentages with %, and report only means with 95% confidence intervals; give no p-values.
10. Disclose omissions plainly: "Due to space constraints, ...".
11. Describe the game and experiments in passive past tense ("was played 100 times", "were tested") and the taxonomy in present tense.
12. Close with "This paper takes a step towards ...", a numbered contribution list 1) 2) 3), a findings paragraph, and generalization "is left as future work".
