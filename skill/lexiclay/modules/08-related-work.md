# Module 08: Related Work

Purpose: tell an agent how to group prior work into subsections, build each paragraph, cite each study, and end the section with a positioning move.
Scope: the Related Work section only. Section order and budgets are in module 05; sentence style and number formats are in module 06; verbatim phrases are in module 07.
Evidence: 8 student related-work sections (6 full-paper, 1 demo-length, 1 thesis chapter) and 5 advisor sections, all in the bundle. Counts below refer to those.

## Contents

1. Section signpost and grouping
2. Paragraph anatomy
3. Sentence anatomy for one study
4. Citing own-lab work
5. Contrast, gap and positioning moves
6. Citation mechanics
7. Bibliography discipline for an agent
8. Student vs. advisor differences
9. Section templates by study type
10. Checklist

---

## 1. Section signpost and grouping

### 1.1 The signpost sentence

Every student related-work section in the bundle that has subsections opens with one sentence that counts the areas and names them. 7 of 7 such sections do this; the one exception is the thesis, which uses a Background chapter and a Related Work chapter without a signpost sentence.

Write exactly one signpost sentence, first thing under the heading, with no preceding text:

- Template (student): `This section summarizes studies related to our work in {three} areas: {A}, {B}, and {C}.`
- Template (student, with section numbers): `This section summarizes studies related to our work in three areas: {A} (Section 2.1), {B} (Section 2.2), and {C} (Section 2.3).`
- Template (student, variant verb): `This section describes related work in three areas: {A}, {B}, and {C}.`
- Template (advisor): `This section describes related work in two main areas: {A} (Section 2.1) and {B} (Section 2.2).`
- Template (advisor, tool paper): `This section presents related work on {A} (Section II-A) and {B} (Section II-B).`

Real openers:

- "This section summarizes studies related to our work in three main areas: latency and games, latency compensation, and player actions with latency." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)
- "This section describes related work in three areas: frame rates and games, frametime variation and games, and navigation-based tasks in games." (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)
- "This section presents related work on studies of human reaction times (Section II-A) and online tools for measuring reaction times (Section II-B)." (C-Conf-2025_reflex-qomex-25)

Rules:

1. Verb: "summarizes" (4 of 7 student signposts) or "describes" (3 of 7). Subject is always "This section". Do not write `In this section we review` or `We now turn to`.
2. The number word ("two", "three") appears in 7 of 7 and must equal the number of subsections that follow. Use "main" optionally ("three main areas"; 3 of 7).
3. List the areas in the same order as the subsections. Join with commas and a final "and" (serial comma used).
4. Add "(Section 2.1)" pointers only when the venue style uses numbered subsections and the section has at least 3 areas (1 student paper, 2 advisor papers). Default for the student: no pointers.
5. The area names in the signpost are lowercase noun phrases; the subsection headings capitalize them (see 1.3).

### 1.2 How many areas

| Count of areas | Student papers | Advisor papers | When to use |
|---|---|---|---|
| 0 (no subsections) | 1 (short NOSSDAV-style paper uses run-in labels, see 1.4) | 1 (Twitch measurement paper: 4 paragraphs, no signpost) | page limit under 6 pages, or the topic is one strand |
| 2 | 1 | 2 | the paper bridges two literatures (for example video frame rate and game frame rate) |
| 3 | 5 | 0 | default for a user-study paper |
| 4 or more lettered | 0 | 1 (model lineage, A to D) | a modeling paper where each subsection builds on the last |

Default (student): three areas. In 5 of 7 sectioned student papers the section has exactly three subsections. Two areas is acceptable when the third would hold fewer than two studies (inferred).

Budget per subsection (student, counted from the bundle): 1 to 12 paragraphs; the median is 4. A subsection with a single paragraph is allowed only when it is a long catalog (see 2.2). Section length is set in module 05; this module gives the shape.

### 1.3 Naming the subsections

Student headings are noun phrases of 2 to 7 words, Title Case, no verbs, no question marks, no "and" more than once. Pattern: `{Factor} and {Context}` or `Impact of {Factor} on {Context}`.

Real headings (student):

- "2.1 Frame Rate and Visual Quality" (C-Jour-2026_fps-500-tomm-26)
- "2.2 Frame Time Variation and Adaptive Displays" (C-Jour-2026_fps-500-tomm-26)
- "2.3 Impact of Frame Rate on FPS Games" (C-Jour-2026_fps-500-tomm-26)
- "2.1 Latency and Games" (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)
- "2.2 Latency Compensation" (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)
- "2.3 Navigation-Based Game Tasks" (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)
- "2.3 Graphics Quality" (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

Advisor headings are the same shape with the genre first: the headings "Frame Rates and Video Streaming" and "Frame Rates and Computer Games" (C-Conf-2023_frame-variation-chi-23). Tool-paper headings name the artifact class: "A Studies of Human Reaction Times", "B Tools Measuring Reaction Time" (C-Conf-2025_reflex-qomex-25).

Ordering rule (student, 6 of 7 papers): broad context first, the paper's own game genre or task last. The last subsection holds the closest prior work, and the positioning paragraph follows it directly.

Example order for a frame-rate paper: video and visual quality (2.1) then frame-time variability (2.2) then FPS games (2.3). Example order for a latency paper: latency and games (2.1), mitigation (2.2), the specific player action (2.3).

Reuse test: each heading's keywords must reappear in the Introduction's contribution sentence or in the study's independent variables (inferred). A subsection about a factor the study never manipulates or discusses is cut.

### 1.4 Run-in labels (short papers)

In the NOSSDAV short paper, the three areas are paragraph run-in labels in the same text block, not headings: the label is followed by a colon and the first sentence.

- "Frame Rate and Visual Quality: The relationships between frame rate media quality has been studied for various video media." (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)

Use run-in labels only when the page limit is 6 pages or fewer or the section is under 600 words (inferred from 1 paper). The label is the same noun phrase the signpost used, in Title Case. The journal extension of that paper turned the labels into 2.1 to 2.3 headings with the same wording, so the label is the future heading.

### 1.5 Sections with no signpost (advisor measurement papers)

The advisor's measurement paper on streaming has no signpost and no subsections. It opens with a positioning paragraph on the paper's own data, then gives one paragraph per prior study (4 paragraphs, 1 to 3 sentences each). Use that form when every prior study is a measurement of the same system and differs mainly in dates and coverage (Advisor).

---

## 2. Paragraph anatomy

### 2.1 Paragraph types

Student related-work paragraphs fall into 7 types. Pick the type before writing.

| Type | Share in bundle (student, about 90 paragraphs) | Length | Pattern |
|---|---|---|---|
| Signpost | 1 per section | 1 sentence | see 1.1 |
| Topic sentence + 2 studies + synthesis | about 15% | 4 to 6 sentences | topic, study, study, "Across both studies, ..." |
| One study | about 40% | 2 to 3 sentences | author lead, finding with number, implication |
| Catalog (bulk citation, one study per sentence) | about 5% | 8 to 14 sentences | umbrella, then per-study sentences |
| Definition or technique taxonomy | about 15% | 2 to 5 sentences | term, definition, how it works, own relevance |
| Gap | about 5% | 2 to 3 sentences | "While these works ..., they have not ..." |
| Positioning | 1 per section | 2 to 3 sentences | see section 5 |

Shares are counts from the bundle, rounded (inferred where the bundle shows only part of a paper).

### 2.2 Paragraph length

- One-study paragraphs are short: 2 to 3 sentences, 35 to 70 words. Several of them in a row are normal, one study per paragraph, with no transition between paragraphs. In the i3D/FDG frametime papers, 5 consecutive one-study paragraphs appear under one subsection.
- Multi-study paragraphs hold 2 to 4 studies and 100 to 160 words.
- Catalog paragraphs may reach 300 words. Allowed once per section, only when 6 or more studies share one finding type (for example latency and games across genres). Use the order in 2.4.
- Paragraphs do not start with `Moreover`, `Furthermore` or `Additionally`. Transitions are content words: "Technologies like VSync and G-Sync help mitigate these effects." links to the previous paragraph by topic, not by a connective.

### 2.3 Paragraph shape: topic sentence plus studies

Pattern A (opening paragraph of a subsection):

1. Topic sentence, 1 sentence, general claim about the factor or context. No citation or a grouped citation.
2. Study 1 sentence(s), lead with authors.
3. Study 2 sentence(s).
4. Synthesis, 1 short sentence: "Across both studies, ...".

- "Frame rate is a common Quality of Experience (QoE) metric, and its relationship with media quality has been studied across various types of video." (C-Jour-2026_fps-500-tomm-26)
- "Across both studies, playback rates for video content impacted performance and quality." (C-Jour-2026_fps-500-tomm-26)

Template: `{Factor} is {a common metric / a key factor in} {context}, and its relationship with {outcome} has been studied across {scope}. Early work by {Surname} et al. [N] analyzed {topic}. They found that {finding}. {Surname} and {Surname} [N] studied {tradeoff} and concluded that {threshold}. Across both studies, {synthesis}.`

The synthesis sentence appears only when the two studies agree; it is 1 sentence of at most 15 words. When they disagree, use the contrast verbs in 3.4 instead.

Pattern B (premise plus one study; used to open subsections in the FPS frame-time papers):

- "Since player input relies on real-time visual cues, especially in fast-paced FPS games, frame rates and frametime variability significantly impact player experience and performance." (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

Template: `Since {mechanism}, especially in {context}, {factor} significantly impact {outcomes}. {Surname} et al. [N] studied {topic}, where {gloss}. They found that {finding} but {qualifier}.`

Pattern C (umbrella claim plus bulk citation):

- "Numerous studies have detailed the effects of network latency on games, highlighting its impact on gameplay and player experience [1, 2, 5, 8, 10, 25, 30]." (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc)

Template: `Numerous studies have detailed the effects of {factor} on {domain}, highlighting its impact on {outcomes} [N, N, N].` Follow it at once with a method-alignment remark (2.5).

### 2.4 Catalog paragraph (one study per sentence)

Used for the "latency and games" literature in 2 student papers (a 13-study catalog) and for the advisor's frame-rate games paragraph (5 studies). Order rules:

1. Group by the paper's own genre first ("For FPS games, ..."), then switch with the exact phrase "For games from other genres, ...".
2. Inside a group, order by closeness to the study (inferred), not by year or reference number.
3. One sentence per study: `{Surname} et al. [N] {verb} {finding with number} for {game title}.` Two to three studies by the same group may share a follow-up sentence that starts "Their additional work shows" or "Their subsequent work shows".
4. End the catalog with the most recent or most nuanced study, not with a summary sentence. The section does not summarize ("the section ends with no summary" in the peekers paper).
5. Name the game when the finding is game-specific: "Quake 3", "Unreal Tournament 2003", "Counter-Strike: Global Offensive", "Everquest 2", "Minecraft", "Warcraft 3", "Call of Duty".

- "Armitage et al. [3] estimate the latency tolerance threshold for Quake 3 to be about 150-180 ms." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)
- "Pantel and Wolf [22] show latencies of about 100 ms can affect car racing games." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

### 2.5 The method-alignment sentence

After a bulk citation, one sentence tells the reader how the prior studies were run and whether the paper does the same. 2 of 2 student latency papers do it.

- "Most of these studies utilize games with controlled amounts of network latency in a laboratory environment, similar to our approach in this paper, rather than observing players during normal game play." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

Template: `Most of these studies {method} {setting}, {similar to / unlike} our approach in this paper.`

Advisor variant, placed in the section signpost paragraph instead: "The specific methodologies of each paper vary, but these works generally all measure QoE via user questionnaires similar to what we do in our study." (C-Conf-2023_frame-variation-chi-23)

### 2.6 Definition paragraphs inside related work

Student latency and compensation sections define a technique before reviewing it. Pattern: term, one-sentence definition, origin, evidence, relevance to the paper.

- "Time delay is a technique of adding delay to incoming or outgoing packets to make latency equal for all players." (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc)

Rules:

1. A definition is 1 sentence, subject first, present tense, "is a technique of {verb}-ing ...". Run-in numbering such as "2.2.1 Time Warp." is allowed when one technique needs its own paragraph.
2. A technique taxonomy is announced with the number of classes: "These can mainly be divided into {n} classes: {a}, {b}, {c} and {d} [N]." (T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada, inferred wording from the move map). Then one sentence per class: what it does, one example.
3. End the technique paragraph with a relevance sentence that ties it to the paper, even when the paper does not use it: `While our study does not focus on {technique}, it is relevant because {reason}.` Real: "While our study does not focus on time warp, it is relevant because improving fairness is one of our primary objectives, and time warp is known to enhance fairness in gameplay." (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc)
4. A relevance disclaimer may open a subsection: `Although our work does not address {topic} explicitly, {why it matters} so {is} relevant here.` (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)
5. State your own configuration in one sentence when the subsection explains a technique your game uses: "Our methodology uses latency compensation in our game client – prediction, specifically self-prediction – so as to represent a common FPS configuration playing on a PC but without any other time manipulation on the server." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

### 2.7 Decomposition paragraph (student, scenario papers)

When the studied scenario combines two basic actions, open the last subsection by naming them, then give one definition per action, then studies per action.

- "The scenario studied in our paper – a peeking attacker encountering a stationary defender holding a corner – combines two fundamental actions common to all FPS games: movement (navigation) and shooting (target selection)." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

Template: `The scenario studied in our paper – {scenario} – combines {n} fundamental actions common to {genre}: {action1} ({term1}) and {action2} ({term2}).`

Definition of a basic action is 2 sentences: what the player does, what the player wants. "Navigation in games is when a player moves the position of an avatar from one area in a virtual world to another." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

---

## 3. Sentence anatomy for one study

### 3.1 Lead with the authors

Every study sentence in the student exemplars starts with the cited authors as grammatical subject, followed by the bracketed number. Count: well over 90% of study sentences. Exceptions are the umbrella sentence and the self-citation at sentence end (section 4).

Forms of the subject, by number of authors:

| Authors | Form | Example |
|---|---|---|
| 1 | `{Surname} [N]` | `Kosinski [4] finds ...` |
| 2 | `{Surname} and {Surname} [N]` | "Claypool and Claypool [2] examined ..." |
| 3 or more | `{Surname} et al. [N]` | "Spjut et al. [15] studied ..." |
| the lab's group of 2 papers | `{Surname} et al. [N, M]` | "Claypool et al. [3, 4] found ..." |

Never write first names, initials, or `the authors of [N]` as subject except for the back-reference in 3.6. "Paul Fitts" appears once, in a historical sentence, with the first name because it names a pioneer (C-Conf-2016_delay-action-ism); use that form only for the originator of a law or method.

### 3.2 What each study summary holds

Order of content in a study summary, in at most 3 sentences:

1. Who and what: `{Surname} et al. [N] {verb} {topic}`.
2. System or game and population, when they matter: the game title ("Battlefield 4", "Valorant"), "skilled esports athletes", "a navigation-focused hide-and-seek game". Name the game or population in 70% of the study sentences that report a number (inferred).
3. Manipulation: levels or range ("50 Hz to 165 Hz", "120 f/s to 360 f/s", "up to 1 second").
4. Finding, with the direction and a number when the paper reports one. Take the number only from the abstract or text the bib entry supplies; when it gives none, state the direction alone. Every number written here goes into facts.md under "Prior work" with its bib key ("liu2021effects: 25 participants"), so the number check can match it.
5. Optional implication: one clause, "emphasizing ...", "highlighting ...", "which could potentially lead to ...".

Real, full-detail study sentences:

- "Liu et al. [17] measure player performance and QoE in Counter-Strike: Global Offensive, finding accuracy decreases by 3% and score decreases by around 17% as latency increases to 150 ms." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)
- "Xu et al. [23] developed a QoE model from four studies over 11 games considering frame rate and frame time variations." (C-Jour-2026_fps-500-tomm-26)
- "Their experiments, ranging from 50 f/s to 165 f/s, showed that adaptive refresh rates provided smoother visuals than fixed rates, especially for fast-moving content." (C-Jour-2026_fps-500-tomm-26)

Template, full: `{Surname} et al. [N] {verb} {measure} in {Game} with {N or population}, finding {DV} {direction} by {x}{unit} as {IV} {changed} to {level}.`
Template, short: `{Surname} et al. [N] showed that {finding}.`

Include a number for every study whose paper reports one and whose number bears on your IV. Use at least one numeric finding per 3 study sentences in a subsection (inferred from the exemplars, where about 60% of study sentences carry a number, range, threshold or percentage).

### 3.3 Numbers inside study sentences

Number forms are set in module 06. Specific to related work:

1. Report numbers in the cited paper's own unit and your paper's unit style: "f/s" for frame rate in the lab's papers, "ms" for latency, "%" for percentages. Hz appears for display refresh rate: "ranging from 50 Hz to 165 Hz".
2. Use "about", "around" or "roughly" when the source rounds: "about 150-180 ms", "around 17%", "roughly 90% of gaming quality variance".
3. A range uses a hyphen or en dash between numerals without spaces: "60-180 f/s", "15–30 f/s".
4. Give frame time next to frame rate in the frame-time papers: "15 f/s (66.6 ms frame time)", "500 f/s (2.0 ms frame time)". In the other frame-rate papers it is omitted.
5. When you convert, convert once and keep the pair: "60 f/s (16.6 ms frame time)".
6. Never invent or round a number to make a paragraph read better. If the bundle or bib gives only a direction, write the direction.

### 3.4 Verbs

Student verb inventory, by frequency of use in the exemplars (present or past tense; the same paper may mix tenses by paragraph, see 3.5):

| Verb group | Use | Verbs |
|---|---|---|
| Finding | the result | found, showed, show, find, observed, demonstrated, estimate, concluded, reported, confirmed |
| Method | what was done | studied, examined, investigated, evaluated, measured, analyzed, developed, built, proposed, implemented, tested, explored |
| Interpretive | what it means | suggest, highlighted, emphasizing, claimed, discussed |
| Mitigation | technique papers | adjusted, optimized, used, introduced |

Pair a method verb in sentence 1 with a finding verb in sentence 2: "Spjut et al. [15] studied ... They found that ..." This pair is the default two-sentence unit (about 25 uses in the bundle).

Do not use: `delve`, `shed light`, `pave the way`, `underscore`, `comprehensively` (the avoid-tells module, 10, has the full list). The student wrote "highlighting" and "emphasizing" as participles after a finding, so those two are permitted.

Contrast and agreement connectors actually used:

- "However, ..." after a positive finding: "However, at frame rates below 25 f/s, video quality significantly deteriorated due to jerkiness" (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)
- "In contrast, ..." for a reversal: "In contrast, for video playback, resolution was more critical." (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)
- "While {A}, {B}" for a counter-finding: "While high base latency is known to degrade performance, a study by Schmid et al. [29] ..."
- "Complementing these results, ..." to add a supporting study.
- "Similarly, ..." to chain a study that agrees.
- "Additionally, ..." inside a long model-study description only (1 use).
- "As a comparison, ..." (Advisor) to introduce a study with a different outcome.

### 3.5 Tense

Student (inferred from the sections):

- Report cited findings in the past tense with the author as subject, one or two sentences each, then a "They found/concluded that ..." sentence: "Klein et al. [7] found that a 100 ms delay lowered accuracy. They concluded that ...". This is the 2024-2026 student default (past tense for every cited study in 5 of the 7 newest papers).
- Use present tense only for what a technique or tool is or does ("are designed to", "can be used for"), not for what a study found. The newest student paper mixes some present-tense findings; do not copy that.
- Older student form (the two 2022-2023 latency papers): present tense for a catalog of current findings ("Amin et al. [2] show ...", "Armitage et al. [3] estimate ..."). Keep it only when matching those papers.
- Keep one tense per cited study. One paragraph keeps one tense: do not mix "found" and "finds" in the same paragraph.
- Cite the lab's work by name in the third person ("Xu and Claypool [32] proposed ...").

Advisor: present tense for the study ("Klein et al. [7] show ...", "Spjut et al. [19] show ...", "Ou et al. [17] investigate ... and find ...") in 5 of 5 advisor sections, including measurement papers ("Mehdi et al. [4] analyze data from September 2011 to January 2012."). Default for an agent: past tense when writing as the student, present tense when the target voice is the advisor. Where the student and the advisor differ, the default follows the student.

### 3.6 Back-references

After the first sentence about a study, refer to it by "They" or "Their" (for a single author: "The study" or "This work", never "He" or "She") and drop the bracket: "They found ...", "Their experiments ... showed ...". The bracket is not repeated within the paragraph unless a new study intervenes. After an intervening study, repeat the surname: "Liu and al. [13] study ..." then a later "Their" refers to the nearest subject only.

Where the same group appears again later in the same paragraph, use "Their additional work shows ... [16]" or "Their follow-on study [20] measures ..." with a new bracket. Never use `the former` or `the latter`.

### 3.7 One sentence ends in the relevance tie-in

At most once per subsection, append a short sentence that links a prior study to your design: "This is relevant to our work where added latency may impact peeker movements." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag) or "These findings motivated our investigation into how frametime spikes affect navigation-based tasks." (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)

Template: `This is relevant to our work {where / because} {design feature}.` Use it for the single prior study that most directly motivates a design choice or a research question.

---

## 4. Citing own-lab work

The lab's own studies appear in three forms. Choose by who the author voice is.

### 4.1 Student writing about the advisor's studies

Third person with surnames, same as any other paper. 6 of 6 student papers that cite the advisor do this. The advisor's name is the first one in the reference ("Claypool and Claypool [2]", "Claypool et al. [3, 4]"). It is a normal study sentence; no extra praise word.

- "Claypool and Claypool [2] examined how varying frame rates impact player performance through the lenses of first person, third person, and isometric avatar perspectives." (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)
- "Based on this body of work, Claypool and Claypool [6] suggest game action sensitivity to latency can be classified by precision and deadline – higher precision and tighter deadlines mean more sensitivity to latency." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

Use the advisor's work for: the first published thresholds (a frame rate below which performance fell), the classification framework, and comparative frame rate versus resolution results. Place it at the start of the closest subsection (as paragraph 1 of 2.3 in the 500 f/s journal paper).

### 4.2 Student writing about the student's own earlier papers

Three forms, in order of use:

1. First person plural with a bracket directly after the pronoun: "We [16] evaluated effects of frame rate for up to 500 f/s (2.0 ms frame time) in a first-person shooter game." (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual). Use for 2 or more of your own papers in one paragraph; it is the shortest way to separate them: "We [16] ... We [18] further showed ..."
2. `Our earlier work [N]` or "Our preliminary work with {game} {showed} ... [N]": "Our earlier work [33] investigated the impact of FPS “peeker” player advantage across different network latencies, finding defending players with latencies of 120 ms had about a 30% disadvantage." (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc). Use when the earlier paper is the direct base of the current one.
3. Third-person surname, when the earlier paper has the same first author: "Tokey et al. [9] used high refresh rate displays to evaluate the effects of framerate up to 500 frame/s on FPS games." (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet). Used in 2 of the short papers because the venue is double-blind free; in an anonymous submission use form 1 or `a previous study [N]` instead (inferred; check module 09 for the venue rule).

Anonymous-review rule (inferred): when the target venue is double-blind, write `We [N]` or `Prior work [N]` with the bracket pointing to the anonymized reference. Never write the student's own surname in the sentence.

### 4.3 Own work in the passive, citation at the end

For a result that the lab has established and that supports the paragraph's point, a passive sentence with the bracket at the end is common (2 student papers use the identical sentence):

- "Event-specific frametime spikes have also been shown to reduce player performance and experience in an FPS game when they occur during high-impact events such as targeting [17]." (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)
- "This was extended to 2D platformer navigation tasks, where performance impacts depend on the difficulty of the task [19]." (C-Jour-2026_fps-500-tomm-26)

Template: `{Finding} {has been shown / was extended} to {new context}, where {result} [N].` The passive form hides the authorship and keeps the sentence about the finding. Use it for at most 2 self-citations per section.

### 4.4 Lab tool or game reused

A tool or game built by the lab is cited with a plain statement of use: "Lead Rush was also used in a study assessing the impact of high frame rates on player performance and QoE [10]." (T-QoMEX-2025-Lead-Rush-A-First-Per). This form belongs in testbed and tool papers (module 05), not in user-study related work.

### 4.5 Advisor writing about the lab's papers

The advisor cites his lab's work exactly as others: "Claypool et al. [9] find frame rate has a marked impact on both player performance and game enjoyment while frame resolution has little impact on performance and some impact on enjoyment for first-person shooter games." (C-Conf-2023_frame-variation-chi-23). He uses "our position paper [3]" and "our full report [10]" when pointing to an earlier or longer version of the same project:

- "To explain these differences, our position paper [3] proposed a novel categorization of the effects of latency on different player actions" (C-Conf-2010_precision-deadline-mms)
- "Analysis of the additional data can be found in our full report [10]." (C-Conf-2015_twitch-tv)

Use "our full report" for a technical report that holds extra figures or data, in a measurement paper only.

---

## 5. Contrast, gap and positioning moves

### 5.1 Three closing moves

Each subsection may end with one of three moves; the section ends with positioning. Counts in the student corpus: subsection ending with a gap or limitation sentence 4 times, with a positioning paragraph 6 times (once per section), with no closing sentence in the rest.

| Move | Position | Length |
|---|---|---|
| Gap | end of a subsection | 1 to 3 sentences |
| Limitation of a technique | end of a technique subsection | 1 sentence |
| Positioning | last paragraph of the section | 2 to 3 sentences |

### 5.2 Gap sentence

Pattern: acknowledge the value with a concession clause, state what the group of papers did not do, state the consequence.

- "While these works have been instrumental in better understanding the effects of latency on players in online games, and FPS games specifically, they have not dealt with lower-level encounters (e.g., such as a peeker attacking a defender holding a corner in an FPS game)." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)
- "While helpful for ascertaining the impact of average frame rate, these papers do not specifically deal with variation in frame rate and also predominantly only study first-person shooter games." (C-Conf-2023_frame-variation-chi-23)
- "However, none of above tools offer access to test results nor do they provide a history of previous tests." (C-Conf-2025_reflex-qomex-25)

Template (concession, gap, consequence): `While {these works} {have been helpful for / have shown} {contribution}, {they have not / they do not} {gap}. As such, {consequence for the reader}.`

Rules:

1. Open with "While" (6 of 8 gap sentences) or "However".
2. Subject is "these works", "these papers", "these studies", `the above tools`: a plural noun that points to the paragraph or subsection just read. Never `the literature` or `previous research has failed`.
3. The gap names one to three missing things: a missing task (lower-level encounters), a missing manipulation (frame rate variation), a missing population, a missing feature (access to test results). Name the thing exactly; do not write `more research is needed`.
4. Optional consequence sentence starting "As such, ..." or "As a result, ...": "As such, they are primarily suitable for getting a one-off reaction time, and cannot easily be used as part of a user study." (C-Conf-2025_reflex-qomex-25)
5. Do not sneer at the earlier work. The concession clause is mandatory when the gap is attached to named papers.
6. Passive or "known" form for pivots on technology: "Although these techniques help ameliorate variations in frame rates, they cannot mitigate the effects of large frametime spikes." (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

### 5.3 Limitation of a line of work

For a technique review (VSync, G-Sync, time warp), one sentence at the end of the paragraph states what the technique cannot do. Template: `Although these techniques help with {problem}, they cannot mitigate the effects of {our factor}.` This sentence justifies the study: it is the only place in related work where the study's phenomenon is named as unsolved.

### 5.4 Positioning paragraph

The last paragraph of the section tells the reader what the paper adds. 6 of 8 student sections end this way (the exceptions are the peekers paper, which ends on a study, and the Adaptive Time-Delay paper, which places the contrast in the middle and ends on "build on own preliminary work"). The paragraph has 2 to 3 sentences:

1. Scope sentence: `Our study examines {X} in {game / setting}.` or `Our current paper extends previous research by focusing on {new range}, up to {max} in {genre}.`
2. Contrast sentence: `Unlike {prior studies / previous research} that {confound or alternative}, {we / our research} {isolate / focus on / evaluate} {our factor and measures}.`
3. Optional third sentence adding a second question: "We also investigate whether higher graphics quality makes players more sensitive to frametime spikes, or if the two factors operate independently." (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

Real, full:

- "Our study examines the impact of large frametime variations (stutters or spikes) in a 2D platformer game. Unlike previous research that considered random stutters, we focus on their effects during specific in-game navigation tasks." (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)
- "Unlike prior studies that adjusted input latency – an aspect inherently tied to frame rate – our research isolates frame rate as the primary factor of interest" (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)
- "Unlike prior work, which has studied graphics settings or frametime variation separately, we evaluate how graphics and frametime spikes together impact both how well players perform as well as how the game feels" (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

Rules:

1. The contrast word is "Unlike" in 5 of 5 student positioning paragraphs. Write "Unlike prior studies that {X}" or "Unlike previous research that {X}", then a comma and the paper's subject.
2. The contrast is on one axis: a confound, an alternative IV, a scope, a method. If the paper differs on three axes, put the most important first and join the rest with "and".
3. The measures are named by class: "objective performance metrics (e.g., accuracy, score), subjective QoE (smoothness), and player behavior (e.g., mouse movement)". Reuse the same classes as the Introduction (module 05).
4. The positioning paragraph contains no new citation (inferred; none of the 6 contains one except a back-reference to own work).
5. It must not claim a first: do not write `to the best of our knowledge, we are the first`. The student does not use it in related work (0 of 8 sections). Use "extends" or `complements`.
6. Variants: "Our current paper: extends previous research by focusing on ..." is a run-in-label form from the short paper; in full papers write "Our study examines ..." or "Our work complements ...".

### 5.5 Differentiation from the closest prior work

When one earlier system is the nearest competitor, give it its own paragraph after the survey, naming it, then say how the study differs on 2 or 3 points with "whereas".

- "Our adaptive time delay differs from prior server-side methods and from Paik et al. [24] in particular: Paik et al. tune a server waiting period for large networked virtual environments using map-based interaction probability and delay ranking, whereas we target pairwise FPS combat in real playable games" (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc)

Template: `Our {system} differs from {class of work} and from {Surname} et al. [N] in particular: {Surname} et al. {their approach}, whereas we {our approach}. We also {evaluate with / use} {method}, rather than {their method}.`

Use when the paper proposes a technique or system. The paragraph that follows (build on own preliminary work) states the lineage: "In this paper, we build on that result by implementing ... in three FPS games" (inferred wording from T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc).

Thesis variant (student, chapter-length): "While {Author} et al have previously investigated a similar approach based on {X} [N], our approach considers not only {X}, but also {Y}." (move map template, T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada). It also adds a claim that the thesis built its own game, instead of using existing games, third-party software or simulations. Use the "own game" claim only if true for your paper.

### 5.6 Advisor positioning forms

Advisor positioning is spread through the section and uses "Our study", "Contrary to all these studies", "Our study differs primarily in that", "Similar to our work" and "As in our work":

- "Contrary to all these studies, our study adds the third-person linear perspective and varies display settings (frame rate and resolution) when measuring user performance." (C-Conf-2009_perspective)
- "Our study differs primarily in that our user base is substantially larger than many of the studies ..." (C-Conf-2009_perspective)
- "As in our work, they analyze the number of live streams with time of day and day of week correlations." (C-Conf-2015_twitch-tv)

Advisor pattern for measurement papers: one prior study per paragraph; say what it shares ("As in our work, ..."), what it lacks ("However, they do not analyze individual live stream characteristics."), and the dates or size. The paper is placed beside each study, not at the end. See section 8.

### 5.7 Agreement and complement forms

When a study supports the paper, say so in one clause and keep going:

- "Complementing these results, Janzen and Teather [7] examined the impact of frame rates for moving target selection with a mouse and found player performance at 60 f/s was about 14% higher than at 30 f/s" (C-Jour-2026_fps-500-tomm-26)
- "Similar to our work, they propose models to predict the perceptual quality of video with varying frame rate and quantization stepsize." (Advisor, C-Conf-2023_frame-variation-chi-23)

Forbidden: a sentence that says only that prior work is "related" or "relevant" without saying how.

---

## 6. Citation mechanics

### 6.1 Numeric brackets

The lab's papers use numeric citations in square brackets, ordered by first appearance or alphabetically by first author depending on the template (see 6.8). Rules for the numeric style:

1. Format: `[N]` with the number only. No "Ref.", no superscripts, no parentheses.
2. The bracket goes right after the author names in a lead-with-authors sentence: "Spjut et al. [15] studied ...".
3. The bracket goes before the final period in an end-of-sentence citation: "... depend on the difficulty of the task [19]."
4. The bracket never replaces the subject: write "Spjut et al. [15] show ...", not "[15] shows ...". Exception: the grammatical-subject use of a number in the last-resort case `the human benchmark [3]` when a site is the subject.
5. Do not put a space before the bracket's closing character, and always put one space before the opening bracket.

Student papers in ACM acmart `authoryear` form (i3D, one paper) write "Klein et al. [Klein et al. 2023]" in the extracted text, because the template prints author-year. In the LaTeX source, write `Klein et al.~\cite{klein2023}` for both numeric and author-year; the template decides the printed form (module 09). Never type the number or year by hand.

### 6.2 Et al. rules

| Authors in the reference | Text form |
|---|---|
| 1 | `Surname [N]` |
| 2 | `Surname and Surname [N]` (and, never an ampersand) |
| 3 or more | `Surname et al. [N]` ("et al." with a period, no comma before it) |

- "Mazhar and Abdalla [11]" and "Pantel and Wolf [22]" use two authors; "Quax et al. [23]" uses three or more.
- Keep one consistent form for the same paper throughout. The bundle contains one slip ("Liu and al. [13]" and "Watson et. al"). Do not copy typos; write `Liu and Claypool [13]` and "Watson et al.".
- When two different papers share a first author, add the second author only if it removes ambiguity in the same paragraph: "Liu et al. [17]" versus "Liu and Claypool [10]".
- The group of the lab is written "Claypool et al." when the paper has 3 or more authors and "Claypool and Claypool" for the two-author frame-rate paper.

### 6.3 Multiple citations

1. Bulk citation for a general claim: a single bracket with comma-separated numbers in ascending order, no spaces needed inside: `[2, 3, 8-10, 22, 26]`. Use an en dash or hyphen for 3 or more consecutive numbers: "[2, 3, 8–10, 22, 26]" (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag).
2. Bulk citations of 5 to 9 numbers appear in 4 of 6 student papers; they support only the umbrella claim.
3. Two papers that make one point: "Claypool et al. [3, 4] found ..." (both refs have the same first author). The text then reads as one study.
4. Two numbers that come from different groups: separate sentences or "and": "Gerling et al. [Gerling et al. 2013] and Hicks et al. [Hicks et al. 2019] found that visual effects made games look and feel better." (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)
5. Separate brackets in a row, [N] [M], appear in the thesis only: "Several studies have shown that {..} [N] [N] [N]". Avoid in papers; use [N, M, K].
6. The advisor writes bracketed lists with ascending refs and, in IEEE templates, separate brackets: "[4]–[7]", "[5], [6]". If the template is IEEE, `\cite{a,b,c}` produces this; never type it.
7. The (e.g., ...) form for examples: "(e.g., [1])" or "(e.g., [2], [3], [4])" for a claim illustrated by a sample: "There have been numerous studies on the effects of latency and games (e.g., [2], [3], [4])." (C-Conf-2014_cloud-games)

### 6.4 Citing a game, a product or a tool

Name the game in plain text with the release year in the first mention when versions differ, no italics requirement and no bracket:

- "Quake 3", "Unreal Tournament 2003", "Counter-Strike: Global Offensive", "Everquest 2", "Warcraft 3", "Battlefield 4".

Rules:

1. A game or product named only as the study platform ("in Battlefield 4") needs no citation.
2. A game or a tool that is described or used as a method needs a footnote with the URL (6.5), or a bracket if the lab's papers cite it: "open-source FPS games like Red Eclipse [5] can be adapted for other studies." (T-QoMEX-2025-Lead-Rush-A-First-Per)
3. Hardware and drivers (G-Sync, VSync) are not cited; they are defined in one clause: "VSync, which matches frame rates with a monitor’s refresh rate to reduce screen tearing". (C-Jour-2026_fps-500-tomm-26)
4. A commercial service gets the service name and the date of access when measured: "OnLive" with the measurement in the sentence (C-Conf-2014_cloud-games).
5. The abbreviation is defined at first use with parentheses: "Quality of Experience (QoE)", "variable frame timing (VFT)", "networked virtual environments (NVEs)". Do not define it twice.

### 6.5 Footnotes for URLs

Footnotes in the student papers carry a URL or a short note. Use a footnote when:

1. A game, tool or dataset has a web page and no paper: "While some of these are single-player by design (FPSci)1" with the URL in footnote 1 (T-FDG-2024-Last-Stand-A-First-Pers).
2. A claim needs a one-line source that is not scholarly (a vendor page, a game's patch notes).
3. A tool paper lists several online tools. The advisor's tool paper lists them as bracketed references because each has a URL entry in the bib (C-Conf-2025_reflex-qomex-25): "three named online tools each cited by number".

Rules: footnote text is at most 20 words and contains the URL plus the access date when the page may change. Footnote marker goes after the punctuation (inferred). Never put a URL in running text inside Related Work.

### 6.6 Citing a measured fact

For a background fact with a number from a source, cite it right after the number with no lead author: "Overall latencies can, thus, vary from 10s of milliseconds into the 100s of milliseconds and even 1 second for some Internet connections [6]." (C-Conf-2010_precision-deadline-mms). Facts from a website or a benchmark may also be the subject: "The human benchmark [3] reports that the average human reaction time is about 280 ms based on 81 million users." (C-Conf-2025_reflex-qomex-25)

### 6.7 Do and do not

Do: end-of-sentence brackets for facts, lead-with-authors for studies, one bracket per claim. Do not: stack more than 9 citations after one claim (the largest in the bundle is 8), write `see [N]` or `cf. [N]` (0 uses), or cite a paper without saying what it found when it gets its own sentence.

### 6.8 Order of numbers

Numbers in the exemplars are alphabetical by first author in the reference list (Amin [1 or 2], Armitage [3], Quax [23]). Sorting is handled by the bib style, not by the writer. An agent must never renumber by hand.

---

## 7. Bibliography discipline for an agent

An agent that writes from memory invents plausible authors, numbers and findings. Related work is the section where that fails most. Follow these rules without exception.

### 7.1 Sources of truth

1. Only cite a key that exists in the supplied `.bib` file, or that a resolver script returned in this run (module 09 and the scripts folder name the script).
2. Only state a finding that appears in one of: the bib entry's abstract or note field, a text the user supplied, a PDF or summary the script extracted. If the only source is the title, state only what the title says.
3. The numbers in 3.2 come from the same source. A number not in the source is not written.
4. Never write an author list, year, venue, game version, participant count, or threshold from memory. When the plan lists a study as "known", it still requires a key.
5. Never cite a paper that appears only in the exemplars of this skill as a source for your paper's claim. The exemplars teach shape, not content. The studies named in this module are for learning sentence form; copying their findings into a paper on a different topic is a fabrication unless the user's bib contains them.

### 7.2 Placeholders for a missing citation

When a claim needs a citation and no key is available, write a visible marker that the check script finds and the human must resolve:

`[CITE: {topic}]`

Rules for the marker:

1. Topic is 3 to 8 words naming the missing source, specific enough to search: `[CITE: frame rate effects on aiming accuracy]`.
2. Use one marker per claim. If a sentence needs two sources, use two markers: `[CITE: latency in cloud gaming] [CITE: VSync effect on accuracy]`.
3. Do not write the finding as if it were established. Write it as a topic sentence without a number, and keep the marker at the end of the sentence.
4. Never invent a key to make the marker disappear. A key that does not exist in the bib is a failure (checked in 7.4).
5. Never put an author name inside a marker. `[CITE: Smith frame rate]` is wrong: the agent does not know the author.
6. List the markers in the plan (`plan.yaml`) under a field for open citations, so the user can supply them in one pass. The final answer to the user reports the count of open markers.
7. The paper-check script treats any remaining `[CITE:` as a blocker for a final draft and as a warning for a draft in progress (module 11).

A paragraph that has more than 50% of its sentences under open markers is rewritten with fewer claims: say less and say it with known sources.

Example (no source in the bib for a frame-time study):
- Write: `Frame time variability can reduce perceived smoothness [CITE: frame time variability and perceived smoothness].`
- Do not write: `Klein et al. [CITE: Klein 2023] found that deviations from the average frame time reduce smoothness.`

### 7.3 Resolution procedure

Before drafting the section, in this order:

1. Read the bib keys, titles and notes. Make a list of keys grouped by the area names chosen in section 1.
2. Assign each key to one area and one paragraph type. Drop keys with no area.
3. For each key, extract one sentence of finding from its note or abstract. If none is available, mark the key as `name only` and write only a neutral verb sentence ("{Surname} et al. [N] studied {topic from title}.").
4. Choose the closest prior work (1 to 3 keys). It gets the full-detail sentence form of 3.2 and the last position of the final subsection.
5. If fewer than 5 keys exist for an area, merge the area into a neighboring one, or reduce the section to two areas.
6. Draft; then run the checks in 7.4.

### 7.4 Checks that an agent can run

1. Every `\cite{key}` argument exists as a key in the bib (script: the paper-check tool in the scripts folder).
2. Every bib key cited in Related Work appears at least once in the text (no unused entries cited only to pad).
3. No sentence contains both a lead author and a number without a `\cite`.
4. Count of `[CITE:` markers equals the plan's open-citation list.
5. Count of distinct cited keys in Related Work (student, bundle): 18 to 36 in a 3-area journal section, 14 to 17 in a 3-area conference section, 9 to 12 in a short paper, and 5 to 8 in an advisor tool paper (counts read from the bundle sections, rounded). Fewer than 8 for a user-study paper means the section is too thin; add [CITE:] markers rather than invent. Between 8 and the band's low end, write with what the bib holds and list the gap for the authors (one line in the handoff, not markers in the text); never pad the section with weak citations.
6. Every study mentioned by name in text matches the entry's first-author surname in the bib.

### 7.5 What to do with exemplar studies

The bundle names real studies (for example, those on VSync, G-Sync and QoE models) because the student and advisor cited them. When the user's paper is on the same topic and the user's bib contains them, the sentence forms from this module apply directly. When the bib lacks a key, do not borrow the study from this module; use a marker.

---

## 8. Student vs. advisor differences

| Aspect | Student (default) | Advisor |
|---|---|---|
| Signpost | "This section summarizes studies related to our work in {n} areas: ..." | "This section describes related work in two main areas ..." or "presents related work on ..." |
| Section pointers | omitted, one paper uses them | used when subsections are numbered |
| Tense | past for studies (4 of 7), present for latency catalogs | present, 5 of 5 |
| Study sentence length | 2 to 3 sentences, one per paragraph | 1 to 3 sentences, several studies per paragraph |
| Paragraph size | many short paragraphs (35 to 70 words) | long paragraph holding 5 to 6 studies (up to 190 words) |
| Verbs | found, showed, examined, studied | find, show, investigate, conduct, study, analyze, test |
| Numbers | ranges and percentages, game titles named | f/s thresholds, dates, sizes of datasets |
| Gap | "While these works have been instrumental ..." at subsection end | "While helpful for ..., these papers ..." at subsection end (3 of 5) |
| Positioning | final paragraph with "Unlike prior studies that ..." | spread through, "Similar to our work", "Contrary to all these studies" |
| Model background | in related work only for a lineage, otherwise in Background | lettered subsections that build one model (A to D) with equations |
| Own work | `We [N]`, `Our earlier work [N]` | "our position paper [3]", "our full report [10]" |
| Closing sentence | positioning, no summary | gap sentence or a one-sentence takeaway |

When the advisor and student differ, write as the student unless the plan says the target author is the advisor.

### 8.1 Advisor patterns worth knowing

1. A one-sentence subsection takeaway after a short paragraph: "These studies generally show research interest in reaction times, with particular benefits to game players." (C-Conf-2025_reflex-qomex-25). Student sections do not do this; do not add it by default.
2. A model-lineage section: the advisor builds a chain of prior models in lettered subsections, each as: the limitation of the model before, the extension, the equation, a where-clause, a note on what the model implies ("Note, ..."). Use this only in a modeling paper (module 03 covers the equation form). Each prior model is cited by its surname and the bracket: "Jagacinski et al. [18] extended Fitts’ Law with a revised index of difficulty". (C-Conf-2016_delay-action-ism)
3. The non-game adjacent study flagged openly: "Although not for a game, Watson et al. [20] study frame time and frame time variation on game-like task performance in a virtual environment (VR)." (C-Conf-2023_frame-variation-chi-23). Use the clause "Although not for a game," when a study is from a neighboring domain and closest to the topic.
4. Measurement-paper comparison: each prior dataset is placed against ours with "As in our work, ..." and "However, they do not ...".
5. Equations: when an equation is introduced in related work, each equation ends its lead-in sentence with a colon, and the symbols follow in a "where ..." sentence. See module 03.

### 8.2 When to prefer advisor patterns

Use advisor patterns for: a measurement paper (4.5, 5.6), a modeling paper (8.1.2), a tool paper with two strands (study of people, then existing tools). For all user studies with an experimental design, use the student patterns.

---

## 9. Section templates by study type

Use these skeletons; fill each slot from the bib; skip a paragraph whose slot has no key.

### 9.1 User study, FPS and frame rate or frame time (student)

```
2 Related Work
[signpost: three areas]
2.1 {Factor} and {Broader Context}
  P: topic sentence + 2 studies + "Across both studies, ..."
  P: one study (trend or model)
  P: one study (threshold)
2.2 {Factor Variation} and {Technology}
  P: premise sentence + study with "however" qualifier
  P: one study naming commercial games
  P: own earlier work (passive, citation at end)
  P: technology sentence + studies + "cannot mitigate {our factor}"
2.3 Impact of {Factor} on {Genre}
  P: advisor's closest work (third person, threshold)
  P: comparative study + reversal
  P: study with ranges (closest prior work)
  P: "Complementing these results, ..."
  P: positioning ("Unlike prior studies that ...")
```
Source: C-Jour-2026_fps-500-tomm-26 (2.1 to 2.3, 16 paragraphs).

### 9.2 User study, latency and an FPS action (student)

```
2 Related Work
[signpost: three main areas]
2.1 {Factor} and {Games}
  P: umbrella + bulk citation + method alignment + framework from advisor
  P: catalog: FPS studies, then "For games from other genres, ..."
  P: gap sentence ("While these works have been instrumental ...")
2.2 {Mitigation Technique}
  P: relevance disclaimer
  P: taxonomy with one-sentence definitions + closest study
  P: own configuration
2.3 {Player Actions} with {Factor}
  P: decomposition of the scenario into two actions
  P: definition + one study + one study (action 1)
  P: definition + chain of studies (action 2)
  P: last study; section ends without summary
```
Source: T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag.

### 9.3 Technique or system paper (student)

```
2 Related Work
[signpost: two areas]
2.1 {Factor} and {Genre}
  P: umbrella + bulk citation + method alignment
  P: per-study sentences with numbers, then "Our earlier work [N] ..."
  P: counter-finding with "While ..."
2.2 {Technique Family}
  P: category definition (2 sentences)
  P: 2.2.1 {Technique A}: definition, origin, formalization, commercial issue, own-lab result, relevance
  P: 2.2.2 {Technique B}: one-sentence definition
  P: chronological list, "{Surname} et al. [N] {proposed/implemented/tested} ..."
  P: "Our {system} differs from ... in particular: ..., whereas we ..."
  P: "Our preliminary work ... In this paper, we build on that result by ..."
```
Source: T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc.

### 9.4 Short paper (6 pages or fewer)

```
2 Related Work
[signpost: three areas, one sentence]
{Label 1}: {topic sentence}. {Study 1}. {Study 2}. Across both studies, ...
{one-study paragraphs}
{Label 2}: {why it matters in the genre}. {Study}. {Study}.
{Label 3}: {advisor's closest work}. {comparative}. {closest prior work and its ceiling}.
Our current paper: extends previous research by focusing on ..., Unlike ...
```
Source: T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-. In the short-paper QoMEX version, related work is two linked areas (frame time variation and adaptive displays, and the cloud-game/model line) with 6 to 12 cited studies.

### 9.5 Tool or testbed paper (advisor)

```
II Related Work
[signpost with section pointers: studies of {X}, tools for {X}]
A Studies of {X}
  P: umbrella claim -> benchmark with N -> moderators -> subgroup with ms value -> supporting result
  P: one-sentence takeaway
B Tools for {X}
  P: two tool papers (what they offer, what they lack) + list of online tools
  P: gap + consequence ("As such, ...")
```
Source: C-Conf-2025_reflex-qomex-25. A student tool paper (Lead Rush, T-QoMEX-2025-Lead-Rush-A-First-Per) cites tools and games in the Introduction and Background rather than in a Related Work section; see module 05 for where its citations go.

### 9.6 Measurement paper (advisor)

```
II Related Work
[P: positioning on our dataset and what it includes]
[P per prior study: dates, what they analyze, "As in our work, ...", "However, they do not ..."]
```
Source: C-Conf-2015_twitch-tv, 4 paragraphs. The same paper cites earlier measurement results in its Background (for example, "At the end of 2011, Twitch.tv had about 800 live streams ... [4]") with the number first, then the bracket.

### 9.7 Thesis chapters (student)

The thesis puts general definitions in a Background chapter (latency, local and network latency, compensation taxonomy) and a chapter that reviews prior systems, one paragraph per system, then synthesis and differentiation. It also has a "Comparison with Previous Work" section inside the results chapter that sets the thesis's figures beside a prior study's figures. Write it as: describe the prior study's setup and finding, then "Our findings ... can be directly compared with a study done by {Surname} et al. studying {X} [N]", then state in which direction both agree (T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada). Use only for a thesis or a journal extension where results are compared to a prior study (module 05 gives the results-section form).

---

## 10. Checklist

Run each item; a draft passes when every item is yes or not applicable.

Structure
- [ ] The section opens with one signpost sentence: "This section summarizes studies related to our work in {n} areas: ..." and {n} equals the number of subsections.
- [ ] The areas in the signpost match the subsection headings in order.
- [ ] A user-study paper has three areas; two only if a third has under two studies.
- [ ] Subsection headings are Title Case noun phrases of 2 to 7 words, no verbs.
- [ ] The subsections move from broad context to the paper's own genre or task; the closest prior work is in the last subsection.
- [ ] A short paper uses run-in labels; a full paper uses numbered headings.

Paragraphs
- [ ] One-study paragraphs are 2 to 3 sentences; multi-study paragraphs hold at most 4 studies; no paragraph over 190 words except one catalog.
- [ ] Every paragraph type matches the table in 2.1.
- [ ] Study sentences start with the authors and the bracket, then a method verb, then a finding verb.
- [ ] At least one of every three study sentences carries a number, range or threshold from the source.
- [ ] Games are named when a finding is game-specific; abbreviations are defined once.
- [ ] A paragraph keeps one tense; the section keeps one tense scheme.
- [ ] After the first sentence about a study, "They" or "Their" is used, not a repeated bracket.
- [ ] No paragraph starts with `Moreover`, `Furthermore` or `Additionally`.

Closing moves
- [ ] Each subsection with named studies either ends on a study or on a gap sentence with a concession ("While ...").
- [ ] The final paragraph states what the paper adds with "Unlike {prior studies} that {X}, {we / our study} {verb} {Y}", measures named by class.
- [ ] No claim of being first; no `more research is needed`.
- [ ] A technique subsection includes the relevance sentence "While our study does not focus on {technique}, it is relevant because ...".

Own-lab work
- [ ] Advisor work is cited in third person with surnames.
- [ ] The student's own earlier papers use `We [N]`, `Our earlier work [N]` or the passive with the bracket at the end (at most 2 passive self-citations).
- [ ] If the venue is double-blind, no own surname appears.

Citations
- [ ] Brackets are numeric `[N]` through `\cite`, never typed by hand.
- [ ] One author: Surname; two: `Surname and Surname`; three or more: "Surname et al.".
- [ ] Bulk citations carry at most 9 numbers and support only an umbrella claim.
- [ ] Games and tools named as method have a footnote URL or a bracket; platforms named only as setting have none.
- [ ] Footnotes are at most 20 words; no URL appears in running text.

Bibliography
- [ ] Every cited key exists in the supplied .bib or came from the resolver script in this run.
- [ ] Every finding and number comes from the bib entry, a supplied text or an extracted summary.
- [ ] Missing sources are marked "[CITE: {3 to 8 word topic}]" and listed in the plan; no invented keys, authors or numbers.
- [ ] No study from this module's examples is cited unless the user's bib contains it.
- [ ] The count of distinct cited keys fits the range in 7.4 item 5, or the shortfall is covered by open markers.

Style handoff
- [ ] Number and unit forms follow module 06 ("f/s", "ms", "%").
- [ ] No banned word from module 10 appears.
- [ ] The section was checked by the ClayValuator loop (module 11) after drafting.
