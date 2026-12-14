# Anatomy: Game Player Response Times versus Task Dexterity and Decision Complexity (C-Conf-2020_reaction-time)
## 1. Study type and thinking process
- Study type: user study (two Web-deployed studies; short 4-page CHI PLAY-style note; combined with a technical report for details)
- Research questions / goals (inferred; no numbered RQs): does self-rated gamer ability predict reaction time? Does it predict performance along (1) decision complexity (1, 2, 3 choices) and (2) dexterity (Fitts' law target size and distance)?
- Stated goal wording [P3]: "we are interested in how self-rated gamer ability predicts task performance along two dimension common to many computer games"
- Motivation chain:
  - Context: games are a huge entertainment market and gaming is claimed to improve rapid-response decisions [P2].
  - Prior evidence: gamers respond to visual stimuli faster than non-gamers [8]; own earlier work links self-rating to game-specific performance [10].
  - Gap: "What has not been explored" is how self-rating correlates with performance along different interaction dimensions [P3].
  - This paper: two user studies, one per dimension (decision complexity, dexterity).
  - Approach: Javascript tasks run in a browser; reaction time to color change, with 1-3 choice keys, and mouse clicks on circles of varying size and distance [P4].
  - Findings: small effect of self-rated skill (about 350 ms low vs 325 ms high), large effect of choices and of size/distance [P5].
  - Implication: weak skill effect, strong task-parameter effect; future work on more axes, finer skill questions, wider demographics [P30].
- Design decisions with justification:
  - Web/Javascript deployment | reach many users remotely | "two users studies deployed via Javascript through the Web" [P4]
  - Relative, not absolute, comparison | Web interface imprecise | "While absolute reaction times are difficult to assess through a Web interface, our intent is to compare the relative performance" [P8]
  - Random delay up to 3 s (decision) | pilot studies | "chosen based on pilot studies confirming this provides a sufficiently random interval" [P14]
  - Random delay 0-2 s (dexterity) | pilot studies | "(duration chosen based on pilot studies)" [P19]
  - Task builds on earlier app | prior work | "Based on previous studies that had users react to visual changes [12]" [P13]
  - Fitts' task design | prior work | "Based on principles in previous work [13]" [P20]
  - Combine skill ratings 1-2 and 4-5 into three groups | earlier paper did so | "Based on previous work [10], we combine users in skill groups 1-2 and skill groups 4-5" [P23]
  - Outlier removal at 1.5 x IQR | inattentive users | "users not paying attention results in unusually high response times" [P24]
  - Randomized task order for 3 tasks | not justified explicitly (implicit order control) [P17]
  - Mouse and full screen instruction | not justified; control of input device [P18]
  - alpha = 0.1 | no reason stated.
- User study details:
  - IVs: self-rated gamer skill (1-5, collapsed to low/medium/high; between-subjects); decision study: number of choices 1, 2, 3 (within); dexterity study: target size (2 sizes) and distance (random), summarized as Fitts' ID.
  - DVs: reaction/response time in ms (5 successful rounds per task); errors recorded for tasks 2 and 3 but not analyzed in the text. No QoE questionnaire beyond self-rated skill.
  - Within/between: choices within-subject; skill between-subject. Counterbalancing: "The presentation order for the 3 tasks is randomized." [P17]
  - N: 66 decision, 88 dexterity; "over 150" in abstract and conclusion; 20 of 770 points removed.
  - Recruitment: "campus mailing lists and the authors' online social networks (e.g., Facebook, Weibo)" [P12]; voluntary, IRB approved; no compensation stated.
  - Session length: not stated. Hardware: user's own computer, mouse, display size asked; full-screen pop-up instruction [P18].
  - Questionnaire: age, gender, self-rating as gamer, scale "1-low to 5-high" [P22]; display size in dexterity study.
  - Practice rounds: none stated; invalid early press forces redo. Exclusions: outliers only.
- Analysis actually performed and order: demographics table (Table 2, 3) -> pooled simple reaction time by skill (boxplot Fig 1, t tests Table 4, Cohen's d) -> decision complexity (Fig 2 with 90% CIs, t tests Table 5 with Bonferroni, Cohen's d) -> dexterity (scatter Fig 3, linear regression Table 6 with R2, ANOVA, post-hoc t tests Table 7, Fig 4).
- Claim scoping: results framed as "self-rated" skill; "Given the nature of the study" for outliers; "visual trend" phrasing; "owing to the large variance and fewer users"; future work notes narrow demographics; no limitations section.
## 2. Section-by-section move map
### Abstract - purpose: compress motivation, studies, findings in 4 sentences
[P1] context claim: "Game tasks commonly require dexterous actions..." | template: {Domain activity} commonly require {A} and {B}.
[P1] hypothesis-like claim: people who play may perform better | template: {Group} may perform better for {tasks} in comparison to {other group}.
[P1] paper statement: "This paper presents results from two user studies that evaluate..." | template: This paper presents results from {N} user studies that evaluate {relationship}.
[P1] headline result: "Analysis of data from over 150 users shows small effects of..." | template: Analysis of data from {over N} users shows {small} effects of {X}, but {substantial} effects of {Y}.
### 1 Introduction - purpose: motivate, state gap, preview design and results
[P2] context with citations: market size, benefits of gaming, own research | template: {Fact} [ref]. Moreover, {claim} has been shown to {benefit} [ref].
[P3] gap and aim: what has not been explored; two dimensions; how each is evaluated | template: What has not been explored is {gap}. In particular, we are interested in {question} along {N} dimensions: 1) {a} and 2) {b}.
[P4] approach: "We design and conduct two users studies" | template: We design and conduct {N} user studies deployed via {platform}. The {study A} has participants {do X}.
[P5] preview of results with numbers | template: Analysis of data from over {N} participants shows {result} - about {x} for {A} versus about {y} for {B}.
(no roadmap paragraph; no contribution list)
### 2 Related Work - purpose: define Fitts' law and cite applications (very short, 2 paragraphs)
[P6] definition of law with formula: "Fitts' law [4] describes the time (T) to select..." | template: {Law} [ref] describes {quantity} based on {variables}: {formula}, where {k} are constants.
[P7] breadth of application: conditions, devices, games | template: {Law} has been shown to be applicable to {range} (e.g., {ex} [ref]). {Law} has been applied to games, too, {citing}.
(Table 1 of typical reaction times, with caption paragraph, sits on page 1 near related work/intro)
### 3 Methodology - purpose: general procedure shared by both studies
[P8] study statement + hedge on absolute times + shared procedure | template: To assess {X}, we conduct {N} user studies. While {limitation}, our intent is to {relative aim}.
[P9-P11] numbered steps (1)-(3) | template: ({n}) Users {past-tense action}.
[P12] ethics and recruitment | template: Participation was voluntary and approved by the university IRB. Participants were solicited through {channels}.
### 3.1 Decision Complexity - purpose: describe task 1-3 apps
[P13] origin of app | template: Based on previous studies that {did X} [ref], we developed {app} similar to [ref], but with {extension}.
[P14] task 1 flow in present tense | template: For task 1, users click {button} to start the test. The box changes {from A to B} after {interval}.
[P15] task 2 by difference from task 1 | template: Task {n} is the same as task {m} except that {change}.
[P16] task 3 by difference | template: Task 3 is the same as task 2, but with {change}.
[P17] errors, data copy-paste, order | template: For tasks 2 and 3, mistakes are recorded, but users need to {complete}.
### 3.2 Task Dexterity - purpose: describe pure reaction app and Fitts app
[P18] questionnaire and pop-up instruction (sentence is a fragment-like run-on) | template: The demographic questionnaire asks for {X} and then {instruction}.
[P19] simple reaction app, past tense "developed" then present flow | template: We developed {app} that had users {do X}. Users click {button}, whereupon {event}.
[P20] Fitts app | template: Based on principles in previous work [ref], we developed another {app} where users {do X}.
### 4 Results - purpose: report sample and move into analyses
[P21] signpost with technical report pointer | template: This section analyzes the results (see our technical report [ref] for more details).
[P22] sample size and table pointer, scale definition | template: Our {study} had {N} participants. Table {n} summarizes {X}, with standard deviations in parentheses.
### 4.1 Reaction Time - purpose: pooled simple reaction-time analysis
[P23] data merge and grouping, with citation of earlier work | template: We combine the data from both tests and analyze {relationship}. Based on previous work [ref], we combine...
[P24] outlier rule and count | template: Given the nature of the study, {issue}. To account for this, we remove all outliers that are {rule}. In total, {n} points were removed (out of {N}).
(Fig 1, Table 4 discussed only in captions text; the body paragraph that reads Figure 1 is in caption block)
### 4.2 Decision Complexity - purpose: t tests across skill and choices
[P25] table reading plus verdict | template: T test results (alpha = {a}) are shown in Table {n}. The top half compares {A} and the bottom half compares {B}. From the table, {verdict}.
(Fig 2 read in caption block: "Each point is the response time averaged across all users...")
### 4.3 Dexterity - purpose: Fitts fit, regression, ANOVA, post-hoc
[P26] figure reading (starts mid-sentence in extraction: Fig 3 intro) | template: From the figure, there is a visual {trend}, in that {as X increases so does Y}. There is considerable variation, however, in that {...}.
[P27] regression | template: Since {law} states {linear}, we do a linear regression for each {group}. Table 6 shows {slope, intercept, R2}.
[P28] ANOVA and post-hoc | template: A {between-subjects ANOVA test ({sig})} for the {n} groups shows a significant effect of {X} on {Y} (F(df) = {F}, p = {p}).
### 5 Conclusion - purpose: restate studies and results, then future work (no separate discussion or limitations)
[P29] recap | template: This paper presents results from {N} user studies evaluating {X} along {n} dimensions: {a}, in the form of {...}, and {b}, in the form of {...}.
[P29] result recap | template: Analysis of results from over {N} participants shows {small} effects of {X}, but {moderate} effects on {Y}.
[P30] future work (4 sentences) | template: Future work includes {A}. {B} can also be assessed through {C}. {Studies} could also include {D}. Future work could also analyze why {E}.
## 3. Signature phrasing
### section openers
- "This section analyzes the results (see our technical report [1] for more details)." [P21]
- "To assess gamer reaction times for tasks with different decision complexities and task dexterity difficulties, we conduct two different user studies." [P8]
- "Computer games are the world’s most popular form of entertainment, with global sales increasing at an annual rate of 10% or more [15]." [P2]
- "This paper presents results from two users studies evaluating the reaction times versus self-rated gamer skill along two dimensions" [P29]
### paragraph openers
- "What has not been explored is how self-rating of gamer ability correlates with performance along different dimensions of interaction during play." [P3]
- "We design and conduct two users studies deployed via Javascript through the Web." [P4]
- "Task 2 is the same as task 1 except that instead of 1 choice, the user has 2." [P15]
- "Future work includes exploring more axes for decision complexity, as is the case for many games." [P30]
- "Based on previous studies that had users react to visual changes [12], we developed a Javascript application similar to [6]" [P13]
### transitions
- "There is considerable variation, however, in that response times vary even for the same ID score." [P26]
- "This is to be expected given the natural variation in reaction times, demonstrated above." [P26]
- "Moreover, the impacts of gaming are not only fiscal" [P2]
- "However, post-hoc pairwise tests in Table 4 show the differences are not statistically significant" [Fig 1 caption text]
- "Since Fitts’ law states there is a linear relationship between response time and ID, we do a linear regression for each skill group." [P27]
### introducing figures and tables
- "Table 2 summarizes the main demographics, with standard deviations in parentheses." [P22]
- "Table 6 shows the line fit slope, y-intercept, and R2." [P27]
- "Figure 1 depicts a boxplot of the reaction times." [caption block]
- "Figure 3 shows a scatter plot of the response time versus Fitts’ Index of Difficulty (ID) [4, 13]." [caption block]
- "Table 3 shows the breakdown of self-rated gamer ability for each user study" [caption block]
- "The top half of the table compares self-rated skill groups and the bottom half compares decision task groups." [P25]
### reporting results and numbers
- "Our decision complexity user study had 66 participants and our task dexterity study had 88 participants." [P22]
- "In total, 20 points were removed (out of 770)." [P24]
- "Adding a second choice increases response times by about 50% over a single choice reaction time test" [P5]
- "about a 350 milliseconds reaction time mean for low skill players versus about 325 milliseconds for high skill players" [P5]
- "Fitts’ law explains about 12% of the variation in response time overall" [P27]
- "From the figure, there is a visual upward trend, left to right" [P26]
- "Each point is the response time averaged across all users for a given skill group and task, shown with a 90% confidence interval." [caption block]
### statistical reporting
- "A between-subjects ANOVA test (0.1 significance) for the 3 skill groups shows a significant effect" [P28]
- "(F(2, 83) = 3.39, p = 0.038)" [P28]
- "T test results (α = 0.1) are shown in Table 5." [P25]
- "The last column is the effect size (Cohen’s d)." [P25]
- "significant for each pair, even using a Bonferroni correction, with large effect sizes" [P25]
- "we remove all outliers that are higher than 1.5 × IQR" [P24]
- "differences in skill group are not statistically significant although the effect sizes are medium" [P25]
### describing the game/system
- "The box changes color from white to green after a random time interval of up to 3 seconds" [P14]
- "When the box changes to green, the user must press the Z key as quickly as possible." [P14]
- "The time from the color change until the Z is pressed is recorded as the reaction time." [P14]
- "a circle of one of two sizes appears a random distance from the center of the screen" [P20]
- "the responses are displayed on the screen so participants can copy and paste the response data into our survey" [P19]
### describing procedure, participants, hardware
- "Participation was voluntary and approved by the university Institutional Review Board (IRB)." [P12]
- "Participants were solicited through campus mailing lists and the authors’ online social networks (e.g., Facebook, Weibo)." [P12]
- "(1) Users answered demographic questions: age, gender, and self-rating as a gamer." [P9]
- "“Gamer” is a self-rating from 1-low to 5-high." [P22]
- "a pop-up window that instructs the user to use a mouse and play in full-screen mode" [P18]
### citing prior work
- "Our own research has shown self-rating of gamer ability correlates with performance for some game-specific tasks [10]." [P2]
- "fast-paced gaming has been shown to improve rapid-response decision making [5]" [P2]
- "Fitts’ law has been applied to games, too, assessing game controllers [9] and first person shooters [11]." [P7]
- "Fitts’ law has been shown to be applicable to a variety of conditions (e.g., underwater [7])" [P7]
### hedging and limiting
- "While absolute reaction times are difficult to assess through a Web interface, our intent is to compare the relative performance" [P8]
- "owing to the large variance and fewer users in this group" [P28]
- "elite gamers are probably close to that, if perhaps slightly slower" [Table 1 caption text]
- "Visually, it is difficult to discern differences in response times for the different skills groups." [P26]
- "People that play games may perform better for basic reaction and decision making tasks" [P1]
### limitations
- (no limitations section) nearest: "Users studies could also include a wider range of demographics (e.g., age)" [P30]
- "Given the nature of the study, users not paying attention results in unusually high response times." [P24]
### future work
- "Future work could also analyze why the observed relationships between self-rated gamer skill and response times occur." [P30]
- "Gamer skill can also be assessed through multiple questions, differentiating skills for different types of games" [P30]
### conclusion closers
- "Analysis of results from over 150 participants shows small effects of self-rated gamer skill on reaction time" [P29]
- "to more broadly apply to the gamer population at large" [P30]
### abstract sentences
- "Game tasks commonly require dexterous actions and varying amounts of decision-making." [P1]
- "This paper presents results from two user studies that evaluate the relationship between self-rated gamer ability and reaction time" [P1]
- "Analysis of data from over 150 users shows small effects of self-rated gamer ability on task" [P1]
## 4. Figures and tables
Table 1 | Intro/Related (page 1) | table | typical reaction times by group (athletes 150 ms, good 250, average 300, non-gamers 350) | fragment, final period: "Table 1: Summary of typical reaction times." | "Table 1 summarizes findings from previous work on reaction times for gamers [2, 3, 5, 8, 14, 16, 18, 20]." | text-adjacent to first reference
Table 2 | 4 Results | table | demographics with SDs in parentheses | fragment, period: "Table 2: Demographic summary." | "Table 2 summarizes the main demographics, with standard deviations in parentheses." | right after the reference paragraph
Table 3 | 4 Results | table | skill ratings 1-5 counts per study, mean and SD last columns | fragment, no final period: "Table 3: Breakdown of self-rated skill" | "Table 3 shows the breakdown of self-rated gamer ability for each user study" | near first reference
Figure 1 | 4.1 | boxplot | x skill group, y reaction time, box quartiles, line median, x mean | fragment, period: "Figure 1: Reaction time versus skill group." | "Figure 1 depicts a boxplot of the reaction times." | before Table 4
Table 4 | 4.1 | table | pairwise t tests of skill groups, Cohen's d | "Table 4: T test for Reaction Time task." (period) | "post-hoc pairwise tests in Table 4 show the differences are not statistically significant" | after Fig 1
Figure 2 | 4.2 | point plot with 90% CIs | x response time, y skill, colors and shapes for three tasks | "Figure 2: Average response time for decision tasks." | "The three decision tasks are indicated by different colors and shapes." | before Table 5
Table 5 | 4.2 | table | t tests: skill pairs top half, task pairs bottom half, Cohen's d last column | "Table 5: T test for decision complexity tasks." | "T test results (α = 0.1) are shown in Table 5." | on same page as first reference
Figure 3 | 4.3 | scatter | x Fitts ID, y response time, shape/color by skill group | "Figure 3: Response time versus ID score." | "Figure 3 shows a scatter plot of the response time versus Fitts’ Index of Difficulty (ID)" | at start of subsection
Figure 4 | 4.3 | point plot with 90% CIs | x self-rated skill, y response time | "Figure 4: Average response time for dexterity task." | "Each data point is the average response time for all users in that category shown with a 90% confidence interval." | after ANOVA text area
Table 6 | 4.3 | table | linear fit slope, y-intercept, R2 per skill group plus combined | "Table 6: Linear regression for dexterity task." | "Table 6 shows the line fit slope, y-intercept, and R2." | adjacent
Table 7 | 4.3 | table | post-hoc t tests for dexterity | "Table 7: T test for dexterity task." | "Post-hoc t test results (α = 0.1) are shown in Table 7." | adjacent
Pattern: figure/table captions are short fragments with colon, title-case first word only, mostly ending with a period (Table 3 lacks one); the figure-reading text is a separate paragraph (in the extraction, listed under captions) that defines axes, encoding, then "From the figure, ..." trend, then "However, ..." caveat.
## 5. Numbers, units and statistics conventions
- Units: "350 milliseconds" and "325 milliseconds" spelled out in prose [P5]; "ms" appears only in the Table 1 caption text ("about 150 ms"). Time interval: "up to 3 seconds", "between 0 and 2 seconds".
- Small counts as digits even at sentence start of items: "1, 2 or 3 choices", "5 times", "3 skill groups"; participants as digits: "66 participants", "88 participants".
- Approximation words: "about 50%", "approximately doubles", "about 12%", "over 150".
- Percent as "10% or more", "90% confidence interval"; no space.
- Means with SD: "with standard deviations in parentheses" (table cells); CIs: "shown with a 90% confidence interval".
- Test format: "T test results (α = 0.1)"; "(F(2, 83) = 3.39, p = 0.038)"; p to three decimals, no leading zero issue (0.038).
- Significance level stated as alpha 0.1 for tests and "0.1 significance" for ANOVA; Bonferroni noted: "even using a Bonferroni correction".
- Effect size: Cohen's d in last column; verbal labels "medium", "large", "moderate" ("The effect sizes are moderate.").
- Regression: slope, y-intercept, R2 in a table; "explains about 12% of the variation".
- Outliers: "1.5 × IQR"; "20 points were removed (out of 770)".
- Significance wording: "statistically significant", "not statistically different", "significant effect".
## 6. Notable absences
- No numbered research questions, hypotheses, or contribution bullet list.
- No roadmap sentence in the introduction.
- No separate discussion, implications, or limitations section; hedges are inline.
- No participant compensation, session length, or practice rounds stated.
- No exact descriptive means in the prose for most groups (only approximate 350 vs 325 ms in the intro).
- No error-rate analysis though mistakes were recorded.
- No QoE ratings, no open-ended responses.
- No citation of statistical software; no p values for t tests in prose.
- No first-person "I"; no "in this section we" roadmap.
- No acknowledgements of multiple-comparison alpha rationale for alpha = 0.1.
## 7. The 12 most specific rules
1. Open the abstract with a domain claim sentence ("Game tasks commonly require ..."), then a hedged "may perform better" sentence, then "This paper presents results from two user studies that evaluate ...".
2. Number the study dimensions inline as "1) ... and 2) ..." and reuse the same dimension names in abstract, introduction, and conclusion.
3. Frame the gap as "What has not been explored is ..." and follow with "In particular, we are interested in ...".
4. Describe tasks in present tense ("users click the “Ready” button"), later tasks by difference: "Task 2 is the same as task 1 except that ...".
5. Cite earlier work for every design basis with "Based on previous work [n], we ...", and justify intervals with "chosen based on pilot studies".
6. Spell out "milliseconds" in headline prose with "about" ("about 350 milliseconds ... versus about 325 milliseconds").
7. Report sample counts as digits in a plain sentence: "Our ... study had 66 participants and our ... study had 88 participants."
8. Introduce every table with "Table N summarizes/shows ..." and every figure with "Figure N depicts/shows ...", then define axes, encoding, and CI level.
9. Read each figure with "From the figure, there is a visual ... trend" followed by "However, ..." about overlap or variation.
10. Report tests as "T test results (α = 0.1) are shown in Table N." with Cohen's d in the last column, Bonferroni noted, ANOVA inline as "(F(2, 83) = 3.39, p = 0.038)".
11. Use "users" for participants in methods and results, "players" and "participants" only in the introduction and abstract summaries.
12. End with a two-paragraph conclusion: recap that repeats "This paper presents results from ..." and "shows small effects ... but moderate effects", then four short future-work sentences starting "Future work includes ...", "can also be assessed", "could also include", "Future work could also analyze why".
