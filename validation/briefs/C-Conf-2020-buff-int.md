# Study notes: Measuring and Modeling the Impact of Buffering and Interrupts on Streaming Video Quality of Experience

Venue/year: Proceedings of the 18th International Conference on Advances in Mobile Computing & Multimedia (MoMM) 2020
Original length: about 4209 words

## Abstract (summary of the study; do not copy its sentences)
Streaming video clients use playout buffers to smooth out variations in network bitrates, especially important for mobile devices. The playout buffer sizes trade-off: the time delay before a video starts playing with interrupts when a video stops playing in the middle. The best buffer size a client should choose for the video and network conditions depends upon the relative impacts of buffering delays and interrupts on the user quality of experience (QoE). We design user study experiments that isolate buffering delays and interrupts, allowing for direct, quantitative comparisons of the impact on QoE for buffering delays versus interrupts. In our user study, over thirty users watched and rated 17 videos with a broad range of content, encoded with varying amounts of buffering delays and interrupts. Analysis of the data reveals interrupts more costly to QoE than the corresponding amount of buffering by a factor of about 2 to 1. The data is used to construct an analytic model of QoE which incorporates the impacts of buffering delays and interrupts, a model that can be a tool for assessing and improving how streaming video clients pick buffer sizes to maximize user QoE.

## Section headings of the original
- ABSTRACT
- 1 INTRODUCTION
- 2 RELATED WORK
- 3 METHODOLOGY
- 3.1 Videos
- 3.2 Interface
- 3.3 Lab
- 3.4 Procedure
- 4 ANALYSIS
- 4.1 Demographics
- 4.2 Results
- 4.3 Model
- 5 CONCLUSION

## Figure and table captions of the original (what was measured and shown)
- Figure 1: Playout buffer as part of a streaming video system.
- Figure 2: Video quality of experience for buffering and interrupts. The best quality is at the origin. Lines represent regions of equivalent quality.
- Figure 3: User study interface.
- Figure 4: Lab for user study.
- Figure 5: Content ratings. Horizontal bars are mean ratings across all users, shown with standard error bars.
- Figure 6: Cumulative distribution of annoyance for buffer delay.
- Table 1: Buffer delay annoyance t tests and effect sizes.
- Figure 7: Cumulative distribution of annoyance for number of interrupts.
- Table 2: Interrupt annoyance t tests and effect sizes.
- Figure 8: Mean annoyance for buffer delay (bottom axis and trendline) and interrupts (top axis and trendline).
- Figure 9: QoE for interrupts versus buffer delay. The curved line depicts where annoyance from buffer delay (x-axis) equals the annoyance from number of interrupts (y-axis).
- Figure 10: Choosing Buffer Size. Red zig-zag line represents video quality for different buffer sizes. QoEs for indicated points are shown in upper right.