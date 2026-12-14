# Contrastive pairs: a generic draft and the authors' paragraph

Each pair puts a generic draft next to a genuine paragraph by the authors that states the same facts, so that the difference is style alone. There are 24 pairs, three for each section type (abstract, introduction, related work, methodology, results, discussion, limitations, conclusion): 16 by the student, 5 by the advisor and 3 by the advisor's lab.

How the pairs were built:

1. The genuine paragraphs come from the parsed corpus, chosen by section type: the student's first-author papers from 2023 on, the advisor's own papers from 2018 on, and for three pairs a lab paper, so that the pairs spread over more papers. Technical reports, books, theses and run-in label paragraphs were left out, and a related-work paragraph must cite.
2. An agent wrote fact notes for each paragraph (values, citations and claims, none of its wording). A second agent, Haiku or Sonnet without this skill, wrote the generic draft from the notes alone.
3. A script measured both sides: the rule hits of `rules/rules.yaml` and the word habits of module 06 (the counts in parentheses, such as "'that': author 1, generic 6"). An agent then wrote the "What changed" notes, each tied to a module section ("05 §5.2" is module 05, Section 5.2).
4. All 24 generic drafts together score 0.935 for the student, 0.328 for the advisor and 0.693 for the blend on the dev model. A generic draft passes for the student more easily than for the advisor; the blend catches it. The authors' side cannot be scored: the copy guard drops every sentence, since the paragraphs are in the corpus.

How to use them:

- Before restyling a draft written by another model (SKILL.md, "Restyling existing text"), read the pairs for the section type. The notes name what a generic draft does by default: a significance sentence at the end, "Together, these results suggest", participle chains ("finding that"), "we" for every step, no parenthetical glosses.
- In a revision round where the report says "no single feature stands out" (module 11, Section 5), compare the passage with the generic draft of the same section type. If the passage shares its habits, rewrite toward the authors' paragraph.
- Read a pair for its moves and sentence shapes, never for wording: the copy guard ignores a sentence that repeats 7 or more words of a corpus paragraph. Bullets that start "Do not copy" mark slips in the authors' own text (a typo, an em dash, a 60-word sentence).

### CP01 · Abstract · student (C-Jour-2026_fps-500-tomm-26, 2026)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Games and their players drive display technology, and high frame rates promise lower latency and smoother visuals for first-person shooter players. However, it remains an open question how much ultra-high frame rates help performance and quality of experience. To study this, we built a custom first-person shooter that delivers frame rates from 7 to 500 f/s and collects both objective and smoothness measures. In a study with 44 participants, performance rises sharply from 7 f/s upward and then levels off near 90 f/s. Perceived smoothness, however, keeps improving up to 500 f/s. Compared to prior work on frame rate across multiple tasks [cite], our results share trends at low to mid frame rates but also show some differences.

**The authors' paragraph:**

> Computer games – and computer game players – often drive technology improvements, with graphics cards and monitors pushing the limits of display technologies. High frame rates, in particular, promise to provide lower latencies and smoother game visuals to gamers, especially important for competitive first-person shooter (FPS) game players. What is not well-known is to what extent gamers benefit from ultra-high frame rates in terms of player performance and quality of experience. This paper studies the effects of frame rates – especially high frame rates – on FPS game players. We developed a custom FPS game that provides a consistent delivery of frame rates from 7 f/s to 500 f/s, while recording objective (performance) and subjective (smoothness) measures. Analysis of data from a 44-person user study shows player performance (e.g., score and accuracy) improves sharply from 7+ f/s, but levels out after about 90 f/s. However, users’ perception benefits over the full range of frame rates studied, rising sharply from 7+ f/s, and continuing to improve through 500 f/s. In addition, we compare our results with prior work assessing the effects of frame rates across multiple controlled game tasks, finding common trends in the low-to-mid frame rate ranges for most tasks, with a few notable differences.

**What changed:**

- Move order. The authors follow 05 §5.2 and §5.5 (journal abstract): context in two sentences, then the gap as "What is not well-known is to what extent gamers benefit from ultra-high frame rates", then the aim as "This paper studies the effects of frame rates". The generic draft folds the gap into "it remains an open question" and the aim into "To study this, we built", and gives the extension a single closing clause.
- Method and findings are written with nouns as subjects: "We developed a custom FPS game that provides a consistent delivery of frame rates from 7 f/s to 500 f/s" and "Analysis of data from a 44-person user study shows". The generic draft opens the findings with "In a study with 44 participants, performance rises". Copy the "44-person user study" form (06 §2.3).
- Detail sits in parentheses and hedged numbers: "(e.g., score and accuracy)" and "levels out after about 90 f/s". The generic draft has no parenthetical glosses (parentheses: author 4, generic 0; 'e.g.,': author 1, generic 0; 'about': author 1, generic 0). See 06 §7 for the plain-word lexicon.
- The contrast is a full sentence opened with "However, users' perception benefits over the full range", and the paper's extension gets its own sentence ("In addition, we compare our results with prior work ..."). Spaced en dashes mark asides ("Computer games – and computer game players – often drive technology improvements"), the student's habit in 06 §9 (3.9 per 1k).

### CP02 · Abstract · student (T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho, 2024)

**Generic draft** (Haiku, written from the same facts without the skill):

> Fixed time delay makes games fair across players, but it adds latency even when no interaction is taking place. Adaptive time delay addresses this cost by adding latency only during interaction, which keeps fairness while reducing unnecessary delay. We assess the quality of experience of adaptive versus fixed delay. In a study with 38 participants playing a custom first-person shooter, QoE dropped as latency increased. The drop was smaller for adaptive delay than for fixed delay, indicating that players are less affected when delay is applied only when it matters.

**The authors' paragraph:**

> baseline -> proposal -> aim -> result> Latency impacts individual responsiveness and player-versus-player fairness in first-person shooter (FPS) games, degrading the quality of experience (QoE). Time delay applies a fixed latency to players with lower latency to make the game fair, but has the drawback of adding latency regardless of whether players are interacting or not. Adaptive time delay dynamically adds latency only when players interact, improving average responsiveness while preserving fairness. This study assesses QoE for adaptive time delay with latency with a focus on the potential benefits of dynamically adding latency compared to always having a fixed latency for the round. A 38-person user study with a custom FPS game shows degredations to QoE with latency, but less so for adaptive time delay.

**What changed:**

- Move order. The authors run the six-sentence atd sequence of 05 §5.2: problem ("Latency impacts individual responsiveness and player-versus-player fairness"), baseline, its cost ("but has the drawback of adding latency regardless of whether players are interacting or not"), proposal, aim, result. The generic draft drops the opening problem sentence and starts at the baseline.
- Abbreviations are defined at first use in parentheses: "first-person shooter (FPS)" and "quality of experience (QoE)" (parentheses: author 2, generic 0). The generic draft spells out "quality of experience" and never defines the short form.
- The aim sentence has the study as its subject: "This study assesses QoE for adaptive time delay". The generic draft uses "We assess" (we: author 0, generic 1). The result is a noun phrase plus a present-tense verb: "A 38-person user study with a custom FPS game shows degredations to QoE" ('show': author 1, generic 0). The generic draft leads with the participants and adds clauses that the authors skip ('which' clauses: author 0, generic 1; 'that': author 0, generic 1; 'was/were ...ed' passives: author 0, generic 1).
- Do not copy the typo "degredations" or the clumsy "with latency with a focus on". See 06 §11 for the checklist.

### CP03 · Abstract · advisor (C-Jour-2020_delay-motion-tomm, 2020)

**Generic draft** (Haiku, written from the same facts without the skill):

> Delay in real-time networked games hurts both performance, measured as score, and enjoyment, measured as quality of experience (QoE). Prior work has covered commercial games and single actions, but less is known about sustained interaction. In this paper we study moving-target selection with a mouse under realistic motion. We vary how often targets turn and the turn angle, while the game controls target motion and input delay. In a 56-person user study, we found that both selection time and accuracy degrade as delay increases. Turning makes targets effectively slower, which improves both time and accuracy, although the targets become less predictable. To place our findings in context, we compare them with seven other published delay and target-selection studies, and the comparison shows where our results agree with prior work and where they differ. Together, these findings give designers concrete guidance on how target motion interacts with delay. They also provide a basis for predictive models of delay effects in both local and cloud gaming systems, and they help designers choose level layouts and target behavior that remain usable under network delay.

**The authors' paragraph:**

> All real-time computer games, particularly networked computer games, have a delay from when a player starts an action (e.g., clicking the mouse) until the game renders the result (e.g., firing a projectile). This delay can degrade both player performance (e.g., reduced game score) and quality of experience (e.g., the game is less fun). While previous work has studied the effects of delay on commercial games and individual game actions, a more detailed understanding is needed of the effects of delay on moving target selection with realistic target motion, a common scenario in many games. This paper presents an in-depth study of the effects of delay on the fundamental game action of selecting a moving target with a mouse while varying two parameters for the target motion – turn frequency and turn angle. We design and implement a custom game where players select moving targets using a mouse, while the game controls both the target motion and input delay. Analysis of data gathered in a 56-person user study shows both target selection time and accuracy degrade with delay. However, both selection time and accuracy increase with the frequency and angle of changes in the target’s movement, because turning slows targets down even while making them less predictable. We set these results in the context of other studies of delay and target selection by comparing our findings to those in seven other previously published papers that investigated the effects of delay on target selection.

**What changed:**

- Opening. The advisor starts from the mechanism, not the claim: "All real-time computer games ... have a delay from when a player starts an action (e.g., clicking the mouse) until the game renders the result (e.g., firing a projectile)". Two e.g. glosses define the term before any claim is made (e.g.: author 4, generic 0; parentheses: author 4, generic 1). The generic draft opens with the conclusion "Delay ... hurts both performance ... and enjoyment". This definition-first habit is the advisor's (06 §9, "Definition before use").
- Gap and aim: "a more detailed understanding is needed of the effects of delay on moving target selection" then "This paper presents an in-depth study". The generic draft writes "less is known" and "In this paper we study" (we: author 2, generic 4). The advisor keeps "we" for the method sentence in the present tense: "We design and implement a custom game" (06 §9, "Method sentence about authors' design").
- Causal link: "both selection time and accuracy increase with the frequency and angle of changes in the target's movement, because turning slows targets down even while making them less predictable" ('because': author 1, generic 0; 'while': author 4, generic 1; sentence-initial 'However': author 1, generic 0). The generic draft states the result without the "because" clause.
- Ending. The authors end on the comparison with "seven other previously published papers" and stop. The generic draft adds two sentences of significance ("Together, these findings give designers concrete guidance ..."; 'also': author 0, generic 1), which is the pattern 10 §4.12 warns against and 05 §5.5 does not include.
- At 245 words the paragraph is long because each move is one sentence. Do not pad a student abstract to this length (05 §5.1).

### CP04 · Introduction · student (C-Jour-2026_fps-500-tomm-26, 2026)

**Generic draft** (Haiku, written from the same facts without the skill):

> We built a custom first-person shooter, Lead Rush, to study how frame rates up to 500 f/s affect players. Each participant completed about two dozen short rounds played at different frame rates. During each round we logged the shots fired, the shots that hit, and a smoothness rating given by the player. Our goal is to link frame rate to both player performance and quality of experience (QoE) in the same study rather than treating them separately. An earlier version of this analysis appeared at NOSSDAV 2025 [cite]. This paper extends that work with a fuller analysis and a broader comparison across the collected data.

**The authors' paragraph:**

> To study the effects of high frame rates on FPS game players, we designed and implemented a bespoke FPS game – Lead Rush – that focuses on core FPS mechanics while supporting frame rates up to 500 f/s. Participants played Lead Rush for about two dozen short rounds at different frame rates while logging performance metrics (e.g., shots fired, shots hit) and smoothness ratings. This setup enabled analysis of how frame rate affects both player performance and QoE, with an earlier version of this analysis published in the NOSSDAV 2025 workshop CITE.

**What changed:**

- Purpose clause first: "To study the effects of high frame rates on FPS game players, we designed and implemented a bespoke FPS game – Lead Rush – that focuses on core FPS mechanics while supporting frame rates up to 500 f/s." The generic draft puts the verb first ("We built a custom first-person shooter, Lead Rush, to study") and drops the "supporting" clause ('while': author 2, generic 0). The verb pair "designed and implemented" matches 06 §9 ("we designed and executed").
- No goal sentence. The generic draft adds "Our goal is to link frame rate to both player performance and quality of experience" ('our': author 0, generic 1). The authors write "This setup enabled analysis of how frame rate affects both player performance and QoE", with the setup as subject (06 §2.3).
- Detail in a parenthetical, not a second sentence: "logging performance metrics (e.g., shots fired, shots hit) and smoothness ratings" ('e.g.,': author 1, generic 0). The generic draft says "Each participant completed" ('each': author 0, generic 2) and lists the logged items in prose.
- Earlier version. The student discloses it in a trailing passive clause, "with an earlier version of this analysis published in the NOSSDAV 2025 workshop CITE", with the citation last (08 §4.3; 06 §9 "Own earlier work"). The generic draft gives it a sentence and adds "This paper extends that work with a fuller analysis" (05 §6.5). CITE is a placeholder token (08 §7.2).
- STRUCT-005 flags a sentence of 61 words in the authors' paragraph. Do not copy that length; split it at "while" and keep sentences under 48 words (06 §1: the later papers win).

### CP05 · Introduction · student (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Latency differences between players in a multiplayer first-person shooter create unfairness. Consider two clients, one farther from the server than the other, as in Figure 2. The server relays player positions, so the farther client sees its opponent later than the nearer client does. If both players shoot on sight, the lower-latency player's shot registers first. The victim then receives an eliminated message, even though both reacted as soon as they saw the opponent. Low latency wins, and it wins unfairly, since the outcome depends on network distance rather than skill.

**The authors' paragraph:**

> In a multiplayer FPS, differences in latency between players can lead to unfair advantages. Figure 2 illustrates two players connected to a server, with Client A positioned farther from the server than Client B The server sends each client the other’s position, but Client A receives the information later than Client B due to higher latency. Both players attempt to shoot each other upon seeing their opponent’s avatar, but Client B’s shot is a confirmed hit first because of its lower latency, causing Client A to get an eliminated message. This latency discrepancy impacts fairness by favoring players with lower latency.

**What changed:**

- Opening. The authors begin with the claim plus a hedge: "In a multiplayer FPS, differences in latency between players can lead to unfair advantages" ('can': author 1, generic 0). The generic draft asserts "Latency differences ... create unfairness". The student writes FPS for the genre (06 §9: 6.7 per 1k).
- The figure is the subject: "Figure 2 illustrates two players connected to a server". The generic draft uses an imperative and a trailing reference, "Consider two clients ..., as in Figure 2". Make the figure the subject (06 §8.2; FIG-REF-002 forbids "as shown in").
- Causes use "because" and "due to": "due to higher latency", "because of its lower latency" ('because': author 1, generic 0; ', so' joining two clauses: author 0, generic 1; 'since' (reason): author 0, generic 1). The student's "since" rate is 0.15 per 1k (06 §9), and the generic draft ends on "since the outcome depends on network distance".
- Closing sentence. The authors end flat: "This latency discrepancy impacts fairness by favoring players with lower latency". The generic draft ends on a flourish, "Low latency wins, and it wins unfairly" ('it': author 0, generic 1). Keep the register plain (06 §2.7).
- Do not copy the missing full stop after "Client B" in the authors' text. The walk-through ("each client", 'each': author 2, generic 0) uses client labels A and B, not "one ... the other".

### CP06 · Introduction · advisor (C-Jour-2020_delay-motion-tomm, 2020)

**Generic draft** (Haiku, written from the same facts without the skill):

> Online games are highly sensitive to network delay, and players and developers have built several ways to live with it. Existing delay-compensation methods include system-level packet priorities [5, 20], as well as algorithms such as dead reckoning, sticky targets, and aim dragging [5, 20]. Design tricks, such as deferred avatar response and geometric scaling, can also hide perceived delay [5, 20]. However, most of these methods do not work for local delay, and not all of them work for cloud games. To choose level layouts and target motion well, designers need to understand how delay changes player actions. Without that understanding, tuning is left to intuition and developers have little basis for choosing a mitigation. The same understanding would help build delay-mitigation techniques for both local and cloud systems, and it would support predictive models of how delay affects play.

**The authors' paragraph:**

> There are established methods to compensate for network delays in traditional online games [5, 20], such as system-level treatments (e.g., network packet priorities), delay compensation algorithms (e.g., dead reckoning, sticky targets, aim dragging) and even game designs that can mitigate perceived delay (e.g., deferred avatar response, geometric scaling). However, most of these techniques are not effective for local delays nor can all of them be used for cloud-based games. A detailed understanding of how delay affects player actions in games is needed in order to: (1) provide a better understanding for game developers who need to design levels and choose target motion parameters to account for delay, (2) provide insights that will aid in developing and deploying delay-mitigation techniques for local systems and cloud-based games, and (3) construct or improve models of the effects of delay on player actions useful for game designers.

**What changed:**

- One long enumerated sentence. The advisor ends the paragraph with "(1) ..., (2) ..., and (3) ..." as a numbered need statement that doubles as goals (05 §6.5, advisor variants). The generic draft spreads the same content over four sentences with no numbering. STRUCT-005 flags the authors' sentence at 76 words: do not copy that length. The student's form numbers stakeholders inline in a shorter sentence.
- Examples go in parentheses: "(e.g., network packet priorities)", "(e.g., dead reckoning, sticky targets, aim dragging)" ('e.g.,': author 3, generic 0; parentheses: author 3, generic 0). The generic draft uses "such as ..., and ..." lists and repeats "[5, 20]" three times. The authors cite once, after the first clause (08 §6.3).
- Negation: "not effective for local delays nor can all of them be used for cloud-based games". The generic draft writes "do not work" ("does not", "do not", "did not": author 0, generic 1). The advisor's passive-heavy register ('was/were ...ed' passives: author 3, generic 0; "in order to": author 1, generic 0; 'there is', 'there are': author 1, generic 0) is typical of the advisor (06 §9, more subordinators and transitions). A student paper should use fewer of these.
- The authors do not add the generic draft's extra step about "tuning is left to intuition". The sentence ends on what the understanding would give each reader. Keep to the gap and its stakeholders (05 §6.2, IN4).

### CP07 · Related work · student (C-Jour-2026_fps-500-tomm-26, 2026)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Denes et al. [cite] built a model that sets refresh rate and resolution based on motion speed, testing rates from 50 to 165 f/s. Their results show that adaptive refresh looked smoother than fixed refresh rates, especially for fast motion. This work is relevant to G-Sync monitors, which vary refresh rate to match content, and to the display limits of VR and AR systems, where rendering and bandwidth budgets are tight.

**The authors' paragraph:**

> Denes et al CITE developed a model to optimize motion quality by adjusting monitor refresh rates and resolutions based on motion speed. Their experiments, ranging from 50 f/s to 165 f/s, showed that adaptive refresh rates provided smoother visuals than fixed rates, especially for fast-moving content. The study highlighted that balancing refresh rate and resolution improved performance, with practical applications for G-Sync monitors and VR/AR headsets for better visual quality with hardware limits.

**What changed:**

- Verb pair and tense. The authors open with a method verb, "Denes et al CITE developed a model to optimize motion quality", then a finding verb, "Their experiments ... showed that" (08 §3.4). Both are past tense. The generic draft mixes "built" with "show" and "looked" (08 §3.5: one tense per study).
- The model is described by its purpose and its inputs: "by adjusting monitor refresh rates and resolutions based on motion speed". The generic draft compresses this to "sets refresh rate and resolution".
- The frame-rate range is an appositive with the unit on both ends: "ranging from 50 f/s to 165 f/s". The generic draft writes "from 50 to 165 f/s" (06 §6).
- Relevance tie-in as the last sentence, in the authors' verb: "The study highlighted that balancing refresh rate and resolution improved performance, with practical applications for G-Sync monitors and VR/AR headsets" (08 §3.7; "highlighted" is permitted by 08 §3.4). The generic draft uses a "which" clause to explain G-Sync ('which' clauses: author 0, generic 1).
- "CITE" without brackets is the placeholder (08 §7.2); the generic draft wrote "[cite]". Do not copy the missing full stop after "et al".

### CP08 · Related work · student (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-, 2025)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Spjut et al. [13] studied how latency and refresh rate affect first-person shooter performance with skilled esports players. Lower latency significantly sped up task times for both 1-hit clicking and tracking tasks. Refresh rates from 120 to 360 f/s also helped, with a larger benefit for tracking than for single-click tasks. The authors conclude that the main benefit of high refresh rates is reduced latency, which matters most in competitive play.

**The authors' paragraph:**

> Spjut et al. [13] studied the effects of latency and display refresh rates on FPS performance using skilled esports athletes. They found that lower latency significantly improved task times for both single-click (“1-hit”) and tracking tasks. While higher refresh rates (120 f/s to 360 f/s) helped, their impact was greater for tracking tasks requiring sustained aim and less critical for single-click actions. The main benefit of higher refresh rates is their ability to reduce latency, which is important in competitive gaming.

**What changed:**

- Studied/found pair. "Spjut et al. [13] studied the effects of latency and display refresh rates ... They found that lower latency significantly improved task times" (08 §3.1, §3.4). The generic draft drops the authors as subject in its second sentence ("Lower latency significantly sped up task times").
- Terms are glossed in quotes and parentheses: "single-click ("1-hit") and tracking tasks", "(120 f/s to 360 f/s)" (parentheses: author 2, generic 0). The generic draft writes "1-hit clicking" and "from 120 to 360 f/s". The unit is repeated on both ends (06 §6).
- Counter-finding with while: "While higher refresh rates (120 f/s to 360 f/s) helped, their impact was greater for tracking tasks" ('while': author 1, generic 0; 'also': author 0, generic 1). The generic draft uses "also helped, with a larger benefit" (08 §3.4: "While {A}, {B}").
- Tie-in. The last sentence is a plain present-tense statement of the point: "The main benefit of higher refresh rates is their ability to reduce latency, which is important in competitive gaming". The generic draft attributes it with "The authors conclude" (08 §3.7).

### CP09 · Related work · advisor's lab (C-Conf-2021_selection-model, 2021)

**Generic draft** (Haiku, written from the same facts without the skill):

> Several studies have measured how delay affects interaction with moving targets. Raaen and Eg [22] had participants set delay themselves with a button and dial interface, and found that people perceive delay at around 66 ms. Long and Gutwin [15] examined how delay affects the interception of moving targets, finding that fast targets are hurt by as little as 50 ms, while slow targets tolerate up to 150 ms. Pavloyvych and Stuerzlinger [21] and Pavloyvych and Gutwin [20] studied tracking of targets moving along Lissajous curves. They found that tracking errors rise quickly above 110 ms, and that error scales roughly linearly with target velocity. Long and Gutwin [16] later looked at selection time for moving targets of different sizes, and showed that higher speed worsens the effects of delay. Together, these results suggest that target speed is a central factor in how delay degrades performance.

**The authors' paragraph:**

> Raaen and Eg [22] conducted experiments with a simple button and dial interface, letting users adjust delay based on their perceptions. They found users are capable of perceiving even low amounts of delay (around 66 milliseconds). Long and Gutwin [15] studied the effects of delay on intercepting a moving target. They found target speed directly affects the impact of delay, with fast targets affected by delays as low as 50 ms, but slower targets resilient to delays as high as 150 ms. Pavloyvych and Stuerzlinger [21] and Pavloyvych and Gutwin [20] studied target tracking for objects moving along Lissajous curves (smooth curves, with varying turns within the curve). They found tracking errors increase quickly for delays over 110 ms, but the effects of target velocity on errors is close to linear. Long and Gutwin [16] measured selection time for different sized moving targets. They found that the effects of delay are exacerbated by fast target speeds.

**What changed:**

- Shape. This is a catalog paragraph of studied/found pairs, with no topic sentence and no closing synthesis (08 §2.4). The generic draft opens with "Several studies have measured how delay affects interaction" and closes with "Together, these results suggest that target speed is a central factor" ('suggest': author 0, generic 1). Measurement papers of the advisor and the lab often have no signpost (08 §1.5).
- Each study uses the same two-sentence unit: "Long and Gutwin [15] studied the effects of delay on intercepting a moving target. They found ..." (08 §3.4). The generic draft joins them with participles ("finding that", "showed that"). The authors mostly drop "that" after "found" ('that': author 1, generic 6).
- Glosses go in parentheses: "(smooth curves, with varying turns within the curve)" and "(around 66 milliseconds)" (parentheses: author 2, generic 0). Do not copy the mixed units: "66 milliseconds" beside "50 ms", "110 ms". Use ms throughout (06 §9, "Time units in prose").
- Tense. This 2021 lab paragraph reports in the past tense ("conducted", "found"), while 08 §3.5 finds the advisor's own related work mostly in the present tense (5 of 5 sections). Both tenses occur in the authors' related work; keep one tense in the paragraph.
- STRUCT-005 flags a sentence at 56 words in the authors' paragraph. Do not copy that length.

### CP10 · Methodology · student (C-Jour-2026_fps-500-tomm-26, 2026)

**Generic draft** (Haiku, written from the same facts without the skill):

> Lead Rush runs on Unity, which processes each frame in a fixed order. First it handles input, then game logic such as Navmesh enemy AI, orbs, collisions, and scoring. Next it updates animation and weapon effects, and finally it renders the frame. We disabled VSync so that each frame is presented as soon as it is ready. Because Lead Rush renders well above the 500 Hz ceiling of our monitor, no visible tearing appears under the conditions of this study. We limit this claim to our setup. Tearing could still occur on displays or with settings that differ from the ones we tested, so the result should not be read as a general statement about tearing at high frame rates.

**The authors' paragraph:**

> Scene elements are updated each frame in Unity’s standard order: input is polled, game logic (enemy AI navigation via Navmesh, orb movement, collision checks, and scoring) executes, animations and procedural weapon effects (recoil, sway) are applied, and the frame is rendered and presented to the display. VSync is disabled, so frames are presented to the display as soon as they are rendered avoiding additional wait time for the next display refresh interval. Because Lead Rush runs well-above the monitor’s 500 Hz refresh ceiling at all tested frame rates up to 500 f/s, disabling VSync does not produce visible tearing within the conditions of our study.

**What changed:**

- Passive description of the engine. "Scene elements are updated each frame in Unity's standard order: input is polled, game logic (...) executes, ..." ('was/were ...ed' passives: author 7, generic 1; colons: author 1, generic 0; 'it': author 0, generic 4). The generic draft narrates "First it handles input, then ... Next it updates ... finally it renders", with "we" three times ('we': author 0, generic 3). See 06 §2.3 and 05 §8.3.
- Detail in parentheses, not "such as": "(enemy AI navigation via Navmesh, orb movement, collision checks, and scoring)" and "(recoil, sway)" (parentheses: author 2, generic 0; 'such as': author 0, generic 1).
- The authors name the benefit of the setting in one clause: "so frames are presented to the display as soon as they are rendered avoiding additional wait time". The generic draft writes "We disabled VSync so that each frame is presented".
- Scope. The claim carries its limit in one phrase: "disabling VSync does not produce visible tearing within the conditions of our study". The generic draft repeats the limit in three sentences, "We limit this claim to our setup", "Tearing could still occur", and "should not be read as a general statement" ('may', 'might', 'could': author 0, generic 1; 'does not': author 1, generic 0). One bound per claim is the rule (06 §8.4, rule 2).
- The authors' "well-above" hyphen and the missing comma before "avoiding" are slips. Do not copy them.

### CP11 · Methodology · student (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Study 1 used Zombiefield, a single-player first-person shooter built in Unreal Engine 5 and extended to support adaptive time delay. The goal is to survive endless waves of zombies. The avatar has 100 health, and zombies that get close deal damage rapidly. When the player dies, the player respawns and the zombies reset. Since the game is single player, latency encounters use special "network" zombies that are faster and stronger and have more health than the regular ones.

**The authors' paragraph:**

> Study 1 used a custom game Zombiefield – a single player FPS game developed with Unreal Engine 5 – extended to study adaptive time delay. The goal of Zombiefield was to survive unending waves of zombies, eliminating as many as possible. The player’s avatar had 100 health and took rapid damage by close zombies. When the avatar health reached zero, it respawned to its original location, and the zombies also reset. Since Zombiefield was single player, interaction-like encounters triggered adaptive time delay were done by a special type of “network” zombie that were faster and stronger than standard zombies and had more health.

**What changed:**

- Tense. The authors write the whole description in the past: "The player's avatar had 100 health and took rapid damage", "it respawned", "the zombies also reset". The generic draft is in the present ("has", "deal", "respawns") after "Study 1 used" (06 §2.4; 'it': author 1, generic 0; 'also': author 1, generic 0).
- Opening. "Study 1 used a custom game Zombiefield – a single player FPS game developed with Unreal Engine 5 – extended to study adaptive time delay." The appositive sits between spaced en dashes (06 §9: 3.9 per 1k). The generic draft uses commas and writes "extended to support".
- The goal sentence repeats the game name: "The goal of Zombiefield was to survive unending waves of zombies, eliminating as many as possible". The generic draft writes "The goal is to survive". Repetition over synonyms, 06 §7.4.
- Passive for the special encounters: "encounters ... were done by a special type of 'network' zombie". The generic draft is active ("use special 'network' zombies"). Do not copy the agreement slip "zombie that were faster" or the clumsy "were done by".
- This is a weak pair for style: the two paragraphs are near-equal in content and structure (05 §8.3 game description). The tense and the en dash are the main lessons.

### CP12 · Methodology · advisor (C-Conf-2019_delay-motion, 2019)

**Generic draft** (Sonnet, written from the same facts without the skill):

> To avoid the monotony common in behavioral studies, we framed the target selection task as a simple game. Our custom game, Juke! (Figure 1), studies one action, target selection, with controlled delay and target motion. Unlike earlier work [cite section 2.4], targets in Juke! use force-based physics, so they accelerate, and they make sharp turns (a jink). Players move a mouse cursor to hit a red ball, trying to do so quickly and accurately within short rounds. Round progress is shown in the top-left corner of the screen.

**The authors' paragraph:**

> In order to avoid the monotony that often occurs during behavioral experiments, we designed the target selection task as a simple game. Our custom game is called Juke!, depicted in Figure 1. Juke! allows study of a single user action, target selection, with controlled amounts of delay and controlled motion parameters for the target. Unlike previous studies (see Section 2.4), Juke! uses complicated target motion common to many games, where target movement is governed by force-based physics (e.g., acceleration) and targets turn (jink) sharply. In Juke!, the user proceeds through a series of short rounds, where in each round the player moves the mouse cursor (a blue ‘+’) and attempts to select the target (a red ball) as quickly and accurately as possible. The progress to game completion through the rounds is displayed in the top left corner.

**What changed:**

- Opener. "In order to avoid the monotony that often occurs during behavioral experiments, we designed the target selection task as a simple game" ('in order to': author 1, generic 0; 'that': author 1, generic 0). The generic draft writes "To avoid the monotony common in behavioral studies". The advisor's "in order to" is a habit, not a student target (06 §9).
- The game is named in its own sentence and the figure is a participle: "Our custom game is called Juke!, depicted in Figure 1" ('depict': author 1, generic 0; 'show': author 0, generic 1). The advisor then gives the game as the subject: "Juke! allows study of a single user action". See 06 §9 on the advisor's "users" (not "players"); the authors mix "user" and "player" in this paragraph.
- Glosses in parentheses: "(e.g., acceleration)", "(jink)", "(a blue '+')", "(a red ball)", "(see Section 2.4)" (parentheses: author 5, generic 2; 'e.g.,': author 1, generic 0). The generic draft uses the placeholder "[cite section 2.4]" for the internal pointer. The authors write "each round" ('each': author 1, generic 0).
- Rule hits. VOICE-PUNCT-002 fires four times on "Juke!" in the authors' paragraph and twice in the generic draft. The game's name carries the exclamation mark. Do not add an exclamation mark anywhere else (06 §5.2, rule 12), and expect the linter to flag a game name that carries one.
- Passives ('was/were ...ed' passives: author 3, generic 0): "is displayed", "is governed". This is the advisor's method register; a student writes the same facts in the same passive.

### CP13 · Results · student (C-Jour-2026_fps-500-tomm-26, 2026)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Mouse movement shows a slight upward trend from 90 to 500 f/s, as Figure 8 shows. The trend is nearly linear across frame times from 2 ms to 143 ms, so player behavior is not saturated at 90 f/s. This differs from score in Figure 6, which saturates earlier than behavior does. To check whether sensor noise could explain the trend, we left a mouse still and recorded it at 500 f/s. It read all zeros, so noise does not account for the increase in mouse movement at higher frame rates.

**The authors' paragraph:**

> From the graph on the right of Figure 8, there is a slight upward trend in mouse movements even as frame rates go from 90 f/s to 500 f/s (corresponding to a slight decrease on the left edge of the graph on the right), suggesting the higher frame rates incentivizes more mouse movements. In addition, the trendline in the graph on the right shows a nearly linear relationship across the full range of frame times – 2 ms to 143 ms – suggesting player behaviors (actions) have not saturated at lower frame rates (e.g., 90 f/s) even if performance may have (e.g., score in Figure 6). Note, while there could have been an increase in mouse movement values recorded due to mechanical “noise” in readings from the mouse (i.e., small variations in readings even if the mouse does not move) that accumulate more at higher frame rates, this was not the case here – repeated readings of a still mouse at 500 f/s found all readings to be zero.

**What changed:**

- Reading the graph. "From the graph on the right of Figure 8, there is a slight upward trend in mouse movements even as frame rates go from 90 f/s to 500 f/s" ('there is', 'there are': author 1, generic 0). This is slot 4 of 06 §8.2 ("From Figure N, ..."), with a read-by-shape sentence and no y-values (03 §5.2). The generic draft puts the figure at the end ("as Figure 8 shows").
- Inference as participle: "suggesting the higher frame rates incentivizes more mouse movements" and "suggesting player behaviors (actions) have not saturated". The generic draft states "so player behavior is not saturated at 90 f/s" (', so' joining two clauses: author 0, generic 2). See 06 §8.4 (moderate hedge) and 03 §6.4.
- Concession and control: "Note, while there could have been an increase ... this was not the case here – repeated readings of a still mouse at 500 f/s found all readings to be zero". Readings are the subject ('we': author 0, generic 1; 'it': author 0, generic 2). The generic draft writes "we left a mouse still ... It read all zeros".
- Glosses: "(i.e., small variations in readings even if the mouse does not move)", "(e.g., 90 f/s)", "(e.g., score in Figure 6)" (parentheses: author 5, generic 0; 'i.e.,': author 1, generic 0; 'e.g.,': author 2, generic 0).
- STRUCT-005 flags three sentences at 55, 50 and 62 words in the authors' paragraph. Do not copy these lengths; split at each "suggesting" and at "this was not the case here" (06 §1: the later papers win).

### CP14 · Results · advisor (C-Jour-2018_delay-action-thumbstick, 2018)

**Generic draft** (Haiku, written from the same facts without the skill):

> Several regression models can fit the data, so we compare them using R2, the share of variation in the outcome that a model explains. However, choosing the model with the maximum R2 can lead to overfitting, since adding terms always raises R2, even when those terms capture noise rather than real structure. Adjusted R2 addresses this by penalizing extra predictors, so it rises only when a new term improves the model beyond what chance would produce. Our goal is a parsimonious model, one that gives the desired prediction with as few terms as possible. We therefore report adjusted R2 alongside the raw values, and prefer the simplest model whose adjusted R2 is near the best. This keeps the model interpretable and reduces the risk that the fitted terms reflect the particular sample rather than the underlying effect.

**The authors' paragraph:**

> There are many possible models that fit our experimental data. In order to compare different regression models, the coefficient of determination (R2) can be used as a measure of how well observed outcomes are replicated by the model based on the proportion of total variation of outcomes explained by the model. In doing such a comparison, it might be tempting to choose the model with the maximum R2, but this can over-fit the model to the data (i.e., the R2 value can be increased by adding more terms). However, the adjusted R2 modifies the R2 based on the number of predictors in the model, increasing if the new term improves the model more than would be expected by chance and decreasing it otherwise. Overall, we want a parsimonious model—one that provides the desired prediction with as few terms as possible.

**What changed:**

- Opening and definition. "There are many possible models that fit our experimental data. In order to compare different regression models, the coefficient of determination (R2) can be used as a measure ..." ('there is', 'there are': author 1, generic 0; 'in order to': author 1, generic 0; parentheses: author 2, generic 0; ', so' joining two clauses: author 0, generic 2). The generic draft opens "so we compare them using R2". The advisor defines the statistic before using it, in a separate sentence (06 §9, "Definition before use").
- Passive and hedge: "can be used", "it might be tempting to choose the model with the maximum R2" ('was/were ...ed' passives: author 4, generic 0; 'may', 'might', 'could': author 1, generic 0). The generic draft states "choosing the model with the maximum R2 can lead to overfitting, since adding terms always raises R2" ('since': author 0, generic 1).
- Gloss: "(i.e., the R2 value can be increased by adding more terms)" ('i.e.,': author 1, generic 0). A parenthetical, not a sentence.
- Closing. The authors close on the goal, "Overall, we want a parsimonious model", then an em dash (no spaces) and "one that provides the desired prediction with as few terms as possible". The em dash fires VOICE-PUNCT-001 in the authors' paragraph: do not copy it; use a comma, a colon or a second sentence (06 §5; 10 §4.10). The generic draft adds "We therefore report adjusted R2 alongside the raw values" and an implication sentence ('thus', 'hence', 'therefore': author 0, generic 1), which the advisor does not.
- "Overall," opens the last sentence, a closer that 10 §5.4 limits. The student form drops it and starts with "We want".

### CP15 · Results · student (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte, 2026)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Accuracy is less sensitive than score to the frametime spike configurations, as Figure 9 shows. The trend is small and mostly non-overlapping, and it slopes downward, with modest changes. Accuracy falls from 48% at 0 ms to 44% at 675 ms (paired t(20)=3.02, p=.0068, dz=-0.66). Players likely slow their mouse movement to keep accuracy up. Mouse movement drops from 59.3 to 53.8 deg/s (t(20)=4.04, p=.00064, dz=-0.88), which remains significant after Bonferroni correction (p=.0057).

**The authors' paragraph:**

> Overall, accuracy is less sensitive to configurations than score. In Figure 9, there is a small downward trend in accuracy as spike magnitude increases, but the changes are modest and the error bars overlap for most conditions. This suggests that while large frametime spikes can slightly reduce hit rate, players are still able to aim about as accurately, even with frametime spikes. Overall accuracy decreases from 48% at 0 ms to 44% at 675 ms, statistically significant for paired t-test, t(20) = 3.02, p = .0068, with a medium effect size (𝑑𝑧= −0.66). One possible explanation for this is that players tend to reduce their mouse speed to maintain accuracy, meaning that when frametime spikes were thrown, players slow down mouse movements to gain a steadier hand. Analysis confirms total mouse movement decreases from 59.3 degrees/s for 0 ms to 53.8 degrees/s for 675 ms, t(20) = 4.04, 𝑝= .00064, 𝑑𝑧= −0.88, and remains significant with a Bonferroni correction (𝑝= .0057).

**What changed:**

- Rule hits. The authors' paragraph trips NUM-STAT-001 three times ("p = .0068", "p= .00064", "p= .0057": no leading zero, mixed spacing) and NUM-YVAL-001 twice ("from 48% at 0 ms to 44% at 675 ms"; "from 59.3 degrees/s for 0 ms to 53.8 degrees/s for 675 ms"). Do not copy these forms. Write "p = 0.007" (03 §4.2, §6.7: "Mixed p forms in one paper") and read the trend in words with the condition levels named (03 §5.2). The generic draft makes the same slips (NUM-STAT-001 three times, NUM-YVAL-001 once).
- Reading of the figure. "In Figure 9, there is a small downward trend in accuracy as spike magnitude increases, but the changes are modest and the error bars overlap for most conditions" ('there is', 'there are': author 1, generic 0). The generic draft says "mostly non-overlapping", which reverses the reading of the bars. See 06 §8.2 slots 4 and 5.
- Hedge. "This suggests that while large frametime spikes can slightly reduce hit rate, players are still able to aim about as accurately" and "One possible explanation for this is that players tend to reduce their mouse speed" ('suggest': author 1, generic 0; 'that': author 3, generic 0; 'while': author 1, generic 0; 'can': author 1, generic 0; 'about': author 1, generic 0). The generic draft has a single "likely". See 06 §8.4 ("Explanation" form).
- Effect size and correction. "with a medium effect size (dz = −0.66)" and "remains significant with a Bonferroni correction" are kept for the headline test only (06 §9, "Effect sizes"; 03 §4.4). The take-away words ("medium", "slightly") sit next to the statistic. Numbers in the running text: author 15, generic 13.
- The authors write "'This' without a noun" once ("One possible explanation for this"; 1 vs 0); name the noun. The mixed tense in "when frametime spikes were thrown, players slow down" is a slip; do not copy it.

### CP16 · Discussion · student (C-Conf-2025_frame-stutter-qomex-25, 2025)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Frametime spikes during targeting hurt accuracy, score and QoE, and the harm grew as the spike size increased. In contrast, spikes during reloads or fast mouse moves hurt QoE but barely changed performance. Players notice stutter wherever it occurs, but spikes during non-critical actions reduce perceived smoothness less than spikes during targeting. Thus, the timing of a spike matters, not only its size, for both performance and perception. Game developers and network designers should therefore consider what the player is doing when a spike lands, rather than treating all spikes alike.

**The authors' paragraph:**

> Frametime spikes during high-impact events, such as targeting, affect both performance and player experience. Spikes while targeting had the strongest impact, lowering accuracy, score, and QoE as magnitude increased. In contrast, spikes during reloads or rapid mouse movement affected QoE but had little impact on performance. This suggests that while players noticed the visual stutters no matter when they occur, they matter less when they do not interfere with the primary task of targeting. Together, these results confirm that the impact of frametime spikes depends upon when they occur, with spikes that happen during critical actions (e.g., targeting) impacting performance and QoE much more than spikes during other actions (e.g., reload). This may be expected for player performance, but our results also demonstrate this holds for player perception of visual smoothness – i.e., players do not notice as much degradation to visual smoothness for the same-sized spike during a non-critical action versus a critical action.

**What changed:**

- Move order. The authors state the result in words (DI1), then give a reason with "This suggests that ..." (DI2), then close with a qualified claim (05 §10.2). The generic draft ends on a recommendation for "Game developers and network designers" (DI5), which the authors keep for a separate paragraph (05 §10.2: three paragraphs).
- Hedge. "This suggests that while players noticed the visual stutters no matter when they occur, they matter less" ('suggest': author 1, generic 0; 'while': author 2, generic 0; 'that': author 3, generic 0). The generic draft states "Players notice stutter wherever it occurs" as fact ('it': author 0, generic 1). See 06 §8.4.
- Connective. "Together, these results confirm that the impact of frametime spikes depends upon when they occur". The generic draft opens its closing with "Thus, the timing of a spike matters" ('thus', 'hence', 'therefore': author 0, generic 2). Prefer "Together," to "Thus," (06 §4.2).
- Examples go in parentheses: "(e.g., targeting)", "(e.g., reload)", and a gloss with "i.e.," ('e.g.,': author 2, generic 0; 'i.e.,': author 1, generic 0; parentheses: author 2, generic 0). The authors also set a qualification, "This may be expected for player performance, but our results also demonstrate this holds for player perception" ('may', 'might', 'could': author 1, generic 0; 'our': author 1, generic 0), which is move DI4.
- Spaced en dash before "i.e.," is the student's form (06 §9). Name the noun after "This" ('This' without a noun: author 1, generic 0).

### CP17 · Discussion · student (C-Conf-2025_fps-500-25, 2025)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Our study covers frame rates from 7 to 500 f/s in a first-person shooter. Performance rises with frame rate at low rates and then flattens. Score and accuracy show no clear gain above 90 f/s. This is likely due to diminishing returns from the reduced latency at ultra-high rates. In contrast, player-perceived smoothness keeps a slight upward trend up to 500 f/s. High frame rates may thus matter more for how the game feels than for how well players perform.

**The authors' paragraph:**

> Our study results for a FPS game played over a wide range of frame rates (7 f/s to 500 f/s) show that increasing frame rates does help player performance up to a point – specifically, performance at low frame rates can be markedly improved by increasing the frame rate. On the other hand, increasing frame rates above 90 f/s does not noticeably improve player score nor accuracy. This is likely because there are diminishing returns to performance with the reduced latency afforded by ultra-high frame rate displays. However, even with the lack of benefit to performance, frame rates higher than 90 f/s do seem to improve player experience, with our data showing a slight upward trend in player perception of smoothness in the game all the way to 500 f/s.

**What changed:**

- The opening sentence holds the finding, with the study scope in parentheses: "Our study results for a FPS game played over a wide range of frame rates (7 f/s to 500 f/s) show that increasing frame rates does help player performance up to a point". The generic draft starts with scope only ("Our study covers frame rates from 7 to 500 f/s"). See 05 §10.2 (DI1) and 06 §6.2.
- Contrast opens with "On the other hand, increasing frame rates above 90 f/s does not noticeably improve player score nor accuracy" ('does not': author 1, generic 0). The generic draft writes "Score and accuracy show no clear gain above 90 f/s".
- Reason. "This is likely because there are diminishing returns to performance" ('because': author 1, generic 0; 'there is', 'there are': author 1, generic 0). The generic draft writes "This is likely due to" and then adds "thus" ('thus', 'hence', 'therefore': author 0, generic 1). One hedge ("likely") per clause (06 §8.4, rule 2).
- The closing move is a contrast with its own evidence: "However, even with the lack of benefit to performance, frame rates higher than 90 f/s do seem to improve player experience, with our data showing a slight upward trend" (sentence-initial 'However': author 1, generic 0; 'can': author 1, generic 0 earlier in the paragraph). The generic draft closes with a generalizing "High frame rates may thus matter more for how the game feels" ('may', 'might', 'could': author 0, generic 1). The authors stay on the data (05 §10.2, DI3).
- STRUCT-005 flags a 50-word sentence in the authors' paragraph; the first sentence is long as well. Do not copy these lengths. The agreement slip "frame rates does" is also not to be copied.

### CP18 · Discussion · advisor's lab (C-Conf-2026_tcp-hystartpp-netdev-26, 2026)

**Generic draft** (Haiku, written from the same facts without the skill):

> We propose delivery behavior, meaning the number of bytes delivered, as an additional exit signal for TCP slow start. The idea is simple. If the congestion window (cwnd) keeps growing but delivered bytes barely rise over RTT-scale windows, the path is likely near its available bandwidth, and the sender should stop doubling. This signal is especially useful on wireless and satellite links, where transient RTT spikes would otherwise force an unnecessary exit from slow start. We see two ways to use it. A conservative variant uses delivered-byte growth only to confirm RTT signals before the sender exits slow start or enters CSS. An aggressive variant makes delivery behavior the main exit signal, while RTT, loss, and ECN serve as safety checks. The conservative variant is lower risk and easier to deploy, while the aggressive variant could converge faster but needs more careful testing across paths before it is trusted in practice.

**The authors' paragraph:**

> A more fundamental direction change is to use delivery behavior as an additional slow start exit signal. During slow start, each congestion window increase should produce a corresponding increase in delivered bytes while the sender is still below the available bandwidth. If the congestion window continues to grow but delivered bytes increase only marginally over successive RTT-scale observation windows, the path is likely at its available bandwidth, and additional growth is more likely to build queues than improve throughput. This type of signal is attractive for wireless and satellite networks because transient RTT increases would not necessarily force a slow start exit if delivered bytes continue to increase. Delivery behavior could be incorporated in several ways. A conservative design could use delivered-byte growth to confirm delay-based signals, entering CSS or exiting slow start only when an RTT increase is accompanied by weak delivery growth. A more aggressive design could use delivery behavior as the primary slow start exit signal and retain RTT, loss, and ECN as safety signals.

**What changed:**

- No first person. The authors write "A more fundamental direction change is to use delivery behavior as an additional slow start exit signal" and "A conservative design could use ...". The generic draft writes "We propose" and "We see two ways" ('we': author 0, generic 2). A lab discussion that proposes a direction is impersonal; lab papers count toward the advisor's profile. See 10 §5.2 and 06 §9 (the advisor's "We" is in method sentences).
- Terms repeated in full. The authors write "congestion window" each time ('parentheses': author 0, generic 1); the generic draft introduces "(cwnd)" and uses the short form. See 06 §7.4 (repetition over synonyms).
- Reasoning chain. "each congestion window increase should produce a corresponding increase in delivered bytes while the sender is still below the available bandwidth ... and additional growth is more likely to build queues than improve throughput" ('each': author 1, generic 0; 'because': author 1, generic 0). The generic draft gives only the conclusion "the sender should stop doubling".
- Modals. "Delivery behavior could be incorporated in several ways", "A conservative design could ...", "A more aggressive design could ..." ('may', 'might', 'could': author 3, generic 1). The authors keep to could for options (06 §8.4). The authors leave the two designs as options with no ranking, where the generic draft ends on "lower risk and easier to deploy, while the aggressive variant could converge faster but needs more careful testing", a comparison the authors do not make.
- This is a weak example for a user-study writer: the paragraph proposes a networking mechanism, not a study finding (05 §10.4 gives the advisor's other Discussion forms).

### CP19 · Limitations · student (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc, 2026)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Last Stand and Color Clash paired players of unequal skill. These skill gaps confound the objective scores and add apparent unfairness beyond that caused by latency. Matching players by skill is hard in practice, and just as hard in user studies. In addition, the participant pool across all three studies skewed young and male, which limits how well our results generalize to other players.

**The authors' paragraph:**

> In our Last Stand and Color Clash studies, some pairs of participants had different levels of skill. These skill gaps are confounding factors since they add apparent unfairness to the results when comparing objective performance, such as score. Future studies could try to account for skill differences but selecting matches based on skill level is a challenging process in practice and in user studies. Additionally, our participant pool skewed heavily young and male across all three studies, so our findings may not generalize across broader player populations.

**What changed:**

- Move order. The authors follow 05 §11.2: constraint ("some pairs of participants had different levels of skill"), consequence ("confounding factors since they add apparent unfairness"), remedy ("Future studies could try to account for skill differences"), then a second limit, the population. The generic draft gives no remedy.
- Connective "since" in a causal clause: "confounding factors since they add apparent unfairness" ('since' (reason): author 1, generic 0). The student's rate is 0.15 per 1k (06 §9); here it is a real use. The generic draft uses "which" and "that" clauses ('which' clauses: author 0, generic 1; 'that': author 0, generic 1).
- Examples: "when comparing objective performance, such as score" ('such as': author 1, generic 0). The authors hedge with "could try" and "may not generalize" ('may', 'might', 'could': author 2, generic 0). The generic draft writes "which limits how well our results generalize" as a fact (06 §8.4, rule 3).
- Possessives. The authors write "In our Last Stand and Color Clash studies" and "our participant pool ... our findings" ('our': author 3, generic 1) and join the population limit with "so" (', so' joining two clauses: author 1, generic 0). Use "our" for the study and avoid "we".
- The sentence of the remedy is a run-on ("could try ... but selecting matches ... is a challenging process"); split it.

### CP20 · Limitations · advisor's lab (C-Conf-2025_cushion-qomex-25, 2025)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Our simplified QoE model defines the final QoE as the minimum of the IM and delay scores. This misses confounding when jitter and delay are both high, and it misses masking when one is high and the other is low. Future work could build a weighted, nonlinear delay-jitter model that includes user tolerance and input latency, which should better match what players experience.

**The authors' paragraph:**

> One limitation of our study is the simplified QoE model used in analysis, which defines final QoE as the minimum of IM and delay. While this captures the dominant factor, it overlooks possible confounding effects when both jitter and delay are high, or mitigating effects when one is high and the other low. Future work should develop a more comprehensive model with weighted, nonlinear interactions between delay and jitter that considers subjective user tolerance and input latency.

**What changed:**

- Rule hit. TELL-LEXI-062 fires on "comprehensive" in "a more comprehensive model". Do not copy it: 10 §2.2 lists "comprehensive" as an avoid word (any hit warns; use "complete", "full", or drop it). Write "a model with weighted, nonlinear interactions between delay and jitter".
- The paragraph opens with a label: "One limitation of our study is the simplified QoE model used in analysis, which defines final QoE as the minimum of IM and delay" (06 §8.4, rule 4: "A limitation of our study is that ..."). The generic draft begins "Our simplified QoE model defines the final QoE as the minimum".
- Concede and bound. "While this captures the dominant factor, it overlooks possible confounding effects when both jitter and delay are high" ('while': author 1, generic 0). The generic draft writes "This misses confounding", with no concession and no "possible" (06 §8.4, rule 4).
- Future work. The authors write "Future work should develop a more comprehensive model", the lab's form. The generic draft writes "Future work could build", with "which should better match what players experience" ('may', 'might', 'could': author 0, generic 1). A student writes "Future work could ..." (06 §9, "Conclusion future work"). Lab papers count toward the advisor's profile.
- The authors do not promise a result; the generic draft ends on "should better match what players experience".

### CP21 · Limitations · student (C-Conf-2025_fps-500-25, 2025)

**Generic draft** (Sonnet, written from the same facts without the skill):

> Lead Rush covers only the core mechanics of moving and shooting against a single enemy. Commercial first-person shooters add mechanics, environments, and interactions that may change our results. We also tested only a fully automatic rifle, so other firing rates, damage values, and spread are not covered. Sniper-type precise weapons may be more sensitive to low frame rates and may benefit more from high ones, but we did not test this.

**The authors' paragraph:**

> Our game was also deliberately focused on only the gameplay core to a FPS game – moving and shooting in combat with a single enemy. However, most commercial FPS games are more complex, with diverse mechanics, environments, and player interactions that can influence performance and experience. Our study also only used a fully automatic rifle, while most FPS games offer weapons with different characteristics (e.g., firing rates, damage, bullet spread), allowing players to adjust their strategies with frame rate. More precise weapons (e.g., sniper rifles) may be more sensitive to lower frame rates and, possibly, may benefit from higher frame rates.

**What changed:**

- Move order. 05 §11.2 gives constraint, real-world contrast, consequence. The authors write "Our game was also deliberately focused on only the gameplay core to a FPS game" (LI1), then "However, most commercial FPS games are more complex" (LI2; sentence-initial 'However': author 1, generic 0), then "that can influence performance and experience" (LI3; 'can': author 1, generic 0). The generic draft writes "Lead Rush covers only the core mechanics" without "deliberately".
- Examples in parentheses: "(e.g., firing rates, damage, bullet spread)", "(e.g., sniper rifles)" ('e.g.,': author 2, generic 0; parentheses: author 2, generic 0). The generic draft writes "so other firing rates, damage values, and spread are not covered" (', so' joining two clauses: author 0, generic 1).
- The contrast uses "while": "while most FPS games offer weapons with different characteristics" ('while': author 1, generic 0). The generic draft writes "We also tested only a fully automatic rifle ... but we did not test this" ('we': author 0, generic 2; 'does not': author 0, generic 1). The authors avoid first person in limitations (10 §5.2).
- Hedge. "More precise weapons (e.g., sniper rifles) may be more sensitive to lower frame rates and, possibly, may benefit from higher frame rates". The two "may" sit in two clauses, one hedge per clause (06 §8.4, rule 2). The generic draft says "may" twice, in the same two clauses, and adds a closing admission.
- The authors end with the hedged claim itself and no apology. Do not add "we did not test this" (05 §11.2, LI4: remedy or risk, not an admission).

### CP22 · Conclusion · student (C-Jour-2026_fps-500-tomm-26, 2026)

**Generic draft** (Haiku, written from the same facts without the skill):

> This paper summarizes our Lead Rush study of frame rates from 7 to 500 f/s. In total, 44 participants each played 24 one-minute rounds, with 12 different frame rates tested. For each round we collected an objective measure of performance, the score, along with a subjective rating of smoothness. Together these measures let us connect what players do with how they feel about the game. The results give a clearer picture of where higher frame rates help and where their benefits level off.

**The authors' paragraph:**

> This study explores the effects of frame rate on player experience, performance, and behavior using a bespoke FPS game, Lead Rush, designed to provide consistent frame rates from a low of 7 f/s to an ultra-high 500 f/s. A total of 44 participants each played 24 one-minute rounds of Lead Rush across 12 different frame rates, with objective data collected on performance (e.g., score) and subjective data gathered on perceived smoothness.

**What changed:**

- Recap sentence. "This study explores the effects of frame rate on player experience, performance, and behavior using a bespoke FPS game, Lead Rush, designed to provide consistent frame rates from a low of 7 f/s to an ultra-high 500 f/s." The study is the subject; the generic draft writes "This paper summarizes our Lead Rush study" ('we': author 0, generic 1; 'our': author 0, generic 1), a self-referential opener (10 §5.4).
- Study recap with N in the form of 05 §12.2 (CO2): "A total of 44 participants each played 24 one-minute rounds of Lead Rush across 12 different frame rates". The generic draft writes "In total, 44 participants each played 24 one-minute rounds, with 12 different frame rates tested". The measures follow in parentheses: "(e.g., score)" ('e.g.,': author 1, generic 0; parentheses: author 1, generic 0).
- Ending. The authors stop after the recap; findings and future work follow in later paragraphs (05 §12.2 CO3 and CO6). The generic draft adds two sentences of significance, "Together these measures let us connect what players do with how they feel" and "The results give a clearer picture" (10 §4.7, §4.12).
- This pair is weak. The paragraph is only the opening paragraph of a conclusion, and the generic draft is close to the authors' text.

### CP23 · Conclusion · student (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet, 2025)

**Generic draft** (Haiku, written from the same facts without the skill):

> Our results show that frametime spikes during targeting reduce both accuracy and score, and that the effect grows with the size of the spike. Spikes during reloading or rapid mouse movement did not hurt performance, but they still lowered QoE, though less than spikes during targeting. Players can therefore notice a spike even when it does not affect their results. Timing matters as much as size: the same spike can be harmless at one moment and costly at another. For this reason, per-action QoE models predict these effects better than models that treat all spikes as action-independent. Developers who want to reduce the impact of spikes should prioritize the moments when players are aiming, rather than spreading effort evenly across the frame budget.

**The authors' paragraph:**

> The results show that frametime spikes while targeting reduce accuracy and score, with stronger effects as spike magnitude increases. Frametime spikes during weapon reloading and rapid mouse movement did not impact player performance but still degraded QoE, indicated players felt the spikes degraded their experience, albeit less so, even if their gameplay did not suffer. This shows that when a frametime spike happens during a game matters, not just how severe it is, and that the same sized spike during a non-critical action not only may not affect performance, but may not matter to the player experience as much as a spike during a critical action. Our per-action QoE models capture these effects better than models derived for action-independent frametime spikes.

**What changed:**

- Rule hits. TELL-SHAPE-002 fires on "not just how severe it is" (10 §4.3), and STRUCT-005 flags a sentence at 52 words. Do not copy either form. Split the long sentence and write "when a frametime spike happens matters more than how severe it is".
- Hedge. The authors write "may not affect performance, but may not matter to the player experience as much" ('may', 'might', 'could': author 2, generic 0). The generic draft writes "Players can therefore notice a spike" and "the same spike can be harmless" ('can': author 0, generic 2; 'thus', 'hence', 'therefore': author 0, generic 1). See 06 §8.4.
- Findings in the order of the Analysis, with "The results show that frametime spikes while targeting reduce accuracy and score, with stronger effects as spike magnitude increases" ('while': author 1, generic 0). The generic draft opens "Our results show" and gives a colon summary "Timing matters as much as size: the same spike can be harmless" (colons: author 0, generic 1).
- The authors end on the models: "Our per-action QoE models capture these effects better than models derived for action-independent frametime spikes". The generic draft ends on a developer recommendation, "Developers who want to reduce the impact of spikes should prioritize" (05 §12.2, CO5).
- "This shows that when a frametime spike happens ... matters" has "This" with no noun ('This' without a noun: author 1, generic 0). Name the noun. Do not copy "indicated players felt", a participle slip.

### CP24 · Conclusion · advisor (C-Conf-2018_bbr-prime, 2018)

**Generic draft** (Sonnet, written from the same facts without the skill):

> This paper presents BBR', an ns-3 implementation of BBR. BBR' plugs into the ns-3 TCP framework like NewReno, Westwood and Vegas, so upper and lower layers use it as normal TCP. In preliminary checks, BBR' matches the BBR specification [4] and prior BBR results [3]. Compared with CUBIC, BBR' achieves similar throughput while keeping lower queue occupancy and lower round-trip times. These results suggest BBR' is a sound base for further network simulation studies of BBR.

**The authors' paragraph:**

> This paper presents BBR’, an implementation of BBR for ns-3. BBR’ integrates with TCP in ns-3 as do other congestion control algorithms, such as NewReno, Westwood and Vegas. This allows lower layers (e.g., IP) and higher layers (e.g., bulk-download applications) to use TCP BBR’ as they would any other version of TCP, making it easy to deploy and test. Preliminary validation of BBR’ shows the protocol behaves as per the BBR specification [4] and performs similarly to previously published BBR results [3]. Performance evaluation comparing BBR’ with CUBIC shows that BBR’ achieves comparable throughputs, while keeping congested queue occupancy’s low thus having lower round-trip times.

**What changed:**

- Verbs. The authors write "Preliminary validation of BBR' shows the protocol behaves as per the BBR specification" and "Performance evaluation comparing BBR' with CUBIC shows that BBR' achieves comparable throughputs" ('show': author 2, generic 0; 'that': author 1, generic 0). The generic draft uses "In preliminary checks, BBR' matches" and "These results suggest BBR' is a sound base" ('suggest': author 0, generic 1). Noun subject plus "shows" is the advisor's form (06 §9).
- Examples in parentheses: "lower layers (e.g., IP) and higher layers (e.g., bulk-download applications)" ('e.g.,': author 2, generic 0; parentheses: author 2, generic 0; 'such as': author 1, generic 0). The generic draft uses "so upper and lower layers use it" (', so' joining two clauses: author 0, generic 1).
- Trailing participle: "making it easy to deploy and test" (10 §4.4 caps this shape). The advisor uses it; a student paper should split it into a sentence.
- Ending. The paragraph stops on the result. The generic draft closes with "a sound base for further network simulation studies of BBR", a significance claim (10 §4.12). See 05 §12.4 for advisor conclusions that end on a number.
- Do not copy the slips "occupancy's low thus having lower round-trip times" ('thus', 'hence', 'therefore': author 1, generic 0): the stray apostrophe and the run-on "thus" clause.
