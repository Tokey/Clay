# Anatomy: Measurement-based Analysis of the Video Characteristics of Twitch.tv (C-Conf-2015_twitch-tv)

## 1. Study type and thinking process
- Study type: measurement study. Short IEEE GEM 2015 conference paper: 4 pages including references; Claypool plus two undergraduate co-authors, whose IQP report is cited as [10]; about 2,000 words, 25 paragraphs, 5 figures, 0 tables, 11 references.
- Research questions / goals: no RQs stated. Verbatim goals: "In order to better understand the characteristics of live streaming systems, we analyze Twitch.tv, currently the most popular live streaming service." [P5]; "This work seeks to complement previous live streaming characterization by confirming select previous results and filling the gap in live streaming knowledge with video characteristics." [P23]. Inferred questions: (a) how does the live-stream count vary by hour and weekday/weekend, and has it grown since 2011/2014? (b) are VoD lengths heavy-tailed? (c) which resolutions, frame rates and bitrates do popular streams use?
- Motivation chain:
  - Context: "inexpensive, yet powerful end-user devices" -> user-generated content -> live streaming (YouTube, Twitch.tv) [P2].
  - Problem: planning "online infrastructures and network management" requires understanding these emerging systems [P3].
  - Gap: VoD has been studied thoroughly [2], [3]; "relatively fewer studies for live streaming systems [4]–[7]"; frame rate and resolution have never been measured [P3], [P5].
  - This paper: crawl Twitch.tv in January 2015, chosen for its size (1.5 million broadcasters a month, 1.8% of U.S. peak traffic) [P5].
  - Approach: an hourly Scrapy crawler on the Twitch API plus a stream analyzer run on the top-10 streams twice a day [P12]-[P15].
  - Findings: time-of-day/day-of-week correlation (confirming earlier work) and about twice as many streams as in 2014; VoD lengths look heavy-tailed; 720p/1080p dominate; about 40% of streams run at 60 f/s [P6], [P24].
  - Implications: "capacity planning, management of streaming networks, the design of new live streaming systems"; adds to Internet traffic self-similarity [P20], [P23].
- Design decisions with their stated justification:
  - Twitch.tv as the target | largest live game-streaming service, large traffic share | "Twitch.tv already ranks fourth in the U.S. for peak Internet traffic, accounting for 1.8% of all traffic during peak hours [9]."
  - Fresh data (Jan 2015) | the systems change quickly | "frequent analysis is needed in order to represent and understand current behavior and ascertain trends."
  - Add frame rate and resolution | never analyzed before | "Our analysis describes live streaming characteristics that have not been analyzed, including frame rates and frame resolutions."
  - Compare each result with past work | reproducibility | "comparison with past results for reproducibility, one of the main principles of the scientific method"
  - Crawler built on Scrapy | only "open source", Python | "an open source Web crawler built in Python, which we modified to obtain information from the Twitch.tv API"
  - Third-party stream analyzer | to get per-stream video data | "In order to gather technical information about an active stream, we used a stream analyzer"
  - Top-10 streams by viewers, at 4 p.m. and 11 p.m. | no reason given | "the analyzer was used on the ten most popular streams (based on number of viewers) twice a day"
  - Log-log CCDF for VoD lengths | makes the tail visible | "shown in its complement (a CCDF) with logscale axes to allow for clearer examination of the tail"
  - Tail judged by eye against a stated criterion, no fit | stated test | "The definitive test for a long-tailed distribution is that the steepness of the slope in the graph does not increase in the extreme tail."
  - Extra fields moved to the student report | space (implied) | "Analysis of the additional data can be found in our full report [10]."
- If a user study / measurement study: not a user study (no participants, IVs or questionnaires). What was measured: hourly counts of live streams and VoDs plus every VoD length (crawler); resolution, frame rate and bitrate per stream (analyzer). Also collected but not analyzed: encoding, broadcast delay, timestamps, viewers, VoD views, game name [P16]. Tools: Scrapy (Python) on the Twitch.tv RESTful API, and the r-1.ch analyzer; both URLs are footnotes. Period: Jan 1-23, 2015, called "about one month". Repetitions: hourly crawl; analyzer on 10 streams x 2 per day. No N is ever reported (inferred: about 552 crawls, at most about 460 stream samples). Metrics: counts, median, mean, max, %. All times are U.S. EST.
- Analysis actually performed: descriptive statistics and plots only, no tests. Order: (1) aggregate: stream count by hour for a "representative" weekday vs weekend (Fig. 1), then growth vs 2011/2014; (2) VoD-length CCDF (Fig. 2): median and max, compared with YouTube and earlier live durations, then the heavy-tail and self-similarity argument; (3) per stream: resolution histogram (Fig. 3) plus mean bitrate by resolution; (4) frame-rate CDF (Fig. 4); (5) bitrate CDF (Fig. 5), compared with 2014. Aggregate first, then individual streams; 3 of the 5 figure discussions include a dated prior-work comparison.
- How claims are scoped, generalized and hedged: novelty is hedged ("to the best of our knowledge"). The heavy tail is hedged in the intro and results ("appear to be", "may contribute", "By visual inspection ... appears") but stated flatly in the conclusion ("are heavy-tailed"). The causal guess uses "likely because". Top-10 samples are generalized to "live streams" / "almost 95% of all Twitch.tv live streams", although the intro and conclusion do say "the most popular streams". 23 days are rounded to "about one month". No limitations are discussed.

## 2. Section-by-section move map
### 0 Abstract - five-sentence funnel: context, gap, need, method, findings; no numbers
[P1] Funnel abstract: tech growth -> VoD understood, live less so -> need for planning -> crawler + analyzer on Twitch.tv -> confirms + novel | template: "{Technology} advances have brought a growth in {phenomenon}, where users can {action}. While characteristics of {traditional class} are relatively well understood, {new class} has received comparatively less attention. A better understanding of such systems is needed to plan for future systems and architectures. This paper uses {tools} to characterize {system}, the most popular {class}. Analysis of the data confirms {known result} from previous research, while providing novel {new metrics} analysis."
### I Introduction - device trend -> measurement gap -> numbered contributions -> system stats -> findings preview -> roadmap
[P2] Context: growth in devices and content narrowed to Twitch's niche; the system gets a URL footnote at first mention | template: "The spread of {inexpensive, yet powerful X} has enabled the growth in {Y}, most notably through {A} and {B}. Most recently, {services}, such as provided by {S1} [N] and {S2},{fn} have enabled users to {action}. {S2} caters to the niche of {niche}."
[P3] Need + gap: planning requires understanding; VoD studied thoroughly, live only thinly (range citation) | template: "In order to adequately plan for {infrastructure}, it is important to understand the characteristics of these emerging systems. For traditional {class} (e.g., {ex}), there have been thorough studies characterizing {A} [N] as well as {B} [N], but there have been relatively fewer studies for {new class} [N]–[M]."
[P4] Contribution lead-in ending in a colon | template: "Our work complements these previous studies and fills gaps in the knowledge of {topic} in several ways:"
[P5a] Numbered list ("1) 2) 3)"), each item a one-line claim plus a justification: recency, new metrics, comparison/reproducibility | template: "1) Our data is more recent, as of {Month Year}. Given the evolving nature of {X}, frequent analysis is needed in order to {goal}. 2) Our analysis describes {characteristics} that have not been analyzed, including {m1} and {m2}. Such analysis moves beyond {old metrics} ... and, to the best of our knowledge, is the first such analysis for {domain}. 3) Our results are compared to previous work, where applicable. While often overlooked by {community}, {practice} ... is crucial for {benefit}."
[P5b] (separate PDF paragraph, merged by extraction) Why this system (popularity stats with citations) + what we did | template: "In order to better understand {goal}, we analyze {system}, currently the most popular {class}. Every month on {system} about {N} million {users} broadcast {M} million {items} to {K} million viewers [N]. {System} already ranks {ordinal} in the U.S. for {metric}, accounting for {p}% of {total} [N]. We deploy a {tool} to harvest and analyze {data} for about {duration} in {Month Year}, and analyze {focus}."
[P6] Findings preview: three findings, each tagged as confirming or novel | template: "Analysis of the results shows {finding 1}, confirming results from previous studies. {Finding 2} appear to be {property}, which may contribute to {implication}, a result shown for {other domain} but novel analysis for {this domain}. Additional novel analysis shows {finding 3} and about {p}% of {items} have {value}, much higher than traditional {baseline} around {value}."
[P7] Roadmap in one sentence, semicolon-separated | template: "The rest of the paper is organized as follows: Section II introduces work most related to this paper; Section III describes our methodology to {verb} {data}; Section IV analyzes the results; and Section V summarizes our conclusions and presents possible future work."
### II Related Work - restate own data scope, then one contrast paragraph per prior study, in order of data date
[P8] Positioning: our data date and analysis scope, used as the yardstick | template: "Our {system} data set is from {Month Year}. Our aggregate analysis includes {A} versus {B}. Our individual {unit} analysis includes {m1}, {m2} and {m3}, as well as {m4}."
[P9] Prior study 1: data period, overlap, gaps | template: "{Name} et al. [N] analyze data from {Month Year} to {Month Year}. As in our work, they analyze {overlap}. However, they do not analyze {gap}. They have analysis of {X}, but not of {Y}."
[P10] Prior study 2 (two authors, two papers): period, overlap, the single shared metric | template: "{A} and {B} [N], [M] analyze {system} and {system2} data from {Month} to {Month Year}. As in our work, they analyze {overlap}. The only {kind} they analyze is {metric}."
[P11] Prior study 3: no overlap, but one number we reuse | template: "{A} and {B} [N] analyze {system} from {Month} to {Month Year}. They do not analyze any of the same {system} data as we do, but do show {fact} is about {value}."
### III Methodology - tool built, what it gathered, second tool, schedule, deferred data
[P12] Tool: crawler built on an open-source framework (URL footnote), then how the API works | template: "We built a {tool} to automatically gather information from {system}. Our {tool} is based on {framework},{fn} an open source {kind} built in {language}, which we modified to obtain information from the {system} API. {System} uses a {style} API, providing {info}. The API consists of {mechanism}, e.g., {example}."
[P13] What the crawler collected, in one sentence | template: "The crawler gathered the number of {A} and the number of {B}, as well as the {attribute} for each {B}."
[P14] Second tool, defined by its input and output (URL footnote) | template: "In order to gather {kind} information about {object}, we used a {tool}{fn} that takes in {input} as input and provides {o1}, {o2} and {o3} as output."
[P15] Sampling schedule: period, frequency, which streams, times of day | template: "The {tool} ran every {interval} from {Month} {ordinal} to {Month} {ordinal}, {Year}. During this time, the {tool2} was used on the {number word} most popular {items} (based on {criterion}) {frequency}, at {time1} and {time2}."
[P16] Extra data listed, analysis deferred to the full report | template: "Additional data gathered on the {items} included {list}, and on the {items2} included {list2}. Analysis of the additional data can be found in our full report [N]."
### IV Results - one paragraph per figure: why the metric matters -> "Figure N depicts" -> axes -> numbers -> prior work
[P17] Fig. 1: domain truism, figure intro, axes, series key in prose, min/max, weekday/weekend gap | template: "{Traffic} often shows {pattern}, with {explanation}. Figure N depicts the number of {items} over {range} for a representative {A} and {B}. The x-axis is {x} in {unit} ..., and the y-axis is {y}. The {color} “{marker}” trendline is {A} and the {color} “{marker}” trendline is {B}. There is a noticeable change in {y} over {x}, with the minimum around {t1} and a maximum of {k}x to {m}x the minimum around {t2}. {B} has more {items} than does {A} at all {x}, from about {p}% more at {t} to about {q}% more at {t'}."
[P18] Growth over time from prior studies' counts, then our count as a multiple | template: "At the end of {year}, {system} had about {N} {items}, with similar {pattern} [N]. By early {year}, {system} had grown to about {M} {items}, with similar {pattern} [N], [M]. The number of {items} we observe about one year later is approximately double."
[P19] Fig. 2: concession opener for a second topic, figure intro with the reason for the plot type, median (+ unit conversion), max, prior comparisons | template: "While much of the emphasis is on {main}, {system} also includes {secondary} ({ABBR}) that {function}. Figure N depicts the cumulative distribution of {var} in {unit}, shown in its complement (a CCDF) with logscale axes to allow for clearer examination of the tail. The median {var} is {value} {unit} (about {value2} {unit2}), slightly higher than, but not dissimilar to, {comparison} [N]. The longest {item} is almost {value} {unit} long. As of {year}, ... [N]."
[P20] Interpretation: cite theory, if-then link, criterion, visual verdict | template: "Previous studies [N] have suggested {X} may contribute to {Y}. If {our distribution} is long-tailed, then {implication}, especially as {trend}. The definitive test for {property} is that {criterion}. By visual inspection, the {distribution} in Figure N appears to be {property}."
[P21] Fig. 3: contrast with VoD, why it matters, histogram intro, axes, dominant categories, mean-bitrate ratio | template: "Unlike in {other systems} where {mechanism}, {system} {items} are {behavior}. Both the {user experience} as well as the {network traffic} is impacted by {choice}. Figure N depicts a histogram of the {var}. The x-axis is {x} in {unit}, sorted from smallest to largest, and the y-axis is the percentage of the {items} at the given {x}. By far, the two most dominant {var} are {v1} and {v2}, corresponding to {names}, respectively, with a small number at other {var}. The mean {m} for {items} at {v2} is {value} {unit}, about {r} times the mean {m} at {v1} of {value} {unit}."
[P22a] Fig. 4: "As for" link, CDF intro, axes with unit definition, modes with % in parentheses, contrast + "likely because" | template: "As for {previous}, the {user experience} and the {network traffic} is impacted by {var}. Figure N depicts a cumulative distribution of the {var}. The x-axis is {var} in {unit words} ({unit}) and the y-axis is the cumulative distribution. About half of {var} are at the “{label}” rates of {v1} ({p1}%) {unit} or {v2} ({p2}%) {unit}. However, unlike {traditional}, about {p}% of {items} have {value}, likely because {reason}."
[P22b] (separate PDF paragraph, merged by extraction) Fig. 5: network-requirement opener, CDF intro, axes, median and range, 2014 comparison | template: "Networks supporting {app} must be able to provide {resource} since {reason}. Figure N depicts a cumulative distribution of the {var}. The x-axis is the {var} in {unit words} ({unit}) and the y-axis is the cumulative distribution. The median {var} is about {value} {unit} with a fairly even distribution of {var} from about {low} to a maximum of about {high}. In early {year}, the median {var} for {system} was {value} for {cond}, and only slightly less for {cond2} [N], [M]."
### V Conclusion - why it matters, what was done, findings with numbers, three-sentence future work
[P23] Value + "this work seeks to" + method recap | template: "A better understanding of {topic} can help in {use1}, {use2}, {use3}, and in {use4}. This work seeks to complement previous {topic} characterization by confirming select previous results and filling the gap in {topic} knowledge with {new}. To do this, we crawl {system}, the most popular {class}, and analyze {focus} for a one-month period in {Month Year}."
[P24] Findings restated in results order, with new exact counts and confirm/novel tags | template: "Analysis of the results shows {var} correlates with {A} and {B}, with {t1} on the {cond} having the fewest {items} (about {N}) and {t2} on the {cond2} having the most (about {M}). These correlations confirm previous research, but the recency of our data shows {growth}. {Var} are heavy-tailed, which may contribute to {Y}, a result shown previously for {domain} but a novel finding for {this domain}. Typical {categories} make up almost {p}% of all {items}. While traditional “{label}” rates around {v} make up about {p}% ..., {v2} also make up {p}% ..., this latter rate uncommon compared to traditional video."
[P25] Future work in three sentences (longitudinal, deeper, other systems) | template: "Future work may include additional longitudinal analysis of {system} as the system continues to evolve. Work may also include in-depth analysis of {behavior} in response to {stress}. Other {class}, such as from {S} [N], can also be studied."

## 3. Signature phrasing
**Section openers**
- "The spread of inexpensive, yet powerful end-user devices has enabled the growth in user generated multimedia content" [P2]
- "Our Twitch.tv data set is from January 2015." [P8]
- "We built a Web crawler to automatically gather information from Twitch.tv." [P12]
- "Network traffic often shows time of day dependencies, with “awake” hours having more network traffic for user-based applications" [P17]
- "A better understanding of emerging live streaming characteristics can help in capacity planning, management of streaming networks, the design of new live streaming systems" [P23]
**Paragraph openers**
- "In order to adequately plan for online infrastructures and network management to support live streaming, it is important to understand" [P3]
- "Our work complements these previous studies and fills gaps in the knowledge of live streaming content in several ways:" [P4]
- "In order to better understand the characteristics of live streaming systems, we analyze Twitch.tv, currently the most popular live streaming service." [P5]
- "The rest of the paper is organized as follows: Section II introduces work most related to this paper;" [P7]
- "While much of the emphasis is on live streaming, Twitch.tv also includes videos on demand (VoDs) that let users stream former live events." [P19]
- "Unlike in VoD systems where a server can take the time to transcode an uploaded video into multiple possible streaming resolutions," [P21]
- "As for resolution, the video experienced by the user and the network traffic is impacted by the encoded frame rate." [P22]
- "Networks supporting live streaming must be able to provide the needed video bitrates" [P22]
**Transitions**
- "As in our work, they analyze the number of live streams with time of day and day of week correlations." [P9], [P10]
- "However, they do not analyze individual live stream characteristics." [P9]
- "However, unlike traditional video encoding, about 40% of live streams have an encoding rate of 60 f/s," [P22]
- "Such analysis moves beyond the number of broadcasters, viewers and popularity trends that have been previously analyzed" [P5]
- "To do this, we crawl Twitch.tv, the most popular system for live streaming game play," [P23]
**Introducing figures/tables**
- "Figure 1 depicts the number of Twitch.tv live streams over 24-hours for a representative weekday and weekend." [P17]
- "The x-axis is the time of day in hours in the U.S. Eastern Standard time zone, and the y-axis is the number of streams." [P17]
- "The blue “star” trendline is the weekday and the red “plus” trendline is the weekend." [P17]
- "Figure 2 depicts the cumulative distribution of the VoD lengths in seconds, shown in its complement (a CCDF) with logscale axes" [P19]
- "Figure 3 depicts a histogram of the live stream resolutions." [P21]
- "The x-axis is the frame rate in frames per second (f/s) and the y-axis is the cumulative distribution." [P22]
- "Figure 5 depicts a cumulative distribution of the live stream bitrates." [P22]
**Reporting results and numbers**
- "There is a noticeable change in number of streams over the course of the day, with the minimum around 6 a.m." [P17]
- "and a maximum of 2x to 3x the minimum around 4 p.m." [P17]
- "The weekend has more streams than does the weekday at all hours, from about 10% more at midnight to about 50% more at 6 a.m." [P17]
- "The number of streams we observe about one year later is approximately double." [P18]
- "The median VoD length is 497 seconds (about 8 minutes), slightly higher than, but not dissimilar to, video lengths on YouTube [3]." [P19]
- "The longest VoD is almost 50 days long." [P19]
- "By far, the two most dominant live stream resolutions are 1280 × 720 pixels and 1920 × 1080 pixels," [P21]
- "The mean bitrates for live streams at 1920×1080 is 2928 kb/s, about 2.5 times the mean live stream bitrate at 1280 × 720" [P21] (sic: "bitrates ... is")
- "About half of encoded frame rates are at the “full-motion” rates of 25 (5%) f/s or 30 (42%) f/s." [P22]
- "The median bitrate is about 3000 kb/s with a fairly even distribution of bitrates from about 500 kb/s to a maximum of about 5000 kb/s." [P22]
- "with 6 a.m. on the weekday having the fewest streams (about 6300) and 4 p.m. on the weekend having the most (about 20,000)." [P24]
- "Every month on Twitch.tv about 1.5 million game players broadcast 11 million videos to 100 million viewers [8]." [P5]
**Statistical reporting** (no inferential statistics; this is all there is)
- "The definitive test for a long-tailed distribution is that the steepness of the slope in the graph does not increase in the extreme tail." [P20]
- "By visual inspection, the duration distribution in Figure 2 appears to be long-tailed." [P20]
- "has a pronounced correlation with the time of day and the day of the week based on U.S. time zones," [P6]
**Describing the game/system**
- "Twitch.tv caters to the niche of live streaming video games as they are being played." [P2]
- "Twitch.tv live streams are streamed at the resolution captured by the broadcaster." [P21]
- "Twitch.tv uses a RESTful API, providing information about the resources hosted." [P12]
**Describing procedure/participants/hardware**
- "Our crawler is based on Scrapy,2 an open source Web crawler built in Python, which we modified to obtain information from the Twitch.tv API." [P12]
- "a stream analyzer3 that takes in the channel name of an active stream as input and provides video resolution, frame rate and bitrate as output." [P14]
- "The crawler ran every hour from January 1st to January 23rd, 2015." [P15]
- "During this time, the analyzer was used on the ten most popular streams (based on number of viewers) twice a day," [P15]
**Citing prior work**
- "Mehdi et al. [4] analyze data from September 2011 to January 2012." [P9] ("Mehdi" is the given name of first author M. Kaytoue: a slip, not a pattern)
- "Pires and Simon [5], [6] analyze Twitch.tv and YouTube data from January to April 2014." [P10]
- "The only video characteristic they analyze is bitrate." [P10]
- "They do not analyze any of the same Twitch.tv data as we do, but do show the duration of live stream media" [P11]
- "but there have been relatively fewer studies for live streaming systems [4]–[7]." [P3]
- "Previous studies [11] have suggested long-tailed distribution of transfer times may contribute to the self-similarity of Internet traffic." [P20]
- "At the end of 2011, Twitch.tv had about 800 live streams, with similar time of day and day of week correlations [4]." [P18]
- "In early 2014, the median bitrate for Twitch.tv was 2 Mb/s for 1080p, and only slightly less for 720p [5], [6]." [P22]
- "Analysis of the additional data can be found in our full report [10]." [P16]
**Hedging/limiting**
- "The length of Twitch.tv videos on demand appear to be heavy-tailed, which may contribute to the self-similarity of Internet traffic," [P6]
- "likely because many PCs run games at frame rates of 60 f/s or higher." [P22]
- "and, to the best of our knowledge, is the first such analysis for live streaming." [P5]
- "Our results are compared to previous work, where applicable." [P5]
**Limitations** - none stated. The nearest is the unexplained sample "for a representative weekday and weekend" [P17] and the deferral to "our full report [10]" [P16].
**Future work**
- "Future work may include additional longitudinal analysis of Twitch.tv as the system continues to evolve." [P25]
- "Work may also include in-depth analysis of stream behavior in response to congestion or other system bottlenecks." [P25]
- "Other live streaming systems, such as from YouTube [1], can also be studied." [P25]
**Conclusion closers**
- "This work seeks to complement previous live streaming characterization by confirming select previous results and filling the gap in live streaming knowledge with video characteristics." [P23]
- "These correlations confirm previous research, but the recency of our data shows growth in number of streams." [P24]
- "a result shown previously for Web traffic but a novel finding for live streaming." [P24]
- "Typical high definition 720p and 1080p resolutions make up almost 95% of all Twitch.tv live streams." [P24]
**Abstract sentences**
- "Technology advances have brought a growth in live streaming, where users can broadcast real-time videos of the games they are playing to interested viewers." [P1]
- "While characteristics of traditional video on demand sites are relatively well understood, live streaming has received comparatively less attention." [P1]
- "A better understanding of such systems is needed to plan for future systems and architectures." [P1]
- "This paper uses a crawler and stream analyzer to characterize Twitch.tv, the most popular live streaming system for games." [P1]
- "Analysis of the data confirms live stream volume from previous research, while providing novel frame rate and bitrate analysis." [P1]

## 4. Figures and tables
Source note: no crop PNGs exist for this paper and the PDF could not be rendered, so encodings come from the PDF's vector text (axis labels, ticks, key) and the prose. All 5 figures are gnuplot-style data plots (space-padded ticks, lowercase key), placed in a single column (inferred from text flow) in Section IV. No tables.
- Fig. 1 | IV [P17] | line plot with point markers, 2 series | x "Time of Day (hour)" ticks 0-20 step 5; y "Number of Streams" 0-20000 step 5000; key "weekend"/"weekday"; text: blue "star" = weekday, red "plus" = weekend | "Fig. 1. Streams. Number of streams over time of day (in hours). All times are U.S. Eastern Standard Time." 1-word title, fragment, then a full sentence; all end in periods | "Figure 1 depicts the number of Twitch.tv live streams over 24-hours for a representative weekday and weekend." | same page, right after the paragraph with the first reference
- Fig. 2 | IV [P19], again in [P20] | CCDF on log-log axes, 1 series | x "Length (seconds)" 1-100000 by decades; y "Complementary Cumulative Distribution" 0.00001-1 by decades | "Fig. 2. Lengths. Complementary cumulative distribution (CCDF) of video lengths in seconds." the fragment spells out the abbreviation | "Figure 2 depicts the cumulative distribution of the VoD lengths in seconds, shown in its complement (a CCDF) with logscale axes" | after the first reference, end of p2; [P20] refers back ("in Figure 2 appears")
- Fig. 3 | IV [P21] | histogram: bars over 11 categorical resolutions | x "Resolution" with labels "768x432" ... "2048x1152" (letter x), ordered by size; y "Fraction" 0-0.6 (the text calls it "the percentage") | "Fig. 3. Screen Resolutions. Histogram of live stream screen resolutions in pixels, ordered from lowest resolution to highest resolution." Title-Case title + fragment with an ordering note | "Figure 3 depicts a histogram of the live stream resolutions." | directly after [P21], p3
- Fig. 4 | IV [P22a] | CDF, 1 series | x "Frame rate (f/s)" 0-60 step 10; y "Cumulative Distribution" 0-1 step 0.1 | "Fig. 4. Frame rates. Cumulative distribution of frame rates, in frames per second." sentence-case title; units after a comma | "Figure 4 depicts a cumulative distribution of the live stream frame rates." | after the first reference, p3
- Fig. 5 | IV [P22b] | CDF, 1 series | x "Bitrate (Kb/s)" 0-5000 step 500 (axis says "Kb/s", text says "kb/s"); y "Cumulative Distribution" 0-1 | "Fig. 5. Bitrates. Cumulative distribution of streaming bitrates, in kilobits per second." | "Figure 5 depicts a cumulative distribution of the live stream bitrates." | after the first reference, just before Section V

## 5. Numbers, units and statistics conventions
- Frame rate: always "f/s" (9 uses, never "fps"), with a space ("60 f/s", "30 f/s"). Defined only at the Fig. 4 axis sentence, "frames per second (f/s)", although it is already used in [P6].
- Bitrate: lowercase "kb/s" in prose ("2928 kb/s", "1216 kb/s", "about 3000 kb/s"); "2 Mb/s" for a prior-work value; axis label "Bitrate (Kb/s)". Defined as "kilobits per second (kb/s)".
- Resolution: "1280 × 720 pixels", "1920 × 1080 pixels" (spaced multiplication sign; once "1920×1080" without spaces); also named "720p and 1080p", "HD resolutions", "high definition"; figure ticks "1280x720".
- Durations: units spelled out, with conversions in parentheses: "497 seconds (about 8 minutes)", "almost 50 days long", "(median 45 minutes)", "(longest 20 hours)", "(median of 100 minutes)".
- Clock and dates: "6 a.m.", "4 p.m.", "11 p.m.", "midnight", "over 24-hours", "January 1st to January 23rd, 2015", "September 2011 to January 2012", "early 2014", "At the end of 2011", "As of 2011".
- Digits vs words: digits for every measurement, even small ones ("8 minutes"); words for the sampling count and ordinals ("the ten most popular streams", "twice a day", "ranks fourth", "one year later"); millions in words ("1.5 million", "11 million", "100 million"); 4-digit numbers have no comma ("6500", "6300", "2928", "5000"), 5-digit numbers do ("about 20,000"); axis ticks "20000", "100000".
- Percent: "%" right after the number ("1.8%", "about 40%", "almost 95%"); a value's share goes in parentheses after the value: "25 (5%) f/s or 30 (42%) f/s".
- Ratios: "a maximum of 2x to 3x the minimum", "about 2.5 times", "approximately double", "from about 10% more at midnight to about 50% more at 6 a.m.".
- Approximators: "about" x21 (including "About half"), "around" x4, "almost" x2, "approximately" x1 in about 2,000 words. Exact values only for the median VoD (497 seconds) and the mean bitrates (2928, 1216 kb/s).
- Means/medians: the statistic is the sentence subject: "The median VoD length is 497 seconds", "The median bitrate is about 3000 kb/s", "The mean bitrates for live streams at 1920×1080 is 2928 kb/s". No SD, CI, error bars or N.
- Tests and effect sizes: none. Correlation is claimed without a coefficient ("has a pronounced correlation with the time of day" [P6]; "correlates with time of day and day of week" [P24]). The heavy tail rests on a visual criterion. Magnitudes are given as multiples and percentage differences.
- Significance wording: "significant" never appears. Strength words are used instead: "noticeable change", "pronounced correlation", "By far, the two most dominant", "much higher than", "slightly higher than, but not dissimilar to", "only slightly less", "fairly even distribution".
- Citations: IEEE numeric brackets before the period; ranges with an en dash, "[4]–[7]"; pairs "[5], [6]". Tool and system URLs go in footnotes (superscripts 1-3), not in references; web references read "Online at {URL}, accessed 06/10/15."

## 6. Notable absences (things this paper never does)
- No research questions or hypotheses; no list labeled "contributions" (it uses "in several ways:" with "1) 2) 3)").
- No inferential statistics: no p-values, tests, CIs, SDs, error bars, distribution fits or correlation coefficients.
- No sample sizes: the numbers of crawls, VoDs and analyzer samples are never given.
- No tables, equations, screenshots or crawler architecture diagram.
- No subsections; no separate Discussion, Limitations, Threats to Validity or Acknowledgments section.
- No limitation sentences (top-10 sampling bias, 23 days vs "one month", only 2 times of day, unnamed "representative" days).
- No numbers in the abstract; no Index Terms/keywords line.
- Figures are never cited in parentheses ("(Figure 1)") and never as "Fig." in prose; they are always the sentence subject.
- No em dashes in prose, no first-person singular, no rhetorical questions, no "significant".
- No data or code release statement, no description of how the third-party analyzer computes its values, and no validation of the crawler.
- No colon in the title (pattern: "{Method}-based Analysis of the {Aspect} of {System}").

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Write each results figure as one paragraph in this order: a sentence on why the metric matters (e.g., "Both the video experienced by the user as well as the network traffic is impacted by ..."); "Figure N depicts a/the {CDF|histogram|number} of the {var}."; "The x-axis is the {x} in {unit} and the y-axis is the {y}."; 1-3 approximate numbers; then a dated, cited prior-work number where one exists. Never open the paragraph with "Figure N".
2. In prose, refer to figures as "Figure N", spelled out, as the sentence subject, with the verb "depicts". Write captions as "Fig. N. {1-2 word title}. {noun-phrase fragment with units}." with a period after each part; extra scope goes in a second full sentence ("All times are U.S. Eastern Standard Time."). Place each figure right after its first reference.
3. Use descriptive statistics only (median, mean, maximum, percent; CDF, CCDF, histogram). Back a distribution-shape claim with a stated criterion plus "By visual inspection, ... appears to be ...". Never report p-values, CIs or SDs.
4. Put "about" in front of almost every number (about 20 times in 2,000 words), with "around", "almost" and "approximately double" as alternates. Write ratios as "2x to 3x" or "about 2.5 times", and differences as "about 10% more ... to about 50% more".
5. Units: "f/s" (never fps), "kb/s"/"Mb/s", "1280 × 720 pixels" plus "720p", "6 a.m."/"4 p.m.". Spell durations out, with conversions in parentheses ("497 seconds (about 8 minutes)"). Define a unit in its axis sentence by spelling it out with the abbreviation in parentheses ("frames per second (f/s)").
6. Abstract: 5 sentences, no numbers, in this order: growth context; "While {old} are relatively well understood, {new} has received comparatively less attention."; "A better understanding of such systems is needed to plan for future systems and architectures."; "This paper uses {tools} to characterize {system}, the most popular ..."; "Analysis of the data confirms ... while providing novel ... analysis."
7. Introduction in this order:
   - context;
   - "In order to adequately plan for ..., it is important to understand ...";
   - "thorough studies ... [2] ... [3], but ... relatively fewer studies for ... [4]–[7]";
   - "Our work complements these previous studies and fills gaps ... in several ways:" followed by inline "1) 2) 3)" items, each with a justification sentence;
   - popularity statistics with citations;
   - "We deploy ...";
   - an "Analysis of the results shows ..." preview;
   - a one-sentence, semicolon-separated roadmap naming Sections II-V.
8. Open Related Work by restating your own data period and metrics with "Our ..." sentences. Then write one 2-4 sentence present-tense paragraph per prior study, in this form: "{Surname(s)} [N] analyze {system} data from {Month Year} to {Month Year}. As in our work, they analyze ... However, they do not analyze ..." (or "The only {X} they analyze is {Y}.").
9. Set each main result against dated prior measurements as a timeline: "At the end of 2011 ... [4]. By early 2014 ... [5], [6]. The number ... we observe about one year later is approximately double." Tag each finding as "confirming results from previous studies" or as "novel analysis" / "a novel finding for live streaming".
10. Tense: methods in past tense ("We built", "The crawler gathered", "The crawler ran", "the analyzer was used"); figures, results and related work in present tense ("Figure 1 depicts", "The median ... is", "Mehdi et al. [4] analyze"); this paper's own approach in present tense ("We deploy", "we crawl").
11. Name tools with a footnoted URL (Scrapy,2 stream analyzer3). Describe them by input and output ("takes in the channel name ... as input and provides ... as output"). Push data that is collected but not analyzed to "our full report [N]".
12. Conclusion in 3 paragraphs:
    - "A better understanding of {topic} can help in {four uses}." + "This work seeks to complement ..." + "To do this, we ...";
    - "Analysis of the results shows ...", restating the findings in results order with counts in parentheses ("(about 6300)");
    - exactly 3 future-work sentences: "Future work may include ...", "Work may also include ...", "Other {systems}, such as from {X} [N], can also be studied."
    Use Roman-numbered all-caps headings (I. INTRODUCTION, II. RELATED WORK, III. METHODOLOGY, IV. RESULTS, V. CONCLUSION) with no subsections.
