# Voice: Effects of Adaptive Time Delay on First Person Shooter Games (T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho)
tokey_first | 2024 | FDG 2024 (work-in-progress paper, about 2,100 words of body text; all counts below are rough hand counts)
## A. Section by section
Note: the extraction lost the headings for 2 (related work), 2.1, 2.4, 4 and 4.1; they are inferred from numbering (2.2 Fairness, 2.3 Time Delay, 4.2 Quality of Experience survive). The Figure 2, 5 and 6 paragraphs sit in the caption block and are cited as [Fig. N para].
### Abstract
- Moves in order: (1) Problem: latency hurts responsiveness and fairness, so QoE. (2) Existing technique plus its drawback, joined by ", but has the drawback of". (3) Proposed technique and its promise. (4) Aim: "This study assesses ..." with a stated focus. (5) Study size, apparatus and one-clause result, no values.
- Sentence shapes: 5 sentences, about 21 words each, all present tense, all active, no "we". Subjects are the factor, the technique or the study: "Latency impacts individual responsiveness", "Time delay applies a fixed", "Adaptive time delay dynamically adds", "This study assesses QoE for", "A 38-person user study with". Parentheses only for abbreviations "(FPS)", "(QoE)". One number in the whole abstract (38).
- Templates:
  - "{Factor} impacts {quality A} and {quality B} in {genre} games, degrading the quality of experience (QoE)."
  - "{Existing technique} {does X} to {goal}, but has the drawback of {cost} regardless of whether {condition}."
  - "{New technique} {does X} only when {condition}, improving {benefit A} while preserving {benefit B}."
  - "This study assesses {measure} for {technique} with a focus on the potential benefits of {A} compared to {B}."
  - "A {N}-person user study with a custom {genre} game shows {effect} with {factor}, but less so for {technique}."
- Quotes: "Adaptive time delay dynamically adds latency only when players interact, improving average responsiveness while preserving fairness." [P1]; "but has the drawback of adding latency regardless of whether players are interacting or not" [P1]; "A 38-person user study with a custom FPS game shows degredations to QoE with latency" [P1, typo in original].
### Introduction (3 paragraphs)
- Moves in order: (1) Context and stakes: genre popularity, why latency matters, then "Unfortunately," turns to the unavoidable problem (2 long sentences, 33 and about 47 words). (2) Existing technique in one definition sentence, "However," drawback, "We propose", mechanism, expected benefit with "This should preserve". (3) Scope: "There are two aspects ... 1) ... 2)", narrowed to the first; system ("We implement"); study ("We designed and conducted"); headline result ("Analysis of data from 38 users shows"). No roadmap, no contribution list, no research questions.
- Sentence shapes: openers "First-Person Shooter (FPS) games are", "Time delay is a latency", "However, with time delay, players", "We propose adaptive time delay", "This should preserve the fairness", "There are two aspects of", "Analysis of data from 38". Present tense except "We designed and conducted ... users played". "We" acts 3 times; otherwise the technique or the paper acts. Sentences are long and right-branching, with participle tails (", making latency a critical concern", ", potentially gaining a competitive advantage", ", thereby neutralizing"). Spaced dashes carry asides and "i.e.," glosses. Only number: 38.
- Templates:
  - "{Genre} games are among the most popular in esports, demanding {skills}, making {factor} a critical concern for {stakeholders}."
  - "Unfortunately, {factor} from {source} in {setting} is unavoidable and differences in {factor} can cause {problem}."
  - "We propose {technique} as a potential improvement over {baseline}."
  - "This should preserve {gain} from {baseline}, while improving {benefit} and, hence, overall {outcome} of {group}."
  - "There are two aspects of {technique} that need to be assessed: 1) how {A}, and 2) how {B}."
  - "Analysis of data from {N} users shows {main effect}, but {technique} provides an overall better {outcome} compared to {baseline}."
- Quotes: "Unfortunately, latency from the network in online multiplayer environments is unavoidable" [P2]; "This work-in-progress paper studies the first of these: the impact of adaptive latency on QoE." [P4]; "We designed and conducted a user study with Zombiefield where users played with different amounts of fixed and adaptive latency" [P4].
### Related work (background, 4 short topic subsections: QoE, Fairness, Time Delay, adaptive time delay)
- Moves in order: (1) QoE: claim, restated claim, two cited findings each with values and a named game. (2) Fairness: claim with "also", then "Specifically," one cited sentence. (3) Worked example read off Figure 1: setup, event, "However, due to", "Consequently,", "This scenario highlights". (4) Time delay: industry practice, then what the technique does with a four-source bracket; Figure 2 reuses the same example; "Note, that" states the cost. (5) Proposal restated ("We propose" again), Figure 3 read left/right, expected benefit with "should".
- Sentence shapes: openers "Latency in FPS games can" (twice), "Quax et al. [7] showed", "Liu et al. [4] observed", "Consider the example in Figure", "Consequently, the player on Client", "Note, that this adjustment increases". Cited authors as subject only twice, with past reporting verbs and present-tense findings; all other citations are end brackets. The example is told in present tense with named actors ("Client A", "Client B", "The server"). It is a tutorial, not a survey: about 11 references, no gap statement, no comparison to closest work.
- Templates:
  - "{Factor} in {genre} games can also impact {quality} between competing players."
  - "{Author} et al. [n] showed that even {factor} around {value} can negatively impact {measure} for players of {game}."
  - "{Author} et al. [n] observed that reducing {factor} from {a} to {b} improves {measure} by around {p}% for {game}."
  - "Consider the example in Figure {N} where {setup}."
  - "This scenario highlights {problem} to {party} who loses out due to {cause}."
  - "Figure {N} illustrates an example, where {technique} is activated on the left when {A} but deactivated on the right."
- Quotes: "Quax et al. [7] showed that even network latencies around 100 ms can negatively impact QoE" [P5]; "Consider the example in Figure 1 where two players are connected to the same server" [P7]; "This scenario highlights unfairness to Client A who loses out due to having higher network latency." [P7]; "Note, that this adjustment increases Client B’s response time over their base network latency" [P9].
### Methodology (3.1 Game Environment, 3.2 Experimental Design, then setup, procedure, questions, recruiting, ethics)
- Moves in order: (1) One-sentence overview that lists the three steps. (2) Game: what it is, screenshot pointer, player view, supported actions. (3) Game mechanic that carries the manipulation, as four parallel "With ..." sentences. (4) Spawn rules with exact probabilities and hit points. (5) Round length and conditions: lead-in sentence with colon, numbered list of 3 conditions, lead-in "The experimental parameters are:", bullet list. (6) Hardware in one sentence. (7) Procedure: tutorial, practice, 10 rounds, random order. (8) Measures: lead-in "The questions were:", bullet list with the exact wording. (9) Recruiting and pre-game data. (10) Ethics.
- Sentence shapes: openers "Our methodology to evaluate the", "Zombiefield is a single-player FPS", "With no network latency, interactions", "For our study, Zombiefield was", "After a brief tutorial, participants", "Participants were recruited using university", "The study was approved by". The game and the design are in present tense ("Zombiefield supports", "The experiment has three distinct"); what happened is in past tense, about half of it passive ("was modified", "was shuffled", "were recruited", "were told"). The game or "Zombiefield" is the usual subject; "we" appears once ("We also collected"). Numbers are dense and exact (75 seconds, 4 minutes, 10 rounds, 50%, 10%, 2 HP). Two footnotes. No mention of counterbalancing beyond random shuffle, no power analysis.
- Templates:
  - "Our methodology to evaluate {effect} on {outcome} is to build {system}, design and conduct a user study, and analyze the results."
  - "{Game} is a {genre} game developed in {engine} to evaluate the effects of {factor} on {players}."
  - "With {condition}, interactions with {objects} {are} {consequence}."
  - "For our study, {Game} was modified to have fixed-length rounds ({T} seconds) with configurable {parameters}."
  - "Then, each participant played {N} rounds of the game, each round {T} seconds long, going through all combinations of {parameters}."
  - "Participants were recruited using {channel} targeting individuals with varying amounts of {experience}."
- Quotes: "The round order was shuffled randomly for each participant." [P20]; "Zombiefield solicits in-game feedback from players between each round" [P21]; "The study was approved by our Institute Review Board (IRB)." [P24]; "With time delay, interactions with all zombies is always lagged by the highest network latency." [P13].
### Results (demographics, then Quality of Experience)
- Moves in order: (1) N, table pointer, how to read the table, then demographics with a plain gloss after each ("players were experience gamers", "reactions were fast"). (2) Figure 5: pointer, axes, series by color, what a point is, trend, then the comparison of interest. (3) t-tests: two significant contrasts in one sentence, then "However," the non-significant one. (4) Figure 6 (CDFs): reads a direction despite non-significance. (5) Figure 7: restates the two questions, pointer, three observations.
- Sentence shapes: openers "A total of 38 users", "Figure 5 depicts QoE versus", "The x-axis is the added", "Each point is the mean", "The graph indicates that the", "An unpaired t-test for the", "From the graph, there’s more". Figures and tests are the subjects; no "we" at all. Present tense for what figures and tests show, past for what users did.
- Templates:
  - "A total of {N} users participated in the study. Table {N} summarizes their demographics."
  - "Figure {N} depicts {measure} versus {factor} for the different {conditions}."
  - "The x-axis is {variable} in {unit} and the y-axis is {measure} ({scale})."
  - "Each point is the mean value across all users for that condition, bounded by a 95% confidence interval."
  - "The graph indicates that {measure} generally {falls} as {factor} increases, which is consistent with expectations and prior work."
  - "An unpaired t-test for {measure} between {A} (M={m}, SD={s}) and {B} (M={m}, SD={s}) shows a significant difference; t = {t}, p < {p}."
- Quotes: "A total of 38 users participated in the study." [P25]; "Figure 7 shows user acceptance versus QoE rating." [P27]; "Most users found the experience acceptable as QoE increased above 3.0." [P27]; "The graph indicates that the QOE generally decreases as latency increases, which is consistent with expectations and prior work." [Fig. 5 para].
### Discussion and limitations (one section, 3 paragraphs)
- Moves in order: (1) Expectation ("On the surface, ... should be better ... since"), then "However, since" the complication, then the possible downside ("In some cases, ... may be worse"). (2) "The results show both of these aspects.": finding one, "However," finding two, "This indicates that" the first aspect holds, the second aspect "is our current, ongoing work". (3) Limitations: "A limitation of the current work is that", "Thus, while ... it only", "Moreover, ... whereas", "..., too, whereas". No comparison to prior work, no implications paragraph, no citations.
- Sentence shapes: openers "On the surface, adaptive time", "However, since the latency adapts", "In some cases, the varying", "The results show both of", "This indicates that the first", "A limitation of the current". Present tense, active, no "we" (one "our"). 4 of about 13 sentences open with a transition. Dash pairs enclose the restated claim. No numbers at all.
- Templates:
  - "On the surface, {technique} should be better for {outcomes} than {baseline} since {reason}."
  - "However, since {complication}, the actual benefits are less clear."
  - "This indicates that the first aspect of {technique} – that {claim} – can be realized."
  - "The second aspect of {technique} – that {claim} – is our current, ongoing work."
  - "A limitation of the current work is that {system} is {restriction}."
  - "Moreover, {system} has only one {feature} – {detail} – whereas typical {genre} games have multiple {feature} choices."
- Quotes: "The results show both of these aspects." [P29]; "However, the benefits are slightly worse than would be for a fixed (i.e., constant) latency at the average adaptive value." [P29]; "Thus, while it does provide for assessment of adaptive versus fixed time delay, it only emulates an FPS game" [P30]; "Zombiefield has only one map, too, whereas typical FPS games are played over a range of maps styles" [P30].
### Conclusion (2 paragraphs, future work folded in)
- Moves in order: (1) Five-sentence re-run of the abstract: problem, existing technique ("To address unfairness,"), its cost ("While fair,"), "We propose", "We evaluate ..., leaving ... as future work". (2) Study in one sentence, finding in one hedged sentence with no values, ongoing work in one sentence with an "(e.g., ...)" gloss.
- Sentence shapes: openers "Network latency significantly affects player", "To address unfairness, time delay", "While fair, this degrades the", "We propose adaptive time delay", "A 38-person user study had", "Analysis of the results indicates", "Our current ongoing work is". Present tense; one causative past ("had participants play"). The only number is 38.
- Templates:
  - "{Factor} significantly affects {outcome} in {genre} games, degrading {A} and {B} for {setting}."
  - "While {virtue}, this degrades {outcome} even when {condition}."
  - "We evaluate the potential benefits of {technique} to {outcome}, leaving the impacts on {other outcome} as future work."
  - "A {N}-person user study had participants play {task}, each round with different amounts of {factors}."
  - "Analysis of the results indicates {technique} has the potential to improve {outcome} over {baseline}."
  - "Our current ongoing work is to assess {technique} in {richer setting}, where {detail}."
- Quotes: "Network latency significantly affects player experience in FPS games, degrading responsiveness and fairness for PvP encounters." [P31]; "While fair, this degrades the low-latency player experience even when they are not interacting with high-latency players." [P31]; "Our current ongoing work is to assess adaptive time delay in a PvP FPS game setting" [P32].
## B. Results reporting
- Bringing in a figure, step by step: (1) "Figure N depicts/shows {y} versus {x}" as its own short sentence; (2) one sentence for both axes with unit and scale; (3) one sentence mapping colors to conditions; (4) one sentence saying what a point is and its error bars; (5) "The graph indicates that" plus the general trend, tied to expectation; (6) the comparison of interest, read off visual separation. Example 1: "The x-axis is the added latency in milliseconds and the y-axis is the QoE (1-low to 5-high)." then "There are two sets of data: blue is fixed time delay and green is adaptive time delay." [Fig. 5 para]. Example 2: "Figure 7 shows user acceptance versus QoE rating." then "From the graph, there’s more variation in acceptability for lower QOE scores (1-2.5)." [P27]. A table gets the same treatment: pointer ("Table 1 summarizes their demographics."), reading rule ("Numeric values are means with standard deviations in parentheses."), then the quoted column labels are defined after first use.
- Formats (each quoted once): "(M=20.2, SD=3.8)"; "with a range of 17 to 37 years"; "(94.7%)"; "t = 4.99, p < 0.001 at 𝛼= 0.05"; "t = -1.53, p = 0.13 at 𝛼= 0.05"; "bounded by a 95% confidence interval"; "(1-low to 5-high)"; "(1 low to 5 high)"; "from 0 to 0.6 as QoE scores rose from 1 to 2.5"; "above 3.0"; "by around 20%". The test is named in the sentence subject ("An unpaired t-test for the QoE between ..."), the statistics follow a semicolon, alpha is restated after every p. No degrees of freedom, no effect size, no correction, no per-latency values in prose.
- Tense, person and hedging: present for figure and test ("depicts", "shows", "indicates"), past for user behaviour ("rated", "reported", "increased", "rose") and once for a null result ("there was no statistically significant difference"). No first person. Before a number: the condition name; after a number: a plain-language reading ("reactions were fast, on average, typical of experienced gamers") or a "suggesting" clause. Hedges cluster on the key comparison: "generally decreases", "slight separation", "it appears that", "slightly better QoE overall". A non-significant test is still read for direction: "Despite the lack of statistically significant difference, in the CDFs it appears that adaptive time delay has a slightly better QoE overall" [Fig. 6 para].
- Number load: values live in figures (per-condition means with CIs), Table 1 (demographics) and one t-test paragraph. Figure-reading sentences carry 0 to 2 numbers; the trend sentences carry none. The t-test paragraph is the exception (about 21 decimals in 2 sentences; M and SD repeated for every contrast). Most number-dense prose: "with fixed time delay (M=3.5, SD=1.1) conditions shows a significant difference; t = 4.99, p < 0.001 at 𝛼= 0.05" [P26].
## C. Characteristic words
1. thereby (4 times) - "thereby neutralizing the advantage", "thereby equalizing latencies", "thereby decreasing their responsiveness"
2. potential / potentially (about 6) - "as a potential improvement over (fixed) time delay"
3. should, for an expected effect (3) - "This should preserve the fairness gain"
4. However, sentence-initial (4) - "However, there was no statistically significant difference"
5. – i.e., ... – inside spaced dashes or parentheses (4) - "– i.e., goes from low to high and back –"
6. assess / assessment (about 6) - "that need to be assessed", "to support assessment"
7. solicits / soliciting - "the game soliciting QoE opinions between rounds"
8. custom / bespoke - "a custom FPS game called Zombiefield", "our bespoke FPS game"
9. due to (4) - "unfairness due to differences in network latencies"
10. shows (about 6) - "Analysis of data from 38 users shows"
11. depicts - "Figure 5 depicts QoE versus latency"
12. indicates - "The graph indicates that", "This indicates that"
13. users, for the sample in results - "the mean value across all users"
14. slightly / slight - "slightly worse", "The slight separation in the blue and green trendlines"
15. even when (2) - "even when they are not interacting with the other players"
16. whereas (2) - "whereas typical FPS games have multiple weapon choices"
17. Analysis of ... shows / indicates, as subject (2) - "Analysis of the results indicates"
18. provides for (2) - "Adaptive time delay provides for better QoE"
19. aspect(s) (5) - "The results show both of these aspects."
20. versus (4) - "QoE versus latency", "adaptive versus fixed time delay"
- Also: "Unfortunately,", "Specifically,", "Consequently,", "Thus,", "Moreover,", "Note, that", "Consider the example", "On the surface,", "overall" (4), "hence", "afforded by".
## D. Against the reference profiles
- Mean sentence length | matches student | about 105 sentences over about 2,100 words, roughly 20 words; several 45-60-word sentences (P2, P14) offset by short pointers
- One-sentence paragraphs | matches neither | about 3 of 31 (P11, P17, P19), roughly 10%
- "we" per 1k words | matches advisor | 7 uses, about 3.3 per 1k ("We propose" 3 times)
- "our" per 1k words | matches advisor | 7 uses, about 3.3 per 1k (lower than both; nearer advisor)
- Related work tense | matches student | "Quax et al. [7] showed", "Liu et al. [4] observed" (past reporting verb, present finding)
- Hedges per 1k | matches advisor | about 25 (should, potential, may, slightly, appears, generally, around), roughly 12 per 1k
- Subordinator-initial sentences | matches student | 1 clear case of about 105 ("While fair, this degrades"); "since" is never sentence-initial
- Transition-initial sentences | matches neither | about 11 of 105, roughly 10% (However 4, Unfortunately, Specifically, Consequently, Thus, Moreover, Then), above both
- "since" per 1k | matches advisor | 2 uses, about 0.95 per 1k, both in P28
- "while" per 1k | matches neither | about 5 uses, 2.4 per 1k, between the two
- Citation rate per 1k | matches student | 8 brackets, 11 references, roughly 4-5 per 1k
- Oxford comma share | matches neither | 3 of 4 lists ("age, gender, and self-rated gaming skill" vs "(fixed time delay, adaptive time delay or none)")
- "ms" per 1k / "milliseconds" per 1k | matches student | "ms" 7 times, always spaced ("125 ms to 25 ms"), about 3.3 per 1k; "milliseconds" only twice, to name a unit
- Decimals per 1k | matches student | about 28, far above both, 21 of them in P26
- Headline N | matches neither | "A total of 38 users participated in the study." and "A 38-person user study"; numeral, never spelled out
- Person noun | matches advisor | "users" in results and in the N sentences (about 9); "participants" only in procedure (about 9); "players" for the game population
- Descriptives | matches advisor | "(M=20.2, SD=3.8)", "(M=4.2, SD=0.6)", unspaced
- Effect sizes | matches advisor | none; t and p only, no Bonferroni
- Caption style | matches neither | 3-11-word noun phrases (advisor) but with a final period (student): "Figure 5: QoE versus latency."; Table 1 has none
- Definition before use | matches student | axes, colors and the quoted table labels are defined inside the figure or table paragraph, after the pointer
- Conclusion future work | matches advisor | "Our current ongoing work is to assess"; no "Future work could"
- Roadmap | matches neither | none
- Method sentence about the design | matches student | "We designed and conducted a user study with Zombiefield"; plus an advisor-like list overview in P11
## E. If a writer with the advisor's habits imitated this paper
1. Would put related work in present tense ("Quax et al. find"); this paper uses a past reporting verb with a present finding: "showed that ... can negatively impact", "observed that reducing ... improves".
2. Would write the headline N as a spelled number with a numeral in parentheses; this paper writes "A total of 38 users participated" and uses "38-person user study" in both abstract and conclusion.
3. Would spell out "milliseconds" or avoid units in prose; this paper writes every latency value as a spaced "N ms" and keeps "milliseconds" for naming an axis or column unit.
4. Would end the introduction with a roadmap sentence; this paper ends it on the headline result and has no roadmap.
5. Would drop the final period on captions; this paper keeps short noun-phrase captions but ends figure captions with a period.
6. Would define terms in a separate sentence before the figure paragraph; this paper names the figure first, then defines axes, colors, points and table labels in the same paragraph.
7. Would write "Our future work is to ... Other future work could ..."; this paper has one "Our current ongoing work is to assess" sentence and a participle tail, "leaving the impacts on fairness as future work".
8. Would call the sample "users" everywhere and open the design with "We assess the effects of ... via a user study"; this paper switches noun by section (players, participants, users) and writes "We designed and conducted a user study".
- Also likely: opening sentences with "Since" or "While"; here "since" stays mid-sentence and "However," carries the turns.
## F. Register and word choice
- Academic vocabulary:
  1. solicits (asks for) - "Zombiefield solicits in-game feedback from players between each round"
  2. afforded by (given by) - "the equal latencies afforded by fixed time delay"
  3. neutralizing (cancelling) - "thereby neutralizing the advantage typically held by players"
  4. equalizes (evens out) - "equalizes latency across clients"
  5. mitigate (reduce) - "to mitigate some of the effects of network latency"
  6. disparities (differences) - "disparities in network latencies can provide an advantage"
  7. emulates (imitates) - "it only emulates an FPS game with player-to-player interactions"
  8. bespoke (custom) - "our bespoke FPS game Zombiefield"
  9. inflicts (does) - "Each bullet inflicts 1 damage on any type of zombie."
  10. depicts (shows) - "Figure 5 depicts QoE versus latency for the different techniques."
  11. thereby (so) - "thereby decreasing their responsiveness"
  12. Consequently (so) - "Consequently, the player on Client B secures the treasure"
  13. artificially (on purpose) - "by artificially adding delay to messages"
  14. preserve (keep) - "This should preserve the fairness gain from fixed time delay"
  15. realized (achieved) - "can be realized"
- Nominal style: "individual responsiveness and player-versus-player fairness"; "adaptation of added latency"; "a degradation in QoE with latency"; "acceptability of the round conditions"; "assessment of adaptive versus fixed time delay"; "more variation in acceptability"; "the lack of statistically significant difference"; "The slight separation in the blue and green trendlines".
- Plain spots: "there’s a 50% chance of spawning three weak (standard) zombies" [P14]; "leaving the player on Client A empty-handed" [P7]; "Zombiefield has only one map, too" [P30]. Also "On the surface," [P28] and "loses out" [P7].
- Verbs (a) study or authors: propose (3), assess (about 5), evaluate (3), implement, designed and conducted, build, studies, solicits, collected, recruited. Typical: "We propose adaptive time delay as a potential improvement"; "This study assesses QoE for adaptive time delay"; "We implement a custom FPS game called Zombiefield"; "We also collected participants’ reaction times using a custom tool".
- Verbs (b) data: shows (about 6), indicates (3), depicts (2), summarizes, suggesting, appears, highlights, increased / rose, decreases, provides. Typical: "Analysis of data from 38 users shows a degradation in QoE with latency"; "The graph indicates that the QOE generally decreases"; "Figure 5 depicts QoE versus latency"; "suggesting users were more likely to view the game favorably".
- One-sentence fingerprint:
  1. "We propose adaptive time delay as a potential improvement over (fixed) time delay." [P3]
  2. "Each point is the mean value across all users for that condition, bounded by a 95% confidence interval." [Fig. 5 para]
  3. "On the surface, adaptive time delay should be better for player performance and experience than fixed time delay since the average latency is lower." [P28]
  4. "A limitation of the current work is that the Zombiefield game is single player." [P30]
  5. "Analysis of the results indicates adaptive time delay has the potential to improve player quality of experience over fixed time delay." [P32]
