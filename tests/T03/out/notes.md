# T03 notes (synthetic data)

## Exclusions
- P07: 6 of 15 rounds, never played 200 ms (Step 2, incomplete session). Whole session dropped (6 rounds). N = 25.
- 2 rounds (P12 round 9, P21 round 4) with 0 clicks and 0 hits: no play recorded, dropped (accuracy is also undefined). 373 rounds analyzed.
- The module's z-score and fixed cut-off rules were not triggered; no other trimming.
- Demographics are computed for the 25 analyzed participants (P07, the one non-binary participant besides P19, is excluded).

## Choices
- Unit: per-participant mean per level (Step 4); accuracy = mean of per-round hits/clicks.
- Omnibus: one-way within-subjects ANOVA per measure (QoE, score, accuracy); Mauchly and Greenhouse-Geisser epsilon computed by hand; sphericity held, so uncorrected df (4, 96).
- Contrast family: baseline (0 ms vs each level), 4 per measure, Bonferroni; reported as alpha = 0.0125 (not corrected p). Chosen because the question is the first level that hurts.
- Friedman on QoE added as a robustness check because QoE is a bounded rating.
- Linear fit through 5 condition means per measure with R2 and regression p (df = 3).
- Reconciliation asserts of 3.6 run at the end of analyze.py. Check 7 (achieved within 1% of design) was applied to measured latency minus the 0 ms baseline.

## Module gaps and contradictions
- 2.1 and 3.6 item 7: the manipulated variable is added latency but the logs hold end-to-end latency (base + added); the module gives no rule for a base offset. I subtracted the 0 ms mean.
- 2.11 vs 1.4: bounded rating gives Wilcoxon or Friedman, the default package says ANOVA plus paired t on per-participant means. I used the default and added Friedman.
- 3.5 (percentages whole when 10 or above) vs 4.6 (two decimals for proportions): I used one decimal for accuracy percentages.
- 4.2 says state alpha once and again in the first test sentence, and to pick corrected alpha or corrected p; I put alpha = 0.0125 in Analysis Method only and did not repeat it at the first test.
- 4.1/4.3 give "t(df) = x.xx with sign kept"; no rule for the minus sign in LaTeX (I used math $-$).
- 4.10 table of contrasts: all p < 0.001, so the p and Sig. columns carry no information; the module does not say when to drop them.
- 2.7: effect labels for ANOVA eta2p have no bands; I gave eta2p without a label.
- 5.1 lists no place for the analysis-method paragraph; 2.6 says the paper states the family size and alpha. Placed as its own subsection with a "normally in Methods" comment.
- 5.5: reaction time is listed but the data have none; I wrote that it was not measured (the module does not say how to handle a missing item).
- 2.3: no rule for a measure that is a game-specific rate beyond accuracy; score defined from the README rule (10 per hit, minus 2 per miss), taken from facts.md.
- 6.5 bands are relative change between endpoints; for QoE at 50 ms alone (10%) I used "noticeably" for a single pair.
- No Section 2.9 or 2.10 (bundle omitted): thresholds and the secondary analyses were not done.
- The "Summary" paragraph (5.1 item 10) should answer research questions, but hard rule 7 forbids numbered RQs and none were given; I wrote a plain summary.

## Checker
- check_paper.py on the folder reports 0 errors, 1 warning ("Results has almost no text", because all text is in subsections), 1 info. It does not follow `\input{sections/results}` for the numbers check: injecting a bogus number into sections/results.tex was not flagged. In a scratch copy with the section text inlined into main.tex, a bogus number was flagged and the real text gave 0 errors. I also verified every printed number by hand against results.json.
- No figure files exist (test has none); figure floats refer to figures/qoe_latency.pdf and figures/performance_latency.pdf.
