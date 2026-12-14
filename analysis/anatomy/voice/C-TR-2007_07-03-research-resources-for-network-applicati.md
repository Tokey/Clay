# Voice: Research Resources for Network Application Studies (C-TR-2007_07-03-research-resources-for-network-applicati)
claypool_first | 2007 | Technical Report WPI-CS-TR-07-03

Scope note: a short grant-style report (about 21 paragraphs, roughly 1,500 words, plus a caption list). Counts below are rough, read by hand, and marked "about" where they are estimates. Paragraph IDs follow the deep-read file. Several "sections" in the file are labelled [other] or [methodology]; the headings were used to decide what each block is.

## A. Section by section

### Abstract
- Moves in order:
  - Motivation: the field is changing and assessment is hard. [P1]
  - Gap statement: this work tries to close the gap with three projects. [P1]
  - Resource claim: the requested funds built a lab that controls performance. [P1]
  - Scope line: each project uses the shared lab for a different application type. [P1]
- Sentence shapes: 4 sentences in one paragraph of about 170 words. Openers are "The growth of computer networks has led to ...", "However, without precise information on how ...", "This research attempts to bridge ...", "With the requested research resources, we have developed ...". Mostly present perfect or present for the aims, past for the lab build. Sentence length is high (25-45 words); the second sentence carries a long subordinate chain. Numbers appear as list markers "1)", "2)", "3)" inline, not as data.
- Templates:
  - "{Trend} has led to increasing diversity of {object}, including {examples}." (fits any intro)
  - "Without precise information on {factor}, it is difficult to {assess} {target}."
  - "This research attempts to bridge this gap in {area} with {number} innovative projects."
  - "With the requested research resources, we have developed {resource} that allows us to {control}."
- Quotes:
  - "The growth of computer networks has led to increasing diversity of Internet applications" [P1]
  - "This research attempts to bridge this gap in understanding with three innovative projects" [P1]
  - "Each project shares research resources in the new laboratory" [P1]

### Introduction
- Moves in order:
  - Background on Internet growth and diversity. [P2]
  - Design requirement: the QoS needs of applications must be studied on latency, loss and throughput. [P2]
  - Application classes by tolerance: file transfer, browsing, real-time (one sentence each). [P2]
  - Trade-off statement: repair reduces loss but adds latency. [P2]
  - Significance: knowing how real-time apps react is the first step to design. [P2]
  - Classification for DiffServ: latency tolerance gives designers a basis. [P2]
  - Pointer to Figure 1. [P2]
  - Roadmap lead-in: "We have used the research resources to conduct ..." followed by a numbered list of three projects with section pointers. [P3]-[P6]
  - Resource summary: the resources let the three projects share one controlled environment. [P7]
- Sentence shapes: 9 sentences in P2 (about 230 words) alone; the paragraph is about three times the average. Openers: "The growth in the popularity ...", "In order to design ...", "Traditional applications such as ...", "Web browsers are also concerned ...", "Emerging real-time applications such as ...", "Adaptive repair techniques promise to ...", "Knowing how these real-time applications ...", "In addition, classifications ...". Sentence length is high; about 5 of 9 sentences in P2 run past 25 words. Present tense for general claims, present perfect for the lab. Third-person "applications" are the subject; "we" appears only in P3 and P7.
- Templates:
  - "In order to {design} the next generation {system}, the {requirement} of these {objects} must be studied."
  - "{Class} such as {examples} {verb} {metric} but are {less/more} tolerant of {factor} than other applications."
  - "{Knowing how} these {objects} react to {factor} is the crucial first step in designing {target}."
  - "We have used the research resources to conduct {activity} for {domain}, forming the core of {number} projects:"
- Quotes:
  - "Traditional applications such as file transfer, Usenet news and email are primarily concerned with throughput" [P2]
  - "Knowing how these real-time applications react to latency and loss is the crucial first step" [P2]
  - "Emerging real-time applications such as IP telephony and networked games typically have the lowest throughput requirements" [P2]
  - "We have used the research resources to conduct system and user studies for emerging applications" [P3]

### Resources (system/method description)
- Moves in order:
  - Purpose: effective user studies and accurate system measures need dedicated equipment. [P8]
  - Inventory by category, one per paragraph; each starts with a bold-style "Name - description" lead. [P9]-[P13]
  - Servers: capacity and multiprocessors, so server processing does not degrade. [P9]
  - Workstations: streaming and games need fast CPUs, memory, graphics. [P10]
  - Consoles: the differences in console interfaces demand console-game study. [P11]
  - Network gear: PC "routers" running NIST Net emulate WAN conditions. [P12]
  - Software: commercial clients and servers needed for realistic environments. [P13]
- Sentence shapes: Each category sentence opens with a noun phrase and a dash ("Application Servers - high-performance computers for hosting streaming media servers"). Present tense for what the equipment does; past only for "we established" and "we also acquired". Long noun chains; sentences carry 18-25 words. Parentheses used for examples "(switches, hubs and cables)" and the lab tool name.
- Templates:
  - "{Category} - {adjective} {equipment} for {function} {objects}."
  - "{Category} {verb} {resource} {adjective} enough to {goal}."
  - "{Device} are used to emulate {condition} over a {network}, allowing fine-grained control of {factor}."
  - "The {differences} in {interfaces} demands the study of {objects} in addition to {others}."
- Quotes:
  - "Application Servers - high-performance computers for hosting streaming media servers" [P9]
  - "In order to conduct effective user studies and accurate system level measurements of application and network performance, we established dedicated high-end equipment" [P8]
  - "Most importantly, PC routers running NIST Net1 are used to emulate network conditions over a WAN" [P12]

### Highlights (overview of results)
- Moves in order:
  - Output count: one journal paper and twelve conference papers from the award. [P14]
  - Pointer to details in the individual papers and a project web page. [P14]
- Sentence shapes: 3 sentences in one paragraph. Opener "The award has supported research that has thus far resulted in ...". Present perfect for output; no evaluation. Numbers as numerals ("1 journal publication", "12 peer-reviewed conference publications") with citations attached.
- Templates:
  - "The award has supported research that has thus far resulted in {number} {type} publication [{cite}]."
  - "This section highlights some of the specific research contributions."
- Quotes:
  - "The award has supported research that has thus far resulted in 1 journal publication [1]" [P14]
  - "This section highlights some of the specific research contributions." [P14]

### Section 3.1 Streaming Video (results of the video study)
- Moves in order:
  - Setup: streamed commercial video over a wireless campus network while logging link-layer data. [P15]
  - Framing: a forecasting analogy (weather) with a metric and a predictor. [P15]
  - Figure 2 reading: average wireless capacity as predictor; axes; histogram strip; verdict. [P16]
  - Figure 3 contrast: IP loss rate is not an effective predictor; threshold numbers. [P16]
  - Summary: six predictors compared; signal strength and link capacity most accurate. [P17]
  - Implication: the weather-forecast idea can help adapt streaming. [P17]
- Sentence shapes: Openers "The research resources supported experiments ...", "A forecasting analogy was used ...", "Average wireless capacity is the predictor for ...", "IP packet loss rate is the predictor for ...", "Unlike average wireless capacity, ...", "Only when the loss rate is ...", "Overall, after examining six different predictors ...". Results verbs are present; method verbs past. Passive appears for analogies ("was used"). Sentences 15-35 words; numbers in most of them.
- Templates:
  - "{Predictor} is the predictor for the {weather map} in Figure {n}."
  - "The x axis is the {variable} and the y axis is the {variable}."
  - "The lack of significant vertical overlap in the map suggests {predictor} is an effective predictor of {outcome}."
  - "{Predictor}, unlike {other}, is not effective for forecasting {outcome}."
- Quotes:
  - "A forecasting analogy was used to emphasize the importance of predicting streaming video quality" [P15]
  - "The lack of significant vertical overlap in the map suggests average wireless capacity is an effective predictor of frame rate" [P16]
  - "Unlike average wireless capacity, the IP packet loss rate is not effective for forecasting video frame rate" [P16]

### Section 3.2 Network Games (results of the games work and meta-analysis)
- Moves in order:
  - Study credit: user studies on system performance for network games. [P18]
  - Classification: games sorted by player perspective and model. [P18]
  - Categories: three categories with examples in parentheses. [P18]
  - Meta-analysis: prior latency results normalized and combined to quantify effects. [P18]
  - Caption-level reading of Figure 4 (in the caption list): curve fit, gray threshold band, ordering of classes. [caption text]
- Sentence shapes: 4 sentences in P18 and 4 prose sentences in the Figure 4 text. Openers "The research resources supported user studies ...", "The effects of latency are determined by ...", "Practically, all games fall into one of three categories", "A meta analysis of previous work ...". Plain opener "Practically," stands out. Present tense for the classification, past for the study.
- Templates:
  - "The {effects} of {factor} are determined by a classification based on {criterion}."
  - "{Figure} summarizes {outcome} for the different classes of {objects}."
  - "The horizontal gray area around {value} in {Figure} is a visual indicator of typical {group} tolerances for {factor}."
  - "The exact threshold depends upon {factor}, but generally {outcome} above this threshold is acceptable."
- Quotes:
  - "The effects of latency are determined by a classification based on the player perspective" [P18]
  - "Practically, all games fall into one of three categories" [P18]
  - "The horizontal gray area around 0.75 in Figure 4 is a visual indicator of typical player tolerances for latency" [caption text]

### Section 3.3 Media Repair (results of the metric and repair study)
- Moves in order:
  - Credit: a novel metric (distorted playable frame rate, RD) developed with the resources. [P19]
  - Metric definition in one sentence before the figure paragraph, with the abbreviation in parentheses. [P19]
  - Study size: a user study with over 70 users rating videos. [P19]
  - Figure 5 reading: axes, rating scale endpoints "(1)" to "(5)", 95% CI, "almost linear". [P20]
  - Repair system: adaptive repair (cited) adjusts repair data from loss, RTT, content. [P21]
  - Figure 6 reading: playable frame rate vs packet loss, adjusted vs no repair; verdict. [P21]
- Sentence shapes: Openers "The research resources supported development of ...", "The distorted playable frame rate (RD) provides an estimate ...", "The work included a comprehensive user study ...", "Visually, the relationship between RD and user score is almost linear.", "Using this new measure of quality, ...", "From the data in these figures, ...". Present tense for figures and verdicts, past for the system built. Long adjectival noun chains.
- Templates:
  - "{Metric} provides an estimate of {quality} when {technique} and {technique} are employed."
  - "The work included a comprehensive {study} with over {N} users that provided {scores} for {comparison}."
  - "Using this new measure of {quality}, a {system} was developed that dynamically adjusts {parameter} based on {inputs}."
  - "From the data in these figures, {technique} provides better {quality} over the range of {condition}."
- Quotes:
  - "The work included a comprehensive user study with of over 70 users that provided scores for comparing with RD" [P19]
  - "Visually, the relationship between RD and user score is almost linear." [P20]
  - "From the data in these figures, adjusted repair provides better video quality over the range of network loss rates" [P21]

### Limitations, Related work, Discussion, Conclusion and future work
- absent. No related-work section; no limitations paragraph; no discussion; no conclusion or future-work section. The 3.1 "Overall," paragraph and the 3.2 caption text close each part with a verdict instead.

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure and what it shows with the predictor or metric first: "Average wireless capacity is the predictor for the weather map in Figure 2." [P16]
  2. Define the axes in the next sentence: "The x axis is the predictor and the y axis is the probability." [P16]
  3. Explain the extra strip: "The thin, horizontal illustration at the top of each figure shows a histogram of the data samples." [P16]
  4. Give the reading, then the numeric threshold, then a contrast sentence: "The lack of significant vertical overlap in the map suggests ..." followed by "Unlike average wireless capacity, ..." [P16]
  - Second example, Figure 6: "Figure 6 depicts the playable frame rates for adjusted repair and no repair for a video with modest visual motion." [P21]. The reader is then told the x and y axes in the next sentence and the verdict is given last.
- Every distinct format used for statistics and numbers (each quoted once):
  - Range with numerals and unit spaced: "In the sampling range from 0 to 54 Mbps" [P16]
  - Threshold with a unit: "an average wireless capacity greater than 5 Mbps" [P16]
  - Percent without a space: "under 2% or over 16%" [P16]
  - Confidence interval: "shown with a 95% confidence interval" [P20]
  - Scale endpoints in quotes with numbers: "from “Much worse” (1) to “Same” (5)" [P20]
  - Count with numeral: "over 70 users" [P19]
  - One decimal in a position value: "around 0.75 in Figure 4" [caption text]
  - No descriptives (no M, SD), no tests, no p values, no effect sizes.
- Tense, person and hedging in results: present tense for the results ("suggests", "forecasts", "is", "provides"), past for the built systems ("was developed", "was used"). "We" is absent from the results sections; the study is the subject ("The research resources supported experiments ..."). Hedges are light and local: "suggests", "likely", "generally", "almost", "to some extent" (about 4 per 1k). Before a number the text sets up the scale ("In the sampling range from ..."). After a number it states the decision ("... forecasts a high likelihood of good video performance").
- Number load:
  - Where values live: mostly in prose (the figure is described in one or two sentences). Figures carry the full data; the text gives thresholds and verdicts. No tables in this report.
  - Typical results sentence carries about 1-2 numbers; Figure reading sentences carry 0-2.
  - Most number-dense prose sentence (quoted fragment, 17 words, 4 numbers in the full sentence): "In the sampling range from 0 to 54 Mbps, an average wireless capacity greater than 5 Mbps" [P16].

## C. Characteristic words
1. Overall, (sentence opener for summary verdict) — "Overall, after examining six different predictors across network layers" [P17]
2. Practically, (plain intro of a classification) — "Practically, all games fall into one of three categories" [P18]
3. Visually, (verdict on a figure) — "Visually, the relationship between RD and user score is almost linear." [P20]
4. Unlike (contrast opener) — "Unlike average wireless capacity, the IP packet loss rate is not effective" [P16]
5. Only when (threshold opener) — "Only when the loss rate is under 2% or over 16% is a single forecast likely." [P16]
6. suggests (data verb, hedged) — "The lack of significant vertical overlap in the map suggests ..." [P16]
7. effective (predictor adjective) — "an effective predictor of frame rate" [P16]
8. forecasts (data verb, for ranges) — "an average wireless capacity greater than 5 Mbps forecasts a high likelihood" [P16]
9. likely (hedge) — "a single forecast likely" [P16]
10. generally (hedge on claims) — "but generally game performance above this threshold is acceptable" [caption text]
11. typical (qualifier) — "a visual indicator of typical player tolerances" [caption text]
12. innovative (self-description) — "three innovative projects" [P1]
13. comprehensive (intensifier for study) — "a comprehensive user study" [P19]
14. novel (credit for new metric) — "a novel video quality metric" [P19]
15. crucial (importance) — "is the crucial first step" [P2]
16. In addition, (transition) — "In addition, classifications of real-time applications" [P2]
17. Most importantly, (transition) — "Most importantly, PC routers running NIST Net1" [P12]
18. Using this new measure (participial opener) — "Using this new measure of quality, an adaptive repair system" [P21]
19. Both ... (balanced pair) — "Both streaming media and computer games benefit from large, clear displays" [P10]
20. Only when / while (contrast) — "While advances in video technology or enabling streaming" [P10]

## D. Against the reference profiles
- Short sentences (share) | matches advisor | about 5 of 60 sentences under 12 words (about 8%, rough)
- One-sentence paragraphs | matches student | about 4 of 21 paragraphs are one sentence (P3-P6, mostly list lead-ins; about 19%, rough)
- "we" per 1k words | matches advisor | about 4 per 1k ("We have used", "we established", "we have developed", "we can systematically control")
- "our" per 1k words | matches neither | no "our" found on close reading
- Past-tense verb share | matches advisor | results and captions are present; past only for "was developed", "was used", "supported"
- Present-tense verb share | matches advisor | "suggests", "is", "provides", "forecasts", "shows" dominate the figure text
- Own earlier work | matches advisor | "The research resources supported user studies on the effects of system performance for network games [1, 2]." [P18]; "This project studied the effect of network latency" [P5]
- Hedges per 1k | matches neither | about 4 per 1k (below both profiles: 9.6 student, 12.0 advisor)
- "since" per 1k | matches student | zero "since" found
- "while" per 1k | matches neither | 2 uses in about 1.5k words (about 1.3 per 1k, between the two profiles)
- Transition-initial sentences | matches neither | about 13 of 60 sentences open with a transition ("However", "In addition", "Overall", "Visually", "Most importantly"), above both profiles
- Oxford comma share | matches neither | about half of series show the comma: "streaming media servers, Web servers, and network game servers" [P9] vs "file transfer, Usenet news and email" [P2]
- Spaced units per 1k | matches advisor | about 2 per 1k: "5 Mbps", "18 Mbps", "54 Mbps" [P16]
- "ms" / "milliseconds" | matches neither | none; the latency results are given with no unit at all
- Decimals per 1k | matches neither | about 1 per 1k ("0.75" in a caption text)
- Headline N | matches neither | numerals: "over 70 users" [P19]
- Person noun | matches advisor | "users" for the studies ("over 70 users", "all users") and "player" only for game classes ("player tolerances") [P18-P19]
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | fragments with no final period: "Frame Rate Prediction by Average Wireless Capacity", "User Score versus Distorted Playable Frame Rate"
- Definition before use | matches advisor | "distorted playable frame rate (RD)" defined in its own sentence before the Figure 5 paragraph [P19]
- Method sentence about the design | matches student | "we established dedicated high-end equipment" [P8]

## E. If a writer with the student's habits imitated this paper
1. Would write "we" for the past project work. This paper writes project summaries in the third person: "This project studied the effect of network latency ..." [P5]. Own earlier work is "The research resources supported ..." [P18].
2. Would spell out the headline N. This paper writes "over 70 users" [P19], not "Seventy users".
3. Would spread spaced units through the results. The paper gives a few unit values in ranges ("0 to 54 Mbps") and then drops units. It has no ms or milliseconds at all [P16].
4. Would add decimals to the data (student rate of 5.9 per 1k). The paper uses integers ("2%", "16%", "70 users") and one decimal in a caption ("0.75") [P16, caption].
5. Would call the user-study people "players" throughout. This paper says "users" for the study ("all users", "over 70 users") and saves "player" for the game classes [P19, P18].
6. Would end figure captions with full sentences and periods. This paper uses 2-8 word noun-phrase fragments with no final period for Figures 2, 4, 5 and 6; only the Figure 1 caption is a full sentence [caption list].
7. Would use the Oxford comma in every series. The paper is mixed: "loss rate, round-trip time, and video content" [P21] but "file transfer, Usenet news and email" [P2].
8. Would hedge the verdicts ("might", "may"). This paper hedges the pattern ("suggests", "likely", "generally") but states the decision flatly: "adjusted repair provides better video quality over the range of network loss rates" [P21].

## F. Register and word choice
- Academic vocabulary (15 formal, non-topic items with a plainer alternative):
  1. attempts to bridge (plain: tries to close) — "This research attempts to bridge this gap in understanding" [P1]
  2. crucial first step (plain: key step) — "is the crucial first step in designing" [P2]
  3. construct an environment (plain: build) — "to construct an environment, usable by all three projects" [P7]
  4. emphasize the importance (plain: stress) — "to emphasize the importance of predicting streaming video quality" [P15]
  5. stressing the network (plain: loading) — "to better allow multi-user tests, stressing the network" [P9]
  6. degradation in server processing (plain: slowdown) — "without having degradation in server processing" [P9]
  7. perceptual quality (plain: perceived quality) — "the perceptual quality expressed by the users’ scores" [caption text]
  8. comprehensive user study (plain: full study) — "a comprehensive user study" [P19]
  9. provides an estimate (plain: gives) — "provides an estimate of streaming video quality" [P19]
  10. dynamically adjusts (plain: changes) — "dynamically adjusts the amount of repair data" [P21]
  11. systematically control (plain: control carefully) — "we can systematically control key system parameters" [P7]
  12. effective predictor (plain: good predictor) — "is an effective predictor of frame rate" [P16]
  13. quantify the effects (plain: measure) — "provides a way to quantify the effects of latency" [P18]
  14. typical player tolerances (plain: usual limits) — "a visual indicator of typical player tolerances" [caption text]
  15. emulate network conditions (plain: imitate) — "to emulate network conditions over a WAN" [P12]
- Nominal style (8 noun-heavy phrases built on nominalizations, verbatim):
  1. "how network and system improvements benefit the networked application user" [P1]
  2. "both system and application level performance measurements" [P7]
  3. "a classification based on the player perspective" [P18]
  4. "supported development of a novel video quality metric" [P19]
  5. "considering temporal and quality degradations" [P19]
  6. "the Quality of Service requirements of these applications" [P2]
  7. "classifications of real-time applications according to their latency tolerance" [P2]
  8. "the research accomplishments" [P14] (verbatim phrase: "research accomplishments can be found")
- Plain spots (3):
  1. "Practically, all games fall into one of three categories" [P18]
  2. "Visually, the relationship between RD and user score is almost linear." [P20]
  3. "Both streaming media and computer games benefit from large, clear displays and effective sound systems." [P10]
- Verbs:
  - (a) What the study or authors do, most used: developed, established, used, supported, studied, incorporated, conduct, construct, provide, acquired.
  - Typical quotes:
    1. "we have developed an application performance studies laboratory" [P1]
    2. "The research resources supported user studies on the effects of system performance for network games" [P18]
    3. "This project studied the effect of network latency, frame rate, and frame resolution" [P5]
    4. "we established dedicated high-end equipment" [P8]
  - (b) What the data show, most used: show, suggest, provide, forecast, correlate, depict, indicate.
  - Typical quotes:
    1. "the results show that the wireless received signal strength indicator and average wireless link capacity are the most accurate indicators" [P17]
    2. "The lack of significant vertical overlap in the map suggests average wireless capacity" [P16]
    3. "an average wireless capacity greater than 5 Mbps forecasts a high likelihood of good video performance" [P16]
    4. "Figure 5 correlates distorted playable frame rate (RD) and the perceptual quality expressed by the users’ scores." [caption text]
- One-sentence fingerprint (5 sentences, each 25 words or fewer, verbatim):
  1. "Each server is equipped with multiprocessors to better allow multi-user tests, stressing the network without having degradation in server processing." [P9] (20 words)
  2. "The differences in console interfaces and end-host operating systems demands the study of console games in addition to PC games." [P11] (20 words)
  3. "The lack of significant vertical overlap in the map suggests average wireless capacity is an effective predictor of frame rate." [P16] (20 words)
  4. "Only when the loss rate is under 2% or over 16% is a single forecast likely." [P16] (16 words)
  5. "Visually, the relationship between RD and user score is almost linear." [P20] (11 words)

## Notes on the file
- Figure captions in the source are extracted as a list, and some of those entries are full prose paragraphs (Figure 4 and Figure 5 text). Those are cited as "caption text" and treated as body prose of 3.2 and 3.3.
- The source contains typos ("This project is a started bridging", "with of over 70 users", "NIST Net1", "The differences ... demands"). They are quoted as they appear.
- Sample size is small: about 21 paragraphs and about 1,500 words. Treat all rates as rough.
