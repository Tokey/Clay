# Voice: Implementation and Demonstration of a Credit-based Home Access Point (C-Conf-2010_chap-mm)
claypool_lab | 2010 | Proceedings of the ACM Multimedia Conference

Scope note: about 29 numbered paragraphs, roughly 95 sentences, roughly 1,900 words. Counts below are rough hand counts.

## A. Section by section

### Abstract [P1]
- Moves in order:
  - Trend: home devices and cheap wireless raise the number of wireless connections.
  - Problem: delay-sensitive apps degrade when they share the link with bulk transfers.
  - Gap: few AP mechanisms exist besides users classifying traffic by hand.
  - Solution: the paper names its system and what it does.
  - Evaluation: implemented as a Linux qdisc, compared with a traditional AP.
  - Claim: a one-line verdict on the comparison.
- Sentence shapes: 6 sentences, all single long sentences (about 25-35 words). Openers: "The increasing availability of", "While home user applications", "It has been shown that", "Unfortunately, there are few", "This work proposes a novel", "The comparisons demonstrate the". Present tense for the proposal; present perfect and passive for prior work ("has been shown"). Actors: the system ("CHAP"), "this work", "the wireless access point (AP)", "users". Parentheses for the acronym AP and the 802.11 standard.
- Templates:
  - "It has been shown that {group} sensitive to {property} suffer degraded performance when {condition}."
  - "{Gap}: there are few mechanisms available {where} to {goal} other than {workaround}."
  - "This work proposes a novel {system} that {feature}."
  - "The comparisons demonstrate the merits of our approach."
- Quotes:
  - [P1] "It has been shown that applications that are sensitive to delay, such as VoIP, remote login and online games suffer degraded performance"
  - [P1] "Unfortunately, there are few mechanisms available at the AP to mitigate these effects"
  - [P1] "The comparisons demonstrate the merits of our approach."

### Introduction [P2-P8]
- Moves in order:
  - P2 background: APs share one connection among many device types, each with its own QoS needs.
  - P3 bottleneck argument: where queues congest, with bandwidth figures for each hop, then a cited author.
  - P4 existing fixes: static port priorities, and the burden they put on users.
  - P5 limits of dynamic classification: new apps and changing connectivity.
  - P6 proposal: CHAP, its goal, its mechanism and its credit cost metric.
  - P7 contributions: prior NS-2 results [2], what this paper adds, numbered results "1)" and "2)".
  - P8 roadmap: one sentence, sections separated by semicolons.
- Sentence shapes: about 25 sentences, mean near 25 words. Openers that link back: "However, ISPs in general", "However, the average home user", "In particular, congestion", "Thus, given the same bandwidth", "For example, Hong Kong and Japan". Present tense for the field, past only for no case here. Cited author as actor: "Maier et al. suggest that". The paper as actor: "This paper extends these results by presenting". Numbers in running prose with units and conversions in parentheses: "(802.11g)".
- Templates:
  - "{Entity} offer capacities up to {x} {unit} ({standard}) to connected devices."
  - "{Author} et al. suggest that {claim} [{n}]."
  - "The primary goal of {system} is to {goal} in {setting}."
  - "{Our} {prior} simulation results [{n}] show that {system} provides {benefit} for {group}."
  - "The results show that in the presence of {condition}, {system}: 1) {claim}; and 2) {claim}."
- Quotes:
  - [P3] "Maier et al. suggest that wireless networks may already be the cause of the performance bottleneck in home networks [3]."
  - [P6] "The primary goal of CHAP is to improve overall application quality in home networks"
  - [P7] "The results show that in the presence of congestion, CHAP: 1) provides Web response times superior to FIFO"

### Related work
- absent as a heading. Prior work sits in P3-P5 (the introduction) and in one-line citations. Its tense is present ("suggest", "have been", "has demonstrated" in P24), which matches the advisor-style profile.

### Methodology or system [P9-P22, P24]
- Moves in order:
  - P9 (2.1): activity categories and shared traits of bandwidth and delay tolerance.
  - P10-P11 (2.2): analogy to OS schedulers; the NAT table as flow identifier; Figure 1 pointer.
  - P12: credit cost from channel usage time, with the rationale given as a "Therefore, in general" sentence.
  - P13-P14: credit boost, formula with symbols defined after it ("where i is the flow index").
  - P15-P17: Algorithm 1 walk-through by step number; prior details deferred to the earlier paper with a space excuse.
  - P18 (3): the comparison scenario and the FIFO baseline.
  - P19-P21 (3.1): Linux bridge and qdisc, emulated 802.11g timing, validation, an added 2 ms delay.
  - P24 (3.4): game choice, the threshold from prior work, the qstat and GeoIP tooling.
- Sentence shapes: system or algorithm as subject ("dequeue() selects and returns", "Step 1 finds the flow"). Present tense for mechanism, passive for implementation ("CHAP is implemented as a Linux Queuing Discipline"). "we" appears only at the points where the authors act on the testbed ("we emulated", "We use qstat"). Symbols and units are written inline. About 1 in 4 sentences carries a parenthesis.
- Templates:
  - "{Function} selects and returns the first {item} from the {flow} with the most {quantity}."
  - "{Quantity} is computed as {formula}, where {symbol} is {meaning}."
  - "Because of {difficulty}, we {workaround} using {mechanism} to {purpose}."
  - "Further details can be found in our earlier work [{n}]."
  - "We use {tool} to contact {server} and to act as a {role}."
- Quotes:
  - [P15] "Algorithm 1 summarizes the dequeue function for downstream traffic in pseudo code format."
  - [P20] "we emulated IEEE 802.11g frame transmission using a kernel timer interrupt to schedule packet departures."
  - [P12] "Therefore, in general, flows that drain credits more slowly have higher priority."

### Results or analysis [P23, P25, P26]
- Moves in order:
  - P23 setup: the condition with no competing download is stated first.
  - P23 baseline: per-site times for FIFO and CHAP as paired "x s and y s" values.
  - P23 effect: a percent increase under competing download, given in parentheses after each time.
  - P23 claim: CHAP "kept" the time low, with the sentence opening "On the contrary".
  - P23 pointer: a video footnote for the Web case.
  - P25 baseline: median ping for FIFO and CHAP with no download, then the share under the 150 ms threshold.
  - P25 effect: the shift under competing download, the median increase in ms.
  - P25 claim: CHAP "is able to keep server ping times comparable".
  - P26 repeat: the median is unchanged for CHAP and the video pointer.
- Sentence shapes: a condition opens most sentences ("In the absence of", "When loading Web sites", "When there is no competing download", "When there is a competing download"). Past tense for the Web page loads ("loaded", "increased"); present tense for the game ("increases", "stays", "is able"). Results are subject-led by the system name, not by "we". Few hedges. Sentences run long when they list four sites in one clause.
- Templates:
  - "When {condition}, the {metric} for {baseline} increased by {x}% to {y}%."
  - "{System} managed to keep {metric} low and close to {reference}."
  - "About {x}% of {metric} are under the playable threshold of {value} for both {A} and {B}."
  - "{Metric} for {system} stays the same at {value}."
  - "Available video recordings further illustrate differences in {metric} under these conditions."
- Quotes:
  - [P23] "On the contrary, CHAP managed to keep the Web response time low"
  - [P25] "CHAP, however, is able to keep server ping times comparable"
  - [P26] "The median ping time stays the same at 135 ms"

### Discussion
- absent as a section. Interpretation is folded into the results paragraphs (P25 "CHAP, however, is able to keep...") and into the conclusion.

### Limitations
- absent as a section. The emulated link is described as a set-up fact in P21 ("an additional wireless-emulation delay of 2 ms is added"), with no limitations paragraph. Scope limits appear only as future work in P29.

### Conclusion and future work [P27-P29]
- Moves in order:
  - P27 contribution restatement: "This paper introduces CHAP", with the mechanism summarized in one clause.
  - P27 novelty claim: "We are unaware of other access point queue management techniques ..."
  - P27 result summary: "CHAP has the potential to increase the quality of delay sensitive activities".
  - P28 system and evidence summary: "CHAP has been implemented in a Linux testbed"; results "suggest".
  - P29 future work: "Our ongoing work involves evaluating CHAP under a broader range" and a list of extensions.
  - P29 prototype plan: "A prototype implementation ... is planned to validate the emulation".
- Sentence shapes: present tense for claims; "The results suggest" for the summary of evidence. Future work uses "Our ongoing work involves". No "could" or "would" clauses.
- Templates:
  - "This paper introduces {system}, a {type} designed specifically to {goal}."
  - "We are unaware of other {type} that can {goal} without {cost}."
  - "The results suggest {system} provides {benefit} when compared with {baseline}."
  - "Our ongoing work involves evaluating {system} under a broader range of {conditions}."
- Quotes:
  - [P27] "We are unaware of other access point queue management techniques that can improve quality"
  - [P28] "The results suggest CHAP provides significantly lower loading times for Web browsing"
  - [P29] "Our ongoing work involves evaluating CHAP under a broader range of conditions and circumstances"

## B. Results reporting

- How a figure or table is brought in and read, step by step:
  1. Point to the figure in a sentence that names the panel and the measure: "Figures 5b and 5c provide the CDFs of all the server ping times recorded using FIFO and CHAP" [P25].
  2. Give the baseline values first, then the competing-download values, in the same sentence or the next.
  3. Read off a threshold or a percent: "About 70% of server ping times are under the playable threshold of 150 ms for both FIFO and CHAP" [P25].
  4. Close with the system's relative position: "CHAP, however, is able to keep ..."
  5. Point to the video in a separate sentence or footnote, never inside the numbers.
  - Captions are short noun-phrase fragments, with the explanation in running text, for example "Figure 4 compares average Web response time for five visits to each of the four Web sites" (caption text as extracted).
  - Figure 5a is referenced by panel letter in the sentence that describes it: "Figure 5a depicts the geographical locations of active Quake IV servers around the world in March 2010" [P24].
  - Table 1 is referenced once, in the setup sentence: "Table 1 indicates the composition of each Web site" (caption block).
- Every distinct format used for statistics and numbers (each quoted once):
  - Paired FIFO/CHAP seconds: "Google News loaded the fastest in 0.525 s and 0.514 s" [P23].
  - Seconds with a parenthetical percent: "Google News finished loading in 3.81 s (725%)" [P23].
  - Percent increase range: "the Web response times for FIFO increased by 400% to 800%" [P23].
  - Milliseconds with a median: "the median server ping times are 133 ms and 135 ms for FIFO and CHAP, respectively" [P25].
  - Share with threshold: "About 70% of server ping times" [P25].
  - Unit omitted once (inconsistent): "WSJ in 3.8 (112%)" [P23].
  - No means with SD, no test statistic, no effect size, no CI. The text says the "error bars ... represent the standard deviation" but never gives SD values.
- Tense, person and hedging in results:
  - Past for measured page loads; present for the game CDFs and the summary. Mixed within one section.
  - Person: no "we" in the results sentences; the system or the condition is the subject.
  - Before a number: the condition is stated first ("In the absence of the bulk file download, all the Web sites loaded in less than 5 seconds").
  - After a number: a one-clause judgment ("CHAP managed to keep the Web response time low and close to...") or a bare restatement.
  - Hedges are almost absent from the results. The only hedge-like verb is "suggest" in the conclusion ("The results suggest...") [P28].
- Number load:
  - Values live in prose, not in a table or figure list. Table 1 holds site sizes; figures hold the CDFs and bars.
  - A typical results sentence carries 3-6 numbers. P23 runs about 15-20 numbers per 100 words; P25 about 10-12.
  - Most number-dense prose sentence (fragment): "Google News finished loading in 3.81 s (725%), Yahoo in 11.11 s (778%), WSJ in 14.40 s (447%)" [P23].

## C. Characteristic words

Non-topic connectives, reporting verbs, hedges, linking phrases (rough counts across the paper):
1. however (sentence-initial and mid-sentence, about 5): "However, ISPs in general are providing increasingly faster broadband access" [P3]; "CHAP, however, is able to keep" [P25].
2. thus (1): "Thus, given the same bandwidth, flows with good connectivity use less credits" [P6].
3. therefore (1): "Therefore, in general, flows that drain credits more slowly have higher priority" [P12].
4. similarly (1): "Similarly, the more time the frames take to transmit" [P12].
5. in particular (1): "In particular, congestion queue build up along the network path" [P3].
6. in general (about 3): "ISPs in general are providing" [P3]; "in general, flows that drain" [P12].
7. on the contrary (1): "On the contrary, CHAP managed to keep the Web response time low" [P23].
8. while (about 5): "while maintaining overall network performance similar to that of a traditional FIFO AP" [P7].
9. since (1): "Since the AP is responsible for routing traffic" [P11].
10. because of (1): "Because of difficulties with the existing Linux codebase" [P20].
11. in the absence of (about 3): "In the absence of the bulk file download" [P23].
12. typically (about 3): "the wireless access point (AP) typically gives them all the same treatment" [P1].
13. suggest (about 3): "Maier et al. suggest that" [P3]; "The results suggest" [P28].
14. has demonstrated (1, present perfect): "Previous work has demonstrated that Quake requires round-trip times" [P24].
15. further (about 2): "to further illustrate the differences in browsing performance" [P23].
16. ensures (1): "This mechanism ensures nodes with poor connectivity" [P12].
17. unfortunately (1): "Unfortunately, there are few mechanisms available at the AP" [P1].
18. for example (1): "For example, Hong Kong and Japan have deployed residential connections" [P3].
19. about + number (about 4): "about 70% of server ping times" [P25]; "about 5 Mbps" [P21].
20. is able to (about 2): "CHAP, however, is able to keep server ping times comparable" [P25].
Also characteristic: "as follows:" (roadmap, P8); "are unaware of" (P27); "our ongoing work" (P29).

## D. Against the reference profiles

Rows with clear evidence only (rough counts; the paper is about 1,900 words):
- "we" per 1k words | matches student | about 4 "we" in ~1.9k words (about 2 per 1k), all tied to testbed actions ("we emulated", "We use qstat").
- "our" per 1k words | matches advisor | about 6 "our" ("our approach", "Our NS-2", "our earlier work" x2, "Our implementation", "Our ongoing work") = about 3 per 1k.
- Related work tense | matches advisor | present or present perfect: "Maier et al. suggest that" [P3]; "Previous work has demonstrated that Quake" [P24].
- Own earlier work | matches student | passive and "our earlier work" with passive verb: "has been validated against the simulations from our earlier work" [P21].
- Hedges per 1k | matches neither | about 8-9 hedges (may, likely, typically, in general, suggest) in ~1.9k words, about 5 per 1k, below both profiles.
- Subordinator-initial sentences | matches advisor | about 7 of ~95 sentences open with When/Since/Because/While/If, about 7%, above both profiles.
- Transition-initial sentences | matches advisor | about 7 of ~95 open with However, Thus, Similarly, Therefore, Unfortunately (about 7%), above both profiles.
- "while" per 1k | matches student | about 5 uses in ~1.9k words (about 2.6 per 1k).
- Citation rate per 1k | matches student | about 8 bracketed citations in ~1.9k words (about 4 per 1k), nearer the student profile.
- Oxford comma share | matches neither | no serial-comma use found in about 10 lists (e.g. "source address, source port, destination address, destination port and protocol" [P11]).
- Spaced units ("25 ms") per 1k | matches student | many spaced units ("133 ms", "150 ms", "5 seconds", "7 Mbps") in ~1.9k words, well above 9.6 per 1k.
- "ms" per 1k / "milliseconds" per 1k | matches student | "ms" about 5 per 1k; "milliseconds" absent.
- Decimals per 1k | matches student | about 20 decimals in ~1.9k words (about 10 per 1k), mostly in P23.
- Person noun | matches advisor | "users" throughout: "home users" [P2], "for users to find it playable" [P24]; "players" absent.
- Descriptives | matches neither | medians and ranges only ("the median server ping times are 133 ms and 135 ms"), no "(M = ..., SD = ...)" form.
- Effect sizes | matches advisor | none reported.
- Caption style | matches advisor | title fragments with no final period ("Figure 1: Characteristics of Network Applications"); captions run as prose paragraphs with final periods.
- Definition before use | matches advisor | a separate definition sentence before the results: "Web response time is the time a user must wait after clicking on a link or entering a URL" [P23 setup].
- Conclusion future work | matches advisor | "Our ongoing work involves evaluating CHAP under a broader range of conditions" [P29].
- Roadmap | matches advisor (same as student) | one sentence, semicolon-joined: "Section 2 provides ...; Section 3 describes ...; and Section 4 summarizes ..." [P8].
- Method sentence about the design | matches neither | passive system sentence instead of an active design claim: "CHAP is implemented as a Linux Queuing Discipline (qdisc)" [P18].
- Numbers per 100 words | matches neither | by eye above both profiles in results paragraphs (P23 about 15-20 per 100 words); whole paper roughly 5 per 100.

## E. If a writer with the student's habits imitated this paper

1. Writes "we designed and executed a user study" everywhere. This paper writes the system as subject: "CHAP is implemented as a Linux Queuing Discipline (qdisc)" [P18], with "we" only at testbed steps ("we emulated IEEE 802.11g frame transmission").
2. Adds a serial comma to every list. This paper uses none: "source address, source port, destination address, destination port and protocol" [P11].
3. Writes prior work in past tense ("found", "showed"). This paper uses present for prior work: "Maier et al. suggest that" [P3]; "Previous work has demonstrated that" [P24].
4. Reports means with SD in parentheses for every result. This paper gives medians and percentages only: "the median server ping times are 133 ms and 135 ms" [P25].
5. Hedges every claim ("appears to", "seems to", "could potentially"). This paper states results flatly ("CHAP, however, is able to keep server ping times comparable") and saves "suggest" for the summary [P28].
6. Calls the game players ("players", "gamers"). This paper says "users": "for users to find it playable" [P24].
7. Writes "Future work could ..." for future work. This paper opens "Our ongoing work involves evaluating CHAP under a broader range of conditions" [P29].
8. Uses few transitions (the student's profile). This paper opens the background and mechanism paragraphs with "However," "Thus," "Similarly," and "Therefore," so the imitator should keep one per paragraph in the background, not drop them: "However, ISPs in general are providing increasingly faster broadband access" [P3].

## F. Register and word choice

- Academic vocabulary (formal, non-topic, where a plainer word exists):
  1. mitigate (for reduce): "to mitigate these effects" [P1].
  2. superior to (for better than): "provides Web response times superior to FIFO" [P7].
  3. comparable (for similar): "keep server ping times comparable" [P25].
  4. preserving (for keeping): "while preserving the quality of delay insensitive activities" [P27].
  5. proportional relationship (for link): "there is a proportional relationship between each activity's bandwidth usage" (caption, Figure 1).
  6. drain (for use up): "flows that drain credits more slowly" [P12].
  7. expand to fill (for grow to use): "applications that expand to fill the available capacity" [P1].
  8. deployed (for offered): "Hong Kong and Japan have deployed residential connections" [P3].
  9. emulated (for imitated): "we emulated IEEE 802.11g frame transmission" [P20].
  10. validated against (for checked against): "has been validated against the simulations" [P21].
  11. ensures (for makes sure): "This mechanism ensures nodes with poor connectivity" [P12].
  12. on the contrary (for in contrast): "On the contrary, CHAP managed" [P23].
  13. eliminate the need for (for remove): "designed to eliminate the need for explicit classification" [P1].
  14. retains and manages (for keeps): "CHAP retains and manages credits for all flows" [P27].
  15. accomplished (for achieved): "These application quality improvements are accomplished without per-application configuration" [P7].
- Nominal style (noun-heavy phrases on -tion, -ment, -ance, -ity, -ence, -ness, verbatim):
  1. "a new queue management scheme" [P6].
  2. "application quality improvements" [P7].
  3. "an additional wireless-emulation delay of 2 ms" [P21].
  4. "Quality-of-Service (QoS) requirements" [P2].
  5. "an evaluation of an implementation of CHAP" [P7].
  6. "the performance bottleneck in home networks" [P3].
  7. "IEEE 802.11g frame transmission" [P20].
  8. "minimal configuration and no explicit classification" [P6].
- Plain spots (deliberately conversational):
  1. "Unfortunately, there are few mechanisms available at the AP" [P1].
  2. "In this situation, it is better not to give priority to flows with poor connectivity" [P5].
  3. "the home user would typically favor browsing and gaming over a bulk file download which can happen in the background" [P18].
- Verbs:
  (a) What the study or authors do (top 10): propose ("This work proposes a novel home access point" [P1]); compare ("This section compares CHAP against FIFO" [P18]); implement ("CHAP is implemented as a Linux Queuing Discipline" [P18]); emulate; extend ("This paper extends these results" [P7]); present ("by presenting an evaluation" [P7]); introduce ("This paper introduces CHAP" [P27]); summarize ("Algorithm 1 summarizes the dequeue function" [P15]); evaluate ("evaluating CHAP" [P29]); use ("We use qstat" [P24]).
  (b) What the data show (top 4 typical with quotes): show ("The results show that in the presence of congestion" [P7]); suggest ("The results suggest CHAP provides significantly lower loading times" [P28]); increase ("the Web response times for FIFO increased by 400% to 800%" [P23]); keep ("CHAP, however, is able to keep server ping times comparable" [P25]). Also: demonstrate ("The comparisons demonstrate the merits" [P1]), stays ("stays the same at 135 ms" [P26]), shifts ("the CDF of server ping times shifts to the right" [P25]).
- One-sentence fingerprint (verbatim, 25 words or fewer, with [P#]):
  1. "CHAP uses wireless channel usage time as the credit cost metric for each flow." [P6]
  2. "High bandwidths to homes make the wireless APs the most likely source of the bottleneck link." [P3]
  3. "Quake IV is a first person shooter, a genre of fast paced, highly interactive online games." [P24]
  4. "CHAP, however, is able to keep server ping times comparable to the ping times in the absence of bulk file download." [P25]
  5. "we emulated IEEE 802.11g frame transmission using a kernel timer interrupt to schedule packet departures." [P20]
