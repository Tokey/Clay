# Study notes: Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games

Venue/year: FDG 2026 2026
Original length: about 3745 words

## Abstract (summary of the study; do not copy its sentences)
Frametime spikes can disrupt gameplay in games, affecting both player performance and experience, but the effects of these spikes on navigation based tasks is not well-studied. This work investigates how frametime spikes impact players performing navigationfocused tasks in a platformer game. An open-source platformer game, SuperTux Classic, was modified to deliberately create spikes in frametimes when players performed certain actions, while recording performance and assessing quality of experience (QoE). Thirtyone participants completed eight distinct navigation-based tasks, each with predetermined spike durations. Analysis of the data shows that the effects of frametime spikes on player performance depends on the task, but the effects on QoE are largely independent of task.

## Section headings of the original
- 1 Introduction
- 2 Related Work
- 2.1 Impact of Frame Rate on Games
- 2.2 Frametime Variation and Games
- 2.3 Navigation-Based Game Tasks
- 3 Methodology
- 3.1 Game Overview
- 3.2 Modifications for Experiments
- 3.3 User Study
- 3.4 Demographics
- 3.5 Hardware
- 4 Analysis
- 4.1 Performance
- 4.2 Visual Smoothness/Quality of Experience
- 5 Discussion
- 6 Limitations
- 7 Conclusion

## Figure and table captions of the original (what was measured and shown)
- Figure 1: Super Tux Classic in-game screenshot. The player guides the penguin from the left platform across the gap to the right ledge. Touching the bell completes the jump.
- Figure 1 shows a screenshot of SuperTux Classic. In this screenshot player needs to jump over the gap and collect the bell to finish the level. The screenshot also demonstrates all the UI elements present during gameplay.
- Figure 2: Interaction task level layouts. Red blocks represent stutter areas.
- Figure 3: Top row: basic jumps. Bottom row: complex jumps. Red blocks represent stutter areas; red tiles with an X indicate lava.
- Table 1: Experimental configuration.
- Figure 4: Overall success rate vs. spike magnitude. Mean with 95% confidence interval.
- Table 5 shows the 𝑅2 values for task QoE versus spike magnitude. The high 𝑅2 values show a strong relationship between frametime spike magnitude and QoE regardless of the task.
- Table 2: Participant Demographics
- Figure 5: Success rate vs. spike magnitude for each task. Mean with 95% confidence interval. Shaded areas indicate task type: green for interaction, blue for basic jumps, and purple for complex jumps.
- Table 3: Expected vs. measured frametime spike lag.
- Table 4: 𝑅2 values for player performance across tasks.
- Figure 6: Overall QoE vs. spike magnitude. Mean with 95% confidence interval.
- Table 5: Task and 𝑅2 value for player experience.
- Figure 7: QoE vs. spike magnitude for each task. Mean with 95% confidence interval. Shaded areas indicate task type: green for interaction, blue for basic jumps, and purple for complex jumps.