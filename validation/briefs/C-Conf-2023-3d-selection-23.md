# Study notes: The Impact of Latency on Target Selection in First-Person Shooter Games

Venue/year: Proceedings of the ACM Multimedia Systems Conference (MMSys) 2023
Original length: about 7138 words

## Abstract (summary of the study; do not copy its sentences)
While target selection in a 2D space is fairly well-studied, target selection in a 3D space, such as shooting in first-person shooter (FPS) games, is not, nor are the benefits to players for many latency compensation techniques. This paper presents results from a user study that evaluates the impact of latency and latency compensation techniques on 3D target selection via a bespoke FPS shooter. Analysis of the results shows latency degrades player performance (time to select/shoot a target), with subjective opinions on Quality of Experience (QOE) following suit. Individual latency compensation techniques cannot fully overcome the effects of latency but combined techniques can, letting players perform and feel as if there is no network latency. We derive a basic analytic model for the distribution of the player selection times which can be part of a simulation of a full-range of FPS games.

## Section headings of the original
- ABSTRACT
- 1 INTRODUCTION
- 2 RELATED WORK
- 2.1 Target Selection
- 2.2 Local Latency and Games
- 2.3 Network Latency and Games
- 2.4 Latency compensation Techniques
- 3 METHODOLOGY
- 3.2 Testbed Setup
- 3.3 User Study Procedure
- 4 ANALYSIS
- 4.1 Demographics
- 4.2 Without Latency Compensation
- 4.3 With Latency Compensation
- 4.4 Local Latency and Network Latency
- 4.5 Target Motion
- 4.6 Models
- 5 DISCUSSION
- 6 LIMITATIONS
- 7 CONCLUSION

## Figure and table captions of the original (what was measured and shown)
- Figure 2: Client and server configuration.
- Table 1 summarizes the user study parameters.
- Table 1: Experimental parameters for the user study.
- Table 2: Demographic information
- Table 3: Player skill, first hit time and QoE
- Figure 3: Versus network latency without latency compensation
- Figure 4: Versus network latency with latency compensation
- Figure 7a depicts the cumulative distribution functions (CDFs) of elapsed time. The x-axis is length of elapsed time in seconds and the y-axis is the cumulative distribution. The data is grouped for three3
- Figure 5: Versus local latency with 100 ms network latency
- Figure 6: Versus target motion
- Figure 7: Distributions of first hits
- Table 4: Models for elapsed time distributions (Equation 1)