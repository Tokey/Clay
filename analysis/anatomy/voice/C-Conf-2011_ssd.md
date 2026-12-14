# Voice: On the Performance of Games using Solid State Drives (C-Conf-2011_ssd)
claypool_first | 2011 | Proceedings of the 10th ACM Network and System Support for Games (NetGames)

Counts below are rough, from one close read of about 28 numbered paragraphs (about 75 sentences, about 2,600 words). "About N of M" means a hand count, not a script.

## A. Section by section

### Abstract
- Moves in order:
  - Motivation: players buy hardware to get better game performance, and SSDs are one option [P1].
  - Gap: SSD speed for drives is shown, but the effect on games is "largely unknown" [P1].
  - Contribution: "This paper presents a detailed study comparing the performance of SSDs to HDDs for several popular computer games" [P1].
  - Baseline and game set: read speed on a desktop and a laptop, then three named games [P1].
  - Headline results as one long sentence with four numbers: boot 25%, start 20%, save no significant change [P1].
- Sentence shapes: 6 sentences, mean about 24 words. Opens with "Since" (causal), "However, while" (contrast), "This paper", "Initial experiments", "Analysis of the results". "This paper" is the actor. No "we".
- Tense: present for the paper's own claims ("presents", "provide"), past for experiments ("were run" is in the body).
- Templates:
  - "Since {resource-heavy activity} typically demand {resource}, {users} will often {action} to improve {outcome}."
  - "However, while the benefits of {A} to {measure} can be demonstrated, the benefits to {outcome} is largely unknown."
  - "This paper presents a detailed study comparing the performance of {A} to {B} for several popular {objects}."
  - "Analysis of the results shows {A} compared with {B} provide a {pct} improvement to {metric}."
- Quotes:
  - [P1] "game players will often purchase new technologies to improve their game performance"
  - [P1] "the benefits to computer game performance is largely unknown"

### Introduction
- Moves in order (about 6 paragraphs, P2-P7):
  - Motivation: games need fast hardware, and boot delay is a cost that matters most to casual players [P2].
  - Technology background: what an SSD is, its interface, its strengths, and its costs and limits, with [1]-[3] [P3].
  - Phases and prior work: games have boot, start, play, save phases; the drive is busy in some of them; manufacturer and consultant reports exist but are not peer reviewed [P4].
  - Study preview: two platforms, three games, what was measured [P5].
  - Results preview: four numbers in a short paragraph [P6].
  - Roadmap: one sentence with semicolons between section descriptions [P7].
- Sentence shapes: opens with a general claim about the topic ("Games often demand", "Solid state drives (SSDs) provide", "Computer games use a range of resources"). Present tense for background. Passive for the prior-work gap ("has not been objectively provided").
- Who acts: the topic or the device, not the authors. "This paper" appears in P5 and P7. "our" appears once, inside a fixed phrase.
- Templates:
  - "{Topic} often demand significant {resource}, requiring {list of hardware} in order to provide {goal}."
  - "Compared to {B}, {A} have lower {metric} and {metric}, providing potentially improved {outcome} [{n}]."
  - "To the best of our knowledge, the {effect} of {A} compared to {B} on {outcome} has not been objectively provided in a peer-reviewed forum."
  - "This paper presents results on experiments that measure the {benefit} of {A} on {outcome}."
- Quotes:
  - [P3] "Compared to HDDs, SSDs have lower access times and latencies"
  - [P4] "to the best of our knowledge, the impact of SSDs compared to HDDs on computer game performance has not been objectively provided"
  - [P2] "Any reduction in this time is coveted, especially for players that frequently switch between games"

### Related work
- Absent as a separate section. Prior work appears in the intro, P4: "While whitepapers from SSD manufacturers or paid technology consultants have briefly examined SSD benefits to computer games [5], [6], [7]".
- Tense: present perfect ("have briefly examined", "has not been ... provided"), not the past-tense "found/showed" pattern.

### Methodology (Section II)
- Moves in order:
  - Section roadmap sentence [P8]: one short sentence.
  - Platform description: two machines, both in active use for games; specs in a table [P9].
  - Drive swap: HDDs replaced by named SSDs, specs in a table [P10].
  - Baseline design: what is read and written, and why it matches games [P11].
  - File sizes and loop: C++ programs, sizes 0.5 to 8 GB, five iterations, cache argument in parentheses [P12-P13].
  - Game selection method: profile install file sizes, classify by file count and mean size [P14-P15].
  - Game chosen and why: three games with distinct profiles [P15].
  - Profile reading: one comparison sentence per game [P16].
  - Phase definitions and timing rules: boot, start, save, each defined with a dash and "when" clause [P17].
- Sentence shapes: passive and past tense for what was done ("were selected", "were run", "was measured", "were rebooted"). Subject is the object being tested or the procedure ("Two different gaming environments", "The file profiles", "The game save time"). Sentences are long and carry many clauses.
- Who acts: nobody. No "we", no "the authors". Actions are passive.
- Parentheses: used for units and asides, for example "(in KBytes)" [P15] and "(e.g. the 8 GB file was larger than any disk cache)" [P13].
- Numbers: units spelled after the number ("0.5 GB, 1 GB, 2 GB"), counts in words for small numbers ("five iterations", "three times"), digits for measured values.
- Templates:
  - "{Computer games} vary in the {frequency} and {size} of their {activity}."
  - "{Two/Three} {objects} were selected, {description A} and {description B}."
  - "The {measure} was measured from when {event} until {end event}."
  - "Note that because of the {feature}, the {axis} is in {scale}."
- Quotes:
  - [P9] "Two different gaming environments were selected, a desktop PC and a laptop."
  - [P17] "The game save time was measured from when the player selected save from the menu until a confirmation screen was shown."
  - [P14] "Computer games vary in the frequency and size of their disk accesses."

### Results or analysis (Section III, subsections A and B)
- Moves in order:
  - Results intro: one sentence saying which results follow [P18].
  - Baseline read: figure cue, direction, ratio, linearity, then "Summary messages are:" with numbered points [P19].
  - Baseline write: same pattern, with the difference "less noticeable" [P20].
  - Game boot: figure cue, range of gain with the best and worst case, a possible cause in parentheses [P21]; then a cross-game comparison and numbered summary [P22].
  - Game start: same pattern as boot [P23].
  - Game save: "do not significantly impact", averages overlapping error bars, then "The main take away is:" [P24].
- Sentence shapes: opens with "From the figure," in almost every paragraph. Present tense for findings ("are consistently lower", "have lower"). Past only for experimental events. No "we".
- Templates:
  - "From the figure, the {A} {metric} are consistently lower than the {B} {metric}, taking about {ratio}."
  - "Summary messages are: 1) {finding}, and 2) {finding}."
  - "{Metric} vary across {objects}, from about {x} for {a}, {y} for {b} and {z} for {c}."
  - "The main take away is: {finding}."
- Quotes:
  - [P19] "From the figure, the SSD read times are consistently lower than the HDD read times, taking about 1/2 as long."
  - [P24] "From the figure, SSDs do not significantly impact game save times compared with HDDs"
  - [P19] "Read times vary linearly with file size, with the coefficients of determination all being close to 1."

### Discussion
- Absent as a separate section. Interpretation is folded into results summaries (P22: "pure read speed differences in systems are not always reflected in the same relative game boot time differences") and into the conclusion.

### Limitations
- Absent. No limitations paragraph. Scope is stated only implicitly, e.g., "for our experimental setup" [P27].

### Conclusion and future work
- Moves in order:
  - Context: why gamers buy hardware and why SSDs cost more; present tense, general claims [P25].
  - Recap of method: a "This paper compares ..." sentence, then the setup in one line [P26].
  - Findings: one sentence of numbers with "Overall," [P27].
  - Future work: one paragraph, "Future work could ..." with a list of directions and "In particular," [P28].
- Quotes:
  - [P27] "Overall, for our experimental setup, SSDs are twice as fast as HDDs at reading and 15% faster at writing."
  - [P28] "Future work could compare the performance of HDDs and SSDs for some of the numerous other games not yet studied."
  - [P25] "Gamers will spend extra money on liquid cooling systems"

## B. Results reporting
- How a figure is brought in and read, step by step (Figs 3-7 and the game-result paragraphs):
  1. Sentence-start cue: "Figure 3 depicts the results ..." (in figure text) or "From the figure," (in body).
  2. Axes: "The x-axis is the file size read, in KBytes, and the y-axis is the time taken to read the entire file." (figure text)
  3. Series and encoding: "with one configuration for each with an SSD and with an HDD" (figure text). Bar colours are named in the text: "the reds being the HDDs and the blues the SSDs" (figure text).
  4. Aggregation: "The points shown are an average of 5 runs with the error bars depicting the standard deviation." (figure text)
  5. Body comparison: direction, then magnitude as a percentage or ratio, then a range across cases, e.g. "ranging from the smallest of 10% faster for the desktop booting Torchlight, to the largest of nearly 30% faster for the laptop booting Civilization IV" [P21].
  6. Summary: "Summary messages are:" with numbered points [P19, P22, P23].
- Every distinct format used for statistics and numbers (quoted once each):
  - Percent gain: "SSDs provide game boot times about 25% faster than HDDs" [P22].
  - Ratio: "taking about 1/2 as long" [P19]; "twice as fast" [P27].
  - Ratio range: "5x to 10x more" [P3].
  - Absolute time: "it takes about 5 seconds to read a 1 GByte file on the desktop SSD" [P19].
  - Averages per case: "average game boot times of about 12.5 seconds for Civilization IV" [P22].
  - Range across games: "game boot times can vary by at least 60% across games" [P22].
  - Fit quality: "the coefficients of determination all being close to 1" [P19].
  - Hardware spec comparison: "2.4 GHz versus 2.8 GHz" [P21].
  - Null result: "averages overlapping the standard deviation error bars" [P24].
  - No p-values, no test names, no effect sizes, no M = / SD = in prose.
- Tense, person and hedging in results: present for findings, past for the procedure. No first person. Before a number: "From the figure," or a topic sentence. After a number: "Summary messages are:" or "The main take away is:". Hedges are "about" (very frequent), "generally", "typically", "consistently", "possibly", and "slightly".
- Number load: values live in prose and in figures, not in a results table. A typical results sentence carries about 2 numbers. The most number-dense prose sentence is [P19]: "Summary messages are: 1) SSDs are about twice as fast as HDDs for reading, and 2) it takes about 5 seconds to read a 1 GByte file on the desktop SSD, and about 8 seconds on the laptop SSD." (5 numerals in about 40 words).

## C. Characteristic words
Non-topic words and short phrases, most distinctive first:
1. "Summary messages are:" [P19]: a numbered wrap-up after each results block.
2. "From the figure," [P19]: the usual opener for a results paragraph.
3. "The main take away is:" [P24]: a plain closing summary line.
4. "about" [P22]: the main hedge on every number ("about 25% faster").
5. "consistently" [P19]: used for direction ("consistently lower").
6. "generally" [P20]: "the laptop generally has higher write times".
7. "typically" [P11]: "sequential read is typically the most significant drive operation".
8. "However," [P1, P3, P25]: contrast opener, three uses.
9. "Since" [P1]: causal opener ("Since games typically demand considerable computer resources").
10. "Thus," [P3]: conclusion from background ("Thus, a computer game player ... may be willing to invest").
11. "Similarly," [P20]: parallel comparison ("Similarly, the laptop generally has higher write times").
12. "Overall," [P27]: final-result opener.
13. "In particular," [P28]: pointer into the future-work list.
14. "Note that" [P15]: flags a caveat about the figure's scale.
15. "possibly" [P21]: "possibly due to the laptop's slightly faster processor".
16. "potentially" [P3]: "providing potentially improved read/write performance".
17. "largely" [P1]: "is largely unknown".
18. "relatively" [P16]: "Torchlight has relatively few files".
19. "coveted" [P2]: "Any reduction in this time is coveted".
20. "the best of our knowledge" [P4, P25]: the only first-person-plural phrase in the paper.

Also characteristic: "distinct" [P15] ("with distinct profiles"), "Careful experiments" [P5], "as one would expect" [P4], "casual player" [P2], "Gamers" [P25], "players" (for people, not "users").

## D. Against the reference profiles
Rows with clear or rough evidence only. Counts are rough.
- Mean sentence length | matches student | about 21 words on average (rough, sampled)
- Short sentences (share) | matches advisor | about 6 of 75 sentences at or under 12 words (about 8%)
- Paragraph | matches neither | about 80 words and about 4 sentences per paragraph, longer than both
- One-sentence paragraphs | matches neither | 3 of 28 numbered paragraphs (P7, P8, P18), about 11%
- "we" per 1k words | matches neither | 0 uses
- "our" per 1k words | matches neither | about 4 uses in about 2.6k words (about 1.5 per 1k), below both; "to the best of our knowledge" [P4] and "for our experimental setup" [P27]
- Past-tense verb share | matches student | past dominates the methods and procedure (rough)
- Present-tense verb share | matches advisor | present dominates the intro, results findings, and conclusion (rough)
- Related work tense | matches neither | present perfect: "have briefly examined SSD benefits to computer games [5], [6], [7]" [P4]
- Own earlier work | absent | no self-citation
- Hedges per 1k | matches advisor | about "about" x many, plus "typically", "generally", "possibly", "potentially", "largely", "may" (about 12-15 per 1k rough)
- Subordinator-initial sentences | matches neither | about 6 of 75 (about 8%), above both: "Since", "Before playing", "Although", "As one would expect", "While" x2
- Transition-initial sentences | matches neither | about 7 of 75 (about 10%), above both: "However," x3, "Thus,", "Similarly,", "Overall,", "In particular,"
- "since" per 1k | matches student | 1 use (P1) in about 2.6k words (about 0.4 per 1k)
- "while" per 1k | matches advisor | about 4 uses (P1, P4, P22 and one more), about 1.5 per 1k (rough)
- Citation rate per 1k | matches neither | 8 citations in about 2.6k words (about 3 per 1k), below both
- Oxford comma share | matches neither | about 3 of 8 serial lists use the comma ("Civilization IV, Portal 2, and Torchlight" [P1]); "Torchlight, Civilization IV and Portal 2" [P26] does not
- Spaced units ("25 ms") per 1k | matches student | about 25 spaced units (for example "5 seconds", "1 GByte", "0.5 GB") in about 2.6k words (about 9 per 1k, rough)
- "ms" per 1k / "milliseconds" per 1k | absent | no uses of either; time is always in seconds
- Decimals per 1k | matches neither | about 4 decimals ("2.4", "2.8", "12.5", "0.5") in about 2.6k words, below both
- Person noun | matches student | "players" (for example "game players" [P1], "players that frequently switch" [P2]); "users" absent
- Descriptives | matches neither | no M and SD in prose; SD appears only as error bars in figure text
- Effect sizes | matches advisor | none; no test statistic or effect size anywhere
- Caption style | matches advisor | noun phrase, no final period, for example "Fig. 3. Sequential Read Times [laptop and desktop, SSD and HDD]" and "Fig. 5. Game Boot Times"
- Definition before use | matches student | axis and phase definitions sit inside the figure paragraph: "In Figure 2, the x-axis is the file size (in KBytes) and the y-axis is the cumulative distribution." [P15]
- Conclusion future work | matches student | "Future work could compare the performance of HDDs and SSDs ..." [P28]
- Roadmap | matches both | one sentence with semicolons: "Section II describes ...; Section III analyzes ...; and Section IV summarizes ..." [P7]
- Method sentence about the design | matches neither | "This paper compares game performance with SSDs versus HDDs through carefully designed experiments." [P26]
- Numbers per 100 words | matches student | rough: about 4 numbers per 100 words in results, about 3 overall
- Headline N | absent | no participant count; the study has no human participants, so there is no "Thirty-one participants"-style headline

## E. If a writer with the student's habits imitated this paper
1. Using "we" and "our" for every action. This paper uses no "we" and only two "our" phrases. The writer should write "Two different gaming environments were selected" [P9], not "We selected two environments."
2. Reporting statistics with tests, effect sizes, or M and SD. This paper uses averages, percentages, and "about", with no test. A writer should write "about 25% faster" [P22], not "t(df) = ..., dz = ...".
3. Describing prior work in past tense ("found", "showed"). This paper uses present perfect ("have briefly examined") [P4]. Past tense for prior work would read wrong here.
4. Always using the Oxford comma and "ms" or "milliseconds". This paper mixes comma use (about 3 of 8 lists) and writes time in seconds: "about 5 seconds" [P19], never "5 ms".
5. Writing a results paragraph as plain prose with no "From the figure," opener and no "Summary messages are:" wrap-up. This paper uses both as fixed moves: "From the figure, the SSDs have lower start times" [P23].
6. Opening results with "We present" or "Table 1 shows". This paper opens results with a plain topic sentence: "Analysis of the results is provided for both the baseline experiments and the game experiments." [P18]
7. Keeping sentence openers plain. This paper opens about one sentence in five with a connective or subordinator ("However,", "Thus,", "Since", "Although"). A writer with the student's low rate (about 3-6%) would sound flatter than this paper.
8. Writing "Future work will" or "Our future work is to". This paper writes "Future work could ..." and then "In particular," for one example [P28]. Keep the modal "could" and a list of options.

## F. Register and word choice
- Academic vocabulary (formal, non-topic, where a plainer word exists):
  1. "coveted" (wanted): "Any reduction in this time is coveted" [P2]
  2. "tangible" (real): "the performance gains to games are tangible" [P3]
  3. "demonstrated" (shown): "the benefits of SSDs to drive access speeds can be demonstrated" [P1]
  4. "objectively" (fairly, independently): "has not been objectively provided" [P4]
  5. "summarizes" (sums up): "Section IV summarizes our conclusions" [P7]
  6. "uniformly" (evenly): "the storage drive is not used uniformly" [P4]
  7. "warrant" (deserve, need): "may warrant future study" [P28]
  8. "retrieving" (getting): "retrieving the sizes for every file" [P15]
  9. "accomplished" (done): "which was accomplished either using a Python script" [P15]
  10. "profiled" (measured, sorted): "a number of games were profiled by file size distribution" [P14]
  11. "ensure" (make sure): "to ensure that none of the file contents remained in memory" [P13]
  12. "exchanged" (swapped): "could be exchanged with an SSD" [P5]
  13. "approximate" (rough): "an approximate upper bound on the possible performance improvements" [P5]
  14. "distinct" (different): "with the goal of choosing three games with distinct profiles" [P15]
  15. "coefficient of determination" (R-squared): "the coefficients of determination all being close to 1" [P19]
- Nominal style (noun-heavy, nominalizations, verbatim):
  1. "the performance of HDDs and SSDs" [P28]
  2. "a 25% improvement to game boot times" [P1]
  3. "the classification of games by install profile" [P14]
  4. "no significant improvement to game save times" [P1]
  5. "the cumulative distribution" [P15]
  6. "the standard deviation" [figure text]
  7. "installation or patching" [P28]
  8. "the file size distribution" [P14]
- Plain spots (deliberately conversational):
  1. "The main take away is: SSDs provide no significant improvement to save times compared with HDDs." [P24]
  2. "Gamers will spend extra money on liquid cooling systems" [P25]
  3. "especially for players that frequently switch between games" [P2]
- Verbs:
  - (a) What the study or authors do: present ("presents" [P1, P5]), compare ("compares" [P26]), measure ("measure" [P5]), select ("were selected" [P9]), run ("were run" [P11]), profile ("were profiled" [P14]), classify ("were classified" [P14]), assess ("to assess" [P11]), examine ("have briefly examined" [P4]), record ("the game save time was measured" [P17]).
  - (b) What the data show: provide ("SSDs provide a 25% improvement" [P1]), show ("Analysis of the results shows SSDs" [P1]), find ("Analysis of the results finds SSDs" [P6]), vary ("Read times vary linearly with file size" [P19]), have ("have lower game boot times" [P21]), range ("ranging from the smallest of" [P21]), overlap ("averages overlapping the standard deviation error bars" [P24]), take ("taking about 1/2 as long" [P19]).
  - Four most typical quotes: "This paper presents a detailed study" [P1]; "Analysis of the results shows SSDs compared with HDDs provide" [P1]; "the SSD read times are consistently lower than the HDD read times" [P19]; "Read times vary linearly with file size" [P19].
- One-sentence fingerprint (the five sentences most likely to identify this author):
  1. "To the best of our knowledge, there have been no objective studies in a peer-reviewed forum." [P25]
  2. "From the figure, the SSD read times are consistently lower than the HDD read times, taking about 1/2 as long." [P19]
  3. "Summary messages are: 1) SSDs provide game boot times about 25% faster than HDDs" [P22]
  4. "Future work could compare the performance of HDDs and SSDs for some of the numerous other games not yet studied." [P28]
  5. "Two different gaming environments were selected, a desktop PC and a laptop." [P9]
