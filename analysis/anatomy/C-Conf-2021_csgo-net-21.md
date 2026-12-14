# Anatomy: The Effects of Network Latency on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-net-21)
## 1. Study type and thinking process
- Study type: user study (controlled lab experiment, objective logs plus subjective survey); QoMEX 2021 conference paper, six sections, about 5-6 pages.
- Research questions / goals (inferred; no numbered RQs): (1) How much do small reductions in network latency (25-150 ms) improve performance (accuracy, score) of experienced CS:GO players? (2) How do those reductions change QoE ratings? (3) Does the game's latency compensation (time warp) help? Stated gap: "how much small reductions in network latency benefit competitive players is not known." [P1]
- Motivation chain:
  - Context: games and esports are huge (10% annual sales growth, $25 million prize pools, 300 million viewers by 2023) [P2].
  - Problem: network latency hurts responsiveness and consistency; competitive gamers try to reduce it, "faster is better" folk wisdom [P3].
  - Gap: prior work uses non-expert gamers, high-end latencies (above 150 ms), or custom partial games [P4].
  - "This paper": a user study of experienced FPS players on a full commercial game (CS:GO) at low-end latency (25-150 ms) [P5].
  - Approach: screened players (100+ hours), four added latencies x latency compensation on/off, deathmatch vs 20 bots, AK-47 only [P5, P14-P15].
  - Findings: -100 ms gives about +2 percent accuracy, +2 points/min, +0.7 QoE on a 5-point scale; compensation helps significantly [P6].
  - Implications: informs gamers about connections; motivates developers to devise latency mitigation [P40].
- Design decisions with stated justification:
  - Dedicated LAN lab, high-refresh monitor, gaming mouse | minimize local system latency | "so as to minimize local system latency" [P11]
  - Measure base latency with 1000 frame/s camera, 10 times | know the fixed base lag | "yielding an average base latency of 24.6 milliseconds" [P11]
  - Lowest condition 25 ms, no 0 ms | 0 ms is LAN only | "such a condition is only for LAN games, not a typical network game" [P12]
  - Death match free-for-all, no teams | isolate individual tactics | "the focus of this study is on the effects of network latency on individual player tactics" [P14]
  - Bot difficulty 3 of 4; 3.5 minute rounds | not stated beyond setting | "The bot difficulty level was set to 3 (hard) out of 4." [P14]
  - AK-47 only, unlimited ammo | most popular rifle, control weapon variation | "the most popular automatic rifle" [P15]
  - Map Mirage | maximize combat time | "To maximize combat time compared to wandering" [P16]
  - Scripts on client skip lobbies | users go straight to play | "bypassing normal game lobbies and weapon selection phases" [P18]
  - Practice round without latency, not analyzed | familiarity | "to get familiar with the map and game mode" [P22]
  - Recruit with screener, 100+ hours | expert pool | "to ensure appropriate CS:GO experience (at least 100 hours)" [P26]
  - Bonferroni correction for t tests | multiple comparisons | "with a Bonferroni correction" [P31]
- User study details:
  - IVs: added network latency (25, 50, 100, 150 ms; within) x latency compensation (on/off; within). 8 conditions.
  - DVs: performance = weapon accuracy (percent), score (2xkills+assists per minute); QoE = nine 5-point Likert questions per round; also a 10-trial reaction-time test and demographics.
  - Design: within-subjects; order "randomly shuffled" [P22]; no named counterbalancing scheme. Each user 8 rounds of 3.5 min (about 10+ hours total gameplay across users) [P41].
  - N = 25 qualified from 128 initial responses [P28]; all male, ages 17-29; recruited by University email lists; screener; $10 Amazon gift card.
  - Hardware: Alienware PCs, i7-4790K, 16 GB RAM; 24.5" Lenovo 1920x1080 240 Hz; G502 mouse; client Ubuntu 20.04, server Windows 10; wired Apple airpods; Clumsy used to add latency symmetrically on uplink and downlink.
  - Questionnaire: nine questions, discrete 5-point Likert, after each round (abbreviated in Table II); questions 3, 5, 8 reverse-coded for analysis [P33].
  - Practice: one round, no added latency, not analyzed. Exclusions: none stated beyond screening. IRB approved; COVID masks and sanitizing [P19].
- Analysis performed and order: demographics (Table III, boxplots Figs 2-4) -> accuracy and score vs latency with linear regression on means (Figs 5-6) -> effect size via Cohen's d and Bonferroni-corrected t tests (Table IV) -> latency compensation on vs off regressions (Figs 7-8, Table V) -> QoE per-question regressions (Table VI) -> overall QoE (Fig 9) with one-way ANOVA.
- Claim scoping: results framed as "take-aways" with slope-style rules of thumb ("a decrease in network latency by 100 ms improves accuracy by an average of about 2 percent"). Nonsignificance hedged: "this is likely due to the sample size and player variation" [P31]. Limits: individual play only, male-only sample, one weapon, bots not humans [P36-P39]. The claim for bots is generalized with "should be similar" [P39].
## 2. Section-by-section move map
### Abstract - one-paragraph summary
[P1] Context+gap: esports gamers want low latency; benefit of small reductions unknown | template: {Group}, and {broader group}, want {X} to {goal} - ... But {question} is not known.
[P1] Study statement: "This paper presents results from a 25-person user study that evaluates ..." | template: This paper presents results from a {N}-person user study that evaluates {IV} on {population}.
[P1] Findings: "Analysis of the results shows pronounced benefits ..." | template: Analysis of the results shows {effect} for even small {change}, with {secondary measure} following suit.
[P1] Extra finding: latency compensation helps | template: {Technique} - {gloss} - significantly improves {DV} and {DV}.
### I Introduction - motivate, state gap, preview results
[P2] Context with statistics: sales, prize pools, viewers | template: {Topic} are one of the world's most popular ... with {stat} [n].
[P3] Problem: latency impacts responsiveness; conventional wisdom vs unknown | template: However, despite the conventional wisdom that "{folk claim}", the degree to which {X} is not well-known.
[P4] Prior work and gap: studies of games, FPS, then custom games; "In general, there have been few studies of ..." | template: There have been studies on {A} [refs], especially {B} [refs] owing to {reason}. However, such studies often {limit}.
[P5] This paper: user study, screening, 25 participants, conditions | template: This paper presents the results from a user study that measures the impact of {IV} on {population}.
[P6] Headline results plus roadmap in one paragraph | template: Analysis of the results shows {change} results in {effect}. The rest of this paper is organized as follows: Section II ...; Section III ...
### II Related Work - situate and contrast
[P7] Game as research platform, with player-motivation and match-summary work | template: {Author} [n] finds {finding}. {Author} et al. [n] use {X} ...
[P8] Latency and FPS, then other genres; closing contrast with this paper | template: For {topic}, {Author} et al. [n] estimate {X}. ... While beneficial, these works typically studied {limit} than those in our paper.
[P9] Latency compensation work; contrast "they do not necessarily fit competitive player performance" | template: While such works are helpful in understanding {X}, they do not necessarily fit {our focus}.
### III Methodology - testbed, game config, procedure
[P10] Overview sentence: configured, added, recruited, measured | template: To investigate {question}, we configured {system}, added {manipulation}, recruited {people}, and measured {DVs}.
[P11] Hardware and base latency measurement; Figure 1 | template: Our user study was conducted in {setting} using {architecture} shown in Figure 1.
[P12] Latency manipulation and worked example | template: The total network latency added to the client was one of {levels}. ... For example, {example}.
[P13] Verification of latency: ping logs | template: The network latency observed by these ping values closely matches the intended added latency ({percent} within {x}).
[P14] Game mode, bots, difficulty | template: While {full context}, the focus of this study is on {X}. As such, {choice} was chosen.
[P15] Weapon and Table I | template: Players were equipped with only one weapon at a time - {weapon} ({justification}), with specifications as in Table I.
[P16] Map | template: To maximize {X}, the {property} map "{name}" was used.
[P17] Latency compensation techniques explained | template: {Game} includes a server configuration option for {technique} [n]. With {technique}, the server {does}.
[P18] Scripted launch | template: The settings were pre-configured at the server with the experiment controlled by scripts - this meant {consequence}.
[P19] IRB and COVID precautions | template: The IRB-approved user study was conducted during {context}, so {measures}.
[P20] Proctor | template: A user study proctor was available for {purpose}.
[P21] Reaction-time test | template: Users first did {test}. In the test, users {task}, doing this {n} times.
[P22] Practice and rounds, random order | template: Users played a practice round ... This data was not analyzed. Users then played ... randomly shuffled.
[P23] Post-round survey and Table II | template: After each round, users filled out a subjective survey consisting of {n} questions on {scale}.
[P24-P25] Procedural steps: next round; final demographics questionnaire | template: After completing {step}, {next step}.
[P26] Recruitment, screening, compensation | template: Study participants were solicited via {channel}. ... Users were rewarded with {reward}.
### IV Analysis - results
[P27] Section roadmap with subsection pointers | template: This section first summarizes {A} (Section IV-A), then {B} (Section IV-B) ...
### IV-A Demographics
[P28] Participant counts and Table III; self-ratings; gender note | template: {N} users were screened ... out of {M} initial responses. Table III summarizes the participant demographics.
[P29] Boxplot figures introduced, read, and tied to outside benchmark | template: Figures 2, 3 and 4 depict boxplot distributions for {A}, {B} and {C}, respectively.
### IV-B Player Performance
[P30] Accuracy and Score subheads (run-in "1) Accuracy:"): axis description, worked example, regression, take-away | template: Figure {n} depicts {DV} versus {IV} ... As a take-away, a decrease in {IV} by {x} improves {DV} by {y}.
[P31] Effect size: definition, test, thresholds, Table IV, interpretation | template: An effect size provides a measure of the magnitude of difference - in our case, {X}.
### IV-C Latency Compensation
[P32] Figures 7-8 and Table V; "take-aways" as numbered list in sentence | template: As take-aways, 1) {a}, 2) {b}, and 3) {c}.
### IV-D Quality of Experience
[P33] QoE measure, reverse coding, Table VI | template: From the table, {finding} - {fit statement}, with R2 values from {a} to {b}.
[P34] One-sentence exception paragraph | template: All values are statistically significant except for question {n} ({label}).
[P35] Overall QoE, Figure 9, ANOVA, take-away | template: A one-way between subjects ANOVA shows a significant effect of {IV} on {DV} at the 0.05 significance level.
### V Limitations - own the scope
[P36] Individual-only focus, then caveat | template: Our user study intentionally focuses on {X}. However, as noted in Section III, {fact}.
[P37] Male-only sample | template: As noted in Section IV-A, our study is skewed towards {group}. While this may reflect {reason}, the results may not be indicative of {other}.
[P38] Single weapon | template: Our study intentionally isolated {X} to a single {Y} only ... whereas players typically can choose ...
[P39] Bots vs humans; mitigated | template: Most {games} use only {A} and not {B}, as in our study. However, the relative effects should be similar since {reason}.
### VI Conclusions - restate, summarize, future work
[P40] Restate problem, implications | template: Many gamers seek {X}, but how much {Y} is not well-known.
[P41] Study recap with numbers | template: We study the effects of {IV} on {population}. We setup a testbed for {game} ... with {n} levels.
[P42] Results recap with numbers | template: Specifically, {DV} at {a} is about {x}% higher than at {b}.
[P43] Future work as one "may investigate" sentence plus extensions | template: Future work may investigate {A}, including {B}, {C}, and {D}.
## 3. Signature phrasing (verbatim)
Section openers
- "To investigate how network latency affects competitive First-Person Shooter (FPS) players, we configured a client-server system" [P10]
- "This section first summarizes participant demographics (Section IV-A), then the effects of network latency" [P27]
- "Our user study intentionally focuses on the effects of latency on individual player performance." [P36]
- "Many gamers seek faster network connections, but how much low-end network latencies benefit competitive players is not well-known." [P40]
- "Counter-strike Global Offensive's (CS:GO) [17] is frequently used in computer game research." [P7]
Paragraph openers
- "Network latency between a player's computer and the server managing the game state can impact the responsiveness" [P3]
- "In order to test the effects of network latencies, additional latency was added equally to the server uplink" [P12]
- "While CS:GO matches often include team strategy, the focus of this study is on" [P14]
- "After each round, users filled out a subjective survey" [P23]
- "For network latency and FPS games, Armitage et al. [9] estimate" [P8]
Transitions
- "Thus, the user always experiences 24.6 milliseconds of base system latency from the client computer" [P12]
- "As such, a death match free-for-all game mode (no teams) was chosen." [P14]
- "In addition, this same latency reduction results in an improvement in the quality of experience" [P6]
- "However, such studies often evaluate non-expert gamers or high-end latencies" [P4]
- "From the table and figures, there is an observable benefit to using latency compensation" [P32]
Introducing figures/tables
- "Figure 5 depicts weapon accuracy versus network latency on the x axis" [P30]
- "Figures 2, 3 and 4 depict boxplot distributions for FPS hours played, CS:GO hours played and reaction times, respectively." [P29]
- "Table III summarizes the participant demographics." [P28]
- "The axes and points are as in Figure 5" [P30]
- "Table VI shows linear regression parameters fitting the means for each question." [P33]
Reporting results and numbers
- "As a take-away, a decrease in network latency by 100 ms improves accuracy by an average of about 2 percent." [P30]
- "The regression fits the mean values well, with an R2 of 0.93 and p = .04." [P30]
- "Reaction times were mostly fast – most between 195 and 220 ms – typical of experienced computer game players" [P29]
- "latency compensation improves score by about 1.5 points per minute" [P32]
- "Ages ranged from 17-29 years old, typical of a University subject pool." [P28]
Statistical reporting
- "A one-way between subjects ANOVA shows a significant effect of latency on combined QoE rating at the 0.05 significance level" [P35]
- "F(3, 96) = 5.85, p < .001" [P35]
- "independent, 2-tailed t tests (α = 0.05) with a Bonferroni correction and compute the Cohen's d effect sizes" [P31]
- "The Cohen's d effect size assesses the differences in means in relation to the pooled standard deviation." [P31]
- "with R2 values from 0.901 to 0.999" [P33]
Describing the game/system
- "With time warp, the server resolves a shot based on the timestamp when the player fires" [P17]
- "Players were equipped with only one weapon at a time – the AK-47 (the most popular automatic rifle)" [P15]
- "each round had open combat for the user and 20 AI-controlled bots, where everyone fought everyone" [P14]
Procedure/participants/hardware
- "The client is equipped with a gaming mouse and high-refresh rate monitor so as to minimize local system latency." [P11]
- "Users played a practice round without any added network latency to get familiar with the map and game mode." [P22]
- "Users were rewarded with a $10 USD Amazon gift card upon completion of the study." [P26]
- "Twenty-Five (25) users were screened to participate in the user study out of 128 initial responses." [P28]
Citing prior work
- "Dick et al. [21] show players find 150 ms acceptable for Counter-strike and Unreal Tournament 2003" [P8]
- "Quax et al. [8] find UT2003 players suffer with latency and jitter as low as 100 ms." [P8]
- "Savery et al. [22] find that the lack of latency compensation degrades both score and shooting accuracy" [P9]
Hedging/limiting
- "this is likely due to the sample size and player variation" [P31]
- "the results may not be indicative of female performance in competitive FPS games" [P37]
- "While valuable for understanding latency and games and even latency and user interaction, it is not clear the extent" [P4]
Limitations
- "However, the relative effects should be similar since latency affects aiming and shooting." [P39]
- "Our study intentionally isolated CS:GO play to a single weapon type only" [P38]
Future work
- "Future work may investigate additional aspects of latency and FPS games, including a broader range of player skills" [P43]
- "Possible extensions also include more latency compensation techniques and different input and output devices" [P43]
Conclusion closers
- "Understanding the impact of network latencies may help better inform gamers about network connections" [P40]
- "the QoE at 25 ms being about a point better at 4.2" [P42]
Abstract sentences
- "This paper presents results from a 25-person user study that evaluates the impact of network latency on experienced Counter-strike: Global Offensive players." [P1]
- "Latency compensation – a software technique to mitigate the effects of latency – significantly improves player performance and QoE." [P1]
- "But how much small reductions in network latency benefit competitive players is not known." [P1]
## 4. Figures and tables
Fig. 1 | III | system diagram (raster) | client-server hardware config | fragment, no final period ("CS:GO computer configuration") | "using a client-server architecture shown in Figure 1" | after first reference
Table I | III | spec table | AK-47 attributes | ALL-CAPS fragment "WEAPON ATTRIBUTES" | "with specifications as in Table I" | after reference
Table II | III | question list | nine abbreviated questions | caps fragment "SUBJECTIVE QUESTIONS PER ROUND" | "The abbreviated questions are shown in Table II." | after
Table III | IV-A | demographics table | mean (SD) per attribute | caps fragment "DEMOGRAPHICS" | "Table III summarizes the participant demographics." | after
Fig. 2-4 | IV-A | boxplots (quartiles, median, whiskers min-max, black plus = mean) | FPS hours, CS:GO hours, reaction times | 2-3 word fragment, final period ("FPS hours") | "Figures 2, 3 and 4 depict boxplot distributions" | after the reference
Table IV | IV-B | stats table | significance and Cohen's d vs 25 ms | caps "SIGNIFICANCE AND COHEN'S D EFFECT SIZE (COMPARED TO 25 MS)" | "The results are shown in Table IV." | after
Fig. 5-6 | IV-B | means with 95% CI, dashed regression line, dual y axes (value and percent increase from 150 ms) | latency on x | "Accuracy (means with 95% confidence intervals)" fragment with final period | "Figure 5 depicts weapon accuracy versus network latency" | after
Fig. 7-8 | IV-C | same as 5-6, blue (comp on) vs red (off) lines | "Accuracy – latency compensation (means with 95% ci)" | "Figure 7 and Figure 8 depict accuracy and score, respectively" | after
Table V | IV-C | regression table (slopes, p) | caps "LINEAR REGRESSION FOR PERFORMANCE" | "The results of the linear regressions are provided in Table V" | after
Table VI | IV-D | regression per question | caps "LINEAR REGRESSION FOR QOE QUESTIONS" | "Table VI shows linear regression parameters" | after
Fig. 9 | IV-D | means with 95% CI, dashed regression | "QoE – combined questions (means with 95% ci)" | "Figure 9 depicts the results." | after
(Captions are sentence-case fragments with a final period for figures; tables follow IEEE small caps without period. Text explains axes, glyphs and lines in prose right after "depicts".)
## 5. Numbers, units and statistics conventions
- Units spaced and abbreviated in the method and results ("25 ms", "150 ms"); spelled out "milliseconds" in the intro, definitions and lists of levels ("25, 50, 100, or 150 milliseconds"); mixed within a paragraph.
- "percent" spelled out in prose ("2 percent better accuracy"); "%" appears in the conclusion and CIs ("3-4%", "95% confidence intervals", "over 99% of values").
- Headline N: "Twenty-Five (25) users"; abstract uses "25-person user study"; "Twenty-five (25) highlyexperienced CS:GO players".
- Descriptives: "mean values are given with standard deviations in parentheses"; prose "an average base latency of 24.6 milliseconds, with a standard deviation of 3.4 milliseconds"; "(mean 4.4 and 4.6 out of 5, respectively)".
- Regression: "R2 of 0.93 and p = .04"; "R2 0.99 and p = .003"; "R2 values from 0.901 to 0.999"; p without leading zero.
- ANOVA: "F(3, 96) = 5.85, p < .001"; "at the 0.05 significance level".
- Effect sizes: Cohen's d, bands "small ... under 0.2, medium is 0.2 to 0.5, large 0.5 to 0.8, and very large above 0.8" (nonstandard thresholds). Test: "independent, 2-tailed t tests (α = 0.05) with a Bonferroni correction".
- Significance wording: "statistically significant", "The p values all indicate statistical significance"; nonsignificance explained by sample size.
- Ranges with en dash and hyphen: "500-2250 hours", "17-29 years". Dollars "$10 USD". Hardware specs like "1920x1080 pixels at 240 Hz".
- Accuracy and score are rounded rules of thumb ("about 2 percent", "about 1.5 points per minute", "about 25%").
## 6. Notable absences
- No numbered RQs or hypotheses; no contribution bullet list.
- No standalone Discussion section; interpretation sits inside results "take-aways" and the conclusion.
- No Likert-specific nonparametric tests (regression and ANOVA on means used).
- No Greek-letter effect sizes beyond Cohen's d; no confidence intervals reported in prose; no exact table values quoted for most numbers.
- No pilot study, no counterbalancing description, no dropout/exclusion reporting.
- No future-work "Our future work is" phrasing; no acknowledgments extracted.
- No first-person "I"; few "we" sentences in results; no direct participant quotes.
- No lengthy related-work taxonomy; no headings in Related Work.
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with the audience's want ("Esports gamers ... want low network latency") then "But how much ... is not known."
2. State the study as "This paper presents results from a {N}-person user study that evaluates ..." in the abstract and intro.
3. Put headline numbers (a 100 ms change -> 2 percent accuracy, 0.7 QoE) and a one-sentence semicolon roadmap in the last intro paragraph.
4. In related work, use present-tense reporting verbs ("find", "show", "estimate", "demonstrate") and end with a contrast "While beneficial, these works typically studied ... than those in our paper."
5. Start Methodology with one list-sentence of what "we configured ..., added ..., recruited ..., and measured ...".
6. Justify each design choice in the same sentence or the next ("As such, ... was chosen.", "To maximize combat time ...").
7. Report the measured base latency with n, mean and SD in words; give a worked example of added versus base latency.
8. Introduce every figure with "Figure N depicts {Y} versus {X}", then walk through axes, glyphs and line styles in the same paragraph, then a regression sentence "fits the mean values well, with an R2 of ..."
9. End each result subsection with "As a take-away, ..." in rule-of-thumb form per 100 ms.
10. Use run-in numbered subheads ("1) Accuracy:") inside a subsection.
11. Give the Limitations its own short section, each paragraph starting "Our study ..." or "As noted in Section ...", with a mitigation ("should be similar").
12. Close with the sequence restate gap, "We study ...", numbered recap with "Specifically,", then "Future work may investigate ..." with a "Possible extensions also include" sentence.
