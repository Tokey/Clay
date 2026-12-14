# Voice: How's My Network? - Predicting Performance from within a Web Browser Sandbox (C-Conf-2012_hmn-web)
claypool_lab | 2012 | Proceedings of the 37th IEEE Conference on Local Computer Networks (LCN)
Counts are rough, by eye, over roughly 4,000 words. [P#] tags follow the deep-read text.

## A. Section by section

### Abstract
- Moves in order: problem (home-user measurement needs installed software) [P1]; approach (browser-only scripting techniques) [P1]; scope (online news, social networks, online shopping) [P1]; contribution (one list of design, implementation and evaluation) [P1].
- Sentence shapes: five sentences, about 20-25 words. Openings: a topic noun ("Measuring Internet performance"), a connective ("Unfortunately, Internet measurements"), an infinitive ("To overcome this impediment,"). Past for "we designed", present for claims. Actors: "we", "Our techniques", "this paper". No parentheses, no numbers.
- Templates: "To overcome this {impediment}, we designed and implemented {techniques} to predict {metric} from within {setting}." / "The contributions of this work include the design, implementation and evaluation of {approaches}."
- Quotes: "Unfortunately, Internet measurements typically require users to install special software" [P1]; "The contributions of this work include the design, implementation and evaluation of new approaches" [P1]

### Introduction
- Moves in order: motivation for end-users and researchers [P2]; gap, a present-tense survey of existing tools with verdicts on impediments [P3]; solution, HMN runs in the browser and gives incentives [P4]; domain justification with cited figures [P5]; results preview with numbers [P6, P7]; roadmap, one sentence per section [P8].
- Sentence shapes: about 45 sentences, about 25 words, with long lists. Openings: "As Internet use has grown,", "Unfortunately,", "Thus, through the HMN Web site,", "Moreover, the number of people", "The rest of this paper is organized as follows:". Cited tools take present tense. Parentheses carry examples and numbers ("(about 10x faster)").
- Templates: "{Tool} [n] {provide} {benefit}, but {require} {cost}." / "{Topic} is our initial focus since {reason}." / "Section II describes {X}. Section III describes {Y}."
- Quotes: "Dimes [7] and DipZoom [3] provide good network data, but require users to install software" [P3]; "Online news is our initial focus since reading news online via a Web browser is an increasingly important Internet activity." [P5]; "About 40% of predictions based on parallel downloads from the dominant domain have no noticeable error as far as users are concerned" [P7]

### Related work
- Absent as a section. Related work sits in the intro tool survey [P3] and as a threshold source in methods [P33]. Cited work is present tense: "Tools such Speedtest [1] have low impediments to use" [P3]. One past-perfect passive: "While such characterization and analysis has been done in the past" [P10].

### Methodology or system (Approach, Characterization, Prediction Methods)
- Moves in order: problem framing with a quantitative hook [P9]; approach as a design goal, "Our approach is to provide an estimate of Web page download time quickly" [P9]; three-step outline as bullets, each "Label: We ..." in present tense [P10-P12]; site selection with abbreviations in parentheses [P13-P17]; data collection with a named tool [P18]; exclusion rule [P19]; characterization as ratios and ranges [P20]; browser mechanisms read from a screenshot [P21-P23]; method definitions with inline notation [P24-P27].
- Sentence shapes: gerund openings for problems ("Ascertaining the download time of a single main page"), "Our approach" for claims, "For characterization," for scope. Present for what the authors do ("We characterize news Web sites"); past passive for procedures ("were selected"). Sentences run 25-35 words. Parentheses hold abbreviations and versions ("Chrome (v12)").
- Templates: "For {scope}, the {number} most {visited} {sites} in {place} were selected:" / "{Method} is {definition}; we choose {n} {items} based on {data source}." / "There is an associated {cost} in using each method to predict performance, defined here as {unit}."
- Quotes: "For characterization, the four most visited news sites in the U.S. [13] were selected:" [P13]; "There is an associated "cost" in using each method to predict performance, defined here as the number of downloads." [P27]; "In our experiments, these pages are considered downloaded when the container and all objects were downloaded the first time." [P19]

### Experiment setup
- Moves in order: hardware and software in one long sentence [P28]; network emulation with the link in units [P28-P29]; site list with names, abbreviations and appositives [P29]; timing protocol with repeats [P29].
- Sentence shapes: 30-45 words, past passive ("was setup", "were run", "was measured"). Inanimate subjects act ("The PC sent network traffic"). Few first-person references. Digits for units, words for small counts ("five times").
- Templates: "{Device} with {spec}, running {OS} and {browsers}, was used as {role}." / "For each {factor}, each {unit} was measured {n} times based on {reason}."
- Quotes: "The PC sent network traffic by way of a Linux PC acting as a router" [P28]; "For each browser type, each Web site was measured five times based on levels of variance observed, with the browser cache cleared between runs." [P29]

### Results
- Moves in order: pointer to figure or table with what it plots [P30, P32, P33]; numeric summary with approximate values [P30]; short cause sentence [P30]; cross-browser comparison with a percentage [P30]; mapping to a scale [P33]; user-facing interpretation [P33]; evaluative takeaway closing the paragraph [P35, P36].
- Sentence shapes: present for findings ("Figure 7 shows", "The graphs indicate", "PD provides"); past only for procedure. Openings: "The time", "These", "Overall,", "In most other cases". Few "we"; the subject is the figure, method or data. Passive is light ("is shown in Table IV"). Soft hedges ("largely due to", "somewhat less", "generally satisfactory").
- Templates: "{Figure} shows {what} for {each unit}. The {axis} indicates {X} while the {other axis} indicates {Y}." / "{Metric} varies by {factor}, with the largest difference between {A} in {X} to {B}." / "These {differences} are largely due to {cause}."
- Quotes: "Overall, the home and sports pages have similar page load times across browsers." [P30]; "These time differences are largely due to the differences in the number and sizes of objects." [P30]; "This suggests accurate predictions can eliminate downloading the container" [P32]; "In most other cases, the error is only 1 star and the only 2 star error is for HPT." [P35]

### Shopping and social sites (other)
- Moves in order: purpose as a brief generality check [P37]; site selection with cited popularity sources [P37]; per-domain characterization with maxima and minima [P38, P39]; comparison summarized in a passive sentence [P37].
- Sentence shapes: abbreviated site lists, then comparative sentences. Openings: "While GT has...", "Although SB has...". Passive for the analysis.
- Templates: "{Site} has the highest {metric} at {value} and only {n} {units}." / "Although {site} has the highest number of {objects}, it has the smallest {container}."
- Quotes: "to briefly investigate the efficacy of the prediction methods to other domains" [P37]; "GT has the highest percentage of dominant domain objects at 93% and only 4 domains" [P38]

### Discussion
- Absent as a section. Interpretation is embedded in results ("These time differences are largely due to...") and in the summary [P43].

### Limitations
- Absent as a section. The one limitation-style sentence sits in future work: "The work assumes the dominant factor in determining Web browser performance is the object download times" [P44].

### Conclusion and future work
- Moves in order: restated need [P40]; restated approach under a one-line heading fragment [P41, P42]; findings with comparatives [P43]; future work list covering sites, object types, repeated measurements, a model limit and new metrics [P44].
- Sentence shapes: "Future work includes..." followed by "However, future work could...". Findings use "find that" and comparatives ("being over twice as effective").
- Templates: "Future work includes extensions to other {sites} such as {examples}." / "However, future work could {adjust} {method} for {systems} in which {bottleneck} {is the issue}."
- Quotes: "Future work includes extensions to other Web sites such as online banking and blogs." [P44]; "However, future work could adjust the prediction methodology for systems in which end-host processing and page rendering are the bottleneck." [P44]

## B. Results reporting

- Bringing in a figure, step by step: (1) cite and state what it plots, "Figure 8 shows the error in stars for each news Web site." [P34]; (2) explain the axes, "The horizontal axis indicates the site while the vertical axis indicates the error, in stars." [P34]; (3) define the sign, "Errors less than zero indicate the prediction time was greater than the measured time." [P34]; (4) give the reading, "In most other cases, the error is only 1 star..." [P35]; (5) quantify, "PD provides 'accurate' predictions just over 40% of the time" [P36].
- Second example: "Figure 9 shows the cumulative distribution functions (CDFs) of prediction errors for all news sites and browsers." [P36]
- Formats, each shown once: approximate percent "about 40%" [P7]; ratio in words "a proportion of 2 to 1" [P20]; range with unit "0.5 to 2 seconds" [P32]; multiplier "(about 10x faster)" [P6]; fraction in words "one-tenth the size" [P20]; star counts "nearly 3 stars in error" [P36]; comparative percent "differing by up to 60% across browsers" [P30]. Variability is shown only as "error bars" [P30 caption text]. No mean (SD) pairs, tests, intervals or effect sizes.
- Tense, person, hedging: results are present ("shows", "indicate", "provides", "suggests"); "we" is rare. Before a number, a frame ("the largest difference"); after it, an interpretation ("a user-centric error"). Hedges cluster on numbers: "about", "just over", "just under", "nearly".
- Number load: numbers live in prose and figures; Table I holds characterization, Table IV the star scale, Figures 3-11 the timings and error distributions. A typical results sentence carries one or two numbers. Most number-dense prose: "At the right of the distribution, for about 3% of the predictions, PD has nearly 3 stars in error, compared to only 0.5% for SD." [P36] (three numbers, 25 words).

## C. Characteristic words

1. about: "about 40% of predictions" [P7]
2. somewhat: "The download times vary somewhat less" [P30]
3. largely: "These time differences are largely due to" [P30]
4. Moreover: "Moreover, the number of people who read online news is likely to grow" [P5]
5. Thus: "Thus, through the HMN Web site, users select Internet activities" [P4]
6. However: "However, future work could adjust the prediction methodology" [P44]
7. Unfortunately: "Unfortunately, most current measurement tools and platforms have high impediments" [P3]
8. Overall: "Overall, the home and sports pages have similar page load times" [P30]
9. suggests: "This suggests accurate predictions can eliminate downloading the container" [P32]
10. generally: "provides generally better predictions" [P43]
11. as far as users are concerned: "no noticeable error as far as users are concerned" [P7]
12. as follows: "is organized as follows:" [P8]
13. prohibitive: "is prohibitive for most users" [P9]
14. in less than: "often in less than 10 seconds" [P9]
15. to the best of our knowledge: "to the best of our knowledge there are no relevant, recent characterizations" [P10]
16. may: "may affect the page load time" [P17]
17. a reasonable assumption: "a reasonable assumption for many end-devices" [P44]
18. in order to: "In order to reflect performance relevant to users" [P33]
19. such as: "such as online banking and blogs" [P44]
20. For example: "For example, in Korea, more than half the population reads news online" [P5]

## D. Against the reference profiles

- Related work tense | matches advisor | "Dimes [7] and DipZoom [3] provide good network data" (present throughout cited work)
- Present-tense share | matches advisor | present in abstract, intro and results ("Figure 7 shows")
- Past-tense share | matches neither | past only in procedure sentences; about 0.10-0.15 by eye
- "we" per 1k | matches neither | about 15 in roughly 4,000 words, about 4 per 1k, above both
- "our" per 1k | matches advisor | about 15 ("Our approach is to provide an estimate"), about 4 per 1k
- Own earlier work | matches student | "previously developed Javascript techniques [18]" (passive, third person)
- Hedges per 1k | matches student | about 10 per 1k (about, may, generally, suggests, somewhat, largely)
- Subordinator-initial sentences | matches student | about 2-3%, e.g. "While the measured time differences may be of interest" [P33]
- Transition-initial sentences | matches advisor | about 5%, e.g. "Moreover," [P5], "However," [P44]
- "since" per 1k | matches neither | about 0.5 per 1k ("since reading news online" [P5])
- "while" per 1k | matches advisor | about 1.5 per 1k ("While such characterization" [P10])
- Citation rate per 1k | matches neither | about 7-8 per 1k, above both profiles
- Oxford comma share | matches student | most lists take it ("online news, social networks, and online shopping" [P1]); about 80%; "news, social networks and shopping" [P7] is an exception
- Spaced units per 1k | matches advisor | about 3-4 per 1k ("within 10 seconds" [P33]; "215.8 Kbytes" [P38])
- "ms" / "milliseconds" per 1k | matches neither | no "ms"; one spelled-out "100 milliseconds" [P28-P29]
- Decimals per 1k | matches neither | about 1 per 1k ("215.8", "2.93 GHz", "0.5%")
- Person noun | matches advisor | "users" throughout ("require users to install special software" [P1])
- Descriptives | matches neither | no M (SD) pairs; "averaged across five measurements" [P29] and "error bars"
- Effect sizes | matches advisor | none reported; no tests at all
- Caption style | matches advisor | short noun phrases, no final period: "Fig. 2. Experiment setup" (a few long sentence captions exist)
- Definition before use | matches student | inline in the method paragraph: "Tc is the time to download the container" [P27]
- Conclusion future work | matches student | "However, future work could adjust the prediction methodology" [P44] (partial; "Future work includes" also used)
- Roadmap | matches neither | one sentence per section, no semicolons: "Section II describes ..." [P8]
- Method sentence about the design | matches student | "we designed and implemented several scripting techniques" [P1]
- Nominalizations per 1k | matches advisor | rough, about 50 per 1k ("characterization", "prediction", "performance")
- One-sentence paragraphs | matches neither | about 10% by eye, labels included

## E. If a writer with the student's habits imitated this paper

1. Past-tense results. The student habit narrates results in the past ("PD was worse"). This paper states findings in the present: "The graphs indicate that PD provides" [P36].
2. Past-tense related work. The student habit writes "Dimes and DipZoom provided good data". This paper uses "provide" and "require" for cited tools [P3].
3. Spaced "ms" units. The student habit writes "25 ms" often. This paper has no "ms" and uses whole units ("seconds", "Kbytes").
4. "Participants" or "players". The student habit is "players". This paper says "users" every time [P1].
5. Full statistics. The student habit gives "(M = 21.6, SD = 5.5)" and dz values. This paper gives percentages, star counts and ranges, such as "nearly 3 stars in error" [P36].
6. Stripped hedges. The student habit writes exact figures. This paper keeps "about", "somewhat", "largely" and "generally" around nearly every number [P30, P43].
7. One-line roadmap. The student habit is one semicolon-joined sentence. This paper writes one "Section" sentence per section [P8].
8. Future work as a one-liner. The student habit is a single "Future work could..." sentence. This paper lists directions, then adds a qualified "However, future work could..." and a named assumption [P44].

## F. Register and word choice

- Academic vocabulary (plainer word in brackets):
  1. impediment [barrier]: "a major impediment to use" [P1]
  2. prohibitive [too costly]: "is prohibitive for most users" [P9]
  3. concentrating on [focusing on]: "this paper concentrating on the performance of online news" [P1]
  4. ascertaining [finding]: "Ascertaining the download time of a single main page" [P9]
  5. efficacy [effectiveness]: "the efficacy of the prediction methods" [P37]
  6. vetting [checking]: "After vetting our prediction methods with online news" [P37]
  7. characterize [describe]: "We characterize news Web sites" [P6]
  8. depicted [shown]: "a set of experiments, depicted in Figure 2" [P28]
  9. previously developed [earlier]: "previously developed Javascript techniques" [P26]
  10. discover [find]: "may discover if there are systematic errors" [P44]
  11. deployed [used]: "the generality of the methods deployed" [P6]
  12. realized [implemented]: "The prediction methods are realized using our Javascript techniques" [P6]
  13. proportion [ratio]: "This proportion of 2 to 1 holds" [P20]
  14. subsequent [later]: "for all subsequent graphs" [P34]
  15. meaningful [useful]: "meaningful performance data on the applications users care about" [P4]
- Nominal style (verbatim):
  1. "the design, implementation and evaluation of new approaches" [P1]
  2. "a major impediment to use" [P1]
  3. "such characterization and analysis" [P10]
  4. "the difference between the download time and the prediction time" [P34]
  5. "a user-centric prediction error" [P34]
  6. "the cumulative distribution functions (CDFs) of prediction errors" [P36]
  7. "the effectiveness of our methods to predict Web browser performance" [P28]
  8. "the importance of understanding network performance for end-users" [P2]
- Plain spots:
  1. "Overall, the home and sports pages have similar page load times across browsers." [P30]
  2. "Comparing PD to SD, in all cases PD does as well as SD" [P35]
  3. "Visually, Firefox tends to have the highest differences in predicted versus actual times and Chrome the lowest." [Figure 4 caption text]
- Verbs:
  (a) What authors or study do: designed, implemented, characterize, construct, explore, choose, measure, test, investigate, select ("were selected").
  (b) What data show: show, indicate, suggest, find, vary, depend, provide, differ, be shown.
  Typical quotes: "we designed and implemented several scripting techniques" [P1]; "We characterize news Web sites based on object sizes and domains" [P10]; "The graphs indicate that PD provides" [P36]; "This suggests accurate predictions can eliminate downloading the container" [P32]
- One-sentence fingerprint:
  1. "Unfortunately, most current measurement tools and platforms have high impediments to use for the typical home user [9]." [P3]
  2. "Downloading many such pages to provide an overall measure of performance is prohibitive for most users." [P9]
  3. "The predictions allow users to assess performance much more quickly (about 10x faster)" [P6]
  4. "The graphs indicate that PD provides 'accurate' predictions just over 40% of the time, while SD is somewhat worse at just under 30%." [P36]
  5. "Thus, through the HMN Web site, users select Internet activities in which they have interest" [P4]
