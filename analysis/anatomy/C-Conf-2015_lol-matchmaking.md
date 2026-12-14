# Anatomy: Surrender at 20? Matchmaking in League of Legends (C-Conf-2015_lol-matchmaking)
## 1. Study type and thinking process
- Study type: user study (lab session, survey plus third-party objective match data); partly measurement study of the matchmaking system.
- Research questions / goals (inferred, none numbered): (1) Are LoL matches balanced by rank (queue time, team balance, game balance)? (2) Do players perceive the same balance? (3) How do winning/losing and balance relate to enjoyment? Stated goal: "Our work analyzes the perceived balance of matchmaking from the players' perspectives." [P5]
- Motivation chain:
  - Context: online games need balanced teams so sessions are fun [P2].
  - Problem: unbalanced teams "can ruin the game experience for everyone" [P3]; waiting time trades off against balance [P3].
  - Gap: "relatively little published research that analyzes matchmaking in practice" [P3]; no work "explicitly gathering and analyzing player opinions on match balance" [P4].
  - Objective data only matters if it matches experience (rank-system example) [P4].
  - This paper: lab user study with LoL, survey after each game plus rank data from a third-party site [P5, P11-P12].
  - Findings: queues short, objective balance good, perceived balance poor, losing drives perceived imbalance, enjoyment highest when imbalanced in player's favor [P6].
  - Implications: fair matchmaking may not be needed for fun; consider recent wins/losses when forming teams [P26].
- Design decisions with stated justification:
  - LoL as the game | one of the most popular online games, MOBA with 5v5 | "one the most popular online games" [P5]
  - Lab study with surveys | gather objective (rank, queue) and subjective (balance, enjoyment) data | "This setup allowed us to gather objective data on the game" [P5]
  - Rank data from third-party Web site | no stated reason beyond availability | "gathered from a third party Web site" [P11]
  - Perceived imbalance = absolute difference from 3 | operationalize opinion against rank imbalance | "A measure of user opinion of the imbalance of the game is the absolute difference from 3." [P19]
  - Objective balance = difference from team mean rank / difference in team mean ranks | simple measures of ranking | [P17, P18]
  - Objective kill data left to full report | space | "Due to space constraints" [P12]
- User study details:
  - IVs: game outcome (won/lost), objective rank imbalance, perceived balance (used as grouping variable, not manipulated); player rank.
  - DVs: queue time (s), team imbalance, game imbalance, perceived balance (5-point, "How even did you feel the game was?"), enjoyment (5-point, "How enjoyable was the game you just played?").
  - Design: observational, repeated games per user (some played more than one); no counterbalancing; no practice rounds stated; no exclusions stated.
  - N: 52 complete responses from 23 unique users (conclusion says "Over 20 users"); 70% white male, ages 18-22, all active LoL gamers; solicited from general student body.
  - Compensation: not stated.
  - Session length: three study sessions, each "about five hours", users arrive any time.
  - Hardware: about 20 computers in 3 rooms, Windows 7, Intel Core i7-3770 3.4GHz, 12 GB DDR3 RAM, AMD Radeon, 24" Dell monitors, headsets; LoL version 4.21; North American server.
  - Questionnaire: pre-game LoL experience; post-game enjoyment and balance; full survey online (footnote).
- Analysis actually performed: descriptive only. CDFs of ranks, imbalance, enjoyment, perceived balance; box-and-whisker for queue time and enjoyment-by-balance; scatter plot of perceived vs game imbalance; bar chart of balance scores. No inferential tests, no p-values. Order: demographics/ranks -> queue time -> objective team balance -> objective game balance -> perceived vs objective -> perceived distribution -> win/loss split -> enjoyment by outcome -> enjoyment by balance.
- Scoping/hedging: "visual" correlation only ("There is no visual correlation"); "this suggests" for the balance claim; "likely because" for queue times; "may not need to strive" in conclusion; sample described as mirroring the university, ranks compared to NA population; conclusion words such as "significantly" and "correlated" used without tests.
## 2. Section-by-section move map
### Abstract - purpose: compress problem, study, findings, implication in six sentences.
[P1] Context claim: online games depend on matchmaking | template: {Online games} rely upon {system} to {purpose}.
[P1] Gap: little published | template: Despite the importance of {X}, little has been published about {Y}.
[P1] Contribution: names the study | template: This paper presents the results from a detailed user study analyzing {system} for {game}, {descriptor}.
[P1] Main result: objective vs subjective | template: Analysis of {data} from over {N} games shows {result A}, but {result B}.
[P1] Surprising result | template: Despite this, {surprise}, as long as {condition}.
[P1] Implication | template: This last result suggests new considerations for {field}.
### I Introduction - purpose: define matchmaking, show gap, preview study and results.
[P2] Motivating claim: balance makes sessions fun | template: Since {condition}, it is critical for {systems} to {goal} in order for {outcome}.
[P3] Definition and tradeoff: defines matchmaking, describes lobby, states wait/balance tradeoff, ends with gap | template: {Term} is the process of {definition}. ... In effect, there is a tradeoff between {A} and {B}.
[P4] Prior work and gap: cites [1] and [2], then "However" critique, then no-prior-work claim | template: Previous work has {gathered} {data} [N], {inferring X}. However, while {A}, it is only effective if {B}.
[P5] Own study: states aim, game, setup, data types | template: Our work analyzes {X} from the {group}'s perspective. We conducted an extensive user study where {participants} {did Y}.
[P6] Results preview: paragraph of findings with numbers, implication | template: Analysis of data from over {N} games shows {finding}, with {number}.
[P7] Roadmap: one semicolon-joined sentence | template: The rest of the paper is organized as follows: Section II describes {A}; Section III analyzes {B}; and Section IV summarizes {C}.
### II Methodology - purpose: game background, lab setup, procedure.
[P8] Section preview | template: This section provides a brief background on {X}, followed by our {Y} and {Z}.
[P9] Game description: MOBA, teams, characters, objective, surrender at 20 minutes, version | template: {Game} is a {genre} game where {players} are {mechanic}.
[P10] Setup and hardware: room, specs, session counts, recruitment | template: The user study was held in {place} with about {N} computers.
[P11] Procedure before/during game: experience questions, rank gathering | template: Before starting each game, users provided {X}. Once the game started, {Y} was gathered from {source}.
[P12] Procedure after game: opinion survey; objective data via match history; defers rest to full report | template: After the game finished, users provided {X}. Due to space constraints, {Y} is only available in our full report [4].
### A Demographics (heading as extracted; results-style subsection) - purpose: describe participants and rank distribution.
[P13] Participant counts and demographics | template: We collected {N} complete responses to our user study, from {M} unique users.
[P14] Figure 1 introduced, axes defined, scale explained, comparison to population | template: The distribution of {X} is shown in Figure {N}. The y-axis is {A} and the x-axis is {B}.
[P15] Continuation of comparison sentence (split by PDF) | template: Overall, our distribution ... is somewhat more evenly distributed than {population}.
### B Queue Time - purpose: report waiting times.
[P16] Rationale, Figure 2, box-plot reading key, findings, interpretation, tradeoff | template: Figure N depicts {X} versus {Y}. ... This latter fact is likely because {reason}.
### C Balance - purpose: objective then perceived balance.
[P17] Objective team balance: define measure, Figure 3, result, counter-result | template: An objective measure of {X} is to compute {Y}. Figure N depicts {Z}. Most {things} are {adj}, with {number}. However, {exception}.
[P18] Objective game balance, parallel structure to P17 | template: same as P17.
[P19] Perceived balance: question wording, scale, derived measure, scatter plot, no correlation, implication | template: While {A} can be measured objectively, it is not clear that {B}.
[P20] Perceived balance distribution (Figure 6) | template: Continuing with an analysis of balance, Figure N depicts {chart type} of {X}. From the graph, there are more {Y}, indicating {Z}.
[Orphan] Figure 7 text (extracted into caption block): reports win/loss split with percentages | template: Generally, when users win, ... However, when users lose, there is a noticeable shift.
### D Enjoyment - purpose: enjoyment by outcome and by balance.
[P21] Question wording, Figure 8, axes, clear difference, percentages | template: After each game, users were asked "{question}" on a 5 point scale. Figure N shows {X}.
[P22] Combined analysis, Figure 9, trend, contrast, challenge to conventional wisdom | template: Combining analysis of {A} with {B}, Figure N shows {X}. ... This data is contrary to conventional wisdom that suggests {Y}.
### IV Conclusion - purpose: recap, findings, implications, future work.
[P23] Restates importance and gap | template: {Systems} are critical for {purpose}. Despite their importance, there is little published work on {X}.
[P24] Restates study and sample | template: This paper provides an in-depth analysis of {X}, based on a detailed user study.
[P25] Findings summary, objective vs subjective | template: Analysis of the results shows that {X}. From the objective data, {A}, but from the subjective data, {B}.
[P26] Implications for design | template: The results suggest that {X}. Moreover, contrary to popular opinion, since {A}, {systems} may not need to {B}.
[P27] Future work | template: Future work could include study of {A} (e.g., {B}). Additional work could include {C}.
## 3. Signature phrasing (verbatim)
section openers
- "Matchmaking is the process of matching players of similar skill together in competitive online games." [P3]
- "This section provides a brief background on the game selected, League of Legends, followed by our survey design and procedure." [P8]
- "Previous work has gathered and analyzed objective data about matchmaking [1]" [P4]
- "Our work analyzes the perceived balance of matchmaking from the players' perspectives." [P5]
- "Matchmaking systems for online games are critical for combining individuals into compatible teams" [P23]
paragraph openers
- "After each game, users were asked" [P21]
- "Before starting each game, users provided information about their League of Legends experience." [P11]
- "LoL matchmaking also attempts to pair teams against each other for a competitive match." [P18]
- "While balance can be measured objectively, it is not clear that such measures correlate" [P19]
- "Since online players typically engage in cooperative and competitive matches against other opponents" [P2]
transitions
- "However, despite the importance of matchmaking, there is relatively little published research" [P3]
- "Continuing with an analysis of balance, Figure 6 depicts a bar chart" [P20]
- "Combining analysis of enjoyment with balance, Figure 9 shows" [P22]
- "In effect, there is a tradeoff between waiting time in the lobby queue and the match balance achieved." [P3]
- "Contrast that to winning users that never found any games unenjoyable (1 or 2)." [P21]
introducing figures/tables
- "Figure 2 depicts the time users spend waiting in queue versus their ranks." [P16]
- "The y-axis is the cumulative distribution and the x-axis is the imbalance." [P17]
- "Figure 5 depicts a scatter plot of the perceived imbalance (difference from 3) versus the game imbalance" [P19]
- "The data is represented by boxes and whiskers, as in Figure 2." [P22]
- "From the graph, there are more scores to the right" [P20]
reporting results and numbers
- "Queue times generally range from 25 to 75 seconds and are higher for users at higher ranks." [P16]
- "Most teams are balanced, with half of all users within 1 rank of the team mean." [P17]
- "About 70% of users found the game enjoyable after winning compared to less than 10% after losing." [P21]
- "However, about 5% of games have an mean rank difference of more than 2." [P18]
- "Not too surprisingly, players find games considerably more enjoyable when they win" [P6]
statistical reporting
- "Analysis of data from over 50 games shows queue times are generally short" [P6]
- "There is no visual correlation6 between perceived imbalance and game imbalance." [P19]
- "with losing players seeing significantly more imbalance" [P25]
- "Enjoyment is even more heavily correlated with winning." [P25]
- "with over 80% of games having an average team rank within 1 of each other" [P6]
describing the game/system
- "League of Legends (LoL) is a multi-player online battle arena (MOBA) game" [P9]
- "The objective is to destroy the opposing team's headquarters." [P9]
- "If a LoL game is extremely unbalanced, players sometimes surrender at the first chance, 20 minutes into the game." [P9]
- "At the time of our study, LoL was at version 4.21." [P9]
describing procedure/participants/hardware
- "The user study was held in a campus computer lab with about 20 computers divided into 3 smaller rooms." [P10]
- "All computers had 24\" Dell monitors and headsets." [P10]
- "We collected 52 complete responses to our user study, from 23 unique users (some users played more than one game)." [P13]
- "Users were solicited from the general student body to join in our study." [P10]
citing prior work
- "there has been no work explicitly gathering and analyzing player opinions on match balance" [P4]
- "Work on improving matchmaking has recognized the need to gather player opinions about the match quality [2]" [P4]
hedging/limiting
- "This latter fact is likely because LoL has fewer players at higher ranks" [P16]
- "this suggests that the imbalance perceived by players is not met simply by equalizing the mean team ranks" [P19]
- "matchmaking systems may not need to strive to have balanced games each time" [P26]
- "Overall, our distribution of users is somewhat more evenly distributed among ranks" [P14]
limitations
- "Due to space constraints, analysis of this objective data is only available in our full report [4]." [P12]
- "Users mirrored the demographics of our University" [P13]
future work
- "Future work could include study of other game modes in LoL (e.g., Dominion)" [P27]
- "Additional work could include analysis of other objective game data" [P27]
conclusion closers
- "The matchmaking system can consider recent wins/losses to intentionally place players on unbalanced teams in their favor" [P26]
- "Even more striking is that enjoyment is correlated with imbalance" [P25]
abstract sentences
- "Despite the importance of matchmaking, little has been published about the effectiveness of current matchmaking systems." [P1]
- "This last result suggests new considerations for matchmaking system algorithms." [P1]
- "Despite this, unbalanced games are often the most fun for players, as long as they are on the winning team." [P1]
## 4. Figures and tables
No tables. Nine figures, all placed by LaTeX near their first reference (positions not recoverable from text).
- Fig. 1 | Demographics | CDF | x player rank (0 unranked), y cumulative; users vs NA players | "Player Ranks. Cumulative distribution of player ranks in our user study and for all North American LoL players." (title word plus fragment, final period) | "is shown in Figure 1" [P14] | after first reference, assumed
- Fig. 2 | Queue Time | box and whiskers | x rank category, y queue time (s) | "Queue Times. Box and whiskers plot of time waiting in queue before match begins versus player ranking." | "Figure 2 depicts the time users spend waiting in queue versus their ranks" [P16]
- Fig. 3 | Balance | CDF | x team imbalance, y cumulative | "Team Imbalance. Cumulative distribution of difference in user rank from team mean rank." | "Figure 3 depicts the team imbalance for all the teams in our user study" [P17]
- Fig. 4 | Balance | CDF | game imbalance | "Game Imbalance. Cumulative distribution of difference in mean team rank for each game." | "Figure 4 depicts the game imbalance for all games" [P18]
- Fig. 5 | Balance | scatter | perceived imbalance vs rank imbalance per game | "Perceived Imbalance and Game Imbalance. Scatter plot of perceived imbalance ... for each game." | "Figure 5 depicts a scatter plot of the perceived imbalance" [P19]
- Fig. 6 | Balance | bar chart | y games per score, x balance | "Balance. Bar chart of self-reported perceived balance of the game." | "Figure 6 depicts a bar chart of the user-reported scores" [P20]
- Fig. 7 | Balance | CDF split by won/lost | "Balance. Cumulative distribution of self-reported perceived balance of game where users won or lost." | text extracted into caption block: "Figure 7 depicts a cumulative distribution of the perceived balance grouped by wins and losses."
- Fig. 8 | Enjoyment | CDF, two trendlines won/lost | "Enjoyment. Cumulative distribution of self-reported enjoyment after games where players won or lost." | "Figure 8 shows the distribution of user responses." [P21]
- Fig. 9 | Enjoyment | box and whiskers | enjoyment by balance | "Enjoyment and Balance. Box and whiskers of self-reported enjoyment versus self-reported balance of the game." | "Figure 9 shows the distribution of self-reported enjoyment versus perceived balance." [P22]
- Caption style overall: bold-style short title (1-4 words, period) then a fragment with final period.
## 5. Numbers, units and statistics conventions
- Units: "25 to 75 seconds", "under 60 seconds", "20 minutes"; spelled-out "seconds" and "minutes", not "s"; "3.4GHz", "12 GB", "24\"" for hardware.
- Percentages with numeral: "70%", "over 80%", "about 5%", "less than 10%", "nearly 80%"; mostly rounded, qualified by "about", "over", "nearly".
- Counts: "52 complete responses", "23 unique users", "over 50 games", "5 players", "3 smaller rooms" (numerals even for small numbers); "five hours" spelled once.
- No means, SDs, CIs, test statistics, p-values, effect sizes, or error bars.
- Significance wording: "significantly more imbalance" [P25] used loosely; "clear difference", "clear trend", "heavily correlated".
- Scale notation: "5 point scale", "5-point scale", "(1 or 2)", "scoring a 3+".
- Rank axis described numerically; "within 1 rank", "within 1 of each other".
- Tense: results in present ("Most teams are balanced"), procedure in past ("users were surveyed"), conclusion in present perfect/present.
- Quoted survey items use curly double quotes: "How even did you feel the game was?" [P19].
- Abbreviations defined on first use in parentheses: "League of Legends (LoL)", "multi-player online battle arena (MOBA)".
- Sample sizes mismatch in prose: "Over 20 users competed in over 50 LoL games" [P24] versus 23 users and 52 responses [P13].
- Typos present in source (e.g., "an mean", "more more", "Since are data points"); an imitator should not copy them.
- Figure numbering is not strictly sequential in the text (Figure 8 cited before Figure 7 in extraction); captions follow numerically.
- Percentage claims always pair a number with a comparator: "compared to less than 10% after losing" [P21].
- Citations numeric [1]-[4]; footnotes for URLs and clarifications.
## 6. Notable absences
- No related work section (prior work only in intro P4).
- No separate results or discussion section in the text (analysis folded into a Methodology-headed block; heading likely mis-extracted: roadmap promises Section III).
- No inferential statistics, no p-values, no confidence intervals, no effect sizes.
- No limitations section or paragraph; no threats to validity.
- No compensation, consent, ethics, IRB, or exclusion criteria.
- No pilot, practice rounds, or counterbalancing.
- No numbered RQs, no contribution bullet list.
- No tables.
- No acknowledgments in text; no "we" in results sentences.
## 7. The 12 most specific rules
1. Title is a question-style hook plus a colon-less subtitle: "Surrender at 20? Matchmaking in League of Legends".
2. Open the introduction with a "Since X, it is critical ..." motivating sentence, then a defining sentence "{Term} is the process of ...".
3. State the gap twice: "little published" in abstract and "to the best of our knowledge" in intro.
4. End the intro with a paragraph of numbered-in-prose findings (with percentages) and a one-sentence semicolon roadmap.
5. Introduce every figure with "Figure N depicts/shows {chart type} of {Y} versus {X}." then define axes: "The y-axis is ... and the x-axis is ...".
6. Read the figure with "From the graph, there is ..." or "Most {things} are {adj}, with {number}." followed by "However, {exception}."
7. Define each measure in an "An objective measure of {X} is to compute {Y}" sentence before the figure.
8. Quote survey questions verbatim in double quotes, with scale in the next sentence.
9. Report numbers as rounded percentages hedged with "about", "over", "nearly"; no SDs or p-values.
10. Use "players" and "users" interchangeably; "users" for participants, "players" for the general population.
11. Reuse figure axes by reference: "The y-axis is enjoyment, as in Figure 8".
12. Conclusion: recap, findings with "From the objective data ... but from the subjective data", design implication with "may not need to", then one future-work paragraph with "e.g." examples.
