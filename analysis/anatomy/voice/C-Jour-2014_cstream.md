# Voice: CStream: Neighborhood Bandwidth Aggregation for Better Video Streaming (C-Jour-2014_cstream)
claypool_lab | 2014 | Springer Multimedia Tools and Applications

Counts below are rough (estimated by reading, not by script). Quotes are verbatim, 25 words or fewer. [CAP] marks text from the extracted captions list.

## A. Section by section

### Abstract
- Moves in order:
  - Hook: opens on popularity, then the limit. [P1] "Despite the popularity of watching videos online, challenges still remain in video streaming in many scenarios."
  - Problem: bandwidth forces low quality. [P1] "Limited home broadband and mobile phone 3G bandwidths mean many users stream videos at compromised quality."
  - Solution: the system and its core idea, named in one sentence. [P1] "we propose CStream, a system that aggregates bandwidth from multiple cooperating users"
  - Mechanism: how it works in two sentences, both with CStream as subject. [P1] "CStream dynamically generates a streaming plan to stream a single video using multiple connections"
  - Evaluation setup: testbed, controlled. [P1] "CStream is developed and evaluated on a test bed of computers, allowing for a detailed, controlled evaluation of performance."
  - Result: a trend, stated as a shape. [P1] "Analysis of the results shows a linear increase in throughput over singleconnection streaming"
- Sentence shapes: 7 sentences, about 22 words each. Openers: "Despite the popularity", "Limited home broadband", "To provide additional bandwidth", "CStream exploits the fact", "CStream dynamically generates", "CStream is developed and", "Analysis of the results". About 5 of 7 start with the system name or a noun phrase, none with a subordinator except "Despite".
- Tense: present throughout (claims and results). No past tense.
- Who acts: CStream is the grammatical subject in about 5 of 7 sentences. "we" appears once ("we propose").
- Parentheses: none. Numbers: none in the abstract (the only numeric value is "singleconnection", a typo).
- Templates:
  - "{Resource} remain{s} a challenge in {context}, so we propose {System}, a system that {verb}s {resource}."
  - "Limited {resource} means many {people} {act} at {compromised outcome}."
  - "{System} is developed and evaluated on a {testbed}, allowing for a detailed, controlled evaluation of {metric}."
  - "Analysis of the results shows a {shape} increase in {metric} as the number of {units} increases."

### Introduction
- Moves in order:
  - Popularity with a sourced number. [P2] "According to a 2009 survey by Cisco, video accounts for 25% of total Internet traffic"
  - Problem stated as user impact. [P3] "many users stream videos at low quality and compromise on their user experience."
  - Existing systems fall short (named and cited). [P3] "Systems like Orb2 dynamically adapt the quality of videos based on the available bandwidth"
  - Restated gap, opened with "Hence". [P3] "Hence, despite the popularity, providing bandwidth for high-quality Internet video streaming still remains a challenge in many scenarios."
  - Proposal, opened with "To overcome". [P4] "To overcome the problem of limited bandwidth for streaming, we propose CStream (Collaborative Streaming)"
  - Motivation as a fact about users. [P4] "The motivation for the system stems from the fact that although individual users may have limited bandwidth"
  - Extension idea (layering) in its own paragraph. [P5] "CStream can exploit layered encoding of video by streaming different enhancement layers through different neighbors."
  - Mobile-device motivation with interfaces listed. [P6] "Laptops have both Ethernet and wireless 802.11 interfaces."
  - Component overview. [P7] "The main components of the CStream system are the Video Server, the CStream Client" and the Neighbors
  - Worked scenario, then evaluation summary and results preview. [P9], [P10]
  - Contribution list as dash items inside one paragraph. [P11]-[P13]
  - Roadmap as one semicolon-joined sentence. [P14] "Section 2 explores work related to CStream; Section 3 discusses the design and architecture of CStream"
- Sentence shapes: about 4 of 14 paragraphs open with a fact about the field or a citation. Openers: "The popularity of video streaming", "The quality of video streaming", "Users increasingly use mobile devices", "Hence, despite the popularity", "To overcome the problem", "The motivation for the system". Tense: present for claims, present perfect for trends ("has grown tremendously"), present for the roadmap ("Section 2 explores").
- Who acts: "users" (end users) and "CStream" are the two main actors. "we" appears in the proposal sentence [P4] and in the evaluation sentence [P9].
- Numbers: sparse, but sourced. "25%" and "50%" [P2]; "2009" and "2012" appear as years.
- Templates:
  - "According to a {year} survey by {source}, {X} accounts for {n}% of {total}."
  - "Although {existing system} {does a positive thing}, {limitation} still {verb} {problem}."
  - "To overcome the problem of {limit}, we propose {Name} ({expansion}), a system that {verb}s {resource} from {people}."
  - "Hence, despite the popularity, {X} still remains a challenge in many scenarios."

### Related Work
- Moves in order:
  - Area opener, a general claim with no citation. [P15] "There has been considerable research on increasing Internet bandwidth and application throughput in recent years."
  - One subsection per approach (2.1 to 2.6). Each opens with its category claim, then cites systems one by one.
  - System summary, present tense, with author-first citation. [P18] "Rodriguez et al. implement a dynamic parallel-access scheme"
  - Result report, when it is given, follows the summary. [P18] "The results show dramatic speedups in downloading a document"
  - Contrast with CStream, which is often a flat "CStream" sentence. [P20] "CStream overcomes the scenario where the user's Internet downlink is the bottleneck"
  - Closing contrast sentence, opened with "Hence" or "Since". [P25] "Hence, CStream can achieve greater capacity than such multi-homed systems, only limited by the wireless capacity."
  - Subsection ends on a one-line verdict. [P21] "Network sharing is a well-explored field."
- Sentence shapes: about 35 of 45 sentences are present tense; the rest are past only when the paper reports a specific earlier evaluation ("Rodriguez et al. evaluated their scheme"). Openers: "Download accelerators", "P2P networks", "TRIBLER is a social", "Liu et al. review", "The authors show", "Both download accelerators". Active voice for cited systems ("COMBINE aggregates bandwidth"). Passive is rare.
- Who acts: the cited system or "the authors" (not "we").
- Length: 2 to 4 sentences per system subsection. Sentences are long, with a list of mechanisms.
- Templates:
  - "{Author} et al. {present verb} a {adjective} {scheme} where {mechanism} [{cite}]."
  - "{System} aggregates {resource} from {units} to {benefit} [{cite}]."
  - "{System} is similar to {other system} but {difference}."
  - "CStream {contrast verb} {limit}, since {reason}."
- Quotes:
  - [P18] "Rodriguez et al. implement a dynamic parallel-access scheme"
  - [P20] "they can never achieve capacity more than the downlink bandwidth available at the end-host."
  - [P27] "Evaluation shows Link-alike provides significantly better throughput than previous solutions"
  - [P28] "CStream effectively utilizes the available bandwidth and dynamically adapts to neighbors joining and leaving."

### Methodology (Architecture and Implementation)
- Moves in order:
  - Component list stated as a sentence. [P34] "The CStream architecture has three distinct components"
  - Assumptions stated as numbered items in running prose. [P35] "The current design assumes: 1) neighbors having spare bandwidth are willing to participate"
  - Challenges as subsections 3.1.1 to 3.1.4, each one paragraph, each opening with "The system should" or a noun phrase. [P39] "The system should gracefully adapt to changes in the network neighborhood."
  - Design answer to challenges. [P41] "The CStream design addresses all the above challenges."
  - Brief walkthrough, opened "In brief,". [P42] "In brief, CStream works as follows."
  - Component subsections as numbered prose lists. [P46] "1. When a user requests a video, the Neighbor Manager creates an ad-hoc network and waits for Neighbors to join."
  - Implementation as numbered steps, each opening "Step n:". [P67] "Step 1: The Client creates an ad-hoc network with SSID CStream."
  - Worked example as a numbered sequence of events. [P80]-[P87] "Step 4: Thread N1 requests a frame and frame 1 that is at the head of the queue is assigned to the thread."
  - Closing summary sentence per subsection, opened "Thus,". [P88] "Thus, the system adapts to available bandwidth and distributes the frames to the links proportionally to their bandwidths."
- Sentence shapes: about 60% of sentences name a component as subject ("The Client", "The Video Server", "The Neighbor Manager", "The Frame Distributor"). "Once" and "When" open about 6 event sentences ("When there is user activity", "Once connected, the Client needs"). Tense: present for design, present for the example narration ("Thread N1 requests", "Neighbor N1 leaves").
- "we": used for implementation choices in about 3 places ("Specifically, we explain the implementation details"). "our implementation" appears about 6 times, mostly in parentheses or as a clause ("in our implementation, every second").
- Parentheses: common, for parameter values ("(3 seconds in our implementation)", "(in our implementation, every second)").
- Templates:
  - "The {component} {verb}s {object} so that {purpose}."
  - "When {event}, the {component} {action}."
  - "Step {n}: The {actor} {action} {object}."
  - "Thus, the system {adapts} to {change} and {outcome}."
  - "{Challenge} is handled by {mechanism}, which {effect}."
- Quotes:
  - [P39] "The system should gracefully adapt to changes in the network neighborhood."
  - [P42] "In brief, CStream works as follows."
  - [P66] "Specifically, we explain the implementation details of how the Neighbor Manager"
  - [P103] "Thus the system ensures that all the frames are delivered reliably and are never lost due to Neighbors leaving."

### Results (Evaluation)
- Moves in order:
  - Build statement, "we build". [P109] "In order to evaluate CStream, we build a complete system comprising the Video Server, Client and the Neighbor components."
  - Setup as one passive sentence. [P110] "The performance of CStream is evaluated in a controlled environment with a small test bed of computers."
  - Parameters as dash items. [P112]-[P113] "The number of Neighbors is varied from zero to two."
  - Metric definitions, each "name (unit): Name is ..." form in one list. [P116] "aggregate throughput (Kbps): Aggregate throughput is the total application throughput at the Client"
  - Replication sentence. [P117] "Each video is run three times under each setting and all experiments present the average and standard deviation"
  - One subsection per metric: a claim, then a figure pointer. [P118] "Figure 9 and Figure 10 show the throughput for each bandwidth setting"
  - Interpretation sentence inside the metric subsection. [P120] "In general, the aggregate throughput at the Client increases linearly with an increase in Neighbors."
  - Single-sentence subsection signposts. [P121] "To quantify the quality of the video in different settings, playout time, startup delay and the number of rebuffer events are analyzed next."
  - Frame distribution with an ideal-case example. [P124] "For example, if there is one Neighbor with a bandwidth of 1 Mbps and the Client with a bandwidth of 2 Mbps, then ideally 2/3 of the video"
  - Scenario-by-scenario reading. [P126] "In the first experiment, there was one Neighbor and the bandwidth of both the Neighbor and the Client is set to 2 Mbps."
  - Closing summary per experiment family. [P130] "Both the experiments show that CStream dynamically handles changing neighborhood and effectively uses the available bandwidth."
- Sentence shapes: about 45% of results sentences open with a figure, table, or metric name ("Figure 9 and Figure 10 show", "To complement Figure 10,", "The total size of the frames", "The startup delay is"). About 1 in 5 opens with an interpretive connective ("As expected,", "In general,", "Correspondingly,", "Thus,"). Tense: setup in present passive ("is evaluated", "is set"), specific runs in past ("there was one Neighbor"), figure reading in present ("The graph shows", "Figure 11 shows").
- Who acts: "the system" or "CStream" as the object of "show" or "handle". The authors do not appear as "we" in results, except "we build" in [P109].
- Numbers: each results paragraph typically has 3 to 8 numbers. A typical results sentence carries 1 to 3 values.
- Templates:
  - "Figure {n} shows {measure} for {condition}."
  - "To complement Figure {n}, {measure} is shown in Table {n}."
  - "{Metric} {increases} {linearly or multiplicatively} as the number of {units} increases."
  - "{Condition}, the {metric} approximately {doubles} {reference}."
  - "The {metric} is {definition}, calculated as {formula}."
- Quotes:
  - [P110] "The performance of CStream is evaluated in a controlled environment"
  - [P120] "the aggregate throughput at the Client increases linearly with an increase in Neighbors"
  - [P126] "As expected, both the nodes contributed around 50% of the total throughput, each."
  - [P128] "Correspondingly, the aggregate throughput obtained by CStream drops as the distance between the nodes increases."

### Discussion
- Absent as a heading. Interpretation sits inside the results subsections ("As expected," [P126]) and the conclusion ([P134]).

### Limitations
- Absent as a heading. Scope limits appear as assumptions and as future-work pointers. [P35] "These assumptions allow demonstration of the core CStream ideas, with relaxing of assumptions 1 and 2 left as future work."
- Other scope limits are phrased as design choices: [P74] "AVI allows demonstration and evaluation of CStream, with improvements due to alternate compression protocols left as future work."

### Conclusion
- Moves in order:
  - Restated problem, opened "Despite its popularity". [P131] "Despite its popularity, video streaming still remains a challenge in many scenarios."
  - Two observations listed as numbered items in prose. [P131] "Two observations can be made about many streaming environments: 1) Since Internet devices are often on"
  - What the paper does, present tense. [P132] "This paper presents the design, implementation and evaluation of the CStream prototype"
  - Results restated as a list of what was shown. [P134] "The results show that when the Client and the Neighbors have equal bandwidth, the aggregate throughput achieved with CStream increases linearly"
  - Contributions as dash items. [P135]-[P138]
- Sentence shapes: opens with "Despite", "Two observations", "This paper", "CStream connects", "The results show". Tense: present for the paper's claims, past only for a completed design ("CStream was implemented" [P142]).

### Future Work
- Moves in order:
  - Next step, opened "A natural next step". [P139] "A natural next step in evaluation is to measure the performance of CStream in a real-world setting."
  - Expected data, as a "would provide" clause. [P139] "It would also provide data on the density of Neighbor nodes"
  - Technical follow-up with "However, since". [P140] "However, since TCP throughput is dependent upon buffer sizes, an optimal buffer size may need to consider round-trip time"
  - Extension with "could". [P143] "CStream can be extended to support other video types with better compression"
  - Security as "an area of future work". [P145] "Thus, an area of future work is to examine the security issues the system needs to address."
  - Incentives with "would be useful" and "warranting additional study". [P146] "Similarly it would be useful to come up with an incentive model"
- Sentence shapes: "could", "would", "may need to" for what to do; "is to" for the one explicit future-work claim. "Future work" as a noun appears in about 3 sentences ("left as future work", "an area of future work", "possible future work").
- Templates:
  - "A natural next step in {area} is to {verb} {object}."
  - "{Extension} could {verb} {object} to {benefit}."
  - "An area of future work is to examine {issue}."
  - "{Item} would be useful, {reason}, {next}."

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure and its condition in one sentence. [CAP] "Figure 15 shows a single experiment run where Client and the Neighbors had a bandwidth of 2 Mbps."
  2. Give the claim in prose with the values in parentheses. [CAP] "the throughput almost doubled (from 1787 Kbps to 3576 Kbps) after the first Neighbor joined"
  3. Add the interpretation, often starting "As expected,". [P126] "As expected, both the nodes contributed around 50% of the total throughput, each."
  4. Close with the summary of the family of experiments. [P130] "Both the experiments show that CStream dynamically handles changing neighborhood"
  - Example 1: [P126] "The graph shows the contribution of each node during streaming."
  - Example 2: [P120] "To complement Figure 10, the aggregate throughput and exact ratio of the aggregate throughput with respect to the throughput with one client"
- Figures are cited with "Figure N shows" or "Figure N and Figure M show" at the start of a paragraph. Tables are cited with "shown in Table N".
- Every distinct format used for statistics and numbers:
  - Mean over three runs, stated in words: [P117] "present the average and standard deviation over thee three runs"
  - Largest deviation with unit and a percentage in parentheses: [CAP] "The largest standard deviation is 1.18 seconds (about 4%)"
  - Standard error as a bare percentage: [P120] "the largest standard error, for 2 Neighbors with 5 Mbps capacity, is only 12%."
  - Ratio as multiplier with a letter: [P10] "the performance improves by almost 2x"
  - Fold change in words with a hyphen: [P30] "about a 2.5-fold increase in the median throughput"
  - Fraction for ideal split: [P124] "then ideally 2/3 of the video (frames) should be sent through the Client and 1/3 through the Neighbor"
  - Table ratio in parentheses: [CAP] "Numbers in parentheses represent the ratio of the achieved throughput with respect to the throughput with one client"
  - Units spaced with the number and "msec" for milliseconds: [P72] "every 500 msec in our implementation"
- No p-values, no t or F tests, no effect sizes, no confidence intervals. Variability is reported as a percentage of the mean.
- Tense: past for the procedure and specific runs ("there was one Neighbor"), present for what figures and results show ("Figure 11 shows", "the throughput almost doubled"). Hedges: "approximately", "almost", "about", "around", "ideally". "As expected" before a number and "Thus" after.
- Person: no "we" in results sentences (about 1 in 20 results sentences). Subject is the system ("CStream drops") or the figure.
- Number load: values live in prose (about half of the values), in figure captions (about 1 in 3), and in tables (Table 2 and Table 3). Typical results sentence carries 1 to 3 numbers. Most number-dense prose sentence: [CAP] "according to the iperf results, excellent good and poor received 13000 Kbps, 980 Kbps and 520 Kbps, respectively." (about 6 numeric items). Shorter example: [CAP] "received 13000 Kbps, 980 Kbps and 520 Kbps, respectively."

## C. Characteristic words
Each entry gives the word and one example.
1. approximately: "the aggregate throughput approximately doubles that of just the Client alone" [P120]
2. almost: "the performance improves by almost 2x, and when there are two neighbors" [P10]
3. about: "20 frames is about 2 seconds worth of video" [P129]
4. around: "both the nodes contributed around 50% of the total throughput" [P126]
5. Although (subordinator opener): "Although these systems can improve download speeds over traditional client-server systems" [P20]
6. Since (causal opener): "Since systems like COMBINE and Link-alike support only file transfer" [P28]
7. Thus (summary opener): "Thus, the system adapts to available bandwidth" [P88]
8. Hence (gap opener): "Hence, CStream can achieve greater capacity than such multi-homed systems" [P25]
9. Specifically (detail opener): "Specifically, CStream uses the 802.11 wireless interface to connect to neighboring nodes" [P6]
10. Notably (concession): "Notably, segmentation and video scheduling techniques can be incorporated" [P33]
11. As expected (result interpretation): "As expected, both the nodes contributed around 50%" [P126]
12. In general (result summary): "In general, the aggregate throughput at the Client increases linearly" [P120]
13. In addition to (adding): "In addition to the video, the Player also shows the video status" [P109]
14. respectively (paired values): "received 13000 Kbps, 980 Kbps and 520 Kbps, respectively." [CAP]
15. multiplicatively (scaling verb): "the playout time decreases multiplicatively with the increase" [CAP]
16. a natural next step (future work): "A natural next step in evaluation is to measure" [P139]
17. warranting (concluding): "warranting additional study" [P146]
18. For example, (illustration): "For example, when there is one cooperating Neighbor with the same bandwidth" [P10]
19. To complement (figure pointer): "To complement Figure 10, the aggregate throughput" [P120]
20. allowing for (purpose): "allowing for a detailed, controlled evaluation of performance" [P1]

## D. Against the reference profiles
Rows with no clear evidence are omitted (sentence length, short-sentence share, headline N, own earlier work, word length, nominalization rate, numbers per 100 words, past and present shares as numbers).
- Paragraph (70 words, 3.1 sentences) | matches neither | paragraphs are long in the body, but about 12% are one-sentence list labels (e.g., "The Client has four main components:" [P44])
- One-sentence paragraphs | matches neither | about 12% (rough), below both profiles; many are labels like [P45] and [P49]
- "we" per 1k words | matches neither | rough, under 1 per 1k; "we propose CStream" [P4], "we build a complete system" [P109]
- "our" per 1k words | matches neither | rough, about 1 to 2 per 1k; "in our implementation" [P72]
- Past-tense verb share | matches neither | mixed: present in intro and related work, past in setup and results ("there was one Neighbor" [P126])
- Related work tense | matches advisor | present: "COMBINE aggregates bandwidth" [P26]; "Evaluation shows Link-alike provides" [P27]
- Hedges per 1k | matches student | rough, about 10 per 1k ("about", "almost", "around", "approximately")
- Subordinator-initial sentences | matches advisor | rough, about 10% of sentences ("Although" [P20], "While" [P8], "When" [P4])
- Transition-initial sentences | matches neither | rough, about 3% ("Thus" [P88], "Hence" [P25], "Specifically" [P6])
- "since" per 1k | matches advisor | rough, about 1 per 1k ("Since N1 was mid-way" [P97])
- "while" per 1k | matches neither | rough, about 2 per 1k, between the two profiles ("While streaming" [P89])
- Citation rate per 1k | matches neither | rough, about 3 to 4 per 1k, below both profiles (16 bracketed citations)
- Oxford comma share | matches neither | no Oxford comma in lists of three: "the Video Server, the Client and the Neighbors" [P41]
- Spaced units per 1k | matches student | rough, about 10 per 1k ("a bandwidth of 1 Mbps and the Client with a bandwidth of 2 Mbps" [P124])
- "ms" / "milliseconds" | matches neither | uses "msec", not "ms" or "milliseconds": "every 500 msec" [P72]
- Person noun | matches advisor | "users": "many users stream videos at low quality" [P3]; "Users can request a video by filename" [P109]
- Descriptives | matches neither | words only, no symbols: "present the average and standard deviation" [P117]
- Effect sizes | matches advisor | none reported; only ratios ("2.5-fold" [P30])
- Caption style | matches advisor | fragment, no final period: [CAP] "Fig. 11 Average playout time for long video"
- Definition before use | matches advisor | separate definitions before results: "aggregate throughput (Kbps): Aggregate throughput is the total application throughput at the Client" [P116]
- Conclusion future work | matches advisor (partial) | "an area of future work is to examine the security issues" [P145]; "left as future work" [P35]
- Roadmap | matches student and advisor | one sentence, semicolon-joined: "Section 2 explores work related to CStream; Section 3 discusses" [P14]
- Method sentence about the design | matches neither | system as subject, passive: "The performance of CStream is evaluated in a controlled environment" [P110]; no "we designed and executed a user study"

## E. If a writer with the student's habits imitated this paper
1. Writing "we designed and executed a user study" or many "we" sentences in results. This paper keeps "we" to a few setup and build sentences and uses the system as subject: "The performance of CStream is evaluated in a controlled environment" [P110].
2. Adding an Oxford comma in lists of three. This paper writes "the Video Server, the Client and the Neighbors" [P41] with no comma before "and".
3. Using past tense for related work ("found", "showed"). This paper uses present: "COMBINE aggregates bandwidth from multiple nearby phones" [P26].
4. Writing descriptives as "(M = 21.6, SD = 5.5)". This paper gives "the average and standard deviation" in words [P117] and a deviation as "1.18 seconds (about 4%)" [CAP].
5. Ending figure captions with a period, or writing full-sentence captions. This paper uses a noun-phrase fragment: [CAP] "Fig. 10 Average aggregate throughput for long video" (no final period).
6. Writing "players" for the people who use the system. This paper says "users": "Users can request a video by filename" [P109].
7. Writing "Future work could" as the standard opener. This paper uses "left as future work" [P35], "A natural next step in evaluation is to measure" [P139], and "warranting additional study" [P146].
8. Writing "ms" or "milliseconds" for latency. This paper writes "msec": "every 500 msec in our implementation" [P72].

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists):
  1. approximately (for "about"): "the aggregate throughput approximately doubles that of just the Client alone" [P120]
  2. respectively (for "in that order"): "13000 Kbps, 980 Kbps and 520 Kbps, respectively." [CAP]
  3. multiplicatively (for "by a factor"): "the playout time decreases multiplicatively" [CAP]
  4. warranting (for "needing"): "warranting additional study" [P146]
  5. utilizes (for "uses"): "CStream effectively utilizes the available bandwidth" [P28]
  6. exploits (for "uses"): "CStream exploits the fact that devices with multiple network interfaces" [P6]
  7. leverages (for "uses"): "CStream leverages the above two facts" [P131]
  8. constrained by (for "limited by"): "the Neighbor is constrained by the wireless bandwidth" [P128]
  9. adaptiveness (for "adaptation"): "CStream adaptiveness under dynamic conditions" [P9]
  10. assessed (for "measured"): "CStream adaptiveness under dynamic conditions when Neighbors join and leave is assessed" [P9]
  11. impractical (for "unworkable"): "making it impractical for the approach of sharing bandwidth" [P24]
  12. subsequent (for "later"): "for all subsequent analysis only data on the long video is shown" [P119]
  13. in an ad-hoc fashion (for "ad hoc"): "connect to nearby devices in an ad-hoc fashion" [P131]
  14. Hence (for "so"): "Hence, despite the popularity, providing bandwidth" [P3]
  15. proportionally (for "in proportion to"): "distributes the frames proportionally to their bandwidths" [P88]
- Nominal style (nominalizations, verbatim):
  1. "Ongoing throughput calculations can be used" [P32]
  2. "the implementation details of how the Neighbor Manager" [P66]
  3. "the ad-hoc network formation and neighbor management" [P66]
  4. "to vary the wireless ad-hoc network connection quality" [P113]
  5. "mandating an adaption of the current streaming plan" [P89]
  6. "all experiments present the average and standard deviation" [P117]
  7. "the ratio of the contribution of frames by the Client" [P116]
  8. "Refilling the buffer attempts to reduce the total number of rebuffer events." [P107] (buffer as a noun; "Refilling" is a gerund)
- Plain spots (deliberately conversational or simple):
  1. [P97] "Since N1 was mid-way in receiving frame 6, the Client never received it."
  2. [P108] "Suppose the 45th frame is not available in the buffer when the Player is supposed to play it out."
  3. [P129] "20 frames is about 2 seconds worth of video for the long video and about the size of the playout buffer."
- Verbs:
  - (a) What the study or authors do, most used: evaluate ("is evaluated"), build ("we build"), vary ("is varied using CBQ" [P113]), set ("the bandwidth is set equally" [P117]), run ("Each video is run three times" [P117]). Typical quote: [P110] "The performance of CStream is evaluated in a controlled environment"; second: [P109] "we build a complete system"
  - (b) What the data show, most used: show ("Results show that"), increase ("increases linearly"), match ("matched the ratio"), drop ("drops as the distance"), double ("approximately doubles"). Typical quotes: [P10] "Results show that the system effectively utilizes the available bandwidth"; [P126] "the ratio of the video frames downloaded by each node matched the ratio of their bandwidths"; [P120] "the aggregate throughput at the Client increases linearly with an increase in Neighbors"; [P128] "the aggregate throughput obtained by CStream drops as the distance between the nodes increases"
- One-sentence fingerprint (the five sentences most recognizable as this author):
  1. "Analysis shows a near linear improvement in throughput and video quality as the number of Neighbor nodes increases." [P10]
  2. "The choice of two seconds worked well for our system to decrease the startup delay, while providing streaming without too many rebuffer events." [P105]
  3. "Since N1 was mid-way in receiving frame 6, the Client never received it." [P97]
  4. "Thus the system ensures that all the frames are delivered reliably and are never lost due to Neighbors leaving." [P103]
  5. "As expected, both the nodes contributed around 50% of the total throughput, each." [P126]

## Fingerprint notes for the skill
- The system is the subject of nearly every sentence, and "CStream" is repeated rather than replaced by a pronoun.
- Results are reported as trends and ratios ("doubles", "2x", "2.5-fold", "2/3 and 1/3") rather than tested statistics.
- Interpretive words ("As expected", "In general", "Correspondingly", "Thus") do the reasoning between numbers.
- Future work is hedged with "could", "would be useful", and "left as future work".
