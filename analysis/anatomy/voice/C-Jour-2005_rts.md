# Voice: The Effect of Latency on User Performance in Real-Time Strategy Games (C-Jour-2005_rts)
claypool_first | 2005 | Elsevier Computer Networks (Journal)

Counts below are rough, from reading the extracted text (about 82 paragraphs, roughly 8k to 9k words). Paragraph ids are [P#]. Captions and table notes come from the extracted caption list, not the body.

## A. Section by section

### Abstract [P1]
- Moves in order:
  - Problem: latency is a known problem for interactive applications, and network games make it matter more.
  - Gap: FPS games have been measured, RTS games have not ("there has been no systematic investigation").
  - Method: user studies on three RTS games, with play split into explore, build and combat.
  - Findings: modest correlation for exploration, very weak for building and combat, negligible overall effect.
  - Explanation: the result is credited to RTS game play favoring strategy ("We attribute this somewhat surprising result").
- Sentence shapes: 7 sentences, all long (about 20 to 30 words). Openers: "Latency on the Internet is", "The growth in interactive network games", "Classes of network games such as", "While previous work has measured", "In this work, we design and conduct", "As a foundation for the research". Mostly present tense, with "we" as the actor. The gap sentence uses "While" as a subordinator opener.
- Templates:
  - "In this work, we {verb} user studies that measure the impact of {factor} on {outcome}."
  - "While previous work has measured {factor} on {class A}, there has been no systematic investigation of {factor} on {class B}."
  - "We find {hedge} correlations between {x} and {y} for {component}, but very weak correlations for {others}."
  - "Overall, the effect of {factor}, while noticeable to users, has a negligible effect on {outcome}."
- Quotes:
  - "In this work, we design and conduct user studies that measure the impact of latency on user performance" [P1]
  - "We find modest statistical correlations between user performance and latency for exploration" [P1]
  - "Overall, the effect of even very high latency, while noticeable to users, has a negligible effect on the outcome of the game." [P1]
  - "We attribute this somewhat surprising result to the nature of RTS game play" [P1]

### Introduction [P2-P10]
- Moves in order:
  - Growth of the Internet with user numbers [P2]: "Over the past decade, the Internet has grown in popularity and capability at exceptional rates."
  - Application taxonomy by latency and throughput [P3]: "Characterizing the behavior of these applications involves studying the key metrics of latency and throughput."
  - Why it matters [P3]: "Knowing how these real-time applications react to latency and loss is the crucial first step".
  - Game industry size and stakeholders [P4]: "The most popular real-time applications are multi-player network computer games".
  - Stakeholder consequence [P4]: "if established latency requirements and any associated trade-offs were known, ISPs could establish tariffs".
  - Genre definitions [P5]: "FPS games, first made popular by Doom, have the player view the world through the eyes of a character."
  - Gap, with prior work listed by bracket [P6]: "quantitative studies of the effects of latency on RTS games have been lacking."
  - Why RTS differs from FPS [P6]: "In many RTS games, the positioning and timing is more forgiving because, for instance,"
  - Scope and games [P7]: "This work studies the effect of latency on user performance and network traffic".
  - Method summary [P8]: "We then develop multiple criteria for measuring user performance in RTS games".
  - Headline findings [P9]: "We find that latencies up to several seconds have little effect on the final outcomes".
  - Roadmap [P10]: one sentence, sections joined by semicolons ("The rest of this paper is organized as follows:").
- Sentence shapes: long, 25 to 40 words typical. Openers in order of frequency: "The", "In", "This", "We", "Over the past decade", "Two of the most", "While", "Although". Present tense for claims about the field, past for historical stats ("In 1997, there were 36.6 million homes"). Sentences in P2 and P4 carry 4 to 6 numbers. Parentheses are used for glosses ("(the first person)", "(FPS)") and for acronyms, not for hedges.
- Templates:
  - "Over the past decade, {subject} has grown in {dimension} at {rate} rates."
  - "{Class} applications {verb} {metric}, but are less tolerant of {factor} than {others}."
  - "Knowing how {x} react to {factor} is the crucial first step in {goal}."
  - "{Stakeholders} could {action} if {condition} were known."
  - "We then develop {method} for {task} and use these in {experiments} to determine {outcome}."
- Quotes:
  - "Emerging real-time applications such as IP telephony and networked games typically have the lowest throughput requirements" [P3]
  - "quantitative studies of the effects of latency on RTS games have been lacking" [P6]
  - "We focus initially on Warcraft III, providing in-depth analysis across application, network and user levels." [P8]
  - "The data suggests that RTS games should be placed in a different QoS class than applications with stringent latency constraints" [P9]

### Background (section 2, P11-P16; no separate related work section)
- Moves in order:
  - Genre mechanics [P11]: "In RTS games, players construct buildings and fighting units, and issue commands".
  - Architecture [P12]: "RTS games typically use a centralized server in a client-server architecture with at most 10 s of participants".
  - Races and grouping [P13]: "There are a number of ways in which players can be competitively grouped."
  - Example figure [P14]: "As an example of RTS game play, Fig. 1 shows a Warcraft III screenshot".
  - Control taxonomy [P15-P16]: "Unit control can be broken up into three subcategories: building, exploration, and combat."
- Related work: none as a section. Prior work sits in the introduction ([P6] lists brackets for car racing, custom games, FPS games, general awareness) and in short inline comparisons (P31: "dead reckoning [9] or client-side predictions [3]").
- Sentence shapes: opening "In RTS games," and "RTS games typically". Present tense for how the genre works. Third-person actor ("players", "the game") rather than "we".
- Templates:
  - "In {genre} games, {actors} {verb} {objects}, and {verb} {commands}."
  - "{Genre} games typically use {architecture} with at most {n} {participants}."
  - "{Component} allows {actors} to {goal} and {goal}."
- Quotes:
  - "Unit control can be broken up into three subcategories: building, exploration, and combat." [P16]
  - "There are a number of ways in which players can be competitively grouped." [P13]

### Methodology / system (section 3, P17-P37)
- Moves in order:
  - Roadmap for the method [P17-P18]: bullet list of steps ("Categorize user interactions", "Determine criteria", "Construct an environment").
  - Hypothesis from pilots [P19]: "Since all components require user interaction, we hypothesized that under each component, user performance would degrade as latency increased."
  - Map design, one per component [P20-P23]: "For the Warcraft III combat map (Fig. 2 (right)), we designed a small player versus player arena".
  - Performance criteria [P24]: "We sought to devise general methods of game performance that could be applied to any RTS game."
  - Testbed hardware [P25-P26]: "Computer B was a Pentium-2 350 MHz with 256MB of RAM," and compatibility check.
  - Network emulation [P27]: "NIST Net allows emulation of a wide variety of network conditions by giving control at the IP level"
  - Pilot studies [P28-P32]: observations about latency compensation, stated as two numbered findings ("First," / "Second,").
  - Experimental runs and range [P33]: "we concentrated our data points on ranges of more typical latencies [1]"
  - Traffic model [P34]: "Command data is only transferred upon the issuance of a command, and never again during the life of the event."
  - Analysis plan [P35-P37]: "We analyzed our experimental data at three levels:" followed by section pointers.
- Sentence shapes: past tense for what was done ("we designed", "we divided", "we determined", "we concentrated"). Present tense for the system's behavior ("the game does not use handicapping"). Active, "we" as actor for choices, passive for fixed setup ("was installed", "were sent"). Equipment sentences are dense with numbers.
- Templates:
  - "We {verb} {n} {units} in {arrangement}, with {resource} available for {purpose}."
  - "We {verb} {tool} on {machine} to {induce} {condition} for {one} machine."
  - "From these pilot studies, we made {n} important observations about {topic}:"
  - "We sought to devise general methods of {measure} that could be applied to any {genre}."
- Quotes:
  - "Although computer B was only 350 MHz, the graphics cards and extra memory that it contained made up for this slight deficiency" [P26]
  - "We found both players did equally well, gaining gold and inflicting damage at exactly the same rate." [P28]
  - "The lagged player has events executed later by an amount equal to the induced latency." [P30]
  - "We sought to devise general methods of game performance that could be applied to any RTS game." [P24]

### Results: Warcraft III and generalization (sections 4 and 5, P38-P73)
- Moves in order:
  - Building result [P38]: "Fig. 4 illustrates the effect of latency on the total time required to construct every building".
  - Figure reading [P38]: "The graph shows the build time versus latency for all runs, as well as a best-fit line for the data."
  - Magnitude in context [P38]: "Latency values of up to 3.5 s increase total build time by at most 14 seconds".
  - Statistic and caveat [P38]: "The coefficient of determination is 0.05, indicating there is little statistical correlation".
  - Caveat about real games [P38]: "A real game would have a longer game time and produce different numbers of buildings".
  - Conclusion [P38]: "Our conclusion is that any effect latency may have on building would have no significant impact".
  - Exploration result [P39]: "Fig. 5 illustrates the effect of latency on the exploration of our test map."
  - Explanation of a pattern [P39]: "We attribute this to the player learning the map, gaining from the knowledge in subsequent games."
  - Insignificance in real games [P39]: "the effect of an additional 6 s of exploration time for every 100 ms of latency would be insignificant in a real game."
  - Player adaptation [P39]: "it is likely that high latency players in a real game may try to adapt to the latency"
  - Combat result [P40]: definition sentence, then the coefficient, then "Thus, we conclude that latency has little effect on the individual units in combat."
  - Variable latency [P41-P42]: "While the previous studies measured the effects of fixed latency on user performance, we also examined".
  - Overall combat [P43]: "we find that the effect of latency on the outcome of a Warcraft III game is negligible over a range of practical latencies."
  - Implications [P44]: "a better understanding of network game traffic can help design networks".
  - Traffic setup [P45]: "We packet traced three full (20-30 min) games, two played over Battle.net and one played over a LAN."
  - Bitrate [P46-P47]: "Overall, the variance in network bitrate for all three traces is similar".
  - Packet timing [P48]: "Warcraft III sends out packets at regular intervals." then "Table 2 shows the inter-packet times that we observed".
  - Combat traffic [P50-P53]: "The 0 ms latency combat game produces about the same bitrate as does the full LAN game, shown in Fig. 9."
  - Player perception [P54-P56]: "While we did not provide a way to quantify player perceptions, we did note player comments".
  - Summary [P57]: "Thus, while latency does not necessarily affect the outcome of a Warcraft III game, if high enough, perceived latency does affect a users gaming experience."
  - Generalization setup [P58-P63]: the two extra games, versions, requirements, unit points, and the same three analysis levels.
  - Building and exploration on the other games [P64-P65]: "Combined with the data on building in Warcraft III (Section 4.1.1)".
  - Combat on other games [P66-P67]: "For both maps, the coefficient of determination is extremely low (0.04 and 0.02)".
  - Traffic on other games [P68-P71]: "For AoM, the mean bitrate is similar across all latencies, with the variance rising slightly".
  - Perception on other games [P72-P73]: "For both AoM and CCG, induced latencies under 500 ms were not noticeable in that the game appeared to run smoothly."
- Sentence shapes: results prose is present tense ("shows", "illustrates", "is", "suggests"). Past tense appears only for procedure ("we packet traced", "were", "removed"). Openers: "Fig.", "The graph", "The overall", "Under conditions", "Overall,", "Thus,", "In fact,", "Combined with". Sentences average around 22 to 30 words with 2 to 4 numbers each. Parentheses hold the coefficient or the sample count. Active "we" appears for conclusions ("we conclude", "we find").
- Templates:
  - "Fig. {n} illustrates the effect of {factor} on {measure} for {condition}."
  - "The graph shows the {y} versus {x} for all runs, as well as a best-fit line for the data."
  - "The coefficient of determination is {r}, indicating there is little statistical correlation between {x} and {y}."
  - "The {measure} is the {group A} {metric} minus the {group B} {metric}."
  - "Our conclusion is that {factor} would have no significant impact on {outcome} in typical {context}."
- Quotes:
  - "The graph shows the build time versus latency for all runs, as well as a best-fit line for the data." [P38]
  - "The overall correlation between explore time and latency is modest (0.63), but can be high (0.95) for individual users." [P39]
  - "For AoM, the mean bitrate is similar across all latencies, with the variance rising slightly at 1000 ms of added latency." [P69]
  - "Thus, we conclude that latency has little effect on the individual units in combat." [P40]

### Conclusion (section 6, P74-P76)
- Moves in order:
  - Restate importance [P74]: "Understanding the effects of latency on application performance is important in order to design networks".
  - Restate what was done [P75]: "In this work, we investigated the effects of latency on user performance for three of the most popular RTS games."
  - Restate decomposition [P75]: "We divided RTS games into their fundamental components of building, exploration and combat".
  - Main result [P76]: "We find that overall user performance is not significantly affected by Internet latencies ranging from hundreds of milliseconds to several seconds."
  - Qualification of the one effect [P76]: "There is some statistical correlation between latency and the exploration game component, but the overall impact is minimal".
- Sentence shapes: short paragraphs, 2 to 3 sentences, opening with "In this work," or "We find". Present tense for findings, past for what the study did ("we investigated", "we divided").
- Templates:
  - "In this work, we {verb} the effects of {factor} on {outcome} for {n} {games}."
  - "We find that {outcome} is not significantly affected by {range} of {factor}."
  - "There is some statistical correlation between {x} and the {component}, but the overall impact is minimal."
- Quotes:
  - "We find that overall user performance is not significantly affected by Internet latencies ranging from hundreds of milliseconds to several seconds." [P76]
  - "We divided RTS games into their fundamental components of building, exploration and combat" [P75]

### Discussion (P77-P79)
- Moves in order:
  - Surprise and explanation [P77]: "While these results are, at first glance, somewhat surprising they can be explained by the nature of RTS game play".
  - Mechanism [P77]: "Since RTS user strategies take seconds or even minutes to carry out, the effects of typical network latencies (less than a second) do not impact the overall outcome."
  - Protocol explanation [P77]: "TCP retransmits lost packets, with the retransmissions increasing application latency on the order of a round-trip time, at best".
  - Server load as further factor [P77]: "Overloading at the game server is another factor which potentially adds to game latency."
  - Traffic implications [P79]: "At higher latencies, Warcraft III and Command and Conquer: Generals aggregate multiple commands in each packet".
  - Classification implication [P78]: "RTS games do not have the very strict latency requirements" of audio and FPS games.
- Sentence shapes: long, with "Since" and "While" as openers in about 4 of 15 sentences. Hedges ("potentially", "somewhat", "slightly"). Active for mechanisms ("aggregate", "amortize").
- Templates:
  - "{Surprising result} can be explained by the nature of {domain} that emphasizes {A} more than {B}."
  - "Since {condition} take {time} to carry out, the effects of {factor} do not impact {outcome}."
  - "{Mechanism} potentially adds to {outcome}."
- Quotes:
  - "Overall, in terms of general classification of traffic, RTS games do not have the very strict latency requirements" [P78]
  - "By placing multiple commands in each packet, these games somewhat amortize the overhead of each IP header cost" [P79]

### Limitations (P80-P81)
- Moves in order:
  - Sample size [P80]: "While the data does suggest the relationship between latency and performance for RTS games, a larger users study to obtain more data is required".
  - Sensitivity to a few points [P80]: "For example, for some graphs, obtaining just a few additional outlying points may change the correlation."
  - Alternative explanation [P80]: "It could be that latency does have a statistically significant impact on performance, but that other RTS game factors more strongly influence performance".
  - Scope of components [P81]: "The component-based studies presented here do not allow users to choose long-term strategies as would be present in a full game."
- Sentence shapes: hedges stack ("may", "could", "suggest", "more strongly"). Present tense for what the study does not do. Named limits are stated plainly, with no apology.
- Templates:
  - "While the data does suggest {relationship}, a larger {study} is required to {solidify} the results."
  - "For example, for some graphs, obtaining just a few additional {points} may change the {result}."
  - "It could be that {factor} does have a {significance} impact on {outcome}, but that {other factors} {verb} {outcome}."
- Quotes:
  - "a larger users study to obtain more data is required to solidify the results" [P80]
  - "It could be that latency does have a statistically significant impact on performance" [P80]

### Future work (P80, P82)
- Moves in order:
  - Passive hand-off [P80]: "Further study of the merits of the current data and any additional user studies that are deemed necessary are left as future work."
  - Concrete direction [P81]: "Evaluating the effects of latency on how users choose what components to micro-manage ... may provide insights".
  - Generalization to other genres [P82]: "The effects of latency on user performance in other game genres, such as First Person Shooters or Massively Multi-player Online Role Playing Games, is also still an open issue."
  - Method reuse [P82]: "The component-centric methodology presented here, which entails categorization of the game play and running of controlled users studies in each category, can perhaps be applied to these games as well".
- Sentence shapes: passive ("are left as future work") and "can perhaps be applied". No "Future work could" and no "Our future work is to". Future work is mostly one or two sentences at the end.
- Templates:
  - "Further study of {topic} and any additional {studies} that are deemed necessary is left as future work."
  - "{Direction} may provide insights beyond the results presented here."
  - "The {method} presented here can perhaps be applied to {others} as well."
- Quotes:
  - "Further study of the merits of the current data and any additional user studies that are deemed necessary are left as future work." [P80]
  - "The component-centric methodology presented here ... can perhaps be applied to these games as well" [P82]

## B. Results reporting

- How a figure is brought in and read, step by step:
  1. Bring it in as subject with a verb of showing: "Fig. 4 illustrates the effect of latency on the total time required to construct every building" [P38]. The figure is named by number at the start of the paragraph.
  2. Say what the plot contains: "The graph shows the build time versus latency for all runs, as well as a best-fit line for the data." [P38]
  3. Give the key statistic, with the value inline: "The overall correlation between explore time and latency is modest (0.63), but can be high (0.95) for individual users." [P39]
  4. Interpret it in plain terms: "Latency values of up to 3.5 s increase total build time by at most 14 seconds, which is less than 1% of the total time for this short game." [P38]
  5. Add a caveat about real games, usually in a following sentence beginning with "In addition" or "A real game would": "A real game would have a longer game time" [P38].
  6. Close with a conclusion sentence beginning "Our conclusion is that" or "Thus, we conclude that" [P38, P40].
- Tables are cited in prose by number ("Table 2 shows the inter-packet times that we observed", [P48]) and then read as a comparison ("the combat games with 500 ms and 1000 ms of latency sending only about 1/3rd and 1/8th as many packets" [caption, Table 3]).

- Every distinct format used for statistics and numbers:
  - Coefficient of determination as a bare decimal, no leading "r": "The coefficient of determination is 0.05" [P38].
  - Correlation as a parenthetical decimal after "modest" or "low": "is modest (0.63)" [P39].
  - Paired values in parentheses for two groups: "(0.14 and 0.21)" [P64] and "(0.04 and 0.02)" [P66].
  - Ranges with "to": "between 500 ms and 800 ms" [P56].
  - Ranges with en dash for durations: "20-30 min" [P45] and "500-1000 s" [caption, Fig. 9].
  - Bitrate in parentheses: "(6.8 Kbps)" [P46].
  - Fractions in words plus numerals: "1/4th the bitrate" [P52], "1/10th of a second" [P48].
  - Percentages: "less than 1%" [P38] and "0.1% data loss" [P45].
  - Units with a space and abbreviated: "500 ms", "3.5 s", "350 MHz". "milliseconds" appears only in general phrasing ("hundreds of milliseconds" [P76]).
  - Median and summary values with the unit at the end: "The median payload sizes increase from 9 bytes at 0 ms, to 30 bytes at 500 ms and to 60 bytes at 1000 ms." [P52]
  - Signed differences: "±3020" [P40].
  - No M, SD, p-values or effect sizes in running text. Table notes use "mean" and "standard deviation across the three runs" [caption, Table 3].

- Tense, person and hedging in results:
  - Present tense for what the figure shows and for the conclusion: "shows", "illustrates", "suggests", "is".
  - Past tense only for what was done in the run: "we packet traced", "were removed", "we removed".
  - Person: "we" is used for conclusions ("we conclude", "we find") but figures are the grammatical subject. Results prose avoids "I".
  - Hedges: "suggests", "indicating", "likely", "may", "somewhat", "slight", "slightly", "appears", "potentially", "perhaps". A hedge usually sits on the interpretation, not on the number.
  - Before a number: a sentence names the measure and the condition ("For the Warcraft III combat map ..."). After a number: a sentence says what it means for players ("which is less than 1% of the total time") or for a real game.

- Number load: Values live mostly in prose for the key coefficients and in figures and tables for the full data. Typical results sentence carries 2 to 4 numbers. The most number-dense prose sentence is: "The median payload sizes increase from 9 bytes at 0 ms, to 30 bytes at 500 ms and to 60 bytes at 1000 ms." [P52], which has 6 numerals in 21 words.

## C. Characteristic words (non-topic)

1. Overall (sentence opener, about 8 paragraphs): "Overall, strategy plays a much larger role in determining the outcome of the game" [P9].
2. Thus (summary connective): "Thus, we conclude that latency has little effect on the individual units in combat." [P40]
3. Moreover (adds a contrast-type point): "Moreover, it is unlikely that all games, such as FPS games, have the same network requirements" [P6].
4. Although (concession): "Although computer B was only 350 MHz" [P26].
5. Somewhat (softener on a finding): "We attribute this somewhat surprising result" [P1].
6. Suggests (verb for data): "The data suggests that RTS games should be placed" [P9].
7. Indicating (verb-participle after a number): "indicating there is little statistical correlation" [P38].
8. Insignificant (plain judgment on effect size): "would be insignificant in a real game" [P39].
9. Negligible (judgment on overall effect): "is negligible over a range of practical latencies" [P43].
10. In fact (strengthens a trend): "In fact, the trend lines suggests an inverse correlation" [P64].
11. In addition (adds a caveat or second point): "In addition, the statistical correlation observed in a real game environment is likely to be even lower." [P38].
12. Further (extends a claim): "Furthermore, careful empirical measurements of network games" [P44].
13. However (contrast, often starts a paragraph): "However, it is clear that several network games consist of distinct phases" [P82].
14. Perhaps (speculative hedge): "can perhaps be applied to these games as well" [P82].
15. Likely (hedge on a real-game claim): "it is likely that high latency players in a real game may try to adapt" [P39].
16. Combined with (synthesis across games): "Combined with the data on building in Warcraft III" [P64].
17. Finally (last point in a list of reasons): "Finally, time is often spent in a real game attending to other matters" [P38].
18. Slight (small effect): "the difference in points from no induced latency to one second of induced latency is only about one unit" [P40]; "this slight deficiency" [P26].
19. Relatively easy (plain assessment): "it was relatively easy to estimate this delay and react accordingly" [P55].
20. A range of (scope of a claim): "negligible over a range of practical latencies" [P43]. Also "over a range of induced latencies" [P8].

Words that are also characteristic but topic-bound and so excluded: latency, RTS, game, coefficient of determination, correlation.

## D. Against the reference profiles

Rows with no clear evidence are skipped. Counts are rough by eye.

- One-sentence paragraphs | matches student | about 15 of 82 paragraphs (about 18%), e.g., [P43] "Overall, both from a direct conclusion from our data and with extrapolation into a full game, we find that ..." and [P57].
- Paragraph length | matches neither | body paragraphs run about 90 to 130 words, longer than the 70-word profile; a typical paragraph has 4 to 6 sentences.
- "we" per 1k words | matches advisor | roughly 3 per 1k (e.g., "we design and conduct" [P1], "we find" [P9]).
- "our" per 1k words | matches advisor | roughly 3 to 4 per 1k ("our test map" [P39], "our experiments", "our conclusion" [P38]).
- Past-tense verb share | matches advisor | past tense is limited to the method and to what was done in the runs; findings and figure prose are present. Judgment, not a count.
- Present-tense verb share | matches advisor | present dominates results, discussion and limitations.
- Related work tense | matches advisor | present or present perfect for prior work: "While previous work has measured the effects of latency on FPS games" [P1]; "Starcraft ... has a bitrate of about 5 Kbps" [P46].
- Own earlier work | absent (no evidence).
- Hedges per 1k | matches advisor | roughly 10+ per 1k ("may", "likely", "suggests", "somewhat", "potentially", "perhaps").
- Subordinator-initial sentences | matches advisor | several per paragraph in the discussion ("While the previous studies", "Since RTS user strategies", "While these results"), about 5 to 8% of sentences (rough).
- Transition-initial sentences | matches advisor | "Overall," "Thus," "Moreover," "However," "In addition," are common openers (rough, 4 to 5%).
- "since" per 1k | matches student | about 4 uses in the full text, roughly 0.5 per 1k ("Since this range is even broader" [P33]).
- "while" per 1k | matches neither | about 10 uses, roughly 1.2 per 1k, below both profiles ("While previous work has measured" [P1]).
- Citation rate per 1k | matches student | about 40 bracketed citation groups in roughly 8k to 9k words, about 4 to 5 per 1k (rough).
- Oxford comma share | matches neither | mixed by eye: "building, exploration, and combat" [P9] versus "building, exploration and combat" [P8].
- Spaced units ("25 ms") per 1k | matches student | "500 ms", "1000 ms", "3.5 s", "350 MHz", "256MB" with spacing; dense use (rough, 7 or more per 1k).
- "ms" per 1k / "milliseconds" per 1k | matches student | "ms" dominates ("The 500 ms latency and the 1000 ms latency combat games" [P52]); "milliseconds" appears only in general phrasing ("hundreds of milliseconds" [P76]).
- Decimals per 1k | matches student | "0.63", "0.95", "0.14", "0.21", "0.04", "0.02", "0.1%", "6.8 Kbps" (roughly 5 to 6 per 1k).
- Headline N | absent (no participant count in the abstract).
- Person noun | matches student | "players" is the default ("Players observed that it was relatively easy" [P55]); "users" appears in general sentences ("user studies") and in the discussion.
- Descriptives (M, SD) | absent in running text (only "standard deviation across the three runs" in a table note).
- Effect sizes | matches advisor | none reported; the paper uses the coefficient of determination and no p-values.
- Caption style | matches student | figure captions are fragments with a final period ("Fig. 4. Warcraft III-build time versus latency."), table captions have no period ("Table 2 Warcraft III-inter-packet summary statistics (ms)"). Mixed, leaning to the student's fragment-with-period.
- Definition before use | matches student | the definition sits inside the figure paragraph, after the figure sentence: "Fig. 6 shows the unit score difference versus latency for all runs ... The unit score difference is the non-lagged players unit score minus the lagged players unit score." [P40].
- Conclusion future work | matches neither | "Further study ... are left as future work." [P80]; "Evaluating ... may provide insights" [P81]. No "Future work could" and no "Our future work is to".
- Roadmap | matches both | one sentence with semicolon-joined sections: "Section 2 presents background information on RTS games; Section 3 describes our approach ..." [P10].
- Method sentence about the design | matches advisor | "This work studies the effect of latency on user performance" [P7]; "we design and conduct user studies that measure the impact of latency" [P1].
- Word length (letters per word) | absent (not measurable from this pass).
- Nominalizations per 1k | matches advisor | heavy use ("determination", "correlation", "aggregation", "categorization", "extrapolation", "amalgamation"), rough 45 to 50 per 1k.
- Numbers per 100 words | matches student | results sections are dense (P38 carries about 10 numbers in about 150 words, roughly 6 per 100 words); the whole paper is roughly 3 to 4 per 100 words.

## E. If a writer with the student's habits imitated this paper

1. Past tense for findings and prior work. The student's habit is "found" and "showed". This paper writes "The graph shows" [P38], "We find" [P9], and "While previous work has measured" [P1], keeping results and prior work in present or present perfect, with past reserved for the run ("we packet traced three full games" [P45]).
2. Stacking "our" and "we" on every sentence. This paper leans on figure subjects and passives in results: "Fig. 4 illustrates ..." [P38] and "Warcraft III sends out packets at regular intervals." [P48]. Keep "we" for choices and conclusions only.
3. Future-work phrasing as "Future work could ...". This paper writes "are left as future work" [P80] and "can perhaps be applied to these games as well" [P82].
4. Flat claims of "no effect". This paper frames nulls as "negligible over a range of practical latencies" [P43] and adds a counter-explanation: "It could be that latency does have a statistically significant impact" [P80].
5. Adding p-values, effect sizes or dz. This paper reports only coefficients of determination and correlations with a bare decimal ("is 0.05", "(0.63)") and states significance in words. Do not add test statistics that are not in the paper.
6. Defining a term in a separate sentence before the figure. This paper defines in the figure paragraph, after "Fig. 6 shows ..." [P40]. A separate definition paragraph is the advisor's pattern in lab papers, not here.
7. Writing "Thirty-one players" style headline counts with words for every number. This paper uses numerals for game parameters ("level 6 Hero" [P23], "10 s of participants" [P12], "8 min" [P38]) and words for small unit counts ("four Footmen", "two Knights" [P23]).
8. Writing "milliseconds" in full. This paper writes "500 ms", "1000 ms", "3.5 s" throughout the results; "milliseconds" appears only in general phrases ("hundreds of milliseconds" [P76]).

## F. Register and word choice

- Academic vocabulary (formal, non-topic; plainer alternative in brackets):
  1. "an amalgamation of ranged weaponry" [mix of] (P5)
  2. "allows emulation of a wide variety of network conditions" [simulation of] (P27)
  3. "with extrapolation into a full game" [extending to] (P43)
  4. "relative insensitivity to latency" [little reaction to] (P77)
  5. "further underscores the lack of significant impact" [shows] (P77)
  6. "these games somewhat amortize the overhead" [spread out] (P79)
  7. "to solidify the results" [confirm] (P80)
  8. "thus drown-out the effects of latency" [hide] (P80)
  9. "which entails categorization of the game play" [involves] (P82)
  10. "all outcomes are predetermined upon initiation of the action" [fixed] (P34)
  11. "has grown in popularity and capability at exceptional rates" [quickly] (P2)
  12. "further discounting any relevant statistical correlation" [further weakening] (P64)
  13. "Play was not perceptibly difficult" [not hard to notice] (P72)
  14. "to definitively determine the statistical relationship" [determine clearly] (P80)
  15. "Latencies ... have little effect on the final outcomes" [little effect] (P9)

- Nominal style (noun-heavy phrases on nominalizations):
  1. "the coefficient of determination" [P38]
  2. "statistical correlation between latency and building" [P38]
  3. "command aggregation at either the TCP or application level" [P52]
  4. "the component-centric methodology presented here" [P82]
  5. "application-centric quality of service" [P8]
  6. "the relationship between latency and performance" [P80]
  7. "the effectiveness of certain strategies that involve precise timing" [P9]
  8. "the insensitivity to latency" in "relative insensitivity to latency is further illustrated" [P77]

- Plain spots (deliberately conversational or flat):
  1. "Warcraft III sends out packets at regular intervals." [P48]
  2. "The game still appeared to run smoothly" [P55]
  3. "Players then move around slaying monsters and other players" [P5]

- Verbs:
  (a) What the study or authors do: design, conduct, measure, analyze, divide, determine, develop, apply, conclude, investigate. Quote: "we design and conduct user studies that measure the impact of latency" [P1]; "We divided RTS games into their fundamental components" [P75]; "we conclude that latency has little effect on the individual units in combat" [P40]; "We then apply the same methodology and analysis" [P8].
  (b) What the data show: show, illustrate, suggest, indicate, find, reveal (rare), appear, drop, rise, increase. Quote: "The graph shows the build time versus latency" [P38]; "Fig. 4 illustrates the effect of latency" [P38]; "The data suggests that RTS games should be placed" [P9]; "We find that latencies up to several seconds have little effect" [P9].

- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "Overall, the effect of even very high latency, while noticeable to users, has a negligible effect on the outcome of the game." [P1]
  2. "We attribute this somewhat surprising result to the nature of RTS game play that clearly favors strategy over the real-time aspects." [P1]
  3. "Our conclusion is that any effect latency may have on building would have no significant impact on the outcome of typical Warcraft III games." [P38]
  4. "Overall, strategy plays a much larger role in determining the outcome of the game than does latency." [P9]
  5. "Further study of the merits of the current data and any additional user studies that are deemed necessary are left as future work." [P80]

## Notes for the writer

- The tone is confident on nulls and careful on positives: findings are stated flat, but every interpretation has a named limit or an alternative.
- Sentences are long and dense with numbers in results. Breaks come from figure-named openers and "Overall," or "Thus,", not from short sentences.
- Good hedges: "suggests", "may", "likely", "perhaps", "somewhat". Do not replace them with "shows" on interpretations.
- Citations are numbered brackets, attached to claims about the field (e.g., "[14]" for traffic share), and not used to carry the study's own claims.
