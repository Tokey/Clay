# Voice: Measurement-based Analysis of the Video Characteristics of Twitch.tv (C-Conf-2015_twitch-tv)
claypool_first | 2015 | Proceedings of the IEEE Games, Entertainment, Media Conference (GEM)
(All counts below are rough, from a short 25-paragraph paper.)
## A. Section by section
### Abstract
- Moves in order: context: growth of live streaming. Gap: live streaming less studied than video on demand. Need: understanding for planning. Method: crawler plus stream analyzer on Twitch.tv. Result: confirms volume, adds frame rate and bitrate.
- Sentence shapes: 4 sentences; opens "Technology advances have brought", "While characteristics of traditional", "A better understanding of", "This paper uses a". Present perfect for context, present for need and method. The paper is the actor ("This paper uses"). No parentheses, no numbers.
- Templates:
  - {Trend} has brought a growth in {phenomenon}, where {users} can {action}.
  - While {known thing} is well understood, {new thing} has received comparatively less attention.
  - A better understanding of {systems} is needed to plan for {future need}.
  - Analysis of the data confirms {prior result}, while providing novel {new analysis}.
- Quotes: "live streaming has received comparatively less attention" [P1]; "This paper uses a crawler and stream analyzer to characterize Twitch.tv" [P1].
### Introduction
- Moves in order: broad trend (P2): devices spawn user-generated media, then Twitch.tv niche. Need (P3): planning requires characterization; prior work on VoD, fewer on live. Contribution frame (P4): "complements ... fills gaps ... in several ways". Numbered list (P5) run inline in one paragraph: recency, new characteristics, comparison to prior work. Justification of comparison as scientific principle. Scale facts about Twitch with citations. Approach: crawler for one month. Preview of results (P6) with numbers. Roadmap (P7).
- Sentence shapes: opens "The spread of inexpensive", "In order to adequately plan", "Our work complements these", "Given the evolving nature of", "Analysis of the results shows", "Most recently, video sharing services". Present tense for claims, present perfect for the field. "Our" and "we" are the actors; cited work appears as bracket numbers. Long sentences (30+ words) with fronted purpose or concessive clauses. Parentheses for "(e.g., YouTube)" and citations only.
- Templates:
  - In order to {goal}, it is important to understand {object of study}.
  - For {traditional systems}, there have been thorough studies of {x}, but relatively fewer for {new systems}.
  - Our work complements these previous studies and fills gaps in {area} in several ways:
  - {N}) Our analysis describes {aspect} that have not been analyzed, including {a} and {b}.
  - The rest of the paper is organized as follows: Section II {does}; Section III {does}; and Section IV {does}.
- Quotes: "Our work complements these previous studies and fills gaps in the knowledge of live streaming content" [P4]; "to the best of our knowledge, is the first such analysis for live streaming" [P5]; "Twitch.tv already ranks fourth in the U.S. for peak Internet traffic" [P9 context, in P5].
### Related Work
- Moves in order: own data restated (P8), then one short paragraph per prior study (P9-P11), each: who, what period of data, what overlaps with "our work", what they do not analyze.
- Sentence shapes: opens "Mehdi et al. [4] analyze", "As in our work, they", "However, they do not", "The only video characteristic they", "They do not analyze any". Present tense for all prior work. Cited authors are the actors, with the contrast always against "our" data. Short sentences (10-20 words). No evaluation of quality, only coverage.
- Templates:
  - {Author} [{n}] analyze {data} from {period}.
  - As in our work, they analyze {x} with {y} correlations.
  - However, they do not analyze {feature}.
  - The only {kind} characteristic they analyze is {z}.
- Quotes: "As in our work, they analyze the number of live streams with time of day and day of week correlations." [P9]; "They do not analyze any of the same Twitch.tv data as we do" [P11].
### Methodology
- Moves in order: tool built (P12: crawler on Scrapy and API). Data gathered by the crawler (P13). Stream analyzer for technical data (P14). Schedule and sampling (P15). Extra data and pointer to a full report (P16).
- Sentence shapes: opens "We built a Web", "Our crawler is based", "The crawler gathered the", "In order to gather technical", "The crawler ran every hour", "Additional data gathered on". Past tense for what was done, present for how tools work (API "consists of"). Active, "we"; footnotes for tool URLs. Short paragraphs; one-sentence paragraph in P13. Dates and times stated plainly ("4 p.m. and 11 p.m.").
- Templates:
  - We built a {tool} to automatically gather {data} from {system}.
  - In order to gather {info}, we used a {tool} that takes {input} and provides {output}.
  - The {tool} ran {frequency} from {date} to {date}.
  - Analysis of the additional data can be found in our full report [{n}].
- Quotes: "We built a Web crawler to automatically gather information from Twitch.tv." [P12]; "The crawler ran every hour from January 1st to January 23rd, 2015." [P15].
### Results (Analysis)
- Moves in order: background rationale (network traffic time dependence) + Fig 1 + reading (P17). Comparison with earlier years (P18). Fig 2 VoD lengths, CCDF, median, longest, comparison to YouTube and earlier Twitch (P19). Long-tail hypothesis and visual test (P20). Why resolution matters, Fig 3 and bitrates by resolution (P21). Frame rate, Fig 4, explanation for 60 f/s, Fig 5 bitrate (P22).
- Sentence shapes: opens "Figure 1 depicts the", "The x-axis is the", "There is a noticeable", "At the end of 2011,", "By far, the two", "However, unlike traditional video". Present tense for own data, past tense for prior data ("had about 800 live streams"). Passive rare. Numbers inline in prose; figures not indexed by tables. Interpretive "likely because" clauses for causes.
- Templates:
  - Figure {n} depicts {the quantity} over {x}.
  - The x-axis is {x} and the y-axis is {y}.
  - By far, the two most dominant {categories} are {a} and {b}.
  - The {stat} is {value}, slightly higher than, but not dissimilar to, {prior value} [{n}].
  - As of {year}, {system} {had} {value} [{n}].
- Quotes: "Figure 3 depicts a histogram of the live stream resolutions." [P21]; "By visual inspection, the duration distribution in Figure 2 appears to be long-tailed." [P20]; "likely because many PCs run games at frame rates of 60 f/s or higher" [P22].
### Discussion
- absent as a separate section; interpretation is folded into Results (P20, P22).
### Limitations
- absent; no limitation statements. Sampling restricted to "the ten most popular streams" (P15) is stated without hedging as a limit.
### Conclusion and future work
- Moves in order: why understanding matters; aim restated and how (P23). Findings summarized with numbers (P24). Future work in three short sentences (P25).
- Sentence shapes: opens "A better understanding of", "This work seeks to", "To do this, we", "Analysis of the results shows", "These correlations confirm previous", "Future work may include". Present tense; "we" for actions. Numbers repeated from results. Paper-as-actor ("This work seeks").
- Templates:
  - This work seeks to complement previous {work} by confirming {x} and filling the gap in {y}.
  - To do this, we {method}, and analyze {scope}.
  - These {results} confirm previous research, but the recency of our data shows {change}.
  - Future work may include {analysis}. Work may also include {analysis2}.
- Quotes: "Future work may include additional longitudinal analysis of Twitch.tv as the system continues to evolve." [P25]; "a result shown previously for Web traffic but a novel finding for live streaming" [P24].
## B. Results reporting
- Bring-in: (1) rationale sentence, (2) "Figure N depicts ...", (3) axis sentence, (4) key reading. Examples: "Figure 1 depicts the number of Twitch.tv live streams over 24-hours for a representative weekday and weekend." [P17]; "Figure 4 depicts a cumulative distribution of the live stream frame rates." [P22]. Axes: "The x-axis is the frame rate in frames per second (f/s) and the y-axis is the cumulative distribution." [P22]. Colour or marker defined: "The blue “star” trendline is the weekday and the red “plus” trendline is the weekend." [P17]. Definition of CCDF appears inside the figure sentence: "shown in its complement (a CCDF) with logscale axes" [P19].
- Statistic formats: percent with approximation, "about 40% of live streams" [P22]; percent in parentheses after value, "25 (5%) f/s or 30 (42%) f/s" [P22]; ratio, "a maximum of 2x to 3x the minimum" [P17]; spaced units with slash, "2928 kb/s" and "60 f/s" [P21]; units with "Mb/s", "2 Mb/s for 1080p" [P22]; approximate counts, "about 6500 live streams" [P18]; time with unit conversion, "497 seconds (about 8 minutes)" [P19]; multiplication sign for resolution, "1280 × 720 pixels" [P21]; range, "from about 500 kb/s to a maximum of about 5000 kb/s" [P22]. No M/SD, no p values, no tests, no effect sizes.
- Tense, person, hedging: present for own results ("The median VoD length is"), past for prior numbers ("had grown to about 6500"). Mostly impersonal; "we" only in "we observe" [P18]. Hedges: "about", "approximately", "appears to", "likely because", "fairly even", "slightly". Before a number comes the figure and axis description; after it comes a comparison to prior work or a cause.
- Number load: values live in prose; no tables; five figures, none quantified in a table. A typical results sentence carries 1-3 numbers. Most dense: "At the end of 2011, Twitch.tv had about 800 live streams, with similar time of day and day of week correlations [4]." [P18] (also dense: "The weekend has more streams than does the weekday at all hours, from about 10% more at midnight to about 50% more at 6 a.m." [P17]).
## C. Characteristic words
1. "about" - "about 40% of live streams" [P22]
2. "as well as" - "as well as the network characteristics" [P3]
3. "depicts" - "Figure 2 depicts the cumulative distribution" [P19]
4. "As in our work," - "As in our work, they analyze" [P9]
5. "However," - "However, they do not analyze" [P9]
6. "previous studies / previous research" - "confirming results from previous studies" [P6]
7. "novel" - "novel frame rate and bitrate analysis" [P1]
8. "to the best of our knowledge" [P5]
9. "In order to" - "In order to adequately plan" [P3]
10. "Analysis of the results shows" [P6, P24]
11. "confirm / confirming" - "These correlations confirm previous research" [P24]
12. "complements" - "Our work complements these previous studies" [P4]
13. "relatively / comparatively" - "relatively fewer studies" [P3]
14. "noticeable" - "There is a noticeable change" [P17]
15. "dominant" - "the two most dominant live stream resolutions" [P21]
16. "By far," [P21]
17. "unlike / Unlike" - "Unlike in VoD systems" [P21]
18. "likely because" [P22]
19. "may contribute" - "may contribute to the self-similarity" [P6]
20. "As of" - "As of 2014, Twitch.tv live streams were longer" [P19]
## D. Against the reference profiles
- Mean sentence length | matches advisor | many sentences of 25-40 words, e.g. P5 and P3
- Short sentences (share) | matches advisor | few under 8 words; related work sentences 10-20
- Paragraph | matches advisor | most 3-6 sentences; P13 and P4 are one sentence (about 2 of 25)
- "we" per 1k words | matches advisor | "we" sparse, about 12 in the paper; "our" about 12
- Past-tense verb share | matches advisor | methods past, results and related work present
- Related work tense | matches advisor | "Mehdi et al. [4] analyze data"
- Own earlier work | matches advisor | "our full report [10]" cited third-person style
- Hedges per 1k | matches advisor | "about", "approximately", "appears to", "likely because"
- Subordinator-initial sentences | matches advisor | "While often overlooked", "Given the evolving", "Unlike in VoD systems"
- Transition-initial sentences | matches advisor | "However," at P9, P22; "By far," P21
- "while" per 1k | matches advisor | "While characteristics of traditional video", "While much of the emphasis"
- Citation rate per 1k | matches advisor | about 20 bracket citations in about 1800 words
- Oxford comma share | matches student | "broadcasters, viewers and popularity trends" lacks the comma (matches advisor, no serial comma)
- Spaced units | matches student | "2928 kb/s", "60 f/s", "1280 × 720 pixels"
- "ms" / "milliseconds" | matches neither | no ms; uses seconds and kb/s
- Decimals per 1k | matches advisor | almost none; whole approximations
- Headline N | matches neither | no participants; "about 1.5 million game players" [P5]
- Person noun | matches advisor | "users" ("users can broadcast", "the video experienced by the user")
- Descriptives | matches neither | no M/SD; "median bitrate is about 3000 kb/s" [P22]
- Effect sizes | matches advisor | none
- Caption style | matches advisor | "Fig. 2. Lengths. Complementary cumulative distribution (CCDF) of video lengths in seconds." (fragment, final period; matches student form)
- Definition before use | matches advisor | CCDF defined in the figure sentence ("shown in its complement (a CCDF)") [P19]
- Conclusion future work | matches student | "Future work may include ..." [P25]
- Roadmap | matches advisor | one semicolon-joined sentence [P7]
- Method sentence about the design | matches advisor | "We deploy a crawler to harvest and analyze Twitch.tv live streams" [P5]
- Nominalizations per 1k words | matches advisor | "characterization", "management", "recency", "self-similarity", "analysis" frequent
- Numbers per 100 words | matches advisor | results prose about 3-4 per 100 words
## E. If a writer with the student's habits imitated this paper
1. They would report with M, SD, tests and effect sizes; this paper uses only medians, percentages and visual inspection ("By visual inspection ... appears to be long-tailed").
2. They would use "players" or "participants"; this paper uses "users" and "broadcasters", "viewers".
3. They would define a term in a separate sentence; this paper folds it into the figure sentence ("(a CCDF)").
4. They would write "Future work could ..."; this paper writes "Future work may include ... Work may also include ...".
5. They would tell related work in past tense ("found"); this paper uses present ("Mehdi et al. [4] analyze").
6. They would add milliseconds and decimals; this paper uses whole approximations ("about 6300", "about 20,000").
7. They would write a motivated study design ("we designed and executed"); this paper says "We built a Web crawler" and "We deploy a crawler".
8. They would skip explicit comparisons to earlier data; this paper compares nearly every number to prior years ("As of 2011 ... As of 2014 ...") and frames it as a contribution.
## F. Register and word choice
- Academic vocabulary:
  1. "characterize" - "to characterize Twitch.tv" [P1]
  2. "ascertain" - "ascertain trends" [P5]
  3. "ephemeral" - "live, ephemeral nature of the broadcast" [P22]
  4. "pronounced" - "a pronounced correlation" [P6]
  5. "caters to" - "caters to the niche" [P2]
  6. "harvest" - "to harvest and analyze" [P5]
  7. "emerging" - "emerging systems" [P3]
  8. "ranks" - "ranks fourth in the U.S." [P5]
  9. "noticeable" - "There is a noticeable change" [P17]
  10. "longitudinal" - "additional longitudinal analysis" [P25]
  11. "corresponding to" - "corresponding to the HD resolutions" [P21]
  12. "crucial" - "is crucial for generalizing knowledge" [P5]
  13. "overlooked" - "often overlooked by the computer science community" [P5]
  14. "dependencies" - "time of day dependencies" [P17]
  15. "dissimilar" - "not dissimilar to, video lengths" [P19]
- Nominal style: "the growth in user generated multimedia content" [P2]; "online infrastructures and network management" [P3]; "comparison with past results for reproducibility" [P5]; "the number of broadcasters, viewers and popularity trends" [P5]; "the self-similarity of Internet traffic" [P6]; "capacity planning, management of streaming networks" [P23]; "the recency of our data" [P24]; "audio and video encoding characteristics" [P16].
- Plain spots: "Twitch.tv caters to the niche of live streaming video games as they are being played." [P2]; "We built a Web crawler to automatically gather information from Twitch.tv." [P12]; "The longest VoD is almost 50 days long." [P19].
- Verbs: (a) study/authors: analyze, deploy, built, gathered, ran, used, compare, describe, crawl, complement. (b) data: depicts, shows, confirm, appears, correlates, make up, include, consist. Quotes: analyze "Mehdi et al. [4] analyze data from September 2011 to January 2012." [P9]; depicts "Figure 5 depicts a cumulative distribution of the live stream bitrates." [P22]; confirm "These correlations confirm previous research" [P24]; built "We built a Web crawler" [P12].
- One-sentence fingerprint:
  1. "Our work complements these previous studies and fills gaps in the knowledge of live streaming content in several ways:" [P4]
  2. "As in our work, they analyze the number of live streams with time of day and day of week correlations." [P9]
  3. "The x-axis is the frame rate in frames per second (f/s) and the y-axis is the cumulative distribution." [P22]
  4. "By far, the two most dominant live stream resolutions are 1280 × 720 pixels and 1920 × 1080 pixels" [P21]
  5. "Future work may include additional longitudinal analysis of Twitch.tv as the system continues to evolve." [P25]
