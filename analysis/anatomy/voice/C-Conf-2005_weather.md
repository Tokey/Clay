# Voice: Weather Forecasting - Predicting Performance for Streaming Video over Wireless LANs (C-Conf-2005_weather)
claypool_lab | 2005 | NOSSDAV 2005 (15th ACM International Workshop on Network and Operating Systems Support for Digital Audio and Video)

Counts below are rough hand counts from one close read: about 120 sentences, about 50 paragraphs (several are PDF fragments), about 2,300 body words.

## A. Section by section

### Abstract
- Moves in order:
  - Context: growth of wireless LANs raises the expectation of high-bitrate streaming (P1).
  - Gap: "it remains unclear how wireless channel characteristics impact the quality of streaming video" (P1).
  - Method: "This paper presents results from experiments that stream commercial video over a wireless campus network" (P1).
  - Idea: forecasts ("weather forecasts") built from wireless measurements, then scored (P1).
  - Contribution: "Furthermore, a quantified measurement of accuracy is presented to evaluate the effectiveness of individual weather forecasts" (P1).
  - Result: which predictors work, stated flatly with RSSI named and acronym glossed (P1).
  - Implication: one sentence on use for adaptation (P1).
- Sentence shapes: 8 sentences, about 20 words each. Openers: "The growth of wireless", "However, it remains unclear", "This paper presents results", "By analyzing the streaming video", "Furthermore, a quantified measurement", "The paper evaluates six distinct", "The results show that", "The weather forecast philosophy can". Present tense throughout. Actor is "this paper" or "the results". No "we". Acronyms glossed in parentheses once.
- Templates:
  - "This paper presents results from experiments that {do X} over {setting}."
  - "The results show that {predictor A} and {predictor B} are the most accurate indicators of {outcome}."
  - "Furthermore, a quantified measurement of {quality} is presented to evaluate {object}."
- Quotes:
  - [P1] "The growth of wireless LANs has brought the expectation for high-bitrate streaming video to wireless PCs."
  - [P1] "The results show that the wireless Received Signal Strength Indicator (RSSI)" (cut before the predictor list ends)

### Introduction (includes Section 1 and the roadmap)
- Moves in order:
  - Gap by contrast: "there has been little effort to use the relationships between wireless link measurements" (P2).
  - Analogy: "Thus, predicting the performance of high-demand applications is analogous to weather forecasting" (P2).
  - Expert contrast: meteorologists have "well-known predictors", practitioners do not (P2).
  - Prior work by the group: "Our earlier work has shown that streaming products" (P3), then the limit of current techniques (P3).
  - Goal: "A primary goal of this investigation is to correlate wireless link layer behavior" (P4).
  - Method summary: tools combined, then "this study evaluates the effectiveness of several wireless network condition predictors" (P4).
  - Roadmap: one sentence, sections semicolon-joined (P5).
- Sentence shapes: 14 sentences over 5 paragraphs. Openers: "Although much is already known", "Thus, predicting", "However, while meteorologists", "Our earlier work has shown", "A primary goal of this", "Seeking the relationships", "The remainder of the paper". Long (25-30 words) with a subordinate clause and a contrast pair. Self-reference is "this investigation" or "this study", plus one "Our earlier work".
- Templates:
  - "Although much is already known about {area}, there has been little effort to {goal}."
  - "{Problem} is analogous to {familiar domain}."
  - "A primary goal of this investigation is to {verb} {X} with {Y}."
  - "Our earlier work has shown that {prior finding}."
- Quotes:
  - [P2] "there has been little effort to use the relationships between wireless link measurements"
  - [P3] "However, current techniques do not adapt to wireless characteristics such as frame loss rate"
  - [P4] "A primary goal of this investigation is to correlate wireless link layer behavior and network layer performance with streaming video application layer performance."

### Related work
- Absent as a section. Prior work appears as one-line citations in the introduction and results.
- Moves in order (where prior work appears): competing practice ("streaming products ... use network probes", P3); a tool citation ("Application layer measurement tools [6]", P4); a protocol background cite ("As previous work has shown both UDP and TCP are both used for streaming [4]", P21); a finding cite ("Aguayo et al.[1] suggest that signal strength alone is not an accurate indicator", P33).
- Sentence shapes: present or present perfect for cited work ("suggest", "has shown"). Cite follows the author or the claim directly, with no space before the bracket ("et al.[1]").
- Templates:
  - "{Author} et al.[n] suggest that {finding} is not an accurate indicator of {outcome}."
  - "As previous work has shown {fact} [n]."

### Methodology (Sections 2.1 to 2.4; the file tags these as introduction, the headings say method)
- Moves in order:
  - Tool design: "The strength of this investigation is concurrent use of measurement tools at multiple levels" (P6).
  - Each tool by layer: application (P7), a custom UDP ping with its reason (P12), link layer (P13).
  - Overhead check: baseline tools "consume only about 3% of the processor time" (P14), then an assumption that they do not affect the videos (P14).
  - Testbed: "This investigation conducts a series of experiments where video clips are streamed from a Windows Media Server" (P15).
  - Clips and encodings, with the statistical no-difference check (P16, P18).
  - Encoding rationale with a list of eleven layers (P19-P20).
  - Transport rationale (P21). Design: eight conditions, probe rate, packet sizes with their reason (P22).
  - Location choice with a weather analogy and the threshold (P23).
  - Timing and replication to cut variance (P24).
  - Forecast method (2.4): goal (P25), three steps (P26), what a good map looks like (P27), definition of E (P28-P30).
- Sentence shapes: past for what was done ("were used", "was enhanced", "were encoded", "were streamed"). Present for standing facts ("the streaming server has the opportunity to do media scaling"). Passive dominates, and the human actor is rare; "this investigation" does the acting. Small counts spelled out ("Two distinct video clips", "eight different conditions", "three laptop reception locations"). Units attached as numerals ("2.5 Mbps", "1350 bytes", "10 seconds").
- Templates:
  - "Each experiment consisted of {N} {conditions}."
  - "{Tool} was {enhanced/deployed} to collect {measure} at the {location}."
  - "The assumption is {X} do not significantly affect {Y}."
  - "We define {metric} ({symbol}) as the fraction of {range} that is likely to {outcome}."
- Quotes:
  - [P22] "Each experiment consisted of streaming videos under eight different conditions"
  - [P14] "baseline measurements indicated these tools consume only about 3% of the processor time"
  - [P23] "It was found that the selected video clips could be played back at full-motion quality at all locations where the RSSI was above"
  - [P28] "We define weather map effectiveness (E) as the fraction of the range"

### Results (Sections 3.1 and 3.2, plus the sample filter)
- Moves in order:
  - Filter: "Thus, 350 video streaming runs are included in the analysis" after ten runs are dropped for connection failures (P31).
  - Predictor list (P32), then the cite-and-test pattern: a cited claim, then the figure that tests it (P33).
  - Mechanism for the result: "Since the wireless network capacity adapts based on RSSI, the strong relationship shown with RSSI is not surprising" (P33).
  - Contrast figure: "Conversely, Figure 3, shows that upstream wireless layer retry fraction is not strongly correlated" (P33).
  - Metric choice with a justification from the frame rate standard (P34), including the three bands.
  - Alternative metric dismissed as future work (P35).
- Sentence shapes: figure as subject with a present verb ("Figure 2 presents", "Figure 4 shows"). Causal opener "Since". Contrast opener "Conversely". A stray comma inside the figure reference ("Conversely, Figure 3, shows"). Sentences are 18-25 words with one clause of reasoning.
- Templates:
  - "{Figure N} presents the relationship between {X} and {Y}."
  - "Since {mechanism}, the {observed relationship} is not surprising."
  - "{Metric} is partitioned into three distinct regions: {A} ({range}), {B} ({range}) and {C} ({range})."
  - "Analysis using alternate {metrics} is left as future work."
- Quotes:
  - [P33] "Since the wireless network capacity adapts based on RSSI, the strong relationship shown with RSSI is not surprising."
  - [P34] "video quality is partitioned into three distinct regions"
  - [P35] "Analysis using alternate video quality metrics" ... "is left as future work"

### Analysis (weather maps and their readings; the paper's main section)
- Moves in order:
  - Reading recipe: "This weather map can be used for weather forecasting as follows" (P37), then concrete RSSI-to-probability statements.
  - Inference from map overlap: "The lack of a large vertical overlap between the three areas implies RSSI is a good predictor" (P38).
  - Threshold-by-threshold reading with the one ambiguous band called out (P39).
  - Capacity map, the cutoff values, then a caveat about variance (P40).
  - Loss-rate map: "only when" conditions (P41); the mechanism from link-layer retries, with a histogram comparison (P42).
  - Excluded maps and scatter plots as a substitute (P43), then a two-way comparison of encodings and protocols (P44).
  - Configuration tally against Table 2 and the Table 3 ranking (P45-P46).
  - Cross-predictor summary and a causal "likely because" (P47).
- Sentence shapes: procedural lead-ins, then number-dense statements. "If the RSSI is ..., there is a ... chance ..." is the commonest frame. Probability is said as plain words ("chance", "likelihood") rather than as statistics. Causal gloss starts with "This is likely because". Mostly present tense.
- Templates:
  - "If the {predictor} is {value}, there is a {p}% chance for {region} weather ({range})."
  - "Only when {X} is {range} is a single forecast likely."
  - "{Predictor} is not effective for forecasting {outcome}."
  - "This is likely because {mechanism} may adapt better to {condition}."
- Quotes:
  - [P37] "If the RSSI is -60 dBm, there is a 100% chance for Sunny weather (24-30 fps)."
  - [P44] "one sees that multiple level encoded video sustains frame rates of 10+ fps even for very low throughput"
  - [P40] "Figures 7 and 8 demonstrate that even with high average link capacity"

### Discussion
- Absent as a heading. Interpretation is folded into the Analysis (P42 mechanism, P40 variance caveat) and into Conclusions (P47 causal sentence).
- Quote: [P47] "because a video with multiple levels of encoding may adapt better to the network weather" (cut from a sentence interrupted by figure labels).
- Template: "This is likely because {mechanism} may {effect} {outcome}."

### Limitations
- Absent as a section. Scope is stated in passing as a reason for omission or deferral.
- Moves in order: omitted results for space (P43, P46); deferred metric (P35); a bounding caveat about the sample space (P29: "this definition bounds the effective sample space to observed values minus a few outliers").
- Quote: [P43] "Due to space constraints, the weather maps cannot be shown"
- Template: "Due to space constraints, {omitted results} cannot be shown, but {substitute} is {result}."

### Conclusion and future work
- Moves in order:
  - Restate the study: "This study uses streaming wireless experiments to investigate the relationship" (P48).
  - Scale of the design, in numerals at sentence start: "360 videos were streamed in carefully designed experiments" (P48).
  - Main vehicle and the measure of effectiveness (P49).
  - Enumerated contributions: "First," (P50), "Second," (P50), "Third," (P50).
  - Practical implication: "These findings can improve rate adaption schemes" (P50).
  - Future work: "Future research includes" (P51), "Additional future work may include" (P51).
- Sentence shapes: enumerated contributions with a sentence opener each. "This study uses", "By considering", "First,", "Future research includes". Modal "can" or "may" for future claims. No "our".
- Templates:
  - "This study uses {design} to investigate {relationship}."
  - "First, {finding}. Second, even {weak predictors} often provide {partial value}."
  - "Future research includes {X} into {Y}."
  - "Additional future work may include {investigating X} when {condition}."
- Quotes:
  - [P50] "Second, even predictors that are not effective"
  - [P51] "Future research includes incorporating knowledge derived from the weather maps into a dynamic video system."
  - [P51] "Additional future work may include investigating performance when there is link contention"

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the predictor and the map in one sentence: "Average wireless capacity is the predictor for the weather map in Figure 6." (P40)
  2. Give the overall reading through vertical overlap: "the lack of significant vertical overlap in the map suggests average wireless capacity is also an effective predictor" (P40).
  3. Convert the map into threshold sentences with units and a probability or region word (P39, P40).
  4. Bring a second figure in to explain a cause or a spread: "Figures 7 and 8 demonstrate" (P40).
  5. Close with a caveat or a mechanism, usually with "may" (P40: "may be due to the variance of link capacity").
  - Scatter-plot example: "Comparing Figure 11(a)-11(b) to Figure 11(c)-11(d), one sees that multiple level encoded video sustains frame rates of 10+ fps" (P44).
  - Histogram example: "Comparing the wireless layer retry histogram ... one sees that the density of the samples has shifted" (P42).
  - Some results are deliberately left to the figure: "a closer look below the surface is shown with a few appropriate scatter plots" (P43).
- Every distinct format used for statistics and numbers, each quoted once:
  - Signed dBm with a space: "If the RSSI is -60 dBm" (P37).
  - Unspaced dBm, the only instance: "above −65dBm" (P23).
  - Percent range with no spaces: "25%-40%" (P42).
  - Probability as a number with a plus: "the probability of a Bad frame rate is 50+%" (P39).
  - Frame rate as "fps" with a spaced numeral: "a 15 fps video" (P34), plus "10+ fps" (P44).
  - Effectiveness as a letter: "An E of 1 indicates a perfect indicator" (P30).
  - Run counts as totals in prose: "a total of 45 experimental runs that include 360 video stream runs" (P24).
  - Software version with a decimal: "Windows Media Encoder v9.0" (P20).
- Tense, person and hedging in results: present for figures and tables ("Table 2 indicates", "Figure 4 shows"). Past for what was done ("It was found that", "ten data sets were removed"). No "we". Hedges are "is likely to" (about 5 times), "may cause", "may be due to", "suggest" and "imply". Claims about a map use "implies" or "suggests" rather than "likely". Before a number: a plain frame ("If the RSSI is", "In the sampling range from"). After a number: a gloss on what it means ("a high likelihood of Good weather", "The link capacity variance may cause upper layer congestion").
- Number load: most values sit in prose (threshold sentences). Sample counts sit in Table 2 and effectiveness in Table 3, both referenced by number, not quoted. Figures carry distributions. A typical results sentence carries 2 to 3 numbers. Most number-dense prose sentence: "In the RSSI range from -80 dBm to -36 dBm, the only region that does not provide clear predictions of Good or Bad performance is between -79 dBm and -78 dBm." [P39] (4 values).

## C. Characteristic words
1. Thus (sentence opener, logic): "Thus, predicting the performance of high-demand applications is analogous" (P2).
2. However (concessive opener): "However, current techniques do not adapt to wireless characteristics" (P3).
3. Conversely (contrast opener): "Conversely, reviewing frame rates for the different protocols shows" (P44).
4. Namely (restatement): "Namely, a weather map with large stretches of vertical overlap" (P27).
5. Furthermore (add-on): "Furthermore, a quantified measurement of accuracy is presented" (P1).
6. Finally (last step in a list): "Finally, a weather forecast map is created using the median predictor value" (P26).
7. Since (reason clause): "Since an equal number of samples per predictor bin maintains reasonable sample density" (P29).
8. Given that (condition-as-reason): "Given that the streaming videos consumed about 35% of the processor time" (P14).
9. is likely (hedge): "If the RSSI is -80 dBm, it is likely to Rain" (P37).
10. implies (claim from a map): "The lack of a large vertical overlap ... implies RSSI is a good predictor" (P38).
11. forecasts (verb for prediction): "An RSSI lower than -79 dBm forecasts Rain is likely" (P39).
12. one sees that (reading a figure): "one sees that the density of the samples has shifted" (P42).
13. a closer look below the surface (deferred detail): "a closer look below the surface is shown" (P43).
14. may be due to (causal hedge): "may be due to the variance of link capacity" (P40).
15. Due to space constraints (omission reason): "Due to space constraints, the weather maps cannot be shown" (P43).
16. is not surprising (expectation): "the strong relationship shown with RSSI is not surprising" (P33).
17. analogy (the organizing metaphor): "An analogy is going outside without a coat" (P19).
18. To most people (plain-reader hedge): "To most people, a 15 fps video flows smoothly" (P34).
19. region role names: "Good (Sunny), Edge (Cloudy) and Bad (Rainy)" (P26), then "Sunny weather" (P37).
20. this investigation (self-reference): "This investigation also considered round-trip time" (P43).

## D. Against the reference profiles
Rows with no clear evidence (sentence length beyond a rough estimate, short-sentence share, word length, and the Pearson-style items) are left out. Counts are rough.

Mean sentence length | matches neither | about 19 words over about 120 sentences (below both 21.3 and 22.8)
One-sentence paragraphs | matches neither | about 5 of 50 paragraphs (about 10%), below both 20% and 24%
Paragraph | matches neither | about 45 words and 2.4 sentences, shorter than both
"we" per 1k words | matches neither | zero uses of "we"
"our" per 1k words | matches neither | 2 uses in about 2,300 words, "Our earlier work" (P3) and "from our tools" (P33)
Past-tense verb share | matches neither | methods past ("were encoded"), results present; rough share between the two profiles
Present-tense verb share | matches advisor | results and analysis in present ("Figure 4 shows", "Table 2 indicates")
Related work tense | matches advisor | no related work section; cited work in present ("Aguayo et al.[1] suggest", "previous work has shown")
Own earlier work | matches neither | "Our earlier work has shown that streaming products" (P3), first person
Hedges per 1k | matches neither | about 6 per 1k, below both 9.6 and 12.0 ("is likely to", "may be due to", "suggest")
Subordinator-initial sentences | matches advisor | about 8 of 120 (about 7%): "Given that the streaming videos" (P14), "Since an equal number" (P29)
Transition-initial sentences | matches neither | about 15 of 120 (about 12%), above both: "Thus, predicting" (P2), "However, current" (P3), "Conversely, reviewing" (P44)
"since" per 1k | matches advisor | 2 uses, about 1 per 1k (advisor 1.04)
"while" per 1k | matches student | about 3.5 per 1k, above both: "While each video was streamed" (P22)
Citation rate per 1k | matches neither | about 11 citations, about 5 per 1k, between the two
Oxford comma share | matches neither | mixed: "counts and failures, and information" (P13) and "Edge (Cloudy) and Bad (Rainy)" (P26)
Spaced units ("25 ms") per 1k | matches student | about 10 per 1k: "1350 bytes" (P22), "2.5 Mbps" (P20), "15 fps" (P34)
"ms" per 1k / "milliseconds" per 1k | matches neither | "ms" zero, "milliseconds" once: "200 milliseconds apart" (P22)
Decimals per 1k | matches advisor | about 3 per 1k: "2.5 Mbps" (P40), "1.0 Mbps" (P20)
Headline N | matches neither | small counts spelled, large counts as numerals: "Two distinct video clips" (P16), "360 videos were streamed" (P48)
Person noun | matches advisor (weak) | "wireless users" once (P24), otherwise "client" and "network practitioners" (P2)
Effect sizes | matches advisor | none reported
Caption style | matches advisor | "Figure 2: Average Wireless Capacity versus RSSI" (title-case fragment, no final period)
Definition before use | matches advisor | separate definition sentence: "We define weather map effectiveness (E) as the fraction of the range" (P28)
Conclusion future work | matches student (loose) | "Additional future work may include investigating performance" (P51); no "Our future work is to" form
Roadmap | matches both | one sentence, sections semicolon-joined (P5)
Method sentence about the design | matches neither | "This investigation conducts a series of experiments where video clips are streamed" (P15)
Nominalizations per 1k | matches neither | rough estimate about 60 per 1k, above both
Numbers per 100 words | matches neither | rough estimate 4 to 5, above both

## E. If a writer with the student's habits imitated this paper
1. Writes "we" and "our" throughout. This paper has zero "we", acts through "this investigation" and "this study", and says "Our earlier work" once.
2. Puts results in past tense ("the frame rates were ..."). This paper keeps results in present ("Table 2 indicates", "Figure 4 shows") and reserves past tense for the methods.
3. Adds M, SD and effect sizes (dz with Bonferroni). This paper reports no descriptives and no effect sizes; it says only "no statistically significant differences" (P16) and reads maps by eye.
4. Writes "users" or "players" for people. This paper uses "client" and "network practitioners" (P2), with "wireless users" appearing once (P24).
5. Spells out every count ("Thirty-one"). This paper spells small counts and writes large ones as numerals ("360 videos", "350 video streaming runs").
6. Writes "ms" or spaced "25 ms" everywhere. This paper writes "200 milliseconds" once and never "ms", and it mixes unspaced "-65dBm" with spaced "-60 dBm".
7. Keeps transitions rare, as the student's sample does. This paper opens about 12% of sentences with "Thus", "However", "Conversely" or "Furthermore", and uses "Namely" and "Finally" as list joiners.
8. Writes captions as full sentences with a period. This paper uses title-case noun-phrase captions with no final period ("Figure 4: CDF of Frame Rate").

## F. Register and word choice
- Academic vocabulary (formal where plainer words exist):
  - "is analogous to" for "is like": "is analogous to weather forecasting" (P2).
  - "prevalent" for "common": "depends upon the prevalent network conditions" (P24).
  - "upon" for "on": "depends upon the prevalent network conditions" (P24).
  - "concurrent use" for "simultaneous use": "concurrent use of measurement tools" (P6).
  - "demonstrate" for "show": "Figures 7 and 8 demonstrate that" (P40).
  - "imply" for "suggest": "the results imply that round-trip time is not a good choice" (P43).
  - "sustains" for "keeps": "video sustains frame rates of 10+ fps" (P44).
  - "conducts" for "runs": "This investigation conducts a series of experiments" (P15).
  - "consisted of" for "had": "Each experiment consisted of streaming videos" (P22).
  - "effect" as a verb for "affect" (a usage slip): "do not significantly effect the performance" (P14).
  - "Due to space constraints" for "Because of limited space": (P43).
  - "Namely," for "That is,": "Namely, a weather map with large stretches" (P27).
  - "Furthermore," for "Also,": "Furthermore, a quantified measurement of accuracy" (P1).
  - "Conversely," for "On the other hand,": "Conversely, reviewing frame rates" (P44).
  - "a closer look below the surface" for "a deeper look": (P43).
  - "forecasts" for "predicts": "An RSSI lower than -79 dBm forecasts Rain is likely" (P39).
- Nominal style (noun-heavy nominalizations, verbatim):
  1. "the variability in the network conditions" (P24)
  2. "the effectiveness of different weather predictors" (P29)
  3. "a quantified measurement of accuracy" (P1)
  4. "the correlation between wireless transmission characteristics and the performance of streaming video" (P6)
  5. "the observation that 90% of the packets" (P22)
  6. "the importance of predicting streaming video quality" (P25)
  7. "the density of the samples" (P42)
  8. "the variation in capacity" (P40)
- Plain spots (deliberately conversational):
  1. "An analogy is going outside without a coat;" (P19)
  2. "if it gets cold, there is no easy way to warm up." (P19)
  3. "To most people, a 15 fps video flows smoothly" (P34)
- Verbs:
  - (a) What the study or authors do: presents (P1), evaluates (P4), conducts (P15), define (P28), considered (P43), collected (P13), streamed (P22), encoded (P20), created (P26), and "uses" (P48).
  - (b) What the data show: show (P1), indicates (P45), imply (P38, P43), demonstrate (P40), suggests (P40), forecasts (P39), sustains (P44), found (P23), is partitioned (P34), and correlated (P33).
  - Typical quotes (4):
    - (a) "This paper presents results from experiments that stream commercial video" (P1).
    - (a) "this study evaluates the effectiveness of several wireless network condition predictors" (P4).
    - (b) "Table 2 indicates that encoding video with multiple levels" (P45).
    - (b) "Figures 7 and 8 demonstrate that even with high average link capacity" (P40).
- One-sentence fingerprint (the five sentences most likely to identify this author):
  1. "Thus, predicting the performance of high-demand applications is analogous to weather forecasting." [P2]
  2. "An analogy is going outside without a coat; if it gets cold, there is no easy way to warm up." [P19]
  3. "Namely, a weather map with large stretches of vertical overlap of the Good, Edge and Bad regions cannot accurately predict the video quality." [P27]
  4. "The lack of a large vertical overlap between the three areas implies RSSI is a good predictor of average video frame rate." [P38]
  5. "Due to space constraints, the weather maps cannot be shown" [P43]
