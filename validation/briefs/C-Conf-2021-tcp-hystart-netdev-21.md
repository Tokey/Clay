# Study notes: TCP HyStart Performance over a Satellite Network

Venue/year: Proceedings of the 0x15 NetDev Conference 2021
Original length: about 3664 words

## Abstract (summary of the study; do not copy its sentences)
TCP slow start is designed to begin at a conservative bitrate, but quickly ramp up to the available bandwidth. To avoid overshooting, TCP slow start has a HyStart mode (on by default in Linux) that may exit slow start before packets are lost. Unfortunately, HyStart may also exit slow start prematurely, making it take longer for TCP to reach intended bitrates. This is especially problematic for links with high bandwidth and high latency, such as an satellite Internet connection. This paper evaluates TCP HyStart performance over a commercial satellite Internet link, first evaluating how sender and receiver buffer size settings might limit throughput and subsequently assessing TCP with HyStart on versus TCP with HyStart off for both isolated and simultaneous flows. Analysis shows HyStart on (the default) significantly degrades TCP start-up performance, with average throughputs about half that of HyStart off during starting performance.

## Section headings of the original
- Introduction
- Related Work
- TCP Slow Start
- TCP over Satellite Networks
- Our Work
- Methodology
- Testbed
- Downloads
- Results
- Buffer Settings
- Recommendation
- HyStart
- Recommendation
- DELAY
- Conclusion

## Figure and table captions of the original (what was measured and shown)
- Figure 1: Satellite measurement testbed.
- Figure 2: wmem default. rmem: default, 2x starting, 2x max, all 60 MB.
- Figure 3: wmem 60 MB. rmem default, 2x starting, 2x max, all 60 MB.
- Figure 4: 60 Mbyte wmem and rmem settings.
- Figure 5: HyStart on/off overall.
- Figure 6: HyStart on/off start-up
- Figure 7: HyStart options.