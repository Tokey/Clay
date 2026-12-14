# LexiClay module tests

Each test checks one LexiClay module in isolation (design: `research/R3_paper_writer_architecture.md`, D5). A fresh agent
(Sonnet, medium effort) sees only one input bundle of at most 90 KB, built by `make_bundle.py`. The bundle holds the router `SKILL.md`,
the module under test (whole sections dropped when needed and listed at its end) and the test's inputs. The agent may not open
`corpus/`, `analysis/` or the other modules. Grading is done afterwards, outside the agent: by script, by ClayValuator or by a
separate grading agent.

    python tests/make_bundle.py <Txx> <module file> [--no-contents] [--drop 2.9 ...] [--extra file ...]

## Inputs

| Test | Module | Input | Notes |
|---|---|---|---|
| T01 | 01 study design | `T01/input/facts.md`: facts of a published lab study (MMSys 2023, 3D target selection with latency) | No module, exemplar or rule cites this paper. Facts only; the paper's framing, figures and structure are left out |
| T03 | 03 analysis | `T03/data/`: **synthetic** latency study (`make_data.py`, seeded) | Planted: 1 incomplete participant, 2 away rounds, base latency in the logs |
| T04 | 04 figures | the T03 data and `clayplot.py` | |
| T05 | 05 structure | the T01 facts and `templates/plan.yaml` | |
| T06 | 06 voice | `T06/input/`: 4 passages (intro, method, results, discussion) from dev-set generic LLM drafts | Scored with the dev and sealed models. T06b adds student exemplars; T06c adds exemplars and the module 11 loop. Kept local |
| T08 | 08 related work | `T08/input/refs.bib`: 12 Claypool-corpus papers with abstracts | |
| T09 | 09 LaTeX | `templates/chiplay/` | Run inline, no agent |
| T10 | 10 avoid tells | the synthetic study's results, given in the prompt | |

## Results (2026-12-13)

Every test meets its bar. T06 meets it with the skill's full voice procedure (T06c); module 06 alone does not. The
numbers are in the README ("Module tests") and `docs/PROJECT_LOG.md`; each test's `out/notes.md` lists the gaps its agent
reported.

| Test | Result |
|---|---|
| T01 | Rubric mean 4.0, then 4.4 after the module 01 fixes (`grade.md`, `grade2.md`; rerun output in `out2/`) |
| T03 | Reproducible, schema-valid, 0 check errors; every statistic matches `verify.py` (pilot `out/`, rerun `out2/`) |
| T04 | Student look in all three figures |
| T05 | Every section inside the student band |
| T06 | Sealed model: module 06 alone 0-1 of 4 passages in band; with exemplars and the dev loop (T06c) 3 of 4. Kept local (inputs are LLM drafts) |
| T08 | 0 citation errors; sealed blend 0.97 |
| T09 | Builds; anonymous (`T09/result.md`) |
| T10 | No avoid-tells findings; sealed blend 0.96 |

The end-to-end test T-E2E, the rebuild of a held-out published paper from its study notes, is in `rebuild/` ([`rebuild/README.md`](rebuild/README.md)); the rebuild meets all bars at a single read of the held-out sealed model (blend 0.983).

Sealed-model reports for the published outputs are in `sealed/`. Graders: `T03/verify.py` (independent recompute), `T01/grade.md` and
`grade2.md` (grading agent), `T09/result.md`, and ClayValuator reports (`*score*.json`).
