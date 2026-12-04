# Anatomy section 6 (notable absences), tokey papers

### C-Jour-2026_fps-500-tomm-26 (tokey_first)
Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26)

- No numbered RQs, hypotheses or contribution bullets. The Introduction never previews numeric findings; they appear only in the Abstract and Conclusion.
- No ANOVA, mixed-effects or repeated-measures model, normality check, power analysis or curve fit of a DV vs frame rate. The only tests are Welch's t-tests on adjacent pairs.
- No inline test strings such as "t(df) = x, p = y", no verbal effect-size labels, and no numeric CI bounds.
- No separate Discussion or Future Work section: Section 5, "Comparison with Other Work", plays the role of a discussion, and future work closes the Conclusion.
- No participant quotes, open-ended feedback or multi-item questionnaires (there is only the one smoothness item). No exclusions are reported.
- No "novel", "first" or "to the best of our knowledge". No first-person singular. Only one rhetorical question (in 5.4).
- No "We [N] showed" self-citation: own prior work ([16], [17], [19]) is cited in the passive or as "an earlier version of this analysis", and Claypool's work as "Claypool and Claypool [2]".
- No display equations; the only formulas are inline: "score = hits × (hits / shots taken)" and "FT/2".
- Fig. 5 has no sub-captions; captions name the panels "(left)" / "(right)" instead.

### T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s- (tokey_first)
Demonstration of Network Latency and the Peeker's Advantage in First-person Shooter Games (T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s-)

- No abstract, CCS concepts or keywords; [P4] is the only summary.
- No related-work section. Only 4 references, and never "X et al. [N] found" or "We [N] showed".
- No RQs, hypotheses, contribution bullets or roadmap paragraph ("The rest of this paper is organized ...").
- Never "this paper" or "we present": self-reference is "This demonstration" or "Our demonstration". "We" occurs only twice ([P6] "We extended", "We designed").
- No inferential statistics, p-values, effect sizes, SD/SE or the word "significant".
- No data charts (bar, line, CDF, box); results are a single shaded table.
- No participant demographics, recruitment, compensation, consent/IRB, hardware (monitor, refresh rate, mouse), session length, practice rounds, questionnaire or QoE items.
- No limitations, threats to validity, future work or acknowledgments.
- No demo logistics (booth space, number of PCs, time per visitor), despite being a demo paper.
- No subsections, bold run-in headings, bullet lists or equations in the body.
- Source slips that must NOT be imitated:
  - "lets participant experience" [P4]
  - "wherein when a player’s client must relay" [P1]
  - "one-shot-kill" used as a verb [P7]
  - "Values and shading indicates" (Table 1 caption)
  - the inverted colour legend [P11]
  - the placeholder DOI "XXXXXXX.XXXXXXX"

### T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho (tokey_first)
Effects of Adaptive Time Delay on First Person Shooter Games (T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho)

- No numbered RQs or hypotheses, even though predictions are made with "should" [P3, P10, P28].
- No contribution bullet list and no "rest of this paper" roadmap; the intro ends on the headline finding [P4].
- No standalone related-work survey. Two QoE studies get one sentence each [P5], and time-delay work is only a citation cluster [P8]. Nothing is cited after Section 2, not even the "prior work" in "consistent with expectations and prior work" [P-F5].
- No objective performance analysis (score, kills, deaths, accuracy), although the HUD shows these (Fig 4) and [P28] speaks of "player performance".
- Never reports how much latency adaptive time delay actually added, or how often it was triggered, although [P29] compares against "the average adaptive value".
- No implementation detail on how latency is injected or how quickly adaptation switches. "Added gradually" appears only as ongoing work [P32].
- No ANOVA, regression or mixed model; no effect sizes, df, multiple-comparison correction or normality check. The t-tests are unpaired despite the within-subjects design, and they pool all latency levels.
- No per-latency statistical comparison; latency effects are read off Fig 5 only.
- No participant compensation, total session length, exclusions or outlier handling. Counterbalancing is a random shuffle, not a Latin square.
- No free-text or qualitative feedback.
- No limitation about the sample (young; 36 of 38 male; recruited from university lists). The limitations cover the testbed only [P30].
- No separate Future Work section. Future work appears in [P29] and [P31]-[P32] as "our current, ongoing work".
- No equations, pseudocode or architecture diagram. No subfigure letters; the Fig 3 panels are "on the left" and "on the right".
- No plot titles, grid lines or annotations inside plots. The abstract has no number other than N and no p-values.

### T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag (tokey_first)
Effects of Network Latency on the Peekers Advantage in First-person Shooter Games (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

- No numbered RQs, hypotheses, or contribution bullets. The contribution is a single "Our paper seeks to address this by ..." sentence [P6].
- No subjective or QoE measures (no questionnaire, Likert scale or MOS), although Section 2.1 cites QoE results; every DV is logged performance.
- No inferential test on the 3x3 latency matrix (Table 2 is descriptive with ±95% CI). No factorial or interaction ANOVA, no post-hoc pairwise tests after the distance ANOVA, no regression or mixed-effects models, no assumption checks.
- No bar charts, line charts, box plots, CDFs or fitted curves. Every data figure shows mean markers with 95% CI whiskers.
- No interpretation in captions (except Table 2's color legend); findings sit in body text.
- The collected skill data (hours, rank, reaction time) is never used as a covariate or grouping factor. No exclusions, dropouts or outlier handling reported; no gender data.
- No separate Future Work section: the roadmap places it in Section 6, but it appears only in the last paragraph of the Conclusion.
- No "we" in the abstract, and no statistics in it. No related-work comparison table. No closing synthesis paragraph after 2.3 (it ends on a cited study [P26]).
- No discussion subsections, design guidelines or recommendation lists. The single implication is prose [P67].

### T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St (tokey_first)
Last Stand - A First Person Shooter Game for User Studies on the Effects of Network Delay on Players (T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St)

- No abstract and no "1 Introduction" heading in the extracted text (it starts under "Front"). Verify in the PDF.
- No RQs, no hypotheses, no bulleted contribution list.
- No "In this paper" sentence and no "The rest of this paper is organized as follows" paragraph. The only roadmap is the "This section describes ..." line that opens Section 2.
- No Related Work section. All 5 numbered citations are in P1, and none appear after it.
- No author names in citations ("X et al. [N]") and no self-citation wording ("We [N] showed"). The authors' own time-delay study is mentioned without any citation [P6].
- No inferential statistics, p-values, effect sizes, or "significant", and no numbers in the results prose.
- No demographics, recruitment, compensation, IRB/consent, session length, or hardware/network specs.
- No tables, and no game screenshot or architecture diagram despite being a game demo paper. The demo video (in a footnote) carries all the visuals.
- No Discussion, Limitations, Future Work, or Acknowledgments sections. The Summary is two sentences.
- No unit on Figure 1's x-axis label.
- No final copy-edit: typos survive ("rquirements" [P5], "An framework" [P4], "researchers from learn from" [P2], "the defaults inquires" [P5]). Do not imitate these.

### T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc (tokey_first)
Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc)

- No hypotheses and no contributions list; "R1"/"R2" appear once [P9] and are never named again when answered.
- No named tests, p-values, test statistics, degrees of freedom, effect sizes, numeric CI bounds, or models (ANOVA, regression, mixed effects).
- The subjective fairness ratings (Yes/No; -5 to 5) and the acceptability question are collected but never reported; fairness is judged from score only.
- No rating distributions (box/violin) or per-participant data; only means with CIs plus one CDF.
- No equations, pseudocode or algorithm box for the proposed technique; the mechanism is described in prose plus Figures 4-5.
- No session length, compensation amounts, exclusion criteria, power analysis, or counterbalancing scheme beyond "randomization".
- No acronym for the technique, no "novel"/first-ever claims, no first-person singular, no contractions, no rhetorical questions, no em dashes (spaced en dashes instead: "Zombiefield – a single player FPS game ... –").
- No "Threats to Validity" heading and no standalone Future Work section: Limitations is its own numbered section; future work is spread across Discussion, Limitations and Conclusion.
- No experiment against time warp (scoped out in [P17]); proctor-as-opponent sessions [P67] are never discussed as a confound.
- Only one footnote (asset credit, "The FPS Animation Framework1" [P46]); no URLs in the body text.

### T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual (tokey_first)
Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)

- No numbered research questions, hypotheses or contribution bullets; the intro never previews results (findings appear only in the abstract and from §4 on).
- The "task difficulty rubric" mentioned in [P5] is never shown or defined.
- No ethics/IRB statement, recruitment channel, compensation, session length, age or gender.
- No exclusion criteria, data cleaning or missing-data handling; the ANOVA degrees of freedom are never explained.
- No post-hoc pairwise tests, although it makes pairwise claims ("small frametime spikes (e.g., 75 ms) do not significantly impact success rates" [P44]); no effect sizes; no task × spike interaction test; no repeated-measures or mixed-effects model; no assumption checks.
- No mean success rates or QoE values in the text: the numbers appear only in figures and tables.
- Points that break the trend are left unexplained (in Fig 5, Large Gap rises at 75 ms before falling).
- Demographics (experience, reaction time) are never used as covariates or for subgroups.
- No citations in Discussion, Limitations or Conclusion; results are not compared with prior work.
- No bar charts, box plots, CDFs, heatmaps, legends or grid lines; no system-architecture diagram.
- No separate Future Work section (it is part of the Conclusion); no first-person singular; no rhetorical questions.
- No limitation about sample size or how similar the participants were; no mention of order, fatigue or learning effects.

### T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte (tokey_first)
Impact of Graphical Fidelity and Frame-Time Stutter in a First-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

- No numbered research questions, no hypotheses, no contributions bullet list.
- No ANOVA, mixed model or interaction test for the 8 x 3 within design. "Interplay" is judged only by eye from the curves.
- No tests on intermediate levels. Only extreme contrasts are tested (Spike vs. No Spike, AllOff vs. AllOn, 0 vs 675 ms). No normality checks and no stated reason for choosing paired t-tests.
- No citations in Results, Discussion, Limitation or Conclusion. Discussion never compares its numbers with prior work.
- Figure 1 is never referenced in the body text.
- No bar charts, boxplots, CDFs, scatter plots or fitted curves. Every results chart is a small-multiple line plot with CIs. No QoE model.
- Not reported: round duration, gender breakdown in the text, any participant exclusion, qualitative or free-text comments.
- No separate Future Work section (one paragraph closes the Conclusion). No equations or pseudo-code.
- Footnotes are used only for tool URLs (Navmesh, Slottr, Human Benchmark).
- No first-person singular, no rhetorical questions, no significance stars.

### T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada (tokey_first)
Improving Player Experience and Fairness Using adaptive Time-Delay on First-Person Shooters (T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada)

- No abstract in the extracted text (P1 is a TOC dot leader); the Conclusion [P195-P198] carries the abstract-like summary.
- No inferential statistics: no p-values, test statistics, ANOVA/t-tests, regressions, effect sizes; claims rest on mean/95% CI plots and one CDF.
- No numbered RQs and no bulleted contributions list; hypotheses are never revisited or marked supported/refuted in Results.
- The Yes/No items ("Was this experience acceptable?", "Was the round fair?") are collected but never analyzed; Zombiefield performance logs are never reported.
- No round-order randomization, Latin square, power analysis or pilot is described (only the Player 1/Player 2 swap).
- No curve or model fits (no QoE-vs-latency regression), no per-skill or per-participant breakdowns.
- No (a)/(b) subfigure letters ("(left)"/"(right)" instead), no equations, pseudocode, footnotes, or data/code availability statement.
- No separate Discussion chapter: interpretation sits beside each figure; 4.6 Summary and 4.7 Limitations close the Results chapter.
- Cross-references unchecked: Fig 8 cited as "Figure 6" [P144], "identical to Figure 22 (left)" [P190] (no left panel), "Zandar" in captions vs "Zander" in text, heading "3.2.15".

### T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players- (tokey_first)
Pushing the Limits - Frame Rate Benefits to Players for up to 500 Hz in First Person Shooter Games (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)

- No numbered RQs or hypotheses, no bulleted contributions list; the Introduction does not preview any result.
- No inferential statistics: no ANOVA, t-tests, regression on frame rate, p-values, effect sizes or power/sample-size justification.
- No exclusions, outlier handling or data-cleaning account; no per-participant spread plots (box plots, CDFs, histograms).
- No standardized instruments (no GEQ, NASA-TLX or ITU MOS wording); one 5-point smoothness item only.
- No log-scaled frame-rate axis; no fitted curve of QoE or score vs frame rate (the only fits are the linear ones in Fig 6).
- No figure in the Introduction or Related Work; no teaser, architecture diagram or procedure diagram.
- No related-work table; no numbered subsections in Related Work (bold run-in labels instead).
- No "I", and no "we previously showed": the lab's prior work is cited in third person.
- No accuracy figure (dropped "due to space constraints"); the skill finding in [P45] has no figure and no numbers.
- No per-level means given as numbers in the text (e.g., the mean QoE at 500 f/s); only curve shapes and threshold f/s values.
- No display equations (only inline "FT/2"); no discussion of learning or fatigue effects beyond the Latin square.

### T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies- (tokey_first)
Lead Rush - A First-Person Shooter for User Studies and Understanding Effects of Frame Time Spikes (T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies-)

- No Related Work section: prior work is about 5 sentences inside the Introduction [P2-P3].
- No research questions, hypotheses or bulleted list of contributions.
- No inferential statistics (no ANOVA, regression, p-values or effect sizes) and never the word "significant(ly)".
- No numbers in the text for results: no means, CIs, percentages or differences. Every result is a trend read off Fig. 2 or Fig. 3.
- No Discussion, Limitations or threats-to-validity text; the Conclusion follows the results directly.
- No participant demographics, recruitment, compensation, ethics/IRB approval or exclusion criteria.
- No QoE question wording, round length or condition schedule; these are left to [11] and the repo.
- No check of the system itself (measured frame rate, spike accuracy, overhead), despite the "1500+ Hz" claim.
- No architecture diagram, pseudocode, code listing or equations; the only system figure is a screenshot.
- No citations by author name ("X et al. [N] found") and no "we previously showed"; the authors' own studies are cited by number like any other source [P24, P32].
- No "fps" or "f/s" for frame rate, and no em dashes without spaces (asides use a spaced " – ").
- Almost no first person: "we" twice ([P25], [P28]) and "our" once ([P6]); never "I".
- No acknowledgments in the extracted text, and only one footnote ("Unity Navmesh1" [P12]).
- Do NOT copy these surface errors: "greather", "users studies", "customize-able" [P32], "Before used in an experiment" [P21], and the three names for one DV.

### T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet (tokey_first)
Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet)

- No inferential statistics: no ANOVA, t-test, p-value, effect size, post-hoc test or "statistically significant"; every comparison comes from mean ±95% CI plots and R2 values.
- No numbered RQs, hypotheses or bulleted contribution list; never says "to the best of our knowledge", "novel" or "first".
- No exclusions, outlier handling, data cleaning, power analysis or justification of N = 38.
- Demographics, skill ratings and reaction times are collected but never used as covariates or for subgroups.
- Round length is never given in Methodology (only "about 20 short game rounds" [P4] and "20 one-minute rounds" [P50]).
- Only one non-data figure (the game screenshot): no apparatus photo, no procedure timeline, no harness architecture diagram.
- No overlay of the fitted sigmoid on Fig. 5; no CIs on model parameters; models are fit to condition means, not to individual ratings.
- No qualitative or free-text player feedback.
- No "our previous work" or "we [N]": the authors' own papers are cited in third person ("Tokey et al. [9]", "Xu and Claypool [8]").
- No subsections in Discussion; no closing summary paragraph in Analysis; no acknowledgments in the extraction.
- No bold or italic emphasis in running prose; lists are inline "1) ..." except the two questionnaire bullets.
- Not fully copy-edited ("playing two practice during which", "225 ms was and in-between", "the the others", "may FPS games", "is used navigation", "indicated players felt"). Imitators should not copy these slips.
