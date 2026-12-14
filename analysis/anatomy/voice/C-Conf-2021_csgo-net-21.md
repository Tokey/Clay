# Voice: The Effects of Network Latency on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-net-21)
claypool_lab | 2021 | Proceedings of the 13th International Conference on Quality of Multimedia Experience (QoMEX)
## A. Section by section
### Abstract
- Moves in order: want: what the audience wants; gap: "not known"; study: N-person user study; findings: pronounced benefits; extra: latency compensation helps.
- Sentence shapes: "Esports gamers, and competitive gamers..." / "But how much small..." / "This paper presents results..." / "Analysis of the results shows..." / "Latency compensation – a software..."; present tense; "this paper" acts; dashes carry glosses; 5 sentences; one number (25-person).
- Templates:
  - {Group} want {X} to {goal} - in general, the {more X}, the {more Y}.
  - But how much {small change} {benefits} {group} is not known.
  - This paper presents results from a {N}-person user study that evaluates {IV} on {population}.
  - {Term} - {gloss} - significantly improves {DV} and {DV}.
- Quotes: "But how much small reductions in network latency benefit competitive players is not known." [P1]; "with subjective opinions on Quality of Experience (QoE) following suit" [P1]
### Introduction
- Moves in order: context stats; problem plus folk wisdom; prior work and gap; "this paper" study summary; headline results; roadmap.
- Sentence shapes: "Computer games are one..." / "Network latency between a..." / "However, despite the conventional..." / "There have been studies..." / "In general, there have..." / "This paper presents the..."; present tense; "this paper" and passive ("Users were screened"); 20-45 words; citations bracketed numerically, ranges like [7]-[11]; numbers in stats sentences.
- Templates:
  - {Topic} are one of the world's most popular {X}, with {stat} [n].
  - However, such studies often evaluate {limit} that are not typically seen by {group}.
  - In general, there have been few studies of {group} playing {condition}.
  - Analysis of the results shows {change} results in {effect}.
  - The rest of this paper is organized as follows: Section II {does}; Section III {does}.
- Quotes: "In general, there have been few studies of competitive gamers playing complete games over low-end (less than 150 milliseconds) network latency." [P4]; "The latter translates to about an extra kill per minute – significant since a single kill can create a huge advantage" [P6]
### Related Work
- Moves in order: game as research platform; latency and FPS (one cited sentence per study); other genres; contrast with this paper; latency compensation studies; contrast.
- Sentence shapes: "Frostling-Henningsson [18] finds..." / "Dick et al. [21] show..." / "Quax et al. [8] find..." / "While beneficial, these works..." / "Latency compensation techniques seek..."; present tense; cited author acts; short, one result per sentence; numbers as ms thresholds.
- Templates:
  - {Author} et al. [n] find {population} {finding} {threshold}.
  - For {topic}, {Author} [n] estimate {X} to be about {value}.
  - While {praise}, these works typically studied {limit} and do not {gap} as does our work.
  - {Author} et al. [n] show {technique} can improve {DV} by {x}.
- Quotes: "Hoßfeld et al. [6] show players of the casual game Minecraft are insensitive to network latencies of up to 1 second." [P8]; "they do not necessarily fit competitive player performance" [P9]
### Methodology
- Moves in order: overview list sentence; hardware and base latency; added latency with example; ping verification; game mode; weapon; map; latency compensation; scripts; IRB/COVID; proctor; tasks and rounds; survey; recruitment.
- Sentence shapes: "To investigate how network..." / "Our user study was..." / "In order to test..." / "Thus, the user always..." / "Players were equipped with..." / "Users then played additional..."; mixed present (system description) and past (procedure); "we" occasionally, mostly passive or "users"; long spec-laden sentences; parentheses for glosses and specs.
- Templates:
  - To investigate {question}, we {configured}, {added}, {recruited}, and {measured}.
  - {X} was done {n} times, yielding an average of {value}, with a standard deviation of {value}.
  - For example, {condition}: {worked numbers}.
  - We do not have results with {level} - such a condition is only for {context}.
  - Users were rewarded with {reward} upon completion of the study.
- Quotes: "Thus, the user always experiences 24.6 milliseconds of base system latency from the client computer" [P12]; "A user study proctor was available for questions and trouble-shooting during the experiment." [P20]
### Analysis (results)
- Moves in order: section roadmap; demographics table and boxplots; figure walk-through; regression; take-away; effect-size definition and table; compensation figures; QoE table and overall ANOVA.
- Sentence shapes: "Figure 5 depicts weapon..." / "The circles are the means..." / "The regression fits the mean..." / "As a take-away, a..." / "From the table, while..." / "All values are statistically..."; present tense for figures, past for sample; "the study"/figure acts; "we" only for methods ("We compare performance"); medium load, 1-3 numbers; parentheses for SD and units.
- Templates:
  - Figure {n} depicts {DV} versus {IV} on the x axis.
  - The circles are the means for all users, bounded by 95% confidence intervals.
  - The regression fits the mean values well, with an R2 of {x} and p = {p}.
  - As a take-away, a decrease in {IV} by {x} improves {DV} by {y}.
  - From the table, while only {condition} is significant, this is likely due to {reason}.
- Quotes: "For example, an accuracy of 15 percent at 150 ms of latency compared to an accuracy of 20 percent at 25 ms" [P30]; "All values are statistically significant except for question 6 (capable and effective)." [P34]
### Discussion
- absent: interpretation is folded into "As a take-away" sentences and a "For reference" aside ("often less than a single point in a game separates the scores of top CS:GO players") [P30].
### Limitations
- Moves in order: individual play only; male sample; single weapon; bots versus humans plus mitigation.
- Sentence shapes: "Our user study intentionally..." / "As noted in Section..." / "Our study intentionally isolated..." / "Most CS:GO games use..."; present tense; "our study" acts; each ends with "may" or "should".
- Templates:
  - Our study intentionally {limits scope}. However, {fact about real world}.
  - As noted in Section {n}, our study is skewed towards {group}.
  - However, the relative effects should be similar since {reason}.
- Quotes: "the results may not be indicative of female performance in competitive FPS games" [P37]; "Our study intentionally isolated CS:GO play to a single weapon type only" [P38]
### Conclusion and future work
- Moves in order: restate gap; study recap; numbered results recap; future work one sentence; extensions.
- Sentence shapes: "Many gamers seek faster..." / "We study the effects..." / "Analysis of the results..." / "Specifically, player accuracy at..." / "Future work may investigate..."; present, then past for participants; "we" ; number dense.
- Templates:
  - Many {group} seek {X}, but how much {Y} is not well-known.
  - We study the effects of {IV} on {population}.
  - Specifically, {DV} at {a} is about {x}% higher than at {b}.
  - Future work may investigate {A}, including {B}, {C}, and {D}.
- Quotes: "Future work may investigate additional aspects of latency and FPS games" [P43]; "Possible extensions also include more latency compensation techniques" [P43]
## B. Results reporting
- Figure intro: (1) "Figure N depicts {Y} versus {X}", (2) axis encoding incl. dual axes, (3) a worked example, (4) glyph legend (circles, dashed line), (5) regression fit with R2 and p, (6) "As a take-away" rule of thumb. Examples: "Figure 5 depicts weapon accuracy versus network latency on the x axis" [P30]; "Figure 9 depicts the results." [P35]
- Formats: "R2 of 0.93 and p = .04" [P30]; "F(3, 96) = 5.85, p < .001" [P35]; "(α = 0.05)" [P31]; "mean 4.4 and 4.6 out of 5, respectively" [P28]; "R2 values from 0.901 to 0.999" [P33]; "about 3.3 (on a 5 point scale)" [P42]; "over 99% of values are within 1 millisecond" [P13]; "an average base latency of 24.6 milliseconds, with a standard deviation of 3.4 milliseconds" [P11].
- Tense, person, hedging: present for figures ("depicts", "shows"); past for sample ("Users were screened"); mostly impersonal; hedges "about", "likely", "generally", "may". Before a number: the figure or table pointer; after: "As a take-away" or "this is likely due to".
- Number load: most numbers in prose and tables; typical results sentence 1-3 numbers. Most dense: "Specifically, player accuracy at 25 ms is about 3% higher than player accuracy at 150 ms, and scores are 17% higher" [P42]
## C. Characteristic words
1. "As a take-away" - "As a take-away, a decrease in latency by 100 ms" [P30]
2. "depicts" - "Figure 6 depicts player score versus latency" [P30]
3. "about" - "improves score by about 1.5 points per minute" [P32]
4. "shows" - "Analysis of the results shows" [P6]
5. "Thus," - "Thus, the user always experiences" [P12]
6. "However," - "However, such studies often evaluate" [P4]
7. "As such," - "As such, a death match" [P14]
8. "While" (concessive) - "While beneficial, these works" [P8]
9. "typically" - "typically studied higher latencies" [P8]
10. "competitive" - "competitive game players" [P4]
11. "In general," - "In general, there have been few studies" [P4]
12. "For example," - "For example, the minimum network condition" [P12]
13. "fits ... well" - "The regression fits the mean values well" [P30]
14. "significant" - "statistically significant" [P34]
15. "Users"/"players" - "Users were screened for their skill" [P5]
16. "intentionally" - "Our study intentionally isolated" [P38]
17. "skewed towards" - "our study is skewed towards males" [P37]
18. "In addition," - "In addition, this same latency reduction" [P6]
19. "Specifically," - "Specifically, player accuracy at 25 ms" [P42]
20. "Possible extensions also include" [P43]
## D. Against the reference profiles
Headline N | matches advisor | "Twenty-Five (25) users" [P28]
Person noun | matches advisor | "users" dominates ("Users played a practice round"); "players" also frequent, mixed
Descriptives | matches neither | "mean 4.4 and 4.6 out of 5"; SDs in parentheses in table, words in prose
Effect sizes | matches student | Cohen's d with Bonferroni, though advisor profile says none
Caption style | matches advisor | short noun-phrase fragments like "FPS hours", "Reaction times"
Related work tense | matches advisor | "find", "show", "estimate", "demonstrate"
Roadmap | matches advisor | one semicolon-joined sentence: "Section II describes ...; Section III describes ..."
Spaced units | matches both | "150 ms", "240 Hz", mixed with "milliseconds"
"ms" vs "milliseconds" | matches neither | both heavily used; "milliseconds" far more than advisor's 0.55 per 1k
Conclusion future work | matches student | "Future work may investigate ..."
Method sentence about design | matches advisor | "This paper presents the results from a user study that measures"
Own earlier work | no evidence
Oxford comma | matches student | "25, 50, 100 and 150" in conclusion uses none; "2-4%" lists mixed; roughly 50:50
Definition before use | matches student | effect size defined inside its own paragraph with table reading
Paragraph | matches advisor | many one-sentence paragraphs in methods (P20, P24, P25, P34)
"we" | matches advisor | few "we" sentences ("we configured", "we compute"); "our" about 6 uses
## E. If a writer with the student's habits imitated this paper
1. They would write "players" mostly; this paper alternates "users" and "players" and favors "users" in procedure.
2. They would add past-tense related work ("found"); this paper uses present tense ("find", "show").
3. They would report dz and SD tuples in prose; this paper reports regression slopes, R2 and p with no SDs in results prose.
4. They would use "ms" everywhere; this paper spells "milliseconds" in intros and lists.
5. They would write rich Discussion; this paper has none and puts a "take-away" after each figure.
6. They would use "Future work could ..."; this paper says "Future work may investigate ... Possible extensions also include".
7. They would write longer paragraphs; this paper uses single-sentence paragraphs for procedural steps.
8. They would use "Thirty-one participants"; this paper writes "Twenty-Five (25) users".
## F. Register and word choice
- Academic vocabulary: "pronounced benefits" ("pronounced benefits to player performance"); "mitigate" ("to mitigate the effects of latency"); "conventional wisdom"; "owing to" ("owing to the sensitivity of FPS games"); "pertain to" ("the extent to which such results pertain"); "adept at compensating"; "isolate" ("nor isolate the game's latency"); "yielding" ("yielding an average base latency"); "indicative of"; "skewed towards"; "commence" ("the next round would commence"); "solicited" ("Participants were solicited via"); "screened"; "equipped with"; "following suit"; "innovations".
- Nominal style: "the responsiveness and consistency of an online game"; "the degree to which reduced network latency improves player performance"; "latency compensation techniques"; "a measure of the magnitude of difference"; "the sensitivity of FPS games to network latency"; "the prevalence of FPS games"; "Quality of Experience"; "significance and Cohen's d effect size".
- Plain spots: "A user study proctor was available for questions and trouble-shooting during the experiment." [P20]; "After completing the survey, the next round would commence when the user was ready." [P24]; "while disappointed there were no female participants, we note" [P28]
- Verbs: (a) authors do: presents, configured, added, recruited, measured, compute, compare, assess, depict, rearranged; (b) data show: shows, improves, degrades, fits, indicate, results in. Typical quotes: "Analysis of the results shows pronounced benefits" [P1]; "we configured a client-server system" [P10]; "The regression fits the mean values well" [P30]; "QoE degrades with latency for all questions" [P33].
- One-sentence fingerprint:
  - "As a take-away, a decrease in latency by 100 ms improves player score by 2 points per minute of gameplay." [P30]
  - "Analysis of the results shows reducing network latency by 100 milliseconds results in a 2 percent better accuracy" [P6]
  - "While beneficial, these works typically studied higher latencies than those in our paper" [P8]
  - "Our user study intentionally focuses on the effects of latency on individual player performance." [P36]
  - "For reference, often less than a single point in a game separates the scores of top CS:GO players." [P30]
