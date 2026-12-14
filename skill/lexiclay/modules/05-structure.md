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
  the student (inferred), except a numbered procedure paragraph (Section 8.6) and the abstract.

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

This is the lab's 2022-2023 user-study outline. For lab network and tool papers the default outline is shorter (Section 3.9).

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
- Lab network and tool paper (2022 onward, 8 of 12 have no Discussion; 5 of 12 and 6 of 13 have no separate Limitations
  section). Default outline: Introduction, Related Work, Method (testbed), Results, Conclusion. Usually do not add a
  stand-alone Discussion or Limitations section; a short Discussion subsection is acceptable only when results need a
  separate interpretation step. Hedge causes inline ("likely because", "may be due to", "suggests") while stating the
  measured result flat, and put caveats in a short closing paragraph that opens "This paper does not ..." or in the
  conclusion, followed by "Future work could ...". Example closing paragraph: "This paper does not evaluate uplink flows.
  Future work could extend the experiments to uplink traffic." A user-study paper in the student voice keeps its own
  Limitations section (Section 11) of short paragraphs, each opening "Our study ..." and chained with However,
  Additionally, Moreover. For the recipe of a mechanism paper see module 01, Section 3.5.
- System or simulator paper (bbr18): 2 {Algorithm} as a tutorial (not a related work survey); 3 {Artifact}
  (3.1 code); 4 Validation (4.1-4.5, each replicating a published scenario); 5 Evaluation; 6 Conclusion;
  7 Future Work (its own section, one short paragraph per item).
- Model paper (pd10, delay16): conceptual sections (classification, game phases, action taxonomy, or a model
  lineage such as "II-A Fitts' Law" ... "II-D Fitts' Law with Transmission Delay") come before Methodology;
  Discussion adjudicates between prior models, one paragraph per model.

---

## 4. Title

Evidence: five full student titles are readable in the bundle (fps500-J, spikes-P, gfx-i3D, timing-Q, peek-F); the titles of
fps500-W, atd-F, atd-W, leadrush-T, laststand-D, peek-D and the thesis are cut off in the extraction, so only their opening
words are known.

### 4.1 Form

- Length: 12-13 words in 5 of 5 readable titles (fps500-J 13; spikes-P, gfx-i3D, timing-Q, peek-F 12). Plan 10-14.
- Pattern A (4 of 5 readable full titles): "{Effects | Impact} of {IV} on {DV1} and {DV2} in {genre} Games"; keep it for full
  user-study papers. Pattern B (timing-Q; in the 2025-2026 student set 4 of 7 titles use the same catchphrase-dash-noun-phrase device):
  "{Key phrase} - {Impact} of {Specific IV} in {genre} Games", a short claim, a spaced hyphen, then pattern A.
- Order inside the title: IV first, then the outcome, then the game genre last. The IV carries the precision
  ("Event-Specific Frametime Spikes", "Frame Rates up to 500 Hz", "Network Latency on the Peekers Advantage").
- Genre words: "First-Person Shooter Game(s)" (3 of 5; fps500-J writes "First Person"), "Platformer Games" (spikes-P).
  Default: hyphenate First-Person.
- Spell out QoE: "Quality of Experience" appears in the spikes-P title; no acronym appears in any readable title.
- Tool, game and demo papers: "{GameName} - A {genre} Game for User Studies of {factor} ..." with a spaced hyphen, not a
  colon (leadrush-T is titled "Lead Rush - A First-Person Shooter for User Studies and Understanding Effects of Frame Time
  Spikes"; laststand-D's title is cut off). Demo papers open "Demonstration of {X}" (peek-D).
- Title Case for ACM and IEEE alike (module 09 for the venue's own rule).
- Never: a question, a verb phrase, "Towards", "A Study of", "Novel" (0 of 5 readable full-paper titles; the
  last three are inferred bans from absence). "Understanding" is avoided in full-paper titles but appears inside the
  tool-paper title of leadrush-T.

### 4.2 Examples (verbatim titles)

- "Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games" [spikes-P]
- "Effects of Network Latency on the Peekers Advantage in First-person Shooter Games" [peek-F]
- "Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games" [timing-Q]

### 4.3 Template

```
{Impact | Effects} of {IV with its range or kind} on {DV1} and {DV2} in {genre} Games
```

Check: the IV, at least one DV and the genre are all in the title; the words are in the abstract too.


---

## 5. Abstract

### 5.1 Form and length

- One paragraph, no citations, no figure references, no headings. Student: 147 words [112-169], 6.0 sentences
  [5.0-7.0]; observed 109-152 in the four student conference papers. Plan 140-160 words and 6 sentences (5 to 7).
- Advisor: median 245 words but with a heavy tail from extraction failures; read the readable ones (reflex-Q25 about
  155 words and 6 sentences; nav-CHI22 5 sentences; twitch15 5 sentences). Lab median 142 [98-209]. Advisor
  abstracts are as short as the student's.
- Numbers: 3 of 4 student abstracts checked (spikes-P, atd-F, peek-F) contain no result numbers, only N in spikes-P;
  fps500-J is the exception, with numbers that return in its Conclusion. Advisor abstracts of twitch15, stream22,
  reflex-Q25, delay16 are number-free. Default: no result numbers; N may appear.
- No "we" in the peek-F abstract; passive voice for the method is the student default ("An open-source ... game was
  modified ...", spikes-P; "s5 method (passive voice)", fps500-W). Advisor abstracts use "this paper presents".
- Never in an abstract: first-person singular, a roadmap, "novel", "first", a rhetorical question.

### 5.2 Move sequence (student)

| label | move | sentences | what it does |
|---|---|---|---|
| AB1 | Context | 1 | the domain and why it matters, general terms only |
| AB2 | Promise or problem | 0-1 | the benefit that is expected, or the harm the factor does |
| AB3 | Gap | 1 | "What is not well-known is ..." or "the effects of {X} on {task} are not well-studied" |
| AB4 | Aim | 1 | "This work investigates ..." / "This paper studies ..." |
| AB5 | Method | 1 | game, manipulation, measures; passive; sample size in words or digits |
| AB6 | Finding 1 | 1 | the main directional result |
| AB7 | Finding 2 | 0-1 | a contrasting or secondary result; in fps500-J, an extension result |

Order is fixed: AB1, AB3, AB4, AB5, AB6 always present (5 sentences); AB2 and AB7 are the optional sixth and
seventh sentences. Evidence: fps500-W has 7 sentences (context, promise, gap, aim, method, finding 1, contrasting
finding 2); spikes-P has five moves (problem and gap, aim, method, sample, two-part finding); atd-F six sentences
(problem, baseline, its cost, proposal, method, result); peek-F six moves (define, gap, method, design, findings,
secondary finding); fps500-J (context, gap, method, findings, extension).

### 5.3 Templates and examples

AB1+AB2 (fps500-J P1):
`{Domain} - and {actors} - often drive {advances}, with {hardware} pushing the limits of {tech}. {Factor}, in particular, promise to provide {benefit1} and {benefit2} to {users}.`

AB1+AB3 in one move (spikes-P P1, shape of the opener):
`{X} can disrupt gameplay in games, affecting both player performance and experience, but the effects of {X} on {task type} are not well-studied.`

AB3 (fps500-J P1): `What is not well-known is to what extent {users} benefit from {factor} in terms of {DV1} and {DV2}.`

AB4: `This paper studies the effects of {factor} - especially {extreme} - on {users}.`  or
`This work investigates how {X} impact players performing {task type} in a {genre} game.`

AB5 (spikes-P P1 shape): `An open-source {genre} game, {Game}, was modified to deliberately {manipulation} when players {action}, while recording performance and assessing quality of experience.`
Add the sample: `A user study with {N} participants ...`.

AB6 and AB7: `Results show that {DV1} {direction} as {IV} {changes}, but {DV2} {contrasting direction}.`
Directional words only. For a two-part finding use "while" or "but" inside one sentence (spikes-P, "two-part finding in one
paragraph").

Advisor shape (reflex-Q25): context, then stakes, then an "Unfortunately" gap with a "likely because" cause, then "To address these
shortcomings, this paper presents ..." (tool), then the dataset. twitch15: five-sentence funnel (context, gap, need, method,
findings).

### 5.4 Pitch abstract (testbed, game and demo papers)

leadrush-T has a 168-word abstract (Section 3.5): context, the missing tool, "this paper presents {Name}", features in
one list sentence, the dataset or release, and where to get it. No findings. Demo abstracts (peek-D, laststand-D) are
shorter (inferred, extraction incomplete): what is demonstrated, what a visitor sees, who benefits.
Template: `{Name} is a {genre} game built in {Engine} for user studies of {IV}. It provides {f1}, {f2}, and {f3}. {Name} and the data from {N} players are available at {where}.`

### 5.5 Journal abstract

fps500-J keeps the conference arc and adds one sentence at the end (AB7): `This paper extends {earlier venue} work with {extension} ...` and its finding. Stay inside 170 words.


---

## 6. Introduction (with the exact roadmap paragraph)

### 6.1 Length and shape

- Student: 9 paragraphs [5-11], 765 words [380-886], 3.0 sentences per paragraph [2.8-3.7]. Observed 338-802 words.
- Two lengths, set by the mechanism (Section 2.3): 4-6 paragraphs and 340-535 words when the IV is familiar (frame
  rate, frametime spikes: fps500-W, timing-Q, spikes-P, gfx-i3D, fps500-J); 9-11 paragraphs and 780-800 words when a
  networked mechanism must be shown on figures first (peek-F, atd-F). Default for a CHI PLAY paper on a familiar IV:
  7 paragraphs, 600-700 words.
- Funnel: broad context, then mechanism or example, then gap, then "this paper", then (optional) design preview,
  then roadmap. This is Swales CARS (territory, niche, occupy the niche) and the advisor's one-pager order (domain,
  narrowing, prior solutions that fall short, methods as verbs, results as nouns, roadmap; Part 3 of the bundle).
- Student introductions give no result numbers (0 of 7 maps read). A directional findings preview appears in 3 of 7
  (peek-F, atd-F, atd-W, which ends on its headline finding). Default: no results preview; numbers only in the Abstract
  and the Conclusion (fps500-J).
- Figure in the introduction: 1 figure in spikes-P ("Figure 1 from {Game} shows {task}") and fps500-J (Figure 1 shows the
  same event at three frame rates), 4 in peek-F, 3 in atd-F; none in fps500-W or timing-Q. Use one only when the
  reader needs to see the effect (a frame-rate illustration, a latency timeline, a level screenshot).

### 6.2 Move sequence (student)

| label | move | paragraphs | words | what it does |
|---|---|---|---|---|
| IN1 | Context hook | 1-2 | 70-110 | trend or market, with citations; ends with the benefit or cost to players |
| IN2 | Mechanism or example | 1-2 | 80-130 | why the factor matters in this genre; walks through a figure |
| IN3 | Second context or caveat | 0-1 | 60-100 | the other setting (cloud, networked) or "However" confound |
| IN4 | Gap | 1 | 60-90 | "remains underexplored", genre contrast, who benefits (numbered stakeholders) |
| IN5 | This paper | 1 | 80-120 | the object, the game, what participants did, what was logged |
| IN6 | Design and procedure preview | 0-1 | 60-100 | levels in parentheses, rounds, practice; no results |
| IN7 | Findings preview | 0-1 | 50-80 | directional only; networked papers |
| IN8 | Roadmap | 1 | 45-70 | one sentence, Section 6.4 |

(Words per paragraph are derived from 765 words over 9 paragraphs and the observed move maps; treat as inferred bands.)

### 6.3 Templates

IN1 (fps500-J P2): `{Field} continue to drive many advances in {tech} with improvements to {X} enhancing both {A} and {B} [N]. In {genre} games, {q1} and {q2} are essential, and {hardware} are sought out by {users} [N].`

IN1 alternative, problem first (spikes-P P2): `Advancements in {technology} continue to shape the gaming industry, allowing developers to {benefit} [N]. However, these {improvements} often come at the cost of {cost}, especially in {setting}.`

IN2 (fps500-J P3): `Figure {N} shows the same {event} - {gloss} - as it would be seen at three different {levels} ({a}, {b}, and {c} Hz). ... However, the benefits of {factor} must be considered in the context of {confound}.`
(the dash pairs are spaced en dashes in the source papers; write a gloss in parentheses or between spaced hyphens, never an em dash.)

IN3 (spikes-P P3): `In {setting}, {cause} can introduce {effect} similar to {local effect} [N], disrupting {A} and affecting the player's quality of experience (QoE). Understanding the impact of {X} on player performance and QoE can inform the design of {systems}.`

IN4 (fps500-J P4, spikes-P P4):
- `Despite the availability of {tech} for consumers, the extent to which {factor} affect {DV1} and {DV2} in {genre} remains underexplored. Understanding the impact of {factor} on players can help: 1) {stakeholder1} {benefit1}, and 2) {stakeholder2} {benefit2}.`
- `While the effects of {factor} on player performance and QoE have been studied extensively, particularly in {genre} games where {reason} [N, N, N], the specific effects of {X} on {task type} in games remain underexplored.`

IN5 (fps500-J P5): `To study the effects of {factor} on {users}, we designed and implemented a bespoke {genre} game - {Name} - that focuses on {core} while supporting {range}. Participants played {Name} for about {n} short rounds at different {levels} while logging {metrics} and {QoE} ratings.`
Aim form (spikes-P P5): `Our study aims to bridge this gap by examining the effects of {X} on {Y}.` peek-F: `Our paper seeks to address this by ...`
(one gap-closing sentence stands in for a contribution list).

IN6 (spikes-P P6): `Participants played {n} practice rounds to familiarize themselves with the best-case ({a} ms) and worst-case ({d} ms) {X} conditions, followed by {m} collection rounds.`

IN6 for a journal (fps500-J P6): `This paper extends that work with: 1) additional analysis of {X}, and 2) a comparison of our findings with prior work on {topic} ...` Inline numbering "1) ... 2) ..." and a lettered sublist "a) ... d)" in the same sentence; no bullets.

### 6.4 The roadmap paragraph (exact form)

Five of the six student papers whose maps were read (fps500-W, fps500-J, spikes-P, peek-F, atd-F) end the introduction with exactly
one roadmap paragraph of one sentence; atd-W (4 pages) has none. Form:

```
The rest of this paper is organized as follows: Section 2 {provides | summarizes} {background and related research};
Section 3 {describes | outlines} {the study methodology}; Section 4 {analyzes} {the results}; Section 5 {discusses} {key
findings and their implications}; Section 6 {identifies} {study limitations}; and Section 7 {summarizes | concludes}
{the paper}.
```

Real instances: "The rest of this paper is organized as follows: Section 2 provides background and related research; Section 3
describes the study methodology; Section 4 analyzes the results; ..." [fps500-J P7]. spikes-P P7 adds a gloss after a dash
for Methodology and a combined close: "Section 7 summarizes our conclusions and suggests possible future work".

Rules, all checkable:
- Opener "The rest of this paper is organized as follows:" with a colon; clauses separated by semicolons; "and" before the last.
- One clause per top-level section, in order, so that the clause count equals the section count minus Introduction.
  Every numbered section is named (fps500-W, nav-CHI22 "roadmap naming every section"); skipping one is a defect (fv-MM24 skips
  Section 5 and is the only exception seen).
- 45-70 words; present tense; the verb names the action of the section, not its topic ("analyzes", not "is the analysis").
- If a section is a Future Work section, it gets its own clause; if future work closes the Conclusion, the Conclusion clause says
  "and suggests possible future work" (spikes-P) or the Limitations clause points ahead (peek-F).
- IEEE venues use Roman numerals in the clauses ("Section II"); module 09.
- Advisor form: the same single sentence (fv-CHI23: "This paper presents" plus the full roadmap in one sentence; twitch15 and
  reflex-Q25: one semicolon-separated sentence; motion-J20: chained with semicolons).
- fps500-J has a different final section list ("Section 5 compares ..."); a journal extension names its added section.
- Omit the roadmap in a 4-page work-in-progress paper (atd-W) and, by length, in a 2-page demo (inferred).

### 6.5 Student and advisor variants

Student: no contribution list, no numbered RQs, no result numbers, no "novel", no "to the best of our knowledge"; the contribution is IN5
in a single sentence; stakeholders numbered inline.
Advisor (move maps of nav-CHI22, fv-CHI23, csgo21, delay16, twitch15, cloud14, motion-J20, stream22):
- Longer funnel with stepwise gaps: "Gap 1", "Gap 2", then "Gap summary + consequence" (csgo21, stream22 has three gaps).
- Gap paragraphs open with an adverb of regret ("And, unfortunately,", "Unfortunately") and often end with "to the best of our
  knowledge" (fv-CHI23).
- Prior-work strands each end with a "generally found" summary, then "While informative ..." turns to the gap (fv-CHI23).
- The introduction previews headline numbers in game terms (csgo21, cloud14, fv-MM24 "headline result"). The student does not.
- Contribution statement: a summary paragraph with ranges (delay16); a lead-in ending in a colon, "Our work complements these
  previous studies and fills gaps in the knowledge of {topic} in several ways:" (twitch15); a numbered need statement that doubles as
  goals (motion-J20).
- Journal papers disclose the earlier conference paper and what is new (motion-J20), as the student does in fps500-J IN5-IN6.
- When two systems differ, the advisor justifies the genre and population in a paragraph (csgo21 "Target population and genre
  justification").

### 6.6 Networked-mechanism variant (peek-F, atd-F)

Eight to eleven paragraphs: market hook (IN1); mechanism with a figure walkthrough (IN2, Figure 1); a second factor shown on its own
figure (IN3); gap, value, response, apparatus and IV levels in parentheses (IN4 + IN5 in one paragraph in peek-F); second study
introduced and why (peek-F); findings preview (IN7); roadmap (IN8). atd-F: genre and architecture narrowing; the problem as a concrete
two-client scenario (Figure 2); the baseline, then "However" its cost (Figure 3); proposal, mechanism and expected benefit; aim, risk and
inline RQs; approach; findings preview; roadmap.


---

## 7. Related work (and Background)

Content of the review (which studies, how to cite, how to compare) is module 08. This section fixes the shape.

### 7.1 Length and shape

- Student: present in 6 of 10 papers; 17 paragraphs [9-34], 1,037 words [702-1,988], 3.1 sentences per paragraph. Observed in
  full student papers: 9-17 paragraphs, 671-1,319 words. Advisor: 20 paragraphs [10-26], 1,226 words; lab 8 paragraphs [3-21],
  590 words. Plan 10-14 paragraphs and 700-1,100 words for a CHI PLAY paper (Section 3.1 budget).
- Average paragraph: about 60-75 words. A paragraph about one study is 25-60 words and 1-3 sentences; a topic paragraph with
  two studies is 70-110 words.
- Two to three numbered subsections (2.1-2.3), each a topic area, ordered from the broadest area to the closest prior work
  (spikes-P, fps500-J, peek-F). atd-F has two (2.1, 2.2) and nests 2.2.1 and 2.2.2 as run-in headings.
  Short papers use bold run-in cluster labels without numbers (fps500-W) or two subsections (timing-Q).
- The section starts with one signpost sentence (RW0) and ends with positioning (RW7) in 4 of 5 maps read (fps500-W, fps500-J,
  spikes-P, atd-F contrast with the closest work); peek-F is the exception: 2.3 ends on a cited study with no summary
  (anatomy s6). Default: end with RW7.
- Review style: one study per sentence or per short paragraph, leading with author names, past tense, the finding with a number
  where the paper has one (e.g. "Performance declined significantly below {v} f/s ({ms} ms frame time)" [spikes-P P9]). The
  student never uses a synthesis table (peek-F: "No related-work comparison table").
- A topic that the paper does not study but needs (latency compensation in peek-F 2.2; time warp in atd-F 2.2.1) gets a
  "Relevance disclaimer" sentence: say that it is not studied here and why it is still reviewed.

### 7.2 Move sequence (student)

| label | move | where | what it does |
|---|---|---|---|
| RW0 | Section signpost | section start | "This section describes related work in {three} areas: {A}, {B}, and {C}." |
| RW1 | Topic sentence + two studies + synthesis | start of each subsection | claim about the area, two studies, one synthesizing sentence |
| RW2 | Single-study paragraph | middle | one study: finding, number, moderator |
| RW3 | Own prior work | any | the lab's earlier result, third person or "We [N]" (Section 7.4) |
| RW4 | Bridge to technology | between areas | technologies that mitigate the effect; definitions; one study |
| RW5 | Model or QoE-model study | middle | "developed a model ... accounting for roughly {x}% of {variance}" |
| RW6 | Closest prior work | last subsection | the study nearest to this one, with its ceiling |
| RW7 | Positioning | section end | how this paper differs; ends the section |
| RW8 | Gap | end of a subsection | one to two sentences on what the catalogue above leaves unknown (peek-F 2.1 ends with a Gap paragraph) |
| RW9 | Relevance disclaimer | technique subsection | why a technique that is not studied is reviewed |

### 7.3 Templates

RW0 (spikes-P P8): `This section describes related work in {three} areas: {A}, {B}, and {C}.`
RW0 with subsection numbers (fps500-J P8): `This section summarizes studies related to our work in three areas: {a1} (Section 2.1), {a2} (Section 2.2), and {a3} (Section 2.3).`

RW1 (spikes-P P9): `Researchers have explored how {X} impacts {Y}. {Surname} and {Surname} [N] analyzed how {X} impact {Y} across {conditions}. Performance declined significantly below {v} f/s ({ms} ms frame time), particularly in {tasks}. ... In contrast, for {domain}, {Z} was more critical.`
RW1 (fps500-J P9): `{Factor} is a common {QoE} metric, and its relationship with {quality} has been studied across {domain}. Early work by {Author} et al. [N] analyzed .... Across both studies, {synthesis}.`

RW2 (fps500-J P10): `{Author} et al. [N] found that {DV} decreased as {IV} dropped following {trend shape}, with {moderator}. They proposed a model to predict {DV} based on {features}, emphasizing the need for {implication}.`
One-sentence form (spikes-P P14): `{Surname} et al. [N] showed that {X} in {platform} significantly affected both {A} and {B} in a "{Game}" game, with {side effects} across {range} f/s.`
Numeric form (spikes-P P11): `{Surname} and {Surname} [N] showed that performance at {a} f/s ({ms} ms frame time) was about {p}% higher than at {b} f/s ({ms} ms frame time), while {c} f/s and {a} f/s did not differ significantly.`

RW4 (fps500-J P15): `Technologies like {T1} and {T2} help mitigate these effects. {Author} et al. [N] focused on two key aspects in their study on {T1}: {a}, which is {definition}, and {b}, which {definition}.`

RW5 (fps500-J P17): `{Author} et al. [N] developed a QoE model from {k} studies over {n} games considering .... They found that {predictors} were strong predictors of {DV}, accounting for roughly {x}% of {variance}, though {caveat}.`
Chained with "Similarly" (spikes-P P17): `QoE models have also incorporated {X} to predict gaming quality. ... Similarly, {X} was shown by {Surname} et al. [N] to {finding}.`

RW6 (fps500-J P20): `Claypool and Claypool [N] examined how varying {factor} impact {DV} through the lenses of {conditions}. Generally, when {factor} dropped below {x} f/s, users performed worse, especially in tasks that required ....`
(spikes-P P19): `{Surname} and {Surname} [N] examined the effects of {X} on {Y} in a {task}-focused {game}. ... These findings motivated our investigation into how {X} affect {tasks}.`

RW7 (fps500-J P24, spikes-P P20):
- `Our current paper: extends previous research by focusing on {extreme}, up to {x} f/s in {genre}. Unlike prior studies that {confound}, our research isolates {factor} as the primary factor of interest and evaluates ... objective {DV1}, subjective {DV2}, and {DV3}.` (the source leads with a run-in "Our current paper" label.)
- `Our study examines the impact of {X} in a {game}. Unlike previous research that considered {alternative}, we focus on their effects during {our scope}.`

RW9 (peek-F 2.2, atd-F 2.2.1): one sentence, then the technique taxonomy with one-sentence definitions and one closest study, then own configuration.

### 7.4 Student and advisor differences

- Own work: the student cites the lab's papers in the third person ("Claypool and Claypool [2]", "Tokey et al. [9]") or in the passive
  with the citation at the end ("have also been shown to reduce {Y} ... [N]", fps500-J P14, spikes-P P18). spikes-P also uses
  "We [N] evaluated ..." in RW3 (P10, a two-sentence "We [N] ... We [N] further showed ..." pair). fps500-J and timing-Q never use
  "we [N]". Default: third person or passive.
- Advisor related work is longer per paragraph (20 paragraphs, 1,226 words), organized by prior study with a contrast to this paper
  ("one contrast paragraph per prior study, ordered by data date" in the measurement papers twitch15 and stream22), and ends a
  subsection with a gap (as peek-F does). It can run to 5 subsections (csgo21).
- Background, not Related Work: when the reader needs the mechanism first (atd-W "2 Background": 2.1 effect 1, 2.2 effect 2,
  2.3 the baseline technique, one worked example across Figures 1-3; bbr18 tutorial; model papers' conceptual sections), name the
  section Background and let each paragraph state how the item relates to this work (advisor recipe, Part 3).
- Journal extension: related work stays as the conference version and adds a comparison section later (Section 3.7); the added
  studies are not reviewed twice.


---

## 8. Methodology and its subsections

What the study design must contain is module 01; this section fixes order, paragraph moves and size.

### 8.1 Length, shape and ordering rules

- Student: 22 paragraphs [16-43], 1,330 words [863-2,511], 3.3 sentences per paragraph. Observed single-study papers: 16-29
  paragraphs, 901-1,741 words (spikes-P 20 / 1,326; gfx-i3D 29 / 1,741; timing-Q 17 / 1,234; peek-F 22 / 1,412). Methodology is
  the longest section in 6 of 6 student conference papers (24-40% of the body). Plan 20-26 paragraphs and 1,300-1,800 words.
- Opening paragraph (ME0): one to three sentences, purpose clause then method (Section 8.2). Then 4-6 numbered subsections.
- Fixed order: game, modifications or architecture, experimental configuration (conditions, order, questions, logs), procedure,
  hardware. Demographics goes to the Analysis (default, 6 of 8) or closes the Methodology (spikes-P 3.4, gfx-i3D 3.5).
- Every parameter that the reader could vary is a number with a unit (a respawn time in milliseconds, speeds in meters per second,
  a fire rate in rounds per minute and per second). Every non-obvious choice gets a rationale clause in the same sentence
  ("selected based on pilot tests", "in order to prevent {threat}", "to let us {rationale}").
- Listing form: a colon list inside a sentence for specs and update order; a bullet list only for task definitions, IV levels and
  questionnaire items, each bullet a full sentence or a short noun phrase with a bold or italic label only when the source does so
  (timing-Q uses none). One lead-in ending in a colon per list.
- Footnotes only for tool and game URLs ("Footnotes are used only for tool URLs", gfx-i3D). Cite the engine and the game with [N]
  plus a footnote link in the first sentence about them.
- Past tense for what participants did; present tense for what the game does and for hardware states ("The game involves controlling
  an avatar ...", "The participant's computer was ...").

### 8.2 ME0: opener

Templates (fps500-J P25, spikes-P P21, peek-F "Overview with purpose clause"):
- `To investigate the effects of {factor} in {genre}, we conducted a user study using a custom {genre} game called {Name}. The game was modified to fit our study, running each round at a controlled {factor} while recording objective {DV1} and subjective {DV2}.`
- `To investigate the effects of {X} in a {game type}, we conducted a user study with a modified version of the open source {genre} game called {Game}.{footnote}`
Multi-study papers (atd-F): open with the multi-study design rationale, then a numbered procedure (Section 8.9).

### 8.3 Subsection 1: Game Description (ME1-ME6)

Paragraphs 5-8, 150-400 words (inferred from totals). Heading: "Game Description" (fps500-W, fps500-J, peek-F), "Game Overview"
(spikes-P).

| label | move | template (source) |
|---|---|---|
| ME1 | Identity, engine, features, link | `{Name} [N]{fn} is a {genre} game developed in {Engine Version} to run at {capability} ({x}+ Hz). It features {f1}, {f2}, and a configurable system for controlling {settings} and collecting data.` [fps500-J P26] |
| ME1b | Prior academic use | `{Game} has also been used in other academic studies [N, N, N].` [spikes-P P22] |
| ME2 | Core loop and entity rules | `The game involves controlling an avatar to {goal}, encountered one at a time, while {constraint}. The Enemy is a {description} that requires {n} hits to destroy. ... After {event}, a new one respawns in {t} milliseconds.` [fps500-J P27] |
| ME3 | Spatial and speed numbers | `The {enemy}'s respawn location is dynamically set within {region}, {a} to {b} Unity meters from the player ... moves at {v} meters per second, slightly faster than the player's {v2} meters per second.` [fps500-J P28] |
| ME4 | Cues, UI, audio | `The game provides visual and audio cues for {X}. {Visual cue}, growing brighter as .... Positional audio indicates {Y}, with distinct sounds for {s1}, {s2}, and {s3}.` [fps500-J P29] |
| ME5 | Weapon | `The study used a {weapon} with a {n} rounds/minute ({m} rounds/s) fire rate. Hits are detected via {method} ... with a {t}-second reload animation.` [fps500-J P31] |
| ME6 | Scoring | `Players earn {a} points per hit and {b} points per kill but lose {c} points per death. Scores can drop below zero.` [fps500-J P32] |

Task games (spikes-P): ME2 becomes a list lead-in plus bullets: `For our study, we designed {k} types of levels using {tool}, each level focusing on a single task. They are:` then `{Task Name}. The player must {verb phrase} (see Figure {N}{x}).` per task (8 tasks), then a rationale paragraph
(`We designed custom levels to isolate specific tasks and control difficulty.`), UI and scoring, audio, and one figure walkthrough
paragraph (`Figures {N} and {M} illustrate the {k} level designs ... The red blocks are {meaning} ...`).
Networked game (peek-F): platform extension (footnote + citation + figure pointer), map and scoring rules, map figure walkthrough
where each constraint has a rationale, weapon spec with rationale, streaming with its two purposes, harness and logging.

### 8.4 Subsection: Modifications and architecture (ME7-ME8)

Include when the game is modified or when a latency-confound objection is likely. 2-4 paragraphs, 150-300 words (inferred).
Headings: "Modifications for Experiments" (spikes-P), "Architecture and Latency" (fps500-J, added in the revision).

ME7 (spikes-P P28): `For our study, {Game} was instrumented to introduce controlled {X} during several game events. {X} are thrown using a {design}. Each task has {trigger area}. ... The timer stops counting if {cond} and is reset if {cond} in order to prevent {threat}.`
Add: `This method ... is customizable in that {A} as well as {B}, making it useful for {scope}.`
ME7b (spikes-P P29): `The {X} magnitudes were {a} ms, {b} ms, {c} ms and {d} ms, selected based on pilot tests. Moreover, based on preliminary measurements across {systems}, this range ({a} to {d} ms) covers {coverage}. The frame rate was set to {fps} f/s for all rounds.`
ME8 (fps500-J P33-P36), four paragraphs: (1) unmodified loop plus the frame-limiting API: `{Name} uses {Engine}'s standard game loop without modifications so has no additional latency beyond the underlying engine and operating system.` (2) the input path, ending in a triple negation `There is no additional {x}, no {y}, and no {z} beyond what {Engine} and the operating system provide by default.` (3) update order as a colon list, VSync decision and a scoped justification, (4) a forward pointer: `The end-to-end latency that results from this architecture ... is measured directly using the {tool} and reported in Figure {N} (described below in Section {x}).`

### 8.5 Subsection: Experimental Configuration or Harness (ME9-ME12)

3-6 paragraphs, 200-400 words (inferred). Headings: "Experimental Configuration" (fps500-J), "Experimental Harness" (fps500-W), "User Study" (spikes-P 3.3, peek-F 3.2).

ME9 summary + design (fps500-J P37, P38): `This study configured {Name} to run {design}, prompting the user with a {QoE} question after each round and writing per-round logs to disk. The remainder of this subsection describes those settings.`
`The game consists of {t}-minute rounds played at different {levels}. This study explored {count word} {levels} - {v1}, {v2}, ... and {vk} frames per second - each played twice for a total of {n} main rounds. Prior to the main rounds, participants played {m} practice rounds ... The order of the main rounds was arranged using a Latin square to balance {conditions} across sessions.`
Practice rounds: one at the best condition and one at the worst (spikes-P P30: "one with {cond} to represent the {best} condition and one with {cond} to represent the {worst} condition").
ME10 counterbalancing implementation (fps500-J P39, spikes-P P31): `A session ID tracked each row of the Latin square. After a user completed a session, the session ID was incremented and saved to a file.`
ME11 questionnaire (spikes-P P32-P36): lead-in `After the round ended, players were asked about their experience for that round via {n} questions:` then bullets
`Rate the {Construct} of the Round ({low anchor}) 1 to 5 ({high anchor}) via a slider.` and `Was the {Construct} of the Round Acceptable? Yes / No via a radio button.` Then one sentence on why the acceptability item exists.
ME12 logs: `The game generated logs to track {x}, {y}, and {z}, which were used in our analysis.` (one sentence; at the end of the subsection.)

A conditions table (levels, repetitions, rounds) is common in student papers (Table pointer in the same paragraph as the design).

### 8.6 Subsection: User Study Procedure (ME13)

Two forms. Pick by the number of steps and by the venue.
- Prose form, one chronological paragraph (fps500-W, fps500-J), 120-200 words: `The user study procedure was approved by the university's institutional review board. It began with recruitment through {c1} and {c2}. Participants selected from availability time slots using {tool}. Before participating, each user read and signed a consent form ... and completed an optional demographic survey.` Then reaction time test, practice rounds, main rounds, logs, duration, compensation or raffle. Order: IRB, recruitment, scheduling, consent, survey, reaction test, practice, rounds, duration, compensation.
- Numbered form (peek-F steps (1)-(7); atd-F steps (1)-(10)): a lead-in sentence with IRB note, then each step a sentence or short paragraph starting with the step number in parentheses. Use for 3+ studies or a procedure of 7+ steps. This is the one place where a body paragraph may exceed 7 sentences.
Step order in peek-F: (1) screener contents, then (2)-(7), then duration and pay in a closing paragraph.
spikes-P and timing-Q do not report IRB, recruitment channel or pay (anatomy s6); fps500-J does. Default for a CHI PLAY paper: report all of them.

### 8.7 Subsection: Hardware (ME14-ME16)

2-3 paragraphs, 100-250 words (inferred). Heading "Hardware" in 4 of 4 maps (fps500-W 3.4, fps500-J 3.5, spikes-P 3.5, peek-F inside 3.2).
ME14 spec (fps500-J P44): `The participant's computer was a high-end gaming PC: an {MONITOR} monitor overclocked to {x} Hz, {res} pixels, an {CPU} CPU, {RAM}, an {GPU} GPU, a {SSD}, and a {mouse} mouse. This PC allowed {Name} to run consistently at extremely high frame rates.`
Short form (spikes-P P39): `Our users participated on a PC running {OS} with {CPU} CPU, {GPU} GPU and {RAM} GB of RAM, with a {Hz} Hz, {W}x{H} {monitor} monitor.`
ME15 latency (spikes-P P40): `The local input latency was measured using a {fps} f/s camera ({model}). ... This measurement method was done {n} times on our client, yielding an average of {m} ms, ranging from a low of {lo} ms to a high of {hi} ms with a standard deviation of {sd} ms.`
ME16 verdict (fps500-J P46): `The graph shows the PC provides consistent control of {factor} for the full range of {factor} studied ({a} - {b} f/s) ... This shows the hardware maintained the intended {levels}.`
Rule: the hardware subsection ends with a sentence that says the rig is adequate for the study.

### 8.8 Demographics (ME17)

One paragraph, 100-150 words (spikes-P 147, gfx-i3D 122). Details in Section 9.3 when placed in the Analysis.

### 8.9 Multi-study methodology (atd-F, peek-F)

Shared design first, as one numbered procedure (atd-F 3: ten steps: games, architecture, latency simulation, the conditions with a
nested list, harness, logging, hardware, IRB and recruitment, procedure, analysis scope), then one subsection per study ("3.1 Study 1
- Zombiefield", "3.2 Study 2 - Last Stand", "3.3 Study 3 - Color Clash") with the same internal order: goal, game, mechanics, conditions,
questions, then a "3.4 Summary" comparison table. Each study's goal paragraph says what is new relative to the previous study.
peek-F adds "3.3 Tournament": timing, invitation, prize, seeding, streaming, then the "only difference" argument that makes the
tournament comparable. 40+ paragraphs and 2,500 words are normal here (atd-F 43 / 2,547).

### 8.10 Advisor differences

Advisor methodology is organized as game selection or game name, testbed setup or IV implementation, then a long User Study Procedure
(11-13 paragraphs, 776-813 words in nav-CHI22, fv-CHI23, csgo21). Advisor recipe: restate the problem in 1-2 sentences, list the steps
as verbs up front, one subsection per step, each with its design rationale (why this tool, this range, what was rejected).


---

## 9. Analysis (results)

Statistical choices are module 03 and figure design is module 04; this section fixes order and paragraph moves. The student heading is
"Analysis" (fps500-W, fps500-J, spikes-P, atd-F) or "Results" (atd-W; advisor papers use both).

### 9.1 Length and shape

- Student: results present in 8 of 10 papers; 14 paragraphs [7-20], 856 words [339-934], 3.0 sentences per paragraph [2.8-3.0].
  Observed in full papers: spikes-P 7 / 343, gfx-i3D 12 / 695, timing-Q 14 / 868, atd-F 18 / 1,068, fps500-J 20 / 1,527 (the longest, with
  Behavior and Statistical Significance subsections). Plan 9-15 paragraphs and 600-1,000 words.
- The figures carry the results (13 figures per paper, 4 tables): about one paragraph per figure or figure pair (Section 2.3). The
  prose decodes the figure, states the trend, and states the test; it does not repeat the plotted values (spikes-P: "No mean success
  rates or QoE values in the text").
- Order of subsections (default): Demographics; the subjective measure (Player Experience); the objective measure (Player Performance);
  Player Behavior if a behavior log exists; Summary if the paper has 2+ studies. Experience first in 4 of 6 papers with both DV families;
  performance first in spikes-P and timing-Q.
- One DV block (4.2, 4.3) always runs: define the measure, decode the figure, read the trend, test it, interpret.
- Every figure is cited in the text before it is read ("Figure {N} shows ...", module 04). A figure that is never cited is a defect
  (gfx-i3D Figure 1 is the one lapse in the corpus).
- The section ends without a closing summary paragraph in timing-Q (anatomy s6); atd-F and fps500-J close with a Summary subsection.
  Default for one study: no Summary; end on the last result and let Discussion do the interpreting.
- Run-in subsection headings are used for sub-measures inside a DV block (fps500-J "4.3.2 Accuracy."; atd-F "Zombiefield.",
  "Last Stand.", "Color Clash.", "Summary.").

### 9.2 AN0: the section roadmap

One sentence, directly under the heading (in 5 of 5 student maps with an Analysis):
- `This section presents an analysis of data from {N} participants, beginning with {DV1} and followed by {DV2}.` [spikes-P P41]
- `This section provides the participant demographics (Section 4.1), followed by an analysis of {Name} player experience (Section 4.2), performance and behavior (Section 4.3), and ending with ...` [fps500-J P47]
The roadmap names the order of the DVs; it gives no result.

### 9.3 Demographics (AN1)

One paragraph of 100-150 words (a second paragraph per study in a multi-study paper: atd-F 4.1 has one per study plus a table).
- `A total of {N} players participated in the user study. Table {k} summarizes their demographics. Numeric values are means with standard deviations in parentheses.` [fps500-J P48, spikes-P P37]
- Then age (M, SD, range), gender as a percentage of the majority, skill or experience ratings with the scale ("from 1 (low) to 5 (high)"),
  weekly gaming days and hours, and the reaction-time test result with one interpretive clause (`Reaction times were quick (M = {m} ms, SD = {sd}), typical of experienced gamers.` [spikes-P P38]).
- peek-F reports reaction time against a norm and adds a gender caveat. Demographics are never used as covariates (anatomy s6); do not
  invent a subgroup analysis.

### 9.4 DV block (AN2-AN8)

| label | move | sentences | template (source) |
|---|---|---|---|
| AN2 | Subsection opener or measure definition | 1-3 | `This subsection presents an analysis based on {M1}, which provides an aggregate measure of {construct}, and on {M2}, which provides a lower-level {construct} measure.` [fps500-J P49]; `To evaluate player performance, we employ a {metric}. ... We then calculate the {metric} for a player by converting the ratio of {A} to {B} into a percentage.` [spikes-P P42] |
| AN3 | Figure decoding | 2-3 | `Figures {N} and {M} present the {DV} analysis based on {IV}. The x-axes are the {IV} and the y-axes are the {DV}. Each point is the mean value across all users for that condition, shown with a 95% confidence interval.` [spikes-P P43] |
| AN4 | Trend and test | 2-4 | `From Figure {N}, small {X} (e.g., {a} ms) do not significantly impact {DV}, but larger {X} ({b} ms or more) do lower performance. A one-way ANOVA confirmed a significant effect of {IV} on {DV}, F({df1}, {df2}) = {F}, p < 0.001.` [spikes-P P44] |
| AN5 | Second view (per task, per skill group) | 1-2 | `From Figure {M}, tasks requiring {property} (e.g., {task}) are affected by {X} more so than tasks that do not.` [spikes-P P44] |
| AN6 | Same layout for the next DV | 1-2 | `After each round, participants rated the {construct} of the round from 1 (low) to 5 (high), which we refer to as Quality of Experience (QoE). Figures {N} and {M} display these results. The axes and data are as for Figures {A} and {B}, but the data is the QoE rating instead.` [spikes-P P45] |
| AN7 | Rule out an alternative | 1-2 | `The same trends hold for {DV} as for {DV0}, albeit with .... This suggests that {differences} are not due to {alternative} (i.e., ...) but is instead due to {mechanism}.` [fps500-J P53] |
| AN8 | Threshold to practical limit | 2-3 | `These thresholds can be used in conjunction with data from Figure {N} to ascertain how {X} must be limited by a game system in order to achieve acceptable QoE. For example, {X} smaller than {a} ms will always be acceptable, whereas {X} {b} ms or larger will always be unacceptable.` [spikes-P P47] |

Figure reuse: when two DVs share a layout, the second paragraph says so instead of repeating the legend (AN6; gfx-i3D uses small-multiple line plots with CIs).
Wording of trend statements: "do not significantly impact", "do lower", "follow the trends in", "albeit"; use "significant" only for a test that was run (module 03).
Inferential statistics vary a lot: spikes-P one-way ANOVA with an inline F string; fps500-J Welch's t-tests on adjacent pairs with a table; gfx-i3D paired t-tests on extreme contrasts only; timing-Q and peek-F none (R2 values, mean with 95% CI only). Choose by module 03, then keep the same paragraph position (AN4).

### 9.5 Statistical significance subsection (fps500-J pattern)

Use when the question is "where do gains stop". Two paragraphs.
- `To identify where {IV} gains stop being meaningful, we ran Welch's t-tests on each adjacent pair of {levels} for {DV1}, {DV2}, and {DV3}. Welch's is used because {reason}. Table {N} reports the mean difference, t-statistic, degrees of freedom, p-value, and Cohen's d for each statistically significant pair.` [fps500-J P54]
- `{DV1} gains are significant only at the two lowest transitions ({a} vs. {b} and {b} vs. {c} f/s), {c} vs. {d} f/s is close (p = {x}), and nothing above it has a statistically significant difference. ... In contrast, {DV3} improvements are statistically significant through {k} consecutive transitions ... In short, ....` [fps500-J P55], with a Bonferroni robustness check.

### 9.6 Behavior subsection (AN9; fps500-J 4.5, fps500-W 4.4)

Five moves in 5-7 paragraphs: (a) opener and figure walkthrough with the definition, the averaging and the 95% CI (`This subsection analyzes the effects of {IV} on player behavior, here focusing on {B}. Figure {N} shows ... averaged across all users and all rounds with 95% confidence intervals ...` [fps500-J P56]); (b) interpretation, then "Note," plus an artifact check; (c) a grouping method (`We categorized players based on {metric} as a proxy for skill, grouping them into three categories` [P57]); (d) a conjecture in one sentence (`We conjecture that in {genre}, such as {Name}, how readily a player discerns {IV} - low or high - is largely impacted by {B}.` [P62]); (e) a test of the conjecture (`To test this, Figure {N} shows the correlation between {QoE} and {B}.` [P63]), interpretation of both extremes with "Conversely" (P64), extension to all levels with slopes and n per fit (P65), and a hedged wrap-up with "may" (P66).

### 9.7 Summary subsection

Only for multi-study papers (atd-F 4.5: pooled cross-study difference plots, with run-in "Responsiveness." and "Fairness." paragraphs) and for a section that closes a DV (fps500-J 5.4 below). 1-2 paragraphs, 100-200 words (inferred).

### 9.8 Comparison section (journal extension; fps500-J Section 5)

fps500-J puts a full section "5 Comparison with Other Work" between Analysis and Limitations (19 paragraphs, 1,477 words); it stands in for the
Discussion (Section 10). Moves: 5-opener places the study in a body of work (`Our study extends a body of work that has examined how {IV} affect {users} under tightly controlled tasks.` [P67]); a normalization paragraph (data reconstructed from published figures, normalized to a baseline, P68); 5.1 Methodologies, one paragraph per prior study with a run-in label ("{Author} - {Game}:") ending on the condition chosen for the comparison (P69-P73); 5.2 Player Performance with one verdict per subplot (aligns, reinforces, diverges; P74); 5.3 Player Experience, only the comparable studies, quoting the prior prompt (P82-P84); 5.4 Summary framed as a question, `This section makes an additional scientific contribution in answering the question: {question}?` [P85] (the single rhetorical question in the paper), closing with "Together, ...". The cost is 25% of the paper; use only for a journal extension (Section 3.7).

### 9.9 Advisor differences

Advisor analyses are longer (8 paragraphs [6-34]; nav-CHI22 21 / 1,694 and csgo21 19 / 1,140 for full papers), report tests inline (ANOVA, t-tests, effect sizes; this is the lab's 2022-2023 user-study form, and the newer papers limit tests to one or two headline results, module 03 Section 4.4), split "Results" and "Analysis" in nav-CHI22 (demographics and a summary table first), and use bullet lists to map findings onto stated goals (motion-J20 Discussion and Conclusion). The student default stands: one section, figure-driven.


---

## 10. Discussion

### 10.1 Whether and how long

- Student: a separate Discussion section in 6 of 10 papers (0.60); 4 paragraphs [3-18], 316 words [220-1,381], 3.8 sentences per paragraph.
  Observed: spikes-P 2 / 213, timing-Q 2 / 247, gfx-i3D 4 / 314, peek-F 3 / 372, atd-F 3 / 218, fps500-W 8 / 548 (the outlier, because it checks a
  conjecture with new analyses). fps500-J has none: Section 5 "Comparison with Other Work" plays the role (Section 9.8).
- Plan 3-4 paragraphs and 250-450 words. Advisor: 4 paragraphs [3-7], 520 words; fv-CHI23 7 / 1,085; present in 3 of 14 advisor papers (0.21).
- No subsections, no new figures in the student default (fps500-W adds new analyses and figures as the exception), no bullet lists.
- Citations: none in spikes-P, gfx-i3D (anatomy s6); the discussion reasons from the paper's own data and common knowledge (peek-F: "interpret
  against common knowledge, speculate on mechanism, draw a methodological implication (no new statistics)").
- Heading: "Discussion" (spikes-P 5, peek-F 5, atd-F 5, fps500-W 5); "Discussion and Limitations" in the 4-page atd-W (3 paragraphs, 251 words).

### 10.2 Move sequence (student)

| label | move | sentences | what it does |
|---|---|---|---|
| DI1 | Restated main finding | 1-2 | one sentence that states the principal result in words, not numbers |
| DI2 | Mechanism or reason | 1-2 | "This is because ..." or "suggests that ..." with a hedge verb |
| DI3 | Contrast or second finding | 1-3 | "In contrast, ...", "Notably, ...", "However, ..." for a result that breaks the first |
| DI4 | Qualification | 1 | "Still, {qualification}." |
| DI5 | Recommendation or threshold | 1-3 | what a developer, designer or experimenter should do, with the number from the Analysis |
| DI6 | Methodological implication | 1-2 | for people running user studies (peek-F) |

Order: DI1, DI2, DI3, DI4, DI5. DI6 is optional. Three paragraphs: (DI1+DI2), (DI3+DI4), (DI5, optional DI6).

### 10.3 Templates

DI3 (spikes-P P59): `In contrast, player perception of {construct} degrades regardless of {property}. Even in tasks where player performance remains largely unaffected by {X}, players still noticed {effect}. Still, {qualification}.`
DI5 (spikes-P P59): `Since QoE scores above {a} were nearly always reported as acceptable, and {b} ms of delay had mean QoE scores just under {a}, developers should aim to keep {X} below about {c} ms to ensure ...`
DI1+DI2 (atd-F 5): restated finding, then "This is because" and the mechanism; then threshold scoping and cost-benefit; then a practitioner caution and a future "sweet spot".
DI3 (peek-F 5): confirmation of an expectation, "Notably", a table-row reading, "However" for an inconsistency, a tipping point, then a design-artifact caveat.
Conjecture-and-check form (fps500-W 5, in 6 paragraphs): context restated with market numbers; combined findings with a hedged cause; the conjecture (`We conjecture that ...`); the test; reading of the two panels; extension to all levels; a leftover observation, hedged. Use only when a data check is cheap and the Analysis has no Behavior subsection.

### 10.4 Student and advisor differences

Advisor Discussion adjudicates between prior models, one paragraph per model (delay16, pd10), maps findings onto goals with "First, ... Second, ... Third, ..." (motion-J20, combined with the Conclusion), or compares with prior work in numbers (fv-CHI23, fv-MM24). It cites prior work. The student cites none (spikes-P, gfx-i3D).
Student wording avoids superlatives; verbs of evidence: "suggests", "indicates", "may" (module 06).

---

## 11. Limitations

### 11.1 Size and shape

- Student: present in 8 of 10 papers; 3 paragraphs [2-5], 281 words [206-336], 3.5 sentences per paragraph. Observed 2-6 paragraphs and 205-354 words in 7 of 7 student
  papers with the section (spikes-P 2 / 205; gfx-i3D 6 / 297; atd-F 5 / 354; fps500-J 3 / 229). Plan 3-5 paragraphs and 220-350 words.
- Its own numbered section, after Discussion and before Conclusion (spikes-P 6, peek-F 6, atd-F 6, fps500-J 6). "Limitation" in the singular
  appears as a heading in fps500-W; default plural. 4-page papers merge it with Discussion (atd-W).
- One limitation per paragraph (atd-F: five paragraphs, each with "One limitation", "Another limitation"). Advisor: lab-wide present in 23% of papers (4 paragraphs [2-7], 267
  words); advisor first-author papers often merge it as "Limitations and Future Work" (nav-CHI22 7 paragraphs, 521 words; twitch15, stream22) or have none.
- No citations (anatomy s6, spikes-P and gfx-i3D).

### 11.2 Move sequence

| label | move | what it does |
|---|---|---|
| LI1 | Design choice stated as a constraint | the control that the study imposed, as "Our study is designed to ..." |
| LI2 | Real-world contrast | what actual games or systems do instead, with 2-3 factors |
| LI3 | Consequence | "which may alter {effects} in our study" |
| LI4 | Generalization risk or remedy | where findings may not hold, or what a later study would fix |

Each paragraph runs LI1, LI2, LI3 (and LI4 in the closing sentence). The three deliberate choices that student papers turn into limitations:
fixed against fluctuating {factor}; core gameplay only, a single weapon or character; short exposure with a single self-report item (fps500-J, fps500-W,
peek-F, spikes-P, gfx-i3D). Additional ones: scenario or map constraint, platform constraints (peek-F), scale-up complexity of a technique (atd-F), the
population (atd-F), an intentional worst-case design reframed as a strength (atd-F).

### 11.3 Templates

LI1+LI2 (fps500-J P86): `Our study is designed to achieve {property} in order to {goal}. In practice, for many games and game systems, {reality} due to factors such as {f1}, {f2}, and {f3}, which may alter {effects} in our study.`
LI1+LI2 (fps500-J P87): `Our game was also deliberately focused on only {core} - {gloss}. However, most commercial {genre} games are more complex, .... Our study also only used {X}, while most {genre} games offer {Y} (e.g., ...), ....`
LI3 (fps500-J P88): `Our study relied upon users providing truthful responses to a {QoE} question after only {duration} of gameplay, .... That was deemed long enough in our pilot tests, but in actual games, users may ..., possibly adjusting the QoE scores up or down from those we record.`
LI4 (spikes-P P61): `We also used {limitation}, while {richer games} often have {features}. As a result, our findings may not apply to other {games} with {property}, like {g1}, {g2}, or {g3}.`
Scope plus baseline argument (spikes-P P60): `Our study focuses on {scope}, like {ex}. However, other {actions}, such as {a}, {b}, {c}, and {d}, among others, were not tested. ... While {caveat}, evaluating them provides baseline data for {target} with similar mechanics, like {example}.`
Opening labels for several limitations: "One limitation ...", "Another limitation ..." (atd-F).

Rule: every limitation names its direction of bias or its generalization risk. A limitation that does not say what could change is incomplete. Do not add limitations the study does not have; do not
add sample size or order-effect limitations unless the design has them (the corpus mentions neither in spikes-P; gfx-i3D has 6 paragraphs and a fuller set, inferred).


---

## 12. Conclusion

### 12.1 Size and shape

- Student: present in 10 of 10 papers; 5 paragraphs [2-6], 375 words [201-470], 3.2 sentences per paragraph. Observed 3-6 paragraphs and 296-417 words in 7 of 7
  full student papers (spikes-P 4 / 355, gfx-i3D 4 / 296, fps500-J 5 / 417, atd-F 5 / 319, peek-F 6 / 311). Plan 4-5 paragraphs and 300-380 words.
- Heading "Conclusion" (singular) in the student papers; "Conclusions" in advisor measurement papers (stream22, twitch15). Heading may be "Conclusion and Future Work"
  in a short paper (inferred).
- No citations, no new results, no figures. Numbers: the student's conclusion restates N, the design and the level range, and in fps500-J the findings with the
  thresholds; spikes-P gives no result numbers in the text. Advisor conclusions carry more numbers (nav-CHI22 "numbers-only findings paragraph ... ends on a number").
- The conclusion mirrors the introduction: the same context and gap, then what was done, then what was found (advisor: "Re-motivation mirroring the Intro", fv-CHI23,
  nav-CHI22). The advisor recipe asks for a brief reminder of domain and problem, then 2-4 paragraphs that conclude from the findings, with no superlatives and no
  unmeasurable claims (Part 3).
- Future work is the last paragraph of the Conclusion in 6 of 6 student papers that have no Future Work section and whose maps were read (fps500-W, fps500-J, spikes-P, gfx-i3D,
  peek-F, atd-F).

### 12.2 Move sequence (student)

| label | move | sentences | what it does |
|---|---|---|---|
| CO1 | Context restated | 2-4 | the intro's hook in new words, with concrete values; the gap in one clause |
| CO2 | Study recap | 2-4 | game, manipulation, N, rounds, level range, what was measured |
| CO3 | Findings | 3-5 | in the order of the Analysis, directional, with thresholds when the paper has them |
| CO4 | Comparison recap | 2 | journal extension only |
| CO5 | Implications | 1-2 | who can use the result (developers, players, researchers) |
| CO6 | Future work | 2-4 | two to four directions, each with a means or an example |

Order is fixed. CO5 is folded into CO3 in 3 of 5 maps. A conference paper has CO1, CO2, CO3 (with CO5 inside it), CO6 = four paragraphs.

### 12.3 Templates

CO1 (spikes-P P62): `{X} can occur in games due to various factors, such as {f1} or {f2}, affecting both {A} and {B}. This study investigates the impact of {X} on {DV1} and {DV2} during {tasks} in a {game type}. Using the open-source game {Game}, we designed and conducted a user study that isolates {tasks} from other gameplay elements.`
CO1 (fps500-J P89): `While {common rate} are common among {devices}, many gamers seek systems with higher {IV} - {a}, {b}, and even {c}. ... Higher {IV} provide {b1} and {b2}, but likely have diminishing returns as technologies push the limits of human perception and performance.`
CO2 (fps500-J P90, spikes-P P63): `This study explores the effects of {IV} on player {DV1}, {DV2}, and {DV3} using a bespoke {genre} game, {Name}, designed to provide consistent {IV} from a low of {a} to an ultra-high {b}. A total of {N} participants each played {n} one-minute rounds of {Name} across {k} different {levels}, with objective data collected on ... and subjective data gathered on ...`
CO3 (fps500-J P91): `Our study results show that increasing {IV} does help player performance up to a point - specifically, .... Player performance rises sharply from {a} f/s through {b} f/s, but sees little benefit for {IV} higher than {c} f/s, suggesting diminishing returns .... However, even without clear performance gains, {IV} above {b} f/s do seem to improve player experience, ....`
CO3+CO5 (spikes-P P64): `The results indicated a clear negative correlation between {IV} and QoE across all task types, with {consequence}. This impact on player performance was task-dependent. ... These results can inform {stakeholders} (e.g., {ex}) of performance targets: since {reason}, ...`
CO4 (fps500-J P92): `We also compared our results with prior work that studied ... Across overlapping {IV} ranges, our results confirm patterns demonstrated in previous works, particularly in the {a}-{b} f/s region where most prior data exists.`
CO6 (spikes-P P65, fps500-J P93): `Future work could focus on {direction 1} by {means}, such as {example}. Other future work could study {direction 2}, such as {genre}, where {reason}. Another approach is to {direction 3} by {means}, or to {direction 4}.`
`Future research could examine how {IV} affect other genres that rely on {property} - such as {g1}, {g2}, or {g3} games - to better understand impacts on ....`

### 12.4 Variants

- Multi-study (atd-F): problem restatement; proposal restatement with its potential; the studies restated with Ns and game names in parentheses; hedged findings and the algorithm
  ranking; a future-work triad.
- peek-F (six short paragraphs): broad context; gap restated with "Missing is ..."; the paper's object, with a presumption that was never confirmed; approach in present tense and the follow-on
  study; findings with N; future work pointing back to Section 6.
- fps500-W (3 paragraphs): premise restated and study summary with N, rounds and levels; results with stakeholder implications; future work with two items.
- Advisor: re-motivation mirroring the introduction plus three stakeholder benefits (fv-CHI23); findings in results order ending on an actionable threshold; a future-work ladder. csgo21 has two
  future-work paragraphs (one from own data and choices); cloud14 lists four items; twitch15 uses three sentences (longitudinal, deeper, other systems); nav-CHI22 has no future work and ends on a number.
  motion-J20 combines "6 Discussion and Conclusion" with findings mapped onto three goals as bullets.
- Journal extension: CO4 added (fps500-J), CO1 uses the concrete device rates.

---

## 13. Future work as a separate section

- Rare. A separate Future Work section appears in 1 of 10 student papers (0.10; 9 paragraphs, 554 words, the thesis, inferred) and 1 of 14 advisor papers (0.07; bbr18: "7 Future Work",
  one short paragraph per item, 6 paragraphs, 294 words). Lab: 8%. None of the 5 student conference papers read (spikes-P, gfx-i3D, fps500-J, timing-Q, peek-F) has one.
- Default: no section. Put future work in the last paragraph of the Conclusion (Section 12, CO6): 2-4 directions, 60-120 words. peek-F's roadmap places future work in the Limitations
  section but its text sits in the Conclusion; keep the roadmap and the text consistent.
- Combined heading "Limitations and Future Work" is the advisor's choice in measurement and long papers (nav-CHI22, twitch15, stream22), not the student's.
- When to write the section (thesis, system papers like bbr18, a journal extension with a research agenda): one short paragraph per item, 40-80 words each, each item opens with the direction
  and gives a means or a reason (`Future work could ... by ...`), 2.2 sentences per paragraph (advisor 2.2, student 3.6). Never a bullet list (inferred; no bundle paper uses one for future work).
- Wording: "could", "may", "possible"; no promise ("we will"); no unspecific "further research is needed" (module 10).


---

## 14. Heading and subsection naming patterns

### 14.1 Rules

- Title Case in ACM and IEEE student papers; top-level sections numbered 1, 2, ... (ACM) or Roman numerals (IEEE QoMEX: "II-A"); module 09 for case and numbering per venue.
- Top-level headings are one to three words, nouns only, never a sentence. Subsection headings are 1-5 words. Depth: two levels (3.1) in 9 of 10 student papers; a third level only as a run-in
  heading (atd-F "2.2.1 Time Warp", fps500-J "4.3.2 Accuracy.") or in a multi-study paper.
- Student papers have 10 numbered subsections as a median [0-16]; plan 8-14 for a full paper (Section 3.1 sequence gives 12-14 with the optional ones).
- Subsections are named for what the reader will find (a thing or a measure), not for an argument. Names reuse the paper's own constructs ("Player Experience", "Player Performance"), the
  same word the Analysis roadmap and the Abstract use.
- Run-in headings (bold or italic phrase ending in a period, followed by text on the same line) mark parallel items: related-work clusters in a short paper (fps500-W: "Frame Rate and Visual
  Quality", "Frame Time Variation & Adaptive Displays", "Impact of Frame Rate on FPS Games", then "Our current paper"), the sub-measures of a DV, the per-study results of a multi-study paper.
  Use run-in headings when a subsection would be 1-2 paragraphs.
- Sections that the reader looks up by name use the standard name, not a creative one: "Methodology" (not "Method"; 7 of 7 student maps read), "Analysis" or "Results", "Discussion", "Limitations", "Conclusion".

### 14.2 Attested names by section

| section | attested student names (alias) | attested advisor names |
|---|---|---|
| 1 | Introduction | Introduction |
| 2 | Related Work (spikes-P, fps500-J, peek-F, atd-F); Background (atd-W) | Related Work; Background |
| 2.x | "Impact of Frame Rate on Games", "Frame Rate and Visual Quality", "Frame Time Variation and Adaptive Displays", "Impact of Frame Rate on FPS Games", "Frametime Variation and Games", "Navigation-Based Game Tasks", "Latency and Games", "Latency Compensation", "Player Actions with Latency", "Latency and First-Person Shooter Games", "Latency Compensation to Improve Fairness" | model lineage in model papers: "Fitts' Law" ... "Fitts' Law with Transmission Delay" |
| 3 | Methodology | Methodology; "System and Game Selection" |
| 3.1 | "Game Description", "Game Overview", "Game Environment" (atd-W), "Study 1 - {Game}" (atd-F) | "{Game name}", "Game Selection", "System and Game Selection" (stream22) |
| 3.2 | "Modifications for Experiments", "Experimental Harness", "Experimental Design" (atd-W), "User Study" (peek-F) | "Testbed Setup", "Network Conditions" (stream22) |
| 3.2-3.3 | "Architecture and Latency", "Experimental Configuration", "User Study", "User study procedure", "Tournament" (peek-F) | "User Study Procedure", "Measurement Testbed", "Experiments" |
| 3.4-3.5 | "Hardware", "Demographics" (spikes-P, gfx-i3D), "Summary" (atd-F cross-study table) | |
| 4 | Analysis (fps500-W, fps500-J, spikes-P, atd-F); Results (atd-W) | Analysis; Results (nav-CHI22 splits "Results" and "Analysis") |
| 4.1 | "Demographics" | Demographics |
| 4.2-4.4 | "Player Experience", "Player Performance", "Player Behavior", "Performance", "Visual Smoothness/Quality of Experience" (spikes-P), "Quality of Experience" (atd-W), "Statistical Significance", "Responsiveness", "Fairness", "Adaptation Strategy", "Results" (peek-F 4.2), "Tournament and User Study Data Comparison" (peek-F 4.3) | |
| 4.5 | "Summary" | |
| 5 | Discussion; "Comparison with Other Work" (fps500-J) | Discussion; "Discussion and Conclusion" (motion-J20) |
| 6 | Limitations ("Limitation" in fps500-W) | "Limitations and Future Work" (nav-CHI22, twitch15, stream22) |
| 7 | Conclusion | Conclusion(s) |
| 7 | (separate) Future Work: thesis only | "Future Work" (bbr18) |

Sections fps500-J added in the journal version: "3.2 Architecture and Latency", "4.4 Statistical Significance", "4.5 Player Behavior", "5 Comparison with Other Work" (5.1 Methodologies, 5.2 Player Performance, 5.3 Player Experience, 5.4 Summary).

### 14.3 How to choose the names

1. Take the Section 3 sequence for the paper type and use its default heading.
2. Name the Related Work subsections with the shape "{IV or topic} and {Games | Genre}" or "Impact of {IV} on {Games | genre}"; the last one names the closest prior work's own topic.
3. In the Analysis, name each subsection after the measure ("Player Experience", "Player Performance") and keep the Methodology's measure names identical.
4. Never use a question, a verb phrase, or a claim as a heading. Never name a section "Findings", "Implications", "Design Guidelines", "Threats to Validity", "Contributions", "Research Questions" or
   "Hypotheses": none of these appears in any heading list in the bundle (inferred ban from absence).
5. Heading lost in extraction: do not invent a creative name; use the default and let module 09 adjust the style.
6. Run-in label form: `{Label}. {Sentence}` for 1-2 paragraph items; keep to 1-4 words.

---

## 15. What never appears, and what is rare

Counts are over the student papers whose anatomy was read for this module (fps500-J, spikes-P, gfx-i3D, timing-Q, peek-F: five; seven further student papers had their anatomy
omitted for size and are not counted). Where the advisor differs, it is marked.

### 15.1 Never (0 of 5 student papers read)

- Numbered research questions, hypotheses, or a bulleted contribution list in the Introduction (0 of 5). The contribution is one sentence (IN5). Stakeholder benefits are numbered inline
  as "1) ... 2) ..." in one sentence (fps500-J). atd-F has inline RQs (one paper of the 12; "aim, risk, inline RQs"), so a single paper has them. Do not write "RQ1:", "H1:", or "Our contributions are:".
  Advisor: delay16 gives a contribution summary, twitch15 gives a colon lead-in followed by numbered contributions, cloud14 has "two numbered contributions" in its Conclusion, motion-J20 a numbered
  need statement. Advisor-style lists are allowed only when the task says the advisor is the first author.
- Result numbers in the Introduction (0 of 5; Section 6.1).
- A separate Future Work section (0 of 5 conference papers; Section 13).
- First-person singular, rhetorical questions (one in fps500-J 5.4 only), "novel", "first", "to the best of our knowledge" (0 of 5; the advisor uses the last in fv-CHI23).
- Citations in Discussion, Limitations or Conclusion (spikes-P, gfx-i3D; fps500-J's Comparison section is the exception because it is a comparison).
- Display equations (0 of 5); the only formulas are inline ("score = hits x (hits / shots taken)").
- Participant quotes, open-ended feedback, multi-item questionnaires (0 of 5; one smoothness item, sometimes a Yes/No acceptability item).
- Subsections inside Discussion (timing-Q), a closing summary paragraph in Analysis (timing-Q), design-guideline lists (peek-F), a related-work comparison table (peek-F).
- Architecture diagrams or apparatus photographs in the body (timing-Q: only the game screenshot; spikes-P: no system-architecture diagram).

### 15.2 Rare (1-2 of 5, or 1-3 of 12)

- Inferential tests: ANOVA with F string (spikes-P only); Welch's t-test (fps500-J only); paired t-tests on extreme contrasts (gfx-i3D); none (timing-Q, peek-F). Pick one family per paper (module 03).
- Effect sizes: fps500-J (Cohen's d in a table), peek-F (an "Effect size" paragraph after the ANOVA); absent in spikes-P and gfx-i3D.
- Exclusions, outlier handling, power analysis: stated in 0 of 5; the student does not report them. If the study has exclusions, state them in the Methodology; do not leave a silent gap.
- Ethics, recruitment, pay: reported in fps500-J and peek-F; absent in spikes-P and timing-Q. A CHI PLAY paper must report them (reviewer expectation, inferred).
- Footnotes: tool URLs only (gfx-i3D: Navmesh, Slottr, Human Benchmark).
- A conjecture tested with new analysis inside the Discussion or Behavior subsection (fps500-W, fps500-J).
- A "Summary" subsection (atd-F, fps500-J 5.4).
- A figure in the Introduction (spikes-P, fps500-J, peek-F, atd-F; Section 6.1).
- Comparison with prior work in numbers (fps500-J Section 5 only; the advisor does it in fv-CHI23 and fv-MM24).
- Unexplained breaks in a trend are left unexplained (spikes-P Figure 5, "Large Gap rises at 75 ms before falling"); a reviewer will ask. Prefer one sentence naming a cause (hedged) over silence.

### 15.3 Errors not to copy

timing-Q has uncorrected slips ("the the others", "225 ms was and in-between"); do not imitate. Also not to copy: the unexplained rubric in spikes-P P5 (a "task difficulty rubric" is mentioned and never shown). If a paper cites a rubric, define it.


---

## 16. Outline template: CHI PLAY-length user-study paper (plan.yaml)

Use at the Frame stage (Section 1.1). Copy, delete the optional paragraphs (opt: true) that the study does not need, fill every {slot} with a study fact (module 01 supplies the facts, module 03 the tests, module 04
the figures), and keep budgets within 15% of the numbers below. Total as written: 4,740 words with the optional paragraphs, 4,460 without (target 4,500-6,000; raise the Methodology and Analysis budgets
for a larger study, never the Discussion). Paragraph budgets are derived from the section medians and the observed paragraphs in Sections 6 to 12 (inferred bands). `t:` names the template source
(Section 6.3, 7.3, 8.3-8.7, 9.4, 10.3, 11.3, 12.3). Bullet lists are counted as items, not paragraphs (Section 1.3).

```yaml
paper:
  type: full_user_study            # Section 3.1
  venue: CHI_PLAY                  # module 09 sets page limit, case, numbering
  first_author_voice: student      # default; advisor variants only if asked
  target_body_words: 4740
  figures: 12                      # student median 13 [3-23]
  tables: 4                        # student median 4 [1-6]
  title: "Impact of {IV} on {DV1} and {DV2} in {genre} Games"   # Section 4
abstract:                          # 1 paragraph, 150 words, 6 sentences, no cites, no numbers except N
  - {id: AB1, move: context,   words: 25, sent: 1, t: "5.3 AB1"}
  - {id: AB3, move: gap,       words: 25, sent: 1, t: "5.3 AB3"}
  - {id: AB4, move: aim,       words: 20, sent: 1, t: "5.3 AB4"}
  - {id: AB5, move: method,    words: 35, sent: 1, t: "5.3 AB5", note: "passive; N in digits"}
  - {id: AB6, move: finding_1, words: 25, sent: 1, t: "5.3 AB6", note: "directional only"}
  - {id: AB7, move: finding_2, words: 20, sent: 1, t: "5.3 AB7", opt: true}
introduction:                      # 1 heading, no subsections, 7 paragraphs, 605 words
  - {id: IN1, move: context_hook,        words: 90,  sent: 3, t: "6.3 IN1", cites: 2}
  - {id: IN2, move: mechanism_example,   words: 110, sent: 4, t: "6.3 IN2", figure: "fig1 (opt)"}
  - {id: IN3, move: second_context,      words: 70,  sent: 3, t: "6.3 IN3", opt: true}
  - {id: IN4, move: gap_stakeholders,    words: 90,  sent: 3, t: "6.3 IN4", note: "1) ... 2) ... inline"}
  - {id: IN5, move: this_paper,          words: 110, sent: 4, t: "6.3 IN5", note: "game name, rounds, logs"}
  - {id: IN6, move: design_preview,      words: 80,  sent: 3, t: "6.3 IN6", note: "levels in parentheses; no results"}
  - {id: IN8, move: roadmap,             words: 55,  sent: 1, t: "6.4", sections_named: [2,3,4,5,6,7]}
related_work:                      # 1 signpost + 3 subsections, 12 paragraphs, 790 words
  - {id: RW0, move: signpost,   words: 35, sent: 1, t: "7.3 RW0"}
  - subsection: "2.1 {Area 1: broadest}"           # 4 paragraphs, 255 words
    paras:
      - {id: RW1a, move: topic_two_studies, words: 90, sent: 4, t: "7.3 RW1"}
      - {id: RW2a, move: single_study,      words: 55, sent: 2, t: "7.3 RW2"}
      - {id: RW2b, move: single_study,      words: 50, sent: 2, t: "7.3 RW2"}
      - {id: RW5a, move: model_study,       words: 60, sent: 2, t: "7.3 RW5", note: "percent of variance"}
  - subsection: "2.2 {Area 2}"                     # 5 paragraphs, 320 words
    paras:
      - {id: RW1b, move: topic_two_studies, words: 90, sent: 4, t: "7.3 RW1"}
      - {id: RW2c, move: single_study,      words: 55, sent: 2, t: "7.3 RW2"}
      - {id: RW3,  move: own_prior_work,    words: 55, sent: 2, t: "7.4", note: "third person or passive"}
      - {id: RW4,  move: bridge_technology, words: 70, sent: 3, t: "7.3 RW4"}
      - {id: RW2d, move: single_study,      words: 50, sent: 2, t: "7.3 RW2"}
  - subsection: "2.3 {Area 3: closest prior work}"  # 2 paragraphs, 180 words
    paras:
      - {id: RW6,  move: closest_prior,     words: 90, sent: 3, t: "7.3 RW6"}
      - {id: RW7,  move: positioning,       words: 90, sent: 3, t: "7.3 RW7", note: "last paragraph of the section"}
methodology:                       # 19 prose paragraphs + 2 list items, 1,350 words
  - {id: ME0, move: opener, words: 45, sent: 2, t: "8.2", footnote: game_url}
  - subsection: "3.1 Game Description"              # 6 paragraphs, 385 words
    paras:
      - {id: ME1, move: identity_engine,   words: 70, sent: 2, t: "8.3 ME1", cites: 1}
      - {id: ME2, move: core_loop_rules,   words: 90, sent: 4, t: "8.3 ME2"}
      - {id: ME3, move: spatial_speed,     words: 80, sent: 3, t: "8.3 ME3", note: "every parameter a number with a unit"}
      - {id: ME4, move: cues_ui_audio,     words: 55, sent: 3, t: "8.3 ME4"}
      - {id: ME5, move: weapon,            words: 55, sent: 3, t: "8.3 ME5"}
      - {id: ME6, move: scoring,           words: 35, sent: 2, t: "8.3 ME6"}
  - subsection: "3.2 Modifications for Experiments"  # 3 paragraphs, 255 words (drop if the game is unmodified)
    paras:
      - {id: ME7,  move: injected_manipulation, words: 110, sent: 4, t: "8.4 ME7"}
      - {id: ME7b, move: level_choice,          words: 55,  sent: 3, t: "8.4 ME7b", note: "pilot justification"}
      - {id: ME8,  move: architecture_latency,  words: 90,  sent: 4, t: "8.4 ME8", opt: true}
  - subsection: "3.3 Experimental Configuration"     # 5 prose paragraphs + 2 list items, 290 words
    paras:
      - {id: ME9,  move: summary_design,    words: 80, sent: 3, t: "8.5 ME9"}
      - {id: ME9b, move: conditions_order,  words: 75, sent: 3, t: "8.5 ME9", note: "levels, repetitions, practice, Latin square"}
      - {id: ME10, move: counterbalancing,  words: 45, sent: 2, t: "8.5 ME10"}
      - {id: ME11, move: questionnaire,     words: 25, sent: 1, t: "8.5 ME11", items: 2, item_words: 40}
      - {id: ME12, move: logs,              words: 25, sent: 1, t: "8.5 ME12"}
  - subsection: "3.4 User Study Procedure"          # 1 paragraph, 200 words
    paras:
      - {id: ME13, move: procedure_chronological, words: 200, sent: 8, t: "8.6", note: "IRB, recruitment, consent, survey, reaction test, practice, rounds, duration, compensation"}
  - subsection: "3.5 Hardware"                      # 3 paragraphs, 175 words
    paras:
      - {id: ME14, move: spec_list,          words: 55, sent: 2, t: "8.7 ME14"}
      - {id: ME15, move: latency_measure,    words: 60, sent: 3, t: "8.7 ME15", note: "mean, range, SD"}
      - {id: ME16, move: adequacy_verdict,   words: 60, sent: 2, t: "8.7 ME16"}
analysis:                          # 1 roadmap + 3-4 subsections, 11-12 paragraphs, 810-910 words
  - {id: AN0, move: roadmap, words: 25, sent: 1, t: "9.2"}
  - subsection: "4.1 Demographics"                  # 1 paragraph, 120 words, table 1
    paras:
      - {id: AN1, move: demographics, words: 120, sent: 5, t: "9.3", table: tab1}
  - subsection: "4.2 Player Experience"             # 5 paragraphs, 380 words, 2 figures
    paras:
      - {id: AN2a, move: measure_definition, words: 70, sent: 3, t: "9.4 AN2"}
      - {id: AN3a, move: figure_decoding,    words: 70, sent: 3, t: "9.4 AN3", figure: [fig5, fig6]}
      - {id: AN4a, move: trend_and_test,     words: 90, sent: 3, t: "9.4 AN4"}
      - {id: AN5a, move: second_view,        words: 70, sent: 3, t: "9.4 AN5"}
      - {id: AN8,  move: threshold_limit,    words: 80, sent: 3, t: "9.4 AN8", note: "acceptability threshold, if collected"}
  - subsection: "4.3 Player Performance"            # 4 paragraphs, 285 words, 2 figures
    paras:
      - {id: AN2b, move: measure_definition, words: 70, sent: 3, t: "9.4 AN2"}
      - {id: AN6,  move: reuse_layout,       words: 55, sent: 3, t: "9.4 AN6", figure: [fig7, fig8]}
      - {id: AN4b, move: trend_and_test,     words: 90, sent: 3, t: "9.4 AN4"}
      - {id: AN5b, move: second_view,        words: 70, sent: 3, t: "9.4 AN5"}
  - subsection: "4.4 Player Behavior"               # 1 paragraph here, opt; 5-7 in the fps500-J pattern
    opt: true
    paras:
      - {id: AN9, move: behavior_account, words: 100, sent: 4, t: "9.6"}
discussion:                        # 3 paragraphs, 330 words, no subsections, no citations
  - {id: DI12, move: finding_and_mechanism,  words: 120, sent: 4, t: "10.3 DI1+DI2"}
  - {id: DI34, move: contrast_qualification, words: 110, sent: 4, t: "10.3 DI3"}
  - {id: DI5,  move: recommendation,         words: 100, sent: 3, t: "10.3 DI5"}
limitations:                       # 4 paragraphs, 280 words, no citations
  - {id: LI1, move: fixed_vs_real,       words: 70, sent: 3, t: "11.3 LI1"}
  - {id: LI2, move: core_gameplay_only,  words: 70, sent: 3, t: "11.3 LI1+LI2"}
  - {id: LI3, move: short_exposure,      words: 70, sent: 3, t: "11.3 LI3"}
  - {id: LI4, move: generalization,      words: 70, sent: 3, t: "11.3 LI4"}
conclusion:                        # 4 paragraphs, 325 words, last = future work
  - {id: CO1, move: context,      words: 70,  sent: 3, t: "12.3 CO1"}
  - {id: CO2, move: study_recap,  words: 75,  sent: 3, t: "12.3 CO2"}
  - {id: CO3, move: findings,     words: 100, sent: 4, t: "12.3 CO3", note: "CO5 implications inside"}
  - {id: CO6, move: future_work,  words: 80,  sent: 3, t: "12.3 CO6"}
```

### 16.1 Rules for filling the plan

1. Every paragraph id keeps its move label; module 11 checks that each section has its moves in order and each paragraph is within 15% of its budget.
2. A paragraph that cannot be filled with study facts is deleted, not padded. The budgets are maxima for moves the study supports (Section 15 names what not to invent).
3. Section totals to hold: Introduction 500-800; Related Work 700-1,100; Methodology 1,300-1,800; Analysis 600-1,000; Discussion 250-450; Limitations 220-350; Conclusion 300-380 (Section 3.1).
4. Sentences per paragraph 2-5 (median 3.0-3.5); the procedure paragraph (ME13), the abstract and a numbered procedure are the only exceptions.
5. Figure and table budget: up to 12 and 4 for a full student paper (the corpus median is 13 and 4); for the concise CHI PLAY default, plan about 7-10 figures and 3-4 tables, with several DVs as panels of one figure. Placed: game screenshot and level figure in 3.1 (1-2), results figures in 4.2-4.3 (4-6), behavior figure (1-2, opt), introduction figure (0-1). Tables: demographics, conditions or
   thresholds, hardware latency, statistical tests. Module 04.
6. Wrapping the outline for a different type: copy the Section 3 sequence for that type, rebuild the paragraph list from the same templates, and adjust only the counts (short paper: halve Related Work, drop
   ME8, merge AN4-AN5 per DV).
7. Write order (advisor recipe, Part 3): Methodology and Related Work first; Analysis next; then Discussion, Limitations, Conclusion; Introduction and Abstract last.
8. Journal extension: add the sections of Section 3.7 and set the added paragraphs' ids with a J prefix (JIN6 for the additions paragraph, JCMP1-JCMP5 for a comparison section) so module 11 can diff against the
   conference version.


---

## 17. Checklist

Run section by section at the Check stage, then once over the whole paper. Each item is pass or fail; a fail names the section and the move. Bands are the corpus medians and 10th-90th percentiles of Section 2.1
unless stated.

### 17.1 Whole paper

- [ ] Section order is the Section 3 sequence for the paper type; the Introduction roadmap names every numbered section, in order.
- [ ] Body words: 4,500-6,000 for a full CHI PLAY paper (student median 4,459 [2,194-6,795]); Methodology is the longest section (24-40% of the body).
- [ ] Each section has its moves in order (IN1 to IN8; RW0 to RW7; ME0 to ME16; AN0 to AN8; DI1 to DI5; LI1 to LI4; CO1 to CO6) with the optional ones either present or noted as skipped in plan.yaml.
- [ ] Sentences per paragraph: median 3.0-3.5; no body paragraph over 7 sentences (exceptions: abstract, ME13 procedure); no one-sentence paragraph except the roadmap (IN8, AN0, RW0, ME0 may be 1-2 sentences).
- [ ] Figures about 13 [3-23] and tables about 4 [1-6]; every figure and table is cited in the text before it is read (module 04).
- [ ] Numbered subsections about 10 [0-16]; at most two numbering levels plus run-in headings.
- [ ] The same names for the measures in the Abstract, Methodology, Analysis, Discussion and Conclusion ("Player Experience", "Player Performance", the same QoE phrase).

### 17.2 Title and Abstract

- [ ] Title 10-14 words; names the IV, a DV and the genre; Title Case; no question; QoE spelled out (Section 4).
- [ ] Abstract: one paragraph, 140-160 words (band 112-169), 5-7 sentences, moves AB1, AB3, AB4, AB5, AB6 present in this order.
- [ ] Abstract has no citation, no figure reference, no first-person singular, no "novel"; result numbers absent except N (Section 5.1).

### 17.3 Introduction

- [ ] 6-9 paragraphs, 500-800 words (4-6 paragraphs when the IV is familiar and a short paper); IN1 to IN5 present in order; IN8 last.
- [ ] No numbered RQs, hypotheses, "Our contributions are" list, or result numbers (Sections 6.1, 15.1).
- [ ] Stakeholder benefits, if listed, inline "1) ... 2) ..." in a single sentence (IN4).
- [ ] Roadmap: one sentence, opener "The rest of this paper is organized as follows:", semicolons, "and" before the last clause, one clause per section, 45-70 words (Section 6.4).
- [ ] At most 1 figure in the introduction unless a networked mechanism needs 3-4 (Section 6.6).
- [ ] The citations are in the first two paragraphs (IN1, IN2); IN4 cites the studies the gap rests on.

### 17.4 Related Work

- [ ] RW0 signpost sentence names the areas (and subsections, if numbered); 2 to 3 subsections ordered broad to closest.
- [ ] 10-14 paragraphs, 700-1,100 words; a single-study paragraph is 25-60 words and 1-3 sentences; every study sentence leads with author names and ends with a finding.
- [ ] The last paragraph is positioning (RW7) with "Unlike ..." or "extends ... by focusing on ..."; the section ends there (peek-F is the one exception in the maps).
- [ ] Own prior work in third person or passive (default); "We [N]" only if one source paper shows it (spikes-P) and then at most twice.
- [ ] A technique that is not studied but reviewed has a one-sentence relevance disclaimer (RW9).

### 17.5 Methodology

- [ ] ME0 opener (1-3 sentences) names the game, the manipulation and the DVs; 20-26 paragraphs, 1,300-1,800 words.
- [ ] Subsection order: Game Description, Modifications or Architecture (if any), Experimental Configuration or Harness, User Study Procedure, Hardware; Demographics at 4.1 by default.
- [ ] Every game parameter carries a number and a unit; every non-obvious choice has a rationale clause; every IV level is listed, with the unit and the count word ("four levels").
- [ ] The conditions paragraph gives levels, repetitions, practice rounds, the counterbalancing method and the total number of main rounds (ME9, ME10).
- [ ] Questionnaire items given verbatim as bullets (ME11) with scale anchors; logs named (ME12).
- [ ] Procedure (ME13) in chronological order: IRB, recruitment, scheduling, consent, survey, reaction test, practice, rounds, duration, compensation; numbered form only for 3+ studies or 7+ steps.
- [ ] Hardware (ME14-ME16): exact component list, measured local latency with mean, range and SD, a verdict that the rig is adequate.
- [ ] Footnotes only for tool and game URLs; lists introduced by one colon lead-in each.

### 17.6 Analysis

- [ ] AN0 roadmap sentence names the order of the DVs; 9-15 paragraphs, 600-1,000 words.
- [ ] Demographics: N in the first sentence, a table pointer, M with SD in parentheses, one interpretive clause; no covariate or subgroup use.
- [ ] Each DV block: definition (AN2), figure decoding with axes and "95% confidence interval" (AN3), trend and test (AN4), second view (AN5); the second DV block reuses the layout in one sentence (AN6).
- [ ] The test named is the one module 03 chose; an inline test string appears only if the paper reports tests; no verbal effect-size labels beyond what the tests support.
- [ ] Trends that break are explained in one hedged sentence; no result is stated without a figure or a table to support it.
- [ ] No closing summary paragraph for one study; a Summary subsection only for multi-study papers.

### 17.7 Discussion, Limitations, Conclusion

- [ ] Discussion: 3-4 paragraphs, 250-450 words, no subsections, no citations; moves DI1, DI2, DI3, DI5 in order; the recommendation uses a number from the Analysis; no new statistics.
- [ ] Limitations: own section, 3-5 paragraphs, 220-350 words, one limitation per paragraph; each says what the design chose, what real systems do, and what could change; no citations.
- [ ] Conclusion: 4-5 paragraphs, 300-380 words; CO1 mirrors the Introduction's context; CO2 restates N, rounds and level range; CO3 follows the Analysis order; no new results; no citations.
- [ ] Future work is the final paragraph of the Conclusion (CO6), 2-4 directions each with a means or an example, hedged with "could" or "may"; a Future Work section only for a thesis or system paper (Section 13).
- [ ] Hedge and evidence verbs ("suggests", "indicates", "may") in Discussion and Limitations; no superlatives or unmeasurable claims in the Conclusion.

### 17.8 Handoff

- [ ] plan.yaml exists with every paragraph id, move, budget and template source; the draft's paragraph count per section is inside the Section 3.1 band.
- [ ] Section lengths are recorded for module 11, with the observed words per section (module 11 compares them to the Section 2.1 bands and flags any section outside the 10th-90th band).
- [ ] Hand sentence-level work to module 06 and 07, banned words to module 10, reference format to module 08 and venue format to module 09.

