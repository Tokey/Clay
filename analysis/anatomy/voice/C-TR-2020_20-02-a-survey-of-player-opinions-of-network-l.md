# Voice: A Survey of Player Opinions of Network Latency in Online Games (C-TR-2020_20-02-a-survey-of-player-opinions-of-network-l)
claypool_lab | 2020 | Technical Report WPI-CS-TR-20-02
## A. Section by section
### Abstract
- Moves in order:
  - problem: one-sentence harm statement.
  - gap: "While X has been studied, what is less well known ..."
  - contribution: survey with user and game counts.
  - findings: noticeable and tolerable limits.
  - variation: by individual and genre.
  - implication: problems rare but costly for competitive games.
- Sentence shapes: opens "Latency can degrade", "While the effects of", "This paper presents", "Generally, users claim", "These values vary", "Users find network". Present tense, active, subject is "users" or "this paper"; 12-26 words; no parentheses; numbers rounded ("over 240", "about 600").
- Templates:
  - {Phenomenon} can degrade {outcome} for {context}.
  - This paper presents the results of a survey analyzing {X} for over {N} users.
  - Generally, users claim they notice {X} as low as {a}, but can tolerate about {b}.
  - Users find {X} relatively infrequent, but when they do occur, users feel {Y}.
- Quotes: "These values vary considerably from individual to individual and from genre to genre." [P1]; "Generally, users claim they notice latencies as low as 85 milliseconds" [P1]
### Introduction
- Moves in order: popularity statistics; technical problem; prior work by genre; compensation methods; gap; this work; response numbers; findings list; roadmap.
- Sentence shapes: "Computer games are one", "Online games must deal", "There have been numerous", "What is not well-understood", "This work presents the", "Over 400 people responded". Present tense; subject is "games", "players", "this work", "surveys"; long sentences with "e.g.," parentheses and bracketed cites; one paragraph [P9] packs six findings.
- Templates:
  - What is not well-understood is how {X} is currently perceived by {Y}.
  - Prior surveys have looked at {X} [#], but have not {Y}.
  - Moreover, past surveys are all about {N} years old and so may not reflect {Z}.
  - Analysis of the results shows: {finding}.
  - The rest of this paper is organized as follows: Section 2 describes {X}, ...
- Quotes: "There have been numerous studies of the effects of latency on game players" [P4]; "Over 400 people responded to the survey, with over 240 providing sufficient data for analysis." [P8]
### Related work
- Moves in order: one paragraph per prior survey: who and what; instrument size; sample; findings; contrast with this work.
- Sentence shapes: "Oliveira and Henderson [15] present", "Dick et al. [11] analyze", "Tseng et al. [18] present", "Responses from 335 users", "Our work is similar", "While similar to our work". Present for the cited work's description, past for what respondents said ("Responses ... provided"); cited authors act; "our work" is the contrast subject; 15-35 words.
- Templates:
  - {Authors} [#] present results from a survey of {X} to glean {Y}.
  - Responses from {N} users provided data on {X}.
  - Our work is similar in {scope}, but we {difference}.
  - While similar to our work, their survey did not {X}, unlike our work.
- Quotes: "Responses from 335 users provided a range of responses" [P11]; "they deploy a 33 question survey" [P13: "They deploy a 33 question survey"]
### Methodology
- Moves in order: frame sentence; three-step numbered plan; instrument list; IRB and distribution bullets.
- Sentence shapes: "To assess players’ perceptions", "We created a Qualtrics1", "After approval by the", "In addition, solicitation was done". "we" plus past tense for the survey creation; passive for distribution; bullets and numbered lists replace prose; footnote markers fused to words.
- Templates:
  - To assess {X}, we employ the following methodology:
  - We created a {tool} survey with the following questions (with possible answers shown in parentheses):
  - After approval by the {IRB}, a solicitation email was distributed via {channels}:
- Quotes: "(give us your best guess)" [P19]; "Rate your confidence in your answer. (1-low to 5-high)" [P19]
### Results (participation and demographics)
- Moves in order: Table 1 and exclusions; scoping; Figure paragraphs each read by axes then mode or median; devices; games per week; connections.
- Sentence shapes: "Table 1 lists the", "Over 400 responded", "Of those, 247 completed", "All subsequent analysis in", "Thus, the final count", "Most participants indicated". Present tense for results and figures, past for what participants did; impersonal subjects ("the vast majority", "most users").
- Templates:
  - Table {N} lists the number of {X}.
  - Of those, {N} completed the survey.
  - All subsequent analysis in this report is from this group of {N} users, unless otherwise noted.
  - Most {people} {do X}, with only a minority {doing Y}.
- Quotes: "The vast majority (220) of the participants are from the United States" [P24]; "The mode response is 2, but most users play between 1 and 3 games per week." [P26]
### Analysis (games, genres, latency, pacing, problems)
- Moves in order: games counted; Zipf; genre problem; coding procedure; kappa; Table 5; exclusions; headline latency; variation; pacing; problems; effects; comparison with earlier survey.
- Sentence shapes: "The 243 participants reported", "Unfortunately, there are", "Hence, we break down", "Given that there are", "From the figure and table", "However, there is considerable". Mixed past (what we did) and present (what figures show); "we" for decisions; numbered steps.
- Templates:
  - Hence, we break down {items} into {groups} that have: 1) {a}, and 2) {b}.
  - There was {moderate} agreement between the individuals, with a Cohen’s kappa score = {x}.
  - Generally, there is an inverse relationship between {X} and {Y}.
  - Although Figure {A} shows {X} to be infrequent, when they do happen, Figure {B} indicates {Y}.
- Quotes: "Unfortunately, there are nearly as many genres used to describe games as we have games." [P30]; "The mean network problem frequency is 2.31 with a standard deviation of 1.23." [P46]
### Discussion and limitations
- absent. Caveats appear as asides: "perhaps owing to the university-centric forums used for soliciting participants" (Fig 3 text), "possibly due to the wide variety of games in this genre" (Fig 15 text).
### Conclusion and future work
- Moves in order: context recap; challenge; this paper; numbers; variation; severity statement; future work list.
- Sentence shapes: "The popularity of computer", "A challenge all such", "Networking and game technologies", "This paper presents results", "Overall, the minimum", "However, there is", "Future work includes:". Present perfect for recap, present for results; very long recap sentences (30-45 words).
- Templates:
  - This paper presents results from a {survey} of {X}, with specific questions regarding {Y}.
  - Overall, {X} is about {a} across all {Y}.
  - {X} are relatively infrequent, but when they do occur {Y} are severe.
  - Future work includes: 1) {A}, 2) {B}, and 3) {C}.
- Quotes: "Network problems are relatively infrequent, but when they do occur the effects of latency are severe." [P49]; "Future work includes: 1) additional surveys" [P50]
## B. Results reporting
- Bringing in a figure: a paragraph that begins "Figure N depicts/shows {what}", then axes ("The x-axis is ..., and the y-axis is ..."), then the visible reading (mode, median, skew, extremes). Examples: "Figure 4 depicts the distribution of participants’ self-rating scores as gamers, from 1-low to 5-high." and "Figure 7 depicts the distribution of participant play time per week."
- Statistics formats, one each:
  - "a mean of 3.63 and a standard deviation of 1.48"
  - "with a mean of 3.66 and median of 4" style: "a mode of 5, mean of 3.66 and median of 4"
  - "Cohen’s kappa score = 0.89"
  - "(220)" count in parentheses after "majority"
  - "over 75% of all games"; "66 percent" in intro
  - "between 70.5 and 93.2 milliseconds with an average of 80.7 milliseconds" [P12]
  - "about 2x higher" [P49]
- Tense, person, hedging: present tense for what figures show; past for what participants reported; no "we found"; hedges "about", "generally", "relatively", "perhaps". Before a number: "about", "over", "most", "the mode"; after a number: a contrast with "However".
- Number load: values live in prose and tables; one to three numbers per results sentence. Most number-dense: "The mean network problem frequency is 2.31 with a standard deviation of 1.23." [P46] or "The distribution is right-skewed, with a mode of 5, mean of 3.66 and median of 4."
## C. Characteristic words
1. "Generally," - "Generally, there is an inverse relationship"
2. "about" - "about 85 milliseconds"
3. "over" - "over 240 users"
4. "relatively" - "relatively infrequent"
5. "However," - "However, there is considerable variation"
6. "Overall," - "Overall, the average minimum latency"
7. "most" / "the vast majority" - "most users play between 1 and 3"
8. "Hence," - "Hence, we break down games into genres"
9. "Moreover," - "Moreover, past surveys are all about 10 years old"
10. "In addition," - "In addition, their survey asked"
11. "Thus," - "Thus, the final count"
12. "considerable" - "considerable variation across responses"
13. "users" - "users claim they notice"
14. "participants" - "The 243 participants reported"
15. "depicts" - "Figure 1 depicts the global distribution"
16. "glean" / "ascertain" - "to glean what users think"; "ascertaining player perceptions"
17. "similar to our work" - "While similar to our work"
18. "unless otherwise noted" - "unless otherwise noted"
19. "respectively" - "latency, respectively, for games at each pacing level"
20. "but when they do" - "but when they do occur"
## D. Against the reference profiles
- Person noun | matches advisor | "users" dominant ("Users find network issues", "243 users"), "players" in related work, "participants" for sample.
- Own earlier work | not applicable | no self-citation.
- Related work tense | matches advisor | "Oliveira and Henderson [15] present", "Dick et al. [11] analyze".
- Mean sentence length | matches advisor | long sentences of 25-45 words in intro and conclusion.
- "we" per 1k | matches neither | "we" is rare (about 10 uses in about 2,800 words), mostly "we employ", "we created", "we break down".
- Past-tense verb share | matches advisor | mostly present, past limited to participants' actions and procedure.
- Descriptives | matches neither | prose "a mean of 3.63 and a standard deviation of 1.48" not "M = x, SD = y".
- Effect sizes | matches advisor | none; no tests either.
- Caption style | matches student | fragments with final period ("Age.", "Frequency of network problems."), though 2-9 words.
- Definition before use | matches advisor | genre definitions in separate Table 5, referred to before figures.
- Conclusion future work | matches neither | "Future work includes: 1) ..., 2) ..., and 3) ..." numbered inline list.
- Roadmap | matches advisor | one sentence, comma-joined: "Section 2 describes ..., Section 3 details ..."
- Method sentence about the design | matches advisor | "we employ the following methodology".
- Units | matches advisor | "milliseconds" spelled out, never "ms" in prose.
- Headline N | matches advisor | "over 240 users", "Over 400 people responded" (approximate, not "Thirty-three (33)").
- Oxford comma | matches advisor | "WiFi, Wired, Mobile and combinations" and "Belgium and Canada" without final comma (mixed).
- "since" per 1k | matches neither | none observed.
## E. If a writer with the student's habits imitated this paper
1. They would write "ms" and "thirty-one participants"; this paper writes "milliseconds" and "over 240 users".
2. They would report "(M = 21.6, SD = 5.5)"; this paper says "a mean of 3.63 and a standard deviation of 1.48".
3. They would add effect sizes and Bonferroni tests; this paper has no inference at all.
4. They would use "players" throughout; this paper uses "users" and "participants" freely.
5. They would write results in past tense ("found", "showed"); this paper uses present for figures.
6. They would write a "Future work could ..." sentence; this paper has "Future work includes: 1) ... 2) ... 3) ...".
7. They would include a limitations paragraph; this paper has none, only "perhaps owing to".
8. They would define terms inside the figure paragraph; this paper uses a Table 5 and separate numbered steps, and states axes in a fixed "x-axis ... y-axis ..." formula.
## F. Register and word choice
- Academic vocabulary:
  - "glean" - "to glean what users think"
  - "ascertain" - "ascertaining player perceptions"
  - "manifest" - "can manifest in a less responsive"
  - "penetration" - "growth and penetration of the Internet"
  - "comprise" - "gamers comprise 66 percent"
  - "attribute" - "attribute disruptions in their gameplay"
  - "differentiation" - "no clear differentiation between"
  - "distilled" - "distilled the list to 7 final genres"
  - "mitigate" - "can mitigate perceived delay"
  - "disrupt/disruptions" - "attribute disruptions"
  - "dispersed" - "geographically-dispersed players"
  - "depicts" - "Figure 1 depicts"
  - "solicit" - "Solicit survey participation"
  - "suffer" - "competitive games suffer the most"
  - "commensurate" not used; "correlate" - "limits that also correlate with"
- Nominal style: "growth and penetration of the Internet"; "perception of latency"; "the frequency and severity of network degradations"; "delay compensation algorithms"; "player interactivity"; "differentiation"; "inconsistency of the view of the world"; "solicitation email".
- Plain spots: "(give us your best guess)" [P19]; "Unfortunately, there are nearly as many genres ... as we have games." [P30]; "Friends and family" [P22].
- Verbs: (a) authors do: present, employ, create, solicit, assign, distill, ask, break down, remove, analyze; (b) data show: show, depict, indicate, range, vary, suffer, make up, correlate, fit, list. Typical quotes: "Table 1 lists the number of participants obtained via the survey." [P23]; "Figure 1 depicts the global distribution" [P24]; "Hence, we break down games into genres" [P31]; "we employ the following methodology" [P14].
- One-sentence fingerprint:
  1. "What is not well-understood is how latency is currently perceived by players for the games they play." [P6]
  2. "Analysis of the results shows:" [P9]
  3. "Unfortunately, there are nearly as many genres used to describe games as we have games." [P30]
  4. "Generally, there is an inverse relationship between latency limits and pacing" [P45]
  5. "Network problems are relatively infrequent, but when they do occur the effects of latency are severe." [P49]
