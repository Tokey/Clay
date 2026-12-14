# Voice: An Open Source Laboratory for Operating Systems Projects (C-Conf-2001_fossil)
claypool_first | 2001 | Proceedings of the Innovation and Technology in Computer Science Education (ITiCSE) Conference

Note on the source: the text extraction is font-shifted (each character is offset by a fixed amount), so every quote below is decoded English. Counts are rough, from a close read of about 2,800 body words and about 46 body paragraphs. The paper has no separate abstract: [P1] carries the abstract label but reads as the introduction, and it continues into [P2]. Numbers inside brackets, such as "[N] students", did not survive extraction and are not recoverable.

## A. Section by section

### Abstract (absent as a heading; [P1] mislabeled)
- Moves in order: context, then program, then gap. [P1] sets the institution and the course (WPI, a single intro OS course, traditional topics, a general-purpose Unix lab). [P1] ends mid-sentence and [P2] completes it: the old course gave practical system-call exposure but "had not been able to provide an adequate hands-on experience with operating system internals" [P2].
- Sentence shapes: opens with the institution or the course, not with "We". Sentences run long (25-40 words). Mostly present tense for the course, past for the old course.
- Templates:
  - "{Institution} offers students an introductory {course} course." (fits any course description)
  - "Our {course} courses were successful in providing students a practical exposure to {topic}, but had not been able to provide {gap}." (fits)
- Quotes:
  - "offers students an introductory Operating Systems course" [P1]
  - "did not get an opportunity to even study let alone implement real operating systems code" [P3]

### Introduction ([P1]-[P5], with [P6]-[P10])
- Moves in order:
  - [P1]-[P2] context and the old course's limit.
  - [P3] the problem: a proprietary OS hides the source; a simulator "did not believe this was an improvement".
  - [P4] the open-source argument: Linux is becoming a commercial competitor, so students can experiment with production code.
  - [P5] safety requirement: root access makes each machine insecure, so it needs quick repair and firewalling.
  - [P6] related labs at three institutions as influences.
  - [P7] the gap: "we concentrate on enabling students to modify the operating system in an introductory course" [P7].
  - [P8] the approach and the lab's design (named "Free Open Source Laboratory (FOSS, henceforth called the Fossil lab)").
  - [P9] the performance theme, tied to a cited book.
  - [P10] expected impact and replicability.
- Sentence shapes: about 2 in 5 sentences open with "Our", "We", or "It is our expectation". Sentences are often 25-35 words, with a list in brackets or parentheses. Lists use a serial comma once in clear view: "process management, synchronization, and memory management" [P1].
- Templates:
  - "Our approach differs from these other {labs} in that we concentrate on {goal}." (about 16 words)
  - "A principal theme in {activity} is {aspect} where we examine {issues}." (about 16 words)
  - "{Institution} has served as a prime influence on our approach." (about 12 words)
  - "This approach to {topic} is espoused in a book by {authors}." (about 14 words)
- Quotes:
  - "Our approach differs from these other laboratories in that we concentrate on enabling students to modify the operating system in an introductory course." [P7]
  - "A principal theme in developing the course projects is a performance supplement where we examine performance issues" [P9]
  - "We believe the development of this dedicated lab will not only provides students opportunities to use" [P10]

### Related work (no heading; embedded in [P6]-[P9])
- Moves in order: name the labs and their sponsor ([P6]), then state the contrast ([P7]), then build on prior systems work ([P8]), then one book ([P9]).
- Sentence shapes: present or present perfect for the labs ("have served as", "These laboratories are"), passive for the book ("is espoused in a book", "which was commissioned by"). Citations come in brackets after the name, e.g. "(a) a Linux based lab at Auburn University developed with NSF support [CC]".
- Templates:
  - "{Lab} at {institution} {is/was} developed with {sponsor} support [{cite}]."
  - "{Our approach} builds upon this previous work in {area} to enhance our {course}."
- Quotes:
  - "Our approach builds upon this previous work in operating and distributed systems to enhance our introductory operating systems course" [P8]
  - "This approach to teaching operating systems is espoused in a book by Dowdy and Lowery" [P9]

### Methodology / system (the Fossil lab; [P11]-[P19])
- Moves in order:
  - [P11] roadmap: "Our approach involves three steps" (configure hardware and software; develop projects; evaluate impact).
  - [P12] configuration: hardware, plus the student who was employed for months and then stayed on as a teaching assistant.
  - [P13] design rationale: physically secure server, clients configured so root is hard to get.
  - [P14]-[P16] network: Ethernet links, port hubs, closet security, SSH-only connections, a private subnet.
  - [P17] software and account model: root account per group, a guest account, an admin account.
  - [P18] boot security: BIOS password, boot from hard drive first.
  - [P19] scripts: a bootable CD with full and kernel-only reinstall modes.
- Sentence shapes: method sentences are short and mostly active with "We" in the past tense for things done ("We developed software scripts", "We employed a graduate student"). Design rationale uses "designed to" and "configured so that". Passive for hardware descriptions ("The server and networking equipment are physically secure").
- Templates:
  - "Our approach involves three steps: {step one}; {step two}; and {step three}." (one-sentence roadmap)
  - "We developed software scripts to facilitate {task} as well as to support several different methods for {repair}." (about 18 words)
  - "The {component} is designed to provide {benefit} while still allowing {access}." (about 16 words)
- Quotes:
  - "We developed software scripts to facilitate the initial installation of each Fossil client" [P19]
  - "The clients are all on a private subnet while the Fossil server is on the main WPI network" [P16]
  - "Each student group is given the root password for one client" [P17]

### Projects (described inside the methodology; [P20]-[P24])
- Moves in order: [P20] course use and the debugging rule ("printk()"); [P21] project 1 (get students familiar with Linux); [P22] project 2 (scheduler; "fair share scheduling"); [P23] project 3 (a new event primitive, "worth twice the points"); [P24] project 4 (a virtual mailbox device driver).
- Sentence shapes: past tense for what the course had, present for the project purpose. Quotes the reason for a design choice after a comma-free "Since" clause.
- Templates:
  - "Since {constraint}, {students} were first briefed on {instruction}." (about 12 words)
  - "The first project was designed to get students familiar with the {system}." (about 13 words)
  - "{Students} studied {part} in depth to understand how it {function}." (about 14 words)
- Quotes:
  - "Since the majority of debuggers do not work at the operating system kernel level, students were first briefed on how to debug effectively" [P20]
  - "Students studied parts of the Linux scheduler in depth to understand how it decides on which process to run" [P22]

### Evaluation / results ([P25]-[P43])
- Moves in order:
  - [P25] the course was run once; grades were "comparable" to earlier courses; informal time-on-task question.
  - [P26] a one-line pointer to project descriptions online (no period).
  - [P27] median time per project similar, but "the variance was greater for the Fossil lab projects".
  - [P28] the evaluation design: TA feedback plus a survey compared with a non-Fossil class.
  - [P29] who the students were (mostly CS, a third other majors, mostly own PCs, few on Linux).
  - [P30] incidents: a crashed machine, compromised hard drives, reinstalls.
  - [P31] survey design and scale; the statement "Due to space constraints we only present the results from several key questions below".
  - [P32], [P34], [P37], [P38] each quote a survey statement verbatim.
  - [P33], [P35]-[P36], [P39] each interpret the quote just before ("From the above results ...", "This indicates ...", "it appears ...", "This is somewhat surprising ...").
  - [P40]-[P43] free-form comments, four short quotes, no commentary between them except a lead-in.
- Sentence shapes: past for what was done ("students were required", "We informally asked students"). Present for interpretation ("students feel", "it appears"). Quoted statements appear as separate one-sentence paragraphs. Interpretation sentences are 15-25 words and begin "From the above", "This", "However", or "Thus".
- Templates:
  - "From the above {results} {group} feel that {finding}." (about 14 words)
  - "This indicates that {change} did not detract from {baseline}." (about 14 words)
  - "From the above {responses} it appears that {system} achieved a primary goal in {goal}." (about 18 words)
  - "However the {system} course did have {group} {action} so this may have {effect}." (about 18 words)
- Quotes:
  - "From the above results students feel that both offerings of the course provide equal understanding of general operating system knowledge" [P33]
  - "This is somewhat surprising since both course offerings made about equal use of system calls from the user level" [P36]
  - "From the above two responses it appears that the Fossil lab achieved a primary goal in helping students" [P39]

### Discussion (absent as a heading; interpretation is folded into [P33], [P35]-[P36], [P39], [P45]-[P46])
- Moves in order: interpret the survey result; name the surprise; explain the surprise with a hedge ("so this may have added to their understanding" [P36]).
- Templates: "{Finding} may have {explanation}." Hedges are placed inside the clause, not as a separate sentence.

### Limitations (absent as a heading; weak limitations sit in [P25] and [P45]-[P46])
- Moves in order: admit scope ("Thus far we have only recently completed configuration", [P45]); label the evidence as preliminary ("Our preliminary evaluation suggests that students" [P45]); defer stronger evidence ("Further evaluation will prove critical" [P46]).
- Templates: "Thus far we have only {scope}." and "{Our} preliminary {evaluation} suggests that {group}."

### Conclusion and future work ([P44]-[P46])
- Moves in order: [P44] restate the trend and the contribution ("In this work we have presented the configuration and evaluation of the Fossil lab"); [P45] scope and preliminary claim; [P46] future work, which is also the next offering and a closer analysis of grades.
- Sentence shapes: present perfect for what has been done ("we have used", "we have presented"). Future work is written as "we intend to" plus an infinitive, and "Further evaluation will prove critical". Not "Future work could ...".
- Templates:
  - "In this work we have presented the {contribution} an unrestricted yet safe environment for {group}." (about 18 words)
  - "In particular we intend to explore {method} including {detail}." (about 14 words)
- Quotes:
  - "The increasing popularity of today's open source operating systems provide the opportunity for students" [P44]
  - "In particular we intend to explore other methods of evaluating the impact of the course" [P46]

### Acknowledgments and references ([P47]-[P53])
- Plain, one line per citation, acknowledges two teaching assistants by name. Not part of the voice.

## B. Results reporting
- How a result is brought in, step by step (no figures or tables in the text):
  1. Name the survey and its scale, in one sentence: "Students provided numeric answers to statements based on their agreement" [P31].
  2. Label the two groups ("'Traditional' represents student agreement in the earlier offering" [P31]).
  3. Quote the statement verbatim in its own one-sentence paragraph ([P32], [P34], [P37], [P38]).
  4. Interpret it in the next paragraph with "From the above ..." plus "appears", "feel", or "indicates" ([P33], [P39]).
  5. Add a caveat or a surprise with a hedge ([P36]).
- Every distinct format used for statistics and numbers (each once):
  - Likert scale with verbal anchors and quoted labels: "'1' indicated they strongly disagree with the statement" [P31]
  - Median plus a qualitative spread: "the median amount of time spent on projects was about the same" [P27]
  - Grade comparison as a verbal verdict: "was comparable to the breakdown of grades" [P25]
  - Respondent count, but the digits were lost in extraction ("[N] students responded") [P31]
  - Weight stated in words: "worth twice the points of the other projects" [P23]
- Tense, person, hedging in results: past tense for the course and survey events; present tense for interpretation. "We" is the analyst ("We further evaluated the effectiveness of the Fossil lab" [P28]; "we only present the results" [P31]). Hedges are "appears", "may have", "somewhat surprising", "suggests", and "preliminary". Before a number: the scale is explained first. After a number: a verbal verdict ("equal understanding", "did not detract").
- Number load:
  - Numbers live mostly in the prose as scale digits in quotes and as spelled-out counts ("a dozen", "a third", "twice"), not in tables.
  - A typical results sentence carries 0-1 numbers. Several sentences carry none.
  - Most number-dense prose sentence: "The Fossil lab has Intel Pentium III 800 MHz desktop computers and server" [P12].

## C. Characteristic words (non-topic)
1. "since" (causal, about 3 in the body: "since they can be unstable" [P5]; "Since the majority of debuggers" [P20]).
2. "while" (contrastive/concurrent: "while still allowing access to the Internet" [P13]).
3. "Thus" (transition: "Thus far we have used the Fossil lab" [P25]).
4. "However" (contrast: "However the Fossil lab course did have students implement" [P36]).
5. "Moreover" (addition: "Moreover a superuser can infiltrate the network" [P5]).
6. "Lastly" (final item: "Lastly the outside campus is protected" [P8]).
7. "In addition" (addition: "In addition the clients are configured" [P13]).
8. "From the above" (result reference: "From the above results" [P33]).
9. "Due to space constraints" (scope: [P31]).
10. "Here we provide" (signpost: "Here we provide a small excerpt" [P40]).
11. "This indicates" (interpretation: [P33]).
12. "it appears" (hedged interpretation: "it appears that the Fossil lab achieved" [P39]).
13. "may have" (hedge: "this may have added to their understanding" [P36]).
14. "somewhat" (hedge/intensifier: "This is somewhat surprising" [P36]).
15. "perhaps" (hedge: "perhaps even additional tests" [P46]).
16. "preliminary" (hedge on claims: "Our preliminary evaluation suggests" [P45]).
17. "we intend to" (future work: [P46]).
18. "the students" and "students" as the person noun (about 40 uses; "students" is the only person noun for the learners).
19. "dedicated" (adjective for the lab: "this dedicated lab" [P10]).
20. "a large piece of" (metaphor for scale: "a large piece of systems software" [P8]).

## D. Against the reference profiles
- Mean sentence length | matches advisor | long, mostly 20-35 words; rough mean around 24, not counted exactly
- Short sentences (share) | matches advisor | few under 10 words (about 6 of 95 sentences, rough)
- One-sentence paragraphs | matches advisor | about 15 of 46 body paragraphs, many of them quoted survey statements ([P32], [P34], [P37], [P38])
- "we" per 1k words | matches neither | about 15-18 "we" in the body, roughly 5-6 per 1k, above both profiles; "We developed", "we concentrate", "we examine"
- "our" per 1k words | matches advisor | about 12-15 "our" in the body, roughly 4 per 1k; "Our approach" leads [P6]-[P11]
- Past-tense verb share | matches student | past dominates [P20]-[P31]; "students were required", "We informally asked"
- Present-tense verb share | matches student | present dominates the intro and the interpretation paragraphs ([P1]-[P10], [P33], [P39])
- Related work tense | matches advisor | present or present perfect: "have served as prime influences" [P6]; "is espoused in a book" [P9]
- Own earlier work | matches neither | no own prior paper is cited; the "previous work" in [P8] is general systems work
- Hedges per 1k | matches neither | about 10 hedges in about 2,800 words (roughly 3-4 per 1k), below both profiles; "may have", "appears", "somewhat", "preliminary"
- Subordinator-initial sentences | matches advisor | rough, about 5 of 95 ("Since the majority of debuggers" [P20]; "Since both course offerings" [P36])
- Transition-initial sentences | matches neither | higher than both: "Thus", "However", "Moreover", "Lastly", "In addition", "From the above", "Thus far" recur (about 10 of 95)
- "since" per 1k | matches advisor | about 3 uses, roughly 1 per 1k; "since they can be unstable" [P5]
- "while" per 1k | matches neither | about 4-5 uses, roughly 1.6 per 1k, below both; "while students implement operating system code" [P3]
- Citation rate per 1k | matches neither | about 10 citations in about 2,800 words, roughly 3.5 per 1k, below both
- Oxford comma share | matches advisor | one clear serial Oxford comma ("process management, synchronization, and memory management" [P1]); too few lists for a rate
- Spaced units per 1k | matches neither | one instance ("800 MHz" [P12]), too few to rate; below both
- Effect sizes | matches advisor | none reported; no test, no effect size
- Definition before use | matches student | inline, inside the same sentence: "the Free Open Source Laboratory (FOSS, henceforth called the Fossil lab)" [P8]
- Conclusion future work | matches neither | "we intend to explore other methods of evaluating the impact" [P46]; not "Future work could" and not "Our future work is to"
- Roadmap | matches both | one sentence introducing three steps: "Our approach involves three steps" [P11]; separators unclear in extraction
- Method sentence about the design | matches student | active past "We developed software scripts" [P19] and "We employed a graduate student" [P12]
- Nominalizations per 1k | matches advisor | rough, dense in [P8], [P44], [P12], [P25]; "development", "implementation", "configuration", "evaluation" recur
- Numbers per 100 words | matches neither | about 2-3 numbers per 100 words including spelled-out counts; the digit count is low

## E. If a writer with the student's habits imitated this paper
1. Would write "we" in almost every sentence. This paper does use "we" often ("we concentrate", "we examine", "we have presented"), but its "we" is tied to a specific action, and it avoids "we" in its discussion and conclusion sentences. Use "we" as the agent of a concrete action, not as a filler subject.
2. Would use "Since" and "while" as signposts too often. Here they are rare and used for a reason ("Since the majority of debuggers do not work at the operating system kernel level" [P20]). Keep them scarce.
3. Would hedge with "may" and "could" everywhere. This paper hedges with a few targeted words ("appears", "may have", "somewhat") and states the rest flatly ("Our approach differs from these other laboratories" [P7]).
4. Would write survey results as a number first. Here the verbatim statement comes first, in its own paragraph, and the interpretation follows as "From the above results ..." [P33]. Do not put numbers before the quote.
5. Would write a separate future-work bullet list or "Future work could ...". Here the future work is one "we intend to" sentence in the conclusion [P46].
6. Would skip the setup sentence for a survey and go straight to a comparison. Here the scale and both groups are defined in the paragraph before the quotes ([P31]).
7. Would cite the related labs in a list with every author named. Here each lab is named with its institution and a bracketed tag, and the paragraph ends on the contrast ([P6]-[P7]).
8. Would write a plain "Results show ..." claim with statistics. Here there is no test, no effect size, and no descriptives; the claim is a verbal verdict ("comparable", "equal understanding") after a quote, so do not invent means or p-values to match a student-style table.

## F. Register and word choice
- Academic vocabulary (15, each with a quote of 12 words or fewer):
  1. "henceforth called" (plainer: "called") | "henceforth called the Fossil lab" [P8]
  2. "prime influences" (plainer: "main influences") | "have served as prime influences on our approach" [P6]
  3. "espoused" (plainer: "described") | "is espoused in a book" [P9]
  4. "commissioned by" (plainer: "funded by" or "written for") | "which was commissioned by the ACM SIGMETRICS" [P9]
  5. "exhaustive" (plainer: "complete") | "was not intended to be exhaustive" [P21]
  6. "briefed" (plainer: "told") | "students were first briefed on how" [P20]
  7. "infiltrate" (plainer: "get into") | "a superuser can infiltrate the network" [P5]
  8. "inadvertently" (plainer: "accidentally") | "students that inadvertently compromised their hard drives" [P30]
  9. "Thus far" (plainer: "So far") | "Thus far we have used the Fossil lab" [P25]
  10. "prove critical" (plainer: "be important") | "Further evaluation will prove critical" [P46]
  11. "variance was greater" (plainer: "spread was larger") | "the variance was greater for the Fossil lab projects" [P27]
  12. "adequate" (plainer: "enough") | "an adequate hands-on experience" [P2]
  13. "utilizing" (plainer: "using") | "had projects utilizing the Fossil labs" [P20]
  14. "comparable to" (plainer: "similar to") | "was comparable to the breakdown of grades" [P25]
  15. "perception" (plainer: "feeling" or "impression") | "have a perception of better understanding" [P35]
- Nominal style (8, verbatim):
  1. "the development of a laboratory of machines" [P8] (-ment)
  2. "the configuration and evaluation of the Fossil lab" [P44] (-tion)
  3. "the design and implementation of a large piece of systems software" [P8] (-tion)
  4. "the effectiveness of the Fossil lab" [P28] (-ness)
  5. "quick reinstallation of client machines" [P8] (-tion)
  6. "did not get an opportunity to even study" [P3] (-ity)
  7. "the perception of better understanding" [P35] (-tion)
  8. "the variance was greater" [P27] (-ance)
- Plain spots (3):
  1. "We informally asked students how much time they spent doing the Fossil lab projects" [P25]
  2. "let alone implement real operating systems code" [P3]
  3. "Here we provide a small excerpt of some of the comments" [P40]
- Verbs:
  - (a) What the study or authors do: develop (typical: "We developed software scripts" [P19]); configure ("configure both the hardware and software" [P11]); examine ("where we examine performance issues" [P9]); present ("we have presented the configuration" [P44]); provide ("Here we provide a small excerpt" [P40]); employ ("We employed a graduate student" [P12]); evaluate ("We further evaluated the effectiveness" [P28]); concentrate ("we concentrate on enabling students" [P7]); intend ("we intend to explore" [P46]); present/ask ("We informally asked students" [P25]).
  - (b) What the data show: indicate ("This indicates that the addition" [P33]); appear ("it appears that the Fossil lab achieved" [P39]); suggest ("Our preliminary evaluation suggests" [P45]); feel ("students feel that both offerings" [P33]); seem to be implied rather than stated; "is somewhat surprising" [P36] is the nearest to a verdict verb.
- One-sentence fingerprint (5, verbatim, 25 words or fewer):
  1. "Our approach differs from these other laboratories in that we concentrate on enabling students to modify the operating system in an introductory course." [P7] (23 words)
  2. "A principal theme in developing the course projects is a performance supplement where we examine performance issues of different system designs and implementations." [P9] (23 words)
  3. "Since the majority of debuggers do not work at the operating system kernel level, students were first briefed on how to debug effectively" [P20] (23 words)
  4. "Thus far we have used the Fossil lab successfully in one operating systems course." [P25] (14 words)
  5. "This indicates that the addition of the Fossil lab did not detract from the general concepts taught in the class." [P33] (21 words)
