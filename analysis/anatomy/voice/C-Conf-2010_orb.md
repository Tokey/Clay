# Voice: Performance Analysis of Home Streaming Video Using Orb (C-Conf-2010_orb)
claypool_lab | 2010 | Proceedings of the 18th ACM NOSSDAV (Conference)

Counts below are rough hand counts from one close read (about 75 body sentences, about 2,400 words). Quotes are verbatim.

## A. Section by section

### Abstract
- Moves in order: (1) trend: new paradigm of home-hosted streaming [P1]; (2) setup: one system studied in a closed network [P1]; (3) focus: what the evaluation covers [P1]; (4) findings: three headline results, one sentence each [P1]; (5) utility: who can use the results [P1].
- Sentence shapes: about 6 sentences, all declarative. Openings: "A new paradigm in video streaming" [P1], "This project studies one such" [P1], "Our performance evaluation focuses on" [P1], "Analysis shows Orb uses" [P1], "The results should be" [P1]. Mostly present tense. The system is the grammatical actor. Sentences are 15-25 words, with one comma-set appositive per sentence.
- Templates:
  - "This project studies one such {system} in a {controlled} environment, allowing us to control {factor}." (about 20 words)
  - "Analysis shows {system} uses {adjective}, but effective, methods of {task}." (about 12)
  - "The results should be useful for {use} and {use}." (about 11)
- Quotes: "Analysis shows Orb uses simplistic, but effective, methods of determining available bandwidth" [P1]. "The results should be useful for subsequent comparison with other home streaming technologies" [P1].

### Introduction
- Moves in order: (1) background and trend: video streaming is popular, home-upstream is emerging [P2]; (2) gap: home systems have asymmetric links and commodity hosts, so studies are needed [P2]; (3) system: what Orb is and why it was chosen [P3]; (4) aims: a numbered list of four questions, then the setup in one sentence [P4]; (5) preview: findings, with "Curiously" flagged [P5]; (6) roadmap: one semicolon-joined sentence, plus footnote text [P6-P7]; (7) system description: how a typical Orb system works, parenthetical figure cite [P8-P9]; (8) two streaming modes, each described with a numbered scenario list [P10-P13].
- Sentence shapes: about 22 sentences across 12 paragraphs (about 1 sentence in 8 is under 12 words). Openings: "Video streaming over the Internet has grown" [P2], "In a typical Orb system" [P8], "Orb defaults to streaming the video" [P11], "When Orb cannot support direct streaming" [P12]. Present tense for system behavior. Mixed passive and active. "a user" is the default human subject ("a user installs Orb" [P8]). Long sentences (25-40 words) carry inline numbered lists "1) ... 2) ... 3)". No "we".
- Templates:
  - "This project provides a {preliminary} investigation into {topic} using {system}." (about 12)
  - "The focus is to: 1) {aim}, 2) {aim}, 3) {aim} and 4) {aim}." (about 14)
  - "{Subject} {verb} {object}, with {condition} left as future work." (about 12)
  - "{System} is a {free} software system which supports {function} from the {location}." (about 14)
- Quotes: "The focus is to: 1) ascertain how Orb determines the bandwidth available for streaming" [P4]. "This study considers only using a Web browser on the Client" [P8]. "Thus, for our setup, all the three machines" [P14].

### Related work
absent. No related-work section; the only citation in the introduction is one bracketed reference [2] (P2).

### Methodology (EXPERIMENTS)
- Moves in order: (1) why the network must be online for the system to run [P14]; (2) testbed: LAN topology and link speeds [P14]; (3) bandwidth control: the shaping tool and the rates used [P15]; (4) content: the source video and transcoded versions [P16-P18]; (5) instruments: traffic capture tools and the client-side logger [P19].
- Sentence shapes: about 10 sentences. Passive dominates the design sentences: "Experiments were run" [P4], "The bandwidth was varied across" [P15], "A high definition video" [P16] "was selected and trimmed". Past tense for what was done. Present for facts about the setup and tool ("Wireshark enables analysis"). "Since" opens a causal reason [P14]. Digits and units carry the setup ("150 seconds", "25 fps", "80 Mbps").
- Templates:
  - "Since {system} requires {prerequisite}, all {machines} require access to {resource}." (about 14)
  - "Using this configuration, the performance of {system} {action} is analyzed under controlled network conditions." (about 16)
  - "The {tool} was installed on the {machine} [1]." (about 9)
  - "{Tool} enables analysis of {aspect} and {aspect}." (about 9)
- Quotes: "Using this configuration, the performance of Orb streaming videos using TCP is analyzed" [P15]. "To capture video performance, MediaTracker was installed on the Client [1]" [P19]. "Wireshark enables analysis of transport protocols used and data rates" [P19].

### Results (sections 4.1 to 4.4)
- Moves in order: (1) roadmap of the results [P20]; (2) bandwidth estimation: what the traces show, then the measured-versus-set comparison [P21-P25]; (3) low-quality video: frame rate, bitrate and bandwidth figures, each read in turn [P26-P27]; (4) high-quality video: the same sweep, with a figure-by-figure reading [P28-P30]; (5) host load: a table read in qualitative terms [P31-P32].
- Sentence shapes: about 30 sentences. Past for experiments ("The first set of experiments used"), present for Orb behavior ("Orb actually scales up the video"). Subjects are the system ("Orb", "the streaming server") and the figures ("Figure 11 ... suggests"). Almost no first-person. Sentences 20-35 words. Frequent "e.g." and "(beyond the original 768 kbps encoded rate)" parentheticals.
- Templates:
  - "Figure {n} shows the {measure} for the {condition} with different {settings}." (about 13)
  - "As Figure {n} shows, the {measure} are quite similar." (about 10)
  - "When the available bandwidth is {value}, the {measure} is reduced to {value}." (about 14)
  - "This suggests {system} uses {mechanism} to adapt to the available bandwidth." (about 14)
  - "Since the {signal} does not improve, {system} further reduces the {measure}." (about 12)
- Quotes: "As Figure 3 shows, the bandwidths measured by Iperf and Orb are quite similar" [P25]. "Orb actually scales up the video (beyond the original 768 kbps encoded rate)" [P27]. "There are no visually apparent rebuffering events when the frame rate changes" [P29].

### Discussion
absent as a separate section. Interpretation sits inside results ("This suggests ...") and in the conclusion.

### Limitations
absent as a section. The one scope limit is stated as a non-investigation in future work: "Our study does not investigate the effect of background network load" [P40].

### Conclusion
- Moves in order: (1) the new paradigm and the need for studies [P33]; (2) what the study provides and what it controls [P34]; (3) condensed restatement of the bandwidth, scaling and load findings, one clause per finding [P35-P36]; (4) use of the results for comparison and user guidance [P37].
- Sentence shapes: 5 sentences in 3 paragraphs. Present tense for the findings ("Orb does both temporal and quality scaling"). Past for the study itself ("This project provides"). "this project" is the study's name. Lists of findings are recapped in one long sentence.
- Templates:
  - "The results of this study should be useful for {use} with other {topic}." (about 14)
  - "It also should provide guidelines for {audience} to {action}." (about 11)
  - "{System} does {process}, {reducing} the {measure} in order to provide a {measure} under the available bandwidth." (about 18)
- Quotes: "Orb does both temporal and quality scaling, reducing the frame rate and frame quality" [P35]. "The results of this study should be useful for comparison with other home streaming technologies" [P37].

### Future work
- Moves in order: (1) framing: the field is new, so many areas remain [P38]; (2) indirect mode, other media types, dedicated clients [P39]; (3) background load as a stated limit [P40]; (4) other systems to be studied and why they differ in form factor [P41].
- Sentence shapes: 4 paragraphs, about 6 sentences. Phrasing is "there are numerous areas for future work" [P38] and "Other home streaming technologies to be studied include" [P41]. No "Future work could" and no "Our future work is to". Present tense for what would be studied. Passive "to be studied".
- Templates:
  - "There are numerous areas for future work, given the {newness} of {topic}." (about 13)
  - "{Mode} uses an additional {element} to the {process}, possibly adding new complications to {aspect}." (about 15)
  - "Other {topic} to be studied include {item} and {item}." (about 11)
- Quotes: "Other home streaming technologies to be studied include" [P41]. "Indirect streaming uses an additional node to the streaming process" [P39].

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure and the condition in one sentence: "Figure 4 shows the frame rate for the low quality video with different bandwidth settings" (caption text).
  2. Give the number that defines the case: "When the available bandwidth is 250 kbps, the frame rate is reduced to 10 frames per second (fps)" (caption, Figure 4).
  3. Read the trend across conditions: "The jump from 10 fps to 20 fps means the scaling levels are fairly coarse" (caption, Figure 4).
  4. Interpret with "suggests" or "appears": "This suggests Orb uses temporal scaling to adapt to the available bandwidth" (caption, Figure 4).
  The figure-reading sentences sit in the extracted caption block. Read as body text they are results prose, as in [P25] and [P30].
- Two examples in the body: "As Figure 3 shows, the bandwidths measured by Iperf and Orb are quite similar" [P25]. "Comparing the buffer progress in Figure 11 to the encoded bitrate in Figure 9 suggests" [P30].
- Every distinct format used for statistics and numbers (quote once each):
  - Spaced units, the dominant form: "approximately 80 Mbps" [P15].
  - Resolution with x and no spaces: "a 1280x720 resolution" [P28].
  - Range with hyphen: "between 15-22 simultaneous threads" [P36].
  - Percent with sign: "the buffer is at 100% for some time" (caption, Figure 9).
  - Bytes/bits with decimal: "about 0.4 Mbits of data" [P22].
  - Spelled-out count for small integers: "two separate processors" [P31].
  - Spelled-out time: "nearly two minutes" (caption, Figure 8).
  - Decimal clock and size: "2.8 GHz CPU with 1 GB RAM" (caption, Figure 2).
  No statistics: no means, SDs, tests or effect sizes anywhere.
- Tense, person, hedging: experiments are past ("The video stopped and rebuffered once"), system behavior is present ("Orb scales up the video"). The subject is almost always Orb or a figure, not the authors. Hedges are sparse and specific: "appears", "seemingly", "apparently", "suggests", "may be". Before a number the paper names the condition; after it, a "This suggests" or "However" sentence interprets it.
- Number load: numbers live mostly in prose (conditions, thresholds, rates) and in figures (time series, not reported as values). Table 1 gives no numbers in prose; it is summarized as "similar" and "considerably higher" [P32]. A typical results sentence carries 1-3 numbers. Densest prose sentence [P29]: "at 500 kbps, the streaming server takes nearly two minutes to achieve 20 fps and for the 1000 kbps bandwidth setting, there is a noticeable stoppage of playout at the 130 second mark."

## C. Characteristic words
Non-topic words and phrases, most characteristic first, each with an example:
1. However: "However, as the available bandwidth goes beyond 2 Mbps" [P25].
2. Curiously: "Curiously, Orb appears to scale videos up" [P5].
3. Interestingly: "Interestingly, when the available bandwidth is greater than the encoded bitrate" [P35].
4. Specifically: "Specifically, low quality and high quality videos were streamed" [P4].
5. Thus: "Thus, for our setup, all the three machines" [P14].
6. Since (as subordinator): "Since the buffer progress does not improve" [P30].
7. Upon: "Upon streaming, Orb uses the minimum" [P22].
8. apparently: "based on the buffer progress when the video is playing" with "apparently" [P35].
9. seemingly: "displaying a seemingly arbitrary value between 2 and 4 Mbps" [P25].
10. appears: "Orb appears to scale videos up" [P5].
11. suggests: "This suggests quality scaling is used when the video is adjusted mid-stream" (caption, Figure 9).
12. approximately: "approximately 80 Mbps" [P15].
13. about: "the Client downloads about 4 Mbits of data" [P22].
14. particularly: "particularly for some video formats" [P5].
15. relatively: "This scaling is relatively smooth for low quality videos" [P5].
16. considerably: "the CPU usage is considerably higher" [P32].
17. quite: "the bandwidths measured by Iperf and Orb are quite similar" [P25].
18. in order to: "in order to provide a bitrate under the available bandwidth" [P35].
19. in terms of: "in terms of making better use of potentially limited bandwidth" [P35].
20. as well as: "(as well as loss and latency)" [P15].

## D. Against the reference profiles
Rough counts; "matches neither" where the paper is clearly below or above both profiles.
- Mean sentence length | matches advisor | typical body sentence 20-27 words; 24-word example in [P25]
- Short sentences (share) | matches advisor | about 8-10% under 12 words (e.g. "Wireshark enables analysis of transport protocols used and data rates" is 11 words, [P19])
- One-sentence paragraphs | matches student | about 5 of 40 paragraphs (about 12%), e.g. [P10], [P20], [P38]
- "we" per 1k words | matches neither | essentially zero; no "we" in the body
- "our" per 1k words | matches advisor | about 8 total, e.g. "Our performance evaluation focuses on" [P1], "Our study does not investigate" [P40]
- Past-tense verb share | matches student | past dominates methods and results ("was varied", "were streamed"), rough
- Present-tense verb share | matches advisor | present for system behavior and abstract/conclusion ("Orb uses", "Orb scales")
- Own earlier work | matches student | passive cite of own tool: "MediaTracker was installed on the Client [1]" [P19]
- Hedges per 1k | matches neither | about 15 in 2,400 words, below both; "It may be that the bottleneck" [P25]
- Subordinator-initial sentences | matches advisor | about 5-7%, e.g. "When the available bandwidth is less than the original encoding rate" [P5]
- Transition-initial sentences | matches neither | about 8% (However, Thus, Curiously, Interestingly), above both
- "since" per 1k | matches advisor | 3 uses, e.g. "Since Orb requires initial communications" [P14]
- "while" per 1k | matches advisor | about 5, mostly in the intro, e.g. "while typical video streaming systems have wellprovisioned servers" [P2]
- Citation rate per 1k | matches neither | 2 bracketed cites in roughly 2,400 words, well below both
- Oxford comma share | matches neither | about 1 of roughly 6 serial lists uses it ("methods ... , and significant CPU cycles" [P1]); "Windows Streaming Media, Real Media, Apple QuickTime and Adobe Flash" [P9] does not
- Spaced units per 1k | matches student | about 20 per 1k, e.g. "768 kbps", "250 kbps", "80 Mbps"
- "ms" / "milliseconds" per 1k | matches neither | one "70 ms" [P15]; no "milliseconds"
- Decimals per 1k | matches advisor | about 2-3 per 1k, e.g. "0.4 Mbits" [P22]
- Person noun | matches advisor | "users": "7 million registered users" [P3]; "Orb allows users to choose" [P37]
- Caption style | matches student | fragment with final period, e.g. "Figure 2: Experimental Setup of Orb Host PC and Client."
- Definition before use | matches student | inline in parentheses, e.g. "transcoding (converting video from one format to another in real-time)" [P4]
- Conclusion future work | matches neither | no "Future work could" and no "Our future work is to"; closest is "Other home streaming technologies to be studied include" [P41]
- Roadmap | matches both | one sentence, semicolon-joined: "Section 2 provides background ... ; Section 3 describes" [P6-P7]
- Method sentence about the design | matches neither | passive, no "we": "Experiments were run in a controlled test environment" [P4]
- Nominalizations per 1k | matches neither | about 20-30 per 1k, below both
- Numbers per 100 words | matches student | rough 4-6 per 100 in results (e.g. [P29]), above the 3.7 mark

## E. If a writer with the student's habits imitated this paper
1. Writing "we" everywhere. This paper almost never uses "we" ("Experiments were run in a controlled test environment" [P4]). It names the study ("This project", "This study") and makes the system the subject.
2. Writing the setup in first-person past ("We set up the testbed"). This paper uses passive ("The bandwidth was varied across 100 kbps ..." [P15]) and descriptive present ("The Host PC and the Client are desktop machines" [caption, Figure 2]).
3. Putting the human agent in the sentence. The paper's human is "a user" or "users", and the system does the work ("Orb then computes the bandwidth estimate" [P22]). Do not write "players" or "participants" here.
4. Adding Oxford commas to every list. The paper omits them in almost every list ("Host PC, Client and Router" [P14]).
5. Reporting results in past tense as the author's own finding ("we found"). This paper reports system behavior in present tense ("Orb scales up the video" [P27]) and reserves past for the experiment.
6. Sprinkling many hedges ("seems", "may", "appears") at high density. This paper hedges sparsely and specifically ("It may be that the bottleneck beyond 2 Mbps is upstream" [P25]) and otherwise states what Orb does.
7. Adding descriptive statistics (M, SD, p values) to results. This paper has none: only ranges, "about", "approximately", and figure reading.
8. Spelling out numbers in running text. This paper uses digits for measured quantities ("150 seconds", "10 fps", "80 Mbps") and words for a few small counts ("two separate processors" [P31]).

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists):
  1. ascertain: "ascertain how Orb determines the bandwidth available" [P4] (for "find out").
  2. preliminary: "a preliminary investigation into video streaming" [P4] (for "first").
  3. efficacy: "To measure the efficacy of Orb's bandwidth estimation" [P25] (for "effectiveness").
  4. predominantly: "has predominantly been from servers on the Internet" [P2] (for "mostly").
  5. multitude: "a multitude of home users" [P2] (for "many").
  6. prevalence: "Given the prevalence of Microsoft operating systems" [P18] (for "popularity").
  7. commences: "before streaming commences" [P14] (for "starts").
  8. subsequent: "in subsequent experimental runs" [P15] (for "later").
  9. unimpeded: "The unimpeded network has an available bandwidth" [P15] (for "unrestricted").
  10. warrant: "that warrant evaluation" [P39] (for "need").
  11. merit: "suggesting merit for multi-core" [P36] (for "value").
  12. occupy: "in an attempt occupy the entire available bandwidth" [P35] (for "use").
  13. indicated: "As indicated in Section 2" [P39] (for "stated").
  14. arbitrary: "a seemingly arbitrary value" [P25] (for "random").
  15. substantial: "there is substantial room for improvement" [P35] (for "large").
- Nominal style (noun-heavy phrases, verbatim):
  1. "Orb's bandwidth estimation techniques" [P21]
  2. "login authentication" [P14]
  3. "the fixed network configurations" [P4] ("fixed network configurations and repeatable results")
  4. "a preliminary investigation" [P4]
  5. "a closed network environment" [P1]
  6. "The easy availability (free)" [P3]
  7. "room for improvement" [P35]
  8. "the adaptation of the encoded bitrate" (caption, Figure 5)
- Plain spots (deliberately plain or conversational):
  1. "Curiously, Orb appears to scale videos up" [P5] (a conversational adverb, not a hedge).
  2. "When the buffer progress drops below a threshold, Orb reduces the bitrate by half" [P35].
  3. "Orb doubles the bitrate, seen for the 500 and 1000 kbps bandwidth settings" (caption, Figure 9).
- Verbs:
  (a) What the study or authors do: studies, focuses, measure, evaluate, verified, varied, consider, concentrate, recorded, run.
  (b) What the data show: shows, suggests, appears, displays, means, seems.
  Four most typical, one quote each: "This project studies one such personal video streaming system" [P1]. "To measure the efficacy of Orb's bandwidth estimation" [P25]. "As Figure 3 shows, the bandwidths measured" [P25]. "Comparing the buffer progress in Figure 11 to the encoded bitrate in Figure 9 suggests" [P30].
- One-sentence fingerprint (five sentences a reader would most easily match to this author):
  1. "Orb uses a simple, but effective, brief bulk upload and download technique" [P5].
  2. "Curiously, Orb appears to scale videos up when the bandwidth is available" [P5].
  3. "This study considers only using a Web browser on the Client and leaves investigating the performance of a stand alone Orb Client for future work." [P8]
  4. "Orb then dynamically adapts the bitrate apparently based on the buffer progress when the video is playing." [P35]
  5. "The jump from 10 fps to 20 fps means the scaling levels are fairly coarse." (caption, Figure 4)
