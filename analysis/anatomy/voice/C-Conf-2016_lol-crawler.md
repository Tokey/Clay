# Voice: Nerfs, Buffs and Bugs - Analysis of the Impact of Patching on League of Legends (C-Conf-2016_lol-crawler)
claypool_lab | 2016 | Proceedings of the 2nd International Workshop on Collaboration and Gaming (CoGames)
## A. Section by section
### Abstract
- Moves in order:
  - contrast: old patches fix bugs, modern patches change gameplay.
  - gap: no published results or sites, "to the best of our knowledge".
  - action: "We analyzed" the effects in LoL.
  - methods: a), b), c) list with numbers.
  - system: public Web site.
  - findings: patch rate, win rate near 50%, interpretation needed.
- Sentence shapes: "While traditional software patches...", "Despite the importance of...", "We analyzed the effects...", "Our methods: a) harvested...", "Analysis of the data shows...". Mostly active, "we" and "analysis" as actors; first sentences long (30-40 words); numbers in the methods sentence.
- Templates:
  - While {old}, {new}.
  - Despite {importance}, to the best of our knowledge, there are no {X}.
  - Our methods: a) {X}; b) {Y}; and c) {Z}.
  - Analysis of the data shows {finding}.
- Quotes: "We analyzed the effects of patches on gameplay in League of Legends (LoL)" [P1]; "Patches tend to keep all player-chosen champions close to a win rate of 50%." [P1]
### Introduction
- Moves in order: historical background; popular example with scale; scope and importance; existing resources; gap; approach; three findings previews; contribution list; roadmap.
- Sentence shapes: "Traditionally, computer games were..."; "A popular example of..."; "Unfortunately, to the best of..."; "Our analysis of game data..."; "In order to analyze the..."; "Our work makes several...". Past then present; "we" and "our" for work; long sentences with dashes and parentheticals; footnote digits glued to words.
- Templates:
  - Traditionally, {X}. However, many modern {Y} use {Z}.
  - Unfortunately, to the best of our knowledge, there are no {X}.
  - In order to {goal}, we first developed {method}.
  - Our analysis of {data} shows {finding}.
  - Our work makes several key contributions: 1) {X}; 2) {Y}; and 3) {Z}.
- Quotes: "Despite this importance, there has been little formal analysis of the effects of patching on gameplay" [P4]; "While other 3rd party Web sites have similar information, we are the first to provide such information in a historic context" [P11]
### Related work
- Moves in order: section guide; game background (rules, roles, regions); patching definition and player impact; three one-sentence related-work paragraphs, each ending in a gap.
- Sentence shapes: "League of Legends (LoL) is a..."; "In ranked matches, before the..."; "In computer games, "patching" is..."; "While there is considerable research..."; "There has also been research..."; "There is some published...". Present tense throughout; cited work referred to only by "e.g., [8]"; no author names.
- Templates:
  - While there is considerable research on {X}, e.g., [n], such work does not {Y}.
  - There has also been research on {X}, e.g., [n], but not as {Y}.
  - There is some published research on {X}, e.g., [n], but none of it has focused on {Y}.
  - {Term} is a {genre} game where {players do X}.
- Quotes: "There is some published research on data analytics, e.g., [10], an important area for game development" [P23]; "Riot designs champions with specific team roles in mind." [P16]
### Methodology
- Moves in order: numbered four-step overview; API description; data coverage; rate limit and key; sampling problem; seed sampling; match extraction; patch notes unstructured; taxonomy figure; bulleted definitions with examples; frequency observations; error definitions; source; auto plus manual coding.
- Sentence shapes: "Our methodology to analyze..."; "Riot Games provides access..."; "Since the default key used..."; "Our approach to sampling proceeds..."; "After manually examining the patches..."; "Categorization then used pre-determined...". Mixed active ("we created") and passive ("is repeated until"); "(e.g., ...)" in nearly every definition; dashes for asides.
- Templates:
  - {Term} - {term} changes {definition} (e.g., {example}).
  - Since {limit}, {company} approved our request for {resource}.
  - Our approach to {task} proceeds with {step}.
  - {X} was not done as this greatly increased false positives.
  - After manually examining {data}, we created a taxonomy for {task}, depicted in Figure {N}.
- Quotes: "The process is repeated until there are enough unique players selected." [P30]; "Quality of life changes do not have consistent language to help with categorization." [P46]
### System (LoL Crawler Web site)
- Moves in order: purpose and URL; implementation stack; home page layout; data page with figure; interactions (hover, click).
- Sentence shapes: "In order to allow for..."; "The LoL Crawler home page provides..."; "Selecting one of the..."; "Hovering over a data point..."; "Clicking on a data point...". Present tense, "the user" or "users" as actor; gerund subjects; sentence length medium.
- Templates:
  - In order to allow for {X}, we implemented a Web site that provides for {Y}.
  - Selecting {X} takes the user to {Y}, depicted in Figure {N}.
  - Hovering over {X} provides {Y}.
- Quotes: "Our publicly accessible Web site:" [P50]; "so should be familiar to many users" [P52]
### Results (Analysis)
- Moves in order: section roadmap; apply sampling; metrics defined with example; Q-Q plot; caveat and cause; pick and ban skew; role table; patch counts with classifier accuracy; timeline; CDF medians with causes; combined scatter; outlier case studies A, B, C.
- Sentence shapes: "We applied our sampling..."; "To test for normality, Figure..."; "In the case of Figure..."; "The ban rate distribution in..."; "The point marked A in..."; "Her win rate increased by...". Present tense for figure reading, past for what was done and for patch events; "we" sparse; numbers mid-sentence.
- Templates:
  - {Type} changes are {the rarest/most common}, perhaps because {reason}, and have a median of {N} per patch.
  - Figure {N} depicts a {chart} of {Y} against {X}.
  - The point marked {A} in Figure {N} represents {case}, where {event}.
  - The most likely explanation is that {cause}.
  - In total, as of {date}, {game} had {N} patches with {M} notes.
- Quotes: "However, the tails of the distribution do not fit a normal distribution as well as the rest" [P59]; "Her win rate increased by 4.9% with no real explanation" [P75]
### Discussion
- absent; interpretation is inline with each result.
### Limitations
- absent.
### Conclusion and future work
- Moves in order: context restatement; gap restatement; work done; game-data findings; patch-data findings with numbers; combined findings and audience; future work.
- Sentence shapes: "While traditional software patches..."; "Despite the importance of..."; "To analyze the impact..."; "Analyzing game data for 128..."; "Future work could include..."; "Other future work could...". Past for what the project did, present for findings; "our project" and "we".
- Templates:
  - Despite the importance of {X}, there has been little analysis of {Y}.
  - Analyzing {data} for {N} {units} shows {finding}.
  - {Use} should be useful for {audience} that want to better understand {X}.
  - Future work could include {X}. Other future work could analyze {Y}.
- Quotes: "Pick rates and ban rates are significantly skewed" [P79]; "Other future work could analyze patch data in relation to game data for other games" [P82]
## B. Results reporting
- Bring in a figure: "Figure N depicts a {chart} of {X}" or "To test for X, Figure N depicts ..."; then axes in one sentence; then rule for reading; then the finding. Examples: "Figure 7 depicts a scatter plot of the win rate against the number of changes for that champion." [P71]; "The x-axis is the normal distribution quantile (z-score) and the y-axis is the win rate." [P58]
- Statistics formats: "the probability plot correlation coefficient is 0.991" [P59]; "a true positive rate of 63.2%, a false negative rate of 33.0%, and a false positive rate of 3.8%" [P65]; "The precision and recall were 94.3% and 65.7%, respectively." [P65]; "a median of 2 changes per patch" [P69]; "5-10x more numerous" [P80]; "a decrease in win rate of 29.5%" [P73]; "70% of the champions have a ban rate under 1%" [P62].
- Tense, person, hedging: present for reading plots, past for the procedure and patch events; "we" almost absent in results; hedges "perhaps", "most likely", "likely" follow the number to supply cause; before a number comes the object ("The pick rates range from..."), after it comes an explanation.
- Number load: values mostly in prose and captions; typical results sentence carries 1-3 numbers. Most dense: "The automatic part of our system classified 67% of all changes with a true positive rate of 63.2%, a false negative rate of 33.0%, and a false positive rate of 3.8%." [P65]
## C. Characteristic words
1. "to the best of our knowledge" - "to the best of our knowledge, there are no 3rd party sites" [P6]
2. "however" - "However, the tails of the distribution do not fit" [P59]
3. "perhaps" - "Perhaps correspondingly, Assassins have the lowest pick rate." [P63]
4. "most likely" - "The most likely explanation is that changes to other champions" [P75]
5. "likely" - "that likely did not have a large effect on win rate" [P74]
6. "In order to" - "In order to allow for interactive exploration" [P50]
7. "hence" - "hence likely have similar rankings" [P30]
8. "Instead" - "Instead, patch notes are released as human-readable text." [P32]
9. "specifically" - "specifically, the win rate, pick rate and ban rate" [P57]
10. "fairly" - "a fairly steady rate of changes" [P9]
11. "indeed" - "changes are indeed designed to adjust win rates" [P10]
12. "depicts" - "Figure 4 depicts a quantile-quantile (Q-Q) plot" [P58]
13. "e.g." - "(e.g., healer, fighter)" [P3]
14. "as well as" - "champions picked and banned as well as the champions that won" [P27]
15. "novel" - "devising a novel taxonomy" [P7]
16. "mostly" - "mostly normally distributed around 50%" [P8]
17. "effectively" - "which effectively changes the gameplay for current players" [P2]
18. "typically" - "patches that typically only fixed bugs" [P76]
19. "despite" - "despite the buffs" [P73]
20. "players / users / game designers" - "useful for LoL players and game designers" [P81]
## D. Against the reference profiles
- Related work tense | matches advisor | present: "There is some published research"; "such patches do not typically enhance"
- Own earlier work | no evidence (none cited)
- Roadmap | matches both | one sentence, semicolon-joined [P12]
- Person noun | matches advisor | "users" [P54], also "players" for game roles, rough 10 uses of each
- Descriptives | matches neither | medians in prose ("a median of 6 changes per patch"), no M/SD
- Effect sizes | matches advisor | none present
- Caption style | matches student partly | fragments with final period ("Champion data page from the LoL Crawler Web site.")
- Definition before use | matches student | axes defined inside the figure paragraph [P58]
- Conclusion future work | matches advisor | "Future work could include ... Other future work could analyze ..." [P82]
- Method sentence about design | matches advisor | "we implemented a Web site that provides for manual analysis" [P50]
- Headline N | matches advisor | "over 11,000 players in over 465,000 games", digits, no word numbers
- Related work | matches advisor | present tense, no named authors
- "since" per 1k | matches advisor | "Since the default key..." [P28], "since it keeps the game fresh" [P4], about 2 uses
- "ms" | no evidence
- Oxford comma | matches student | "Win rate, pick rate and ban rate" lacks it, but "Bronze, Silver, Gold, Platinum and Diamond" lacks it too; matches advisor (no Oxford comma)
- Hedges | matches advisor | roughly 20 hedge words in a 5,000-word paper
## E. If a writer with the student's habits imitated this paper
1. They would state N in words ("Thirty-one participants"); this paper uses digits ("over 11,000 players in over 465,000 games").
2. They would report M and SD; this paper reports medians and percentages in prose.
3. They would add effect sizes and a multiple-comparison correction; this paper has no inferential tests.
4. They would write related work in past tense ("found", "showed"); this paper uses present, no authors named.
5. They would use "our" heavily; this paper uses "Our analysis of ... shows" but mostly sentences with plain subjects ("The API provides").
6. They would give captions with final periods as noun fragments; this paper mixes fragments with two-sentence captions.
7. They would add a separate limitations section; this paper has none and hedges inline ("most likely", "perhaps because").
8. They would use short punchy sentences; this paper uses long sentences with dashes, "e.g." parentheticals and footnote digits.
## F. Register and word choice
- Academic vocabulary:
  - "subsequently" - "Game patches are subsequently pushed out" [P2]
  - "vetted" - "gameplay elements fully vetted" [P2]
  - "lucrative" - "LoL is lucrative business for some players" [P3]
  - "disparate" - "reflecting the disparate popularity of champions" [P79]
  - "lacking" - "Lacking from all 3rd party LoL sites" [P6]
  - "harvest" - "harvest and classify LoL patch notes" [P7]
  - "amongst" - "close collaboration amongst teams of players" [P3]
  - "deconstructed" - "The game data was deconstructed" [P78]
  - "dominate" - "gameplay changes dominate" [P80]
  - "excel at" - "that excel at killing Marksmen" [P75]
  - "synergistic" - "effective and synergistic with one another" [P74]
  - "prohibiting" - "prohibiting either team from choosing them" [P15]
  - "disparate/perceived" - "perceived strength of opposing champions" [P79]
  - "unambiguously" - "the nerfs were unambiguously negative" [P75]
  - "fundamentally" - "altered how they fundamentally worked" [P74]
- Nominal style:
  - "analysis correlating game data with patch changes" [P6]
  - "interactive exploration of the game data" [P1]
  - "comprehensive classification of all LoL patch notes" [P11]
  - "classification of quality of life and utility gameplay changes" [P49]
  - "development of a methodology" [P78]
  - "the disparate popularity of champions" [P79]
  - "game balance has a major impact on game enjoyment" [P4]
  - "Automatic classification" [P49]
- Plain spots:
  - "Hovering over a data point provides more information" [P54]
  - "Clicking on a data point scrolls the patch text" [P54]
  - "which makes sense since in a given game, half the champions win and half lose" [Fig 3 text]
- Verbs: (a) study/authors: analyzed, gathered, harvested, classified, developed, computed, extracted, obtained, created, implemented. (b) data: shows, depicts, range, provides, increased, dominate, fit, skewed, yielded, represents.
  - "we extracted champion data" [P31]
  - "we implemented a Web site" [P50]
  - "The ban rate distribution in Figure 3 has the most skew" [P62]
  - "Analysis of the data shows" [P1]
- One-sentence fingerprint:
  1. "Traditionally, computer games were released with all major content and game features in place and, hopefully, most bugs removed." [P2]
  2. "Unfortunately, to the best of our knowledge, there are no 3rd party sites that have historical game data going back more than a few months" [P6]
  3. "Our analysis of patch data shows a fairly steady rate of changes which would not be expected for a mature, stable game." [P9]
  4. "Numeric changes are the most common, perhaps because they are the easiest to code" [P69]
  5. "Future work could include study of other LoL game modes (e.g., Dominion)" [P82]
