# Voice: Network Characteristics for Server Selection in Online Games (C-Conf-2008_game-server)
claypool_first | 2008 | Proceedings ACM/SPIE Multimedia Computing and Networking (MMCN) Conference

Counts are rough (hand read of about 64 numbered paragraphs, about 260 sentences). [P#] = paragraph. Prose in the extracted captions block (Figures 11, 13, 14) is cited as [caption block].

## A. Section by section

### abstract
- Moves in order:
  - [P1] gap: "Unfortunately, the network characteristics of online game servers are not well-understood".
  - [P1] contribution: "As a step towards a remedy, this paper presents analysis of an extensive set of measurements".
  - [P1] method, past passive: "were queried simultaneously by twenty-five emulated game clients".
  - [P1] findings, present: "Analysis finds most game servers have latencies suitable for third-person and omnipresent games".
  - [P1] caveat: "However, far fewer game servers have the low latencies required for first-person games".
  - [P1] implications: "The data should be useful for game developers and network researchers".
- Sentence shapes: about 6 of 10 open with a noun subject ("The data", "Analysis"); 3 open with a connective. Present for claims, past passive for the run. Actors are "this paper" and "the data", never "we". Sentences 20-30 words. Sentence-initial numbers are spelled out ("twenty-five").
- Templates:
  - "{Gap} is not well-understood, particularly for {group} that wish to {action}." (about 15)
  - "{Result} finds most {units} have {property}, but far fewer {units} have {stronger property}." (about 16)

### introduction
- Moves in order: [P2] hook with a live count, then growth narrative; [P3] architecture contrast ("Unfortunately, online games often do not benefit because of significant architectural differences"); [P4]-[P7] server choice and hosting; [P8] latency stakes with a numbered citation cluster ("Previous work has demonstrated that latencies can degrade player performance"); [P9] multi-player problem; [P10] need ("there is a need for a better understanding of the network characteristics of current game servers"); [P11] related work, folded in (see below); [P12] contribution ("this paper provides a network characterization of actual game servers on the Internet"); [P13] results summary, a near-copy of the abstract; [P14] roadmap, one semicolon-joined sentence.
- Sentence shapes: about 1 in 6 opens with a connective or subordinator. Present for the field and own findings; present perfect for prior work ("has looked", "has demonstrated"). Sentences 22-35 words, with semicolon or colon lists. Citations are superscript numerals flattened into text ("architectures13, 14").
- Templates:
  - "Previous work has demonstrated that {factor} can {effect}, making {choice} important." (about 12)
  - "This paper provides {contribution} by {method} on {real objects}." (about 12)
  - "Since the {event}, {entity} has gone on to {verb} {objects}." (about 14)
- Quotes: "Since the creation of Doom, id has gone on to create Doom 2 and Doom 3" [P21]; "Understanding the availability and performance for existing game servers will provide insights" [P10].

### related work
- Absent as a heading. It is [P11], inside the introduction, as four sentence-level groups: "Some related work8–10 has looked at improving server selection", "Other related work11, 12 proposes alternate structures", "Related work in third party architectures13, 14 shows promise", "Other research has analyzed game traffic". Each has a cited subject, a present or present-perfect verb, and a "but" clause naming the gap.

### background (Section 2, game server browsing)
- Moves in order: [P15] definition of browsing; [P16]-[P18] mechanism, one present-tense sentence per step; [P19] latency definition with a gloss ("Typically game ping times are slightly (about 10 milliseconds) higher than are ICMP ping times").
- Sentence shapes: present simple; colloquial terms glossed in parentheses ("(also called "lag" by game players)").

### methodology
- Moves in order: [P20] scope decision, past passive ("Thus, the decision was made to concentrate on games produced by one commercial vendor"); [P21] game choice with history and dated parentheses; [P22] two-phase design, past ("Data was gathered from the master server for each of the selected games"); [P24] sample selection, past ("Master server data was gathered for the month of December 2006"); [P25] intent, present ("This provides insight into server characteristics for a single player seeking an online game"); [P26]-[P29] tool, present for properties and past for use; [P30]-[P34] setup in labelled run-in heads ("Game Clients.", "Organizer.") with past passive narration.
- Sentence shapes: passive past dominates actions ("was used", "were selected"); the actor is almost never named and "we" is absent. Long, list-heavy sentences with inline clauses.
- Templates:
  - "In order to {goal}, {tool} was {verb-ed}." (about 10)
  - "{Quantity} was {verb-ed} from {source} for {period}." (about 10)
- Quotes: "Each PlanetLab client ran a custom perl script called the Gatherer" [P31]; "Altogether, this resulted in over 500,000 queries from individual game clients" [P34].

### results
- Moves in order: [P35] roadmap; [P36] counts with a table; [P37] figure reading, present, then a visual negative; [P40] explanatory claim ("This is perhaps explained by the global nature of online gameplay"); [P42] derived ratios and distribution; [P43] variance comparison by eye (CoV), "suggesting" as the inference verb; [P45] paired figures ("Unlike Figure 4, Figure 7, does show a correlation"); [P46] single-client latency ("it is natural to investigate"); [P47] decision to pool all days; [P48] distribution with a behavioural guess and term definitions; [P50] figure 10, "This suggests there is no quantitative performance difference"; [P52]-[P58] section 4.2 on individual clients (latency meta-analysis, figure 12 scatter, time-delay argument, figure 13 thresholds); [caption block] figures 11, 13, 14 read as prose.
- Sentence shapes: present for every figure reading and conclusion from one; past passive for method. Figure sentences open with the label ("Figure 3 depicts", "Table 3 ... provided"). Interpretive sentences open with "This", "Given", "However", "Moreover". Actors are "Analysis", "the figure", "this paper". Typical sentence 18-28 words with 1-2 numerals.
- Templates:
  - "Figure {n} depicts the {measure} for {scope}, with the {axis} being {variable}." (about 14)
  - "Given the {visual pattern} in {figure A}, it is natural to investigate {figure B}." (about 15)
  - "{Metric} increases {rate}, with a {n}x increase in {A} resulting in a {m}x increase in {B}." (about 16)
- Quotes: "Figure 3 depicts the results, with the x-axis being the day of the week" [P37]; "Moreover, this unfairness increases at a faster rate, with a 2x increase in latency resulting in a 2.5x increase in unfairness" [P56].

### discussion
- Absent as a heading. Interpretation is one clause after a figure; the wider meaning sits in the conclusion [P59]-[P60] and in [P54]-[P57].

### limitations
- Absent as a heading. Limits are one-clause caveats: "there could be latency values that are higher" [P50]; "While not all of the servers returned by the master server are actually up" [P36].

### conclusion and future work
- Moves in order: [P59] significance restatement, present ("The increasing growth in computer networks has brought with it an increase in the interest and importance of online games"); [P60] contribution restatement; [P61] numbered conclusions, inline "1) ... 6)", present, each a short declarative; [P62] future work as more analysis of the same data ("Additional analysis could examine the physical relationship among the clients and servers"); [P63] future work close ("may be an interesting area of future work"); [P64] acknowledgments.
- Sentence shapes: present for conclusions. "The results allow us to draw the following conclusions" is the only "us" in the paper. Future work is hedged with "could" or "may" and framed as more analysis, not as a plan.
- Templates:
  - "The results allow us to draw the following conclusions: 1) {finding} 2) {finding}." (about 14)
  - "{Study} of {topic} may be an interesting area of future work." (about 12)
- Quotes: "The pool of available game servers for third-person games can fairly easily support up to 20 simultaneous game players" [P61].

## B. Results reporting

- How a figure is brought in and read, step by step:
  1. Label then verb, axes defined in the same paragraph: "Figure 3 depicts the results, with the x-axis being the day of the week and the y-axis the number of servers" [P37].
  2. Describe the shape in plain words with a "visual" qualifier: "there is no strong visual correlation with number of servers and day of the week" [P37].
  3. Anchor to the previous figure: "Unlike Figure 4, Figure 7, does show a correlation for the total number of players" [P45].
  4. Close with "More importantly" or "However" for what matters: "More importantly, there is no strong visual correlation" [P37].
  5. Interpret: "This is perhaps explained by the global nature of online gameplay" [P40].
  - Second example, caption block: "there is a clear increase in the maximum latency as the number of simultaneous players increases" [caption block, Figure 13].
- Every distinct format used for numbers:
  - Percent with "about": "about 90% of servers listed are reachable" [P36].
  - Percent with "over": "Single players find over 95% of the servers acceptable" [caption block, Figure 14].
  - Per-unit decimal ratio: "1.3 players for every Quake 3 server" [P42].
  - Multiplier pair: "a 2x increase in latency resulting in a 2.5x increase" [P56].
  - Large count, inconsistent commas: "over 500,000 queries" [P34] against "over 1000 comparisons" [P34].
  - Threshold, spelled out: "250 milliseconds or less" [caption block, Figure 13].
  - Range with "from ... to": "from 0 to 400 milliseconds" [P50].
  - Dispersion as a coefficient, no means or SDs: "The Coefficient of Variation (CoV) for the number of players" [P43].
  - Min, average, max by table: "provided in summary statistics in Table 3" [P46].
  - No tests, p-values, effect sizes or M (SD) pairs anywhere.
- Tense, person and hedging: present for every figure reading; past passive for method. Person is "this paper", "Analysis", "the figure". Hedges sit before a number ("about", "approximately", "perhaps", "most likely"). After a number comes an evaluative clause ("which is fortunate for players looking for a server that is not full" [P42]) or a visual claim.
- Number load: values live in Tables 1-4 and in the figure distributions; prose carries 1-3 numerals per results sentence. Most number-dense prose sentence: "For example, for two simultaneous players, about 80% of the servers have a maximum latency (for one of the players) of 250 milliseconds or less." [caption block, Figure 13].

## C. Characteristic words

1. Unfortunately: opens the abstract and [P3].
2. However: contrast opener, 5+ uses ("However, far fewer game servers" [P1]).
3. Thus: consequence opener ("Thus, the maximum latency for any player provides an approximation" [P57]).
4. Since: subordinator-initial ("Since the data obtained in this study" [P62]).
5. Given: pivot to a new analysis ("Given the lack of visual correlation" [P47]).
6. While: subordinator-initial, about 6 uses ("While not all of the servers" [P36]).
7. Moreover: additive emphasis ("Moreover, this unfairness increases at a faster rate" [P56]).
8. Notably: flags the key point ("Notably, a commonly deployed means of reducing the impact of latency" [P57]).
9. Most importantly: ranks a finding ("Most importantly, however, note that the distributions" [P50]).
10. More importantly: ranks a visual negative ("More importantly, there is no strong visual correlation" [P37]).
11. Typically: hedges a general claim ("Typically, game ping times are slightly" [P19]).
12. Most likely: opens a causal guess ("Most likely, the 80% group of servers are launched" [P48]).
13. Perhaps: hedges an explanation ("This is perhaps explained by the global nature" [P40]).
14. Visually: visual reading adverb ("Visually, there is considerably more variation" [P45]).
15. Remarkably: intensifier for agreement ("remarkably similar" [P48]).
16. Approximate: rough hedge ("There is an approximate uniform distribution" [P50]).
17. Fairly easily: softening intensifier ("can fairly easily support up to 20" [P61]).
18. Somewhat: softener on a comparison ("This is somewhat contrary to the analysis" [P45]).
19. In general: summary frame ("In general, as the average latency increases" [P56]).
20. Clear increase: visual-quantitative phrase ("there is a clear increase in the maximum latency" [caption block, Figure 13]).

## D. Against the reference profiles

- Mean sentence length | neither | sentences about 20-30 words, close to both by eye.
- Short sentences (share) | matches advisor | rare; "We call these permanent servers." [P48].
- Paragraph | matches advisor | 3-6 sentences in methods and results, 1-2 in intro.
- One-sentence paragraphs | matches advisor | [P14], [P15], [P16], [P52] (about 6 of 64).
- "we" per 1k words | neither | about 0.5 per 1k ("We call these permanent servers" [P48]); far below both.
- "our" per 1k words | neither | about 0.7 per 1k ("Our study used XML" [P29]); far below both.
- Past-tense verb share | neither | heavy in methods, rare in results; overall between the two.
- Present-tense verb share | matches advisor | "Analysis finds" [P13]; "Figure 3 depicts" [P37].
- Related work tense | matches advisor | "Other related work11, 12 proposes alternate structures" [P11].
- Own earlier work | matches both | "Earlier work22 provided a classification for online games" [P53].
- Hedges per 1k | neither | about 6 per 1k; below both.
- Subordinator-initial sentences | matches advisor | "While", "Since", "Given", "If", "When" openers, about 5-6%.
- Transition-initial sentences | matches advisor | "However", "Thus", "Moreover", "Notably", "Correspondingly" (about 6-7%).
- "since" per 1k | matches student | about 0.4 per 1k ("Since the creation of Doom" [P21]).
- "while" per 1k | neither | about 1 per 1k; below both.
- Citation rate per 1k | neither | about 5 per 1k numbered citations; between the two.
- Oxford comma share | neither | mixed, about 3 of 10 three-plus lists ("Quake, Doom, and Unreal Tournament" [P4]; "Quake 3, Quake 4 and Doom 3" [P24]).
- Spaced units ("25 ms") per 1k | matches advisor | none; "milliseconds" spelled out.
- "ms" per 1k / "milliseconds" per 1k | matches advisor | "ms" never appears; "milliseconds" about 10 times ("1000 milliseconds for omnipresent" [P58]).
- Decimals per 1k | neither | about 1-2 per 1k ("1.3", "0.45", "0.93" [P42]); low.
- Headline N | matches student | "Twenty-five clients were selected" [P30].
- Person noun | matches student | "players" throughout; "users" rare.
- Descriptives (M, SD) | neither | CoV and min/avg/max only.
- Effect sizes | matches advisor | none.
- Caption style | matches advisor | noun-phrase captions, no final period: "Figure 9. Cumulative Distribution of Server Up Fraction for One Month".
- Definition before use | matches student | axes defined in the figure paragraph [P37].
- Conclusion future work | neither | "Additional analysis could examine" [P62]; not "Future work could" or "Our future work is to".
- Roadmap | matches both | one semicolon-joined sentence [P14].
- Method sentence about the design | neither | "An extensive set of measurements were gathered" [P12].
- Nominalizations per 1k | matches both | about 40-50 per 1k ("the suitability for game servers" [P12]).
- Numbers per 100 words | matches student | about 4 per 100, counting table and figure references.

## E. If a writer with the student's habits imitated this paper

1. "we designed and executed" or "our" for method and results. This paper says "this paper provides" [P12] and "Data was gathered" [P22]; "we" appears only in "We call these ..." [P48].
2. "25 ms" or "ms" in prose or captions. This paper writes "milliseconds" ("1000 milliseconds for omnipresent" [P58]) and "(in milliseconds)" in a table caption.
3. A fixed serial comma. This paper is mixed ("Quake, Doom, and Unreal Tournament" [P4] vs "Quake 3, Quake 4 and Doom 3" [P24]).
4. Full-sentence captions with a final period. This paper uses noun-phrase captions with no final period, 7-14 words.
5. Means with SDs, dz effect sizes or tests. This paper reports percentages, ratios, a CoV and min/avg/max only.
6. Past tense for findings ("Figure 3 showed"). This paper uses present: "Analysis finds" [P13]; "Figure 5 depicts" [P42].
7. "Future work could ..." framed as a plan. This paper frames it as more analysis: "Additional analysis could examine" [P62].
8. Heavy "our" and "we" in results. This paper says "Analysis" or "this paper" and keeps the impersonal register even in the conclusions.

## F. Register and word choice

- Academic vocabulary, formal where a plainer word exists:
  1. ephemeral (short-lived): "come and go ephemeral servers" [P48]
  2. compounded (made worse): "can be compounded when multiple players want to play online" [P9]
  3. proliferation (growth): "This proliferation in online game players" [P2]
  4. deluge (flood): "brought a deluge of related games" [P2]
  5. pervasiveness (spread): "the truly global pervasiveness of online gaming" [P30]
  6. remarkably (very): "The trends for each game are remarkably similar" [P48]
  7. inherent (built-in): "because of inherent unfairness in server latencies" [P13]
  8. pronounced (noticeable): "this knee-effect is less pronounced for higher numbers" [caption block, Figure 13]
  9. adequate (enough): "can find an adequate number of suitable servers" [P61]
  10. tolerable (acceptable): "such high latencies are above tolerable limits" [P50]
  11. subsequent (later): "for all subsequent analysis" [P47]
  12. predominantly (mostly): "today's predominantly client-server online game environments" [P11]
  13. Correspondingly (similarly): "Correspondingly, messages from the server are sent out first" [P57]
  14. Notably (especially): "Notably, a commonly deployed means of reducing the impact" [P57]
  15. Practically (in practice): "Practically, all games fall into one of three categories" [P53]
- Nominal style: "a network characterization of actual game servers" [P12]; "an in-depth look at the suitability for game servers" [P12]; "the availability and performance for existing game servers" [P10]; "This proliferation in online game players" [P2]; "This escalation in the popularity of online games" [P2]; "the thresholds on acceptable performance from Table 4" [P58]; "the unfairness (standard deviation) of the server" [P56]; "provides an approximation of how suitable a given server is" [P57].
- Plain spots: "Typical game clients (and players) call this estimate the "ping" time" [P19]; "also called "lag" by game players" [P19]; "the story is much different" [caption block, Figure 14].
- Verbs: (a) study or authors, most used: gather, query, provide, use, select, emulate, present, describe, examine, combine. (b) data show, most used: show, find, depict, suggest, increase, correlate. Typical quotes: (a) "The actual Internet game servers were queried simultaneously by the game clients" [P12]; (a) "In order to emulate actual game clients" [P26]; (b) "Analysis of the data finds most game servers have latencies suitable" [P13]; (b) "Figure 5 depicts the cumulative distribution of the number of players" [P42].
- One-sentence fingerprint:
  1. "Unfortunately, the network characteristics of online game servers are not well-understood" [P1]
  2. "We call these servers that come and go ephemeral servers." [P48]
  3. "Most likely, the 80% group of servers are launched by individual players for the duration of their game session" [P48]
  4. "Moreover, this unfairness increases at a faster rate, with a 2x increase in latency resulting in a 2.5x increase in unfairness." [P56]
  5. "there are on average 1.3 players for every Quake 3 server, 0.45 players for every Quake 4 server" [P42]
