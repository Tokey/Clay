# Anatomy: Demonstration of Network Latency and the Peeker's Advantage in First-person Shooter Games (T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s-)

## 1. Study type and thinking process
- Study type: tool/demo (2-page FDG '24 demonstration paper) combined with a one-table summary of the user study from the companion full paper ("This demonstration accompanies our recently accepted paper on this topic [2]." [P3]; companion = corpus doc T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag).
  - Source check (PDF verified): ACM two-column, 12 paragraphs, 3 figures, 1 table, 1 footnote, 4 references. The heading "1 INTRODUCTION" exists (the extractor labelled it "Front"). There is NO abstract, CCS concepts or keywords block. The author block has two affiliations (5 WPI + 3 NVIDIA co-authors).
- Research questions / goals:
  - No RQs, hypotheses or contribution list are stated anywhere.
  - Goal (verbatim): "Our demonstration lets participant experience the peeker’s advantage." [P4]
  - Goal (verbatim): "Our demonstration is designed to let participants experience the FPS peeker’s advantage" [P12]
  - Inferred: let visitors feel, from both roles, how unequal client-server latency (and peeker distance) shifts who wins a corner encounter, and advertise the full paper.
- Motivation chain:
  - Context: FPS games "are among the most popular genres"; peeking "is part of the core FPS gameplay" [P1].
  - Problem/mechanism: the advantage "arises in part due to the FPS network architecture", narrated hop by hop on the Figure 1 timeline [P1].
  - Complication: "Independently of latency", corner geometry (relative distance to the corner) changes who is seen first [P2].
  - Gap: despite prevalence and player awareness (gaming-press citation [1]), "there are few studies measuring its effects" [P3].
  - Why it matters: confirms understanding of "a common tactical operation" and "may yield insights into how experts ... use computer interfaces" [P3].
  - This paper: a custom FPS game that "isolates the roles of a peeker and defender while controlling peeker distance and network latencies" [P4].
  - Key findings (imported from [2]): no-latency baseline slightly favors the defender (-5.4% ± 2.7%); at 60 ms defender latency "the peeker advantage is pronounced, nearly 30%" [P11].
  - Implication: "an appreciation and understanding of latency and FPS gaming, as well as latency and games research" [P12].
- Design decisions with their stated justification (decision | reason given | short quote):
  - Build on open-source FPSci and add networking | none beyond enabling multiplayer | "We extended an open-source FPS game – FirstPersonScience (FPSci)1 [3] – to support multi-player networking"
  - Authoritative server + client self-prediction | mirrors the Figure 1 architecture; cites lab survey [4] (implicit) | "with an authoritative server and self-prediction [4] on the clients, as in Figure 1."
  - Custom two-player map, stationary defender facing the corner | isolate the canonical encounter | "supports two players in a typical peeker-defender interaction"
  - Defender always 25 m from the corner, respawn jittered | unpredictability | "slightly randomized so as to not be predictable each encounter"
  - Defender cannot move but can aim | role isolation (implicit) | "The defender’s positional movement is disabled, but they can look around (aim) freely."
  - Peeker movement bounded | reach a firing spot but no closer | "so as to be able to get into position to see and shoot the defender but not approach closer."
  - Fixed peeker speed, jumping disabled | commercial-game realism | "similar to that of avatars in typical commercial FPS games"
  - Counter-strafing allowed | competitive realism | "a technique competitive players use when peeking to make their avatars harder to hit."
  - One-shot kill, unlimited ammo, 2 shots/s | none given | "one-shot-kill with unlimited ammo and a fire rate of 2 shots per second."
  - 15 s rounds won on hits; match won on rounds | none given | "The player that scores more hits in each 15 second-round wins that round."
  - Latency = fixed delay on outgoing client packets | none given (mechanism only) | "delaying outgoing packets in the game client by a fixed amount before sending."
  - Harness sets every IV per round; demo visitors randomly assigned | control; let visitors try every condition | "repeating to get experiences in both roles and for different latencies."
- User study (only summarized; protocol deferred to [2]):
  - IVs (verbatim): "role (peeker vs. defender), latency for each client-server connection, and peeker distance from the corner" [P10].
  - Levels shown: defender latency 0, 30, 60 ms (Table 1). Peeker distances are drawn as P1/P2/P3 in Figure 3 with no values given. The defender is fixed at "25 meters".
  - DVs: performance only: encounter win-percentage delta (peeker minus defender) with 95% CI. No QoE measure and no questionnaire.
  - Within/between: implied within (each player repeats "in both roles"). Counterbalancing is not stated here (the companion paper shuffles 54 rounds).
  - N: "Twenty-four (24) experienced FPS gamers" [P11]. Recruitment, compensation, session length, hardware, scales, practice rounds and exclusions are not reported.
- Analysis actually performed: descriptives only (mean delta ± 95% CI per defender latency, in one shaded table); no tests, no plots. Order inside [P11]: N -> table + metric definition -> worked example -> meaning of ± -> shading legend -> baseline cell + hedged cause -> trend -> extreme case (60 ms).
- Thinking process for a demo: condense the full paper. [P2], [P3], the Figure 1 sentence, the counter-strafe sentence and the [P11] walkthrough are near-verbatim reuse of the companion text. The Summary adapts the companion's conclusion opener. The 3x3 results table was cut to 1x3, but the wording was not re-edited ("top left corner", "regardless of the peeker’s latency"), and the colour legend got inverted (see Sec. 4).
- Figure plan (what goes where): mechanism diagram in the Intro -> what each player sees (screenshots) -> annotated map layout -> one results table in Example Results. No data charts.
- How claims are scoped, generalized and hedged: the mechanism holds "in part"; the gap is "few studies"; the value "can not only ... but may"; the cause is "likely due to ... may take a bit longer"; magnitudes are rounded ("about 5%", "nearly 30%") and graded ("slight", "pronounced"). The only generalization is in the Summary ("fundamental to most FPS games"). No limitation or validity caveat appears anywhere.

## 2. Section-by-section move map
### 0 Front matter - title and authors only (no abstract)
- The title pattern "Demonstration of {X} and the {Y} in {Genre} Games" echoes companion [2], "The Effects of Network Latency on the Peeker's Advantage in First-person Shooter Games". "First-person" is hyphenated with a lowercase p. The ACM Reference Format block keeps the template placeholder DOI "XXXXXXX.XXXXXXX".
### 1 Introduction (extracted as "Front") - context, mechanism via timeline figure, second factor, gap, companion link, demo summary
[P1] Context + mechanism walk-through: genre popularity -> core action -> network cause -> hop-by-hop narration of Fig. 1 -> payoff for the peeker | template: "{Genre} ({ABBR}) games are among the most popular genres of computer games. {Core action} is part of the core {ABBR} gameplay. A {phenomenon} arises in part due to the {ABBR} network architecture ... Consider the example in Figure {n} showing {diagram}, with time progressing top to bottom. {Actor}'s action ... is sent to the server and then, after processing, to {client 2} where {result}. The latencies between {A} and {B} limit how soon {X}, thus providing an advantage for {role}."
[P2] Second causal factor: geometry, with consequence chain and mirror case | template: "Independently of {factor 1}, the amount of {effect} depends upon {factor 2}. The {role} loses some advantage when {condition}, as {mechanism}. Consequently, {result} and, in fact, {stronger result}. The opposite is true when {inverse condition}, where {inverse result}."
[P3] Gap + two-part value + companion-paper link | template: "Despite the prevalence of {X} in {genre} games and general awareness of {Y} by {community} (e.g., [n]), there are few studies measuring its effects. Doing so can not only confirm {understanding}, but may yield insights into {broader HCI question}. This demonstration accompanies our recently accepted paper on this topic [n]."
[P4] Demo summary (the abstract-equivalent) | template: "Our demonstration lets {audience} experience {phenomenon}. A custom {genre} game isolates {roles} while controlling {IV1} and {IV2}. Users are randomly assigned {condition list}, and then compete for {unit}, repeating to get experiences in {all roles/levels}."
### 2 Demonstration Description - video, platform, map, rules, latency injection, test harness (no subsections)
[P5] Video pointer, one sentence | template: "A video of the gameplay for {roles} captured via {capture method} is at: {URL}."
[P6] Platform + extension + map concept + player-view figure | template: "We extended an open-source {genre} game – {Full Name} ({Abbr})^fn [n] – to support {capability} with {architecture} [n] on the clients, as in Figure {n}. We designed a custom map that supports {setup}: {role A} is {state} and faces {landmark} which {role B} approaches and {action}. The {view} on both the {A}'s screen and the {B}'s screen is shown in Figure {n}."
[P7] Map-overview figure + per-role constraints, each with its mechanism and purpose | template: "The overview in Figure {n} presents {view}, indicating {elements}. The {role} is always {v} meters from {landmark} with {randomization} so as to {purpose}. The {role}'s {capability} is disabled, but they can {capability} freely. ... The {role} can {technique} – a technique competitive players use when {situation} to {purpose}. The weapon ... {damage rule} with {ammo rule} and a fire rate of {n} shots per second."
[P8] Rules and scoring hierarchy (encounter -> round -> match) | template: "Once {event}, {reset}. The gameplay consists of {n} second rounds where {goal}. The player that {criterion} in each {n} second-round wins that round. At the end of the session, the player that wins more rounds, wins the match."
[P9] Latency injection, single-sentence paragraph | template: "Network latency is added to the system by delaying {packets} in the {component} by a fixed amount before sending."
[P10] IV control, single sentence with a colon list | template: "A test harness controls all the independent variables for each round: {IV1} ({a} vs. {b}), {IV2}, and {IV3}."
### 3 Example Results - one-paragraph walkthrough of one table imported from the companion study
[P11] Participants -> metric definition -> worked example -> CI -> shading -> baseline + cause -> trend -> extreme case | template: "{Number word} ({digits}) experienced {genre} gamers participated in a user study with our game system, providing {data}. Table {n} shows summary analysis – the delta (difference) in {metric} calculated as {A} minus {B}. For example, a {v}% means {plain reading} (i.e., {raw split}). The ± after each is a 95% confidence interval bound. {Colour} shading indicates {meaning} ... From the table, with {baseline} ({cell position}), {observation}. This {effect} is likely due to {cause}. Higher {IV} show {effect}. For example, for {IV} of {level} ms, the {effect} is pronounced, nearly {v}% regardless of {other IV}."
### 4 Summary - restate opportunity, demo purpose, mechanism, value (no numbers, no future work)
[P12] Field-growth opener -> demo purpose with dash gloss -> mechanism -> value | template: "The growth and popularity of {broad domain} in general, and {genre} specifically, provides an opportunity to demonstrate {X}. Our demonstration is designed to let participants experience {phenomenon} where {definition} – {significance claim}. The {effect} comes with {cause} and our demonstration lets the players experience this from both {perspectives}. Doing so can provide an appreciation and understanding of {A}, as well as {B}."
### (unnumbered) References - 4 entries
- The style is biblatex-like, not ACM-Reference-Format: quoted titles, "In: Proceedings of ...", "Accessed: November 22, 2023. Mar. 2021."
- [1] is a gaming-news web article (the "e.g." support for player awareness). [2] is the companion paper (self-citation, first author "et al."). [3] is the FPSci tool talk by the NVIDIA co-authors. [4] is the lab's latency-compensation survey. The FPSci GitHub URL sits in footnote 1.

## 3. Signature phrasing
### section openers
- [P1] "First-person shooter (FPS) games are among the most popular genres of computer games."
- [P5] "A video of the gameplay for a peeker and defender captured via two Twitch feeds live streaming is at:" (followed by a bare YouTube URL)
- [P11] "Twenty-four (24) experienced FPS gamers participated in a user study with our game system, providing performance data for peekers and defenders."
- [P12] "The growth and popularity of online games and esports in general, and FPS games specifically, provides an opportunity to demonstrate FPS player interactions"
### paragraph openers
- [P2] "Independently of latency, the amount of advantage a peeker may have depends upon the relative distance of the peeker and the defender to the corner."
- [P3] "Despite the prevalence of peeker-defender encounters in FPS games"
- [P4] "Our demonstration lets participant experience the peeker’s advantage." [sic: "participants"]
- [P6] "We extended an open-source FPS game – FirstPersonScience (FPSci)1 [3] – to support multi-player networking" (the "1" is a footnote mark)
- [P8] "Once either avatar is shot, both respawn to their starting locations."
### transitions
- [P1] "and then, after processing, to client 2 where the new world is rendered for player 2."
- [P1] "thus providing an advantage for the peeker (player 1) moving to take a corner from a stationary defender."
- [P2] "Consequently, the peeker can see less of the defender’s avatar"
- [P2] "The opposite is true when the peeker is further away from the corner than the defender"
- [P2] "where the peeker has both an earlier and larger target than the defender."
- [P3] "Doing so can not only confirm general understanding of player performance during a common tactical operation"
### introducing figures/tables
- [P1] "Consider the example in Figure 1 showing an event timeline for a network game with two clients and a server"
- [P1] "with time progressing top to bottom."
- [P6] "with an authoritative server and self-prediction [4] on the clients, as in Figure 1."
- [P6] "The avatar view on both the Peeker’s screen and the Defender’s screen is shown in Figure 2."
- [P7] "The overview in Figure 3 presents a top-down perspective of the map, indicating the possible starting locations of the peeker"
- [P11] "Table 1 shows summary analysis – the delta (difference) in average encounter win percentage"
### reporting results and numbers
- [P11] "calculated as the peeker’s win percentage minus the defender’s win percentage."
- [P11] "For example, a -5.4% means the peeker wins the encounter about 5% less often than the defender"
- [P11] "(i.e., 47.5% peeker win, 52.5% defender win)"
- [P11] "From the table, with no latency for either player (top left corner), the defender has a slight advantage."
- [P11] "Higher defender latencies show the peeker advantage."
- [P11] "For example, for defender latencies of 60 ms, the peeker advantage is pronounced, nearly 30% regardless of the peeker’s latency."
### statistical reporting
- [P11] "The ± after each is a 95% confidence interval bound."
- [P11] "Green shading indicates the defender has an advantage and red shading indicates the peeker has an advantage." (contradicts the rendered table; see Sec. 4)
- [Table 1] "-5.4% ± 2.7%" | "3.4% ± 2.8%" | "30.8% ± 2.7%"
- (No test statistic, p-value or effect size appears anywhere.)
### describing the game/system
- [P1] "Peeking around a corner and moving to attack a stationary defender is part of the core FPS gameplay."
- [P1] "Player 1’s action to move their avatar on client 1 is sent to the server"
- [P1] "The latencies between clients and server limit how soon player 2 sees actions taken by player 1"
- [P2] "as the geometry causes more of the peeker’s avatar to protrude and become visible to the defender."
- [P6] "We designed a custom map that supports two players in a typical peeker-defender interaction:"
- [P6] "the defending player is stationary and faces the corner which the peeking player approaches and rounds for a firefight."
- [P7] "The defender is always 25 meters from the corner with the respawn position slightly randomized so as to not be predictable each encounter."
- [P7] "The defender’s positional movement is disabled, but they can look around (aim) freely."
- [P7] "The peeker has a movement bound from the corner that is restricted to a fixed distance"
- [P7] "so as to be able to get into position to see and shoot the defender but not approach closer."
- [P7] "The peeker’s movement speed is fixed at a rate similar to that of avatars in typical commercial FPS games and jumping is disabled."
- [P7] "The peeker can counter-strafe – a technique competitive players use when peeking to make their avatars harder to hit."
- [P7] "The weapon used by both peeker and defender one-shot-kill with unlimited ammo and a fire rate of 2 shots per second." [sic: no verb]
- [P8] "The gameplay consists of 15 second rounds where players try to shoot each other as many times as possible."
- [P8] "The player that scores more hits in each 15 second-round wins that round."
- [P8] "At the end of the session, the player that wins more rounds, wins the match."
### describing procedure/participants/hardware
- [P4] "Users are randomly assigned a role (peeker or defender), one-way latency to the server, and peeker distance from the corner"
- [P4] "and then compete for a short game round, repeating to get experiences in both roles and for different latencies."
- [P9] "Network latency is added to the system by delaying outgoing packets in the game client by a fixed amount before sending."
- [P10] "A test harness controls all the independent variables for each round: role (peeker vs. defender), latency for each client-server connection"
- (Participants appear only in the [P11] opener above. Hardware is never described.)
### citing prior work
- [P3] "general awareness of the peeker’s advantage by competitive FPS players (e.g., [1]), there are few studies measuring its effects."
- [P3] "This demonstration accompanies our recently accepted paper on this topic [2]."
- Pattern: citations ride on the cited noun ("FirstPersonScience (FPSci)1 [3]", "self-prediction [4]") or on "e.g.". The paper never uses "X et al. [N] found" or "We [N] showed".
### hedging/limiting
- [P1] "A peeker’s advantage arises in part due to the FPS network architecture"
- [P2] "The peeker loses some advantage when the defender’s avatar is further from the corner than the peeker’s"
- [P2] "in fact, the defender can see and potentially shoot the peeker before even being seen."
- [P3] "but may yield insights into how experts (e.g., competitive FPS gamers) use computer interfaces."
- [P11] "This advantage is likely due to aiming by the peeker that may take a bit longer since the defender’s precise location is unknown"
- [P11] "and aiming while moving is harder than aiming while stationary."
### limitations
- None: the paper contains no limitation sentence of any kind.
### future work
- None: no future-work sentence (the Summary ends on value, not next steps).
### conclusion closers
- [P12] "Our demonstration is designed to let participants experience the FPS peeker’s advantage"
- [P12] "where the peeking player attacks the defending player around a corner – an encounter between two players fundamental to most FPS games."
- [P12] "The advantage comes with differences in peeker and defender latencies"
- [P12] "our demonstration lets the players experience this from both the peeker’s and defender’s perspectives."
- [P12] "Doing so can provide an appreciation and understanding of latency and FPS gaming, as well as latency and games research."
### abstract sentences
- None: the paper has no abstract (checked in the PDF). The abstract-like summary is [P4], e.g.:
- [P4] "A custom FPS game isolates the roles of a peeker and defender while controlling peeker distance and network latencies."

## 4. Figures and tables
- Figure 1 | 1 Introduction (p.1, top of right column, directly under the author block) | event-timeline (sequence) diagram: vertical time lines "Client 1", "Server", "Client 2"; stacked "Display" panels with blue/green circle avatars; dotted message boxes "Message: Player 1 move" on diagonal arrows; blue callout arrows "Player 1 moves avatar" and "Player 2 can see move"; a "Time" arrow pointing down | "Latency’s effects on action display times." = 6-word title-like noun phrase, sentence case, final period, below the figure | "Consider the example in Figure 1 showing an event timeline for a network game with two clients and a server" (then narrated hop by hop; cited again in [P6] "as in Figure 1") | after the first reference: same page, top of the next column.
- Figure 2 | 2 Demonstration Description (p.2, top of left column) | composite of three in-engine screenshots: top = overhead render with cyan "Peeker" and pink "Defender" circles and a dotted sight line grazing an orange wall corner; bottom-left "Defender’s View" and bottom-right "Peeker’s View" first-person shots; labels in bold colored text drawn inside the image | "Avatars from Peeker and Defender points of view." = 8-word fragment, role names capitalized, final period | "The avatar view on both the Peeker’s screen and the Defender’s screen is shown in Figure 2." (passive, closes [P6]) | after the first reference: top of the next page.
- Figure 3 | 2 Demonstration Description (p.2, left column, below [P10], just above the "3 EXAMPLE RESULTS" heading) | annotated top-down in-engine screenshot (low resolution) with hand-overlaid colored labels "P1", "P2", "P3" (peeker start points), yellow lines labelled "Peeker distances" and a red line labelled "Defender distance" | "Top-Down view of the map and player positions." = 8-word fragment, irregular capital "Top-Down", final period | "The overview in Figure 3 presents a top-down perspective of the map, indicating the possible starting locations of the peeker and the location of the defender." (the figure is the grammatical subject; opens [P7]) | after the first reference: next page, about one column later.
- Table 1 | 3 Example Results (p.2, top of right column) | 1x3 numeric table with booktabs rules; column spanner "Defender" over "0 ms | 30 ms | 60 ms"; single row stub "Peeker" (its peeker latency is not stated); cells "mean% ± CI%"; xcolor cell shading scaled by magnitude (pixel colors match red!6 for -5.4%, green!3 for 3.4%, green!60 for 30.8%) | caption ABOVE the table in two parts, title fragment + explanatory sentence, both ending in periods: "Win percentage difference for peeker and defender. Values and shading indicates the strength of the peeker advantage." | "Table 1 shows summary analysis – the delta (difference) in average encounter win percentage" | after the first reference: [P11] starts at the bottom of the left column; the table tops the right column.
- Conventions: figure captions sit below the figure and the table caption above (ACM). Every float is cited before or on its page and is narrated in prose, not just pointed to. No subfigure letters, axes or legends: all labels are drawn inside the images.
- Defect (do NOT imitate): the text says "Green shading indicates the defender has an advantage and red shading indicates the peeker has an advantage". The rendered cells show the reverse (defender's -5.4% is red, peeker's 30.8% is green). The companion paper reads "Red shading indicates the defender has an advantage and green shading indicates the peeker has an advantage".
- Defect (do NOT imitate): "(top left corner)" and "regardless of the peeker’s latency" describe the companion's 3x3 table, not this one-row table.

## 5. Numbers, units and statistics conventions
- Latency is written as digits + space + "ms": "defender latencies of 60 ms" [P11]; table columns "0 ms", "30 ms", "60 ms".
- Distance unit is spelled out: "25 meters" [P7] (never "25 m").
- Duration: "15 second rounds" [P8] (unhyphenated compound) vs "15 second-round" [P8] (misplaced hyphen): inconsistent. The rate is spelled out: "2 shots per second" [P7] (not "shots/s").
- Percentages use digits with "%" closed up and one decimal in data: "-5.4%", "30.8%", "47.5% peeker win, 52.5% defender win". Prose rounds with approximators: "about 5% less often", "nearly 30%".
- Negative values take an ASCII hyphen ("a -5.4% means"), not a typeset minus.
- CI format: "{mean}% ± {half-width}%" with spaces around ± and % on both numbers: "-5.4% ± 2.7%", "3.4% ± 2.8%", "30.8% ± 2.7%". The prose explains it once: "The ± after each is a 95% confidence interval bound."
- Means are not labelled M and no SDs are given. The statistic is named in words: "average encounter win percentage".
- A difference metric gets a parenthetical gloss and an explicit subtraction: "the delta (difference) in average encounter win percentage calculated as the peeker’s win percentage minus the defender’s win percentage."
- The worked example converts the delta into raw rates: "(i.e., 47.5% peeker win, 52.5% defender win)". That split gives -5.0, not -5.4, so it is only loosely consistent ("about 5%").
- Sample size: "Twenty-four (24) experienced FPS gamers", a number word + digits in parentheses at sentence start.
- Small integers in the system description are digits: "25 meters", "15 second", "2 shots".
- Entities are numbered "client 1", "player 2", "Player 1’s" (capital only at sentence start). Optional plurals use "client(s)" and "player(s)".
- No inferential reporting at all: no F/t/chi-square, no p, no alpha, no effect size, and "significant" never appears. Magnitude is conveyed by "a slight advantage" and "pronounced".
- Abbreviations are defined once, then used bare: "First-person shooter (FPS)", "FirstPersonScience (FPSci)". Latin abbreviations sit inside parentheses with a comma: "(e.g., [1])", "(e.g., competitive FPS gamers)", "(i.e., 47.5% peeker win ...)". "vs." takes a period: "(peeker vs. defender)".

## 6. Notable absences (things this paper never does)
- No abstract, CCS concepts or keywords; [P4] is the only summary.
- No related-work section. Only 4 references, and never "X et al. [N] found" or "We [N] showed".
- No RQs, hypotheses, contribution bullets or roadmap paragraph ("The rest of this paper is organized ...").
- Never "this paper" or "we present": self-reference is "This demonstration" or "Our demonstration". "We" occurs only twice ([P6] "We extended", "We designed").
- No inferential statistics, p-values, effect sizes, SD/SE or the word "significant".
- No data charts (bar, line, CDF, box); results are a single shaded table.
- No participant demographics, recruitment, compensation, consent/IRB, hardware (monitor, refresh rate, mouse), session length, practice rounds, questionnaire or QoE items.
- No limitations, threats to validity, future work or acknowledgments.
- No demo logistics (booth space, number of PCs, time per visitor), despite being a demo paper.
- No subsections, bold run-in headings, bullet lists or equations in the body.
- Source slips that must NOT be imitated:
  - "lets participant experience" [P4]
  - "wherein when a player’s client must relay" [P1]
  - "one-shot-kill" used as a verb [P7]
  - "Values and shading indicates" (Table 1 caption)
  - the inverted colour legend [P11]
  - the placeholder DOI "XXXXXXX.XXXXXXX"

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Open the Introduction with the popularity sentence that defines the abbreviation: "First-person shooter (FPS) games are among the most popular genres of computer games." Then name the core mechanic with "{Action} is part of the core FPS gameplay."
2. Explain a network effect in paragraph 1 by narrating a client-server-client timeline figure ("Consider the example in Figure 1 showing an event timeline ..., with time progressing top to bottom"). Then trace one action hop by hop ("is sent to the server and then, after processing, to client 2").
3. Write the gap as "Despite the prevalence of {X} ... (e.g., [n]), there are few studies measuring its effects." followed by "Doing so can not only confirm {...}, but may yield insights into {...}". A gaming-press article is acceptable as the "e.g." citation.
4. In a demo, call the work only "This demonstration" or "Our demonstration", never "this paper". Tie it to the full paper in one sentence ("This demonstration accompanies our recently accepted paper on this topic [n].") and state the purpose as "Our demonstration lets {audience} experience {phenomenon}."
5. Use exactly four uppercase numbered sections, 1 INTRODUCTION, 2 DEMONSTRATION DESCRIPTION, 3 EXAMPLE RESULTS and 4 SUMMARY, with no subsections and no abstract. Section 2's first sentence is "A video of the gameplay for {roles} captured via {method} is at: {URL}."
6. Introduce the platform as "We extended an open-source {genre} game – {Full Name} ({Abbr}) [n] – to support {capability}", with spaced en dashes around the name + citation and the repository URL in a footnote attached to the name.
7. Write each design constraint as a flat present-tense declarative with a purpose clause ("so as to not be predictable each encounter") or a release clause ("is disabled, but they can look around (aim) freely"). Gloss jargon with a spaced en dash ("counter-strafe – a technique competitive players use when peeking ...").
8. Report the sample as a number word + digits in parentheses at the start of the results section: "Twenty-four (24) experienced FPS gamers participated in a user study with our game system, providing performance data for ...".
9. Walk through a results table in this fixed order: definition ("the delta (difference) in ... calculated as {A} minus {B}") -> "For example, a {v}% means ... (i.e., ...)" -> "The ± after each is a 95% confidence interval bound." -> shading legend -> baseline cell -> "likely due to" explanation -> trend -> "For example, for ... of 60 ms, ... is pronounced, nearly {v}%". Check the legend colours and cell positions against the rendered table.
10. Format numbers as "{x.x}% ± {y.y}%" (one decimal, spaces around ±), "60 ms" with a space, and "25 meters" and "2 shots per second" spelled out. Round in prose with "about"/"nearly". A demo has no p-values and never uses "significant".
11. Captions are short title-like noun-phrase fragments in sentence case ending with a period ("Latency’s effects on action display times."), placed below figures. A table caption goes above the table and may add one encoding sentence ("Values and shading indicate ...", correcting the source's "indicates").
12. Write the Summary as one paragraph with no numbers. Open it with "The growth and popularity of {X} in general, and {Y} specifically, provides an opportunity to demonstrate {...}." Restate the purpose with a dash gloss ("– an encounter between two players fundamental to most FPS games") and close with "Doing so can provide an appreciation and understanding of {A}, as well as {B}."
