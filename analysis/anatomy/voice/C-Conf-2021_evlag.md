# Voice: EvLag - A Tool for Monitoring and Lagging Linux Input Devices (C-Conf-2021_evlag)
claypool_lab | 2021 | Proceedings of the ACM Multimedia Systems Conference (MMSys)
## A. Section by section
### Abstract
- Moves in order: importance: why latency matters; problem: "Unfortunately" burden of own code plus open-source limit; contribution: "this paper presents EvLag"; capability: per-device latency regardless of application; evaluation: low overhead, accurate; extras: logging and utilities.
- Sentence shapes: "Understanding the effects of latency...", "Unfortunately, user studies evaluating...", "To address these shortcomings, this...", "EvLag provides a custom amount...", "Evaluation shows EvLag has...", "In addition, EvLag can log...". Present tense, active, tool as subject; 6 sentences, long (about 30 words), one "e.g." parenthetical, no numbers.
- Templates:
  - Understanding {X} is important for building {Y} that {perform well}.
  - Unfortunately, {studies} must {burden} and, even worse, must {limit}.
  - To address these shortcomings, this paper presents {Tool}, a tool for {purpose}.
  - Evaluation shows {Tool} has {property} and accurately {does Y}.
- Quotes: "To address these shortcomings, this paper presents EvLag, a tool for adding latency to user input devices in Linux." [P1]; "Evaluation shows EvLag has low overhead and accurately adds the expected amount of latency to user input." [P1]
### Introduction
- Moves in order: importance: real-time games and lag; example: aiming a weapon; cloud twist; need: understanding latency; state of the art: user study; drawback 1: reimplementation; drawback 2: closed source; failed alternative: netem; solution and evaluation preview; prior use; roadmap.
- Sentence shapes: "Real-time games require players...", "Even latencies as small as...", "For example, latency when aiming...", "While there are established methods...", "Moreover, understanding the impact...", "Even worse, manually adding latency...", "Evaluation shows EvLag has...". Present tense, active; the actor is the tool, players, or "researchers"; 20-40 words per sentence; many "(e.g., ...)" parentheses; few numbers.
- Templates:
  - {Activity} require {people} to make {actions} that can suffer when {cause}.
  - While there are established methods to {X} [refs], {understanding Y} is needed in order to {Z}.
  - The state of the art for {X} is typically with {method}.
  - Even worse, {approach} does not work when studying {cases} (e.g., {example}).
  - The rest of this paper is organized as follows: Section {n} describes {X}; Section {m} details {Y}.
- Quotes: "Even latencies as small as milliseconds can hamper the interplay between players' actions and intended results." [P2]; "Solutions that add network latency (e.g., netem [32]) do not work either" [P4]
### Related Work
- Moves in order: roadmap of subsections; list of tools with citations; novelty claim; grouped studies with citation lists and Figure 1(a) reference; contrast with own tool; grouped network studies; contrast; one paragraph per measurement paper; positioning.
- Sentence shapes: "There are various tools...", "We are not aware of...", "Studies focusing on local latency...", "While such methods are effective...", "Raeen and Petlund [24] describe...", "They show their measured...". Present tense throughout; the cited authors act ("propose", "present", "describe", "use", "show"); sentences 20-30 words; author name plus bracket number.
- Templates:
  - {Authors} [n] {propose} a method for {X} using {apparatus}.
  - They show {finding} are close to {reference}.
  - Studies focusing on {X} [refs] typically use {technique}.
  - We use {technique}, similar to {Author} [n], but do so with {difference}.
- Quotes: "Ivkovic and Gutwin [13] use a high speed camera to measure latencies for 16 different game systems." [P18]; "We are not aware of any other tools that add latency to computer input devices, in general." [P10]
### Methodology or System (Section 3 EvLag)
- Moves in order: tool definition and feature bullets; repository URL; roadmap; OS layer (evdev); library; struct members list; threads with listings; clock; build; usage and options; worked command; log format; worked examples; utilities; troubleshooting notes; license.
- Sentence shapes: "EvLag uses the Linux event devices...", "EvLag accesses the evdev devices...", "The reader thread pulls...", "A third thread - the main thread...", "EvLag is run as...", "For example, the command:". Present tense, active, tool as subject; technical nouns; frequent "(e.g., ...)" and "i.e."; numbers are code constants.
- Templates:
  - {Tool} uses {component} - {definition}.
  - {Tool} accesses {X} via {Y}, {a library that does Z}.
  - The {thread} {pulls/puts} {items} {where/when}.
  - For example, the {output} indicates {plain-English reading}.
  - Since {raw output is hard}, {Tool} also includes {utility} - a utility for {purpose}.
- Quotes: "Libevdev (and EvLag) sits just above the kernel, between the application and the devices themselves." [P29]; "This allows for high frequency polling without being CPU bound" [P33]
### Evaluation (Section 4)
- Moves in order: roadmap; approach; hardware; method with Figure 1; conditions and repeats; prior user study; configuration detail; regression take-away; demo.
- Sentence shapes: "We measure the ability...", "We used a Gigabyte...", "We measured latency using...", "The first condition we tested...", "Then, we tested EvLag...", "In this study, we configured...". Past tense for what was done, present for the method definition; "we" is the actor; spaced units; hardware numbers dense.
- Templates:
  - We measure the ability for {Tool} to {achieve X} by measuring {Y} without {Tool} and then with {Tool}.
  - We used a {device} with a {device}.
  - The {N} condition is to ascertain {purpose}.
  - We have successfully used {Tool} in {study type} assessing {topic} [n].
- Quotes: "The measurement method was repeated 10 times on our system for each condition." [P60]; "EvLag allowed for controlled amounts of local delay without needing manual intervention." [P62]
### Discussion and Limitations
- Absent as sections. Limitation only inside Summary.
### Conclusion and Future Work (Summary)
- Moves in order: restated importance; restated problem; contribution and implementation; evaluation and prior use; future work; invitation.
- Sentence shapes: "Understanding the effects of...", "This paper presents EvLag...", "Evaluation of EvLag shows...", "We have successfully used...", "Future work may include...", "EvLag is limited to...". Mostly present; "we" appears once or twice.
- Templates:
  - This paper presents {Tool}, a tool we developed for {X}.
  - Evaluation of {Tool} shows it is effective in {X} with {Y}.
  - Future work may include {X}.
  - {Tool} is limited to {Y}, so it would be helpful to {Z}.
  - Since {Tool} is open source, interested researchers could add {features}.
- Quotes: "Future work may include testing EvLag across a larger range of latencies." [P70]; "Since EvLag is open source, interested researchers could add such features, and others, as needed." [P70]
## B. Results reporting
- How a figure is brought in: the method figure is named in the procedure ("using the method depicted in Figure 1"), the results figures are explained in the caption: first "Figure N depicts the results.", then axes ("The x-axis is..."), then marks and error bars, then the reading. Quotes: "We measured latency using the method depicted in Figure 1." [P59]; "Each point is the mean value for that condition shown with standard deviation error bars." [Fig 2 caption]
- Statistics formats, quoted once: "an R2 of 0.98 and p= 0.001" [P63]; "bounded by 95% confidence intervals" [Fig 3 caption]; "(25 milliseconds in Figure 1)" [P59]; "by 1.2 points per 4 minutes of gameplay" [P63]; "0 ms, 10 ms and 50 ms of added latency" [P60]; "standard deviation error bars" [Fig 2 caption].
- Tense, person, hedging: results in present tense inside captions ("The 10 ms and 50 ms conditions closely follow the expected latency"); procedure past; hedge is "suggesting it has minimal observable overhead". Before a number: what was measured; after a number: plain-language take-away ("As a take-away", "For reference").
- Number load: the body has almost no result values; measures live in figures and captions; the regression sentence carries 3 numbers. Most dense prose sentence: "The Aero has an 8-core i7 9750H / 2.6 GHz processor, 16 GB RAM an NVidia GF RTX 2070 graphics card" [P58] (hardware, not results). Typical results sentence carries 1-3 numbers.
## C. Characteristic words
1. "Unfortunately" - "Unfortunately, user studies evaluating latency must each write" [P1]
2. "even worse" / "Even worse" - [P1], [P4]
3. "Moreover" - "Moreover, understanding the impact of latencies" [P3]
4. "e.g." parentheticals - "(e.g., commercial games)" [P1]
5. "typically" - "typically use the technique depicted in Figure 1(a)" [P12]
6. "Evaluation shows" - [P1], [P6]
7. "accurately" - "accurately adds the expected amount of latency" [P1]
8. "successfully used" - "We have successfully used EvLag in a previous user study" [P6]
9. "worse," as aside - "and, worse, the inability to work with closed source software" [P13]
10. "Alternatively," - [P50]
11. "For example," - [P2], [P38]
12. "Since" (cause) - "Since evdev is a serialized protocol" [P43]
13. "Note," - "Note, in this "off" mode" [P54]
14. "regardless of" - "regardless of the application being run" [P1]
15. "in general" - "computer input devices, in general" [P10]
16. "closed source / open source" - "closed source, commercial applications" [P5]
17. "latency (lag)" lexical gloss - "adds latency (lag) to input devices" [P23]
18. "partial list" - "A partial list of free/open source options" [P9]
19. "As a take-away" - [P63]
20. "interested researchers" - [P70]
## D. Against the reference profiles
Mean sentence length | matches advisor (or longer) | most sentences 20-35 words, e.g. abstract sentences about 30 words.
Short sentences | matches advisor | few under 10 words ("EvParse is written in Python 3...", about 3 of 70 paragraphs).
One-sentence paragraphs | matches advisor | about 12 of 70 paragraphs (e.g. [P10], [P11], [P34]).
"we" per 1k | matches advisor | low in body, about 2-3 per 1k; used for evaluation and positioning.
Past-tense share | matches advisor | past only in procedure ("We used", "We measured"); related work present.
Related work tense | matches advisor | "Raeen and Petlund [24] describe a method"; "They show devices differ".
Own earlier work | matches advisor | "We have successfully used EvLag in a previous user study [15]" (cited by number, described briefly).
Subordinator-initial sentences | matches advisor | "While such methods are effective", "Since evdev is a serialized protocol", "Since EvLag is open source".
Transition-initial | matches advisor | "Moreover,", "Even worse,", "Alternatively,", "Unfortunately,".
"since" per 1k | matches advisor | "Since" at least 4 times ([P43], [P47], [P70], [P4] "since in traditional game architectures").
Oxford comma | matches advisor (mixed) | "latency jitter" lists like "keyboards, mice and gamepads" without Oxford comma.
Spaced units | matches neither clearly | "10 ms and 50 ms", "2.6 GHz", spaced as in student, but only in the evaluation.
"ms" vs "milliseconds" | matches advisor | both forms: "75 milliseconds", "0 ms".
Person noun | matches advisor | "users" ("user input", "interested researchers") and "participants"; "players" also used for gaming context.
Descriptives | matches advisor | no (M, SD) in prose; only caption wording.
Effect sizes | matches advisor | none.
Caption style | matches advisor | "Measuring system latency", "EvLag evaluation": noun phrase, no final period.
Definition before use | matches advisor | "latency (lag)" glossed inline; Figure terms defined in caption.
Conclusion future work | matches advisor (mostly) | "Future work may include..." rather than "Our future work is to ...".
Roadmap | matches advisor | one sentence, semicolon-joined [P7].
Method sentence about the design | matches advisor | "We measure the ability for EvLag to achieve the desired added latency" [P57].
Citation rate | matches advisor | dense in related work, about 40 brackets over 5 pages.
## E. If a writer with the student's habits imitated this paper
1. They would add a numbered RQ or contribution list; this paper has none and states the goal in one "this paper presents" sentence.
2. They would put numbers in the abstract; this paper has none.
3. They would write "Future work could ..."; this paper writes "Future work may include ...".
4. They would write "players"; this paper says "users", "researchers", "participants".
5. They would write a results paragraph reporting (M, SD) inline; this paper puts values in a caption and one regression sentence.
6. They would hedge with "might"; this paper uses "suggesting" and "may be needed".
7. They would give past-tense related work ("found", "showed"); this paper uses present ("describe", "propose", "show").
8. They would add a Limitations section; this paper has one sentence ("EvLag is limited to Linux").
## F. Register and word choice
- Academic vocabulary (formal where plainer exists):
  - "hamper" - "can hamper the interplay between players' actions" [P2]
  - "interplay" - same [P2]
  - "compensate for" - "established methods to compensate for latency" [P3]
  - "ascertain" - "to ascertain the latency overhead" [P60]
  - "glean" - "glean insights from user actions" [P62]
  - "shortcomings" - "To address these shortcomings" [P1]
  - "facilitate" - "facilitate output event parsing" [P1]
  - "abstracts" - "abstracts IO calls through a type-safe interface" [P29]
  - "emulate" - "adding local latency can emulate network latency" [P12]
  - "inducing" - "latency-inducing techniques" [P67]
  - "substantial" - "with substantial differences between different libraries" [P19]
  - "intercept" - "manually intercept and add latency" [P12]
  - "unusable" - "being unusable even if these are the targets" [P5]
  - "demonstrates" - "provide a virtual machine image that demonstrates" [P6]
  - "leverage" is not used; "restricts" - "having to modify the code restricts studies" [P5]
- Nominal style: "the ability to add controlled amounts of latency" [P4]; "re-implementation of latency-inducing techniques" [P67]; "latency compensation techniques" [P3]; "post study analysis" [P1]; "Communication to and from the input devices" [P29]; "an understanding of how latency affects player actions" [P3]; "user input" [P2]; "manual intervention" [P62].
- Plain spots: "Figuring out which device is a mouse or keyboard (or other) can be done by trial and error" [P50]; "(and gcc, of course)" in "(as well as gcc, of course)" [P34]; "Even worse," [P4].
- Verbs. (a) Authors/study: presents, provides, use(d), measure(d), describe, propose, apply, configure(d), test(ed), replicate(d). (b) Data: shows, suggests, follow, fits, improves, vary. Typical quotes: "this paper presents EvLag" [P1]; "We measured latency using the method depicted in Figure 1." [P59]; "They show devices differ in their average local latencies" [P21]; "The linear regression fits the mean scores well" [P63].
- One-sentence fingerprint:
  1. "Unfortunately, user studies evaluating latency must each write their own code to add latency to user input" [P1]
  2. "We are not aware of any other tools that add latency to computer input devices, in general." [P10]
  3. "Even worse, manually adding latency code does not work when studying the many applications where the source code is not available" [P4]
  4. "We have successfully used EvLag in a previous user study [15]" [P6]
  5. "Since EvLag is open source, interested researchers could add such features, and others, as needed." [P70]
