# Voice: Teaching Network Game Programming with the Dragonfly Game Engine (C-Jour-2015_dragonfly-networking)
claypool_first | 2015 | Syllabus Journal - Special Issue on Teaching with and about Video Games
## A. Section by section
### Abstract
- Moves in order:
  - Trend: networking is essential for game programmers.
  - Traditional approach: toy programs, no time for a real application.
  - Alternative: engine with built-in networking, but shallow.
  - Need: a toolkit with three numbered properties.
- Sentence shapes: "The growth in connectivity and capacity" / "Traditionally, learning network programming in" / "These programs help in learning" / "An alternative that does allow" / "What is needed is". Present perfect then present tense; active with abstract subjects; long sentences (30-50 words); numbered list inline "1) ...; 2) ...; and 3) ...". No numbers beyond list markers.
- Templates:
  - {Trend} has made {skill} an essential skill for {group}.
  - Traditionally, {practice} involves {x}, possibly {y}.
  - What is needed is {a toolkit} that allows {user} to {task}, which would: 1) {a}; 2) {b}; and 3) {c}.
- Quotes: "What is needed is a toolkit that allows the aspiring network game programmer to design and implement network programs from scratch" [P1]; "This toolbox paper presented Dragonfly Wings" [P75].
### Introduction
- Moves in order: absent as a heading; syllabus-style Synopsis (one sentence), Goals (bullets), Objectives (bullets), and Overview (one paragraph) serve as the introduction.
- Sentence shapes: "Students extend the Dragonfly" / "Dragonfly is a text" / "While it is a full" / "In this project, students remedy" / "Once networking is implemented and". Present tense, students as actor, bullets begin with bare verbs (Gain, Acquire, Understand, Realize, Implement).
- Templates:
  - Students extend {engine} with {feature} and create {game}.
  - While it is {strength}, it does not provide {gap}.
  - In this project, students remedy that by {task}.
- Quotes: "Students extend the Dragonfly game engine with network support" [P2]; "In this project, students remedy that by designing and implementing network support" [P5].
### Related work
- Moves in order: absent. Prior work appears only as two inline citations ([2] building an engine in WPI classes; [1] latency compensation).
- Sentence shapes: "The approach of building an engine has been used successfully in classes at Worcester Polytechnic Institute [2]." Present perfect passive, citation at sentence end, cited work is own lab's.
- Templates:
  - The approach of {x} has been used successfully in {setting} [{n}].
  - Extensions could include {technique} [{n}].
- Quotes: "The approach of building an engine has been used successfully in classes at Worcester Polytechnic Institute [2]." [P72]
### Methodology or system
- Moves in order: tutorial prerequisite; class design (NetworkManager, EventNetwork); step lists with system calls; Sentry object; game design requirements; serialization; guidelines; message format; hints; submission; grading rubric.
- Sentence shapes: "The method send() sends" / "Upon startup(), the NetworkManager" / "Students must create two" / "A recommended design includes creating" / "Instead, the second, recommended option". Present tense, active, class or method names as subject, "students" as agent; modals "can", "may", "should", "must"; code names in running text; parentheses for "e.g.," examples and system calls; sentences 15-35 words.
- Templates:
  - The method {m}() {verb} {object} (using the {call}() system call).
  - There are at least two options for {x}. The first is {a}. Instead, the second, recommended option is {b}.
  - {Condition}, {symptom}. The fix is typically to {remedy}.
  - By having {x} first, the {actor} can {benefit}.
  - Note! Make sure {requirement}. Failure to do so will result in {penalty}.
- Quotes: "Receive is non--blocking, so if there is no data pending, the method does not block but returns." [P16]; "Saucer Shoot 2 ... can, and should, make extensive use of the existing Saucer Shoot game." [P20]; "TCP is a stream--based protocol." [P43]
### Results or analysis (Assessment)
- Moves in order: course context and demographics; grade distribution; for each survey question quote the item, point to the figure, define axes once, state mode and mean, interpret; open-response counts; comment groupings.
- Sentence shapes: "Question 1: ..." / "Figure 2 depicts the distribution" / "The responses vary, with" / "Here, the responses are" / "Most of the students spent". Past tense for what students did and how data were gathered ("were obtained"), present tense for what figures show and what results suggest; passive for method ("were distributed and filled out"); short parenthetical means; 1-2 numbers per sentence.
- Templates:
  - Question {n}: "{item}". Figure {k} depicts the distribution of responses to question {n}.
  - Here, the responses are {even more positive}, with the mode being "{label}" and the mean of {m}.
  - The responses here suggest {benefit}.
  - Since {expectation}, this seems {appropriate} and should be manageable for most students.
- Quotes: "The distribution of responses is heavily skewed to the right (the mean is 4.3)" [P66]; "The blue asterisk (*) shows the mean numeric response." [P63]; "Again, students provided a variety of answers" [P69].
### Discussion
- Moves in order: course-level caveat (prerequisites); implication for curriculum; suggested pairing with engine-building course; time fit; proposal of milestones and grade ceilings.
- Sentence shapes: "The assessment of Dragonfly Wings" / "Introducing Dragonfly Wings in an introductory" / "Viewing and modifying the Dragonfly" / "Such students may have a tendency" / "The net result could help". Present tense with heavy modals (may, could, would); gerund subjects; sentences 25-40 words.
- Templates:
  - {Gerund phrase} may benefit {x} more than reported in this paper.
  - {Project} fits well as {format}, but {problem}.
  - {Fix} may help {group} {goal}.
  - The net result could {benefit}.
- Quotes: "Intermediate due dates (e.g., after the Dragonfly tutorial) as a milestone may help students start early" [P73]; "may benefit understanding of networking more than reported in this paper" [P71].
### Limitations
- Moves in order: no separate section; limits are folded into Assessment and Discussion (one course, upper-level students, subjective responses).
- Sentence shapes: "Dragonfly Wings was used in" / "While this is a subjective opinion". Plain, brief, past tense for the offering.
- Templates:
  - {Project} was used in {one course} so far, in {term}.
  - While this is a subjective opinion, the results are encouraging.
- Quotes: "Dragonfly Wings was used in one course so far, in Spring 2014." [P59]
### Conclusion and future work
- Moves in order: general claim about need; self-summary "This toolbox paper presented"; assessment summary with time fit; future work as two sentences.
- Sentence shapes: "Aspiring computer programmers, in general," / "This toolbox paper presented" / "Assessment of Dragonfly Wings in" / "Future work could include" / "Extensions to the project could". Past tense only for "presented"; present for findings; "could" for future.
- Templates:
  - This {paper type} presented {name}, {one-clause description}.
  - Assessment of {name} in {setting} shows {x} and greatly helps {y}.
  - Future work could include {x}. Extensions to the project could include {y} and {z}.
- Quotes: "Future work could include applying the project as part of a two--course sequence" [P77]; "Time requirements of about 25 hours make the project suitable" [P76].
## B. Results reporting
- How a figure or table is brought in and read:
  - Quote the item; "Figure N depicts the distribution of responses to question N"; define axes and glyphs on first figure only ("with axes and trendlines as for Figure 2" afterwards); give mode and mean; interpret in a following clause.
  - Example 1: "Figure 3 depicts the distribution of responses to question 2, with axes and trendlines as for Figure 2." [P64]
  - Example 2: "Table 3 lists the grades students earned for their Dragonfly Wings projects" [caption extract]
- Distinct formats for statistics and numbers:
  - Mean in parentheses: "(the mean is 4.3)" [P66]
  - Mean as noun phrase: "the mean of 3.9" [P64]
  - Mean after statement: "(mean of 4.3)" [P67]
  - Fractions: "about 1/3 of the class" [P63]; "about 3/4 of the responses" [P65]
  - Rough percentages: "(about 70%)" [P60]; "About 20% completed the project" [P61]
  - Counts: "(13 times and 6 times, respectively)" [P68]
  - Scale: "5--point scale" [P62]; mode as quoted label: "the mode being \"agree\"" [P64]
- Tense, person and hedging in results: present tense for what the figure shows, past for survey method; no "we"; hedges "suggest", "seems", "about", "nearly all"; statement before a number is the item and figure; after a number comes an interpretation ("suggesting the project work significantly helps").
- Number load: values in prose, figures and tables carry full distributions; typically 0-2 numbers per sentence. Most number-dense prose sentence: "Students provided a variety of answers, but \"object synchronization\" and \"C++\" appeared the most (13 times and 6 times, respectively)." [P68]
## C. Characteristic words
1. "As such," - "As such, both a game client and a game server have a Network Manager." [P8]
2. "However," - "However, for this project, since the NetworkManager is implemented in game code" [P19]
3. "Instead," - "Instead, the second, recommended option is" [P32]
4. "Furthermore," - "Furthermore, the tutorial game, Saucer Shoot, serves as the basis" [P6]
5. "Since" (reason subordinator) - "Since the requirements for this project are only for a two--player game" [P8]
6. "while" (concessive) - "While it is a full--featured game engine" [P5]
7. "typically" - "typically do not allot sufficient time" [P1]
8. "e.g.," in parentheses - "(e.g., libnetwork.a)" [P7]
9. "can be / may be" - "can be most easily done by a \"sentry\" object" [P19]
10. "should" - "messages should be written to the Dragonfly logfile" [P42]
11. "Note" - "Note, in theory, having the same random seeds" [P32]
12. "in general / in particular" - "Aspiring game programmers, in particular, need" [P74]
13. "suggest" - "The responses here suggest a real, if initially unintended, benefit" [P65]
14. "appropriate" - "handled as appropriate by game objects" [P32]
15. "students" as person noun - "Students implement socket code and network management code" [P75]
16. "whereupon" - "whereupon match() parses the string" [P28]
17. "hence" - "and, hence, behave largely as if they are part of the engine" [P7]
18. "the counterpart / complimentary method" - "The counterpart method, deserialize()" [P25]
19. "Again," / "Here," - "Here, the responses are even more positive" [P64]
20. "about" before quantities - "about 25 hours of total work" [P67]
## D. Against the reference profiles
- Person noun | matches advisor (and neither exactly) | "Students" throughout; "users" absent; "students" about 60+ times.
- "we" per 1k | matches neither | zero "we" and zero "our" in the body.
- Related work tense | matches advisor | present perfect "has been used successfully" [P72].
- Own earlier work | matches advisor | cited in third person as "classes at Worcester Polytechnic Institute [2]".
- Caption style | matches advisor | "Table 2: Grade breakdown for Dragonfly Wings" noun phrase, no final period.
- Definition before use | matches advisor | "also known as marshalling" defined before use; axes defined in first figure paragraph (mixed).
- Conclusion future work | matches advisor | "Future work could include ..." (but not "Our future work is").
- Headline N | matches neither | "an enrollment of 31" (digits, not spelled out).
- Descriptives | matches advisor | "(mean of 4.3)" without SD.
- Effect sizes | matches advisor | none.
- "since" per 1k | matches advisor | "Since the requirements for this project are only for a two--player game" [P8]; about 8 uses in about 3,700 words.
- "while" per 1k | matches advisor | "While it is a full--featured game engine" [P5]; "While this is a subjective opinion" [P66].
- Past-tense verb share | matches advisor | mostly present tense; past only in assessment methods.
- Transition-initial sentences | matches advisor | "However," "Furthermore," "Instead," "Again," about 10 of about 200 sentences.
- Oxford comma share | matches student | "Agree" and "Strongly Agree" no; lists like "serialize, send, receive, and then deserialize" use it (rough count, mixed).
- Roadmap | matches neither | absent.
- One-sentence paragraphs | matches advisor | many method paragraphs are one sentence (e.g., P15).
## E. If a writer with the student's habits imitated this paper
1. Would say "we designed and implemented"; this paper never uses "we" and writes "Students must create two classes".
2. Would say "players" or "participants"; this paper says "students" and "respondents".
3. Would report "M = 3.9, SD = ..."; this paper gives "the mean of 3.9" with no SD.
4. Would add effect sizes and tests; this paper uses none and says "suggesting".
5. Would use past tense for the design; this paper uses present tense and modals ("can", "should").
6. Would write fragment captions with final period; this paper uses "Table 2: Grade breakdown for Dragonfly Wings" with no period.
7. Would include a roadmap and numbered contributions; this paper has syllabus Goals/Objectives bullets instead.
8. Would spell "Thirty-one participants"; this paper writes "an enrollment of 31, 1/2 Juniors and 1/2 Seniors".
## F. Register and word choice
- Academic vocabulary:
  1. "allot" - "do not allot sufficient time"
  2. "afford" - "afford the deep knowledge such coding entails"
  3. "entails" - "the deep knowledge such coding entails"
  4. "undertakes" - "The accept() method undertakes setting up"
  5. "complimentary" (sic, for complementary) - "The complimentary method, connect()"
  6. "obviating" - "obviating the need for synchronization"
  7. "whereupon" - "whereupon match() parses the string"
  8. "authoritative" - "the host's authoritative game world"
  9. "subtle" - "Some of the guidelines above are subtle"
  10. "aspiring" - "the aspiring network game programmer"
  11. "remedy" - "students remedy that by designing"
  12. "inconsistencies" - "how inconsistencies between client and server game states are resolved"
  13. "at--risk" - "help identify \"at--risk\" students much earlier"
  14. "robust" - "provided in a robust, bug--free fashion"
  15. "marshalling" - "(also known as marshalling)"
- Nominal style:
  1. "the distribution of state in a virtual world" [P4]
  2. "Implementation of the EventNetwork class is fairly straightforward" [P18]
  3. "the distribution of responses to question 1" [P63]
  4. "distributed synchronization of Objects" [P55]
  5. "Such timed delivery of events is not currently supported" [P32]
  6. "the amount of time required and the learning curve" [P73]
  7. "providing an in--depth learning of networking materials" [P75]
  8. "latency compensation techniques" [P77]
- Plain spots:
  - "Note! Make sure all code is well--structured and commented." [P52]
  - "The toString() functions are self--explanatory." [P28]
  - "It also assumes an external naming service provides the IP address" [P10] (matter-of-fact tone)
- Verbs:
  - (a) authors/students do: implement, create, extend, design, work through, synchronize, serialize, register, handle, submit. Typical: "students remedy that by designing and implementing network support" [P5]; "Students implement socket code and network management code" [P75]; "Students provided a variety of answers" [P68]; "Students can use some creativity in providing new gameplay" [P21].
  - (b) data show: depicts, suggest, vary, appeared, indicated, skewed, shows, lists, represents, shows (the mean). Typical: "Figure 2 depicts the distribution of responses to question 1." [P63]; "The responses here suggest a real, if initially unintended, benefit" [P65]; "General groupings of comments/suggestions indicated students found" [P70]; "Assessment ... shows the project helps with understanding" [P76].
- One-sentence fingerprint:
  1. "Figure 2 depicts the distribution of responses to question 1." [P63]
  2. "Instead, the second, recommended option is to capture keystrokes normally at the client" [P32]
  3. "Note! Make sure all code is well--structured and commented." [P52]
  4. "While this is a subjective opinion, the results are encouraging" [P66]
  5. "Future work could include applying the project as part of a two--course sequence" [P77]
