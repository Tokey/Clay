# Workflow scripts

These are the multi-agent scripts that Claude Code's Workflow tool ran for this project. Each `agent()` call starts one subagent. Results and files were written into this repository.

| Script | Purpose | Agents | Models used | Outcome |
|---|---|---|---|---|
| `style-research.js` | First research sweep: stylometry, LLM tells, prose linting, academic genre, Claypool's advice, venue format, skill design | 8 | Opus (inherited) | First-generation reports, superseded by v2 |
| `style-research-v2.js` | Research reports R1-R4 (`research/`) | 4 | Opus (inherited) | R1-R4 |
| `corpus-deep-analysis.js` | Dissect each paper into the seven-part anatomy (`analysis/anatomy/`) | 33 | Opus (inherited) | Most anatomies |
| `corpus-analysis-completion.js` | Finish the anatomies and R4 | 26 | Opus (inherited) | Hit the 5-hour usage limit; the rest was done by scripts |
| `llm-negatives.js` | Write topic-matched LLM drafts for ClayValuator (2-3 papers per agent) | 19 | Per job: 9 Opus, 5 Sonnet, 5 Haiku; medium effort since 2026-12-04 | 7 drafts before the usage limit |
| `skill-modules-wave1.js`, version 1 | Write LexiClay modules 01, 03, 04, 05, 08 | 5 | Opus (inherited) at xhigh effort | Hit the usage limit; partial 03, 04, 05 saved |
| `skill-modules-wave1.js`, version 2 (the file here) | Finish 03, 04, 05; write 01, 06, 08, 09, 10, each from one bundle of at most 90 KB (`scripts/make_module_inputs.py`) | 9 (1 pilot, then 2 at a time) | Sonnet, medium effort | All 9 modules written, about 835k tokens |

"Inherited" means the script named no model, so the agent ran on the session's model and effort.

Since 2026-12-04 every script names a model and an effort for each agent:

| Model, effort | Used for |
|---|---|
| Haiku, low | Mechanical work |
| Sonnet, medium | Drafting, LLM negatives, module tests |
| Opus, high | Only the end-to-end test and the final rules review |

The same date brought three more rules:

- Each agent reads one input bundle of at most 90 KB, prepared by a script.
- Agents save their files in parts.
- At most 5 agents run at a time, after a 1-agent pilot.

See `docs/PROJECT_LOG.md`.

The paths in the scripts (`H:\Project Clay`) are the original machine's; change `P` at the top of a script to rerun it elsewhere.
