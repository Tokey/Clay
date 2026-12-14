# Voice: CounterMeasures: A Game for Teaching Computer Security (C-Conf-2011_security-game)
claypool_lab | 2011 | Proceedings of the 10th ACM Network and System Support for Games (NetGames), Conference

## A. Section by section

### Abstract
- Moves in order:
- Stakes: "Computer security has become vital for protecting users, applications and data" and a shortage of skilled people [P1].
- Problem with current teaching: "Typical methods to teach security from textbooks and academic papers are not engaging and take considerable time." [P1]
- Hypothesis: "Our hypothesis is that a security game that closely emulates real-world systems can improve learning" [P1].
- System: "CounterMeasures uses a real, interactive shell for input and targets a real server for exploits" [P1].
- Result teaser: "Evaluation with 20 test subjects illustrates the merits and shows the potential of our approach." [P1]
- Sentence shapes: 5 sentences, mostly noun-subject openers ("Computer security has become", "Typical methods to teach", "Our hypothesis is that", "CounterMeasures uses a real", "Evaluation with 20 test"). Present tense throughout. Subject is the thing (the game, the method), not the authors. No "we". One number, spelled as a digit ("20 test subjects").
- Templates:
  - "{Topic} has become vital for {stakeholders}, yet {gap}."
  - "Our hypothesis is that {intervention} can improve {outcome} above and beyond {comparison}."
  - "{System} uses a real {component} for {input} and targets a real {target} for {task}."
  - "Evaluation with {N} {people} illustrates the merits and shows the potential of our approach."
- Quotes: "Our hypothesis is that a security game that closely emulates real-world systems can improve learning" [P1]; "Typical methods to teach security from textbooks and academic papers are not engaging" [P1].

### Introduction
- Moves in order:
- Stakes with a statistic: growth in users, shortage of specialists, cited to a federal estimate ("U.S. federal officials have estimated there are only about 1000 security specialists") [P2].
- Barrier to entry: prerequisites are high, resources are scattered and theory-only ("Few texts or online resources provide a practical application of security techniques") [P3].
- Legal and safety constraint on practice: "Not only is it illegal to break into systems that others own" [P3].
- Games as a tool: "Games are becoming a popular tool for education for many subjects" [P4].
- Gap in existing games: competitions are hard to enter; "to the best of our knowledge, there are no games that teach a player computer security" [P5].
- Contribution and two hypotheses, stated as a numbered pair inside one sentence ("Experiments with Counter-Measures allow us to test two hypotheses: 1) ... and 2) ...") [P6].
- Design overview: missions, training vs live, counts of missions [P7].
- Implementation overview, one sentence on the client and one on the server [P8].
- Evaluation summary with numbers and the headline result ("The results show that the control group took approximately twice as long") [P9].
- Roadmap: one sentence, semicolon-joined section list ("Section II provides ...; Section III describes ...") [P10].
- Sentence shapes: about 20 sentences in 9 paragraphs. Openers: "The increase in computer" [P2], "As computer technology continues" [P2], "Despite the importance of" [P3], "Many security resources require" [P3], "Games are becoming a" [P4], "Our work presents a game" [P6]. Present tense for claims, past only for the hypothetical "approximately twice" result. Subject is often the field, the game or the resource.
- Templates:
  - "Despite the importance of {goal}, it can be difficult to begin {activity}."
  - "{Resource} require {prerequisite}, which makes them generally unsuitable as entry points for the beginner."
  - "{Method} is {adjective} for {goal}, but {limitation}."
  - "The rest of this paper is organized as follows: Section II provides ...; Section III describes ...; and Section VI presents conclusions."
- Quotes: "Despite the importance of learning about security, it can be difficult to begin acquiring the relevant skills." [P3]; "Games can engage and interest learners for long periods of time" [P4]; "CounterMeasures assumes no previous security knowledge" [P6].

### Related work
- Moves in order:
- Books grouped by level: "Books on computer security range from basics such as setting and storing passwords" [P11].
- Limitation of books, stated plainly: "While these books provide a good basis for learning about security and hacking, they do not always provide enough context." [P11]
- Own-project positioning: "Our project attempts to provide the same theory as the books" [P11].
- One named book, positioned as the comparison condition: "Erickson’s book Hacking explains computer security techniques in a broadly accessible way" [P12].
- Games with security mechanics, each described in a short clause with a verdict: "There are about a dozen games that use computer security concepts" [P13].
- Practice websites, with a "while" concession and a one-line verdict: "While these sites provide realistic environments on which to practice, most do not provide guidance" [P14].
- Live competitions, with a concession and a positioning line: "While these competitions are helpful for applying computer security practices, most provide little or no introduction" [P15].
- Sentence shapes: 15 sentences in 5 paragraphs, many with a list-like lead-in ("A few notable games include:", "More notable sites include:"). Present tense for every prior work ("explains", "provides", "focuses", "hosts", "captures"). The one past-tense statement is the authors' own control condition ("the control group in our experiments ... is comparable").
- Templates:
  - "{Prior work} explains {topic} in a {adjective} way and also includes {extra}."
  - "While these {prior work} provide {benefit}, most do not provide {missing feature}."
  - "{Work} helps to emulate the {feature} found in {others}, but with a strong focus on {our focus}, too."
  - "Several {venues} provide {things} designed to test {skill}."
- Quotes: "Erickson’s book Hacking explains computer security techniques in a broadly accessible way" [P12]; "Several Web sites provide sets of challenges designed to test some security knowledge" [P14]; "Counter-Measures provides a guided learning environment." [P14]

### Methodology or system (Section III, with Section IV design folded in)
- Moves in order:
- Section orientation, one sentence: "This section outlines the game elements and technical implementation of CounterMeasures." [P16]
- Design principle: "CounterMeasures is designed as a single-player game." [P17]
- Mission anatomy, listed in one sentence: "Each mission has a title, a description, a score for completing the mission, a skill as the focus of the mission, objectives ..." [P17]
- Mechanics with a reason: "some commands are blacklisted (i.e. not allowed) to prevent the user from causing damage" [P17].
- Penalty rule, one clause and a consequence: "For more difficult missions, the player can seek help, but at the cost of subtracting from the score." [P17]
- Architecture: "CounterMeasures uses a client-server architecture." [P18]; a second paragraph lists the server stack by name with footnote-style superscripts (Flex, Java, AIR, BlazeDS, Tomcat, VirtualBox, BackTrack, jsch, XML Beans, Oracle) [P18-P19].
- Data flow: "Upon startup, the Flex client establishes a connection to the BlazeDS server through the Tomcat Web server." [P20]
- Content storage: "Mission information is stored in XML" [P21].
- Mission list: each training mission is a labelled block with a template line and bullets [P23-P31].
- Evaluation design (Section IV): "Evaluation focuses on testing two hypotheses" [P32]; "Evaluation proceeded through a user study with two main measures for assessment" [P34]; "The study took place in private laboratory" [P35]; "Users were solicited from among WPI undergraduate students." [P36]
- Sentence shapes: short declaratives for system facts, long lists with serial commas for components. Present tense for the system ("is designed", "uses", "contains", "stores"); past tense only for what was built ("CounterMeasures was developed using Flex/Flash") and for the study procedure. Roughly 40 sentences in Section III and IV together. Passive is common for component facts ("is stored", "were compiled", "were given").
- Templates:
  - "{System} is designed as a {type} that guides the player through {N} missions."
  - "Each {unit} has a {field}, a {field}, a score for {x}, and a list of {items}."
  - "This training mission teaches players the basics of {skill}."
  - "Live missions only have basic help, leaving the players to figure out {task} primarily using their past knowledge."
- Quotes: "CounterMeasures is designed as a single-player game." [P17]; "The client program contains the graphical user interface (GUI)" [P18]; "Vulnerable programs have been compiled with the -fno-stack-protector option" [P19].

### Results or analysis (Section V)
- Moves in order:
- Section orientation: "This section presents the results of the experiments, including a summary of participation" [P37].
- Participation as a numeric sentence: "There were 20 participants total, divided evenly into 10 participants in the control group" [P38].
- Pre/post test: "The questionnaires allowed testing of security related knowledge both before and after the experiments." [P39]
- Test ceiling as a single fact: "The maximum possible score for both pre- and post-tests was 14 points." [P39]
- Knowledge result: "The average scores in the experimental and control groups were approximately the same in the pre-test" [P40]; then "The clear separation between the post-test scores and the pre-test scores shows a significant gain in knowledge." [P40]
- Time result: "Experimental group users that played CounterMeasures took on average about half the time of control group users" [P41].
- Interest result with a figure pointer and an interpretation: "From the graphs, the distribution of interest ... has a noticeable shift" [P42], then "This suggests that being engaging in active learning about computer security via a game can enhance interest in the topic." [P42]
- Perceived learning: "Both groups of users felt they learned something about computer security from the experiment" [P43].
- Closing count: "Overall, post-questionnaires showed 18 of 20 users to be 'Somewhat Interested' or 'Interested'" [P44].
- Sentence shapes: 14 sentences over 8 paragraphs. Openers mix a setup noun phrase ("The average scores", "Experimental group users") with a verb of result ("showed", "took", "shows"). Past for what the groups did, present for what the data show ("The results show", "shows a significant gain"). Almost every results paragraph ends on an interpretive "This suggests that ..." sentence.
- Templates:
  - "{Group A} {measure} was approximately the same as {group B} in the {condition}."
  - "{Group} took on average about {fraction} the time of {comparison} in completing {task}."
  - "{Group} {verb} a noticeable shift with more users {level} post-test versus pre-test ({a} versus {b})."
  - "This suggests that {interpretation}."
- Quotes: "The clear separation between the post-test scores and the pre-test scores shows a significant gain in knowledge." [P40]; "This suggests that reading about computer security does not, in itself, pique interest in the topic." [P42]; "Overall, post-questionnaires showed 18 of 20 users to be" [P44].

### Discussion
- absent (results are interpreted inside Section V; there is no separate discussion heading, and no limitations paragraph).

### Limitations
- absent. No threat to validity, no sample-size caveat, no mention of the one-session length as a limit.

### Conclusion and future work (Section VI)
- Moves in order:
- Problem restated, generically: "Computer security is increasingly important for protecting users' data and applications." [P45]
- Purpose and contribution in one sentence: "The purpose of this project was to design, implement and evaluate a game called CounterMeasures" [P46].
- Result summary, with a hedged "indicates": "Analysis of the results indicates that CounterMeasures teaches the same amount of knowledge as does reading" [P47].
- Claim about users: "Users generally found CounterMeasures more enjoyable and generally more immersive than the reading material" [P47].
- Future work as a capability list, not a plan: "In the future, CounterMeasures can be fairly easily extended in the form of additional missions." [P48]
- Future work as a set of "could" clauses: "Additional game-type elements could include time constraints ..." and "A Flash front-end implementation could reach a wider audience." [P48]
- Sentence shapes: 9 sentences over 4 paragraphs. Present tense for the system and claims, "could" for future work. No "Our future work is to" and no "Future work could" phrase.
- Templates:
  - "The purpose of this project was to design, implement and evaluate a {artifact} that {goal}."
  - "Analysis of the results indicates that {system} teaches {same outcome} as does {comparison}, but in about half the time."
  - "In the future, {system} can be fairly easily extended in the form of {extension}."
  - "{Extension} could include {option} and {option}."
- Quotes: "Analysis of the results indicates that CounterMeasures teaches the same amount of knowledge" [P47]; "In the future, CounterMeasures can be fairly easily extended in the form of additional missions." [P48]

## B. Results reporting
- How a figure is brought in: The results text (Section V) mostly does not point to a figure. Where it does, it uses a short "From the graphs," clause [P42] and then gives the number in parentheses. The figure itself appears as a title line ("Fig. 3. User Score on Security Test Questions") followed by a body paragraph that explains the axes and the bars ("Figure 3 depicts the users scores before and after the experiment.") (extracted caption block).
- Step-by-step reading of a figure, as the body paragraphs do it: (1) name the figure and what it shows ("Figure 4 shows the time taken by each experimental group ..."); (2) define the y-axis with units inline ("The y-axis is the time taken, in minutes"); (3) define the x-axis or the bars; (4) state the uncertainty ("Each average is bounded with 95% confidence intervals."). Results prose then restates the headline number without re-citing the figure.
- Two examples: "Figure 2 shows the game interface for CounterMeasures." (caption block); "The y-axis is the time taken, in minutes, with the two bars representing the average times" (caption block, Fig. 4).
- Every distinct format used for statistics and numbers (each quoted once):
  - Count with a proportion: "18 of 20 users" [P44].
  - Paired count in parentheses: "(6 versus 2)" [P42].
  - Ratio as a word: "approximately twice as long" [P9]; "about half the time" [P41].
  - Scale ceiling: "The maximum possible score for both pre- and post-tests was 14 points." [P39]
  - Confidence interval as a phrase: "bounded with 95% confidence intervals" (caption, Fig. 3).
  - Enumerated hypotheses inside a sentence: "1) ... and 2) ..." [P6].
  - Duration with a spaced unit: "approximately 25 minutes" [P34]; "over 3 days" [P9].
  - "significant" used with no test named and no p-value [P40].
- Tense, person and hedging in results: Past tense for what the users did ("took", "were", "was"), present for what the data show ("The results show", "shows"). Person is third: "the control group", "experimental group users", "users". The authors appear only as "our experiments" in related work and "Our user study" in the conclusion, not in the results prose. Hedges sit around the number, not on it: "approximately the same", "about half", "generally", "noticeable". What comes before a number is a group label; what comes after is a verdict ("a significant gain", "a noticeable shift") and then "This suggests that ...".
- Number load: values live in prose (most results sentences) and in figure bodies and axes. Results prose carries about 2 to 3 numerals per sentence. Densest prose sentence: "There were 20 participants total, divided evenly into 10 participants in the control group and 10 participants in the experimental group." [P38] (3 numerals in 22 words). Tables: none. Figures: 6, all bar or histogram charts, with axis labels that state the unit.

## C. Characteristic words
1. approximately: "approximately twice as long" [P9]; "approximately the same" [P40]
2. about: "about 1000 security specialists" [P2]; "about a dozen games" [P13]
3. suggests: "This suggests that being engaging" [P42]
4. while (concession): "While these books provide a good basis" [P11]
5. although: "Although gameplay involves various pseudo-programs" [P13]; "Although tested on Linux" [P18]
6. thus: "Thus, while there are a small number of games" [P5]
7. in fact: "In fact, the control group in our experiments" [P12]
8. in contrast: "In contrast, the distribution of interest" [P42]
9. overall: "Overall, post-questionnaires showed 18 of 20 users" [P44]
10. despite: "Despite the importance of learning about security" [P3]
11. generally: "Users generally found CounterMeasures more enjoyable" [P47]
12. noticeable(ly): "has a noticeable shift" [P42]; "noticeably larger number" [P43]
13. significant: "shows a significant gain in knowledge" [P40]
14. in order to: "In order to test these hypotheses" [P7]
15. shows / show (reporting verb): "The results show that" [P9]; "Analysis of the results indicates" [P47]
16. the same as / the same amount of: "the same amount of knowledge as does reading" [P47]
17. as well as: "as well as attack, computer systems" [P48]
18. to the best of our knowledge: "to the best of our knowledge, there are no games" [P5]
19. game-type (compound adjective): "game-type objectives and guidance" [P12]; "game-type environment" [P6]
20. at its core: "while still having at its core a command-line shell" [P8]
Also frequent: on average ("took on average about half the time" [P41]), fairly easily ("can be fairly easily extended" [P48]), the users / the players as group nouns.

## D. Against the reference profiles
Row | verdict | evidence
Paragraph length (words, sentences) | matches neither | intro and related-work paragraphs run long (about 100 to 200 words); mission bullets pull the mean down; not measured exactly
One-sentence paragraphs | matches neither | about 4 of 48 paragraphs are one sentence (for example [P10], [P16], [P37]); well below both reference shares
"we" per 1k words | matches neither | about 1 use in roughly 4,000 words ("Experiments with Counter-Measures allow us to test two hypotheses" [P6])
"our" per 1k words | matches neither | about 10 uses, roughly 2 per 1k; below both profiles ("Our project attempts to provide" [P11])
Present-tense verb share | matches advisor | present for system description and claims ("CounterMeasures provides a guided learning environment." [P14])
Related work tense | matches advisor | present throughout: "Erickson’s book Hacking explains computer security techniques" [P12]
Past-tense verb share | matches neither | past for participant events and procedure, present for claims; mixed
Hedges per 1k | matches advisor | rough by eye: "approximately", "about", "generally", "suggests" recur through Sections V and VI
Subordinator-initial sentences | matches advisor | about 8 of roughly 150 sentences (about 5 percent), e.g. "While these books provide" [P11], "Although tested on Linux" [P18]
Transition-initial sentences | matches advisor | "Thus," [P5], "In fact," [P12], "In contrast," [P42], "Overall," [P44]: about 4 to 5 percent
"since" per 1k | matches student | zero uses seen
"while" per 1k | matches advisor | about 8 uses, roughly 2 per 1k ("While these sites provide realistic environments" [P14])
Citation rate per 1k | matches neither | only about 7 bracketed citations across the paper, lower than both profiles
Oxford comma share | matches student | serial comma in most lists of three or more ("computer science, information technology, or related fields" [P36]; "a title, description, score, skill, ... and a list" [P21]); exceptions "users, applications and data" [P1] and "design, implement and evaluate" [P46]
Spaced units ("25 ms") | matches neither | only about 2 uses ("approximately 25 minutes" [P34]); far below both
"ms" / "milliseconds" | matches neither | neither unit appears; time is reported in minutes
Decimals per 1k | matches neither | almost none; the only decimal is a software version ("v10.04" in a caption)
Headline N | matches neither | digit form, not spelled out: "There were 20 participants total" [P38]
Person noun | matches advisor | "users" dominates results: "All users had Computer Science backgrounds" [P38]; "players" used only for gameplay
Descriptives | matches neither | no M or SD in text; averages are only shown in figures with 95% confidence intervals
Effect sizes | matches advisor | none reported; no test named at all, despite "significant gain" [P40]
Caption style | matches advisor | short title line with no final period: "Fig. 6. Users’ Opinions on Perceived Learning"
Definition before use | matches student | axes and units defined inside the figure body ("The y-axis is the time taken, in minutes")
Conclusion future work | matches neither | "In the future, CounterMeasures can be fairly easily extended" [P48]; neither "Future work could" nor "Our future work is to"
Roadmap | matches advisor and student | one sentence with semicolon-joined section list [P10]
Method sentence about the design | matches advisor | "Evaluation proceeded through a user study with two main measures" [P34] (close to "via a user study"; no "we designed")

## E. If a writer with the student's habits imitated this paper
1. Past tense for related work. Student habit: "found", "showed". This paper: "Erickson’s book Hacking explains", "There are about a dozen games that use ..." [P12-P13]. Keep prior work in present tense.
2. Calling the evaluation people "players". This paper calls the study participants "users" throughout Section V ("All users had Computer Science backgrounds" [P38]) and keeps "players" for gameplay only.
3. Spelled-out headline count. Student habit: "Thirty-one participants". This paper uses the digit: "There were 20 participants total" [P38].
4. Claiming significance with stats the paper does not show. The paper says "a significant gain in knowledge" [P40] with no test named. A student writer would add dz and a Bonferroni note; this paper reports means and 95% CI bars only, and the imitator should keep it that plain.
5. Full-sentence captions with a final period. Student habit: "fragment with final period". This paper's titles are short noun phrases with no period ("Fig. 3. User Score on Security Test Questions"), and the axis explanation is a separate body block.
6. Future work phrased as a plan. Student habit: "Future work could ...". This paper writes "In the future, CounterMeasures can be fairly easily extended in the form of additional missions." [P48] and then lists options with "could include".
7. "We" plus "our" everywhere. Student habit runs high on "our" (about 5 per 1k). This paper uses "Our" mainly as a sentence opener for the thing (Our hypothesis, Our project, Our work) and writes the study as "Evaluation proceeded through a user study" [P34], not "we designed and executed".
8. Flat numbers with no hedge. Student habit is slightly less hedged (9.6 per 1k). This paper softens nearly every measured value: "approximately the same", "about half the time", "approximately twice as long" [P9], [P40], [P41]. Keep the hedge on the number, then give the verdict.

## F. Register and word choice
### Academic vocabulary (formal, non-topic, plainer word exists)
1. utilize (plain: use): "allowing the player to utilize previously learned skills" [P17]
2. emulates (plain: copies): "a security game that closely emulates real-world systems" [P1]
3. illustrates (plain: shows): "Evaluation with 20 test subjects illustrates the merits" [P1]
4. solicited (plain: recruited): "Users were solicited from among WPI undergraduate students." [P36]
5. pique (plain: spark): "does not, in itself, pique interest in the topic" [P42]
6. prerequisite (plain: required beforehand): "This high level of prerequisite knowledge makes" [P3]
7. comparable to (plain: like): "is comparable to using Erickson’s book" [P12]
8. afforded by (plain: given by): "the guidance afforded by CounterMeasures" [P12]
9. intimidating (plain: scary): "starting in such an environment can be intimidating" [P5]
10. attempts to provide (plain: tries to give): "Our project attempts to provide the same theory" [P11]
11. promote (plain: encourage): "the game does promote self-learning" [P13]
12. pursue (plain: continue): "wanted to pursue additional computer security learning opportunities" [P47]
13. provision (plain: offering): "This provision for interactive testing can be an improvement" [P12]
14. at the cost of (plain: at a penalty of): "at the cost of subtracting from the score" [P17]
15. unsuitable (plain: not suitable): "makes current security resources generally unsuitable as entry points" [P3]
16. aid in learning (plain: help learning): "to aid in learning the concepts" [P11]

### Nominal style (nominalizations, verbatim)
1. "two main measures for assessment" [P34]
2. "reported more engagement playing the game" [P9]
3. "This provision for interactive testing" [P12]
4. "an improvement over a reading-only approach" [P12]
5. "the distribution of interest in computer security" [P42]
6. "the importance of learning about security" [P3]
7. "the users’ enjoyment of the experiment" [P34]
8. "the guidance afforded by CounterMeasures" [P12]

### Plain spots
1. "Games can engage and interest learners for long periods of time" [P4]
2. "pizza would be provided to those who participated" [P36]
3. "Both groups of users felt they learned something about computer security" [P43]

### Verbs
(a) What the study or authors do: provide, present, design, implement, evaluate, test, divide, assign, solicit, invite, teach, allow, use, recruit. Most typical, with one quote each:
- provide: "Our project attempts to provide the same theory as the books" [P11]
- present: "Our work presents a game called CounterMeasures" [P6]
- test: "Experiments with Counter-Measures allow us to test two hypotheses" [P6]
- divide: "divided evenly into 10 participants in the control group" [P38]
(b) What the data show: show, indicate, suggest, illustrate, reveal (rare). Most typical, with one quote each:
- show: "The results show that the control group took approximately twice as long" [P9]
- indicate: "Analysis of the results indicates that CounterMeasures teaches the same amount of knowledge" [P47]
- suggest: "This suggests that being engaging in active learning about computer security via a game can enhance interest" [P42] (verbatim portion ends "in the topic" in the source; quoted here as a fragment)
- illustrate: "Evaluation with 20 test subjects illustrates the merits" [P1]

### One-sentence fingerprint (verbatim, 25 words or fewer)
1. "Typical methods to teach security from textbooks and academic papers are not engaging and take considerable time." [P1]
2. "Thus, while there are a small number of games that teach security or allow practicing of security-type concepts" [P5]
3. "While these sites provide realistic environments on which to practice, most do not provide guidance or advice on how to proceed." [P14]
4. "The clear separation between the post-test scores and the pre-test scores shows a significant gain in knowledge." [P40]
5. "Analysis of the results indicates that CounterMeasures teaches the same amount of knowledge as does reading" [P47] (fragment, cut before the final clause)
