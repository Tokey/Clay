# Study notes: Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games

Venue/year: QoMEX 2025 2025
Original length: about 4061 words

## Abstract (summary of the study; do not copy its sentences)
Frametime spikes can disrupt gameplay in first-person shooter (FPS) games, affecting both performance and player experience. This paper examines how spikes during specific game events impact players. We developed a custom FPS game that maintains a steady 500 frames/s while inducing frametime spikes during weapon reloading, fast mouse movement, or targeting. Thirty-eight (38) participants played the game in a user study, providing both performance data and user-reported visual smoothness. Results show that spikes while targeting lowered accuracy and score, while spikes during reloads and mouse movement did not affect performance but still degraded user experience. These results suggest that both the relative timing and size of frametime spikes matter in FPS gameplay. Per-action models better account for average QoE when spikes happen, (independent of action).

## Section headings of the original
- I INTRODUCTION
- A Frametime Variation and Adaptive Displays
- B Frametime Variation and Cloud Games
- III METHODOLOGY
- A Game Description
- B Modifications for Experiments
- C User Study Procedure
- D Hardware
- IV ANALYSIS
- A Demographics
- B Player Performance
- C Player Experience
- V DISCUSSION
- VI LIMITATIONS
- VII CONCLUSION

## Figure and table captions of the original (what was measured and shown)
- Figure 1 shows a screenshot of Lead Rush. Hit markers appear on successful hits (yellow) and enemy destructions (red), though these are not shown in the figure.
- Fig. 1: Lead Rush screenshot. The enemy is the red orb in front of the player, indicated by the yellow arc at the top.
- TABLE I: User study round configuration
- TABLE II: System for user study. Data was collected using NVIDIA GeForce Experience (v3.28.0.412 - Experimental).
- TABLE III: Participant demographics.
- Table IV shows mean frametime spike count taken across all users and all rounds, with min, max and standard deviation.
- TABLE IV: Frametime spike count statistics per round.
- Fig. 2: Score for frametime spikes during different actions. Values are means with 95% confidence intervals as error bars.
- Fig. 3: Accuracy for frametime spikes during different actions. Values are means with 95% confidence intervals as error bars.
- Fig. 4: QoE for frametime spikes for different actions. Values are means with 95% confidence intervals as error bars.
- Fig. 5: Fraction acceptable versus QoE.
- Fig. 6: Mapped acceptability versus frametime spikes for different actions. Values are means with 95% confidence intervals as error bars.
- TABLE V: Exponential models of QoE (smoothness) for spike magnitude.