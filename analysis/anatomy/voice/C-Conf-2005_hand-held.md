# Voice: On the 802.11 Turbulence of Nintendo DS and Sony PSP Hand-held Network Games (C-Conf-2005_hand-held)
claypool_first | 2005 | Proceedings of the 4th ACM Network and System Support for Games (NetGames)

Counts below are rough hand counts over a short paper (about 2,400 words, about 150 prose sentences, 69 numbered paragraphs). Paragraph numbers are [P#]. Captions are quoted as extracted and marked [caption].

## A. Section by section

### Abstract
- Moves in order:
  - Motivation: the new hand-held generation with 802.11 is a traffic-modeling and WLAN-planning problem [P1].
  - Scope: platforms, games, and the measured quantity, stated in one sentence [P1].
  - Headline finding: most games differ significantly from each other [P1].
  - Secondary findings: degraded-link robustness and broadcast volume differ by platform [P1].
  - Payoff: the results are "a useful beginning" for models [P1].
- Sentence shapes: 6 sentences, mostly 20-30 words. Openers are noun phrases ("The growth in...", "Understanding the traffic...", "Analysis of a variety of games..."). "This paper" is the only actor. No "we" and no numbers at all.
- Tense: present throughout. No past-tense verbs.
- Templates:
  - "This paper examines the {measure} of {technology} {application} on {platform_a} and {platform_b}."
  - "Analysis of a variety of {items} from several different {categories} shows that {finding}."
  - "{Platforms} differ in their ability to handle {condition} and in the amount of {quantity}."
  - "The results should be a useful beginning to building effective {models}."
- Quotes:
  - [P1] "This paper examines the traffic characteristics of IEEE 802.11 network games on the Nintendo DS and the Sony PSP."
  - [P1] "most of the games have significantly different network characteristics"
  - [P1] "The results should be a useful beginning to building effective traffic models"

### Introduction (includes the unheaded Section 2 background, P16-P21)
- Moves in order:
  - Market scale: a dollar figure and a comparison to box office [P2].
  - Platform shift: a before/after contrast ("Through 2004...", "Then, in the Spring of 2005...") with WLAN deployment [P3].
  - Performance risk: a cited claim that one host can degrade all hosts, then why this matters for hand-helds [P4].
  - Gap: planning need, then prior PC and console traffic studies, then "not been studied" [P5].
  - Contribution: one sentence naming the method, the object, and the new term "turbulence" [P6]. Footnote 3 defines the term [P8].
  - Research questions: five numbered questions, each followed by a parenthetical "(Answer: ...)" and a consequence sentence ("If the answer is no, then...") [P10-P14].
  - Roadmap: one semicolon-joined sentence [P15].
  - Background (Section 2): device specs as a run of declarative sentences with numbers, then negative capability statements ("does not internally support an IP stack") and a hedged compliance caveat [P16-P21].
- Sentence shapes: subject-first and declarative. Questions appear only as the numbered research questions, each opening "Does the network turbulence...". Background uses present tense for device facts and past for events ("were released").
- Templates:
  - "{Field} has seen tremendous growth in recent years, with {metric} {value}, {comparison}."
  - "{Mechanism} can have dramatic impact on the performance of other {actors} [{cite}]."
  - "To adequately plan {infrastructure}, it is important for {actors} to have knowledge of {quantity}."
  - "However, to the best of our knowledge, {gap} has not been studied."
  - "If the answer is no, then {research action} can {benefit}."
- Quotes:
  - [P2] "The computer game industry has seen tremendous growth in recent years"
  - [P5] "However, to the best of our knowledge, networking characterization for hand-held games running over 802.11 networks has not been studied."
  - [P11] "If the answer is no, then research efforts can study traffic on one hand-held only, saving hardware costs."
  - [P15] "The rest of this paper is organized as follows:"

### Related work
- Absent as a section. Related work is folded into the introduction [P5] and into the results [P48, P57].
- Moves: field survey of prior traffic models [P5]; comparison of own numbers to cited "signatures" [P48]; one cited finding used to explain an effect [P57].
- Tense: present perfect for the field ("There have been numerous studies of traffic models for popular PC games" [P5]); present for signatures ("which has a signature of sending data every 100 ms [4]" [P48]); past participle for one specific finding ("As found in [8]..." [P57]).
- Citations: about 16 in the whole paper, in brackets, placed at the end of a clause.

### Methodology (P28-P31, plus setup text in the Section 3.2 caption)
- Moves in order:
  - Instrument: a laptop, a card, a chipset, an OS, a driver, and a sniffer with version numbers [P28].
  - Limits: a list of three ways frames can be missed, each answered in turn ("For 1), ... For 2), ... For 3)...") [P29].
  - Procedure: single-player warm-up, two-player setup, then recorded runs [P30].
  - Environment: location, competing access points, channel, beacon interval, and a verification check [P31].
  - Testbed: device counts, power, ad hoc mode, and channel behavior, in the Section 3.2 caption [caption].
- Sentence shapes: passive or impersonal most of the time ("was performed", "was played first", "were used in the study", "it was verified that"). Present tense only for what the instrument is ("The sniffer is able to capture the entire frame"). Counts of devices are spelled out ("three 802.11 Access Points", "Two Sony PSPs"); technical values are numerals ("channel 6", "100 milliseconds").
- Templates:
  - "{Instrument} was performed using a {device} with {component}, running {software}."
  - "With {technique}, a challenge is that {limitation}."
  - "For {n}), {cause}, and for all experiments in the paper, {result}."
  - "Each {unit} was played first in {mode} to provide some familiarity with {item}."
  - "Upon analyzing {data}, it was verified that {check}."
- Quotes:
  - [P28] "The sniffer is able to capture the entire frame, including the MAC headers"
  - [P29] "With vicinity sniffing, a challenge is that the sniffer cannot record all frames that are tranmitted over the network."
  - [P30] "Each game was played first in single player mode to provide some familiarity with the gameplay."
  - [P31] "Upon analyzing the sniffing data, it was verified that there was no additional traffic, aside from the beacons"

### Results (P32-P58; subsections 4.1 to 4.4)
- Moves in order:
  - 4.1 Game phases (P32-P38): the claim that phases exist ("Our assertion is the fundamental phases are:"), then a bullet list of four phases, each with a definition, typical traffic, and a game example. Ends with the choice of the Play phase and a 50 second slice, plus an admitted gap ("insufficient data was gathered") [P32-P38].
  - 4.2 Turbulence (P39-P49): figure reading [P39-P41]; within-genre comparisons [P42]; broadcast mechanism with a Doom aside [P43-P46]; frame sizes and gaps [P47]; comparison to RTS and FPS signatures [P48]; implication for models [P49].
  - 4.3 Wireless link conditions (P50-P55): a proxy measure (PictoChat "bars") defined first, three conditions described by location, an anecdote about dropped connections [P54], then a mechanism tied to capacity [P55].
  - 4.4 Impact on other traffic (P56-P57): setup of a TCP download test, the observed drop, the phase in which it happens, then a cited mechanism [P56-P57].
- Sentence shapes: paragraphs open with a figure or a game name ("Figure 4 depicts...", "With the exception of PictoChat, ..."). Subject is the device or group ("the DS", "the PSP games", "the traces"), almost never a person. Interpretation starts with "Our analysis" or a mechanism clause.
- Tense: present for what the figures and traces show; past for procedure and for the cited finding.
- Templates:
  - "Figure {n} depicts the {measure} (in {unit}) for the {count} {items} used in the study."
  - "With the exception of {outlier}, all the {group} have visually similar {measure}, around {value}, with a low {spread}."
  - "{Group_a} have a much wider range of {measure} than {group_b}."
  - "{Outlier} has {measure} over {k} times that of {other}."
  - "As shown in Figure {n}, there is an immediate drop in {measure} for {flow}."
  - "The {observed_effect} is likely due to {mechanism}."
- Quotes:
  - [P39] "Figure 4 depicts the bitrate (in Kilobits per second) for the eight games used in the study"
  - [P40] "Surprisingly, PictoChat has bitrates over 3 times that of the other DS games."
  - [P41] "With the exception of PictoChat, all the Nintendo DS games have visually similar bitrates, around 175 Kbps"
  - [P57] "As found in [8], the drop in the throughput is likely due to the IEEE 802.11 Distributed Coordination Function (DCF)."

### Discussion
- Absent as a labeled section. Interpretation sits inside the results: broadcast cost to bystanders [P46], the rate-fairness mechanism [P57], and a closing sentence about the effect on Internet traffic: "These results illustrate how hand-held game consoles may affect Internet traffic sharing the same channel." [P57]

### Limitations
- Absent as a labeled section. Limitations sit in the methods and results:
  - Sniffer loss: "For 3) ethereal reports the number of packets missed due to being over-loaded, and for all experiments in the paper, it reported no drops." [P29]
  - Phase length not measured: "insufficient data was gathered to accurately determine the length of each phase" [P38].
  - Game mismatch, in the Table 1 caption: "there were no suitable equivalents (in terms of gameplay) for some of the selections" [caption].
  - Time-bound caveat, used three times: "At the time of this paper" [P18, P19, P69].

### Conclusion
- Moves in order:
  - Importance restated: "brings importance to the characterization of network game traffic" [P59].
  - Scope restated: "This paper analyzes the characteristics of eight 802.11 network games on two popular hand-held game consoles" [P59].
  - Main finding in one sentence about phases [P60].
  - Four numbered findings, each answering an introduction question ("Typical of other network games...", "In general, ...", "Games on the Nintendo DS have...", "The data frames sent...") [P61-P64].
  - Closing implications, one for broadcast and one for degraded links [P66].
- Sentence shapes: present tense. The numbered findings restate the intro's question numbers.
- Templates:
  - "Our analysis finds that {subject} go through {result}."
  - "This has implications for {stakeholder} since {reason}."
  - "{Platform_a} games have {property} similar to each other, while {platform_b} games vary considerably in {dimensions}."
- Quotes:
  - [P60] "Our analysis finds that hand-held network games go through distinct game phases"
  - [P64] "This has implications for Internet links in the near future"
  - [P63] "Games on the Nintendo DS have network turbulence similar to each other"

### Future work
- Moves in order:
  - Limit of scope: two-player only; "future work could study the network characteristics for play phases with multiple players" [P67].
  - Second extension: other phases of multi-player games [P67].
  - Third extension: interaction with Internet traffic, framed by a trend sentence ("The widespread growth of 802.11 suggests...") [P68].
  - Fourth extension: wide-area play once infrastructure games exist, framed by a conditional ("As infrastructure games become available...") [P69].
- Sentence shapes: "future work could" appears four times. Openers are a reason clause ("Since the hand-held devices themselves support up to 16 players...") or a conditional.
- Templates:
  - "Future work could {verb} the {measure} for {condition}."
  - "Since {device} support up to {n}, {extension}."
  - "As {precondition} become available, future work could include {study}."
- Quote: [P67] "Future work could also include a more detailed study of the network characteristics during other phases"

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure in the first clause, with what it plots and its unit: "Figure 4 depicts the bitrate (in Kilobits per second) for the eight games used in the study" [P39].
  2. Warn about the axes if they differ: "Note the PictoChat graph (Figure 4(a), top) has a higher y-axis scale than all the other graphs" [P40].
  3. Describe the visual pattern in words: "visually similar", "a much wider range", "a slightly higher variance" [P41].
  4. Anchor one number, usually approximate: "around 175 Kbps" [P41].
  5. Interpret, with a hedge if the cause is a mechanism: "As shown in Figure 8, there is an immediate drop in the throughput for the download" [P56], then "is likely due to" [P57].
  6. Panels are cited by letter in the captions ("In Figure 7(a), the Nintendo DS bitrates noticeably increase in variance" [caption]).
  7. Means and SDs are sent to a table without values in the prose: "Table 2 provides the means and standard deviations" [P39].
- Every distinct format used for statistics and numbers (each once):
  - Multiple: "over 3 times that of the other DS games" [P40]
  - Relative share: "World Tour Soccer generating 50% more traffic than the DS games" [P41]
  - Fraction of trials: "about 1 out of 2 times" [P54]
  - Frame share at a rate: "still sends about 85% of its frames at 11 Mbps" [P55]
  - Ceiling range: "frames are sent every 40 milliseconds at the most" [P47]
  - Ratio to a baseline: "less than half the throughput that might be expected" [P56]
  - Qualitative spread instead of SD: "a low standard deviation" [P41]
  - No p-values, confidence intervals, effect sizes, or M/SD pairs appear in the prose.
- Tense, person and hedging in results:
  - Present for figure content and for observed results ("The PSP does autorate down" [P55]).
  - Past for procedure and the cited finding.
  - Impersonal subjects. "Our analysis" only for interpretation. No "we" in results.
  - Hedges go on mechanisms, not on observations: "is likely due to" [P57], "may be attributable to" [P55], "could perhaps be explainable" [P40]. Observed facts are flat: "The connection never broke for the Nintendo DS Metroid game" [P54].
  - Before a number: a qualitative cue ("Surprisingly,", "visually similar"). After a number: a contrast or a verdict ("The initial assumption ... is totally incorrect" [P42]).
- Number load:
  - Values live mostly in prose for the results, and in Tables 2-4 for the full means. Figures carry the traces.
  - A typical results sentence carries 1-2 numbers, often one approximate value plus one comparison.
  - Most number-dense prose sentence: "The PSP does autorate down, but with a Bad connection, still sends about 85% of its frames at 11 Mbps with only 5% frames sent at each of 5.5 Mbps, 2 Mbps and 1 Mbps." [P55] (about 7 numbers). The quoted fragment is "still sends about 85% of its frames at 11 Mbps with only 5% frames sent".
  - Device specs (P16-P18) are the densest block in the paper.

## C. Characteristic words
1. however: "However, the Sony PSP games have a wider range of network turbulence" [P49]
2. moreover: "Moreover, although not depicted in the data" [P54]
3. furthermore: "Furthermore, it is unlikely that a model developed for a PC or console game will accurately fit" [P49]
4. generally: "The Play phase generally has moderate bitrates" [P35]
5. typically: "The Setup phase typically has minimal network traffic" [P33]
6. likely: "is likely due to the IEEE 802.11 Distributed Coordination Function" [P57]
7. may (hedge): "may be attributable to the differences in the 802.11 WLAN capacities" [P55]
8. appear to: "the PSP games Golf and Untold Legends appear to send much of their game data with broadcast frames" [caption]
9. perhaps: "This could perhaps be explainable if the images drawn on the stylus" [P40]
10. since (causal): "since little communication is required between the hand-helds" [P33]
11. surprisingly: "Surprisingly, PictoChat has bitrates over 3 times that of the other DS games." [P40]
12. totally (intensifier): "The initial assumption ... is totally incorrect" [P42]
13. considerably: "send frames considerably more frequently than a typical real-time strategy (RTS) game" [P48]
14. noticeably: "the game connection for the Nintendo DS is noticeably more robust" [P54]
15. slightly: "the PSP games have a slightly higher variance in their network bitrate" [P41]
16. visually: "all the Nintendo DS games have visually similar bitrates" [P41]
17. in general: "In general, the frames for all games studies are small and frequent" [P47]
18. thus: "Thus, the average throughput of all hosts is reduced" [P57]
19. instead: "Instead, the focus of our analysis is on network turbulence during the Play phases" [P38]
20. at the time of this paper: "At the time of this paper, there is insufficient documentation" [P19]

Note: "severely" (P4, "severely degraded") and "dramatic" (P4, "dramatic impact") are also used as intensifiers. They are less frequent than the list above.

## D. Against the reference profiles
- Short sentences (share) | matches advisor | rough, about 5 percent; few sentences under 10 words
- Paragraph | matches advisor | rough: most prose paragraphs run 3-5 sentences and 60-120 words (P1 has 6 sentences)
- One-sentence paragraphs | matches neither | rough: only P6 ("Using vicinity sniffing to capture 802.11 traffic, this paper investigates...") is a one-sentence prose paragraph, below both profiles
- "we" per 1k | matches neither | about 1 per 1k, e.g., "which we call turbulence" [P6]; below both
- "our" per 1k | matches neither | rough 2-3 per 1k, e.g., "Our assertion is the fundamental phases are" [P32]; below both
- Past-tense verb share | matches advisor | rough; results are mostly present, past clusters in the methods ("Each game was played first" [P30])
- Present-tense verb share | matches advisor | rough; results and background are present ("Figure 4 depicts..." [P39])
- Related work tense | matches advisor | present perfect and present: "There have been numerous studies..." [P5], "has a signature of sending data every 100 ms" [P48]
- Hedges per 1k | matches advisor | rough 10-12 per 1k: "is likely due to" [P57], "perhaps" [P40]
- Subordinator-initial sentences | matches advisor | rough, about 6 percent, e.g., "Since DCF provides all hosts..." [P57]
- Transition-initial sentences | matches neither | rough, about 10 percent (about 15 of 150), above both: "Moreover, although not depicted..." [P54]
- "since" per 1k | matches neither | about 3 per 1k, above both: "since little communication is required" [P33]
- "while" per 1k | matches neither | about 4 per 1k: "while the Bad connection would break" [P54]
- Citation rate per 1k | matches advisor | about 16 citations in about 2,400 words (about 7 per 1k): "[2, 3, 6, 10, 12]" [P5]
- Oxford comma share | matches neither | about 1 of 4 serial lists: "bitrate, frame size, frame frequency, and fraction of broadcast traffic" [P63] against "management, control and data frames" [P28]
- Spaced units ("25 ms") per 1k | matches student | dense spaced units: "11 Mbps", "175 Kbps", "100 milliseconds" [P31]
- "ms" per 1k / "milliseconds" per 1k | matches neither | "ms" about 1 per 1k (once, "every 100 ms" [P48]); "milliseconds" about 2.5 per 1k, above both
- Decimals per 1k | matches neither | rare, about 1 per 1k ("5.5 Mbps", footnote 4)
- Headline N | matches student | spelled-out counts in the caption: "Two Sony PSPs and two Nintendo DSes" [caption]; "eight 802.11 network games" [P59] (weak)
- Person noun | matches student | "players" throughout, e.g., "the hosting player would select the track" [P33]; "users" only in 4.1 ("selected by the users") [P33]
- Descriptives | matches neither | prose gives no M/SD; "Table 2 provides the means and standard deviations" [P39]
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | noun phrases with no final period: "Figure 1: Nintendo DS", "Table 3: Percentage of Frames Sent by Broadcast" [captions]
- Definition before use | matches student | unit defined inside the figure paragraph: "(in Kilobits per second)" [P39]
- Conclusion future work | matches student | "future work could study the network characteristics" [P67]
- Roadmap | matches student and advisor | one sentence, semicolon-joined: "Section 2 provides background...; Section 3 describes..." [P15]
- Method sentence about the design | matches neither | passive and impersonal: "was performed using a Dell Inspiron 8600 laptop" [P28]; "were used in the study" [caption]; no "we designed"
- Numbers per 100 words | matches neither | rough, above both: number-dense in P16-P18 and in the results

## E. If a writer with the student's habits imitated this paper
1. Writing "we designed and executed" as the method opener. This paper uses the device or the passive: "Sniffing ... was performed using a Dell Inspiron 8600 laptop" [P28].
2. Adding a serial comma to every list (the student's 86 percent habit). This paper mostly omits it: "setting up, synchronizing data, playing and transitioning" [P60]. Keep the one-off comma only where the list is long, as in [P63].
3. Writing "25 ms" and "ms" throughout. This paper spells "milliseconds" in prose ("every 100 milliseconds (the default)" [P31]) and uses spaced rate units ("11 Mbps").
4. Adding "(M = 21.6, SD = 5.5)" and effect sizes to prose. This paper gives no M/SD and no effect sizes in the text; the figures carry the spread ("a low standard deviation" [P41]).
5. Writing captions as full sentences with final periods. This paper's captions are noun phrases with no final period: "Figure 3: Example of Network Traffic for Several Game Phases" [caption].
6. Avoiding "since" and "while" as clause openers. This paper uses both more than the student does: "since little communication is required" [P33], "while the Bad connection would break" [P54].
7. Opening sentences flat, with no connective. This paper opens about 10 percent of sentences with "However,", "Moreover,", "Furthermore,", "Thus,": "However, the Sony PSP games have a wider range" [P49].
8. Putting hedges on observed data ("appears to be 175 Kbps") or leaving mechanisms unhedged. This paper hedges mechanisms and states observations flatly: "is likely due to" [P57] after "there is an immediate drop" [P56].

## F. Register and word choice
- Academic vocabulary (formal word, where a plainer word exists):
  1. investigates (for "studies"): "this paper investigates the network characteristics" [P6]
  2. characterization (for "description"): "networking characterization for hand-held games" [P5]
  3. ascertain (for "find out"): "insufficient documentation to ascertain whether the PSP is fully compliant" [P19]
  4. befitting (for "suited to"): "befitting the interactive nature of computer games" [P47]
  5. illustrate (for "show"): "These results illustrate how hand-held game consoles may affect" [P57]
  6. attributable (for "caused by"): "may be attributable to the differences in the 802.11 WLAN capacities" [P55]
  7. assertion (for "claim"): "Our assertion is the fundamental phases are" [P32]
  8. determined (for "found"): "it was determined that network games go through different phases" [P32]
  9. verified (for "checked"): "it was verified that there was no additional traffic" [P31]
  10. preliminary (for "early"): "preliminary analysis of hand-held networking performance" [P50]
  11. intermittent (for "on and off"): "intermittent connections for PSP under degraded conditions" [P55]
  12. rigorously (for "carefully"): "Future study that rigorously expands upon the preliminary interactions" [P68]
  13. perceived (for "apparent"): "perceived steady state for a networked game" [P60]
  14. significantly (for "a lot"): "most of the games have significantly different network characteristics" [P1]
  15. severely (for "badly"): "the performance of all WLAN hosts is severely degraded" [P4]
- Nominal style (nominalizations, verbatim):
  1. "networking characterization for hand-held games" [P5]
  2. "the characterization of network game traffic" [P59]
  3. "a preliminary investigation examines the impact" [P56]
  4. "perhaps even periodic re-synchronization of data" [caption]
  5. "broadcasts cause interruptions for all computers" [P66]
  6. "variance in their network bitrate" [P41]
  7. "the performance of all WLAN hosts is severely degraded" [P4]
  8. "a steep rise in the frame size distribution around 100 bytes" [caption]
- Plain spots:
  1. "Surprisingly, PictoChat has bitrates over 3 times that of the other DS games." [P40]
  2. "For example, in a race game, the hosting player would select the track and number of laps" [P33]
  3. "is totally incorrect" [P42]
- Verbs:
  - (a) what the study or authors do: investigates [P6], examines [P1], analyzes [P59], assess [P50] ("to generally assess the connection quality"), describes [P15], summarizes [P15], presents [P15], concentrated [P67], seeks [P7], measured [P39].
  - (b) what the data show: shows [P1], depicts [P39], illustrate [P57], finds [P60], suggests [P49], provides [P39], revealed [P9], verified [P31], reports [P29], appears [caption].
  - Four most typical, with one quote each:
    - shows: "Analysis of a variety of games from several different genres shows that" [P1]
    - depicts: "Figure 4 depicts the bitrate (in Kilobits per second)" [P39]
    - finds: "Our analysis finds that hand-held network games go through distinct game phases" [P60]
    - illustrate: "These results illustrate how hand-held game consoles may affect Internet traffic" [P57]
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "Surprisingly, PictoChat has bitrates over 3 times that of the other DS games." [P40]
  2. "The initial assumption that golf may have network turbulence similar to that of chat is totally incorrect" [P42]
  3. "Our assertion is the fundamental phases are:" [P32]
  4. "Typical of other network games, hand-held network games make frequent sends of small frames of data." [P61]
  5. "The evidence suggests it may be possible to use one model to represent 802.11 traffic for all Nintendo DS games." [P49]
