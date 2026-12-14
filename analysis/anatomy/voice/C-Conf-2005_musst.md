# Voice: Game Server Selection for Multiple Players (C-Conf-2005_musst)
claypool_lab | 2005 | Proceedings of the 4th ACM Network and System Support for Games (NetGames)

Counts are rough, by eye, from the extracted text (about 65 paragraphs, roughly 3,000 words of body text).

## A. Section by section

### Abstract
- Moves in order:
  - Context: networked games with many servers, and why server choice matters ([P1]).
  - Gap: current tools "only consider the perspective of a single client" ([P1]).
  - Cost: manual coordination is "time-consuming, at best, and error-prone, at worst" ([P1]).
  - Contribution: "This paper presents an architecture", a working system, and a preliminary evaluation ([P1]).
- Sentence shapes: 7 to 8 sentences, about 20 to 30 words, declarative. Openings: "The increase in power and" [P1]; "The game server selected influences" [P1]; "Unfortunately, current game server selection" [P1]. Present tense. No "we".
- Templates:
  - "Unfortunately, current {tool} only consider {perspective}, leaving {group} to {task} manually." (about 15 words)
  - "This paper presents an architecture that allows {group} to {goal}." (about 12 words)
  - "{Task} is {adjective} at best, and {adjective} at worst." (about 10 words)
- Quotes:
  - "This paper presents an architecture that allows geographically dispersed players" [P1, P9]
  - "This manual server coordination process is time-consuming, at best, and error-prone, at worst" [P1]

### Introduction (P2 to P10)
- Moves in order:
  - Scale: online play is common and takes a share of traffic ([P2], cites [5]).
  - Why servers vary: individual users run servers ([P3]); why the choice matters: full servers, cheat protection, client versions ([P4]).
  - Latency: "Moreover, game players care about application to application latencies" ([P5]).
  - Multi-player problem and current browsers that serve one client only ([P6] to [P8]).
  - Proposal, then a roadmap in one semicolon-joined sentence ([P9], [P10]).
- Sentence shapes: about 12 sentences. Openings: "Many network games allow" [P3]; "And the choice of game" [P4]; "While somewhat flexible for one player" [P8]; "The rest of this paper" [P10]. One-word connectives ("And", "Moreover") open about 1 in 6 sentences. Present tense. Short plain sentences occur ("And the choice of game server matters." [P4]).
- Templates:
  - "Several studies have demonstrated the {effect} {X} can have on {outcome} ([cites])." (about 14 words)
  - "The rest of this paper is organized as follows: Section 2 describes {x}; Section 3 details {y}." (roadmap)
- Quotes:
  - "Several studies have demonstrated the negative effects latency can have on player performance" [P5]
  - "The rest of this paper is organized as follows" [P10]

### Related work (Section 2, tagged as introduction; P11 to P24)
- Moves in order:
  - Single-player baseline: the browser gets a master-server list and pings each server ([P11]).
  - Multi-player status quo: trial and error with an external channel ([P12], [P14]).
  - Worked example, two invented players in San Francisco and Tokyo, with Figure 1 ([P15] to [P20]).
  - Cost with a hypothetical timing ([P21], [P22]).
  - Tool description: QStat and how it measures latency ([P23], [P24]); command examples and a pointer to the system ([P25] to [P27]).
- Sentence shapes: about 30 sentences. Openings: "A player chooses a game" [P11]; "The server browser contacts" [P11]; "QStat obtains the latency" [P24]; "Player A begins with the servers" [P17]. Present tense for what tools and players do. Mostly active. Hypotheticals open with "Assume" or "Assuming" and use invented values.
- Templates:
  - "A {actor} chooses a {object} via a {tool}, a {tool gloss} that {verb}s {data}." (about 18 words)
  - "Assuming it takes {time} to {act}, {search} through {count} takes over {longer time}." (about 18 words)
- Quotes:
  - "The server browser contacts a well-known master server to obtain a list of the active game servers" [P11]
  - "The server with the lowest ping time to San Francisco most likely does not have the lowest ping time to Tokyo." [P17]

### Methodology or system (Sections 3.1 and 3.2; P27 to P48)
- Moves in order:
  - Architecture: a master process and local slave processes ([P27]); host and client roles ([P28] to [P30]).
  - Protocol: numbered steps 1 to 9 tied to Figure 2, one step per sentence ([P31] to [P39]).
  - Selection algorithm: culling, then choosing the best server ([P40] to [P42]).
  - Worked numeric examples with eight clients and Table 2, then the simple rule used ([P43] to [P47]).
  - Overhead with big-O terms ([P48]).
- Sentence shapes: about 40 sentences, long and list-heavy. Openings: "Typically, one player agrees to be a host" [P28]; "The host first selects game options" [P29]; "The first step is responsible" [P41]; "Currently, our system uses" [P47]. Present tense, with passives for procedure ("are specified", "are discarded"). Parentheses carry step numbers and examples.
- Templates:
  - "The {actor} first selects {options}, then waits for {count} {agents} to connect." (about 14 words)
  - "Assume {condition}, meaning that any {item} which {exceeds} {threshold} is discarded." (about 13 words)
- Quotes:
  - "The host remains in the listening state until the number of players that want to play together have connected." [P31]
  - "An algorithm that chooses the lowest average ping time will choose server A." [P44]

### Results or analysis (Section 4.1 setup, 4.2 results; P49 to P59)
- Moves in order:
  - Setup: four volunteers, the host's location, timing ([P49], [P50]); data kept for analysis ([P53]).
  - Figure 3: overall spread, then overlap, then the interpretation that location matters ([P54]).
  - Per-player comparison, with "This is somewhat surprising" ([P55]).
  - Fairness point: the chosen server is better for player D than for player A ([P56]).
  - Geolocation and Figure 5 ([P57]); comparison to manual methods with Table 3 and stated assumptions ([P58], [P59]).
- Sentence shapes: about 25 sentences. Openings: "Around 14:00 Eastern Standard Time," [P50]; "Broadly, the ping values vary" [P54]; "The overlap in ping distributions" [P55]; "The best game server chosen" [P56]. Findings are present; procedure is past ("each volunteer connected their client" [P50]). Mostly active, with the figure or result as subject.
- Templates:
  - "{Figure} depicts a {plot type} of {measure} for each {unit}." (about 12 words)
  - "{Measure} vary considerably for all {players}, with {low} under {value} and {high} over {value}." (about 15 words)
- Quotes:
  - "Figure 3 depicts a scatter plot of the game server pings (in milliseconds) for each player" [P54]
  - "This illustrates the potential unfairness of an algorithm that only considers lowest average ping time." [P56]

### Discussion
absent as a section. The closest material is the fairness paragraph ([P56]) and the overhead analysis ([P48]), both placed inside results or methods.

### Limitations
absent as a heading. The closest material is the critique of the centralized design ([P64]), placed in the summary.

### Conclusion and future work (Summary, P60 to P65)
- Moves in order:
  - Restatement of the problem and the cost of manual coordination ([P60]), then of the contribution ([P61]).
  - Hedged note that more evaluation "may yield" insight ([P62]).
  - Future work on algorithms: fastest, fairest, thresholds, genre, server load ([P63]).
  - Design limits: fault tolerance, scale, manual IP sharing ([P64]).
  - Future work combining with a cited single-player tool ([P65]).
- Sentence shapes: about 12 sentences, present for claims, "could" and "may" for future work. Openings: "This paper presents a game server" [P61]; "Preliminary evaluation illustrates the challenges" [P62]; "The current selection algorithm decides" [P63]; "The proposed architecture uses a" [P64].
- Templates:
  - "{Topic} may yield additional insights into {outcome}." (about 9 words)
  - "In general, {design} are not {property} in that {failure} will {outcome} if {event}." (about 17 words)
- Quotes:
  - "Further evaluation of server ping times for multiple players may yield additional insights into overall server performance." [P62]
  - "In general, centralized solutions are not fault tolerant in that server selection will fail if the host node fails" [P64]

## B. Results reporting
- Bringing in a figure or table, step by step: (1) a "depicts" sentence naming the figure and what it plots; (2) a broad description with numbers; (3) an interpretation with "indicating" or "illustrates"; (4) a concrete value or contrast.
  - Example 1, Figure 3: "Figure 3 depicts a scatter plot of the game server pings (in milliseconds) for each player" [P54], then "Broadly, the ping values vary considerably for all players" [P54].
  - Example 2, Table 3: "Table 3 depicts a comparison of the performance for these three approaches." [P58]. Figure 5 is introduced the same way with no values read from it ([P57]).
- Formats for statistics and numbers (each quoted once):
  - Spaced ms in ranges: "under 100 ms and high-end ping values over 600 ms" [P54].
  - Percent sign, no space: "with over 50% being under 100 ms" [P55].
  - Spelled-out unit: "takes over 3 minutes" [P21].
  - Word-form multiplier: "takes about ten times longer than the automatic method" [P59].
  - Hyphenated digit: "searching through the top-10 servers" [P21].
  - Ordinal percentile: "in the lower 50th percentile in server pings" [P56].
  - 24-hour clock with zone: "Around 14:00 Eastern Standard Time" [P50].
  - Bracket citation list: "[1, 2, 6, 7]" [P5].
  - Parenthetical step: "(step 5)" [P32]. Complexity: "The overhead for this is O(C × S)" [P48].
  - Bare values with no unit: "Assume the maximum threshold is 150" [P45].
  - No significance tests, no M and SD, no effect sizes. One mean only: "The average ping time of 58 ms is certainly playable on average" [P44].
- Tense, person and hedging: findings in present ("is not at all obvious" [P54]); procedure in past. No "we"; the agents are the host, the figure or the algorithm. Hedging is by framing, not modal verbs: "somewhat surprising" [P55], "potential benefits" [P58]. Before a number comes a quantifier or comparison ("Most of the server ping times"); after it comes an interpretation ("This is somewhat surprising given the geographic proximity of players A and D." [P55]).
- Number load: values live in the prose and in Tables 1 to 3. Figures 3 to 5 show data visually; prose gives only ranges. A typical results sentence carries 1 to 2 numbers; results paragraphs carry 3 to 5.
- Most number-dense prose sentence: "Broadly, the ping values vary considerably for all players, with low-end ping values under 100 ms and high-end ping values over 600 ms." [P54]

## C. Characteristic words
Non-topic words and phrases, most characteristic first. Frequencies are rough.
1. "Moreover," (about 4 openers): "Moreover, game players care about application to application latencies" [P5]
2. "Currently," (about 3): "Currently, our system uses the straightforward selection" [P47]
3. "Typically,": "Typically, one player agrees to be a host" [P28]
4. "most likely" (hedge): "most likely does not have the lowest ping time" [P17]
5. "probably" (hedge): "which is probably not optimal" [P21]
6. "may well" (hedge): "it may well provides a low ping time" [P18]
7. "somewhat" (hedge, intensifier): "somewhat surprising given the geographic proximity" [P55]
8. "considerably" (intensifier): "vary considerably for all players" [P54]
9. "quite" (intensifier): "are quite low, with over 50% being under 100 ms" [P55]
10. "extremely" (intensifier): "is extremely time-consuming" [P21]
11. "Assume" / "Assuming" (hypothetical setup): "Assuming it takes 10 seconds to evaluate" [P21]
12. "since" (causal): "since the performance of the server could degrade" [P63]
13. "In general," (general claim): "In general, centralized solutions are not fault tolerant" [P64]
14. "illustrates" (reporting verb): "This illustrates the potential unfairness" [P56]
15. "depicts" (figure reporting verb): "Figure 5 depicts the geographic location" [P57]
16. "indicating" (interpretive participle): "indicating ping values to the same game server depends strongly upon the player location" [P54]
17. "straightforward" (plain adjective): "the straightforward selection of the server" [P47]
18. "Broadly," (summary opener): "Broadly, the ping values vary considerably" [P54]
19. "Instead of" / "Instead," (contrast): "Instead of QStat, their approach uses geographic mapping" [P65]
20. "fault tolerant" / "in that" (design reasoning): "fault tolerant in that server selection will fail" [P64]
Also frequent: "sub-optimal", "tedious", "time-consuming", "error-prone", "Therefore," [P17], "Finally," [P39].

## D. Against the reference profiles
- Mean sentence length | matches both | about 20 to 22 words by eye, rough
- Short sentences (share) | matches neither | about 10 percent, between the profiles; "And the choice of game server matters." [P4]
- Paragraph | matches both | about 2 to 5 sentences and 50 to 90 words, rough
- One-sentence paragraphs | matches neither | about 1 in 7, below both; "Player A begins with the servers" [P17] opens a short paragraph
- "we" per 1k words | matches neither | zero uses in the body
- "our" per 1k words | matches neither | about 5 uses ("In our approach" [P9]; "our software client" [P49]), below both
- Past-tense verb share | matches neither | past tense in setup and cited events ("each volunteer connected" [P50]); rough share sits between the profiles
- Present-tense verb share | matches advisor | present dominates background, method and summary
- Related work tense | matches advisor | "The server browser contacts a well-known master server" [P11]; "QStat obtains the latency information" [P24]
- Own earlier work | absent | no self-citation; the system is described as "available for download" [P27]
- Hedges per 1k | matches neither | about 12 hedges (most likely, probably, may well, likely, may, could), roughly 3 to 4 per 1k, below both
- Subordinator-initial sentences | matches neither | about 8 percent by eye (When, Assuming, Because, Upon, If), above both
- Transition-initial sentences | matches neither | about 8 percent by eye (Moreover, Instead, Therefore, Finally, Currently), above both
- "since" per 1k | matches advisor | about 1 per 1k, e.g. "since most first-person shooters support server browsing" [P23]
- "while" per 1k | matches neither | 1 or 2 uses ("while somewhat flexible for one player" [P8]), below both
- Citation rate per 1k | matches neither | about 6 bracket citations, roughly 2 per 1k, below both
- Oxford comma share | matches neither | mixed: "Quake, Doom, and Battlefield" [P3] has it; "friends, family and clan members" [P1] lacks it
- Spaced units ("25 ms") per 1k | matches advisor | about 5 uses ("under 100 ms" [P54]), rough and low
- "ms" per 1k / "milliseconds" per 1k | matches advisor | "ms" about 1 to 2 per 1k; "milliseconds" only in figure text ("in milliseconds" [P54])
- Decimals per 1k | matches neither | zero decimals in the prose
- Headline N | matches neither | "four players" [P49] and "eight clients" [P43] are spelled out, but "10 seconds" [P21] uses digits
- Person noun | matches student | "players" dominates; "users" only for server operators ("individual users can run their own game servers" [P3])
- Descriptives | matches neither | no M and SD; one mean, "average ping time of 58 ms" [P44]
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | title-case noun phrases, no final period: "Figure 1: Manual Game Server Selection Flowchart for Two Players"
- Definition before use | matches student | "Figure 4 depicts a cumulative distribution function (CDF)" sits in the figure paragraph; "call it Automatic Best" [P58] defines inline
- Conclusion future work | matches neither | "are left as future work" [P47]; "could be interesting future work" [P65]; no "Our future work is to"
- Roadmap | matches both | one semicolon-joined sentence [P10]
- Method sentence about the design | matches neither | "This section presents an architecture that supports game server selection for multiple players" [P27]
- Nominalizations per 1k words | matches student | roughly 40 per 1k by eye, rough
- Numbers per 100 words | matches student | about 3 to 4, counting section, step, citation and data numbers, rough

## E. If a writer with the student's habits imitated this paper
1. Writing "we designed and executed a user study" or "we" throughout. This paper uses no "we". It writes "This paper presents" [P9] and "This section presents an architecture" [P27], with the host and clients as agents.
2. Past tense for background. Tools and cited work are described in present tense ("QStat obtains the latency information" [P24]).
3. Adding descriptives and effect sizes. The paper reports no M, SD, tests or effect sizes; it gives one average ("58 ms" [P44]) and ranges, and describes figures with "depicts" and "illustrates".
4. Using "since" as a time word or not at all. Here it is causal, about 1 per 1k: "since the performance of the server could degrade" [P63].
5. Descriptive captions with final periods. Captions are title-case noun phrases with no final period, e.g. "Figure 2: Architecture and Interaction for Game Server Selection for Multiple Players".
6. Uniform Oxford commas. The paper is mixed: "Quake, Doom, and Battlefield" [P3] against "friends, family and clan members" [P1].
7. Writing future work as "Future work could ..." or hedging by modal stacking. The paper writes "are left as future work" [P47] and "could be interesting future work" [P65], and uses "may yield" for future evaluation [P62].
8. Dropping hypothetical worked examples. The argument rests on invented, explicitly stated cases: "Assume the maximum threshold is 150" [P45]; "Assume a particular server can be found by sorting a list" [P58].

## F. Register and word choice
- Academic vocabulary (plainer word in brackets):
  1. "will be exacerbated in the future" [P21] (worsened)
  2. "as online, multi-player games proliferate" [P21] (spread)
  3. "for culling the data by identifying" [P41] (removing)
  4. "insures that the server selected comes from a valid set" [P41] (ensures)
  5. "The last phase prunes the server list" [P41] (trims)
  6. "the players must manually collate information" [P8] (gather)
  7. "geographically dispersed players" [P9] (spread-out)
  8. "this is negligible compared to the delay" [P48] (small)
  9. "the straightforward selection of the server" [P47] (simple)
  10. "prone to sub-optimal solutions" [P8] (poor)
  11. "depends strongly upon the player location" [P54] (depends on)
  12. "in a relatively short amount of time" [P59] (short time)
  13. "arguably the fastest manual method" [P59] (probably)
  14. "a tedious and error-prone process" [P60] (slow and error-prone)
  15. "Therefore, Player B is required to scan" [P17] (so)
- Nominal style (verbatim nominalizations):
  1. "This manual server coordination process" [P1]
  2. "the manual correlation" [P21]
  3. "the latency information" [P24]
  4. "server configuration parameters" [P7]
  5. "the selection procedure" [P64]
  6. "the game server selection algorithm" [P42]
  7. "the ping information gathered by each client" [P48]
  8. "the performance of the server" [P63]
- Plain spots:
  1. "And the choice of game server matters." [P4]
  2. "Player A suggests a possible game server to Player B." [P17]
  3. "Not only is this tedious, but it is prone to sub-optimal solutions." [P8]
- Verbs:
  - Authors and study: presents, proposes, describes, uses, assumes, depicts. Typical: "This paper proposes an architecture" [P9]; "Currently, our system uses" [P47]; "Assume the maximum threshold is 150" [P45]; "Figure 3 depicts a scatter plot" [P54].
  - Data: depicts, illustrates, shows, indicates, highlights. Typical: "This illustrates the potential unfairness" [P56]; "indicating ping values to the same game server depends strongly upon the player location" [P54]; "Preliminary evaluation illustrates the challenges in manually coordinating game servers" [P62]; "shows the promise of our approach" [P9].
- One-sentence fingerprint (verbatim, 25 words or fewer):
  1. "And the choice of game server matters." [P4]
  2. "Broadly, the ping values vary considerably for all players, with low-end ping values under 100 ms and high-end ping values over 600 ms." [P54]
  3. "The server with the lowest ping time to San Francisco most likely does not have the lowest ping time to Tokyo." [P17]
  4. "This method is both time-consuming and often yields sub-optimal results." [P21]
  5. "The automatic approach described in this paper provides the lowest average ping time in a relatively short amount of time." [P59]
