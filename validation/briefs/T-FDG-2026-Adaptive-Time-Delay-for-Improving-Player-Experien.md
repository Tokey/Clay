# Study notes: Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency

Venue/year: FDG 2026 2026
Original length: about 6352 words

## Abstract (summary of the study; do not copy its sentences)
In a multiplayer networked game, actions for players with higher latencies are received and (potentially) acted upon later than players with lower latencies, leading to unfairness, especially important in competitive games. Time delay is a latency compensation technique that can mitigate this unfairness by adding latency to players with lower latency so that all players experience the same latency. Although this provides equal latency to all players, it unnecessarily degrades the responsiveness for the lower-latency players when the players are not interacting. We propose an adaptive time delay technique that only adds latency to low-latency players when they are interacting with players with higher latency. We conducted three separate user studies assessing player performance and experience with network latency and different compensation techniques. Analysis of the results shows adaptive time delay improves average quality of experience compared to fixed time delay while preserving time delay’s fairness.

## Section headings of the original
- 1 Introduction
- 2 Related Work
- 2.1 Latency and First-Person Shooter Games
- 2.2 Latency Compensation to Improve Fairness
- 3 Methodology
- 3.1 Study 1 - Zombiefield
- 3.2 Study 2 - Last Stand
- 3.3 Study 3 - Color Clash
- 4 Analysis
- 4.1 Demographics
- 4.2 Responsiveness
- 4.3 Fairness
- 4.4 Adaptation Strategy
- 4.5 Summary
- 5 Discussion
- 6 Limitations
- 7 Conclusion

## Figure and table captions of the original (what was measured and shown)
- Figure 1: Latency between client and server.
- Figure 2: Latency and fairness.
- Figure 3: Time Delay.
- Figure 4: Simulating network latency.
- Figure 5: Adaptive time delay activation based on potential player interaction.
- Figure 6 shows a Zombiefield screenshot. The heads-up display (HUD) shows score, high-score, duration, health, rounds, ammo, kills and deaths.
- Figure 6: Zombiefield in-game screenshot.
- Figure 7: Last Stand in-game screenshot.
- Figure 8: An overview of Color Clash’s map.
- Figure 9: Painted tiles in the Color Clash map.
- Table 1: Summary of the user studies.
- Table 2: Participant demographics summary.
- Figure 10: QoE comparison between adaptive time delay and fixed delay.
- Figure 11: Cumulative distributions of delay on (%) for the highest latencies.