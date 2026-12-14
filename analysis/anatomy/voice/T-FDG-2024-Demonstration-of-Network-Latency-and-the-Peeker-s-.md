# Voice: Demonstration of Network Latency and the Peeker's Advantage in First-person Shooter Games (T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s-)
tokey_first | 2024 | FDG 2024
## A. Section by section
Scope: two-page demonstration paper; about 1,050 body words, 12 paragraphs, 46 sentences (hand counts, rough). The extracted text has no separable abstract; the unlabeled front block [P1]-[P4] works as the introduction (numbering resumes at "2"). Absent: abstract, related work, discussion, limitations, future work, roadmap, research questions. Slips in the source, not style to copy: "wherein when" [P1], "lets participant experience" [P4], "defender one-shot-kill with" [P7], "Values and shading indicates" (Table 1 caption).
### Introduction (unlabeled front block, [P1]-[P4])
- Moves in order:
  - Popularity and core mechanic [P1 s1-s2]: a 13-word claim about the genre with no citation, then the peek-on-a-defender move named as core gameplay.
  - Cause [P1 s3]: introduces the term by its cause, not by a definition ("A peeker’s advantage arises in part due to"); the term is never formally defined.
  - Worked example on a figure [P1 s4-s6]: "Consider the example in Figure 1", then player 1 -> server -> player 2 in order, closing on the consequence with "thus providing".
  - Second factor [P2]: "Independently of latency," distance and geometry, argued in both directions ("The opposite is true when"); the most hedged paragraph of the front block ("may", "some", "potentially").
  - Gap [P3 s1]: a "Despite {prevalence} and {awareness}" clause with an "(e.g., [1])" citation, then "there are few studies measuring its effects."
  - Value [P3 s2]: "Doing so can not only confirm ... but may yield insights into" a wider question (how experts use interfaces).
  - Pointer to the full paper [P3 s3]: one 10-word sentence with "our".
  - What the demo offers [P4]: an 8-word promise ("Our demonstration lets ..."), the game in one sentence, then what users do, in order, in one 39-word sentence.
- Sentence shapes: openers "First-person shooter (FPS) games are", "A peeker’s advantage arises in", "Consider the example in Figure", "Independently of latency, the amount", "Despite the prevalence of peeker-defender", "Our demonstration lets participant experience". Present tense throughout; active except "is sent", "is rendered", "are randomly assigned". Things and roles act (the latencies, the peeker, the geometry, a custom FPS game, users); no "we", "our" twice. Heavy: about 25 words a sentence (16 sentences, 407 words), 10 of 16 at 26 words or more, one short (8 words). Three sentences end in a comma plus -ing tail ("thus providing", "repeating to get"). Seven parentheticals, two of them the plural hedge "(s)". Singular "their" for one player ("a player’s client must relay their actions"). Digits are labels only (Figure 1, player 1, client 2). No semicolon here or anywhere in the paper.
- Templates:
  - "{Genre} games are among the most popular genres of {medium}."
  - "{A phenomenon} arises in part due to {system property} wherein {mechanism}."
  - "Consider the example in Figure {n} showing {what it depicts}, with {reading direction}."
  - "Independently of {factor A}, the amount of {effect} depends upon {factor B}."
  - "Despite {prevalence} and {awareness} (e.g., [n]), there are few studies measuring its effects."
  - "Doing so can not only {confirm X}, but may yield insights into {Y}."
- Quotes:
  - "Peeking around a corner and moving to attack a stationary defender is part of the core FPS gameplay." [P1]
  - "Independently of latency, the amount of advantage a peeker may have depends upon the relative distance" [P2]
  - "This demonstration accompanies our recently accepted paper on this topic [2]." [P3]
  - "A custom FPS game isolates the roles of a peeker and defender while controlling peeker distance and network latencies." [P4]
### Demonstration description (system and procedure; "2 DEMONSTRATION DESCRIPTION", [P5]-[P10])
- Moves in order:
  - Video pointer [P5]: one-sentence paragraph; the gameplay video URL comes before any description.
  - Build [P6 s1-s2]: "We extended" an open-source game (name, acronym, footnote and citation inside one en-dash aside) "to support" two features; "We designed a custom map that supports ..." then a colon and the interaction.
  - Screens [P6 s3]: passive pointer, "is shown in Figure 2".
  - Map and rules [P7]: Figure 3 first, then six "The ..." sentences that fix one parameter each (distance, movement, speed, weapon), most with a reason ("so as to").
  - Round and scoring [P8]: respawn, round length, who wins a round, who wins the match; four short sentences (11 to 19 words).
  - Latency mechanism [P9]: one-sentence paragraph, passive ("is added to the system by").
  - Variables [P10]: one-sentence paragraph; "A test harness controls all the independent variables for each round:" plus the same three-item list as in [P4].
- Sentence shapes: openers "We extended an open-source FPS", "We designed a custom map", "The overview in Figure 3", "The defender is always 25", "Once either avatar is shot,", "Network latency is added to". Past tense only for the two build verbs; how the game behaves is present. The paper's only two "we" are here, both sentence-initial; otherwise the game element is the subject (10 of 17 sentences open with "The"). Passive for constraints: "is disabled" (twice), "is restricted", "is fixed", "is added". About 21 words a sentence (17 sentences, 361 words), range 11 to 35. Numbers are few and bare, with units spelled out: "25 meters", "2 shots per second", "15 second rounds"; counts of things are words ("two players"). Parentheses give a plain synonym "(aim)" or the levels of a variable "(peeker vs. defender)". Two full clauses joined by "and" with no comma ("... commercial FPS games and jumping is disabled"); "that" for a person ("The player that scores more hits"); singular "they" for the defender.
- Templates:
  - "We extended {open-source tool} – {Name} ({Acronym}) [n] – to support {capabilities}, as in Figure {n}."
  - "We designed a custom {map or task} that supports {participants} in a typical {interaction}: {what each one does}."
  - "The {element} is always {value} from {reference} with {detail} slightly randomized so as to {reason}."
  - "The {element}’s {capability} is disabled, but they can {remaining action} ({plain synonym}) freely."
  - "{Factor} is added to the system by {mechanism} by a fixed amount."
  - "A test harness controls all the independent variables for each {unit}: {A}, {B}, and {C}."
- Quotes:
  - "We designed a custom map that supports two players in a typical peeker-defender interaction" [P6]
  - "The defender’s positional movement is disabled, but they can look around (aim) freely." [P7]
  - "The peeker can counter-strafe – a technique competitive players use when peeking to make their avatars harder to hit." [P7]
  - "Network latency is added to the system by delaying outgoing packets in the game client" [P9]
### Example results ("3 EXAMPLE RESULTS", [P11], one paragraph of 9 sentences)
- Moves in order:
  - Participants [s1]: headline N as the subject, then what they provided in an -ing tail ("providing performance data").
  - Table pointer plus definition [s2]: "Table 1 shows summary analysis –" then how the delta is calculated.
  - Worked reading [s3]: "For example, a -5.4% means ..." turns one value into plain words and a win split.
  - Notation [s4]: what the ± is, in 10 words.
  - Colour key [s5]: what green and red shading mean.
  - Baseline cell [s6]: "From the table, with no latency for either player (top left corner), ...".
  - Hedged cause [s7]: "This advantage is likely due to ..." with two gameplay reasons after "since".
  - Trend [s8]: a 7-word claim with the condition as subject.
  - Example value [s9]: "For example, for defender latencies of 60 ms, ..." gives one rounded size and its scope.
- Sentence shapes: openers "Twenty-four (24) experienced FPS gamers", "Table 1 shows summary analysis", "For example, a -5.4% means", "The ± after each is", "From the table, with no", "This advantage is likely due". Past tense once ("participated"); every reading is present. No "we", one "our" ("our game system"); the table, the shading, the roles and the latencies act. About 19 words a sentence (9 sentences, 174 words): two short (7 and 10 words) and one 33-word explanation. Four sentences teach how to read the table [s2-s5] before four state findings [s6-s9]. Four parentheticals. The term turns from "the peeker’s advantage" (front block, summary) into the bare compound "the peeker advantage" here and in the table caption; conditions take the plural ("Higher defender latencies").
- Templates:
  - "{Number-word} ({numeral}) {experienced population} participated in a user study with our {system}, providing {data} for {groups}."
  - "Table {n} shows {summary} – the {measure} ({plain synonym}) in {quantity} calculated as {A} minus {B}."
  - "For example, a {value} means {group A} {outcome} about {rounded value} less often than {group B} (i.e., {breakdown})."
  - "From the table, with no {factor} for either {group} ({cell location}), {group} has a slight advantage."
  - "This {effect} is likely due to {cause} that may {mechanism} since {reason}."
  - "For example, for {factor} of {value} {unit}, the {effect} is pronounced, nearly {value}% regardless of {other factor}."
- Quotes:
  - "The ± after each is a 95% confidence interval bound." [P11]
  - "From the table, with no latency for either player (top left corner), the defender has a slight advantage." [P11]
  - "Higher defender latencies show the peeker advantage." [P11]
  - "Green shading indicates the defender has an advantage and red shading indicates the peeker has an advantage." [P11]
### Summary (conclusion; "4 SUMMARY", [P12], one paragraph of 4 sentences)
- Moves in order:
  - Opportunity [s1]: growth of the field, narrowed with "in general, and ... specifically".
  - Purpose restated [s2]: "Our demonstration is designed to let participants experience ..." plus an en-dash gloss of why the encounter matters.
  - Mechanism and offer [s3]: where the advantage comes from; visitors feel it from both roles.
  - Benefit [s4]: "Doing so can provide ..." for gaming and for research; no result is restated with numbers, and there is no limitation or future-work sentence.
- Sentence shapes: openers "The growth and popularity of", "Our demonstration is designed to", "The advantage comes with differences", "Doing so can provide an". Present tense only. "Our demonstration" is the actor twice; no "we". The longest sentences in the paper on average: about 26 words (20 to 33). No numbers, no parentheses, one en-dash gloss. The visitor is "participants" once and "the players" once.
- Templates:
  - "The growth and popularity of {field} in general, and {subfield} specifically, provides an opportunity to {aim}."
  - "Our {artifact} is designed to let {people} experience {phenomenon} where {what happens} – {why it matters}."
  - "The {effect} comes with differences in {factor} and our {artifact} lets the {people} experience this from both {perspectives}."
  - "Doing so can provide an appreciation and understanding of {topic}, as well as {wider topic}."
- Quotes:
  - "an encounter between two players fundamental to most FPS games" [P12]
  - "our demonstration lets the players experience this from both the peeker’s and defender’s perspectives" [P12]
  - "Doing so can provide an appreciation and understanding of latency and FPS gaming, as well as latency and games research." [P12]
## B. Results reporting
- Bringing in a figure or table: three entry forms. (1) Imperative: "Consider the example in Figure 1 showing an event timeline for a network game" [P1]; two sentences then walk the timeline in order and the last states the consequence. (2) Table as subject, with the measure defined after a spaced en dash: "Table 1 shows summary analysis – the delta (difference) in average encounter win percentage" [P11]; then worked example, ± notation, colour key, baseline cell, hedged cause, trend, example value. (3) Passive or trailing pointer: "is shown in Figure 2", "as in Figure 1" [P6]. Places in the table are named by position or condition, not by row or column number: "(top left corner)", "for defender latencies of 60 ms".
- Formats for statistics and numbers (each quoted once): headline N "Twenty-four (24) experienced FPS gamers"; signed one-decimal percentage used as a noun "a -5.4%"; rounded gloss "about 5% less often"; breakdown in parentheses "(i.e., 47.5% peeker win, 52.5% defender win)"; interval "a 95% confidence interval bound"; condition with a spaced unit "defender latencies of 60 ms"; approximate size "nearly 30%"; spelled-out units with bare numerals "25 meters", "2 shots per second", "15 second rounds". No test statistics, p-values, means, SDs or effect sizes.
- Tense, person, hedging: present tense and no "we" ("Table 1 shows", "shading indicates", "the defender has"). Before a number comes its condition ("for defender latencies of 60 ms,"); after it comes a comparison or a scope phrase ("less often than the defender"; "regardless of the peeker’s latency"). Hedges sit on the cause and on sizes, not on the reading: "likely due to", "may take a bit longer", "slight", "about", "nearly".
- Number load: the values live in Table 1 (per the prose, each cell has a difference, a ± bound and shading); the prose reads one cell and one condition. It carries 8 values in 174 words: 5 of 9 sentences have none, 2 have one, 1 has two, 1 has four. Most number-dense sentence: "For example, a -5.4% means the peeker wins the encounter about 5% less often than the defender (i.e., 47.5% peeker win, 52.5% defender win)." [P11]
## C. Characteristic words
1. "Doing so can" (benefit opener, twice): "Doing so can not only confirm general understanding" [P3]; again [P12].
2. "For example," (reads a value, twice in [P11]): "For example, for defender latencies of 60 ms".
3. "Consider" (imperative figure opener): "Consider the example in Figure 1" [P1].
4. "From the table," (fronted locator): "From the table, with no latency for either player" [P11].
5. "Independently of": "Independently of latency, the amount of advantage" [P2].
6. "Consequently," and "in fact": "and, in fact, the defender can see and potentially shoot the peeker" [P2].
7. "thus" + -ing: "thus providing an advantage for the peeker" [P1].
8. "wherein": "the FPS network architecture wherein when a player’s client" [P1].
9. "due to" with a hedge: "arises in part due to" [P1]; "is likely due to aiming by the peeker" [P11].
10. "so as to" (twice in [P7]): "so as to not be predictable each encounter".
11. "lets ... experience" (three times): "our demonstration lets the players experience this" [P12].
12. "our demonstration" / "our game system" ("our" 5, "we" 2): "Our demonstration is designed to let participants experience" [P12].
13. "players" (about 22; "gamers" 2, "participant(s)" 2, "Users" 1): "players try to shoot each other" [P8].
14. "experienced" / "competitive" (qualifiers on people): "experienced FPS gamers" [P11]; "competitive FPS players" [P3].
15. "a custom": "A custom FPS game isolates the roles" [P4]; "a custom map" [P6].
16. "typical": "a typical peeker-defender interaction" [P6]; "typical commercial FPS games" [P7].
17. "both" (five times, four as "both ... and"): "from both the peeker’s and defender’s perspectives" [P12].
18. "slight / slightly / a bit / some" (soft sizes): "the defender has a slight advantage" [P11]; "loses some advantage" [P2].
19. "pronounced", "nearly", "about" (sizes in words): "the peeker advantage is pronounced, nearly 30%" [P11].
20. "regardless of" / "The opposite is true when": "regardless of the peeker’s latency" [P11]; "The opposite is true when the peeker is further away" [P2].
## D. Against the reference profiles
- Mean sentence length | matches advisor | about 22.8 words (46 sentences, about 1,047 words, hand count); by section: front 25, system 21, results 19, summary 26.
- Short sentences (share) | matches advisor | 3 to 5 of 46 (about 7-11%) at 10 or 11 words and under, e.g. "Higher defender latencies show the peeker advantage."; 10 of 46 have 30 words or more.
- Paragraph | matches neither | about 87 words and 3.8 sentences (12 paragraphs); [P1], [P7] and [P11] run 157 to 174 words.
- One-sentence paragraphs | matches advisor | 3 of 12 (25%): [P5], [P9], [P10]; tiny sample.
- "we" per 1k words | matches student | 2 uses, about 1.9 per 1k (below both): "We extended", "We designed".
- "our" per 1k words | matches student | 5 uses, about 4.8 per 1k: "our demonstration" three times, "our recently accepted paper", "our game system".
- Past-tense verb share | matches advisor | 3 simple-past verbs in about 80 finite verbs (about 4%): "extended", "designed", "participated".
- Present-tense verb share | matches advisor | nearly every finite verb is present, results included: "Table 1 shows", "the defender has a slight advantage".
- Related work tense | matches advisor | no related work section; the one literature claim is present: "there are few studies measuring its effects".
- Own earlier work | matches neither | first-person possessive, not third person: "our recently accepted paper on this topic [2]".
- Hedges per 1k | matches advisor | about 13 per 1k by hand (may x3, can x2, likely, potentially, in part, some, slight, slightly, a bit, about, nearly).
- Subordinator-initial sentences | matches student | 1 of 46 (2.2%): "Once either avatar is shot,".
- Transition-initial sentences | matches advisor | 3 of 46 (6.5%, above both): "Consequently," once, "For example," twice.
- "since" per 1k | matches advisor | 1 use, about 1.0 per 1k: "since the defender’s precise location is unknown".
- "while" per 1k | matches student | 3 uses, about 2.9 per 1k, all mid-sentence: "while controlling peeker distance", "aiming while moving".
- Citation rate per 1k | matches student | 4 citation marks, about 3.8 per 1k (below both).
- Oxford comma share | matches student | 2 of 2 three-item lists: "one-way latency to the server, and peeker distance".
- Spaced units per 1k | matches advisor | on rate only: one abbreviated unit in the paper, though spaced ("60 ms"); other units are spelled out ("25 meters").
- "ms" / "milliseconds" per 1k | matches advisor | on rate only: "ms" once (about 1.0 per 1k), "milliseconds" never.
- Decimals per 1k | matches advisor | 3 decimals, about 2.9 per 1k, all in one sentence: "-5.4%", "47.5%", "52.5%".
- Headline N | matches advisor | "Twenty-four (24) experienced FPS gamers": number word plus numeral in parentheses, but the noun is not "users".
- Person noun | matches student | "player(s)" about 22 times; "gamers" 2, "participant(s)" 2, "Users" 1.
- Effect sizes | matches advisor | none; the only inferential item is "a 95% confidence interval bound".
- Caption style | matches student | all four captions end with a period ("Latency’s effects on action display times."), though the figure captions are advisor-length noun phrases (6 to 8 words).
- Definition before use | matches student | measure defined inside the table paragraph, in the pointer sentence: "Table 1 shows summary analysis – the delta (difference) in".
- Conclusion future work | matches neither | no future-work sentence; the paper ends on "Doing so can provide an appreciation and understanding".
- Roadmap | matches neither | none; the front block ends on what users do in the demo.
- Method sentence about the design | matches student | past-tense build verbs with "we": "We designed a custom map"; the study enters through its participants: "participated in a user study with our game system".
- Nominalizations per 1k words | matches student | about 38 per 1k by hand (action, distance, demonstration, movement, location, position, interaction, performance).
- Numbers per 100 words | matches neither | about 2.3 digit tokens per 100 words, about 1.1 without figure and player labels; below both.
## E. If a writer with the advisor's habits imitated this paper
1. Would call people "users" throughout; this paper says "players" (about 22 times), "gamers" for the study sample and for experts, and "Users" only once [P4].
2. Would lead sentences with a present-tense "we" ("We assess ..."); this paper has two "we", both past-tense build verbs ("We extended", "We designed"), and otherwise lets the game element, "A test harness" or "Our demonstration" act.
3. Would leave captions as short noun phrases with no final period; all four captions here end in a period, and the table caption adds a full sentence on the encoding.
4. Would define the measure in its own sentence before the table paragraph; here the definition follows the pointer in the same sentence after a spaced en dash, and a worked example ("For example, a -5.4% means") teaches the reading.
5. Would close with "Our future work is to ..."; this paper has no future work and ends on a benefit sentence that opens "Doing so can provide".
6. Would add a present-tense related-work paragraph, more citations and a roadmap sentence; this paper has 4 citation marks, a one-sentence gap ("there are few studies measuring its effects") and one pointer to "our recently accepted paper".
7. Would open sentences with subordinators ("Since ...", "While ..."); here only one sentence does ("Once either avatar is shot,"); "since" and "while" sit mid-sentence, and sentences start with "The" (16 of 46), "For example," or a fronted locator ("From the table,").
8. Would put means and SDs in the prose ("M=3.9, SD=1.1"); this paper leaves the values in Table 1, reads one cell and one condition, and rounds in words ("about 5%", "nearly 30%", "a slight advantage").
## F. Register and word choice
- Academic vocabulary:
  - "arises" (for "comes from"): "A peeker’s advantage arises in part due to" [P1]
  - "wherein" (for "where"): "the FPS network architecture wherein when a player’s client" [P1]
  - "relay ... via" (for "send through"): "must relay their actions via a server" [P1]
  - "thus providing" (for "so it gives"): "thus providing an advantage for the peeker" [P1]
  - "Independently of" (for "apart from"): "Independently of latency, the amount of advantage" [P2]
  - "depends upon" (for "depends on"): "depends upon the relative distance of the peeker" [P2]
  - "protrude" (for "stick out"): "causes more of the peeker’s avatar to protrude" [P2]
  - "prevalence" (for "how common"): "Despite the prevalence of peeker-defender encounters in FPS games" [P3]
  - "yield insights into" (for "tell us"): "may yield insights into how experts" [P3]
  - "accompanies" (for "goes with"): "This demonstration accompanies our recently accepted paper" [P3]
  - "isolates" (for "separates"): "A custom FPS game isolates the roles" [P4]
  - "consists of" (for "is"): "The gameplay consists of 15 second rounds" [P8]
  - "indicates" (for "shows"): "Green shading indicates the defender has an advantage" [P11]
  - "pronounced" (for "large"): "the peeker advantage is pronounced, nearly 30%" [P11]
  - "fundamental to" (for "basic to"): "an encounter between two players fundamental to most FPS games" [P12]
- Nominal style:
  - "the prevalence of peeker-defender encounters in FPS games" [P3]; "general awareness of the peeker’s advantage by competitive FPS players" [P3]
  - "general understanding of player performance during a common tactical operation" [P3]; "the relative distance of the peeker and the defender to the corner" [P2]
  - "the possible starting locations of the peeker and the location of the defender" [P7]; "the delta (difference) in average encounter win percentage" [P11]
  - "The growth and popularity of online games and esports" [P12]; "an appreciation and understanding of latency and FPS gaming" [P12]
- Plain spots:
  - "may take a bit longer" [P11]
  - "players try to shoot each other as many times as possible" [P8]
  - "to make their avatars harder to hit" [P7]
- Verbs: (a) study or authors: extend, design, support, let (experience), isolate, control, assign, add, participate, accompany; (b) data: show, mean, indicate, have (an advantage), be (pronounced, likely due to), win, lose, depend upon, arise, limit.
  - (a) "We extended an open-source FPS game" [P6]; "Our demonstration lets participant experience the peeker’s advantage." [P4]
  - (b) "Table 1 shows summary analysis" [P11]; "Higher defender latencies show the peeker advantage." [P11]
- One-sentence fingerprint:
  - "A custom FPS game isolates the roles of a peeker and defender while controlling peeker distance and network latencies." [P4]
  - "The peeker can counter-strafe – a technique competitive players use when peeking to make their avatars harder to hit." [P7]
  - "Twenty-four (24) experienced FPS gamers participated in a user study with our game system, providing performance data for peekers and defenders." [P11]
  - "For example, for defender latencies of 60 ms, the peeker advantage is pronounced, nearly 30% regardless of the peeker’s latency." [P11]
  - "Doing so can provide an appreciation and understanding of latency and FPS gaming, as well as latency and games research." [P12]
