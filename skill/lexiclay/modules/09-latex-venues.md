# Module 09: LaTeX and venues

Purpose: tell the agent which document class, caption form, heading style and reference style each venue of these authors uses.
Purpose: give the CHI PLAY full-paper rules (length, anonymization, metadata), the preamble, float LaTeX and BibTeX hygiene the papers need.
Purpose: give the build route (Tectonic, Overleaf zip), common build errors and a final checklist. Template files: `templates\chiplay\`.

Cross-references: 05-structure (sections and moves), 04-figures-tables (what a figure shows), 06-voice (number words), 08-related-work
(citation use), 10-avoid-tells, 11-revise (ClayValuator, scripts/check_paper.py).

## Contents

1. Venues and classes
2. Caption, label and reference forms per venue family
3. CHI PLAY full papers: rules
4. Anonymized review copy
5. Required ACM metadata
6. Preamble and packages
7. Units, numbers and references in LaTeX
8. Figure and table LaTeX (student look)
9. Bibliography
10. Building: Tectonic, Overleaf zip, errors and fixes
11. The CHI PLAY template folder
12. Checklist

---

## 1. Venues and classes

The bundle lists the venues but not the preamble of each paper. The class per venue below is the venue's public template family
(inferred from venue names, except where a caption convention in the bundle confirms it). Always start from the venue's own template.

| Venue family | Papers in the bundle (examples) | Class | Evidence |
|---|---|---|---|
| CHI PLAY (PACMHCI, GAMES track) | C-Conf-2020_reaction-time, C-Conf-2020_skill | `acmart` journal form: `manuscript,review,anonymous` for review | R4 part C |
| FDG | T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sh, T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qua, demos | `acmart` (conference form `sigconf`, inferred) | T-FDG-2024 demo: caption below figure, above table (ACM) |
| MMSys, NOSSDAV (ACM) | C-Conf-2024_frame-variation-mmsys-24, T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Pla | `acmart` `sigconf` (inferred) | venue is ACM |
| ACM CHI | C-Conf-2023_frame-variation-chi-23 | `acmart` `sigchi` or `sigconf` (inferred) | venue is ACM |
| TOMM (journal) | C-Jour-2026_fps-500-tomm-26 | `acmart` `acmsmall` or `acmtog` journal form (inferred) | captions "Fig. N." / "Table N." |
| QoMEX | T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Fra, T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studi | `IEEEtran` conference | captions "Fig. N:" and "TABLE N:" |
| IEEE conferences (CoG, LCN, WoWMoM, CCNC, ICNC, LANMAN, ICC) | C-Conf-2024_lag-vr-pc-tab-cog-24, C-Conf-2027_drain-ccnc-27 | `IEEEtran` conference (inferred) | venue is IEEE |
| i3D 2026 | T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutt | `acmart` (inferred) | ACM-sponsored |
| IARIA, HICSS, NetDev, workshops, technical reports | C-Conf-2019_bbr, C-Conf-2020_eeq, C-TR-2025_25-02-reflex-an-open-source-tool-for-measuring | venue template; not in the student's priority set | none |

Rules:
- Student: the three priority families are ACM `acmart`, IEEE `IEEEtran`, and the CHI PLAY manuscript-review form. When the target
  venue is unknown, ask for it; if no answer, default to the CHI PLAY template in section 11 (it is the form of a full user-study paper).
- Advisor: his lab's papers use the same ACM and IEEE classes. Technical reports (WPI-CS-TR series) use a plain report form (inferred); this
  module does not cover them.
- Never mix classes. One `\documentclass`. Do not hand-set margins, fonts or `\vspace` to fit pages. Change content, not the class.
- Page limits belong to the call for papers, not to this module. Read the venue's call and write the limit into the plan before drafting
  (module 05 gives section budgets).

## 2. Caption, label and reference forms per venue family

| Item | ACM `acmart` (FDG, MMSys, NOSSDAV, TOMM, CHI PLAY) | IEEE `IEEEtran` (QoMEX and other IEEE) |
|---|---|---|
| Figure caption label | "Figure N:" in the sigconf and manuscript forms (class default); TOMM prints "Fig. N." (C-Jour-2026_fps-500-tomm-26) | "Fig. N:" |
| Table caption label | "Table N:" ("Table N." in TOMM) | "TABLE N:" with Roman numerals (T-QoMEX-2025-Timing-Matters) |
| Figure caption position | below the figure | below the figure |
| Table caption position | above the table | above the table |
| Heading numbering | arabic: 1, 1.1, 1.1.1 | arabic section numbers; subsections lettered "A." in IEEEtran (inferred) |
| Heading case | Title Case for `\section`, sentence-like Title Case for subsections as the class sets it | `\section` printed in small caps by the class; do not retype in capitals |
| Reference style | numbered `[1]` with ACM-Reference-Format | numbered `[1]` with IEEEtran.bst |
| In-text float mention | write "Figure N" / "Table N" in full | write "Figure N" in full in the body (T-QoMEX-2025-Timing-Matters: "(see Figures 2 and 3)") |

Rules that hold for both:
- The class prints the label. Write only the caption text after `\caption{`. Never type "Figure 3:" yourself.
- The body text writes "Figure N" and "Table N" in full, even where the caption label is abbreviated (C-Jour-2026_fps-500-tomm-26: text
  always writes "Figure N" / "Table N" in full, often as the first words of a paragraph).
- Write "Figures 2 and 3" for two floats, with `Figures~\ref{fig:a} and~\ref{fig:b}`.
- Every float is cited in the text before or on the page where it appears, and narrated in prose, not only pointed to
  (T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s).
- Caption text: a title-like noun phrase that ends in a period, then full explanatory sentences, sometimes a takeaway sentence
  (C-Jour-2026_fps-500-tomm-26). Details of caption wording are in module 04; this module only fixes the LaTeX.
- Panel references: "the graph on the left/right" or "Figure 9a" (C-Jour-2026_fps-500-tomm-26). Use the one form per paper, not both.
- Float width: in the TOMM paper every float is full width except one. In the FDG demo paper all labels are drawn inside the
  images (no subfigure letters, no legends in LaTeX).
- Float order: floats sit after their first mention (C-Jour-2026_fps-500-tomm-26). Place the `\begin{figure}` after the paragraph
  that first cites it.

---

## 3. CHI PLAY full papers: rules

Source: R4 part C, call for CHI PLAY 2026 full papers (baseline; a 2027 call was not found, expect a mid-February deadline, unverified).

Venue and track:
- Papers are published in the journal PACMHCI, GAMES track, and accepted papers are invited to present at the conference.
- Review decisions: Accept with Minor Revisions, Revise and Resubmit (6 weeks to revise), Reject.
- Submission is through PCS 2.0 (Society SIGCHI, Conference/Journal CHI PLAY).
- 2026 dates (AoE): submission Feb 18, notifications Apr 15, revisions Jun 3, final notifications Jul 2. Do not hard-code dates in a paper.

Template:
- Use the ACM Journals Primary Article Template (dl.acm.org/journal/pacmhci/submission-templates). On Overleaf choose that template, since
  PACM HCI Games Track is a journal.
- Review copy: `\documentclass[manuscript,review,anonymous]{acmart}`. `review` adds line numbers; `anonymous` replaces the author block with
  "ANONYMOUS AUTHOR(S)".
- Wrong template is a desk-reject trigger. Do not use `sigconf` for a CHI PLAY submission.

Length:
- No minimum or maximum. Typical papers are under 10,000 words, about 17-20 pages in the single-column manuscript form, excluding
  references, figure and table captions, and appendices.
- Above 12,000 words the paper is examined carefully. Target 7,000-9,000 words for a three-experiment-or-fewer user study (inferred from the
  "under 10,000" norm; the student's own CHI PLAY papers are conference-length, so budget with module 05 and scale up).
- Abstract: the CHI 2027 call asks for at most 150 words. CHI PLAY gives no cap in the bundle. Student default: 150-200 words (inferred).
- Do not pad to reach 17 pages. Contribution too small for the length is a desk-reject trigger.

Contribution type chosen in PCS:
- Empirical-Quantitative (quantitative user studies, statistics, data modelling) is the type for a lab user study with measures such as
  performance and QoE ratings. Add Empirical-Mixed Methods only if qualitative data are analysed.

Video figure:
- Mandatory for submissions drawn from custom-built games or systems that are not freely available, empirical studies of such systems included.
  At most three minutes. A playable build is encouraged.
- Student default: the study game is a custom Unity first-person shooter, so plan an anonymized video figure of at most 3 minutes, or
  describe the game in enough detail in the text (state which in the cover note). Never put a video link that reveals the lab.

Generative-AI disclosure:
- Use is permitted, all authors are responsible for the content, the tool cannot be an author, and the use must be disclosed
  (for example in the acknowledgements). Fabricated citations lead to rejection at any point.
- For an anonymous review copy, the acknowledgements section is absent (section 4). Put the disclosure in the PCS form and in the
  camera-ready acknowledgements, and tell the authors to approve the wording (inferred reading of the two rules together).
- Cite only keys that exist in a verified `refs.bib`. Never invent a reference, DOI, page range or author list.

Human participants:
- The PCS form asks how participants were selected, consent, treatment and data sharing. The Methods section must already state: recruitment,
  number, age and gender summary, consent and ethics approval wording, compensation (module 01 gives the protocol content).

Desk-reject triggers the writer can control:
- wrong template; non-anonymized text; very sloppy formatting or typos;
- related work that does not place the paper in HCI Games and the wider HCI literature (module 08);
- analyses too thin to support the claims (module 03);
- contribution too small for the length.

## 4. Anonymized review copy

Preamble:
```latex
\documentclass[manuscript,review,anonymous]{acmart}
```
Checks, in order:
1. `\author{...}`, `\affiliation{...}` and `\email{...}` are hidden by `anonymous`. Keep one placeholder block so the class compiles
   (template section 11). Do not delete the `\author` command.
2. Front page, running heads, footers: no names, no institution, no grant numbers. `\acmYear`, `\acmDOI`, `\copyrightyear` stay at the
   template defaults for review.
3. No `\begin{acks}` block. Remove the acknowledgements section entirely, grants included.
4. Self-citation in the third person. Student:
   - Write "Prior work by [anonymized]~\cite{key} found {finding}." The call's own form is "Prior work by [non-attributable
     reference to authors' publication]". The bib entry for the authors' directly related paper reads author `Anonymous`, title `Anonymous`.
   - Never write "In our prior work", "our earlier study", "we previously showed" about a paper the reviewers can identify.
   - Papers by the lab that are not the same system or data may be cited as any other work, by surname and `et al.`; if reviewers
     could infer the authors from the pair, use the anonymized form (inferred).
5. No identifying URLs: no lab site, no GitHub or GitLab repository, no personal page, no Overleaf or OSF link that shows an owner.
   Write "(link withheld for review)" or host an anonymized repository.
6. Supplementary material is anonymized too. Preprints are allowed, but do not cite one that reveals the authors.
7. File and figure names, PDF metadata and image text: no author names in figure files, screenshots, game logos or watermarks.
8. `python scripts/check_paper.py <paper_dir> --authors "Name One" "Name Two"` must report no anonymity error (module 11).
9. The Unity game name may identify the lab. If the game is custom and known, describe it by genre and mechanics, and give its name only
   in the camera-ready (inferred).

Camera-ready switch (after acceptance, only on the authors' request): change the class options to the ACM final form
(the PACMHCI template default), restore `\author`, affiliations, `\begin{acks}`, the rights block with the real DOI, and the video link.

---

## 5. Required ACM metadata

All in the preamble or just after `\begin{document}`, in this order: `\title`, `\author`, `\begin{abstract}`, `\begin{CCSXML}`,
`\ccsdesc`, `\keywords`, `\maketitle`.

```latex
\begin{CCSXML}
<ccs2012>
 <concept>
  <concept_id>10003120.10003121.10011748</concept_id>
  <concept_desc>Human-centered computing~Empirical studies in HCI</concept_desc>
  <concept_significance>500</concept_significance>
 </concept>
</ccs2012>
\end{CCSXML}
\ccsdesc[500]{Human-centered computing~Empirical studies in HCI}
\keywords{video games, latency, frame rate, user study, quality of experience}
```
- Use 2 to 4 `\ccsdesc` entries. The concept id above must be checked against the ACM CCS generator (dl.acm.org/ccs) before use; do not
  guess other ids. Mark the entries `% TODO verify` only in a draft, and remove the comment before the check script runs.
- `\keywords{...}`: 4 to 7 terms, lowercase, comma-separated, one of them the game genre or the main factor (inferred).
- Rights block: the template carries `\setcopyright`, `\copyrightyear`, `\acmYear`, `\acmDOI`, `\acmJournal{PACMHCI}`, `\acmVolume`,
  `\acmNumber`, `\acmArticle`, `\acmMonth`. Leave all at the template placeholders in the review copy. Do not invent a DOI.
- Abstract goes before `\maketitle`. No citations and no `\ref` in the abstract.
- Optional but recommended for CHI-family venues: `\begin{teaserfigure}` only if it helps; the student papers in the bundle do not show one (inferred).

Figure descriptions (alt text):
- Every `figure` environment in an `acmart` paper carries `\Description{...}` after `\caption`. The ACM build warns on a missing one.
- Write 1 to 3 sentences that say what the plot shows, axes with units, and the trend, without the statistics: "Line plot of player
  score against frame rate from 15 to 500 f/s, rising steeply to 60 f/s and flattening above." (form only, not a paper's data).
- Describe images drawn inside the figure (FDG demo figures: all labels are in the image) by their content, left to right.
- `\Description` is not the caption. Do not repeat the caption sentence.
- Tables need no `\Description`.

---

## 6. Preamble and packages

`acmart` loads `hyperref`, `graphicx`, `booktabs`, `amsmath`, `natbib`-compatible citation commands and `microtype` itself. Do not reload
them; do not pass options to `hyperref` through `\usepackage`.

CHI PLAY / FDG / MMSys form (after `\documentclass`, before `\begin{document}`):
```latex
\usepackage{booktabs}          % harmless if acmart already loads it
\usepackage{graphicx}          % harmless duplicate; omit if the build warns
\usepackage{siunitx}           % ONLY if \SI or \num is used in the text
\usepackage{subcaption}        % ONLY if a figure has (a)/(b) subfigures
\graphicspath{{figures/}}
\AtBeginDocument{\providecommand\BibTeX{{Bib\TeX}}}
```
IEEEtran form:
```latex
\documentclass[conference]{IEEEtran}
\usepackage{cite}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{amsmath}
\usepackage{url}
\usepackage[hidelinks]{hyperref}   % load last
```
Rules:
- Load nothing the paper does not use. The check script reports unused packages only as info (inferred behaviour); keep the list short.
- `siunitx`: skip it by default. The papers write units as plain text with `~` (section 7). Load it only for a paper that uses `\SI`
  everywhere; never mix both forms in one paper.
- `subcaption`: prefer one image per figure (the student's FDG figures have labels drawn inside the image, no subfigure letters). Use
  subfigures only when two plots share one caption, and then cite "Figure 9a" (C-Jour-2026_fps-500-tomm-26).
- `acmart` already supplies `\Description`, `\citeauthor`-style commands via natbib: `\cite`, `\citet`, `\citep`. The student default
  is bare `\cite{key}` for numbered references, and "Author et al.~\cite{key}" when the sentence names the authors (module 08).
- Do not define macros for terms or numbers (no `\fps`). Write them out. Macros hide numbers from scripts/check_paper.py and from
  ClayValuator (inferred rule).
- No `\usepackage[utf8]{inputenc}` (both classes and Tectonic assume UTF-8 input).
- No `\vspace`, `\vskip`, `\looseness`, `\small` on captions or tables, and no `\setlength` on float separation, in a CHI PLAY
  submission. Venue formatting is checked at review.

---

## 7. Units, numbers and references in LaTeX

Non-breaking space `~` rules (use `~` in every one of these):
| Context | Write | Not |
|---|---|---|
| number and unit | `75~ms`, `500~f/s`, `60~Hz`, `3~s` | `75ms`, `75 ms` |
| float reference | `Figure~\ref{fig:score}`, `Table~\ref{tab:means}` | `Figure \ref{...}` |
| two floats | `Figures~\ref{fig:a} and~\ref{fig:b}` | `Figures \ref{..} and \ref{..}` |
| section reference | `Section~\ref{sec:method}` | `section \ref` |
| citation after a name | `Claypool et al.~\cite{key}` | `Claypool et al. \cite{key}` |
| citation at clause end | `... in games~\cite{key}.` | `... in games \cite{key}.` |
| multiple keys | `\cite{keyA,keyB}` with no space after the comma | `\cite{keyA, keyB}` |
| statistic symbols | `$p<0.05$`, `$F(2,38)=4.1$`, `$M=3.2$`, `$d=0.8$` | `p<0.05` in text mode |
| percent | `95\%` | `95%` (a comment in LaTeX) |
| ranges | `75 to 150~ms` in prose; `75--150~ms` only in tables and captions (inferred) | hyphen `75-150` |
| "versus" | spell it out in prose ("score versus frame rate", as in the TOMM caption) | `vs.` in running text |
| frame rate unit | `f/s` is the form in the 500~f/s examples; keep one form per paper (`f/s` or `FPS`) | mixing both |
| times | `16.7~ms`, with the precision the data support | `16.666667~ms` |
| negative numbers and minus | `$-5$~ms` | hyphen-minus `-5 ms` |
| inequality | `$p<.001$` | `p < .001` outside math mode |

- Statistic style: italic letters in math mode (`$p$`, `$F$`, `$t$`, `$M$`, `$SD$`), degrees of freedom in parentheses, effect size after the test.
  The exact wording is in module 03; the LaTeX form is fixed here.
- Numbers: module 06 decides digit versus word (digits for measurements, words for one to nine elsewhere, inferred). In LaTeX the digit
  form is always attached to its unit with `~`.
- Thousands separator: `500~f/s`, `1000~Hz`, no comma below 10,000; use `\,` (thin space) in larger numbers (`12\,000~words`) (inferred).
- Quotation marks: LaTeX quotes are ``like this'' (two backticks, two apostrophes). Straight `"` prints wrong.
- Dashes: `--` for ranges, no em dash anywhere in prose (module 10). `---` is banned in the body.
- Reference labels: `fig:`, `tab:`, `sec:`, `eq:` prefixes and lowercase hyphen-free names (`fig:score-fps`). One label per float, placed
  after `\caption` (a label before `\caption` points to the wrong number).
- Sectioning commands and case: `\section{Related Work}`, `\subsection{Study Design}` (Title Case, no trailing period). Heading rules by
  module 05.
- Paragraph breaks: a blank line. No `\\` in running text, no `\noindent` except after a display float if the class needs it.
- Do not write numbers in the text that are not in `results.json` (module 11 check). Keep the `~` attachment so the check script
  reads the number and the unit as one token (inferred).
- Footnotes: avoid. The bundle shows none in the exemplars; if a venue needs one, use `\footnote{}` after the punctuation.
- Lists: `itemize` only for study conditions or contributions, at most one list per section (inferred; module 06 sets the voice rule).

---

## 8. Figure and table LaTeX (student look)

The look in the bundle: floats full width after first mention, figure captions below, table captions above, "Figure N" in full in the text,
labels drawn inside the image, one idea per figure (C-Jour-2026_fps-500-tomm-26, T-FDG-2024 demo, T-QoMEX-2025-Timing-Matters).

Figure, ACM (`acmart`):
```latex
\begin{figure}[t]
  \centering
  \includegraphics[width=\linewidth]{score-vs-fps.pdf}
  \caption{Player performance (score) versus frame rate. Each point is the mean and error bars are 95\% confidence intervals.}
  \Description{Line plot of {y} against {x} with {units}; {trend in one sentence}.}
  \label{fig:score-fps}
\end{figure}
```
Figure, IEEEtran (single column of a two-column page):
```latex
\begin{figure}[t]
  \centering
  \includegraphics[width=\columnwidth]{score-vs-fps.pdf}
  \caption{Player performance (score) versus frame rate. Error bars are 95\% confidence intervals.}
  \label{fig:score-fps}
\end{figure}
```
Wide figure across both columns of IEEEtran or `sigconf`: `\begin{figure*}[t] ... \includegraphics[width=\textwidth]{...}`.
In `manuscript` (single column) always use `figure`, never `figure*`.

(The two example captions above reuse the title-like phrase quoted from C-Jour-2026_fps-500-tomm-26 and its error-bar sentence form;
the closing numbers are placeholders for your own data.)

Table:
```latex
\begin{table}[t]
  \caption{Mean {measure} (and standard deviation) per {condition}.}
  \label{tab:means}
  \centering
  \begin{tabular}{lrrr}
    \toprule
    Condition & Mean & SD & $n$ \\
    \midrule
    {A} & {0.0} & {0.0} & {0} \\
    {B} & {0.0} & {0.0} & {0} \\
    \bottomrule
  \end{tabular}
\end{table}
```
Rules:
- Placement `[t]` for every float. If a float lands late, move its `\begin{figure}` in the source; do not use `[h]`, `[H]` or `[!htbp]`.
  A `[b]` or `p` page is acceptable only at the final polish and only if the venue needs it (inferred).
- Width: `\linewidth` (ACM) or `\columnwidth` (IEEE) for plots, one image per float. In the TOMM paper every float is full width except one;
  follow that unless the image is a narrow screenshot, then `0.6\linewidth` (inferred).
- Caption below figures, above tables. `\caption` before `\label`. In a table `\caption` is the first line, as shown.
- Figure files: PDF (vector) from clayplot, placed in `figures\`; screenshots of the game as PNG at 300 dpi or more (inferred). Fonts in the plot
  at least the size of the caption text when printed at the float width.
- Never type the label word in the caption (the class does it). Never end a caption without a period.
- Table rules: `booktabs` only (`\toprule`, `\midrule`, `\bottomrule`). No `\hline`, no vertical bars, no coloured cells. Align text
  columns left (`l`), number columns right (`r`) or by decimal with `siunitx` `S` only if siunitx is loaded.
- Table size: at most 6 columns for a single-column float. If it needs more, split it or move it to an appendix. Do not use `\small`
  or `\resizebox` to fit (venue formatting rules; section 6). In IEEEtran, `\footnotesize` inside a table is the venue's norm (inferred).
- Number columns carry units in the header (`Latency (ms)`), not in each cell. Same decimal places down a column.
- Statistical tables: test, df, statistic, p, effect size, one row per effect. Module 03 gives content.
- Subfigures (only when needed):
  ```latex
  \begin{figure}[t]
    \centering
    \begin{subfigure}{0.48\linewidth}\includegraphics[width=\linewidth]{a.pdf}\caption{Score.}\label{fig:a}\end{subfigure}\hfill
    \begin{subfigure}{0.48\linewidth}\includegraphics[width=\linewidth]{b.pdf}\caption{Rating.}\label{fig:b}\end{subfigure}
    \caption{Score and rating versus frame time (left and right).}
    \Description{Two plots side by side ...}
    \label{fig:ab}
  \end{figure}
  ```
  Cite as `Figure~\ref{fig:a}` (prints "Figure 3a") or "the graph on the left".
- Prose that cites the float: first words of a paragraph may be `Figure~\ref{fig:score-fps} shows ...` (C-Jour-2026_fps-500-tomm-26). Then
  one or two sentences of interpretation (module 04 and 06). A float that no sentence mentions fails check_paper.py.
- Game screenshots: a frame of the test game with the stimulus visible; labels as an overlay inside the image, not as TikZ (T-FDG-2024 demo).
- Video figure (CHI PLAY): `\begin{teaserfigure}` is not used for video. Provide the video through the PCS upload and refer to it as
  "the accompanying video figure" (inferred).
- Colour: figures must read in grayscale and for colour-vision deficiency (module 04). In LaTeX do nothing special.
- Algorithm and code listings: avoid in a user-study paper (inferred); use a table of parameters instead.

---

## 9. Bibliography

Style:
- ACM classes: BibTeX with `\bibliographystyle{ACM-Reference-Format}` and `\bibliography{refs}` at the end of the main file, before any
  appendix. The class supplies `ACM-Reference-Format.bst`. Do not switch to biblatex.
- IEEEtran: `\bibliographystyle{IEEEtran}` and `\bibliography{refs}`; `IEEEtran.bst` ships with the class.
- Numbered, bracketed citations in both: `[12]`. The student default for the text form is `\cite{key}` placed before the period.
- Keep one `refs.bib` per paper. File name `refs.bib`, no spaces.

Entry hygiene (check each of these on every entry):
1. Key form: `{firstauthorsurname}{year}{word}`, lowercase ASCII, for example `placeholder2025a`. Unique. No spaces, no accents.
2. Required fields by type: `@inproceedings`: author, title, booktitle, year, plus pages or `articleno` when the proceedings give them, and
   `doi` when it exists. `@article`: author, title, journal, volume, number, pages or `articleno`, year, `doi`. `@book`: author or editor,
   title, publisher, year. `@misc` for software and web pages: author or organization, title, year, `url` and `note = {Accessed {date}}`.
3. Authors: `Surname, Given and Surname, Given`. Never `et al.` inside the field (use `and others` only when the real list is unknown, and then
   look the list up). Keep non-ASCII names as `{\"o}` or UTF-8; one style per file.
4. Title capitalisation: protect proper nouns and acronyms with braces, `{QoE}`, `{Unity}`, `{FPS}`, `{CHI PLAY}`; the bst changes case otherwise.
5. Venue strings: the full proceedings title in `booktitle`, as printed by the publisher (for example "Proceedings of the ACM International Conference on
   the Foundations of Digital Games" for FDG, as in the corpus index). Do not abbreviate in one entry and spell out in the next.
6. `year` is the proceedings year, not the arXiv year. `doi` without the `https://doi.org/` prefix.
7. No `note` fields that carry TODO text in the final file. No empty fields. No `keywords`, `abstract` or `file` fields (the bst ignores
   them but they bloat the file and may leak a path).
8. Every key cited exists, and every entry is cited (unused entries are listed as info by check_paper.py; remove them).
9. Never invent a reference. If a source cannot be verified (title, authors, venue, year), do not cite it; write `[CITE: topic]` in the draft
   and report it (check_paper.py flags the placeholder). CHI PLAY rejects fabricated citations at any point.
10. Anonymized review: the entry of the authors' directly related paper has author `Anonymous` and title `Anonymous` (section 4). Remove it
    before the camera-ready and restore the real entry.
11. Self-citation count: the lab's papers may be cited, but each is cited for a stated reason (module 08). More than about a third of
    entries from one lab reads as insular in review (inferred).
12. Citation commands: `\cite{a,b}` for a group, in key order of appearance. No `\nocite{*}`. No citation inside a section heading,
    abstract or caption unless the venue allows it (inferred).
13. One entry per work. Do not cite a preprint and its published version together; cite the published one.
14. After building, open `main.blg`: zero "Warning" lines about missing fields for cited entries, zero "I didn't find a database entry".

Reference count: related to module 08. Typical counts are set there; the full-paper CHI PLAY form is not capped.

---

## 10. Building: Tectonic, Overleaf zip, errors and fixes

Build command (from the repository root):
```
python scripts/build_pdf.py <paper_dir>/main.tex [--overleaf out.zip]
```
- Engine: Tectonic. The script finds it on PATH, in `$TECTONIC`, or in `<repo>/tools/`. The first run downloads the LaTeX packages, so it
  needs network access and takes longer; later runs are cached.
- Tectonic runs BibTeX and as many passes as needed by itself. Do not add a manual `bibtex` step.
- `--overleaf out.zip` packs the `.tex`, `.bib`, `.bst`/`.cls` and figure files the build used, with relative paths. Upload the zip as a
  new Overleaf project; it builds there with pdfLaTeX. For CHI PLAY, tell the authors to open the PACMHCI template on Overleaf
  to compare, and to paste their own text if the class version differs (inferred).
- Keep every file inside `<paper_dir>`: `main.tex`, `sections\`, `figures\`, `refs.bib`. Paths in `\input` and `\includegraphics` are
  relative to the folder of `main.tex` and use forward slashes (`sections/04-results`).
- Do not run LaTeX by hand in the paper folder and leave `.aux`, `.log`, `.out` files there; they pollute the Overleaf zip and the check.
- The order of work: build, then `python scripts/check_paper.py <paper_dir>`, then ClayValuator (module 11):
  `python -m clayvaluator score <paper_dir>/main.tex --md report.md --html report.html`.
- The check script reads `main.tex`, `results.json`, `refs.bib`. In review mode it reports author names and first-person
  self-citation. Fix every error before the style pass; warnings should be fixed too; info is for the record.

Common errors and fixes:
| Message or symptom | Cause | Fix |
|---|---|---|
| `Undefined control sequence \Description` | class is not `acmart` | use `acmart`; for IEEEtran delete `\Description` |
| `File 'acmart.cls' not found` | Tectonic offline on first run | run once with network, or put `acmart.cls` next to `main.tex` |
| `File 'ACM-Reference-Format.bst' not found` | same | same; the Overleaf zip includes it when the build used it |
| `Citation 'key' undefined` and `[?]` in the PDF | key missing in `refs.bib` or a typo | add the verified entry or fix the key (never invent one) |
| `Reference 'fig:x' undefined`, `Figure ??` | label missing, or label before `\caption`, or first pass | put `\label` after `\caption`; rebuild once |
| `LaTeX Error: Missing \begin{document}` | text before the preamble ended, or stray character in the class line | check the first 20 lines of `main.tex` |
| `Missing $ inserted` | `_`, `^`, `<`, `>` or `%` in text mode | write `\_`, `$p<0.05$`, `95\%` |
| `Float(s) lost`, `Too many unprocessed floats` | a float that cannot place, or `\clearpage` missing before a long run of floats | move floats near their text; shorten the section text; do not add `[H]` |
| `Overfull \hbox` in a table | table too wide | cut a column, shorten headers, split the table (never `\resizebox`) |
| `Package inputenc Error` | non-ASCII character in a legacy setup | remove `inputenc` (Tectonic reads UTF-8); replace odd symbols such as a typographic minus with `$-$` |
| `Unicode character ... not set up` | em dash, curly quote, smart symbol in the source | use `--`, ``` `` ''```, or `$\ldots$`; the em dash is banned anyway (module 10) |
| `File 'figures/x.pdf' not found` | wrong case, wrong folder, or `\graphicspath` missing | match the file name exactly (the Overleaf host is case-sensitive); check `\graphicspath{{figures/}}` |
| `Package hyperref Warning: Token not allowed in a PDF string` | math or `\cite` in a section title | remove it from the title, or use `\texorpdfstring` |
| `Option clash for package hyperref` | `\usepackage[...]{hyperref}` with acmart | delete the line; acmart loads it |
| `Package caption Error` or duplicate caption style | `\usepackage{caption}` with acmart or IEEEtran | delete it |
| `Too many }'s` | unbalanced brace, often in a caption or `\Description` | count braces in the last edited float |
| Line numbers on every page in the PDF | `review` option active | expected in the review copy; remove only for camera-ready |
| Authors printed as "ANONYMOUS AUTHOR(S)" | `anonymous` option | expected in review |
| Warning: `\Description` missing on a figure (ACM) | no alt text | add `\Description{...}` (section 5) |
| `LaTeX Warning: Citation ... multiply defined` or BibTeX "repeated entry" | duplicate key | delete one entry |
| Build works in Tectonic, fails on Overleaf (or the reverse) | a package version differs | keep to the standard set (section 6); drop exotic packages |

After a clean build:
1. Open the PDF. Page 1 shows "ANONYMOUS AUTHOR(S)" and line numbers (review copy).
2. Search the PDF text for the authors' names, the lab name and the university: zero hits.
3. Search for `??`, `[?]` and `TODO`: zero hits.
4. Confirm the page count and word count against the venue's limit (CHI PLAY: under 10,000 words typical; above 12,000 is examined carefully).
5. Confirm each figure and table appears after its first mention and is on or near the page of its text.

---

## 11. The CHI PLAY template folder

Location: `templates\chiplay\` in the skill folder (next to `SKILL.md`). Copy the whole folder to `<paper_dir>`, then fill it.

| File | Content |
|---|---|
| `main.tex` | `acmart` with `manuscript,review,anonymous`, title, anonymous author placeholder, abstract, CCS and keywords placeholders, `\input` of seven section files, bibliography, no acknowledgements |
| `sections\01-introduction.tex` | `\section{Introduction}`, label, comment of moves |
| `sections\02-related-work.tex` | `\section{Related Work}` |
| `sections\03-method.tex` | `\section{Method}` (study design, game, apparatus, procedure, participants, measures) |
| `sections\04-results.tex` | `\section{Results}` |
| `sections\05-discussion.tex` | `\section{Discussion}` |
| `sections\06-limitations.tex` | `\section{Limitations and Future Work}` |
| `sections\07-conclusion.tex` | `\section{Conclusion}` |
| `figures\README.md` | where clayplot PDFs go, file naming |
| `refs.bib` | two fake entries `placeholder2025a` and `placeholder2025b` to be replaced |

The seven-file split follows the student's full user-study paper (inferred from module 05; if module 05 changes the order, the file
numbers and names change with it). Each section file begins with one comment line listing its moves; module 05 is the authority.

How to fill:
1. Replace the placeholder title; keep the title case of module 05.
2. Write each section into its `.tex` file below the `\section` line. Keep the `\label` and the move comment until the section is done.
3. Delete every `% MOVES:` comment and every TODO before the check.
4. Replace the two `refs.bib` entries and delete the `\nocite{placeholder2025a,placeholder2025b}` line in `main.tex` once real `\cite`
   commands exist. If any `placeholder` key remains in the build, treat it as an error.
5. Replace the CCS and keyword placeholders; verify ids at dl.acm.org/ccs.
6. Add `\Description` to every figure. Build. Run the checklist.
7. Sections may gain subsections (`\subsection{...}`), but the seven top-level sections stay unless module 05 says otherwise for the paper type.
   A multi-experiment paper adds `\subsection{Experiment 1}` inside Method and Results, not new sections (inferred).

---

## 12. Checklist

Run top to bottom; each item is yes or no.

Class and venue
- [ ] The target venue is named, its call is read, and the page or word limit is in the plan.
- [ ] One `\documentclass`; CHI PLAY uses `[manuscript,review,anonymous]{acmart}`; QoMEX and IEEE venues use `IEEEtran`.
- [ ] No `\vspace`, `\resizebox`, `\small` on captions, manual margins or font changes.
- [ ] `hyperref`, `caption`, `inputenc` are not loaded by hand with `acmart` (or with IEEEtran for `caption`).

Anonymity (review copy)
- [ ] The title page shows "ANONYMOUS AUTHOR(S)"; no names, affiliations or grants anywhere, headers and footers included.
- [ ] No acknowledgements block; no identifying URL, repository or lab link; video link withheld.
- [ ] Self-citations in the third person, `Anonymous` bib entry for the directly related paper; no "our prior work".
- [ ] `check_paper.py --authors ...` reports no anonymity error.

Metadata
- [ ] `\ccsdesc` has 2 to 4 verified entries; `\keywords` has 4 to 7 terms; abstract is before `\maketitle` and has no citation.
- [ ] Rights block left at template values; no invented DOI.
- [ ] Every figure has `\Description`; a video figure of at most 3 minutes is planned for a custom game.
- [ ] The AI-use disclosure is recorded for the PCS form and the camera-ready acknowledgements (approved by the authors).

Text and numbers
- [ ] `~` before every `\ref` and `\cite` that follows a word, and between every number and its unit.
- [ ] One unit form per paper (`f/s` or `FPS`), `75~ms` style, `$p<0.05$` in math mode, `\%` escaped.
- [ ] "Figure N" and "Table N" are written in full in the text; the class prints the caption label.
- [ ] No `---`, no straight double quotes in prose, no macros hiding numbers.

Floats
- [ ] Every float uses `[t]`, sits after its first mention, is cited and narrated in the text.
- [ ] Figure caption below, table caption above, `\caption` before `\label`, caption ends in a period.
- [ ] Tables use `booktabs` only, at most 6 columns, units in headers.
- [ ] Figure files are PDFs from clayplot in `figures\`, readable in grayscale.

Bibliography
- [ ] `\bibliographystyle{ACM-Reference-Format}` (ACM) or `IEEEtran`; `refs.bib` holds only verified entries.
- [ ] No `placeholder2025a/b` entry and no `[CITE: ...]` left; every key cited exists; unused entries removed.
- [ ] `main.blg` shows no missing-field or missing-entry warnings.

Build
- [ ] `python scripts/build_pdf.py <paper_dir>/main.tex` finishes with no error; the Overleaf zip is made when the authors want it.
- [ ] `python scripts/check_paper.py <paper_dir>` exits 0.
- [ ] PDF text search finds no author names, `??`, `[?]` or TODO.
- [ ] Next step: ClayValuator score (module 11).
