# Voice: Uniquitous: Implementation and Evaluation of a Cloud-based Game System in Unity (C-Conf-2015_uniquitous)
claypool_lab | 2015 | Proceedings of the IEEE Games, Entertainment, Media Conference (GEM)
## A. Section by section
### Abstract
- Moves in order: definition: defines cloud gaming; gap: proprietary systems limit access; contribution: presents open source prototype; evaluation: experiments on two parameters and two games; model: predicts frame rate; validation: shows accuracy and releases platform.
- Sentence shapes: "Cloud gaming is an emerging..."; "Commercial cloud gaming systems, such as..."; "In order to address this..."; "Detailed experiments evaluate the..."; "Validation experiments show the...". Present tense, "we" once, six sentences, long loaded sentences (30+ words), no numbers.
- Templates: {Topic} is an emerging service based on {tech} which allows {X}. / {Systems} remain proprietary, limiting access for {audience}. / In order to address this shortcoming, we present {system}. / Validation experiments show the accuracy of our model.
- Quotes: "Commercial cloud gaming systems, such as Playstation Now and StreamMyGame remain proprietary, limiting access for game developers and researchers." [P1]
### Introduction
- Moves in order: market context: dollars and acquisitions; benefits: users, developers, publishers; challenges: numbered three; gap: proprietary and separated open source; contribution: present Uniquitous; features: configurable parameters with example uses; paper content: micro and macro levels plus model; roadmap.
- Sentence shapes: "Cloud gaming is estimated to..."; "Despite some recent success, cloud..."; "Although these commercial services can..."; "For instance, researchers cannot easily..."; "In order to provide a..."; "Uniquitous is open source,...". Present tense, passive for estimates, "we present" once; medium to long sentences with participial tails ("allowing...", "thus reducing..."); footnote numbers appended to names (Gaikai1).
- Templates: Despite {success}, {topic} faces a number of challenges: 1) {a}; 2) {b}; and 3) {c}. / Although {A} can be readily accessed, {limit}. / For example, {object} can be adjusted to study the effect of {X} on {Y}. / This paper presents {X} on two levels: a) {...}; and b) {...}.
- Quotes: "Cloud gaming services mean players no longer need to play a game on a fixed platform" [P3]; "While GamingAnywhere [3] provides a open source cloud gaming system, it remains completely separated from the game itself" [P5].
### Related Work
- Moves in order: scope sentence; architecture taxonomy with own placement; framework taxonomy with cited systems; own choice; measurement work linked to own micro-experiments; quality studies leading to design recommendation.
- Sentence shapes: "This section lists research work..."; "There is no single agreed-upon..."; "Cloud gaming frameworks can be classified..."; "Huang et al. [3] measure..."; "Chang et al. [10] propose..."; "Based on these conclusions, recommendations...". Present tense throughout ("propose", "describe", "demonstrate"); cited authors are subjects; own work stated third person ("Uniquitous also uses"), and "Our micro-experiments ... similarly".
- Templates: {Author} et al. [n] {present-verb} {contribution}. / For our work, {system} runs at {layer}. / Our {experiments} similarly {do X}. / Based on these conclusions, {design choice}.
- Quotes: "Claypool et al. [11] use a custom game with levels that combine different actions and perspectives" [P15]; "Their user study results show that frame rate has a much greater influence on user performance than does frame resolution." [P15]
### System design and implementation (heading lost in extraction; Sections III-A to III-C)
- Moves in order: overview with figure; image data flow component by component; audio flow; input flow with workaround.
- Sentence shapes: "The Game Window component is..."; "The encoder is configurable with..."; "The Audio Capture component records..."; "Mouse clicks are translated into..."; "Instead, the Input Reception component...". Present tense, mostly passive or component-as-subject; very dense with API names and numbers; sequential chain sentences.
- Templates: The {Component} component {verb}s {data} {via/using} {tool}. / {Input type} are translated into {value}. / {X} cannot be transferred since {reason}. / Since {fact}, {component} is implemented using {method}.
- Quotes: "The Screen Capture component is used to capture the game screen from the Game Window" [P17]; "Mouse clicks are translated into an integer value, 0 or 1." [P20]
### Micro experiments (Section IV)
- Moves in order: scope and thesis pointer; setup hardware; measurement methods numbered; per-component result paragraphs (trend + threshold); network bitrate with stats.
- Sentence shapes: "This section presents experiments..."; "All experiments were run..."; "Three different methods provided..."; "Generally, the capture time..."; "Higher resolution images take..."; "Uniquitous was configured with...". Past tense for procedure, present for trends; passive procedure; short result paragraphs of 1-3 sentences.
- Templates: Due to space constraints, only {X} are presented, with {full result} available in {source}. / {Metric} increases linearly with {X}, with the exception of {Y}. / {Metric} is mostly independent of {Z}.
- Quotes: "The capture time is mostly independent of the game." [P25]; "Due to space constraints, only the most important components are presented" [P21].
### Macro experiments (Section V, including model)
- Moves in order: scope; image quality method (SSIM); figure axes; reading and inference; frame rate method; results with recommendation; modeling premise; thread group analysis; equations; regression; validation; correlation.
- Sentence shapes: "In order to evaluate the..."; "The SSIM results are shown..."; "From Figure 4, higher resolution..."; "Since the frame rate depends..."; "Whichever processing time is larger..."; "In order to validate our model,...". Mixed past and present; "we" for methods; active "we used"; passive for shown results.
- Templates: In order to {evaluate X}, we used {n} {items} with {k} {levels}. / The x axis is {X}, and the y axis is {Y}. Each point is {Z}. / This suggests there is little {benefit} to {X} above {value}. / Since {premise}, {conclusion}.
- Quotes: "Each point is the average SSIM per frame for an experimental run" [P30]; "Based on pilot tests, under these settings, both games are quite playable." [P34]
### Discussion and limitations
- Absent as sections. Interpretation is embedded ("probably due to unaccounted for processing" [P43]); limits stated as "Due to space constraints" [P21, P33] and the RPC 64 Kbyte caption note.
### Conclusion and future work
- Moves in order: need for testbeds and restated contribution; micro results; macro results and recommendation; future work in two sentences.
- Sentence shapes: "Realizing the potential for cloud..."; "This paper presents Uniquitous,..."; "The micro experiments show that..."; "Moreover, the processing time of..."; "Validations show our models..."; "Future work can seek...". Present tense, "show" as reporting verb, "this paper" as actor.
- Templates: Realizing the potential for {topic} requires {need}. / The {micro} experiments show that {finding}. / Validations show our models ... can be used to {predict X}. / Future work can seek to {X}. In addition, {Y} can be tested.
- Quotes: "Realizing the potential for cloud gaming requires testbed systems for researchers and developers." [P44]; "Future work can seek to increase Uniquitous frame rates and/or support higher resolutions and image qualities." [P48]
## B. Results reporting
- Figure intro, step by step: (1) state the figure number with the finding or content ("The SSIM results are shown in Figure 4."); (2) define axes ("The x axis is the JPEG quality factor, and the y axis is the SSIM."); (3) say what a point is ("Each point is..."); (4) read: "From Figure 4, higher resolution images have better SSIM."; (5) segment the curve numerically and infer "This suggests...". Example 2: "From Figure 5, Angry Bots can achieve a maximum frame rate of 41 fps at a 210 × 114 resolution and 1 JPEG encoding."
- Formats: "standard error of 0.025"; "fluctuates around 3.5 Mbps"; "correlation of 0.995 for Car Tutorial and 0.981 for Angry Bots"; "44 configurations for Car Tutorial and 37 configurations for Angry Bots"; "10-fold cross validation"; "Tcoroutine ∈[0, 20]"; "under 33 milliseconds"; "a minimum of 15 fps".
- Tense, person, hedging: present for results ("can achieve", "shows"), past for procedure ("were tested"); hardly any "we" in results; before a number comes the trend or the figure pointer, after a number comes an implication or recommendation; hedges "somewhat", "probably", "potentially", "quite".
- Number load: mostly in prose and figures; no tables. Typical results sentence carries 1-3 numbers. Most number-dense: "From Figure 5, Angry Bots can achieve a maximum frame rate of 41 fps at a 210 × 114 resolution and 1 JPEG encoding." [P34]
## C. Characteristic words
1. "in order to" - "In order to address this shortcoming" [P1]
2. "such as" - "mobile devices, such as laptops, tablets and smart phones" [P3]
3. "thus" - "Thus, although running in separate threads" [P36]
4. "since" - "since it reduces the workload on the client" [P13]
5. "although" - "Although these commercial services can be readily accessed" [P5]
6. "while" - "While GamingAnywhere [3] provides" [P5]
7. "in addition" - "In addition, this paper presents a model" [P8]
8. "moreover" - "Moreover, the processing time of Image Transmission" [P46]
9. "generally" - "Generally, the capture time increases" [P25]
10. "for instance" - "For instance, researchers cannot easily explore" [P5]
11. "based on" - "Based on previous results [11]" [P34]
12. "show/shows" - "The micro experiments show that" [P45]
13. "suggests" - "This suggests there is little visual benefit" [P32]
14. "allowing / enabling" - "allowing modification and configuration" [P7]
15. "configuration(s)" - "predicting frame rates for Uniquitous configurations" [P40]
16. "researchers and developers" - "testbed systems for researchers and developers" [P44]
17. "readily" - "can be readily accessed" [P5]
18. "pronounced effect" - "has a pronounced effect on decreasing the frame rate" [P34]
19. "due to" - "Due to space constraints" [P21]
20. "seamlessly" - "can blend seamlessly with existing Unity projects" [P6]
## D. Against the reference profiles
Mean sentence length | matches advisor | many 25-40 word sentences in intro and design
Short sentences share | matches advisor | few short sentences; short ones cluster in results ("The capture time is mostly independent of the game.")
Paragraph | matches advisor | many one to three sentence paragraphs in micro and macro sections (P25, P26)
One-sentence paragraphs | matches advisor | about 12 of 48 paragraphs
"we" per 1k | matches advisor | "we present", "we used" only about 4 times
"our" per 1k | matches advisor | "our model", "Our micro-experiments", "our conclusions" about 4-5 times
Past-tense share | matches advisor | past only for procedure ("were tested", "was configured")
Present-tense share | matches advisor | most sentences present
Related work tense | matches advisor | "propose", "measure", "describe", "demonstrate"
Own earlier work | matches advisor | third person: "Claypool et al. [11] use"
Subordinator-initial sentences | matches advisor | "Although", "While", "Since", "Despite" openers about 8 sentences
Transition-initial sentences | matches advisor | "Thus", "Moreover", "In addition", "However", "Instead" about 8
"since" per 1k | matches advisor | "since" used about 8 times
Oxford comma share | matches advisor | "users, developers and publishers" no serial comma
Spaced units | matches student | "100 Mbps", "20 ms", "12 GB" all spaced
"ms" vs "milliseconds" | matches neither | "20 ms" and "milliseconds" both used
Headline N | no evidence | no participants
Person noun | matches advisor | "players" and "users" both; "researchers", "developers"
Descriptives | matches neither | standard error only
Effect sizes | matches advisor | none
Caption style | matches advisor | fragment noun phrase, no final period
Definition before use | matches student | axes defined in the figure paragraph, not before
Conclusion future work | matches student | "Future work can seek to ..."
Roadmap | matches advisor | one semicolon-joined sentence [P9]
Method sentence about design | matches advisor | "we present Uniquitous ..." with purpose clause
## E. If a writer with the student's habits imitated this paper
1. Would open results with past tense "we found"; this paper uses present "show", "suggests", "can achieve".
2. Would add Bonferroni, dz or p-values; this paper reports only standard error and correlation.
3. Would use Oxford commas; this paper writes "users, developers and publishers".
4. Would put a definition sentence before the figure paragraph; this paper defines axes inside it.
5. Would use "Future work could"; this paper writes "Future work can seek to".
6. Would write captions with final period and fuller sentences; this paper uses "Fig. 2. Screen capture time versus resolution for both games".
7. Would write "players" and "participants"; this paper names "researchers and developers" as the audience.
8. Would give more first-person detail ("we decided"); this paper uses component-as-subject passive description.
## F. Register and word choice
- Academic vocabulary: "proprietary" ("technologies are proprietary" [P5]); "readily accessed" ("can be readily accessed" [P5]); "seamlessly" ("blend seamlessly with existing Unity projects" [P6]); "inherent in" ("inherent in the physical distance" [P4]); "bottlenecks" ("exploration of system bottlenecks" [P7]); "decompose" ("similarly decompose the system" [P14]); "perceived by" ("as perceived by the player" [P8]); "marked increase" ("a marked increase in SSIM" [P31]); "pronounced effect" [P34]; "negligibly small" ("negligibly small compared to the processing" [P38]); "effectively ignored" [P38]; "configurable" ("The encoder is configurable" [P18]); "mostly independent" [P25]; "tradeoffs" ("evaluating cloud gaming performance tradeoffs" [P44]); "realizing the potential" [P44].
- Nominal style: "the design and implementation of Uniquitous" [P8]; "exploration of possible solutions" [P4]; "identification of performance bottlenecks" [P4]; "modification and configuration of internal cloud gaming structures" [P7]; "estimation of performance for games and hardware" [P8]; "Validation of the model" [P8]; "game content adjustments" [P7]; "network transmissions" [P20].
- Plain spots: "Based on pilot tests, under these settings, both games are quite playable." [P34]; "This makes it difficult for researchers to explore new technologies" [P5]; "The capture time is mostly independent of the game." [P25].
- Verbs: (a) authors: present, evaluate, use, run, measure, configure, test, compute, validate, choose; (b) data: show, suggest, increase, fluctuate, achieve, correlate, provide, depend, limit, determine. Typical quotes: present: "we present an open source cloud-based game system prototype" [P1]; show: "Validations show our models ... can be used to accurately predict frame rates" [P47]; increase: "the capture time increases linearly with pixels" [P25]; fluctuate: "The downlink bitrate fluctuates around 3.5 Mbps" [P27].
- Fingerprint sentences:
  1. "Realizing the potential for cloud gaming requires testbed systems for researchers and developers." [P44]
  2. "Although these commercial services can be readily accessed, their technologies are proprietary, providing no way for researchers to access their code." [P5]
  3. "From Figure 4, higher resolution images have better SSIM." [P31]
  4. "Generally, most of the data points are near this line, showing the accuracy of the model." [P43]
  5. "Thus, although running in separate threads, Screen Capture and Image Transmission can be blocked by Image Encoding." [P36]
