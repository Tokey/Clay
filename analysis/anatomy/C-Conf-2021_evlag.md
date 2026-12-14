# Anatomy: EvLag - A Tool for Monitoring and Lagging Linux Input Devices (C-Conf-2021_evlag)
## 1. Study type and thinking process
- Study type: tool/demo (system/implementation) with a small measurement study (high-speed camera latency measurement) and a pointer to a prior user study.
- Research questions / goals (inferred; none stated as RQs): (1) provide a way to add a fixed amount of latency to any Linux input device regardless of application; (2) show it adds the expected latency with low overhead; (3) show it was usable in a real user study; (4) provide log parsing utilities and a demo VM. Goal sentence: "this paper presents EvLag, a tool for adding latency to user input devices in Linux." [P1]
- Motivation chain:
  - Context: real-time games depend on time-sensitive actions; small latencies hurt play and QoE [P2].
  - Problem: user studies of latency must each write their own code to add latency, per game, language and engine [P4].
  - Gap: custom code cannot be used on closed-source commercial games; network emulators (netem) add delay after the client acts on input [P4].
  - "This paper": EvLag, a stand-alone Linux program that adds latency per device between devices and the OS [P23, P68].
  - Approach: evdev + libevdev, reader thread, writer thread, FIFO queue, real-time-clock tick thread [P28-P33].
  - Key findings: 0 ms condition about equals baseline (minimal overhead); 10 and 50 ms follow the expected latency [Fig 2 caption]; used in a 43-participant CS:GO study with a linear fit (R2 0.98) [P62-P63].
  - Implications: studies of commercial games become possible; future work extends to Windows/Mac/mobile [P70].
- Design decisions with their stated justification:
  - Intercept at the input-device level, not in the game | works for closed-source software | "regardless of the application being run, enabling user studies for systems and software that cannot be modified" [P1]
  - Use evdev via libevdev in user space | no kernel modules needed | "everything runs in user-space through libevdev and uinput" [P35]
  - Separate reader and writer thread per device with a FIFO queue | add the delay and release at the right time | "The writer thread pulls input events out of the FIFO queue at the appropriate time" [P32]
  - Tick thread driven by /dev/rtc read() | high-frequency polling without CPU load | "allows for high frequency polling without being CPU bound" [P33]
  - Polling rate 8192 Hz in evaluation | (no reason given) | "All EvLag conditions used a polling rate of 8192 Hz." [P60]
  - Include a 0 ms EvLag condition | isolate overhead | "The 0 ms condition is to ascertain the latency overhead for EvLag." [P60]
  - Log all events to CSV, one file per device | post-study analysis | "Logging input events to a file, one file per device." [P24]
  - Provide EvParse and EvDetect | raw output is hard to read; device numbers change | "Since the EvLag raw output can be difficult to understand" [P47]
  - Provide demo VM | let readers see the tool without setup | [P66]
  - Open-source GPL license, public repo | reuse and extension | "Since EvLag is open source, interested researchers could add such features" [P70]
- If a user study: the paper itself runs none (reports one by reference [15]). Prior study details given: low latency (under 100 ms), competitive FPS players, CS:GO scripted rounds with restricted weapons, 11 identical laptops, 43 participants tested in homes, keyboard and mouse both lagged [P61-P62]. DV: score = 2 x kills + assists over 4 minutes; shots fired from left-click counts in EvLag logs [Fig 3 caption]. IVs/levels, counterbalancing, compensation, questionnaires: absent.
- Measurement setup (the only experiment here): Gigabyte Aero 15 laptop, Logitech G502 mouse (1 kHz), Ubuntu 20.04, kernel 5.4, 240 Hz screen; Casio EX-ZR100 camera at 1000 f/s; frame count between click and visible output; conditions base, 0, 10, 50 ms; 10 repetitions each [P58-P60].
- Analysis actually performed: mean +- standard deviation of camera-measured latency per condition (Fig 2); per-latency mean score with 95% CI and linear regression (Fig 3); order: setup, method, conditions, then (prior study) setup then regression take-away.
- How claims are scoped, generalized and hedged: "suggesting it has minimal observable overhead" (Fig 2 caption); "We are not aware of any other tools" [P10]; "some care may be needed" [P54]; limits stated as "EvLag is limited to Linux" [P70]; evaluation called "brief" [P7]. Claims about use are experiential: "We have successfully used EvLag".
## 2. Section-by-section move map
### Abstract - purpose
[P1] importance claim: states why latency matters for software | template: {Understanding X} is important for {building Y} that {perform well over Z}.
[P1] problem with "Unfortunately": names the burden of current studies | template: Unfortunately, {studies} must {write code} and, even worse, must {limit themselves}.
[P1] contribution: "To address these shortcomings, this paper presents {tool}, a tool for {purpose}." | template: To address these shortcomings, this paper presents {X}, {description}.
[P1] capability/benefit: what the tool provides | template: {X} provides {feature} regardless of {condition}, enabling {studies} (e.g., {example}).
[P1] evaluation summary (no numbers) | template: Evaluation shows {X} has {property} and accurately {does Y}.
[P1] extras | template: In addition, {X} can {extra} with several utilities provided to {purpose}.
### 1 Introduction - purpose
[P2] importance with example: games need timely response; aiming example; cloud games add RTT | template: For example, {latency effect} can make it difficult for {user} to {task}, {harm}.
[P3] value of understanding: compensation exists but understanding needed | template: While there are established methods to {X} [refs], an understanding of {Y} is needed in order to {Z}.
[P3] further benefits | template: Moreover, understanding {X} may help better inform {A} and guide {B}.
[P4] state of the art: user study with added latency; drawbacks of custom code and netem | template: The state of the art for {X} is typically with {method}.
[P4] first drawback | template: Most often, {X} is added with {custom software}, meaning {needed functionality must be re-implemented}.
[P4] second drawback "Even worse" | template: Even worse, {approach} does not work when studying {cases} (e.g., {example}).
[P5] (truncated in extraction) further drawbacks: variable latency in some systems; code modification restricts to open source | template: Moreover, having to modify the code restricts studies to {X}.
[P6] solution and results summary | template: Evaluation shows {X} has {property}. We have successfully used {X} in a previous user study [ref].
[P7] roadmap: one sentence, semicolon-joined | template: The rest of this paper is organized as follows: Section 2 describes {X}; Section 3 details {Y}; and Section 5 summarizes {Z}.
### 2 Related Work - purpose
[P8] roadmap of subsections | template: This section presents work related to {X}: {A} (Section 2.1), {B} (Section 2.2) and {C} (Section 2.3).
### 2.1 Tools Adding Latency - purpose
[P9] list of network tools | template: There are various tools that {do X}. A partial list of free/open source options include: {A} [r], {B} [r].
[P10] novelty claim | template: We are not aware of any other tools that {do X}, in general.
### 2.2 Studies of Added Latency - purpose
[P11] scope statement | template: There are many studies of {X} that have {done Y} and observed {Z}.
[P12] local-latency studies grouped by citation list; refers to Figure 1(a) | template: Studies focusing on {X} [refs] typically use the technique depicted in Figure 1(a) where {description}.
[P13] contrast with own tool | template: While such methods are effective for {X}, these approaches have the significant downsides mentioned in the introduction, ... unlike {tool}.
[P14] network-latency studies grouped | template: Studies focusing on {X} [refs] ... typically use {tool class} (e.g., {A}, {B}).
[P15] contrast | template: While these techniques avoid {X} and can work with {Y}, they are only effective when {Z}.
### 2.3 Measuring Local Latency - purpose
[P16] scope | template: There are numerous papers that propose tools and techniques to {X}, with most also presenting {Y}.
[P17]-[P21] one paragraph per cited work, author-named, present tense | template: {Author} and {Author} [n] {describe/present/propose} {method} using {apparatus}. {They show} {finding}.
[P22] positioning of own method | template: We use {technique}, similar to {Author} [n], but do so with {difference}.
### 3 EvLag - purpose
[P23] tool definition and bullet features | template: {Tool} provides a stand-alone program that {does X}. Features include:
[P24] bullet list of three features.
[P25]-[P26] repository availability and URL.
[P27] section roadmap | template: This section describes {A} (Section 3.1), {B} (Section 3.2) ... and {E} (Section 3.5).
### 3.1 Implementation - purpose
[P28] OS interface: evdev | template: {Tool} uses {component} - {definition}.
[P29] library and position in stack; Listing 1 | template: {Tool} accesses {X} via {Y}, {definition}.
[P30]-[P31] struct member list with bullets and examples (e.g.).
[P32] threads; Listings 2 and 3 | template: {Tool} uses {X}, creating {Y}. Psuedo-code for {Z} is shown in Listing N.
[P33] third thread and timing mechanism | template: A third thread - the main thread - is {action}.
[P34] build requirements.
### 3.2 Usage - purpose
[P35]-[P38] command-line usage, options block, worked example command with explanation.
### 3.3 Output - purpose
[P39]-[P46] log file naming, CSV row format, how to read lines, worked examples each followed by plain-English interpretation.
### 3.4 Utilities - purpose
[P47]-[P49] EvParse; [P50]-[P52] evtest for finding devices; [P53] evdetect with Listing 5 script example; [P54] virtual machine caveat with "Note,".
### 3.5 License - purpose
[P55] GPL statement.
### 4 Evaluation - purpose
[P56] roadmap | template: This section describes evaluation of {X}, including {A} (Section 4.1), {B} (Section 4.2) and {C} (Section 4.3).
### 4.1 Accuracy and Overhead - purpose
[P57] approach | template: We measure the ability for {X} to {Y} by measuring {Z} without {X} and then with {X}.
[P58] hardware, past tense | template: We used a {device} with a {device}. The {A} has {specs}.
[P59] measurement method with Figure 1 | template: We measured {X} using the method depicted in Figure 1.
[P60] conditions and repetitions | template: The first condition we tested was {baseline}. Then, we tested {X} with {levels}.
(Figure 2 results are given in the caption only; no results paragraph in body.)
### 4.2 User Study - purpose
[P61] prior use | template: We have successfully used {X} in a user study assessing {Y} [ref].
[P62] how tool was used: configuration, replication on 11 laptops, EvDetect and EvParse role.
[P63] regression result and take-away (Fig 3 reference lost in extraction) | template: As a take-away, {change} improves {measure} by {amount}.
### 4.3 Demonstration - purpose
[P64]-[P66] URL and description of demo VM.
### 5 Summary - purpose
[P67] restates importance and problem | template: {Understanding X} is important to {Y}. Unfortunately, {studies} typically must {Z}.
[P68] restates contribution and implementation | template: This paper presents {X}, a tool we developed for {Y}. {X} is implemented in {language}.
[P69] evaluation and prior use summary.
[P70] future work, extensions, limitation, invitation | template: Future work may include {X}. {X} is limited to {Y}, so it would be helpful to {Z}.
## 3. Signature phrasing (verbatim quotes)
Section openers
- "Understanding the effects of latency on interaction is important for building software" [P1]
- "This section presents work related to EvLag" [P8]
- "This section describes evaluation of EvLag" [P56]
- "This section describes the EvLag implementation (Section 3.1), usage (Section 3.2)" [P27]
- "There are various tools that add latency to network interfaces." [P9]
Paragraph openers
- "There are numerous papers that propose tools and techniques to measure local latency" [P16]
- "The state of the art for studying the effects of latency is typically with a user study." [P4]
- "We have successfully used EvLag in a user study" [P61]
- "A third thread - the main thread" [P33] (source uses a dash)
- "The first condition we tested was the base system without EvLag." [P60]
Transitions
- "Even worse, manually adding latency code does not work when studying the many applications" [P4]
- "Moreover, understanding the impact of latencies may help better inform competitive gamers" [P3]
- "Unfortunately, user studies evaluating latency must each write their own code" [P1]
- "Since evdev is a serialized protocol, simultaneous events are indicated by" [P43]
- "Alternatively, the Linux program evtest can be helpful." [P50]
- "As another example:" [P44]
Introducing figures/tables
- "We measured latency using the method depicted in Figure 1." [P59]
- "typically use the technique depicted in Figure 1(a)" [P12]
- "Psuedo-code for the reader thread is shown in Listing 2." [P32]
- "Figure 2 depicts the results." [caption]
- "Figure 3 depicts the results for player score" [caption]
Reporting results and numbers
- "EvLag with 0 ms has about the same measured latency, suggesting it has minimal observable overhead." [Fig 2 caption]
- "The 10 ms and 50 ms conditions closely follow the expected latency" [Fig 2 caption]
- "a decrease in latency by 10 ms improves score by 1.2 points per 4 minutes of gameplay" [P63]
- "giving the base system latency (25 milliseconds in Figure 1)" [P59]
- "The measurement method was repeated 10 times on our system for each condition." [P60]
Statistical reporting
- "The linear regression fits the mean scores well with an R2 of 0.98 and p= 0.001." [P63]
- "bounded by 95% confidence intervals" [Fig 3 caption]
- "shown with standard deviation error bars" [Fig 2 caption]
Describing the game/system
- "EvLag provides a stand-alone program that adds latency (lag) to input devices in Linux." [P23]
- "Libevdev (and EvLag) sits just above the kernel, between the application and the devices themselves." [P29]
- "The reader thread pulls input events out of the device, adds the desired amount of latency" [P32]
- "EvLag is run as a command line tool, indicating the amount of latency to add" [P35]
Describing procedure/participants/hardware
- "We used a Gigabyte Aero 15 laptop with a Logitech G502 mouse." [P58]
- "A high frame rate camera (a Casio EX-ZR100) filmed at 1000 f/s" [P59]
- "which allowed us to distribute the setup to 43 participants in their homes for testing" [P62]
Citing prior work
- "Raeen and Petlund [24] describe a method to measure local system latency using an oscilloscope and a photosensor." [P17]
- "Wimmer et al. [33] propose a method for measuring the latency of input devices" [P21]
- "They show devices differ in their average local latencies and their latency distributions." [P21]
- "Studies focusing on local latency [7, 8, 13, 16, 17, 20, 21, 29] typically use the technique" [P12]
Hedging/limiting
- "We are not aware of any other tools that add latency to computer input devices, in general." [P10]
- "some care may be needed when lagging input" [P54]
- "A partial list of free/open source options include" [P9]
Limitations
- "EvLag is limited to Linux, so it would be helpful to develop a similar tool" [P70]
- "EvLag must be run with root permissions (e.g., through sudo)" [P35]
Future work
- "Future work may include testing EvLag across a larger range of latencies." [P70]
- "Since EvLag is open source, interested researchers could add such features, and others, as needed." [P70]
Conclusion closers
- "This allows it to be used with any Linux application, open source or not" [P68]
- "Evaluation of EvLag shows it is effective in adding the desired amount of input latency with low overhead." [P69]
Abstract sentences
- "To address these shortcomings, this paper presents EvLag, a tool for adding latency to user input devices in Linux." [P1]
- "Evaluation shows EvLag has low overhead and accurately adds the expected amount of latency to user input." [P1]
## 4. Figures and tables
- Figure 1 | 2.2 (cited as 1(a)), 4.1 | schematic diagram: (a) state of the art where lag is inside the game, (b) EvLag between devices and OS; plus camera frame example of click and output | caption: "Measuring system latency" (3-word noun phrase, no final period); long (a)/(b) sub-descriptions in sentences | "typically use the technique depicted in Figure 1(a)"; "using the method depicted in Figure 1" | first reference in 2.2, appears before the evaluation (page 5).
- Figure 2 | 4.1 | scatter with error bars: x added latency (ms), y measured latency; baseline blue point, dashed horizontal line, dashed angled expected line | caption: "EvLag evaluation" (fragment, no final period) plus explanatory text "Figure 2 depicts the results. The x-axis is the added latency..." | body text contains no reference in extraction; reading is done in the caption | placed after 4.1 text.
- Figure 3 | 4.2 | points with 95% CI and linear regression; x total latency (ms), right y score, left y score increase | caption: "EvLag in a user study - CS:GO score versus latency" (fragment, no final period); text explains score formula and dual y axes | "Figure 3 depicts the results for player score" | placed in 4.2; body text P63 gives regression result without naming the figure (extraction).
- Listings 1-3, 5 | 3.1, 3.4 | code listings (struct, pseudo-code, shell script) | referred to as "shown in Listing 1", "Psuedo-code for the reader thread is shown in Listing 2" | Listing 4 not seen in extraction.
- No numbered tables.
## 5. Numbers, units and statistics conventions
- Units: "ms" spaced after numeral ("0 ms, 10 ms and 50 ms"); "milliseconds" also written out ("adds 75 milliseconds of latency", "from a low of about 20 milliseconds to a high of about 250 milliseconds"). Both forms are used, "ms" in measurements and "milliseconds" in prose context.
- Hardware: "2.6 GHz", "16 GB RAM", "1920x1080 pixels at 240 Hz", "12k DPI, 300 IPS", "1 kHz", "1000 f/s", "8192 Hz".
- Counts: digits for study sizes ("43 participants", "11 identical laptops", "10 times"); "36 keyboards, mice and gamepads"; "16 different game systems". No spelled-out headline N.
- Means and spread: described in captions ("mean value ... standard deviation error bars", "95% confidence intervals"); no inline (M = , SD = ).
- Test report: "an R2 of 0.98 and p= 0.001" (R2 as math italic; spacing "p= 0.001"); no t, F, or effect sizes; no multiple-comparison correction.
- Significance wording: none beyond p-value; "fits the mean scores well".
- Interpretive translation of numbers: "improves score by 1.2 points per 4 minutes of gameplay. For reference, often less than a single point separates the scores of top CS:GO players."
- Rough magnitudes used in related work: "vary by 10s of milliseconds".
- Citations: numeric brackets "[24]", ranges "[1, 2, 10-12, 22, 28]" and name + bracket "Raeen and Petlund [24]".
## 6. Notable absences (things this paper never does)
- No numbered research questions or contribution list; no "our contributions".
- No Discussion or Limitations section; limitation lives in one conclusion sentence.
- No numbers in the abstract.
- No results paragraph in the body for the accuracy experiment; results live in the figure caption.
- No participants, questionnaires, QoE ratings, or inferential tests in this paper.
- No effect sizes or significance corrections.
- No definition sentences for terms like local latency beyond inline usage.
- No explicit threat-to-validity discussion for the 10-repetition measurement or for the 1 kHz mouse.
- No first-person plural overuse: "we" appears mainly for use and measurement; "our" used for system and method ("our high-speed camera method").
- No table; no appendices.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with an importance sentence "Understanding the effects of X on Y is important for building Z", then "Unfortunately," state the problem and "even worse," a second one.
2. State the contribution with "To address these shortcomings, this paper presents {Tool}, a tool for ...".
3. Keep the abstract number-free; summarize evaluation as "Evaluation shows {X} has low overhead and accurately ...".
4. Give the introduction a single-sentence roadmap, semicolon-joined, beginning "The rest of this paper is organized as follows: Section 2 describes ...".
5. Start each multi-subsection section with a one-sentence roadmap naming subsections in parentheses: "This section describes ... (Section 3.1), ... (Section 3.5)."
6. In related work, group studies by theme with citation lists, then give one paragraph per measurement paper in the present tense: "{Authors} [n] propose a method ... They show ...".
7. Close related work with a positioning sentence: "We use ..., similar to {Author} [13], but do so with ...".
8. Describe the tool in present tense with plain verbs (uses, accesses, pulls, puts) and tie each mechanism to a Listing or example.
9. Use "e.g." parentheticals liberally for examples; show a worked command or log line and explain it in a following sentence.
10. Describe the evaluation setup in past tense ("We used ...", "We measured ...") with spaced units and a repeat count ("repeated 10 times").
11. Put figure result reading (axes, marks, error bars, expected-line comparison) in the caption, ending with a hedged conclusion ("suggesting it has minimal observable overhead"); captions that are titles are fragments without final period.
12. End with "Summary": restate problem, contribution, evaluation, then "Future work may include ..." and a limitation turned into a suggestion ("EvLag is limited to Linux, so it would be helpful to ...").
