# Voice: Survey of Objective Video Quality Measurements (C-TR-2006_06-02-survey-of-objective-video-quality-measur)
claypool_lab | 2006 | Technical Report WPI-CS-TR-06-02

Caveat: this is a short, survey-style technical report with no experiments of its own. Counts below are rough (the body is about 1,300 words and about 40 sentences, excluding references). The paper is written mostly by the thesis student ("I") rather than by Claypool ("we"), so treat it as a student-voiced lab document.

## A. Section by section

### Abstract
- Moves in order:
  - Motivation: states the thesis problem and why the metric was first chosen, then concedes its weakness ("Initially I proposed to use ... PSNR ... because of its simplicity"; "However, it is well-known that PSNR does not necessarily accurately model perceptual quality." [P1]).
  - Scope: names the survey and what it covers ("This document surveys video quality measurement approaches proposed in the recent years." [P1]).
  - Metric list: enumerates the five metrics in one sentence ("PSNR, VQM, MPQM, SSIM and NQM").
  - Purpose of comparison: "this survey compares each quality metric with PSNR to see any potential advantages" [P1].
  - Criteria preview: "This survey concludes with a comparison of these metrics in terms of computational complexity" [P1].
- Sentence shapes: 6 sentences, mostly 15-30 words. Openings: "My thesis models", "Initially I proposed", "This document surveys", "This survey provides", "In particular, this survey compares", "The video quality metrics in this survey include". Present tense for the survey itself, past for the student's earlier plan. Active voice; the actor is "I" or "this survey/document". Parentheses used for the acronym PSNR's expansion and for the criteria list. Numbers: none.
- Templates:
  - "However, it is well-known that {metric} does not necessarily accurately model {target}." (about 14 words)
  - "This document surveys {topic} proposed in the recent years." (about 11 words)

### Introduction
- absent. The abstract opens with the thesis motivation and there is no separate introduction. The first body sentence is a citation-free fragment ("correlation with subjective video quality assessment and has been adopted by ANSI ...") [P2].

### Related work (the body; sections headed by metric names)
- Moves in order: this section is the survey itself, one metric per block.
  - VQM block (about 2 paragraphs, [P2]-[P3]): standard body and origin, then a four-step pipeline list ("Calibration", "Quality Features Extraction", "Quality Parameters Calculation", "VQM Calculation") with bold-like step labels set off by bullets.
  - MPQM and CMPQM block ([P4]-[P5]): the mechanism ("It first decomposes an original sequence and a distorted version of it into perceptual channels."), then the chrominance extension, then a critique paragraph on error-sensitivity models.
  - SSIM block ([P6]-[P8]): the idea, the equation (inline, "can be calculated as:"), the window and averaging, then a one-line verdict ("More experiments are needed to improve and fully test the system." [P8]).
  - NQM block ([P9]-[P10]): the degradation model, the two sub-measures, and a one-sentence summary that a combined metric "is yet to be defined" [P10].
- Sentence shapes: open with the metric or the author ("MPQM is an objective quality metric", "A different approach for video quality assessment is presented by Zhou Wang [4]."), or with the method ("The first step is ...", "The underlying principle of the error-sensitivity approach is that ..."). Present tense for what a metric does ("VQM takes the original video and the processed video as input" [P2]; "The general model uses a linear combination of seven parameters." [P3]). Passive for who proposed it ("is presented by", "has been introduced", "are considered independent"). Authors named as "Wang", "Wolf and Pinson", "Mohammed", "VQEG" (no first names, no "et al" in text except the caption).
- Templates:
  - "{Metric} takes the original {item} and the processed {item} as input." (about 13 words)
  - "{Metric} is an objective quality metric for {domain} which incorporates {feature} as mentioned above." (about 16 words)
  - "{Metric} does not take {feature} into consideration." (about 9 words)
  - "A different approach for {task} is presented by {author} [{cite}]." (about 14 words)
  - "The idea behind this is that {claim}." (about 8 words)
- Quotes:
  - "VQM can be computed using various models based on certain optimization criteria." [P3]
  - "The widely adopted assumption of these models is that the loss of perceptual quality" [P5]
  - "Most perceptual image quality assessment approaches proposed in the literature attempt to weight different aspects of the error signal" [P5]
  - "Thus, a measurement on structural distortion should give a better correlation to the subjective impression." [P6]

### Methodology or system
- absent as a separate section. The closest is the VQM pipeline [P3], which reads like a method: four named steps, each with a one-sentence "This step ..." definition ("This step calibrates the sampled video in preparation for feature extraction."). Quote: "This step calibrates the sampled video in preparation for feature extraction." [P3]. Tense is present throughout; no "we" or "I" at all in the method description.
- Template: "This step {verb}s the {object} in preparation for {next step}." (about 11 words)

### Results or analysis
- Moves in order:
  - Cited evidence for a metric: "Figure 1 illustrates a summary of the test results from eleven experiments during 1992-1999 that were performed by Wolf and Pinson." [P3]
  - Quantified claim: "The results show a high correlation coefficient of 0.95 between subjective tests and the VQM general model (VQMG)." [P3]
  - Weak or mixed evidence: "MPQM is known to give good correlation with subjective tests for some material but give bad results for other according to studies conducted by Mohammed [3]." [P5]
  - SSIM evidence with a figure pointer: "According to tests made by Wang the correlation between SSIM and subjective impression are good as shown in figure 2." [P8]
- Sentence shapes: "The results show ...", "According to tests made by {author} ...", "{Figure} illustrates ...". Past tense only for the external tests ("were performed", "showed"). Hedges are weak here ("is known to", "good correlation"). Results are reported in prose with few numbers.
- Templates:
  - "{Figure} illustrates a summary of the test results from {n} experiments during {years} that were performed by {author}." (about 19 words)
  - "The results show a high correlation coefficient of {value} between {measure} and {metric}." (about 15 words)
  - "According to tests made by {author} the correlation between {metric} and {measure} is good as shown in figure {n}." (about 20 words)

### Discussion
- Moves in order: this is where the paper argues for its choice (in P12, the last body paragraph).
  - Comparison verdict: "From this table it can be seen that if only one evaluation method is used the VQM or the SSIM give the most reliable result." [P12] (The table is not in the extracted text; it is referred to only as "the table above".)
  - Cost caveat: "However the computational complexities of these two methods make them difficult to apply to real-time applications" [P12]
  - Gap caveat: "Moreover, the test results for SSIM are based on still images yet the performance of this metric on the video sequence remains unknown." [P12]
  - Prior-result claim: "the previous published test results (e.g., [8], [9]) showed that the performance of most objective video quality models are statistically equivalent" [P12]
  - Explanation: "This may explain why PSNR is still the most commonly used metric in literature." [P12]
  - Decision: "For this reason, I will still use PSNR as a baseline video quality metric for my models." [P12]
  - Hypothesis: "My hypothesis is that the relationships uncovered by the models using PSNR would be approximately equivalent to those revealed by the models using VQM." [P12]
- Sentence shapes: connective-led (however, moreover, furthermore, for this reason, this may explain why) with first-person decisions. Hedges: "may explain", "approximately", "not necessarily". Tense: present for the state of the field ("PSNR is still being widely used"), past for prior studies ("showed").
- Templates:
  - "For this reason, I will still use {baseline} as a baseline {metric} for my models." (about 17 words)
  - "My hypothesis is that the relationships uncovered by the models using {A} would be approximately equivalent to those revealed by {B}." (about 23 words)

### Limitations
- absent as a heading. Limits appear inside the discussion and the SSIM block: "More experiments are needed to improve and fully test the system." [P8]; "the test results for SSIM are based on still images" [P12]. Both use passive or impersonal forms with no first-person hedge.

### Conclusion and future work
- Moves in order: a gap statement and a plan.
  - Gap statement: "A quality metric based on the two measures (NQM and DM) is yet to be defined." [P10] (one-sentence paragraph)
  - Plan: "However, I will extend our models to incorporate VQM." [P12] (the text reads "I will extend our models to incorporate VQM.")
- Templates:
  - "A {metric} based on {components} is yet to be defined." (about 11 words)
  - "I will extend our {models} to incorporate {metric}." (about 9 words)

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Name the figure and what it shows: "Figure 1 illustrates a summary of the test results from eleven experiments during 1992-1999 that were performed by Wolf and Pinson." [P3]
  2. Give the headline number in the next sentence: "The results show a high correlation coefficient of 0.95 between subjective tests and the VQM general model (VQMG)." [P3]
  3. Caption follows as a noun-phrase fragment: "Clip subjective quality vs. clip VQMG (Wolf et al, 2002)."
  - Second example: the SSIM figure is pointed to after the claim, not before it: "the correlation between SSIM and subjective impression are good as shown in figure 2." [P8]. Figure label is lowercase in the text and capitalised in the caption ("Figure 2. Correlation between SSIM and MOS subjective impression."). Inconsistent, so do not copy either form exactly.
- Formats for statistics and numbers (each quoted once):
  - Correlation as a decimal with a leading zero and no symbol: "a high correlation coefficient of 0.95" [P3]
  - Bounded range given in words: "The value of SSIM is between -1 and 1" [P7]
  - Scale range with a parenthetical label: "scaled from 1 to 5 (from bad to excellent)" [P4]
  - Year range hyphenated, no spaces: "during 1992-1999" [P3]
  - Window size with a lowercase x and no space: "a sliding window with 11 x11 circular-symmetric Gaussian weighting function" [P7]
  - Numbered list in parentheses: "(1) Television (2) Videoconferencing (3) General (4) Developer (5) PSNR" [P3]
  - Counts of parameters spelled out in words: "The general model uses a linear combination of seven parameters." [P3]
- Tense, person and hedging in results: the survey reports other people's results in past tense ("were performed", "showed"). Hedges are light ("is known to", "according to", "approximately" only once, in the hypothesis). First person appears only for decisions, never for results. Before a number, the paper names the source ("according to studies conducted by Mohammed [3]"); after a number, it gives an interpretation in one clause.
- Number load: values live almost entirely in prose. There are no results tables in the text (the one referred to as "the table above" is missing from the extraction), and only two figures are cited. A typical results sentence carries 1 to 2 numbers; the densest prose sentence is the VQM parameter breakdown, with counts spelled out: "Four parameters are based on features extracted from spatial gradients of the Y luminance component" [P3]. Rough count: about 2 to 3 numbers per 100 words in the body, most of them model counts or citation numbers.

## C. Characteristic words
Non-topic words and phrases, most characteristic first. Examples are verbatim.
1. "However," / "However the": opening contrast, with and without comma. "However, it is well-known that PSNR does not necessarily accurately model perceptual quality." [P1]
2. "Moreover,": "Moreover, the test results for SSIM are based on still images" [P12]
3. "Furthermore,": "Furthermore, the previous published test results" [P12]
4. "In particular,": "In particular, this survey compares each quality metric with PSNR" [P1]
5. "In other words,": "In other words, every single pixel error contributes to the decrease of the PSNR" [P4]
6. "Thus,": "Thus, a measurement on structural distortion should give a better correlation" [P6]
7. "Finally,": "Finally, the data is pooled over all the channels" [P4]
8. "Although": "Although this bottom-up approach to the problem has found nearly universal acceptance" [P5]
9. "For this reason,": "For this reason, I will still use PSNR as a baseline video quality metric" [P12]
10. "This may explain why": "This may explain why PSNR is still the most commonly used metric" [P12]
11. "it is important to recognize": "it is important to recognize its limitations" [P5]
12. "it can be seen that": "From this table it can be seen that" [P12]
13. "is known to": "MPQM is known to give good correlation with subjective tests" [P5]
14. "according to": "according to studies conducted by Mohammed [3]" [P5]
15. "is presented by": "A different approach for video quality assessment is presented by Zhou Wang [4]." [P6]
16. "approximately": "would be approximately equivalent to those revealed by the models using VQM" [P12]
17. "decoupled into": "are decoupled into two quality measures" [P9]
18. "attempt to": "attempt to weight different aspects of the error signal" [P5]
19. "is yet to be": "A quality metric based on the two measures (NQM and DM) is yet to be defined." [P10]
20. "still": "PSNR is still being widely used in literature." [P12]

## D. Against the reference profiles
- Mean sentence length | neither | about 20-25 words on average; long sentences in the MPQM block (for example "The widely adopted assumption of these models is that the loss of perceptual quality is directly related to the visibility of the error signal." [P5], 24 words). Closer to advisor's 22.8 than student's 21.3, but rough.
- Short sentences (share) | matches student | about 5 of about 40 sentences are 10 words or fewer (for example "PSNR is still being widely used in literature." [P12]), roughly 12%, which sits nearer the student's 13.6% than the advisor's 8.4%. Rough.
- One-sentence paragraphs | matches advisor | one clear case of about 9 body paragraphs ("A quality metric based on the two measures (NQM and DM) is yet to be defined." [P10]), about 11%, against 20% and 24% for the references. Rough; the sample is tiny.
- "we" per 1k words | matches neither | zero "we" in the body. The paper is first person singular ("I proposed", "I will still use").
- "our" per 1k words | matches neither | about 2 per 1k ("our analytical models" [P1]; "I will extend our models" [P12]), below both 3.98 and 5.07.
- Past-tense verb share | matches neither | past tense is used mainly for cited tests and the author's own earlier plan; present is dominant. Not counted exactly.
- Present-tense verb share | matches advisor | method and metric descriptions run in present tense throughout the body (for example "VQM takes the original video" [P2], "The general model uses" [P3]). Rough.
- Related work tense | matches student | prior results are reported in past ("the previous published test results (e.g., [8], [9]) showed that" [P12]; "were performed by Wolf and Pinson" [P3]), while the metrics themselves are described in present. Mixed; the cited-results half matches the student row.
- Own earlier work | matches neither | the student's own earlier plan is given in first person active ("Initially I proposed to use Peak-Signal-to-Noise-Ratio (PSNR)" [P1]). Neither third person nor passive.
- Hedges per 1k | matches neither | about 4 per 1k ("may explain", "not necessarily", "approximately", "should give", "is known to"), below both 9.6 and 12.0.
- Subordinator-initial sentences | matches advisor | about 2 of about 40 sentences ("Although this bottom-up approach ..." [P5]; "If you let x = ..." [P6]), about 5%, close to the advisor's 5.1%.
- Transition-initial sentences | matches neither | about 9 to 10 of about 40 sentences (for example "However,", "In other words,", "Finally,", "Thus,", "Moreover,", "Furthermore,", "For this reason,"), about 20-25%, well above both 2.6% and 4.4%.
- "since" per 1k | matches student | zero uses in the body; the student reference is 0.15 and the advisor's is 1.04.
- "while" per 1k | matches neither | zero uses; both references are above 2 per 1k.
- Citation rate per 1k | matches neither | about 7 per 1k in the body (for example "[4]", "[5][6]", "[8], [9]", "[3]"), between the references' 4.7 and 6.2; rough.
- Oxford comma share | matches neither | about 2 of 4 serial lists in the text take the comma ("spatial, temporal, and chrominance" [P3]; "computational complexity, correlation ..., and accessibility" [P1]), while "PSNR, VQM, MPQM, SSIM and NQM" [P1] and "spatial frequency, orientation and temporal frequency" [P4] do not. About 50%.
- Decimals per 1k | matches neither | one decimal in the body ("0.95" [P3]), under 1 per 1k, below both 3.7 and 5.9.
- Caption style | matches student | "Figure 1. Clip subjective quality vs. clip VQMG (Wolf et al, 2002)." and "Figure 2. Correlation between SSIM and MOS subjective impression." are fragments with final periods; neither is a 2-9-word noun phrase without a period.
- Definition before use | matches neither | SSIM is defined inside the body text as a formula lead-in, not in a separate sentence before a figure paragraph. MPQM and VQM are never expanded in the text (the VQM expansion is missing from [P2]).
- Conclusion future work | matches neither | "I will extend our models to incorporate VQM." [P12] (first person singular), "More experiments are needed ..." [P8] (passive). No "Our future work is" and no "Other future work could".
- Numbers per 100 words | matches neither | about 2 to 3 per 100 words, below both 3.1 and 3.7.

## E. If a writer with the student's habits imitated this paper
1. Would write "we" throughout. This paper uses "I" for its own decisions and no "we" at all ("For this reason, I will still use PSNR as a baseline video quality metric for my models." [P12]). A student-voiced imitation should keep the singular "I" for the thesis-level decision and avoid "we" in the survey body.
2. Would use past tense for every metric description. This paper describes each metric in present tense ("VQM takes the original video ..." [P2]; "MPQM is an objective quality metric ..." [P4]) and reserves past for the cited tests only ("showed", "were performed").
3. Would tag each survey paragraph with a sentence-initial "First," or "Second,". This paper signals order with step labels and bullets in the VQM section and with "Finally" once in P4, and does not build paragraph-wide "First ... Second ..." chains.
4. Would load sentences with many transitions. This paper uses a connective in roughly a quarter of its sentences but places them to contrast a claim ("However, it is well-known ...") and then concede it ("PSNR does not necessarily accurately model perceptual quality"), not as a string of additive links.
5. Would write results as "The results show that ..." followed by an unexplained figure. This paper names the figure first ("Figure 1 illustrates a summary of the test results from eleven experiments"), gives the number second, and ends with a critique ("but give bad results for other"), keeping the claim and the caveat in the same paragraph.
6. Would put numbers and units in the body as digits ("25 ms", "3 seconds"). This paper spells out small counts ("eleven experiments", "seven parameters", "nine spatial and one temporal filter") and uses digits only for values that carry meaning ("0.95", "1 to 5", "1992-1999", "11 x11").
7. Would write "Future work could ..." or "Our future work is to ..." at the end of a section. This paper ends with a gap statement ("is yet to be defined" [P10]) and a plain plan ("I will extend our models to incorporate VQM." [P12]), with no future-work heading and no "could".
8. Would cite with "et al" and first names in the reference style of a student paper. This paper names authors by surname in the text ("Wolf and Pinson", "Wang", "Mohammed") and uses bracketed numbers ("[4]", "[8], [9]"), with an unusual "(e.g., [8], [9])" inside a sentence.

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists):
  1. "accounts for the fact that": "accounts for the fact that a signal is detected by the eye" [P4] (plainer: "explains")
  2. "decoupled into": "are decoupled into two quality measures" [P9] (plainer: "split into")
  3. "uncovered by": "relationships uncovered by the models using PSNR" [P12] (plainer: "found by")
  4. "incorporates": "which incorporates two human vision characteristics" [P4] (plainer: "includes")
  5. "decomposes": "It first decomposes an original sequence" [P4] (plainer: "splits")
  6. "calibrates": "This step calibrates the sampled video" [P3] (plainer: "adjusts")
  7. "pooled over": "the data is pooled over all the channels" [P4] (plainer: "combined across")
  8. "gets the best value": "gets the best value of 1" [P7] (plainer: "reaches")
  9. "statistically equivalent": "statistically equivalent to root mean squared error" [P12] (plainer: "about the same as")
  10. "attempt to weight": "attempt to weight different aspects of the error signal" [P5] (plainer: "try to adjust")
  11. "computational complexities": "computational complexities of these two methods" [P12] (plainer: "costs")
  12. "it is well-known that": "it is well-known that PSNR does not necessarily" [P1] (plainer: "it is widely known")
  13. "it is important to recognize": "it is important to recognize its limitations" [P5] (plainer: "note its limits")
  14. "found nearly universal acceptance": "has found nearly universal acceptance" [P5] (plainer: "is widely accepted")
  15. "is yet to be": "is yet to be defined" [P10] (plainer: "is not defined yet")
- Nominal style (noun-heavy, nominalizations verbatim):
  1. "video quality measurement approaches" [P1]
  2. "subjective video quality assessment" [P2]
  3. "Most perceptual image quality assessment approaches" [P5]
  4. "the visibility of the error signal" [P5]
  5. "computational complexities of these two methods" [P12]
  6. "a high correlation coefficient of 0.95" [P3]
  7. "structural distortion measurement" [P6]
  8. "nearly universal acceptance" [P5]
- Plain spots (deliberately plain or conversational):
  1. "PSNR is still being widely used in literature." [P12]
  2. "More experiments are needed to improve and fully test the system." [P8]
  3. "I will extend our models to incorporate VQM." [P12]
- Verbs:
  - What the study or authors do: surveys, compares, proposes, incorporates, decomposes, calibrates, extracts, models, presents, illustrates.
  - What the data show: show, showed, give, gets, remains (unknown), can be seen, explain (the cause).
  - Four most typical with one quote each:
    - surveys: "This document surveys video quality measurement approaches proposed in the recent years." [P1]
    - illustrates: "Figure 1 illustrates a summary of the test results from eleven experiments" [P3]
    - show: "The results show a high correlation coefficient of 0.95" [P3]
    - showed: "the previous published test results (e.g., [8], [9]) showed that" [P12]
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "However, it is well-known that PSNR does not necessarily accurately model perceptual quality." [P1]
  2. "For this reason, I will still use PSNR as a baseline video quality metric for my models." [P12]
  3. "The widely adopted assumption of these models is that the loss of perceptual quality is directly related to the visibility of the error signal." [P5]
  4. "Although this bottom-up approach to the problem has found nearly universal acceptance, it is important to recognize its limitations." [P5]
  5. "Quite a few alternative models have been proposed but none of them have been commonly accepted." [P12]
