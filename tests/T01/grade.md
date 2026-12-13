# T01 grade: 3D target selection with latency (MMSys 2023)

## Scores (1-5)

| Element | Score | Reason |
|---|---|---|
| study_type | 4 | A user study on network and local latency with a model as a secondary output matches the paper; the extra "measurement check" is a minor over-split. |
| question | 4 | It covers the real question (latency, compensation and target motion effects on 3D selection performance and QoE, plus a model). It leaves out the 2D versus 3D framing and the action-level, simulation-oriented purpose. |
| motivation_chain | 3 | It has a plausible phenomenon, mechanism and compensation chain. The real gap (2D selection is well studied, 3D with changing on-screen size is not, compensation is barely evaluated, and an action-level model can generalize across games) is absent and replaced by [FACT] placeholders and a guessed "missing comparison". |
| contributions | 4 | The user study, the linear latency costs, the compensation results, the motion result and the CDF model all match. It omits the stated use of the model for FPS simulation and the heavy-tail point. |
| ivs_dvs | 5 | All four IVs and levels, the derived total latency, and the DVs (first and second hit time, accuracy, QoE, reaction time and demographics) match the paper. |
| design | 5 | The within-subjects design, conditions A to D (3, 12, 3 and 3), 3 repetitions, 63 + 1 + 5 = 69 rounds, random shuffle, baseline rounds and the 40 s limit all match. |
| analysis_plan | 4 | The order matches the real one: demographics, no compensation, compensation, local plus network, motion, then models. Linear fits with R² and p, the QoE correlation and the CDF model with R² and RMSE are all present. It omits the skill-group table definition (FPS self-rating 1-2 / 3 / 4-5) and says nothing about the compensation CDF (Fig 7b). |
| figure_table_plan | 3 | The content is mostly covered, but the structure differs from the paper's 7 figures and 4 tables. See the item-by-item comparison below. |
| rationale_sentences | 4 | The six sentences use real reasons from the facts (baseline rounds for fatigue, CS:GO-derived motion, fixed position to isolate selection, total latency from prior work, proctor and cheating, second hit dropped for firing rate). They omit the latency-range rationales (25 ms fast gaming PC to 100 ms typical PC; 0 ms LAN to 200 ms slow Internet) and the "client-side prediction is independent of the opponent" argument. |

## Item-by-item figure and table comparison

- Figure 1 (screenshot): matched, as the framing's Figure 1.
- Figure 2 (client and server configuration / testbed): partly matched. The framing makes it a latency-compensation timeline and puts the hardware in a table instead.
- Table 1 (experimental parameters): partly matched. The framing's Table 1 is a condition-set design table, which is similar in purpose.
- Table 2 (demographics): matched, as the framing's Table 3.
- Table 3 (skill vs first-hit time and QoE): the framing has it only as an optional scatter (Figure 12), where the paper uses a table.
- Figure 3 (a: elapsed time, b: accuracy, c: QoE vs total latency): matched in content, but the framing splits it into Figures 3, 4 and 5.
- Figure 4 (a, b, c vs network latency by compensation): matched, as the framing's Figures 6, 7 and 8.
- Figure 5 (a, b, c at 25 vs 100 ms local, 100 ms network): matched, as the framing's Figure 9.
- Figure 6 (a: time, b: accuracy by motion): matched, as the framing's Figure 10.
- Figure 7 (a: first-hit CDFs by latency, b: CDFs by compensation at 175 ms): half matched. The framing has only Figure 11, with no compensation CDF panel.
- Table 4 (model parameters): matched, as the framing's Table 5.
- Extras with no counterpart in the paper: a hardware table, a linear-fit summary table, and a separate skill figure.

## Statements in framing.md that facts.md does not support (invented)

- "Stakes: players, game developers, and system developers such as cloud game platforms": no audience or cloud-gaming link is in the facts.
- "players of first-person shooters and other online games aim at moving targets, and target selection (shooting) is a fundamental action in many genres" (broad-context claim, not in the facts).
- "Local latency comes from input device, game and display": the source breakdown is not in the facts. Only the mouse-to-screen measurement and EvLag are given.
- "Delay ... makes aiming slower and less accurate and lowers the player's rating" is stated as background fact. The facts report it only as a result.
- "The likely form ... is a missing comparison: compensation techniques alone and together, under both latency sources, with target motion controlled": a guessed gap, hedged but not supported.
- Reaction time labelled a "covariate": the facts only say it was measured.
- "Figure 2 ... client-server timeline (diagram)" with series "no compensation, self-prediction, time warp": the figure content is invented. The facts only describe the client-server architecture.
- Planned tests and displays that the facts do not give: "95% CI" on all means, "slope" columns, "test for stationary vs moving", and a "baseline-round consistency and fatigue check across the session" as an analysis step.
- The Figure 5 plan says QoE "only weakly tracks elapsed time", an interpretation of R = -0.32.
- "advisor-led variant may apply": speculation about the paper's voice, drawn from the skill rather than the facts.

## Important elements of the real paper the framing misses

- The core gap: 2D selection is well studied, but 3D selection (where the on-screen target size changes) is not. Fitts' Law does not cover changing-size targets, and there is little formal evaluation of individual compensation techniques.
- The action-level approach: isolating one action generalizes across many games, so user studies per game are not needed. The model is meant to combine with a navigation model to simulate FPS play.
- The venue is MMSys, and the paper has a Related Work section in four areas: target selection, local latency, network latency and compensation techniques. The framing plans no related-work structure.
- The latency ranges are justified by typical systems (25-100 ms local, 0-200 ms network).
- The headline quantitative results: about 2 s more elapsed time and 0.4 lower QoE per extra 100 ms, with players able to "perform and feel as if there is no network latency" under both techniques.
- Elapsed-time distributions are heavy-tailed, and the tails grow with latency.
- The discussion points: jumping casts doubt as a dodging tactic, each technique gives about half the benefit of both, and individual techniques give little QoE benefit.
- Demographics skew young and male, which is stated as a limitation, along with the single weapon, the bot opponent and no customized settings.
- Table 3's skill grouping from FPS self-rating, and Figure 7b (CDFs by compensation).
