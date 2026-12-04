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
- Q2. A plotted mean carries a 95% confidence interval as capped error bars, and the text names it once per figure ("shown with a 95% confidence interval") [6, 11].
- Q3. Numeric independent variable (latency, frame rate, spike magnitude): points at the tested levels joined by lines, IV on the x-axis, DV on the y-axis [3].
- Q4. Fixed y range: 0-100 for percent, 0-1 for fractions, 1-5 for QoE and other 1-5 ratings, 0 upward for counts, times and scores (below 0 only if scores can be negative) [6].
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
| several DVs for the same conditions | panels (a)-(d), one DV each | subcaption per panel | new(nrows, ncols) + line_ci per panel | PEEK24 Fig 9, TOMM26 Fig 9 |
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
| axis labels | units spelled out: "Delay (milliseconds)", "Select Time (seconds)", "Distance from Target (pixels)" | labels() |
| x ticks | round numbers (0, 100, ..., 500) with points at the tested levels (G2) | line_ci(xticks_at_levels=False) + set_xticks |
| error bars | 95% CI in 8 of 15 advisor papers, all from 2016 on; 90% CI in C-Conf-2009_perspective, standard error in C-Conf-2014_cloud-games; new papers: 95% CI | line_ci |
| curve labels | model curves labeled inside the plot in matching colors ("Omnipresent (e.g., RTS)"), gray tolerance band (C-Conf-2014_cloud-games Fig 8) | ax.text, ax.axhspan |
| Likert distributions | salmon bars (#FF6666), y "Percent" 0-100, anchors inside the top corners ("very poor", "excellent"), item wording as x label, mean as a blue asterisk (C-Jour-2013_dragonfly-projects) | likert_bars |
| backgrounds | some pre-2015 plots are cream; do not reproduce | white default |
| lab papers 2021-2025 | matplotlib or MATLAB defaults; blue and red series with dashed regression lines through the means (C-Conf-2022_nav-chi-22, C-Conf-2021_csgo-lag-21); orange regression line with R² in the legend (C-Conf-2023_frame-variation-chi-23); green squares and blue circles (C-Conf-2024_game-load-fdg-24) | student style + fit_line |

In advisor style, line_ci ignores color= and takes colors and markers from cp.GNUPLOT and cp.GNU_MARKERS in series order (a single series comes out purple +). To set colors by hand, call ax.errorbar on the cp.summarize output (R15).

---

## 8. Chart recipes with clayplot

clayplot is <skill>/scripts/clayplot.py (<skill> = the clay-paper-writer folder). Functions: use_style, new, ci95, summarize, line_ci, labels, small_multiples, grouped_bars, threshold_line, likert_bars, cdf, fit_line, save.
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
