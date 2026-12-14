# Anatomy: Who is the King of the Hill? Traffic Analysis over a 4G Network (C-Conf-2018_lte-king)
## 1. Study type and thinking process
- Study type: measurement study (passive carrier-side traffic capture and cross-layer analysis); no user study, no participants.
- Research questions / goals (inferred; none stated as RQs): what is the composition of 4G LTE traffic (protocols, encryption, flows, latency, apps)? How much is QUIC? Which providers and apps dominate? Can encrypted video be detected from flow features?
- Stated goal sentence: "network providers and researchers need an up-to-date, thorough understanding of the composition of 4G LTE traffic" [P1].
- Motivation chain:
  - Context: LTE capacity has "propelled subscribers to access many Internet services" with QoS needs beyond Web traffic [P2].
  - Problem: PEPs and eNodeBs cannot identify content type as TLS/SSL and firewalls grow; blind rate increases confuse DASH clients [P3].
  - Gap: operator data is "typically not shared with the broader community"; earlier studies (Huang, Xu) cover only TCP/HTTP, no QUIC [P4, P11-P13].
  - This paper: analysis of 2.5+ million flows from 5000+ devices of a tier-1 U.S. carrier, Nov 2016 [P5].
  - Approach: middle-box "AppDetect" mirrors traffic, builds flow records, classifies by reverse DNS, HOST names and SNI [Fig. 1 text].
  - Key findings: HTTPS 38% of volume, YouTube 22%, QUIC about 64% of UDP volume, IPv6 53% of volume [P6-P9].
  - Implications: payload-agnostic classification; video detection via per-packet payload length plus throughput [P9, P47].
- Design decisions with justification:
  - Report-everywhere framing | repeated measurement shows stability or trends | "report everywhere, report often" [P4]
  - Daytime two-day capture | not stated beyond the schedule | "during the daytime (local time 9:00am-4:00pm) on two successive days" [P16]
  - No subscriber identifiers | privacy | "Respecting customer privacy, we did not collect subscribers' IDs" [P16]
  - Classify by SNI/HOST/reverse DNS, not reverse DNS alone | cloud hosting misleads | "reverse DNS using just the server's name is not sufficient" (Fig. 1 text)
  - RTT from TCP handshake and DNS pairs | only observable at middle-box | "We estimate the RTT for TCP from the three-way handshake" [P28]
  - Skip volume/duration/rate correlation analysis | space | "Due to space constraints, we do not present such analysis here." [P22]
  - Group Facebook Messenger with generic | encryption migration blocks separation | "hence they are grouped together" [P35]
  - Subtract partner traffic from Akamai | Akamai serves others | "these totals are subtracted from Akamai's volume" [P39]
- User-study fields: not applicable (no IVs, DVs, participants, questionnaires, exclusions). Closest analogue: unit is the flow; N = over 5000 devices, 2.5 million flows, 85 GB, 7 hours/day on Nov 7-8, 2016.
- Analysis actually performed: descriptive only. CDFs of flow duration, volume, rate, TCP RTT and DNS time; stacked/bar volume and flow-count breakdowns by protocol, provider and app; per-class YouTube CDFs (duration, volume, throughput, payload length); a SNI table. No hypothesis tests, no CIs.
- Order of results: IP protocol, encryption, flow statistics (duration, size, rate), latency, then top providers, top apps, YouTube; ends with video-detection candidates.
- Scope, generalization, hedging:
  - Scoped to a region and time: "a U.S. tier-1 wireless carrier's network in the south central U.S. (e.g., Oklahoma) in November 2016" [P5].
  - Hedges on interpretation: "This may mean that Google has moved its default services to IPv6" [P31]; "might be a good candidate" (Fig. 6c text).
  - Time-stamped claims: "Note, at the time of this study" [P18]; "a current (late 2016) commercial mobile network" [P48].
  - Novelty hedge: "To the best of our knowledge" [P1, P5, P13].
## 2. Section-by-section move map
### Abstract - purpose: compress motivation, data, novelty, findings, implication
[P1] context-need: LTE growth, need for traffic understanding | template: {Trend} has brought {growth} in {mobile applications}.
[P1] study-claim: "we conduct a deep study" with dataset sizes | template: In this paper, we conduct a {deep study} over {data source} to {measure and analyze X}.
[P1] novelty claim | template: To the best of our knowledge, our {X} analysis is the first published from {perspective}.
[P1] results then implication | template: Results show {finding}, with {X}, in particular, being the "{nickname}". Detailed analysis suggests {method}.
### I INTRODUCTION - purpose: establish need, gap, scope, numbered findings, roadmap
[P2] context: LTE enables services with QoS demands | template: The {properties} of {technology} have propelled {users} to {do X}, which, in turn, have {requirements} [refs].
[P3] problem: PEPs and encryption block QoS decisions | template: To improve {goal}, many {actors} have introduced {X} [refs]. However, growth in {Y} makes it increasingly difficult for {Z} to {do W}.
[P4] gap and call to repeat measurement | template: Given the rapid rate of evolution of {X}, {Y} should be repeated frequently, sampled at many different {vantage points}.
[P4] value of replication | template: Confirmation of results that may appear elsewhere is valuable as it suggests stability, while new results show trends.
[P5] this paper + scope + novelty | template: This paper presents analysis of {traffic} from {source} in {time}, with over {N} {units} contributing over {M} {units}.
[P6-P9] numbered findings list (numbers inline, five findings) | template: {N}) {Subject} accounts for {X}% of traffic volume, {comparison}.
[P10] roadmap, one sentence, semicolon-joined | template: The rest of the paper is organized as follows: Section {N} {verb}s {X}; Section {M} {verb}s {Y}.
### II RELATED WORK - purpose: contrast with two prior measurement studies and motivate classification
[P11] prior work + limitation + our addition | template: {Author} et al. {past verb} {X} [ref]. While helpful to {Y}, their analysis only focused on {Z}. Our work provides {W}.
[P12] prior method outdated | template: While effective for {X} in {year}, their method is ineffective for {Y} that has emerged since then.
[P13] shared gap: neither covers QUIC | template: Neither {A} [ref] nor {B} [ref] provided results for {X}.
[P14] motivating evidence: mistaken differentiation | template: {Author} et al. found that {finding} [ref]. The above research motivates the need for {X}.
### III METHODOLOGY - purpose: describe the data capture
[P15] section opener | template: This section describes our methodology to {gather and analyze X}.
[P16] data capture facts and privacy | template: We use our architecture to gather data during {time} on {days}. Respecting customer privacy, we did not collect {X}.
(Fig. 1 text, as extracted into captions) architecture and classification logic; flows terminate on TCP FIN or 60 s idle; stored in Cassandra.
### IV NETWORK CHARACTERISTICS - purpose: transport-level and encryption analysis
[P17] opener: "This section analyzes IP protocol, use of encryption, flow statistics and latency."
(Fig. 2 text) IP version and protocol breakdown; flow counts vs volume.
### IV-B Use of Encryption
[P18] QUIC definition and share, pointer to later sections | template: {X} [ref], a {definition}, accounts for {N}% of traffic volume.
### IV-C Flow Statistics
[P19] totals and flow-count vs volume contrast | template: Of the {N} total data, {X}% is {Y}, with the rest contributing an insignificant {Z}.
[P20] metrics chosen and why | template: We analyze characteristics important for {purpose}: {a}, {b}, and {c}.
[P21] metric definitions, three parallel sentences | template: {Metric} is calculated from {formula}.
[P22] omitted correlations | template: Note, we observe {X}, similar to other studies. Due to space constraints, we do not present such analysis here.
[P23] Duration (run-in label): CDF read, percentages, named flow classes | template: {Fig} shows a {chart} of {X}. From the graph, most flows are "{class}" ({definition}) [ref] - {a}% of {A} and {b}% of {B}.
[P24] Size: CDF read, quantiles, surprise, Instagram case, future-work aside | template: {Fig} depicts CDFs of {X}. {Quantile claim}. Surprisingly, {x}% of {Y} ... - future work could investigate {Z}.
[P25] UDP volume contribution, QUIC pointer | template: Starting in {year}, {actor} deployed {X}. Section V provides more analysis of {Y}.
[P26] Rate: explanation then quantiles | template: Because of {cause}, {X} are generally lower than {Y}. {Fig} depicts CDFs of {Z}.
[P27] implication for performance tuning | template: ... making it difficult to {X}. This suggests focusing {treatment} on "{class}" flows.
### IV-D Network Latency
[P28] why RTT, how estimated | template: {Metric} is not typically useful for {X} but can be meaningful for {Y}. We estimate ...
[P29] explaining large initial RTTs via numbered causes | template: Since {prior fact} [ref], further investigation shows {X} are due to: 1) {cause}. 2) {cause}.
### V MOBILE APPLICATIONS - purpose: classify apps, providers, YouTube
[P30] opener + classification coverage | template: This section analyzes {X} based on {method}, classifying {N}% of the traffic (by volume).
### V-A Top Content Providers
[P31] Google: volume, encryption, IPv6, speculative reading | template: {Provider} is the largest ...; This may mean that {interpretation}.
[P32] QUIC in YouTube; implication for ISPs | template: Although only recently announced, {X} already constitutes {N}%. This suggests ISP should have ...
[P33] Facebook/Instagram | template: Similar to {A}, the data may mean {B} has migrated ...
[P34] Apple; unshown analysis | template: Our analysis (not shown) reveals that {X}.
### V-B Top Applications
[P35] app-labeling caveat (text partly truncated in extraction) | template: The label "{x}" consists of {N}, but because {reason}, hence they are grouped together.
[P36] top-10 share | template: The top {N} applications account for about {X} of traffic, {Y}% of the total traffic.
[P37] category count | template: {A} and {B} are the two most popular mobile application types. Among the top 10, 3 are ... and 4 are ...
[P38] Snapchat QUIC note | template: {X} is the only application using QUIC other than Google.
[P39] Akamai adjustment | template: Note {X} accounts for {N}, higher than {Y}. However, since ..., these totals are subtracted.
### V-C YouTube Traffic
[P40] rationale from projection | template: Since video is projected to make up {N}% of mobile traffic by {year} [ref], identifying video is critical for {goal}.
[P41-P42] how flows are separated (SNI, reverse DNS) | template: We differentiate {X} based on observed {Y} (Table I). Unfortunately, {Z} does not provide ...
[P43-P45] Table I reading and flow-duration/volume/throughput/payload findings (fragmented in extraction) | template: Based on frequency, the table suggests flows with {X} are likely carrying {Y}.
### VI CONCLUSIONS - purpose: restate, implications, acknowledgments
[P46] restate scope | template: This paper presents {analysis} from {source}, providing recent insight into {X} for comparison/confirmation with previous studies.
[P47] findings as design implications | template: Based on our analysis, the high volumes of {X} suggest renewed focus on {Y}.
[P48] contribution and use | template: In addition to providing {snapshot}, the results should be useful for researchers and network providers.
[P49] acknowledgments | template: We would like thank the anonymous {venue} reviewers for their valuable feedback.
## 3. Signature phrasing (verbatim quotes)
### section openers
- "This section analyzes IP protocol, use of encryption, flow statistics and latency." [P17]
- "This section describes our methodology to gather and analyze traffic from a tier-1 wireless carrier in the south central U.S." [P15]
- "This paper presents analysis of traffic from a U.S. tier-1 wireless carrier's network" [P5]
### paragraph openers
- "In order to provide enhanced QoS services beyond simply increasing bitrates, carriers need a better understanding" [P4]
- "Research has also illustrated that mobile service providers deployed incorrect traffic differentiation schemes" [P14]
- "Videos and social apps are the two most popular mobile application types." [P37]
- "Google (including YouTube) is the largest content provider over the carrier's network." [P31]
### transitions
- "Meanwhile, the UDP flow volume CDF also shows a heavy-tailed tendency" [P25]
- "However, growth in firewall and TLS/SSL use makes it increasingly difficult" [P3]
- "From the graph, most flows are" [P23]
- "Thus, we classify QUIC into two groups by using reverse DNS" [P42]
- "Unfortunately, QUIC does not provide any public header information similar to SNIs." [P42]
### introducing figures/tables
- "Figure 3(a) shows a cumulative distribution function (CDF) of TCP and UDP flow durations (the x-axis, logscale)." [P23]
- "Figure 3(b) depicts CDFs of flow volume (the x-axis, logscale)." [P24]
- "Figure 4 depicts the traffic volume (y-axis) from the top 5 content providers (x-axis)" (Fig. 4 text)
- "Offline analysis and aggregation produce Table I." [P43]
- "Figure 6(a) depicts the distributions of the flow durations (x-axis)." (Fig. 6 text)
### reporting results and numbers
- "90% of TCP flows are less than 27 KBytes, and 90% of UDP flows are less than 0.5 KBytes." [P24]
- "HTTPS accounts for 38% of traffic volume, more than HTTP (31%)." [P6]
- "Google's 22 GBytes of IPv6 traffic accounts for 49% of total IPv6 traffic, 9x higher than Google's IPv4 traffic (2.7 GBytes)." [P31]
- "The top 10 applications account for about 40 GBytes of traffic, 46% of the total traffic." [P36]
- "The median is 79 ms, possibly due to UE buffering [17]." (Fig. 3d text)
### statistical reporting
- "The mean size of IPv6 TCP flows is 81 KBytes, 7 times larger than the 11 KBytes IPv4 TCP mean." (Fig. 2 text)
- "55% of TCP flows and 95% of UDP flows are less than 2 seconds." [P23]
- "64% of DNS response times are less than 10 ms" (Fig. 3d text)
### describing the game/system
- "A middle-box labeled "AppDetect" mirrors traffic and builds flowlevel information based on 5-tuples" (Fig. 1 text)
- "Once a flow is identified, subsequent packets matching the same flow are used to accrue statistics." (Fig. 1 text)
- "Duration is calculated from the time between the first packet and the last packet of a flow." [P21]
### describing procedure/participants/hardware
- "The carrier mirrored traffic from one end-user (UE) pool in the south central U.S. with over 5000 users." [P16]
- "Our architecture extracted 85 GB of data, containing over 2.5 million flows." [P16]
### citing prior work
- "Huang et al. characterized mobile network usage and performance with a 10-day local packet capture [7], [1]." [P11]
- "Flach et al. found that globally 7% of connections are identified as policed [4]." [P14]
- "While effective for illustrating HTTP use in 2010, their method is ineffective" [P12]
### hedging/limiting
- "This may mean that Google has moved its default services to IPv6 for the North American market." [P31]
- "This suggests focusing throughput treatments on "elephant" flows that can have large congestion windows" [P27]
- "Applications running with a request/response protocol (e.g., HTTP) might never send enough data" [P27]
### limitations
- "Due to space constraints, we do not present such analysis here." [P22]
- "Our analysis (not shown) reveals that iTunes constitutes the majority of Apple's traffic." [P34]
- No dedicated limitations section; scope is stated as "at the time of this study" [P18].
### future work
- "future work could investigate causes for these TCP connection failures" [P24]
### conclusion closers
- "can lead to improved wireless network services, including content-based billing and improved quality of service" [P48]
- "warrants special attention since it greatly increases UDP volumes" [P47]
### abstract sentences
- "To the best of our knowledge, our QUIC traffic analysis is the first published from a carrier's perspective." [P1]
- "Detailed analysis suggests methods for identifying encrypted video traffic" [P1]
- "We collect data on 2.5+ million flows from 5000+ user devices" [P1]
## 4. Figures and tables
Fig. 1 | III | architecture diagram | boxes for UE, middle-box AppDetect, Cassandra | title-case noun phrase, no period: "Traffic Gathering and Analysis Architecture" | "Figure 1 depicts our measurement architecture." | paragraph-length explanation sits after the figure label in extraction (placed with caption block)
Fig. 2 | IV | paired bar charts (left: flow % ; right: volume GBytes) by IP version and protocol | title-case noun phrase, no period: "Application Layer Protocol Distribution" | "Figure 2 shows the breakdown of traffic for IPv4 and IPv6." | explanation after caption
Fig. 3(a)-(d) | IV-C, IV-D | CDFs, log-scale x-axis: duration, volume, rate, TCP RTT and DNS time | title-case noun phrase, no period: "Transport Layer Flow Analysis" | "Figure 3(a) shows a cumulative distribution function (CDF)" | first reference in text, panel text next
Fig. 4 | V-A | bar chart, volume (y) by top 5 providers (x) | "Traffic from Google, Facebook and Apple" no period | "Figure 4 depicts the traffic volume (y-axis) from the top 5 content providers (x-axis)" | after first mention
Fig. 5 | V-B | bar chart, broken y-axis 4-18 GBytes, top 10 apps | "Traffic from Top 10 Applications" no period | "Figure 5 depicts the traffic volume (on the y-axis) from the top 10 mobile apps/servers" | after
Fig. 6(a)-(d) | V-C | CDFs per YouTube flow class (googlevideo, ytimg, quic youtube, quic misc); dashed vertical line at 1.5 Mbps | "YouTube Flow Analysis" no period | "Figure 6 compares key statistics for YouTube flows" | after
Table I | V-C | SNI patterns and meanings | "TABLE I SNIS FROM YOUTUBE" all caps, no period | "Offline analysis and aggregation produce Table I." [P43] | table after first reference
Note: the extracted caption block here merges long panel-reading prose into captions; the prose is body text placed beside each figure.
## 5. Numbers, units and statistics conventions
- Units: spaced with capitalized byte units and no hyphen: "27 KBytes", "85 GBytes", "10 MBytes", "430 MBytes"; also "85 GB" once [P16]; rates "285 Kbps", "1.5 Mbps"; time "79 ms", "2 seconds", "1 minute", "60 seconds", "900 ms".
- Percentages without space: "38%", "99.9%", "53%"; ranges "over 2.5 million", "5000+" (no comma in 5000); "990K (39%)".
- Ratios: "9x higher", "7 times larger" (both forms).
- Parenthetical comparison values: "more than HTTP (31%)"; "(1.6 million)"; "(2.7 GBytes)".
- Typical quantile pattern: "90% of TCP flows are less than 27 KBytes".
- Central tendency: median "79 ms" and mean "81 KBytes"; no SD, no CI, no tests, no p-values, no effect sizes.
- Significance wording is absent; magnitude words used: "significantly increase" (non-statistical), "insignificant 10 MBytes" [P19].
- Hedged numbers: "about 80% of the total UDP traffic" [P25]; "about 40 GBytes" [P36]; "nearly 64%" [P8].
- Numerals used for all counts, including one: "3 are video applications" [P37]; "top 3" ; digits at sentence start: "90% of TCP flows", "11% of TCP flows".
- Years "late 2016", "Q2 of 2016"; Section numbering with Roman numerals.
## 6. Notable absences (things this paper never does)
- No user study, participants, questionnaire, or inferential statistics.
- No numbered research questions; no contribution list in the "our contributions are" form (a numbered findings list substitutes).
- No separate discussion or limitations section; no threats-to-validity paragraph.
- No first-person "I"; no apologies beyond "due to space constraints".
- No equations (metrics defined in prose).
- No hypotheses or significance language.
- No dedicated "future work" paragraph in the conclusion; only one inline aside [P24] and the roadmap promise in [P10].
- No definition of acronyms beyond first use in some cases (QCI, DASH, PEP defined inline only once).
- Captions never end with a period.
## 7. The 12 most specific rules an imitator must follow
1. Open every body section with a one-sentence scope line: "This section analyzes X, Y, Z and W." followed immediately by content.
2. State novelty with the exact hedge "To the best of our knowledge, ... is the first" in abstract, introduction and related work.
3. Present results as a numbered findings list in the introduction, each item starting with a subject and a percentage of traffic volume.
4. Close the introduction with a one-sentence, semicolon-joined roadmap: "The rest of the paper is organized as follows: Section II summarizes ...; Section III describes ...".
5. In related work use past tense for what others did ("Huang et al. characterized ...") then a limitation sentence beginning "While helpful ..." and an "Our work provides ..." sentence.
6. Introduce each figure with "Figure N shows/depicts {chart} of {variable} (the x-axis, logscale)" then read it with "From the graph, ..."
7. Report percentages as digits with %, byte units as "KBytes/MBytes/GBytes" with a space, and quantile claims as "90% of X flows are less than Y".
8. Follow a numeric reading with an interpretive sentence starting "This suggests" or "This may mean" (hedged, never "proves").
9. Use run-in bold-style labels (Duration. Size. Rate.) to organize multi-metric analysis within a subsection.
10. Define each metric in one short parallel sentence: "{Metric} is calculated from ...".
11. Address omissions explicitly and briefly: "(not shown)" or "Due to space constraints, we do not present such analysis here."
12. Write captions as title-case noun phrases without a final period; put the explanatory reading in body text, with the figure's axes in parentheses.
