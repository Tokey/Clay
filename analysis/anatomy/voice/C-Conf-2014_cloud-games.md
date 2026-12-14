# Voice: The Effects of Latency on Player Performance in Cloud-based Games (C-Conf-2014_cloud-games)
claypool_first | 2014 | Proceedings of the 13th ACM Network and System Support for Games (NetGames)

Counts below are rough, from one close read of the extracted text (about 54 paragraphs, roughly 3,000 words). Paragraph numbers are [P#].

## A. Section by section

### Abstract (Front, [P1])
- Moves in order:
  - Context: cloud games are a new distribution and play method, with a gap in the research (broken mid-sentence in extraction).
  - Gap: no study compares latency effects on cloud games with traditional games.
  - Contribution: two user studies, one on OnLive, one on GamingAnywhere.
  - Finding: quality of experience and performance both degrade linearly with latency.
  - Stronger finding: cloud games behave like first-person avatar games.
  - Implication: for designers and cloud system developers.
- Sentence shapes: 5 sentences, all long (about 20-30 words). Opens with the subject or a short adverbial ("More significantly, latency affects..."). Present tense for findings, present perfect for the gap. "This paper presents" is the contribution opener.
- Templates:
  - "While there has been some work {studying X}, there has not been sufficient research on {gap}." (paraphrase of [P1])
  - "This paper presents the results of two user studies that measure {effect} on {system}."
  - "Analysis of the results shows {outcome A} and {outcome B} degrade {shape} with an increase in {factor}."
  - "These results have implications for {audience A} and {audience B}."
- Quotes:
  - "Analysis of the results shows both quality of experience and user performance degrade linearly with an increase in latency." [P1]
  - "More significantly, latency affects cloud-based games in a manner most similar to that of traditional first-person avatar games" [P1] (trimmed, 20 words)

### Introduction ([P2]-[P8])
- Moves in order:
  - Background: rise of networks and games enables cloud games; the server keeps game content, the client shows video [P2].
  - Constraint: bandwidth needs match streaming video; packet loss is tolerable; latency is the dominant problem [P3].
  - Literature pointer: "numerous studies" on latency and games, with a "(e.g., [2], [3], [4])" string cite [P4].
  - Gap argument, long and contrastive: cloud games resemble traditional games in interaction but differ in the way latency matters [P5].
  - Study summary: "This paper presents details on two user studies" [P6].
  - Results preview, with the headline number in the text [P7].
  - Roadmap, one sentence with semicolon-joined sections [P8].
- Sentence shapes: P2-P3 open with the topic noun ("The increase in power...", "Cloud-based games require..."), not with "We". Transitions open many sentences ("Moreover,", "Yet,", "Specifically,", "In particular,"). Gap sentence in P5 uses "To the best of our knowledge" (hedged novelty claim). Long sentences, 25-35 words, with appositives and dashes avoided in favour of commas.
- Templates:
  - "The {technology} has enabled {new thing} as a new method for {activity}."
  - "This leaves {factor} as the dominant {problem} that can affect {audience}."
  - "There have been numerous studies on the effects of {factor} and {domain} (e.g., [2], [3], [4])."
  - "To the best of our knowledge, there has yet to be a scientific exploration of {X}."
  - "The rest of this paper is organized as follows: Section II presents {A}; Section III describes {B}; and Section IV analyzes {C}."
- Quotes:
  - "has enabled cloud-based games as a new method for distributing and playing computer games." [P2]
  - "This leaves latency as the dominant network degradation that can affect a user’s experience" [P3] (apostrophe is curly in source)
  - "Moreover, cloud-based games are relatively robust in the face of modest packet loss [1]." [P3]
  - "Both studies had over 30 users play short game sessions with a third-person avatar game" [P6]

### Related work ([P9]-[P14])
- Moves in order:
  - Taxonomy: three areas (latency and traditional games; cloud games; latency and cloud games) [P9].
  - Prior latency-and-games work by genre, then a caveat that results "may not hold" for cloud games [P10].
  - One paragraph per closest prior study, each with the same two-part shape: what the authors did, then what they did not do [P11], [P12], [P13].
  - Bridge: "we conducted two separate user studies" [P14].
- Sentence shapes: prior work is in the past tense with the author name as subject ("Shea et al. [6] conducted", "Chen et al. [7] discussed", "Jarschel et al. [8] conducted"). Each paragraph opens with "While" and a concession, then "they did not". Almost every study paragraph is a 2-3 sentence concession-plus-gap structure. Citation markers are numeric square brackets, placed right after the author name.
- Templates:
  - "{Author} et al. [N] conducted a {type} of {system} and specifically measured {quantity}."
  - "While the authors found {finding}, they did not measure {gap}."
  - "While closely related to the work in this paper, the authors did not compare {A} with {B}."
  - "The effects of {factor} on {genre} has been studied for many {genres}, including {examples} [N]."
- Quotes:
  - "Shea et al. [6] conducted a systematic analysis of cloud-based game platforms" [P11]
  - "While the authors found system delay rose linearly with latency, they did not measure the impact of delay" [P11] (trimmed)
  - "Chen et al. [7] discussed the effects of network latency, packet loss, and bitrate on frame rates" [P12] (trimmed)
  - "In order to measure the effects of latency on player performance, we conducted two separate user studies" [P14]

### Methodology: study setup (OnLive and GamingAnywhere, [P15]-[P34]; summary [P35]-[P36])
- Moves in order:
  - System description: what the cloud system is, and how the user connects to it [P15], [P23].
  - Game choice and why it fits: named game, then one line on the objective measure [P16], [P24].
  - Hardware and network setup, very specific: CPU, GPU, RAM, OS, adapters, LAN speeds [P17], [P18], [P27], [P28], [P29].
  - Latency control: Dummynet, the baseline latency, the seven or six chosen levels and the order [P19], [P29].
  - Pilot-driven choices, justified in one sentence: "Based on pilot studies" [P19], [P25], [P27], [P29].
  - Participant instructions and demographics [P20], [P30].
  - Trial procedure: practice round, timed trials, subjective feedback after each trial [P21], [P32].
  - Recruitment, then incentive, then the total n [P22], [P34].
  - Session length, a one-sentence fact [P33].
  - Summary: a single recap paragraph, then a caveat that latency values differed by game and team [P35], [P36].
- Sentence shapes: Passive or "had users" causative in procedure ("Our OnLive user study had users play the 1999 arcade hit"); past tense for what was done ("Users were solicited", "were read a script", "was controlled by Dummynet"). Subject is "users", "participants", "the study", "the system", or "we" in the choice sentences ("we chose", "we used"). Numbers are heavy here; units are spelled out ("milliseconds", "minute"). Sentences are long but not multi-clause dense; relative clauses are rare.
- Templates:
  - "{System} provides {feature}, and users {action}."
  - "The objective measure of performance is {measure}."
  - "Based on pilot studies, {n} different {things} were chosen, from {min} to {max} {unit} in steps of {step} {unit}."
  - "Users were solicited from {source} through {channel}."
  - "In total, {N} users participated in the {system} study."
- Quotes:
  - "Our OnLive user study had users play the 1999 arcade hit called Crazy Taxi." [P16]
  - "The objective measure of performance is the time to get the ball to the goal." [P24] (trimmed to 16 words: "The objective measure of performance is the time to get the ball to the goal.")
  - "Based on pilot studies, seven different latencies were chosen, from 0 to 150 milliseconds in steps of 25 milliseconds" [P19]
  - "In total, 34 users participated in the GamingAnywhere study." [P34]
  - Summary caveat, verbatim: "Note, the latency values, and to a lesser extent the subjective questions, were different for each game since:" [P36]

### Results or analysis ([P37]-[P43])
- Moves in order:
  - Roadmap for the section, with a pointer to technical reports [P37].
  - Demographics, one short paragraph per study [P38], [P39].
  - Subjective result, OnLive: figure callout, axis reading, points, regression R2 [P40].
  - Subjective result, GamingAnywhere: scale, test named in prose, p-value, figure callout, axis reading, R2 [P41].
  - Objective result, OnLive: what the measure is, figure callout, axis reading, R2 [P42].
  - Objective result, GamingAnywhere: measure, direction note ("the lower the time, the better"), R2 [P43].
- Sentence shapes: present tense for what the figures show ("look", "depicts", "has"), past for procedure. Subject is "The connected points", "The x-axis", "The points", or "The test". "The higher the points, the better." and "Note, for Neverball, the lower the time, the better." are short interpretive closers. Mostly passive-free; few "we" in results.
- Templates:
  - "Figure {N} depicts the results."
  - "The x-axis is {X} and the y-axis is {Y}."
  - "The points are {the values averaged across all users} at the indicated {X}, shown with standard error bars."
  - "The connected points look {shape}, {direction}, and, in fact, a linear regression has an R2 of about {r}."
  - "The test was statistically significant at p={p}, indicating {effect}."
- Quotes:
  - "The connected points look almost linear, sloping down left to right and, in fact, a linear regression has an R2 of about 0.92." [P40]
  - "The test was statistically significant at p=0.002, indicating latency affected user QoE." [P41]
  - "The R2 is a more modest 0.70." [P43]
  - "Figure 4 depicts the results." [P40]

### Discussion ([P44]-[P50], folded into the results heading; no separate section)
- Moves in order:
  - Framing: why compare with traditional games, plus a definition sentence for perspective [P44].
  - Definitions of two perspectives, avatar and omnipresent, each as its own paragraph with example genres [P45], [P46].
  - Normalization and the comparison method, one paragraph [P47].
  - Finding 1: traditional avatar games are more sensitive than omnipresent ones [P48].
  - Finding 2: cloud games follow the first-person curve [P49] (one sentence).
  - Explanation: "We surmise this result stems from..." then a two-part mechanism (local vs. cloud handling) with "Thus" as the close [P50].
- Sentence shapes: Definitions open with "With an avatar-interaction perspective, the user..." (a prepositional framing). The mechanism is contrastive: "In a traditional game, ..." then "However, in a cloud-based game, ..." Ends with "Thus," and a claim.
- Templates:
  - "With {a perspective} perspective, the user {verb} the game through {unit}."
  - "We surmise this result stems from {cause} that differs from that of {comparison}."
  - "In a traditional game, {action} can be handled immediately by {local component}."
  - "However, in a {new system}, {action} cannot be shown until {steps}."
- Quotes:
  - "We surmise this result stems from the nature of user interaction with cloud-based games that differs from that of traditional games." [P50]
  - "Thus, the responsiveness of a cloud-based game is directly impacted by even small amounts of latency" [P50]
  - "For cloud-based games, both Crazy Taxi and Neverball most closely follow the latency degradation curve of traditional first person avatar games" [P49] (one sentence; trim as needed)

### Limitations
- Absent as a heading. The closest caveat is [P36] (latency values and questions differed across the two studies, for two teams and two systems). No sample-size, generalization or demographic limit is stated in prose.

### Conclusion and future work ([P51]-[P54])
- Moves in order:
  - Context: why cloud systems matter, and what is less understood [P51].
  - Restatement of the two studies, with the systems named and both contributions numbered inside the sentence [P52].
  - Findings in one short paragraph: "The results show...", the 25% figure, implication for providers [P53].
  - Future work: additional genres, arcade expectations, latency compensation, jitter [P54].
- Sentence shapes: "This paper presents..." opener. Contributions listed as "1) ...; and 2) ..." inside one sentence. Future work opens "For future work, ..." and then "Study of ... is also possible future work." No "Future work could" pattern.
- Templates:
  - "This paper presents the results of two user studies that explore the impact of {X} on {Y}."
  - "The results show {system class} are sensitive to even modest amounts of {factor}."
  - "For future work, additional user studies with {genre} would help flesh out {result}."
  - "The sensitivity of {X} to {factor} suggests applying {technique} to mitigate {effect}."
- Quotes:
  - "The results show cloud-based games are sensitive to even modest amounts of latency" [P53]
  - "For future work, additional user studies with cloud-based games from other genres would help flesh out the results in Figure 8." [P54]
  - "In summary, we conducted two user studies on cloud-based game systems" [P35] (summary paragraph, labelled conclusion in the extraction)

## B. Results reporting
- How a figure is brought in and read (step by step):
  1. Callout sentence, always the same form: "Figure 4 depicts the results." [P40]
  2. Axis sentence: "The x-axis is the added latency in milliseconds and the y-axis is the QoE." [P40]
  3. Data sentence: "The points are the QoEs averaged across all users at the indicated latencies, shown with standard error bars." [P40]
  4. Shape verdict: "The connected points look almost linear, sloping down left to right" [P40]
  5. Number: "...a linear regression has an R2 of about 0.92." [P40]
  - Second example, same pattern with a different verdict: "Figure 5 depicts the results." then "The connected points look somewhat linear with a R2 of about 0.86, with a more significant drop between 100 and 150 milliseconds." [P41]
  - Objective figures (Fig. 6, Fig. 7) reuse the same frame word for word ("The data points are the scores averaged across all users...", "As for earlier graphs, the connected points look almost linear") [P42], [P43]. Repetition is deliberate and total.
- Every distinct format used for statistics and numbers (each quoted once):
  - Test with lower-case p and no spaces: "statistically significant at p=0.002" [P41]
  - Uppercase R2 as plain text, "of about" plus two decimals: "a linear regression has an R2 of about 0.92" [P40]
  - R2 with no hedge word: "The R2 is a more modest 0.70." [P43]
  - Percent with "about" and no decimal: "about 95% of the users" [P38]
  - Age as a hyphenated range: "18-22 years old" [P38]
  - Scale with spaced hyphen: "7 point scale (1 - worst, 7 - best)" [P40]
  - Normalized scale as a range with parenthetical poles: "from 0 (worst) to 1 (best)" [P47]
  - Duration spelled out, no abbreviation: "about 1 minute" [P16]; "milliseconds" spelled out throughout.
  - No M, SD, dz, or confidence intervals anywhere in the text.
- Tense, person and hedging in results: present tense for figures ("look", "depicts", "shows"), past for procedure. "we" is almost absent in results; the subject is a figure part or "the test". Hedges: "about" (before most numbers), "almost", "somewhat", "in fact", "more modest". After a number, the author often adds one interpretive sentence ("The higher the points, the better."). Before a number, the author names the construct and the averaging ("The points are the QoEs averaged across all users").
- Number load: values live mostly in figures (Figs. 4-8) and in prose for demographics and R2. Table I (setup) carries the design numbers. A typical results sentence carries 1-2 numbers; the densest prose sentence is [P38]: "For the OnLive Crazy Taxi study, about 95% of the users were 18-22 years old and about 70% were male." (4 numbers in 19 words). Numbers per 100 words in the results section are roughly 3-4 (rough).

## C. Characteristic words
Non-topic words and phrases, most characteristic first (rough, from one read):
1. "degrade" (verb for getting worse): "user performance degrade linearly with an increase in latency" [P1]
2. "look" (for a plotted shape): "The connected points look almost linear" [P40]
3. "albeit" (concession): "albeit with a slightly steeper slope" [P42]
4. "Moreover" (addition, sentence-initial): "Moreover, cloud-based games are relatively robust" [P3]
5. "Yet" (contrast, sentence-initial): "Yet, while cloud-based games are similar to traditional games" [P5]
6. "While" (concession opener, about 9 uses): "While closely related to the work in this paper" [P13]
7. "However" (contrast, mechanism): "However, in a cloud-based game, user actions cannot be shown" [P50]
8. "Thus" (close of a mechanism): "Thus, the responsiveness of a cloud-based game" [P50]
9. "surmise" (hedged explanation): "We surmise this result stems from" [P50]
10. "in fact" (emphasis before a number): "and, in fact, a linear regression has an R2" [P40]
11. "about" (hedge before numbers, roughly 15 uses): "a linear regression has an R2 of about 0.92" [P40]
12. "almost" (hedge on shape): "look almost linear" [P40]
13. "somewhat" (weaker hedge on shape): "look somewhat linear" [P41]
14. "perhaps" (hedged judgement): "perhaps not surprising" [P7]
15. "more significant" (comparison of a drop): "with a more significant drop between 100 and 150 milliseconds" [P41]
16. "flesh out" (verb for expanding a result): "would help flesh out the results in Figure 8" [P54]
17. "Note," (sentence-initial flag before an interpretive fact): "Note, for Neverball, the lower the time, the better." [P43]
18. "as follows" (roadmap frame): "The rest of this paper is organized as follows" [P8]
19. "a more modest" (softened magnitude): "The R2 is a more modest 0.70." [P43]
20. "Based on pilot studies," (justifying a design choice, about 5 uses): "Based on pilot studies, seven different latencies were chosen" [P19]

(Also common: "users" as the person noun, "in order to" as purpose opener [P14], "Specifically," [P5], "In particular," [P7], "In summary," [P35].)

## D. Against the reference profiles
- Mean sentence length | matches advisor | rough: most sentences 18-30 words, about 22 on average (rough estimate)
- Short sentences (share) | matches advisor | about 8 of about 150 under 12 words, e.g. "The higher the points, the better." [P42]
- One-sentence paragraphs | matches neither | about 6 of 54, e.g. "The total time for a user to complete the user study session was about 10 minutes." [P33]
- Paragraph length | matches neither | roughly 55 words and about 2.5 sentences per paragraph (rough)
- "we" per 1k words | matches student | about 5-6 uses, about 2 per 1k (rough); "we conducted two separate user studies" [P14]
- "our" per 1k words | matches neither | about 5 uses, under 2 per 1k; "Our OnLive user study had users play" [P16]
- Past-tense verb share | matches student | methods and related work in past: "each user was read a script providing instructions" [P30]
- Present-tense verb share | matches advisor | results and intro in present: "The connected points look almost linear" [P40]
- Related work tense | matches student | past: "Chen et al. [7] discussed the effects of network latency" [P12]
- Own earlier work | absent as a row (only the technical reports, cited as "the appropriate technical reports [10], [11]" [P37]; no self-citation prose)
- Hedges per 1k | matches student | about 10 per 1k ("perhaps", "about", "almost", "somewhat", "generally", "may") (rough)
- Subordinator-initial sentences | matches advisor (more so) | about 8% (While, Once, Upon, After, If, As) (rough)
- Transition-initial sentences | matches advisor (more so) | about 10% (Yet, However, Thus, Moreover, Specifically, In particular, Still) (rough); "Yet, while cloud-based games are similar" [P5]
- "since" per 1k | matches student | one use, causal in a caveat: "were different for each game since:" [P36]
- "while" per 1k | matches student | about 9 uses, about 3 per 1k: "While the authors found system delay rose linearly" [P11]
- Citation rate per 1k | matches advisor | about 20 markers, about 6 per 1k (rough)
- Oxford comma share | matches neither | mixed, 1 of about 5 serial lists: "their age, gender, and previous game experience" [P30] vs. "gender, age and major" [P20]
- Spaced units ("25 ms") per 1k | matches advisor | "ms" about 4 times: "33 ms and 66 ms" [P31]
- "ms" per 1k / "milliseconds" per 1k | matches neither | "milliseconds" about 25 uses, about 8-10 per 1k: "every 100 milliseconds of latency" [P7]
- Decimals per 1k | matches advisor | about 3 per 1k: "an R2 of about 0.92" [P40]
- Headline N | matches neither | digits, not words: "In total, 49 users participated in the OnLive study." [P22]
- Person noun | matches advisor | "users" about 30 times vs "players" about 6: "player performance degrades" [P14] (rough)
- Descriptives | matches neither | no M/SD in the prose; means only as "averaged across all users ... shown with standard error bars" [P40]
- Effect sizes | matches advisor | none (no dz or d); only R2 and a Friedman test p-value: "statistically significant at p=0.002" [P41]
- Caption style | matches advisor | 2-9-word noun phrase, no final period (as extracted): "Fig. 4. QoE for Crazy Taxi on OnLive versus Latency"
- Definition before use | matches advisor | separate definition sentence: "The game perspective defines how a user views the game world on a screen." [P44]
- Conclusion future work | matches neither | "For future work, additional user studies ... would help flesh out" [P54]; not "Future work could"
- Roadmap | matches advisor and student (both) | one sentence, semicolon-joined: "Section II presents work related to this research; Section III describes..." [P8]
- Method sentence about the design | matches student | "we conducted two separate user studies" [P14]
- Nominalizations per 1k words | matches advisor (above both; rough) | heavy: "degradation", "interaction", "responsiveness", "sensitivity", "performance", "tolerance" (rough estimate 50+ per 1k)

## E. If a writer with the student's habits imitated this paper
1. Writing "The results show users' scores" with a past-tense verb. This paper keeps results in present ("The connected points look almost linear" [P40]) and puts only procedure in past.
2. Using "we" and "our" about 2.8 and 5 times per 1k. This paper uses "we" sparingly and "our" only in study names ("Our OnLive user study" [P16]).
3. Writing "25 ms" with a space. This paper spells out "milliseconds" throughout ("every 100 milliseconds of latency" [P7]); the abbreviation "ms" appears only in the pilot-choice lists [P31].
4. Reporting means with (M = ..., SD = ...) or dz with Bonferroni. This paper reports only R2 and a Friedman p-value [P41], with no effect size; means are shown only as figure points with standard error bars.
5. Writing "Thirty-one participants" as a headline. This paper uses digits: "In total, 49 users participated in the OnLive study." [P22].
6. Writing "players" for the person noun. This paper writes "users" for participants (about 30 times vs "players" about 6) and reserves "player" for constructs ("player performance" [P7]).
7. Closing the future-work paragraph with "Future work could ...". This paper opens "For future work, additional user studies..." [P54] and closes with "is also possible future work".
8. Adding Oxford commas as a fixed rule. This paper is mixed: "their age, gender, and previous game experience" [P30] sits beside "gender, age and major" [P20]. Also, writing figure captions as full sentences with a final period; this paper's captions are short noun phrases with no final period (as extracted: "Fig. 7. User Times for Neverball on GamingAnywhere versus Latency").

## F. Register and word choice
- Academic vocabulary (formal, non-topic, with a plainer alternative):
  1. degrade (for "get worse"): "user performance degrade linearly with an increase in latency" [P1]
  2. albeit (for "though"): "albeit with a slightly steeper slope" [P42]
  3. surmise (for "guess"): "We surmise this result stems from" [P50]
  4. Moreover (for "also"): "Moreover, cloud-based games are relatively robust" [P3]
  5. Subsequent (for "later"): "Subsequent latencies were based on player groups" [P31]
  6. indicating (for "showing"): "indicating latency affected user QoE" [P41]
  7. explicitly (for "directly"): "did not explicitly measure player performance" [P12]
  8. conducted (for "ran" or "did"): "Shea et al. [6] conducted a systematic analysis" [P11]
  9. modest (for "small"): "even modest amounts of latency" [P53]
  10. more significantly (for "more importantly"): "More significantly, latency affects cloud-based games" [P1]
  11. flesh out (for "expand"): "would help flesh out the results in Figure 8" [P54]
  12. fundamentally different (for "different"): "a fundamentally different underlying system architecture" [P10]
  13. in that (for "because"): "in that his/her actions have a more global influence" [P46]
  14. appropriate (for "right" or "suitable"): "the appropriate technical reports" [P37]
  15. "In order to" (for "to"): "In order to measure the effects of latency" [P14]
- Nominal style (noun-heavy phrases built on nominalizations, verbatim):
  1. "the sensitivity of cloud-based games to latency" [P54]
  2. "the latency degradation curve of traditional first person avatar games" [P49]
  3. "the nature of user interaction with cloud-based games" [P50]
  4. "the responsiveness of a cloud-based game" [P50]
  5. "convenient game distribution models" [P51]
  6. "both quality of experience and user performance" [P1]
  7. "the effects of latency on player performance" [P14]
  8. "the latency tolerance threshold" (in the Fig. 8 text, as extracted)
- Plain spots (deliberately plain or conversational):
  1. "making it relatively easy for even novices to understand the controls" [P24]
  2. "The total time for a user to complete the user study session was about 10 minutes." [P33]
  3. "participants were provided with refreshments during the study" [P22]
- Verbs:
  (a) What the study or authors do: conducted, used, measured, recorded, chose, provided, controlled, solicited, compared, presents, describes, had (users play).
  (b) What the data show: show, look, find, finds, indicate, degrade, depict(s), slope, follow, drop.
  Typical quotes:
  - conducted: "we conducted two separate user studies" [P14]
  - depict: "Figure 4 depicts the results." [P40]
  - show: "The results show cloud-based games are sensitive to even modest amounts of latency" [P53]
  - look: "The connected points look almost linear" [P40]
- One-sentence fingerprint (5 sentences, verbatim, most recognizable):
  1. "Analysis of the results shows both quality of experience and user performance degrade linearly with an increase in latency." [P1]
  2. "The connected points look almost linear, sloping down left to right and, in fact, a linear regression has an R2 of about 0.92." [P40]
  3. "We surmise this result stems from the nature of user interaction with cloud-based games that differs from that of traditional games." [P50]
  4. "Still, results from such work is used for comparison of the effects of latency on cloud-based games in this paper." [P10]
  5. "Thus, the responsiveness of a cloud-based game is directly impacted by even small amounts of latency" [P50]
