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
| `deep-read-full.js` | Deep read of all 159 works with one model at max effort | 159 | Fable, max | Ended at the 5-hour usage limit with 3 works done |
| `deep-read-tiered.js` | The same deep read in four tiers by how much a paper counts as evidence (`analysis/anatomy/voice/`) | 154 | Fable high (student first-author), Sonnet high (2022 on), Sonnet medium (2015-2021), Haiku medium (before 2015) | 154 of 154 in 32.7 minutes, 12.1 million tokens |
| `deep-read-synthesis.js` | Tally the deep-read notes by era, compare them with the skill, try to refute each proposed change | 11 | Sonnet (newest groups, synthesis, checks), Haiku (older groups) | 266 habits; 15 changes proposed; 5 kept, 5 corrected, 5 dropped |
| `apply-deep-read-changes.js` | Apply the 10 surviving changes to the modules, then review the diff | 2 | Sonnet, high and medium | 10 changes applied; 3 problems found and fixed in review |
| `clay-docs-in-voice.js` | Write the README and `docs/AI_Collaboration/README.md` with the skill, each followed by a fact check | 4 | Fable high (writers), Sonnet medium (checkers) | See `docs/PROJECT_LOG.md` |

"Inherited" means the script named no model, so the agent ran on the session's model and effort.

Since 2026-12-04 every script names a model and an effort for each agent:

| Model, effort | Used for |
|---|---|
| Haiku, low | Mechanical work |
| Sonnet, medium | Drafting, LLM negatives, module tests |
| Opus, high | Only the end-to-end test and the final rules review |

Since 2026-12-14 (the user asked to save tokens and to give easier tasks to cheaper models):

| Model, effort | Used for |
|---|---|
| Script, no model | Anything countable: revision checks, paper checks, quote checks, paragraph-mix search |
| Haiku, medium | Papers from before 2015, tallies of older notes, extraction |
| Sonnet, medium or high | Claim checks after a writer, papers from 2015 on, synthesis, reviews, acceptance tests |
| Fable, high (never max) | The hardest writing: section revisions, the student's first-author papers, documents in the authors' voice |

Bundles are about 45 KB per agent, and an agent scores a text at most 2 times.

The same date brought three more rules:

- Each agent reads one input bundle of at most 90 KB, prepared by a script.
- Agents save their files in parts.
- At most 5 agents run at a time, after a 1-agent pilot.

See `docs/PROJECT_LOG.md`.

The paths in the scripts (`H:\Project Clay\Clay`) are the original machine's; change `P` at the top of a script to rerun it elsewhere.
