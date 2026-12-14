# Module 04: Figures and tables

Purpose: decide which figures and tables a paper needs, pick the chart for each data shape, draw it in the student's (default) or the advisor's look with clayplot, place it, caption it, and write the sentences that introduce and read it.
Basis: float-by-float anatomies of 27 papers (12 student, 15 advisor), corpus counts (R4 A6), Claypool's own graph and table rules (R4 A1-A4), and the lead's contact-sheet measurements of the plotted look.
Not here: test choice and CI computation (Module 03), section order and budgets (Module 05), sentence style and number format (Module 06), phrase lists (Module 07, section "Introducing and reading figures and tables"), LaTeX class options (Module 09).

## Contents

1. Quick rules
2. Evidence base and paper ids
3. Decision table: data shape to chart
4. Figure plan of a paper
5. Placement, width and print size
6. The student look
7. The advisor look
8. Chart recipes with clayplot
9. Diagrams, screenshots, photos and listings
10. Captions
11. How the text introduces and reads a figure
12. Tables
13. Claypool's graph rules and checklist
14. Accessibility and color
15. Corpus defects not to copy
16. Pre-submission figure and table checklist

---

## 1. Quick rules

Each rule is detailed later; the section number is in brackets.

- Q1. Plot only data from the study's own files. Never invent, smooth or "illustrate" data points. A screenshot or photo the agent cannot capture becomes a placeholder box with a TODO [9].
- Q2. A plotted mean carries a 95% confidence interval as capped error bars, and the text names it once per figure ("shown with a 95% confidence interval") [6, 11]. Exempt: points that are single participants, and the binned means of a scatter (R8); there the caption says what one point is ("Each point is one participant." "Each point is the mean of one tenth of the rounds, ordered by score.").
- Q3. Numeric independent variable (latency, frame rate, spike magnitude): points at the tested levels joined by lines, IV on the x-axis, DV on the y-axis [3].
- Q4. Fixed y range: 0-100 for percent, 0-1 for fractions, 1-5 for QoE and other 1-5 ratings, 0 upward for counts, times and scores (below 0 only if scores can be negative) [6]. Keep the fixed range even when the effect looks small on it (a 10-point accuracy drop on 0-100): that is the student's habit, and the text gives the size in numbers. Do not zoom the axis to make an effect look larger.
- Q5. One y-axis per graph. Never two different measures on two y-axes [13].
- Q6. Every axis label names the measure and its unit or scale: "Spike Magnitude (ms)", "Success Rate (%)", "QoE" [6].
- Q7. No title inside a plot; the caption is the title. Panel titles are allowed only in small multiples [6].
- Q8. Caption = sentence-case noun-phrase fragment with a final period: "{DV} versus {IV}." Student: add "Mean with 95% confidence interval." to every data figure [10].
- Q9. Cite every float in the text at least once, before it appears, as "Figure~\ref{..}" or "Table~\ref{..}" spelled out. Never "Fig." in the body, never a typed number [11].
- Q10. The first citation is a sentence with the figure as subject ("Figure 4 shows ..."), then an axes sentence, a data sentence and a message sentence with numbers [11].
- Q11. Two or more series: a legend and a distinct color AND marker per series. One series: no legend [6, 13].
- Q12. At most 4 series per panel (student; advisor up to 6). More levels go into small multiples [3].
- Q13. Tables: booktabs (three horizontal rules), no vertical lines, caption above, units in the header, cells "mean (SD)" with equal decimals per column [12].
- Q14. One name per measure across axis label, legend, caption and text [15].
- Q15. Draw every plot with clayplot, cp.use_style("student") unless the advisor is first author, so all figures in a paper share one look [8].

---

## 2. Evidence base and paper ids

Counts in this module come from:
- The anatomies of 27 deep-read papers: 12 student first-author papers (107 figures, 31 tables) and 15 advisor papers (8 Claypool first-author, 7 lab papers he edited; 50 tables, 142 figures and listings).
- Corpus measurements over 286 documents (R4 A6): floats per paper, caption length, final periods, verbs after "Figure N", per-10k-word rates of figure vocabulary.
- Claypool's one-pagers "Good Graphs and Charts" (graphs.html v1.2), the graph checklist (graph-checklist.html v1.1, after Jain 1991, Box 10.1), "Tables" (tables.html v1.1), and his course pages (IMGD 2905, CS 529, CS 533).
- The lead's contact-sheet measurements of the plotted look (student 2024-2026, advisor 2009-2025).

Student paper ids used in this module:

| short id | corpus id | venue and length (pages inferred) | floats |
|---|---|---|---|
| TOMM26 | C-Jour-2026_fps-500-tomm-26 | ACM TOMM journal, about 20 pp | 13 F, 3 T |
| I3D26 | T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte | i3D 2026, journal format, about 14 pp | 10 F, 5 T |
| ATD26 | T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc | FDG 2026 full, about 10 pp | 16 F, 2 T |
| PLAT26 | T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual | FDG 2026 full, about 9 pp | 8 F, 6 T |
| TM25 | T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet | QoMEX 2025 (IEEE), about 6 pp | 6 F, 5 T |
| LR25 | T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies- | QoMEX 2025 game paper, about 4 pp | 3 F, 1 T |
| NOSS25 | T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players- | NOSSDAV 2025, about 6 pp | 7 F, 1 T |
| PEEK24 | T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag | FDG 2024 full, about 9 pp | 9 F, 2 T |
| ATD24 | T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho | FDG 2024 short, about 5 pp | 7 F, 1 T |
| DEMO24 | T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s- | FDG 2024 demo, 2 pp | 3 F, 1 T |
| LS24 | T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St | FDG 2024 demo, 2 pp | 1 F, 0 T |
| THESIS | T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada | MS thesis | 24 F, 4 T |

Advisor papers are cited by corpus id (for example C-Conf-2016_delay-action-ism).

Counts for the 12 student papers:
- game screenshot or in-engine render: 11 (all but LS24)
- 1-4 concept diagrams in Sections 1-2: 6 (TOMM26, DEMO24, ATD24, PEEK24, ATD26, THESIS)
- demographics table 8; configuration table 6; system specification table 3; statistics or model table 4
- manipulation check (measured latency plot, expected-vs-measured or frame-rate table): 5 (TOMM26, NOSS25, PLAT26, TM25, I3D26)
- means with capped 95% CI error bars: 11 of the 11 papers with data plots
- left/right two-panel plots 4; small multiples (same measure, one panel per task or study) 4; CDFs 3; fraction acceptable versus QoE 3; scatter with fit and R² 2; comparison with prior work 2; difference plot 1 (ATD26); dual y-axis 1 (LS24)
- conclusion, limitations and future work sections: no floats in any of the 12

Floats per paper over the whole corpus (R4 A6): student mean 7.1 figures and 1.5 tables (median 7 figures); Claypool first-author 2015+ mean 8.5 figures and 2.0 tables (median 9); other HCI authors 11.4 figures and 0.6 tables.

---

## 3. Decision table: data shape to chart

Find the row for the data, use the chart and settings, then the clayplot recipe in Section 8. "Seen in" gives the papers that use it.

| data shape | chart | settings | clayplot (Section 8) | seen in |
|---|---|---|---|---|
| numeric IV (tested levels) x one continuous DV | line with markers, mean with 95% CI | x ticks at the levels; one series; no legend | line_ci + labels (R1) | 11 of 12 student papers; advisor 2016+ |
| numeric IV x DV, second factor with 2-4 levels | multi-series lines | color + marker per level; framed legend; shared 0 ms baseline point | line_ci(by=) (R2) | TM25, LR25, ATD24, ATD26, THESIS |
| numeric IV x DV, factor with 5-8 levels (task, setting, study) | small multiples, one panel per level | shared axes, panel titles, panel tint per category | small_multiples (R4) | PLAT26 (2x4), I3D26 (2x4), ATD26 (3 panels) |
| two crossed factors, both of interest | two small-multiple figures, one per grouping | A: DV vs factor 1, one panel per level of factor 2; B: swapped | small_multiples twice (R5) | I3D26 Figs 3/4; C-Conf-2016_delay-action-ism Figs 4/5 |
| same DV against two scales of one IV (frame rate and frame time) | left/right pair | shared y; left frame rate, right frame time | new(1, 2, sharey=True) + line_ci twice (R3) | TOMM26, NOSS25 |
| several DVs for the same conditions | panels (a)-(d), one DV each, as LaTeX subfigures | subcaption per panel, a noun phrase ending in a period ("(a) Score." "(b) Accuracy."); the text cites "Figure~3a", never "left" or "right" | new(nrows, ncols) + line_ci per panel, one PDF per panel | PEEK24 Fig 9, TOMM26 Fig 9 |
| ordered categories (skill low/medium/high; settings ordered by fidelity) | points with CI joined by lines | integer x positions, category tick labels | line_ci on an index column (R5) | TOMM26 Fig 9, I3D26 Fig 4 |
| unordered categories (game, algorithm, hardware) | bars from zero with CI, or points without lines | advisor sorts bars high to low; never join with lines | grouped_bars, or errorbar(linestyle="none") (R9) | C-Conf-2024_game-load-fdg-24 Figs 7-11; ATD26 Fig 14 |
| categories x 2 conditions (no spikes / with spikes) | grouped bars | navy + green, second series hatched | grouped_bars (R9) | student contact sheets |
| distribution of a DV per condition | empirical CDF, step lines | one line per condition; y "CDF" 0-1 | cdf (R7) | ATD24, ATD26, THESIS; C-Jour-2020_delay-motion-tomm |
| heavy-tailed distribution over several decades | CCDF on log-log axes | the one accepted log scale (G5) | cdf + log axes | C-Conf-2015_twitch-tv Fig 2 |
| distribution across people or studies (reaction time, hours played) | boxplot with the mean marked | N under each tick | ax.boxplot (R11) | C-Conf-2021_csgo-lag-21, C-Conf-2025_reflex-qomex-25 |
| frequency of categories or numeric bins | histogram, no gaps between numeric bins | y = fraction | ax.bar(width=1.0) | C-Conf-2015_twitch-tv Fig 3 |
| responses to one Likert item | percent per scale point, salmon bars, end labels | Advisor only | likert_bars (R10) | C-Jour-2013_dragonfly-projects |
| ratings of several questionnaire items vs IV | small multiples, item text inside each panel | y 1-5 | small_multiples (R4) | C-Conf-2021_csgo-lag-21 Fig 11 |
| two continuous measures | scatter (one point per user, or 10 binned means) + least-squares line + R² | R² in legend or text box | fit_line (R8) | TOMM26, NOSS25; C-Conf-2021_csgo-lag-21 Figs 18-19 |
| a model coefficient per level (slope per frame rate) | line of the coefficient vs IV with a zero line | dotted zero reference | plot + axhline (R13) | NOSS25 Fig 7, TOMM26 Fig 11 |
| acceptability vs QoE | fraction acceptable per 0.5 QoE bin, black points, dotted line, 95% CI | y 0-1; optional dashed threshold lines | summarize + errorbar + threshold_line (R6) | ATD24, PLAT26, TM25 |
| acceptability vs IV | mapped acceptability (0-1) vs IV, one series per condition | same layout as the QoE figure | line_ci(by=) (R2) | TM25 Fig 6 |
| technique A minus technique B vs IV | difference plot with 95% CI and a zero line | one series per study | line_ci on per-participant differences (R13) | ATD26 Figs 15-16 |
| signal over time (bitrate, frame time) | line without markers; shaded 95% CI band if averaged over runs | labeled dashed lines for events | plot + fill_between (R12) | C-Conf-2022_game-stream-imc-22 Fig 2; C-Conf-2023_frame-variation-chi-23 Figs 3-5 |
| one value per cell of a 2-factor grid (latency x latency) | shaded table with numbers, or heatmap with numbers in cells | color key stated in the caption | table (Section 12) or imshow | PEEK24 Table 2; C-Conf-2022_game-stream-imc-22 Fig 3 |
| own results vs prior studies | one panel per prior study, prior red, own blue, % change from the lowest common level | subcaption "(a) {Author}–{Game}." | panels + subcaption (R14) | TOMM26 Figs 12-13 |
| fitted models for classes of games | curves labeled directly, gray tolerance band, own data overlaid | Advisor only | manual (R15) | C-Conf-2014_cloud-games Fig 8; C-Conf-2016_delay-action-ism Fig 9 |
| demographics | table, one row per study | never a chart (student) | Section 12 | 8 of 12 student papers |
| factors and levels, rounds, hardware, test statistics, model coefficients | table | | Section 12 | |

Never draw: pie charts (G8); 3D charts (inferred, Jain); two measures on two y-axes (LS24 did it once in a demo, Claypool: "Single y-axis"); log axes for data inside one decade (G5); lines across unordered categories (Claypool: "Don't connect categorical data with lines"); bars of 1-5 ratings on an axis that does not start at 0 (Jain's "broken scales in column charts"; use points instead).

Series limits: Student at most 4 series plus a shared baseline per panel (TM25: No Spike + 3 actions). Advisor up to 5-6 (C-Conf-2010_precision-deadline-mmsys Fig 13: 5 tank sizes; Jain's cap of about six curves). Beyond that, split into small multiples.

---

## 4. Figure plan of a paper

### 4.1 Budget by paper type

| paper type | pages | figures | tables | student | advisor |
|---|---|---|---|---|---|
| demo | 2 | 1-3 | 0-1 | LS24 (1 F), DEMO24 (3 F, 1 T) | |
| game or tool paper | 4 | 2-3 | 0-1 | LR25 (3 F, 1 T) | C-Conf-2025_reflex-qomex-25 (2 F, 1 listing) |
| short user study | 5-6 | 6-7 | 1-5 | ATD24, NOSS25, TM25 | |
| full user study | 8-11 | 8-17 | 2-7 | PEEK24, PLAT26, ATD26 | C-Conf-2016_delay-action-ism (10 F, 2 T), C-Conf-2022_nav-chi-22 (10 F, 4 T), C-Conf-2023_frame-variation-chi-23 (17 F, 4 T), C-Conf-2021_csgo-lag-21 (19 F, 7 T) |
| journal or journal extension | 14-25 | 10-13 | 3-5 | I3D26, TOMM26 | C-Jour-2020_delay-motion-tomm (12 F, 4 T) |
| thesis | 60+ | 20-25 | 4+ | THESIS (24 F, 4 T) | |

Density: about 1.2-2 floats per page in 4-11 page papers, about 1 per page in journals (inferred from the page numbers in the anatomies).
CHI PLAY full paper (single column, under 10,000 words): plan 8-12 figures and 3-5 tables (inferred from TOMM26 and I3D26).
Data figures are about half of all figures: student 41% of captions are screenshots, diagrams or apparatus, advisor about 18% (R4 A6).

### 4.2 Student user-study paper: what goes where, in order

1. Sections 1-2, optional (6 of 12 papers): 1-4 concept diagrams that show the phenomenon before any data. Examples: rendered frames at 60/120/240 Hz (TOMM26 Fig 1), an event timeline of a networked move (DEMO24 Fig 1, PEEK24 Fig 1), unfairness and time delay between two clients (ATD24 Figs 1-3, ATD26 Figs 1-3). Papers without concept diagrams put the screenshot first (NOSS25, LR25, TM25) or use it as a page-1 teaser (I3D26 Fig 1, PLAT26 Fig 1).
2. Game subsection: the game screenshot ("{Game} in-game screenshot."), then a map overview or level layouts when the task depends on space (PEEK24 Fig 5, ATD26 Fig 8, PLAT26 Figs 2-3).
3. Manipulation subsection: a flowchart or diagram of how the IV is applied (ATD26 Fig 4 "Simulating network latency.", THESIS Fig 8).
4. Setup tables: configuration table (factors, levels, rounds, durations) and, when hardware matters, a system table (I3D26 Table 2, TM25 Table II, LR25 Table I).
5. Manipulation check, measured against intended: TOMM26 Fig 4 (latency versus frame rate, measured with NVIDIA Reflex Analyzer), PLAT26 Table 3 (expected vs. measured spike lag), I3D26 Table 3 (frame rate per graphics setting), TM25 Table IV (spike counts per round).
6. First results subsection: demographics table (8 of 12), cited as "Table N summarizes their demographics."
7. One subsection per DV, each with: overall figure (column width), then per-task or per-condition figure (full width), then a statistics table. PLAT26: Fig 4 overall success, Fig 5 success per task, Table 4 R² per task; Fig 6 overall QoE, Table 5, Fig 7 QoE per task. DV order is set in Module 05 (QoE first in 5 of the 8 student papers with both kinds of DV, performance first in 3).
8. After QoE: fraction acceptable versus QoE (3 of 12), optionally with threshold lines (PLAT26 Fig 8) and a mapped-acceptability figure (TM25 Fig 6), plus a table of the numbers behind it (PLAT26 Table 6).
9. Behavior measures (mouse movement, aim-down-sights time) after performance (TOMM26 Figs 8-9, NOSS25 Fig 5).
10. Discussion: mechanism figures (correlation scatter and per-level slopes, NOSS25 Figs 6-7) and comparison with prior work (summary table TOMM26 Table 3, then one panel per prior study, TOMM26 Figs 12-13; THESIS Figs 23-24).
11. Conclusion, limitations, future work: no floats.

Template plan for a full student user study (about 10 floats; inferred from PLAT26, TM25 and NOSS25):

| float | section | content | width |
|---|---|---|---|
| Figure 1 | 1 or 3.1 | concept diagram of the phenomenon, or the game screenshot | column |
| Figure 2 | 3.1 | game screenshot (or level layouts if Figure 1 is the screenshot) | column |
| Table 1 | 3.x | experimental configuration | column |
| Table 2 | 3.x | system specification (only if hardware matters) | column |
| Figure 3 or Table 3 | 3.x | manipulation check, measured vs intended | column |
| Table 4 | 4.1 | participant demographics | column or full (7+ columns) |
| Figure 4 | 4.2 | DV 1 (overall) versus IV, mean with 95% CI | column |
| Figure 5 | 4.2 | DV 1 per task or condition, small multiples | full |
| Figure 6 | 4.3 | DV 2 (overall) versus IV | column |
| Figure 7 | 4.3 | DV 2 per task or condition | full |
| Table 5 | 4.x | test results or model fits for all DVs | column or full |
| Figure 8 | 4.x | fraction acceptable versus QoE (with thresholds) | column |
| Figure 9 | 5 | relationship or prior-work comparison (journal or full paper) | column or full |

### 4.3 Advisor and lab papers: order

Advisor first-author user studies on delay (R4 A6): research-approach diagram, game screenshot, QoE-prompt screenshot, lab photo, base-delay measurement, CDFs by condition, metric versus IV grouped by a second factor, model fits, comparison with prior games, QoE versus delay.
- Example C-Conf-2016_delay-action-ism: Fig 1 research approaches; Fig 2 Puck Hunt screenshot; Table I target speeds and delays; Fig 3 base-delay measurement from 1000 f/s video frames; Figs 4-8 selection time and clicks versus delay, grouped by speed, skill or game; Table II standardization values; Fig 9 model curves for classes of games; Fig 10 QoE versus delay.
- Advisor: performance figures before QoE in 3 of the 4 advisor user studies with both (C-Conf-2016_delay-action-ism, C-Conf-2021_csgo-lag-21, C-Conf-2022_nav-chi-22); QoE first in C-Conf-2014_cloud-games.

Lab user studies 2021-2024: map or screenshot, testbed diagram or photo, latency-values table, demographics table (plus boxplots of hours played and reaction time in C-Conf-2021_csgo-lag-21), one figure per DV with regression lines through the means, regression summary table ("Results Summary", C-Conf-2022_nav-chi-22), model tables.

### 4.4 Measurement, testbed and system papers (advisor)

- Measurement study (C-Conf-2015_twitch-tv): no tables, 5 figures all in the results section, one per measured property: time-of-day line plot, CCDF, histogram, two CDFs.
- Testbed study (C-Conf-2022_game-stream-imc-22): testbed diagram, steady-state bitrate table, parameter table, 2x3 grid of time series, heatmaps, scatter, round-trip-time and frame-rate tables.
- Simulator or system (C-Conf-2018_bbr-prime): state diagram, block diagram, code listings, time series shown next to the published graphs they reproduce, topology diagrams.

### 4.5 Game, tool and demo papers

- Student game paper (LR25): screenshot with a 4-sentence caption naming the HUD elements, system table, then one performance and one QoE plot from a pilot study.
- Student demos: LS24 has one results figure; DEMO24 has a timeline diagram, two screenshot composites and one shaded results table.
- Advisor tool paper (C-Conf-2025_reflex-qomex-25): screenshot triptych (a)-(c) of the UI states, a pseudo-code listing, one boxplot of results from 8 studies.

### 4.6 Journal extension (NOSS25 to TOMM26)

The extension went from 7 figures and 1 table to 13 figures and 3 tables. Added: 2 concept diagrams in the introduction, 1 more DV figure (accuracy), 1 statistics table (Welch's t-tests on adjacent frame rates), 1 behavior-by-skill figure with 3 panels, 1 summary table of prior studies, 2 figures comparing against prior work. Captions grew from one fragment to a fragment plus explanatory sentences, with a takeaway sentence in 3 captions.
Plan an extension as 5-8 extra floats, nearly all in the introduction (concepts) and the discussion (prior-work comparison) (inferred from this one pair).

---

## 5. Placement, width and print size

### 5.1 Position in the source and on the page

- Put each figure or table environment in the .tex file directly after the paragraph that first cites it. Use the float option [t] (inferred; the anatomies show floats at the tops of columns and pages).
- Keep environments in the order of first citation, so numbers follow citation order. Two lab papers cite Figure 2 before Figure 1 (C-Conf-2021_csgo-lag-21, C-Conf-2022_nav-chi-22); do not copy.
- Student: every float sits after its first mention, on the same page or the next (TOMM26, ATD24). A table that LaTeX puts at the top of the column just above its citing paragraph is acceptable (I3D26 Table 2, TM25 Table III, ATD26 Table 1).
- Advisor: figures often land at the top of the next page (C-Conf-2018_bbr-prime). Acceptable.
- Keep same-layout figures together: TOMM26 Figs 6-7 share a page, I3D26 Figs 3-4 are stacked, ATD26 Figs 12-13 sit side by side.
- A float that lands more than one page after its first citation: move its environment earlier or make it smaller.

### 5.2 Width

Two-column formats (ACM sigconf, IEEE conference):
- \columnwidth: single-panel plots, screenshots, diagrams, flowcharts, tables with up to 6 columns.
- \textwidth (figure*, table*): left/right pairs, small multiples, (a)-(e) subfigure sets, screenshot grids, tables with 7 or more columns (NOSS25 Table 1 has 7 columns and is full width; TM25 Table III has 6 and is column width).

Single-column formats (CHI PLAY manuscript, ACM journals):
- Student: data figures at \textwidth, the screenshot narrower (TOMM26: every float full width except the screenshot). A single-panel plot at 0.8\textwidth also works (inferred).

### 5.3 Print size of text in figures

Claypool G7: "the font in the graph should be the same size or just slightly smaller than the reports main text font."
Printed size = font size in the figure x (included width / drawn width). Targets: tick labels 7-9 pt, axis labels 8-10 pt, never above the body size (9 pt in ACM sigconf, 10 pt in IEEE conference; check the class for other formats).
clayplot fonts: student ticks 11 pt, axis labels 13 pt; advisor ticks 11 pt, labels 12 pt; small_multiples ticks 8 pt, labels and panel titles 9 pt.

| target | include as | draw with | printed ticks / labels |
|---|---|---|---|
| column, ACM sigconf (3.33 in) | width=\columnwidth | cp.new(w=5.0, h=3.3) | 7.3 / 8.7 pt |
| column, IEEE conference (3.5 in) | width=\columnwidth | cp.new(w=5.0, h=3.3) | 7.7 / 9.1 pt |
| left/right pair, sigconf full width (7.0 in) | width=\textwidth | cp.new(1, 2, w=10.0, h=3.6) | 7.7 / 9.1 pt |
| 2x4 small multiples, sigconf full width | width=\textwidth | small_multiples(..., panel_w=1.9, panel_h=1.7) | 7.4 / 8.3 pt |
| single-column format, one panel (text width about 5.5 in, check) | width=0.8\textwidth | cp.new() (6.4 x 4.0 in) | 7.6 / 8.9 pt |
| single-column format, left/right pair | width=\textwidth | cp.new(1, 2) (about 7.9 x 4.0 in) | 7.6 / 9.0 pt |
| advisor look, column (sigconf) | width=\columnwidth | cp.new() (5.0 x 3.5 in) | 7.3 / 8.0 pt |

- Get the real widths from the log: \typeout{COL=\the\columnwidth\space TEXT=\the\textwidth} after \begin{document} (72.27 pt = 1 in).
- savefig.bbox "tight" trims margins, so printed text comes out slightly larger than the table says; recheck if a label nears the body size.
- Student practice: the 2026 figures are drawn at 6.4 x 4.8 in with 10 pt fonts and printed at column width, about 5 pt (measured 1152x864 px at 180 dpi). That breaks G7; use the sizes above, which keep the student look (inferred compromise).

### 5.4 File format and names

- cp.save(fig, "figures/<name>") writes <name>.pdf and <name>.png at 300 dpi with TrueType fonts (pdf.fonttype 42, needed by ACM TAPS and IEEE PDF checks). Include the PDF.
- Student 2024-2026 papers embed PNG plots (no figure fonts in the PDFs); advisor 2012-2019 papers embed vector plots with Helvetica (R4 A6). Vector is the default here (inferred).
- Screenshots: PNG at 150 dpi or more at printed size; crop window borders and desktop (inferred).
- Name the file after the label: figures/qoe_vs_spike.pdf with \label{fig:qoe_vs_spike}; tables \label{tab:demographics} (inferred convention; it makes the Section 16 checks greppable).

---

## 6. The student look

Measured on the student's 2024-2026 plots (lead's contact sheets; R4 B5) and encoded in clayplot's STUDENT_RC. Call cp.use_style("student") once per script.

| element | setting | clayplot |
|---|---|---|
| tool and font | matplotlib, DejaVu Sans (the default font), no LaTeX text rendering | STUDENT_RC |
| font sizes | base 12, axis labels 13, ticks 11, legend 11 | STUDENT_RC |
| frame | full box (all four spines, 0.8 pt); ticks outward, bottom and left only | axes.spines.* True |
| grid | none | axes.grid False |
| single series | one series per panel: performance (success rate, score, accuracy) pure blue, QoE pure green, derived curves (fraction acceptable) black | cp.PERF, cp.QOE, cp.DERIVED |
| markers and lines | circle markers (size 5) joined by solid 1.5 pt lines | lines.* |
| error bars | capped (cap 3), 95% CI of the mean across participants | line_ci |
| multi-series order | black o, firebrick s, blue D, green ^, then darkorange v, purple P | cp.SERIES |
| legend | framed (light gray edge, opaque, rounded), inside the axes, location "best" (often lower left) | legend.* |
| x ticks | only at the tested levels (0/75/150/225 ms); linear spacing; rotated when there are more than 8 (NOSS25: 12 rotated) | line_ci(xticks_at_levels=True) |
| y range | fixed: 0-100 for %, 1-5 for QoE with integer ticks, 0-1 for fractions | labels(ylim=...) |
| small multiples | 2x4, shared axes, panel title = short task name, background tint per task category (light green interaction, light blue basic jumps, light purple complex jumps), y label on the left column only, x label on the bottom row only | small_multiples(tint_of=...) |
| threshold lines | dashed vertical lines with rotated labels inside the plot ("Almost always unacceptable"), red on the unacceptable side, green on the acceptable side | threshold_line |
| grouped bars | navy (#2f3e7a) and green (#5cb85c), black 0.6 pt edges, second series hatched "////", CI error bars | grouped_bars |
| titles and in-plot text | no plot title; in-plot text only for threshold labels, R² and panel titles | labels(title=None) |
| axis labels | Title Case, unit in parentheses: "Spike Magnitude (ms)", "Success Rate (%)", "Frame Rate (Frames/s)", "Mouse Movement (Degrees)"; QoE axis "QoE" or "Quality of Experience (QoE)" | labels() |
| legend labels | Title Case ("Fixed Delay", "Adaptive Time Delay"); the prose keeps them lowercase (ATD26) | label strings |
| color per condition | one color per condition for the whole paper (ATD26: blue adaptive, green fixed in Figs 10, 12, 13) | pass the same color every time |

Variants in older student papers, not to copy (each in 1-2 of 12): Excel point charts with gray chart borders and bold axis titles (PEEK24); a dual y-axis with QoE left and score right (LS24); red QoE and brown mouse-movement series (NOSS25, TOMM26); viridis colors per graphics setting (I3D26); a 0-5 QoE axis (LS24); truncated y ranges such as 280-310 ms (PEEK24).

---

## 7. The advisor look

Advisor first-author plots 2009-2020 are gnuplot (Excel once, C-Conf-2009_perspective Fig 6). Lab papers 2021-2025 use matplotlib or MATLAB defaults. cp.use_style("advisor") reproduces the gnuplot look; use it only when the advisor is first author or asks for it.

| element | setting | clayplot |
|---|---|---|
| font | Helvetica (embedded in 95% of 2012-2019 first-author PDFs), Arial fallback; base 11, labels 12, ticks 11, legend 8 | ADVISOR_RC |
| frame and ticks | full box, ticks pointing inward and mirrored on all four sides | xtick.direction "in", xtick.top, ytick.right |
| lines and points | thin lines (1.0 pt) with point markers +, x, *, squares (size 4); line style varies per series (dotted, solid, dashed) | cp.GNU_MARKERS; linestyle per series (R15) |
| colors | gnuplot defaults: 2009-2019 plots show red, green, blue, brown; clayplot uses the gnuplot 5 order (purple, green, light blue, orange, blue, red, black) | cp.GNUPLOT |
| series per plot | 3-5 (C-Conf-2016_delay-action-ism: 3 speeds or 5 delays; C-Conf-2010_precision-deadline-mmsys: 5 tank sizes) | line_ci(by=) |
| legend | unframed, inside the plot (top left or bottom right), lowercase labels ("fast speed", "weekend"), label left of the line sample | ax.legend(frameon=False, markerfirst=False) |
| axis labels | units spelled out in this older look (2009-2019 and the lab's 2022-2023 form): "Delay (milliseconds)", "Select Time (seconds)", "Distance from Target (pixels)"; from 2024 write "Delay (ms)" | labels() |
| x ticks | round numbers (0, 100, ..., 500) with points at the tested levels (G2) | line_ci(xticks_at_levels=False) + set_xticks |
| error bars | 95% CI in 8 of 15 advisor papers, all from 2016 on; 90% CI in C-Conf-2009_perspective, standard error in C-Conf-2014_cloud-games; new papers: 95% CI | line_ci |
| curve labels | model curves labeled inside the plot in matching colors ("Omnipresent (e.g., RTS)"), gray tolerance band (C-Conf-2014_cloud-games Fig 8) | ax.text, ax.axhspan |
| Likert distributions | salmon bars (#FF6666), y "Percent" 0-100, anchors inside the top corners ("very poor", "excellent"), item wording as x label, mean as a blue asterisk (C-Jour-2013_dragonfly-projects) | likert_bars |
| backgrounds | some pre-2015 plots are cream; do not reproduce | white default |
| lab papers 2021-2025 | matplotlib or MATLAB defaults; blue and red series with dashed regression lines through the means (C-Conf-2022_nav-chi-22, C-Conf-2021_csgo-lag-21); orange regression line with R² in the legend (C-Conf-2023_frame-variation-chi-23); green squares and blue circles (C-Conf-2024_game-load-fdg-24) | student style + fit_line |

In advisor style, line_ci ignores color= and takes colors and markers from cp.GNUPLOT and cp.GNU_MARKERS in series order (a single series comes out purple +). To set colors by hand, call ax.errorbar on the cp.summarize output (R15).

---

## 8. Chart recipes with clayplot

clayplot is <skill>/scripts/clayplot.py (<skill> = the lexiclay folder). Functions: use_style, new, ci95, summarize, line_ci, labels, small_multiples, grouped_bars, threshold_line, likert_bars, cdf, fit_line, save.
Data are long format, one row per round with a participant column. line_ci averages each participant first, then computes the t-based 95% CI across participants (unit="participant"). summarize has no unit by default: pass unit="participant" yourself when calling it directly (Module 03 for other units).

Header for every recipe:
```python
import sys; sys.path.insert(0, "<skill>/scripts")
import clayplot as cp
import numpy as np, pandas as pd
df = pd.read_csv("data/rounds.csv")     # participant, spike_ms, task, action, success, score, qoe, acceptable, ...
cp.use_style("student")                 # "advisor" only for an advisor-first-author paper
```
line_ci returns the plotted summary (mean, ci, n per level). Take every number in the text and in tables from that summary (inferred; keeps text and figure in agreement).

R1. One DV versus a numeric IV (PLAT26 Figs 4 and 6)
```python
fig, ax = cp.new(w=5.0, h=3.3)
s = cp.line_ci(ax, df, x="spike_ms", y="success", color=cp.PERF)         # QoE: y="qoe", color=cp.QOE
cp.labels(ax, "Spike Magnitude (ms)", "Success Rate (%)", ylim=(0, 100))  # QoE: "QoE", ylim=(1, 5)
cp.save(fig, "figures/success_vs_spike")
```

R2. Several series sharing a baseline (TM25 Figs 2-4: No Spike black o, Reload firebrick s, Mouse speed blue D, On Target green ^)
```python
acts = ["Reload", "Mouse speed", "On Target"]
base = df[df.spike_ms == 0]                    # control rounds start every line
d = pd.concat([base.assign(action="No Spike")] +
              [pd.concat([base, df[(df.action == a) & (df.spike_ms > 0)]]).assign(action=a) for a in acts])
fig, ax = cp.new(w=5.0, h=3.3)
cp.line_ci(ax, d, x="spike_ms", y="score", by="action", order=["No Spike"] + acts)
cp.labels(ax, "Spike Magnitude (ms)", "Score", ylim=(0, None))
cp.save(fig, "figures/score_vs_spike_action")
```
When CIs overlap, dodge each series by about 1% of the x range (TM25, ATD24 and THESIS nudge points apart):
```python
off = {"No Spike": 0, "Reload": -6, "Mouse speed": 0, "On Target": 6}
d["x_plot"] = d.spike_ms + d.action.map(off)
cp.line_ci(ax, d, x="x_plot", y="score", by="action", order=["No Spike"] + acts, xticks_at_levels=False)
ax.set_xticks(sorted(df.spike_ms.unique()))
```

R3. Left/right pair: frame rate and frame time (TOMM26 Figs 5-8, NOSS25 Figs 3-5)
```python
df["frame_time_ms"] = (1000 / df.fps).round()
fig, (axl, axr) = cp.new(1, 2, w=10.0, h=3.6, sharey=True)    # single-column format: cp.new(1, 2, sharey=True)
cp.line_ci(axl, df, x="fps", y="qoe", color=cp.QOE)
cp.line_ci(axr, df, x="frame_time_ms", y="qoe", color=cp.QOE)
cp.labels(axl, "Frame Rate (Frames/s)", "QoE", ylim=(1, 5))
cp.labels(axr, "Frame Time (ms)", "", ylim=(1, 5))
axl.tick_params(axis="x", labelrotation=90)                      # 12 tested rates
cp.save(fig, "figures/qoe_vs_fps")
```
Use this pair instead of a log x-axis when tested levels bunch up at one end (G3, G5).

R4. Small multiples per task with tinted panels (PLAT26 Figs 5 and 7)
```python
tasks = [...]          # 8 short task names in panel order; complex jumps in the right column
kind = {...}           # task -> "interaction" | "basic" | "complex"
fig, axes = cp.small_multiples(df, panel="task", x="spike_ms", y="success", panel_order=tasks, ncols=4,
                               tint_of=kind.get, color=cp.PERF, xlabel="Spike Magnitude (ms)",
                               ylabel="Success Rate (%)", ylim=(0, 100), panel_w=1.9, panel_h=1.7)
cp.save(fig, "figures/success_by_task")
```
State the tint key in the caption. The QoE twin is the same call with y="qoe", color=cp.QOE, ylim=(1, 5) and the same panel order.

R5. Two groupings of one crossed design (I3D26 Figs 3 and 4)
```python
order = [...]                                   # 8 settings, lowest to highest fidelity ("AllOff" ... "Tex/VFX/Light")
df["setting_idx"] = df.setting.map({k: i for i, k in enumerate(order)})
df["spike_label"] = df.spike_ms.astype(str) + " ms"
figA, _ = cp.small_multiples(df, panel="setting", x="spike_ms", y="smooth", panel_order=order, ncols=4,
                             color=cp.QOE, xlabel="Spike Magnitude (ms)", ylabel="Smoothness QoE", ylim=(1, 5))
figB, axB = cp.small_multiples(df, panel="spike_label", x="setting_idx", y="smooth", ncols=3,
                               panel_order=["0 ms", "225 ms", "675 ms"], color=cp.QOE,
                               xlabel="Graphics Setting", ylabel="Smoothness QoE", ylim=(1, 5))
for ax in axB:
    ax.set_xticks(range(len(order)), order, rotation=90)
cp.save(figA, "figures/smooth_vs_spike_by_setting"); cp.save(figB, "figures/smooth_vs_setting_by_spike")
```
Advisor equivalent with lines: "Selection time versus delay, grouped by target speed." and "Selection time versus speed, grouped by delay." (C-Conf-2016_delay-action-ism Figs 4-5).

R6. Fraction acceptable versus QoE with thresholds (PLAT26 Fig 8, TM25 Fig 5)
```python
df["qoe_bin"] = (df.qoe * 2).round() / 2                      # 0.5-wide bins, 1.0 to 5.0
s = cp.summarize(df, x="qoe_bin", y="acceptable")             # acceptable: 1 = yes, 0 = no; each rating is a unit
lo, hi = s["ci"].clip(upper=s["mean"]), s["ci"].clip(upper=1 - s["mean"])   # keep bars inside 0-1
fig, ax = cp.new(w=5.0, h=3.3)
ax.errorbar(s.qoe_bin, s["mean"], yerr=[lo, hi], color=cp.DERIVED, marker="o", linestyle=":")
ax.set_xticks(s.qoe_bin)
cp.labels(ax, "QoE", "Fraction Acceptable", ylim=(0, 1))
cp.threshold_line(ax, X_LOW, "Almost always unacceptable", color="red")
cp.threshold_line(ax, X_HIGH, "Always acceptable", color="green")
cp.save(fig, "figures/acceptable_vs_qoe")
```
X_LOW and X_HIGH come from the analysis (Module 03), never from reading the plot by eye. When later sections use the thresholds, add a table of mean, CI and n per bin (PLAT26 Table 6). Advisor lab variant: bars per QoE rating with "n=" counts along the top (C-Conf-2023_frame-variation-chi-23 Fig 16).

R7. CDFs per condition (ATD24 Fig 6, ATD26 Fig 11)
```python
fig, ax = cp.new(w=5.0, h=3.3)
cp.cdf(ax, {"Fixed Delay": df[df.tech == "fixed"].qoe, "Adaptive Time Delay": df[df.tech == "atd"].qoe},
       xlabel="Quality of Experience (QoE)", ylabel="CDF")    # advisor: default "Cumulative Distribution"
cp.save(fig, "figures/qoe_cdf")
```
cp.cdf takes colors from cp.SERIES. If the paper has fixed colors per condition, draw each step line yourself: ax.step(np.sort(v), np.arange(1, len(v) + 1) / len(v), where="post", color=c, label=name).
Heavy tails (C-Conf-2015_twitch-tv Fig 2): plot 1 minus the CDF with log x and y, and say so: "shown in its complement (a CCDF) with logscale axes".

R8. Relationship with a least-squares fit (TOMM26 Fig 10, NOSS25 Fig 6)

A trend line through condition means (a line_ci figure plus its fit) uses the same helper: `cp.fit_line(ax, levels, means)` after `cp.line_ci`. Its default legend prints R² with `cp.r2_text` (the `{r2s}` field), which gives a third decimal when two would print 1.00, so the figure and the text agree (module 03, Section 3.5).
```python
b = (df.assign(bin=pd.qcut(df.mouse_deg, 10))
       .groupby("bin", observed=True).agg(x=("mouse_deg", "mean"), y=("qoe", "mean")))   # 10 binned means
fig, ax = cp.new(w=5.0, h=3.3)
ax.plot(b.x, b.y, "o", color=cp.QOE)
coef, r2 = cp.fit_line(ax, b.x, b.y)          # dashed black line, legend label "R² = 0.xx"
ax.legend()
cp.labels(ax, "Mouse Movement (Degrees)", "QoE", ylim=(1, 5))
cp.save(fig, "figures/qoe_vs_mouse")
```
Say whether the fit runs through binned means, condition means or all ratings; R² through means is higher than through single ratings (Module 03). Advisor lab: one point per user and Pearson's R in the text (C-Conf-2021_csgo-lag-21 Figs 18-19).

R9. Categories: grouped bars or points
```python
cats = [...]                                                 # meaningful order, or sorted by value
s = cp.summarize(df, x="setting", y="score", by="spikes", unit="participant")   # "No FT Spikes" / "With FT Spikes"
t = s.set_index(["spikes", "setting"])
series = {k: t.loc[k].loc[cats, "mean"].to_numpy() for k in ["No FT Spikes", "With FT Spikes"]}
errors = {k: t.loc[k].loc[cats, "ci"].to_numpy() for k in series}
fig, ax = cp.new(w=5.0, h=3.3)
cp.grouped_bars(ax, cats, series, errors)                    # navy, then green hatched
cp.labels(ax, "Graphics Setting", "Score", ylim=(0, None))
cp.save(fig, "figures/score_by_setting")
```
Bars only for measures with a true zero (times, counts, %, scores). For 1-5 ratings across unordered categories plot points: ax.errorbar(range(len(cats)), m, yerr=ci, marker="o", linestyle="none", color=cp.QOE). Advisor lab: one bar per game, sorted high to low, with 95% CIs (C-Conf-2024_game-load-fdg-24 Figs 7-8).

R10. Likert item distribution (advisor; C-Jour-2013_dragonfly-projects Figs 2-8)
```python
cp.use_style("advisor")
fig, ax = cp.new()
cp.likert_bars(ax, counts={1: N1, 2: N2, 3: N3, 4: N4, 5: N5}, low_label="very poor", high_label="excellent",
               xlabel="{item wording}")
cp.save(fig, "figures/q1_responses")
```
Student: no Likert-distribution figures in the 12 papers; QoE distributions are CDFs (R7).

R11. Boxplot of one value per person (C-Conf-2025_reflex-qomex-25 Fig 2, C-Conf-2021_csgo-lag-21 Figs 3-4)
```python
groups = [df[df.study == k].rt_ms for k in studies]          # one value per participant
fig, ax = cp.new(w=5.0, h=3.3)
ax.boxplot(groups, whis=(0, 100), showmeans=True,
           meanprops=dict(marker="o", markerfacecolor="white", markeredgecolor="black"))
ax.set_xticks(range(1, len(studies) + 1), [f"{k}\n({len(g)})" for k, g in zip(studies, groups)])
cp.labels(ax, "Study", "Reaction Time (ms)")
cp.save(fig, "figures/rt_boxplot")
```
whis=(0, 100) draws whiskers from minimum to maximum (C-Conf-2025_reflex-qomex-25); the default whis=1.5 marks outliers (C-Conf-2021_csgo-lag-21). The text names each glyph: "Each box depicts quartiles and median for the distribution." (C-Conf-2021_csgo-lag-21).

R12. Time series with a shaded CI band (C-Conf-2022_game-stream-imc-22 Fig 2)
```python
fig, ax = cp.new(w=5.0, h=3.3)
for i, (q, g) in enumerate(ts.groupby("queue")):
    s = cp.summarize(g, x="t_s", y="bitrate", unit="run")    # CI across runs at each time step
    c = cp.SERIES[i + 1][0]
    ax.plot(s.t_s, s["mean"], color=c, label=q)
    ax.fill_between(s.t_s, s["mean"] - s.ci, s["mean"] + s.ci, color=c, alpha=0.25, linewidth=0)
ax.axvline(T_EVENT, color="gray", linestyle="--")             # e.g., competing flow starts
ax.legend()
cp.labels(ax, "Time (s)", "Bitrate (Mb/s)", ylim=(0, None))
cp.save(fig, "figures/bitrate_vs_time")
```
A single trace (frame time versus game time as a manipulation check, C-Conf-2023_frame-variation-chi-23 Figs 3-5) has no band and no legend.

R13. Differences, slopes and zero lines (ATD26 Figs 15-16, NOSS25 Fig 7)
```python
w = df.pivot_table(index=["study", "participant", "latency_ms"], columns="tech", values="qoe").reset_index()
w["diff"] = w["adaptive"] - w["fixed"]                        # per participant, then CI across participants
fig, ax = cp.new(w=5.0, h=3.3)
cp.line_ci(ax, w, x="latency_ms", y="diff", by="study", order=[...])
ax.axhline(0, color="gray", linestyle=":", linewidth=1)
cp.labels(ax, "Latency (ms)", "QoE Difference (Adaptive - Fixed)")
cp.save(fig, "figures/qoe_diff")
```
Slopes per level: fit within each level, plot slope versus level with triangle markers and a red dotted zero line (NOSS25 Fig 7).

R14. Comparison with prior work (TOMM26 Figs 12-13)
- One panel per prior study, each a LaTeX subfigure with subcaption "(a) {Author}–{Game}.".
- Normalize both studies to percent change from the lowest frame rate they share; prior study firebrick, own study blue.
- Prior values come from the prior paper's tables or text, or are read from its figures; the text says which (inferred). Cite the source in the caption.
- Advisor and THESIS form: the published graph (left) next to the own graph (right), "Comparison of BBR (left, from [3]) with BBR’ (right)." (C-Conf-2018_bbr-prime); THESIS Figs 23-24.

R15. Advisor versions
```python
cp.use_style("advisor")
fig, ax = cp.new()                                            # 5.0 x 3.5 in
cp.line_ci(ax, df, x="delay_ms", y="select_s", by="speed", order=["fast speed", "medium speed", "slow speed"],
           xticks_at_levels=False)
ax.set_xticks(range(0, 501, 100))
ax.legend(loc="upper left", frameon=False, markerfirst=False)
cp.labels(ax, "Delay (milliseconds)", "Select Time (seconds)", ylim=(0, None), xlim=(0, 500))
cp.save(fig, "figures/select_vs_delay")
```
Hand-set colors and dashes (red dotted +, green solid x, blue dashed squares, C-Conf-2016_delay-action-ism Fig 4):
```python
s = cp.summarize(df, x="delay_ms", y="select_s", by="speed", unit="participant")
for k, c, m, ls in [("fast speed", "red", "+", ":"), ("medium speed", "green", "x", "-"), ("slow speed", "blue", "s", "--")]:
    d = s[s.speed == k]
    ax.errorbar(d.delay_ms, d["mean"], yerr=d.ci, color=c, marker=m, linestyle=ls, label=k)
```
Model curves for classes of games: plot each curve, label it inside the plot in its own color with ax.text (no legend), and add the tolerance band with ax.axhspan(0.65, 0.85, color="0.85") (C-Conf-2014_cloud-games Fig 8).

## 9. Diagrams, screenshots, photos and listings

Basis: 33 diagrams and 20 screenshots among the 138 student floats; 19 diagrams and 26 screenshots among the 192 advisor floats. Diagrams sit mostly in the Introduction (10 of 33 student diagrams) and screenshots in the Methodology (4 of 20). No results float is a diagram except concept sketches.

### 9.1 What the agent can and cannot produce

- Q1 applies: the agent never fabricates a screenshot, photo or lab picture. Allowed outputs: (a) a vector diagram drawn from the paper's own description (timelines, flowcharts, testbed boxes), (b) a placeholder.
- Placeholder form, one per missing image, same size as the final image:
  ```latex
  \begin{figure}[t]
    \centering
    \fbox{\parbox[c][4cm][c]{0.9\columnwidth}{\centering TODO: in-game screenshot of {scene}, {what must be visible}}}
    \caption{{Game} in-game screenshot.}
    \Description{TODO}
    \label{fig:{key}}
  \end{figure}
  ```
- Tell the user in the hand-off which placeholders need a real capture and what the shot must show (the TODO text names the objects, e.g. enemy, HUD arc, spike-trigger blocks).
- Diagrams are drawn with matplotlib patches or TikZ in black, gray and the paper's two or three data colors. Export vector PDF. Text in the diagram uses the body font size (Section 5.3).

### 9.2 Concept diagrams in the Introduction (student: 6 of 12 papers)

Pattern: one or two diagrams that make the independent variable visible before any data. Student examples:
- TOMM26 Fig 1: three rows of rendered frames at 60, 120 and 240 Hz for one avatar animation. Caption: "Visual smoothness and frame rate." plus 2 sentences.
- TOMM26 Fig 2: timeline, green blocks are rendered frames per row (60/120/240 Hz), x is time, the avatar appears earlier at higher rates. Caption: "System latency and frame rate." plus 3 sentences.
- ATD24, ATD26, PEEK24, DEMO24 and THESIS: latency timelines between client and server, with and without added delay (a before/after pair for adaptive time delay).
Advisor (C-Conf-2023_frame-variation-chi-23): Fig 1 two rows of displayed pictures with frame time marked, Fig 2 consistent (top) against inconsistent (bottom) frame times. Captions are 2-3 words: "Figure 1: Frame rate", "Figure 2: Frame rate variation". C-Conf-2016_delay-action-ism Fig 1 shows two research approaches, top-down and bottom-up.

Rules for a timeline diagram (inferred from the examples):
1. One row per condition (rate, delay or role), aligned on one shared time axis with a label "Time".
2. The compared quantity is a visible length or offset (the earlier appearance, the added delay) with an arrow and a label in ms.
3. Rows are stacked top to bottom from low to high value of the independent variable.
4. At most 4 rows and 6 distinct labels; each label is a word or number, not a sentence.
5. Same colors in the diagram and in the later data plots (a latency block is always the same color).
6. The text reads it the way it reads a plot: what a row is, what the horizontal axis is, what to notice (Section 11.4).

Client-server timing diagram template (ATD24, ATD26, PEEK24 style; the layout is inferred, the topic is in the papers):
```
Client A  |--input--|........(network)........|--render--|
Server    |....................|--tick--|.....
Client B  |.......(network)......|--render--|
          t0                                  t0 + {delay} ms
```
Draw two lifelines (client, server), labeled arrows for the input, the server update and the returned state, and a bracket marking {delay} ms. Label the arrows with events, not implementation names.

Flowchart or research-approach diagram: boxes with verbs ("Add delay", "Rate QoE"), arrows left to right, at most 8 boxes, one column wide or full width. Use it only when the method has 4 or more sequential stages (inferred).

### 9.3 Game screenshots (11 of 12 student papers; 26 advisor floats)

- Placement: first in the game description (Section 3.1 of the paper), same page as the first mention (LR25 Fig 1, TM25 Fig 1, TOMM26 Fig 3, PLAT26 Fig 1). Column width by default; full width only for multi-panel layouts.
- Caption form for a single screenshot: "{Game} in-game screenshot." (TOMM26 Fig 3, LR25 Fig 1, PLAT26 Fig 1 all use this fragment). Add 1-3 sentences only when the picture needs a key, student style: "The enemy is the red orb in front of the player, indicated by the yellow arc at the top." (TM25 Fig 1).
- Advisor style: the game name as a title word, then 1-2 telegraphic sentences on the task: "Puck Hunt. Users click on moving target (puck) with mouse cursor (red ball)." (C-Conf-2016_delay-action-ism Fig 2). Another advisor form is a single title-like fragment: "Shooting Level for Third-person Isometric Perspective."
- Annotate in the image, not in the caption: arrows, circles or ghost images for motion (PLAT26 Fig 1 draws dotted arrows and see-through penguins for the jump arc). Keep annotations in one saturated color (red or yellow).
- Hide anything that reveals the participant or the condition under test unless the figure is about it: on-screen counters are fine when they are the game's own HUD.
- Panel sets (a)-(d) and larger:
  - Level layouts, one subfigure per task (PLAT26 Figs 2 and 3: (a)-(c) three interaction tasks, then five jump tasks in two rows). A key sentence in the caption explains overlays: "Red blocks represent stutter areas."
  - Graphics settings, one subfigure per setting, ordered from lowest to highest fidelity (I3D26 Fig 2: eight panels 2a-2h).
  - Comparison games (C-Jour-2020_delay-motion-tomm Fig 2: three panels (a)-(c), each cited with game, publisher and year in the text).
- Subfigure form: `\begin{subfigure}` or `subcaption`, labels (a), (b), ..., one short noun-phrase subcaption each ("Collecting Item: Moving", "7-Jump (complex pattern)"), bold or plain consistently within the paper. Reference panels as "Figure~\ref{fig:x}a" or "Figure~\ref{fig:x}(a)", one form per paper. The parent caption states the layout when it is not obvious: "Top row: basic jumps. Bottom row: complex jumps." (PLAT26 Fig 3).
- Screenshot of a prompt or questionnaire (advisor labs: the QoE prompt screenshot sits between the game screenshot and the lab photo in the typical sequence): show the exact wording and scale the participants saw.
- Resolution: PNG at 300 dpi at final size or JPEG at quality 90 or higher; no upscaled low-resolution captures (THESIS Fig 3 is a low-resolution top-down screenshot with hand-drawn overlays; do not copy that).

### 9.4 Photos and apparatus pictures

- Student: none of the 12 student papers is known to carry a lab photo (the anatomies list none); measurement setups are described in text and in a specification table. Advisor: the typical delay-paper sequence includes a lab photo and a measurement figure (inferred from the figure sequence in the bundle).
- Measurement-method figure (C-Conf-2016_delay-action-ism Fig 3): frames from a 1000 f/s camera showing the mouse over the prompt and a lit LED. Title fragment: "Measuring base delay." The body sentence names the method: "Figure 3 depicts the measurement method." Use for base-latency measurements that the paper reads as a manipulation check.
- Testbed or network diagram (advisor): a fragment naming the setup plus 3 sentences naming tools, for example "Hide and Seek computer configuration." Draw machines as boxes, links as lines labeled with bandwidth or delay values, tools as small labels.
- Photo caption: "{Apparatus} {setup}." and one sentence for the subject and setting (SIGACCESS: describe subject and setting). Include no faces unless consent is documented.

### 9.5 Listings, equations and algorithms

- Equations are numbered displays, not floats: the lead-in sentence ends with a colon, a "where ..." paragraph defines every symbol (TM25 sigmoid acceptability and per-action exponential QoE; C-Conf-2016_delay-action-ism Equations 1-9). Cite as "Equation~\ref{..}" ("Combining Equations 1 and 2", "(see Equation 7)"). Module 03 covers the models.
- Code listings and pseudocode are not used in the 27 papers (no listing in the anatomies; inferred absent). Write one only when the contribution is an implementation (game or tool paper), at most 15 lines in a monospaced `lstlisting` or `algorithm` float, caption above, same period rule as figures, referenced in the text. Prefer a prose list of steps in the methodology plus a link to the repository.
- Any list of parameters belongs in a table (Section 12), not a listing.

## 10. Captions

### 10.1 Label forms by venue

| venue family | figure label | table label | caption position | body reference |
|---|---|---|---|---|
| ACM (FDG, i3D, TOMM, CHI, CHI PLAY) | "Figure 4:" (acmart default) or "Fig. 4." in TOMM26 | "Table 2:" | figure below, table above | "Figure 4", "Table 2" |
| IEEE (QoMEX, NOSSDAV style) | "Fig. 2:" below the figure | "TABLE I:" Roman numerals, above the table | as ACM | "Figure 2", "Table I" |

- TM25 and LR25 (IEEE) use "Fig. N:" and "TABLE I:" in the caption label while the body text spells "Figure N" and "Table I". Do the same in IEEE papers: the label style is the class file's, never typed by hand. Module 09 gives the class options.
- Never write the label by hand; `\caption{...}` and `\label{...}` inside the float, with `\label` after `\caption`.
- Caption placement is by the class: ACM `\caption` below the figure body and above the table body.

### 10.2 Form of the caption text

Student, default (TOMM26, I3D26, PLAT26, TM25, LR25; 99% of Tokey captions end in a period; mean 14.6 words, median 9):
1. First sentence: a sentence-case noun-phrase fragment ending in a period, in the grammar "{DV} versus {IV}." or "{DV} versus {IV} for each {factor}." Examples: "Overall success rate vs. spike magnitude." (PLAT26 Fig 4), "Fraction acceptable versus QoE." (PLAT26 Fig 8, TM25 Fig 5), "Visual smoothness QoE versus graphics settings for each frametime spike magnitude." (I3D26 Fig 6).
2. Second sentence (data figures with means): the statistic. Use exactly one of two forms and keep it for every figure of the paper:
   - "Mean with 95% confidence interval." (PLAT26 Figs 4, 6, 8)
   - "Values are means with 95% confidence intervals as error bars." (TM25 Figs 2-4, 6)
3. Optional third and later sentences: a key to colors, shading or hatching ("Shaded areas indicate task type: green for interaction, blue for basic jumps, and purple for complex jumps." PLAT26 Fig 5), a scoring or scale definition ("Scoring rules: +10 per hit, +100 per kill, −100 per death (scores can go negative)." TOMM26 Fig 6), or a one-sentence takeaway (TOMM26 Fig 7: accuracy rises sharply then stays flat above 45 f/s).
4. Total length: 6-12 words for a plain data figure, 15-35 words with a key. Over 50 words is the habit of other HCI authors (mean 51.5), not of either author; move the surplus to the body paragraph.
5. Figures that restate a sibling: copy the sibling's caption and swap only the measure (I3D26 Figs 3-10 differ by "Visual quality QoE", "Score", "Accuracy", and "for each graphics setting" against "for each frametime spike magnitude"). Same wording for same layout.
6. "vs." and "versus": student uses both ("vs." in PLAT26 Fig 4 and TM25 Fig 3 body, "versus" in TM25 captions and PLAT26 Fig 8). Pick one per paper; default "versus" in captions (Claypool: 41% of captions contain "versus"; the one-pager says a caption reads "y-axis versus x-axis").

Advisor (Claypool first-author, mean 11.6 words, median 10; 84% end in a period):
- Fragment with period in the papers of 2014-2020: "Selection time versus delay, grouped by target speed." (C-Conf-2016_delay-action-ism Fig 4); "User performance versus delay." (Fig 9); "Cumulative distribution functions, clustered by delay (milliseconds)." (C-Jour-2020_delay-motion-tomm Fig 3).
- Template: "{Y} versus {X}, grouped by {Z}."
- Title-word style for apparatus: "Puck Hunt. Users click on moving target ..." and "Measuring base delay." (a 2-3 word title, then optional telegraphic sentences).
- The lab-edited CHI 2023 style has 2-9-word noun phrases, no verb and no final period: "Figure 6: QoE boxplot", "Figure 10: Frame time standard deviation - per game", variants after " - ", units in parentheses (C-Conf-2023_frame-variation-chi-23). Use this only when the advisor is first author and the venue is a lab-edited ACM paper; student default keeps the period (inferred from the 99% rate).
- Sub-captions: "(a) Selection time." "(b) Accuracy." (C-Jour-2020_delay-motion-tomm Fig 5) or "(a) Claypool-Quake 3 Arena." (TOMM26 Fig 12: "Author-Task." for each prior work).

### 10.3 What a caption must and must not do

Must:
- Identify the measure, the independent variable and any grouping factor, in the same words as the axis labels and the text (Q14).
- Spell out an abbreviation that is not in the body yet ("Complementary cumulative distribution (CCDF) of video lengths in seconds." advisor lab paper Fig 2).
- Define a symbol, star code or color the figure uses. Table captions carry the star legend: "*** p<0.001, ** p<0.01, * p<0.05, - = not significant." (TOMM26 Table 2).
- Name a borrowed or reused element and cite it (advisor: borrowed figures cited in the caption, from Claypool's related-work page).
Must not:
- Repeat a sentence of the body or give the finding in prose that the body gives (the body paragraph gives the message, Section 11). Exception: the optional one-sentence takeaway in TOMM26.
- Start with "This figure shows" or "Plot of".
- Use a title and a caption together (Claypool's checklist: caption or title, not both).
- Contain the p-value results in full; those belong to the text and tables.

### 10.4 Caption examples to adapt ({slot} templates)

| situation | template |
|---|---|
| single series | "{DV} versus {IV}. Mean with 95% confidence interval." |
| per-task grid | "{DV} versus {IV} for each {task}. Mean with 95% confidence interval. Shaded areas indicate {category}: {color} for {a}, {color} for {b}." |
| two panels, same DV | "{DV} versus {IV1} (left) and {IV2} (right). Each point is the mean {DV} ({scale note}), and error bars are 95% confidence intervals." |
| screenshot | "{Game} in-game screenshot." |
| screenshot with key | "{Game} in-game screenshot. {Object} is the {description} {location}." |
| grouped lines | "{Y} versus {X}, grouped by {Z}." |
| CDF | "Cumulative distribution functions for {measure}, clustered by {factor} ({unit})." |
| comparison with prior work | "{DV} comparisons between prior work and {GameName}." and subcaptions "(a) {Author}-{Task}." |
| table, configuration | "Experimental configuration." |
| table, demographics | "Participant demographics." |
| table, statistics | "{Test} on {what}. {Star legend}." |

The same layout in two papers by one author gets the same caption skeleton.

## 11. How the text introduces and reads a figure

Module 07 holds the verbatim phrase lists ("Introducing and reading figures and tables"). This section fixes when and in what order.

### 11.1 Rules

- R1. Every figure and table is cited at least once, before it floats into the page (G14 of Claypool's one-pager: "Each figure must be referred to at least once in the text, telling the user what to look for in that figure."). LR25: each float is referenced exactly once, on the same page.
- R2. Spell "Figure" and "Table" in full, capitalized, with a tie: `Figure~\ref{fig:x}`, `Table~\ref{tab:y}`, plural "Figures~\ref{a} and~\ref{b}". Not "Fig." (IEEE captions are the class's business). Not "the figure above".
- R3. The first citation is the subject of a sentence with a verb: student "shows" (56% of Tokey's verbs after "Figure N"; "presents" 5%, "plots" 5%, "depicts" 4%); advisor "depicts" (51%) then "shows" (24%).
- R4. Later citations of the same figure are parentheticals "(see Figure~\ref{..})" or "From Figure 5, ...". Parenthetical form is 1.4 per 10k words for Tokey and 2.1 for Claypool (a minority form; the subject-verb form is default).
- R5. Reading a figure follows the three steps of Claypool's course formula: describe all axes, describe the data sets and trendlines, then give the message ("Notice how ...").
- R6. The reading paragraph sits on or next to the figure's page, directly after the first citation sentence. A figure that is an unreferenced teaser is a defect (Section 15).
- R7. The reference to a sub-panel uses the same scheme as the caption: "Figure 9a" or "the graph on the left" (TOMM26 uses both; pick one for the paper, left/right for two-panel plots, letters for 3 or more panels).
- R8. Rate: the student writes 1.4 parenthetical references and about 5.9 "x-axis"/"y-axis" mentions per 10k words; Claypool 9.9 axis mentions. A results section of 3 pages with 4 plots has about 8 axis mentions (inferred).

### 11.2 The four-sentence read (default for a data figure)

1. Cite + what is shown: "Figure {N} shows {DV} for {set of participants/conditions}, {how aggregated}."
2. Axes: "The x-axis is {IV with unit} and the y-axis is {DV with scale}." For grids: "The x-axes are the {IV} and each subplot corresponds to one {factor}." (I3D26 Fig 3).
3. Data: the student's captions say it in four words, "Mean with 95% confidence interval." (PLAT26 Figures 4-8). In the text, write `Each point is the mean across all {users} for that {condition}, with a 95% confidence interval.` (template, inferred). Add the trend lines and color key when there are several series: "The blue dots are ..." for Claypool, "{Color} is {condition}" for the student.
4. Message with numbers: the finding, then the statistics in the same paragraph or the next (Module 03 / Module 06): "{DV} {falls/rises} from {a} at {x1} to {b} at {x2}; the difference is {significant/not} ({test}, {stat})."

Compressed form when the figure copies an earlier one: "Figure {N} shows {DV}, with axes and statistics the same as Figure {M}." (TM25: "Figure 3 shows the accuracy vs. spike magnitude with the same statistics as in Figure 2"; TM25 Figure 4 and Figure 6 reuse it too). Use only when the layout is identical; the number of repetitions is at most 3 per paper (inferred).

### 11.3 Pattern per paper type

- Single user study (FDG short, 6-9 pages): for each DV, overall plot (one column) then per-task grid (full width) then an R² or statistics table. The text says what the plot shows before reading it (PLAT26).
- Paired DVs (i3D26): two-figure pairs, Figure 3 by Figure 4 (DV against IV per setting; DV against setting per IV level). The text reads the pair together: "Figure 4 shows that for every spike magnitude, visual quality increases steadily", "Figure 6 reinforces this observation."
- Advisor (CHI 2023 and delay papers): all explanation in a body paragraph beginning "Figure N depicts ..."; the caption stays short. Each later variant: "Figure 8 depicts the same data, but for the 120 Hz target frame rate." (C-Conf-2023_frame-variation-chi-23).

### 11.4 Reading a diagram or screenshot

Order: what it shows, what the colored element is, what to notice. Examples: "Figure 1 shows a screenshot of the game with an enemy and some of the UI elements in the scene." (LR25). "Figure 2 shows the same in-game event ... as it would be seen at three different frame rates" (TOMM26). A figure that sits before the reference is acceptable only for a one-line screenshot in a 2-page demo (DEMO24, LS24); cite it anyway.

### 11.5 Reading tables

Citation sentence: "Table {N} summarizes {what}." Student examples: "Table 1 summarizes their demographics." (TOMM26, PLAT26, TM25, I3D26), "Table 1 summarizes our experimental configuration." (PLAT26), "System specifications are provided in Table 2." (I3D26, TM25). For a numeric table, name the columns once, then the finding: "The first column is the citation, the second the study's first author, ..." (TOMM26 Table 3). Parenthetical citation at sentence end is also used: "... not the graphical elements (Table 3)." (I3D26).

### 11.6 Pitfalls

- Do not narrate every number of a figure; give the message and 2-3 anchor numbers; the figure and tables hold the rest.
- Do not describe color when the encoding is by marker only; do not rely on color alone in the text either (Section 14).
- Quote values from the data table, not from reading the figure by eye. LR25's text leaves visible values unstated (On Target falls from about 16.7 to 13.7 to 10.1); state them.

## 12. Tables

### 12.1 When to use a table

Use a table when the reader looks up exact values, compares more than 4 categories on several measures, or the content is not numeric data to plot. Use a figure when the reader should see a trend. Tables per paper: student mean 1.5 (range 0-6: PLAT26 6, I3D26 5, TM25 5), Claypool first-author 2.0. Typical uses by frequency among 12 student papers: demographics 8, experimental configuration 6, system specification 3, statistics or model 4, manipulation check 5 (measured-latency or expected-vs-measured), prior-work summary 1-2 (TOMM26).

### 12.2 Anatomy (all 27 papers, consistent)

- booktabs: `\toprule`, `\midrule`, `\bottomrule`; no vertical rules; row spacing slightly increased (`\renewcommand{\arraystretch}{1.1}` is inferred; Claypool: "Add extra space between rows").
- Caption above (Claypool: table captions go above the table). Tables are numbered separately from figures.
- Independent variable or row label in the left column, measures to its right (Claypool's slides: independent variable in the left column).
- Units in the column header, scale in parentheses: "Gaming Exp. (1-5)", "Reaction Time (ms)", "Weekly Hours (hrs/week)" (PLAT26 Table 2; units on a second header line). Header cells in bold or title case; the scale or unit is non-bold in parentheses (TM25 Table III).
- Numeric cells: right-aligned or decimal-aligned (`siunitx` S columns or `r`), equal decimals within a column ("Having equal precision after a decimal point"), mean (SD) form "5.38 (1.23)".
- p-values: "< .001", exact otherwise to 3 decimals; significant ones bold if the caption says so ("Significant p-values are in bold." I3D26 Table 5). Non-significant effect sizes as an en dash.
- Repeated text is merged with `\multirow` or `\multicolumn` instead of repeated across rows or columns (Claypool). Italic block labels group rows (TOMM26 Table 2: "Score", "Accuracy (%)", "QoE (low 1-5 high)").
- Light gray separation of regions allowed; a dashed rule (`\cmidrule` or `\hdashline`) separates a combined row (TM25 Table V: "All (combined)").
- Keep it on one page, column width when 6 columns or fewer, full width (`table*`) beyond that (TOMM26 Table 3 has 9 columns, I3D26 Table 5 full width).
- Tables are real tables, never images (SIGCHI).

### 12.3 Typical tables with slots

Participant demographics (one row, 8 of 12 student papers; the form is stable across TOMM26, PLAT26, TM25, I3D26):
```latex
\begin{table}[t]
  \caption{Participant demographics.}
  \begin{tabular}{rrcccc}
    \toprule
    Users & Age & Gender & \makecell{Gaming Skill\\(1-5)} & \makecell{{Game} Skill\\(1-5)} & \makecell{Reaction Time\\(ms)} \\
    \midrule
    {N} & {M} ({SD}) & ♂{a} ♀{b} & {M} ({SD}) & {M} ({SD}) & {M} ({SD}) \\
    \bottomrule
  \end{tabular}
\end{table}
```
Gender symbols in TOMM26 and TM25 are the ones in the papers; spelled "Male {a}, Female {b}, Other {c}" is the safe default when the venue's font lacks them (inferred). Add the sentence "Values are means with standard deviations in parentheses." in the text (TM25).
Advisor form (C-Conf-2023_frame-variation-chi-23 Table 3): rows for age, gender and gamer self-rating, mean (SD); caption "Participant demographic information".

Experimental configuration (6 of 12 student papers; PLAT26 Table 1, I3D26 Table 1, TM25 Table I): two columns Parameter | Value, rows such as spike magnitudes, frame rate, practice rounds, main rounds, round duration. Caption "Experimental configuration." or "User study round configuration." I3D26 Table 1 lists "27 (3 practice + 24 primary)" and "8 graphics settings x 3 spike levels".

System specification (3 papers; I3D26 Table 2, TM25 Table II, LR25 Table I): Component | Specification; GPU, CPU, memory, storage, monitor and refresh rate, mouse, OS, driver versions. Caption "System used for studies." or "Computer system for user study." plus a sentence naming capture tool and version ("Data was collected using NVIDIA GeForce Experience (v3.28.0.412 - Experimental)."). Report the exact versions the study ran with.

Expected versus measured (manipulation check, 5 of 12): PLAT26 Table 3 "Expected vs. measured frametime spike lag." rows per magnitude, measured = mean of 5 camera readings at 1000 f/s. Columns {Condition} | Expected ({unit}) | Measured ({unit}) mean (SD) | n. Place it in the methodology. I3D26 Table 3: mean frame rate and SD per graphics setting for no-spike rounds.

Statistics and model tables:
- Welch's t-tests on adjacent pairs (TOMM26 Table 2): columns Pair, Mean Diff, t, df, p, Cohen's d, Sig.; star legend in the caption.
- Paired t-tests (I3D26 Table 5): Metric, Comparison, t(20), p, dz; bold significant p.
- R² per task (PLAT26 Tables 4-5): Task | R².
- Exponential models (TM25 Table V): Condition, a, b, R2 (a and b in italic).
- ANOVA (C-Jour-2020_delay-motion-tomm Table 3): Factor, F value, p, sub-tables (a) and (b); caption "3-factor ANOVA - Delay, Jink Angle, Jink Interval". Module 03 sets what to report; student default adds df.

Summary of prior work (TOMM26 Table 3; C-Jour-2020_delay-motion-tomm Table 4 "Summary Table of Selected Studies on Delay and Target Selection"): one row per study, columns citation, first author, game, N, action, input, performance metric, experience metric, frame rates. Caption fragment "Summary of prior frame rate studies (restricted tasks)." The text names the columns in one sentence. Module 08 covers the content.

Parameter, definitions and attribute tables (advisor): Term | Definition glossary (C-Jour-2020_delay-motion-tomm Table 1, "Definition of Terms"); three games and attributes (C-Conf-2023_frame-variation-chi-23 Table 1, "Games selected for our user study"); counters per condition (Table 2, "Number of counters"). Sub-tables (a), (b) for companion parameter lists (Table 2(a) jink interval, 2(b) jink angle, 2(c) delay levels).

Table behind a figure: when a threshold curve is read, put numbers in a table (PLAT26 Table 6: mean, CI and n per QoE bin) or in the appendix. Do not duplicate the figure's content without need.

### 12.4 Table caption forms

Student: sentence-case fragment with a period ("Participant demographics.", "Experimental configuration."). Advisor: either Title Case with no period (C-Jour-2020_delay-motion-tomm: "Definition of Terms") or fragment with a period (C-Conf-2016_delay-action-ism: "TABLE II: User study data values used for standardization."). Student default: period. Do not mix within a paper (PLAT26 Table 2 "Participant Demographics" without a period is a defect, Section 15).

## 13. Claypool's graph rules and checklist

Source: his one-pagers "Good Graphs and Charts" (graphs.html v1.2), the graph checklist (graph-checklist.html v1.1, after Jain 1991), "Tables" (tables.html v1.1), and the IMGD 2905, CS 529 and CS 533 pages. The student's figures obey most of them (inferred from the contact sheets); where the student deviates, the deviation is listed in 13.3. The advisor's own papers are held to all of them.

### 13.1 The rules, as checkable items

| id | rule (paraphrase; quoted part is his) | how an agent checks it |
|---|---|---|
| G1 | A mean needs a measure of spread: standard deviation, standard error or confidence intervals; "In a graph, this can be done with error bars bounding the mean." | every plotted mean has yerr; caption names it |
| G2 | Reasonable tick marks: "10, 20, 30..." and not "2, 5, 8..." | tick step is 1, 2, 5 times a power of ten, except tested levels (Q3, 6.1) |
| G3 | Quantitative axes are spaced by magnitude (8 is twice as far from the origin as 4) | no categorical spacing for numeric levels; unequal levels such as 0, 75, 225, 675 are placed at true positions |
| G4 | The bottom left corner is (0,0) "unless there is a really good reason" | y min 0 (QoE 1-5 is the good reason); x starts at 0 for delays and spike magnitudes |
| G5 | No log scale "unless there is a really good reason" | linear axes everywhere; a log axis only for heavy-tailed distributions (the lab's CCDF on log-log axes) with the reason in the text |
| G6 | All axes labeled with the measure and its unit, "(Mb/s)" style | label regex: text followed by "(unit)" or an obvious scale |
| G7 | Font in the graph the same size as or slightly smaller than the main text | Section 5.3 |
| G8 | Pie charts are almost always the wrong type | never draw one |
| G9 | To compare distributions use a box-and-whiskers plot or a cumulative distribution function rather than a histogram | cdf() or box, histogram only when the shape is the subject |
| G10 | Two or more data sets: a legend with a readable font | legend present iff series >= 2 |
| G11 | Color is encouraged but differentiate data sets with symbols and hashing too | marker or dash or hatch per series |
| G12 | No title in a report plot; figure number and caption instead | no ax.set_title except small-multiple panel names |
| G13 | Figure numbers and a caption for all graphs, charts and tables | LaTeX float with caption |
| G14 | Every figure is referred to at least once in the text, telling the reader what to look for; "Figure 4 shows...." with Figure capitalized | Section 11 |

### 13.2 From the course pages

- Caption grammar: the caption reads "y-axis versus x-axis", for example "Kills by Team Size" or "Survival Time versus Distance"; "Figure 1. Survival time versus Distance walked." is his example caption.
- Independent variable (the cause) on the x-axis, dependent variable on the y-axis; labels carry units such as "arm length (cm)" and "time (seconds)"; uneven x values at true spacing; a single series has no legend.
- Minimum effort for the reader: direct labels preferred over a legend box (his slides). The advisor uses it for model curves (C-Conf-2014_cloud-games Fig 9 labels each curve in its own color). Student default keeps a legend (Q11).
- Informative axis labels: "Game Time (seconds)" not "Game Time"; minimize ink; x scale linear; single y-axis, never several variables on one chart; do not connect categorical data with lines (use columns); histograms without gaps between bars; time series with proportional spacing.
- Default grid lines are almost never needed ("unnecessary ink"); the checklist asks whether the grid is needed to read the data, and removes it if not.
- A figure has a message: "Have a message, describing what a reader should see".
- Color should also be distinguishable in black and white.
- Mistakes from his CS 533 slides to avoid: plotting quantities without confidence intervals, non-zero origins to emphasize a difference, broken scales in column charts, a line chart where a column chart belongs, too many alternatives on one chart. Numeric caps of Jain (about six curves per line chart, ten bars per column chart) are from the book and not verified from the slides; module rule Q12 (4 student, 6 advisor) is stricter.

### 13.3 Claypool's graph checklist (ask each question about every figure)

Axes
1. Are both axes labeled, self-explanatory and concise?
2. Are the scale and divisions shown on both axes?
3. Do the min and max ranges fit the data and the scale?
4. Are the units indicated?
Lines and symbols
5. Is the number of lines or curves reasonably small?
6. Are all symbols clearly distinguishable, by color and by shape?
7. Is there a concise, clear legend, and does it hide no data?
Information
8. If the y-axis is a variable, is spread shown (error bars)?
9. Are grid lines needed to read the data? If not, remove them.
Scale
10. Do units increase left to right and bottom to top?
11. Do all charts that are compared use the same scale?
12. Are the scales contiguous (no breaks)?
13. Is the bar order systematic, and are bars of appropriate width and spacing?
Overall
14. Does the chart have a title or a caption, not both?
15. Is there any curve, symbol or text that can be removed with no loss of information?
16. Is the chart referenced and discussed in the paper?

### 13.4 Where student practice and the rules differ (corpus facts)

- Student figures use y 1-5 for QoE (G4's good reason) and mark only 1 and 5 or the tested levels on ticks (I3D26 Fig 3 ticks 0/225/675 with no unit on the x label: the unit is a defect, G6).
- Student papers use a legend inside a frame (default matplotlib), the advisor an unframed legend top-left. Student papers do not use direct labels except for threshold lines.
- Captions naming 95% CI: student 19% of captions, Claypool 0% (corpus, R4). In the advisor's papers the body names the interval, not the caption. Default in this module is the student rule (Q8) unless the advisor is first author.
- Student figures often omit the x-axis unit label to save width; the rule is to print it (Q6).
- Both authors use box frames with the legend inside; both use inward or outward ticks per tool.

## 14. Accessibility and color

### 14.1 Color

- Never rely on color alone: SIGCHI says use different shapes and patterns, the same as Claypool's color and shape rule. Each series has a distinct marker, and a distinct dash or hatch for 3 or more series (C-Conf-2016_delay-action-ism Fig 4: red dotted +, green solid x, blue dashed squares).
- Student palette for series (clayplot defaults): black o, firebrick s, blue D, green ^. Single series: blue for performance, green for QoE, black for derived measures.
- When a color-blind-safe set is needed (more than 3 series, heatmaps, bars): Okabe-Ito order 0072B2, 009E73, D55E00, CC79A7, 56B4E9; skip yellow F0E442 for thin lines. The Petroff sequences (petroff6: 5790fc, f89c20, e42536, 964a8b, 9c9ca1, 7a21dd) are an alternative. Viridis for ordered settings (I3D26).
- Red and green pairs (acceptable/unacceptable threshold lines in PLAT26 Fig 8 and C-Conf-2023_frame-variation-chi-23 Fig 17) always carry a text label inside the plot (rotated text) so the meaning does not depend on hue.
- Heatmap-like shaded tables (DEMO24 and PEEK24 style): state in the caption which color means which direction, and check the text against the rendered cells (Section 15).
- Grayscale test: render the figure in grayscale (`convert -colorspace Gray` or `fig.canvas` to L mode); every series still distinguishable by marker or dash. The advisor's lab figures include gnuplot grayscale versions (a lab paper Fig 13), so black-and-white printing is expected.
- Do not use yellow, light cyan or pure white fills on white pages; hatching on bars in print: the second condition hatched "////" (student grouped bars).

### 14.2 Fonts and legibility

- Embed fonts in vector figures: matplotlib `pdf.fonttype = 42` (cp.use_style sets it as the module's plotting default; confirm in a new environment). TAPS and IEEE checks need embedded fonts.
- Use the sizes of Section 5.3; the checklist says text in the figure matches the body text.
- Minimum line width 1 pt, markers at least 5 pt, error-bar caps visible.

### 14.3 Alt text and descriptions

- ACM: write `\Description{...}` in every figure environment (SIGCHI Accessibility Guide: "Provide a text description for all figures"; the description differs from the caption and must not repeat it). Not in the printed PDF; it goes to the HTML version.
- Tables are real tables, not images; equations are markup.
- Description writing rules (SIGACCESS):
  1. First sentence is a title, under 125 characters.
  2. General to specific.
  3. Same terms as the main text; spell out abbreviations and symbols.
  4. Do not repeat what the text says.
  5. For a graph: say the chart type, axis labels and ranges, and mention trends not described in the text; for simple charts, state the data points.
  6. Mention color only when the color matters.
  7. For a photo, the subject and setting.
- Template for a data plot:
  `\Description{Line graph of {DV} from {lo} to {hi} on the y-axis against {IV} from {a} to {b} {unit} on the x-axis. {k} lines show {conditions}. {One trend or value not in the text}.}`
- Template for a screenshot: `\Description{In-game view of {game}: {main objects and where they are}. {Annotation meaning}.}`
- Template for a diagram: `\Description{Diagram with {n} rows of {things}, labeled {labels}, showing {relationship}.}`
- Template for a small multiple: `\Description{Grid of {n} line graphs, one per {factor}, each plotting {DV} against {IV}. {Shared trend}.}`
- For IEEE, there is no `\Description`; put the same information in the body paragraph (Section 11) and name the PDF accessibility need in the hand-off (inferred).

### 14.4 Readability check

- 100% zoom print at final column width: all tick labels readable.
- Marker shapes differ at that size; the legend order equals the vertical order of the lines at the right end of the plot where practical (inferred).
- Plots are saved as PDF vector plus PNG preview (clayplot save writes both; Section 5.4).

## 15. Corpus defects not to copy

Each item is a defect found in the papers; the module rule that prevents it is in brackets.

1. Color description contradicting the figure (DEMO24 against its companion): the text says green shading means the defender has an advantage while the cells show the reverse; the companion states the reverse mapping. After writing, compare each color claim with the rendered figure and with the sibling text [14.1].
2. Description that belongs to another float (DEMO24): "(top left corner)" and "regardless of the peeker's latency" describe the companion's 3x3 table, not the one-row table. When one paper is derived from another, re-read every figure and table sentence against its own float [11].
3. Unreferenced figure: I3D26 Fig 1 is a page-1 teaser never cited in the body. Cite every float (R1) [11].
4. Float before its reference: I3D26 Table 2 floats ahead of its first reference, TM25 Table III sits above the heading of the section it belongs to, C-Conf-2023_frame-variation-chi-23 Table 4 floats ahead. Place the float after the first citation, within the same or next page [5.1].
5. Mixed caption punctuation inside one paper: PLAT26 Table 2 "Participant Demographics" in Title Case with no period while its other captions are sentence case with periods; TM25 Table I has no final period while Tables III and IV have one. One casing and one period rule per paper [10.2, 12.4].
6. Name drift: LR25 calls the measure "Kills/Round" on the axis, "Eliminations" in the caption and "enemies a player destroyed per round" in the text. One name [Q14].
7. Typos in plot text: PLAT26 Fig 8 labels a threshold "Always always acceptable". Proofread labels inside images; text drawn in images is not spell-checked [16].
8. "vs." and "versus" mixed in one paper (PLAT26: Fig 4 "vs.", Fig 8 "versus") [10.2].
9. Missing unit on an axis (I3D26 Fig 3: x ticks 0/225/675 with no unit) [Q6].
10. A dual y-axis (LS24, one case) against Claypool's single-y-axis rule [Q5].
11. A low-resolution annotated screenshot (THESIS Fig 3) [9.3].
12. Panel order not matching the text order (PLAT26 Fig 3: subfigure order differs from the bullet order in the text). Order panels as the text lists them [9.3].
13. Caption truncated or copied wording that does not fit the figure: a new figure that duplicates a sibling's caption must change every swapped term. Check "for Color Clash." style endings (ATD26 Fig 13 repeats Fig 12 with only the game name changed: acceptable only if the rest is true) [10.2].
14. Axis tick labels at only 1 and 5 or 0 and 1 (PLAT26 Fig 8, I3D26 Fig 3): enough for a fixed scale, but print the intermediate ticks if the text quotes values from the middle (inferred).
15. Values visible in a plot but absent from its text (LR25 Fig 2): the message needs numbers [11.6].
16. Fitted curve announced but not drawn (TM25 Fig 5: the sigmoid is not overlaid): if the text says "fitted", draw the fit [Section 8].
17. Caption over 50 words on one author's papers is a pattern of other authors, not of either author [10.2].
18. A table or figure whose numbers differ from the text: regenerate text numbers from the same script that makes the float [Module 03].
19. Reuse of a figure from another paper without a citation in the caption (advisor lab habit of reusing a repeat panel: C-Jour-2020_delay-motion-tomm Fig 12 states "a repeat of Figure 5(b)"; say so in the caption).

## 16. Pre-submission figure and table checklist

Run this list on the final PDF, one pass per float. Mark each item pass, fix or not applicable.

Content
- [ ] Every figure and table is cited in the text with its full word and number, before it floats (R1, R2).
- [ ] Each citation sentence is followed by the axes sentence, the data sentence and the message with numbers (11.2).
- [ ] Every number in a figure text matches the data table and the statistical results.
- [ ] No data point was invented, smoothed or replaced; placeholders are listed for the user (Q1).
- [ ] Count of figures and tables is within the budget of 4.1 and not above 8-11 figures for a 9-page study.

Chart
- [ ] The chart was made with clayplot with the paper's style (student or advisor) (Q15).
- [ ] The x-axis is the independent variable, the y-axis the dependent variable; one y-axis (Q3, Q5).
- [ ] Both axes carry the measure name and unit; the fixed y range is applied (Q4, Q6).
- [ ] Means have capped 95% CI error bars; the caption or text names the interval (Q2).
- [ ] Series: 2 or more means a legend plus distinct color and marker; one series means no legend; at most 4 (Q11, Q12).
- [ ] No in-plot title except small-multiple panel names (Q7); no grid; no unused ink (13.3 item 15).
- [ ] Text in the figure is 8 pt or larger at final size and close to the body size (Section 5.3).
- [ ] Vector PDF with embedded fonts (14.2).

Caption
- [ ] Sentence-case noun phrase with final period, "{DV} versus {IV}." plus the statistics sentence (Q8, 10.2).
- [ ] Same wording as the axis labels and the text (Q14).
- [ ] Siblings use the same skeleton; casing and "versus" match across the paper (10.2, 15).
- [ ] Abbreviations spelled out, symbols and stars defined (10.3).
- [ ] Figure captions below, table captions above (10.1).

Table
- [ ] booktabs, no vertical rules; caption above (Q13).
- [ ] Units in the header; "mean (SD)" cells; equal decimals in each column; right-aligned numbers (12.2).
- [ ] The table is not an image and fits one page.
- [ ] The cited sentence names what the table shows; columns are explained when there are 6 or more (11.5).

Accessibility
- [ ] `\Description` present on every figure (ACM); it does not repeat the caption (14.3).
- [ ] Grayscale render still readable; no meaning carried only by color (14.1).
- [ ] Color-claim sentences checked against the rendered image (15.1).

Placement and files
- [ ] Float after its first citation, same or next page, `[t]` placement, no float at the end of the paper except the appendix (5.1).
- [ ] No floats in Conclusion, Limitations or Future work (12 of 12 student papers).
- [ ] File names in `figures/` follow the pattern {measure}_vs_{iv} (5.4).
- [ ] Every number and label drawn inside an image was proofread (15.7).

Hand-off
- [ ] The list of placeholders (screenshots, photos, diagrams to replace) goes to the user with what each must show.
- [ ] The ClayValuator run on the draft (Module 11) was repeated after any figure changed.
