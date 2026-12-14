# Anatomy: The Effects of Network Latency on Counter-strike: Global Offensive Players (C-Conf-2022_csgo-net-22)
## 1. Study type and thinking process
- Study type: user study (controlled lab experiment with a custom testbed); QoMEX 2022 conference paper, 6-section IEEE two-column format, lab paper with advisor as co-author.
- Research questions / goals (inferred; no numbered RQs). Closest stated goal [P4]: "This paper presents the results from a user study that measures the impact of network latency on CS:GO players"
  - RQ1 (inferred): Does low-end network latency (0-100 ms) degrade FPS player performance (accuracy, score, movement) and QoE?
  - RQ2 (inferred): Does the effect depend on weapon type (rapid-fire precise AK-47 versus slow-fire imprecise Nova shotgun)?
  - Gap statement [P3]: "most previous work has not teased out the impact of latency on different types of weapons."
- Motivation chain:
  - Context: games and FPS/CS:GO are hugely popular, 750,000 daily players, esports prize pools [P2].
  - Prior work shows modest latency hurts performance and QoE, especially in FPS games [P3].
  - Gap 1: weapon types not separated; own past work [2] posits that effects depend on precision of the action [P3].
  - Gap 2: earlier work studies high latencies (150 ms and up), but new providers promise under 10 ms; benefit unknown [P3].
  - "This paper": user study, 42 screened participants, 22 rounds each, AK-47 versus Nova, controlled latency 0-100 ms [P4].
  - Findings: accuracy down 15% per 100 ms for AK-47, little for Nova; movement down for both; QoE down about 0.5-0.7 points per 100 ms [P5].
  - Implications [P40]: players choose weapon/upgrade connection; developers deploy latency compensation and motivate lower latency engineering.
- Design decisions with stated justification:
  - Screen participants for FPS/CS:GO skill | reduce learning effects | "Potential participants were screened for CS:GO experience to reduce learning effects." [P16]
  - Death-match free-for-all against 20 bots | isolate individual tactics, not team strategy | "the focus of this study is on the effects of network latency on individual player tactics." [P25]
  - Bot difficulty 3 of 4, no score cap, 3.5-minute rounds | keep combat constant | "The bot difficulty level was set to 3 (hard) out of 4." [P25]
  - One weapon at a time, unlimited ammo, two weapon blocks of 11 rounds | compare weapons with contrasting precision | "To assess the effects of network latency on different weapons, the experiment contained 2 parts" [P26]
  - Small map "Mirage" | maximize combat time compared to wandering | "To maximize combat time compared to wandering around the map" [P27]
  - Built-in latency compensation left on | realism, same as deployed games | "We use the built-in latency compensation techniques deployed by CS:GO" [P13]
  - Latency added equally to uplink and downlink with tc on a Raspberry Pi router | controlled conditions | "Additional latency was added equally to the server uplink and downlink on the router" [P24]
  - Shuffled latency and weapon order | counterbalance order effects | "presented in shuffled order" [P24]
  - No personal settings changes | equal test conditions | "such customizations create a difference in test conditions between users" [P38]
  - Pre-configured server, scripts on client | skip lobbies and weapon selection | "bypassing normal game lobbies and weapon selection phases." [P29]
  - Objective logs 5 times per second plus one MOS item per round | cheap per-round QoE | "collected 5 times per second for every player for every round of game play." [P24]
- User study details:
  - IVs: network round-trip latency (0, 12.5, 25, 50, 100 ms; 5 levels); weapon (AK-47, Nova; 2 levels). Within-subjects for both.
  - DVs performance: accuracy (shots hit / shots fired; Nova hit if any of 26 pellets hit), score (2 x kills + assists per minute), movement (WASD key-down time per minute, a proxy). QoE: one MOS item, 5-point scale.
  - Counterbalancing: shuffled latency order each participant; weapon order "shuffled and randomized". No Latin square named.
  - N = 42 students (about 5 female, mean age 20, mean about 2100 hours CS:GO). Recruited at the authors' university, screened.
  - Compensation: "$15 remuneration" (and gift card or credits per Fig. 2). Session just under 60 minutes, 22 rounds of 3.5 minutes.
  - Hardware: Alienware server and gaming client (i7-4790K, GTX 1080), Logitech G502 mouse, 25-inch 240 Hz Lenovo Legion, Raspberry Pi 4 router, Ubuntu 20.04, wired headset; baseline frame rate and local latency measured (Table I) with a 1000 f/s camera.
  - Questionnaire: demographic survey at start; per-round MOS "Rate the quality of the previous round" on discrete 5-point Likert scale (1-low to 5-high). A reaction time test appears in Fig. 2 only.
  - Practice rounds: none stated. Exclusions: none stated other than screening. IRB approval noted in a figure sentence.
  - Inconsistency to note: 22 rounds with 5 latencies, yet conclusion says "11 different network latency conditions" [P41]; intro says 0.7 QoE points per 100 ms, results say 0.5; "AK-17" typo for AK-47 [P5, P42].
- Analysis actually performed and order of presentation: only descriptives (means with 95% CIs) plus a linear regression per weapon on the five condition means; R2 and p reported in prose and in Tables IV-VI. Order: demographics, accuracy, score, movement, QoE. No ANOVA, no post hoc, no effect sizes, no correction.
- How claims are scoped, generalized and hedged: results are stated in the plain present ("degrades"), then "As a take-away" sentences give per-100-ms slopes. Explanations hedged with "likely", "suggests", "presumably". Sample bias handled in Limitations (male, young, bots, individual play, no custom settings). Weak fits are admitted ("only moderately for the Nova, with R2 of 0.56 and p = 0.15") yet still summarized as "negligible impact".
## 2. Section-by-section move map
### Abstract - purpose: compress motivation, method and headline findings
[P1] Context+need: FPS players seek low latency | template: {Players of GENRE games, such as GAME}, seek {low X} in order to {play well and have fun}.
[P1] Preview claim: small latencies hurt | template: Even {small value} may {decrease A, B, and C}, {degradations} that may be {exacerbated} for {condition}.
[P1] Announce study: N and method | template: This paper presents results from {N+} person user study that measures the impact of {X} on {players} for {game}.
[P1] Method: testbed and conditions | template: We setup a testbed where participants played {N+} rounds of {game} with controlled amounts of {X} with either {A} or {B}.
[P1] Findings (one sentence, no numbers other than "100 milliseconds") | template: Analysis of the results shows {threshold} degrade {performance}, {movement}, and {QoE}.
### I INTRODUCTION - purpose: motivate, state gap, preview method and numeric findings, give roadmap
[P2] Context/popularity: games and CS:GO are big | template: {Genre} games are particularly popular - {Game} ({Publisher, Year}), {description}, consistently has {popularity claim} [1].
[P3] Prior work, gap, own past work, ultra-low-latency hook | template: Prior work has shown {claim}. However, most previous work has not {gap}. Our past work [2] posits that {hypothesis}.
[P4] Contribution and design in two sentences | template: This paper presents the results from a user study that measures {X}, with a focus on {Y}.
[P5] Findings preview as inline numbered list "1) ... 2) ...", then roadmap | template: Analysis of the results shows that for {game}: 1) {finding with number}. 2) {finding}. The rest of this paper is organized as follows: Section II {describes}; ...
### II RELATED WORK - purpose: position study against FPS, other genres, and compensation work
[P6] Roadmap fragment (text partly lost in extraction) | template: (Section II-A), other games (Section II-B), and {topic} (Section II-C).
### II-A FPS Games
[P7] Author-by-author list of findings, present tense | template: {Author} et al. [N] {find/show/conclude} {claim} for {game}.
[P8] Contrast with this paper | template: While beneficial, these works typically studied {higher latencies} than {this paper}, and do not {isolate X}, as we do in our paper.
### II-B Other Games
[P9] Same list pattern across genres | template: {Author} et al. [N] {indicate/find/observe/assert} {claim} for {game genre}.
[P10] Contrast | template: While useful for {purpose}, these works generally pertain to {less sensitive games}, such as {game} - the focus of our study.
### II-C Latency Compensation
[P11] Definition of techniques inline, semicolon-joined | template: Techniques common to {domain} include: {A} where {definition}; {B} ... ; and {C} where {definition}.
[P12] Prior work, including own | template: {Author} [3] evaluate how {X} improves {Y}. Our previous work [19] evaluates {Z}, showing {result}.
[P13] Contrast and what this paper does | template: While {topic} is important to {purpose}, previous work does not evaluate {X} as in our paper. We use {default technique}.
### III METHODOLOGY - purpose: describe testbed, procedure, conditions, game setup
[P14] Overview of the whole pipeline in one sentence | template: To evaluate {X} we setup {testbed}, added {conditions}, recruited {participants}, gathered {data}, and analyzed {measures}.
[Caps] Testbed description (Figure 1, Table I) | template: Figure 1 depicts the general setup for our user study testbed. The {component} is {spec}.
[P15] Baseline measures of testbed | template: We assessed the baseline performance for our testbed for key game parameters: a) {..}, and b) {..}.
[P16-P23] Bulleted procedure, past tense, one step per bullet | template: {Participants} {did step}. / After each round, the participant did {X}, then repeated {Y}.
[P23] MOS item definition | template: The QoE survey ... was a Mean Opinion Score (MOS) question "{text}" on a discrete 5-point Likert scale
[P24] Latency implementation and conditions, logging rate | template: Additional latency was added {where} using {tool}. The added network round-trip latencies were {list}, presented in shuffled order.
[P25] Game mode and justification | template: While {game} often includes {X}, the focus of this study is on {Y}. As such, {mode} was chosen.
[P26] Weapons and order | template: To assess the effects of {X} on {Y}, the experiment contained 2 parts - {N} rounds with {A} and {N} rounds with {B}.
[P27] Map choice | template: To maximize {X} compared to {Y}, the {ordinal} smallest [23] and most popular [24] map "{name}" was used, shown in Figure 3.
[P28] Latency compensation definitions | template: With {technique} [16], the server {does X}.
[P29] Setup note | template: The settings were pre-configured at the server ... - this meant {consequence}.
### IV ANALYSIS - purpose: report demographics, performance, QoE
[P30] Roadmap sentence | template: This section first summarizes {A} (Section IV-A), then the effects of {X} on: {B} (Section IV-B) and {C} (Section IV-C).
### IV-A Demographics
[P31] Count, table pointer, descriptive facts, self-ratings | template: {Number-word} ({N}) students participated in the user study. Table III presents ..., means with standard deviations in parentheses.
### IV-B Player Performance (run-in subheads "1) Accuracy:", "2) Score:", "3) Movement:")
[P32] Figure reading + definitions + regression fit + take-away | template: Figure N depicts {DV} on the y-axis versus {IV} on the x axis. The circles are the means ... Table N gives the linear regression parameters. As a take-away, ...
[P33] Compact repeat using "as in Figure 4" | template: Figure N depicts {DV} versus {IV}. The axes and points are as in Figure 4, but the data is {DV}.
[P34] Movement: result + hedged mechanism + overall implication | template: {Group} move about 20% more, likely because {reason}. Overall, {effect}. This, in turn, suggests {inference}.
### IV-C QoE
[P35] QoE definition, figure reading, regression fit, take-away | template: QoE was assessed by {instrument}. Figure 7 depicts the results. ... As a take-away, latency degrades player QoE by {x} points on a 5-point scale for each 100 ms
### V LIMITATIONS - purpose: scope generalization (4 paragraphs, each one limitation)
[P36] Sample demographics | template: Only {N} of the participants ... were {group}. This is fairly representative of {pool}, ... More importantly, our results may not represent {X}.
[P37] Individual versus team | template: Our user study intentionally assess{es} {X}. However, {game} is often {Y}. The impact ... was not assessed.
[P38] Settings customization | template: {Players} often customize {X}. ... However, we did not allow any personal changes ... since {reason}.
[P39] Bots versus humans | template: {Game} normally has only {humans}, so absolute numbers may differ. However, the relative effects ... should be similar since {reason}.
### VI CONCLUSIONS - purpose: restate importance, summary, findings, future work
[P40] Importance, with a) and b) audience list | template: Understanding the effects of {X} ... is important for: a) {players} to {...} and b) {developers} in order to {...}.
[P41] Restated study | template: This paper presents results of a {N} person user study that evaluates {X}. We setup a testbed that {...}
[P42] Restated numeric findings | template: Analysis of the results shows {performance} ... is significantly impacted by {X}. As a take-away, ...
[P43] Future work, three suggestions | template: Future work could explore {X}. Another alternative plan could use our methodology on {Y}. In both cases, there is also merit in {Z}.
## 3. Signature phrasing (verbatim quotes)
### section openers
- "To evaluate the effects of network latency on Counter-strike: Global Offensive (CS:GO) we setup a client-server testbed for the user study" [P14]
- "This section first summarizes participant demographics (Section IV-A), then the effects of network latency on: player performance (Section IV-B)" [P30]
- "Computer games are one of the most popular forms of entertainment in the world" [P2]
- "This paper presents the results from a user study that measures the impact of network latency on CS:GO players" [P4]
- "Forty-two (42) students participated in the user study." [P31]
### paragraph openers
- "Prior work has shown even modest amounts of latency can impact game player performance and Quality of Experience (QoE)" [P3]
- "Analysis of the results shows that for CS:GO:" [P5]
- "Only 5 of the participants in our study were female, and the rest were male." [P36]
- "Future work could explore the effects of latency on other weapon types common to FPS games" [P43]
- "Network latency has been shown to degrade player performance for many games" [P40]
### transitions
- "However, most previous work has not teased out the impact of latency on different types of weapons." [P3]
- "Furthermore, most previous work studies higher-end network latencies" [P3]
- "While beneficial, these works typically studied higher latencies than those in our paper" [P8]
- "As such, a death match free-for-all game mode (no teams) was chosen." [P25]
- "More importantly, our results may not represent the performance of female players in CS:GO." [P36]
- "Overall, network latency decreases player avatar movements." [P34]
### introducing figures/tables
- "Figure 4 depicts weapon accuracy on the y-axis (shots hit divided by shots fired) versus network latency on the x axis." [P32]
- "Table IV gives the linear regression parameters." [P32]
- "Figure 5 depicts player score versus latency." [P33]
- "Table III presents the participant demographics, means with standard deviations in parentheses." [P31]
- "The axes and points are as in Figure 4, but the data is the movement total." [P34]
- "Figure 1 depicts the general setup for our user study testbed." [Caps, Fig. 1 paragraph]
### reporting results and numbers
- "As a take-away, an increase in network latency by 100 milliseconds degrades AK-47 assault rifle accuracy by 15%" [P32]
- "The circles are the means for all users for that latency condition, bounded by 95% confidence intervals." [P32]
- "subjective ratings of game quality decreasing an average of about 0.7 points (on a 5-point scale) for each 100 milliseconds" [P5]
- "significant since a single kill can create a huge advantage in a competitive game" [P5]
- "The average age was 20, typical of our university undergraduates." [P31]
- "With 100 milliseconds of network latency, QoE degrades by about 11%, from a high of 4.5" [P42]
### statistical reporting
- "with an R2 of 0.83 and p = 0.03, and only moderately for the Nova, with R2 of 0.56 and p = 0.15" [P32]
- "but less well for the Nova, with an R2 of 0.18 and p = 0.48" [P33]
- "Both linear regressions fit the mean values well, with an R2 of 0.59 and p = 0.13 for the AK-47" [P34]
- "Based on the statistical significance and R2 values (and visually), the regression fits the mean values well for the AK-47" [P32]
- "Both regressions fit the means well, with little visual difference between QoE degradation for the AK-47 compared to the Nova." [P35]
### describing the game/system
- "CS:GO has more than 750,000 daily players with frequent regional and international tournaments" [P2]
- "Each round had open combat for the user and 20 AI-controlled players (bots), where everyone fought everyone" [P25]
- "With time warp [16], the server resolves a shot based on the timestamp when the player fires instead of when the server receives the event." [P28]
- "Players were equipped with only one weapon at a time and had unlimited ammunition." [P26]
### describing procedure/participants/hardware
- "Selected participants arrived individually at our laboratory at a pre-arranged time and signed a consent form." [P17]
- "The participant played 22 rounds, taking just under 60 minutes total. They received $15 remuneration." [P22]
- "The added network round-trip latencies were 0, 12.5, 25, 50 and 100 milliseconds, presented in shuffled order." [P24]
- "The mouse is a Logitech G502 12k DPI with a 1000 Hz polling rate." [Caps, Fig. 1 paragraph]
- "The participants were mostly male, with the sample likely skewed by the larger fraction of males (65%) at our university." [P31]
### citing prior work
- "Lee and Chang [3] analyze the impacts of lag on FPS games with experiments using CS:GO." [P7]
- "Gutwin et al. [6] find even modest latencies can cause significant and substantial degradation in performance for FPS games." [P7]
- "Hohlfeld et al. [11] find players of the casual game Minecraft are insensitive to network latencies of up to 1 second." [P9]
- "Our previous work [19] evaluates latency compensation for CS:GO, showing it can significantly improve player performance with latency." [P12]
### hedging/limiting
- "players move about 20% more, likely because the weapon's shorter effective range means a player must be" [P34]
- "This, in turn, suggests it shortens survival times since a player has a harder time avoiding being shot" [P34]
- "These custom changes presumably improve the specific player's experience and may improve their performance." [P38]
### limitations
- "However, we did not allow any personal changes to the computer or game settings" [P38]
- "The impact of latency on CS:GO team efforts, perhaps even team strategies, was not assessed." [P37]
- "However, the relative effects of network latency should be similar since the AI-controlled avatars move with the same game physics" [P39]
### future work
- "Another alternative plan could use our methodology on other games (e.g., the FPS game Valorant)" [P43]
- "In both cases, there is also merit in additional study on the effects of latency compensation [16]" [P43]
### conclusion closers
- "As a take-away, an additional 100 milliseconds of network latency reduces both score and accuracy by about 15% for the AK-17 assault rifle." [P42]
- "Analysis of the results shows player performance – encompassed by accuracy, score and movement – is significantly impacted by network latency." [P42]
### abstract sentences
- "Players of first-person shooter (FPS) games, such as Counter-strike: Global Offensive (CS:GO), seek low latencies in order to play well and have fun." [P1]
- "We setup a testbed where participants played 20+ rounds of CS:GO with controlled amounts of network latency" [P1]
- "Analysis of the results shows even network latencies under 100 milliseconds degrade player performance (accuracy and score)" [P1]
- "This paper presents results from 40+ person user study that measures the impact of network latencies on players for the FPS game CS:GO." [P1]
## 4. Figures and tables
Fig. 1 | III | block diagram of testbed (server, client, Pi router, monitors) | components and links | "Fig. 1. CS:GO computer configuration." noun-phrase fragment with final period | "Figure 1 depicts the general setup for our user study testbed." | after the first reference (in the methodology opening)
Table I | III | small table of mean (SD), median, min, max for frame rate and local latency | rows = metrics | "TESTBED PERFORMANCE." (IEEE all caps, no period variation noted) | "Table I depicts the results, reporting mean, median, minimum and maximum." then "From the results, the recorded frame rate is high and stable" | right after the first reference
Fig. 2 | III | flowchart of procedure (Consent, Setup, Pre-Play, Play 3.5 minutes, QoE, Closing; loop "Repeat Play and QoE with different latencies 60 minutes for each participant") with cartoon user icon | boxes and arrows, red annotation | "Fig. 2. User study procedure." | "Figure 2 depicts the user study procedure for our study, approved by our Institutional Review Board." | at or just after first reference
Fig. 3 | III | screenshot of the Mirage map | image | "Fig. 3. User study CS:GO map - Mirage." | "the third smallest [23] and most popular [24] map "Mirage" was used, shown in Figure 3." | after the first reference
Table II | III | weapon specification table | rows = attributes, columns = AK-47, Nova | "WEAPON ATTRIBUTES." | "The weapons' specifications are given in Table II." | after
Table III | IV-A | demographics table, mean (SD) | | "PARTICIPANT DEMOGRAPHIC INFORMATION." | "Table III presents the participant demographics, means with standard deviations in parentheses." | after
Fig. 4 | IV-B | scatter of latency means with 95% CI error bars and dashed regression lines | x = network latency (ms), y = accuracy (about 0.16-0.24), blue AK47 and red NOVA | "Fig. 4. Accuracy (means with 95% confidence intervals)." fragment with final period | "Figure 4 depicts weapon accuracy on the y-axis ... versus network latency on the x axis." | after (right column)
Fig. 5 | IV-B | same format | y = score per minute | "Fig. 5. Score (means with 95% confidence intervals)." | "Figure 5 depicts player score versus latency." | after
Fig. 6 | IV-B | same format | y = movement | "Fig. 6. Movement (means with 95% confidence intervals)." | "Figure 6 depicts player movement versus latency" | after
Fig. 7 | IV-C | same format | y = QoE rating, green and dark red lines | "Fig. 7. QoE (means with 95% confidence intervals)." | "Figure 7 depicts the results." | after
Tables IV, V, VI | IV-B, IV-C | regression parameter tables per weapon (slope, intercept, R2, p) | | "LINEAR REGRESSION FOR ACCURACY (UNITS ARE PERCENT)." / "... FOR SCORE (UNITS ARE POINTS)." / "... FOR QOE (UNITS ARE POINTS, 5 POINT SCALE)." units stated in caption | "Table IV gives the linear regression parameters." | after
## 5. Numbers, units and statistics conventions
- Units spelled out in prose: "milliseconds" far more than "ms" ("100 milliseconds", "under 10 milliseconds"); "ms" appears in "each 100 ms", "latencies under 100 ms", and parenthetical specs. Mixed within one paragraph: "degrade ... for each 100 ms of network latency" [P5].
- Headline N: "Forty-two (42) students"; "a forty-two (42) person user study". Abstract uses "40+ person" and "20+ rounds".
- Percent written with %: "by 15%", "(65%)", "about 11%". Percent used for accuracy in regression tables ("UNITS ARE PERCENT") though the figure axis shows fractions.
- Means with SDs in parentheses in tables; "means with standard deviations in parentheses" [P31]; the text gives plain averages ("The average age was 20", "about 2100 hours", "3.8", "3.3").
- CIs: only in figures, "means with 95% confidence intervals"; never given as numbers in prose.
- Regression reporting: "with an R2 of 0.83 and p = 0.03" (spaces around =, p leading zero, R2 flattened superscript); "R2 of 0.56 and p = 0.15".
- Effect sizes: none; effect expressed as slope per 100 ms and percent change ("degrades ... by 15%", "about 1/3rd as much", "about an extra kill per minute").
- Significance wording: "significantly impacted" [P42] without a test; "statistical significance and R2 values" used to judge fit; p = 0.15 called "moderately".
- Likert described as "discrete 5-point Likert scale", "5 point scale (1-low to 5-high)"; both "5-point" and "5 point" appear.
- Decimals: 12.5 ms, 3.5 minutes, 0.7 points; time "just under 60 minutes", "about 1 hour total".
- Spaced units: "4 GHz", "16 GB", "1000 Hz", "1 ms", "1920x1080 pixels"; "25"" for monitor size; "Gb/s".
- Dashes: spaced en dash for asides ("FPS games are particularly popular – Counter-strike...").
## 6. Notable absences (things this paper never does)
- No Discussion section; interpretation is mixed into Analysis and Conclusions.
- No numbered RQs or hypotheses, no bulleted contribution list (one inline "1) ... 2) ..." findings list instead).
- No ANOVA, t-tests, post hoc tests, Bonferroni, or effect size such as Cohen's d.
- No participant-level exclusions, practice rounds, or demographic breakdown beyond one table.
- No quotes from participants; no open-ended questions; only one subjective item.
- No first-person "I"; no "players" count numbers in captions; no table of descriptives for results, only regression parameters.
- No future-work sentence in the introduction; no stated "contributions" label.
- No definition of QoE beyond expansion; no formal related-work taxonomy beyond three subsections.
## 7. The 12 most specific rules an imitator must follow
1. Title is "The Effects of {X} on {Game} Players"; abstract is one paragraph of 5 sentences with exactly one numeric threshold ("under 100 milliseconds").
2. Introduction paragraph 3 must follow the pattern "Prior work has shown ... However, most previous work has not ... Our past work [N] posits ...".
3. State findings in the introduction as an inline numbered list "1) ... 2) ..." in one paragraph, each with a per-100-ms number, then give the semicolon-joined roadmap with Section numerals in the same paragraph.
4. Related work is three lettered subsections, each a sequence of "{Author} et al. [N] {find/show/indicate} ..." sentences in present tense, closed by a one-sentence "While beneficial/useful, these works ... in our paper" contrast paragraph.
5. Methodology opens with one long sentence listing all pipeline steps ("we setup a client-server testbed ..., added ..., recruited ..., gathered ..., and analyzed ...").
6. Procedure is a bulleted past-tense list, one step per bullet, including pay ("They received $15 remuneration.") and total time.
7. Introduce every figure with "Figure N depicts {DV} on the y-axis versus {IV} on the x axis" and for follow-ups "The axes and points are as in Figure 4, but the data is ...".
8. Report fits as "with an R2 of {x} and p = {y}" and end each results paragraph with "As a take-away, ..." giving a percent change per 100 ms.
9. Hedge mechanisms with "likely because", "suggests", "presumably", "may"; keep results sentences flat and unhedged.
10. Captions are short noun phrases with a final period, with the error-bar definition in parentheses: "Accuracy (means with 95% confidence intervals)."; table captions in IEEE all caps with units in parentheses.
11. Limitations are a separate section of four paragraphs, each opening with the limitation and containing "However, ... should be similar since ..." justification.
12. Conclusion has three paragraphs of summary then one "Future work could explore ... Another alternative plan could ... In both cases, there is also merit in ..." paragraph.
