# Study notes: Measurement of Cloud-based Game Streaming System Response to Competing TCP Cubic or TCP BBR Flows

Venue/year: Proceedings of the ACM Internet Measurement Conference (IMC) 2022
Original length: about 6583 words

## Abstract (summary of the study; do not copy its sentences)
Cloud-based game streaming is emerging as a convenient way to play games when clients have a good network connection. However, high-quality game streams need high bitrates and low latencies, a challenge when competing for network capacity with other flows. While some network aspects of cloud-based game streaming have been studied, missing are comparative performance and congestion responses to competing TCP flows. This paper presents results from experiments that measure how three popular commercial cloud-based game streaming systems – Google Stadia, NVidia GeForce Now, and Amazon Luna – respond and then recover to TCP Cubic and TCP BBR flows on a congested network link. Analysis of bitrates, loss rates and round-trip times show the three systems have markedly different responses to the arrival and departure of competing network traffic.

## Section headings of the original
- ABSTRACT
- 1 INTRODUCTION
- 2 RELATED WORK
- 2.1 TCP Cubic and BBR
- 2.2 Interaction Between Congestion Control Algorithms
- 2.3 Cloud-based Game System Measurements
- 3 METHODOLOGY
- 3.1 System and Game Selection
- 3.2 Network Conditions
- 3.3 Measurement Testbed
- 3.4 Experiments
- 4 ANALYSIS
- 4.1 Bitrates
- 4.2 Adapativeness and Fairness
- 4.3 Indicators of Quality of Experience
- 5 LIMITATIONS AND FUTURE WORK
- 6 CONCLUSIONS

## Figure and table captions of the original (what was measured and shown)
- Figure 1: Measurement testbed.
- Table 1: Game system bitrates without capacity constraints or competing traffic. Units are Mb/s. Mean values are reported with standard deviations in parentheses.
- Table 2 provides a summary of the key experimental parameters.
- Table 2: Experimental parameters.
- Figure 3: Ratio of bitrate difference (i.e., difference ÷ capacity) for a game system competing with a TCP Cubic flow or a TCP BBR flow.
- Figure 4 shows scatter plots of adaptiveness versus fairness, with Figures 4a and 4b showing the game system competing with TCP Cubic and TCP BBR flows, respectively.
- Table 3: Round-trip time (ms) without a competing TCP flow.
- Table 4: Round-trip time (ms) with a competing TCP flow.
- Table 5: Frame rate (f/s) with competing TCP flow.