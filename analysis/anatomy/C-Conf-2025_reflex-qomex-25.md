# Anatomy: Reflex - An Open-source Tool for Measuring Human Reaction Times (C-Conf-2025_reflex-qomex-25)

## 1. Study type and thinking process
- Study type: tool/demo (open-source Web tool) + dataset. The "IV EVALUATION" is only a descriptive secondary analysis of Reflex data pooled from 8 earlier user studies; no new study is run. QoMEX 2025 short paper, IEEE format (Roman-numeral sections, "Fig.", "Listing 1"), about 3 pages, 18 refs. The 8 source studies [11]-[18] are the lab's own earlier FPS/latency papers, each cited by full title.
- Research questions / goals: no RQs or hypotheses stated. Verbatim goals: "To address these shortcomings, this paper presents Reflex an open-source tool for measuring human reaction times." [P1]; "This paper also presents a dataset combining Reflex data previously gathered from eight user studies with summary analysis to illustrate use of Reflex." [P4]. Inferred: show how gamer reaction times compare with the general population and across studies (inferred).
- Motivation chain:
  - Context: games are a top entertainment form, and esports prize pools (about $25M) exceed those of traditional sports [P2]. The abstract opens with the lab's stock latency framing instead, though this paper never studies latency [P1].
  - Stakes: "even a few milliseconds can make the difference between winning or losing", so reaction time indexes skill and performance [P2].
  - Opportunity: lab user studies can measure reaction time, either in a demographics survey or during gameplay [P3].
  - Gap: existing tests are "not designed for research purposes" (not configurable, not standalone, no raw data) [P3], so reaction time is "not done in many user studies" [P1].
  - This paper: Reflex, written in basic HTML and standard JavaScript. It runs locally in any major browser and outputs raw data [P4].
  - Approach: pool Reflex data from 8 prior studies, take each user's mean, and draw a boxplot by study [P25, P33].
  - Findings: every study falls below the population norm of about 300 ms. The distributions are right-skewed, Studies 2-3 are higher (beginners), Studies 4-7 are about 220 ms, and overall reaction time is about 50 ms faster [P33, P37].
  - Implication: the tool is usable outside games. Future work could tie reaction time to spatial relationship for FPS/RTS games [P38].
- Design decisions with their stated justification:
  - Plain HTML/CSS/JS run from a local file | portable, no online dependence, raw data | "works on most Web browsers including Mozilla Firefox, Google Chrome, Apple Safari, and Microsoft Edge" [P4]
  - Random floating-point wait of 1-3 s (blue screen) | prevents anticipation | "randomized so users cannot anticipate the change." [P18] (plus footnote 1, truncated in extraction)
  - Early click = "bad" click; the round restarts and the count is kept in the output | data validity | "it is recorded as a “bad” click and the round is restarted" [P18]
  - Reaction time = mouse press-down time minus color-change time | definition only | "to get the reaction time: Tr = Td −Tc" [P20]
  - Configurable rounds, default 10 (constant defaultTestNum) | configurable for research | "Configuration of number of test rounds (default is 10)" [P14]
  - Output as a comma-separated text file, changeable in saveBtn.onclick | raw data for later analysis | "The output format can be adjusted by modifying the saveBtn.onclick event" [P24]
  - Code and dataset in public git repositories | reuse and further analysis | "available in the public git repository:" [P16]
  - Reflex given after consent, before the main game tests | no reason given | "after signing an informed consent, but before the main game tests" [P33]
  - Per-user mean as the summary statistic | for illustration only | "to illustrate one possible use of Reflex data" [P35]
- If a user study: this is not one (no new participants). System and measurement details instead:
  - Built: a three-part Web app (HTML for structure, CSS for layout/style, JS for functionality). One trial goes blue (random 1-3 s) -> brown (click as soon as possible) -> red (result: average, best, progress) [P18-P19].
  - Usage: the researcher sets defaultTestNum. For each participant: 1) proctor opens the HTML file 2) user reads the instructions 3) user clicks "Get started" 4) user does one test [P21-P22].
  - Metric: reaction time (ms) per round, plus a bad-click count; 10 rounds by default [P24].
  - Dataset: 8 prior studies. Per-study N appears only in the Fig. 2 tick labels (43, 30, 36, 39, 42, 38, 44, 38 = 310), while the text says "the 300 participants (mostly gamers)" [P37]. All 8 studies "solicited participation from game players", and some screened for experienced FPS players [P33].
  - Not reported: hardware, display refresh rate, mouse, browser timer resolution, compensation, session length, exclusions, or any check of timing accuracy.
- Analysis actually performed: per-user mean of samples -> boxplot by study (quartiles, median, min-max whiskers, white-circle means) -> purely visual, qualitative comparison; no inferential tests. Order: list of the 8 studies (full titles) -> where Reflex sat in each protocol -> computation -> "Figure 2 depicts" -> axes and glyphs -> "From the graph" population comparison + reason -> skew + reason -> higher Studies 2 and 3 + reason -> similar Studies 4-7 -> variance attribution -> "For instance" -> repository pointer -> caveat on other statistics.
- How claims are scoped, generalized and hedged: every number carries "about" or "around". Causal readings are offered after the fact without tests ("explained since", "explained by", "can be attributed to"). The gap is hedged with "likely because" [P1], and reaction time "can be a key determinant" [P1, P36]. Comparisons use graded words ("slightly skewed", "somewhat higher", "similar"). The mean is framed as "one possible use" [P35]. At the end the scope widens to "other studies where reaction time measurement is relevant" [P38].

## 2. Section-by-section move map
### Abstract - context, gap, tool, dataset (6 sentences, about 155 words, no numbers)
[P1] Context -> stakes -> "Unfortunately" gap with "likely because" cause -> "To address these shortcomings, this paper presents" -> implementation benefit -> "also presents" dataset | template: "Understanding the effects of {X} on {Y} is important for building applications, such as {computer games}, that perform well over a range of {X}. For games that require {quick reflexes}, such as {genre}, {construct} can be a key determinant for player performance. Unfortunately, {practice} is not done in many user studies, likely because {tool limitation}. To address these shortcomings, this paper presents {Tool} an open-source tool for {purpose}. {Tool} is implemented in {language}, allowing it to {benefit} and provides the raw data for subsequent analysis. This paper also presents a data set composed of {Tool} data gathered from {eight} previous user studies, with brief analysis comparing {results} to illustrate {Tool}'s use."
### I INTRODUCTION - motivate reaction time in games, define it, state the gap, present Reflex, roadmap
[P2] Popularity hook with money figures -> milliseconds matter -> "thus" importance | template: "Computer games are one of the most popular forms of entertainment in the world, with {growth statistic}. The largest {esports prize pools} are about {$N} [N], larger even than {comparison} [N]. In many {esports} games, {quick responses} are critical and even a few milliseconds can make the difference between {winning or losing}. {Construct} are thus an important component for understanding {skill and performance}."
[P3] Definition -> research opportunity -> where the test fits in a study -> gap as three deficits | template: "{Construct} refers to {definition}. For {game-related research} that measures {player performance} through user studies, there is an opportunity to assess {construct} {within a laboratory setting}. Participants can {..}, either {A} or {B}. Existing {tests} (e.g., [N]) are generally not designed for research purposes, lacking {A}, are not {B}, or do not {C}."
[P4] Contribution, implementation, platform list, benefit, dataset | template: "This paper presents {Tool} – a tool for {purpose}, suitable for {use}, say, as part of a user study. {Tool} is implemented using {tech} and so works on most {platforms} including {list}. {Tool} runs locally and provides {benefit} for subsequent analysis. This paper also presents {dataset} with summary analysis to illustrate use of {Tool}."
[P5] Roadmap in one sentence with semicolons | template: "The rest of this paper is organized as follows: Section II describes {..}; Section III details {..}; Section IV provides {..}; and Section V summarizes {..} and presents possible future work."
### II RELATED WORK - preview the two strands
[P6] Preview with subsection pointers | template: "This section presents related work on {A} (Section II-A) and {B} (Section II-B)."
### II-A Studies of Human Reaction Times - show interest in reaction time and a gamer advantage
[P7] Umbrella claim -> population benchmark with N -> moderators -> gamer advantage with an ms value -> supporting result | template: "There are many studies of {topic}. The {source} [N] reports that {statistic} based on {count} users. {Author} [N] finds {..}. Some studies show that {..}. {Author} et al. [N] depict that {..} about a {n} ms {..}. {Author} et al. [N] show {..}."
[P8] One-sentence subsection takeaway | template: "These studies generally show research interest in {X}, with particular benefits to {group}."
### II-B Tools Measuring Reaction Time - tools exist but cannot serve user studies
[P9-P10] Research tools (validation; not released) -> list of online tools -> concession + "but" (one paragraph, split in extraction by Fig. 1 subcaptions) | template: "{Author} et al. [N] explore {..}, offering {..}. {A} and {B} [N] introduce and evaluate {tool} {..}, but do not make the tool available. There are various online tools that {..}. A partial list of options include {T1} [N], {T2} [N], and {T3} [N]. These tools are {benefit}, but with little configuration."
[P11] Gap + consequence | template: "However, none of above tools offer {A} nor do they provide {B}. As such, they are primarily suitable for {..}, and cannot easily be used as part of a user study."
### III REFLEX - purpose, feature bullets, repository (section named after the tool)
[P12] Purpose + list lead-in | template: "{Tool} is designed and developed for user studies. Features include:"
[P13-P16] Four noun-phrase bullets with no end punctuation, then a tech + availability sentence | template: "• {Feature noun phrase} ({default is N})" ... "{Tool} is implemented in standard {tech}. All code described, as well as examples and documentation, are available in the public git repository:"
[P17] URL on its own line | template: "{https://...git}"
### III-A Implementation - architecture, trial flow, timing equation
[P18] Three-part architecture -> Fig. 1 pointer -> trial in time order with a rationale clause -> error rule | template: "{Tool} is a typical {JavaScript} application with three parts: The {HTML file} defines {..}; the {CSS file} defines {..}; and the {JavaScript file} defines {..}. The basic functionality of {one measurement} experienced by a user is depicted in Figure 1. Upon test start, {..} for a randomly chosen {interval}, randomized so users cannot anticipate the change. After {..}, {..}. If users {..}, it is recorded as a “bad” click and the round is restarted."
[P19] Sentence resumes after the Listing 1 caption: result screen with a dash list | template: "Upon successfully {..}, the screen turns red and summary results are provided – {A}, {B}, and {C}."
[P20] Timestamps, equation, listing pointer | template: "The {JavaScript} code records the time when {event} ({Tc}), and the time when {event} ({Td}) to get the reaction time: {Tr = Td −Tc}. The logic is shown in Listing 1."
### III-B Usage - how a researcher runs it
[P21] Configure, then a per-participant lead-in | template: "For {Tool} in a user study, a researcher first configures {parameter} (a JavaScript constant {name}, defaults to {N}) for each participant. Then, for each participant:"
[P22] Numbered 4-step procedure, few articles | template: "1) Proctor opens {..} 2) User reads {..} 3) User clicks “{button}” when ready 4) User does {..} as per Figure 1"
### III-C Output - file format, worked example, customization
[P23] Format + example lead-in | template: "{Tool} writes the results separated by commas into a text file. For example, for one user, the result:"
[P24] Raw line + gloss in parentheses + customization hook | template: "{v1,...,v10,k} indicates {10} {measure} measurements (in milliseconds), with {k} (the last number) bad click ({plain gloss}). The output format can be adjusted by modifying the {handler} in the JavaScript file."
### IV EVALUATION - illustrate use with a pooled 8-study dataset (one long analysis paragraph)
[P25] Section preview + list lead-in | template: "This section describes a dataset that combines {Tool} data gathered from {eight} previous user studies, and provides analysis to illustrate the use of {Tool}. The user studies are:"
[P26-P32] One bullet per source study: full title in curly quotes + citation | template: "• Study {k}: “{Full Paper Title}” [{N}]"
[P33] Last bullet, then protocol placement -> computation -> boxplot -> axes and glyphs -> observation + explanation (x4) -> attribution -> example -> wrap | template: "Each study had participants use {Tool} after signing an informed consent, but before {main tests}. We compute {measure} for each user as the mean of {samples}. We then summarize the distribution of {measure}, one per user, via a boxplot clustered by study. Figure {n} depicts {..}. The x-axis is {..}, and the y-axis is {..}. Each box depicts {..}. From the graph, {observation}, explained since {reason}. ... The variance across studies can be attributed to {..}. For instance, {..}. These factors affect {..}."
[P34] Data-availability lead-in ending in a colon | template: "Detailed {demographic data and experimental procedures} for each study are available in the public repository for further analysis:"
[P35] URL + hedge on the choice of statistic | template: "While we use {mean X} to illustrate one possible use of {Tool} data, other statistics (e.g., {median, minimum}) may offer additional insights – the full dataset is available in the repository for just such further analysis."
### V SUMMARY - restate problem and contribution, headline number, broader use, future work
[P36] Near-verbatim echo of abstract sentence 2 + "Currently" gap | template: "For applications that require {X}, such as {genre}, {construct} can be a key determinant for performance. Currently, most available tools to {measure X} are difficult for researchers to use in user studies, either {A}, {B} or {C}."
[P37] Contribution recap, availability, one quantitative result with a citation | template: "This paper presents {Tool}, a tool we designed and developed for {purpose} as part of a user study. {Tool} is implemented as {..}, allowing it to {..}, and provides {..} for further analysis. {Tool} and the dataset from {eight} user studies are available via public git repositories. Analysis of the {Tool} results for the {N} participants ({qualifier}) indicate that {finding, about n ms} [N]."
[P38] Scope widening -> what the tool does not do -> one future direction | template: "Although {Tool} is introduced in the context of {domain}, it can also be used to {..} for other studies where {X} is relevant. {Tool} does not {..} [N]. Exploring this direction in future work could enhance its contribution to the {community}, especially for {FPS and RTS games}."

## 3. Signature phrasing
**section openers**
- "This section presents related work on studies of human reaction times (Section II-A) and online tools for measuring reaction times (Section II-B)." [P6]
- "There are many studies of the effects of reaction times for interactive applications." [P7]
- "Reflex is designed and developed for user studies. Features include:" [P12]
- "Reflex is a typical JavaScript application with three parts:" [P18]
- "For Reflex in a user study, a researcher first configures the number of test rounds" [P21]
- "This section describes a dataset that combines Reflex data gathered from eight previous user studies, and provides analysis to illustrate the use of Reflex." [P25]
- "For applications that require quick reflexes, such as first-person shooter games, reaction times can be a key determinant for performance." [P36]
**paragraph openers**
- "Computer games are one of the most popular forms of entertainment in the world, with global sales increasing at an annual rate of 10% ..." [P2]
- "Reaction time refers to the speed in responding to a stimulus." [P3]
- "This paper presents Reflex – a tool for measuring human reaction times," [P4]
- "The rest of this paper is organized as follows: Section II describes work related to measuring reaction times;" [P5]
- "Reflex writes the results separated by commas into a text file." [P23]
- "Detailed demographic data and experimental procedures for each study are available in the public repository for further analysis:" [P34]
- "This paper presents Reflex, a tool we designed and developed for measuring participant reaction times as part of a user study." [P37]
**transitions**
- "Unfortunately, measuring and reporting reaction times – and analysis thereof – is not done in many user studies," [P1]
- "To address these shortcomings, this paper presents Reflex an open-source tool for measuring human reaction times." [P1]
- "Player reaction times are thus an important component for understanding the skill and performance of a game player." [P2]
- "As such, they are primarily suitable for getting a one-off reaction time, and cannot easily be used as part of a user study." [P11]
- "For instance, some studies included a screening process to recruit experienced FPS players, while others did not," [P33]
- "Currently, most available tools to measure reaction times are difficult for researchers to use in user studies," [P36]
**introducing figures/tables**
- "The basic functionality of one reaction time measurement experienced by a user is depicted in Figure 1." [P18]
- "The logic is shown in Listing 1." [P20]
- "Figure 2 depicts these boxplots for the 8 user studies." [P33]
- "The x-axis is the study number with the number of participants in parentheses shown underneath, and the y-axis is the reaction time." [P33]
- "Each box depicts quartiles and median for the distribution, the whiskers span from the minimum to the maximum, and the white circles show the means." [P33]
**reporting results and numbers**
- "From the graph, reaction times for all studies are low compared to the general population (typically, around 300 ms)," [P33]
- "All studies have slightly skewed distributions – means above the median – typical of human performance data with a hard lower bound" [P33]
- "Studies 2 and study 3 have distributions that are somewhat higher than the other studies, explained by the large number of beginner gamers ..." [P33]
- "Studies 4 - 7 have similar reaction time distributions with an average of about 220 ms." [P33]
- "Analysis of the Reflex results for the 300 participants (mostly gamers) indicate that their average reaction time is about 50 ms faster" [P37]
- "293,219,229,203,283,210,283,239,266,306,1 indicates 10 reaction time measurements (in milliseconds), with 1 (the last number) bad click" [P24]
**statistical reporting**
- "We compute the reaction time for each user as the mean of their Reflex samples." [P33]
- "We then summarize the distribution of reaction times, one per user, via a boxplot clustered by study." [P33]
- "The variance across studies can be attributed to differences in study methodologies and participant demographics." [P33]
- "other statistics (e.g., median, minimum) may offer additional insights – the full dataset is available in the repository for just such further analysis." [P35]
**describing the game/system**
- "Reflex is implemented using basic HTML and standard JavaScript and so works on most Web browsers including Mozilla Firefox, Google Chrome, ..." [P4]
- "Reflex runs locally and provides direct access to the reaction time results for subsequent analysis." [P4]
- "Upon test start, the Web page displays a screen that remains blue for a randomly chosen floating-point interval between 1 and 3 seconds," [P18]
- "randomized so users cannot anticipate the change." [P18]
- "If users click before the screen turns brown, it is recorded as a “bad” click and the round is restarted." [P18]
- "Upon successfully clicking during a brown screen, the screen turns red and summary results are provided – average time, best time, and progress." [P18-P19]
- "The JavaScript code records the time when the color changes (Tc), and the time when participants press down the mouse (Td)" [P20]
- "• Configuration of number of test rounds (default is 10)" [P14]
- "All code described, as well as examples and documentation, are available in the public git repository:" [P16]
- "The output format can be adjusted by modifying the saveBtn.onclick event in the JavaScript file." [P24]
**describing procedure/participants/hardware**
- "Participants can take a reaction time test as part of the study, either in an initial demographics-type survey or as part of the gameplay." [P3]
- "1) Proctor opens the Relfex HTML file with a browser 2) User reads the instructions 3) User clicks “Get started” when ready" [P22]
- "Each study had participants use Reflex after signing an informed consent, but before the main game tests from the study." [P33]
- "explained since all 8 studies solicited participation from game players and gamers tend to have reaction times that are lower than the population mean." [P33]
**citing prior work**
- "The human benchmark [3] reports that the average human reaction time is about 280 ms based on 81 million users." [P7]
- "Kosinski [4] finds measured reaction times might differ because of the purpose of a study, age of participants and types of stimulus." [P7]
- "Richardson et al. [5] depict that gamers who play over 4 hours ... each week have about a 45 ms shorter reaction time than non-gamers." [P7]
- "Aybuke et al. [6] show playing digital games has positive effects on reaction times." [P7]
- "Calcagnotto et al. [7] explore issues of measurement accuracy and precision in reaction time tools," [P9]
- "Zajdel and Nowak [8] introduce and evaluate a tool ... for diagnostic use, but do not make the tool available." [P9]
- "Existing reaction time tests (e.g., [3]) are generally not designed for research purposes, lacking configurability," [P3]
- "• Study 1: “Lower is Better? The Effects of Local Latencies on Competitive First Person Shooter Game Players” [11]" [P26]
**hedging/limiting**
- "likely because most easy-to-use tools are only available online and do not provide the raw reaction time data of the participants." [P1]
- "These tools are free to use online and can provide immediate results with some simple statistic analysis, but with little configuration." [P10]
- "suitable for measuring the reaction times of game players, say, as part of a user study." [P4]
- "These factors affect the overall distribution and spread of reaction times." [P33]
**limitations**
- "Reflex does not tie the reaction time to games user research through spatial relationship [5]." [P38]
**future work**
- "Exploring this direction in future work could enhance its contribution to the games user research community, especially for FPS and RTS games." [P38]
- "and Section V summarizes Reflex and presents possible future work." [P5]
**conclusion closers**
- "Reflex and the dataset from eight user studies are available via public git repositories." [P37]
- "Although Reflex is introduced in the context of digital game user studies, it can also be used to provide meaningful participant data for other studies" [P38]
**abstract sentences**
- "Understanding the effects of latency on interaction is important for building applications, such as computer games, that perform well over a range of latencies." [P1]
- "For games that require quick reflexes, such as first-person shooter games, reaction times can be a key determinant for player performance." [P1]
- "Reflex is implemented in JavaScript, allowing it to be run with only a local Web browser and provides the raw data for subsequent analysis." [P1]
- "This paper also presents a data set composed of Reflex data gathered from eight previous user studies, with brief analysis comparing their reaction time results" [P1]

## 4. Figures and tables
- Fig. 1 | III-A (float at the top of p. 2, full width) | screenshot triptych, subfigures (a)-(c), of the Web UI in its 3 states | blue "Waiting for brown"; brown (renders orange) "Click!"; red "209ms" / "Click to keep going"; footer "Average | 209ms Best | 209ms Tries | 1 of 10"; partly cropped WPI banner at top | caption: title-like fragment "Screenshots of Reflex measurements." + one long descriptive sentence with "(left)", "(middle)", "(right)", final period; subcaptions are color - action fragments with no period: "(a) Blue - 1-3s before brown", "(b) Brown - click as soon as possible", "(c) Red - check results, repeat" | text: "The basic functionality of one reaction time measurement experienced by a user is depicted in Figure 1." [P18]; again "as per Figure 1" [P22] | sits BEFORE its first reference (subcaptions surface inside II-B [P9]); the reference follows on the same page.
- Listing 1 | III-A | code listing of JavaScript pseudo-code (content not extracted) | logic of the timing loop | caption: "Listing 1: Reflex JavaScript pseudo-code" - label + colon + fragment, no period | text: "The logic is shown in Listing 1." [P20] | sits in the column mid-paragraph (its caption splits the sentence across [P18]/[P19]), just before its reference.
- Fig. 2 | IV (p. 3, single column) | boxplot, one box per study, 8 default matplotlib (tab10) colors, no legend, no grid | x = "Study", ticks "study 1"..."study 8" with per-study N in parentheses underneath ("(43)" ... "(38)"); y = "Reaction Time (ms)", ticks 150-350 every 50; box = quartiles + median line, whiskers = min-max, white circles = means | caption: "Analysis of Reflex results from 8 user studies." - short, generic, title-like fragment, digit "8", final period; every encoding is explained in the body text, not the caption | text: "Figure 2 depicts these boxplots for the 8 user studies." [P33] | on the same page as its single reference.

## 5. Numbers, units and statistics conventions
- ms: number + space + "ms" in prose: "about 280 ms" [P7], "about a 45 ms shorter reaction time" [P7], "(typically, around 300 ms)" [P33], "about 220 ms" [P33], "about 50 ms faster" [P37].
- The word is spelled out when qualitative or in parentheses: "even a few milliseconds" [P2], "(in milliseconds)" [P24]. No space only in the UI and subcaption: "209ms", "1-3s".
- Seconds spelled out: "between 1 and 3 seconds" [P18]; caption "lasts for 1-3 seconds (random)" (Fig. 1).
- Percent and money: "10% or more" [P2]; "$25 million USD", "about $2 to $20 million USD" [P2] (dollar sign and USD together).
- Counts: "81 million users" [P7]; digits for quantities with units ("over 4 hours on average") [P7].
- Study count: words in abstract, intro, section opener and summary ("eight previous user studies" [P1, P25], "eight user studies" [P4, P37]); digits in the caption and analysis ("8 user studies" Fig. 2, [P33]; "all 8 studies" [P33]).
- Study labels are digits: "Study 1" ... "Study 8"; ranges use a spaced hyphen ("Studies 4 - 7"); "Studies 2 and study 3".
- Small counts in words ("three parts" [P18], "one reaction time test" [P22], "one per user" [P33]); data values in digits ("(default is 10)" [P14], "10 reaction time measurements", "1 (the last number) bad click" [P24]).
- Ranges: "between 1 and 3 seconds", "1-3 seconds", "$2 to $20 million", "Studies 4 - 7".
- No decimals anywhere. Approximations are always flagged ("about" x6, "around", "typically, around").
- Mean vocabulary: "average" in the results prose ("an average of about 220 ms" [P33], "their average reaction time" [P37]); "mean" for method and shape ("as the mean of their Reflex samples", "means above the median", "the population mean" [P33]).
- Inconsistencies: the population reference is "about 280 ms" [P7] but "typically, around 300 ms" [P33]; the headline is "the 300 participants" [P37] while the Fig. 2 Ns sum to 310.
- Statistics: none. No SD, SE, CI, test statistic, df, p-value, effect size or "significant". Differences are given in graded words: "low compared to", "slightly skewed", "somewhat higher", "similar".
- Equation inline in prose, with single-letter subscripts: "Tr = Td −Tc" [P20]. Code identifiers appear inline in running text: "defaultTestNum" [P21], "saveBtn.onclick" [P24].
- Raw output is shown verbatim with no spaces: "293,219,229,203,283,210,283,239,266,306,1" [P24].
- Cross-refs: "Section II-A"; "Figure 1" in the text vs "Fig. 1" in captions; "Listing 1". Numeric bracket citations go before the verb ("Kosinski [4] finds") or at the end of the sentence.
- Typography: spaced en dash " – " for asides ("reaction times – and analysis thereof – is", "Reflex – a tool"); spaced hyphen in names/ranges ("Red Light - Green Light"); capitalized "Web" ("Web browser", "Web page"); curly quotes for “bad” and “Get started”.

## 6. Notable absences (things this paper never does)
- No RQs, hypotheses or numbered contribution list; no "To the best of our knowledge"; no "In this paper, we".
- No new user study: no new participants, IRB number, compensation or session length. Consent is mentioned once, in passing [P33].
- No validation of Reflex's timing accuracy or precision, even though [7] is cited on exactly that. No hardware, display refresh rate, mouse polling rate, browser timer resolution or end-to-end latency.
- No inferential statistics, no CI/SD error bars, no effect sizes, no tables.
- No per-study N or demographics in the text: the Ns appear only as Fig. 2 tick labels, and demographics are deferred to the repository [P34].
- No head-to-head comparison of Reflex against another tool's measurements.
- No separate Discussion, Limitations or Threats section; the single limitation is folded into the last paragraph [P38].
- "We" appears only three times ([P33], [P35], [P37]); contribution sentences use "This paper presents".
- No architecture diagram, CDF or results plot beyond one boxplot; no subsections inside the evaluation.
- No bold or italic run-in headings; no roadmap for Section III or IV.
- Unpolished slips present (do NOT copy): "who’s prize pools", "Relfex", "none of above tools", "A partial list of options include", "Javascript" vs "JavaScript", "data set" vs "dataset", the missing dash in "Reflex an open-source tool".

## 7. The 12 most specific rules an imitator must follow to reproduce this paper's style
1. Abstract sentence 2 and the first Summary sentence use the same frame: "For {applications|games} that require quick reflexes, such as first-person shooter games, reaction times can be a key determinant for {player} performance."
2. Announce contributions in the third person, in two sentences: "This paper presents {Tool} – a tool for {purpose}, ..." then "This paper also presents {dataset} ... to illustrate use of {Tool}." Use "we" only for analysis steps ("We compute", "We then summarize") and in "a tool we designed and developed".
3. End the Introduction with one roadmap sentence chained by semicolons ("The rest of this paper is organized as follows: Section II describes ...; ... and Section V summarizes ... and presents possible future work."). Open Related Work with "This section presents related work on {A} (Section II-A) and {B} (Section II-B)." End each subsection with a one-sentence takeaway or a "However, none of ... As such, ..." gap.
4. Cite with surname(s) + bracket number + present-tense verb + a concrete number: "Kosinski [4] finds", "Richardson et al. [5] depict that ... about a 45 ms shorter reaction time than non-gamers", "Zajdel and Nowak [8] introduce and evaluate". List prior lab studies as "• Study k: “{Full Title}” [N]".
5. Present a tool as: a one-line purpose ending in "Features include:", noun-phrase bullets with defaults in parentheses and no final punctuation, then the repository URL on its own line after a colon. Use subsections Implementation / Usage / Output.
6. Narrate one trial in time order ("Upon test start, ... After the random interval, ... If users click before ..."). Attach the design rationale as a trailing participle ("randomized so users cannot anticipate the change"), and define the metric with an inline equation ("Tr = Td −Tc").
7. Give the procedure as an inline numbered list with few articles ("1) Proctor opens ... 2) User reads the instructions 3) User clicks “Get started” when ready 4) ... as per Figure 1"). Show a verbatim raw-output example glossed with parentheses ("(in milliseconds)", "(the last number)").
8. Before interpreting a plot, explain it in prose: "Figure N depicts ... The x-axis is ..., and the y-axis is .... Each box depicts quartiles and median ..., the whiskers span from the minimum to the maximum, and the white circles show the means." Then start the interpretation with "From the graph, ...".
9. Pair each observation with an immediate explanation clause ("explained since ...", "explained by ...", "can be attributed to ..."), followed by "For instance, ...". Never use significance tests, p-values or CIs; compare with graded words ("slightly", "somewhat", "similar").
10. Numbers: integers only; "about"/"around" before every approximate value; "{n} ms" with a space; "eight" in prose framing but "8"/"Study 4" in captions and analysis; spaced en dash " – " for asides; "Web" capitalized.
11. Captions: a data figure gets one short fragment with a final period ("Analysis of Reflex results from 8 user studies."); a screenshot figure gets a title fragment + one descriptive sentence with "(left)/(middle)/(right)"; subcaptions are "Color - action" fragments with no period.
12. Close the evaluation with "While we use {mean ...} to illustrate one possible use ..., other statistics (e.g., median, minimum) may offer additional insights". Close the paper with "Although {Tool} is introduced in the context of {domain}, it can also be used to ..." + one "Exploring this direction in future work could enhance its contribution to the {community}, especially for {FPS and RTS games}."
