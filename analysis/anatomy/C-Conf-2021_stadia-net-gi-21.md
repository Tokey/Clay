# Anatomy: A First Look at the Network Turbulence for Google Stadia Cloud-based Game Streaming (C-Conf-2021_stadia-net-gi-21)
## 1. Study type and thinking process
- Study type: measurement study (network traffic traces; no human participants)
- Research questions / goals (inferred; none stated as RQs): (1) Does Stadia turbulence (bitrate, packet size, inter-packet time) vary by game? (2) How does Stadia respond to restricted capacity, packet loss and added delay? (3) How does Stadia compare with OnLive, traditional network games, YouTube and Zoom? Stated goal: "This paper provides a first look at the network traffic for Google Stadia" [P5].
- Motivation chain:
  - Context: cloud computing plus high-capacity networks bring cloud-based game systems; market "to triple in revenue" [P2].
  - Difference from traditional games: server runs engine and streams video; client is lightweight [P3].
  - Trade-off: advantages (unified targets, no install, anti-piracy) vs. more traffic and added round-trip latency [P4].
  - Problem: engineers must understand network load to provision networks [P5].
  - Gap: network studies of traditional games, video and OnLive exist, but none on Stadia [Abstract, P6].
  - This paper: first published analysis of Stadia traffic, with comparisons, using two testbeds [P6].
  - Findings: much more capacity needed; resilient to loss; terminates on small delay or capacity degradation [P7, P46].
  - Implications: results help planning, classification and treatment of cloud-based game traffic [P49].
- Design decisions with stated justification:
  - Ten games | to see whether turbulence varies by game | "In order to ascertain if turbulence for Stadia varies by game, we selected a sample of ten games." [P15]
  - Only games free with Stadia Pro and available Sept 2020 | practical restriction | "we further restricted our choices to those that were freely available with the Stadia Pro subscription" [P15]
  - Two testbeds, two coasts | generalization | "The use of two testbeds provides some confidence that the results generalize" [P23]
  - 3 minutes of play | pilots | "Pilot studies determined 3 minutes of gameplay provided for the full range of observed network behaviors." [P24]
  - Scripted scenario per game | represent core gameplay | "a scenario was selected to represent core game play" [P24]
  - Trim loading and menus | only gameplay counts | "loading, menus, etc. are not included" [P28]
  - Downstream only after first look | upstream ~50x lower | "we subsequently only analyze the downstream, unless noted otherwise" [P33]
  - OnLive as longitudinal baseline | "state of the art" a decade ago | "can provide for a longitudinal comparison" [P42]
  - YouTube and Zoom from same PC and browser | comparable client | "The same PC client and Chrome Browser that ran our Stadia client streamed a 4k YouTube video." [P45]
- User study details: not applicable (no participants, no questionnaires; one player-scripted session per game and condition, no counterbalancing, no exclusions reported). Hardware: Testbed 1 Intel i7 eight-core 2.0 GHz, 64 GB RAM, router mini-PC (Celeron J3455) with tc and Wireshark; Testbed 2 Intel i5 four-core 3.0 GHz, 8 GB RAM, Clumsy, Wireshark. Network conditions: capacity restriction, random packet loss (up to 20%), added delay (Table I parameters, not in text).
- Analysis actually performed: descriptive only. Boxplots of per-second bitrate by game (Fig. 2); CDFs of bitrate, packet size and inter-packet time, downstream vs upstream (Fig. 3); CDFs under restricted capacity, loss and delay (Figs. 4-6); median comparison with OnLive and Unreal Tournament (Fig. 7, Table II); bitrate over time vs YouTube and Zoom (Fig. 8). No inferential tests, no p-values, no effect sizes. Order: baseline turbulence, perturbations, comparisons, observations.
- Claims scoping and hedging: "first look", "To the best of our knowledge"; visual judgments ("Visually, there is considerable variance"); "appears to", "seems"; sampled games and two sites; "results omitted due to space constraints". Causes proposed with "probably" and "perhaps expected".
## 2. Section-by-section move map
### Abstract - purpose: gap, contribution, results in three sentences
[P1] gap: "While there have been ... but none on Google's Stadia" | template: While there have been {prior studies}, there is less work on {topic} and none on {system}.
[P1] contribution: "This paper presents experiments that provide a first look" | template: This paper presents experiments that provide a first look - {methods}, and comparing the results to {baselines}.
[P1] results: "Results indicate Stadia, unlike ..." | template: Results indicate {system}, unlike {baseline}, {finding}, similar to but still significantly different than {other}.
### I Introduction - purpose: motivate network measurement of cloud gaming
[P2] context: market growth with industry names and dollar figures | template: The growth in {A} coupled with {B} has brought the potential for {C}.
[P3] definition: how cloud gaming differs from traditional games | template: {X} differs from {Y} in that {clients do not ...}. Instead, only {server} handles ...
[P4] pros and cons | template: The {architecture} offers advantages over {Y} since {...}. The disadvantages are {...}.
[P5] need and gap: provisioning, prior work with citations, "This paper provides a first look" | template: In order to {goal}, it is important for {actor} to understand {X}.
[P6] contribution: testbeds, term "turbulence" footnoted, first-publication claim | template: Using {N} custom measurement testbeds, we investigate {X} ({definition}), or {term}.
[P7] findings preview and usefulness | template: Analysis of the results shows {finding}. The results should be a useful beginning to {goal}.
[P8] roadmap, one sentence, semicolon-joined | template: Section II provides {X}; Section III describes {Y}; Section IV analyzes {Z}; and Section V summarizes {W}.
### II Background and Related Work - purpose: history of game streaming and Stadia description
[P9] early research, past tense | template: Early research in {area} proposed {X} [n] and detailed {Y} [n].
[P10] first commercial effort | template: An early commercial effort in {area} was {company} which {did X} in {year} [n], but {limitation}.
[P11] open source and commercial services, footnotes | template: {System} [n] provided {X}, and was used to study {Y} [n].
[P12] current services, present tense, "not yet mainstream" | template: Current established {services} of note include {list}.
[P13] Stadia facts: release, resolution, requirements | template: {System} was released in {date}, advertised to support {capability} [n].
### III Methodology - purpose: games, testbeds, experiments
[P14] roadmap with subsection pointers in past tense | template: To measure {X}, we selected {A} (Section III-A), setup {B} (Section III-B), gathered {C}, and analyzed {D}.
#### III-A Game Selection
[P15] sample rationale, inclusion limits, numbered list with developer, year, genre | template: {N}) {Title} ({Developer}, {year}) - a {genre} game.
#### III-B Measurement Testbeds
[P16] Testbed 1 hardware, tools (tc, Wireshark) | template: The {device} hardware is a {CPU} with {RAM}.
[P17] ISP and baseline throughput via M-Lab | template: As a baseline measure of throughput, {tool} consistently shows {numbers}.
[P18] location, ICMP ping times, date | template: Testbed 1 is located {place}. ICMP ping times ... had no packet loss, a mean and median of {x ms}.
[P19-P22] Testbed 2 hardware, network, ISP, location, ping | template: Testbed 2 has a PC running {OS}, launching Stadia via {browser}.
[P23] generalization claim, server locations | template: The use of {two} testbeds provides some confidence that the results generalize.
#### III-C Experiments
[P24] pilot-based duration, scenario per game | template: Pilot studies determined {X} provided for {Y}.
[P25-P28] scenario list with two-letter codes; trimming statement | template: {Code} {Game}: The player {does X}.
[P29] measures list | template: Network performance measures were extracted from the traces, including: {A} ({unit}), {B} ({unit}), and {C} ({unit}).
### IV Analysis - purpose: results
[P30] roadmap with numbered list | template: This section analyzes: 1) {A} (Section IV-A), 2) {B}, and 3) {C}.
#### IV-A Turbulence
[P31] protocol and analysis method | template: Our traces show {system} uses {protocol}. To assess {X}, we analyze {A}, {B} and {C}.
[P32] Fig. 2 reading: box definition, outliers, visual variance, ranges (figure introduction sits in caption text) | template: Visually, there is considerable variance in {X} both within and across {Y}, with {numbers}.
[P33] scoping decision on downstream only | template: Given that {A} are about {50x} higher than {B}, we subsequently only analyze {A}.
(Fig. 3 narrative lives in the extracted caption text: median, skew, packet size shares, inter-packet times.)
#### IV-B Network Perturbations
[P34] purpose | template: We explore {system} performance under degraded network conditions: {A}, {B} and {C}.
[P35] restricted capacity, Fig. 4 | template: Figure N shows {Y} when {Z}. From the figure, {finding}.
[P36-P39] packet loss with context sentence, Fig. 5 | template: {Cause} typically result in {effect}. Figure 5 shows performance when {setup}.
[P40] added delay, proximity caveat; Fig. 6 and Table I in caption text | template: As evidenced by {baseline}, our testbeds have {property}, but other networks may have {Y}.
#### IV-C Comparison
[P41] purpose | template: In order to put {X} in context, this section compares {A} to {B} and to {related applications}.
[P42] 1) OnLive, Fig. 7, ratios | template: From the graphs, {A} uses considerably more {X} than {B}; {A}'s median is about {N} times that of {B}.
[P43-P44] 2) traditional games, Table II, ratios, explanation, implication | template: Thus, any switch to {A} from {B} must plan for {consequence}.
[P45] 3) YouTube and Zoom, Fig. 8 | template: Since {A} has similarities to {B}, we compare {A} to {C} and {D}.
#### IV-D Observations
[P46] session termination, quote of Stadia message, interpretation | template: This seems a deliberate choice by {actor} - rather than {X}, {system} {does Y}.
[P47] resilience to loss | template: Note, however, that {system} is extremely resilient to {X}.
### V Conclusion - purpose: recap, findings, future work
[P48] importance, paper summary | template: A detailed understanding of {X} can help plan and design {Y}.
[P49] findings and use | template: Analysis of the results shows {A} has far more {X} than {Y}.
[P50] future work, two options plus models | template: Future work can include {A}, or, {B}.
## 3. Signature phrasing (verbatim)
Section openers
- "The growth in cloud computing coupled with high-capacity networks has brought the potential for cloud-based game systems." [P2]
- "Early research in game streaming proposed a thin-client system that streamed games as video [8]" [P9]
- "We explore Stadia performance under degraded network conditions: reduced network capacities, packet losses and added delays." [P34]
- "A detailed understanding of emerging cloud-based game system traffic can help plan and design systems and networks that support them." [P48]
Paragraph openers
- "Cloud-based game streaming differs from traditional games in that game clients do not run full versions of the game engine." [P3]
- "Our traces show Stadia uses UDP for both downstream and upstream game traffic." [P31]
- "Testbed 1 is located Sunnyvale, CA, USA." [P18]
- "Analysis of the results shows Stadia has far more downstream turbulence than upstream" [P49]
Transitions
- "In addition, we compare Stadia turbulence to traditional network games, previous game streaming services, and streaming video." [P6]
- "Subsequently, the same PC client was used in a 2-person Zoom videoconference session." [P45]
- "Thus, any switch to cloud-based games from traditional network games must plan for a significant increase" [P44]
- "Note, however, that Stadia is extremely resilient to loss" [P47]
- "Similarly, Stadia terminates when a bulk-download competes on our client with restricted capacity" [P46]
Introducing figures/tables
- "Figure 2 shows downstream bitrate distributions on the y-axis (computed every second) for each game under test" [caption text]
- "Figure 4 shows bitrates when the bottleneck capacity is restricted." [P35]
- "Figure 5 shows performance when our testbed randomly drops IP packets." [P36]
- "Figure 7 compares the bitrate CDFs for Unreal Tournament" [P42]
- "Table II provides a comparison of network turbulence for Stadia compared with traditional games." [caption text]
- "Figure 1 depicts the general setup for our measurement testbeds." [caption text]
Reporting results and numbers
- "Stadia's median is about 3.5 times that of OnLive, and Stadia's peak is about 5 times that of OnLive." [P42]
- "with 8x greater bitrates, 50% larger packets, and 45x more frequent packets" [P44]
- "The median downstream bitrate is about 25 Mb/s and the median upstream bitrate is about 0.5 Mb/s, about 50x lower." [caption text]
- "with most either 1232 bytes (71% of all packets) or 1228 bytes (24% of all packets)" [caption text]
- "Stadia clearly has the highest sustained bitrate, about 5x higher than the average YouTube bitrate of 4.1 Mb/s." [caption text]
Statistical reporting
- "Points higher or lower than 1.4 x the inter-quartile range are outliers, depicted by the circles." [P32]
- "Visually, there is considerable variance in bitrates both within and across games" [P32]
- "The whiskers span from the minimum to the maximum non-outlier." [P32]
- "a mean and median of 11 ms and a min-max range of [8 ms, 25 ms]" [P18]
Describing the game/system
- "Instead, only the cloud-based server handles the game engine logic" [P3]
- "Google Stadia was released in November 2019, advertised to support cloud-based streaming of games at up to 4K resolution and 60 frames per second." [P13]
- "Stadia's network requirements specify a minimum Internet connection capacity of 10 Mb/s" [P13]
Procedure/hardware
- "The PC hardware is an Intel i7 eight-core CPU @ 2.0 GHz with 64 GB RAM with a Gb/s Ethernet NIC." [P16]
- "The router also runs Wireshark10 to gather Stadia network traces." [P16]
- "The Wireshark traces are trimmed to 3 minutes of the core gameplay" [P28]
Citing prior work
- "Researchers studied both Gaikai [13] and OnLive [14], providing data and traffic models." [P11]
- "GeForce Now has been studied by researchers [15]." [P12]
- "For traditional network games, many popular games [2], [3], [4] have been characterized and modeled" [P5]
Hedging/limiting
- "Stadia traffic is resilient to loss and added delay, but the service appears to detect even small degradation's" [P7]
- "This seems a deliberate choice by Google" [P46]
- "This is perhaps expected given that" [caption text]
- "probably small due to being either acks or user input information" [caption text]
Limitations
- "(results omitted due to space constraints)" [P46]
- "other networks may have significantly higher client-server network latency" [P40]
- "To the best of our knowledge, this is the first published analysis of Stadia network traffic." [P6]
Future work
- "Future work can include testing additional Stadia games, or, testing Stadia in the presence of competing traffic." [P50]
- "models for traffic turbulence as well as protocol-level details could be derived" [P50]
Conclusion closers
- "The results can be used to help plan for support, classification and treatment of cloud-based game traffic." [P49]
Abstract sentences
- "This paper presents experiments that provide a first look" [P1]
- "there is less work measuring cloud-based game streaming traffic and none on Google's Stadia" [P1]
- "Results indicate Stadia, unlike traditional network game systems, rapidly sends large packets downstream and small packets upstream" [P1]
## 4. Figures and tables
- Fig. 1 | III-B | testbed diagram | network components | fragment, no final period ("Measurement testbed") | "Figure 1 depicts the general setup for our measurement testbeds." | text first, figure after in same column
- Table I | III-C (near Fig. 2) | parameter table | experimental parameters | fragment, no period ("Parameters") | "Table I provides the full list of experimental parameters." | after first reference
- Fig. 2 | IV-A | boxplots | game on x, per-second downstream bitrate on y | fragment with final period ("Downstream game bitrates.") | "Figure 2 shows downstream bitrate distributions on the y-axis" | after reference
- Fig. 3 | IV-A | three CDF panels (a-c) | bitrate, packet size, inter-packet time, downstream vs upstream | fragment with parenthetical, final period | "Figure 3a shows cumulative distribution functions (CDFs)" | after reference; sub-panels captioned "(a) CDFs of bitrates."
- Table II | IV-C | table of medians | Destiny on Stadia vs UT: bitrate, packet size, inter-packet time | fragment, no period ("Turbulence for Network Games (medians)") | "Table II provides a comparison of network turbulence" | after reference
- Fig. 4 | IV-B | CDF lines | bitrate under restricted capacity | "Restricted capacity." | "Figure 4 shows bitrates when the bottleneck capacity is restricted." | after reference
- Fig. 5 | IV-B | CDFs a-c | bitrate, size, inter-packet time by loss rate | "Induced packet loss." | "Figure 5 shows performance when our testbed randomly drops IP packets." | after reference
- Fig. 6 | IV-B | trendlines | added delay, one line per session | "Added delay." | "Figure 6 shows performance with added round-trip delay" | after reference
- Fig. 7 | IV-C | bitrate CDFs | Stadia Destiny vs OnLive UT | "Bitrates for Stadia versus OnLive." | "Figure 7 compares the bitrate CDFs" | after reference
- Fig. 8 | IV-C | bitrate over time | Stadia, YouTube, Zoom | "Downstream bitrates for Stadia, YouTube and Zoom." | "Figure 8 depicts the results." | after reference
- Captions are 2-9 word noun-phrase fragments; most end with a period (Figs. 2-8), Fig. 1 and tables do not; "Fig. N:" and "TABLE N:" labels (IEEE).
## 5. Numbers, units and statistics conventions
- Units spaced: "11 ms", "10 Mb/s", "3.5 times", "100 bytes"; "Gb/s" and "Mb/s" for rates; "3 minutes", "30 milliseconds" once in a caption; "GHz", "GB" spaced (with one "3.0GHz" slip).
- Ratios as "50x", "8x", "350x" without space; also "about 3.5 times", "50% larger".
- Percentages unspaced: "71% of all packets", "99.4%", "20%".
- Ranges bracketed: "[8 ms, 25 ms]"; intervals "min-max range".
- Means/medians in prose: "a mean of 28 ms", "median less than 0.2 ms, and 85% less than 0.3 ms"; no SDs, CIs or inferential tests.
- Hedged magnitude words: "about", "nearly all", "considerable".
- Significance wording is non-statistical: "significantly more network capacity", "significantly different than video"; no tests behind it.
- Sample counts: "ten games" in prose, "10 games" in conclusion; "3 minutes" digits.
- Dates in words: "March 2020", "September 2020", "November 2019".
- Money: "USD $585 million", "$4.8 billion by 2023".
## 6. Notable absences (things this paper never does)
- No statistical tests, p-values, effect sizes, SDs or CIs.
- No human participants, questionnaire, QoE or user experience measure.
- No numbered research questions or contribution list.
- No separate Discussion or Limitations section (a short "Observations" section instead).
- No explicit statement of threats to validity beyond testbed generalization.
- No figure of the game screens.
- Repeated runs per condition are not reported; no replication counts.
- No acknowledgments of data availability in the text.
- Few "we" statements in results; no "our results show".
## 7. The 12 most specific rules an imitator must follow
1. Open with a gap-style abstract of exactly three sentences: "While there have been ... less work ... and none on {system}."
2. State novelty with a hedge: "To the best of our knowledge, this is the first published analysis of ..."
3. Coin and footnote a term (here "turbulence") and define it in parentheses at first use.
4. End the introduction with a one-sentence semicolon-joined roadmap: "Section II provides ...; Section III describes ...; and Section V summarizes ..."
5. Number sections with Roman numerals and lettered subsections; open each with a roadmap sentence listing subsections.
6. Introduce every figure with "Figure N shows {variable} when {condition}." followed by "From the figure, {finding}."
7. Report comparisons as ratios against a baseline ("about 3.5 times", "8x greater", "50% larger") rather than with tests.
8. Use "Visually," to qualify chart readings and "about" before approximate numbers.
9. Describe hardware in flat present-tense sentences: "The PC hardware is an Intel i7 ... with 64 GB RAM."
10. Use fragment captions of two to nine words ("Restricted capacity.", "Added delay.").
11. Explain odd results with hedged cause: "This seems a deliberate choice by Google", "probably small due to".
12. Close with "Analysis of the results shows ...", a use sentence ("The results can be used to help plan ..."), and a future-work sentence "Future work can include ...".
