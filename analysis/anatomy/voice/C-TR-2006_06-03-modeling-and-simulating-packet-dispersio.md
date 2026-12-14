# Voice: Modeling and Simulating Packet Dispersion in Wireless 802.11 Networks (C-TR-2006_06-03-modeling-and-simulating-packet-dispersio)
claypool_lab | 2006 | Technical Report WPI-CS-TR-06-03
## A. Section by section

### Abstract
- Absent. The text goes straight from the title block into the introduction ([P1]).

### Introduction (labelled "Front")
- Mechanism gap: packet tools built for wired networks fail in wireless ones [P1].
- Scope and contribution: an analytic model plus a simulator, and what they show [P2].
- Sentence shapes: topic-noun openers ("Active bandwidth estimation involves ...") [P1]; "However, because ..." [P1]; "The paper is organized as follows." [P3]. Present tense for claims; "this investigation" and "this report" for the paper, not "we".
- Templates:
  - "{Topic} involves {measurement} of {metrics} without {access}."
  - "However, because current {techniques} were developed for {setting}, they can yield {errors}."
  - "Therefore, this investigation puts forth both an analytic and a simulation model for {domain}."
- Quotes:
  - "Active bandwidth estimation involves end-host measurement of metrics" [P1]
  - "Therefore, this investigation puts forth both an analytic and a simulation model for WLANs" [P2]
  - "The paper is organized as follows." [P3]

### Related work (Section II, "Bandwidth Estimation Techniques")
- Definitions: capacity and available bandwidth, each defined in one sentence with a citation [P4].
- Tradeoff and fixes: compared to other techniques, then filters listed with citations as subjects [P10].
- Sentence shapes: citation-as-subject openers, "[27] analyzes ..." and "[30] uses ..." [P10]; "Compared to other ..." [P10]. Present tense for cited work. Past only for history ("was the first commercial ...") [P11].
- Templates:
  - "[{n}] analyzes the {feature} of the {distribution} and uses {bound}."
  - "Compared to other {techniques}, {technique} usually implies {benefit} but {drawback}."
  - "However, the {cause} may significantly degrade the accuracy of the {estimate} [{n}]."
- Quotes:
  - "Capacity is defined as the maximum possible bandwidth that a link or end-to-end path can deliver [1]." [P4]
  - "[27] analyzes the local modes of the packet pair dispersion distribution" [P10]
  - "[30] uses delay variations instead of packet pair dispersion" [P10]

### Methodology or system (Section III: rate adaptation, issues; Section IV: model and validation)
- Tool choice and its gap: NS2 is chosen for its MAC/PHY coverage, then its missing feature is named [P11].
- Extension: a missing module is re-implemented, with version and hardware parameters stated [P13].
- Issue list: three numbered reasons ("First," "Second," "Finally,") each tied to a mechanism [P17-P19].
- Analytic model: purpose, then assumptions, then equations, each followed by a "where" clause [P24-P59].
- Validation: simulation parameters listed, then a figure per condition, then a table of errors [P60-P68].
- Sentence shapes: "NS2 [31] was used to ..." [P11] (past for the tool); "Figure 3 depicts ..." (present for the figure); "In this section, we create ..." [P24]; "We use the NS2 simulator ..." [P60]. Sentences run 25-40 words; equation lines run 3-8 words.
- Templates:
  - "{Tool} was used to study {phenomenon} because it provides most of the {standard} implementations."
  - "However, {tool} does not include {feature}."
  - "For a {setting} with {condition}, we assume {simplification}."
- Quotes:
  - "However, NS2 does not include a link rate adaptation algorithm." [P11]
  - "Figure 3 depicts the rate adaptation caused by Ricean fading as a function of time." [P14]
  - "The model can effectively predict the simulated results for all testes with 2 to 50 nodes in the network." [P66]

### Results or analysis (Section V "Analysis"; V.C standard deviation)
- Named quantities: effective capacity and achievable throughput, each defined with an equation and a one-line gloss [P71-P74].
- Parameter sweeps: one subsection per factor (packet size, datarate, BER, access method), each with a figure and one or two sentences of cause [P80-P87].
- Variance: the same structure for standard deviation, with a mismatch explained by a mechanism [P88].
- Sentence shapes: "Consider a non-saturated WLAN ..." [P71]; "Bit errors reduce the achievable throughput ..." [P85]. Present tense for results.
- Templates:
  - "{Factor} has great impact on the {measure} because {mechanism}."
  - "As the {factor} increases, the {measure} decreases, meaning {interpretation}."
  - "However, for {condition}, the {model} does not match the {simulation} well."
- Quotes:
  - "Figure 11 shows that the packet pair estimates closely match the CBR achievable throughput." [P76]
  - "The achievable throughput decreases as the BER increases." [P85]
  - "However, for less than five nodes, the standard deviation model does not match the simulation result well." [P88]

### Discussion
- Absent as a separate section. Implications sit at the end of the variance subsection: "Analysis of variance of the bandwidth estimations may be helpful for designing new algorithms" [P89].

### Limitations
- Absent as a section. Limits appear as stated assumptions with a justification [P26], as deferred work [P51] ("is left as future work"), and as scope [P70].

### Conclusion
- Restatement: "In this paper, we developed ..." [P96].
- Quotes:
  - "In this paper, we developed an analytical model to investigate the behaviors of packet dispersion in wireless networks." [P96]
  - "The BER of the channel has a negative correlation with both the estimations and variances of the estimations." [P96]

### Future work
- Four bullets, each "we can ..." or "Further study can ..." [P97-P101].
- Sentence shapes: "By utilizing the packet dispersion ..." [P97]; "By studying the distribution of ..." [P99]; "Further study can discover ..." [P100].
- Templates:
  - "Further study can discover the relationship between {x} and {y} in {setting}."
  - "By {method} the {model}, we can {goal} {target}."
- Quotes:
  - "Further study can discover the relationship between achievable throughput and available bandwidth in wireless networks." [P100]
  - "This information can decide the required number of samples that can provide given error margin or confidence interval" [P98]

## B. Results reporting
- Bring-in and reading, step by step: (1) cite the figure with a showing verb, (2) state the simulation setup (nodes, packet size, datarate, access method), (3) state the pattern in present tense, (4) give a cause in a "This is because" or "is caused by" clause. Examples: "Figure 2 shows the relationship between the throughput and the distance between the sending and the receiving wireless nodes." [P13]; "Figure 16 shows the packet dispersion results of the model and simulation for a 5-node wireless network" [P85].
- Statistic formats, each once:
  - Words, no symbols: "The mean error and standard deviation are the average and standard deviation of relative errors" [P67].
  - Sample sizes as digits with a noun: "computed based on 500 packet pair dispersions" [P88].
  - Ranges with "to": "uniformly distributed over the range of 3.1 Mbps to 4.1 Mbps" [P20].
  - Equations: "E[T ] and V [T ]" [P27]; "C = L/∆R" [P9].
  - Powers of ten: "BER = 10−5" [P91].
  - No significance tests, no effect sizes, no M/SD pairs.
- Tense, person, hedging: present for the pattern, past for what was run ("computed", "used"). "We" for authorial actions; "the model" or "the simulation" for results. Hedges are light and specific ("may", "usually", "relatively", "generally" [P63], [P70], [P78]). Before a number, the condition is named; after a number, a cause or consequence follows.
- Number load: values live mostly in figures and tables; prose carries 1-3 key values per paragraph. A typical results sentence carries 2-3 numbers. Most number-dense prose: "Figure 21 shows the standard deviation for a 5-node wireless network with BER ranging from 1 × 10−7 to 1 × 10−3," [P95] (about 22 words, 4 numbers). Overall roughly 6 numbers per 100 words.

## C. Characteristic words
1. however: "However, NS2 does not include a link rate adaptation algorithm." [P11]
2. therefore: "Therefore, the end-to-end path capacity can be estimated by C = L/∆R." [P9]
3. thus: "Thus the capacity estimated by packet dispersion techniques is significantly impacted by contending traffic." [P18]
4. moreover: "Moreover, to simplify the model, we assume there is no crossing traffic" [P26]
5. similarly: "Similarly, for the available bandwidth estimation techniques" [P18]
6. for example: "For example, even when a packet pair arrives back-to-back at the AP" [P18]
7. for instance: "For instance, gaps between packet pairs could be compressed or expanded" [P17]
8. this is because: "This is because the packet error rate will increase as the bit error rate increases" [P91]
9. is caused by: "which is caused by the rate adaptation caused by fading effects" [P20]
10. is due to: "which is due to the delay caused by contending packets" [P20]
11. depicts: "Figure 9 depicts the model and simulation results of bandwidth estimation" [P66]
12. illustrates: "As illustrated in Figure 5, the estimated capacities of the ideal channel" [P20]
13. relatively: "the relative overhead caused by header is reduced" [P80] (with "relatively larger variance" [P91])
14. usually: "Usually, these schemes adjust the link rate based on either SNR" [P11]
15. generally: "which generally validate the parameters use in our model" [P68]
16. may: "This may not be true for a WLAN in a bad channel condition" [P19]
17. can (hedge): "this impact is able to be captured by the packet dispersion techniques" [P18]
18. in summary: "In summary, the issues discussed above, including the ARQ, contending traffic" [P23]
19. in addition: "In addition, the packet drops due to exceeding MAC layer retry limits" [P85]
20. first / second / finally: "First, the wireless physical layer usually has a higher BER" [P17]; "Second, the wireless media is shared" [P18]; "Finally, 802.11 networks support physical layer rate adaptation" [P19]

## D. Against the reference profiles
Counts are rough; rows with no evidence are skipped.

- Past-tense verb share | matches advisor | past mostly for method history and tool use ("was used", "was computed").
- Present-tense verb share | matches advisor | present for claims and figures ("Figure 9 depicts", "The achievable throughput decreases").
- Related work tense | matches advisor | present for cited work: "[27] analyzes", "[30] uses", "[23] propose".
- Hedges per 1k | matches student | rough, about 9-10 per 1k ("may", "can", "usually", "relatively", "generally").
- Subordinator-initial sentences | matches advisor | rough, about 4-5% ("As shown in Figure 4", "As discussed in [46]").
- Transition-initial sentences | matches neither | higher than both, about 10% ("However", "Therefore", "Thus", "Moreover").
- "since" per 1k | matches advisor | rough, about 0.8 ("Since RTS/CTS messages are sent at the base rate").
- "while" per 1k | matches neither | under 0.5 per 1k, below both.
- "we" per 1k | matches neither | rough, about 5; above advisor, above student.
- "our" per 1k | matches neither | rough, about 2 ("our model", "our analysis"); below both.
- Citation rate per 1k | matches neither | rough, about 15 per 1k; well above both.
- Oxford comma share | matches neither | no serial comma in any sampled list ("BER and RTS/CTS access method").
- Spaced units ("25 ms") per 1k | matches student | "11 Mbps", "1500 Bytes", "100 kbps", "8 Mbps"; dense.
- Decimals per 1k | matches advisor | rough, about 4 per 1k ("3.54 Mbps", "2.35 Mbps", "0.0005").
- Caption style | matches advisor | "Fig. 5. Capacity Estimation Using Packet pair Techniques in WLAN" (no final period).
- Definition before use | matches neither | definitions come in "where" clauses after equations: "where C is the end-to-end capacity" [P9].
- Descriptives | matches neither | "mean error and standard deviation" in prose and table, no M/SD notation.
- Numbers per 100 words | matches neither | rough, about 6; above both.

## E. If a writer with the student's habits imitated this paper
1. Writes "our" for most authorial actions. This paper uses "we" for action ("we create", "we assume") and "this investigation" for the paper as object [P2].
2. Writes a serial comma in every list. This paper drops it: "packet size, link rate, BER and RTS/CTS access method" [P2].
3. Avoids "since" as a causal opener. This paper uses it mid-paragraph: "Since E[D] depends on the number of nodes" [P46].
4. Puts definitions in a sentence before the figure. This paper defines in "where" clauses after each equation: "where C is the end-to-end capacity" [P9].
5. Writes captions as full sentences with a final period. This paper writes title-case noun-phrase captions with no final period.
6. Writes results in past tense. This paper uses present for the pattern: "The achievable throughput decreases as the BER increases." [P85]
7. Writes "Future work could ..." This paper writes "Further study can discover ..." [P100].
8. Writes means as "(M = ..., SD = ...)" with symbols. This paper writes "mean error and standard deviation" in words, with the values in a table [P67].

## F. Register and word choice

Academic vocabulary (plainer word in brackets):
1. tractable ("to create tractable models" [P2]) [manageable]
2. decouples ("it decouples the wireless issues from other related issues" [P26]) [separates]
3. characterize ("The goal of our model is to characterizing the dispersion" [P27]) [describe]
4. utilize ("By utilizing the packet dispersion model" [P96]) [use]
5. preliminary ("this report provides a preliminary review" [P2]) [initial]
6. insight ("to provide some insight for possible improved bandwidth estimation" [P2]) [understanding]
7. in the face of ("in the face of hostile environmental conditions" [P2]) [despite]
8. mature ("As one of the most simple and mature of these techniques" [P5]) [established]
9. aggressively ("because it aggressively take the bandwidth from the crossing traffic" [P75]) [strongly]
10. emphasizing ("Emphasizing this difference, the term effective capacity indicates" [P71]) [stressing]
11. derivation ("based on the derivation from the Markov chain model" [P30]) [deriving]
12. idealistic ("The model assumes an idealistic channel condition" [P29]) [ideal]
13. armed with ("Armed with both analytic models and simulation tools" [P2]) [equipped with]
14. effectively ("can effectively predict the simulated results" [P66]) [well]
15. fare share ("represents the fare share of the effective capacity" [P94]) [fair share; typo kept in source]

Nominal style (verbatim):
1. "Characterizing the packet transmission delay is the key component" [P24]
2. "the measurement of wireless network throughput" [P80]
3. "the variance of bandwidth estimations" [P93]
4. "the distribution of packet dispersion behavior" [P99]
5. "Modeling of wireless network performance" [P25]
6. "the packet dispersion estimation result" [P48]
7. "the probability of retry is low" [P88]
8. "the standard deviation of estimation" [caption, Fig. 18]

Plain spots:
1. "This means wireless crossing traffic effects are the same as in wired networks." [P18]
2. "This result confirms why RTS/CTS is default to off in most wireless network devices." [P87]
3. "This approach reduces upper layer packet loss, but adds variation to the packet delay." [P17]

Verbs:
(a) what the study or authors do: create, assume, validate, develop, compare, propose, review, extend, use, re-implement.
(b) what the data show: show, depict, illustrate, decrease, increase, match, confirm, imply.
Four most typical, one quote each:
- create: "In this section, we create an analytical model for investigating the relationship" [P24]
- assume: "we assume there is no crossing traffic when we model the packet pair dispersion" [P26]
- depict: "Figure 9 depicts the model and simulation results of bandwidth estimation" [P66]
- decrease: "The achievable throughput decreases as the BER increases." [P85]

One-sentence fingerprint (verbatim, 25 words or fewer):
1. "Therefore, this investigation puts forth both an analytic and a simulation model for WLANs" [P2]
2. "While this assumption may not be true for all end hosts, however, it decouples the wireless issues from other related issues" [P26]
3. "Thus the capacity estimated by packet dispersion techniques is significantly impacted by contending traffic." [P18]
4. "This result confirms why RTS/CTS is default to off in most wireless network devices." [P87]
5. "The MAC layer retries caused by contention and BER are major sources of achievable throughput degradation." [P75]
