# Voice: Characteristics of Streaming Media Stored on the Web (C-Jour-2005_video-crawler)
claypool_lab | 2005 | ACM Transactions on Internet Technology (TOIT)

Paper read in full from the deep-read text. Counts are rough (the text is about 6,500 words and 57 numbered paragraphs). The extracted text has no Introduction or Related Work heading; P1 is the abstract, Section 2 starts at P2, and the rest runs to P57.

## A. Section by section

### Abstract [P1]
- Moves in order: (1) context: connectivity improvements let users stream media from distant servers; (2) user expectation: one sentence on what new users expect; (3) scale: one statistic (350,000 hours per week, 2001) with a contrast to on-demand volume.
- Sentence shapes: 3 sentences, all long (about 30 to 45 words). Openers are nouns or subject phrases: "Improvements in the connectivity levels", "Whether it is news, sports, or entertainment clips", "In 2001, Real Networks estimated". No "we" or "this paper" in the abstract.
- Templates:
  - "{Trend} have enabled {users} to {act} from {distant source} to {client}."
  - "{Statistic} was being {activity} each week over the {network}, and this statistic does not include {excluded volume}."
- Quotes:
  - "the newest generation of Web users expect the convenience of being able to initiate audio and video streams" [P1]
  - "In 2001, Real Networks estimated that 350,000 hours of online entertainment was being broadcast each week" [P1]

### Introduction
absent as a labeled section. Motivation is folded into the abstract (P1) and into P49 ("Many researchers worry about the anticipated large increase in the volume of streaming media").
- Quote: "Many researchers worry about the anticipated large increase in the volume of streaming media" [P49]

### Related work
absent as a section. Prior work appears inline in the results (Acharya and Smith 1998, Mena and Heidemann 2000, Chung et al. 2003, Downey 2001, Crovella and Taqqu 1999). Prior findings are reported in past tense; prior technical claims in present.
- Quotes:
  - "In 1997, Acharya and Smith [1998] reported finding 22,600 media URLs" [P16]
  - "Previous work [Chung et al. 2003] suggests that such multiple bitrate technologies occur in many video clips" [P55]

### Methodology / system (Section 2, P2 to P15)
- Moves in order:
  - P2 tool choice: Larbin was modified to create Media Crawler; crawl logic in one sentence.
  - P3 protocol gap: firewall restrictions force HTTP streaming, so extensions are also checked.
  - P4 design constraint: uniqueness check cost grows, so crawls were run serially from several start pages.
  - P5 start-page rationale: pages chosen for popularity and well-connected users, spread over ten countries.
  - P6 selection detail: Nielsen ranking, fallback to a newspaper or news portal, seven US pages by category.
  - P7 procedure: 17 instances, one million unique URLs each, then a separate dedupe program.
  - P8 validity threat: link rot; second stage run within 24 hours to limit invalid URLs.
  - P9 to P13 tool description: one paragraph per media type (Real, Windows, QuickTime), each naming the custom tool, its SDK, and what it records.
  - P14 execution: dates, run times, and a pointer to the earlier paper.
  - P15 roadmap: one long sentence naming the four analysis components and the section that takes up each.
- Sentence shapes: passive procedure dominates ("was modified", "were built", "was run", "were used"). Subjects of active verbs are the tools or the data, not the authors ("Our tools examine", "Media Crawler recursively traverses"). Sentences run 20 to 35 words.
- Templates:
  - "To {purpose}, {tool} was {modified/built} from {existing component}."
  - "{Tool} gathers {content attributes} such as {list}."
  - "{Process} was {conducted} less than {interval} after {prior step}."
- Quotes:
  - "To facilitate retaining the identity of audio and video URLs while crawling the Web" [P2]
  - "Due to current firewall restrictions [Merwe et al. 2002], audio and video are sometimes streamed over HTTP." [P3]
  - "This factor necessitated a strategy of launching Media Crawler serially from multiple starting Web pages" [P4]

### Results / analysis (Sections 3.1 to 3.3, P16 to P39)
- Moves in order:
  - P16 aggregate counts and a historical comparison to 1997 (rough growth estimate, with a caveat about paid content).
  - P17 distribution per server, with a CCDF definition inside the figure paragraph.
  - P19 to P20 product share (72 percent) and the availability filter (29,027 of 39,490).
  - P21 to P24 playlists, live versus prerecorded, outlier removal (three clips, stated plainly).
  - P25 durations versus 1997; median values; "This suggests" interpretation.
  - P26 to P31 the long-tail test: why it matters, five numbered steps, the p-value conclusion.
  - P32 to P36 video bitrate and resolution: background standards, then what the CDF shows, then implications.
  - P37 audio bitrates, compared with 1999 work.
  - P38 codec effects, with one sentence per codec.
- Sentence shapes: procedure in past passive; findings in present ("Figure 8 focuses", "Table I itemizes"); interpretation in present with hedge ("suggests", "implies", "may be"). Sentence openers often a connective: "Thus," (P7, P16, P31, P32, P55), "However," (P17, P28, P52), "Moreover," (P51, P53), "Hence," (P4), "Consequently," (P5), "Given that" (P43, P45), "While" (P21, P23, P47, P55).
- Templates:
  - "{Figure} {graphs/depicts/presents} {the distribution} of {measure} for {groups}."
  - "{Quantity} {is/was} {number} ({percent}), and {contrast}."
  - "This {suggests/implies/indicates} {implication} {hedge} {future or general claim}."
- Quotes:
  - "Figure 3 graphs the percentage of audio and video for each of the three major media types." [caption list, Figure 3]
  - "The median duration of all clips is about 3 minutes" [P25]
  - "Visual inspection of the duration distributions in Figure 5 implies that the durations of the stored audio and video clips may be long-tailed." [P28]

### Analysis of sample size and starting points (Section 4 text, P40 to P48)
- Moves in order: P40 feasibility (crawling the whole Web is impractical; "more than 16 years"); P41 question framing; P42 four questions, each as a dash-led line; P43 to P44 plateau analysis by URL count; P45 to P46 random subsets of starting points; P47 US versus non-US; P48 conclusion with a qualified "one could argue".
- Sentence shapes: "the strategy was to ..." and "Four specific questions were considered." Passive for method. Hedged, qualified conclusion in P48.
- Templates:
  - "To ascertain whether {sample} is an adequate sampling of {population}, the strategy was to {evaluate effect}."
  - "{Result} remains {constant/similar} at {plateau}, so {further sampling} is not likely to change the results."
- Quotes:
  - "To ascertain whether this set of URLs is an adequate sampling of the Web" [P41]
  - "one could argue that using nine or more starting points with 600,000 URLs per starting point provides a sample space large enough" [P48]

### Discussion / implications (P49 to P55)
- Moves in order: P49 why current data matter (outdated models are "risky"); P50 restatement of goal with scale; P51 historical comparison with growth figures; P52 summary of the main findings in one paragraph; P53 interpretation of bitrate (modems still a niche, video bitrates rising); P54 standards; P55 caveat (advertised bitrates versus actual rates), then one proposed extension.
- Sentence shapes: "we find" appears once (P51); otherwise the paper speaks of "this investigation", "this report", "this article", "this research". Hedged future claims ("it can be expected that", "is likely to").
- Quotes:
  - "By comparing work in past studies, we find that the total volume of streaming media" [P51]
  - "make it risky to use outdated characterizations to represent the current behavior of audio and video Internet traffic" [P49]

### Conclusion and future work (P56 to P57)
- Moves in order: P56 limit of scope (stored content only, not actual streaming), then "Future work could ..." with two concrete directions; P57 scope again and a second direction (peer-to-peer).
- Sentence shapes: "Future work could complement these results with" (modal, no "our future work"); "may provide valuable insights" for the second direction.
- Quotes:
  - "Future work could complement these results with measurements of actual streaming behavior." [P56]
  - "Tools to crawl peer-to-peer file sharing systems and analyze the multimedia content found may provide valuable insights" [P57]

### Limitations
absent as a labeled section. The sampling discussion (P40 to P48) and the scope notes (P16 "Note, nothing in this investigation takes into account Web pages that a client pays to reach"; P57 "Our crawling methodology is specifically targeted at locating and analyzing streaming media") do the limitations work.

## B. Results reporting
- How a figure or table comes in, step by step:
  1. A caption-style or in-text sentence names the figure and its verb ("graphs", "presents", "demonstrates", "focuses on").
  2. A value or a shape is given first ("the median encoded bitrate is around 200 Kbps"), then the comparison, then a sentence of interpretation.
  3. Interpretations are hedged and usually general ("This suggests the potential for a major increase in clip durations in the near future." [P25]).
  - Example 1: "Figure 12 demonstrates that, at the 10.2 million URL plateau and beyond, all the percentages for the various media product types remain constant." [P43]
  - Example 2: "The CDF of the duration of available audio and video clips is presented in Figure 4." [P25]
- Formats for statistics and numbers (each quoted once):
  - Percent with no space: "about 1% of the streaming media servers" [P17]
  - Count with parenthetical percent: "29,027 (about 74%)" [P20]
  - Curvature and p-value in decimals: "the p-value is 0.498" [P45]
  - Sample size with comma-spaced thousands: "n = 11, 836 samples" [P30]
  - Spaced units with spelled-out "Kbps" and "Mbps": "about 2–4 Mbps" [P32]
  - Resolution with multiplication sign: "320 × 240 (half-screen)" [P35]
  - Multiplier arithmetic in text: "17 × 200, 000" [P43]
- Tense, person and hedging:
  - Method and procedure: past passive. Findings: present. Interpretation: present with hedge.
  - Person: "we" once (P51); "Our" four or five times ("Our tools examine", "Our crawling methodology"). Most sentences are impersonal ("the data analysis implies", "this investigation").
  - Hedges around a number: "about", "approximately", "roughly", "likely", "may", "suggests". A number is usually followed, not preceded, by the claim it supports.
  - Before a number: a noun or the figure reference ("The median duration of all clips is about 3 minutes"). After: a contrast or a "This suggests".
- Number load:
  - Values live mostly in prose (Section 3 and Section 4), and in captions for the CDF figures. Tables are referenced (Table III) but not described in prose.
  - A typical results sentence carries one to two numbers; the densest prose sentence carries five in one clause: "There are n = 11, 836 samples in the audio distribution with μ = 0.004845, and there are n = 16, 282 samples in the video distribution with μ = 0.003722." [P30]
  - Numbers per 100 words: heavy (rough 5 or more), above both reference profiles.

## C. Characteristic words
(non-topic words and short phrases, most characteristic first)
1. Thus, (sentence opener, 8 or more uses) "Thus, the percentage of audio and video objects stored on the Web has increased" [P16]
2. However, (contrast opener) "However, the graph indicates that about 1% of the streaming media servers" [P17]
3. Moreover, (additive opener) "Moreover, given that the Google search engine currently indexes more than 3 billion Web pages" [P16]
4. Hence, (causal opener) "Hence, the time to determine URL uniqueness grows with the number of previously identified unique URLs" [P4]
5. Consequently, (causal opener, rare) "Consequently, in selecting multiple starting points for Media Crawler" [P5]
6. Given that (causal framing before a claim) "Given that the number of media URLs encountered in each of the 3.4 million URL data sets are approximately the same" [P43]
7. While (contrast clause, about 6 uses) "While all three media formats support both live and prerecorded streaming content" [P23]
8. Since (causal, about 4 uses, not temporal) "Since another goal of this investigation was to not only consider stored streamed media" [P5]
9. suggests (about 8 uses, for data) "This suggests the potential for a major increase in clip durations" [P25]
10. implies (about 6 uses, data to consequence) "This implies future streaming traffic with larger frame sizes and higher bitrate demands on the Internet." [P36]
11. indicates (data verb) "However, the graph indicates that about 1% of the streaming media servers" [P17]
12. likely (hedge, about 6 uses) "These small window sizes relative to the resolutions of typical desktop monitors are likely chosen" [P36]
13. may (hedge in conclusions and tests) "This implies that the distribution of playout durations for the streaming media clips encountered by Media Crawler may be long-tailed." [P31]
14. roughly (approximation marker) "roughly an order of magnitude longer than the next shortest streaming clip" [P24]
15. approximately (approximation with a number) "approximately 12.1% of the Windows Media clips have multiple bitrate encoding levels" [P34]
16. Note, (interjection, plain) "Note, nothing in this investigation takes into account Web pages that a client pays to reach." [P16]
17. this investigation (self-reference, not "this paper") "Note, nothing in this investigation takes into account" [P16]
18. significant / ramifications (weight words) "has important ramifications on network quality of service" [P34]
19. to ascertain (formal purpose clause) "To ascertain the effects of different cultural starting points" [P47]
20. a useful niche (evaluative noun phrase) "The ability to have streaming content suitable for modems is a useful niche" [P53]

Notes on what is absent: no "in essence", "importantly", "it is worth noting"; intensifiers are rare ("substantially", "significantly", "dramatically" once each).

## D. Against the reference profiles
Rows with clear evidence only. Rough counts are marked as such.
- Mean sentence length | no evidence | skipped (paragraph-level reading only; sentences are long, often 25 to 40 words)
- Short sentences (share) | matches neither | a few very short sentences ("These three clips were removed from all subsequent analysis." [P24]); rough share well under 10 percent
- Paragraph | matches neither | rough: paragraphs often 80 to 120 words, with four or five sentences (P15, P16, P36, P38), above both profiles
- One-sentence paragraphs | matches neither | 3 or 4 of 57 paragraphs (about 6 percent), e.g. "Self-similar traffic is difficult to manage ..." [P26]; below both profiles
- "we" per 1k words | matches neither | about 1 use in the whole text ("we find" [P51]), far below both
- "our" per 1k words | matches neither | about 4 or 5 uses ("Our tools examine" [P23]), rough 0.7 per 1k, below both
- Past-tense verb share | matches student (rough) | procedure is past passive ("was modified", "were removed"), so past share is high in Sections 2 and 4
- Present-tense verb share | no clear evidence | skipped
- Related work tense | matches student | past for prior findings ("reported finding" [P16]; "found 100% of the playout rates" [P37]); present for cited technical claims ("Previous work ... suggests" [P55])
- Own earlier work | matches advisor | third person, cited ("see Li et al. [2003] for more details" [P14]); about 10 cites to the earlier paper
- Hedges per 1k | matches advisor (rough) | rough 10 to 14 per 1k: "may", "likely", "suggests", "approximately", "roughly"
- Subordinator-initial sentences | no clear evidence | skipped
- Transition-initial sentences | matches advisor (rough) | rough 4 to 5 percent: "Thus", "However", "Moreover", "Hence", "Consequently" open about 12 sentences
- "since" per 1k | matches student (rough) | about 4 uses in the text, about 0.5 per 1k (closer to the 0.15 student value than the 1.04 advisor value)
- "while" per 1k | matches advisor (rough) | about 6 uses, about 0.9 per 1k (closer to the 2.21 advisor value)
- Citation rate per 1k | matches advisor | rough 6 to 7 per 1k; dense bracketed citations ("[Merwe et al. 2002]", "[Chung et al. 2003]")
- Oxford comma share | matches student | every serial list with three or more items has the comma: "Real Media, Windows Media, and Apple QuickTime Media" [P19]
- Spaced units ("25 ms") per 1k | matches advisor (rough) | rough 4 per 1k ("about 2–4 Mbps", "28.8 Kbps modems"), between the two profiles, closer to advisor
- "ms" / "milliseconds" per 1k | no evidence | skipped (no ms or milliseconds in the text)
- Decimals per 1k | matches advisor (rough) | rough 3 per 1k (curvature values such as "the curvature of the audio distribution tail is 0.0378" [P29]); closer to the 3.7 advisor value
- Headline N | no clear evidence | skipped (no participants; counts are numerals for large numbers and spelled out for small ones: "seven US Web pages" [P6], "17 distinct" [P16])
- Person noun | matches advisor | "users" throughout: "well-connected users" [P5], "end users" [P33]
- Descriptives | no clear evidence | skipped (no M and SD; medians and p-values instead)
- Effect sizes | matches advisor | none; the only statistic is a p-value from a curvature test, with no effect size
- Caption style | matches student | fragment ending in a period: "Fig. 2. Percentage of each media type." (figure captions in the extracted list)
- Definition before use | matches student | CCDF defined in the figure paragraph itself: "The complementary cumulative distribution function (CCDF) of the number of URLs found per server is given in Figure 1." [P17]
- Conclusion future work | matches student | "Future work could complement these results with measurements of actual streaming behavior." [P56]
- Roadmap | matches neither | one long sentence, but comma-joined, not semicolon-joined: "Analysis of the data collected by Media Crawler is divided into four components, three of which are discussed in this section ..." [P15]
- Method sentence about the design | matches neither | passive and impersonal: "the strategy was to evaluate the effects of smaller sample sizes" [P41]
- Word length | no clear evidence | skipped
- Nominalizations per 1k | matches advisor (rough) | dense nominal phrasing throughout; nominalizations probably near the advisor value of 49 per 1k
- Numbers per 100 words | matches neither | rough 5 or more per 100 words, above both profiles

## E. If a writer with the student's habits imitated this paper
1. Writing flat claims where this paper hedges. The paper says "may be long-tailed", "likely to change", "suggests the potential". Instead of "the durations are long-tailed," write the hedged version with "suggests" or "may."
2. Adding effect sizes (dz, Bonferroni) to the curvature test. This paper reports only p-values from 1,000 Pareto samples and a curvature difference (d); it stops at "the null hypothesis ... cannot be rejected" [P31].
3. Writing "players" for the population. The paper says "well-connected users" and "end users" [P5, P33].
4. Writing a headline N in words with digits in parentheses. The paper uses numerals for large counts ("11,533,849 unique URLs") and words for small ones ("seven US Web pages" [P6]), with no parentheses.
5. Using "we designed and executed a user study" style. Here the method is passive and impersonal: "the strategy was to evaluate the effects of smaller sample sizes" [P41]. Authors act through "our tools" or "this investigation", not "we ran".
6. Dropping the baseline in a trend claim. The paper gives both endpoints and the interval: "increased more than five-fold from about 0.09% in 1997 to about 0.47% in 2003" [P16].
7. Summarizing a statistical procedure in one sentence. The paper numbers the steps (1) to (5) and gives every number, so a reader can reproduce the test [P29 to P30].
8. Using short, punchy paragraphs (about 70 words, 3 sentences). This paper's paragraphs run longer, often 80 to 120 words with 4 or 5 sentences, and results are carried by one long paragraph per topic.

## F. Register and word choice

### Academic vocabulary (plainer word in brackets)
1. ascertain [find out]: "To ascertain the effects of different cultural starting points" [P47]
2. necessitated [required]: "This factor necessitated a strategy of launching Media Crawler serially" [P4]
3. ramifications [effects]: "has important ramifications on network quality of service" [P34]
4. impractical [not feasible]: "but today that is impractical" [P40]
5. facilitate [help]: "To facilitate retaining the identity of audio and video URLs" [P2]
6. itemizes [lists]: "Table I itemizes the set of URL extensions" [P3]
7. analogous to [similar to]: "analogous to those recorded by TestPlay" [P12]
8. predominance [dominance]: "The predominance of videos targeted towards broadband connections" [P33]
9. infrequently [rarely]: "the data analysis implies this occurs infrequently" [P21]
10. adhere to [follow]: "media providers tend to adhere to standard picture dimensions" [P54]
11. coupled with [linked to]: "tightly coupled with the availability of high bitrate Internet connections" [P5]
12. Armed with [Equipped with]: "Armed with custom-built media player analysis tools" [P50]
13. substantially [much]: "is substantially longer than in 1997" [P52]
14. in principle [in theory]: "While in principle each media URL can be a playlist" [P21]
15. Consequently [So]: "Consequently, in selecting multiple starting points" [P5]

### Nominal style (verbatim noun-heavy phrases)
1. "the availability of high bitrate Internet connections" [P5]
2. "the steepness of the slope in the CCDF" [P28]
3. "The characteristic difference between a long-tailed distribution" [P28]
4. "the similarity in the distribution of video playout durations" [P44]
5. "the predominance of videos targeted towards broadband" [P33]
6. "the convenience of being able to initiate audio and video streams" [P1]
7. "improvements in streaming technologies make it possible" [P33]
8. "From the measurements, one sees that" [P34]

### Plain spots
1. "Two new tools were used to analyze Real Media content." [P10]
2. "Most stored audio and video clips are relatively brief." [P25]
3. "Closer inspection revealed these clips were actually a form of streaming text" [P24] (conversational "actually")

### Verbs
(a) What the study or authors do: examine, analyze, crawl, gather, build, remove, consider, evaluate, use, ascertain.
   - Typical quote: "Our tools examine attributes in the streaming media header" [P23]
   - Typical quote: "Crawling the 17 million URLs and analyzing the media clips used in this study took over one month." [P40]
   - Typical quote: "Four specific questions were considered." [P41]
   - Typical quote: "Two new tools were used to analyze Real Media content." [P10]
(b) What the data show: suggest, indicate, imply, demonstrate, reveal, show, remain.
   - Typical quote: "This data indicates that the durations of videos stored on the Web today are significantly longer" [P25]
   - Typical quote: "This implies future streaming traffic with larger frame sizes" [P36]
   - Typical quote: "Figure 12 demonstrates that" [P43]
   - Typical quote: "Closer inspection revealed these clips were actually a form of streaming text" [P24]

### One-sentence fingerprint (most recognizable sentences)
1. "Thus, the percentage of audio and video objects stored on the Web has increased more than five-fold" [P16]
2. "Note, nothing in this investigation takes into account Web pages that a client pays to reach." [P16]
3. "Thus, the relatively high p-values in step 5 means the null hypothesis that the samples come from a long-tailed distribution cannot be rejected." [P31]
4. "Visual inspection of the duration distributions in Figure 5 implies that the durations of the stored audio and video clips may be long-tailed." [P28]
5. "Given that the number of media URLs crawled is approximately the same for each group of three starting points" [P45]
