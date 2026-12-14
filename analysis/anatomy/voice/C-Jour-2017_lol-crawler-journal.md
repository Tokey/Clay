# Voice: On the Impact of Software Patching on Gameplay for the League of Legends Computer Game (C-Jour-2017_lol-crawler-journal)
claypool_first | 2017 | Springer Computer Games Journal
(Text extraction lacks Section 2 and has intro/conclusion paragraphs out of order; counts are rough.)
## A. Section by section
### Abstract
- Contrast opener: traditional patches versus modern game patches.
- Gap: little or no published analysis combining game data and patch data.
- Contribution: "We analyzed" the effect of patches on one game.
- Method list: four numbered items joined by semicolons.
- Findings: two numeric findings, one general finding.
- Caveat: effects need interpretation of patch text.
- Sentence shapes: "Traditionally, most software patches...", "However, modern computer games use...", "Despite the importance of changes...", "We analyzed the effect of...", "Analysis of the data shows...". Past tense for work, present for findings; "we" once; long numbered sentence; many numbers (160, 7700, 11,000, 465,000).
- Templates: "Traditionally, {X} have {did Y}. However, modern {Z} use {X} to {W}." / "Analysis of the data shows that {actor} {does X} about {N}x more often than {Y}." / "While {X} can be {Y}, the effects of {X} are not straightforward."
- Quotes: "Patches tend to keep player-chosen champions close to a win rate of 50%." [P1]; "We analyzed the effect of patches on gameplay" [P1].
### Introduction
- Context contrast: traditional versus modern patches.
- Game identification: parenthetical name, company, year.
- Gap with citation: importance of balance, little analysis.
- Prior sites and research: what exists and why insufficient.
- Novelty claim: "To the best of our knowledge".
- Contribution paragraph: "our project gathered and analyzed ..." plus site.
- Sentence shapes: "While traditional software patches...", "Despite the importance of game balance...", "Existing 3rd party Web sites allow...", "To the best of our knowledge...", "To analyze the impact of...". Past/present perfect; "our project" and "we"; sentences 25-40 words; parentheses for citation and game info.
- Templates: "Despite the importance of {A} to {B} ({cite}), there has been little analysis of {C}." / "Existing {sites} allow {X}, but do not allow {Y}." / "To the best of our knowledge, there has been no {X}."
- Quotes: "there has been little analysis of the effects of LoL patches on gameplay" [P78]; "we designed and developed a publicly available Web site" [P79].
### Related work
- Absent as a section in the extracted text; prior work handled inside the introduction in two sentences (existing Web sites; prior research on security patches). Figures 1-2 show third-party sites.
- Sentence shapes: present perfect "Prior research has more extensively analyzed..."; no named authors.
- Templates: "Prior research has more extensively analyzed {X}, but primarily for {Y}."
- Quotes: "Prior research has more extensively analyzed the impact of software patches" [P78].
### Methodology / system
- Data constraints: API limits and production key.
- Problem and need: no random-game function.
- Sampling procedure: seed players, expand, dedupe, sample.
- Definitions: "patch change", "patch file".
- Taxonomy: three levels, bulleted with (e.g., ...).
- Classification: keywords then manual pass; error terms defined.
- System description: Web site purpose, stack, page tours.
- Sentence shapes: "The API provides complete...", "Since the default API key...", "Our approach to sampling proceeds...", "We use the term...", "Once the list of games...", "In order to allow for...". Mix of present (system, API) and past (what was done); "we" sparing; passive for procedure ("were pulled"); dashes and parentheses frequent.
- Templates: "We use the term “{X}” to mean {Y}." / "Our approach to {task} proceeds with {step}." / "{X} was not done as {reason}." / "In order to allow for {X}, we implemented {Y}."
- Quotes: "After manually examining the patch change text, we devised a taxonomy" [P11]; "Lol Crawler is implemented in PHP, nodeJS15 and C#." [P30].
### Results / analysis
- Roadmap sentence for the section.
- Sample size and data yield.
- Figure introduction: "Figure N depicts ..." plus axes plus "From the graph, ...".
- Interpretation with domain reasoning (why win rates cluster at 50%).
- Top-5 lists and role table readings.
- Combination analysis with expectation, then regression, then caution.
- Outlier narratives A, B, C.
- Sentence shapes: "From the graph, ...", "The pick rate distribution in Figure 6 is...", "Early seasons had...", "Bug fixes, the most common...", "Contrast that with...". Present tense for figures, past for events; "we" rare ("we compute"); numbers inline and in tables; medium length with dashes.
- Templates: "Figure {N} depicts {chart} of {Y} versus {X}. The x-axis is {A} and the y-axis is {B}." / "From the graph, {observation}, suggesting {interpretation}." / "{A} are the most common, with a median of {N} per {unit}." / "The most likely explanation is that {cause}."
- Quotes: "Note, however, there are many points in each quadrant" [P56]; "Figure 15 depicts the result." [P55]; "There are three trendlines, one for each type of patch change." [P50].
### Discussion
- Not a separate section; interpretation sits in analysis and in the case study.
- Case study: lettered A-E scenarios; each explains mechanism, then effect on rates.
- Sentence shapes: "After this patch file, there is...", "Such reworks often encourage...", "Thus, there are game situations...", "In this case, it appears...", "The overall benefits depend upon...". Present tense generalizations, past for patches; domain terms; hedges "likely", "possibly", "seemed".
- Templates: "{X} often {effect}, however {Y} simultaneously {opposite effect}." / "In this case, it appears {claim} as {evidence}." / "The {A} depends upon {B} and whether {C}."
- Quotes: "Ban rates are usually less volatile" [P76]; "the latter case seemed to hold" [P74].
### Limitations
- Absent as a section; inline limits on classifier ("lacks consistent language that can aid in categorization") and on API data (only most recent 10 normal games).
- Sentence shapes: "Quality of life changes do not use...", "Game data is available for normal ... too, but only..."
- Templates: "{X} lacks consistent language that can aid in {Y}."
- Quotes: "but only the most recent 10 games for each player is available" [P3].
### Conclusion and future work
- Summary of project: data gathered, methods, site.
- Game data finding; patch data finding; combined finding.
- Usefulness claim for players and designers.
- Future work: other modes, other data, other games with genre caveat.
- Sentence shapes: "Analyzing game data for ... shows...", "Analyzing patch data for ... shows...", "Analysis combining ... shows...", "Future work could include...", "Other possible future work includes...". Present tense findings; numbers repeated from abstract.
- Templates: "Analyzing {data} for {N} {units} shows {finding}." / "Future work could include study of {X}." / "Other possible future work includes {Y}, but {Z} may differ."
- Quotes: "Future work could include study of other LoL game modes" [P83]; "should be useful for LoL players and game designers" [P82].
## B. Results reporting
- Figure bring-in: (1) "Figure N depicts {chart}", (2) axes sentence, (3) "From the graph," reading, (4) hedged cause. Examples: "Figure 9 depicts a horizontal bar chart of the number of champions released each season." [P48]; "Figure 14 depicts a scatter plot of the win rate against the number of patch changes for that champion." [P54].
- Statistic formats, each once: "the correlation coefficient is 0.991" [P38]; "with an equation of y = 10x + 0.3" [P56]; "a median of 34 changes per patch file" [P50]; "The precision and recall were 94.3% and 65.7% respectively." [P46]; "a slope of 0.000005" [Fig 10 text]; "70% of the champions have a ban rate of under 1%" [P40]; "from about 5% for half of the distribution to over 20% for top 2%" [P39].
- Tense: present for what a figure shows ("depicts", "are"), past for events and data collection; "we" rare in results; hedges "appear", "suggesting", "likely", "perhaps". Before a number: figure reading; after: domain explanation, often "perhaps because ...".
- Number load: values live mostly in prose and captions; tables hold summaries. Typical sentence carries 1-2 numbers. Most dense: "In total, Riot Games has applied path files to LoL 164 times with 7710 total patch changes." [P45]
## C. Characteristic words
1. "depicts" - "Figure 9 depicts a horizontal bar chart"
2. "From the graph," - "From the graph, there appear to be more points"
3. "Thus," - "Thus, a single patch file typically contains many"
4. "However," - "However, the tails of the distribution do not fit"
5. "In addition," - "In addition, interpretation of patch changes"
6. "Instead," - "Instead, a novel method ... is needed"
7. "Roughly," - "Roughly, this means every net increase"
8. "likely / most likely" - "most likely causing his low win rate to drop"
9. "perhaps" - "Perhaps correspondingly, Assassins have the lowest pick rate."
10. "suggesting" - "suggesting the values are normally distributed"
11. "appear(s)" - "the data does appear to lie upon the line"
12. "generally" - "generally not too influential"
13. "fairly" - "fairly consistent across patch changes"
14. "somewhat" - "only somewhat more common"
15. "seemed" - "the latter case seemed to hold"
16. "novel" - "a novel method to gather a representative sample"
17. "Note, however," - "Note, however, there are many points"
18. "(e.g., ...)" - "(e.g., amount of damage dealt per attack)"
19. "(see Section N)" - "(see Section 3.1)"
20. "players / users" - "players explored the changes", "familiar to many users"
## D. Against the reference profiles
Mean sentence length | matches advisor | many 20-35 word sentences with dashes (rough)
Paragraph | matches advisor | about 3-5 sentences in analysis, many one-sentence bullets
"we" per 1k | matches advisor | "We analyzed", "we devised", "we computed" but sparse in results
"our" per 1k | matches advisor | "our gathered data", "our taxonomy", "our approach" (moderate)
Past vs present tense | matches advisor | present in "depicts", "shows"; past for procedure
Related work tense | matches advisor | present perfect "Prior research has more extensively analyzed"
Own earlier work | matches advisor | cited in third person "(Claypool et al., 2015)"
Hedges per 1k | matches advisor | "likely", "perhaps", "appear", "suggesting" frequent
"since" per 1k | matches advisor | "Since the default API key", "since the impact of neutral changes" (about 5 uses)
"while" per 1k | matches advisor | "While traditional software patches", "While most gameplay" (about 6)
Oxford comma | matches advisor | "win rate, pick rate and ban rate" (no Oxford); one exception in Fig 16 text
Spaced units | matches neither | few units; "10 requests every 10 seconds"
Headline N | matches neither | digits "11,000 players", "465,000 games" not spelled out
Person noun | matches neither | mixes "players" and "users"; "players" dominant
Descriptives | matches advisor | medians in prose "a median of 34 changes", no SD
Effect sizes | matches advisor | none at all
Caption style | matches advisor | "Champions released each season." fragments with final period; tables without
Definition before use | matches advisor | separate sentence "We use the term ... to mean ..." [P9]
Conclusion future work | matches advisor | "Future work could include ... Other possible future work includes ..."
Roadmap | matches advisor | one sentence with section refs [P34]
Method sentence about design | matches advisor | "we implemented a Web site that provides for interactive exploration"
Numbers per 100 words | matches neither | high number density in analysis (rough)
## E. If a writer with the student's habits imitated this paper
1. Would write "Thirty-one participants"-style spelled-out headline Ns; this paper uses digits ("over 11,000 players").
2. Would add Oxford commas; this paper writes "win rate, pick rate and ban rate".
3. Would report SD and dz; this paper uses only medians, counts, a correlation, and regression equations.
4. Would use past tense for prior work; this paper uses present perfect and no named authors.
5. Would fold definitions into the figure paragraph; this paper defines terms in separate sentences first.
6. Would use "players" exclusively; this paper also says "users" for the Web site.
7. Would write more first-person "we found"; this paper says "From the graph, ..." or "the data shows".
8. Would add a limitations section; this paper has none and states limits inline.
## F. Register and word choice
- Academic vocabulary: "disparate popularity" ("disparate popularity of champions"); "comprehensively changed" ("comprehensively changed her abilities"); "synergistic" ("effective and synergistic with one another"); "negligible impact" ("overall negligible impact"); "unambiguously negative" ("nerfs were unambiguously negative"); "fundamentally worked" ("changed how they fundamentally worked"); "substantial history" ("a substantial history of changes"); "detrimental" ("less detrimental"); "inadvertent mistakes" ("inadvertent mistakes in the game"); "corresponding drop" ("a corresponding drop in win rate"); "volatile" ("less volatile"); "illustrates" ("Patch file 141 illustrates this"); "in conjunction with" ("in conjunction with the subsequent win rate"); "perceived strength" ("perceived strength of opposing champions"); "tightly clustered" ("tightly clustered around 50%").
- Nominal style: "interactive exploration of our gathered data"; "automatic classification"; "categorization of patch change type"; "identification for categorization"; "quantification of buffs - nerfs"; "interpretation of patch text"; "inspection of patch effects"; "development of a methodology".
- Plain spots: "Nor is retrieving the full population of games feasible" [P5]; "They will fear the wild." [P62]; "Win rates are near 50% for all champions" [P41].
- Verbs: (a) study/authors: analyzed, gathered, harvested, computed, classified, devised, implemented, categorized, extracted, applied; (b) data: shows, depicts, suggests, appear, yielded, range, lie, fit, increase, decrease. Typical: "We analyzed the effect of patches on gameplay" [P1]; "we devised a taxonomy for classifying" [P11]; "Figure 9 depicts a horizontal bar chart" [P48]; "the data does appear to lie upon the line" [P38].
- One-sentence fingerprint:
  1. "Traditionally, most software patches have primarily fixed bugs or improved performance in previously released software." [P1]
  2. "Instead, a novel method to gather a representative sample from the population of all ranked games is needed." [P5]
  3. "Figure 15 depicts the result." [P55]
  4. "Perhaps correspondingly, Assassins have the lowest pick rate." [P41]
  5. "The most likely explanation is that changes to other champions caused the increase in win rate." [P60]
