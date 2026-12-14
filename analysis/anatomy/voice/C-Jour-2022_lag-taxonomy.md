# Voice: A Survey and Taxonomy of Latency Compensation Techniques for Network Computer Games (C-Jour-2022_lag-taxonomy)
claypool_lab | 2022 | ACM Computing Surveys (journal). Survey/taxonomy, no user study. All counts rough.
## A. Section by section
### Abstract
- Moves in order: context claim (games are popular and online); problem (latency harms responsiveness, consistency, performance, QoE); definition of the technique class; what "we" did (search, find, survey 80+ papers); result structure (11 types, four groups); extras (examples, commercial use).
- Sentence shapes: "Computer games, one of the...", "Network latency between players and...", "Latency compensation techniques are software-based...", "We search, find, and...", "Our hierarchical taxonomy has 11...", "Illustrative examples of each technique...". Present tense; "we" only once; last sentence passive; one appositive; digits for 80 and 11, word for "four".
- Templates: {Topic}, one of the most popular {X}, are increasingly {Y}. / {Problem} can {decrease A} and {increase B}, degrading {C} and {D}. / We {search, find, and survey} {N} papers on {topic}, organizing them into a novel taxonomy. / Our {adj} taxonomy has {N} {types} organized into {N} main groups.
- Quotes: "We search, find, and survey more than 80 papers on latency compensation" [P1]; "Illustrative examples of each technique are provided" [P1].
### Introduction
- Moves in order: market statistics with citations [P2]; challenge of networks, latency [P3]; definitions and two impacts [P4]; technique class and tradeoff [P5]; why a survey and taxonomy help [P6]; prior surveys critiqued by age [P7]; this work and method [P8]; evaluation-gap preview [P9-P10]; commercial evidence [P11]; contribution bullets [P12-P13]; roadmap [P14].
- Sentence shapes: "The computer games market was...", "Although many factors can...", "Thus, a primary impact...", "Unfortunately, as is typical...", "We are not aware...", "Section 2 describes our...". Present tense for claims, past for "We began..."; "we/our" appear in the last third; long compound sentences (25-45 words) with em-dash asides and "(i.e., ...)" parentheses; numbers cited with brackets.
- Templates: Although {factors}, {systems}—where {X}—must overcome {challenges}. / Thus, {another} impact of {X} is {Y}. / A survey ... by {Author} [n] ... is more than {N} years old, so it may not {represent Z}. / Section {N} describes {X}. Section {N+1} provides {Y}.
- Quotes: "latency remains a challenge for network games and can never be eliminated entirely" [P3]; "We are not aware of any other surveys or taxonomies" [P7]; "The main contributions of this work include the following:" [P12].
### Methodology (paper pool)
- Moves in order: objective and preview [P15]; why exhaustive search is infeasible, with hit counts [P16]; bottom-up decision [P17]; pool growth by Google Scholar [P18]; categorize and rework loop, stopping rule [P19]; inclusion rule [P20]; exclusions with "interested reader" pointers [P21-P24]; positive restatement of scope [P25].
- Sentence shapes: "Our objective is to...", "A comprehensive literature review survey...", "Instead of a top-down...", "This yielded a pool...", "For each paper in...", "We also exclude literature...". Past tense for what was done ("we opted", "we categorized"), present for scope rules; "we" subject; passive for "Papers were discussed by us"; parentheses give explicit rules.
- Templates: Instead of {A}, we opted for {B}. / For {inclusion}, we only considered {X} (i.e., not {Y}). / We also exclude {X}, such as {example}. / The interested reader is encouraged to refer to a survey by {Author} [n] for more information.
- Quotes: "We continued this process until the pool was exhausted" [P19]; "When in doubt ... we included the paper." [P20].
### Background (Related-work analog, Section 3)
- Moves in order: architecture definitions (peer-to-peer, client-server, server pool) [P27-P33]; latency thresholds from prior work [P34-P38]; effects walkthrough with Figures 1 and 2 [P39-P42]; per-study results by genre [P43-P46].
- Sentence shapes: "A peer-to-peer architecture is...", "Latency can make...", "For FPS games, Armitage...", "Quax et al. [111] find...", "Generally, the effects of...". Present tense even for studies ("find", "show"); cited author as subject; one result per sentence; numbers as "about 150 to 180 ms".
- Templates: A {X} architecture is when {definition}. / {Author} et al. [n] {find/show} that {population} {effect} at {N} ms. / For {genre}, {Author} [n] {estimates} {threshold}. / Some {X} improve {A} but can decrease {B}.
- Quotes: "Latencies around 50 ms are known to affect performance in mouse-based pointing tasks [68, 96]." [P35]; "Dick et al. [36] show via a survey that players generally believe that about 120 ms" [P44].
### Taxonomy and survey (Section 4, the core "results")
- Moves in order: pool and Table 1 [P47-P48]; tree description by level [P49-P53]; per class: class definition; per leaf: definition + "For example", figure walkthrough, one-sentence cited works, "Efficacy" paragraph [P54-P149]; summary counts [P150-P151].
- Sentence shapes: "Self-prediction predicts the...", "Wikstrand et al. [144] use...", "Similarly, Fraser et al....", "In general, there has not...", "Efficacy. Evaluation of...". Present tense throughout; cited author is subject; "Similarly," "Also," chain citations; sentences 15-30 words; many one-sentence paragraphs (about a third).
- Templates: {Technique} {verbs} {object} based on {basis}. / For example, {concrete case}. / {Author} [n] {propose/implement} {X}, {using Y} to {goal}. / Efficacy. In general, there are few studies that evaluate {X}; for the few that do, {finding up to N%}.
- Quotes: "Self-prediction is often called client-side prediction in papers, online blogs, and player posts." [P68]; "Extrapolation predicts future states for objects controlled by other players assuming current behaviors continue." [P82].
### Commercial evidence (Section 5)
- Moves in order: objective and scope limits [P152]; black-box problem [P153]; non-exhaustiveness disclaimer [P154]; four search steps [P155-P158]; counts and genre share [P160].
- Sentence shapes: "The objective of this section...", "Unfortunately, most commercial games...", "The games listed are...", "We then searched two...", "Next, we visited forums...". Mixed tense; "we" for procedure; ordinal connectives (First/Next/Last).
- Templates: Unfortunately, {X} are "{metaphor}," wherein {difficulty}. / We then searched {N} {sources} that are known for {Y}. / From the table, {X} ({n}) is referenced the most, followed by {Y} ({n}).
- Quotes: "In locating these presentations and blogs, we started with a list of four blogs we knew about previously." [P155].
### Discussion
- Moves in order: one paragraph per technique class naming gaps [P161-P164]; broader evaluation and users [P165]; academia-industry gap [P166]; cloud game streaming challenge [P167].
- Sentence shapes: "Based on the sheer...", "Manipulating the virtual time...", "Conversely, there is...", "There is considerable potential...", "In general, many latency...". Present tense; evaluative adjectives ("fruitful", "considerable"); hedges "may", "seems possible".
- Templates: Based on the sheer number of publications, there has been the most research in {X}. / Conversely, there is substantially less research in {Y}, despite {Z}. / This suggests the opportunity and challenge to develop {W}.
- Quotes: "Ideally, a representative sample from a user study would cover the broad demographic range of today’s gamers." [P165].
### Limitations
- Absent as a section. Limits are written as scope exclusions in Section 2 ("beyond the scope"), disclaimers in Section 5 ("far from it"), and confounds in Section 3.3 [P45].
### Conclusion and future work
- Moves in order: context recap [P170]; technique recap and gap, value of survey [P171]; what was done with counts and popular categories [P172]; future work in two "Our future work" sentences [P173].
- Sentence shapes: "Computer games continue to...", "Latency compensation techniques use...", "We located and surveyed...", "Our future work is...". Present tense for state of field, past for "We located"; "our" in closing.
- Templates: We located and surveyed {N} {items} that dealt with {X}. / Our future work is to {develop and evaluate Y}. / Our future work is also to assess {X} on {broader range}. / To the best of our knowledge, {X} has not been {surveyed}.
- Quotes: "Our future work is to continue to develop and evaluate novel latency compensation techniques" [P173]; "in particular, there is a need for latency compensation techniques for cloud-based game streaming systems" [P173].
## B. Results reporting
- Figure/table intro, step by step: (1) one-sentence definition of the technique, (2) "Figure N depicts an example of X." (3) walk panels left to right or top to bottom by time label (t0, t1, t2), (4) state what the example shows ("conceals the latency from the client to the server"). Examples: "Consider the example in Figure 1(a) showing an event timeline for a network game with a client and a server" [P39]; "Table 2 provides a summary table of the taxonomy in Figure 3 with the techniques rotated" [P150].
- Statistics formats (all of them): "about 2%" ["improves player accuracy by about 2%" P44]; "up to 40%" ["improving player performance by up to 40%" P141]; "100 to 150 ms" ["latencies around 100 to 150 ms" P74]; "5-point scale" ["about a half-point on a 5-point scale" P65]; "10-fold" ["improving consistency 10-fold" P101]; "41 papers (about half)" [P151]; "(14 of 20)" [P160]; thousands "144,000 results" [P16]. No M/SD/p/CI/effect sizes at all.
- Tense, person, hedging: present tense for cited findings ("show", "find", "improves"), conditional "may improve", "can reduce"; "we" only for survey-procedure statements; before a number: author + verb + "that" + condition; after: bracketed citation. Typical hedges: about, up to, in general, may, often, fairly limited.
- Number load: numbers live in prose and in Tables 1, 2, 4; 1-3 numbers per results sentence (value, unit, citation). Most dense prose sentence: "Time warp’s “cost” to players is a reduced game state consistency with 8% of all hits in an FPS being “shot around the corner” for 250 ms of latency" [P116] (about 24 words, 2 numbers plus brackets).
## C. Characteristic words
1. "In general," | "In general, there has not been much formal evaluation" [P59]
2. "Similarly," | "Similarly, Fraser et al. [51] describe" [P62]
3. "Thus," | "Thus, another impact of latency is reduced consistency" [P4]
4. "Unfortunately," | "Unfortunately, most commercial games are “black boxes,”" [P153]
5. "Moreover," | "Moreover, moving servers often cannot be done" [P24]
6. "However," | "However, two significant disadvantages" [P28 variant: "However, two significant disadvantages are the following"]
7. "For example," | "For example, the position of a vehicle can be interpolated" [P76]
8. "(i.e., ...)" | "(i.e., local latency)" [P25]
9. "(e.g., ...)" | "(e.g., lower game score)" [P3]
10. "about" | "about 20% have no evaluation"; "about half" [P151]
11. "may"/"can" | "may improve", "can reduce" [P116]
12. "often" | "often sacrifice one for the other" [P5]
13. "in the presence of" | "in the presence of network latency" [P41]
14. "Efficacy." | paragraph label [P59]
15. "Note that" | "Note that individual network games can, and often do" [P53]
16. "seek to" | "techniques seek to mitigate the network latency" [P25]
17. "the interested reader is encouraged to refer to" [P21]
18. "to the best of our knowledge" [P171]
19. "players" | "player performance and QoE" [P44]
20. "at the cost of" | "at the cost of a decrease in consistency" [P41]
## D. Against the reference profiles
Mean sentence length | matches advisor | long, many 25-40 word sentences (e.g. [P3], [P17] compound)
Short sentences (share) | matches advisor | rough 5-8% (e.g. "Latency can also make a network computer game less consistent." is not short; few under 8 words)
Paragraph | matches advisor | many one-sentence paragraphs in S4 (about a third); others 3-6 sentences
One-sentence paragraphs | matches advisor | about 30% in Section 4 (e.g. [P54], [P67], [P75])
"we" per 1k | matches advisor | "we" rare outside S1, S2, S5 (rough 3-4 per 1k)
"our" per 1k | matches advisor | "our taxonomy", "our survey", "our work" about 4 per 1k, rough
Past-tense verb share | matches advisor | present tense dominates (describe, propose, evaluate)
Present-tense verb share | matches advisor | cited works in present
Related work tense | matches advisor | "Quax et al. [111] find", "Lee et al. [83] provide"
Own earlier work | matches advisor | "Sun and Claypool [137] implement and evaluate time warp"
Hedges per 1k | matches advisor | about, may, often, generally on nearly every paragraph
Subordinator-initial sentences | matches advisor | "Although..." [P3, P154, P161]; "Since extrapolation techniques are..." [P83]
Transition-initial sentences | matches advisor | Thus, Moreover, Similarly, Instead, Conversely
"since" per 1k | matches advisor | "since there is no non-player computer" [P28]; "since firewall rules" [P31]
"while" per 1k | matches neither | rare (about 3 uses, e.g. "while each player’s client" [P30])
Citation rate per 1k | matches neither | far above both, survey: nearly every sentence in S3-S4 has [n]
Oxford comma share | matches student | "feedback, prediction, time manipulation, and world adjustment" [P8]
Spaced units | matches advisor | "25 ms", rough 3-4 per 1k; "milliseconds" rare [P45]
Decimals per 1k | matches advisor | only "1.5-point", "0.5%" etc.
Headline N | matches neither | "85 peer-reviewed publications"; "more than 80 papers" (digits)
Person noun | matches student | "players" dominates; "users" in "evaluations with users" [P9]
Descriptives | matches neither | no M/SD reported
Effect sizes | matches advisor | none
Caption style | matches neither | figures "Fig. 4. An example of latency concealment." (sentence-case fragment, period); tables Title Case, no period
Definition before use | matches advisor | technique defined in own sentence, then "Figure 6 depicts..." paragraph [P67-P68]
Conclusion future work | matches advisor | "Our future work is to ... Our future work is also to ..." [P173]
Roadmap | matches neither | four separate sentences "Section 2 describes ... Section 3 provides ..." [P14]
Method sentence about the design | matches neither | "This work provides a survey in the form of a literature review" [P8]
Nominalizations per 1k | matches advisor | high: "responsiveness", "consistency", "compensation", "evaluation"
## E. If a writer with the student's habits imitated this paper
1. They would use past tense for cited work ("Quax et al. found") | this paper: present tense ("find", "propose", "implement").
2. They would write "ms" in text and "milliseconds" rarely; fine, but they would add decimals, "(M = ...)" descriptives | here, only "about N%" and "up to N ms", no M/SD.
3. They would add a limitations paragraph | this paper has none; limits are scattered exclusions.
4. They would use short punchy sentences | this paper builds 25-40 word sentences with "(i.e., ...)" and em-dash asides.
5. They would call people "players" and rarely "users" | here "players" mostly but "users" appears for evaluation counts and study type.
6. They would spell out hit counts in prose differently or skip them | this paper cites exact counts "144,000 results".
7. They would hedge with "might/appear" lightly | this paper hedges on almost every claim ("about", "may", "seems possible").
8. They would define terms inside the figure paragraph | this paper puts the definition sentence first and "Figure N depicts an example of X." after.
## F. Register and word choice
- Academic vocabulary (15, with quote):
  1. ameliorate | "seek to ameliorate the negative effects of network latency" [P1]
  2. mitigate | "seek to mitigate the network latency" [P25]
  3. ascertaining | "ascertaining this from the many games that are open source" [P152]
  4. albeit | "albeit one that also acts as a client for that player" [P33]
  5. whereby | "whereby time warp can undo a player’s move to a safe location" [P114]
  6. thwart | "can help thwart player cheating" [P31]
  7. encompass | "does not encompass the full set of techniques developed today" [P7]
  8. collates | "collates information to provide an overview of existing techniques" [P6]
  9. merit | "merit additional exploration" [P163]
  10. pertain to | "but pertain to cloud-based game streaming with network latency" [P140]
  11. owing to | "probably owing to their sensitivity to network latency" [P160]
  12. prohibitive | "doing an exhaustive search via the Web is prohibitive" [P16]
  13. disparate | "when players have disparate skills" [P141]
  14. invariably | "there are invariably some non-commercial, open source games" [P152]
  15. alleviates | "the self-prediction alleviates some of the reduced responsiveness" [P123]
- Nominal style (8, verbatim): "degraded responsiveness for the player" [P4]; "reduced consistency between the game states" [P4]; "The effectiveness of the techniques" [P5]; "the familiarity and skill of the players" [P5]; "system reconfiguration" [P24]; "sensitivity to latency" [P46]; "synchronization and consistency checking" [P69]; "A visual depiction of a taxonomy for latency compensation techniques" [P13].
- Plain spots: "Last but not least, architectures with a trusted authoritative server" [P31]; "The games listed are not meant to indicate that these are the only games ...; far from it" [P154]; "as it is known by players" ("shot around the corner") [P110].
- Verbs. Study/authors: survey, describe, provide, categorize, locate, exclude, organize, search, examine, propose. Data/cited work: show, find, improve, reduce, suggest, indicate, yield, evaluate, increase, degrade. Four typical quotes: "We located and surveyed 85 peer-reviewed publications" [P172]; "Amin et al. [4] show that player experience determines the sensitivity to latency" [P44]; "extrapolation reduces inconsistency between client game states and the server game states" [P101]; "Lee and Chang [86] evaluate how interpolation ... improves player accuracy." [P78]
- One-sentence fingerprint:
  1. "Latency can make a multiplayer network computer game less responsive." [P39]
  2. "In general, there has not been much formal evaluation of latency concealment techniques." [P59]
  3. "Time warp is often called, somewhat confusingly, latency compensation or lag compensation in some papers and, more often, in online blogs and player posts." [P111]
  4. "Unfortunately, most commercial games are “black boxes,” wherein it is difficult to ascertain what, if any, latency compensation techniques are being deployed." [P153]
  5. "Our future work is to continue to develop and evaluate novel latency compensation techniques for multiplayer network computer games." [P173]
