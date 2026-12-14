# Voice: User-Centered Network Measurement (C-TR-2007_07-08-user-centered-network-measurement)
claypool_first | 2007 | Technical Report WPI-CS-TR-07-08

Scope note: this is a position and architecture paper. It has no measured results, no user study and no limitations section. Counts below are rough (the text is about 3k words and about 48 paragraphs).

## A. Section by section

### Abstract [P1]
- Moves in order: (1) problem: traditional measurements miss what most users see; (2) position: a new user-centered platform is needed; (3) contribution: a platform taxonomy and a three-pronged platform; (4) claim: a continuum of options plus application-oriented experiments is needed; (5) stakes: insight informs future Internet design.
- Sentence shapes: 6 sentences, one paragraph. Openers: "With the dramatic growth in Internet access" (P1), "Our position is that a new user-centered" (P1), "This work defines a network measurement platform" (P1), "This continuum of options, along with" (P1). Mostly present tense, active, "this work" or "our position" as actor. Sentences run 17 to 27 words.
- Templates:
  - "{Trend} has made traditional {measurements} increasingly exclude {population}." (P1 pattern)
  - "Our position is that a new {platform} is needed to include {population}."
  - "This work defines a {platform} taxonomy to motivate a {n}-pronged {platform}."
  - "This continuum of options, along with {experiments}, is needed for an effective platform."
- Quotes:
  - "Our position is that a new user-centered network measurement platform is needed" [P1]
  - "This work defines a network measurement platform taxonomy to motivate a three-pronged network measurement platform" [P1]
  - "Insight obtained from this platform is critical to inform future Internet design choices." [P1]

### Introduction [P2-P7]
- Moves in order: (1) define the term: "A network measurement platform is a system of Internet nodes and software" [P2]; (2) prior paradigm and the shift to hidden users, with a "however" turn [P2]; (3) position on GENI-style next-generation design [P2]; (4) prior recognition of the need, citing an NSF session and "Previous work [1] laments" [P3]; (5) critique of existing platforms in one long paragraph, ending on "ad hoc" approaches [P4]; (6) overview of the three-pronged approach [P5]; (7) "Hence" restatement of the position [P6]; (8) roadmap [P7].
- Sentence shapes: about 6 of 25 sentences open with a subordinator or transition ("While existing...", "While this user-centered...", "However, with...", "Hence, our position...", "Due to these platform limitations..."). Openers "To highlight relative strengths" [P5], "The remainder of this paper is organized" [P7]. Present tense for own work; present tense for cited platforms too ("Previous work [1] laments"). Sentences often 25 to 35 words, with long apposition and inline bracket citations. Active voice dominant; "this paper" and "our position" act.
- Templates:
  - "While {existing platforms} have several desirable features, they do not satisfy {future need}."
  - "Due to these {limitations}, previous {studies} have typically employed {approach}."
  - "To highlight {strengths and weaknesses} of {platforms}, this paper introduces a {taxonomy}."
  - "Hence, our position is that a {continuum} of {options} is necessary for {goal}."
- Quotes:
  - "While existing network measurement platforms have several desirable features, they do not satisfy future needs." [P4]
  - "ask my friends" approaches to participation that yield measurements from a limited number of vantage points [P4]
  - "Hence, our position is that a continuum of options that includes application-oriented tests are necessary components" [P6]

### Related work: taxonomy and existing platforms [P8-P21]
- Moves in order: (1) taxonomy preview with three entities [P8]; (2) define Measurement Points and list dimensions (source, location, incentive, impediment, metric) as lettered items [P9-P14]; (3) define Clients and Analysts, each as a short "If ... then ..." rule [P15-P16]; (4) dedicated-infrastructure platforms, PlanetLab and Archipelago [P17-P19]; (5) open platforms, NETI@home, DIMES, DipZoom [P20]; (6) incentive platforms, Gomez and speedtest services [P21].
- Sentence shapes: taxonomy items are short conditionals, many opening with "If" or "Otherwise" ("If any user machine connected to the Internet can be an MP then the platform source is open." [P10]). Platform descriptions are present tense and third-person with the platform as subject: "Archipelago [6] provides open access" [P18]; "The NETI@home [13] platform collects TCP/UDP usage data" [P20]. Authors do not appear as actors in this section.
- Templates:
  - "{Platform} [{cite}] provides {feature} to {data} collected from {scope}."
  - "The {platform} [{cite}] {verb}s {data}, but without {property}."
  - "If {condition} then {classification}. Otherwise, it is {other class}."
  - "The distinguishing characteristics of this {class} are {feature} and {restriction}."
- Quotes:
  - "The permanent nature of these nodes means they are located in commercial settings." [P17]
  - "Measurement platforms in this class are primarily characterized by the lack of limitations on which nodes can become Measurement Points." [P20]
  - "If the incentive is only voluntary then there is none." [P12]

### Methodology or system: the three-pronged architecture [P22-P38]
- Moves in order: (1) goal and the decision to "employ three techniques" [P22]; (2) WHIM, the dedicated wireless laptop, with a comparison to PlanetLab [P27-P29]; (3) WHIM Linux and MadWifi, active plus passive sniffing [P30-P31]; (4) "properties" of WHIM, pros and cons in one sentence [P32]; (5) HMN Exe, with workloads and a "key challenge" paragraph [P33-P36]; (6) HMN Flash/Java, a restricted but easy option [P37-P38]; (7) architecture overview and Figure 1 [P24-P26], placed between the two halves of the section.
- Sentence shapes: present tense for what the system does ("WHIM allows clients to run arbitrary experiments"; "The WHIM MP runs the experiments serially"). Some sentences open with "In general," [P27], "In particular," [P29], "Thus," [P29]. Passive appears for design choices ("must be provided", "is enforced by the WHIM MP"). Authors speak as "we" only in the scope sentences: "we employ three techniques" [P22], "we have begun developing" [P38]. Sentences are long (25 to 35 words) and carry parenthetical asides such as "(see Section 2)" [P24] and "(that may be running experiments)" [P29]. Trade-offs are framed as contrasts with "although", "however", "in contrast".
- Templates:
  - "{Technique} allows {clients} to run {experiments} on {setting}."
  - "{Technique} gets {feedback} from individual users with respect to which {applications} to monitor."
  - "Although {technique A} yields more information than {technique B}, it requires {cost} that will lower {outcome}."
  - "This reduces potential overhead caused by {source} that can impact {measurement}."
- Quotes:
  - "Although HMN Exe yields more information from the MP than HMN Flash/Java, it requires a higher user trust level that will lower user participation." [P23]
  - "Thus, remote access is not needed." [P29]
  - "The use of a dedicated machine and vetting of experiments reduces security and resource protection concerns." [P28]

### Results or analysis: Section 4, Experiments [P39-P42]
- Moves in order: (1) the key question is "how well it works" for public and home experiments, then a scope sentence [P39]; (2) wireless traffic characterization, with prior CRAWDAD work and a gap [P40]; (3) active measurements in a representative setting, versus PlanetLab's unrepresentative nodes [P41]; (4) HMN experiments, application-level measurements, and the user input channel [P42].
- Sentence shapes: no numbers, no statistics, no figures. Present and present-perfect tense ("have been performed", "have largely focused"). Opens "There have been many characterization studies" [P40] and "Up until this point, these type of flexible experiments" [P41]. The subject is often the platform ("The WHIM portion of the platform allows..."). Hedged generalities: "largely", "typically", "generally".
- Templates:
  - "The {component} of the platform allows {experiment type} to be constructed and executed over {scope}."
  - "There have been many {studies} of {setting}, but these have largely focused on {narrow setting}."
  - "{Component} does not provide the same level of {property}, but affords a {scale} of {participation}."
- Quotes:
  - "There have been many characterization studies of wireless networks, but these have largely focused on campus or public wireless settings" [P40]
  - "The HMN portion of the platform does not provide the same level of flexibility, but affords a scale of participation" [P42]

### Discussion
- absent. Interpretation of design trade-offs is folded into Sections 2 to 4.

### Limitations
- absent as a heading. Costs are stated inline as trade-offs, for example "The trade-off with this approach is the barrier of having to download and install" [P36] and "WHIM operates within a smaller deployment base of trusting users" [P32].

### Conclusion and future work: Summary [P43-P48]
- Moves in order: (1) gap: "hampered by a true understanding" of the invisible Internet [P43]; (2) statement of contribution and a colon-introduced three-item list [P44]; (3) item 1, representative home measurements with a novelty claim [P45]; (4) item 2, flexibility on dedicated hardware [P46]; (5) item 3, incentives, with a short justification [P47]; (6) status and availability ("will be made available") [P48].
- Sentence shapes: declarative, present or future. Numbered list items are one sentence each. "Users will only participate on a large scale if they perceive benefit for themselves." [P47] is the most conversational sentence in the paper. Future work is stated as a plain-future availability claim, not as "Future work could".
- Templates:
  - "{Gap} is hampered by {missing understanding}."
  - "This work proposes a {n}-pronged {platform} that provides {advantage}."
  - "{Advantage} is a crucial missing element in previous {platforms}."
  - "The {portions} of our {platform} are currently being developed."
- Quotes:
  - "Current and future network research is hampered by a true understanding of what has been termed the invisible portion of the Internet." [P43]
  - "Our work is novel in targeting this crucial environment for wide-scale network measurement." [P45]
  - "Network measurement data and invitations to submit experiments will be made available to network researchers" [P48]

## B. Results reporting
- No results, no statistics, no statistical tests, and no measured values. The paper reports no numbers from data. The only "results" language is design claims and comparison to prior platforms.
- How a figure or table is brought in: state the content, then say where it is, then describe the parts. Step by step, from P24: (1) "The architecture where these three techniques fit together is shown in Figure 1." (2) "The ovals depict the main entities of a measurement platform (see Section 2)" (3) the dashed rectangle is described, then the flows are walked through by entity. Second example, for Table 1 in P17: "The first two rows of Table 1 represent the class of platforms that operate from a dedicated infrastructure." Tables are cited by row ("first two rows"), not by value.
- Every distinct format used for numbers and references: section references ("Section 2", "Section 5"); table and figure references ("Table 1", "Figure 1"); inline bracket citations ("[10]", "[3, 14]"); superscript footnote marker ("MadWifi1"); numbered enumerations in the text ("1. Measurement Points", "(a) Source."); and spelled-out counts ("three entities", "three-pronged", "first two rows").
- Tense, person and hedging: present tense for the paper and the figure ("is shown", "depict", "represent"). Person: "this paper", "our position", "we" in few places. Hedges are sparse and modal: "may be", "most likely to be used", "typically", "largely". What comes before a number: a claim about the platform ("the platform provides three primary advantages"). What comes after: a plain interpretation ("This reduces potential overhead...").
- Number load: values live nowhere (no tables of values, no figure data). Numbers appear in citation brackets, section numbers and enumerations. A typical sentence carries 0 to 1 number. Most number-dense prose sentence [P7]: "Section 2 defines a taxonomy to characterize and classify existing network measurement platforms; Section 3 presents the architecture..." (four section numbers).

## C. Characteristic words
Non-topic words and phrases, most characteristic first, with short examples:
1. however: "However, with the dramatic growth in Internet access" [P2]
2. hence: "Hence, our position is that a continuum" [P6]
3. thus: "Thus, remote access is not needed." [P29]
4. although: "Although HMN Exe yields more information" [P23]
5. while (sentence-opening): "While existing network measurement platforms" [P4]
6. in contrast: "In contrast, the other two measurement techniques" [P23]
7. similarly: "Similarly, HMN Flash/Java is a Flash program" [P23]
8. additionally: "Additionally, tests are run serially, not in parallel" [P29]
9. alternately: "Alternately, incentives for the users can be more direct" [P12]
10. finally: "Finally, Gomez [5] and a variety of speedtest services" [P4]
11. in general: "In general, WHIM allows clients to run arbitrary experiments" [P27]
12. in particular: "In particular, a virtual machine (such as used in Planet-Lab)" [P29]
13. largely: "these have largely focused on campus or public wireless settings" [P40]
14. typically: "previous published network performance studies ... have typically employed" [P4]
15. envisioned: "It is envisioned that this tool is most likely to be used" [P36]
16. albeit: "albeit with even less flexibility in what type of measurements" [P42]
17. not only ... but: "not only performs measurements, but is designed with an interface" [P42]
18. as well as: "both active and passive measurements as well as run experiments" [P32]
19. e.g.: "e.g. on-line computer games" [P23]
20. otherwise: "Otherwise, it is closed." [P10]

## D. Against the reference profiles
Rows with clear evidence only. Counts are rough.
- Short sentences (share) | skipped | list items are short but not measured
- Paragraph | skipped | mixed; prose paragraphs run 2 to 4 sentences, taxonomy items are single sentences
- One-sentence paragraphs | matches student | about 9 of 48 paragraphs (about 19%) are a single sentence, e.g. "The distinguishing characteristics of this measurement platform class are..." [P19]
- Past-tense verb share | matches advisor | almost no past tense; "have typically employed" [P4] and "have been performed" [P41] are present perfect
- Present-tense verb share | matches advisor | dominant throughout, e.g. "Archipelago [6] provides open access" [P18]
- Related work tense | matches advisor | present: "Planet-Lab [10], which follows NIMI [9], utilizes a permanent infrastructure" [P17]
- Own earlier work | skipped | no earlier own work cited
- Hedges per 1k | matches neither | roughly 5 per 1k (may, typically, largely, likely, generally), below both profiles
- Subordinator-initial sentences | matches neither | roughly 10 to 13% (While, Although, If, When), above both profiles
- Transition-initial sentences | matches neither | roughly 9% (However, Hence, Thus, Similarly, In contrast), above both profiles
- "since" per 1k | matches student | zero uses
- "while" per 1k | matches neither | 2 uses in about 3k words, below both profiles
- Citation rate per 1k | matches advisor | about 25 bracketed citations in about 3k words, roughly 8 per 1k, between the two and nearer advisor
- Oxford comma share | matches neither | no Oxford comma in any serial list of three or more, e.g. "flexibility, openness, incentives and lack of impediments" [P43]
- Spaced units | skipped | no measurement units in the text
- Decimals | skipped | none
- Headline N | skipped | no sample sizes
- Person noun | matches advisor | "users" throughout, e.g. "invisible Internet users" [P1]; "participants" once [P4]
- Descriptives | skipped | none
- Effect sizes | skipped | none
- Caption style | matches advisor | noun-phrase captions with no final period: "Table 1: Taxonomy of Current Network Measurement Platforms" and "Figure 1: Architecture of Measurement Platform"
- Definition before use | matches student | the figure description defines entities inside the figure paragraph: "The ovals depict the main entities of a measurement platform" [P24]
- Conclusion future work | matches neither | future availability stated as "will be made available" [P48], no "Future work could" or "Our future work is"
- Roadmap | matches advisor and student | one sentence, semicolon-joined: "Section 2 defines ...; Section 3 presents ...; ... and Section 5 concludes" [P7]
- Method sentence about the design | matches neither | "this paper introduces a network measurement platform taxonomy" [P5] and "we employ three techniques" [P22]; no user study sentence
- "we" per 1k | matches neither | about 1 per 1k (3 uses), below both profiles
- "our" per 1k | matches neither | about 2 per 1k (about 6 uses), below both profiles
- Nominalizations per 1k | matches advisor | rough, dense: "the realization that flexibility, user incentives and reduced impediments" [P6]

## E. If a writer with the student's habits imitated this paper
1. Would write "we" and "our" heavily for the design. This paper barely does: it says "this paper introduces", "This work proposes", and "our position", and keeps "we" to about three uses in the whole text.
2. Would write the platform critique in past tense ("Archipelago provided", "NETI@home collected"). This paper uses present tense for all cited platforms: "Archipelago [6] provides open access".
3. Would make the taxonomy in fluent prose. This paper uses lettered and numbered items with "If ... then ..." rules and "Otherwise, it is closed."
4. Would add Oxford commas to lists. This paper writes "flexibility, openness, incentives and lack of impediments" with no comma before "and".
5. Would hedge with "may" and "could" throughout. This paper is more assertive and hedges mostly on user behaviour ("most likely to be used", "typically").
6. Would open sentences with "Since", or with a single "However" and nothing else. This paper stacks transition and subordinator openers ("While", "Although", "In contrast", "Similarly") at a higher rate than either profile.
7. Would write Future work as "Future work could..." or "Our future work is...". This paper writes "Network measurement data and invitations to submit experiments will be made available" [P48].
8. Would write a Section 4 with numbers, descriptive statistics, or a results table. This paper's Experiments section has no numbers and no results; it describes what the platform will allow, with "there have been many" and "the WHIM portion of the platform allows".

## F. Register and word choice
- Academic vocabulary (formal, non-topic, where a plainer word exists):
  1. cadre: "this cadre of “invisible” Internet users" [P2] (plainer: group)
  2. burgeoning: "the burgeoning numbers of largely invisible Internet users" [P1] (plainer: growing)
  3. albeit: "albeit with even less flexibility in what type of measurements" [P42] (plainer: although)
  4. hampered: "is hampered by a true understanding" [P43] (plainer: limited)
  5. encompasses: "the proposed platform encompasses three integrated measurement approaches" [P5] (plainer: includes)
  6. embodies: "that our platform embodies" [P43] (plainer: has)
  7. leverage: "designed to leverage the ease-of-use associated with" [P37] (plainer: use)
  8. facilitates: "facilitates using a modified MadWifi" [P30] (plainer: helps)
  9. deterrent: "which is a deterrent for some Internet users" [P36] (plainer: barrier)
  10. vetted: "vetted experiments from collaborators" [P18] (plainer: checked)
  11. commonplace: "as public wireless networking becomes more commonplace" [P2] (plainer: common)
  12. indicative of: "the MPs are indicative of a typical home client" [P29] (plainer: like)
  13. hence: "Hence, our position is that" [P6] (plainer: so)
  14. thus: "Thus, remote access is not needed." [P29] (plainer: so)
  15. envisioned: "It is envisioned that this tool is most likely" [P36] (plainer: expected)
- Nominal style (noun-heavy, nominalizations, verbatim):
  1. "the realization that flexibility, user incentives and reduced impediments" [P6]
  2. "A key challenge for the HMN executable development" [P35]
  3. "many characterization studies of wireless networks" [P40]
  4. "broadening participation by currently invisible Internet users" [P36]
  5. "user-centric feedback on application performance" [P47]
  6. "the lack of limitations on which nodes" [P20]
  7. "wide-scale network measurement" [P45]
  8. "provides a continuum of measurement tradeoffs" [P43]
- Plain spots (deliberately conversational):
  1. "ask my friends" approaches to participation [P4]
  2. "help make the Internet a better place." [P20]
  3. "Users will only participate on a large scale if they perceive benefit for themselves." [P47]
- Verbs:
  - (a) what the study or authors do: introduces, defines, proposes, motivate, employ, characterize, examine, highlights (about 10 in total, mostly present).
  - (b) what the data or platforms show: yields, provides, collects, gather, allows (few data-claims; most verbs are platform capabilities).
  - Typical quotes: "this paper introduces a network measurement platform taxonomy" [P5]; "This work defines a network measurement platform taxonomy" [P1]; "Although HMN Exe yields more information" [P23]; "Archipelago [6] provides open access to Internet latency" [P18].
- One-sentence fingerprint (most recognizable sentences, verbatim, 25 words or fewer):
  1. "Our position is that a new user-centered network measurement platform is needed to include the burgeoning numbers of largely invisible Internet users." [P1]
  2. "Hence, our position is that a continuum of options that includes application-oriented tests are necessary components" [P6]
  3. "Current and future network research is hampered by a true understanding of what has been termed the invisible portion of the Internet." [P43]
  4. "Users will only participate on a large scale if they perceive benefit for themselves." [P47]
  5. "It is envisioned that this tool is most likely to be used when the user is experiencing degraded Internet performance" [P36]
