# Exemplars in both voices: related work
Authentic passages (about 500 words each) that the dev model scores at 0.93 or higher on BOTH the student profile and the advisor profile, held out from training.
Use them when a draft scores well for one author and low for the other (module 11, section 5.6): they show
text that reads as both. Never copy sentences (the copy guard removes 7-word overlaps).

## From the student's first-author papers

### Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26, 2026)
Sections: Frame Time Variation and Adaptive Displays / Impact of Frame Rate on FPS Games. Scores: student 1.00, advisor 0.97.

Xu et al CITE developed a QoE model from four studies over 11 games considering frame rate and frame time variations. They found that frame time variability and interruption severity were strong predictors of player experience, accounting for roughly 90% of gaming quality variance, though average frame rate did not always predict satisfaction accurately.

Wang et al CITE showed that frame rate in virtual reality significantly affected both user experience and task performance in a “Fruit Cutting” game, with associated impacts and benefits to motion sickness across 60-180 f/s.

Denes et al CITE developed a model to optimize motion quality by adjusting monitor refresh rates and resolutions based on motion speed. Their experiments, ranging from 50 f/s to 165 f/s, showed that adaptive refresh rates provided smoother visuals than fixed rates, especially for fast-moving content. The study highlighted that balancing refresh rate and resolution improved performance, with practical applications for G-Sync monitors and VR/AR headsets for better visual quality with hardware limits.

Claypool and Claypool CITE examined how varying frame rates impact player performance through the lenses of first person, third person, and isometric avatar perspectives. Generally, when the frame rate dropped below 15 f/s, users performed worse, especially in tasks that required quick, precise actions like shooting in games. The negative impact on performance was more noticeable for actions needing fast, accurate responses compared to tasks that can handle a bit of delay, like moving around in the game.

In a comparative study between frame rate and resolution, Claypool et al CITE found that frame rate had a greater impact on player performance and perceived game quality than did resolution. They also observed that for video playback, the situation was reversed: resolution was more important to viewers than frame rate.

Spjut et al CITE studied the effects of latency and display refresh rates on FPS performance for skilled esports athletes. They found that lower latency significantly improved task times for both single-click (“1-hit”) and tracking tasks. While higher refresh rates (120 f/s to 360 f/s) helped players for both tasks, the impact was greater for tracking tasks that required sustained aim and less so for single-click actions. A main benefit of higher refresh rates was their ability to reduce latency, which is important in competitive gaming.

Complementing these results, Janzen and Teather CITE examined the impact of frame rates for moving target selection with a mouse and found player performance at 60 f/s was about 14% higher than at 30 f/s, while player performance at 45 f/s and 60 f/s was not significantly different; moreover, frame rate exerted a larger effect than the benefits to latency alone implied.

Our current paper: extends previous research by focusing on ultra-high framerates, up to 500 f/s in a genre popular with previous studies and esports players – an FPS game. Unlike prior studies that adjusted input latency – an aspect inherently tied to frame rate – our research isolates frame rate as the primary factor of interest and evaluates the effects of frame rate on objective performance metrics (e.g., accuracy, score), subjective QoE (smoothness), and player behavior (e.g., mouse movement).

### The Effects of Network Latency on the Peeker's Advantage in First-person Shooter Games (C-Conf-2024_peeker-fdg-24, 2024)
Sections: Latency and Games / Latency Compensation. Scores: student 1.00, advisor 0.99.

A decrease of 100 ms of local latency increased accuracy by 6%, score by 3 points/minute, and QoE by 1.6/5 points, whereas a decrease of 100 ms of network latency only results in accuracy increasing by 2%, score by 2 points/minute, and QoE by 0.7/5 points.

For games from other genres, Dick et al CITE show via a survey that players generally think about 120 ms is the maximum tolerable latency for a network game, regardless of game genre, but their user study shows players find 150 ms acceptable. Pantel and Wolf CITE show latencies of about 100 ms can affect car racing games. Fritsch et al CITE find players of the role-playing game Everquest 2 can tolerate hundreds of milliseconds of network latency, while Hoßfeld et al CITE find players of the casual game Minecraft are insensitive to network latencies of up to 1 second. Sheldon et al CITE find some aspects of play in the real-time strategy game Warcraft 3 are not affected by up to a second of network latency. Schmid et al CITE studied two levels of latency (50 ms vs 150 ms) and variation (0 ms vs 50 ms), and observed that while high latency notably diminishes player performance and experience, variations of up to 50 ms do not significantly impact player performance.

While these works have been instrumental in better understanding the effects of latency on players in online games, and FPS games specifically, they have not dealt with lower-level encounters (e.g., such as a peeker attacking a defender holding a corner in an FPS game). As such, they do not illuminate the effects of latency on actual in-game encounters nor do they extrapolate to conditions outside of games. Moreover, all work to date is from general gameplay or test-based user studies and does not necessarily reflect player performance in tournaments, nor do the results compare regular gameplay with more competitive tournament gameplay.

Although our work does not address latency compensation explicitly, techniques that mitigate the effects of latency are commonly implemented in FPS games and may impact the magnitude of a peeker’s advantage so are relevant here.

There are a variety of techniques that seek to mitigate the effects of network latency through software on the client or server (or both) CITE. Feedback, time manipulation and prediction techniques are most commonly implemented in FPS games. Feedback approaches provide the player with information that either hides or reveals latency. Prediction techniques estimate game-state for a player’s avatar based on previous known game-state. Time manipulation alters the in-game time at the server to match that of the client when resolving player actions. The effects of latency compensation on a peeker’s advantage has been given little attention, but Lee and Chang CITE find some latency compensation techniques feel like “unpeeking” in that a player’s avatar moves back behind a corner. Despite this, network latencies of up to 250 ms did not affect the perceived fairness of the game.

Our methodology uses latency compensation in our game client – prediction, specifically self-prediction – so as to represent a common FPS configuration playing on a PC but without any other time manipulation on the server.

### Effects of Network Latency on the Peekers Advantage in First-person Shooter Games (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag, 2024)
Sections: Latency and Games / Latency Compensation. Scores: student 0.99, advisor 0.99.

A decrease of 100 ms of local latency increased accuracy by 6%, score by 3 points/minute, and QoE by 1.6/5 points, whereas a decrease of 100 ms of network latency only results in accuracy increasing by 2%, score by 2 points/minute, and QoE by 0.7/5 points. For games from other genres, Dick et al CITE show via a survey that players generally think about 120 ms is the maximum tolerable latency for a network game, regardless of game genre, but their user study shows players find 150 ms acceptable. Pantel and Wolf CITE show latencies of about 100 ms can affect car racing games. Fritsch et al CITE find players of the role-playing game Everquest 2 can tolerate hundreds of milliseconds of network latency, while Hoßfeld et al CITE find players of the casual game Minecraft are insensitive to network latencies of up to 1 second. Sheldon et al CITE find some aspects of play in the real-time strategy game Warcraft 3 are not affected by up to a second of network latency. Schmid et al CITE studied two levels of latency (50 ms vs 150 ms) and variation (0 ms vs 50 ms), and observed that while high latency notably diminishes player performance and experience, variations of up to 50 ms do not significantly impact player performance.

While these works have been instrumental in better understanding the effects of latency on players in online games, and FPS games specifically, they have not dealt with lower-level encounters (e.g., such as a peeker attacking a defender holding a corner in an FPS game). As such, they do not illuminate the effects of latency on actual in-game encounters nor do they extrapolate to conditions outside of games. Moreover, all work to date is from general gameplay or test-based user studies and does not necessarily reflect player performance in tournaments, nor do the results compare regular gameplay with more competitive tournament gameplay.

Although our work does not address latency compensation explicitly, techniques that mitigate the effects of latency are commonly implemented in FPS games and may impact the magnitude of a peeker’s advantage so are relevant here.

There are a variety of techniques that seek to mitigate the effects of network latency through software on the client or server (or both) CITE. Feedback, time manipulation and prediction techniques are most commonly implemented in FPS games. Feedback approaches provide the player with information that either hides or reveals latency. Prediction techniques estimate game-state for a player’s avatar based on previous known game-state. Time manipulation alters the in-game time at the server to match that of the client when resolving player actions. The effects of latency compensation on a peeker’s advantage has been given little attention, but Lee and Chang CITE find some latency compensation techniques feel like “unpeeking” in that a player’s avatar moves back behind a corner. Despite this, network latencies of up to 250 ms did not affect the perceived fairness of the game.

Our methodology uses latency compensation in our game client – prediction, specifically self-prediction – so as to represent a common FPS configuration playing on a PC but without any other time manipulation on the server.

### Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)
Sections: Introduction / Related Work / Latency and First-Person Shooter Games. Scores: student 1.00, advisor 0.99.

The aim of this research is to evaluate adaptive time delay. While adaptive time delay should maintain the fairness offered by time delay, the addition and removal of artificial latency during gameplay may in itself degrade the gaming experience. Thus, we have two primary research questions to explore: R1 - does adaptive time delay preserve the fairness of time delay, and R2 - how does adaptive time delay affect player experience compared to time delay.

To address these research questions, we conducted three separate user studies. For the first user study, we built a single player FPS game called Zombiefield to evaluate the impact of adapting delay on player QoE. For the second and third user studies, we built two separate multiplayer FPS games called Last Stand and Color Clash to evaluate both fairness and QoE. For all games, adaptive time delay detects possible player interaction (e.g., by line of sight and proximity between players) and then adds delay either abruptly or gradually. Experimental design also controlled the network latency and provided fixed (non-adaptive) time delay for comparison.

Analysis of the results for nearly 100 users shows adaptive time delay can improve player QoE compared to fixed time delay when latency is high, and improves fairness compared to no time delay. Our results also suggest that adding latency gradually with adaptive time delay is important to improving QoE compared adding latency abruptly.

The rest of this paper is organized as follows: Section 2 provides related work, Section 3 details our user study methodologies, Section 4 analyzes the results, Section 5 discusses the implications of the research, Section 6 mentions some limitations and possible future work, and Section 7 summarizes our conclusions.

This section summarizes studies related to our work in two main areas: latency and first-person shooter (FPS) games and latency compensation to improve fairness.

Numerous studies have detailed the effects of network latency on games, highlighting its impact on gameplay and player experience CITE. Many of these studies, including our approach in this paper, utilize games with controlled levels of network latency in a laboratory environment.

In particular, several studies have shown that latency degrades gameplay and player experience in FPS games. For example, Amin et al CITE demonstrate that player experience defines and determines sensitivity to latency in Call of Duty, with competitive gamers being more adept at compensating for impaired conditions. Armitage et al CITE estimate the latency tolerance threshold for Quake 3 to be about 150-180 ms. Quax et al CITE show that for players of Unreal Tournament 2003, latency and latency jitter under 100 ms can degrade performance and quality of experience (QoE). Liu et al CITE measure player performance and QoE in Counter-Strike: Global Offensive, finding accuracy decreases by 3% and score decreases by around 17% as latency increases to 150 ms. QoE follows suit, degrading 25% between 25 ms and 150 ms. Their subsequent work shows without latency compensation network latencies manifest similarly to local system latencies CITE but generally, local latency has a greater impact. Our earlier work CITE investigated the impact of FPS “peeker” player advantage across different network latencies, finding defending players with latencies of 120 ms had about a 30% disadvantage.

### Impact of Graphical Fidelity and Frame-Time Stutter in aFirst-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte, 2026)
Sections: Introduction / Related Work / Frametime Variation and Adaptive Displays. Scores: student 1.00, advisor 0.95.

Advances in game rendering technologies continue to push hardware and software performance, with improvements in lighting, textures, and visual effects contributing heavily to player experience CITE. In first-person shooter (FPS) games, visual clarity and responsiveness are especially important, as higher frame rates reduce end-to-end latency and have been shown to improve aiming accuracy, tracking, and overall player performance CITE. However, a high frame rate by itself is not enough – variations in frametimes, particularly large frametime spikes (or stutters), can disrupt gameplay and noticeably degrade the perceived quality and smoothness of the experience CITE. Maintaining both high quality visuals and stable frame pacing is increasingly difficult as games adopt more complex rendering pipelines and higher graphical demands.

Prior work has examined frametime variation and its impact on players CITE, showing that frametime stutters can reduce both player performance and experience. Research has also explored how game visuals affect player experience and performance CITE, but typically without jointly examining the interplay between graphics quality and frametime spikes on player Quality of Experience (QoE). While the effects of frametime spikes and graphics settings have each been studied independently, their combined influence on QoE — especially during fast-paced FPS gameplay – remains less understood.

Our study addresses this research knowledge gap by evaluating how graphics quality and frametime spikes jointly affect player performance and QoE in a controlled FPS setting. Using Lead Rush, a custom-built FPS with adjustable graphics and precise frametime spike injection, we varied graphics quality through three toggle groups (textures, VFX, and lighting) and induced frametime spikes of 0 ms, 225 ms, or 675 ms. Participants played short rounds spanning all combinations of graphics settings and spike magnitudes, while Lead Rush recorded gameplay metrics (e.g., score, accuracy) and player-reported ratings of visual quality and smoothness. This setup enables analysis to determine if graphics settings make spikes easier to notice, and if either graphics or spikes (or both) affect performance and how players rate smoothness and quality.

The remainder of this paper is organized as follows: Section 2 reviews related work; Section 3 describes our experimental setup, graphics conditions, and measurement methods; Section 4 presents and analyzes the experiment results; Section 5 discusses the findings and their implications; Section 6 outlines limitations; and Section 7 concludes the paper and identifies directions for future research.

This section describes related work in three main areas: frametime variation and adaptive displays, frametime variation and cloud games, and graphics quality.

Since player input relies on real-time visual cues, especially in fast-paced FPS games, frame rates and frametime variability significantly impact player experience and performance. Klein et al CITE studied variable frame timing, where frame intervals fluctuate. They found that large deviations affected motion smoothness but had minimal impact beyond perception.

Liu et al CITE examined QoE when a game had frametime variation by artificially increasing CPU load to induce frametime variations in the FPS game Valorant. They observed that greater frametime variation reduced QoE.

Technologies like VSync and G-SYNC are designed to help mitigate frame rate variation by dynamically synchronizing refresh rates with frame rates.

### Pushing the Limits? Frame Rate Benefits to Players for up to 500 Hz in First Person Shooter Games (C-Conf-2025_fps-500-25, 2025)
Sections: INTRODUCTION / RELATED WORK. Scores: student 1.00, advisor 0.99.

Computer games continue to drive many advances in computer technologies, with improvements to hardware and supporting software enhancing both immersion and player performance CITE. In first-person shooter (FPS) games, precision and responsiveness are essential, and high frame rate monitors driven by powerful GPUs are sought out by competitive esports players CITE. High frame rate monitors provide smoother animations and reduce input latency, potentially boosting player experience and performance.

Higher frame rates improve visual smoothness by capturing smaller position changes and making transitions between frames appear smoother. They also reduce system latency, allowing players to see actions sooner and react more quickly, such as spotting an opponent emerging from cover earlier.

Despite the availability of high-end gaming systems for consumers, the extent to which high frame rates affect player performance and QoE in FPS games remains under-explored. Understanding the impact of high frame rates on performance and experience can help: 1) system developers to focus on technologies that matter, and 2) players to decide on system upgrades or settings in order to get systems with frame rates that matter.

To study the effects of high frame rates on FPS game players, we designed and implemented a bespoke FPS game (Lead Rush) that focused on core FPS game elements while controlling frame rates to be consistent up to 500 f/s. Participants played Lead Rush for about 2 dozen short game rounds at different frame rates, while recording performance metrics (e.g., shots fired, shots hit) and users’ perceptions of game smoothness. This approach allows analysis of the impact of frame rates on both player performance and player quality of experience (QoE).

The rest of this paper is organized as follows: Section 2 provides background and research related to our paper; Section 3 outlines our methodology – assessing the effects of frame rate through a user study; Section 4 analyzes the results from the user study; Section 5 discusses our key findings and their implications; Section 6 identifies some study limitations; and Section 7 summarizes our conclusions and suggests possible future work.

This section summarizes studies related to our work in three areas: frame rates and visual quality, frame time variability, and frame rates and FPS games.

Frame Rate and Visual Quality: The relationships between frame rate media quality has been studied for various video media. Early work by Apteker et al CITE analyzed the influence of network bitrates on video playback rates. They found that degrading quality of service in a video reduced bitrates in playback frame rates. Mazhar and Abdalla CITE studied the tradeoff between frame rate and resolution and concluded that at least 20 frames per second were needed for high-motion sequences, but 15 frames per second may be acceptable for low-motion sequences. Across both studies, playback rates for video content impacted performance and quality.

Ou et al CITE found that video quality decreased as frame rates dropped, following an inverted exponential trend, with faster motion content degrading more quickly. They proposed a model to predict quality based on motion, frame differences, and contrast, emphasizing the need for higher frame rates to maintain quality in dynamic content.

## From the advisor's and the lab's papers (2018 and later)

### The Impact of Latency on Target Selection in First-Person Shooter Games (C-Conf-2023_3d-selection-23, 2023)
Sections: Target Selection / Local Latency and Games / Network Latency and Games. Scores: student 0.94, advisor 0.99.

They find that the effects of latency on selection are exacerbated by fast target speeds. Claypool et al CITE investigate selecting a moving target with a mouse in the presence of latency. Their analysis shows target selection times are impacted exponentially by latency and target speed for constant-velocity targets. Janzen and Teather CITE conduct a study with 12 users playing a target selection game with frame rates from 15 to 60 f/s and latencies from 0 to 100 ms. Their work reveals low frame rates have a significant performance cost, and that in the lowest frame rate conditions latency does not significantly affect performance. Liu et al CITE combine datasets CITE to model target selection times based on target size, target speed and player skill.

In general, while these approaches and previous work have helped understand latency and target selection, they have not derived models of the distributions of the selection times. Moreover, the previous work is for target selection in a 2D environment where the target sizes stay the same over the entire round. In contrast, for 3D target selection, the focus of our work, the 2D size of the target changes over the round as the target (e.g., a moving opponent avatar) moves further and closer.

Understanding the effects of local latency on games and game-like actions can help motivate the design and development of end-host systems that benefit game players and other users doing interactive tasks.

Ivkovic et al CITE find significant effects for local latency on target tracking and acquisition tasks, both with and without aim assistance, and with a greater effect for higher target speeds. Investigating using a full game, Liu et al CITE measure performance and quality of experienced for skilled players in Counter Strike: Global Offensive (Valve, 2012) showing degradations with local latency – both subjective and objective scores decrease about 20% with a 100 ms increase in local latency. Since for cloud-based game streaming, local latency and network latency manifest similarly in their delay from player input to visual output, Claypool and Finkel CITE find both quality of experience and user performance degrade linearly with an increase in latency for cloud-based game streaming systems.

While useful for understanding and even modeling the effects of local latencies on some gaming tasks and even a first-person game, the impact of local latency on first-person target selection has not been isolated and studied.

Understanding the effects of network latency on games can help motivate deployment or development of latency compensation techniques CITE to improve user experience when interacting with other players over a network. This section concentrates on first-person shooter games.

Dick et al CITE show via a survey that players generally think about 120 ms is the maximum tolerable latency for a network game, regardless of game genre, but their user study shows players find 150 ms acceptable for the two first-person shooter games tested. Amin et al CITE find player expertise defines and determines the sensitivity to latency for the first-person shooter game Call of Duty (Activision, 2003), with competitive gamers more adept at compensating for impaired conditions.

### The Impact of Latency on Navigation in a First-Person Perspective Game (C-Conf-2022_nav-chi-22, 2022)
Sections: Navigation in Games / Local Latency and Games. Scores: student 0.96, advisor 0.99.

Our work complements this work by examining first-person navigation in a computer game with latency, but where our users’ navigation is not constrained with a fixed path and where navigation is via mouse for orientation and keyboard for locomotion.

For related work in computer games, Pantel and Wolf CITE measure the time to steer a car around a race track when input is delayed by added latency. Their experiments suggest 50 milliseconds of latency is acceptable for users, but that the time to complete a lap of the track increases sharply with latency – roughly doubling for 250 milliseconds of latency. Claypool and Claypool CITE study the impact on latency on navigation and shooting in the commercial first-person shooter game Quake 3 (id Software, 1999) with different frame rates and resolutions. They find resolution has little impact on both tasks, but frame rate has a pronounced effect on performance and quality of experience, more so for shooting than for navigation. Sabet et al CITE investigate player quality of experience (QoE) for navigating a car around a track for the commercial game Need for Speed Shift 2 - Unleashed (Electronic Arts, 2011) as it relates to performance with latency. They find latency degrades player performance with latency which, in turn, lowers the quality of experience.

This related work in computer games shows player navigation is affected by latency (and other system conditions). Our study confirms these effects (i.e., latency degrades player performance and QoE), while providing measurements specific to navigation in a first-person game.

Navigation in virtual reality (VR), a kin of many computer games, has been widely studied. Boletsis and Cedergren CITE compare user experience on contemporary and prevalent VR locomotion techniques and find walking-in-place to be the most immersive, a controller/joystick to be easiest to use, and teleportation to be most effective. Chardonnet et al CITE evaluate the influence of virtual barrier distance and navigation interface on cybersickness, and suggest combinations that enhance user experience. Serge and Moss CITE investigate cybersickness with a head-mounted display and find that sickness is relevant even with the minimal latencies measured. Buker et al CITE study the effect of head movement frequency and predictive compensation with a helmet-mounted display. They find that apparent latency increased significantly as head movement frequency increased, and that latency compensation not only reduces latency but also sickness.

This research has devised effective VR navigation techniques and showed cybersickness’ can occur in VR even with low latencies. Our research is related in our study of latency and navigation, but we use the dominant navigation technique for first-person computer games on a PC – a keyboard for locomotion and a mouse for direction – with our focus on performance not cybersickness, the latter being less common outside of VR.

Understanding the effects of local latency on games and game-like actions can help motivate the design and development of end-host systems that benefit game players and other users doing interactive tasks.

Claypool et al CITE measure player performance for target selection in a simple 2d game, finding target selection time increases exponentially with local latency and target speed.

### The Impact of Latency on Navigation in a First-Person Perspective Game (C-Conf-2022_nav-chi-22, 2022)
Sections: Local Latency and Games / Network Latency and Games. Scores: student 0.96, advisor 0.99.

Ivkovic et al CITE find significant effects for local latency on target tracking and acquisition tasks, both with and without aim assistance, and with a greater effect for higher target speeds. Long and Gutwin CITE find target speed directly affects target acquisition with latency, with fast targets affected by latencies as low as 50 milliseconds but slower targets resilient to latencies as high as 150 milliseconds. Long and Gutwin CITE compare the effects of local latency across 4 different gaming devices, demonstrating that latency affects each device differently for moving target selection. Investigating using a full game, Liu et al CITE measure performance and quality of experienced for skilled players in Counter Strike: Global Offensive (Valve, 2012) showing both degrade linearly with local latency – both subjective and objective scores decrease about 20% with a 100 millisecond increase in local latency.

While useful for understanding and even modeling the effects of local latencies on some gaming tasks and even a first-person game, the impact of local latency on navigation has not been assessed, particularly as it relates to first-person navigation in games. Our study uses some of the same latency values from this previous work to allow for comparison of results. Similarly, our results for navigation can be directly compared to previous results for target selection.

Understanding the effects of network latency on games can help motivate deployment or development of algorithms that mitigate latency to improve user experience when interacting with other players over a network. This section concentrates on first-person games.

Bernier CITE describes latency compensation techniques that favor the player shooting over the player moving to avoid being shot. Specifically, the lag compensation technique resolves firing actions at the time the shooter carried them out at the expense of more recent movement actions by an opponent. Our results reinforce this by showing navigation for a player avoiding being seen (hence, shot) is less affected by latency than is navigation by a player seeking an opponent (e.g., for shooting).

Dick et al CITE show via a survey that players generally think about 120 milliseconds is the maximum tolerable latency for a network game, regardless of game genre, but their user study shows players find 150 milliseconds acceptable for the two first-person shooter games tested. Amin et al CITE find player experience defines and determines the sensitivity to latency for the first-person shooter game Call of Duty (Activision, 2003), with competitive gamers more adept at compensating for impaired conditions. Armitage et al CITE estimate the latency tolerance threshold for the first-person shooter game Quake 3 (id, 1999) to be about 150-180 milliseconds. Quax et al CITE show for the first-person shooter game Unreal Tournament 2003 (Epic, 2003) that latency and latency jitter under 100 milliseconds can degrade player performance and quality of experience. Holfeld et al CITE find players of the casual game Minecraft (Mojang, 2011) are insensitive to network latencies of up to 1 second. Liu et al CITE show that while local latency in the first-person shooter game CS:GO (Valve, 2012) has a higher impact on players, reductions in network latency also benefit player performance and quality of experience.

### The Impact of Motion and Delay on Selecting Game Targets with a Mouse (C-Jour-2020_delay-motion-tomm, 2020)
Sections: Network Games / Cloud-based Games / Game Actions. Scores: student 0.98, advisor 0.99.

Broadly, all these approaches treat an existing game as a “black box” in that individual game actions are not studied in isolation. While useful for a general understanding of the effects of delay on network games, game design and game engines may obfuscate important system details, making it unclear how the findings relate to specific player actions. Moreover, network delay in traditional online games often manifests itself as an inconsistent state on the client and the server since the client can act on player input immediately instead of having the player’s input wait for a round-trip time to the server.

There is also research, albeit less, on the effects of delay in cloud-based games. Unlike in traditional network games where a client can potentially act on user input immediately, in cloud-based games all user input is delayed by at least a round-trip time to the server.

Chen et al CITE discussed the effects of network delay, packet loss, and bitrate on frame rates and graphics quality for the cloud-based game systems OnLive2 and StreamMyGame.3 The authors did not explicitly measure player performance with delay.

Other researchers have measured players in cloud-based gaming scenarios. Jarschel et al CITE measured quality of experience in an emulated cloud-based game system. Claypool and Finkel CITE presented the results of two user studies that measured the objective and subjective effects of delay on cloud-based games, showing that both quality of experience and user performance degrade linearly with delay. Sackl et al CITE analyzed the relationships between delay and player experience for cloud-based gaming, showing even small delays have an impact on experience.

Cloud-based game research is closer to our work than traditional network game research since the delays studied – player input to rendered output – closely match the manifestation of delays in our work. However, these papers did not analyze individual game actions with delay.

An alternative approach to using a full game in a user study is to explore the effects of delay on individual (aka atomic) game actions.

Claypool and Claypool CITE presented a general framework describing delay and game actions that includes precision – the accuracy required to complete the action successfully, and deadline – the time required to achieve the final outcome of the action. While helpful for explaining the effects of delay on games, the precision-deadline framework does not quantify the many possible parameters that make up game actions (e.g., dodge frequency).

Raaen and Eg CITE conducted experiments with a simple button and dial interface, letting users adjust delay based on their perceptions. They found users are capable of perceiving even low amounts of delay (around 66 milliseconds).

Long and Gutwin CITE studied the effects of delay on intercepting a moving target. They found target speed directly affects the impact of delay, with fast targets affected by delays as low as 50 ms but slower targets resilient to delays as high as 150 ms.

Pavloyvych and Stuerzlinger CITE and Pavloyvych and Gutwin CITE studied target selection and following for objects moving along Lissajous curves (smooth curves, with varying turns within the curve).

### Game Input with Delay - Moving Target Selection Parameters (C-Conf-2019_delay-motion, 2019)
Sections: Cloud-based Games / Game Actions. Scores: student 0.99, advisor 0.99.

There is also research, albeit less, on the effects of delay in cloud-based games. Unlike in traditional network games where a client can potentially act on user input immediately, in cloud-based games all user input is delayed by at least a round-trip time to the server.

Chen et al CITE discussed the effects of network delay, packet loss, and bitrate on frame rates and graphics quality for the cloud game systems OnLive1 and StreamMyGame.2 The authors did not explicitly measure player performance with delay.

Jarschel et al CITE conducted a user study in an emulated cloud gaming system, measuring the quality of experience for games users selected to play. Sackl et al CITE analyzed the relationships between delay and player experience for cloud gaming, showing even small delays had have a visible impact on experience, depending upon the nature of the game.

These cloud-based research works are more closely related to our work than traditional network game research since the delays studied – player input to rendered output – closely match the manifestation of delays in our work. However, these papers did not analyze individual game actions with delay.

An alternative approach to using a full game in a user study is to explore the effects of delay on individual (aka atomic) game actions.

Claypool and Claypool CITE presented a general framework describing delay and game actions that includes precision – the accuracy required to complete the action successfully, and deadline – the time required to achieve the final outcome of the action. While helpful for explaining the effects of delay on games, the precision-deadline framework did not quantify the many possible parameters that make up game actions (e.g., dodge frequency).

Raeen and Eg CITE conducted experiments with a simple button + dial interface, letting users adjust delay based on their perceptions. They found users were capable of perceiving even low amounts of delay (around 66 milliseconds).

Long and Gutwin CITE studied the effects of delay on an “atom” of interaction in a simple game – moving an object to intercept a target. They found target speed directly affected the impact of delay, with fast targets affected by delays as low as 50 milliseconds while slower targets made the action resilient to delays as high as 150 milliseconds. Claypool et al CITE investigated selecting a moving target with a mouse in the presence of delay, similar to our paper. Their analysis showed target selection time is impacted exponentially by delay and target speed for constant-velocity targets.

Pavloyvych and Stuerzlinger CITE and Pavloyvych and Gutwin CITE studied target selection and following for objects moving with Lissajous curves (smooth curves, but with varying sharp turns within the curve). They found tracking errors increased quickly for delays over 110 milliseconds but the effects of target velocity on errors was close to linear.

In general, while these approaches have helped understand delay and fundamental game actions, they used only basic parameters for target movements (e.g., targets with constant velocity). In many games, target objects have complicated movement paths that depend upon how often and how sharply they turn, governed by forces applied in the intended direction.

### User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24, 2024)
Sections: INTRODUCTION / RELATED WORK / Jitter and Video Streaming / Jitter and Cloud-based Game Streaming. Scores: student 0.99, advisor 0.99.

The rest of this paper is organized as follows: Section 2 introduces research work related to our paper; Section 3 describes our methodology to measure and assess game player QoE with frame jitter; Section 4 analyzes the results and derives models of QoE with frame display variation; Section 6 mentions limitations of our work and suggests possible future work; and Section 7 summarizes our conclusions.

This section describes related work in three main areas: jitter and video streaming (Section 2.1), jitter and cloud-based game streaming (Section 2.2), and frame rates and computer games (Section 2.3). The specific methodologies used vary, but generally all measure user QoE via user questionnaires similar to our study.

Previous studies have examined the effects of jitter on users passively watching video streams. Packet-level delay jitter can perturb the video delivery and, hence, frame playout times causing frame jitter. Orosz et al CITE investigate the correlation between subjective QoE assessment via a Mean Opinion Score (MOS), measuring QoS parameters (packet loss and delay jitter) and objective video performance metrics. From a case study they find linear combinations of some QoS metrics such as jitter, packet loss and reordering can correlate well with QoE. Guan-Ming et al CITE find wireless networks, like 3G and 4G LTE, can be unstable for video streaming. They point out delay jitter due to the network can harm playback smoothness which significantly degrades viewing comfort, thus impacting QoE. Rao et al CITE introduce a framework for correlating network QoS metrics with streaming video QoE metrics. They conducted a measurement study and find delay jitter can be the main source of QoE degradation.

While these previous works shows relationships between video QoE and network degradation (e.g., delay jitter), they do not apply to games which typically have more interactivity than does typical streaming video and even video conferencing.

There are some, albeit fewer, studies analyzing the effects of network jitter on QoE for users actively playing cloud-based games. Rossi et al CITE ran a user study to investigate the subjective QoE of cloud-based game streaming over mobile networks played on smartphones. Their results indicate that game streams are affected differently by network QoS attributes such as packet loss, round-trip time and delay jitter compared to traditional network games and online mobile games. Suznjevic et al CITE conducted a user study to evaluate the impact of the GeForce Now cloud-based game service adaptation algorithm on player QoE under various network conditions. They found added delay jitter can cause the system to abruptly reduce the amount of data sent and drop the frame rate and frame resolution to their minimal supported values.

While these previous works examine game QoE and network degradation, they do not directly analyze QoE and frame jitter nor produce models of the same.

Previous studies have analyzed the effects of system and game configurations on player performance and QoE, generally focusing on frame rate as an independent variable in their analysis. Spjut et al CITE demonstrate that a 30-millisecond reduction in latency benefits first-person targeting tasks more than frame rates above 60 f/s. Claypool and Claypool CITE show that player actions requiring precise, rapid response, such as shooting, are significantly impacted by frame rates below 30 f/s in first-person shooter games.
