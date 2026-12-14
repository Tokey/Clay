# Voice: A TCP CUBIC Implementation in ns-3 (C-Conf-2014_tcp-cubic)
claypool_lab | 2014 | Proceedings of the Workshop on ns-3 (WNS3)

Counts below are rough, read by eye from the extracted text (about 4,000 body words, about 80 numbered paragraphs). Paragraph numbers are the [P#] tags. Headings in the extraction are mislabelled (most sections carry the tag "related_work"), so section names follow the heading text. The "Discussion" section does not exist.

## A. Section by section

### Abstract
- Moves in order:
  - Gap: ns-3 should carry widely deployed standards, and it does not carry TCP CUBIC. [P1]
  - Approach: the implementation follows the literature and the Linux kernel source. [P1]
  - Evidence: verification and validation, then a bitrate comparison with NewReno. [P1]
- Sentence shapes: one paragraph of about 170 words, 4 sentences, all long. Openers: "To allow network researchers to simulate" (infinitive purpose clause), "One such technology is TCP CUBIC" (copular definition), "Despite this prevalence, ns-3 does not" (concessive), "This paper presents the design" (paper as actor). Tense: present for the paper and the standing facts, past never used.
- Who acts: "this paper" and "ns-3" (the simulator is the grammatical subject of the gap). The authors are not named as actors here.
- Parentheses: none. Numbers: none (the abstract gives no figures).
- Templates:
  - "To allow {audience} to {verb} {currently deployed thing}, {tool} needs to incorporate as many {things} as possible."
  - "{Tool} does not natively currently support {technology}."
  - "{Verification and validation} of our {tool} implementation, {scope}, show {tool} {mimics} the key features of {reference}."
- Quotes:
  - "ns-3 does not natively currently support TCP CUBIC." [P1]
  - "Verification and validation of our ns-3 implementation" [P1]
  - "show the ns-3 CUBIC mimics the key features of Linux CUBIC" [P1]

### Introduction
- Moves in order:
  - Background: TCP dominance and the variants in use, with a survey number. [P2]
  - Why simulation matters: simulators give insight before building, and repeatability. [P3]
  - Gap: ns-3 lacks CUBIC, BIC and Compound. [P5]
  - Contribution: the implementation, based on Linux, verified and validated, compared to NewReno. [P6]
  - Roadmap: one sentence, semicolon-joined, "Section 2 reviews...; Section 3 briefly discusses...". [P7]
  - Background paragraph on TCP mechanics (sequence numbers, ACKs). [P8]
  - Background on congestion control goals, one sentence. [P9]
  - Background on cwnd growth in slow start and congestion avoidance, with "Figure 1 shows an example". [P10]
- Sentence shapes: "TCP is the dominant transport protocol on the Internet" [P2] (subject-copula, a flat statement). "Computer simulator provide valuable insight into potential implementations" [P3] (no article, a slight slip). "Unfortunately, ns-3 does not currently provide a native implementation" [P5] (adverb-initial). Tense: present for facts and for the paper ("This paper presents..."), past for one survey finding. Passive is rare here.
- Who acts: "this paper" (the paper presents, verifies, validates, compares), "ns-3" and "CUBIC" as subjects of facts. The authors appear only as "our" ("our ns-3 implementation").
- Parentheses: heavy for abbreviations and gloss. "round trip time (RTT) (i.e., the time from when a packet is sent until an ACK is received back at the sender)" [P10].
- Numbers: "about 30,000 Web servers", "about 25%", "25 years", "5% to 15%" [P5]. Survey numbers are approximate and given as ranges.
- Templates:
  - "{Technology} is the dominant {thing} on {scope}, accounting for {majority} of {quantity}."
  - "{Tool} does not currently provide a native implementation of {X}, {Y} or {Z}."
  - "{Tool} should provide implementations of the most widespread {algorithms} in use on the Internet today."
  - "The rest of this paper is organized as follows: Section {N} {does}; Section {M} {does}; and Section {K} {does}."
- Quotes:
  - "TCP is the dominant transport protocol on the Internet" [P2]
  - "Unfortunately, ns-3 does not currently provide a native implementation" [P5]
  - "The rest of this paper is organized as follows" [P7]

### Related work (DCE/NSC and CUBIC background)
- Moves in order:
  - Existing route: CUBIC can run through OS code via DCE or NSC, with stated platform limits. [P11]
  - Limits of that route: results depend on the OS version, and there is no logging. [P12, P13]
  - Porting difficulty: ns-2 code does not drop into ns-3 without restructuring. [P14]
  - Motivation for CUBIC: legacy Reno and NewReno are slow on large links, with a worked example. [P15]
  - BIC: the mechanism and its concave/convex growth. [P16]
  - BIC problems: complicated, RTT-dependent, unfair to long RTT flows. [P17]
  - CUBIC: a cubic function removes RTT dependence. [P18]
  - CUBIC state variables (epoch start, K, t, Wmax) explained in one long paragraph. [P19]
- Sentence shapes: present tense for how systems work ("DCE and NSC allow a simulation to use the pre-compiled, OS version of TCP CUBIC") [P11]; past only for a specific cited finding ("Yang et al. [9] found that these algorithms...") [P5] and for a historic event ("This resulted in the Binary Increase Congestion (BIC) congestion control algorithm") [P16]. Sentences are long and clause-stacked, with "which" and "while" linking extra facts.
- Who acts: the systems (DCE, NSC, ns-3, CUBIC) act; cited work acts by name ("Ha et al. [5] is that traditional TCP...", "Yang et al. [9] found").
- Parentheses: for acronyms and the RFC/section cross-refs.
- Templates:
  - "{System} allow a simulation to use {the OS version of X}, as long as: 1) {condition}, and 2) {condition}."
  - "Since {mechanism} depends on {factor}, {behavior} is problematic when {condition}."
  - "{Author} et al. [{N}] found that {group} accounted for only about {x}% to {y}% of {sample}."
- Quotes:
  - "DCE and NSC allow a simulation to use the pre-compiled, OS version of TCP CUBIC" [P11]
  - "Since BIC depends on the RTT to change cwnd, controlling growth is problematic" [P17]
  - "CUBIC reduces this complexity by using a cubic function" [P18]

### Methodology / system: CUBIC in Linux (Section 5)
- Moves in order:
  - Orientation: where CUBIC lives in the kernel and why Linux differs from the original paper. [P20, P21]
  - Definitions of kernel constants and variables, one per line with a dash, e.g. "bic scale – Constant scaling factor..." [P22 to P33]
  - Update routine: when it runs, how K and t are computed, how cnt is set, TCP-friendliness. [P34 to P41]
  - Loss handling: recalc of ssthresh, fast convergence, Equations 7 and 8. [P42 to P44]
- Sentence shapes: passive and definitional. "Linux calls the bictcp update method when an acknowledgment is received." [P35] (subject Linux, active). "The cube root tcp_cubic.c is calculated by method cubic root." [P36] (passive-looking, agent-less). "The value of t takes the current TCP timestamp plus the smallest RTT and subtracts epoch start." [P37] (active verb, long compound object).
- Who acts: "Linux" and the code symbols. No "we" in this section.
- Parentheses: one informal gloss, "(Informally, a jiffy is an unspecified, but short, amount of time.)" [P21]. Equations are numbered in parentheses at the end of the line.
- Templates:
  - "{Function} is {verb}ed when {event}, and {effect}."
  - "{Name} – {short gloss}." (glossary line)
  - "{Quantity} is calculated by either Equation {N} or Equation {M}, depending on {condition}."
- Quotes:
  - "Linux calls the bictcp update method when an acknowledgment is received." [P35]
  - "Code comments indicate the cubic root is found using a lookup table" [P36]
  - "Further modification is made to the value of cnt depending on other Linux settings, but these are omitted for brevity." [P39] (the second half is the stock phrase "omitted for brevity")

### Methodology / system: ns-3 implementation (Section 6)
- Moves in order:
  - Architecture: what ns-3 requires of a congestion control class, and the TcpCubic methods. [P45 to P47]
  - Method-by-method account: NewAck, CubicUpdate, CubicTcpFriendliness, DupAck, each with what changed. [P52 to P56]
  - Stand-in for timestamps, with an admitted limitation. [P57]
  - Issues: unavailable Linux code (fls64) and unit conversions. [P58 to P60]
- Sentence shapes: "Our ns-3 CUBIC implementation creates the TcpCubic class from TcpSocktBase using two files" [P47] (possessive "our" plus implementation as subject). "The code in CubicTcpFriendliness() is the same as the code used in the Linux implementation." [P54] (identity claim). "Challenges to overcome during the ns-3 CUBIC implementation can be categorized into..." [P58] (passive, nominal subject).
- Who acts: "we" appears rarely in the design text. The paper's agent is "our implementation" or "our ns-3 CUBIC", or the method itself. "We chose instead to create a local method" [P57] is the one clear first-person choice.
- Parentheses: method names with "()" and code identifiers; "(in the example simulations, this was 1000)" [P57].
- Templates:
  - "Our {tool} {implementation} creates the {Class} class from {Base} using {N} files."
  - "{Method}() is called for each {event} and {effect}."
  - "{Feature} would have required more coding and changes to the base {classes}, so we chose instead to {workaround}."
- Quotes:
  - "Our ns-3 CUBIC implementation creates the TcpCubic class from TcpSocktBase using two files" [P47]
  - "The code in CubicTcpFriendliness() is the same as the code used in the Linux implementation." [P54]
  - "We chose instead to create a local method for finding timestamps" [P57]

### Results / analysis (Section 7, including 7.1 to 7.3)
- Moves in order:
  - Set-up: a single comparison scenario with named parameters (5 Mbps, 40 ms, error rate 0.000001). [P63]
  - Matching: to get comparable numbers, the authors back-compute the segment size from the other stack. [P63]
  - Report: totals for both simulations in one sentence each, with a loss count. [P64]
  - Figure reading: axes, then colours, then the direction of difference. [P65]
  - Explanation with hedge: "A possible difference is..."; the tests are not repeated. [P65]
  - NS-2 comparison: closely mirrored set-up, then a table of counts, then the difference explained by retransmissions. [P66, P67]
  - Variable-level comparison: K, t and cnt ranges in digits. [P68, P69]
  - Loss event: one loss, one value before and after Equation 8. [P71]
  - Shape check: a figure and a description of the curve, "as expected". [P72, P73]
  - NewReno comparison: ends with a comparative claim and a mechanism. [P75, P76]
- Sentence shapes: "After testing, results show for a 100 second simulation, NSC CUBIC transmits 8864 packets with 12,849,224 total bytes." [P64] (time phrase first, then the result). "Our CUBIC transmits 8865 packets, just one more packet than the operating systems’ CUBIC implementation" [P64] (appositive comparison). "ns-2 sent 180 more packets than ns-3." [P67] (short, flat comparison).
- Who acts: "we" for what the authors did ("we first ran", "we edited", "we added logging"), "our ns-3 CUBIC" or "CUBIC" for what the system did, and "results" or "this figure" for what was shown.
- Parentheses: for scope asides such as "(in this simulation, exactly 10)" [P63] and "(a different simulation from Figure 5)" [P72, P73].
- Templates:
  - "{Scenario}: {set-up with units}, {error or variant}."
  - "{Metric} for {system} is {number}, {comparison} for {other system}."
  - "The x-axis is {X} and the y-axis is {Y}. The {color} {mark} shows {A} while the {color} {mark} shows {B}."
  - "{Tool} performs similarly to {reference}, as shown in Table {N}."
  - "{Behavior} is likely due to {candidate cause}."
- Quotes:
  - "Both simulations lost 10 packets due to the error rate." [P64]
  - "The x-axis is the transmission rate and the y-axis is the number of packets sent." [P65] (verbatim, 17 words)
  - "Hence, TCP CU-BIC makes use of more of the channel capacity than does TCP NewReno." [P76]

### Discussion
absent. Interpretation sits inside the results (for example "Some of this difference is likely due to the retransmissions" [P67]) and inside the conclusion.

### Limitations
- Moves in order:
  - Platform and OS limits: DCE and NSC are not general (in the Related work section). [P11, P12]
  - Design limits: timestamps are a stand-in, which "may exist" small errors. [P57]
  - Unit and porting issues in the Issues subsection. [P58 to P60]
  - Admitted mismatch with Linux and ns-2 in the conclusion. [P81]
- Sentence shapes: limitations are stated flat and quickly ("Existing issues with our ns-3 CUBIC include lack of support for TCP timestamps" [P81]), with a "could" or "may" tail. The paper does not use the words "limitation" or "threat".
- Templates:
  - "Our {tool} {does not} support {feature}, which {causes} {effect} with {reference}."
  - "{Small errors} may exist due to {missing feature}."
- Quotes:
  - "Our timestamps are intended to represent the same consistent gap, but small errors may exist" [P57]
  - "Existing issues with our ns-3 CUBIC include lack of support for TCP timestamps" [P81]

### Conclusion and future work
- Moves in order:
  - Restate the need: ns-3 lacks modern congestion control. [P78] (cites [9])
  - Restate contribution: "This paper introduces a TCP CUBIC implementation for ns-3". [P79]
  - Evaluation summary: verification, validation, and the NewReno bitrate claim. [P80]
  - Limits and future work in one paragraph, with a "could be undertaken" tail. [P81]
- Sentence shapes: present tense throughout ("This paper introduces", "The comparison ... implies"). Future work is "includes" plus "would", not "could". Openers: "Existing issues with", "Future work includes", "Additionally,".
- Who acts: "this paper" and "the comparison" (the evaluation implies). Future work has no person.
- Templates:
  - "The current {tool} {implementations} lack {the newer X} used by {most systems} today [{N}]."
  - "Evaluation of our {tool} verifies {the implementation}, and comparisons with {reference} provide validation."
  - "Future work includes {implementing X} and {running more tests involving Y}."
  - "Additionally, {other things} could be undertaken."
- Quotes:
  - "The current ns-3 TCP implementations lack the newer TCP congestion control algorithms used by most computers today" [P78]
  - "Future work includes implementing TCP timestamps in ns-3" [P81]
  - "Evaluation of our ns-3 CUBIC verifies the implementation" [P80]

## B. Results reporting
- How a figure or table is brought in and read, step by step:
  1. Bring-in with the figure or table number and a verb of display: "Figure 1 shows an example of TCP cwnd growth." [P10]; "is shown in Figure 3" [P46]; "as shown in Table 1" [P67].
  2. Read the axes: "The x-axis is the transmission rate and the y-axis is the number of packets sent." [P65]
  3. Read the legend by colour and mark: "The opaque green bar shows NSC CUBIC while the clear red bar shows our ns-3 CUBIC." [P65]
  4. State the finding in one sentence, often with "as expected" or "similarly": "This figure shows that in CUBIC cwnd reaches Wmax about the same time" [P72].
  5. Hedge or explain the gap in the next sentence: "Possible discrepancies for this are the custom TCP timestamps" [P73].
- Every distinct format used for statistics and numbers (quoted once each):
  - Thousands separators on large totals: "12,849,224 total bytes" [P64].
  - No separator on four-digit counts in the same sentence: "8865 packets" [P64] (inconsistent with the line above).
  - Spelled-out small counts in set-up: "one node transmitting to a receiver" [P63]; "two nodes (sender and receiver)" [P66].
  - Spaced units and a bare rate: "over a 5 Mbps link with a delay of 40 ms" [P63]. One unspaced exception: "a 40ms delay" [P66].
  - Decimal error rate in scientific-like plain form: "an error rate of 0.000001" [P63].
  - Percent with "about" and ranges: "about 25% use TCP CUBIC" [P2]; "about 5% to 15%" [P5].
  - Digit-count ranges: "t ranges from 2 to 5 digits" [P69].
  - Counts of "exactly" for emphasis: "exactly 10" [P63].
- No descriptives (no M, SD, mean), no inferential tests, no effect sizes, no error bars. Each result is one run.
- Tense, person and hedging in results: past for what the authors did ("we first ran the application using NSC") [P63]; present for what the system or figure produces ("NSC CUBIC transmits 8864 packets") [P64]. The first person is "we" for procedure and "our" for the system. Hedging is short and placed after the number: "may results in greater differences as the simulation time runs longer" [P65]; "is likely due to" [P67]; "appears the same" [P71].
- Number load: values live mostly in prose (Section 7) and in two tables (Table 1 and Table 2, referenced at [P67] and [P68]); figures carry the cwnd curves, which the prose describes rather than quotes. A typical results sentence carries 2 to 4 numbers. The most number-dense prose sentence: "The receiving statistics are similar to the transmission, with NSC CUBIC receiving 8851 packets and 12,829,724 bytes and our CUBIC receiving 8852 packets and 12,829,760 bytes." [P64] (eight numbers, one sentence; the quotation is the stock phrase "NSC CUBIC receiving 8851 packets and 12,829,724 bytes").

## C. Characteristic words
Non-topic words and short phrases, most distinctive first. Counts are rough.
1. However (about 8 sentence-initial): "However, we can compare the overall performance of both simulations." [P62]
2. Since (about 6): "Since BIC depends on the RTT to change cwnd" [P17]; "Since the two simulation scenarios are not identical" [P68]
3. While (about 7): "While TCP CUBIC can be used through these setups" [P12]; "While ns-3 includes support for new lower layer technologies" [P45]
4. Hence (about 4): "Hence, CUBIC maintains the same concave and convex patterns found in BIC" [P18]
5. Consequently: "Consequently, CUBIC does not lower cwnd as much as does NewReno during loss events." [P75]
6. Namely: "Namely, if CU-BIC would normally grow cwnd by less than the segment size" [P20]
7. Unfortunately (about 4): "Unfortunately, this task is far from a trivial cut and paste." [P14]
8. Instead (about 3): "Instead we implemented a standin for TCP timestamps" [P53]
9. Additionally: "Additionally, native implementations of other TCP protocols" [P81]
10. Further: "Further tests were run with higher transmission rates, depicted in Figure 4." [P65]
11. Next (sentence opener in methods): "Next, we analyze how ns-3 CUBIC calculates the CUBIC variables K, t and cnt." [P68]
12. Ideally: "Ideally TCP timestamps should be fully implemented and included in the TCP header." [P57]
13. Note (comma opener): "Note, SMSS is the sender’s maximum segment size." [Figure 8 caption]
14. Informally: "Informally, a jiffy is an unspecified, but short, amount of time." [P21]
15. In particular: "In particular, the ns-3 implementation produces a CUBIC-like cwnd growth pattern" [P80]
16. Albeit: "albeit only on some platforms" [P11]
17. Likely: "Some of this difference is likely due to the retransmissions" [P67]
18. Possible: "A possible difference is in the use of TCP timestamps." [P65]
19. Seemingly: "these seemingly small differences may results in greater differences" [P65]
20. Appears: "The standard handling of loss events appears the same for both" [P71]

Reporting verbs and noun for people, which are also characteristic: "found" (for a cited survey) [P5]; "show(s)" and "imply(ies)" for results ("results show", "implies a significant bitrate advantage"); "researchers and educators" [P45]; "network architects" [P15].

## D. Against the reference profiles
Rows with no clear evidence in this paper are left out. Counts are rough.

Mean sentence length | matches neither | sentences run long (often 20 to 30 words), and the ns-3 descriptions are clause-stacked; no count was taken, so this is a judgement, not a measurement
Short sentences (share) | matches advisor | very few short sentences; the shortest, such as "Informally, ..." [P21], are still about 11 words, so the share of short sentences looks low, close to the advisor's 8.4%
Paragraph | matches neither | about 60 to 80 words, 3 to 4 sentences, close to both profiles; no separate evidence of difference
One-sentence paragraphs | matches advisor | about 6 of about 75 body paragraphs (about 8%), which is nearer the advisor (24%) than the student (20%); e.g. [P9], [P41]
"we" per 1k words | matches neither | roughly 4 to 6 per 1k, above both profiles' values (2.8 and 3.26); "we chose instead to create a local method" [P57]
"our" per 1k words | matches neither | roughly 10 per 1k, well above both profiles (5.07 and 3.98); e.g. "our ns-3 CUBIC implementation" [P47]
Past-tense verb share | matches neither | mixed: past dominates the set-up and results ("we first ran", "Both simulations lost"); present dominates the intro and related work; overall share is unmeasured
Present-tense verb share | matches advisor | present for the intro, the background, the paper's own claims ("This paper introduces") [P79] and the system descriptions
Related work tense | matches advisor | present for how things work: "NSC supports four real world stacks" [P11]; past only for the specific cited finding "Yang et al. [9] found" [P5]
Hedges per 1k | matches student | roughly 4 to 8 per 1k by eye (may, likely, possible, seemingly, appears, perhaps), below the advisor's 12.0; "perhaps simply porting it into ns-3" [P14]
Subordinator-initial sentences | matches advisor | about 1 in 10 sentences opens with While, Since, Upon, After, Although: "Upon reaching ssthresh, TCP switches to the congestion avoidance phase" [P10]
Transition-initial sentences | matches advisor | about 8 to 10 of about 180 sentences (roughly 5%): "However," "Hence," "Consequently," "Next," "Additionally,"
"since" per 1k | matches advisor | about 1.5 per 1k (6 or so uses); "Since its initial introduction" [P13]
"while" per 1k | matches neither | about 1.5 to 2 per 1k, between the two profiles' values; no clear side
Citation rate per 1k | matches neither | about 12 per 1k, above both profiles (4.7 and 6.2); e.g. "[5]" repeated across [P5], [P6], [P15]
Oxford comma share | matches neither | no serial Oxford comma found in about six lists, for example "FreeBSD, OpenBSD, lwIP and Linux" [P11] and "Tahoe, Reno, NewReno and Westwood" [P5]
Spaced units ("25 ms") per 1k | matches advisor | mostly spaced: "a 5 Mbps link with a delay of 40 ms" [P63]; about 3 to 4 per 1k
"ms" per 1k / "milliseconds" per 1k | matches advisor | "ms" about 1 per 1k ("1 ms to 10 ms" [P21]); "milliseconds" never used
Decimals per 1k | matches neither | about 1 to 2 per 1k ("0.195%" [P36]; "0.000001" [P63]), below both profiles (5.9 and 3.7)
Headline N | matches student (partly) | small counts spelled out in set-up: "one node" [P63], "two nodes" [P66]; measured counts are numerals
Person noun | matches neither | "researchers", "educators", "architects"; no "users" or "players" [P45]
Caption style | matches student | fragment with final period, e.g. "Figure 1: Simple example of congestion window growth in TCP." (Figure 2 has no final period; one caption is multi-sentence)
Definition before use | matches neither | definitions are glossary lists in a block [P22 to P33] or inline in the running text ("epoch start is the time when...") [P19]; no separate definition sentence before a figure
Conclusion future work | matches neither | "Future work includes implementing TCP timestamps in ns-3" [P81]; "Future work would take the code" [P57]; not "Future work could" nor "Our future work is to"
Roadmap | matches student and advisor | one sentence, semicolon-joined: "Section 2 reviews basic TCP congestion control concepts; Section 3 briefly discusses prior related work" [P7]
Method sentence about the design | matches neither | "This paper presents the design and implementation of CUBIC in ns-3" [P6]; the evaluation is "provided via a demonstration" [P6], a passive that is neither "we designed and executed" nor "We assess ... via a user study"
Nominalizations per 1k | matches advisor | high, roughly 50 per 1k by eye (implementation, verification, validation, comparison, congestion, simulation)
Numbers per 100 words | matches neither | about 3 in the body overall, dense in Section 7 (5 to 6), sparse in the intro and related work

## E. If a writer with the student's habits imitated this paper
1. Writes the design sentence as a first-person action ("we designed and implemented CUBIC in ns-3"). This paper writes "This paper presents the design and implementation of CUBIC in ns-3" [P6] and passive verification ("is provided via a demonstration") [P6].
2. Puts the related work in past tense ("DCE and NSC allowed..."). This paper keeps the systems in present ("DCE and NSC allow a simulation to use...") [P11] and saves past for one cited finding ("Yang et al. [9] found") [P5].
3. Adds the serial Oxford comma (student's 86% habit). This paper does not: "FreeBSD, OpenBSD, lwIP and Linux" [P11].
4. Writes short, flat sentences and one-sentence paragraphs. This paper runs long, clause-stacked sentences joined by "which", "while" and semicolons, with few one-sentence paragraphs (about 8%) [P14, P18].
5. Writes a bare claim for each result ("Our ns-3 CUBIC transmits more data"). This paper marks the cause as a tentative guess: "A possible difference is in the use of TCP timestamps." [P65]
6. Under-cites. This paper cites the same source repeatedly, for CUBIC [5], Linux [1] and the survey [9] (about 12 citations per 1k), and attributes each mechanism to its source: "Ha et al. [5] is that traditional TCP..." [P15].
7. Adds descriptive statistics and tests to a single-run comparison. This paper reports one run per scenario and states totals, with no mean, SD or test: "results show for a 100 second simulation" [P64].
8. Opens paragraphs with "Also," "So," or "Additionally," style links, and rarely uses the subordinator openers this paper leans on ("While...", "Since...", "Upon reaching..."). This paper opens about 1 in 10 sentences with a subordinator and about 5% with a transition ("However", "Hence", "Consequently") [P10, P18, P75].

## F. Register and word choice
Academic vocabulary (formal, non-topic; plainer word in brackets):
1. albeit [although]: "albeit only on some platforms" [P11]
2. hence [so]: "Hence, CUBIC maintains the same concave and convex patterns" [P18]
3. consequently [as a result]: "Consequently, CUBIC does not lower cwnd as much" [P75]
4. namely [specifically]: "Namely, if CU-BIC would normally grow cwnd" [P20]
5. insure [ensure]: "to insure that the expression t - K is positive" [P38]
6. comprised [consists of]: "This is comprised by the bit shift" [P37]
7. magnifies [increases]: "This strategy magnifies the inherent unfairness" [P17]
8. accommodating [carrying]: "accommodating more traffic and faster transmission rates" [P15]
9. utilize [use]: "To more efficiently utilize the capacities of modern Internet links" [P16]
10. characterize [describe]: "To accurately characterize real world network behavior" [P5]
11. mimics [resembles]: "the ns-3 CUBIC mimics the key features of Linux CUBIC" [P1]
12. prevalence [popularity]: "Despite this prevalence, ns-3 does not" [P1]
13. stem from [come from]: "Some of these differences stem from differences in CPU architectures" [P59]
14. in comparison to [compared with]: "in comparison to Linux measurements" [P1]
15. undertaken [done]: "could be undertaken" [P81]

Nominal style (noun-heavy, nominalizations, verbatim):
1. "the design and implementation of CU-BIC" [P6]
2. "Verification and validation of our ns-3 implementation" [P1]
3. "the development of these congestion control algorithms" [P2]
4. "an extensive validation effort" [P14]
5. "a comparison of the variable t" [P69]
6. "the range of values seen for these variables" [P68]
7. "a major redesign from ns-2" [P14]
8. "the implementation details found in Linux" [P79]

Plain spots (conversational or deliberately simple):
1. "Unfortunately, this task is far from a trivial cut and paste." [P14]
2. "become a “black box” with unknown changes to cwnd" [P13]
3. "Informally, a jiffy is an unspecified, but short, amount of time." [P21]

Verbs (10 most used):
(a) Study and authors: presents, examines, compares, ran, verifies, validates, mimics, implements, recorded, edited.
- "This paper presents the design and implementation" [P6]
- "we can compare the overall performance of both simulations" [P62]
- "we first ran the application using NSC" [P63]
- "Evaluation of our ns-3 CUBIC verifies the implementation" [P80]
(b) Data: show, shows, performs, transmits, lost, sent, produces.
- "results show for a 100 second simulation" [P64]
- "This figure shows that in CUBIC cwnd reaches Wmax" [P72]
- "NSC CUBIC transmits 8864 packets" [P64]
- "Both simulations lost 10 packets" [P64]

One-sentence fingerprint (five sentences most likely to identify this author; 25 words or fewer, verbatim):
1. "Being independent of RTT, CUBIC relies instead on the time between consecutive congestion events to adjust cwnd." [P18]
2. "Consequently, CUBIC does not lower cwnd as much as does NewReno during loss events." [P75]
3. "A possible difference is in the use of TCP timestamps." [P65]
4. "Informally, a jiffy is an unspecified, but short, amount of time." [P21]
5. "This strategy magnifies the inherent unfairness experienced by TCP flows with long RTTs." [P17]
