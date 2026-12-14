# Voice: Thin to Win? Network Performance Analysis of the OnLive Thin Client Game System (C-Conf-2012_onlive)
claypool_first | 2012 | NetGames, Proceedings of the 11th ACM Network and System Support for Games (Conference)
## A. Section by section
### Abstract
- Moves: background, thin clients renewed [P1]; motivation for models and planning [P1]; gap, "This paper provides the first detailed study" [P1]; method, "Carefully designed experiments measure OnLive game traffic" [P1]; findings, "Results indicate OnLive rapidly sends large packets downstream" [P1]; implication, "a useful beginning" [P1].
- Sentence shapes: 7 declaratives, 20 to 30 words, present tense. Subjects are the system, the paper, or the experiments. No "we", no numbers.
- Templates:
  - "This paper provides the first detailed study of {topic} for {system}, a commercially available {class} system."
  - "Carefully designed experiments measure {system} traffic for several {groups}, analyzing the {metrics}."
  - "Results indicate {system} rapidly sends {feature} {direction}, similar but still significantly different than {baseline}."
- Quote: "OnLive less frequently sends much smaller packets upstream, significantly different than traditional game client traffic." [P1]
### Introduction
- Moves: industry size with a forecast cited [P2]; broadband trend [P2]; thin client resurgence [P3]; two named companies [P3]; need for traffic knowledge [P4]; prior work cited in groups [P4]; gap, "to the best of our knowledge" [P4]; scope with "turbulence" defined inline [P5]; four numbered research questions, each with an answer in parentheses [P6-P10]; one-sentence roadmap [P11].
- Sentence shapes: long openers, often participial or prepositional ("Using sniffing to capture OnLive traffic, this paper investigates"). Research questions follow a question, reason, parenthetical answer frame.
- Templates:
  - "{Industry} has seen tremendous growth in recent years and is forecasted to be over {figure} by {year} [{n}]."
  - "In order to {goal}, it is important for {audience} to have knowledge of {object} caused by {new thing}."
  - "Using {instrument} to capture {traffic}, this paper investigates {measure}, which we call {term}."
- Quote: "If the answer is no, then research efforts can study traffic on one game genre only, saving costs." [P8]
### Related work
- Moves: two named prior studies and their finding, latency over capacity [P12]; scope limit, "predominantly pertain to traditional applications" [P12]; one thin client system described [P13]; one methodology compared, with its finding [P14]; positioning, "Our work complements previous work" [P15].
- Sentence shapes: present tense for cited authors, citation as subject ("Lai and Nieh [9] use"). Own earlier work is third person with a citation ("Previous work [17] has shown"). About 4 short paragraphs.
- Templates:
  - "{Author} and {Author} [{n}] use a novel {technique} to evaluate {system}."
  - "{Author} et al. [{n}] propose a {system} designed specifically for {use}."
- Quote: "the authors find that frame rate is more critical to gameplay than frame distortion." [P14]
### Methodology (Sec. II.A to II.D; tagged related_work but these are methods)
- Moves: selection rule from a cited genre classification [P16]; constraints on availability and popularity [P16]; YouTube and Skype as baselines [P17]; pilot-set session length [P18]; one game script per game [P20-P22]; capture setup [P23-P25]; parameter list and runs [P26-P27].
- Sentence shapes: past tense and passive for procedure ("Games were chosen", "was started"). Game descriptions use "The player" as subject. Clause-first openers ("Based on these runs, it was determined").
- Templates:
  - "{Items} were selected from {group}, with {criterion} as the main criterion."
  - "Pilot studies captured {traces} for varying lengths in order to determine {goal}."
- Quote: "Based on these runs, it was determined 2.5 minutes of gameplay was long enough" [P18]
### Results (Sec. IV.A to IV.D)
- Moves: protocol fact from traces, "Our traces show OnLive uses UDP" [P28]; metric scope with headers included [P28-P29]; figure reading with a mode and a percentage [P30]; hedged cause, "probably due to the nature of the encoding" [P30]; scope cut for space [P33]; capacity, then latency and loss results [P34-P35]; frame rate table with a loss note [P36]; one-sentence streaming intro [P37].
- Sentence shapes: present for findings, past for procedure. The figure, the data or the system is the subject. Facts stacked with commas.
- Templates:
  - "Figure {n} depicts {comparison} for {conditions}, with {reference} for comparison."
  - "{System} yields a bitrate of about {value} {unit}, with a further restriction to {value} dropping it to {value}."
  - "There is {a slight / little apparent} {effect} on {metric} to {added factor}."
- Quote: "OnLive responds to loss scenarios, both 1% and 1.5%, by playing the video out at reduced frame rates" [P36]
### Discussion (IV.E "Summary", tagged conclusion)
- Moves: purpose, "seeks to put OnLive turbulence in the context of other interactive applications" [P38]; full comparison skipped for space [P38]; medians for a few measures [P38]; ranked comparison across genres, video and virtual environments [P39-P40]; implication for network planning [P40].
- Sentence shapes: ranked comparisons with "x" ratios. Turns on "Thus," or "This is perhaps expected". Longest sentences in the paper (25 to 40 words).
- Templates:
  - "{Group A} have much greater {metric} than {Group B}, with about {x}x greater {metric}."
  - "Thus, any switch to {new system} from {old system} must take into account a significant change in {aspect}."
- Quote: "In general, traditional network games have relatively low turbulence" [P40]
### Limitations
- Absent. No section. The only caveat is "due to space constraints", used to cut content [P33, P37, P38].
### Conclusion and future work
- Moves: restate problem [P41]; restate contribution, "a detailed study" of one commercial system [P42]; findings, "Analysis shows OnLive traffic has downstream turbulence" [P43]; future work [P44]; data URL [P44-P45].
- Sentence shapes: findings open with "Analysis shows". Future work opens with "Future work can include". No "our future work".
- Templates:
  - "Future work can include {task}, possibly {extension}."
  - "The measurement data can be used to build {artifact}."
- Quote: "Future work can include testing additional games, possibly expanding the selection in the genres chosen" [P44]
## B. Results reporting
- Step by step: (1) name the figure with "depicts": "Figure 4 depicts a comparison of the inter-packet time CDFs for the three games" (caption text); (2) define axes in one sentence, inside the figure paragraph: "The x-axis is the measurement time in seconds, and the y-axis is the bitrate in Kb/s." (caption text, Fig. 2); (3) give the reading: "The trendlines all look similar" [P30]; (4) give one number: "about 40% of all packets, is 1414 bytes" [P30]; (5) add a hedged cause: "possibly because of the relatively similar camera angles" (caption text, Fig. 2).
- Formats (each once): percent with "about" ("about 40% of all packets" [P30]); ratio "to 1" ("about 2.8 to 1", caption text, Fig. 10); "x" ratio ("about 100x greater bitrates" [P39]); paired capacity "5:1 Mb/s" [P34]; frame rate "60 f/s" [P36]; sampling "1 out of every 200 points" (caption text, Fig. 7); spelled-out "tens of milliseconds" (caption text, Fig. 4); labeled "(mean values)" and "(medians)" in table captions.
- Tense and hedging: present for what figures and data show; past for procedure ("was used"). "We" does not appear in results; "Our" is the subject of findings. Hedges come before numbers ("about", "roughly") or causes ("probably", "possibly", "perhaps").
- Number load: values sit in prose, long captions, and four tables. A typical results sentence carries 2 to 3 numbers. Most dense: "Restricting the bitrate to 10 Mb/s (roughly, that of a typical residential broadband link in the U.S.) on the downlink yields a bitrate of about 4200 Kb/s, with a further restriction to 5 Mb/s dropping the bitrate to just over 2000 Kb/s." [P34]
## C. Characteristic words
1. "depicts": "Figure 8 depicts UT bitrates" (caption text). 2. "about": "yields a bitrate of about 4200 Kb/s" [P34]. 3. "roughly": "(roughly, that of a typical residential broadband link" [P34]. 4. "probably": "probably due to the nature of the encoding" [P30]. 5. "possibly": "possibly because of the relatively similar camera angles" (caption text, Fig. 2). 6. "perhaps": "This is perhaps expected given that" [P39]. 7. "Thus,": "Thus, any switch to thin client games" [P39]. 8. "However,": "However, OnLive responds to loss scenarios" [P36]. 9. "Overall,": "Overall, OnLive traffic is quite asymmetric" (caption text, Table II). 10. "Instead,": "Instead, median values are summarized" [P38].
11. "In general,": "In general, traditional network games have relatively low turbulence" [P40]. 12. "In fact,": "In fact, YouTube finishes the video download in about 90 seconds" (caption text, Fig. 10). 13. "Since": "Since the focus of this paper is on network turbulence" [P36]. 14. "while": "while thin game clients receive game frames" [P39]. 15. "significantly": "significantly greater turbulence, with 2x greater bitrates" [P39]. 16. "slight(ly)": "There is a slight decrease in variance" [P34]. 17. "relatively": "relatively comparable visual graphics quality" [P16]. 18. "much": "much greater turbulence across all genres" [P39]. 19. "Note,": "Note, for easier readability, only 1 out of every 1000 points are plotted." [P30]. 20. "the authors find": "the authors find that frame rate is more critical" [P14].
## D. Against the reference profiles
Mean sentence length | skipped (no clear evidence)
Short sentences (share) | matches advisor | rough: about 8% under 10 words, e.g. "The trendlines all look similar." [P30]
Paragraph | matches neither | body paragraphs run 90 to 130 words over 4 to 5 sentences (P40 has five)
One-sentence paragraphs | matches neither | rough: about 10% of paragraphs, below both profiles
"we" per 1k words | matches neither | about 1 per 1k: "which we call turbulence" [P5]
"our" per 1k words | matches advisor | about 4 per 1k: "Our work complements previous work" [P15]
Past-tense verb share | matches advisor | past confined to methods: "was selected", "was determined" [P17-P18]
Present-tense verb share | matches advisor | "This paper provides", "Results indicate", "Figure 8 depicts"
Related work tense | matches advisor | present: "Lai and Nieh [9] use", "Winter et al. [12] propose"
Own earlier work | matches advisor | third person with citation: "Previous work [17] has shown a marked dropoff" [P36]
Hedges per 1k | matches neither | rough: about 2 to 3 per 1k ("perhaps expected" [P39]), below both
Subordinator-initial sentences | matches advisor | rough: about 7%, e.g. "Since the focus of this paper" [P36]
Transition-initial sentences | matches advisor | rough: about 6%, e.g. "Thus, any switch" [P39], "Instead," [P38]
"since" per 1k | matches advisor | about 0.9 per 1k: three uses [P33, P36, P40]
"while" per 1k | matches advisor | about 1.5 per 1k: "while thin game clients receive game frames" [P39]
Citation rate per 1k | matches neither | rough: about 10 per 1k, above both profiles
Oxford comma share | matches advisor | mixed, about half: "first person avatar, third person avatar, and omnipresent" [P16] vs "bitrates, packet sizes and inter-packet times" [P7]
Spaced units ("25 ms") per 1k | matches student | rough: many spaced units ("5 Mb/s", "60 f/s")
"ms" / "milliseconds" per 1k | matches advisor | "ms" absent; "milliseconds" spelled out, about 1.5 per 1k
Decimals per 1k | matches advisor | rough: about 3 per 1k, e.g. "6.3 Mb/s" (caption text, Fig. 2)
Person noun | matches student | "The player then competed for weapons" [P20]; "players" once [P43]
Effect sizes | matches advisor | none reported
Caption style | matches advisor | short captions "Fig. 2: Downstream bitrate", no final period
Definition before use | matches student | axes defined inside the figure paragraph (caption text, Fig. 4)
Conclusion future work | matches student | "Future work can include testing additional games" [P44]
Roadmap | matches advisor and student | one semicolon-joined sentence [P11]
Method sentence about the design | matches advisor | "Using sniffing to capture OnLive traffic, this paper investigates" [P5]; no "we designed"
Numbers per 100 words | matches student | rough: about 3.5 to 4 per 100 words in results
## E. If a writer with the student's habits imitated this paper
1. Writing "we designed and executed" to open the method. This paper uses "Carefully designed experiments measure" [P1].
2. Writing related work in past tense ("found", "showed"). Here: "Lai and Nieh [9] use a novel benchmarking technique" [P12].
3. Writing "players" as the default noun. This paper writes "The player then competed" [P20].
4. Writing "ms" in prose. This paper spells it out: "tens of milliseconds" (caption text, Fig. 4).
5. Writing captions as full sentences with a final period. Short captions here are noun phrases ("Fig. 5: Upstream bitrate").
6. Stating causes as facts. This paper hedges: "probably due to the nature of the encoding" [P30].
7. Using the serial comma in every list. This paper is mixed: "bitrates, packet sizes and inter-packet times" [P7].
8. Writing flat declaratives. This paper opens often with "Since", "While", "Thus", "Instead", or a participial clause ("Using sniffing to capture OnLive traffic") [P5].
## F. Register and word choice
Academic vocabulary (formal, then plainer):
1. ascertain (find out): "In order to ascertain if turbulence for OnLive varies" [P16]. 2. representative (typical): "representative games from three different genres were selected" [P16]. 3. owing to (because of): "owning to the frequent updates required to display video" [P40] (sic). 4. substantially (well): "substantially above full-motion video rates" [P36]. 5. moreover (also): "and, moreover, such analysis would likely not be informative" [P38]. 6. prominent (popular): "a prominent, commercial thin client game system" [P42]. 7. depicts (shows): "Figure 8 depicts UT bitrates" (caption text). 8. predominantly (mostly): "predominantly pertain to traditional applications" [P12]. 9. pertain to (relate to): "pertain to traditional applications and not necessarily thin clients" [P12]. 10. subsequent (later): "for subsequent experiments, UT is used" [P33]. 11. leveraging (using): "Leveraging previous research allows comparison" [P42]. 12. comparable (similar): "relatively comparable visual graphics quality" [P16]. 13. dominates (exceeds): "downstream OnLive traffic dominates that of upstream" [P33]. 14. perturbations (changes): "Network Perturbations" (heading IV.B). 15. in relation to (about): "analyzes our results in relation to the questions posed above" [P11].
Nominal style: "the measurement testbed" (caption text, Fig. 1); "emulation of a wide variety of network conditions" (caption text, Fig. 1); "frame distortion" [P14]; "the quality of service requirements" [P40]; "frequent transmission of large packets" [P40]; "a slight decrease in variance" [P34]; "the game classification described in [15]" [P16]; "a representation of a multiplayer virtual environment" [P38].
Plain spots: "The trendlines all look similar" [P30]; "Note, for easier readability, only 1 out of every 1000 points are plotted." [P30]; "In general, traditional network games have relatively low turbulence" [P40].
Verbs, (a) study or authors: investigates, measure, provides, seeks, analyzes, captured, selected, compares, depicts, used. Typical: "This paper provides the first detailed study" [P1]; "Carefully designed experiments measure OnLive game traffic" [P1]; "Figure 8 depicts UT bitrates" (caption text); "This section compares OnLive turbulence to that of Skype and YouTube" [P37].
Verbs, (b) data: show, indicate, look, yields, reduces, appears, suggests, dominates, has shown. Typical: "Results indicate OnLive rapidly sends large packets downstream" [P1]; "Our traces show OnLive uses UDP for both downstream and upstream game traffic" [P28]; "The trendlines all look similar" [P30]; "yields a bitrate of about 4200 Kb/s" [P34].
One-sentence fingerprint (verbatim, 25 words or fewer):
1. "This paper provides the first detailed study of the network characteristics of OnLive, a commercially available thin client game system." [P1]
2. "Our traces show OnLive uses UDP for both downstream and upstream game traffic." [P28]
3. "The trendlines all look similar, probably due to the nature of the encoding of the display images sent from the server to the client." [P30]
4. "Thus, any switch to thin client games from traditional client games must take into account a significant change in the network traffic." [P39]
5. "Analysis shows OnLive traffic has downstream turbulence similar to high-definition, live video, with large, frequent packets and high bitrates." [P43]
