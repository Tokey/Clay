# Anatomy: Silhouette - Identifying YouTube Video Flows from Encrypted Traffic (C-Conf-2018_yt-crawler)
## 1. Study type and thinking process
- Study type: system/implementation + measurement study (heuristic classifier, evaluated on a self-collected ground-truth trace set). NOSSDAV 2018 workshop paper, about 6 pages. No human participants.
- Research questions / goals (inferred, none stated as RQs): can ISPs identify video flows in real time from encrypted traffic using only flow "shape" (average payload size, data rate, request-delimited segment sizes), with no payload inspection, no SNI and no ML training?
- Motivation chain:
  - Context: video dominates mobile traffic ("around 50% of traffic volume", projected "11x by 2020") [P2].
  - ISPs respond with shaping or throttling (T-Mobile BingeOn at 1.5 Mb/s); smoothing could ease congestion without hurting quality [P3].
  - Problem: shaping needs real-time, accurate video identification; "Blindly pacing or throttling flows that may or may not be video can impair application performance" [P4].
  - Gap: DPI is easy to spoof, ineffective with encryption (about 70% of mobile traffic is TLS/SSL), ineffective when source unknown [P5-P7].
  - "This paper presents Silhouette": a payload-agnostic, training-free heuristic using 5-tuple flows, average payload size and data rate [P8].
  - Approach: derive YouTube streaming behaviour (progressive download vs HAS, uplink requests), detect Application Data Units (ADUs) from large uplink requests, apply threshold rules [P15-P46].
  - Findings: 660 sessions, 88% accuracy, lowest on low encoding rates; zero false positives among flows [P9, P59].
  - Implication: light-weight enough for ISP middle-boxes; future work on other providers and a Linux TC implementation [P61-P63].
- Design decisions with stated justification:
  - Use only transport-layer flow statistics | encrypted payloads defeat DPI | "making it payload-agnostic, effective for identifying video flow even when encrypted" [P1].
  - Avoid TCP sequence numbers | QUIC uses NACKs and multiplexing | "this is advantageous in the presence of QUIC which supports multiplexing" [P26].
  - Cover both HTTPS/TCP and QUIC/UDP | application-layer commonality | "the transport layer statistics should appear similar" [P16].
  - Lreq = 500 bytes | filters small uplink packets | "tuned from observing hundreds of YouTube video sessions" [P31].
  - Tv = 100 KB video ADU threshold | separate audio from video | "approximately 2 seconds of 240p video encoded at 400 kb/s" [P32].
  - Three ADUs needed for video | HTTP streaming makes three uplink requests | "HTTP streaming always has at least three uplink requests" [P40].
  - Third label "maybe" | some file transfers look like one big ADU | "it may be video, but it may not be" [P46].
  - No packet inter-arrival times | robustness across links | "it should be robust for all link types" [P61].
  - 66 trailers x 5 resolutions x 2 protocols | broad coverage | "To cover a range of typical video flows" [P52].
  - Clear history and restart browser each session | avoid caching | "In order to avoid possible browser caching" [P52].
- User study details: not applicable (no participants, no questionnaires). Testbed: Linux desktop (dual core i5-4460, 32 GB RAM, kernel 4.11.0-rc2), 150 Mb/s broadband via 802.11 a/b/g/n router at 2.4 GHz, Chrome v63.0.3239.84, tcpdump, custom Python script; "stats for nerds" enabled manually for validation [P51-P52]. Factors: 5 encodings x 2 protocols x 66 videos = 660 sessions.
- Analysis actually performed: descriptive only. CDFs of flow volume and duration for "googlevideo" vs "others" flows (Fig 2); counts of video/maybe/non-video per encoding and protocol (Table 3); accuracy per encoding (Fig 3); one worked example (Table 2). No inferential statistics. Order: single worked example (4.2), then ground-truth collection (5.1), SNI baseline (5.2), Silhouette results (5.3).
- Claim scoping and hedging: "Preliminary results" in the abstract; "should be effective regardless of provider" [P63]; results limited to YouTube and Chrome; accuracy reported as "near 90%"; no explicit limitations section. Hedging is by modals (should, may, likely, unlikely) rather than by caveat paragraphs.
## 2. Section-by-section move map
### Abstract - purpose
[P1] context-problem-solution-evidence in one paragraph: video dominates; encryption breaks DPI; "this paper presents X"; how it works; preliminary results | template: {Phenomenon} often {dominates}, forcing {actor} to {act}. Unfortunately, {obstacle}. As an alternative, this paper presents {System} - {adjectives} {method} suitable for {target}.
### 1 Introduction - purpose
[P2] context statistic: a traffic share with citations | template: {Topic} is the king of the hill [{n}], accounting for around {x}% of {measure}, and is projected to increase {k}x by {year} [{n}].
[P3] response and opportunity: what ISPs do, example, then "However" opportunity | template: As a response to {trend}, {actors} deploy {solution}. For example, {case}. However, given {property}, there is the potential to {benefit}.
[P4] need and problem: "But if ... is to be realized", current practice, lead-in to a list | template: But if {potential} is to be realized, {actors} need {requirement}. Currently, {practice}. However, {approach} has several drawbacks:
[P5] drawback 1 with run-in italic head "Easy to spoof." and cited evidence | template: {Drawback label}. {Author} et al. {past verb} {finding} [{n}].
[P6] drawback 2 "Ineffective with encryption." with statistic | template: {Drawback label}. {Cause} renders {method} ineffective. Unfortunately, {statistic} [{n}]. Thus, {consequence}.
[P7] drawback 3 "Ineffective when source unknown." | template: {Drawback label}. Many {systems} {do X}. If {condition}, it is unable to {Y}.
[P8] contribution: "This paper presents ..." with mechanism detail | template: This paper presents {System}, a {method} that uses only {inputs}, not needing to {avoid}. {System} {does steps}.
[P9] headline result | template: Evaluation of {System} with {N} {items} - {breakdown} - yields an accuracy of {x}%, with most of {errors} those with {cause}.
[P10] roadmap, one semicolon-joined sentence | template: The rest of the paper is organized as follows: Section {n} {verb}s {topic}; Section {n} {verb}s {topic}; and Section {n} {verb}s {topic}.
### 2 Related Work - purpose
[P11] field overview plus dismissal of two families (ML, DPI) | template: {Task} is not a new research area, spawning at least {n} {approaches} [{refs}]. Unfortunately, while promising, {approach} requires {cost}.
[P12] adjacent work, "For example" cited author in present tense, then "However ... Thus, although ... they do not address" | template: For example, {Author} et al. [{n}] {present verb} {what}. However, their method requires {cost}. Thus, although {credit}, they do not address {our problem}.
[P13] closest work, three-part critique with "However", "Also", "Lastly" | template: {Author} et al. [{n}] {present verb} {what}. However, their approach requires {cost}, making it ineffective for {case}. Also, since {reason}, {limit}.
[P14] treatment-based work, "However" limit with hedge | template: Other work has proposed {topic} [{refs}], where {desc}. However, their {part} is designed for {X} and may not be accurate for {Y}.
### 3 YouTube Video Streaming - purpose (background)
[P15] historical context sentence plus advantages of HTTP | template: For the past decade or so, most {actors} have used {tech}. {Tech} combines {A} and {B} with {C}.
[P16] two implementations, cited disagreement, then motivation sentence | template: While {Author} et al. [{n}] find {claim}, from the {layer} perspective, {expectation}. This motivates our search for {goal}.
[P17] taxonomy of two approaches, with resolutions in parentheses | template: {Service} supports two different approaches [{refs}]: {A} for {range} ({list}) and {B} for {range} ({list}).
[P18] phases of progressive downloading | template: For {mode}, each {unit} consists of two phases: {A} and {B}. In {A}, ...
[P19] HAS description | template: For {mode}, {objects} are split on the {side} into {parts}, each corresponding to {n} to {m} seconds.
[P20] shared behaviour, ends with "Therefore ... we expect to observe" | template: In both {A} and {B}, {behaviour}. Therefore, for {case}, we expect to observe {pattern}.
[P21] observed traffic pattern | template: The session is {adjective} and has {A} but mostly {B}. However, some {C} are larger than {n} bytes, and these precede {D}.
[P23] bridge to next section | template: Based on {behaviour described above}, {inference} - {System} leverages this in the next section.
### 4 Silhouette (4.1 Video Flow Identification, 4.2 Classification Example) - purpose
[P24] overview: "Inspired by our observations ... we propose", section map, code link in footnote | template: Inspired by our observations of {X} in Section {n}, we propose {System}, a {kind} method to {goal}.
[P25] ADU definition via observer narrative | template: When an {observer} sees a {packet} carrying {condition}, the observer makes a note of {action}. The sum of {A} is {B}.
[P26] 4.1.1 Feature Selection: run-in numbered subsubheading, features, contrast with prior ADU work | template: {System} uses {features} as major classification features. Unlike other {approaches} [{refs}], {System} does not require {X}.
[P27-P29] colon-led list of metrics with symbol and formula | template: {name} ({symbol}): {numerator} divided by {denominator}. {Justification} [{n}].
[P30] 4.1.2 Video Identification: pointer to algorithms and Table 1 | template: The {System} algorithm consists of two parts: {A} (Algorithm 1) and {B} (Algorithm 2). Table {n} summarizes {values}.
[P31] threshold rationale for Lreq | template: {System} uses {symbol} as a minimum threshold to filter out {X}. The {symbol} default threshold is {value}, tuned from {observation}.
[P32] Tv rationale (audio vs video) | template: {X} alone are often not sufficient to differentiate {A} from {B}. Thus, {System} uses {symbol} as a threshold for {Y}.
[P33-P35] remaining default thresholds with fractions of MTU | template: {System} uses {symbol} = {value} as the default {quantity} threshold for {class}.
[P36-P43] algorithm pseudocode blocks (extracted fragments).
[P40] decision rule: three numbered conditions | template: Only if the flow meets all three conditions is it classified as video: 1) {c1}, 2) {c2}, and 3) {c3}.
[P45] non-video rule | template: A flow is marked as non-video if any of the following three conditions is met: 1) ...; 2) ...; and 3) ...
[P46] "maybe" category with example | template: If a flow fails to be identified as either {A} or {B}, it is marked as {C}, since {reason}. Usually, {example}.
[P47-P48] 4.2 worked example: format IDs, validation by download, then reading Table 2 flow by flow | template: From Table {n}, even the single {session} opens {k} connections. {System} correctly identifies Flow #{n} as {class} without checking {X}.
### 5 Evaluation - purpose (5, 5.1, 5.2, 5.3)
[P49] evaluation plan as numbered list in a sentence | template: Building upon {example} from Section {n}, we conduct a {scale} evaluation of {System} by: 1) {step} (Section {n}), 2) {step}, and 3) {step}.
[P50] 5.1 ground-truth data and release of traces | template: In order to assess {System} more broadly, we gathered {data}. This provides the "ground truth" - {desc}. We have made these traces available online.
[P51] testbed hardware and software, present tense | template: Before {activity}, we setup a testbed to collect {data} from {hardware}. The computer {verb}s {software} for {purpose}.
[P52] stimuli, factors, validation, cache control | template: To cover a range of {X}, we stream all {n} {items} from {source}, with {k} {factors} ({levels}) - in total {N} {sessions}.
[P53] 5.2 SNI baseline definition | template: The {technique} can be used to infer {X}, a method used by {actors} [{n}].
[P54] surprising count | template: Although our scripts initiated only {n} {sessions}, they spawned over {m} flows.
[P56] Figure 2 introduction, categories, panels, axis note | template: Figure {n} shows {chart} for {data} grouped into two categories: {A} are marked as "{a}", and the rest are marked as "{b}".
[P57] reading Figure 2(a)/(b): finding, caveat, implication | template: Based on {measure} (Figure {n}(a)), not all {X} carry {Y} - {threshold}. While {A}, unfortunately by itself {A} is a poor feature for {task}.
[P58] one-sentence paragraph summary | template: In summary, {X} alone are ineffective for {task}.
[P59] 5.3 headline claim of zero false positives (Table 3 and Figure 3 discussion sit in caption blocks) | template: Although {complication}, {System} does not classify any {X} as {Y} - i.e., {System} has a zero false positive rate.
### 6 Conclusions - purpose
[P60] importance sentence | template: {Accurate task} is becoming increasingly important given {A} and {B}.
[P61] restatement of method and four virtues, with Since/Moreover/because | template: This paper presents {System}, a {kind}. {System} classifies based only on {X}, making it suitable for {Y}. Since {Z}, it is effective even for {W}.
[P62] results restatement | template: Evaluation with a "{name}" dataset of {N} {items} covering {range} shows {metric} near {x}% and closer to {y}% for {subset}.
[P63] generalization plus future work as "future work includes" | template: While {System} should be effective regardless of {X}, future work includes {A}. Future work also includes {B}.
## 3. Signature phrasing (verbatim)
Section openers
- "Video traffic is the king of the hill [10]" [P2]
- "This paper presents Silhouette ,1 a video classification method that uses only the transport layer flow characteristics" [P8]
- "Identifying video flows amid encrypted traffic is not a new research area" [P11]
- "For the past decade or so, most content providers have used HTTP for video streaming." [P15]
- "Inspired by our observations of YouTube video streaming in Section 3, we propose Silhouette" [P24]
- "In order to assess Silhouette more broadly, we gathered traces from 66 YouTube videos, repeatedly streamed over a range of encodings and protocols." [P50]
- "Accurate, real-time classification of encrypted video is becoming increasingly important given the dominance of HTTP-streaming video" [P60]
Paragraph openers
- "As a response to the deluge of video, mobile Internet service providers deploy traffic shaping or policing solutions" [P3]
- "But if such video shaping potential is to be realized, ISPs need real-time, accurate identification of video traffic." [P4]
- "Other research has focused on measuring video QoE for encrypted traffic by passively monitoring the network" [P12]
- "Reed et al. [16] identify specific Netflix videos using only the information provided by TCP/IP headers." [P13]
- "Before streaming, we setup a testbed to collect packet level traces from a Linux desktop" [P51]
- "To cover a range of typical video flows, we stream all 66 videos from the “2018 Movie Trailers” YouTube play list" [P52]
Transitions
- "Unfortunately, while promising, ML techniques require a priori training" [P11]
- "Thus, unless video end points are unencrypted or are terminated at ISP proxies, payload-based identification alone will fail." [P6]
- "Therefore, for HTTP YouTube streaming, we expect to observe multiple HTTP requests in the uplink direction." [P20]
- "Lastly, ISPs typically do not need to know the exact video content for treatment" [P13]
- "Moreover, because Silhouette does not classify based on packet inter-arrival times, it should be robust for all link types." [P61]
- "In summary, SNIs alone are ineffective for differentiating video/non-video flows." [P58]
Introducing figures/tables
- "Figure 2 shows a cumulative distribution function (CDF) for flow level statistics grouped into two categories" [P56]
- "Note that for both graphs, the x-axis is in logscale." [P56]
- "Table 1 summarizes the default threshold values used by Silhouette ." [P30]
- "Based on the flow volume (Figure 2(a)), not all flows with an SNI of r*—sn*.googlevide.com carry video content" [P57]
- "A key aspect of Silhouette is identifying Application Data Units (ADUs) (i.e., a video segment), depicted in Figure 1." [P25]
- "From Table 2, even the single video streaming session opens 24 connections." [P48]
- "Table 3 summarizes the Silhouette classification results for our ground truth dataset." [caption block, Table 3 text]
Reporting results and numbers
- "yields an accuracy of 88%, with most of the unidentified videos those with low encoding rates." [P9]
- "Although our scripts initiated only 660 streaming sessions, they spawned over 15,000 flows." [P54]
- "Silhouette does not classify any flows outside of SNI r*—sn-*.googlevideo.com as video" [P59]
- "i.e., Silhouette has a zero false positive rate." [P59]
- "shows classification accuracy near 90% and closer to 100% for high-definition videos." [P62]
- "Silhouette accuracy is lowest for HTTPS/TCP 240p video (24%) where 39 out of the 66 videos are marked as maybe." [caption block, Figure 3 text]
Statistical reporting
- "The overall accuracy for Silhouette is 87.9%, and for video qualities over 480p, accuracy reaches 95%." [caption block, Figure 3 text]
- "flows with a payload less than 1 MB are unlikely to be video" [P57]
- (no tests, CIs or SDs appear; only percentages and counts)
Describing the system
- "Silhouette uses only flow statistics (i.e., “shape”) for video identification making it payload-agnostic" [P1]
- "Silhouette delimits flows with the classic 5-tuple" [P8]
- "Only if the flow meets all three conditions is it classified as video" [P40]
- "If a flow fails to be identified as either video or non-video, it is marked as maybe" [P46]
- "Silhouette is light-weight – it does not require any high-CPU intensive processing" [P61]
Procedure/hardware
- "A custom Python script automatically plays each video through the Chrome browser, using tcpdump to collect full packet traces." [P51]
- "The computer uses Google Chrome (v63.0.3239.84) for streaming." [P51]
- "In order to avoid possible browser caching, we clear all history data after every session and restart the browser." [P52]
- "We manually enable the “stats for nerds” option in the YouTube player for each session" [P52]
Citing prior work
- "Li et al. [12] developed a library that exposed traffic classification policies" [P5]
- "Dimopoulos et al. [5] infer stalling, average video quality and quality variations by observing network statistics." [P12]
- "While Bhat et al. [2] find QUIC does not necessarily improve performance over TCP-based streaming" [P16]
- "Our previous measurement study showed that only flows with SNIs like r*—sn*.googlevideo.com carry video content [10]." [P56]
Hedging/limiting
- "the large uplink requests are likely video retrieval requests for the next video segments" [P23]
- "may not be accurate for modern video traffic which predominantly streams over HTTP" [P14]
- "Preliminary results with pre-classified YouTube traffic shows the promise of the Silhouette approach" [P1]
Limitations
- (no limitations section; the nearest is) "While Silhouette should be effective regardless of provider (e.g., Netflix versus YouTube)" [P63]
Future work
- "future work includes evaluation over more content providers." [P63]
- "Future work also includes a real-time implementation using a Linux Traffic Control (TC) service" [P63]
Conclusion closers
- "making it suitable for ISP middle-boxes that need to classify and then treat video flows." [P61]
Abstract sentences
- "Unfortunately, the increasing use of end-to-end encryption (e.g., TSL/SSL) makes it difficult to identify video flows even with deep packet inspection." [P1]
- "As an alternative, this paper presents Silhouette – a real-time, lightweight video classification method suitable for ISP middle-boxes." [P1]
## 4. Figures and tables
- Figure 1 | 4.1 | scatter of packets over first 20 s of a QUIC session | x elapsed capture time, y transport payload size, red plus = downlink, blue circle = uplink | "YouTube Streaming with QUIC (Alpha Trailer)", noun phrase, no final period | "depicted in Figure 1" [P25]; encoding details are in the paragraph beside it | referenced in 4.1 before the first ADU definition ends; figure placed near it
- Table 1 | 4.1.2 | parameter table | threshold symbol, default value, meaning (e.g., "segment length threshold for video ADU") | "Thresholds used in Algorithms 1 and 2", fragment, no period | "Table 1 summarizes the default threshold values used by Silhouette ." [P30] | right after first reference
- Table 2 | 4.2 | per-flow table of one session | flow number, SNI, volume, duration, Silhouette label | "Sample Results of Silhouette", no period | "From Table 2, even the single video streaming session opens 24 connections." [P48] | text before table
- Figure 2 | 5.2 | two-panel CDF, (a) flow volume (b) flow duration | "googlevideo" vs "others" flows, log x-axis | "Flow Statistics in “Ground Truth” Data Set", no period | "Figure 2 shows a cumulative distribution function (CDF)..." [P56] | immediately after first reference, same column
- Table 3 | 5.3 | results table | rows = encodings (240p-1080p, All), column groups = HTTPS/TCP and QUIC/UDP, cells video/maybe/non-video/% | "Video Detection Results", no period | "Table 3 summarizes the Silhouette classification results" (caption block) | table follows the paragraph
- Figure 3 | 5.3 | accuracy chart | x video encoding, y accuracy percent, series per protocol | "Silhouette Accuracy", no period | "Figure 3 depicts the accuracy of Silhouette for the ground-truth dataset" (caption block) | follows reading
- Algorithm 1 and 2 | 4.1.2 | pseudocode boxes with variable lists, line numbers, comments marked with a triangle | text cites "Line 8 in Algorithm 1" [P31], "Line 19 in Algorithm 2" [P45]
- Note: the extraction places long explanatory paragraphs under Figure 1, Table 2/3 and Figure 3 captions; the extractor numbering of "Table 3 shows an example" is actually the Table 2 text. Captions themselves are short.
## 5. Numbers, units and statistics conventions
- Units: spaced, SI-style with slashes: "1.5 Mb/s", "192 kb/s", "500 bytes", "100 KB", "24 f/s", "150 Mb/s", "2.4 GHz", "32 GB RAM". Time "20 seconds", "2 to 10 seconds", "159 second long". Resolutions unspaced "1080p".
- Percentages with % sign, no space: "around 50%", "nearly 70%", "88%", "87.9%", "95%", "24%".
- Counts given as numerals: "660 video traces", "66 video clips", "15,000 flows", "24 connections". "39 out of the 66 videos". Small numbers in lists use numerals ("at least 3 video ADUs", "three conditions" in words).
- Multiplication shown as "11x"; factors written "66 ... x five ... x two" via enumerated parentheses.
- Version strings in parentheses: "Google Chrome (v63.0.3239.84)".
- Symbols for parameters: "Lreq", "Tv", "Lv = 900 bytes", "Rv = 300 kb/s", "Ra = 192 kb/s".
- No SD, CI, p-value, test statistic, or effect size appears. Accuracy is the only evaluation metric plus "zero false positive rate".
- Significance wording: none; magnitude words are "near 90%", "closer to 100%", "lowest", "reaches 95%".
- Rounding: mixed; "88%" in intro and "87.9%" in the figure text; "near 90%" in the conclusion.
## 6. Notable absences
- No explicit research questions or numbered contribution list; contribution is one sentence "This paper presents Silhouette".
- No limitations section or limitation paragraph; no threats to validity.
- No inferential statistics, no confidence intervals, no repeated trials variance.
- No comparison to a baseline classifier except SNI-based analysis; no ML comparison numbers.
- No discussion section; results go directly to conclusions.
- No human participants, QoE ratings or questionnaires.
- No first-person-plural claim of "our study" language in results; "we" appears in method actions only (gathered, stream, clear).
- No acknowledgement of misclassified-flow analysis beyond the maybe explanation.
- No definition of "accuracy" in the body text.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a phenomenon plus "forcing" an actor to act, then a sentence beginning "Unfortunately,", then "As an alternative, this paper presents X -" with a dash.
2. State context with a cited statistic in the first sentence of the introduction ("around 50% of traffic volume", citation bracket).
3. Use "But if ... is to be realized, ..." to turn from opportunity to need.
4. List drawbacks of prior art as run-in bold or italic labels ("Easy to spoof." "Ineffective with encryption.") each followed by two to three sentences.
5. State the contribution as "This paper presents {System}, a {method} that uses only ..." then headline numbers in the next paragraph with an em dash breakdown.
6. End the introduction with one semicolon-joined roadmap sentence beginning "The rest of the paper is organized as follows:".
7. In related work, give each cited author a present-tense verb ("identify", "infer"), then critique with "However, their approach requires ..." and close with "Thus, although ... they do not address ...".
8. Justify each design constant in the sentence that introduces it ("tuned from observing hundreds of YouTube video sessions").
9. Define terms in-line with "(i.e., ...)" and give examples with "(e.g., ...)"; use parentheses heavily.
10. Introduce a figure with "Figure N shows {chart type} for {data}", then explain axes and groups, then add "Note that ...".
11. Caption figures and tables with short Title Case noun phrases and no final period.
12. Close with a "Conclusions" section of four paragraphs: importance, method restatement with virtues, evidence sentence, then "future work includes ..." for both generalization and deployment.
