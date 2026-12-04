# Anatomy: Perspectives, Frame Rates and Resolutions: It's all in the Game (C-Conf-2009_perspective)
Source: FDG 2009 (ACM Foundations of Digital Games), group claypool_first; 6 numbered sections, 11 figures, 0 tables. Extraction notes: the top-level headings of Sections 2-4 are missing; three body passages landed in the caption list and are cited here as [X1] = Fig. 6 discussion (end of 4.1), [X2] = opening paragraph of 4.2 Navigating, [X3] = Fig. 11(a)/(c) discussion in 4.4 (its last sentence continues into [P38]).

## 1. Study type and thinking process
- Study type: user study (within-subjects lab experiment). A custom-built game and a Visual Basic test harness are the instruments, not the contribution.
- Research questions / goals (verbatim hypotheses, [P5]): "We hypothesize that the impact of frame rate and resolution varies depending upon the action required by the game. Specifically, we hypothesize: 1) the fundamental action of shooting requires the user to react to game events in a short amount of time and is greatly impacted by frame rate; in contrast, 2) the fundamental action of navigating is more forgiving of delayed or inaccurate user response, hence is less impacted by frame rate; 3) resolution, while important for improving the appearance of a game, has relatively little impact on performance; and 4) hypotheses 1-3 hold across different game genres categorized by the perspective as identified by the camera angle and by the visual size of objects in relationship to the camera." Goal (inferred): extend FPS-only frame rate/resolution results to "many computer games" through a perspective taxonomy. The hypotheses are never revisited by number.
- Motivation chain:
  - Context: games "continue to drive innovation in multimedia", from desktop hardware to hand-held devices [P2].
  - Problem: hardware forces "a direct tradeoff between resolution and frame rate"; PC players tune "in an ad-hoc fashion until the game “feels” right", while console players cannot [P3].
  - Gap, tiered by interactivity: numerous video studies -> fewer interactive-multimedia studies -> "The few known studies [3, 5]" on games, all FPS only [P4]; "a quantitative understanding ... is missing" [P5].
  - This paper: four hypotheses [P5]; "a carefully designed user study" built on a perspective taxonomy plus isolated actions [P6].
  - Approach: Game Maker game with 6 levels (2 actions x 3 perspectives); the harness randomizes frame rate and resolution and logs score and opinions [P6, P15, P24].
  - Findings: frame rate dominates performance and playability, a “knee” at 15 frames per second, shooting slightly more sensitive, isometric easiest; resolution has no performance effect and only a non-significant upward trend in quality [P7, P34, P38, P59].
  - Implications: guide players' settings and purchases, hardware and device designers, game designers; game QoS "appears to be significantly different" from video [P1, P58, P62].
- Design decisions with their stated justification (decision | reason given | quote):
  - Perspective taxonomy (camera placement + change in object size) | generalize beyond one genre | "our approach allows generalization to many computer games" [P6]
  - Isolate two canonical actions that differ in deadline and precision | expected to differ in frame-rate sensitivity | "identification and isolation of fundamental gameplay actions" [P6]
  - Custom game with 6 parallel levels instead of a commercial title | repeatable, isolated tests | "to allow repeated testing ... for each game action (navigation and shooting) in isolation" [P15]
  - Normalize motion and firing (4 s to cross the room, 2 s full turn, 1 s to the sword, 500 msec between bullets) | fair comparison across perspectives | "normalized to ensure a fair comparison across the levels" [P15, P23]
  - Empty square rooms | movement not constrained | "to ensure that avatar actions were not especially restricted" [P16]
  - Sword at a fixed distance, decoys placed at random | constant difficulty | "to ensure consistency in the difficulty of the navigation action" [P18]
  - 500 msec minimum between shots | force aiming | "To encourage the user to aim before firing" [P19]
  - Shooting score = hits x accuracy | no reason given | "measured by the number of hits times accuracy" [P19]
  - Randomize level, frame rate and resolution inside each perspective block | avoid order patterns | "to minimize any coincidental effects from a particular pattern of display settings" [P27]
  - Two unscored practice ("dummy") rounds at the best settings | familiarization | "provided user with basic experience with the game" [P26]
  - 15 s rounds | no reason given | "Each game session was run for fifteen seconds" [P27]
  - Seat users one computer apart | reduce distraction | "to reduce distraction from adjacent people" [P29]
  - Plot only playability vs frame rate and quality vs resolution | each IV's "primary effect" | "only the playability versus frame rate and quality versus resolution analysis is shown" [P37]
- User study:
  - IVs and levels: frame rate 7, 15, 30 frames per second (only the top level, 30, is named in Method; the full set appears in Results text and Fig. 7/9 ticks); resolution 800x600 vs 1280x1024 (Fig. 8/10/11 ticks); perspective = first-person (linear), third-person linear, third-person isometric; action = navigation, shooting.
  - Design: within-subjects full factorial, 3 x 2 x 3 x 2 = 36 rounds per user (inferred: "twelve game sessions" per perspective = 2 actions x 3 frame rates x 2 resolutions). Perspectives were "executed sequentially" as blocks with random order inside each block; whether block order was counterbalanced is not stated.
  - Performance DVs: navigation = swords collected per 15 s round; shooting = hits x accuracy, "accuracy = hits ÷ total shots fired".
  - QoE DVs: after every round, playability and picture quality on 5-point radio buttons, "Worst (1)" ... "Best (5)", with the prompts "Rate the game playability:" and "Rate the picture quality:" (Fig. 5 UI).
  - N = 27 ("over 25" in the abstract); mostly CS undergraduates; 89% male; 74% aged 16-25; 60% play 6+ h/week; about a quarter casual, about half "hardcore or almost hardcore".
  - Recruitment: campus flyers, oral announcements in courses, email to student groups. Compensation: raffle of $25 Best Buy gift certificates; extra credit in select courses.
  - Session length: about 15 minutes per user, 15 s per round. Hardware: campus lab; Dell Precision 380, Pentium D 3.0 GHz Dual Core, 2 GB RAM, Dell 1907 flat panel, default 1280x1024; harness in Visual Basic, game in Game Maker v6.
  - Questionnaires: pre-study demographics (gender, age group, hours/week, gamer self-rating, optional email; Fig. 4); per-round opinion dialog headed "Game 1 / 38" (36 rounds + 2 practice, inferred).
  - Practice: two dummy rounds (one per action) at 30 frames per second and 1280X1024, preceded by control instructions; "No user performance data was collected". Exclusions, consent and IRB: not reported. The "qualitative user comments" the harness collected are never reported.
- Analysis actually performed and order of presentation:
  - Descriptives only: demographic percentages; per-condition mean score or rating with 90% confidence intervals; mean score by weekly-hours bin (bars, no CIs). No inferential test anywhere. "Statistically insignificant" means overlapping 90% CIs. Hours vs score is "generally correlated" with no coefficient given.
  - Order: 4.1 Demographics [P31] -> score definitions [P32] -> experience effect, Fig. 6 [X1] -> 4.2 Navigating: frame rate (Fig. 7), then resolution (Fig. 8) -> 4.3 Shooting: frame rate (Fig. 9), then resolution (Fig. 10), then an aside on CI width [P36] -> 4.4 Player Perception: playability vs frame rate (Fig. 11a, c), then quality vs resolution (Fig. 11b, d).
  - Each results paragraph: walk through the axes and data sets -> compare perspectives by CI overlap -> name the threshold (“knee”) -> give the size in score units -> offer one causal guess ("likely because").
- How claims are scoped, generalized and hedged:
  - Generality comes from the taxonomy ("many computer games can be classified as one of three types" [P13]); results are then stated universally: "This trend holds for all game perspectives and user actions." [P59]
  - Novelty and contrast words are strong: "first-of-its-kind study" [P59], "dramatically different" [P62], "remarkably different" [P7], "Across the board" [P62].
  - Mechanisms are hedged: "likely because" [P34], "perhaps because" [P60], "may account for" [P36]; every CI reading uses "suggesting" or "This suggests".
  - Ranges bound the claims ("resolutions from 800x600, a low-end computer setting, up to 1280x1024, a higher-end setting" [P59]); significance is claimed "for most of the data analyzed" [P7]; sample skew is treated as normal ("As is typical of CS undergraduates" [P31]), not flagged.

## 2. Section-by-section move map
(Top-level headings of 2-4 not extracted; their content is described in [P8]. Subsections carry the visible headings.)
### Abstract - one paragraph covering the whole arc: constraint -> prior work -> gap -> study -> method -> findings -> stakeholders
[P1] Full-arc abstract: tradeoff -> prior work less interactive -> prior game work narrow -> "This paper provides" -> taxonomy -> custom game -> result for "over 25 users" -> opinions -> stakeholders | template: "{Constraint} restrict {settings}, forcing a tradeoff between {A} and {B} to achieve {goal}. Previous work has explored the effects of {A} and/or {B} on {domain}, but most of these are less {property} than {target}. This paper provides a detailed study of the effects of {A} and {B} on {units}. Analysis for over {N} users shows that {A} has a much greater impact on {DV} than does {B} across all {conditions}. These insights ... can guide {stakeholder1} in {choice}, and inform {stakeholder2} in {task}."
### 1 Introduction - motivate the tradeoff, tier prior work by interactivity, state gap + 4 hypotheses, approach, results preview, roadmap
[P2] Context: games as the engine of multimedia and hardware innovation, desktop to hand-held | template: "{Domain} continue to drive innovation in {field}, spurring {X} and pushing the envelope on {Y}."
[P3] Problem: the two IVs as key factors, their direct tradeoff, how PC vs console players cope | template: "{A} and {B} are key factors that determine {outcome}. In general, a higher {A} affords {benefit} than a lower {A} ... In fact, there is typically a direct tradeoff between {B} and {A}, with ... Players with {platform1} will often {cope}; players with {platform2} typically do not have such an option, but instead hope ..."
[P4] Prior-work cascade by interactivity, each tier with "In general ... found" and a "However" | template: "Numerous studies [{refs}] have examined {relation} for users passively {task}. In general, these studies found {f}. However, {task} does not have the same {requirement} as most {target}. Fewer studies [{refs}] ... The few known studies [{refs}] ... show pronounced differences ... However, even these studies are limited in scope in that they apply only to {narrow genre}."
[P5] Gap statement + four inline hypotheses (H4 = generalization across perspectives) | template: "In spite of {popularity}, a quantitative understanding of {interplay} across {breadth} is missing. We hypothesize that {general}. Specifically, we hypothesize: 1) {H1}; in contrast, 2) {H2}; 3) {H3}; and 4) hypotheses 1-3 hold across {dimension}."
[P6] This paper + novelty over prior work + instrument preview | template: "To evaluate our hypotheses, this paper presents results of a carefully designed user study investigating {effects}. Unlike in previous studies where {limitation}, our approach allows generalization to {scope} using: 1) {novelty1}; and 2) {novelty2}. The study uses a custom-built {instrument} ... A test harness {collects} ..."
[P7] Results preview: N, headline contrast with other media, then graded findings | template: "{N in words} users participated in the study, providing a user base large enough to show statistical significance for most of the data analyzed. Analysis shows {effects} to be remarkably different for {domain} than for {other}. In particular, ... Additionally, ... Moreover, ... {B} has little impact on {DV}, regardless of {factors}, but has modest impact on {QoE}."
[P8] Roadmap in one semicolon-list sentence | template: "The rest of this paper is organized as follows: Section 2 introduces ...; Section 3 presents the overall methodology applied for conducting the study; Section 4 provides the results and analyzes the data; Section 5 discusses our work in the context of other related work; and Section 6 highlights the main contributions and summarizes the conclusions."
### 2 [heading not extracted] - conceptual framework (actions + perspective taxonomy); no lead-in paragraph, opens directly with 2.1
### 2.1 Gameplay Actions - define the two canonical actions and the axes they vary on
[P9] Definition: two action categories, each "is defined as the task of" + examples | template: "Many {X} in {scope} (as opposed to {other}) fall into one of two broad categories: {A} or {B}. {A} is defined as the task of {def}. Examples of {A} include {e1}, {e2}, or {e3}."
[P10] Axes: deadline and precision, each glossed with "For example" | template: "These actions vary along two primary axes, {ax1} and {ax2}. {Ax1} is the {def} – {gloss}. For example, for a {action}, the {ax1} is {instance}."
[P11] Contrast the actions on the axes | template: "{A} and {B} actions have disparate {ax1} and {ax2} requirements. For example, {A} generally has relatively high {ax2} and tight {ax1} requirements, meaning ... {B}, on the other hand, requires ... {Ax1} and {ax2} together define {construct}."
### 2.2 Game Perspectives - restate the gap, define and enumerate the taxonomy
[P12] Mini-gap + "This paper compares" | template: "Previous work has studied {effect} on {narrow} [{refs}] and for {narrow2} [{ref}]. However, to the best of our knowledge, there has been no systematic comparison of these effects across {broad}. This paper compares ... based on a novel, generalized, {basis}-based classification."
[P13] Formal two-part definition | template: "This paper defines {term} as: (1) {component1}, and (2) {component2}. Based on this definition, many {items} can be classified as one of three types:"
[P14] Numbered taxonomy with commercial examples + naming shorthand | template: "1. {Type}. In the {type}, the camera {placement} and {object-size behavior} giving {effect}. Examples of games with a {type} include {Title1}, {Title2}, and {Title3}. For the rest of the paper, the {long} is referred to as the {short}."
### 3 [heading not extracted; "the overall methodology", P8] - instrument, harness, setting, recruitment; opens directly with 3.1
### 3.1 Game Development - custom levels per perspective x action, metrics, normalization
[P15] Overview: purpose of custom game, tool, normalization claim | template: "A custom game with {k} parallel starting levels was designed and implemented to allow repeated testing of {effects} for each {factor} ({levels}) in isolation, under {factor2} ({levels}). The game was developed using {tool}, with {assets}. Variables such as {params} ... were normalized to ensure a fair comparison across ..."
[P16] Condition spec (run-in head "Third-person Isometric Perspective."): room, rationale, avatar and controls | template: "{Perspective}. Two levels specific to the {A} and {B} actions in {perspective} were created. Both levels used {environment}. No {X} were placed in the room to ensure that {reason}. The avatar, represented by {sprite}, had {controls}, using {keys}."
[P17] Detail continuation (sentence split by footnote "1http://www.gamemaker.nl/"): wall stop, bobbing sprite as motion cue | template: "No forward progress was allowed after {event}. To give the user the illusion of {effect} the {object} {behavior}."
[P18] Navigation task + metric | template: "The {A} level required the user to {task}. The size for all object sprites was set to {n}x{n} pixels, and {target} was always placed {constraint} to ensure consistency in the difficulty of the {A} action. ... Performance for this level was measured by {metric}."
[P19] Shooting task + metric formula + figure pointer | template: "The {B} level required the user to {task}. To encourage the user to {behavior}, {mechanic} was disabled by having a {n} msec minimum time-delay between {events}. Performance for this level was measured by {metric}, where {formula}. Figure {n} shows a screenshot of the {level}."
[P20] Second condition described by difference ("similar to", "In addition", "in lieu of") | template: "{Perspective}. Two levels ... were created. Both levels used {X}, similar to the {other} levels. In addition, ... A {object} was used to represent {view}, in lieu of the {object} used in the {other}."
[P21] Equivalence of tasks and metrics + figure pointer | template: "The {A} and {B} levels were designed similarly to the {other} {A} and {B} levels respectively, with correspondingly identical performance metrics. Figure {n} shows a screenshot of the {level}."
[P22] Third condition by difference + figure pointer | template: "... {object} was used in lieu of the {object} from the {other} ... In all other regards these levels were identical to those designed for the other perspectives. Figure {n} shows a screenshot of ..."
[P23] Normalization (run-in head "Normalization."): concrete timing constants | template: "Normalization. All levels were normalized based on the {reference} levels. In particular, for each level the {param} was set such that it took {n in words} seconds to {action} ... For {B}, the {param} was set to {n} msec."
### 3.2 Test Harness - software, demographics, practice, session flow and randomization, per-round questionnaire
[P24] Harness overview list | template: "The test harness, implemented in {language}, managed: {list}. The harness also included a built-in mechanism to capture and record {data} for each {unit}."
[P25] Demographic items + figure | template: "User demographics were gathered in advance of each experimental run conducted by the user, and included {items}. Figure {n} shows a screenshot of the interface used to gather the user demographics."
[P26] Practice rounds | template: "User preparation was facilitated by a brief screen that informed the participants on {info} ({value}), and two dummy tests, one each for {A} and {B}, respectively ... No user performance data was collected for these dummy tests."
[P27] Session flow + randomization rationale | template: "The test harness invoked each game level for a total of {n in words} game sessions. ... The selection of {factors} was randomized to minimize any coincidental effects from {pattern}. Each game session was run for {n in words} seconds, and {DV} was recorded at the end of each session."
[P28] Per-round questionnaire + figure | template: "Users were presented with a brief questionnaire at the end of each game session. This questionnaire recorded qualitative information on {Q1} and {Q2}. Figure {n} shows a screenshot of the qualitative interface."
### 3.3 Experiment Environment - place, machines, seating, duration (one paragraph)
[P29] Setting spec | template: "The experiments were conducted in a {place}, with {model} {CPU} computers with {display}. Each computer had {RAM} and a default resolution of {WxH} pixels. Users were kept {constraint} to reduce {confound}. Each complete run of one user through all game levels took approximately {n} minutes."
### 3.4 User Solicitation - recruitment channels and incentives (one paragraph)
[P30] Recruitment + compensation | template: "Participants for the user study were solicited through {channel1}, {channel2}, and through {channel3}. Volunteers were enticed with: (1) {incentive1}, and (2) {incentive2}."
### 4 [heading not extracted; "the results", P8] - descriptives, then one subsection per action, subjective ratings last; opens directly with 4.1
### 4.1 Demographics - sample, score definitions, experience effect
[P31] Sample with percentages in parentheses | template: "In total, the study was under-taken by {N} users, most {population}. As is typical of {population}, most ({p}%) users were {attr}, and the majority ({p}%) ... Most ({p}%) users claimed ..., and this time generally correlated with user performance. About a quarter of the users rated themselves as {c1}, while about half ..."
[P32] Score definitions recap | template: "The average score was computed for each {f1} and each {f2}. For the {A} action, user score was {metric}. For the {B} action, user score was {metric} ({formula})."
[X1] Experience effect, Fig. 6 | template: "Figure {n}(a) depicts the average score versus {X} for {A} and Figure {n}(b) depicts ... for {B}. From the Figures, the scores for users that {g1} are higher than the scores for users that {g2}. This trend holds for both {A} and {B} and is especially pronounced for the {condition}."
### 4.2 Navigating - navigation score vs frame rate, then vs resolution
[X2] Figure walkthrough + CI-based reading | template: "User performance (score) was analyzed for the {A} action for the independent variable of {IV}. Figure {n} depicts the results. The x-axis is the {X}, and the y-axis is the {Y}. The three data sets are for {c1}, {c2} and {c3}. The data points are the average scores, shown with 90% confidence intervals. The three trend lines are distinct, suggesting {claim}. The overlap in confidence intervals for {c2} and {c3} suggests that {claim}."
[P33] Resolution figure via "same as"; flat lines -> no benefit | template: "User performance for the {A} action was analyzed for the independent variable of {IV2}, depicted in Figure {n}. The y-axis and data sets are the same as for Figure {m}. ... the trend lines are predominantly flat, with overlap in confidence intervals for {l1} and {l2} ... This suggests there is no benefit to user performance for different {IV2}."
### 4.3 Shooting - shooting score vs frame rate (knee), vs resolution, aside on CI width
[P34] Walkthrough + perspective comparison + cause + knee + sizes + extreme case | template: "... This is likely because {mechanism}. ... Notably, there is a marked “knee” in the curves for all three trendlines at {v} frames per second. Performance drops dramatically (by nearly {k} unit) below this rate and only increases modestly (about {k2} unit) above this rate. In particular, at {v2} frames per second, users were nearly unable to {task} in {c1}, but could still play reasonably well in {c2}."
[P35] Mirror of [P33] for shooting | template: "User performance for the {B} action was also analyzed for the independent variable of {IV2}, depicted in Figure {n}. The y-axis and data sets are the same as for Figure {m}. ... As for the {A} action, this suggests that there is no benefit to user performance for different {IV2}."
[P36] Aside on CI width with speculative cause | template: "It is notable that the confidence intervals for {c} are considerably larger than the confidence intervals for the other two {conditions} (not shown). The range of scores in Figure {n} suggests that {covariate} may account for this disparity in confidence interval sizes."
### 4.4 Player Perception - subjective playability and picture quality
[P37] Motivate subjective DVs with counter-examples; justify plotted subset; axis walkthrough | template: "Performance, as determined by {objective}, does not necessarily determine {subjective}. For example, ... Or, ... So, the effects of {IVs} on the perception of the users was analyzed. User opinions on {Q1} and {Q2} (see Figure {n}) were gathered on a {k} point scale for each {f1} and {f2}. Since the primary effect of {IV1} is to reduce {Q1} ..., only the {Q1} versus {IV1} and {Q2} versus {IV2} analysis is shown in Figure {m}."
[X3] Playability vs frame rate parallels performance, plus one named exception | template: "Figure {n}(a) and Figure {n}(c) depict the effects of {IV} on {Q} for {A} and {B}, respectively. The {Q} rating trends are similar to those for performance in that there is a definite “knee” in the trendlines at {v} frames per second. However, while ... The one exception, seen at the left of Figure {n}(c), is that ..."
[P38] Quality vs resolution: flat, slight slope, CIs overlap | template: "Figure {n}(b) and Figure {n}(d) depict the effects of {IV2} on {Q2} for {A} and {B}, respectively. The {Q2} rating trends are similar to those for performance in that the trendlines are predominantly flat. There is a slight upward slope as {IV2} increases from {l1} to {l2}, but the confidence intervals overlap making the difference statistically insignificant."
### 5 Related Work - placed after Results; three run-in-headed groups ("Perspective.", "Resolution.", "FrameRate."); one study per paragraph; each group ends with a "how ours differs" closer
[P39] Group head + single-study summary | template: "{Topic}. {Author} [{n}] defined and compared {X} and {Y} in {domain}. He explained {a}, and discussed {b} with various examples."
[P40] Two studies, question -> conclusion each | template: "{A} et al. [{n}] performed experiments to determine if {question}. It was concluded that {finding}. In general, ... {A2} and {B2} [{n2}] compared how {X} affected two actions: {a1} and {a2}. {Finding} was found to be much faster than ..., but ..."
[P41] Study summary | template: "{A} [{n}] studied the effects of {X} in a {system} to determine how it impacted {DV}. Their results suggested {finding}."
[P42] Reconcile an apparent contradiction | template: "Note that the results in {A} [{n}] and {B}’s study [{m}] seem contradictory. However, in {B}’s study participants {task1} as opposed to {task2} as in {A}’s study."
[P43] Group closer | template: "Our study expands upon definitions provided by {A} [{n}], and explores their effect through user studies. ... Contrary to all these studies, our study adds {X} and varies {Y} when measuring {DV}."
[P44] Group head + detailed study (IV levels, result) + small-N critique | template: "{Topic}. {A} and {B} [{n}] explored the trade-off between {X}, {Y}, and {Z} for users {task}. ... The independent variables were {levels}. {Finding}. Although their analysis included generally appropriate statistical tests, they had only {n in words} users making the generality of their results suspect."
[P45] Own-lab work cited in third person | template: "{Student} and Claypool [{n}] studied the impact of {X} on {stimuli}, specifically {c1} and {c2}. Users watched and rated ... The authors found that {finding}."
[P46] Own prior work in third person | template: "Claypool et al. [{n}] hypothesized that {claim}. Users were tested in {setup}. Overall, {X} had no statistical impact on {DV}, except when {condition}."
[P47] Study summary | template: "{A} et al. [{n}] studied the effects of {X} on {tasks}. Study with {stimulus} concluded that in general, {finding}, but {exception}."
[P48] Study summary | template: "{A} et al. [{n}] studied how {X} affect {task}. Users were asked to {task}, using {levels}. Overall, it was found that {finding}."
[P49] Group closer | template: "These studies were significant in that they show {finding}. Our study differs primarily in that {diff1}, {diff2}, and {diff3}, appropriate for {context}."
[P50] Group head + study with levels and stats summary | template: "{Topic}. {A} and {B} [{n}] examined the effects of {X} and {Y} on {users} tasked with {task}. The independent variables were frame rates of {l1}, {l2} and {l3} frames per second (fps) and ... While the effects of {X} were statistically significant, there was minimal difference between ..."
[P51] Study + "Interestingly" aside on relevance to games | template: "{A} and {B} [{n}] studied {task} with varying {f1}, {f2} and {f3}. The effects of {X} on {DV} ({operationalization}) were found to be statistically significant. Interestingly, {factor}, not commonly available in computer games, ..."
[P52] Study + "Contrary to earlier findings" | template: "{A} et al. [{n}] examined {DV} ... in the context of {setting}. Users watched {stimuli} in which {manipulation} until {criterion}. Contrary to earlier findings, the authors found {f1}, and found {f2} were acceptable {p}% of the time."
[P53] Study with levels | template: "{A} et al. [{n}] studied the effects of {X} on {DV}. Users watched and rated {n in words} videos ... at {l1}, {l2} and {l3} fps on a display of {WxH} pixels. The effects of {X} on {DV} was statistically significant but ..."
[P54] Study naming the test used | template: "{A} and {B} [{n}] examined the degree to which users could {task} over degraded {X}. {N in words} users were trained ... Analysis of the data included ANOVA tests and showed {finding}."
[P55] Study + small-N critique (stray Fig. 11 subcaptions inside) | template: "{A} [{n}] examined the effects of {X} and {Y} on the ability to {task}. ... The author suggested {finding}. However, only {n in words} users participated in the study so the conclusions may not be statistically valid."
[P56] Study summary | template: "{A} [{n}] examined the importance of {X} on {DV} in {domain}. Users were shown {stimulus} ..., shown at frame rates ranging from {l1} up to {l2} frames per second. It was concluded that {finding}."
[P57] Group closer | template: "These studies are significant in that they suggest {finding}. As for {other group}, our study has more users, a wider range of {X} and deals with more interactive games."
### 6 Conclusion - re-motivate, restate contribution and numeric findings, explain, contrast with prior media, implications, one-sentence future work
[P58] Re-motivation + numbered stakeholders | template: "A {artifact} will often run simultaneously on platforms with varying {capabilities}, such as {p1}, {p2} and {p3}. ... An understanding of {effects} is critical for: (1) {stakeholder1} to {benefit1}; (2) {stakeholder2} to {benefit2}; and (3) {stakeholder3} to {benefit3}."
[P59] Contribution + headline findings with thresholds | template: "This paper presents a first-of-its-kind study of {effects} on {units}, across {conditions}. The analysis shows that {A} has a much greater impact on {DV} than does {B}. This trend holds for all {factors}. In general, {DV} shows a marked drop ... below {v} frames per second with a modest increase from {v} to {v2} frames per second."
[P60] Perspective findings + mechanism | template: "Users perform the best in {c1} for both {A} and {B}, regardless of {IVs}. The {c1} affords the user {mechanism}, while in {c2} ... Users perform somewhat better in {c2} than in {c3} for {A}, perhaps because {mechanism}."
[P61] Subjective summary | template: "Analysis of the subjective opinions on {Q1} shows a trend for user {Q1} ratings versus {IV1} similar to that for performance versus {IV1}, while analysis of {Q2} shows ... However, the user ratings show a slight upward trend as {IV2} increases from {l1} to {l2}."
[P62] Contrast with prior media -> device and designer implications -> future work | template: "The overall results presented in this paper, while re-affirming some of the results presented in [{refs}], are dramatically different from those obtained for previous research that {scope}. ... Across the board, for games, the converse is true – {finding}. This contrast suggests there may be challenges in {problem} ... This suggests that {stakeholder} need to make informed decisions that ... Future work could examine {d1}, or {d2}."

## 3. Signature phrasing (verbatim quotes, each <= 25 words, with [P#])
**section openers**
- "Computer games continue to drive innovation in multimedia, spurring the design of new desktop hardware to support the latest game innovations ..." [P2]
- "Many player actions in real-time (as opposed to turn-based) games fall into one of two broad categories: navigating or shooting." [P9]
- "Previous work has studied the effects of frame rate and resolution on specific game actions for individual games [4, 3] and for specific genres [5]." [P12]
- "A custom game with six parallel starting levels was designed and implemented to allow repeated testing of the effects of frame rate and resolution ..." [P15]
- "In total, the study was under-taken by 27 users, most undergraduates in the computer science (CS) department." [P31]
- "Performance, as determined by how well users can shoot and navigate, does not necessarily determine how appealing a game looks or how playable it feels." [P37]
- "Perspective. Rouse [17] defined and compared first-person and third-person perspectives in video games." [P39]
- "A computer game will often run simultaneously on platforms with varying processing and display capabilities, such as a PC, game console and hand-held game device." [P58]
**paragraph openers**
- "Frame rate and resolution are key factors that determine game performance." [P3]
- "Numerous studies [1, 10, 12, 20, 22, 24, 25] have examined the relationship between frame rate and resolution and perceived quality ..." [P4]
- "In spite of the wide-spread popularity of games, a quantitative understanding of the interplay between frame rate and resolution, and user-level actions ... is missing." [P5]
- "To evaluate our hypotheses, this paper presents results of a carefully designed user study investigating the effects of frame rate and resolution ..." [P6]
- "Twenty-seven users participated in the study, providing a user base large enough to show statistical significance for most of the data analyzed." [P7]
- "The rest of this paper is organized as follows: Section 2 introduces the canonical actions common to most games ..." [P8]
- "These actions vary along two primary axes, deadline and precision." [P10]
- "Normalization. All levels were normalized based on the first-person navigation and shooting levels." [P23]
**transitions**
- "In fact, there is typically a direct tradeoff between resolution and frame rate, with higher resolutions resulting in lower frame rates ..." [P3]
- "However, watching video, even in a video-conference, does not have the same interactivity requirements as most computer games." [P4]
- "However, even these studies are limited in scope in that they apply only to the narrow game genre of first-person shooters ..." [P4]
- "However, to the best of our knowledge, there has been no systematic comparison of these effects across different games and game genres." [P12]
- "Navigating, on the other hand, requires high precision but has a relatively looser deadline than typical shooting actions ..." [P11]
- "So, the effects of frame rate and resolution on the perception of the users was analyzed." [P37]
- "Note that the results in Yang and Olson [6] and Schuemie’s study [9] seem contradictory." [P42]
**introducing figures/tables**
- "Figure 1 shows a screenshot of the third-person isometric shooting level." [P19]
- "User performance (score) for the shooting action was analyzed for the independent variable of frame rate. Figure 9 depicts the results." [P34]
- "The x-axis is the frames per second, and the y-axis is the user score." [P34]
- "The three data sets are for the third person isometric, third-person linear and first-person perspectives." [P34]
- "The data points are the average scores, shown with 90% confidence intervals." [P34]
- "User performance for the navigating action was analyzed for the independent variable of resolution, depicted in Figure 8." [P33]
- "The y-axis and data sets are the same as for Figure 7." [P33]
- "The y-axes are user ratings (1 being low to 5 being high) and the x-axes are either the frame rates or the resolutions." [P37]
- "Figure 6(a) depicts the average score versus hours played for shooting and Figure 6(b) depicts the average score versus hours played for navigating." [X1]
**reporting results and numbers**
- "Notably, there is a marked “knee” in the curves for all three trendlines at 15 frames per second." [P34]
- "Performance drops dramatically (by nearly one unit) below this rate and only increases modestly (about 1/2 unit) above this rate." [P34]
- "In particular, at 7 frames per second, users were nearly unable to hit the target in first-person and third-person linear perspectives ..." [P34]
- "This suggests there is no benefit to user performance for different resolutions." [P33]
- "As is typical of CS undergraduates, most (89%) users were male, and the majority (74%) between the ages of 16-25 years." [P31]
- "This trend holds for both shooting and navigating and is especially pronounced for the third-person isometric perspective." [X1]
- "The analysis shows that frame rate has a much greater impact on user performance than does resolution." [P59]
- "Resolution has little impact on performance, regardless of action or perspective, but has modest impact on perceived quality." [P7]
**statistical reporting**
- "There is a slight upward slope as resolution increases from 800x600 to 1280x1024 pixels, but the confidence intervals overlap making the difference statistically insignificant." [P38]
- "The scores for third-person isometric are generally higher than the other two perspectives and the confidence intervals do not overlap." [P34]
- "The trend lines (and confidence intervals) for the first-person and third-person linear perspectives overlap, suggesting comparable difficulty in the shooting action at all frame rates." [P34]
- "Equally significant, the trend lines are predominantly flat, with overlap in confidence intervals for 1280x1204 and 800x600 resolutions for each data set." [P33]
- "... with separation in the confidence intervals at 7 frames per second and 30 frames per second." [X2]
- "The overlap in confidence intervals for the third-person linear and first-person perspectives suggests that navigating is similarly difficult for these perspectives." [X2]
**describing the game/system**
- "Navigating is defined as the task of moving an avatar across a terrain from a start location to a destination location." [P9]
- "Examples of games with a first-person linear perspective include Doom, Half-Life, Need for Speed and Flight Simulator." [P14]
- "The game was developed using Game Maker v6, with stock art taken from Game Maker and select video games." [P15] (footnote 1 after "v6" gives the URL)
- "No walls or obstacles were placed in the room to ensure that avatar actions were not especially restricted." [P16]
- "To encourage the user to aim before firing, rapid firing was disabled by having a 500 msec minimum time-delay between shots." [P19]
- "Performance for this level was measured by the number of hits times accuracy, where accuracy = hits ÷ total shots fired." [P19]
- "... the room size was set such that it took four seconds to travel from one end of the room to the other" [P23]
**describing procedure/participants/hardware**
- "The test harness invoked each game level for a total of thirty six game sessions." [P27]
- "The selection of the levels, frame rates and resolutions was randomized to minimize any coincidental effects from a particular pattern of display settings." [P27]
- "Each game session was run for fifteen seconds, and user performance was recorded at the end of each session." [P27]
- "No user performance data was collected for these dummy tests." [P26]
- "Users were kept at least one computer apart to reduce distraction from adjacent people." [P29]
- "Each complete run of one user through all game levels took approximately 15 minutes." [P29]
- "Volunteers were enticed with: (1) raffles for $25 Best Buy gift certificates, and (2) extra credit for select academic courses." [P30]
**citing prior work**
- "Claypool et al. [4] hypothesized that resolution impacts user performance in first-person shooters when identifying distant or camouflaged objects." [P46]
- "Tripathi and Claypool [20] studied the impact of resolution on videos with different content, specifically high-motion videos and low-motion videos." [P45]
- "The few known studies [3, 5] that examined the effects of frame rate and resolution on users playing games show pronounced differences ..." [P4]
- "Contrary to earlier findings, the authors found users preferred higher resolutions to higher frame rates ..." [P52]
- "Our study expands upon definitions provided by Rouse [17], and explores their effect through user studies." [P43]
- "Contrary to all these studies, our study adds the third-person linear perspective and varies display settings (frame rate and resolution) when measuring user performance." [P43]
- "These studies were significant in that they show resolution has a modest effect on performance and more significant impact on quality." [P49]
- "Our study differs primarily in that our user base is substantially larger than many of the studies ..." [P49]
**hedging/limiting**
- "This is likely because the full-field of vision afforded by the third-person isometric perspective makes it easier to locate the target." [P34]
- "The range of scores in Figure 6 suggests that time spent playing per week may account for this disparity in confidence interval sizes." [P36]
- "Users perform somewhat better in third-person linear than in first-person for navigating, perhaps because the third-person perspective provides a clearer indication of collisions ..." [P60]
- "... as the quality of service (QoS) for computer games appears to be significantly different than for other forms of multimedia." [P62]
**limitations** (none stated for the paper's own study; closest moves)
- "It is notable that the confidence intervals for the third-person isometric perspective are considerably larger than the confidence intervals for the other two perspectives ..." [P36]
- "Although their analysis included generally appropriate statistical tests, they had only four users making the generality of their results suspect." [P44]
- "However, only two users participated in the study so the conclusions may not be statistically valid." [P55]
**future work**
- "Future work could examine the tradeoff between frame rate and resolution on processing time for current game hardware ..." [P62]
- "... or the effects of extremely low resolutions for, say, mobile devices." [P62]
**conclusion closers**
- "This paper presents a first-of-its-kind study of the effects of frame rate and resolution on the most prevalent game actions, shooting and navigating ..." [P59]
- "Across the board, for games, the converse is true – frame rate significantly impacts user performance, while resolution does not statistically impact performance." [P62]
- "This suggests that game designers need to make informed decisions that weigh in the impact of perspective and the actions during game design ..." [P62]
- "User performance is not affected by resolutions from 800x600, a low-end computer setting, up to 1280x1024, a higher-end setting." [P59]
**abstract sentences**
- "Hardware and platform limitations restrict the display settings for most computer games, forcing a tradeoff between frame rate and resolution to achieve acceptable performance." [P1]
- "Previous work has explored the effects of frame rate and/or resolution on a variety of multimedia applications, but most of these are less interactive ..." [P1]
- "This paper provides a detailed study of the effects of frame rate and resolution on discrete, canonical actions common to many games, shooting and navigation." [P1]
- "Analysis for over 25 users shows that frame rate has a much greater impact on user performance than does resolution ..." [P1]
- "These insights into the effects of frame rates and resolution on user performance and opinions can guide game players in their choice ..." [P1]

## 4. Figures and tables
All 11 figures are single-column floats; there are no tables. Captions are Title-Case noun-phrase fragments ending with a period; subfigure labels read "(a) {Fragment}" with no period. Figures 2-4, 8 and 9 were not opened; their descriptions come from the text, from neighbouring crops and from the matching companion plots.
- Fig 1 | 3.1 | screenshot | top-down grass room, Mario Kart sprite avatar, sword/bow/heart sprites | "Shooting Level for Third-person Isometric Perspective." (fragment, title-like, final period) | "Figure 1 shows a screenshot of the third-person isometric shooting level." [P19] | float on p3; cited in the last sentence of the paragraph about the level; Figs 1-3 sit together on p3.
- Fig 2 | 3.1 | screenshot | first-person view: brick walls, sky, steering wheel in the foreground | "Shooting Level for First-person (Linear) Perspective." | "Figure 2 shows a screenshot of the first-person shooting level." [P21] | p3, beside Fig 1.
- Fig 3 | 3.1 | screenshot | rear view of the kart avatar (per [P22]) | "Shooting Level for Third-person Linear Perspective." | "Figure 3 shows a screenshot of the shooting level in the third-person linear perspective." [P22] | p3.
- Fig 4 | 3.2 | UI screenshot of the harness's demographics form | "Screen Shot of Demographics Interface." ("Screen Shot" in the caption vs "screenshot" in the text) | "Figure 4 shows a screenshot of the interface used to gather the user demographics." [P25] | p4.
- Fig 5 | 3.2 | UI screenshot: dialog "Questions", "Game 1 / 38", two rows of five radio buttons "Worst (1)"-"Best (5)", "Next Game" button | "Screen Shot of User Opinions Interface." | "Figure 5 shows a screenshot of the qualitative interface." [P28]; recalled later as "(see Figure 5)" [P37] | p4.
- Fig 6 | 4.1 | grouped bar chart in Excel default style (magenta/cream/light-cyan fills, legend inside top-left), no error bars; subfigures (a) Shooting, (b) Navigating | x "Number of Hours Per Week" in bins 0, 1-2, 3-5, 6-10, 11+; y "Average Score"; one bar per perspective | "Score versus Hours Played." | "Figure 6(a) depicts the average score versus hours played for shooting and Figure 6(b) depicts ..." [X1] | p5.
- Fig 7 | 4.2 | black-and-white gnuplot line plot (solid/dotted/dashed lines with point markers), legend inside bottom-right | x "Frames Per Second" (axis 0-35, points at 7, 15, 30); y "Score" (0-8); means with 90% CI error bars; one line per perspective ("Third-Person, Isometric", "Third-Person, Linear", "First-Person") | "Navigating Score versus Frames per Second." | "Figure 7 depicts the results. The x-axis is the frames per second, and the y-axis is the user score." [X2] | p5.
- Fig 8 | 4.2 | line plot in the same style as Fig 10 | x "Resolution" with two categorical ticks, 800x600 and 1280x1024; y "Score"; 90% CIs | "Navigating Score versus Resolution." | "... for the independent variable of resolution, depicted in Figure 8. The y-axis and data sets are the same as for Figure 7." [P33] | p5.
- Fig 9 | 4.3 | line plot in the same style as Fig 7, for shooting | x frames per second, y score, 90% CIs | "Shooting Score versus Frame Rate." | "Figure 9 depicts the results." [P34] | p6.
- Fig 10 | 4.3 | line plot like Fig 8 for shooting (legend inside top-left, y 0 to about 4) | x "Resolution" (800x600, 1280x1024), y "Score", 90% CIs | "Shooting Score versus Resolution." | "depicted in Figure 10. The y-axis and data sets are the same as for Figure 9." [P35] | p6.
- Fig 11 | 4.4 | four boxed line-plot panels stacked in one column: (a) Playability and Shooting, (b) Quality and Shooting, (c) Playability and Navigating, (d) Quality and Navigating | y "Playability" or "Quality" rating 1-5; x "Frames Per Second" or "Resolution"; means with 90% CIs; legend inside each panel | "Subjective Opinions on Quality and Playability." | "only the playability versus frame rate and quality versus resolution analysis is shown in Figure 11" [P37]; then "Figure 11(a) and Figure 11(c) depict ..." [X3] | p7.

## 5. Numbers, units and statistics conventions
- Frame rate in the paper's own prose: digits + "frames per second" spelled out, never abbreviated: "at 15 frames per second" [P34], "at 7 frames per second" [P34], "the highest frame rate (30 frames per second)" [P26], "under 4 frames per second" [P4]. "fps" appears only when summarizing others ("frame rates of 25 and 5 fps" [P44]) and is defined once as "2, 4 and 7.5 frames per second (fps)" [P50]. The axis label is "Frames Per Second"; captions mix "Frames per Second" (Fig. 7) and "Frame Rate" (Fig. 9).
- Time: "500 msec" [P19, P23]. Method spells small durations in words ("four seconds", "two seconds", "one second" [P23], "fifteen seconds" [P27]) but uses digits elsewhere ("(15 seconds)" [P26], "the 15 second game time" [P32], "approximately 15 minutes" [P29]).
- Resolution: "1280x1024 pixels" [P29], "32x32 pixels" [P18] (lowercase x, no spaces); once "1280X1024 pixels" [P26]. Other papers' resolutions use ×: "768×576, 36×30 and 18×15" [P44], "160×120 pixels" [P53]. Typo "1280x1204" appears twice [P33, P35]. Levels are glossed, e.g. "800x600, a low-end computer setting" [P59].
- Percentages: digits + % in parentheses after the quantifier: "most (89%) users were male", "the majority (74%)", "Most (60%) users" [P31]; "acceptable 80% of the time" [P52]; "90% confidence intervals".
- Counts: words at sentence start and for small design counts: "Twenty-seven users" [P7], "thirty six game sessions" [P27] (no hyphen), "twelve game sessions" [P27], "six parallel starting levels" [P15], "five other dummy objects" [P18], "eight directions" [P16], "only four users" [P44], "Forty-eight users" [P54]. Digits for N mid-sentence ("by 27 users" [P31]); the abstract says "over 25 users" [P1].
- Ranges, hardware, money: "16-25 years", "6 or more hours" [P31]; "3 or more hours per week", "2 or fewer hours per week" [X1]; "3.0 GHz", "2 GB of RAM" [P29]; "$25 Best Buy gift certificates" [P30].
- Formulas sit inline in prose and use ÷: "accuracy = hits ÷ total shots fired" [P19]; "(hits ÷ shots taken)" [P32].
- Rating scale: "a 5 point scale" (no hyphen) [P37]; "(1 being low to 5 being high)" [P37]; UI anchors "Worst (1)" / "Best (5)".
- Sizes of effects are given in score units and adjectives, never as effect sizes: "by nearly one unit", "about 1/2 unit" [P34]; "dramatically", "modestly", "slight upward slope", "predominantly flat", "nearly flat".
- Means and CIs: "The data points are the average scores, shown with 90% confidence intervals." [P34]; "The user rating averages are shown with 90% confidence intervals." [P37]. The text never gives numeric means, SDs or CI bounds.
- Tests: none. Significance means CI overlap: "the confidence intervals overlap making the difference statistically insignificant" [P38]; "the confidence intervals do not overlap" [P34]; "with separation in the confidence intervals at 7 frames per second and 30 frames per second" [X2].
- Significance wording: "a significant effect on objective measures" [P7]; "significantly impacts user performance, while resolution does not statistically impact performance" [P62]; "large enough to show statistical significance for most of the data analyzed" [P7]. Other papers' results are paraphrased as "statistically significant" or "not a statistically significant factor" [P44, P50].

## 6. Notable absences (things this paper never does)
- No inferential statistics on its own data: no ANOVA, t, F, p, df or effect size, even though Related Work praises others' "generally appropriate statistical tests" and mentions "ANOVA tests".
- No numeric means, SDs or CI bounds in the text; all values are read off the graphs, except the thresholds (7, 15, 30 frames per second) and the differences in score units.
- No tables at all.
- No limitations or threats-to-validity discussion of its own study: the 89% male CS sample, 15 s rounds, only two resolutions and Game Maker frame capping go unquestioned. Small N is criticized only in other papers.
- No separate Discussion and no Future Work section; one "Future work could examine ..." sentence ends the Conclusion.
- No "RQ1/H1" labels and no verdict per hypothesis; the four inline hypotheses are never revisited by number.
- No display lists (bulleted or numbered) and no contribution list; enumerations run inline as "1) ... 2)" or "(1) ... (2)", apart from the numbered taxonomy paragraph [P14].
- No first-person self-citation ("we previously showed"); Claypool's earlier papers are cited in third person.
- No IRB or consent statement, no exclusions, no pilot test, and no counterbalancing of the perspective-block order.
- The harness's "qualitative user comments" are collected but never reported; there are no participant quotes.
- No technical account of how frame rate and resolution were imposed (Game Maker settings, monitor refresh rate, input lag).
- No display equations, algorithms or code; formulas sit inline in prose.
- Related Work never comes before Method; it is Section 5, after Results.
- No "I", and "we" appears essentially once ("We hypothesize" [P5]); Method and Results are passive ("was analyzed", "were created").

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Write the abstract as one paragraph of about 9 sentences in this order: constraint/tradeoff -> "Previous work has explored ... but ..." -> narrow game work -> "This paper provides a detailed study of ..." -> novel classification -> custom game -> "Analysis for over {N} users shows that {A} has a much greater impact on {DV} than does {B} ..." -> opinion result -> "These insights ... can guide {players} ... and inform {designers} ...". The only number is N.
2. Give the Introduction seven moves in order: broad context sentence; two-factor tradeoff ("key factors that determine", "In fact, there is typically a direct tradeoff"); prior work tiered "Numerous studies [..]" -> "Fewer studies [..]" -> "The few known studies [..]", each tier closed by a "However"; the gap ("... is missing") followed by inline "Specifically, we hypothesize: 1) ...; in contrast, 2) ...; 3) ...; and 4) ..."; "To evaluate our hypotheses, this paper presents ... Unlike in previous studies ..."; a results preview that opens with N in words; the roadmap "The rest of this paper is organized as follows: ...".
3. Before Method, add a conceptual section of formal definitions ("{X} is defined as the task of ...", "This paper defines {term} as: (1) ..., and (2) ..."), each followed by "For example," or "Examples of ... include {3-4 commercial game titles}".
4. Divide Method into Game Development / Test Harness / Experiment Environment / User Solicitation. Use run-in paragraph heads per condition ("Third-person Isometric Perspective.", "Normalization."), and give every design choice an infinitive purpose clause ("to ensure ...", "To encourage ...", "to minimize ...", "to reduce ...").
5. Order Results as Demographics (percentages in parentheses), then one subsection per task (Navigating, then Shooting) with the frame-rate figure before the resolution figure, then subjective ratings last ("Player Perception"), opened with counter-examples showing why performance is not perception.
6. Open every result-figure paragraph with the walkthrough: "User performance (score) for the {action} action was analyzed for the independent variable of {IV}. Figure N depicts the results. The x-axis is ..., and the y-axis is .... The three data sets are for .... The data points are the average scores, shown with 90% confidence intervals." A companion figure says "The y-axis and data sets are the same as for Figure M."
7. Run no hypothesis tests. Judge differences only from 90% CI overlap and say so in words ("the confidence intervals overlap making the difference statistically insignificant", "the confidence intervals do not overlap"). Call a threshold a “knee” in quotes, give sizes in score units ("by nearly one unit"), and add one causal guess ("This is likely because ...").
8. Draw data as black-and-white gnuplot line charts: one line per condition with its own dash style and point markers, 90% CI error bars, legend inside the axes, Title-Case axis labels ("Frames Per Second", "Score", "Resolution"). Show a demographic breakdown as grouped bars without error bars. Captions are Title-Case fragments with a final period: data plots "{DV} versus {IV}.", screenshots "{Level} for {Condition}." or "Screen Shot of {X} Interface.".
9. Make Related Work Section 5, after Results, grouped under run-in heads named for the factors ("Perspective.", "Resolution.", "FrameRate."). Give one study per paragraph ("{Author} et al. [N] {studied|examined|explored} ... Users ... {It was concluded that|The authors found|Overall, it was found that} ..."), and close each group with "These studies {were|are} significant in that they ... Our study differs primarily in that ..." (more users, more interaction, wider range).
10. Cite the senior author's own earlier papers in third person ("Claypool et al. [4] hypothesized", "Tripathi and Claypool [20] studied"), never with "we". Criticize small-N prior work bluntly ("they had only four users making the generality of their results suspect").
11. Units: digits + "frames per second" in the paper's own prose, "fps" only for other papers; "500 msec"; "1280x1024 pixels" (lowercase x); "most (89%) users". Write small counts and durations in words in Method ("thirty six game sessions", "fifteen seconds", "four seconds") and a sentence-initial N in words ("Twenty-seven users").
12. Write the Conclusion with no separate Discussion or Future Work: re-motivate through platform diversity with "(1) ...; (2) ...; and (3) ..." stakeholders -> "This paper presents a first-of-its-kind study of ..." -> numeric thresholds ("below 15 frames per second") -> mechanisms with "perhaps because" -> contrast with prior media ("Across the board, for games, the converse is true –") -> "This suggests that {stakeholder} need to ..." -> one closing "Future work could examine ..., or ..." sentence.
