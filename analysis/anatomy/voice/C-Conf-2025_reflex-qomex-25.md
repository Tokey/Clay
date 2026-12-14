# Voice: Reflex - An Open-source Tool for Measuring Human Reaction Times (C-Conf-2025_reflex-qomex-25)
claypool_lab | 2025 | Proceedings of the 17th International Conference on Quality of Multimedia Experience (QoMEX)
Note: short tool/dataset paper (about 1,500 words). All counts below are rough. The text has small slips (for example "Relfex", "who's", "Studies 2 and study 3"), so some phrasing is non-native and plain.
## A. Section by section
### Abstract
- Moves in order: importance claim: latency matters for games; need claim: reaction times are a key determinant for FPS play; gap: measuring reaction times is rarely done and tools are online-only without raw data; contribution 1: this paper presents Reflex; implementation detail: JavaScript, local browser, raw data; contribution 2: a dataset from eight earlier studies with brief analysis.
- Sentence shapes: opens "Understanding the effects of latency", "For games that require quick", "Unfortunately, measuring and reporting reaction", "To address these shortcomings,", "Reflex is implemented in", "This paper also presents". Present tense throughout; the actor is "this paper" and "Reflex" (never "we"). Six sentences, 20-35 words each, one parenthetical dash pair, no numbers except "eight".
- Templates: "{Understanding X} is important for building {applications}, such as {games}, that {perform well}." / "{Unfortunately}, {doing X} is not done in many {studies}, likely because {tool limitation}." / "To address these shortcomings, this paper presents {Tool} an open-source tool for {purpose}." / "This paper also presents a data set composed of {data} gathered from {N} previous {studies}."
- Quotes: "To address these shortcomings, this paper presents Reflex an open-source tool for measuring human reaction times." [P1]; "Reflex is implemented in JavaScript, allowing it to be run with only a local Web browser and provides the raw data for subsequent analysis." [P1]
### Introduction
- Moves in order: context: games are popular, esports money is large [P2]; stakes: milliseconds decide wins, so reaction time matters [P2]; definition: reaction time defined in one sentence [P3]; opportunity: tests can sit in a survey or in gameplay [P3]; gap: existing tests lack configurability, standalone use, raw data [P3]; contribution: "This paper presents Reflex" with browsers listed [P4]; second contribution: the dataset [P4]; roadmap: one semicolon-joined sentence [P5].
- Sentence shapes: opens "Computer games are one of", "The largest esports prize pools", "In many esports games, quick", "Reaction time refers to", "Existing reaction time tests (e.g.,", "This paper presents Reflex". Present tense, active with "this paper" or a thing as subject; no "we"; bracketed numeric citations [1]-[3]; numbers as "10%", "$25 million USD".
- Templates: "{Term} refers to {plain definition}." / "Existing {X} (e.g., [N]) are generally not designed for {purpose}, lacking {A}, or do not provide {B}." / "{Tool} is implemented using {technology} and so works on {list of platforms}." / "The rest of this paper is organized as follows: Section II {verb}; Section III {verb}; and Section V {verb}."
- Quotes: "Reaction time refers to the speed in responding to a stimulus." [P3]; "Player reaction times are thus an important component for understanding the skill and performance of a game player." [P2]; "Reflex runs locally and provides direct access to the reaction time results for subsequent analysis." [P4]
### Related work
- Moves in order: signpost: two subsections announced [P6]; human-study findings: one cited claim per sentence, 4 sentences [P7]; wrap-up: a one-sentence paragraph "These studies generally show..." [P8]; tool papers: two cited tool studies and a list of online tests [P9-P10]; gap: none of the tools gives raw data or history [P11].
- Sentence shapes: opens "There are many studies", "Kosinski [4] finds measured", "Some studies show that", "Aybuke et al. [6] show", "Calcagnotto et al. [7] explore", "However, none of above". Present tense with the cited author as subject ("finds", "show", "depict", "explore", "introduce"); about 13 citations in about 270 words; sentences 12-30 words; no evaluative comments on cited work beyond "but do not make the tool available".
- Templates: "{Author} [N] {finds|show} {finding}." / "{Author} [N] {introduce and evaluate} a tool capable of {function}, but do not make the tool available." / "However, none of {above tools} offer {access} nor do they provide {history}." / "As such, they are primarily suitable for {narrow use}, and cannot easily be used as part of {our use case}."
- Quotes: "Kosinski [4] finds measured reaction times might differ because of the purpose of a study, age of participants and types of stimulus." [P7]; "These studies generally show research interest in reaction times, with particular benefits to game players." [P8]; "However, none of above tools offer access to test results nor do they provide a history of previous tests." [P11]
### Methodology or system (III Reflex: Implementation, Usage, Output)
- Moves in order: design claim plus feature bullets [P12-P16]; repository pointer [P16-P17]; architecture: three parts, HTML/CSS/JS [P18]; walk-through of one measurement: blue, brown, red screens, bad click rule [P18-P19]; formula for Tr = Td - Tc, points to Listing 1 [P20]; usage as numbered steps [P21-P22]; output format with a worked example string [P23-P24].
- Sentence shapes: opens "Reflex is designed and", "Reflex is a typical", "Upon test start, the", "After the random interval,", "If users click before", "The logic is shown". Present tense, tool or user as subject ("the screen turns brown", "the user clicks"); no "we"; sentences 15-30 words; code identifiers inline (defaultTestNum, saveBtn.onclick).
- Templates: "{Tool} is a typical {technology} application with {N} parts: {A}; {B}; and {C}." / "After {event}, the {object} {changes} and the user {acts} as soon as possible." / "If users {error} before {event}, it is recorded as {category} and {recovery}." / "{Output} can be adjusted by modifying {code element} in {file}."
- Quotes: "If users click before the screen turns brown, it is recorded as a “bad” click and the round is restarted." [P18]; "The output format can be adjusted by modifying the saveBtn.onclick event in the JavaScript file." [P24]; "Reflex is designed and developed for user studies." [P12]
### Results or analysis (IV Evaluation)
- Moves in order: purpose of section [P25]; list of the eight source studies by title with citations [P26-P33]; how data were collected and reduced (one mean per user) [P33]; figure introduction and axis reading [P33]; observation 1: low versus the general population, with a reason [P33]; observation 2: skew, with a reason [P33]; observation 3: studies 2 and 3 higher, with a reason [P33]; observation 4: studies 4-7 similar; variance attributed to methodology [P33]; pointer to repository for demographics [P34-P35]; caveat that other statistics may add insight [P35].
- Sentence shapes: opens "This section describes a", "We compute the reaction", "We then summarize the", "Figure 2 depicts these", "From the graph, reaction", "All studies have slightly", "For instance, some studies". Present tense; "we" for analysis steps; descriptive claims followed by "explained by" or "attributed to" reasons; one very long paragraph block; no inferential tests.
- Templates: "This section describes {dataset} and provides analysis to illustrate {use}." / "We compute {measure} for each user as {definition}." / "From the graph, {finding}, explained since {reason}." / "The variance across {units} can be attributed to {differences}."
- Quotes: "We then summarize the distribution of reaction times, one per user, via a boxplot clustered by study." [P33]; "Studies 4 - 7 have similar reaction time distributions with an average of about 220 ms." [P33]; "These factors affect the overall distribution and spread of reaction times." [P33]
### Discussion
- absent as a separate section; interpretation is folded into the Evaluation paragraph ("explained by", "attributed to") and the closing note in P35.
### Limitations
- absent. The nearest move is P35, "other statistics (e.g., median, minimum) may offer additional insights". Reflex's own limits are never stated.
### Conclusion and future work (V Summary)
- Moves in order: restated problem: reaction times matter and current tools are hard to use in studies [P36]; restated contribution: Reflex, JavaScript, local, raw data, public repositories [P37]; headline finding: 300 participants about 50 ms faster than online norms [P37]; generality: usable beyond games [P38]; future work: add spatial relationship [P38].
- Sentence shapes: opens "For applications that require", "Currently, most available tools", "This paper presents Reflex,", "Reflex and the dataset", "Although Reflex is introduced", "Exploring this direction in". Present tense, "this paper" and "Reflex" as actors, one "we" ("a tool we designed and developed"); the only past-tense verbs are "designed and developed".
- Templates: "{Currently}, most available tools to {do X} are difficult for {users} to use in {setting}." / "This paper presents {Tool}, a tool we designed and developed for {purpose}." / "Although {Tool} is introduced in the context of {A}, it can also be used to {B}." / "Exploring this direction in future work could enhance its contribution to {community}."
- Quotes: "Reflex and the dataset from eight user studies are available via public git repositories." [P37]; "Exploring this direction in future work could enhance its contribution to the games user research community" [P38]; "Although Reflex is introduced in the context of digital game user studies, it can also be used" [P38]
## B. Results reporting
- Figure introduction, in order: say what is summarized and how ("We then summarize the distribution of reaction times, one per user, via a boxplot clustered by study."), name the figure ("Figure 2 depicts these boxplots for the 8 user studies."), explain the axes and glyphs ("The x-axis is the study number with the number of participants in parentheses shown underneath..."), then read it with "From the graph, reaction times for all studies are low compared to the general population" [P33]. Figure 1 is brought in by "is depicted in Figure 1" [P18] and "as per Figure 1" [P22]. Reading is prose, with a reason for each pattern, never a test.
- Statistic formats, each once: approximate values with "about" ("an average of about 220 ms" [P33]); spaced unit "45 ms" ([P7]); parenthetical typical value "(typically, around 300 ms)" [P33]; sample size in a parenthetical "(mostly gamers)" with "300 participants" [P37]; raw data string "293,219,229,203,283,210,283,239,266,306,1" [P24]; percent "10%" [P2]; money "$25 million USD" [P2]; a formula "Tr = Td −Tc" [P20]; count words "eight previous user studies" and digit "8 user studies" mixed [P25, P33]. No M/SD, p-values, CIs or effect sizes.
- Tense, person, hedging: present tense for all results ("Figure 2 depicts", "have similar reaction time distributions"); "we" only for the computation steps; hedges are "slightly", "somewhat", "about", "typically", "can be attributed", "may offer". Before a number: a plain description of what is plotted; after a number: a causal gloss ("explained since all 8 studies solicited participation from game players" [P33]).
- Number load: values live almost only in prose and the figure (boxplots); no table. A typical results sentence carries 0-2 numbers; the most number-dense prose sentence is "Studies 4 - 7 have similar reaction time distributions with an average of about 220 ms." [P33] or, among the conclusions, "Analysis of the Reflex results for the 300 participants (mostly gamers) indicate that their average reaction time is about 50 ms faster..." [P37]. Roughly 40 numeric tokens in about 1,500 words including citations.
## C. Characteristic words
1. "this paper presents" - "This paper presents Reflex, a tool we designed" [P37]
2. "as part of a user study" - "say, as part of a user study" [P4]
3. "raw (data)" - "provides the raw data for subsequent analysis" [P1]
4. "subsequent analysis" - "direct access ... for subsequent analysis" [P4]
5. "such as" - "such as first-person shooter games" [P1]
6. "generally" - "These studies generally show research interest" [P8]
7. "tend to" - "gamers tend to have faster reaction times" [P7]
8. "about" - "about 220 ms" [P33]
9. "slightly / somewhat" - "slightly skewed distributions" [P33]
10. "typical of" - "typical of human performance data" [P33]
11. "explained by" - "explained by the large number of beginner gamers" [P33]
12. "attributed to" - "can be attributed to differences in study methodologies" [P33]
13. "For instance," - "For instance, some studies included a screening process" [P33]
14. "However," - "However, none of above tools offer access" [P11]
15. "As such," - "As such, they are primarily suitable for" [P11]
16. "thus" - "are thus an important component" [P2]
17. "Unfortunately," - "Unfortunately, measuring and reporting reaction times" [P1]
18. "illustrate" - "to illustrate the use of Reflex" [P25]
19. "available (in a public repository)" - "available in the public git repository" [P16]
20. "as soon as possible" - "the user clicks as soon as possible" [P18]
## D. Against the reference profiles
- Mean sentence length | matches neither (about 19-20 words, a little below both) | most sentences 12-25 words
- Short sentences (share) | matches advisor | about 4 of 45 sentences under 10 words
- One-sentence paragraphs | matches advisor | [P5], [P6], [P8] and the bullet/step fragments; about 25%
- "we" per 1k | matches advisor | about 4 "we" in 1,500 words, about 2.7 per 1k
- "our" per 1k | matches neither | zero "our" in the paper
- Past-tense verb share | matches advisor | almost all present; "gathered", "designed and developed" are the main past forms
- Related work tense | matches advisor | "finds", "show", "depict", "explore", "introduce"
- Own earlier work | matches advisor | eight earlier studies listed by title in the third person [P26-P33]
- "since" per 1k | matches advisor | one use: "explained since all 8 studies solicited participation" [P33]
- "while" per 1k | matches either | two uses, about 1.4 per 1k
- Citation rate per 1k | matches neither | about 20 citations in 1,500 words, higher than both
- Oxford comma | matches student | "Mozilla Firefox, Google Chrome, Apple Safari, and Microsoft Edge" [P4]; but "age of participants and types of stimulus" [P7] has none
- Spaced units | matches advisor | "280 ms", "45 ms", "300 ms", "220 ms", "50 ms": about 3 per 1k
- "ms" vs "milliseconds" | matches advisor | five "ms", two "milliseconds" ("even a few milliseconds" [P2])
- Decimals per 1k | matches neither | no decimal values
- Headline N | matches neither | "300 participants (mostly gamers)" [P37]
- Person noun | matches advisor | "users" and "user" most often, with "participants"; "gamers" and "players" for the population
- Descriptives | matches neither | none; only "about 220 ms"
- Effect sizes | matches advisor | none reported
- Caption style | matches neither | "Analysis of Reflex results from 8 user studies." is a noun phrase with a final period; Fig. 1 is a full sentence
- Definition before use | matches student | axes and glyphs defined inside the figure paragraph [P33]
- Conclusion future work | matches student | "Exploring this direction in future work could enhance its contribution"
- Roadmap | matches both | one sentence, semicolon-joined [P5]
- Method sentence about the design | matches neither | "Reflex is designed and developed for user studies." [P12]
- Numbers per 100 words | matches advisor | about 2.5 per 100, below the student
## E. If a writer with the student's habits imitated this paper
1. They would write "players" for the sample; this paper says "users" and "participants", and "gamers" only for the population.
2. They would add M and SD, dz or Bonferroni tests; this paper gives only "about 220 ms" and describes boxplots in words.
3. They would write "our tool" and "our study"; this paper has no "our" and uses "this paper presents" and "Reflex" as subjects.
4. They would put past tense in related work ("found", "showed"); this paper uses "finds", "show", "depict", "explore".
5. They would define a term in a separate sentence before the figure paragraph in every case; this paper defines axes and glyphs inside one long figure paragraph.
6. They would add a limitations paragraph; this paper has none, and only a one-line "other statistics may offer additional insights" [P35].
7. They would split findings into several short paragraphs; this paper packs five or six observations into a single paragraph [P33] and gives each a reason ("explained by", "attributed to").
8. They would describe the design as "we designed and executed a user study"; this paper makes the tool the subject ("Reflex is designed and developed for user studies") and lists steps as numbered fragments [P22].
9. They would hedge with specific numbers and units; this paper uses "about", "somewhat" and "typically", and compares to a rough "around 300 ms".
## F. Register and word choice
- Academic vocabulary:
  1. "key determinant" - "reaction times can be a key determinant for performance"
  2. "subsequent" - "for subsequent analysis"
  3. "illustrate" - "to illustrate the use of Reflex"
  4. "attributed to" - "can be attributed to differences in study methodologies"
  5. "typical of" - "typical of human performance data"
  6. "suitable for" - "primarily suitable for getting a one-off reaction time"
  7. "solicited participation" - "all 8 studies solicited participation from game players"
  8. "capable of" - "a tool capable of measuring both simple and complex reaction times"
  9. "thereof" - "and analysis thereof"
  10. "shortcomings" - "To address these shortcomings"
  11. "populace" - "reported for the general populace from online tools"
  12. "composed of" - "a data set composed of Reflex data"
  13. "inform the design" - "validation methods that can inform the design"
  14. "depict" - "Richardson et al. [5] depict that gamers"
  15. "enhance its contribution" - "could enhance its contribution to the games user research community"
- Nominal style: "Understanding the effects of latency on interaction"; "measurement accuracy and precision"; "Configuration of number of test rounds"; "Customization of result format"; "differences in study methodologies and participant demographics"; "validation methods"; "the speed in responding to a stimulus"; "its contribution to the games user research community".
- Plain spots: "Reaction time refers to the speed in responding to a stimulus." [P3]; "There are various online tools that measure reaction times." [P9]; "From the graph, reaction times for all studies are low compared to the general population" [P33].
- Verbs, authors: presents, describes, details, provides, summarizes, compute, designed and developed, use, illustrate, offer. Verbs, data: show, depict, find(s), report, indicate, have (distributions), explain, affect. Typical: "Section III details the implementation of Reflex" [P5]; "Figure 2 depicts these boxplots for the 8 user studies." [P33]; "Aybuke et al. [6] show playing digital games has positive effects on reaction times." [P7]; "The human benchmark [3] reports that the average human reaction time is about 280 ms" [P7].
- One-sentence fingerprint:
  1. "Understanding the effects of latency on interaction is important for building applications, such as computer games, that perform well over a range of latencies." [P1]
  2. "Player reaction times are thus an important component for understanding the skill and performance of a game player." [P2]
  3. "However, none of above tools offer access to test results nor do they provide a history of previous tests." [P11]
  4. "The variance across studies can be attributed to differences in study methodologies and participant demographics." [P33]
  5. "Reflex runs locally and provides direct access to the reaction time results for subsequent analysis." [P4]
