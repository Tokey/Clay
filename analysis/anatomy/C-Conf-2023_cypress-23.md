# Anatomy: Machine Learning Prediction of Just Dance Exergame Enjoyment from Mobile Sensor Data (C-Conf-2023_cypress-23)
Note: the text extraction mislabels many headings as [related_work] and drops P-numbers from figure captions, which carry most of the results prose. Quotes from captions are tagged [cap Fig N].
## 1. Study type and thinking process
- Study type: measurement study + model (supervised ML classification on data from a user study); short conference paper (IEEE COG), preliminary results.
- Research questions / goals (inferred; no numbered RQs): can machine learning on smartphone accelerometer and gyroscope data predict whether a player enjoys Just Dance? Stated goal: "This paper focuses on investigating whether users' enjoyment or boredom levels while playing the Just Dance exergame can be detected" [P3].
- Motivation chain:
  - Context: physical inactivity is a health problem; exergames "gamify physical activity" and work [P3].
  - Problem: retention; "95% of all new game players stop playing within 3 months" [P3].
  - Gap: no system actively monitors exergame enjoyment and recommends new games; sensor data are noisy and class boundaries fuzzy [P4].
  - "This paper": a first step toward Cypress, a cyber-physical recommender; here only enjoyment detection [P3, P5].
  - Approach: user study (Just Dance Now, 52 participants), IEQ E-scores as ground truth, 31 features, Weka classifiers [P5, P14, P18, P25].
  - Key findings: Naive Bayes, 75% accuracy for two bins; energy-based features most predictive [P6].
  - Implications: "Our results are preliminary but encouraging" [P28]; more data and deep learning planned.
- Design decisions with justification:
  - Binary classification | "as a first step that is actionable" | "enjoying vs. not enjoying the exergame" [P5].
  - Just Dance as exergame | song length and prior work | "its three- to five-minute songs were an ideal length for experiments" [P11].
  - Pilot with exaggerated movement | to test the pipeline | "extreme cases where we attempted to exaggerate movements" [P13].
  - IEQ as ground truth | measures immersion; the E-score is the label | "To generate ground truth enjoyment labels (or E-Scores)" [P12].
  - Implicit indicators only | minimal user burden | "since they impose minimal user burden beyond installing the client app" [P9].
  - 3 features in best model | significance filter, with an admitted exception | "we added radioSpectralPeak_DCT because it had a P-value of 0.0502" [cap Fig 13 image].
  - Second song chosen by participant | test whether chosen song is enjoyed more | "the second songs (the ones participants chose) were enjoyed more" [cap Fig 11].
- User study details:
  - Design: single group, two songs per person (first "Taste the Feeling" fixed, second self-chosen); no stated IV manipulation, no counterbalancing.
  - IVs/levels: song (assigned vs chosen) only implicit; predictors are sensor features. DVs: IEQ E-score (0-80 scale as drawn), binary enjoyment label, post-survey yes/no enjoyment question.
  - N: "We gathered fifty two individuals"; ages "eighteen to twenty-three"; 30 male, 21 female, 1 not declared [P14, P26]. Recruitment: students at the university [cap Fig 5]. Compensation: not stated.
  - Hardware: smartphone running AndroSensor, sampling "every 10 milliseconds"; screen distance "seven to ten feet" [P15]. Session length: one song of 3 to 5 minutes, twice.
  - Questionnaire: pre-survey (age, gender, weekly exercise), IEQ after each song with "strongly disagree to strongly agree" items, post-survey yes/no on enjoyment [P15, P16]. Practice rounds: none. Exclusions: none stated.
- Analysis performed, and order of presentation: demographics (age, exercise hours) -> sample sensor trace -> E-score by gender -> E-score vs stated enjoyment -> E-score vs exercise -> CDF of E-scores -> feature/E-score correlations -> classifier accuracy table -> confusion matrix. Tests: p-values and a correlation; models by 10-fold cross-validation in Weka.
- Claim scoping: heavy self-hedging; "preliminary but encouraging", "weakly correlated", "could be most correlated"; one song restriction admitted as a limitation [P28, P29, cap Fig 12]. No generalization claims beyond exergames; future goal widens to other exergame types.
## 2. Section-by-section move map
### Abstract - purpose: context, gap, approach, headline result
- [P1] Context+problem: exergames and retention statistic | template: {Class of games}, which {gloss}, have been shown to be effective at {goal}.
- [P1] Hypothesis: "We posit that" detection allows early recommendation | template: We posit that if {detected early}, {problem} can be countered by {remedy}.
- [P1] Aim: "In this paper, we investigate" ML for prediction | template: In this paper, we investigate {method} to predict {outcome} by analyzing {data}.
- [P1] Method detail: ground truth and sensors | template: Specifically, "ground truth" scores for {X} obtained from {instrument} are inferred from {behaviors}.
- [P1-P2] Result and preliminary caveat | template: Analysis of data from a user study shows {method} achieves {N%} accuracy ... Our results are preliminary but encouraging and we plan to {improve}.
### I Introduction - purpose: motivate, define vision, challenges, approach, findings (labelled run-in paragraphs)
- [P3] "Motivation:" health context, retention statistic, vision (Cypress), focus | template: Our overall vision is to research and develop {system}, a {type} that {does}.
- [P4] "Challenges:" four challenges chained by Moreover/Finally | template: {Task} presents unique challenges including that {noise}.
- [P5] "Approach:" study, labels, features, binary first step | template: To generate labeled data for {ML}, we conducted a study in which {users did X} and reported {Y}.
- [P6] "Key Findings:" counts and accuracy | template: Out of {N} features extracted, we found {type} features to be most predictive.
- No roadmap paragraph.
### II Related Work - purpose: position against smartphone sensing and game analytics
- [P7] Topic-label run-in head "Smartphone sensing of enjoyment:" with cited examples, closes with "Our work focuses on ..." | template: {Author} et al. [n] sensed {what} by classifying data from {source}.
- [P8] "Game analytics [13]:" list of uses, accuracy, closing contrast | template: Prior work includes using analytics to: {a}, {b}, and {c}.
- [P9] Implicit indicators: explicit/implicit continuum, link to Cypress | template: {X} require {little} inference. {Y} require some inference to deduce {Z}.
- [P10] Physiological indicators: contrast, scope exclusion | template: This paper does not consider {X}, but such approaches could be complimentary to our work.
### III-style background (Just Dance Gameplay, IEQ) - purpose: describe the game and the label instrument
- [P11] Game description in 3 sentences, then selection reason | template: We decided upon using {game} as our primary exergame. {Game} was selected because {reasons}.
- [P12] Instrument: IEQ, author cite | template: ... participants were administered the {instrument}, developed by {authors} [n].
### Methodology (Pilot, Experiments, Pre-processing, Features, ML) - purpose: procedure and pipeline
- [P13] Pilot study narrative | template: To establish {X}, we conducted a pilot study to see if {Y}.
- [P14] Participants and one-at-a-time design | template: We gathered {N} individuals to participate in a controlled {game} user study.
- [P15-P16] Numbered procedure steps 2-9 (step 1 lost in extraction) | template: We {verb} the {thing}. / The participant {verb}...
- [P17] Pre-processing, pointer to Table 4 | template: Various {approaches} were explored as summarized in {Table}.
- [P18] Feature count and scope | template: A total of {N} ... features were extracted ... Here, we only expound on the most predictive features.
- [P19-P24] Feature definitions with equations | template: This feature is defined as {definition}. It is considered here because of its promising performance in prior work.
- [P25] Classifiers and validation | template: {Classifiers} we explored for {task} included {list}.
### Results (Participant Demographics, ML E-Score Classification) - purpose: describe sample and report accuracy
- [P26] Demographics in one sentence | template: The majority of participants ({n}) were male, while {m} were female.
- [P27] Confusion matrix reading | template: The confusion matrix for the best performing model is shown in Figure {N}. Most values lie on ...
- [cap Figs 5-13] Results carried by long caption paragraphs: "Figure N shows {what}. {Reading}."
### VI Conclusion and Future Work - purpose: recap and plan
- [P28] Recap: "This study explored ...", method, best result, features, "preliminary but encouraging" | template: This study explored {task} from {data} gathered from {source}.
- [P29] Limitations then plans, each a short sentence | template: In the future, we will investigate {X}. We also plan to {Y}. Finally, we would like to {Z}.
## 3. Signature phrasing (verbatim)
### section openers
- "Physical inactivity increases the risk of many ailments including obesity" [P3]
- "Proactively detecting users' enjoyment or boredom levels is a key task" [P4]
- "In this paper, we investigate whether machine learning analyses of data from mobile phone sensors" [P5]
- "Various indicators of exergame interest can be placed on an explicit/implicit continuum" [P9]
- "This study explored the prediction of the Just Dance exergame enjoyment" [P28]
### paragraph openers
- "Smartphone sensing [1], [2] in which data from the smartphone's sensors" [P7]
- "Analyzing game player data quantitatively in order to understand behavior is related to our work." [P8]
- "Players start by selecting the song they want to dance to." [P11]
- "A total of 31 time, frequency, wavelet, statistical and information theory features were extracted" [P18]
- "The majority of participants (30) were male, while 21 participants were female" [P26]
### transitions
- "Moreover, exergame enjoyment may manifest slightly differently in different users" [P4]
- "Finally, enjoyment class boundaries such as between enjoying and not enjoying, may not be very distinct" [P4]
- "These, in turn, are predicted by data gathered by the phone's sensors" [P1]
- "However, sustaining long-term engagement in games (including exergames) is a challenging research problem" [P3]
- "Then, while holding their smartphone, players follow the moves of the on-screen dancer" [P11]
### introducing figures and tables
- "The confusion matrix for the best performing model is shown in Figure 14." [P27]
- "Figure 5 shows the age distribution of participants in the Just Dance Study." [cap Fig 5]
- "Figure 8 shows gender-specific box plots of E-scores for Just Dance." [cap Fig 8]
- "Figure 3 presents and overview of our proposed approach." [cap Fig 3]
- "as summarized in Table 4" [P17]
### reporting results and numbers
- "The Naive Bayes classification algorithm achieved the best results, achieving 75% accuracy" [P6]
- "The median E-score overall was 59 for both song data, while the median E-score for the first song was 58." [cap Fig 11]
- "The average for both song data was approximately 57.3" [cap Fig 11]
- "Most of the participants exercised between zero to five hours of physical activity per week." [cap Fig 6]
- "Out of 31 statistical features extracted, we found energy-based features" [P6]
### statistical reporting
- "no statistically significant difference between males and females at a 0.05 significance (p value 0.075)" [cap Fig 8]
- "(p value < 0.0001) with a correlation of 0.68" [cap Fig 9]
- "statistically significant (i.e., p values less than 0.05)" [cap Fig 12]
- "10-fold Cross-validation approach was utilized with a 90-10 training-test set split." [P25]
- "There is no apparent relationship between the amount that the participant exercised" [cap Fig 10]
### describing the game and system
- "players follow the moves of the on-screen dancer and their choreographed routine" [P11]
- "Cypress, a cyber-physical recommender system that actively monitors user enjoyment of exergames played" [P3]
- "Androsensor is a smartphone app that captures sensor data including the gyroscope and accelerometer" [P15]
### procedure, participants, hardware
- "We gathered fifty two individuals to participate in a controlled Just Dance Now user study." [P14]
- "Experiments were performed one participant at a time." [P14]
- "We set the application to capture user motion data every 10 milliseconds." [P15]
- "all proctors provided some privacy by not watching the participant play" [P15]
- "Model training was done in the Weka Machine Learning library." [P25]
### citing prior work
- "Kuhn et al. [3] sensed whether party attendees were enjoying the music" [P7]
- "Bao et al. [4] sensed users' facial expressions" [P7]
- "Other smartphone sensing examples include daily moods [5], human personality [6]" [P7]
- "Playnomics proposes an engagement score that combines attention (minutes played), loyalty" [P8]
- "developed by Jennett et al. [25]" [P12]
### hedging and limiting
- "may be confounded by other conditions, such as environment or player mood" [P4]
- "although the E-scores for the both songs are consistently slightly higher" [cap Fig 11]
- "(albeit weakly correlated)" [cap Fig 12]
- "This suggests that the E-score calculation was a good gauge" [cap Fig 9]
- "a person expending more energy while playing could be enjoying it more" [cap Fig 12]
### limitations
- "we restricted how players select songs, which may have affected our results" [P29]
- "While encouraging, our work has limitations that we plan to address future work." [P29]
- "This paper does not consider physiological indicators of interest or enjoyment" [P10]
### future work
- "Machine learning regression to estimate actual enjoyment scores will be explored in future work." [P5]
- "We also plan to collect more data, which would facilitate the use of deep learning approaches" [P29]
- "We would also like to deploy our machine learning enjoyment predictors and compare them to human raters." [P29]
- "Finally, we would like to predict enjoyment of other exergame types." [P29]
### conclusion closers
- "Our results are preliminary but encouraging." [P28]
### abstract sentences
- "We posit that if detected early, waning player exergame enjoyment can be countered" [P1]
- "In this paper, we investigate machine learning to predict user enjoyment of the Just Dance exergame" [P1]
- "Analysis of data from a user study shows the Naive Bayes classification algorithm achieves the best results" [P1]
## 4. Figures and tables
(Table 4 is referred to in P17 but its crop is not listed; Fig 13 is a table-like image of accuracy blocks.)
- Fig 1 | intro/background | screenshot | Just Dance gameplay | sentence-case-ish title fragment, no period: "Screenshot from Just Dance Exergame" | no in-text reference found | placed near start.
- Fig 2 | background | taxonomy diagram (hardware, location, players, genres) | adapted from Agu et al. [18] | title-case fragment, no period | "Figure 2 shows a taxonomy of exergames adapted from Agu et al. [18]" | reference text appears in the figure paragraph.
- Fig 3 | method | pipeline flow diagram | raw data -> segmentation -> features -> classifier | title-case noun phrase, no period | "Figure 3 presents and overview of our proposed approach." | after reference.
- Fig 4 | method | summary diagram/table of pre-processing | window and bin sizes | Title-case, no period | "as summarized in Table 4" (label mismatch Table vs Fig) | after.
- Fig 5 | results | histogram of age | age vs count | "Age Distribution of Participants in Just Dance Study" | "Figure 5 shows the age distribution of participants" | after.
- Fig 6 | results | bar chart/histogram of weekly exercise hours | hours vs participants | title-case, no period | "Figure 6 shows the number of hours of physical activity for participants per week." | after.
- Fig 7 | results | line plot, accelerometer magnitude over time | single sample session | title-case, no period | "Figure 7 shows sample sensor data collected during gameplay" | after.
- Fig 8 | results | box plots by gender | E-score by gender | "Gender-specific Box Plots of E-scores" | "Figure 8 shows gender-specific box plots of E-scores for Just Dance." | after.
- Fig 9 | results | box plot, x = whether subject stated enjoyment (No/Yes), y = E-score, red median, red + outliers (viewed) | "Box Plots of Participant Enjoyment vs. E-score" | "As shown by the E-scores from the second song" | after.
- Fig 10 | results | box plots by exercise-hour bucket | E-score vs hours | "Box Plots of Number of Hours of Physical Activity per Week vs. E-scores" | "Figure 10 shows boxplots of the number of hours of physical activity per week vs. E-scores." | after.
- Fig 11 | results | CDF of E-scores, one vs two songs | "Cumulative Distribution Function (CDF) of E-scores" | "Figure 11 shows the Cumulative Distribution Function (CDF) of E-scores." | after.
- Fig 12 | results | correlation bar/table of features vs E-score, sorted by |r| | "Correlation between Features and E-Score (2 songs) in Just Dance Exergame" | "Figure 12 shows the correlation between Features and E-Score (2 songs)" | after.
- Fig 13 | results | table blocks (viewed): rows Correctly Classified Instances, Kappa, ROC area; columns Random Forest, J48, SMO, Naive Bayes; best column highlighted yellow; footnote explaining an added feature | "Machine Learning Classification Results for Just Dance Exergame" | "Figure 13 shows machine learning classification results for the Just Dance Exergame." | after.
- Fig 14 | results | confusion matrix | "Confusion Matrix for the Best Performing Model using Naive Bayes Classifier" | "The confusion matrix for the best performing model is shown in Figure 14." | after, same paragraph.
- Caption style overall: "Fig. N." + Title Case noun phrase, 4-14 words, no final period; long explanatory text is placed in the body, not the caption.
## 5. Numbers, units and statistics conventions
- Units: spaced ("0.5 Hz to 3 Hz", "5 second windows", "2.5 seconds", "10 milliseconds"); "milliseconds" spelled out; "1-second segments" hyphenated adjective; "seven to ten feet".
- Small counts spelled in words in prose ("fifty two", "eighteen to twenty-three", "three- to five-minute"), but digits for list counts ("31 features", "27 ... 4").
- Percents: "75% accuracy", "95% of all new game players"; tables use one decimal ("69.4%", "65.0%").
- Means/medians: no SD or CI; "The median E-score overall was 59"; "approximately 57.3" and "approximately 55.9".
- Tests: "p value 0.075", "(p value < 0.0001)", "p values less than 0.05"; no test name given (no t-test, no statistic, no df). Correlation: "with a correlation of 0.68" (type of r unspecified).
- Effect sizes: none; classification uses Kappa and ROC area in the table.
- Significance wording: "statistically significant difference ... at a 0.05 significance"; a near-miss threshold is tolerated ("P-value of 0.0502, which is close enough").
- Decimals in prose are rare; most numerics sit in Fig 13 and captions.
- Equations are given in-line with "defined in Equation 1".
## 6. Notable absences (things this paper never does)
- No numbered RQs or contribution list, and no roadmap sentence.
- No Discussion section; interpretation is embedded in figure captions.
- No stand-alone Limitations section; limitations occupy half of the last paragraph.
- No SDs, confidence intervals, effect sizes (d) or Bonferroni correction, and no named inferential test.
- No participant compensation, IRB mention, or exclusion criteria.
- No counterbalancing; song order fixed (first song assigned).
- No "we" in results paragraphs; results caption text uses "Figure N shows" and passive/stative voice.
- No first-person-plural "our" overuse; "our" appears but mostly as "our work/our results".
- No related-work comparison of accuracy to prior systems.
- Captions are not explanatory sentences with final periods.
## 7. The 12 most specific rules an imitator must follow
1. Open intro paragraphs with a bold-style run-in label ("Motivation:", "Challenges:", "Approach:", "Key Findings:") followed by prose.
2. State the headline result in the abstract, the intro "Key Findings" paragraph and the conclusion, with identical wording ("75% accuracy for binary classification").
3. Introduce a vision before the scope: "Our overall vision is to ..." then "This paper focuses on ...".
4. Chain challenges with "Moreover," and "Finally," in one paragraph of four sentences.
5. Cite prior work as "{Author} et al. [n] sensed {X} by classifying {Y}" in simple past, then end the paragraph with "Our work focuses on ...".
6. Define each feature with "This feature is defined as ..." and add why it was considered ("because of its promising performance in prior work").
7. Describe procedure as numbered steps in past tense with "We ..." or "The participant ...".
8. Write each figure as "Figure N shows {noun phrase}." followed by one or two reading sentences; the figure text may live in the caption block.
9. Report statistics as "(p value 0.075)" with the threshold phrased "at a 0.05 significance"; no test names or SDs.
10. Give central tendency as "The median E-score ... was 59 ... The average ... was approximately 57.3".
11. Use caption format "Fig. N. Title Case Noun Phrase" with no final period.
12. End with "Our results are preliminary but encouraging." then a limitation paragraph built from "In the future, we will ...", "We also plan to ...", "Finally, we would like to ...".
