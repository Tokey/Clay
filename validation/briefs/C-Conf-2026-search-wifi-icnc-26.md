# Study notes: Using SEARCH to Improve TCP Slow Start on Wireless Local Area Networks

Venue/year: Proceedings of the International Conference on Computing, Networking and Communications (ICNC) 2026
Original length: about 2966 words

## Abstract (summary of the study; do not copy its sentences)
TCP slow start faces challenges when running over wireless networks due to varying capacities and round-trip times caused by fluctuating channel conditions and cross traffic from competing flows. The TCP Slow start Exit At Right CHoke point (SEARCH) algorithm has been shown to improve slow start over satellite networks, but has not yet been evaluated over more commonly used wireless local area networks (LANs). This paper presents a performance evaluation of SEARCH on a busy campus Wi-Fi LAN, considering a range of network conditions. Our data shows that SEARCH improves TCP’s initial bandwidth-probing behavior in a campus Wi-Fi environment by avoiding premature slow start exits and reducing packet loss compared to traditional TCP and TCP slow start augmented by HyStart.

## Section headings of the original
- I INTRODUCTION
- II RELATED WORK
- III METHODOLOGY
- A Wi-Fi Connection Strength
- B SEARCH Overview
- C Testbed
- D Download
- IV EVALUATION
- A TCP Link Capacity over Wi-Fi
- V CONCLUSION

## Figure and table captions of the original (what was measured and shown)
- Fig. 1: Wi-Fi RSSI on the WPI campus.
- Fig. 2: RSSI versus throughput on the WPI campus.
- Fig. 3: TCP acknowledged delivery of data over time.
- Figure 4(a) shows an example, depicting throughput over time (in 15 ms intervals) computed from a Wireshark pcap file on the client. The throughput is generally high (around
- TABLE I: SEARCH, HyStart enabled, HyStart disabled over Wi-Fi (throughputs measured from the server-side tcpdump)
- Fig. 4: TCP download performance: (a) throughput over time, (b) throughput distribution, (c) cwnd over time, and (d) RTT over time. The ‘at capacity’ point is the median of the throughputs over the first second, and the ‘exit’ is the slow start exit time.
- TABLE II: Exit analysis for SEARCH, HyStart enabled, HyStart disabled over Wi-Fi.