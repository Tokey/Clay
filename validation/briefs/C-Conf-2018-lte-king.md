# Study notes: Who is the King of the Hill? Traffic Analysis over a 4G Network

Venue/year: Proceedings of the IEEE International Conference on Communications (ICC) 2018
Original length: about 2711 words

## Abstract (summary of the study; do not copy its sentences)
The increase in radio link capacities has brought significant growth in number and variety of mobile applications. To support these applications, network providers and researchers need an up-to-date, thorough understanding of the composition of 4G LTE traffic. In this paper, we conduct a deep study over a tier-1 U.S. wireless carrier to measure and analyze 4G LTE traffic. We collect data on 2.5+ million flows from 5000+ user devices, analyzing cross-layer characteristics for IPv4/6, HTTP/S and newly emerging Quick UDP Internet Connection (QUIC) traffic, with analysis extracted for the most prolific domains. To the best of our knowledge, our QUIC traffic analysis is the first published from a carrier’s perspective. Results show data from multimedia sources (audio, video and images) dominate link capacities, with video, in particular, being the “king of the hill”. Detailed analysis suggests methods for identifying encrypted video traffic, potentially leading to improved services that can provide network treatments for video.

## Section headings of the original
- I INTRODUCTION
- II RELATED WORK
- III METHODOLOGY
- IV NETWORK CHARACTERISTICS
- B Use of Encryption
- C Flow Statistics
- D Network Latency
- V MOBILE APPLICATIONS
- A Top Content Providers
- B Top Applications
- C YouTube Traffic
- VI CONCLUSIONS

## Figure and table captions of the original (what was measured and shown)
- Fig. 1. Traffic Gathering and Analysis Architecture
- Fig. 2. Application Layer Protocol Distribution
- Figure 3(d) depicts a CDF of TCP initial RTTs (the x-axis, logscale). The median is 79 ms, possibly due to UE buffering [17]. The TCP RTT distribution shows a heavy-tailed tendency.
- Fig. 3. Transport Layer Flow Analysis
- Fig. 4. Traffic from Google, Facebook and Apple
- Figure 4 depicts the traffic volume (y-axis) from the top 5 content providers (x-axis) observed in our traces: YouTube, Google, Instagram, Facebook, and Apple.
- Figure 6 compares key statistics for YouTube flows – googlevideo (video), ytimg (images), quic youtube (likely video) and quic misc (unlikely video).
- Figure 6(a) depicts the distributions of the flow durations (x-axis). From the figure, flow duration by itself is not a good
- TABLE I SNIS FROM YOUTUBE
- Fig. 6. YouTube Flow Analysis