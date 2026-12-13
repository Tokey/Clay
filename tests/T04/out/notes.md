# T04 notes

Data: 381 rounds, minus P07 (6) and 2 zero-click rounds = 373 rounds, 25 participants; averaged per participant per level (n=25 per level). Accuracy = 100*hits/clicks (my definition; the README has no accuracy column).
Script: make_figures.py. Figures: qoe_latency (R1 + fit_line), performance_latency (two panels), qoe_vs_score (R8, two continuous measures).

## Checklist per figure (all viewed as PNG)
Common, passed: clayplot student style; x ticks at 0/50/100/150/200; x label "Added Latency (ms)"; one y-axis; no title; no grid; capped CIs on means; vector PDF + PNG; filenames; caption fragment + stats sentence, final period; \Description does not repeat caption; floats after citation, [t].
- qoe_latency: green single series, no series legend (legend holds only the fit); y 1-5 integer ticks; "QoE" label. Fix: fit line was hidden under the data line (and legend "R2 = 1.00" rounded up from 0.998); raised zorder, thickened to 1.5, label "Linear fit, R2 = 0.998".
- performance_latency: blue (PERF) both panels; separate y per panel (Q5); score y from 0, accuracy 0-100 (Q4); no legends. Panel titles not used (Q7); caption says left/right (R7). Accuracy panel looks flat because of the fixed 0-100 range; kept per Q4. Printed size per table at textwidth is roughly 7.6/9 pt.
- qoe_vs_score: green points, black dashed fit, legend R2 only; y 1-5. Binned means have no CI bars (G1/Q2 conflict, see gaps). Not N/A: fit through ten binned means stated in caption.

## Module gaps
- 3 / R1: no row says how to add a fit line to a line_ci figure; I used fit_line on the summary means. fit_line's default label "R2 = 1.00" rounds misleadingly; module gives no decimals rule for R2.
- 8 R8 vs Q2/G1: binned-mean scatter has no error bars, yet Q2 says every plotted mean carries a CI. Unclear whether R8 is exempt. Also the caption form for scatter is not in 10.4 (I wrote my own).
- 6/8: not stated how to pick the legend location when fit_line is the only legend entry; cp.line_ci(by=None) makes no legend, fine.
- 3/8 two DVs: decision table says panels (a)-(d) with subcaptions, but Q5 and 10.4 only speak of left/right for the same DV; for different DVs I used left/right in the caption, one \includegraphics, not subfigures.
- 8 header lists columns spike_ms/success/qoe; this data has others; accuracy must be computed, module is silent on where (module 03).
- 5.2: single-column widths given as "about 5.5 in, check"; the real text width is unknown here.
- Accuracy panel: Q4 forces 0-100, which flattens a 10-point drop; the module has no guidance for that tension.
- The 10.2 "Mean with 95% confidence interval." form for fit/binned caption is unspecified.

## Deviations
- Binned scatter without CI (see above).
- Caption of qoe_latency adds a fit clause beyond the two-sentence form (allowed by 10.2 item 3).
