# Anatomy: Exerwalls - an Exercise Alternative to Paywalls in Mobile Games (C-Conf-2016_exerwall)
## 1. Study type and thinking process
- Study type: system/implementation + user study + survey (a three-part design: online survey, original game built for the purpose, one-week field study). Student MQP-style project written up as a conference paper.
- Research questions / goals: no numbered RQs. Stated goals (verbatim): "The goal is to encourage physical activity, which is often reduced by playing games, while mitigating player frustration with paywalls." [P1]. Inferred RQs: (1) How do gamers feel about paywalls and an exercise option? (2) When offered wait or walk, which do players pick? (3) Does a forced walk option produce more steps than a forced wait? (4) Do daily steps rise over the week?
- Motivation chain:
  - Context: physical inactivity is a health risk and youth have sedentary "online" lifestyles [P2].
  - Context: mobile games are a roughly $30 billion market and 79% of revenue is from free-to-play games with paywalls [P3].
  - Problem: paywalls are "largely disliked by gamers" and may hinder growth [P4]; they also do nothing for exercise [P95].
  - Gap/idea: bitwalking and Pokemon Go show walking can be rewarded, so add an exercise choice to the paywall [P2, P5].
  - This paper: proposes "exerwalls" as "a new kind of paywall" [P5], tested via survey (56 respondents), custom game Laser Planets, 21-user one-week study [P6-P7].
  - Approach: focus-group-informed original game; random assignment of wall type (wait, walk, choice); pedometer steps via Google Fit [P79-P80].
  - Findings: choices split about equally between walk and wait; forced-walk walls produce more steps; slight upward step trend (+102 steps/day) [P86-P94].
  - Implications: walk and wait "could be interchangeable for developers" [P98]; exerwalls could reduce frustration and keep players [P5].
- Design decisions with their stated justification:
  - Build an original game | full control over wall placement and logging, and engaging enough not to bias results | "Last but not least, we needed a game that was engaging enough so as not to skew a paywall user study" [P40]
  - Android with Libgdx | prior expertise; abstracts OpenGL | "Based on our prior development expertise, we developed on the Android operating system using Libgdx" [P41]
  - Procedural art, minimalist 2D, space theme | fits generation, broad option set | "Procedural content generation was used to algorithmically generate the art assets." [P41]
  - Focus group before final build | decide which features and where to put walls | "final development was informed by focus group testing with game enthusiasts" [P43]
  - Rate features by importance and ease | pick what to implement | "items that were high in at least one of the columns were targeted for our final game implementation" [P68]
  - No real payment in study | isolate exercise vs wait | "We did not allow a player to actually pay through any wall" [P78]
  - Walls tuned by pilot | 300 steps/20 min fuel, 150 steps/10 min heal | "Pilot studies were used to tune the paywalls to 300 steps and 20 minutes for fuel" [P79]
  - Random assignment among wait, walk, choice | compare forced options and free choice | "users were randomly given one of three outcomes: wait, walk or a choice between wait or walk" [P79]
  - Incentives: raffle plus leaderboard prize | recruitment/engagement | "Incentives included a raffle for two $25 Amazon gift cards" [P81]
  - 20-minute analysis window | longest wait | "The time window of 20 minutes is used since that is the longest patience-wall waiting time." (Fig. 18 text)
- User study details:
  - Survey (Section 4): online Qualtrics, WPI mailing lists; N = 56 valid (93% college students, 7% staff); 68% male, 28% female, 4% unspecified; ages 18-51, median 20. Questions: willingness to spend, paywall experience, how long willing to wait or walk at cost X. No compensation stated.
  - Field study: N = 21 WPI students (5 female, 16 male; ages 18-31, median 21; Engineering or CS); a little over one week in April 2016; own or Android phones (APK install); pre-survey (demographics, exercise, Android use, IRB consent), tutorial, post-survey; asked to play at least once a day.
  - IVs: wall type (wait-only, walk-only, choice); wall location (fuel, heal); day of study. DVs: choice made (walk/wait), steps in 20 min after wall, daily steps, sessions per day, session length. Within-subject (each user saw all wall types, random). No counterbalancing named; random assignment per encounter. No practice rounds beyond a "brief tutorial". No exclusions stated. No QoE questionnaire items reported in the paper (post-survey in the full report); future work wants "user satisfaction / quality of experience" [P101].
  - Hardware: Android phones, built-in pedometer, Google Fit History API step count every 2 minutes [P80]. Central database logs open/close and wall options.
- Analysis actually performed: descriptives (totals, mean, median), mean with SEM bars, CDFs, least-squares trend line (slope +102 steps/day), bar chart of mean steps in 20 minutes by wall case. No inferential test is reported, although the intro says "significantly more" [P7]. Order of results: aggregate data -> sessions per day (Fig 13) -> steps per day (Fig 14) -> choice share (Fig 15) -> individual choices CDF (Fig 16) -> daily trend (Fig 17) -> steps after wall by case (Fig 18).
- How claims are scoped, generalized and hedged: heavy use of "suggests", "may", "potentially", "tended to"; "Although not definitive, this suggests the exerwall may have encouraged users to exercise more." [P94]. Conclusions framed as "have the potential to". Small N and short duration are named only in future work.
## 2. Section-by-section move map
### Abstract - purpose: one-paragraph summary (about 6 sentences)
[P1] problem+survey: defines paywall, says survey found frustration | template: Many {platform} games implement {term}, {definition}.
[P1] proposal: alternative named | template: As an alternative to {X}, we propose {Y} where {definition}.
[P1] goal: states goal | template: The goal is to {aim}, while {mitigating problem}.
[P1] method+result: built game, week-long evaluation with approximate N | template: We designed and developed {system} to evaluate {idea}; our {duration} evaluation with over {N} players shows that {claim}.
### 1 Introduction - purpose: motivate health problem, market, propose exerwalls, preview method and results
[P2] health context: inactivity risks with citations, youth sedentary, belief statement, prior examples | template: We believe that {approach} could {benefit}.
[P3] market context: market size, free-to-play share, micro-transactions, paywall definition, Figure 1 | template: Figure 1 is a screenshot of such a paywall, in this case from the game {Game}.
[P4] problem: paywalls disliked, growth argument | template: While {benefit}, {problem}.
[P5] proposal: exerwall defined, benefits to players and developers | template: Motivated by {X}, we propose {Y} as a new kind of {Z} where, in addition to {A}, a player also has {B}.
[P6] approach: survey then game, focus group | template: In this paper, in order to better understand {X}, we conducted {Y}.
[P7] user study and findings preview with N | template: Analysis of the data shows that when given a choice, players chose to {A} and {B} equally often.
[P8] roadmap: one sentence, semicolon-joined, Section numbers | template: The rest of this paper is organized as follows: Section {n} {verb} {content}; ...
### 2 Background (heading lost; roadmap says Section 2) - purpose: define paywalls, taxonomy, commercial examples
[P9] section opener: single-sentence paragraph | template: This section defines {X} and provides examples from {source}.
[P10] definition and taxonomy lead-in citing Doe 2015 | template: {Term} are {definition}.
[P11-P13, P15] numbered taxonomy: classic, patience, pressure, ad walls, each defined in 2-3 sentences | template: {n}. {Name}. The {name} {verb} players {action}.
[P16] market evidence: games using paywalls, 1.35% pay, Game of War revenue | template: In {year}, the game made {amount} through the use of paywalls [Cite].
[P17-P18] case studies: Candy Crush, Hearthstone classed by wall type | template: {Game} utilizes {wall type}, {explanation} - a {wall type}.
### 3 Methodology - purpose: list of steps (list items partly lost in extraction)
[P19] lead-in to numbered list | template: In order to evaluate {X} as a possible alternative to {Y}, we deployed the following methodology:
[P20] list item 2: develop game | template: Develop {game}, a mobile game with {feature}, suitable for a user study
### 4 Survey and results - purpose: survey method then results (headed "Results" in extraction)
[P21] method: online survey scope | template: In order to assess {X}, we conducted an online survey.
[P22-P25] bulleted survey questions with footnote to full list | template: • How likely are you to {action}?
[P26] tool and distribution: Qualtrics, WPI lists | template: The survey questions were coded into an online format using {tool} and distributed to {list}.
[P27] respondent demographics: N, %, ages | template: Valid survey responses were received from {N} subjects - {x}% {group} and {y}% {group}.
[P28-P29] findings: activity and gaming habits with percents | template: Respondents reported {descriptor}, with {x}% {behavior}.
[P32-P36] Table 1 values and interpretation of willingness to walk | template: Most players who would not {A} would {B} to {C}, suggesting {amounts}.
[P39] Figure 3 reading: axes, points, SEM, trend, so-what for vendors | template: Game vendors seeking to {goal} may use this information to {use}.
### 5 Laser Planets game - purpose: justify and describe the custom game
[P40] why build: three needs | template: In order to {assess}, we developed {game}, an original mobile game to allow full control over its implementation.
[P41] technology | template: Based on our prior development expertise, we developed on {platform} using {tool}.
[P43-P58] focus group method: recruits, refreshments, topic list, duration | template: At the start of the focus group session, {X} was presented, followed by {Y}.
[P67-P68] Table 2: rating scale and which features adopted | template: Table 2 shows the results, where the "{col}" column refers to {meaning}.
[P69-P77] game tour: run-in bold-label paragraphs (Home planet, Exploration, Laser Battle, Shop, Manage planets, Boss battle) each pointing to a screenshot | template: {Label}. {Description}, shown in Figure {n}.
### 6 User Study - purpose: wall placement, procedure, logging, then results
[P78-P79] wall design, locations, tuning, random outcomes | template: Pilot studies were used to tune the {X} to {value}.
[P80] logging infrastructure | template: User game session statistics were gathered via a centralized database.
[P81-P84] recruitment, incentives, pre/post surveys, daily play instruction, pointer to full report | template: Users first filled out {X}. Then, participants {Y}.
[P85] Aggregate Data: participants, totals, medians, means | template: {N} students from {school} participated in the user study.
[P86] choice share: Fig 15 | template: Figure 15 depicts the percentage of time (the y-axis) users made the choice (the x-axis).
[P90] individual choices: Fig 16 CDF | template: To examine {X}, Figure {n} depicts {chart}.
[P93] daily steps trend: Fig 17 | template: From the graph, there is {observation} - the slope is {+n} steps/day - suggesting {claim}.
[P94] Fig 18 conclusion hedge | template: Although not definitive, this suggests {claim}.
### 7 Conclusions - purpose: recap in four paragraphs
[P95] restate problem and proposal | template: We propose {X} as an alternative to {Y}.
[P96] survey recap with fractions | template: We conducted a survey to assess {X}.
[P97] game and study recap | template: We developed {system}, {description}, to evaluate {X}.
[P98] findings and implication | template: Analysis of the data shows {X} have the potential to {Y}.
### Future Work (separate section) - purpose: next studies
[P99] hinge sentence | template: While our research shows that {X}, there is room for future research.
[P100-P103] four directions: larger and longer studies, more walls and satisfaction/QoE, effect on in-app purchases, other genres | template: Future research could explore {X} to assess {Y}.
## 3. Signature phrasing (verbatim, with [P#])
Section openers
- "This section defines paywalls and provides examples from commercial games." [P9]
- "The rest of this paper is organized as follows: Section 2 provides some background on paywalls, particularly for mobile games;" [P8]
- "In order to evaluate exerwalls as a possible alternative to patience-walls, we deployed the following methodology:" [P19]
- "While our research shows that exerwalls have potential to be replacements for waiting done with typical paywalls, there is room for future research." [P99]
Paragraph openers
- "While effective at generating revenue, paywalls are largely disliked by gamers" [P4]
- "In this paper, in order to better understand gamer dispositions towards paywalls, we conducted a survey of 50 students." [P6]
- "Based on our prior development expertise, we developed on the Android operating system using Libgdx" [P41]
- "After an initial prototype implementation, final development was informed by focus group testing with game enthusiasts." [P43]
- "Users first filled out a pre-survey on demographics, exercise habits, Android phone use and an Institute Review Board (IRB) consent." [P82]
Transitions
- "Moreover, the added physical activity may keep players invested in the game" [P5]
- "In fact, the benefits of exerwalls may also help to retain more players" [P5]
- "Additionally, when players encountered a “walk” wall (with no choice to wait), they walked significantly more" [P7]
- "Last but not least, we needed a game that was engaging enough so as not to skew a paywall user study" [P40]
- "Finally, while we have evaluated exerwalls within Laser Planets, our original mobile game" [P103]
Introducing figures/tables
- "Figure 1 is a screenshot of such a paywall, in this case from the game Dungeon Keeper" [P3]
- "Figure 4 depicts the start screen where a player can randomize the pictured planet" [P70]
- "Both mini-games are shown in Figure 7." [P72]
- "Table 2 shows the results, where the “Imp.” column refers to the importance to players" [P67]
- "Figure 15 depicts the percentage of time (the y-axis) users made the choice (the x-axis)." [P86]
- "Figure 13 depicts a cumulative distribution function (CDF) of the mean number of game sessions users played Laser Planets per day." [caption block]
Reporting results and numbers
- "Seventy percent of respondents use mobile phones for gaming." [P29]
- "Users walked a total of 374,772 steps, for a mean of 4997 steps per person per day" [P85]
- "Twenty-one students from WPI participated in the user study." [P85]
- "From the graph, the median user was engaged, playing about 9 sessions per day (the mean is 12.9)." [caption block]
- "From the graph, there is considerable variation in the mean values, but a noticeable upward trend" [P93]
- "From the graph, the percentages for each choice are similar." [P86]
Statistical reporting
- "Each point is the mean response with the bars showing the standard error of the mean." [P39]
- "The dashed line is a trend line, the least squares line fit of the mean values." [P93]
- "the slope is +102 steps/day" [P93]
- "In general, there is a logarithmic progression with the time players are willing to walk with the increase in paywall cost." [P39]
Describing the game/system
- "The player seeks to build a team with the strongest planets for galactic domination." [P69]
- "Players explore by flying to different stars selected on the explore screen, shown in Figure 5." [P71]
- "In the shop, shown in Figure 8, players use crystals to purchase unique hats" [P74]
Procedure/participants/hardware
- "The user study lasted for a little over one week in April, 2016." [P81]
- "Google Fit was used to record step count, which was retrieved by the History API" [P80]
- "Attendance was encouraged by providing refreshments (pizza)." [P43]
- "We did not allow a player to actually pay through any wall" [P78]
Citing prior work
- "Paywalls are an in-game mechanism to restrict content from players until they have paid for it with money, time, or effort." [P10]
- "Modern paywalls can be broken down into four categories [Doe, 2015]:" [P10]
- "In fact, only 1.35% of players spend any money on mobile games" [P16]
Hedging/limiting
- "Although not definitive, this suggests the exerwall may have encouraged users to exercise more." [P94]
- "This suggests that the new exercise option (in our" [P86, sentence cut by page break]
- "but does indicate some users may still overwhelmingly choose a wait option" [P90]
Limitations
- (no limitations section) implicit only: "Additional studies with larger numbers of users across a broader set of demographics and longer periods of time can help" [P100]
Future work
- "Future research could explore the number and variety of exerwalls to assess the impact of placement and duration of exercise." [P101]
- "Developers will want to explore the effects of exerwalls on in-app purchases." [P102]
Conclusion closers
- "We propose exerwalls as an alternative to traditional paywalls." [P95]
- "We also saw an modest overall increase in the average daily step count among all users in our study." [P98]
Abstract sentences
- "We designed and developed a mobile game called Laser Planets to evaluate the viability of exerwalls" [P1]
- "Our week-long evaluation with over 20 players shows that exerwalls can be successful" [P1]
- "While potentially effective at generating revenue, our survey results of over 50 people found that paywalls can frustrate players" [P1]
## 4. Figures and tables
- Table 1 | Survey results | small two-column summary table (OVERALL, GAMERS rows with percentages) | label with percentages | caption "Summary of Survey Results" noun phrase, no period | "Table 1 summarizes the survey results." | after reference (placed in text flow)
- Fig 1 | Introduction | screenshot of Dungeon Keeper paywall | none | caption "Paywall example (Dungeon Keeper, Mythic Entertainment, 2013)." plus a sentence "Player can either pay or wait..." final period | "Figure 1 is a screenshot of such a paywall" | right after first mention
- Fig 2 | Survey | scatter with SEM bars, log-log axes, dashed diagonal; x = wait minutes, y = walk minutes | fragment-sentence caption "Amount of time player is willing to walk ... instead of waiting ..." with final period | "Figure 2 depicts in more detail the length of time players would walk" | after Table 1 text
- Fig 3 | Survey | scatter with SEM bars; x = cost in dollars, y = walk minutes | same style "...instead of paying to continue playing." | "Figure 3 depicts the amount of time players would walk" | after Fig 2
- Fig 4-12 | Game / user study | screenshots (home planet, explore, select planet, laser battle, shop, manage, boss, leaderboard, paywall popup) | none | imperative fragments "Choose home planet." "Shop for items." final period, 2-4 words | "Figure 4 depicts the start screen"; "Both mini-games are shown in Figure 7." | adjacent to the prose describing each screen
- Table 2 | Game design | feature clusters with Imp. and Ease ratings (L/M/H) and notes | none | "Focus Group Feedback" no period | "Table 2 shows the results" | after text
- Fig 13 | Results | CDF of mean sessions per user per day | x = sessions/day, y = cumulative | "Cumulative distribution function (CDF) of mean game sessions per day for all users." | "Figure 13 depicts a cumulative distribution function (CDF)" | follows Aggregate Data
- Fig 14 | Results | CDF of mean steps per day | "Cumulative distribution function (CDF) of mean steps per day for all users." | "Figure 14 depicts a CDF of the mean number of steps users took per day." | placed with Fig 13
- Fig 15 | Results | bar chart of choice share (walk vs wait) | x = choice, y = percent | "User paywall choice selection." | "Figure 15 depicts the percentage of time (the y-axis) users made the choice (the x-axis)." | after reference
- Fig 16 | Results | CDF with two trendlines, one per choice | x = times chosen | "User paywall choice selection." (same text as Fig 15) | "Figure 16 depicts a CDF of the user choices" | after
- Fig 17 | Results | line/points of mean steps per day with SEM bars and least-squares dashed line | x = day, y = mean steps | "Average steps per day averaged over all users." | "Figure 17 shows the trend in the mean number of steps" | after
- Fig 18 | Results | bar chart of mean steps in 20 minutes by four wall cases, dashed line for overall mean | "Average steps taken by all users given wall options." | "Figure 18 shows the combined analysis of the paywall presented and/or chosen" | last figure
- Note: Fig 6 and 12 also appear with a descriptive sentence preceding the caption in the extraction (screen-shot narration).
## 5. Numbers, units and statistics conventions
- Units spelled out: "minutes", "hours", "steps", "dollars"; "steps/day" once; "$25", "$30 billion"; "10,000 steps per day". Time "3 minutes and 38 seconds"; "78 hours, 38 minutes, and 5 seconds" (Oxford comma).
- Numerals for counts above ten; spelled at sentence start: "Seventy percent", "Twenty-one students", "Sixtyeight percent" (extraction), "Fifty-one percent". Percent sign inside sentence otherwise: "68% are extremely unlikely".
- Thousands comma for large numbers ("374,772") but not for four digits ("1289", "4997", "5391").
- Approximations in prose: "over 20 players", "about half of the recommended 10,000 steps", "About 3/4ths", "1/3 of the waiting time".
- Means and medians stated in words: "a mean of 4997 steps per person per day and a median of 5391"; "(the mean is 12.9)". No SD, no CI, no "M = ..." format.
- Error: "bars showing the standard error of the mean" is the only dispersion.
- Tests: none reported (no t, F, p, dz, Bonferroni); "significantly" appears once in the introduction without a test [P7].
- Slope given as "+102 steps/day" with explicit sign.
- Significance wording: "suggests", "noticeable upward trend", "modest overall increase".
## 6. Notable absences (things this paper never does)
- No inferential statistics, p-values, effect sizes, SDs or confidence intervals.
- No numbered research questions, hypotheses or contribution list.
- No limitations section; small N and one-week duration are only implied in future work.
- No related-work section on exergames (background is on paywalls only); few exergame citations.
- No QoE or enjoyment questionnaire results in the paper (deferred to the full report).
- No discussion section separate from results; implications appear inside results sentences and in conclusions.
- No participant compensation beyond raffle, no counterbalancing, no exclusion criteria.
- No formulas, no appendices, no acknowledgments in the extracted text.
- Almost no first-person "we" in results (results are impersonal: "From the graph").
- No tables of statistics; numbers live in prose and one summary table.
## 7. The 12 most specific rules an imitator must follow
1. Open the paper with the health or industry context, then state "We propose {neologism} as a new kind of {X}" with the new term coined and defined inside its own sentence.
2. Define every coined or technical term inline with "whereby", "which means", or a dash, in the same sentence it first appears.
3. Use "players" for the game audience, "users" and "participants" for the study sample, "students" for the recruited group; write "s/he" and "his/her".
4. End the introduction with a one-sentence roadmap, semicolon-joined, with "Section N verb ..." clauses.
5. Introduce each figure with "Figure N depicts {what}", then give axes ("The horizontal axis is ... the vertical axis is ..."), then "Each point is the mean ... with the bars showing the standard error of the mean."
6. Read each figure with a sentence starting "From the graph," and close with "suggesting" or "This suggests".
7. Report descriptives only as totals, means and medians in prose (e.g., "a mean of 4997 steps per person per day and a median of 5391"); do not report SDs or tests.
8. Spell out numbers at sentence start ("Seventy percent of respondents ...") and use percent signs mid-sentence.
9. Write captions as short fragments with a final period ("Choose home planet.", "Shop for items.") and use noun phrases without period for tables.
10. Describe a game by run-in bold labels per mechanic ("Exploration.", "Shop.", "Boss battle.") each followed by a screenshot reference.
11. Hedge claims with "may", "suggests", "potentially", "Although not definitive,"; avoid "prove" or "show conclusively".
12. Finish with a Conclusions section that recaps each study in one paragraph ("We conducted ..."), then a separate Future Work section whose paragraphs use "Future research could explore" and "would be instructive".
