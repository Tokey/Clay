# How AI was used to build Clay

Clay is a toolkit for writing research papers in the style of two authors: a games and quality of experience (QoE) PhD student and their advisor. Development took place between 2026-12-03 and 2026-12-14 with a single developer and a team of AI agents. The developer wrote 32 prompts and made the decisions, while a lead agent and several tiers of subagents collected the corpus, implemented the evaluator, wrote the skill, and conducted the tests. We describe the division of the work, report the cost of each step, and discuss the practices that proved effective and those that did not. On the private test paper, the final text meets all bars on the sealed model (0.969 for the student, 0.936 for the advisor and 0.956 for the blend), at the second sealed read. A published paper of the student, held out from both models and written again from its study notes, scores 0.991 for the student, 0.970 for the advisor and 0.983 for the blend at a single read of the held-out sealed model. Two agent runs died at the usage limit after consuming 2.10 million tokens with almost no completed work.

Table 1 summarizes the project.

| | |
|---|---|
| Developer | 1, the student author, who writes the prompts and makes the calls |
| Lead agent | Claude Code, on Opus 5.5, then on Fable 5.2 (12-13 to 12-14), and on Opus 5.5 again for the finishing work |
| Subagent models | Opus 5.5, Fable 5.2, Sonnet, Haiku |
| Prompt archive | [PROMPTS.md](PROMPTS.md), with 32 prompts (11 queued while the agent was working) |
| Sessions | 2 (12-03 to 12-04, and 12-05 to 12-14) |
| Lead-agent tool calls | Bash 1,210, Read 101, Write 99, Edit 60, Workflow 40 (at the time of counting) |
| Workflow runs | 40, with 30,605,994 subagent tokens |
| Usage-limit stops | 5: three on 12-04 that kept part of their work, and two on 12-14 that kept almost nothing (2.10 million tokens) |

Table 1. Project Summary. The counts cover both sessions up to 2026-12-14.

## The Team

Figure 1 depicts the organization of the team. The developer directs the project, and a lead agent (Claude Code) performs the work in the repository. The lead agent starts subagents through workflow scripts, where all agent calls specify a model and an effort level. The project has a single agent tool and a single repository, removing the need for a coordination board. Instead, the project log and a handoff file preserve the state across sessions and across context resets. The dev model of ClayValuator provides scores and suggested actions to the writing loop, whereas the sealed model remains separate and is consulted once, after the revisions are complete.

```mermaid
flowchart TD
    DEV["Developer<br/>32 prompts, all decisions"]
    LEAD["Lead agent (Claude Code)<br/>Opus 5.5 and Fable 5.2"]
    WF["Workflow scripts (workflows/*.js)<br/>model and effort named per agent"]
    subgraph SUB["Subagents by model tier"]
        O["Opus 5.5<br/>research, corpus analysis, first modules"]
        F["Fable 5.2, effort high<br/>hardest writing, tier 1 of the deep read"]
        S["Sonnet, effort medium or high<br/>modules, tests, claim checks, tiers 2 and 3"]
        H["Haiku, effort medium<br/>papers before 2015, extraction"]
    end
    REPO[("Repository<br/>skill, evaluator, marker")]
    LOG["Project log<br/>docs/PROJECT_LOG.md"]
    HAND["Handoff file"]
    DEVM["ClayValuator dev model<br/>scores and actions"]
    SEALED["ClayValuator sealed model<br/>read once at the end"]

    DEV -->|prompts| LEAD
    LEAD -->|reports| DEV
    LEAD -->|starts| WF
    WF --> O
    WF --> F
    WF --> S
    WF --> H
    SUB -->|results and run journal| LEAD
    LEAD <-->|reads and writes| REPO
    LEAD <-->|reads and writes| LOG
    LEAD <-->|reads and writes| HAND
    DEVM -->|feeds the writing loop| LEAD
    DEVM -->|at most 2 scoring runs| SUB
    LEAD -.->|one read| SEALED
```

Figure 1. Team Structure. Solid arrows are the paths used during the work, and the dashed arrow is the single read of the sealed model.

## How the Work Is Handed Over

The lead agent delegates work to subagents through workflow scripts (`workflows/*.js`). A script contains a separate call per agent that specifies the task, the model, and the effort level, and a run produces a journal with the returned results and the token consumption. Since 12-14, agents receive input bundles of approximately 45 KB prepared by a script, instead of searching the repository.

Two files preserve the state between sessions: the project log (`docs/PROJECT_LOG.md`) records the completed work and the decisions, and a handoff file contains the information required by the lead agent after a context reset. Many of the developer's prompts are short: 8 of the 32 prompts consist only of a form of "continue". We conjecture these short prompts were sufficient because the project log and the handoff file carried the plan between prompts.

## Step by Step

Development proceeded in 13 steps. Each step below begins with the developer's prompt that initiated the step, reproduced verbatim with the original typos, where `[..]` indicates a removed private detail. All times are in UTC. Table 4 in the Cost section provides the agents, tokens, and durations for all workflow runs.

### 1. The Brief (12-03)

> "From Prof claypools page. Download all the paper pdfs he has uploaded. You can put them in seperate subfolders. [..] From here copy all of my papers. Write a set of rules that will mimic our writing style, specially mine. The ruleset needs to be huge, so that its almost 100% identical. Also write a fully comprehensive evaluator, check any text for similaryty with claypool. Then with the ruleset, write something that passes 90% of claypools work. Maybe write me a paper on my [..] study [..] do the writing at the end, (latex for chi play) But make sure the set of rules or the doc you make for mimicking my and claypools writing, that needs to be extereme"

The brief asked for a corpus, an extensive ruleset, an evaluator, and a paper. The lead agent responded with the style-research workflow, where 8 agents on Opus 5.5 consumed 1,769,865 tokens. The resulting corpus contains 546 indexed documents representing 482 distinct works, and 506 of these documents are usable after parsing.

### 2. Research Before Building and the First Deep Analysis (12-03)

> "please continue. Also, in the skillset, dont only copy the writing style, study how we plot grapjhs, what graphs goes where , thinking process for each kind of study. So a full comprehensive paper writer. u can divide them up in modules and test them individually too. do some research and make a decision"

This prompt extended the scope from writing style to the complete paper, including study design, statistical analysis, and figures. Before any module was written, a second research workflow with 4 agents was completed (1,107,674 tokens). During the same period, 33 agents performed the first deep analysis of the authors' papers, consuming 764,985 tokens.

### 3. The Evaluator and the LLM Negatives (12-04)

> "continue pls"

ClayValuator requires negative examples for training: papers by other researchers and drafts written by LLMs. The initial llm-negatives run failed at start without launching an agent. A subsequent run with 19 agents wrote LLM drafts for 557,892 tokens, and 26 agents completed the corpus analysis for 1,397,909 tokens. The resulting evaluator consists of 4,576 lines of Python and combines 12 component scores per chunk of approximately 500 words.

### 4. The Skill Modules and the Cost Rule (12-04)

> "cont]"

The first wave of skill modules was started with 5 agents on Opus 5.5 at a cost of 1,241,925 tokens. Following a usage report, the developer established the first cost rule:

> "Fix what /usage flagged. Show me each change before you make it. [..] Check which models my subagents use. Where a cheaper one fits their work, set it in the agent file or skill that defines them. If they are built in, tell me what I can change."

Since this prompt, all subagent calls specify a model and an effort level. Module writing was reassigned from Opus to Sonnet at medium effort, reducing the consumption from approximately 248,000 to approximately 104,000 tokens per writer agent. LexiClay currently contains 11 module files with a combined length of 10,950 lines.

### 5. Module Tests (12-05 and 12-13)

> "please continue"

The module tests were performed by agents on Sonnet at medium effort. A single test (T03) and a first wave of 5 agents were completed on 12-05, consuming 106,376 and 373,504 tokens, respectively. Testing resumed on 12-13 with the prompt "can you finish this please?", followed by a second wave of 5 agents (425,604 tokens) and 3 smaller test runs (336,504 tokens).

### 6. The First End-to-End Paper and the Missed Advisor Bar (12-13)

> "start iterative self improvement"

The end-to-end evaluation consisted of a complete paper written with LexiClay from real study data, containing approximately 5,000 words, 8 sections, 7 figures, and 3 tables. This paper is referred to as the private test paper, as the underlying user study is unpublished and is kept outside the repository. The developer subsequently asked "so was this able to achieve the score?". Table 2 shows the answer: the first complete draft scores 0.976 for the student but only 0.749 for the advisor on the sealed model, considerably below the bar of 0.90. The draft has no separate workflow run in Table 4.

### 7. Fixing the Evaluator: The Format-Parity Finding (12-13 to 12-14)

> "start making changes, make sure this also gets 90%+ fix the eval...."

A portion of the gap originated in the evaluator and not in the draft. A count of possessives appeared to show the authors never use possessives, but the count had considered only straight apostrophes. With curly apostrophes included, all authors use 1.8 to 2.8 possessives per 1,000 words. The explanation is a difference in format: the genuine papers reach the evaluator as PDFs, whereas drafts and LLM negatives arrive as LaTeX or Markdown. The model had learned this difference (e.g., 49 curly marks per 100,000 characters in the genuine papers compared to 0 in the LLM drafts).

To remove the difference, typography is normalized before the features are computed, and LaTeX references and inline math are rendered as a PDF displays them. All 506 documents were parsed again and both models were retrained. After these corrections, the LaTeX and the PDF versions of the same paper produce nearly the same word sequence (similarity 0.984) and the same scores (blend 0.937 against 0.935). No workflow run in Table 4 corresponds to these corrections.

### 8. Two Fan-Outs Die at the Usage Limit (12-13 to 12-14)

> "also, deep read all papers. then if any changes needs to be made, make them."

> "with max"

A pilot of the deep read with 2 agents on Opus 5.5 at maximum effort consumed 291,642 tokens. Following the queued prompt "do a full run with fable instead of opus.", two fan-outs were started on 12-14 with Fable 5.2: 8 section writers for the paper revision, and 159 readers for the deep read of the authors' works. Both runs died at the 5-hour usage limit. The revision run completed 0 of 8 sections after 667,739 tokens, and the deep read completed 3 of 159 works after 1,429,279 tokens.

### 9. The Tiered Deep Read (12-14)

> "can you continue? also try to save as much token as possible ... delegate easier task to cheaper models."

The deep read was subsequently reorganized into four tiers according to the importance of a paper as evidence of the authors' current style. The student's first-author papers were assigned to Fable at high effort with the full text and 4 figures, and papers from 2022 on to Sonnet at high effort with 2 figures. Papers from 2015 to 2021 were assigned to Sonnet at medium effort without figures, and papers before 2015 to Haiku for voice notes only. This assignment follows an earlier queued prompt, "higher priority for later papers if writing style changes". The tiered run completed 154 of 154 agents for 12,112,272 tokens. All 159 distinct works by the two authors now have a voice file, and 82 works have a full anatomy file.

The summaries were then tallied by era (8 cheap agents), compared with the skill (1 agent), and each proposed change was checked against the notes (2 agents). The tally gave 266 recurring habits. The skill already stated 34 of the habits that were checked, and 15 changes were proposed; the check kept 5, corrected 5 and dropped 5. One agent then applied the 10 surviving changes to the modules, and a second agent reviewed the diff.

### 10. Revision Rounds 1 to 3 and the One Sealed Read (12-14)

> "push when ready. must meet or exceet evaluator stuff."

Round 1 combined 8 section writers (Fable, high effort) with 8 claim checkers (Sonnet, medium effort), where a checker compared the numbers and claims of a revised section with the original. All 16 agents completed for 900,106 tokens, and 7 of 8 sections were accepted. The discussion was rejected because the student score fell under 0.90. Round 2 assigned the 4 weakest sections to 4 writers and 4 checkers for 486,513 tokens. The method section was accepted, whereas the results section gained advisor voice (0.899 to 0.950) but lost student voice (0.946 to 0.847).

Round 3 required no model tokens. Instead, a script evaluated 33 mixes of round 1 and round 2 paragraphs of the results section, scoring each mix on the dev model in a single process. The best mix increased the lowest student chunk from 0.89 to 0.96 with the advisor score unchanged. Table 2 shows the scores of the complete paper after each round.

| Text | Model | Student | Advisor | Blend |
|---|---|---|---|---|
| First complete draft | sealed | 0.976 | 0.749 | 0.885 |
| First complete draft | dev | 0.987 | 0.862 | 0.937 |
| After revision round 1 | dev | 0.980 | 0.939 | 0.964 |
| After round 2 | dev | 0.971 | 0.963 | 0.968 |
| After round 2 | sealed (first read) | 0.945 | 0.933 | 0.940 |
| After round 3 (final text) | dev | 0.982 | 0.962 | 0.974 |
| After round 3 (final text) | sealed (second read) | 0.969 | 0.936 | 0.956 |

Table 2. Scores of the Private Test Paper. The blend is 0.6 x student + 0.4 x advisor.

The sealed model was consulted after round 2. Both authors met the bar of 0.90 (0.945 and 0.933), but the blend of 0.940 missed the bar of 0.95 by 0.010. The final text from round 3 was selected on the dev model only. The rule is a single sealed read, and the permission system blocked the lead agent's attempt at a second read until the developer approved it ("sorry allow all"). At the second read, the final text scored 0.969 for the student, 0.936 for the advisor and 0.956 for the blend, thus all bars are met.

### 11. ClayMark and Its Acceptance Test (12-14)

> "I need a 3rd module, where if i upload a pdf, it will go through and mark the parts that diviate from clay, ... it should generate a new pdf, marking the old pdf, and then suggesting new words/sentences/paragraphs/sections for that particular paper. including plots and stuff. finish previous task then work on this. also rewrite the readme of clay with clay, once its ready.also create an artifact that explains, illustrates the whole project (also make an html), using clay too."

ClayMark is the third module and now consists of 847 lines of Python. The marker writes marks onto a copy of a PDF where the paper deviates from the two authors and appends report pages with suggested replacements. For the acceptance test, a fresh agent (Sonnet, medium effort) followed module 12 of the skill without any other knowledge of ClayMark. The agent wrote suggestions for 14 sentences, 7 paragraphs, and 4 figures and rendered the final PDF, consuming 68,381 tokens. The agent reported 12 problems with the procedure, and these problems were subsequently fixed.

### 12. These Documents (12-13 to 12-14)

> "the github readme also needs to be written using what you learn from clay. so same words and stuff."

> "Also add a page to github/html/artifact about how ai was used to build this. [link to a page of another project] follow this project need something similar to this."

> "write it using clay so i want it to sound like clay"

This page was written by an agent that followed LexiClay and scored the draft with the dev model, and a second agent then checked the page. Since the topic is software development and not a game study, we expect the dev score of this page to remain below the score of a paper. The run that produced these documents is the row "documents in the authors' voice" in Table 4 (445,741 tokens).

### 13. Finishing and the Held-Out Rebuild (12-14)

> "why is the projet not done 100% ... f=finish"

At this prompt, the project stood at approximately 94%, and four planned steps remained. The lead agent first wrote down every open item per part, then assigned the work to scripts where possible and to the least expensive model that fit. A run of 17 agents (Sonnet and Haiku) completed the research reports, wrote the ClayMark suggestions for the private test paper, drafted generic paragraphs for the contrastive pairs, wrote 8 hard negatives for the dev model and the study notes of the held-out paper, in 2.2 minutes and with 1,033,563 tokens. The hard negatives raised the blend AUC of the dev model against imitation drafts from 0.763 to 0.855, and halved the difference between the dev and the sealed scores. A second agent then found that 7 of the 24 contrastive pairs had a wrong section or voice, and a script found one more voice label error after the pairs were written again.

The held-out rebuild is the second end-to-end test. Both models were retrained without one of the student's published papers, four writers (Fable, high effort) wrote the paper again from its study notes, and three revision rounds on the held-out dev model followed. The final text scores 0.983 for the blend at a single read of the held-out sealed model, while the original paper scores 0.773. During round 1, a writer reported that its bundle held three paragraphs of the original paper, which the keyword filter had missed. The revision was discarded, and all later bundles were filtered by shared 7-word sequences. The limitations section could not satisfy both authors in two rounds of writers, and a script found a paragraph mix of the two versions that raised the advisor score from 0.383 to 0.813 without model tokens. The rebuild used 3 runs, 24 agents and 1,887,944 tokens. [`tests/rebuild/`](../../tests/rebuild/README.md) describes the protocol, the scripts and the leaks.

## Who Did What

Table 3 shows the distribution of the work by model. Opus 5.5 performed most of the work on 12-03 and 12-04, and subsequent work was reassigned to less expensive models following the cost rule of 12-04. On 12-14, Fable was reserved for the hardest writing and for the student's first-author papers, whereas Sonnet and Haiku handled verification and the older papers. We list runs with multiple models separately, as the token counts of these runs are not divided by model.

| Model | When | Work | Tokens |
|---|---|---|---|
| Opus 5.5 | 12-03 to 12-14 | Lead agent in session 1, at the start of session 2 and in the finishing work; subagents for research, corpus analysis, part of the LLM negatives, the first module wave, and the deep-read pilot | Lead: 2.10 million output tokens in session 1 and 1.00 million in session 2 before the finishing work. Subagents: 6,574,000 in Opus-only runs, and a share of the mixed runs |
| Fable 5.2 | Lead agent on 12-13 and 12-14; subagents on 12-14 | Lead agent before the finishing work; section writers in the revision rounds and the rebuild; tier 1 of the deep read; the two runs that died | Lead: more than 0.72 million output tokens. Subagents: 2,097,018 in the two runs that died, and a share of the mixed runs |
| Sonnet | 12-04 to 12-14 | Module writing, part of the LLM negatives, module tests, claim checkers, tiers 2 and 3 of the deep read, the ClayMark acceptance test, the deep-read synthesis | 2,145,311 in Sonnet-only runs, and a share of the mixed runs |
| Haiku | 12-04 and 12-14 | Part of the LLM negatives, tier 4 of the deep read (papers before 2015), extraction, the deep-read synthesis | A share of the mixed runs |
| Mixed runs | 12-04 and 12-14 | The LLM negatives (Opus 5.5, Sonnet, Haiku); revision rounds 1 and 2 and the tiered deep read (Fable 5.2, Sonnet, Haiku) | 14,943,364 |

Table 3. Work by Model. The subagent tokens add up to the 25,759,693 tokens of the 29 runs before the synthesis run. The 3 runs after it (the synthesis, the skill changes and these documents) add 1,335,583 tokens, mostly on Sonnet. The 7 runs of the finishing work add 3,380,519 tokens: 1,887,944 in the three rebuild runs (Fable 5.2 and Sonnet) and 1,492,575 in the four other runs (Sonnet and Haiku). The final consistency check of the documents adds 130,199 tokens (Sonnet).

## Cost

Table 4 shows the workflow runs with the agents, subagent tokens, duration, model, and effort level. In total, the 40 runs consumed 30,605,994 subagent tokens. The 29 runs before the synthesis run consumed 25,759,693 of these tokens: 12,192,421 tokens up to the two runs that died, and 13,567,272 tokens afterwards. The tiered deep read accounts for 12,112,272 of these tokens, or approximately 79,000 tokens per work. In comparison, the single-model run at maximum effort had consumed 1.43 million tokens for the 3 completed works before the run died.

| Start (UTC) | Workflow | Agents | Subagent tokens | Minutes | Model | Effort | Result |
|---|---|---|---|---|---|---|---|
| 12-03 18:31 | style-research | 8 | 1,769,865 | 9.7 | Opus 5.5 | inherited | completed |
| 12-03 23:04 | style-research-v2 | 4 | 1,107,674 | 17.4 | Opus 5.5 | inherited | completed |
| 12-03 23:13 | corpus-deep-analysis | 33 | 764,985 | 16.4 | Opus 5.5 | inherited | completed |
| 12-04 04:18 | llm-negatives | 0 | 0 | 0.0 | Opus 5.5 | inherited | failed at start |
| 12-04 04:31 | corpus-analysis-completion | 26 | 1,397,909 | 22.2 | Opus 5.5 | inherited | stopped at the usage limit; the rest done by scripts |
| 12-04 04:35 | llm-negatives | 19 | 557,892 | 16.7 | Opus 5.5, Sonnet, Haiku | inherited | stopped at the usage limit after 7 drafts |
| 12-04 13:55 | skill-modules-wave1 | 5 | 1,241,925 | 20.5 | Opus 5.5 | inherited | stopped at the usage limit, 0 of 5 done; partial drafts of 3 modules |
| 12-04 18:59 to 19:21 | skill-modules-wave1 (5 runs) | 8 | 834,942 | 25.4 | Sonnet | medium | completed |
| 12-04 19:25 to 19:32 | llm-negatives (4 runs) | 17 | 886,581 | 9.1 | Opus 5.5, Sonnet, Haiku | medium | completed |
| 12-05 06:25 | module test T03 | 1 | 106,376 | 4.1 | Sonnet | medium | completed |
| 12-05 06:29 | module tests, wave A | 5 | 373,504 | 1.4 | Sonnet | medium | completed |
| 12-13 20:29 | module tests, wave B | 5 | 425,604 | 3.7 | Sonnet | medium | completed |
| 12-13 20:34 to 20:43 | 3 small test runs | 4 | 336,504 | 6.0 | Sonnet | medium | completed |
| 12-13 22:39 | deep-read pilot | 2 | 291,642 | 29.9 | Opus 5.5 | max | completed |
| 12-14 01:43 | paper revision, first attempt | 8 | 667,739 | 4.7 | Fable 5.2 | high, max | died at the usage limit, 0 of 8 done |
| 12-14 01:55 | deep read, one model | 159 | 1,429,279 | 33.0 | Fable 5.2 | max | died at the usage limit, 3 of 159 done |
| 12-14 | ClayMark acceptance test | 1 | 68,381 | 1.7 | Sonnet | medium | completed |
| 12-14 | paper revision, round 1 | 16 | 900,106 | 10.3 | Fable 5.2 + Sonnet | high / medium | completed, 16 of 16 |
| 12-14 | deep read, tiered | 154 | 12,112,272 | 32.7 | Fable 5.2, Sonnet, Haiku | high / medium | completed, 154 of 154 |
| 12-14 | paper revision, round 2 | 8 | 486,513 | 9.0 | Fable 5.2 + Sonnet | high / medium | completed, 8 of 8 |
| 12-14 | deep-read synthesis | 11 | 695,699 | 8.8 | Sonnet, Haiku | high / medium | completed, 11 of 11 |
| 12-14 | skill changes from the deep read | 2 | 194,143 | 4.5 | Sonnet | high / medium | completed, 2 of 2 |
| 12-14 | documents in the authors' voice | 4 | 445,741 | 11.2 | Fable 5.2 + Sonnet | high / medium | completed, 4 of 4 |
| 12-14 12:26 | finishing: reports, ClayMark suggestions, pair drafts, hard negatives, rebuild notes | 17 | 1,033,563 | 2.2 | Sonnet, Haiku | medium / low | completed, 17 of 17 |
| 12-14 12:40 | contrastive-pair notes and the R4 summary | 2 | 237,939 | 8.0 | Sonnet | medium / low | completed; 7 of 24 pairs had a wrong section or voice |
| 12-14 12:48 | blind rebuild of a held-out paper | 8 | 584,796 | 6.2 | Fable 5.2 + Sonnet | high / medium | completed, 8 of 8 |
| 12-14 12:52 | notes and drafts for 11 replaced pairs | 3 | 101,777 | 0.4 | Haiku, Sonnet | low | completed, 3 of 3 |
| 12-14 12:53 | contrastive pairs, second version | 1 | 119,296 | 5.2 | Sonnet | medium | completed, 1 of 1 |
| 12-14 13:01 | rebuild, revision round 1 | 10 | 744,477 | 10.3 | Fable 5.2 + Sonnet | high / medium | completed, 10 of 10; 3 of 5 sections kept, 1 discarded for a leak |
| 12-14 17:59 | rebuild, revision round 2 | 6 | 558,671 | 15.8 | Fable 5.2 + Sonnet | high / medium | completed, 6 of 6; 3 of 4 sections kept |
| 12-14 18:32 | consistency check of the documents | 2 | 130,199 | 1.6 | Sonnet | medium | completed, 2 of 2; 11 findings, all fixed |

Table 4. Workflow Runs. An effort of "inherited" means the agents ran at the effort of the lead agent's session.

The developer established two cost rules. The first rule (12-04) followed a usage report and requires all subagent calls to specify a model and an effort level. The second rule (12-14) instructed the lead agent to "save as much token as possible" and to "delegate easier task to cheaper models". The second rule resulted in the following practices:

- Mechanical checks are performed by Python scripts (e.g., `check_revision.py` compares the numbers, citation keys, and labels of a revised section with the original).
- The hardest writing is assigned to Fable at high effort instead of maximum effort.
- Intermediate work is assigned to Sonnet, and old papers and extraction are assigned to Haiku.
- Agents receive input bundles of approximately 45 KB.
- Agents perform at most 2 scoring runs.

## What Worked, and What Did Not

Nine practices proved effective. The first is the sealed judge: the writing loop observes only the dev model, and the sealed model is consulted once after the revisions. The dev model is more lenient than the sealed model by approximately 0.11 for the advisor, a difference that only the sealed model could reveal. Consequently, the revise loop now requires a dev advisor score of at least 0.96 per section. The second is the claim checker after every writer, where a less expensive agent compares the revised section with the original, number by number and claim by claim. In round 1, the checkers restored hedges and removed added words in 4 of 8 sections (e.g., "very high" and "converges on" restored, an added "subjective" removed). The remaining seven practices are:

- Countable work is performed by scripts, where the revision check, the paper check, the quote check, and the mix search consume no model tokens.
- Models are assigned by evidence weight, where later papers and the student's first-author papers receive the strongest model and papers from before 2015 receive the least expensive model.
- A fresh agent without knowledge of ClayMark followed module 12 alone and identified 12 problems in the procedure.
- A number that appeared incorrect was investigated, and the "no possessives" count led to the format-parity correction, the largest single improvement in the fairness of the evaluator.
- A published paper held out from both models provided a test with a known answer. The rebuild met all bars at a single sealed read, and the original paper scored lower than the rebuild, which showed that a score measures closeness to the authors' profile and does not identify the author.
- A paragraph-mix search found a limitations section that both authors accept after two writer rounds had failed, and the search used no model tokens.
- A filter by shared 7-word sequences removes the wording of a held-out paper from a bundle without a list of keywords.

Six approaches were not effective. The first was maximum effort for all agents, where two fan-outs died at the 5-hour usage limit after 2.10 million tokens with almost no completed work. The second was trusting the dev score, as a draft could lose points for straight quotes and LaTeX tokens before the format-parity correction. The remaining four approaches are:

- Section scores in isolation are misleading, as chunks cross section borders and a section scored alone differs from the same section inside the paper. Round 2 therefore accepted and rejected revisions on the whole-paper score.
- Advice to prefer plain words produced a draft simpler than the authors' own papers (4.50 letters per word and a Flesch score of 61, compared to approximately 4.9 and 48 to 53), and the stricter model penalized this draft.
- A single model could not produce both voices in the discussion, where two attempts moved the scores of the two authors in opposite directions and the original text was retained. In the rebuild, the limitations section behaved the same way for two rounds.
- A keyword filter did not hide the held-out paper from the writers. Lines that quoted the paper without its name passed the filter, and in one case three paragraphs of the paper's own discussion reached a writer.

This account has several limitations. The blend bar of 0.95 on the sealed model was met only at a second sealed read, which makes the sealed score slightly less independent than a single read. Discrimination of LLM imitation drafts remains the hard case for the evaluator, with a blend AUC of 0.855 for the retrained dev model and 0.867 for the sealed model compared to 0.993 and 0.995 for generic LLM drafts. The held-out rebuild was blind to the paper's text but not to the skill's statistics, which were measured with the paper in the corpus, and about 6 lines of the paper reached the first writers. In addition, the reported costs originate from a single developer and two test papers, and may differ for other authors and other papers. Future work could include a rebuild with the skill's statistics measured without the held-out paper, more imitation drafts for both models, and a test in which the authors pick their own paragraphs from mixed sets of genuine and generated paragraphs.

## Files

The complete record is available in the following files, with paths relative to this folder.

| File | Content |
|---|---|
| [PROMPTS.md](PROMPTS.md) | The developer's prompts, verbatim and in order |
| [../PROJECT_LOG.md](../PROJECT_LOG.md) | The lead agent's log of the completed work and the decisions |
| [../../workflows/](../../workflows/) | The workflow scripts that started the subagents |
| [../../skill/lexiclay/scripts/check_revision.py](../../skill/lexiclay/scripts/check_revision.py) | The script that compares a revised section with the original |
| [../../tests/README.md](../../tests/README.md) | The module tests and their results |
| [../../tests/rebuild/README.md](../../tests/rebuild/README.md) | The held-out rebuild: protocol, scripts, result and leaks |
| [`../index.html`](../index.html) | The illustrated overview; its second view repeats this page with diagrams and charts ([rendered page](https://htmlpreview.github.io/?https://github.com/Tokey/Clay/blob/main/docs/index.html)) |
