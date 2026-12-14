# Anatomy: On the Impact of Software Patching on Gameplay for the League of Legends Computer Game (C-Jour-2017_lol-crawler-journal)
Note: the extracted text is incomplete and partly scrambled (no Section 2 background text, intro and conclusion paragraphs appear at the end, P2 and P37-P53 are fragments). Section numbers are inferred from cross-references ("Section 2.1", "Section 3.1", "Section 5.2"). Counts below are rough.
## 1. Study type and thinking process
- Study type: measurement study + system/implementation (crawler, taxonomy, public Web site) + journal extension (full-length journal treatment of a game-data and patch-data analysis).
- Research questions / goals (inferred, no numbered RQs): what is the impact of patches on gameplay in LoL; how do patch changes (typed by a new taxonomy) relate to champion win, pick and ban rates; can an interactive site make this explorable. The abstract lists four numbered "methods" instead of RQs: "1) harvested all available patch data", "2) gathered game statistics", "3) analyzed game data and patch data separately and in combination", "4) developed a publicly accessible Web site" [P1].
- Motivation chain:
  - Context: traditional patches fix bugs; "modern computer games use patches not only to fix software but to change gameplay" [P1, P77].
  - Problem: game balance matters to players and designers, yet patch effects over time are not visible.
  - Gap: "there has been no analysis and there are no 3rd party Web sites" joining patch text with performance [P78]; existing sites (Champion.gg, LoLKing, Figures 1-2) show only recent patches.
  - This paper: analysis of 160+ patch files, 7700+ changes, 465,000 games, 11,000 players [P1].
  - Approach: seed-player sampling via the Riot API; scraped wiki patch text; keyword plus manual classification; combined analysis; Web site [P6, P26-27].
  - Key findings: patches about twice a day; gameplay changes 5-10x bug fixes; win rates cluster near 50%; champions further from 50% are patched more [P1, P81-82].
  - Implications: useful "for LoL players and game designers that want to better understand how current and future patches affect champions" [P82].
- Design decisions with justification:
  - Seed-player sampling | API cannot return random games or full population | "Nor is retrieving the full population of games feasible, even with our production key" [P5].
  - Taxonomy of three levels (type, gameplay subtype, buff/nerf/neutral) | patch text unstructured | "we devised a taxonomy for classifying the individual patch changes" [P11].
  - Automatic then manual classification | QoL/utility automation raised false positives | "this greatly increased false positives" [P27].
  - Manual pass chosen over leaving false positives | easier to spot unclassified than misclassified | "easier for a manual categorization step to notice when the automated system was unable to classify a change" [P27].
  - Wiki as patch source | community-edited, per champion | "a community edited resource with information on each champion" [P26].
  - Public Web site | exploration of data and text together | "allow for exploration of the game data" [P29].
  - Number patch files consecutively | official season/patch numbering changed | "To be consistent, our work refers to seasons as Alpha, Beta and Seasons 1 – 6" [Table 1 text].
  - Buffs minus nerfs as a net score | a patch file mixes both | "we compute the number of buffs minus the number of nerfs in each patch file" [P55].
  - Case study of one champion | show interpretation beyond categories | "provides insights not strictly available through categorization of patch change type alone" [P63].
- User study: not applicable (no participants; players are data sources). Data: North American server, ranked games Season 4 to Season 6 v6.1, 25 seed players (one per division per tier), production API key (3000 requests per 10 s). No exclusions beyond duplicate ids removed.
- Analysis actually performed: descriptive rates (win, pick, ban) per champion per patch file; CDFs; Q-Q plot with correlation coefficient 0.991; summary tables by role; scatter plots with least-squares linear and quadratic regressions; medians per patch file for patch types; classifier precision/recall; per-champion outlier narrative (A, B, C); five-part case study. No inferential tests, no p-values.
- Order of results: game data (rate CDFs, Q-Q, role table, pick/ban vs win) -> patch data (history, champions released, changes over time, CDFs by taxonomy level, Table 4) -> combination (quadratic fit, buffs-nerfs regression, outliers) -> case study of Nidalee (A-E).
- Claim scoping: heavy hedges ("appear", "suggesting", "likely", "most likely", "perhaps"); explicit non-generalization to other games in future work; "the effects of patches are not straightforward and require interpretation of patch text" [P1]. Causal language is avoided or marked as explanation guesses [P60].
## 2. Section-by-section move map
### Abstract - purpose: compress context, gap, method list, headline numbers, caveat
[P1] contrast-opening: "Traditionally... However, modern games..." | template: Traditionally, most {X} have primarily {did Y}. However, modern {Z} use {X} not only to {Y} but to {W}.
[P1] gap: little or no published results | template: Despite the importance of {A} to both {B} and {C}, there is little or no {published work} that {does D}.
[P1] contribution: "We analyzed..." | template: We analyzed the effect of {X} on {Y} for {game}.
[P1] numbered method list with semicolons | template: Our methods: 1) {verb} {obj}; 2) {verb} {obj}; 3) ...; and 4) ...
[P1] findings: two data sentences | template: Analysis of the data shows that {actor} {does X} {rate}, about {N}x more often than {Y}.
[P1] caveat close | template: While most {X} can be {quantified}, the effects of {X} are not straightforward and require {Y}.
### 1 Introduction - purpose: define patching shift, gap, give contributions (text seen only in P77-P79)
[P77] context contrast | template: While traditional {X} typically only {Y}, modern {Z} often use {X} to {W}.
[P77] game identification with parenthetical citation | template: {Game} ({abbr}, {Company}, {year}), one of the most popular games on the Internet, uses ...
[P78] importance + gap | template: Despite the importance of {A} to {B} ({cite}), there has been little analysis of {C}.
[P78] existing sites inadequate | template: Existing 3rd party Web sites allow players to {X}, but do not allow for {Y}.
[P78] prior research | template: Prior research has more extensively analyzed {X}, but primarily for {Y}.
[P78] novelty claim | template: To the best of our knowledge, there has been no analysis and there are no {sites} that {do X}.
[P79] contribution summary in prose | template: To analyze {X}, our project gathered and analyzed over {N} of {data}.
[P79] contribution list continued | template: In addition, we designed and developed a publicly available Web site that allows for {Y}.
### 2 Background (text absent; refs to Section 2.1 champion roles, 2.2 LolKing)
No paragraphs available; cross-refs only ("see Section 2.1", "see Section 2.2").
### 3.1 Gathering Game Data - purpose: API, limits, sampling method
[P3] data availability + future work aside | template: The API provides complete data on {X} from {Y} onwards.
[P4] constraints and approval | template: Since the default API key only allows {limit}, {company} approved our request for {key}.
[P5] problem statement | template: The API provides no built-in functionality for {X}. Nor is {Y} feasible. Instead, a novel method ... is needed.
[P6] procedure | template: Our approach to sampling proceeds with "{seed}" players - {N} players, {rule} - randomly selected from {source}.
[P7] closing step | template: Once the list of games was compiled, {the full details} were pulled from {API}, and {stats} computed.
### 3.2 Gathering Patch Data - purpose: terms, taxonomy, classification
[P9] definitions | template: We use the term "{X}" to mean {definition}.
[P10] contrast with game data | template: Unlike {A}, {B} are not provided in any structured form.
[P11] taxonomy introduced | template: After manually examining {data}, we devised a taxonomy for {task}, depicted in Figure {N}.
[P12-P23] bulleted taxonomy: "- Term - definition (e.g., ...)" at three levels.
[P24] frequency ranking | template: From visual inspection, {A} are the most frequent, followed by {B} and then {C}.
[P25] keyword cues for classification.
[P26] classifier terms defined, then data source and scripts | template: {Error type} occur when {condition}.
[P27] procedure | template: Categorization proceeded next using {X}. {Y} was not done as {reason}.
### 4 LoL Crawler Web Site - purpose: describe the system
[P29] purpose | template: In order to allow for {X}, we implemented a Web site that provides for {Y}.
[P30] URL and implementation stack.
[P31] screenshot walk-through | template: A screenshot of the {page} is displayed below in Figure {N}.
[P32] page tour with axes | template: The x-axis is {A} and the y-axis is {B}.
[P33] interaction description: hovering, clicking.
### 5 Analysis (intro) - purpose: roadmap
[P34] one-sentence roadmap with section refs | template: This section first analyzes {A} (Section {x}) and {B} (Section {y}), and then explores relationships between the two (Section {z}).
### 5.1 Game Data - purpose: distributions of win, pick, ban rates
[P35] sample size | template: We applied our {method} (see Section {x}) using {server}, resulting in {N} ...
[P36] metric definitions | template: we computed the most fundamental statistics ... specifically, the {A}, {B} and {C}.
[Fig 6 caption text] figure walk-through: axes, then "From the graph, ...".
[P37] interpretation of 50% centering and S shape.
[P38] Q-Q reading, correlation 0.991, outlier reason (attributed to Riot).
[P39-P40] pick and ban skew with top-5 lists.
[P41] role table reading.
[P42-P44] reasoning about winning vs picking, then Figure 8 text (caption block).
### 5.2 Patch Data - purpose: describe patch corpus
[P45-P46] totals and classifier accuracy (precision 94.3%, recall 65.7%).
[P47-P48] LoL history, champions per season (Figure 9), 128 champions.
[Fig 10-13 text] each: "Figure N depicts ... The x-axis is ... The y-axis is ... median of ..."
[P50] medians for level 1 types, with contrast.
### 5.3 Combining Game and Patch Data - purpose: relate patches to rates
[P54] restates earlier point, game-theory framing (dominant strategy), quadratic fit.
[P55] expectation, derived measure, axis meaning of positive/negative values.
[P56] regression equation and caution.
[P57-P60] outliers A, B, C with explanations.
### 5.4 Case Study - Nidalee - purpose: illustrate interpretive analysis
[P62] epigraph quote.
[P63] purpose statement. [P64] champion background.
[P65-P76] lettered cases A-E: isolating numeric nerfs; neutral changes; buffs; visual/bug; rework; ban rates.
### 6 Conclusions and future work - purpose: summarize and extend (text P80-P83)
[P79-P82] summary of data, patch, combination findings; usefulness claim.
[P83] future work: other modes, other data, other games.
## 3. Signature phrasing (verbatim)
**section openers**
- "Traditionally, most software patches have primarily fixed bugs or improved performance in previously released software." [P1]
- "While traditional software patches typically only fixed bugs or tweaked performance, modern computer games often use software patches" [P77]
- "Broadly, there are three main types of patch changes:" [P12]
- "To illustrate the interactive analysis enabled by our Web site, this section presents an in-depth case study of one champion" [P63]
**paragraph openers**
- "Instead, a novel method to gather a representative sample from the population of all ranked games is needed." [P5]
- "Unlike LoL game data obtained through the Riot Games API, patch changes are not provided in any structured form." [P10]
- "Our approach to sampling proceeds with “seed” players" [P6]
- "There are several outliers in Figure 15 that are interesting to note." [P57]
- "Once the list of games was compiled, the full match details were pulled from the Riot Games API" [P7]
**transitions**
- "In addition, interpretation of patch changes" [P63]
- "However, the new abilities turned out to be effective and synergistic with one another" [P59]
- "Thus, there are game situations where this is a buff to the champion" [P68]
- "Note, however, there are many points in each quadrant" [P56]
- "Contrast that with gameplay changes where the distribution is significantly shifted to the right" [P50]
**introducing figures/tables**
- "A screenshot of the home page is displayed below in Figure 4." [P31]
- "Figure 9 depicts a horizontal bar chart of the number of champions released each season." [P48]
- "Figure 14 depicts a scatter plot of the win rate against the number of patch changes for that champion." [P54]
- "Figure 15 depicts the result." [P55]
- "Table 3 provides the summary statistics for the rates from Figure 6 broken down into the designated champion roles." [P41]
- "Table 4 provides the patch data summary statistics." [caption block]
- "The x-axis is the patch file and the y-axis is the rate (percent)." [P32]
**reporting results and numbers**
- "Bug fixes, the most common patch type in traditional software, are in the obvious minority with a median of only 2 fixes per patch." [P50]
- "The ban rate distribution in Figure 6 has the most skew, where 70% of the champions have a ban rate of under 1%" [P40]
- "In total, the process yielded statistics on nearly 7.5 million champions." [P35]
- "Win rates are near 50% for all champions, with Fighters slightly higher and Assassins slightly lower." [P41]
- "Perhaps correspondingly, Assassins have the lowest pick rate." [P41]
- "Her win rate increased by 4.9% with no real explanation" [P60]
**statistical reporting**
- "the correlation coefficient is 0.991" [P38]
- "The precision and recall were 94.3% and 65.7% respectively." [P46]
- "with an equation of y = 10x + 0.3" [P56]
- "a least squares linear regressions has a slope of 0.000005" [Fig 10 text]
- "A best-fit quadratic regression for the data shows that as the win rate moves farther from 50%" [P54]
**describing the game/system**
- "we implemented a Web site that provides for interactive exploration of our gathered data" [P29]
- "Lol Crawler is implemented in PHP, nodeJS15 and C#." [P30]
- "Hovering over a data point in the graph pops up an information tooltip" [P33]
**procedure/participants/hardware (data collection)**
- "Since the default API key only allows a maximum of 10 requests every 10 seconds" [P4]
- "Riot Games approved our request for a special production key" [P4]
- "We applied our game sampling method (see Section 3.1) using the North American server" [P35]
**citing prior work**
- "Despite the importance of game balance to player satisfaction (Claypool et al., 2015), there has been little analysis" [P78]
- "Prior research has more extensively analyzed the impact of software patches" [P78]
**hedging/limiting**
- "The most likely explanation is that changes to other champions caused the increase in win rate." [P60]
- "possibly due to a dislike of the rework by those that played her regularly" [P74]
- "In this case, it appears patch file 144 was decidedly a nerf as win rate immediately plummeted." [P68]
- "suggesting the quantification of buffs - nerfs does not always have a straightforward impact on win rate" [P56]
**limitations**
- "Quality of life changes do not use consistent language to help with identification for categorization." [P25]
- "Automatic classification of quality of life and utility gameplay changes was not done as this greatly increased false positives." [P27]
**future work**
- "Future work could include study of other LoL game modes" [P83]
- "Other possible future work includes analyzing patch data in relation to game data for other games" [P83]
- "Some of our future work may include gathering and analyzing additional information" [P3]
**conclusion closers**
- "Use of the Web site, as well as the analysis in the paper, should be useful for LoL players and game designers" [P82]
**abstract sentences**
- "Patches tend to keep player-chosen champions close to a win rate of 50%." [P1]
- "Analysis of the data shows that Riot Games applies patch changes to LoL gameplay twice each day on average" [P1]
- "While most gameplay patch changes can be categorized and quantified, the effects of patches are not straightforward" [P1]
## 4. Figures and tables
Figure 1 | Intro/Background | screenshot, Champion.gg | n/a | "Champion.gg - a third-party Website that provides statistics on champions, as well as other game data." sentence-ish, final period | not in extracted text | unknown.
Figure 2 | Background | screenshot, LoLKing | n/a | "LoLKing - a third-party Website that provides path notes..." | not in text.
Table 1 | 3.2 or 2 | table of season versus patch file numbers | caption "Summary of League of Legends Patch File History", Title Case, no period | text: "Table 1 summarizes the LoL patch file history, aligning the season with the patch file numbers." | after reference.
Figure 3 | 3.2 | tree diagram (taxonomy) | "Patch Taxonomy. Leaves are final classification for each patch change." fragment plus sentence | "depicted in Figure 3" | after first reference.
Figure 4 | 4 | screenshot | "Home page from the LoL Crawler Web site." fragment, final period | "A screenshot of the home page is displayed below in Figure 4." | follows.
Figure 5 | 4 | screenshot | "Champion data page from the LoL Crawler Web site." | "depicted in Figure 5" | follows.
Figure 6 | 5.1 | CDF lines for win/pick/ban rates | "Win rates, pick rates and ban rates for all champions calculated for each patch file." sentence-like, final period | "Figure 6 depicts a graph with the cumulative distribution functions for each rate" | after.
Figure 7 | 5.1 | Q-Q scatter, dashed fit | "Visual normality test (Q-Q plot) for win rate distribution. Graph is square scatter plot..." two sentences | "Figure 7 depicts a quantile-quantile (Q-Q) plot comparing the win rate distribution to a normal distribution." | after.
Table 2 | 5.1 | summary stats table | "Summary Statistics of Rates" Title Case, no period | "Table 2 provides the rate summary statistics." | after.
Table 3 | 5.1 | summary stats by role | "Summary Statistics of Rates for Champion Roles" | "Table 3 provides the summary statistics" | after.
Figure 8 | 5.1 | two scatter plots with regression | "Pick rate versus win rate and ban rate versus win rate. Graphs are shown as square scatter plots..." | "Figure 8 depicts scatter plots of the pick rate (top graph) and the ban rate (bottom graph) versus the win rate." | after.
Figure 9 | 5.2 | horizontal bar chart | "Champions released each season." fragment, period | "Figure 9 depicts a horizontal bar chart of the number of champions released each season." | after.
Figure 10 | 5.2 | scatter/time series | "Total patch changes versus patch file." | "Figure 10 depicts the total number of changes extracted from the patch files." | after.
Figures 11-13 | 5.2 | CDFs by taxonomy level | "Cumulative distribution of taxonomy level 1 patch changes." (level 2, 3) | "Figure 12 depicts a CDF of the second level gameplay" | after.
Table 4 | 5.2 | summary stats | "Summary Statistics of Patch Data" | "Table 4 provides the patch data summary statistics." | after.
Figure 14 | 5.3 | scatter with quadratic fit | "Number of patch changes versus win rate. Number of patch changes is the count ... " definition in caption | "Figure 14 depicts a scatter plot of the win rate against the number of patch changes" | after.
Figure 15 | 5.3 | scatter with linear fit, outliers A-C | "Buffs minus nerfs versus win rate. The count of buffs and nerfs are extracted..." | "Figure 15 depicts the result." | after.
Figure 16 | 5.4 | line graph, three rates vs patch file | "Rates for Nidalee versus patch file." | "Figure 16 shows the win rates, pick rates, and ban rates for Nidalee versus patch file" | after.
Caption pattern: "{Y} versus {X}." fragment with final period is dominant for plots; Title Case no period for tables; text paragraphs for figures are placed in the caption block with x-axis, y-axis, then "From the graph".
## 5. Numbers, units and statistics conventions
- Percent attached with no space: "50%", "94.3% and 65.7%"; ranges with en dash: "45-55%". Large counts as digits with comma: "11,000 players", "465,000 games", "7710 total patch changes" (no comma in 7710, 7700). "10x" for multiples. "nearly 7.5 million".
- Time units spaced: "10 requests every 10 seconds"; "180,000 requests every 10 minutes".
- Medians dominate over means: "a median of 34 changes per patch file".
- Ordinary words vs digits: "three main types", "top 5 pick rates", "6 champions that were banned", "10 unique champions".
- Regression: "y = 10x + 0.3"; correlation: "the correlation coefficient is 0.991". No CIs, SDs, p-values, effect sizes.
- Significance wording is non-statistical: "significantly shifted to the right", "significantly skewed" (used loosely).
- Version tags in parentheses: "patch file 154 (v5.15)".
- Classifier: "a true positive rate of 63.2%, a false negative rate of 33.0%, and a false positive rate of 3.8%" (Oxford comma here).
## 6. Notable absences
- No participants, consent, ethics, questionnaires, inferential tests, p-values, CIs, or effect sizes.
- No numbered RQs or hypotheses, no contribution bullet list (contributions are a numbered run-in list in the abstract).
- No limitations section; limits appear inline ("lacks consistent language").
- No "we" in results interpretation of figures; figures are read with passive/impersonal "From the graph, ...".
- No roadmap paragraph in the introduction (roadmap appears at the start of Section 5).
- No threats to validity discussion; no Discussion section separate from Analysis and Case Study.
- No exclamations, no first-person opinions, little informal humor except epigraph "They will fear the wild." [P62].
- No equations beyond the regression line; no math notation for the taxonomy.
## 7. The 12 most specific rules
1. Open the abstract with a "Traditionally ... However, modern ..." contrast sentence, then "We analyzed ..." plus a numbered semicolon list of methods ("1) ...; 2) ...").
2. Define terms in a standalone sentence before use: "We use the term “{X}” to mean {Y}."
3. Introduce every figure with "Figure N depicts {chart type} of {Y} {versus} {X}." then "The x-axis is ... and the y-axis is ...".
4. After axes, interpret with "From the graph, ..." and a hedged reading ("suggesting", "appear").
5. Report central tendency as medians: "with a median of N {things} per {unit}."
6. Write percentages without a space and ranges with a dash ("45-55%"); write counts as comma digits.
7. Caption plots as a noun-phrase fragment "{Y} versus {X}." with a final period; tables in Title Case without period.
8. Give a one-sentence roadmap at the start of the analysis section with parenthetical section refs.
9. Cross-reference sections with "(see Section 3.1)" parentheses mid-sentence.
10. Explain outliers with narrative paragraphs labeled by letter and hedged causes ("The most likely explanation is that ...").
11. Describe system pages by walking through UI elements and interactions ("Hovering over ... pops up ...", "Clicking on ... scrolls").
12. End with a summary of each analysis stage ("Analyzing X ... shows ...") then future work as "Future work could include ..." followed by "Other possible future work includes ...".
