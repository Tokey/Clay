# Voice: Traffic Analysis of Avatars in Second Life (C-Conf-2008_second-life)
claypool_lab | 2008 | Proceedings of the 18th ACM International Workshop on Network and Operating Systems Support for Digital Audio and Video (NOSSDAV)

Counts are rough (read by hand, not machine-counted). [P#] refers to the deep-read paragraph numbers.

## A. Section by section

### Abstract
- Moves: context (new interaction forms bring dynamic traffic) [P1 s1]; gap (little traffic work on virtual worlds) [P1 s2]; prior work (earlier results on bandwidth) [P1 s3]; contribution (confirm, then extend actions and object/avatar counts) [P1 s4]; findings (crowded, dense zones cost far more; fast motion costs more) [P1 s5-6]; implications (network planning, synthetic models) [P1 s7]
- Sentence shapes: 7 sentences, about 140 words, mostly 25-40 words. Openers: "New forms for interaction in virtual" [P1]; "Our results show that the population" [P1]; "Similarly, avatar actions that require fast motion" [P1]. Subjects are the phenomenon ("Earlier work", "the population"), not the authors. Present tense for findings, present perfect for prior work.
- Templates:
  - "While there have been numerous studies on {topic}, there has been little effort in {gap}."
  - "Our paper complements this work, first by {contribution}, then by {extension}."
  - "Our results show that {factor} have a dramatic effect on {outcome}."
- Quotes: "there has been little effort in understanding the traffic profile for virtual worlds." [P1]; "Our paper complements this work, first by confirming some earlier results" [P1]
- Numbers: none.

### Introduction
- Moves: definition of virtual worlds [P2 s1]; social and commercial relevance with a company example and citation [P2 s2-4]; user-scale numbers [P3]; contrast with games (limited, preset versus dynamic, user-extended) [P4]; prior traffic results [P5]; purpose and coined term [P6]; contribution list in one sentence [P7]; four numbered questions, each with a gloss and a parenthetical answer [P8-P12]; roadmap in one sentence [P13].
- Sentence shapes: 22-28 sentences, 25-40 words each. Openers: "Virtual worlds are computer-based simulations" [P2]; "While online games have been popular" [P4]; "However, preliminary study of Second Life" [P5]. Present tense for the paper's own aims; past for the prior reproduction target ("neither zone existed any longer").
- Templates:
  - "This paper {verb}s the {property} of {object}, which we call {term}."
  - "This paper makes {n} key scientific contributions in seeking answers to the following questions:"
  - "The rest of this paper is organized as follows: Section {n} provides {content}; Section {m} {content}."
- Quotes: "This paper investigates the network characteristics (the size and frequency of data sent and the overall bitrate), which we call turbulence" [P6]; "As such, the early results on Second Life must be viewed as tentative until they have been reproduced." [P8]
- Note: the numbered questions are the structural spine; the parenthetical answers ("Answer: Yes, in terms of general trends...") recur in the Conclusion.

### Related Work
- Moves: framing (Second Life is most like network games) [P14]; FPS studies, each a cited subject with a present verb and a result [P15]; MMO studies with numeric ratios [P16]; RTS study [P17]; gap (more users, user-added content) [P18]; closest prior Second Life work as reproduction target [P19]; the paper's distinct contribution [P20].
- Sentence shapes: about 20 sentences, present tense for cited work; the cited author is the subject. Openers: "Feng et al. analyze traffic from a busy Counter-strike server [5]" [P15]; "Kim et al. present traffic measurements of Lineage II [8]" [P16]. One past or perfect form for a general finding: "Study of network impact has generally found" [P5].
- Templates:
  - "{Author} et al. {analyze|present} {data} from {system} [{n}], {showing} {result}."
  - "Our work differs in that {our system}, {property}, can have more {unit} than {baseline}."
  - "Our work complements theirs by {reproducing} their results, while extending their work to {addition}."
- Quotes: "Claypool characterizes traffic from several popular RTS games [3]" [P17]; "Our work complements theirs by reproducing their results" [P20]

### Methodology
- Moves: five numbered steps with section pointers [P21]; four actions as a run-in list [P22]; zone choice, including the rejected 2x2 cell [P23-P24]; hardware, software and link [P25]; server architecture and which traffic is kept [P26]; capture length and exclusions [P27]; population counts and streaming switched off [P28].
- Sentence shapes: long and passive. Openers: "The following methodology was employed" [P21]; "Each experiment consisted of a Second Life user" [P22]; "Care was taken to not actually leave the zone of study" [P27]. Past for what was done ("was selected", "were collected", "was turned off"); present for stable facts ("Each simulator process manages one 256x256 meter zone"). "Our" appears in design reasoning ("Since our hypothesis is that ...", "our aim was to find").
- Templates:
  - "The following methodology was employed to {characterize} {object} in {setting}: 1. {step}; 2. {step}."
  - "Since our hypothesis is that {factor} {affect} {outcome}, our aim was to find {n} {units}."
  - "Based on {prior author} [{n}], {component} is not the bottleneck for a {client}."
- Quotes: "Since our hypothesis is that both objects and avatars affect the Second Life network traffic" [P24]; "Based on Fernandes et al. [6], a residential broadband connection is not the bottleneck for a Second Life client." [P25]; "Since the focus of our characterization is on the effects of avatars and objects in a virtual world" [P28]

### Results / Analysis (4.1-4.4)
- Moves: roadmap of measures [P30]; bandwidth by action then by zone, each a "Looking first/next at" comparison with a number and a cause [P31-P32]; comparison to prior work, same trend and different magnitude [P33-P34]; packet size: figure intro, action, zone, prior-work check [P35-P39]; inter-packet time: figure intro, general rate, exceptions [P40-P42]; comparison to online games via chosen representatives [P44-P45].
- Sentence shapes: about 45-50 sentences. Findings in present tense ("mobility (walking and flying) require substantially more bandwidth"); own comparisons in either tense ("the trends of our results are similar"). Openers: "Looking first at the actions," [P31]; "However, standing in a dense, crowded area" [P31]; "Looking next at the different zones," [P32]; "In general, upstream packet rates are about 20 packets per second" [P42]. The actor is the traffic or the zone, not the authors.
- Templates:
  - "Looking first at the {factor}, {level A} require {substantially} more {measure} (about {x-y} times more) than {level B}."
  - "However, {contrast case} still {verb} {measure} {condition}."
  - "This could be because {cause}, falling in between {range}."
- Quotes: "However, the magnitude of the difference is greater in our results (7-9 times) than in [6] (2.5 times)." [P34]; "This could be because the unpopular area studied by Fernandes et al. had few avatars but some objects" [P34]; "In all cases, packet rates are among the highest for teleporting" [P41]

### Discussion
absent (interpretation sits inside Results and Conclusion).

### Limitations
absent. The nearest caveat is in the Conclusion: "This suggests further work may be necessary before formal models of bandwidth use in Second Life can be constructed." [P47]

### Conclusion and Future Work
- Moves: restate purpose [P46]; answers to the four questions in order, numbers repeated, no new data [P47-P51]; implications for broadband choice and ISP capacity [P52]; three future-work sentences: private island [P53], caching and motion path [P54], induced latency [P55].
- Sentence shapes: short paragraphs. Future work is three "Future work could ..." sentences.
- Templates:
  - "This suggests {claim} plays a larger role in {outcome} than does {other factor}."
  - "Future work could {verb} {topic} with {condition}, examining the effects of {factor} on {users}."
- Quotes: "Future work could proceed with an experimental methodology similar to that in this paper" [P53]; "Future work could do controlled studies with induced latency" [P55]

## B. Results reporting

- Figure reading, step by step:
  1. Name the figure numbers and the plotted quantity, series and zones in order, closed by "respectively": "Figures 1, 2, and 3 depict cumulative distribution functions of the downstream packet sizes" [P35]
  2. Name the series: "The four trendlines are associated with standing, walking, flying and teleporting." [P35]
  3. Read the first comparison (action): "Looking first at the different actions, standing, in general, has the smallest packet sizes" [P36]
  4. Read the second comparison (zone): "Next comparing across zones, density and crowded both result in larger packet sizes" [P37]
  5. Anchor one value in prose: "There is a noticeable vertical jump in all the graphs at about 1100 bytes" [P37]
  6. Close against prior work: "Overall, the trends of our results are quite similar to those of Fernandes et al. [6]" [P39]
  - Second example: "Figures 4, 5, and 6 show the corresponding upstream packet size distributions." [P38]
  - Tables: Table 1 is introduced in the methods ("summarized in Table 1" [P24]); Tables 2-4 are read through their captions, which carry the claim while the body carries the numbers.
- Statistical and numeric formats (each once):
  - mean and SD in captions only: "Downstream Bandwidth - mean (stddev)" [Table 2 caption]
  - medians in captions: "Network Characteristics (median)" [Table 4 caption]
  - multiplier: "Dense, crowded zones have about 10 times the bandwidth and packet size" [P48]
  - hyphen range with unit: "many packets arriving at a rate of 3-10 packets per second" [P41]
  - spaced unit, no abbreviation: "about 1100 bytes" [P37]; spaced decimal unit: "a downlink capacity of 4.5 Mb/s" [P25]
  - sampling interval spelled out: "Bandwidth is calculated over 500 millisecond intervals" [Table 2 caption]
  - no significance test, p-value, effect size, or confidence interval anywhere.
- Tense, person, hedging: findings in present ("require", "has"); what comes before a number is a claim with a qualifier ("substantial", "considerable"); what comes after is a hedged cause ("most likely because the slower moving avatar does not receive object data as often" [P32]). Hedges are few (rough, about 5-6 per 1k words) and sit in causal explanations, not in claims. "our" is common; "we" is nearly absent (once, [P6]).
- Number load: values live in prose (ratios, ranges), captions (mean, SD, median) and tables; figures are described only in their first sentence. The abstract has no numerals; results prose carries about 3 numerals per 100 words. Densest sentence: "standing has a noticeably flatter distribution with many packets arriving at a rate of 3-10 packets per second and flying and walking having mostly 6-12 packets per second" [P41] (4 numerals). Small counts are spelled ("four key scientific contributions", "three zones").

## C. Characteristic words (20)

1. However, (contrast opener; about 7-8% of sentences): "However, it turns out that it is unusual for a zone" [P24]
2. Overall, (summary): "Overall, the trends of our results are similar" [P33]
3. Looking first at / next at (comparison opener): "Looking next at the different zones" [P32]
4. In general, (qualifier before a trend): "In general, upstream packet rates are about 20 packets per second" [P42]
5. Moreover, (addition): "Moreover, over half the packets arrive back-to-back" [P41] (source has an OCR break)
6. Similarly, (parallel point): "Similarly, avatar actions that require fast motion" [P1]
7. Thus, (inference from design): "Thus, three zones were settled upon" [P24]
8. Since (causal opener): "Since the focus of our characterization" [P28]
9. While (contrast clause): "While Second Life does support live audio and video streaming" [P28]
10. likely / most likely (hedge on cause): "most likely because the slower moving avatar" [P32]
11. could be because (hedge on a specific cause): "This could be because the unpopular area" [P34]
12. suggests (hedge on implication): "This suggests the number of other avatars in a zone plays a larger role" [P48]
13. tentative (hedge on prior results): "must be viewed as tentative until they have been reproduced" [P8]
14. somewhat (hedge on reproduction): "are somewhat reproducible" [P47]
15. noticeable / noticeably (comparison): "There is a noticeable step at around 150 bytes" [P38]
16. considerable / substantially (magnitude): "requires considerable bandwidth" [P32]
17. the latter / the former (anaphora pair): "when the former is in a dense area and the latter is in a sparse area" [P1]
18. In particular, (drill-down): "In particular, flying in a dense area, even when deserted" [P32]
19. In addition, (adds a constraint): "In addition, Fernandes et al. had not provided a characterization" [P23]
20. unfortunately, (conversational aside): "unfortunately, neither zone existed any longer" [P23]

## D. Against the reference profiles

Rough rows only; counts are estimates. Rows without clear evidence are skipped.

- Paragraph | matches both | about 65-70 words and 2-4 sentences per paragraph (rough)
- One-sentence paragraphs | matches neither | about 6 of about 55 (~11%), below both; "This paper makes four key scientific contributions" [P7]
- "we" per 1k | matches neither | about once in the paper ("which we call turbulence" [P6]), far below both
- "our" per 1k | matches neither | about 7-8 per 1k (rough), above both; "Our work complements theirs" [P20]
- Past-tense share | matches neither | past in methods ("were collected") and for prior results ("neither zone existed"), present for results; not counted
- Related work tense | matches advisor | present for cited work: "Kim et al. present traffic measurements of Lineage II [8]" [P16]
- Own earlier work | matches advisor | third person, present: "Claypool characterizes traffic from several popular RTS games [3]" [P17]
- Hedges per 1k | matches neither | about 5-6 per 1k (rough), below both; "could be because", "most likely" [P34, P32]
- Subordinator-initial | matches student | about 3% (rough): "Since our hypothesis is that" [P24]
- Transition-initial | matches neither | about 7-8% (rough), above the advisor 4.4%: "However," [P24], "Overall," [P33]
- "since" per 1k | matches neither | about 0.6 per 1k (rough), between the two values
- "while" per 1k | matches neither | about 1-2 per 1k (rough), below both
- Citation rate per 1k | matches advisor | about 6 per 1k (rough, about 20 bracketed citations): "Based on Fernandes et al. [6]" [P25]
- Oxford comma | matches neither | only about 3 of 10 serial lists take it; "bandwidth, packet size and inter-packet times" [P46] has none; "objects, land parcels, and terrain height-maps" [P26] has one
- Spaced units | matches advisor | about 3 per 1k (rough): "about 1100 bytes" [P37], "4.5 Mb/s" [P25]
- "ms" / "milliseconds" | matches neither | "ms" absent; "milliseconds" about 1 per 1k (captions, one heading)
- Decimals per 1k | matches neither | about 1 per 1k (rough), below both; "2.5 times" [P34]
- Person noun | matches advisor | "users" most common: "a Second Life user" [P22]; "players" only for generic games [P14]; "residents" is the Second Life term [P3]
- Descriptives | matches neither | "mean (stddev)" in captions only, no inline M and SD
- Effect sizes | matches advisor | none reported anywhere
- Caption style | matches neither | mixed: "Table 1: Second Life Zones Selected for this Study" (title case, no period); Table 2-3 captions are full sentences with final periods
- Definition before use | matches student | defined inside the figure paragraph: "Figures 1, 2, and 3 depict cumulative distribution functions" [P35]
- Conclusion future work | matches student | "Future work could ..." three times [P53-P55]
- Roadmap | matches both | one sentence, section pointers, semicolons [P13]
- Method sentence about design | matches neither | passive: "The following methodology was employed to characterize network traffic in Second Life" [P21]
- Numbers per 100 words | matches student | about 3 per 100 words in the body (rough)

## E. If a writer with the student's habits imitated this paper

1. Overuse "we" in methods and results ("we collected ..."). The paper uses passives ("was employed", "were collected", "was turned off" [P28]) and "our" nouns ("our results", "our focus" [P45]).
2. Write related work in the past ("Feng et al. found"). The paper uses present: "Feng et al. analyze traffic from a busy Counter-strike server [5]" [P15].
3. Write "ms" for times. The paper uses "500 millisecond intervals" in captions and "(milliseconds)" in headings; the text has no "ms".
4. State causes flatly. The paper hedges: "This could be because the unpopular area studied by Fernandes et al. had few avatars" [P34].
5. Add inline significance tests, effect sizes, or "(M = x, SD = y)" in the body. The paper reports only "mean (stddev)" in captions and "(median)" in Table 4.
6. Add the Oxford comma by habit (student 86%). The paper omits it: "bandwidth, packet size and inter-packet times" [P46]; "standing, walking and flying" [P34].
7. Call the population "players." The paper says "users" and "residents" for Second Life; "players" only for game genres [P14].
8. Write table titles as sentences ending with a period. The paper's titles are short, title-case, no period ("Table 1: Second Life Zones Selected for this Study").

## F. Register and word choice

- Academic vocabulary (formal word, then plainer alternative in brackets):
  1. characterize [describe]: "to characterize network traffic in Second Life" [P21]
  2. employed [used]: "The following methodology was employed" [P21]
  3. consisted of [had]: "Each experiment consisted of a Second Life user" [P22]
  4. depict [show]: "Figures 1, 2, and 3 depict cumulative distribution functions" [P35]
  5. conducted [done]: "is conducted for online games as a means of better understanding" [P12]
  6. substantially [a lot]: "require substantially more bandwidth" [P31]
  7. considerable [large]: "requires considerable bandwidth" [P32]
  8. magnitude [size]: "the magnitude of the difference is greater in our results" [P34]
  9. constitute [be]: "which may constitute a major percentage of data transmitted" [P54]
  10. preliminary [early]: "preliminary study of Second Life [6] shows" [P5]
  11. dramatic effect [big effect]: "have a dramatic effect on the network characteristics" [P1]
  12. tentative [not yet firm]: "must be viewed as tentative until they have been reproduced" [P8]
  13. in-between [between]: "in-between the other two areas" [P39]
  14. unfortunately [but]: "unfortunately, neither zone existed any longer" [P23]
  15. in order to [to]: "In order to better put the network characteristics" [P44]
- Nominal style (verbatim):
  1. "the focus of our characterization" [P28]
  2. "reproducibility is one of the main principles of the scientific method" [P8]
  3. "the ability of an experiment to be accurately replicated" [P8]
  4. "The simulator makes visibility calculations for each resident" [P26]
  5. "a residential broadband connection is not the bottleneck" [P25]
  6. "communication between Second Life clients and the server processes" [P26]
  7. "the magnitude of the difference" [P34]
  8. "the population and number of objects near an avatar" [P1]
- Plain spots: "a zone without objects is typically not interesting enough to draw a crowd" [P24]; "unfortunately, neither zone existed any longer" [P23]; "Second Life clients cache textures" [P54]
- Verbs, (a) what the study or authors do: investigates [P6], complements [P1, P20], characterize [P21], analyze and present [P15-P16], conducted [P12], selected [P24], measured [P11], consisted [P22], reproducing [P20], extending [P20]. Typical quotes: "This paper investigates the network characteristics" [P6]; "Our work complements theirs by reproducing their results" [P20]; "Each experiment consisted of a Second Life user" [P22]; "Claypool characterizes traffic from several popular RTS games [3]" [P17].
- Verbs, (b) what the data show: show [P1, P5], suggests [P47-P48], require [P31], depict [P35], has [P51], may be necessary [P47], reflects [Table 4 caption]. Typical quotes: "Our results show that the population and number of objects" [P1]; "This suggests further work may be necessary" [P47]; "mobility (walking and flying) require substantially more bandwidth" [P31]; "Figures 4, 5, and 6 show the corresponding upstream packet size distributions" [P38].
- One-sentence fingerprint (verbatim):
  1. "This paper investigates the network characteristics (the size and frequency of data sent and the overall bitrate), which we call turbulence" [P6]
  2. "However, it turns out that it is unusual for a zone to be sparse and crowded" [P24]
  3. "This could be because the unpopular area studied by Fernandes et al. had few avatars but some objects" [P34]
  4. "In all cases, packet rates are among the highest for teleporting, with most packets arriving at rate of 30-40 packets per second." [P41]
  5. "This suggests further work may be necessary before formal models of bandwidth use in Second Life can be constructed." [P47]
