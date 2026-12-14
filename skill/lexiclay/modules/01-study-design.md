# Module 01: Study design and the thinking process

Purpose: tell an agent which kind of study a project is, and walk it from phenomenon to question, IVs, DVs, protocol, analysis and figures.
It covers the decisions made before any prose is written, and the sentences these authors use to justify those decisions.
Section order, voice, statistics detail, figures and related work live in modules 05, 06, 03, 04 and 08; this module only points to them.

Source base: 5 student first-author papers read in full (the 2026 TOMM frame-rate journal paper, the 2026 FDG platformer spike paper, the 2025 QoMEX Lead Rush tool paper, the 2024 FDG demo, the 2024 MS thesis), 7 more student papers known by study type only, 4 advisor or lab papers read in full (CHI 2023 frame variation, ISM 2016 delay model, IMC 2022 game streaming, WNS3 2018 BBR'), 11 more known by study type only, and the advisor's one-page recipes. Counts such as 3 of 5 refer to those full reads. Student papers: n = 10 in the corpus statistics. Advisor papers: n = 14. Lab papers: n = 65.

## Contents

1. Taxonomy: the study types and how to tell which one a project is
2. The shared thinking pipeline (phenomenon to analysis)
3. Recipes by type
   - 3.1 User study on a network or system condition (latency, delay, fairness)
   - 3.2 Frame-rate, frame-time and stutter study
   - 3.3 Testbed or research game paper
   - 3.4 Demo paper
   - 3.5 Measurement or crawler study
   - 3.6 Model or analysis paper
   - 3.7 Journal extension
   - 3.8 Thesis
4. Choosing and justifying design parameters (levels, DVs, rounds, practice, order, N, session, constants, pilots)
5. Design-rationale sentences (decision, reason, templates)
6. Protocol reporting (recruitment, compensation, IRB, demographics, hardware, scales)
7. Worked examples from five papers
8. Scoping and hedging claims
9. Gaps in the student corpus that a new draft should close
10. Checklist an agent can run

---

## 1. Taxonomy: the study types and how to tell which one a project is

Papers by these authors are usually a combination of two or three types. The primary type decides the paper's spine; the secondary types decide which short subsections are added (a testbed check, a model fit, a cross-study comparison). Name the primary type in your plan before writing anything (see plan.yaml in the skill).

### 1.1 The types

| Code | Type | What the paper delivers | Human participants | Typical length and venue (from the bundle) |
|---|---|---|---|---|
| U-NET | User study on a network or system condition | Effect of added delay, jitter, latency difference or load on performance and QoE, and of techniques that counter them (latency compensation, adaptive delay) as a second factor | yes, 23 to 44 in the full reads | full paper, 6 to 10 pages (FDG, MMSys, CHI, ISM) |
| U-FPS | Frame-rate or frame-time study | Effect of frame rate, frame-rate variation or injected stutter on performance and QoE | yes, 31 to 44 | full or short (NOSSDAV, QoMEX, FDG, i3D, TOMM) |
| TEST | Testbed or research game paper | A purpose-built game or harness, its configuration and logging, often a released dataset | optional (illustrative study) | short, about 3 to 4 pages (QoMEX short) |
| DEMO | Demo paper | A running system that visitors try, plus a one-table summary of the companion paper | no new study | 2 pages (FDG demo) |
| MEAS | Measurement or crawler study | Black-box or simulated measurement of systems or traffic | no | short to full (IMC, GEM, WNS3) |
| MODEL | Model or analysis paper | A regression or analytic model fit to study data, or to pooled data from earlier studies | uses data from user studies | full (ISM, CHI, MMSys) |
| JEXT | Journal extension | A conference or workshop paper plus new analysis and a cross-study comparison | same data | journal (TOMM) |
| THES | Thesis | Several linked studies plus the system built for them | yes | thesis chapters |
| EDU | Course or education paper | A course design and a descriptive evaluation (grades, survey) | students | one journal paper, advisor only |

Combinations seen in the bundle:
- Student 2026 TOMM paper: user study + journal extension + system work (bespoke game, latency measured with a hardware analyzer).
- Student 2026 FDG paper: user study + a small instrumentation check (camera measurement of spike duration and input latency).
- Student 2025 QoMEX Lead Rush paper: tool paper + system work + a short re-analysis of an earlier user study.
- Student 2024 FDG demo: demo + a one-table summary of the companion user study.
- Student 2024 MS thesis: system work + two user studies + a replot against one prior study.
- Advisor/lab CHI 2023 paper: user study + measurement (frame-time logs, camera latency check) + model (regressions on condition means).
- Advisor ISM 2016 paper: user study + model + a small measurement (base delay by camera).
- Advisor/lab IMC 2022 paper: pure measurement study.
- Advisor WNS3 2018 paper: system implementation + simulation measurement.

### 1.2 How to tell which type a project is

Run the questions in order and stop at the first yes for the primary type.

1. Do you need people to play or use something and then rate or be scored? If yes, the primary type is a user study. Go to Q2. If no, go to Q4.
2. Is the manipulated factor a network or system delay, latency difference, load or fairness condition? U-NET. Is it frame rate, frame time, frame-rate variation or stutter? U-FPS.
3. Is the point of the paper to hand other researchers the game or the data, with the study only an illustration? Then primary type TEST, secondary user study.
4. Is the paper two pages and meant to be shown at a booth with a running system? DEMO.
5. Do you run no people, only systems and traffic, with controlled conditions and repetitions? MEAS. (If the new thing is an implementation validated in simulation, it is system work plus MEAS, as in the BBR' paper.)
6. Is the new thing an equation or regression that predicts a QoE or performance outcome from data you already have? MODEL (usually combined with a user study that produced the data).
7. Does an earlier conference or workshop paper by the same authors exist, and the new version adds analysis, data or comparison? JEXT. State the extension in the Introduction (see 3.7).
8. Is the document a degree requirement covering several studies? THES.

Signals in the project materials:
- A request phrased how does X affect players with a manipulated X: user study.
- A request that says we built a game that with no new human data: TEST or DEMO.
- Repeated runs, a router or simulator, no questionnaire: MEAS.
- Can we predict QoE from a metric: MODEL.
- Page limit of 2: DEMO. Page limit of 3 to 4: short TEST or short user study.

### 1.3 What the type fixes in advance

| Type | Sections that must exist (see module 05 for order) | Sections that are usually absent |
|---|---|---|
| U-NET, U-FPS | Introduction, Related Work, Methodology (game, conditions, protocol, hardware), Results, Conclusion; Limitations in 8 of 10 student papers | Dedicated Future Work (1 of 10 student papers) |
| TEST | Introduction with the gap in tools, game description, configuration and logging, dataset layout, illustrative analysis, Conclusion | Limitations, tests |
| DEMO | Introduction with mechanism, system, example results, Summary | Abstract, keywords (the 2024 FDG demo has none), data charts |
| MEAS | Testbed, workload, metrics, results by metric, Conclusion; threats in a later Section 5 (IMC 2022) | Participants |
| MODEL | Data source, model form, fit statistics, per-group checks, applicability range | Questionnaire detail beyond what produced the data |
| JEXT | All of the conference paper plus a new analysis section and a comparison with prior work | Repeated protocol detail may be shortened but not dropped |
| THES | Aim, hypotheses, one chapter per study, Summary, Limitations, Future Work | None |

---

## 2. The shared thinking pipeline (phenomenon to analysis)

Every full paper in the bundle follows the same chain, even when the paper never writes it down. Plan in this order. Module 05 gives the section where each link is written.

### 2.1 Eight steps

1. Phenomenon. One sentence naming a player-visible effect of a system condition. Student: a frame time spike landing during a critical player interaction (platformer paper), a peeker who sees the defender before being seen (FDG 2024), the smoothness of motion at 7 to 500 f/s. Advisor: delay in a fundamental game action (ISM 2016), frame rate variation with a high average (CHI 2023).
2. Mechanism. Draw the system path that produces the effect (client-server timeline, render pipeline, bottleneck queue). The TOMM paper opens with a smoothness figure and a latency figure (Fig. 1 and 2), and the 2024 demo opens with a client-server timeline (Fig. 1); 2 of 5 student papers read in full. This figure decides which variable you manipulate.
3. Gap. State what prior work has not measured, in one of these forms: a missing variable (variation, not only the average), a missing action (navigation, not only aiming), a missing range (above 120 f/s), a missing comparison (across systems, TCP Cubic and BBR), or a missing tool (no ns-3 implementation). The gap sentence is quoted from the Introduction in the plan. The gap is a claim about prior work: it needs the .bib (module 08) or a fact the authors gave. Without one, write the gap as [FACT: gap: what prior work has not measured] and do not guess it. The same holds for every context claim in the motivation chain (how popular the games are, who the stakeholders are, where latency comes from): each one gets a [CITE: topic] or [FACT: ...] marker until a source fills it.
4. Question. Write the question as a goal sentence, not as numbered RQs. In all 9 full reads (5 student, 4 advisor or lab) no paper states numbered RQs; the TOMM, FDG 2026 and CHI papers state a verbatim goal sentence and the thesis states an aim plus three hypotheses. Default: one goal sentence ("This paper presents ...", "Our goal is to assess ...") and let the Results order show the sub-questions. Use numbered hypotheses only for a thesis or when a design is built around a prediction (the thesis H1 to H3).
5. Design. Choose IVs, levels, DVs, within or between, rounds, practice, order, N, session length, constants (Section 4).
6. Instrument and validate. Build or choose the game, then verify the manipulation: camera or analyzer for latency, frame-rate standard deviation, spike duration check, iperf saturation check (Section 4.9).
7. Pilot. Use a pilot to set levels, round length, round count and instructions (Section 4.10).
8. Analyze and plot in a fixed order: descriptives per condition with 95% CI, then the effect on each DV, then the grouping variables (skill, game, task), then models or cross-study comparisons (Section 3 per type, module 03 for tests, module 04 for figures).

### 2.2 The advisor's own outline recipe (apply before drafting)

From the advisor's one-page recipes:
- Outline at the paragraph level, as bullets, with a note such as "Graph of performance versus time" where a figure goes. The outline must be detailed enough that a teammate drafting a section would produce the same content.
- In Methodology, restate the problem in 1 to 2 sentences, list the steps as verbs up front, and give one subsection per step, each with design rationale (why this tool, why this parameter range, what was rejected).
- Writing order: background and related work first; introduction and abstract last.
- The Introduction ends with methods ("think verbs") and results ("think nouns") and a roadmap paragraph.

Agent rule: produce the step list (the verbs) before the design table. If a step has no rationale you can state in one sentence, either find the reason or write the decision without one and mark it for the revise loop (the student papers leave several decisions unjustified; see Section 9).

### 2.3 Decision table: from the question to the design

| If the question is | Manipulate | Measure | Usual extras |
|---|---|---|---|
| Does X delay or latency hurt an action | added delay in steps (6 to 12 levels) | performance of that action, one QoE item | base delay measured by camera, skill split |
| Does a latency difference between players change who wins | per-role latency, role, distance | win percentage difference with 95% CI | both roles per participant, seat swap |
| Where do frame rate gains stop | frame rate (12 levels, 7 to 500 f/s) | score, accuracy, smoothness | behavior measures, comparison with prior studies |
| Does a stutter spike matter, and when | spike magnitude x trigger event or task | success or kills, smoothness, acceptability | camera check of spike length |
| Does variation matter beyond the average | variation condition x target rate x game | MOS, acceptability, frame-time metrics | regression on condition means |
| How do systems share a bottleneck | capacity x queue size x competing flow | bitrate, fairness, response and recovery time | many repetitions, striped order |
| Does an implementation behave like the original | scenarios from the original paper | throughput, RTT, queue, state times | re-created published plots side by side |

### 2.4 Student and advisor differences at a glance

| Decision | Student (default) | Advisor |
|---|---|---|
| Questions | goal sentence, trend-based sub-questions | goal sentence, plan with "we: 1) ... 2) ... 3) ..." |
| Instrument | bespoke Unity FPS or modified open-source game | custom game isolating one action, or commercial games when the question is about variation |
| Order of conditions | Latin square keyed to a session ID | full random shuffle |
| QoE items | slider 1 to 5 after every round, plus Yes/No | one rating per combination or a MOS entry after every round |
| Analysis | descriptives with 95% CI, Welch's or one-way ANOVA, R^2 on means | plots with 95% CI, regression, ANOVA with Bonferroni where groups exist |
| Validation | camera or analyzer on latency and spikes | camera on base latency, validity checks on testbeds |
| Scope | limitations section, "may" and "possibly" | explicit range sentence, "a step towards" |
| Framing of results | trend words | what the graph shows, then mechanism |
| Rationale | about half the decisions | most decisions |

---

## 3. Recipes by type

Each recipe lists steps in order. Numbers in brackets are what the bundle's papers did; use them as defaults unless the project gives a reason to differ. Where papers disagree, the student's way is the default and the advisor's way is noted.

### 3.1 User study on a network or system condition (U-NET)

Sources: student FDG 2024 peeker's advantage (full paper known by type, demo read in full), student thesis (two studies), advisor ISM 2016, lab CHI 2022 navigation (type only), lab CS:GO lag 2021 (type only), advisor cloud games 2014 (type only).

Recipe:
1. Pick the action or encounter. Isolate one game action or one role relationship. Advisor (ISM 2016): a moving-target selection with a mouse, because it "is common to many PC game genres, such as first person shooters (FPS)". Student (FDG 2024 demo): a peeker against a stationary defender at a corner.
2. Build or pick the game so that the action is the only task. Custom game, one action, one map, one weapon (advisor's Puck Hunt; the student's Last Stand and Zombiefield). Say why the game is custom in one sentence: control, as in "developing our own game gave us greater control over the testing environment" (thesis).
3. Choose the delay IV.
   - Advisor ISM 2016: 11 added-delay levels, dense up to 200 ms and sparse above, spanning 0 to 400 ms added, justified by "common in many broadband networks and systems". Three target speeds as difficulty levels.
   - Student thesis Zombiefield: 0, 50, 100, 150 ms simulated latency; Last Stand: per-player base and maximum latency 0, 100, 200 ms.
   - Student FDG 2024 demo: defender latency 0, 30, 60 ms.
   - Rule: 3 to 4 levels when each level is crossed with other factors (student), 11 levels when the goal is a curve to fit (advisor).
4. Decide how delay is implemented and say it in one sentence: a fixed delay on outgoing client packets (demo), a timestamped input queue that holds each input for the latency (thesis), delay added to all mouse movement and clicks for the whole round (advisor ISM 2016).
5. Add the second factor that explains when the delay matters: role (peeker or defender), peeker distance, target speed, game, adaptation mode (smooth, abrupt, keep on-off).
6. Measure the base system latency with a camera or analyzer and report it (Section 4.9), because added delay sits on top of it. Advisor ISM 2016 added the measured 100 ms base to every level.
7. Choose DVs: one performance measure of the action plus one QoE item (Section 4.2). For fairness questions the DV is a win-percentage difference with 95% CI, plus accuracy and score.
8. Within-subjects. Each participant plays every condition. For two-player designs, swap seats so each seat gets every configuration (thesis: 10 extra swapped configurations).
9. Rounds: 15 s per round and 54 rounds (companion of the demo), 75 s and 16 rounds (Zombiefield), 80 s and 20 rounds plus 1 practice (Last Stand), 5 repetitions of 33 combinations with 2 unrecorded practice rounds and about 15 minutes (ISM 2016, delay rounds are short).
10. Order: Latin square keyed to a session ID (student), or full random shuffle of all combinations (advisor ISM 2016; no counterbalancing scheme).
11. Hold constant: hardware, display refresh, map, weapon, rules, no player-adjustable settings (CHI 2023: "we did not allow any changes to the computer settings").
12. Pilot: tune the delay range and round length.
13. Analysis and figures: descriptives with 95% CIs by delay (line plots), a CDF or box plot for QoE distributions, one plot per grouping variable (skill, speed), then a model if the aim is prediction (3.6). Advisor ISM 2016 let the plots carry the argument without ANOVA.

Thinking prompts to answer in the plan:
- Does a level of delay exist in real systems? (Cite a commercial or network range.)
- Is the delay felt on one action or on all input? (Say which.)
- Could the order of conditions create a learning effect? (Say how the order was balanced.)

### 3.2 Frame-rate, frame-time and stutter study (U-FPS)

Sources: student TOMM 2026, FDG 2026 platformer, QoMEX 2025 Lead Rush dataset, NOSSDAV 2025 and QoMEX 2025 timing paper and i3D 2026 (type only), advisor/lab CHI 2023, MMSys 2024 (type only).

Three sub-designs:

A. Frame rate as the IV (student TOMM 2026, NOSSDAV 2025).
- IV: frame rate, 12 levels (7, 15, 30, 45, 60, 75, 90, 120, 165, 240, 360, 500 f/s); each level played twice for 24 one-minute rounds; N = 44.
- Isolate frame rate: no injected latency, an unmodified Unity loop with the engine's frame limiter, VSync off. The stated reason: "our research isolates frame rate as the primary factor of interest".
- Level choice: dense at low and mid rates, geometric steps at the high end. The paper does not justify the specific levels (inferred: they span the range of common displays up to the 500 Hz panel).
- Report achieved frame rate and its SD per level (0.00 to 0.15) and end-to-end latency per level with a hardware analyzer.
- DVs: score, accuracy, behavior (mouse movement, aim-down-sights time, reload count) and one smoothness item per round.
- Plot every DV against both frame rate and frame time, because each axis magnifies one end.
- Compare with prior studies by digitizing their curves and normalizing to the lowest common rate.

B. Injected frame-time spike as the IV (student FDG 2026 platformer, QoMEX 2025 Lead Rush data).
- IV 1: spike magnitude (0, 75, 150, 225 ms in the platformer; 0, 75, 225, 675 ms in the Lead Rush data).
- IV 2: where the spike lands. Platformer: task (8 levels, 3 types). Lead Rush: trigger event (reload, mouse speed, on target).
- Fix frame rate (60 f/s in the platformer, stated without reason).
- Spike mechanics: the main loop padded with a busy wait to the spike length (Lead Rush); a spike a random time after a trigger so players cannot predict it (platformer).
- Prevent dodging: timer pauses when the player is still (platformer).
- DVs: success rate or kills per round, smoothness 1 to 5 slider, and an acceptability Yes/No item.
- Verify spike durations by filming the screen. Platformer result: "All measured values were within one 60 Hz frame (16.7 ms) of the expected lag."
- Within-subjects, Latin square on round order, 2 practice rounds at the two extremes, 32 main rounds (platformer) or 18 main rounds (Lead Rush data, 38 participants).

C. Frame-rate variation as the IV (advisor/lab CHI 2023).
- IVs: game (3, chosen to differ in camera and input) x target frame rate (60, 120 Hz) x variation condition (7 per target: 4 constant conditions named perfect, noticeable, mid, severe, plus 3 time-varying chaos conditions).
- Variation produced by CPU-bound counters; levels set by a 3-volunteer pilot and anchored perceptually ("just noticeable" to "barely playable").
- DV: QoE only (MOS 1.0 to 5.0 and acceptable Yes/No); frame times logged with PresentMon.
- N = 33, 1-minute rounds, 45 rounds (3 games x 1 practice + 14), about 60 minutes, order randomly shuffled.
- The analysis is a model (3.6).

Step list common to all three:
1. State the player-visible effect and the mechanism (a smoother image, an earlier event, a missed interaction).
2. Pick levels that cover typical to extreme systems and say what real systems they correspond to.
3. Build the manipulation without side effects (no added latency, no VSync wait).
4. Verify the manipulation with a measuring device or log.
5. Ask the QoE item after every round, not once at the end.
6. Use practice rounds at both extremes so players know the scale.
7. Report achieved values, not only target values.

### 3.3 Testbed or research game paper (TEST)

Sources: student QoMEX 2025 Lead Rush (full read), FDG 2024 Last Stand demo (type only), thesis system chapters, lab QoMEX 2025 Reflex tool (type only).

Recipe:
1. State the tool gap in three moves: studies of this kind are run as user studies with controlled parameters and logs; commercial titles are too large and give data at too coarse a grain; moddable and open-source games lack configuration and internal data (Lead Rush: "too large and unwieldy for general use").
2. Name the design requirements before describing the game: very high frame rates (1500+ Hz), spike hooks, configurable scoring, tick-level logs.
3. Describe the game by mechanic in this order: world and enemy, controls and weapon, scoring, then experiment features (spike hooks, configuration files, logs).
4. Give numeric parameters for every mechanic (enemy speed 3.1 against player 3 m/s, 5 hits to destroy, 31-shot magazine, about 2 s reload, respawn in a 4 to 6 m ring, scoring +10, +100, -100, -1).
5. For each parameter that affects fairness or difficulty, add the reason in half a sentence; the student's Lead Rush paper omits many reasons (Section 9), so add them.
6. Describe configuration and logging: CSV configuration files, a Latin square map file, logs held in memory and written after the QoE rating.
7. Release the artifacts: repository URL, video URL, dataset URL; give the dataset layout (one folder per participant; player, round and enemy logs; reaction time file).
8. Illustrate use: a short descriptive analysis, one chart per DV with mean and 95% CI over users, one-line takeaway each. Say it is illustrative.
9. Validate the tool: measure achieved frame rate, spike accuracy and latency. The Lead Rush paper does not do this (never measured); the TOMM paper does with a hardware analyzer. Default: do it.
10. End with reuse claims in the conclusion: the game for "frame rate, frame time spike or even general user studies".

Advisor (ns-3 BBR' paper, system work): describe the design as a separate module that changes only one side, list every core code change (about 75 new lines in 3 files), explain each hook in one sentence, then validate against the specification and published results before comparing with a baseline.

### 3.4 Demo paper (DEMO)

Source: student FDG 2024 demonstration (read in full).

Recipe:
1. Two pages. No abstract, no keywords block in the one example (Section 9 notes it as a form risk; check the venue's template).
2. Open with the phenomenon and the mechanism, narrated on a timeline figure (Fig. 1), then the complication (corner geometry), then the gap ("few studies measuring its effects").
3. State the demo goal in one sentence: visitors experience the effect from both roles.
4. Describe the system: base game and what was extended, server and client model, map, roles, movement limits, weapon, round rules, how latency is set, how the harness assigns conditions.
5. Describe the visitor flow: random conditions, repeat for both roles and several latencies.
6. Add one results table imported from the companion paper (3 defender latencies), with N, metric definition, a worked example, what the plus-minus means, the shading legend, the baseline, the trend, the extreme case.
7. Summary: adapt the companion's conclusion opener and name the fundamental claim with a hedge.
8. Check reuse: when text is condensed from the companion paper, re-edit every phrase that refers to a table or figure that no longer exists. The 2024 demo kept "top left corner" and "regardless of the peeker's latency" after the 3x3 table became 1x3, and the colour legend ended up inverted.
9. Cite the companion paper in the first third ("This demonstration accompanies our recently accepted paper on this topic").

Do not add new analysis, tests or plots to a demo; descriptive numbers from the companion are enough.

### 3.5 Measurement or crawler study (MEAS)

Sources: advisor/lab IMC 2022 cloud game streaming (full read), advisor WNS3 2018 BBR' (full read), advisor Twitch GEM 2015 (type only), advisor MMSys 2010 bot experiments (type only).
Student: none of the 10 student papers is a pure measurement study; the student's measurement work is a testbed check inside a user study (3.2). Follow the advisor's way here.

Recipe (network measurement, IMC 2022):
1. Question as a comparison across systems under one condition: "assess the response and recovery" of three systems under congestion from two competing flow types.
2. Choose the systems by popularity (Stadia, GeForce Now, Luna: "based on their current and likely future popularity for game players").
3. Make every comparison fair: one client program for all systems, one game available on all systems, scripted bot gameplay so streamed visuals are identical across runs, equalized round-trip time (4.5 ms added to one system so all sit near 16.5 ms).
4. Choose the conditions from measured behavior: capacities above, at and below the measured unconstrained bitrate (35, 25, 15 Mb/s); queue sizes shallow, about the bandwidth-delay product, and bloated (0.5x, 2x, 7x BDP).
5. Choose the timeline from a pilot: 3 minutes before, 3 minutes during and 3 minutes after the competing flow, because the pilot showed that 3 minutes gave a steady state.
6. Cross the factors fully: 3 systems x 3 capacities x 3 queue sizes x 2 TCP variants, 15 runs each (810 runs implied; the paper never states the product, so state it).
7. Control drift: stripe the run order with the system in the innermost loop so system comparisons are close in time; run over about 48 hours on two weekdays to cover time of day.
8. Validate the bottleneck: show the campus link is not the limit, show a solo iperf flow saturates the link.
9. Define metrics with formulas before using them: normalized bitrate difference (-1 to 1), response time, recovery time, adaptiveness (0 to 1).
10. Skip transients in the fairness window and say so.
11. Present: one time series with 95% CI shading for one setting, heatmaps for all cells, a scatter of two derived metrics, then tables of QoE indicators. Put threats to validity in a later section.

Recipe (simulation or implementation, WNS3 2018):
1. Gap in evidence and gap in tooling stated separately.
2. Validate on one bottleneck with known parameters, then re-create published scenarios side by side with the original figures.
3. State which state or regime is validated and defend that scope in one sentence (the steady state, where long flows spend most of their time).
4. Compare with the dominant baseline on a canonical wired topology, then on one wireless case swept over distance.
5. Every results paragraph: what the graph shows, similar or different, mechanism.
6. Say "Preliminary" in the abstract and the conclusion when each condition was run once and no variance is reported.

Recipe (transport-protocol or mechanism paper, lab 2024 onward): for a paper that proposes or evaluates a network mechanism (slow start exit, congestion control, a queue policy, a Wi-Fi or QUIC variant).
1. Open with a usage fact and citations, then name the default mechanism's flaw with "Unfortunately," or "However,".
2. Name your mechanism and give it a pronounceable acronym on first use: "We dub our algorithm Queue Estimate Based Exit (QEBE)."
3. Describe the testbed one device or link per short paragraph (model, OS, CPU in GHz, RAM, link in Mb/s, with spaced units), and justify each setting in the same sentence ("to avoid ...", "in order to ...").
4. State the metrics in a bulleted list with an en dash before the results.
5. Evaluate against the default and one or two named baselines over a sweep of link rate and RTT.
6. Report medians, quartiles, ratios and 95% confidence intervals with spaced units; no p-values, no effect sizes.
7. End each result subsection with "Overall," and a graded claim. Example: "Overall, the proposed queue policy lowers median delay at every link rate tested, with little change in goodput."
8. Say the code is open source or is being upstreamed, in the abstract or the introduction: "Our code is open source, and our intent is to upstream {Name} into the Linux kernel."
In the text, the actors are senders, receivers, clients, servers and flows, never players or participants (module 06, Section 7.1). Close with "Future work could ..." (module 06, Section 8.5). Default outline: module 05, Section 3.9.

Common rules for MEAS: no participants, no IRB statement, no demographics; list tools and versions (Chrome version, kernel, tc, netem, Wireshark, PresentMon, iperf); give repetition counts; give the testbed hardware in the same detail as a user-study PC.

### 3.6 Model or analysis paper (MODEL)

Sources: advisor/lab CHI 2023, advisor ISM 2016, lab MMSys 2024 pooled studies (type only), student QoMEX 2025 timing paper (type only: sigmoid acceptability and exponential QoE models).

Recipe:
1. Define the target: a QoE or performance outcome per condition (mean MOS, mean selection time).
2. Define the predictor candidates before fitting: frame rate average, frame time SD, 90, 95 and 99 percent floors in f/s and as percent of target (CHI 2023); delay and target speed with an interaction term (ISM 2016).
3. Normalize predictors that depend on the target rate ("To make frame rate floor independent of the frame rate, the frame rate floor is normalized"). Normalize outcomes to 0-1 and subtract base delay when comparing with earlier curves.
4. Fit per condition mean, not per rating, and plot the fit with 95% CI on the means.
5. Report R^2 pooled and per group; report where it fails (CHI 2023: SD fits the overall means but not per game).
6. Choose the functional form from the plotted curvature and say so (exponential in delay because the curve bends and speed matters only at high delay).
7. Test per-group differences first when groups exist (ANOVA across games, Bonferroni pairwise) and cite them as motivation for per-group models.
8. Convert the acceptability item into thresholds: fraction acceptable per rating bin with 95% CI and n, then project the thresholds onto the model (floor about 42 percent almost always acceptable, about 83 percent always acceptable).
9. State the applicability range explicitly and warn about extrapolation.
10. Close with a practitioner recipe (what to measure, what threshold to use).

Student note: the student's model-like analyses are lighter than the advisor's (linear regression R^2 per task on condition means, a sigmoid for acceptability, a replot against one prior model). Default to the student's lighter form unless the project's aim is prediction.

### 3.7 Journal extension (JEXT)

Sources: student TOMM 2026 (read in full), advisor TOMM 2020 delay and motion (type only).

Recipe:
1. State in the Introduction which earlier paper is extended and what the extension adds: the TOMM paper extends the NOSSDAV 2025 workshop paper with "additional analysis of the user study results" and "a comparison of our findings with prior work".
2. Keep the full protocol; do not refer the reader to the earlier paper for hardware, scales or procedure.
3. Add analysis that the short version could not hold: more DVs (accuracy, behavior), grouping by skill, slope per condition.
4. Add a cross-study comparison section: digitize prior curves, normalize, overlay as percent change, and ask "are results from previous experiments confirmed by our experiments?".
5. Pick the single prior condition that best matches the new method, and say it was chosen because "as it most closely matched our methodology".
6. Keep one saturation or threshold claim consistent across Abstract, Results and Conclusion. The TOMM draft states four different values (90, 60, 30 and 120 f/s) in four places; compute the number once, state how it was defined (statistical versus visual), and reuse it.
7. Advisor TOMM 2020: the new section is a survey-like comparative re-analysis of seven prior papers; the user study of the conference version is Section 4.

### 3.8 Thesis (THES)

Source: student MS thesis 2024 (read in full).

Recipe:
1. Aim sentence, then two or three research areas, then numbered hypotheses H1 to H3, each tied to a study (Zombiefield tests hypotheses 2 and 3, and Last Stand all 3).
2. Build the narrative as: context with numbers (gamer population), mechanism (client-server), problem, existing fix and its cost, gap, proposal, approach and findings, implications.
3. Order studies by risk: the single-player QoE study first because "frequent latency switching might itself hurt QoE", then the two-player fairness study.
4. Describe the system chapters with parameters (tick rate, queue, respawn rules, invincibility time).
5. Give each study its own design table (levels by condition, Table 1 and 2 in the thesis), DVs, N, logistics, hardware and measured latency.
6. Replot one prior study next to the thesis result as an external check.
7. Close with Summary, Limitations (2 players, simulated network, one weapon, one map) and a three-horizon Future Work.
8. Gap to avoid: the thesis never revisits H1 to H3 by number and never analyzes the Yes/No items; revisit each hypothesis by number in the Summary and analyze every collected item or state why it is not analyzed.

---

## 4. Choosing and justifying design parameters

The tables give what the papers did. The rule column tells the agent what to write.

### 4.1 IVs and levels

| Paper | IV | Levels | How the levels were chosen (as stated) |
|---|---|---|---|
| TOMM 2026 | frame rate | 12 (7 to 500 f/s) | not justified; includes display and engine limits (inferred) |
| FDG 2026 | spike magnitude | 0, 75, 150, 225 ms | "selected based on pilot tests" and spread seen on real systems |
| QoMEX 2025 data | spike magnitude | 0 to 675 ms (0, 75, 225, 675) | not stated |
| thesis Zombiefield | latency | 0, 50, 100, 150 ms | not stated |
| thesis Last Stand | base and max latency | 0, 100, 200 ms | not stated |
| demo | defender latency | 0, 30, 60 ms | not stated |
| CHI 2023 | target rate | 60 Hz, 120 Hz | "typical update rate for many game engines and monitors" and a higher-end case |
| CHI 2023 | variation | 4 constant + 3 chaos | pilot of 3 volunteers; perceptual anchors |
| ISM 2016 | added delay | 11, 0 to 400 ms | "common in many broadband networks and systems" |
| ISM 2016 | target speed | 3 (150 to 450 pixels/s) | speeds create levels of difficulty |
| IMC 2022 | capacity | 35, 25, 15 Mb/s | above, at and below measured bitrate |
| IMC 2022 | queue | 0.5x, 2x, 7x BDP | rule of thumb plus buffer bloat |

Rules:
- Always include a baseline level with no manipulation (0 ms, perfect, no spike, no competing flow).
- Include one level at each end of what commercial systems show, then fill between.
- Student: 3 to 4 levels per factor when crossed (8 tasks x 4 spike sizes = 32 rounds); up to 12 when one factor is the whole study.
- Write the reason for the level set in one sentence: a range from real systems, a pilot, or an anchor ("just noticeable" to "barely playable"). If you have no reason, say the levels were selected from pilot tests only if a pilot happened.
- Give a table of levels (the advisor's Table Ia and Ib, the thesis Table 1 and 2).

### 4.2 DVs

| DV class | Measures seen | Rule |
|---|---|---|
| Performance | score (+10 hit, +100 kill, -100 death, -1 miss), accuracy (hits / shots, %), kills per round, success rate (% of maximum possible), selection time (s), clicks to select, hit fraction, win-percentage difference | one primary measure plus one lower-level measure; define the formula in Methods |
| Behavior | mouse movement (degrees per round), aim-down-sights time, reload count | add when you want a mechanism, not as a headline |
| QoE | one 1 to 5 item per round: smoothness (1 Very Choppy to 5 Very Smooth), how laggy (1 Very Laggy to 5 Very Smooth), responsiveness 1 to 5, MOS 1.0 to 5.0 | ask after each round (student, advisor CHI 2023); once per combination in ISM 2016 |
| Acceptability or fairness | Yes/No: "Was the Smoothness of the Round Acceptable?", "Was the round fair?" | pair with the QoE item to derive thresholds |
| System | achieved frame rate, SD, end-to-end latency, frame times, bitrate, RTT, loss | report as validation of the manipulation |

Student default: after every round, a slider item on a 1 to 5 scale with 0.1 steps, plus a Yes/No item when a threshold is wanted. The slider items read "Rate the Smoothness of the Round - 1 (Very Choppy) to 5 (Very Smooth)" (TOMM 2026).
Naming rule: the QoE item names the property being manipulated (smoothness for frame rate and spikes, lag for delay, fairness for unequal latency).

### 4.3 Within versus between

- 9 of 9 full-read user studies are within-subjects (5 student, 4 advisor or lab, counting the thesis as two studies in one). No between-subjects design appears in the bundle.
- Reason to give: every participant plays every condition so that individual skill differences cancel (inferred; not stated in these words in the bundle). The QoMEX Lead Rush paper never uses the words within-subjects, so add the word in your Methods.
- Exception noted in the bundle: skill is treated as a grouping variable after the fact (three groups by average score in TOMM; self-rated skill in ISM 2016).

### 4.4 Rounds, repetitions and session length

| Paper | Round length | Main rounds | Practice | Session |
|---|---|---|---|---|
| TOMM 2026 | 1 min | 24 (12 levels x 2) | 2 (500 then 7 f/s) | about 30 min |
| FDG 2026 | timers 15 s and 30 s | 32 (8 x 4) | 2 (0 and 225 ms) | not reported |
| QoMEX 2025 data | not given | 18 | 2 | about 30 min |
| thesis Zombiefield | 75 s | 16 | 4-minute practice | 20 min |
| thesis Last Stand | 80 s | 20 | 1 | about 30 min |
| demo companion | 15 s | 54 | not stated | not stated |
| CHI 2023 | 1 min | 14 per game, 42 | 1 per game | about 60 min |
| ISM 2016 | short | 165 (33 combinations x 5) | 2 | about 15 min |

Rules:
- Pick round length so that one round is enough to perceive the condition and answer the item; the pilot confirms it ("That was deemed long enough in our pilot tests").
- Total play time 15 to 60 minutes; the student's usual is about 30 minutes.
- Add a forced or self-paced rest when sessions exceed about 15 minutes (ISM 2016: 20 s every 30 rounds; CHI 2023: rest "as long as needed").
- Repetitions: 2 per level when the level count is large (TOMM), 5 per combination when rounds are short (ISM 2016).

### 4.5 Practice

- Student default: 2 practice rounds at the two extreme conditions, so players see the best and worst case and anchor the scale (TOMM: "to familiarize participants with the highest and lowest frame rate conditions"; FDG 2026: "to represent the smoothest condition ... to represent the choppiest condition").
- Advisor: practice rounds are unrecorded and without manipulation (CHI 2023: one per game, no counters, discarded; ISM 2016: 2 unrecorded).
- Say whether practice data are discarded.

### 4.6 Randomization and counterbalancing

- Student: a Latin square. A session ID, stored in a file and incremented each session, selects the row (TOMM 2026, FDG 2026). The Lead Rush paper stores the map in LatinMap.csv. Write: "The order of rounds was balanced among participants using a Latin square." (FDG 2026).
- Advisor: full random shuffle ("the entire set of combinations is shuffled into a random order", ISM 2016; "randomly shuffled", CHI 2023, with all rounds at one target rate before the other and one game before the next).
- Two-player: seat swap (thesis).
- Default: Latin square. Say what was counterbalanced.

### 4.7 Sample size

- Student full reads: 44 (TOMM), 31 (platformer), 38 (Lead Rush data, thesis Zombiefield), 23 (thesis Last Stand), 24 (peeker demo). Range 23 to 44.
- Advisor and lab: 33 (CHI 2023), 32 (ISM 2016), 30 (nav CHI 2022, type only), 43 (CS:GO 2021, type only).
- No paper reports a power analysis. Write N and the unit of analysis, and if rounds are treated as observations, say so (TOMM treats 88 rounds per level as samples; the platformer's ANOVA df imply about 980 observations from 31 x 32 = 992 rounds). Default: state the number of observations beside N.
- If N is small for a claim, hedge as the TOMM paper does: "warrants further investigation with a larger sample size".

### 4.8 What is held constant

List in Methods, as one paragraph: game version and engine, VSync state, display refresh rate and resolution, input device, headphones, music off, map, weapon, round rules, no user-adjustable settings, one lab, proctor present, same hardware for everyone. Examples: music off and headphones on "to ensure users could hear the interaction sounds"; VSync off to avoid "additional wait time for the next display refresh interval".

### 4.9 Validating the manipulation

| Check | Device or method | Example result |
|---|---|---|
| Local input latency | high-speed camera at 1000 f/s filming an LED on the button, manual frame counting, 5 to 10 trials | 26.2 ms (SD 3.2) over 10 trials (student); 17.7 ms (SD 2.3) with 5 repetitions (CHI 2023); 93 to 112 ms, rounded to 100 ms (ISM 2016) |
| End-to-end latency | NVIDIA Reflex Analyzer, a box that changes color on click | 31.27 ms (SD 3.5) in the thesis Last Stand setup |
| Achieved frame rate | log of frame times per level | SD 0.00 to 0.15 f/s per level (TOMM) |
| Spike length | camera filming the screen | within one 60 Hz frame (16.7 ms) of the programmed lag |
| Sensor noise | still mouse at 500 f/s | all readings zero |

Rule: a user-study paper reports at least one validation of the manipulated variable and the base latency. Put it in Methods, with the device, the number of trials and the result.

### 4.10 What goes in a pilot

Seen in the bundle: 3 volunteers (CHI 2023) used to adjust the amount of variation, round length, number of rounds and instructions; pilot tests used to set spike levels (FDG 2026) and round length (TOMM); a pilot used to find the steady-state duration of 3 minutes (IMC 2022).
Write the pilot in one sentence: who, what was tuned, what changed. Student default when no pilot report exists: do not claim one.

### 4.11 Analysis and figure plan by type

Fix the figure list during design, so that the study produces what the figures need. Module 04 gives figure rules; module 03 gives tests. Group by question, not by measure: the DVs of one comparison are panels (a)-(c) of one figure, so a study with 4 condition families and 3 DVs has about 4 results figures, not 12. A concise full paper has about 7-10 figures in all (module 05, Section 16.1). Plan only figures whose content follows from facts.md; a system diagram whose content is not in the facts is a [FACT: ...] slot, not a design.

| Type | Figures that follow from the design | Tables |
|---|---|---|
| U-NET | line plot of each DV by delay with 95% CI (one line per second factor, DVs as panels of one figure); CDF or box plot of QoE; bars or two-panel plot for fairness. A design that is not fully crossed (condition families A, B, C) gets one figure per family | demographics; levels by condition (the conditions table carries a partly crossed design); hardware |
| U-FPS (frame rate) | each DV against frame rate and against frame time; behavior vs frame rate; skill groups; overlays against prior studies | demographics; pairwise tests with effect sizes; cross-study summary |
| U-FPS (spikes) | success or kills against spike size, one panel per task or trigger; smoothness against spike size; fraction acceptable per smoothness bin | demographics; R^2 per task; acceptability bins with mean, CI and n |
| U-FPS (variation) | per-game box plots; QoE against each predictor with fit; fraction acceptable per rating | demographics; games; counter levels; model coefficients |
| TEST | mechanism or game screenshots; HUD and layout figure; one chart per DV for the illustration | hardware; configuration files or parameters |
| DEMO | mechanism timeline; what each player sees; map layout | one results table |
| MEAS | time series with CI shading; heatmaps over the condition grid; scatter of derived metrics | testbed; QoE indicators by system |
| MODEL | data and fit with CI on means; fit per group; threshold projection | model table with R^2 |

Plan rules:
- Every figure has a sentence in the plan saying what the reader should look for (advisor: cite each figure as "Figure N shows ..." with what to look for).
- Every mean has a spread; origin at zero and linear axes unless there is a reason.
- Figures per paper: student median 13 [3 to 23]; tables 4 [1 to 6]. Advisor median 12 figures, 4 tables.

### 4.12 Study plan skeleton

Fill this before drafting. It is the content of the design part of plan.yaml in prose form.

```
type: {primary} + {secondary}
phenomenon: {one sentence}
mechanism: {path in the system, figure planned}
gap: {missing variable | action | range | comparison | tool}
goal sentence: {This paper presents ... | Our goal is ...}
stakes: {audience 1}, {audience 2}
IV 1: {name}, levels {list}, reason {real systems | pilot | anchors}
IV 2: {name}, levels {list}, reason {...}
baseline level: {value}
DV performance: {name, formula}
DV QoE: {item text, scale, anchors, when asked}
DV acceptability or fairness: {item or none}
design: within-subjects; order {Latin square keyed to session ID | shuffle}
rounds: {length} x {count}; practice {n at extremes}; rest {rule}
session: {minutes}; N: {n}; unit of analysis: {participants | rounds}
constants: {engine, VSync, refresh, resolution, input, headphones, settings}
validation: {device, trials, result}
pilot: {none | who, tuned what}
participants: {recruitment, compensation, IRB, demographics, exclusions}
hardware: {display, CPU, GPU, RAM, OS, mouse, engine}
analysis order: {list}
figures: {list with what to look for}
scope: {range tested, game, sample, hardware}
open facts: {what the project does not state}
```

Rule for open facts: write each missing protocol fact here, and ask the user for it before drafting; never fill it with a plausible value.

---

## 5. Design-rationale sentences

Advisor's rule: each design decision in Methods gets its reason (why this tool, why this range, what was rejected). In the bundle, about half of the student's decisions carry a reason; the advisor's carry one more often. Write the reason every time you can state it truthfully.

### 5.1 The sentence forms

Form A, purpose clause: `{decision} {to or so as to} {effect}`. Example: music off and headphones on, "to ensure users could hear the interaction sounds" (FDG 2026).
Form B, because-clause: `{decision} because {property of the setting}`. Example: Welch's test "is used because variances differ across conditions" (TOMM).
Form C, prior-work anchor: `{decision} {as in or since} {prior work}`. Example: "SuperTux has also been used in other academic studies [1, 2, 6]." (FDG 2026).
Form D, isolation: `{decision} so that {factor} is the only thing that varies`. Example: "our research isolates frame rate as the primary factor of interest" (TOMM).
Form E, realism: `{decision}, similar to {commercial games}`. Example: "similar to that of avatars in typical commercial FPS games" (FDG 2024 demo).
Form F, pilot: `{decision} was set from {pilot}`. Example: "That was deemed long enough in our pilot tests" (TOMM).
Form G, fairness: `{decision} for a fair comparison`. Example: "we use Chrome as the game client for a fair comparison across systems" (IMC 2022).

### 5.2 Table of decision and reason pairs from the papers

Student:

| Decision | Reason | Sentence from the paper |
|---|---|---|
| bespoke game | control, core mechanics only | "focuses on core FPS mechanics while supporting frame rates up to 500 f/s" (TOMM) |
| no injected latency | prior work mixed delay and frame rate | "our research isolates frame rate as the primary factor of interest" (TOMM) |
| engine frame limiter | adds no latency | "rather than via manual frame pacing or sleep-based throttling in our code" (TOMM) |
| VSync off | no wait for refresh | "avoiding additional wait time for the next display refresh interval" (TOMM) |
| practice at both extremes | anchor the scale | "to familiarize participants with the highest and lowest frame rate conditions" (TOMM) |
| Latin square by session ID | balance order | "to balance frame rate conditions across sessions" (TOMM) |
| accuracy beside score | lower-level measure that rules out strategy | "accuracy, which provides a lower-level performance measure" (TOMM) |
| both frame rate and frame time axes | each magnifies one end | "The frame rate graph allows for closer scrutiny of the high frame rates (low frame times)" (TOMM) |
| hardware latency measurement | show latency beyond half a frame time | "characterize the actual hidden latency present in Lead Rush beyond the average render delay" (TOMM) |
| open-source platformer | used before in research | "SuperTux has also been used in other academic studies [1, 2, 6]." (FDG 2026) |
| one task per level | isolate tasks, control difficulty | "We designed custom levels to isolate specific tasks and control difficulty." (FDG 2026) |
| random delay before spike | less predictable | "in order to make them less predictable to the users" (FDG 2026) |
| timer pauses when player stands still | stop dodging | "to prevent players from potentially “dodging” the effects of frametime spikes" (FDG 2026) |
| spike tied to the action | isolate effect on the action | "this is to let us determine the effects of the spike on the action, compared to non-related spikes" (FDG 2026) |
| simple platformer as stand-in | baseline for demanding games | "provides baseline data for computationally-demanding games with similar mechanics" (FDG 2026) |
| enemy slightly faster than player | no escape | "so that the player avatar cannot outrun the enemy over time" (Lead Rush) |
| cool down between spikes | avoid excess triggering | "To avoid excessive triggering, a configurable cool down period is enforced between spikes." (Lead Rush) |
| public dataset | reuse | "to make this data available for analysis by other researchers" (Lead Rush) |
| custom games | control and insight | "developing our own game gave us greater control over the testing environment" (thesis) |
| single-player QoE study first | switching may hurt QoE | "Therefore, we first evaluate the impact of adaptive time delay on player experience." (thesis) |
| keep delay on or off for a time | limit switching | "Keeping adaptive time delay on or off for a certain amount of time ensures that the latency does not change too frequently." (thesis) |
| respawn far from opponent | separate players after a kill | "chosen to be as far away from the other player as possible" (thesis) |
| counter-strafing allowed | competitive realism | "a technique competitive players use when peeking to make their avatars harder to hit." (FDG 2024 demo) |

Advisor and lab:

| Decision | Reason | Sentence from the paper |
|---|---|---|
| three games | effect may depend on camera and input | "we chose three games for study that vary along these dimensions" (CHI 2023) |
| high-end PC | stable base condition | "providing for high stable frame rates for the base condition" (CHI 2023) |
| 60 and 120 Hz | typical and higher-end | "60 Hz is a typical update rate for many game engines and monitors and 120 Hz helps assess higher-end game systems" (CHI 2023) |
| CPU counters | controllable load | "By controlling the number of counters ... different amounts of frame rate variation can be observed" (CHI 2023) |
| chaos conditions | mimic load-driven variation | "meant to provide frame rate variations that arise due to varied gameplay load" (CHI 2023) |
| custom game with one action | isolate action | "allows for the study of a single user action with controlled amounts of delay" (ISM 2016) |
| engine choice | low software latency | "to minimize the latency inherent in the software" (ISM 2016) |
| delay range | real networks | "explore in detail delays up to 200 ms (common in many broadband networks and systems)" (ISM 2016) |
| forced rest | fatigue | "to allow the user to rest/regain concentration" (ISM 2016) |
| base delay added | prior evidence | "Since such base delays have been shown to be significant [20]" (ISM 2016) |
| skill split | confound | "one confounding effect to any model of target selection is the skill of the user" (ISM 2016) |
| scripted gameplay | repeatability | "thus providing identical, repeatable gameplay conditions across runs and across platforms" (IMC 2022) |
| striped run order | Internet drift | "we stripe across game service to keep system comparisons as temporally close as possible" (IMC 2022) |
| min-rate transient skipped | avoid the transient | "deliberately not computing the bitrates during the initial response to congestion" (IMC 2022) |
| separate module for BBR' | compatibility | "allowing full compatibility with all the existing TCP mechanisms (e.g., connections, retransmissions, and flow control)" (WNS3 2018) |
| minimal core patch | leave simulator intact | "designed to avoid modifications to the existing ns-3 code base as much as possible" (WNS3 2018) |

### 5.3 Templates (fill the slots)

- Choice of platform: `We used {game or engine} because {property}, as used in {prior work cite}.`
- Level choice: `The {IV} levels of {list} were selected {from pilot tests | to span range seen in real systems | to bracket the noticeable and the unplayable}.`
- Isolation: `We {did not change | held at {value}} {factor} so that {IV} is the only factor that varies.`
- Order: `The order of rounds was balanced among participants using a Latin square, with the row chosen by a {saved session ID}.`
- Practice: `Players first played {n} practice rounds at {extreme A} and {extreme B} to {anchor the scale}.`
- Manipulation check: `We measured {quantity} using {device}, over {n} trials, and found {value} ({SD}).`
- Unexplained decision, honest form: `{Decision}.` (No reason clause. Do not invent one.)
- Rejected alternative (advisor's methodology rule): `We did not {alternative} because {reason}.` Use at least once per Methods section.

### 5.4 Mistakes to avoid in rationale sentences

- A reason that restates the decision (for example, 12 levels to have 12 levels).
- A reason that cannot be true of this study (do not say "pilot" if no pilot ran).
- A mechanism claim stated as fact: write "likely" or "may" (Section 8).
- A decision with no reason where the reader will ask why: fixed 60 f/s in the platformer study had none, the 12 frame rates in TOMM had none, the three delay levels had none. For these, add the reason from the project facts or name the limitation.

---

## 6. Protocol reporting

Methods in the student's full papers follows one order (module 05 gives the section layout): game or system, conditions, measures, procedure, participants, hardware, validation. Report each item below, in sentences, with numbers. Where the project lacks an item, record it as missing in plan.yaml instead of omitting it silently. In the bundle, the platformer paper omitted recruitment, compensation, ethics approval, age and gender; the Lead Rush paper omitted recruitment, compensation, demographics and exclusions; the demo omitted most. The thesis and TOMM papers report them. Default: report all.

### 6.1 Recruitment

- Student TOMM 2026: department emails and an official Discord playtesting channel; scheduling through Slottr.
- Student thesis: recruitment email; computer science, robotics, electrical and computer engineering and interactive media majors; Calendly or a slotter for scheduling.
- Advisor ISM 2016: "volunteers solicited through WPI email lists".
- Advisor CHI 2023: university email lists plus a familiarity screener favoring regular players of the three games.
- Lab CS:GO 2021 (type only): experienced CS:GO players, tested contactless at home.
- Peeker demo: "experienced FPS gamers" (24).
- Template: `We recruited {N} participants through {channels}. Sessions were scheduled with {tool}.`

### 6.2 Compensation

- Student TOMM: a raffle for a $25 Amazon eGift card, plus a $10 eGift card for the highest scorer.
- Student thesis: playtesting credits plus a $10 gift card for a high score or by raffle.
- Advisor ISM 2016: raffle for a $25 gift card.
- Advisor CHI 2023: a $15 Amazon gift card plus playtesting class credit for many.
- Template: `Participants {entered a raffle for | received} {amount}; {the highest scorer received {amount}}.`
- A top-score prize is a student habit (2 of 5 student papers read in full); it motivates effort on performance DVs.

### 6.3 Ethics

- Student TOMM and thesis, and advisor CHI 2023 and ISM 2016: IRB approved and signed consent. Say both.
- Write `The study was approved by our university's IRB, and each participant gave signed consent.` The platformer paper and the Lead Rush paper state neither; add if the project has the fact.
- Measurement studies and demos: omit.

### 6.4 Demographics

Report N, age mean, SD and range, gender counts, and the self-ratings.

| Paper | N | Age | Gender | Self-ratings |
|---|---|---|---|---|
| TOMM 2026 | 44 | M 21.6, SD 5.5, 18 to 38 | 30 male, 12 female, 2 other | gaming skill 3.3, FPS skill 2.9, likes games 4.4, reaction time 196.5 ms |
| thesis Zombiefield | 38 (3 sessions discarded) | M 20.2, SD 3.8, 17 to 37 | counts in the thesis exceed N (sic) | not summarized here |
| thesis Last Stand | 23 in 14 sessions | M 24.6, SD 4.9, 19 to 38 | 16 male, 6 female, 1 non-binary | not summarized here |
| CHI 2023 | 33 | 18 to 26 | 26 male, 6 female, 1 unspecified | gamer self-rating mean 3.6 of 5; familiar with games: 22, 19, 0 |
| ISM 2016 | 32 | 18 to 26, mean and median 21 | 23 male, 8 female, 1 unspecified | PC gamer 3.6 of 5; half played 6+ h/week |

Rules:
- Check that gender counts sum to N (the thesis and ISM 2016 skill groups do not).
- Collect and report a reaction time test (ms) in lab studies run by the student (TOMM, platformer, thesis).
- Give self-ratings on 1 to 5 scales: gaming experience, genre experience, likes games, hours per week, play days per week.
- Demographics may be a table (TOMM Table 1; CHI 2023 Table 3) of mean (SD).

### 6.5 Procedure order (as reported)

Student: consent, optional demographic survey, reaction time test (web or in-game), instructions or training video, practice rounds, main rounds with the QoE item after each, end. Advisor ISM 2016: scripted brief, consent, chair and monitor adjustment, mouse hand of choice, demographics and gaming survey, practice, rounds, forced rest. Report the sequence in one paragraph.

### 6.6 Hardware and software

Give one sentence listing: display (model, size, resolution, refresh rate, response time), CPU, GPU, RAM, storage, OS, mouse (model, DPI, polling rate), game engine and version, key settings (VSync off), headphones.
Examples:
- Student TOMM: ALIENWARE AW2524H overclocked to 500 Hz, 1920x1080; Intel Core i9-11900K; 32 GB DDR4; NVIDIA 4070 Super FE; Samsung 970 Evo SSD; Logitech G502; Unity 2023.
- Student platformer: Windows 11, i7 8700, GTX 1080, 64 GB RAM, 240 Hz 1920x1080 Lenovo Legion Y25-25, headphones.
- Advisor CHI 2023: RTX 2080, i9-11900K at 3.50 GHz, 32 GB RAM, Windows 10 Pro; Logitech G502 (12k DPI, 1000 Hz); 25 inch Lenovo Legion 1920x1080 at 240 Hz, FreeSync, 1 ms.
- Advisor ISM 2016: Dell PCs, Intel i7-4790 at 4 GHz, GeForce GTX 960, 16 GB RAM, Windows 7; 24 inch Dell U2412M.
- Put hardware in a table when the project has two or more setups; the Lead Rush paper uses "Table I" for it.
- Describe the lab: windowless room with fluorescent lighting (ISM 2016), dedicated on-campus lab with proctor (CHI 2023).

### 6.7 Questionnaires and scales

| Item | Scale and anchors | Where used |
|---|---|---|
| smoothness | 1 (Very Choppy) to 5 (Very Smooth), slider with 0.1 increments | TOMM, platformer |
| acceptability | Yes/No radio button | platformer, thesis |
| lag | (1) Very Laggy to (5) Very Smooth | thesis Last Stand |
| QoE | (1) Low to (5) High slider | thesis Zombiefield |
| fairness | Yes/No | thesis Last Stand |
| MOS | numeric entry 1.0 to 5.0, labels Excellent, Good, Fair, Poor, Bad | CHI 2023 |
| responsiveness | 1 (low) to 5 (high), once per combination | ISM 2016 |
| gamer self-rating | 1 (low) to 5 (high) | CHI 2023, ISM 2016 |

Quote the item text exactly as shown to participants, with the scale anchors, in Methods.

### 6.8 Exclusions and data handling

State the number excluded and why, or state none. Examples: 3 sessions discarded as incomplete or inactive (thesis); none reported (TOMM, platformer, CHI 2023). Where a session is discarded, say who decided and on what rule (incomplete data, inactivity).
Data collection: logs per tick, round and event; buffered in memory and written after the QoE answer so disk writes do not occur during play (Lead Rush; reason inferred).

---

## 7. Worked examples from five papers

Each example is compact: type, chain from phenomenon to figures, design card, what to copy and what to fix. Use them as models for the plan, not as text to paste.

### 7.1 Student, frame-rate user study and journal extension (TOMM 2026)

Type: U-FPS + JEXT + system work. Primary venue: ACM TOMM 2026.

Chain:
- Phenomenon: competitive players buy high frame rate monitors and GPUs. Higher frame rates give smoother motion and make events visible sooner.
- Gap, quoted: "the extent to which high frame rates affect player performance and quality of experience (QoE) in FPS games remains underexplored".
- Stakes, two parts: system developers focus on technologies that matter to players, and players decide on upgrades or settings.
- Goal sentence (no numbered RQs): "To identify where frame rate gains stop being meaningful".
- Inferred sub-questions: effect on score and accuracy; effect on smoothness; behavior and whether mouse movement shapes sensitivity; agreement with five prior studies.

Design card:

| Item | Value |
|---|---|
| IV | frame rate, 12 levels, 7 to 500 f/s, within-subjects |
| Rounds | 24 main (each level twice), 1 minute each, 2 practice (500 then 7 f/s) |
| DVs | score, accuracy, mouse movement, aim-down-sights time, reload count; smoothness 1 to 5 after each round |
| Order | Latin square row from a saved session ID |
| N | 44 (age M 21.6; 68% male) |
| Session | about 30 minutes; raffle for a $25 eGift card and $10 to the top scorer |
| Constants | VSync off, no injected latency, engine frame limiter, same PC and 500 Hz monitor |
| Validation | Reflex Analyzer over 12 rounds; frame-rate SD 0.00 to 0.15 |

Analysis order: testbed validation, demographics, smoothness (vs frame rate and frame time), score, accuracy, Welch's tests on 11 adjacent pairs with Cohen's d and a Bonferroni check, behavior and skill groups, cross-study comparison with overlays.

Copy: the isolation sentence, the dual axis plots, the manipulation check, the practice at both extremes, the prior-work normalization.
Fix: one saturation value used in all sections (the draft states 90, 60, 30 and 120 f/s); state that rounds, not participants, are the unit of analysis, or use a repeated-measures model (module 03); justify the 12 levels.

### 7.2 Student, spike user study in a platformer (FDG 2026)

Type: U-FPS, with a small instrumentation check. FDG 2026 full paper, 7 sections, 8 figures, 6 tables.

Chain:
- Phenomenon: dips in frame rate during a critical interaction.
- Gap: frame rate is studied extensively in FPS games, but spikes in navigation tasks "remain underexplored".
- Why navigation: 2D platformers are navigation-centric and navigation is fundamental in many game genres.
- Goal: "Our study aims to bridge this gap by examining the effects of frametime spikes on 2D navigation-based tasks."
- Inferred sub-questions: does spike size lower success and does that depend on timing precision; does it lower smoothness regardless of task; what spike size keeps smoothness acceptable.

Design card:

| Item | Value |
|---|---|
| IVs | spike magnitude (0, 75, 150, 225 ms) x task (8 custom levels: 3 interaction, 3 basic jumps, 2 complex jumps) |
| Rounds | 32 main, 2 practice (0 and 225 ms); timers 15 s and 30 s |
| DVs | success rate (percent of maximum possible); smoothness slider 1 to 5; acceptability Yes/No |
| Order | Latin square, user ID incremented each session |
| N | 31 (demographics and recruitment not reported) |
| Constants | 60 f/s fixed, music off, headphones |
| Validation | camera at 1000 f/s on spike length; input latency 26.2 ms (20 to 32 ms, SD 3.2) |

Analysis order: performance overall, per task with R^2, smoothness overall, per task, acceptability by smoothness bin, spike limit read from the smoothness plot.
Thresholds: smoothness above 4 acceptable, below 2 unacceptable; recommended limit below about 50 ms.

Copy: one custom level per task, unpredictable spike timing, timer pause rule, the camera check, an acceptability item turned into a threshold.
Fix: report recruitment, compensation, ethics, demographics and exclusions; match the observation count to 31 x 32; the 50 ms limit was not a tested level, so word it as read off the fit; add the post-hoc tests and an effect size or state their absence.

### 7.3 Student, tool paper and demo (Lead Rush QoMEX 2025; peeker demo FDG 2024)

Type: TEST (QoMEX, about 3 pages, 4 sections, 3 figures, 1 table, 13 references) and DEMO (FDG, 2 pages, 12 paragraphs, 3 figures, 1 table, 4 references).

Lead Rush chain:
- Context: FPS games have large online player bases and are used to study network latency and frame timing.
- Problem: studies are run with controlled parameters and logging, but commercial games are "too large and unwieldy for general use".
- Gap: moddable and open-source games lack configuration options and expose little internal data.
- Contribution: a Unity game for 500 Hz and above with spike hooks (reload, mouse speed, on target), CSV configuration, tick-level logs, repository, video and a dataset of 38 participants.
- Illustration: two line charts with 95% CI, performance then smoothness, one takeaway each: "when a spike occurs matters as much as or more than spike duration for performance".
- Conclusion credits findings to the full papers [10] and [11].

Peeker demo chain:
- Phenomenon and mechanism on a timeline: the peeker's advantage arises in part from the FPS network architecture.
- Complication: corner geometry changes who is seen first.
- Gap: "there are few studies measuring its effects".
- Goal: "Our demonstration lets participant experience the peeker's advantage."
- Design: extended an open-source FPS game with networking; authoritative server and self-prediction; stationary defender 25 m from the corner; one-shot kill; 2 shots per second; 15-second rounds.
- One table from the companion paper: N = 24, defender latencies 0, 30, 60 ms; baseline -5.4 percent plus or minus 2.7 percent; at 60 ms "the peeker advantage is pronounced, nearly 30%".

Copy: the three-move tool-gap argument; parameters with numbers; the dataset layout paragraph; one-sentence takeaways; the repository links.
Fix: validate the tool (achieved frame rate, spike accuracy); give reasons for the weapon, reload and respawn parameters; remove stale references when condensing a table; add a limitation sentence even in a short paper.

### 7.4 Advisor/lab, frame-rate variation user study with a model (CHI 2023)

Type: U-FPS + MEAS + MODEL. CHI 2023 full paper.

Chain:
- Phenomenon: "variation in frame rates can degrade the player's experience even while the average stays high".
- Gap: prior studies "have only examined the average frame rate, with no consideration for frame rate variation".
- Value for three audiences: players, game developers, computer system developers (plus cloud game streaming).
- Goal sentence: "This paper presents a 33-person user study that evaluates the impact of frame rate variation on users playing three different computer games."
- Sub-questions (inferred): does the average predict QoE; which variation metric predicts QoE overall and per game; what floor gives acceptable QoE.

Design card:

| Item | Value |
|---|---|
| IVs | game (Rocket League, Valorant, Strange Brigade) x target (60, 120 Hz) x 7 variation conditions |
| DV | MOS 1.0 to 5.0 and acceptable Yes/No after each 1-minute round |
| Rounds | 45 (3 games x 1 practice + 14); about 60 minutes |
| Order | random shuffle, one game at a time, one target rate at a time |
| N | 33; $15 gift card plus class credit |
| Validation | local latency 17.7 ms (SD 2.3) by camera, 5 repetitions |
| Pilot | 3 volunteers |

Analysis order: demographics, per-game box plots and ANOVA with Bonferroni t tests, QoE vs frame rate average with regression, vs frame time SD, vs the 95 percent floor in f/s and as percent of target, model table, acceptability thresholds.
Results sentence pattern: floor around 42 percent almost always acceptable.
Scoping: "applicable to the range of frame rates we tested, so 60 Hz to 120 Hz", with a separate Limitations section.

Copy: perceptual anchors for levels, normalizing the predictor, per-group checks reported even when they fail, applicability range, practitioner recipe.

### 7.5 Advisor/lab, measurement study (IMC 2022)

Type: MEAS (no participants).

Chain:
- Context: cloud and high-capacity networks have created an emerging market, with a market size and growth rate from a cited report.
- Problem: server-side processing adds traffic and round-trip latency.
- Gap 1: no comparison across systems under congestion. Gap 2: prior congestion work covered only TCP Cubic, not BBR.
- Goal: "Our goal is to assess the response and recovery for the cloud-based game streaming systems considering congestion arising from both network capacity limits and competing traffic".

Design card:

| Item | Value |
|---|---|
| Systems | Stadia, GeForce Now, Luna |
| Factors | 3 capacities x 3 queue sizes x 2 TCP variants |
| Repetitions | 15 per condition, about 48 hours, striped order |
| Workload | scripted 9-minute session of one game; competing bulk TCP flow from 185 s to 370 s |
| Metrics | bitrate, normalized bitrate difference, response and recovery times, adaptiveness, loss, RTT, frame rate |
| Testbed | Windows 10 client with Chrome, iperf client and server, Raspberry Pi 4 router with tc, netem, tbf |

Presentation order: time series with 95% CI for one capacity, heatmaps over all cells, definitions, scatter of two derived metrics, QoE indicators in tables. Limits in Section 5.

Copy: scripted repeatable play, fairness equalization, validity checks of the bottleneck, striped order, explicit scope sentence ("our focus is on a comparison of congestion response, not necessarily the quality of the individual connections").

### 7.6 Other examples in brief

- Thesis (student): two within-subjects studies, 38 and 23 users, hypotheses H1 to H3, adaptive time delay with abrupt, smooth and keep on-off onset; Zombiefield 16 rounds of 75 s, Last Stand 20 rounds of 80 s; QoE slider and Yes/No; descriptives only; a replot against one prior study.
- Advisor ISM 2016: a custom Puck Hunt game; 11 delay levels x 3 speeds x 5 repetitions = 165 rounds; 32 users; selection time, clicks, hit fraction, one responsiveness rating; base delay measured by a 1000 f/s camera (93, 99, 101, 101, 112 ms); exponential model with a delay by speed term.
- Advisor WNS3 2018: ns-3 BBR' module; validation against the specification and three published scenarios; comparison with CUBIC; wired and 4G LTE; about 75 new lines in 3 core files.

---

## 8. Scoping and hedging claims

### 8.1 Where claims are scoped

| Position | Student pattern | Advisor pattern |
|---|---|---|
| Abstract and Introduction | a result stated plainly with a number or a trend word | may state a curve shape flatly ("target selection time is exponential with delay"); the body then hedges |
| Results | trend words: "rises sharply", "flattens", "nearly linear"; significance wording in one section only | what the graph shows, similar or different, mechanism |
| Discussion | thresholds softened: "below about 50 ms" after "will always be acceptable" in Results | explains disagreement with prior models by differing ranges ("may be because", "likely because") |
| Limitations | single enemy and weapon, fixed levels, one-minute rounds, each ending in "may" or "possibly" | CPU-only load, one hardware setup, male and college sample, 3 genres, unfamiliar game, home setups, fixed settings (CHI 2023) |
| Conclusion | states findings, credits earlier papers for the details | "a step towards" framing at both ends (ISM 2016); "Preliminary" in abstract and conclusion (WNS3 2018) |

### 8.2 Hedge vocabulary seen

- Student: "suggests", "indicates", "likely", "may", "We conjecture", "largely", "somewhat", "about", "comparatively", "potentially", "slightly", "has the potential", "promising", "could be attributed", "much", "relatively", "visible", "albeit more gradually", "minimally", "largely unsuitable".
- Advisor: "can be an effective predictor", "appears to be", "may not be accurate", "perhaps", "possibly a linear, but more likely an exponential", "generally", "mostly", "in some cases", "giving some confidence", "likely pertain to other human-computer interactions".
- Rule: one hedge word per causal claim; none on a directly measured number; "about" with rounded numbers.
- Hedge mechanism claims and generalizations, not measurements.

### 8.3 Scope sentences to include

1. Range: `Our results apply to the {range} we tested, so {low} to {high}; extrapolation beyond it should be done cautiously.` (CHI 2023 form)
2. Game and genre: `The platformer provides baseline data for games with similar mechanics.` State what the result does not cover (fighting, rhythm, racing games in the FDG 2026 paper).
3. Sample: `Our participants were {college students, mostly male}.` (advisor Limitations form)
4. Hardware: one setup, no changes to settings.
5. Illustration: `Some analysis of the dataset is presented to illustrate its use.` (Lead Rush)
6. Companion: results imported from the full paper are credited to it.
7. Replication: generalization relies on agreement with prior studies, stated as "valuable for generalizing findings beyond the experience of any individual experiment".

### 8.4 Claims discipline

- Claim only what a condition level showed; a threshold between tested levels is "about", and says it is read off a fit.
- Do not use "significantly" without a test, and do not give a magnitude word ("dramatically") without numbers (the WNS3 paper does; do not copy).
- Keep the same number for a recurring claim in all sections.
- Move generalization to Limitations or Future Work (the thesis does this); keep the Abstract to what was measured.
- Implications address named groups: players, developers, system developers such as cloud gaming platforms.

---

## 9. Gaps in the student corpus that a new draft should close

These are things the student's papers leave out or do inconsistently. A draft in the student's voice that still reads as theirs should still report them, because the advisor's rules and the evaluator expect them.

| Gap | Seen in | Fix |
|---|---|---|
| no recruitment, compensation, ethics, demographics | platformer paper, Lead Rush paper, demo | report each item or mark the fact missing in plan.yaml |
| no stated reason for a design decision | levels in TOMM, fixed 60 f/s, weapon and reload parameters | add a reason clause or the honest bare statement |
| no manipulation check on the tool | Lead Rush paper | measure achieved frame rate and spike accuracy |
| observation count unmatched to N times rounds | TOMM, platformer | state the unit of analysis |
| hypotheses never revisited | thesis | revisit by number in the Summary |
| collected items never analyzed | thesis Yes/No items | analyze or say why not |
| gender counts exceed N | thesis Zombiefield | check sums |
| threshold not tested | 50 ms in platformer | word as read off the fit |
| one value reported differently in sections | TOMM saturation point | compute once, reuse |
| stale text after condensing | demo | re-read every sentence that cites a removed table |
| missing Limitations | Lead Rush paper, demo | add 2 to 5 sentences |

---

## 10. Checklist an agent can run

Mark each item pass or fail in the plan. Fail items go to the revise loop (module 11).

Classification
1. The plan names a primary type from the taxonomy and any secondary types.
2. The page limit matches the type (DEMO 2 pages; short TEST 3 to 4).
3. If JEXT, the earlier paper is named and the extension is listed.

Question and chain
4. One phenomenon sentence, one mechanism, one gap sentence with a missing variable, action, range, comparison or tool.
5. A goal sentence ("This paper presents ...", "Our goal is ..."); numbered hypotheses only for a thesis or a prediction-based design.
6. Stakes named for at least two audiences.

Design
7. IV levels listed in a table, with a baseline level and a reason for the level set (real systems, pilot, or anchors).
8. At least one performance DV and one QoE DV; the QoE item text and anchors are written out.
9. Within-subjects declared in words; order method named (Latin square keyed to a session ID, or shuffle); practice at both extremes, data discarded or not stated.
10. Rounds: length, count, session minutes; rest rule if the session is over 15 minutes.
11. Constants listed: engine, VSync, refresh, resolution, input device, headphones, settings locked.
12. N and the unit of analysis stated, and observations counted.
13. A manipulation check reported with device, trials and result (latency, frame rate, spike length, bottleneck).
14. Pilot mentioned only if one ran; what it tuned.

Protocol
15. Recruitment channels, scheduling tool, compensation (and top-score prize if used), IRB and signed consent.
16. Demographics: N, age M, SD and range, gender counts that sum to N, self-ratings 1 to 5, reaction time if measured.
17. Hardware sentence with display, CPU, GPU, RAM, OS, mouse, engine version.
18. Exclusions stated (number and rule, or none).

Rationale
19. Each design decision in Methods carries a reason clause or is written bare; no invented reasons.
20. At least one `We did not X because Y` sentence in Methods.

Analysis plan
21. Descriptives per condition with 95% CI first, then each DV in the order: manipulation check, demographics, QoE, performance, grouping variables, model or comparison (module 03 for tests, module 04 for figures).
22. Every DV that is collected appears in Results, and every hypothesis is revisited.

Scope
23. A range sentence (applies to the range tested).
24. Hedge on every causal mechanism; none on measured numbers; one value per recurring claim across sections.
25. Limitations list the single game, level set, round length, sample and hardware, each with "may" or "possibly".
26. Implications name players, developers and system developers.
