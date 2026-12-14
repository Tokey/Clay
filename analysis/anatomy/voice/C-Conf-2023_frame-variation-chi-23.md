# Voice: The Effects of Frame Rate Variation on Game Player Quality of Experience (C-Conf-2023_frame-variation-chi-23)
claypool_lab | 2023 | Proceedings of the ACM Conference on Human Factors in Computing Systems (CHI)
Note: the text extraction dropped some results paragraphs (P38, P41, P47, P48, P54 start mid-sentence); figure-reading prose survives only in the captions block, cited below as [cap Fig N]. All counts are rough.
## A. Section by section
### Abstract
- Moves in order: importance claim (high frame rates matter for QoE); gap turn ("However", variation hurts even when the average is high); prior-work contrast ("While ... well-studied, ... is not"); study statement (33-person study, three games); findings (average alone is a poor predictor; variation matters); hedged middle result (standard deviation); best predictor (95% frame rate floor).
- Sentence shapes: seven sentences, all present tense, active, subject is "this paper", "analysis", or a metric. Openers: "For gamers, high frame rates", "However, high frame rates alone", "While the impact of steady", "This paper presents a", "Analysis of the results shows", "However, 95% frame rate floor". Long (20-30 words); one number in the whole abstract (33) plus the 95% term; dashes set off the definition.
- Templates: "For {users}, {X} is important for {Y}. However, {X} alone is not enough as {Z}." / "While the impact of {steady X} is fairly well-studied, the effects of {variation} is not." / "This paper presents a {N}-person user study that evaluates the impact of {X} on {Y}." / "{Metric} appears to be an effective predictor of {outcome} both overall and for {subgroups}."
- Quotes: "Analysis of the results shows average frame rate alone is a poor predictor of QoE" [P1]; "This paper presents a 33-person user study that evaluates the impact of frame rate variation" [P1]; "is fairly well-studied, the effects of frame rate variation is not" [P1].
### Introduction
- Moves in order: P2 popularity claim with citation, then hardware drive, then key factor and "However" turn; P3 one-sentence paragraph on why variation is unavoidable ("And, unfortunately"); P4 define frame rate, example, Figure 1, define frame time; P5 prior work on video then games, ending "While informative" gap; P6 variation is common in PC games, "to the best of our knowledge" gap; P7 three numbered beneficiaries plus cloud gaming remark; P8 one-sentence semicolon roadmap.
- Sentence shapes: present tense, mostly passive-free; actors are "computer games", "studies", "frame rate", "this paper". Openers: "Computer games are one of", "A key factor to the", "There have been numerous studies", "While informative, these studies have", "Despite the pervasiveness of frame", "A quantitative understanding of the". Sentences 20-40 words; citations as bracket numerals ("[4, 6, 14, 15, 23]"); numbers are few. Inline numbered list "(1) players ...; (2) game developers ...; and (3)". No numbered RQs and no contribution list; roadmap present.
- Templates: "{Domain} is one of the world's most popular {Y}, with {metric} increasing at {rate} [N]." / "There have been numerous studies that have examined the effects of {X} on {Y} [refs]." / "While informative, these studies have only examined {X}, with no consideration for {Z}." / "Despite the pervasiveness of {X}, to the best of our knowledge, there is no quantitative understanding of {Y}." / "A quantitative understanding of {X} can be helpful for: (1) {group}...; (2) ...; and (3) ..."
- Quotes: "A key factor to the player experience is the frame rate" [P2]; "And, unfortunately, frame variation is a challenge that may be faced by most game systems" [P3]; "to the best of our knowledge, there is no quantitative understanding" [P6]; "Variation in frame rate is common with computer games, particularly for games on a PC." [P6]
### Related work
- Moves in order: P9 section map (two areas, then "similar to what we do" method note); P10 video streaming, one paragraph, one cited author per sentence or two; P11 contrast paragraph ("While helpful ... these papers study ..."); P12 games, author-by-author; P13 VR exception ("Although not for a game"); P14 one-sentence gap.
- Sentence shapes: present tense throughout ("investigate", "find", "conclude", "show"); each sentence starts with the cited name plus bracket number; own earlier work is cited in third person ("Claypool and Claypool [7] show", "Claypool et al. [9] find"). Openers: "Previous studies have examined", "Ou et al. [17] investigate", "They conclude that", "Similar to our work, they propose", "Although not for a game,", "While helpful for ascertaining". Findings carry numbers (10 f/s, 30 milliseconds, 40%). Organization is by topic, then paper by paper, then a contrast paragraph.
- Templates: "{Author} et al. [N] {investigate/study} {X} and find that {result}." / "They conclude that {claim}, and {second claim}." / "Similar to our work, they propose models to predict {Y}." / "While helpful for {understanding X}, these papers {study Z} where users are {passive}, unlike in {our domain}." / "While helpful for {Y}, these papers do not specifically deal with {gap}."
- Quotes: "Madhusudana et al. [14] study the relationship between frame rate, video content and viewer experience." [P10]; "Similar to our work, they propose models to predict the perceptual quality of video" [P10]; "Although not for a game, Watson et al. [20] study frame time and frame time variation" [P13]; "these papers do not specifically deal with variation in frame rate" [P14]
### Methodology
- Moves in order: P15 one-sentence design statement; 3.1 game selection with a "Since the effects ... may depend" rationale, then camera and input contrasts, then per-game task (P16-P17); 3.2 hardware list, latency measurement, target rates, how variation is induced (Fibonacci counters), Presentmon and the Figure 3-5 reading (P18-P23); 3.3 lab setting (P24, one sentence), pilot, conditions, chaos runs, recruitment, randomization, survey, within-subjects summary, numbered step list, IRB, N and compensation (P25-P36).
- Sentence shapes: tense mixes freely within a paragraph: past for what happened ("The user study was conducted", "Each game round lasted"), present for design ("The frame rate variation has four (4) conditions", "We use Presentmon", "We inspect the video"). Openers: "We assess the effects of", "Since the effects of frame", "To measure local input latency,", "In order to induce different", "Players started with a", "For each participant, the order". Passive for setup ("was approved by our university's"); "we" for choices ("we chose three games", "we added extra load"). Spelled-out counts with digits: "four (4)", "three (3)", "Thirty-three (33) users".
- Templates: "We assess the effects of {X} on {Y} via a user study {where participants ...}." / "Since {Y} may depend upon {A} and {B}, we chose {n} {items} that vary along these dimensions." / "In order to induce {X}, we added {manipulation}." / "Each {item} is tested with {n} {levels}, chosen since {reason}." / "In summary, we had a {within-subjects} design."
- Quotes: "We assess the effects of frame rate variation on player QoE via a user study" [P15]; "The chosen hardware represents a state-of-the-art PC that someone interested in playing games may have." [P19]; "The user study was conducted in a dedicated, on-campus computer lab." [P24]; "In summary, we had a within-subjects design." [P31]
### Results or analysis
- Moves in order: P37 roadmap sentence listing 4.1-4.6 with section numbers; each subsection opens with a one-sentence paragraph ("This section analyzes ..." P40, P42, P53); demographics in one paragraph, means with SD in parentheses (P38-P39); ANOVA and pairwise t tests with Bonferroni, then "We use these differences as motivation" (P41); figure paragraph per measure (average, SD, floor, acceptability); definition sentence then figure; closing sentence "This analysis illustrates why ..." (P44).
- Sentence shapes: present tense ("depicts", "fits", "shows"); actor is the figure, the regression, or "we" for choices ("we analyze the relationship"). Openers: "Since a common measure of", "Another previously used measure", "The linear regressions fit the", "Besides 95%, other frame", "In general, all three are", "These thresholds can be used". Sentences 15-35 words; one to three numbers each. Each reading ends with "This suggests ..." and a hedge ("can be an effective predictor").
- Templates: "Since a common measure of {X} is {Y}, we analyze the relationship between {Y} and {outcome}." / "The {model} fits the mean values well with an R2 of {a} at {c1} and {b} at {c2}." / "This suggests {predictor} can be an effective predictor for {outcome}." / "In effect, the {average} is hiding the underlying {variation} that impacts {outcome}." / "This section {analyzes} the {data} from {question}."
- Quotes: "Since a common measure of variation is the standard deviation, we analyze the relationship" [P45]; "This suggests frame rate floor can be an effective predictor for average QoE." [P50]; "From the graph, QoE scores rated 4 or 5 were always acceptable" [P54]; "In effect, the average is hiding the underlying frame time variation that impacts QoE." [P44]
### Discussion
- Moves in order: P56 restate why average alone misleads; P57 SD measure (advantages, R2, per-game failure, speculative explanation via unfamiliarity); P58 floor measure (advantage, disadvantage, percentage fix, R2s, 90/95/99 comparison); P59 acceptability thresholds, usage target, range caveat; P60 "Also of note" 60 f/s on a 120 Hz system; P61 guidance for three audiences with recipe; P62 broader HCI implication.
- Sentence shapes: present tense, evaluative; actors "frame rate floor", "the model", "players". Openers: "Average frame rate has been", "A direct measure of frame", "Unfortunately, when this model", "Not surprisingly, the acceptability", "Also of note, a 60", "Specifically, based on our results". Hedges dense: "may", "perhaps", "probably", "likely". Evaluative words: "very well", "fairly accurate", "decent predictors". Dashes for glosses; "i.e." and "e.g." in parentheses. Numbers inline with R2 in parentheses.
- Templates: "{Metric} has the advantage of being easily understood, with units that do not need to be adjusted for {Z}." / "{Model} predicts {outcome} very well (R2 {a}). Unfortunately, when applied to {subgroups} it may not be so accurate." / "This inaccuracy may be because {speculative reason}." / "{Extrapolating} outside of this range should be done cautiously." / "{Audience} could use the model to {action}."
- Quotes: "Unfortunately, when this model is applied to individual games it may not be so accurate" [P57]; "Not surprisingly, the acceptability of a the experience correlates with the QoE ratings" [P59]; "Extrapolating the results outside of this range should be done cautiously." [P59]; "It is this variation that is missing from any prediction of quality" [P60]
### Limitations
- Moves in order: separate numbered section 6, one limitation per paragraph (P63-P67): CPU-only load (P63); one hardware setup (P64); sample skews male and student (P65); only three games, unfamiliar Strange Brigade, baseline monitors (P66); no customized settings (P67).
- Sentence shapes: present tense, plural "our methodology", "our participant sample"; each paragraph states the limit, then "However," or "While this may" softens it with a reason it probably matters little. Openers: "Our methodology intentionally loads", "Similarly, we test only", "As noted in Section 4.1,", "We intentionally chose 3 games", "Serious PC game players often". Hedges: "likely", "may", "It is possible that".
- Templates: "{Our methodology} intentionally {does X} in order to {Y}. However, {other systems} may have different {Z}." / "Similarly, we test only {one X} whereas {real users} have {a variety}." / "While this may reflect {reason}, the results may not be indicative of {other groups}." / "It is possible that {outcome} depend upon {uncontrolled factor}."
- Quotes: "Our methodology intentionally loads the CPU with additional computations" [P63]; "the results reported may not be indicative of players from other demographics" [P65]; "It is possible that the QoEs observed in our study depend upon" [P66]
### Conclusion and future work
- Moves in order: P68 importance, gap, and who benefits; P69 "This paper presents results ..." with design recap and counts; P70 findings in three sentences plus the headline threshold; P71 future work: "Our future work is to ... Other future work could ..." with other systems, genres, other applications, player skill.
- Sentence shapes: present tense for findings, past for what was done ("We selected three games", "Thirty-three (33) participants played"). Openers: "People are increasingly turning to", "This paper presents results", "Analysis of the results shows", "Our future work is to", "Other future work could apply", "We may also look to". Parentheses list game genres and examples with years ("DOTA 2 (Valve, 2013)").
- Templates: "This paper presents results from a user study that assesses {X} with {different amounts of Y}." / "Analysis of the results shows {A} do not effectively predict {outcome} when {condition}." / "{Metric} is a good predictor of {outcome} and is also a good predictor for {individual items}." / "Our future work is to investigate {X}, for example, {Y}. Other future work could {Z}."
- Quotes: "Analysis of the results shows average frame rates by themselves do not effectively predict QoE" [P70]; "Our future work is to investigate frame rate variation caused by other system configurations" [P71]; "Other future work could apply the same methodology used in our paper to games" [P71]
## B. Results reporting
- Figure intro, step by step: (1) "Figure N depicts {Y versus X} for {condition}"; (2) axes ("The x-axis is ... and the y-axis is the QoE"); (3) marks and colors ("The circles are the QoE means ... bounded by 95% confidence intervals", "The orange line is a linear regression"); (4) "From the graph(s), {trend}"; (5) "However," caveat with numbers; (6) "This suggests ...". Later figures are introduced by "The axes are as in Figure 9" or "the same data, but". Example: "Figure 9 depicts frame time standard deviation versus QoE." [cap Fig 9]. Example: "The circles are the QoE means for each frame rate variation condition bounded by 95% confidence intervals." (20 words) [cap Fig 7]. Tables are cited by number ("listed in Table 1", "are in Table 4"). Definitions come before the figure ("a 95% frame rate floor means 95% of the frame rates are equal to or higher" [P49]).
- Statistic formats, one each: "(t = -2.08, p = 0.04)" [P41]; "p < 0.001" [P41]; "F(X, Y) = 23.12, p < 0.001" [cap Fig 6]; "Valorant M=3.9, SD=1.1" [cap Fig 6]; "(mean 3.6)" [P38]; "𝑅2 of 0.96 at 60 Hz and an 𝑅2 of 0.97 at 120 Hz" [P50]; "(𝑅2 0.99)" [P57]; "𝑅2 of -0.95, 0.23 and 0.63 for Strange Brigade, Valorant and Rocket League, respectively" [cap Fig 10]; "95% confidence interval bars" [P54]; "17.7 milliseconds with a standard deviation of 2.3 milliseconds" [P20]; equation "𝑄= 0.025 · 𝑠+ 1.95" [P61]; "(26 males, 6 females, 1 unspecified)" [P38]; "from 25 f/s to 55 f/s" [cap Fig 11]. No effect sizes; the Bonferroni correction is named but no dz.
- Tense, person and hedging: results are present tense ("fits", "suggests", "depicts"); the analysis voice is impersonal ("this analysis illustrates"); "we" appears for choices ("we analyze"). Before a number: the "From the graph," frame; after a number: "This suggests ..." with "can be", "appears". Surprises get a plain "However," ("many of the points are not near the linear regression lines").
- Number load: values live in prose and figures (R2 per fit, thresholds); Table 3 holds demographics, Tables 2 and 4 hold counters and models. A typical results sentence carries 1-3 numbers; the densest: "95% floor has a slightly higher 𝑅2 of 0.97 compared to an 𝑅2 of 0.94 for 90%" [P51] (six numbers in the full sentence).
## C. Characteristic words
- "However," (opens about 15 sentences): "However, high frame rates alone are not enough" [P1]
- "alone": "average frame rate alone is a poor predictor" [P1]
- "generally": "These studies have generally found" [P5]
- "Unfortunately,": "Unfortunately, when this model is applied" [P57]
- "While helpful / informative": "While informative, these studies have only examined" [P5]
- "Similarly,": "Similarly, we test only one specific hardware configuration" [P64]
- "particularly": "particularly for games on a PC" [P6]
- "predominantly": "predominantly only study first-person shooter games" [P14]
- "In general,": "In general, all three are effective predictors" [P51]
- "Specifically,": "Specifically, based on our results and model" [P59]
- "In particular,": "In particular, the model may not hold" [P59]
- "may / may not": "variation may be of particular interest" [P7]
- "likely": "the hardware itself likely does not impact" [P64]
- "appears (to)": "appears to be an effective predictor" [P1]
- "This suggests": "This suggests frame rate floor can be an effective predictor" [P50]
- "i.e. / e.g.": "(e.g., camera perspective and scope)" [P16]
- "From the graph(s),": "From the graph, player QoE degrades" [cap Fig 9]
- "depicts": "Figure 15 depicts a comparison" [P51]
- "Also of note,": "Also of note, a 60 f/s experience" [P60]
- "fairly / very well": "fits the mean values well" [P50]; "predict QoE very well, too" [P58]
## D. Against the reference profiles
- Mean sentence length | matches advisor | long, 20-35 word sentences with dashes and parentheses (rough impression)
- Short sentences (share) | matches advisor | few: "The higher the frame rate, the shorter the frame time." [P4]
- One-sentence paragraphs | matches advisor | about 15 of 70 paragraphs, e.g. [P3], [P24], [P40], [P42], [P52]
- Past-tense verb share | matches advisor | results and RW in present; past only in setup ("Each game round lasted")
- Related work tense | matches advisor | "Ou et al. [17] investigate ... and find"
- Own earlier work | matches advisor | "Claypool and Claypool [7] show"
- Hedges per 1k | matches advisor | "may", "likely", "perhaps", "probably" in most Discussion and Limitations paragraphs
- Subordinator-initial sentences | matches advisor | about 10 of 110, "Since", "While", "Despite", "Although"
- Transition-initial sentences | matches advisor | about 20 ("However,", "Similarly,", "Moreover,", "In addition,")
- "since" per 1k | matches advisor | about 9 uses in about 5,500 words ("chosen since 60 Hz is a typical")
- "while" per 1k | matches neither | about 8 uses in about 5,500 words, used for contrast ("While informative")
- Oxford comma share | matches advisor | mostly absent: "90%, 95% and 99%"; one present: "Computer Science, or Game Development"
- "ms" vs "milliseconds" | matches advisor | "milliseconds" in prose, "50 ms (20 f/s)" once
- Headline N | matches advisor | "Thirty-three (33) users were recruited"
- Person noun | matches advisor | "users" heavy, with "players" and "participants" alongside
- Descriptives | matches advisor | "Valorant M=3.9, SD=1.1"
- Effect sizes | matches advisor | none; R2 and p only
- Caption style | matches advisor | "Figure 4: Game with 4 counters", no final period
- Definition before use | matches advisor | definition sentence precedes the figure sentence (same paragraph in P4)
- Conclusion future work | matches advisor | "Our future work is to investigate ... Other future work could apply"
- Roadmap | matches advisor | one semicolon-joined sentence [P8]
- Method sentence about the design | matches advisor | "We assess the effects of frame rate variation on player QoE via a user study" [P15]
## E. If a writer with the student's habits imitated this paper
- Would write "we designed and executed a user study"; this paper writes "We assess the effects of ... via a user study" in present tense.
- Would put related work in past tense ("found", "showed"); this paper uses "investigate", "find", "conclude" for every cited author.
- Would cite own lab as "we previously showed"; this paper writes "Claypool and Claypool [7] show" in third person.
- Would open with "Thirty-one participants"; this paper uses "Thirty-three (33) users" and "four (4)", "three (3)", and the abstract's "33-person user study".
- Would report dz with Bonferroni for each contrast; this paper uses ANOVA plus t tests mentioned in one sentence and then R2 of linear fits on condition means.
- Would write "25 ms" spaced units; this paper writes "milliseconds" in prose and "f/s", "Hz" as the main units.
- Would keep sentences short and avoid subordinator openers; this paper opens with "Since", "While informative", "Despite", "Although not for a game".
- Would define terms inside the figure paragraph with a long caption; this paper uses a separate definition sentence and terse noun-phrase captions, then "depicts / x-axis / circles / From the graph".
## F. Register and word choice
- Academic vocabulary (word: quote): "pervasiveness": "Despite the pervasiveness of frame rate variation" [P6]; "ubiquitous": "the preference for higher frame rates is not ubiquitous" [P10]
- "ascertaining": "ascertaining the impact of average frame rate" [P14]; "predominantly": "predominantly only study first-person shooter games" [P14]
- "induce": "In order to induce different amounts of frame rate variation" [P22]; "commence": "the next round would commence when the user was ready" [P30]
- "in conjunction with": "used in conjunction with the model for frame rate floor" [P55]; "akin to": "standard deviation is akin to the “average” distance" [P57]
- "precipitously": "drops of precipitously at frame rates below 30 f/s" [P59]; "mitigate": "These custom changes may mitigate frame rate variation" [P67]
- "pertain to": "likely pertain to other human-computer interactions" [P62]; "solicited": "Study participants were solicited via university email lists" [P36]
- "indicative of": "may not be indicative of players from other demographics" [P65]; "tolerate": "tended to tolerate more frame rate variation" [P57]
- "degradations": "degradations in average frame rates" [P5]; "extrapolating": "Extrapolating the results outside of this range" [P59]
- "skewed": "our participant sample is skewed towards males" [P65]
- Nominal style: "quantitative understanding of the effects of frame rate variation" [P6]; "the pervasiveness of frame rate variation in PC games" [P6]; "The diversity of PC hardware" [P6]; "perceived degradation due to frame rate variation" [P10]
- "discusses the implication of the study results" [P8]; "targets for frame rate consistency" [P59]; "the lack of per-game accuracy" [P57]; "participant demographic information" [P8]
- Plain spots: "For example, 30 f/s means 30 pictures are displayed each second." [P4]; "And, unfortunately, frame variation is a challenge" [P3]; "This is unfortunate if the goal is to predict QoE for an as yet untested game." [P48]
- Verbs (a) authors do: assess, present, examine, investigate, analyze, depict, chose/select, compute. Verbs (b) data show: show, find, suggest, predict, fit, correlate, appear, degrade, conclude (cited authors). Top two of each: assess, present / show, suggest.
- Typical verb quotes: "We assess the effects of frame rate variation on player QoE" [P15]; "Figure 15 depicts a comparison of the different frame rate floors versus QoE." [P51]; "They find that increases in frame rate lead to higher perceived quality" [P10]; "This suggests frame rate floor can be an effective predictor for average QoE." [P50]
- Fingerprint sentences: "While informative, these studies have only examined the average frame rate, with no consideration for frame rate variation over the video or game." [P5]
- "We assess the effects of frame rate variation on player QoE via a user study were participants played games with controlled amounts of variation." [P15]
- "Variation in frame rate is common with computer games, particularly for games on a PC." [P6]
- "In effect, the average is hiding the underlying frame time variation that impacts QoE." [P44]
- "This is unfortunate if the goal is to predict QoE for an as yet untested game." [P48]
