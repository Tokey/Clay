# Voice: Waiting to Play - Measuring Game Load Times and their Effects on Player Quality of Experience (C-Conf-2024_game-load-fdg-24)
claypool_lab | 2024 | Proceedings of the ACM International Conference on the Foundations of Digital Games (FDG)
## A. Section by section
### Abstract
- Moves in order: hook: one plain sentence naming the wait; gap: "well-studied" elsewhere, "not known" for games and hardware; method: "We present results from a user study"; finding 1: effect of load time differs by game and load content; finding 2: hardware measurement experiment, which components matter.
- Sentence shapes: 5 sentences, no numbers at all. Openers: "Before playing, gamers must wait", "While the effects of waiting", "We present results from a", "Analysis of the results shows", "Results from our subsequent measurement". Present tense, "we" once, results are the grammatical subject ("Analysis ... shows"). Long sentences with a dash aside (about 3 of 5 over 30 words).
- Templates: "{Actor} must {wait/do X} before {goal}." / "While {X} is well-studied for {domain}, {Y} is not known." / "We present results from a {study} that evaluates {effect} using a custom tool." / "Results from our subsequent {experiment} show the potential to {benefit} - {A} and {B} have significant effects, but {C} less so."
- Quotes: "Before playing, gamers must wait for the game to load." [P1]; "We present results from a user study that evaluates the impact of game loading time" [P1].
### Introduction
- Moves in order: P2 wide context: waiting in computer systems, ten-second threshold, cited effects; P3 narrow to game loading, two phases, pointer to Figure 1; P4 mitigation by feedback, then gap ("not well-known", "It is unknown"); P5 "This paper seeks..." with study design, one-line results, link to second experiment, payoff for readers; P6 one-sentence roadmap.
- Sentence shapes: "Computer systems often have moments", "Early studies of computer applications converged", "While prior research has demonstrated", "To mitigate the negative effects", "In addition, while decreasing the waiting", "This paper seeks to better". Present for general claims, past for what was done ("We selected 12 popular games"). Cited authors are rarely subjects; numbered brackets close the sentence. P5 packs study design, sample size (54 users) and findings in one paragraph; no numbered RQs or contribution list.
- Templates: "{Users} often must wait for {X} before {Y} can commence." / "While {prior work} has shown {A}, the severity depends upon {B}." / "It is unknown how {intervention} can {effect}." / "This paper seeks to better understand {X} via a {study} that assesses {Y}." / "With the results, {group A} and {group B} may see benefits from {Z}."
- Quotes: "Longer waiting times can be sources of boredom, at best, and anxiety and frustration at worst." [P2]; "It is unknown how standard hardware upgrades, such as improved processor, storage device or graphics card, can decrease game load times." [P4]; "The rest of the paper is organized as follows" [P6].
### Related work (Section 2 background, Section 3)
- Moves in order: Section 2 is a technical background (what loading does, two phases again, why visuals are shown); 3 opens with a one-sentence area map; 3.1 to 3.3 are one paragraph per cited study (who, what they did, what they found); 3.4 Summary positions the work as "the first we know of".
- Sentence shapes: author-first, past tense: "Egger et al. [7] discussed", "Hoßfeld et al. [8] quantified", "Allard et al. [1] studied", "Ip and Jacobs [9] carried out", "Their results showed that", "However, too much feedback". Present only for general truths ("more events feels like more waiting time"). Each citation block is 2-3 sentences; summary sentence is one 70-word sentence with a dash and exceptions.
- Templates: "{Author} et al. [n] {examined} {topic}. They found {finding}." / "{Author} [n] {compared} {A} and {B}, assessing {outcomes}." / "With the exception of {X} that {limit}, our work is the first we know of that {gap}." / "{Feedback} has been demonstrated to be effective for {goal}."
- Quotes: "Hoßfeld et al. [8] quantified the impact of wait time on user quality of experience" [P13]; "They found that games rated as “good” had typical load times of around 15 seconds" [P15]; "our work is the first we know of that compares waiting for games to load across games" [P24].
### Methodology (4.1 user study, 5.1 hardware measurement)
- Moves in order: 4: overview sentence listing steps; game selection and Table 1; reference PC; scaling of videos (0.25 to 1.25); application and survey (MOS plus acceptable yes/no); participant recruitment and per-game counts; design (shuffling); lab and equipment; demographics; numbered procedure (1)-(8); IRB and incentive. 5: scripting; base system; metrics tool; state-of-the-art system; testbed settings; exclusions.
- Sentence shapes: "In order to assess how", "We selected twelve (12) games", "Note, our scales deliberately", "Since a user's opinion of", "For each participant, the application", "Thus, we had a". Mostly past with "we" ("we scaled", "we developed"), but present for fixed facts ("The reference PC is an Alienware") and for the tool ("the application plays"). Parenthetical e.g. examples are frequent; word-plus-numeral counts "twelve (12)", "six (6)"; hardware specs inline with spaced units ("16 GB", "1 ms").
- Templates: "In order to {goal}, we {action}, {detail}." / "We selected {N} {items} based on {criterion} to make it more likely {benefit}." / "So, for example, a {X} scaled to {s} would {result}." / "Since {user trait} may depend upon {factor}, users were invited based on {criterion}." / "The study was approved by our university's IRB."
- Quotes: "So, for example, a 10 second game load video scaled to 0.25 would run to completion in 2.5 seconds." [P27]; "Each game load was executed 10 times in order to understand variation across runs." [P68]; "All users received a $10 USD Amazon gift card upon completion of the study" [P37].
### Results and analysis (4.2, 4.3, 5.2)
- Moves in order: roadmap sentence for the section; demographics paragraph (Table 2); per-question paragraphs with run-in labels ("Actual game load time.", "Scaled game load time.", "Threshold and QoE."), each: figure intro, axes, marks, statistic, "As a take away"; modeling: individual models, unified model with equations, add-on variables, model summary table; hardware: expectations from CPU/GPU load, procedure, per-component result with figure.
- Sentence shapes: "Figure 2 depicts scatter plots", "The x-axes are times", "Each dot is the QoE", "The Pearson's correlation (R) between", "As a take away, on average", "In general, QoE values less than". Present tense throughout ("depicts", "shows", "fit"). Agents are figures and models; "we" appears for doing ("We model QoE", "we measure"). Significance by non-overlapping CIs.
- Templates: "Figure {n} depicts {Y} versus {X} for {A} and {B}. The x-axis is {X} and the y-axis is {Y}." / "Each {mark} is {meaning}. The {lines} are {fit} through {data}." / "The {stat} between {A} and {B} is {value}, indicating {strength}." / "As a take away, {X}% {change} in {IV} {effect} {DV} by about {n}." / "The {models} fit well, with adjusted R2 from {a} to {b} (mean {m}, SD {s})."
- Quotes: "Each dot is the QoE value for one user rating one game load." [P41]; "In general, QoE values less than 2 are nearly always unacceptable" [P43]; "Game launch times decrease about 4% per CPU generation and level load times decrease about 3% per CPU generation." [P73].
### Discussion
- Moves in order: P74 headline claim restated from Section 4.2 (load time dominates, visuals and feedback matter); P75 practical guidance per model, advice to platform developers and thresholds (27 s, 33 s); P76 why the trend is linear and not logarithmic (explanation with hedges); P77 hardware upgrades give small gains, developers have the most leverage.
- Sentence shapes: "From the analysis in Section", "The models summarized in Table 3", "The relationships observed between", "However, given the relatively", "In other words, users cannot", "Instead, the game developers themselves". Present tense, hedged ("may stem from", "likely", "appear"), second-person-free advice phrased as "developers would be advised to". Em-dash asides, "i.e." glosses.
- Templates: "From the analysis in Section {n}, {X} is clearly {claim}, but {Y} matter as well." / "Each model is potentially of use, depending upon {situation}." / "{Group} would do well to {action}." / "The differences in trends may stem from {reason}." / "In other words, {plain restatement}."
- Quotes: "The relationships observed between game load times and QoE appear linear over the range of times tested." [P76]; "Platform developers - those that seek to improve game load times in general - would do well to use the Unified model" [P75].
### Limitations and future work (Section 7, one combined section)
- Moves in order: sample size adequate but more would help one hard game; video instead of real loading (and that the effect is unknown); skewed sample and genres/devices untested; two-sentence future work.
- Sentence shapes: "The 54 users in our study", "Similarly, potentially assessing more", "Our methodology intentionally had", "Our sample is skewed towards", "Future work is to validate", "In addition, instead of linear". Present and past mixed; limitations are framed as deliberate choices ("intentionally ... to minimize human errors").
- Templates: "The {N} users in our study provided {adequacy}, but more users may help with {hard case}." / "Our methodology intentionally {choice} in order to {benefit}, but how {outcome} differs is unknown." / "Our sample is skewed towards {group}." / "Future work is to {validate X} and, once validated, {use it}."
- Quotes: "how the results differ from actual game loading experience is unknown" [P79]; "Our sample is skewed towards males and university students" [P80]; "Future work is to validate our models with more users and games" [P81].
### Conclusion
- Moves in order: wide context sentence on growth of games; the unknown restated; "This paper presents" study summary with design and numbers (54, 3 of 12 games, 9 load times); findings with headline effect (50% decrease gives 0.75 points); second experiment summary and hardware numbers (6-fold, 15-fold, 5% and 3% per generation). No future work here.
- Sentence shapes: "People are increasingly turning to games", "While users may be eager", "This paper presents results from", "We recorded game loading videos", "Analysis of user study results shows", "This paper also presents results". Present for claims and "we" in past or present ("We recorded", "We setup", "We design and implement"), so tense drifts within the paragraph. Numbers return here, unlike the abstract.
- Templates: "{Population} are increasingly {trend}, evidenced by {indicator}." / "This paper presents results from {a study} that assesses {X}." / "Analysis of {study} results shows {finding}." / "{Result}, suggesting {implication}."
- Quotes: "Up to now, how much QoE degrades while waiting for a game to load is not known." [P82]; "a 50% decrease in game loading time improves player experience by about 0.75 points on a 5-point scale" [P84].
## B. Results reporting
- Figure intro, step by step: (1) run-in label naming the question; (2) "Figure N depicts {Y} versus {X}"; (3) axes and units defined; (4) mark and line meanings, colors; (5) the statistic; (6) "As a take away, ..." in plain terms. Ex.1: "Figure 2 depicts scatter plots of QoE ratings versus game load times for game launch and level load." [P41]. Ex.2: "The green squares (game launch) and blue circles (level load) are mean values for all users across all games" [P42].
- Statistic formats, one each: correlation "The Pearson's correlation (R) between rating and time is -0.56 for game launch and -0.6 for level load" [P41]; fit quality "adjusted R2 from 0.88 to 1.00 (mean 0.94, SD 0.03)" [P46]; slope in prose "degrades 1.9 points and 2.6 points (on a 5-point scale) for each minute" [P41]; interval "shown with 95% confidence intervals" [P42]; significance by overlap "(the confidence intervals do not overlap)" [P73]; percent change "decrease about 4% per CPU generation" [P73]; threshold "under 27 seconds and level load times under 33 seconds" [P43]; descriptive "(mean 3.4)" [P39]; fold change "6-fold for game launch and 15-fold for level load" [P86]. No p-values, no effect-size statistics, no tests named.
- Tense, person, hedging: present tense for figures and findings ("depicts", "shows", "improves"); "we" only for actions ("we measure the time it takes"). Before a number: a definition of the axes or marks; after a number: a plain-language consequence ("As a take away", "indicating a medium strength of downward trend"). Hedges: "about", "nearly always", "slightly larger", "approximately", "may".
- Number load: values live mostly in prose and equations, plus Tables 2, 3, 5 and Figures; typical results sentence carries 2-4 numbers, modeling sentences 4-6. Most dense: "Scene changes provide only modest benefit (adjusted R2 of 0.71 for game launch and adjusted R2 of 0.70 for level load)" [P54].
## C. Characteristic words
- "As a take away," - plain-language interpretation after statistics [P41, P42].
- "In order to" - purpose clause opener, about 8 times [P25, P27, P28].
- "So," - conversational sentence start [P9, P27].
- "Thus," - consequence link [P30, P71].
- "Since" - sentence-initial subordinator [P29, P42, P51, P58].
- "While" - concessive opener [P2, P4, P79].
- "In general," - hedged summary [P43, P57].
- "Overall," - [P71].
- "i.e." / "e.g." - parenthetical glosses [P3, P28].
- "such as" - example lists [P4, P7].
- "depicts" - figure verb [P41, Figure 9 caption].
- "respectively" - paired values [P41, P77].
- "akin to" - "a process akin to ours" [P47].
- "potentially" - hedge [P58, P78].
- "presumably" - "presumably interested in how upgrades" [P27].
- "may" - dominant hedge, about 20 uses [P47, P76].
- "pertinent" - "are pertinent to the user" [P43].
- "users" - person noun, with "players" and "participants" [P5].
- "game load" / "game loading" - fixed compound noun, hundreds of uses [P1].
- "a sort of" - informal gloss: "a sort of “best case”" [P47].
## D. Against the reference profiles
- Related work tense | matches student | "discussed", "quantified", "found", "showed" in P12-P23.
- Hedges per 1k | matches advisor | dense "may", "potentially", "presumably", "likely" (about 20 "may").
- Subordinator-initial sentences | matches advisor | "Since" x4, "While" x4, "Once" x3, "In order to" about 8 openers.
- Transition-initial sentences | matches advisor | "However,", "Thus,", "Similarly,", "In addition,", "Finally,", "Instead,", "Overall,".
- "since" per 1k | matches advisor | "Since a user's opinion", "Since each game load video".
- Oxford comma share | matches advisor | mostly absent: "processor, storage device or graphics card".
- Spaced units | matches neither | spaced only in hardware specs ("16 GB", "240 Hz", "1 ms"); times are "27 seconds".
- "ms" vs "milliseconds" | matches advisor | one "ms"; durations written as "seconds".
- Headline N | matches advisor | "twelve (12) games", "six (6) genres", but "54 participants" as a numeral.
- Person noun | matches advisor | "users" far ahead of "players" ("Invited users were familiar").
- Descriptives | matches neither | "(mean 0.94, SD 0.03)", "mean 3.4"; words not "M =".
- Effect sizes | matches advisor | none; only 95% CIs and adjusted R2.
- Caption style | matches advisor | "Figure 1: The player's perspective of game loading", no final period.
- Definition before use | matches student | "i.e., 100% is the original time" inside the figure paragraph [P42].
- Conclusion future work | matches neither | "Future work is to validate our models ... we may look to".
- Roadmap | matches both | one sentence, semicolons [P6].
- Method sentence about the design | matches advisor | "This paper seeks ... via a user study"; also "we designed and implemented" [P25].
- One-sentence paragraphs | matches advisor | about 10 of 85 numbered paragraphs (P6, P11, P25, P40), with extraction splitting some.
## E. If a writer with the student's habits imitated this paper
- They would report p-values, dz and Bonferroni; this paper uses regression R, adjusted R2 and non-overlapping 95% CIs, and calls differences "statistically significant" without a test.
- They would write "(M = 21.6, SD = 5.5)"; this paper writes "(mean 0.94, SD 0.03)" and "mean 3.4".
- They would give times in "ms" with spaced units everywhere; this paper writes durations in seconds and spaces units only in hardware specs.
- They would write "players" and "Thirty-one participants"; this paper uses "users" and "54 users".
- They would keep sentences short and punchy; this paper uses "So," and "Since ..." openers, long purpose clauses ("In order to assess ...") and dash asides.
- They would end a result with the number; this paper adds "As a take away, ..." translating it to practice (27 s, 33 s thresholds).
- They would state limitations in a hedged tail or the discussion; this paper has a separate short section that frames limits as deliberate ("intentionally had users watch videos").
- They would close with "Future work could ..." and a contribution list in the intro; this paper has an unnumbered results preview in P5 and "Future work is to ...", and the conclusion repeats the numbers.
## F. Register and word choice
- Academic vocabulary:
  - mitigate: "To mitigate the negative effects of waiting on users" [P4]
  - converged on: "converged on a commonly agreed “acceptable” waiting threshold" [P2]
  - commence: "before the user experience can commence" [P2]
  - albeit: "albeit far fewer" [P10]
  - akin to: "a process akin to ours" [P47]
  - in conjunction with: "used in conjunction with QoE models" [P43]
  - pertinent: "are pertinent to the user" [P43]
  - pertain to: "they pertain to users that are ready to go" [P24]
  - palatable: "make waiting more palatable for their players" [P77]
  - determinant: "a dominant determinant to the player experience" [P74]
  - stem from: "may stem from the range of values tested" [P76]
  - coarsely: "can be coarsely modeled with the regression" [P45]
  - sizeable: "given the sizeable CPU and GPU loads observed" [P71]
  - evidenced by: "evidenced by the growth in the game and esports industries" [P82]
  - would do well to: "would do well to use the Unified model" [P75]
- Nominal style:
  - "the severity of this degradation depends upon the application" [P2]
  - "the relationship between user waiting time and decreased user satisfaction" [P2]
  - "initialization of the many different sub-systems that run the game" [P7]
  - "Analysis of the results shows a marked decrease in QoE" [P5]
  - "the psycho-physics basis for a model of quality of experience" [P12]
  - "the presence of display feedback increased how long a user is willing to wait" [P17]
  - "their perception of the time spent waiting and their experience" [P22]
  - "suggesting improvements to hardware can reduce game load times" [P86]
- Plain spots:
  - "Put it another way, use of a per-game model means" [P47]
  - "So, the player must wait during two phases of game loading" [P9]
  - "As a take away, on average, player experience degrades" [P41]
- Verbs:
  - (a) authors: select, design, implement, recruit, scale, develop, record, measure, assess, model, compute, use.
  - (b) data: show, depict, indicate, suggest, improve, degrade, decrease, fit, provide, summarize.
  - show: "Analysis of the measurement results shows considerable variation in game launch times" [P86]
  - depict: "Figure 2 depicts scatter plots of QoE ratings versus game load times" [P41]
  - assess: "a user study that assesses the QoE for users waiting for a game to load" [P5]
  - improve: "a 50% decrease in game loading time improves player experience by about 0.75" [P42]
- One-sentence fingerprint:
  - "Before playing, gamers must wait for the game to load." [P1]
  - "So, the player must wait during two phases of game loading: game launch and level load." [P9]
  - "Each dot is the QoE value for one user rating one game load." [P41]
  - "The relationships observed between game load times and QoE appear linear over the range of times tested." [P76]
  - "Game launch times decrease about 4% per CPU generation and level load times decrease about 3% per CPU generation." [P73]
