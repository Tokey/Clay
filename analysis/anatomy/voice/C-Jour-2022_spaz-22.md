# Voice: Spaz! The Effects of Local Latency on Player Actions in an Desktop-based Exergame (C-Jour-2022_spaz-22)
claypool_lab | 2022 | IEEE Transactions on Games
## A. Section by section
### Abstract
- Moves in order:
  - trend: technology lowers network latency but raises local latency.
  - stakes: why exergames are hit most.
  - paper statement: custom desktop exergame, controls latency, measures performance and QoE.
  - findings: "while" clause contrasting degradation with tolerance.
  - threshold: tipping point near 400 ms.
- Sentence shapes: "Technological advancement has decreased ...", "This may impact exergames", "This paper presents a study", "Analysis of the results from", "Our data point towards". Present perfect then present; "this paper" acts; 5 sentences, 90 words; one number-bearing sentence ("37-person", "400 milliseconds"); one dash-set definition.
- Templates:
  - {Trend} has {decreased A} while simultaneously {increasing B}.
  - This paper presents a study using {system} that controls for {IV} and measures {DVs}.
  - Our data point towards {a tipping point} at {IV} values of approximately {number}.
- Quotes:
  - "Our data point towards a crucial tipping point at latency values of approximately 400 milliseconds." [P1]
  - "exergame actions are fairly tolerant of even hundreds of milliseconds of latency" [P1]
### Introduction
- Moves in order:
  - context: games as health tools [P2].
  - hook and definition: tennis scenario, latency and its two sources [P3].
  - trend: network down, local up [P4].
  - evidence and RQ: Move and Kinect latencies, then question [P5].
  - gap: entertainment games, traditional inputs [P6].
  - counterargument: human visual system [P7].
  - aim, method sketch, flow definition [P8].
  - roadmap [P9].
- Sentence shapes: "However, imagine playing tennis", "Whereas local latency was", "Consequently, a significant portion", "While it is inviting to", "To this end, we", "This raises the research". Mostly present and present perfect, past for what was done; "we" appears only in P8; second-person "your body" once in the hook; 25-40-word sentences with em-dash definitions and "e.g.," parentheses; two numbers per factual sentence.
- Templates:
  - {Term}--that is, {definition}.
  - Whereas {old view}, {new problem} was viewed as {contrast}. Consequently, {prior work focus}.
  - While it is inviting to assume {A}, such an approach would disregard {B}.
  - This raises the research question: {question}?
  - The aim of the present study is to {verb} {object} in the context of {domain}.
- Quotes:
  - "However, imagine playing tennis where your body only responds to commands from your brain after a noticeable delay." [P3]
  - "This raises the research question: how does local latency impact player performance and experience in exergaming?" [P5]
### Related Work
- Moves in order:
  - A: define exergames, subgenres, health studies (past tense), positioning sentence [P10-P12].
  - B: taxonomy top-down/bottom-up, limits, closest VR studies (present tense) [P13-P16].
  - C: define flow, link to agency, hypothesis [P17-P18].
  - Latency-measurement review in methodology: four prior methods, gap, own measurement [P25-P30].
- Sentence shapes: "Prior research studies have supported", "Wang and Perry [2] showed", "Researchers have attempted to", "However, game design and", "They show latency above", "Our results provide complementary". Present for recent studies ("They find", "propose", "present"), past for earlier ones ("showed", "measured"); cited authors act; "However, such studies have not focused on" marks gaps; sentences 20-35 words; numbers cited with ms.
- Templates:
  - {Author} et al. [n] study {topic}, measuring {DV}. They find {result}.
  - However, such studies have not focused on {X} nor have they focused on {Y}.
  - While providing {methods}, none of the above studies measured {X}.
  - Our work builds upon {prior work} by studying {specific contribution}.
- Quotes:
  - "They find latencies above 69 ms affect the time to reach an object" [P16]
  - "Our work builds upon the motivating exergame work" [P12]
### Methodology (participants, apparatus, procedure)
- Moves in order:
  - sample: N, gender, age, gaming, activity [P19].
  - apparatus: game, TV, Kinect, positioning [P20].
  - mechanics: targets, velocity, hold time [P21].
  - DV definition and scoring [P22].
  - block design and counterbalancing [P23].
  - survey scales and normalization [P24].
  - base latency measurement and range [P30].
  - procedure steps [P31].
- Sentence shapes: "Thirty-seven people participated", "For the purpose of this experiment", "The goal of the game", "For each trial, the game", "The game was divided", "Participants were given". Past tense, passive for design ("was programmed", "were determined"), the game as the actor in P22; "we" only for the survey and the measurement ("we measured", "we used"); sentences 18-40 words; SI units spaced; parenthetical figure refs.
- Templates:
  - For the purpose of this experiment, a custom-made {system} was programmed using {tool} (fig. 1).
  - These {parameters} were determined {while piloting / based on a pilot run}.
  - The game was divided into {k} practice block ({n} trials) and {m} experiment blocks.
  - {Items} have been used in a study on {topic} before [n].
- Quotes:
  - "These ranges were determined based on a pilot run of the experiment." [P23]
  - "The order of the experiment blocks was counterbalanced." [P23]
  - "Their mean age was 28.19 years (SD 6.09)." [P19]
### Results
- Moves in order:
  - data overview: table, CDF figure, skew, outliers [P32].
  - modeling rationale and steps [P33].
  - best model and inflection point [P34].
  - ANOVA on block medians and pairwise follow-up [P35-P36].
  - QoE: flow ANOVA, four ratings, pattern observation, IMI [P37-P40].
- Sentence shapes: "We analyzed player performance", "Figure 3 depicts", "We mitigated this skewness", "The model showing the best fit", "First, we examined the", "Interestingly, each of these". Past tense for what was done, present for what a figure shows; "we" in about 10 sentences; passive for tests ("were compared using F-tests"); sentences 15-45 words; statistics in parentheses.
- Templates:
  - We mitigated this {problem} by fitting {data} with {model}, using {setting}.
  - Mauchly's test indicated that sphericity had been violated (W = {x}, p = {y}), therefore degrees of freedom were corrected.
  - The effect of {IV} was significant (F({df1}, {df2}) = {x}, p < {y}).
  - Interestingly, each of these {measures} followed a {pattern}, crossing the {anchor} from {level} on.
- Quotes:
  - "Note that these extreme values were a rare occurrence, caused by participants temporarily ‘giving up’ due to frustration." [P32]
  - "Note that this coincides with the inflection point" [P36]
### Discussion (includes limitations and future work)
- Moves in order:
  - restate motivation and study [P41].
  - main finding and thresholds [P42].
  - genre comparison: shooters, RTS, third-person [P43-P45].
  - VR comparison with First/Second/Third and finally [P46].
  - limitations 1-4 with a supporting study [P47-P50].
  - defense and future work [P51].
- Sentence shapes: "As expected, an increase", "Relative to the spectrum", "The opposite is true", "Note that lower latency", "Using a custom-made exergame imposed", "Second, our exergame was". Present tense for findings and comparison; "our" results and study act; "may", "perhaps", "can be expected" frequent; paragraphs 90-190 words, longest in the paper.
- Templates:
  - As expected, an increase in {IV} causes {DV} to {verb}.
  - Relative to {class}, our results suggest that {X} are less susceptible to {Y} than {Z}.
  - Using {design choice} imposed some limitations. {Second/Third/Fourth}, {limitation}.
  - We must be cautious in generalizing our present findings to {population} without additional testing.
  - Future work could {verb} these results in several ways.
- Quotes:
  - "The opposite is true for our exergame, in which quick reflexes are the player’s primary assets." [P44]
  - "Follow-up studies could also explore the role of the input device" [P51]
### Conclusion
- Moves in order:
  - main finding with thresholds in ms (one paragraph) [P52].
  - QoE finding with a percentage.
  - design recommendation: latency budget.
  - comparison with other genres.
- Sentence shapes: "Results from our 37-person", "Similarly, latency degrades", "These bounds suggest", "These effects are relatively". Present tense; "results" act; sentences 30-50 words; three ms thresholds in the first sentence; no future work.
- Templates:
  - Results from our {N}-person user study show {finding}.
  - These bounds suggest a {target} of no more than {number} for {audience}.
  - These effects are relatively forgiving compared to {class}, but are akin to {class}.
- Quotes:
  - "These bounds suggest a latency target budget of no more than 300 ms total for exergame developers" [P52]
## B. Results reporting
- Bringing in a figure:
  - Step 1: say what was analyzed ("We analyzed player performance by modelling ...").
  - Step 2: point to table or figure with a verb ("Aggregated statistics are given in table II." / "Figure 3 depicts a cumulative distribution graph ...").
  - Step 3: define axes ("The x-axis is ... and the y-axis is ...").
  - Step 4: read an overall feature (skew, off-graph values), then an interpretation.
  - Example 2: "First, we examined the effect of increased latency on the flow scores (fig. 5)."
- Statistical formats, one each:
  - Mauchly: "(W = 0.334, p = .001)"
  - epsilon: "(ϵ = 0.78 and ϵ = 0; 80, respectively)" (typo-like)
  - ANOVA: "(F(5, 180) = 26.83, p < 0.001)"
  - ANOVA with effect size: "(F(5, 180) = 55.81, p < .001, η2 = 0.45"
  - t test: "(t(36) = 3.28, p = 0.02)"
  - corrected p: "all pcorrected < 0.05"
  - fractional df: "F(3.9, 140.52) = 22.14"
  - quantile: "using the conditional median (τ = 0.5)"
  - SD: "averaged 121.38 milliseconds (SD 7.86)"
  - derived value: "occurs at 407 ms"
- Tense, person, hedging: past tense for analyses, present for what a figure shows; mostly "we"-subject or passive; sentences stating a pattern are hedged with "suggests", "appears", "Interestingly"; a number is usually preceded by "significant" and followed by a comparison or a "Note that ..." sentence.
- Number load: values live in a table (table II), figures, and parenthetical statistics; a typical results sentence carries 0-5 numbers (counting test parameters). Most dense: "latency awareness and disturbance increased with latency (F(5, 180) = 55.81, p < .001, η2 = 0.45 and F(5, 180) = 34.56, p < .001, η2 = 0.34, respectively)" [P38].
## C. Characteristic words
1. "Note that" | "Note that this coincides with the inflection point" [P36]
2. "however" | "However, the effect did not survive Holm’s correction" [P36]
3. "that is," | "latency—that is, the temporal delay between player input" [P3]
4. "i.e.," | "(i.e., transformed to values between 0 and 1)" [P24]
5. "e.g.," | "(e.g., Microsoft xBox)" [P10]
6. "Specifically," | "Specifically, our approach consisted of the following steps." [P33]
7. "Interestingly," | "Interestingly, each of these ratings followed" [P39]
8. "As such," | "As such, we expect our latency manipulation" [P18]
9. "in turn" | "Real-time strategy games, in turn, have been associated" [P43]
10. "Moreover," | "Moreover, most prior top-down studies" [P14]
11. "Consequently," | "Consequently, a significant portion of prior research" [P4]
12. "players" | "player performance and experience" [P5]
13. "participants" | "participants played a custom-made exergame" [P8]
14. "suggest" | "our results suggest that single player, local exergames" [P43]
15. "appears" | "latency appears to have to most severe impact" [P42]
16. "can be expected" | "the impact of latency can be expected to shift patterns" [P47]
17. "perhaps" | "perhaps most similar to games with a third-person perspective" [P45]
18. "tipping point" | "a crucial tipping point" [P1]
19. "significantly" | "All ratings were significantly affected" [P38]
20. "Finally," | "Finally, we analyzed the sum scores" [P40]
## D. Against the reference profiles
- Mean sentence length | matches advisor (rough) | long sentences of 25-40 words common in P3-P8, P42-P46
- Short sentences | matches advisor | few under 8 words ("The opposite is true ..." is 16); rough guess under 8%
- One-sentence paragraphs | matches student (about 6 of 52, rough 12%) | P9, P12, P13, P29, P39, P44
- "we" per 1k | matches student (low, below advisor) | "we" appears in about 15 sentences in about 5,500 words (rough)
- Related work tense | matches advisor | "They find", "present", "propose" [P16, P26, P27]; past in P11
- Hedges per 1k | matches advisor | "suggest", "may", "perhaps", "can be expected" throughout P42-P51
- "since" per 1k | matches advisor | "Since the popularity boost" [P10], "Since system latency was measured" [P30], "Since these variables" [P37]
- Subordinator-initial sentences | matches advisor | "While providing methodologies", "Whereas local latency was often seen" [P4, P29]
- Transition-initial sentences | matches advisor | "However", "Moreover", "Consequently", "Next", "Finally" begin many sentences
- Oxford comma | matches neither | "blocks A, B, and C" but "blocks D, E and F" [P32]
- Spaced units | matches student | "407 ms", "1.8 m", "0.128 m/s"
- "ms" vs "milliseconds" | matches neither (mixed) | "407 ms" and "121.38 milliseconds"
- Headline N | matches student | "Thirty-seven people participated in this study" [P19]
- Person noun | matches student | "players" dominates; "participants" in method
- Descriptives | matches neither | "(SD 6.09)" with no M or "="
- Effect sizes | matches neither | "η2 = 0.45", Holm correction, no dz
- Caption style | matches student | "Fig. 1. Participant playing ‘Spaz!’." final period
- Definition before use | matches student | axes defined within the figure paragraph [P32]
- Conclusion future work | matches neither | future work sits in Discussion ("Future work could broaden these results"); the conclusion has none
- Roadmap | matches both | one semicolon-joined sentence [P9]
- Method sentence about the design | matches student | "we conducted an experiment in which participants played" [P8]
- Past-tense verb share | matches student | methods and results mostly past
## E. If a writer with the student's habits imitated this paper
1. They would add a numbered contribution list or RQ list; this paper has one RQ sentence and no list.
2. They would write results in a more compact "M = , SD =" style; this paper rarely gives means in prose and writes "(SD 6.09)".
3. They would use dz with Bonferroni; this paper uses η2 and Holm.
4. They would put "Future work could ..." in the conclusion; this paper puts it at the end of Discussion and the conclusion ends on a genre comparison.
5. They would open with first-person "we" statements often; this paper uses "we" rarely in intro and passives in methods.
6. They would use "ms" everywhere; this paper mixes "milliseconds" and "ms".
7. They would define terms in a separate sentence; this paper defines mid-sentence with em dashes ("—that is, ...").
8. They would write related work in past tense; this paper uses present for recent cited studies and a "top-down / bottom-up" taxonomy.
## F. Register and word choice
- Academic vocabulary:
  - "obfuscate" | "game engines may obfuscate important system details" [P14]
  - "curtailing" | "potentially curtailing the impact of latency" [P7]
  - "juxtaposing" | "by juxtaposing our exergame with a comparable" [P51]
  - "pertain to" | "difficult for measured results to pertain to other games" [P14]
  - "disregard" | "such an approach would disregard the limitations" [P7]
  - "attribute ... to" | "The authors attribute this sizeable latency tolerance" [P43]
  - "mitigate" | "We mitigated this skewness problem" [P33]
  - "retained" | "only those models ... were retained" [P33]
  - "yielding" | "yielding comparatively high local latencies" [P5]
  - "resilient" | "agency or presence is resilient up to 250 ms" [P16]
  - "hamper" | "latencies of 100 ms or less have been shown to hamper" [P43]
  - "susceptible" | "less susceptible to latency than first-person shooters" [P43]
  - "tolerance" | "high latency tolerances reported by users" [P51]
  - "subvert" | "potential to subvert a sedentary lifestyle" [P10]
  - "explicit" style: "commensurate"-like word "akin" | "are akin to some latency tolerances" [P52]
- Nominal style:
  - "the relationship between network latency and measures of user-related outcomes" [P4]
  - "technological advancement" [P1]
  - "the limitations of the human visual system" [P7]
  - "experimentally induced latency" [P20]
  - "the indirect nature of the interaction" [P45]
  - "the illusion of embodiment" [P46]
  - "a statistically significant improvement" [P33]
  - "the potential confound between the added latency" [P51]
- Plain spots:
  - "However, imagine playing tennis where your body only responds to commands" [P3]
  - "they are simply indifferent" [P42]
  - "is still fighting its way to the mainstream" [P46]
- Verbs:
  - Authors do: analyze, conducted, examined, fit, measured, determined, introduced, compare, explore, propose.
  - Data show: suggest, show, degrade/deteriorate, drop, cross, differ, decrease, follow, appear, coincide.
  - "We mitigated this skewness problem by fitting the reaction time data" [P33]
  - "To investigate block-wise differences ..., we conducted an additional one-way repeated-measures ANOVA" [P35]
  - "latency degrades player quality of experience" [P52]
  - "Our results suggest that single player, local exergames are less susceptible" [P43]
- One-sentence fingerprint:
  - "However, imagine playing tennis where your body only responds to commands from your brain after a noticeable delay." [P3]
  - "This raises the research question: how does local latency impact player performance and experience in exergaming?" [P5]
  - "Our data point towards a crucial tipping point at latency values of approximately 400 milliseconds." [P1]
  - "The opposite is true for our exergame, in which quick reflexes are the player’s primary assets." [P44]
  - "Note that these extreme values were a rare occurrence, caused by participants temporarily ‘giving up’ due to frustration." [P32]
