# Voice: Adjusting Forward Error Correction with Temporal Scaling for TCP-Friendly Streaming MPEG (C-Jour-2005_adaptive-fec-tomccap)
claypool_lab | 2005 | ACM Transactions on Multimedia Computing, Communications, and Applications (TOMCCAP)

Scope note: the extracted text has no abstract. Caption paragraphs are unnumbered and cited as [caption]. Counts are rough, from a close read, and marked "about".

## A. Section by section

### Abstract
- absent (no abstract in the extracted text).

### Introduction (Front, P1-P11)
- Context: growth of users and streaming traffic, and the risk of congestion [P1].
- Problem: streaming should be TCP-Friendly, with a cited protocol list [P3].
- Existing responses: media scaling and temporal scaling, plus ECN's uncertain future [P4].
- Gap: FEC costs bandwidth, and retransmission is impractical at high round-trip times [P6].
- Positioning against prior work, with the new model's advance stated in a "Compared to" sentence [P8].
- Contributions in prose: "First, ... Second, ..." [P8].
- Metric choice and scope exclusion (PSNR and VQM out of scope) [P9].
- Preview of results and a summary claim [P10].
- Roadmap as one sentence with semicolon-joined section clauses [P11].
- Sentence shapes: opens with context or a cited subject. Examples: "As the number of active Internet users continues to grow ..." [P1]; "While streaming flows have traditionally selected UDP over TCP [...]" [P3]; "Although TCP can successfully recover from packet losses ..." [P6]. Present tense for general claims, past for own prior work ("Previously, we derived ..." [P8]). Long sentences (about 25-35 words) are common. Parentheses carry acronyms and asides.
- Templates:
  - "As the number of {users} continues to grow, the {quantity} is increasing quickly."
  - "Compared to {prior work}, our previous model {advance}."
  - "{Approach} can {benefit}, but {cost}."
  - "This suggests utilizing {alternative}, such as {technique}, in conjunction with {protocol}."
  - "The remainder of the paper is organized as follows: Section {n} {does X}; Section {m} {does Y}."
- Quotes:
  - "the volume of data traversing the Internet is increasing quickly" [P1]
  - "This makes retransmissions impractical for these multimedia applications" [P6]
  - "Compared to our previous work [Wu et al. 2003a], this paper adds two important contributions." [P8]
  - "The remainder of the paper is organized as follows" [P11]

### Related work (Section 2 "Background", P12-P19; prior-work lines in P3, P7, P8)
- Purpose statement for the section: "This section provides background and clarifies terminology ..." [P12].
- Define TCP-Friendliness, then give a cited equation with a symbol key [P14-P15].
- Define FEC at packet level, with a cited speed claim [P17].
- Model assumption and forward pointer to the later evaluation [P18-P19].
- Sentence shapes: a citation is the subject. "[Padhye et al. 1998] analytically derived ..." [P14] uses past. "[Rizzo 1997] shows software FEC can be done ..." [P17] uses present. Symbols follow in a "where" clause. "Thus, equation 1 provides an upper bound" [P15].
- Templates:
  - "{Cited author} analytically derived the following equation for {quantity}:"
  - "{Cited author} shows that {method} can be done in {condition}."
  - "Since {model} ignores {effect}, we evaluate the impact of this simplifying assumption in Section {n}."
  - "{Term} is considered {definition} if {condition}."
- Quotes:
  - "analytically derived the following equation for TCP throughput" [P14]
  - "[Rizzo 1997] shows software FEC can be done in real-time" [P17]
  - "Since Equation 2 ignores the bursty nature of Internet packet losses, we evaluate the impact" [P19]

### Methodology: analytic model and experiment design (P30-P65; P58-P65 set up the experiments)
- Roadmap of the model, one long sentence with "First ... Next ... Lastly" [P30].
- Parameters listed as "SYMBOL: definition" pairs in one paragraph [P32].
- Assumptions stated as a plain list of what the protocol and application supply [P33].
- Equations introduced with "the following equation provides ..." then a "where" paragraph [P35-P36].
- Optimization claim with a feasibility check and timing in the same paragraph [P57].
- Experiment design: schemes described one at a time in a numbered list, each with a one-line rationale [P68-P69].
- Program logic described procedurally, step by step [P64].
- Sentence shapes: "we" for design choices ("Using the formulas in Section 3, we built ..." [P63]). Passive for system design ("simulation experiments are designed that explore ..." [P10]). Parameters inline in parentheses, e.g. GOP(3,8). Present for the model, past for built code.
- Templates:
  - "Given {inputs}, the following equation provides the {quantity} for each {unit}."
  - "Let {symbol} represent the number of {unit} in a {unit}."
  - "{Scheme} has the advantage of {benefit}, but has the disadvantage of {cost}."
  - "This adds approximately {n}% overhead for each type of frame, which is typical for many {approaches}."
  - "{Method} is feasible for most {setting}."
- Quotes:
  - "Let NP represent the number of P frames in a GOP" [P24]
  - "This mechanism has the advantage of being resilient to specific packet loss" [P60]
  - "Unfortunately, finding a closed form solution for the non-linear function R is difficult" [P57]
  - "Using the formulas in Section 3, we built a function, frameRate()" [P63]

### Results / analysis (P66-P77 analytic; P78-P99 simulation; figure captions)
- Opening summary of what the subsection covers [P66].
- Numbered schemes with a rationale for each [P68].
- Figure reading: axes first, then the winner with numbers, then the exceptions [P71].
- Mechanism for an unexpected result, with a "because" clause [P72-P73].
- Summary across figures: fixed schemes work only "for specific" conditions [P74].
- Table reading: symbol meanings, then the trend as p rises, then a comparison [P76].
- Caveat and future work at the end of the subsection [P77].
- Simulation setup as a numbered list of assumptions, each with a section pointer [P80-P81].
- Error tests as a numbered list of three cases [P84].
- Caption-level claims ("This provides further evidence ...") [caption].
- Sentence shapes: results in present ("adjusted FEC provides the highest playable frame rate ..." [P71]; "FEC(4/2/1) does worse ..." [P72]). Methods in past ("we selected", "we simulated", "we measured" [P91-P95]). Sentences that open with "In Figure N," or "For example," are common.
- Templates:
  - "Figure {n} depicts the playable frame rates for {schemes} along with {model estimate}."
  - "{Scheme} provides the highest playable frame rate under all {conditions}."
  - "{Scheme} does worse with {condition} than {baseline}."
  - "This happens because {reason}, which is a larger fraction of overhead for {case}."
  - "This suggests using {model} to determine {choice} can be effective in practice."
- Quotes:
  - "adjusted FEC provides the highest playable frame rate under all network and video conditions" [P71]
  - "FEC(4/2/1) does worse with playable frames below the non-FEC scheme" [P72]
  - "This suggests using our model to determine proper FEC and temporal scaling" [caption]
  - "we selected a trace from [Chung et al. 2003]" [P91]

### Discussion (no heading; practical issues in P97 and P100-P103)
- Recommendation that follows from a figure pair: "Based on the observation from Figure 7 and Figure 8, ... we suggest ..." [P97].
- Three practical issues labelled a), b), c), each with a fix [P100-P103].
- Cites prior results to bound a parameter [P102].
- Estimator design with a tolerance claim and a hedge ("would lead one to believe") [P103].
- Sentence shapes: conditional openers ("If the network and MPEG parameters are known in advance, ..." [P103]). Modal "should" in recommendations.
- Templates:
  - "If {condition}, a {system} can use {model} to pre-compute {output} for {typical cases}."
  - "These previous results consistently suggest {n} guidelines."
  - "While {estimators} are likely to introduce {error}, all the experiments in this section indicate that {claim}."
- Quotes:
  - "If our model is to be used for interactive video, there are three practical issues that need to be addressed" [P100]
  - "These previous results consistently suggest two guidelines" [P102]
  - "all the experiments in this section indicate that using the analytic model" [P103]

### Limitations (no heading; inline in P77, P78, P86, P90, P93)
- Admits the simplified environment and lists what real traffic changes [P78].
- States the model's own assumption and its effect on bursty loss [P86].
- Counters an assumption with "In reality, ..." [P93].
- Ends with a future-work pointer [P77].
- Sentence shapes: "However, in practice, ..." [P78]; "Our analytical model assumes ..." [P90]. Modal "may" carries most of the hedging.
- Templates:
  - "This simplified environment allowed us to clearly illustrate the effects of {factor}."
  - "However, in practice, {quantity} change over the course of {unit}."
  - "Note, the {patterns} may result in a variable {measure} when measured over one {unit}."
- Quotes:
  - "However, in practice, MPEG video frame sizes change over the course of a video" [P78]
  - "Our analytical model assumes fixed round-trip times (RTTs) for the entire flow" [P90]
  - "may result in a variable playable frame rate when measured over one GOP" [P77]

### Conclusion and future work (P104-P106)
- Restates the contribution: "This paper proposes ..." [P104].
- Summarizes support with "always achieves" and "provides a higher" comparisons [P105].
- Future work as three moves: "Ongoing work includes ...", "This will allow us to ...", "Other potential areas of future work include ..." [P106].
- Cites the group's own earlier work in third person: "Previous work demonstrates ... [Tripathi and Claypool 2002]" [P106].
- Sentence shapes: present tense, "This paper" as subject, "our model" as object.
- Templates:
  - "This paper proposes {model} that captures {relation} between {units}."
  - "{Result} always achieves a higher {measure} than {baseline}."
  - "Ongoing work includes implementation of {system} that includes our model."
  - "Other potential areas of future work include extending our model to {task}."
- Quotes:
  - "This paper proposes an analytic model for a TCP-Friendly MPEG stream" [P104]
  - "The Adjusted FEC mechanism always achieves a higher playable frame rate than MPEG video without FEC" [P105]
  - "Other potential areas of future work include extending our model to analyze other types of media repair" [P106]

## B. Results reporting
- Bring-in: a sentence names the figure, gives a verb ("depicts", "presents", "focuses on") and what is plotted. Example 1: "Figure 2 depicts the playable frame rates for each of the four schemes." [P71]. Example 2: "Figure 9 presents the playable frame rates for the simulations along with the playable frame rates estimated by our model." [caption]
- Reading steps, in order: (1) name the figure; (2) give the axes, e.g. "For all figures, the x-axes are the packet loss probabilities, and the y-axes are the playable frame rates." [P71]; (3) name the winner with a number; (4) explain a surprise with a cause; (5) close with a one-line verdict ("This provides further evidence that the model can be used in practice." [caption]).
- Formats, each quoted once:
  - words with unit: "1.8 frames per second" ("within 1.8 frame per second of model estimates" [P103])
  - spaced abbreviation: "takes about 30 ms on a P-3 800 MHz" [P57]
  - spelled-out time: "introduces an additional delay of only 66 milliseconds" [P23]
  - percent, no space: "higher than the predicted loss rate by 0.6%" [P84]
  - slash tuples: "Fixed FEC (4/2/1)" [P68]
  - GOP notation: "GOP(3,8) indicates the GOP pattern" [P24]
  - pattern strings: "‘I--P--P--P--’" [P27]
- No p-values, confidence intervals, means with SDs, or effect sizes appear.
- Tense, person, hedging: figures in present; authors' actions in past ("we simulated"); "we" when the authors make a choice. Hedges: "suggests", "appears", "may", "slightly", "marginally", "roughly", "somewhat". Before a number, the paper states a verdict ("substantial", "almost doubling"). After a number, it gives a reason or a range.
- Densest prose sentence (P71), fragment of 20 words: "almost doubling the frame rate at 1% loss, and still surpassing the minimum 2 frames per second at 4% loss". It carries four numbers.
- Number load: values sit in tables (III-V) for parameters and in figures for curves. In prose, a typical results sentence carries 2-3 numbers. Rough density is about 5 numbers per 100 words in Sections 4-5, above the reference profiles.

## C. Characteristic words
1. since (causal lead-in): "Since each P frame depends upon the previous P frame or I frame" [P29]
2. while (contrast or coordination): "while a congested router can only randomly drop packets" [P4]
3. thus (inference): "Thus, equation 1 provides an upper bound, T" [P15]
4. however (contrast): "However, this added delay can be controlled" [P23]
5. moreover (addition): "Moreover, while maximum network packet sizes are often fixed" [P78]
6. in practice (reality check): "in practice, interframe dependencies convert a 3% packet loss rate" [P5]
7. note, (plain aside): "Note, this is much less than the real-time playout of 400 ms" [P57]
8. unfortunately (concession): "Unfortunately, finding a closed form solution" [P57]
9. in general (summary): "In general, MPEG video with adjusted FEC must discard slightly more frames" [P76]
10. approximately (hedged number): "the data rate can be approximately halved" [P26]
11. somewhat (hedge): "the best use of FEC is somewhat non-intuitive" [caption]
12. slightly (hedge): "has a slightly higher playable frame rate" [caption]
13. roughly (hedge): "roughly represents the relative importance of the I, P and B frames" [P68]
14. quite (intensifier): "the benefits are quite marginal" [P24]
15. substantial (verdict word): "the benefits of adjusted FEC over non-FEC are substantial" [P71]
16. remainder (roadmap): "The remainder of the paper is organized as follows" [P11]
17. would lead one to believe (hedged inference): "would lead one to believe that an estimator based on a weighted moving average" [P103]
18. lend credence to (verdict): "to lend credence to using the enhanced model" [P10]
19. the belief is that (framing): "the belief is that router Active Queue Management techniques" [P3]
20. has the advantage of (trade-off frame): "The MPEG video without FEC has the advantage of not adding overhead" [P59]

## D. Against the reference profiles
Mean sentence length | skipped (not measured) | none
Paragraph | matches neither | paragraphs run long, about 100-180 words (P9, P10, P57), against the 70-word reference
One-sentence paragraphs | matches neither | rough: about 5 of 106 numbered blocks, most of them headings or fragments
"we" per 1k | matches neither | about 12 per 1k, above both profiles (rough)
"our" per 1k | matches neither | about 10 per 1k, above both profiles (rough); "our earlier model did not account for temporal scaling" [P8]
Related work tense | matches advisor (weak, mixed) | present "[Rizzo 1997] shows ..." [P17] and "indicates" [P6]; past "analytically derived" [P14]
Own earlier work | matches neither (mixed) | first person "Previously, we derived an analytic model" [P8]; third person "Previous work demonstrates ... [Tripathi and Claypool 2002]" [P106]
Hedges per 1k | matches student (rough) | about 9-10 per 1k: "may", "appears", "roughly", "slightly"
Subordinator-initial sentences | matches neither | "Since", "While", "Although" and "If" open about 10% of sentences (rough), above both profiles
Transition-initial sentences | matches neither | "Thus", "However", "Moreover" open about 12% of sentences (rough), above both profiles
"since" per 1k | matches advisor | about 12 uses, roughly 1.5-2 per 1k, against 1.04 (advisor) and 0.15 (student); "Since Equation 2 ignores" [P19]
"while" per 1k | matches neither | about 10 uses, roughly 1.4 per 1k, below both profiles
Citation rate per 1k | matches neither | over 100 bracketed citations in about 7k words, roughly 15 per 1k, far above both
Oxford comma share | matches neither (mixed) | "bursty packet losses, variable round-trip times, and variable MPEG frame sizes" [P105] against "loss rates, round-trip times and packet sizes" [P33]
Spaced units ("25 ms") per 1k | matches advisor | "takes about 30 ms" [P57]; "the round-trip time used is 50 ms" [P82]; few instances
"ms" / "milliseconds" per 1k | matches advisor (rough) | both about 0.5 per 1k, a near-even split
Decimals per 1k | matches neither | about 2 per 1k, below both profiles: "less than 0.5 frame per second" [caption]
Person noun | matches advisor (weak) | "active Internet users" [P1]; "conduct users studies" [P106]; no "players"
Effect sizes | matches advisor | no effect sizes or p-values anywhere in the text
Caption style | matches advisor | "Fig. 2. Comparison of Playable Frame Rates" [caption], a noun phrase with no final period
Definition before use | matches advisor | separate definition sentence: "Let NP represent the number of P frames in a GOP" [P24]
Conclusion future work | matches advisor | "Our future work is to incorporate the impact of variance in frame rates" [P77]; "Other potential areas of future work include" [P106]
Roadmap | matches both | one sentence, semicolon-joined: "Section 2 provides background knowledge ...; Section 3 introduces ..." [P11]
Method sentence about the design | matches neither | "simulation experiments are designed that explore the effectiveness of using our model" [P10]; "we built a function, frameRate()" [P63]
Nominalizations per 1k | matches advisor (rough) | about 50 per 1k: "the probability of successful transmission" [P35]
Numbers per 100 words | matches neither | about 5 per 100 words in Sections 4-5 (rough), above both profiles

## E. If a writer with the student's habits imitated this paper
1. Would write "players" for the population. This paper uses "users" ("active Internet users" [P1]).
2. Would keep "since" rare (about 0.15 per 1k). This paper opens about a dozen sentences with "Since", e.g. "Since each P frame depends upon the previous P frame or I frame" [P29].
3. Would describe their own earlier model in the passive or third person. This paper uses "Previously, we derived an analytic model" [P8].
4. Would cite sparsely. This paper packs lists of 3-5 citations into one clause, e.g. "[Bolot et al. 1999; Nguyen and Zakhor 2002; Padhye et al. 2000; Park and Wang 1999]" [P6].
5. Would report a figure as "shows" plus a verdict. This paper gives axes, the winner with numbers, then the cause of any exception [P71-P73].
6. Would write dense decimals and spaced units throughout. This paper uses few decimals and mixes "30 ms" with "66 milliseconds".
7. Would use the Oxford comma everywhere. This paper drops it in some lists ("round-trip times and packet sizes" [P33]) and keeps it in others [P105].
8. Would write captions as full sentences with final periods. This paper's captions are short noun phrases with no final period ("Fig. 2. Comparison of Playable Frame Rates").

## F. Register and word choice
Academic vocabulary (formal word in place of a plainer one):
1. exhaustively search (for "search every"): "exhaustively search all possible combinations of FEC" [P9]
2. beyond the scope of (for "out of scope"): "are beyond the scope of this work" [P9]
3. marginal (for "small"): "the benefits are quite marginal" [P24]
4. lend credence to (for "support"): "to lend credence to using the enhanced model" [P10]
5. resilient to (for "robust to"): "being resilient to specific packet loss" [P60]
6. insulate (for "protect"): "insulate video applications from degraded quality" [P6]
7. impractical (for "not practical"): "This makes retransmissions impractical" [P6]
8. characterizes (for "describes"): "The enhanced model characterizes the performance" [P9]
9. feasible (for "possible"): "making the determination of optimal choices for adaptive FEC feasible" [P9]
10. cannot afford to (for "can't use"): "cannot afford to use retransmission mechanisms" [P6]
11. convert ... into (for "turn into"): "convert a 3% packet loss rate into a 30% frame loss rate" [P5]
12. non-intuitive (for "counterintuitive"): "the best use of FEC is somewhat non-intuitive" [caption]
13. sub-optimal (for "less than optimal"): "a slightly sub-optimal use of FEC" [caption]
14. effectively bounded (for "limited"): "the GOP length can be effectively bounded" [P102]
15. Preliminary investigations (for "early tests"): "Preliminary investigations with non-optimized code show" [P57]

Nominal style (noun-heavy nominalizations, verbatim):
1. "the availability of an estimate of the current packet loss rate" [P7]
2. "the probability of successful transmission" [P35]
3. "the decodability of all subsequent frames in the GOP" [P43]
4. "can result in propagation of errors" [P24]
5. "the effectiveness of using our model within a streaming protocol" [P79]
6. "the determination of optimal choices" [P9]
7. "the two main optimizations afforded by our model" [P9]
8. "the distribution of redundant FEC packets" [P35]

Plain spots:
1. "Note, smooth data rates are much easier for networks to manage than bursty data rates." [P96]
2. "FEC(4/2/1) does worse with playable frames below the non-FEC scheme." [P72]
3. "Surprisingly, the variable RTT curve has a slightly higher playable frame rate" [caption]

Verbs:
(a) What the study or authors do: use(d), assume(s), derive(d), build/built, select(ed), simulate(d), measure(d), present(s), propose(s), explore.
Four most typical:
- "we assume an AFEC (Adaptable FEC) component within the streaming application" [P33]
- "we selected a trace from [Chung et al. 2003]" [P91]
- "we built a function, frameRate()" [P63]
- "This paper proposes an analytic model for a TCP-Friendly MPEG stream" [P104]
(b) What the data show: show(s), suggest(s), indicate(s), demonstrate(s), imply/implies, yield(s), provide(s), depict(s), lend credence.
Four most typical:
- "These simulated results imply that the analytic model does a good job" [P10]
- "The experimental results demonstrate that even with 100% error" [P10]
- "This suggests using our model to determine proper FEC" [caption]
- "Figure 2 depicts the playable frame rates for each of the four schemes" [P71]

One-sentence fingerprint (verbatim, 25 words or fewer):
1. "Since Equation 2 ignores the bursty nature of Internet packet losses, we evaluate the impact of this simplifying assumption in Section 5." [P19]
2. "Note, smooth data rates are much easier for networks to manage than bursty data rates." [P96]
3. "This implies that I frames are more important than P frames, and P frames are more important than B frames." [P21]
4. "Unfortunately, finding a closed form solution for the non-linear function R is difficult due to the many saddle points." [P57]
5. "Thus, equation 1 provides an upper bound, T, for the TCP-Friendly sending rate." [P15]
