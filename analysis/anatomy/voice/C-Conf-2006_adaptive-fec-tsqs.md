# Voice: On Combining Temporal Scaling and Quality Scaling for Streaming MPEG (C-Conf-2006_adaptive-fec-tsqs)
claypool_lab | 2006 | NOSSDAV (16th ACM International Workshop on Network and Operating Systems Support for Digital Audio and Video)

## A. Section by section

### abstract (1 paragraph, P1, about 190 words)
- Scope and novelty: names two widely used techniques, then says they have not been compared or combined.
- Gap: "However, combinations and comparisons of Temporal and Quality Scaling have not been systematically studied." [P1]
- Approach: "This research extends previous work to provide a model" then "uses an optimization algorithm", one clause each.
- Findings: "Analytic experiments show:" followed by numbered findings 1) 2) 3) in one paragraph, separated by semicolons.
- Sentence shapes: 6 sentences, long (roughly 25-35 words); findings sentences run 30-50 words. Subject is the technique or the study, never "we". Present tense except none.
- Templates:
  - "{A} typically performs better than {B}, with performance differences correlated with {factor}."
  - "{A} alone is ineffective, but a combination of {A} and {B} can provide reasonable {metric}."
  - "{Method} provides significant performance improvement over {baseline}."
- Quotes: "Quality Scaling typically performs better than Temporal Scaling, with performance differences correlated with the motion characteristics of the video." [P1]; "Quality Scaling alone is ineffective" [P1].

### introduction (P2-P9, about 5 paragraphs; the "Background" subsections are separate)
- P2 background and gap: general use of the two techniques, then the gap. Cite-dense (about 9 cite numbers in one paragraph).
- P3 problem: packet loss hurts video. Concrete example with a number.
- P4 mechanism: FEC adds redundancy; the problem is cast as optimization.
- P5 own prior work and contribution: "Our previous research focused on..." then "Our results showed..." then "The focus of this paper is..." then a dense method summary.
- P6-P8 results preview: a sentence split by a PDF break, then "The results also show..."
- P9 roadmap: one sentence, sections separated by semicolons.
- Sentence shapes: P2 opens with a noun subject ("Temporal Scaling and Quality Scaling are commonly used"); P3-P4 open with subordinators ("Since video encoding relies...", "To avoid the latency..."). Tense: present for general claims, past only for own earlier results.
- Templates:
  - "To the best of our knowledge, there have been no systematic {studies} comparing {X} and {Y}."
  - "Since {cause}, the {item} can be {effect} without additional overhead."
  - "The focus of this paper is on {topic}."
- Quotes: "to the best of our knowledge there have been no systematic study comparing and combining Temporal Scaling and Quality Scaling." [P2]; "Our results showed that FEC is critical for acceptable performance" [P5]; "Section 2 provides background knowledge for the work in this paper;" [P9].

### related work
- Absent as a separate section. Prior work is cited inline in P2-P5 and in the background subsections (2.1-2.3, P10-P20). Inline cites carry a short claim ("Previous research shows ...").
- Quote: "Previous research shows the perceptual video distortion varies exponentially with the quantization value [3]." [P29]

### methodology or system (background 2.1-2.3 P10-P20; model 3.1-3.4 P21-P41; optimization P43-P49; setup 5.1-5.2 P50-P63)
- Definition then mechanism: each technique is defined in one short paragraph ("In Temporal Scaling, lower priority video frames are discarded..." [P10]), then its constraints.
- Model build: symbols defined in a list of "parameter: meaning" sentences (P22-P26), then equations, then a sentence that says what the equation gives.
- Algorithm: numbered steps (1., 2., 3.) written as short imperative-free declaratives ("lQS is used to obtain a quantization value vQ from Table 2." [P44]).
- Experimental setup: a fixed-values paragraph ("A commonly-used MPEG GOP pattern ... and a typical full motion frame rate ... are used." [P56]), then a list of the nine clips with one-line descriptions, then "Nine video clips are used for the experiments." [P63].
- Sentence shapes: mostly passive or "is/are used" with the thing as subject ("Nine video clips are used"); "we" absent, "This paper" and "Our" as subjects. Tense: present throughout. Equations sit between sentences and are introduced with "where" or "this equation can be written as:".
- Templates:
  - "{Technique} is {defined as / discarded / removed} {when / before} {condition}."
  - "{Parameter} is {the quantity} {in units}, {limited by} {constraint}."
  - "Using the {algorithm} presented in Section {N}, the {output} over a range of {settings} are explored."
- Quotes: "the frames selected for discarding can be removed at the sender without additional overhead." [P11]; "are chosen based on the characteristics of many network connections [5]." [P56]; "an exhaustive search of the discrete space is feasible." [P43]

### results or analysis (5.3 P64; 5.4 P65; no separate discussion section)
- Figure brought in first: "Figure 1 depicts the distorted playable frame rates for the three scaling methods with Adjusted FEC for the nine videos." [P64]
- Axes explained before reading: "The x-axes (bottom) are the packet loss probabilities" [P64].
- Summary claim, then reading by condition: "From the data in these figures, the combination of Temporal and Quality Scaling provides the best quality under all network and video conditions." [P64]
- Contrast: "When the packet loss is low and capacity limit is high, Quality Scaling provides performance nearly the same" [P64]; exception "However, when the loss rate is high ..." then cause.
- Generalisation: "These trends hold for all videos despite the differences in content among the clips." [P64]
- Discussion is folded into these two paragraphs: explanation of why (motion, bandwidth) follows each finding in one clause.
- Sentence shapes: 3-4 sentences per paragraph, present tense, third-person subject ("the combination", "Adjusted FEC", "Quality Scaling"), no "we". Mostly unhedged ("always", "best under all").
- Templates:
  - "Figure {N} depicts the {measure} for the {k} {methods} with {setting} for the {n} {items}."
  - "From the data in these figures, {method} provides the best {metric} under all {conditions}."
  - "{Group} {method} provides {comparison} {baseline} at low loss rates since {reason}."
- Quotes: "Quality Scaling is always much better than Temporal Scaling." [P64]; "Adjusted FEC provides the best quality under all network and video combinations." [P65]; "However, when the capacity is limited, Large Fixed FEC requires too much overhead" [P65].

### conclusion and future work (P66-P67)
- Restatement: "This paper systematically compares Temporal Scaling, Quality Scaling and their combination" [P66].
- Model recap: "An analytic model is proposed that captures the quality distortion" then "Using this model with an optimization algorithm determines the optimal FEC and scaling" [P66].
- Findings list: "Analytic experiments on nine videos with varied motion characteristics show that" [P67].
- Closing: "Additionally, the results imply that Quality Scaling provides better quality video than Temporal Scaling" [P67].
- Future work: absent. No future-work sentence.
- Sentence shapes: present tense, "This paper" subject, "results imply", and "Additionally," as a linking opener.

### limitations
- Absent as a section. One scope caveat appears as a footnote on P66: "our results are intended to show that dynamic adjusted repair performs better than static repair" [P66].
- Shape: a conditional clause ("although other error correction methods [12] can be used") then "our results are intended to show"; no explicit limitation sentence.

## B. Results reporting
- How a figure is brought in and read (step by step, P64):
  1. Name the figure and what it shows: "Figure 1 depicts the distorted playable frame rates for the three scaling methods with Adjusted FEC for the nine videos." [P64]
  2. Explain the axes: "The x-axes (bottom) are the packet loss probabilities," then the top axis, then the y-axis, in one sentence.
  3. Give a summary reading from the plot: "From the data in these figures, ..."
  4. Split by condition (low loss and high capacity, then high loss and low capacity), each with a "When ..." or "However, when ..." clause.
  5. Generalise over the clips: "These trends hold for all videos despite the differences..."
- Figure 2 is read the same way: "Figure 2 depicts the distorted playable frame rates for the four FEC choices" [P65].
- Formats for statistics and numbers (each once):
  - Range with hyphen: "5-10 more frames per second" [P65]
  - Percent with % sign, no space: "3% MPEG packet loss" [P3]
  - Percent of a whole: "30% of the frames" [P3]
  - Numeric range with steps: "from 0.005 to 0.08 in steps of 0.005" [P56]
  - Pixel size with parenthetical acronym: "352x288 pixels (CIF)" [P63]
  - Spelled-out small count: "Nine video clips are used" [P63]
- Tense, person, hedging: present tense for results; past only for own earlier results ("Our results showed" [P5]). No "we". Hedging is light and sits in setup ("approximate motion classification" [P63]); results use "always", "all", "best".
- Before and after a number: what is said before is the condition ("with moderate capacity constraints and loss rates"); after, the trend ("for all loss rates" [P65]). The number is usually followed by a rationale clause.
- Number load: results prose carries almost no numbers; values live in the figures and in the setup (P56, P63). A typical results sentence carries 0-1 numbers. Most number-dense prose sentence: "packet loss probability p, which ranges from 0.005 to 0.08 in steps of 0.005" [P56].

## C. Characteristic words
1. Since (subordinator opener): "Since video encoding relies upon inter-frame dependencies" [P3]
2. However, (contrast): "However, FEC-based repair techniques inherently add redundant data" [P4]
3. Hence, (consequence): "Hence, selecting the right amount of FEC along with a complementary scaling approach" [P4]
4. Thus, (consequence): "Thus, the probability q(N, K, p) that a K-packet video frame is successfully transmitted" [P19]
5. typically (hedge): "video streaming applications can typically tolerate reduced data" [P3]
6. correlated (relation verb): "performance differences correlated with the motion characteristics" [P1]
7. reasonable (evaluative): "can provide reasonable video quality" [P1]
8. approximated (hedged model): "can be approximated by an exponential function" [P31]
9. roughly (hedge): "roughly represents the relative importance of the I, P and B frames" [P53]
10. significant (intensifier): "provides significant performance improvement over video streaming without FEC" [P8]
11. always (absolute): "Quality Scaling is always much better than Temporal Scaling" [P64]
12. nearly (hedge on result): "performs nearly as well as the optimal combination" [P1]
13. hold (result verb): "These trends hold for all videos despite the differences" [P64]
14. In fact, (emphatic link): "In fact, the computation required by the search can be done in real-time" [P49]
15. Specifically, (link to own work): "Specifically, our previously developed analytic model is extended" [P5]
16. Unfortunately, (concession): "Unfortunately, finding a closed form solution for the non-linear function RD is difficult" [P43]
17. much (intensifier): "the research made no attempt at comparing, much less combining, the two scaling approaches" [P5]
18. substantial (magnitude): "The benefits in quality for Adjusted FEC over Non-FEC are substantial" [P65]
19. in theory (contrast): "While Temporal Scaling could, in theory, select any of the frames" [P11]
20. Additionally, (adding link): "Additionally, the results imply that Quality Scaling provides better quality video" [P67]

## D. Against the reference profiles
Counts are rough (the paper is about 2.7k words, about 110 sentences, 67 paragraphs).
- Mean sentence length | matches advisor | sentences mostly 20-35 words, rough estimate about 24 (long clause chains)
- Short sentences (share) | matches neither | about 3-4 of 110 under 10 words, roughly 3% (below both)
- One-sentence paragraphs | matches advisor | about 3 of 67 (P20, P36, P55), roughly 4-5% (below both, closer to advisor)
- "we" per 1k words | matches neither | zero "we" in the text (advisor 3.26, student 2.8)
- "our" per 1k words | matches neither | about 7 "our" total, roughly 2.5 per 1k (below both): "Our preliminary studies [14]" [P29]
- Past-tense verb share | matches advisor | past mostly limited to own prior results: "Our results showed that FEC is critical" [P5]
- Present-tense verb share | matches advisor | "Quality Scaling provides performance nearly the same" [P64]
- Related work tense | matches advisor | "Previous research shows the perceptual video distortion varies exponentially" [P29]
- Own earlier work | matches neither | first person possessive, not third person or passive: "Our previous research focused on the impact of FEC" [P5]
- Hedges per 1k | matches advisor | "typically", "roughly", "approximated", "may" and "can" together roughly 10-12 per 1k; results sparse
- Subordinator-initial sentences | matches neither | about 15 of 110, roughly 13% (above both): "Since video encoding relies upon" [P3]
- Transition-initial sentences | matches neither | about 15 of 110, roughly 13% (above both): "However, when the loss rate is high" [P64]
- "since" per 1k | matches neither | about 6 in 2.7k, roughly 2 per 1k (above both): "since there are many saddle points" [P43]
- "while" per 1k | matches neither | about 4 in 2.7k, roughly 1.5 per 1k (below both): "While many researchers have studied" [P9]
- Citation rate per 1k | matches neither | about 28 cite brackets, roughly 10 per 1k (above both): "[3, 6, 8, 14, 15]" [P2]
- Oxford comma share | matches neither | mostly no serial comma: "Coastguard, Mobile and Vectra" [P64]; one exception "Given I, P, and B frame sizes" [P20]
- Spaced units ("25 ms") per 1k | matches neither | one spaced unit ("1 KB"), roughly 0.4 per 1k (below both): "packet size s of 1 KB" [P56]
- "ms" per 1k / "milliseconds" per 1k | matches advisor | "50ms" once, unspaced [P56]; "milliseconds" once [P26]
- Decimals per 1k | matches neither | about 5 decimals, roughly 2 per 1k (below both): "0.005 to 0.08" [P56]
- Headline N | matches student | spelled out: "Nine video clips are used for the experiments." [P63]
- Effect sizes | matches advisor | none reported; significance is asserted, not tested: "significantly better performance" [P8]
- Caption style | matches advisor | no final period, long: "Comparison of scaling methods, with the 1st row of low motion clips" (captions as extracted)
- Definition before use | matches student | definitions inside the table-reference paragraph: "NPD and NBD are defined as the number of P or B frames transmitted in one GOP" [P11]
- Roadmap | matches student and advisor | one sentence with semicolons: "Section 2 provides background knowledge for the work in this paper;" [P9]
- Method sentence about the design | matches neither | subject is "This research" or "This paper", not "we": "This research extends previous work to provide a model" [P1]
- Nominalizations per 1k words | matches advisor | dense: "the determination of optimal choices for adaptive FEC" [P49]

## E. If a writer with the student's habits imitated this paper
1. Writes "we designed and executed" or any "we" subject. The paper uses "This research" and "Our previous research" and never "we" [P1, P5].
2. Writes results in past tense ("Quality Scaling performed better"). The paper says "Quality Scaling provides performance nearly the same" in present tense [P64].
3. Writes related work with past verbs ("found", "showed"). The paper uses "Previous research shows" [P29].
4. Writes "players" or "participants" as the person noun. The paper never names people; it refers to "user perceptual quality" and to clips and videos [P40, P63].
5. Adds serial commas everywhere. The paper mostly drops them: "Coastguard, Mobile and Vectra" [P64].
6. Writes spaced units ("50 ms", "25 ms"). The paper writes "50ms" unspaced [P56] and keeps "1 KB" spaced only once.
7. Reports means, SDs and effect sizes. The paper reports no M, SD or tests and reads trends from figures: "From the data in these figures" [P64].
8. Writes a formal future-work sentence ("Future work could ...") or a separate limitations section. The paper has neither; its one caveat is a footnote [P66].

## F. Register and word choice
- Academic vocabulary (15, with plainer alternative):
  1. systematically (for "carefully"): "have not been systematically studied" [P1]
  2. exhaustively (for "fully"): "exhaustively search all possible combinations of scaling levels" [P5]
  3. feasible (for "possible"): "an exhaustive search of the discrete space is feasible" [P43]
  4. approximated (for "estimated"): "can be approximated by an exponential function" [P31]
  5. comprehensive (for "full"): "A comprehensive user study in [13] confirms" [P40]
  6. substantial (for "large"): "The benefits in quality ... are substantial" [P65]
  7. ineffective (for "useless"): "Quality Scaling alone is ineffective" [P1]
  8. degrade (for "hurt"): "can seriously degrade video quality" [P3]
  9. undecodable (for "unreadable"): "cause 30% of the frames to be undecodable" [P3]
  10. accommodate (for "handle"): "decoders detect, and accommodate, lost frames" [P11]
  11. yield (for "give"): "yield significantly better video quality" [P8]
  12. tolerate (for "accept"): "can typically tolerate reduced data through scaling" [P3]
  13. confirm (for "show"): "confirms RD can accurately estimate" [P40]
  14. imply (for "suggest"): "the results imply that Quality Scaling" [P67]
  15. correlated (for "related to"): "performance differences correlated with the motion characteristics" [P1]
- Nominal style (8, nominalizations in -tion/-ity/-ence):
  1. "the combination of Temporal and Quality Scaling" [P64]
  2. "an exhaustive search of the discrete space" [P43]
  3. "the computation required by the search" [P49]
  4. "the determination of optimal choices for adaptive FEC" [P49]
  5. "the probability of successful transmission for each frame type" [P20]
  6. "the perceptual quality" [P40]
  7. "in a multiplicative fashion" [P38]
  8. "the optimization algorithm" [P50]
- Plain spots (3):
  1. "Quality Scaling is always much better than Temporal Scaling." [P64]
  2. "much less combining, the two scaling approaches" [P5]
  3. "The motivation behind RD is:" [P40]
- Verbs:
  - (a) What the study or authors do (top 10): extends, provides, uses, presents, discusses, analyzes, summarizes, compares, proposed, explored. Four typical quotes:
    - extends: "This research extends previous work to provide a model" [P1]
    - presents: "Section 4 presents the optimization algorithm" [P9]
    - compares: "This paper systematically compares Temporal Scaling, Quality Scaling and their combination" [P66]
    - provides: "Adjusted FEC provides the best quality under all network and video combinations." [P65]
  - (b) What the data show (top 10): show, indicate, suggest, imply, confirm, hold, yield, correlate, depict, approximate. Four typical quotes:
    - show: "Analytic experiments show:" [P1]
    - indicate: "Experimental results indicate that with moderate capacity constraints" [P6]
    - confirm: "A comprehensive user study in [13] confirms RD can accurately estimate" [P40]
    - hold: "These trends hold for all videos despite the differences in content" [P64]
- One-sentence fingerprint (5, each 25 words or fewer):
  1. "to the best of our knowledge there have been no systematic study comparing and combining Temporal Scaling and Quality Scaling." [P2]
  2. "Since typical MPEG decoders detect, and accommodate, lost frames, the frames selected for discarding can be removed at the sender without additional overhead." [P11]
  3. "Unfortunately, finding a closed form solution for the non-linear function RD is difficult since there are many saddle points." [P43]
  4. "The focus of this paper is on the combination of both Temporal and Quality scaling." [P5]
  5. "A comprehensive user study in [13] confirms RD can accurately estimate the user perceptual quality." [P40]
