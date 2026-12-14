# R4 - Figures, Claypool's Own Writing/Graph Rules, and the CHI PLAY Template

Report for Project Clay (paper-writer skill + evaluator). Written 2026-12-03. Status: IN PROGRESS (sections are appended as research proceeds).

## Summary

This report collects the figure and table rules that Mark Claypool publishes in his one-page writing guides, checks them against measurements of how the student and the advisor actually write, and adds conventions for HCI, games and QoE user studies and the CHI PLAY template. Claypool's own graph rules (fourteen items, plus the Jain checklist) and his table rules are quoted from primary sources, and the corpus measurements show, for example, that most captions are sentence-case noun phrases ending in a period and that figures are introduced as "Figure N shows". The report also covers error bars, the choice between bars and lines, how QoE is measured and plotted, color-blind-safe palettes, reproducing the two authors' plotting looks in matplotlib, and figure descriptions for accessibility. Ten decisions follow for Project Clay. Every plotted mean carries a capped 95% confidence interval. Chart type follows data shape, with no pie charts and no dual axes. Axes start at zero or at the scale range, with ticks at the tested levels. The student and advisor each get a plotting look, and plots are saved as vector PDF with embedded fonts. Captions have no inner title. The evaluator warns on "Fig. 3" style references and on uncited figures, and the marker checks figure font size. Tables use booktabs, and every figure gets a written description. Each decision is mapped to the skill module, plotting script, evaluator rule or marker file that implements it.

## Findings

### A. Mark Claypool's own rules (primary sources, quoted)

Base: Claypool's "One-Pagers" (linked from https://web.cs.wpi.edu/~claypool/misc/ as `../one-pagers/`), i.e.
`https://web.cs.wpi.edu/~claypool/one-pagers/<name>.html`. Version numbers are the pages' own `version:` fields.
Course pages: IMGD 2905 "Data Analysis for Game Development" (https://web.cs.wpi.edu/~imgd2905/d24/), CS 529 "Multimedia
Networking" (https://web.cs.wpi.edu/~cs529/s15/), CS 533 (https://web.cs.wpi.edu/~claypool/courses/533-S04/).
Local copies: scratchpad `research_dl/claypool_advice/` (onepagers_md/, courses/).

#### A1. Graphs - "Good Graphs and Charts" (graphs.html, v1.2)
Quoted rules (verbatim, URL https://web.cs.wpi.edu/~claypool/one-pagers/graphs.html):
- G1 "Graphs, charts and tables that include a mean must also include a measure of spread, such as standard deviation,
  standard error or confidence intervals. In a graph, this can be done with error bars bounding the mean."
- G2 "Tick marks along axes should be reasonable (e.g., "10, 20, 30..." and not "2, 5, 8...")."
- G3 "Quantitative data along an axes should be spaced according to it's magnitude (e.g., 8 should be twice as far from
  the origin as 4)."
- G4 "The bottom left corner of a graph should be (0,0) unless there is a really good reason."
- G5 "Axes should *not* be in logscale unless there is a really good reason."
- G6 "All axes must be labeled (e.g., "Bitrate") and given units (e.g., "(Mb/s)")."
- G7 "...the font in the graph should be the same size or just slightly smaller than the reports main text font."
- G8 "Pie charts are almost always the wrong graph type to pick."
- G9 "For comparing distributions, instead of a histogram consider a box and whiskers plot or a cumulative distribution
  function."
- G10 "For graphs with 2+ data sets, be sure to include a legend, spaced with a readable font."
- G11 "Use of colors in graphs is encouraged, but also differentiate data sets with symbols and hashing."
- G12 "A title on the graph is useful for discussions, but when the graph goes in a report the title should be removed
  and replaced with a figure number and caption."
- G13 "All Graphs, Charts (and tables) must be accompanied by have figure numbers followed by a caption..."
- G14 "Each figure must be referred to at least once in the text, telling the user what to look for in that figure.
  E.g. "Figure 4 shows...." Capitalize "Figure" when referring to it by number".

#### A2. Graph checklist (graph-checklist.html, v1.1; "Based on Box 10.1 from: Raj Jain. The Art of Computer Systems
Performance Analysis, Wiley, 1991")
URL https://web.cs.wpi.edu/~claypool/one-pagers/graph-checklist.html. Machine-checkable items (verbatim questions):
- Axes: "Are both axes labeled?" / "self-explanatory and concise?" / "scale and divisions shown on both axes?" /
  "min and max ranges appropriate?" / "Are the units indicated?"
- Lines: "Is the number of lines/curves reasonably small?" / "Are all symbols clearly distinguishable (color *and*
  shape)?" / "Is there a concise, clear legend?" / "Does the legend obscure any data?"
- Information: "If the y-axis is variable, is an indication of spread (error bars) shown?" / "Are grid lines required to
  read data (if not, then remove)?"
- Scale: "units increasing left to right (x-axis) and bottom to top (y-axis)?" / "Do all charts use the same scale?" /
  "Are the scales contiguous?" / bar order systematic / "bars of appropriate width and spacing?"
- Overall: "Does the chart have a title or caption (not both)?" / "Are there no curves/symbols/text that can be removed
  and still have the same information?" / "Is the chart referenced and discussed in any accompanying report?"

#### A3. Course-page graph rules (IMGD 2905 and CS 529)
- Caption grammar (IMGD 2905 Project 1, https://web.cs.wpi.edu/~imgd2905/d24/projects/proj1/index.html):
  "the title/caption for the graph is read as y-axis versus/by x-axis (e.g., "Kills by Team Size" or "Survival Time
  versus Distance")." Example caption: "Figure 1. Survival time versus Distance walked."
- Same page, hints: "do not use both a title and a caption"; "Be referred to by number in the text (e.g., use "Figure X"
  and not "the Figure above")"; "Have a message, describing what a reader should see"; color is "ok (even good), but
  they should also be distinguishable in black and white"; default grid lines "are almost always not needed and provide
  unnecessary "ink""; "If a chart has a single data series, a key/legend is not needed"; "Figures are numbered
  separately from tables"; "Histograms should not have spaces between the bars"; "the font size of the embedded figure
  should be comparable to the paper itself."
- Axis grammar (CS 529 Proj 1b, https://web.cs.wpi.edu/~cs529/s15/projects/proj1b/index.html): "The independent
  variable on the x-axis ... and the dependent variable on the y-axis"; "Put the variable that you think causes the
  changes on the x-axis"; labels "must include the units of measurement. Examples include "arm length (cm)", "time
  (seconds)""; uneven x values must be plotted at true spacing; "If you only have one set of points, do not include a
  legend." Tools named: Excel or gnuplot.
- The three-step figure-description "formula" (IMGD 2905 "Presenting Data" slides,
  https://web.cs.wpi.edu/~imgd2905/d24/slides/present-data.pdf, and the worked example
  https://web.cs.wpi.edu/~imgd2905/d20/samples/analysis-example.html): "Describe all axes (E.g., "The x-axis is time
  since game began, in seconds") - Describe data sets/trendlines (E.g., "The blue dots are the average maze completion
  time") - Then provide message (E.g., "Notice how the red bar is higher than the blue, indicating that ...")". The
  example page adds: figure "has a number", "descriptive caption", "referred to by number in an opening sentence".
- Same formula for talks (CS 529 "How to Give a Talk", https://web.cs.wpi.edu/~cs529/s15/slides/talk-on-talk.pdf):
  "Complex figures are ok - Spend time - Describe axes, then trendlines, then results ... Tell them what to get from the
  figure!"; bad slides have "unlabelled graphs" and "tables of numbers".
- "Presenting Data" slide guidelines (after Jain ch. 10): "Require minimum effort from reader"; prefer "Direct Labeling"
  over "Legend Box"; "Axis labels as informative as possible (e.g., "Game Time (seconds)" not "Game Time")"; "Minimize
  ink"; "independent (cause) on x-axis, dependent (effect) on y-axis"; "x-axis scale is linear"; "Do not plot multiple
  variables on same chart - Single y-axis"; "Don't connect categorical data with lines ... Instead, use column chart";
  "Reflex: don't use a pie chart"; histograms "No gaps btwn adjacent bars"; time series "dates (proportionally
  spaced!)"; tables: "independent variable in left column and dependent variables next", "Minimal vertical lines".
- CS 533 "Art of Data Presentation" (Jain ch. 10-11, https://web.cs.wpi.edu/~claypool/courses/533-S04/slides/presentation.pdf):
  lists "Plotting Quantities without Confidence Intervals", "Non-Zero Origins to Emphasize", "Using Broken Scales in
  Column Charts", "Using a Line Chart instead of Column Chart" and "Presenting too many alternatives on one chart" as
  mistakes. (Jain's numeric caps - about six curves per line chart, ten bars per column chart - are from the book;
  the digits did not survive text extraction of the slides: [unverified from slide].)

#### A4. Tables (tables.html, v1.1, https://web.cs.wpi.edu/~claypool/one-pagers/tables.html)
- "Remove any vertical lines ... A good table will only have three horizontal lines" (booktabs: top/mid/bottom rule).
- "Add extra space between rows"; "often numbers should be aligned on the right. Having equal precision after a decimal
  point"; "Table captions go *above* the table"; "Light gray can be used to separate regions"; "Don't repeat text across
  columns or across rows. Use multi-row and multi-column cells"; "Keep the table on one page."

#### A5. Structure and wording rules (one-pagers)
- Abstract (abstract.html v1.4): 1-2 sentences each of "Broad topic", "Narrower domain", "Problem statement", "Project",
  "Methods", "Results"; "the **most important** paragraph"; "Generally, your abstract should not have figures."
- Introduction (introduction.html v2.2): "Start broad ... Narrow to the specific technology ... Describe challenges ...
  Briefly mention solutions ... Concisely say why those solutions are not sufficient" -> problem statement; then
  "methods ... (think *verbs*)", "results ... (think *nouns*)"; last a 1-paragraph "roadmap". Outline "at the paragraph
  level - think of topic sentences and supporting details."
- Background/Related Work (background-rw.html v1.2): reader "should be told *how* the work is related to your work. Is
  your approach similar/different to them?"; "The layout and structure of the chapter is a contribution"; summarize
  "what is the approach, what were the methods, what did they find"; relevance may be stated "at the end of a
  subsection"; borrowed figures cited in the caption.
- Methodology (methodology.html v1.3): restate problem in 1-2 sentences, "a list of steps up front" with verbs
  ("*Design* a game that isolates a player action. *Implement* a method to gather network traces"), one sub-section per
  step, each with "*design rationale*" ("Why was the range of parameters for evaluation used? What alternatives were
  considered but discarded?"); results "*not* part of the Methodology chapter."
- Experiments/Results/Discussion (writing-full.html v3.4): "independent variables (those that you will vary), dependent
  variables (those you will measure)", "design rationale"; for results "Graphs need to be described, telling the
  ready [sic] what the axes and trendlines/data points are. Especially important is the message".
- Conclusion (conclusion.html v1.4): reminder of domain and problem, then "actually conclude (i.e., not just summarize)";
  "2-4 paragraphs"; "avoid unmeasureable outcomes (opinions) and superlatives".
- Future work (future.html v1.3): short/medium/long term; per item: open with it ("Future work includes doing *XYZ*"),
  say why interesting, sketch how; must "*not* make it look like the best and most interesting parts ... are yet to come".
- Dos and don'ts (dos-donts.html v1.4): "Spell out all contractions"; "Spell out all acronyms at first use"; "References
  with bracket style [] go before the period"; cite a multi-fact source once "after the first sentence"; "Be consistent
  in capitalization across sections headings and captions"; "Avoid passive voice."
- References (references.html v1.8): "be consistent"; full bibliographic info; games cited per CHI PLAY guidance with
  `@Misc` (example: "Nintendo R&D1 and Intelligent Systems. 1994. Super Metroid. Game [SNES]. ... Last played August 2011.")
- Outline (outline.html v1.0): bullets only; notes such as ""Graph of performance versus time" here for any figures";
  "Think of pictures/diagrams ... system architectures, process flow".
- Appendix (appendix.html v1.2): candidates are uncited performance graphs, "full copies of the demographics questions
  and the QoE questions".
- Measurement studies (run-length.html v1.0): choose run length by plotting std. dev. of the per-run metric vs. candidate
  lengths (5..300 s, geometric), N = 20-30 runs (>= 10), knee = shortest L within ~25% of plateau, then take >= 2x knee.
- Experiments (CS 529 "Experiments in Computer Science", https://web.cs.wpi.edu/~cs529/s15/slides/experiments.pdf):
  Observe - Hypothesize - Design - Experiment - Analyze ("mean, confidence intervals, correlation, goodness of fit") -
  Report ("Graphs! Statistical significance!"; "Clarify in writing important - Reproducibility").
- Rebuttal (rebuttal.html v0.9): use the 1AC's concerns "in that exact order"; "Favor brevity and directness".

#### A6. What the authors actually do (local corpus measurements, this study)
Method: scripts in scratchpad `r4_scripts/` (captions.py, figrefs.py, pdffonts.py, render.py) over
`H:\Project Clay\corpus` (286 docs; groups from corpus_index.csv; "recent" = 2015+). Caption text comes from the
corpus extractor (some captions truncated); T-/C- duplicates of the same paper are both counted. Figures were also
inspected visually (rendered pages: QoMEX'25 frametime spikes, FDG'26 platformer spikes, FDG'26 adaptive delay,
i3D'26 graphics/stutter, NOSSDAV'25 500 f/s, MMSys'19 Juke!).

| measure (figure captions) | Claypool 1st-author 2015+ | Tokey 1st-author | other HCI authors ("impostors") 2015+ |
|---|---|---|---|
| figures / tables per paper (mean; median figs) | 8.5 / 2.0 (9) | 7.1 / 1.5 (7) | 11.4 / 0.6 (8) |
| caption length, words (mean / median) | 11.6 / 10 | 14.6 / 9 | 51.5 / 37 |
| captions ending in a period | 84% | 99% | 83% |
| captions containing "versus" | 41% | 35% | 7% |
| captions naming 95% / confidence interval | 0% | 19% | 12% |
| captions that are screenshots/diagrams/apparatus | ~18% | ~41% | n/a |
| captions that are distributions (CDF/box/hist) | 11% | 3% | n/a |

| in-text measure (per 10k words unless noted) | Claypool 1st 2015+ | Claypool lab 2015+ | Tokey 1st | impostors 2015+ |
|---|---|---|---|---|
| verb after "Figure N" | depicts 51%, shows 24% | depicts 35%, shows 28% | shows 56%, presents 5%, plots 5%, depicts 4% | shows 32%, illustrates 9%, depicts 8% |
| "x-axis"/"y-axis" mentions | 9.9 | 6.4 | 5.9 | 0.3 |
| parenthetical "(Figure N)" | 2.1 | 1.3 | 1.4 | 5.0 |
| "the graph(s)" | 2.2 | 2.3 | 4.3 | 0.2 |
| "trendline(s)" | 2.5 | 0.9 | 1.7 | 0.0 |
| "each point" | 1.4 | 0.4 | 1.4 | 0.1 |
| "95% confidence" | 1.6 | 1.1 | 3.4 | 1.0 |
| R^2 / coefficient of determination | 2.6 | 2.5 | 1.7 | 0.5 |
| "left/right/top/bottom graph" | 1.6 | 0.4 | 2.1 | 0.0 |
| "p <" | 1.7 | 2.5 | 2.4 | 8.9 |

Caption templates observed (verbatim examples):
- Claypool: "<Y> versus <X>, grouped by <Z>." ("Selection time versus delay, grouped by target speed."; "Mean
  selection time versus delay; data grouped by target speed."; "Quality of Experience versus delay."); CDF captions
  ("Cumulative distribution functions for user selection time (top) and user accuracy (bottom), clustered by delay
  (milliseconds)."); a 2015 headline style ("Queue Times. Box and whiskers plot of time waiting in queue before match
  begins versus player ranking."); screenshot captions that explain the task ("Puck Hunt. Users click on moving target
  (puck) with mouse cursor (red ball). Game adds delay to mouse input and varies target speeds between each round.").
- Tokey: "<Metric> versus <IV> [for each <factor>]." plus a statistics sentence: "Values are means with 95% confidence
  intervals as error bars." / "Mean with 95% confidence interval."; paired views "(left) ... (right)" ("Player
  experience (QoE) - mean and confidence interval - versus frame rate (left) and frame time (right).").
- The in-text paragraph that follows each graph uses the axes -> data -> message order (Tokey FDG'26: "The x-axes are
  the frametime spike magnitudes and the y-axes are the success rates. Each point is the mean value across all users
  for that condition, shown with a 95% confidence interval." then the finding; Claypool MMSys'19: "For the top graph
  ... the x-axis is the elapsed time ... For both graphs, the y-axis is the cumulative distribution. ... there is a
  clear separation of the trendlines with delay").

Visual style fingerprints:
- Claypool 2012-2019 first-author PDFs embed Helvetica in 95% of papers (vector figures); MMSys'19 figures show the
  gnuplot look: `linespoints`, distinct point types (triangle/square/circle/plus), blue-red-green-brown, legend
  "Delay 50 ---^---" with label left of the line sample, inward ticks mirrored on all four sides, full box, units
  spelled out "(milliseconds)", "(pixels)", y label "Cumulative Distribution".
- Tokey 2024-2026 papers embed no figure fonts (10.8 raster images/paper): figures are matplotlib PNGs (DejaVu Sans,
  default full spines, no grid, framed legend, 1152x864 px = default 6.4x4.8 in at 180 dpi in FDG'26). Numeric IV ->
  line + markers with capped 95% CI error bars, x ticks exactly at tested levels (0, 75, 150, 225 ms), y from 0
  (percent 0-100; QoE axis fixed 1-5); categorical IV -> bars with CI error bars (i3D'26, viridis colors, serif
  fonts matching the body, boxed in-panel labels, shared y); subfigures (a)(b)(c) for one panel per study;
  CDF line plots for distributions; side-by-side left/right pairs (frame rate vs. frame time).
- Typical user-study figure sequence. Claypool delay papers: research-approach diagram -> game screenshot ->
  QoE-prompt screenshot -> lab photo -> base-delay measurement -> CDFs by condition -> metric versus IV grouped by
  second factor -> model fits -> comparison with prior games -> QoE versus delay. Tokey: concept diagram (latency
  timeline) -> game screenshot -> system-latency measurement -> metric versus IV (95% CI) -> QoE versus IV ->
  acceptability versus QoE -> comparison with prior work.

### C. CHI PLAY full papers (PACMHCI GAMES track) - most recent complete cycle: CHI PLAY 2026

Source: "Full Papers - CHI PLAY 2026", https://chiplay.acm.org/2026/full-papers/ (live site is behind a Cloudflare
check for scripted clients; read via the Wayback Machine snapshot
https://web.archive.org/web/20260207124407/https://chiplay.acm.org/2026/full-papers/). A CHI PLAY 2027 call was not
found on 2026-12-03 (one web search, one timed-out archive query); the 2026 rules below are the baseline, and 2023-2026
calls all used a February deadline, so expect about mid-February 2027 [unverified].
- Venue/publication: "Papers are published in the ACM Journal PACMHCI, in the GAMES track, and accepted papers are
  invited to present at the CHI PLAY conference series." CHI PLAY 2026 was in York, UK, Nov 2-5, 2026. Decisions:
  Accept with Minor Revisions / Revise and Resubmit (6 weeks to revise) / Reject.
- 2026 dates (AoE): submission Feb 18, 2026; notifications Apr 15; revisions Jun 3; final notifications Jul 2.
  Submission via PCS 2.0 (Society "SIGCHI", Conference/Journal "CHI PLAY").
- Template: "ACM Journals Primary Article Template found here: https://dl.acm.org/journal/pacmhci/submission-templates".
  Overleaf: "As PACM HCI Games Track is a journal, click on the ACM Journals Primary Article Template" ... "Please use
  the "review" and "anonymous" styles: \documentclass[manuscript,review,anonymous]{acmart}" ("The review option adds
  line numbers"; "anonymous option replaces the authors section for "ANONYMOUS AUTHOR(S)"").
- Length: "No minimum or maximum page length ... Typical papers are under 10,000 words, or about 17-20 pages in the single
  column ACM Master Article Template, excluding references, figure/table captions, and appendices. Papers that are
  widely over the typical length (i.e., above 12,000 words) will be examined carefully". (Compare CHI 2027:
  "Submissions between 5000 and 8000 words are encouraged", abstract <= 150 words, https://chi2027.acm.org/authors/papers/.)
- Anonymity: remove names, affiliations and identifying grant information; check "the front page, headers and footers,
  and the Acknowledgement section"; self-citation as "Prior work by [non-attributable reference to authors'
  publication]" instead of "In our prior work."; supplementary material must be anonymized; preprints allowed.
- Contribution type chosen in PCS: "Empirical-Quantitative, e.g., quantitative user studies, statistical methods, data
  modelling" is the type for a lab user study with quantitative measures (secondary: Empirical-Mixed Methods only if
  qualitative data are analyzed).
- Video figure: "mandatory for submissions that draw from custom-built games or systems that are not freely available"
  ... "applies to submissions that contribute systems ... and those that study systems (i.e., empirical work)" ...
  "no more than three minutes long"; a playable build is encouraged. -> A study run on a custom test game needs a
  <= 3 min anonymized video figure (or enough detail in the text) or the paper risks desk rejection.
- Generative AI: use "is permitted, but all authors are responsible for the content ..., the use of the tools must be
  disclosed (e.g., in the acknowledgements), and the tool cannot be listed as an author." "We will reject work with
  fabricated citations at any point". -> Project Clay output must (1) carry an AI-use disclosure the authors approve and
  (2) never emit a reference that is not in a verified .bib.
- Human participants: the PCS form asks how participants were selected, consent, treatment, data sharing (ACM policy on
  research involving human participants).
- Desk-reject triggers that matter for the writer: wrong template, non-anonymized, "very sloppy" formatting/typos,
  "insufficiently contextualized in the body of existing HCI Games and wider HCI literature", "analyses are insufficient
  to validate the stated claims", contribution too small for the length.

### B. Figure conventions for HCI / games / QoE user-study papers

#### B1. Error bars and confidence intervals
- Cumming & Finch (2005), "Inference by Eye: Confidence Intervals and How to Read Pictures of Data", American
  Psychologist 60(2):170-180 (record: https://sci.utah.edu/~kpotter/Library/Papers/cumming:2005:CIRP/index.html) give
  seven "rules of eye". The ones the writer needs, as summarized by secondary sources seen this session (APS Student
  Notebook https://www.psychologicalscience.org/?p=31721; Cambridge CBU stats FAQ
  https://imaging.mrc-cbu.cam.ac.uk/statswiki/FAQ/cis): for two independent means with 95% CIs, overlap of about half
  the average margin of error (about a quarter of the full CI length) corresponds to p ~ .05, and CIs that just touch
  correspond to p ~ .01. Conditions (n >= 10 per group, margins within a factor of 2) and the exact rule numbering are
  from memory [unverified]. Their first rule - state what the bars are - matches the target captions ("Values are means
  with 95% confidence intervals as error bars.").
- Repeated measures: per-condition CIs say little about within-subject differences (Cumming & Finch's rule on paired
  data [unverified wording]); Claypool/Tokey studies are within-subjects (every player plays every condition), so the
  text must not claim "significant" from bar overlap; significance comes from the test (ANOVA/mixed model), which the
  target authors report sparingly ("A one-way ANOVA confirmed a strong effect of spike magnitude on QoE, F(3, 1152) =
  431.55, p < 0.001.", Tokey FDG'26).
- Belia, Fidler, Williams & Cumming (2005, Psychological Methods; record
  https://sci.utah.edu/~kpotter/Library/Papers/belia:2005:RMCI/index.html) found researchers misread CI and SE bars -
  another reason to name the bar type in every caption. Cumming (2009, Statistics in Medicine), "Inference by eye:
  Reading the overlap of independent confidence intervals" refines the overlap/p relation.

#### B2. Bar vs. point/line charts
- Weissgerber, Milic, Winham & Garovic (2015), "Beyond bar and line graphs: time for a new data presentation paradigm",
  PLoS Biology 13(4):e1002128, doi:10.1371/journal.pbio.1002128 (https://pubmed.ncbi.nlm.nih.gov/25901488/): bar and
  line graphs of means hide the distribution of continuous data; for small samples show the points (univariate
  scatter) or the distribution.
- Claypool's own rules give the same selection logic in his words: "Don't connect categorical data with lines ...
  Instead, use column chart"; for distributions "consider a box and whiskers plot or a cumulative distribution
  function" instead of a histogram; never pie charts; one y-axis per chart (A1, A3).
- Practice in the target corpus (A6): numeric IV (latency ms, frame rate f/s, spike magnitude ms) -> points joined by
  lines with 95% CI bars at the tested levels; categorical IV (graphics setting, action type, algorithm) -> bars with CI
  bars, or lines across categories when the categories are ordered; distributions -> CDF; relationships -> scatter or
  binned means with a least-squares fit and R^2.

#### B3. How QoE is measured and plotted
- ITU-T P.910 (10/2023), "Subjective video quality assessment methods for multimedia applications"
  (https://www.itu.int/dms_pubrec/itu-t/rec/p/T-REC-P.910-202310-I!!TOC-HTM-E.htm): non-interactive methods - ACR, DCR/
  DSIS, CCR/DSCS, pair comparison, SAMVIQ - plus a clause on mandatory reporting of results. The five-level ACR labels
  (5 Excellent, 4 Good, 3 Fair, 2 Poor, 1 Bad) and the MOS = mean rating per condition are standard ITU usage
  [labels not re-read this session].
- ITU-T P.809 (06/2018), "Subjective evaluation methods for gaming quality" (summary
  https://www.itu.int/dms_pubrec/itu-t/rec/p/T-REC-P.809-201806-I!!SUM-HTM-E.htm): passive (viewing-and-listening) tests
  when the impairment does not affect interaction; interactive tests (participants play) when interaction quality,
  playing quality, immersion or flow are studied; lists questionnaires for flow and immersion. Overview: SIGMM Records,
  "ITU-T Standardization Activities Targeting Gaming Quality of Experience" (https://records.sigmm.org/?p=10193).
- Hossfeld, Heegaard, Varela & Moller (2016), "QoE beyond the MOS: an in-depth look at QoE via better metrics and their
  relation to MOS", Quality and User Experience 1(1):2; definitions in arXiv:1607.00321 ("Formal Definition of QoE
  Metrics", https://arxiv.org/pdf/1607.00321): SOS (std. dev. of opinion scores), acceptability P(U > theta), %GoB
  (good or better), %PoW (poor or worse). This backs the target authors' "Fraction acceptable versus QoE" and
  "Mapped acceptability versus frametime spikes" figures.
- Target-author QoE practice (corpus, A6): single 1-5 rating after each round, labeled in the paper's own terms
  ("visual smoothness (1-low to 5-high), which we call QoE"; "1 = Very Choppy, 5 = Very Smooth"), plotted as mean QoE
  per condition with 95% CI bars, y-axis fixed to the scale range [1, 5]; plus a yes/no acceptability question mapped
  to QoE bins (0.5-wide bins, mean +- 95% CI); R^2 of linear/exponential fits reported in a table or the text.

#### B4. Color-blind-safe palettes (verified in local matplotlib 3.11.2 style files)
- Okabe & Ito "Color Universal Design" order, shipped as `seaborn-v0_8-colorblind`: 0072B2, 009E73, D55E00, CC79A7,
  F0E442, 56B4E9 (yellow F0E442 is weak on white; do not use it for thin lines).
- Petroff (2021, rev. 2024), "Accessible Color Sequences for Data Visualization", arXiv:2107.02270
  (https://arxiv.org/abs/2107.02270v3): 6/8/10-color sequences; matplotlib >= 3.10 ships `petroff10`, 3.11 adds
  `petroff6`/`petroff8` (https://matplotlib.org/3.11.0/gallery/style_sheets/petroff10.html). petroff6 = 5790fc,
  f89c20, e42536, 964a8b, 9c9ca1, 7a21dd.
- `tableau-colorblind10`: 006BA4, FF800E, ABABAB, 595959, 5F9ED1, C85200, ...
- Paul Tol's "bright"/"high-contrast" schemes are what SciencePlots calls `bright` ("color blind safe") and
  `discrete-rainbow-<n>` (README, B5).
- SIGCHI accessibility guide: "Don't rely only on colour ... use different shapes and patterns" (B6) - the same rule
  as Claypool's "color *and* shape".

#### B5. Replicating a plotting look in matplotlib
- matplotlib 3.11.2 defaults (local `rcParamsDefault`): figure.figsize [6.4, 4.8]; figure.dpi 100; savefig.format png;
  font.family sans-serif (DejaVu Sans); font.size 10; axes.labelsize/xtick.labelsize "medium"; axes.linewidth 0.8; all
  four spines on; axes.grid False; legend.frameon True, framealpha 0.8, edgecolor 0.8, fancybox True, loc "best";
  lines.linewidth 1.5; lines.markersize 6; errorbar.capsize 0 (so caps in the target figures are set per call);
  ticks "out", no top/right ticks; pdf.fonttype 3 (Type 3 fonts - set 42 for TrueType); axes.xmargin 0.05.
- rcParams that decide whether a figure "looks like" a target (ordered by visual impact): figure.figsize (aspect and
  physical width, which sets apparent font size once LaTeX scales it); font.family/font.serif/font.sans-serif and
  font.size; axes.labelsize, xtick/ytick.labelsize, legend.fontsize; axes.prop_cycle (color + marker + linestyle
  cycler); lines.linewidth, lines.markersize, errorbar.capsize; axes.spines.top/right; xtick/ytick.direction, xtick.top,
  ytick.right, *.major.size; axes.grid and grid.*; legend.frameon/framealpha/edgecolor/fancybox/loc/handlelength;
  axes.xmargin/ymargin (+ explicit set_ylim(0, ...)); savefig.dpi/format/bbox ("tight"); pdf.fonttype 42 (embedded
  TrueType, needed for TAPS/IEEE font checks); text.usetex/mathtext.fontset (serif math).
- SciencePlots (J. D. Garrett, Zenodo doi:10.5281/zenodo.4106649; README
  https://github.com/garrettj403/SciencePlots): styles `science`, `ieee` (one-column width, "readable when printed in
  black and white"), `nature` (sans-serif), `no-latex`, `notebook`, color cycles `bright` ("color blind safe"),
  `high-vis`, `discrete-rainbow-<n>`; since v2.0.0 needs `import scienceplots`; "SciencePlots requires Latex".
  Decision consequence: do not depend on it (Tectonic gives no `latex` binary for usetex); copy the idea - a small
  stack of .mplstyle files combined with plt.style.use([...]).

#### B6. Accessibility: figure descriptions (alt text)
- SIGCHI "Accessibility Guide for Authors" (last update 2024-08-15,
  https://sigchi.org/resources/guides-for-authors/accessibility/): "Provide a text description for all figures. Figure
  descriptions are different to figure captions ... Do not simply repeat the caption."; LaTeX: `\Description{...}` in
  every figure environment ("not automatically included in exported PDFs ... automatically included in the final HTML
  version generated by the TAPS process"); "Create every table as a real table, not an image"; equations as markup;
  "Don't rely only on colour"; for LaTeX PDFs, accessibility metadata is added afterwards (Acrobat) where needed.
- SIGACCESS "Describing Figures" (https://www.sigaccess.org/welcome-to-sigaccess/resources/describing-figures/):
  "Keep the description as short as possible"; "Make the first sentence a 'title' less than 125 characters long";
  "Go from general to more specific details"; "Use the same writing style and terminology as the main text"; "Don't
  repeat information that is already in the text"; "Write out abbreviations and symbols in full"; "Only mention color
  if the specific colors are important". For graphs: "give a brief description including the title and axis labels
  and mention trends not already described in the text. For simple charts, state the actual data points." Model
  example: "Line graph showing number of pauses from 0 to 350 on the Y axis against % of movement from 0 to 100 in
  increments of 5 on the X axis. Four lines are shown. ..." Photos: "describe the subject and the location or setting".

## DECISIONS for Project Clay

D1. Spread on every mean. Each plotted mean carries a capped 95% confidence interval, the text names the bar type once per
    figure, and the student caption adds "Mean with 95% confidence interval." (Claypool G1; Cumming & Finch; Belia et al.).
    Built in `skill/lexiclay/modules/04-figures-tables.md` (rule Q2, Q8) and in `skill/lexiclay/scripts/clayplot.py`
    (`line_ci` draws `ax.errorbar` with the CI; student `errorbar.capsize` 3, advisor 2). Within-subject bar overlap is
    never used to claim significance; the test is.

D2. Chart choice by data shape. Numeric IV -> points at the tested levels joined by lines; unordered categories ->
    bars or unjoined points; distributions -> CDF or box plot, never a histogram by default; never a pie chart, never two
    y-axes; a log axis only for a heavy-tailed CCDF. Built as the decision table (Section 3) and "Never draw" list in
    `skill/lexiclay/modules/04-figures-tables.md`; `clayplot.py` supplies `cdf`, `grouped_bars`, `small_multiples`, `fit_line`.

D3. Axes start at zero or at the scale range. Fixed y ranges (0-100 percent, 0-1 fractions, 1-5 QoE) even when the effect
    looks small; x ticks exactly at the tested levels; every axis label has measure and unit. Built as Q3, Q4, Q6 in
    `skill/lexiclay/modules/04-figures-tables.md`; `clayplot.labels` sets the limits (integer ticks for 1-5, steps of 20
    for 0-100) and `line_ci` sets `xticks_at_levels`.

D4. Claypool's graph rules as checkable items. His 14 graph rules (G1-G14) and the Jain checklist are kept as a table with
    "how an agent checks it" and as a per-figure question list. Built in Section 13 of
    `skill/lexiclay/modules/04-figures-tables.md`; the checker side covers the machine-checkable ones (see D8, D9).

D5. Two plotting looks, no third-party style package. The student look (DejaVu Sans, framed legend, outward ticks, color
    plus marker per series, 6.4 x 4.0 in) is the default; the advisor look (Helvetica-like, inward mirrored ticks, no legend
    frame, gnuplot colors and markers, 5.0 x 3.5 in) is for the advisor as first author. Built as `STUDENT_RC`, `ADVISOR_RC`,
    `SERIES`, `GNUPLOT`, `GNU_MARKERS` and `use_style` in `skill/lexiclay/scripts/clayplot.py`; SciencePlots is not
    imported anywhere (it needs a `latex` binary, which Tectonic does not give).

D6. Vector output with embedded fonts. Plots are saved as PDF and PNG with `pdf.fonttype` 42 so TrueType fonts embed
    (the Type 3 default fails publisher font checks); `savefig.dpi` 300. Built in `STUDENT_RC`/`ADVISOR_RC` and `save()` in
    `skill/lexiclay/scripts/clayplot.py`. The marker flags raster plots ("export plots as vector graphics") in
    `marker/claymark/figures.py` (`raster_share`) and `marker/claymark/mark.py`.

D7. Captions and in-text reading. No title inside a plot; the caption is a sentence-case noun phrase "{DV} versus {IV}."
    ending in a period (Claypool 84%, student 99% of captions); each figure is introduced as "Figure N shows ...", then axes,
    data, message. Built as Q7-Q10 and Sections 10-11 of `skill/lexiclay/modules/04-figures-tables.md`. The marker measures
    caption length and the final period per float in `marker/claymark/figures.py` (`caption_words`, `caption`) and
    `marker/claymark/mark.py`.

D8. Figure-reference rules in the evaluator. "Fig. 3" in running text, "as shown in Figure 3" and figures never cited are
    warnings, because both authors write "Figure N shows ...". Built as FIG-REF-001, FIG-REF-002 and FIG-REF-003 in
    `scripts/build_rules.py` (level SHOULD, severity warning).

D9. Font size of figure text (G7). The marker compares the smallest text inside each figure with the threshold
    `label_min_pt` and reports it against the caption size. Built in `marker/claymark/figures.py` (`label_min_size`,
    `caption_size`) and `marker/claymark/mark.py`.

D10. Tables and accessibility. Tables use booktabs with three horizontal rules, no vertical rules, caption above, units in
    the header (Claypool "tables"; SIGCHI "real table, not an image"). Every figure gets a `\Description{...}` written by the
    SIGACCESS rules (not a copy of the caption), and a color-blind-safe set (Okabe-Ito, Petroff alternative) is used when
    more than 3 series are needed. Built as Q13 and Sections 12 and 14 (14.3 alt text, template at line 531 `\Description{TODO}`)
    of `skill/lexiclay/modules/04-figures-tables.md`.

## References

The links below were not re-checked on 2026-12-14; they are as given inline in the text above. Tags: [web] = seen when the
report was written; [unverified] = no link given, not confirmed.
- Claypool, M. One-Pagers index (linked from https://web.cs.wpi.edu/~claypool/misc/); pages at https://web.cs.wpi.edu/~claypool/one-pagers/<name>.html: graphs, graph-checklist, tables, abstract, introduction, background-rw, methodology, writing-full, conclusion, future, dos-donts, references, outline, appendix, run-length, rebuttal. [web]
- "Good Graphs and Charts" (v1.2). https://web.cs.wpi.edu/~claypool/one-pagers/graphs.html [web]
- Graph checklist (v1.1; after Jain 1991, Box 10.1). https://web.cs.wpi.edu/~claypool/one-pagers/graph-checklist.html [web]
- Tables (v1.1). https://web.cs.wpi.edu/~claypool/one-pagers/tables.html [web]
- IMGD 2905 "Data Analysis for Game Development" course page. https://web.cs.wpi.edu/~imgd2905/d24/ [web]
- IMGD 2905 Project 1. https://web.cs.wpi.edu/~imgd2905/d24/projects/proj1/index.html [web]
- IMGD 2905 "Presenting Data" slides. https://web.cs.wpi.edu/~imgd2905/d24/slides/present-data.pdf [web]
- IMGD 2905 worked analysis example. https://web.cs.wpi.edu/~imgd2905/d20/samples/analysis-example.html [web]
- CS 529 "Multimedia Networking" course page. https://web.cs.wpi.edu/~cs529/s15/ [web]
- CS 529 Project 1b. https://web.cs.wpi.edu/~cs529/s15/projects/proj1b/index.html [web]
- CS 529 "How to Give a Talk" slides. https://web.cs.wpi.edu/~cs529/s15/slides/talk-on-talk.pdf [web]
- CS 529 "Experiments in Computer Science" slides. https://web.cs.wpi.edu/~cs529/s15/slides/experiments.pdf [web]
- CS 533 course page. https://web.cs.wpi.edu/~claypool/courses/533-S04/ [web]
- CS 533 "Art of Data Presentation" slides. https://web.cs.wpi.edu/~claypool/courses/533-S04/slides/presentation.pdf [web]
- Jain, R. (1991). The Art of Computer Systems Performance Analysis. Wiley. (Box 10.1; ch. 10-11.) [unverified]
- Full Papers - CHI PLAY 2026. https://chiplay.acm.org/2026/full-papers/ ; Wayback snapshot https://web.archive.org/web/20260207124407/https://chiplay.acm.org/2026/full-papers/ [web]
- ACM PACMHCI submission templates. https://dl.acm.org/journal/pacmhci/submission-templates [web]
- CHI 2027 papers call. https://chi2027.acm.org/authors/papers/ [web]
- Cumming & Finch (2005). Inference by Eye: Confidence Intervals and How to Read Pictures of Data. American Psychologist 60(2):170-180. https://sci.utah.edu/~kpotter/Library/Papers/cumming:2005:CIRP/index.html [web]
- APS Student Notebook on inference by eye. https://www.psychologicalscience.org/?p=31721 [web]
- Cambridge MRC CBU statistics FAQ on confidence intervals. https://imaging.mrc-cbu.cam.ac.uk/statswiki/FAQ/cis [web]
- Belia, Fidler, Williams & Cumming (2005). Researchers misunderstand confidence intervals and standard error bars. Psychological Methods. https://sci.utah.edu/~kpotter/Library/Papers/belia:2005:RMCI/index.html [web]
- Cumming (2009). Inference by eye: Reading the overlap of independent confidence intervals. Statistics in Medicine. [unverified]
- Weissgerber, Milic, Winham & Garovic (2015). Beyond bar and line graphs: time for a new data presentation paradigm. PLoS Biology 13(4):e1002128. https://pubmed.ncbi.nlm.nih.gov/25901488/ (doi:10.1371/journal.pbio.1002128) [web]
- ITU-T P.910 (10/2023). https://www.itu.int/dms_pubrec/itu-t/rec/p/T-REC-P.910-202310-I!!TOC-HTM-E.htm [web]
- ITU-T P.809 (06/2018), summary. https://www.itu.int/dms_pubrec/itu-t/rec/p/T-REC-P.809-201806-I!!SUM-HTM-E.htm [web]
- "ITU-T Standardization Activities Targeting Gaming Quality of Experience", SIGMM Records. https://records.sigmm.org/?p=10193 [web]
- Hossfeld, Heegaard, Varela & Moller (2016). QoE beyond the MOS. Quality and User Experience 1(1):2. [unverified]; "Formal Definition of QoE Metrics", arXiv:1607.00321. https://arxiv.org/pdf/1607.00321 [web]
- Petroff (2021, rev. 2024). Accessible Color Sequences for Data Visualization. arXiv:2107.02270. https://arxiv.org/abs/2107.02270v3 [web]
- matplotlib 3.11 petroff10 style sheet. https://matplotlib.org/3.11.0/gallery/style_sheets/petroff10.html [web]
- Okabe & Ito, Color Universal Design palette (as shipped in matplotlib `seaborn-v0_8-colorblind`). [unverified]
- Garrett, J. D. SciencePlots. doi:10.5281/zenodo.4106649; https://github.com/garrettj403/SciencePlots [web]
- SIGCHI Accessibility Guide for Authors (2024-08-15). https://sigchi.org/resources/guides-for-authors/accessibility/ [web]
- SIGACCESS, Describing Figures. https://www.sigaccess.org/welcome-to-sigaccess/resources/describing-figures/ [web]
