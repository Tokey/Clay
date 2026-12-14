# Voice: Measuring and Modeling the Impact of Buffering and Interrupts on Streaming Video Quality of Experience (C-Conf-2020_buff-int)
claypool_lab | 2020 | Proceedings of the 18th International Conference on Advances in Mobile Computing & Multimedia (MoMM)
## A. Section by section
### Abstract
- Moves in order:
  - context: clients use buffers to smooth bitrates.
  - trade-off: buffer size trades start delay against mid-video interrupts.
  - need: best size depends on relative QoE impact.
  - design: user study isolating the two factors.
  - sample: over thirty users, 17 videos.
  - finding: interrupts cost about 2 to 1.
  - model and use: analytic model as a tool for clients.
- Sentence shapes: "Streaming video clients use", "The playout buffer sizes trade-off", "We design user study experiments", "In our user study, over", "Analysis of the data reveals", "The data is used". Present tense, "we" appears once, 7 sentences, long final sentence (about 50 words), no parentheses except the acronym QoE, numbers few.
- Templates:
  - {Systems} use {mechanism} to smooth out {variation}, especially important for {setting}.
  - We design user study experiments that isolate {A} and {B}.
  - Analysis of the data reveals {A} more costly to {QoE} than {B} by a factor of about {k} to 1.
  - The data is used to construct an analytic model of {QoE} which incorporates {A} and {B}.
- Quotes:
  - "Analysis of the data reveals interrupts more costly to QoE than the corresponding amount of buffering" [P1]
  - "over thirty users watched and rated 17 videos with a broad range of content" [P1]
### Introduction
- Moves in order: context with market statistics; mechanism of congestion; playout buffering technique; trade-off; prior-work gap (one sentence per source); need for quantified comparison; conceptual illustration (Fig 2); approach; results preview; roadmap.
- Sentence shapes: "The increasing power of", "Playout buffering, depicted in", "However, the larger the buffer", "Unfortunately, choosing the best", "Instead, if the impacts", "Our approach is to". Present tense for explanation, passive past for what was done ("were selected", "were re-encoded"), "we" rare; sentences 20-45 words with many citations in brackets; stats in the first paragraph only.
- Templates:
  - {Technique}, depicted in Figure {n}, is a technique that can {benefit}.
  - {Source} has {done X}, but does not measure, much less report, {target}.
  - Unfortunately, {goal} can only be done if {condition} are quantified.
  - Our approach is to take a step towards {goal} by measuring and then modeling {X}.
  - The rest of this paper is organized as follows: Section 2 ...; Section 3 ....
- Quotes:
  - "but do not measure, much less report, how each affects user QoE" [P4]
  - "current video players must resort to heuristics to choose buffer sizes, hoping these result in the best viewing experiences" [P5]
  - "Our approach is to take a step towards ascertaining the best video buffer sizes" [P7]
### Related Work
- Moves in order: one paragraph per prior paper (Egger, Modlovan, Mok, Dobrian, Li and Kim, Hoßfeld), each with a description then a positioning sentence; closest work last.
- Sentence shapes: "Egger et al. [9] discuss", "Mok et al. [16] investigate", "Their user study results show", "Our work is complementary", "Our study confirms". Present tense throughout, cited authors as agents ("The authors describe", "They produce"), 20-35 words, no numbers except "3x larger" and "3 levels".
- Templates:
  - {Authors} [n] investigate {topic}. They {produce/derive} {artifact}.
  - Our work is complementary in that {contribution}, thus confirming these results.
  - Our work reproduces aspects of {Authors}' for confirmation, and extends their work by {list}.
  - Work such as theirs could benefit from {X}.
- Quotes:
  - "Our work is based on a 3x larger user study and quantifies the relationship between buffering and interrupts more precisely." [P12]
  - "Research by Hoßfeld et al. [10] is most closely related to ours" [P15]
### Methodology (Sections 3, 3.1-3.4)
- Moves in order: numbered method list with pointers; videos (source, specs, encoding, levels, storage); interface; lab and hardware; recruitment and incentive; numbered procedure steps; duration.
- Sentence shapes: "Videos were selected from", "All videos had an original", "Each video was then re-encoded", "Buffer delays were 2,", "A graphical user interface was created", "Our user study was conducted". Past tense, passive dominant, "we" nearly absent, short 8-25 word sentences, heavy spec numbers, one-sentence paragraphs common (P20, P21, P24, P25, P28).
- Templates:
  - {Stimuli} were selected from {source}, with the intent to {goal}.
  - Each video was re-encoded in {n} ways - with {a} different {X} and {b} different {Y}.
  - The user {did step}, ... (1) ... (2) ... (3) ... in one paragraph.
  - The total time to complete the study for one user was about {n} minutes.
- Quotes:
  - "Interrupts were each one second, uniformly placed in the video for 2, 4, 8, and 16 interrupts." [P20]
  - "Incentives included a raffle for a $25 gift card for participating." [P25]
### Results or Analysis (Section 4)
- Moves in order: roadmap of subsections; demographics; content ratings (Fig 5); CDF figure with axes, trend, ANOVA; t test and Cohen's d method; table reading; cross-figure comparison; mean plot; regression equations; combination; equivalence curve; worked example.
- Sentence shapes: "We compare the mean", "The Cohen's d effect size quantifies", "From the table, the difference", "Comparing Figure 7 to", "Since each interrupt is", "Based on Egger et al.", "Using Equation 3". Present tense for figures and equations, past for participants; "we" for actions; sentence 20-45 words; one-sentence-ish equation lead-ins ("is:").
- Templates:
  - Figure {n} depicts {chart}. The x-axis is {X} and the y-axis is {Y}.
  - From the table, the difference between {A} and {B} is significant with a {size} effect size.
  - Comparing Figure {a} to Figure {b} shows {pattern}, suggesting {interpretation}.
  - Since {fact}, that is used as a {role} for both functions.
  - For example, consider a hypothetical example in Figure {n}.
- Quotes:
  - "From the table, the difference between 2 seconds and 16 seconds of buffer delay is significant with a large effect size" [P32]
  - "Generally, the effect sizes for interrupts are larger than those for buffer delay." [P33]
  - "The best quality is achieved at point C, where the QoE is 4.2." [P45]
### Discussion
- absent as a section; interpretation sits inside 4.2 and 4.3 ("suggesting annoyance levels are higher" [P34]).
### Limitations
- no section; folded into Conclusion future-work paragraph (independence assumption, fixed parameters, lab setting).
### Conclusion and future work
- Moves in order: recap of trade-off; gap statement; "This paper presents" summary of method and result; "While the model is a promising step" then four future-work items.
- Sentence shapes: "Video players accommodate the", "Thus, there is a trade-off", "This paper presents the", "A user study with 37", "While the model is", "Lastly, the results are". Present tense summary, past for what was done, 40-70 word first paragraph sentences, no "we".
- Templates:
  - This paper presents the derivation of a {model} that can {goal}.
  - While the model is a promising step towards {goal}, there are additional areas of future work.
  - {Study} that explicitly measures {X} can verify if this assumption holds.
  - Future work could repeat the experiments in {setting} and tease out {differences}.
- Quotes:
  - "Additional research can investigate if the results hold for a wider range of video lengths" [P48]
  - "Future work could repeat the experiments in non-laboratory settings" [P48]
## B. Results reporting
- Figure intro, step by step: (1) name figure and chart type ("Figure 6 depicts cumulative distribution functions (CDFs) of the annoyance levels"); (2) define axes in one sentence; (3) name series ("There are four trend lines, one for each buffer delay"); (4) describe visible separation; (5) add test with brackets; (6) add caveat about overlap.
  - Example 1: "Figure 8 shows a graph of the mean annoyance levels versus the buffer delays and number of interrupts." [Fig 8 text]
  - Example 2: "The x-axis is the annoyance level and the y-axis is the cumulative distribution." [Fig 6 text]
- Distinct statistic and number formats:
  - "[F(1, 286) = 10.91, p = 0.001]"
  - "[F(1, 301) = 99.80, p < 0.0001]"
  - "(alpha = 0.05) with a Bonferroni correction"
  - "The adjusted R2 is 0.88."
  - "with a standard deviation of 0.9"
  - "a mean and median of 20"
  - "shown bounded by a 95% confidence interval"
  - "Thirty-seven users participated in the study."
  - "by a factor of about 2 to 1"
- Tense, person and hedging: present tense for figures ("shows", "depicts"), past for procedure; "we" only for analysis choices ("we compare", "we fit"); hedges "suggesting", "about", "generally", "indicating"; before a number: pointer to the figure or table; after: an interpretation sentence.
- Number load: values mostly live in tables, figures and equations; typical prose results sentence has 1-3 numbers; densest: "Content ratings for the 5 point scale averaged a low of 2.25 for Roller Hockey to a high of 4.1 for John Oliver." [Fig 5 text]
## C. Characteristic words
1. "about" - ratios and times: "about 2 to 1", "about 15 minutes".
2. "thus" - "Thus, the best QoE is at one of the points".
3. "however" - "However, the larger the buffer, the longer".
4. "that is" / "(i.e., ...)" - "(i.e., interrupts)".
5. "for example" - "For example, if the client chose a 50 second buffer".
6. "to the best of our knowledge" - novelty hedge, twice.
7. "quantify / quantifiable" - "quantifiable QoE data points".
8. "complementary" - "Our work is complementary in that".
9. "suggesting" - "suggesting annoyance levels are higher".
10. "moreover" - "Moreover, the models can be combined".
11. "in other words" - restatement in [P5].
12. "thus confirming" - "thus confirming these results".
13. "users" - person noun throughout.
14. "trade-off" - "a fundamental trade-off".
15. "playout" - technical term repeated.
16. "directly" - "direct, quantitative comparisons".
17. "Unfortunately" - problem pivot in [P5].
18. "Similarly" - "Similarly, if the buffer size chosen".
19. "where" - "where the QoE is 4.2".
20. "Generally" - "Generally small effect sizes are anything under 0.2".
## D. Against the reference profiles
Mean sentence length | matches advisor | many 25-45 word sentences, e.g. abstract final sentence about 50 words
Person noun | matches advisor | "users" ("over thirty users", "37 users"), "participants" less
Headline N | matches advisor | "Thirty-seven users participated in the study." [P30]
Related work tense | matches advisor | "Mok et al. [16] investigate", "They produce"
Own earlier work | no evidence | n/a
Descriptives | matches advisor | "was 4.7, with a standard deviation of 0.9" (prose, not M = )
Effect sizes | matches neither | Cohen's d with Bonferroni t tests, like student, but no dz and prose scale
Caption style | matches student | fragments with final periods: "Lab for user study."
Roadmap | matches both | single semicolon-joined sentence [P9]
Method sentence about the design | matches advisor | "Our approach is to take a step towards ... through a user study" [P7]
Definition before use | matches student | effect size defined inside the table paragraph [P32]
Oxford comma share | matches advisor | "2, 4, 8, and 16" and "2, 4, 8 and 16" both appear (mixed)
"since" per 1k | matches advisor | "Since each interrupt is 1 second", "Since the average annoyance level" (about 5 uses)
"while" per 1k | matches advisor | "While this result has been suggested before", "While the model is"
Conclusion future work | matches student | "Future work could repeat the experiments"
Spaced units | matches neither | "30 seconds", "12 GB", rarely ms
Past-tense verb share | matches advisor | present tense for figures and explanation, past in method
Citation rate per 1k | matches advisor | dense bracket citations in intro, about 7 in P4-P5
## E. If a writer with the student's habits imitated this paper
1. They would write "Thirty-one participants"; this paper uses "users" ("Thirty-seven users participated").
2. They would add (M = , SD = ) parentheses; this paper writes "a mean and median of 20" and "standard deviation of 0.9" in prose.
3. They would report dz effect sizes; this paper uses Cohen's d with prose bins and tabulates them.
4. They would put numbered RQs or contribution bullets; this paper uses a single approach paragraph.
5. They would write related work in past tense ("found", "showed"); this paper uses present ("investigate", "produce").
6. They would define terms in the figure paragraph only; this paper defines Cohen's d before the table and explains axes after "depicts".
7. They would end with a "Future work could ..." sentence only; this paper opens future work with "While the model is a promising step".
8. They would use spaced ms units and many decimals; this paper uses seconds, one-word integers, few decimals.
## F. Register and word choice
- Academic vocabulary (formal where plainer exists):
  1. "ascertaining" - "step towards ascertaining the best video buffer sizes"
  2. "inevitably" - "the video must inevitably stop playing"
  3. "ascertain" - "model that can ascertain the best"
  4. "unduly" - "unduly influence opinions on QoE"
  5. "commensurate"-type: "corresponding amount" - "than the corresponding amount of buffering"
  6. "complementary" - "Our work is complementary"
  7. "depicted" - "depicted in Figure 1"
  8. "solicited" - "Participants were solicited through"
  9. "asymptotically" - "go asymptotically to minus infinity"
  10. "analytic" - "an analytic model of QoE"
  11. "incorporates" - "incorporates the impacts of buffering delays"
  12. "fueled" - "has fueled the growth in streaming video"
  13. "degradation" - "degradation to the viewer's quality"
  14. "quantifiable" - "about 600 quantifiable QoE data points"
  15. "ascertain via 'derive'" - "derives our QoE models"
- Nominal style (verbatim):
  - "the degradation to the viewer's quality of experience"
  - "the comparative impacts on QoE"
  - "relationship between buffering and interrupts"
  - "quantification" (as "quantified")
  - "playout buffer requirements"
  - "the derivation of a model"
  - "the interaction between accompanying audio"
  - "a quantitative measure of the magnitude of the difference"
- Plain spots:
  - "Videos were selected from the Internet, primarily YouTube." [P17]
  - "The user presses the play button and watches the video until completion." [P22]
  - "may even make intuitive sense" [P35]
- Verbs: (a) study and authors do: design, select, re-encode, solicit, compare, fit, derive, present, compute, model. (b) data show: show, reveal, suggest, indicate, confirm, depict, degrade, yield, increase, lie. Typical quotes:
  - select: "A set of short videos with a range of content were selected and re-encoded" [P7]
  - compare: "we compare the mean annoyance values for buffer delay" [P32]
  - show: "Analysis of the results shows that" [P8]
  - suggest: "suggesting annoyance levels are higher" [P34]
- Fingerprint sentences:
  1. "Unfortunately, choosing the best buffer size can only be done if the comparative impacts on QoE for buffering delay and interrupts are quantified." [P5]
  2. "Our work is complementary in that we also analyze the impact of buffer time relative to interrupts" [P13]
  3. "to the best of our knowledge, Figure 8 is the first graph to quantitatively compare buffering and interrupts." [P35]
  4. "As a guideline, buffer times of about 30 seconds degrade QoE the same as do 2 one-second interrupts in playout." [P8]
  5. "Point C is better than points A or B because a modest increase in the buffer size from 0 to 10 seconds" [P45]
