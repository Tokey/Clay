# Anatomy: Three-year Trends in YouTube Video Content and Encoding (C-Conf-2021_youtube-crawler-21)
## 1. Study type and thinking process
- Study type: measurement study (with a system/implementation component: the crawler; dataset release).
- Research questions / goals (inferred, no numbered RQs): characterize YouTube videos over time (media type, duration, bit rate, resolution, codec, encoding format, popularity); provide longitudinal "ground truth" for traffic detection and CDN/caching design. Stated goal: "We expect to observe and record the evolution of YouTube video technologies" [P4].
- Motivation chain:
  - Context: video dominates Internet traffic; YouTube is "perhaps the most successful" platform [P2].
  - Problem: end-to-end encryption (HTTP3/QUIC) makes ISP traffic detection harder [P3].
  - Gap: detection algorithms need video flow data, and few studies characterize YouTube videos over time; earlier crawls (2007) are out of date [P1, P3, P8].
  - "This paper": a "video crawler" project, a custom crawler taking daily snapshots of popular channels [P4, P1].
  - Approach: youtube-dl metadata ("-j") from channel pages, daily, Dec 2017 to Oct 2020; elasticsearch/kibana analysis [P12, P16, P23].
  - Findings: videos longer (median 296 s in 2018 to 440 s in 2020), more clips per video (about 20), 60 f/s mostly Gaming/Sports, H.264 plus WebM/vp9, heavy-tailed views, max 226 Mb/s [P44, captions, P33].
  - Implications: traffic shaping, CDN deployment, caching strategies, rate-based detection may confuse audio with low-bitrate video [P1, P5, captions].
- Design decisions with justification (decision | reason | quote):
  - Crawl popular channels rather than all videos | volume too large | "it is not feasible to monitor the statistics of all videos from the edge" [P11].
  - Sample from popular channel pages | 37 million channels impractical | "making it impractical to monitor all of them" [P13].
  - Clear cookies, no Google login | keep content neutral | "so as to keep the crawler content neutral" [P14].
  - Only gather new metadata daily | rate limiters | "we only gather new meta-data each day, about 100-300 new videos daily" [P15].
  - Reboot host daily | IP blacklisting | "we reboot our host daily to get a new dynamic IP address and avoid a blacklist" [P17].
  - Collect once on discovery | primary goal is encoding/content | "we only collect data once upon discovery" [P18].
  - Re-crawl top 100 from 2020 | social/popularity trends | "to provide a more complete picture on social characteristics" [P19].
  - Skip private/paid videos | user privacy | "with respect to YouTube user privacy" [P20].
  - Treat dynamic fields as static | simplification | "we consider the dynamic information to be static since the last crawl" [P24].
- If a user study: not applicable (no participants, no questionnaires, no counterbalancing, no exclusions).
- Analysis actually performed: descriptive only. Category distributions (bar chart), normalized histograms by upload year, CDFs of duration, size, data rate, frame rate; medians, means, percentiles, 95% CI error bars on yearly means (Fig 10); one table of encoding rates per resolution (Table 2); case study of top-5 videos' daily views. No inferential tests. Order: dataset summary, category, length, clips per video, resolution, frame rate, codecs, social statistics.
- Scoping/hedging: sample limitation stated up front: "While our dataset is not large compared to the entire YouTube repository... it likely represents accessed videos" [P23]. Causes offered tentatively ("perhaps because games have become more popular" [P25]; "likely elevated" in Fig 3 text). Implications use "could" and "may". Validation by matching Wikipedia top 10 [P18].

## 2. Section-by-section move map
(Extraction note: Section 2 Related Work has no heading in the text; its paragraphs P7-P10 follow the roadmap. Section 4.2 and 4.4 are fragmentary in extraction.)
### Abstract - purpose: whole study in one paragraph
[P1] gap + method + dataset + findings + utility in 5 sentences | template: Despite {dominance}, there have been few studies focusing on {topic}. Given {volume}, we created {tool} which {action}. Analysis shows {finding}. Our analysis and the dataset we make public should be beneficial for {use}.
### 1 Introduction - purpose: motivate, state contribution, roadmap
[P2] Context with statistics: traffic share and YouTube scale, citations | template: {Topic} has grown tremendously over {period}, with {x} projected to {stat} ({Cite}).
[P3] Problem: encryption hinders ISPs; existing detectors need flow data; conditional benefit of longitudinal data | template: If designers of {X} had {data}, they could develop {Y} that are resilient to {Z}.
[P4] Project origin: "With this in mind, we established..." and three expectations | template: With this in mind, we established {project} that {does}. We expect to {a}, {b}, and {c}.
[P5] Contribution statement: "this paper presents an in-depth measurement study" with scale numbers and two headline findings | template: To provide a better understanding of {X}, this paper presents {study type} on {data} for {period}, with {n} ... Analysis shows {finding}, {affirming/indicating} {implication}.
[P6] Roadmap, one sentence, semicolon-joined | template: The rest of the paper is organized as follows: Section 2 presents {a}; Section 3 depicts {b}; Section 4 analyzes {c}; and Section 5 summarizes {d}.
### 2 (Related work, heading missing in extraction) - purpose: position vs social-focused and earlier crawls
[P7] Field gap: most work on social aspects, cited in clusters | template: While {X} dominates {Y}, most {Z} work has focused on {W} ({cites}), such as {a} and {b}.
[P8] Closest prior work, named with date, then what has changed | template: {Author} et al. ({Cite}) crawled {n}, but since their {year} work, {change1}, {change2}, and {change3}.
[P9] Second prior work, present tense, then limitation with "Although... they only" | template: {Author} et al. analyze {X} by examining {Y}. Although they notice {Z}, they only collect {limit}.
[P10] Own contribution statement | template: Our work provides {x} - e.g., {a} and {b} - while also providing {y}, showing {z}.
### 3 Methodology - purpose: describe crawler
[P11] Sampling rationale | template: Given {volume}, it is not feasible to {X}. Instead, we built {Y} that {does}.
[P12] Architecture walkthrough keyed to Figure 1, component names capitalized | template: Our crawler architecture is depicted in Figure 1. The {A} imports {B}. {C} are fed into {D} which {does}.
[P13] Channel list rationale and Table 1 pointer | template: For {X}, as of {year} there are {n}, making it impractical to {Y}. However, {Z} (see Table 1). We use {these} as a sample of {W}.
[P14] Neutrality procedure | template: Before taking each daily sample, we clear {x} and do not {y} to avoid {z}.
[P15] Rate-limit consequence, forward reference | template: Since {constraint} (see Section 3.1), we only {action}.
[P16] Key tool with option | template: A key element of our {system} uses {tool} with the "{opt}" option to {goal}.
### 3.1 Thwarting Anti-Crawling - purpose: report a development problem and fix
[P17] Narrative of problem, failed fix, working fix | template: When developing in {time}, we noticed {problem}. To avoid this, we tried {a}, but {failure}. Thus, we {fix}.
### 3.2 Re-crawling Popular Videos - purpose: extension of design
[P18] Primary goal then add-on with dated start, plus validation | template: Since our primary research goal is {X}, we only {Y}. However, as of {date}, we also {Z}. As a validation of {A}, we find {B}.
[P19] Observation then design change | template: We have observed that {X} ({n}, on average). So, since {date}, we also {Y}.
[P20] Privacy statement | template: Finally, with respect to {X}, our crawler does not collect {Y}.
### 4 Results - purpose: dataset overview
[P23] Data collection summary, start date, instance, gaps, totals, representativeness hedge | template: Starting from {setup} on {date}, we obtained {data}, except for {gaps}. By {date}, this comprises {n} unique videos, including {m}.
[P24] Static vs dynamic statistics definitions | template: Some of the {X} are static, fixed when {...} (e.g., {a}), while other {X} are dynamic and may change (e.g., {b}).
### 4.1 Video Category - purpose: category distribution and comparison to 2007
[P25] Background on categories, figure introduced with axes described, comparison to 2007, speculation | template: Figure N(a) shows {what} on the y-axis, with the x-axis showing {a} (bottom) and {b} (top). Comparing our results with {earlier}, {change}.
[P26] Reading the figure: skew with top three | template: From the figure, the distribution of {X} is highly skewed: the most populous {Y}, "{A}", has about {p}%, ...
[P27] Gaming trend vs 2007, live-streaming finding | template: The "{X}" category has moved from the {k}th largest ({p}%) in {year} to the {j}th largest ({q}%) in our data set. Moreover, about {r}% of ...
### 4.2 Video Length - purpose: duration distributions (text largely lost; Fig 4 captions: yearly CDF, by category)
[P28] Fragment: limit of 900 seconds for regular uploads, authorized users up to 12 hours | template: {Platform} allows {users} to upload videos up to {limit}.
### 4.3 Multiple Clips per Video - purpose: clips per video
[P29] Streaming approaches, then figure reading | template: As Figure N shows, {system} generates {n} or more clips on average, each of different quality for the same {content}.
[P30-31] Footnote definition "We call one encoding of a video a 'clip'." and HLS note | template: We call {X} a "{term}".
### 4.4 Resolution - purpose: resolutions and data rates
[P32] Terminology definitions, intuitive claim | template: The '{p}' designation stands for '{x}', and the '{s}' for '{y}'. Intuitively, {A} have higher {B} than {C}.
[P33-35] Extreme observed value with example, then implication | template: The highest data rate observed is {n} for {item}. Note, this data rate is a challenge for {networks}.
### 4.5 Frame Rate - purpose: frame-rate distribution
[P36] Link to data rate, figure, two categories with examples | template: {X} also impact {Y}. Figure N shows {distribution}. High frame rates are usually used for {a}, whereas low frame rates are usually for {b}.
[P37] Figure reading with percentages by category | template: From Figure N, about {fraction} of videos have {X}. On the other end, only {p}% ...
### 4.6 Video Codecs - purpose: codec distribution
[P38] Rationale, figure, majority statement, pairing observation | template: To support {X}, {system} generates {Y}. Figure N shows {distribution}. {p}% of videos have ...
[P39] Taxonomy of H.264 profiles with roman numerals | template: Note, the {X} used by {Y} can be grouped into three categories: i) {a}, ii) {b}, and iii) {c}.
### 4.7 Social Statistics - purpose: views and popularity
[P40] Scope shift and first figure | template: In addition to {X}, we also measure {Y} for some videos based on {Z}. Figure N shows {finding}.
[P41] Top-100 daily crawl and validation vs Wikipedia | template: From {date}, we crawl {X} to get {Y}. Figure N compares {Z}.
[P42] Named case study with numbers | template: In {month}, "{A}" was the most viewed video with more than {n} views... However, as Figure N shows, ...
[P43] External-event interpretation (COVID) | template: The peak in "{A}" between {d1} and {d2} corresponds to {event}.
### 5 Conclusions - purpose: summary plus future work, one paragraph
[P44] Restate contribution, highlights with numbers, ranking of categories, future work in one sentence | template: This paper presents {study}. As a highlight, based on analysis of {data}, {finding}. Future work includes {a}, {b}, and {c}.

## 3. Signature phrasing (verbatim)
section openers
- "Video use on the Internet has grown tremendously over the past decade" [P2]
- "Given the sheer volume of YouTube traffic" [P11]
- "Our crawler architecture is depicted in Figure 1." [P12]
- "When developing in late 2017, we noticed YouTube imposed rate limiting to deter crawling." [P17]
- "YouTube video streaming supports two different approaches" [P29]
paragraph openers
- "With this in mind, we established a \"video crawler\" project" [P4]
- "To provide a better understanding of Internet video over time, this paper presents an in-depth measurement study" [P5]
- "Video frame rates also impact video data rates." [P36]
- "In addition to YouTube video statistics, we also measure social statistics" [P40]
- "Some of the video statistics gathered are static, fixed when the video is uploaded" [P24]
transitions
- "Instead, we built a YouTube crawler that samples Internet videos" [P11]
- "However, most popular videos (see Table 1) are listed on the YouTube web page." [P13]
- "Thus, we reboot our host daily to get a new dynamic IP address" [P17]
- "So, since August 1st, 2020, we also re-crawl the top 100 videos" [P19]
- "Moreover, about 54% of the live streaming sessions are gamers" [P27]
- "However, as Figure 14 shows, \"Baby Shark Dance\" has around 6 million daily views" [P42]
introducing figures/tables
- "Figure 2(a) shows the distribution of all categories discovered by our crawler on the y-axis" [P25]
- "From the figure, the distribution of video categories is highly skewed" [P26]
- "As Figure 5 shows, YouTube generates 20 or more clips on average" [P29]
- "From Figure 8, about a quarter of videos have a maximum frame rate of less than 25 f/s." [P37]
- "Figure 14 compares the five most viewed videos' daily view count." [P41]
- "Figure 11 shows the distribution of video codecs." [P38]
reporting results and numbers
- "the most populous category, \"News & Politics\", has about 27% of all videos" [P26]
- "The highest data rate observed is 226 Mb/s for an 8K 360 clip" [P33]
- "this comprises 160,156 unique videos, including 5472 live videos" [P23]
- "nearly 74% of \"Gaming\" videos support 60 f/s format compared to 38% for \"Sports\"" [P37]
statistical reporting
- "The error bars in both graphs are 95% confidence intervals round the means." [caption text, Fig 10]
- "the average encoding rate has increased from 841 kb/s in 2018 to 991 kb/s in 2020" [Fig 10 text]
- "only 0.2% of \"News & Politics\" videos (75 out of 43,733) have more than 10 million views" [Fig 13 text]
- "The median duration of uploaded videos in 2018 is 296 seconds, and increased to 440 seconds in 2020." [Fig 4 text]
describing the game/system
- "The Grabber imports the Channel List and uses that to select the YouTube Pages." [P12]
- "A key element of our video crawler uses youtube-dl with the \"-j\" option" [P16]
- "we clear all cookies and do not login to a Google account" [P14]
describing procedure/participants/hardware
- "Starting from an Amazon Web Service (AWS) Elastic Cloud (EC2) instance from US-East on December 11, 2017" [P23]
- "we obtained a daily snapshot using our YouTube crawler" [P23]
citing prior work
- "Cheng et al. (Cheng et al., 2008) crawled 3 millions distinct videos, but since their 2007 work" [P8]
- "Krishnappa et al. (Krishnappa et al., 2013) analyze the trade-offs of using DASH" [P9]
- "most YouTube measurement work has focused on social aspects" [P7]
hedging/limiting
- "it likely represents accessed videos" [P23]
- "perhaps because games have become more popular over the past five years" [P25]
- "Intuitively, 3D videos have higher data rates than 2D videos with the same resolution." [P32]
- "may be inaccurate if they rely on only measured data rates" [Fig 9 text]
limitations
- "While our dataset is not large compared to the entire YouTube repository" [P23]
- "except for a handful of times our dynamic IP address was blacklisted" [P23]
future work
- "Future work includes crawling throughout 2021, CDN server deployment strategy design, and developing new traffic classification methods." [P44]
conclusion closers
- "This paper presents a detailed investigation of the characteristics of YouTube videos" [P44]
- "As a highlight, based on analysis of over 160 thousand videos" [P44]
abstract sentences
- "Despite the dominance of YouTube streaming traffic, there have been few studies focusing on characterizing YouTube videos over time." [P1]
- "we created a custom crawler which took snapshots of popular YouTube channels and ran the crawler daily for the past 3 years" [P1]
- "Our analysis and the resulting dataset we make public should be beneficial for traffic shaping or CDN deployment strategies." [P1]

## 4. Figures and tables
- Fig 1 | 3 | architecture diagram | boxes: Grabber, Page Parser, youtube-dl, elasticsearch, kibana | "YouTube Crawler General Architecture", noun phrase, no period | "Our crawler architecture is depicted in Figure 1." | before first reference is not shown; text refers right after first paragraph opening.
- Table 1 | 3 | list of channel URLs (Main Page, Music, Sports, Game, News, Spotlight, VR 360, Trends, Movie Trailers) | URL table | not captured | "most popular videos (see Table 1)" | referenced parenthetically, before the table.
- Fig 2 | 4.1 | horizontal bar chart, (a) all categories, x top percent and bottom count | "Distribution of Video Categories", no period | "Figure 2(a) shows the distribution of all categories discovered by our crawler on the y-axis" | after first reference.
- Fig 3 | 4.1 | normalized histogram of non-live categories by upload year | "Normalized Histogram of Video Categories" | caption-zone text: "Figure 3 shows a histogram of the normalized, non-live video categories by upload year." | placed with its own descriptive paragraph.
- Fig 4 | 4.2 | (a) CDF duration by year, (b) by category | "Video Durations", no period | "Figure 4 shows distributions of the video durations, broken down by year." | 
- Fig 5 | 4.3 | distribution of clips per video | "Distribution of Number of Clips per Video" | "As Figure 5 shows, YouTube generates 20 or more clips on average" | after.
- Fig 6 | 4.2/4.3 | CDF of total file size per video (and best clip) | "Total Stream File Size per Video" | "Figure 6 shows the cumulative distribution of the total file sizes" | after.
- Fig 7 | 4.4 | (a) 2D, (b) 360 data rates by resolution | "Video Data Rate" | "Figure 7(a) compares data rates for different resolutions for regular (2D) video clips." | after.
- Table 2 | 4.4 | statistics of encoding rates per resolution | "Popular YouTube Video Stream Encoding Rates" | "Table 2 provides statistics for data rates for different resolution clips." | after Fig 7.
- Fig 8 | 4.5 | distribution of max frame rate | "Max Frame Rate" | "Figure 8 shows a distribution of the best quality clips for each video" | after.
- Fig 9 | 4.5 | CDF of encoding rates by frame rate | "Encoding Rates for Video with Different Frame Rates" | "Figure 9 compares the cumulative distributions of video encoding rates" | after.
- Fig 10 | 4.5 | trend lines with 95% CI error bars, two panels | "Encoding Rate and Frame Rate" | "Figure 10 compares the trend in the average encoding bitrates and average frame rates" | after.
- Fig 11 | 4.6 | codec distribution | "Video Codecs Used in 2D Videos" | "Figure 11 shows the distribution of video codecs." | after.
- Fig 12 | 4.7 | views by category | "# of Views of \"Music\" and \"News & Politics\" Video" | "Figure 12 shows our crawler detects many popular music videos" | after.
- Fig 13 | 4.7 | cumulative views by category | "Distribution of Cumulative Number of Views" | "Figure 13 compares cumulative views for different video categories." | after.
- Fig 14 | 4.7 | daily view lines, top 5 | "Daily View Trend of Top 5 Videos (2020)" | "Figure 14 compares the five most viewed videos' daily view count." | after.
- Style: every caption is a title-case noun phrase of 2-9 words, no final period. Figures carry the narrative paragraph, with the sentence "Figure N shows/compares ..." as the paragraph's reading sentence.

## 5. Numbers, units and statistics conventions
- Units spaced with slash forms: "226 Mb/s", "841 kb/s", "30 f/s", "420 Mbytes", "350 Gbytes/minute"; resolutions "4320p", "1080p"; durations in seconds ("440 seconds") and mixed ("11,600 seconds (3 hours, 12 minutes)").
- Counts: comma separators ("160,156", "43,733") but inconsistent ("5472", "6.6 billion views", "95.2K", "160 thousand videos"). Percentages with % sign, "about 27%", "nearly 74%", "0.2%".
- Means/medians given in running prose: "median total file size is 420 Mbytes, the average is 3.6 Gbytes and 5% of videos are more than 19 Gbytes." No SDs reported. Parenthetical counts: "(75 out of 43,733)". Order: years with ranges "2018-2020" and "2018-2020" with en dash in abstract.
- CIs only for yearly means: "95% confidence intervals round the means".
- No tests, p values, effect sizes. Significance wording absent; direction words only: "increased", "dropped", "remained relatively constant".
- Dates written out ("December 11, 2017", "October 31st 2020", "Jan 6").
- Percentiles as "25% of videos were longer than 931 seconds".

## 6. Notable absences
- No participants, no ethics review (privacy handled by exclusion of private/paid videos), no questionnaire.
- No inferential statistics, p values, effect sizes, Bonferroni.
- No Discussion section and no Limitations section; limits appear inline in Results and Methodology.
- No numbered research questions and no contribution bullet list.
- No "we" in results; results use "our crawler", "our data set", "the figure".
- No Oxford-comma consistency; no abbreviations table; no appendix.
- No explicit future-work "could" phrasing; plain "Future work includes".
- No tables of numeric results beyond Table 2; most numbers live in prose.
- No title page affiliations visible and no acknowledgments in the extracted text.

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with "Despite {dominance}, there have been few studies focusing on {X}", then "we created" the tool, then "Analysis ... shows", then "should be beneficial for".
2. Put a one-sentence semicolon-joined roadmap ("Section 2 presents ...; Section 3 depicts ...; Section 4 analyzes ...; and Section 5 summarizes ...").
3. State the contribution as "this paper presents an in-depth measurement study on {X} ... for {N} years" with scale numbers (160,000 videos, 3.2 million clips).
4. Write related work in present tense with "{Author} et al. ({Cite})" form and a "Although they ... they only ..." limitation sentence.
5. Introduce each figure with "Figure N shows/compares {what}" at the start or as the second sentence of the paragraph, then read it with "From the figure," or "From Figure N,".
6. Give percentages in prose with hedges "about", "nearly", "over"; give mean and median pairs in one sentence; no SDs.
7. Use spaced slash units (Mb/s, kb/s, f/s) and Mbytes/Gbytes.
8. Use short subsection headings (2-4 words, title case) per measured attribute: Video Category, Video Length, Resolution, Frame Rate.
9. Write captions as title-case noun phrases of 2-9 words, no final period.
10. Explain design decisions with "Since ... we only ...", "Given ... it is not feasible ...", "Instead, we built ...".
11. Hedge causes with "perhaps because", "likely", "Intuitively", and draw practical implications with "could be used for", "may fail to".
12. End with one conclusion paragraph: "This paper presents ... As a highlight, ... Future work includes {a}, {b}, and {c}."
