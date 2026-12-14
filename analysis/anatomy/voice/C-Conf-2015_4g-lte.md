# Voice: Impact of Acknowledgments on Application Performance in 4G LTE Networks (C-Conf-2015_4g-lte)
claypool_lab | 2015 | International Conference on Computing, Networking and Communications (ICNC) - Wireless Networks
## A. Section by section
### Abstract
- Moves in order:
  - context: names the technology and its capability.
  - recent change: says what has changed in the standard.
  - gap: "research has yet to examine".
  - aim: "This paper examines" the impact on two applications.
  - finding: a tool-led two-part result.
- Sentence shapes: "4G LTE, the new cellular...", "Recent developments have modified...", "However, research has yet to...", "This paper examines the...", "NS-3 simulations show that...". Present tense, no "we"; the paper and the simulations act. 5 sentences, no numbers.
- Templates:
  - {Technology}, the new {thing}, provides the capacity to support {goal}.
  - However, research has yet to examine the effects of {X} on {Y}.
  - This paper examines the impact of {X} on {A} and {B}.
  - {Tool} simulations show that {X} improve {A}, while {Y} varies with {Z}.
- Quotes:
  - "NS-3 simulations show that LTE retransmissions improve FTP throughput" [P1]
  - "However, research has yet to examine the effects of the various LTE retransmission choices on QoS." [P1]
### Introduction
- Moves in order:
  - market context: industry statistics with source.
  - challenge: loss and response time in wireless networks.
  - technology: LTE retransmits at two layers with parameters.
  - gap: apps differ; no systematic exploration.
  - contribution: examines effect; enhanced simulator; guidance.
  - roadmap: one semicolon sentence.
- Sentence shapes: "Mobile technology has increased...", "Cisco reports over 500...", "A common challenge for networks...", "This is problematic for...", "However, to the best of...", "We enhanced the NS-3...". Mostly present or present perfect; "we" appears only in contribution; "This work" and "This paper" as subjects. Sentences 20-35 words, parentheses for e.g. and acronyms.
- Templates:
  - {Source} reports {stat} and {stat} came from {Y} [n].
  - A common challenge for networks is {X}.
  - However, to the best of our knowledge there has been no systematic exploration of {X}.
  - We enhanced {tool} to support {feature}, part of {spec} that was not previously implemented.
  - This paper is organized as follows: Section 2 provides {X}; Section 3 describes {Y}.
- Quotes:
  - "Mobile technology has increased both in capability and Internet traffic penetration." [P2]
  - "This paper is organized as follows: Section 2 provides 4G LTE background" [P8]
### Related work (Background)
- Moves in order:
  - architecture: components with Figure 1.
  - HARQ: step-by-step mechanism in present tense.
  - RLC modes: AM vs UM.
  - timers: too-low / too-high consequences.
  - prior work: [9] summarized and criticized.
  - scope: two applications and simulator.
- Sentence shapes: "The LTE transport block is...", "The MAC handles retransmission...", "If t-Reordering is set...", "Research from [9] indicated...", "This research did not however...". Present tense for the standard; past ("indicated") for one cited result; critique follows in one short sentence. No related-work survey; citations are bracketed numbers after the sentence claim.
- Templates:
  - If {timer} is set too low, {consequence}. If {timer} is set too high, {consequence}.
  - Research from [n] indicated that {finding}. This research did not however consider {Y}.
  - {Component} handles {function} and, optionally, {function}.
  - Specifically, this work considers two {things} that differ in {criteria}.
- Quotes:
  - "Located above the MAC layer, the RLC handles out of order arrival, error correction and, optionally, retransmission" [P9]
  - "This research did not however consider the MAC layer's HARQ process." [P13]
### Methodology or system
- Moves in order:
  - simulator enhancement: NACK support added.
  - topology and settings table.
  - loss model: fading trace, Gilbert-Elliot.
  - factors varied.
  - VoIP workload and worst-MOS metric.
  - FTP workload and throughput metric.
- Sentence shapes: "Since the LTE module...", "All our simulations use...", "We use a two-state...", "While varying RLC settings...", "The simulated UDP VoIP...", "Hence, we use throughput...". Present tense, active "we"/"our"; one past-tense narrative sentence about the forum work. Parentheticals for definitions; numbers with units.
- Templates:
  - All our simulations use {setup} in Figure {n}. Table {n} itemizes {settings}.
  - We use a {model} to induce {condition} into {system}.
  - As {application} are sensitive to {X}, the simulator computes {metric}.
  - Hence, we use {metric} as {application}'s QoS performance metric.
- Quotes:
  - "we joined an existing discussion on this issue at the NS-3 user forum" [P15]
  - "Hence, we use throughput as FTP's QoS performance metric." [P30]
### Results or analysis
- Moves in order:
  - preview: three experiment sets in order.
  - setup sentence for each set: factors and fixed values.
  - figure reading: trend, then explanation of mechanism.
  - choice: fix the timer for the next set.
  - trade-off: why not the extreme value.
- Sentence shapes: "Figures 4a and 4b show...", "Regardless of RLC mode, as...", "However, AM retransmissions cause...", "Hence, the strategy of...", "Most of the best...", "Generally, lowering t-StatusProhibit reduces...". Present tense throughout; "we" appears for choices ("we chose 50 ms"); the data or the figure acts. Sentences 20-45 words, with e.g. clauses and worked examples.
- Templates:
  - Figures {n} {show/indicate} that {X} {yields/increases} {Y} than {Z}.
  - Regardless of {factor}, as {A} increases, {B} increases.
  - While {X} yields better {Y}, {A} must not be set too low because {reason}.
  - {Setting} yields better {metric} than {other settings}, likely due to {cause}.
  - We chose {value} for {parameter} to {purpose}.
- Quotes:
  - "Figures 3c and 3d clearly indicate that LTE using AM yields higher FTP throughputs than when LTE uses UM." [P33]
  - "A loss rate of 10% represents a crossover point where AM sends more retransmission to make up for lost data." [P45]
### Discussion and limitations
- Absent as sections; interpretation is in results ("likely due to interaction between the two timers" [P38]); scope remarks in-line ("outside the scope of this investigation" [P39]).
### Conclusion and future work
- Moves in order:
  - restatement of study with settings.
  - per-application findings.
  - timer recommendations.
  - call for investigation.
  - one-sentence future work.
- Sentence shapes: "This study examines...", "In the NS-3 VoIP...", "The FTP experiments with...", "Delay sensitive applications like...", "Of the RLC settings...", "Future work includes...". Present tense; "this study" acts; no "we".
- Templates:
  - This study examines the impact of {X} on {A} and {B} running over {network}.
  - {Class A} applications like {A} experience better {QoS} when run over {X}.
  - {Timer} is best set {high/low} enough to {purpose} but not so {extreme} that {harm}.
  - Future work includes expanding on {X}, as well as adding {Y}.
- Quotes:
  - "Of the RLC settings examined, the timer t-Reordering is best set at a level sufficiently high" [P47]
  - "Future work includes expanding on the applications and RLC layer settings used in our testing" [P48]
## B. Results reporting
- How a figure is brought in and read: (1) name the figures with panel letters and say what they plot, (2) state the trend or comparison, (3) give the cause, (4) state the consequence or chosen value. Examples:
  - "Figures 4c and 4d graph throughput over a series of FTP simulations that vary t-Reordering for both AM and UM." [P36]
  - "Figures 5a and 5b indicate that t-StatusProhibit has a greater impact on VoIP QoS than the t-Reordering timer." [P38]
- Statistics and number formats (each once):
  - Setting with unit: "fix t-Reordering to 40 ms (the NS-3 default)" [P38]
  - Range: "the 25-45 ms range" [P36]
  - Percent range with step: "from 5% to 35% in five percent increments" [P43]
  - Score: "the worst MOS scores varies little from 4.5" [P35]
  - Source figure: "77 ms for its trans-Atlantic line and 110 ms for its trans-Pacific link" [P34]
  - Percent comparisons in context: "RLC AM slightly outperforms UM up to 20% loss." [P43]
- Tense, person, hedging: present tense; the data or figure is subject; "we" only for design choices. Hedges are few ("seems", "likely due to", "unexplainably"). Before a number: a "set to" or "at" phrase; after a number: the mechanism or a "Hence" consequence.
- Number load: values live in the graphs; prose carries chosen settings and a few thresholds. A typical results sentence has 0-3 numbers. No tables of results. Most number-dense prose: "The FTP tests run with t-Reordering and t-StatusProhibit set to 50 ms and 75 ms, respectively, with loss rates varied from 5 to 50%" [P44]
## C. Characteristic words
1. Hence - "Hence, we use throughput as FTP's QoS" [P30]
2. Additionally - "Additionally, LTE timers interact" [P6]
3. However - "However, if t-StatusProhibit is set to 450 ms" [P38]
4. Thus - "Thus, AM mode indirectly reduces" [P33]
5. Specifically - "Specifically, this work considers two mobile applications" [P14]
6. Regardless of - "Regardless of RLC mode" [P35]
7. In contrast - "In contrast, FTP applications send large packets" [P14]
8. while - "while lowering the probability" [P33]
9. likely due to - "likely due to interaction between the two timers" [P38]
10. to the best of our knowledge - [P6]
11. yields - "AM yields higher FTP throughputs" [P33]
12. outperforms - "AM outperforms UM since MAC layer retransmissions" [P45]
13. clearly indicate - [P33]
14. That is, - "That is, the receiver sends back a total of four acknowledgments" [P33]
15. For example, - "For example, if t-StatusProhibit is 400 ms" [P38]
16. too low / too high - "too low stifles MAC layer recoveries" [P35]
17. Generally, - "Generally, lowering t-StatusProhibit reduces UDP packet delay" [P38]
18. sensitive (delay sensitive, throughput sensitive) - [P7]
19. this work / this study - "This work examines the effect" [P7]
20. Of the ... examined - "Of the RLC settings examined" [P47]
## D. Against the reference profiles
Mean sentence length | matches advisor | many sentences 25-45 words in [P34], [P38]; rough impression, not counted.
Related work tense | matches advisor | "Research from [9] indicated that" then present critique.
Hedges per 1k | matches advisor | "seems attractive", "likely due to", "may be discarded".
Subordinator-initial sentences | matches advisor | "While varying RLC settings," "Since the LTE module"
Transition-initial sentences | matches advisor | "Hence,", "Thus,", "Additionally," start many sentences.
"since" per 1k | matches advisor | "Since STATUS messages preempt user data"
Person noun | matches advisor | "users" ("wireless end users' applications").
Caption style | matches advisor | "Adjusting t-Reordering for VoIP and FTP" no final period.
Conclusion future work | matches student | "Future work includes expanding ..." (not "Our future work is").
Roadmap | matches both | one sentence, semicolon-joined.
## E. If a writer with the student's habits imitated this paper
1. Would report means, SDs and tests; this paper reports none and uses graph reading with words like "slightly" and "negligible".
2. Would use past tense for what was done ("we ran"); this paper uses present ("we adjust the wireless loss rate").
3. Would use "players"; this paper says "users" and "cellular users".
4. Would give a numbered contribution list; this paper gives one paragraph [P7].
5. Would use many short sentences; this paper chains long clauses with "while", "since", "so".
6. Would write a limitations paragraph; this paper only notes "outside the scope" in passing.
7. Would define terms within the figure paragraph; this paper explains each timer fully in Background first.
8. Would use "Our future work" or hedged "could"; this paper says "Future work includes ..." in one sentence.
## F. Register and word choice
- Academic vocabulary:
  1. "penetration" - "Internet traffic penetration" [P2]
  2. "preempts" - "STATUS is an RLC control message that preempts user data messages" [P13]
  3. "stifles" - "setting the timer too low stifles MAC layer recoveries" [P35]
  4. "outweighs" - "significantly outweighs more lost UDP packets" [P43]
  5. "negligible" - "the differences are negligible" [P43]
  6. "attractive" - "seems attractive for providing optimal VoIP QoS" [P35]
  7. "sufficiently" - "sufficiently high to permit the MAC layer" [P47]
  8. "adversely" - "to not adversely delay RLC ACKs" [P47]
  9. "variability" - "address this variability in signal quality" [P3]
  10. "induce" - "induce wireless traffic loss" [P17]
  11. "recover" - "recover lost data over LTE" [P1]
  12. "accounting for" - "accounting for the Atlantic and Pacific" [P43]
  13. "corresponds to" - "which corresponds to good user call quality" [P35]
  14. "indirectly" - "AM mode indirectly reduces" [P33]
  15. "guide" - "guide recommendations" [P7]
- Nominal style:
  1. "managing loss and minimizing response times" [P3]
  2. "modulation and encoding redundancy and retransmissions" [P3]
  3. "segmentation and reassembly" [P11]
  4. "notification of transmission opportunities" [P9]
  5. "retransmission of data not recovered by the MAC layer" [P9]
  6. "systematic exploration" [P6]
  7. "interaction between the two timers" [P38]
  8. "recommendations for when LTE should use acknowledged mode" [P7]
- Plain spots: "this is not the whole story" [P34]; "we joined an existing discussion on this issue" [P15]; "when AM throughput unexplainably drops" [P36].
- Verbs: (a) authors: examine, enhance, use, adjust, vary, fix, choose, set, limit, add; (b) data: show, indicate, yield, increase, reduce, outperform, vary little, improve, impact, drop. Typical quotes:
  - examine: "This study examines the impact of the t-Reordering and t-StatusProhibit timers" [P46]
  - yield: "AM yields higher throughput than UM" [P45]
  - show: "Figures 4a and 4b show the result of adjusting t-Reordering" [P35]
  - fix: "The next series of experiments fix t-Reordering to 40 ms" [P38]
- One-sentence fingerprint:
  1. "However, research has yet to examine the effects of the various LTE retransmission choices on QoS." [P1]
  2. "A common challenge for networks is managing loss and minimizing response times." [P3]
  3. "If t-Reordering is set too low, data the MAC layer could still recover may be discarded as lost (UM)" [P12]
  4. "Hence, the strategy of setting t-Reordering to its lowest value seems attractive for providing optimal VoIP QoS." [P35]
  5. "Delay sensitive applications like VoIP experience better QoS when run over RLC UM" [P47]
