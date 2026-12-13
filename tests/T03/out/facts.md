# SYNTHETIC dataset (module tests T03 and T04)

**These data are simulated by `tests/T03/make_data.py`. They are not from a real study. Never report them as findings.**

## Study (as the test pretends it ran)

- **Game:** a short 2D target-selection game. Targets appear one at a time at random screen positions; the player clicks each one with the mouse. A round lasts 30 s.
- **Manipulation:** added input latency, at 5 levels: 0, 50, 100, 150 and 200 ms, added to every mouse click.
- **Design:** within-subjects. Each participant played 3 rounds at each level, so 15 rounds in all, in a random order.
- **After each round:** the participant rated the round's quality of experience (QoE) on a 1-5 scale (1 = bad, 5 = excellent).
- **Testbed:** one PC with a 144 Hz monitor, running at 144 f/s. A photodiode-based tool measured the end-to-end latency for every round.
- **Participants:** 26 university students recruited by email; each session took about 25 minutes.

## rounds.csv (one row per round played)

| Column | Meaning |
|---|---|
| participant | P01-P26 |
| round | order of play, 1-15 |
| added_latency_ms | the latency level added (ms) |
| measured_latency_ms | the measured end-to-end latency for that round (ms) |
| clicks | mouse clicks in the round |
| hits | targets hit |
| score | game score: 10 points per hit, minus 2 per miss |
| qoe_1_5 | QoE rating after the round |

## demographics.csv (one row per participant)

participant, age, gender, gaming_hours_per_week, self_rated_skill_1_5 (1 = novice, 5 = expert).
