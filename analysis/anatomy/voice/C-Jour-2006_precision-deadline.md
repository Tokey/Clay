# Voice: Latency and Player Actions in Online Games (C-Jour-2006_precision-deadline)
claypool_first | 2006 | Communications of the ACM (Journal)

## A. Section by section

### Abstract (P1 only)
- Moves in order:
  - scene-setting: opens with a dated, first-person snapshot of the game population, [P1]
  - significance: says growth in players and games is matched by growth in diversity, [P1]
- Sentence shapes: 3 sentences, all present tense, all active. Openings: "The growth and penetration" (4 words), "As we write this, it is 5 A.M." (first-person frame), "This proliferation is matched by" (demonstrative subject). Numbers as digits with commas. Long sentences (25 to 30 words).
- Templates:
  - "As we write this, it is {time} on a {day}, and {source} is reporting that {number} players are playing."
  - "{Trend} is matched by equivalent growth in {dimension}."
- Quotes:
  - "As we write this, it is 5 A.M. local time on a weekday morning" [P1]
  - "more than 250,000 players are playing approximately 75,000 games online worldwide" [P1]

### Introduction (P2 byline, P3 to P7; the heading "Latency and Player Actions in Online Games" stands in for it)
- Moves in order:
  - problem: latency shapes how players experience the game and how games are designed, [P3]
  - mechanism: client-server architecture, server authority, and why latency hurts performance, [P4]
  - sources: lists the network components that add latency, [P5]
  - evidence: gives typical latency ranges with a citation, [P6]
  - thesis: offers the paper's categorization and says it is validated, [P7]
- Sentence shapes: openings "Latency determines not only", "Most online games run on", "Latency for an action can be attributed", "Typical LAN latencies, including those", "Propitiously, not all player interactions". Present tense; mostly impersonal passive ("can be attributed to"). One "we" in the whole introduction. Citations as bare brackets [8], [7].
- Templates:
  - "{Factor} determines not only how {agents} experience {thing} but also how to {verb} {object}."
  - "{Action} can be attributed to many {components}, including {list}."
  - "Some {actions} (such as {example}) are greatly affected by {factor}, while others tend to be less sensitive."
- Quotes:
  - "Latency determines not only how players experience online gameplay" [P3]
  - "Some actions (such as shooting a sniper rifle at a moving target) are greatly affected by latency" [P7]
  - "we offer our novel categorization of the effects of latency on different player actions" [P7]

### Related work (absent as a section)
- Prior studies are compressed into the first paragraph of the results opening, [P19]. There is no separate survey. "A number of studies have measured the effect of latency on performance" [P19] is present perfect, the only related-work-style claim.

### Methodology or system (the categorization framework, P8 to P18)
- Moves in order:
  - axes: names the two dimensions, [P8]
  - definitions: one sentence per term, placed before any figure, [P8, P9]
  - worked example: a shooting case, then a contrast case, each ending in a generalization, [P10, P11]
  - second example: a movement case with a tight deadline, [P12, P13]
  - model definitions: interaction model and game perspective, [P14 to P16]
  - consequences: which game types sit where on the plane, [P17, P18]
- Sentence shapes: "Consider a shooting action in", "However, when the player is", "This example illustrates", "The interaction model defines how", "For games with the avatar-interaction model". Present tense throughout. The authors are the subject of "we offer" only once; otherwise the framework is the subject. Frequent "typically", "tend to", "generally", "often".
- Templates:
  - "{Term} is the {definition} required to complete an action."
  - "Consider a {action} in which {agent} must {verb} {object} to {goal}."
  - "This example illustrates our insight, that {property}."
  - "{Category} games with {model} are generally less sensitive to latency."
- Quotes:
  - "Precision is the accuracy required to complete an action successfully" [P8]
  - "This example illustrates our insight" [P11]
  - "Actions in games with an omnipresent model are generally less sensitive to latency" [P18]

### Results or analysis (P19 to P25, read against Figures 2 and 3)
- Moves in order:
  - prior-work frame: how earlier studies measured latency and why they validate the framework, [P19]
  - figure left: two first-person games, each described then read, [P20]
  - figure middle: two third-person games, same pattern, [P21]
  - figure right: two omnipresent games, same pattern, [P22, P23, P24]
  - generalization: the curve shape depends on the mix of actions, [P25]
- Sentence shapes: "The graphs on the left show", "The top-left graph depicts", "The experiments measured", "These experiments had players", "There is a noticeable upward trend in". Figure-reading sentences are present; experiment descriptions are past. Experiments are the subject, not authors. Hedges sit beside numbers ("about 35%", "approximately").
- Templates:
  - "The {position} graph depicts the effects of latency on {action} in {game} [{cite}]."
  - "There is a noticeable {upward or downward} trend in {measure} as latency increases."
  - "The experiments measured {measure} during {condition}."
- Quotes:
  - "The graphs on the left show the effects of latency on two games" [P20]
  - "There is a noticeable overall downward trend in performance as latency increases" [P20]
  - "the experiments found no significant drop-off in performance until after 500msec of latency" [P21]

### Discussion (P26 to P28; no heading)
- Moves in order:
  - tolerance: explains the gray band in the figure as a visual threshold, [P26]
  - usefulness: a list of who benefits (designers, network designers, players), [P27]
  - closing summary: ranks game types by resilience, [P28]
- Sentence shapes: "The horizontal gray area in the figure is", "Gameplay quality is generally acceptable", "So they know the latency tolerances". P27 uses sentence fragments with a leading label ("Game designers.") and a "So they ..." continuation, which reads conversationally. Present tense.
- Templates:
  - "The {shaded or marked region} in the figure is a visual indicator of {construct}."
  - "{Audience}. So they {verb} {object}, {benefit}."
- Quotes:
  - "The horizontal gray area in the figure is a visual indicator of player tolerance for latency" [P26]
  - "So they know the latency tolerances of different player actions" [P27]

### Limitations (absent)
- No limitations paragraph. The only hedge toward scope is "The exact latency tolerance threshold depends on the game" [P26].

### Conclusion and future work (absent)
- No conclusion or future-work section. P28 closes the piece. The only forward-looking phrase is "providing a framework for studying and engineering future online games" [P7].

## B. Results reporting
- How a figure is brought in, step by step:
  1. Lead with the figure and its position: "The graphs on the left show the effects of latency on two games" [P20].
  2. Name the game and cite it: "The top-left graph depicts the effects of latency on shooting a high-precision gun in Unreal Tournament 2003 [1]" [P20].
  3. Explain the metric in one clause: "The experiments measured the average hit fraction during two-player battles" [P20].
  4. Read the direction in words before any number: "There is a noticeable overall downward trend" [P20].
  5. Anchor with one number and a qualifier: "with a sharp drop (about 35%) in accuracy at 100msec of latency" [P20].
  - Example 2: "The graphs in the middle show the effects of latency for two games with the avatar model" [P21], then "adding only five seconds to about two minutes of combat gameplay" [P21].
- Every distinct format used:
  - percent with "about": "about 35%" [P20]
  - unit attached without a space: "100msec" [P20]; "msec" is used throughout, never "ms" or "milliseconds"
  - spelled-out small counts with a time unit: "five seconds", "about eight minutes" [P21, P23]
  - digit with a decimal: "2.5 seconds" [P23] (the only decimal in the paper)
  - thousands with commas: "250,000 players" [P1]
  - normalized scale: "from 0 (worst) to 1 (best)" [caption, Figure 3]
  - no means, SDs, p-values, confidence intervals, or effect sizes anywhere
- Tense, person and hedging in results: figure reading is present ("depicts", "show", "is"); experiment description is past ("measured", "had", "found"). No "we" in results. Before a number the text gives a qualitative direction; after a number it gives a verdict on magnitude, e.g. "the relative decrease in performance ... is small" [P21]. Hedges are "about", "approximately", "generally", and "noticeable" as a loose word for "clear". "Significant" appears without a test ("no significant drop-off" [P21]).
- Number load: values live in prose and in the figures (no tables). A typical results sentence carries 1 to 2 numbers. Most number-dense prose: "while latency values of up to 2.5 seconds increased total build time by 14 seconds" [P23] (3 numbers in one sentence).

## C. Characteristic words
1. however: "However, when the player is shooting a weapon with lower precision" [P11]
2. typically: "typically involve tens of msec of latency" [P6]
3. generally: "are generally less sensitive to latency" [P18]
4. tend to: "first-person games tend to have greater precision" [P17]
5. often: "omnipresent games often involve more indirect interaction" [P17]
6. noticeable: "There is a noticeable upward trend in lap time" [P20]
7. illustrates: "This example illustrates our insight" [P11]
8. insight: "This example illustrates another insight" [P13]
9. consider: "Consider a shooting action in which the player targets an opponent" [P10]
10. the greater ... the greater: "the greater the precision required, the greater is the effect" [P11]
11. while (concessive): "While there is an overall downward trend" [P21]
12. moreover: "Moreover, the effects of packet loss are mitigated" [P3]
13. thus: "Thus, actions in games using an avatar model" [P18]
14. by the same token: "By the same token, omnipresent games tend to have looser deadlines" [P17]
15. for example: "For example, a first-person shooter with more movement" [P25]
16. some ... others: "Some actions ... while others tend to be less sensitive" [P7]
17. greatly: "are greatly affected by latency" [P7]
18. not only ... but also: "not only how players experience online gameplay but also" [P3]
19. visual indicator: "is a visual indicator of player tolerance" [P26]
20. players (person noun): "more than 250,000 players are playing" [P1]

## D. Against the reference profiles
- Paragraph length | matches neither | paragraphs run about 90 to 120 words (P3, P15), well above 71 or 70; typically 3 to 5 sentences
- One-sentence paragraphs | matches neither | rare; most paragraphs have 2 to 5 sentences
- "we" per 1k words | matches student | about 4 uses in about 2,300 words (~2 per 1k), low; "we offer our novel categorization" [P7]
- "our" per 1k words | matches neither | about 2 uses, well below both 5.07 and 3.98
- Past-tense verb share | matches advisor | present dominates framework and figure reading; past only for specific experiments
- Present-tense verb share | matches advisor | present dominates overall
- Related work tense | matches student | "The experiments found no significant drop-off" [P21] and "The experiments measured" [P22], though "have measured" [P19] appears
- Own earlier work | matches neither | no self-citation visible
- Hedges per 1k | matches advisor | roughly 12 per 1k ("typically", "generally", "often", "tend to", "may")
- Subordinator-initial sentences | matches advisor | roughly 6 to 7% ("If the latency", "When the player aims", "While these studies")
- Transition-initial sentences | matches advisor | roughly 5% ("However,", "Moreover,", "Thus,", "By the same token,")
- "since" per 1k | matches student | one use in about 2,300 words, "since the first-person perspective demands" [P17]
- "while" per 1k | matches student | roughly 2.5 per 1k ("While these studies", "while others")
- Citation rate per 1k | matches advisor | roughly 6 per 1k (about 14 bracketed citations)
- Oxford comma share | matches student | serial comma in every 3-plus list found, "sports games, and racing games" [P15]
- Spaced units ("25 ms") per 1k | matches neither | zero spaced units; unspaced "10msec", "100msec"
- "ms" per 1k / "milliseconds" per 1k | matches neither | "msec" used about 40 times; "ms" and "milliseconds" absent
- Decimals per 1k | matches neither | one decimal in about 2,300 words, "2.5 seconds" [P23]
- Effect sizes | matches advisor | none reported
- Person noun | matches student | "players" throughout, e.g. "players are playing" [P1]
- Caption style | matches student | fragment with final period: "Player performance versus latency for individual actions." (Figure 2)
- Definition before use | matches advisor | separate definition sentence before the figure-reading text: "Precision is the accuracy required to complete an action successfully" [P8]
- Method sentence about the design | matches neither | "we offer our novel categorization" [P7] is a claim, not a study design
- Nominalizations per 1k | matches advisor | dense ("the effect of latency on player performance" [P11], "validation of the classification" [P19]), likely near 50 per 1k (rough)

## E. If a writer with the student's habits imitated this paper
1. Heavy first-person framing. The paper uses "we" about 2 per 1k and "our" about 1 per 1k, mostly in "As we write this" [P1] and "our insight" [P11]. A student-habit writer would add "we designed and executed" frames. Instead the paper states the framework impersonally: "Consider a shooting action in which the player targets an opponent" [P10].
2. Past tense for the framework. Student habit puts the setup in past tense. This paper keeps the classification in present tense ("Actions with greater precision and tighter deadlines are sensitive to even modest latencies" [P7]) and saves past for the specific experiments ("The experiments measured the average hit fraction" [P20]).
3. Spaced units. A student-habit writer writes "25 ms" and "milliseconds". This paper writes "100msec" and "10msec" with no space, and never "ms".
4. Statistics. A student-habit writer adds M, SD, dz, and Bonferroni. This paper reports none. It uses words like "about 35%" and "approximately 75,000 games" [P1], and calls results "significant" only loosely ("no significant drop-off" [P21]).
5. Under-hedging. The student profile sits at about 9.6 hedges per 1k; this paper runs near 12. Typical students state effects flatly. This paper writes "typically" and "tend to" before most general claims ("first-person games tend to have greater precision" [P17]).
6. Choppy paragraphs. A student writer with 20% one-sentence paragraphs would split this material. The paper keeps 3 to 5 sentences per paragraph and chains them with "However," "Moreover," and "Thus," instead.
7. Undefined terms in the figure paragraph. A student writer defines terms inside the figure paragraph. This paper defines "Precision" and "Deadline" as separate sentences before any figure-reading text ([P8], [P9]).
8. Vague figure positioning. A student writer cites a figure as a whole. This paper names position and game in one opening sentence: "The graphs on the left show the effects of latency on two games" [P20]; "The top-left graph depicts" [P20].

## F. Register and word choice
- Academic vocabulary (formal, non-topic, with a plainer alternative):
  1. "Propitiously, not all player interactions are equally sensitive to latency" [P7] (plainer: "Fortunately")
  2. "Actions ... are more impervious to Internet latencies" [P7] (plainer: "less affected by")
  3. "the salient properties" [P7] (plainer: "the main properties")
  4. "Latency can be attributed to many network components" [P5] (plainer: "caused by")
  5. "empirically determined lower bound latencies" [P5] (plainer: "measured minimum latencies")
  6. "will significantly impede a player's movement" [P13] (plainer: "slow")
  7. "to mitigate its effects" [P3] (plainer: "reduce")
  8. "for finer granularity of control" [P16] (plainer: "finer control")
  9. "an insignificant amount" [P24] (plainer: "a tiny amount")
  10. "are more resilient to the effects of latency" [P28] (plainer: "hold up better under")
  11. "a visual indicator of player tolerance" [P26] (plainer: "a sign of how much")
  12. "perception and sense of immersion" [P26] (plainer: "feeling")
  13. "Internet latencies can degrade gameplay" [P28] (plainer: "hurt")
  14. "a novel categorization" [P7] (plainer: "a new way to sort")
  15. "The exact latency tolerance threshold depends on the game" [P26] (plainer: "The limit depends on the game")
- Nominal style (nominalizations, verbatim):
  1. "our novel categorization of the effects of latency" [P7]
  2. "allow both validation of the classification" [P19]
  3. "the degradation is most notable" [P28]
  4. "player tolerance for latency" [P26]
  5. "the effect of latency on player performance" [P11]
  6. "the precision and deadline requirements" [P14]
  7. "quality of service (QoS) for online games" [P27]
  8. "a framework for studying and engineering future online games" [P7]
- Plain spots (deliberately conversational):
  1. "When the player aims and shoots, the gun hits any opponent within the circle." [P10]
  2. "Consider a movement action in which a player must traverse a suspended beam to reach a treasure." [P12]
  3. "So they know the latency tolerances of different player actions" [P27]
- Verbs:
  - (a) what the study or authors do: measured, set up, offer, illustrates, categorize (passive), validated (passive), depicts (for figures), defines.
  - (b) what the data show: show, depicts, found, increases, decreases, drop, trend.
  - Typical quotes: "The experiments measured the average hit fraction" [P20]; "The top-left graph depicts" [P20]; "This example illustrates our insight" [P11]; "The graphs on the left show" [P20].
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "As we write this, it is 5 A.M. local time on a weekday morning" [P1]
  2. "Propitiously, not all player interactions are equally sensitive to latency." [P7]
  3. "The horizontal gray area in the figure is a visual indicator of player tolerance for latency." [P26]
  4. "So they know the latency tolerances of different player actions" [P27]
  5. "This example illustrates our insight" [P11]
