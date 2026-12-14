# Voice: Silhouette - Identifying YouTube Video Flows from Encrypted Traffic (C-Conf-2018_yt-crawler)
claypool_lab | 2018 | NOSSDAV 2018 (ACM Workshop on Network and Operating Systems Support for Digital Audio and Video)
## A. Section by section
### Abstract
- Moves in order: context: video traffic dominates mobile networks; problem: encryption defeats DPI; presentation: "this paper presents Silhouette"; mechanism: flow statistics only; evidence: preliminary YouTube results.
- Sentence shapes: "Video streaming traffic often dominates" / "Unfortunately, the increasing use of" / "As an alternative, this paper" / "Silhouette uses only flow statistics" / "Preliminary results with pre-classified". Present tense, active, system as actor. About 5 sentences, long (25-35 words), parentheses for e.g./i.e.
- Templates: {Phenomenon} often dominates {setting}, forcing {actors} to {act}. | Unfortunately, {trend} makes it difficult to {task}. | As an alternative, this paper presents {System} - {adjectives} {method}. | Preliminary results with {data} show the promise of {approach}.
- Quotes: "yielding high identification accuracy over a range of video content and encoding qualities" [P1]; "payload-agnostic, effective for identifying video flow even when encrypted" [P1]
### Introduction
- Moves in order: statistic hook; industry response with example; "But if" need; DPI drawbacks as labelled run-ins; contribution paragraph; headline result; roadmap.
- Sentence shapes: "Video traffic is the king" / "As a response to the" / "But if such video" / "Currently, in an attempt" / "This paper presents Silhouette" / "Evaluation of Silhouette with". Present tense, mostly active; "ISPs" and "DPI engines" act; one "we" absent from the intro.
- Templates: {Topic} is the king of the hill [n], accounting for around {x}% of {measure}. | But if {potential} is to be realized, {actors} need {requirement}. | {Label}. {Cause} renders {method} ineffective. | This paper presents {System}, a {method} that uses only {inputs}.
- Quotes: "Blindly pacing or throttling flows that may or may not be video can impair application performance in general." [P4]; "Thus, unless video end points are unencrypted or are terminated at ISP proxies, payload-based identification alone will fail." [P6]
### Related work
- Moves in order: overview and dismissal of ML and DPI families; QoE inference work with critique; closest work (Netflix fingerprinting) with three-part critique; treatment-based work with hedged limit.
- Sentence shapes: "Identifying video flows amid" / "Other research has focused" / "For example, Dimopoulos et al." / "Reed et al. [16] identify" / "However, their approach requires" / "Lastly, ISPs typically do not". Present tense for cited work ("identify", "infer"), present perfect for fields; cited author is the actor.
- Templates: {Author} et al. [n] {verb} {what}. However, their {part} requires {cost}. | Thus, although {credit}, they do not address {our problem}. | Other work has proposed {topic} [refs], where {desc}.
- Quotes: "Thus, although they infer the QoE of previously-identified encrypted video sessions, they do not address the problem" [P12]; "making it ineffective for systems such as YouTubewhere around 400 hours" [P13]
### Methodology or system (Sections 3 and 4)
- Moves in order: background on YouTube delivery; inference about traffic; bridging sentence; proposal "Inspired by our observations"; ADU definition via observer narrative; feature list with formulas; thresholds with justification; decision rules in numbered conditions; "maybe" category; worked example.
- Sentence shapes: "YouTube video streaming supports two" / "For streaming with progressive" / "A key aspect of Silhouette" / "Silhouette uses Lreq as" / "Only if the flow meets" / "If a flow fails to". Present tense, active with "Silhouette" as subject; "observer" narrative; numbered conditions inside sentences.
- Templates: {System} uses {symbol} as a threshold for {purpose}. | The {symbol} default threshold is {value}, tuned from {observation}. | A flow is marked as {class} if any of the following {n} conditions is met: 1) ...
- Quotes: "Silhouette uses video segment size and inter-request time as major video classification features." [P26]; "The Tv default threshold is 100 KB, approximately 2 seconds of 240p video encoded at 400 kb/s." [P32]
### Results or analysis (Section 5)
- Moves in order: plan sentence with numbered steps; ground-truth collection and testbed; stimuli and factors; SNI baseline with CDFs; Silhouette accuracy (mostly in caption-blocks and table text); one-sentence "In summary".
- Sentence shapes: "Building upon the single-session" / "In order to assess" / "Before streaming, we setup" / "To cover a range of" / "Although our scripts initiated" / "Based on the flow volume". Method in present tense ("we stream", "we clear"), collection in past ("we gathered"), reading in present.
- Templates: Building upon {example}, we conduct a {scale} evaluation of {System} by: 1) ..., 2) ..., and 3) .... | Although {A}, {B}. | In summary, {X} alone are ineffective for {task}.
- Quotes: "Although our scripts initiated only 660 streaming sessions, they spawned over 15,000 flows." [P54]; "Silhouette has a zero false positive rate." [P59]
### Discussion
- absent (interpretation is folded into 5.2 and the caption-block reading of Figure 3).
### Limitations
- absent. Scope hedges appear in the abstract ("Preliminary results") and conclusion ("should be effective regardless of provider").
### Conclusion and future work
- Moves in order: importance claim; method restatement with four virtues; evidence summary; generalization hedge; future work in two sentences.
- Sentence shapes: "Accurate, real-time classification of" / "This paper presents Silhouette" / "Since Silhouette does not require" / "Moreover, because Silhouette does" / "Evaluation with a" / "While Silhouette should be". Present tense, "this paper" and the system as actors.
- Templates: This paper presents {System}, a {kind} suitable for {target}. | Since {System} does not require {X}, it is effective even for {Y}. | {Future work} includes {A}. Future work also includes {B}.
- Quotes: "future work includes evaluation over more content providers." [P63]; "making it suitable for ISP middle-boxes that need to classify and then treat video flows." [P61]
## B. Results reporting
- Figure introduction, step by step: (1) "Figure N shows {chart} for {data}"; (2) name the groups; (3) panel guide ("The left graph is ... the right graph is ..."); (4) axis note; (5) reading with the panel label in parentheses; (6) a feature judgement. Examples: "Figure 2 shows a cumulative distribution function (CDF) for flow level statistics grouped into two categories" [P56]; "Based on the flow volume (Figure 2(a)), not all flows with an SNI of r*—sn*.googlevide.com carry video content" [P57].
- Statistic and number formats, one each: percentage "yields an accuracy of 88%" [P9]; decimal percent "The overall accuracy for Silhouette is 87.9%" [caption block]; count ratio "39 out of the 66 videos are marked as maybe" [caption block]; rate "zero false positive rate" [P59]; threshold "Rv = 300 kb/s" [caption block]; size threshold "flows with a payload less than 1 MB" [P57]; multiplier "increase 11x by 2020" [P2]; count "over 15,000 flows" [P54]. No SD, CI or p-values.
- Tense, person, hedging: present tense for readings ("shows", "is lowest"), "we" only for actions; hedges are "likely", "unlikely", "should", "may". Before a number: a framing "Although/Based on"; after: a consequence ("This shows that ...", "Thus ...").
- Number load: values live in prose, tables and Figure 3 caption-block text; a typical results sentence carries 1-3 numbers. Most number-dense prose sentence: "Evaluation of Silhouette with 660 video traces – 66 video clips with five different resolutions (240p, 360p, 480p, 720p and 1080p) and two different protocols(TCP and QUIC) – yields an accuracy of 88%" [P9] (that quote is over the limit; shortened: "yields an accuracy of 88%, with most of the unidentified videos those with low encoding rates" [P9]).
## C. Characteristic words
- "Unfortunately," - "Unfortunately, the increasing use of end-to-end encryption" [P1]
- "However," - "However, DPIbased" style critique openers, e.g. "However, their approach requires" [P13]
- "Thus," - "Thus, unless video end points are unencrypted" [P6]
- "Moreover," - "Moreover, because Silhouette does not classify" [P61]
- "Therefore," - "Therefore, for HTTP YouTube streaming" [P20]
- "Lastly," - "Lastly, ISPs typically do not need" [P13]
- "Also," - "Also, since their approach uses TCP sequence numbers" [P13]
- "Usually," - "Usually, some file transfers fall into the maybe category" [P46]
- "Currently," - "Currently, in an attempt to identify video flows" [P4]
- "For example," - "For example, T-Mobile's BingeOn plan" [P3]
- "As an alternative," - abstract [P1]
- "While ..., ..." concessive - "While Bhat et al. [2] find QUIC" [P16]
- "Although ..., ..." - "Although layers under the application may impact" [P16]
- "Since / because" - "Since Silhouette does not require" [P61]
- "i.e." - "(i.e., a video segment)" [P25]
- "e.g." - "(e.g., pure TCP ACKs)" [P25]
- "likely / unlikely" - "are likely video retrieval requests" [P23]
- "ineffective" - "Ineffective with encryption." [P6]
- "suitable for" - "suitable for ISP middle-boxes" [P1]
- "only" - "uses only flow statistics" [P1]
## D. Against the reference profiles
- Related work tense | matches advisor | "Reed et al. [16] identify specific Netflix videos" present tense [P13]
- Own earlier work | matches advisor | "Our previous measurement study showed" [P56] (first person possessive, past)
- "since" per 1k | matches advisor | "Since Silhouette does not require" [P61]; "since" used about 5 times in about 3k words
- Transition-initial sentences | matches advisor | "Thus," "Moreover," "Therefore," "Lastly," "Also," about 8 of 60 paragraphs
- Subordinator-initial sentences | matches advisor | "While Bhat et al. [2] find", "Although our scripts", "If a flow fails" (rough 6-8)
- Roadmap | matches advisor | one semicolon-joined sentence [P10]
- Caption style | matches advisor | "Silhouette Accuracy", "Video Detection Results", no final period
- Definition before use | matches advisor | "(i.e., a video segment)" in-line, defined in the same sentence [P25]
- Person noun | matches advisor | "users" and "customers" rare; "ISPs" as actor
- Conclusion future work | matches advisor | "Future work also includes ..." [P63]
- Oxford comma share | matches student | "(240p, 360p, 480p, 720p and 1080p)" omits it; list "(240p, 360p, and 480p)" [P17] includes it; mixed
- "ms" vs "milliseconds" | no evidence (no ms used)
- Method sentence about the design | matches advisor | "we propose Silhouette, a real-time heuristic method" [P24]
- Effect sizes | matches advisor | none
- Headline N | matches neither | "660 video traces" in numerals, no spelled-out N
## E. If a writer with the student's habits imitated this paper
1. They would spell out a participant-style N ("Thirty-one participants"); this paper uses numerals for the trace set ("660 video traces").
2. They would use past-tense related work ("found", "showed"); this paper uses present tense ("identify", "infer").
3. They would give descriptives with M and SD; this paper gives only percentages and counts.
4. They would define a term in a separate sentence before the figure; this paper defines in-line with "(i.e., ...)".
5. They would write fragment captions with final periods; this paper uses Title Case noun phrases without periods.
6. They would hedge rarely and report neutrally; this paper hedges with "should", "likely" and "may".
7. They would use "our" heavily; this paper favours "Silhouette" as the subject.
8. They would add a limitations section; this paper has none and leaves scope to "Preliminary results" and "future work".
## F. Register and word choice
- Academic vocabulary:
  - "deluge" - "As a response to the deluge of video" [P3]
  - "mitigate" - "to mitigate the impact of video traffic" [P3]
  - "renders" - "renders content-based DPI engines ineffective" [P6]
  - "a priori" - "require a priori training" [P11]
  - "leverages" - "Silhouette leverages this in the next section" [P23]
  - "delimits" - "Silhouette delimits flows" [P8]
  - "spoof" - "Easy to spoof." [P5]
  - "circumvent" - "easier to circumvent traffic classification rules" [P5]
  - "payload-agnostic" - [P1]
  - "differentiate" - "to differentiate video from audio" [P29]
  - "subsequently" - "Subsequently, the observer sums up" [P25]
  - "spawning" - "spawning at least dozens of" [P11]
  - "impractical" - "make the DPI-based approach impractical" [P11]
  - "definitive" - "it can only be definitive at the end of the flow" [P57]
  - "predominantly" - "predominantly streams over HTTP" [P14]
- Nominal style:
  - "high computational complexity and ineffectiveness for encrypted payloads" [P11]
  - "real-time, accurate identification of video traffic" [P4]
  - "Evaluation of Silhouette with 660 video traces" [P9]
  - "the dominance of HTTP-streaming video and the growth in end-to-end encryption" [P60]
  - "Video Flow Identification" [4.1]
  - "Feature Selection" [4.1.1]
  - "video identification accuracy" [P27]
  - "a real-time implementation" [P63]
- Plain spots: "Video traffic is the king of the hill [10]" [P2]; "Easy to spoof." [P5]; "it is marked as maybe, since it may be video, but it may not be" [P46]
- Verbs: (a) authors/system: presents, uses, classifies, identifies, delimits, records, gathered, stream, leverages, tuned; (b) data show: shows, yields, spawned, reaches, marks, carry. Typical quotes: "Silhouette uses only flow statistics" [P1]; "yields an accuracy of 88%" [P9]; "Figure 2 shows a cumulative distribution function" [P56]; "Silhouette marks Flow #10 as maybe" [P48].
- Fingerprint sentences:
  - "Video traffic is the king of the hill [10]" [P2]
  - "But if such video shaping potential is to be realized, ISPs need real-time, accurate identification of video traffic." [P4]
  - "In summary, SNIs alone are ineffective for differentiating video/non-video flows." [P58]
  - "Silhouette is light-weight – it does not require any high-CPU intensive processing" [P61]
  - "Although our scripts initiated only 660 streaming sessions, they spawned over 15,000 flows." [P54]
