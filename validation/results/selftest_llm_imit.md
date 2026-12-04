# Style report: ../validation/generated/dev/llm_imitation/C-Conf-2023-cypress-23__imitation_sonnet.md

2696 words, 37 paragraphs; model `dev`; rules `None`

## Scores

| Profile | Score | 90% interval | Percentile among genuine papers |
|---|---|---|---|
| Blend (0.6 student + 0.4 advisor) | 22.4% | 10.1% - 35.6% | 0.0th |
| Student (first-author papers) | 5.6% | 1.6% - 10.7% | 0.0th |
| Advisor + lab (Claypool) | 47.5% | 19.4% - 73.1% | 6.7th |
| Advisor first-author only | 36.8% | 15.1% - 57.1% | 5.6th |

**Target not met**: blend_ge_95 = **no**, tokey_ge_90 = **no**, claypool_ge_90 = **no**, inside_genuine_band = **no**, copy_guard_ok = yes

Copy guard: **ok** (max containment 0.0072; 0 sentences ignored for scoring).

## Sections

| Section | Words | Blend | Student | Advisor |
|---|---|---|---|---|
| abstract | 155 | 8.7% | 0.0% | 21.7% |
| related_work | 362 | 3.8% | 5.0% | 2.0% |
| methodology | 779 | 17.3% | 1.7% | 40.8% |
| results | 776 | 28.7% | 2.7% | 67.5% |
| conclusion | 229 | 17.4% | 0.0% | 43.3% |

## What to change, in priority order

1. **[chunk]** Low-scoring passage: blend 0.01 (tokey 0.01, claypool 0.02).
   - Fix: sentences starting with 'We' (z=+4.6): Start fewer sentences with 'We'.; semicolons per 1k words (z=+4.3): Replace semicolons with periods.; 'we' per 1k words (z=+4.2): Use 'we' a little less; the authors also use 'this paper' and passive descriptions of procedure.
   - Where: 3.3 Pilot Data Gathering Study / 3.4 Just Dance Experiments / 4 Machine Learning Approach (paragraphs 13-20), starts 'Pilot data is not included in our analysis.'
2. **[chunk]** Low-scoring passage: blend 0.07 (tokey 0.06, claypool 0.09).
   - Fix: 'we' per 1k words (z=+5.0): Use 'we' a little less; the authors also use 'this paper' and passive descriptions of procedure.; second person ('you') per 1k words (z=+3.1): Remove 'you/your'; the authors never address the reader.
   - Where: 2.1 Exergames / 2.2 Implicit Indicators of Enjoyment and Interest / 2.3 Physiological Indicators of Enjoyment and Interest (paragraphs 8-13), starts 'Note, nearly all of these studies measure enjoyment with a q'
3. **[chunk]** Low-scoring passage: blend 0.28 (tokey 0.00, claypool 0.69).
   - Fix: no single feature stands out: compare word choice and sentence shapes with the exemplars
   - Where: 5.4 Machine Learning E-Score Classification Results / 6 Conclusion and Future Work (paragraphs 31-36), starts 'All of the classifiers do better than the majority-class bas'
4. **[chunk]** Low-scoring passage: blend 0.28 (tokey 0.04, claypool 0.65).
   - Fix: colons per 1k words (z=+4.0): Use fewer colons; write the list or explanation as a sentence.; parentheses per 1k words (z=+3.1): Use fewer parentheticals; move asides into their own sentence.
   - Where: 4.3 Machine Learning Classification / 5.1 Participant Demographics / 5.2 Sensor Data (paragraphs 20-31), starts 'We compared six classifiers: Naive Bayes, Support Vector Mac'
5. **[stat]** 'we' per 1k words: 9.27; tokey typical 1.34-3.99 (median 3.28), claypool typical 0.00-13.79 (median 2.84)
   - Fix: Use 'we' a little less; the authors also use 'this paper' and passive descriptions of procedure.
   - Where: whole document
6. **[stat]** commas per 1k words: 70.10; tokey typical 46.45-58.95 (median 56.97), claypool typical 34.61-62.62 (median 49.20)
   - Fix: Use fewer commas: split sentences or drop parenthetical clauses.
   - Where: whole document
7. **[stat]** 'we' per 1k words: 17.97; tokey typical 0.00-3.02 (median 1.62), claypool typical 0.00-20.94 (median 3.35)
   - Fix: Use 'we' a little less; the authors also use 'this paper' and passive descriptions of procedure.
   - Where: section: methodology
8. **[lexical]** 'we' at 9.97/1k words; the authors 2.6395/1k, other texts 9.6423/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
9. **[lexical]** 'e' at 7.89/1k words; the authors 0.1263/1k, other texts 0.6775/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
10. **[lexical]** 'it' at 6.65/1k words; the authors 1.9922/1k, other texts 3.5962/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
11. **[lexical]** 'features' at 4.57/1k words; the authors 0.1521/1k, other texts 0.6511/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
12. **[lexical]** 'participants' at 4.99/1k words; the authors 0.6976/1k, other texts 1.3311/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
13. **[lexical]** 'energy' at 3.74/1k words; the authors 0.0445/1k, other texts 0.3553/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
14. **[lexical]** 'learning' at 2.08/1k words; the authors 0.1048/1k, other texts 0.9236/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
15. **[lexical]** 'data' at 6.65/1k words; the authors 1.8144/1k, other texts 2.5333/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
16. **[lexical]** Common author words/phrases absent here: 'latency', 'delay', 'frame', 'fps', 'ms', 'performance', 'qoe', 'rates', 'round', 'rounds'.
   - Fix: Use them where they fit naturally (do not force them).
   - Where: whole document

## Passages (500-word chunks)

| # | Sections | Blend | Student | Advisor | Starts with |
|---|---|---|---|---|---|
| 0 | 1 Introduction / 2.1 Exergames | 47.5% | 17.3% | 92.9% | Regular physical activity reduces the risk of heart disease, |
| 1 | 2.1 Exergames / 2.2 Implicit Indicators of Enjoyment and Interest | 7.1% | 6.1% | 8.5% | Note, nearly all of these studies measure enjoyment with a q |
| 2 | 3.3 Pilot Data Gathering Study / 3.4 Just Dance Experiments | 1.3% | 0.8% | 2.0% | Pilot data is not included in our analysis. |
| 3 | 4.3 Machine Learning Classification / 5.1 Participant Demographics | 28.2% | 3.8% | 64.7% | We compared six classifiers: Naive Bayes, Support Vector Mac |
| 4 | 5.4 Machine Learning E-Score Classification Results / 6 Conclusion and Future Work | 27.8% | 0.2% | 69.3% | All of the classifiers do better than the majority-class bas |

## Statistical profile (largest deviations)

- 'we' per 1k words: 9.27; tokey typical 1.34-3.99 (median 3.28), claypool typical 0.00-13.79 (median 2.84)  
  -> Use 'we' a little less; the authors also use 'this paper' and passive descriptions of procedure.
- commas per 1k words: 70.10; tokey typical 46.45-58.95 (median 56.97), claypool typical 34.61-62.62 (median 49.20)  
  -> Use fewer commas: split sentences or drop parenthetical clauses.

## Vocabulary

- overused: 'we' 9.97/1k (authors 2.6395/1k)
- overused: 'e' 7.89/1k (authors 0.1263/1k)
- overused: 'it' 6.65/1k (authors 1.9922/1k)
- overused: 'features' 4.57/1k (authors 0.1521/1k)
- overused: 'participants' 4.99/1k (authors 0.6976/1k)
- overused: 'energy' 3.74/1k (authors 0.0445/1k)
- overused: 'learning' 2.08/1k (authors 0.1048/1k)
- overused: 'data' 6.65/1k (authors 1.8144/1k)
- overused: 'they' 4.15/1k (authors 1.1267/1k)
- overused: 'participant' 3.32/1k (authors 0.1593/1k)
- overused: 'whether' 2.08/1k (authors 0.178/1k)
- overused: 'approach' 1.66/1k (authors 0.3229/1k)
- absent author words: 'latency', 'delay', 'frame', 'fps', 'ms', 'performance', 'qoe', 'rates', 'round', 'rounds', 'network', 'adaptive'
