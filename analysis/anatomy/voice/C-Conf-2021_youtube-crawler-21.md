# Voice: Three-year Trends in YouTube Video Content and Encoding (C-Conf-2021_youtube-crawler-21)
claypool_lab | 2021 | SIGMAP (18th International Conference on Signal Processing and Multimedia Applications)
## A. Section by section
### Abstract
- Moves in order: gap: few studies exist; method: custom daily crawler; scope: 2018-2020, 160k videos and attributes; findings: increased rates, resolutions, durations; use: dataset public, helps traffic shaping/CDN.
- Sentence shapes: "Despite the dominance of", "Given the sheer volume", "This provides YouTube video", "Analysis of the data shows", "Our analysis and the resulting". Past tense for the crawl, present for findings; "we" once; one 5-sentence paragraph; 3 numbers.
- Templates:
  - Despite {dominance}, there have been few studies focusing on {topic}.
  - Given {volume}, we created {tool} which {action}.
  - Analysis of the data shows {X} have increased {a}, {b} and {c}.
  - Our analysis and the dataset we make public should be beneficial for {use}.
- Quotes: "Despite the dominance of YouTube streaming traffic, there have been few studies" [P1]; "ran the crawler daily for the past 3 years" [P1].
### Introduction
- Moves in order: context with traffic statistics; problem (encryption); conditional benefit of longitudinal data; project origin and expectations; contribution plus headline findings; roadmap.
- Sentence shapes: "Video use on the", "Among the myriad video applications,", "The increased deployment of", "While various detection mechanisms", "With this in mind, we", "To provide a better understanding". Present perfect then present; mix of passive and "we"; sentences 25-45 words with parenthetical citations and numbers; e.g. lists.
- Templates:
  - {X} has grown tremendously over {period}, with {Y} projected to {stat} ({Cite}).
  - While {various approaches} have been proposed ({cites}), most require {limit}.
  - If designers of {X} had {data}, they could develop {Y} resilient to {Z}.
  - This paper presents an in-depth measurement study on {X} for {period}.
- Quotes: "Understanding the video characteristics of YouTube can help network traffic management, engineering and optimization." [P2]; "The rest of the paper is organized as follows" [P6].
### Related work (unheaded Section 2)
- Moves in order: field-level gap (social focus); closest prior work and what changed since; second prior work and its limitation; own contribution.
- Sentence shapes: "While YouTube dominates Internet", "Cheng et al. (Cheng et al., 2008) crawled", "Krishnappa et al. (Krishnappa", "Although they notice that", "Our work provides recent". Present tense for most cited work, past for "crawled"; cited authors act; cites in double-parenthesis form.
- Templates:
  - While {X}, most {Y} work has focused on {Z}, such as {a} and {b}.
  - {Author} et al. crawled {n}, but since their {year} work, {changes}.
  - Although they notice {X}, they only {limit}.
  - Our work provides {x} while also providing {y}.
- Quotes: "most YouTube measurement work has focused on social aspects" [P7]; "they only collect data on a small portion of YouTube videos" [P9].
### Methodology (3, 3.1, 3.2)
- Moves in order: sampling rationale; architecture; channel list; neutrality; rate limits; key tool; anti-crawl narrative; re-crawl design; validation; privacy.
- Sentence shapes: "Given the sheer volume", "Instead, we built", "Before taking each daily", "Since YouTube deploys rate", "When developing in late", "Thus, we reboot". Present tense for the architecture, past for the story of trying; "we" frequent; subordinate openers common (Given, Since, Before, When); dates spelled out.
- Templates:
  - Given {volume}, it is not feasible to {X}. Instead, we built {Y}.
  - Since {constraint}, we only {action}.
  - When developing in {time}, we noticed {problem}. Thus, we {fix}.
  - As a validation of {X}, we find {Y} matches {Z}.
- Quotes: "we tried adding a random delay after every request, but our host was still blacklisted within a few days" [P17]; "we only collect data once upon discovery" [P18].
### Results (4 - 4.7)
- Moves in order: dataset summary and static/dynamic definition; per attribute: definition, figure sentence, reading with percentages, comparison to earlier work, implication; social statistics case study.
- Sentence shapes: "Figure 2(a) shows the", "From the figure, the", "As Figure 5 shows,", "From Figure 8, about", "However, as Figure 14", "Note, this data rate". Present tense; passive/impersonal ("is classified", "are considered"); figure or data is the subject; 1-4 numbers per sentence; parentheses for examples and counts.
- Templates:
  - Figure N shows {distribution}, with the x-axis showing {a} and the y-axis {b}.
  - From the figure, {X} is highly skewed: the most {Y}, "{A}", has about {p}%.
  - {X} has moved from {k}th ({p}%) in {year} to {j}th ({q}%) in our data set.
  - Note, {value} is a challenge for {networks}.
- Quotes: "From Figure 8, about a quarter of videos have a maximum frame rate of less than 25 f/s." [P37]; "The peak in \"Baby Shark Dance\" ... corresponds to the start of the COVID lockdown" [P43].
### Discussion
- absent; implications are placed inside figure-reading text ("could be used for passive video detection algorithms").
### Limitations
- absent as a section; inline: "While our dataset is not large compared to the entire YouTube repository" [P23].
### Conclusion and future work
- Moves in order: restate contribution; highlights with numbers; category ranking; one-sentence future work.
- Sentence shapes: "This paper presents a", "As a highlight, based on", "News & Politics and", "Future work includes crawling". Present tense; "this paper" acts; one paragraph, 4 sentences.
- Templates:
  - This paper presents a detailed investigation of {X}.
  - As a highlight, based on {data}, {finding}.
  - Future work includes {a}, {b}, and {c}.
- Quotes: "Future work includes crawling throughout 2021, CDN server deployment strategy design, and developing new traffic classification methods." [P44]
## B. Results reporting
- Figure intake: (1) name figure and what it plots, (2) axes or panel encoding, (3) point to the shape ("highly skewed", "heavy tailed"), (4) list top values, (5) compare to earlier year, (6) state implication. Examples: "Figure 2(a) shows the distribution of all categories discovered by our crawler on the y-axis" [P25]; "Figure 14 compares the five most viewed videos' daily view count." [P41]
- Formats, one each: percent "about 27% of all videos" [P26]; rate "226 Mb/s" [P33]; frame rate "30 f/s (standard) and 60 f/s (high motion)" [P36]; count "160,156 unique videos" [P23]; ratio "(75 out of 43,733)"; median/mean pair "median total file size is 420 Mbytes, the average is 3.6 Gbytes"; CI "95% confidence intervals round the means"; rank "7th largest category (7.4%)" [P27]; duration "296 seconds ... 440 seconds".
- Tense, person: present tense for what the figure shows, past for dated events ("Despacito was the most viewed"); the figure or "our crawler" is subject, rarely "we"; hedges "about", "nearly", "likely", "perhaps"; before a number comes "From the figure"; after it comes a comparison with 2007/2008 or an implication.
- Number load: values live in prose, with one table and many CDFs; typical results sentence carries 2-4 numbers. Densest: "only 0.2% of \"News & Politics\" videos (75 out of 43,733) have more than 10 million views, compared to 23.8% \"Music\" videos" (Fig 13 text).
## C. Characteristic words
1. "Note," ("Note, the H.264 codecs used by YouTube can be grouped") [P39]
2. "However," ("However, most popular videos") [P13]
3. "Instead," [P11]
4. "Thus," [P17]
5. "So," ("So, since August 1st, 2020") [P19]
6. "Moreover," [P27]
7. "Given" / "Given the sheer volume" [P11]
8. "Since" ("Since YouTube deploys rate limiters") [P15]
9. "From the figure" [P26]
10. "As Figure 5 shows" [P29]
11. "about" / "nearly" ("nearly 74%") [P37]
12. "likely" ("it likely represents accessed videos") [P23]
13. "perhaps" [P25]
14. "Intuitively," [P32]
15. "e.g.," in parentheses ("(e.g., game streams)") [P36]
16. "whereas" [P36]
17. "Similarly," [P38]
18. "usually" ("usually used for videos") [P36]
19. "in an in-depth" / "in-depth" ("in-depth measurement study") [P5]
20. "sheer volume" / "myriad" ("Among the myriad video applications") [P2]
## D. Against the reference profiles
- Headline N | matches advisor | "over 160,000 distinct videos", numerals not spelled out [P5]
- Person noun | matches advisor | "users" ("user can choose", "YouTube user privacy") [P25, P20]
- Related work tense | matches advisor | "analyze the trade-offs", "they only collect" [P9]
- Own earlier work | matches advisor | "since their 2007 work" for others; own work in present ("Our work provides") [P10]
- Roadmap | matches advisor | one semicolon-joined sentence [P6]
- Caption style | matches advisor | "Video Durations", "Max Frame Rate", no final period
- Conclusion future work | matches advisor (loosely) | "Future work includes ..." (no "Our future work is to")
- Descriptives | matches neither | prose "average is 3.6 Gbytes", no M/SD; CIs on error bars
- Effect sizes | matches advisor | none
- Subordinator-initial sentences | matches advisor | "Given", "Since", "Before", "When", "While", roughly 8-10 of 70 sentences
- Transition-initial sentences | matches advisor | "However," "Thus," "Moreover," "Instead," roughly 8 of 70
- "since" per 1k | matches advisor | at least 4 uses of "since" in about 2500 words
- Definition before use | matches advisor | definition sentence before figure ("The 'p' designation stands for 'progressive scan'") [P32]
- Method sentence about design | matches advisor | "we built a YouTube crawler that samples" [P11]
- Spaced units | matches advisor | "226 Mb/s", "30 f/s" spaced
- "we" per 1k | matches advisor (rough) | about 25 "we/our" in 2500 words
## E. If a writer with the student's habits imitated this paper
1. They would write "players/participants"; this paper writes "users" and "videos".
2. They would add dz and Bonferroni; this paper reports only descriptives and percentages.
3. They would open with a short sentence; this paper opens with subordinators ("Given the sheer volume of...").
4. They would use past tense for related work ("found"); this paper uses "analyze", "crawl" ("Krishnappa et al. analyze").
5. They would spell "Thirty-one participants"; this paper writes "160,156 unique videos".
6. They would put definitions inside the figure paragraph; this paper puts a definition sentence ahead ("The 'p' designation stands for...").
7. They would use fragment captions with periods; this paper uses title-case noun phrases without a period.
8. They would write "Future work could ..."; this paper writes "Future work includes {a}, {b}, and {c}."
## F. Register and word choice
- Academic vocabulary (formal where plainer exists):
  - "myriad" ("Among the myriad video applications")
  - "tremendously" ("has grown tremendously")
  - "resilient to" ("algorithms that are resilient to")
  - "dissuade" ("rate limiters to dissuade robotic crawling")
  - "thwarting" (heading "Thwarting Anti-Crawling")
  - "ascertain" ("primary research goal is to ascertain")
  - "affirming" ("affirming the need for more recent data")
  - "depicts" ("Section 3 depicts our measurement architecture")
  - "surpassed" ("surpassed Despacito")
  - "corresponds to" ("corresponds to the start of the COVID lockdown")
  - "populous" ("the most populous category")
  - "myriad", "elevated" ("likely elevated the popularity")
  - "deter" ("rate limiting to deter crawling")
  - "heavy tailed" (Fig 6 text)
  - "considerable" ("requiring considerable storage space")
- Nominal style: "the increased deployment of end-to-end encryption" [P3]; "network traffic management, engineering and optimization" [P2]; "CDN server deployment strategy design" [P44]; "the evolution of YouTube video technologies" [P4]; "detection mechanisms for encrypted traffic" [P3]; "the temporal relevance of News & Politics" [P40]; "Internet network capacities" [P8]; "traffic classification methods" [P44].
- Plain spots: "Instead, we built a YouTube crawler" [P11]; "we reboot our host daily" [P17]; "Intuitively, 3D videos have higher data rates" [P32].
- Verbs. Authors do: crawl, build, gather, collect, retrieve, select, observe, compare, present, provide. Data show: shows, compares, has moved, increased, supports, comes (dropped), remained, matches, corresponds. Typical quotes: "we obtained a daily snapshot using our YouTube crawler" [P23]; "Figure 8 shows a distribution of the best quality clips" [P36]; "YouTube generates video clips with the same resolution" [P38]; "we find our top 10 list exactly matches" [P18].
- Fingerprint sentences:
  - "Given the sheer volume of YouTube traffic" [P11]
  - "With this in mind, we established a \"video crawler\" project" [P4]
  - "From the figure, the distribution of video categories is highly skewed" [P26]
  - "Thus, we reboot our host daily to get a new dynamic IP address and avoid a blacklist." [P17]
  - "Future work includes crawling throughout 2021, CDN server deployment strategy design, and developing new traffic classification methods." [P44]
