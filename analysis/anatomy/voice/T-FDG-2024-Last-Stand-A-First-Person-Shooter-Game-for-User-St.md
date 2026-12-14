# Voice: Last Stand - A First Person Shooter Game for User Studies on the Effects of Network Delay on Players (T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St)
tokey_first | 2024 | FDG 2024
## A. Section by section
Sections present: introduction, system, example results, summary. Not in the extracted text: abstract, related work, discussion, limitations, future work. Two-page demo paper of about 1,390 words, 74 sentences and 15 paragraphs (hand counts, rough). About 24 of 74 sentences (32%) open with a fronted phrase (concession, purpose, time, place); the rest open on the subject, 15 of them with "The". The text is lightly edited ("rquirements", "An framework", "from learn from", "the defaults inquires"): treat these as slips, not as style.
### Introduction (P1-P6; heading not extracted, the text sits under "Front")
- Moves in order:
  - P1 Territory: what the genre demands, then delay harms play, where delay comes from, its effect on performance and experience, unfairness, and compensation as the existing remedy; claims are modal ("can") and three end in a bracket citation.
  - P2 Gap in knowledge: "Despite ..., there is more research to be done"; more studies are needed; industry analysis is not shared; "we need studies".
  - P3 Gap in tools: a second "Despite ...," opener; commercial games are black boxes; researchers rebuild games; an existing tool is single-player; bespoke games lack polish.
  - P4 Requirements: six sentences, one requirement each, with "need", "is needed" or "are essential" (architecture, actions and graphics, parameters, per-round framework, logging, opinion prompts).
  - P5 Solution: "To meet these rquirements, we have designed and developed", then a feature tour that answers P4 item by item in the same order.
  - P6 Use and availability: used in a study; "Our experience suggests"; released as open source. No roadmap, no research questions, no contribution list.
- Sentence shapes: openers "First-person shooter (FPS) games demand", "Despite numerous studies of delay", "Despite the prevalence of previous", "Latency researchers need a client-server", "To meet these rquirements, we", "We have used Last Stand". Present tense throughout, no simple past; the contribution verbs are present perfect ("have designed and developed", "have used", "have made"). Subjects in P1-P4 are things and third parties (games, delays, studies, tools, researchers); author "we" begins in P5 (the earlier "we need studies" speaks for the field). P1 puts "can" in 4 of 6 sentences; P4 is built on "need" and passives ("need to be supported", "is needed" twice). About 32 sentences, mean about 21 words, range 8 to 39; P1-P3 sentences are layered (fronted phrase, main clause, trailing -ing clause), P4 sentences carry one requirement each. Ten parentheticals: acronyms "(FPS)", "(QoE)"; examples "(e.g., FPS games)"; defaults "(default 11)"; a name "(time delay)". Only three numerals, all in P5. Citations: three sentence-final bracket groups, all in P1; no cited author is named. A spaced en dash adds an explanation twice in P5; double quotes mark a name or an idiom four times in the paper; hyphenated modifiers are frequent ("split-second", "high-end", "per-round", "well-studied").
- Templates:
  - {Domain} games demand players to {skill 1} and have {skill 2}.
  - Despite {body of prior work} and {deployed practice}, there is more research to be done.
  - {Capability} is needed for {purpose 1} as well as {purpose 2}.
  - To meet these requirements, we have designed and developed {system} – a {type} specifically designed to study {effects}.
  - Also included is a {subsystem} that {does 1}, {does 2}, and {does 3}, facilitating {analysis}.
  - We have used {system} in a study of {topic} and {technique} ({technique name}).
- Quotes:
  - "Despite the prevalence of previous research and commercial games supporting network gameplay, better tools are needed for latency researchers." [P3]
  - "This leads to many researchers “reinventing the wheel” to make new games for their studies." [P3]
  - "Game parameters need to be configurable to support the breadth of FPS game conditions." [P4]
  - "we have made Last Stand available as open source on GitHub" [P6]
### System (2 LAST STAND: 2.1 Demonstration, 2.2 Implementation, 2.3 Configuration; P7-P11)
- Moves in order:
  - P7 Section roadmap: one sentence that names the three subsections in order.
  - P8 Demonstration: walks the video in time order with timestamps (contents, on-screen indicator explained, replication shown, kill and score, combat events, questionnaire, round 2).
  - P9 Implementation: networking library, topology, what is replicated, where hits are detected, what the server controls, how latency is added, who reads the configuration.
  - P10 Configuration, setup: what must be done before experiments, hardware needed, where the files are, the first file and its columns.
  - P11 Configuration, per-round file: rows-to-rounds rule, practice-round rule, shuffle with its reason, host-only read, columns listed, mirrored columns for the client.
- Sentence shapes: openers "The demo starts by showing", "Starting from 0:28, the opponent’s", "At 0:44, the player secures", "The networking of Last Stand", "Hit detection is done on", "Inside the Data/ folder there". Present tense in all 30 sentences (one "will act"); no "we" and no "our" anywhere in the section: the game, the demo, the server, the file and the player act. Passive carries 2.2 and 2.3 (5 of 7 sentences in P9: "is done" twice, "are continuously replicated", "is added", "are read, transferred, and executed"). Mean about 16 words; many 7-11-word declaratives ("There are 8 columns in each row.") beside one 41-word run-on (how latency is added). Three parentheticals: two file names and one "(i.e., ...)" gloss. Numbers: video timestamps as m:ss; digits even for small counts ("2 computers", "1 row", "4 columns") beside spelled "two rounds"; colons introduce the column lists; slash pairs "server/host", "host/server".
- Templates:
  - This section describes {part 1}, {part 2}, and {part 3}.
  - The {subsystem} of {system} is done using {library}.
  - {System} runs in a {configuration}, where one {unit} acts as {role A} and the other is {role B}.
  - {Manipulation} is added to each {action} by {mechanism} (i.e., {plain restatement}).
  - At {timestamp}, the player {does X}, increasing both {measure 1} and {measure 2}.
  - Before each session, the {settings} are shuffled to ensure variability in the experiences of the players.
- Quotes:
  - "This section describes a demonstration video, key implementation details, and configuration options." [P7]
  - "Starting from 0:28, the opponent’s animations are displayed, indicating that animations are replicated across the network." [P8]
  - "Hit detection is done on the client and then replicated over the network." [P9]
  - "The next 4 columns are similar, but for the Client." [P11]
### Example results (3 EXAMPLE RESULTS; P12-P14)
- Moves in order:
  - P12 Framing and disclaimer: results are preliminary, the study is ongoing, the purpose is to illustrate, more analysis is possible.
  - P13 (first two sentences) Method in miniature: sample, round length and weapon; then the range of the manipulated factor.
  - P13 (last three sentences) Figure call-out, axes, meaning of a point and its interval.
  - P14 (first two sentences) Measures defined after the call-out: the score formula, then the rating scale and where it came from.
  - P14 (last sentence) One trend statement for both measures; no value, no test, no follow-up.
- Sentence shapes: openers "This section shows preliminary results", "We had 26 pairs of", "Players had different amounts of", "Figure 1 shows the performance", "Each point is the mean", "From the graph, player performance". Present for the section, the figure and the trend; simple past only for procedure and data source ("We had", "Players had", "was provided"), the only three simple-past finite verbs in the paper. Actors: "This section", "The results", "We", "Players", "Figure 1", "The x-axis", "Each point". Ten sentences, mean about 18 words. Parentheses tuck the exact value after a general word: "short (80 seconds) rounds", "QoE (1-low to 5-high)". "delay" and "latency" alternate as synonyms (about 22 and 21 uses in the paper), in adjacent sentences here.
- Templates:
  - This section shows preliminary results from an ongoing study using {system}.
  - We had {N} pairs of users (so far) play short ({duration}) rounds of {game} using {setup}.
  - Players had different amounts of {factor} added each round, ranging from {min} {unit} to {max} {unit}.
  - Figure {n} shows {measure 1} and {measure 2} versus {factor}.
  - Each point is the mean value of all {people} across the indicated conditions, shown bound by 95% confidence intervals.
  - From the graph, {outcome 1} and {outcome 2} drop as {factor} increases.
- Quotes:
  - "This section shows preliminary results from an ongoing study using Last Stand." [P12]
  - "we note there is far more analysis that could be done." [P12]
  - "Players had different amounts of delay added each round, ranging from 0 ms to 200 ms." [P13]
  - "From the graph, player performance and QoE drop as latency increases." [P14]
### Summary (4 SUMMARY; P15, two sentences)
- Moves in order:
  - Need restated: research on the topic "is needed", with three purposes in a comma list.
  - Contribution restated: "To that end, we have developed" the system, echoing "specifically designed" from P5. No results recap, no limitation, no future work.
- Sentence shapes: openers "Research on delay and FPS", "To that end, we have". Present passive, then present perfect with "we"; 27 and 19 words. A three-item infinitive list with the Oxford comma ("design ..., improve ..., and apply ..."). No numbers, no citations, no parentheses.
- Templates:
  - Research on {topic} is needed to {goal 1}, {goal 2}, and {goal 3}.
  - To that end, we have developed {system}, a customizable {type} specifically designed for {use}.
  - {Research on topic} is needed to {goals}. To that end, we have {built} {system}. (the whole section as a two-sentence pair)
- Quotes:
  - "Research on delay and FPS games is needed to design better games and game systems" [P15]
  - "To that end, we have developed Last Stand a customizable FPS game specifically designed for user studies with delay." [P15]
## B. Results reporting
- Bringing in and reading the figure (one figure, no table), in this order:
  1. Sample and setup in one causative sentence, then the range of the factor.
  2. The figure is the grammatical subject of "shows": "Figure 1 shows the performance of players and QoE versus latency." [P13]
  3. One sentence for the axes (x, left y, right y), with no values.
  4. One sentence for the marks: "Each point is the mean value of all users across the indicated conditions, shown bound by 95% confidence intervals." [P13]
  5. The measures are defined only now (score formula, rating scale), after the call-out.
  6. One trend clause opened by "From the graph," covers both measures; the reader takes the values from the figure.
- Formats for statistics and numbers (each quoted once):
  - Sample as digits with a provisional tag: "26 pairs of users (so far)"
  - Duration in parentheses, unit spelled out: "short (80 seconds) rounds"
  - Range with a spaced unit at both ends: "from 0 ms to 200 ms"
  - Interval named, its values never given: "95% confidence intervals"
  - Scale anchors in parentheses: "QoE (1-low to 5-high)"
  - Scoring rule as digits with units: "1 point, head-shots are 5 points"
  - Defaults in parentheses: "(default 250 rounds per minute)"
  - Outside the results: video timestamps "At 0:44"; small counts as digits "At least 2 computers"; match format "1v1"; symbolic row counts (n rows for n + 1 rounds) [P11]
  - Never used: M, SD, p, F, t, effect sizes, percent change, decimals.
- Tense, person, hedging: present for the figure and the trend, past for what people did; "we" twice ("we note", "We had"). All hedging comes before the data ("preliminary", "ongoing", "are meant to illustrate", "(so far)", "could be done"); the trend itself is flat and unhedged ("drop as latency increases"). Before a number comes a general word or the causative frame; after it comes a unit or a bracketed qualifier.
- Number load: outcome values live only in the figure; prose holds design numbers (sample, duration, range, interval level, scoring, scale). Of the 10 results sentences, 5 carry no numeral and the rest carry 1 to 3. Most number-dense sentence: "For calculating the score, each confirmed hit gives the player 1 point, head-shots are 5 points and each confirmed kill is 10 points." [P14]
## C. Characteristic words
1. need / is needed / are needed (10 uses, the paper's refrain): "Extensive logging is needed for all player actions"
2. Despite + noun phrase, (opens two paragraphs in a row): "Despite numerous studies of delay and games"
3. While + clause, (concession, never time): "While some of these are single-player by design"
4. can (8 uses, the default modal for claims): "can lead to unfair advantages"
5. we have + past participle (4 uses, one for each contribution): "we have designed and developed"
6. specifically designed (in the solution sentence and again in the Summary): "specifically designed for user studies with delay"
7. Moreover, / Lastly, (the only sentence-initial transition adverbs, each closing a list of points): "Lastly, configurable subjective opinion prompts are essential"
8. To that end, / To meet these ..., / In order to (purpose placed first): "To that end, we have developed Last Stand"
9. (e.g., ...) and (i.e., ...) inside parentheses: "(e.g., moving and shooting)"
10. This section describes / shows (section openers): "This section shows preliminary results"
11. Also included is (inversion to add a feature): "Also included is a logging system"
12. comma + -ing clause for a consequence (10 of 74 sentences): "degrading their performance and overall gaming experience"
13. each (about 17 uses): "at the end of each round"
14. players (about 33 uses, the default person noun): "The game equips players with a single-fire rifle"
15. users (5 uses, only for the sample and for studies): "the mean value of all users"
16. researchers / latency researchers (5 uses, the audience): "better tools are needed for latency researchers"
17. preliminary / ongoing / (so far) (provisional markers): "preliminary results from an ongoing study"
18. we note; more ... to be done (in P2 and again in P12): "we note there is far more analysis that could be done"
19. shows (6 uses: section, figure, axes, game): "The x-axis shows latency"
20. a range of / the breadth of (4 uses): "over a range of latencies and game conditions"
## D. Against the reference profiles
- Mean sentence length | matches student | about 18.8 words (about 1,390 words in 74 sentences, hand count); shorter than both profiles, on the student's side
- Short sentences (share) | matches student | 9 of 74 (12%) have 10 words or fewer: "There are 8 columns in each row."
- Paragraph | matches neither | about 93 words and 4.9 sentences per paragraph (15 paragraphs); longer blocks than both
- One-sentence paragraphs | matches neither | 1 of 15 (7%), the section roadmap [P7]
- "we" per 1k words | matches neither | 7 uses, about 5.0 per 1k, above both
- "our" per 1k words | matches neither | 1 use, about 0.7 per 1k, far below both: "Our experience suggests"
- Past-tense verb share | matches advisor | 3 simple-past finite verbs in the whole paper ("We had", "Players had", "was provided")
- Present-tense verb share | matches advisor | nearly every finite verb is present: "The game runs in a peer-to-peer configuration"
- Related work tense | matches advisor | no related-work section; cited background is present with "can": "can make FPS games less enjoyable and unfair [3]"; no "found" or "showed"
- Own earlier work | matches neither | first person, present perfect: "We have used Last Stand in a study of FPS games"
- Hedges per 1k | matches advisor | about 19 hedges (can, might, may, often, some of, rarely, suggests, could, preliminary, so far), roughly 13-14 per 1k; about 12 of them in P1-P3
- Subordinator-initial sentences | matches advisor | 3 of 74 (4%): "While" twice, "If" once; a count too small to weigh
- Transition-initial sentences | matches student | "Moreover," and "Lastly," only, 2 of 74 (2.7%); 4% if "To that end," is counted
- "since" per 1k | matches student | 0 uses; cause goes into a comma + -ing clause
- "while" per 1k | matches neither | 2 uses, about 1.4 per 1k, below both; both are sentence-initial concessions
- Citation rate per 1k | matches neither | 3 bracket groups holding 5 references, all in P1: about 2.2 groups per 1k, below both
- Oxford comma share | matches student | 6 of 7 "and" lists (86%): "sprinting, jumping, aiming, and leaning"; the exception is "5 points and each confirmed kill"
- Spaced units ("25 ms") per 1k | matches student | in form: "0 ms to 200 ms", "80 seconds"; only about 4 unit expressions, so the rate is below both
- "ms" per 1k / "milliseconds" per 1k | matches student | "ms" twice, "milliseconds" never
- Decimals per 1k | matches neither | no decimal anywhere
- Headline N | matches neither | "We had 26 pairs of users (so far)": digits, pairs as the unit, nothing spelled out; the noun "users" is the advisor's
- Person noun | matches student | "player(s)" about 33 times, "user(s)" 5, "participants" 0; the sample alone is "users"
- Caption style | matches student | "Mean Score and QoE versus latency." is a fragment with a final period (its 6 words also fit the advisor's length)
- Definition before use | matches student | score and scale are defined after "Figure 1 shows", inside the figure discussion, not in a sentence before it
- Conclusion future work | matches neither | no future-work sentence; the Summary is two sentences
- Roadmap | matches neither | no paper roadmap; a comma-joined section roadmap instead [P7]
- Method sentence about the design | matches neither | "We had 26 pairs of users (so far) play"; the student's doublet shows up as "we have designed and developed"
- Nominalizations per 1k words | matches advisor | about 65-70 by hand, roughly 47-50 per 1k, driven by "compensation", "configuration", "conditions", "animations"
- Numbers per 100 words | matches neither | about 25 numerals outside citations, roughly 1.8 per 100 words, below both
## E. If a writer with the advisor's habits imitated this paper
1. They would call the people "users" throughout; this paper says "players" about 33 times and keeps "users" for the study sample ("26 pairs of users").
2. They would write the sample as "Thirty-three (33) users"; this paper uses digits, counts pairs, and adds a provisional tag: "We had 26 pairs of users (so far)".
3. They would give causes with "since" and open more sentences with a subordinator; this paper never uses "since" and hangs the consequence on a comma + -ing clause ("limiting the ability of researchers"), in 10 of 74 sentences.
4. They would define each measure in its own sentence before the figure paragraph; this paper calls the figure first, reads axes and points, and only then defines the score and the rating scale.
5. They would end the introduction with a roadmap and the conclusion with "Our future work is to ..."; this paper ends the introduction on availability (open source on GitHub) and the Summary on the artifact, with no future work.
6. They would leave the caption without a final period and drop about a third of serial commas; here the caption ends with a period ("Mean Score and QoE versus latency.") and 6 of 7 lists keep the Oxford comma.
7. They would lean on "our" (about 4 per 1k) and present-tense "we assess"; this paper uses "our" once and puts every contribution in present perfect: "we have designed and developed", "We have used", "we have made".
8. They would put means and "M=, SD=" values in the prose; this paper puts no outcome value in prose and reads the whole figure in one flat clause: "player performance and QoE drop as latency increases".
## F. Register and word choice
- Academic vocabulary (formal word, plainer word, quote):
  1. mitigate (reduce): "can mitigate some of the adverse effects"
  2. adverse (bad): "the adverse effects of network delay on gaming"
  3. disseminated (shared): "their analysis is rarely disseminated to the broader public"
  4. obfuscate (hide): "Study of commercial games obfuscate latencies effects"
  5. opaque (closed): "opaque (“black box”) implementations"
  6. prevalence (amount): "Despite the prevalence of previous research and commercial games"
  7. bespoke (custom-made): "most bespoke games lack high-end graphics and animations"
  8. proximity (closeness): "often due to their geographic proximity to the server"
  9. degrading (worsening): "degrading their performance and overall gaming experience"
  10. facilitating (allowing): "facilitating detailed analysis of player performance"
  11. inquires (asks): "the defaults inquires about perceived lag and acceptability"
  12. propagated (sent): "the settings are propagated to the client"
  13. consecutive (back-to-back): "two consecutive qualitative questions at 1:22"
  14. beneficial (useful): "it can be beneficial for other researchers, too"
  15. numerous (many): "Despite numerous studies of delay and games"
- Nominal style (verbatim): "wide-spread deployment of latency compensation techniques"; "the broad range of player-game interactions and in-game conditions"; "the prevalence of previous research"; "limiting the ability of researchers"; "differences in network delays among players"; "detailed analysis of player performance under different latency conditions"; "variability in the experiences of the players"; "the configuration for both of the players’ delay settings". Bare noun stacks are also common: "configurable subjective opinion prompts", "host adaptive time delay increase rate".
- Plain spots:
  1. "This leads to many researchers “reinventing the wheel” to make new games for their studies." [P3]
  2. "We had 26 pairs of users (so far) play short (80 seconds) rounds" [P13]
  3. "The next 4 columns are similar, but for the Client." [P11]
- Verbs: (a) what the study or authors do: need, design, develop, use, make (available), have (users play), note, describe, add, log. (b) what the data show: show, be (the mean value), drop, increase, illustrate, suggest, come from, provide, indicate, bound. Most typical:
  - "we have designed and developed “Last Stand”" [P5]
  - "We have used Last Stand in a study of FPS games" [P6]
  - "Figure 1 shows the performance of players and QoE versus latency." [P13]
  - "player performance and QoE drop as latency increases." [P14]
- One-sentence fingerprint:
  1. "Despite the prevalence of previous research and commercial games supporting network gameplay, better tools are needed for latency researchers." [P3]
  2. "We had 26 pairs of users (so far) play short (80 seconds) rounds of Last Stand using a weapon with the default settings." [P13]
  3. "Each point is the mean value of all users across the indicated conditions, shown bound by 95% confidence intervals." [P13]
  4. "From the graph, player performance and QoE drop as latency increases." [P14]
  5. "To that end, we have developed Last Stand a customizable FPS game specifically designed for user studies with delay." [P15]
