# Voice: Aggregate Rate Control for Efficient and Practical Congestion Management (C-TR-2004_04-03-aggregate-rate-control-for-efficient-and)
claypool_lab | 2004 | Technical Report WPI-CS-TR-04-03
(PDF-extracted text; counts are rough estimates.)

## A. Section by section

### Abstract [P1] (one paragraph, about 7 sentences)
- problem: AQM promises to fix end-host-only congestion control.
- gap: no simple PI parameter configuration for time-delayed systems.
- solution: name the controller (ARC) and its core property.
- mechanism: rate-based detection, justified by lower control noise.
- guidelines: practical configuration for resilient performance.
- results: simulations outperform other mechanisms on four metrics.
- Openers: "Active queue management (AQM) promises", "Unfortunately, these promising AQMs still face", "As a solution, we present", "Simulations verify that ARC effectively handles". Present tense, active voice, 20 to 40 words per sentence, acronyms in parentheses on first mention.
- Templates:
  - "{Technique} promises to overcome the current limitations of {baseline}."
  - "As a solution, we present the {Name}, a {adjective} {class} for {setting}."
  - "Simulations verify that {system} effectively handles {problem} over a range of {conditions}."
- Quotes:
  - "Active queue management (AQM) promises to overcome the current limitations" [P1]
  - "As a solution, we present the Aggregate Rate Controller (ARC), a reduced parameter PI controller for Internet traffic." [P1]
  - "Simulations verify that ARC effectively handles network congestion over a range of network and traffic conditions" [P1]

### Introduction [P2 to P8] (about 25 sentences)
- background: TCP works but "can be inefficient" since end-hosts wait for buffer overflow [P2]; remedy with a citation chain, "The most promising approaches model AQM as a feedback controller" [P3].
- field claim and gap: PID designs dominate; PI configuration is "a critical deployment challenge" [P3, P4].
- contribution: "In this work, we present a a practical PI control-based AQM" [P5]; design rationale for rate-based sensing in a short argument [P6].
- evaluation claim: a list of conditions, then results [P7]; roadmap as one semicolon-joined sentence, one clause per section [P8].
- Openers: appositive subject ("TCP, the de-facto Internet transport protocol, has"); concessions open with "Yet," or "Unfortunately,". Present perfect for background, present for the paper's own actions. About 25 words per sentence.
- Templates:
  - "{Incumbent} is effective in {task}, but {limitation} because {cause}."
  - "{Approach} is promising, yet a critical deployment challenge is {issue}."
- Quotes:
  - "Yet, TCP alone can be inefficient in controlling congestion" [P2]
  - "Without exception, this applies to recent AQM developments" [P3]
  - "The rest of paper is organized as follows:" [P8]

### Related work (absent as a heading; folded into P3, P4 and P10)
- Citations are subjects in present tense. Critique uses ordinal openers, e.g. "The first concern is the configuration complexity of PI control-based AQMs." [P10]
- Template: "{Author} et al. [{n}] present {method} for {task}, but {limitation}."
- Quote: "Silva et al. [5] present a complicated process for configuring a PI controller" [P10]

### Methodology or system [Section II P9 to P33; Section III P38 to P47]
- Section II moves: design statement [P9]; three enumerated concerns about prior PI work [P10]; plan with "this section explores" [P11]; model, "Next, we model the dynamics of the ARC logic" [P16]; equations led in by "Thus:" or "where" [P16 to P22]; Bode-based stability analysis and cases [P23 to P32]; configuration summary [P33].
- Section III moves: restate the goal [P38]; name two failure modes as labeled problems [P39]; argue which matters, with stakes [P40]; resolve with a fragile boundary system and an average system [P41, P45]; recommend the epoch [P46]; close with guidelines [P47].
- Shapes: active "we" with design verbs in present; setup switches to past ("We implemented", "We used"). Mixed length, 15 to 40 words.
- Templates:
  - "We will refer to this configuration as an {name} problem."
  - "Thus, the {system} configuration objective is to {goal} while avoiding {risk}."
- Quotes:
  - "First, we design a rate-based algorithm that implements the general PI traffic controller algorithm in [3]" [P11]
  - "As a compromise, we recommend setting the measurement epoch to the maximum expected round-trip time" [P46]

### Results or analysis [Section IV P48 to P65; subsections A to E]
- Moves: setup with systems, topology, parameters, traffic mix [P48 to P52]; experiment rationale [P53]; finding with mechanism ("This inefficiency is due to ...") [P56]; caveat [P54, P62]; ranking ("Drop-tail performs the worst overall") [P63]; regime nuance ("As the Web traffic load further increases over 0.9, SFC performs slightly better") [P64].
- Shapes: experiment or figure as subject; systems as subjects with present verbs ("PI under-utilizes"). Setup in past or perfect ("We ran ARC twice"). Light passive ("is set to"). Intensifiers carry claims ("far more", "very similarly").
- Templates:
  - "{Experiment} compares the performance of {systems} over a range of {condition}."
  - "{System} {verb}s {metric} far more than the other {group}."
- Quotes:
  - "This experiment compares the performance of ARC, PI, AVQ, SFC and Drop-Tail over a range of traffic loads" [P53]
  - "PI again produces under-utilization and a sluggish response as the capacity increases" [P58]

### Extension (Section V, P66 to P73; discussion-like)
- Moves: scope [P66]; taxonomy of utility control designs [P67]; how each computes price, then why shared computation makes extension cheap [P68, P69]; modification and signaling [P70, P71]; scope limit and future work [P73].
- Shapes: long taxonomy sentences with slashed compounds ("utility/congestion control"); "should have little effect".
- Quote: "Most congestion control protocols proposed for the Internet, including various versions of TCP" [P67]

### Limitations (absent as a heading; inline)
- Model limits hedged: "The stochastic TCP system model may not accurately depict the stability of the system" [P46]; scope limits stated with "since" [P73].

### Discussion (absent as a heading; folded into setup and results)
- Interpretation follows claims with "due to" or "owing to" [P56, P75]. Quote: "In fact, the overshoot problem is more critical than the undershoot problem" [P40]

### Conclusion and future work [P74 to P77]
- Moves: restatement ("In this paper, we present ...") [P74]; benefits ("Thus, ARC eases ...") [P74]; results across conditions [P75]; extension summary [P76]; per-competitor failure, each "shown to have" [P75]; future work as explicit tasks [P77].
- Shapes: present for claims; passive "is shown to have" for competitors; parallel sentences per competitor; long stacked clauses.
- Template: "{Competitor} is shown to have {failure} for {condition}, owning to {cause}."
- Quote: "We leave stability analysis and evaluation of the FAST-extended ARC system as future work." [P77]

## B. Results reporting
- Figure brought in and read, step by step:
  1. Cite with a panel in parentheses: "Figure 5 (top) depicts the queue dynamics for the four AQMs" (caption text).
  2. Make the figure or metric the subject: "The queue dynamics in Figure 6 (top) show that ARC, PI and SFC keep queue size low" [P56].
  3. Name the systems and give a trend verb ("dampen", "stable").
  4. Add the next panel: "Likewise, Figure 8 (middle) shows that all AQMs achieve a throughput of around 9.4 Mbps or higher" [P62].
  5. Close with a mechanism ("This ... is due to") [P56].
- Formats (each once): units with digits and a space, "a bottleneck link capacity of 10 Mbps" [P49]; mixed ms spacing, "from 90ms to 110ms" [P35]; decimal proportion, "an average utilization of 0.25" [P52]; scientific notation, "α = 1.42×10−5" [P50]; percent, "This is about 15% of the FIFA 98 base request rate" [P61]; thousands comma, "5,143 requests/min" [P61]; decimal load, "an offered load of about 1.35" [P60]. No p-values, CIs, SDs or effect sizes.
- Tense and person: findings in present ("show", "achieve"); setup in past or perfect; "we" for design, system or "this experiment" for findings. Hedging is rare; approximators do the work ("about", "around", "nearly"). Before a number: the metric and condition. After: a named comparator or a cause.
- Number load: most values sit in setup paragraphs (P49 to P52), not in results prose, where a sentence carries about 2 numbers. Densest prose: "The settings for ARC have the measurement epoch d = 1 seconds, α = 1.42×10−5, the target utilization γ = 0.98 and the target queue q0 = 0." [P50]

## C. Characteristic words
1. however: "However, when there are consistent buffer overflows, as in SFC for high traffic loads" [P54]
2. thus: "Thus, ARC configuration involves choosing a reasonable minimum number of flows" [P33]
3. yet: "Yet, TCP alone can be inefficient in controlling congestion" [P2]
4. in order to: "In order to get the proportional acceleration rate" [P61]
5. in addition: "In addition, rate-based mechanisms can more effectively react to impending congestion" [P6]
6. illustrates: "This illustrates that AQM gains for ECN traffic is significantly reduced" [P62]
7. effectively: "Simulations verify that ARC effectively handles network congestion" [P1]
8. significantly: "the data loss rates for AQMs are significantly increased" [P62]
9. slightly: "SFC performs slightly better than other AQMs" [P64]
10. approximately: "approximately equal to the bandwidth-delay product for the mean round-trip time" [P49]
11. about: "providing an offered load of about 1.35" [P60]
12. owning to (sic): "owning to SFC’s lack of integral control" [P75]
13. the norm: "the norm for many Internet routers" [P75]
14. far more: "PI under-utilizes link capacity far more than the other queue management schemes" [P56]
15. sluggish: "a sluggish response as the capacity increases" [P58]
16. dampen: "dampen queue oscillations" [P56]
17. it is necessary to: "it is necessary to set the α d parameter such that ARC increases p" [P44]
18. it is inadequate to: "it is inadequate to apply stability determined through our stochastic system model" [P41]
19. may not accurately: "may not accurately represent the behavior of the actual TCP congestion control system" [P10]
20. often neglected: "a consideration often neglected in other AQM studies" [P5]

## D. Against the reference profiles
- Mean sentence length | matches advisor | often 25 to 40 words (rough)
- Short sentences (share) | matches advisor | about 5 to 8% under 10 words, e.g. "AQM can avoid or minimize buffer overflows." [P54] (rough)
- Paragraph | matches neither | body paragraphs about 100 to 250 words (rough)
- One-sentence paragraphs | matches advisor | about 1 in 5, counting equation lead-ins (rough)
- "we" per 1k words | matches neither | about 8 to 10 per 1k (rough), e.g. "we model", "we use"
- "our" per 1k words | matches advisor | about 3 to 4 per 1k (rough), e.g. "Our simulations validate the stability and practicality of ARC" [P7]
- Past-tense verb share | matches advisor | past only in setup, e.g. "We implemented the ARC algorithm" [P34]
- Present-tense verb share | matches advisor | present is the default (rough)
- Related work tense | matches advisor | "The PI controller [3] adapts a proportional-integral (PI) controller" [P10]
- Hedges per 1k | matches student | about 10 per 1k (rough), mostly "may" and "can"
- Subordinator-initial sentences | matches advisor | "When", "If", "Since" openers, a few per paragraph (rough)
- Transition-initial sentences | matches neither | "However," "Thus," "Yet," "Also," open many sentences (rough)
- "since" per 1k | matches advisor | about 2 to 3 per 1k (rough), e.g. "since packets would tend to arrive at the router in bursts" [P46]
- "while" per 1k | matches advisor | about 2 per 1k (rough), e.g. "while AVQ and drop-tail have poor control over the queue" [P56]
- Citation rate per 1k | matches neither | about 80 to 100 bracketed numeric citations in about 4,000 words (rough)
- Oxford comma share | matches neither | mostly absent, e.g. "that of PI [3], AVQ [4], SFC [2] and Drop-Tail" [P48]
- Spaced units per 1k | matches student | about 7 to 8 per 1k (rough), "10 Mbps", "200 ms"
- "ms" per 1k / "milliseconds" per 1k | matches neither | about 2 per 1k "ms" (rough); "milliseconds" absent
- Decimals per 1k | matches student | about 5 per 1k (rough), e.g. "α = 0.112" [P37]
- Person noun | matches neither | "network operators" [P4]; no "users" or "players"
- Descriptives | matches neither | no means or SD
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | noun-phrase fragment, no final period: "Network Statistics: Increasing the number of FTP flows"
- Conclusion future work | matches advisor | "Other future work includes extending ARC" [P77]
- Roadmap | matches advisor and student | one semicolon-joined sentence [P8]
- Method sentence about the design | matches advisor | "Through an extensive simulation study, we evaluate ARC" [P7]
- Nominalizations per 1k words | matches neither | high, about 55 to 65 per 1k (rough)
- Numbers per 100 words | matches student | about 3 to 4 (rough); setup runs higher

## E. If a writer with the student's habits imitated this paper
1. Past-tense method lines for the design. This paper uses present for design ("we evaluate", "we model") and past only for what it ran ("We used a dumbbell topology").
2. Short sentences and a 20-word average, with many "Also," openers. This paper runs 25 to 40 words per sentence and uses "Yet," "Thus," and "In order to".
3. Past-tense prior work ("Silva et al. found"). This paper writes "Silva et al. [5] present a complicated process".
4. "users" or "players" as the person noun. This paper uses "network operators" and "end-hosts".
5. Mixed unit habits. This paper mixes "90ms" [P35] with "300 ms" [P55] and uses "ms" sparingly.
6. Serial commas on every list. This paper mostly omits them: "PI [3], AVQ [4], SFC [2] and Drop-Tail" [P48].
7. Descriptive stats and tests. This paper reports traces, figure trends and approximations ("about 1.35"), with no SD, p-values or effect sizes.
8. Hedging every claim with "may" or "tends to". This paper states results with "far more", "significantly" and "effectively", and reserves "may not accurately" for model limits [P46].

## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists):
  1. dampen (for "reduce"): "dampen queue oscillations" [P56]
  2. deteriorates (for "worsens"): "that deteriorates the potential benefits of AQM" [P40]
  3. ineffective (for "useless"): "is an ineffective use of the controller capability" [P41]
  4. inadequate (for "not enough"): "it is inadequate to apply stability" [P41]
  5. illustrates (for "shows"): "This illustrates that AQM gains" [P62]
  6. compatibly accurate (for "fairly accurate"): "is also compatibly accurate" [P56]
  7. sluggish (for "slow"): "a sluggish response" [P58]
  8. owning to (for "due to"): "owning to SFC’s lack of integral control" [P75]
  9. subsequent (for "next"): "over the subsequent 50 seconds" [P53]
  10. exhibits (for "shows"): "Drop-tail exhibits the expected large queue oscillations" [Fig. 5 caption text]
  11. Moreover (for "Also"): "Moreover, most other available PI tuning methods are not valid" [P25]
  12. sufficiently (for "small enough"): "sufficiently small d" [P19]
  13. approximately equal (for "about equal"): "approximately equal to the bandwidth-delay product" [P49]
  14. reserves (for "keeps aside"): "reserves a portion of the physical link capacity" [P13]
  15. underutilization (for "low use"): "PI is shown to have underutilization for lightly loaded conditions" [P75]
- Nominal style (verbatim):
  1. "configuration complexity of PI control-based AQMs" [P10]
  2. "traffic rate estimation error" [P34]
  3. "the network utility price computation requirements" [P69]
  4. "incremental deployment issues" [P77]
  5. "the accuracy of congestion measurement" [P6]
  6. "queue displacement from the targeted length" [P13]
  7. "a small amount of data collection overhead" [P6]
  8. "stability analysis and evaluation of the FAST-extended ARC system" [P77]
- Plain spots: "Yet, TCP alone can be inefficient in controlling congestion" [P2]; "a fragile system" [P41]; "the norm for many Internet routers" [P75].
- Verbs:
  - (a) what authors do (present, evaluate, model, design, implement, compare, validate, recommend): "Next, we model the dynamics of the ARC logic" [P16]; "Through an extensive simulation study, we evaluate ARC" [P7]; "First, we design a rate-based algorithm" [P11]; "we recommend setting the measurement epoch" [P46]
  - (b) what data show (show, achieve, perform, illustrate, keep, dampen): "The queue dynamics in Figure 6 (top) show that ARC, PI and SFC keep queue size low" [P56]; "Likewise, Figure 8 (middle) shows that all AQMs achieve a throughput" [P62]; "This illustrates that AQM gains for ECN traffic" [P62]; "ARC and PI perform very similarly in all performance aspects." [P64]
- One-sentence fingerprint (verbatim):
  1. "In fact, the overshoot problem is more critical than the undershoot problem" [P40]
  2. "This inefficiency is due to PI’s method of determining the traffic rate by sampling the queue with high frequency." [P56]
  3. "PI again produces under-utilization and a sluggish response as the capacity increases" [P58]
  4. "PI is shown to have underutilization for lightly loaded conditions, the norm for many Internet routers" [P75]
  5. "Thus, the ARC configuration objective is to effectively manage average traffic conditions" [P41]
