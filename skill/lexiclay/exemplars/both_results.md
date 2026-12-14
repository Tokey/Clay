# Exemplars in both voices: results
Authentic passages (about 500 words each) that the dev model scores at 0.93 or higher on BOTH the student profile and the advisor profile, held out from training.
Use them when a draft scores well for one author and low for the other (module 11, section 5.6): they show
text that reads as both. Never copy sentences (the copy guard removes 7-word overlaps).

## From the student's first-author papers

### Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26, 2026)
Sections: Player Behavior. Scores: student 0.99, advisor 0.99.

From the graph on the right of Figure 8, there is a slight upward trend in mouse movements even as frame rates go from 90 f/s to 500 f/s (corresponding to a slight decrease on the left edge of the graph on the right), suggesting the higher frame rates incentivizes more mouse movements. In addition, the trendline in the graph on the right shows a nearly linear relationship across the full range of frame times – 2 ms to 143 ms – suggesting player behaviors (actions) have not saturated at lower frame rates (e.g., 90 f/s) even if performance may have (e.g., score in Figure 6). Note, while there could have been an increase in mouse movement values recorded due to mechanical “noise” in readings from the mouse (i.e., small variations in readings even if the mouse does not move) that accumulate more at higher frame rates, this was not the case here – repeated readings of a still mouse at 500 f/s found all readings to be zero.

Observation of participants gameplay suggests that different skill levels mean different amounts of actions. For example, high skill players use the aim down sight (ADS) feature for more accurate shooting. We categorized players based on their average score across the entire session as a proxy for skill, grouping them into three categories – high skill, medium skill and low skill.

(a) Aim down sight (ADS) duration per round.

(b) Tactical reload count per round.

(c) Total mouse movement (degrees) per round.

magazine of bullets before first encountering an opponent, avoiding costly reload time during battle. Similar to the trend in Figure 9a, low-skill players use tactical reloads less frequently, medium-skill players tend to overuse it, and high-skill players find a better balance.

We conjecture that in an FPS game, such as Lead Rush, how readily a player discerns the frame rate – low or high – is largely impacted by the movement of their mouse. The more a player moves the mouse, the more the first-person perspective camera moves and the more likely a player notices the frame rate – whether choppy for a low frame rate (e.g., 7 f/s) or smooth for a high frame rate (e.g., 500 f/s).

To test this, Figure 10 shows the correlation between perceived smoothness and mouse movement. The y-axes are the QoE scores and the x-axes are the total mouse movements (in degrees) in a round. Mouse movement is measured in degrees of in-game camera rotation accumulated over the round – since Lead Rush is a first-person game, moving the mouse rotates the camera, so larger values mean the player looked around more during the round. Each point is the average for 10 equal clusters of mouse movements. The extremes are shown – the left graph has values for 7 f/s and the right graph has values for 500 f/s. The lines are linear trends with the coefficient of determination (푅2) shown.

At 7 f/s (left), the trend line shows a negative slope, suggesting that as players moved the mouse more, they became more aware of the choppiness, resulting in lower QoE. Conversely, at 500 f/s (right), the trend line is positive, indicating that players that moved the mouse more perceived more smoothness, resulting in a higher QoE.

### Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)
Sections: Responsiveness / Fairness / Adaptation Strategy. Scores: student 0.96, advisor 0.97.

Color Clash. In Color Clash, QoE is provided by a “perceived latency rating”, which is then inverted to calculate the QoE. Figure 10c shows QoE for the Color Clash study. Similar to Last Stand, adaptive time delay provides better average QoE than fixed time delay, particularly for the highest latency – here, 150 ms – where the mean QoE with adaptive time delay is 25% greater than the mean QoE with fixed time delay.

Summary. In the Zombiefield study, at a latency of 150 ms, the QoE results show a smaller difference between adaptive time delay and fixed delay compared to the other two studies. This may be due to the adaptive time delay being active for a longer, leading to a player experience more similar to that with fixed time delay. To explore this, Figure 11 shows the cumulative distributions of delays for each study for adaptive time delay rounds at the highest latencies, computed as a percentage of the players total round time. Zombiefield’s distribution is shifted to the right of the other two studies, which means player had more time with higher delays than the other two studies, closer to that in fixed time delay.

To evaluate fairness among players, score was used in Last Stand and in Color Clash. The following sub-sections present these results.

Figures 12 and 13 show mean score for Last Stand over all rounds with a 95% confidence interval. The X axis is latency and the Y axis is score. The left graph represents the “unfair” conditions, where the blue line represents users with no latency and the green line represents users with fixed delay (i.e., games with a no-delay player that had an unfair advantage over the other player). The latency for the fixed delay users is shown on the X axis. The right graph represents the “fair” conditions, with adaptive time delay in blue and fixed delay in green, for the same latencies (i.e., games where both users had the same latency either fixed, or when interacting with adaptive). Figure 13 shows the same data but for the Color Clash study.

In the graphs on the left (“unfair”), in the case where one user had no latency and the other had a fixed 200 ms of latency, there is a statistically significant difference in scores. The user with higher latency scored significantly lower, indicating that the game was less fair as the higher-latency users were disadvantaged.

In the graphs on the right (“fair”), scores decrease with latency, but the score differences between adaptive time delay and fixed time delay are similar for all latencies. This indicates that adaptive time delay preserves fairness comparable to fixed time delay.

Each study had slightly different algorithms for how rapidly latency was added/removed from low-latency players when they interacted with high-latency players. The following results show comparisons between these adaptation strategies.

Figures 14 shows the average QoE for the highest latency values with different adaptive time delay algorithms on the X axis. All points are means with 95% confidence intervals.

### Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26, 2026)
Sections: Player Performance / Statistical Significance / Player Behavior. Scores: student 0.93, advisor 0.98.

This is evident in the flat trend on the left side of the right graph. Also in the right graph, the decrease in score is nearly linear as frame times increase from 22 ms to 142 ms.

4.3.2 Accuracy. Figure 7 shows performance analysis using accuracy (shots hit versus shots fired, reported as a percent), with axes the same as in Figure 6. The same trends hold for accuracy as for score, albeit with a bit less of a visual increase in accuracy for the lowest frame rates (7 f/s to 45 f/s on the left graph) and highest frame times (22 ms to 142 ms on the right graph). This suggests that the performance differences across frame rates are not due to strategy (i.e., a change in player tactics based on the frame rates) but is instead due to a performance impact for the lower-level action of aiming.

To identify where frame rate gains stop being meaningful, we ran Welch’s t-tests on each adjacent pair of frame rates for Score, Accuracy, and QoE. Welch’s is used because variances differ across conditions, particularly for QoE near the ends of the 1–5 scale. Table 2 reports the mean difference, t-statistic, degrees of freedom, p-value, and Cohen’s d for each statistically significant pair.

Score gains are significant only at the two lowest transitions (7 vs 15 and 15 vs 30 f/s), 30 vs 45 f/s is close (푝= 0.055), and nothing above it has a statistically significant difference. Accuracy has only 7 vs 15 f/s as significant. In contrast, QoE improvements are statistically significant through five consecutive transitions, up to 60 vs 75 f/s, and flattens above that. In short, performance saturates by about 30 f/s while perceived smoothness shows statistically meaningful gains through about 75 f/s. With 11 comparisons per metric, a Bonferroni correction (훼≈0.0045) only drops the 45 vs 60 f/s QoE result, while the rest still stand. While the difference in mean QoE smoothness values do not reach statistical significance for frame rates above 75 f/s, the observed, steady trend in mean QoE values suggests a meaningful improvement in player experience that warrants further investigation with a larger sample size.

This subsection analyzes the effects of frame rate on player behavior, here focusing on mouse movements. Figure 8 shows an analysis of the mouse movements, computed as the total degrees moved averaged across all users and all rounds with 95% confidence intervals, plotted versus frame rate (graph on the left) and frame time (graph on the right). The trends in mouse movements follow the trends in performance, with an increase in mouse movements as frame rates increase (and corresponding decrease in mouse movements as frame times increase) the difference in mouse movements for low frame rates compared to high frame rates is not as large as the corresponding differences in scores. This suggests players are trying to do about the same actions (moving the mouse the same distance to center the target in the reticle) across all frame rates, but with the previous performance data (Figure 6) showing the impact that frame rates have on performance.

### Impact of Graphical Fidelity and Frame-Time Stutter in aFirst-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte, 2026)
Sections: Player Performance / Summary / Discussion. Scores: student 0.99, advisor 0.95.

In Figure 7, the x-axes are the spike magnitudes and each subplot corresponds to a graphics setting. In Figure 8, the x-axes are the graphics settings and each subplot corresponds to a spike magnitude.

From Figure 7, scores tend to decrease as spike magnitude increases. For most graphics settings, rounds without stutter (0 ms) have the highest scores, with scores dropping for 225 ms spikes and further for 675 ms spikes. The downward trend is visible across all settings, indicating that large frametime spikes make it harder for players to maintain performance.

4.2.2 Accuracy. Accuracy is the percentage of fired shots that hit an enemy. Figures 9 and 10 show the accuracy results. As before, Figure 9 plots accuracy versus spike magnitude for each graphics setting, while Figure 10 plots accuracy versus graphics setting for each spike magnitude.

Overall, accuracy is less sensitive to configurations than score. In Figure 9, there is a small downward trend in accuracy as spike magnitude increases, but the changes are modest and the error bars overlap for most conditions. This suggests that while large frametime spikes can slightly reduce hit rate, players are still able to aim about as accurately, even with frametime spikes. Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms, statistically significant for paired t-test, t(20) = 3.02, p = .0068, with a medium effect size (𝑑𝑧= −0.66). One possible explanation for this is that players tend to reduce their mouse speed to maintain accuracy, meaning that when frametime spikes were thrown, players slow down mouse movements to gain a steadier hand. Analysis confirms total mouse movement decreases from 59.3 degrees/s for 0 ms to 53.8 degrees/s for 675 ms, t(20) = 4.04, 𝑝= .00064, 𝑑𝑧= −0.88, and remains significant with a Bonferroni correction (𝑝= .0057).

Overall, players reported lower perceived quality when all settings were turned off and for rounds with frametime spikes. For smoothness, players reported decreased smoothness for rounds with frametime spikes, but graphics settings had no effect on perceived smoothness. Player scores were impacted by frametime spikes but remained unaffected by changes in graphics settings. Paired t-test results are reported in Table 5.

Graphics settings had clear effects on how players perceived the game, but little effect on how they performed. Players consistently rated higher-fidelity settings (e.g., textures, VFX, lighting) as having better visual quality, and these preferences held across all frametime spike magnitudes. In other words, players noticed and appreciated visual improvements, but these changes did not translate into measurable differences in score or accuracy.

Performance was instead dominated by frametime spike magnitudes. Across all graphics settings, scores dropped as spikes increased from 0 ms to 675 ms, and accuracy declined slightly as well. Distance travelled by the player avatar per round also increased as spike magnitude increased, suggesting that players move more during rounds with frametime spikes as they try to get away from enemies. This trend remained mostly consistent across different graphics configurations, showing that graphics quality does not meaningfully help or hurt a player’s ability to shoot, aim, or survive.

### Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)
Sections: Study 3 - Color Clash / Analysis / Demographics / Responsiveness. Scores: student 1.00, advisor 0.94.

3 rounds. • Adaptive Time Delay (Smooth). The condition with different latencies was replayed but with adaptive time delay for the experimental player. When adapting, latency went from low to high and high to lower over 1 s for the experimental player. • Extra Conditions. 1 round of adaptive instant time delay and 1 round of adaptive smooth time delay over 2 s with the control player having 150 ms latency. Each latency configuration was played twice during a session, meaning that users played a total of 24 experimental rounds along with the 1 practice round in a session.

After the round ended, players were asked two questions regarding their experience in that round. They were:

• How much lag did you feel this round? - 1 (Low) to 5 (High) via a slider. Rate the fairness of the round. - Between - 5 (Unfair) and 5 (Fair) via a slider.

This section first presents demographics for the Zombiefield, Last Stand and Color Clash user studies then analysis of the impact of adaptive time delay on responsiveness and fairness followed by a comparison between different adaptation strategies.

Thirty-five (35) participants completed the Zombiefield study, with full participation and data for each round. The average age was 20 (M=20.2, SD=3.8) years, ranging from 17 to 37 years and 33 of them were male and 2 female. General and FPS gaming skills were self-reported (1 low to 5 high); most were experienced gamers and many were experienced in FPS games.

Twenty-three (23) participants completed the Last Stand study. They took part in 14 sessions in total: 9 sessions with two users playing against each other, and 5 sessions where a single user played against the study proctor. The average age of the participants was approximately 24 years (M = 24.6, SD = 4.9), with a range of 19 to 38 years and 16 of them were male, 6 were female with one non-binary. General and FPS gaming skills were self-reported (1 low to 5 high) - players were experienced gamers with many being experienced in

Thirty-eight (38) participants completed the Color Clash study. Experience with FPS games and the impact of lag on gameplay were self-reported answers (1 low to 5 high). Users reported how much lag effected their gameplay (1 low to 5 high), with an average rating of 3.5 (SD=0.9).

To evaluate responsiveness, users rated their gaming experience, which we call Quality of Experience (QoE) at the end of each round.

Zombiefield. Figure 10a shows Zombiefield QoE across latencies of 0 ms, 50 ms, 100 ms, and 150 ms for both fixed and adaptive time delays. From the graph, adaptive time delay provides better average QoE for latencies above 50 ms, but the differences in means are not statistically significant.

Last Stand. Figure 10b shows QoE for no latency, fixed latency and adaptive time delay. Adaptive time delay provides better average QoE than fixed time delay, particularly for 200 ms of latency where the mean QoE with adaptive time delay is 50% greater than the mean QoE with fixed time delay.

### Lead Rush: A First-Person Shooter for User Studies and Understanding Effects of Frame Time Spikes (C-Conf-2025_lead-rush-qomex-25, 2025)
Sections: FRAME TIME ANALYSIS DATASET / CONCLUSION. Scores: student 1.00, advisor 0.98.

For each participant, data was collected and organized in individual session folders. Each folder contains three gameplay log files (player, round, and enemy data in CSV formats), and a text file recording reaction time test results. The complete dataset, including all session folders, is available online for reference and analysis at:

URL

To illustrate possible uses of the dataset, we show analysis of the impact of frame spike duration for two types of dependent variables: player performance and player QoE.

Player Performance: Figure 2 depicts the number of enemies a player destroyed per round (on the y-axis) versus the spike magnitude/duration (on the x-axis). Each data point is the mean value for all users, shown with a 95% confidence interval. Only spikes during targeting caused a visible drop in target eliminations. Spikes during reload and mouse movement did not impact performance much, as indicated by the relatively flat data trends. In contrast, spikes during targeting caused a degradation in performance correlating with spike size. However, even for targeting, small 75 ms spikes did not degrade performance much.

This highlights that when a spike occurs matters as much as or more than spike duration for performance.

Player QoE: Figure 3 shows similar analysis as performance, but with the y-axis depicting QoE based on a 5-point scale (1-low to 5-high). Spikes during targeting once again show a drop, but also spikes during reload and mouse movement degraded visual smoothness. There was no clear flat region – QoE declined as spike magnitude increased, with spikes during targeting having the strongest effect. This shows that both spike timing and spike size impact perceived QoE.

Lead Rush is a customize-able FPS game designed for users studies on the effects of frame timing and frame rates on players. It supports configurable experimental conditions and a test harness for running experiments and logging data. Studies using Lead Rush show: 1) frame rates greather than 90 Hz minimally benefit player performance but continue to improve player perception of smoothness up to 500 Hz CITE; and 2) the (relative) timing of frame time spikes, not just their duration, affects player performance and experience CITE.

Future work can use Lead Rush for frame rate, frame time spike or even general user studies that need FPS gameplay with logging. Future work can also analyze the released public frame time spike dataset for additional insights or comparative purposes.

## From the advisor's and the lab's papers (2018 and later)

### Waiting to Play - Measuring Game Load Times and their Effects on Player Quality of Experience (C-Conf-2024_game-load-fdg-24, 2024)
Sections: Methodology / Analysis. Scores: student 0.95, advisor 0.97.

A user study proctor was available for questions and trouble-shooting for the duration.

The study was approved by our university’s Institute Review Board (IRB). Study participants were solicited via university email lists. All users received a $10 USD Amazon gift card upon completion of the study, and many users received academic credit for relevant classes in which they were enrolled.

This section first summarizes participant demographics (Section 4.2.1) then presents the core results – QoE versus game loading time (Section 4.2.2). It then describes derived models of QoE based on game loading time and loading visual content (Section 4.3).

4.2.1 Demographics. Table 2 summarizes the demographic information for the user study participants. Gamer self-rating is on a five-point scale, 1-low to 5-high. For age and gamer self-rating, the values are means with standard deviations in parentheses. Our user study had 54 participants, ranging from 17-24 years. Gender breakdown is predominantly male (40 males out of 54 users), which reflects the sample pool of students at our university. Half of the participants played 10 or more hours of computer games per week. User self-rating experience as a gamer skews slightly above the mid-point (mean 3.4). Most participants majored in Robotics Engineering, Computer Science, or Game Development.

4.2.2 Quality of Experience. QoE was assessed from user responses to the MOS question filled out at the end of each round. Responses are on a 5 point scale, from 1-low to 5-high.

Actual game load time. Figure 2 depicts scatter plots of QoE ratings versus game load times for game launch and level load. The x-axes are times in seconds and the y-axes are QoE ratings on a 5-point scale (1-low to 5-high). Each dot is the QoE value for one user rating one game load. The black dashed lines are linear regression trendlines through all data in each graph. The Pearson’s correlation (𝑅) between rating and time is -0.56 for game launch and -0.6 for level load, indicating a medium strength of downward trend. As a take away, on average, player experience degrades 1.9 points and 2.6 points (on a 5-point scale) for each minute for game launching and level loading, respectively.

Scaled game load time. Since each game load video was scaled relative to its initial length, we analyze how QoE changes with relative game load times – in other words, how much does decreasing (or increasing) the game load time improve (or degrade) QoE. Figure 3 depicts the results. The y-axis is the QoE rating and the x-axis is the scale relative to the initial game load time – i.e., 100% is the original time, with values below this being faster and values above this being slower. For each game load type (launch and level), there are 5 scales ranging from 25% to 125%. The green squares (game launch) and blue circles (level load) are mean values for all users across all games, shown with 95% confidence intervals.

### Waiting to Play - Measuring Game Load Times and their Effects on Player Quality of Experience (C-Conf-2024_game-load-fdg-24, 2024)
Sections: Methodology. Scores: student 0.94, advisor 0.97.

Since a user’s opinion of a game load’s time may depend upon their familiarity with the game, users were invited to participate in the study based on how much and how recently they played each game in Table 1. Invited users were familiar with at least 3 of the games, chosen so as to provide an approximately equal number of users for all games. The three games each individual was most familiar with was used in their test session. After testing, the number of users for each game was: Assassin’s Creed (15), Apex Legends (15), Civilization VI (18), Counter-strike: Global Offensive (19), Fortnite (18), Grand Theft Auto V (18), Hearthstone (16), League of Legends (17), Minecraft (19), Overwatch (17), Player Unknown’s Battlegrounds (16), and Rainbow 6 Siege (17).

For each participant, the application randomly shuffled the order of the games loaded. For each game, users first assessed all the game launches and then assessed all the level loads (again, told to prepare as if they were going to play the game), with the scale lengths randomly shuffled. Thus, we had a between-subjects design, where each user loaded 3 (of the possible 12) games, each with two conditions (game launch and level load) and 5 lengths for each condition (3 × 2 × 5) for a total of 30 game loads.

The user study was conducted in a dedicated, on-campus computer lab. Our test computer was a Windows 10 Alienware with an Intel i7-4790K CPU @4 GHz with 16 GB RAM and an Intel HD 4600 graphics card. While some users may have more powerful PCs to play the game, our game load simulation application is lightweight, needing only processing akin to that needed for a streaming video player. However, in order to provide for fast input and display, the PC was equipped with a gaming mouse and high refresh rate monitor: a 25" Lenovo Legion monitor, 1920x1080 16:9 pixels @240 Hz with AMD FreeSync and a 1 ms response time; and b) a Logitech G502 mouse, 12k DPI with a 1000 Hz polling rate.

After completing all the game rounds, users were given an additional questionnaire with demographics questions about overall gamer experience – average time spent playing games and self-rated expertise with computer games.

In summary, the procedure each user followed was:

(1) Submit screener to ensure familiarity with the games. (2) For invited participants, arrive at the dedicated lab at a scheduled time and sign the consent form. (3) Adjust the computer chair and monitor so as to be comfortably looking at the center of the screen. (4) Read the instructions regarding the application and controls. (5) Launch the game and, when done, fill out the corresponding

QoE survey. Repeat for each scaled length (shuffled). (6) Load the level and, when done, fill out the corresponding

QoE survey. Repeat for each scaled length (shuffled). (7) Repeat the previous 2 steps for each of the 3 games (shuffled). (8) Complete a final demographics questionnaire. The study length depended upon the games tested, but was under 30 minutes total in nearly all cases.

### The Impact of Latency on Target Selection in First-Person Shooter Games (C-Conf-2023_3d-selection-23, 2023)
Sections: With Latency Compensation / Local Latency and Network Latency. Scores: student 0.97, advisor 0.98.

has the most impact on elapsed time when there is no latency compensation. The red line and the purple lines have shallower slopes and are comparable, indicating that each technique individually has about the same ability to mitigate network latency. The black line is almost flat, indicating that both techniques together can nearly completely overcome the effects of network latency on elapsed time. The blue, red and purple lines fit their respective mean values well, with 𝑅2 0.95, 0.89 and 0.88 and 𝑝= 0.025, 0.057, 0.061 respectively. The black line is almost flat with 𝑅2 0.03 and 𝑝= 0.82, indicating that with both self-prediction and time warp, latency does not have statistically significant effect on elapsed time.

– with both self-prediction and time warp, network latency does not have significant impact on accuracy.

0.99, 0.99 and 0.99 and 𝑝= 0.048, 0.073, 0.058, respectively. The black line for QoE is almost flat with 𝑅2 0.25 and 𝑝= 0.67 – with both time warp and self-prediction, latency has little impact on QoE.

As a take away, with both self-prediction and time warp together, latency does not appreciably affect player performance nor QoE for 3D target selection.

The latency compensation benefits from Section 4.3 can only mitigate the network latencies experienced in Section 4.3 but cannot help with the local latencies. We analyze how effective latency compensation is when there are also high local latencies (test condition C from our methodology).

For Figure 5 the network latency is fixed at 100 ms, while the local latency – either 25 ms or 100 ms – is on the y-axis.

From these graphs, the relative trends in player performance are the same – performance is worse without compensation and using both techniques helps more than each individually. However, even when using both latency compensation techniques together, performance with a local latency of 100 ms is still worse than with a local latency of 25 ms since the latency compensation techniques only mitigate the network latency and not the additional 75 ms of local latency.

In Figure 5a, without latency compensation, there is a significant difference between player elapsed time for 25 ms and 100 ms with 𝑝< 0.001. With only self-prediction or time warp, there is no significant different between player elapsed time at 25 ms and 100 ms with 𝑝= 0.17 and 𝑝= 0.005, respectively. With both compensation techniques on, there is significant difference between player elapsed time at 25 ms and 100 ms with 𝑝< 0.001. In Figure 5b, without latency compensation, there is significant difference between 25 ms and 100 ms with 𝑝< 0.001. With only self-prediction or time warp, there is no significant different between 25 ms and 100 ms with 𝑝= 0.12 and 𝑝= 0.36, respectively. With both compensation techniques, there is no significant difference between 25 ms and 100 ms with 𝑝= 0.094. For QoE, the individual techniques cannot fully overcome the 100 ms of network latency so player QoE is about the same, although both techniques together improve QoE from about 3.25 to 3.75 when there is only 25 ms of local latency.

### The Impact of Latency on Target Selection in First-Person Shooter Games (C-Conf-2023_3d-selection-23, 2023)
Sections: Demographics / Without Latency Compensation / With Latency Compensation. Scores: student 0.95, advisor 0.97.

Thirty-nine (39) users were recruited and participated in total. This section provides summary demographics for the participants.

resulting reaction times averaged for each user. Reaction times are mostly fast (with an average of about 200 ms), typical of computer game players CITE.

We first analyze player performance without latency compensation. Analysis is for conditions where the opponent bot moves normally (test conditions A-C, but not D in Section 3). Since previous work CITE shows that local latency and network latency have an equivalent impact on players in the absence of latency compensation, we combine the conditions of local latency and network latency into seven different total latencies: 25, 50, 75, 100, 125, 175 and 200 ms. Thus, the analysis in this section pertains to selecting a moving, 3D target where all input – whether from the local computer system or from the network and remote servers – is delayed.

has higher impact on the first hit. The linear regressions fit the means well, with 𝑅2 0.92 and 𝑝= 0.001 for the first hit (blue).

0.87 and 𝑝= 0.002 for the second hit (green). As a take-away, an increase in total latency by 100 ms degrades accuracy percent by about 13% for the first hit, and about 8% for the second hit.

Note, the second hit times are affected by the weapon firing rate (i.e., the minimum time between successive shots – 250 ms in our study). Moreover, many first-person shooter games (although not ours) have weapon recoil that reduces accuracy and increases elapsed time for successive shots. While both factors – firing rate and recoil – are important for first-person shooter game performance for second and subsequent shots, they are not the focus of our current study. Hence, for all subsequent analysis, we analyze the first hit only.

Player QoE and first hit elapsed time has a medium correlation with an 𝑅at -0.32.

Latency compensation techniques can mitigate the impact of network latency on players and are widely used in computer games, and self-prediction and time warp are commonly used latency compensation techniques in first-person shooter games CITE. We compare four different latency compensation condition: none, only self-prediction, only time warp, and both self-prediction and time warp. Local latency is kept at a minimum (25 ms), and network latency varies: 0 ms, 50 ms, 100 ms and 150 ms.

Self-prediction CITE estimates game state based on player input, but before getting confirmation from the server. In first-person shooter games, self-prediction primarily helps a player’s movement in the presence of network latency where an avatar moves and changes direction in response to player input as if there is no network latency. In our first-person shooter game, player prediction provides immediate feedback to the player for changing orientation (aiming) without having to get confirmation from the server.

Time warp CITE rolls back game state on the server to when the player action occurred on the client, applies the action, then rolls the game state forward to the current time. In first-person shooter games, the server decides whether a player hits a target based on the previous game state when the player fired the shot, allowing players to aim directly at the target as if there is no network latency.

### L33t or N00b? How Player Skill Alters the Effects of Network Latency on First Person Shooter Game Players (C-Conf-2021_csgo-skill-21, 2021)
Sections: Performance / Quality of Experience. Scores: student 0.98, advisor 0.98.

As a take-away, a decrease in network latency by 100 ms decreases accuracy for higher-skill players by an average of about 2.2 percent, and lower-skill players by 1.5 percent – network latency has a 32% higher impact on accuracy for higher-skill players.

5.1.2 Boom, Headshot! While visually, the difference in accuracy slopes in Figure 4 for higher-skill users and lower-skill users may not be dramatic, what often matters is where hits land – shots to the arms and legs do far less damage than shots to the head. For reference, a single headshot with an AK-47 in a CS:GO game will kill a full health opponent.

Visually, the slopes for both groups are clearly separate, with the higher-skill group getting about 50% more headshots per round than the lower-skill group. The slopes look visually similar, but are actually slightly steeper for the higher-skill group (-0.003 versus -0.004). As a take-away, a increase in network latency by 100 ms decreases the number of headshots landed by higher-skill players by an average of about 0.4 per minute, and lower-skill players by 0.3 per minute – network latency has a 25% higher impact on the number of headshots for higher-skill players. Higher-skill players hit 50% more headshots per game than lower-skill players.

5.1.3 Score. Figure 6 depicts player score versus latency. The axes and points are as in Figure 4, but the data is the score (2 × kills + assists) per minute instead of accuracy. The regression fits the means well for the higher-skill group, with an R2 of 0.93 and p = .023. However, the regression fits poorly for the lower-skill group, with an R2 of 0.11 and p = .67, again probably due to the smaller sample size and high point at latency 100 ms for the lower-skill group.

Visually, the slope for the higher-skill group is steeper than the slope for the lower-skill group. As a take-away, a decrease in network latency by 100 ms degrades player score by about 2 points per minute for higher-skill players, and 0.4 points per minute for lower-skill players. For reference, often less than a single point separates the scores of the top CS:GO players in a game.

Quality of Experience (QoE) was assessed from responses to the 9 survey questions, filled out by users at the end of each round. Responses are on a discrete 5-point scale and for the analysis, and the data is aligned so a 1 is low (worse) and a 5 is high (better).

Analysis of mean scores for each question shows QoE degrades with network latency for each individual question for both groups of users. For the higher-skill group, the linear regressions fit the means well for all questions, with R2 values from 0.90 to 0.99, but for the lower-skill group, the R2 values have a larger range, from 0.11 to 0.90.

For an overall measure of QoE, we compute the mean combined rating, weighting all questions equally.

### The Effects of Network Latency on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-net-21, 2021)
Sections: Demographics / Player Performance. Scores: student 0.99, advisor 0.97.

User self-ratings as FPS and CS:GO gamers both skewed towards “high” (mean 4.4 and 4.6 out of 5, respectively). Half of the users played 10 or more hours of computer games per week.

Figures 2, 3 and 4 depict boxplot distributions for FPS hours played, CS:GO hours played and reaction times, respectively. Each box depicts quartiles and median for the distribution. The whiskers span from the minimum to the maximum. The black pluses shows the mean values. Most users played from 500-2250 hours of FPS games and from 100-1100 hours of CS:GO. Reaction times were mostly fast – most between 195 and 220 ms – typical of experienced computer game players CITE and about 80 ms faster than the average reaction time collected by the human benchmark site CITE.

Accuracy: Figure 5 depicts weapon accuracy versus network latency on the x axis (the 25 ms system latency is not included). The right y axis is the weapon accuracy (percent) and the left y axis is the percent increase from the 150 ms latency condition. For example, an accuracy of 15 percent at 150 ms of latency compared to an accuracy of 20 percent at 25 ms of latency would be a 5 percent improvement on the left y axis. The circles are the means for all users for that latency condition, bounded by 95% confidence intervals. The dashed line shows a linear regression for the mean values. The regression fits the mean values well, with an R2 of 0.93 and p = .04. As a take-away, a decrease in network latency by 100 ms improves accuracy by an average of about 2 percent. Score: Figure 6 depicts player score versus latency. The axes and points are as in Figure 5, but the data is the score (2×kills+assists) per minute instead of accuracy. The linear regression fits the mean values well, with an R2 of 0.96 and p = .002. As a take-away, a decrease in latency by 100 ms improves player score by 2 points per minute of gameplay. For reference, often less than a single point in a game separates the scores of top CS:GO players.

3) Effect Size: An effect size provides a measure of the magnitude of difference – in our case, the difference when reducing network latency to the 25 ms base condition. We compare performance with latency to this base condition by independent, 2-tailed t tests (α = 0.05) with a Bonferroni correction and compute the Cohen’s d effect sizes. The Cohen’s d effect size assesses the differences in means in relation to the pooled standard deviation. Generally small effect sizes are anything under 0.2, medium is 0.2 to 0.5, large 0.5 to 0.8, and very large above 0.8. The results are shown in Table IV. From the table, while only the 150 ms condition is significant, this is likely due to the sample size and player variation. For both accuracy and score, there is a small effect when reducing latency from 50 ms to 25 ms, a medium effect for 100 ms to 25 ms and a large effect for 150 ms to 25 ms.
