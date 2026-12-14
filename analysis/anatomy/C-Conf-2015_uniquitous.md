# Anatomy: Uniquitous: Implementation and Evaluation of a Cloud-based Game System in Unity (C-Conf-2015_uniquitous)
## 1. Study type and thinking process
- Study type: system/implementation + measurement study + model (no human participants; all experiments are machine measurements).
- Research questions / goals (inferred, none numbered): (1) Build an open source cloud gaming testbed inside Unity so researchers and developers control both system and game content. (2) Find which server components bottleneck performance (micro-experiments). (3) Measure image quality and frame rate as the player perceives them (macro-experiments). (4) Predict frame rate for untested configurations with a regression model.
- Motivation chain:
  - Context: cloud gaming market growth, "estimated to grow from $1 billion in 2010 to $9 billion in 2017 [1]" [P2]; Sony bought Gaikai and OnLive [P2].
  - Benefits to users, developers, publishers (no fixed platform, one build, piracy protection) [P3].
  - Problem: three challenges (network latency, network capacity, server processing delay) need testbeds [P4].
  - Gap: commercial systems are proprietary; GamingAnywhere is open but "completely separated from the game itself" [P5].
  - This paper: Uniquitous, an open source Unity package [P6-P7]; Unity community size used as a reach argument [P6].
  - Approach: describe design, micro-experiments per component, macro-experiments on player-perceived quality, linear regression model [P8].
  - Findings: JPEG quality above 35 gives little benefit; 640 x 480 gives about 15 fps; model correlates 0.995 and 0.981 with measured frame rate [P32, P34, P43].
  - Implications: configure Uniquitous in advance for acceptable performance; test more genres [P47-P48].
- Design decisions with stated justification (decision | reason | quote):
  - Video streaming framework | lowest client workload, most used | "since it reduces the workload on the client the most" [P13]
  - JPEG (intra-frame) encoding | sufficient for prototype, Unity offers decoder | "JPEG encoding is sufficient to implement and evaluate the Uniquitous prototype" [P17]
  - Build in Unity as an independent package | easy for Unity developers | "can blend seamlessly with existing Unity projects" [P6]
  - Prefer frame rate over quality/resolution | prior user study results | "recommendations for Uniquitous configurations preserve frame rate at the cost of frame quality" [P15]
  - Report only Angry Bots in detail | page limit | "Due to space constraints, only the Angry Bots results are discussed" [P33]
  - Model only groups 1 and 2 | audio not a bottleneck | "Since analysis shows audio is not the bottleneck [13]" [P36]
  - Linear regression via Weka, 10-fold CV | predict untested configurations | [P40]
  - SSIM as image quality metric | models distortion from compression | [P29]
- User study details: not applicable. No participants. Hardware: Intel 3.4 GHz i7-3770, 12 GB RAM, AMD Radeon HD 7700, Windows 7 Enterprise, 100 Mbps LAN [P22]. Games: Car Tutorial and Angry Bots (Unity Technologies) [P22]. "Pilot tests" used informally for playability [P34]. Setups: 44 configurations (Car Tutorial), 37 (Angry Bots) [P33]; 200 images, 20 compression ratios, 10 resolutions [P29]; 5-minute run with 1-minute analysis window for bitrate [P27]; ten repeated runs for audio timing [P23].
- Analysis actually performed: averages per frame over fixed frame counts; standard error bars; trendlines; Wireshark bitrate with standard error; SSIM; linear regression (Weka, 10-fold CV); validation on new R and Q values; correlation (0.995, 0.981). Order: architecture -> setup -> measurement method -> per-component times (capture, encoding, bitrate) -> image quality -> frame rate -> model -> validation.
- Claim scoping: heavy "for our system testbed" and "on this setup" scoping [P47, P34]; hedges "potentially", "probably", "somewhat"; defers detail to thesis "[13]" [P21, P28]; no generalization to other hardware beyond the model claim.

## 2. Section-by-section move map
Note: the extracted text drops the headings of Sections III, IV and V and mislabels subsections as related_work; structure is inferred from the roadmap [P9].
### Abstract - purpose: compress problem, system, evaluation, model, validation
[P1] Context definition: defines cloud gaming in one sentence | template: {Topic} is an emerging service based on {technology} which allows {capability}.
[P1] Gap: names proprietary systems, limiting access | template: {Examples} remain proprietary, limiting access for {audience}.
[P1] Contribution: "we present" system | template: In order to address this shortcoming, we present {system} that gives {audience} control over {X}.
[P1] Evaluation + model + validation | template: Detailed experiments evaluate {property} for {parameters}, using {n} games.
### I Introduction - purpose: market context, benefits, challenges, gap, contribution, roadmap
[P2] Market statistics: dollar growth and acquisitions with citation | template: {Topic} is estimated to grow from {$X in year} to {$Y in year} [n].
[P3] Benefits: users, developers, publishers in three parallel sentences | template: {Group} can more easily {benefit} since {reason}.
[P4] Challenges: numbered list in one sentence "1) ... 2) ... and 3)" then need for testbeds | template: {Topic} faces a number of challenges ...: 1) {a}; 2) {b}; and 3) {c}.
[P5] Gap: existing systems and their limits, with an "For instance" example | template: Although {A} can be readily accessed, {limitation}.
[P6] Contribution statement: "we present" + definition of Unity + community size | template: In order to provide {goal}, we present {system}, {description}.
[P7] Features and example uses of the system | template: For example, {object} can be adjusted to study the effect of {X} on {Y}.
[P8] Paper content: two levels of experiments a) and b), model, validation | template: This paper presents {X} and {Y} on two levels: a) {...}; and b) {...}.
[P9] Roadmap: one semicolon-joined sentence | template: The rest of the paper is organized as follows: Section II presents {X}; Section III describes {Y}; ...
### II Related Work - purpose: architecture, frameworks, measurement, tie each to own work
[P10] Section opener: one-sentence scope | template: This section lists research work related to {topic}, in the areas of {a}, {b} and {c}.
[P11] Architecture: Foster et al. four layers, then placement of own work | template: For our work, {system} runs at the {layer}.
[P12] Framework taxonomy: three types, cited authors in present tense | template: {Author} et al. [n] describe {system} using {approach} where {detail}.
[P13] Popularity and own choice | template: {System} also uses the {approach}.
[P14] Measurement: Huang et al. then "Our ... similarly" | template: {Author} et al. [n] measure {X}. Our {experiments} similarly {do Y}.
[P15] Quality studies: Chang, Claypool et al.; ends with implication for own design | template: Based on these conclusions, recommendations for {system} {do X}.
### III Design and Implementation (heading inferred) - purpose: component-by-component walk-through
[P16] Overview: three entities, deployment | template: {System}, shown in Figure {n}, is composed of {k} entities: {A}, {B} and {C}.
### III-A Image Data Flow
[P17] Components: Game Window, Screen Capture, Image Encoding; justification for JPEG | template: The {Component} component is used to {action}.
[P18] Encoder config, transmission via RPC, decoding, display | template: The {Component} component {verb}s {data} to {target}.
### III-B Audio Data Flow
[P19] Sequential component chain with specific numbers (20 ms, 8192 bytes, MP3, UDP) | template: The {Component} component uses {tool}, {definition}, running in {mode}.
### III-C Input Data Flow
[P20] Input types and encodings; GUI limitation and workaround | template: {Input} are translated into {value}.
### IV Micro Experiments (heading inferred) - purpose: per-component processing time
[P21] Section opener with scope limit and thesis pointer | template: This section presents experiments evaluating {X} based on {Fig}, focusing on {Y}.
### IV-A Setup
[P22] Hardware and games | template: All experiments were run on {hardware}. The games tested, {A} and {B}, are provided by {vendor}.
### IV-B Measuring Time
[P23] Three numbered methods with which components each covers | template: {k} different methods provided {measure}: 1) ... This method was used for {components}.
### IV-C Screen Capture
[P25] Trend, game independence, relation to 30 fps target | template: Generally, {metric} increases linearly with {X}, with the exception of {Y}.
### IV-D Image Encoding
[P26] Trend and feasibility threshold | template: There is a slight increase in {metric} as {X} goes from {a} to {b}, with a sharp increase at {c}.
### IV-E Network Bitrate
[P27] Configuration, capture tool, window, result with standard error | template: The downlink bitrate fluctuates around {value}, with a standard error of {se}.
### V Macro Experiments (heading inferred)
[P28] Opener, setup pointer | template: This section presents experiments evaluating {X} as perceived by the player, focusing on {a} and {b}.
### V-A Game Image Quality
[P29] Method: images, SSIM definition | template: In order to evaluate {X}, we used {n} images with {k} ...
[P30] Figure description: axes, points, trendlines | template: The x axis is {X}, and the y axis is {Y}. Each point is {Z}.
[P31-P32] Reading: "From Figure 4, ..." then inference | template: This suggests there is little visual benefit to {X} above {value}.
### V-B Frame Rate
[P33] Method: configurations tested, how frame rate computed, scope cut | template: To evaluate {X}, {n} configurations ... were tested.
[P34] Results and recommendation, ties to prior study [11], pilot tests | template: From Figure 5, {game} can achieve a maximum frame rate of {n} fps at {config}.
### V-C Predicting Frame Rate
[P35] Modeling premise | template: Since {X} depends on {Y}, predicting {X} proceeds by modeling {Z}.
[P36] Thread groups and blocking; "Thus" conclusion | template: Thus, although running in separate threads, {A} and {B} can be blocked by {C}.
[P37-P39] Equations introduced by colon sentences; symbol definitions | template: {T} is {definition}. {F} is the predicted frame rate.
[P40-P41] Regression via Weka; variable key after equation | template: where F is {X}, R is {Y}, and Q is {Z}.
[P42-P43] Validation: new values, Figure 7 description, reading, correlation | template: The actual and predicted frame rate have a correlation of {r} for {A} and {r} for {B}.
### VI Conclusion - purpose: restate, summarize micro and macro, future work
[P44] Restatement of need and contribution | template: This paper presents {system}, {description}.
[P45-P46] Micro summary with "show that" | template: The micro experiments show that {finding}.
[P47] Macro summary and recommendation | template: Validations show our models ... can be used to accurately predict {X}.
[P48] Future work, two sentences | template: Future work can seek to {X}. In addition, more {Y} can be tested, exploring {relation}.

## 3. Signature phrasing (verbatim)
Section openers
- "This section lists research work related to cloud gaming systems, in the areas of architecture, frameworks and measurement." [P10]
- "This section presents experiments evaluating the Uniquitous server components based on the architecture from Figure 1" [P21]
- "This section presents experiments evaluating the Uniquitous system as perceived by the player" [P28]
- "The rest of the paper is organized as follows:" [P9]
- "All experiments were run on PCs with Intel 3.4 GHz i7-3770 processors, 12 GB of RAM" [P22]
Paragraph openers
- "Cloud gaming provides benefits to users, developers and publishers over traditional gaming" [P3]
- "Despite some recent success, cloud gaming faces a number of challenges" [P4]
- "There is no single agreed-upon cloud system architecture." [P11]
- "Generally, the capture time increases linearly with pixels" [P25]
- "There is a slight increase in per-image encoding time as the quality factor goes from 0 to 80" [P26]
Transitions
- "Although these commercial services can be readily accessed, their technologies are proprietary" [P5]
- "In addition to system modifications, by being in Unity, Uniquitous enables game content adjustments" [P7]
- "Thus, although running in separate threads, Screen Capture and Image Transmission can be blocked by Image Encoding." [P36]
- "However, increasing the frame resolution has a pronounced effect on decreasing the frame rate for both games." [P34]
- "Moreover, the processing time of Image Transmission and Image Encoding correlates with game image quality." [P46]
Introducing figures/tables
- "Uniquitous, shown in Figure 1, is composed of three entities" [P16]
- "The SSIM results are shown in Figure 4." [P30]
- "The results are show in Figure 7." [P42] (typo "show" in source)
- "From Figure 4, higher resolution images have better SSIM." [P31]
- "From Figure 5, Angry Bots can achieve a maximum frame rate of 41 fps" [P34]
- "The x axis is the JPEG quality factor, and the y axis is the SSIM." [P30]
Reporting results and numbers
- "The downlink bitrate fluctuates around 3.5 Mbps, with a standard error of 0.025" [P27]
- "The actual and predicted frame rate have a correlation of 0.995 for Car Tutorial and 0.981 for Angry Bots." [P43]
- "This suggests there is little visual benefit to JPEG quality factors above 35." [P32]
- "Both games tested can achieve 15 fps at a resolution of 640×480" [P34]
Statistical reporting
- "Each point is the average SSIM per frame for an experimental run" [P30]
- "Ten runs were repeated and averaged for the results." [P23]
- "a Weka classifier [15] with a 10-fold cross validation to make a linear regression model" [P40]
Describing the game/system
- "Uniquitous is open source, allowing modification and configuration of internal cloud gaming structures" [P7]
- "Unity is a cross-platform game creation system with a game engine and integrated development environment." [P6]
- "The Image Display component is implemented using the DrawTexture() method" [P18]
Describing procedure/participants/hardware
- "The PCs were connected by a 100 Mbps network LAN." [P22]
- "Wireshark13 captured the network packets sent between the Uniquitous server and the client during this time." [P27]
- "For reproducibility, all results derive from an image captured from Car Tutorial." [P29]
Citing prior work
- "Chang et al. [10] propose a methodology for quantifying the performance of gaming thin-clients." [P15]
- "Huang et al. [3] measure system delays in GamingAnywhere" [P14]
- "Based on previous results [11], frame rate is more important to players than resolution" [P34]
Hedging/limiting
- "probably due to unaccounted for processing that accumulates more with more frames per second" [P43]
- "Capture times are potentially low enough to achieve a target frame rate time of 30 fps" [P25]
- "Based on pilot tests, under these settings, both games are quite playable." [P34]
Limitations
- "Due to space constraints, only the most important components are presented, with a full evaluation available in the thesis [13]." [P21]
- "the higher resolution images are not tested at higher JPEG quality factors since RPC limits prevent images larger than 64 Kbytes" [Fig. 5 caption]
Future work
- "Future work can seek to increase Uniquitous frame rates and/or support higher resolutions and image qualities." [P48]
- "While future work could use inter-frame compression (e.g., H.264)" [P17]
Conclusion closers
- "Validations show our models based on resolution and image quality can be used to accurately predict frame rates" [P47]
Abstract sentences
- "Cloud gaming is an emerging service based on cloud computing technology" [P1]
- "Detailed experiments evaluate the performance of Uniquitous for two main parameters, game resolution and game image quality" [P1]

## 4. Figures and tables
- Fig. 1 | III | architecture block diagram | red image, green audio, blue input flows; dashed = same machine, solid = network | "Fig. 1. Uniquitous architecture" fragment, no final period | "Uniquitous, shown in Figure 1, is composed of three entities" | in-text reference precedes figure (P16); long explanatory paragraph (as extracted) describes colors.
- Fig. 2 | IV-C | line/scatter with error bars | x pixels, y capture time ms, blue squares Car Tutorial, red dots Angry Bots | "Fig. 2. Screen capture time versus resolution for both games" no period | no explicit in-text quote in extraction; descriptive paragraph "Figure 2 shows the per frame screen capture time for both games at nine different resolutions" | text after figure description.
- Fig. 3 | IV-D | line chart | x JPEG quality factor, y encoding time ms, one trendline per resolution | "Fig. 3. Image encoding time versus JPEG encoding quality factor for Angry Bots" | "Figure 3 shows the image encoding time versus JPEG encoding quality factor" | described then read.
- Fig. 4 | V-A | line chart | x JPEG quality, y SSIM, trendlines per resolution | "Fig. 4. SSIM versus JPEG encoding quality factor for Car Tutorial" | "The SSIM results are shown in Figure 4." then "From Figure 4, higher resolution images have better SSIM." | first reference precedes figure.
- Fig. 5 | V-B | line chart | x JPEG quality, y frame rate, trendlines per resolution | "Fig. 5. Frame rate versus JPEG quality factor for Angry Bots" | "From Figure 5, Angry Bots can achieve a maximum frame rate of 41 fps" | extended caption includes RPC 64 Kbyte note.
- Fig. 6 | V-C | structure diagram of thread groups | four groups with components | "Fig. 6. Parallel working structure of Uniquitous Server" | "illustrated in Figure 6" [P36] | in-text reference first.
- Fig. 7 | V-C | scatter | x predicted fps, y actual fps, diagonal = perfect prediction | "Fig. 7. Actual versus predicted frame rate" | "The results are show in Figure 7." | followed by P43 axis explanation.
- Caption pattern: short "X versus Y for {game}" noun phrase, "Fig. N." prefix, no final period. No tables.
- Figure paragraph pattern: "The x axis is ..., and the y axis is ... Each point is ..." (P30, P43) then reading paragraph.

## 5. Numbers, units and statistics conventions
- Units spaced: "3.4 GHz", "12 GB", "100 Mbps", "20 ms", "30 fps", "64 Kbytes"; "milliseconds" spelled in prose once: "under 33 milliseconds" [P25], "every 20 milliseconds" [P39].
- Resolutions: "640 × 480", "210 × 114" (also "640×480" without spaces in P34); "fps" for frame rate, "Mbps" 3.5, "Kbps" 32.
- Dollars: "$1 billion in 2010 to $9 billion in 2017" [P2].
- Standard error given as bare number: "standard error of 0.025", "0.159" (no unit repeated).
- Correlation: "a correlation of 0.995 for Car Tutorial and 0.981 for Angry Bots" (three decimals, no r symbol, no p value).
- No means with SD, no CIs, no hypothesis tests, no effect sizes, no p-values. Error bars: "standard error bars" in caption text.
- Significance wording: none; qualitative terms "marked increase", "modest increase", "slight", "pronounced effect".
- Numbering lists inline "1) ... 2) ..." inside sentences [P4, P23].
- Equations displayed on separate lines, symbols defined after ("T1′ is the processing time..."); set membership "Tcoroutine ∈[0, 20]".
- Small integers: "three", "two", "5 minutes" written as "five minutes" [P27]; counts like "44 configurations" digits; "200 images".

## 6. Notable absences
- No user study, no participants, no questionnaires, no ethics or compensation.
- No hypothesis tests, p-values, effect sizes, confidence intervals.
- No explicit limitations section; limits appear only as space constraints and RPC limit.
- No explicit research questions or contribution bullet list.
- No standalone discussion section; interpretation sits inside results paragraphs.
- No tables; seven figures only.
- No latency measurement of end-to-end play (client-side delay not evaluated).
- No mention of "we found"; results use "show", "suggests", "can achieve".
- No acknowledgments or reference to funding in extracted text.
- No Oxford comma in most lists: "users, developers and publishers", "frame rate, image quality, image resolution and audio quality".

## 7. The 12 most specific rules an imitator must follow
1. Open with a one-sentence definition of the topic: "Cloud gaming is an emerging service based on ..." and give market statistics with a citation in the first paragraph.
2. List challenges in a single sentence with "1) ...; 2) ...; and 3) ..." numbering.
3. State the gap by contrasting an "Although X can be readily accessed, ..." clause with the limit, followed by "For instance," an example.
4. Introduce the system with "In order to ..., we present {System}, ..." and define technologies (Unity) in an apposition.
5. Use a one-sentence semicolon-joined roadmap: "The rest of the paper is organized as follows: Section II presents ...; Section III describes ...".
6. Open every major section with a one-sentence scope statement: "This section presents experiments evaluating ..., focusing on ...".
7. In related work, use present-tense reporting verbs ("propose", "measure", "describe") with "et al. [n]" and end each cluster with a link to own work ("Our micro-experiments ... similarly decompose").
8. Describe each software component in a parallel sentence: "The {Component} component {verb} ..." with exact API names and numbers (20 ms, 8192 bytes).
9. Describe each figure with "The x axis is ..., and the y axis is ... Each point is the average ..." then read it with "From Figure N, ...".
10. Use fragment captions, "Fig. N. {Y} versus {X} for {game}", without a final period.
11. Report numbers in prose with unit spacing ("3.5 Mbps", "30 fps") and give only a standard error or correlation as statistics; hedge interpretation with "probably", "somewhat", "suggests".
12. Close with a conclusion that restates the contribution then summarizes micro, macro, and model in "The micro experiments show that ..." sentences, ending with a two-sentence "Future work can seek to ... In addition, ..." paragraph.
