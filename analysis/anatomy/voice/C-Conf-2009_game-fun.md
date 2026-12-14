# Voice: Relating Cognitive Models of Computer Games to User Evaluations of Entertainment (C-Conf-2009_game-fun)
claypool_lab | 2009 | Proceedings of the 4th ACM International Conference on the Foundations of Digital Games (FDG)

Note: no separate Limitations or Discussion heading. Section 5 (labelled "results" in the extraction) is postmortem and limitations. Counts are rough (about 6,000 words, about 290 sentences). Quotes are verbatim, 20 words or fewer, source spelling kept.

## A. Section by section

### Abstract
- Moves: motivation (industry matures, need to know what makes software entertaining) [P1]; gap (HCI tools unused for enjoyment) [P1]; approach (simple game, normative cognitive model, four variants) [P1]; study and finding (enjoyment relates to performance and complexity) [P1].
- Shapes: about 8 sentences. Openers: "As the interactive entertainment industry matures", "A natural starting point is", "We design a simple computer game". Framing and approach in present tense, findings in past ("was found"). Actors: "we", "user studies", "Users". No parentheses or numbers.
- Templates: "As the {field} matures, a better understanding of {topic} is needed." / "We design a {artifact}, create a {model} for how a user {behavior}, and build {k} variations."
- Quotes: "As the interactive entertainment industry matures, a better understanding of what makes software entertaining is needed." [P1]; "Users in-game enjoyment was found to be related to both the subject’s performance and the game complexity." [P1]

### Introduction
- Moves: market hook with a press-release sales figure [P2]; gap ("however there has been limited scientific research into what, exactly, makes a computer game entertaining") [P2]; critique of the complexity-of-algorithm theory [P3]; case for cognitive models as measurable artifacts [P4]; research aim and design [P5]; results preview [P6]; roadmap [P7].
- Shapes: about 20 sentences. Openers: "Over the last two decades", "According to a January 2006 press release", "This research investigates", "An analysis of our data indicated". Present for claims and aims, past for prior data. Sentences 20-30 words. Parentheses for acronyms and citations only.
- Templates: "{Field} has grown from {small} to {large}." / "This research investigates the relationship between {x} and {y}."
- Quotes: "This research investigates the relationship between a cognitive model of an interaction" [P5]; "The rest of this document is organized as follows: Section 2 discusses work related to this research;" [P7]

### Related work
- Moves: scope sentence naming three areas [P8]; cognitive psychology (Yerkes-Dodson, elaboration likelihood, Burns' fun model), each followed by a contrast with this work [P9-P11]; cognitive modeling in HCI (GOMS, ACT-R, perceptual control), author-subject citations [P12-P13]; entertainment software (Vorderer et al.) and the research question [P14-P15]; design summary [P16].
- Shapes: citations are author-subject with past-tense verbs ("John and Peck used", "Belavkin applied", "Byrne applied"). Present exception: "Petty and Cacioppo present the elaboration likelihood model" [P10]. Contrast sentences open "Our research" in present tense.
- Templates: "{Author} proposed the use of {method} to analyze {phenomenon} in {context} [{cite}]." / "Our research attempts to relate {x} to {y}."
- Quotes: "Burns proposed the use of Bayesian-information theory to analyze enjoyment in a game of slots [BU2006]." [P11]; "Our research attempts to relate fun to cognitive complexity." [P11]

### Methodology (Section 3)
- Moves: design rationale for a simple reactive game, since cognitive task analysis is costly [P17-P18]; reactive-game argument (Simon) and normative-model assumption [P19-P20]; game description and one-second response window with Hick's Law [P21-P24]; factor levels set by informal testing [P25]; rule-based model and counting assumptions [P26-P44]; development (Game Maker, 3DS MAX, sprites) [P45-P50]; recruitment, lab, logs, waiver, questionnaire [P52-P56].
- Shapes: passive, user or artifact as subject ("Users were tested three at a time"; "The game logic was parameterized"). "we" appears in design choices ("we instead chose to investigate"). Long sentences, 25-35 words. Numerals for time ("0.5 seconds"), words for small counts ("four-attack").
- Templates: "{Design decision} was chosen because {reason}." / "We built {k} variants of the {artifact} such that {property} would vary across {k} factors."
- Quotes: "For our results to be meaningful there needed to be some certainty" [P17]; "We built four variants of the game such that normative models for game play would vary across two factors." [P25]

### Results (Section 4)
- Moves: sample and exclusions [P57]; ANOVA design and the one small effect [P58]; significant items with F and R2 [P59]; margin-of-victory ANOVA [P61]; enjoyment-over-time figure [P62]; rival explanation checked against data [P63]; three regressions [P64-P66]; visual check of the inverted-U [P67]; synthesis [P68].
- Shapes: past for procedure and outcomes, present for interpretation ("This is empirical evidence"). Subjects are "users", the factor, or "our data". Hedges light ("appears", "seems"). Stats sit in parentheses after a qualitative claim.
- Templates: "In this model, {predictor} showed a significant effect (p{<,=}{p}, parameter estimate {b})." / "{Outcome} improved similarly across all variants; however {other} did not follow {cause}."
- Quotes: "Users showed evidence of improving performance over the course of their ten-round play sessions." [P61]; "In this model, won showed a significant effect (p<0.0001, parameter estimate 0.6)" [P65]

### Discussion and lessons (Section 5)
- Moves: postmortem on memory footprint and frame-rate halving [P69]; kick-animation problem and proposed fix [P70]; keyboard-layout problem and discarded data [P71]; pace problem and its fix [P72-P73]; perceptual and motor limits of the cognitive model [P74].
- Shapes: plain narrative about what went wrong. Causal hedges: "It is possible that", "It is likely that". Conversational spot: "they would hit the 'numlock' key" [P71].
- Templates: "It is possible that this problem was caused in part by {cause}." / "The {resource} could not be {verb}ed on {condition}."
- Quotes: "It is possible that this problem was caused in part by the frame-rate reduction of the animations" [P70]; "Instead, the pace was changed from a rate of attack to a delay until the next attack." [P73]

### Limitations
- Absent as a heading. Caveats sit inside Section 5 (P69-P74) and in the conclusion's note that perceptual and motor tasks matter [P74].

### Conclusion and future work
- Moves: restate goal and negative result [P75]; positive results [P75]; interpretation of the inverted-U [P76]; broader argument on equivalence of games [P77]; future work on goals and social goals [P78].
- Shapes: "However, our measures of pace and complexity did not show a direct relationship" [P75]. Future work uses "could" plus a research verb.
- Templates: "{Result} is significant in that {claim}." / "Further research could investigate how {factor} play into {outcome}."
- Quotes: "This result is significant in that proximity to the victory threshold is an important factor" [P76]; "further research could investigate how goals play into enjoyment" [P78]

## B. Results reporting
- Figure read, step by step: (1) announce with the content, "Figure 5 shows a graph of in-game user enjoyment over the course of the ten rounds for each variant." [P62]; (2) define both axes in the next sentence, "The horizontal axis represents the round number, and the vertical axis represents the mean reported enjoyment in the [-1,1] range." [P62]; (3) read the pattern qualitatively, "enjoyment appears flat with the simple game variants" [P62]; (4) test against a prior number, "as observed in Section 4.2" [P63]. Second example: "Visually, this relationship can be seen by looking at a graph" [P67].
- Caption (extracted): "Figure 4 indicates that there was a large performance gap between players" (a reading guide, not a label).
- Formats (each once): full ANOVA "(F=4.36, p=0.0386, R2=0.076)" [P58]; inequality "(F=63.69, p<0.0001, R2=0.41)" [P59]; regression "(p=0.044, parameter estimate 1.33)" [P64]; threshold "at 0.05" [P58]; bracket range "fall in the range [26,147]" [P67]; percent "82% of subjects reported" [P57]; small counts in words "Of these 103 subjects, 82 were male" [P57].
- Tense and hedging: past for procedures and outcomes, present for interpretation. No "we" in results prose. Qualitative claim first ("showed a marked difference"), stats after. "This" opens the interpretation after a number.
- Number load: values in prose and parentheses; no results table in the body. A typical sentence carries 1-3 numbers, roughly 3-4 per 100 words (rough). Densest: "72% of subjects reported computer game play of 10 hours or fewer per week" [P57].

## C. Characteristic words
1. however: "however there has been limited scientific research" [P2]
2. thus: "Thus the users with the simple variants are moving down the right decline" [P68]
3. therefore: "Therefore, there is assumed to be exactly one rule" [P29]
4. instead: "Instead, the pace was changed from a rate of attack" [P73]
5. assumed: "It is assumed the rules in a model executed in sequence collapse" [P28]
6. presumed: "it is presumed that a model for play that captures the proper reactions" [P19]
7. it is possible that: "It is possible that this problem was caused in part" [P70]
8. appears: "enjoyment appears flat with the simple game variants" [P62]
9. indicates: "it indicates that an increase in performance can lead to a decrease" [P76]
10. shows evidence of: "Our data shows evidence of an 'inverted-U' phenomenon" [P6]
11. users (person noun): "Users were tested three at a time" [P53]
12. subjects (person noun): "107 subjects were tested" [P57]
13. in total: "In total, 107 subjects were tested." [P57]
14. for example: "For example, if the opponent raises his right arm to punch" [P21]
15. for instance: "For instance, the single rule 'if A or B, then do C and D'" [P29]
16. in this model: "In this model, fraction-won showed a significant effect" [P64]
17. with respect to: "A regression on enjoyment was done with respect to pace" [P64]
18. although: "Although using pre-rendered 3D art saved a great deal of effort" [P69]
19. since: "Since the game had a point-of-view fixed behind the player's avatar" [P47]
20. whereas: "whereas the average play session involving a complex variant" [P68]

## D. Against the reference profiles
- Mean sentence length | matches advisor | sentences mostly 20-30 words (rough)
- Short sentences (share) | matches advisor | short sentences rare, e.g. "This is empirical evidence of an 'inverted-U' phenomenon" [P67]
- Paragraph | matches neither | long paragraphs, 5-7 sentences in P74-P76
- One-sentence paragraphs | matches neither | rare; P8 and P32 are lead-ins to rule lists
- "we" per 1k words | matches neither | about 1 per 1k, e.g. "we instead chose" [P18]
- "our" per 1k words | matches advisor | about 3 per 1k, roughly 18 uses (rough)
- Past-tense verb share | matches student | past dominates Sections 3-5
- Present-tense verb share | matches advisor | present in abstract, intro, interpretation [P76]
- Related work tense | matches student | "Burns proposed", "John and Peck used" (past); one present exception [P10]
- Own earlier work | matches neither | no self-citation of earlier work
- Hedges per 1k | matches student | about 10 per 1k (rough)
- Subordinator-initial sentences | matches advisor | about 1 in 12 opens with When, If, Since, Although, After (rough)
- Transition-initial sentences | matches advisor | "However" (about 7), "Thus", "Therefore", "Finally" (rough, about 5%)
- "since" per 1k | matches student | about 2 uses, about 0.3 per 1k [P47]
- "while" per 1k | matches neither | 3-4 uses, below both profiles (rough)
- Oxford comma share | matches student | "memory, dexterity, concentration, and reaction time" [P18]; exception "Goals, Operators, Methods and Selection rules" [P12]
- Spaced units ("25 ms") per 1k | matches neither | "0.5 seconds" [P72], no "ms"
- "ms" / "milliseconds" per 1k | matches neither | both absent
- Decimals per 1k | matches advisor | about 4 per 1k, e.g. "0.14", "1.33", "0.392" (rough)
- Headline N | matches neither | "In total, 107 subjects were tested." [P57]
- Person noun | matches advisor | "users" more frequent than "subjects" or "players"
- Effect sizes | matches neither | R2 reported, no dz, no Bonferroni
- Caption style | matches advisor | noun phrase, no final period: "Figure 1: Paolo’s Kickboxing"
- Definition before use | matches student | axes defined inside the figure paragraph [P62], not before it
- Conclusion future work | matches student | "further research could investigate how goals play into enjoyment" [P78]
- Roadmap | matches advisor | one semicolon-joined sentence [P7] (same in both profiles)
- Method sentence about the design | matches neither | "User studies were conducted" (passive) [P5]
- Descriptives | matches neither | no M (SD) format; "mean" in prose only
- Numbers per 100 words | matches student | about 3-4 per 100 in Section 4 (rough)

## E. If a writer with the student's habits imitated this paper
1. Writes past-tense "we" procedure. This paper uses passive subjects: "Users were tested three at a time" [P53]. Keep the passive.
2. Adds a limitations section. This paper folds caveats into a postmortem [P69-P74].
3. Gives the stat first, then the meaning. This paper leads with the qualitative effect, then the parenthesis [P59].
4. Defines axes in a separate sentence before the figure. This paper defines them after the figure cue, inside the paragraph [P62].
5. Writes "Future work could" as a list. This paper writes "further research could investigate" [P78].
6. Writes "p = 0.04" with spaces and df. This paper writes "p=0.0386" and "F=4.36", no df [P58].
7. Writes percentages in tables. This paper uses "82%" in running prose [P57].
8. States causes without hedges. This paper hedges its own failures: "It is likely that" [P69-P70].

## F. Register and word choice
Academic vocabulary (plainer word in brackets):
1. elucidates [shows]: "This exploration of mean enjoyment also elucidates the differences" [P68]
2. nascent [new]: "is a relatively nascent field" [P14]
3. accommodated for [allowed for]: "accommodated for both the user and the media" [P14]
4. codifies [describes]: "which codifies a cognitive task as Goals, Operators" [P12]
5. parameterized [set up]: "was parameterized such that a new variant" [P46]
6. facilitated [helped]: "This facilitated randomized testing" [P46]
7. solicited [asked]: "Users were solicited, both orally, in writing" [P52]
8. enumeration [list]: "a precise enumeration of these prerequisites" [P14]
9. prerequisites [requirements]: "certain prerequisites in order for an experience" [P14]
10. marked difference [clear difference]: "users showed a marked difference in responses" [P59]
11. sufficient for modeling [enough for]: "A rule-based system is sufficient for modeling our game" [P26]
12. In the light of [given]: "In the light of Vorderer’s integrated theory" [P15]
13. empirical evidence [evidence]: "This is empirical evidence of an 'inverted-U' phenomenon" [P67]
14. characterizing [describing]: "good for characterizing a task and speaking of its difficulty" [P77]
15. discrete [separate]: "taking discrete actions in response to actions" [P26]
Nominal style:
1. "the relationship between the complexity of an interaction" [P1]
2. "the frame-rate reduction of the animations" [P70]
3. "the equivalence of games" [P77]
4. "a precise enumeration of these prerequisites" [P14]
5. "the frequency in which rules must be activated" [P27]
6. "disk caching effects" [P69]
7. "a significant effect on the margin of victory" [P61]
8. "the entertainment value that a user places on that interaction" [P5]
Plain spots:
1. "they would hit the 'numlock' key" [P71]
2. "Users wore ear-covering headphones to hear in-game sounds" [P53]
3. "After reading and signing the waiver" [P55]
Verbs:
- (a) study and authors: investigates, conducted, built, designed, developed, created, tested, modeled, applied, proposed.
- (b) data: showed, shows, indicated, indicates, found, appears.
- Typical quotes: "This research investigates the relationship between a cognitive model" [P5]; "User studies were conducted with these game variants" [P5]; "An analysis of our data indicated that complexity variable had a statistically significant relationship" [P6]; "Users showed evidence of improving performance" [P61].
One-sentence fingerprint:
1. "Users in-game enjoyment was found to be related to both the subject’s performance and the game complexity." [P1]
2. "Burns’ work models fun as resulting from information gain from a violation of expectations." [P11]
3. "Our research attempts to relate fun to cognitive complexity." [P11]
4. "Thus the users with the simple variants are moving down the right decline of the inverted-U as their play improves" [P68]
5. "Cognitive models provide us with tools to speak of the equivalence of games." [P77]
