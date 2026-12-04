# Anatomy section 5 (numbers, units and statistics), tokey papers

### C-Jour-2026_fps-500-tomm-26 (tokey_first)
Effects of Frame Rates up to 500 Hz on First Person Shooter Game Players (C-Jour-2026_fps-500-tomm-26)

- Frame rate is written "f/s" with a space ("7 f/s", "500 f/s", "7+ f/s"). "frames per second" is spelled out once, in the list of levels [P38]. The axis label is "Frame rate (Frames/s)". "Hz" is used for display refresh and engine capability ("overclocked to 500 Hz", "1500+ Hz"), in the intro illustrations ("60, 120, and 240 Hz") and in the title ("500 Hz").
- Ranges: in prose the unit appears on both ends ("from 7 f/s to 500 f/s", "from 22 ms to 142 ms"); compact ranges use an en dash ("7–90 f/s", "3–60 f/s", "1–5 scale"). Inconsistent variants also occur ("(7 - 500 f/s)" [P46], "60-180 f/s" [P18], "7 to 75 f/s" [P46]).
- Condition pairs are written "7 vs. 15 f/s" and "60 vs. 75 f/s". Lists mostly use the Oxford comma ("3, 7, 15, 30, and 60 f/s"), with lapses ("360 and 500 frames per second", "medium skill and low skill").
- Time: "ms" with a space ("196.5 ms"); "100 milliseconds" spelled out in the game rules [P27]. Durations are hyphenated adjectives ("1-minute rounds", "2-second reload animation", "30-second shooting run", "15-second trial"), but "30 second game" [P69] and "one-minute rounds" [P90] also appear.
- Counts are mostly digits ("44 players", "24 main rounds", "5 hits", "2 practice rounds", "12 rounds"). Some small counts are words ("twelve frame rates", "two practice rounds", "three categories", "five consecutive transitions"), and a number starting a sentence is spelled out ("Thirty-two participants").
- Percent has no space ("68%", "about 14% higher", "roughly 90%"); accuracy is "reported as a percent".
- Descriptives in prose: "(M = 21.6, SD = 5.5)", with the unit on the mean only "(M = 196.5 ms, SD = 72.0)", one decimal. Table 1 cells are "21.6 (5.5)", explained by "Numeric values are means with standard deviations in parentheses."
- Uncertainty: always "95% confidence intervals", written in words and shown as error bars. CI bounds are never given as numbers in the text.
- Tests: Welch's t-tests only. Prose gives at most "(p = 0.055)" (italic p, spaces around "=") and "Bonferroni correction (α≈0.0045)" (no spaces around ≈). The full statistics are in Table 2: signed Mean Diff ("+690.6", "+10.85"), signed t to 2 decimals ("-5.87"), df to 1 decimal ("173.3"), p to 3 decimals or "<0.001", Cohen's d to 2 decimals ("0.88") for significant rows only and "-" otherwise, and stars in a "Sig." column.
- Significance wording: "significant only at the two lowest transitions", "is close", "nothing above it has a statistically significant difference", "statistically significant through five consecutive transitions", "do not reach statistical significance", "statistically meaningful gains". For prior work: "not significantly different", "significantly deteriorated".
- Effect sizes: Cohen's d is tabulated but never labeled small/medium/large. Fits report the "coefficient of determination (R²)". Slopes are given as "QoE change per 10k degrees".
- Other formats: "44 players × 2 rounds", "320×240", "100×100 px", but "1920x1080 pixels"; "$25 Amazon eGift card"; "32 GB DDR4 RAM"; "750 rounds/minute (12.5 rounds/s)"; "4 to 6 Unity meters"; "3.1 meters per second"; "(0.1 increments)".

### T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s- (tokey_first)
Demonstration of Network Latency and the Peeker's Advantage in First-person Shooter Games (T-FDG-2024-Demonstration-of-Network-Latency-and-the-Peeker-s-)

- Latency is written as digits + space + "ms": "defender latencies of 60 ms" [P11]; table columns "0 ms", "30 ms", "60 ms".
- Distance unit is spelled out: "25 meters" [P7] (never "25 m").
- Duration: "15 second rounds" [P8] (unhyphenated compound) vs "15 second-round" [P8] (misplaced hyphen): inconsistent. The rate is spelled out: "2 shots per second" [P7] (not "shots/s").
- Percentages use digits with "%" closed up and one decimal in data: "-5.4%", "30.8%", "47.5% peeker win, 52.5% defender win". Prose rounds with approximators: "about 5% less often", "nearly 30%".
- Negative values take an ASCII hyphen ("a -5.4% means"), not a typeset minus.
- CI format: "{mean}% ± {half-width}%" with spaces around ± and % on both numbers: "-5.4% ± 2.7%", "3.4% ± 2.8%", "30.8% ± 2.7%". The prose explains it once: "The ± after each is a 95% confidence interval bound."
- Means are not labelled M and no SDs are given. The statistic is named in words: "average encounter win percentage".
- A difference metric gets a parenthetical gloss and an explicit subtraction: "the delta (difference) in average encounter win percentage calculated as the peeker’s win percentage minus the defender’s win percentage."
- The worked example converts the delta into raw rates: "(i.e., 47.5% peeker win, 52.5% defender win)". That split gives -5.0, not -5.4, so it is only loosely consistent ("about 5%").
- Sample size: "Twenty-four (24) experienced FPS gamers", a number word + digits in parentheses at sentence start.
- Small integers in the system description are digits: "25 meters", "15 second", "2 shots".
- Entities are numbered "client 1", "player 2", "Player 1’s" (capital only at sentence start). Optional plurals use "client(s)" and "player(s)".
- No inferential reporting at all: no F/t/chi-square, no p, no alpha, no effect size, and "significant" never appears. Magnitude is conveyed by "a slight advantage" and "pronounced".
- Abbreviations are defined once, then used bare: "First-person shooter (FPS)", "FirstPersonScience (FPSci)". Latin abbreviations sit inside parentheses with a comma: "(e.g., [1])", "(e.g., competitive FPS gamers)", "(i.e., 47.5% peeker win ...)". "vs." takes a period: "(peeker vs. defender)".

### T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho (tokey_first)
Effects of Adaptive Time Delay on First Person Shooter Games (T-FDG-2024-Effects-of-Adaptive-Time-Delay-on-First-Person-Sho)

- Latency is digits + space + "ms", with the unit repeated for every item in a list: "0 ms, 50 ms, 100 ms, 150 ms." [P18]; "around 100 ms" and "from 125 ms to 25 ms" [P5]. It is spelled out when narrating an axis or a column: "the added latency in milliseconds" [P-F5], "in milliseconds" [P25]. Axis label: "Latency (ms)".
- Durations use digits with the unit spelled out: "(75 seconds)" [P15], "75 seconds long" and "4 minutes of practice" [P20], "between 5 to 10 seconds" [P14]. There are no "s" or "min" abbreviations.
- Hardware: "32 GB" and "1920x1080 pixels at 240 Hz" (lowercase x, no spaces) [P19]. Model names appear as sold: "RTX 2080", "Intel Core i9 11900K", "Samsung 970 EVO SSD".
- Percent has no space before %: "50% chance", "10% chance" [P14], "around 20%" [P5], "(94.7%)" [P25], "95% confidence interval" [P-F5].
- Every measured quantity is in digits, even small ones: "2 HP", "15 HP", "1 damage" [P14], "10 rounds" and "4 minutes" [P20]. The participant count becomes a hyphenated compound: "38-person user study" [P1, P32].
- Counts of kinds of things are spelled out: "two aspects" [P4], "two distinct types" [P13], "three distinct gameplay conditions" [P15], "one strong (networked) zombie" [P14], "only one weapon", "only one map" [P30], "two sets of data" [P-F5].
- The rating scale is written several ways, always with a hyphen rather than an en dash: "(low) 1-5 (high)" [P22], "(1 low to 5 high)" [P25], "(1-low to 5-high)" [P-F5], "on a scale of 1-5" [P27]. Rating ranges: "(1-2.5)", "from 1 to 2.5", "above 3.0" [P27].
- Proportions are 0-1 decimals, not percentages: "Acceptance rates increased from 0 to 0.6" [P27]; axis "Fraction Acceptable".
- Means and SDs in prose: "(M=20.2, SD=3.8)" [P25], "(M=4.2, SD=0.6)" [P26]. Capital M and SD, no spaces around "=", one decimal. They follow the condition name, or a rounded value: "about 20 years (M=20.2, SD=3.8)".
- Means and SDs in tables: "20.2 (3.8)", "195.6 (24.1)", explained by "Numeric values are means with standard deviations in parentheses." [P25]. Gender is given as symbol counts, "♂36 ♀2" (Table 1).
- Confidence intervals appear only in plots: "bounded by a 95% confidence interval" [P-F5]. No numeric CI bounds are given anywhere.
- Test format: name the test, give each condition's (M, SD), state the verdict, then a semicolon and the statistics: "shows a significant difference; t = 4.99, p < 0.001 at 𝛼= 0.05" [P26]. t has 2 decimals and keeps its sign ("t = -1.53"). p is either "p < 0.001" or exact to 2 decimals ("p = 0.13"). Alpha is restated after every test (typeset as math; the extraction drops a space). There are no df, no per-test n and no assumption checks.
- There are no effect sizes; size is described in words: "slight separation" [P-F5], "slightly better QoE overall" [P-F6], "slightly worse" [P29].
- Significance wording: "shows a significant difference", "there was no statistically significant difference" [P26], "Despite the lack of statistically significant difference" [P-F6].
- Approximators come before rounded values: "about 20 years" [P25], "around 100 ms", "around 20%" [P5].
- Citations are ACM numeric brackets placed before the period, with multiple references in ascending order and comma-separated: "[2, 10]" [P2], "[1, 3, 6, 8]" [P8]. Numbers follow the alphabetical reference list, not order of appearance (the first citations are [2, 10], then [9], then [5]).
- The metric's spelling drifts: mostly "QoE", but "QOE" in [P-F5], [P-F6] and [P27]. Other slips include "degredations" [P1] and "experience gamers" [P25]. These are not conventions to copy.

### T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag (tokey_first)
Effects of Network Latency on the Peekers Advantage in First-person Shooter Games (T-FDG-2024-Effects-of-Network-Latency-on-the-Peekers-Advantag)

- Number + space + unit: "0 ms, 30 ms, 60 ms", "26.2 ms", "240 Hz", "800 DPI", "64 GB of RAM". "1000 frame/s camera" (not fps). "1920x1080" with an x. "GB/s Ethernet" (sic).
- Distance: lists use "7 m, 19 m, 27 m" [P37], prose uses "at 7 meters" [P53] and "25 meters from the corner" [P30], axes use "7 Meters".
- Duration: "15 seconds" [P6], "15 second rounds" and "15 second-round" [P29], "15-second round" [P49] (inconsistent hyphenation). Related work spells out "50 milliseconds" [P20]. "about 30 minutes", "Two months after".
- Counts: digits for experimental quantities ("54 rounds", "18 practice rounds", "10 trials", "3 different corner distances" [P1]). Words for structural counts ("two user studies", "three main areas", "fifteen players" [P55]). A sentence-initial count is spelled out and repeated in digits: "Twenty-four (24) users".
- Ranges: "150-180 ms", "18-22 years old", "200 to 8000 hours" (no thousands comma), "30 - 60 ms" (spaced). Money: "USD 8.8 billion" for the market vs "$10 USD Amazon eGift card" for pay.
- Percentages: "8.8%", "-5.4%", "± 2.7%", "about 5% less often", "(i.e., 47.5% peeker win, 52.5% defender win)". Accuracy is a proportion in statistics ("M = 0.65, SD = 0.44") but a % in prose ("about 10%") and on axes (50%-70%).
- Approximations use "about", "nearly" and "roughly", often absolute plus relative: "about 10 ms, or 3%", "about 40 ms lower", "nearly 30%", "roughly doubling", "about 1 encounter every 2 seconds".
- Descriptives inline after each condition: "(M = 290.5, SD = 265.7)". Times have 1 decimal; counts ("M = 9.85, SD = 3.31") and proportions have 2. System latency in prose: "yielding an average of 26.2 ms, ranging from a low of 20 ms to a high of 32 ms with a standard deviation of 3.2 ms" [P35].
- CIs: always "95% confidence interval(s)" in text and figures. In tables, "x% ± y%", glossed as "The ± after each is a 95% confidence interval bound." [C:Tab2]
- ANOVA: "F(2,11176) = 40.7, p < .001" (no space inside the df). t-test: "t(12258) = 2.24, p = 0.03 at α = 0.05", plus "with a Bonferroni correction" (once "and a Bonferroni correction" [P63]); once with a missing comma: "t(46) = 2.55 p = 0.014".
- p-values: exact values keep the leading zero ("p = 0.03", "p = 0.10", "p = 0.27", "p = 0.53", "p = 0.014"); "p < .001" drops it; α is always stated. The extraction mixes math-italic and roman p; typeset it consistently.
- Effect sizes: "The effect size was {very small|small|medium|large}, with a Cohen’s d of {d}." Labels used: very small 0.04, 0.09; small 0.13, 0.20, 0.25; medium 0.74; large 0.85. Effect sizes are reported only for significant tests.
- Significance wording: "shows a significant effect" (ANOVA); "There was a significant difference in ... conditions"; "There was not a significant difference"; "Nor at 27 meters"; "(and not stistically [sic] significantly different)". "significantly more competitive" appears only after a test.
- Test units: unpaired t-tests on pooled encounters (df 2472-12258), rounds (t(106)) or matches (t(46)); no per-participant aggregation.
- Do NOT copy these errors: P62-P63 label time-to-damage values in ms as "accuracy" ("user study peeker accuracy (M = 309.8, SD = 271.7)"). Some prose approximations contradict the means: "about 20% more encounters" (9.85 vs 7.4 is about 33%); "about 12 rounds" (M = 13.8). Typos: "stistically", "Liu and al.", "so as not be", "i.e,".

### T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St (tokey_first)
Last Stand - A First Person Shooter Game for User Studies on the Effects of Network Delay on Players (T-FDG-2024-Last-Stand-A-First-Person-Shooter-Game-for-User-St)

- Latency: digits, a space, then "ms", with the unit repeated on both ends of a range: "ranging from 0 ms to 200 ms" [P13]. The figure's axis label drops the unit ("Latency").
- Duration and rate units are spelled out in parentheses: "short (80 seconds) rounds" [P13]; "(default 250 rounds per minute)" [P5]. Never "s" or "rpm".
- Video timestamps use m:ss: "Starting from 0:28", "At 0:44", "at 1:22" [P8].
- Percent has no space: "95% confidence intervals" [P13]. The abbreviation "CI" is never used.
- Rating-scale anchors go inline: "QoE (1-low to 5-high)" [P14].
- Counts are mixed. Digits for technical or config counts: "At least 2 computers", "1 will act as server/host and 1 as a client" [P10]; "1 row of data, each with 4 columns" [P10]; "There are 8 columns in each row." [P11]; "26 pairs of users" [P13]; "1 point ... 5 points ... 10 points" [P14]; "round 2" [P8].
- Words for narrative counts: "two configuration files" [P10]; "two rounds of Last Stand" [P8]; "two consecutive qualitative questions" [P8]; "two-player" [P5]; "one computer acts as the host" [P9]. P10 mixes "2 computers" with "two configuration files".
- Defaults and side facts go in parentheses: "(default 11)", "(unlimited magazines)" [P5]. A generic count is in math italics: "𝑛 rows, indicating 𝑛+ 1 rounds" [P11]. The compact token "1v1" appears in [P5].
- Abbreviations are defined at first use: "First-person shooter (FPS)" [P1]; "Quality of Experience (QoE)" [P4]. Latin abbreviations sit inside parentheses with a comma: "(e.g., FPS games)" [P2]; "(i.e., after fixed added delay)" [P9].
- Means and CIs are shown only in the plot: "Each point is the mean value of all users across the indicated conditions, shown bound by 95% confidence intervals." [P13]. The prose gives no means, SDs, CI bounds, or percentages.
- Test reporting: none (no F, t, p, chi-square, R²). Effect sizes: none. Significance wording: none; "significant" never appears. The trend verb is "drop" [P14].
- Spelling and punctuation drift: "head-shots" [P14] vs "headshots" [P8]; "x-axis" vs "y axis" [P13]. The Oxford comma is usually used ("sprinting, jumping, aiming, and leaning" [P5]) but dropped in [P14]. Spaced en dash for an appositive: "“Last Stand” – a two-player networked FPS game" [P5].

### T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc (tokey_first)
Adaptive Time Delay for Improving Player Experience and Fairness in First-Person Shooter Games with Network Latency (T-FDG-2026-Adaptive-Time-Delay-for-Improving-Player-Experienc)

- Latency: integer ms with a space, unit repeated in lists: "50 ms, 100 ms or 150 ms" [P40], "latencies of 0 ms, 50 ms, 100 ms, and 150 ms" [P70]; pairs "100 ms vs. 100 ms" [P51]; Table 1 puts units in row labels instead: "Latency (ms)", "Reload duration (s)", "Speed (m/s)".
- Ranges mix hyphen, en dash and "to": "150-180 ms" [P15], "5-10 seconds" [P37], "3-6 frames" [P51], "25–31 ms" and "240–360 Hz" [P31], "50 to 100 ms" and "1 to 2 seconds" [P28].
- Durations: "seconds" mostly spelled out ("Each round was 75 seconds long." [P41]; "Each round lasted 80 seconds." [P52]; "1.5 seconds of invincibility period" [P44]) but "over 1 s", "over 2 s" [P62]; "4 minutes" [P39]; "in the next game frame" [P28].
- Hardware: "1000 Hz polling rate", "(240–360 Hz) at 1080p resolution", "at least 32 GB of DDR4 RAM" [P31]; map "a 60x60 map" in text [P56] vs "60m × 60m" in Table 1.
- Percent attached to digits: "10.2% annual growth rate" [P3], "a 50% chance", "an additional 10% chance" [P37], "speed increased by 30%" [P57], "50% greater" [P71]; money "$56 billion USD" (both $ and USD) [P3].
- Counts: digits for rounds, points, HP, sessions ("16 rounds", "2 rounds.", "5 HP", "14 sessions"); words for small structural counts ("three separate user studies", "two primary research questions", "Six tiles ... (twelve total)", "after three seconds"); "three"/"3" alternate for the same noun ("all three studies" [P80] vs "all 3 studies" [P81]).
- Participants: a sentence-initial number word with digits, "Thirty-five (35)", "Twenty-three (23)", "Thirty-eight (38)" [P66-P68]; elsewhere "a 35-person user study", "with 23 and 38 participants" [P93], "nearly 100 users" [P11].
- Descriptives: "(M=20.2, SD=3.8)" [P66] vs "(M = 24.6, SD = 4.9)" [P67] (spacing inconsistent); "an average rating of 3.5 (SD=0.9)" [P68]; one decimal; tables give "mean values, with standard deviation in parentheses" [Table2-para].
- Scales with anchors in parentheses: "1 (Low) to 5 (High)" [P42], "(1) Very Laggy to (5) Very Smooth" [P53], "Between - 5 (Unfair) and 5 (Fair)" [P64], "(1 low to 5 high)" [P66], "(Yes/No)".
- Inference: no test names, p-values, statistics or effect sizes; CIs appear only as plot encoding ("with a 95% confidence interval" [P75]); significance in words ("not statistically significant" [P70], "statistically significant difference" [P76], "scored significantly lower" [P76]); size of effect as relative percent of means ("is 25% greater than the mean QoE with fixed time delay" [P72]).
- Citations: numeric, sorted, before the period: "[1, 2, 5, 8, 10, 25, 30]" [P14], ranges "[14–16, 28]" [P17]; name forms "Amin et al. [1]", "Sun and Claypool [31]", "Jefferson [11]".
- Acronyms re-expanded in later sections: "quality of experience (QoE)" [P7, P15], "Quality of Experience (QoE)" [P33, P69]; "first-person shooter (FPS)" [P4, P13]; also "(HP)", "(HUD)", "(NGO)", "(IRB)"; the proposed technique is never abbreviated.
- Quirks (real, not to copy on purpose): "Figure 3 show" [P7], "Figures 14 shows" [P79], "Figure 15 show" [P81], "shows shows" [Fig10-para], "is to also to study" [P43], "lag effected" [P68].

### T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual (tokey_first)
Impact of Frametime Spikes on Performance and Quality of Experience in Platformer Games (T-FDG-2026-Impact-of-Frametime-Spikes-on-Performance-and-Qual)

- Time: "ms" after a space ("75 ms", "26.2 ms"); a list takes one unit at the end: "(0, 75, 150, and 225 ms)" [P5]; ranges with an en dash "0–75 ms" [X-F6] or in words "this range (0 to 225 ms)" [P29].
- Seconds are spelled out in prose ("approximately 30 seconds" [P6], "15 seconds" [P30], "approximately 2 seconds" [P25]) but written "15 s (interaction), 30 s (jump)" in Table 1.
- Frame rate is "f/s", never "fps": "60 f/s" [P29], "1000 f/s camera" [P40]; refresh rates in prior work are also given in f/s ("Higher refresh rates (120–360 f/s)" [P13]); the paper's own monitor is in Hz ("240 Hz" [P39]); "one 60 Hz frame (16.7 ms)" [X-T3].
- Each frame rate gets its frame time in parentheses: "15 f/s (66.6 ms frame time)" [P9], "60 f/s (16.6 ms frame time)" [P11], "45 f/s (22.2 ms)" [P11], "500 f/s (2.0 ms frame time)" [P10]; values are cut off (66.6, 16.6), not rounded, yet "16.7 ms" appears in [X-T3].
- "%" is written directly after the number: "14%", "about 90%", "95% confidence interval"; success rate = a ratio converted "into a percentage" [P42]; the Fig 8 axis is a fraction (0-1) while the text says "percent" [X-F8].
- Counts: small numbers in words ("two practice rounds", "eight level designs", "four different frametime spike settings", "five measurements"); 10 and up, and N, in digits ("10 times" [P40], "31 players", "32 main rounds"); N at the start of a sentence is spelled out ("Thirty-one participants" [P1]); "A total of 31" avoids starting a sentence with digits [P37, P63].
- Multiplication sign: "1920×1080" [P39], "32 (8 tasks × 4 spike levels)" [Table 1].
- Descriptive statistics in prose: "(M = 5.4, SD = 1.2)" with one decimal; the unit goes on M only: "(M = 211.9 ms, SD = 47.6)" [P38]; the table uses two decimals "5.38 (1.23)", explained once: "Numeric values are means with standard deviations in parentheses." [P37]
- Measurement summaries in words, not M/SD: "an average of 26.2 ms, ranging from a low of 20 ms to a high of 32 ms with a standard deviation of 3.2 ms" [P40].
- CIs: always "95% confidence interval", shown only as error bars; no CI numbers in the text (they are in Table 6).
- Tests: one sentence per one-way ANOVA, italic F and p, F to two decimals, p as a threshold: "F(3, 976) = 6.73, p < 0.001" [P44]; "F(3, 1152) = 431.55, p < 0.001" [X-F6]. Verb "confirmed"; "significant" for F = 6.73, "strong" for F = 431.55.
- Effect sizes: none (no η², no d); per-task R² sits in tables and is described only in words: "nearly 0", "moderate R²", "R² values are high" [X-T4].
- Significance wording: "do not significantly impact" [P44]; "did not differ significantly" [P11]; "a clear negative correlation" / "did not show a clear correlation" [P64]; "strongly explain" [X-T4].
- Abbreviations and quotes: "(e.g., 75 ms)" with a comma; "vs." in captions and text, but "versus" in the Fig 8 caption and [X-T5]; curly “dodging” [P28] vs. straight "random delay" [P5]; single quotes around task names [X-T4].
- Slips in the paper (record, do not imitate): "Figures 4 and 5 presents" [P43]; "the effects ... is" [P1]; "that that" [X-T4]; "Latin square"/"Latin Square" [P30/P31]; "SuperTux"/"Super Tux"; one task under four names ("Collecting Item: Moving", "Collect Moving Item", "Moving Collectable", "Collect Moving Collectable"); serial comma used inconsistently ("0 ms, 75 ms, 150 ms and 225 ms" [P29]); "Always always acceptable" label in Fig 8; [P26] has no final period; "A user ID was selected the appropriate round order" [P31].

### T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte (tokey_first)
Impact of Graphical Fidelity and Frame-Time Stutter in a First-Person Shooter Game (T-i3D-2026-Impact-of-Graphical-Fidelity-and-Frame-Time-Stutte)

- Units take a space: "0 ms, 225 ms, or 675 ms"; "120 f/s" (never "fps"; "FPS" means first-person shooter); "59.3 degrees/s"; "750 rounds/minute"; "0.05–104 ns".
- Ranges: en dash in "119.3–119.98 f/s" and "1–5 scale", but a hyphen in "50-165 Hz displays".
- Game description spells units out: "100 milliseconds", "0.75 seconds", "about 2 seconds", "3.1 meters per second", "4 to 6 Unity meters".
- Percent with no space: "48%", "44%", "well below 0.01%", "about 90%". Money: "$10".
- Units are usually repeated on every value ("0 ms, 225 ms, 675 ms"). Once the unit appears only at the end, "(0, 225, 675 ms)" [P63], and once a bare "0 (no spikes)" [P47].
- Counts in prose are words ("three toggle groups", "eight combinations", "two metrics", "four user studies"). Measured values and some counts are digits ("5 hits", "31 shots", "11 games", "24 total experimental conditions"). The two mix in one sentence: "each of the eight graphics settings with the 3 spike magnitudes" [P26].
- Sentence-initial numbers are spelled out ("Twenty-one participants" [P1]); the body uses "A total of 21 participants". Multiplication sign: "8 × 3", "8 graphics settings × 3 spike levels".
- Scales: "on a 1–5 scale"; "(Very Low) 1 to 5 (Very High)"; "from 1 (low) to 5 (high)".
- Descriptives: "(M = 20.1, SD = 1.6)"; "(M = 188.5 ms, SD = 22.8)" with the unit on M only; "M= 27.96 (SD= 4.04, Median = 28)". Stated rule: "Numeric values are reported as means with standard deviations in parentheses."
- Plots: "Graphs show means with 95% confidence intervals." Stated once for all of Figs 3-10.
- Tests, in text: "t(20) = 3.02, p = .0068" (df = N−1, exact p, no leading zero); "t(20) = 4.04, p= .00064, dz= −0.88"; corrected p goes in parentheses: "(p= .0057)".
- Tests, in Table 5: t to 1 decimal; "< .001" in bold; but "0.8" and "0.5" keep a leading zero.
- Effect size: Cohen's dz, signed. It is negative in the text but positive in Table 5 for the same direction. Labelled once: "with a medium effect size". Table decimals vary (1.4, -1.9, 3.2, 1.78).
- Significance wording: "statistically significant for paired t-test", "remains significant with a Bonferroni correction", "did not degrade visual quality significantly". Otherwise claims rest on visual overlap: "largely within the confidence intervals", "the error bars overlap for most conditions". Intensity words: "slightly", "noticeably", "sharply", "modest", "almost no".
- Spacing is inconsistent: "p = .0068" vs "p= .00064"; "Figures 3–6" vs "Figures 7 – 10". Other slips (do not imitate): "constructed round", "Watson et. al", "help with combat the enemy", "Figure 2d, 2f, and 2g", and "Xu et al." for a two-author paper.

### T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada (tokey_first)
Improving Player Experience and Fairness Using adaptive Time-Delay on First-Person Shooters (T-MS-Thesis-Improving-Player-Experience-and-Fairness-Using-ada)

- ms spacing inconsistent: "25ms" [P17], "200ms" [P22], "100ms" [P139], "100-200ms" [P42] vs "26.2 ms" [P122], "above 50 ms" [P173], "fixed 200 ms of latency" [P179]; axis label "Latency (ms)".
- Frequency: "240 Hz monitor" [P121], "set to 360 Hz" [P165], "500Hz Gaming Monitor" [P165], "60hz" [P134].
- Percent attached to number: "10.2% annual growth rate" [P5], "player accuracy by 2% [7]" [P26], "by 5% for up to 150 ms of latency" [P31], "50% chance" [P58]; "accuracy as percentage" [P178], axis "Accuracy (%)".
- Money: "$56 billion USD in 2021" [P5], "$132 billion USD by the year 2030" [P5], "$10 gift card" [P111].
- Digits for most counts, even below ten: "4 players" [P18], "4 classes" [P24], "3 primary sections" [P45], "4 files" [P95], "3 user sessions" [P169], "1 practice round and 20 rounds" [P150]; words sometimes: "two separate case studies" [P12], "six predetermined spawn points" [P126] vs "6 spawn points" [P130], "four primary aspects" [P167], "ten-round reaction time test" [P116] vs "measured 10 times" [P122].
- Durations: "16 rounds, each lasting 75 seconds" [P119], "4-minute practice round" [P119], "Each session lasted 20 minutes." [P119], "about 30 minutes" [P163], "1.5 seconds of invincibility period" [P126], "(within a few frames)" [P143].
- Mean/SD inline with no spaces around "=", rounded value first: "The average age was 20 (M=20.2, SD=3.8) years" [P169], "about 24 years (M=24.6, SD=4.9)" [P170]; tables use "mean (SD)": "3.7 (0.9)", "195.6 (24.1)" (Table 3); "Numeric values are means with standard deviation in parentheses." [P169, P170].
- Hardware latency trio (mean, range, SD): "yielding an average latency of 31.27 ms. The measurements ranged from a low of 23.7 ms to a high of 36.3 ms" [P166]; decimals vary (1-2 places).
- CIs are graphical only, never numeric: "The plot shows mean QoE value with a 95% confidence interval." [P172], "Points are mean values and with 95% confidence interval." [P172]; prior work "with 99% confidence interval" [P189].
- No tests, p-values or effect sizes; "significant" used without a test: "had significantly lower accuracy" [P179], "scored significantly lower" [P181]; magnitude words instead: "noticeable difference in accuracy" [P179], "is small" [P180], "remains largely unchanged" [P186], "slightly better" [P198].
- Scale anchors: "(1) Low to (5) High" [P105], "(1) Very Laggy to (5) Very Smooth" [P158], "(1 low to 5 high)" [P169]; binary "(Yes/No)" [P106, P159]; formula in prose "frame time * 2000" [P151]; "2500 participants" and "100x100" [P35]; "1v1" [P55, P126].

### T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players- (tokey_first)
Pushing the Limits - Frame Rate Benefits to Players for up to 500 Hz in First Person Shooter Games (T-NOSSDAV-2025-Pushing-the-Limits-Frame-Rate-Benefits-to-Players-)

- Frame rate: "f/s" after a space is the dominant prose unit ("7 f/s", "500 f/s", "7+ f/s"); "fps" appears only in procedure/hardware ("one at 500 fps and another at 7 fps" [P30], "(7 to 75 fps)" [P33]); written out as "frames per second" in the level list [P26] and in [P8]; "Hz" for monitor, engine and title ("overclocked to 500 Hz", "(1500+ Hz)", "from 50 Hz to 165 Hz"); one lowercase slip "500 hz" [F4-txt]. Plot axes: "Framerate (Frames/s)", "Frames/s".
- "frame rate" (two words) dominates; "framerate(s)" appears in [P10], [P17], [P18] and on the axes. "first person shooter" and "first-person shooter" both occur.
- Ranges: "from 7 f/s to 500 f/s" (unit repeated) [P1]; "(7 f/s to 500 f/s)" [P39]; "(7 - 500 f/s)" [F2-txt]; "from 7 f/s through 90 f/s" [P50]; "from 2 to 13 ms" [F3-txt]; "ranging from 18 to 38 years old" [P35]; "(120 f/s to 360 f/s)" [P16].
- Time: "196.5 ms"; "2 ms to 143 ms" [P37] but "142 ms" elsewhere (rounding drift); "100 milliseconds" written out in the game description; "2-second reload animation"; "1-minute rounds" [P26] / "one-minute rounds" [P49] / "one minute of gameplay" [P48] / "each a minute long"; "approximately 30 minutes".
- Other units: "4 to 6 Unity meters", "3.1 meters per second", "750 rounds/minute", "1920 x 1080 pixels", "32 GB DDR4 RAM", "$25 Amazon eGift card", "10k degrees", "(in degrees)"; the Fig 6 axis uses "0°", "7500°".
- Percent with no space: "68%", "roughly 90%", "95% confidence intervals".
- Digits for nearly all counts, even small ones ("2 practice rounds", "5 hits", "12 rounds", "10 equal clusters"), but words in places: "twelve frame rates" [P26], "two practice rounds" [P30], "three areas" [P7], "four studies over 11 games" [P13], "about 2 dozen" [P5]. Hyphenated compound modifiers: "44-person user study", "1-minute rounds".
- Serial comma usually ("Valorant, Rocket League, and Strange Brigade"; "experience, performance, and behavior" [P49]) but dropped in "360 and 500" [P26], "experience, performance and behavior" [P34], "144 f/s and even 240 f/s" [P38].
- Means/SDs: inline "(M = 21.6, SD = 5.5)" with spaces around "=", one decimal; unit only after M: "(M = 196.5 ms, SD = 72.0)". Table cells "mean (SD)" with the sentence "Numeric values are means with standard deviations in parentheses." Likert range as "(1-5)" in headers and "on a scale from 1 (low) to 5 (high)" in text.
- CIs: always 95%, stated in prose ("with means bounded by 95% confidence intervals", "reported as means with 95% confidence intervals"); captions say only "mean and confidence interval"; no CI bounds are given as numbers.
- Fit statistics: "coefficient of determination (R²)" written out once [P42]; plot labels "R² = 0.70", "R² = 0.46" (two decimals); slope unit "QoE change per 10k degrees of mouse movement"; frame-rate stability "standard deviations of 0.00 to 0.01" (two decimals, no unit).
- No test statistics, p-values, degrees of freedom or effect sizes. "significantly" appears only when restating others' results ("video quality significantly deteriorated" [P10]; "lower latency significantly improved task times" [P16]).
- Trend words take the place of significance: "improves sharply", "levels out", "noticeable flattening", "fairly linear", "nearly linear", "slight upward slope", "markedly improved", "dramatic rise", "little benefit", "does not noticeably improve", "no visual trend".
- "e.g.," and "i.e.," sit inside parentheses with a comma ("(e.g., score)", "(i.e., up to 500 f/s)"); asides use spaced en dashes " – "; caveat sentences open with "Note," (x3).
- Acronyms re-expanded section by section: FPS in [P1], [P2], [P18], [P49]; QoE used in [P4] before its definition in [P5], redefined "Quality of Experience (QoE)" in [P18]. ACM numeric citations "[6]", "[3, 4]", placed before the period; URLs go in footnotes ("Lead Rush¹", "Navmesh²", "gameplay video³").

### T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies- (tokey_first)
Lead Rush - A First-Person Shooter for User Studies and Understanding Effects of Frame Time Spikes (T-QoMEX-2025-Lead-Rush-A-First-Person-Shooter-for-User-Studies-)

- Frame rate is always given in Hz, with a space before the unit, never as fps or f/s (FPS means the genre): "very high frame rates (e.g., 500 Hz)" [P4]; "ultra-high frame rates (1500+ Hz)" [P8]; "from 7 Hz to 90 Hz but showed little benefit above 120 Hz" [P24]. In "from ... to ..." ranges the unit is repeated on both numbers.
- Time is spelled out in the game description: "after 100 milliseconds" [P10], "about 2 seconds" [P14], "Spike durations (in milliseconds)" [P20], "approximately 30 minutes" [P25]. The study and analysis use the abbreviation: "(0–675 ms)" [P25], "small 75 ms spikes" [P29]; the axis label is "Spike Magnitude (ms)". Precision is worded as "(with nanosecond precision)" [P16].
- Distance and speed are spelled out, with decimals: "between a height of 0.9 and 1.1 meters once per second" [P12], "a speed of 3.1 meters per second" [P12], "a minimum radius of 4 meters" [P11].
- Ranges: an en dash with one trailing unit, "(0–675 ms)"; in prose, "between a height of 0.9 and 1.1 meters"; lower bounds with a plus sign, "1500+ Hz".
- Digits vs words: a count that starts a sentence is written as word + numeral, "Thirty-eight (38) participants" [P25]. Small counts of study items are words: "two practice rounds", "three gameplay log files", "two types of dependent variables". Game parameters and round counts are digits: "shooting it 5 times", "31 shots", "10 points per hit", "Each missed shot deducts 1 point", "20 rounds each", "18 main experiment rounds".
- Scales and percentages: "a 5-point scale (1-low to 5-high)" [P31] (hyphens, anchors in parentheses); "95% confidence interval" [P29] (no space before %).
- Means, CIs and SDs never appear as numbers. The paper states only how the plots are drawn: "Each data point is the mean value for all users, shown with a 95% confidence interval." [P29]. SDs are never mentioned.
- Tests and effect sizes: none. There is no p, F, t, chi-square, r or eta; "correlating with spike size" [P29] comes with no coefficient.
- Significance wording: "significant" never appears. Effects are read off the plots: "a visible drop" [P29], "did not impact performance much" [P29], "relatively flat data trends" [P29], "no clear flat region" [P31], "the strongest effect" [P31], "little benefit above 120 Hz" [P24], "minimally benefit" [P32].
- Abbreviations: e.g. and i.e. sit inside parentheses followed by a comma: "(e.g., 500 Hz)", "(i.e., do not propagate projectiles)", "(e.g., frame rates and frame time spike durations)". "vs." appears only in captions; the body uses "versus" [P29]. Parenthetical asides use a spaced en dash: "(QoE) – albeit more gradually –" [P24].
- Inline list of findings: "1) ...; and 2) ..." [P32]. Sections are cross-referenced with Roman numerals: "Section II presents Lead Rush" [P6].

### T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet (tokey_first)
Timing Matters - The Impact of Event-Specific Frametime Spikes in First-Person Shooter Games (T-QoMEX-2025-Timing-Matters-The-Impact-of-Event-Specific-Framet)

- Spike magnitudes: integer ms with a space, unit repeated on each value: "75 ms, 225 ms, and 675 ms" [P4]; one decimal in the validation: "75.0 ms, 225.0 ms, and 675.0 ms" [P28].
- Frame rate: "frame/s" ("500 frame/s", "1500 frame/s", "60 frame/s") with "frames/s" also used [P1, P48]; never "fps", since FPS means first-person shooter. Refresh rate: "50-165 Hz" [P8].
- Time: "ms" for frametimes but "100 milliseconds" spelled out in the game description [P14]; "0.75 seconds", "about 2 seconds", "about 30 minutes", "one-minute rounds"; "nanosecond precision" in prose, "ns" in values ("0.05 - 104 ns").
- Game units spelled out: "4 to 6 Unity meters", "3.1 meters per second", "1.3 degrees per frame", "750 rounds/minute fire rate", "31 shots", "2.5 and 3.5 Unity units".
- Counts: words in narrative ("three game events", "two practice", "four user studies"), digits in design and scoring ("3 spike events", "5 hits", "15 main rounds and 3 control rounds", "20 rounds", "38 players", "11 games"); the abstract opens with "Thirty-eight (38) participants".
- Percent attached to the number: "79%", "about 10%", "0.007%", "about 90%"; approximations with "about", "approximately", "around", "nearly always", "almost never".
- Ranges: "18 to 24 years old", "between 0.9 and 1.1", hyphen "50-165 Hz", spaced hyphen "0.05 - 104 ns".
- Descriptives: text "(µ = 20.4, σ = 2.7)", unit on the mean only "(µ = 194.5 ms, σ = 78.9)", one decimal; tables "20.4 (2.7)" with the legend "Values are means with standard deviations in parentheses."
- Scales: "(Very Choppy) 1 to 5 (Very Smooth)", "on a scale from 1 (low) to 5 (high)", "(1-low to 5-high)", headers "Gaming Skill (1-5)".
- CIs: always 95%, drawn as error bars: "Values are means with 95% confidence intervals as error bars."; in prose "shown with a 95% confidence interval".
- Model fit: "a high R2 of 0.998", "R2 values of 0.99 for reload, 0.93 for mouse speed, and 0.91 for on-targeting", "(R2 = −0.01 where slope = -0.004 and intercept = 4.0)", "k = 3.47"; table gives a to 2 decimals, b to 5, R2 to 2.
- Tests, effect sizes, significance: none (no p, F, t, χ2, η2, d). "significantly" appears once, non-statistically ("frametime variability significantly impact player experience" [P6]); differences worded as "declines", "reduce", "little impact", "much worse", "strongest impact".
- Acronyms: FPS defined in the abstract, again in P2 and P49; QoE defined in P4 and again in the run-in "1) Quality of Experience (QoE):" [P35]; VFT defined; RTT and VR/AR left undefined. URLs go in footnotes (game, Navmesh, Slottr, Human Benchmark, dataset).
- Punctuation: spaced en dash for asides ("Frametime spikes or stutters – large deviations from target frametimes – can..."); "e.g.," and "i.e.," inside parentheses; serial comma used inconsistently.
