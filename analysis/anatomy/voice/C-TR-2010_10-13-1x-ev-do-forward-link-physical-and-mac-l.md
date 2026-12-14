# Voice: 1x EV-DO Forward Link Physical and MAC Layer Overview (C-TR-2010_10-13-1x-ev-do-forward-link-physical-and-mac-l)
claypool_lab | 2010 | Technical Report WPI-CS-TR-10-13

Scope note: this is a technical overview of the EV-DO standard, not an empirical study. It has no abstract, related work, results, discussion, limitations or future work section. Counts are rough: about 29 paragraphs and about 75 sentences, roughly 1,500 words of body text plus captions.

## A. Section by section

### Introduction (headed "Front", [P1]-[P6])
- P1 context: growth of mobile Internet access and the closing gap with wireline access.
- P2 adoption: EV-DO named the most widely used technology, standardized by 3GPP2, with subscriber counts.
- P3-P4 history: three revisions, the Rev. 0 origin, the renaming, and headline forward and reverse rates.
- P5 design rationale: separate carrier, and the premise behind the forward link design.
- P6 scope: the paper focuses on the forward link, assumes Rev. A, and points to [5] for the Rev. A versus Rev. 0 comparison.
- Sentence shapes: openings are subject plus present verb. "The past decade sees the rapid growth" [P1]. "EV-DO is standardized by the 3rd Generation Partnership Project 2 (3GPP2)" [P2]. "EV-DO uses a CDMA frequency carrier of 1.25 MHz" [P5]. "This white paper primarily focuses on the forward link" [P6]. Sentences are long (25-35 words) and often join two clauses with a comma or semicolon. Facts are passive: "has been adopted by many mobile phone service providers" [P2]. Past tense appears only in history: "was developed by Qualcomm in 1999" [P3]. The actor is always the technology or the standard, never the authors. Every paragraph has at least one parenthesis (acronym expansions, "(also written as IS 856 TIA/EIA)" [P4]). Numbers are dense: 2-4 per paragraph.
- Templates:
  - "{Technology} is standardized by {body} as part of the {family} family of standards."
  - "{Revision} supports data rates of up to {rate} on the {link} link."
  - "{Revision} introduces {feature}, {feature}, and {feature}."
  - "This {document} primarily focuses on the {link} of {technology} and assumes {version}."
  - "The {design} is based on the premise that {assumption}."
- Quotes:
  - "EV-DO is standardized by the 3rd Generation Partnership Project 2 (3GPP2)" [P2]
  - "but then was conveniently dropped due to marketing purposes." [P4]
  - "The forward link design is based on the premise that any combining of data and voice results in inefficiency" [P5]
  - "This white paper primarily focuses on the forward link of EV-DO and assumes Rev. A." [P6]

### Methodology or system (headed "3 DO forward link" to "4.2 Soft Handoff", [P7]-[P28])
- There is no method in the empirical sense. This block explains the protocol, in this order:
- P7 definition and bound: peak rate of 3.1 Mbps [3], and cell throughput scaled by the number of sectors.
- P8 capacity claim with a worked example: 60 connected users, and 300 served when activity is 20 percent.
- P9 cause of the limit: 64 reverse power control bits, 4 reserved, 60 usable; power control runs only on the reverse link.
- P10-P11 channel design: TDM on the forward link, contrasted with IS-95 power splitting; channel list.
- P12-P13 timing: 26.67 ms frames, 16 slots, half-frame units, control channel placement, pilot burst position.
- P14-P15 access: no predetermined slots, and an active AT listens to every slot.
- P16 transmission format notation (s, t, p) with one example and the full range of rates.
- P17-P19 rate control: the DRC procedure with steps (a) to (d) run inline, then a figure pointer and a table pointer.
- P20-P21 early completion: incremental redundancy, then the cause (imperfect channel estimate, conservative predictor).
- P22-P24 scheduler: goal, the rule written in prose with (a) style steps, the averaging filter, and behavior at low and high mobility.
- P25 PDMA: definition, then what it enables and how the scheduler uses it.
- P26-P28 soft handoff: goal, the DSC early signal 64 slots before handoff, the 16-slot outage, and the 27 ms tolerable delay.
- Sentence shapes: present tense throughout. Active subjects are devices and network nodes: "The AP receives the ATs request for a particular data rate" [P17]. Passive covers configuration and rules: "no predetermined time slots are allocated to ATs" [P14]; "The 60 active users restraint is imposed by the DO power control scheme." [P9]. Sentences run 15-30 words, with few short ones (about 5 of 75 under 10 words). Enumerations are inline and parenthetical, as in "(a) AT measures received C/I's ... (b) AT selects the best serving sector" [P17]. Notation is set in tuples: "(256, 8, 1024)" [P16].
- Templates:
  - "{Mechanism} is {verb-ed} by {cause}, which {effect} {metric}."
  - "When {actor} {event}, it {action} {target} {timing}."
  - "For example, {tuple} defines {object} with {attribute}."
  - "{Concept} is defined in terms of {parameter} of {value}."
  - "This gain is also known as {term}."
  - "{Actor} {verb-s} {quantity} {unit}, so {consequence} is {verb-ed}."
- Quotes:
  - "The forward link is defined in terms of frames of length 26.67 ms." [P12]
  - "As opposed to traditional TDMA, no predetermined time slots are allocated to ATs." [P14]
  - "ATs constantly measure the channel C/I, then requests the appropriate data rate" [P17]
  - "This gain is also known as multi-user diversity." [P24]
  - "The advance notice allows the network to queue data at the new AP" [P28]

### Conclusion (headed "5 Summary", [P29])
- Moves: one recap paragraph. First, the benefit claim (wireline-equivalent bandwidth for mobile users). Second, a single sentence listing the mechanisms, each with "by" plus a gerund. No future work and no limitations.
- Sentence shapes: two long sentences in present tense. Subjects are "1xEV" and "The standard". Verbs are "provides", "makes use of", "adopting", "employing".
- Template: "{Technology} provides {benefit} to {users}, giving them {gain}."
- Quotes:
  - "1xEV provides wireline equivalent bandwidth to mobile users, giving them greater freedom" [P29]
  - "The standard efficiently makes use of a 1.25MHz frequency by adopting variable data rate" [P29]

### Absent sections
- Abstract, related work, results, discussion, limitations and future work: none present. The only scope limit is the statement in [P6].

## B. Results reporting
- How a figure is brought in (there is no results section; figures illustrate mechanisms):
  1. Prose explains the mechanism, usually with numbers, before the figure is mentioned.
  2. A one-line pointer closes the paragraph: "Figure 6 shows the structure of a slot." [P13]
  3. The text does not read values off the figure. The figure is cited for its layout.
  4. Captions carry the topic in a noun phrase: "Figure 4: EV-DO Forward Link Structure".
- Second example: "Figure 3 demonstrates the transmission power scheme of IS-95 and DO." [P10]. Inline pointers appear lowercase and mid-sentence: "as shown in figure 4" [P11], and one is unclosed: "(see figure 5." [P13].
- Table: "are listed in table 1" [P19]. Table values are not reproduced in the text; the reader is sent to it.
- Formats for statistics and numbers (each quoted once):
  - Space before unit, decimal: "26.67 ms" [P12]
  - No space before unit: "13.33ms" [P13]; "27ms" [P28]
  - Unit with decimal and no space: "2.45Mbps" [P4]
  - Rate times a variable: "3.1Mbps × n" [P7]
  - Percentage with acronym gloss: "less than 1% Packet Error Rate (PER)" [P17]
  - Share of activity: "the users in a sector use the network 20% of the time" [P8]
  - Tuple: "(256, 8, 1024)" [P16]
  - Range with "to": "4.8 kb/s to 3.072 Mb/s" [P16]
  - Words for small counts: "one through 16 slots" [P16]; "up to eight" [P25]
- Tense, person and hedging: present tense for all specs ("is 3.1 Mbps", "supports"). No first person. Hedges are rare and attach to configurations, not to claims: "typically 16 slots" [P28], "a typical tolerable delay" [P28], "usually asymmetric" [P5]. Before a number: a citation or a definition ("The peak rate of DO forward link is 3.1 Mbps [3]."). After a number: its meaning ("This peak rate is the highest physical layer packet rate an Access Terminal (AT) can receive" [P7]).
- Number load: values live in prose. Figures and Table 1 carry the format values, and the text points to them. A typical sentence carries 1-2 numbers; roughly 5 numbers per 100 words. The most number-dense sentence is [P16]: "DO supports packet size of 128, 256, 512, 1024, 2048, 3072, 4096, and 5120 bits" (about 12 numbers in the full sentence).

## C. Characteristic words
1. however: "...; however, due to commercial reasons it is not widely deployed." [P4]
2. moreover: "Moreover, the reception of each successive slot improves" [P20]
3. for example: "For example, (256, 8, 1024) defines packets with 256-bit payload" [P16]
4. for instance: "For instance, if the users in a sector use the network 20% of the time" [P8]
5. note that: "Note that power control only happens on the reverse link" [P9]
6. in effect: "then in effect 300 users can be served by this sector." [P8]
7. such as: "applications such as video streaming, online gaming and file sharing" [P1]
8. as opposed to: "As opposed to traditional TDMA, no predetermined time slots" [P14]
9. in terms of: "defined in terms of frames of length 26.67 ms" [P12]
10. in turn: "a long-range fading channel prediction algorithm" with "which is in turn calculated by" [P21]
11. effectively: "is effectively mitigated by early completion" [P21]
12. typical (as a qualifier): "a typical tolerable delay by delay-sensitive applications" [P28]
13. usually: "is usually asymmetric, with more bandwidth required on the forward link" [P5]
14. under the circumstances when: "Under the circumstances when user mobility is high" [P24]
15. primarily: "This white paper primarily focuses on the forward link" [P6]
16. resulting in: "resulting in data rates ranging from 4.8 kb/s" [P16]
17. sheer (intensifier): "This results sheer difference in the way transmit power is used" [P10]
18. pronounced (intensifier): "produces pronounced gains" [P24]
19. is called (naming): "This gain in transmission efficiency is called early completion." [P20]
20. the premise that: "is based on the premise that any combining of data and voice" [P5]

## D. Against the reference profiles
- Short sentences (share) | matches neither | about 5 of 75 sentences under 10 words, roughly 6-7 percent; "Ties are broken randomly." [P23]
- Paragraph (words, sentences) | matches neither | about 2.6 sentences per paragraph, below both reference values of 3.1
- One-sentence paragraphs | matches neither | 3 of 29 ([P14], [P15], [P19]), about 10 percent, below both
- "we" per 1k words | matches neither | zero uses; "This white paper" [P6] and "The rest of this paper" [P6] instead
- "our" per 1k words | matches neither | zero uses
- Past-tense verb share | matches advisor | past tense only in history: "was developed by Qualcomm in 1999" [P3]; the protocol is in present tense
- Present-tense verb share | matches advisor | "DO supports packet size of 128, 256, 512..." [P16]; "ATs constantly measure the channel C/I" [P17]
- Hedges per 1k | matches neither | about 6 per 1k ("typically" x2, "usually", "may also carry", "could be sent"), below both
- Subordinator-initial sentences | matches neither | about 10 of 75 (about 13 percent), above both: "When an AT is actively using the link" [P15]; "As opposed to traditional TDMA" [P14]
- Transition-initial sentences | matches advisor | "Moreover," [P20]; "For example," [P20]; "For instance," [P8]; "Also, suppose" [P23]; about 6 percent, nearest the advisor value
- "since" per 1k | matches student | zero uses
- "while" per 1k | matches advisor | 2 uses in about 1.5k words: "while IS-95 divides power among all channels" [P10]; "while continuing to serve the mobile" [P28]
- Citation rate per 1k | matches advisor | about 6-8 per 1k counting captions: "[4]" [P2], "[5]" [P6], "[3]" [P7], "[2]" [P22], "[7]" [P21]
- Oxford comma share | matches advisor | about 6 of 8 serial lists use it: "pilot channel, MAC channel, traffic channel, and control channel" [P11]; "VoIP, Gaming, and video streaming" [P26]; omitted in "North and South America, Europe, Japan and South Korea" [P2]
- Spaced units ("25 ms") per 1k | matches advisor | about 8 spaced and 8 unspaced units; roughly 6 per 1k spaced, nearer the advisor value
- "ms" per 1k / "milliseconds" per 1k | matches student | "ms" about 4 per 1k ("26.67 ms" [P12], "13.33ms" [P13], "27ms" [P28]); "milliseconds" zero uses
- Decimals per 1k | matches student | about 12 decimal values, roughly 8-9 per 1k: "2.45Mbps" [P4], "1.25 MHz" [P5], "3.072 Mb/s" [P16]
- Person noun | matches advisor | "users" for population: "supporting a maximum of 60 simultaneous users" [P8]; "end users" [P1]; the connection units are "ATs"
- Caption style | matches advisor | "World Wide Coverage of EV-DO [4]" and "EV-DO Forward Link Structure" are noun-phrase fragments without a final period (Figure 2 is the exception, with full sentences)
- Definition before use | matches neither | acronyms glossed inline in running text: "Evolution-Data Optimized (EV-DO)" [P2]; "Access Terminal (AT)" [P7]
- Nominalizations per 1k | matches neither | roughly 15-25 per 1k (transmission, estimation, reception, diversity, fairness, capacity), below both reference values
- Numbers per 100 words | matches student | roughly 5 per 100 words, above both values and nearer the student's 3.7

## E. If a writer with the student's habits imitated this paper
1. First-person narration. The student's "our" and "we" would appear as actors. This paper uses neither; the actors are the AP, the AT, the scheduler and "this paper". Write "The AP receives the ATs request" [P17], not "We receive".
2. Past tense for mechanisms. A writer would write "the DRC was requested every 1.67 ms". This paper keeps the protocol in present tense and reserves past tense for history: "was developed by Qualcomm in 1999" [P3].
3. Narrating what a figure shows. A writer would describe plotted values. This paper gives one pointer sentence after the explanation: "Figure 7 shows the process of a DRC request." [P18].
4. Captions with final periods. The student style puts a period on a caption fragment. This paper's captions are noun phrases with no final period, e.g. "Figure 4: EV-DO Forward Link Structure".
5. "Players" or "participants" as the population. This paper says "users", "end users" and "ATs" ("A DO sector is capable of supporting a maximum of 60 simultaneous users" [P8]).
6. Attaching descriptives or tests to spec values. This paper gives exact protocol constants with no M, SD, tests or effect sizes. Writing "(M = 1.67, SD = ...)" for the DRC interval would be out of place.
7. Over-hedging on protocol facts. The student's higher hedge rate would put "might" or "may" on specifications. This paper states specs flatly and hedges only configurations, with "typically" and "usually" ("typically 16 slots" [P28]).
8. Spelling out units or normalizing spacing. This paper never writes "milliseconds" and mixes "26.67 ms" with "13.33ms" and "27ms". A writer who spells out units or applies one rigid rule would drift from its look.

## F. Register and word choice
- Academic vocabulary (formal, non-topic; plainer word in brackets):
  1. precedent [earlier]: "comparing to precedent CDMA technologies such as IS-95" [P10]
  2. premise [assumption]: "is based on the premise that any combining" [P5]
  3. ratification [approval]: "after the ratification by the International Telecommunication Union" [P4]
  4. designation [name]: "given the numerical designation TIA-856" [P4]
  5. mitigated [reduced]: "is effectively mitigated by early completion" [P21]
  6. conservative estimations [cautious estimates]: "This algorithm produces conservative estimations" [P21]
  7. prioritized [ranked]: "data transmissions are prioritized by the requested data rate" [P22]
  8. pronounced [large]: "produces pronounced gains" [P24]
  9. exploits [uses]: "this scheduling algorithm exploits the channel condition variation" [P24]
  10. foster [encourage]: "foster a wider variety of Internet applications" [P1]
  11. restraint [limit]: "The 60 active users restraint is imposed" [P9]
  12. constraints [limits]: "without constraints of venues, time, and selection of applications" [P1]
  13. necessary [needed]: "This is necessary to support delay-sensitive applications" [P26]
  14. ensure [keep]: "to ensure less than 1% PER" [P21]
  15. conveniently [for convenience]: "was conveniently dropped due to marketing purposes" [P4]
- Nominal style (noun-heavy, verbatim):
  1. "the transmission power scheme of IS-95 and DO" [P10]
  2. "successful reception of one slot" [P20]
  3. "estimation of the RF environment at the handset" [P21]
  4. "a certain level of fairness" [P22]
  5. "multi-user diversity" [P24]
  6. "further increases link capacity" [P4]
  7. "great flexibility to stay connected" [P1]
  8. "incremental redundancy" [P29]
- Plain spots (deliberately conversational):
  1. "Note that power control only happens on the reverse link" [P9]
  2. "The rest of this paper abbreviates EV-DO by DO as other literatures do." [P6]
  3. "but then was conveniently dropped due to marketing purposes." [P4]
- Verbs, the ten most used:
  - (a) what the paper does: focuses on, assumes, abbreviates, introduces, defines (the scope and definitions); "primarily focuses on the forward link" [P6]; "assumes Rev. A" [P6].
  - (b) what the specs and figures show: supports, shows, demonstrates, is listed, is defined; "Figure 6 shows the structure of a slot." [P13]; "are listed in table 1" [P19].
  - Other: supports, uses, requests, transmits.
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "As opposed to traditional TDMA, no predetermined time slots are allocated to ATs." [P14]
  2. "When an AT is actively using the link (sending and receiving data), it keeps listening to all time slots for possible incoming data." [P15]
  3. "This gain in transmission efficiency is called early completion." [P20]
  4. "The advance notice allows the network to queue data at the new AP while continuing to serve the mobile from the original AP." [P28]
  5. "tc determines how much impact past throughput has on current likelihood of being served." [P24]
