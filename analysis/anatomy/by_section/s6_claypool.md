# Anatomy section 6 (notable absences), claypool papers

### C-Conf-2009_perspective (claypool_first)
Perspectives, Frame Rates and Resolutions: It's all in the Game (C-Conf-2009_perspective)

- No inferential statistics on its own data: no ANOVA, t, F, p, df or effect size, even though Related Work praises others' "generally appropriate statistical tests" and mentions "ANOVA tests".
- No numeric means, SDs or CI bounds in the text; all values are read off the graphs, except the thresholds (7, 15, 30 frames per second) and the differences in score units.
- No tables at all.
- No limitations or threats-to-validity discussion of its own study: the 89% male CS sample, 15 s rounds, only two resolutions and Game Maker frame capping go unquestioned. Small N is criticized only in other papers.
- No separate Discussion and no Future Work section; one "Future work could examine ..." sentence ends the Conclusion.
- No "RQ1/H1" labels and no verdict per hypothesis; the four inline hypotheses are never revisited by number.
- No display lists (bulleted or numbered) and no contribution list; enumerations run inline as "1) ... 2)" or "(1) ... (2)", apart from the numbered taxonomy paragraph [P14].
- No first-person self-citation ("we previously showed"); Claypool's earlier papers are cited in third person.
- No IRB or consent statement, no exclusions, no pilot test, and no counterbalancing of the perspective-block order.
- The harness's "qualitative user comments" are collected but never reported; there are no participant quotes.
- No technical account of how frame rate and resolution were imposed (Game Maker settings, monitor refresh rate, input lag).
- No display equations, algorithms or code; formulas sit inline in prose.
- Related Work never comes before Method; it is Section 5, after Results.
- No "I", and "we" appears essentially once ("We hypothesize" [P5]); Method and Results are passive ("was analyzed", "were created").

### C-Conf-2010_precision-deadline-mmsys (claypool_first)
Latency Can Kill: Precision and Deadline in Online Games (C-Conf-2010_precision-deadline-mmsys)

- Never uses "we" or "us" (0 occurrences); has 18 "our" and 7 "this paper"; actions are passive.
- No Related Work or Background section; only 7 numeric references, each cited once or twice, all inline; never "X et al.".
- No user study: no human players, demographics, IRB, questionnaires, QoE/MOS or subjective data.
- No inferential statistics, CIs, error bars, SDs, regression equations, R² or repetition counts.
- No labeled RQs or hypotheses, no contributions bullet list, no "In this paper, we".
- No Discussion, Limitations or Threats-to-validity section; caveats are embedded in Methods.
- No absolute tank sizes or bullet speeds (multipliers only), no BZFlag version, no CPU/OS specs.
- No color in result plots, no plot titles, no multi-panel data figures; color appears only in concept figures and the Fig 5 trace.
- No equations, algorithm boxes or code listings (class and method names appear only in prose).
- No "To the best of our knowledge"; "novel" appears once, for the prior model [P7].

### C-Conf-2014_cloud-games (claypool_first)
The Effects of Latency on Player Performance in Cloud-based Games (C-Conf-2014_cloud-games)

- No research questions, no hypotheses (apart from the Friedman null), and no list of contributions in the intro; contributions appear only in the conclusion [P52].
- No numeric means, SDs, CIs, medians or results tables; the only numbers in the text are R2 values, one p-value and percentages.
- No test statistic, degrees of freedom, effect size, post-hoc comparisons or assumption checks. There is no statistical test for OnLive QoE or for either performance measure, and regression slopes and intercepts are never reported.
- No separate Discussion, Limitations or Threats to Validity section: the interpretation ends IV-C and future work ends the conclusion.
- No mention of IRB/ethics approval, informed consent or debriefing.
- No exclusions, outliers, missing data or data cleaning reported.
- No wording of the subjective questions; it is left to the technical reports [10], [11].
- No analysis by experience, gender or other subgroup, and no check for order or learning effects, even though the OnLive study used one fixed order.
- No "In this paper, we", no "we propose", no rhetorical questions, and no bullet lists in the body (only inline "1) ... 2) ..." lists).
- No ownership of earlier work: the source of the game-class curves (likely the authors' own earlier work) is cited impersonally ("Previous work has found ... [5]").
- No network or system measurements of the cloud services themselves (bitrate, frame rate, end-to-end delay) beyond baseline latency.

### C-Conf-2015_twitch-tv (claypool_first)
Measurement-based Analysis of the Video Characteristics of Twitch.tv (C-Conf-2015_twitch-tv)

- No research questions or hypotheses; no list labeled "contributions" (it uses "in several ways:" with "1) 2) 3)").
- No inferential statistics: no p-values, tests, CIs, SDs, error bars, distribution fits or correlation coefficients.
- No sample sizes: the numbers of crawls, VoDs and analyzer samples are never given.
- No tables, equations, screenshots or crawler architecture diagram.
- No subsections; no separate Discussion, Limitations, Threats to Validity or Acknowledgments section.
- No limitation sentences (top-10 sampling bias, 23 days vs "one month", only 2 times of day, unnamed "representative" days).
- No numbers in the abstract; no Index Terms/keywords line.
- Figures are never cited in parentheses ("(Figure 1)") and never as "Fig." in prose; they are always the sentence subject.
- No em dashes in prose, no first-person singular, no rhetorical questions, no "significant".
- No data or code release statement, no description of how the third-party analyzer computes its values, and no validation of the crawler.
- No colon in the title (pattern: "{Method}-based Analysis of the {Aspect} of {System}").

### C-Conf-2016_delay-action-ism (claypool_first)
On Models for Game Input with Delay - Moving Target Selection with a Mouse (C-Conf-2016_delay-action-ism)

- No stated research questions, hypotheses or bulleted contribution list; no "In this paper, we" (contributions are prose: "We design and implement ...", "Lastly, we derive ...").
- No ANOVA, t-tests, post-hoc comparisons, effect sizes, degrees of freedom or SDs; inference is one regression fit and one correlation, plus untested "significant(ly)".
- No numeric results tables; results live only in figures and their walkthrough paragraphs (the tables hold design values and standardization constants).
- No standardized questionnaire (no GEQ, NASA-TLX, etc.) and no open-ended comments; a single 1-5 responsiveness item.
- No exclusions, outlier handling, normality checks, power analysis or justification of N; no counterbalancing beyond a random shuffle.
- No "Limitations" or "Threats to validity" heading and no separate Future Work section (limits sit in the Discussion, future work in the last Conclusion paragraph).
- No figures in Related Work (equations instead); no bullet lists anywhere (inline "1) ... 2) ..." enumerations instead).
- No "we [N]" or "our prior work" self-citation: the authors' own frameworks are cited impersonally ("Previous work has found ... [6]", "A previous study [7]").

### C-Conf-2018_bbr-prime (claypool_first)
BBR’ - An Implementation of Bottleneck Bandwidth and Round-trip Time Congestion Control for ns-3 (C-Conf-2018_bbr-prime)

- Never uses "we" or "I" (0 hits); "our" appears only 3 times ("our design, implementation and evaluation" [P6]; "our BBR’ implementation", "our conclusions" [P8]).
- No research questions, hypotheses or bulleted contribution list.
- No Related Work section: Section 2 is a protocol tutorial. Prior BBR evaluations are not surveyed; only [3] and the authors' own [11] are used as comparison points.
- No statistics: no tests, p-values, CIs, SDs, error bars, repeated runs or seeds; one run per condition.
- No numbered or captioned tables (both tables are inline and uncaptioned); no displayed equations (all formulas are inline).
- No Discussion, threats-to-validity or Limitations section; limitations sit in 4.5 Summary and 7 Future Work.
- No CCS Concepts or Keywords block (only the ACM Reference Format line).
- No bar charts, CDFs, box plots or scatter plots; no participants, QoE or user-facing measures.
- Light proofreading. Figure 11 is never cited (the text says "Figure 10" [P72]). P64 has "PROBE_RTT" where PROBE_BW gain cycling is meant. P46 has "about 14.5 out of 15 seconds" for a 12-second run. The roadmap says "basic wireless" where wired is meant [P8]. Typos: "it’s states" [P44], "throughout graph" [P73], "TCP receive an ACK" [P23]. Do not copy the errors; do match the low-ceremony workshop register.

### C-Conf-2021_csgo-lag-21 (claypool_lab)
Lower is Better? The Effects of Local Latencies on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-lag-21)

- No formal RQs, hypotheses or bulleted contribution list; the purpose rides on "This paper presents ..." sentences in abstract, intro and conclusion.
- No inferential tests on participant-level data: no ANOVA, t-tests, mixed-effects models, post-hoc comparisons, standardized effect sizes or power analysis; every fit uses the 5 condition means.
- No counterbalancing of weapon order (the automatic rifle always comes first) and no check for order, learning or fatigue effects.
- No Discussion section: interpretation lives in "As a take-away" sentences, the Limitations section and the Conclusion.
- No qualitative analysis and no open-ended items; player comments appear once, as an anecdote [P9].
- No threshold or JND estimate, even though the paper notes players "could not really tell the difference".
- No explanatory captions, no "Fig." or "vs." abbreviations, no bar charts, CDFs or significance asterisks.
- No first-person self-citation ("We [N] showed"); the senior author's prior work is "Claypool and Claypool [5] show", "Claypool et al. [8] show".

### C-Conf-2022_game-stream-imc-22 (claypool_lab)
Measurement of Cloud-based Game Streaming System Response to Competing TCP Cubic or TCP BBR Flows (C-Conf-2022_game-stream-imc-22)

- No explicit RQs, hypotheses, or bulleted contribution list; contributions stay in prose ([P6]-[P7]).
- No inferential statistics: no tests, p-values, effect sizes, regressions or model fits; CIs appear only as shading in Fig 2.
- No human participants, MOS or subjective ratings; QoE is argued from "indicators" plus cited models.
- No separate Discussion section; interpretation sits inside Analysis, and Limitations is merged with Future Work.
- No numbers in the abstract; no figure in the Introduction; only one equation (adaptiveness) besides the BDP guideline.
- No bulleted lists: enumeration is inline ("1) ..., 2) ..., and 3) ...") or numbered procedure steps "(1)" to "(11)".
- No first-person singular, rhetorical questions, or "we make the following contributions" phrasing.
- No data/code release statement (only "our technical report [31]").
- Not polished (do not imitate): "rending the game frames", "a phenomena", "time-of-day affects", "are be more varied", heading "Adapativeness", "in in Section 4.2".

### C-Conf-2022_nav-chi-22 (claypool_lab)
The Impact of Latency on Navigation in a First-Person Perspective Game (C-Conf-2022_nav-chi-22)

- No numbered RQs, hypotheses or contribution bullets. The intro (as extracted) has no "This paper..." findings preview: the gap paragraph [P6] goes straight to the roadmap [P7], so findings appear only in the abstract and conclusion.
- No ANOVA, t-tests, mixed models, post-hoc comparisons, degrees of freedom, F/t values or standardized effect sizes; inference is linear regression on 9 condition means, one unified regression and one KS test.
- No raw-data scatter, boxplots or per-participant distributions among result figures; every result plot is means + 95% CI + dashed regression.
- No counterbalancing scheme (only "randomly shuffled"), no power analysis or N justification, no exclusions or outliers reported; reaction time is collected but never analyzed.
- No separate Discussion section; interpretation sits inside the Analysis subsections and Limitations.
- No future work or implications sentence in the Conclusion; it ends on a numeric finding.
- No QoE instrument beyond the single MOS item (no GEQ, NASA-TLX or immersion scales); no local x network interaction analysis (latencies are summed).
- No "I", no rhetorical questions, no bulleted lists (only the inline numbered procedure list [P43]), no "Fig." abbreviation.

### C-Conf-2023_frame-variation-chi-23 (claypool_lab)
The Effects of Frame Rate Variation on Game Player Quality of Experience (C-Conf-2023_frame-variation-chi-23)

- No explicit research questions, hypotheses or contribution bullets; the Intro has only "This paper presents ..." plus a roadmap.
- No in-game performance measure (score, goals, kills, accuracy) is analysed, although the related work stresses performance.
- No inferential test of the variation conditions on QoE (no repeated-measures ANOVA, no mixed model, no post hoc tests across conditions); the evidence is R^2 of linear fits to condition means. No effect sizes, no t-test df, no statistics software named.
- No Latin-square counterbalancing (orders "randomly shuffled") and no order or learning-effect check.
- No exclusions, outliers, attention checks or missing-data handling reported.
- No qualitative data: no open-ended questions, interviews or participant quotes.
- No standardized instruments (GEQ, NASA-TLX, PENS); only single-item MOS and yes/no acceptability.
- No explanatory captions and no (a)/(b) subfigures; paired plots are separate numbered figures.
- No data or code availability statement and no supplementary material.
- No third-level subsections; the only list structures are the (1)-(10) procedure list and inline (1)/(2)/(3) lists.
- No "We [N] showed" self-citation; the lab's own work is cited in the third person ("Claypool and Claypool [7] show").
- No first-person singular; results narrated impersonally ("This section analyzes ...", "From the graph, ...").
- No hypothesis-confirmation vocabulary ("supports H1") and no p-values for regression slopes.
- No final proofreading pass: typos and placeholders survive ("were participants", "begin tied", "drops of precipitously", "F(X, Y)"); copy the structure, not the slips.

### C-Conf-2024_frame-variation-mmsys-24 (claypool_lab)
User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24)

- No numbered research questions, hypotheses or contribution bullets; expectations appear only afterwards, in the Discussion ("It was expected that ...").
- No inferential statistics (no ANOVA, t-tests, p-values, effect sizes or mixed models); regressions are fit to 30 condition means, never to individual ratings.
- No analysis of performance or score, although the games produce scores; QoE is the only DV.
- No per-study N in the text (only Table 4, plus "Over 130 participants" in the conclusion); no exclusion or data-cleaning report; S4 compensation is never stated.
- No threats-to-validity section; ethics are limited to IRB approval and consent forms.
- No equations in the body text; the models live in Tables 6-7 and are cited as "Equation #N".
- No first-person singular, rhetorical questions or emphasis typography; "we" appears mainly for design actions ("we developed", "we used", "We configured").
- Consistency slips: the roadmap omits Section 5 [P6]; the Section 4 roadmap numbers do not match the headings [P53]; "item #6 (analysis)" vs step (7) [P32]; "(using study S4)" vs S3 for [12] [P58, P60]. Typos: "nsights", "preditive", "frem", "Bridgade", "consistentcy", "GHZ". Do NOT imitate these.

### C-Conf-2024_game-load-fdg-24 (claypool_lab)
Waiting to Play - Measuring Game Load Times and their Effects on Player Quality of Experience (C-Conf-2024_game-load-fdg-24)

- No numbered research questions, hypotheses or bulleted contribution list; the "This paper seeks to..." paragraph [P5] carries all of that.
- No inferential tests (ANOVA, t-test, chi-square), p-values or standardized effect sizes; "significant" rests on CI non-overlap or is simply asserted [P84].
- No practice trials, attention checks, participant exclusions, power analysis, or sample-size rationale beyond "large enough" [P78].
- No screenshot of the custom loading application or survey; no per-game QoE table (per-game data only in Figure 5).
- No qualitative data: no open-ended responses or participant quotes.
- No model validation (no hold-out or cross-validation; fit reported on the fitted data), no assumption checks or residual analysis.
- No limitations or future work in the Conclusion; it ends on a numeric hardware finding with no closing summary sentence.
- No first-person singular, no question marks, no bold emphasis in body text; "we" throughout, and run-in headings are the only typographic structure.
- Unpolished consistency (do not copy): 6 vs "7 genres" [P26, P80]; 17-24 vs 18-22 years [P39, P80]; 5 scales vs "9 different game load times" [P30, P83]; 10 vs "9 iterations" [P68, P72]; "about 5% per generation" vs 4%/3% (CPU) and 10%/6% (GPU) [P73, P86]; feedback work cited as "(see Section 3.1)" though it is in 3.2 [P53]; Figure 5 reuses Figure 2's caption; typos "logarithmicly", "degredations", "SDD", "PUGB", "the the".

### C-Conf-2025_reflex-qomex-25 (claypool_lab)
Reflex - An Open-source Tool for Measuring Human Reaction Times (C-Conf-2025_reflex-qomex-25)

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

### C-Jour-2013_dragonfly-projects (claypool_first)
Dragonfly - Strengthening Programming Skills by Building a Game Engine from Scratch (C-Jour-2013_dragonfly-projects)

- No stated RQs, hypotheses or bulleted contribution list; the "goal" sentences and the six course objectives do that job.
- No inferential statistics, SDs, CIs or effect sizes; no number of survey respondents, response rate or per-offering survey breakdown.
- No control or comparison group, pre/post test, IRB/consent statement, compensation or exclusion criteria.
- No limitations or threats-to-validity section; caveats are folded into the "issues" discussion (Section 7) and into single clauses ("While this is a subjective opinion").
- No analysis of free-text survey answers and no student quotes; students are heard only through Likert distributions.
- No code listings, class diagrams or architecture figures, although this is a system-building paper; the architecture is given in bulleted capability lists.
- No numeric bracket citations and no "we [N] showed" self-citation; the authors' own prior work is cited in the third person ("Claypool & Claypool (2005) described").
- No descriptive captions on the survey charts (bare "Figure N.") and no error bars.
- No discussion of grader bias, although the instructor-authors graded the students whose grades are the evidence.

### C-Jour-2020_delay-motion-tomm (claypool_first)
The Impact of Motion and Delay on Selecting Game Targets with a Mouse (C-Jour-2020_delay-motion-tomm)

- No numbered RQs or hypotheses, and no bullet list of contributions; contributions are told as prose in P7-P9.
- No QoE or subjective measure in the study, even though the abstract opens with "quality of experience (e.g., the game is less fun)".
- No test statistics in the prose: no F(df1, df2), no p values in the text, no effect sizes, post-hoc tests, mixed models or assumption checks; no SDs or numeric CIs.
- No curve fitted to the paper's own Sec. 4 data (the trend is called "linear" by eye); R2 appears only for the cross-study Fig. 9.
- No Limitations or Threats-to-Validity section; limitations show up as future work (P113-P118).
- No pilot study, power analysis or participant exclusions; no participant comments or other qualitative data.
- No meta-analytic statistics in the comparison; claims across studies rest on looking at the graphs.
- No first-person singular, no rhetorical questions, no claims to be "first" (it says "a novel finding" / "a novel approach" instead).
