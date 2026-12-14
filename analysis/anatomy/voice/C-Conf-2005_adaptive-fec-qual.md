# Voice: Adjusting Forward Error Correction with Quality Scaling for Streaming MPEG (C-Conf-2005_adaptive-fec-qual)
claypool_lab | 2005 | Proceedings of the 15th ACM International Workshop on Network and Operating Systems Support for Digital Audio and Video (NOSSDAV)

Counts below are rough (about 120 body sentences, about 70 numbered paragraphs). Quotes are verbatim.

## A. Section by section

### Abstract
- Moves in order:
  - Problem: packet loss hurts streamed video, and repair costs rate under a capacity limit [P1].
  - Approach: the paper proposes an algorithm that optimizes the FEC choice with quality scaling [P1].
  - Model: an analytic model estimates quality for a scaling level and FEC strength [P1].
  - Search: the model searches the variable space for the best combination [P1].
  - Result: one closing sentence on significant improvement, with no numbers [P1].
- Sentence shapes: 5 sentences, all declarative. Openers are "Packet loss", "Repair", "This paper", "An analytic model", "Given network conditions", "Analysis over". Present tense for the paper's own claims ("This paper proposes", "indicates"). The model is passive ("An analytic model is developed").
- Templates:
  - "{Problem} can severely impact {system} quality." (from "Packet loss can severely impact streaming video quality.")
  - "This paper proposes an algorithm that optimizes the choice of {mechanism} to {goal}."
  - "Analysis over a range of {conditions} indicates that {technique} provides {benefit}."
- Quotes:
  - "Packet loss can severely impact streaming video quality." [P1]
  - "Analysis over a range of network conditions indicates that adjusting FEC with quality scaling provides significant performance improvement." [P1] (20 words)
  - "the model searches the total variable space to find the combination of FEC and scaling that yields the optimal quality" [P1] (about 20 words, no start-of-sentence quote)

### Introduction (includes background 2.1 and 2.2 and model setup in Sections 3.1 to 3.4 as headed in the paper)
- Moves in order:
  - Context: streaming grows, and capacity limits (ISP rate, TCP-friendliness) cap video [P2].
  - Consequence: applications that ignore these constraints lose packets [P2].
  - Stakes: loss yields unacceptably low quality, with a concrete figure [P3].
  - Repair trade-off: FEC avoids retransmission latency but adds overhead [P4].
  - Gap: no published adaptive FEC scheme counts overhead against capacity [P4].
  - Idea: scaling and FEC interact as a constrained optimization problem [P5].
  - Prior work and extension: "Previously, we derived a model" [P6].
  - Roadmap: one semicolon-joined sentence in a single long sentence [P7].
  - Background: MPEG frame types, then quality scaling mechanisms as a list [P8, P10].
  - Background: FEC (Reed-Solomon) as a formal model with a probability formula [P12, P13].
- Sentence shapes: about 25 percent of sentences open with a connective or subordinator ("Since", "While", "Although", "When", "Thus", "Hence", "However"). Present tense for background ("Reed-Solomon (R-S) code [15] is a media-independent FEC technique"). Passive for method ("the sending of packets is modeled as"). Actors are "this paper", "we" (once), "the server", and "the model". Sentences are long (often 25 to 35 words) with embedded parentheticals of acronyms.
- Templates:
  - "{Technique} is a {adjective} technique that can be applied at the {level} level."
  - "{Mechanism} adds {redundant items} to the original {data} and sends the {total} over the network."
  - "To analyze the effects of {mechanism} on {unit}, the {process} is modeled as a series of {assumption}."
  - "Thus, the probability {symbol} that a {unit} is successfully transmitted is:"
- Quotes:
  - "For example, as little as 3% MPEG packet loss can cause 30% of the frames to be undecodable." [P3] (18 words)
  - "However none of the published adaptive FEC schemes account for the additional FEC overhead against a capacity constraint." [P4] (18 words)
  - "To analyze the effects of FEC on application layer frames, the sending of packets is modeled as a series of independent Bernoulli trials." [P13] (23 words)
  - "Hence, selecting the appropriate amount of FEC and the corresponding quantization level can be cast as a constrained optimization problem" [P5] (20 words)

### Related work
- Absent as a separate section. Prior-work material sits inside the introduction under 2.1 and 2.2 [P8 to P12] and as "Previous research" or "Proposed mechanisms" lines [P10, P24, P26].
- Moves in order (inside Section 2.1):
  - Inventory: four mechanisms are listed with a citation and a one-line gloss each [P10].
  - Scoping: "While this report focuses on using adaptive quantization values" the model is independent of the technique [P11].
- Sentence shapes: present tense for prior work ("Previous research [3] implies that", "Proposed mechanisms for quality scaling include:"). Citations carry the subject, not authors' names.
- Templates:
  - "Proposed mechanisms for {topic} include: {method} [{cite}], which {gloss}."
  - "Previous research [{cite}] implies that {finding}."
  - "While this report focuses on {choice}, the model is independent of {alternative}."
- Quotes:
  - "Proposed mechanisms for quality scaling include: adaptive quantization values [20]" [P10]
  - "Previous research [3] implies that perceptual video distortion varies exponentially with the quantization value." [P24] (15 words)
  - "While this report focuses on using adaptive quantization values, the model developed (Section 3) is independent of the scaling technique" [P11] (first 15 words quoted)

### Methodology (Section 3 model, then 5.1 Methodology)
- Moves in order:
  - Model setup: "The system layers and parameters for our analytic model are indicated in Table 1" [P14], then a definition list [P15 to P19].
  - Distortion: quality scaling distortion D is approximated by VQM and an exponential in l [P23, P24, P25].
  - Frame size: exponential fit in l, rounded up to whole packets [P26, P27].
  - Transmission probability: a formula per frame type [P28].
  - Playable frame rate: a prior model extended [P29, P30, P31].
  - Combined measure: distorted playable frame rate RD = (1 - D) times R [P32 to P37].
  - Search: four numbered steps and an exhaustive search [P38 to P45].
  - Robustness: frame sizes vary in practice, so the model is checked against traces [P46].
  - Comparison set (5.1): four approaches, each with a short numbered definition [P47 to P52].
  - Capacity rule: "The total bitrate used by the MPEG video and FEC is scaled to meet a TCP-Friendly capacity constraint" [P53].
- Sentence shapes: passive for procedures and settings ("is modeled", "is excluded", "are used", "is encoded"). "This paper" and "our" for own choices. Numbered lists carry steps. Tense is present for the model's properties, past for what was done ("we used the QAFEC model").
- Templates:
  - "{Quantity} is approximated as an exponential function of {variable} given as:"
  - "With {fixed input}, each set of values determines {output} using the following steps:"
  - "{Approach} selects {parameter} before transmission and uses these for the entire {unit}."
  - "{Approach} protects each {unit} with {amount} of {redundancy}."
- Quotes:
  - "With fixed input values for (p, RTT, s), (G, NP , NB) and functions of (SI(l),SP (l),SB(l)), each set of values of l and (SIF , SP F , SBF ) determine the distorted playable frame rate RD" [P38] (first 20 words, quoted as one fragment)
  - "Unfortunately, finding a closed form solution for the non-linear function RD is difficult since there are many saddle points." [P38] (21 words)
  - "The motivation behind RD is as follows." [P35]
  - "Large Fixed FEC: The server protects each frame with 15% FEC packets (moved up to the nearest integer)." [P50] (first 14 words quoted)

### System settings (5.2)
- Moves in order:
  - Settings as a list fragment (frames per GOP, fps) [P54, P55, P56].
  - Source video: content described with dimensions and a source citation [P57].
  - Tool chain: encoder, statistics tool and SPSS named as used [P57].
  - Second source video, with the same chain [P60].
  - Fit quality note: "Overall, the functions fit the data well." [P59]
  - Limitation carve-out: "Due to space constraints, the functional fit for Tennis is not shown" [P61].
  - Cost aside with future work deferral [P62].
- Sentence shapes: short declaratives. "Two picture sequences are used." (4 words) [P57]. "Note," opens a cost aside [P62].
- Templates:
  - "{Count} {unit} are used."
  - "The {video} video, {name}, shows {content} while {action}."
  - "Overall, the functions fit the data well."
  - "This analysis is left as future work."
- Quotes:
  - "Two picture sequences are used." [P57]
  - "The first video, Paris, from PictureTel, shows two people sitting at a table and talking while making high-motion gestures." [P57] (20 words)
  - "Note, analyzing videos and fitting the results to these exponential functions is a time-intensive operation." [P62] (15 words)

### Results or analysis (5.3)
- Moves in order:
  - Setup: which videos and functions feed the search, and the four approaches [P63].
  - Outcome summary: a fragment that continues the prior sentence, then "These trends hold for both videos" [P64].
  - User study design: four clips, one network setting, a rating scale and order [P65].
  - Findings: the QAFEC videos look better than fixed FEC, and the correlation is read as validation [P67].
  - Explanation of an anomaly: "It may be surprising that non-FEC has a higher VQM distortion D" with a "The reason is" explanation [P68].
  - Closing conclusion of the anomaly: "So, non-FEC selects a conservative quantization level to get better overall quality." [P68]
- Sentence shapes: present tense for findings ("show", "suggests", "appears"); past tense for procedures ("was conducted", "were asked", "was run"). Passive for the study. Authors act through "this paper" and "we". Sentences are long, with a number or citation in most of them.
- Templates:
  - "A preliminary user study was conducted to compare the impact of {factor} on actual users."
  - "{Method} videos appear noticeably better under all the conditions than videos with {alternative}."
  - "It may be surprising that {baseline} has a higher {measure} since {reason}."
  - "The reason is, if {choice} chooses {setting}, it will {effect}."
- Quotes:
  - "A preliminary user study was conducted to compare the impact of FEC choices on actual users" [P65] (16 words)
  - "Additionally, QAFEC videos appear noticeably better under all the conditions than videos with fixed FEC." [P67] (15 words)
  - "Perhaps most importantly, the correlation between Q and RD suggests that the distorted playable frame rate RD appropriately represents perceived quality" [P67] (21 words)

### Discussion
- Absent as a labeled section. The interpretive material is embedded in the results: the correlation reading [P67] and the explanation of the non-FEC result [P68]. Discussion is short and in the same paragraph as the finding.

### Limitations
- Absent as a labeled section. Limits are stated inline and as scope notes:
  - Scope note on the single-technique choice and frame types: "While using different quality levels for different frame types is possible, capturing the quality dependencies between different frames is difficult." [P21 footnote]
  - Frame size assumption: the model assumes constant frame sizes, and its predicted rate runs slightly high [P46] ("The frame rate predicted by the model was slightly higher than the actual frame rate achieved.")
  - Pilot limit: "Ten undergraduate students were asked to rate" [P65] with "preliminary" repeated.
- Templates:
  - "{Assumption} is {status}, which remains as future work."
  - "The {measure} was {amount} for {condition}, but was {bound} for {condition}."
- Quotes:
  - "The frame rate predicted by the model was slightly higher than the actual frame rate achieved." [P46]
  - "However, the difference was negligible for loss rates around 1% and was less than 10% for higher loss rates." [P46] (19 words)

### Conclusion and future work (SUMMARY)
- Moves in order:
  - Restate: "This investigation studies adjusting FEC with quality scaling for streaming MPEG." [P69]
  - Model recap: the analytic model and optimization, in two sentences [P69].
  - Results recap: "The analytic experiments show that QAFEC has significant advantages." [P70]
  - User study recap, then the metric's validation [P70].
  - Future work: "Our ongoing work includes:" followed by a three-item semicolon list [P71].
- Sentence shapes: declarative, present tense for results ("show", "confirms"). Future work opens with "Our ongoing work includes:" and a colon list.
- Templates:
  - "This investigation studies {technique} for {system}."
  - "Our ongoing work includes: {task}; {task}; and {task}."
  - "This analysis is left as future work."
- Quotes:
  - "This investigation studies adjusting FEC with quality scaling for streaming MPEG." [P69]
  - "Our ongoing work includes: implementing a streaming MPEG system that includes the model and the optimization algorithm" [P71] (first 16 words)
  - "The analytic experiments show that QAFEC has significant advantages." [P70]

## B. Results reporting

- How a table or figure is brought in and read (step by step):
  1. Intro sentence names the object and its content: "Table 3 shows how these analytical functions fit the Paris data with some representative quantization values." (caption text)
  2. Axes or structure named: "The x-axes are the packet loss probabilities, and the y-axes are the distorted playable frame rates." (Figure 3 caption text)
  3. Claim first, with the winner named: "From the data in these figures, quality adjusted FEC provides the best quality under all network and video conditions."
  4. Comparison to the rest, in a sentence per comparison: "The small fixed FEC approaches usually improves playable frame rates over non-FEC video, especially when loss rates are high."
  5. A limiting condition or regime change, with the number that marks it: "With limited capacity (at high loss rates), the quality scaling level is high (> 16)".
  6. Summary of the table's content in a single sentence: "Table 4 displays the average user quality rating Q compared with the VQM distortion D" (caption text).
- Note: the body text references Table 3 and Table 4 only briefly. Most reading of figures and tables happens in the caption text, which is extracted at the end of the file. The body refers to them with "Section 5.2" and "Section 5.3" and one line of prose. Treat the caption as the place where results are read.

- Every distinct format used for statistics and numbers (each quoted once):
  - Bare percent: "as little as 3% MPEG packet loss" [P3]
  - Range as a gain: "quality adjusted FEC providing 5-10 more frames per second for all rates" (caption text)
  - Inequality in parentheses: "the quality scaling level is high (> 16)" (caption text)
  - Scale endpoints: "from 0 (worst) to 10 (best)" [P65]
  - Decimal parameter with unit spaced: "a TCP-Friendly constraint of 1.17 Mbps" [P65]
  - Decimal loss rate with no unit: "packet loss probability p, which was varied from 0.01 to 0.04 in steps of 0.002" (caption text)
  - Approximation bound: "the approximation errors are less than 5%" [P61]
- Significance is stated as a word, with no test: "perceived qualities of the videos with FEC are significantly higher" (caption text). No F, t, p, r, M or SD values appear. The correlation between Q and RD is named but not given a coefficient [P67].

- Tense, person and hedging in results:
  - Present for findings ("Figure 3 graphs", "provides", "suggests", "appears").
  - Past for procedures ("was conducted", "were asked", "was run").
  - "this paper" and "we" for authorial moves; "the study" is rare.
  - Hedges are light and typically before a claim: "appears noticeably better", "suggests that", "may be a reasonable representation", "slightly higher".
  - Before a number: the claim is stated first, the number supports it. After a number: the consequence or the regime. Example: "The benefits of quality adjusted FEC over non-FEC are substantial, with quality adjusted FEC providing 5-10 more frames per second for all rates." (caption text, 24 words)

- Number load:
  - Values live mainly in the captions and tables (Table 3, Table 4, Figure 3 axes) and in the setup paragraphs [P54 to P60]. The body prose carries few numbers in the results paragraphs [P63 to P68].
  - A typical results sentence carries one number, sometimes zero. A typical setup sentence carries two or three.
  - Most number-dense prose sentence: "Four versions of the Paris video clips were generated, simulating the Quality Adjusted FEC approach, the two fixed FEC strategies and the Non-FEC approach on a network with 0.02 packet loss and a TCP-Friendly constraint of 1.17 Mbps." [P65] (about 45 words, 4 numerals or figures).

## C. Characteristic words

1. "Thus," opens a derivation: "Thus, the probability q(N, K, p) that a K-packet video frame is successfully transmitted" [P13]
2. "Hence," opens a consequence: "Hence, selecting the appropriate amount of FEC" [P5]
3. "However," opens a contrast: "However, the difference was negligible for loss rates around 1%" [P46]
4. "Since" as a subordinator: "Since video encoding relies upon frame dependencies to achieve high compression rates" [P3]
5. "While" as a scope or contrast subordinator: "While multimedia applications can tolerate some data loss" [P3]
6. "Although" as a concession: "Although some packets may be lost" [P12]
7. "Perhaps" as a hedge: "Perhaps most importantly, the correlation" [P67]
8. "roughly" as a hedge on a claim: "roughly represents the relative importance of the I, P and B frames" [P50]
9. "slightly" as an intensity hedge: "slightly higher than the actual frame rate achieved" [P46]
10. "appears" as a hedged finding: "videos appear noticeably better" [P67]
11. "noticeably" as a mild intensifier: "appear noticeably better under all the conditions" [P67]
12. "significantly" as a reporting word without a test: "significant performance improvement" [P1]
13. "substantial" as an evaluative word: "The benefits ... are substantial" (caption text)
14. "negligible" as a size judgment: "the difference was negligible for loss rates around 1%" [P46]
15. "Note," as a side remark: "Note, analyzing videos and fitting the results" [P62]
16. "Overall," as a summary opener: "Overall, the functions fit the data well." [P59]
17. "So," as a conversational conclusion: "So, non-FEC selects a conservative quantization level" [P68]
18. "Additionally," as an add-on: "Additionally, QAFEC videos appear noticeably better" [P67]
19. "Unfortunately," as a limit marker: "Unfortunately, finding a closed form solution" [P38]
20. "is left as future work" as the deferral phrase: "This analysis is left as future work." [P62]

## D. Against the reference profiles

Evidence is rough and from one paper (about 120 sentences, about 2,500 words). Rows with no clear evidence are skipped.

- Short sentences (share) | matches advisor | about 6% of sentences are 8 words or fewer (e.g. "Overall, the functions fit the data well." [P59]); closer to advisor 8.4% than student 13.6%
- One-sentence paragraphs | matches advisor | about 25 to 30% of paragraphs are one sentence (e.g. [P31], [P48], [P50], [P61])
- "we" per 1k words | matches neither | about 1 "we" in the body, roughly 0.4 per 1k against 2.8 and 3.26; e.g. "we used the QAFEC model" [P46]
- "our" per 1k words | matches advisor | about 8 to 10 uses, roughly 3 to 4 per 1k; e.g. "Our ongoing work includes" [P71]
- Past-tense verb share | matches advisor | past is confined to procedures ("was conducted" [P65]); the rest is present
- Present-tense verb share | matches advisor | present dominates the background and the findings
- Related work tense | matches advisor | present throughout the prior work: "Previous research [3] implies that" [P24]
- Own earlier work | matches neither | first person, active: "Previously, we derived a model of playable frame rate" [P6]
- Hedges per 1k | matches neither | about 4 per 1k ("roughly", "slightly", "perhaps", "may be surprising"), well below both 9.6 and 12.0
- Subordinator-initial sentences | matches neither | roughly 15 to 20% open with a subordinator, above both 2.7% and 5.1% (e.g. "When used in conjunction with FEC" [P5])
- Transition-initial sentences | matches neither | roughly 10% open with "Thus", "Hence", "However", "So", "Additionally", above both 2.6% and 4.4%
- "since" per 1k | matches advisor | about 1.4 per 1k ("Since" at [P3], [P33], [P45]), near advisor 1.04
- "while" per 1k | matches both | about 2 per 1k, between 2.65 and 2.21 (e.g. "While this report focuses" [P11])
- Citation rate per 1k | matches neither | about 15 per 1k, well above 6.2 and 4.7 (e.g. "adaptive quantization values [20]" [P10])
- Oxford comma share | matches neither | mixed: "I, P, and B frames" [P8] with the comma, "I, P and B frames" [P50] without
- Spaced units ("25 ms") per 1k | matches advisor | a few spaced units, roughly 2 per 1k ("30 fps" [P56], "1.17 Mbps" [P65], "800 MHz")
- "milliseconds" per 1k | matches advisor | spelled out, not abbreviated: "about 100 milliseconds to find the best FEC" [P49]; no "ms" appears
- Decimals per 1k | matches advisor | about 3 per 1k (0.02, 0.01, 0.04, 0.002, 1.17, 29.97)
- Headline N | matches student | "Ten undergraduate students were asked to rate the quality" [P65], spelled out with no parenthetical
- Person noun | matches neither | mixed: "actual users" [P65] and "undergraduate students" [P65] both appear
- Descriptives | matches neither | no M or SD; the caption says "average user quality rating Q" (Table 4 caption)
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | noun-phrase captions with no final period: "Distorted Playable Frame Rates", "Reed-Solomon code"
- Conclusion future work | matches advisor | "Our ongoing work includes:" [P71], "This analysis is left as future work." [P62]
- Roadmap | matches both | one sentence with semicolon-joined sections: "Section 2 provides background for the work in this paper; Section 3 introduces" [P7]
- Method sentence about the design | matches neither | passive: "A preliminary user study was conducted to compare" [P65]; no "we designed" and no "We assess" form
- Nominalizations per 1k words | matches neither | well above both 41 and 49 (e.g. "the optimal adjustment of FEC and quality scaling" [P69])
- Numbers per 100 words | matches student | roughly 3.5, close to 3.7; the setup paragraphs [P54 to P60] are dense and the findings are sparse

## E. If a writer with the student's habits imitated this paper

1. They would write "we" in every method and result sentence. This paper almost never uses "we" (once in the body). It uses passive ("A preliminary user study was conducted") and "this paper" ("This paper extends the analytic model") instead [P6, P65].
2. They would tell the story in past tense. This paper reports the background and findings in present tense ("Previous research [3] implies", "Experimental results show") and keeps past only for procedures [P24, P6, P65].
3. They would put their own earlier work in passive or third person. This paper says "Previously, we derived a model" in first person active [P6] and "Our previous work [21] derived a model" [P29].
4. They would hedge in every claim with "possibly" and "seems". This paper hedges lightly (about 4 per 1k) with "slightly", "roughly", "appears", and then commits: "quality adjusted FEC provides the best quality under all network and video conditions" (caption text).
5. They would open many sentences with "However," or "Moreover," and short transitions. This paper does use "Thus", "Hence" and "However" often, but it also starts sentences with a long subordinator clause ("Since video encoding relies upon frame dependencies...") [P3]. The student's habit of short transition-led sentences is not the pattern; this paper's sentences are long, and their openers are subordinators.
6. They would write "significantly" with a t, p, or effect size. This paper says "significantly better" and "significant performance improvement" with no test statistic [P1, P70]. It gives no M, SD, or effect size anywhere.
7. They would write spaced abbreviations ("25 ms", "10 ms") and spell out "ms". This paper spells "100 milliseconds" [P49] and uses "30 fps" with a space only for frame rate; percentages are unspaced ("3% MPEG packet loss") [P3].
8. They would name the people in the study with a "participants" or "players" noun and a parenthetical number. This paper uses "Ten undergraduate students" with no parenthetical [P65] and "actual users" [P65], and it reports results in captions with no final period rather than in full sentences with descriptives.

## F. Register and word choice

- Academic vocabulary (plainer word in parentheses):
  1. "exhaustively searches" (checks every) [P6]: "the optimization algorithm exhaustively searches all possible combinations"
  2. "approximate" (estimate): "to approximate the distortion due to quality scaling" [P23]
  3. "utilizes" (uses): "the new model utilizes a specified quality scaling level" [P6]
  4. "undecodable" (unusable): "to be undecodable" [P3]
  5. "degraded" (made worse): "its perceptual quality is degraded" [P20]
  6. "negligible" (small): "the difference was negligible for loss rates" [P46]
  7. "ascertain" (find out): "begin to ascertain the efficacy of" [P65]
  8. "efficacy" (usefulness): "the efficacy of the distorted playable frame rate measure" [P65]
  9. "resultant" (resulting): "the resultant total bitrates do not satisfy" [P53]
  10. "feasible" (possible): "the determination of optimal choices ... is feasible for streaming MPEG" [P45]
  11. "conservative" (cautious): "selects a conservative quantization level" [P68]
  12. "Employing" (using): "Employing VQM to measure D in videos" [P24]
  13. "Hence" (so): "Hence, selecting the appropriate amount" [P5]
  14. "Thus" (so): "Thus, the probability q(N, K, p)" [P13]
  15. "contribute independently" (add up): "they contribute independently to the overall distortion" [P33]
- Nominal style (noun-heavy phrases, verbatim):
  1. "retransmission of lost packets" [P4]
  2. "successful transmission probabilities" [P41]
  3. "the optimal adjustment of FEC and quality scaling" [P69]
  4. "the correlation between Q and RD" [P67]
  5. "the approximation errors are less than 5%" [P61]
  6. "the amount of redundancy added" [P28]
  7. "the determination of optimal choices" [P45]
  8. "the configuration that yields the best capacity-constrained video quality" [P6]
- Plain spots (deliberately plain or conversational):
  1. "Overall, the functions fit the data well." [P59]
  2. "Note, analyzing videos and fitting the results to these exponential functions is a time-intensive operation." [P62]
  3. "Perhaps most importantly, the correlation between Q and RD suggests" [P67]
- Verbs:
  - (a) For what the study or authors do (top 10): propose, derive, extend, develop, search, use, approximate, compare, conduct, protect.
    - Typical quotes: "This paper proposes an algorithm that optimizes the choice of Forward Error Correction (FEC)" [P1]; "This paper extends the analytic model to characterize quality-scaled MPEG video performance" [P6]; "the optimization algorithm exhaustively searches all possible combinations of FEC and scaling level" [P6]; "This paper uses the Video Quality Model (VQM) [14]" [P23].
  - (b) For what the data show (top 10): show, indicate, imply, demonstrate, suggest, confirm, appear, provide, represent, validate (the last one as "represents").
    - Typical quotes: "Experimental results show that adjusting FEC with quality scaling (QAFEC) provides significant benefits to video quality." [P6]; "Analysis over a range of network conditions indicates that" [P1]; "Previous research [3] implies that perceptual video distortion varies exponentially" [P24]; "The user study also suggests that the proposed distorted playable frame rate" [P70].
- One-sentence fingerprint (5 sentences, 25 words or fewer, verbatim):
  1. "Hence, selecting the appropriate amount of FEC and the corresponding quantization level can be cast as a constrained optimization problem" [P5]
  2. "Unfortunately, finding a closed form solution for the non-linear function RD is difficult since there are many saddle points." [P38]
  3. "Perhaps most importantly, the correlation between Q and RD suggests that the distorted playable frame rate RD appropriately represents perceived quality" [P67]
  4. "So, non-FEC selects a conservative quantization level to get better overall quality." [P68]
  5. "Overall, the functions fit the data well." [P59]
