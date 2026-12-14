# Voice: A First Look at the Network Turbulence for Google Stadia Cloud-based Game Streaming (C-Conf-2021_stadia-net-gi-21)
claypool_lab | 2021 | Proceedings of the IEEE Global Internet Symposium (GI)
## A. Section by section
### Abstract
- Moves in order:
  - gap: prior studies exist, none on Stadia.
  - contribution: experiments giving a first look, with measures and comparisons.
  - results: one long sentence of findings vs baselines.
- Sentence shapes: "While there have been network", "This paper presents experiments", "Results indicate Stadia, unlike". Present tense, "this paper" as actor, 3 sentences, 100 words, no numbers, dash-joined appositive.
- Templates:
  - While there have been {studies of A}, there is less work on {B} and none on {C}.
  - This paper presents experiments that provide a first look - {method list}.
  - Results indicate {system}, unlike {baseline}, {finding}.
- Quotes:
  - "This paper presents experiments that provide a first look" [P1]
  - "similar to but still significantly different than video" [P1]
### Introduction
- Moves in order:
  - market context with named companies and dollar figures.
  - definition by contrast with traditional games.
  - pros and cons of the architecture.
  - need and prior work, then "first look" claim.
  - contribution: testbeds, coined term, novelty hedge.
  - findings preview and usefulness.
  - one-sentence roadmap.
- Sentence shapes: "The growth in cloud computing", "These game systems seek to", "Cloud-based game streaming differs from", "In order to provision networks", "Using two custom measurement", "Analysis of the results shows". Present tense, mostly active with system or "this paper" as subject; "we" appears once; medium to long sentences with em-dash asides; numbers only in market sentence.
- Templates:
  - {X} differs from {Y} in that {clients do not Z}.
  - In order to {goal}, it is important for {actor} to understand {X}.
  - Using {N} custom {testbeds}, we investigate {X} ({gloss}), or {term}.
  - To the best of our knowledge, this is the first published analysis of {X}.
  - The results should be a useful beginning to {goal}.
- Quotes:
  - "Doing this early in the growth phase of cloud-based games can provide critical information needed for proper future network support." [P5]
  - "Section II provides background and related work; Section III describes our measurement methodology" [P8]
### Related work
- Moves in order:
  - early research (past tense, citations).
  - early commercial effort and why it failed.
  - open source and commercial services, brief.
  - current services, present tense.
  - the target system's facts and requirements.
- Sentence shapes: "Early research in game streaming", "An early commercial effort in", "GamingAnywhere [11] provided an", "Researchers studied both Gaikai", "Current established cloud-based game services". Past tense for history, present for current state; cited work or company is the actor; short, one citation per clause; numbers are dates and rates; footnote superscripts on product names.
- Templates:
  - Early research in {area} proposed {X} [n].
  - {Researchers} studied both {A} [n] and {B} [n], providing {data} and {models}.
  - {Services} are fairly mature, but not yet mainstream for {users}.
- Quotes:
  - "These services are fairly mature, but not yet mainstream for gamers." [P12]
  - "but typical residential Internet connections could not support the bitrates required at that time" [P10]
### Methodology
- Moves in order:
  - roadmap sentence with subsection pointers.
  - game selection rationale and numbered list.
  - testbed 1 hardware, ISP, baseline throughput, location, ping.
  - testbed 2 same sequence.
  - generalization claim.
  - pilot-based duration and scenarios.
  - list of measures.
- Sentence shapes: "To measure the network turbulence", "In order to ascertain if", "The PC hardware is an", "The router connects to the", "Pilot studies determined 3". Past tense for choices ("we selected"), present tense for fixed setup; "we" and "our" sparse, mostly "the PC", "the router"; flat declarative hardware sentences; dense units.
- Templates:
  - To measure {X}, we selected {A} (Section III-A), setup {B}, and gathered {C}.
  - The {device} hardware is a {CPU} with {RAM}.
  - {Tool} consistently shows {rates} of over {N} Mb/s.
  - Pilot studies determined {N} minutes provided for {coverage}.
  - The use of {two} testbeds provides some confidence that the results generalize.
- Quotes:
  - "The router uses tc [18] to constraint the network capacity, add latency or drop packets during our experiments." [P16]
  - "Based on IP address, testbed 1 connected to Stadia servers in Henderson, Nevada" [P23]
### Results (Analysis)
- Moves in order:
  - roadmap list with section pointers.
  - method of analysis, then baseline figure reading.
  - scoping decision (downstream only).
  - perturbation subsections: figure statement, "From the figure," finding.
  - comparison subsections with ratios.
  - observations on session termination and loss resilience.
- Sentence shapes: "Our traces show Stadia", "Figure 4 shows bitrates", "From the figure, the capacity", "Visually, there is considerable", "Given that downstream bitrates are", "Even slight degradations caused by". Present tense throughout; mixed "we analyze" and impersonal "Stadia uses"; sentences medium; parentheses for units, definitions and examples; no tests.
- Templates:
  - Figure {N} shows {Y} when {Z}.
  - From the figure, {A} lowers {X}, but also {Y}.
  - Visually, there is considerable variance in {X} both within and across {Y}.
  - {A} uses considerably more {X} than {B}; {A}'s median is about {N} times that of {B}.
  - Thus, any switch to {A} must plan for {consequence}.
- Quotes:
  - "From the figure, the capacity constraint lowers the maximum bitrate, but also smooths out the bitrate variance" [P35]
  - "Stadia uses considerably more downstream capacity than the previous generation system OnLive" [P42]
### Discussion
- Observations subsection serves as discussion: interpretation of session termination with a verbatim system message ("You need a better connection to play."), an i.e. gloss ("the player gets a good experience or none at all"), and a "Note, however," qualification on loss resilience.
- Quotes:
  - "This seems a deliberate choice by Google" [P46]
  - "Note, however, that Stadia is extremely resilient to loss" [P47]
### Limitations
- absent as a section; scattered hedges: "(results omitted due to space constraints)" [P46], "other networks may have significantly higher client-server network latency" [P40].
### Conclusion and future work
- Moves in order:
  - why understanding traffic matters.
  - "This paper presents a study on" summary of testbeds and comparisons.
  - findings restated with qualitative contrasts.
  - use of results.
  - future work, two items plus modeling.
- Sentence shapes: "A detailed understanding of emerging", "This paper presents a study", "Analysis of the results shows", "The results can be used", "Future work can include". Present tense, "this paper" and "the results" as actors, no numbers except "10 games".
- Templates:
  - A detailed understanding of {X} can help plan and design {Y}.
  - Analysis of the results shows {A} has far more {X} than {Y}.
  - Future work can include {A}, or, {B}.
- Quotes:
  - "The results can be used to help plan for support, classification and treatment of cloud-based game traffic." [P49]
## B. Results reporting
- How a figure is brought in (steps): (1) "Figure N shows {what}"; (2) one-line definition of encoding (box, whiskers, outliers); (3) "From the figure," or "Visually," reading; (4) approximate numbers with ratios; (5) an explanation or hedge. Examples: "Figure 4 shows bitrates when the bottleneck capacity is restricted." [P35]; "Figure 7 compares the bitrate CDFs for Unreal Tournament (UT, a first person shooter by Epic Games, 2002) in OnLive [7] with Destiny in Stadia." [P42]
- Statistics and numbers formats: ratio "8x greater bitrates"; share "(71% of all packets)"; median "median less than 0.2 ms"; bracketed range "[8 ms, 25 ms]"; multiplier words "about 3.5 times"; outlier rule "1.4 x the inter-quartile range"; rate "35 Mb/s". No test statistics, SDs or CIs.
- Tense, person, hedging: present tense, impersonal; "we" rare; hedges "about", "seems", "appears to", "probably", "perhaps", "Visually". Before a number: comparison clause; after: cause or implication ("This is perhaps expected given that ...").
- Number load: values live in prose and captions; one results sentence carries 2 to 4 numbers. Most dense: "with 8x greater bitrates, 50% larger packets, and 45x more frequent packets" [P44]. A second: "the median upstream bitrate is about 0.5 Mb/s, about 50x lower" [caption text].
## C. Characteristic words
1. "In order to" - "In order to provision networks" [P5]
2. "first look" - "provides a first look" [P5]
3. "Analysis of the results shows" [P7]
4. "turbulence" - coined term [P6]
5. "traditional" - "traditional network games" [P3]
6. "cloud-based" - modifier throughout [P2]
7. "considerably" - "considerably more downstream capacity" [P42]
8. "significantly" - "significantly more network capacity" [P7]
9. "about" - "about 50x higher" [P33]
10. "Visually," [P32]
11. "From the figure," [P35]
12. "Thus," - [P44]
13. "However," - "However, even upstream" [P44]
14. "Note, however," [P47]
15. "seems / appears" - "the service appears to detect" [P7]
16. "regardless of" - "regardless of the game being played" [P7]
17. "of note" - "services of note" [P12]
18. "In effect," [P36]
19. "Specifically," [P43]
20. "gamers / players" - "the growing ranks of gamers" [P2]
## D. Against the reference profiles
- Mean sentence length | matches advisor | long sentences, many 25-35 words (abstract sentences ~35).
- Short sentences share | matches advisor | few short sentences (about 4 of 80 under 8 words, rough).
- "we" per 1k | matches advisor or lower | "we" about 8 times in about 2,200 words; "our" about 5.
- Related work tense | matches advisor | mixes past for history, present for current services ("Current established cloud-based game services of note include").
- Own earlier work | matches advisor | no self-citation of earlier work in the text.
- Hedges per 1k | matches advisor | "seems", "appears", "probably", "perhaps", "Visually" about 8 in 2,200 words.
- Spaced units | matches student | "11 ms", "10 Mb/s" spaced; "ms" used, "milliseconds" once.
- Headline N | matches neither | "ten games", no participants.
- Person noun | matches neither | "players" and "gamers" appear; "users" absent in results.
- Descriptives | matches neither | no M or SD formats; medians in words.
- Effect sizes | matches advisor | none.
- Caption style | matches advisor | 2-9-word noun phrases, mostly with a final period.
- Definition before use | matches advisor | box definition inside the figure paragraph; footnote definition of turbulence in text.
- Conclusion future work | matches neither | "Future work can include" (student-like) without "Our future work is".
- Roadmap | matches advisor | one sentence, semicolon-joined [P8].
- Method sentence about design | matches advisor | "we selected ... setup ... gathered ... and analyzed" [P14].
- "since" per 1k | matches advisor | "since the server unifies developer targets" [P4], "Since cloud-based game downstream traffic" [P45].
- Subordinator-initial sentences | matches advisor | "While there have been", "Given that", "Since", "As evidenced by" start sentences.
## E. If a writer with the student's habits imitated this paper
1. They would add participants, "players" and Likert scales; this paper has none and is purely traffic measurement.
2. They would report tests and effect sizes; here comparisons are ratios ("8x greater") with no tests.
3. They would write short punchy sentences; this paper chains 30-word sentences with em-dashes.
4. They would use "we found"; here the traces and system are the subject ("Our traces show", "Stadia uses").
5. They would write related work in past tense throughout; here current services use present tense.
6. They would use "Future work could ..."; this paper uses "Future work can include".
7. They would place definitions in separate sentences; here definitions are inline parentheticals and footnotes.
8. They would give a numbered contributions list; this paper gives prose and a one-line semicolon roadmap.
## F. Register and word choice
- Academic vocabulary:
  - "ascertain" - "In order to ascertain if turbulence" [P15]
  - "provision" - "In order to provision networks" [P5]
  - "characterized and modeled" - [P5]
  - "regardless of" - [P7]
  - "resilient to" - "resilient to loss and added delay" [P7]
  - "longitudinal comparison" - [P42]
  - "subsequently" - "we subsequently only analyze" [P33]
  - "restricted" - "bottleneck capacity is restricted" [P35]
  - "degradation" - "even small degradation's" [P7]
  - "constraint" - "to constraint the network capacity" [P16]
  - "depicted" - "depicted by the circles" [P32]
  - "emerging" - "emerging generation of computer game systems" [P7]
  - "unifies" - "the server unifies developer targets" [P4]
  - "notable" - "Notable commercial services" [P11]
  - "deliberate choice" - [P46]
- Nominal style:
  - "the growth in cloud computing" [P2]
  - "the added round-trip latency for all player actions" [P4]
  - "the increased traffic required for the game frame streaming" [P4]
  - "a detailed understanding of emerging cloud-based game system traffic" [P48]
  - "the selection of games" [P15]
  - "support, classification and treatment of cloud-based game traffic" [P49]
  - "network capacity" [P13]
  - "resolving collisions, processing AI" [P3]
- Plain spots:
  - "i.e., the player gets a good experience or none at all." [P46]
  - "These services are fairly mature, but not yet mainstream for gamers." [P12]
  - "Stadia clearly has the highest sustained bitrate" [caption text]
- Verbs: (a) authors: "analyze", "compare", "investigate", "select", "gather", "explore", "present", "provide", "extract", "restrict"; (b) data: "show", "indicate", "use", "vary", "lower", "smooth", "terminate", "occur", "stabilize", "resilient". Quotes: "we analyze bitrates (computed every second)" [P31]; "Our traces show Stadia uses UDP" [P31]; "The delays seem to stabilize the bitrate variance" [caption text]; "Stadia terminates when a bulk-download competes" [P46].
- Fingerprint sentences:
  - "This paper provides a first look at the network traffic for Google Stadia" [P5]
  - "To the best of our knowledge, this is the first published analysis of Stadia network traffic." [P6]
  - "From the graphs, Stadia uses considerably more downstream capacity than the previous generation system OnLive" [P42]
  - "Visually, there is considerable variance in bitrates both within and across games" [P32]
  - "i.e., the player gets a good experience or none at all." [P46]
