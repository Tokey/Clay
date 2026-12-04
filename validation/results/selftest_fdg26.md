# Style report: ../corpus/tokey/FDG 2026/Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games.pdf

3745 words, 65 paragraphs; model `dev`; rules `None`

## Scores

| Profile | Score | 90% interval | Percentile among genuine papers |
|---|---|---|---|
| Blend (0.6 student + 0.4 advisor) | 87.7% | 78.5% - 96.6% | 16.7th |
| Student (first-author papers) | 99.7% | 99.1% - 100.0% | 66.7th |
| Advisor + lab (Claypool) | 69.8% | 47.1% - 91.5% | 14.4th |
| Advisor first-author only | 58.2% | 39.0% - 77.0% | 11.1th |

**Target not met**: blend_ge_95 = **no**, tokey_ge_90 = yes, claypool_ge_90 = **no**, inside_genuine_band = **no**, copy_guard_ok = yes

Copy guard: **ok** (max containment 0.0303; 16 sentences ignored for scoring).

- P6 S0 (93% copied): The rest of this paper is organized as follows: Section 2 summarizes related research; Section 3 outlines our methodology – assessing the ef
- P7 S0 (50% copied): This section describes related work in three areas: frame rates and games, frametime variation and games, and navigation-based tasks in game
- P8 S4 (95% copied): Claypool et al CITE found that frame rate had a greater impact on player performance and perceived game quality than resolution.
- P12 S1 (54% copied): They found that lower latency significantly improved both single-click and tracking tasks.
- P13 S0 (100% copied): Wang et al CITE showed that frame rate in virtual reality significantly affected both user experience and task performance in a “Fruit Cutti
- P17 S0 (100% copied): Event-specific frametime spikes have also been shown to reduce player performance and experience in an FPS game when they occur during high-
- P19 S0 (53% copied): Our study examines the impact of large frametime variations (stutters or spikes) in a 2D platformer game.
- P27 S0 (69% copied): For our study, SuperTux Classic was instrumented to introduce controlled frametime spikes during several game events.
- P30 S1 (62% copied): After each session, the user ID was incremented and saved to a file.
- P32 S0 (100% copied): • Rate the Visual Smoothness of the Round (Very Choppy) 1 to 5 (Very Smooth) via a slider.

## Sections

| Section | Words | Blend | Student | Advisor |
|---|---|---|---|---|
| introduction | 436 | 90.9% | 100.0% | 77.3% |
| related_work | 568 | 97.8% | 100.0% | 94.5% |
| methodology | 1206 | 88.1% | 99.1% | 71.5% |
| results | 323 | 95.4% | 99.9% | 88.6% |
| discussion | 217 | 65.6% | 99.8% | 14.4% |
| limitations | 206 | 53.5% | 84.8% | 6.7% |
| conclusion | 298 | 92.6% | 99.9% | 81.5% |

## What to change, in priority order

1. **[chunk]** Low-scoring passage: blend 0.63 (tokey 0.98, claypool 0.11).
   - Fix: boosters (clearly, demonstrate, always) per 1k words (z=+8.0): Remove boosters (clearly, obviously, demonstrate); let the numbers speak.; modal verbs per 1k words (z=+4.7): Use fewer modals (could, may, might, would).; parentheses per 1k words (z=+4.0): Use fewer parentheticals; move asides into their own sentence.
   - Where: Game Overview (paragraphs 17-22), starts 'SuperTux Classic is a 2D platformer game where players contr'
2. **[chunk]** Low-scoring passage: blend 0.76 (tokey 1.00, claypool 0.41).
   - Fix: no single feature stands out: compare word choice and sentence shapes with the exemplars
   - Where: Discussion / Limitations / Conclusion (paragraphs 44-59), starts 'Small Gap, Medium Platform'
3. **[lexical]** 'based' at 5.74/1k words; the authors 1.3646/1k, other texts 2.3437/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
4. **[lexical]** 'like' at 2.23/1k words; the authors 0.1895/1k, other texts 0.5167/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
5. **[lexical]** 'them' at 1.28/1k words; the authors 0.2627/1k, other texts 0.5726/1k.
   - Fix: Replace or cut it; use the authors' plain wording.
   - Where: whole document
6. **[lexical]** Common author words/phrases absent here: 'work', 'some', 'does', 'when the', 'there is', 'the left', 'from a', 'over the', 'having', 'have a'.
   - Fix: Use them where they fit naturally (do not force them).
   - Where: whole document

## Passages (500-word chunks)

| # | Sections | Blend | Student | Advisor | Starts with |
|---|---|---|---|---|---|
| 0 | Introduction / Impact of Frame Rate on Games | 94.2% | 100.0% | 85.4% | Advancements in computer hardware and supporting software co |
| 1 | Impact of Frame Rate on Games / Frametime Variation and Games | 97.2% | 100.0% | 93.1% | In contrast, for video playback, resolution was more critica |
| 2 | Game Overview | 63.2% | 98.3% | 10.5% | SuperTux Classic is a 2D platformer game where players contr |
| 3 | Modifications for Experiments / User Study | 97.9% | 99.8% | 95.2% | Frametime spikes are thrown using a random delay design. |
| 4 | Demographics / Hardware | 97.6% | 100.0% | 93.9% | They rated their general gaming experience and 2D platformer |
| 5 | Discussion / Limitations | 76.2% | 100.0% | 40.5% | Small Gap, Medium Platform |

## Vocabulary

- overused: 'based' 5.74/1k (authors 1.3646/1k)
- overused: 'like' 2.23/1k (authors 0.1895/1k)
- overused: 'them' 1.28/1k (authors 0.2627/1k)
- absent author words: 'work', 'some', 'does', 'when the', 'there is', 'the left', 'from a', 'over the', 'having', 'have a', 'since the', 'more than'
