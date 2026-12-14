# Voice: Assignment of Games to Servers in the OnLive Cloud Game System (C-Conf-2014_onlive-servers)
claypool_lab | 2014 | Proceedings of the 13th ACM Network and System Support for Games (NetGames), Conference

Counts are rough (hand count over about 64 prose sentences and about 1,100 words; the text extract has 24 numbered paragraphs plus one fragment).

## A. Section by section

### Abstract
- Moves in order (one paragraph, 4 sentences):
  - context: the service and why distribution matters ("OnLive is a thin-client, cloud-based, video game streaming service." [P1])
  - stakes: distribution must balance performance and hardware use ([P1], sentence 2)
  - method: simulator built, current strategy modeled ([P1], sentence 3)
  - result: hill-climbing strategy with better demand handling and lower disk use ([P1], sentence 4)
- Sentence shapes: 4 sentences, each 25-35 words. Openers: "OnLive is a...", "As part of their service...", "In order to evaluate...", "Using a hill-climbing algorithm...". Subject is the company or "we". Present tense for the system, past for what the authors did ("we built", "we modeled", "we constructed").
- Templates:
  - "{System} is a {adjective}, {adjective}, {noun} {service}."
  - "In order to {goal}, we built a {artifact} for {system}."
  - "Using {method}, we constructed {artifacts} with improved abilities to {goal}."
- Quotes:
  - "In order to evaluate and improve the effectiveness of their game distribution strategies, we built a simulator" [P1]
  - "we constructed game distribution strategies with improved abilities to meet customer demand" [P1]

### Introduction
- Moves in order (5 paragraphs, mostly 3-5 sentences):
  - system context: OnLive as a cloud service with several farms and one stream per server ([P2])
  - terminology: how a client reaches a server; define "miss" and "failure" ([P3])
  - current method: manual weights, worst-fit bin packing, hardware constraints ([P4])
  - goal, as one sentence ([P5])
  - approach: simulator from logs, hill-climbing as the improvement ([P6])
- Sentence shapes: openers are mostly the subject noun ("OnLive [4] is...", "Clients contact...", "The current distribution strategy..."), plus one purpose opener ("In order to provide low latency..." [P2], "In order to explore..." [P6]). Present tense for how the system works; past tense for what the authors did ("we examined", "we built"). Sentences are long and clause-heavy, about 25 words on average, with comma-spliced participial tails.
- Templates:
  - "{Service} is a {type} service."
  - "We call {event} a {term}." (defines a term in its own sentence, before use)
  - "The current {method} {verb}s {objects} using a {algorithm}."
  - "The goal of our study was to {goal} to {end}."
- Quotes:
  - "Due to limited hardware resources, each server has a subset of the games in OnLive’s catalog installed," [P2]
  - "We call the inability of the GSP to find an available server with the player’s desired game a miss." [P3]
  - "The goal of our study was to find a strategy for distributing games to the servers" [P5]
  - "we constructed a discrete event simulator" [P6]

### Related work
- Absent. The paper has no related-work section. Prior work appears only as a cited tool or a cited law: Zipf's law [3] [P9], EasyFit [1] [P7], MASON [2] [P12], OnLive [4] [P2].

### Methodology
- Moves in order (about 10 paragraphs, P7-P21, with a heavy "we" presence):
  - data-to-model roadmap, with a colon-introduced list of the three fitted quantities ([P7])
  - popularity fit: Pareto 2 with reported parameters, and a Zipf's law link ([P8]-[P9])
  - session-length fit: sample size, figure reference, fitted Weibull ([P10])
  - simulator build: tool choice, fitted distributions, reverse-engineered logic ([P11]-[P14])
  - validation: hand-checkable cases, same assignments, same misses, engineers' check ([P15]-[P18])
  - optimization: the simulator changes weights and repeats until a stop condition ([P20]-[P21])
- Sentence shapes: procedural and short. Openers are "We determined...", "We applied...", "We ran...", "Using EasyFit [1], ...", "To improve the distribution of games, the simulator uses...". Past for the authors' actions ("we used"), present for the mechanism ("the simulator uses", "This process is repeated"). Passive appears for result-of-process statements ("Once the simulation model was developed and validated", [P20]). Sentences are 15-25 words. Paragraphs are short, and several are one sentence ([P11], [P12], [P14], [P15], [P17], [P18]).
- Templates:
  - "We determined the {quantity} based on the {source}."
  - "Using {tool} [1], the best fit {distribution} to the {data} is a {family} distribution."
  - "We ran {number} {model} where we could {check} by hand."
  - "This process is repeated until an end condition is met (e.g., {example})."
- Quotes:
  - "We ran some small-scale simulation models where we could compute the results by hand" [P16]
  - "Using EasyFit [1], the best fit probability distribution to the popularity data is a Pareto 2 distribution" [P9]
  - "we worked closely with OnLive engineers who verified that our simulation model accurately reflected" [P18]
  - "This process is repeated until an end condition is met (e.g., a low number of misses and/or failures)." [P21]

### Results
- Moves in order (2 paragraphs, P22-P23):
  - comparison setup: what the figure plots and what each configuration means ([P22])
  - reading of the main curves, then a strong claim about the weaker method ([P22])
  - disk-space comparison: what the figure plots, then the savings and what they imply ([P23])
- Sentence shapes: present tense for what the figures and curves do ("The curves ... essentially overlap" [P22]), past for the simulation run ("We ran the simulation" [P23]). Subjects: "The curves", "The Hill-Climbing weights", "the OnLive weights", "the trend lines", "Figure 5". "We" appears only as the actor of the run. No hedge-then-number pattern; numbers are stated flatly.
- Templates:
  - "{Figure} {verb} {subject} in Figure {n}." ("A comparison of the results ... are shown in Figure 4.")
  - "The x-axis is {x} and the y-axis is {y}."
  - "The {series} produce {qualifier} {metric} up to {n} times {baseline}."
  - "The {method} weights produce substantial savings of {resource} over the original {baseline} weights."
- Quotes:
  - "The curves for OnLive and Hill-Climbing essentially overlap." [P22]
  - "Both Hill Climbing and OnLive produce essentially no misses up to 7 times current demand." [P22]
  - "Assigning weights simply by using priority is much less effective at 3x and higher demands." [P22]
  - "The Hill-Climbing weights produce substantial savings of disk space over the original OnLive weights." [P23]

### Discussion
- Absent as a heading. The implication is folded into the last two sentences of [P23]: "The savings from the Hill-Climbing method is an indication that the OnLive weights substantially over-provisions the games on more servers than necessary." Then: "This saving of disk space could be used to install additional games" [P23].
- Sentence shape: a claim with "indication that", then a use case in a "could" sentence (no hedge word other than "could").

### Limitations
- Absent. No limitations paragraph or limitation sentence. Validation (P15-P18) serves as the closest thing to a credibility argument, and it is stated as achieved fact.

### Conclusion and future work
- Moves in order (1 paragraph, 2 sentences, [P24]):
  - summary of what was built: "We developed a trace-driven simulation of the OnLive game streaming system..."
  - outcome claim, with a comparison of optimization techniques and the winner.
- No future-work sentence. Do not expect "Future work could" or "Our future work is to".
- Quote: "Comparison of several optimization techniques shows the best performance is provided by a hill-climbing algorithm" [P24]

## B. Results reporting
- How a figure is brought in and read, step by step:
  1. A sentence names the figure and what it shows ("Figure 3 shows the session lengths." [P10]; "Figure 5 depicts the results." [P23]).
  2. Axes are read in the next sentence ("The x-axis is the demand multiplier and the y-axis is the number of misses." [P22]).
  3. Series or configurations are defined inline with semicolons and colons ("The trend lines depict three different configurations: OnLive, ...; Popularity, ...; and Hill-Climbing, ..." [P22]).
  4. The main reading is a short present-tense sentence about the curves ("The curves ... essentially overlap" [P22]).
  5. A takeaway sentence states the consequence ("Assigning weights simply by using priority is much less effective at 3x and higher demands." [P22]).
- Every distinct format used for statistics and numbers:
  - fitted parameters as Greek symbol pairs: "parameters α = 0.621 and β = 34.8" [P9]
  - fitted parameters as letter pairs with 4 decimals: "k = 0.9637 and λ = 2504.8" [P10]
  - a rounded magnitude with "approximately": "approximately 1.6 million player sessions" [P7]
  - a sample size as digits with a noun: "a randomly selected sample of 1500 user session lengths" [P10]
  - a multiplier as "Nx" or "N times": "at 3x and higher demands" [P22]; "up to 7 times current demand" [P22]
  - a time format spelled out: "time shown in hours:minutes:seconds format" [P10]
  - a date as month and year: "As of January 2014" [P8]
  - No descriptives (M, SD), no tests, no effect sizes, no confidence intervals.
- Tense, person and hedging in results: present for what figures and curves show; past for the simulation run; "we" only as the agent of running. Hedges are mostly the adverb "essentially" (about 3 uses, e.g. "essentially the same number of misses and failures" [P17]) and "approximately" [P7]. Claims are stated firmly ("The savings ... is an indication that ..."). Nothing is said before a number except the source ("based on", "determined by EasyFit"). After a number, the authors state what it means for the system.
- Number load: values live in prose (fit parameters, sample sizes) and in the figures (miss counts, disk GBytes). Results prose has roughly 2 numeric values per 100 words, or about 4-5 per 100 if figure and section numbers are counted. A typical results sentence carries 0 or 1 value.
- Most number-dense prose sentence: "Using EasyFit [1], the best fit probability distribution to the popularity data is a Pareto 2 distribution, with parameters α = 0.621 and β = 34.8." [P9] (2 values, plus the Pareto label). The densest fragment is "a Weibull distribution with parameters k = 0.9637 and λ = 2504.8" [P10].

## C. Characteristic words
Non-topic words and phrases, each with an example:
1. essentially: "The curves ... essentially overlap" [P22]
2. approximately: "approximately 1.6 million player sessions" [P7]
3. indicates: "The Pareto distribution indicates that the data follows" [P9]
4. depicts: "Figure 5 depicts the results." [P23]
5. In order to: "In order to explore distribution methodologies" [P6]
6. Once (clause opener): "Once the simulation model was developed and validated" [P20]
7. Using (participle opener): "Using the data from the logs, we constructed" [P6]
8. Specifically: "Specifically: player game selection (Section II.A)" [P7]
9. In addition: "In addition, we worked closely with OnLive engineers" [P18]
10. also (after "we"): "We also ran the simulation with the current weights" [P17]
11. simply: "Assigning weights simply by using priority" [P22]
12. substantial: "substantial savings of disk space" [P23]
13. is an indication that: "is an indication that the OnLive weights" [P23]
14. quickly: "the number of misses quickly becomes unacceptable" [P22]
15. e.g.,: "(e.g., a low number of misses and/or failures)" [P21]
16. i.e.,: "(i.e., is not currently serving another player)" [P3]
17. in an attempt to: "in an attempt to respect those weights" [P4]
18. a low number of: "a low number of misses and/or failures" [P21]
19. Under current conditions: "Under current conditions, there are few misses and no failures." [P20]
20. as the basis for: "As the basis for our model, we examined actual OnLive server logs" [P6]

## D. Against the reference profiles
Mean sentence length | matches student (weak, rough ~20 words; both reference values are close) | about 20-word mean over about 64 sentences
Short sentences (share) | matches advisor | about 6 of 64 (about 9%) are 10 words or fewer, e.g. "Figure 5 depicts the results." [P23]
Paragraph | matches neither | about 46 words and 2-3 sentences per paragraph, shorter than either profile (70-71 words)
One-sentence paragraphs | matches advisor | about 7 of 24 (about 29%), e.g. [P15] "We applied various validation tests to make sure the simulation accurately modeled the OnLive system." is the whole paragraph
"we" per 1k words | matches neither | about 15 per 1k, concentrated in methods (e.g. "we used", "we ran"); both profiles are near 3
"our" per 1k words | matches student | about 5-6 per 1k, e.g. "our study", "our simulation model" [P18]
Past-tense verb share | matches student (rough) | past carries the authors' actions in methods; results and system facts are present
Present-tense verb share | matches advisor (rough) | system facts, figure reading and mechanism are present
Related work tense | absent (no related-work section)
Own earlier work | absent
Hedges per 1k | matches student (lower than both) | about 6 per 1k: "essentially" x3, "approximately", "some", "e.g.,", "i.e.,"
Subordinator-initial sentences | matches neither | about 6 of 64 (about 9%): "If no server...", "Once...", "As part of...", "As of January 2014"
Transition-initial sentences | matches advisor (weak) | about 2-3 of 64 (about 4%): "In addition, we...", "Specifically:"
"since" per 1k | matches student | none found
"while" per 1k | matches neither | none found, below both profiles
Citation rate per 1k | matches neither | about 6 markers over about 1.1k words ([4], [1], [3], [1], [1], [2]); too close to call between 4.7 and 6.2
Oxford comma share | matches student | the 3 serial lists all take the comma: "minimum, maximum, and average" [P23]; "player game selection (Section II.A), player interarrival times (Section II.B), and game session lengths" [P7]
Spaced units ("25 ms") | absent (no ms or other spaced unit values; GBytes appears as "the number of GBytes used" [P23])
"ms" / "milliseconds" | absent (no time values)
Decimals per 1k | matches student | about 6 per 1k: 0.621, 34.8, 0.9637, 2504.8, 0.00664, 1.6
Headline N | matches neither | digits, not spelled out: "1500 user session lengths" [P10]
Person noun | matches student | "player" about 10 times ("player game selection" [P7]; "the desired game a miss" [P3]); "user" once [P10]; "clients" about 4 times [P2], [P3]
Descriptives | absent (no M or SD)
Effect sizes | matches advisor (absence only; no dz, no Bonferroni, no tests)
Caption style | matches advisor | "Figure 1: Popularity of Games" and "Figure 3: Distribution of Session Lengths" (noun phrases, no final period) [captions]; the two full-sentence captions are the exception
Definition before use | matches advisor | "We call the inability of the GSP to find an available server with the player’s desired game a miss." [P3]; figure legend lines are explained inside the figure paragraph [P22] (student-like)
Conclusion future work | absent
Roadmap | matches neither | colon plus commas: "Specifically: player game selection (Section II.A), ..." [P7]; no semicolons
Method sentence about the design | matches student (loose) | "we built a simulator that modeled the distribution of games to servers" [P6]
Nominalizations per 1k words | matches student (rough) | about 40 per 1k (distribution, simulation, optimization, effectiveness, inability, performance)
Numbers per 100 words | matches neither (rough) | about 2-3 per 100 counting figure and section numerals; below both profiles without them

## E. If a writer with the student's habits imitated this paper
1. Long paragraphs. The student's 70-word paragraphs would blur this paper's short procedural ones. The paper runs about 46 words per paragraph and drops to one sentence when a step is complete: "we worked closely with OnLive engineers who verified..." [P18], "We ran the simulation with weights used by OnLive..." [P16].
2. Spelling out counts. The student might write "Fifteen models" or "thirty-one participants". The paper uses digits for its sample and magnitudes: "1500 user session lengths" [P10], "up to 7 times current demand" [P22], "approximately 1.6 million player sessions" [P7].
3. Past tense for results. The student would write "the curves essentially overlapped". The paper keeps results in the present: "The curves for OnLive and Hill-Climbing essentially overlap." [P22]. Past is kept for the run itself ("We ran the simulation...").
4. Full stats apparatus. The student would add M and SD, dz with Bonferroni, or p-values. The paper reports only fit parameters and no tests: "with parameters α = 0.621 and β = 34.8" [P9].
5. Subordinator openers. The student's "While", "Since" openers would be off-profile. The paper opens with "If", "Once", "As", and "Using": "Once the simulation model was developed and validated" [P20].
6. Unit style. The student would write "25 ms" and "milliseconds". The paper has no time units. Multipliers are written as "3x" and "7 times", not "7×" or "7 x".
7. Captions. The student would write full-sentence captions with a final period. The paper's captions are title-case noun phrases without a final period: "Figure 1: Popularity of Games" (figure list).
8. Future-work and limitation closers. The student might add a "Future work could..." paragraph or a limitations paragraph. The paper has neither. Its forward-looking line is inside the results: "This saving of disk space could be used to install additional games" [P23].

## F. Register and word choice
- Academic vocabulary (formal, non-topic, where a plainer word exists):
  1. essentially (for "almost"): "produce essentially no misses" [P22]
  2. approximately (for "about"): "approximately 1.6 million player sessions" [P7]
  3. depicts (for "shows"): "Figure 5 depicts the results." [P23]
  4. is an indication that (for "suggests"): "is an indication that the OnLive weights" [P23]
  5. in an attempt to (for "to"): "in an attempt to respect those weights" [P4]
  6. constructed (for "built"): "we constructed a discrete event simulator" [P6]
  7. over-provisions (for "over-allocates"): "the OnLive weights substantially over-provisions the games" [P23]
  8. inability (for "failure to"): "the inability of the GSP to find an available server" [P3]
  9. verified (for "confirmed"): "who verified that our simulation model accurately reflected" [P18]
  10. reflected (for "matched"): "accurately reflected the way their system operated" [P18]
  11. inversely proportional to (for "falls as"): "inversely proportional to its rank" [P9]
  12. In order to (for "to"): "In order to explore distribution methodologies" [P6]
  13. minimize (for "reduce"): "to minimize the number of misses and failures" [P5]
  14. Specifically (for "in particular"): "Specifically: player game selection" [P7]
  15. quickly becomes unacceptable (for "rises fast to a bad level"): "the number of misses quickly becomes unacceptable" [P22]
- Nominal style (noun-heavy phrases built on nominalizations, verbatim):
  1. "the effectiveness of their game distribution strategies" [P1]
  2. "the inability of the GSP to find an available server" [P3]
  3. "We applied various validation tests" [P15]
  4. "an indication that the OnLive weights" [P23]
  5. "Comparison of several optimization techniques" [P24]
  6. "Once the simulation model was developed and validated" [P20]
  7. "a simulation and optimization algorithm" [P22]
  8. "the current distribution strategy" [P4]
- Plain spots (deliberately plain or conversational):
  1. "we worked closely with OnLive engineers who verified" [P18]
  2. "We ran some small-scale simulation models where we could compute the results by hand" [P16]
  3. "This saving of disk space could be used to install additional games" [P23]
- Verbs:
  (a) what the study or authors do: built, constructed, ran, used, determined, applied, examined, developed, modeled, reverse-engineered
  (b) what the data show: indicates, shows, depicts, produce, follows, overlap, becomes, provide, reflected, is
  Four most typical, with one quote each:
  - constructed (authors): "we constructed a discrete event simulator" [P6]
  - ran (authors): "We ran some small-scale simulation models" [P16]
  - indicates (data): "The Pareto distribution indicates that the data follows Zipf’s law" [P9]
  - produce / overlap (data): "Both Hill Climbing and OnLive produce essentially no misses" [P22]
- One-sentence fingerprint (5 sentences a reader would most easily link to this author):
  1. "OnLive is a thin-client, cloud-based, video game streaming service." [P1]
  2. "We ran some small-scale simulation models where we could compute the results by hand and obtained the same result from the simulation." [P16]
  3. "The savings from the Hill-Climbing method is an indication that the OnLive weights substantially over-provisions the games on more servers than necessary." [P23]
  4. "Assigning weights simply by using priority is much less effective at 3x and higher demands." [P22]
  5. "Under current conditions, there are few misses and no failures." [P20]
