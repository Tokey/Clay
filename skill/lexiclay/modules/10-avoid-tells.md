# Module 10: Avoid tells

Purpose: list the words, phrases and sentence shapes that the two authors (the student and Prof. Claypool) do not use, so a draft stays inside their measured habits.
Every item gives the authors' rate, the plain replacement and the linter rule id, so an agent can fix a ClayValuator report line by line.
Reader: an LLM agent that is about to write or revise a paper. Read sections 1 and 6 first, use sections 2 to 5 as lookup tables, run section 8 before submission.

Conventions. Rates are per 1,000 words ("per 1k"). S = student papers, A = advisor and lab papers, O = other researchers (the comparison corpus). Words under discussion are in backticks. Double quotes mark only the authors' own words, each with a paper id. Cross-references: 05-structure (section order), 06-voice (lexicon, numbers), 07-phrasebank (verbatim phrases), 11-revise (the ClayValuator loop).

## Contents

1. Principle: measured habits, not a ban list
2. Words: banned, limited and allowed
3. Phrases and transitions
4. Sentence and paragraph shapes
5. Document-level habits
6. Where the effort pays and where it does not
7. How the linter reports each item and how to fix it
8. Pre-submission checklist

## 1. Principle: measured habits, not a ban list

Source of every number: the validated tells table (patterns counted in 19 student documents, 99+ advisor and lab documents, and the comparison corpus of other researchers), the tell rules with the share of documents where each rule fires, and the habit rates by group. Small groups: the student group is 15 documents in the habit table (13 in the rule validation), and the set of LLM drafts used to validate the rules is only 7 documents, so every share for LLM drafts moves in steps of 0.143. Treat those shares as weak evidence and the author rates as strong evidence.

Rules of use.

1. The target is the authors' habit. A word is flagged because the authors do not write it, not because it sounds like a machine. Check the rate columns in section 2 before deleting anything. Several words that generic "AI-word" lists ban are normal for these authors: `moreover`, `novel`, `robust`, `insights`, `in order to`, `very`, `perhaps`, `tends to`, `Overall,`. Advisor first-author papers use `in order to` 8.1, `insights` 3.2, `moreover` 2.7, `robust` 1.7, `Overall,` 1.7, `perhaps` 1.7 and `novel` 1.5 times per 10k words (research report R2). Do not delete these on sight; keep them at the authors' rate.
2. Every ban comes with a replacement. Write the replacement, not a different fancy word. Swapping `utilize` for `employ` or `crucial` for `essential` keeps the problem, because the whole synonym cluster is over-used by other writers (R2, A5).
3. Two verdict levels. Error: the word is absent or nearly absent in the authors' papers (zero in student papers, at most about 5% of advisor documents). Zero uses allowed. Warning: the authors use it, but at a low rate; stay under the cap in section 7.
4. Prefer plain verbs, concrete nouns and numbers. The authors write `use`, `show`, `find`, `help`, `make sure`, `start`, `improve`, `many`. Where the student's rate of a word is higher than the advisor's (for example `enhance`, `harness`, `ensure`), the student's rate is the ceiling, and the advisor's lower rate is the safer target (inferred).
5. Do not fix a tell by adding a different tell. Replacing a banned word with a longer phrase, deleting a dash and adding a comma chain, or splitting a list into a rule of three all keep the signature. Rewrite the sentence around a fact.
6. Do not copy the authors' slips. Their papers contain typos and unchecked cross-references (for example repeated words, wrong figure numbers, placeholder DOIs). These are not habits to imitate. Style rules here target word choice and shape only.
7. Student vs. advisor. Student: the default. Advisor: marked where the advisor's habit differs (for example `a novel finding`, `commence`, `in order to`, claims of novelty). Where they differ, write the student's way.
8. Do not over-correct into simple English. Removing tells is not the same as simplifying. The authors' register is academic: 5.1 letters per word, Flesch reading ease about 39, about 49 nominalizations per 1k words, about 3 numbers per 100 words (medians over 147 works). Drafts written to this module's "plain" advice overshoot: 93% of the LLM imitation drafts break at least one register limit of rule VOICE-REG-001 (words too short, prose too easy, too few nominalizations, too many numbers), against 13% of the authors' papers. Replace a banned word with the authors' word, which is often just as long (`use` for `utilize`, but `performance`, `significantly`, `evaluation`, `participants` and `degradation` stay). Module 06, section 2.7 gives the bands by section.

Positive baseline in one paragraph. The authors write declarative sentences averaging about 20-23 words in an academic register (rule 8), open with `The` (about 14% of sentences, student) or `This` (about 8%), state the number, name the condition, hedge with `may`, `appears` and `tends to` at about 10 hedges per 1k words (S 9.6, A 12.0, O 7.4), boost rarely (S 1.4, A 1.2, O 2.0 boosters per 1k), and end a paragraph on a fact, a number or a cited result. Everything below is a deviation from that baseline.

## 2. Words: banned, limited and allowed

Columns: rates per 1k words for S / A / O, the verdict, the replacement, the rule id. Rule ids all start TELL-LEXI-. An asterisk marks a rate-capped rule (see section 7 for the cap and how to count hits).

### 2.1 Banned: error, zero uses

Student and advisor rates are zero or near zero; other researchers use most of these 2 to 7 times more often.

| word | S / A / O per 1k | write instead | rule |
|---|---|---|---|
| `delve` (all forms) | 0 / 0.006 / 0.012 | look at, study, examine | 001 |
| `tapestry` | 0 / 0 / 0 | drop the metaphor | 002 |
| `intricacy`, `intricacies` | 0 / 0 / 0.005 | details | 003 |
| `intricate`, `intricately` | 0 / 0.001 / 0.011 | complex, detailed | 004 |
| `meticulous`, `meticulously` | 0 / 0 / 0.005 | careful, carefully | 005 |
| `commendable`, `commendably` | 0 / 0 / 0 | drop | 006 |
| `pivotal` | 0 / 0 / 0.013 | important, key | 007 |
| `paramount` | 0 / 0.001 / 0.008 | important | 008 |
| `multifaceted` | 0 / 0 / 0.003 | name the facets | 009 |
| `nuanced`, `nuance` | 0 / 0.003 / 0.016 | say which difference | 010 |
| `landscape` | 0 / 0 / 0.032 | field, area, or drop | 011 |
| `realm` | 0 / 0.001 / 0.006 | area, field | 012 |
| `underscore` (all forms) | 0 / 0.004 / 0.034 | show | 013 |
| `showcase` (all forms) | 0 / 0 / 0.029 | show | 014 |
| `foster` (all forms) | 0 / 0.007 / 0.033 | help, support | 017 |
| `garner` | 0 / 0 / 0.004 | get, receive | 018 |
| `bolster` | 0 / 0.001 / 0.001 | support, strengthen | 019 |
| `embark` | 0 / 0 / 0.002 | start | 020 |
| `unveil` | 0 / 0 / 0.004 | show, present | 021 |
| `unravel` | 0 / 0 / 0.004 | explain, understand | 022 |
| `unlock` | 0 / 0.001 / 0.007 | enable | 023 |
| `empower` | 0 / 0.001 / 0.019 | let, allow | 024 |
| `streamline` | 0 / 0.003 / 0.006 | simplify | 025 |
| `seamless`, `seamlessly` | 0.014 / 0.011 / 0.058 | drop, or state the measured property | 026 |
| `holistic`, `holistically` | 0 / 0.001 / 0.026 | say what is combined | 027 |
| `synergy`, `synergistic` | 0 / 0.003 / 0.005 | say which parts interact | 028 |
| `cutting-edge` | 0 / 0 / 0.003 | recent, current | 030 |
| `groundbreaking` | 0 / 0 / 0.002 | new | 031 |
| `transformative` | 0 / 0 / 0.004 | drop | 032 |
| `revolutionize` | 0 / 0 / 0.008 | change | 033 |
| `game-changer` | 0 / 0 / 0 | drop | 034 |
| `invaluable` | 0 / 0.001 / 0.002 | useful | 035 |
| `noteworthy` | 0 / 0.006 / 0.008 | drop, or say why it matters | 036 |
| `remarkable`, `remarkably` | 0 / 0.011 / 0.029 | drop; give the number | 038 |
| `profound`, `profoundly` | 0 / 0.001 / 0.004 | large, strong | 039 |
| `testament` | 0 / 0 / 0.001 | drop | 040 |
| `intriguing` | 0 / 0 / 0.005 | interesting, or drop | 041 |
| `ever-evolving`, `rapidly evolving` | 0 / 0 / 0.001 | drop | 042, 043 |
| `vibrant` | 0 / 0 / 0.001 | drop | 044 |
| `myriad` | 0 / 0.007 / 0.003 | many | 045 |
| `plethora` | 0 / 0.003 / 0.008 | many | 046 |
| `facet`, `facets` | 0 / 0 / 0.007 | aspect, part | 048 |
| `shed light` | 0 / 0.003 / 0.013 | show, explain | 049 |
| `pave the way` | 0 / 0 / 0.007 | enable | 050 |
| `a deeper understanding` | 0 / 0.001 / 0.008 | understanding | 051 |
| `valuable insight(s)` | 0 / 0.013 / 0.020 | say what was learned | 052 |
| `key insight(s)` | 0 / 0 / 0.005 | say what was learned | 053 |
| `endeavor`, `endeavour` | 0 / 0.003 / 0.009 | work, effort | 054 |
| `aforementioned` | 0 / 0.008 / 0.044 | this, these | 059 |
| `vital` | 0 / 0.006 / 0.017 | important | 061 |

Notes on the bans.

- `myriad` and `plethora` are rare among other researchers too (0.003 and 0.008 per 1k); they are banned because the authors almost never write them (advisor documents: 3.0% and 1.2%).
- In the rule validation, a few student documents still trip an error word: `nuanced`, `foster`, `unlock`, `seamless` and `valuable insights` each fire in 2 of 13 student documents, and `commendable`, `underscore`, `showcase`, `empower`, `holistic`, `remarkable` in 1 of 13. Zero in the habit table does not mean impossible; it means fix it.
- Whole-synonym swaps do not help: the evidence says `crucial`, `essential`, `key` rise together (R2, A5), while the plain `important` falls. The authors write `important`.

### 2.2 Avoid or limit: warnings with rate caps

The authors use these, but at a fraction of the other researchers' rate. Use the plain replacement by default; keep any remaining use under the cap.

| word | S / A / O per 1k | verdict | write instead | rule (cap per 1k) |
|---|---|---|---|---|
| `leverage` (all forms) | 0.014 / 0.038 / 0.263 | avoid (O is 6.3x A) | use | 015 (any hit warns) |
| `utilize`, `utilization` | 0.072 / 0.173 / 0.528 | avoid (O is 3.0x A) | use | 055 (any hit warns) |
| `ensure` (all forms) | 0.101 / 0.132 / 0.469 | avoid (O is 3.5x A) | make sure; or state the fact without it | 066 (any hit warns) |
| `crucial`, `crucially` | 0.014 / 0.029 / 0.106 | avoid (O is 3.2x A) | important | 060 (any hit warns) |
| `comprehensive` | 0.014 / 0.032 / 0.120 | avoid (O is 3.4x A) | complete, full, or drop | 062 (any hit warns) |
| `enhance`, `enhancement` | 0.318 / 0.171 / 0.600 | limit | improve, improvement | 067* (0.95) |
| `robust`, `robustly`, `robustness` | 0.029 / 0.067 / 0.159 | limit; technical sense only | reliable; or name the statistic | 063* (0.25) |
| `novel` | 0 / 0.099 / 0.168 | limit | new | 064* (0.3) |
| `diverse` | 0.058 / 0.042 / 0.175 | limit | different, varied, or list the groups | 065* (0.25) |
| `facilitate` | 0.029 / 0.056 / 0.127 | limit | help, allow | 056* (0.25) |
| `encompass` | 0.029 / 0.018 / 0.046 | limit | include | 057* (0.25) |
| `paradigm` | 0.029 / 0.014 / 0.078 | limit | approach, model | 029* (0.25) |

Rules for these words.

- Student: write `use` for `utilize` and `leverage` every time. The student's own rate of `utilize` is 0.072 per 1k, in 21% of documents, and `leverage` appears in 5% of documents; both rule hits fire in the student's recent papers (utilize in 5 of 13, ensure in 5 of 13, crucial in 2 of 13), so they are real slips and not noise.
- `ensure`: the authors use `make sure` or a direct claim. Constructed example: replace `to ensure fairness` with `so that both players had the same latency`. Use `ensure` zero times unless a rewrite would be clumsy.
- `enhance`: student rate 0.318 per 1k is the highest of the three groups, about twice the advisor's. Write `improve` for verbs and `improvement` for nouns. Keep `enhance` only inside a proper name or a quoted technique.
- `robust`: keep it for its statistical or engineering sense (an estimate that does not change under outliers). Advisor first-author papers use it about 1.7 times per 10k words; the student uses it once per 35k words. Student: avoid it.
- `novel`: Student: none of the student papers in the bundle uses `novel`, `first` or a best-of-our-knowledge claim. Advisor: uses it sparingly ("a novel finding" and "a novel approach" in C-Jour-2020_delay-motion-tomm). Default to `new`, and state what is new as a fact: no published study has measured X (see TELL-SHAPE-007 in section 4).
- `diverse`: the habit table shows student papers say `different` or list the groups. Write `players of different skill` or name the three genres.

### 2.3 Allowed with a cap: words that look like tells but are the authors' own

Do not treat these as errors. Keep them near the authors' rate.

| word | S / A / O per 1k | note | rule (cap per 1k) |
|---|---|---|---|
| `harness` | 0.332 / 0.036 / 0.022 | Student only: 74% of student documents, about 15 times the other groups. Use for a test harness or software harness (inferred from context). Do not use it as a verb for `use`. | 016* (1.0) |
| `notable`, `notably` | 0.087 / 0.038 / 0.106 | In 16% of student and 14% of advisor documents. Prefer `in particular` or drop. | 037* (0.26) |
| `interplay` | 0.029 / 0.028 / 0.013 | Authors use it more than others, about 1 per 35k words. Prefer `interaction` when two factors are tested together. | 047* (0.25) |
| `commence` | 0.029 / 0.043 / 0.001 | Advisor habit (14% of advisor documents; 0.1% of others). Student: write `start` or `begin`. | 058* (0.25) |
| `moreover` | 0.159 / 0.263 / 0.254 | Same rate as others, but 42% to 57% of author documents use it; fine at that rate. Student: prefer `also`. | TRAN-002* (0.79) |
| `insights` (alone) | not in table | Advisor first-author papers use it about 3 times per 10k words (R2). Allowed alone; the pair `valuable insights` is banned. | none |

The student's most frequent function words, for contrast with other researchers (per 1k): `also` 1.7 (A 1.2), `while` 2.7 (A 2.2, O 1.5), `each` 5.0 (A 3.1, O 2.5), `both` 2.1 (A 1.5, O 1.2), `very` 0.41 (A 0, O 0.18), `about` 1.3 (A 1.8, O 0.37). Student `which` is 1.6 per 1k, half the rate of other researchers (3.4); student `therefore` is 0 (O 0.40). Positive form: write `each` and `both` for conditions and players, `while` for a contrast inside one sentence, and avoid starting a clause with `which` after a comma when a short new sentence works.

## 3. Phrases and transitions

### 3.1 Phrases (TELL-PHRA)

| phrase | S / A / O per 1k | verdict | write instead | rule |
|---|---|---|---|---|
| `plays a crucial/pivotal/vital/key/critical/essential/significant role` | 0 / 0.008 / 0.024 | ban (error) | matters for, affects; give the size of the effect | PHRA-001 |
| `serves as a`, `serve as an` | 0 / 0.014 / 0.045 | ban (error) | is a | PHRA-002 |
| `stands as a` | 0 / 0 / 0.002 | ban (error) | is a | PHRA-003 |
| `it is important to note`, `it is worth noting` | 0 / 0.001 / 0.045 | ban (error) | drop it and state the point | PHRA-004 |
| `it should be noted` | 0 / 0.006 / 0.011 | ban (error) | drop it and state the point | PHRA-005 |
| `in today's` | 0 / 0 / 0 | ban (error) | drop; give a year or a number for the market | PHRA-006 |
| `in the ever-` / `in the fast-` | 0 / 0 / 0.007 | ban (error) | drop | PHRA-007 |
| `in the realm of` | 0 / 0 / 0.002 | ban (error) | in | PHRA-008 |
| `a wide/broad/diverse range/array/variety of` | 0.043 / 0.102 / 0.066 | allowed, capped 0.31 | many, several, or list them | PHRA-009* |
| `not only X but also Y` | 0.029 / 0.046 / 0.098 | limit, capped 0.25 | two plain sentences | STRU-001* |
| `this highlights/underscores/emphasizes/demonstrates/showcases/illustrates` | 0.029 / 0.017 / 0.024 | allowed, capped | say what the result means, with the number | STRU-002* |
| `, highlighting/underscoring/emphasizing/showcasing/reflecting/ensuring/contributing ...` | 0.173 / 0.047 / 0.186 | allowed, capped | end the sentence; new sentence if needed | STRU-003* |

Positive forms.

- Instead of a significance phrase, say the effect and its size. Real model of that pattern: "small frametime spikes (e.g., 75 ms) do not significantly impact success rates" (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual).
- Instead of `serves as a`, use the copula. Constructed example: replace `Lead Rush serves as a testbed` with `Lead Rush is a testbed`. Copula avoidance (`serves as`, `stands as`, `marks`, `represents`, `boasts`, `offers`) is a known model tendency (R2, C1); the authors say `is`, `has`, `provides`.
- Student: trailing participle clauses occur at 0.17 per 1k (about once per 5,800 words); advisor 0.05 per 1k (about once per 21,000 words). Budget: at most 1 in a 5,000 word paper, and only a plain participle that states a measured fact, never `highlighting`, `underscoring` or `ensuring`.

### 3.2 Transitions (TELL-TRAN)

| word | S / A / O per 1k | verdict | write instead | rule |
|---|---|---|---|---|
| `furthermore` | 0.014 / 0.060 / 0.233 | avoid | also, in addition | TRAN-001 (any hit warns) |
| `moreover` | 0.159 / 0.263 / 0.254 | allowed, capped 0.79 | also | TRAN-002* |
| `additionally` | 0.115 / 0.061 / 0.276 | limit, capped 0.35 | also | TRAN-003* |
| `ultimately` | 0 / 0.007 / 0.041 | ban | drop | TRAN-004 |
| `essentially` | 0 / 0.014 / 0.029 | ban | drop | TRAN-005 |
| `arguably` | 0 / 0.007 / 0.005 | ban | drop; state the claim or hedge with `may` | TRAN-006 |
| `in conclusion` | 0 / 0 / 0.011 | ban | In summary (rare) or no marker | TRAN-007 |

Transition habits of the authors (per 1k words, S / A / O).

- `however` 0.8 / 1.0 / 1.2; `thus` 0.16 / 0.36 / 0.36; `also` 1.7 / 1.2 / 1.7; `therefore` 0 / 0 / 0.40; `overall` 0.27 / 0.37 / 0.31; `since` 0.15 / 1.0 / 0.52; `so` 0.74 / 0.77 / 0.46; `whereas` 0.22 / 0 / 0.
- Student sentences open with a transition word 2.6% of the time (about 1 in 40 sentences); advisor 4.4%; other researchers 5.7%. Student: put no more than one transition opener in a paragraph of 6 to 8 sentences; most sentences open with the subject (`The`, `This`, a condition name, `Players`).
- Allowed openers: `However,`, `Also,` sparingly, `Overall,` (see section 5). Not allowed as openers: `Importantly,`, `Crucially,`, `Notably,`, `Interestingly,`, `Significantly,`, `Remarkably,`, `Ultimately,`, `Essentially,` (TELL-SHAPE-005; in 15% of student, 5% of advisor and 14% of LLM draft documents).
- Positive pattern for contrast and addition: one sentence with `while` or `both ... and`, or a second sentence that opens with its own subject. Constructed example: `Players hit more targets at 240 Hz. Accuracy did not change.`

## 4. Sentence and paragraph shapes

Each item: what the LLM-style draft does, the rule id, the authors' habit, and a rewrite. Rewrites marked constructed are not from the papers; the others quote the papers.

### 4.1 Label-colon openers (VOICE-PUNCT-006, warning)

Shape: a sentence that opens with a short label and a colon, such as `Key result: ...` or `Takeaway: ...`.
Authors: the paper rule fires on 46% of student and 46% of advisor documents, but this is mostly captions and run-in headings such as `Figure 3: ...` (inferred); it fires on 86% of LLM drafts. Fix only in running prose.
Write instead: put the claim in the sentence. The advisor's own label-like device is a plain lead-in: "As a take-away" (C-Conf-2021_csgo-lag-21).

> Constructed example. Before: `Key finding: players noticed 50 ms of added latency.` After: `Players noticed 50 ms of added latency.`

Allowed uses of a colon: introducing a list or a defined term inside a sentence, a caption label, a run-in heading. Colon rate is 4.0 per 1k words for the student (A 3.2, O 3.5).

### 4.2 `This highlights ...` and result-significance sentences (TELL-SHAPE-001 error; STRU-002 cap)

Shape: a sentence whose subject is the result or the paper and whose verb is highlights, underscores, demonstrates or emphasizes the importance of something.
Authors: rule fires in 15% of student and 4% of advisor documents; zero in LLM drafts in this set (the habit is already common to human writing here, so apply the rule to the authors' own slips). Write what the result means for players or developers, with the number.

> Constructed example. Before: `These findings underscore the importance of stable frame times.` After: `Players rated 20 ms spikes lower than 0 ms spikes, so developers should keep stutters under 20 ms.`

Model of an author implication stated as a fact, not as emphasis: the advisor's results text points to what the numbers show ("From the graph, ..." and "As a take-away" in the advisor papers).

### 4.3 `not just X but Y`, `not only X but also Y` (TELL-SHAPE-002 error; STRU-001 cap)

Shape: a contrast built to sound balanced, or the form `it is not X, it is Y`.
Authors: raw rate of `not only` is 0 in the median document of all three groups; the student rate in the tell table is 0.029 per 1k (10% of documents), advisor 0.046 (17%), other researchers 0.098 (33%). Rule fires in 15% of student, 5% of advisor documents. Make one plain claim, or two sentences.

> Constructed example. Before: `Frame-time spikes affect not just score but also perceived quality.` After: `Frame-time spikes lowered score. They also lowered the quality rating.`

### 4.4 Trailing participle clauses (STRU-003, cap)

Shape: a comma and an -ing clause that adds a judgement (`, highlighting ...`, `, ensuring ...`, `, contributing to ...`).
Authors: 0.17 per 1k (student), 0.05 (advisor), 0.19 (others). Rewrite as a new sentence or delete.

> Constructed example. Before: `Latency raised miss rates, highlighting the need for lag compensation.` After: `Latency raised miss rates by 8 points. Lag compensation reduces this cost.`

### 4.5 Triplets and `whether it is X, Y or Z` (TELL-SHAPE-004 error)

Shape: three parallel items added for rhythm, or the frame `whether it is A, B, or C`.
Authors: this exact frame fires in 1% of advisor documents and in no student document. Name the case that matters, or list the actual conditions with their values. The authors do list real sets: the three latency levels, the 8 x 3 design, the nine latency conditions. A list of three is fine when the study has three items; a list of three adjectives is the tell.

> Constructed example. Before: `The game must be fast, fair, and fun.` After: `The game must keep input latency under 50 ms for both players.`

Also avoid vague groups (`others`, `researchers`, `various factors`) without a citation; name the citation or the factor.

### 4.6 Rhetorical and framing questions (VOICE-PUNCT-007, warning)

Shape: a question to the reader in the introduction or discussion (`But what does this mean for players?`).
Authors: question marks are 0.25 per 1k at the student median (0 for the advisor median). One student paper has a single rhetorical question in Section 5.4; most student papers have none, and two advisor papers state that they have none. The rule fires in 69% of student documents because questionnaire items, titles and quoted study questions contain a question mark; real rhetorical questions are rare (inferred).
Write instead: a statement (`This paper studies whether ...`). Questionnaire wording stays as a question. If research questions exist, label them (see section 5). Title and paper models: "Lower is Better? The Effects of Local Latencies on Competitive First-Person Shooter Game Players" (C-Conf-2021_csgo-lag-21) is the only title in the bundle with a question mark; do not put one in the body.

### 4.7 Closing summary sentence on every paragraph

Shape: the last sentence restates the paragraph (`Overall, this shows that ...`, `This suggests that ...` after a result already stated).
Authors: paragraphs end on the number, the condition or a cited result. In the bundle: the Introduction ends on the headline finding in T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho; a Related Work section ends on a cited study, with no synthesis paragraph (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag); an Analysis has no closing summary paragraph (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet); the Conclusion ends on a numeric finding (C-Conf-2022_nav-chi-22, C-Conf-2024_game-load-fdg-24).
Write instead: stop after the last fact. Put one `Overall,` or `In summary` paragraph only where the section needs it (section 5).

### 4.8 Bold inline labels and emphasis (VOICE-PUNCT-005, warning)

Shape: `**Label:** text` bullets, bold key phrases, italics for emphasis.
Authors: bold in running prose is 0 in all groups (rate 0 per 1k; no emoji either). Allowed typography: run-in paragraph headings where the venue template uses them (C-Conf-2024_game-load-fdg-24 uses run-in headings as its only typographic structure; T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players- uses bold run-in labels in Related Work instead of subsections), section headings, caption labels. No emphasis inside sentences. In LaTeX, use `\paragraph{...}` for run-in headings, never `\textbf{}` inside a sentence.

### 4.9 Bullet lists in prose sections

Shape: bullets for findings, contributions, limitations or related work.
Authors: no bullet list in the body in at least 7 of the 24 papers in the bundle (student: T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s-; advisor: C-Conf-2016_delay-action-ism, C-Conf-2014_cloud-games, C-Conf-2022_nav-chi-22, C-Conf-2022_game-stream-imc-22, C-Conf-2023_frame-variation-chi-23, C-Conf-2021_csgo-lag-21). The exceptions are a numbered procedure list, e.g. (1) to (10) in C-Conf-2023_frame-variation-chi-23, two questionnaire bullets in T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet, and inline enumerations.
Write instead: an inline enumeration: `1) ..., 2) ..., and 3) ...`, as in C-Conf-2014_cloud-games, C-Conf-2022_game-stream-imc-22 and C-Conf-2016_delay-action-ism. Bullets are acceptable only for the questionnaire items and the numbered procedure steps.

### 4.10 Em dashes (VOICE-PUNCT-001, warning)

Shape: a clause set off with an unspaced or spaced em dash.
Authors: the em dash rate is 0 per 1k at the median in all groups (90th percentile: S 0.14, A 0.28, O 0.79); the rule fires in 31% of student and 15% of advisor documents. The authors use a spaced en dash for an aside: "Zombiefield – a single player FPS game ... –" (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc). Spaced en dash rate: S 3.9, A 2.8, O 0 per 1k (some of these are title separators and numeric ranges). Counting only asides with a word on both sides, the student's median is 4.4 per 1k (15 per paper; the 2026 papers 1.6-3.0 per 1k) and the advisor's own papers 0.7 per 1k (2 per paper).
Write instead: a comma, parentheses or a new sentence. Use a spaced en dash for an aside of the kind above at about 2-3 per 1k words in a student-first paper (module 06, Section 5.2, item 2), and only once or twice in an advisor-first paper. In the authors' titles, a hyphen or en dash separates the name from the description: "Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games" (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet). Numeric ranges use `--` in LaTeX source.
Caution: do not remove dashes by writing long comma chains. Keep sentences near 20 words.

### 4.11 Sentence-opening intensifiers (TELL-SHAPE-005, warning)

Shape: a sentence that opens with `Importantly,`, `Crucially,`, `Notably,`, `Interestingly,`, `Significantly,`, `Remarkably,`, `Ultimately,` or `Essentially,`.
Authors: fires in 15% of student, 5% of advisor and 14% of LLM drafts. Drop the opener and state the point. If the point is surprising, show the number: `Players scored higher at 360 Hz than at 500 Hz.` (constructed example).

### 4.12 Significance and novelty claims (TELL-SHAPE-006, 007, 008)

- TELL-SHAPE-006: `a critical/crucial/key/vital/essential/important/significant role/factor/aspect`. Fires in 8% of student, 16% of advisor documents. Write `affects`, `matters for` and give the size.
- TELL-SHAPE-007: `to the best of our knowledge`, `first-of-its-kind`, `fills this gap`. Fires in 8% of student, 20% of advisor documents, none in LLM drafts. Student: none of the student papers in the bundle uses `novel`, `first` or the best-of-our-knowledge phrase. State what was not measured before, for example: no published study has measured X (constructed example). The student's gap paragraph ends with a plain purpose sentence: "Our paper seeks to address this by ..." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag).
- TELL-SHAPE-008: `offers/provides valuable/important/actionable/practical/key/new insights/guidance`. Fires in 8% of student, 7% of advisor documents. Name the guidance: `Game developers should keep stutters under 20 ms` (constructed example).

### 4.13 Restatement formulas (TELL-SHAPE-003, warning)

Shape: `in other words`, `that is to say`, `put simply`.
Authors: fires in 23% of student, 16% of advisor and 14% of LLM draft documents, so the authors do use them occasionally; the rule asks for one clear statement instead. Say it once, plainly. Keep at most one per paper.

### 4.14 Punctuation and register slips (VOICE-PUNCT-002, 003, 004)

- Exclamation mark (error): fires in 8% of student, 11% of advisor and 14% of LLM drafts; most hits are probably quoted game text or titles (inferred). In prose, end with a period.
- Contraction (error): fires in 8% of student documents, 0% of advisor documents. Write `do not`, `cannot`, `it is`. The student's contraction rate is 0 at the median (90th percentile 0.7 per 1k), so a contraction in a draft is a slip.
- More than one semicolon in a paragraph (warning): fires in 69% of student, 82% of advisor and 57% of LLM drafts. The authors use about 1.3 semicolons per 1k words, so this is a weak signal; use a period when a clause can stand alone, and do not spend effort here.

### 4.15 Long sentences and paragraphs (STRUCT-005 and 006, warning)

The authors' sentences average about 20 words. STRUCT-005 fires in 92% of student, 90% of advisor and 86% of LLM draft documents, so it does not separate groups; one or two hits per paper are normal. STRUCT-006 (long paragraph) fires in 31% of student, 10% of advisor and 0% of LLM drafts. Split at the next idea. Human writing varies sentence length: short sentences under 11 words and long ones over 34 words both occur more often in human text (R2, B2). Do not make every sentence 18 to 22 words (inferred from R2).

### 4.16 Worked paragraph rewrite (constructed example)

The draft below is constructed to contain several tells; the rewrite follows the authors' habits (plain verbs, the number, the condition, a fact at the end). The numbers are placeholders for an agent to replace with its own data.

> Draft. Notably, our findings underscore the pivotal role of frame-time stability in the ever-evolving landscape of competitive gaming. Furthermore, this study leverages a comprehensive design to ensure robust results, highlighting valuable insights for developers.

> Rewrite. Players scored lower with frame-time spikes than without them. The drop was {X} points at {Y} ms and grew with spike length. We used a within-subjects design with {N} players so that each player saw every condition. Developers should keep spikes under {Z} ms.

What changed, item by item: `Notably,` dropped (TELL-SHAPE-005); `underscore`, `pivotal`, `landscape`, `ever-evolving` removed (TELL-LEXI-013, 007, 011, 042); `Furthermore` replaced by a new sentence (TELL-TRAN-001); `leverages` became `used` (TELL-LEXI-015); `comprehensive` and `robust` dropped (TELL-LEXI-062, 063); `to ensure` became `so that` (TELL-LEXI-066); `highlighting valuable insights` became a named recommendation (TELL-STRU-003, TELL-LEXI-052). The rewrite is four sentences of 8 to 19 words, ends on the recommendation, and keeps the condition and the measure in every sentence.

Checking recipe for a paragraph: (1) underline each claim; (2) attach a number, a condition or a citation to each; (3) delete any sentence that only comments on the previous one; (4) read the last sentence and keep it only if it states a fact; (5) re-run the linter on the paragraph.

### 4.17 Constructed before and after pairs for frequent slips

Constructed examples, one per common drift. Replace the bracketed slots with real values.

| draft habit | author-style form |
|---|---|
| `We leveraged Unity to utilize a custom spike generator.` | `We built the spike generator in Unity.` |
| `This ensures that results are robust.` | `We used {N} players per condition, and the confidence intervals are {W} wide.` |
| `A wide range of games were considered.` | `We tested {k} games from {g} genres.` |
| `It is important to note that latency varied.` | `Latency varied from {a} ms to {b} ms.` |
| `Interestingly, accuracy did not change.` | `Accuracy did not change.` |
| `The results are not just significant, they are meaningful.` | `The difference was {d} points, about {p}% of the mean score.` |
| `Why does this matter? Because players notice.` | `Players noticed spikes of {s} ms and above.` |
| `Overall, this demonstrates the importance of low latency.` | `Latency above {L} ms lowered scores in every game we tested.` |
| `Our paper makes three contributions: ...` as a bullet list | `This paper presents {study}. We find {result}.` in prose, per section 5.3 |

## 5. Document-level habits

Numbers are medians over documents with the 10th to 90th percentile in brackets, from the habit table. n: student 15, advisor and lab 99, other researchers 285.

### 5.1 Hedging and boosting

| feature | S | A | O |
|---|---|---|---|
| hedges per 1k words | 9.6 [7.2 to 13.4] | 12.0 [7.6 to 16.2] | 7.4 [3.8 to 12.9] |
| boosters per 1k words | 1.4 [0.6 to 2.5] | 1.2 [0.3 to 2.7] | 2.0 [0.8 to 3.6] |
| attitude markers per 1k words | 0.9 [0.4 to 2.1] | 1.1 [0.4 to 2.2] | 1.2 [0.3 to 2.3] |

Rules.

1. Hedge more than other researchers: 8 to 14 hedge words per 1k words, about 40 to 70 in a 5,000 word paper. A draft below 7 per 1k is outside the student's 10th percentile.
2. Boost less: stay under 2.5 boosters per 1k (about 12 in 5,000 words). Boosters are words such as `clearly`, `strongly`, `definitely`, `always`, `must` (the word list is in module 06).
3. Hedge with the authors' forms: `may`, `appears`, `tends to`, `perhaps`, `suggests`, `seems`, `likely`. Advisor first-author papers use `perhaps` about 1.7, `tends to` about 1.1 and `very` about 1.9 times per 10k words.
4. Attitude markers (important, surprising, unfortunately) stay near 1 per 1k. Fewer than 0.4 or more than 2.2 is atypical.

### 5.2 First person: we and our

- Habit table: sentences that open with `We` are 2.7% for the student, 3.1% for the advisor and 6.7% for other researchers; sentences that open with `Our` are 2.4%, 1.8% and 1.0%. Student `We` sentence openers are about 1 in 37. Do not open consecutive sentences with `We`.
- Student: `we` is sparse in the shortest papers. In T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies- it occurs twice and `our` once; in T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s- twice; in C-Conf-2025_reflex-qomex-25 three times. In a full study paper, `we` appears throughout design actions (the advisor's pattern in C-Conf-2024_game-load-fdg-24 and C-Conf-2024_frame-variation-mmsys-24: "we developed", "we used", "We configured").
- Student: results are narrated impersonally; self-reference is `This paper`, `This demonstration`, `Our demonstration`. `This paper` appears at 0.9 per 1k for the student (A 1.0, O 0.8). Student `we present` median 0 (A 0.36 per 1k).
- Advisor: one early paper uses no `we` at all, 18 `our` and 7 `this paper` (C-Conf-2010_precision-deadline-mmsys). Results are narrated with "This section analyzes ..." and "From the graph, ..." (C-Conf-2023_frame-variation-chi-23).
- Never `I`. The notes for the bundle papers record no first-person singular in the student papers that mention it and in the advisor papers that mention it (inferred for the rest).
- Authors' own earlier work is cited in the third person, never as a self-quote: "Claypool and Claypool [7] show" (C-Conf-2023_frame-variation-chi-23), "Tokey et al. [9]" and "Xu and Claypool [8]" (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet), "Previous work has found ... [5]" (C-Conf-2014_cloud-games). Do not write `we previously showed`.

### 5.3 Signposting, roadmaps and contribution lists

- Contribution bullet lists: raw rate 0 in all three groups. 12 of 12 student papers and 12 of 12 advisor papers in the bundle have no bulleted contributions list, no numbered research questions, and no formal hypotheses (exceptions: "R1"/"R2" appear once, unreferenced afterwards, in T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc; a Friedman null in C-Conf-2014_cloud-games; expectations stated afterwards in C-Conf-2024_frame-variation-mmsys-24: "It was expected that ..."). Write the purpose and the contributions as prose.
- Prose contribution forms from the papers: "This paper presents ..." (C-Conf-2023_frame-variation-chi-23, C-Conf-2021_csgo-lag-21, C-Conf-2025_reflex-qomex-25); "Our paper seeks to address this by ..." (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag); "We design and implement ..." and "Lastly, we derive ..." (C-Conf-2016_delay-action-ism); a prose lead-in "in several ways:" with an inline 1) 2) 3) (C-Conf-2015_twitch-tv).
- Roadmap: `roadmap` sentences at 0.22 per 1k (student), 0.18 (advisor), 0 at the median for others. Roadmaps are used more by the authors than by others, but not always: T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho has none, and the intro ends on the headline finding. When a roadmap exists, it must match the section numbers; two advisor-lab papers have a roadmap that skips a section or misnumbers (C-Conf-2024_frame-variation-mmsys-24). Check numbers against headings.
- Introduction does not preview numbers in 3 of the 12 student papers whose notes say so (C-Jour-2026_fps-500-tomm-26, T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual, T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-). Findings go in the Abstract and Conclusion. See module 05.
- Research questions, when a paper does have them: label them RQ1, RQ2 and answer them by the same label in Results (VOICE-PUNCT-007 explicitly accepts labelled RQs). The default for these authors is none.

### 5.4 Closers: `In summary`, `Overall`, `In conclusion`

- `in summary` raw rate: S 0 [0 to 0.18], A 0 [0 to 0.60], O 0 [0 to 0.34]. `overall` per 1k: S 0.27, A 0.37, O 0.31 (90th percentile S 0.91). `In conclusion` is never used (rule TRAN-007).
- Allowed: one `Overall,` or `In summary` per paper section that needs a take-away, mostly in Results or Discussion, not after every section. A paper with a Summary section: the MS thesis has a section 4.6 Summary; the demo paper has a two-sentence summary (T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St).
- The Conclusion states results with numbers and ends with future work in the last paragraph, because none of the student papers has a separate Future Work section in the bundle (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag, C-Jour-2026_fps-500-tomm-26, T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual). A Limitations section exists in some papers (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc has a numbered Limitations section) and not in others; follow module 05.

### 5.5 Sentence openers (share of sentences)

| opener | S | A | O |
|---|---|---|---|
| `The` | 0.142 | 0.156 | 0.132 |
| `This` | 0.078 | 0.056 | 0.060 |
| `We` | 0.027 | 0.031 | 0.067 |
| `Our` | 0.024 | 0.018 | 0.010 |
| preposition | 0.107 | 0.137 | 0.151 |
| transition word | 0.026 | 0.044 | 0.057 |
| subordinate clause | 0.027 | 0.051 | 0.030 |
| participle | 0.021 | 0.030 | 0.039 |
| expletive (`There is`) | 0.006 | 0.008 | 0.002 |
| `It` | 0.006 | 0 | 0.012 |
| noun subject | 0.018 | 0 | 0 |

Use: a draft where `We` or a transition word opens more than about 5% of sentences, or where participles open more than 7%, drifts toward the other-researcher profile. The student opens sentences with a noun subject (a condition, a figure, a measure) at 1.8%, which other groups almost never do; examples of such openers are in the exemplars.

### 5.6 Other habits that distinguish the authors from other researchers (per 1k)

- `Figure` spelled out: S 2.0, A 1.9, O 0.5; `Fig.` abbreviation 0 in S and A. `Section N` references: S 0.9. `vs.` 0; `versus` S 0.5. Numbers with digits: S 43 per 1k (O 29). These belong to modules 04 and 06; they are listed here only because a draft that uses `Fig.` and `vs.` differs from the authors.
- `etc` 0 for S, A (O 0 to 0.46); `et al.` S 2.2, A 1.0, O 0.3; `e.g.` S 1.5, A 1.5, O 0.4; `such as` S 0.7; `for example` S 0.2; `via` S 0.9. Use `e.g.` in parentheses and `such as` inside the sentence; never end a list with `etc.`
- `it is` plus adjective frames (`It is clear that`): S 0 [0 to 0.22], A 0 [0 to 0.42], O 0.41 per 1k. Delete the frame and state the fact.

## 6. Where the effort pays and where it does not

Source: the habit table's tell-count features and the rule validation shares (7 LLM drafts). The student group (15 documents) and the LLM draft set (7 documents) are small.

### 6.1 Aggregate tell counts per 1k words (median, 10th to 90th percentile)

| count | S | A | O |
|---|---|---|---|
| all tells | 1.73 [0.67 to 2.54] | 1.35 [0.54 to 3.06] | 3.46 [1.30 to 11.8] |
| lexical tells | 1.26 [0.20 to 1.79] | 0.79 [0 to 2.48] | 2.27 [0.61 to 9.06] |
| phrase tells | 0 [0 to 0.25] | 0 [0 to 0.36] | 0.12 [0 to 0.59] |
| structure tells | 0.15 [0 to 0.66] | 0 [0 to 0.31] | 0.14 [0 to 0.89] |
| transition tells | 0.32 [0 to 0.49] | 0.26 [0 to 0.64] | 0.69 [0 to 1.95] |

Reading: the total, the lexical count and the transition count separate other researchers from the authors (about 2x to 3x at the median; the 90th percentile of others is 4x to 9x the authors'). The structure count does not separate them (S 0.15 vs O 0.14). Phrase tells are 0 at the median for the authors. A separate tell index measured in the lab's own papers rises from 1.7 to 2.9 per 10k words up to 2022, to 4.5 in 2023 and 2024, to 7.1 in 2025 and 2026; the student's own 2023-or-later papers score 4.6 to 5.0, close to the comparison group (5.6) (R2). So the student's own recent papers carry more tells than the advisor's older ones; the advisor's pre-2023 rates are the safer target for lexical choices.

### 6.2 Rank by effect

Spend effort in this order.

1. Lexical verbs and adjectives that other researchers use at 3x or more of the author rate. Largest observed ratios of other-researcher rate to author rate (tell table): `landscape` 7.4, `it is important to note` 7.8, `showcase` 6.8, `leverage` 6.3, `holistic` 4.9, `underscore` 4.2, `ultimately` 3.8, `furthermore` 3.7, `aforementioned` 3.7, `empower` 3.7, `pivotal` 3.5, `ensure` 3.5, `comprehensive` 3.4, `crucial` 3.2, `seamless` 3.2, `foster` 3.2, `utilize` 3.0.
2. Common, unsuspicious words that other researchers use in more documents: `ensure` (66% of other documents vs 26% student, 31% advisor), `enhance` (58% vs 26% and 37%), `utilize` (56% vs 21% and 30%), `furthermore` (55% vs 5% and 18%), `additionally` (49% vs 32% and 20%), `crucial` (35% vs 5% and 10%), `comprehensive` (30% vs 5% and 9%), `leverage` (43% vs 5% and 13%). These are the words that keep creeping in because they do not look suspicious. Search the draft for each.
3. Label-colon openers (rule fires in 86% of LLM drafts vs 46% of author documents): rewrite in prose.
4. Sentence-length variation and paragraph length (STRUCT-006: 0% of LLM drafts vs 31% of student documents is the opposite direction, so too-short paragraphs are the risk): keep paragraphs of 80 to 180 words (inferred) with a mix of short and long sentences.
5. Hedge and booster balance (section 5.1).
6. Transition-opener share and `We` opener share (section 5.5).

### 6.3 Barely occur: cheap to satisfy, do not over-invest

In the corpus these habits are at or near zero in all three groups, so one pass is enough.

- Bold inline emphasis, emoji: 0 per 1k in all groups.
- Em dashes: 0 at the median in all groups; lowest in S and A (90th percentile 0.14 and 0.28); the rule fires in 31% of student documents, so check, but a draft that avoids them has no cost.
- Contractions: 0 at the median; 90th percentile S 0.72.
- `not only ... but also`: 0 per 1k at the median in all groups.
- Banned words with O at or under 0.01 per 1k (`tapestry`, `commendable`, `game-changer`, `ever-evolving`, `vibrant`, `testament`, `in today's`): rare in everyone; do not use, but do not search for them first.
- Exclamation marks: 8% to 14% of documents in every group, so low signal.
- `furthermore`, `moreover` and `additionally` as a group: authors use them at 0.2 to 0.4 per 1k; deleting them all is not required.

### 6.4 Words used by the authors that rule lists often flag (do not remove)

`in order to` (A 0.41 per 1k; S 0 at the median, 90th percentile 0.54), `very`, `perhaps`, `tends to`, `moreover`, `insights`, `novel` (advisor only), `robust` (advisor), `Overall,`. Also curly quotes and perfect grammar are weak evidence (R2, B7); keep correct grammar.

## 7. How the linter reports each item and how to fix it

ClayValuator reads the LaTeX source and prints one line per finding: a severity (error or warning), a rule id, the matched text, a message, and a replacement hint with an arrow. See module 11 for the loop (run, fix, re-run until the score target is met). Known rule families in this module:

| rule id family | what it catches | severity |
|---|---|---|
| TELL-LEXI-001 to 014, 017 to 028, 030 to 036, 038 to 054, 059, 061 | banned word, one hit is a finding | error |
| TELL-LEXI-015, 055, 060, 062, 066 | rare word: leverage, utilize, crucial, comprehensive, ensure | warning on any hit |
| TELL-LEXI-016, 029, 037, 047, 056, 057, 058, 063, 064, 065, 067 | rate-capped word | warning when the rate exceeds the cap |
| TELL-PHRA-001 to 008 | banned phrase | error |
| TELL-PHRA-009 | wide range of | warning when above cap 0.31 per 1k |
| TELL-TRAN-001 | furthermore | warning |
| TELL-TRAN-002, 003 | moreover (cap 0.79), additionally (cap 0.35) | warning when above cap |
| TELL-TRAN-004 to 007 | ultimately, essentially, arguably, in conclusion | error |
| TELL-STRU-001 to 003 | not only/but also (cap 0.25), this highlights (cap), trailing participle (cap) | warning when above cap |
| TELL-SHAPE-001, 002, 004 | result-highlights sentence, not just X but Y, whether it is X, Y or Z | error |
| TELL-SHAPE-003, 005, 006, 007, 008 | restatement, opener intensifier, critical role, novelty or gap claim, offers insights | warning |
| VOICE-PUNCT-001 | em dash | warning |
| VOICE-PUNCT-002, 003 | exclamation mark, contraction | error |
| VOICE-PUNCT-004, 005, 006, 007 | semicolons, bold, label-colon opener, question | warning |
| STRUCT-005, 006 | long sentence, long paragraph | warning |

Report format. Messages come in two forms.
1. Single-hit: `'{match}' (not in the authors' vocabulary).` or `(rare in the authors' papers)` followed by `-> Use: ...` or `-> Prefer: ...`.
2. Rate: `Pattern ... at {rate} per 1k words ({n} times); cap X.` followed by `-> Use it less; prefer: ...`.

Fix procedure.
1. Errors first, in file order. Replace each hit with the replacement in sections 2 to 4; if the replacement is `(drop)`, delete the word and re-read the sentence; if the sentence loses its content, rewrite it around a number, a condition or a citation.
2. Rate-capped warnings: compute the allowed count as the cap times the paper's word count divided by 1,000, rounded down. Examples: cap 0.25 in a 5,000 word paper allows 1 hit; cap 0.95 (`enhance`) allows 4; cap 1.0 (`harness`) allows 5; cap 0.79 (`moreover`) allows 3; cap 0.35 (`additionally`) allows 1; cap 0.31 (`a wide range of`) allows 1. Remove hits until the count is at or below the allowance; remove the first and the most repetitive hits first, and keep one in a place where the plain word reads badly.
3. Single-hit warnings (`rare in the authors' papers`): rewrite every hit unless the word is part of a proper name or a quoted technique.
4. Re-run the linter after each batch. Do not fix by replacing a word with another word from the same cluster (`critical` for `crucial`); the cluster, not the string, is the tell. If a replacement produces a new report (for example `ensure` replaced by `ensuring` still matches), rewrite the clause instead.
5. Label-colon and question warnings on captions, table cells, run-in headings and questionnaire items can stay. Fix the same patterns in running prose.
6. STRUCT-005 and VOICE-PUNCT-004: fix at most a few; the authors themselves trigger them in about 90% and 70% to 80% of documents.
7. The linter flags only the string and the shape; it cannot see content. After fixing, read the paragraph: each claim has a number or a citation, each result sentence names its condition, and the paragraph ends on a fact.

Where the data are thin. The rule validation used 13 student documents, about 105 advisor and lab documents and 7 LLM drafts, and some shares differ from the validated tells table for the same word (for example `valuable insights`: 0 in the table, 15% of student documents by the rule), so counts depend on the document set (the cause is not stated in the bundle; inferred: different document sets). Both sources agree on direction.

## 8. Pre-submission checklist

Run each item on the full LaTeX source. Tick only when the count or the condition is met.

Vocabulary
- [ ] Zero hits for every word in section 2.1 and every phrase in section 3.1 marked ban (search the backticked forms, including inflections).
- [ ] Zero hits for `ultimately`, `essentially`, `arguably`, `in conclusion`, `aforementioned`, `vital`.
- [ ] `leverage`, `utilize`, `ensure`, `crucial`, `comprehensive`, `furthermore`: 0 each. Use `use`, `make sure`, `important`, `complete`, `also`.
- [ ] `enhance`, `robust`, `novel`, `diverse`, `facilitate`, `encompass`, `paradigm`, `commence`, `additionally`: each under its cap (cap x words / 1,000), preferably 0 for the student.
- [ ] `harness` only as a software term, at most 1.0 per 1k words.
- [ ] No synonym swap inside the over-used cluster (`essential`, `critical`, `key`, `pivotal` for `crucial`).

Shapes
- [ ] No sentence opens with a label and a colon in running prose.
- [ ] No sentence has the result or the paper as subject of highlights, underscores, emphasizes or showcases.
- [ ] No `not just X but Y` and at most one `not only X but also Y` per 20,000 words.
- [ ] At most one trailing participle clause per 5,000 words; none with `highlighting`, `underscoring`, `ensuring`.
- [ ] No `whether it is X, Y or Z` frame; no three-adjective runs.
- [ ] No rhetorical question in running text; questionnaire items kept as questions.
- [ ] No sentence opens with `Importantly`, `Crucially`, `Notably`, `Interestingly`, `Significantly`, `Remarkably`.
- [ ] No claim of `critical role`, `first`, `to the best of our knowledge`, `fills this gap`, `valuable insights`. Student: no `novel`.
- [ ] No exclamation mark, no contraction.
- [ ] No bold or italic inside sentences; run-in headings only where the template calls for them.
- [ ] No bullet list in Introduction, Related Work, Results, Discussion or Conclusion; lists are inline 1) 2) 3), a numbered procedure, or questionnaire items.
- [ ] Em dashes: 0. Spaced en dash asides at about 2-3 per 1k words in a student-first paper, once or twice in an advisor-first paper.
- [ ] Paragraphs end on a fact, a number or a citation, not on a restatement.

Document level
- [ ] Hedges: 8 to 14 per 1k words. Boosters: under 2.5 per 1k. Attitude markers: 0.4 to 2.2 per 1k.
- [ ] `We` opens under 5% of sentences; no two consecutive sentences open with `We`; no `I`; no `we previously showed`; own prior work cited in the third person.
- [ ] Transition words open under 5% of sentences; `therefore` at 0 or 1; `however` used for real contrasts.
- [ ] No numbered RQs, hypotheses list or contribution bullets (unless the venue requires them; then label RQ1, RQ2 and answer them by label). Purpose and contribution in prose.
- [ ] Roadmap sentence, if present, matches the section numbers.
- [ ] `In summary` or `Overall,` at most once per section that needs it; never `In conclusion`.
- [ ] Average sentence near 20 words with some under 11 and some over 34; paragraphs split at the next idea.
- [ ] Introduction states no numeric findings; Abstract and Conclusion carry them (student default; module 05).
- [ ] No slips copied from the sources: duplicated words, wrong figure numbers, three names for one measure, placeholder text.

Hand-off
- [ ] Run ClayValuator (module 11). Errors: 0. Rate-cap warnings: 0. Remaining warnings only on captions, headings, questionnaire items or one or two long sentences.
- [ ] Re-read once for facts: every sentence names a condition, a number or a citation.
