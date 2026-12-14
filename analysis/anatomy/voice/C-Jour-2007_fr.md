# Voice: On Frame Rate and Player Performance in First Person Shooter Games (C-Jour-2007_fr)
claypool_lab | 2007 | Springer Multimedia Systems Journal (MMSJ), journal article

Reading note: paragraph numbers [P#] follow the deep-read text. Counts are rough. Quotes are verbatim (PDF spacing artifacts were normalised only where the source is clearly a word break). The paper has no separate discussion or limitations section; Sections 2-4 are background and hypotheses, and Section 6.3 is a results summary.

## A. Section by section

### Abstract
- Motivation and gap: states why frame rate matters, then the gap. Quote: "to the best of our knowledge, there is little quantitative understanding of the effects of frame rate on player performance" [P1].
- Contribution: names the classification and the two user studies. Quote: "This qualitative assessment is supported by quantitative analysis from two large user studies" [P1].
- Sample size: stated early in the abstract as "Nearly 100 users participated in the two user study experiments" [P1].
- Findings: one general sentence, then the ranked actions. Quote: "In general, the analysis shows that actions that require precise, rapid response" [P1].
- Implications: who benefits, in one long sentence. Quote: "can guide players in their choice for game settings and new hardware purchases" [P1].
- Sentence shapes: 6 sentences, mostly 25-40 words. Opens with "The rate at which...", "However,", "This paper...", "Nearly...", "In general,", "These insights...". Present tense for the paper, past only for the sample description.
- Templates:
  - "The {phenomenon} directly impacts {population}, influencing both {outcome A} and {outcome B}."
  - "to the best of our knowledge, there is little quantitative understanding of the {factor} on {outcome}."
  - "In general, the analysis shows that {actions with property X} are greatly impacted by {factor}."
  - "These insights into the effects of {factor} can guide {audience} in their choice of {decision}."

### Introduction
- [P2] Industry context: growth, hardware diversity, the same game on several platforms. Quote: "economics dictate that the same games will be played without the latest hardware" [P2].
- [P3] Prior work on other factors (network latency, resolution), then the focus on frame rate, with the trade-off stated. Quote: "There has been some work on the effects of network latency" [P3].
- [P4] Related-area gap: perceived video quality is the basis for intuition, then interactive studies, then "However" contrast. Quote: "Much of the intuition for the effects of frame rates on games is based on studies of perceived quality for video" [P4].
- [P5] Why games differ: phases and interaction requirements vary within one game. Quote: "Computer games are unique in that even within a single game the interaction requirements range" [P5].
- [P6] Contribution statement, in one long sentence with a colon-free definition of the two axes. Quote: "This work contributes a novel categorization of the effects of frame rate on the performance" [P6].
- [P7] Study summary: design, number of users, key results, then "Moreover" on generalisation. Quote: "One-hundred users participated in two sets of experiments" [P7].
- [P8] Who benefits, as a numbered list inside one sentence. Quote: "The results presented in this paper provide a quantitative understanding of the effects of frame rate" [P8].
- [P9] Roadmap, one sentence with numbered section pointers joined by semicolons. Quote: "The rest of this paper is organized as follows: Section 2 describes the phases" [P9].
- Moves in order: context (P2); prior work and gap (P3, P4); domain difference (P5); contribution (P6); study summary (P7); audience (P8); roadmap (P9).
- Sentence shapes: 9 paragraphs, about 22-25 sentences. Typical sentence about 25-30 words. Frequent openers: "However,", "Moreover,", "Thus,", "For example,", "In general,". Present tense for claims, past only for other people's studies in P4.
- Templates:
  - "There has been some work on the effects of {factor} on {domain} [{refs}]."
  - "However, {other domain} does not have the same {requirement} as do {target domain}."
  - "This work contributes a novel categorization of the effects of {factor} on {performance} based on {two properties}."
  - "The rest of this paper is organized as follows: Section 2 describes {X}; Sect. 3 presents {Y}; and Sect. 9 presents {Z}."
- Quotes: "Computer games are unique in that even within a single game the interaction requirements range" [P5]; "Moreover, the effects of frame rate are remarkably different for FPS games" [P7].

### Background and hypotheses (Sections 2-4, labelled other)
- Definitional section with a bulleted phase list. Each phase gets a bullet with an em dash label: "Setup—", "Play—", "Transition—" [P11].
- Definition sentences are separate and come before use. Quote: "Shooting is defined as the task of identifying (sighting) a target" [P15].
- Hypothesis paragraph: states the claim, then a worked example, then the paper's "insight" sentence. Quote: "This example illustrates our first insight:" [P22].
- Worked examples use a named weapon or game ("a sniper rifle", "Quake 3") and the figure number in parentheses ("as seen in Fig. 2") [P20].
- Sentence shapes: long, with (1)-(3) lists and dashes. Present tense. Sentences often open "For example," or "Shooting and movement actions have...".
- Templates:
  - "{Property} requires {high level} but has a relatively looser {other property} than does {other action}."
  - "This example illustrates our {ordinal} insight: For a given game action, the {X} the {Y}."
  - "For example, {action} has {level} precision and {level} deadline requirements, while {action} has {level}."

### Related work
- [P60] Organisation first: "Previous research that is related to the work in this paper is divided broadly into two categories" [P60]. Then one sentence on why one category matters more. Quote: "The studies with active users are more relevant to our work" [P60].
- [P61-63] Active-user studies, one paragraph per study, each in the same order: who, what was varied, what was found, then a critique. Past tense for others' work. Quote: "Smets and Overbeeke [17] explored the trade-off between frame rate, resolution and interactivity" [P62].
- Critique of sample size, stated flatly. Quote: "they had only four users making the generality of their results suspect" [P62].
- [P64] Own-work contrast, one sentence: "Our study differs primarily in that our group of users is substantially larger" [P64].
- [P65-71] Passive-user studies: a list of short paragraphs. Each opens with the author and citation ("McCarthy et al. [13] examined", "Ghineas and Thomas [9] looked at", "Apteker et al. [1] studied"). Past tense throughout. The Claypool work is cited by name: "TripathiandClaypool[19] studied the impact" [P69].
- [P72] Closing contrast with "Our work differs in that", and "computer games, in general, and FPS games, specifically, are highly interactive" [P72].
- Moves in order: taxonomy (P60); active-user studies (P61-63); own-work contrast (P64); passive-user studies (P65-71); closing contrast (P72).
- Sentence shapes: 1-3 citations per sentence, past tense for each study, present perfect for summaries ("These studies have found" appears in P4). Sentence length moderate, 20-30 words.
- Templates:
  - "{Author} and {Author} [{n}] examined the effects of {factor} on {population}."
  - "The authors found that {effect} depended upon {moderator}, with {condition A} appearing {effect} with {change}."
  - "Although {they} claimed their results confirm {earlier work}, {n} users in their study calls into question the generality of their results."
  - "Our work differs in that {our setting} and {our population} are {contrast}."

### Methodology
- [P25] Method summary as a colon-ended lead-in, then a bulleted list of five steps. Quote: "To corroborate the hypotheses laid out in Sect. 4 and to comprehensively evaluate" [P25].
- Game choice: justified in three ordered points (First, Second, Third). Quote: "Second, Quake 3 allows command-line control of display parameters, such as the frame rate" [P28].
- Design rationale: each map is described by its purpose, not by its look. Quote: "Minimize the uncontrollable effects of other players." [P32]. Each rationale is a bullet with an imperative label.
- Instrument description: short sentences for procedure, then the logged variables. Quote: "The log recorded: the time it took the user to complete the map" [P38].
- Verification sentence: quote "Using Quake 3's built-in frame rate display, it was verified that the frame rate was not affected" [P38].
- Order control: randomisation is explained every time. Quote: "to mitigate any recency effects from the last played frame rate" [P37].
- Participant description: numbers in parentheses. Quote: "Most (77%) were males and most (77%) were 20–29 years old." [P45].
- Passive dominates. Quote: "Custom maps were designed to allow repeated testing of the core aspects of FPS play" [P7]. Where the authors act, it is "we" almost never; the subject is "this paper", "the experiments", "the study", or the item.
- Tense: past for what was done ("were conducted", "was employed", "were selected"), present for what the artefact does ("Quake 3 allows", "Each map is").
- Templates:
  - "{Tool} allows {control} of {parameter} at both load time and at run-time via {interface}."
  - "{Parameter} was set to {value}, a {low/high} {adjective} for {context}."
  - "The {factor} was randomised to mitigate any {effect} from {order}."
  - "{N} users participated, mostly {group}; {k} of them completed all {conditions}."

### Results (Section 6, plus Figure captions)
- [P47] Roadmap for the analysis, one sentence: "The analysis first focuses on movement in FPS games, hypothesized in Sect. 4" [P47].
- [P48] Measure, figure pointer, then reading: measure, then "Visually," then "Statistically," then the ANOVA test. Quote: "Each data point represents the time averaged over all players, shown with a 95% confidence interval." [P48].
- [P49] Second measure, with the derivation of the maximum score in one sentence. Quote: "During our pilot tests, it was determined that the walking map could be completed in 10 s" [P49].
- [P50] Interpretation as a comparison of two figures, with a hedged claim. Quote: "suggesting the threshold below which frame rates increase the time for a movement related task" [P50].
- [P51-53] Combined score given as an equation with a one-line "where lower scores are better." (The equation is not in the text.) Quote: "where lower scores are better." [P52].
- [P54] Operational definition of the outcome, then what was dropped and why. Quote: "Thus, for all subsequent performance measurements in the shooting experiments" [P54].
- [P55-56] Resolution check reported as two numbered claims; the second points to future work. Quote: "This last fact encourages further analysis on the effects of resolution" [P56].
- [P57] Perception measure stated with scale. Quote: "Specifically, users rated the picture quality and the game playability on a five point scale" [P57].
- [P58] Perception result, then the ANOVA. Quote: "There is overlap in the confidence intervals at 30 and 60 fps, but an ANOVA test shows a significant difference" [P58].
- [6.3] Normalisation procedure, in plain words. Quote: "The worst average performance score observed (at 3 fps) is set to 0" [6.3].
- Moves in order per result: pointer to figure; measure definition; "Visually" reading; "Statistically" reading; test with F and p; interpretation or hedge.
- Sentence shapes: 15-20 sentences per results subsection. Opens with "Visually,", "Statistically,", "An ANOVA test shows", "Analysis shows that", "Each data point", "Performance in the shooting experiments". Present tense for figures ("depicts", "shows"), past for the procedure.
- Templates:
  - "Figure {n} depicts the effects of {factor} on {measure} for {condition}, showing averages and 95% confidence intervals."
  - "Visually, the effect of {factor} on {measure} shows {pattern}."
  - "Statistically, the confidence intervals do not overlap for {a} and {b}, but they do for {c} and {d}."
  - "An ANOVA test shows a statistically significant difference in the {k} different levels of {factor}."

### Discussion
- absent as a labelled section. The interpretive material sits in Sect. 6.3 (summary), P50 (comparison of knee points), and P74-76 (Conclusion). Moves: compare the two outcomes, then state the consequence in one sentence. Quote: "suggesting frame rates should be preserved even if it means sacrificing display resolution" [P76].

### Limitations
- absent as a labelled section. The only limitation-like statements are the cautions in related work (P62, P63, P71) and the open question about resolution in P56. Quote: "However, only two users participated in the study so the conclusions may not be statistically valid" [P71].

### Conclusion
- [P73] Restates the motivation and scope in one sentence, then the sample. Quote: "This paper presents analysis from two large user studies designed to measure the effects of frame rate" [P73].
- [P74] Main result with a quoted number, then a contrast with other media, then the movement result. Quote: "Frame rates as low as 3 fps and even 7 fps are almost unplayable as users cannot adequately target opponents" [P74].
- [P75] Perception result in one paragraph, with "However," for the playability exception. Quote: "closely mirror the measured effects of frame rate on performance" [P75].
- [P76] Contrast with streaming research, then the design implication, then the QoS sentence. Quote: "The overall results are dramatically different than those obtained for previous research" [P76].
- Sentence shapes: 4 paragraphs, 4-6 sentences each, all present or past tense for results. Hedge appears only in implication sentences.
- Templates:
  - "{Claim} is {qualifier} and {claim}, {evidence with N users}."
  - "The overall results are dramatically different than those obtained for previous {work}."
  - "This contrast suggests there may be challenges in designing {system} that can effectively support {A} and {B}."

### Future work
- [P77] One paragraph, three steps: the limitation of scope, the planned extension, then a list of other directions. Quote: "Our ongoing work is to explore the effects of frame resolution on user performance in FPS games" [P77].
- Other future work is introduced by "future work could include a study similar to the one presented in this paper for Real-Time Strategy games" [P77].
- Sentence shapes: 3 sentences, one per move. "Our" appears once; "could" for other work.
- Templates:
  - "Our ongoing work is to explore the effects of {factor} on {outcome} in {domain}."
  - "future work could include a study similar to the one presented in this paper for {genre}."

## B. Results reporting

- How a figure is brought in (step by step):
  1. Pointer sentence with figure number and what it depicts: "Figure 14a depicts the effects of time to complete the map for walking." [P48]
  2. Independent variable and its range: "The independent variable of frame rate ranges from 3 to 15 fps for the movement experiments." [P48]
  3. Data point definition and error bar: "Each data point represents the average score for all players, shown with a 95% confidence interval." (Figure 17 caption)
  4. "Visually," reading of the trend, with a shape word ("sharp drop", "clear logarithmic decrease").
  5. "Statistically," reading of the overlap of intervals, with the specific pairs named in parentheses or after "for".
  6. Test sentence with F and p, then a short causal or interpretive comment.
- Example 2, from the caption of Figure 16: "Figure 16a and b depict the effects of frame rate on performance for running and jumping, respectively". Caption-level "depicts" is used for each figure, and the text repeats the caption as the paragraph.
- Formats for statistics and numbers (each quoted once):
  - ANOVA with a comma inside the parentheses and no spaces: "F(2,95) = 3.69," [P49].
  - ANOVA with spaces and a bracket for two effects: "[F(2, 95) = 22.40, p < 0.001]" [caption Fig. 16].
  - Percent CI in prose: "shown with a 95% confidence interval" [P48].
  - Spelled-out count for the headline sample: "One-hundred users participated" [P7].
  - Spaced unit: "3, 7, and 15 fps" [P37]; time: "for 30 s" [P41]; hours: "over 1 h of computer games per week" [P46].
  - Scale anchors: "a five point scale (1 was the worst, 5 was the best)" [P57].
- Tense, person and hedging in results: present tense for figures and their trends ("shows", "depicts", "represents"). Past tense for procedure ("was determined", "were collected"). No first person. Hedges are rare in measurement sentences and appear in interpretation ("suggesting", "appears", "somewhat", "suggests"). Before a number, the paper names the measure; after a number it states the test result or the consequence in one clause.
- Number load: values live in prose for small counts (users, fps, percent), in captions for test statistics, and in figures for the rest. A typical results sentence carries 2-3 numbers. The most number-dense prose sentence: "The frame resolutions 640 × 480, 512 × 384, and 320 × 240 were selected as representatives" [P40] (six numbers in one clause).

## C. Characteristic words

1. "Moreover," in "Moreover, the effects of frame rate are remarkably different" [P7].
2. "However," in "However, watching video, even coupled with interactions" [P4].
3. "Thus," in "Thus, not all phases of a computer game are equally sensitive" [P5].
4. "For example," in "For example, in Quake 3, the deadline for shooting with railgun" [P16].
5. "In general," in "In general, actions in the Play phase for FPS games vary along two primary axes" [P16].
6. "Visually," in "Visually, similar to the relationship between time and frame rate" [P49].
7. "Statistically," in "Statistically, the confidence intervals do not overlap for 3 and 7 fps" [P48].
8. "Although" in "Although these frame rates are lower than those that often occur on high-end PCs" [P37].
9. "While" in "While the effects of frame rate were statistically significant" [P61].
10. "Since" in "Since the goal of the experiments is to ensure that users traverse" [P31].
11. "suggesting" in "suggesting the threshold below which frame rates increase" [P50].
12. "somewhat" in "to be somewhat lower than the threshold" [P50].
13. "relatively" in "has a relatively looser deadline than does shooting" [P18].
14. "generally" in "The Setup phase is generally relatively short" [P11].
15. "typically" in "even fast PCs can have episodes" and "typically have lower frame rates" [P37].
16. "In particular," in "In particular, for FPS games, frame rate significantly degrades performance" [P7].
17. "arguably" in "arguably the most important and interesting aspect of computer games" [P5].
18. "In fact," in "In fact, there are performance benefits for user play up through 60 fps" [P74].
19. "hence" in "hence little sensitivity to frame rate" [P5].
20. "dramatically" in "The overall results are dramatically different than those obtained for previous research" [P76].
Also frequent: "Overall," [P50], "Specifically," [P57], "remarkably" [P7], "in general" as a hedge.

## D. Against the reference profiles

Skipped rows (no clear evidence): mean sentence length, paragraph length, past and present tense shares (not counted), decimals, numbers per 100 words, nominalizations per 1k, word length, subordinator-initial share, descriptives.

- Short sentences (share) | matches neither | a few short sentence-level labels ("Survey.", "Configuration.", "Statistics collector.") and a few one-clause sentences ("The bot used in the map is Xaero." [P32]); rough share well below 13%, so no clear match.
- One-sentence paragraphs | matches neither | about 5 of about 75 paragraphs are one sentence (P22, P24, P25, P34, P52), about 7%, below both profiles.
- "we" per 1k words | matches neither | near zero (the paper uses "our" and passive voice instead).
- "our" per 1k words | matches advisor | about 3 per 1k (for example "our first insight" [P22], "our ongoing work" [P77]), closer to 3.98 than 5.07.
- Past-tense verb share | matches student | heavy past in methods and related work ("were conducted", "was employed", "examined", "found").
- Related work tense | matches student | "Analysis found that even the lowest frame rates (5 fps) did not result in any significant loss" [P67]; "Apteker et al. [1] studied the effects" [P68].
- Own earlier work | matches student | third person with the surname and past tense: "TripathiandClaypool[19] studied the impact of frame rate" [P69].
- Hedges per 1k | matches neither | about 4 per 1k ("generally", "typically", "suggest", "somewhat", "relatively"), below both 9.6 and 12.0.
- "since" per 1k | matches advisor | about 1 per 1k: "Since the focus of this work is on the effects" [P59]; "since the gun has a scattered area effect" [P17].
- "while" per 1k | matches student | about 3-4 per 1k, nearer 2.65 than 2.21: "While lower frame rates still delay the feedback" [P21].
- Transition-initial sentences | matches advisor | "However,", "Moreover,", "Thus,", "For example," open roughly 8-10% of sentences.
- Citation rate per 1k | matches neither | citation brackets are dense in P3, P4, P60, which is above both 4.7 and 6.2 (rough).
- Oxford comma share | matches neither | mostly absent in short lists: "walking, running and jumping" [P7], "PC, console and hand-held devices" [P2]; one exception: "resolution, network latency, and frame rate" [P3].
- Spaced units ("25 ms") per 1k | matches student | "3 fps", "30 s", "10 min.", "1 h" are spaced throughout (roughly 10+ per 1k).
- Decimals per 1k | skipped.
- Headline N | matches student | spelled-out count: "One-hundred users participated in two sets of experiments" [P7].
- Person noun | matches advisor | "users" dominates in methods and results ("users rated", "users tracked"); "players" is used in the game description sections.
- Descriptives | matches neither | "averaged over all players, shown with a 95% confidence interval" [P48]; no M and SD.
- Effect sizes | matches advisor | none reported; only F, p, and CIs.
- Caption style | matches advisor | noun-phrase fragments with no final period, 6-12 words: "Fig. 17 Effects of frame rate on score for shooting" (caption list).
- Definition before use | matches advisor | separate definition sentences before the figure paragraph: "Precision is the degree of accuracy required to complete the interaction successfully" [P16].
- Conclusion future work | matches advisor | "Our ongoing work is to explore the effects of frame resolution" [P77]; "Other" work is marked with "future work could".
- Roadmap | matches advisor | one sentence, semicolon-joined section pointers [P9] (student profile is the same shape).
- Method sentence about the design | matches neither | "Custom maps were designed to allow repeated testing" [P29]; passive, no "we", no "user study" framing.
- Nominalizations and word length: skipped.

## E. If a writer with the student's habits imitated this paper

1. Would write "we designed and executed a user study" and "we" throughout. This paper says "Custom maps were designed to allow repeated testing" [P7] and "our user studies" only as a noun group; "we" nearly never appears.
2. Would use "players" for every human subject. This paper switches to "users" for participants in methods and results ("Over 65% of the users played", [P46]) and reserves "players" for game-world description.
3. Would write "Visually ... " and "Statistically" as part of a long paragraph without figure pointers. Here each reading is preceded by "Figure 14a depicts" [P48] and the figure number is always given.
4. Would spell out "frames per second" and "milliseconds" or write "25 ms" with a space. This paper writes "3 fps", "30 s", "1 h", and uses "frame rate" as the unit term in prose.
5. Would write "(M = 21.6, SD = 5.5)" or effect sizes (dz). This paper gives F and p only, with "95% confidence interval", and no effect sizes.
6. Would write caption-as-sentence with final periods. Here captions are noun-phrase fragments with no final period ("Fig. 15 Effects of frame rate on score for walking").
7. Would put the definition inside the figure paragraph. This paper defines terms in a separate sentence first, e.g., "Deadline is the time required to complete the action" [P16].
8. Would hedge with "could" and "may" on every claim and use "we" for findings. This paper states measured results flatly ("the confidence intervals do not overlap") and reserves hedges for interpretation.

## F. Register and word choice

Academic vocabulary (formal word where a plainer one exists):
1. "corroborate" for "confirm": "To corroborate the hypotheses laid out in Sect. 4" [P25].
2. "comprehensively" for "fully": "to comprehensively evaluate the effect of frame rate" [P25].
3. "disparate" for "different": "Shooting and movement actions have disparate deadline and precision requirements" [P17].
4. "mitigate" for "reduce": "to mitigate any recency effects from the last played frame rate" [P37].
5. "prohibits" for "prevents": "This prohibits the user from falling into the lava" [P31].
6. "traverse" for "cross": "ensure that users traverse and navigate the path as fast as possible" [P31].
7. "enticements" for "incentives": "using a range of enticements that included" [P44].
8. "inclusive of" for "including": "inclusive of frame rates found in many computer game platforms" [P73].
9. "substantially" for "much": "our group of users is substantially larger" [P64].
10. "remarkably" for "very": "remarkably different for FPS games than for streaming video" [P7].
11. "pertaining to" for "about": "answered questions pertaining to their content" [P67].
12. "tolerable" for "acceptable": "at frame rates that are quite tolerable for streaming video" [P7].
13. "calls into question" for "questions": "calls into question the generality of their results" [P63].
14. "comprises of" for "consists of": "The map thus comprises of two platforms" [P32].
15. "suspect" as a predicate for "doubtful": "making the generality of their results suspect" [P62].

Nominal style (verbatim nominalization phrases):
1. "a novel categorization of the effects of frame rate" [P6].
2. "statistical significance for most of the data analyzed" [P7].
3. "user performance and perception data" [P73].
4. "the trade-off between frame rate, resolution and interactivity" [P62].
5. "the generality of their results" [P63].
6. "the overall game immersiveness" [P3].
7. "their sensitivity to frame rate" [P13].
8. "a unique classification of actions" [P1].

Plain spots (deliberately plain):
1. "The bot used in the map is Xaero." [P32].
2. "Each complete run of the experiment (one user) took approximately 10 min." [P43].
3. "All users were asked to fill out a demographic survey prior to beginning the actual study." [P36].

Verbs (10 most used):
(a) What the study or authors do: designed, conducted, selected, created, recorded, collected, developed, examined, used, presents. Typical quotes:
- "Custom maps were designed to allow repeated testing" [P7].
- "All experiments were conducted using Quake 3 Arena" [P28].
- "The maps were created for the experiments using a freely available" [P29].
- "Users watched and rated the perceived quality" [P69] (paraphrase of the sentence beginning "Users watched and rated the perceived quality of several short video clips").
(b) What the data show: shows, found, suggest, confirm, indicate, represent, depicts, overlap, differ. Typical quotes:
- "Analysis shows that shooting performance" [P7].
- "the authors suggest 4 fps is enough for acceptable performance" [P61].
- "Each data point represents the time averaged over all players" [P48].
- "Figure 15 depicts the effects of frame rate on performance" (caption) [Fig. 15].

One-sentence fingerprint (verbatim, 25 words or fewer):
1. "Shooting is defined as the task of identifying (sighting) a target via the placement of cross-hairs on the target and firing the weapon." [P15]
2. "Statistically, the confidence intervals do not overlap for 3 and 7 fps, but they do for 7 and 15 fps." [P48]
3. "Moreover, the effects of frame rate are remarkably different for FPS games than for streaming video and other interactive media." [P7]
4. "Frame rates as low as 3 fps and even 7 fps are almost unplayable as users cannot adequately target opponents." [P74]
5. "This example illustrates our first insight: For a given game action, the higher the precision the greater the impact of frame rate on player performance." [P22]
