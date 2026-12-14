# Anatomy: Nerfs, Buffs and Bugs - Analysis of the Impact of Patching on League of Legends (C-Conf-2016_lol-crawler)
## 1. Study type and thinking process
- Study type: measurement study + system/implementation (data crawler, taxonomy, public Web site); no user study.
- Research questions / goals (inferred; none stated as numbered RQs): (1) How does patching change gameplay in LoL? (2) How are win/pick/ban rates distributed? (3) What kinds of changes do patches contain (taxonomy)? (4) Do patch changes correlate with champion win rates? Stated goal: "In order to analyze the effects of patching on League of Legends gameplay" [P7].
- Motivation chain:
  - Context: patches used to fix bugs, but modern games use them to change gameplay and balance [P2].
  - Popular example: LoL, 27 million daily players, eSports prize pools over $2 million [P3].
  - Problem: game balance matters to enjoyment, yet "there has been little formal analysis of the effects of patching on gameplay" [P4].
  - Gap: 3rd party sites lack history beyond a few months and do not quantify patch content; no correlation of game and patch data [P6].
  - This paper: sample game data via Riot API, harvest and classify 164 patches, build LoL Crawler site [P7].
  - Findings: win rates near 50% with trimmed tails; pick and ban rates skewed; most changes are gameplay [P8-P10].
  - Implications: useful for players and designers; neutral changes and reworks need text interpretation [P79-P81].
- Design decisions with stated justification:
  - Seed-player snowball sampling | API has no random-game call and the full population is infeasible | "a novel method to gather a representative sample from the population of all ranked games is needed" [P29]
  - Seed = one player per division per tier | cover ranking spread | "25 players, one from each division from each tier" [P30]
  - Co-players of seeds added | likely similar ranking | "hence likely have similar rankings" [P30]
  - Production API key | default rate limit too low | "Riot approved our request for a production key" [P28]
  - Hand-built taxonomy after manual patch reading | patch notes unstructured | "After manually examining the patches, we created a taxonomy" [P33]
  - Auto-classify only bug, visual, numeric | QoL and utility raised false positives | "this greatly increased false positives" [P49]
  - Manual final pass | catch false negatives | "The final manual categorization step classified any remaining unclassified changes" [P49]
  - Patch notes from LoL Wiki | community-edited, per champion | [P48]
  - Web site mimics client champion selector | familiarity | "so should be familiar to many users" [P52]
  - Quadratic best-fit for win rate vs changes | win rate distance from 50% | [P71]
- User study details: not applicable (no participants, no IVs/DVs, no questionnaires). Data unit: 465,000 ranked games, about 11,000 players, North America, Season 4 to v6.1, 164 patches, 7710 notes, 128 champions.
- Analysis actually performed, in order: sampling and descriptive rates (win, pick, ban per champion per patch) -> CDFs of rates (Fig 3) -> Q-Q normality plot (Fig 4, PPCC 0.991) -> summary stats by role (Tables I-II) -> patch counts, classifier precision/recall -> CDFs of taxonomy levels 1 and 2 with medians (Figs 5-6, Table III) -> scatter of changes vs win rate with quadratic fit (Fig 7) -> buffs minus nerfs vs win rate (Fig 8) -> three annotated outlier case studies (Urgot, Gangplank, Kalista).
- How claims are scoped, generalized and hedged: "to the best of our knowledge" for novelty; "probably", "most likely", "perhaps" for causes (e.g., "Riot has most likely intentionally addresses outliers"); no causal claim from correlation; outliers explained with plausible stories, not tests; generalization to other games deferred to future work.

## 2. Section-by-section move map
### Abstract - purpose
[P1] Context-gap-method-result in one paragraph: contrasts traditional patches with gameplay patches, states novelty gap, lists methods a)-c), site, results | template: While {old practice}, {modern practice}. Despite {importance}, to the best of our knowledge, there are no {things}. We analyzed {X} in {game}. Our methods: a) ...; b) ...; and c) ...
### I Introduction - purpose
[P2] Background: patching evolved from bug fixes to balance and content | template: Traditionally, {old}. However, while {old use}, many modern {things} use {new use}.
[P3] Example and scale: LoL popularity, eSports, team play | template: A popular example of just such a {thing} is {game} ({game}, {company}, {year}).
[P4] Scope and importance: patch count, why balance matters, little analysis | template: Despite this importance, there has been little formal analysis of {X}, thus presenting an opportunity to {Y}.
[P5] Existing resources: Riot database, LolKing, OP.GG | template: There are numerous 3rd party Websites that {do X}. For example, {A} and {B}, provide {Z}.
[P6] Gap statement: no historical data, no quantified patch analysis | template: Unfortunately, to the best of our knowledge, there are no {X}, nor are there {Y}.
[P7] Approach: sampling, taxonomy, Web site | template: In order to {goal}, we first developed {method}. Our {process} yielded {numbers}.
[P8] Preview findings: game data | template: Our analysis of {data} shows {finding}, but with {nuance}, probably due to {cause}.
[P9] Preview findings: patch data | template: Our analysis of {data} shows {finding} which would not be expected for {case}.
[P10] Preview findings: correlation | template: Correlating {A} with {B} shows {finding}. However, more detailed analysis also shows {caveat}.
[P11] Contributions: three-item inline numbered list | template: Our work makes several key contributions: 1) {X}; 2) {Y}; and 3) {Z}.
[P12] Roadmap: one sentence, semicolon-joined | template: The rest of this paper is organized as follows: Section II {verb}; Section III {verb}; ...
### II Background and Related Work - purpose
[P13] Section guide with subsection pointers | template: This section provides {X} (Section II-A) and {Y} (Section II-B), and summarizes {Z} (Section II-C).
#### II-A League of Legends
[P14] Game definition: genre, teams, objective, champions | template: {Game} is a {genre} game where {players are matched}.
[P15] Ranked rules: picks and bans, with counts | template: In ranked matches, {rule}, i.e., there are {N} unique {things} each game.
[P16] Team roles | template: The best {X} teams are those whose players {Y}.
[P17] Regions and tiers | template: {Game} only allows players to {rule}. Regions include {list}.
#### II-B Patching
[P18] Definition of patching | template: In computer games, "patching" is the process of {X}.
[P19] Modern practice of unfinished release | template: Many modern day games develop internally until {X}.
[P20] Effects on players | template: While {A} are likely welcomed by nearly all players, {B} are different.
#### II-C Related Work
[P21] Security patches differ | template: While there is considerable research on {X}, e.g., [8], such patches do not typically {Y}.
[P22] Traditional patches, not games | template: There has also been research on {X}, e.g., [9], but not as {Y}.
[P23] Data analytics, not patches | template: There is some published research on {X}, e.g., [10], ..., but none of it has focused on {Y}.
### III Methodology - purpose
[P24-P25] Numbered four-step overview with section pointers | template: Our methodology to analyze {X} is as follows: 1) {step} (see Section III-A). 2) ...
#### III-A Gathering Game Data
[P26] API description | template: {Company} provides access to {X} through their {API}, a method to access {Y}.
[P27] What API includes | template: The API provides complete data on {X} and includes information on {Y}.
[P28] Rate limits and production key | template: Since {limit}, {company} approved our request for {key}.
[P29] Sampling problem | template: The API provides no built-in functionality for {X}. Instead, a novel method ... is needed.
[P30] Seed-player sampling procedure | template: Our approach to sampling proceeds with "seed" players - {N} players, ... - randomly selected from {source}.
[P31] Match detail extraction | template: Once the list of games is compiled, the full match details can be pulled.
#### III-B Gathering Patch Data
[P32] Patch notes unstructured, consistent language | template: Unlike {X}, patch notes are not provided in any structured form.
[P33] Taxonomy introduced with Figure 1 | template: After manually examining the patches, we created a taxonomy ..., depicted in Figure 1.
[P34-P45] Bulleted taxonomy: three top types, three gameplay subtypes, three effects, each with (e.g., ...) | template: {Term} - {term} changes {definition} (e.g., {example}).
[P46] Observed frequencies and keyword cues | template: From visual inspection, {A} are the most frequent, followed by {B} and then {C}.
[P47] Classifier error definitions | template: False negatives occur when {X}. False positives occur when {Y}.
[P48] Data source and storage | template: We obtained all available patch notes from {source}, a community-edited resource ...
[P49] Auto plus manual categorization | template: Categorization then used pre-determined keywords for ... {Z} was not done as this greatly increased false positives.
### IV LoL Crawler Web Site - purpose
[P50-P51] Purpose, URL, implementation languages | template: In order to allow for {X}, we implemented a Web site that provides for {Y}.
[P52] Home page layout | template: The {page} provides {X} at the top of the page and in the middle presents {Y}.
[P53] Data page with Figure 2; axes and controls | template: Selecting {X} takes the user the data page for that {Y}, depicted in Figure 2.
[P54] Bottom half, hover and click interactions | template: Hovering over {X} provides more information ... Clicking on {X} scrolls ...
### V Analysis - purpose
[P55] Section roadmap | template: This section first analyzes {A} (Section V-A) and {B} (Section V-B), then explores relationships between the two.
#### V-A Game Data
[P56] Sample result | template: We applied our sampling process (see Section III-A) using {region}, resulting in {N} games.
[P57] Metrics defined with worked example | template: we computed {X} - specifically, {A}, {B} and {C} - computed separately for each {unit} (e.g., ...).
[P58] Q-Q plot read: axes then rule | template: To test for normality, Figure 4 depicts a Q-Q plot comparing {X} to {Y}. The x-axis is ...
[P59] Q-Q finding plus tail caveat plus cause | template: In the case of Figure 4, the data does look normal and {stat}. However, the tails ...
[P60] Pick rate distribution | template: The pick rate distribution in Figure 3 is more skewed than {X}.
[P61] Figure axis-label artifact | (extraction artifact)
[P62] Ban rate distribution | template: The ban rate distribution in Figure 3 has the most skew, where {N}% of ... have ...
[P63] By-role Table II | template: Table II provides the summary statistics for {X} broken down into {Y}.
#### V-B Patch Data
[P65] Counts and classifier performance | template: In total, as of the time of our analysis in {date}, {game} had {N} patches with {M} notes.
[P66] Timeline context | template: {Game} was in Alpha and Beta testing from {date} until ...
[P67] Content releases | template: While no patches after {X} have added more than ..., ...
[P69] Fig 6 CDF read with medians and speculative reasons | template: {Type} changes are the rarest, perhaps because {reason}, and have a median of {N} per patch.
[P70] Third-level result | template: Analysis of third level ... changes ... shows nerfs and buffs are equally plentiful, with far fewer neutral changes.
#### V-C Combined
[P71] Hypothesis from Section V-A, scatter with quadratic fit | template: As mentioned in Section V-A, {X} may be ... because {Y}. Figure 7 depicts a scatter plot of {A} against {B}.
[P72] Outliers motivate case studies | template: There are several outliers in Figure 8 that are of interest with more in-depth analysis.
[P73-P75] Three case studies keyed to points A, B, C | template: The point marked {A} in Figure 8 represents {champion} for patch {N}, where {event}.
### VI Conclusion - purpose
[P76] Restates context | template: While traditional {X} only fixed {Y}, modern {Z} often use ...
[P77] Restates gap | template: Despite the importance of {X}, there has been little analysis of {Y}.
[P78] Recaps work done | template: To analyze {X}, our project gathered and analyzed {data}.
[P79] Game-data findings | template: Analyzing {data} shows {finding}.
[P80] Patch-data findings with numbers | template: Analyzing patch data for {N} patches ... shows {finding}.
[P81] Combined finding and implication | template: Use of the Web site, as well as the analysis in the paper, should be useful for {audience}.
[P82] Future work (single paragraph) | template: Future work could include {X}. Other future work could analyze {Y}.
(There is no Discussion section and no Limitations section.)

## 3. Signature phrasing (verbatim, <= 25 words)
### section openers
- "A popular example of just such a game is League of Legends (LoL, Riot Games, 2009)." [P3]
- "This section provides background information on LoL (Section II-A) and patching (Section II-B)" [P13]
- "Our methodology to analyze the effects of patching on LoL gameplay is as follows:" [P24]
- "This section first analyzes the game data gathered through the Riot API (Section V-A)" [P55]
- "Unlike LoL game data obtained through the Riot API, patch notes are not provided in any structured form." [P32]
### paragraph openers
- "Traditionally, computer games were released with all major content and game features in place" [P2]
- "Unfortunately, to the best of our knowledge, there are no 3rd party sites that have historical game data" [P6]
- "Our analysis of game data shows the win rates for champions chosen by players to be mostly normally distributed around 50%" [P8]
- "Our analysis of patch data shows a fairly steady rate of changes" [P9]
- "Broadly, there are three main types of patch notes/changes:" [P34]
### transitions
- "However, while traditional patching was used primarily to fix bugs or improve performance" [P2]
- "However, more detailed analysis also shows that simply counting patch changes does not always accurately predict the effects on win rates." [P10]
- "Instead, a novel method to gather a representative sample from the population of all ranked games is needed." [P29]
- "In addition, we developed a publicly accessible Web site" [P1]
- "Fortunately, formatting and language is fairly consistent across patches" [P32]
### introducing figures/tables
- "we created a taxonomy for classifying the individual patch notes, depicted in Figure 1." [P33]
- "Selecting one of the champion images/names takes the user the data page for that champion, depicted in Figure 2." [P53]
- "To test for normality, Figure 4 depicts a quantile-quantile (Q-Q) plot comparing the win rate distribution to a normal distribution." [P58]
- "Table II provides the summary statistics for the rates from Figure 3 broken down into the designated champion roles." [P63]
- "Figure 7 depicts a scatter plot of the win rate against the number of changes for that champion." [P71]
- "The x-axis is the normal distribution quantile (z-score) and the y-axis is the win rate." [P58]
### reporting results and numbers
- "In total, as of the time of our analysis in February 2016, LoL had 164 patches with 7710 patch notes/changes." [P65]
- "The pick rates range from about 5% for half of the distribution to over 20% for top 2% of the distribution." [P60]
- "70% of the champions have a ban rate under 1%, but the top 2% of champions have a ban rate over 40%." [P62]
- "Win rates are near 50% for all champions, with Fighters slightly higher and Assassins slightly lower." [P63]
- "Utility changes are more common with a median of 6 changes per patch." [P69]
- "Numeric changes are the most common, perhaps because they are the easiest to code, and have a median of 26 changes per patch." [P69]
### statistical reporting
- "the probability plot correlation coefficient is 0.991." [P59]
- "The automatic part of our system classified 67% of all changes with a true positive rate of 63.2%, a false negative rate of 33.0%" [P65]
- "The precision and recall were 94.3% and 65.7%, respectively." [P65]
- "A best-fit quadratic regression for the data shows that as the win rate moves farther from 50% the number of changes" [P71]
### describing the game/system
- "League of Legends (LoL) is a multi-player online battle arena (MOBA) game where players are matched into two opposing teams." [P14]
- "It allows users to select a champion and then simultaneously graphs game rates versus patch for that champion" [P51]
- "Lol Crawler is implemented in PHP, nodeJS13 and C#." [P51]
- "Hovering over a data point provides more information about the resulting rates from that patch by showing a tooltip above that point." [P54]
### describing procedure/participants/hardware
- "Our approach to sampling proceeds with \"seed\" players" [P30]
- "The process is repeated until there are enough unique players selected." [P30]
- "We obtained all available patch notes from the League of Legends Wiki" [P48]
- "We applied our sampling process (see Section III-A) using the LoL North American geographic region" [P56]
### citing prior work
- "While there is considerable research on the use of patches to address software security, e.g., [8]" [P21]
- "There is some published research on data analytics, e.g., [10], an important area for game development" [P23]
- "LoL is perhaps the most popular computer game in the world based on hours played per month [1]" [P3]
### hedging/limiting
- "to the best of our knowledge, there are no published results nor available 3rd party Websites" [P1]
- "Riot has most likely intentionally addresses outliers by keeping champions from having significantly higher win rates" [P59]
- "Quality of life changes are the rarest, perhaps because these are the most significant" [P69]
- "The most likely explanation is that changes to other champions caused the increase in win rate." [P75]
- "probably due to patching" [P8]
### limitations
- "Her win rate increased by 4.9% with no real explanation, as the nerfs were unambiguously negative." [P75]
- "From the patch wording, it was unknown whether these changes would be a net positive or negative" [P74]
- (No limitations section; the only limits are in-line caveats such as the one in [P10].)
### future work
- "Future work could include study of other LoL game modes (e.g., Dominion)" [P82]
- "Other future work could analyze patch data in relation to game data for other games" [P82]
### conclusion closers
- "should be useful for LoL players and game designers that want to better understand how current and future patches affect champions and gameplay." [P81]
### abstract sentences
- "While traditional software patches primarily fix bugs, modern online computer games use patches to change gameplay, as well." [P1]
- "Patches tend to keep all player-chosen champions close to a win rate of 50%." [P1]
- "In addition, we developed a publicly accessible Web site that allows for interactive exploration of the game data and patch data." [P1]

## 4. Figures and tables
(Captions come from the extracted caption list; no figure files were opened.)
- Fig 1 | III-B | tree diagram (taxonomy) | patch types, leaves = final classes | "Patch Taxonomy. Leaves are the final classification for each patch note." two short sentences with periods | "depicted in Figure 1" [P33] | placed within section, first referenced at P33.
- Fig 2 | IV | screenshot | champion data page | "Champion data page from the LoL Crawler Web site." sentence fragment, final period | "depicted in Figure 2" [P53] | after reference.
- Fig 3 | V-A | CDF line plot | x percentage, y cumulative distribution, one line per rate | "Win, pick and ban rates for all champions calculated for each patch." fragment, period | "The pick rate distribution in Figure 3 is more skewed" [P60] | extracted with a long descriptive paragraph beside it ("Figure 3 depicts a graph with the cumulative distribution functions...").
- Fig 4 | V-A | Q-Q plot | x z-score, y win rate, diagonal y = x | "Graphical normality test (Q-Q plot) for win rate distribution." fragment, period | "Figure 4 depicts a quantile-quantile (Q-Q) plot" [P58] | after.
- Table I | V-A | summary stats table | rates | caption in caps "SUMMARY STATISTICS FOR RATES." | "Table I provides the summary statistics for the rates." | near Fig 3.
- Table II | V-A | summary stats by role | rates by role | caps "SUMMARY STATISTICS OF RATES FOR CHAMPION ROLES." | "Table II provides the summary statistics for the rates from Figure 3" [P63].
- Fig 5 | V-B | CDF, 3 lines | x changes per patch, y cumulative | "Cumulative distribution of taxonomy level 1 changes." noun phrase, period | "Figure 5 depicts a cumulative distribution function (CDF) of the top level" | text then reads medians (2, 5, 34).
- Fig 6 | V-B | CDF, 3 lines | level 2 | "Cumulative distribution of taxonomy level 2 changes." | "Figure 6 depicts a CDF of the second level gameplay" | medians 2, 6, 26 at [P69].
- Table III | V-B | summary stats of patch data | counts | caps "SUMMARY STATISTICS OF PATCH DATA." | "Table III provides the patch data summary statistics."
- Fig 7 | V-C | scatter with quadratic fit | x number of changes, y win rate | "Number of changes versus win rate. Number of changes is count of patch notes applied to champion, win rate is computed after patch is applied." | "Figure 7 depicts a scatter plot of the win rate against the number of changes" [P71].
- Fig 8 | V-C | scatter with labeled points A, B, C | x buffs minus nerfs, y win rate | "Buffs minus nerfs versus win rate. Count of buffs and nerfs extracted from patch notes, win rate..." | "The point marked A in Figure 8 represents the champion Urgot" [P73].
- Note: figure text paragraphs begin with "Figure N depicts a ..." then "The x-axis is ... and the y-axis is ..." then readings.

## 5. Numbers, units and statistics conventions
- Percent symbol attached: "50%", "63.2%", "over 40%"; ranges with hyphen: "45-55%"; "5-10x more numerous".
- Large numbers: "465,000", "7.5 million", "over 7700", but "7710" and "180,000"; both comma and no-comma forms appear ("over 7000", "11,000").
- Approximation words precede numbers: "about", "over", "nearly", "roughly", "approximately".
- Medians given in prose: "a median of 26 changes per patch" [P69]; no means or SDs in prose (summary stats live in tables).
- Correlation: "probability plot correlation coefficient is 0.991" [P59]; no p-values, no CIs, no effect sizes, no named tests beyond Q-Q plot and quadratic regression.
- Significance wording is informal: "significantly shifted to the right" [Fig 5 text], "significantly skewed" [P79]; no statistical test backs them.
- Units: seconds spelled out ("10 requests every 10 seconds"); "5 players", digits for all counts above one even when small ("3 different champions").
- Patch ids written "patch 134 (v4.15)".
- Classifier metrics reported as percentages with one decimal, precision/recall paired "94.3% and 65.7%, respectively".
- Dates in text: "February 2016", "July 2010".
- Currency "$2 million [3], [4] USD".

## 6. Notable absences
- No user study, no participants, no hypotheses, no p-values, no confidence intervals, no effect sizes.
- No numbered research questions; contributions are an inline numbered list.
- No separate Discussion, Limitations or threats-to-validity section.
- No related work on patching of games (stated absence); related work is three one-sentence paragraphs.
- No code listings, no pseudocode, no architecture diagram of the crawler.
- No first-person "I"; no "players" survey data.
- No figure-by-figure statistical tables with test results; no Bonferroni or multiple-comparison handling.
- No acknowledgments or ethics statement in the extracted text.
- No baseline or validation of the sampling against the true population.

## 7. The 12 most specific rules for imitation
1. Open the paper with a "While {old practice}, {new practice}" contrast sentence in both abstract and introduction.
2. State novelty as "to the best of our knowledge, there are no ..." in the abstract, introduction and conclusion.
3. Use "Our analysis of {data} shows ..." as the first words of each preview-findings paragraph.
4. Give contributions as one inline numbered list "1) ...; 2) ...; and 3) ..." after "Our work makes several key contributions:".
5. Close the introduction with a single-sentence semicolon-joined roadmap using "Section II describes...; Section III details...".
6. Make each section open with a short guide paragraph pointing to subsections "(see Section III-A)".
7. Introduce each figure with "Figure N depicts a {chart type} of {Y} against {X}." then "The x-axis is ... and the y-axis is ...", then read values.
8. Report central tendency as medians or percentages in prose ("a median of 26 changes per patch"), and put the rest in tables.
9. Explain every pattern with a hedged cause ("perhaps because", "most likely", "probably due to").
10. Define taxonomy terms in bullets "Term - definition (e.g., example)" with real quoted game examples.
11. Use "3rd party Websites", "Web site", capital W as in the paper; introduce acronyms in parentheses at first use "(MOBA)".
12. End with a conclusion that recaps context, gap, work, findings (game then patch then combined), then one paragraph "Future work could include ... Other future work could analyze ...".
