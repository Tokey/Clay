# Module 06: Voice

Purpose: give an agent the sentence-level style of the student (default) and the advisor, as measured targets, openers, connectives,
punctuation, number formats, lexicon and result phrasing, so that a draft reads like their papers and passes ClayValuator's voice rules.
Scope: sentences, words, punctuation and numbers. Section order and budgets are in 05, statistics in 03, figures and captions in 04,
verbatim phrases in 07, banned AI-sounding words in 10, the scoring loop in 11. This module does not repeat them.
Basis: 15 student documents, 99 advisor and lab documents (2012 on), 285 other-researcher documents, plus imitator rules and phrasing from 6 student papers and 2 advisor papers.

## Contents

1. How to read the numbers, and the source key
2. The measured profile (targets and bands; 2.7 register by section)
3. How sentences open
4. Transitions and connectives
5. Punctuation
6. Numbers and units
7. Lexicon: preferred words and plain replacements
8. Phrasing results, comparisons and hedged claims
9. Student versus advisor differences (one table)
10. Constructed before/after pairs (3 paragraph types)
11. Checklist with numeric targets

## 1. How to read the numbers, and the source key

Rules for using the profile:
- Student means the 15 student documents; Advisor means the 99 advisor and lab documents from 2012 on; Other means 285 papers by other researchers. Other is a contrast group only: do not copy its values. Where Student and Advisor differ, use the Student column.
- Every value is a median over documents. The bracket is the 10th to 90th percentile across documents. The band to stay in is the bracket. A draft inside the bracket is typical; a draft outside it is unusual for these authors.
- Rates marked "per 1k" are per 1,000 words. Convert to a draft with: expected count = rate x (words / 1000). A 6,000-word paper at we_rate 2.8 holds about 17 occurrences of "we" (computed from the table).
- Shares are fractions of sentences or documents. Doc share means the fraction of documents where a ClayValuator rule fires.
- Small samples: the student group is 15 documents. Where this module generalizes from a few papers it says `in 3 of 6 papers` or similar. Marks `(inferred)` are guesses, not measurements.

Source key. Examples below cite these ids, with the bundle's paragraph tags where known:

| Short id | Paper id | Author group |
|---|---|---|
| fps500 | C-Jour-2026_fps-500-tomm-26 | student first author |
| spikes26 | T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual | student first author |
| i3d26 | T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte | student first author |
| qomex25 | T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet | student first author |
| chi23 | C-Conf-2023_frame-variation-chi-23 | advisor lab paper |
| ism16 | C-Conf-2016_delay-action-ism | advisor first author |

Quotes in this module are the papers' own words. Text without quote marks is paraphrase of the analysis, or constructed by this module.

## 2. The measured profile (targets and bands)

### 2.1 Sentence length and shape

| Feature | Student | Advisor | Other | Band to stay in (Student) |
|---|---|---|---|---|
| Mean sentence length (words) | 21.3 [17.7-24.6] | 22.8 [19.5-25] | 20.7 [18-24.9] | 18-25 |
| Median sentence length | 21 [16.8-23] | 21.5 [18-24] | 20 [17-24] | 17-23 |
| 10th percentile length | 9 [3.4-11] | 11 [7.8-12] | 9 [6-12] | shortest tenth at 9 words or fewer |
| 90th percentile length | 33 [28.8-41] | 35 [31-40] | 33 [29-40] | longest tenth at 29-41 words |
| Share of long sentences | 0.078 [0.039-0.16] | 0.10 [0.057-0.168] | 0.077 | 4-16% |
| Share of short sentences | 0.136 [0.074-0.213] | 0.084 [0.043-0.162] | 0.101 | 7-21% |
| Mean word length (characters) | 5.15 [4.98-5.26] | 5.06 [4.91-5.3] | 5.16 | 5.0-5.3 |
| Long-word share | 0.278 [0.266-0.324] | 0.28 [0.251-0.321] | 0.307 | 0.27-0.32 |
| MATTR (lexical variety) | 0.693 [0.658-0.701] | 0.668 [0.641-0.699] | 0.684 | 0.66-0.70 |
| Subordinate clauses per sentence | 1.26 [1.01-1.4] | 1.28 [0.95-1.57] | 1.21 | 1.0-1.4 |
| Relative clauses per sentence | 0.163 [0.103-0.248] | 0.194 [0.107-0.27] | 0.198 | 0.10-0.25 |
| Noun phrase length (words) | 2.29 [2.17-2.32] | 2.27 [2.12-2.44] | 2.27 | 2.2-2.35 |
| Flesch reading ease | 38.9 [37.5-43.9] | 40.4 [33.6-45.4] | 36.2 | 37-44 |
| Flesch-Kincaid grade | 13.3 [11.3-13.8] | 13.4 [12-14.5] | 13.6 | 11-14 |

How to use it:
- Aim for a mean near 21 words. About 47 sentences per 1,000 words (1000 / 21.3, computed).
- Write a short sentence on purpose. The student has a short-sentence share of 13.6% against 8.4% for the advisor, so one sentence in seven should be 8 words or fewer. Examples of short sentences: "Scores can drop below zero." (fps500, spikes26, i3d26); "Other studies focused on user experience." (i3d26 P13); "Figure 6 reinforces this observation." (i3d26).
- Cap the longest tenth at about 33 words. A sentence over 41 words is outside the student's 90th percentile: split it.
- Do not chase variety by inflating vocabulary. MATTR of 0.69 is a plain, repetitive register: the same noun (players, frame rate, spike) is repeated instead of replaced by a synonym. See 7.4.
- Flesch about 39 and grade about 13 mean long Latinate nouns (frame rate, acceptability, degradation) inside short clauses. Do not simplify to a general-audience register.

### 2.2 Paragraph shape

| Feature | Student | Advisor | Other | Band (Student) |
|---|---|---|---|---|
| Paragraph length (words) | 70.1 [60.1-74.2] | 71.3 [53.1-85.2] | 85.5 [58.3-117] | 60-75 |
| Sentences per paragraph | 3.11 [2.93-3.61] | 3.09 [2.55-3.69] | 3.98 [2.98-5.35] | 3-3.6 |
| One-sentence paragraphs | 0.20 [0.103-0.298] | 0.241 [0.147-0.344] | 0.158 | 10-30% of paragraphs |
| First-sentence length (words) | 20.9 [16.9-26] | 22.9 [19.1-25.8] | 19.7 | 17-26 |

Rules:
1. A body paragraph is 3 sentences, 60-75 words. Related work paragraphs run 1-3 sentences (fps500) or 1-4 (spikes26). Limitations and Conclusion paragraphs run 3-4 sentences.
2. One paragraph in five is a single sentence. Use single-sentence paragraphs for: the roadmap ("The rest of this paper is organized as follows: ..."), a section opener, a figure-reading sentence that stands alone, and a one-line positioning statement.
3. Never write a paragraph over 117 words (Other's 90th percentile, and well above the student's 74-word 90th). If a draft paragraph has more than 5 sentences, split it at the claim boundary.
4. The first sentence of a paragraph carries the topic and is about as long as the average sentence (21 words), not a short label.

### 2.3 Person, voice and pronouns

| Feature (per 1k) | Student | Advisor | Other | Band (Student) |
|---|---|---|---|---|
| we | 2.8 [1.21-3.54] | 3.26 [0.92-5.96] | 10.1 [2.25-17.5] | 1.2-3.5 |
| our | 5.07 [1.48-6.7] | 3.98 [1.2-6.89] | 2.91 | 1.5-6.7 |
| I | 0 [0-0.245] | 0 [0-0.807] | 0.32 | 0 |
| you | 0 [0-0.456] | 0 [0-0.307] | 0 | 0 |
| it | 1.82 [0.84-3.13] | 2.23 [0.82-4.22] | 4.61 | 0.8-3.1 |
| this | 6.03 [4.77-7.17] | 5.19 [3.59-8.43] | 8.47 | 4.8-7.2 |
| Passive share of clauses | 0.24 [0.191-0.28] | 0.22 [0.146-0.321] | 0.262 | 0.19-0.28 |
| Nominalization rate | 48.9 [44.9-54] | 42.5 [30.5-59.6] | 55.3 | 45-54 |
| Negation | 5.01 [2.84-6.71] | 4.13 [2.76-6.9] | 3.51 | 2.8-6.7 |

Rules:
1. Never write "I" or "you". ClayValuator rule VOICE-PERS-001 flags second person; it fires in 46.2% of student documents and 42.9% of LLM drafts, so it is a common slip (the bundle's doc shares are 0.462 student, 0.238 advisor, 0.429 LLM drafts). Write about players or participants.
2. "We" plus "our" together total about 7.9 per 1k for the student (2.8 + 5.07) and 7.2 for the advisor. That is about 47 uses in a 6,000-word paper. The student leans on "our" (our study, our game, our users) more than on "we". Other researchers use "we" at 10.1 per 1k, three to four times the student: an LLM default of we propose, we find, we show overshoots the band. Check VOICE-PERS-002: it fires in 61.5% of student and 71.4% of LLM-draft documents.
3. Use "we" for decisions and actions of the authors (we designed, we chose, we conducted, we conjecture, we developed). Use the study, the game or the participants as subject for everything else: "Our study aims to bridge this gap" (spikes26 P5), "Participants played two practice rounds" (spikes26 P6).
4. Prefer "our" plus a noun as subject: our study, our game, our users, our results, our findings. Open-sentence share of "Our": student 2.4% of sentences.
5. Passive is about one clause in four (0.24). Use passive for apparatus and procedure: "An open-source platformer game, SuperTux Classic, was modified to ..." (spikes26 P1); "The order of rounds was balanced among participants using a Latin square." (spikes26 P30); "The user study procedure was approved by the university's institutional review board." (fps500 P43). Use active for results: "Figure 6 shows ...", "Players earn 10 points per hit".
6. Cite the authors' own earlier work in the passive or third person in fps500 (own prior work is cited in the passive, with the bracket at the end of the sentence); in spikes26 the same lab appears as "We [16] evaluated ..." (P10) and "We [18] further showed ..." (P10). Student default: third person or passive; "We [N]" is allowed, in 1 of 4 student papers examined here.
7. Keep "it" low (1.8 per 1k) and avoid expletive openers. Openers "It is ..." or "There is ..." are rare: open_expletive 0.6% of student sentences. Phrases of the form it is {adjective} to (raw_it_is_adj) are 0 at the median for both authors, against 0.41 for Other.
8. "This" at 6 per 1k is a determiner: "This suggests", "This indicates", "This section". Do not use bare "This" as a subject without a verb that names the claim.
9. Nominalizations (-tion, -ment, -ness, -ity) at 45-54 per 1k: keep terms such as "acceptability", "perceived smoothness", "quality of experience". Do not push beyond 54; above 59.6 is the advisor's upper tail and above 78.7 is typical of other writers only.

### 2.4 Tense by section

Measured signal: past-tense verb share (tag_vbd_share) is 0.174 [0.095-0.223] for the student and 0.0785 for the advisor; present-tense share (vbz/vbp) is 0.306 for the student and 0.364 for the advisor. The student writes more in the past tense. The section map below combines this with the imitator rules and the signature phrasing:

| Section | Tense | Examples |
|---|---|---|
| Abstract | present for problem and findings; past or present for method | "This work investigates how frametime spikes impact players" (spikes26 P1); "Thirty-one participants completed eight distinct navigation-based tasks" (spikes26 P1); "Results show that ..." |
| Introduction | present for context and aims; present perfect for prior work | "Our study aims to bridge this gap" (spikes26 P5); studies "have been studied extensively" |
| Related work | Student: past ("found", "showed", "studied", "examined"); Advisor: present ("investigate ... and find that") | "Klein et al. [Klein et al. 2023] studied variable frame timing" (i3d26 P7); "Ou et al. [17] investigate frame rate variation on perceptual experience and find that" (chi23 P10) |
| Methodology: system | present for what the game is and does | "Players earn 10 points per hit and 100 points per kill but lose 100 points per death." (fps500 P32) |
| Methodology: procedure | past, usually passive | "The user study procedure was approved by the university's institutional review board." (fps500 P43) |
| Analysis | present for what the results show, with or without a figure ("QoE drops from 4.4 at 0 ms to 2.5 at 200 ms"); past only for what participants did and for the procedure | "Figure 6 shows the scores for all users averaged across all rounds with 95% confidence intervals." (fps500 P50) |
| Discussion | present: "This suggests", "In other words," | "These findings suggest that" |
| Limitations | present with modals | "A limitation of our study is that there are additional elements that could be varied." (i3d26 P60) |
| Conclusion | present for results ("The results show"); past for the numeric recap ("A total of 31 participants played 32 rounds ...") | spikes26 P63 |
| Future work | modal: "could", "may" | "Future research could examine how ultra-high frame rates affect other genres" (fps500 P93) |

Rules:
1. Never write `we will`, and avoid "will" at all: "will" is on both authors' anti lists. Use "could" for future work.
2. Do not switch tense inside a paragraph unless the clause type changes (what was done versus what the figure shows). In a Results paragraph the sentences about the data are present ("Selection time rises with delay") and the sentences about what participants did are past ("Participants aimed less often"); that is a change of clause type, not a switch. A Results passage with no figure keeps the same tenses and opens each paragraph with the measure as subject.
3. Student's recap of the study in the Conclusion is past tense; the claim sentence after it is present.

### 2.5 Modals, hedges, boosters, negation

| Feature (per 1k) | Student | Advisor | Other | Band (Student) |
|---|---|---|---|---|
| Modals (tag_md and modal_rate) | 6.51 [4.82-9.55] | 6.32-6.43 [3.64-10.7] | 8.47 | 4.8-9.6 |
| Hedges | 9.64 [7.22-13.4] | 12 [7.58-16.2] | 7.36 | 7-13.5 |
| Boosters | 1.37 [0.589-2.47] | 1.15 [0.347-2.67] | 1.98 | 0.6-2.5 |
| Attitude markers | 0.897 [0.403-2.12] | 1.13 [0.443-2.22] | 1.17 | 0.4-2.1 |
| Reporting verbs | 23.3 [21-30.9] | 20.3 [14.7-32.3] | 19.3 | 21-31 |
| Negation | 5.01 [2.84-6.71] | 4.13 | 3.51 | 2.8-6.7 |

Rules:
1. Hedges outnumber boosters about 7 to 1 (9.64 versus 1.37). In a 6,000-word paper that is about 58 hedges and 8 boosters (computed). Hedge with: suggests, may, likely, possibly, about, roughly, somewhat, nearly, almost, "it is possible that", "one possible explanation".
2. Boosters are plain and few: clearly, strongly, "extremely good control" (i3d26 P41). The students' own "very" rate is 0.41 per 1k; the advisor's is 0. Use "very" at most 2 times per paper (inferred from the rate).
3. Modals: can, may, could, might. About 6.5 per 1k, so about 39 modals in 6,000 words. Use "can" for capability (frametime spikes can disrupt gameplay), "may" and "could" for limitations and future work, "should" only for developer advice ("developers should aim to keep frametime spikes below about 50 ms", spikes26 P59).
4. Reporting verbs (found, showed, studied, observed, examined, reported) at 23 per 1k: related work is built from them. See 8.1.
5. Attitude markers stay under 2.2 per 1k. The students' evaluative words are mild: "unfortunate" (advisor, chi23 P48), "Unfortunately," (advisor), "helpful", "extremely good control".
6. `Not only ... but also` is 0 at the median (raw_not_only): do not use it.

### 2.6 Citation density

| Feature | Student | Advisor | Other |
|---|---|---|---|
| cite_rate per 1k | 4.68 [3.65-5.82] | 6.17 [1.97-10.7] | 6.98 [0.33-13.2] |
| "et al." per 1k | 2.23 [0.886-2.94] | 1.04 [0-2.63] | 0.296 |

Rules:
1. About 4.7 citations per 1,000 words, so about 28 citation brackets in 6,000 words, concentrated in the Introduction (the first two paragraphs) and Related Work (computed from the rate).
2. Discussion carries no citations (spikes26: two paragraphs with no citations; i3d26: four paragraphs with zero citations). The abstract carries none. Method paragraphs cite only the game, tools and a prior-use sentence ("SuperTux has also been used in other academic studies [1, 2, 6].", spikes26 P22).
3. Numeric brackets are sorted and comma-joined: "[3, 4, 8, 14, 16]" (spikes26). The ACM-style author-year bracket repeats the name: "Klein et al. [Klein et al. 2023]" (i3d26). Use the style of the target venue (module 09).
4. "et al." appears 2.2 times per 1k in the student's text because each prior study opens with an author name. Open with the surname: see 3.3.
5. Give each claim one citation: i3d26 uses one author-year citation per claim in its context paragraph.

### 2.7 Register by section

Median and 5th-95th percentile of each author's own papers, per section (the bands ClayValuator's advice uses;
`evaluator/models/advice_calib.json`). S = student, A = advisor and lab. "n/a": too few sections of that type to give a band.
A value outside BOTH bands is a register error, whatever the score says.

**Word length**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 5.15 [4.88-5.34] | 5.08 [4.83-5.50] |
| Abstract | n/a | 5.06 [4.93-5.48] |
| Introduction | 5.40 [4.95-5.71] | 5.27 [4.98-5.76] |
| Related work | 5.30 [5.04-5.53] | 5.13 [4.84-5.56] |
| Methodology | 4.94 [4.68-5.19] | 4.92 [4.68-5.35] |
| Results | 5.00 [4.82-5.19] | 4.89 [4.69-5.33] |
| Discussion | 4.99 [4.66-5.60] | 5.10 [4.76-5.47] |
| Limitations | n/a | 5.23 [4.91-5.34] |
| Conclusion | 5.39 [5.07-5.71] | 5.25 [4.94-5.75] |

**Flesch**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 41 [37-53] | 39 [28-48] |
| Abstract | n/a | 39 [27-44] |
| Introduction | 28 [19-37] | 29 [15-42] |
| Related work | 32 [29-40] | 36 [23-47] |
| Methodology | 48 [42-60] | 44 [32-55] |
| Results | 45 [41-48] | 44 [33-54] |
| Discussion | 39 [27-50] | 34 [26-44] |
| Limitations | n/a | 35 [32-43] |
| Conclusion | 30 [25-45] | 31 [18-43] |

**Nominalizations per 1k**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 47 [40-57] | 49 [28-80] |
| Abstract | n/a | 43 [32-69] |
| Introduction | 50 [24-80] | 56 [29-94] |
| Related work | 66 [54-82] | 48 [25-83] |
| Methodology | 39 [30-52] | 39 [23-79] |
| Results | 46 [28-60] | 44 [25-66] |
| Discussion | 47 [41-70] | 47 [16-69] |
| Limitations | n/a | 53 [36-66] |
| Conclusion | 55 [37-76] | 53 [30-98] |

**Numbers per 100 words**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 3.9 [2.7-4.6] | 3.1 [1.3-4.4] |
| Abstract | n/a | 2.5 [0.8-5.1] |
| Introduction | 2.3 [0.3-4.6] | 1.8 [0.5-4.0] |
| Related work | 2.5 [1.5-3.1] | 1.9 [0.4-4.5] |
| Methodology | 5.3 [2.0-7.0] | 3.9 [0.9-6.1] |
| Results | 6.3 [4.1-8.6] | 4.3 [2.3-7.8] |
| Discussion | 3.4 [1.0-6.4] | 1.2 [0.2-4.5] |
| Limitations | n/a | 1.1 [0.1-2.3] |
| Conclusion | 2.6 [0.8-5.6] | 1.5 [0.2-4.4] |

**Past-tense share**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 0.17 [0.06-0.23] | 0.07 [0.02-0.20] |
| Abstract | n/a | 0.03 [0.00-0.24] |
| Introduction | 0.09 [0.03-0.27] | 0.03 [0.00-0.12] |
| Related work | 0.33 [0.02-0.45] | 0.04 [0.00-0.30] |
| Methodology | 0.21 [0.02-0.29] | 0.11 [0.01-0.33] |
| Results | 0.20 [0.07-0.26] | 0.07 [0.01-0.25] |
| Discussion | 0.06 [0.00-0.36] | 0.03 [0.00-0.20] |
| Limitations | n/a | 0.08 [0.04-0.14] |
| Conclusion | 0.07 [0.00-0.18] | 0.04 [0.00-0.14] |

**Passive share**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 0.23 [0.17-0.35] | 0.25 [0.14-0.39] |
| Abstract | n/a | 0.26 [0.11-0.37] |
| Introduction | 0.20 [0.13-0.36] | 0.24 [0.12-0.38] |
| Related work | 0.13 [0.06-0.23] | 0.18 [0.05-0.43] |
| Methodology | 0.37 [0.23-0.50] | 0.30 [0.12-0.52] |
| Results | 0.11 [0.05-0.19] | 0.18 [0.08-0.37] |
| Discussion | 0.17 [0.14-0.20] | 0.26 [0.16-0.55] |
| Limitations | n/a | 0.18 [0.07-0.29] |
| Conclusion | 0.24 [0.03-0.31] | 0.17 [0.00-0.43] |

**Sentence length**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 19 [16-24] | 22 [17-26] |
| Abstract | n/a | 24 [20-35] |
| Introduction | 26 [23-34] | 26 [20-33] |
| Related work | 24 [20-26] | 23 [19-28] |
| Methodology | 18 [15-22] | 22 [17-27] |
| Results | 21 [16-27] | 22 [18-27] |
| Discussion | 28 [20-37] | 27 [22-31] |
| Limitations | n/a | 23 [23-26] |
| Conclusion | 26 [15-34] | 25 [20-32] |

**we per 1k**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 3.3 [1.3-4.0] | 2.8 [0.0-13.8] |
| Abstract | n/a | 0.5 [0.0-4.1] |
| Introduction | 3.0 [0.0-6.7] | 1.7 [0.0-9.4] |
| Related work | 0.0 [0.0-4.7] | 0.0 [0.0-8.2] |
| Methodology | 1.6 [0.0-3.0] | 3.4 [0.0-20.9] |
| Results | 2.6 [0.0-7.0] | 3.3 [0.0-12.5] |
| Discussion | 1.8 [0.0-5.3] | 0.0 [0.0-7.6] |
| Limitations | n/a | 0.0 [0.0-8.3] |
| Conclusion | 2.7 [0.0-5.9] | 1.6 [0.0-15.0] |

**Citations per 1k**

| Section | Student | Advisor |
|---|---|---|
| Whole paper | 4.7 [1.4-8.0] | 4.4 [0.0-11.0] |
| Abstract | n/a | 0.5 [0.0-9.2] |
| Introduction | 5.9 [3.6-17.6] | 8.4 [0.0-25.6] |
| Related work | 19.1 [13.5-26.5] | 13.9 [0.0-32.9] |
| Methodology | 0.0 [0.0-1.7] | 1.7 [0.0-7.5] |
| Results | 0.0 [0.0-2.6] | 1.4 [0.0-8.2] |
| Discussion | 0.0 [0.0-3.3] | 2.9 [0.0-12.3] |
| Limitations | n/a | 6.5 [0.6-12.9] |
| Conclusion | 0.0 [0.0-14.4] | 0.0 [0.0-7.0] |

How to read it:

1. The register is academic and steady across the paper. Introductions and conclusions are the densest (Flesch about 28-31, sentences of about 26 words); methodology and results are the easiest (Flesch about 44-48). No section of either author has a median Flesch above 48.
2. A draft written to "plain words" advice overshoots. One draft written with this skill measured 4.50 letters per word, Flesch 61, 19 nominalizations per 1k words and 7.9 numbers per 100 words: outside every paper of both authors, and beyond the LLM imitation drafts (4.9 letters, Flesch 52-53, 33-37 nominalizations, 5.1-5.2 numbers). The stricter evaluator model penalized it; the advice said nothing, because it had no message for prose that is too simple.
3. Numbers: about 4-6 per 100 words in Results, 4-5 in Methodology, and 1-3 everywhere else (the student's discussions run a little higher). A results paragraph states the trend in words with the x-axis breakpoints, one anchoring value only for a threshold or a ratio, and the test for the headline result; the full set of means, intervals and tests belongs in a table.
4. Tense is where the two authors differ most. The advisor's sections are almost all present tense (past-tense share 0.03-0.11); the student uses the past for related work (0.33), methodology (0.21) and results (0.20). When the advisor score lags, move the results and related-work verbs toward the present where the sentence states what a figure shows or what a study finds; keep the past for what participants did.
5. Use the bands when ClayValuator reports a `stat-advisor` or `stat-student` item (module 11, Section 5.6): the "aim for" range is the overlap of the two columns.

## 3. How sentences open

### 3.1 Measured opener shares (share of sentences, median)

| Opener class (feature) | Student | Advisor | Other | Student band (10th-90th) |
|---|---|---|---|---|
| "The" (open_det_the) | 14.2% | 15.6% | 13.2% | 10.6-20.6% |
| `This/These` (open_det_this) | 7.8% | 5.6% | 6.0% | 5.4-8.9% |
| "Our" (open_pron_our) | 2.4% | 1.8% | 1.0% | 0.5-3.8% |
| "We" (open_pron_we) | 2.7% | 3.1% | 6.7% | 0.5-5.8% |
| Preposition (open_prep) | 10.7% | 13.7% | 15.1% | 9.4-12.0% |
| Subordinator (open_sub: While, Although, Since, When, If) | 2.7% | 5.1% | 3.0% | 1.2-5.1% |
| Transition adverb (open_transition: However, Thus, Overall) | 2.6% | 4.4% | 5.7% | 1.9-5.5% |
| Expletive (There is, It is) | 0.6% | 0.8% | 0.2% | 0-2.6% |
| "It" (open_pron_it) | 0.6% | 0 | 1.2% | 0-1.3% |
| Noun-phrase subject (open_noun_subject) | 1.8% | 0 | 0 | 0.5-2.4% |
| Participle or -ing (open_participle) | 2.1% | 3.0% | 3.9% | 1.0-4.9% |

The listed classes sum to about 48% of student sentences (computed from the medians). The other half open with a noun phrase that the features do not classify: a figure or table name ("Figure 6 shows ..."), a game or measure term ("Frametime spikes ...", "Players ..."), or an author name ("Claypool et al. [3, 4] found ..."). Expect those subject-first openers to be the largest single class.

### 3.2 Which openers to prefer

Targets per 100 sentences (Student): about 14 "The", 8 `This/These`, 11 prepositional phrases, 5 "Our"/"We" combined, 3 transitions, 3 subordinators, 2 participles, fewer than 1 expletive. Check a draft by counting the first word of every sentence in a section.

1. Open with the subject. A sentence that begins with its subject and verb is the default. Examples: "Players earn 10 points per hit and 100 points per kill but lose 100 points per death." (fps500 P32); "Enemies are purple floating orbs that require 5 hits to destroy." (i3d26 P18).
2. Open with the figure or table when reading a result: "Figure 6 shows ...", "Table 1 summarizes their demographics." (fps500 P48), "System specifications are provided in Table 2." (i3d26 P40). Template: `Figure {N} shows {DV} for {scope} with 95% confidence intervals.`
3. Open with a short prepositional frame that sets the condition, about 1 sentence in 10: "From Figure 3, visual quality is lowest when all effects are disabled" (i3d26 P47); "For our analysis, we chose the 0 latency level as it most closely matched our methodology." (fps500 P71); "For example, Figure 1 from SuperTux Classic shows a task" (spikes26 P4); "In contrast to visual quality, Figure 5 shows that visual smoothness is dominated by frametime spikes." (i3d26 P49).
4. Open with "This" plus a noun or a verb of inference: "This suggests that ...", "This indicates extremely good control over ..." (i3d26 P41), "This section analyzes player experience and then player performance." (i3d26 P44).
5. Open with "Our" plus a design noun when stating the aim: "Our study addresses this research knowledge gap by evaluating how ..." (i3d26 P4); "Our study focuses on frametime spikes coupled to specific navigation tasks" (spikes26 P60). Template: `Our {study|game|current paper} {verb}s {object}.`
6. Open with "We" only for authors' acts. In 6 student passages checked, "We" opens: "We conjecture that ..." (fps500 P62), and the lab self-citation "We [16] evaluated ..." (spikes26 P10). Keep "We" openers to 1-5 per 100 sentences.
7. Open with a subordinator to concede or contrast: "While the effects of {factor} ... have been studied extensively, ..., the specific effects of {X} on {Y} remain underexplored" (the pattern in spikes26's introduction, quoted in part: "have been studied extensively"). Advisor openers of this kind: "While informative, these studies have only examined the average frame rate" (chi23 P5); "While helpful for ascertaining the impact of average frame rate, these papers do not specifically deal with variation in frame rate" (chi23 P14). Student: 2.7% of sentences; advisor: 5.1%.
8. Open with a participle sparingly: "Complementing these results, Janzen and Teather [7] examined" (fps500 P23); "Observation of participants gameplay suggests that" (fps500 P57). Cap at 2-3 per 100.
9. Open with an author name plus "et al." in related work only: `{Surname} et al. [N] {found|showed|studied|examined|reported} ...`.
10. Open with a number word when the sentence begins with a count: "Thirty-one participants completed eight distinct navigation-based tasks" (spikes26 P1); "Twenty-one participants completed all combinations of graphics and spikes" (i3d26 P1). Never open with a digit; see 6.1.
11. Never open with a rhetorical question. Questions are rare: raw_question is 0.25 per 1k for the student and 0 for the advisor. Research questions are allowed only when labelled RQ1, RQ2 (VOICE-PUNCT-007). The one question-form in the bundle is a section purpose statement: "are results from previous experiments confirmed by our experiments?" (fps500 P85), embedded in a declarative sentence.
12. Never open a sentence with a label and colon ("Key result: ..."). VOICE-PUNCT-006 fires in 46.2% of student documents; the exception is the authors' own run-in labels at the start of a procedure step or task (see 5.3).
13. Do not open more than 3 consecutive sentences the same way, except in a deliberate run of "The x-axis is ... The y-axis is ..." figure descriptions.

### 3.3 Opening moves of paragraphs (examples)

| Paragraph type | Opening form | Example |
|---|---|---|
| Section opener | `This section {presents\|analyzes\|describes} ...` | "This section describes related work in three areas:" (fps500 P8) |
| Method opener | `To investigate {X} in a {game type}, we conducted a user study ...` | "To investigate the effects of frame rate in an FPS game, we conducted a user study using a custom FPS game called Lead Rush." (fps500 P25) |
| Context | present-tense fact with a citation | "Advancements in computer hardware and supporting software continue to shape the gaming industry" (spikes26 P2) |
| Gap | contrast subordinate | "Navigation tasks are fundamental in many game genres, yet their sensitivity to frame stutters has not been thoroughly investigated." (spikes26 P5) |
| Prior-work paragraph | author-first | "Early work by Apteker et al. [1] analyzed the influence of network bitrates on video playback rates." (fps500 P9) |
| Results paragraph | figure-first | "Figure 6 shows the scores for all users averaged across all rounds with 95% confidence intervals." (fps500 P50) |
| Discussion paragraph | finding-first, short | "Performance was instead dominated by frametime spike magnitudes." (i3d26 P57) |
| Limitation | `A limitation of our study is that ...` | (i3d26 P60) |
| Future work | `Future work could {verb} ...` | "Future work could explore how the effects of graphics settings and frametime spikes extend to other game genres," (i3d26 P69) |

Advisor paragraph openers differ in one way: they define a concept before using it ("Frame rate is a well-known metric which denotes how many times the pictures are displayed to the screen in a second." chi23 P4; "A direct measure of frame rate variation is the standard deviation in the frame time." chi23 P57; "Another previously used measure of visual performance is the lowest frame rate displayed, also called the frame rate floor." chi23 P49). Student default: state the measure in one clause inside the first sentence of the figure paragraph.

## 4. Transitions and connectives

### 4.1 Measured rates (per 1k words)

| Word or class | Student | Advisor | Other | Use |
|---|---|---|---|---|
| However | 0.815 [0.545-1.8] | 1.02 [0.50-1.99] | 1.15 | about 5 per 6,000 words; the main contrast marker |
| Thus | 0.157 [0-0.508] | 0.362 [0-1.18] | 0.359 | rare; 0-3 per paper |
| Therefore | 0 [0-0.237] | 0 [0-0.09] | 0.396 | avoid; 0 at the median |
| Also | 1.72 [0.69-3.46] | 1.2 [0.53-2.38] | 1.71 | inside the sentence, not as an opener |
| Overall | 0.267 [0-0.91] | 0.372 [0-1.16] | 0.307 | summary subsection or paragraph opener |
| While | 2.65 [1.63-3.22] | 2.21 [0.97-3.97] | 1.47 | the student's concessive; about 16 per 6,000 words |
| Whereas | 0.224 [0-0.867] | 0 [0-0.563] | 0 | student only, with a contrast of two tasks or groups |
| Although | 0.147 [0-1.19] | 0 [0-0.58] | 0.172 | rare |
| Since | 0.147 [0-0.761] | 1.04 [0.29-2.07] | 0.516 | advisor's reason word; student uses "as" or "because" (inferred) |
| So | 0.743 | 0.774 | 0.459 | within clauses ("so that") |
| Which | 1.57 [0.51-2.85] | 1.21 [0.36-2.61] | 3.36 | low; prefer a new sentence (not "that", which has its own cap: Section 7.6) |
| That | 7.4 [4.54-10.1] | 6.3 [3.81-8.82] | 8.6 | keep at or under 10 per 1k; "that the" is rare (Section 7.6) |
| Such | 0.949 | 1.4 | 1.79 | "such as" |
| Each | 5.0 [3.14-6.49] | 3.1 [1.4-5.03] | 2.51 | student signature; see 7.2 |
| Both | 2.14 [1.62-3.77] | 1.53 | 1.22 | student signature |
| About | 1.34 | 1.79 | 0.369 | approximate numbers: "about 30 minutes" |
| Contrast class (however, but, while, whereas, in contrast, unlike) | 7.75 [6.07-9.88] | 7.38 | 5.42 | the largest transition class; both authors exceed Other |
| Addition class | 2.46 | 2.3 | 3.56 | below Other |
| Consequence class (thus, therefore, hence, as a result) | 1.18 [0.37-3.69] | 1.39 | 2.15 | low |
| Sequence class (first, next, then, finally) | 3.65 | 3.17 | 3.93 | procedure and roadmap |
| Example class (for example, e.g., such as) | 1.63 | 1.88 | 1.1 | above Other |
| Summary class (in short, overall, in summary) | 0.731 | 0.702 | 0.596 | about 4 per 6,000 words |
| Comparison class | 0 | 0 | 0.099 | essentially unused |

Reading the table: the authors connect with contrast and sequence, not with consequence or addition. A draft whose "Therefore," "Moreover," "Furthermore," "Additionally," rates exceed these rows reads like a generic academic voice.

### 4.2 Rules

1. Contrast first. Use "However," for a pivot between paragraphs or between a claim and its limit. Student: 0.8 per 1k, about 5 per paper. Examples: "However, these graphical improvements often come at the cost of performance, especially in modern games requiring high system specifications." (spikes26 P2); "However, the benefits of higher frame rates must be considered in the context of the base latency of the system" (fps500 P3).
2. Use "While" for same-sentence concession: 2.65 per 1k, about 16 per paper. Example: "While the impact of steady frame rates on player QoE is fairly well-studied, the effects of frame rate variation is not." (chi23 P1). In the abstract and Introduction use "While" or "yet" before the gap.
3. Use "In contrast," and "Unlike" for comparisons: "In contrast, player perception of visual smoothness degrades regardless of the task's timing precision requirements." (spikes26 P59); "Unlike prior work, which has studied graphics settings or frametime variation separately, we evaluate how graphics and frametime spikes together impact" (i3d26 P14).
4. Use "Whereas" for a result contrast between two named conditions: "whereas frametime spikes 225 ms or larger will always be unacceptable" (spikes26 P47). Student only.
5. Use "Thus" at most 3 times per paper and never "Therefore" (0 for both authors at the median). For consequence write "This suggests", "This indicates", or "As a result," (limitations closer, spikes26 P61). Advisor uses "Hence," once in a derivation: "Hence, 100 milliseconds is added to all delay analysis." (ism16).
6. Summary markers, 1-4 per paper: "In short, performance saturates by about 30 f/s while perceived smoothness shows statistically meaningful gains through about 75 f/s." (fps500 P55); "In summary, we had a within-subjects design." (chi23 P31); "Overall, accuracy is less sensitive to configurations than score." (i3d26 P54); "In other words, players noticed and appreciated visual improvements, but these changes did not translate into measurable differences in score or accuracy." (i3d26 P56).
7. Concession inside a similarity: "albeit". "The same trends hold for accuracy as for score, albeit with a bit less of a visual increase" (fps500 P53). Use it once or twice per paper.
8. Asides with "Note,": "Note, while there could have been an increase in mouse movement values recorded due to mechanical “noise”" (fps500 P56); "Note, the model is applicable to the range of frame rates we tested, so 60 Hz to 120 Hz." (chi23 P59). Use sentence-initial "Note," once or twice per paper, followed by a comma.
9. Additive transitions go inside the sentence: "also" within the verb phrase, "both" before two items, "each" before a unit. Do not open sentences with "Moreover," "Furthermore," "Additionally," except in the Limitations section, where the student chains "However, ... Additionally, ... Moreover, ... Furthermore, ..." (spikes26 limitations: the analyst note lists this chain, and P60 begins "However, other platformer actions" and "Moreover, our spikes are deliberately triggered by the action").
10. Sequence words for procedure: "First, ... Next, ... Users then ..." (ism16 procedure); for inline steps use numbered run-in labels "(1) Recruiting: ... (2) Informed consent and demographics: ..." (i3d26, qomex25). See 5.3.
11. Connect results to the previous figure with an anaphoric opener rather than a connective: "As before, Figure 9 plots accuracy versus spike magnitude for each graphics setting" (i3d26 P53); "Figure 6 reinforces this observation." (i3d26); "The axes and data are as for Figures 4 and 5, but the data is the QoE rating instead." (spikes26 P45). Advisor: "The graphs and data are as in Figure 7 but the x-axes are 95% frame rate floor in frames per second." (chi23).
12. Fixed contrast frames: `{X} ... but {Y}`, `{A}, whereas {B}`, `While {A}, {B}`, `{A} rather than {B}`. Do not use `not only ... but also`, `on the other hand`, `conversely`, "in addition", `notably` (the last four are not in either author's phrasing in the bundle; module 10 lists tells).
13. Bonferroni and test-count sentences use "while the rest still stand": "With 11 comparisons per metric, a Bonferroni correction (α≈0.0045) only drops the 45 vs. 60 f/s QoE result, while the rest still stand." (fps500 P55).

## 5. Punctuation

### 5.1 Measured rates (per 1k words)

| Mark | Student | Advisor | Other | Band (Student) |
|---|---|---|---|---|
| Commas | 57.9 [46.4-60.1] | 53.2 [43.3-61.5] | 58.9 | 46-60 |
| Semicolons | 1.34 [0.754-2.22] | 1.27 [0-2.37] | 0.728 | 0.7-2.2 |
| Colons | 3.97 [2.67-8.35] | 3.19 [1.33-9.21] | 3.51 | 2.7-8.4 |
| Parentheses (count of "(") | 15 [10.1-18.7] | 15.2 [8.07-23.2] | 13.6 | 10-19 |
| Em dashes | 0 [0-0.135] | 0 [0-0.276] | 0 [0-0.786] | 0 |
| Spaced en dash used as aside | 3.94 [1.74-6.67] | 2.79 [0.23-4.87] | 0 [0-0.545] | 1.7-6.7 |
| En dash in a numeric range | 0.181 [0-0.81] | 0 [0-0.491] | 0 | 0-0.8 |
| Hyphenated words | 11.2 [9.1-15.1] | 14.3 [7.45-22.7] | 16.2 | 9-15 |
| Question marks | 0.246 [0-0.912] | 0 [0-0.818] | 0 | 0 |
| Double quotes | 0.949 [0.535-1.79] | 1.29 [0-3.32] | 0.361 | 0.5-1.8 |
| Oxford-comma share (items in a list of 3+) | 0.857 [0.61-0.938] | 0.683 [0.333-1] | 0.944 | 0.61-0.94 |
| e.g. per 1k | 1.45 [0.371-2.78] | 1.47 [0.293-3.41] | 0.444 | 0.4-2.8 |
| i.e. per 1k | 0.472 [0.22-1.46] | 0.535 [0-1.37] | 0.404 | 0.2-1.5 |
| etc. | 0 [0-0] | 0 [0-0.155] | 0 | 0 |
| e.g. followed by a comma | 100% | 100% | 100% | always |

Per 6,000 words (computed): about 350 commas, 8 semicolons, 24 colons, 90 left parentheses, 24 spaced en dashes, 9 "e.g.", 3 "i.e.", 6 double-quoted strings.

### 5.2 Rules

1. No em dashes, ever. The student's median is 0 and ClayValuator rule VOICE-PUNCT-001 fires in 30.8% of student documents (15.2% advisor, 0% LLM drafts). Replace each with a comma, parentheses, a spaced en dash aside, or a new sentence.
2. Use the spaced en dash for a paired aside or a definition: " – ... – ". Student 3.9 per 1k, advisor 2.8, Other 0 (table above, which also counts some title separators). Counting only asides with a word on both sides, the student's median is 4.4 per 1k (15 per paper) and the 2026 papers have 1.6-3.0 per 1k; the advisor's own first-author papers have a median of 0.7 per 1k (2 per paper). This is the student's signature mark: about 10 to 18 in a 6,000-word student-first paper, fewer in an advisor-first paper. Examples: "Computer games – and computer game players – often drive technology improvements, with graphics cards and monitors pushing the limits of display technologies." (fps500 P1); "However, a high frame rate by itself is not enough – variations in frametimes, particularly large frametime spikes (or stutters), can disrupt gameplay" (i3d26 P2); "Moreover, our spikes are deliberately triggered by the action – this is to let us determine the effects of the spike on the action..." (spikes26 P60); advisor: "We use Presentmon [10] – a lightweight tool that captures performance metrics for graphics applications – to record the time between frame displays" (chi23 P23). Template: `{Term} [N] – a {gloss} –`. Always put a space on both sides of the en dash.
3. Use a colon to introduce a list or a procedure, never to attach a label to a sentence: "The user study procedure was approved by our institutional review board (IRB) and was as follows:" (i3d26 P37); "a gaming mouse: a Logitech G502, 12k DPI with a 1000 Hz polling rate" (chi23 P19); "The participant's computer was a high-end gaming PC: an ALIENWARE AW2524H monitor overclocked to 500 Hz, 1920x1080 pixels" (fps500 P44). The run-in label form is allowed for a task, step or measure head: "Collecting Item: Moving. The player must pick up an item that moves steadily before it disappears (see Figure 2a)." (spikes26 P23); steps "1) Recruiting:", "2) Informed consent and demographics:" (qomex25).
4. Semicolons: at most 1 per paragraph (VOICE-PUNCT-004 flags more than one; it fires in 69.2% of student documents, so check). Use semicolons to join the clauses of a roadmap: "Section II describes ...; ...; and Section VII summarizes our conclusions and suggests possible future work." (qomex25 roadmap).
5. Parentheses at 15 per 1k are the main device for examples, definitions and units: "(e.g., score, accuracy)", "(i.e., score and accuracy)", "(see Figure 2a)", "60 f/s (16.6 ms frame time)", "quality of experience (QoE)", "(M = 21.6, SD = 5.5)", "(p = 0.055)". About one parenthesis every 67 words. Keep the content of a parenthesis under 10 words except for lists of examples.
6. e.g. and i.e.: always lowercase with periods and a following comma: "(e.g., 75 ms)", "(i.e., score and accuracy)". Use "e.g." for a non-exhaustive list inside parentheses, "i.e." for a definition. Do not write "etc." (0 at the median); close the list with "or" and the last item, or use "such as" (0.73 per 1k).
7. Oxford comma: use it in every list of three or more (86% of student lists): "textures, VFX, and lighting" (i3d26). The advisor's share is lower, 68%, and the advisor writes lists with "and" without the comma in some papers; for the student's text use the comma.
8. Dashes between numbers: write a range with an en dash and units at both ends only when the sentence is a prose range; see 6.5. Spaced hyphens appear in titles ("Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games", qomex25 title form).
9. Double quotes: use for condition labels and borrowed anchor terms, at most about 6 per paper. Examples: "just playable", "just noticeable" (pilot anchors, i3d26 P26 and qomex25), "dodging" (spikes26), advisor condition labels "perfect", "noticeable", "mid", "severe", "chaos" (chi23). Use straight or typographic quotes consistently as the LaTeX template requires (module 09).
10. Hyphenate compound modifiers: navigation-based tasks, open-source platformer game, first-person shooter, one-way ANOVA, high-end gaming PC. The student's hyphenated-word rate is 11.2 per 1k, below Other's 16.2: avoid stacking three-part hyphenations.
11. "Frametime" is one word in the student's prose; "frame time" is two words in f/s conversions ("60 f/s (16.6 ms frame time)") and "frame-time" appears only in a title (i3d26). The advisor writes "frame time" and "frame rate" as two words (chi23). Student default: frametime in prose, frame rate always two words.
12. No exclamation marks (VOICE-PUNCT-002, an error rule). No contractions (VOICE-PUNCT-003, an error rule; fires in 7.7% of student documents). Write do not, cannot, it is.
13. No bold in running prose (VOICE-PUNCT-005). Bold is allowed only for significant p-values in tables, bold table headers (qomex25) and condition heads set by the venue template.
14. Capitalization: section and subsection titles in Title Case ("Modifications for Experiments", "Game Description"); questionnaire items in Title Case when quoted word for word (spikes26); figure and table captions follow module 04 (student: Title-like noun phrases or fragments with a final period; advisor: sentence-case noun phrases with no final period).
15. Footnote markers for URLs and datasets, not parenthetical URLs in the sentence. The bundle notes digits fused to words (demo3, Objects4) are footnote markers.

## 6. Numbers and units

### 6.1 Digits versus words

| Feature | Student | Advisor | Other |
|---|---|---|---|
| Digit numbers per 1k (raw_number_digit) | 43.1 [33-46.8] | 37.1 [23.6-52] | 29.2 |
| Decimals per 1k | 5.87 [1.77-13.2] | 3.66 [0.91-8.12] | 2.96 |
| Small numbers (1-9) as words per 1k | 3.66 [2.14-5.48] | 4.44 | 5.33 |
| Small numbers as digits per 1k | 9.41 [8.35-11] | 9.97 | 7.1 |
| Share of small numbers written as words | 0.30 [0.195-0.378] | 0.29 [0.147-0.424] | 0.412 |

Rules:
1. About 7 in 10 small numbers (1-9) are digits for both authors, so Other-style `write numbers under ten as words` is wrong here. Use digits with a unit or a measured quantity ("5 hits to destroy", `3 practice rounds`, "10 times", "4 and 8 counters", "11 comparisons", "11 games"), and words in running counts of people or things when they are not measured: "three areas", "two questions", "two practice rounds" (spikes26 P6), "eight distinct navigation-based tasks".
2. A sentence never begins with a digit. Open with a spelled-out count: "Thirty-one participants completed ..." (spikes26 P1), "Twenty-one participants completed ..." (i3d26 P1). Otherwise move the number inside: "A total of 31 players participated in the study." (spikes26 P37); "A total of 31 participants played 32 rounds of the modified game" (spikes26 P63).
3. The abstract spells out the participant count and carries no other numbers (spikes26, i3d26, qomex25 abstracts: no citations, no statistics).
4. Headline N: the advisor writes "Thirty-three (33) users were recruited and participated in total." (chi23 P36); "four (4)". The student also uses the paired form at first mention in the abstract or participants section ("Thirty-five (35) participants completed the study."), as in the 2024-2026 papers. Otherwise spell out a count at the start of a sentence or write "A total of 31 players ...". Pick one form per paper and never write the same count both ways.
5. Decimal digits: statistics use 2 decimals for F and means (F(3, 976) = 6.73), 3 decimals for p when small ("p = .0068" in i3d26; "p = 0.055" in fps500), R2 with 2 decimals (R2 0.99) and level counts in plain digits. Percent rounded in readings: "about 20%", "48% at 0 ms to 44% at 675 ms".
6. Read approximate values with "about": "about 21 years", "about 50 ms", "about 30 minutes", "about 20 short game rounds". Student: "about" 1.34 per 1k; advisor 1.79.
7. Leading zero: write p < 0.001, p = 0.03 (NUM-STAT-001, doc share 7.7% student, 10.5% advisor, 42.9% LLM drafts). Exception in the bundle: i3d26 wrote "p = .0068" in its inline paired t-test; ClayValuator's rule prefers the leading zero, so write 0.0068 unless the venue style (APA-like) says otherwise (inferred).
8. Never write `highly significant`, `very significant`, `extremely significant` (NUM-STAT-002; 0% in all groups). Write the test, the p-value and the word significant.
9. Large or small powers: `p < 2.2 x 10-16` form appears in the advisor's 2016 regression report (ism16); write it as a math expression in LaTeX (module 03).

### 6.2 Units

| Quantity | Write | Never | Evidence |
|---|---|---|---|
| Frame rate | 60 f/s, 500 f/s, 7 f/s | 60 fps, 60 FPS, 60 frames/sec | NUM-UNIT-001 (error); fps_slash and "f/s" in all student papers |
| Refresh rate | 120 Hz, 500 Hz | 120 hertz in specs | fps500 P44 "overclocked to 500 Hz" |
| Frame time and spike length | 16.6 ms, 225 ms, 675 ms | 16.6msec, 225 ms. | NUM-UNIT-002; student ms_abbrev 3.19 per 1k |
| Time in prose, both voices | 75 ms, 225 ms, 675 ms (number, space, ms; unit repeated on each item) | "milliseconds" spelled out, except when copying the lab's 2022-2023 user-study style | student 2025-2026 and lab 2024 onward use spaced ms; the 2022-2023 advisor form is "17.7 milliseconds with a standard deviation of 2.3 milliseconds" (chi23 P20) |
| Percent | 25%, 95% confidence interval | 25 percent | NUM-UNIT-003; percent_sign_share 1.0 |
| Genre abbreviation | FPS = first-person shooter | FPS for frame rate | student raw_FPS_upper 6.69 per 1k, all genre uses |
| Resolution | 1920x1080 pixels | | fps500 P44 |
| Angular speed | 59.3 degrees/s | | i3d26 P54 |
| Mass or size | 64 GB of RAM | | spikes26 P39 |
| Money | $25 Amazon eGift card, $15 USD Amazon gift card | | fps500 P43; chi23 P36 |
| Duration | about 30 minutes, 1 minute, 60 minutes | | qomex25, chi23 P31 |

Rules:
1. Space between the number and the unit: "25 ms", "60 f/s", "500 Hz", "64 GB". The student's spaced-unit rate is 9.6 per 1k against the advisor's 3.4 and Other's 0.16. Do not write 25ms. In LaTeX use a non-breaking space or siunitx (module 09).
2. "FPS" is the genre and only the genre, an abbreviation of first-person shooter, defined at first use: "first-person shooter (FPS)" (qomex25 abstract). The student's FPS rate is 6.7 per 1k (genre mentions); frame rate is "f/s". NUM-UNIT-001 is an error rule; it fires in 7.7% of student, 1.9% advisor and 14.3% LLM-draft documents.
3. Frame rate plus frame time: when a frame rate is first named in related work or methods, give the frame time in parentheses: "60 f/s (16.6 ms frame time)" (spikes26 P11), "500 f/s (2.0 ms frame time)" (spikes26 P10).
4. Repeat the unit at both ends of a prose range: "from 22 ms to 142 ms" (fps500 imitator rule; the same source: "as frame times increase from 22 ms to 142 ms", P52). For an axis or data-range in compact form an en dash is used and the unit written once: "0–75 ms" (spikes26 X-F6), "119.3–119.98 f/s" (i3d26 P42), "Figures 3–6" (i3d26 P45). Advisor uses unspaced hyphen ranges ("18-26 years old"); the student default is the en dash.
5. Pair names: `7 vs. 15 f/s`, `30 vs. 45 f/s`, `45 vs. 60 f/s` with "vs." and a period (fps500 P55). "versus" is spelled out in captions and prose: student 0.535 per 1k, advisor 0.286; "vs" (no period) is 0 at the median. Caption pattern: `{DV} versus {IV} for each {IV2}.` (i3d26).
6. Condition labels with a unit in the axis: "Spike Magnitude (ms)"; tables carry units in parentheses in the header (qomex25). Prose lists the levels: "0 ms, 225 ms, 675 ms" (i3d26 P46), each with its unit.
7. Use "x" form for multiples: "5x longer", "a 3-fold increase" (ism16).
8. Latency and delay: write a number, a space and "ms" in prose, lists, captions and tables, in the student voice and in the advisor voice for lab papers from 2024 on: "from 0 ms to 200 ms", "75 ms, 225 ms, and 675 ms". Repeat the unit on every item. Spell "milliseconds" only when you deliberately copy the lab's 2022-2023 user-study style (older: the 2016 paper, "At the extreme delay (500 milliseconds)", and the 2023 paper, milliseconds in prose and ms in specs); then keep "ms" in tables and figures. Spell out seconds and minutes for durations. Where student and advisor differ, the student default "ms" wins. Example: "Playout adds about 220 ms of delay."
9. Acronyms: define at first use, in parentheses after the full term: "quality of experience (QoE)", "institutional review board (IRB)", "Mean Opinion Score (MOS)" (chi23 P30). Student rate 1.6 per 1k. Define once in the abstract and again once in the introduction (spikes26 convention: "defined at first use in both the abstract and the intro").
10. Participants: M and SD in parentheses: student "(M = 21.6, SD = 5.5)", with spaces (fps500 P48); advisor "M=3.9, SD=1.1" without spaces (chi23). Tables show "x.xx (y.yy)" or "mean (SD)". Use "(µ = 20.4, σ = 2.7)" only in the qomex25 style.
11. Statistics inline follow module 03: "t(20) = 3.02, p = .0068", "F(3, 976) = 6.73, p < 0.001", "(p = 0.055)", with italic F and p.

### 6.3 Reading numbers aloud in sentences (templates)

- Level list: `{DV} at {level1}, {level2}, and {level3} was {v1}, {v2}, and {v3}, respectively.` Advisor uses "respectively": "with an 𝑅2 of -0.95, 0.23 and 0.63 for Strange Brigade, Valorant and Rocket League, respectively." (chi23 F10-para). Student default: use the Oxford comma.
- Change: `{DV} decreases from {a} at {x1} to {b} at {x2}` ("Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms", i3d26 P54).
- Sentence on mean and spread: `{Measure} was {adj} (M = {m} {unit}, SD = {s}), typical of experienced gamers.` ("Reaction times were quick (M = 211.9 ms, SD = 47.6), typical of experienced gamers.", spikes26 P38).
- Counts: `A total of {N} {players|participants} {verb} ...`.
- Prior-work number: `{Surname} and {Surname} [N] showed that performance at 60 f/s (16.6 ms frame time) was about 14% higher than at 30 f/s` (spikes26 P11).

## 7. Lexicon: preferred words and plain replacements

ClayValuator's lexical model lists words an author uses more than other researchers (signature) and general-English words used less (anti). Use these lists as a word-choice target. The full banned-phrase list of AI-sounding words is module 10; the verbatim phrase bank is module 07.

### 7.1 Signature words (use freely)

Student signature words and bigrams: player, players, round, each round, the round, study, our study, time, performance, player performance, experience, player experience, quality of experience, practice, hit, game, games, first person, lead, last stand, "players were", "both players", "time to", "low to", "added", "had", "was".
Advisor signature words: game, games, round, times, about, person, rate, start, performance, player, range, "a range of", size, "than", "but", figure, provide, sent, run, "the game", "first person", "future work", "loss".

What these mean for drafting:
1. Name the thing by the game's own nouns. Subjects are players, rounds, the game, the study, spikes, frame rate, performance, experience. The student's "player" rate is 16.4 per 1k, advisor 3.8, Other 0.19. Write player for the person in the game, user for the person in a study design or system view, participant for the study sample. In network, protocol and tool papers (no human subjects), never write "players" or "participants": name the actor the system has ("senders", "receivers", "clients", "servers", "endpoints", "hosts", "flows", or the mechanism itself as the subject), and use "users" only for end users of an application. Example: "The sender exits slow start when the delivery rate stops growing" (not "The player exits ..."). In a lab user-study paper, "users" is the lab's noun and "players" is the student's noun; follow the student's.
2. Participant terms (per 1k, Student / Advisor / Other): players 16.4 / 3.83 / 0.185; users 4.71 / 2.55 / 1.31; participants 3.19 / 0.189 / 0. Student default: players for gameplay and results, participants for recruitment and the sample size, users in cross-study comparisons and when matching a prior paper ("all users averaged across all rounds", fps500 P50). Advisor default: users ("Thirty-three (33) users", chi23 P36), with participants only for the headline N and recruitment (ism16 rule: "participants" kept for the headline N and recruitment). The student states the interchange openly (`players, participants and users used interchangeably`, spikes26 analysis).
3. Say "round" for a unit of play, "session" for a visit by one participant ("Each session lasted about 30 minutes", i3d26 P36), "condition" for a level of the manipulated factor, "task" for navigation or aiming objectives, trial does not appear in the bundle excerpts.
4. Say "quality of experience (QoE)" and "player experience"; call the rating by what it measures ("visual smoothness", "visual quality"). Both are signature terms.
5. Say "performance" for objective outcomes (score, accuracy, success rate) and "experience" for ratings.
6. "about" is an advisor signature (1.79 per 1k, student 1.34, Other 0.37): use it for every approximate quantity.
7. "each" (5.0 per 1k student, 3.1 advisor, 2.5 Other) and "both" (2.14 student): use "each" for per-unit descriptions ("Each point is the mean value across all users for that condition, shown with a 95% confidence interval." spikes26 P43; "each subplot corresponds to one graphics setting" i3d26 P46) and "both" for the paired outcomes ("affecting both player performance and experience", spikes26 P1).
8. "Figure" appears as a full word, 2 per 1k for both authors; "Fig." is for captions only in fps500 ("Fig. N."), and FIG-REF-001 flags Fig. in running text.

### 7.2 Anti words: what to write instead

| Avoid (anti-list word) | Plain choice | Evidence or basis |
|---|---|---|
| we can, we have, we are able to | the plain verb: "we chose", "we conducted"; or a subject that is not "we" | "we", "we can", "we have" on the advisor anti list; student we_rate 2.8 against Other 10.1 |
| it is {adj} that | make the finding the subject: `Frame rate affects performance` | "it is" on both anti lists; raw_it_is_adj median 0 |
| in this paper, in this study | "This paper ..." or "Our study ..." | "in this" on both anti lists; this_paper 0.9-1.0 per 1k |
| which (student 1.57 per 1k, Other 3.36) | that, or start a new sentence | "which" on both anti lists |
| the number of | state the count: "A total of 31 players", "32 rounds" | "number" and "number of" on student anti list |
| will | could (future work), may (possibility), present tense for plans | "will" on both anti lists |
| further | also, in addition inside the clause, "other future work" | "further" on advisor anti list |
| following, as follows | introduce lists with a colon; "was as follows:" is the one allowed use | "following" on advisor anti list; "was as follows:" in i3d26 P37 |
| process | procedure (study), main loop (game), or the specific action | "process" on advisor anti list |
| problem | gap, challenge, or the named issue (stutter, delay) | "problem" on advisor anti list (inferred replacement) |
| human | player, participant, user | "human" on advisor anti list |
| training | practice rounds | "training" on both anti lists; student "practice" is a signature word |
| model (general sense) | name the model: QoE model, sigmoid fit, regression; use "model" only for a fitted equation | "model" on both anti lists |
| real, real-world | "in the wild" (as quoted in i3d26 P62), or the specific setting | "real" on both anti lists |
| information, available | the named data: "frame times", "demographics" | on student anti list (inferred replacement) |
| based (alone) | "based on" is fine (0.74-1.12 per 1k); avoid "based" as a bare adjective | raw_based_on in range |
| case, state, set, loss, cost, policy, event | the specific noun: condition, level, group, spike | on anti lists (event is used in the student's "high-impact actions/events"; keep that phrase) |
| in order to | to (student 0 at median; advisor 0.41 per 1k); keep the purpose clause but drop "in order" | raw_in_order_to median 0 student. The student still writes "in order to make them less predictable to the users" (spikes26 imitator rule), so allow it at most twice per paper |
| due to | because of, or "likely due to" in a hedge | student 0.65 per 1k: "likely due to fewer users in their study" (fps500 P81) |
| use (verb) | employ or name the act: "we employ a success rate metric" (spikes26 P42), "using a Latin square" | "use" on student anti list; "using" is fine as a participle |
| I, you, your | none: "the study", "players" | VOICE-PERS-001; i_rate and you_rate 0 |

### 7.3 Verbs and fixed collocations to prefer

Related work verbs: found, showed, studied, examined, observed, reported, evaluated, built, used, extended, analyzed, investigated (advisor present tense: investigate, find, show, conduct, propose).
Method verbs: developed (in Unity), modified, instrumented, introduced, threw (spikes are "thrown"), triggered, balanced (with a Latin square), recruited, approved, entered (into a raffle), asked, rated.
Result verbs: shows, plots, depicts (advisor), summarizes, lists, indicates, suggests, confirms, drops, decreases, rises, flattens, reinforces, dominates, remains, holds.
Collocations seen in the papers (verbatim, reuse as stock):
- "Frametime spikes are thrown using a random delay design." (spikes26 P28)
- "A session ID was used to track each row of a Latin square" (i3d26 P31)
- "Each session lasted about 30 minutes" (i3d26 P36, fps500 P43)
- "Players earn 10 points per hit and 100 points per kill" (fps500 P32)
- "Scores can drop below zero." (fps500 P32, spikes26 and i3d26 P21)
- "selected based on pilot tests" (i3d26 P26), "determined through a pilot study" (qomex25 rule)
- "We conjecture that ..." (fps500 P62)
- "to the best of our knowledge" (advisor, chi23 P6)
- "Unfortunately," and "Not surprisingly," (advisor: "Not surprisingly, the acceptability of a the experience correlates with the QoE ratings", chi23 P59)

### 7.4 Repetition over synonyms

MATTR is 0.69 student and 0.67 advisor. Repeat the key term instead of varying it. Rules:
1. Keep one name per construct for the whole paper: "frametime spike" (not stutter, hitch, lag spike, glitch, once defined; the student uses "stutter" only inside "frame stutters" and "(or stutters)" as a glossed synonym, spikes26 P5 and i3d26 P2).
2. Keep one name per measure: QoE, visual smoothness, visual quality, score, accuracy, success rate. Do not alternate "rating", "score" and "grade" for the same variable.
3. Do not search for a synonym for "show": the student uses "shows" for figures and "suggests" for inference, and almost nothing else.
4. A draft with MATTR above 0.72 (inferred from the band) probably contains unneeded synonym variation or long modifiers: look for `numerous`, `plethora`, `myriad`.

### 7.5 Words that mark a generic or AI voice (cross-reference module 10)

The corpus shows near-zero use of: very (student 0.41 per 1k, advisor 0), therefore (0), `not only ... but also` (0), etc. (0), exclamation marks, contractions, rhetorical questions, "you". Treat these as banned for drafting. For the full list of AI-sounding words (delve, leverage, utilize, robust, comprehensive, pivotal, crucial, showcase, landscape, foster, underscore, notably, seamless) see module 10, and replace with: use, strong or specific, full, important or the measured effect, show, field or area, support, highlights or shows, and the plain claim. (The replacement choices are inferred; the corpus rate for each of these words is not in the bundle.)

### 7.6 Function-word budget

ClayValuator compares the rate of common words and word pairs per 1,000 words with the authors' rates. In the module tests, rewrites that
followed every other rule still scored low because a few function words ran at 3 to 10 times the authors' rate. Keep each one near the
authors' rate (per 1k words; the authors' rate, then the LLM-draft rate in parentheses):

| Item | Authors | Cap | How to cut it |
|---|---|---|---|
| that | 7.2 (9.5) | 10 | Drop it after "show", "find", "suggest" when the clause reads without it; split long "that" clauses into a second sentence |
| that the | 0.7 (1.6) | 2 | Name the subject directly: "results show QoE drops", "This suggests players notice" |
| which | 1.4 (3.7) | 3 | A new sentence, or a participle ("..., giving ...") |
| and the | 2.0 (2.4) | 4 | List with commas, or start a new sentence |
| it | 2.0 (3.7) | 3 | Repeat the noun (Section 7.4) |
| between | 1.6 (1.9) | 3 | "from a to b", "a vs. b", "the difference in X" |
| we, our, us | 4-5 in total | 6 | The study, the game, the participants or the results as subject (Section 2.3) |
| Contrast class: but, however, while, whereas, yet, in contrast | 7.8 (5.4) | 10 | The authors contrast more than other writers, but a Discussion built on "X, but Y" in every sentence goes over; state the second point as its own sentence |

Count these in each paragraph you write. In a Discussion paragraph, where claims pile up, "that" is the one most often over the cap.

Short texts. For a passage under 400 words a per-1k rate is noisy (one "it" in 330 words is 3 per 1k). Turn each cap into a count for the
passage: cap x words / 1000, rounded down, at least 1 (in 330 words: "that" at most 3, "we/our/us" at most 1, "which" and "it" at most 1). Any other word that a draft repeats
more than 3 times in 400 words and that is not a term of the study (players, latency, QoE) counts as overused too ("one", "how", "also").

Measure, do not estimate. Sentence length, the short-sentence share and these rates are hard to count by eye; module tests showed drafts
that "followed" the targets at a mean of 15 words per sentence (target 18-25). Score each draft with ClayValuator's dev model (module 11,
Section 2) and read its doc_features and lexical lists, or count with a few lines of Python, before calling a passage done.

## 8. Phrasing results, comparisons and hedged claims

Statistics belong to module 03; verbatim stock phrases to module 07; figure and caption design to module 04. This section fixes the sentence forms.

### 8.1 Reporting a prior study (Related Work)

Student form: past tense, 1-2 sentences, author first, then a second sentence starting "They":
- `{Surname} et al. [N] {studied|examined|used|evaluated|built} {object}. They {found|observed|confirmed} that {finding}.`
- "Klein et al. [Klein et al. 2023] studied variable frame timing, where frame intervals fluctuate." then "They observed that greater frametime variation reduced QoE." (i3d26 P7, P8)
- "Early work by Apteker et al. [1] analyzed the influence of network bitrates on video playback rates." (fps500 P9)
- "Claypool et al. [3, 4] found that frame rate had a greater impact" (fps500 P21)
- "Similarly, network jitter was shown by Quax et al. [12] to have minimal impact on player QoE in an FPS..." (spikes26 P17)
- Passive for the lab's own earlier work: "This was extended to 2D platformer navigation tasks, where performance impacts depend on the difficulty of the task [19]." (fps500 P14)
- "These findings motivated our investigation into how frametime spikes affect navigation-based tasks." (spikes26 P19)

Advisor form: present tense, an umbrella sentence first, then one to two sentences per paper, each with a concrete threshold; each subsection ends with a limit:
- "Ou et al. [17] investigate frame rate variation on perceptual experience and find that perceived degradation due to frame rate variation is largely independent" (chi23 P10)
- "These studies have generally found that a decrease in average frame rate results in a modest decrease in user satisfaction." (chi23 P5)
- "While helpful for ascertaining the impact of average frame rate, these papers do not specifically deal with variation in frame rate" (chi23 P14)

Rules: the verb sets the stance. found, showed, observed, confirmed are assertive; studied, examined, used, built are neutral. Close the related-work subsection or paper with a positioning line: "Unlike previous research that considered random stutters, we focus on their effects during specific in-game navigation tasks." (spikes26 P20) and "Unlike prior work, which has studied graphics settings or frametime variation separately, we evaluate how graphics and frametime spikes together impact" (i3d26 P14).

### 8.2 Describing a figure (Results)

Fixed sentence slots, in order (student, from fps500, spikes26, i3d26, qomex25):
1. `Figure {N} shows {DV} for {scope} {averaged across ...} with 95% confidence intervals.` (fps500 P50)
2. Axis sentence: `The x-axes are {IV} and the y-axes are {DV}.` ("The x-axes are the frametime spike magnitudes and the y-axes are the success rates.", spikes26 P43); or `In Figure {N}, the x-axes are ... and each subplot corresponds to one ...` (i3d26 P46)
3. Encoding sentence: `Each point is the mean value across all users for that condition, shown with a 95% confidence interval.` (spikes26 P43)
4. Reading: `From Figure {N}, {trend with endpoint values}.` ("From Figure 3, visual quality is lowest when all effects are disabled and increases as textures, VFX, and lighting are enabled." i3d26 P47)
5. Inference: `This suggests that ...` or `This indicates ...`.
Repeat figure: `As before, Figure {N} plots {DV} versus {IV} ...` or `The axes and data are as for Figures {a} and {b}, but ...`.
Advisor adds: "Figure N depicts {Y} versus {X}." then axes, then marker encoding ("The circles are the QoE means for each frame rate variation condition bounded by 95% confidence intervals." F7-para), then "From the graph, ...", then R2.
Never write `As can be seen in Figure 3` or `as shown in Figure 3` at the start of a sentence (FIG-REF-002; fires in 15.4% of student and 12.4% advisor documents). Make the figure the subject, or put "(see Figure 3)" after the claim: "Observation of participants gameplay suggests ..." / "(see Figure 2a)" (spikes26 P23).
Every figure is referred to in the text before it appears (FIG-REF-003 fires in 61.5% of student documents, the most common figure rule, so check each figure).

### 8.3 Trend and comparison sentences

Patterns (student):
- Direction with endpoints: "rises sharply from 7 f/s to 60 f/s and then flattens" (fps500 rule); "the decrease in score is nearly linear as frame times increase from 22 ms to 142 ms." (fps500 P52).
- Flat region: "This is evident in the flat trend on the left side of the right graph." (fps500 P52).
- Threshold: "smoothness ratings are high when there is no spike (0 ms), drop noticeably at 225 ms, and are lowest at 675 ms." (i3d26 P49).
- Equivalence: "Differences between graphics settings for a fixed spike magnitude are small and largely within the confidence intervals." (i3d26 P49)
- Both datasets: "Both datasets show low ratings at 7 f/s, a clear rise between 7 and 15 f/s, and smaller changes from 30 to 60 f/s." (fps500 P83)
- Limit statements: "For example, frametime spikes smaller than 50 ms will always be acceptable, whereas frametime spikes 225 ms or larger will always be unacceptable." (spikes26 P47). Note the student uses "will always" only for acceptability thresholds read from the bins; elsewhere hedge.
- Near-significant: "30 vs. 45 f/s is close (p = 0.055), and nothing above it has a statistically significant difference." (fps500 P55)
- Task contrast: "From Figure 5, tasks requiring more precise timing (e.g., Small Gap, Medium Platform) are affected by frametime spikes more so than tasks that do not." (spikes26 P44)

Rules:
1. Read the shape in words and name only the x-axis breakpoints (the condition levels) with spaced units; do not print y-values (means, scores, percentages, CI bounds), because the figure or table carries them. Use a band word or shape word for size: "rises sharply", "flattens", "a slight drop", "nearly linear", "about half". Print one y-value only when the claim itself is a threshold or a ratio, and round it with "about". Student: this is the 2025-2026 habit. Advisor: prints a few rounded y-values with "about" and a take-away per 10 or 100 ms. Where the two differ, follow the student. The examples above that carry a y-value (the 2024 student form) are for a threshold or a ratio only.
2. Round for readings ("about 20%", "about 50 ms"), exact in tables.
3. Compare with "than" (advisor signature): "Overall, accuracy is less sensitive to configurations than score." (i3d26 P54).
4. Name the variable that dominates: "Performance was instead dominated by frametime spike magnitudes." (i3d26 P57); "visual smoothness is dominated by frametime spikes" (i3d26 P49).
5. Do not describe a non-significant difference as a trend toward significance unless p is within about 0.01 of the threshold; then give p: "(p = 0.055)".

### 8.4 Hedged claims

Hedge forms found in the papers, by strength:

| Strength | Form | Example |
|---|---|---|
| Strong, assertive | present tense plus plain verb | "The results show a separation between the roles of graphics quality and frametime spikes." (i3d26 P67) |
| Moderate | suggests, indicates | "This suggests that while large frametime spikes can slightly reduce hit rate, players are still able to aim about as accurately" (i3d26 P54) |
| Explanation | "One possible explanation for this is that ..." | (i3d26 P54) |
| Conjecture | "We conjecture that ..." | (fps500 P62) |
| Weak | may, possibly, likely, perhaps, probably | "have much larger confidence intervals likely due to fewer users in their study." (fps500 P81); "perhaps tended to tolerate more frame rate variation" (chi23 P57); "the 60 f/s average on a 120 f/s system (probably) has considerable frame variation." (chi23 P60) |
| Approximate | about, roughly, nearly, almost, somewhat | "the perceived stutter feels roughly the same regardless of how the game looks." (i3d26 P58); "are somewhat more impacted" (spikes26 P59) |
| Scope limit | applicable to the range tested | "Note, the model is applicable to the range of frame rates we tested, so 60 Hz to 120 Hz." (chi23 P59), "Extrapolating the results outside of this range should be done cautiously." (chi23 P59) |
| Further work | warrants | "suggests a meaningful improvement in player experience that warrants further investigation with a larger sample size." (fps500 P55) |

Rules:
1. Every inference sentence carries one hedge (suggests, may, likely, or about). Every pure observation sentence carries none. Keep modals (could, may, might, would) near the authors' rate, about 5 per 1k words; in a Discussion, prefer "suggests" or "indicates" with a plain present verb over a modal, and state the observation sentences plainly. A Discussion where most sentences carry may or could reads as an LLM draft (ClayValuator flags the modal rate).
2. Do not stack hedges (`may possibly suggest` is not in the corpus). One hedge per clause.
3. Hedge in limitations with may or could plus a consequence: "As a result, our findings may not apply to other navigation-based games with more diverse movement, like fighting games, rhythm games..." (spikes26 P61); "Results from the aiming-centric task may not generalize to other genres" (i3d26 P62).
4. Concede, then bound: "A limitation of our study is that there are additional elements that could be varied." (i3d26 P60); "Nor are the frametime spikes and magnitudes necessarily representative of those encountered" (i3d26 P62, which ends with in the wild in quotation marks). Starters: `A limitation of our study is that ...`, `Another limitation is ...`, `Finally, we collected only ...`, `Our study is designed to achieve consistent, fixed frame rates in order to ...` (fps500 P86).
5. State developer-facing advice with "should aim" plus "about": "developers should aim to keep frametime spikes below about 50 ms to ensure their game(s) feel smooth to the player." (spikes26 P59).
6. Put design choices before hedges in limitations: choice sentence, then "In practice" or "However", then the may-sentence (fps500 limitations rule).

### 8.5 Future work, implications and closers

- Close with impersonal modal future work in both voices: "Future work could {verb} {object}." One sentence per idea, each tied to the limitation it follows, then optionally "Other future work could {verb} ..." or "Another approach is to ..." (spikes26 P65). One paragraph, three sentences. Example: "Future work could study how the same spikes affect other genres, such as racing games, where input timing is less abrupt."
- Do not write "Our future work is to ..." or "Future work is to ..."; those are the lab's forms of 2020 to 2024 (chi23 P71, "Our future work is to investigate frame rate variation caused by other system configurations", then "Other future work could apply the same methodology ...") and the newest papers list them as a mistake. If the venue wants a plan, write "Our ongoing work involves ..." instead (rule VOICE-FUT-001 flags the old form).
- Implications: "These results can inform game developers and game system developers (e.g., cloud gaming platforms) of performance targets..." (spikes26 P64); "Such studies can further inform design choices for both game developers and competitive players." (i3d26 P69).
- Conclusion: result sentence in present tense: "The results show a separation between ..."; "Our study results show that increasing frame rates does help player performance up to a point" (fps500 P91).

### 8.6 Sentence templates (slots)

Use these as skeletons. Each is built from sentences in the papers; fill the slots with the study's own terms.

| Job | Template | Anchor |
|---|---|---|
| Section purpose | `This section {presents\|analyzes\|describes} {object}, beginning with {A} and followed by {B}.` | spikes26 P41, i3d26 P44 |
| Gap | `While {A} has been studied extensively, {B} remains underexplored.` | spikes26 introduction |
| Aim | `Our study aims to bridge this gap by examining {X} on {Y}.` | spikes26 P5 |
| Positioning | `Unlike prior work, which has studied {A} separately, we evaluate {A and B} together.` | i3d26 P14 |
| Method opener | `To investigate {X} in a {genre} game, we conducted a user study using {Game}.` | fps500 P25, qomex25 |
| Game fact | `{Players} earn {n} points per {event}.` | fps500 P32 |
| Pilot reason | `{Parameter} was selected based on pilot tests.` | i3d26 P26 |
| Procedure | `The user study procedure was approved by our institutional review board (IRB) and was as follows:` | i3d26 P37 |
| Sample | `A total of {N} players participated in the study. Table {n} summarizes their demographics.` | spikes26 P37 |
| Figure reading | `From Figure {N}, {DV} {rises\|falls\|stays flat} as {IV} {changes} from {a} {unit} to {b} {unit}.` | fps500 P52, i3d26 P47 |
| Inference | `This suggests that {claim}.` | i3d26 P54 |
| Contrast result | `In contrast to {A}, {B} is dominated by {C}.` | i3d26 P49 |
| Summary | `In short, {finding 1} while {finding 2}.` | fps500 P55 |
| Limitation | `A limitation of our study is that {gap}.` | i3d26 P60 |
| Future work | `Future work could {verb} {object}.` | fps500 P93 |
| Implication | `These results can inform {group A} and {group B} of {target}.` | spikes26 P64 |

Slot rules: fill {unit} with f/s, Hz or ms and keep the space; fill {Players} with the person noun chosen in 7.1; keep every {claim} to one clause of 25 words or fewer so the sentence stays near the 21-word mean.

## 9. Student versus advisor differences (one table)

When the two differ, write as the student. Column "Advisor" is for papers the advisor edits or leads.

| Dimension | Student (default) | Advisor | Source |
|---|---|---|---|
| Mean sentence length | 21.3 words | 22.8 words | profile 2.1 |
| Short sentences (share) | 13.6% | 8.4% | profile 2.1 |
| Long sentences (share) | 7.8% | 10.0% | profile 2.1 |
| Paragraph | 70 words, 3.1 sentences | 71 words, 3.1 sentences | profile 2.2 |
| One-sentence paragraphs | 20% | 24% | profile 2.2 |
| "we" per 1k | 2.8 | 3.26 | 2.3 |
| "our" per 1k | 5.07 | 3.98 | 2.3 |
| Past-tense verb share | 0.174 | 0.0785 | 2.4 |
| Present-tense verb share | 0.306 | 0.364 | 2.4 |
| Related work tense | past ("found", "showed") | present ("investigate", "find") | 8.1 |
| Own earlier work | third person or passive; "We [N]" once in 4 papers checked | third person | 2.3 |
| Hedges per 1k | 9.6 | 12.0 | 2.5 |
| Subordinator-initial sentences | 2.7% | 5.1% | 3.1 |
| Transition-initial sentences | 2.6% | 4.4% | 3.1 |
| "since" per 1k | 0.15 | 1.04 | 4.1 |
| "while" per 1k | 2.65 | 2.21 | 4.1 |
| "whereas" per 1k | 0.22 | 0 | 4.1 |
| Citation rate per 1k | 4.7 | 6.2 | 2.6 |
| Spaced en dash per 1k | 3.9 | 2.8 | 5.1 |
| Oxford comma share | 86% | 68% | 5.1 |
| Spaced units per 1k (25 ms) | 9.6 | 3.4 | 6.2 |
| "ms" abbreviation per 1k | 3.19 | 0.92 | 6.2 |
| "milliseconds" spelled per 1k | 0.27 | 0.55 | 6.2 |
| "FPS" per 1k | 6.7 (genre) | 0 | 6.2 |
| Frame rate unit | f/s | f/s (rates), Hz (targets and refresh) | 6.2 |
| Decimals per 1k | 5.9 | 3.7 | 6.1 |
| Headline N | "Thirty-five (35) participants" at first mention, or "Thirty-one participants" (sentence start) | "Thirty-three (33) users" | 6.1 |
| Person noun | players (16.4 per 1k) | users (players 3.8 per 1k) | 7.1 |
| Descriptives | (M = 21.6, SD = 5.5) | M=3.9, SD=1.1 (no spaces) | 6.2 |
| Effect sizes | only for one headline test of a user-study paper (dz with Bonferroni check in i3d26) | none ("no effect sizes", chi23) | 8 |
| Caption style | fragment with final period (i3d26), or title-like noun phrase (fps500) | 2-9-word sentence-case noun phrase with no final period | module 04 |
| "e.g." per 1k | 1.45 | 1.47 | 5.1 |
| "versus" per 1k | 0.54 | 0.29 | 6.2 |
| Prose hyphen range | en dash "0–75 ms" | hyphen "18-26 years old" | 6.2 |
| Definition before use | inside the figure paragraph | a separate definition sentence before the figure paragraph | 3.3 |
| Time units in prose | ms | ms (lab 2024 onward); "milliseconds" spelled out is the lab's 2022-2023 form | 6.2 |
| Conclusion future work | "Future work could ..." (3 sentences) | "Future work could ..." (the lab's 2020-2024 form "Our future work is to ... Other future work could ..." is retired) | 8.5 |
| Roadmap | one sentence, semicolon-joined, `Section N concludes the paper` or "summarizes our conclusions and suggests possible future work" | same, "Section 7 summarizes our conclusions and possible future work." | qomex25, chi23 |
| Method sentence about authors' design | "we designed and executed a user study" | "We assess the effects of ... via a user study" | i3d26, chi23 P15 |

Shared by both: no "I" or "you", no contractions, no em dashes, e.g. and i.e. with commas, f/s for frame rate, 95% confidence intervals, "From the graph, ..." readings, Discussion without citations, future work tied to the limitation it follows, `Section N describes` roadmaps.

## 10. Constructed before/after pairs

All three pairs are constructed examples written by this module. The values are placeholders for illustration. Each "before" is generic, AI-sounding prose; each "after" follows this module. After each pair a list of the changes. For 24 genuine pairs (an author's paragraph and a generic draft of the same facts, three per section type), see `exemplars/contrastive_pairs.md`.

### 10.1 Results paragraph (figure paragraph)

Constructed example, before:

> As can be seen in Figure 4, our results clearly demonstrate that higher frame rates remarkably improve the score of players. Moreover, it is interesting to note that the improvement is significantly more pronounced at lower frame rates, and we can see that the benefits plateau therefore beyond 60 FPS (p<.05)!

Constructed example, after:

> Figure 4 shows score for all users averaged across all rounds with 95% confidence intervals. The x-axis is frame rate (f/s) and the y-axis is score. From the graph, score rises sharply from 15 f/s to 60 f/s and then flattens, with a difference of about 2 points between 60 f/s and 120 f/s. A one-way ANOVA confirmed a significant effect of frame rate on score, F(5, 480) = 12.40, p < 0.001.

Changes made (each tied to a rule):
- Removed the `as can be seen in Figure` opener; the figure is the subject (FIG-REF-002; 8.2).
- Replaced `clearly demonstrate` and `remarkably` with a measured endpoint pattern (2.5, 8.3).
- Removed "Moreover," "therefore", `it is interesting to note` (4.2 rules 5 and 9, 3.2 rule 12).
- Replaced "FPS" for frame rate with "f/s" and put a space before units (NUM-UNIT-001; 6.2).
- Wrote the test as in module 03 with a leading zero (NUM-STAT-001; 6.1 rule 7).
- Removed the exclamation mark (VOICE-PUNCT-002).
- Added the axis sentence, ending near 4 sentences, 70 words (2.2).
- Cut `we can see`: no "we" with a perception verb (2.3 rule 3).

### 10.2 Related-work paragraph

Constructed example, before:

> A rich body of literature has delved into how frame rate affects gaming. {Surname1} et al. [1] leveraged a comprehensive framework to explore player behavior and, notably, discovered that frame rate plays a crucial role in shaping performance, while {Surname2} and {Surname3} [2] further highlighted the importance of latency, which is also pivotal.

Constructed example, after:

> {Surname1} et al. [1] studied the effects of frame rate on player performance in a first-person shooter. They found that performance saturated at about 60 f/s (16.6 ms frame time). {Surname2} and {Surname3} [2] examined input latency in the same genre. They observed that latency of 100 ms or more reduced score.

Changes made:
- One study per 1-2 sentences, author first, a second sentence beginning "They" (8.1).
- Past tense for the student (2.4); the advisor version would use "study ... and find".
- Removed delved, leveraged, comprehensive, notably, crucial, pivotal, highlighted the importance (module 10; 7.5).
- Removed the `rich body of literature` opener; the paragraph opens with the first citation (3.2 rule 9).
- Gave the frame time next to the frame rate (6.2 rule 3).
- Split a 46-word sentence into 4 sentences of 12-18 words (2.1).
- Removed `which is also` (7.2: which).

### 10.3 Limitations paragraph

Constructed example, before:

> It should be noted that this study is not without limitations. Firstly, our findings may potentially be limited in terms of generalizability because we only utilized one game. Furthermore, we didn't investigate a plethora of other factors that could potentially have influenced the results.

Constructed example, after:

> A limitation of our study is that we tested only one first-person shooter game. Results from this game may not generalize to other genres, where frame rate could interact differently with gameplay. Another limitation is that rounds were 1 minute long, which was deemed long enough in pilot tests, but in actual games, players may become acclimated to a given frame rate. Finally, we collected only two QoE measures.

Changes made:
- Opener `A limitation of our study is that ...`, then `Another limitation is ...`, then `Finally, we collected only ...` (8.4 rule 4).
- Removed `It should be noted`, `not without limitations`, `Firstly`, `in terms of generalizability`, `utilized`, `plethora`, "Furthermore" (4.2 rule 9; module 10).
- Removed the contraction "didn't" (VOICE-PUNCT-003).
- One hedge per clause: may, could (8.4 rule 2).
- Added the design choice, then the pilot justification, then the may-consequence (8.4 rule 6).
- Numbers: "1 minute" and "two QoE measures" follow 6.1 rule 1.

## 11. Checklist with numeric targets

Run this on a finished section or paper. Counts scale with word count W (use W / 1000 as the multiplier). Items marked (R) are ClayValuator rules.

Sentences and paragraphs
1. Mean sentence length 18-25 words. Fix: split any sentence over 41 words; about 1 sentence in 7 is 8 words or fewer.
2. Longest tenth of sentences begins near 33 words; none exceeds about 45.
3. Paragraphs 60-75 words and 3-3.6 sentences on average; none over 117 words; 10-30% single-sentence.
4. Passive clauses about 24% (19-28%); passive in methods and procedure, active in results.
5. Flesch reading ease 37-44; grade 11-14.

Person
6. "I" count = 0. "you", "your" count = 0 (R VOICE-PERS-001).
7. "we" 1.2-3.5 per 1k; "our" 1.5-6.7 per 1k; together 3-10 per 1k. "We" subjects only for what the authors did or decided (R VOICE-PERS-002).
8. "it" 0.8-3.1 per 1k; openers "It is" or "There is" under 1 per 100 sentences.

Openers and transitions
9. Per 100 sentences: "The" 11-21, `This/These` 5-9, prepositional 9-12, "Our" 0.5-4, "We" 0.5-6, transition adverbs 2-5, subordinators 1-5, participles 1-5.
10. "However" 0.5-1.8 per 1k; "Thus" under 0.5 per 1k; "Therefore" 0; "While" 1.6-3.2 per 1k; "Also" inside clauses 0.7-3.5 per 1k; "Overall" or "In short" in a summary paragraph only.
11. No sentence opens with Moreover, Furthermore, Additionally, In addition, Notably, Importantly, except in Limitations.
12. No sentence begins with a digit, a label and colon (R VOICE-PUNCT-006), or a question (R VOICE-PUNCT-007).

Hedges and modals
13. Hedges 7-13.5 per 1k; boosters 0.6-2.5 per 1k; modals 4.8-9.6 per 1k; "very" at most 2 per paper; "will" 0 outside quoted material.
14. Every inference sentence has one hedge; no stacked hedges.
15. Reporting verbs 21-31 per 1k in the related-work section's paragraphs.

Citations
16. 3.7-5.8 citations per 1k overall; none in abstract or Discussion; related-work paragraphs lead with the surname.

Punctuation
17. Em dash count = 0 (R VOICE-PUNCT-001). Spaced en dash asides 1.7-6.7 per 1k; aim for 2-3 per 1k, the rate of the 2026 papers.
18. Semicolons 0.7-2.2 per 1k and at most 1 per paragraph (R VOICE-PUNCT-004). Colons 2.7-8.4 per 1k. Commas 46-60 per 1k. Parentheses 10-19 per 1k.
19. No exclamation marks (R VOICE-PUNCT-002), no contractions (R VOICE-PUNCT-003), no bold in prose (R VOICE-PUNCT-005).
20. e.g. and i.e. followed by a comma; no "etc."; Oxford comma in lists of 3 or more (at least 60%, aim 86%).
21. Double-quoted strings at most about 6 per paper, only for labels and borrowed anchor terms.

Numbers and units
22. Digit numbers 33-47 per 1k; small numbers 1-9 as digits about 70%, as words about 30%.
23. Frame rate "{n} f/s" always (R NUM-UNIT-001); "FPS" only as first-person shooter; Hz for refresh rate; "ms" with a space; "%" sign (R NUM-UNIT-003, NUM-UNIT-002).
24. p-values with a leading zero (R NUM-STAT-001); no `highly significant` (R NUM-STAT-002).
25. Participant count spelled out at the start of the abstract sentence; units repeated at both ends of a prose range; pair names `A vs. B f/s`.
26. Every figure called "Figure N", no "Fig." in running text (R FIG-REF-001), no `As shown in Figure N` opener (R FIG-REF-002), every figure referred to in text (R FIG-REF-003).

Lexicon
27. players / participants / users used as in 7.1; frametime one word in student prose; one name per construct.
28. Words from the anti table in 7.2 each appear at most once per 1,000 words: which, will, further, process, problem, human, model (general sense), information, available, real.
29. None of the module 10 banned words appear.

Final pass
30. Read the first word of every sentence in a section: no 3 identical openers in a row (except an axis-description run).
31. Read every paragraph's last sentence: it is a reading, a suggestion or a consequence, not a summary of the paragraph.
32. Run ClayValuator (module 11) and compare the measured profile above with the draft's features: each value inside its Student bracket, or documented as a deliberate exception.
