# Exemplars in both voices: methodology
Authentic passages (about 500 words each) that the dev model scores at 0.93 or higher on BOTH the student profile and the advisor profile, held out from training.
Use them when a draft scores well for one author and low for the other (module 11, section 5.6): they show
text that reads as both. Never copy sentences (the copy guard removes 7-word overlaps).

## From the student's first-author papers

### Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26, 2026)
Sections: Architecture and Latency / Experimental Configuration / User study procedure. Scores: student 0.99, advisor 0.97.

There is no additional input buffering, no fixed-timestep delay between input and resolution for these actions, and no special low-latency mouse handling beyond what Unity and the operating system provide by default.

Scene elements are updated each frame in Unity’s standard order: input is polled, game logic (enemy AI navigation via Navmesh, orb movement, collision checks, and scoring) executes, animations and procedural weapon effects (recoil, sway) are applied, and the frame is rendered and presented to the display. VSync is disabled, so frames are presented to the display as soon as they are rendered avoiding additional wait time for the next display refresh interval. Because Lead Rush runs well-above the monitor’s 500 Hz refresh ceiling at all tested frame rates up to 500 f/s, disabling VSync does not produce visible tearing within the conditions of our study.

The end-to-end latency that results from this architecture – input, render, and display – is measured directly using the NVIDIA Reflex Analyzer and reported in Figure 4 (described below in Section 3.5). These measurements characterize the actual hidden latency present in Lead Rush beyond the average render delay of half the frame time alone.

This study configured Lead Rush to run a fixed sequence of timed rounds at a controlled set of frame rates, prompting the user with a smoothness question after each round and writing per-round logs to disk. The remainder of this subsection describes those settings.

The game consists of 1-minute rounds played at different frame rates. This study explored twelve frame rates – 7, 15, 30, 45, 60, 75, 90, 120, 165, 240, 360 and 500 frames per second – each played twice for a total of 24 main rounds. Prior to the main rounds, participants played 2 practice rounds, each a minute long, with the first round at 500 f/s followed by a second round at 7 f/s. The order of the main rounds was arranged using a Latin square to balance frame rate conditions across sessions.

A session ID tracked each row of the Latin square. After a user completed a session, the session ID was incremented and saved to a file. For a new session (a new user), the ID was read from the file, and the corresponding row of the Latin square used to determine the sequence of rounds for that user.

After the round ended, players were asked a question regarding their experience for that round:

• Rate the Smoothness of the Round - 1 (Very Choppy) to 5 (Very Smooth) via a slider (0.1 increments).

The game generated logs to track player actions, performance metrics, and enemy interactions, which were used in our analysis.

The user study procedure was approved by the university’s institutional review board. It began with recruitment through department emails and advertisements on an official Discord playtesting channel. Participants selected from availability time slots using Slottr. Before participating, each user read and signed a consent form outlining the study details and completed an optional demographic survey. A reaction time test was conducted, followed by two practice rounds – one at 500 f/s and another at 7 f/s – to familiarize participants with the highest and lowest frame rate conditions and the QoE question presented after each round.

### Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)
Sections: Methodology / Study 1 - Zombiefield. Scores: student 1.00, advisor 0.97.

(10) Analyze Data. The studies each gathered a variety of data, with this paper primarily focusing on assessing fairness and QoE.

The goal of Study 1 is to study potential improvement to QoE for adaptive time delay, along with adaptation strategies.

Study 1 used a custom game Zombiefield – a single player FPS game developed with Unreal Engine 5 – extended to study adaptive time delay. The goal of Zombiefield was to survive unending waves of zombies, eliminating as many as possible. The player’s avatar had 100 health and took rapid damage by close zombies. When the avatar health reached zero, it respawned to its original location, and the zombies also reset. Since Zombiefield was single player, interaction-like encounters triggered adaptive time delay were done by a special type of “network” zombie that were faster and stronger than standard zombies and had more health.

Zombies spawned in cycles, each cycle repeating every 5-10 seconds. In a cycle, there was a 50% chance of spawning either three standard (non-networked) zombies with 2 hit-points (HP) or one strong (networked) zombie with 5 HP, with an additional 10% chance to spawn a super strong (networked) zombie with 15 HP Each bullet inflicted 1 HP damage on any type of zombie. Player score increased by 1 point each second of survival and 10 points for each zombie kill. If the player avatar died, the score reset back to 0.

Zombiefield used a custom-built control rig to control the inverse kinematics of the player avatar. This made the weapon animations (sway, recoil, aiming) procedural. The avatar’s gun was a full auto rifle with a laser pointer attached. The bullets were projectiles with tracers to make it easier for the player to see where the bullets were going. The player could also aim down the scope to better aim at distance. WASD controls were used for moving, and aiming and firing with the mouse. The player could make the avatar jog, sprint, and strafe to avoid Zombies.

In the user study, participants played a round for 4 minutes to practice and familiarize themselves with the game mechanics. Data collected from the practice round was not analyzed. Then, the participant played a total of 16 rounds with various latency conditions. They are:

• No latency. 1 round with 0 ms of added latency. • Fixed time delay. 3 rounds with fixed time delay of 50 ms, 100 ms or 150 ms of latency. • Adaptive time delay. 12 rounds with adaptive time delay: – Instant - 3 Rounds with a base latency of 0 ms, adapting to 50 ms, 100 ms or 150 ms. Another 3 rounds going from half of target latency to 50 ms, 100 ms or 150 ms. – Smooth - 3 rounds going from 0 ms to 50 ms, 100 ms or

150 ms over 2 seconds. – Keep on/off - 3 rounds going from 0 ms to 50 ms, 100 ms or 150 ms but keeping adaptive time delay enabled or disabled for at least 2 seconds each change.

### Timing Matters: The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games (C-Conf-2025_frame-stutter-qomex-25, 2025)
Sections: Game Description / Modifications for Experiments. Scores: student 1.00, advisor 0.96.

The orb oscillates vertically between 0.9 and 1.1 Unity meters above ground (once per second) and moves at 3.1 meters per second, slightly faster than the player avatar’s 3 meters per second. A Unity Navmesh2 is used navigation.

The game provides visual and audio cues for enemy direction and proximity. Yellow arcs flash along the screen edges, growing brighter as the enemy gets closer. Positional audio indicates enemy location, with distinct sounds for hits, destruction, and shooting.

Although Lead Rush has various types of weapons typically found in commercial FPS games, our user study restricted players to only have a fully automatic (hold click to fire) weapon with a 750 rounds/minute fire rate. The game detects hits via hitscan, not propagated projectiles, and provides a green laser pointer to assist the player with aiming. The weapon has procedural recoil, sway, camera shake and aim-down sight animations. A yellow hit marker appears in the center of the screen after a successful hit, and a red marker is displayed when the player destroys an enemy. The weapon has unlimited ammo, with 31 shots before a reload is required. The weapon automatically reloads when the ammo is empty, but the player can also press ‘R’ to perform an on-demand reload. The reload animation takes about 2 seconds to complete.

Players earn 10 points per hit and 100 points per kill but lose 100 points per avatar death. Each missed shot deducts 1 point. Scores can drop below zero.

For our study, Lead Rush was instrumented to introduce controlled frametime spikes during several game events. To throw a frametime spike of a fixed size, the game calculates the duration of the main loop and then runs a busy loop for the difference between the set magnitude and the main loop time. The timing is measured with nanosecond precision. A test harness records the frametime spikes during specific game events, as well as recording objective player performance and subjective QoE. For our study, we used 3 spike events with a fixed magnitude thrown during specific game actions/events common to FPS games, each with a different expected impact from the spikes:

1) Reload (expected low impact). When enabled, a frametime spike occurs when a weapon reload is initiated, either automatically when out of ammo or manually when the user presses ‘R’. 2) Mouse Speed (expected medium impact). When enabled, a frametime spike is triggered when the mouse is moved rapidly (say, when quickly rotating the avatar’s view to find the enemy orb), with a spike threshold of 1.3 degrees per frame, determined through a pilot study. The cooldown between spikes is 0.75 seconds. On Target (expected high impact). When enabled, a frametime spike is triggered when the player’s reticle gets close to targeting an enemy orb. An invisible collider surrounding the orb oscillates between 2.5 and 3.5 Unity units every 2 seconds, introducing randomness to the spike timing. A spike occurs when the reticle intersects with the invisible collider, with no additional spike until the reticle exits the collider.

### Lead Rush - A First-Person Shooter for User Studies and  Understanding Effects of Frame Time Spikes (T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies-, 2025)
Sections: Game Description. Scores: student 0.98, advisor 0.96.

The player tries to destroy each enemy by shooting it 5 times, triggering the spawn of a new enemy.

2) Enemy Behavior: The enemy avatar is a pink floating orb that moves straight towards the player, going around any obstacles that it encounters. If the orb comes in contact with the player, it explodes, eliminating both the player avatar and the orb. The player’s avatar is reset to the starting point on the map, and the orb respawns in a random location within a fixedranged distance from the player avatar. If the player manages to shoot and destroy the orb, another orb respawns after 100 milliseconds in a random, fixed-range distance location.

The enemy’s respawn location is dynamic within a torus-shaped region centered on the player, with a minimum radius of 4 meters and a maximum radius of 6 meters. If the respawn point is blocked by an obstacle on the map, the orb or player position is shifted to the nearest unobstructed location.

The enemy continuously floats up and down vertically, oscillating between a height of 0.9 and 1.1 meters once per second. The enemy moves at a speed of 3.1 meters per second, while the player avatar moves at 3 meters per second so that the player avatar cannot outrun the enemy over time. The enemy uses a Unity Navmesh1 to move towards the player avatar while avoiding obstacles.

3) Heads Up Display (HUD): Figure 1 shows a screenshot of the game with an enemy and some of the UI elements in the scene. The heads-up display (HUD) provides a visual indication of direction and proximity of the enemy through flashing yellow lights along the sides of the screen. For example, if the bar is on the left, it means the enemy is off-screen to the left of the player. The bars become larger and brighter and flashing as the enemy gets closer. In addition to regular sound effects for hits and destruction, there is also positional audio feedback for the enemy.

4) Weapon Dynamics: Lead Rush has various types of weapons typically found in commercial FPS games, and all are hit scanned (i.e., do not propagate projectiles). The weapon has procedural recoil, sway, camera shake and aim-down sight animations. The gun has a green laser pointer to assist the player with aiming. A yellow hit marker appears in the center of the screen after a successful hit, and a red marker is displayed when the player destroys an enemy. The weapon has unlimited reloads, with 31 shots available after each reload by default. The game automatically reloads when the weapon is empty, but the player can also press ‘R’ to perform an on-demand reload. The reload animation takes about 2 seconds to complete and blocks shooting, regardless of its source.

5) Scoring: By default, players earn 10 points per hit and 100 points per enemy destroyed but lose 100 points each time their player-avatar is destroyed by an enemy. Each missed shot deducts 1 point and scores can drop below zero.

### Lead Rush: A First-Person Shooter for User Studies and Understanding Effects of Frame Time Spikes (C-Conf-2025_lead-rush-qomex-25, 2025)
Sections: Game Description. Scores: student 0.98, advisor 0.96.

The player tries to destroy each enemy by shooting it 5 times, triggering the spawn of a new enemy.

2) Enemy Behavior: The enemy avatar is a pink floating orb that moves straight towards the player, going around any obstacles that it encounters. If the orb comes in contact with the player, it explodes, eliminating both the player avatar and the orb. The player’s avatar is reset to the starting point on the map, and the orb respawns in a random location within a fixedranged distance from the player avatar. If the player manages to shoot and destroy the orb, another orb respawns after 100 milliseconds in a random, fixed-range distance location.

The enemy’s respawn location is dynamic within a torus-shaped region centered on the player, with a minimum radius of 4 meters and a maximum radius of 6 meters. If the respawn point is blocked by an obstacle on the map, the orb or player position is shifted to the nearest unobstructed location.

The enemy continuously floats up and down vertically, oscillating between a height of 0.9 and 1.1 meters once per second. The enemy moves at a speed of 3.1 meters per second, while the player avatar moves at 3 meters per second so that the player avatar cannot outrun the enemy over time. The enemy uses a Unity Navmesh1 to move towards the player avatar while avoiding obstacles.

3) Heads Up Display (HUD): Figure 1 shows a screenshot of the game with an enemy and some of the UI elements in the scene. The heads-up display (HUD) provides a visual indication of direction and proximity of the enemy through flashing yellow lights along the sides of the screen. For example, if the bar is on the left, it means the enemy is off-screen to the left of the player. The bars become larger and brighter and flashing as the enemy gets closer. In addition to regular sound effects for hits and destruction, there is also positional audio feedback for the enemy.

4) Weapon Dynamics: Lead Rush has various types of weapons typically found in commercial FPS games, and all are hit scanned (i.e., do not propagate projectiles). The weapon has procedural recoil, sway, camera shake and aim-down sight animations. The gun has a green laser pointer to assist the player with aiming. A yellow hit marker appears in the center of the screen after a successful hit, and a red marker is displayed when the player destroys an enemy. The weapon has unlimited reloads, with 31 shots available after each reload by default. The game automatically reloads when the weapon is empty, but the player can also press ‘R’ to perform an on-demand reload. The reload animation takes about 2 seconds to complete and blocks shooting, regardless of its source.

5) Scoring: By default, players earn 10 points per hit and 100 points per enemy destroyed but lose 100 points each time their player-avatar is destroyed by an enemy. Each missed shot deducts 1 point and scores can drop below zero.

### Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet, 2025)
Sections: Game Description / Modifications for Experiments. Scores: student 1.00, advisor 0.95.

After an orb is destroyed, a new one respawns in 100 milliseconds. The orb’s respawn location is dynamically set within a torus-shaped area, 4 to 6 Unity meters from the player, avoiding blocked areas. The orb oscillates vertically between 0.9 and 1.1 Unity meters above ground (once per second) and moves at 3.1 meters per second, slightly faster than the player avatar’s 3 meters per second. A Unity Navmesh2 is used navigation.

The game provides visual and audio cues for enemy direction and proximity. Yellow arcs flash along the screen edges, growing brighter as the enemy gets closer. Positional audio indicates enemy location, with distinct sounds for hits, destruction, and shooting.

Although Lead Rush has various types of weapons typically found in commercial FPS games, our user study restricted players to only have a fully automatic (hold click to fire) weapon with a 750 rounds/minute fire rate. The game detects hits via hitscan, not propagated projectiles, and provides a green laser pointer to assist the player with aiming. The weapon has procedural recoil, sway, camera shake and aim-down sight animations. A yellow hit marker appears in the center of the screen after a successful hit, and a red marker is displayed when the player destroys an enemy. The weapon has unlimited ammo, with 31 shots before a reload is required. The weapon automatically reloads when the ammo is empty, but the player can also press ‘R’ to perform an on-demand reload. The reload animation takes about 2 seconds to complete.

Players earn 10 points per hit and 100 points per kill but lose 100 points per avatar death. Each missed shot deducts 1 point. Scores can drop below zero.

For our study, Lead Rush was instrumented to introduce controlled frametime spikes during several game events. To throw a frametime spike of a fixed size, the game calculates the duration of the main loop and then runs a busy loop for the difference between the set magnitude and the main loop time. The timing is measured with nanosecond precision. A test harness records the frametime spikes during specific game events, as well as recording objective player performance and subjective QoE. For our study, we used 3 spike events with a fixed magnitude thrown during specific game actions/events common to FPS games, each with a different expected impact from the spikes:

1) Reload (expected low impact). When enabled, a frametime spike occurs when a weapon reload is initiated, either automatically when out of ammo or manually when the user presses ‘R’. 2) Mouse Speed (expected medium impact). When enabled, a frametime spike is triggered when the mouse is moved rapidly (say, when quickly rotating the avatar’s view to find the enemy orb), with a spike threshold of 1.3 degrees per frame, determined through a pilot study. The cooldown between spikes is 0.75 seconds. On Target (expected high impact). When enabled, a frametime spike is triggered when the player’s reticle gets close to targeting an enemy orb. An invisible collider surrounding the orb oscillates between 2.5 and 3.5 Unity units every 2 seconds, introducing randomness to the spike timing.

## From the advisor's and the lab's papers (2018 and later)

### User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24, 2024)
Sections: METHODOLOGY. Scores: student 0.98, advisor 0.97.

These questionnaires, with dozens of questions, are better suited for evaluating game design and participation. In contrast, commercial cloud-based game streaming providers like Amazon Luna use a single MOS-type question, which we also employ in our studies.

Participants can pause between rounds for as long as needed before starting the subsequent round and are free to quit the study at any time.

After completing all the game rounds, participants are given an additional questionnaire with demographics questions about overall gamer experience – average time spent playing games and self-rated expertise with computer games.

(7) Analyze data. The studies each gather a variety of data, but the primary focus in this paper is the relationship between QoE and frame jitter.

Subsections 3.1-3.4 below provide a brief description of the methodology for each of the four studies that provide our combined dataset, providing specifics for items #1-#5 above, with item #6 (analysis) in Section 4.

In Study 1, we examined four games that had different camera types and spatial information (SI) / temporal information (TI) values. The games included: 1) Bloons Tower Defense 6 (BTD6) CITE (Figure 2d) – This is a tower defense game where players place monkeys to pop balloons before they can travel across a track. The game has a top-down, fixed camera view. 2) Hollow Knight CITE (Figure 2c) – This is a platforming, combat, and exploration game with a 2D camera in a side-scrolling view. 3) Hades CITE (Figure 2b) – This is a rogue-like fighting game where players navigate through randomly ordered rooms. The game has a 2D isometric camera pointed down at the player avatar. Counter-Strike: Global Offensive (CS:GO) CITE(Figure 2a) – This is a first-person shooter game with a first-person camera perspective.

(e) Robot Rampage (RR): first-person (S2) (f) Robot Rampage (RR): third-person (S2) (g) Robot Rampage (RR): overhead (S2)

Each game required players to complete a specific task or mission. In BTD6, players placed monkey towers to defend against balloons. In Hollow Knight, players navigated through platforming challenges and encountered enemies in the tutorial. In Hades, players aimed to defeat as many enemies as possible with the default sword, starting a new run upon death. In CS:GO, players completed timed shooting challenges in a training course without human or NPC enemies.

The open-source system Moonlight CITE and Sunshine CITE provided for a cloud-based gaming system setup that: 1) hosted the game server and controlled frame jitter over the network, and 2) had a quality akin to commercial systems – streaming 60 Hz @ 1080p. The testbed setup is depicted in Figure 3. The cloud-game client was a PC running Windows 10 Pro, connected to the cloud-game server via Moonlight. The PC was an Intel i7 eight-core CPU @ 2.0 GHz with 64 GB RAM with a Gb/s Ethernet NIC and a 1920x1080 LED monitor running at 60 Hz. The cloud-game server PC had the same hardware as the client and streamed the game via Sunshine. The game client connected to the server via a Gb/s switch to a Raspberry Pi 4 configured to act as a network router.

### User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24, 2024)
Sections: METHODOLOGY. Scores: student 0.97, advisor 0.98.

The x-axis is time and the y-axis is the frame time (the time between the display of consecutive frames). Without any interrupts, the frame display times would all be displayed 16.7 ms apart. However, the “spikes” in the playout are evident, resulting in interrupts that have a magnitude of 70 - 100 ms in this figure and that occur at a frequency of about 1.5x per second.

Causes of frame interrupts include varied processing times and rendering of the images themselves, but also include variance from processing other game-related tasks (e.g., game world updates). Cloud-based game streams have an additional source of frame jitter from the network, particularly significant when there is congestion due to the high bitrate requirements of the stream CITE. For traditional games, local clients handle the processing and rendering, so client hardware, especially for an underpowered client, can also be a contributor to frame jitter.

For all studies, Presentmon CITE – a lightweight tool that captures performance metrics for graphics applications – is used to record the time between frames displayed to the user while the games are running.

(4) Select parameters. Pilot studies are used to set fixed values for the games under test (e.g., game length) and to choose the range of values for the variables of interest (e.g., frequency of interrupts in frame playout). All participants for a single study play through each of the parameter values for a within-subjects comparison for that study.

Each user study explores three levels of frame jitter: low, medium, and high. To determine the parameters for each condition, pilot studies are used with various combinations of frame playout interrupt frequency and magnitude to determine perceptibility of each combination – that determines the low point – and maximum tolerance of each combination – that determines the high point. As such parameters differ by game and to a lesser extent the method of inducing frame jitter, we test each game in every user study. Table 1 outlines the specific parameters used.

(5) Recruit users. All studies are approved by our University’s Institute Review Board (IRB). Volunteers are solicited through university mailing lists and interested game-centric groups, with various incentives to participate (e.g., remuneration or course credit).

(6) Conduct study. Participants sign consent forms, provide demographic data, and familiarize themselves with the setup before practicing each game. They then play short rounds for each game condition while the system records frame display timings. The order of games and frame jitter conditions is randomly shuffled for each participant, who completes all rounds for one game before moving on to the next.

After each game round, participants provide a QoE rating via a Mean Opinion Score (MOS) type question – “Please rate your experience” – with a text box for a 1.0 to 5.0 point numeric entry, shown along with a scale: Bad, Poor, Fair, Good, Excellent. MOS testing has been used for decades for traditional interactive voice calls and adapted to Voice over IP (VoIP) in the ITU standard CITE.

Longer questionnaires, while offering comprehensive game experience evaluations CITE, are impractical for user studies examining multiple parameters within a short timeframe.

### The Effects of Frame Rate Variation on Game Player Quality of Experience (C-Conf-2023_frame-variation-chi-23, 2023)
Sections: Game Selection / Frame Rate Variation. Scores: student 0.97, advisor 0.95.

All three games have the players move their avatars with continuous input (i.e., holding keys down to move), while Strange Brigade and Valorant also have discrete input for shooting.

Each player does the same task/mission in each game. In Rocket League, players try to score goals by driving a car that acts as a soccer player, with the aim to score more goals than the opponent. In our user study, the gameplay was 1v1 with the user playing against a computer-controlled opponent (a bot). In Valorant, players fight opponents using a variety of projectile weapons. In our user study, the gameplay was in a tutorial where players planted a “spike” then defended it against computer-controlled opponents. In Strange Brigade, players explore a fictional world and fight enemies with different weapons. In our user study, the gameplay was restricted to a single area where players continually shot and killed waves of zombies.

Our participants played on a gaming PC with more than sufficient processing and graphics capabilities to support the games, providing for high stable frame rates for the base condition. The PC has an NVIDIA GeForce RTX 2080 graphics card, 11th Gen Intel Core I9-11900k @ 3.50 GHZ CPU, Samsung SSD 70 EVO Plus 2 TB disk driver, 32 GB RAM running Microsoft Windows 10 Pro.

The PC is equipped with a gaming mouse: a Logitech G502, 12k DPI with a 1000 Hz polling rate; and a high refresh rate monitor: a 25" Lenovo Legion, 1920x1080 16:9 pixels @ 240 Hz with AMD FreeSync (Gsync compatible) and a 1 ms response time. The chosen hardware represents a state-of-the-art PC that someone interested in playing games may have.

To measure local input latency, we used a 1000 f/s camera (a Casio EX-ZR100) to video capture the moment that a user presses the mouse button and the resulting screen output. We inspect the video frame-by-frame to get the time when the mouse was clicked (𝑡1) and the time when the result was visible (𝑡2). The local latency is then 𝑡2 - 𝑡1. We repeated the test 5 times and take the average as the local latency: the local was 17.7 milliseconds with a standard deviation of 2.3 milliseconds, low, as is typically desired by gamers.

Each game is tested with two target frame rates: 60 Hz and 120 Hz, chosen since 60 Hz is a typical update rate for many game engines and monitors and 120 Hz helps assess higher-end game systems that are also more likely to be used in the future. The frame rate is capped using Rivatuner Statistics Server (RTSS) CITE – a multi-function tool that support frame rate limiting.

In order to induce different amounts of frame rate variation, we added extra load for the CPU via an infinite Fibonacci number counter written in Python. The counter runs as a separate process infinitely computing sequences of numbers (i.e., it is CPU bound) and so competes for use of the CPU with the game. By controlling the number of counters running simultaneously with the game, different amounts of frame rate variation can be observed in the display.

### Towards Usable Attribute Scaling for Latency Compensation in Cloud-based Games (C-Conf-2021_scale-gamesys-21, 2021)
Sections: Games and Attribute Scaling / User Study. Scores: student 0.96, advisor 0.98.

Two custom-made games were designed and developed from scratch using Unreal Engine (UE4 v4.25)1 for use in our study.

Catalyst is a first-person, team capture-the-flag game where players cast spells (a total of 10 are available) instead of using weapons. Figure 1a shows a screen shot. The player chooses combinations of the three elements in the bottom of the screen to determine the spell cast. The cast spell then launches towards the reticle aimed at an opponent.

The attribute scaling method for Catalyst is shown in Figure 2. The hitboxes are highlighted with the light blue oval and vary in size with the scaling factor. For example, if the player misses 15% more often with 100 ms of latency, the hitboxes can be scaled larger to increase accuracy back to the no latency condition. In the actual game, the hitboxes are invisible.

Nova is a first person rhythm game where players shoot invading asteroids at times aligned with the music. Figure 1b shows a screen shot. The player fires the gun in the bottom right corner, using a reticle to aim at the asteroid, shown glowing in the center of the screen, when the asteroid is targetable (in time to the music).

The attribute scaling for Nova is depicted in Figure 3. Time is indicated on the horizontal axis. The time an asteroid is targetable is shown by the green box with the word “valid” and, when untargetable, is shown with a red box with the word “invalid”. The top bar at 1.0 scale shows a small valid time window, made 50% larger at 1.5 scale and twice as large at 2.0 scale. For example, if the player cannot hit asteroids in time 10% more often with 75 ms of latency, the time windows can be scaled longer to get player performance back to the no latency condition.

Our user study was conducted in a dedicated, on-campus computer lab.

The test computer was a PC with an Intel i7-4789k CPU @ 4GHz with 8 cores, 16 GB RAM and an NVIDIA GeForce GTX 960 graphics card. The PC ran Windows 10 Home 20H2. The mouse was a Logitech G203 with 8k DPI running at 1000 Hz. The monitor was an 24" LCD Dell U2412M, 1920x1200 pixels @ 60 Hz.

To provide for accurate assessment of the latencies user experienced in the study described here, the base system latency was measured on the test computer. The measurement method is depicted in Figure 4. A high frame rate camera (a Casio EX-ZR100) filmed a user at 1000 f/s, capturing the moment the mouse button was clicked. By manually examining the video frames, the frame number when the mouse was clicked (finger bent, frame number 327 in Figure 4) is subtracted from the frame number when the output of the action was visible (frame number 377 in Figure 4), giving the base system latency (50 milliseconds in Figure 4).

The measurement method was repeated 10 times on our system, resulting in an average base latency of 80 milliseconds.

### Towards Usable Attribute Scaling for Latency Compensation in Cloud-based Games (C-Conf-2021_scale-gamesys-21, 2021)
Sections: User Study. Scores: student 0.93, advisor 0.98.

In order to test the effects of latencies above the baseline, each game was modified to intercept all keyboard and mouse input. Before the input was applied, it was queued for a fixed amount of time before being dequeued and then applied normally.

The added latencies in this user study were 0, 50, 100 and 125 milliseconds.

In order to facilitate testing the effects of latency over a range of game conditions, the games were adjusted so each focused on just the core gameplay (no start screen, menu lobbies, etc.). Instead, game rounds launched immediately into the action and lasted for 20 seconds. For Nova, the focus was on shooting at individual notes that spawned, then became targetable, then disappeared. Difficulty was controlled by the cooldown time between notes. For Catalyst, the focus was on casting a projectile spell at an AI-controlled opponent that ran back and forth on a platform separated by a moat. Difficulty was controlled by changing the speed of the opponent.

After each round, users were presented with a subjective survey about their experience consisting of four questions on a discrete, 5-point Likert scale about the game experience in the preceding round. The questions are shown in Table 1. After completing the survey, the next round would commence. However, users could take as much time as they wanted before starting the following round.

The computer was configured to start up and launch the user study sessions with minimal instructions so as to reduce user error. Users were randomly chosen to start with either the Catalyst game or the Nova game. The game itself: 1) shuffled the test conditions, then: 2) picked a test condition - latency, scale, and difficulty settings, 3) ran a game round with those settings for 20 seconds, 4) stopped the round and launched the survey questions, 5) gathered and archived all game logs and survey results, and 6) repeated the process for each game condition. Users played all rounds in the first game before proceeding to the second game.

Prior to the start, each user heard a scripted brief about the purpose of the study and signed a consent form. Then, the user sat at the computer, was told to make themself comfortable by adjusting chair height and monitor angle/tilt and to put on headphones and adjust the volume.2

To allow users to get familiar with the games, the first two rounds for each game were practice, where the user played at the easiest settings and did not answer any survey questions. Data from all practice rounds was discarded.

The IRB-approved user study was conducted during the COVID pandemic, so everyone wore masks and respected social distancing requirements. Upon completion of each user’s study, we carefully sanitized the keyboard, mouse and earphones.

Before the launch of the formal user study, pilot studies were conducted with volunteers in order to test the viability of the procedure and tune the study settings. The pilot study results helped adjust difficulty, attribute scale factors, latency values, number of rounds, round length and user instructions.

### Game Input with Delay - Moving Target Selection Parameters (C-Conf-2019_delay-motion, 2019)
Sections: METHODOLOGY. Scores: student 0.98, advisor 0.98.

To model moving target selection parameters on game input with delay, we: 1) develop a simple game (called Juke!) that enables study of user input with controlled delay and target motion using realistic motion parameters (Section 3.1); 2) conduct a user study to evaluate the impact of target motion parameters with delay (Section 3.2), and 3) analyze the core results of the user study (Section 4).

In order to avoid the monotony that often occurs during behavioral experiments, we designed the target selection task as a simple game. Our custom game is called Juke!, depicted in Figure 1. Juke! allows study of a single user action, target selection, with controlled amounts of delay and controlled motion parameters for the target. Unlike previous studies (see Section 2.4), Juke! uses complicated target motion common to many games, where target movement is governed by force-based physics (e.g., acceleration) and targets turn (jink) sharply. In Juke!, the user proceeds through a series of short rounds, where in each round the player moves the mouse cursor (a blue ‘+’) and attempts to select the target (a red ball) as quickly and accurately as possible. The progress to game completion through the rounds is displayed in the top left corner.

force-based physics constant acceleration in target’s direction jink/turn change in target direction jink interval time between turns jink angle maximum angle range for turn

The user’s score is displayed in the top right corner, where score is a running total of the distance of the cursor from the target when clicked (lower is better).

Upon starting the game, users are instructed to select the target as quickly and as accurately as possible via the dialog box shown in Figure 2.

The action chosen – selection of a 2D, moving target with a mouse – is common to many PC game genres. Some examples include: 1) top-down shooters (e.g., Figure 3 – Nuclear Throne, Vlambeer, 2015) where the player aims a projectile at opponents by moving the mouse to the intended target; 2) first person shooters (FPS) (e.g., Figure 4 – Call of Duty, Activision, 2003) where players use the mouse to pan the game world to align a reticle over a moving opponent and shoot; and 3) multiplayer online battle arenas (MOBAs) (e.g., Figure 5 – League of Legends, Riot Games, 2009) where players move a skill shot indicator with a mouse to target a moving opponent with a spell.

Juke! is written in Python using tkinter, and runs in full screen mode at 1080p resolution (1920x1080 pixels) and 30 f/s. For clarity, Table 1 provides the definition of terms used in describing Juke! behavior.

The user begins each round by clicking a small green circle in the middle of the screen. This situates the user’s mouse cursor at the same starting location each round. Upon clicking, the green circle disappears and a red target appears at a random location a short distance from the center of the screen.

The target moves with force-based physics CITE, applying an acceleration in the target’s intended direction, with a limit on the maximum speed.
