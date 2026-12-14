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
| `skill-modules-wave1.js`, version 2 (the file here) | Finish 03, 04, 05; write 01, 06, 08, 09, 10, each from one bundle of at most 90 KB (`scripts/make_module_inputs.py`) | 8 (5 runs: a 1-agent pilot, then 1, 2, 2 and 2) | Sonnet, medium effort | All 8 modules written, about 835k tokens |
| `deep-read-full.js` | Deep read of all 159 works with one model at max effort | 159 | Fable, max | Ended at the 5-hour usage limit with 3 works done |
| `deep-read-tiered.js` | The same deep read in four tiers by how much a paper counts as evidence (`analysis/anatomy/voice/`) | 154 | Fable high (student first-author), Sonnet high (2022 on), Sonnet medium (2015-2021), Haiku medium (before 2015) | 154 of 154 in 32.7 minutes, 12.1 million tokens |
| `deep-read-synthesis.js` | Tally the deep-read notes by era, compare them with the skill, try to refute each proposed change | 11 | Sonnet (newest groups, synthesis, checks), Haiku (older groups) | 266 habits; 15 changes proposed; 5 kept, 5 corrected, 5 dropped |
| `apply-deep-read-changes.js` | Apply the 10 surviving changes to the modules, then review the diff | 2 | Sonnet, high and medium | 10 changes applied; 3 problems found and fixed in review |
| `clay-docs-in-voice.js` | Write the README and `docs/AI_Collaboration/README.md` with the skill, each followed by a fact check | 4 | Fable high (writers), Sonnet medium (checkers) | See `docs/PROJECT_LOG.md` |
| `clay-finish-a.js` | Finish the project: decision and reference sections of R2-R4, ClayMark suggestions for the private test paper, notes and generic drafts for the contrastive pairs, 8 hard negatives for the dev model, study notes for the rebuild test | 17 | Sonnet medium (reports, suggestions, hard negatives, notes), Haiku low (pair notes and drafts, bibliography), Sonnet low (pair drafts) | 17 of 17, about 1.03 million tokens |
| `clay-finish-b1.js` | Write the contrastive-pair notes and the R4 summary | 2 | Sonnet, medium and low | Done; its review found 7 of 24 pairs with the wrong section or voice |
| `clay-pairs-redo.js` | Fact notes and generic drafts for the 11 replaced pairs | 3 | Haiku low, Sonnet low | 3 of 3 |
| `clay-pairs-explain-v2.js` | Rewrite `skill/lexiclay/exemplars/contrastive_pairs.md` from the measured pairs | 1 | Sonnet, medium | Done; then checked and renumbered by script |
| `clay-rebuild-heldout.js` | Rebuild a held-out published paper from study notes, blind (`tests/rebuild/`) | 8 | Fable high (writers), Sonnet medium (claim checkers) | 8 of 8 |
| `clay-rebuild-revise-r1.js`, `clay-rebuild-revise-r2.js` | Revision rounds 1 and 2 of the rebuild on the held-out dev model | 10 and 6 | Fable high (writers; Sonnet high for one small edit), Sonnet medium (claim checkers) | See `tests/rebuild/README.md` |
| `clay-docs-critic.js` | Cross-check the numbers and facts of the documents before release, one bundle per reader | 2 | Sonnet, medium | 2 of 2, 130,199 tokens; 11 findings, all checked against the run records and fixed |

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
