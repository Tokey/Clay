# Voice: Surrender at 20? Matchmaking in League of Legends (C-Conf-2015_lol-matchmaking)
claypool_first | 2015 | IEEE Games, Entertainment, Media Conference (GEM)
## A. Section by section
### Abstract
- Moves in order:
  - Context: online games rely on matchmaking.
  - Gap: little published on effectiveness.
  - Contribution: detailed user study of LoL matchmaking.
  - Findings: balanced by rank, unbalanced by opinion.
  - Surprise: unbalanced games most fun when winning.
  - Implication: new considerations for algorithms.
- Sentence shapes: "Online games rely upon", "Despite the importance of", "This paper presents the", "Analysis of objective and", "Despite this, unbalanced games", "This last result suggests". Present tense, active with "this paper" as actor; no "we". Six sentences, one number ("over 50 games"). Sentences 15-30 words.
- Templates:
  - {Systems} rely upon {X} to {purpose}.
  - Despite the importance of {X}, little has been published about {Y}.
  - This paper presents the results from a {adj} user study analyzing {X}.
  - Analysis of {data} from over {N} games shows {A}, but {B}.
- Quotes:
  - "Despite this, unbalanced games are often the most fun for players, as long as they are on the winning team." [P1]
  - "This last result suggests new considerations for matchmaking system algorithms." [P1]
### Introduction
- Moves in order:
  - Motivating claim: balanced matches make sessions fun.
  - Definition: matchmaking, lobby, tradeoff, gap.
  - Prior work: objective data exists, but opinions missing.
  - Own work: perceived balance, game choice, lab study.
  - Results preview with percentages.
  - Roadmap sentence.
- Sentence shapes: "Since online players typically", "Matchmaking is the process", "Previous work has gathered", "However, while objective data", "Our work analyzes the", "We conducted an extensive". Present for definitions, present perfect for prior work, past for "we conducted". Actor: "we/our work" plus cited work. Sentences 20-40 words with "both ... but also" and "e.g." parentheses.
- Templates:
  - Since {condition}, it is critical for {X} to {Y} in order for {Z}.
  - In effect, there is a tradeoff between {A} and {B}.
  - However, while {A} may be an indicator of {B}, it is only effective if {C}.
  - The rest of the paper is organized as follows: Section II describes {A}; Section III analyzes {B}; and Section IV summarizes {C}.
- Quotes:
  - "However, despite the importance of matchmaking, there is relatively little published research that analyzes matchmaking in practice." [P3]
  - "to the best of our knowledge, there has been no work explicitly gathering and analyzing player opinions on match balance" [P4]
  - "Our work analyzes the perceived balance of matchmaking from the players' perspectives." [P5]
### Related work
- absent; prior work cited in two intro sentences [P4]. Style there: present perfect "has gathered", "has recognized", numeric citations [1], [2].
### Methodology (game, setup, procedure)
- Moves in order: section preview; game background; lab and hardware; before-game procedure; after-game procedure with deferral to full report; demographics.
- Sentence shapes: "League of Legends (LoL) is", "The user study was held", "Each computer ran Windows", "Before starting each game,", "After the game finished,", "We collected 52 complete". Past tense, passive for setup, "users" as actor; game description in present tense. Sentences 12-25 words, hardware list in one sentence, footnotes for URLs.
- Templates:
  - {Game} is a {genre} game where {players} are {matched into teams}.
  - The user study was held in {place} with about {N} {machines}.
  - Before starting each game, users provided {X}.
  - We collected {N} complete responses to our user study, from {M} unique users.
- Quotes:
  - "Users were solicited from the general student body to join in our study." [P10]
  - "Due to space constraints, analysis of this objective data is only available in our full report [4]." [P12]
  - "Users mirrored the demographics of our University" [P13]
### Results / analysis (subsections Queue Time, Balance, Enjoyment)
- Moves in order: define the measure; "Figure N depicts" the chart; axes defined; headline reading ("Most ... with"); contrasting "However" exception; interpretation ("this suggests"); next figure via "Continuing with".
- Sentence shapes: "Figure 2 depicts the", "The y-axis is the", "Most teams are balanced,", "However, some teams are", "From the graph, there", "There is a clear difference". Present tense, almost no "we"; figure or "users" as actor. Short axis sentences (8-12 words), longer interpretation sentences (30+ words).
- Templates:
  - An objective measure of {X} is to compute {Y}.
  - Figure {N} depicts {chart} of {Y} versus {X}.
  - Most {things} are {adj}, with {number}. However, {exception}.
  - From the graph, there is {trend}, indicating {meaning}.
  - This latter fact is likely because {reason}.
- Quotes:
  - "The y-axis is the cumulative distribution and the x-axis is the imbalance." [P17]
  - "Most games are evenly matched, with over 80% of games having an mean team rank within 1 of each other." [P18]
  - "There is a clear difference in user enjoyment from winning versus losing." [P21]
### Discussion
- absent as a separate section; interpretive sentences ("This data is contrary to conventional wisdom") sit inside P22 and the conclusion.
### Limitations
- absent. Only scoping: "Due to space constraints" [P12] and "visual correlation" [P19].
### Conclusion and future work
- Moves in order: importance and gap restated; study restated with N; findings (objective vs subjective); design implications; future work.
- Sentence shapes: "Matchmaking systems for online", "Despite their importance, there", "This paper provides an", "Analysis of the results", "The results suggest that", "Future work could include". Present tense, "this paper"/"the results" as actors, "players" as subject of findings.
- Templates:
  - From the objective data, {A}, but from the subjective data, {B}.
  - The results suggest that {X} cannot be met by {Y} alone.
  - Moreover, contrary to popular opinion, since {A}, {systems} may not need to {B}.
  - Future work could include study of {A} (e.g., {B}).
- Quotes:
  - "Even more striking is that enjoyment is correlated with imbalance" [P25]
  - "Future work could include study of other game modes in LoL (e.g., Dominion)" [P27]
## B. Results reporting
- Bringing in a figure, step by step: (1) say what is measured and by whom; (2) "Figure N depicts/shows ..."; (3) axes sentence(s); (4) key for chart (boxes, whiskers); (5) headline reading; (6) "However" exception; (7) interpretation. Examples:
  - "Figure 2 depicts the time users spend waiting in queue versus their ranks." [P16]
  - "Figure 3 depicts the team imbalance for all the teams in our user study." [P17]
- Statistic and number formats, each once:
  - Percent with hedge: "About 70% of users found the game enjoyable after winning" [P21]
  - Range: "Queue times generally range from 25 to 75 seconds" [P16]
  - Bound: "median times under 60 seconds across all ranks" [P6]
  - Rank distance: "half of all users within 1 rank of the team mean" [P17]
  - Scale: "on a 5 point scale" [P21]
  - Count: "52 complete responses ... 23 unique users" [P13]
  - Verbal correlation: "There is no visual correlation6" [P19]
  - No means, SDs, p-values, or CIs anywhere.
- Tense, person, hedging: present tense for data ("players perceive matches as being unbalanced"); no "we" in results; hedges "somewhat", "generally", "likely", "suggests"; before a number: "Most", "about", "over"; after a number: "However, ..." or an interpretation clause.
- Number load: values live in prose (no tables); typical results sentence carries 1-2 numbers. Most number-dense: "No users found the game very enjoyable (5) after losing and 30% found the game to be the least enjoyable (1) after losing." [P21]
## C. Characteristic words
1. "However," - "However, some teams are somewhat imbalanced" [P17]
2. "Despite" - "Despite the importance of matchmaking" [P1]
3. "Most" - "Most teams are balanced" [P17]
4. "generally" - "queue times are generally short" [P6]
5. "somewhat" - "somewhat more evenly distributed" [P14]
6. "suggests" - "this suggests that the imbalance perceived" [P19]
7. "depicts" - "Figure 5 depicts a scatter plot" [P19]
8. "From the graph," - "From the graph, there are more scores" [P20]
9. "Contrast that to" - "Contrast that to winning users" [P21]
10. "clear" - "a clear trend towards games imbalanced" [P22]
11. "users" - "users were surveyed" [P19]
12. "players" - "players find games considerably more enjoyable" [P6]
13. "In effect," - "In effect, there is a tradeoff" [P3]
14. "Moreover," - "Moreover, contrary to popular opinion" [P26]
15. "likely because" - "likely because LoL has fewer players" [P16]
16. "Not too surprisingly," - "Not too surprisingly, players find games" [P6]
17. "Even more" - "Even more striking is that" [P25]
18. "objective / subjective" - "objective and subjective data" [P1]
19. "to the best of our knowledge" [P4]
20. "e.g.," - "(e.g., player rank and queue times)" [P5]
## D. Against the reference profiles
- Related work tense | matches advisor | present perfect "has gathered", "has recognized" [P4]; no past "found".
- Own earlier work | matches advisor | "our full report [4]" referenced in third-person style.
- Person noun | matches advisor | "users" for participants ("users provided information"), "players" for population.
- Descriptives | matches advisor in being absent of SD | no M/SD, only percentages.
- Effect sizes | matches advisor | none.
- Caption style | matches advisor | "Player Ranks. Cumulative distribution of ..." short noun phrase plus fragment (final period present, unlike advisor row).
- Roadmap | matches advisor | one semicolon-joined sentence [P7].
- Method sentence about the design | matches advisor | "We conducted an extensive user study" [P5].
- Definition before use | matches advisor | "An objective measure of team balance ... is to compute" before Figure 3 [P17].
- Conclusion future work | matches student pattern | "Future work could include study of" [P27] (no "Our future work is").
- "we" per 1k | matches advisor | few: "We conducted", "We collected" (about 3 in 1.8k words).
- Subordinator-initial sentences | matches advisor | "Since online players", "While balance can be", "Once the game started" (about 4 of 70 sentences).
- "since" per 1k | matches advisor | "Since online players", "since balanced games" (2-3 uses).
- Transition-initial sentences | matches advisor | "However," "Moreover," "In effect," "Despite this,".
- Spaced units | matches student | "25 to 75 seconds", spelled-out unit; "ms" not used.
- Hedges per 1k | matches advisor | "likely", "somewhat", "generally", "may", "suggests".
- One-sentence paragraphs | matches neither | none; paragraphs 4-8 sentences.
## E. If a writer with the student's habits imitated this paper
1. They would report M/SD and tests; this paper uses only rounded percentages and visual reading.
2. They would write "Thirty-one participants"; this paper uses numerals: "52 complete responses".
3. They would use past tense for findings; this paper uses present: "Most teams are balanced".
4. They would add Bonferroni and dz; this paper has no inferential statistics.
5. They would use "players" for participants; this paper uses "users".
6. They would include a related-work section; this paper folds prior work into two sentences.
7. They would add a limitations paragraph; this paper has none and relies on "somewhat", "likely".
8. They would write "ms"-style spaced units and decimals; this paper uses "seconds" and whole percentages.
## F. Register and word choice
- Academic vocabulary:
  - "Despite the importance of" - "Despite the importance of matchmaking"
  - "inferring" - "inferring player waiting times in queues"
  - "pit" - "pit 2 teams against each other"
  - "solicited" - "Users were solicited from the general student body"
  - "mirrored" - "Users mirrored the demographics of our University"
  - "evenly matched" - "most games are evenly matched"
  - "perceive" - "players perceive matches as being unbalanced"
  - "correlate" - "such measures correlate with balance"
  - "contrary to" - "This data is contrary to conventional wisdom"
  - "striking" - "Even more striking is that enjoyment"
  - "compatible" - "combining individuals into compatible teams"
  - "extensive" - "We conducted an extensive user study"
  - "depicts" - "Figure 2 depicts the time users spend"
  - "intentionally" - "intentionally place players on unbalanced teams"
  - "in effect" - "In effect, there is a tradeoff"
- Nominal style:
  - "the effectiveness of current matchmaking systems" [P1]
  - "the process of matching players of similar skill" [P3]
  - "time to compute the best team compositions" [P3]
  - "the match balance achieved" [P3]
  - "analysis of this objective data" [P12]
  - "the difference in rank for each player" [P17]
  - "game imbalance" [P19]
  - "user opinion of the imbalance of the game" [P19]
- Plain spots:
  - "Not too surprisingly, players find games considerably more enjoyable when they win" [P6]
  - "Contrast that to winning users that never found any games unenjoyable (1 or 2)." [P21]
  - "From the graph, there are more scores to the right" [P20]
- Verbs:
  - (a) study/authors: gathered, analyzed, conducted, collected, provides, presents, depicts, shows, suggests, asked. Typical: "We conducted an extensive user study"; "Figure 2 depicts the time users spend waiting"; "We collected 52 complete responses"; "This paper provides an in-depth analysis".
  - (b) data: shows, indicates, suggests, range, correlated, found, perceive, seeing, scoring, have. Typical: "Queue times generally range from 25 to 75 seconds"; "indicating generally users are more likely to see perceived imbalance"; "Enjoyment is even more heavily correlated with winning"; "players find games considerably more enjoyable".
- One-sentence fingerprint:
  1. "Matchmaking is the process of matching players of similar skill together in competitive online games." [P3]
  2. "The y-axis is the cumulative distribution and the x-axis is the imbalance." [P17]
  3. "From the graph, there are more scores to the right" [P20]
  4. "Contrast that to winning users that never found any games unenjoyable (1 or 2)." [P21]
  5. "Despite this, unbalanced games are often the most fun for players, as long as they are on the winning team." [P1]
