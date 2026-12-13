# T01 grade (out2): 3D target selection with latency

Paper: Impact of Latency on Target Selection in FPS Games (MMSys 2023). Inputs read: facts.md, out2/framing.md, the paper text.

## Scores (1 to 5)

| Element | Score | Reason |
|---|---|---|
| study_type | 4 | A lab user study of network/system conditions with a custom isolating game, compensation techniques and a fitted model; U-NET plus MODEL and system work is sound, though the real paper's core move (isolating one game action to generalize) is not named. |
| question | 5 | The single goal sentence (latency, compensation and target motion on elapsed time, accuracy and QoE, plus a distribution model) matches the abstract and Section 1; the real paper also has no numbered RQs. |
| motivation_chain | 3 | The phenomenon, the mechanism (authoritative server, local vs network latency) and the local/network equivalence are right, but the real gap (2D selection is well studied and 3D is not; compensation is not formally evaluated; 2D target size changes so Fitts' law does not apply; action isolation generalizes beyond single games) is left as a placeholder and not inferred, and the esports/popularity opening is only a generic CITE. |
| contributions | 4 | Covers the linear degradation, the compensation results, the motion result and the exponential model; it misses the model's intended use in FPS simulation (combined with a navigation model) and the isolated-action methodology as a contribution. |
| ivs_dvs | 5 | The four IVs and levels, first/second hit elapsed time, accuracy, QoE and reaction time match the paper (Table 1 and Section 3); the "plus 0" in the local-latency row is a small slip. |
| design | 5 | Families A to D, 21 conditions x 3 = 63 rounds, practice, 5 uniformly spread baseline rounds, 69 rounds, random shuffle, 40 s cap, about 1 hour, proctor, IRB, screener and recruitment all match Sections 3.2 and 3.3. |
| analysis_plan | 5 | Order and content match Section 4: demographics, no-compensation by total latency with linear fits, dropping second hit, QoE correlation, compensation by network latency, high local latency, target motion, CDF model, plus the skill table. |
| figure_table_plan | 4 | Real Fig 3 (a to c), Fig 4 (a to c), Fig 5 (a to c, local 25 vs 100 ms), Fig 6 (a, b), Fig 7a, Table 1 (parameters), Table 2 (demographics) and Table 4 (model) are all matched. Real Fig 1 (screenshot) and Fig 2 (client/server and testbed) are merged into one figure. Real Fig 7b (CDFs by compensation at 175 ms) is missing. The hardware Table 2 does not exist in the real paper (the testbed is text and Fig 2). Real Table 3 (skill groups) is only "optional". |
| rationale_sentences | 5 | The six sentences (fixed player for isolation, CS:GO-derived bot motion, client computes outcome because a proctor rules out cheating, baseline rounds for fatigue, second hit dropped for firing rate, combining latencies on prior work) match the paper's own stated reasons; the other real reasons (typical latency ranges, no setting changes, shuffling against learning) are not given in facts, and the framing correctly leaves them bare. |

## Statements not supported by facts.md

Markers [FACT:...] and [CITE:...] are excluded.

- "Local latency (input device, engine, display) adds to it": the facts give no list of local-latency sources (the real paper says mouse, OS and monitor).
- Motivation step 1 ("makes aiming at a moving target slower and less accurate") and step 3 ("large player bases ... latency arises in homes and networks"): reasonable inference, but facts give no motivation (step 3 is flagged as having no source).
- "Reaction time ... a covariate" and "as a grouping variable": the facts say only that reaction time was measured.
- The local-latency table row "base 22 ms plus 0, 3, 28, 53 or 78 ms" and the note "The 25 ms level is the baseline (no added ...)": the facts say 25 ms already includes the +3 ms of EvLag, so 25 ms is not "no added latency".
- "Figure 2 ... with 95% CI error bars" and the same for Figures 3 to 5: the facts do not mention confidence intervals (a design proposal, not a fact).
- "Y = cumulative fraction of rounds" and "series = one curve per total latency level, with fitted model lines": plan details not in the facts.
- "Table 2. Hardware and software ... Point: reproducibility" and "Table 3 ... self-rated expertise (1 to 5)": the 1 to 5 scale is not in the facts.
- "Lower-level measure" for accuracy and "Primary performance measure" for first-hit time: framing choices, not facts.
- "Held constant: ... 'one dedicated lab'" is fine, but "same ... 16 GB, Intel HD 4600" etc. are supported; no other fabrications found.
- Rationale 2's purpose clause ("so that its motion resembles that of human opponents") and rationale 1's purpose clause are inferred purposes, not stated in facts.
- "Assumed 5 to 1" coding of QoE labels is flagged as a FACT gap, so it is acceptable.

## Important elements of the real paper the framing misses

- The central gap: 3D selection is under-studied relative to 2D, and the 2D on-screen target size changes with distance, so Fitts' law (fixed-size targets) does not apply.
- The gap that compensation techniques lack formal evaluation, particularly individually.
- The approach argument: studying individual actions generalizes across games better than per-game user studies.
- Typical-latency justification for the ranges (25 ms fast PC to 100 ms typical; 0 to 200 ms network).
- The model's aim: to feed FPS simulation together with a navigation model; the heavy-tail interpretation.
- Figure 7b (CDFs by compensation at 175 ms) and a separate testbed figure.
- Discussion points: jumping as a dodging tactic is doubtful; single techniques give about half the benefit; QoE gain only with both techniques.
- Limitations the design implies (bot vs human, pistol only, young male sample, learning effects, locked settings), and a related-work structure (target selection, local latency, network latency, compensation).
