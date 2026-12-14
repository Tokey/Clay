# Anatomy: Cypress: A Cyber-Physical Recommender System to Discover SmartPhone Exergame Enjoyment (C-Conf-2016_cypress-recsys)
## 1. Study type and thinking process
- Study type: system/implementation (a vision / research-agenda paper for a workshop; no built system, no data, no results yet). Closest labels: system/implementation plus survey/taxonomy (a short related-work survey).
- Research questions / goals (inferred, plus one stated objective):
  - Stated objective, verbatim: "Our objective is to research and develop Cypress, a cyber-physical recommender system" [P1].
  - Inferred RQ1: can smartphone sensor data (accelerometer, gyroscope, steps, session events) be classified into exergame enjoyment levels?
  - Inferred RQ2: can predicted enjoyment scores (E-Scores) plus user and game profiles drive useful exergame recommendations?
  - Inferred RQ3: does Cypress raise physical activity long-term (deferred to a randomized controlled trial, [P27]).
  - There is no numbered RQ list; the five "Cypress ... that:" capabilities in [P8] play that role.
- Motivation chain:
  - Context: physical inactivity raises the risk of ailments and many young people lead "sedentary, 'online' lifestyles" [P2].
  - Context: exergames add gameplay to exercise, and energy expenditure (about 546 kcal/hour) is adequate as regular exercise [P3, P4].
  - Problem: "95% of all new game players stop playing within 3 months" so engagement is the key problem [P5].
  - Gap: exergame discovery is "manual, ad hoc and challenging"; recommendations follow mass popularity, and enjoyment measures are not exergame-specific [P1, P6].
  - This paper: a vision of Cypress with five capabilities (monitor, infer E-Score, learn profile, discover, recommend) [P7-P8].
  - Approach: a six-step research plan (Steps A-F) from pilot data through questionnaire, classification and recommender [P17-P22].
  - Expected findings: none reported; future claims are framed as plans ("will be used to recommend new exergames").
  - Implication: engaged, sustained exercise; long-term RCT planned as future work [P27].
- Design decisions with their stated justification:
  - Target smartphones | widely owned and dual use (platform plus sensor) | "Smartphones are widely owned across all demographics, ages, and socio-economic groups" [P9].
  - Implicit indicators of interest | low user burden | "can be gathered with minimal user burden" [P8].
  - Android as OS | availability | "Android will likely be the target mobile OS as it is widely available." [P18].
  - Two pilot exergames from different genres | coverage of genres | "(e.g., 1 dance and 1 treasure hunt exergame)" [P18].
  - Custom data-gathering app on top of Funf | Funf lacks features | "Funf does not currently retrieve user step count and game launch/end events" [P19].
  - New exergame-specific questionnaire | none exists | "Since no exergame-specific questionnaires exist, we will synthesize a new questionnaire" [P20].
  - Think-aloud transcripts | aid analysis | "generating a transcript to assist in data analysis" [P21].
  - Compare several classifiers (SVM, naive Bayes) in Weka | pick the best | "The best performing classifier will be used to generate a smartphone app" [P21].
  - LensKit for the engine | swappable algorithms plus offline evaluation | "ability to swap out different collaborative filtering algorithms" [P25].
  - Content-based filtering added | early raters, sparsity, gray sheep | "Cypress will utilize content-based filtering to enhance the LensKit module" [P25].
  - Work with any exergame without modification | scalability | "does not require any modifications to work on any exergames" [P24].
- If a user study (planned, not run): 
  - IVs / levels: 10 exergames (within-subject, implied); genre as profile attribute; gender balanced (15 male, 15 female).
  - DVs: ground-truth E-Score from a new questionnaire; implicit smartphone features (accelerometer, gyroscope, steps, session events); think-aloud transcript.
  - Within/between: within implied ("30 exergamers ... will play 10 different exergames"); counterbalancing not mentioned.
  - N = 30 planned; recruitment, compensation, session length, hardware model, practice rounds, exclusions: all unstated.
  - Questionnaire items and scales: unstated; will combine GEQ, IEQ and PACES elements [P20].
  - A pilot with 2 exergames precedes the main study [P18].
- Analysis actually performed: none. Planned: correlation and regression of E-Score against features; classification in a machine learning framework such as Weka; classifier comparison; recommender using game similarity, user similarity and predicted E-Score [P21, P22]. Order of presentation: problem, vision, scenario, related work, plan A-F, engine, conclusion.
- How claims are scoped, generalized and hedged:
  - Future will-statements carry the claims ("will be tallied", "will be compared").
  - Epistemic hedges: "likely", "should work", "could present", "potentially", "particularly".
  - Assertions flagged as the authors' stance: "We assert that:" [P5]; "We envision" [P7].
  - Generalizing from all games to exergames is hedged: "likely to be similar, or worse" [P5].
  - Feasibility is argued from prior work, not from evidence of its own [P12].
## 2. Section-by-section move map
### Abstract - purpose: state the problem and the objective in one paragraph
- [P1] problem-gap-objective: three claims then "Our objective" with a numbered 3-part capability list | template: Many {population} do not {behavior}, ...; {Technology}, which {gloss}, can {benefit}. However, {gap}. Our objective is to research and develop {system}, a {type} that 1) {a} 2) {b} 3) {c}.
### 1 INTRODUCTION - purpose: motivate exergame recommendation and list the envisioned system
- [P2] health stakes: stacks risk statistics, one per sentence, with citations | template: {Problem} increases the risk of {list of harms} and is one of the leading causes of {outcome} CITE.
- [P3] opportunity: names the alternative (pervasive games, exergames) and defines exergame | template: An {term} is a type of {category} that {definition}.
- [P4] benefit evidence: cites health gains and an energy number | template: The energy expended (about {n} {unit}) while {activity} is comparable to {reference} CITE.
- [P5] engagement problem: churn statistics, then "We assert that" two-part claim | template: We assert that: 1) {claim}; and 2) {claim}.
- [P6] preference and search difficulty: example from cited study, then lettered a)-e) list of challenges | template: Specifically: a) {x}; b) {y}; c) {z} ...
- [P7] vision lead-in: one-line colon opener | template: We envision {system} that:
- [P8] capability list: five numbered verbs (Monitors, Infers, Learns, Actively discovers, Recommends) in one paragraph | template: 1) {Verb}s {object}; 2) {Verb}s ...; and 5) {Verb}s ... in order to {goal}.
### 2 OVERVIEW OF CYPRESS - purpose: scope and scenario
- [P9] agenda and platform justification: why smartphones | template: Our research agenda focuses on {doing X} {scope}. {Platform} are {property}, providing {benefit}.
- [P10] persona scenario: fictional user Lindsey, present tense story of use | template: {Name} is concerned about {problem}. ... {Name} tries {game} and loves it!
- [P11] scenario resolution: new recommended game, long-term benefit | template: Longer term, she {continues}, {outcome}.
### 3 RELATED WORK - purpose: argue feasibility from four areas
- [P12] claim lead-in: one-line colon | template: Prior work suggests that {system} is indeed feasible:
- [P13] 1) sensing: define the technique, give one cited accuracy example, state own proposal | template: {Technique} CITE, where {definition}, is particularly relevant to our work. For instance, {Author} et al {did X}. We propose {Y}.
- [P14] 2) recommenders: scale statistics, then contrast with one cited system | template: {Author} et al propose {system}, but does not {our feature}.
- [P15] 3) implicit measures: lists prior areas as "foundation" and "starting point" | template: {Area} CITE ... provides a foundation for {our task}.
- [P16] 4) explicit measures: names questionnaires, states need, commits | template: However, {item} is needed. We plan to synthesize one.
### 4 ENVISIONED RESEARCH APPROACH - purpose: plan of six steps
- [P17] roadmap: points to Figure 3 steps A-F | template: In order to {goal}, phases of research (Steps A-F in Figure 3) need to be carried out:
- [P18] Step A: pilot data and game selection | template: {Two} {items} from different {categories} will be selected for our {pilot}.
- [P19] Step B: sensor app; names challenge, tools, workaround | template: Since {tool} does not currently {X}, a custom app will be programmed to {Y}.
- [P20] Step C: questionnaires; ground truth, E-Score | template: To gather ground truth data on {X}, {subjects} will be surveyed about {Y}.
- [P21] Steps D-E: the user study, analysis, classifier choice, app | template: We will conduct a user study in which {N} {people} will {task}.
- [P22] Step F: recommender module inputs and outputs | template: {Scores} inferred by our classifiers will be used to {recommend}.
- [P23] monitoring of waning interest; cites attrition predictors | template: When {system} detects {condition}, {action} will be {done}.
- [P24] generality claim | template: {System} does not require any modifications to work on {X}.
### 5 RECOMMENDATION ENGINE - purpose: tooling and open challenges
- [P25] toolkit choice, three named recommender challenges (a-c), content-based filtering, further challenges | template: {Technique} will be required since challenges include: a) {term}, where {gloss}; b) ...
### 6 CONCLUSION - purpose: restate and defer
- [P26] near-verbatim restatement of the abstract with plan verbs turned present | template: {Restated objective}. {Method} will be inferred from {X}. Ground truth will be obtained from {Y}.
- [P27] future work: long-term RCT | template: {Evidence on decay}. Thus, {study} is planned as future work.
(No Discussion or Limitations section exists.)
## 3. Signature phrasing (verbatim)
### section openers
- "Physical inactivity increases the risk of many ailments including diabetes, cardiovascular disease, metabolic syndrome and some cancers" [P2]
- "Our research agenda focuses on researching and developing the Cypress recommender system initially on smartphones." [P9]
- "Prior work suggests that Cypress is indeed feasible:" [P12]
- "In order to research and develop our Cypress exergame recommender system, phases of research (Steps A–F in Figure 3) need to be carried out:" [P17]
- "The Cypress recommendation engine will use LensKit, a Java-based recommender toolkit." [P25]
- "Many young adults do not exercise enough, choosing instead to spend time on electronic media (smartphone, Internet)." [P1]
### paragraph openers
- "The prevalence of inactivity is partly because, other than organized sports, there are not many enjoyable physical activity alternatives for young people." [P3]
- "If exergames are to be effective, sustained user engagement is key but presents a challenging research problem." [P5]
- "People play exergames mainly because they are fun, not because they promote physical activity CITE." [P6]
- "Lindsey is concerned about weight gain caused by her sedentary lifestyle." [P10]
- "Cypress will also continuously monitor when a user becomes disinterested in the exergame s/he is playing" [P23]
### transitions
- "However, exergame preferences vary depending on personality type, prior game experiences and gender CITE." [P6]
- "In addition, smartphones can dually be used for: a) an exergaming platform, and b) enjoyment monitoring" [P9]
- "Thus, longitudinal evaluation using a randomized controlled trial to test whether or not Cypress increases physical activity levels long-term" [P27]
- "While promising, this approach poses additional challenges including: effective taxonomies for exergames" [P25]
- "For instance, Kuhn et al" [P13]
### introducing figures/tables
- "Figure 1 illustrates an envisioned Cypress scenario." [caption block]
- "On the left, a user plays an exergame on her smartphone." [caption block]
- "The Cypress flow is depicted in the middle." [caption block]
- "phases of research (Steps A–F in Figure 3) need to be carried out" [P17]
### reporting results and numbers
- "The energy expended (about 546 kcal/hour) while exergaming is comparable to the energy expended while bicycling and swimming" [P4]
- "95% of all new game players stop playing within 3 months, and 85% of new players stop after one day CITE." [P5]
- "now account for 2/3rd of all Netflix movies watched, 35% of Amazon.com sales and increase Google News click-throughs over 1/3rd" [P14]
- "sensed with over 85% accuracy how much party attendees were enjoying the music" [P13]
### statistical reporting
- "looking for correlations (and regression analysis) between our E-Score and smartphone features (implicit interest indicators)" [P21]
- "Different classifier types (e.g., SVM, naïve Bayes) will be compared." [P21]
### describing the game/system
- "An exergame is a type of pervasive game that incorporates gameplay elements into exercise to increase physical activity in an enjoyable way." [P3]
- "We envision a Cyber-Physical Recommender System (Cypress) that:" [P7]
- "The recommender module will output a list of recommended games, and the strength of the predicted rating and links to the game." [P22]
- "Her friend Carol mentions Just Dance, an exergame that plays music, shows dance moves on the screen" [P10]
### describing procedure/participants/hardware
- "We will conduct a user study in which 30 exergamers (15 male, 15 female) will play 10 different exergames" [P21]
- "Users will also talk aloud describing moments of enjoyment as they play, generating a transcript to assist in data analysis." [P21]
- "The smartphone must be instrumented to gather sensor data (gyroscope, accelerometer, user steps, and game session events)" [P19]
- "The exergames selected should be accessible to beginners and require reasonable amounts of exercise." [P18]
### citing prior work
- "Agu et al found that while female gamers loved dancing games such as Dance Dance Revolution, male gamers hated them" [P6]
- "Wuttidittachotti et al propose a mobile system that recommends exercises based on the user's health characteristics" [P14]
- "Game analytics CITE, in which gameplay data is analyzed quantitatively in order to understand player behavior provides a foundation" [P15]
- "The Immersive Experience Questionnaire (IEQ) CITE and Game Experience Questionnaire (GEQ) CITE are the most widely used game experience questionnaires." [P16]
### hedging/limiting
- "While these statistics encompass all games, the numbers for exergames (a sub-genre) is likely to be similar, or worse." [P5]
- "Android will likely be the target mobile OS as it is widely available." [P18]
- "Cypress does not require any modifications to work on any exergames and should work with exergames on any app store." [P24]
- "Pervasive games ... could present viable exercise alternatives to engage young people" [P3] (elided; "could present viable exercise alternatives" is verbatim)
### limitations
- "However, a questionnaire that combines exercise and game enjoyment is needed. We plan to synthesize one." [P16]
- "Adaptation of recommender system technology employed in Cypress (via LensKit) will be required" [P25]
- "but does not implicitly detect enjoyment nor focus on exergames CITE" [P14]
### future work
- "is planned as future work." [P27]
- "Many interventions result in an initial increase in physical activity but users typically return to baseline levels within a few months." [P27]
### conclusion closers
- "E-Scores and exergamer profiles are used to find exergames that fit each user’s unique taste." [P26]
- "Our objective is to research and develop Cypress, a cyber-physical recommender system that actively monitors user enjoyment of exergames played" [P26]
### abstract sentences
- "Exergames, which gamify physical activity, can be effective at increasing physical activity in an enjoyable way." [P1]
- "However, exergame discovery is still manual, ad hoc and challenging." [P1]
- "thus keeping users engaged and exercising." [P1]
## 4. Figures and tables
- Figure 1 | Section 2 (appears with the Overview; text not shown in extraction) | system overview diagram with usage scenario: phone client on left, server on right, flow in middle, enjoyment-over-time graph at bottom | caption "Cypress overview and usage scenario" (title-case noun phrase, no final period; a long explanatory caption paragraph follows) | text reference: "Figure 1 illustrates an envisioned Cypress scenario." | the long description is the first reference.
- Figure 2 | not extracted (probably in Section 2 or 3); caption missing | unknown | unknown | not referenced in extracted text | unknown. (Numbering jumps from Fig 1 to Fig 3.)
- Figure 3 | Section 4 | process/phase diagram of research Steps A-F | caption "Our Proposed Phases of Research" (Title Case noun phrase, no final period) | text reference: "phases of research (Steps A–F in Figure 3) need to be carried out" | referenced in the first sentence of Section 4.
- No tables, no data plots.
## 5. Numbers, units and statistics conventions
- Units: "kcal/hour" (slash, no space issue: "about 546 kcal/hour"); "60 minutes"; "3 months"; "1 year" (digits with spaced unit words).
- Percentages with the % sign and no space: "95%", "85%", "35%"; fractions as "2/3rd" and "1/3rd".
- Small counts written as digits: "30 exergamers (15 male, 15 female)", "10 different exergames", "3 weeks", "6 pounds".
- Ordinal enumerations by "1)", "a)" in running prose; no semicolon-free lists except in [P6].
- Means, CIs, SDs: none reported. No tests, no effect sizes, no p-values, no significance wording.
- Tool names are given without versions (Weka, Funf, LensKit).
- Accuracy phrase for cited work: "over 85% accuracy".
- Count of numeric tokens: about 20 in about 1,700 words, almost all in introduction and related work as cited context.
## 6. Notable absences (things this paper never does)
- No results, data, participants, or evaluation of the system.
- No numbered research questions or contribution list.
- No section-by-section roadmap sentence after the introduction.
- No Discussion or Limitations section.
- No "we" claims about completed work; "we" appears only for envisioning, asserting, proposing and planning.
- No statistical test, effect size, confidence interval or p value.
- No formal definition sentence before figures; figure caption paragraph does the explaining.
- No future-work sentence beginning "Future work could"; it uses a passive "is planned as future work".
- No acknowledgement of study threats (validity, sample, generalization) beyond tool gaps.
## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Use a one-paragraph abstract with four sentences ending "Our objective is to research and develop {system}, a {type} that 1) ... 2) ... 3) ...".
2. Open the introduction with a health or societal risk sentence containing a list of harms and a citation, then a statistics-heavy second sentence.
3. Define the key term in a sentence of the form "An {term} is a type of {category} that {definition}."
4. State the central assumption with "We assert that: 1) ...; and 2) ..." in a single paragraph.
5. Use inline lettered a)-e) lists and numbered 1)-5) lists inside paragraphs instead of bulleted lists.
6. Introduce the system with a colon-ended one-liner ("We envision ... that:") followed by a numbered list of capabilities that each start with a verb.
7. Put related work under numbered topic labels ("1) Smartphone sensing of enjoyment:") and give each a definition, one "For instance, {Author} et al" example, and one "We propose" statement.
8. Write the planned method in future tense, passive for procedure ("will be selected", "will be compared") and "we will" for commitments.
9. Justify every design choice with "since" or "as" in the same sentence ("Since Funf does not currently ...").
10. Include a short persona scenario in present tense with first names and exclamation marks ("loves it!").
11. Cite as "{Name} et al {verb in present or past}" with a CITE slot, not parenthetical numbers or years.
12. End the conclusion by restating the abstract nearly verbatim, then one sentence deferring a long-term randomized controlled trial as "planned as future work".
