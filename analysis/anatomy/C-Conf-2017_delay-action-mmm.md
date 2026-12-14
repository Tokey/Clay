# Anatomy: Modeling User Performance for Moving Target Selection with a Delayed Mouse (C-Conf-2017_delay-action-mmm)

## 1. Study type and thinking process
- Study type: user study + model. A two-site lab user study with a custom game (Puck Hunt), then an empirical regression model of selection time. MMM 2017 conference paper (Springer LNCS layout, about 11 pages, 8 references).
- Research questions / goals: no numbered RQs, no hypotheses. Stated goals (verbatim):
  - "a user study that measures the effects of delay and target speed on the time to select a moving target with a mouse" [P1]
  - "To investigate how delay affects users when selecting a moving target with a mouse" [P8]
  - Inferred: (a) what shape selection time takes with delay and with speed; (b) whether one compact model with an interaction fits it; (c) briefly, whether QoE depends on delay, speed or both.
- Motivation chain:
  - Context: networking and cloud hosting add delay from "the local client, network and remote server" [P3] to every action [P1, P3].
  - Problem: target selection is "nearly ubiquitous" [P2]; delay may 1) reduce performance and productivity and 2) degrade QoE [P3].
  - Gap: Fitts' Law and extensions (2D, moving targets) "fail to incorporate delays" [P4]; the one delay model [5] uses much higher delays and static targets [P4].
  - This paper: "Our work takes a first step towards providing such a model." [P4]
  - Approach: custom game that isolates moving-target selection with controlled delay; 84 participants at two universities [P5, P17-P18].
  - Findings: time grows exponentially with delay and speed, plus an interaction; little change below about 100 ms; QoE falls with delay [P6, P35, P48].
  - Implication: a model that "should be relatively simple to use in multimedia development and assessment" [P52]; QoE needs more study [P48].
- Design decisions | reason given | quote:
  - Task built as a game | avoid boredom | "In order to avoid the monotony that often occurs during behavioral experiments, we designed the experimental task as a game" [P10]
  - C++/OpenGL with Angel 2D | keep local delay low | "To minimize the inherent local delay, Puck Hunt is written in C++ using OpenGL" [P10]
  - 30-second cap per round | stop give-ups | "to avoid situations where a user may just give up" [P11]
  - Delay on moves and clicks for the whole round | none given | "The delay is added to all mouse movements and button clicks for the duration of the round." [P14]
  - 5 repetitions, fully shuffled | variance and learning | "to control for variation, and all combinations and repetitions are shuffled so as to appear in a random order and prevent learning effects" [P14]
  - Forced break every 30 rounds | rest | "to allow the user to rest his/her visual focus and regain concentration" [P15]
  - Free choice of mouse hand | comfort | "participants were encouraged to shift the mouse to whichever hand they preferred" [P19]
  - Two sites in parallel | wider coverage | "To test a wide range of delay and speed combinations, experiments were run at our two locations in parallel" [P17]
  - Different speeds per site (accidental) | reframed as a benefit | "the results do provide for analysis of a wider speed spread than would the same speeds at each university" [P12]
  - Measure base delay per lab, add to added delay | prior evidence [8] | "Since such base delays have been shown to be significant [8], we measured the base delay for mouse actions in each lab." [P24]
  - Model means, not medians | comparability | "modeling from median values does not provide expected (mean) values and is not comparable to other research that models expected values" [P28]
  - Fit CDFs to recover censored means | 30 s cap skews means | "the mean values recorded for fast pucks at high delays are skewed by the 30 second time limit per round" [P29]
  - Exponential terms plus interaction | trends + prior work | "The greater increase in time to select a moving target at fast speeds and high delays suggests an interaction between speed and delay." [P40]
  - Only some delays in Fig. 6 | readability | "Not all delay values studied are shown in the graph to keep it readable." [P39]
- User study details:
  - IVs and levels: added mouse delay, 11 levels from 0 to 400 ms (Table 1b; totals 20-500 ms with base delay); puck speed, 6 levels: WPI 150, 300, 450 px/s; WO 550, 1100, 1550 px/s (Table 1a rows "WPI: Slow" to "WO: Fast").
  - DVs: performance = time to hit the puck (s), capped at 30 s; failure rate (rounds not hit in 30 s); QoE = one rating, "rate the quality of responsiveness of the last round" (1 to 5), asked 33 times.
  - Design: delay within subjects; speed within subjects inside a site (3 levels), between sites for the 6-level set; 11 x 3 x 5 = 165 recorded rounds.
  - Counterbalancing: none named; full random shuffle of combinations and repetitions.
  - N: 32 at WPI + 52 at WO ("over 80 total participants" [P5]); Table 2: WPI 23 ♂, 8 ♀, 1 ?; WO 45 ♂, 8 ♀ (sums to 53); mean age 20.9 (1.9) and 23.9 (3.5).
  - Recruitment: WPI university email lists; WO approached students on campus.
  - Compensation: WPI $25 gift-card raffle, $25 card for top score, 1 exam point for game development students; WO a bag of candy.
  - Session: 165 recorded rounds, 15-30 minutes; break of at least 20 s every 30 rounds; up to 4 (WPI) or 5 (WO) people at once.
  - Hardware: dedicated labs; fullscreen 1080p; puck 100 px, cursor ball 25 px; Mac at WO vs Windows at WPI; base delay 100 ms (WPI, high-speed camera) and 20 ms (WO, photosensor + oscilloscope), each measured 5 times.
  - Questionnaire: online, before play: visual impairments, handedness, computer competence, gaming experience; self-rated PC and PC-game ability 1 (low) to 5 (high).
  - Practice: first two rounds, not recorded. Exclusions: none reported. Consent form signed; no ethics board named.
- Analysis performed, in presentation order:
  1. Median time to hit vs delay, six speed lines, linear and log-log panels (Fig. 2); two numbered trends.
  2. Why means are needed [P28]; skew from the 30 s cap shown with CDFs at about 400 ms (Fig. 3 left); failure % vs delay (Fig. 3 right).
  3. Logarithmic regression fits to the CDFs (in R), integrated to give means (Table 3, R2 0.93 or above); Fig. 4 shows data plus model curves.
  4. Mean time vs delay (Fig. 5, linear and log) and vs speed (Fig. 6, log-log): visual trends, a threshold near 100 ms.
  5. Model: data standardized (Table 4); regression with exponential delay, exponential speed and interaction; adjusted R2, F-stat, p.
  6. QoE vs delay by speed (Fig. 7): visual reading only. No ANOVA, t-tests, effect sizes, CIs or error bars anywhere.
- Scoping, generalizing, hedging:
  - Contribution framed as a start: "takes a first step towards" [P4]; "provides a basis for future models" [P6]; "provides the foundation for a model" [P49].
  - Curve shapes hedged with "appears" (about 4 times): "a trend that appears exponential" [P27].
  - Inference flagged: "This observation suggests that ..." [P35].
  - QoE hedged twice: "further study is warranted" [P48]; "with further confirmation required" [P51].
  - Fit stated confidently: "Our model fits our experimental data well" [P6]; "excellent fit" [P52].
  - Site confound turned into a strength [P12]; measurement gap argued away: "is likely not due to technique" [P24]. No limitations section.
  - Numbers not reconciled: WO 52 in text vs 53 in Table 2; "over 32k game sessions" [P50] vs 84 x 165 = 13,860 rounds.

## 2. Section-by-section move map
### Abstract - frame the delay problem, gap, study and findings in one paragraph
[P1] Trend-gap-study-findings: five sentences, no numbers | template: "The growth in {trend} provides opportunities to {X}, but also brings challenges to {who} who must deal with {problem}. A fundamental action for {domain} is {action}. While previous research has modeled {A} and {B}, there have not been models of {A with B}. Our work presents a user study that measures the effects of {IV1} and {IV2} on {DV}, with analysis of trends and derivation of a model. The analysis shows {finding}."
### 1 Introduction (heading not extracted) - ubiquity, delay problem, model gap, study, findings
[P2] Broad context: actions vary but one is ubiquitous; from-to example range | template: "{Domain} applications vary in {A} and {B}, but some user actions are nearly ubiquitous. One such action is {action}, a task common from {X} and {Y} to {Z} and {W}."
[P3] Gap + delay source + two numbered effects | template: "Although {action} is commonly in use already, {action} with {factor} has not been thoroughly explored or modeled. ... These delays may affect {X} in at least two ways: 1) {A}, and 2) {B}."
[P4] Prior work in one paragraph, limitation, ideal, positioning | template: "{Author}'s early seminal work in {area} [n] provided a robust model ... Extensions to this work expanded the model to {A} [n] and {B} [n]. While effective for {X}, the models fail to incorporate {Y}. ... Ideally, {who} would have a model as far reaching and robust as {Law} ... Our work takes a first step towards providing such a model."
[P5] Approach: present-tense game design, measures defined, scale and ranges | template: "We design and implement a {game} that isolates {action} and allows for control of {IV}. With our game, task performance is {DV1} and quality of experience is {DV2}. The game is central to a user study of over {N} total participants, studying {IV1} ranging from {a} to {b} {unit} and {IV2} ranging from {c} to {d} {unit}."
[P6] Findings vs prior work, model, QoE line | template: "Analysis of the results shows {DV} increases {shape} with both {IV1} and {IV2} – this is in contrast to earlier works that showed {other} [n]. ... As such, we propose a model for {DV} that uses {terms}. Our model fits our experimental data well and provides a basis for {future}."
[P7] Roadmap | template: "The rest of this paper is organized as follows: Section 2 describes our {methodology}, including {A} and {B}; Section 3 analyzes {results} and presents {model}; and Section 4 summarizes our conclusions and presents possible future work."
### 2 Methodology (heading not extracted) - plan of the work
[P8] Numbered three-step plan with section pointers | template: "To investigate how {IV} affects users when {task}, we deployed the following methodology: 1) {Design and develop ...} (Section 2.1); 2) {Conduct user studies ...} (Section 2.2); and 3) {Analyze ... and develop ...} (Section 3)."
### 2.1 Application for Experiments - the custom game
[P9] Heading line.
[P10] Rationale for a game, objective, implementation for low delay | template: "In order to avoid {problem} that often occurs during {experiments}, we designed the experimental task as a game that requires {skills}. In the game {Name}, the objective is simple – {goal}. To minimize {local delay}, {Name} is written in {language} using {library}."
[P11] Round mechanics, performance definition, cap with reason | template: "{Name} consists of a series of short rounds; each round starts with {setup}. ... User performance is defined by {measure}, shown by {display}. Since {conditions} are quite difficult, {Name} has an upper time limit of {T} seconds to avoid situations where a user may just give up."
[P12] Two versions at two sites; accidental difference reframed; Table 1a | template: "Our experiments had two different versions of the game at {sites} – the sole difference being {X}. While {difference} was an inadvertent side effect of {cause}, the results do provide for analysis of a wider {X} spread ... Effectively, these {levels} create different levels of difficulty."
[P13] Footnotes: name pun, engine URL | template: "{n} A pun on the classic game {Game} ({Publisher}, {Year})."
[P14] Delay levels, repetitions, shuffle | template: "Both game versions add a controlled amount of {IV} selected from a set of {k} possible values, shown in Table {n}. ... Each {IV1} & {IV2} combination is presented to each user {r} times to control for variation, and all combinations and repetitions are shuffled ... and prevent learning effects."
[P15] Rest breaks | template: "Every {n} rounds, the game stops for a minimum of {t} seconds to allow the user to {rest}, displayed as {UI}."
[P16] Display and sizes | template: "{Name} runs in fullscreen mode at {res} resolution ({w}x{h} pixels). The {target} is {n} pixels in diameter and {cursor} is {m} pixels in diameter."
### 2.2 User studies - sites, people, procedure, base delay
[P17] Two sites in parallel, matched with caveat | template: "To test a wide range of {conditions}, experiments were run at our two locations in parallel, {A} and {B}. Conditions and procedures for the participants were matched as closely as possible, but practicalities necessitate some differences."
[P18] Recruitment and incentives per site | template: "At {Site}, {N} participants were solicited through {channel}. Incentives included {incentive}. ... At {Site2}, {N2} participants were recruited by {method}. {Item} was offered as incentive."
[P19] Lab, consent, ergonomics, hand, questionnaire, Table 2 | template: "The experiments were conducted in {setting}, running up to {k} participants at a time ... Once participants were seated ..., they listened to a scripted brief outlining the study and signed a consent form. Next, ... Participants then completed an online questionnaire that assessed {A}, {B}, {C} and {D}; Table {n} summarizes the most relevant information."
[P20] Table 2 header fragment (artifact).
[P21] Practice and trial order | template: "Upon completion of the questionnaire, play commenced immediately. The first {two} rounds were practice trials to familiarize participants with {X} – these results were not recorded. Play then proceeded through {r} iterations of shuffled combinations of all the {IV1} (Table {n}) and {IV2} (Table {m}) ..."
[P22] QoE item, scale, frequency | template: "To assess user perception of the experience, participants were asked to “{item}” ({1} to {5}) once for every combination of {IV1} and {IV2} (in total, {k} times)."
[P23] Totals | template: "In total, each participant played {n} recorded rounds, taking a total of {a}-{b} minutes."
[P24] Base delay per site, two methods, robustness | template: "Note, the {delays} in Table {n} added by {Name} are in addition to any base delays inherent in {system}. Since such base delays have been shown to be significant [n], we measured {X} in each lab. At {Site}, we used {technique} ... The measurement method was repeated {k} times, resulting in a mean base delay of {d} milliseconds ..."
[P25] Footnote URL.
### 3 Analysis (heading not extracted) - roadmap of the analysis
[P26] Subsection roadmap | template: "This section first analyzes {X} (Section 3.1), derives our model (Section 3.2) and provides a brief look at {Y} (Section 3.3)."
### 3.1 Performance (heading not extracted) - selection time trends
[P27] Measure definition, Fig. 2 axis walk, two numbered trends | template: "{Measure} is defined by {definition} (i.e., {gloss}). Figure {n} depicts two graphs of {Y} versus {X}. The x-axes correspond the {X} and the y-axes the {Y} ... From the graphs, there are two clear trends: 1) {trend}, a trend that appears {shape}; and 2) {trend} ..."
[P28] Why means, not medians | template: "While the {median} times illustrate {X}, modeling from {median} values does not provide {expected values} and is not comparable to other research that {does Y}."
[P29] Skew problem, Fig. 3 left axis walk | template: "Unfortunately, the {mean} values recorded for {conditions} are skewed by the {cap}. This skew is illustrated by {plot} in Figure {n} (left). The x-axis represents {X} and the y-axis {Y}. Again, the six trend-lines correspond to {series} ..."
[P30] Reading the distributions | template: "The distributions show clear separation for all trend-lines, with {A} closer together than {B}."
[P31] Failure rates, Fig. 3 right, thresholds, peak, implication | template: "While all participants {succeeded} for {A}, this was not the case for {B}. Figure {n} (right) illustrates {rate}. ... For {IV} under {v} {unit}, users always {outcome}. However, for {IV} of {v2} {unit} and above, increasingly more users failed to {outcome}. ... This illustrates that {combination} can severely impact {task}."
[P32] Method for censored data | template: "In order to obtain representative means for {measure}, specifically for {conditions}, we model the CDFs of {subset} using only {uncensored data}. This way, the model can be extended past {cap} ... Because CDFs naturally trend to 1, we fit a {model} to {data} and then integrated to yield the means."
[P33] Footnotes + Table 3 with fit range | template: "Table {n} summarizes the results, showing good fits for the analytic models (R2 {v} or above)."
[P34] Fig. 4 illustration; data vs modeled lines | template: "For illustration, Figure {n} depicts {plot} with the models. The x-axis corresponds to {X} and the y-axis {Y}. ... while data for {levels} are derived from the models in Table {m}."
[P35] Fig. 5 means vs delay, threshold inference | template: "Using the mean values both computed and modeled, Figure {n} presents graphs for {Y} versus {X}. ... From the graphs, similar trends hold as for {earlier figure} – {trend}. Also similar, ... An additional observation relates to {X} ... This observation suggests that {claim}."
[P36] Fig. 6 by speed, paired legend, trend | template: "In Figure {n}, the same data are clustered by {X}. Here, the x-axis defines {X}, in {unit}, and the y-axis {Y}. Both axes are logscale. ... The overall trend appears {shape} with {X}."
### 3.2 Model (heading not extracted) - derive the analytic model
[P37] Why a model, for whom | template: "While trends in {X} provide valuable insights, an analytic model illustrating the relationships can be used by developers and researchers for {purpose}. Hence, we model {DV}."
[P38] Evidence for each term from figures | template: "Based on the previous analysis (e.g., Figure {n}), there is a clear upward trend in {DV} with increased {IV1}, a trend that appears {shape}. The trends ... with increased {IV2} are less clear, ..."
[P39] Footnote on omitted lines.
[P40] Prior-work support and interaction evidence | template: "Moreover, previous work has suggested {relationship} [n, m]. The greater increase in {DV} at {extremes} suggests an interaction between {IV1} and {IV2}."
[P41] Model proposal, equation follows | template: "Thus, we propose modeling {DV} ({T}) with {form} for {IV1} ({D}) and {IV2} ({S}), as well as an interaction term:"
[P42] Constants and standardization | template: "where {k1}, ... and {k4} are constants determined empirically through user study. We standardized our user study data using the values in Table {n}."
[P43-P44] Fit statistics and final model | template: "Fitting a regression model to the standardized data yields an adjusted R2 {v}, F-stat {F} and p < {p}, and the simplified final model for {DV}:"
[P45] Variable definitions | template: "where {d} and {s} are the standardized {D} and {S}, respectively – {d = ...}"
[P46] Footnotes: standardization, R URL.
### 3.3 Quality of Experience (QoE) - brief QoE look
[P47] Heading line.
[P48] Model's blind spot, Fig. 7, trend, hedged reading, call for study | template: "Our presented model for {X} provides insights into {A}, but does not capture {B}. The user study experiments gathered {B} in the form of {measure} from 1 (worst) to 5 (best), which we analyzed and then graphed in Figure {n}. ... These data could indicate {claim}. However, given the variance in {data}, further study is warranted."
### 4 Conclusion (heading not extracted) - restate, summarize, future work
[P49] Context restated, contribution | template: "Many {domain} applications involve {task}, and in many cases (e.g., {example}) {feature}. With the growth in {trend}, {problem}. In order to build {systems} that accommodate {factor}, {designers} benefit from improved understanding of {X}. This work presents {study} that provides the foundation for {model}."
[P50] Method recap with numbers | template: "We design and develop a custom game that focuses on {task} while allowing explicit control of {IV}. The game is the basis for experiments with over {N} participants, providing over {k} game sessions with {IV2} from {a}–{b} {unit} and {IV1} from {c}–{d} {unit}."
[P51] Findings, thresholds, interaction, QoE hedge | template: "Our findings reveal {trend}. {Low levels} have little impact on {DV}. However, ... Moreover, an interaction between {IV1} and {IV2} demonstrates {X}. Preliminary analysis of QoE indicates that {claim}, with further confirmation required."
[P52] Model recap, fit, usability | template: "Based on the trends, we model {DV} with {terms}. This last term is critical for accuracy as models tried without {term} fit poorly. As proposed, the model has an excellent fit (adjusted R2 of {v}) and should be relatively simple to use in {domain}."
[P53] Future work | template: "Applying this work to {practical scenarios} can validate our model, while delving deeper into {X}, such as {a} or {b}, may provide {benefit}. Future investigations could examine other {A}, {B}, or {C}."

## 3. Signature phrasing
### Section openers
- "Interactive multimedia applications vary in purpose and content, but some user actions are nearly ubiquitous." [P2]
- "To investigate how delay affects users when selecting a moving target with a mouse, we deployed the following methodology:" [P8]
- "This section first analyzes user performance in selecting a moving target using a mouse with delay (Section 3.1)," [P26]
- "Participant performance is defined by the time taken to hit the puck (i.e., select the moving target with a mouse)." [P27]
- "Our presented model for moving target selection with a delayed mouse provides insights into how user performance deteriorates with delayed visual feedback," [P48]
- "Many multimedia applications involve target selection with a mouse, and in many cases (e.g., computer games) the targets are moving." [P49]
### Paragraph openers
- "Although target selection is commonly in use already, target selection with delay has not been thoroughly explored or modeled." [P3]
- "We design and implement a game that isolates the fundamental action of selecting a moving target with a mouse" [P5]
- "Puck Hunt consists of a series of short rounds;" [P11]
- "Upon completion of the questionnaire, play commenced immediately." [P21]
- "Note, the delays in Table 1b added by Puck Hunt are in addition to any base delays inherent in the computer system." [P24]
- "Unfortunately, the mean values recorded for fast pucks at high delays are skewed by the 30 second time limit per round." [P29]
- "While trends in user performance with delay provide valuable insights," [P37]
- "Our findings reveal a rise in target selection time that is exponential with both delay and target speed." [P51]
### Transitions
- "As such, we propose a model for the time to select a moving target with delay" [P6]
- "Hence, we model the mean time to select a moving target with a delayed mouse." [P37]
- "Thus, we propose modeling the time to select a moving target with a mouse (T )" [P41]
- "Moreover, previous work has suggested an exponential relationship with speed" [P40]
- "Again, the six trend-lines correspond to the puck speeds tested, with the slowest speeds on top and to the left." [P29]
- "Also similar, the mean times show no difference for the three slowest pucks and for delays less than 175 milliseconds." [P35]
- "This way, the model can be extended past the 30 second limit to provide for a full distribution range" [P32]
- "Effectively, these speeds create different levels of difficulty." [P12]
### Introducing figures/tables
- "Figure 2 depicts two graphs of selection time versus delay." [P27]
- "The x-axes correspond the input delay and the y-axes the median time to select the puck, recorded for all participants." [P27]
- "The two graphs use the same data, where the right-hand graph applies logscale to both axes." [P27]
- "This skew is illustrated by the cumulative distribution functions (CDFs) for hit times across delay in Figure 3 (left)." [P29]
- "For illustration, Figure 4 depicts the CDFs of the 1550 px/s puck speed with the models." [P34]
- "Using the mean values both computed and modeled, Figure 5 presents graphs for mean hit time versus delay." [P35]
- "In Figure 6, the same data are clustered by speed." [P36]
- "Table 2 summarizes the most relevant information." [P19]
### Reporting results and numbers
- "From the graphs, there are two clear trends: 1) the time to hit the puck increases with delay, a trend that appears exponential;" [P27]
- "The distributions show clear separation for all trend-lines, with the slower pucks closer together than the faster pucks." [P30]
- "For delays under 100 milliseconds, users always hit the puck within 30 seconds." [P31]
- "with a maximum failure percent of more than 40% for the 1550 px/s puck at 400 millisecond delay." [P31]
- "This illustrates that the combination of speed and delay can severely impact selecting a moving target with delay" [P31]
- "The overall trend appears exponential with speed." [P36]
- "The QoE decreases with increasing delay values without a clear trend with puck speed." [P48]
### Statistical reporting
- "Table 3 summarizes the results, showing good fits for the analytic models (R2 0.93 or above)." [P33]
- "Fitting a regression model to the standardized data10 yields an adjusted R2 0.99, F-stat 3151 and p < 2.511 × 10−16" [P43-P44] (as extracted; "10" and likely "11" are footnote markers)
- "where k1, k2, k3 and k4 are constants determined empirically through user study." [P42]
- "Subtracting the mean and dividing by the standard deviation." [P46, footnote 9]
### Describing the game/system
- "the objective is simple – move the cursor and click on the target as quickly as possible." [P10]
- "To minimize the inherent local delay, Puck Hunt is written in C++ using OpenGL" [P10]
- "The puck bounces around in a space confined by the screen according to simple 2d physics." [P11]
- "Puck Hunt adds a configurable amount of delay to the mouse input, both moving and clicking," [P11]
- "Puck Hunt runs in fullscreen mode at 1080p resolution (1920x1080 pixels)." [P16]
### Describing procedure/participants/hardware
- "Conditions and procedures for the participants were matched as closely as possible, but practicalities necessitate some differences." [P17]
- "At WPI, 32 participants were solicited through advertising via university email lists." [P18]
- "A bag of candy was offered as incentive." [P18]
- "Importantly, participants were encouraged to shift the mouse to whichever hand they preferred." [P19]
- "The first two rounds were practice trials to familiarize participants with the game and controls – these results were not recorded." [P21]
- "In total, each participant played 165 recorded rounds, taking a total of 15-30 minutes." [P23]
- "The measurement method was repeated 5 times, resulting in a mean base delay of 100 milliseconds," [P24]
### Citing prior work
- "Fitts’ early seminal work in target selection [2] provided a robust model (Fitts’ Law)" [P4]
- "Extensions to this work expanded the model to two dimensions (such as for a computer mouse) [7] and moving targets [6]." [P4]
- "While effective for modeling target selection, the models fail to incorporate delays present in Internet multimedia applications." [P4]
- "this is in contrast to earlier works that showed a linear relationship with delay [5] and a linear relationship with speed [6]." [P6]
- "Since such base delays have been shown to be significant [8], we measured the base delay for mouse actions in each lab." [P24]
### Hedging/limiting
- "These delays may affect the interaction in at least two ways:" [P3]
- "Our work takes a first step towards providing such a model." [P4]
- "This observation suggests that moving target selection is only impacted by delays once delays exceed 100 ms." [P35]
- "These data could indicate a user’s QoE for responsiveness is predominantly affected by the mouse delay and not the moving target’s speed." [P48]
- "the difference in the reported base delays is likely not due to technique." [P24]
### Limitations (no section; nearest text)
- "the differences in the puck speeds at each university was an inadvertent side effect of the game engine" [P12]
- "However, given the variance in the trend-lines, further study is warranted." [P48]
### Future work
- "Applying this work to practical scenarios can validate our model, while delving deeper into user backgrounds, such as age or gaming experience," [P53]
- "Future investigations could examine other forms of interactions, input devices, or measures of performance." [P53]
- "In some cases, QoE is as important as performance, possibly warranting a model that includes both performance and QoE," [P53]
### Conclusion closers
- "This work presents a user study and analysis that provides the foundation for a model of target selection in the presence of delay." [P49]
- "This last term is critical for accuracy as models tried without delay & speed interaction fit poorly." [P52]
- "As proposed, the model has an excellent fit (adjusted R2 of 0.99) and should be relatively simple to use in multimedia development and assessment." [P52]
- "Preliminary analysis of QoE indicates that ratings for responsiveness may only be affected by delay, independent of target speed, with further confirmation required." [P51]
### Abstract sentences
- "The growth in networking and cloud services provides opportunities to host multimedia on remote servers, but also brings challenges to developers" [P1]
- "A fundamental action for many computer-based multimedia applications is selecting a moving target with the mouse." [P1]
- "While previous research has modeled both moving target selection and target selection with delay, there have not been models of moving target selection with delay." [P1]
- "Our work presents a user study that measures the effects of delay and target speed on the time to select a moving target" [P1]

## 4. Figures and tables
- Fig. 1 | 2.1 | game screenshot | black puck target, red ball cursor | noun phrase + one sentence, final period: "Puck Hunt. Players select moving target (black puck) with mouse cursor (red ball), ..." | no in-text reference found in extraction | page 3, full width.
- Table 1 | 2.1 | two subtables, booktabs rules | (a) site:level vs speed in px/s, (b) added delays | caption "Independent variables for user study." with subcaptions "(a) Target speeds." "(b) Added mouse input delays." | "shown in Table 1a" [P12]; "shown in Table 1b" [P14] | page 4, after first mention.
- Table 2 | 2.2 | grid table | Uni., Mean Age, Gender (♂/♀), Mouse Hand, Self-reported Mean Ability (PC, PC Game), mean (SD) | three sentences, final period: "Summary of key demographics. Standard deviations in parentheses for mean values. ..." | "Table 2 summarizes the most relevant information." [P19] | page 5, after mention.
- Fig. 2 | 3.1 | two-panel line chart with point markers (linear; log-log) | x delay (milliseconds), y time to hit (seconds), 6 lines by speed, legend top-left in px/s | fragment + two sentences, final periods: "Median hit time across input delays. Trend-lines are in order of decreasing puck speed, top to bottom." | "Figure 2 depicts two graphs of selection time versus delay." [P27] | page 6, after the paragraph.
- Fig. 3 | 3.1 | two-panel: CDF lines (left), failure % lines (right) | left x hit time, y cumulative distribution, 6 speeds; right x delay, y % failures, 3 speeds | two fragments with panel tags: "Distribution of hit time (left). Percentage of failure to hit (right)." | "in Figure 3 (left)" [P29]; "Figure 3 (right) illustrates the rate of failure" [P31] | page 7, after mention.
- Table 3 | 3.1 | grid table | Speed (px/s), Delay (ms), Equation "0.39 · ln(x) − 0.11", R², Mean (ms) (values like 66.8 are seconds despite "ms") | one fragment, final period: "Analytic models for CDFs for speed & delay combinations with failures." | "Table 3 summarizes the results" [P33] | page 8, after mention.
- Fig. 4 | 3.1 | CDF line chart, data and model curves | x hit time, y cumulative distribution, 6 lines by delay, 1550 px/s only | fragment + two sentences: "Distribution of hit time. Trend-lines are in order of increasing delay, left to right. ..." | "For illustration, Figure 4 depicts the CDFs" [P34] | page 8, after mention.
- Fig. 5 | 3.1 | two-panel line chart (linear; log) | x delay, y mean time to hit, 6 speed lines | fragment + two sentences: "Mean time to hit puck versus delay. ... Same data in both graphs, right is logscale." | "Figure 5 presents graphs for mean hit time versus delay." [P35] | page 9, after mention.
- Fig. 6 | 3.1 | log-log line chart | x speed (pixels per second), y mean time, 6 delay lines, paired delays share colors | fragment + one sentence: "Mean time to hit puck versus speed. Trend-lines are in order of decreasing delay, top to bottom." | "In Figure 6, the same data are clustered by speed." [P36] | page 10, after mention.
- Table 4 | 3.2 | small table of means and SDs | values for standardizing delay and speed | fragment, final period: "User study data values used for standardization." | "using the values in Table 4" [P42] | page 10, after mention.
- Fig. 7 | 3.3 | line chart, column width | x delay, y QoE (1-5), 6 speed lines | three-word fragment, final period: "QoE versus delay." | "which we analyzed and then graphed in Figure 7" [P48] | page 11, after mention.

## 5. Numbers, units and statistics conventions
- Units always spaced; "milliseconds" spelled out in most prose (about 14) and "ms" in dense lists, footnotes, captions (about 9): "a mean base delay of 100 milliseconds" [P24] vs "Delays of 100 & 120 ms" [P36].
- Speed unit introduced once, then abbreviated: "550 pixels/second (px/s), 1100 px/s and 1550 px/s" [P31]; also "in pixels per second" [P36].
- Unhyphenated compound adjectives: "the 30 second time limit per round" [P29]; "at 400 millisecond delay" [P31].
- Ranges: "ranging from 0 to 400 milliseconds" [P5]; "from 150–1550 pixels/second" [P50]; "15-30 minutes" [P23].
- Thresholds with plus sign: "Fast speeds (550+ pixels/second)" and "high delays (100+ milliseconds total)" [P51].
- Approximate counts: "over 80 total participants" [P5]; "over 32k game sessions" [P50]; "more than 40%" [P31]; "about 400 milliseconds" [P29].
- Digits for design parameters ("5 times", "11 possible values", "3 possible speeds"); words for objects in figures ("six trend-lines", "two graphs", "the three fastest").
- Ampersand in compound terms: "Each delay & speed combination" [P14]; "speed & delay combinations" (Table 3 caption).
- Scales: "(1 to 5)" [P22]; "from 1 (worst) to 5 (best)" [P48]; "Mean Ability is from 1 (low) to 5 (high)." (Table 2 caption).
- Means and SDs only in a table: "20.9 (1.9)" (Table 2), with "Standard deviations in parentheses for mean values." No M=/SD= in prose.
- Fit reporting: "(R2 0.93 or above)" [P33]; "adjusted R2 0.99, F-stat 3151 and p < 2.511 × 10−16" [P43-P44]; "(adjusted R2 of 0.99)" [P52]. No equals sign after R2; F without degrees of freedom.
- Equations in tables: "0.39 · ln(x) − 0.11" (Table 3). Model equations displayed (lost in extraction).
- Tools in footnotes: "Using R, https://www.r-project.org/" [P33, P46].
- No effect sizes, no CIs, no error bars, no significance tests on factors. "significant" only in its everyday sense: "a significant portion of the distribution at 30 seconds" [P30]; "adding significant delay" [P49].
- Other formats: "1080p resolution (1920x1080 pixels)" [P16]; "$25 gift card" [P18]; abbreviations defined in parentheses: "(CDFs)", "(QoE)".

## 6. Notable absences (things this paper never does)
- No Related Work section: prior work is one intro paragraph [P4] plus scattered cites (about 9 citation instances, 8 references).
- No Discussion section and no Limitations or Threats section.
- No numbered RQs, hypotheses or contribution bullets (only inline "1) ... 2) ..." lists).
- No inferential tests on the IVs (no ANOVA, t-tests, post-hoc), no effect sizes, no CIs, no error bars.
- No M = / SD = notation in prose; median and mean values are read from charts, rarely stated as numbers.
- No exclusions, outlier rules or data cleaning described; no ethics board named.
- No "players" in prose (only the Fig. 1 caption); no "gamers".
- No figure is cited before the measure is defined; Fig. 1 is never cited in the extracted prose.
- No design guidelines or numeric recommendations for developers beyond the model.
- No QoE statistics beyond one chart.
- No second-person address and no questions in prose.

## 7. The 12 most specific rules an imitator must follow
1. Abstract: one paragraph, 5 sentences, no numbers: trend/challenge, "A fundamental action for ... is ...", "While previous research has ..., there have not been ...", "Our work presents a user study that measures the effects of {IV1} and {IV2} on {DV}", "The analysis shows ...".
2. No Related Work section: one intro paragraph runs seminal model [n] -> extensions [n] -> "While effective for ..., the models fail to ..." -> "Ideally, ..." -> "Our work takes a first step towards providing such a model."
3. Present tense for your own design in intro and conclusion ("We design and implement a game that isolates ..."); past tense only for procedure and measurement ("were solicited", "we measured").
4. One semicolon roadmap sentence ending the intro; Section 2 opens with "we deployed the following methodology: 1) ... (Section 2.1); 2) ... (Section 2.2); and 3) ... (Section 3)."; Section 3 opens with "This section first analyzes ... (Section 3.1), derives ... (Section 3.2) and provides ... (Section 3.3)."
5. Give each design choice its reason in the same sentence: "In order to avoid ...", "To minimize ...", "to avoid situations where ...", "to control for variation", "Since ...".
6. Read every chart in order: "Figure N depicts/presents ..." -> "The x-axis corresponds to {X} and the y-axis the {Y}." -> "The six trend-lines correspond to ..." -> same-data/logscale note -> "From the graphs, ..." -> "This illustrates/suggests that ...".
7. Hedge curve shapes with "appears" ("a trend that appears exponential") and inferences with "suggests"; hedge QoE with "could indicate" plus "further study is warranted".
8. Report only fit statistics, inline and comma-joined ("adjusted R2 0.99, F-stat 3151 and p < ..."); no effect sizes or M=/SD=; means (SD) only in tables as "20.9 (1.9)".
9. Spell out "milliseconds" in most prose and "seconds" always; use "ms" in dense lists, captions and footnotes; introduce "pixels/second (px/s)" once; write "30 second time limit" unhyphenated.
10. Captions: short noun phrase plus 1-2 sentences on line order or scale ("Trend-lines are in order of decreasing puck speed, top to bottom."), each ending with a period.
11. "participants" for recruitment and procedure, "users"/"the user" for performance and QoE; no Oxford comma ("client, network and remote server"); spaced en dashes to append a clause ("– these results were not recorded").
12. Conclusion in five paragraphs: context restated + "This work presents ..." -> "We design and develop ..." with N, sessions, ranges -> "Our findings reveal ..." with thresholds -> "Based on the trends, we model ..." with "(adjusted R2 of 0.99)" -> "Applying this work to ... can validate our model ... Future investigations could examine ...".
