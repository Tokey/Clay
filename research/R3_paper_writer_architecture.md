# R3: Architecture of a modular, testable paper-writer skill (Project Clay)

Status: complete (2026-12-14); "As built" notes record where the build differs from the plan.

## Summary

This report asked how to build a paper-writer skill that is modular, testable and able to write in the voice of two
specific authors. It surveyed LLM paper-writing pipelines (F1), Anthropic's Agent Skills guidance (F2), research on style
imitation (F3), research on following many constraints at once (F4) and the genre structure of research articles (F5).
Every working pipeline separates planning from drafting, drafts in pieces and adds an external critic. Their failures sit
at the boundaries: numbers not traced to analysis, unchecked citations, leftover placeholders, and model-reviewer scores
mistaken for human judgment. None of them targets one author's voice. Exemplars help but saturate quickly, explicit style
rules add little, and models keep only a handful of constraints in force at once. The report therefore decided on one
skill, LexiClay, with a short router and level-3 modules read one stage at a time (D1, D2); a fixed hand-off from plan to
analysis to figures to draft to check to revise (D3); drafting in voice from the first draft with authentic exemplars and
a small active rule set (D4); code for everything checkable, including numbers and citations; an evaluator loop that
keeps a revision only if the score rises; and one test per module (D5). The build follows these decisions. It merges
modules 01 and 02, adds a PDF-marking module, and does not yet run the end-to-end rebuild test.

## Findings

### F1. LLM paper-writing pipelines: how they split the work, and what failed

All IDs below were confirmed through one arXiv API query (export.arxiv.org, 2026-12-03). Details beyond the
abstracts are marked as coming from the full text once they are read.

- **The AI Scientist v1** (Lu, Lu, Lange, Foerster, Clune, Ha; arXiv 2408.06292, 2024). Pipeline: idea generation,
  code, experiments, visualization, full paper write-up, then a simulated (LLM) review. Under $15 per paper. The
  authors validate their automated reviewer as "near-human" and report papers above the acceptance threshold
  *as judged by that reviewer*. Code: github.com/SakanaAI/AI-Scientist.
- **Independent evaluation of v1** (Beel, Kan, Baumgart; arXiv 2502.14297, 2025). Failures: poor novelty checks;
  42% of experiments failed on coding errors; manuscripts had a median of 5 citations, mostly outdated (5 of 34 from
  2020 or later); structural errors (missing figures, repeated sections, placeholder text such as
  "Conclusions Here"); some papers had hallucinated numerical results; quality "resembles a rushed undergraduate
  paper". Lesson for us: the write stage must be fed only verified numbers, and a structural validator must catch
  placeholders, duplicates and missing figures before any style scoring.
- **The AI Scientist v2** (Yamada, Lange, Lu, Hu et al.; arXiv 2504.08066, 2025). Adds agentic tree search over
  experiments, drops human code templates, and adds a vision-language-model (VLM) feedback loop that critiques the
  content and look of figures. Of 3 fully autonomous ICLR-workshop submissions, 1 scored above the average human
  acceptance threshold. Code: github.com/SakanaAI/AI-Scientist-v2.
- **Agent Laboratory** (Schmidgall, Su, Wang, Sun et al.; arXiv 2501.04227, 2025). Three stages: literature
  review, experimentation, report writing, with optional human feedback at each stage. Human feedback at each stage
  "significantly improves the overall quality"; 84% cost reduction vs. earlier autonomous systems.
- **data-to-paper** (Ifargan, Hafner, Kern, Alcalay, Kishony; arXiv 2404.17605, 2024). Interacting LLM agents
  follow a stepwise research process while the platform programmatically back-traces information flow, so every
  number in the paper is chained to code output and data. Simple goals: 80-90% of autonomous manuscripts
  recapitulated peer-reviewed results without major errors; as goal complexity grows "human co-piloting becomes
  critical". Lesson: our analysis module should emit a machine-readable results file, and the write module may only
  cite numbers that exist in it.
- **Hidden pitfalls of AI scientist systems** (Luo, Kasirzadeh, Shah; arXiv 2509.08713, 2025). Four failure
  modes: inappropriate benchmark selection, data leakage, metric misuse, post-hoc selection bias. Trace logs and
  code expose these far better than the final paper alone. Lesson: keep a per-paper provenance log (plan, analysis
  scripts, results JSON, figure scripts) beside the LaTeX.
- **Jr. AI Scientist** (Miyai et al.; arXiv 2511.04583, 2025). Starts from a mentor's baseline paper, finds its
  limitations, extends it and writes a paper; submitted to Agents4Science (a venue for AI-driven papers). The author
  evaluation and the Agents4Science reviews exposed important limitations and risks. Its baseline-paper workflow is
  close to our "journal extension" study type.
- **CycleResearcher / CycleReviewer** (Weng, Zhu, Bao, Zhang et al.; arXiv 2411.00816). Researcher and reviewer
  models trained in an RL loop. Simulated review score 5.36 vs. 5.24 for human preprints and 5.69 for accepted
  papers. Lesson: an external scorer in the loop helps, but scores from a model reviewer are not human judgments.
- **AI-Researcher** (Tang, Xia, Li, Huang; arXiv 2505.18705, 2025): full pipeline to "publication-ready
  manuscript" with a Scientist-Bench benchmark.
- **STORM** (Shao, Jiang, Kanell, Xu et al.; arXiv 2402.14207, NAACL 2024). Writes grounded long articles by
  splitting *pre-writing* from writing: (1) discover perspectives, (2) simulate question-asking conversations
  grounded in sources, (3) curate an outline, then write. Against an outline-driven retrieval baseline, 25% more
  articles were judged organized and 10% more broad. Expert editors flagged new failure modes: "source bias
  transfer" and "over-association of unrelated facts".
- **Co-STORM** (Jiang, Shao, Ma, Semnani et al.; arXiv 2408.15232, EMNLP 2024). Lets a human steer a discourse
  among agents and keeps a dynamic mind map. 70% of participants preferred it to a search engine, 78% to a RAG chatbot.
- **AutoSurvey** (Wang, Guo, Yao, Zhang et al.; arXiv 2406.10252, NeurIPS 2024). Four stages: initial retrieval
  and outline generation, subsection drafting by specialized LLMs (in parallel), integration and refinement,
  rigorous evaluation and iteration. Code: github.com/AutoSurveys/AutoSurvey.
- **SurveyForge** (Yan, Feng, Yuan, Xia et al.; arXiv 2503.04629, 2025). Names the remaining gaps vs. human surveys
  as *outline quality* and *citation accuracy*; fixes the outline by "analyzing the logical structure of
  human-written outlines". This supports deriving our section skeletons from the authors' own papers.
- **LongWriter / AgentWrite** (Bai, Zhang, Lv, Zheng et al.; arXiv 2408.07055, 2024). Models struggle to output
  more than about 2,000 words because SFT data rarely contains longer outputs; AgentWrite splits the task into a plan
  (sections or paragraphs with word budgets), then writes each piece in order, reaching 20,000+ words.
  Lesson: draft section by section against a plan with word budgets, never a whole paper in one call.
- **MatPlotAgent** (Yang, Zhou, Wang, Cong et al.; arXiv 2402.11453, ACL Findings 2024). Scientific-plot agent
  with three modules: query understanding, code generation with iterative debugging, and *visual feedback* from a
  multimodal LLM looking at the rendered figure. Its GPT-4V-based automatic scoring correlates strongly with
  human scores (MatPlotBench, 100 cases). This is the pattern our figure module should copy.

Pattern across systems: every working system separates (i) planning/outline from (ii) drafting, and drafts in
pieces; most add (iii) an external critic (LLM reviewer, VLM figure critic, compiler, human). The failures are
almost always at the boundaries: numbers not traced to analysis, citations not checked, placeholders and duplicate
sections not caught, and model-reviewer scores mistaken for human acceptance. None of these systems targets a
*specific author's* voice. All of them produce generic ML-paper prose, which is the gap Project Clay fills.

**AI Scientist write-up details (full text, arXiv 2408.06292v3 Sec. 3 and Sec. 6).** The write-up fills a LaTeX
template *section by section* (intro, background, methods, setup, results, conclusion; related work last) with all
earlier sections in context, per-section tips, and the instruction "before every paragraph, include a brief
description of what you plan to write in that paragraph in a comment". Each section gets one self-reflection round.
References come from 20 rounds of Semantic Scholar queries, and the BibTeX is appended automatically "to guarantee
correctness". A final pass removes repetition ("overly verbose and repetitive" first drafts), and LaTeX/linter
errors are piped back for repair. Their limitations list is the best catalogue of write-stage failures: it fails to
reference figures correctly and hallucinates file paths; it "struggles to compare the magnitude of two numbers";
plots are sometimes unreadable and tables overflow the page (no vision); it hallucinated hardware details; and when
an early prompt demanded confidence intervals and ablations it lacked, it "would sometimes hallucinate an entire
ablations table", fixed by telling it to "only include results it directly observed". Lesson: never require a
section element the data cannot support, and compute every comparison ("X is 23% lower") in code.

**AI Scientist v2 details (full text, arXiv 2504.08066v1 Sec. 3.4 and 4).** The VLM reviewer gets screenshots of
each figure, its caption, and the text that cites it ("Figure X"), and checks figure-caption alignment, clarity
(missing legends, unclear labels) and duplicated figures between main text and appendix. The authors' own review
of the accepted workshop paper still found: inaccurate citations, missing key references (textbook citations
instead of the original), a caption that misread validation loss, a claim contradicted by its own Figure 5,
terminology drift ("embedding states" vs. "hidden states"), and about 57% train/test overlap in the code.
Lesson: figure checks must compare the *claims in the text* with the *data in the figure*, not only the look.

**2025-2026 systems and audits (verified by a second arXiv API query plus two full texts).**
- **PaperOrchestra** (Song, Song, Pfister, Yoon, Google; arXiv 2604.05018, 2026; COLM 2026 per research.google).
  Five agents: (1) an *Outline Agent* turns raw materials (idea.md, experimental_log.md) into one JSON with
  three keys, `plotting_plan` (plot types, data sources, aspect ratios), `intro_related_work_plan` (search
  strategy) and `section_plan` (content bullets + citation hints for baselines, datasets, metrics); (2) a
  *Plotting Agent* (PaperBanana, Zhu et al. 2026) with a VLM critic that re-renders until visual artifacts are gone,
  then writes context-aware captions (20-30 calls); (3) a *Literature Review Agent* that finds candidates by web
  search and keeps only those that resolve to a Semantic Scholar entry (fuzzy title match, Levenshtein ratio > 70,
  year bonus, abstract required, before a cutoff date), then auto-builds the .bib and drafts Introduction and Related
  Work citing only verified papers; (4) a *Section Writing Agent* that pulls numbers from the experimental log into
  tables and writes the rest (1 call); (5) a *Content Refinement Agent* driven by simulated review that **accepts a
  revision only if the overall score rises (or ties with non-negative sub-scores) and reverts and halts on any
  decrease**. Refined beat unrefined drafts in 79-81% of side-by-side comparisons with 0% losses; dense input
  materials beat sparse ones for overall quality (43-56% vs. 18-24% wins); generated plots tied or beat the
  original human figures in 51-66% of matchups. Human side-by-side margins vs. autonomous baselines: 50-68% for
  literature review, 14-38% overall. A community re-implementation is packaged as a coding-agent skill
  (github.com/ar9av/paperorchestra, not official).
- **PaperRecon** (Miyai, Toyooka, Zhao, Watanabe, Yamasaki et al.; arXiv 2604.01128, 2026). A ready-made *test
  protocol*: from an existing paper build `research_overview.md` (about 463 words: motivation, method, key
  results), figures and LaTeX tables with simplified captions, a .bib with abstracts, and code; let an agent
  rebuild the paper; compare against the original. Presentation is scored with a per-paper rubric of key elements
  per section (1-5 coverage, LLM judge; "LLM-as-a-judge yielded low discriminative power, whereas rubric evaluation
  enables more discriminative assessment"). Hallucination is scored by extracting every verifiable claim and
  labeling it supported / neutral / contradictory (major: wrong numbers, fabricated results, wrong method; minor:
  overly strong generalization, imprecise wording), then re-checking contradictions with a coding agent that sees
  the source. Citations: key-set F1 plus a hallucinated-citation count. On 51 post-2025 papers, Claude Code
  (Sonnet 4.6) had the best presentation (3.86/5) but more than 10 major hallucinations per paper; Codex (GPT-5.4)
  had about 3 with weaker presentation.
- **ResearchArena** (Zhang, Wang, Galhotra, Cardie; arXiv 2605.19156, 2026). 117 papers from Claude Code, Codex
  and Kimi Code: a manuscript-only reviewer rated Claude Code at the level of the average ICLR 2025 submission, but
  manual inspection found those scores "poorly aligned" with acceptance and rewarding "plausible framing without
  verifying experimental substance"; artifact-aware review dropped scores sharply; fabricated results were one of
  the main failure modes.
- **BadScientist** (Jiang et al.; arXiv 2510.18003, 2025). Fabricated papers fooled multi-model LLM reviewers;
  reviewers often flagged integrity problems yet still gave acceptance-level scores ("concern-acceptance
  conflict"). An LLM review score is not a quality gate.
- **Agents4Science 2025** (Bianchi, Queen, Thakkar, Sun, Zou; arXiv 2511.15534). First venue with AI first authors
  and AI reviewers. A search-result summary of the paper reports that an automated checker found hallucinated
  references in a majority of submissions (about 44% had none) and that authors reported loosely related references
  and overstated results [numbers unverified; full text not read].
- **Citation hallucination at scale.** GhostCite (Xu et al.; arXiv 2602.06718, 2026): 13 LLMs fabricate citations
  at 14.23%-94.93% when asked to generate them; 1.07% of 56,381 AI/ML and security papers contain invalid citations,
  up 80.9% in 2025; 76.7% of surveyed reviewers do not check references thoroughly. Zhao et al. (arXiv 2605.07723,
  2026): 111 million references in 2.5 million papers; a conservative 146,932 hallucinated citations in 2025 alone,
  concentrated in text with signatures of AI-assisted writing. Badalova and Mayr (arXiv 2607.22693, 2026) tested
  CheckIfExist, HalluCiteChecker, Hallucinator, HalRef and RefChecker: useful early warnings, limited by reference
  extraction, metadata gaps and database coverage. Lesson: the skill must never generate a reference from memory;
  it may only cite entries that a script has resolved against a bibliographic database or the authors' own .bib.
- **Roadmap survey** (Kong et al.; arXiv 2605.18661, 2026). AI is reliable for "structured, retrieval-grounded, and
  tool-mediated tasks" and fragile for new ideas and scientific judgment; "greater automation can obscure rather
  than eliminate failure modes"; human-governed collaboration is the credible mode. It files tables and figures under
  the creation phase, separate from writing, as we do. **OutlineForge** (Bao, He, Yang; arXiv 2601.09858, 2026)
  treats outline construction as long-horizon planning and reports gains in structure and citation fidelity.

### F2. Anthropic Agent Skills guidance

Sources: Agent Skills specification (agentskills.io); "Skill authoring best practices" (platform.claude.com docs);
Claude Code "Extend Claude with skills" (code.claude.com docs); Anthropic Engineering, "Equipping agents for the
real world with Agent Skills" (2025-10-16) and "Effective context engineering for AI agents"; the skill-creator
skill (installed locally) and its eval schema. All read from copies saved on 2026-12-03.

- **Format.** A skill is a folder with `SKILL.md` (YAML frontmatter + Markdown) plus optional `scripts/`,
  `references/`, `assets/`. `name`: at most 64 chars, lowercase/digits/hyphens, must match the folder; may not contain
  "anthropic" or "claude". `description`: at most 1,024 chars, third person, says *what* and *when*. Claude Code also
  reads `when_to_use`, `argument-hint`, `arguments`, `disable-model-invocation`, `user-invocable`, `context: fork`,
  `agent`, `model`, `effort`, `allowed-tools`. In Claude Code's listing, description + when_to_use is cut at 1,536 chars.
- **Progressive disclosure, 3 levels.** Metadata (~100 tokens) is always loaded; the SKILL.md body (<5,000 tokens,
  "keep under 500 lines") loads on trigger; reference files and scripts load only when read or run, so bundled
  content is "effectively unbounded". This is what makes a 10,000+ line skill feasible: size is fine *if* it sits
  in level-3 files that are read selectively.
- **Reference rules.** Keep references one level deep from SKILL.md (nested chains get read partially with
  `head`); give any reference file over 100 lines a table of contents at the top (skill-creator says over 300); name
  files by content; use forward slashes; make clear whether a script is to be *run* or *read*.
- **Workflows and feedback loops.** For complex tasks, give a copyable checklist; use "run validator, fix, repeat";
  use the *plan-validate-execute* pattern with a machine-checkable intermediate file (e.g. `changes.json`) and
  verbose validator messages. "Prefer scripts for deterministic operations."
- **Degrees of freedom.** Low freedom (exact scripts) for fragile steps, high freedom (heuristics) where many
  answers are valid. For us: LaTeX build, numbers, figure linting = low freedom; prose = guided high freedom.
- **One skill or many.** The docs organize one skill by domain or variant (`references/aws.md`, `gcp.md`...) and
  say "if certain contexts are mutually exclusive or rarely used together, keeping the paths separate will reduce
  the token usage". `context: fork` runs a skill as an isolated subagent that "doesn't see your conversation
  history, so the skill's instructions have to stand on their own", and only works for skills with an explicit task.
- **Compaction.** After auto-compaction Claude Code re-attaches only the first 5,000 tokens of each invoked skill
  (25,000-token shared budget). The router SKILL.md must therefore be short, with the critical rules near the top.
- **Evals first.** "Create evaluations BEFORE writing extensive documentation": find gaps without the skill, build
  three scenarios, measure a baseline, write minimal instructions, iterate. Develop with "Claude A" (author) and test
  with a fresh "Claude B"; watch which files B opens and which it ignores. Test with every model you plan to use.
- **skill-creator eval layout** (`references/schemas.md`): `evals/<case>/prompt.md` (settings block + the user
  prompt), `case.yaml` (`schema_version: "1.1"`, `name`, `expected_outcome`), `graders/NN-*.md` (one verifiable
  statement each; types `llm`, `regex`, `file_exists`, `tool_used`, `tool_order`, `baseline`), `files/` with a
  `place-files.sh` scaffold. Runs go in `<skill>-workspace/iteration-N/<case>/{with_skill,without_skill}/` with
  `grading.json`, `timing.json`, `benchmark.json`; a blind comparator agent judges A/B outputs without labels. The
  same folders run under `claude plugin eval . --allow-tools Write,Edit,Bash [--scaffold]`. skill-creator also
  warns that subjective qualities such as writing style are "better evaluated qualitatively". Our evaluator
  supplies the quantitative style score that this gap leaves open.
- **Prompting guidance relevant to style.** Examples are "one of the most reliable ways to steer ... format, tone,
  and structure"; use 3-5 that are relevant, diverse and wrapped in `<example>` tags. Put long documents at the top
  and the query at the end ("up to 30 percent" better on complex multi-document inputs). "Tell Claude what to do
  instead of what not to do", and match the prompt's own style to the desired output. The context-engineering post
  advises against "a laundry list of edge cases" and recommends "diverse, canonical examples" instead; it also
  describes sub-agents that return condensed 1,000-2,000-token summaries to a lead agent. The Opus 5.5 guide notes
  that a vague ban ("avoid a generic AI look") "mostly swaps one default for another", while naming specific
  patterns works, applied iteratively.

### F3. Style imitation by LLMs: exemplars, rules, critique loops

- **Catch Me If You Can? Not Yet** (Wang, Tripto, Park, Li, Zhou; arXiv 2509.14543, 2025). 400+ authors, 40,000+
  generations per model, scored by authorship attribution (AA), verification (AV), a stylometric style model and AI
  detection. 5-shot consistently beats 0-shot, but going from 2 to 10 examples "affects the four metrics very
  little". Picking exemplars by *content similarity* lowered attribution (less stylistic diversity); length matching
  helped AA a little but hurt the style model; seeding with a real snippet of the author's text gave "the strongest
  boost" in human-likeness. Structured genres (news, email) are imitated much better than informal ones (blogs,
  forums); outputs "default to an average, generic tone and remain readily detectable as AI-written".
- **TICL** (Cho et al.; arXiv 2502.08972, 2025). Trial-Error-Explain in-context learning: generate a draft, compare
  it with the user's real text, add the failed draft as a *negative example* plus an *explanation* of the difference,
  repeat. Win rates up to 91.5% vs. the previous best; it cut the bias toward "structural and formal phrases" such
  as "additionally", "therefore". Ablation: removing the explanations causes the largest drop. Asking the model to
  explicitly analyze the style of the few-shot examples (CoT) "did not lead to consistent improvements". The final
  prompts did not transfer across models (Claude-built prompts did not help GPT-4o).
- **Register-analysis prompting** (Yang and Carpuat; arXiv 2505.00679, 2025). Describing the exemplar's style in
  Biber register terms improved style-transfer strength while preserving meaning better than other prompts, on the
  Pareto frontier for authorship imitation. Explicit *linguistic* descriptors help; vague adjectives do not.
- **Explicit stylometric instructions alone are weak.** Gupta and Ishihara (arXiv 2611.05771, 2026): across six
  frontier models, adding explicit stylometric guidance gave small, inconsistent gains (one model got worse), and
  most outputs stayed in embedding regions apart from the target author. The top model "extensively copied and reused
  sentences and phrases" from the samples. Zeng and Nini (arXiv 2603.29454, 2026): GPT-4o impersonations under four
  prompt styles did not fool forensic AV systems, partly because LLM text has *higher lexical diversity and
  entropy* than the human author's. Bhandarkar et al. (2024) found off-the-shelf LLMs "fall short" of author style
  emulation; Jemama and Kumar (arXiv 2509.24930, 2025) found prompting strategy mattered more than model size,
  with few-shot up to 23.5x better than zero-shot and continuation of an author's text the strongest.
- **Post-editing anchors to the LLM draft.** Baumler et al. (arXiv 2604.24444, 2026; pre-registered, n=81): people
  editing an LLM draft moved it toward their style, but the result "still remains stylistically closer in style to
  LLM text" than to their own unassisted writing, with less diversity. Chakrabarty, Laban, Wu (arXiv 2409.14509,
  CHI 2025) catalogue the idiosyncrasies that editing must remove. Lesson: generate in-voice from the first draft
  (exemplars + plan in the authors' structure) instead of writing generically and restyling at the end.
- **Instruction tuning creates the gap.** Reinhart et al. (arXiv 2410.16107, PNAS 2025): instruction-tuned models
  use present participial clauses at 2-5x the human rate (GPT-4o 5.3x), nominalizations 1.5-2x, "that"-clauses as
  subjects 2.6x, phrasal coordination 1.9x, even when told to match other styles; base models are closer to human.
- **Evaluation of style personalization.** Jangra et al. (arXiv 2508.06374, 2025): ensembles of diverse metrics
  beat any single evaluator; BLEU, single embeddings and LLM judges each fail alone. This supports our evaluator
  design and argues against using an LLM judge as the only style gate.
- Net reading: exemplars are necessary but saturate fast; explicit linguistic rules add a little; the large gains
  come from (i) seeding with authentic text, (ii) contrastive negative examples with explanations, and (iii) an
  external scorer in the loop. Each of these is cheap for us because we have the corpus and the evaluator.

### F4. Following many constraints at once

- **IFEval** (Zhou et al.; arXiv 2311.07911, 2023): about 500 prompts with 25 types of *verifiable* instructions,
  scored by code. Model for our deterministic checks: each rule we can verify by code, we verify by code.
- **FollowBench** (Jiang et al.; arXiv 2310.20410, ACL 2024): adds constraints one level at a time (content,
  situation, style, format, example); satisfaction falls as levels rise. **ComplexBench** (Wen et al.; arXiv
  2407.03978, NeurIPS 2024): composed constraints (and, chain, selection, nesting) are harder than the sum of parts.
- **"Curse of instructions" / ManyIFEval** (Harada et al.; arXiv 2509.21051, 2025): prompt-level accuracy (all
  instructions met) falls steadily with instruction count while per-instruction accuracy stays fairly high; e.g. a
  "characters per line" rule followed 99% / 97% alone dropped to 20% / 2% (Gemini 1.5 Pro / Claude 3.5) when
  combined with five other rules.
- **IFScale** (Jaroslawicz et al.; arXiv 2507.11538, 2025): 500 keyword rules in a report-writing task; the best
  frontier models reach only 68% at 500. Reasoning models hold near-perfect to about 150 rules then decay; others
  decay linearly or exponentially. Primacy bias peaks around 150-200 rules; errors are mostly *omissions*.
- **Phase transitions** (Vasileva; arXiv 2608.12426, 2026): reliable compliance "breaks down beyond 5-6
  simultaneous constraints"; success falls below 50% at 7 constraints for the strongest of 15 models and at 3 or
  fewer for 12 of 15. **AgentIF** (Qi et al.; arXiv 2505.16944, 2025): real agent prompts average 1,723 words and
  11.9 constraints; models do poorly on condition and tool constraints.
- **Order matters** (Zeng et al.; arXiv 2502.17204, 2025): placing constraints "hard-to-easy" works better.
  **Lost in the middle** (Liu et al.; arXiv 2307.03172, TACL 2024): accuracy is highest for information at the
  start or end of the context and worst in the middle.
- **Negative constraints backfire.** Rana (arXiv 2601.08070, 2026): violation probability of "do not use word X"
  rises with the model's prior pull toward X ("semantic pressure"), from 5% to 44% of samples; Castricato et al.
  (arXiv 2402.07896, 2024) "pink elephants" and Candussio et al. (arXiv 2607.00601, 2026) Taboo show the same.
  Paech et al. "Antislop" (arXiv 2510.15061, 2025) suppress slop patterns at sampling or training time instead of
  by prompt.
- Net reading: a 10,000-line ruleset must never be handed to the drafter as one constraint list. Each drafting call
  should carry a small active set (target 5-7 hard constraints, hardest first) plus exemplars; everything checkable
  goes to code (linters, evaluator) and comes back as *targeted, localized* revision requests; ban lists live in
  the linter and are paired with positive replacements in the prompt.

### F5. Research-article genre structure usable as module content

- **Swales CARS** (Swales 1990; 2004 revision), as summarized by USC Libraries (saved copy): Move 1 establish a
  territory (claim centrality, topic generalization, review prior work); Move 2 establish a niche (counter-claim,
  indicate gap, raise question, continue a tradition); Move 3 occupy the niche (outline purposes or announce present
  research, announce principal findings, indicate article structure).
- **CS deviates toward results and value.** Shehzad (Iberica 19, 2010, 56 CS articles from 5 journals): CS
  introductions are "result-oriented", announce principal findings explicitly even though the paper opens with an
  abstract, and embed value statements ("contribution", "efficient", "novel"); she proposes amending CARS for CS.
  Her Table 1 compiles prior rates of announcing principal findings of about 55% (physics) to about 70-75% (CS:
  Posteguillo 1999; Anthony 1999). Her earlier work analyses the CS "outlining structure" step of Move 3.
- **Abstract moves.** Hyland (2000, *Disciplinary Discourses*) gives Introduction, Purpose, Method, Product,
  Conclusion [book not re-read here; standard citation]; RAAMove (Li et al., arXiv 2403.15872, LREC-COLING 2024)
  annotates Background, Purpose, Method, Result, Conclusion at scale.
- **Metadiscourse.** Hyland (2005, *Metadiscourse*) and Hyland and Jiang (2018, ESP 51, "In this paper we
  suggest"): interactive resources (transitions, frame markers, endophoric markers, evidentials, code glosses) and
  interactional ones (hedges, boosters, attitude markers, engagement markers, self-mentions). Hedges and
  transitions are the most frequent categories. These are countable, so the evaluator can measure them per section.
- **The advisor's own recipes** (Claypool one-pagers, web.cs.wpi.edu/~claypool; saved copies of introduction,
  abstract, methodology, evaluation, conclusion, background-rw, outline, writing-full, graphs, graph-checklist,
  tables). These match CARS and add order and figure rules:
  - Introduction: broad domain and why it matters, narrow to the technology, challenges, prior solutions and why
    they fall short (= problem statement), methods ("think verbs"), results ("think nouns"), a one-paragraph
    roadmap. Outline it "at the paragraph level" first.
  - Abstract: 1-2 sentences each of broad topic, narrower domain, problem, project, methods, results; no figures.
  - Methodology: restate the problem in 1-2 sentences, list the steps as verbs up front, one subsection per step,
    each with *design rationale* (why this tool, why this parameter range, what was rejected).
  - Conclusion: brief reminder of domain and problem, then 2-4 paragraphs that actually conclude from the findings;
    no superlatives or unmeasurable claims.
  - Background vs. related work: always state how each item relates to *this* work; the grouping itself is a
    contribution.
  - Writing order: background/related work "often written first"; introduction and abstract "written last".
  - Outline first, as bullets not sentences, with notes such as "Graph of performance versus time" where figures
    go, detailed enough that any teammate drafting a section produces the same content.
  - Graphs: every mean has a spread (error bars); sensible ticks; origin at (0,0) and linear axes unless there is a
    good reason; labeled axes with units; fonts near body size; no pie charts; box plot or CDF to compare
    distributions; legend for 2+ series; color *and* symbols; caption instead of an in-plot title; every figure
    cited in the text as "Figure N shows ..." with what to look for. The checklist follows Jain (1991), Box 10.1.
  - Tables: no vertical lines, three horizontal rules, right-aligned numbers at equal precision, caption above.
  - Course material (saved): IMGD 2905 "Presenting Data" (chart type by variable type: categorical vs. quantitative)
    and CS 529 "Experiments in Computer Science" give the study-design reasoning.

## Existing tools and code

Third-party tools and systems the report names (none is vendored into this repository; each shaped a decision):

- LLM paper pipelines: The AI Scientist v1 and v2 (github.com/SakanaAI/AI-Scientist, github.com/SakanaAI/AI-Scientist-v2),
  Agent Laboratory, data-to-paper, Jr. AI Scientist, CycleResearcher and CycleReviewer, AI-Researcher, PaperOrchestra (the
  community re-implementation at github.com/ar9av/paperorchestra is not official). They led to the plan, draft, check, revise
  split (D3) and to the results file that the text may cite from (D3, step 3).
- Long-text writers: STORM, Co-STORM, AutoSurvey (github.com/AutoSurveys/AutoSurvey), SurveyForge, LongWriter and AgentWrite,
  OutlineForge. They led to paragraph-level plans with word budgets and section-by-section drafting (D3, steps 2 and 5).
- Figure agents: MatPlotAgent and PaperBanana. They led to the render-then-look step for figures (D3, step 4).
- Test protocols and benchmarks: PaperRecon (rebuild a paper from an overview), IFEval, FollowBench, ComplexBench, ManyIFEval,
  IFScale. They led to the test design (D5) and to the rule that checkable rules are checked by code (D2, D3).
- Reference checkers: CheckIfExist, HalluCiteChecker, Hallucinator, HalRef, RefChecker, and the Semantic Scholar lookup used
  by PaperOrchestra. They led to the rule that only entries in the supplied .bib may be cited (D2 module 08, D3 step 6).
- Style-imitation methods: TICL (trial, error, explain), register-analysis prompting, and the authorship-verification
  systems cited in F3. They led to the exemplar seeding and contrastive pairs (D2, D4).
- Skill tooling: the Agent Skills specification, Claude Code skills, and the skill-creator skill with its eval layout. They
  led to the skill folder format and the module tests (D1, D5).
- Build tool: Tectonic (LaTeX), used for the paper build and the Overleaf export (D2 module 09).

The project's own code and files that these led to (paths relative to the repository root, checked on 2026-12-14):

- `skill/lexiclay/SKILL.md`: the router with the hard rules, the stage table and the final checklist (D1).
- `skill/lexiclay/modules/`: modules 01, 03 to 12 (D2).
- `skill/lexiclay/scripts/`: `clayplot.py` (figure looks), `check_paper.py` (numbers, citations, references, placeholders,
  anonymity), `check_revision.py`, `revise_bundle.py` and `build_pdf.py` (Tectonic build and Overleaf zip).
- `skill/lexiclay/exemplars/`: authentic paragraphs per section and author, and `contrastive_pairs.md` (generic draft,
  author paragraph, explanation; added 2026-12-14).
- `skill/lexiclay/rules/rules.yaml` and `skill/lexiclay/templates/` (`chiplay/`, `plan.yaml`, `results.schema.json`).
- `evaluator/clayvaluator/`: ClayValuator, the scorer that the revise stage and the tests call.
- `marker/claymark/`: ClayMark, which marks a given PDF where it departs from the authors' style.
- `tests/`: the module tests T01 to T10 (D5).

## DECISIONS for Project Clay

D1. One skill, many modules. Name LexiClay (skill name `lexiclay`, folder `skill/lexiclay/`; working name clay-paper-writer until 2026-12-04). The modules are used
    together on one paper and share vocabulary, so they are not split into separate skills (F2: separate skills only
    for mutually exclusive contexts). SKILL.md is a short router (under 500 lines, critical rules in the first 150
    lines because only the first 5,000 tokens survive compaction). All bulk sits in level-3 files one level deep,
    each with a table of contents, read only when its stage runs. Size is then not a cost (F2).

D2. Module list (each file is self-contained and testable):
    01-study-types      thinking process per study type: user study (latency, frame rate, stutter, QoE), measurement
                        study, system/testbed game for user studies, demo, model/analysis, journal extension, thesis;
                        how a question becomes IVs, levels, DVs and a design; design-rationale templates.
    02-study-design     protocol details: within/between, rounds, practice, counterbalancing, questionnaires and QoE
                        scales, N, recruitment, compensation, IRB, hardware and software reporting.
    03-analysis-stats   the analysis pipeline they actually run and how results are reported (means with 95% CI,
                        ANOVA/regression/models, normalization, exclusions, test-reporting formats); the
                        results.json contract.
    04-figures-tables   which chart for which data, how many figures per section and where they sit, per-author look
                        (matplotlib style files for the student's look and the advisor's gnuplot look), captions, how
                        the text cites a figure; Claypool's graph and table one-pagers as a checklist; plotting
                        helpers in scripts/.
    05-structure        paper anatomy per type and venue: section order, paragraph-level move maps for abstract,
                        introduction, related work, methodology, results, discussion, limitations, conclusion, future
                        work; word budgets.
    06-voice            sentence-level style with corpus numbers: lengths, person, tense, hedging, punctuation,
                        numbers and units, lexicon (preferred and avoided), transitions, openers; student-vs-advisor
                        differences.
    07-phrasebank       verbatim signature patterns per move with {slots}, tagged by author and source paper.
    08-related-work     how related work is grouped, cited ("Lastname et al. [N]") and positioned; bibliography
                        discipline (only cite entries that exist in a supplied .bib or that a script resolved).
    09-latex-venues     acmart (CHI PLAY, FDG), IEEE (QoMEX, NOSSDAV, MMSys), anonymization, float placement,
                        Tectonic build, Overleaf export.
    10-avoid-tells      banned words and structures validated against the corpus, each with the author's
                        replacement (F4: bans live in the linter; the prompt gets the positive form).
    11-revise           the evaluator loop: run ClayValuator, read findings, revise the lowest windows, accept a revision
                        only if the score rises (PaperOrchestra), stop at the target or after N rounds.
    Supporting folders: exemplars/ (authentic paragraphs per move for seeding, plus contrastive pairs "generic draft ->
    author paragraph + explanation", TICL), rules/rules.yaml (machine-readable, read by the evaluator), templates/
    (CHI PLAY acmart skeleton, plan.yaml, results.schema.json), scripts/ (plot style, plan/number/figure-reference
    checks, LaTeX build), tests/ (module tests).
    As built: modules 01 (study types) and 02 (study design) are one file, `skill/lexiclay/modules/01-study-design.md`, so
    there is no 02 and the files are 01 and 03-11 as planned. `skill/lexiclay/modules/12-mark-pdf.md` was added for ClayMark.
    The looks for both authors are code in `skill/lexiclay/scripts/clayplot.py` (the advisor's gnuplot look is drawn in
    matplotlib), not style files. The plan, number and figure-reference checks are one script,
    `skill/lexiclay/scripts/check_paper.py` (it has no plan.yaml check); `check_revision.py` and `revise_bundle.py` were
    added. Only the CHI PLAY template exists (`skill/lexiclay/templates/chiplay/`); IEEE and FDG are described in
    `skill/lexiclay/modules/09-latex-venues.md`. The module tests sit in `tests/`, not in the skill folder. Contrastive
    pairs: `skill/lexiclay/exemplars/contrastive_pairs.md`.

D3. Process and hand-offs (plan -> study -> analysis -> figures -> write -> evaluate -> revise):
    1 Intake: facts.md (game, hardware, design, N, measures) from the data and project; nothing invented.
    2 Frame (01, 05): study type, RQs, contributions, motivation chain; plan.yaml = paragraph-level outline with move
      labels, word budgets and figure slots (Claypool's "outline first"; AgentWrite word budgets).
    3 Analyze (03): scripts compute every statistic and every comparison into results.json (data-to-paper).
    4 Figures (04): plot each figure slot with the style helpers; render; a vision check of look and of claim-figure
      agreement (MatPlotAgent, AI Scientist v2).
    5 Draft (05-10): section by section, in the authors' order: methodology, results, related work,
      discussion/limitations, conclusion, introduction, abstract, title (Claypool: intro and abstract last). Each
      drafting call gets the plan bullets for that section, the numbers it may use, 3-5 author exemplars of the same
      moves, and an active set of at most 7 hard rules, hardest first (F4). Never the whole ruleset at once.
    6 Check: deterministic checks first (numbers traced to results.json, citations in the .bib, every figure cited,
      no placeholders or duplicate sections, LaTeX builds), then the rule linter, then the evaluator.
    7 Revise (11): localized rewrites of the flagged sentences and the lowest-scoring windows, with contrastive
      examples; keep a revision only if the dev score rises; final numbers from the sealed evaluator (R1 D15).
    As built: step 4's vision check is a manual look at the rendered PNG (`skill/lexiclay/SKILL.md`, stage 4; no VLM script).
    Step 5's active set is the 7 hard rules plus at most 5 section rules (`skill/lexiclay/SKILL.md`), not 7 in all. Step 7
    adds `skill/lexiclay/scripts/check_revision.py` and keeps a revision for the lagging author only if that author's score
    rises while the other stays at or above 0.90 (`skill/lexiclay/SKILL.md`, stage 8).

D4. Generate in voice from the first draft (F3: post-editing anchors to the LLM draft). Seed every section with
    authentic author text (exemplars), not with a generic draft to be restyled later.

D5. Tests per module (fresh agent that sees only SKILL.md plus the module under test; skill-creator eval layout;
    held-out papers never used as exemplars in the same test):
    T01 study-types: from a held-out paper's facts sheet, produce RQs, IVs/DVs, design and figure plan; rubric vs the
        real paper's anatomy (coverage of each element, 1-5).
    T03 analysis: from a dataset, produce results.json and the results prose; checks: every number traced, CI and
        test formats match the rules.
    T04 figures: from data, produce figures with the helpers; checks: style parameters (fonts, colors, grid, error
        bars, units in labels) read from the rendered figure, plus a vision rubric against exemplar sheets.
    T05 structure: from a facts sheet, produce plan.yaml; checks: sections, order, paragraph counts inside the corpus
        5th-95th percentile band.
    T06 voice: rewrite generic paragraphs into the voice; pass if chunk P(tokey) and P(claypool) rise to the genuine
        band and no MUST rule fires.
    T08 related work: from bib entries with abstracts, write a subsection; checks: citation forms, positioning
        sentence, zero citations outside the .bib.
    T09 latex: the template builds with Tectonic; anonymity check.
    T10 avoid-tells: zero banned items in 3 drafted sections.
    T-E2E (PaperRecon protocol): rebuild a held-out paper from overview, results and figures; evaluator score vs the
        original's score, rubric coverage, zero contradicted numbers.
    Pass bar for the skill: every module test passes, and T-E2E documents score inside the genuine band.
    As built: tests T01, T03, T04, T05, T06, T08, T09 and T10 exist under `tests/` (`tests/README.md`); a test agent
    sees one bundle of at most 90 KB made by `tests/make_bundle.py`, and T03 and T10 use synthetic data. T06 passes only
    with exemplars and the revise loop (T06c: 3 of 4 passages in band); module 06 alone gave 0 or 1 of 4
    (`tests/README.md`). T01 was graded on a rubric (mean 4.0, then 4.4 after fixes; `tests/T01/grade2.md`). T05 was
    graded against the 10th-90th percentile band of module 05, which is narrower than the planned 5th-95th band. T10 is
    scored by the sealed evaluator as well as by the linter. T-E2E (the PaperRecon-style rebuild) was built on
    2026-12-14 in `tests/rebuild/`: the student's FDG 2026 paper was held out from both models, rebuilt from study notes
    (66 notes, 54 values) by four writers, revised for three rounds on the held-out dev model and read once on the
    held-out sealed model (student 0.991, advisor 0.970, blend 0.983, inside the genuine band; the original scores
    0.773). Zero contradicted numbers (`check_paper.py`, 0 errors). The rubric coverage was not graded, and the skill's
    statistics still include the held-out paper (`tests/rebuild/README.md`).

## References

Tags: [web] = seen this session through an arXiv API query or a web page; [full text] = full text read; [saved] = read from a copy saved on 2026-12-03; [unverified] = not confirmed here.
- Anthropic Engineering (2025-10-16). Equipping agents for the real world with Agent Skills; and Effective context engineering for AI agents. [saved]
- Agent Skills specification (agentskills.io); Skill authoring best practices (platform.claude.com docs); Extend Claude with skills (code.claude.com docs); the skill-creator skill and its `references/schemas.md`. [saved]
- Anthony (1999) and Posteguillo (1999), as compiled in Shehzad (2010). [unverified, not read]
- Badalova & Mayr (2026). Tests of CheckIfExist, HalluCiteChecker, Hallucinator, HalRef and RefChecker. arXiv 2607.22693. [web]
- Bai, Zhang, Lv, Zheng et al. (2024). LongWriter / AgentWrite. arXiv 2408.07055. [web]
- Bao, He & Yang (2026). OutlineForge. arXiv 2601.09858. [web]
- Baumler et al. (2026). Post-editing LLM drafts (pre-registered, n=81). arXiv 2604.24444. [web]
- Beel, Kan & Baumgart (2025). Independent evaluation of The AI Scientist v1. arXiv 2502.14297. [web]
- Bhandarkar et al. (2024). Off-the-shelf LLMs and author style emulation. [unverified details]
- Bianchi, Queen, Thakkar, Sun & Zou (2025). Agents4Science 2025. arXiv 2511.15534. [web; full text not read, numbers unverified]
- Candussio et al. (2026). Taboo. arXiv 2607.00601. [web]
- Castricato et al. (2024). Pink elephants. arXiv 2402.07896. [web]
- Chakrabarty, Laban & Wu (2025). Idiosyncrasies of LLM writing. arXiv 2409.14509, CHI 2025. [web]
- Cho et al. (2025). TICL: Trial-Error-Explain in-context learning for style. arXiv 2502.08972. [web]
- Claypool. Writing one-pagers (introduction, abstract, methodology, evaluation, conclusion, background-rw, outline, writing-full, graphs, graph-checklist, tables), web.cs.wpi.edu/~claypool. [saved]
- CS 529 Experiments in Computer Science; IMGD 2905 Presenting Data (WPI course material). [saved]
- Gupta & Ishihara (2026). How well can large language models impersonate individual authors. arXiv 2611.05771. [web]
- Harada et al. (2025). Curse of instructions (ManyIFEval). arXiv 2509.21051. [web]
- Hyland (2000). Disciplinary Discourses. [unverified, not re-read]
- Hyland (2005). Metadiscourse. [unverified, not re-read]
- Hyland & Jiang (2018). In this paper we suggest. English for Specific Purposes 51. [unverified, not re-read]
- Ifargan, Hafner, Kern, Alcalay & Kishony (2024). data-to-paper. arXiv 2404.17605. [web]
- Jain (1991). The Art of Computer Systems Performance Analysis, Box 10.1, as followed by the advisor's graph checklist. [saved, via the checklist]
- Jangra et al. (2025). Evaluation of style personalization. arXiv 2508.06374. [web]
- Jaroslawicz et al. (2025). IFScale. arXiv 2507.11538. [web]
- Jemama & Kumar (2025). Prompting strategy and author imitation. arXiv 2509.24930. [web]
- Jiang et al. (2024). FollowBench. arXiv 2310.20410, ACL 2024. [web]
- Jiang et al. (2025). BadScientist. arXiv 2510.18003. [web]
- Jiang, Shao, Ma, Semnani et al. (2024). Co-STORM. arXiv 2408.15232, EMNLP 2024. [web]
- Kong et al. (2026). Roadmap survey of AI in science. arXiv 2605.18661. [web]
- Li et al. (2024). RAAMove. arXiv 2403.15872, LREC-COLING 2024. [web]
- Liu et al. (2024). Lost in the middle. arXiv 2307.03172, TACL 2024. [web]
- Lu, Lu, Lange, Foerster, Clune & Ha (2024). The AI Scientist. arXiv 2408.06292 (v3). [full text]
- Luo, Kasirzadeh & Shah (2025). Hidden pitfalls of AI scientist systems. arXiv 2509.08713. [web]
- Miyai et al. (2025). Jr. AI Scientist. arXiv 2511.04583. [web]
- Miyai, Toyooka, Zhao, Watanabe, Yamasaki et al. (2026). PaperRecon. arXiv 2604.01128. [web]
- Paech et al. (2025). Antislop. arXiv 2510.15061. [web]
- Qi et al. (2025). AgentIF. arXiv 2505.16944. [web]
- Rana (2026). Semantic pressure and negative constraints. arXiv 2601.08070. [web]
- Reinhart et al. (2025). Instruction-tuned models and human style. arXiv 2410.16107, PNAS 2025. [web]
- Schmidgall, Su, Wang, Sun et al. (2025). Agent Laboratory. arXiv 2501.04227. [web]
- Shao, Jiang, Kanell, Xu et al. (2024). STORM. arXiv 2402.14207, NAACL 2024. [web]
- Shehzad (2010). Move two, computer science article introductions. Iberica 19. [web]
- Song, Song, Pfister & Yoon (2026). PaperOrchestra. arXiv 2604.05018. [web]
- Swales (1990; 2004). Genre Analysis; Research Genres, as summarized by USC Libraries. [saved]
- Tang, Xia, Li & Huang (2025). AI-Researcher. arXiv 2505.18705. [web]
- Vasileva (2026). Phase transitions in constraint following. arXiv 2608.12426. [web]
- Wang, Guo, Yao, Zhang et al. (2024). AutoSurvey. arXiv 2406.10252, NeurIPS 2024. [web]
- Wang, Tripto, Park, Li & Zhou (2025). Catch Me If You Can? Not Yet. arXiv 2509.14543. [web]
- Wen et al. (2024). ComplexBench. arXiv 2407.03978, NeurIPS 2024. [web]
- Weng, Zhu, Bao, Zhang et al. (2024). CycleResearcher and CycleReviewer. arXiv 2411.00816. [web]
- Xu et al. (2026). GhostCite. arXiv 2602.06718. [web]
- Yamada, Lange, Lu, Hu et al. (2025). The AI Scientist v2. arXiv 2504.08066 (v1). [full text]
- Yan, Feng, Yuan, Xia et al. (2025). SurveyForge. arXiv 2503.04629. [web]
- Yang & Carpuat (2025). Register-analysis prompting. arXiv 2505.00679. [web]
- Yang, Zhou, Wang, Cong et al. (2024). MatPlotAgent. arXiv 2402.11453, ACL Findings 2024. [web]
- Zeng et al. (2025). Constraint order. arXiv 2502.17204. [web]
- Zeng & Nini (2026). LLM impersonation against forensic verification. arXiv 2603.29454. [web]
- Zhang, Wang, Galhotra & Cardie (2026). ResearchArena. arXiv 2605.19156. [web]
- Zhao et al. (2026). Hallucinated citations at scale. arXiv 2605.07723. [web]
- Zhou et al. (2023). IFEval. arXiv 2311.07911. [web]
- Zhu et al. (2026). PaperBanana, as cited in PaperOrchestra. [unverified, not read]
