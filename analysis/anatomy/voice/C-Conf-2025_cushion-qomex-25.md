# Voice: Evaluating the Impact of Playout Buffer Policies on Cloud Gaming QoE (C-Conf-2025_cushion-qomex-25)
claypool_lab | 2025 | QoMEX 2025 (17th International Conference on Quality of Multimedia Experience), IEEE conference paper
## A. Section by section
### Abstract
- Moves in order:
  - Need: (opening cut off in extraction) "low delay for a good player Quality of Experience (QoE)".
  - Contrast + gap: "While ... has long been used ..., algorithms ... are under-researched"; "In particular," models differ, so algorithms "may need to be adjusted".
  - This paper + method: "This paper investigates ... by employing a trace-driven simulation framework".
  - Approach + result: "By integrating established QoE models, our study quantifies ..."; "Our results reveal ..." with a while-contrast.
- Sentence shapes: openers "While playout buffering has long", "In particular, QoE models for", "This paper investigates playout buffer", "By integrating established QoE models", "Our results reveal that the". Present tense (present perfect for background); actors "This paper", "our study", "Our results", never "we". Long sentences (about 25-36 words) with a dash aside "– e.g., streaming video and VoIP –"; no numbers.
- Templates:
  - "While {technique} has long been used in {old domain}, {technique} for {new domain} are under-researched."
  - "This paper investigates {topic} by employing {method} that allows for {comparison}."
  - "By integrating {established models}, our study quantifies how {parameters} affect {outcome}."
  - "Our results reveal that {outcome} is highly dependent on {moderator}, with {A} showing {benefit} in {condition}."
- Quotes: "algorithms for playout buffering for cloud game streams are under-researched." [P1]; "By integrating established QoE models, our study quantifies how these technical parameters affect perceived gaming quality." [P1]; "the effectiveness of a buffer policy is highly dependent on the network conditions" [P1]
### Introduction
- Moves in order:
  - [P2] Context -> problem -> remedy -> trade-off, stated with paired dash asides.
  - [P3] Prior work on old media and interactive A/V -> "However," cloud gaming differs -> need.
  - [P4] "In this paper, we explore ..." -> data (over 300 traces) -> finding -> "These insights can help inform ...".
  - [P5] One-sentence roadmap joined by semicolons.
- Sentence shapes: openers "Cloud-based game streaming (cloud gaming) renders", "However, network congestion, variable delays", "To counteract this, client-side", "This technique introduces a trade-off:", "Previous research on playout buffers", "In this paper, we explore". Present tense, except "We simulated" in [P4]; "we" only in [P4] (3 times). Sentences of about 25-50 words; "(e.g., ...)" parentheses and spaced en-dash asides; one number ("over 300 traces").
- Templates:
  - "However, {impairments} can cause {symptoms}, degrading QoE. To counteract this, {mechanism} {action}."
  - "This technique introduces a trade-off: while {benefit} – {aside} – {cost}."
  - "However, {domain} has distinct QoE requirements, indicating a need for {focused investigation}."
  - "In this paper, we explore how {IV} affect {DV} by analyzing {measures} using {method}."
- Quotes: "This technique introduces a trade-off:" [P2]; "the larger the buffer, the less responsive the interaction." [P2]; "These insights can help inform system upgrades and network improvements" [P4]
### Related work
- Moves in order:
  - [P6] II-A: topic claim -> named-author examples -> "However, these findings may not fully apply to gaming".
  - [P7] II-B: mechanism -> range from fixed to adaptive with a citation cluster -> "These studies highlight ...".
  - [P8] II-C: contrast -> need -> "Although some studies have examined ..., ... are scarce".
  - [P9] Positioning: "In our work, we address this gap by employing ...".
- Sentence shapes: openers "Prior research shows that", "For example, Orosz et al.", "Rao et al. [10] further", "Playout buffers in video streaming", "These studies highlight the", "Although some studies have examined". Generic claims in present, groups in present perfect ("have examined"), named authors in past ("linked", "noted", "identified"). IEEE numeric citations after the name or at clause end, ranges "[11]–[14]". One paragraph per lettered subsection; "we" only in [P9].
- Templates:
  - "Prior research shows that {X} degrades QoE by {mechanism}."
  - "For example, {A} et al. [n] linked {X} to {Y}, while {B} et al. [m] noted {Z}."
  - "However, these findings may not fully apply to {domain}, which demands {property}."
  - "Although some studies have examined {topic} [n], systematic investigations into {gap} are scarce."
- Quotes: "However, these findings may not fully apply to gaming, which demands higher interactivity and real-time responsiveness." [P6]; "These studies highlight the delicate balance required to optimize QoE" [P7]; "systematic investigations into tailored playout buffer policies are scarce" [P8]
### Methodology
- Moves in order:
  - [P10] Overview: purpose infinitive -> traces from a user study (colon gloss) -> "Subsequently," simulator.
  - [P11] Lead-in: "The overall methodology is as follows:".
  - [P12]-[P16] Numbered steps: (1) Select games, (2) Setup testbed, (3) Induce frame jitter, (4) Select parameters, (5) Recruit users and conduct study.
  - [P17]-[P19] Step (6) simulation: named tool, two policies with provenance, parameters and tested values.
  - [P20] Step (8) Analyze data: metrics as inputs to earlier QoE models (step 7 is missing).
- Sentence shapes: openers "To investigate the effects of", "A laboratory setting was used", "We built a cloud gaming", "The study was approved by", "Participants signed consent forms,", "We tested thresholds of". Past tense; passive for setup and ethics ("was used", "were recruited", "was randomly shuffled"), "we" for choices ("we selected", "We built", "We simulated"). Hardware packed in parentheses; spaced units ("2.0 GHz", "64 GB", "1 ms"); "$10".
- Templates:
  - "({n}) {Imperative step label}. {Sentences on that step}."
  - "To address these factors, we selected {N} {items} with {diverse properties}: {Item} [n] is a {description}; ..."
  - "A laboratory setting was used to isolate {participants} from {variation}, depicted in Figure {n}."
  - "The study used {k} levels of {IV} – {levels} – determined through pilot tests (see Table {N})."
  - "Each {T}-second round contributed to an {T}-long session per participant, who received ${X}."
- Quotes: "Participants could pause between rounds as needed and were free to quit at any time." [P16]; "to ensure that any frame jitter or delay resulted solely from network conditions." [P13]
### Results (IV Analysis)
- Moves in order:
  - [P21] Section roadmap citing "(Section IV-A)" and "(Section IV-B)".
  - [P22] Definitions of frametime jitter, IF and IM, with a worked numeric example.
  - [P23]-[P24] "1) LLR ...:" -> "Since" justification -> Table II -> default -> numbered trends -> Figure 3 re-plot -> low then high jitter.
  - [P25]-[P26] "2) Queue Monitoring ...:" -> Table III -> bold default -> trends -> "For example" numbers -> Figure 4 -> "In contrast,".
  - [P27]-[P29] "3) Comparison ...:" -> numbered head-to-head values -> "If the primary concern is ..." decision rules.
  - [P30]-[P36] QoE models (equations 1-3) credited to earlier lab papers -> min rule -> "worst-case impact principle".
  - [P37]-[P40] Heatmap reading -> numbered panels -> default vs. optimal -> "In summary," -> "This difference stems from" -> "As a result,".
- Sentence shapes: openers "This section examines the impact", "Table II shows how varying", "From the table, we observe", "Under low jitter, IF and", "Conversely, under high jitter, QM", "In summary, the LLR policy". Present tense; tables and policies act ("Table II shows", "QM achieves"); "we" only in lead-ins ("we observe", "we focus", "We adopt"). Long sentences with participle tails ("indicating", "making", "highlighting"); values inline with "=" and spaced units.
- Templates:
  - "Table {N} shows how varying {p1} and {p2} affects {m1}, {m2}, and {m3}."
  - "From the table, we observe the following key trends: 1) {trend}. 2) {trend}."
  - "Figure {n} shows the same data as Table {N} with y-axes scaled separately for {A} and {B}."
  - "Under {condition A}, {result}. In contrast, under {condition B}, {result}, illustrating {trade-off}."
  - "In summary, {A} generally {effect} by {mechanism}. As a result, {A} is the more effective choice."
- Quotes: "From the table, we observe the following key trends:" [P23]; "highlighting a trade-off between smoothness and interactivity." [P24]; "If the primary concern is minimizing interruptions, LLR is the better choice." [P29]; "This difference stems from their intended applications" [P40]
### Discussion
- Absent as a section; interpretation is folded into IV-B ([P36], [P39], [P40]) and the Conclusions.
### Limitations (V Limitations and Future Work)
- Moves in order:
  - [P41] Limitation 1 (min QoE model) -> "While this captures ..., it overlooks ..." -> "Future work should develop ...".
  - [P42] Limitation 2 (only two policies) -> "Future work could expand Cushion ...".
  - [P43] Limitation 3 (no key frames) -> hedged consequence -> "Future work should add ...".
- Sentence shapes: openers "One limitation of our study", "While this captures the", "Another limitation is that", "Cushion currently lacks key", "Without key frames, simulated", "Future work should develop". Present tense; the tool acts ("Cushion currently supports"); "our study" once, no "we". Hedges "may not accurately reflect", "potentially affecting".
- Templates:
  - "One limitation of our study is the {simplified component} used in {analysis}."
  - "While this captures {benefit}, it overlooks {missing effect}."
  - "Another limitation is that {tool} currently supports only {k} {items}, even though {alternatives} [n] exist."
  - "Future work should add {feature} to improve {realism}."
- Quotes: "One limitation of our study is the simplified QoE model used in analysis" [P41]; "Without key frames, simulated buffering may not accurately reflect actual behavior, potentially affecting result accuracy." [P43]
### Conclusion and future work
- Moves in order:
  - [P44] Restate context and gap -> "This study examines how ...".
  - [P45] "Our results reveal that ..." -> low jitter -> "However," high jitter -> policy contrast.
  - [P46] Default vs. optimal settings -> "However, for extreme jitter conditions, ..." -> "demonstrating the potential ...".
  - [P47] "Overall, ..." -> "Our findings suggest that ... should ..." -> "Future research could further explore ...".
- Sentence shapes: openers "Cloud-based game streaming presents unique", "While playout buffer policies are", "This study examines how different", "Our results reveal that buffering", "When comparing default and optimal", "Overall, playout buffer policies play". Present tense; actors "This study", "Our results", "Our findings"; no "we"; few numbers ("threshold of 60", "default setting of 1 3").
- Templates:
  - "{Domain} presents unique challenges compared to {baseline} due to {cause}."
  - "While {technique} are commonly used in {domain A}, their role in {domain B} is less understood."
  - "Our results reveal that {IV} significantly affect {DV}, with their impact depending on {moderator}."
  - "Our findings suggest that {stakeholders} should carefully {action}. Future research could further explore {direction}."
- Quotes: "their role in cloud gaming is less understood." [P44]; "Overall, playout buffer policies play a crucial role in cloud gaming QoE" [P47]; "Future research could further explore adaptive buffering strategies" [P47]
## B. Results reporting
- Example 1, step by step: (1) "Table II shows how varying the Low Water Mark (L) and High Water Mark (H) affects" [P23]; (2) "The default LLR configuration uses a low water mark of 1 frame and a high water mark of 3 frames." [P23]; (3) "From the table, we observe the following key trends:" [P23]; (4) inline "1) ... 2) ... 3) ..."; (5) "Figure 3 shows the same data as Table II in graph form" [P24]; (6) "Under low jitter, IF and IM are naturally low", then "In high jitter conditions, increasing L notably reduces IF and IM" [P24].
- Example 2: "Table III shows the Queue Monitoring (QM) buffer policy evaluation." [P25] -> "with the default configuration indicated by the bold row (setting 600)." [P25] -> "For example, increasing the threshold from 60 to 3600 raises the delay from 44.6 ms to 73.0 ms" [P26] -> "Figure 4 shows the same data as Table III" [P26] -> "In contrast, under high jitter, higher thresholds markedly reduce interruptions" [P26]. Heatmap variant: "Figure 5 uses heatmaps to depict the results." -> axes -> "blue signifies higher QoE and red lower QoE" [P37] -> numbered panels -> "In low jitter, both buffering policies reduce QoE compared to no buffering" [P38].
- Number formats (each once): "IF = 0.23 and IM = 17.3 ms" [P28]; "a significantly lower delay (21.1 ms) compared to LLR (29.4 ms)" [P29]; "from 44.6 ms to 73.0 ms" [P26]; "dropping from 3.88 (low delay) and 3.53 (high delay)" [P38]; "LLR (1 3) or QM (600)" [P38]; "(ranging from 1 to 5)" [P31]; "Qfinal = min(QIM, Qd) (3)" [P35]; "focusing on H = 6 values" [P24]; "gains diminish beyond 60-120" [P26]; "60 Hz with a frametime of 16.7 ms" [P22]; "60 f/s and 1080p" [P13]; "Each 50-second round" and "$10" [P16]; "over 300 traces" [P4]; table cells "0.283", "18.8", "17.6" (Table II); heatmap cell "3.79" over "(1_1)" (Fig. 5). No M/SD, tests, p-values or effect sizes.
- Tense, person, hedging: present tense ("reduces", "achieves", "suggests"); tables, policies and parameters are the subjects; "we" only in lead-ins ("we observe", "we focus"). Before a number: comparative verb + symbol ("slightly outperforms QM by achieving IF = ..."). After a number: a participle reading ("indicating smoother playout with fewer interruptions" [P28]; "making it more efficient for latency-sensitive cloud gaming" [P29]). Graded adverbs ("slightly", "marginally", "markedly"); "significantly" with no test; verdicts left unhedged ("LLR is the superior option" [P29]).
## C. Characteristic words
1. "while" (about 20 uses): "while conservative policies suffice under stable conditions" [P4]
2. "However," (sentence-initial, about 7): "However, cloud gaming has distinct QoE requirements" [P3]
3. "In contrast,": "In contrast, LLR’s default setting offers a balanced trade-off" [P39]
4. "Conversely,": "Conversely, under high jitter, QM achieves marginally better performance" [P28]
5. "indicating": "indicating smoother playout with fewer interruptions" [P28]
6. "This suggests that" / "suggesting": "This suggests that while QM can slightly reduce interruptions" [P29]
7. "highlighting" / "highlight": "highlighting a trade-off between smoothness and interactivity" [P24]
8. "trade-off": "offers a balanced trade-off between reducing interruptions and limiting delay" [P39]
9. "slightly": "LLR slightly outperforms QM" [P28]
10. "marginally": "QM achieves marginally better performance" [P28]
11. "significantly" (no test): "QM significantly reduces delay" [P29]
12. "notably" / "markedly": "increasing L notably reduces IF and IM" [P24]
13. "key": "we observe the following key trends:" [P23]
14. "participants": "Participants signed consent forms" [P16]
15. "e.g.," in parentheses or dashes: "(e.g., video-on-demand streaming)" [P3]
16. "For example,": "For example, increasing the threshold from 60 to 3600" [P26]
17. "In summary,": "In summary, the LLR policy generally enhances QoE" [P40]
18. "As a result,": "As a result, LLR is the more effective choice" [P40]
19. "crucial" / "critical": "play a crucial role in cloud gaming QoE" [P47]
20. "generally" / "tends to": "QM generally introduces excessive delay" [P39]
## D. Against the reference profiles
- Mean sentence length | matches neither | rough estimate about 26 words, above both; many sentences run 30-50 words (last sentence of [P2] about 50).
- Short sentences (share) | matches advisor | roughly 8 of ~140 sentences under 10 words (~6%), mostly lead-ins ("The model is given by:" [P32]).
- Paragraph | matches neither | bimodal: results paragraphs near 200 words ([P24], [P26]) vs. 5-15-word equation lead-ins; rough mean about 80 words.
- One-sentence paragraphs | matches student | about 8 of ~45 (~18%), mostly list and equation lead-ins ([P11], [P15], [P21], [P27], [P34]).
- "we" per 1k | matches advisor | about 16 "we/We" in ~3,700 words (~4.3 per 1k, above both).
- "our" per 1k | matches advisor | about 14 "our/Our" (~3.8 per 1k).
- Past-tense verb share | matches student | method steps narrated in past ("we took", "We built", "were recruited", "We simulated"); results in present.
- Related work tense | matches student | named authors in past: "Orosz et al. [8] linked", "Rao et al. [10] further identified" [P6].
- Own earlier work | matches advisor | third person by name: "Xu and Claypool [32] found" [P30], "Liu and Claypool [33] proposed" [P32].
- Hedges per 1k | matches student | roughly 30 hedges (may, could, suggest, indicating, slightly, generally, tends to) in ~3,700 words (~8 per 1k).
- Subordinator-initial sentences | matches advisor | about 12 of ~140 (~8%): "While game genres", "Since consistent delay", "Although IF and IM", "If the primary concern".
- Transition-initial sentences | matches advisor | about 17 of ~140 (~12%, above both): "However," x7, "In contrast," x3, "Conversely,", "Subsequently,", "In summary,", "As a result,", "Overall,".
- "since" per 1k | matches neither | 2 uses (~0.5 per 1k): "Since consistent delay does not impact video smoothness" [P23].
- "while" per 1k | matches neither | about 20 uses (~5.5 per 1k), about twice both profiles.
- Citation rate per 1k | matches advisor | about 27 citation groups in ~3,700 words (~7 per 1k).
- Oxford comma share | matches student | about 9 of 10 lists: "IF, IM, and playback delay" [P23]; one exception "IF, IM and playback delay" [P27].
- Spaced units per 1k | matches neither | about 20 spaced units (~5.5 per 1k), between the two: "16.7 ms", "2.0 GHz", "64 GB".
- "ms" / "milliseconds" | matches student | about 16 "ms" (~4.3 per 1k) and one "milliseconds" [P33] (~0.27 per 1k).
- Decimals per 1k | matches student | about 20 decimals in prose (~5.4 per 1k): "44.6 ms", "0.23", "3.88".
- Headline N | matches neither | no participant count at all; only "over 300 traces" [P4].
- Person noun | matches neither | "participants" (~7) for the study; "user" mostly in "user experience"; "player" once [P1].
- Descriptives | matches neither | no M/SD; inline "IF = 0.23 and IM = 17.3 ms" [P28].
- Effect sizes | matches advisor | none.
- Caption style | matches neither | advisor-like short noun phrases ("LLR policy simulation results.") but with the student's final period.
- Definition before use | matches advisor | separate definition sentence in [P22] ("Interrupt frequency (IF) is the number of frame gaps per second") before the Table II paragraph.
- Conclusion future work | matches student | "Future research could further explore adaptive buffering strategies" [P47]; limitations use "Future work should/could".
- Roadmap | matches advisor (and student; same) | "The remainder of this paper is organized as follows: Section II reviews ...; ... and Section VI summarizes our conclusions." [P5]
- Method sentence about the design | matches advisor | "To investigate the effects of playout buffer policies on cloud game QoE, we took traces gathered from a user study" [P10].
## E. If a writer with the student's habits imitated this paper
1. Headline N: would open the study with "Thirty-one participants" and demographics; this paper never gives N, only "over 300 traces" [P4], and keeps the study to one numbered step.
2. Statistics: would add "(M = ..., SD = ...)" and Bonferroni tests with dz; this paper reports tables of values, grades gaps with adverbs ("slightly", "marginally") and says "significantly" with no test.
3. Person noun: would write "players"; this paper writes "participants" for the study and "user" in "user experience" or "user’s perceived QoE"; "player" appears once.
4. Sentence build: would write shorter sentences; this paper runs 30-50-word sentences with spaced en-dash asides and participle tails ("indicating ...", "making ...").
5. Method layout: would write prose subsections (Participants, Apparatus, Procedure); this paper uses imperative numbered steps "(1) Select games." to "(8) Analyze data."
6. Results structure: would read a figure in prose and define terms there; this paper defines metrics first [P22], shows the table, lists "key trends" as inline 1) 2) 3), then says "Figure 3 shows the same data as Table II".
7. Discussion: would add a separate Discussion; this paper folds interpretation into IV-B ("In summary," / "This difference stems from" / "As a result,") and pairs each limitation with "Future work should/could ...".
8. Own lab work: would write "our previous work" or a passive; this paper names the lab in third person: "Xu and Claypool [32] found", "Liu and Claypool [33] proposed".
