# Voice: Perspectives, Frame Rates and Resolutions: It's all in the Game (C-Conf-2009_perspective)
claypool_first | 2009 | Proceedings of the 4th ACM International Conference on the Foundations of Digital Games (FDG)

Note: the source tags Sections 2.1, 2.2, 3.x and 4.x as [introduction]. Heading text shows 2.x is background, 3.x methodology, 4.x results. Counts are rough, from one careful read.

## A. Section by section

### Abstract (P1, one paragraph, about 8 sentences)
- Moves: problem (hardware forces a frame rate versus resolution tradeoff); gap ("less interactive than typical computer games"); approach (perspective classification, custom game); finding (frame rate matters more); implication ("can guide game players").
- Sentence shapes: openers "Hardware and platform limitations restrict", "This paper provides a detailed study", "Analysis for over 25 users shows". Present tense for claims; subject is the paper or the study, never "we". Long sentences (30-40 words).
- Templates:
  - "{Hardware or platform limits} restrict the {setting} for most {systems}, forcing a tradeoff between {A} and {B}."
  - "Analysis for over {N} users shows that {A} has a much greater impact on {outcome} than does {B}."
- Quotes: "Analysis for over 25 users shows that frame rate has a much greater impact on user performance" [P6]. "Hardware and platform limitations restrict the display settings for most computer games" [P1].

### Introduction (P2-P8; background 2.1 Gameplay Actions P9-P11, 2.2 Game Perspectives P12-P14)
- Moves: hook (P2); tradeoff background with hardware and player examples (P3); literature on video, "Numerous studies [1, 10, 12, 20, 22, 24, 25] have examined" (P4); literature on games, "Fewer studies [12, 14, 15, 16, 18, 23] have examined" (P4); gap and inline hypotheses (P5); approach, "this paper presents results of a carefully designed user study" (P6); findings preview (P7); roadmap (P8).
- Definitions inside the paragraph, with a dash gloss: "Deadline is the time required to complete the action – the length of time it takes" (P10). Contrast then "For example," (P11). Gap: "to the best of our knowledge, there has been no systematic comparison" (P12).
- Taxonomy: "This paper defines game perspective as: (1) the placement of the camera" (P13), three types with example titles numbered inline (P14).
- Roadmap: one semicolon-joined sentence, "Section 2 introduces ...; Section 3 presents ..." (P8).
- Sentence shapes: present for the paper and definitions; openers "Navigating is defined as", "Shooting and navigating actions have". Medium to long sentences (20-30 words).
- Templates:
  - "{Term} is defined as the task of {verb-ing} {object}."
  - "Previous work has studied the effects of {factor} on {specific item} for {context} [{n}]."
- Quote: "In general, a higher frame rate affords smoother gameplay than a lower frame rate" [P3].

### Related work (P39-P57)
- Moves: run-in topic labels ("Perspective.", "Resolution.", "FrameRate.", P39, P44, P50); one study per sentence or short paragraph, author or citation as subject; positioning after each block ("Our study expands upon definitions provided by Rouse [17]", P43); critique by sample ("they had only four users making the generality of their results suspect", P44); reconciling conflicting results (P42).
- Sentence shapes: past tense for each cited result ("Troy et al. [21] performed experiments" P40, "Schuemie [9] studied" P41). Present perfect for the field ("These studies have generally found", P4).
- Templates:
  - "{Author} et al. [{n}] studied the effects of {factor} on {outcome}."
  - "Contrary to all these studies, our study adds {difference}."
- Quote: "It was concluded that decreasing frame rates decreases performance." [P56].

### Methodology (P15-P30; 3.1 Game Development, 3.2 Test Harness, 3.3 Experiment Environment, 3.4 User Solicitation)
- Moves: game design with six starting levels and normalization as goal (P15, P23); one run-in label per perspective ("Third-person Isometric Perspective." P16, "First-person Linear Perspective." P20); measure defined inside the level paragraph (P18-P19); design rationale with "to" (P16, P19); figure pointer at paragraph end (P19); harness and instrument (P24-P28); environment and recruitment, plain and past (P29-P30).
- Sentence shapes: passive past for the design ("was designed and implemented", "were normalized", P15); present for systems ("A test harness collects demographic data", P6). Numbers spelled out or unit-attached ("fifteen seconds", "500 msec").
- Templates:
  - "{Measure} was measured by the number of {items} collected in a fixed time."
  - "{Variables} were normalized to ensure a fair comparison across the levels."
- Quotes: "To encourage the user to aim before firing, rapid firing was disabled by having a 500 msec minimum time-delay between shots." [P19]. "Users were kept at least one computer apart to reduce distraction from adjacent people." [P29].

### Results (P31-P38; 4.1 Demographics, 4.2 Navigating, 4.3 Shooting, 4.4 Player Perception, plus captions)
- Moves: demographics with parenthetical percentages (P31); score definition as its own paragraph before the figures (P32); one figure-led paragraph per factor and action (P33-P35); a confound note (P36); perception method, then results (P37, P38).
- Sentence shapes: present for figure content ("The three trend lines are distinct", P33); past for procedure ("were gathered", P37). Openers "Figure X depicts" or "Figure X shows" (P34, P38).
- Templates:
  - "{Measure} for the {action} action was analyzed for the independent variable of {factor}, depicted in Figure {n}."
  - "The {n} trend lines are {adjective}, with overlap in confidence intervals for {condition}."
- Quotes: "The data points are the average scores, shown with 90% confidence intervals." [P34]. "This suggests there is no benefit to user performance for different resolutions." [P33].

### Discussion and limitations
- No separate section. Interpretation sits inside Results ("This is likely because ...", P34) and Conclusion. No limitations section; the only limits named are critiques of other studies (P44, P55).

### Conclusion and future work (P58-P62)
- Moves: motivation for three audiences in one numbered sentence (P58); contribution opener "This paper presents a first-of-its-kind study of the effects of frame rate and resolution" (P59); restated findings (P60-P61); contrast with streaming-video work and design implication (P62); future work (P62).
- Sentence shapes: present for results; openers "Users perform the best" (P60), "Across the board, for games, the converse is true" (P62).
- Templates:
  - "This paper presents a first-of-its-kind study of the effects of {A} and {B} on {actions}."
  - "Future work could examine {tradeoff} on {measure} for {setting}."
- Quote: "Future work could examine the tradeoff between frame rate and resolution on processing time for current game hardware" [P62].

## B. Results reporting

- How a figure is brought in and read: (1) pointer, "Figure 9 depicts the results." [P34]; (2) axes, "The x-axis is the frames per second, and the y-axis is the user score." [P34]; (3) series and error bars, "The data points are the average scores, shown with 90% confidence intervals." [P34]; (4) pattern with a number, "Notably, there is a marked “knee” in the curves for all three trendlines at 15 frames per second." [P34]; (5) overlap read as meaning, "overlap, suggesting comparable difficulty" [P34]; (6) implication, "This suggests there is no benefit to user performance" [P33]. Steps 1 and 5 recur in every results paragraph.
- Formats for statistics and numbers (each once):
  - Confidence intervals, no p-values: "shown with 90% confidence intervals" [P34].
  - Significance as a word, no test named: "a user base large enough to show statistical significance" [P7].
  - Non-significance as a word: "making the difference statistically insignificant" [P38].
  - Percent in parentheses after a group: "most (89%) users were male" [P31].
  - Change in parentheses: "(by nearly one unit)" [P34].
  - Likert: "on a 5 point scale" [P37].
  - Derived score in parentheses: "(hits ÷ shots taken)" [P32].
  - Resolution with an x: "1280x1024 pixels" [P29]; frame rate in words, abbreviated once: "7.5 frames per second (fps)" [P50].
- Tense, person, hedging: present for figure content, past for procedure. "the study", "this paper", "our" for discussion of others. Hedges: "likely", "suggests", "suggesting" (most frequent), "appears", "perhaps", "may". A number is followed by an interpretation sentence.
- Number load: no tables; values live in Figures 6-11. Prose numbers are frame rates (15, 7, 30 fps), percentages (89%, 74%, 60%) and a few unit changes. About 3-4 numbers per 100 words in Section 4; a typical results sentence carries one number.
- Most number-dense prose: "In particular, at 7 frames per second, users were nearly unable to hit the target in first-person and third-person linear perspectives" [P34].

## C. Characteristic words
1. afforded: "the full-field of vision afforded by the third-person isometric perspective" [P34].
2. Moreover: "Moreover, the perspective afforded to the user determines the performance degradation" [P7].
3. Furthermore: "Furthermore, the effects of frame rate on user performance vary" [P62].
4. Equally: "Equally significant, the trend lines are predominantly flat" [P33].
5. Notably: "Notably, there is a marked “knee” in the curves" [P34].
6. predominantly: "the trend lines are predominantly flat" [P33].
7. overlap (CIs): "the confidence intervals overlap making the difference statistically insignificant" [P38].
8. suggests / suggesting: "This suggests there is no benefit" [P33].
9. likely: "This is likely because the full-field of vision" [P34].
10. perhaps: "perhaps because the third-person perspective provides a clearer indication" [P60].
11. Contrary to: "Contrary to all these studies, our study adds" [P43].
12. Previous work: "Previous work within the context of computer games has concentrated primarily on" [P1].
13. In general: "In general, a higher frame rate affords smoother gameplay" [P3].
14. For example: "For example, for a shooting action, the deadline is the time it takes" [P10].
15. In particular: "In particular, for computer games, frame rate has a significant effect" [P7].
16. As is typical of: "As is typical of CS undergraduates, most (89%) users were male" [P31].
17. the converse: "the converse is true" [P62].
18. Authors as reporting subject: "The authors found", "The authors suggested" [P50, P52].
19. concluded (cited work): "It was concluded that decreasing frame rates decreases performance." [P56].
20. may (alternative cause): "may account for this disparity in confidence interval sizes" [P36].

## D. Against the reference profiles
(Rough counts, one read.)
- "we" per 1k words | neither (about 1 use) | "We hypothesize that the impact of frame rate and resolution varies" [P5].
- "our" per 1k words | neither (about 2 per 1k, mostly "our study") | "Our study expands upon definitions provided by Rouse" [P43].
- Related work tense | matches student | "Troy et al. [21] performed experiments" [P40]; "Yang and Olson [6] compared how" [P40].
- Own earlier work | matches advisor | "Claypool et al. [4] hypothesized that resolution impacts user performance" [P46].
- Hedges per 1k | neither (sparse, about 4-6 per 1k) | "This is likely because" [P34].
- "while" per 1k | matches student (about 2-3 per 1k) | "while navigating from one location to another takes a long time" [P11].
- Transition-initial sentences | matches advisor (about 4-5%) | "However, only two users participated" [P55]; "Furthermore, the effects" [P62].
- Citation rate per 1k | matches advisor (about 9 per 1k, above both) | "Numerous studies [1, 10, 12, 20, 22, 24, 25]" [P4].
- Oxford comma share | neither (mixed) | no serial comma: "Doom, Half-Life, Need for Speed and Flight Simulator" [P14]; serial comma: "World of Warcraft, Madden NFL, and Tomb Raider" [P14].
- Spaced units ("25 ms") per 1k | matches student | "a 500 msec minimum time-delay" [P19].
- "ms" / "milliseconds" per 1k | neither (uses "msec") | "500 msec" [P19].
- Headline N | matches student (spelled-out opener, no parenthetical) | "Twenty-seven users participated in the study" [P7].
- Person noun | matches advisor | "users" throughout; "players" only in "Players with PCs" [P3].
- Descriptives | neither (no M or SD) | "shown with 90% confidence intervals" [P34].
- Effect sizes | matches advisor (none reported).
- Caption style | matches student (fragment with final period) | "Figure 1: Shooting Level for Third-person Isometric Perspective."
- Definition before use | matches advisor (score defined in its own paragraph before the figures) | "The average score was computed for each action and each perspective." [P32].
- Conclusion future work | matches student | "Future work could examine the tradeoff between frame rate and resolution" [P62].
- Roadmap | matches advisor and student (same single semicolon-joined sentence) | "Section 2 introduces the canonical actions common to most games" [P8].
- Method sentence about the design | matches advisor | "this paper presents results of a carefully designed user study investigating the effects" [P6].
- Nominalizations per 1k | matches advisor (dense) | "the identification and isolation of fundamental gameplay actions" [P6].
- Numbers per 100 words | matches student (about 3-4 in Results) | "(89%)", "(74%)", "(60%)" [P31].

## E. If a writer with the student's habits imitated this paper
1. Writing "we" for design choices. The paper writes "this paper presents results of a carefully designed user study" [P6] and "The study uses a custom-built game" [P6].
2. Writing "we designed and executed a user study". Design is a fact about the game, in passive past: "was designed and implemented" [P15].
3. Adding p-values or test names. The paper reports only "statistically significant" and 90% confidence intervals [P7, P34].
4. Adding Bonferroni or dz effect sizes. None appear; results are interval overlap readings.
5. Writing figure results in past tense. They are present: "The three trend lines are distinct" [P33].
6. Using "players" or "participants" as the person noun. The paper says "users" almost everywhere [P31, P60].
7. Writing "ms" or "milliseconds". The paper writes "msec" with a space: "a 500 msec minimum time-delay" [P19].
8. Writing figure captions as noun phrases without a final period. The paper uses a fragment with a final period: "Figure 1: Shooting Level for Third-person Isometric Perspective."

## F. Register and word choice

Academic vocabulary (15, plainer alternative in brackets):
1. "pronounced" [noticeable]: "show pronounced differences compared with other multimedia studies" [P4].
2. "comparable" [similar]: "suggesting comparable difficulty in the shooting action" [P34].
3. "Equally significant" [equally important]: "Equally significant, the trend lines are predominantly flat" [P33].
4. "predominantly" [mostly]: "the trend lines are predominantly flat" [P33].
5. "canonical" [basic]: "discrete, canonical actions common to many games" [P1].
6. "restrict" [limit]: "Hardware and platform limitations restrict the display settings" [P1].
7. "afforded" [given]: "the full-field of vision afforded by the third-person isometric perspective" [P34].
8. "affords" [gives]: "a higher frame rate affords smoother gameplay" [P3].
9. "impending" [imminent]: "the more precise, impending shooting action" [P59].
10. "delay-resilient" [tolerant of delay]: "the less precise, more delay-resilient navigating action" [P59].
11. "degradation" [decline]: "the slope of degradation is more pronounced" [P59].
12. "appropriate" [suitable]: "generally appropriate statistical tests" [P44].
13. "generality" [breadth]: "making the generality of their results suspect" [P44].
14. "the converse is true" [the opposite holds]: "the converse is true" [P62].
15. "Contrary to" [unlike]: "Contrary to all these studies, our study adds" [P43].

Nominal style (8, verbatim):
1. "the identification and isolation of fundamental gameplay actions" [P6].
2. "the effects of frame rate and resolution on the perception of the users" [P37].
3. "the performance degradation and perceived quality at low frame rates" [P7].
4. "the same interactivity requirements as most computer games" [P4].
5. "a user base large enough to show statistical significance" [P7].
6. "the precision and the delay-resilience of the game action" [P62].
7. "making the difference statistically insignificant" [P38].
8. "the quality of service (QoS) for computer games" [P62].

Plain spots (3):
1. "Players with PCs will often adjust the display options in an ad-hoc fashion until the game “feels” right." [P3]
2. "Performance drops dramatically (by nearly one unit) below this rate" [P34]
3. "Or, a game may not feel playable with jerky playout, even if a user is able to achieve an acceptable score." [P37]

Verbs (10 most used):
(a) What the study or authors do: presents, provides, uses, defines, examined, compares, explores, adds, collected, expands. Typical quotes: "this paper presents results of a carefully designed user study" [P6]; "This paper defines game perspective as" [P13]; "The study uses a custom-built game" [P6]; "Our study expands upon definitions provided by Rouse" [P43].
(b) What the data show: shows, suggests, depicts, found, concluded, overlap, indicated, show, appears, suggested. Typical quotes: "Analysis for over 25 users shows that frame rate has a much greater impact" [P6]; "This suggests there is no benefit to user performance" [P33]; "Figure 9 depicts the results." [P34]; "It was concluded that decreasing frame rates decreases performance." [P56].

One-sentence fingerprint (5, verbatim, 25 words or fewer):
1. "Hardware and platform limitations restrict the display settings for most computer games, forcing a tradeoff between frame rate and resolution to achieve acceptable performance." [P1]
2. "Performance drops dramatically (by nearly one unit) below this rate and only increases modestly (about 1/2 unit) above this rate." [P34]
3. "Across the board, for games, the converse is true – frame rate significantly impacts user performance, while resolution does not statistically impact performance." [P62]
4. "Players with PCs will often adjust the display options in an ad-hoc fashion until the game “feels” right." [P3]
5. "Note that the results in Yang and Olson [6] and Schuemie’s study [9] seem contradictory." [P42]
