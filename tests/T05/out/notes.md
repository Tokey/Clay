# T05 notes: plan.yaml for the latency / compensation / target-motion study

## Decisions

- Type: full user-study paper (module 05, 3.1), CHI PLAY, student voice. Started from the Section 16 template.
- Concise: 9 figures and 3 tables (below the student medians 13 and 4; SKILL.md says prefer fewer). Table 1 is conditions, so it is cited first (3.3), Table 2 demographics (4.1), Table 3 the 25 vs 100 ms local-latency tests.
- Analysis order is Demographics, Player Performance, Player Experience (performance first, as in spikes-P and timing-Q), not the default experience first. Reason: the QoE results in facts.md depend on the elapsed-time results (correlation with first-hit time, QoE per compensation setting), so the reader needs performance first. Run-in headings (Latency Without Compensation, Latency Compensation, Local Latency, Target Motion) split the four IV blocks inside 4.2 (14.1 allows run-in headings for parallel items).
- Dropped: IN2 figure (none needed), ME4 cues, ME6 scoring (no facts), ME7b level rationale (no pilot rationale in facts), AN8 threshold (no acceptability item collected), AN9 behavior, 4.5 Summary, AB2. The elapsed-time CDF model (a, b, c) is left out to stay concise; data exist if a later pass wants a paragraph.
- Added ids: ME8b (compensation techniques; the study has two techniques to explain) and AN6b (QoE reuses the layout). ME8 kept as architecture.
- ME10 shrunk: round order is shuffled at random, so the Latin-square/session-ID template does not apply. ME11 has one questionnaire item, not two.
- RW5a (model study) is optional, kept only if the .bib has such a study; the facts supply no related studies at all, so every RW paragraph is `facts: []` except RW3 (own prior work: equal local/network effect, CS:GO bot motion) and positioning.
- Result keys are invented (dotted names: perf.*, qoe.*, demo.*, latency.*, participants.n). Fact refs use the facts.md headings.

## Module gaps (unclear, silent or contradictory)

1. Section 16 header says "4,740 words with optional, 4,460 without", but the template rows sum to about 4,5xx; the totals do not match the listed budgets (module 05, 16). Also template comments say methodology "19 prose paragraphs + 2 list items" while the rows hold fewer.
2. 16.1 rule 5 says figures 12 and tables 4; SKILL.md default says "fewer figures"; Section 3.1 gives no figure count. I chose 9 and 3 (16.1 rule 5, SKILL defaults).
3. Methodology paragraph target (20-26, 3.1 table) assumes bullets and lead-ins count (1.3), but the template rows total about 17 prose + list items. The 1.3 note says plan.yaml keeps them apart; the paragraph-count check in 17.8 does not say which count applies.
4. Section 9.4: no guidance on how to order moves when one DV block contains several IV families (here four). I repeated AN3/AN6/AN4/AN5 with letter suffixes. 17.8 says "moves in order" without a rule for repeats.
5. Section 9.1 says "named after the measure" (14.3 rule 3) but this study's results are organized by IV; run-in headings were my fix. Not stated for IV-heavy studies.
6. Template ids AB2 and IN7 are skipped silently; unclear whether the move list expects them present or "deleted"; 16.1 rule 2 implies deleted.
7. 16.1 rule 3 gives Methodology 1,300-1,800 but the module 11 check is "within 15% of its budget" per paragraph; my added paragraphs have no template budget (ME8b 110 words was set by judgment).
8. Section 8.7 ME16 requires an adequacy verdict ending the subsection, but facts.md gives no check of the added latencies; the paragraph is written on the base 22 ms only. Contradiction between "invent nothing" and the mandatory verdict.
9. Section 12 CO6 requires 2-4 future directions "each with a means"; facts.md has none, so the paragraph is a [FACT] placeholder or must derive from limitations.
10. Section 6 IN1/IN3 need context and cites; facts.md has no market or trend facts, so these rows rely on placeholders.
11. 14.3 rule 2 gives title-case "Impact of {IV} on ..." but Section 4 (title) is omitted from the bundle; the title was chosen from the template string.
12. Section 7.1 says RW7 ends the section, but 3.1 shows the subsection 2.3 holding RW6+RW7; consistent, but "1-sentence map" (3.1 diagram) vs RW0 "section signpost" naming differs slightly.
13. The abstract template (16) says "no numbers except N" while facts.md's N (39) is a Result, so the key `participants.n` is cited in the abstract.
14. Ambiguous facts: "QoE with both improves from about 3.25 to 3.75 at 25 ms local latency" (plan flags it).

## Counts per section (plan vs module 05 bands, median [10th-90th], student n = 10)

Words are plan budgets. Corpus paragraph counts include bullets and lead-ins (1.3), so methodology is lower here.

| section | my paragraphs | my words | band paragraphs | band words |
|---|---|---|---|---|
| Abstract | 1 (6 sentences) | 150 | 1 [1-1] | 147 [112-169] |
| Introduction | 7 | 605 | 9 [5-11] | 765 [380-886] |
| Related Work | 12 (11 without opt) | 790 (730) | 17 [9-34] | 1,037 [702-1,988] |
| Methodology | 17 prose + 1 list item | 1,390 | 22 [16-43] | 1,330 [863-2,511] |
| Analysis (Results) | 12 | 880 | 14 [7-20] | 856 [339-934] |
| Discussion | 3 | 330 | 4 [3-18] | 316 [220-1,381] |
| Limitations | 4 | 280 | 3 [2-5] | 281 [206-336] |
| Conclusion | 4 | 325 | 5 [2-6] | 375 [201-470] |
| Body total (Introduction to Conclusion) | 59 | 4,600 (4,540 without opt) | | 4,459 [2,194-6,795] |

Figures: 9 (band median 13 [3-23]). Tables: 3 (median 4 [1-6]). Every section is inside the 10th-90th band; Section 3.1 target bands (paragraphs): Introduction 6-9 ok (7), Related Work 10-14 ok (12), Methodology 20-26 below (17, or 18 with the list item), Analysis 9-15 ok (12), Discussion 3-4 ok, Limitations 3-5 ok, Conclusion 4-5 ok.
