# facts.md: 3D target selection with latency (module tests T01 and T05)

Facts only, as a research team would have them before writing: the system, the study, the data and what the analysis found.
Taken from a published lab paper that the skill has never seen. The paper's framing, research questions, figure plan and
structure are deliberately left out: producing them is the test.

## Game

- Custom first-person shooter-type game made in Unity that isolates 3D target selection (shooting).
- The player stays at a fixed position in a corner of one square room (36 m by 36 m, no cover or obstacles); the player can rotate to aim but cannot move.
- The opponent is a bot that spawns at one of three locations in the field of view and moves along one of three linear paths; it changes direction (every 3.0-8.7 s, SD 1.4 s) and jumps (every 1.4-10.0 s, SD 2.4 s). These movement patterns were extracted from player data in an earlier CS:GO user study by the same lab.
- The bot's 3D size is fixed, but its 2D size on screen changes from 1.6 cm² (far) to 2105 cm² (close).
- Weapon: a pistol with unlimited ammunition, 1 shot every 250 ms; 2 hits kill the bot. The bot cannot shoot back, but the player's health bar drops the longer the player takes (urgency).
- A round ends when the bot is killed or after 40 s. Game engine update rate 50 Hz.
- Logs per frame: score, enemy position, 2D reticle-to-avatar distance, 3D player-to-bot distance; every shot as hit or miss with timestamps.
- Client-server architecture with an authoritative server. Without latency compensation, all input goes to the server and the client renders the server's state.
- Two latency compensation techniques implemented: self-prediction (client predicts own orientation changes) and time warp (server resolves a shot against the game state at the time it was fired on the client; in this game the client computes the outcome and notifies the server, since a proctor rules out cheating).

## Testbed

- Dedicated on-campus lab. Server and client: Alienware PCs, Intel i7-4790K @ 4 GHz, 16 GB RAM, Intel HD 4600 graphics, Ubuntu 20.04 LTS (kernel 5.4), connected by LAN.
- Client monitor: 25" Lenovo Legion, 1920x1080, 240 Hz, AMD FreeSync, 1 ms response. Mouse: Logitech G502, 12k DPI, 1000 Hz polling.
- Base local latency measured with a 1000 f/s camera (Casio EX-ZR100), mouse click to screen change, 10 measurements: mean 22 ms, SD 5 ms.
- Local latency added with EvLag (open-source Linux input-delay tool): +3, +28, +53 or +78 ms, giving total local latencies of 25, 50, 75 and 100 ms.
- Network latency added with Linux tc/netem, split equally on uplink and downlink: round-trip 0, 50, 100 or 150 ms.

## Independent variables (levels)

- Local latency: 25, 50, 75, 100 ms.
- Network latency: 0, 50, 100, 150 ms.
- Latency compensation: none, time warp, self-prediction, both.
- Opponent motion: stationary, normal without jumping, normal.

## Conditions (not fully crossed)

- A) Local latency only (network 0 ms, no compensation, normal motion): local 50, 75, 100 ms. 3 conditions.
- B) Network latency x compensation (local 25 ms, normal motion): network 50, 100, 150 ms x 4 compensation settings. 12 conditions.
- C) Compensation with high local and network latency (network 100 ms, local 100 ms, normal motion): time warp, self-prediction, both. 3 conditions.
- D) Target motion (network 100 ms, local 100 ms, no compensation): normal, normal without jumping, stationary. 3 conditions.
- Each condition repeated 3 times: (3 + 12 + 3 + 3) x 3 = 63 rounds, plus 1 practice round (no added latency, not analyzed), plus 5 baseline rounds (no added latency, no compensation, normal motion) spread uniformly through the session to check consistency and fatigue: 69 rounds per participant. Round order randomly shuffled.

## Procedure

- IRB approved. Screener questionnaire on FPS experience to select participants with some FPS familiarity.
- In the lab: consent form; a reaction-time test (JavaScript in Chrome: wait for a color change, click; 10 times, averaged).
- Practice round, then the 68 study rounds.
- After each round, a QoE rating on a 5-point scale: "Rate the quality of the previous game round" (Excellent, Good, Fair, Poor, Bad).
- After all rounds: demographics questionnaire (time spent playing games, self-rated game expertise).
- About 1 hour per participant; a proctor was present. Recruited via university email lists; raffle for a $25 Amazon gift card; many received course credit.

## Measures

- Elapsed time to the first hit and to the second hit (s), from the bot spawning.
- Accuracy (% of shots that hit), for the first and second hit.
- QoE rating (1-5).
- Reaction time (ms), demographics.

## Results the analysis produced

- 39 participants recruited and completed the study. Reaction times averaged about 200 ms.
- Without compensation, local and network latency are combined into total latency (prior lab work showed they have an equivalent effect when there is no compensation): 25, 50, 75, 100, 125, 175, 200 ms.
- Without compensation, elapsed time and accuracy degrade linearly with total latency. Accuracy linear fits: first hit R² 0.92, p = 0.001; second hit R² 0.87, p = 0.002. An extra 100 ms of total latency lowers accuracy by about 13% (first hit) and about 8% (second hit). Second-hit times also depend on the 250 ms firing rate, so the rest of the analysis uses the first hit only.
- QoE and first-hit elapsed time correlate at R = -0.32.
- With compensation (local latency 25 ms, network 0-150 ms), elapsed-time linear fits: none R² 0.95, p = 0.025; self-prediction R² 0.89, p = 0.057; time warp R² 0.88, p = 0.061; both R² 0.03, p = 0.82. Each technique alone mitigates about the same amount; both together nearly remove the effect of network latency on elapsed time, accuracy and QoE (QoE with both: R² 0.25, p = 0.67).
- With local latency of 100 ms added (network 100 ms), the compensation techniques still help, but performance stays worse than at 25 ms local latency because compensation does not address local latency. Elapsed time 25 vs 100 ms local latency: none p < 0.001; self-prediction p = 0.17; time warp p = 0.005; both p < 0.001. Accuracy: none p < 0.001; self-prediction p = 0.12; time warp p = 0.36; both p = 0.094. QoE: none p = 0.92; self-prediction p = 0.75; time warp p = 1.0; both p = 0.041; with both techniques QoE improves from about 3.25 to 3.75 at 25 ms local latency.
- Target motion (local and network latency 100 ms each): a stationary target takes about half the elapsed time and gets about twice the accuracy of a moving target; jumping does not significantly degrade shooting performance.
- First-hit elapsed time distributions (normal motion, no compensation) shift with latency; an exponential CDF model of elapsed time T with total latency L and three constants a, b, c (equation available) fits well: average R² 0.98, average RMSE 0.041. Parameters a, b, c are available per latency.
- Data available for tables: demographics, per-participant skill vs first-hit time and QoE, model parameters.
