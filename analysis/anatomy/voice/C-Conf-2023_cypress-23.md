# Voice: Machine Learning Prediction of Just Dance Exergame Enjoyment from Mobile Sensor Data (C-Conf-2023_cypress-23)
claypool_lab | 2023 | Proceedings of the IEEE Conference on Games (COG)
Note: figure captions in the extraction carry the results prose; they are cited as [cap Fig N]. Counts are rough.
## A. Section by section
### Abstract
- Moves in order:
  - Context and problem: inactivity, exergames, the 95% / 85% attrition statistic.
  - Hypothesis and aim: "We posit" early detection allows recommendation; "In this paper, we investigate" ML on smartphone data.
  - Result and caveat: IEQ labels, best classifier and accuracy, features, preliminary, more data planned.
- Sentence shapes: "Exergames, which gamify ...", "However, sustaining long-term ...", "We posit that ...", "In this paper, we ...", "Analysis of data from ...", "Our results are ...". Present perfect and present tense; "we" acts in aim and plan sentences; sentences 20-35 words; one dash and one parenthetical; numbers 95%, 85%, 75%.
- Templates:
  - {Games}, which {gloss}, have been shown to be effective at {goal}.
  - We posit that if {detected early}, {problem} can be countered by {remedy}.
  - Analysis of data from a user study shows {method} achieves {N%} accuracy.
  - Our results are preliminary but encouraging and we plan to {improve}.
- Quotes:
  - "We posit that if detected early, waning player exergame enjoyment can be countered" [P1]
  - "Our results are preliminary but encouraging and we plan to improve on our results" [P2]
### Introduction
- Moves in order:
  - Motivation: health, exergames, retention number, vision (Cypress), focus; Challenges: four chained difficulties.
  - Approach: study, labels, features, binary first step; Key Findings: counts and best accuracy.
- Sentence shapes: "Physical inactivity increases ...", "Many young adults do ...", "Several studies have confirmed ...", "Our overall vision is ...", "This paper focuses on ...", "Moreover, exergame enjoyment may ...", "Finally, enjoyment class boundaries ...". Present and present perfect; actor is "we" or "this paper"; sentences 15-30 words; run-in labels start each paragraph; parentheses for glosses; few numbers.
- Templates:
  - {Topic} presents unique challenges including that {problem}.
  - Our overall vision is to research and develop {system}, a {type} that {function}.
  - This paper focuses on investigating whether {question}.
  - Out of {N} features extracted, we found {type} to be most predictive.
- Quotes:
  - "Our overall vision is to research and develop Cypress, a cyber-physical recommender system" [P3]
  - "Moreover, exergame enjoyment may manifest slightly differently in different users" [P4]
  - "as a first step that is actionable" [P5]
### Related work
- Moves in order:
  - Smartphone sensing and game analytics: labelled run-in, cited examples, scope line.
  - Implicit and physiological indicators: continuum, link to Cypress, contrast, excluded from scope.
- Sentence shapes: "Kuhn et al. [3] sensed ...", "Bao et al. [4] sensed ...", "Prior work includes using ...", "Predictions using these metrics ...", "Our work focuses on ...". Past tense for specific cited studies, present for general descriptions; actor is the cited author; rapid string of "[n]" lists; sentences 15-40 words; each paragraph ends with "Our work ...".
- Templates:
  - {Author} et al. [n] sensed {X} by classifying data from {Y}.
  - Prior work includes using analytics to: {a}, {b}, and {c}.
  - Our work explores {attribute} that predict {outcome}.
  - This paper does not consider {X}, but such approaches could be complimentary to our work.
- Quotes:
  - "Kuhn et al. [3] sensed whether party attendees were enjoying the music" [P7]
  - "Our work focuses on enjoyment of exergames." [P7]
  - "Predictions using these metrics were up to 90% accurate." [P8]
### Methodology (game, instrument, pilot, experiments, features, classification)
- Moves in order:
  - Game description and reason for choice; instrument (IEQ) and its origin.
  - Pilot study with exaggerated movement; main experiment: sample, one at a time, numbered steps.
  - Pre-processing pointer to a table; feature extraction (count, then definitions with equations); classifier list and cross-validation.
- Sentence shapes: "Players start by ...", "We decided upon using ...", "We gathered fifty two ...", "We administered a pre-experiment ...", "This feature is defined as ...", "Machine Learning classifiers we explored ...". Past tense, active "we" for procedure; present for definitions and for game description; sentences 12-45 words; few parentheses except software names; numbers spelled out for sample ("fifty two") and in digits for specs.
- Templates:
  - We gathered {N} individuals to participate in a controlled {game} user study.
  - We administered a {survey}, where participants provided {info}.
  - This feature is defined as {definition}.
  - {Item} was selected because {reason}.
  - {Classifiers} we explored for {task} included {list}.
- Quotes:
  - "Experiments were performed one participant at a time." [P14]
  - "We set the application to capture user motion data every 10 milliseconds." [P15]
  - "It is considered here because of its promising performance in prior work." [P21]
### Results or analysis
- Moves in order:
  - Demographics sentence (gender); age and exercise hours figures; sample sensor trace.
  - E-score by gender, vs stated enjoyment, vs exercise; CDF of E-scores with medians and means.
  - Feature correlations with an explanation; classifier results, best model; confusion matrix.
- Sentence shapes: "Figure 5 shows ...", "There was no statistically ...", "As shown by the ...", "There is little difference ...", "The J48, SMO, and ...", "Most values lie on ...". Past tense for what participants did, present for what a figure shows and what it suggests; actor is the figure or the data, "we" is absent; sentences 12-40 words; one or two numbers per sentence.
- Templates:
  - Figure {N} shows {what is plotted}.
  - There was no statistically significant difference between {A} and {B} at a 0.05 significance (p value {x}).
  - The median {measure} overall was {x}, while the median for {subset} was {y}.
  - This suggests that {interpretation} (p value < {x}) with a correlation of {r}.
- Quotes:
  - "Figure 8 shows gender-specific box plots of E-scores for Just Dance." [cap Fig 8]
  - "There is little difference between these distributions" [cap Fig 11]
  - "Most values lie on the leading diagonal" [P27]
### Discussion
- Absent. Interpretations sit inside caption paragraphs ("These features could be most correlated ... to E-score because ...").
### Limitations
- Moves in order: two limitation sentences in the final paragraph, no own section.
- Sentence shapes: "While encouraging, our work has limitations ...", "In our experiments, we restricted ..."; present perfect/past; "we" as actor; 15-25 words.
- Templates:
  - While encouraging, our work has limitations that we plan to address future work.
  - In our experiments, we restricted {X}, which may have affected our results.
- Quotes:
  - "we restricted how players select songs, which may have affected our results" [P29]
### Conclusion and future work
- Moves in order:
  - Recap ("This study explored ..."), method list, headline result, features, verdict: preliminary but encouraging.
  - Limitations, then five short plans.
- Sentence shapes: "This study explored ...", "Machine learning modeling utilized ...", "The Naive Bayes ...", "We also plan to ...", "Finally, we would like to ..."; past tense for recap, "will/plan/would like" for plans; sentences 8-35 words.
- Templates:
  - This study explored {task} from {data} gathered from {source}.
  - In the future, we will investigate {X}.
  - We also plan to {Y}, which would facilitate {Z}.
  - Finally, we would like to {W}.
- Quotes:
  - "Our results are preliminary but encouraging." [P28]
  - "Finally, we would like to predict enjoyment of other exergame types." [P29]
## B. Results reporting
- Bringing in a figure: "Figure N shows {topic}." Then one sentence of context (who/what), then one or two readings (medians, counts), then an interpretation ("This suggests", "indicating that"). Examples: "Figure 11 shows the Cumulative Distribution Function (CDF) of E-scores." [cap Fig 11]; "Figure 6 shows the number of hours of physical activity for participants per week." [cap Fig 6]
- Statistics formats, once each:
  - "at a 0.05 significance (p value 0.075)" [cap Fig 8]
  - "(p value < 0.0001) with a correlation of 0.68" [cap Fig 9]
  - "(i.e., p values less than 0.05)" [cap Fig 12]
  - "approximately 57.3" and "75% accuracy" [cap Fig 11, P6]
  - table cells: "69.4%", "0.389", "0.677" (accuracy, Kappa, ROC area) [Fig 13]
  - "10-fold Cross-validation approach ... 90-10 training-test set split" [P25]
- Tense, person, hedging: results are past tense for participants, present for figures ("shows"); no "we"; hedges "could", "suggests", "albeit weakly correlated", "may have", "approximately". Before a number: figure name and what is plotted; after a number: contrast or interpretation.
- Number load: values live in the caption paragraphs and Fig 13 table, little in main-text prose; typical results sentence carries 1-3 numbers. Most dense: "The median E-score overall was 59 for both song data, while the median E-score for the first song was 58." [cap Fig 11]
## C. Characteristic words
1. "In this paper, we investigate" - aim phrase [P1]
2. "We posit that" - hypothesis [P1]
3. "Specifically," - narrows a claim [P1]
4. "in turn" - chain of inference ("These, in turn, are predicted") [P1]
5. "Moreover," - adds challenge [P4]
6. "Finally," - closes a list [P4, P29]
7. "unique challenges" - problem framing [P4]
8. "Our overall vision is" - system vision [P3]
9. "related to our work" - positions prior work [P8]
10. "Our work focuses on" - scope closer [P7]
11. "preliminary but encouraging" - hedge+positive [P28]
12. "may have affected" - hedge [P29]
13. "could be" - hedge ("could be complimentary") [P10]
14. "shows" - figure verb ("Figure 5 shows")
15. "suggests" / "indicating that" - interpretation [cap Fig 9, Fig 11]
16. "statistically significant" - test wording [cap Fig 8]
17. "most predictive" - result adjective [P6]
18. "the best results" / "best performing" - ML result [P6, P27]
19. "We plan to" / "we would like to" - future [P29]
20. "users" / "participants" / "players" mixed - person nouns [P3, P14, P11]
## D. Against the reference profiles
- Mean sentence length | matches advisor | sentences often 20-35 words, long cited lists.
- "we" per 1k | matches advisor | "we" in intro/method only, results have none (rough).
- "our" per 1k | matches student | "our work", "our results", "our approach" frequent (about 12 uses in 1,900 words, rough).
- Related work tense | matches advisor | present ("is related to our goal") for general, past for specific cited authors ("sensed").
- Own earlier work | matches advisor | no self-citation in third person; cited authors named.
- Hedges per 1k | matches advisor | "may", "could", "suggests", "approximately" common.
- "since" per 1k | matches neither | one use ("since they impose minimal user burden"), roughly 0.5/1k.
- Oxford comma share | matches advisor | mixed: "accelerometer, gyroscope and game features" (no Oxford) vs "x, y, and z".
- Spaced units | matches student | "0.5 Hz to 3 Hz", "10 milliseconds", "5 second windows".
- "ms" vs "milliseconds" | matches advisor | "milliseconds" spelled out, no "ms".
- Headline N | matches neither | "fifty two individuals", no parenthetical numeral.
- Person noun | matches advisor | "users", "participants", "players" mixed with users common.
- Descriptives | matches neither | "median E-score overall was 59", no M/SD.
- Effect sizes | matches advisor | none.
- Caption style | matches advisor | Title-case noun phrase, no final period.
- Definition before use | matches student | definition within feature paragraph "This feature is defined as".
- Conclusion future work | matches student | "We also plan to ... We would also like to ..." with "In the future, we will".
- Method sentence about the design | matches student | "we conducted a study in which users played".
## E. If a writer with the student's habits imitated this paper
1. They would add (M = x, SD = y) after medians; this paper gives bare medians and "approximately 57.3".
2. They would write "Thirty-one participants"; this paper writes "fifty two individuals" and no numeral.
3. They would use "ms"; this paper spells "10 milliseconds".
4. They would name the test (t-test, Bonferroni, dz); this paper gives only "p value 0.075".
5. They would put limitations in a section; this paper gives two sentences inside the conclusion.
6. They would write sentence-style captions with final period; this paper uses Title Case noun-phrase captions with no period.
7. They would use past-tense related work ("found", "showed"); this paper uses "sensed" but also present general statements and ends with "Our work focuses on".
8. They would write a roadmap and numbered RQs; this paper has labelled run-in paragraphs ("Motivation:", "Challenges:") instead.
## F. Register and word choice
- Academic vocabulary (quote, 12 words or fewer):
  - "waning player exergame enjoyment" [P1]
  - "mitigate sedentary habits" - "can effectively mitigate sedentary habits" [P3]
  - "confounded by other conditions" [P4]
  - "intra-class variability" [P4]
  - "fine-grained classification challenges" [P4]
  - "implicit indicators of interest" [P9]
  - "require minimal inference" [P9]
  - "affective ludology" [P10]
  - "complimentary to our work" [P10]
  - "impose minimal user burden" [P9]
  - "expound on the most predictive features" [P18]
  - "predict imminent player attrition" [P8]
  - "encompasses hardware" [cap Fig 2]
- Nominal style:
  - "sustaining long-term engagement in games" [P3]
  - "Proactively detecting users' enjoyment or boredom levels" [P4]
  - "gamification of web applications" [P8]
  - "detect player disengagement" [P8]
  - "feature extraction and selection" [P28]
  - "machine learning classification algorithm" [P6]
  - "binary classification of enjoyment E-scores" [P6]
  - "intra-class variability" [P4]
- Plain spots:
  - "Players start by selecting the song they want to dance to." [P11]
  - "In one session we acted "excited" by exaggerating our movements." [P13]
  - "all proctors provided some privacy by not watching the participant play" [P15]
- Verbs: (a) authors/study: investigate, conducted, gathered, administered, explored, extracted, posit, plan, predict, classify. (b) data: shows, achieved, suggests, indicates, lie, correlated, were predicted, serves.
  - "In this paper, we investigate machine learning to predict user enjoyment" [P1]
  - "We administered a pre-experiment survey" [P15]
  - "The Naive Bayes classification algorithm achieved the best results" [P6]
  - "Most values lie on the leading diagonal" [P27]
- Fingerprint sentences:
  - "We posit that if detected early, waning player exergame enjoyment can be countered" [P1]
  - "Our overall vision is to research and develop Cypress, a cyber-physical recommender system" [P3]
  - "Moreover, exergame enjoyment may manifest slightly differently in different users" [P4]
  - "Our work focuses on enjoyment of exergames." [P7]
  - "Our results are preliminary but encouraging." [P28]
