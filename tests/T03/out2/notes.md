# T03 notes (out2)

## Decisions
- Cleaning: dropped P07 (6 of 15 rounds, level 200 never played) as an incomplete session; dropped 2 rounds with 0 clicks (P12 r9, P21 r4; accuracy undefined, score 0). N = 25, 373 rounds. No cause stated for the zero-click rounds (hard rule 1).
- Unit of analysis: participant x level mean of rounds; accuracy = per-round hits/clicks, averaged per participant.
- Family: baseline contrasts (0 vs each level), 4 per measure, 12 total, Bonferroni; QoE analysed with the ANOVA package (3 rounds per cell), not Friedman. Omnibus = RM-ANOVA by hand; Mauchly and GG epsilon computed (sphericity held, so no correction).
- Testbed: base = mean measured latency at 0 ms; deviations of achieved added levels <= 0.7% of the level (assert < 1%).
- Fits: linear through the 5 means per measure; slope per 100 ms (comparison entries).
- Tables 1-2 and the figure floats are in results.tex; testbed, participants/exclusions and the limitation sentence are in Results with comment lines naming Methods and Limitations.
- Every p < 0.001 in Table 2, so no Sig. column (4.10) and no bolding.

## Module gaps (section numbers)
- 2.1 / 5.1: Achieved frame rate cannot be checked (no frame-rate log); module does not say what to do when the logs hold only latency. Nothing reported for 144 f/s.
- 2.2: A round with zero clicks (logging failure vs. a genuine zero) is not covered; no rule for QoE of a removed round. Dropped the whole round.
- 2.2 vs 2.4: whether a participant with a single level missing is excluded or kept is not stated; P07 lacked a level entirely, so excluded.
- 2.6: Contrast family choice (baseline vs adjacent) is left to the author; no guidance for the omnibus df when sphericity holds beyond the inferred line. Reporting Mauchly when it passes is not said (module only requires it on violation); a one-clause mention was added.
- 3.2: Entries for a design constant (alpha_bonferroni) and a count of surviving contrasts have no kind that fits well; used "design" and "count". No min/max fields, so min/max got their own entries. "p" and "df" on fit entries (regression df) not defined in the schema contract.
- 3.5: Rounding of means by DV: "one decimal for points" is not stated; score with SD 80.5 printed to one decimal. Mean differences of QoE print as -0.5 with one decimal, which loses precision for a rating.
- 4.10: Table of contrasts says Sig. column dropped when all p < 0.001, but the dz column rule for every row significant is only implied.
- 5.1 / 5.2: Where the omnibus F goes when the analysis paragraph follows the roadmap versus in the significance subsection: both are allowed; I put F in each measure paragraph and the contrast family in the significance subsection.
- 5.5: Gender category "non-binary" has no template; used "1 non-binary". No reaction-time data, so omitted.
- 6.5: Magnitude-word bands apply to "endpoints, adjacent pair or baseline"; bands for percent changes only, not for dz (4.4 gives the dz labels; "large" used once in prose).
- 4.9 vs checker: sentence-initial spelled numbers ("Twenty-six") are not matched to entries by the checker.
- Captions: module 04 is not in the bundle; used the router's "fragment, then one sentence" form.

## Deviations
- Figure PDFs do not exist (as instructed); only floats with \includegraphics.
- main.tex uses article class, so \columnwidth equals text width.
