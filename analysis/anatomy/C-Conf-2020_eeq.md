# Anatomy: The Exergame Enjoyment Questionnaire (EEQ): An Instrument for Measuring Exergame Enjoyment (C-Conf-2020_eeq)
## 1. Study type and thinking process
- Study type: measurement study (instrument development and validation) combined with a small user study (focus groups plus a testing study with two exergames). HICSS conference paper, work in progress.
- Research questions / goals (inferred; none stated as numbered RQs):
  - RQ1 (inferred): Can a questionnaire combining game-element items (GEQ, IEQ) and physical-activity items (PACES) measure exergame enjoyment?
  - RQ2 (inferred): Do EEQ scores agree with what players say in free-form discussion (validation by coded agreement)?
  - RQ3 (inferred): Is Just Dance Now more enjoyable than Pokemon Go by EEQ score?
  - Stated goal: "While our primary goal was to synthesize and validate an exergame questionnaire" [P10]
- Motivation chain:
  - Context: "Physical inactivity is on the rise" [P2]; exergames could "possibly mitigate inactivity due to sedentary lifestyles" [P3].
  - Problem: player attrition ("95% of all new game players stop playing within 3 months") [P4].
  - Theory link: enjoyment predicts physical activity, supported by Social Cognitive Theory (SCT) [P4].
  - Gap: "there is no existing questionnaire that specifically measures user enjoyment of exergames" [P6]; GEQ/IEQ miss physical activity, PACES misses game elements.
  - This paper: synthesize and validate the 20-item EEQ [P7-P8]; fits CMS measure-development stages (conceptualization, specification, testing) [P7].
  - Approach: select exergames (80 -> 14 -> 2), synthesize items, refine in focus groups, test with 38 players, code discussion transcripts against Likert answers [P10-P55].
  - Findings: 85 percent agreement; JDN about 8 points higher than Pokemon Go but t-test not conclusive [P1, P60-P63].
  - Implications: EEQ as ground-truth label for the Cypress recommender [P5]; future item reduction and reliability/validity tests [P68].
- Design decisions with stated justification:
  - Build EEQ from existing questionnaires plus original items | existing tools cover only games or only exercise | "do not measure user enjoyment of physical activity within video games" [P6]
  - Exclude non-free, buggy, low-activity, unpopular games | keep representative, popular exergames | "exergames that were not free, buggy or required only minimal physical activity were excluded" [P10]
  - Choose Just Dance Now | contrasting activity, appeals to women | "Since prior work had found that female gamers were more likely to enjoy dancing games [23] we included Just Dance Now." [P35]
  - Choose Pokemon Go | popular, easy recruiting | "Since walking games are popular, we included Pokemon Go." [P35]
  - Require games easy to learn in an hour | enable large samples | "first-time exergamers can learn and test it within an hour" [P32]
  - Run focus groups before testing | remove ambiguous items | "eliminate ambiguous wording and remove questions that subjects were not able to understand" [P47]
  - New account per Pokemon Go participant | equal experience | "players were required to start each game from a new account" [P58]
  - Limit walking area / require 10 Pokestops | ensure movement, Wi-Fi | "required to visit 10 Pokestops in order to ensure that players actually moved" [P51]
  - Randomize item order, negative wording on 7 items | avoid thoughtless answering | "so users are less likely to answer without thinking about their responses" [Table 2 caption]
  - Validate via coded transcripts | external check on Likert answers | "categorized (coded) as either agreeing with their Likert scale response on the EEQ, disagreeing or no evidence found" [P55]
- User study details:
  - IVs: exergame (Pokemon Go vs Just Dance Now); for JDN, solo vs paired play (post hoc); sub-groups by prior exergame experience and weekly exercise (pre-questionnaire).
  - DVs: EEQ total (20 items, 1-5 Likert, total out of 100, min 20); per-category mean (immersion, intrinsically rewarding activity, control, exercise); per-question agreement percentage between Likert answer and coded discussion.
  - Design: focus-group phase (N = 54), then separate testing phase (23 JDN, 15 Pokemon Go); between-group in practice; "overall sample size of 38 players" [P65]; counterbalancing not described; each game "approximately thirty minutes" [P55].
  - Recruitment: college students aged 18-22 (WPI); compensation not reported; session at most one hour [P50].
  - Hardware: Android smartphone per participant; large screen for JDN instructions [P50].
  - Questionnaire: pre-questionnaire (demographics, exergaming experience, weekly exercise); 20-item EEQ, 1-5 scale "Strongly Agree" to "Strongly Disagree" [P49]; seven focus-group prompts [P54].
  - Practice rounds: none stated; exclusions: none stated; IRB-approved.
- Analysis actually performed and order: (1) game selection funnel (80 -> 14 -> 2); (2) item synthesis by source; (3) focus-group revisions (methodology and questionnaire); (4) agreement percentage per question, mean 85%; (5) Pokemon Go score range/mean with histogram and CDF; (6) JDN same; (7) game comparison by category means plus an unreported t-test; (8) correlation with weekly exercise (R = 0.0007); (9) post hoc solo vs paired JDN; (10) sample size reflection.
- Claim scoping and hedging: heavy hedging on the game comparison ("a t-test suggests that EEQ scores from more subjects are needed"), explicit sample size caveats ("a total sample size of 60 players or more ... would have allowed for more robust conclusions"), speculative explanations marked "might be because" / "It is possible that". Validation claim made firmly ("effectively validating the EEQ") but conclusion calls it "a work in progress". No generalization beyond two games stated, apart from the aim of "versatility".

## 2. Section-by-section move map
### Abstract - purpose: whole paper in one paragraph (about 11 sentences, one block)
- [P1] Context-problem-gap-contribution-method-result: opens on inactivity, then exergames, attrition, SCT claim, gap, EEQ, sources, refinement, validation, games, 85 percent, JDN vs Pokemon Go with hedge | template: {Social problem} is on the rise. {Technology} provide {benefit}. However, {issue}. We created and validated {artifact}, a {n}-item {type} for {purpose}.
### 1 Introduction (unnumbered; P2-P8, under abstract tag) - purpose: motivate, define, state gap, state contribution
- [P2] Problem statement with citations: inactivity among young adults and health risks | template: {Problem} is on the rise, especially among {group} [n] who {behavior}.
- [P3] Define exergame, give two examples | template: {Term} is {definition}. Examples include {Game} [n], which {does}, and {Game} [n], which requires {action}.
- [P4] Attrition problem, evidence, definition of enjoyment, SCT support | template: However, {issue}. Prior work found that {stat} [n]. Hence, we assert that {claim}. We define {term} as "{definition}".
- [P5] Envisioned use (Cypress recommender) | template: We envision using {artifact} as {role} for {system} that {does} [n]. Creating {artifact} is a necessary first step.
- [P6] Gap statement | template: Unfortunately, to the best of our knowledge, there is no existing {thing} that specifically measures {X}. {Existing A} evaluate {Y} but do not measure {Z}.
- [P7] Paper statement and framework mapping (CMS stages, Figure 1) | template: In this paper, we describe {activities} of {artifact}. The work covers {stages} proposed by {body} [n] (Figure 1).
- [P8] Contribution summary and result teaser; items sourced; no new Immersion items | template: {Artifact} combines {A} with {B}. We also synthesized original questions that {purpose}. We did not create any new questions for {category}.
### Related work (unnumbered; P9) - purpose: one-paragraph survey and positioning
- [P9] Compressed survey in one paragraph, present perfect passive, ends with positioning | template: In prior work, {X have been proposed} to measure either {A} or {B}, but not both. {Instrument} [n] {is the most widely used} [n]. As {gap}, in this paper, we synthesize {artifact}.
### 3.1 Exergame Selection Process - purpose: justify game choice
- [P10] Goals and funnel narrative with Figure 2, Table 1 | template: While our primary goal was {X}, we also wanted {Y}. An initial search of {sources} yielded {n} {items} that we then {verbs}. Next, {excluded}. Finally, {culled}.
- [P11-P26] Table 1 rows extracted as paragraphs (game name plus description fragment) | template: {Game} {one-line description}.
- [P27] Bridge to criteria | template: From this list of {n}, we selected {k} by applying {m} selection criteria that captured {attributes}. Each of these criteria is now expounded upon.
### 3.1.1 Exergame Selection Criteria - purpose: list criteria a-f
- [P28] Lead-in with self-citation | template: Drawing upon on previous experience [n], we selected exergames based on:
- [P29-P34] Lettered criteria, each: label, Since/In order to rationale, example | template: {Label}: {Since/In order to} {reason}, {requirement}. For instance, {example}.
### 3.1.2 Exergames Selected for Evaluation - purpose: name the two games and why
- [P35] Selection result and rationale | template: After applying our {criteria}, we selected {A} and {B}. These games were considered to be {qualities}. Since {prior finding}, we included {A}.
- [P36] Game description Pokemon Go plus reason chosen | template: {Game} [n] is a {genre} in which players {action} to {goal}. We chose {Game} due to {reason}.
- [P37] Game description Just Dance Now (labelled "a)" twice) | template: {Game} [n] is a game in which a player {does} while {following}. 
- [P38] Why selected | template: {Game} was selected because, in addition to its popularity, it provided {X}.
### 3.2 EEQ Synthesis - purpose: how items were built
- [P39] Source instruments and categories | template: An initial draft of {artifact} was generated by selecting {A} from {X} and {B} from {Y} [n].
- [P40] Category definitions with quoted definition | template: {Term} is defined as "{quote}" [n]. {Term} relates to {definition}.
- [P41] Original questions and adaptation | template: We also synthesized original questions that attempt to test for {X}. For {category}, we adapted questions from {sources} and did not create any new questions.
- [P42-P46] Item lists by category, source letter in parentheses (I, O, P) | template: {n}. I felt {X}. ({source letter})
### 3.3 Focus Groups to Refine EEQ - purpose: refinement procedure
- [P47-P48] Five numbered steps and iteration to saturation | template: As part of {process}, IRB-approved focus groups were conducted to {purpose}. Each procedure involved {k} steps: 1) {..}, 2) {..}. Details now follow.
### 3.3.1 Pre-Questionnaire - purpose: pre-measures and scoring
- [P49] What was asked, why, EEQ scale, scoring | template: Each subject responded to {X} before {Y}. The {X} was administered in order to {purpose}. For example, {use}.
### 3.3.2 Game Testing Procedures - purpose: concrete session protocol
- [P50] Session length, hardware, objectives | template: Each {session} lasted for at most {duration}. Each participant was given {device}.
- [P51] Pokemon Go protocol, Figure 4 | template: While {players were not restricted}, they were limited to {area}. Figure 4 shows {object} given to subjects.
- [P52] Just Dance Now protocol, Figure 5 | template: {n} players danced to each song side by side in {place} while {display}. A proctor observed that {check}.
### 3.3.3 Focus Group Questions - purpose: discussion prompts
- [P53] Purpose of discussion | template: The last part of {X} was a discussion with participants about {Y}. At this point, the goal was to {goal}.
- [P54] Numbered question list in one paragraph | template: 1. {Question}? 2. {Question}?
### 3.4 EEQ Testing - purpose: testing study and coding procedure
- [P55] Goal, study, coding process | template: The goal of {X} was to generate quantitative evidence whether or not {Y}. In an IRB-approved study, {group} played {games} ... after which they filled out {instrument}.
### 3.5 Analysis of EEQ Scores for Both Exergames - purpose: what will be analyzed
- [P56] Preview of analysis | template: The scores generated from {X} provided ground truth on {Y}. We analyzed {data}, discovering {insight}.
### 4.1 Focus Groups to Refine EEQ (results) - purpose: who took part, what changed
- [P57] Participant counts | template: {Number-word} ({pct}) females and {n} males ({pct}), all {description}, participated in {study}.
- [P58] Methodology Revisions (run-in label) | template: For {game}, to avoid {problem}, {change}. We also discovered that {finding}.
- [P59] Questionnaire Revisions | template: Based on {source}, we also {reworded/substituted/removed} ...
### 4.2 EEQ Testing - purpose: validation result
- [P60] Sample and 85 percent agreement, Figure 6 | template: {n} new participants were recruited and participated in {study}. Figure 6 shows {X}. An average (mean) of {n} percent ... effectively validating {artifact}.
### 4.3.1 Pokemon Go Enjoyment Score Analysis
- [P61] Range, mean, Figures 7-8 | template: The resultant enjoyment scores ... had a range from {a} to {b} for {game} (with a minimum possible score of {c} and a maximum ...). The average ... was about {m}. Figure 7 shows ... and Figure 8 shows ...
### 4.3.2 Just Dance Now Enjoyment Score Analysis
- [P62] Parallel structure to P61 with Figures 9-10 | template: ... ranged from {a} to {b} for {game}. The mean ... was about {m}. Figure 9 provides ..., and Figure 10 displays ...
### 4.3.3 Comparison of EEQ Scores for both games (discussion folded into results)
- [P63] Main comparison, speculation, hedged t-test, correlation | template: Overall, based on {measure}, participants found {A} more {adj} than {B}, depicted by {evidence} as shown in Figure 11. The lower {score} might be because {reason}.
- [P64] Qualitative consistency of top scorers | template: Not only did {X}, but {Y} seemed consistent with {Z}. For that reason, {claim}. Unfortunately, there is no obvious correlation between {A} and {B}.
- [P65] Sample size reflection and prior-experience confound | template: The overall sample size of {n} is, in general, a reasonable ... However, when split ..., {n} or more would have allowed {benefit}.
- [P66] Post hoc solo vs paired JDN | template: The average ... for players who {X} was {a}. The average ... for players who {Y} was {b}. The evidence suggests that ..., however, these sample sizes are low.
### Conclusion (unnumbered; P67-P68)
- [P67] Summary: problem, gap, artifact, sources, result, value | template: We synthesized and validated {artifact}, a novel instrument for measuring {X}. {Artifact} combines {A}, {B}, and {n} original questions.
- [P68] Limits and future work, recommender link | template: Although the results presented here are promising, they are a work in progress - future work of {tasks} are needed.
### Notes - Abstract text is repeated nearly verbatim in P2-P8 and P67 (the abstract paragraph sentences recur in intro and conclusion). The extraction numbers Table 1 rows and item lists as paragraphs.

## 3. Signature phrasing (verbatim)
### section openers
- "Physical inactivity is on the rise." [P1]
- "Exergames provide a new type of exercise that can be appealing to young people and possibly mitigate sedentary lifestyles." [P1]
- "Each testing session began with 30 minutes of gameplay that followed specific instructions, after which the EEQ was administered." [P50]
- "The last part of the focus group was a discussion with participants about their exergaming experience." [P53]
- "The goal of testing the EEQ was to generate quantitative evidence whether or not the EEQ yielded reliable data" [P55]
### paragraph openers
- "However, consistent use and player attrition are issues with most forms of electronic gaming." [P4]
- "Unfortunately, to the best of our knowledge, there is no existing questionnaire that specifically measures user enjoyment of exergames." [P6]
- "In prior work, questionnaires have been proposed to measure either exercise enjoyment or game enjoyment, but not both." [P9]
- "Drawing upon on previous experience [23], we selected exergames based on:" [P28]
- "Overall, based on EEQ scores, participants found Just Dance Now more enjoyable than Pokemon Go" [P63]
### transitions
- "Hence, we assert that monitoring and increasing exergame enjoyment will increase player compliance." [P4]
- "Thus, our work focuses on measuring and increasing exergame enjoyment in order to increase exercise compliance." [P4]
- "Next, exergames that were not free, buggy or required only minimal physical activity were excluded." [P10]
- "Finally, unpopular games (few ratings or reviews) and those without significant gamification (e.g. step counters) were culled." [P10]
- "Furthermore, the top two highest scoring participants also happened to play alone" [P66]
- "Moreover, we also wanted to demonstrate the versatility as a measure of exergame compliance" [P35]
### introducing figures/tables
- "This elimination process (shown in Figure 2) yielded fourteen exergames, listed in Table 1." [P10]
- "Figure 4 shows the instruction sheet (with map) given to subjects." [P51]
- "Figure 6 shows the agreement percentage per question on the EEQ (data for Pokemon Go and Just Dance Now combined)." [P60]
- "Figure 7 shows the distribution of enjoyment scores for all 15 Pokemon Go subjects" [P61]
- "Figure 9 provides the distribution of enjoyment scores from all 23 participants, and Figure 10 displays the cumulative distribution of their scores." [P62]
### reporting results and numbers
- "The average enjoyment score was about 67." [P61]
- "The mean enjoyment score was about 75." [P62]
- "An average (mean) of 85 percent of coded responses agreed with the subjects’ statements in focus group discussions, effectively validating the EEQ." [P60]
- "The average enjoyment score for players who played Just Dance Now alone was 0.79." [P66]
- "Subjects reported exercising an average of about 6 hours weekly." [P57]
### statistical reporting
- "We found almost no correlation between exergame enjoyment and participants’ level of exercise per week (R = 0.0007)." [P63]
- "However, a t-test suggests that EEQ scores from more subjects are needed in order to conclude" [P63]
- "had a range from 54 to 78 for Pokemon Go (with a minimum possible score of 20 and a maximum possible score of 100)" [P61]
### describing the game/system
- "An exergame is a video game that also provides the game player with some physical activity." [P3]
- "Just Dance Now players dance while holding their smartphone in one hand, which tracks their movements via its motion sensors." [P37]
- "We define exergame enjoyment as “A feeling of pleasure that results from playing a videogame that provides physical activity”." [P4]
### describing procedure/participants/hardware
- "Each participant was given an Android smartphone to play each game" [P50]
- "Thirty-eight (58%) females and 16 males (42%), all college students between the ages of 18-22, participated in the focus groups." [P57]
- "Multiple focus groups were carried out, iteratively refining the EEQ until a stable version was realized (saturation)." [P48]
- "A proctor observed that players were reasonably active throughout the testing period." [P52]
### citing prior work
- "Prior work found that 95% of all new game players stop playing within 3 months, and 85% of new players stop after one day [24]." [P4]
- "Enjoyment of physical activity has been found to be an important determinant of physical activity levels especially in young people [1]." [P4]
- "The Immersive Experience Questionnaire (IEQ) [15] and Game Experience Questionnaire (GEQ) [14, 16] are the most widely used" [P9]
### hedging/limiting
- "The lower EEQ score might be because several Pokemon Go players complained about having technical issues" [P63]
- "It is possible that they enjoyed the game less because they had already played it" [P65]
- "It is unclear if enjoyment and number of players are strongly related." [P66]
### limitations
- "The overall sample size of 38 players is, in general, a reasonable sample size for statistical significance." [P65]
- "these sample sizes are low with fewer than ten players playing solo" [P66]
- "Unfortunately, there is no obvious correlation between the medium- or low-scoring participants and the joy that they expressed afterwards." [P64]
### future work
- "Although the results presented here are promising, they are a work in progress" [P68]
- "future work of item reduction and scale evaluation (including dimensionality, tests of reliability and tests of validity) are needed" [P68]
- "We are also exploring using the EEQ as a basis for an exergame recommender system [26]." [P68]
### conclusion closers
- "The EEQ can be a valuable tool for quantitatively assessing player enjoyment of exergames" [P67]
- "Players EEQ scores for Just Dance Now were on average 8 points higher (slightly more enjoyment) than Pokemon Go" [P67]
### abstract sentences
- "However, no questionnaires exist to measure player enjoyment of exergames, limiting the ability to monitor and improve exergame use." [P1]
- "We created and validated the Exergame Enjoyment Questionnaire (EEQ), a new 20-item questionnaire for measuring how much players enjoyed an exergame." [P1]
- "Subjects generally enjoyed Just Dance Now more (8 points higher EEQ scores on average) than Pokemon Go." [P1]
- "For testing, the Pokemon Go and Just Dance Now exergames were selected." [P1]

## 4. Figures and tables
- Figure 1 | Intro (after P7) | process diagram (5 phases of measure development, CMS) | boxes in sequence | long caption: title phrase then added sentences about EEQ use, no clear break, final period | "(Figure 1)" in P7 | placed right after first reference.
- Table 1 | 3.1 | table of 14 exergames, name and description | rows of text | "Top 14 Exergames Selected", noun phrase, no final period | "listed in Table 1" [P10] | after first reference.
- Figure 2 | 3.1 | funnel/elimination diagram | counts per stage | "Exergame Elimination Process", noun phrase, no period | "(shown in Figure 2)" [P10] | same paragraph.
- Table 2 | 3.2 | table of 20 items by category with source letter | category groups, item, source G/I/P/O | very long caption of 5 sentences, includes scale and negative-item numbers | "Table 2 summarizes the twenty questions" appears in caption itself; items repeated in P42-P46 | text-only reference weak.
- Figure 3 | 3.2 | screenshot of final questionnaire | full-width image | "Final EEQ Presented to Subjects after Randomization of Question Order", title case, no period | referenced in Table 2 caption | no body text reference.
- Figure 4 | 3.3.2 | map and instruction sheet | image | "Map and Pokemon Go Instruction Sheet given to Subjects" | "Figure 4 shows the instruction sheet (with map) given to subjects." [P51] | after.
- Figure 5 | 3.3.2 | photo of participants | image | "Participants Playing Just Dance Now" | "(Figure 5)" [P52] | after.
- Figure 6 | 4.2 | bar chart sorted by agreement percentage per question | x: question, y: agreement % | "Agreement Percentage per Question Sorted by Agreement Percentage (greatest to least)", title case, no period | "Figure 6 shows the agreement percentage per question on the EEQ" [P60] | after.
- Figure 7 | 4.3.1 | histogram of scores, Pokemon Go | score bins vs count | "Enjoyment Score Distribution for Pokémon Go" | "Figure 7 shows the distribution of enjoyment scores" [P61] | after.
- Figure 8 | 4.3.1 | CDF Pokemon Go | score vs cumulative probability | "Cumulative Distribution of Enjoyment Scores for Pokémon Go" | "Figure 8 shows the cumulative probability of the enjoyment scores" [P61] | same sentence.
- Figure 9 | 4.3.2 | histogram, Just Dance Now | as Fig 7 | "Enjoyment Score Distribution for Just Dance Now" | "Figure 9 provides the distribution" [P62].
- Figure 10 | 4.3.2 | CDF, Just Dance Now | as Fig 8 | "Cumulative Distribution of Enjoyment Score for Just Dance Now" (singular "Score") | "Figure 10 displays the cumulative distribution of their scores." [P62].
- Figure 11 | 4.3.3 | grouped bar of category mean scores for both games | x: category, bars: game | "Comparison between Mean Score for each Category of EEQ Questions for Both Games" | "as shown in Figure 11" [P63] | after, mid-sentence.
- Caption style summary: mostly title-case noun phrases, 4-13 words, no final period; two captions (Fig 1, Table 2) are long multi-sentence.

## 5. Numbers, units and statistics conventions
- Units: "30 minutes" and "thirty minutes" both used; "half mile radius" spelled; "6 hours weekly"; "85 percent" in prose and "85%" and "~85%" also used; "18-22" hyphenated range; "54 to 78" with words.
- Number words: "Thirty-eight (58%)", "fourteen exergames", "Twenty-three new participants"; digits used for 15 and 16 and 38.
- Means: "The average enjoyment score was about 67."; "The mean enjoyment score was about 75."; "An average (mean) of 85 percent". No SDs, no CIs reported.
- Score scale given inline: "(with a minimum possible score of 20 and a maximum possible score of 100)".
- Decimal scores on 0-1 scale in P66 ("0.73", "0.79") inconsistent with 20-100 scale elsewhere.
- Tests: "a t-test suggests that EEQ scores from more subjects are needed" with no t, df, or p; correlation "(R = 0.0007)".
- Effect sizes: none. Significance wording: "statistical significance" discussed only in terms of sample size.
- Percent arithmetic error: "Thirty-eight (58%) females and 16 males (42%)" does not sum.
- Differences stated as "8 points higher" and "slightly more enjoyment".
- Citation numbering: bracketed numbers, e.g. "[24]", "[14, 16]".

## 6. Notable absences (things this paper never does)
- No numbered research questions or contribution bullet list; no roadmap sentence.
- No related work section heading; no discussion or limitations heading.
- No SDs, CIs, t statistic, df, p-values, or effect sizes.
- No reliability statistics (Cronbach alpha), factor analysis; stated as future work.
- No compensation, practice round, counterbalancing or exclusion statements.
- No first-person "our" results framing beyond "our instrument" in abstract; no "we found" for most numbers (uses "The average ... was").
- No figure-reading beyond describing content (no "as can be seen"); no axes explained.
- No threats-to-validity section.
- No Oxford-comma consistency; often omits it ("walking, running, and dancing" uses it, "approach, goal achievement and competition" omits).

## 7. The 12 most specific rules an imitator must follow
1. Open abstract and introduction with a short declarative societal claim ("Physical inactivity is on the rise.") then the technology and its benefit.
2. Insert a defining sentence ("An exergame is a video game that also provides...") followed by "Examples include X [n], which ... and Y [n], which ...".
3. State the gap with "Unfortunately, to the best of our knowledge, there is no existing ..." and explain what each existing instrument misses.
4. Use "we assert" / "we envision" for claims and plans, "Hence"/"Thus" to link motivation to focus.
5. Describe selection as a funnel: "yielded a list of N ... Next, ... Finally, ..." with counts and a table of results.
6. Give each design criterion a lettered item: label, colon, "Since/In order to" rationale, optional "For instance".
7. Write procedure in past passive with numbered steps in running prose ("1) Sign informed consent form, 2) ...").
8. Report scores as "The average enjoyment score was about N" with range stated first and scale min/max in parentheses; no SD.
9. Bring figures in with "Figure N shows/provides/displays the {description} for {game}" and place the figure just after.
10. Use title-case noun-phrase captions without final periods for plain figures.
11. Hedge comparisons: "a t-test suggests that ... more subjects are needed", "might be because", "It is possible that", "It is unclear if".
12. Close with a summary paragraph repeating the abstract, then "Although the results presented here are promising, they are a work in progress" and list future work with "are needed".
