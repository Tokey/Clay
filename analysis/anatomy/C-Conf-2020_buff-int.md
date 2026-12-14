# Anatomy: Measuring and Modeling the Impact of Buffering and Interrupts on Streaming Video Quality of Experience (C-Conf-2020_buff-int)
## 1. Study type and thinking process
- Study type: user study + model (a controlled lab study whose data are fit with a logarithmic analytic QoE model, then applied to a buffer-size decision example)
- Research questions / goals (inferred, never numbered): (1) How much does QoE (annoyance) degrade for buffering delay versus playout interrupts? (2) Which is costlier for the same amount of waiting time? (3) Can the data be turned into an analytic model that lets a client pick a buffer size? Closest stated goal: "direct, quantitative comparisons of the impact on QoE for buffering delays versus interrupts" [P1].
- Motivation chain:
  - Context: streaming video growth, especially mobile (60 percent, 2.7 billion, Cisco 82%) [P2].
  - Problem: congestion makes receive rate fall below playout rate, so video stops; playout buffers help but delay the start [P2, P3].
  - Trade-off: bigger buffer = fewer interrupts but longer wait [P3].
  - Gap: commercial and academic work counts buffering/interrupts or infers QoE from watch time, but does "not measure, much less report, how each affects user QoE" [P4].
  - Need: players cannot pick buffer sizes without the comparative cost of delay versus interrupts; they "resort to heuristics" [P5].
  - This paper: user study isolating each factor, then a model [P7].
  - Findings: interrupts about 2x worse than same total waiting; both logarithmic [P8].
  - Implications: model usable by clients to choose buffer sizes; worked example (Fig. 10) [P43-P45].
- Design decisions with stated justification:
  - Broad content set, live action only | avoid content bias | "so as not to let specific content unduly influence opinions on QoE" [P17]
  - Clips 30 s, single scene, no transitions | control content variation | "each clip contained a single scene with no transitions" [P18]
  - Artificial delay/interrupts via Movie Maker, YouTube spinner on black | controlled manipulation | [P18]
  - Videos stored locally | avoid uncontrolled streaming artifacts | "to avoid any additional artifacts ... from streaming that were not controlled" [P21]
  - Each interrupt 1 s, evenly spaced | allows equal-waiting comparison (4 interrupts vs 4 s buffer) | "Since each interrupt is 1 second" [P35]
  - Reference video with no delay/interrupts shown first | give a best-case anchor | "this video had the best conditions to use as a reference" [P27]
  - Logarithmic model | prior psychophysics (WQL) | "we fit a logarithmic regression model" based on Egger et al. [P36]
  - Additive total annoyance | Mok et al. found no interaction | "assuming the annoyance due to buffer delays is independent" [P41]
  - Floor at 1.25 | log goes to minus infinity at zero | "that is used as a minimum value for both functions" [P40]
  - Cohen's d plus Bonferroni t tests | quantify magnitude, not just significance | [P32]
- User study details:
  - IVs: buffer delay (2, 4, 8, 16 s) and number of 1-s interrupts (2, 4, 8, 16); video content (17 videos). Plus one control (no delay, no interrupts). 4+4+1 = 9 conditions but 17 videos; each video re-encoded eight ways [P19].
  - DVs: annoyance (QoE) on 5-point slider; content opinion on 5-point slider [P22]. No performance measure.
  - Design: stated as "between-subjects study, where different users watch the same content" [P19], although every user rates all 17 videos (a within-style design; wording is loose). Counterbalancing: not stated.
  - N: 37 in Section 4.1 and conclusion; abstract says "over thirty users"; intro says "Over 30 users" [P1, P7, P30, P47].
  - Recruitment: University email lists and Social Science research participant pool [P24]. Compensation: raffle for a $25 gift card [P25]. Session: about 15 minutes [P28].
  - Hardware: Dell PCs, Intel i7-3770, 12 GB RAM, Windows 7; 24" Dell U2412M LCD, 1920x1200, 59p Hz; headphones; bright fluorescent lab [P23, P27].
  - Questionnaire: demographics in Qualtrics (gender, age, major, streaming experience) [P27]; annoyance and content sliders. Practice rounds: none beyond the reference video. Exclusions: none reported.
  - Data points: "about 600 quantifiable QoE data points" [P7].
- Analysis actually performed and order: demographics (4.1) -> content ratings (Fig 5, no correlation with QoE) -> CDF of annoyance for buffer delay (Fig 6) with ANOVA, pairwise t tests + Cohen's d (Table 1) -> same for interrupts (Fig 7, Table 2) -> compare CDF shifts -> mean annoyance with 95% CI (Fig 8) -> logarithmic regression for each factor with adjusted R2 (Eqs 1, 2) -> combined additive model (Eq 3) -> equivalence curve (Eq 4, Fig 9) -> hypothetical application (Fig 10).
- Claim scoping: findings tied to specific parameters ("1280x720 pixels, 30 f/s and 30 seconds long"); assumption of independence flagged and left to future study; lab setting flagged; "to the best of our knowledge" used twice for novelty; "about" for the 2:1 ratio; "suggesting" for CDF readings.

## 2. Section-by-section move map
### Abstract - purpose: compress context, trade-off, design, N, headline finding, model, use
[P1] context: streaming clients use buffers | template: {Systems} use {mechanism} to {goal}, especially important for {setting}.
[P1] trade-off: buffer size trades delay against interrupts | template: The {param} trade-off: {cost A} with {cost B}.
[P1] problem: best choice depends on relative QoE impacts | template: The best {choice} ... depends upon the relative impacts of {A} and {B} on {QoE}.
[P1] approach: "We design user study experiments that..." | template: We design user study experiments that isolate {A} and {B}, allowing for {comparison}.
[P1] sample: "over thirty users watched and rated 17 videos" | template: In our user study, over {N} users {did X} {n} {stimuli}, encoded with varying {factors}.
[P1] result: ratio finding | template: Analysis of the data reveals {A} more costly to {QoE} than {B} by a factor of about {k} to 1.
[P1] model and use | template: The data is used to construct an analytic model of QoE which ..., a model that can be a tool for {application}.
### 1 Introduction - purpose: motivate, gap, approach, results preview, roadmap
[P2] context stats: mobile video growth with citations | template: Over {x} percent of {pop} ... in {year}, more than any other {category} [n].
[P2] problem mechanism: congestion definition | template: {Term} for {domain} means {definition}.
[P3] technique: playout buffering explained with Figure 1 | template: {Technique}, depicted in Figure {n}, is a technique that can {benefit}.
[P3] trade-off: larger buffer, longer wait | template: However, the larger the {X}, the longer the {Y}.
[P4] prior work gap: five sentences each "X, but" | template: {Source type} ... but do not measure, much less report, {target}.
[P5] need: why quantification matters | template: Unfortunately, {goal} can only be done if {condition} are quantified.
[P6] illustration: Figure 2 conceptual QoE plane | template: For an illustration of {concept}, consider Figure {n}.
[P7] approach: user study overview | template: Our approach is to take a step towards {goal} by measuring and then modeling {X} through a user study.
[P8] results preview: headline, guideline, model | template: Analysis of the results shows that {finding}; as a guideline, {rule of thumb}.
[P9] roadmap: single semicolon sentence | template: The rest of this paper is organized as follows: Section 2 summarizes ...; Section 3 describes ...; Section 4 ...; and Section 5 ....
### 2 Related Work - purpose: position against six prior works, one paragraph each, no subheadings
[P10] foundation work used: Egger et al. | template: {Authors} [n] discuss {basis}. ... We use this {model} in modeling our {X}.
[P11] prior work + limitation + benefit | template: {Authors} study {X}. ... However, their explorations do not consider {Y}. Work such as theirs could benefit from {Z}.
[P12] prior work + size comparison | template: Our work is based on a 3x larger user study and quantifies {X} more precisely.
[P13] real-world dataset work | template: Our work is complementary in that we also analyze {X}, thus confirming these results, but we also develop {Y}.
[P14] analytic model work | template: Our work is complementary to such approaches in that {contribution} can be used by {other layer}.
[P15] most closely related | template: Research by {Authors} [n] is most closely related to ours, ... Our work reproduces aspects ... and extends their work by {list}.
### 3 Methodology - purpose: five-step method overview with subsection pointers
[P16] method list: numbered inline list with section refs | template: Our method to measure {X} is as follows: 1) {step} (Section 3.1); 2) ...; and 5) {step} (Section 4).
### 3.1 Videos
[P17] source and content | template: {Stimuli} were selected from {source}. A broad range of content was chosen, from {A} to {B}, with the intent to {goal}.
[P18] technical specs and re-encoding | template: All videos had an original source of {spec}. ... Each video was then re-encoded with {manipulation} using {tool}.
[P19] conditions per video: eight ways | template: Each video was re-encoded in {n} ways - with {a} different {X} and {b} different {Y}.
[P20] levels: one line | template: {Factor} were {levels}.
[P21] storage rationale | template: The pre-encoded videos were stored locally during the user study in order to avoid {artifact}.
### 3.2 Interface
[P22] interface walkthrough with Figure 3 | template: Figure {n} shows a screenshot of {interface}. The top line shows ...; The main graphic shows ...
### 3.3 Lab
[P23] lab and hardware, Figure 4 | template: Our user study was conducted in {place}, the layout shown in Figure {n}. The {devices} were {specs}.
### 3.4 Procedure
[P24] recruitment | template: Participants were solicited through {channels}.
[P25] incentive | template: Incentives included {incentive} for participating.
[P26-P27] numbered steps (1)-(5) in one paragraph | template: (1) The user {did X}. (2) The user {did Y}. ...
[P28] duration | template: The total time to complete the user study for one user, including {parts}, was about {n} minutes.
### 4 Analysis - purpose: roadmap of subsections
[P29] section roadmap | template: This section presents {A} (Section 4.1), {B} (Section 4.2), and {C} (Section 4.3).
### 4.1 Demographics
[P30] demographics with counts, mean, SD | template: {Number-word} users participated in the study. {n} identified as {x} and {m} as {y}, ...
### 4.2 Results
[Fig 5 text] content ratings (figure paragraph, no P#) | template: Figure {n} shows the distribution of {X}, ...; Subsequent analysis showed no correlation ..., so we do not consider {Y} further.
[Fig 6 text + P31] CDF description, ANOVA, overlap caveat | template: Figure {n} depicts {chart}. The x-axis is ...; An ANOVA test shows there was a significant effect of {IV} on {DV} at the 0.05 significance level [F(1, 286) = 10.91, p = 0.001].
[P32] pairwise tests and effect size definition | template: We compare the mean ... for each pair by doing independent, 2-tailed t tests (alpha = 0.05) with a Bonferroni correction, as well as compute the effect sizes.
[P33] interrupts counterpart | template: Similar to Table 1, we compare {X} via t tests and compute effect sizes, shown in Table 2.
[P34] cross-figure comparison | template: Comparing Figure 7 to Figure 6 shows {pattern}, suggesting {interpretation}.
[P35] equal-waiting comparison, novelty claim, bridge to model | template: ... to the best of our knowledge, Figure 8 is the first graph to quantitatively compare {A} and {B}.
### 4.3 Model
[P36-P39] fit logarithmic model, equations 1 and 2, adjusted R2 | template: ... we fit a logarithmic regression model to {DV} ... The adjusted R2 is {value}.
[P40] caveat on log asymptote and floor | template: Note, given {property}, {X} go asymptotically to ... Since {fact}, that is used as a minimum value.
[P41-P42] combine additively, Eq 3, then solve for equivalence, Eq 4 | template: Thus, assuming {independence}, the total {DV} {A_t} is then:
[P43] how to use Figure 9 as a decision rule | template: The blue curve in Figure {n} provides guidance for {decision}. When {state}, if {condition lies below}, {action}.
[P44] hypothetical example, Figure 10 | template: For example, consider a hypothetical example in Figure {n}. The x-axis is ...; the y-axis is ...
[P45] worked computation of QoE at A-D | template: Using Equation {n}, the QoEs for points A, B, C and D are computed and shown in ... (lower is better).
### 5 Conclusion - purpose: restate trade-off, contributions, future work in one paragraph each
[P46] recap of problem and gap | template: {Mechanism} accommodate {variation} using {technique}, especially important for {setting}. ... to the best of our knowledge, there have not been measurements directly comparing {A} versus {B}.
[P47] "This paper presents" summary of method and result | template: This paper presents the derivation of a model that can {goal}. ... Analysis of the data shows {finding}.
[P48] future work with limitations folded in | template: While the model is a promising step towards {goal}, there are additional areas of future work that can be considered.

## 3. Signature phrasing
### Section openers
- "Streaming video clients use playout buffers to smooth out variations in network bitrates, especially important for mobile devices." [P1]
- "The increasing power of today's computers coupled with the rise in network capacities has fueled the growth in streaming video." [P2]
- "Our approach is to take a step towards ascertaining the best video buffer sizes by measuring and then modeling" [P7]
- "Our method to measure degradation to streaming video quality of experience (QoE) for number of interrupts versus buffering delay is as follows:" [P16]
- "This section presents the demographics of the users that participated in the study (Section 4.1)," [P29]
- "Videos were selected from the Internet, primarily YouTube." [P17]
- "Thirty-seven users participated in the study." [P30]
### Paragraph openers
- "Playout buffering, depicted in Figure 1, is a technique that can reduce stops in video playout" [P3]
- "Unfortunately, choosing the best buffer size can only be done if the comparative impacts on QoE" [P5]
- "Analysis of the results shows that based on total time, playout interrupts have a larger degradation to QoE" [P8]
- "Research by Hoßfeld et al. [10] is most closely related to ours," [P15]
- "Each video was re-encoded in eight ways" [P19]
- "Based on Egger et al. [9], since the expectation is for annoyance to increase sharply then more gradually" [P36]
### Transitions
- "However, as long as the buffer does not drain completely, the video playout can proceed smoothly, without interruption." [P3]
- "Thus, the size of the buffer is an important parameter the video player chooses" [P3]
- "In other words, the amount that delay impacts viewing QoE compared to the amount that interrupts impact viewing QoE" [P5]
- "Moreover, the models can be combined to provide an overall model for QoE" [P8]
- "Similarly, if the buffer size chosen and resulting number of interrupts lies above the curve" [P43]
- "Thus, the best QoE is at one of the points: A, B, C or D." [P44]
- "Decreasing the interrupts from 1 to 0, however, going from point C to point D, requires 100 seconds of buffering" [P45]
### Introducing figures and tables
- "Figure 3 shows a screenshot of the user study interface." [P22]
- "the layout shown in Figure 4" [P23]
- "The t test and effect size results are shown in Table 1." [P32]
- "Similar to Table 1, we compare interrupts via t tests and compute effects sizes, shown in Table 2" [P33]
- "Comparing Figure 7 to Figure 6 shows the distributions shifted to the right for interrupts" [P34]
- "Figure 6 depicts cumulative distribution functions (CDFs) of the annoyance levels for different amounts of buffer delay." [Fig 6 text]
- "For an illustration of a possible representation of QoE for buffering and interrupts, consider Figure 2." [P6]
- "The x-axis is the annoyance level and the y-axis is the cumulative distribution." [Fig 6 text]
### Reporting results and numbers
- "Analysis of the data reveals interrupts more costly to QoE than the corresponding amount of buffering by a factor of about 2 to 1." [P1]
- "buffer times of about 30 seconds degrade QoE the same as do 2 one-second interrupts in playout." [P8]
- "Content ratings for the 5 point scale averaged a low of 2.25 for Roller Hockey to a high of 4.1 for John Oliver." [Fig 5 text]
- "The best quality is achieved at point C, where the QoE is 4.2." [P45]
- "Ages ranged from 17-22 years with a mean and median of 20." [P30]
- "was 4.7, with a standard deviation of 0.9." [P30]
### Statistical reporting
- "An ANOVA test shows there was a significant effect of buffer delay on annoyance at the 0.05 significance level [F(1, 286) = 10.91, p = 0.001]." [Fig 6 text]
- "independent, 2-tailed t tests (alpha = 0.05) with a Bonferroni correction, as well as compute the effect sizes." [P32]
- "The adjusted R2 is 0.88." [P37]
- "Generally small effect sizes are anything under 0.2, medium is 0.2 to 0.5, large 0.5 to 0.8, and very large is above 0.8." [P32]
### Describing the game/system
- "With playout buffering, the client buffers received video for some time before playing it out at the normal playout rate." [P3]
- "The user presses the play button and watches the video until completion." [P22]
- "The buffering and interrupts were depicted in the videos as the YouTube buffering animation on a black background." [P18]
### Describing procedure, participants, hardware
- "The computers were Dell PCs with Intel i7-3770 processors and 12 GB of RAM, running Microsoft Windows 7." [P23]
- "Incentives included a raffle for a $25 gift card for participating." [P25]
- "Participants were solicited through advertising via University email lists" [P24]
- "was about 15 minutes." [P28]
- "Twenty-two identified as male and 15 as female, about the same gender breakdown as our University as a whole." [P30]
### Citing prior work
- "Commercial systems have quantified the amount of buffering and/or interrupts observed" [P4]
- "Mok et al. [16] investigate the relationship among network quality of service (QoS) and video quality of experience (QoE)." [P12]
- "Our work is complementary in that we also analyze the impact of buffer time relative to interrupts" [P13]
- "Our work reproduces aspects of Hoßfeld et al.'s for confirmation, and extends their work by computing effect sizes" [P15]
- "Our study confirms the authors' results that interrupts degrade QoE more than do the initial buffer delays." [P12]
### Hedging and limiting
- "suggesting annoyance levels are higher for the number of interrupts tested compared to the amount of buffer delays tested." [P34]
- "While this result has been suggested before (e.g., [10]) and may even make intuitive sense," [P35]
- "to the best of our knowledge, Figure 8 is the first graph to quantitatively compare buffering and interrupts." [P35]
### Limitations
- "Lastly, the results are taken in a laboratory setting which may influence user tolerance for buffer delay" [P48]
- "The QoE model, Equation 3, assumes the impact of buffer delay and number of interrupts on QoE are independent." [P48]
### Future work
- "Future work could repeat the experiments in non-laboratory settings and tease out" [P48]
- "Additional research can investigate if the results hold for a wider range of video lengths and encoding parameters" [P48]
### Conclusion closers
- "providing a tool for analyzing buffer sizing in video clients to determining buffer sizes that maximize QoE." [P47]
- "While the model is a promising step towards choosing and evaluating playout buffer sizes," [P48]
### Abstract sentences
- "We design user study experiments that isolate buffering delays and interrupts" [P1]
- "In our user study, over thirty users watched and rated 17 videos with a broad range of content" [P1]

## 4. Figures and tables
Fig 1 | Introduction | system diagram (playout buffer with incoming rate A, playout rate B) | boxes/arrows | fragment, final period: "Playout buffer as part of a streaming video system." | "Playout buffering, depicted in Figure 1," | before/at first reference, same page.
Fig 2 | Introduction | conceptual plot, interrupts annoyance (x) vs buffering annoyance (y), equivalence lines | origin = best | sentence caption, 3 sentences, final periods: "Lines represent regions of equivalent quality." | "consider Figure 2." | just after its reference.
Fig 3 | 3.2 | screenshot of study interface | n/a | 3-word fragment with period: "User study interface." | "Figure 3 shows a screenshot of the user study interface." | right after.
Fig 4 | 3.3 | photo of lab | n/a | fragment, period: "Lab for user study." | "the layout shown in Figure 4" | same page.
Fig 5 | 4.2 | horizontal bar chart, mean content ratings per video with standard error bars | sorted high to low | two sentences: "Horizontal bars are mean ratings across all users, shown with standard error bars." | "Figure 5 shows the distribution of the content ratings, ordered high to low" | opens the results subsection, before the first reference is read.
Fig 6 | 4.2 | CDF lines for 4 buffer delays | x annoyance, y cumulative | fragment, period: "Cumulative distribution of annoyance for buffer delay." | "Figure 6 depicts cumulative distribution functions (CDFs)" | after reference.
Table 1 | 4.2 | pairwise t test p and Cohen's d for buffer delays | pairs by level | fragment, period: "Buffer delay annoyance t tests and effect sizes." | "shown in Table 1" | after reference.
Fig 7 | 4.2 | CDF for 4 interrupt counts | same axes as Fig 6 | fragment, period | "Figure 7 depicts a CDF of the annoyance levels for different numbers of interrupts, with the same axes as for Figure 6." | after reference.
Table 2 | 4.2 | pairwise tests, interrupts | as Table 1 | fragment, period | "shown in Table 2" | after reference.
Fig 8 | 4.2 | mean annoyance with 95% CI, dual x-axis (delay bottom, interrupts top), trendlines | y annoyance | fragment with parenthetical, period: "Mean annoyance for buffer delay (bottom axis and trendline) and interrupts (top axis and trendline)." | "Figure 8 shows a graph of the mean annoyance levels versus ..." | after reference, reused in 4.3.
Fig 9 | 4.3 | line plot of Eq 4 equivalence curve, buffer delay x, interrupts y | blue curve | title fragment + sentence: "QoE for interrupts versus buffer delay. The curved line depicts where ..." | "The blue curve in Figure 9 provides guidance" | after reference.
Fig 10 | 4.3 | hypothetical red zig-zag line, labeled points A-D, QoE values in upper right | x buffer delay, y interrupts | "Choosing Buffer Size." then two sentences | "consider a hypothetical example in Figure 10." | after reference.
Pattern: every figure paragraph repeats a fixed script: "depicts {chart}. The x-axis is X and the y-axis is Y." then trend description, then test.

## 5. Numbers, units and statistics conventions
- Units spaced and spelled: "30 seconds", "2, 4, 8 and 16 seconds", "15 minutes", "12 GB of RAM", "1280x720 pixels at 30 frames per second"; "30 f/s" and "24" Dell" appear in a few places. Resolution written "1280x720" without spaces.
- Percent: "Over 60 percent" and "82%" both used in the same paragraph [P2].
- Number words: sentence-initial "Thirty-seven users" [P30]; elsewhere digits "17 videos", "37 participants", "2 one-second interrupts" (digit + hyphenated word).
- Means: described in prose ("a mean and median of 20", "was 4.7, with a standard deviation of 0.9"), not (M = ..., SD = ...).
- CIs and SE: "shown bounded by a 95% confidence interval", "standard error bars".
- Test format: "[F(1, 286) = 10.91, p = 0.001]" in square brackets; "p < 0.0001"; "(alpha = 0.05)" and "at the 0.05 significance level".
- Effect sizes: Cohen's d with verbal bins "small ... medium ... large ... very large"; reported in Table 1 and 2, then read as words ("large effect size").
- Regression: adjusted R2 as "0.88", "0.99"; equations displayed and numbered, variables defined after ("where b is the buffer delay, in seconds").
- Significance wording: "is significant with a large effect size"; "significant effect of ... on annoyance".
- Ratios: "a factor of about 2 to 1", "about 2x greater", "3x larger".
- Table-heavy statistics: pairwise values live in tables; prose reads only the pattern.

## 6. Notable absences (things this paper never does)
- No numbered RQs or bulleted contribution list.
- No separate Discussion or Limitations section; limits sit inside the conclusion paragraph.
- No explicit hypotheses.
- No per-participant data, no demographics table, no exclusion criteria.
- No (M = , SD = ) formatting; no confidence intervals in prose.
- No counterbalancing or randomization statement, no practice round beyond the reference video.
- No "we found" style sentence-after-sentence results; results are mostly read from figures.
- No subsections in Related Work or Introduction.
- No figure for the model-fit equations in prose (equations set off as display).
- No emotion, humor or second person; no contractions.

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a mechanism sentence ("Streaming video clients use X to ...") followed by a trade-off sentence; include exactly one numeric headline ("by a factor of about 2 to 1").
2. Write the introduction as context statistics with citations, mechanism, trade-off, then a prior-work paragraph where each sentence ends in "but" plus a limitation.
3. Include an illustrative conceptual figure early ("For an illustration ..., consider Figure 2.").
4. End the introduction with a one-sentence semicolon-joined roadmap: "The rest of this paper is organized as follows: Section 2 ...; Section 3 ...".
5. Use one Related Work paragraph per prior paper, formatted "{Authors} [n] {present verb} ..." then "Our work is complementary in that ..." or "Our work reproduces ... and extends".
6. Open Methodology with a numbered inline list pointing to subsections: "1) ... (Section 3.1); 2) ...".
7. Describe the study in passive past ("Videos were selected", "Participants were solicited") and list procedure as (1)-(5) in one paragraph.
8. Introduce each figure with "Figure N depicts ..." then "The x-axis is ... and the y-axis is ...", then describe trends, then state tests.
9. Give pairwise stats in tables and read only the pattern: "From the table, the difference between 2 seconds and 16 seconds ... is significant with a large effect size".
10. Caption figures as short noun phrases ending in a period; add explanatory sentences only when encoding needs it.
11. Hedge novelty and interpretation with "to the best of our knowledge" and "suggesting"; keep 'about' before ratios.
12. Fold limitations and future work into the final conclusion paragraph, starting "While the model is a promising step ..." and closing with "Future work could ...".
