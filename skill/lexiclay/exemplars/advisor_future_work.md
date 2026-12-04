# Exemplars: future work (Claypool's first-author and lab papers)

Authentic paragraphs, in order, each tagged with its move label from the anatomy (<label>).
Use them to seed drafting: read 2-3 that match the study type, then write new text with the same moves,
sentence shapes and level of detail. Never copy sentences (the evaluator's copy guard removes 7-word overlaps).

### BBR’ - An Implementation of Bottleneck Bandwidth and Round-trip Time Congestion Control for ns-3 (C-Conf-2018_bbr-prime)  (C-Conf-2018_bbr-prime)

**7 FUTURE WORK**
[P77] <Opener> While a promising start, there are several areas of future work for extending BBR’ in ns-3.
[P78] <FW1> The current BBR’ implementation assumes the application always has data to send. BBR has specifications that deal with flows that are rate-limited by the application which could be incorporated (and validated and evaluated) into BBR’.
[P79] <FW2> BBR’ estimates the bottleneck bandwidth by computing the estimated receiver delivery rate based on Cheng et al. [5]. While the core BBR’ implementation appears to work as expected, challenges that face the technique, such as packet reordering, packet loss, and ACK loss, could be built and tested in BBR’.
[P80] <FW3> While pacing is indicated as mandatory for BBR [4], preliminary tests with BBR’ without pacing suggest decent performance solely by controlling rates with the congestion window. Further evaluation can help determine when pacing benefits performance and when it might not be needed. BBR’ includes two alternate configuration options to disable pacing [6] that could be used for this.
[P81] <FW4> Future work also includes BBR’ evaluation over a wider-range of network conditions, including but not limited to capacities, topologies, protocols and application types. Evaluation on modern wireless networks such as 4G LTE, could include UEs with mobility, environments having mixed TCP versions and diverse applications.
[P82] <FW5> Since many simulations target large scale networks, the efficiency of the BBR’ ns-3 module could be analyzed and improved, as necessary.

### The Impact of Motion and Delay on Selecting Game Targets with a Mouse (C-Jour-2020_delay-motion-tomm)  (C-Jour-2020_delay-motion-tomm)

**7 FUTURE WORK**
[P113] <Refine parameter ranges (refers back to Sec. 4); find thresholds> As noted in Section 4, in order to refine understanding of the effects of target turn angle and frequency, future work could provide for additional testing of more angles between 90 degrees and 360 degrees, as well as turn intervals greater than 150 milliseconds. Finding the threshold for tolerable delay for different movement parameters could also be of interest.
[P114] <A factor held constant, to be varied> While our study controlled for target turn angle, turn interval and a maximum target speed, the acceleration force applied was constant. The magnitude of the force affects the target speed over time, particularly in the presence of turns. Future work could explore a range of forces, perhaps coupled with different maximum speeds.
[P115] <Directions from the comparison> Our comparative analysis suggest a closer examination of target speed and target size with delay may be warranted. Similarly, the impact of acceleration (and deceleration) on the user performance in target selection could be explored.
[P116] <Jitter> While local delays are fairly constant, network delays can vary considerably with bursts of traffic. Thus, future work might examine the effects of delay jitter on target selection, particularly relevant for cloud-based games.
[P117] <A new game action (steering), with the law defined in parentheses> Since another common game action is steering – navigating an avatar/vehicle down a virtual path – future work might study steering in the presence of delay. Although initial studies have been carried out in this area (e.g., Friston et al. [15]), further work is needed to develop a revised steering law [1] (a predictive model of human movement that describes the time required to navigate, or steer, through a 2-dimensional tunnel) in the presence of delay.
[P118] <"Last, but not least"> Last, but not least, all studies, ours as well as the seven examined for comparative analysis, have sample pools drawn from university students. Future work could conduct user studies over a broader age range, perhaps considering additional demographic breadth as well.
