# Voice: Treatment-Based Traffic Signatures (C-Conf-2007_cube)
claypool_first | 2007 | IMRG Workshop on Application Classification and Identification (WACI), Conference

Note: the extracted text has no abstract, no methods/results/discussion headings and no limitations or future-work section. Its only labelled blocks are "Front", a numbered classifier list, a numbered treatment list and the captions. The blocks below follow the paper's own structure. Counts are rough: about 38 sentences and about 1,000 words in the body.

## A. Section by section

### Abstract
- absent (not in the extracted text).

### Introduction (the "Front" block, P1-P5)
- Moves in order:
  - P1 problem setup: WLAN applications have diverse QoS needs, and contending traffic degrades them, with examples (streaming bandwidth estimates, VoIP jitter).
  - P2 remedy: a 'smart' AP would fix this, but it first needs traffic signatures; states the research approach.
  - P3 related work: compresses prior signature work into one paragraph, citing Roughan [4], BLINC [2] and a bracketed group [1, 3, 5, 6].
  - P4 positioning: "Rather than classify applications" contrast, then two numbered distinctions and a Web example.
  - P5 objective: research objective, then the proposal and the three-item list lead-in.
- Sentence shapes: about 6 of 15 sentences in the front matter open with the subject noun or a pointer ("As depicted in Figure 1,"). Quoted openings:
  - "As depicted in Figure 1," [P1]
  - "One solution to these performance issues" [P2]
  - "However, prior to designing such an AP" [P2]
  - "Roughan et al. [4] define signatures" [P3]
  - "Rather than classify applications, our approach" [P4]
  - "Thus, we propose traffic characterization" [P5]
- Tense: present throughout, including cited work ("define", "classifies", "focuses"). No past-tense verbs found.
- Actors: "applications", "a 'smart' Access Point", "our approach", "our research objective", "we" (2 uses).
- Voice: mostly active; passives appear where the treatment is the subject ("can be applied", "are mapped").
- Length: sentences run about 20-30 words. Acronyms are defined in parentheses on first use ("(WLANs)", "(AP)").
- Templates:
  - "{Problem} can degrade performance for one or more of the {applications}." (about 17 words)
  - "One solution to these {problems} is a {system} that {improves X}." (about 16 words)
  - "{Approach} is a topic of recent study." (8 words)
  - "Rather than {classify X}, our approach concentrates on {Y}." (about 13 words)
  - "Thus, we propose {approach} based on {n} {things}:" (about 10 words)
- Quotes:
  - "A major component of this research approach is developing representative traffic signatures" [P2]
  - "Deriving traffic signatures that move beyond simple, error-prone, port-based heuristics is a topic of recent study." [P3]
  - "Both are instances of the same application" [P4]

### Related work (inline in P3; no heading)
- P3 is a single three-sentence paragraph. Each cited system is the grammatical subject with a present-tense verb, followed by a one-clause summary: "BLINC [2] classifies hosts rather than individual flows".
- Groups of citations are handled in one bracket and one clause: "Other work [1, 3, 5, 6] focuses on accurate identification of the applications themselves." [P3]
- Own work is not cited in this paper.

### Methodology or system (classifiers and treatments, P6-P14)
- Moves in order:
  - P6 classifier 1 ("Nature of Reverse Traffic"): a question defines the axis, then a "Response-based ... means that" definition, then examples (TCP, DNS, RPC).
  - P7 classifier 2 ("Packet Size Tendency"): the same question form, then a comparison with prior work ("similar to ... [4], but examines"), then the interpretation.
  - P8 classifier 3 ("Transmission Spacing"): question form, a "while the former ... the latter" contrast, then a single caveat and a "we believe" justification.
  - P9 integration: the classifiers "form axes in a classification space"; application overlays; "multiple classification" argued as a feature; the key point stated.
  - P10 treatments: introduced as "general approaches" that map to techniques; ALLCAP labels and range markers.
  - P11-P14 four numbered treatments ("1. Drop packets." to "4. Space packets."), each giving the qualifying flow type, the action, and when it is appropriate.
- Sentence shapes: bold-style numbered labels ("1. Nature of Reverse Traffic.") followed by a question. Modal "can be" is the most frequent verb frame in the treatment paragraphs.
- Templates:
  - "{Packets} within {flow type} can be {treatment} if needed as these applications are more robust to {issue}." (about 20 words)
  - "{Feature} is indicative of {class} that require {property}." (about 12 words)
  - "Is the {traffic} {A} or {B}, and is the {traffic} that {Y}?" (question-form definition)
  - "This treatment is appropriate for {class} that need {property}." (about 13 words)
- Quotes:
  - "Packets within non-response-based flows can be dropped if needed" [P11]
  - "Congestion and queuing are potential impediments to correct determination of this classifier" [P8]
  - "These treatments represent general approaches that can be applied to packets" [P10]

### Results or analysis
- absent. No data, measurements, evaluation or statistics. The nearest analysis is the figure-reading passage in P9 (see B).

### Discussion
- absent as a section. P9 contains the closest argument: "it is instead a feature as it properly indicates that not all instances of an application need be treated in the same manner" [P9] (quote shortened to fit the 25-word limit: "it is instead a feature as it properly indicates").

### Limitations
- absent as a heading. P8 carries the one caveat in a single sentence ("Congestion and queuing are potential impediments ...") and then rebuts it with "we believe the long-term nature of these applications makes classification feasible" [P8].

### Conclusion and future work
- P15 is the only closing paragraph (two sentences). It states the open component: "In another component of our work these four treatments are mapped to specific techniques" [P15].
- No "Future work could" and no "Our future work is to" sentence. The paragraph closes on a summary: "In summary, we believe our classification demonstrates the desirability of developing a signature approach" [P15].

## B. Results reporting
- There is no results section, no table and no statistic. Two figures are cited in the text; neither is reported with values.
- How a figure is brought in and read (three steps, from the text only):
  1. Pointer: "As depicted in Figure 1," [P1] or "shown in the cube of Figure 2" [P9].
  2. Encoding: the text says what the figure marks, for example "overlaid as shaded areas on the face of the cube" [P9] and the ALLCAP treatment labels with range markers [P10].
  3. Gloss: the text states the purpose of the figure, not its values: "The key point in showing the application classification in Figure 2" [P9] is followed by "not so much to classify the applications as it is to indicate the expected range of instances".
- Formats used for numbers and references (each quoted once):
  - Bracketed numeric citation groups: "Other work [1, 3, 5, 6] focuses on accurate identification" [P3].
  - Inline enumeration with parentheses: "1) Different applications with the same QoS requirements should receive equivalent network treatments." [P4]
  - Bold-label numbered lists: "1. Nature of Reverse Traffic." [P6]
  - Title-case caption: "Figure 2: Possible Treatments Based on Classification" [captions]
  - Parenthetical acronyms and examples: "streaming video (VoD) and audio (VoIP) applications" [P14].
  - Counts spelled out in words: "three classifiers" [P5]; "Four types of treatments are shown" [P10]; "The distinction is two-fold" [P4].
- Tense, person and hedging in results-style prose: present ("is shown", "are shown"). Before a figure, a pointer. After it, a qualitative gloss. Hedges are "can", "may", "likely", "potential", and "we believe" (twice).
- Number load: no values are given in prose, tables or figures. A typical sentence carries 0-1 numbers, mostly citation brackets or figure numbers. The most number-dense prose sentence is "Other work [1, 3, 5, 6] focuses on accurate identification of the applications themselves." [P3] (four citation numbers in one sentence).

## C. Characteristic words (20)
1. "Rather than" - "Rather than classify applications, our approach" [P4]; used again in P9.
2. "instead" - "it is instead a feature" [P9]
3. "For example," - "For example, interactive applications, such as Telnet or DNS" [P9]
4. "Thus," - "Thus, we propose traffic characterization" [P5]
5. "In summary," - "In summary, we believe our classification" [P15]
6. "However," - "However, prior to designing such an AP" [P2]
7. "as depicted" - "As depicted in Figure 1" [P1]
8. "can be" - "can be dropped if needed" [P11]
9. "indicative of" - "is indicative of applications that require" [P8]
10. "a topic of recent study" - [P3]
11. "the nature of" - "the nature of traffic due to specific applications" [P4]
12. "we believe" - "we believe the long-term nature" [P8]; "we believe our classification" [P15]
13. "potential" - "potential impediments to correct determination" [P8]
14. "likely" - "are likely dominated by full packets" [P7]
15. "represent" - "These treatments represent general approaches" [P10]
16. "the key point" - "The key point in showing the application classification" [P9]
17. "in terms of" - "in terms of the nature of the traffic" [P5]
18. "plethora of" - "a plethora of user applications" [P1]
19. "a major component of" - "A major component of this research approach" [P2]
20. "map directly to" - "they map directly to techniques" [P10]

## D. Against the reference profiles
- Mean sentence length | matches advisor | about 22-25 words per sentence (rough, not counted per sentence)
- Short sentences (share) | matches advisor | about 2 of 38 sentences under 10 words, roughly 5% (rough)
- Paragraph | matches advisor | paragraphs run from about 25 to about 170 words; not counted exactly
- One-sentence paragraphs | matches neither | 1 of 15 paragraphs (P5); both profiles are 20-24%
- "we" per 1k | matches advisor | about 3 per 1k ("we propose", "we believe" x2)
- "our" per 1k | matches advisor | about 4 per 1k ("our approach", "our research objective", "our work", "our classification")
- Past-tense verb share | matches advisor | no past-tense verbs found
- Present-tense verb share | matches advisor | "is", "are", "can" dominate throughout
- Related work tense | matches advisor | "Roughan et al. [4] define signatures"; "BLINC [2] classifies hosts"
- Hedges per 1k | matches advisor | about 12 per 1k ("can" x5, "may", "likely" x2, "potential" x2, "we believe" x2; rough)
- Subordinator-initial | matches advisor | about 2-3 of 38 sentences ("As depicted", "While the former", "Rather than"), roughly 6%
- Transition-initial | matches neither | about 5 of 38 ("However,", "Thus,", "For example," x2, "In summary,"), roughly 12%, above both profiles
- "since" per 1k | matches student | zero uses
- "while" per 1k | matches neither | one use ("While the former often indicates ...") in about 1,000 words
- Citation rate per 1k | matches advisor | about 7 per 1k (citation numbers in P3 and P7)
- Oxford comma share | matches neither | three serial lists, none with a comma before the final "and" ("social, functional and application level", "wireless, network and transport network layers"); 0%
- Person noun | matches neither | no "players" or "users"; "user" appears only as an adjective, twice ("user applications", "user-level QoS concerns")
- Caption style | matches advisor | "Figure 2: Possible Treatments Based on Classification" (6 words, no final period)
- Definition before use | matches student | classifiers are defined inline in their own paragraphs (P6-P8), with no separate definition sentence before the figure paragraph
- Conclusion future work | matches neither | no future-work sentence; P15 says "In another component of our work"
- Method sentence about the design | matches advisor | "Thus, we propose traffic characterization based on three classifiers" [P5]
- Nominalizations per 1k words | matches student | about 40 per 1k ("characterization", "identification", "classification" x5+, "determination", "distinction"; rough)
- Numbers per 100 words | matches neither | about 2 per 100 words, mostly citations and figure numbers; counts are spelled out

## E. If a writer with the student's habits imitated this paper
1. Past tense for cited work. The student writes "found" and "showed"; this paper writes "Roughan et al. [4] define signatures" and "BLINC [2] classifies hosts".
2. A serial comma. The student uses one in most lists; this paper writes "social, functional and application level" with no comma before "and".
3. Declarative definitions. The student would write "Response-based traffic is ..."; this paper asks "Is the traffic uni- or bi-directional ...?" and then answers it.
4. Under-hedging. The student writes fewer hedges (9.6 per 1k vs 12.0); this paper hedges with "can", "may", "likely", "potential", and "we believe" in the places where it claims the least.
5. Digits for counts. The student would write "2 classifiers" or "4 treatments"; this paper spells them out: "three classifiers", "Four types of treatments", "two-fold".
6. Full-sentence captions. The student's captions end with a period; this paper uses title-case noun phrases with no final period.
7. Results-style claims without a figure pointer. This paper introduces every figure with a pointer ("As depicted in Figure 1,") and then says what the reader should take from it.
8. Object labels in the wrong place. The student names the study as the actor ("we designed and executed a user study"); this paper names the proposal as the actor ("we propose ... based on three classifiers") and keeps the applications as the subject of most sentences.

## F. Register and word choice
- Academic vocabulary (15), each with a quote of 12 words or fewer:
  1. "plethora of" (plain: "lots of") - "a plethora of user applications"
  2. "concurrently" (plain: "at the same time") - "concurrently support a plethora"
  3. "contending for" (plain: "competing for") - "Wireless traffic flows contending for resources"
  4. "impediments" (plain: "obstacles") - "potential impediments to correct determination"
  5. "facilitate" (plain: "help") - "to facilitate classifying WLAN traffic"
  6. "subsequent" (plain: "later") - "subsequent network treatments"
  7. "indicative of" (plain: "a sign of") - "is indicative of applications that require"
  8. "exhibit" (plain: "show") - "exhibit response-based, non-full packet traffic"
  9. "represent" (plain: "are") - "These treatments represent general approaches"
  10. "desirability" (plain: "value") - "the desirability of developing a signature approach"
  11. "retransmissions" (plain: "resends") - "Drops done to response-based flows incur retransmissions"
  12. "characterization" (plain: "description") - "traffic characterization based on three classifiers"
  13. "depicted" (plain: "shown") - "As depicted in Figure 1"
  14. "error-prone" (plain: "unreliable") - "simple, error-prone, port-based heuristics"
  15. "robust to" (plain: "tolerant of") - "are more robust to lost data"
- Nominal style (8 noun-heavy phrases, verbatim):
  1. "traffic characterization based on three classifiers" [P5]
  2. "accurate identification of the applications themselves" [P3]
  3. "correct determination of this classifier" [P8]
  4. "the desirability of developing a signature approach" [P15]
  5. "classification based on the average packet size" [P7]
  6. "a better and more effective matching strategy" [P5]
  7. "Drops done to response-based flows incur retransmissions" [P11]
  8. "in a classification space for both applications and potential treatments" [P9]
- Plain spots (3):
  1. "it is instead a feature" [P9]
  2. "Both are instances of the same application" [P4]
  3. "can be pushed ahead to reduce latency" [P13]
- Verbs (10 most used): (a) what the authors do: propose, develop, believe, concentrate, examine, facilitate. (b) what the claims show: indicate, exhibit, demonstrate, represent.
  - Propose: "Thus, we propose traffic characterization based on three classifiers:" [P5]
  - Believe: "we believe the long-term nature of these applications makes classification feasible" [P8]
  - Indicate: "it properly indicates that not all instances of an application need be treated" [P9]
  - Demonstrate: "our classification demonstrates the desirability of developing a signature approach" [P15]
- One-sentence fingerprint (5 sentences, verbatim, 25 words or fewer):
  1. "In summary, we believe our classification demonstrates the desirability of developing a signature approach" [P15]
  2. "Rather than this 'multiple classification' being a problem with the approach, it is instead a feature" [P9]
  3. "Rather than classify applications, our approach concentrates on the nature of traffic" [P4]
  4. "the latter pattern is indicative of applications that require a steady data rate" [P8]
  5. "Instances of other applications, such as Web or Games, span multiple portions of the classification cube." [P9]
