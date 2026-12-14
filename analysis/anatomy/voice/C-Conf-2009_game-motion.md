# Voice: Motion and Scene Complexity for Streaming Video Games (C-Conf-2009_game-motion)
claypool_first | 2009 | Proceedings of the 4th ACM International Conference on the Foundations of Digital Games (FDG)
## A. Section by section

### Abstract
- Moves in order:
- scope: states the measurement work and its breadth ("This work provides detailed measurements ...") [P1]
- method: says the new algorithms were applied to a set of games [P1]
- comparison: says game motion is contrasted with traditional video [P1]
- evaluation: previews preliminary thin client measurements [P1]
- Sentence shapes: opens with "This work provides", "Novel algorithms to measure motion", "Direct comparisons of motion", "Preliminary performance measurements of current" [P1]. Four sentences, all present tense, mostly passive ("are presented and then applied"). No "we". One long sentence (about 35 words). Counts spelled out in words: "over twenty-five games" [P1].
- Templates:
- "This work provides detailed measurements of the {quantity} for {set of items}."
- "Novel {measures} are presented and then applied to {count} {items} from {range}."
- "Preliminary {measurements} of {system} are presented, evaluating the efficacy of {task}."
- Quotes:
- "This work provides detailed measurements of the motion and scene complexity for a wide variety of video games." [P1]
- "applied to over twenty-five games from a range of game genres" [P1]

### Introduction
- Moves in order:
- context: thin clients and networked computing as a growing model, with a sales figure for games [P2]
- networked games: growth in broadband and multiplayer features, then the "convergence of these three technologies" [P3, P6]
- use cases: three numbered applications of streamed games (1, 2, 3) inline [P6]
- problem: streaming must adapt to content, with prior work cited [P7]
- gap: no established measures, and no game benchmark set [P8]
- contribution: video benchmark, new measures, preliminary thin client tests [P11]
- questions: four research questions, each answer in parentheses [P12]
- roadmap: one sentence with semicolon-joined section list [P13]
- Sentence shapes: "The growth in connectivity and capacity" [P2]; "In fact, thin clients" [P2]; "Since computer games continually push" [P7]; "Moreover, videos with high motion" [P7]; "In an in-depth effort to address" [P11]; "Furthermore, this paper proposes" [P11]. Sentences run 25-40 words. Present tense for the paper's own claims, present perfect for prior work ("has been show"). Subordinate openers ("Since", "While") are common in the framing paragraphs. Parentheses carry answers and footnote-like asides.
- Templates:
- "Since {condition}, {need} is required in order to {goal}."
- "{Prior work} has shown that {finding}, but {gap}."
- "This study seeks to answer the following questions:"
- "The rest of this paper is organized as follows: Section 2 relates {topic}; Section 3 presents {topic}."
- Quotes:
- "In an in-depth effort to address some of these shortcomings, our research presents a suite of game videos" [P11]
- "This study seeks to answer the following questions" [P12]
- "The rest of this paper is organized as follows:" [P13]
- "previous research [7, 13, 17] has shown that the content of a streaming video makes a difference" [P7]

### Related work
- Moves in order:
- overview: two main areas (motion/scene measures, thin client performance) plus games-specific work [P14]
- motion measures: each cited measure given a one-line description and a verdict [P15-P17]
- critique: none of the prior motion measures is tied to user perception [P18]
- scene complexity: prior geometric and robotic measures, then the gap [P19]
- thin client performance: cited benchmarking and latency studies, each with a finding [P20-P23]
- gap: prior studies "predominantly pertain to traditional applications" [P24]
- games on thin clients: standards and streaming systems, then positioning ("Our work complements these approaches") [P25-P28]
- Sentence shapes: "Peker and Dviakaran [12] present" [P15]; "Ma and Zhang [9] propose" [P16]; "Lai and Nieh [6] use" [P20]; "Packard and Gettys [11] passively monitor" [P21]; "Billinghurst et al. [2] describe" [P22]; "Winter et al. [16] propose" [P26]. Subject is the cited author by surname plus bracketed number. Present tense for what cited work does; past only for a specific finding ("latency was found to dominate capacity" [P21]).
- Templates:
- "{Author} and {Author} [{n}] present a {framework} for {task}."
- "{Author} [{n}] propose a {measure} based on {basis}."
- "Neither the {A} nor {B} {measure} is actually correlated with {criterion}."
- "The above studies provide detailed insights into {topic}, but predominantly pertain to {scope}."
- Quotes:
- "Peker and Dviakaran [12] present a framework for comparing the performance of motion activity" [P15]
- "Neither the Ma nor Tripathi measure of motion is actually correlated with user-perception." [P18]
- "They show general performance is often adequate for high capacity links" [P20]
- "The above studies provide detailed insights into thin client performance" [P24]

### Methodology
- Moves in order:
- pipeline: five numbered steps listed inline (select games, record, select videos, analyze, evaluate) [P45]
- user rating protocol: each user divides frame into 16 blocks, rates on a 5-point scale, averages across users [P31-P33, P38-P40]
- game selection: 29 games chosen across perspectives, developers, generations; titles given in a table [P46]
- encoder settings: encoder choice argued away, quantization and GOP pattern stated [P30]
- capture tool and procedure: FRAPS, manual start and stop, 30-second cap [P47, P60]
- justification subsections: resolution (5.2.1), graphics (5.2.2), length (5.2.3), each argued from a measured test [P61-P67]
- video set: nine traditional clips, 10 s each, CIF format [P68]
- thin client setup: hardware, software, network, capture tool, and scope ("The goal is not to provide a rigorous, head-to-head comparison") [P97-P99]
- Sentence shapes: "The videos were encoded using the Berkeley MPEG encoder" [P30]; "For each video, each user visually divided the frame" [P31]; "FRAPS was manually started at the beginning of a game sequence" [P60]; "Video clips were selected in order to compare game videos" [P68]; "Based on the perspectives presented in Section 4, 29 games were selected" [P46]. Almost all passive past. "we" is rare here; "our" shows up in thin client setup ("our experiments"). Justifications open with "In practice," "Accurate representation of," "However, since not all game engines".
- Templates:
- "The {data} were {verb-ed} using {tool}."
- "{Parameter} was set to {value} to {reason}."
- "{Parameter} is selected for {purpose} since it provides {reason}."
- "In order to {goal}, {tool} was used with {settings}."
- Quotes:
- "The quantization values for I, P and B frames were set to 3 to yield a high picture quality in every frame." [P30]
- "there is an appreciable drop-off in frame rate when resolutions are above 800x600 pixels" [P62]
- "Accurate representation of a game suggests a long video length" [P66]

### Results (analysis)
- Moves in order:
- setup: results given in a table and a scatter plot, with the videos for comparison [P78]
- motion range: states the spread, then compares to traditional video [P79]
- perspective explanation: groups by camera perspective, then a hedged cause ("likely because of the frequent panning effect") [P80, P92]
- scene complexity range and explanation: groups, then a cited mechanism ("[4]") and a plain-cause hedge ("This is likely because") [P93, P94]
- summary pointer: "a visual representation, shown in Figure 6 and in tabular form, shown in Table 5" [P95]
- within-game variation: three games tracked over 30 seconds, one sentence per game [P96]
- resolution sweep and perspective sweep, each followed by a correlation verdict [P100-P102]
- Sentence shapes: "The motion (PFIM) and scene complexity (IBS) for each game is computed" [P78]; "The amount of visual motion varies considerably across all games" [P79]; "First person games have considerably higher motion" [P80]; "Scene complexity varies considerably across all games" [P93]; "There is some correlation between motion and frame rate" [P102]. Present tense for results. "The" or a named game opens most sentences. Few "we" or "this paper" here. Sentences are medium (20-30 words) with a closing causal or contrast clause.
- Templates:
- "{Item} varies considerably across all {items}, from about {low} to about {high}."
- "{Group} have considerably higher {attribute} than do {group}, likely because of {cause}."
- "There is {some|little} correlation between {x} and {y}, with {high} generally resulting in {outcome}."
- Quotes:
- "BF2 and Guild exhibit considerable variation, ranging from bout 0.65 to 0.82 for BF2" [P96]
- "This may be because responsiveness is valued for game play over visual detail" [P94]
- "There is little correlation for either thin client bitrate and motion or scene complexity." [P102]

### Discussion
- absent as a separate section. Interpretation sits inside the results paragraphs ("likely", "probably", a cited mechanism) and in the summary of findings at the start of the conclusion.

### Limitations
- absent as a section. Scope limits are stated in passing: "The goal is not to provide a rigorous, head-to-head comparison of all possible thin client options" [P97]; "this entire paper was written from a thin client" is a footnote [P4].

### Conclusion and future work
- Moves in order:
- restatement: growth in capacity creates the thin client opportunity [P103]
- contributions: four numbered contributions, each tied to a research question [P104]
- implication: measures usable for temporal or quality scaling [P105]
- future work: one sentence naming latency as the next area [P106]
- Sentence shapes: "The growth in capacity and connectivity of networks presents the opportunity" [P103]; "This paper presents a first step at addressing this research area" [P104]; "The intent is for these videos to serve as a public benchmark" [P104]; "Previous research has shown that latency can significantly degrade performance" [P106]. Present tense for claims; "this paper" as subject.
- Templates:
- "This paper presents a first step at addressing {area} with {n} main contributions."
- "The intent is for these {artifacts} to serve as a public {benchmark} for {use}."
- "Thus, another potential area for future work is the study of {topic}."
- Quotes:
- "This paper presents a first step at addressing this research area with 4 main contributions." [P104]
- "Thus, another potential area for future work is the study of latency and thin clients." [P106]
- "The measures of motion in this paper can be leveraged into a working thin client system" [P105]

## B. Results reporting
- How a figure or table is brought in and read, step by step:
- Step 1, a sentence naming the figure and what it shows: "Figure 3.1 shows the comparison of PFIM score and user score." [P36] (note the label reads "Figure 3.1" for both Figure 1 and Figure 2 [P36, P41], a numbering slip)
- Step 2, a verdict in words before the number: "Visually the correlation is significant, with the measured correlation being a strong 0.95." [P36]
- Step 3, the number, with a strength adjective attached: "a moderate measured correlation of 0.68" [P41]
- Step 4, a caveat or decision that follows the number: "However, in the absence of a better metric, analysis of scene complexity for video games proceeds using IBS." [P41]
- Tables are pointed to, not repeated: "provided in tabular form in Table 4 and graphed in a scatter-plot in Figure 5" [P78]
- Multi-panel figures are read by panel: "Figure 10 (left) depicts a comparison of the displayed frame rates for NX and RDP" [P102]
- Every distinct format used for statistics and numbers:
- correlation as a bare decimal with a word for strength: "only 0.51" [P34]; "a moderate 0.63" [P35]
- range as "from about X to about Y": "from about 0.2 to about 0.95" [P79]
- confidence interval, stated in words: "A 95% confidence interval was computed for each slice length" [P66]
- small bounds with a lowercase unit label: "less that 0.005 pfim" [P67]
- frame rate with minimum and maximum in parentheses: "an average of 28.5 f/s (minimum 15 f/s, maximum 33 f/s)" [P65]
- bitrates in bytes with no unit space issues: "average packet sizes of 1163 bytes and 1095 bytes for NX and RDP" [P101]
- resolutions as "800x600 pixels" [P62]; counts as numerals ("16 equal blocks", "29 games") and small counts in words ("four separate times") [P31, P46, P67]
- No descriptive M, SD, p-values, or effect sizes appear anywhere in the paper.
- Tense, person and hedging in results: results are present tense ("is computed", "varies"); methods are past ("was captured"). Person is "the paper" or passive; "our" appears only as "our analysis" [P34]. Hedges come after the number, never before it: "This is likely because" [P80]; "probably attributed to" [P96]; "This may be because" [P94]. Before the number a verdict word ("Visually", "Thus") sets the frame.
- Number load: values live mostly in tables (Table 4 for all games, Table 2 for variation, Table 5 summary) and figures (Figures 5, 6, 10). Prose carries 2-3 numbers per sentence on average, and most results sentences carry one number or none. Most number-dense prose sentence: "With these settings, the PC was still able to maintain an average of 28.5 f/s (minimum 15 f/s, maximum 33 f/s)." [P65], about 3 numerals in one clause.

## C. Characteristic words
1. "Thus," (sentence opener, causal summary): "Thus, 800x600 pixels is chosen for all subsequent game video captures." [P62]
2. "However," (contrast, often followed by a caveat): "However, in our analysis the linear correlation with motion as perceived by the users is weak, only 0.51." [P34]
3. "Moreover," (additive): "Moreover, there is an even greater need for standard videos for game research." [P8]
4. "Furthermore," (additive): "Furthermore, this paper proposes novel measures of motion and scene complexity" [P11]
5. "Namely," (introduces a specific case): "Namely, a computer game hosted on a heavyweight, fat server being streamed as an interactive video" [P6]
6. "Visually" (verdict word before a number): "Visually the correlation is significant" [P36]
7. "likely" (hedge on cause): "likely because of the frequent panning effect of the background" [P80]
8. "probably" (hedge on cause): "probably attributed to the more consistent nature of the view" [P96]
9. "may" (hedge): "This may be because responsiveness is valued for game play over visual detail" [P94]
10. "since" (causal, mid-sentence): "since the number of samples increases" [P67]
11. "In addition," (additive opener): "In addition, uncontrolled system events may cause variance in the video captured" [P67]
12. "exhibit" (report what data show): "BF2 and Guild exhibit considerable variation" [P96]
13. "considerably" (intensifier): "First person games have considerably higher motion than do omnipresent" [P80]
14. "a strong" / "a moderate" (strength adjective before r): "the measured correlation being a strong 0.95" [P36]
15. "Based on" (opens a definition or selection): "Based on this definition, practically all computer games can be classified" [P43]
16. "in the absence of a better" (justifies a fallback): "in the absence of a better metric, analysis ... proceeds using IBS" [P41]
17. "relatively" / "static" (qualifier on a mechanism): "the relatively static nature of the visual game world" [P92]
18. "appreciable" (understated magnitude): "an appreciable drop-off in frame rate" [P62]
19. "Lastly," (final item in a list of contributions): "Lastly, preliminary experiments using a couple of popular thin client technologies" [P11]
20. "a couple of" (plain informal quantity): "a couple of popular thin client technologies and representative games" [P11]

## D. Against the reference profiles
- "we" / "our" per 1k | matches neither (both low; "we" about 1 per 1k, "our" about 2 per 1k) | "we propose a new measure" [P36]; "our research presents" [P11]; "our analysis" [P34]
- Citation rate per 1k | matches advisor (roughly 6 per 1k; bracketed numbers throughout) | "Ma and Zhang [9] propose" [P16]; "[7, 13, 17]" [P7]
- Related work tense | matches advisor | present for cited work: "Peker and Dviakaran [12] present", "They show general performance" [P20]; past only for "latency was found to dominate capacity" [P21]
- Own earlier work | matches advisor | "Tripathi and Claypool [13] propose a measure of motion based on the characteristics of the MPEG encoder" [P17] (third person, not passive)
- Transition-initial sentences | matches advisor (roughly 3 per 100 sentences) | "However," [P34, P41]; "Thus," [P62, P67]; "Moreover," [P7, P8]
- "since" per 1k | matches advisor (about 0.8 per 1k) | "since the number of samples increases" [P67]
- Hedges per 1k | matches neither (roughly 2 per 1k, below both profiles) | "likely" [P80], "probably" [P96], "may" [P94]
- Decimals per 1k | matches advisor (roughly 3 per 1k) | "0.51", "0.70", "0.63", "0.95", "0.68" [P34, P36, P41]
- Oxford comma share | matches neither (mixed, about half) | serial list with final "and" [P13, P43] and without [P43 "Doom, Half-Life, Need for Speed and Flight Simulator"]
- Spaced units ("25 ms") per 1k | matches advisor (low-moderate) | "30 f/s", "30 seconds", "1163 bytes" [P30, P60, P101]
- "ms" / "milliseconds" | matches neither (no latency values given; latency discussed without units) | "latency to dominate capacity" [P21] (no number)
- Person noun | matches advisor | "as perceived by the users" [P34]; "each user visually divided" [P31]; "players" is used only for play ("players view and simultaneously influence" [P44])
- Effect sizes | matches advisor (none) | none reported; "A 95% confidence interval" [P66] is the only inferential statistic
- Descriptives | matches neither (no M/SD pairs anywhere) | statistics are given as bare r values and ranges
- Caption style | matches advisor | noun-phrase captions, no final period: "Figure 3: Frame Rate with and without Capture"; "Table 5: Tabular Summary of Scene Complexity and Motion"
- Definition before use | matches neither (defined inline at first use) | "the percentage of encoded macroblocks, i.e. the percentage of Forward/backward or Intra-coded Macroblocks (PFIM)" [P36]
- Conclusion future work | matches neither | "Thus, another potential area for future work is the study of latency" [P106]
- Roadmap | matches student and advisor (one sentence, semicolon-joined) | "Section 2 relates other work ...; Section 3 presents ..." [P13]
- Method sentence about the design | matches neither (passive, no agent) | "A users study was conducted to subjectively measure" [P29]
- Headline N | absent (no participant count given; "29 games" and "nine clips" are the Ns) | "29 games were selected" [P46]

## E. If a writer with the student's habits imitated this paper
1. They would write the method as "we designed and executed" a study. This paper uses passive past ("A users study was conducted", "the videos were encoded") and reserves "we" for the new contribution ("We propose a new measure", [P36]).
2. They would narrate prior work in past tense ("Peker found", "Ma showed"). This paper uses present tense for what cited work does ("Peker and Dviakaran [12] present a framework") and past only for a specific finding.
3. They would write "Future work could ..." with a modal. This paper states one plain future-work sentence built on "Thus, another potential area for future work is the study of latency" [P106].
4. They would write units with a space and ms ("25 ms"). This paper uses "30 f/s", "30 seconds", "1163 bytes" and gives no latency numbers.
5. They would state significance and effect sizes ("p < .001", dz, Bonferroni). This paper gives a bare Pearson-style r with a strength word and "A 95% confidence interval" [P66], and never tests significance.
6. They would use "players" for perception judgments. This paper uses "users" for perception and "players" only for play ("players view and simultaneously influence the entire set of resources") [P44].
7. They would write captions as full sentences with a final period. This paper uses noun-phrase captions with no final period ("Figure 5: Scatter Plot of Scene Complexity (IBS) and Motion (PFIM) for All Games").
8. They would state causes flatly ("This is because..."). This paper states the same causes with hedges placed after the number ("This is likely because", "probably attributed to") [P80, P96].

## F. Register and word choice
- Academic vocabulary (formal, non-topic, with plainer alternatives):
1. "ascertain" (for "find out"): "to ascertain the variance caused by the system" [P67]
2. "dwarf" (for "outweigh"): "to effectively dwarf variance caused by the system" [P67]
3. "efficacy" (for "effectiveness"): "begin to evaluate the efficacy of thin clients" [P11]
4. "viable" (for "feasible"): "a thin client is viable" [P104]
5. "leveraged" (for "used"): "can be leveraged into a working thin client system" [P105]
6. "predominantly pertain to" (for "mostly concern"): "predominantly pertain to traditional applications" [P24]
7. "synonymous with" (for "the same as"): "the camera location is synonymous with the avatar" [P43]
8. "ubiquitous" (for "universal"): "ubiquitous access for the clients" [P2]
9. "appreciable" (for "noticeable"): "an appreciable drop-off in frame rate" [P62]
10. "subjectively" (for "by opinion"): "to subjectively measure the amount of motion" [P29]
11. "attributed to" (for "due to"): "probably attributed to the more consistent nature" [P96]
12. "tremendous" (for "large"): "a tremendous opportunity for sophisticated computing" [P6]
13. "adequate" (for "good enough"): "performance is often adequate for high capacity links" [P20]
14. "perceptual" (for "perceived"): "improves perceptual quality" [P17]
15. "heterogenous" (for "mixed"): "to connect to heterogenous servers" [P25]
- Nominal style (nominalizations, verbatim):
1. "conceptual characterization of motion and scene complexity" [P95]
2. "more effective representation of visual motion" [P18]
3. "the linear correlation with motion as perceived by the users" [P34]
4. "the system effects on playability" [P43]
5. "viability of streaming video games to thin clients" [P10]
6. "the variation across runs is quite small" [P67]
7. "precise measurements of their motion and scene complexity characteristics" [P8]
8. "user perception" [P11] (with "correlate with user perception" [P11])
- Plain spots (deliberately conversational):
1. Footnote: "In fact, this entire paper was written from a thin client connected to a server over a WAN." [P4]
2. Method aside: "As a simple example, if half of a block changed during half of the playout period, the blocks motion would have been rated as 1" [P32]
3. Thin client setup: "all our experiments use just the LAN setting" [P99]
- Verbs (10 most used):
- (a) what the study or authors do: present, propose, use, define, select, capture, encode, compute, evaluate, measure
- (b) what data show: show, exhibit, vary, correlate, suggest, range, have, indicate, result, dominate
- Typical quotes (4):
- present: "Peker and Dviakaran [12] present a framework for comparing the performance of motion activity" [P15]
- propose: "Tripathi and Claypool [13] propose a measure of motion based on the characteristics of the MPEG encoder" [P17]
- show: "They show general performance is often adequate for high capacity links" [P20]
- exhibit: "BF2 and Guild exhibit considerable variation" [P96]
- One-sentence fingerprint (the five sentences most likely to identify this author):
1. "This work provides detailed measurements of the motion and scene complexity for a wide variety of video games." [P1]
2. "Visually the correlation is significant, with the measured correlation being a strong 0.95." [P36]
3. "However, in the absence of a better metric, analysis of scene complexity for video games proceeds using IBS." [P41]
4. "Thus, it is assumed one 30-second trace is long enough to effectively dwarf variance caused by the system." [P67]
5. "This may be because responsiveness is valued for game play over visual detail [4]." [P94]
