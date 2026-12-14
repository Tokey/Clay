# Voice: Dragonfly - Strengthening Programming Skills by Building a Game Engine from Scratch (C-Jour-2013_dragonfly-projects)
claypool_first | 2013 | Computer Science Education, special issue on Games in Computer Science Education

## A. Section by section
### Abstract: absent from the extracted text.

### Introduction ([P1]-[P11])
- Moves in order:
  - [P1] need: students reach second year with basics and need projects that build on them.
  - [P2] motivation: games are familiar; student passion can be harnessed for programming.
  - [P3]-[P4] prior efforts, then the gap: "there have not been systematic efforts".
  - [P5] definition of a game engine: services, generality, mods, efficiency.
  - [P6] benefits: skills and portfolio value for the student.
  - [P7]-[P8] gap: books show components, not code; earlier engine work lacks depth and evaluation.
  - [P9] solution: three-part project sequence (tutorial, engine, game).
  - [P10] preview of course offerings and results; [P11] roadmap in one semicolon-joined sentence.
- Sentence shapes: topic-statement openers and transitions. Quoted openers: "By the end of their" [P1]; "Regarding this last point," [P2]; "Moreover, learning from a book alone" [P7]; "However, while there have been" [P4]; "A game engine is a" [P5].
- Tense: present for general claims, present perfect for course use. Load: long sentences (30 to 60 words), stacked parentheticals, numbered "1) ... 2) ..." enumerations.
- Templates:
  - "{Thing} is a {artifact} designed to {purpose}."
  - "Our approach is to {verb} a series of {units} that {effect}."
  - "Educators can harness this {asset}, leveraging {resource} to {goal}."
- Quote: "Our approach is to construct a series of programming projects that lead students through building a game engine" [P9]

### Related work (Section 2, [P12]-[P31])
- Moves in order:
  - [P12] roadmap of three subareas; [P13] one-sentence lead-in: "There are many related papers that have used games as motivation".
  - [P14]-[P18] one paragraph per prior work: author-year subject, what they did, finding, caveat.
  - [P19] contrast: "In contrast, our approach uses the same motivation".
  - [P20]-[P25] same pattern for engine-as-tool work; [P26]-[P31] same for building-engine work, closing with a contrast.
- Sentence shapes: nearly every paragraph opens with the cited author as subject. Quoted openers: "Chaffin et al. (2009) used a game" [P14]; "Volk (2008) presented an effort" [P15]; "Wang (2011) described a software architecture" [P17]; "Kurkovsky (2009) explored whether or not" [P18].
- Tense: past for cited work ("used", "found", "presented"); present for the field ("There are many", "there are fewer").
- Acts: the cited author is the subject; the authors enter only as "our approach" or "our work". Sentences run 20 to 35 words.
- Templates:
  - "{Author} ({year}) {verb} {artifact} to {goal}."
  - "{Author} found {finding}, though {caveat}."
  - "However, unlike in our approach, there is no systematic effort to {goal}."
- Quote: "However, unlike in our approach, there is no systematic effort to have students build the engines from scratch." [P31]

### Methodology or system (Sections 3-5, [P32]-[P94])
- Moves in order:
  - Section 3 design: [P32] roadmap; [P33] requirement that the engine be fully functional ("a game engine, even a small one, is a large programming effort"); [P34]-[P40] each design problem followed by a labeled "Solution:" paragraph with reasons; [P41]-[P45] bulleted lists of engine parts and skills; [P46] size of the result.
  - Section 4 projects: [P47] pointer to online write-ups; [P48]-[P55] Project 1 with numbered steps (1) to (4); [P56]-[P71] Project 2 parts A, B, C with bulleted capabilities; [P72]-[P85] Project 3 milestones (plan, alpha, final) with expectations.
  - Section 5 course: [P86]-[P87] course context and numbered objectives in one sentence; [P89] student background with a fraction ("about 1/3"); [P90]-[P92] weekly topic and project shares as fractions; [P93]-[P94] exams and grading rationale.
- Sentence shapes: procedural present tense, "students" as agents; "we" is rare ("Although we have not tried it" [P119]). Quoted openers: "In project 3, students use the" [P73]; "Students work alone for all of" [P59]; "Development must be in C++" [P76].
- Templates:
  - "{Students} {verb} {deliverable} for {project}, including {components}."
  - "Solution: {design choice} for {reason}, so that {benefit}."
  - "The {project} {takes} about {fraction} of the course."
- Quote: "Games all end up with a rather “retro” look and feel, which suits many hacker-types quite well." [P38]

### Results or analysis (Section 6, [P95]-[P117])
- Moves in order:
  - [P95] roadmap; [P96] offerings, "Both offerings were identical in terms of project assignments"; [P99] decision to pool data.
  - [P98] narrative by grade band; [P100]-[P101] project grade summary with completion percentages, pointing to a table.
  - [P102]-[P105] objective-by-objective mapping: objective named, evidence percentage, quality sentence.
  - [P106] survey method; [P107]-[P117] one paragraph per survey question: question quoted, scale given, figure brought in, mean, verdict.
- Sentence shapes: quoted openers: "From Table 5, most students were able" [P101]; "The first question is" [P107]; "The third question is" [P111]; "The fifth question probes student opinions" [P115].
- Tense: past for what the course did ("was taught", "were identical"); present for what the data show ("indicate", "suggests", "complement"). The data or figure is the subject; students are respondents.
- Templates:
  - "From Table {n}, most students {did}, shown by {pct}% {metric}."
  - "The {quality} majority ({pct}%) of students {met} {objective}."
  - "{Question text}. Figure {n} depicts the distribution of responses to question {n}."
- Quote: "The large majority (89%) of students meet these objectives and meet them well (82% good)." [P103]

### Discussion (Section 7, [P118]-[P121])
- Moves in order:
  - [P118] transition: "there are a few issues worth discussing beyond those described thus far".
  - [P119] issue 1: falling behind, with a mitigation the authors have not tried ("Although we have not tried it").
  - [P120] extensions the code base affords; [P121] alternatives (commercial and open-source engines), each with downsides.
- Sentence shapes: quoted openers: "If students fall behind in developing" [P119]; "The code base affords many opportunities" [P120]; "The benefits of focusing on a game engine" [P121]. Hedges: "may", "could", "often", "typically".
- Templates: "If {group} fall behind in {activity}, they may never {outcome}." / "{Alternative} is one approach, though the downside is {cost}."
- Quote: "The downside of using such a large code base and API is students often come away with less of a full understanding." [P121]

### Limitations
absent as a section; the closest content is the failure risk and alternatives in [P119] and [P121].

### Conclusion and future work (Section 8, [P122]-[P125])
- Moves in order:
  - [P122] restatement of the case for games and engines; [P123] summary of approach and the two offerings, with numerals; [P124] results by objective.
  - [P125] future work: "Continuing our efforts, the intent is to complete a book on Dragonfly", then what the book includes.
- Sentence shapes: "Game-centric projects provide a ready motivator" [P122]; "This paper describes our Dragonfly approach" [P123]; "Most students were able to successfully" [P124].
- Tense: present for the contribution, present perfect for prior use. Template: "Continuing our efforts, the intent is to {future work}."
- Quote: "Game-centric projects provide a ready motivator for students to explore and master difficult computer science topics." [P122]

## B. Results reporting
- How a table or figure is brought in, step by step:
  - Table: name it and its content, then the number. "From Table 5, most students were able to get a functional game engine" [P101]; "Table 3 lists the grades students earned for the two offerings" (caption text).
  - Survey figure: (1) state what it depicts, (2) explain the axes and how bars are read, (3) give the mean with its marker, (4) give a verdict. "The x-axis in the numeric response and the y-axis is the percentage of the total responses." [P107]
- Formats for statistics (each quoted once):
  - Whole-number percent with label: "shown by an 89% completion rate for project 2B" [P101].
  - Nested percent with qualifier: "(82% good)" [P103].
  - Bare mean, no spread: "(the mean is 4.4)" [P117]. No SD anywhere; no tests.
  - Approximate count: "about 40 total students" [P10].
  - Fraction for time shares: "about 1/3" [P89].
  - Hours with one decimal: "The mean, 15.9 hours" [P114].
  - Scale description: "on a 5-point scale, with 1 labeled “very poor” and 5 labeled “excellent”" [P107].
- Tense, person, hedging: past for course events, present for data claims; no first person in results. Hedges sit on the inference, not the number: "suggests the overall, the course has value" [P107]. Before a number: the question or objective. After: a verdict. Hedged verdict: "While this is a subjective opinion, the results are encouraging" [P117].
- Number load: numbers sit mostly in prose, with grade and enrollment tables and survey figures (axes, means) carrying the rest. A typical results sentence has 1 to 3 numbers. Most number-dense prose sentence: "From Table 5, most students were able to get a functional game engine, shown by an 89% completion rate for project 2B, with a majority of them (82%) good." [P101]

## C. Characteristic words
1. Moreover: "Moreover, learning from a book alone is often unrealistic" [P7]
2. In addition: "In addition, building a game engine affords the opportunity" [P6]
3. However: "However, unlike in our approach, there is no systematic effort" [P31]
4. Since: "Since in-class lectures are only 4 hours a week" [P112]
5. While (opener): "While development is done as “homework” outside of class" [P60]
6. Typically: "typically thousands of lines of code" [P33]
7. Generally: "have generally not exposed students to game engines" [P8]
8. Somewhat: "somewhat as a review, but some of which is new" [P90]
9. Quite (intensifier): "suits many hacker-types quite well" [P38]
10. Overwhelming majority: "The overwhelming majority (97%) of students" [P104]
11. Large majority: "The large majority (89%) of students" [P103]
12. Suggests (hedged verdict): "suggests the overall, the course has value" [P107]
13. Indicate (data claim): "Objective results indicate students are able to build" [P10]
14. Lastly: "Lastly, our previous experience with programming courses" [P37]
15. Rather than: "Rather than applying the concept in practice, Kurkovsky employed" [P18]
16. Unfortunately: "Unfortunately, the results of the experiment were not yet known." [P25]
17. Albeit: "albeit without quantifiable outcomes" [P16]
18. Solution (label): "Solution: Break the development of the game engine up" [P34]
19. As well as (linker): "as well as provide general-purpose functions commonly used" [P5]
20. In terms of: "Both offerings were identical in terms of project assignments" [P96]

## D. Against the reference profiles
Counts are rough, by reading. Sentence-length and paragraph rows are skipped (no measurement possible from this text).

- Related work tense | matches student | "Chaffin et al. (2009) used a game simulation environment" [P14]; past throughout related work
- Own earlier work | matches advisor | third-person self-citation "Claypool & Claypool (2005) described" [P23]; also passive "Dragonfly has been used" [P10]
- Present-tense share | matches advisor | "Students work alone for project 1." [P55]; method and discussion prose mostly present
- Past-tense share | matches student | results and related-work narration heavy in past ("was taught", "completed")
- "our" per 1k | matches advisor | roughly 3 per 1k (about 20 instances); "In contrast, our approach uses the same motivation" [P19]
- "we" per 1k | matches neither | roughly 1 per 1k; "Although we have not tried it" [P119]
- "since" per 1k | matches advisor | roughly 1.5 per 1k; "Since in-class lectures are only 4 hours a week" [P112]
- Transition-initial | matches advisor | "Moreover," [P7], "In addition," [P6], "Lastly," [P37], "Also," [P33]
- Subordinator-initial | matches advisor | roughly 5 to 8 percent by eye; "As stated in Section 1" [P33]
- "while" per 1k | matches neither | roughly 1 to 2 per 1k
- Citation rate per 1k | matches advisor | roughly 10 per 1k, high; nearly every line of [P14]-[P31] cites
- Hedges per 1k | matches neither | roughly 8 to 12 per 1k by eye ("may", "could", "typically", "suggests")
- Oxford comma | matches student | "graphics (2d or 3d), input devices (e.g., mouse, keyboard), and event processing" [P5]
- Spaced units per 1k | matches advisor | only "30 Hz" [P63]
- "milliseconds" | matches neither | one use, "milliseconds of granularity" [P44]; no "ms"
- Decimals per 1k | matches neither | roughly 1 per 1k; "mean 4.5" [P107]
- Headline N | matches neither | "about 40 total students" [P10]
- Person noun | matches neither | "students" throughout, e.g. [P59]
- Descriptives | matches neither | "the mean 4.5" with no SD [P107]
- Effect sizes | matches advisor | none reported
- Caption style | matches neither | mixed: table captions are noun phrases with no final period ("Table 1. Grade breakdown for Dragonfly course"); Figure 1 caption is a full sentence with a period
- Conclusion future work | matches advisor | "Continuing our efforts, the intent is to complete a book" [P125]
- Roadmap | matches advisor and student (both) | "Section 2 lists work related ...; Section 3 presents ..." [P11]
- Method sentence about design | matches advisor | "Our approach is to construct a series of programming projects" [P9]
- Nominalizations per 1k | matches advisor | dense, roughly 45 to 50 per 1k by eye; "substantive evaluation of the merits" [P8]
- Numbers per 100 words | matches student | numbers cluster in Sections 4 and 6; rough

## E. If a writer with the student's habits imitated this paper
1. Would use "players" or "users" as the person noun. The paper says "students" throughout ("Students work alone for all of" [P59]).
2. Would avoid "since" as a causal opener and write "because". The paper opens with it: "Since in-class lectures are only 4 hours a week" [P112].
3. Would write spaced or abbreviated units ("25 ms"). The paper spells "milliseconds" and uses few units at all [P44].
4. Would report M and SD or dz effect sizes. The paper gives a bare "the mean 4.5" [P107].
5. Would write results in first person ("we found"). The paper uses "Objective results indicate" [P10] and "The responses ... suggests" [P107].
6. Would write table captions as full sentences with final periods. Table captions here are noun phrases with no period.
7. Would use "our" for all self-reference and skip third-person citations. The paper names "Claypool & Claypool (2005) described" [P23] and uses "our" less than the student profile.
8. Would write short, punchy emphasis sentences. The paper's emphasis comes from long clauses and parentheticals, e.g. "(it may even be fun)" [P73].

## F. Register and word choice
- Academic vocabulary (plainer word in parentheses):
  1. ascertain (find out): "to ascertain interest" [P18]
  2. employed (used): "Kurkovsky employed a large student survey" [P18]
  3. facilitate (help): "designed to facilitate the development of computer games" [P5]
  4. substantive (real): "substantive evaluation of the merits" [P8]
  5. mitigated (reduced): "could be mitigated by providing" [P119]
  6. insurmountable (too hard): "is likely an insurmountable challenge" [P35]
  7. ensures (makes sure): "developing the engine solo ensures students have" [P59]
  8. exposure (contact): "provides exposure to and even mastery" [P6]
  9. albeit (though): "albeit without quantifiable outcomes" [P16]
  10. heed (follow): "most tend to heed this advice" [P58]
  11. fueled (drove): "fueled the project efforts well" [P15]
  12. complement (support): "The responses here complement the results" [P111]
  13. dwarf (outweigh): "could easily dwarf the rest of the engine" [P37]
  14. affords (gives): "The code base affords many opportunities" [P120]
  15. pertaining to (about): "design details pertaining to Dragonfly" [P125]
- Nominal style (verbatim):
  1. "substantive evaluation of the merits" [P8]
  2. "a significant development effort" [P37]
  3. "extensive programming experience" [P8]
  4. "The overwhelming majority (97%) of students" [P104]
  5. "production quality" [P121]
  6. "Subjective assessment of the project grades" [P100]
  7. "a fairly broad and uniform distribution of hours spent" [P114]
  8. "the relative similarity in overall grades" [P99]
- Plain spots: "(it may even be fun)" [P73]; "there is no way to “hide” behind a more experienced teammate." [P59]; "a rather “retro” look and feel" [P38].
- Verbs:
  - (a) what the study or authors do: presented, described, employed, used, explored. Quotes: "Volk (2008) presented an effort to teach software engineering" [P15]; "El-Nasr & Smith (2006) described how modifying" [P22]; "Chaffin et al. (2009) used a game simulation environment" [P14]; "Kurkovsky (2009) explored whether or not" [P18].
  - (b) what the data show: indicate, suggest, show, reflect, complement. Quotes: "Objective results indicate students are able to build a fully functional game engine" [P10]; "The distribution of responses and the mean (4.0) suggest students prefer" [P115]; "shown by an 89% completion rate" [P101]; "The responses here complement the results" [P111].
- One-sentence fingerprint (verbatim):
  1. "Also, it must be kept in mind that a game engine, even a small one, is a large programming effort" [P33]
  2. "there is no way to “hide” behind a more experienced teammate." [P59]
  3. "Games all end up with a rather “retro” look and feel, which suits many hacker-types quite well." [P38]
  4. "Since in-class lectures are only 4 hours a week, with no assigned reading" [P112]
  5. "The code base affords many opportunities for advanced computer science topics, also." [P120]
