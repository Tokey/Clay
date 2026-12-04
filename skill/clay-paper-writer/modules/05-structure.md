# Module 05: Paper structure

Purpose: fixes what goes where in a paper and how long each part is: section order per paper type, the move sequence of every section at paragraph level, heading names, and word and paragraph budgets from the corpus.
Use it at the Frame stage to write plan.yaml (Section 16), and at the Draft and Check stages to verify that each section has its moves, in order, inside its budget.
It does not cover sentence wording (06, 07), figures (04), statistics (03), study design content (01), citation form (08), venue format (09) or banned words (10).

## Contents

1. How to use this module (workflow, sources, counting rules, move labels, paper aliases)
2. Budgets at a glance (corpus percentiles, per-paper observed counts, rules that follow)
3. Section sequence per paper type
   - 3.1 Full user-study paper (default)
   - 3.2 Short user-study paper (6 pages)
   - 3.3 Work-in-progress paper (4 pages)
   - 3.4 Demo paper (2 pages)
   - 3.5 Testbed or game (tool) paper
   - 3.6 Multi-study paper
   - 3.7 Journal extension
   - 3.8 Thesis chapter
   - 3.9 Advisor-only types (measurement, system, model papers)
4. Title
5. Abstract
6. Introduction (with the exact roadmap paragraph)
7. Related work (and Background)
8. Methodology and its subsections
9. Analysis (results)
10. Discussion
11. Limitations
12. Conclusion
13. Future work as a separate section
14. Heading and subsection naming patterns
15. What never appears, and what is rare
16. Outline template: CHI PLAY-length user-study paper (plan.yaml)
17. Checklist

---

## 1. How to use this module

### 1.1 Workflow

1. Pick the paper type in Section 3. If the user gives no type, use 3.1 (full user-study paper).
2. Copy that type's section sequence and budget into plan.yaml. For a CHI PLAY full paper start from Section 16.
3. For each paragraph slot, pick a move from Sections 5-13 and fill its {slots} only from facts.md and results.json.
4. Draft in the authors' order (R3 D3): methodology, results, related work, discussion and limitations,
   conclusion, introduction, abstract, title. Claypool's one-pager: background and related work "often written
   first"; introduction and abstract "written last". Outline first, as bullets, "at the paragraph level".
5. Run the checklist in Section 17 before handing a section to module 11.

Default voice is the student. Use an "Advisor:" variant only if the user asks for the advisor's voice, or the
paper is advisor-first-author. When the two differ, this module states both and the student form comes first.

### 1.2 Sources and what the numbers mean

- Move maps: moves_tokey.md (12 student documents) and moves_claypool.md (15 advisor and lab papers).
- Absences: anatomy s6_tokey.md (what each student paper does not do).
- Corpus percentiles: structure_stats.md, written "median [10th-90th]". Student n = 10 papers (the two
  2-page FDG 2024 demos are not in it; inferred from the abstract share 0.90 = 9 of 10). Advisor n = 14
  first-author papers from 2010 on. Lab n = 65 papers.
- "Observed" values: body words and paragraphs per heading, counted for this module from the paragraph-tagged
  texts in analysis/papers_txt (abstract, body and section text only; references, captions, front matter
  excluded). Use them when a type has too few papers for percentiles.
- Advisor recipes: Claypool's one-pagers (introduction, abstract, methodology, conclusion, related work,
  outline), summarized in R3 F5.
- Counts like "in 6 of 8" always say what the 8 are. Statements based on 1-2 papers say so. Guesses say
  "(inferred)".

### 1.3 Counting rules

- One paragraph = one prose block in the extracted text. Bullet items, list lead-ins that end in a colon, and a
  URL on its own line each count as one paragraph. This inflates methodology counts; plan.yaml therefore keeps
  prose paragraphs and list items apart (Section 16).
- Words: body text only. Captions, tables, references and footnotes are not counted.
- Sentences per paragraph (corpus): student 3.0-3.3 in most sections, 3.8 in Discussion, 6.0 in the Abstract.

### 1.4 Move labels

Every move has a short label (for example IN4 = Introduction, gap). plan.yaml uses these labels, and the
structure check in module 11 reads them. Prefixes: AB abstract, IN introduction, RW related work, BG background,
ME methodology, AN analysis, DI discussion, LI limitations, CO conclusion, FW future work.

### 1.5 Examples and templates

- Real examples are verbatim, at most 25 words, "..." marks a cut, followed by [alias P#] (paragraph number in
  the move map). They show shape, length and register. Do not paste them: module 07 and the copy guard in
  module 11 remove any 7-word run shared with a source paper.
- Templates use {slots}. A slot is filled with study facts; nothing is invented to fill one.

### 1.6 Paper aliases

Student (first-author papers; the priority source):

| alias | paper id | kind | body words (observed) |
|---|---|---|---|
| fps500-W | T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players- | 6-page workshop user study (ACM) | 3,739 |
| fps500-J | C-Jour-2026_fps-500-tomm-26 | journal extension of fps500-W (ACM TOMM) | 6,741 |
| timing-Q | T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet | short full paper, user study (IEEE) | 4,067 |
| leadrush-T | T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies- | testbed game + dataset (IEEE) | about 2,100 |
| spikes-P | T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual | full user study, platformer (ACM) | 3,755 |
| gfx-i3D | T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte | full user study (ACM) | 4,569 |
| atd-F | T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc | full paper, technique + 3 user studies | 6,399 |
| peek-F | T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag | full paper, user study + tournament | 5,563 |
| atd-W | T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho | work-in-progress user study | 2,224 |
| peek-D | T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s- | 2-page demo | about 1,050 |
| laststand-D | T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St | 2-page game demo | about 1,400 |
| thesis | T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada | MS thesis | about 9,300 (extraction incomplete) |

Advisor and lab (move maps exist for these 15):

| alias | paper id | kind | body words (observed) |
|---|---|---|---|
| nav-CHI22 | C-Conf-2022_nav-chi-22 | user study, custom game | 6,725 |
| fv-CHI23 | C-Conf-2023_frame-variation-chi-23 | user study, 3 commercial games | 6,059 |
| fv-MM24 | C-Conf-2024_frame-variation-mmsys-24 | 4 pooled user studies + models | 6,390 |
| load-FDG24 | C-Conf-2024_game-load-fdg-24 | user study + hardware measurement | 7,077 |
| csgo21 | C-Conf-2021_csgo-lag-21 | remote user study, commercial game | 6,329 |
| motion-J20 | C-Jour-2020_delay-motion-tomm | journal extension with comparative analysis | 9,366 |
| reflex-Q25 | C-Conf-2025_reflex-qomex-25 | tool + dataset (IEEE) | 1,690 |
| delay16 | C-Conf-2016_delay-action-ism | user study + analytic model | 4,596 |
| cloud14 | C-Conf-2014_cloud-games | 2 user studies | 3,887 |
| twitch15 | C-Conf-2015_twitch-tv | measurement study | n/a |
| stream22 | C-Conf-2022_game-stream-imc-22 | network measurement study | n/a |
| bbr18 | C-Conf-2018_bbr-prime | simulator implementation | n/a |
| persp09 | C-Conf-2009_perspective | user study (pre-2010) | n/a |
| pd10 | C-Conf-2010_precision-deadline-mmsys | model + experiments | n/a |
| dragonfly13 | C-Jour-2013_dragonfly-projects | education journal paper | n/a |

---

## 2. Budgets at a glance

### 2.1 Corpus percentiles (structure_stats; median [10th-90th])

Student (n = 10): total body words 4,459 [2,194-6,795]; figures 13 [3-23]; tables 4 [1-6];
numbered subsections 10 [0-16].

| section | present | paragraphs | words | sentences/paragraph |
|---|---|---|---|---|
| abstract | 0.90 | 1 [1-1] | 147 [112-169] | 6.0 [5.0-7.0] |
| introduction | 0.90 | 9 [5-11] | 765 [380-886] | 3.0 [2.8-3.7] |
| related_work | 0.60 | 17 [9-34] | 1,037 [702-1,988] | 3.1 [2.5-4.0] |
| methodology | 1.00 | 22 [16-43] | 1,330 [863-2,511] | 3.3 [2.8-4.1] |
| results | 0.80 | 14 [7-20] | 856 [339-934] | 3.0 [2.8-3.0] |
| discussion | 0.60 | 4 [3-18] | 316 [220-1,381] | 3.8 [2.7-4.5] |
| limitations | 0.80 | 3 [2-5] | 281 [206-336] | 3.5 [2.7-4.0] |
| future_work | 0.10 | 9 [9-9] | 554 | 3.6 |
| conclusion | 1.00 | 5 [2-6] | 375 [201-470] | 3.2 [2.0-4.0] |

Advisor (n = 14): total body words 5,298 [2,021-8,254]; figures 12 [1-24]; tables 4 [0-7];
numbered subsections 0 [0-14] (headings were often lost in extraction or are run-in; inferred).

| section | present | paragraphs | words | sentences/paragraph |
|---|---|---|---|---|
| abstract | 0.86 | 1 | 245 [117-3,127], distorted by extraction; observed 122-242, median about 150 | 6.0 |
| introduction | 0.64 | 8 [6-11] | 847 [648-1,063] | 3.6 [3.2-4.3] |
| related_work | 0.43 | 20 [10-26] | 1,226 [556-1,509] | 2.7 [2.2-3.0] |
| methodology | 0.57 | 15 [9-33] | 1,377 [801-2,095] | 3.0 [2.7-4.1] |
| results | 0.50 | 8 [6-34] | 765 [546-2,666] | 3.6 [3.2-4.2] |
| discussion | 0.21 | 4 [3-7] | 520 [325-624] | 4.0 [3.6-4.8] |
| limitations | 0.00 | - | - (lab: 4 [2-7], 267 [129-437]) | - |
| future_work | 0.07 | 6 | 294 | 2.2 |
| conclusion | 0.71 | 6 [4-10] | 524 [268-724] | 3.5 [2.6-4.2] |

Lab (n = 65) for reference: body 3,548 [1,870-6,734]; introduction 7 [5-16] / 705 words; related work
8 [3-21] / 590; methodology 13 [5-30] / 818; results 15 [3-25] / 954; conclusion 4 [2-6] / 308.
Most common lab order: abstract > introduction > related work > methodology > results > conclusion (12 of 65);
the same with limitations before the conclusion (6 of 65).

### 2.2 Observed per paper (paragraphs / words by section)

Student papers with a full structure:

| paper | intro | related work | methodology | analysis | discussion | limitations | conclusion | body |
|---|---|---|---|---|---|---|---|---|
| fps500-W (6 pp) | 5 / 338 | 11 / 782 | 16 / 901 | 4 / 478 (partly lost) | 8 / 548 | 3 / 226 | 3 / 297 | 3,739 |
| timing-Q (6 pp) | 4 / 398 | 6 / 494 | 17 / 1,234 | 14 / 868 | 2 / 247 | 4 / 331 | 4 / 370 | 4,067 |
| spikes-P | 6 / 505 | 13 / 699 | 20 / 1,326 | 7 / 343 | 2 / 213 | 2 / 205 | 4 / 355 | 3,755 |
| gfx-i3D | 4 / 410 | 9 / 671 | 29 / 1,741 | 12 / 695 | 4 / 314 | 6 / 297 | 4 / 296 | 4,569 |
| peek-F | 9 / 781 | 16 / 1,319 | 22 / 1,412 + 16 / 931 analysis | (headings lost) | 3 / 372 | 3 / 285 | 6 / 311 | 5,563 |
| atd-F (3 studies) | 11 / 802 | 9 / 945 | 43 / 2,547 | 18 / 1,068 | 3 / 218 | 5 / 354 | 5 / 319 | 6,399 |
| fps500-J (journal) | 6 / 535 | 17 / 1,031 | 22 / 1,320 | 20 / 1,527 | 19 / 1,477 (comparison) | 3 / 229 | 5 / 417 | 6,741 |

Methodology counts for spikes-P and gfx-i3D include the Demographics subsection (147 and 122 words).
The 2 discussion paragraphs of spikes-P are counted without figure-label fragments.

Advisor papers of comparable length:

| paper | intro | related work | methodology | analysis | discussion | limitations | conclusion | body |
|---|---|---|---|---|---|---|---|---|
| nav-CHI22 | 6 / 757 | 16 / 1,418 | 22 / 1,874 | 21 / 1,694 | - | 7 / 521 (+ future work) | 2 / 335 | 6,725 |
| fv-CHI23 | 7 / 725 | 6 / 683 | 22 / 1,585 | 19 / 914 | 7 / 1,085 | 5 / 441 | 4 / 454 | 6,059 |
| csgo21 | 9 / 737 | 17 / 1,249 | 29 / 2,042 | 19 / 1,140 | - | 4 / 269 | 5 / 762 | 6,329 |
| load-FDG24 | 5 / 713 | 17 / 1,309 (incl. background) | two study sections with their own methodology and analysis: 49 / 3,667 | | 4 / 464 | 4 / 229 (+ future work) | 5 / 392 | 7,077 |

### 2.3 Rules that follow from the numbers

- Methodology is the longest section in 6 of 6 student conference papers with a full structure (fps500-W,
  timing-Q, spikes-P, gfx-i3D, peek-F, atd-F) and takes 24-40% of the body (fps500-W 24%, peek-F 25%,
  timing-Q 30%, spikes-P 35%, gfx-i3D 38%, atd-F 40%). In the journal extension the Analysis (1,527) and the
  Comparison section (1,477) are longer than the Methodology (1,320).
- Student Analysis is short: 343-1,068 words in conference papers, 9-21% of the body (median about 16%). The
  figures carry the results (13 figures per paper), so the prose decodes each figure and states the trend
  (Section 9).
- Student Discussion is 2-4 paragraphs and 213-372 words in 5 of 7 papers (fps500-W 548 and the journal's
  comparison section are the exceptions). Advisor Discussion runs 464-1,085 words.
- Limitations is 2-6 paragraphs and 205-354 words in 7 of 7 student papers with the section.
- Conclusion is 3-6 paragraphs and 296-417 words in 7 of 7 student papers with a full structure.
- Introduction length depends on the mechanism: 4-6 paragraphs (338-535 words) when the IV is familiar (frame
  rate, frametime spikes: fps500-W, timing-Q, spikes-P, gfx-i3D, fps500-J); 9-11 paragraphs (781-802 words)
  when a networked mechanism has to be shown on figures first (peek-F, atd-F).
- Paragraphs are short everywhere: per-section medians of 3.0-3.5 sentences per paragraph (Discussion 3.8),
  with 90th percentiles of at most 4.5. Plan 2-5 sentences per body paragraph; more than 7 is out of band for
  the student (inferred), except a numbered procedure paragraph (Section 8.4) and the abstract.

---

## 3. Section sequence per paper type

Each type lists: when to use it, the heading sequence, the budget, the evidence, and the advisor variant.
Heading wording is in Section 14; heading case and numbering style per venue in module 09.

### 3.1 Full user-study paper (default)

Use for one controlled lab user study with a custom or modified game (CHI PLAY, FDG full, i3D, QoMEX full).
Evidence: this seven-section sequence is announced in the roadmap of 7 of 12 student documents (fps500-W,
timing-Q, spikes-P, gfx-i3D, peek-F, atd-F; fps500-J has "Comparison with Other Work" as Section 5).

```
Abstract                                      1 paragraph
1 Introduction                                ends with the roadmap paragraph
2 Related Work                                1-sentence map, then 2-3 subsections
  2.1 {Area 1: broadest}
  2.2 {Area 2}
  2.3 {Area 3: closest prior work}            last paragraph = positioning (RW7)
3 Methodology                                 1-paragraph opener (ME0)
  3.1 Game Description
  3.2 Modifications for Experiments           or: Experimental Harness
  3.3 User Study Procedure
  3.4 Hardware                                or: Hardware and System Performance
4 Analysis                                    1-sentence roadmap (AN0)
  4.1 Demographics
  4.2 Player Experience
  4.3 Player Performance
  4.4 Player Behavior                         optional
  4.5 Summary                                 optional, 1 paragraph
5 Discussion                                  no subsections
6 Limitations                                 one limitation per paragraph
7 Conclusion                                  last paragraph = future work
References
```

Budget (observed in the four student conference full papers spikes-P, gfx-i3D, peek-F, atd-F; target for a
new paper of 4,500-6,000 body words):

| section | paragraphs observed | words observed | target paragraphs | target words |
|---|---|---|---|---|
| Abstract | 1 | 109-152 | 1 | 140-160 |
| 1 Introduction | 4-11 | 410-802 | 6-9 | 500-800 |
| 2 Related Work | 9-16 | 671-1,319 | 10-14 | 700-1,100 |
| 3 Methodology (single study) | 20-29 | 1,326-1,741 | 20-26 | 1,300-1,800 |
| 4 Analysis | 7-18 | 343-1,068 | 9-15 | 600-1,000 |
| 5 Discussion | 2-4 | 213-372 | 3-4 | 250-450 |
| 6 Limitations | 2-6 | 205-354 | 3-5 | 220-350 |
| 7 Conclusion | 4-6 | 296-355 | 4-5 | 300-380 |
| Body total | | 3,755-6,399 | | 4,500-6,000 |

Variants seen in the student papers:
- Demographics as the last methodology subsection ("3.4 Demographics" spikes-P, "3.5 Demographics" gfx-i3D) in
  2 of 8; as "4.1 Demographics" in 6 of 8. Default: 4.1.
- Of the 6 analyses that report both DV families, 4 put Player Experience first (fps500-W, fps500-J, gfx-i3D,
  atd-F) and 2 put Performance first (spikes-P, timing-Q). Default: Experience first. atd-W reports QoE only,
  peek-F performance only.

Advisor variant (nav-CHI22, fv-CHI23, csgo21):

```
Abstract
1 Introduction            ends with a results preview (with numbers) and the roadmap
2 Related Work            2-5 subsections (csgo21 has 5)
3 Methodology             3.1 {Game name | Game Selection}, 3.2 {Testbed Setup | IV implementation},
                          3.3 User Study Procedure (long: 11-13 paragraphs, 776-813 words)
4 Analysis                or "4 Results" (demographics + summary table) + "5 Analysis" (nav-CHI22)
5 Discussion              in fv-CHI23 only (7 paragraphs, 1,085 words)
6 Limitations             or "Limitations and Future Work" (nav-CHI22)
7 Conclusion
```

Advisor budget for this type: introduction 6-9 paragraphs / 725-757 words; related work 6-17 / 683-1,418;
methodology 22-29 / 1,585-2,042; analysis 19-21 / 914-1,694; limitations 4-7 / 269-521; conclusion 2-5 /
335-762; body 6,059-6,725.

### 3.2 Short user-study paper (6 pages)

Use for a workshop or short conference paper on one user study (NOSSDAV, QoMEX). Two student papers
(fps500-W, timing-Q), so treat the bands as approximate.

- Same seven sections as 3.1, compressed.
- Introduction 4-5 paragraphs (338-398 words); no introduction figure (0 of 2); no results preview (0 of 2).
- Related Work either unnumbered with bold run-in cluster labels (fps500-W, 11 paragraphs, 782 words) or two
  subsections (timing-Q II-A, II-B; 6 paragraphs, 494 words).
- Methodology 16-17 paragraphs (901-1,234 words) with four subsections (Game Description; Experimental Harness
  or Modifications for Experiments; User Study Procedure; Hardware).
- Analysis: Demographics, then two or three DV subsections (Player Performance, Player Experience, Player
  Behavior).
- Discussion 2-8 paragraphs (247-548), Limitations 3-4 (226-331), Conclusion 3-4 (297-370).
- Body 3,739-4,067 words.

### 3.3 Work-in-progress paper (4 pages)

One student paper (atd-W, 2,224 body words). The heading names below are partly inferred (lost in extraction).

```
Abstract                          1 paragraph, 118 words
1 Introduction                    3 paragraphs, about 350 words; no roadmap; ends on the headline finding
2 Background                      2.1 {effect 1}, 2.2 {effect 2}, 2.3 {the baseline technique};
                                  6 paragraphs, about 420 words; one worked example across Figures 1-3
3 Methodology                     1-sentence roadmap of the method (37 words)
  3.1 Game Environment            3 paragraphs, 259 words
  3.2 Experimental Design         10 paragraphs incl. bullets, about 340 words
4 Results                         4.1 Demographics (1 paragraph); 4.2 Quality of Experience (2 paragraphs,
                                  170 words)
5 Discussion and Limitations      3 paragraphs, 251 words
6 Conclusion                      2 paragraphs, 197 words; ends "Our current ongoing work is ..."
```

The paper names its own scope in the introduction: "This work-in-progress paper studies the first of these:
the impact of adaptive latency on QoE." [atd-W P4]

### 3.4 Demo paper (2 pages)

Two student papers (peek-D about 1,050 words, laststand-D about 1,400 words). Neither extraction has an abstract
or keywords; check the venue template before omitting them (module 09).

```
Title, authors
1 Introduction                 4-6 paragraphs: context + mechanism on Figure 1, second factor, gap,
                               companion-paper link, demo summary (the abstract-equivalent)
2 Demonstration Description    no subsections: video URL sentence, platform, map + figure, rules,
                               latency injection (1 sentence), test harness (1 sentence)
   or 2 {GAME NAME}            2.1 Demonstration (timestamped video walkthrough), 2.2 Implementation,
                               2.3 Configuration
3 Example Results              1-3 paragraphs; one table or one figure; labelled preliminary
4 Summary                      1 paragraph of 2-4 sentences; no numbers
References                     4-5 entries
```

- Companion-paper link: "This demonstration accompanies our recently accepted paper on this topic [n]."
  [peek-D P3]
- Demo summary: "Our demonstration lets {audience} experience {phenomenon}. A custom {genre} game isolates {roles}
  while controlling {IV1} and {IV2}." [peek-D P4]
- Example results framing: "This section shows preliminary results from an ongoing study using {Name}."
  [laststand-D P12]
- No related work section, no limitations, no future work, no acknowledgments in either demo.

### 3.5 Testbed or game (tool) paper

Student: leadrush-T (about 2,100 body words). Advisor: reflex-Q25 (1,690). The section after the
Introduction is named after the artifact.

```
Abstract                               1 paragraph, 168 words (pitch, Section 5.4)
I Introduction                         5 paragraphs, 371 words: context, gap ladder for tools,
                                       "This work introduces {Name}", dataset, roadmap
II {GAME NAME}                         1-sentence preview of the subsections
  II-A Game Description                8 paragraphs, 633 words; numbered run-ins "1) Core Gameplay Loop:",
                                       "2) Enemy Behavior:", "3) Heads Up Display (HUD)", "4) Weapon
                                       Dynamics", "5) Scoring"
  II-B {Manipulation} Implementation   5 paragraphs incl. bullets, 196 words
  II-C Configuration                   2 paragraphs, 83 words; repository URL on its own line
  II-D Log System                      1 paragraph, 58 words
  II-E Use in User Studies             1 paragraph, 83 words; cites the studies that used the game
III {DATASET | EXAMPLE RESULTS}        7 paragraphs, 376 words; study recap, data layout, URL, two
                                       illustrative analyses with run-in labels
IV Conclusion                          2 paragraphs, about 110 words
```

- leadrush-T has no Related Work section: prior work is about 5 sentences inside the Introduction.
- Conclusion form: "{Name} is a {adj} {genre} game designed for user studies on the effects of {IV1} and {IV2}
  on players. ... Studies using {Name} show: 1) {finding1} [{n1}]; and 2) {finding2} [{n2}]." [leadrush-T P32]
- Advisor (reflex-Q25): I INTRODUCTION; II RELATED WORK (II-A studies of the construct, II-B existing tools and
  why they cannot serve user studies); III REFLEX (III-A Implementation, III-B Usage, III-C Output);
  IV EVALUATION (pooled dataset from 8 studies); V SUMMARY.

### 3.6 Multi-study paper

Use when two or more user studies (or a user study plus a measurement study) answer one question.

- Student pattern A, shared design then one subsection per study (atd-F, 3 studies): "3 Methodology" opens with
  a design-rationale paragraph and a numbered 10-step list ("(1) Make custom FPS game." ... "(10) Analyze
  Data."; 13 paragraphs, 862 words), then "3.1 Study 1 - Zombiefield", "3.2 Study 2 - Last Stand",
  "3.3 Study 3 - Color Clash" (490-661 words each; same internal order: goal, game, mechanics, conditions,
  verbatim questions) and "3.4 Summary" (cross-study table). Analysis is organized by DV, not by study: 4.1
  Demographics (one paragraph per study), 4.2 Responsiveness (run-in per game), 4.3 Fairness, 4.4 Adaptation
  Strategy, 4.5 Summary (pooled difference plots).
- Student pattern B, main study plus follow-on (peek-F): the follow-on gets its own introduction paragraph
  ("After this initial study was complete, we conducted a second user study as a tournament ..." [peek-F P7]),
  its own methodology subsection ("3.3 Tournament") and its own analysis subsection ("4.3 Tournament and User
  Study Data Comparison").
- Advisor pattern C, one top-level section per study (load-FDG24): "4 Quality of Experience" (4.1 Methodology,
  4.2 Analysis, 4.3 Modeling) and "5 Hardware Measurements" (5.1 Methodology, 5.2 Analysis).
- Advisor pattern D, pooled studies (fv-MM24): shared seven-step procedure, 3.1-3.4 one subsection per study,
  then pooled analysis (4.3 Models, 4.4 Cross-Validation and Comparison of Models, 4.5 Summary).
- Two-study advisor paper (cloud14): III-A {System 1}, III-B {System 2} "in the same order as III-A",
  III-C Summary with a comparison table and a caveat that the studies differ.

### 3.7 Journal extension

Student: fps500-J extends fps500-W (3,739 -> 6,741 body words, x1.8). Advisor: motion-J20 (9,366 words).

| section | conference (fps500-W) | journal (fps500-J) | what was added |
|---|---|---|---|
| Abstract | 169 | 205 | one closing sentence on the comparison with prior work |
| Introduction | 5 / 338 | 6 / 535 | figure walkthrough, prior-publication note, numbered additions paragraph |
| Related Work | 11 / 782, run-in labels | 17 / 1,031, numbered 2.1-2.3 | run-in labels became subsections |
| Methodology | 16 / 901 | 22 / 1,320 | 3.2 Architecture and Latency (4 / 320), written to head off a latency objection |
| Analysis | 4 / 478 | 20 / 1,527 | 4.4 Statistical Significance (2 / 212); Player Behavior 317 -> 905 |
| Discussion | 8 / 548 | replaced by 5 Comparison with Other Work (19 / 1,477) | 5.1 Methodologies, 5.2 Player Performance, 5.3 Player Experience, 5.4 Summary |
| Limitations | 3 / 226 | 3 / 229 | unchanged |
| Conclusion | 3 / 297 | 5 / 417 | a paragraph recapping the cross-study comparison |

- Student additions paragraph (IN9): "This paper extends that work with: 1) {addition 1}, and 2) {addition 2}
  including: a) {t1}, b) {t2}, c) {t3}, and d) {t4}." The prior version is named at the end of the "This paper"
  paragraph: "with an earlier version of this analysis published in the {Venue Year} workshop [{n}]".
- Advisor additions paragraph: "The results presented in Section {N} were first published in the {Venue}
  ({ACRONYM}) [{n}]. This paper adds additional {comparative analysis} – we revisit {N} previous papers that
  {...}." [motion-J20 P9]
- Advisor journal sequence (motion-J20): 1 Introduction; 2 Related Work (its map defers 7 papers to Section 5);
  3 Methodology; 4 Analysis; 5 Comparative Analysis (5.1 Selection of Papers, 5.2 Dimensions of Comparison,
  5.3 Comparison of Results, 5.4 Moving Targets); 6 Discussion and Conclusion (goal-mapped bullets);
  7 Future Work.

### 3.8 Thesis chapter

One student document (thesis, MS). Weak evidence; rules marked (inferred) generalize beyond it.

```
1 Introduction            ends with a chapter roadmap
2 Background              definitions from general to specific, one diagram per effect, a 4-class taxonomy
  Related Work            one paragraph per prior system (who, mechanism, evaluation, finding), then a
                          synthesis paragraph and a differentiation paragraph
3 Methodology             chapter roadmap; hypotheses, each with an idealized chart; then per study the same
                          subsections 3.x.1 Overview ... 3.x.11 Hardware Used
4 Results                 4.1 demographics ... 4.5 Comparison with Previous Work, 4.6 Summary, 4.7 Limitations
5 Conclusion              abstract-like recap: problem, remedy and its cost, proposal, studies with N, findings
6 Future Work             6.1 Short Term, 6.2 Medium Term, 6.3 Long Term
```

- Chapter roadmap form: "This report is structured as follows: Chapter 2 offers {..}. Chapter 3 details {..}.
  Next, chapter 4 presents {..}. Chapter 5 encapsulates {..}. Finally, chapter 6 talks about {..}." [thesis P15]
- Chapter opener: "This chapter presents the methodology used to conduct our study, focusing on {n} primary
  sections: {a}, {b} and {c}." [thesis P45]
- Up to four heading levels (3.2.4.1); limitations close the results chapter (4.7).
- (inferred) For a PhD thesis built from papers: one chapter per paper keeps that paper's section order from
  3.1; shared related work moves to one background chapter; each chapter opens with a roadmap sentence and ends
  with a one-paragraph summary.

### 3.9 Advisor-only types (no student example)

- Measurement study (twitch15, stream22): Abstract; Introduction (twitch15 has a contribution lead-in ending in
  a colon: "Our work complements these previous studies and fills gaps in the knowledge of {topic} in several
  ways:"); Related Work as one contrast paragraph per prior study, ordered by data date; Methodology (stream22:
  3.1 System and Game Selection, 3.2 Network Conditions, 3.3 Measurement Testbed, 3.4 Experiments); Analysis
  with one paragraph per figure; "Limitations and Future Work"; "Conclusions".
- System or simulator paper (bbr18): 2 {Algorithm} as a tutorial (not a related work survey); 3 {Artifact}
  (3.1 code); 4 Validation (4.1-4.5, each replicating a published scenario); 5 Evaluation; 6 Conclusion;
  7 Future Work (its own section, one short paragraph per item).
- Model paper (pd10, delay16): conceptual sections (classification, game phases, action taxonomy, or a model
  lineage such as "II-A Fitts' Law" ... "II-D Fitts' Law with Transmission Delay") come before Methodology;
  Discussion adjudicates between prior models, one paragraph per model.
