# Voice: An Adaptable Benchmark for MPFS Performance Testing (C-TR-2002_02-14-an-adaptable-benchmark-for-mpfs-performa)
claypool_lab | 2002 | Technical Report WPI-CS-TR-02-14
## A. Section by section
### Abstract (one paragraph, about 7 sentences) [P1]
- Moves in order:
  - Context: "Multiplex File System (MPFS) is a new network file access protocol" names the system and its type.
  - Gap: "Current I/O benchmarks are not suitable to measure the performance of MPFS" says old tools fail.
  - Contribution: "We develop a new benchmark that can measure the performance of MPFS for a variety of applications."
  - Approach: application groups mimic real applications; the mix generates load.
  - Verdict: "We find that our benchmark does meet the criteria we apply to the ideal MPFS benchmark."
- Sentence shapes: about 4 of 7 open with "We", "Our benchmark" or the system name. Present tense, active voice. Sentences run 20 to 30 words. No numbers.
- Templates:
  - "{Artifact} is a new {category} that {verb}s {object} {qualifier}."
  - "Current {tool class} are not suitable to measure the performance of {target}."
  - "We find that our {artifact} does meet the criteria we apply to the ideal {target}."
- Quotes: [P1] "Current I/O benchmarks are not suitable to measure the performance of MPFS"; [P1] "We find that our benchmark does meet the criteria we apply to the ideal MPFS benchmark."
### Introduction (P2 to P17)
- Moves in order:
  - Background and drawback: NFS and CIFS are "widely used methods to share files among multiple computers" [P3]; remote access is slower [P4].
  - Technology history: Fibre Channel and SAN, dated and cited with a bare key ("in the early 1990s", "[KR00]") [P5 to P8].
  - Prior limits and product: "failed to solve many of the shortcomings" [P9]; "EMC's Multiplex File System (MPFS) is a unique SAN FS" [P11].
  - Design goal and problem, enumerated with ordinals ("First of all ... Second ... Third ... Fourth") [P13].
  - Proposal and features, one long metric-listing sentence [P15 to P16].
  - Roadmap: four separate sentences, one per section, each "Section N verbs ..." [P17].
- Sentence shapes: background openers are noun subjects ("Increasingly, enterprises require"). History is past tense ("was developed in the early 1990s"); general claims are present. Sentences often run 25 to 40 words. Parentheses carry acronym expansions.
- Templates:
  - "The major design goal of {system} is to achieve superior performance to {baseline} in terms of {metric}."
  - "First of all, most current {tool class} only measure {thing}."
  - "In this paper, we propose a new {artifact} for {system} {goal}."
- Quotes: [P4] "Unfortunately, accessing remote files over networks can be significantly slower than accessing local files."; [P13] "The major design goal of MPFS is to achieve superior performance to NFS in terms of scalability and I/O throughput."; [P15] "In this paper, we propose a new benchmark for MPFS performance evaluation."
### Related work (P18 to P29)
- Moves in order:
  - Scope: "In this section, we discuss the current file system and I/O benchmarks" [P18].
  - Tools in turn (SPEC SFS, NetBench, IOStone, Bonnie): a description, then a shortfall. "it cannot be used to compare NFS against other protocols" [P21]; "IOStone claims to be an I/O benchmark, but actually measures the memory subsystem" [P26].
  - Summary of the gap: "In summary, current I/O and file system benchmark suites fall short of the criteria we seek" [P29].
- Sentence shapes: each tool paragraph opens with the tool as subject ("NetBench is a portable I/O benchmark program"). Descriptions are present tense ("accepts", "reports", "measures"). Past tense appears only for tool authors' acts in the method. Each critique closes on a fixed frame, "The ideal MPFS benchmark should ..." (4 times).
- Templates:
  - "{Tool} is a {adjective} {I/O} benchmark that {verb}s {object}."
  - "{Tool} claims to be {category}, but actually measures {thing}."
  - "However, since {tool} measures {X} by {method}, it cannot be used to {goal}."
- Quotes: [P23] "NetBench accepts as clients PCs running Windows platforms."; [P25] "IOStone reports a single throughput result."; [P24] "NetBench is an application level I/O benchmark that measures file server performance only from Windows clients"
### Methodology / approach (P30 to P82, subsections 3.1 to 3.2.7)
- Moves in order:
  - Design logic: "Based on the performance metrics we define, we construct application groups that measure the critical performance characteristics of MPFS." [P31]
  - Source of the mix: "We derive the application mix percentage from the low-level NFS and CIFS operation mixes" [P32], plus a trace study [RLA00].
  - Group construction and counts: "We create a total of 12 application groups where each group consists of a sequence of file I/Os or metadata operations." [P35]; seven I/O and five metadata groups [P38, P40].
  - Mix tuning, NFS side: a linear model, no closed form, a search algorithm, and a hedged concession: "Thus, in the vast majority of the cases the algorithm can only give an approximation to the" [P45 to P56].
  - Mix tuning, CIFS side: a NetBench profile, reason first: "We profile NetBench since, unlike SPEC SFS 2.0, NetBench did not publish its CIFS operation mix percentage." [P60]
  - File sets and access patterns: sequential vs random, locality, bursts, a 20/80 overwrite/append split [P61 to P70].
  - Workload control and sharing: think time, Poisson arrivals, thread pool, four sharing groups, cache hit-rate target [P71 to P82].
- Sentence shapes: "Our benchmark" is subject of about 15 method sentences ("Our benchmark distributes the think time between requests exponentially" [P33]). "We" opens decision sentences. Design choices are present; one data act is past ("We captured the CIFS operation mix percentage by running NetBench"). Equations are introduced with a colon: "we then have the following linear equation:" [P45].
- Templates:
  - "Our {artifact} {verbs} {object} {manner} to {goal}." ("Our benchmark distributes the load equally among the load-generators" [P72])
  - "We derive the {mix} from the {low-level measurement} since {system} uses {protocol} for {role}."
  - "We define two types of {X}: {A} and {B}." ("We define two types of file access order: sequential and random." [P63])
- Quotes: [P63] "We classify a file access as sequential if it reads or writes a file in order from beginning to end, and random otherwise."; [P33] "our benchmark has five application groups that interact with different types of sharing"; [P82] "To eliminate the caching effects due to the file set creations in each client"
### Results: MPFS performance data analysis (P83 to P93; figure captions)
- Moves in order:
  - Usage claim and testbed: "Our MPFS benchmark has successfully been used internally by EMC" [P83]; "For each load level, we run 8 tests to get the average response time." [P85]
  - Throughput and response for Solaris (range, then optimum), then Windows NT clients [P86 to P88].
  - Scalability: maximum aggregate throughput against client count, with a knee at 7 [P89].
  - NFS comparison: scope line [P90], claim [P91 to P92], scalability crossover [P93].
- Sentence shapes: present tense for every result ("increases", "shows", "provides"). Subjects are the measured quantity or the system. Frame openers: "As shown in the graph," [P89]; "It can be seen that MPFS provides better performance than" [P91]. Some passives ("is slowly increased from"). Qualification follows the claim ("except for at very low load levels" [P92]).
- Templates:
  - "As shown in the graph, {metric} {increases} {pattern} as {driver} increases."
  - "Beyond {X}, {metric} increases rapidly, which indicates that {X} is the optimal operating point."
  - "{System} shows better scalability than does {baseline} after the number of {units} increases to {n}."
- Quotes: [P89] "As shown in the graph, the measured maximum aggregate throughput increases linearly"; [P87] "which indicates that 3700 Ops/Sec is the optimal operating point"
### Discussion
absent. Interpretation sits inside the results paragraphs (the "indicates that" clause, the NFS comparison in P91 to P93).
### Limitations
absent as a labelled section. Two limitations sit in the conclusion: no check against real workloads [P96] and the load-generator-to-client mapping [P97].
### Conclusion and future work (P94 to P97)
- Moves in order: restated motivation [P94]; contribution list as one long sentence of "including"-joined noun phrases [P95]; limitation on validation and future work [P96]; limitation on the scalability metric [P97].
- Sentence shapes: restatement opens with the system name. Limitations open with "Currently," or "This method has". Modal "might" for future work. No claim of completed validation.
- Templates:
  - "Currently, we have no way verifying that {X} actually represents {Y}."
  - "This method has a clear drawback in that {limit}."
- Quotes: [P94] "Therefore, in order to measure MPFS performance, an effective benchmark should target both the server and the client."; [P96] "Future work might include building up a large set of MPFS trace archives"; [P97] "This method has a clear drawback in that this is not a one-to-one mapping"
## B. Results reporting
- How a figure is brought in and read, step by step:
  1. Caption names the quantity as a title-case phrase, no final period: "Figure 4.3 Measured Maximum Aggregate Throughput versus Number of Solaris Clients" (caption list).
  2. A one-line sentence says what is compared: "Figure 4.5 compares the scalability of MPFS and NFS." (caption list); the text then cites it as "As depicted in figure 4.5, MPFS".
  3. The reading is verbal first: "As shown in the graph, the measured maximum aggregate throughput increases linearly" [P89].
  4. A threshold and a verdict close the reading: "beyond 7 clients ... increases only slightly" [P89]; "which indicates that 3700 Ops/Sec is the optimal operating point" [P87].
- Every distinct number format (each quoted once):
  - Unit-spelled range: "increased from 3.2 milliseconds to 5.7 milliseconds" [P86]
  - Spaced load unit: "increased from 100 Ops/Sec to 3700 Ops/Sec" [P86]
  - Bare integer range: "from 1 to 7" [P89]
  - Unspaced percentage: "kept below 10%" [P82]
  - Run count as a clause: "we run 8 tests to get the average response time" [P85]
  - Equation reference: "in equation (3.5)" [P54]
  - Bracketed citation key: "According to [RLA00]" [P61]
  - Version in a name: "SPEC SFS 2.0" [P20]
- Tense, person and hedging: present throughout results. "We" appears only in procedure ("we run 8 tests"). Before a number, a sentence names the metric and unit. After a number, a verdict or an optimum follows. Hedges are few and come after the claim ("only slightly").
- Number load: values live in prose (P85 to P93) and in figure curves (captions); no tables in the extracted text. A typical results sentence carries 2 to 4 numbers. Most number-dense prose sentence [P86]: "slowly increased from 3.2 milliseconds to 5.7 milliseconds as the generated load is increased from 100 Ops/Sec to 3700 Ops/Sec" (4 numbers, 20 words).
## C. Characteristic words
1. However, (contrast opener) - "However, the computer cannot scan the bounded region R continuously" [P55]
2. Thus, (concluding hedge) - "Thus, in the vast majority of the cases the algorithm can only give an approximation" [P56]
3. Unfortunately, (admission opener) - "Unfortunately, accessing remote files over networks can be significantly slower" [P4]
4. Therefore, (causal restatement) - "Therefore, in order to measure MPFS performance, an effective benchmark should target both" [P94]
5. In summary, (section close) - "In summary, current I/O and file system benchmark suites fall short" [P29]
6. Instead (method switch) - "Instead we develop an algorithm to tune the application level mix percentage" [P48]
7. Since (causal, not temporal) - "Since MPFS data access can happen at channel speeds" [P37]
8. tend to (generalized tendency) - "small files tend to be accessed sequentially" [P64]
9. refers to the fact that (definitional frame) - "File access locality refers to the fact that the same files tend to get the same type of access repeatedly." [P65]
10. According to [cite], (attribution) - "According to [RLA00], most accessed files are small" [P61]
11. Typically, (generic hedge) - "Typically, the cache hit rates in both client and server sides are kept below 10%." [P82]
12. vast majority (hedged generalization) - "in the vast majority of the cases" [P56]
13. Rather than (contrast in design) - "Rather than replace traditional file access protocols, MPFS interoperates with" [P11]
14. actually (contrast intensifier) - "but actually measures the memory subsystem" [P26]
15. clear drawback (evaluative noun phrase) - "This method has a clear drawback in that" [P97]
16. very hard (difficulty intensifier) - "It is very hard to characterize this linear equation" [P48]
17. significant (magnitude word) - "MPFS should have significant improvement in I/O throughput and latency" [P37]
18. only (restrictive scope) - "most current file system benchmarks only measure server performance" [P13]
19. Beyond (threshold opener) - "Beyond 3700 Ops/Sec the average response time increases rapidly" [P86 to P87]
20. slowly (manner adverb for trend) - "The average response time per operation is slowly increased" [P86]
## D. Against the reference profiles
- Mean sentence length | matches advisor | rough: most sentences 20 to 30 words
- Short sentences (share) | matches student | rough: about 10 to 12 percent under 10 words ("IOStone reports a single throughput result." [P25])
- "we" per 1k words | matches neither | rough: about 35 "we" in about 3,500 words, above both
- "our" per 1k words | matches neither | rough: "our benchmark" recurs more than 50 times, far above both
- Past-tense verb share | matches advisor | rough: procedure and results are present; past only for history and a few data acts ("We captured", [P60])
- Present-tense verb share | matches advisor | rough: present dominates method and results
- Related work tense | matches advisor | "NetBench accepts as clients PCs running Windows platforms." [P23]
- Hedges per 1k | matches neither | rough: about 8 to 10 hedges in about 3,500 words, below both
- Transition-initial sentences | matches neither | rough: about 15 of about 190 ("However,", "Thus,", "Therefore,", "Unfortunately,", "In summary,"), above both
- "since" / "while" per 1k | matches neither | rough: about 10 "since" (causal, above both) and about 4 "while" (below both)
- Citation rate per 1k | matches neither | rough: about 30 bracketed citations in about 3,500 words, above the advisor profile
- Oxford comma share | matches advisor | rough: about 2 in 3 lists take the comma ("synchronization, access control, and metadata management" [P11]); P16 does not ("throughput, response time, scalability, file sharing, metadata operations and data transfer")
- Spaced units, "ms" / "milliseconds", decimals | matches advisor | rough: a few spaced units ("100 Ops/Sec"); no "ms"; "milliseconds" spelled out in [P86]; decimals sparse (3.2, 5.7, 3.5, 6.5)
- Person noun | matches advisor | "allowing users to specify the application group mix" [P95]; "gives a user the ability" [P20]
- Effect sizes | matches advisor | none reported
- Caption style | matches advisor | "Figure 4.3 Measured Maximum Aggregate Throughput versus Number of Solaris Clients" (title-case noun phrase, no final period)
- Conclusion future work | matches student | "Future work might include building up a large set of MPFS trace archives" [P96]
- Roadmap | matches neither | four separate sentences, not one semicolon-joined sentence [P17]
- Method sentence about the design | matches neither | "In this paper, we propose a new benchmark for MPFS performance evaluation." [P15]
## E. If a writer with the student's habits imitated this paper
1. Subject of method sentences. The student habit puts "we" before every action. This paper puts the artifact first: "Our benchmark distributes the think time between requests exponentially" [P33].
2. Tense for prior tools. The student habit writes "NetBench found" in past. This paper keeps the tool in present: "NetBench accepts as clients PCs running Windows platforms." [P23]
3. Time unit form. The student habit writes "25 ms". This paper spells the unit out: "3.2 milliseconds" [P86].
4. Statistics. The student habit reports M (SD) and dz with Bonferroni. This paper gives endpoints and a run average: "For each load level, we run 8 tests to get the average response time." [P85]
5. Person noun. The student habit writes "players". This paper writes "users" and "clients": "gives a user the ability" [P20].
6. Roadmap. The student habit writes one semicolon-joined sentence. This paper writes one sentence per section: "Section 2 discusses" [P17].
7. Oxford comma. The student habit uses it in about 86 percent of lists. This paper drops it in some: "throughput, response time, scalability, file sharing, metadata operations and data transfer" [P16].
8. Caption. The student habit writes a fragment with a final period. This paper writes a title-case noun phrase with no final period ("Figure 4.3 Measured Maximum Aggregate Throughput versus Number of Solaris Clients").
## F. Register and word choice
- Academic vocabulary (formal word where a plainer one exists):
  1. interoperates with (plain: works with) - "MPFS interoperates with, and uses, standard protocols" [P11]
  2. approximation (plain: estimate) - "can only give an approximation to the" [P56]
  3. characterize (plain: describe) - "to characterize this linear equation" [P48]
  4. approximates (plain: matches) - "approximates the desired NFS operation mix percentage" [P49]
  5. exhausted (plain: used up) - "Once the lattice is exhausted" [P55]
  6. declared (plain: reported) - "are declared as the final answer" [P55]
  7. scan (plain: search) - "cannot scan the bounded region R continuously" [P55]
  8. emulate (plain: mimic, which the paper also uses) - "To emulate the overwrite locality" [P65]
  9. dynamically adjust (plain: change) - "can dynamically adjust the mix of file operations" [P16]
  10. pre-fetching (plain: reading ahead) - "may require pre-fetching from the old data" [P68]
  11. heterogeneous (plain: mixed) - "heterogeneous hosts directly attached to the storage system" [P11]
  12. thereby (plain: so) - "but may thereby reduce performance" [P78]
  13. stochastic (plain: random) - "to generate a stochastic workload" [P96]
  14. is a subject to further (plain: depends on) - "is a subject to further" [P97]
  15. highly scalable in terms of (plain: scales well with) - "Our benchmark is highly scalable in terms of file set selection" [P16]
- Nominal style (verbatim):
  1. "superior performance to NFS in terms of scalability and I/O throughput" [P13]
  2. "synchronization, access control, and metadata management" [P11]
  3. "The characterization of the traces" [P96]
  4. "File access locality refers to the fact" [P65]
  5. "non-uniform, file access distribution algorithm" [P69]
  6. "the performance measurement for data sharing" [P79]
  7. "a benchmark for MPFS performance evaluation" [P15]
  8. "a solution to the linear equation" [P50]
- Plain spots:
  1. "Unfortunately, most current file system only measure server performance" [P94]
  2. "Currently, we have no way verifying that the synthetic workload" [P96]
  3. "IOStone claims to be an I/O benchmark, but actually measures the memory subsystem" [P26]
- Verbs:
  (a) What the study or authors do, top 10: develop, propose, construct, derive, profile, measure, tune, define, classify, choose.
  (b) What the data show, top 10: indicates, increases, shows, reports, provides, claims, measures, lowers (rates), tend (to).
  Four typical quotes:
  - derive: "We derive the application mix percentage from the low-level NFS and CIFS operation mixes" [P32]
  - profile: "We profile NetBench since, unlike SPEC SFS 2.0, NetBench did not publish its CIFS operation mix percentage." [P60]
  - indicates: "which indicates that 3700 Ops/Sec is the optimal operating point" [P87]
  - provides: "It can be seen that MPFS provides better performance than" [P91]
- One-sentence fingerprint (5 sentences a reader would recognize this author by):
  1. "Current I/O benchmarks are not suitable to measure the performance of MPFS" [P1]
  2. "Our benchmark is highly scalable in terms of file set selection" [P16]
  3. "IOStone claims to be an I/O benchmark, but actually measures the memory subsystem" [P26]
  4. "Thus, in the vast majority of the cases the algorithm can only give an approximation to the" [P56]
  5. "Currently, we have no way verifying that the synthetic workload generated by our MPFS benchmark actually represents current or future MPFS application workloads." [P96]
