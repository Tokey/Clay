# Anatomy: Teaching Network Game Programming with the Dragonfly Game Engine (C-Jour-2015_dragonfly-networking)
## 1. Study type and thinking process
- Study type: education (toolbox paper for a teaching journal) combined with tool/demo (a course project spec for a game engine extension) and a light classroom assessment (survey). Not a user study in the QoE sense.
- Research questions / goals (verbatim if stated, else inferred and marked "inferred"):
  - Stated as course goals [P3]: "Gain experience using fundamental networking code." "Understand the issues in distributing a shared, virtual world on multiple computers."
  - Stated need [P1]: "What is needed is a toolkit that allows the aspiring network game programmer to design and implement network programs from scratch"
  - Inferred RQ: does the Dragonfly Wings project improve students' understanding of networking, distributed systems, game engines and C++, at a manageable workload (about 25 hours)?
- Motivation chain:
  - Context: [P1] "The growth in connectivity and capacity of computer networks has made network programming an essential skill for game programmers."
  - Problem: traditional courses use toy network programs that do not give time to apply them in a game.
  - Gap: engines with built-in networking hide the code, so no in-depth understanding; no toolkit gives depth plus a game framework plus game context (three numbered desiderata).
  - This paper: Dragonfly Wings, students write network support ("wings") for the Dragonfly engine, then a two-player game (Saucer Shoot 2).
  - Approach: tutorial, NetworkManager and EventNetwork classes, game design with serialization and message formats, hints, submission, grading rubric.
  - Findings: one offering, Spring 2014, N = 31; about 80% passing, positive survey means (3.9 on Q2, 4.3 on Q4), about 25 hours expected.
  - Implications: suitable for a game development curriculum; add intermediate due dates; two-course sequence as future work.
- Design decisions with their stated justification:
  - NetworkManager as a separate library (libnetwork.a) | engine is immutable | "the engine is an immutable library, libdragonfly.a" [P7]
  - One socket only | two-player requirement | "Since the requirements for this project are only for a two--player game, one socket is sufficient." [P8]
  - EventNetwork carries no data | pull model | "The proposed design does not include the actual network data (although it could)" [P18]
  - Sentry object generates network events | manager lives in game code, not engine | "since the NetworkManager is implemented in game code, there needs to be a game object ... that generates network events" [P19]
  - Client sends keystrokes, host authoritative | avoids rolling back actions | "the second, recommended option is to capture keystrokes normally at the client but then send the keystrokes" [P32]
  - Only synchronize important Objects | decorations need no sync | "Stars, on the other hand, only provide decoration" [P30]
  - Size-first message format | lets client peek until whole message arrives [P38]
  - Intermediate due dates proposed | students procrastinate [P73]
- If a user study: not a controlled user study. Survey only: anonymous, in class at end of course, 7 questions (Q1-Q4 five-point agree scale "Strongly Disagree" to "Strongly Agree"; Q5 hours, five-point, each label 6 hours; Q6-Q7 open; final comments). N = 31 enrolled (1/2 Juniors, 1/2 Seniors, mostly CS), Distributed Computing Systems, Spring 2014. No compensation, no IVs, no counterbalancing, no practice rounds, no hardware spec, no exclusions stated. Project assigned over 2 weeks.
- Analysis actually performed: grade distribution (Table 3, percentages); per-question response histograms with mean marked by asterisk (Figures 2-6); modes and means quoted in prose; open responses tallied ("13 times and 6 times"); comment grouping into five themes. No inferential tests. Order: grades, then Q1 to Q7, then final comments, then discussion.
- How claims are scoped, generalized and hedged: heavy modals in the design sections ("can", "may", "should", "could"); results hedged with "suggest" ("The responses here suggest a real, if initially unintended, benefit"); admits subjectivity ("While this is a subjective opinion, the results are encouraging"); limits to one offering ("used in one course so far"); notes prerequisites may understate benefit ("may benefit understanding of networking more than reported in this paper").
## 2. Section-by-section move map
### Abstract - purpose: frame need and toolkit
[P1] Context-problem-gap-need: trend, traditional approach, alternative, requirement list | template: {Trend} has made {skill} essential for {group}. Traditionally, {practice}. These {items} help {x} but typically do not {y}.
### 2.1 Synopsis, Goals, Objectives (course-syllabus template headings)
[P2] One-sentence synopsis | template: Students extend {engine} with {feature} and create a {game} using the new {engine}.
[P3] Goals bullets (verb-initial: Gain, Acquire, Understand, Realize) | template: {Verb} {object}.
[P4] Objectives bullets (verb-initial: Implement, Design, Extend) | template: {Verb} {technical object}.
### 2.2 Overview
[P5] Define engine, state limitation, state student task, state sequence | template: {System} is {description}. While it is {strength}, it does not {limit}. In this project, students {task}.
### 2.3 Details
[P6] Tutorial prerequisite and tutorial game as basis | template: Students work through {tutorial}. Doing so helps {x}, as well as provides {y}.
### 2.3.1 Design of Dragonfly Networking
[P7] Name required classes, library note | template: Students must create {n} classes in support of {x} - a {A} and a {B}.
[P8] Describe NetworkManager role, inheritance, attribute, reference to Listing 1 | template: The {Class} handles {x}. As such, {consequence}. The class header file is provided in Listing 1.
[P9] Describe startup/shutdown/isConnected behaviour | template: Upon {method}(), the {Class} {action}.
[P10] Describe accept() and server conventions, then list intro | template: The {method}() method undertakes {x}. Inside {method}(), the following steps are done:
[P11] Numbered steps with "A relevant system call is X()." | template: {n}. {Imperative step}. A relevant system call is {call}().
[P12] connect() description and list intro | template: The complimentary method, {m}(), is invoked by {role} to {x}.
[P13] Numbered steps for connect | template: as P11
[P14] isConnected()/getSocket() | template: The method {m}() can be used by {role} to tell if {x}.
[P15] send() | template: The method {m}() sends data through {x} (using the {call}() system call).
[P16] receive(), non-blocking and peek option | template: {Receive} is non-blocking, so if {cond}, the method does not block but returns.
[P17] isData() with ioctl | template: The method {m}() checks if {x} using the {call}() system call.
[P18] Network event class | template: The {class} is a "message" that is communicated by {x} to all {y} that have registered.
### 2.3.2 Network Interactions
[P19] Hypothetical (if implemented in engine) versus project reality; Sentry object | template: If {X} was actually implemented in {Y}, it would be {z}. However, for this project, since {w}, there needs to be {object}.
### 2.4 Design of Saucer Shoot 2
[P20] Reuse existing game, required vs optional features | template: {Game} can, and should, make extensive use of {existing}. This means {x}.
[P21] Functional requirement and creative latitude | template: For functionality, what {Game} requires is {x}. Students can use some creativity in {y}.
[P22] Enumerated design decisions | template: There are many decisions that must be made in {task}, including: 1) {a}; 2) {b}; and 3) {c}.
[P23] Define serialization, point to Listing 3 | template: A significant task in {x} is {y}. This is often done through {term} (also known as {alias}), wherein {definition}.
[P24] serialize() with example | template: The method {m}() produces {x}. For example, {example}. By default, {default}, unless {exception}.
[P25] deserialize() | template: The counterpart method, {m}(), takes in {x} and parses it into {y}.
[P26] isModified() | template: The method {m}() queries {x} to see if {y}.
[P27] Derived classes must implement own versions; Listing 4 | template: Any derived classes (e.g., {x}) need to implement their own versions of {m} in order to {y}.
[P28] Utility functions explanation | template: The {m}() method looks for {x}. The first call to {m}() should be made with {y}, whereupon {z}.
[P29] Lead-in to bulleted suggestions | template: There are many choices as to {x}. However, some suggestions that are relevant for many {y} are as follows:
[P30] Bullet: sync only important objects, points to Table 1 | template: Only synchronize "important" Objects. For example, {ex}. Some guidelines are shown in the Table 1 below:
[P31] Explanation of subtle guideline (Explosions) | template: Some of the guidelines above are subtle, such as {x}. These could be handled by {a}. However, it can also be handled by {b}.
[P32] Random seeds note; player input options | template: There are at least two options for {x}. The first option is {a}. However, this requires {b}. Instead, the second, recommended option is {c}.
[P33] Bullet: Host, Client, Sentry design | template: A recommended design includes creating a {A} object that runs on {x} and a {B} object that runs on {y}.
[P34] Sub-bullets: operational sequence | template: Once connected, the host creates {x}. Each game step, the {obj} polls {y}.
[P35] Bullet: message format | template: A message format (a core component of any {x}) should be designed ahead of time.
[P36-P37] Field list for format | template: {field}: {description}, as {type}.
[P38] Rationale for size first | template: By having the size first, the Client can {x}.
[P39] Message type check | template: After pulling the message from {x}, the {y} can be checked subsequently.
### 2.5 Hints
[P40-P49] Ten one-paragraph hints, each a fact plus remedy | template: {Condition}, {symptom}. Instead, {remedy}. / For {reason}, {X} may be needed. / To smooth out {x}, it may be effective to {y}.
### 2.6 Submission
[P50-P52] Deliverables list; "Note!" warnings | template: Assignments are to be submitted {how}. All submissions must include the following:
### 2.7 Grading
[P53-P56] Table 2 intro; category definitions in quoted names | template: The "{Category}" category {includes} {x}.
[P57-P58] Rubric by score band | template: [{hi}-{lo}] The submission {judgement}. {features}.
### 3 Assessment
[P59-P60] Course context, enrollment, demographics | template: {Project} was used in {n} course so far, in {term}.
### 3.1 Grades
[P61] Grade summary with approximate shares | template: All passing grades ({def}, about {p}%) met {x}. About {p}% {outcome}.
### 3.2 Student Responses
[P62] Method of survey and scale | template: Subjective responses ... were obtained by anonymous surveys, distributed and filled out during class time.
[P63] Q1 quoted, figure reading legend, result | template: Question {n}: "{text}". Figure {k} depicts the distribution of responses to question {n}. {Axes legend}. The responses {descr}.
[P64] Q2 | template: Figure {k} depicts ..., with axes and trendlines as for Figure 2. Here, the responses are even more positive, with ...
[P65] Q3 | template: The responses here suggest {interpretation}.
[P66] Q4 | template: The distribution ... is heavily skewed to the right (the mean is {m}), with nearly all students believing ...
[P67] Q5 with expectation comparison | template: Since {expectation}, this seems appropriate and should be manageable for most students.
[P68-P69] Open responses counted | template: Students provided a variety of answers, but "{x}" appeared the most ({n} times).
[P70] Final comments, five numbered groupings in one sentence | template: General groupings of comments/suggestions indicated students found: 1) {a}; 2) {b} ...
### 3.3 Discussion
[P71] Course-level caveat and implication | template: The assessment ... was for {x}, so {y}. {Intro class} may benefit ... more than reported in this paper.
[P72] Suggested pairing with engine-building course, citation | template: {X} may help with {y}. This could best be done if {z}. The approach ... has been used successfully in classes at {inst} [2].
[P73] Time fit and recommended modification | template: {Project} fits well as {x}, but {problem}. {Fix} may help {y}.
### 4 Conclusion
[P74] General claim about need | template: Aspiring {group}, in general, need {x}. Aspiring {subgroup}, in particular, need {y}.
[P75] Self-summary of paper | template: This toolbox paper presented {name}, {description}.
[P76] Assessment summary | template: Assessment of {name} in {course} shows the project helps with {x}.
[P77] Future work | template: Future work could include {x}. Extensions to the project could include {y}.
## 3. Signature phrasing (verbatim)
### section openers
- "Dragonfly is a text--based game engine, primarily designed to teach about game engine development." [P5]
- "Students work through the Dragonfly tutorial available online through the Dragonfly Web page" [P6]
- "Students must create two classes in support of Dragonfly networking" [P7]
- "The Network Manager handles the internals of a game's network connection." [P8]
- "Dragonfly Wings was used in one course so far, in Spring 2014." [P59]
- "Aspiring computer programmers, in general, need a solid foundation in networking" [P74]
### paragraph openers
- "Upon startup(), the NetworkManager initializes the socket to --1" [P9]
- "The method send() sends data through the connected socket" [P15]
- "There are many decisions that must be made in implementing an architecture for a multiplayer game" [P22]
- "A significant task in synchronizing states in a network game" [P23]
- "Subjective responses from the students themselves were obtained by anonymous surveys" [P62]
- "Viewing and modifying the Dragonfly game engine source code may help with understanding" [P72]
### transitions
- "As such, both a game client and a game server have a Network Manager." [P8]
- "However, for this project, since the NetworkManager is implemented in game code" [P19]
- "Instead, the second, recommended option is to capture keystrokes normally at the client" [P32]
- "Furthermore, the tutorial game, Saucer Shoot, serves as the basis for the required two--player game" [P6]
- "Here, the responses are even more positive" [P64]
- "Again, students provided a variety of answers" [P69]
### introducing figures/tables
- "Figure 2 depicts the distribution of responses to question 1." [P63]
- "with axes and trendlines as for Figure 2" [P64]
- "Some guidelines are shown in the Table 1 below:" [P30]
- "An approximate breakdown of grades is as follows in Table 2:" [P53]
- "Table 3 lists the grades students earned for their Dragonfly Wings projects" [caption extract]
- "The class header file is provided in Listing 1." [P8]
### reporting results and numbers
- "Each bar represents the percentage of respondents that gave the indicated numeric score." [P63]
- "The blue asterisk (*) shows the mean numeric response." [P63]
- "the mode being \"agree\" and the mean of 3.9 suggesting the project work significantly helps" [P64]
- "Most of the students spent over 24 hours on the project (mean of 4.3)." [P67]
- "\"object synchronization\" and \"C++\" appeared the most (13 times and 6 times, respectively)." [P68]
- "About 20% completed the project (B or C grade), having some networking and game elements working" [P61]
### statistical reporting
- "The distribution of responses is heavily skewed to the right (the mean is 4.3)" [P66]
- "with about 1/3 of the class finding the project benefits their understanding of networking" [P63]
- "about 3/4 of the responses positive" [P65]
- "Demographics followed those of the university as a whole, predominantly male (about 70%) and white (also about 70%)." [P60]
### describing the game/system
- "The Network Manager handles the internals of a game's network connection." [P8]
- "Its main private attribute is a connected socket." [P8]
- "Receive is non--blocking, so if there is no data pending, the method does not block but returns." [P16]
- "The players each control one of the two space ships on the left, firing missiles at the saucers" [Fig 1 caption]
- "The network event is a \"message\" that is communicated by the NetworkManager to all Objects" [P18]
### describing procedure/participants/hardware
- "The course was Distributed Computing Systems with an enrollment of 31, 1/2 Juniors and 1/2 Seniors" [P59-60]
- "distributed and filled out during class time at the end of the course" [P62]
- "responses are provided on a 5--point scale, with each label representing 6 hours" [P67]
- "Since the project was assigned over a 2--week period and the expectation was about 25 hours" [P67]
### citing prior work
- "The approach of building an engine has been used successfully in classes at Worcester Polytechnic Institute [2]." [P72]
- "students implement the Dragonfly engine in the first course [2]" [P77]
- "implementations of latency compensation techniques [1]" [P77]
### hedging/limiting
- "may benefit understanding of networking more than reported in this paper" [P71]
- "While this is a subjective opinion, the results are encouraging" [P66]
- "The responses here suggest a real, if initially unintended, benefit" [P65]
- "this seems appropriate and should be manageable for most students" [P67]
### limitations
- "Dragonfly Wings was used in one course so far, in Spring 2014." [P59]
- "so students had already done some network programming" [P71]
- "the single due date can be problematic for some students" [P73]
### future work
- "Future work could include applying the project as part of a two--course sequence" [P77]
- "Extensions to the project could include implementations of latency compensation techniques [1]" [P77]
### conclusion closers
- "Time requirements of about 25 hours make the project suitable for a several--week assignment" [P76]
- "This toolbox paper presented Dragonfly Wings, a networking project that extends the Dragonfly game engine" [P75]
### abstract sentences
- "Traditionally, learning network programming in college courses involves making toy network programs, possibly built from scratch." [P1]
- "What is needed is a toolkit that allows the aspiring network game programmer to design and implement network programs from scratch" [P1]
- "Students extend the Dragonfly game engine with network support and create a two--player, 2d shoot 'em up game" [P2]
## 4. Figures and tables
- Figure 1 | Section 2.4 | screenshot of game | two ships left, saucers right, score boxes top | caption "SCREENSHOT OF POSSIBLE SAUCER SHOOT 2 IMPLEMENTATION" noun phrase, no final period, all caps, plus a descriptive sentence ("The players each control one of the two space ships...") | text: no explicit reference found in extracted prose; caption carries "Figure 1 depicts a screen shot of a possible Saucer Shoot 2 implementation." | placed near end of 2.4 after first mention context.
- Table 1 | 2.4 | table of objects vs sync | Objects vs whether synchronized | "Table 1: Synchronization for Objects in Saucer Shoot 2" noun phrase, no period | "Some guidelines are shown in the Table 1 below:" | after reference.
- Table 2 | 2.7 | grade breakdown table | category vs points | "Table 2: Grade breakdown for Dragonfly Wings" noun phrase, no period | "An approximate breakdown of grades is as follows in Table 2:" | after reference.
- Table 3 | 3.1 | grade counts table | letter grades in columns, overall percentage bottom row | "Table 3: Grades earned for Dragonfly Wings projects" | "Table 3 lists the grades students earned for their Dragonfly Wings projects, broken down by the number of each letter grade" | after reference.
- Figure 2 | 3.2 | bar chart (response distribution), blue asterisk for mean | x numeric response, y percent of responses | "FIGURE 2: QUESTION 1" (label only, all caps, no period) | "Figure 2 depicts the distribution of responses to question 1." | after the paragraph.
- Figures 3-6 | 3.2 | same bar charts | same encoding | "FIGURE 3: QUESTION 2" ... "FIGURE 6: QUESTION 5" | "with axes and trendlines as for the previous figures" | after reference.
- Listings 1, 3, 4 | 2.3.1, 2.4 | code listings of class headers | n/a | not captured | "Dragonfly provides several built--in methods for the Object class to make this easier, shown in Listing 3." [P23] | after reference.
## 5. Numbers, units and statistics conventions
- Units: "25--hour", "2--week", "24 hours", "6 hours", "5--point scale" (hyphenated as compound adjective; PDF doubles the hyphen). No ms or other measurement units.
- Counts as numerals: "31", "13 times and 6 times, respectively". Fractions and rough percentages: "1/2 Juniors and 1/2 Seniors", "about 1/3", "about 3/4", "about 80%", "about 70%". "about" precedes nearly all proportions.
- Means: one decimal, in parentheses: "(mean of 4.3)", "(the mean is 4.3)", "the mean of 3.9". No SD, CI, or per-item N.
- Test reporting: none. No p-values, effect sizes.
- Significance wording: informal "significantly helps" [P64] with no test (colloquial use).
- Quoted survey items in double quotation marks with "Question N:" prefix: Question 1: "The project helped me better understand networking".
- Scale labels quoted: "Strongly Disagree", "Disagree", "Neutral", "Agree" and "Strongly Agree".
- Terms "mode" and "mean" used for describing Likert distributions, with "skewed to the right".
- Section references as "Section 2.1.2", "Section 2.7"; citations numeric brackets [1], [2].
## 6. Notable absences (things this paper never does)
- No related work section; citations only two ([1], [2]).
- No Introduction in the usual sense; abstract is followed by syllabus-style template headings.
- No numbered RQs or contribution list; no roadmap sentence.
- No inferential statistics, no SD, no CI, no effect sizes, no p-values.
- No limitations section (limits are embedded in 3.3 Discussion).
- No hardware description, no compensation, no consent or IRB statement.
- No "we" or "our" in the body at all; students are the subject ("Students ...").
- No first-person description of the authors' own work; "This toolbox paper" in the conclusion.
- No explicit Methods heading; design is described as the project spec.
- No acknowledgements or data availability in the extracted text.
## 7. The 12 most specific rules an imitator must follow
1. Write instructions and descriptions with the subject "Students" or the named class; never "we" (zero uses in the body).
2. Give each API method one paragraph opening "The method X() ..." and end with a system-call parenthetical "(using the send() system call)".
3. Use numbered lists in which each step ends with the sentence "A relevant system call is X()."
4. Introduce each result figure as "Figure N depicts the distribution of responses to question K." and then state the axes, bar and asterisk meaning once, later "with axes and trendlines as for Figure 2".
5. Prefix every survey result paragraph with "Question N:" and the item in double quotes.
6. Report summary stats sparsely: mode, mean to one decimal in parentheses, and fractions with "about" ("about 3/4").
7. Interpret each result in the same sentence with "suggest", "encouraging", "appropriate"; concede subjectivity ("While this is a subjective opinion").
8. Use contrast pivots "However," and "Instead, the second, recommended option is ..." to present design alternatives.
9. Use modal hedges "can", "may", "should", "could" in design advice; use "must" only for requirements.
10. Caption tables as "Table N: noun phrase" with no final period; figures as ALL-CAPS labels.
11. Cite sparsely with numeric brackets after a claim ("[2]"); one citation per prior-work claim.
12. End with a conclusion of four paragraphs: need, "This toolbox paper presented ...", assessment summary, then "Future work could include ..." as the final paragraph.
