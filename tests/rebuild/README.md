# Rebuild test: a held-out published paper, written again from its study notes

This test checks the whole skill on a paper whose real text exists. The student's FDG 2026 paper on frametime spikes in a 2D platformer (`T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual`, 3,755 words in the body) was held out from both evaluator models. A team of agents then wrote the paper again from study notes alone, revised it with the held-out dev model, and the held-out sealed model scored the result once. The rebuilt paper, its notes and its figures stay on the developer's machine; this folder holds the protocol, the scripts and the result.

## Protocol

1. **Models.** Both models were retrained without the paper's work family, that is, the paper and the LLM negatives written from it: `python -m clayvaluator.train --root .. --extra <dirs> --tag dev_ho --exclude-work T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual`, and the same with `--tag sealed_ho` and the sealed drafts. The dev_ho model includes the 8 hard negatives of the dev model.
2. **Study notes.** An agent (Sonnet, medium) read the paper and wrote `facts.md` (66 notes on the design, the procedure, the results and the citations, numbered as in the paper) and `results.json` (54 values). A second agent (Haiku, low) wrote `refs.bib` (21 entries). The R² values of the paper's two results tables (16 values) and the monitor resolution were added to `results.json` by hand. The data are not public, so the figures are the paper's own figures, cropped from the PDF, with the running header cut off.
3. **Writer bundles.** `prep.py` builds one bundle per writer from the skill (the router, the modules for the writer's sections, the exemplars and the phrasebank) and the notes. Every line that names the paper was removed (124 lines).
4. **Writing.** Four writers (Fable, high effort) wrote the method, the results, the introduction with related work, and the discussion through the conclusion with the abstract and the title. A claim checker (Sonnet, medium) followed each writer. A writer scored its own text on dev_ho at most twice. Workflow: `workflows/clay-rebuild-heldout.js`.
5. **Assembly.** The lead agent assembled `main.tex`, built the PDF and ran `check_paper.py` (numbers against `results.json` and `facts.md`, citations against `refs.bib`, anonymity).
6. **Revision.** Rounds of module 11 on dev_ho. Each round starts from `revise_bundle.py` with the sentence map, its bundles are filtered by `clean_bundles.py`, writers revise copies of their sections, and `select_round.py` scores every combination of the revised sections inside the whole paper and keeps the best one. Workflows: `workflows/clay-rebuild-revise-r1.js` and `clay-rebuild-revise-r2.js`.
7. **Final read.** One read of the final text on sealed_ho. For comparison, the original paper is scored on dev_ho and sealed_ho with `--exclude`, and `overlap.py` measures the 7-word sequences that the rebuild shares with the original.

## Scripts

| Script | What it does |
|---|---|
| `prep.py` | Builds the writer bundles, the LaTeX skeleton and the figure placeholders |
| `clean_bundles.py` | Removes from revise bundles every line with 2 or more 7-word sequences found in the held-out paper and in no other paper by the authors; can join two bundles |
| `select_round.py` | Scores every combination of a round's revised sections inside the paper with the dev_ho model loaded once; keeps the combination with the highest lowest chunk, then the highest capped blend, with no author's section score falling by more than 0.02 |
| `mix_search.py` | Scores every mix of paragraphs from several versions of one section, first as the section alone and then the best mixes inside the paper, and picks one by the rule of `select_round.py` |
| `overlap.py` | Share of the rebuild's 7-word sequences found in the original, and the longest shared run |
| `leak.py` | Counts the lines of a bundle that carry wording of the held-out paper |

The paths in the scripts are those of the developer's machine (`H:/Project Clay/`).

## Result (2026-12-14)

The rebuilt paper meets all three bars at the single sealed read. Table 1 shows the scores of the whole paper after each step. The full summary, without the rebuilt text, is in `validation/results/rebuild_heldout.json`.

Table 1. Scores of the rebuilt paper and of the original.

| Text | Model | Student | Advisor | Blend | Lowest chunk (student, advisor) |
|---|---|---|---|---|---|
| First complete draft | dev_ho | 0.988 | 0.952 | 0.974 | 0.955, 0.887 |
| After round 1 | dev_ho | 0.992 | 0.963 | 0.980 | 0.976, 0.945 |
| After round 2 | dev_ho | 0.992 | 0.971 | 0.984 | 0.981, 0.951 |
| After round 3, the final text | dev_ho | 0.992 | 0.973 | 0.985 | 0.981, 0.951 |
| Final text, the single read | sealed_ho | 0.991 | 0.970 | 0.983 | 0.978, 0.944 |
| The original paper | dev_ho | 0.883 | 0.638 | 0.785 | |
| The original paper | sealed_ho | 0.887 | 0.601 | 0.773 | |

The first draft was already above all three bars on the dev model, as the four writers worked from the skill's exemplars and scored their own sections. The three rounds followed the stop rule of module 11 (two rounds in a row gained less than 0.005). Round 1 kept the related work, the method and the results, rejected the limitations because the student score fell by 0.125, and discarded the discussion (see below). Round 2 kept the related work, the method and the discussion. Round 3 used no model tokens: a script scored 343 paragraph mixes of the limitations and 256 of the discussion, and one mix raised the advisor score of the limitations from 0.383 to 0.813 with the student score unchanged (0.854 to 0.853). The dev and sealed scores of the final text differ by 0.003 or less.

The original paper scores lower than the rebuild on both models, at the 20th percentile of the authors' papers for the blend. Two factors contribute. The copy guard ignores 19 sentences of the original that repeat the student's earlier papers word for word, and a text revised against the dev model moves toward the center of the authors' measured profile, while a real paper varies around that center. A score therefore measures how close a text is to the profile; it does not decide who wrote the text.

The rebuild shares 66 of its 7-word sequences with the original (1.5%). The longest shared run is 15 words ("while the effects of frame rate on player performance and QoE have been studied extensively"); it comes from a slot template of module 05, which the student uses in two papers.

## Leaks found during the test

- **Writer bundles.** The keyword filter removed 124 lines that named the paper. Afterwards, a 7-gram comparison with the paper found about 6 more lines of skill text taken from the paper without its name: 4 slot templates and 2 quoted sentences (one tagged `S-spike26`, which the filter's `spikes26` did not match).
- **Revision round 1.** The discussion bundle held 3 paragraphs (162 words) of the original's own discussion, which the filter missed ("Frametime spikes" with a space, "Large Gap"). The discussion writer reported the leak itself. Its revision was not used in any selection, and every later bundle was filtered with `clean_bundles.py`, which needs no keywords.
- **The skill.** The skill was built with this paper in its corpus, so its measured targets, exemplars and phrasebank include it. Only the two models were retrained without it. A cleaner test would rebuild the skill's statistics without the paper, or hold out a paper that is newer than the skill.

## Cost

Three workflow runs with 24 agents used 1,887,944 subagent tokens: the writers 584,796, round 1 744,477 and round 2 558,671. The study notes and the bibliography were written by 2 agents of the finishing run (`workflows/clay-finish-a.js`) and are not included.

