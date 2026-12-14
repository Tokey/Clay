# Anatomy: A Survey of Player Opinions of Network Latency in Online Games (C-TR-2020_20-02-a-survey-of-player-opinions-of-network-l)
## 1. Study type and thinking process
- Study type: measurement study (self-report online survey); descriptive, no inferential tests. Technical report WPI-CS-TR-20-02, 2020.
- Research questions / goals (inferred, none stated as RQs): what minimum noticeable and maximum tolerable latency do players report per game; how do these vary by genre and pacing; how often do network problems occur and how much do they hurt performance.
  - Stated goal sentence: "This work presents the results from a widely-distributed survey regarding online games played today" [P7].
- Motivation chain:
  - Context: games are hugely popular and increasingly online; 2.7 billion gamers expected [P2].
  - Problem: network latency makes games less responsive or less consistent across players [P3].
  - Prior work: many latency studies by genre and many compensation methods [P4-P5].
  - Gap: "What is not well-understood is how latency is currently perceived by players for the games they play." [P6]
  - Gap 2: earlier surveys are about 10 years old, narrow (few games/genres) or did not ask latency values [P6].
  - This paper: broad survey with per-game noticeable and tolerable limits, plus devices, connections, problem frequency [P7].
  - Approach: Qualtrics survey sent to mailing lists, Reddit, Discord, social media; 243 analysed users, 567 game reports, 164 unique games [P8, P24, P27].
  - Findings and implications: about 50 ms noticeable, 125 ms tolerable (body, conclusion); variation by genre and pacing; problems rare but severe; future surveys, user studies, compensation experiments [P49-P50].
- Design decisions with justification:
  - Ask per game, not per player | to tie latency perception to game genre, unlike Tseng et al. | "unlike our work" [P13]
  - Ask numeric ms values "best guess" with a confidence rating | latency limits are hard to know exactly | "(give us your best guess)" [P19]
  - Broad distribution (lists, Reddit, Discord, social media) | reach a wide audience | "as broad an audience as possible" [P7]
  - Group games into 7 genres by player interaction | 164 games too many, most with one player; Wikipedia has about 70 genres | "groupings with similar pacing and intensity of player interactions" [P31]
  - Two-pass genre coding with Cohen's kappa | consistency | "For consistency, two different authors repeated the same analysis." [P33]
  - Drop Racing (3 games) and Other (1 game) from genre graphs | too few games | "these genres are removed from all subsequent graphs" [P43]
  - Exclude 17 participants reporting 0 games | no game data | "the final count of participants analyzed for this study is 243" [P24]
- If a user study: not a lab study. Questionnaire survey, single group, no IVs manipulated.
  - Quasi-IVs: genre (7 levels), pacing (1-5), device, connection. DVs: minimum noticeable latency (ms), maximum tolerable latency (ms), confidence (1-5), pacing (1-5), network problem frequency (1-5), effect on performance (1-5).
  - N: 401 visited, 247 complete, +13 partial = 260, minus 17 with 0 games = 243 [P23-P24]. Recruitment as in [P20-P22]. IRB approval stated. No compensation, no session length, no hardware, no practice round stated.
  - Items: 6 player-level questions, 8 per-game questions (A-H), scales 1-low to 5-high [P17-P19].
- Analysis actually performed: demographics (age, gender, self-rating, devices, hours, games per week, connection) -> game popularity (Zipf) -> genre classification -> CDF and boxplots of noticeable/tolerable latency overall and by genre -> pacing distribution, by genre, vs latency -> network-problem frequency overall and by genre -> performance effect overall and by genre. Summary tables 6-8 (mean, median, quartiles). Only test: Cohen's kappa for coding.
- Claim scoping: hedged by "about", "generally", "relatively", "perhaps", "possibly"; sample bias admitted in one aside ("perhaps owing to the university-centric forums"); no limitations section; claims phrased as what "users claim" or "report".
## 2. Section-by-section move map
### Abstract - purpose: whole story in 6 sentences
- [P1] problem: latency hurts games | template: {Latency} can degrade the {performance and quality of experience} for {online games}.
- [P1] gap: what is studied vs unknown | template: While {known work} has been studied, what is less well known are {the limits}.
- [P1] contribution with numbers | template: This paper presents the results of a survey analyzing {topic} for over {N} users and their more than {M} games.
- [P1] headline findings | template: Generally, users claim they notice {X} as low as {a} milliseconds, but can tolerate about {b}.
- [P1] variation | template: These values vary considerably from {A} to {A} and from {B} to {B}.
- [P1] implication | template: Users find {X} relatively infrequent, but when they do occur, users feel {Y}.
### 1 Introduction - purpose: motivate, state gap, preview results
- [P2] popularity statistics with citations | template: {Subject} are one of the most popular {things}, with an expected {N} in {year}, up from {M} in {year} [#].
- [P3] technical problem | template: {Systems} must deal with {local} as well as {network} {X}.
- [P4-P5] prior work by genre, then known compensation methods | template: There have been numerous studies of {X}, often clustering work based on genre - e.g., {A} [#], {B} [#].
- [P6] gap | template: What is not well-understood is how {X} is currently perceived by {Y}.
- [P6] prior surveys and why they fall short | template: Prior surveys have looked at {X} [#], but have not {Y}.
- [P7] this work | template: This work presents the results from a {widely-distributed} survey regarding {X}.
- [P8] response numbers | template: Over {N} people responded, with over {M} providing sufficient data for analysis.
- [P9] findings list inside one long paragraph | template: Analysis of the results shows: {finding}. {finding}.
- [P10] roadmap in one sentence | template: The rest of this paper is organized as follows: Section 2 describes {X}, Section 3 {Y}, ... and Section 6 summarizes {Z}.
### 2 Related Work - purpose: three prior surveys, each contrasted
- [P11] Oliveira and Henderson: summary then contrast | template: {Authors} [#] present results from {X}. ... Our work is similar in {Y}, but we {Z}.
- [P12] Dick et al.: summary with numbers then contrast | template: {Authors} [#] analyze {X}. ... Our work provides for a broader set of {Y} than {Z}.
- [P13] Tseng et al.: summary then contrast | template: While similar to our work, their survey did not {X}, unlike our work.
### 3 Methodology - purpose: survey instrument and distribution
- [P14] frame | template: To assess {X}, we employ the following methodology:
- [P15] numbered three-step plan with section pointers | template: (1) Create a survey (Section 3). (2) Solicit ... (3) Analyze ... (Section 4 and Section 5).
- [P16-P19] instrument listed verbatim as numbered questions with answer options in parentheses | template: We created a {tool} survey with the following questions (with possible answers shown in parentheses):
- [P20-P22] IRB and distribution as bullet lists | template: After approval by the {IRB}, a solicitation email with a link to the survey was distributed via {lists}:
### 4 Results - purpose: participation and demographics (figure-paragraph captions carry most prose)
- [P23-P24] Table 1 and exclusion arithmetic | template: Table 1 lists the number of participants obtained via the survey. {N} ... Of those, {M} ...
- [P24] scoping sentence | template: All subsequent analysis in this report is from this group of {N} users, unless otherwise noted.
- [P24] Figure 1 geography with country list.
- Caption-paragraphs (extracted in the captions block, no P number): Figs 2-9 each "Figure N depicts/shows {X}. The x-axis is {a}, and the y-axis is {b}. {Reading}."
- [P25-P26] devices, games per week, connection types read with sentences such as "Most participants indicated they play online games about equally on WiFi or wired"
### 5 Analysis - purpose: games, genres, latency limits, pacing, problems, effects
- [P27] counts and cleanup of game names | template: The {N} participants reported playing {M} different {X}, total.
- [P28] Zipf remark | template: a Zipfian trend in that the probability of an observation is inversely proportional to its rank.
- [P29-P31] problem of too many genres, criteria | template: Hence, we break down games into genres that have: 1) {a}, and 2) {b}.
- [P32-P33] seven-step coding procedure with kappa | template: There was {moderate} agreement between the individuals, with a Cohen's kappa score = {x}.
- [P34-P41] Table 5 genre definitions (fragments).
- [P42-P43] removal of Other and Racing | template: Given that there are only {N} games in the {X} genre, these genres are removed from {Y}.
- [P44] headline latency limits | template: From the figure and table, the minimum noticeable latency is about {a} milliseconds and the maximum tolerable latency about {b} milliseconds.
- [P44] variation caveat | template: However, there is considerable variation across responses, with the low limits ... near 0 and the high limits ...
- [P45] pacing relationship | template: Generally, there is an inverse relationship between {X} and {Y}, with {extreme}.
- [P46] problem frequency distribution, mean and SD in one sentence.
- [P47] share of users heavily affected, compared with prior survey [15].
- Caption-paragraphs for Figs 10-21 follow the same x-axis/y-axis pattern, with "sorted low to high by median value".
### 6 Conclusion - purpose: recap, numbers, future work
- [P48] context recap in two long sentences | template: The popularity of {X} has continued to grow ... A challenge all such {X} must overcome is {Y}.
- [P49] this paper presents | template: This paper presents results from a {survey} of {X}, with specific questions regarding {Y}.
- [P49] numbers and caveat | template: Overall, {X} is about {a} across all {Y}. However, there is considerable variation across {Z}.
- [P49] closing statement | template: {X} are relatively infrequent, but when they do occur the effects of {Y} are severe.
- [P50] future work as numbered inline list | template: Future work includes: 1) {A}, 2) {B}, and 3) {C}.
## 3. Signature phrasing (verbatim quotes)
### section openers
- "Latency can degrade the performance and quality of experience for online games." [P1]
- "Computer games are one of the most popular sources of entertainment in the world" [P2]
- "Online games must deal with local latency from the player’s computing device as well as network latencies." [P3]
- "To assess players’ perceptions of latency for online games, we employ the following methodology:" [P14]
- "The popularity of computer games has continued to grow" [P48]
### paragraph openers
- "What is not well-understood is how latency is currently perceived by players for the games they play." [P6]
- "Over 400 people responded to the survey, with over 240 providing sufficient data for analysis." [P8]
- "Table 1 lists the number of participants obtained via the survey." [P23]
- "The 243 participants reported playing 567 different online games, total." [P27]
- "Unfortunately, there are nearly as many genres used to describe games as we have games." [P30]
### transitions
- "Moreover, past surveys are all about 10 years old and older" [P6]
- "In addition, their survey asked for the latency limits" [P12]
- "Hence, we break down games into genres that have:" [P31]
- "Thus, the final count of participants analyzed for this study is 243." [P24]
- "Given the size of this game pool (164 total)" [P29]
### introducing figures/tables
- "Figure 1 depicts the global distribution of our survey participants by country, determined by IP address." [P24]
- "Table 3 depicts the number and the percentage of games played over WiFi, Wired, Mobile and combinations thereof." [P26]
- "The top 10 games the participants reported playing are listed in Table 4." [P27]
- "The genres and their definitions are listed in Table 5." [P33]
- "Figure 3 shows the age distribution of the participants." [caption paragraph]
- "The x-axis is the self-rated score, and the y-axis is number of participants." [caption paragraph]
### reporting results and numbers
- "The vast majority (220) of the participants are from the United States" [P24]
- "The mode response is 2, but most users play between 1 and 3 games per week." [P26]
- "From the figure and table, the minimum noticeable latency is about 50 milliseconds" [P44]
- "The mode, 5-high, makes up over half of all responses." [caption paragraph]
- "Generally, there is an inverse relationship between latency limits and pacing" [P45]
### statistical reporting
- "There was moderate agreement between the individuals, with a Cohen’s kappa score = 0.50." [P33]
- "The mean network problem frequency is 2.31 with a standard deviation of 1.23." [P46]
- "The median is 4, with a mean of 3.63 and a standard deviation of 1.48." [caption paragraph]
- "The distribution is left-skewed, with network problems relatively infrequent" [P46]
### describing the game/system
- "This extra delay can manifest in a less responsive game world" [P3]
- "Primary player interaction is time sensitive" [P34]
### describing procedure/participants/hardware
- "We created a Qualtrics1 survey with the following questions" [P16]
- "(give us your best guess)" [P19]
- "Manual cleanup of game names (e.g., cleaning up typos and abbreviations) left a total of 164 unique games" [P27]
- "Two authors assigned each game to a genre, doing half the list of games each." [P32]
### citing prior work
- "Oliveira and Henderson [15] present results from a survey of gamers" [P11]
- "Prior surveys have looked at player perceptions of the network for online games [15, 18]" [P6]
- "Tseng et al. [18] present an Internet survey designed to understand how players perceive latency and its causes." [P13]
- "Our work is similar in the general scope of the survey, but we ask specific questions about latency values" [P11]
### hedging/limiting
- "Generally, users claim they notice latencies as low as 85 milliseconds" [P1]
- "perhaps owing to the university-centric forums used for soliciting participants" [caption paragraph, Fig 3]
- "possibly due to the wide variety of games in this genre" [caption paragraph, Fig 15]
### limitations
- "Manual inspection of those that did not complete the survey provide an additional 13 users" [P23-P24]
- "10 of the 11 games in the Other genre are not, in fact, online games." [P42] (no limitations section)
### future work
- "Future work includes: 1) additional surveys that may ascertain more details" [P50]
- "experiments ascertaining the benefits of different latency compensation techniques" [P50]
### conclusion closers
- "Network problems are relatively infrequent, but when they do occur the effects of latency are severe." [P49]
- "This paper presents results from a widely-distributed survey of players and the online games they play" [P49]
### abstract sentences
- "This paper presents the results of a survey analyzing latency perceptions for over 240 users and their more than 550 games." [P1]
- "These values vary considerably from individual to individual and from genre to genre." [P1]
- "Users find network issues relatively infrequent, but when they do occur, users feel it has a big impact on competitive games." [P1]
## 4. Figures and tables
- Table 1 | Results | key-value list (total 401, complete 247, enough game data 260, analysed 243) | noun-phrase caption, final period | "Table 1 lists the number of participants obtained via the survey." | text precedes it.
- Figure 1 | Results | world map by country (IP-based) | "Distribution of participants around the world." fragment, final period | "Figure 1 depicts the global distribution" | after first reference.
- Figure 2 | Results | US map by state | "Distribution of participants in the United States." | "Figure 2 depicts the distribution of United States participants across states" | caption-paragraph then figure.
- Figure 3 | Results | histogram, 5-year bins, x=age, y=count | "Age." one word | "Figure 3 shows the age distribution of the participants." | text then figure.
- Figure 4 | Results | stacked bars, colour by gender (blue, orange, gray) | "Self-rating as a Gamer." | "The bars are stacked, with blue denoting males, orange females and gray other." | after.
- Table 2 | Results | demographic summary, mean (SD) in parentheses per column | "Demographic summary." | "'N' denotes the number of participants; 'Age' is the mean age in years, with the standard deviation in parentheses" | column-by-column explanation in text.
- Figures 5-8 | Results | bar histograms (devices per week, device types, hours binned doubling, games per week) | captions like "Number of hours played per week." | "The x-axis is the hours, in bins that double in size left to right" | each introduced by "depicts" or "shows".
- Table 3 | Results | connection type counts and percentages | "Connection Types" no final period | "Table 3 depicts the number and the percentage of games" | after.
- Figure 9 / Table 4 | Analysis | rank-order popularity (Zipf) / top 10 games | "Rank order popularity of games." / "Top 10 Games." | "a Zipfian trend in that the probability of an observation is inversely proportional to its rank" |
- Table 5 | Analysis | genre names and one-line definitions | "Genres and their definitions." | "The genres and their definitions are listed in Table 5." |
- Figure 10 | Analysis | bar chart of games per genre | "Distribution of game genres." | "which make up over 75% of all games" |
- Figure 11 / Table 6 | Analysis | CDFs, orange (noticeable) vs blue (tolerable) | "Minimum noticeable and maximum tolerable latencies." | "There is one line shown for each limit" | axis scaled to 2000 ms for readability, stated in text.
- Figures 12, 13 | Analysis | boxplots by genre, sorted by median | "Minimum noticeable latency by genre." | "sorted in ascending order of median value" |
- Tables 7, 8 | Analysis | summary statistics by genre | "Minimum Latency summary statistics (units are milliseconds)." | caption carries units |
- Figures 14, 15 | Analysis | histogram of pacing; boxplots of pacing by genre | "Distribution of game pacing." / "Game pacing by genre." | "The distribution is right-skewed, with a mode of 5, mean of 3.66 and median of 4." |
- Figures 16, 17 | Analysis | boxplots of latency per pacing level | "Minimum noticeable latency versus pacing." | "Figures 16 and Figures 17 show boxplots ... respectively" [P45] |
- Figures 18-21 | Analysis | histograms and genre boxplots of problem frequency and effect | "Frequency of network problems." / "Latency effects on performance by genre." | "Although Figure 18 shows network problems to be infrequent, ... Figure 20 indicates the effects are large." |
- Pattern: every figure caption is a short fragment with final period (Table 3 lacks it); every figure has a separate prose paragraph beginning "Figure N depicts/shows".
## 5. Numbers, units and statistics conventions
- Units: "milliseconds" spelled out in prose ("85 milliseconds", "about 125 milliseconds"); never "ms" in prose; "hours per week", "years".
- Percentages: "66 percent" in intro [P2]; "over 75%", "15%", "60%" in analysis; mixed.
- Approximation words before numbers: "about", "over", "nearly", "almost" ("about 5-8 hours per week").
- Descriptives: "a mean of 3.63 and a standard deviation of 1.48"; "mean ... 2.31 with a standard deviation of 1.23"; tables use mean with SD in parentheses. No "M =", "SD =" notation in prose.
- Scale anchors: "(1-low to 5-high)" and "5-high".
- Agreement: "Cohen’s kappa score = 0.50", "= 0.89", with words "moderate" and "strong".
- No p-values, no confidence intervals, no effect sizes, no significance language.
- Large numbers: "60,000 milliseconds"; "2.7 billion"; ranges "between 70.5 and 93.2 milliseconds" (Dick et al.).
- Counts in parentheses after "majority": "(220)".
- Numerals used for all counts even at sentence start in captions ("24 games did not have a rating"); "Over 400" begins a sentence.
- Skew terms: "left-skewed", "right-skewed", "mode", "median", "inter-quartile range".
- Ratio: "about 2x higher" [P49].
## 6. Notable absences (things this paper never does)
- No hypotheses, RQ list, or contribution bullet list.
- No inferential tests, p-values, effect sizes, CIs.
- No limitations or discussion section; the only caveats are asides.
- No acknowledgement of self-report bias or non-representative sampling beyond "perhaps owing to the university-centric forums".
- No compensation, participant-informed consent description beyond IRB.
- No "we found" or "we observed"; results are stated with present tense and passive/impersonal subjects.
- No colored emphasis, no definitions section, no hardware.
- Numbers disagree: abstract says about 85 ms / 600 ms; results and conclusion say about 50 ms / 125 ms (likely medians vs means), never reconciled in text.
- No design implications section; no recommendations to developers.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a one-sentence problem ("Latency can degrade ...") and end it on a "but when they do occur" contrast.
2. Give the sample size as "over {N} users and their more than {M} games" in abstract and intro; use rounded "over/about" figures.
3. State the gap as "What is not well-understood is ..." and fault prior work on age and narrowness ("about 10 years old").
4. Write the intro findings as one long paragraph starting "Analysis of the results shows:" with numbers in "milliseconds".
5. End the intro with a one-sentence roadmap: "Section 2 describes ..., Section 3 details ..., Section 6 summarizes ...".
6. Write related work in present tense, one paragraph per cited survey, each ending with "Our work ... but we ..." contrast.
7. List the questionnaire verbatim as numbered items with options in parentheses and scale anchors "(1-low to 5-high)".
8. Introduce every figure in its own paragraph: "Figure N depicts/shows {what}. The x-axis is {a}, and the y-axis is {b}." then read mode, median, skew.
9. Caption with a short fragment plus final period ("Age.", "Frequency of network problems.").
10. Report descriptives in prose as "a mean of X and a standard deviation of Y"; use only descriptives and Cohen's kappa, no tests.
11. Hedge with "Generally", "about", "relatively", "perhaps owing to"; contrast with "However, there is considerable variation across ...".
12. Close with a recap paragraph then "Future work includes: 1) ..., 2) ..., and 3) ...", with the final results sentence "X are relatively infrequent, but when they do occur ... severe".
