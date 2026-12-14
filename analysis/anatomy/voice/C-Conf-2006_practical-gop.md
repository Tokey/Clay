# Voice: Guidelines for Selecting Practical MPEG Group of Pictures (C-Conf-2006_practical-gop)
claypool_lab | 2006 | Proceedings of IASTED International Conference on Internet and Multimedia Systems and Applications (EuroIMSA)

Counts are rough (one reader, about 2,400 words of prose). Quotes are verbatim and 20 words or fewer unless noted.

## A. Section by section

### Abstract
- Moves: background, defining the GOP [P1]; gap, choices are informal [P1]; static method [P1]; streaming method [P1]; two numbered guidelines [P1].
- Sentence shapes: about 6 sentences, 25 to 60 words. Noun-phrase openers ("The repeated pattern of", "The static analysis involves", "The streaming analysis varies"). Present tense for claims. Actors are the analysis, the results, or "this paper". No "we". Guidelines inline as "1) ...; 2) ...".
- Templates:
  - "The {term} is known as the {long name} ({ABBR})." (about 18 words)
  - "The results consistently suggest {n} guidelines: 1) {guideline}; 2) {guideline}." (about 13 words)
  - "This paper studies the impact of {factor} by evaluating the effects of {factor} on {condition}." (about 17 words)
- Quotes:
  - [P1] "Current GOP choices are made using intuition and informal guidelines without the support of theoretical or practical evidence." (18 words)
  - [P1] "The results consistently suggest two guidelines"
  - [P1] "This paper studies the impact of the choice of GOP"

### Introduction
- Moves: define frame types and GOP [P3]; motivate, choice is intuitive [P4]; survey cited work [P4]; gap with a knowledge claim [P4]; goal [P5]; preview of two recommendations with a colon [P5]; roadmap as one semicolon-joined sentence [P6].
- Sentence shapes: 20 to 35 words. Openers are purpose clauses ("In order to support both..."), adverbs ("Typically,", "Currently the choice..."), generic subjects ("Some researchers use..."), and citation subjects ("In [6], the author searches"). Cited work in present tense. Parentheses for examples and abbreviations ("(e.g., 35 P frames)").
- Templates:
  - "Currently the choice of {X} is mostly {an adjective} process." (about 11 words)
  - "In [{n}], the {author} {present verb} {object}, which can result in {consequence}." (about 17 words)
  - "The goal of this paper is to investigate {topic} with respect to {measure}." (about 16 words)
- Quotes:
  - [P4] "Currently the choice of GOP is mostly an intuitive process."
  - [P4] "In [6], the author searches a large range of GOPs" (10 words)
  - [P4] "guidelines on how to practically choose a GOP has not been presented" (13 words)
  - [P5] "The goal of this paper is to investigate practical GOP considerations" (11 words)

### Related work
- Absent as a titled section. Folded into P4 (Introduction) and P18 (Section 2.2).
- Moves: cite a range of prior values [P4]; qualify the prior advantage, "However, ..." [P4]; cite one prior number by name [P18]; add a corroborating source [P18].
- Sentence shapes: the cited author is the subject. Tense is mixed: present in P4 ("[9] concludes"), past in P18 ("Mayer-Patel [6] used"). Citations are bracketed numbers with the name in text.
- Templates:
  - "{Author} [{n}] {past verb} {object} and also found {finding}." (about 15 words)
  - "In [{n}], the {author} {present verb} {object}." (about 10 words)
- Quotes:
  - [P18] "Mayer-Patel [6] used the frame rate of 30 fps" (10 words)
  - [P18] "Increasing the number of B frames decreases the correlation between the B frames and the frames they reference [4]." (18 words)
  - [P4] "Such a large GOP is seldom seen in real MPEG encoding [3]." (12 words)

### Methodology (Sections 2.1, 3.1 to 3.3)
- Moves: scope and numbered steps, each giving a guideline [P7 to P9]; video set and encoding settings [P16]; clip list as fragments [P10 to P15]; streaming model defined with bulleted variables [P32 to P44]; equations with "where" definitions [P45 to P49]; optimization in prose [P50 to P53].
- Sentence shapes: passive for setup ("Nine video clips are used", "Three different FEC choices are considered:"). Past for experiments run ("were conducted"). Active with a role actor ("The sender adds no FEC to the video."). Parentheses carry definitions and units ("(CIF)", "(in Mbytes)").
- Templates:
  - "{N} {objects} are used for the experiments, where each {unit} has {k} {items}." (about 16 words)
  - "Experiments were conducted by encoding {input} into {output} with different values of {parameter}." (about 15 words)
  - "{Symbol} denotes {definition} (in {unit})." (about 8 words)
- Quotes:
  - [P16] "Nine video clips are used for the experiments" (8 words)
  - [P19] "Experiments were conducted by encoding raw images into MPEG videos" (10 words)
  - [P37] "The system parameters and variables used in the model are provided in alphabetic order:" (14 words)

### Results and analysis (Sections 2.2, 2.3, 3.4; captions)
- Moves: set up the comparison [P19]; reference figure and axes [P22]; headline pattern with a value [P22]; contrast, "However, ..." [P22]; guideline with "clearly suggest" [P22]; recap, "In summary," [P24]; forward use, "This guideline is used in informing..." [P24, P31]; bounding constraint, "Another practical constraint..." [P23, P30]; cross-model repeat [P61].
- Sentence shapes: figure or table as subject ("Figure 1 shows", "Figures 4 show"). Present for results. Hedging sits in verbs ("suggest", "imply"). Intensifiers ("clearly suggest", "drops dramatically"). Numbers inline with symbols ("NBP = 2").
- Templates:
  - "Figure {n} shows the impact of {factor} on {measure} ({condition})." (about 14 words)
  - "In the figures, the x-axis is {X} and the y-axis is {measure} in {unit}." (about 16 words)
  - "These results clearly suggest a practical {object} of {guideline}." (about 11 words)
- Quotes:
  - [P22] "Figure 1 shows the impact of NBP on encoded MPEG file size" (11 words)
  - [P22] "In the figures, the x-axis is NBP and the y-axis is the encoded file size in Mbytes." (17 words)
  - [P22] "These results clearly suggest a practical GOP guideline of keeping NBP close to two." (14 words)
  - [P29] "More P frames can reduce the MPEG file size, but the reduction is not significant after NP = 5." (18 words)

### Discussion
- Absent as a section. Interpretation sits in results paragraphs and in the caption prose for Tables 2 and 3.
- Template: "This implies {X} {verb} {Y}." (about 9 words)
- Quote: [P23] "This implies latency increases linearly with the number of B frames." (11 words)

### Limitations
- Absent as a titled section. Bounds are argued as "practical constraints": streaming delay [P23], VCR-like functions [P30].
- Sentence shapes: "Another practical constraint associated with the number of P frames" (11 words). Mechanisms use "Since" ("Since response to these functions require access to the I frames, this suggests GOP length should not be long." [P30], 19 words).
- Template: "Another practical constraint for {X} is that {mechanism} {consequence}." (about 14 words)

### Conclusion and future work
- Moves: restate aim, "This paper presents an organized methodology" [P63]; phase one recap [P64]; phase two recap, "The second phase of our investigation considered the GOP impact" [P65]; final numbered recommendation [P65].
- Future work: absent.
- Template: "The results suggest two guidelines: 1) {guideline}; and 2) {guideline}." (about 12 words)
- Quote: [P65] "The optimal MPEG quality always occurs when NBP = 2 and NP ≤5." (12 words)

## B. Results reporting

How a figure is brought in and read, step by step:
1. Bring in by number and content: "Figure 1 shows the impact of NBP on encoded MPEG file size" [P22].
2. Define axes in the same paragraph: "In the figures, the x-axis is NBP and the y-axis is the encoded file size in Mbytes." [P22].
3. State the headline with a value: "The figures show NBP = 2 provides a small file, very close to the minimum size, for all videos." [P22].
4. Qualify, then conclude as a guideline ([P22], "However, the graphs imply...", then "These results clearly suggest...").
Tables are read through caption prose: "For example, in Table 2.a, the PSNR of the B frames drops dramatically from 36.7 dB to 30.9 dB." (caption, Table 2).

Formats for statistics and numbers (each once):
- Symbol equals: "NBP = 2 provides a small file" [P22].
- Unspaced dB: "by around 5dB for NBP of three or larger" [P22].
- Spaced dB range: "from 36.7 dB to 30.9 dB" (caption).
- Spaced unit with rate: "about 33 ms of delay" [P23].
- Spaced bitrate: "a 1.5 Mbps capacity constraint" [P60].
- Percent, no space: "2% induced modeled packet loss" [P60].
- Unit in parentheses: "file size (in Mbytes), frame sizes (in Kbytes)" [P19].
- Words for fractions: "every 1/10th second" [P18].
- Resolution with label: "352x288 pixels (CIF)" [P16].
- Sub-indexed panels: "(NP = 1 in Figure 1.a and NP = 4 in Figure 1.b)" [P22].
- No inferential statistics: no p-values, means, SDs, effect sizes or intervals.

Tense, person, hedging:
- Figures and tables take present ("shows", "show", "demonstrate"); method takes past.
- "we" absent. "our" about 4 times in total, mostly "to the best of our knowledge" and "our previous work".
- Hedges sit in verbs ("suggest", "imply", "may not represent") and adverbs ("possibly"). Low density, about 6 per 1k (rough).
- Before a number: setup ("For example, in Table 2.a,"). After: contrast or implication ("Notice that when NBP increases", "However, the graphs imply").

Number load:
- Values live in figures (1, 2, 4, 5), tables (2, 3) and caption prose. Prose sentences carry 1 to 2 numbers.
- Most number-dense prose sentence: [P22] "Figure 1 shows the impact of NBP on encoded MPEG file size ( NP = 1 in Figure 1.a and NP = 4 in Figure 1.b )."
- Numbers per 100 words: about 4 (rough), many in symbols.
- Headline count spelled out: "Nine video clips" [P16]; frame counts in digits ("300 raw images").

## C. Characteristic words

1. "Thus": "Thus a guidelines is to have NBP close to or equal to two." (caption)
2. "However,": "However, the advantage of these proposed dynamic GOP length mechanisms is not significant." [P4]
3. "Moreover,": "Moreover, while having more P frames can improve the compression ratio" [P31]
4. "clearly suggest": "These results clearly suggest a practical GOP guideline" [P22]
5. "imply": "This implies latency increases linearly" [P23]
6. "not significant": "the reduction is not significant after NP = 5" [P29]
7. "little to be gained": "there is little to be gained by having NP > 5" [P62]
8. "dramatically": "drops dramatically by around 5dB" [P22]
9. "practical": "a practical GOP guideline of keeping NBP close to two" [P22]
10. "Since" (causal opener): "Since response to these functions require access" [P30]
11. "Unfortunately,": "Unfortunately, finding a closed-form solution ... is difficult" [P53]
12. "In summary,": "In summary, the number of B frames between two reference frames should be" [P24]
13. "Notice,": "Notice, also, that when the raw pictures are discarded before encoding" [P48]
14. "In theory,": "In theory, having more B frames can reduce the MPEG file size" (caption)
15. "for a large class of": "for a large class of videos a reasonable spacing" [P18]
16. "to the best of our knowledge": "To the best of our knowledge, guidelines on how" [P4]
17. "Although": "Although the exact tradeoff depends upon the nature of the video scene" [P18]
18. "while" (contrast): "while there are no specific constraints concerning the number of P frames" [P31]
19. "Similar experiments were conducted with the other": "Similar experiments were conducted with the other eight videos" [P22]
20. "consistently suggest": "The results consistently suggest two guidelines" [P1]

## D. Against the reference profiles

- Mean sentence length | not measured | prose runs about 20 to 25 words, no clear side
- Short sentences (share) | matches neither | few sub-8-word prose sentences (rough)
- One-sentence paragraphs | matches neither | about 6 of about 40 prose paragraphs (about 15 percent), below both
- "we" per 1k words | matches neither | 0 occurrences
- "our" per 1k words | matches neither | about 4 in total (about 1.7 per 1k)
- Past-tense verb share | matches student (rough) | past in setup ("were conducted", "were run")
- Present-tense verb share | matches advisor (rough) | present dominates results and conclusion
- Related work tense | matches neither (mixed) | present in P4 ("[9] concludes"), past in P18 ("Mayer-Patel [6] used")
- Own earlier work | matches neither | "our previous work [7]" [P50], first person
- Hedges per 1k | matches neither | about 6 per 1k (rough), below both
- Subordinator-initial sentences | matches advisor (rough) | about 6 to 7 percent: "Since", "Although", "If"
- Transition-initial sentences | matches advisor (rough) | about 7 percent: "However,", "Thus,", "Moreover,", "In summary,"
- "since" per 1k | matches neither | about 2.5 per 1k (rough), above both
- "while" per 1k | matches neither | about 1 per 1k (rough), below both
- Citation rate per 1k | matches advisor (rough) | about 14 markers, about 6 per 1k
- Oxford comma share | matches neither | serial comma rare; "I, P, and B frames" [P3] is the main case
- Spaced units per 1k | matches advisor (rough) | about 3 to 4 per 1k ("33 ms", "30 fps", "1.5 Mbps"); one unspaced "around 5dB"
- "ms" per 1k | matches advisor | about 0.8 per 1k ("33 ms", "100 ms")
- "milliseconds" per 1k | matches neither | absent
- Decimals per 1k | matches neither | about 2 per 1k ("1.5", "36.7", "30.9")
- Headline N | matches student | "Nine video clips" [P16], spelled out, no parenthetical
- Person noun | matches advisor (single use) | "if a user wants to pause a movie" [P30]
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor (mostly) | noun-phrase labels, no final period: "Figure 3. Pre-Encoding Temporal Scaling (PETS)"; Figure 4 is a clause, Figure 5 ends with a period
- Definition before use | matches student | definitions inside the figure paragraph [P22]
- Roadmap | matches advisor and student | one sentence, semicolon-joined [P6]
- Method sentence about the design | matches advisor | "This paper studies the impact of the choice of GOP by evaluating the effects of GOP" [P1]
- Numbers per 100 words | matches student (rough) | about 4 per 100 words
- Conclusion future work | absent | not scored

## E. If a writer with the student's habits imitated this paper

1. Writing "we designed and executed" or "we assess the effects". This paper writes "This paper studies..." or passive "Experiments were conducted by encoding..." and almost never "we".
2. Overusing "our" (student about 5 per 1k). This paper uses "our" about 4 times in total, mainly in "to the best of our knowledge".
3. Writing "milliseconds" or "25 ms" with extra spacing. This paper uses "33 ms" and "100 ms" and never "milliseconds".
4. Using "since" as a casual causal link (student about 0.15 per 1k). This paper uses "Since" as a clause opener, roughly 2.5 per 1k.
5. Putting all related-work claims in past tense ("found", "showed"). This paper keeps intro citations in present ("the author searches") and uses past only in Section 2.2.
6. Adding a serial comma by default. This paper omits it in most lists ("file size, frame sizes and PSNR" [P5]).
7. Writing captions as full sentences with final periods. This paper's captions are noun-phrase labels with no final period.
8. Hedging with "may" and "might" everywhere, or reporting M, SD, dz and Bonferroni. This paper states guidelines with "should" and "clearly suggest" and reports no statistics, only curves and tables.

## F. Register and word choice

Academic vocabulary (formal word, then the plainer alternative):
1. "consistently suggest" (plainer: "consistently show"): "The results consistently suggest two guidelines" [P1]
2. "imply" (plainer: "mean"): "This implies latency increases linearly" [P23]
3. "constrained" (plainer: "limited"): "except when constrained lower by delay constraints" [P65]
4. "Utilizing" (plainer: "Using"): "Utilizing results from experiments and analytic modeling" [P63]
5. "investigate" (plainer: "look at"): "to investigate practical GOP considerations" [P5]
6. "exhaustive search" (plainer: "brute-force search"): "an exhaustive search of the discrete space is feasible" [P53]
7. "subsequent" (plainer: "later"): "all subsequent experiments and analysis" [P31]
8. "informing" (plainer: "guiding"): "This guideline is used in informing all subsequent experiments" [P24]
9. "preventing degradation" (plainer: "stopping losses"): "preventing degradation in the video quality" [P60]
10. "in conjunction with" (plainer: "with"): "Use the model in conjunction with a model of network packet loss" [P36]
11. "Notice, also, that" (plainer: "Note that"): "Notice, also, that when the raw pictures are discarded" [P48]
12. "in any systematic fashion" (plainer: "systematically"): "has not been presented in any systematic fashion" [P4]
13. "practically" (plainer: "in practice"): "how to practically choose a GOP" [P4]
14. "dramatically" (plainer: "sharply"): "drops dramatically from 36.7 dB to 30.9 dB" (caption)
15. "for a large class of" (plainer: "for many"): "for a large class of videos" [P18]

Nominal style (verbatim):
1. "the reduction is not significant after NP = 5" [P29]
2. "the performance improvement is not significant" [P22]
3. "the correlation between the B frames" [P18]
4. "the optimization problem is expressed in terms of integer variables" [P53]
5. "little performance gain in setting the number of P frames" [P5]
6. "the lower the video quality" [P45]
7. "The two major recommendations from both components of this study" [P5]
8. "the reduction in file size is not significant" (caption)

Plain spots:
1. "Some researchers use the default GOP pattern that comes with an MPEG encoder." [P4]
2. "very close to the minimum size, for all videos" [P22]
3. "The more raw pictures that are discarded, the lower the bitrate, but the lower the video quality." [P45]

Verbs.
(a) What the study or authors do (top 10, approximate): study, investigate, evaluate, vary, encode, analyze, search, use, conduct, extract. Four typical quotes:
- [P1] "This paper studies the impact of the choice of GOP"
- [P19] "Experiments were conducted by encoding raw images into MPEG videos"
- [P4] "In [6], the author searches a large range of GOPs"
- [P5] "The goal of this paper is to investigate practical GOP considerations"

(b) What the data show (top 10, approximate): show, suggest, imply, demonstrate, find, support, conclude, decrease, reduce, yield. Four typical quotes:
- [P22] "The figures show NBP = 2 provides a small file, very close to the minimum size, for all videos."
- [P22] "These results clearly suggest a practical GOP guideline of keeping NBP close to two."
- [P23] "This implies latency increases linearly with the number of B frames."
- [P61] "All three graphs demonstrate that larger values of NBP yield better quality"

One-sentence fingerprint (5 sentences, 25 words or fewer):
1. [P1] "Current GOP choices are made using intuition and informal guidelines without the support of theoretical or practical evidence."
2. [P4] "Currently the choice of GOP is mostly an intuitive process."
3. [P22] "These results clearly suggest a practical GOP guideline of keeping NBP close to two."
4. [P23] "This implies latency increases linearly with the number of B frames."
5. [P31] "This guideline is used in informing all subsequent experiments and analysis."
