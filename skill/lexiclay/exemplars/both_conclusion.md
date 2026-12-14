# Exemplars in both voices: conclusion
Authentic passages (about 500 words each) that the dev model scores at 0.93 or higher on BOTH the student profile and the advisor profile, held out from training.
Use them when a draft scores well for one author and low for the other (module 11, section 5.6): they show
text that reads as both. Never copy sentences (the copy guard removes 7-word overlaps).

## From the student's first-author papers

### Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26, 2026)
Sections: CONCLUSION. Scores: student 0.99, advisor 0.95.

This study explores the effects of frame rate on player experience, performance, and behavior using a bespoke FPS game, Lead Rush, designed to provide consistent frame rates from a low of 7 f/s to an ultra-high 500 f/s. A total of 44 participants each played 24 one-minute rounds of Lead Rush across 12 different frame rates, with objective data collected on performance (e.g., score) and subjective data gathered on perceived smoothness.

Our study results show that increasing frame rates does help player performance up to a point – specifically, performance at low frame rates can be markedly improved by increasing the frame rate. Player performance rises sharply from 7 f/s through 90 f/s, but sees little benefit for frame rates higher than 120 f/s, suggesting diminishing returns for performance once latency becomes extremely low. However, even without clear performance gains, frame rates above 90 f/s do seem to improve player experience, with our data show a slight upward trend in mean smoothness ratings all the way to 500 f/s. Perception of low and high frame rates is likely enhanced by more frequent mouse movements, with higher-skilled players moving the mouse more than lower-skilled players.

We also compared our results with prior work that studied the impacts of frame rate across several controlled game tasks, including commercial FPS shooting, keyboard-only targeting, mouse-based selection, latency-normalized shooting, and VR interaction. Across overlapping frame-rate ranges, our results confirm patterns demonstrated in previous works, particularly in the 7–90 f/s region where most prior data exists. This comparative analysis strengthens the scientific contribution more than the individual studies alone.

Future research could examine how ultra-high frame rates affect other genres that rely on precise timing –such as racing, rhythm, or fighting games – to better understand impacts on player experience and performance. Display size and resolution may also confound the effects of frame rate, so studies using both larger, higher-resolution monitors and smaller, lower-resolution displays could be worthwhile.

### Timing Matters: The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games (C-Conf-2025_frame-stutter-qomex-25, 2025)
Sections: CONCLUSION. Scores: student 1.00, advisor 0.94.

A total of 38 participants each played 20 one-minute rounds of Lead Rush at a fixed 500 frame/s. Frametime spikes were introduced during three different in-game events – reloading, fast mouse movement, and targeting – at three frametime spike magnitudes (75 ms, 225 ms, and 675 ms). Objective data on player performance (e.g., score, accuracy) and subjective data on player QoE (e.g., perceived smoothness, acceptability) were collected to assess the impact of these spikes.

The results show that frametime spikes while targeting reduce accuracy and score, with stronger effects as spike magnitude increases. Frametime spikes during weapon reloading and rapid mouse movement did not impact player performance but still degraded QoE, indicated players felt the spikes degraded their experience, albeit less so, even if their gameplay did not suffer. This shows that when a frametime spike happens during a game matters, not just how severe it is, and that the same sized spike during a non-critical action not only may not affect performance, but may not matter to the player experience as much as a spike during a critical action. Our per-action QoE models capture these effects better than models derived for action-independent frametime spikes.

Future work could focus on reducing the impact of frametime spikes by smoothing performance or adjusting gameplay mechanics, such as increasing hitbox sizes to ameliorate the effects frametime spikes when targeting. Other future work could study how spikes affect actions in other game genres, such as racing games, where timing and control during cornering could be disrupted, or platformers, where precise jumps and mid-air adjustments may be affected. Another approach could try to prevent frametime spikes during important gameplay moments by separating out visually-disruptive system tasks during high-impact actions like aiming and shooting.

### Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)
Sections: Limitations / Conclusion. Scores: student 0.99, advisor 0.97.

In practice, network latencies between clients and server can often vary over time with network congestion, last-mile link variance and server/client loads. Ideally, both fixed and adaptive time delay would adjust to variations in latency, probably by smoothing out any added latency over a short period.

In our Last Stand and Color Clash studies, some pairs of participants had different levels of skill. These skill gaps are confounding factors since they add apparent unfairness to the results when comparing objective performance, such as score. Future studies could try to account for skill differences but selecting matches based on skill level is a challenging process in practice and in user studies. Additionally, our participant pool skewed heavily young and male across all three studies, so our findings may not generalize across broader player populations.

In most FPS games, players have access to a variety of weapons, such as sniper rifles, rocket launchers with an area of effect, and melee weapons, allowing players to adjust their tactics based on latency, should they so choose. In contrast, our studies had only a single weapon – a rifle – with no option for the players to pick a weapon better suited to the network conditions.

Our map design and gunplay intentionally encouraged closequarters combat to concentrate action as quickly as possible for the user study. This, in effect, creates a “worst case” scenario for adaptive time delay in that latencies need to adapt frequently. A larger map would reduce the number of player interactions, which would have allowed low-latency players to enjoy even better responsiveness.

Network latency significantly impacts player experience, degrading fairness and responsiveness in first-person shooter games. To address unfairness, time delay as a latency compensation technique adds a fixed amount of delay to players with lower latency, equalizing latency for all to that of the highest-latency player. This improves fairness but degrades the responsiveness of the low-latency player even when they are not interacting with others.

We propose adaptive time delay, which adds delay to the low-latency player only when they have a chance of interacting with another player. This has the potential to make the game more responsive for the low-latency player when they are not interacting with others while preserving the fairness of fixed time delay when they are.

We conducted a 35-person user study with a single-player game (Zombiefield) to evaluate adaptive time delay across different latencies and compare it with fixed time delay. Two further user studies, with 23 and 38 participants, used two-player games (Last Stand and Color Clash) to evaluate the impact of adaptive time delay on player experience and fairness. After each round, participants rated their experience and the game recorded player performance.

Analysis across all studies suggests adaptive time delay improves average player experience compared to fixed time delay. The two-player studies further show that adaptive time delay provides fairness comparable to fixed time delay, with both offering improved fairness over no added delay.

Among the adaptation algorithms evaluated – smooth, abrupt, instant, and on/off – smooth performs slightly better than the others, while instant can perform worse than fixed time delay.

Future work can refine the smooth adaptation strategy by testing different time ranges and on/off heuristics. Interaction detection may be improved by using multiple rays and adapting the approach for larger game modes (e.g., Battle Royale). Other directions include exploring adaptive time delay in different game genres and combining it with other latency compensation techniques to further improve fairness and experience.

### Impact of Graphical Fidelity and Frame-Time Stutter in aFirst-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte, 2026)
Sections: Player Performance / Summary / Discussion. Scores: student 0.99, advisor 0.95.

In Figure 7, the x-axes are the spike magnitudes and each subplot corresponds to a graphics setting. In Figure 8, the x-axes are the graphics settings and each subplot corresponds to a spike magnitude.

From Figure 7, scores tend to decrease as spike magnitude increases. For most graphics settings, rounds without stutter (0 ms) have the highest scores, with scores dropping for 225 ms spikes and further for 675 ms spikes. The downward trend is visible across all settings, indicating that large frametime spikes make it harder for players to maintain performance.

4.2.2 Accuracy. Accuracy is the percentage of fired shots that hit an enemy. Figures 9 and 10 show the accuracy results. As before, Figure 9 plots accuracy versus spike magnitude for each graphics setting, while Figure 10 plots accuracy versus graphics setting for each spike magnitude.

Overall, accuracy is less sensitive to configurations than score. In Figure 9, there is a small downward trend in accuracy as spike magnitude increases, but the changes are modest and the error bars overlap for most conditions. This suggests that while large frametime spikes can slightly reduce hit rate, players are still able to aim about as accurately, even with frametime spikes. Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms, statistically significant for paired t-test, t(20) = 3.02, p = .0068, with a medium effect size (𝑑𝑧= −0.66). One possible explanation for this is that players tend to reduce their mouse speed to maintain accuracy, meaning that when frametime spikes were thrown, players slow down mouse movements to gain a steadier hand. Analysis confirms total mouse movement decreases from 59.3 degrees/s for 0 ms to 53.8 degrees/s for 675 ms, t(20) = 4.04, 𝑝= .00064, 𝑑𝑧= −0.88, and remains significant with a Bonferroni correction (𝑝= .0057).

Overall, players reported lower perceived quality when all settings were turned off and for rounds with frametime spikes. For smoothness, players reported decreased smoothness for rounds with frametime spikes, but graphics settings had no effect on perceived smoothness. Player scores were impacted by frametime spikes but remained unaffected by changes in graphics settings. Paired t-test results are reported in Table 5.

Graphics settings had clear effects on how players perceived the game, but little effect on how they performed. Players consistently rated higher-fidelity settings (e.g., textures, VFX, lighting) as having better visual quality, and these preferences held across all frametime spike magnitudes. In other words, players noticed and appreciated visual improvements, but these changes did not translate into measurable differences in score or accuracy.

Performance was instead dominated by frametime spike magnitudes. Across all graphics settings, scores dropped as spikes increased from 0 ms to 675 ms, and accuracy declined slightly as well. Distance travelled by the player avatar per round also increased as spike magnitude increased, suggesting that players move more during rounds with frametime spikes as they try to get away from enemies. This trend remained mostly consistent across different graphics configurations, showing that graphics quality does not meaningfully help or hurt a player’s ability to shoot, aim, or survive.

### Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26, 2026)
Sections: Player Experience / Summary / LIMITATIONS / CONCLUSION. Scores: student 1.00, advisor 0.95.

Figure 13b compares these playability scores with Lead Rush smoothness ratings over the shared 7–30 f/s range. Both datasets show higher ratings at 15 f/s than 7 f/s, and higher ratings at 30 f/s than 15 f/s, albeit the playability scores are slightly lower than the smoothness scores for the same frame rates.

This section makes an additional scientific contribution in answering the question: are results from previous experiments confirmed by our experiments? While our work is not a reproduction of any single prior study, it does allow us to make a comparison of results from studies that had similar methodologies. Such comparisons of results done by independent studies are valuable for generalizing findings beyond the experience of any individual experiment. Our comparative analysis confirms that performance results degrade similarly across studies, albeit with a notable difference in a VR task. Likewise, trends in player experience also align, although the trends may depend upon the specific questions asked of participants. Together, these comparisons provide for a stronger confirmation of trends than the results individually.

Our study is designed to achieve consistent, fixed frame rates in order to assess the effects of frame rate precisely. In practice, for many games and game systems, the frame rates fluctuate over time due to factors such as system load, network conditions, and game-state complexity, which may alter the fixed frame rate effects in our study.

Our game was also deliberately focused on only the gameplay core to a FPS game – moving and shooting in combat with a single enemy. However, most commercial FPS games are more complex, with diverse mechanics, environments, and player interactions that can influence player performance and experience. Our study also only used a fully automatic rifle, while most FPS games offer weapons with different characteristics (e.g., firing rates, damage, bullet spread), giving players an opportunity to adjust their strategies with frame rate. More precise weapons (e.g., sniper rifles) may be more sensitive to lower frame rates and, possibly, may benefit more from higher frame rates.

Our study relied upon users providing truthful responses to a smoothness question after only one minute of gameplay, before the frame rate switches in the next round. That was deemed long enough in our pilot tests, but in actual games, users may become acclimated to a given frame rate when playing for a longer time, possibly adjusting the QoE scores up or down from those we record.

While frame rates with 60 f/s are common among PCs and similar devices, many gamers seek systems with higher frame rates – 120 f/s, 144 f/s, and even 240 f/s. This is especially true for players who push for technologies that improve their experience and provide a competitive edge. In particular, first-person shooter (FPS) game players often drive display and input-latency improvements given the prevalence of FPS titles in esports. Higher frame rates provide smoother visuals and lower input latencies, but likely have diminishing returns as technologies push the limits of human perception and performance.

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

### Lower is Better? The Effects of Local Latencies on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-lag-21, 2021)
Sections: CONCLUSION. Scores: student 0.99, advisor 0.99.

Specifically, player scores at 25 ms average 20% higher than player scores at 125 ms, an equivalent of 5 additional kills or 10 additional assists in a 4 minute game. Over this same range, Quality of Experience (QoE) increases by about the same amount (20%), with the QoE at 125 ms being about 3 (out of 5) and the QoE at 25 ms being about a point better at 4. These same latency reductions impact play with sniper rifles more than automatic rifles, the former weapon requiring more precision than the latter. Latency differences result in different impacts on play characteristics, too, with sniper rifle players shooting less at higher latencies and automatic rifle players shooting more. The results apply to local latencies, typical of high-end to mid-range personal computers. They also pertain to cloud-based game streaming systems with low latencies (e.g., due to edge-clustering), an increasingly important area for commercial game systems and game development.

Future work may investigate additional aspects of First-Person Shooter games. Specifically, the low-end of our latency range (25 ms and 50 ms) can be investigated to better understand the differences for the sniper rifle versus the automatic rifle – sniper rifle performance appears to be the same from 50 ms to 25 ms while the automatic rifle performance is not. We intentionally sought out experienced CS:GO players, but further analysis of how experience with a game alters the impact of latency may help fine-tune latency models CITE and the understanding of latency impact. Related to this, our skill criteria for participation was primarily time spent playing CS:GO, but assessing player skill in a game is more nuanced. Analysis of our self-rating data, shown previously to correlate with performance CITE, including self-rating with a weapon, and external CS:GO rankings in relation to player performance and QoE are warranted. Other future work can explore latency’s impact on players over a broader range of player skills (i.e., non-expert gamers) and player versus player, rather than player versus bots as in our study. While we studied the two most popular weapon types – automatic rifles and sniper rifles – other weapon types (e.g., shotguns) have different characteristics, such as an area of effect, that likely influence the impact of latency.

Other future work could apply the same methodology used in our paper to other game genres that are popular with competitive, esports players – e.g., Multiplayer Online Battle Arena (MOBA) games like DOTA 2 (Valve, 2013) and League of Legends (Riot Games, 2019) and Real-Time Strategy (RTS) games like Starcraft (Blizzard, 1998). Possible extensions include independent variables of network latencies and latency compensation techniques, and evaluation of latency’s impact on different input and output devices – e.g., game controllers, TVs, touchscreens, and virtual reality.

### Reflex - An Open-source Tool for Measuring Human Reaction Times (C-Conf-2025_reflex-qomex-25, 2025)
Sections: EVALUATION / SUMMARY. Scores: student 0.97, advisor 0.99.

The user studies are:

• Study 1: “Lower is Better? The Effects of Local Latencies on Competitive First Person Shooter Game Players” CITE

• Study 2: “The Impact of Latency on Navigation in a First-person Perspective Game” CITE

• Study 3: “The Effects of Network Latency on Competitive First-person Shooter Game Players” CITE

• Study 4: “Datasets: Moving Target Selection with Delay” CITE

• Study 5: “The Effects of Network Latency on Counter-strike: Global Offensive Players” CITE

• Study 6: “Effects of Adaptive Time Delay on Quality of Experience in First Person Shooter Games” CITE

• Study 7: “Pushing the Limits? Frame Rate Benefits to Players for up to 500 Hz in First-person Shooter Games” CITE

• Study 8: “Timing Matters: The Impact of Event-Specific Frametime Spikes in First-person Shooter Games” CITE Each study had participants use Reflex after signing an informed consent, but before the main game tests from the study. We compute the reaction time for each user as the mean of their Reflex samples. We then summarize the distribution of reaction times, one per user, via a boxplot clustered by study. Figure 2 depicts these boxplots for the 8 user studies. The x-axis is the study number with the number of participants in parentheses shown underneath, and the y-axis is the reaction time. Each box depicts quartiles and median for the distribution, the whiskers span from the minimum to the maximum, and the white circles show the means. From the graph, reaction times for all studies are low compared to the general population (typically, around 300 ms), explained since all 8 studies solicited participation from game players and gamers tend to have reaction times that are lower than the population mean. All studies have slightly skewed distributions – means above the median – typical of human performance data with a hard lower bound but a potentially large upper bound. Studies 2 and study 3 have distributions that are somewhat higher than the other studies, explained by the large number of beginner gamers in the sample pool. Studies 4 - 7 have similar reaction time distributions with an average of about 220 ms. The variance across studies can be attributed to differences in study methodologies and participant demographics. For instance, some studies included a screening process to recruit experienced FPS players, while others did not, resulting in relatively more casual or beginner participants. These factors affect the overall distribution and spread of reaction times.

Detailed demographic data and experimental procedures for each study are available in the public repository for further analysis:

URL While we use mean reaction times to illustrate one possible use of Reflex data, other statistics (e.g., median, minimum) may offer additional insights – the full dataset is available in the repository for just such further analysis.

For applications that require quick reflexes, such as first-person shooter games, reaction times can be a key determinant for performance. Currently, most available tools to measure reaction times are difficult for researchers to use in user studies, either online-only, not being configurable or not providing the raw results.

This paper presents Reflex, a tool we designed and developed for measuring participant reaction times as part of a user study.

Reflex is implemented as a Javascript application, allowing it to run locally in a standard Web browser, and provides raw data of participants’ reaction times for further analysis. Reflex and the dataset from eight user studies are available via public git repositories. Analysis of the Reflex results for the 300 participants (mostly gamers) indicate that their average reaction time is about 50 ms faster than reaction time measurements reported for the general populace from online tools CITE.

Although Reflex is introduced in the context of digital game user studies, it can also be used to provide meaningful participant data for other studies where reaction time measurement is relevant. Reflex does not tie the reaction time to games user research through spatial relationship CITE. Exploring this direction in future work could enhance its contribution to the games user research community, especially for FPS and RTS games.

### The Interplay Between Delay and Device in a Moving Target Selection Game (C-Conf-2024_lag-vr-pc-tab-cog-24, 2024)
Sections: DISCUSSION / LIMITATIONS AND FUTURE WORK / CONCLUSION. Scores: student 0.97, advisor 0.98.

Our results should generalize to games with these, and similar, actions, but may not hold for the effects of latency across devices for other actions.

There are several ways in which our study can be expanded to provide for more general application.

Our target selection game adds delay at the input device and while this represents local delay and mimics delays for cloud-based game streaming, traditional network games often experience network delay differently. With network delay only, game devices can still act on input immediately even as the input results travel to/from the server. Related to this, many games use latency compensation to mitigate network delays and some of these techniques are even applicable to local delays CITE. Future work can expand the type of delays tested with different latency compensation techniques.

Our target selection task includes both stationary and moving targets, but all target motion is simple with constant speeds and predictable changes to direction. Conversely, many game-related target selection tasks involve unpredictable movements, e.g., aiming for a target that jukes left or right. Future work could elaborate on the game parameters, such as target selection motion CITE, and compare those effects across devices.

Many target selection tasks include tracking, where the player keeps a lock on the opponent (e.g., to hit a target multiple times). Target tracking is likely similar in some regards to target selection, but the user adjustments with delay may be different. The already large number of experimental conditions prevented us from expanding our actions tested, but additional studies could try out other game-related tasks.

Similarly, games often present more complex scenarios, such as a) multi-player, where players may be cooperating or competing to select targets first, or b) in-game strategies that affect target selection – e.g., in shooter games, players may have a choice of weapon types with different target selection abilities such as precision or fire rate.

Our local delay measurements only used 5 samples on each device due to the difficulty of the high speed camera approach. Alternate approaches with specialized hardware CITE may provide measurements of comparable accuracy but yield more samples.

Most of our participants made heavy use of a PC and mouse, but used tablets less frequently and VR very infrequently. Hence, the findings may be different for population groups that are more experienced with VR and/or tablets.

While the results did not reach significance at the lowest delays, other studies found significance for even smaller gaps in latency (e.g., CITE, CITE). This may be because those those studies had up to hundreds of measurements for each conditions, compared to our two measurements per condition. The non-latency parameters (e.g., device, task difficulty) have a massive impact on time but differences at low delays may be dominated by noise from the other controlled variables.

Game players have a variety of devices to choose from, from the traditional PC to the handheld tablet, and even fully immersive VR. Unfortunately, delay can degrade performance and subjective experience during gameplay on any device, and there is still a lack of knowledge on how this impact may differ between devices.

In our user study, we ran a controlled experiment where 30 participants played over 50 rounds on a PC, on a tablet, and in VR. We compared performance and QoE across controlled amounts of delay in a target selection game running on three devices with distinct inputs: a PC with a mouse, a tablet with touch and VR with a game controller. Analyses of the results uncovered significant effects of delay and device on player performance, along with a significant interaction that suggests a mediating effect of the device’s interaction mode on the detrimental impact of delay. Although the subjective experience remained more or less the same across all conditions, VR did stand out as the most immersive device.

### User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24, 2024)
Sections: LIMITATIONS AND FUTURE WORK / CONCLUSIONS. Scores: student 0.95, advisor 0.99.

Future work could gather frame jitter values “in the wild” as traces and replay the frame jitter values observed in a testbed experiment.

The lack of familiarity of some of our users with the games tested could affect the QoE ratings. Previous work CITE shows that players with more skill in a game are more sensitive to network perturbations, and this could hold for game familiarity and frame jitter. Future studies could control for user familiarity with the games under test.

The studies all used a single QoE question for the assessment. Future research could investigate the effects of frame jitter with a more comprehensive assessment of QoE, perhaps using tools such as the Gaming Input Quality Scale (GIPS) questionnaire CITE. While the study format used here with questions after a short game round would need to change, the multiple-question approach could offer additional information useful for improving QoE in game systems with frame jitter.

The QoE models presented here focus on frame jitter, but consider interactivity necessary for users to play the games. However, missing is any additional system latency, say, that may arise from networking delays. Other factors like visual effects CITE and control-display gain CITE could also influence QoE. Future work could study frame jitter combined with other factors where there may be confounding effects on QoE.

Computer games continue to push the boundaries of display technologies with better graphics and higher frame rates. This often results in frames displayed with inconsistent timing (frame jitter). Cloud-based game streaming, in particular, can have frame jitter as rendered frames must also traverse the network before being rendered. While it is well-known that higher, smoother frame rates for games provide a better QoE than lower frame rates, how frame jitter display is perceived by users is not well-known. Predicting QoE with frame jitter can help gamers, game developers and game system developers with understanding and improving the experience for players and also practitioners of interactive media.

Our paper presents results from four different user studies that assess game player QoE with frame jitter, testing 11 games with a variety of visual and interactive characteristics, using 3 different techniques to control frame jitter across 30 different settings with both cloud-based and traditional game systems. Over 130 participants played short rounds with different frame jitter characteristics, providing QoE opinions each round via a survey.

Analysis of the results shows the frame time standard deviation and interrupt magnitude are good predictors game player QoE (𝑅2 of 0.92 and 0.91, respectively), with linear models being the most parsimonious. The models fit most individual games well, too, despite the differences in the visuals across the games tested. While average frame rate is also a good overall predictor of game player QoE, it fails to accurately predict QoE for some games. Average frame rate and interrupt magnitude may also slightly overfit the data. Interrupt frequency is not a good predictor of QoE and, contrary to previous recommendations CITE, a model based on frame rate floor is not effective at predicting QoE for all games and game conditions.

### The Effects of Network Latency on Counter-strike: Global Offensive Players (C-Conf-2022_csgo-net-22, 2022)
Sections: LIMITATIONS / CONCLUSIONS. Scores: student 0.99, advisor 0.99.

This is fairly representative of our sample pool, but that is because our university has considerably more males than females. More importantly, our results may not represent the performance of female players in CS:GO. Similarly, our participants are young and, while again representative of our sample pool, span a considerably narrower range compared to CS:GO players overall.

Our user study intentionally assess the effects of latency on individual player performance. However, CS:GO is often a team game, where groups of players (typically 5 per team) work together to defeat the opposing team. The impact of latency on CS:GO team efforts, perhaps even team strategies, was not assessed.

Serious game players often customize the software settings on their computers and games to suit their personal play preferences. For example, players may alter the mouse sensitivity or change the graphics resolution from the system defaults. These custom changes presumably improve the specific player’s experience and may improve their performance. However, we did not allow any personal changes to the computer or game settings since such customizations create a difference in test conditions between users.

CS:GO games normally have only human players and not AI-controlled bots, so absolute player performance numbers may differ for human versus human games. However, the relative effects of network latency should be similar since the AI-controlled avatars move with the same game physics as do human-controlled avatars, with the primary differences in aiming and firing speeds, impacting player deaths only, not accuracy nor score (kills, assists).

Network latency has been shown to degrade player performance for many games by making it take longer for a game action at a client to be updated by the Internet game server. While the effects of network latency have been studied for many games, in general, and for FPS games, specifically, what is not known is the impact of low-levels of network latency and latency impact differences based on weapon type. Understanding the effects of latency on a game, and for an FPS game, understanding the effects of latency based on weapon, is important for: a) players to adjust playstyles appropriately (e.g., to choose an appropriate weapon) or to decide to upgrade their system (e.g., get a low-latency network connection), and b) developers in order to deploy latency compensation techniques when appropriate and motivate engineering that might decrease network latency.

This paper presents results of a forty-two (42) person user study that evaluates the effects of latency on players of the popular FPS game Counter-strike: Global Offensive (CS:GO) (Valve, 2012). We setup a testbed that controls network latency, collecting objective data (from game logs recording player actions and performance) and subjective data (QoE, via post-round surveys). Each of the 42 participants played a customized game mode of CS:GO for about 1 hour total, experiencing 11 different network latency conditions, with network round-trip times ranging from 0 to 100 milliseconds.

Analysis of the results shows player performance – encompassed by accuracy, score and movement – is significantly impacted by network latency.

As a take-away, an additional 100 milliseconds of network latency reduces both score and accuracy by about 15% for the AK-17 assault rifle. However, the impact of latency on score and accuracy is less pronounced for the Nova shotgun. For player movement actions, latency has similar effects for both the assault rifle and shotgun. With 100 milliseconds of network latency, QoE degrades by about 11%, from a high of 4.5 (on a 5 point scale) down a half a point to about 4.0 at 100 milliseconds.

Future work could explore the effects of latency on other weapon types common to FPS games, such as a sniper rifle, pistol or hand-held weapon, such as a knife. Another alternative plan could use our methodology on other games (e.g., the FPS game Valorant), or even other game genres and game platforms, such as cloud-based game streaming systems (e.g., Google Stadia). In both cases, there is also merit in additional study on the effects of latency compensation CITE – e.g., time warp or extrapolation.

### The Effects of Network Latency on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-net-21, 2021)
Sections: LIMITATIONS / CONCLUSIONS. Scores: student 1.00, advisor 0.99.

Most CS:GO games use only human players and not AI-controlled bots, as in our study. However, the relative effects should be similar since latency affects aiming and shooting.

Many gamers seek faster network connections, but how much low-end network latencies benefit competitive players is not well-known. Understanding the impact of network latencies may help better inform gamers about network connections and motivate developers and researchers to devise systems to mitigate latency for games and game-like applications.

We study the effects of latency on competitive First-Person Shooter (FPS) game players. We setup a testbed for Counter-strike: Global Offensive (CS:GO) CITE – a popular FPS game used in esports – with four levels of network latency (25, 50, 100 and 150 milliseconds). Twenty-five (25) highlyexperienced CS:GO players participated in a user study, each playing 8 rounds of CS:GO with 4 different latency conditions both with and without latency compensation. In total, the study provides over 10 hours of gameplay with objective player performance data (accuracy and score) via logs and subjective opinion data (Quality of Experience – QoE) via surveys.

Analysis of the results shows that across the range of network latencies studied, player performance and quality of experience both improve linearly as latencies decrease from 150 ms to 25 ms. Specifically, player accuracy at 25 ms is about 3% higher than player accuracy at 150 ms, and scores are 17% higher over the same range, an equivalent of about 1 additional kill or 2 additional assists per minute of gameplay. Over this same range, latency compensation improves player accuracy by about 3-4% and score per minute by about 1.5 points. From 150 ms to 25 ms, Quality of Experience (QoE) increases by about 25%, with the QoE at 150 ms being about 3.3 (on a 5 point scale) and the QoE at 25 ms being about a point better at 4.2.

Future work may investigate additional aspects of latency and FPS games, including a broader range of player skills (i.e., non-expert gamers), player versus player (rather than versus bots), and other weapon types (e.g., shotguns). Possible extensions also include more latency compensation techniques and different input and output devices – e.g., game controllers, TVs, touchscreens, and virtual reality.
