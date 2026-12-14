# Anatomy: Playing with Delay: With Poor Timing Comes Poor Performance, and Experience Follows Suit (C-Conf-2018_delay-action-qoe)
## 1. Study type and thinking process
- Study type: user study (controlled behavioural lab experiment, one custom game), QoMEX 2018 conference paper, IEEE two-column format.
- Research questions / goals (verbatim, P4, a numbered list inside one sentence): "1) set the stage for isolated interactions in a controlled experimental environment"; "2) apply a wide and detailed range of delay"; "3) measure performance and QoE for the isolated game interaction across the range of delay"; "4) address the rarely explored relation between QoE and performance"; "5) investigate whether individual factors related to experience with temporal processes translate not only to performance on temporal tasks [12], but also to QoE." P5 restates them as a) correlations of QoE and performance with delay, b) correlations with individual factors.
- Motivation chain:
  - Context: every interactive system has input-to-output delay, "from milliseconds for a local system to seconds for a networked system" [P2].
  - Known: QoE drops from 80-100 ms, agency degrades above about 300 ms, games tolerate 60 to 1000 ms depending on genre [P3].
  - Problem: "several questions remain unanswered" [P4]; network studies ignore interface delay [P9].
  - Gap: isolated interaction, wide fine-grained delay range, QoE-performance relation, individual factors (musical and gaming experience) [P4].
  - This paper: a "controlled behavioural experiment" with a simple chase-and-catch game "Puck hunt" [P5, P19].
  - Approach: 51 participants, 11 delay levels (40 to 440 ms, inferred from 165 = 33 x 5) by 3 puck speeds, 5 repetitions, 33 periodic QoE ratings [P5, P20, P21].
  - Findings: performance and QoE both worsen with delay; MOS drops from about 140 ms; no link between performance sensitivity and QoE sensitivity; only musical experience helps performance [P6, P31, P33].
  - Implications: musical skill may transfer across temporal tasks; extend to other devices, VR, complex games [P37-P39].
- Design decisions with stated justification:
  - Study total interface delay | system and network delays "interact and overlap", so effect not cause | "we address total interface delay, focusing on the effect rather than the cause" [P1].
  - Simple target-selection game | isolate the fundamental action | "a game that isolates the fundamental action of selecting a moving target with a mouse" [P5].
  - Full randomisation of order | reduce learning | "In order to diminish learning effects, the experiment is fully randomised" [P20].
  - 30 s round cap | avoid frustration | "participants would not become overly frustrated when unable to catch the puck" [P21].
  - Median instead of mean for performance | truncation at 30 s skews means low | "The median was chosen rather than the mean because each trial had a maximum playing time of 30 seconds." [P26].
  - Visual rating scale | continuous responses | "presented visually; this allowed for continuous, rather than categorical, responses" [P21].
  - Seating with an empty seat between participants, forced breaks every 40 rounds [P22, P23]; no reason given.
- User study details:
  - IVs: added delay (about 40 ms minimum system time up to 440 ms, 11 levels inferred), puck speed (slow 550, medium 1100, fast 1550 pixels / s), plus individual factors measured by questionnaire (gaming skill self-rating 1-5, musical experience, digital art, mouse use).
  - DVs: performance = "the time it takes to target and catch the moving puck" (median of 5 repetitions); QoE = rated responsiveness of the previous round.
  - Design: fully within-subject, 5 repetitions per condition, 165 trials, order randomised per participant ("each participant plays through the same conditions and repetitions, but in different orders").
  - N = 51 (43 male, 8 female), age 20 to 36 (M=24, SD=3); recruited "by approaching people on the college grounds"; mostly students; no compensation stated.
  - Session: 30 to 60 minutes; on-line questionnaire first, then game; up to 5 participants at a time in a computer lab; Apple Mac mini; breaks every 40 rounds.
  - QoE scale: 5-point Likert drawn visually, "low" to "high"; prompt "Rate the quality of the responsiveness of the previous game round"; 33 ratings, one per condition, about every 5 rounds.
  - Practice rounds: none stated (participants were shown how to play). Exclusions: none stated.
- Analysis performed and order of presentation: (1) delay vs. performance, median time per delay and speed, trend lines (Fig 2, exponential increase referenced to [23]); (2) delay vs. QoE, MOS trend lines by speed (Fig 3); (3) variation for slowest speed, bar chart with 25th/75th percentile error bars (Fig 4); (4) per-participant regression slopes for performance and for opinion score, then a regression of one slope on the other (R2 = 0.02, F(1, 154) = 2.95, p = 0.09); (5) gaming-skill clusters (low 19, medium 17, high 16) with trend lines (Fig 5); (6) musical experience, Wilcoxon rank sum; (7) other factors summarised in one sentence. No tables of results.
- Claim scoping: hedged with "appears to", "may", "Possibly", "it seems that"; limits stated by naming "this particular set-up"; absence of professional musicians or gamers used to bound the null result; predictions framed as confirmed ("with our predictions") [P30]; null results reported without power discussion.
## 2. Section-by-section move map
### Abstract - purpose: whole study in one paragraph
- [P1] context claim: delays are everywhere | template: {Phenomenon} are ever-present in {task type}, such as {example}.
- [P1] consequence: perceptible and imperceptible delays harm QoE and performance | template: Unfortunately, {X} are likely to affect both {A} and {B}.
- [P1] this-paper statement: | template: This paper presents a {design} that explores the impact of {IV} on {DV}.
- [P1] framing decision: | template: Because {A} and {B} interact, we address {scope}, focusing on {focus} rather than {other}.
- [P1] method with N: | template: In the experiment, {N} participants played {game}, using {input} to {task}.
- [P1] conditions and measures: levels, 40 ms to 440 ms; performance and responsiveness.
- [P1] results: | template: In line with predictions, our analyses show {finding}. In contrast, {null}. Moreover, {null} with one exception.
### I Introduction - purpose: motivate, state gaps, preview results
- [P2] background definition: delay is never zero, defined in-line | template: {Term}, the time between {event A} (such as {ex}) and {event B} (such as {ex}), can affect {X}.
- [P3] literature burst: numeric thresholds with citations [1]-[11] | template: {Effect} as low as {n} ms can cause {outcome} [x], [y].
- [P4] gap and numbered goals | template: While previous studies have been helpful in {X}, several questions remain unanswered. In this work we set out to: 1) ..., 2) ...
- [P5] this-paper design summary with numbers: levels, speeds, N, rounds.
- [P6] preview of findings with thresholds (140 ms, 190 ms).
### II Related Work - purpose: organised by perspective, ends by positioning
- [P7] opener and sources of delay: system, device, network | template: {Time} is a crucial factor for how we {A} and how we {B}.
- [P8] (A Perception and sense of agency) two perspectives; thresholds | template: One is based on {concept}, which seeks to establish {question}.
- [P9] (B Performance) another perspective | template: Yet another perspective disregards {X} and seeks instead to evaluate {Y}.
- [P10] genre contrast: first person shooters 60 ms vs omnipresent games 1000 ms.
- [P11] other interaction: touch dragging degraded at 25 ms [16].
- [P12] synthesis of range 25-1000 ms and speculative implication | template: In other words, it may well be that {claim}.
- [P13] (C QoE) findings by genre and skill; ends "Thus, QoE may not be solely dependent on external factors".
- [P14] (D Individual factors) musicians, gamers, open question "It is still unknown whether this applies to interactive tasks on a computer."
- [P15] (E Bringing it together) positioning against own prior work [6], [18]: "we progress from perception ... and extend our focus".
### III Method - purpose: design, participants, procedure
- [P16] overview: "we designed and ran a behavioural experiment" with reason clause.
- [P17] (A Participants) recruitment, counts, M and SD, vision, handedness.
- [P18] (B Questionnaire) background variables listed in one sentence.
- [P19] (C Game design) game name, goal, pointer to Fig 1.
- [P20] mechanics, delay range, speeds, repetitions, 165 trials, Table I, randomisation.
- [P21] round cap, rating prompt and scale, definitions of the two measures.
- [P22] (D Equipment and procedure) lab, seating, consent, questionnaire.
- [P23] game instructions, adjustments, breaks.
- [P24] duration (one sentence paragraph).
### IV Results and Discussions - purpose: combined results and interpretation
- [P25] scope: relates to companion paper on performance [23]; this paper centres on QoE.
- [P26] (A delay on performance) data handling: median, truncation, 42% did not catch the puck.
- [P27] (truncated in extraction) performance by speed, exponential [23]; "At the slowest puck speed, participants are only slightly affected by delay".
- [P28] (B delay on QoE) bridge, Fig 3, two explanations for scores in 2-4, cites own prior work, Fig 4 forward reference.
- [P29] surprising null: speed has little effect on QoE, contrast with [5].
- [P30] Fig 4 reading: skew, threshold at 140 ms, agreement with predictions.
- [P31] performance-QoE relation via slopes, regression, interpretation, expectation not met.
- [P32] (C individual factors) skill clusters, Fig 5, contradicts [12], [17] "somewhat".
- [P33] musical experience, Wilcoxon, hedged interpretation, consistent with [19], [21], [22].
- [P34] remaining factors, one sentence, null.
### V Conclusions and Future Work - purpose: recap, surprise, limits, next steps
- [P35] recap of design and two main findings, parallel structure "The more delayed the cursor, the ...".
- [P36] puck speed effect on performance not QoE.
- [P37] individual factors null; anecdote about gamers' expectations; music as possible transfer.
- [P38] boundary: no professional musicians or gamers; research direction.
- [P39] future work: other devices, VR, complex games.
## 3. Signature phrasing (verbatim)
### section openers
- "Delays are ever-present in interactive tasks, such as controlling a cursor with a mouse." [P1]
- "Application responses to user input are never instantaneous" [P2]
- "Time is a crucial factor for how we perform with and how we experience interactive applications." [P7]
- "Games are far from the only temporally dependent interactions users engage in with digital technology." [P11]
- "Noticeably delayed responses are not always a bad thing." [P15]
- "We recruited a total of 51 volunteers by approaching people on the college grounds." [P17]
- "this paper focuses on quality of experience, measured by opinion scores on the responsiveness of the game." [P25]
### paragraph openers
- "While previous studies have been helpful in better understanding the effects of delay in interactive applications, several questions remain unanswered." [P4]
- "Thus, we conducted a controlled behavioural experiment to investigate the impact of delay on play performance and QoE" [P5]
- "Our analyses point to an increasingly detrimental effect on performance and QoE with higher delay values." [P6]
- "Yet another perspective disregards the plasticity of the perceptual system" [P9]
- "Surprisingly, there is little difference between the perceived responsiveness for the three puck speeds" [P29]
- "On the other hand, although the opinion scores of our musically experienced participants did not differ from the others, they did perform better." [P33]
- "Another fruitful pursuit would be to apply the controlled experimental setting of this study to similar settings, using other input devices." [P39]
### transitions
- "However, simply being able to perceive a delay is not the equivalent of the delay interfering with the interaction." [P8]
- "Moreover, they all demonstrate how interface delays can lead to deteriorating performance." [P12]
- "Having found that delay affects the objective ability to play the game, we explored the effect on perceived responsiveness." [P28]
- "Looking closer, Figure 4 examines the data, focusing on variation, for the slowest puck speed." [P30]
- "Taking one step further, we looked at the co-variation between objective performance scores and subjective experience scores" [P35]
- "Thus, QoE may not be solely dependent on external factors, but also on internal factors, such as skill." [P13]
### introducing figures and tables
- "The basic game design is illustrated in figure 1." [P19]
- "see Table I for a full overview" [P20]
- "Figure 3 shows the median opinion score versus total delay, with trend lines for each puck speed." [P28]
- "Figure 5 shows the mean opinion score versus total delay with trend lines for skill level." [P32]
- "The bar chart shows mean opinion scores, plotted across the range of delay, with error bars for the 25th and 75th percentiles." [P30]
### reporting results and numbers
- "The graph shows that the opinion scores decrease with increasing delay, as expected." [P28]
- "mean opinion scores begin to decrease around 140 ms, and significantly so at 190 ms" [P6]
- "42% of participants were not able to catch the puck within 30 seconds" [P26]
- "The trend lines overlap, indicating that perceived responsiveness with delay is independent of skill level." [P32]
- "At the slowest puck speed, participants are only slightly affected by delay, while at the higher speeds, the effect is much more pronounced." [P27]
- "In line with earlier work [1], [2], [4], and with our predictions, we see that delay does have an adverse effect on QoE." [P30]
### statistical reporting
- "a nonsignificant relation (R2 = 0.02, F(1, 154) = 2.95, p = 0.09)" [P31]
- "(Wilcoxon rank sum, W = 404, p-value = 0.0111)" [P33]
- "with ages ranging from 20 to 36 years (M=24, SD=3)" [P17]
- "no statistically significant contributions to game performance were found" [P34]
### describing the game and system
- "We designed and developed the game ”Puck hunt” as a direct, engaging and highly time-dependent human-computer interaction." [P19]
- "The puck moves around in a confined space, bouncing off the walls in accordance with the laws of physics." [P20]
- "Specifically, upon completion of a round, participants would be presented with the text “Rate the quality of the responsiveness of the previous game round”." [P21]
### describing procedure, participants, hardware
- "We invited participants into a computer lab, where they were seated in front of an Apple Mac mini2." [P22]
- "Participants played the game at their own pace, with forced breaks introduced every 40 rounds." [P23]
- "In order to diminish learning effects, the experiment is fully randomised" [P20]
- "Forty-one participants classified themselves as right-handed, 8 as left-handed, and 2 as equally capable with both hands." [P17]
### citing prior work
- "Lee and colleagues measured more fEMG acitivity with increasing delay values" [P13]
- "Earlier studies demonstrate that perceptible delay makes it difficult to operate a controller [14]" [P9]
- "In our earlier work we have observed large individual differences in temporal discrimination [6]" [P28]
- "Building on earlier work that concentrated on player performance (the time to catch the puck) [23]" [P25]
### hedging and limiting
- "In other words, it may well be that user performance on an interactive task is adversely affected" [P12]
- "Possibly, these participants represent less temporally sensitive individuals" [P28]
- "We see two possible explanations for this." [P28]
- "this result sheds just a little light on transferable skills" [P33]
### limitations
- "For this particular set-up, that was not the case." [P31]
- "Among our participants, we had no professional musicians or computer gamers." [P38]
- "While there may be no difference among people of ordinary skill, the very best could still demonstrate an increased ability" [P38]
### future work
- "Furthermore, extending this work to more complex games, while preserving the experimental control and the measure of precise interface delay" [P39]
- "The role of experience and talent in time-dependent interactions is an interesting pursuit" [P38]
### conclusion closers
- "This may reflect a skill-set that translates from one type of temporal interaction to another" [P37]
- "On the other hand, target speed has little or no effect on QoE." [P36]
- "The more delayed the cursor, the longer it took to catch the moving target, a bouncing puck." [P35]
### abstract sentences
- "This paper presents a controlled behavioural experiment that explores the impact of delay on interactions with motor inputs and visual outputs." [P1]
- "Because system and network delays interact and overlap, we address total interface delay, focusing on the effect rather than the cause." [P1]
- "In line with predictions, our analyses show a negative relation between delay and quality of experience, along with deteriorating performance." [P1]
## 4. Figures and tables
- Fig. 1 | III.C Game design | screenshot-style illustration of the game | puck, cursor, play area | "Fig. 1. Illustration of the experiment game in progress." fragment, final period | "The basic game design is illustrated in figure 1." | reference in the same paragraph as the game goal, figure on page 3.
- Table I | III.C | design table | delay levels, speed levels, repetitions, trials (165) | all-caps IEEE caption, two sentences, final period: "THE EXPERIMENT WAS FULLY RANDOMISED, SO THAT THE ORDER OF THE 165 TRIALS DIFFERED BETWEEN PARTICIPANTS." | "see Table I for a full overview" | parenthetical, after text mentions trials, placed on page 4.
- Fig. 2 | IV.A | line plot with fitted curves | x total delay, y median time to catch puck, three lines for puck speed | "Fig. 2. Median time to catch puck by delay and movement speed." fragment, final period | "Figure 2 shows median performance scores plotted against total delay (local delay plus added delay)." | read in two sentences: lines, then curvature ("trend line curvatures indicate that difficulty increases with delay"); text before the figure in extraction.
- Fig. 3 | IV.B | line plot with trend lines | x total delay, y median/mean opinion score, lines by puck speed | "Fig. 3. Mean opinion scores for perceived responsiveness with trend lines for puck speed." | "Figure 3 shows the median opinion score versus total delay, with trend lines for each puck speed." | introduced then read in the next sentence "The graph shows that the opinion scores decrease with increasing delay, as expected." Caption says "Mean", text says "median" (inconsistent).
- Fig. 4 | IV.B | bar chart with error bars | x delay, y MOS, slowest speed only, bars 25th and 75th percentiles | "Fig. 4. Mean opinion scores for the slowest speed, error bars represent 25th and 75th percentiles." comma-spliced second clause, final period | "Figure 4 shows that some participants do rate the minimum delay conditions as highly responsive." and "Looking closer, Figure 4 examines the data" | first mentioned forward at P28, described fully at P30.
- Fig. 5 | IV.C | line plot, trend lines | x total delay, y MOS, lines for low/medium/high gaming skill | "Fig. 5. Mean opinion scores for perceived responsiveness with trend lines for gaming experience." | "Figure 5 shows the mean opinion score versus total delay with trend lines for skill level." | read at once: "The trend lines overlap, indicating ..."
- No results tables; no statistical table; all statistics in prose.
## 5. Numbers, units and statistics conventions
- Units: spaced and abbreviated, "40 ms", "80-100 ms", "550 pixels / s" (spaces around the slash), "30 seconds" spelled in prose, "30 to 60 minutes", "20 to 36 years". Ranges with hyphen ("80-100 ms", "rating 1-3") and with "from ... to" ("from approximately 40 ms1 to 440 ms").
- Counts: digits for N ("51 volunteers", "43 male and 8 female"), spelled when sentence-initial ("Forty-one participants classified themselves..."), mixed digits after ("8 as left-handed").
- Descriptives: "(M=24, SD=3)" with no spaces around equals; no CIs reported anywhere.
- Test format: "(R2 = 0.02, F(1, 154) = 2.95, p = 0.09)"; "(Wilcoxon rank sum, W = 404, p-value = 0.0111)" with "p-value" wording and exact p.
- Effect sizes: none reported beyond R2; no correction for multiple comparisons.
- Significance wording: "nonsignificant relation", "significantly so at 190 ms", "no statistically significant contributions"; thresholds described as where MOS "begin to decrease around 140 ms".
- Percentages: "42%" attached to the symbol. Percentiles "25th and 75th percentiles".
- Decimals sparse; numbers mainly appear in the intro and method; the results prose carries few numbers (values are read from figures).
- Terms: "mean opinion scores" (MOS spelled out), "QoE" defined at first use, "total delay (local delay plus added delay)".
## 6. Notable absences (things this paper never does)
- No numbered contributions list and no roadmap paragraph at the end of the introduction (numbered goals only inside one sentence).
- No Limitations section; limits appear inside discussion and conclusion.
- No separate Discussion section (results and discussion merged).
- No effect sizes, confidence intervals, or multiple-comparison corrections.
- No participant compensation, ethics approval, practice rounds, or exclusions stated.
- No tables of results, no data-summary table of means.
- No first-person "I"; no direct address to the reader; no exclamation or rhetorical question.
- No hypothesis list; predictions are only mentioned afterwards ("with our predictions").
- No exact delay hardware measurement detail in the main text (only a footnote marker on 40 ms).
- No definition of the stats test choice (why Wilcoxon, why regression).
- No numbered subsection labels for contributions or hypotheses.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a broad truth about the phenomenon ("Delays are ever-present in ...") and then state "This paper presents a ..." in the third sentence.
2. Use the person noun "participants" throughout (never "players" as the subject of method sentences); "users" in general claims.
3. State goals in the introduction as a single sentence with an inline numbered list "1) ..., 2) ..., 5) ...", after "In this work we set out to:".
4. Organise related work as lettered subsections named by perspective (Perception, Performance, QoE, Individual factors) and close with a "Bringing it together" subsection that positions the study against the authors' own prior studies.
5. In related work use present perfect and present tense ("Earlier studies demonstrate", "Work in this field have found"), with numeric thresholds and bracket citations such as [6]-[8], [9], [10].
6. Describe the method with "we designed and developed" or "we created", then the game goal, then the randomisation and the number of trials with the arithmetic ("5 repetitions ... a total of 165 trials").
7. Report participants as "We recruited a total of N volunteers by ..." followed by counts and "(M=24, SD=3)".
8. Introduce each figure with "Figure N shows {y} versus {x}, with trend lines for {grouping}." and read it immediately in the next sentence ("The graph shows that ... as expected.").
9. Caption figures as a fragment beginning with the plotted quantity ("Median time to catch puck by delay and movement speed.") with "Fig. N." prefix and a final period.
10. Combine results and discussion in one section titled "Results and Discussions" with subsections "Influence of delay on ..." and "Relation between delay and individual factors".
11. Hedge interpretations with "appears to", "it may well be", "Possibly,", "We see two possible explanations", and report null results plainly ("no statistically significant contributions ... were found").
12. Close with a four-part conclusion: recap in parallel form ("The more delayed the cursor, the ..."), speed or secondary effect, surprise about individual factors, then future work starting "Another fruitful pursuit would be to ..." with devices and VR named.
