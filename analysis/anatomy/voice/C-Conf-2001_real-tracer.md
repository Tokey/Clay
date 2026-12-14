# Voice: An Empirical Study of RealVideo Performance Across the Internet (C-Conf-2001_real-tracer)
claypool_lab | 2001 | Proceedings of the ACM SIGCOMM Internet Measurement Workshop (IMW)
Scope: read in full, [P1] to [P83]. Counts are rough, from reading. Headings are numbered inconsistently in the source (Conclusion labeled VII, Future Work VIII). Section II is tagged related_work but is background.

## A. Section by section

### Abstract
- Moves: hook (computing power and bandwidth fueled streaming) [P1]; gap ("still largely unkown", source typo) [P1]; scope ("This paper presents analysis from a wide-scale empirical study") [P1]; finding 1 and finding 2 with numbers [P1].
- Shapes: one paragraph, 5 sentences, about 180 words, about 30 words each. Openers: "The tremendous increase in", "While there have been", "We find typical", "Overall video performance is". Active, present for findings; numbers only in findings.
- Templates: "{Trend} has fueled the growth of {technology} over the {network}." | "While there have been {N} studies of {topic}, the {aspect} is still largely unknown." | "We find typical {objects} to have {quality}, achieving {metric} of {value}."
- Quotes: [P1] "We find typical RealVideos to have high quality, achieving an average frame rate of 10 frames per second" (19 words). [P1] "Overall video performance is most influenced by the bandwidth of the end-user connection to the Internet" (16 words).

### Introduction
- Moves: context, more users with high bandwidth [P2]; prior work and gap [P3]; why video differs from typical traffic [P4]; authors' prior work and what it lacked [P5]; approach [P6]; contributions then three short findings [P7]; roadmap as one semicolon-joined sentence [P8].
- Shapes: 8 paragraphs, 28 sentences; P4 about 200 words. Mostly active. Present for claims, present perfect for prior work, past for the authors' earlier study ("we measured"). Transition openers ("However", "Thus", "Furthermore") are common.
- Templates: "Over the years, there have been a number of studies measuring {X}, as well as {Y}." | "Unlike typical {A}, {B} is {property}, but can tolerate {limit}." | "This study measures {system} performance across the Internet by {method}."
- Quotes: [P3] "Over the years, there have been a number of studies measuring the performance of Internet backbones and end-hosts" (18 words). [P4] "Unlike typical Internet traffic, streaming video is sensitive to delay and jitter, but can tolerate some data loss." (18 words). [P6] "This study measures RealVideo performance across the Internet by playing video clips" (13 words).

### Related work (II, background; tagged related_work)
- Moves: market share with sourced numbers [P9]; pipeline, encode then stream on request [P10]; protocols and connections [P11-P12]; transport and buffering [P13-P15]; SureStream and a worked bitrate example [P16-P18].
- Shapes: market sentences are number-heavy and past ("used", "up", "down"); technical sentences are present ("RealServer uses"). Citations come before the period.
- Templates: "{Product} provides the most popular {class}, called {name}, on the {scope}." | "If {condition}, {component} {action} to {effect}."
- Quotes: [P12] "RealServer uses two network connections to communicate with RealPlayer clients" (11 words). [P11] "However, we did not observe any HTTP connections for any of the users in our study." (17 words).

### Methodology (III, APPROACH)
- Moves: design roadmap as four parallel bullets [P19-P23]; tool build [P24-P25]; setup questions and recorded statistics [P26-P28]; rating scale and rationale, with cites [P29]; data path and video selection [P30-P32]; beta test and recruitment [P33-P36].
- Shapes: bullets open with imperatives ("Build", "Select", "Solicit", "Analyze"). Design sentences use "we" and past tense; tool behavior is present. Parentheses carry section pointers ("(see Section 3.A)").
- Templates: "We {designed and implemented} {tool}, called {name}, using {core}." | "We {did} {pilot} testing with {few} {people} for about {duration}."
- Quotes: [P24] "We designed and implemented such a player, called RealTracer, using the RealPlayer core video playout engine" (16 words). [P33] "we did beta testing with a few colleagues for about two weeks to try and catch and fix bugs" (18 words).

### Results (IV, RESULTS)
- Moves: headline counts [P37]; exclusions and clips per user, with median [P37]; country count [P38]; load-balancing caveat, not tested [P38]; unavailability, then a deferred question [P39].
- Shapes: about 35 sentences. Past for what happened to users ("were behind firewalls"), present for what figures show. "We" is rare. Openers: "A total of", "Figure 4 depicts", "Still, from Figure 4".
- Templates: "A total of {N} {users} {participated} in the study, {verb} a total of {N} {units}." | "On average about {X}% of the time a {unit} was {state}." | "Since the data we gathered does not allow us to determine {why}, we leave that as future work."
- Quotes: [P37] "A total of 63 users participated in the study, playing a total of 2855 clips and watching and rating a total of 388 clips." (24 words). [P39] "On average about 10% of the time a video clip was unavailable." (13 words).

### Analysis (V, ANALYSIS)
- Moves: frame-rate cut points as bullets [P40-P46]; jitter definition citing prior work [P47]; jitter categories, each justified [P48-P50]; caveat that frame rate varies by scene [P51]; frame rate by network, server region, user region, transport [P52-P56]; same breakdowns for jitter [P57-P62]; perceptual quality, "two-fold" purpose, sample caveat, "normalization" explanation [P63-P66].
- Shapes: subsections open "We first analyze" or "We next examine" and close with an interpretation. Present tense throughout. Hedges are frequent.
- Templates: "Figure {n} depicts a CDF of {measure} for {groups}." | "This suggests that {interpretation}; this result is consistent with our previous measurements of {X}." | "{Measure} alone is not always sufficient to determine {outcome}."
- Quotes: [P52] "The median frame rate is 10 fps, above the range of really choppy video but well short of very fluid video." (21 words). [P53] "This suggests that video performance bottlenecks are increasingly less likely to be from the end-user connection." (17 words). [P47] "In previous work [CT99], we found that variance, or jitter, in frame playout intervals can degrade perceived quality nearly as much as does frame loss." (24 words).

### Discussion (VI)
- Moves: variables sliced and not analyzed [P67]; reproducibility claim [P67]; hedged framing, "may be viewed as a first step" [P67]; implications for practitioners and simulator users [P68].
- Shapes: 2 paragraphs, about 10 sentences. Modals ("should", "may", "would"). Passive for method, active for implications.
- Quotes: [P67] "It is intended that the methodology used in this work be described in sufficient detail to allow the experiments to be reproduced." (22 words). [P68] "Despite this, the results presented here should be useful to network practitioners that want insight" (16 words).

### Limitations
- Absent as a heading. Caveats sit in Analysis and Discussion.
- Templates: "We note that we have only a small number ({n}) of {samples}." | "...should be viewed as preliminary only."
- Quotes: [P64] "We note that we have only a small number (388) of samples" (12 words). [P64] "Thus, the brief results we present in this section should be viewed as preliminary only." (15 words).

### Related work (VII)
- Moves: one paragraph per cited paper with the citation tag as subject, a past-tense summary ("They found"), then an "Instead of ..., we ..." contrast [P69-P72].
- Shapes: cited work present ("presents", "details", "describes"). Contrast sentences run about 35 words.
- Quotes: [P72] "Instead of clients from one ISP, we provide analysis from users across multiple ISPs" (16 words). [P70] "We conduct experiments similar in that we use geographically distributed clients and servers" (13 words).

### Conclusion (labeled VII)
- Moves: broad context and restated gap [P73]; contribution [P74]; method with rounded totals ("about 60 users", "about 400") [P74]; findings and one implication [P75]; geographic summary [P76].
- Shapes: present for claims, past for the study. Totals rounded from Results (63 becomes "about 60").
- Quotes: [P74] "In this work, we present an empirical study of RealVideo, one of the most popular commercial video technologies, across the Internet." (21 words). [P75] "This suggests that increasing broadband connections for home users are pushing the bottlenecks for video performance closer to the server." (20 words).

### Future work (VIII)
- Moves: coverage gap [P77]; next step, with a reason the method is limited [P77]; unexplored relationship and a current project [P78]; time-of-day proposal [P79]; competitor tool proposal [P80]; scope limit [P81].
- Shapes: sentence openers "Future work could", "Future work might include", "Future work would include". Modals carry the hedge.
- Quotes: [P77] "Future work could be to continue our current work and seek to broaden the data set of both users and servers." (21 words). [P79] "Future work might include a more detailed study of time of day effects and video performance." (16 words).

### Notes and acknowledgements (P82-P83)
- Release commitment, then thanks to testers and reviewers. [P83] "Without them this work would not have been possible." (10 words)

## B. Results reporting
- Figure read, step by step: (1) name the figure and plot type at sentence start, "Figure 10 shows a CDF of the frame rate at the receiver" [P52]; (2) state the headline, "The median frame rate is 10 fps" [P52]; (3) check a threshold with a percentage, "Approximately 25% of all videos played are under the minimum acceptable 3 fps" [P52]; (4) compare groups, "Over half of all videos streamed over modems play out at less than 3 fps" [P53]; (5) interpret with "This suggests that" [P53]; (6) cross-check with a parenthetical, "(Figure 11)" [P66].
- Each statistics format, once: sign percentage with repeat "the same number (25%)" [P52]; fraction in words "Over 1/2 of RealVideo flows" [P56]; paired "(15% vs. 20%, respectively)" [P58]; rounded count "about 60 users" [P74]; spaced unit "10 fps" [P52]; half in prose "only about half as good" [P66]; dash range "about 10%-20%" [P129]; unspaced count "2855 clips" [P37].
- Tense, person, hedging: results are present; data collection is past; "we" is rare. Hedges: "about", "approximately", "nearly", "may", "suggests", "appears". Before a number: a threshold or comparison. After: "This suggests that" or "consistent with our previous measurements".
- Number load: values in prose and 23 CDF figures, no tables. A typical results sentence carries 2 to 3 numbers; about 3 to 4 numerals per 100 words. Densest sentence (background, not results): "In January 2001, 25.9 million U.S. Internet users at home used a RealNetworks player, up 47.6 percent from January 2000;" [P9] (5 numbers in 20 words).

## C. Characteristic words
depicts [P55]; approximately [P52]; thus [P4]; however [P3]; furthermore [P4]; similarly [P60]; still [P37]; indeed [P56]; nearly [P47]; somewhat [P15]; about (count hedge) [P37]; "we note that" [P64]; "it appeared that" [P38]; "a surprising" [P39]; "in our experience" [P50]; clearly [P53]; "only a very small fraction" [P52]; "just over" [P57]; perceptible [P57]; overall (opener) [P58]. Examples: "Similarly, we examined observed jitter" [P60]; "Still, from Figure 4 it can be seen that" [P37]; "indeed suggesting unresponsive traffic" [P56]; "Overall, DSL/Cable modems have better jitter distributions" [P58].

## D. Against the reference profiles
- Mean sentence length | matches neither | long sentences, about 25 to 30 words in the body (rough)
- Short sentences (share) | matches advisor | roughly 8 to 10%, mostly bullets, "Below 3 fps, a video essentially becomes a series of still pictures." [P45]
- Paragraph | matches neither | body paragraphs often 100 to 200 words (P4, P37, P52, P57)
- "we" per 1k words | matches neither | about 5 to 6 per 1k (rough), above both
- "our" per 1k words | matches advisor | about 3 per 1k (rough), "In analyzing our data" [P7]
- Past-tense verb share | matches advisor | past limited to data collection and "They found" [P69]
- Present-tense verb share | matches advisor | "Figure 10 shows", "The median frame rate is 10 fps" [P52]
- Related work tense | matches advisor | "[MH00] presents the results of a brief study" [P69]
- Own earlier work | matches neither | first person with cite, "In previous work [CT99], we found that" [P47]
- Hedges per 1k | matches neither | about 5 per 1k (rough), below both
- Subordinator-initial sentences | matches advisor | about 5 to 7% (rough)
- Transition-initial sentences | matches neither | about 8 to 9% (rough), above both
- "since" per 1k | matches student | 2 uses, "Since the data we gathered does not allow us" [P39]
- "while" per 1k | matches advisor | about 1.3 per 1k (rough), low for both
- Citation rate per 1k | matches advisor | about 7 per 1k (rough)
- Oxford comma share | matches neither | few series take a final comma, "frame rate, jitter and user ratings" [P74]
- Spaced units ("25 ms") per 1k | matches student | "10 fps", "50 ms", "20 Kbps" spaced, about 10 per 1k
- "ms" / "milliseconds" per 1k | matches advisor | "ms" about 1 to 1.5 per 1k, "milliseconds" never
- Decimals per 1k | matches advisor | about 3 per 1k, mostly background [P9]
- Headline N | matches neither | "A total of 63 users participated" (numeral)
- Person noun | matches advisor | "users" throughout, "participants" once
- Descriptives | matches neither | medians and percentages only, no M or SD
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | "Figure 17. CDF of Overall Jitter", noun phrase, no final period
- Definition before use | matches student | inline, "Figure 13 depicts a CDF of the frame rate for the servers used in our study" [P54]
- Conclusion future work | matches student | "Future work could be to continue our current work" [P77]
- Roadmap | matches student and advisor (identical row) | "The rest of this paper is organized as follows" [P8]
- Method sentence about the design | matches student | "We designed and implemented such a player" [P24]

## E. If a writer with the student's habits imitated this paper
1. Past tense for results: they would write "was 10 fps"; this paper writes "is" [P52] and keeps past for data collection.
2. Past tense for related work: they would write "They found" throughout; this paper writes "[MH00] presents" and "[KW00] details" [P69-P70].
3. M and SD or effect sizes: they would add "(M = 21.6, SD = 5.5)" and dz; this paper reports medians and CDF readings, no tests [P64].
4. "Participants" and spelled-out headline numbers: this paper writes "A total of 63 users participated" and "users" throughout.
5. Oxford commas on every list: this paper usually omits them, "3, 15 and 25 frames per second" [P46].
6. Full-sentence captions with final periods: this paper writes "Figure 17. CDF of Overall Jitter".
7. Overusing "our" at about 5 per 1k: this paper runs about 3 per 1k and uses "this study" and "the study" as actors.
8. Short 70-word paragraphs: this paper's Results and Analysis paragraphs run 100 to 200 words, with claim, figure, number, interpretation and hedge in one block [P52-P53].

## F. Register and word choice
- Academic vocabulary (formal, then plainer): ameliorate "or ameliorate its effects" [P4] ("reduce"); solicit "We solicited friends, family and colleagues" [P34] ("asked"); depicts "Figure 4 depicts a Cumulative Density Function" [P37] ("shows"); furthermore "Furthermore, while the performance of the Web" [P4] ("also"); hence "hence we chose a larger scale" [P29] ("so"); indeed "indeed suggesting unresponsive traffic" [P56] ("which suggests"); approximately "Approximately 25% of all videos" [P52] ("about"); ineffective "by themselves ineffective measures" [P4] ("weak"); characterizing "for characterizing streaming video performance" [P3] ("describing"); emanating "the traffic emanating from one popular" [P69] ("coming from"); volatile "the volatile nature of Internet" [P67] ("changing"); perceptual "perceptual quality" [P63] ("perceived"); preliminary "should be viewed as preliminary only" [P64] ("early"); two-fold "Our purpose in this analysis is two-fold." [P63] ("two-part"); pitfalls "avoids some of the pitfalls" [P29] ("problems").
- Nominal style (verbatim): "wide-scale empirical measurement of video performance across the Internet" [P3]; "enabling development of new tools and applications" [P25]; "more user-centric methods of performance evaluation" [P69]; "user perception of video is based on many factors" [P64]; "rather of general RealVideo clip availability" [P39]; "detection for synchronization between audio and video" [P48]; "a “normalization” of ratings" [P65]; "the end-host network configuration has one of the biggest impacts" [P66].
- Plain spots: "A surprising number of video clips in our playlist could not be accessed for short periods of time." [P39]; "we believe we nearly reached the limit of the number people willing to help" [P77]; "Without them this work would not have been possible." [P83].
- Verbs, (a) what the authors do, most used: measure, develop, solicit, select, classify, examine, analyze, record, present, leave. Four typical: "This study measures RealVideo performance across the Internet" [P6]; "We developed a customized video player called RealTracer" [P6]; "we classify videos having jitter of 50 ms or less as smooth" [P48]; "we leave that as future work" [P39].
- Verbs, (b) what the data show, most used: show, depict, suggest, indicate, achieve, play out. Four typical: "Figure 10 shows a CDF of the frame rate at the receiver" [P52]; "Figure 13 depicts" (about 15 uses); "This suggests that video performance bottlenecks are increasingly less likely to be from the end-user connection" [P53]; "The results indicate that the CDF for framerate without the Massachusetts users" [Figure 8 note].
- One-sentence fingerprint: (1) "Overall video performance is most influenced by the bandwidth of the end-user connection to the Internet" [P1]; (2) "Thus, the arrival time of the last byte and even the total bandwidth are by themselves ineffective measures of video performance." [P4]; (3) "This suggests that video performance bottlenecks are increasingly less likely to be from the end-user connection." [P53]; (4) "The end-host network has a large impact on perceptual quality." [P66]; (5) "Thus, results in this work may be viewed as a first step in a larger body of needed measurements on Internet video performance." [P67]
