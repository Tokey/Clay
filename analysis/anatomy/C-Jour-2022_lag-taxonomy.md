# Anatomy: A Survey and Taxonomy of Latency Compensation Techniques for Network Computer Games (C-Jour-2022_lag-taxonomy)
(ACM Computing Surveys 2022, claypool_lab; page header names "S. Liu et al."; about 28 pages, 16 figures, 4 tables, 2 pseudo-code listings. Counts below are rough.)
## 1. Study type and thinking process
- Study type: survey/taxonomy (literature survey of 85 papers + 20 developer blogs/talks; no user study, no statistics).
- Research questions / goals (inferred; no numbered RQs, but a contribution list [P12-P13]): (1) collect the peer-reviewed work on latency compensation; (2) organize it into a hierarchical taxonomy; (3) define and illustrate each technique; (4) summarize evaluation evidence ("Efficacy") per technique; (5) find evidence of use in commercial games. Stated goal: "Our objective is to provide a comprehensive review of peer-reviewed research papers on latency compensation techniques" [P15].
- Motivation chain:
  - Context: games are a huge, growing, increasingly online market ("$150 billion globally in 2019") [P2].
  - Problem: network latency "can never be eliminated entirely" and hurts responsiveness and consistency, hence performance and QoE [P3-P4].
  - Remedy: latency compensation techniques trade one of responsiveness/consistency for the other [P5].
  - Gap: earlier surveys are old (Bernier, >20 yr; Jiang et al., >15 yr) or systems-level only (Briscoe et al.); "We are not aware of any other surveys or taxonomies" [P7].
  - This paper: survey by literature review, bottom-up paper pool, novel taxonomy of 4 groups / 11 technique types [P8].
  - Approach: about 20 seed papers, forward/backward citations, Google Scholar "Latency Compensation and Games", categorize each paper, rework taxonomy until all fit [P17-P19].
  - Findings: extrapolation most published (41 papers, about half); more than half the papers lack user evaluation; commercial games mostly cite time warp/extrapolation/FPS [P9, P151, P160].
  - Implications: speculative execution, feedback, world adjustment under-researched; cloud game streaming needs server-side-only techniques [P161-P167, P173].
- Design decisions with stated justification:
  - Bottom-up paper search | top-down keyword search returns too many hits | "Instead of a top-down search approach, we opted for a bottom-up approach." [P17]
  - Peer-reviewed only, quality not judged | scope control; include if in doubt | "made no determination of the “quality” of the peer-reviewed forum nor the quality of the paper itself" [P20]
  - Exclude tele-operation, local-system latency, network-level latency reduction, server placement | different problem or not in-game | "such techniques are not done in-game and must be done a priori" [P24]
  - Taxonomy is hierarchical, grouped by similarity | accessibility for a user's need | "organize the information so as to make accumulated survey information accessible based on a user’s need" [P6]
  - One illustrative figure per leaf technique | clarity | "meant to provide clarity by an example" [P53]
  - An "Efficacy" paragraph closes every technique | collate evidence of benefit and cost | e.g. "Efficacy. Evaluation of time warp is fairly limited." [P116]
  - Commercial evidence from developer blogs/talks and top-10 eSports forums | games are closed-source "black boxes" | "most commercial games are “black boxes,”" [P153]
  - Latency defined as input-to-render time | consistent usage | "is latency in this article (colloquially called lag by gamers)" [P4]
  - Table 1 columns Year/Technique/Study Type/Game/Genre/Range/Users | to expose where evaluation is thin | bullet definitions [P48]
- User study fields: not applicable (no IVs, DVs, N, hardware, compensation). Table 1 records N of surveyed studies in a "Users" column.
- Analysis actually performed: counting. Papers per technique (Table 2: extrapolation 41, incoming delay 19), study-type shares ("more than half ... do not include evaluations with users", "20% have no evaluation at all"), genre split of commercial references ("14 of 20" FPS). Results order: pool (S2) -> background (S3) -> taxonomy tree and Table 1 (S4) -> per-technique definition, example figure, cited works, Efficacy (S4.1-4.4) -> counts summary (S4.5) -> commercial evidence (S5) -> discussion (S6) -> summary (S7).
- Claim scoping/hedging: heavy "about", "may", "often", "in general", "to the best of our knowledge"; states exclusions explicitly; says list is not exhaustive of commercial use ("far from it"); notes confounds ("studies using commercial games include a game engine’s built-in latency compensation techniques, often confounding the results" [P45]); no causal claims about techniques, only "may improve".
## 2. Section-by-section move map
### Abstract - purpose: one-paragraph context, definition, survey action, taxonomy size, examples
[P1] six-sentence abstract: popularity context -> latency problem -> definition of technique class -> "We search, find, and survey more than 80 papers" -> taxonomy counts (11 types, four groups) -> examples and commercial use | template: {Topic}, one of the most popular {X}, are increasingly {Y}; {Problem} can {harm} ...; We {survey} {N} papers ... into a novel taxonomy.
### 1 Introduction - purpose: market context, problem, gap, method, contributions, roadmap
[P2] market statistics: dollar and growth figures with citations | template: The {X} market was worth more than {$N} globally in {year} and is expected to grow about {N}% per year [ref].
[P3] challenge statement: network limits (bitrate, loss, latency); latency persists | template: Although many factors can affect {Y}, {systems}—where ...—must overcome {challenges}.
[P4] definition of system and latency; two impacts (responsiveness, consistency) joined by "Thus" | template: Thus, a primary impact of latency is {X}. Thus, another impact ... is {Y}.
[P5] define technique class; tradeoff; dependence on factors | template: {Techniques} are {software algorithms} that run on {X} that try to mitigate {Y}.
[P6] why survey and taxonomy help developers and researchers, numbered (1)(2) | template: Understanding {what} ... can be helpful for (1) {A}, and for (2) {B}.
[P7] prior surveys, each dated and found lacking | template: A survey of ... by {Author} [n] ... is more than {N} years old, so it may not represent ...
[P8] this work: method summary and the 11 technique types list | template: This work provides a survey in the form of a literature review of {X}.
[P9-P10] finding preview: evaluation gaps, with "As shown by others" support | template: Our survey further identifies ..., showing that {finding}.
[P11] commercial evidence: closed source problem, 20 blogs located | template: Unfortunately, as is typical of much commercial software, {X}. However, we have located {N} ...
[P12-P13] contribution bullets (6, noun-phrase fragments, no verbs) | template: • A {collection/definition/visual depiction} of {N} {X}, providing {info}.
[P14] roadmap, four-plus sentences in a row | template: Section {N} describes {X}. Section {N+1} provides {Y}.
### 2 Methodology to Obtain Paper Pool - purpose: reproducible search procedure and scope
[P15] objective plus section preview | template: Our objective is to provide ...; This section describes ...
[P16] why an exhaustive search is infeasible, Google Scholar hit counts (144,000 / 24,800 / 11,600)
[P17] bottom-up approach, 20 seeds, selection criterion with include/exclude example
[P18] pool of about 50, Google Scholar top 200, repeat with "Delay Compensation"
[P19] categorization loop, equivalent terms, discussion between authors, stopping rule
[P20] peer-review-only criterion and tie-break
[P21-P25] five exclusions (tele-operation, local latency, network-level, system reconfiguration), each with a pointer "The interested reader is encouraged to refer to a survey by ..." and closing assumption paragraph [P25]
### 3 Background on Latency, Interactivity and Games - purpose: context before taxonomy
[P26] section roadmap with subsection numbers
### 3.1 Game Architectures
[P27] list of three architectures | [P28] peer-to-peer definition plus advantages and "two significant disadvantages (1)...(2)" | [P29] client-server | [P30] server pool | [P31] why client-server dominates (since, moreover, last but not least) | [P32] server browser walk-through | [P33] host-client hybrid | template: A {X} architecture is when {definition}. {Pro}. However, {con}.
### 3.2 Latency in Computer Game Systems
[P34] general latency statement | [P35] thresholds from prior studies (20-30 ms, 10 ms, 2 ms, 50 ms, 100 ms) | [P36] local latency / "click to photon" | [P37] network latency scale (LAN to inter-continental) | [P38] closing contrast local vs network
### 3.3 Effects of Latency on Multiplayer Network Games
[P39] responsiveness with Figure 1(a) walkthrough | [P40] consistency with Figure 1(b) (Client A 25 ms, Client B 100 ms) | [P41] Figure 2 tradeoff axes | [P42] tradeoff statement | [P43] one-sentence pivot to prior studies | [P44] FPS studies one citation-sentence each | [P45] other genres plus confound warning | [P46] general dependence on game type, precision and deadline (Claypool and Claypool [26]) | template: {Author} [n] {show/find} that {genre} players {finding}.
### 4 Survey and Taxonomy of Latency Compensation Techniques - purpose: core contribution
[P47] 85 papers, Table 1 | [P48] column definitions as em-dash list | [P49-P51] tree description top to bottom (classes, families, refinements) | [P52] caveat on parameters | [P53] roadmap and "Note that" about multi-technique games
### 4.1 Feedback
[P54] class definition | [P55] Latency Concealment: definition + two "For example" cases | [P56] Fig. 4 walkthrough (text fragmentary) | [P57-P58] related techniques (image warping, padding) | [P59] Efficacy | [P60] Latency Exposure definition and example | [P61-P64] four cited proposals (Vaghi, Fraser, Wikstrand, Gutwin) | [P65] Efficacy with 25% and half-point numbers
### 4.2 Prediction
[P66] class definition and drawback | [P67] Self-Prediction | [P68] alternative name, Figure 6 step-by-step (t0, t1, t2) | [P69-P73] cited works, one sentence each | [P74] Efficacy
[P75] Other-Prediction | [P76-P77] Interpolation definition and example | [P78-P80] cited works | [P81] Efficacy
[P82] Extrapolation definition | [P83-P86] dead reckoning explained with equations and Listing 1 | [P87] server side, Listing 2 | [P88] inertia examples | [P89] Figure 9 complexity dimension | [P90-P99] long catalog of cited extensions (dead reckoning variants) | [P100] cheating note | [P101-P102] Efficacy with ranges and metrics
[P103] Speculative Execution definition | [P104] sole example (Outatime) | [P105] non-peer-reviewed patent aside | [P106] Efficacy
### 4.3 Time Manipulation
[P107] class definition | [P108-P110] Time Warp, "shot around the corner" with Figure 12 | [P111] naming confusion | [P112-P115] history and cited works (incl. Sun and Claypool [137]) | [P116] Efficacy with a "cost" clause
[P117] Time Delay with formula D − li | [P118-P126] Incoming delay: definition, Figure 13, nine cited-work paragraphs, Efficacy | [P127-P134] Outgoing delay: definition, contrast with incoming, cited works, Efficacy
### 4.4 World Adjustment
[P135] class definition | [P136-P141] Control Assistance: definition, cited works, Efficacy ("up to 40%") | [P142-P149] Attribute Scaling: definition with examples, cited works (Sabet, Lee, Salay and Claypool, Carlson), Efficacy
### 4.5 Summary
[P150] Table 2 introduced | [P151] counts: extrapolation 41 (about half), incoming delay 19 | template: From the table, {X} is the most published ..., with {N} papers.
### 5 Latency Compensation in Commercial Network Computer Games - purpose: evidence of practice
[P152] objective and scope limits | [P153] "black boxes" problem and how evidence was found | [P154] disclaimer: not an exhaustive list | [P155-P158] four-step search (First/We then/Next/Last) | [P159] Table 4 heading | [P160] counts per technique, "14 of 20" FPS
### 6 Discussion of Taxonomy - purpose: insights and gaps, one paragraph per class
[P161] prediction (speculative execution gap) | [P162] time manipulation | [P163] feedback | [P164] world adjustment | [P165] broader evaluations and users | [P166] academia-industry gap | [P167] cloud game streaming challenge, ties to Figure 3 "Client/Server/Either" shading | [P168-P169] resource URL
### 7 Summary and Future Work - purpose: recap and future
[P170] context recap | [P171] technique recap and gap | [P172] what was found, counts, most popular categories | [P173] "Our future work is..." (cloud streaming; touch screens, VR)
## 3. Signature phrasing (verbatim, each <= 25 words)
Section openers
- "Our objective is to provide a comprehensive review of peer-reviewed research papers on latency compensation techniques" [P15]
- "The objective of this section is to provide evidence of commercial network games using latency compensation techniques." [P152]
- "Feedback provides audible or visual information to the player based on latency, without actually changing the state of the game world." [P54]
- "Prediction estimates the game state at a client without having the official game state from the server." [P66]
- "World adjustment modifies game states to decrease difficulty akin to configurations with lower latency." [P135]
- "Underlying network game architectures can be peer-to-peer, client-server, or server pool [128]." [P27]
Paragraph openers
- "Latency can make a multiplayer network computer game less responsive." [P39]
- "Latency can also make a network computer game less consistent." [P40]
- "Instead of a top-down search approach, we opted for a bottom-up approach." [P17]
- "Efficacy. Evaluation of time warp is fairly limited." [P116]
- "Efficacy. Outgoing delay has not been evaluated as extensively as incoming delay." [P134]
- "Unfortunately, most commercial games are “black boxes,”" [P153]
Transitions
- "Thus, another impact of latency is reduced consistency between the game states at the clients and the game state at the server." [P4]
- "Moreover, having a single server can help a game scale with number of players" [P31]
- "Last but not least, architectures with a trusted authoritative server" [P31]
- "Instead, the techniques surveyed assume there is a base level of latency present in the game system" [P25]
- "Note that individual network games can, and often do, use more than one technique." [P53]
- "Conversely, there is substantially less research in feedback" [P163]
Introducing figures/tables
- "Consider the example in Figure 1(a) showing an event timeline for a network game with a client and a server" [P39]
- "This impact of latency can be visualized as in Figure 2, where consistency and responsiveness are depicted by orthogonal axes." [P41]
- "Table 1 provides the list of papers:" [P47]
- "Figure 6 depicts an example of self-prediction." [P68]
- "Psuedo-code for a client using the dead reckoning extrapolation algorithm to predict an object’s position is given in Listing 1." [P86]
- "Table 2 provides a summary table of the taxonomy in Figure 3 with the techniques rotated and presented top to bottom." [P150]
Reporting results and numbers
- "From the table, extrapolation is the most published latency compensation technique, with 41 papers (about half) in this area" [P151]
- "About two-thirds (14 of 20) of the references are to FPS games, probably owing to their sensitivity to network latency [26]" [P160]
- "as of November 2020, a search in Google Scholar with the keywords “Latency Compensation” had 144,000 results" [P16]
- "such as reducing inconsistency down from 5% to 0.5% for about 300 ms of latency [108, 122]" [P101]
- "Time warp may improve player aiming accuracy in an FPS game by 5% for 150 ms of latency [86]" [P116]
- "experience about a 1.5-point QoE improvement (on a 5-point scale) at 384 ms of network latency" [P106]
Statistical reporting (none in the usual sense; nearest)
- "(exact amounts are not specified)" [P102]
- "improves player accuracy by about 2%, score by about 15%, and QoE by about 20%" [P44]
Describing the game/system
- "A client-server architecture is where one computer (the server) is the relay for all communication between player computers (the clients)." [P29]
- "Latencies around 50 ms are known to affect performance in mouse-based pointing tasks [68, 96]." [P35]
- "Such latency is sometimes called click to photon by gamers" [P36]
- "Since Client A is 25 ms away from the server, the displayed position is close to that of the server." [P40]
Describing procedure
- "We began with a core set of known (to us) papers on latency compensation techniques" [P8]
- "We started with about 20 initial research papers that dealt with latency compensation." [P17]
- "Papers were discussed by us to confirm details and placement in the taxonomy." [P19]
- "When in doubt (i.e., we were not sure if the paper was peer-reviewed or invited), we included the paper." [P20]
Citing prior work
- "Quax et al. [111] find that for UT2003 players, latency and latency jitter as low as 100 ms can degrade player performance and QoE." [P44]
- "Lee et al. [83] provide the only example of speculative executing found in the literature." [P104]
- "Sun and Claypool [137] implement and evaluate time warp for a cloud-based game streaming system." [P115]
- "Zander et al. [149] implement outgoing delay on a game server to add delay to outgoing messages to each player" [P129]
- "Claypool and Claypool [26] suggest that a game action’s sensitivity to latency can be classified by precision and deadline" [P46]
Hedging/limiting
- "Such techniques might improve responsiveness or increase consistency (or both) but often sacrifice one for the other" [P5]
- "It is believed that many latency compensation techniques are implemented into modern multiplayer network games." [P11]
- "so it may not represent techniques developed since." [P7]
- "Although predicting player actions in general may be difficult, doing so for the constrained conditions provided by many games seems possible." [P161]
Limitations
- "We are not aware of any other surveys or taxonomies for latency compensation techniques for multiplayer network games." [P7]
- "ascertaining this from the many games that are open source is beyond the scope of this survey" [P152]
- "The games listed are not meant to indicate that these are the only games that use latency compensation techniques; far from it" [P154]
- "Most of the referenced studies evaluate local latency only, not network latency." [P141]
Future work
- "Our future work is to continue to develop and evaluate novel latency compensation techniques for multiplayer network computer games." [P173]
- "research on how such exposures mitigate latency as well as more advanced exposure approaches merit additional exploration" [P163]
- "This suggests the opportunity and challenge to develop new techniques to compensate for latency in cloud-based game streaming." [P167]
Conclusion closers
- "Such a survey and organization can provide guidance for game and game system developers for techniques to deploy" [P171]
- "to the best of our knowledge, the space of latency compensation techniques has not been surveyed" [P171]
Abstract sentences
- "We search, find, and survey more than 80 papers on latency compensation, organizing their latency compensation techniques into a novel taxonomy." [P1]
- "Our hierarchical taxonomy has 11 base technique types organized into four main groups." [P1]
- "Illustrative examples of each technique are provided, as well as demonstrated use of the techniques in commercial games." [P1]
- "Latency compensation techniques are software-based solutions that seek to ameliorate the negative effects of network latency" [P1]
## 4. Figures and tables
Fig. 1(a)/(b) | 3.3 | schematic event timeline (a) and two-client topology (b) | green avatar, arrows, labeled 25 ms / 100 ms links, "Display with lower latency" | "Fig. 1. The effects of latency on network games." fragment, final period | "Consider the example in Figure 1(a) showing an event timeline" [P39] | after the first reference, same subsection
Fig. 2 | 3.3 | conceptual 2-axis plot, consistency vs responsiveness, origin best, points A, A', B, B' | caption "Fig. 2. Tradeoff between consistency and responsiveness." | "This impact of latency can be visualized as in Figure 2" [P41] | after
Table 1 | 4 | long table of 85 papers: Year, Technique, Study Type, Game, Genre, Range, Users | "Table 1. Peer-Reviewed Publications with Research on Latency Compensation for Network Games" title case, no final period | "Table 1 provides the list of papers:" [P47] | immediately after, column definitions as dash list
Fig. 3 | 4 | tree/hierarchy diagram: root Latency Compensation, 4 classes, families, 11 leaves; fill color and hatching encode Client (green dotted) / Server (blue hatched) / Either (orange) | "Fig. 3. A taxonomy of latency compensation techniques for network games." | "Figure 3 depicts our taxonomy ..." (in-text description) | description precedes, tree on page 10
Fig. 4-8, 10-16 | 4.1-4.4 | one per leaf: schematic client/server panels with timeline t0, t1, t2, green avatar | all "Fig. N. An example of {technique}." sentence-style fragment with final period | "Figure 6 depicts an example of self-prediction." [P68] | text paragraph walks panel by panel, "At time t1, ..."
Fig. 9 | 4.2.2.2 | one-dimensional continuum, simple to complex information/processing | "Fig. 9. Extrapolation information and/or processing dimension." | "depicted in Figure 9 as a single dimension" [P89] | after
Fig. 12 | 4.3.1 | scenario sketch of "shot around the corner" | "Fig. 12. An example of “shot around the corner.”" | "shown in Figure 12" [P110]
Table 2 | 4.5 | technique rows rotated top to bottom, citations on the right | "Table 2. Publications for Each Latency Compensation Technique" | "Table 2 provides a summary table of the taxonomy in Figure 3" [P150]
Table 3 | 5 | list of top-10 eSports games | "Table 3. Top 10 eSports Games Searched for Latency Compensation" | "The list of games with forum citations are shown in Table 3, given in list order." [P157]
Table 4 | 5 | developer talks/blogs: Year, Technique, Game, Genre, Range | "Table 4. Developer Presentations and Blogs with Details on Latency Compensation" | "From the table, extrapolation (11) is referenced the most" [P160]
Listings 1-2 | 4.2.2.2 | pseudo-code for dead reckoning client and server | n/a | "is given in Listing 1" [P86]
Observed: I opened Figure 3 (clean boxed tree, serif labels, tiny legend) and Figure 1 (simple diagram with green avatar and gray panels); no data plots anywhere.
## 5. Numbers, units and statistics conventions
- Latency as spaced numerals plus "ms": "25 ms", "100 to 150 ms", "up to 128 ms", "about 300 ms of latency"; long values "1 second", "a second of latency", "seconds of latency"; "milliseconds" appears only in prose generalities ("hundreds of milliseconds") [P45].
- Percentages with % and almost always "about"/"up to": "about 2%", "up to 40%", "by about 50%"; fold form "10-fold" [P101].
- Scale effects: "about a half-point on a 5-point scale", "about a 1.5-point QoE improvement (on a 5-point scale)" [P65, P106, P141].
- Counts as digits ("85", "20", "41 papers (about half)"); small counts in words ("four main groups", "two-thirds"); "11" digits in same sentence as "four" [P1]. Ranges "20 to 30 ms", not en-dash. Money "$150 billion"; growth "about 13% per year".
- Citations numbered in brackets [57], grouped [4, 7, 9, 22, 25], ranges [120–122]; "et al." with numbered ref; author name as grammatical subject.
- No means, SDs, CIs, p-values, effect sizes, tests; significance wording absent. Hedge words stand where statistics would be: "(exact amounts are not specified)" [P102].
- Typo observed: "about 15& to 20%" [P74]; Table 4 count text "time warp (19)" vs 11 in paper count (inconsistent in text) [P160].
- Search counts with thousands separators: "144,000 results", "24,800 results", "11,600 results" [P16]; date "as of November 2020".
## 6. Notable absences (things this paper never does)
- No numbered research questions, no hypotheses.
- No participants, procedure, questionnaire, hardware; no statistical test or p-value.
- No limitations section: limits are scattered (S2 exclusions, S5 disclaimers); no separate "Limitations" heading.
- No related-work section as such; S3 "Background" supplies context.
- No dash-style "Contributions" with verbs; bullets are verbless noun phrases.
- No first-person singular; no "I".
- No quality grading of surveyed papers ("made no determination of the “quality”").
- No emphasis words like "novel" beyond "a novel taxonomy"; no exclamations, no rhetorical questions.
- No equations other than three dead-reckoning formulas and D − li.
- No acknowledgments or ethics text in the body provided.
## 7. The 12 most specific rules an imitator must follow
1. Open every technique subsection with a one-sentence definition built as "{Technique} {verb}s {object} ..." in present tense, then "For example, ..." with a concrete game case [P54-P55, P67, P76].
2. Close every technique subsection with a paragraph that begins "Efficacy." and reports numbers with "about", "up to", "may", and "In general" [P59, P65, P74, P116].
3. Describe each cited work in one present-tense sentence: "{Author} et al. [n] {propose/describe/evaluate/implement} {thing}." with the number in brackets right after the name [P61-P64].
4. Cite lab work (Claypool and students) in third person like anyone else [P46, P115, P118].
5. Define the key term inside the first paragraph, using "(i.e., ...)" and "(e.g., ...)" parentheses constantly [P3, P20].
6. Pair "Although ..." concessive openers with a claim after the comma [P3, P154, P161].
7. Use "Thus," to turn a definition into an impact statement, and "Unfortunately," to introduce a constraint or gap [P4, P11, P153].
8. Write latency as spaced "25 ms" and ranges as "100 to 150 ms"; avoid milliseconds spelled out.
9. Make figure captions "Fig. N. An example of {X}." with final period; table captions title-case noun phrases without period [Fig. 4-16, Table 1-4].
10. Introduce each figure by "Figure N depicts an example of {X}." and then walk time labels t0, t1, t2 in order.
11. End with "Our future work is to ..." then "Our future work is also to ..." and no separate limitations paragraph [P173].
12. Hedge scope explicitly: "to the best of our knowledge", "not meant to indicate ... far from it", "beyond the scope of this survey" [P152, P154, P171].
