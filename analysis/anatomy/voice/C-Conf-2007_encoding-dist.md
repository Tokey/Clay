# Voice: Impact of Reference Distance for Motion Compensation Prediction on Video Quality (C-Conf-2007_encoding-dist)
claypool_lab | 2007 | Proceedings ACM/SPIE Multimedia Computing and Networking (MMCN) Conference

Counts are rough (hand-read, about 2,700 words). [P#] are the paragraph tags in the extraction. Some headings are mislabeled (for example "## 2 The Institute for Telecommunication Science" sits over hypothesis text), so section membership follows the text.

## A. Section by section

### Abstract
- Moves: problem, lossy networks damage real-time video and RPS is a repair option [P1]; gap, the ACK/NACK choice depends on reference distance, unstudied [P1]; approach, H.264 under a bandwidth cap, scored by PSNR and VQM [P1]; findings, motion and complexity set the decline [P1]; use, the data help choose ACK or NACK mode [P1].
- Sentence shapes: one paragraph, about 13 sentences, 20-28 words each. Openers: "Transmitting high-quality, real-time", "The choice between RPS ACK mode", "This paper provides a systematic study". Present for framing and findings; passive for method ("are selected and encoded"). Numbers: none.
- Templates: "This paper provides a systematic study of {effect} on {outcome} for {conditions}." / "Two objective measures of {outcome}, {A} and {B}, are analyzed to show that {finding}." / "The data presented should be useful for {use} or for {use}."
- Quotes: "The choice between RPS ACK mode and NACK mode to some extent depends upon the effects of reference distance" [P1]; "Videos with high motion do not suffer as much with higher reference distance" [P1].

### Introduction (P2-P6, no heading) and related work (folded into P3-P4; no heading)
- Moves: context, devices and networks grew [P2]; problem, loss propagates across frames and feedback adds latency [P2]; FEC costs data and complexity [P2]; RPS and its modes defined with citations [P3]; prior repair studies cited, then "do not vary" distance [P4]; gap, encoding distance never quantified [P4]; contribution, clips, codec, two metrics [P5]; roadmap in one semicolon-joined sentence [P6].
- Sentence shapes: openers "The growth in power", "Despite the increase in network power", "Moreover, increasing bandwidth", "Thus, the choice". Background in present perfect ("have had sufficient bandwidth"); the study in present. "This paper" is the agent; no "we". Sentences 25-35 words, with inline bracket citations.
- Templates: "Despite {advance}, many {networks} still {problem}." / "Although there have been numerous studies detailing {benefit}, these studies typically do not {gap}." / "To the best of our knowledge, {gap} have not been quantitatively studied."
- Quotes: "Despite the increase in network power and connectivity, many network connections still lose video data packets." [P2]; "To the best of our knowledge, the effects of encoding distance on video quality have not been quantitatively studied." [P4]; "Section 5 analyzes the experimental results; and Section 6 draws conclusions and describes possible future research." [P6]

### Background (Sections 2.1-2.3; P7-P17)
- Moves: roadmap [P7]; H.264 features and the cost of distance [P8]; RPS NACK and ACK walk-throughs with Figures 1 and 2 [P9, P11]; PSNR formula and range [P13-P14]; VQM models and the choice of the general model [P15]; both metrics used, expected result [P16]; hypothesis with Figure 3 [P17].
- Sentence shapes: openers "This section provides", "There are two basic ways", "In the RPS positive acknowledgement (ACK) mode". Facts in present; mechanisms in passive ("is derived by setting"). Definitions in parentheses right after the term.
- Templates: "{Scheme} allows the encoder to select one of several previous frames as a reference frame." / "As illustrated in Figure {n}, when {event}, {agent} sends {message}." / "{Metric} is derived by {method} as follows:"
- Quotes: "Reference Picture Selection (RPS) [3, 4, 5] allows the encoder to select one of several previous frames" [P9]; "In our study, we used the general model to evaluate video quality" [P15].

### Methodology (P18-P34)
- Moves: procedure lead-in as a list [P18]; five steps, clip choice, distance change, encode, measure, analyze [P19-P23]; three motion groups and Table 1 [P24]; reference distance changed by splitting frames, with a reason for not editing the encoder [P28]; encoder JM 10.2 and footnotes [P29-P30]; fixed settings as bullets [P31-P33]; metrics and VQM tool and range [P34].
- Sentence shapes: openers "In order to explore", "These video clips are all in YUV 4:2:0", "Each video sequence contains 300 video frames", "We take an alternative approach". Setup in present, with passive "is imposed". "We" appears once in the section. Numbers sit in prose and bullets.
- Templates: "In order to explore {relationship}, the following methodology was used:" / "For fair comparison, the same {constraint} is imposed for all experiments." / "Since our study mainly explores how {factor} affects {outcome}, {setting} are {status}."
- Quotes: "In order to explore the relationship between video quality and reference distance, the following methodology was used:" [P18]; "We take an alternative approach by changing the input video sequences." [P28]; "For fair comparison, the same bit-rate constraint is imposed for all experiments." [P32]

### Results (P35-P37, plus Figure 5, 7 and Table 3, 4 caption text)
- Moves: Figure 4 (PSNR), constraint, general trend, two extremes with endpoints [P35]; Figure 6 (VQM), metric flipped to (1-VQM), same trend, extremes [P37]; caption text for curve fits and R-squared; thesis residue "Chapter 3 hypothesizes" [P35].
- Sentence shapes: openers "Figure 4 depicts PSNR", "As shown in Figure 4", "Akiyo shows the steepest", "Figure 6 shows the same trend". Present, with "drops" in value sentences. Subjects are figures, clips, "the PSNR". No "we". Sentences 15-30 words.
- Templates: "{Figure} depicts {y} versus {x} for {n} {items} with different {property}." / "{Clip} shows the steepest {effect}: as {x} is increased from {a} to {b}, {y} drops from {v1} to {v2}." / "{Figure} shows the same trend as {Figure}: as {x} increases, {y} degrades."
- Quotes: "Coastguard shows the slowest quality degradation: as the reference distance is increased from 1 to 8" [P35]; "Figure 6 shows the same trend as Figure 4: as the reference distance increases, the video quality (1-VQM) degrades." [P37]

### Discussion (P38-P40, no heading)
- Moves: restate why distance matters [P38]; restate method with "are conducted" [P39]; synthesize, give mechanism, contrast PSNR log fit with VQM linear fit [P40].
- Sentence shapes: openers "It is thus important", "In this study, a series of experiments are conducted", "Both PSNR and VQM video quality degrade". Present perfect and present; "this study" is the agent. Sentences 20-30 words.
- Templates: "This is largely because {mechanism}." / "Although these findings hold for both {A} and {B}, the {relationship} are different." / "While the {relationship} can be characterized using {form}, the same relationship can be characterized using {form}."
- Quotes: "This is largely because high-motion videos have a much larger number of inter-coded macro-blocks (P-blocks)" [P40]; "Both PSNR and VQM video quality degrade as reference distance increases." [P40]

### Limitations and future work (P41); Conclusion (absent as a heading)
- Moves: limitation, the video set is diverse but limited [P41]; future work with "could be" [P41]; unexamined factor, capacity constraints [P41]. The conclusion is folded into P38-P39 and P41.
- Sentence shapes: short, 12-25 words; "somewhat" hedges the self-limitation; "this paper" for the study.
- Templates: "Our study selects a {adjective} yet still {hedge} set of {items}." / "Future work could be to continue {current work} with {broader scope}."
- Quotes: "Our study selects a diverse yet still somewhat limited set of videos." [P41]; "Future work could be to continue our current work with a broader set of videos." [P41]

## B. Results reporting
- Bringing in a figure, step by step: (1) name it and what it plots, "Figure 4 depicts PSNR versus reference distances for eight video clips" [P35]; (2) state the fixed condition, "The bit-rate constraint for this experiment is 4.8 Mbps." [P35]; (3) give the trend tied to the figure, "As shown in Figure 4, as the reference distance increases, the PSNR for all the video clips degrade" [P35]; (4) name two extremes with endpoints; (5) repeat for the second metric, "Figure 6 shows the same trend as Figure 4" [P37]. Mechanism waits for the discussion [P40].
- Formats (each once): raw endpoints with lowercase unit, "the PSNR drops from 48.06 db to 43.74 db" [P35]; three-decimal values, "the quality drops from 0.972 to 0.890" [P37]; bounded range, "in the range of (0, 1)" [P34]; fit coefficients, "where a is the gradient of the logarithmic function" (Figure 5 caption); R-squared, "The R-Squared values for all the logarithmic functions are also presented in Table 3." (caption); setup numbers, "352x288 pixels" [P24].
- Tense, person, hedging: present, no "we", figure and clip names as subjects. Hedges are soft ("can be well described", "tends to degrade"). No significance tests, p-values, intervals or effect sizes.
- Number load: values live in prose (endpoints), figures (curves) and tables (coefficients, R-squared, Table 2 fractions). A results sentence carries 2-4 numerals. Densest: "Akiyo shows the steepest quality degradation: as the reference distance is increased from 1 to 8, the PSNR drops from 48.06 db to 43.74 db" [P35].

## C. Characteristic words
1. "since" (about 5 per 1k): "since the similarity between adjacent frames is already low" [P1]
2. "However," (contrast): "However, the video quality for high-motion videos degrades slower" [P17]
3. "Thus," (consequence): "Thus, the choice between RPS NACK and RPS ACK is hard to determine" [P4]
4. "In particular," (zoom-in): "In particular, videos with low motion degrade more" [P5]
5. "largely" (hedge): "This is largely because high-motion videos" [P40]
6. "somewhat" (hedge): "a diverse yet still somewhat limited set" [P41]
7. "typically" (hedge): "these studies typically do not vary the reference distance" [P4]
8. "Although" (concession): "Although there have been numerous studies" [P4]
9. "Moreover," (addition): "Moreover, increasing bandwidth for digital cellular networks" [P2]
10. "Since" (causal opener): "Since having users view videos for evaluation is expensive" [P13]
11. "whereby" (linking): "whereby the encoder selects one of several previous frames" [P1]
12. "As shown in" (figure lead-in): "As shown in Figure 4, as the reference distance increases" [P35]
13. "depicts" (figure verb): "Figure 4 depicts PSNR versus reference distances" [P35]
14. "shows" (figure verb): "Figure 6 shows the same trend as Figure 4" [P37]
15. "is derived by" (procedure): "PSNR is derived by setting the mean squared error" [P13]
16. "For fair comparison," (justification): "For fair comparison, the same bit-rate constraint" [P32]
17. "a series of" (study phrase): "a series of experiments are conducted to reveal how" [P39]
18. "tends to" (hedge): "The video quality for high motion tends to degrade slower" [P40]
19. "can be well described" (fit claim): "the curves can be well described using the logarithmic function" (Figure 5 caption)
20. "Note that" (aside): "Note that Mobile has the most complex scene" (Table 3 caption)

## D. Against the reference profiles
- Short sentences (share) | matches advisor | about 8-10 percent, e.g. "We take an alternative approach by changing the input video sequences." [P28]
- Paragraph | matches neither | body paragraphs about 120-220 words and 5-9 sentences (P2, P5, P17)
- One-sentence paragraphs | matches neither | 2-3 real cases (P6, P18) of about 25 body paragraphs
- "we" per 1k words | matches neither | about 1.5, below both; "We use (1-VQM) as the quality metric" [P37]
- "our" per 1k words | matches advisor | about 3; "To the best of our knowledge" [P4]
- Past-tense verb share | matches advisor | past is rare; "the following methodology was used" [P18]
- Present-tense verb share | matches advisor | results and background almost all present
- Related work tense | matches advisor | "these studies typically do not vary the reference distance" [P4]
- Hedges per 1k | matches advisor | about 10 per 1k ("typically", "largely", "tends to", "somewhat")
- Subordinator-initial sentences | matches neither | roughly 1 in 8; "Since having users view videos" [P13]
- Transition-initial sentences | matches neither | roughly 7 percent; "However," "Thus," "Moreover," frequent
- "since" per 1k | matches neither | about 5 per 1k, well above both; "since the encoder only uses acknowledged frames" [P11]
- "while" per 1k | matches neither | about 1-2 per 1k, below both; "While the relationship between PSNR" [P40]
- Citation rate per 1k | matches advisor | about 6-8; "[5, 6, 7]" [P4]
- Oxford comma share | matches neither | mixed; "blurring, uneven motion, global noise, block distortion and color distortion" [P15] has none
- Spaced units per 1k | matches advisor | about 3; "4.8 Mbps", "48.06 db", "30 frames/second"
- Decimals per 1k | matches neither | about 5; "0.972", "48.06" sit between the profiles
- Descriptives | matches neither | no M or SD anywhere; raw endpoints only
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | most figure and table captions are noun phrases without final period, e.g. "Trendlines and Equations for Akiyo, Mom & Daughter, and Coastguard"
- Conclusion future work | matches student | "Future work could be to continue our current work" [P41]
- Roadmap | matches both | one semicolon-joined sentence [P6]
- Method sentence about the design | matches neither | "a series of experiments are conducted" [P39]
- Nominalizations per 1k | matches advisor | dense, roughly 45-55; "the coding efficiency degradation" [P17]

## E. If a writer with the student's habits imitated this paper
1. Past-tense results ("found", "showed"). This paper stays present: "Akiyo shows the steepest quality degradation" [P35].
2. Heavy "we" and "our". This paper uses "this paper" and "this study", with "we" about once a page: "In our study, we used the general model" [P15].
3. Too little "since". The student uses it rarely, but this paper uses it as the default causal link: "since the similarity between adjacent frames is already low" [P1].
4. Uniform Oxford commas. The paper is mixed; its list "blurring, uneven motion, global noise, block distortion and color distortion" has none [P15].
5. Adding M, SD, dz or Bonferroni. The paper reports raw PSNR and VQM endpoints and R-squared only [P35, P37].
6. Caption fragments ending with a period. Most captions here are noun phrases with no final period (Figure 5); only Table 1 and Figure 1 end with a period.
7. "we designed and executed" method sentences. This paper writes "In this study, a series of experiments are conducted" [P39] or "the following methodology was used" [P18].
8. Short 70-word paragraphs. Body paragraphs here run 120-220 words, chaining mechanism, consequence and contrast, e.g. [P17].

## F. Register and word choice
- Academic vocabulary (plain alternative in parentheses):
  - ameliorate ("reduce"): "to ameliorate the effects of loss" [P2]; detrimental ("harmful"): "Lost packets are especially detrimental to streaming video" [P2]
  - pervasiveness ("how common"): "the pervasiveness of broadband networks" [P2]; whereby ("in which"): "whereby the encoder selects one of several previous frames" [P1]
  - subsequent ("later"): "predictive encoding of subsequent frames" [P9]; reportedly ("said to be"): "the reportedly more accurate Video Quality Metric" [P5]
  - enables ("allows"): "Understanding these relationships enables further investigation" [P41]; consists of ("is made of"): "which consists of experts from ITU-T VCEG" [P29]
  - impractical ("not practical"): "often impractical" [P13]; primarily ("mainly"): "primarily used in videoconferences" [P31]
  - systematic ("careful"): "a systematic study of the effects" [P1]; adjacent ("next to"): "the similarity between adjacent frames" [P1]
  - sufficient ("enough"): "sufficient bandwidth to stream video" [P2]; approximate ("rough"): "an approximate content classification" [P24]
  - quantitatively ("measured"): "have not been quantitatively studied" [P4]
- Nominal style (verbatim): "the coding efficiency degradation" [P17]; "subjective video quality assessment" [P15]; "an objective measurement for perceived video quality" [P15]; "the similarity between adjacent frames" [P1]; "eliminates error propagation" [P11]; "the characterizations of the relationship" [P40]; "when a transmission error is observed" [P9]; "the video quality degradation" [P40]
- Plain spots: "Notice, by adopting this quality metric, 1 represents the best quality and 0 represents the worst." [P37]; "Note that Mobile has the most complex scene" (Table 3 caption); "Figure 6 shows the same trend as Figure 4" [P37]
- Verbs: (a) study or authors: provides, depicts, test, select, encode, measure, hypothesizes, use, analyze, examine. (b) data: shows, drops, degrades, determine, describe, increase, characterize. Typical quotes: provides, "This paper provides a systematic study" [P1]; depicts, "Figure 4 depicts PSNR versus reference distances" [P35]; test, "We further test the hypothesis by using VQM" [P37]; shows, "Akiyo shows the steepest quality degradation" [P35]
- One-sentence fingerprint (verbatim):
  1. "Videos with high motion do not suffer as much with higher reference distance since the similarity between adjacent frames is already low." [P1]
  2. "We take an alternative approach by changing the input video sequences." [P28]
  3. "Although these findings hold for both PSNR and VQM, the characterizations of the relationship between video quality and reference distance are different." [P40]
  4. "Our study selects a diverse yet still somewhat limited set of videos." [P41]
  5. "Notice, by adopting this quality metric, 1 represents the best quality and 0 represents the worst." [P37]
