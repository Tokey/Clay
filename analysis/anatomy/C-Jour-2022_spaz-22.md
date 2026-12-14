# Anatomy: Spaz! The Effects of Local Latency on Player Actions in an Desktop-based Exergame (C-Jour-2022_spaz-22)
## 1. Study type and thinking process
- Study type: user study (controlled lab experiment with a custom-built exergame; IEEE Transactions on Games, 2022). Also a small measurement study (system base latency via Kinect).
- Research questions / goals: one RQ stated in the intro, verbatim: "This raises the research question: how does local latency impact player performance and experience in exergaming?" [P5]
  - Stated aim [P8]: "The aim of the present study is to analyze the effects of local latency on an actively moving user in the context of an exergame."
  - Discussion restates the aim [P41]: "The aim of our study was to determine acceptable local latencies in the context of exergaming"
  - Hypothesis (one, directional, inferred from P18): "we expect our latency manipulation will have a measurable negative impact on the players' self-reported flow state."
  - No numbered RQs, no contribution list, no H1/H2 labels.
- Motivation chain:
  - Context: games are a health tool; exergames add physical activity [P2].
  - Problem: network latency is falling, local latency may be rising (wireless peripherals, displays, motion sensors) [P4]; Move 115 ms, Kinect 218 ms [P5].
  - Gap: prior latency work used entertainment games with mouse/keyboard; none used motion-sensing input [P6]; moving users process visual input less well, so effects may differ [P7].
  - This paper: custom exergame Spaz! on Kinect, artificial latency added in six blocks [P8].
  - Approach: reaction time for performance; flow, IMI subscales and four latency items for QoE [P8, P24].
  - Findings: S-shaped performance curve, inflection at 407 ms; flow and ratings cross the neutral point around 350-412 ms [P34, P39, P42].
  - Implications: "a latency target budget of no more than 300 ms total for exergame developers" [P52]; exergames more tolerant than first-person shooters, like third-person games [P43, P45].
- Design decisions with stated justification:
  - Custom Unity exergame | control over latency and game parameters | "a custom-made exergame (‘Spaz!’) was programmed using Unity" [P20]
  - Players stay on a taped line | keep silhouette size constant | "so their onscreen silhouettes would remain approximately the same size" [P20]
  - Target velocity uniform 0.128-0.642 m/s | balanced difficulty | "These boundaries were determined while piloting the game with no added latency" [P21]
  - Hold target 500 ms | accuracy and steadiness | "to encourage participants to be accurate and steady" [P21]
  - Reaction time minus 500 ms hold minus trial latency [P22] | isolates the player's own response | (stated as definition, no quote of reason)
  - Latency drawn from per-block uniform ranges, block order counterbalanced | cover a latency range | "These ranges were determined based on a pilot run of the experiment." [P23]
  - Visual analogue scales instead of Likert | linear data | "This approach does away with some of the typical problems with labeled Likert scales" [P24]
  - Drop last three Flow Short Scale items | perceived importance not needed | "The last three items on the scale (measuring perceived importance) were dropped" [P24]
  - Quantile regression, conditional median | skewed reaction times | "does not make assumptions about the distribution of the residuals" [P33]
  - Block-level ANOVA on E(latency) | compare blocks as discrete levels | "To investigate block-wise differences" [P35]
  - Normalize ratings to 0-1 | common scale for plots | "ratings and subscale sum scores were normalized" [P24]
- User study details:
  - IV: trial latency (continuous, artificial latency sampled uniformly per trial in each block) plus base latency 121.38 ms; six blocks A-F, expected latencies E(latency) 162, 245, 328, 412, 495, 578 ms [P35]. Within-subjects.
  - DVs performance: reaction time per trial (ms) [P22]. Score shown on screen (not analyzed).
  - DVs QoE: Flow Short Scale (10 items), latency awareness, adaptability, efficiency, disturbance (single items, anchored VAS), IMI interest/enjoyment and perceived competence [P24].
  - Counterbalancing: "The order of the experiment blocks was counterbalanced." [P23] (method not named).
  - N: 37, 23 female, mean age 28.19 (SD 6.09); 28 played games daily at least sometimes; 3 never; activity 16 high, 19 moderate, 2 low [P19].
  - Recruitment: not described. Compensation: "a small remuneration for their time" [P31]. No session length given. No exclusions stated.
  - Hardware: Samsung UE55D6750 TV at 1.8 m, Kinect for Xbox One behind players, Unity [P20].
  - Practice: one block of 10 trials, no added latency; then six blocks of 40 trials [P23].
  - Questionnaire after each block; scales are VAS anchored, normalized 0-1; neutral point 0.5 [P24, P39].
  - Deception: goal of experiment withheld until after play [P31].
- Analysis performed and order: descriptives in table II and CDF (fig. 3) -> quantile regression with polynomial terms up to 4th degree, F-test model comparison (table I, fig. 4) -> inflection point formula -> one-way RM ANOVA on median RT with Greenhouse-Geisser and pairwise t-tests with Holm -> flow RM ANOVA (fig. 5) -> four latency ratings (fig. 6) -> IMI subscales. Performance first, QoE second.
- Claim scoping: results hedged with "suggest", "appear", "can be expected", "perhaps"; four enumerated limitations ("Using a custom-made exergame imposed some limitations", Second, Third, Fourth); explicit warning about elderly populations; generalization argued across genres ("Relative to the spectrum of game genres, our results suggest ...") [P43].

## 2. Section-by-section move map
Note: the text extraction mislabels headings. Real structure from the roadmap [P9]: I Introduction, II Related Work (A Exergames, B Effects of Latency, C Measuring player experience), III Methodology (A Participants, B Stimulus material and apparatus, C Local Latency Measurements, D Procedure), IV Results (A Performance, B Quality of Experience), V Discussion, VI Conclusion. Headings for II, III, IV are inferred.
### Abstract - purpose: motivate, state method, give headline finding
[P1] context claim: technology trend | template: {Technological trend} has {decreased X} while simultaneously {increasing Y}.
[P1] significance: why the problem hits this domain | template: This may impact {domain}--{definition}--the most since {reason}.
[P1] paper statement: what the study is | template: This paper presents a study using {system} that controls for {IV} and measures {DVs}.
[P1] result: N-person study findings | template: Analysis of the results from a {N}-person user study shows that while {A degrades}, {B is tolerant}.
[P1] implication: key threshold | template: Our data point towards a crucial tipping point at {IV} values of approximately {number}.
### I Introduction - purpose: motivate local latency in exergames and state the study
[P2] context: games and health | template: {Games} are becoming a tool for {benefit} [cite].
[P3] hook and definition: imagined scenario, then latency defined with two sources | template: However, imagine {scenario}. ... this phenomenon is known as {term}--that is, {definition}.
[P4] trend: network latency falling, local latency rising | template: Whereas {old view}, {other} was viewed as {contrast}. Consequently, ...
[P5] evidence and RQ: concrete latency numbers then research question | template: This raises the research question: {question}?
[P6] gap: prior work covers other games/inputs | template: Prior research on {topic} has largely dealt with {X} [cites], which ... do not {Y}.
[P7] counterargument: why generalizing from other work is risky | template: While it is inviting to assume that {A}, such an approach would disregard {B}.
[P8] aim, approach, measures, flow definition | template: The aim of the present study is to {verb}. To this end, we conducted {experiment}.
[P9] roadmap (one sentence, semicolon-joined) | template: The rest of this paper is organized as follows: Section II {verb}; Section III {verb}; ...
### II-A Exergames - purpose: define exergames, show health benefits
[P10] definition and subgenres | template: An {term} is {definition}. As such, ... a) ...; b) ...; and c) ...
[P11] prior work summaries (past tense) | template: {Author} [cite] showed {finding}. However, since {caveat}, they concluded {conclusion}.
[P12] positioning (one sentence) | template: Our work builds upon {prior work} by studying {specific contribution}.
### II-B Effects of Latency - purpose: top-down vs bottom-up taxonomy, closest studies
[P13] framing sentence | template: Broadly, there {are} two different approaches to {research}: {A} and {B}.
[P14] "a) Top-down" definition, limitation | template: {Label}: {Definition}. However, {limitation}. Moreover, {limitation}.
[P15] "b) Bottom-up" definition, promise, gap, ideal | template: However, such studies have not focused on {X} nor have they focused on {Y}.
[P16] closest studies in present tense, then positioning | template: {Author} et al. [n] study {topic} ... They find {result}. Our results provide complementary measurements ...
### II-C Measuring player experience - purpose: justify flow
[P17] define flow, usage in games/exergames, link to "the zone" | template: The construct of {X} is often used to measure {Y} [cite].
[P18] components and hypothesis | template: As such, we expect {manipulation} will have {predicted effect}.
### III-A Participants - purpose: sample description
[P19] sample sentence block: N, gender, age, gaming, activity | template: {Number-word} people participated in this study, of which {n} were female.
### III-B Stimulus material and apparatus - purpose: describe game, hardware, trial logic, measures
[P20] apparatus and room layout | template: For the purpose of this experiment, a custom-made {system} was programmed using {tool} (fig. 1).
[P21] game goal, target motion, parameter justification | template: The goal of the game was to {verb} {object} by {action}.
[P22] DV definition (reaction time formula) and scoring | template: For each trial, the game recorded {DV} as {definition}, minus {correction}.
[P23] block structure, latency sampling, counterbalancing | template: The game was divided into {k} practice block ({n} trials) and {m} experiment blocks.
[P24] survey: scales, items, VAS justification, normalization (opening of the paragraph is truncated in the text) | template: First, the survey gauged for {A} ("{item}"), {B} ("{item}"). ... Next, we measured {C}, for which we used {scale} [cite].
### III-C Local Latency Measurements - purpose: review latency measurement methods then report this system's base latency
[P25] prior method 1 (past/present mix) | template: {Authors} measured {X} in {sample} [cite]. Using {tool}, they {procedure}.
[P26] prior method 2 | template: In order to overcome {shortcomings}, {Authors} [n] propose {method}.
[P27] prior method 3 with numbers | template: {Authors} [n] present an alternate methodology ... Measurements across {n} ... show ...
[P28] prior method 4 | template: {Authors} [n] adapt the system to {change}, measuring {target}.
[P29] gap (one sentence) | template: While providing {methods}, none of the above studies measured {X} for {Y}.
[P30] own measurement and consequence for trial latency range | template: In our study, we measured our system's base latency as follows.
### III-D Procedure - purpose: run order
[P31] sequential steps with "Next", "Then", "Finally" | template: Participants were given {X}. ... Next, ... Then, ... Finally, we explained {goal}.
### IV-A Performance - purpose: reaction time results
[P32] data description with fig. 3 and table II, skew, outliers | template: Figure 3 depicts {chart} of {DV} for all users, clustered by {factor}.
[P33] modeling choice with stepwise procedure | template: We mitigated this {problem} by fitting {data} with {model}. Specifically, our approach consisted of the following steps. First, ... We then ...
[P34] best model, inflection point | template: The model showing the best fit was expressed by {form} (see table I and fig. 4).
[P35] equation, ANOVA setup, level labels | template: To investigate {X}, we conducted an additional {test} on {DV}.
[P36] ANOVA result, sphericity, follow-up | template: Mauchly's test indicated that the assumption of sphericity had been violated (W = {x}, p = {y}), therefore ...
### IV-B Quality of Experience - purpose: flow and rating results
[P37] framing | template: We explored the impact of {IV} on {DV} by exploring {data}.
[P38] flow, then four ratings; sequence First / Next | template: First, we examined the effect of {IV} on {DV} (fig. 5). We did so using {test}.
[P39] one-sentence pattern observation (fig. 6) | template: Interestingly, each of these ratings followed a {pattern}, crossing the neutral point (fig. 6) from {level} on.
[P40] IMI results | template: Finally, we analyzed {DV}, using {test}.
### V Discussion - purpose: summarize, compare genres, VR, limitations, future work
[P41] restatement of motivation and study | template: The aim of our study was to {determine}. We conducted a {N}-person user study where ...
[P42] main finding narrative with thresholds | template: As expected, an increase in {IV} causes {DV} to {verb}.
[P43] comparison to first-person shooters and RTS | template: Relative to the spectrum of {X}, our results suggest that {Y} are less susceptible to {Z} than {W}.
[P44] one-sentence contrast | template: The opposite is true for {our system}, in which {property}.
[P45] comparison to third-person games, explanation | template: The effects of {IV} on {system} are perhaps most similar to {class}.
[P46] VR comparison, First / Second / Third and finally | template: Recent studies suggest that {X} are more stringent when {Y}.
[P47] limitation 1 (custom game parameters) | template: Using a {custom system} imposed some limitations.
[P48] limitation 2 (rudimentary game) | template: Second, our exergame was {description} in many respects.
[P49] limitation 3 (offline) plus supporting recent study | template: Third, the game was played {condition}. ... However, results from a recent study support our findings [n].
[P50] limitation 4 (young sample) | template: We must be cautious in generalizing our present findings to {population} without additional testing.
[P51] defense and future work | template: Still, we argue that {our instance} offers {value}. Future work could {broaden}.
### VI Conclusion - purpose: summarize results and design recommendation
[P52] single paragraph: results, QoE results, recommended budget, comparison to genres | template: Results from our {N}-person user study show {finding}. These bounds suggest {recommendation}.

## 3. Signature phrasing (verbatim quotes)
### section openers
- "Technological advancement has decreased network latencies while simultaneously increasing local latencies." [P1]
- "Exergames—computer games that incorporate exercise into the game—have the potential to promote health" [P2]
- "Broadly, there two different approaches to research in understanding the impact of latency on computer games: top-down and bottom up." [P13]
- "We analyzed player performance by modelling the impact of latency on players’ reaction times." [P32]
- "We explored the impact of latency on the player’s Quality of Experience by exploring the post-block survey data." [P37]
- "Thirty-seven people participated in this study, of which twenty-three were female." [P19]
### paragraph openers
- "However, imagine playing tennis where your body only responds to commands from your brain after a noticeable delay." [P3]
- "Whereas local latency was often seen as a mere shortcoming in the computer’s processing power" [P4]
- "Many exergames rely on motion-sensing interfaces that are specifically developed to quantify physical movement" [P5]
- "Prior research on the effects of latency on games has largely dealt with commercial entertainment games [11–15]" [P6]
- "Second, our exergame was rudimentary in many respects." [P48]
- "At present, a new generation of games and experiences is still fighting its way to the mainstream" [P46]
### transitions
- "To this end, we conducted an experiment in which participants played a custom-made exergame called Spaz!" [P8]
- "As such, we expect our latency manipulation will have a measurable negative impact on the players’ self-reported flow state." [P18]
- "Furthermore, the largest impact of latency—that is, the latency value where the change in reaction time is the steepest" [P34]
- "Next, we analyzed ratings for latency awareness, sense of adaptability, sense of efficiency, and disturbance" [P38]
- "Finally, we analyzed the sum scores for the IMI subscales interest and enjoyment and perceived competence" [P40]
### introducing figures/tables
- "Aggregated statistics are given in table II." [P32]
- "Figure 3 depicts a cumulative distribution graph of the reaction times for all users, clustered by latency block" [P32]
- "The x-axis is the user reaction time (in milliseconds) and the y-axis is the cumulative distribution." [P32]
- "First, we examined the effect of increased latency on the flow scores (fig. 5)." [P38]
- "(i.e., reactiontime ∼latency +latency2 +latency3; see table I and fig. 4)" [P34]
### reporting results and numbers
- "About 5% of the reaction time values are off the graph to the right." [P32]
- "Maximum reaction times (not shown since they are above the x-axis range) are about 20 seconds for blocks A, B, and C" [P32]
- "occurs at 407 ms" [P34]
- "Over all experiment blocks and sessions, system latency averaged 121.38 milliseconds (SD 7.86)" [P30]
- "Interestingly, each of these ratings followed a similar, quasilinear pattern, crossing the neutral point (fig. 6) from the 412 ms condition on." [P39]
- "Similarly, latency degrades player quality of experience, most sharply around 350 ms where positive player flow drops by about 50%." [P52]
### statistical reporting
- "Mauchly’s test indicated that the assumption of sphericity had been violated (W = 0.334, p = .001)" [P36]
- "The effect of latency was significant (F(5, 180) = 26.83, p < 0.001)." [P38]
- "(t(36) = 3.28, p = 0.02)" [P38]
- "latency awareness and disturbance increased with latency (F(5, 180) = 55.81, p < .001, η2 = 0.45" [P38]
- "However, the effect did not survive Holm’s correction for multiple comparisons [57]." [P36]
- "We mitigated this skewness problem by fitting the reaction time data with quantile regression models, using the conditional median (τ = 0.5)." [P33]
### describing the game/system
- "The goal of the game was to ‘grab’ moving targets by covering the target with the hand of the silhouette." [P21]
- "The silhouette was captured by a Microsoft Kinect for Xbox One, which was positioned behind the players." [P20]
- "The game was divided into one practice block (10 trials) and six experiment blocks (40 trials each)." [P23]
### describing procedure/participants/hardware
- "Their mean age was 28.19 years (SD 6.09)." [P19]
- "The screen was positioned 1.8 m in front of the participants." [P20]
- "Finally, we explained the goal of the experiment to the participants and each was given a small remuneration for their time." [P31]
- "The order of the experiment blocks was counterbalanced." [P23]
### citing prior work
- "Wang and Perry [2] showed an increase in heart rate, oxygen rate and respiratory rate in 7-10 year olds" [P11]
- "Casiez et al. [54] present an alternate methodology for measuring local latency" [P27]
- "They find latencies above 69 ms affect the time to reach an object, but agency or presence is resilient up to 250 ms." [P16]
- "none of the above studies measured local latencies for a motion sensing input device, such as the Microsoft Kinect." [P29]
### hedging/limiting
- "Visual inspection of the model suggests that the impact of latency becomes especially noticeable starting from the 250 ms mark." [P34]
- "This latency tolerance similarity may be at least partially explained by the indirect nature of the interaction" [P45]
- "More fleshedout games may be more intrinsically captivating, potentially affecting the player’s tolerance for latency." [P48]
### limitations
- "Using a custom-made exergame imposed some limitations." [P47]
- "Third, the game was played offline without any networking to a server or other players." [P49]
- "We must be cautious in generalizing our present findings to elderly or clinical populations without additional testing." [P50]
### future work
- "Future work could broaden these results in several ways." [P51]
- "Follow-up studies could also explore the role of the input device" [P51]
- "Finally, it may be interesting to investigate the impact of the medium" [P51]
### conclusion closers
- "These bounds suggest a latency target budget of no more than 300 ms total for exergame developers" [P52]
- "These effects are relatively forgiving compared to traditional first-person computer games" [P52]
### abstract sentences
- "This paper presents a study using a custom desktop-based exergame that controls for local latency and measures player performance and Quality of Experience (QoE)." [P1] (24 words from "This paper")
- "Our data point towards a crucial tipping point at latency values of approximately 400 milliseconds." [P1]

## 4. Figures and tables
Fig. 1 | III-B | photograph of participant playing | (photo, no variables) | fragment, final period: "Fig. 1. Participant playing ‘Spaz!’." | "(fig. 1)" in parentheses mid-sentence [P20] | after first reference, same page
Fig. 2 | III-B | experiment design diagram (blocks with latency ranges) | six blocks and their uniform latency ranges | two-word fragment, final period: "Fig. 2. Experiment design." | "(fig. 2)" [P23, P30] | after P20 reference
Fig. 3 | IV-A | cumulative distribution (CDF) lines | x reaction time ms, y cumulative proportion, one line per latency block | noun phrase, final period: "Fig. 3. Cumulative distribution of reaction time data for each latency block (minimum added latency)." | "Figure 3 depicts a cumulative distribution graph of the reaction times for all users" [P32] | after the paragraph that cites it
Table I | IV-A | table of model-building steps | models and F-test comparisons | ALL CAPS title, no period: "TABLE I QUANTILE REGRESSION MODELLING STEPS." (caption as extracted) | "see table I and fig. 4" [P34] | referenced after fig. 3
Fig. 4 | IV-A | scatter plus fitted cubic curve plus dashed vertical line | x trial latency ms, y reaction time ms; orange dots = median RT per condition, blue solid = polynomial fit, pink dashed = inflection point (407 ms) | key-style legend in the caption, hyphen-separated: "dots - median reaction time per condition; solid - polynomial fit; dashed - latency value ..." with final period | "(see table I and fig. 4)" [P34] | cited in P34 after P32-33
Table II | IV-A | table of reaction time statistics | per block, ms | ALL CAPS: "TABLE II REACTION TIME STATISTICS (MS)" | "Aggregated statistics are given in table II." [P32] | cited first of all figures in IV-A
Fig. 5 | IV-B | point plot with error whiskers | x E(latency) blocks, y normalized mean flow; whiskers 95% CI; dashed horizontal = neutral | sentence-like fragment with key: "Mean flow ratings per condition (normalized). Whiskers - 95% confidence intervals; dashed horizontal - neutral flow rating." | "First, we examined the effect of increased latency on the flow scores (fig. 5)." [P38] | immediately after reference
Fig. 6 | IV-B | 3x2 small multiples of point plots with CI whiskers | each panel one rating (awareness, disturbance, efficiency, adaptability, interest & enjoyment, perceived competence), x E(latency) 162-578 with second top axis in latency ms, y 0-1 normalized, dashed neutral line, one pastel color per panel | "Mean ratings per condition for adaptability, awareness, ... (all ratings normalized). Whiskers - 95% confidence intervals; dashed horizontal - neutral rating." | "crossing the neutral point (fig. 6)" [P39] | cited after the ANOVA paragraph in P38

## 5. Numbers, units and statistics conventions
- Units: spaced, abbreviated "ms" and spelled "milliseconds" both appear: "407 ms" [P34], "121.38 milliseconds (SD 7.86)" [P30], "500 continuous milliseconds" [P21]. Others: "1.8 m", "0.128 m/s", "240 f/s" [P25]. Roughly 40 "ms" against 15 "milliseconds" in the text (rough).
- Figure/table references lowercase and parenthetical: "(fig. 1)", "see table I and fig. 4"; at sentence start "Figure 3 depicts".
- N spelled out at sentence start: "Thirty-seven people participated"; elsewhere "37-person user study" [P41, P52], "twenty-three were female".
- Descriptives: "Their mean age was 28.19 years (SD 6.09)." (SD without "=" and without M). Counts in parentheses: "(activity levels [46] were 16 high, 19 moderate, 2 low)".
- Decimals: 2 decimals for age and SD; 3 for ANOVA (12.901) and Mauchly W (0.334); p as ".001" or "0.001", mixed leading zero.
- Test format: "(F(5, 180) = 26.83, p < 0.001)"; "(t(36) = 3.28, p = 0.02)"; sphericity "(W = 0.334, p = .001)"; epsilon "(ϵ = 0.78 and ϵ = 0; 80, respectively)" (typographical glitch). p < .001 and p < 0.001 both used.
- Effect sizes: partial eta squared written "η2 = 0.45" appended after p; used in IV-B but not in the performance ANOVA [P36].
- Corrections: Greenhouse-Geisser (with fractional df "F(3.9, 140.52)"), Holm correction [57]; "all pcorrected < 0.05".
- Quantile regression: "(τ = 0.5)"; polynomial in prose with typed formula "reactiontime ∼latency +latency2 +latency3".
- Significance wording: "significant", "significantly affected", "did not survive Holm’s correction", no stars. Non-significant results rarely reported.
- Approximate values: "about 5%", "about 20 seconds", "nearly 100 seconds", "approximately 162 ms", "at about 400 ms".
- Numbers per results sentence: 2-5 inside statistic parentheses; descriptive sentences 0-2.
- Citations numeric in brackets, with ranges "[11–15, 30–32]" and page cites "[14, p.68]".

## 6. Notable absences (things this paper never does)
- No numbered research questions, hypotheses list, or contribution bullets.
- No separate Limitations or Future Work section; both live inside Discussion.
- No "M =" notation; means appear only for age, latency, and in figures.
- No effect size for the performance ANOVA; no Cohen's d or dz.
- No recruitment channel, session length, or exclusion criteria described.
- No explicit statement of ethics approval in the text provided.
- No table of questionnaire items; items quoted inline in prose.
- No "Related work" tense uniformity; no summary table of prior work.
- No participant quotes or qualitative comments; no open-ended questions.
- No pairwise performance table; no raw mean (SD) per block in prose (kept to table II).
- No heavy use of "we" in results (mostly passive and "analyzed").

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a technology-trend sentence using "while simultaneously", then "This paper presents a study using ..." and end with a threshold in milliseconds.
2. State exactly one research question in the introduction with the formula "This raises the research question: ...?"
3. Define key terms mid-sentence with an em dash: "latency—that is, the temporal delay between player input and its perceived effect."
4. End the introduction with the one-sentence roadmap "The rest of this paper is organized as follows: Section II ...; Section III ...".
5. Organize related work by a named taxonomy (top-down versus bottom-up, labelled "a)" and "b)") and use present tense for cited studies ("They find", "present", "propose").
6. Describe the study in the past passive ("was programmed using Unity", "was divided into"), give units spaced ("1.8 m"), and justify each parameter with "determined while piloting".
7. Introduce figures with lowercase parenthetical "(fig. 5)" or "Figure 3 depicts ..." and define axes inside the same paragraph: "The x-axis is ... and the y-axis is ...".
8. Report ANOVA as "(F(5, 180) = 26.83, p < 0.001)", add Mauchly and Greenhouse-Geisser when violated, and mention Holm correction; append "η2 = 0.45" for ratings.
9. Present results in the sequence First / Next / Finally, one measure per sentence block, with the neutral point as the reading anchor.
10. In the discussion, compare against genre classes (first-person shooters, real-time strategy, third-person) with citations, then VR, then limitations as "Using ... imposed some limitations. Second ... Third ... Fourth ...".
11. Hedge claims with "suggest", "perhaps", "can be expected", "may", and restrict generalization: "We must be cautious in generalizing ...".
12. Close with a single paragraph that gives the S-shaped curve, the QoE threshold, a numeric design budget ("no more than 300 ms total"), and a comparison to other genres; put future work earlier, in Discussion, as "Future work could ...".
