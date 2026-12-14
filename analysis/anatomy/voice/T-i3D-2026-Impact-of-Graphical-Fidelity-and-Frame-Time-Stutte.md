# Voice: Impact of Graphical Fidelity and Frame-Time Stutter in a First-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)
tokey_first | 2026 | i3D 2026
## A. Section by section
### Abstract
- Moves in order (7 sentences, one paragraph):
  - Context plus gap in one sentence: two factors "both matter", "yet" their combination is not understood.
  - Purpose: "This paper examines how {factors} interact with {outcomes}."
  - Apparatus and levels: "We developed a custom FPS game ... and induced frametime spikes of 0 ms, 225 ms, or 675 ms".
  - Participants and design: spelled-out N, "completed all combinations", what was collected.
  - Result 1 (experience): "Results show that ..., while ...".
  - Result 2 (performance): declines with one factor, "remains largely unchanged" across the other.
  - Takeaway: "These findings suggest that {A}, rather than {B}, is the dominant factor ...".
- Sentence shapes: openers "Frametime spikes and graphical fidelity", "This paper examines how", "We developed a custom", "Twenty-one participants completed", "Results show that", "These findings suggest that". Present tense for purpose and results, past for what was built and done. One "We". Sentences about 17-25 words. One parenthesis, "(i.e., score and accuracy)". Numbers: the three spike levels and the spelled-out N; no statistics, no effect sizes.
- Templates:
  - "{Factor A} and {factor B} both matter for {experience}, yet their combined effects are not well understood."
  - "This paper examines how {A} and {B} interact with player performance and experience."
  - "{N spelled out} participants completed all combinations of {A} and {B} while providing {measures}."
  - "Results show that {A} primarily affects {X}, while {B} primarily reduce {Y}."
  - "These findings suggest that {B}, rather than {A}, is the dominant factor shaping {outcomes}."
- Quotes: "yet their combined effects are not well understood" [P1]; "Twenty-one participants completed all combinations of graphics and spikes" [P1]; "Performance (i.e., score and accuracy) declines with larger spikes but remains largely unchanged across graphics settings." [P1]
### Introduction
- Moves in order (4 paragraphs, no contribution list, no numbered research questions):
  - P2 technology context: rendering advances, why FPS games care, "However" turn to stutter, closing difficulty sentence.
  - P3 prior work in two strands (each a triple citation), then gap: "While ... each been studied independently, their combined influence ... remains less understood."
  - P4 this study: "Our study addresses this research knowledge gap by evaluating how ..."; apparatus introduced by name ("Using Lead Rush, a custom-built FPS"), levels, what participants did, what the setup allows.
  - P5 roadmap: one sentence, colon then six semicolon-joined clauses.
- Sentence shapes: openers "Advances in game rendering technologies", "In first-person shooter (FPS) games,", "However, a high frame rate", "Prior work has examined", "Our study addresses this", "Using Lead Rush, a custom-built". Present and present perfect; past only for the study's own actions ("we varied", "Participants played"). Long sentences (25-40 words) with a participial tail ("contributing heavily to", "showing that"). Spaced dash as an aside: "is not enough – variations in frametimes". No results preview and no numbers except the levels.
- Templates:
  - "Advances in {technology} continue to push {X}, with improvements in {a, b, and c} contributing heavily to {experience}."
  - "However, {a good average} by itself is not enough – {variation} can disrupt {experience}."
  - "Prior work has examined {A} [cites], showing that {finding}."
  - "While the effects of {A} and {B} have each been studied independently, their combined influence on {Y} remains less understood."
  - "Our study addresses this research knowledge gap by evaluating how {A} and {B} jointly affect {Y}."
  - "The remainder of this paper is organized as follows: Section 2 reviews related work; Section 3 describes ...; ..."
- Quotes: "However, a high frame rate by itself is not enough" [P2]; "but typically without jointly examining the interplay between graphics quality and frametime spikes" [P3]; "This setup enables analysis to determine if graphics settings make spikes easier to notice" [P4]
### Related work
- Moves in order: P6 one-sentence signpost naming "three main areas"; 2.1 opens with a "Since ..." rationale sentence, then one study per 1-2 sentences; 2.1 ends on a limit sentence ("Although these techniques help ..., they cannot ..."); 2.2 opens "Some studies have examined", then two study-by-study paragraphs; 2.3 opens "Prior work has looked at", then a paragraph of four one-sentence studies, then "Other studies focused on user experience."; P14 positioning paragraph: "Given that ...", "Unlike prior work, which has ..., we evaluate ...", "We also investigate whether ...".
- Sentence shapes: author as subject plus bracketed author-year, then a past-tense verb: "Klein et al. [Klein et al. 2023] studied", "Liu et al. [Liu et al. 2023] examined", "Lee et al. [Lee and Chang 2015] found", "They observed that", "They confirmed that". Past tense throughout for others' findings (about 25 past reporting verbs, none in the present); present perfect for paragraph openers ("Prior work has looked at"); present only for technology facts ("are designed to") and the paper's own aim ("we evaluate"). Short sentences, 10-20 words, one finding each. Own lab work cited in third person ("Xu et al. ... built a QoE model").
- Templates:
  - "This section describes related work in {n} main areas: {a}, {b}, and {c}."
  - "{Author} et al. [cite] {studied/examined} {topic}. They found that {finding}."
  - "{Author} et al. [cite] found that {condition} {improved/reduced} {outcome} in {game}."
  - "Although these techniques help {X}, they cannot mitigate the effects of {Y}."
  - "Unlike prior work, which has studied {A} or {B} separately, we evaluate how {A} and {B} together impact {Y}."
- Quotes: "They found that large deviations affected motion smoothness but had minimal impact beyond perception." [P7]; "Although these techniques help ameliorate variations in frame rates, they cannot mitigate the effects of large frametime spikes." [P9]; "Other studies focused on user experience." [P13]
### Methodology
- Moves in order: P15 one-sentence purpose lead-in; 3.1 Game Description (origin and upgrade, settings, core loop, cues, weapon, scoring); 3.2 Modifications for Experiments (how a spike is made, run-in "On Target (aiming-based spike).", bulleted toggle groups, levels and why, round table, Latin square, per-round questions as bullets, duration and payment); 3.3 User Study Procedure (IRB sentence then a six-step numbered list with labels); 3.4 Hardware and System Performance (spec table, validation of spike timing and frame rate); 3.5 Demographics.
- Sentence shapes: openers "Lead Rush is a FPS game", "We exposed three different", "Enemies are purple floating orbs", "The weapon has unlimited ammo,", "For our study, Lead Rush was", "Each participant completed three". The game is described in the present tense with the game or object as subject; study actions in the past with "we" ("We upgraded", "we capped", "We exposed") or passive ("was instrumented", "were recruited", "was approved", "were removed"). Very short declaratives (about a third are under 12 words): "Scores can drop below zero." Parentheses gloss terms and levels: "(click and hold to fire repeatedly)", "(not propagated projectiles)", "(all questions optional)". Dense with exact numbers. Design choices justified by pilots.
- Templates:
  - "To investigate the effects of {A} and {B} in {context}, we designed and executed a user study."
  - "{Game} is a {genre} game developed in {engine} as a research tool for user studies on {topic} [cite]."
  - "For this study, we capped {parameter} at {value unit}."
  - "The {levels} were {a}, {b}, and {c}, selected based on pilot tests."
  - "The {file} combined each of the {n} {A} settings with the {m} {B} levels, yielding {n×m} total experimental conditions."
  - "A total of {N} participants took part in the study. Table {n} summarizes their demographics."
- Quotes: "we designed and executed a user study constructed round a configurable FPS game" [P15]; "The cool down between spikes is 0.75 seconds, determined through a pilot study." [P23]; "This indicates extremely good control over frametime spike conditions created by the game." [P41]; "Reaction times (RT) were fairly quick (M = 188.5 ms, SD = 22.8)" [P43]
### Analysis (results)
- Moves in order: P44 one-sentence signpost; 4.1 measures and plot convention; 4.1.1 and 4.1.2 run-in subsubsections, each: announce a figure pair, say what the axes and subplots are, read the first figure ("From Figure 3, ..."), read the second ("Figure 4 shows that ..."), close on "This suggests that ..."; 4.2 names two metrics, then 4.2.1 Score and 4.2.2 Accuracy in the same pattern; the only inferential statistics in prose come at the end of 4.2.2 with a behavioural explanation; 4.3 Summary: four sentences, last one points to the t-test table.
- Sentence shapes: openers "Figures 3 and 4 present", "In Figure 3, the x-axes are", "From Figure 3, visual quality is", "For all graphics settings,", "Overall, accuracy is less sensitive", "This suggests that while". Present tense for everything a figure shows; the summary switches to past ("players reported", "Player scores were impacted"). Figures and measures are the subjects; "we" appears once ("we use two metrics"). Trends in words, not values.
- Templates:
  - "Figures {a} and {b} show the {measure}. In Figure {a}, the x-axes are {factor} and each subplot corresponds to one {other factor}."
  - "Figure {a} plots {measure} versus {A} for each {B}, while Figure {b} plots {measure} versus {B} for each {A}."
  - "From Figure {n}, {measure} tend to {decrease} as {factor} increases."
  - "For a fixed {B}, the {measure} curves remain mostly flat, with small differences across {A}."
  - "This suggests that {measure} is driven primarily by {A} rather than {B}."
  - "Overall, players reported {lower X} for {condition}."
- Quotes: "In contrast to visual quality, Figure 5 shows that visual smoothness is dominated by frametime spikes." [P49]; "From Figure 7, scores tend to decrease as spike magnitude increases." [P52]; "The main performance changes come from spike magnitude, not graphics configuration." [Figure 8 paragraph]; "Paired t-test results are reported in Table 5." [P55]
### Discussion
- Moves in order: P56 factor A changes perception, not performance; P57 factor B drives performance, with a secondary behavioural measure (distance travelled) as support; P58 the two ratings behave differently, with an interpretation; P59 "Overall" synthesis plus advice to developers.
- Sentence shapes: openers "Graphics settings had clear effects", "In other words, players noticed", "Performance was instead dominated", "Across all graphics settings,", "For perceptual measures,", "Overall, these results show". Past tense for what happened, present for what it means ("This suggests players enjoy"). No "we", no citations, no figure references, almost no numbers (only "0 ms to 675 ms"). Sentences balance two halves with "but", "while", "not".
- Templates:
  - "{Factor A} had clear effects on how players perceived {X}, but little effect on how they performed."
  - "In other words, players noticed {change}, but these changes did not translate into measurable differences in {metric}."
  - "{Outcome} was instead dominated by {factor B}."
  - "This suggests players {behaviour}, but when {event} occurs, {percept} feels roughly the same regardless of {A}."
  - "Overall, these results show that {A} affects {X}, but not {Y}."
- Quotes: "Graphics settings had clear effects on how players perceived the game, but little effect on how they performed." [P56]; "Performance was instead dominated by frametime spike magnitudes." [P57]; "treating visual fidelity as a separate lever for making the game look better" [P59]
### Limitation
- Moves in order (own section, six short paragraphs, 2-3 sentences each): untested settings; untested visibility settings and what was held constant; one genre and unrealistic spikes; unbalanced levels and N short of full Latin-square balance; simple game; only two ratings after short rounds.
- Sentence shapes: openers "A limitation of our study is", "We did not test", "Our analysis was also limited", "Another limitation is the", "The game was deliberately simple,", "Finally, we collected only". Past tense with "we" for what was done, "may" for what could differ. Each limitation is stated flatly, then one "may" sentence gives the consequence; no defence and no promise to fix it here.
- Templates:
  - "A limitation of our study is that {there are additional elements that could be varied}."
  - "We {manipulated a, b, and c}, whereas games also have settings such as {long list} – all of which may influence {outcomes}."
  - "Results from {task} may not generalize to other {genres} where {A} could interact differently with {context}."
  - "Another limitation is {the imbalance in the independent variables}."
  - "Finally, we collected only {n} measures – {a} and {b} – after short rounds."
- Quotes: "Another limitation is the imbalance in the independent variables." [P63]; "Nor are the frametime spikes and magnitudes necessarily representative of those encountered “in the wild”." [P62]; "The game was deliberately simple, focusing only on basic movement and shooting." [P64]
### Conclusion
- Moves in order: P66 restated context (near-copy of abstract sentence 1), then method recap with levels and N; P67 results in the present tense; P68 implication for developers and players; P69 future work plus a closing benefit sentence.
- Sentence shapes: openers "Frametime stability and graphics quality", "This study examined their", "A total of 21 participants", "The results show a separation", "These findings suggest that", "Future work could explore how". "This study" and "The results" act; no "we" or "our". Parentheses carry the levels: "(textures, VFX, lighting)", "(0 ms, 225 ms, 675 ms)". No statistics.
- Templates:
  - "{Factor A} and {factor B} both contribute to how players experience {genre} games."
  - "This study examined their effects using {apparatus}, configured to {fixed setting} while systematically varying {A} and {B}."
  - "The results show a separation between the roles of {A} and {B}."
  - "Developers may therefore prioritize {action} to preserve {quality}."
  - "Future work could explore how the effects of {A} and {B} extend to {other contexts}."
- Quotes: "The results show a separation between the roles of graphics quality and frametime spikes." [P67]; "Developers may therefore prioritize minimizing frametime spikes to preserve responsiveness" [P68]; "Such studies can further inform design choices for both game developers and competitive players." [P69]
## B. Results reporting
- Bringing in a figure: (1) a run-in subsubsection title, (2) one sentence naming a pair of figures, (3) a sentence per figure saying what the x-axes and subplots are, (4) a new paragraph that reads the trend from the first figure, (5) a paragraph that reads the second, (6) an interpretive sentence. Figures always come in pairs: the measure against factor A per level of B, then against B per level of A. Examples: "In Figure 3, the x-axes are the frametime spike magnitudes (0 ms, 225 ms, 675 ms) and each subplot corresponds to one graphics setting." [P46]; "As before, Figure 9 plots accuracy versus spike magnitude for each graphics setting" [P53].
- Tables are announced in one flat sentence: "System specifications are provided in Table 2." [P40]; "Table 4 summarizes their demographics." [P43]; or as a trailing parenthesis "(Table 3)" [P42].
- Statistic and number formats (each quoted once):
  - Descriptives, spaced: "(M = 20.1, SD = 1.6)"; with a unit inside: "(M = 188.5 ms, SD = 22.8)".
  - Mean outside the parenthesis: "M = 27.96 (SD = 4.04, Median = 28)".
  - Paired t-test: "t(20) = 3.02, p = .0068" (no leading zero on p, exact p, no "p <").
  - Effect size in words plus value: "with a medium effect size (dz = −0.66)".
  - Correction: "remains significant with a Bonferroni correction (p = .0057)".
  - Percent change in words: "decreases from 48% at 0 ms to 44% at 675 ms".
  - Ranges with an en dash: "119.3–119.98 f/s", "0.05–104 ns", "a 1–5 scale".
  - Plot convention sentence: "Graphs show means with 95% confidence intervals."
  - Design arithmetic: "24 conditions (8 × 3)"; rating anchors: "(Very Low) 1 to 5 (Very High)".
- Tense, person and hedging: present tense, figures and measures as subjects, no "we". Hedges are small adverbs ("slightly", "mostly", "largely", "almost", "tend to") and "This suggests"; flat claims are frequent ("graphics settings have almost no effect on score"). Before a number comes the direction in words ("Overall accuracy decreases from"); after it comes the test, then an explanation ("One possible explanation for this is that").
- Number load: values live in the figures and in Table 5 (paired t-tests, significant p in bold). A typical results sentence carries 0-2 numbers, and those are condition labels (0 ms, 225 ms, 675 ms), not measured values. Only one paragraph [P54] reports test statistics in prose; no mean rating or mean score is ever written out. Most number-dense sentence (fragment): "decreases from 59.3 degrees/s for 0 ms to 53.8 degrees/s for 675 ms, t(20) = 4.04, p = .00064, dz = −0.88" [P54].
## C. Characteristic words
1. while (mid-sentence contrast, about 16 uses) – "while frametime spikes primarily reduce perceived smoothness"
2. rather than – "spike magnitude, rather than graphics quality"
3. primarily – "graphics quality primarily affects perceived visual quality"
4. dominated by / dominant – "visual smoothness is dominated by frametime spikes"
5. driven by / driver – "driven primarily by frametime spike magnitude"
6. In contrast – "In contrast, perceived smoothness is dominated by frametime spike magnitude"
7. Overall, – "Overall, players reported lower perceived quality"
8. This suggests / These findings suggest – "This suggests that perceived smoothness is driven primarily"
9. indicating that (participial tail) – "indicating that large frametime spikes make it harder"
10. players (default person noun) – "players noticed and appreciated visual improvements"
11. participants (procedure only) – "Each participant completed three practice rounds"
12. jointly / together / combined – "jointly affect player performance and QoE"
13. interplay – "with minimal interplay with graphics settings"
14. slightly – "can slightly reduce hit rate"
15. largely / mostly – "remained mostly unaffected by graphics settings"
16. for a fixed {factor} – "For a fixed spike magnitude, the score curves remain mostly flat"
17. across – "these preferences held across all frametime spike magnitudes"
18. found that (past) – "found that higher graphics quality improved comfort in VR"
19. throw / thrown (for injecting a spike) – "meaning that when frametime spikes were thrown"
20. deliberately – "we deliberately kept enemy visibility consistent"
Also frequent: "via" ("via a Latin square"), "as" for cause or co-variation ("scores dropped as spikes increased"), "(e.g., ...)", "noticeably".
## D. Against the reference profiles
- Mean sentence length | matches student | rough estimate 19-21 words; method and related work are full of 8-15-word sentences.
- Short sentences (share) | matches student | many: "Scores can drop below zero.", "Each missed shot deducts 1 point."
- One-sentence paragraphs | matches neither | about 7 of 55 (roughly 13%), all signposts or lead-ins ("System specifications are provided in Table 2.").
- "we" per 1k words | matches neither | about 15 uses in roughly 3,900 words (near 4 per 1k), mostly method and limitations.
- "our" per 1k words | matches advisor | about 11 uses (near 3 per 1k): "Our study", "our user study", "our analysis".
- Past-tense verb share | matches student | related work, procedure, summary and discussion are all in the past.
- Related work tense | matches student | "found" about 10 times, plus "studied", "examined", "showed", "observed", "confirmed"; no present-tense reporting verb.
- Own earlier work | matches student | third person: "Lead Rush is a FPS game developed in Unity 2023 ... [Tokey et al. 2025]".
- Hedges per 1k | matches student | light: "slightly", "mostly", "may"; flat claims such as "graphics settings had no effect on perceived smoothness".
- Subordinator-initial sentences | matches neither | about 10 of roughly 230 (near 4%): "While the effects", "Although Lead Rush", "After each round".
- Transition-initial sentences | matches advisor | about 11 (near 5%): "Overall," three times, "In contrast," three times, "However,", "Additionally,", "Finally,".
- "since" per 1k | matches student | one use ("Since player input relies on").
- "while" per 1k | matches student | about 16 uses (near 4 per 1k), above even the student mean.
- Oxford comma share | matches student | most lists ("textures, VFX, and lighting"); 3 exceptions ("recoil, sway, camera shake and aim-down sight").
- Spaced units | matches student | "225 ms", "120 f/s", "104 ns", "50-165 Hz".
- "ms" / "milliseconds" | matches student | "ms" about 35 times; "milliseconds" once ("respawns in 100 milliseconds").
- Headline N | matches student | "Twenty-one participants completed"; "A total of 21 participants took part"; never "(21)".
- Person noun | matches student | "players" throughout; "users" only twice ("some users preferred", "After a user completed a session").
- Descriptives | matches student | "(M = 20.1, SD = 1.6)" with spaces.
- Effect sizes | matches student | "dz = −0.66", "dz = −0.88", "Bonferroni correction (p = .0057)".
- Caption style | matches student | "Fig. 7. Score versus frametime spike magnitude for each graphics setting." (10-13-word fragment, final period).
- Definition before use | matches student | "Accuracy is the percentage of fired shots that hit an enemy." opens the same paragraph that introduces Figures 9 and 10.
- Conclusion future work | matches student | "Future work could explore how the effects ... extend to other game genres".
- Roadmap | matches student and advisor | one sentence, six semicolon-joined clauses.
- Method sentence about the design | matches student | "we designed and executed a user study".
- Numbers per 100 words | matches student | dense in method (levels, speeds, points); sparse in results prose.
## E. If a writer with the advisor's habits imitated this paper
1. Would write "users" for the people; this paper writes "players" for anyone in the game and "participants" for study logistics.
2. Would report related work in the present ("investigate", "find"); this paper uses the past for every study ("Klein et al. ... studied", "They found that").
3. Would give N as "Twenty-one (21) users"; this paper writes "Twenty-one participants" in the abstract and "A total of 21 participants" in method and conclusion.
4. Would write "M=20.1, SD=1.6" and stop at p; this paper spaces the equals signs and adds dz, a verbal size label ("medium effect size") and a Bonferroni check.
5. Would fold limitations into the conclusion or one paragraph; this paper has its own "6 Limitation" section of six short paragraphs, each a plain admission followed by one "may" sentence.
6. Would close with "Our future work is to ..."; this paper writes "Future work could explore how ..." and ends on a benefit sentence ("Such studies can further inform design choices").
7. Would use short noun-phrase captions without a period; this paper uses "{Measure} versus {factor A} for each {factor B}." with a final period.
8. Would lean on "since" and hedge more; this paper joins contrasts with "while" and "rather than" and states null effects flatly ("graphics will not change gameplay performance").
Also: would define a metric in its own paragraph and write values into the prose; here the definition opens the figure paragraph and the prose reads trends, leaving values to figures and Table 5. Do not copy the paper's slips ("constructed round", "a FPS game", "Watson et. al").
## F. Register and word choice
- Academic vocabulary:
  - (1) ameliorate – "help ameliorate variations in frame rates"; (2) mitigate – "cannot mitigate the effects of large frametime spikes"; (3) interplay – "the interplay between graphics quality and frametime spikes"
  - (4) induced – "induced frametime spikes of 0 ms, 225 ms, or 675 ms"; (5) jointly – "jointly affect player performance and QoE"; (6) perturbations – "game streams reacted to network perturbations"
  - (7) instrumented – "Lead Rush was instrumented to introduce controlled frametime spikes"; (8) yielding – "yielding 24 total experimental conditions"; (9) familiarized – "The practice rounds familiarized participants with the range"
  - (10) systematically varying – "while systematically varying graphics settings"; (11) degrade – "noticeably degrade the perceived quality and smoothness"; (12) manipulated – "We manipulated textures, particle effects, and a point light"
  - (13) translate into – "did not translate into measurable differences in score"; (14) generalize – "may not generalize to other genres"; (15) representative of – "necessarily representative of those encountered"
- Nominal style: "precise frametime spike injection"; "frametime variation and interruption severity"; "a separation between the roles of graphics quality and frametime spikes"; "the imbalance in the independent variables"; "minimal interplay with graphics settings"; "measurable differences in score or accuracy"; "the presence or absence of stutter"; "extremely good control over frametime spike conditions".
- Plain spots: "graphics quality affects how good the game looks, but not how well players perform" [P59]; "players enjoy nicer visuals when no spikes are present" [P58]; "675 ms was “just playable” and 225 ms was an in-between “medium” condition" [P26]. Also plain: "as they try to get away from enemies" [P57].
- Verbs:
  - (a) Study or authors: examine, evaluate, investigate, develop, design and execute, induce, vary, expose, cap, manipulate (also instrument, record, collect, test). Typical: "This paper examines how graphics settings and frametime spikes during aiming interact"; "we designed and executed a user study"; "We exposed three different on/off settings"; "We tested eight graphics levels but only three spike magnitudes".
  - (b) Data: show, suggest, indicate, affect, reduce, decline, drop, decrease, remain, dominate (also drive, track, confirm, reinforce). Typical: "Results show that graphics quality primarily affects perceived visual quality"; "This suggests that perceived smoothness is driven primarily by frametime spike magnitude"; "scores dropped as spikes increased from 0 ms to 675 ms"; "the score curves remain mostly flat".
- One-sentence fingerprint:
  1. "Results show that graphics quality primarily affects perceived visual quality, while frametime spikes primarily reduce perceived smoothness." [P1]
  2. "Performance was instead dominated by frametime spike magnitudes." [P57]
  3. "Overall, these results show that graphics quality affects how good the game looks, but not how well players perform." [P59]
  4. "This indicates extremely good control over frametime spike conditions created by the game." [P41]
  5. "A limitation of our study is that there are additional elements that could be varied." [P60]
