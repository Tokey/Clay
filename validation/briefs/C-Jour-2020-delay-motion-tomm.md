# Study notes: The Impact of Motion and Delay on Selecting Game Targets with a Mouse

Venue/year: ACM Transactions on Multimedia, Computing, Communication and Applications (TOMM) 2020
Original length: about 9216 words

## Abstract (summary of the study; do not copy its sentences)
All real-time computer games, particularly networked computer games, have a delay from when a player starts an action (e.g., clicking the mouse) until the game renders the result (e.g., firing a projectile). This delay can degrade both player performance (e.g., reduced game score) and quality of experience (e.g., the game is less fun). While previous work has studied the effects of delay on commercial games and individual game actions, a more detailed understanding is needed of the effects of delay on moving target selection with realistic target motion, a common scenario in many games. This paper presents an in-depth study of the effects of delay on the fundamental game action of selecting a moving target with a mouse while varying two parameters for the target motion – turn frequency and turn angle. We design and implement a custom game where players select moving targets using a mouse, while the game controls both the target motion and input delay. Analysis of data gathered in a 56-person user study shows both target selection time and accuracy degrade with delay. However, both selection time and accuracy increase with the frequency and angle of changes in the target’s movement, because turning slows targets down even while making them less predictable. We set these results in the context of other studies of delay and target selection by comparing our findings to those in seven other previously published papers that investigated the effects of delay on target selection.

## Section headings of the original
- 1 INTRODUCTION
- 2 RELATED WORK
- 2.1 Models of User Input
- 2.2 Network Games
- 2.3 Cloud-based Games
- 2.4 Game Actions
- 3 METHODOLOGY
- 3.2 User Study
- 3.3 Local System (Base) Delay
- 4 ANALYSIS
- 4.1 Demographics
- 4.2 User Performance
- 5 COMPARATIVE ANALYSIS
- 5.1 Selection of Papers
- 5.2 Dimensions of Comparison
- 5.3 Comparison of Results
- 5.4 Moving Targets
- 6 DISCUSSION AND CONCLUSION
- 7 FUTURE WORK

## Figure and table captions of the original (what was measured and shown)
- Fig. 2. Selection of a 2D moving target with a mouse is common to many PC game genres.
- Table 1. Definition of Terms
- Table 2. User Study Parameters
- Figure 3 shows graphs of cumulative distribution functions for selection time and accuracy. For the left graph (selection time), the x-axis is the elapsed time when the mouse button is clicked, and
- Fig. 3. Cumulative distribution functions, clustered by delay (milliseconds).
- Fig. 4. User performance averaged across all users.
- Fig. 5. User performance averaged across all users, data grouped by target jink angle.
- Fig. 6. Example paths traveled by 3 targets – no jinks, jink angle 90, jink angle 360.
- Fig. 7. User performance averaged across all users versus jink angle range.
- Fig. 8. User selection time averaged across all users, data grouped by minimum target jink interval.
- Table 3. 3-factor ANOVA – Delay, Jink Angle, Jink Interval
- Table 4. Summary Table of Selected Studies on Delay and Target Selection
- Table 4 presents a summary comparing the study parameters across the selected papers. Note, the results from the user study in our MMSys paper (Claypool, Cockburn and Gutwin [11]) are a superset of those presented in this paper (Section 4.2).
- Fig. 9. Selection time versus delay, stationary targets, data grouped by ID.