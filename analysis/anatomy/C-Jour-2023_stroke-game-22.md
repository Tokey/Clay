# Anatomy: Compliance with In-Home Self-Managed Rehabilitation Post-Stroke Is Largely Independent of Scheduling Approach (C-Jour-2023_stroke-game-22)
Note: clinical journal paper (Archives of Physical Medicine and Rehabilitation, 2022/2023 issue) led by a WPI biomedical-engineering author; Claypool is a lab co-author. Numbered superscript citations, AMA-like style. Section headings for Introduction, Methods, Results, Discussion were lost in extraction; they are inferred below and marked "inferred". No figure crop PNGs were listed, so none were opened.
## 1. Study type and thinking process
- Study type: measurement study + model (secondary observational analysis of logged play data from a randomized controlled trial; unsupervised clustering plus a small prediction model). Not a user study in the HCI sense: no manipulated IV of the authors' own.
- Research questions / goals (verbatim where stated):
  - Stated goal [P9]: "this paper examines how participants self-schedule their engagement with a domestic rehabilitation gaming platform"
  - Second goal [P9]: "how these scheduling behaviors in turn influence overall compliance relative to the prescribed hours of gameplay"
  - Hypothesis [P9]: "We hypothesized that those who employed a more consistent and scheduled routine" would "better comply" (hypothesis is never explicitly confirmed or rejected later).
  - Early-prediction question (inferred from P44): can a poor-compliance profile be detected from the first 7 days.
- Motivation chain:
  - Context [P3]: disability raises mortality, stroke survivors are very inactive, exercise counteracts harm.
  - Context [P4, P6]: access barriers and COVID-19 make in-home programs "increasingly essential"; video games are accessible, engaging and as effective as in-clinic rehab.
  - Problem [P7]: self-managed programs lack accountability, so they "are often poorly adhered to".
  - Gap [P8]: therapists help clients schedule, but "evidence for this is lacking"; other populations give "equivocal guidance"; little guidance on frequency, duration and consistency.
  - This paper [P9]: examine self-scheduling and its link to compliance in the VIGoROUS trial data (machine learning on a "large dataset").
  - Approach [P22-P37]: three predictors (sessions, mean length, entropy-based consistency) -> k-means (silhouette) -> ANCOVA with bootstrap -> post hoc tests.
  - Findings [P38-P44]: 4 profiles; 3 with near-full compliance, 1 (short, infrequent, inconsistent) poor; 78% accuracy from week 1 vs 59% baseline.
  - Implications [P45-P54]: support client autonomy; use objective tracking to flag at-risk clients early; n-of-1 future work.
- Design decisions with stated justification (decision | reason | quote):
  - Exclude 18 of 98 participants | kinematic data needed to remove artifacts | "As kinematic data were required to remove potential artifacts from the data stream,17 these 18 participants were excluded" [P10]
  - Use only 80 participants | play-time accuracy | "for whom we could guarantee the accuracy of the play time data logged by the gaming system" [P11]
  - Session = gap not over 5 minutes | operational definition | "interruptions in game play (breaks) did not exceed 5 minutes" [P22]
  - Entropy as consistency measure | quantify predictability of downtime | "quantified it in a single measure based on information entropy" [P25]
  - Residualize entropy on session count | histogram entropy biased for few sessions | "To negate this confounding effect, the residual values for entropy were computed" [P26]
  - Multiply entropy by -1 | readability | "for ease of interpretation" [P28]
  - k limited to 2-5 | clinical trackability | "6 or more scheduling profiles were assumed to be too many to reasonably track in a clinical context" [P32]
  - Choose 4 clusters over 5 | parsimony, interpretability | "The more parsimonious 4 cluster grouping was thus chosen for further analysis." [P40]
  - Standardize predictors | equal scale | "so all variables were on a scale with a mean of 0 and a standard deviation of 1" [P32]
  - Treatment group as covariate | therapist contact might affect compliance | "treatment group was included as a covariate in the model" [P34]
  - Bootstrap ANCOVA | normality violated | "irrespective of any data nonnormality" [P35]
  - k-means chosen | prior use in games | "Bicalho et al have previously shown that k-means clustering is useful" [P31]
- If a user study: not a user study of the authors' own design. Data from the VIGoROUS RCT: N=98 completed, 80 analysed (abstract "community-dwelling participants who were >6 months post-stroke", mild to moderate upper-extremity impairment). Recruitment, compensation and questionnaires are not described (deferred to "published protocol"). IV-like grouping: 4 randomized therapist-contact groups (single 2-hour session; plus 3 one-hour consultations; plus 6 teleconferences) [P15]; used only as covariate. Prescription: 15 hours over 3 weeks, self-scheduled. Hardware: Microsoft Kinect v2 sensor, commercial system (Games That Move You, PBC). Practice: "up to 30-minutes of in-clinic supervised instruction" [P13]. DVs: total active hours, proportional compliance, full compliance (binary). No QoE questionnaire, no counterbalancing, no within-subject manipulation. Exclusions: 18 with missing kinematic data.
- Analysis actually performed, in order of presentation: descriptives of compliance (22 of 80 fully complied; mean 10.06 h) [P38] -> silhouette scores and k selection, cluster profiles (Tables 1, 2) [P40] -> ANCOVA with bootstrap, Kolmogorov-Smirnov post hoc pairwise [P42] -> demographic one-way ANOVAs (null) [P42] -> Linear Discriminant Analysis classifier on first 7 days [P44]. Cohen's d reported once in Discussion [P46].
- How claims are scoped, generalized and hedged: observational design stated as limit ("inability to establish causal relations" [P53]); modal hedges ("may", "can", "tended to", "potentially"); findings scoped to stroke but method generalized ("can be broadly applied to identify behavioral patterns" [P52]); clinical advice phrased as "therapists may incrementally explore" [P47]; the title makes a strong claim ("Largely Independent") that the body hedges.
## 2. Section-by-section move map
### Abstract - structured eight-label summary
[P1] Structured abstract: Objective / Design / Setting / Participants / Interventions / Main Outcome Measures / Results / Conclusions, each a label then fragment or sentence | template: "Objective: To investigate how {participants} {verb} {behavior}, and how {X} in turn influence {outcome}."
[P2] Copyright line: journal boilerplate | template: none
### Introduction (inferred; no heading in extraction) - context, barrier, gap, aims
[P3] Epidemiological hook: mortality and inactivity facts with stacked citations | template: "{Condition} increases {outcome} by about {N%},{cite} largely due to {cause}.{cite}"
[P3] Consequence chain: inactivity -> harms -> remedy; closes on "thus crucial" | template: "{Participation in X} after {event} is thus crucial to improving {health outcome}.{cite}"
[P4] Barriers paragraph: list of long-standing barriers, then the pandemic | template: "Longstanding barriers such as {A}, {B}, {C}, and {D} have limited access to {X}.{cite}"
[P6] Solution claim: home programs essential; games accessible, engaging, effective | template: "{Games} designed for {purpose} are {adj}, {adj}, {verb} {object},{cite} and are as effective as {baseline}.{cite}"
[P7] Problem statement: lack of accountability, poor adherence, payoff of fixing it | template: "{X} lack {Y} that comes from {Z}, however, and therefore they are often poorly adhered to.{cite}"
[P8] Gap by contrast of equivocal evidence: therapist strategy, then two contrasting prior studies, then "little information" | template: "For example, {prior finding}.{cite} Conversely, {opposed finding}.{cite} Yet, to our knowledge, the research literature provides little information to inform {X}."
[P9] Aim, approach and hypothesis in one paragraph (no contribution list, no roadmap) | template: "Accordingly, this paper examines how {X}, and how {Y} in turn influence {Z}. We employed {method} on {data} to generate {output}. We hypothesized that {H}."
### Methods (inferred heading) - data, intervention, measures, statistics
[P10] Participants and exclusions: count, dates, exclusion with reason | template: "{Spelled-out N} participants completed {activity} during the {trial} from {date} through {date}. Of these, {n} had {problem}."
[P11] Eligibility, consent, randomization | template: "Participants were {criteria}. Informed consent was obtained from all participants prior to study participation; the {boards} provided ethical oversight."
### Game-based rehabilitation intervention - what players did
[P13] System description: prescription, hardware, game design, content generation, pointer to figure | template: "All participants were prescribed {N} hours of {activity} over a {N}-week period using {system}. ... A sample of the gaming environment is shown in figure 1."
[P14] Scheduling freedom and feedback rhythm | template: "Participants could schedule {X} at their discretion."
[P15] Therapist-contact groups (three arms) | template: "Therapists provided {contact} at a frequency that depended on {group}; {arm A}, {arm B}, or {arm C}."
[P16-P17] Abbreviations list (journal artifact) | template: none
### Measurement of compliance
[P19] Definition of objective measure and artifact removal | template: "Compliance with the prescription was objectively measured as {metric} logged by {system}."
[P20] Two definitions (full, proportional) with worked examples and when each is used; ends with figure pointer | template: "{Term} refers to {definition} (eg, {example}). ... A visual representation of {X} is shown in figure 2."
### Participants' play pattern characteristics
[P22] Goal, three predictor variables, enumerated (1)(2)(3) definitions inside one paragraph | template: "We selected {N} distinct ... predictor variables that together characterize {X}: {a}, {b}, and {c}. The distribution ... is shown in figure 3: (1) ..."
[P25] Entropy rationale and computation, in present tense, with intuition example | template: "We thus defined {construct} as relating to {property} and quantified it in {measure}."
[P26-P28] Bias diagnosis and correction | template: "Values of {measure} ... are expected to display {bias} for {condition}. Indeed, {observed}. To negate this confounding effect, {fix}."
[P29] Interpretation of resulting variable (repeats P25 sentence about entropy) | template: "Thus, the {variable} used here is {description}."
### Statistical approach to creating scheduling profiles
[P31] Define cluster analysis, state choice of k-means, cite precedent | template: "{Method} is a collection of methods for {purpose}. We used {method} to group {units} on the basis of {variables}."
[P32] Choosing k via silhouette, range, standardization | template: "The value of k was selected objectively using {method}.{cite}"
### Statistical analysis of the effect of scheduling profiles on compliance
[P34] ANCOVA, post hoc test, covariate justification, demographics | template: "Differences in {DV} between {groups} were analyzed using {test}, followed by {post hoc}. Given that {reason}, {covariate} was included."
### Bootstrap approach to analysis of covariance
[P35] Normality check and consequence | template: "Prior to conducting the {test}, conformity with {assumptions} were assessed using {method}."
[P36] Bootstrap procedure with decision rule | template: "To mitigate concerns over {issue}, {method} was implemented to empirically derive {quantity}."
### Post hoc multiple comparison of means
[P37] One-sentence post hoc plan | template: "Following the determination of {X}, post hoc multiple comparison tests were conducted via {test}, a=0.05, to identify which {groups} significantly differed."
### Results (inferred; heading lost)
[P38] Headline descriptive: compliance counts | template: "Of the {N} program participants, {n} ({%}) fully complied by ..., while {n} ({%}) did not reach this benchmark. The mean compliance was {X} hours ({%} of the prescribed {Y} hours)."
### K-means clustering formed distinct scheduling profiles
[P40] Silhouette result, 4 vs 5 clusters decision, table pointers | template: "The mean Silhouette scores indicated that {k} clusters best categorized the data (mean Silhouette scores ={x}). ... Table 1 summarizes {X}. Table 2 demographically describes {Y}."
### Pairwise comparisons of compliance between the profiles
[P42] ANCOVA result, post hoc result, null demographics | template: "ANCOVA revealed a significant effect of {factor} (P<.001). Post hoc multiple-comparison tests revealed that {A} differed significantly from {B}, whereas {C} did not differ."
### Follow-up analysis to determine early indicators of poor compliance
[P44] Motivation, classifier build, accuracy vs baseline in one paragraph | template: "Given {finding}, we conducted a follow-up analysis to determine if {X} could be detected early on. ... It was demonstrated that the classifier model was able to predict with {N}% accuracy, which is substantially higher than the baseline ... of {M}%."
### Discussion (inferred; heading lost)
[P45] Recap and interpretation: majority non-compliant, four profiles, small differences among three, clinical advice | template: "A majority of {X} ({%}) did not ... Using {method}, we were able to identify {N} ... The therapist may therefore {advice}."
[P46] Interpretation of the poor profile with Cohen's d, proportion of sample, mechanism speculation | template: "While a variety of {X} were associated with {Y}, {group} tended to exhibit {pattern}. This profile was present in {%} of participants, suggesting that {implication}."
[P47] Practice and future-work paragraph with a clinical-cost rationale | template: "Given that {constraint}, future work should employ {method} to establish how {X}. Meanwhile, therapists may {action}."
[P48-P50] Table 1/2 body fragments and NOTE lines (extraction artifacts) | template: "NOTE. A qualitative description of each pattern is provided on the last row of the table to ease interpretation."
[P51] Literature-grounded recommendation continuing P47; closing with counseling research | template: "When {X} are insufficient to promote {Y}, the literature suggests that {Z} is a promising approach."
### Conclusions / closing paragraphs (inferred)
[P52] Contribution, first step, generalizability, field significance | template: "We presented here a novel methodology to quantify how {X} relate to {Y}. This paper may therefore represent a first step toward {Z}."
[P53] Limitations paragraph (three limits) | template: "Limitations of this study include {A}. Possible limitations also stem from {B}. Finally, we note that {C}."
[P54] Final restatement of abstract conclusions | template: "Our findings support {X}, as {Y}. The objective measurements of {Z} can assist therapists to identify {W}."
### Back matter
[P55] Keywords (7, semicolon-joined, alphabetic) | template: "{kw}; {kw}; ..."
[P56] Correspondence block | template: none
## 3. Signature phrasing (verbatim quotes, each <= 25 words, with [P#])
section openers
- "Disability increases 10-year mortality by about 50%" [P3]
- "Longstanding barriers such as transportation, rural dwelling, insurance caps, and cost have limited access to these programs for people with disabilities." [P4]
- "Ninety-eight participants completed in-home self-managed upper extremity rehabilitation through a video game" [P10]
- "All participants were prescribed 15 hours of independent in-home game play over a 3-week period" [P13]
- "Cluster analysis is a collection of methods for grouping data points on the basis of their similarity" [P31]
- "A majority of program participants (72%) did not fully comply with the prescribed rehabilitation regimen." [P45]
- "We presented here a novel methodology to quantify how individual variations in scheduling behavior ultimately relate to successful compliance" [P52]
- "Limitations of this study include an inability to establish causal relations between scheduling profiles and compliance given the observational study design." [P53]
paragraph openers
- "One potential strategy that therapists employ in attempts to improve compliance is supporting clients in scheduling their home practice." [P8]
- "Accordingly, this paper examines how participants self-schedule their engagement with a domestic rehabilitation gaming platform" [P9]
- "Participants could schedule their 15 hours of independent game play at their discretion." [P14]
- "Compliance with the prescription was objectively measured as the total number of hours of active game play logged by the gaming system." [P19]
- "Given the large difference in compliance between Profile 4 and the other 3 scheduling profiles, we conducted a follow-up analysis" [P44]
- "Technologies that objectively track client behavior, such as rehabilitation gaming systems, can assist therapist in accurately identifying clients" [P47]
transitions
- "Accordingly," [P9]; "Moreover, Bicalho et al have previously shown" [P31]; "Indeed, the total number of sessions was found to have a strong negative exponential" [P26]
- "Critically, the addition of this bootstrap analysis allows us to assess the significance of the ANCOVA results" [P35]
- "Meanwhile, therapists may incrementally explore prescribing greater exercise frequency" [P47]
- "Of note, prescribing a greater frequency of exercise may" [P47]
- "Conversely, longer bouts of engagement with a web-based depression treatment program were associated with greater long-term completion." [P8]
- "Yet, to our knowledge, the research literature provides little information" [P8]
- "The more parsimonious 4 cluster grouping was thus chosen for further analysis." [P40]
- "We then used those features to perform a Linear Discriminant Analysis" [P44]
introducing figures/tables
- "A sample of the gaming environment is shown in figure 1." [P13]
- "A visual representation of participant play patterns is shown in figure 2." [P20]
- "The distribution of participants in the space defined by these 3 variables is shown in figure 3" [P22]
- "Table 1 summarizes each of the 4 clusters’ play time characteristics." [P40]
- "Table 2 demographically describes the subjects in each of the 4 clusters." [P40]
- "(see figure 3)" [P40]
reporting results and numbers
- "Of the 80 program participants, 22 (28%) fully complied by playing a minimum of 15 hours over a 3-week period" [P38]
- "The mean compliance was 10.06 hours (67% of the prescribed 15 hours)." [P38]
- "The mean Silhouette scores indicated that 4 or 5 clusters best categorized the data (mean Silhouette scores =0.52)." [P40]
- "It was demonstrated that the classifier model was able to predict with 78% accuracy, which is substantially higher than the baseline" [P44]
- "The fourth profile was significantly different in terms of compliance, with a much lower number of average hours played (25%)." [P45]
statistical reporting
- "ANCOVA revealed a significant effect of scheduling profile (P<.001)." [P42]
- "Post hoc multiple-comparison tests revealed that Profile 4 differed significantly from Profiles 1, 2, and 3" [P42]
- "whereas the other 3 profiles did not differ significantly from one another." [P42]
- "(Cohen’s d=0.81)" [P46]
- "A Kolmogorov-Smirnov test on the subsample means led to the conclusion that the normality assumptions of ANCOVA were in violation" [P35]
- "A P value would have to fall within the lowest 5%, or the first 250 P values of the empirically derived null distribution" [P36]
- "Sex, race, chronicity, and age were also found to not have significantly affected player profiles." [P42]
describing the game/system
- "The game employed in this study was designed in collaboration with stroke survivors." [P13]
- "to navigate a kayak down a river, collect objects, avoid obstacles, and solve puzzles" [P13]
- "The game generated unlimited gaming content “on the fly,”" [P13]
- "While all participants received the same game and exercises, therapists could personalize the balance of different exercises to an individual’s needs." [P13]
describing procedure/participants/hardware
- "Informed consent was obtained from all participants prior to study participation" [P11]
- "Participants were randomly assigned to 1 of 4 groups with varying degrees of therapist intervention" [P11]
- "using a commercially available custom gaming system (Games That Move You, PBC)" [P13]
- "The gaming system used motion-capture from a Microsoft Kinect v2 camera-based sensor" [P13]
- "A play session was defined as a time period of continuous engagement in game play" [P22]
citing prior work
- "For example, prescribing more frequent, shorter bouts of exercise to healthy women resulted in about 25 minutes more exercise per week" [P8]
- "The multiparadigm computational approach of Yang et al was applied to the remaining 80 participants" [P10]
- "Video games designed for in-home rehabilitation are accessible, engaging, objectively track progress" [P6]
hedging/limiting
- "suggests that clients may achieve compliance through a variety of different strategies" [P45]
- "noncompliant individuals tended to exhibit inconsistently scheduled, shorter sessions" [P46]
- "Long-duration continuous exercise may not be feasible for all individuals with neurologic disability" [P51]
- "potentially improving outcomes" [P44]
limitations
- "Possible limitations also stem from the choice of k-means clustering to infer scheduling profiles" [P53]
- "Finally, we note that additional measures of play pattern characteristics may be possible to define" [P53]
future work
- "future work should employ n-of-1 methods to establish how modifying scheduling strategies can positively affect home exercise compliance" [P47]
conclusion closers
- "This paper may therefore represent a first step toward developing targeted interventions" [P52]
- "renders this type of investigation essential for moving the field toward more efficient and personalized models of care." [P52]
- "Our findings support client autonomy in selecting the home practice schedule that works best for them" [P54]
abstract sentences
- "Four distinct scheduling profiles were revealed, 3 of which were associated with complete or near-complete compliance" [P1]
- "Poor compliance could be predicted within the first 7 days of the program with 78% accuracy" [P1]
- "Cluster analysis identified scheduling patterns from the following scheduling characteristics" [P1]
## 4. Figures and tables
Fig 1 | Game-based rehabilitation intervention | screenshots of the game | game frames, no data encoding | "Screen shots of the game play." plus one sentence on movements; sentence-like, ends with a citation number | "A sample of the gaming environment is shown in figure 1." | appears after first reference (same page area as P13; caption is detached in extraction)
Fig 2 | Measurement of compliance | per-participant timeline (rows = participants sorted by profile, black bars = active play, white = downtime, red dashed lines separate profiles) | caption is 3 full sentences with final period, reads the figure for the reader ("broad patterns ... can be observed") | "A visual representation of participant play patterns is shown in figure 2." | first reference precedes figure
Fig 3 | Participants' play pattern characteristics | 3D scatter plus three 2D scatters (a-d) of sessions, consistency, mean session length; markers coded by profile (blue circle, red triangle, green square, black X) | titled fragment "Data distribution and cluster assignments." then (a)-(d) panel descriptions as fragments; final marker legend sentence lacks closing parenthesis | "is shown in figure 3: (1) Total number of sessions." and "(see figure 3)" in Results | first reference precedes figure; re-cited in Results
Table 1 | Results | per-profile means of the 3 predictors plus compliance and a qualitative description row | caption: "Descriptive characteristics of each scheduling profile and their relation to adherence" (noun phrase, 12 words, no final period) | "Table 1 summarizes each of the 4 clusters’ play time characteristics." | first reference in Results text; NOTE line under table
Table 2 | Results | demographics (mean age, chronicity, age and race percentages) by profile | caption: "Demographic characteristics of each scheduling profile" (noun phrase, no final period) | "Table 2 demographically describes the subjects in each of the 4 clusters." | NOTE line: "For each profile, the average age and chronicity (time since stroke occurrence) are presented..." [P50]
No figure visualizes the post hoc test, the silhouette scores or the classifier accuracy; those are prose only.
## 5. Numbers, units and statistics conventions
- Units: spelled out and spaced: "15 hours", "5 minutes", "12-16 minutes", "3-week period", "400 movements per hour", "normalized bits"; degrees as "10˚". No "ms" or abbreviations for time.
- Number words: numerals for counts in text ("3 predictor variables", "1 of 4 groups", "4 distinct scheduling profiles"), but sentence-initial numbers are spelled out ("Ninety-eight participants", "Eighty community-dwelling participants", "Four distinct scheduling profiles").
- Counts with percentages: "22 (28%)", "58 (72%)", "(N=80)" in the abstract.
- Means: "The mean compliance was 10.06 hours (67% of the prescribed 15 hours)." No SD or CI is reported anywhere in the prose.
- Silhouette: "(mean Silhouette scores =0.52)" with an oddly spaced equals sign.
- P values: "(P<.001)" with no leading zero; "a<0.05" and "a=0.05" (alpha rendered as a); "P value <<0.01"; capital italic-less P.
- Test reporting: "ANCOVA revealed a significant effect of scheduling profile (P<.001)." No F, df or test statistic. Post hoc in words only, no adjusted p-values.
- Effect sizes: one "(Cohen’s d=0.81)" in Discussion; no dz, no eta squared.
- Accuracy: "78% accuracy" vs "baseline ... accuracy of 59%".
- Significance wording: "differed significantly", "did not differ significantly from one another", "not significantly different in pairwise analyses"; "substantially higher than the baseline" (no test).
- Abbreviation style: "ie", "eg" without periods; "Fig 1" in captions, "figure 1" lowercase in running text, "Table 1" capitalized.
- Large numbers without separators: "5000 iterations", "250 P values".
- Ranges with hyphen: "12-16 minutes", "15-30 minutes", "values of k ranging from 2 through 5".
- Citation: superscript numerals after punctuation, stacked ranges "15,16,22"; author-name citation rare ("Bicalho et al", "Yang et al").
## 6. Notable absences (things this paper never does)
- No Related Work section; prior work lives only in the Introduction.
- No numbered research questions, no contribution list, no roadmap sentence.
- No explicit statement confirming or refuting the hypothesis posed in [P9].
- No standard deviations, confidence intervals, F or df, or adjusted p-values in prose.
- No limitations on data (self-selection, sample size, single device) beyond three modeling limits.
- No participant recruitment or compensation detail; deferred to a published protocol.
- No subjective measures (QoE, enjoyment); outcome is purely logged time.
- No "Future work" subsection; future work is two sentences inside Discussion.
- No first-person plural "our" contributions claim except "Our findings".
- No contractions, no questions, no direct address, no humor.
- No ms or frame-rate language; not an HCI latency paper.
- No figure for the main inferential result (ANCOVA).
## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with structured labels (Objective, Design, Setting, Participants, Interventions, Main Outcome Measures, Results, Conclusions), each followed by a fragment or sentence.
2. Open the Introduction with a quantified public-health fact plus stacked superscript citations ("Disability increases 10-year mortality by about 50%").
3. Move from barriers to solution to problem to gap with the pivots "however, and therefore", "Conversely,", and "Yet, to our knowledge,".
4. State the aim with "Accordingly, this paper examines how ... and how ... in turn influence ...", then "We hypothesized that ..." in the same paragraph.
5. Report participant flow in one block: spelled-out N, dates, "Of these, 18 had ...", exclusion reason, "excluded from analysis".
6. Define every measure formally before use with "was defined as" / "refers to" and a parenthetical worked "eg, ..." example.
7. Justify each analytic choice in one clause starting "Given that", "To negate", "To mitigate concerns over", or "as" plus a reason.
8. Write "ie" and "eg" without periods inside parentheses; write figures as "figure 1" in running text and "Fig 1" in captions.
9. Report significance as "(P<.001)" with no leading zero and no test statistic; name post hoc results in words ("differed significantly from Profiles 1, 2, and 3").
10. Open Results with raw counts and percentages in the form "22 (28%) ... while 58 (72%) ...", then "The mean ... was 10.06 hours (67% ...)".
11. In Discussion give clinical advice with modals ("The therapist may therefore support..."), use "tended to", "suggesting that", and a single "Cohen’s d" parenthesis.
12. Close with a limitations paragraph in the pattern "Limitations of this study include ... Possible limitations also stem from ... Finally, we note that ...", then a two-sentence conclusion starting "Our findings support ..."
