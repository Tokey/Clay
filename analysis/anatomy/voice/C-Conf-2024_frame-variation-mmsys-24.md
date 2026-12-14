# Voice: User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24)
claypool_lab | 2024 | Proceedings of the ACM Multimedia Systems Conference (MMSys)
Note: counts below are rough, from one reading. The text has a few extraction glitches (missing subsection headings, a "Strange Bridgade" typo), which I ignore.
## A. Section by section
### Abstract
- Moves in order: problem: games are rendered with inconsistent frame timing, worse in cloud streaming. Gap: earlier QoE models predict poorly for untested conditions. This paper: combines four user studies that differ in games, systems and jitter methods. Findings: how much jitter degrades QoE; interruption size matters, frequency does not. Payoff: the data set gives models for cloud and traditional games.
- Sentence shapes: opens "Computer games are often", "While previous studies have helped", "This paper combines results", "Analysis of the results shows", "The rich user study-based data set". Present tense, 5 sentences, "this paper" as actor, no "we", no digits ("four" is spelled out). Long sentences (30-45 words) with a trailing dash clause.
- Templates: "{Systems} are often {problem} ({term}), particularly in {context}." / "While previous studies have helped understand {X}, derived models have tended to be limited in {Y}." / "This paper combines results from {N} user studies that assess {X}, the studies differing in {A}, {B}, and {C}." / "Analysis of the results shows {finding}, and that {finding A} matter while {finding B} do not."
- Quotes: "Computer games are often rendered with inconsistent frame timing (frame jitter)" [P1]; "playout interruption sizes matter while interrupt frequencies do not" [P1]; "This paper combines results from four different user studies" [P1].
### Introduction
- Moves in order: P2 context: games are popular, frame rate matters, variation hurts, cloud streaming adds network variation, buffers must stay small. P3 prior work: video buffering equals interrupts; interaction type matters (3 groups of cites). P4 this paper: four studies, test beds, rounds, one QoE rating per round; combined data beat any single study; headline model claim. P5 value: three audiences in a (1)(2)(3) list. P6 roadmap: one sentence, semicolon-joined, with section numbers (it skips Section 5).
- Sentence shapes: "Computer games are one of" (statement of fact with a cite); "Generally, a higher frame rate yields" (hedged generalization); "However, a high average frame rate alone" (turn); "Unfortunately, smooth frame delivery is a challenge" (evaluative adverb); "This paper presents results from" (paper as actor); "We setup test beds that control" (we for design). Present tense, mostly active; "we" shows up once or twice; sentences 25-50 words; numbers are few; parentheses hold the (1)(2)(3) list.
- Templates: "{Context} is one of the world's most {adj} {noun}, with {statistic} [#]." / "However, a high {average} alone does not always ensure {quality} since {variation} can degrade {experience}." / "This paper presents results from {N} separate user studies that assess {outcome}, the studies differing in {A}, {B}, and {C}." / "A quantitative understanding and model of {X} can be helpful for: (1) {group}; (2) {group}; and (3) {group}."
- Quotes: "However, a high average frame rate alone does not always ensure good quality" [P2]; "Unfortunately, smooth frame delivery is a challenge faced by many game systems" [P2]; "combined the data sets provide a base for more powerful, generalizable models" [P4].
### Related work
- Moves in order: P7 section map: three areas with subsection numbers, plus a one-line summary of methods. P8 video streaming: three cited studies, one sentence each. P9 gap: they do not apply to games. P10 cloud game streaming: two studies. P11 gap: no frame jitter analysis or models. P12 frame rate and games: six studies in one long paragraph, ending with the closest work (Liu et al. [12]). P13 extension: "Our work extends...", with two differences.
- Sentence shapes: "Orosz et al. [21] investigate"; "Guan-Ming et al. [14] find"; "Rossi et al. [23] ran" (past); "They conducted a measurement study and find" (tense mix inside a sentence); "While these previous works"; "Most similar to our work, Liu et al. [12]". Cited author is the subject, present tense mostly (about 12 of 17 reporting verbs are present: investigate, find, show, demonstrate, propose, introduce). Each sentence has one cite, one finding, about 20-35 words. Each subsection ends with a short gap paragraph that opens "While these previous works".
- Templates: "{Author} [#] {find/show} {finding} in {setting}." / "While these previous works {examine X}, they do not {analyze Y} nor {produce Z}." / "Most similar to our work, {Author} [#] {do X} and {do Y}." / "Our work extends the above approaches by {doing X}, with analysis that {does Y}." / "Compared to {Author} [#], our analysis uses {difference}."
- Quotes: "Previous studies have examined the effects of jitter on users passively watching video streams" [P8]; "they do not directly analyze QoE and frame jitter nor produce models of the same" [P11]; "Our work extends the above approaches" [P13].
### Methodology
- Moves in order: P14 aim: gather four studies and derive models; studies are alike (within subjects, lab) but differ. P15-P31 shared procedure as a numbered list (1) Select games ... (7) Analyze data, with bold-like run-in labels. P32 pointer to per-study subsections. P33-P52 one block per study (S1-S4): games, tasks, testbed hardware, jitter method, round length, study length, payment. S3 is described as done "by a different research team".
- Sentence shapes: "To approach finding a robust model" (purpose infinitive); "The user studies are similar in that" ; "Pilot studies are used to set" (passive); "Participants sign consent forms" (present, active, participants as actor); "The cloud-game client was a PC running" (past in the per-study part); "We configured netem with customized" (we, past). Procedure steps are present and passive; per-study descriptions are past. Hardware sentences are long strings of specs with units (Hz, GHz, GB). Parentheses hold e.g. lists, figure pointers and cites.
- Templates: "(N) {Step name}. {Procedure sentence in present passive}." / "In Study {N}, we examined {games} that had different {properties}." / "Each round lasted {T} seconds and the entire study took about {T} to complete." / "{Participants} received remuneration of {$} for their time and were eligible for class-credit, as appropriate." / "{Tool} [#] provided for {system} that {did X} and {did Y}."
- Quotes: "Participants received remuneration of $10 for their time and were eligible for class-credit, as appropriate." [P38]; "We added a sleep time in the game loop that caused frame playout interrupts." [P52]; "Study 3 was conducted previously by a different research team [12]" [P42].
### Results or analysis (Section 4 Analysis)
- Moves in order: P53 section map. P54-P56 demographics and base-condition QoE (means 4.2-4.3, RR overhead exception). P57-P58 definitions of five measures (AFR, FTSD, FRF, IM, IF) as a run-in list, before any figure. P59-P62 one figure panel per paragraph: "From Figure 5a, ...", then a meaning sentence. P63-P65 per-game fits (Table 5). P66-P68 overfitting defined, then model-complexity comparison and 10-fold / leave-one-out validation. P69 summary of Table 7.
- Sentence shapes: "From Figure 5a, the average frame rate" (figure first); "This confirms that"; "While a 95% frame rate floor model had been espoused"; "Either way, it motivated"; "When viewed across all games, AFR, IM"; "Since our sample pool is only 30 points". Present tense for what the figure shows; past for what was done ("we used stratified 10-fold"). The paper, the figure or the metric acts; "we" is rare ("we look to metrics", "we analyze"). About 15-30 words.
- Templates: "From Figure {N}, {metric} correlates {adverb} with {QoE} across {scope}, R2 {value}." / "This {confirms/indicates} that {interpretation}." / "{Metric} does not fit {scope} well, at least with {form}." / "This may be because {explanation}." / "Since {reason}, {decision} is recommended and used for the rest of this analysis."
- Quotes: "From Figure 5a, the average frame rate correlates pretty well with QoE across all games" [P59]; "This indicates that the size of the interrupt matters to the QoE more than how often an interrupt happens." [P61]; "Cross-validation is used to check if the proposed models over-fit the data." [P68].
### Discussion (Section 5)
- Moves in order: P70 expectations versus findings on game visuals and gap frequency. P71 two surprises (average frame rate works; frame rate floor fails) plus reproduction lesson. P72 cloud and traditional systems share one model. P73 playout buffer trade-off. P74 use by three audiences, then how to apply the models.
- Sentence shapes: "It was expected that" (passive expectation); "Yet somewhat surprisingly,"; "Conversely, we expected that"; "These two results emphasize"; "However, sizing playout buffers"; "Our models can provide guidance". Mixed tense: past for what was expected, present for implications. Expectation then result then lesson. No numbers. 25-45 words.
- Templates: "It was expected that {X}, but {finding} showed {Y}." / "Yet somewhat surprisingly, {finding}." / "These {N} results emphasize the importance of {lesson}." / "This sets up an interesting trade-off between {A} and {B} worthy of exploring." / "Our models can provide guidance for {A}, {B}, and {C}: (1) ...; (2) ...; (3) ..."
- Quotes: "Yet somewhat surprisingly, the average frame rate correlated well with player QoE overall." [P71]; "These two results emphasize the importance of studies that reproduce other’s work." [P71]; "This simplifies predictive modeling, allowing focus on frame jitter irrespective of game system" [P72].
### Limitations and future work (Section 6)
- Moves in order: four short paragraphs, each = limitation, brief reason, then a "Future work could ..." sentence. P75 narrow jitter range (fixed magnitude and frequency). P76 unfamiliar games. P77 single MOS-type question. P78 no added latency or other factors.
- Sentence shapes: "From the graphs, the range"; "This is caused by"; "The lack of familiarity of some"; "Previous work [28] shows"; "However, missing is any additional"; "Future work could"; "Future studies could"; "Future research could". Limitations are stated plainly with "could affect"; no apology. Present tense, 15-35 words.
- Templates: "The {design choice} {limits X}. Future work could {address it}." / "{Prior work} [#] shows that {X}, and this could hold for {Y}." / "Future studies could control for {factor} under test." / "Other factors like {A} [#] and {B} [#] could also influence {outcome}."
- Quotes: "Future work could gather frame jitter values “in the wild” as traces" [P75]; "The lack of familiarity of some of our users with the games tested could affect the QoE ratings." [P76]; "Future studies could control for user familiarity with the games under test." [P76].
### Conclusion (Section 7)
- Moves in order: P79 restate context and gap (intro-like opening, about 6 sentences, no "we"). P80 what the paper did: four studies, 11 games, 3 techniques, 30 settings, 130+ participants. P81 findings with R2 values, a caveat on overfitting, and what failed. No future-work move (it sits in Section 6).
- Sentence shapes: "Computer games continue to push" (background first); "Our paper presents results"; "Over 130 participants played" (past); "Analysis of the results shows"; "While average frame rate is also"; "Interrupt frequency is not a good predictor". Present tense for findings; one past sentence for participants. 25-45 words, parentheses with R2.
- Templates: "{Systems} continue to push the boundaries of {X} with {A} and {B}." / "Our paper presents results from {N} user studies that assess {outcome}, testing {N} games ... across {N} settings." / "Analysis of the results shows {metric A} and {metric B} are good predictors of {outcome} (R2 of {a} and {b}, respectively)." / "While {X} is also good, it fails to {Y} for some games."
- Quotes: "Our paper presents results from four different user studies that assess game player QoE with frame jitter" [P80]; "Interrupt frequency is not a good predictor of QoE" [P81]; "Over 130 participants played short rounds with different frame jitter characteristics" [P80].
## B. Results reporting
- Figure and table pattern: (1) metric defined earlier in a run-in list [P58]; (2) "From Figure 5x," names the panel; (3) metric, direction and strength in an adverb phrase ("pretty well", "little visual correlation"); (4) bare R2 value after a comma; (5) next sentence interprets ("This confirms/indicates/may be because"); (6) a hedge or contrast ("However, given that"). Examples: "From Figure 5c, interrupt frequency has little visual correlation with average QoE over the range of interrupts tested, 𝑅2 0.18." [P61]; "Table 5 has the results." [P63]. In Methods figures are read by axes: "The x-axis is time and the y-axis is the frame time" [P20].
- Statistic and number formats, one each: bare "𝑅2 0.92" after a comma [P59]; "𝑅2 of about 0.96" and "only about 0.61" [P60]; "(adjusted 𝑅2 0.90, 0.91 and 0.92, respectively)" [P65]; game-name-then-value list "CS:GO 0.37, Hollow Knight 0.19" [P65]; "with an 𝑅2 of 0.92, 0.92 and 0.93, respectively" [P69]; ranges "mean values between 4.2 and 4.3" [P56]; "magnitude of 70 - 100 ms" [P20]; "about 1.5x per second" [P20]; "10x cross fold validation" [P4]; "10% or more" [P2]; "1.0 to 5.0 point numeric entry" [P27]; "$10" [P38]; "30 points" [P68]. No p-values, t-tests, effect sizes, or "M =" / "SD =" in prose. Confidence intervals appear only in the Figure 5 caption.
- Tense, person, hedging: present tense for what the figure shows ("correlates", "does not fit"); past for procedure ("we used stratified 10-fold"); "we" appears about 3 times in the Results section. Hedges are frequent: "pretty well", "likely due to", "perhaps because", "may be due to", "may be because", "at least with a linear relationship", "slightly". Before a number: the "From Figure" clause; after a number: a sentence beginning "This".
- Number load: values live in the figure panels (legend R2) and Tables 5-7; prose carries one to four R2 values per sentence, usually one. Most dense: "AFR, IM and FTSD all have similar overall fits (adjusted 𝑅2 0.90, 0.91 and 0.92, respectively)." [P65] (P65 also lists CS:GO 0.37, Hollow Knight 0.19, Strange Bridgade 0.26). Methods carries many numbers in hardware specs (1920x1080, 60 Hz, 1.5 GHz, 8 GB) and study timings.
## C. Characteristic words
1. "However," (sentence opener, about 15 times) - "However, a high average frame rate alone" [P2].
2. "generally" / "typically" - "Generally, a higher frame rate yields" [P2].
3. "particularly" - "particularly in cloud-based game streaming" [P1].
4. "While" (concessive opener) - "While somewhat broad (a study of 3 games" [P12].
5. "Since" (reason) - "Since standard deviation is a commonly used measure" [P58].
6. "hence" - "and, hence, frame playout times" [P8].
7. "e.g.," / "i.e.," - "(i.e., it is CPU bound)" [P47].
8. "Conversely" - "Conversely, the IF model does not" [P69].
9. "In contrast" - "In contrast, from Figure 5d, interrupt magnitude" [P61].
10. "somewhat surprisingly" - "Yet somewhat surprisingly" [P71].
11. "pretty well" (informal) - "correlates pretty well with QoE" [P59].
12. "may be because" / "perhaps because" - "This may be because the range of frequencies" [P61].
13. "likely due to" - "likely due to the unclear visuals" [P56].
14. "matter(s)" - "playout interruption sizes matter" [P1].
15. "predictive" / "predict" - "robust predictive models" family; "should be predictive for both" [P1].
16. "robust" - "a robust model for predicting game quality" [P14].
17. "derive(d)" - "derived models have tended to be limited" [P1].
18. "provides / provide for" - "provided for a cloud-based gaming system setup" [P36].
19. "key factor" - "emerged as a key factor affecting QoE" [P70].
20. "players / users / participants" interchangeably - "game player QoE", "Participants sign consent forms" [P26].
## D. Against the reference profiles
- Mean sentence length | matches advisor | many sentences of 30-45 words (abstract, intro, discussion); few under 10 (rough impression, not measured).
- Short sentences (share) | matches advisor | short sentences are rare; about 1 in 12 under 10 words (rough).
- One-sentence paragraphs | matches neither | about 9-10 of 80 paragraphs (P9, P11, P15, P17, P22, P29, P31, P62), lower than both.
- "we" per 1k words | matches neither | sparse, about 15 "we" in 4.7k words (about 3/1k); "we" mostly in design sentences ("We setup test beds").
- "our" per 1k words | matches advisor | "our paper", "our work", "our study", "our models" about 20 times (about 4/1k).
- Past-tense verb share | matches advisor | study-specific method past, but results, related work and conclusion present.
- Related work tense | matches advisor | "investigate", "find", "introduce", "show", "demonstrate"; "ran" and "conducted" also appear.
- Own earlier work | matches advisor | "Claypool and Claypool [6] show"; Study 3 "conducted previously by a different research team [12]".
- Hedges per 1k | matches advisor | "perhaps", "likely", "may be", "could", "presumably", "somewhat" dense in Results and Discussion.
- Subordinator-initial sentences | matches advisor | "While", "Since", "As" openers about 12 of roughly 200 sentences (about 6%).
- Transition-initial sentences | matches advisor | "However," about 15 times, plus "Conversely", "Unfortunately", "Additionally", "In contrast".
- "since" per 1k | matches advisor | about 8 uses in 4.7k words (about 1.7/1k), e.g. "Since our sample pool is only 30 points" [P68].
- "while" per 1k | matches advisor | about 10 uses, mostly concessive openers.
- Oxford comma share | matches neither | mixed: "players, game developers, and computer system developers" [P74] versus "low, medium and high" [P24].
- Spaced units | matches neither | "16.7 ms", "60 Hz", "1.5 GHz", "64 GB" abundant in hardware paragraphs; "ms" and "milliseconds" both used.
- Headline N | matches neither | "Over 130 participants" [P80]; no exact N or number spelled out.
- Person noun | matches neither | "participants", "players", "users" mixed; "game player QoE" as a compound.
- Descriptives | matches neither | "the mean values are given with standard deviations in parentheses" [P54]; no M/SD figures in prose.
- Effect sizes | matches advisor | none; only R2, adjusted R2 and MSE.
- Caption style | matches neither | "Testbed for Study 1 and Study 2." is a noun phrase, but ends with a period; Table captions "Table 2 summarizes ..." are full sentences.
- Definition before use | matches advisor | metrics defined in P58 before any figure; "Model over-fitting is when ..." [P66].
- Conclusion future work | matches student | "Future work could ..." form in Section 6, but none in the conclusion.
- Roadmap | matches advisor | one semicolon-joined sentence [P6].
- Method sentence about the design | matches advisor | "This paper presents results from four separate user studies that assess QoE" [P4].
- Nominalizations per 1k | matches advisor | dense noun phrases ("perceptibility of each combination", "assessment of QoE").
## E. If a writer with the student's habits imitated this paper
1. They would report effect sizes (dz, Bonferroni) and exact tests; this paper gives only R2 and adjusted R2, with no inferential tests.
2. They would write "(R2 = 0.92)" with an equals sign; this paper writes a bare "𝑅2 0.92" after a comma.
3. They would use more past tense in results and related work ("found", "showed"); this paper keeps results present ("correlates", "does not fit").
4. They would use a headline N like "Thirty-one participants" and "players" throughout; this paper says "Over 130 participants" and alternates players, users and participants.
5. They would use short punchy sentences; this paper builds 30-45 word sentences with "While", "Since" or "However," openers.
6. They would bring in the figure with a definition inside the figure paragraph; this paper defines all five metrics first in P58, then opens paragraphs "From Figure 5a,".
7. They would put future work in the conclusion; this paper places each "Future work could ..." at the end of a limitation paragraph in Section 6, and the conclusion has none.
8. They would avoid casual wording and passive "is used" procedure lists; this paper writes "pretty well", "tricky", and a seven-step numbered procedure in the present passive, switching to past for each study.
## F. Register and word choice
- Academic vocabulary:
  1. perturb - "can perturb the video delivery" [P8]
  2. espoused - "had been espoused as a good model" [P60]
  3. bespoke - "we developed a bespoke shooter game" [P39]
  4. insulate - "to insulate participants and their game systems" [P18]
  5. parsimonious - "linear models being the most parsimonious" [P81]
  6. traverse - "frames traverse network bottlenecks" [P1]
  7. akin to - "a quality akin to commercial systems" [P36]
  8. hindering - "hindering comparison with predictive models" [P72]
  9. perceptibility - "to determine perceptibility of each combination" [P24]
  10. striated - "folds are striated across the QoE scores" [P68]
  11. remuneration - "Participants received remuneration of $10" [P38]
  12. encompassing - "encompassing a typical college age range" [P54]
  13. irrespective of - "irrespective of game system" [P72]
  14. emerged as - "emerged as a key factor affecting QoE" [P70]
  15. conversely - "Conversely, the IF model does not" [P69]
- Nominal style (verbatim): "the correlation between subjective QoE assessment" [P8]; "perceptibility of each combination" [P24]; "the lack of familiarity of some of our users" [P76]; "the importance of studies that reproduce other’s work" [P71]; "a more comprehensive assessment of QoE" [P77]; "network degradation" [P11]; "comprehensive game experience evaluations" [P28]; "Cross-Validation and Comparison of Models" [heading 4.4].
- Plain spots: "correlates pretty well with QoE across all games" [P59]; "sizing playout buffers for game streaming is tricky" [P73]; "uniquely bad games, like RR overhead" [P56].
- Verbs:
  - (a) study and authors do: present, assess, examine, derive, gather, induce, analyze, conduct, use, extend. Typical: "This paper presents results from four separate user studies" [P4]; "We configured netem with customized distribution files" [P37].
  - (b) data show: correlate, indicate, suggest, confirm, fit, matter, degrade, show, emerge, hold. Typical: "This indicates that the size of the interrupt matters" [P61]; "This confirms that average frame rate has merit as an indicator of QoE" [P59].
- One-sentence fingerprint:
  1. "Our work extends the above approaches by studying the effects of frame jitter on QoE" [P13]
  2. "While these previous works shows relationships between video QoE and network degradation (e.g., delay jitter), they do not apply to games" [P9]
  3. "Yet somewhat surprisingly, the average frame rate correlated well with player QoE overall." [P71]
  4. "These two results emphasize the importance of studies that reproduce other’s work." [P71]
  5. "This indicates that the size of the interrupt matters to the QoE more than how often an interrupt happens." [P61]
