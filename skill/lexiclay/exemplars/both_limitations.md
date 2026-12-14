# Exemplars in both voices: limitations
Authentic passages (about 500 words each) that the dev model scores at 0.93 or higher on BOTH the student profile and the advisor profile, held out from training.
Use them when a draft scores well for one author and low for the other (module 11, section 5.6): they show
text that reads as both. Never copy sentences (the copy guard removes 7-word overlaps).

## From the student's first-author papers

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

### Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26, 2026)
Sections: Player Experience / Summary / LIMITATIONS / CONCLUSION. Scores: student 1.00, advisor 0.95.

Figure 13b compares these playability scores with Lead Rush smoothness ratings over the shared 7–30 f/s range. Both datasets show higher ratings at 15 f/s than 7 f/s, and higher ratings at 30 f/s than 15 f/s, albeit the playability scores are slightly lower than the smoothness scores for the same frame rates.

This section makes an additional scientific contribution in answering the question: are results from previous experiments confirmed by our experiments? While our work is not a reproduction of any single prior study, it does allow us to make a comparison of results from studies that had similar methodologies. Such comparisons of results done by independent studies are valuable for generalizing findings beyond the experience of any individual experiment. Our comparative analysis confirms that performance results degrade similarly across studies, albeit with a notable difference in a VR task. Likewise, trends in player experience also align, although the trends may depend upon the specific questions asked of participants. Together, these comparisons provide for a stronger confirmation of trends than the results individually.

Our study is designed to achieve consistent, fixed frame rates in order to assess the effects of frame rate precisely. In practice, for many games and game systems, the frame rates fluctuate over time due to factors such as system load, network conditions, and game-state complexity, which may alter the fixed frame rate effects in our study.

Our game was also deliberately focused on only the gameplay core to a FPS game – moving and shooting in combat with a single enemy. However, most commercial FPS games are more complex, with diverse mechanics, environments, and player interactions that can influence player performance and experience. Our study also only used a fully automatic rifle, while most FPS games offer weapons with different characteristics (e.g., firing rates, damage, bullet spread), giving players an opportunity to adjust their strategies with frame rate. More precise weapons (e.g., sniper rifles) may be more sensitive to lower frame rates and, possibly, may benefit more from higher frame rates.

Our study relied upon users providing truthful responses to a smoothness question after only one minute of gameplay, before the frame rate switches in the next round. That was deemed long enough in our pilot tests, but in actual games, users may become acclimated to a given frame rate when playing for a longer time, possibly adjusting the QoE scores up or down from those we record.

While frame rates with 60 f/s are common among PCs and similar devices, many gamers seek systems with higher frame rates – 120 f/s, 144 f/s, and even 240 f/s. This is especially true for players who push for technologies that improve their experience and provide a competitive edge. In particular, first-person shooter (FPS) game players often drive display and input-latency improvements given the prevalence of FPS titles in esports. Higher frame rates provide smoother visuals and lower input latencies, but likely have diminishing returns as technologies push the limits of human perception and performance.

### Pushing the Limits? Frame Rate Benefits to Players for up to 500 Hz in First Person Shooter Games (C-Conf-2025_fps-500-25, 2025)
Sections: LIMITATION / CONCLUSION. Scores: student 1.00, advisor 0.97.

Our study is designed to achieve consistent, fixed frame rates in order to assess the effects of frame rate precisely. In practice, for many games and game systems, the frame rates fluctuate due to factors such as system load, network conditions, and game-state complexity, which may outweigh or even mitigate the fixed frame rate effects in our study.

Our game was also deliberately focused on only the gameplay core to a FPS game – moving and shooting in combat with a single enemy. However, most commercial FPS games are more complex, with diverse mechanics, environments, and player interactions that can influence performance and experience. Our study also only used a fully automatic rifle, while most FPS games offer weapons with different characteristics (e.g., firing rates, damage, bullet spread), allowing players to adjust their strategies with frame rate. More precise weapons (e.g., sniper rifles) may be more sensitive to lower frame rates and, possibly, may benefit from higher frame rates.

Our study relied upon users providing truthful responses to a smoothness question after only one minute of gameplay, before the frame rate switches in the next round. That was deemed long enough in our pilot tests, but in actual games, users may become acclimated to a given frame rate when playing for a longer time, possibly adjusting the QoE scores up or down from those we record.

Higher frame rates provide for a smoother visuals and lower input latency, but likely have diminishing returns as technologies push the limits of human perception and performance. This study explores the effects of frame rate on player experience, performance, and behavior using a bespoke first person shooter (FPS) game, Lead Rush. Lead rush provides core FPS gameplay and is specifically designed and implemented to provide consistent, frame rates from a low of 7 f/s to an ultra-high 500 f/s. A total of 44 participants each played 24 one-minute rounds of Lead Rush at 12 different frame rates, ranging from 7 f/s to 500 f/s, with objective data collected on player performance (e.g., score) and subjective data gathered on player quality of experience (e.g., perceived smoothness).

The results show that player performance improves sharply from 7 f/s through 90 f/s, but sees little benefit for frame rates higher than 120 f/s. Player smoothness-based QoE also has a dramatic rise from 7 f/s through 90 f/s, but also increases slightly through the full range of frame rates tested (i.e., up to 500 f/s). Perception of low and high frame rates is likely enhanced by more frequent mouse movements, with higher skilled players moving the mouse more than lower skilled player. These results can help inform esports researchers towards systems that have both real and perceived benefits, and provide players guidance for system purchases and upgrades.

Future research could look at how ultra high frame rates affect other game genres that need precise timing, like racing, rhythm, or fighting games, to better understand impact on player experience, performance, and behavior. Display sizes may have a confounding effect on frame rates, too, so studies with larger monitors with higher resolutions as well as smaller monitors with lower resolutions could be worthwhile.

### Effects of Network Latency on the Peekers Advantage in First-person Shooter Games (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag, 2024)
Sections: DISCUSSION / LIMITATIONS / CONCLUSION. Scores: student 0.99, advisor 0.99.

Given there are apparent differences in the performance of each, user studies of FPS games – which typically do not have a competitive aspect in that participants get the same “benefits” no matter their performance – should take this into consideration.

While our encounters featuring a peeker taking a corner held by a defender is a common, fundamental occurrence in FPS games, in our scenario the defender cannot move, unlike in most games. The restriction on movement for the defender was deliberate so as to force players into roles (peeker or defender) whereas in encounters in typical FPS game play the roles may be fluid with the defender and peeker trading roles once an encounter begins.

In order to emphasize controlled aiming and shooting, our weapon is hit-scanned (rather than firing a propagated projectile) and with a relatively low rate of fire. Results for projectile weapons (e.g., a rocket launcher) or rapid fire weapons (e.g., a machine gun) may be different.

The FPS experimentation platform we used in our study – First Person Science (FPSci) – has limited graphics, favoring fast frame rates and low latency over graphical quality. While this makes it useful for user studies with latency, such as our work, higher quality graphics including various lighting and particle effects may change encounter performance. In particular, direct target model intersections for hit detection used in FPSci – a simple cylinder shaped avatar and hitbox in our case – are less complex than most commercial FPS games where avatar hit boxes consist of several smaller hit regions and hitting different regions has a different effect (e.g., a shot to the head being different than a shot to a limb). Related to this is the audio feedback in our experiments being limited, providing a weapon fire sound effect but with no clear differentiation for a hit sound effect and, more importantly, no sound effects for footsteps where a keen-eared defender might otherwise hear an approaching peeker.

The growth and popularity of online games and esports – the FPS genre specifically – provides an opportunity to study skilled players to better understand how they interact with computers and perform under different system conditions.

The effects of latency on player performance has been well-studied, but typically has been done for the whole game or done by isolating a specific game action, such as aiming and shooting or navigation. Missing is detailed analysis of player-versus-player encounters and a comparison of performance at different levels of competitive intensity.

Our paper studies the peeker’s advantage where the peeking player attacks the defending player around a corner – an encounter between two players fundamental to most FPS games. The advantage the peeker gets has been presumed to be due to latency, but the confirmation and extent of this advantage has not been studied.

To begin to address this, we conduct a user study with a custom FPS game mode and map so as to isolate players into either the peeker or defender role and control latency and peeker distance from the corner.

A follow-on study with a subset of users from the original study in a tournament allows for comparison of a competitive match versus a casual environment.

Analysis of data from 24 users shows the peeker’s advantage is primarily affected by the defender’s latency and less affected by the peeker’s latency. The peeker’s advantage is the greatest when the peeker is furthest from the corner. When the same participants play in a tournament, there is more “action” each round and the matches are significantly more competitive.

Future work includes exploring some of the limitations mentioned in Section 6, including alternate weapons, moving defenders and incorporating better graphics and sound effects. Determining more precisely when and why latency differences matter – a “tipping point” – may also be useful future work to understand

### The Effects of Network Latency on the Peeker's Advantage in First-person Shooter Games (C-Conf-2024_peeker-fdg-24, 2024)
Sections: DISCUSSION / LIMITATIONS / CONCLUSION. Scores: student 0.99, advisor 0.98.

The tournament data illustrates that differences likely exist between casual FPS matches, where there is little riding on the outcome, and more serious matches where the outcome has consequences – in our case, elimination from the tournament. Most commercial FPS games offer both – game modes where players can practice their skills or simply play and have fun without affecting their status, and competitive play where the outcome changes their game ranking. Given there are apparent differences in the performance of each, user studies of FPS games – which typically do not have a competitive aspect in that participants get the same “benefits” no matter their performance – should take this into consideration.

While our encounters featuring a peeker taking a corner held by a defender is a common, fundamental occurrence in FPS games, in our scenario the defender cannot move, unlike in most games. The restriction on movement for the defender was deliberate so as to force players into roles (peeker or defender) whereas in encounters in typical FPS game play the roles may be fluid with the defender and peeker trading roles once an encounter begins.

In order to emphasize controlled aiming and shooting, our weapon is hit-scanned (rather than firing a propagated projectile) and with a relatively low rate of fire. Results for projectile weapons (e.g., a rocket launcher) or rapid fire weapons (e.g., a machine gun) may be different.

The FPS experimentation platform we used in our study – First Person Science (FPSci) – has limited graphics, favoring fast frame rates and low latency over graphical quality. While this makes it useful for user studies with latency, such as our work, higher quality graphics including various lighting and particle effects may change encounter performance. In particular, direct target model intersections for hit detection used in FPSci – a simple cylinder shaped avatar and hitbox in our case – are less complex than most commercial FPS games where avatar hit boxes consist of several smaller hit regions and hitting different regions has a different effect (e.g., a shot to the head being different than a shot to a limb). Related to this is the audio feedback in our experiments being limited, providing a weapon fire sound effect but with no clear differentiation for a hit sound effect and, more importantly, no sound effects for footsteps where a keen-eared defender might otherwise hear an approaching peeker.

The growth and popularity of online games and esports – the FPS genre specifically – provides an opportunity to study skilled players to better understand how they interact with computers and perform under different system conditions.

The effects of latency on player performance has been well-studied, but typically has been done for the whole game or done by isolating a specific game action, such as aiming and shooting or navigation. Missing is detailed analysis of player-versus-player encounters and a comparison of performance at different levels of competitive intensity.

Our paper studies the peeker’s advantage where the peeking player attacks the defending player around a corner – an encounter between two players fundamental to most FPS games.

The advantage the peeker gets has been presumed to be due to latency, but the confirmation and extent of this advantage has not been studied.

To begin to address this, we conduct a user study with a custom FPS game mode and map so as to isolate players into either the peeker or defender role and control latency and peeker distance from the corner. A follow-on study with a subset of users from the original study in a tournament allows for comparison of a competitive match versus a casual environment.

Analysis of data from 24 users shows the peeker’s advantage is primarily affected by the defender’s latency and less affected by the peeker’s latency. The peeker’s advantage is the greatest when the peeker is furthest from the corner. When the same participants play in a tournament, there is more “action” each round and the matches are significantly more competitive.

Future work includes exploring some of the limitations mentioned in Section 6, including alternate weapons, moving defenders and incorporating better graphics and sound effects. Determining more precisely when and why latency differences matter – a “tipping point” – may also be useful future work to understand

### Effects of Adaptive Time Delay on Quality of Experience in First Person Shooter Games (C-Conf-2024_adaptive-fdg-24, 2024)
Sections: Quality of Experience / DISCUSSION AND LIMITATIONS / CONCLUSION. Scores: student 1.00, advisor 0.98.

Figure 7 shows user acceptance versus QoE rating. From the graph, there’s more variation in acceptability for lower QOE scores (1-2.5). Acceptance rates increased from 0 to 0.6 as QoE scores rose from 1 to 2.5, suggesting users were more likely to view the game favorably as QOE improved from low to mid-range. Most users found the experience acceptable as QoE increased above 3.0.

On the surface, adaptive time delay should be better for player performance and experience than fixed time delay since the average latency is lower. However, since the latency adapts frequently – i.e., goes from low to high and back – as players interact, the actual benefits are less clear. In some cases, the varying latency values caused by adaptation may be worse for players than a fixed latency.

The results show both of these aspects. Adaptive time delay provides for better QoE than does fixed time delay. However, the benefits are slightly worse than would be for a fixed (i.e., constant) latency at the average adaptive value. This indicates that the first aspect of adaptive time delay – that the player experience for fixed time delay can be improved – can be realized. The second aspect of adaptive time delay – that players with different network latencies can have a fair gaming experience – is our current, ongoing work.

A limitation of the current work is that the Zombiefield game is single player. Thus, while it does provide for assessment of adaptive versus fixed time delay, it only emulates an FPS game with player-to-player interactions. Moreover, Zombiefield has only one weapon – a fully automatic rifle – whereas typical FPS games have multiple weapon choices, which players may switch to based on their network latency. Zombiefield has only one map, too, whereas typical FPS games are played over a range of maps styles, the size and terrain may impact latency’s effects.

Network latency significantly affects player experience in FPS games, degrading responsiveness and fairness for PvP encounters. To address unfairness, time delay adds a fixed amount of latency to players with low latency to bring their total latency on par with players with the highest latency. While fair, this degrades the low-latency player experience even when they are not interacting with high-latency players. We propose adaptive time delay, a form of time delay where equalizing latency is only added to a low-latency player when interacting with a higher-latency player. We evaluate the potential benefits of adaptive time delay to player Quality of Experience (QoE), leaving the impacts on fairness as future work.

A 38-person user study had participants play short rounds of our bespoke FPS game Zombiefield, each round with different amounts of latency and compensation (fixed time delay, adaptive time delay or none). Analysis of the results indicates adaptive time delay has the potential to improve player quality of experience over fixed time delay. Our current ongoing work is to assess adaptive time delay in a PvP FPS game setting, where latency is added gradually only when the players can interact (e.g., see and shoot each other).

## From the advisor's and the lab's papers (2018 and later)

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

### L33t or N00b? How Player Skill Alters the Effects of Network Latency on First Person Shooter Game Players (C-Conf-2021_csgo-skill-21, 2021)
Sections: Quality of Experience / LIMITATIONS / CONCLUSION. Scores: student 1.00, advisor 0.99.

Figure 7 depicts the results. The x axis is the network latency in milliseconds and the y axis is the rating. The points are the means for all users for that latency condition, bounded by 95% confidence intervals. The dashed lines are linear regression fits through the mean values. The blue represents the higher-skill group and the red represents the lower-skill group. The linear regressions fit the means well for both groups, with R2 0.80 and p = .105 for the lower-skill group and R2 0.99 and p = .007 for the higher-skill group.

Visually, the QoE values are similar for the two groups at 25 milliseconds of latency, but the impact of latency is greater for the higher-skill group than the lower skill group as evidenced by the steeper slope. As a take-away, an increase in network latency by 100 ms degrades QoE by about 0.3 points on a 5-point scale for lower-skill players, and 0.6 points for higher-skill players – network latency has twice the impact on QoE for the higher-skill players.

Our user study intentionally focuses on the effects of latency on individual player performance. However, as noted in Section 3, CS:GO is often a team game, where groups of players (typically 5 per team in esports) work together to defeat the opposing team. The impact of latency on CS:GO team efforts, perhaps even team strategies, was not assessed.

Our study has only 11 players in the lower-skill group. While this is more than some other published studies of player skill and games, the small sample size limits the statistical power of the results.

As noted in Section 4, our study is skewed towards males (no females participated). While this may reflect the gender breakdown of FPS games today, the results may not be indicative of female performance in competitive FPS games.

Our study intentionally isolated CS:GO play to a single weapon type only – the most popular CITE AK-47 rifle – whereas players typically can choose from a variety of weapons with different firing rates, magazine capacities and damages inflicted.

Most CS:GO games use only human players and not AI-controlled bots. While it is likely that the absolute scores observed would differ for users pitted against human players, the relative effects should be similar since the latency affects the ability to aim and shoot (thus, score and accuracy).

Many game players pay attention to network latencies (“ping” times to gamers), but how much network latencies impact players based on skill is not well-known. Understanding the impact of network latency by player skill may better inform gamers about the need to upgrade their network connections and motivate developers and researchers to devise tools and systems to mitigate network latency for games and game-like applications.

We study the effects of network latency on the first-person shooter (FPS) game Counter-strike: Global Offensive (CS:GO) (Valve, 2012) comparing and contrasting two groups of players: higher-skill – those with extensive FPS experience and considerable CS:GO experience, and lower-skill – those with extensive FPS game experience but little or no CS:GO experience.

We setup a testbed that allowed for CS:GO play with controlled amounts of latency, gathering objective data (player performance) through logs and subjective data (Quality of Experience) through surveys. Thirty-six (36) users (25 higher-skill and 11 lower-skill) each played rounds of CS:GO with four different latency conditions: 25, 50, 100 and 150 milliseconds.

Based on our analysis, network latency has more impact – both player performance and player Quality of Experience – on higher-skill players than on lower-skill players. In general, for CS:GO with 25 milliseconds of network latency: (A) for higher-skill players, an increase of 100 ms of network latency decreases accuracy by 2.2 percent, score by 2 points per minute, and QoE by 0.6 points (out of 5), while (B) for lower-skill players, an increase of 100 ms of network latency decreases accuracy by 1.5 percent, score by 0.4 points per minute and QoE by 0.3 points. Put it another way, for higher-skill players network latency has fifty-percent more impact on accuracy, five-times the impact on score, and twice the impact on QoE than for lower-skill players.

Future work may compare the performance and QoE of players in different skill pools and for additional game aspects and configurations, such as local latency (rather than network latency), player versus player (rather than versus bots), other weapon types (e.g., snipers), and team composition (considering team skill).

### The Effects of Network Latency on Counter-strike: Global Offensive Players (C-TR-2021_21-08-the-effects-of-network-latency-on-counte, 2021)
Sections: Quality of Experience / LIMITATIONS / CONCLUSIONS. Scores: student 0.98, advisor 0.99.

As a take-away, latency degrades player QoE by 0.5 point for each 100 ms on a 5-point scale, and the degradation is similar for both weapons.

Only 5 of the participants in our study were female, and the rest were male. This is fairly representative of our sample pool, but that is because our university has considerably more males than females. More importantly, our results may not represent the performance of female players in CS:GO. Similarly, our participants are young and, while again representative of our sample pool, span a considerably narrower range compared to CS:GO players overall.

Our user study intentionally assess the effects of latency on individual player performance. However, CS:GO is often a team game, where groups of players (typically 5 per team) work together to defeat the opposing team. The impact of latency on CS:GO team efforts, perhaps even team strategies, was not assessed.

Serious game players often customize the software settings on their computers and games to suit their personal play preferences. For example, players may alter the mouse sensitivity or change the graphics resolution from the system defaults. These custom changes presumably improve the specific player’s experience and may improve their performance. However, we did not allow any personal changes to the computer or game settings since such customizations create a difference in test conditions between users.

CS:GO games normally have only human players and not AI-controlled bots, so absolute player performance numbers may differ for human versus human games. However, the relative effects of network latency should be similar since the AI-controlled avatars move with the same game physics as do human-controlled avatars, with the primary difference aiming accuracy and firing speeds, impacting player deaths only, not accuracy nor score (kills, assists).

Network latency has been shown to degrade player performance for many games by making it take longer for a game action at a client to be updated by the game server over the Internet. While the effects of network latency have been studied for many games, in general, and for first-person shooter (FPS) games, specifically, what is not known is the the impact of low-levels of network latency for different weapons for the popular FPS game Counter-strike: Global Offensive (CS:GO) (Valve, 2012). Understanding the effects of latency on a game, and for a FPS game on the weapons, is important for: a) players to adjust playstyles appropriately (e.g., to choose an appropriate weapon) or to decide to upgrade their system (e.g., get a low-latency network connection), and b) developers in order to deploy latency compensation techniques when appropriate and motivate engineering that might decrease network latency.

This paper presents results of a forty-two (42) person user study that evaluates the effects of latency on first-person shooter game players. We setup a testbed that controls network latency, collecting objective data (from game logs recording player actions and performance) and subjective data (Quality of Experience, via post-round surveys).

Each of the 42 participants played a customized game mode of CS:GO for about 1 hour total, experiencing 11 different network latency conditions, with network round-trip times ranging from 0 to 100 milliseconds. Analysis of the results shows player performance – encompassed by accuracy, score and movement – is significantly impacted by network latency. As a take-away, an additional 100 milliseconds of network latency reduces both score and accuracy by about 15% for the AK-17 assault rifle. However, the impact of latency on score and accuracy is less pronounced for the Nova shotgun. For player movement actions, latency has similar effect for both the assault rifle and shotgun. With 100 milliseconds of network latency, Quality of Experience (QoE) degrades by about 11%, from a high of 4.5 (on a 5 point scale) down a half a point to about 4.0 at 100 milliseconds.

Future work could explore the effects of latency on other weapon types common to FPS games, such as a sniper rifle, pistol or hand-held weapon, such as a knife. Another alternative plan could use our methodology on other games (e.g., the FPS game Valorant), or even other game genres and game platforms, such as cloud-based game streaming systems (e.g., Google Stadia). In both cases, there is also merit in additional study on the effects of latency compensation – e.g., time warp or dead reckoning.
