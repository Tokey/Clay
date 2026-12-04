# Anatomy section 5 (numbers, units and statistics), claypool papers

### C-Conf-2009_perspective (claypool_first)
Perspectives, Frame Rates and Resolutions: It's all in the Game (C-Conf-2009_perspective)

- Frame rate in the paper's own prose: digits + "frames per second" spelled out, never abbreviated: "at 15 frames per second" [P34], "at 7 frames per second" [P34], "the highest frame rate (30 frames per second)" [P26], "under 4 frames per second" [P4]. "fps" appears only when summarizing others ("frame rates of 25 and 5 fps" [P44]) and is defined once as "2, 4 and 7.5 frames per second (fps)" [P50]. The axis label is "Frames Per Second"; captions mix "Frames per Second" (Fig. 7) and "Frame Rate" (Fig. 9).
- Time: "500 msec" [P19, P23]. Method spells small durations in words ("four seconds", "two seconds", "one second" [P23], "fifteen seconds" [P27]) but uses digits elsewhere ("(15 seconds)" [P26], "the 15 second game time" [P32], "approximately 15 minutes" [P29]).
- Resolution: "1280x1024 pixels" [P29], "32x32 pixels" [P18] (lowercase x, no spaces); once "1280X1024 pixels" [P26]. Other papers' resolutions use ×: "768×576, 36×30 and 18×15" [P44], "160×120 pixels" [P53]. Typo "1280x1204" appears twice [P33, P35]. Levels are glossed, e.g. "800x600, a low-end computer setting" [P59].
- Percentages: digits + % in parentheses after the quantifier: "most (89%) users were male", "the majority (74%)", "Most (60%) users" [P31]; "acceptable 80% of the time" [P52]; "90% confidence intervals".
- Counts: words at sentence start and for small design counts: "Twenty-seven users" [P7], "thirty six game sessions" [P27] (no hyphen), "twelve game sessions" [P27], "six parallel starting levels" [P15], "five other dummy objects" [P18], "eight directions" [P16], "only four users" [P44], "Forty-eight users" [P54]. Digits for N mid-sentence ("by 27 users" [P31]); the abstract says "over 25 users" [P1].
- Ranges, hardware, money: "16-25 years", "6 or more hours" [P31]; "3 or more hours per week", "2 or fewer hours per week" [X1]; "3.0 GHz", "2 GB of RAM" [P29]; "$25 Best Buy gift certificates" [P30].
- Formulas sit inline in prose and use ÷: "accuracy = hits ÷ total shots fired" [P19]; "(hits ÷ shots taken)" [P32].
- Rating scale: "a 5 point scale" (no hyphen) [P37]; "(1 being low to 5 being high)" [P37]; UI anchors "Worst (1)" / "Best (5)".
- Sizes of effects are given in score units and adjectives, never as effect sizes: "by nearly one unit", "about 1/2 unit" [P34]; "dramatically", "modestly", "slight upward slope", "predominantly flat", "nearly flat".
- Means and CIs: "The data points are the average scores, shown with 90% confidence intervals." [P34]; "The user rating averages are shown with 90% confidence intervals." [P37]. The text never gives numeric means, SDs or CI bounds.
- Tests: none. Significance means CI overlap: "the confidence intervals overlap making the difference statistically insignificant" [P38]; "the confidence intervals do not overlap" [P34]; "with separation in the confidence intervals at 7 frames per second and 30 frames per second" [X2].
- Significance wording: "a significant effect on objective measures" [P7]; "significantly impacts user performance, while resolution does not statistically impact performance" [P62]; "large enough to show statistical significance for most of the data analyzed" [P7]. Other papers' results are paraphrased as "statistically significant" or "not a statistically significant factor" [P44, P50].

### C-Conf-2010_precision-deadline-mmsys (claypool_first)
Latency Can Kill: Precision and Deadline in Online Games (C-Conf-2010_precision-deadline-mmsys)

- Latency is always "milliseconds" in prose, digits, no thousands comma: "lagged by 1000 milliseconds" [P44], "A latency of 100 milliseconds" [P49]. Never "ms"; the axis label is "Latency (msec)".
- Ranges use informal plurals: "from 10s of milliseconds into the 100s of milliseconds and even 1 second" [P4]; "can add 100s of milliseconds of latency" [P4].
- Rough values use "about", "approximately", "roughly": "roughly a lower bound of approximately 50 milliseconds" [P4]; "(about 3.5 seconds)" [P40]; "(about 60 times per second)" [P41]; "only within about 15 milliseconds" [P41].
- Rates and percents: "about 1.5 per minute with a hit rate of about 25%" [P36]; table cells "26%", "32%"; column header "Hit%".
- Counts: words for small counts in prose ("eight computer-controlled tanks", "four competing teams of two players each" [P45]), but digits also appear ("easily allowing 8 bots" [P50]; "20 servers with 2+ players" [P35]).
- Durations: hyphenated words, "a six-hour, 1v1 baseline test" [P44], "two-hours was chosen" [P47] (hyphenated even as a noun); digits for 12: "up to 12 hours" [P47].
- Fractions in words: "one-half a tank length", "one-eighth the tank length" [P40]. Multipliers: "(0.25x and 4x for each)" [P52]; legend ".25x", ".50x", "default", "2x", "4x"; "binary increments (both higher and lower)" [P48].
- Notation: "1v1" in prose vs "1-vs-1" in captions; "bot-vs-bot" [P36]; "kills-deaths" [P51] vs axis "kills - deaths"; signed table scores "+337"/"-337".
- Axis labels are "{Variable} ({unit})": "Latency (msec)", "Bitrate (Kbps)", "Time (Seconds)", "Duration (hours)", "Score (kills - deaths)"; unitless "Hit Fraction".
- "i.e." takes no comma and sits in parentheses: "(i.e. smaller tanks)" [P51]; captions "(i.e. Tank Sizes)".
- Abbreviations are defined at first use: "First person shooter (FPS) games, role-playing games (RPGs)" [P14]; "Quality of Service (QoS)" [P10].
- Statistics: none. No mean ± SD, CIs, tests, p-values, effect sizes or run counts. "significantly" appears once, in a non-statistical sense: "is not significantly affected by latency" [P17].
- Comparative words carry the results: "substantially higher score" [P44], "noticeably more variance" [P47], "little difference" [P47], "nearly the same" [P44], "generally more affected" [P9].

### C-Conf-2014_cloud-games (claypool_first)
The Effects of Latency on Player Performance in Cloud-based Games (C-Conf-2014_cloud-games)

- Latency in prose is written as digits plus the full word: "every 100 milliseconds of latency" [P7], "about 50 milliseconds" [P19], singular "less than 1 millisecond" [P29]. The exception is the GamingAnywhere procedure: "an initial practice round at 0 ms of latency", "1) 33 ms and 66 ms, 2) 100 ms, and 3) 150 ms and 200 ms" [P31]. Table I uses "Latencies (msec)"; the Fig. 8 axis reads "Latency (in milliseconds)".
- Lists of values give the unit once, at the end: "0, 33, 66, 100, 150, and 200 milliseconds" [P29]. The serial comma is used inconsistently ("Values of 0, 75 and 150 milliseconds" [P19]). Ranges are written out in words: "from 0 to 150 milliseconds in steps of 25 milliseconds" [P19], "ranging from 0 to 200 milliseconds" [P35].
- Hardware: "Intel i7 2.3 GHz processor, 4 GB of RAM" [P18]; "16 GB of RAM" [P27]; "10 Gbit/s LAN backbone" [P18], "1 Gbit/s Ethernet crossover cable" [P29], but "100 Mbit Ethernet adaptor" [P18]; "50 frames/s at 800x600 pixels of resolution" [P27]; "65” LCD TV" [P17]; "OS X 10.9.2" [P18].
- Time and money: "about 1 minute" [P16], "5 minutes" [P21], "about 10 minutes" [P33]; "$50" [P22], "$75" [P34].
- Percentages are digits plus "%" with no space, almost always after "about": "about 95% of the users were 18-22 years old and about 70% were male" [P38]. 100% is written as "all" ("all participants were 18-22 years old" [P39]). Age ranges use a hyphen.
- Counts: small numbers of things are words ("two user studies", "three areas", "seven different latencies", "six combinations", "level seven"); people and trials are digits ("49 users", "over 30 users", "10 trials total").
- Scales: "a 7 point scale (1 - worst, 7 - best)" [P40] and "a 5 point scale (1 - worst, 5 - best)" [P41], i.e. a digit, no hyphen in "7 point", anchors in parentheses with a spaced hyphen. Rescaling is written "normalized from 0 (worst) to 1 (best)" [P47].
- Means and spread: no numeric means, SDs or CIs anywhere. The only wording is "averaged across all users at the indicated latencies, shown with standard error bars" [P40, P42, P43].
- Fit: R2 to two decimals, after "about": "an R2 of about 0.92" [P40], "a R2 of about 0.86" [P41], "an R2 of about 0.87" [P42], "The R2 is a more modest 0.70" [P43]. The article ("an"/"a") varies.
- Tests: the hypotheses are spelled out in prose, then "The test was statistically significant at p=0.002, indicating latency affected user QoE." [P41]. There are no spaces around "=", and no test statistic, df or N. The test is named once, with a footnote ("The Friedman test9").
- Effect size: none. Size of the effect is given as a percentage per 100 ms: "about a 25% decrease" [P7], "by up to 25% with each 100 milliseconds" [P53].
- "Significant" is also used in a non-statistical sense: "a more significant drop between 100 and 150 milliseconds" [P41]; "More significantly," [P1].
- Citations: IEEE numeric, each number in its own brackets ("(e.g., [2], [3], [4])" [P4]), sometimes out of order ("[13], [2]" [P47]); also "as in [12]" [P40] and "Shea et al. [6]" [P11]. Footnotes mark product/game names and the scale and test notes. Cross-references: "Figure 4" spelled out in text but "Fig. 4." in captions; "(Section IV-A)" [P37].
- Punctuation quirks: a spaced en dash " – " for asides [P41, P45, P52]; "Note," as a sentence opener [P36, P43]; "(i.e., Neverball vs. Crazy Taxi)" [P36]; inconsistent hyphenation ("first-person avatar" [P1] vs "first person avatar" [P49]); subject-verb agreement slips left in print ("results from such work is used" [P10]; "The order of induced latencies were manually shuffled" [P19]).

### C-Conf-2015_twitch-tv (claypool_first)
Measurement-based Analysis of the Video Characteristics of Twitch.tv (C-Conf-2015_twitch-tv)

- Frame rate: always "f/s" (9 uses, never "fps"), with a space ("60 f/s", "30 f/s"). Defined only at the Fig. 4 axis sentence, "frames per second (f/s)", although it is already used in [P6].
- Bitrate: lowercase "kb/s" in prose ("2928 kb/s", "1216 kb/s", "about 3000 kb/s"); "2 Mb/s" for a prior-work value; axis label "Bitrate (Kb/s)". Defined as "kilobits per second (kb/s)".
- Resolution: "1280 × 720 pixels", "1920 × 1080 pixels" (spaced multiplication sign; once "1920×1080" without spaces); also named "720p and 1080p", "HD resolutions", "high definition"; figure ticks "1280x720".
- Durations: units spelled out, with conversions in parentheses: "497 seconds (about 8 minutes)", "almost 50 days long", "(median 45 minutes)", "(longest 20 hours)", "(median of 100 minutes)".
- Clock and dates: "6 a.m.", "4 p.m.", "11 p.m.", "midnight", "over 24-hours", "January 1st to January 23rd, 2015", "September 2011 to January 2012", "early 2014", "At the end of 2011", "As of 2011".
- Digits vs words: digits for every measurement, even small ones ("8 minutes"); words for the sampling count and ordinals ("the ten most popular streams", "twice a day", "ranks fourth", "one year later"); millions in words ("1.5 million", "11 million", "100 million"); 4-digit numbers have no comma ("6500", "6300", "2928", "5000"), 5-digit numbers do ("about 20,000"); axis ticks "20000", "100000".
- Percent: "%" right after the number ("1.8%", "about 40%", "almost 95%"); a value's share goes in parentheses after the value: "25 (5%) f/s or 30 (42%) f/s".
- Ratios: "a maximum of 2x to 3x the minimum", "about 2.5 times", "approximately double", "from about 10% more at midnight to about 50% more at 6 a.m.".
- Approximators: "about" x21 (including "About half"), "around" x4, "almost" x2, "approximately" x1 in about 2,000 words. Exact values only for the median VoD (497 seconds) and the mean bitrates (2928, 1216 kb/s).
- Means/medians: the statistic is the sentence subject: "The median VoD length is 497 seconds", "The median bitrate is about 3000 kb/s", "The mean bitrates for live streams at 1920×1080 is 2928 kb/s". No SD, CI, error bars or N.
- Tests and effect sizes: none. Correlation is claimed without a coefficient ("has a pronounced correlation with the time of day" [P6]; "correlates with time of day and day of week" [P24]). The heavy tail rests on a visual criterion. Magnitudes are given as multiples and percentage differences.
- Significance wording: "significant" never appears. Strength words are used instead: "noticeable change", "pronounced correlation", "By far, the two most dominant", "much higher than", "slightly higher than, but not dissimilar to", "only slightly less", "fairly even distribution".
- Citations: IEEE numeric brackets before the period; ranges with an en dash, "[4]–[7]"; pairs "[5], [6]". Tool and system URLs go in footnotes (superscripts 1-3), not in references; web references read "Online at {URL}, accessed 06/10/15."

### C-Conf-2016_delay-action-ism (claypool_first)
On Models for Game Input with Delay - Moving Target Selection with a Mouse (C-Conf-2016_delay-action-ism)

- Delay: "milliseconds" spelled out in prose ("delays of 225 milliseconds", "At the extreme delay (500 milliseconds)") and on axes ("Delay (milliseconds)"); "ms" appears once ("delays up to 200 ms" [P35]). The Intro gives added delay ("from 0 to 400 milliseconds" [P7]); the Conclusion gives total delay ("from 100 to 500 milliseconds" [P74]).
- Other units: "pixels/second" [P7] and "pixels per second" [P75]; "100 pixels in diameter"; "1080p resolution (1920x1080 pixels)"; "1000 f/s"; "4 GHz", "4 GB", "16 GB of RAM"; "24” Dell U2412M LCDs"; "59p Hz" [sic]; "a $25 gift card"; "a minimum of 20 seconds"; "about 15 minutes".
- Digits vs words: number words open sentences ("Thirty-two users", "Twenty-three identified as male") with digits after ("8 as female, and 1 did not specify"); design counts as words ("the first two rounds", "three possible speeds", "three trend-lines", "five trendlines"), repetitions as digits ("appears 5 times", "Every 30 rounds", "repeated 5 times", "all 5x shuffled combinations").
- Ranges and scales: "18-26 years", "(scale 1–5)", "1 (low) to 5 (high)", "6+ hours of computer games per week", "(700+ milliseconds)", "normalized from 0 (worst) to 1 (best)"; thresholds in parentheses: "even for low delays (under 200 milliseconds)", "fast targets (450 pixels per second)".
- Magnitudes: multiplicative "5x longer", "over 2.5x longer", "about 3x longer", "a 3-fold increase", "a 10-fold increase"; fractions "about 1⁄2 the maximum distance on the screen", "about 2⁄3 to 4⁄5 of the time"; counts "over 5000 observations", "over 1000 subjective quality assessments" (no thousands separator).
- Means/CIs/SDs: no numeric DV means in the text; the CI is stated once per figure paragraph: "shown with a 95% confidence interval". Only demographic means appear: "a mean and median of 21", "The mean self-rating as a PC gamer (scale 1–5) was 3.6". No SDs anywhere.
- Tests: "an adjusted R2 of 0.97, F-stat 328 and p < 2.2 × 10−16" [P54]; "All terms are significant at p < 0.001, except the main effect of speed (p < 0.2)." [P56]; "(correlation -0.88)" [P68]. No degrees of freedom, test names, coefficient table or CIs on parameters; the p floor is R's default.
- Significance wording: "significant interaction effects" [P7], "significantly higher" [P58], "user skill significantly impacts" [P76] appear without a reported test; descriptive trend words dominate: "Overall, there is an increase", "observable downward trend", "no noticeable separation", "the lines are flat".
- Effect sizes: none; fold changes and "Nx longer" ratios do that job. Symbols: "delay & speed combination" (always the ampersand); "e.g.," / "i.e.," inside parentheses; footnotes hold URLs, the base-delay technique, standardization details and data sources.

### C-Conf-2018_bbr-prime (claypool_first)
BBR’ - An Implementation of Bottleneck Bandwidth and Round-trip Time Congestion Control for ns-3 (C-Conf-2018_bbr-prime)

- Bandwidth is written "Mb/s" with a space: "10 Mb/s", "nearly 20 Mb/s", "about 9.7 Mb/s", "11.0 Mb/s"; the table has "150 Mb/s".
- Time: running prose spells out the unit: "for 12 seconds" [P43], "0.022 seconds" [P48], "about 150 milliseconds total" [P46], "200 milliseconds" [P20], "about 35 milliseconds higher" [P65]. "ms" appears only in compact setup phrases: "(10 Mb/s, 22 ms RTT, queue size 100 packets)" [P43], "a round-trip time of 40 ms" [P50], "a 10 Mb/s, 40 ms RTT network" [P52]. The table uses "10 milliseconds", "1 millisecond". Timestamps can be bare: "at time 40", "at around time 41.75" [P55]; compare "at time 20 seconds" [P52].
- Distance: "5 kilometers" [P67], "(0 meters)" and "(over 20 kilometers)" [P70], "above 1000 meters" [P74] (no thousands separator); the caption has "5k".
- Percent with no space: "25%" [P17, P19], "98%" [P20]. Decimals: three places in the state table ("[0.000, 0.134)"); a trailing zero is kept for parallelism ("10.8 Mb/s" vs "11.0 Mb/s") [P68]; "about 0.75 seconds" [P69].
- Inline math uses ×: "BDP = Bmax × Rmin" [P13], "BDP × 2 ln(2)" [P16], "(8 × 40 = 320)" [P51]; the gain vector is written "[1.25,0.75,1,1,1,1,1,1]" [P19]. Versions: "ns-3.27" [P30], "(v1.7)" [P57], "(version 3.275)" [P62].
- Counts are digits ("4 distinct phases", "8 gain values", "the past 3 round-trip times", "3 different files", "about 75 new lines of code"), but "three scenarios" [P41], "two alternate configuration options" [P80], "the two key BBR’ statistics" [F3-txt] and "one round-trip time" [P19] are words.
- Approximation words: "about" (17 times), "nearly" (3), "roughly" (2); ranges are written "vary between about 0.3 and 9.7 Mb/s" [P49].
- Means/CIs/SDs: just two means, in one plain sentence [P68]. No SD, CI, median or percentile anywhere.
- Tests and effect sizes: none. Differences are absolute offsets ("consistently about 35 milliseconds higher" [P65]) or words ("doubling", "halving").
- Significance wording is informal: "significantly lower round-trip times" [P1], "dramatically lower round-trip times" [P7], "a major difference" [P64], "marked differences" [P74], "a marked increase" [P55], "closely match" [P48, P49], "about the same" [P68].
- Abbreviations: RTT appears in setups, captions and axes, but prose prefers "round-trip time"; "BW" appears in Fig 3 prose ("BBR’s BW measurements" [P49]). Terms are defined in parentheses at first use: "or BDP" [P9], "(PGW)", "(UE, e.g., a mobile phone)" [P66].

### C-Conf-2021_csgo-lag-21 (claypool_lab)
Lower is Better? The Effects of Local Latencies on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-lag-21)

- Latency: "{n} ms" with a space ("25 ms", "(below 125 ms)" [P1]); "ms" is used from the abstract on but only defined at "25.2 milliseconds (ms)" [P31]; prose still spells out "milliseconds" ("less than 100 milliseconds" [P6]; "over 700 milliseconds" [P58]; "(25, 50, 75, 100 and 125 milliseconds)" [P81]). Level lists carry the unit once: "0, 25, 50, 75, 100 ms" [P33].
- Other units: "1000 f/s", "60 f/s", "30 f/s"; "240 Hz", "1 kHz", "2.6 GHz"; "1920x1080 pixels" (letter x); "16 GB RAM"; "12k DPI, 300 IPS"; "5.9 kHu2" with "1 kHu2 equals about 0.02 km2"; "40 miles (65 km)"; "$75 USD", "about $25 million USD".
- Percent: effects use the word "percent" ("0.8 percent improvement to accuracy" [P9]; "by about 5 percent" [P9]; "an accuracy of 20 percent" [P62]); "%" elsewhere ("10% or more" [P2]; "20% higher" [P82]; "about 5% are women" [cap-T4]; "95% confidence intervals" [P62]). "Percent improvement" means a percentage-point gain over 125 ms: 20 vs 15 percent "would be a 5 percent improvement on the left y axis" [P62].
- Digits vs words: digits for almost all counts, even small ones ("3 were extremely long" [P58]; "4 survey questions" [P69]; "5 sessions" [P44]); a sentence-initial number is spelled out with the digits in parentheses: "Forty-three (43) users" [P53]; words also in "four questions" [P47], "two pilot studies" [P50], "five levels" [P81]. Scale naming varies: "5-point, discrete Likert scale" [P47], "5 point scale" [P69], "five-point scale" [cap-T4].
- Ranges: hyphen without spaces ("150-180 ms" [P20]; "12-45 years old", "70-5000 hours" [cap-T4, cap-F3/4]) or "from 40 ms to 400 ms" [P26]; Likert anchors "from 1-low to 5-high" [P69].
- Means/SD: prose "an average base latency of 25.2 milliseconds (ms), with a standard deviation of 2.8 milliseconds" [P31]; "with a mean of 664 hours and a large standard deviation of 827" [cap-F3/4]; "(mean 4.5 and 4.2 out of 5, respectively)" [cap-T4]; tables give "mean values, with standard deviations in parentheses" [cap-T5]; never "M =" or "SD =".
- CIs: always 95%, stated in figure-reading sentences: "bounded by 95% confidence intervals" [P62]; "shown with 95% confidence intervals" [P73]; overlap judged by eye: "most confidence intervals overlap for the same latency values" [P70].
- Test reporting: only regressions on condition means: "with an R2 of 0.98 and p = 0.001" [P62]; "with an R2 of 0.87 and p = 0.02" [P63]; "with an R2 of 0.99 and p < .001" [P65] (the one p without a leading zero); "R2 values of 0.97, 0.93 and 0.96 for automatic, sniper and combined, respectively" plus "(p = 0.002, p = 0.008, and p = 0.004)" [cap-F12]; R2 to two decimals; correlation as "(R = 0.21)" and "(R = 0.86)" [cap-F18/19]; table columns "slope, y-intercept, adjusted coefficient of determination (R2) and statistical significance (pvalue)" [P68].
- Effect sizes: unstandardized slope per 10 ms ("a decrease in latency by 10 ms improves overall accuracy by 0.8 percent" [P67]; "improves QoE by 0.15 points out of 5" [cap-F12]) and game-unit translations ("an equivalent of 5 additional kills or 10 additional assists in a 4 minute game" [P82]); no d, eta2 or odds ratios.
- Significance wording: "fits the mean values well" for every fit; "All values are statistically significant" [cap-F12]; "pronounced benefits" [P1]; "significant" also used informally: "significant since matches are decided by the first team to win 16 rounds out of 30" [P9]. Inline formulas use ×: "score = 2 × kills + assists" [P60]; "1.4 × the inter-quartile range" [cap-F3/4].

### C-Conf-2022_game-stream-imc-22 (claypool_lab)
Measurement of Cloud-based Game Streaming System Response to Competing TCP Cubic or TCP BBR Flows (C-Conf-2022_game-stream-imc-22)

- Rates with a space and slash units: "25 Mb/s", "12.5 Mb/s in this scenario", "over 900 Mb/s", "1 Gb/s Ethernet NIC"; tc code uses "15mbit".
- Delay: "11.9 ms", "4.5 ms", "16.4 ms", "about 110 ms vs. 55 ms"; once spelled "16.5 millisecond round-trip time" [P36]; code "4ms".
- Time points glued to "s": "185s", "370s", "from 125s to 185s", "from time 220s to 370s"; durations as digit + word: "3 minutes", "10 minutes", "0.5 seconds", "48 hours".
- Frame rate "f/s": "near 60 f/s", "generally high (50+ f/s)", "only 22.3 f/s", "as low as about 22 f/s"; also "60 Hz", "@ 2.0 GHz", "64 GB RAM", "1920x1080 pixels".
- BDP multiples: "0.5x BDP", "2x BDP", "7x BDP" (lowercase x, no space); prose "one-half the BDP", "twice the BDP"; run-order codes "B35, B25, B15"; plot legend "x0.5, x2, x7".
- Percent: "48.2%", "less than a 10% error", "about 25%", "40% below", "5% packet loss", but "well under one percent" [P60]; money "$865.8 million USD".
- Digits vs words: "three" systems in prose ("the three systems"), digits in method/analysis phrasing ("3 network conditions", "the 3 systems", "15 runs", "2 flows"); "two consecutive weekdays", "one game only".
- Precision/approximation: one decimal for RTTs and frame-rate extremes; "ranging from about 0.35 to 0.8"; "about" everywhere ("about 16 ms", "about twice what is fair"), plus "near 0", "well under".
- Mean/SD/CI: "Mean values are reported with standard deviations in parentheses." [Table 1]; "with standard deviations shown in parentheses" [P61]; CI only as plot shading "95% confidence intervals across the 15 runs" [P46].
- Tests/effect sizes: none; no p-values; "significantly" appears only in a prior-work summary [P19]; strength via adverbs: "markedly different", "noticeably lower", "considerably", "slightly", "visibly less responsive", "meaningful".
- Derived measures always given range and orientation: "Adaptiveness ranges from 0 to 1"; fairness "(thus ranging from -1 to 1)"; "within one standard deviation"; "A 0 indicates equal sharing ..., a -1 indicates ..., and a +1 indicates ...".
- Exact versions: "Chrome version 98.0.4758.102 (64-bit)", "Ubuntu 20.04 LTS, Linux kernel version 5.4", "TCP BBR (v1.0)"; "versus" in prose and subcaptions, "vs." only inside numeric parentheticals.

### C-Conf-2022_nav-chi-22 (claypool_lab)
The Impact of Latency on Navigation in a First-Person Perspective Game (C-Conf-2022_nav-chi-22)

- Latency in prose is always digits + "milliseconds": "latencies as low as 16 milliseconds" [P10], "about 150-180 milliseconds" [P21], "0 to 200 milliseconds of network latency" [P23]. "ms" appears only in Table 1 header "Values (ms)", axis label "Total latency (ms)" and the spec "a 1 ms response time" [P29].
- Other units: "50 frames per second" [P26] but "(50 f/s)" [P53] and "1000 frame/s camera" [P30]; "240 Hz", "1000 Hz polling rate", "@4 GHz", "16 GB RAM", "12k DPI", "1920x1080 pixels displayed at 16:9" [P29]; "36 meters in length and width" [P27] vs caption "36x36 meter room"; money "$25 million USD" [P2], "$25 USD Amazon gift card" [P44].
- Digits for counts and measures ("3 volunteers", "10 times", "27 rounds", "30 users", "5 different input devices on 2 steering tasks"); words for small structural counts ("two main sources", "three main areas", "one map", "one practice round"); doubled form "nine (9) different total latencies"; "from one to thirty by participation order" [P49].
- Ranges: unspaced hyphen "150-180 milliseconds", "18-31 years old", "2-6 seconds"; spaced "100 - 175 milliseconds and 200 - 275 milliseconds" [P57]; scale ends "from 1-low to 5-high" [P56].
- Percent: "%" attached to digits ("10%", "about 7%", "nearly 60%", "over 25% better"); the DV is "score percent" in prose, "Score %" on the axis; cross-study effects as "about 30% and 50%, respectively, for 100 milliseconds of latency" [P55]. Approximators everywhere: "about", "nearly", "roughly", "over", "a bit less than 30 minutes".
- Central tendency: "(mean 3.4)" [P47]; "an average base latency of 22 milliseconds with a standard deviation of 5 milliseconds" [P30]; "the mean values are given with standard deviations in parentheses" [T2-text]; plots use "means bounded by 95% confidence intervals" [F5-text].
- Regression reporting varies: "with an R2 of 0.93 and p < .001" [P54]; "with R2 0.95 and p < .001" [F7-text]; "with R2 = 0.95 and p < .001" [F10-text]; non-significant "an R2 of only 0.34 and p = 0.1" [F8/9-text]. Significant p is written "< .001" (no leading zero); non-significant p keeps the zero ("0.54", "0.36", "0.29"). "p value" is two words, no hyphen.
- Other tests: "a KS statistic (D) value of 0.08 and p value of 0.29" and "point to the null hypothesis being accepted, suggesting that the two samples are drawn from the same distribution at the 5% significance level" [F5-text]; fit quality "R2 0.99 and RMSE of 0.01" [P65].
- Effect sizes: none standardized; magnitude is a regression slope turned into a per-100-ms "take-away" ("decreases player QoE by 0.5 points on a 5-point scale" [F7-text]) plus endpoint % change in the conclusion ("over 25% better", "nearly 60%", "about 30%" [P75]).
- Significance wording: "statistically significant" / "not statistically significant", "significant in nearly all cases", "not significantly impacted by latency", "at an alpha of 0.05", "at the 5% significance level". Scale naming is inconsistent: "discrete 5-point Likert scale" [P39], "5 point scale" [P56], "five-point scale" [T2-text].

### C-Conf-2023_frame-variation-chi-23 (claypool_lab)
The Effects of Frame Rate Variation on Game Player Quality of Experience (C-Conf-2023_frame-variation-chi-23)

- Frame rates: achieved rates in "f/s" ("For example, 30 f/s means 30 pictures are displayed each second." [P4]; "10 f/s is acceptable and 15 f/s is sufficient for performance" [P10]); targets and refresh in "Hz" ("two target frame rates: 60 Hz and 120 Hz" [P21]); axis prose spells it out ("The x-axis is the frame rate average in frames per second" [F7-para]); one slip: "on a 120 f/s system" [P60].
- Time: prose spells "milliseconds" ("17.7 milliseconds with a standard deviation of 2.3 milliseconds" [P20]; "a reduction of 30 milliseconds of latency" [P12]) but uses "ms" in specs and parentheticals ("a 1 ms response time" [P19]; "below 50 ms (20 f/s)" [P13]) and axis labels ("(ms)", Fig 9); seconds and minutes spelled out ("every 1-2 seconds", "0.25-0.5 seconds" [P27]; "Each game round lasted for 1 minute." [P30]).
- Counts: digits for most ("a pilot study with 3 volunteers" [P25]; "26 males, 6 females, 1 unspecified" [P38]; "45 rounds" [P69]); word + digit for emphasis ("Thirty-three (33) users" [P36]; "four (4) conditions" [P26]; "three (3) additional rounds" [P27]); words for small design counts in running text ("three games", "two target frame rates").
- Ranges and scales: unspaced hyphen ("18-26 years old" [P38]; "QoE (1-5)" [P52]); "from 1-low to 5-high" [P46]; "a 1.0 to 5.0 point numeric entry" [P30]; "normalized to a range of 0 to 100%" [P50].
- Spec formatting: "1920x1080 16:9 pixels @ 240 Hz" and "12k DPI with a 1000 Hz polling rate" [P19]; "@ 3.50 GHZ CPU", "32 GB RAM" [P18]; "a 1000 f/s camera" [P20]; "$15 USD" [P36].
- Descriptives: "(Valorant M=3.9, SD=1.1, ...)" (no spaces, inside parentheses) [F6-para]; "(mean 3.6)" [P38]; table values as means "with standard deviations in parentheses" [P38].
- Tests: "F(X, Y) = 23.12, p < 0.001" (df placeholders left unfilled in print; do not copy) [F6-para]; "(t = -2.08, p = 0.04)", "(t = 4.32, p < 0.001)" with spaces [P41]; Bonferroni named but corrected alpha not stated; p to two decimals or "p < 0.001".
- Fit: R^2 always two decimals: "with an 𝑅2 of 0.99" [F9-para], "with 𝑅2 0.97" [F13-para], "(𝑅2 0.99)" [P57]; negative R^2 reported as is ("-0.95") [F10-para]; legends "R²=0.99". Model inline "(i.e., 𝑄= 0.025 · 𝑠+ 1.95)" [P61]; display equation then "where 𝑠is the standard deviation of the frame time in milliseconds." [P47].
- CIs: "bounded by 95% confidence intervals" [F7-para]; "95% confidence interval bars" [P54]. Effect sizes: none anywhere.
- Significance and fit wording: "statistically significant difference" / "no significant difference" [F6-para]; untested "significant impact" in the abstract [P1]; "fits the means well", "rather poorly", "very well", "decent predictors", "slightly more accurate" [P57-P58]; approximations with "about" ("from about 2.5 to about 4.0" [F11-para]; "within about 40%" [P59]).
- Internal inconsistencies to avoid: Valorant floor R^2 0.85 [F14-para] vs. 0.95 [P58]; "SD=0" for Strange Brigade; model symbol s reused for floor percentage [P61].

### C-Conf-2024_frame-variation-mmsys-24 (claypool_lab)
User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24)

- Rates: display, server and engine rates in Hz ("60 Hz", "120 Hz", "240 Hz", "1000 Hz polling rate"). Frame rates in related work use "f/s" ("below 30 f/s", "between 25 f/s and 60 f/s"). Metric units are spelled out in parentheses: "(units are frames / second)", "(units are interrupts per second)", "(units are milliseconds per second)". Figure 5 axes use "(/s)" and "(ms)".
- Time: "16.7 ms", "33.3 ms" (one decimal), "70 - 100 ms" (spaced hyphen), "consistently around 1 ms", "250 ms"; "a 30-millisecond reduction" as a compound adjective. Durations: "50 seconds", "30 seconds", "1 minute", "about 40 minutes", "about an hour", "a representative 30-second video recording". Ranges: "18-26 years old", "30-60 seconds".
- Hardware strings: "Intel i7 eight-core CPU @ 2.0 GHz", "64 GB RAM", "Gb/s Ethernet NIC", "1920x1080" (no spaces), "60 Hz @ 1080p", "4k resolution", "12k DPI", "a 25" Lenovo Legion". Money: "$10", "$15".
- Counts: small numbers appear as words and as digits ("four different user studies" vs "4 user studies"; "three levels" vs "3 conditions"; "5 different measures"; "an additional 3 data sets"). Larger counts are digits ("11 games", "30 different settings", "Over 130 participants"). Multipliers: "1.5x per second", "10x cross fold validation". Percent: "10% or more", "95% frame rate floor", "95% confidence interval", "top 5th-percentile".
- Means/SD: "mean values between 4.2 and 4.3"; "QoE scores lower by about a point"; Table 4 "the mean values are given with standard deviations in parentheses"; the scale is "1.0 to 5.0".
- Fit statistics: italic R2 with two decimals. As extracted, it follows a comma with no "=" ("..., 𝑅2 0.92"); other forms are "(𝑅2 of about 0.96)", "the 𝑅2 is only about 0.61", "with an 𝑅2 of 0.92, 0.92 and 0.93, respectively". Plot legends use "R^2 = 0.95". "adjusted 𝑅2" and plain "𝑅2" are used interchangeably, e.g. IM is 0.91 adjusted [P65, P81] but 0.93 in [P61, P69]. Per-game values follow the game name directly ("Rocket League 0.52").
- Validation wording: "10-fold cross validation" / "stratified 10-fold cross-validation" (hyphenation varies), "Leave-one-out cross validation (1-out)", "the mean squared error (MSE)". Equations are cited as "Equation #2" and "Equation #5", items as "items #1-#5".
- Significance: no p-values, test statistics, effect sizes or "statistically significant". "significantly" appears only when summarizing others ("significantly impacted by frame rates below 30 f/s" [P12]). Fit quality is worded qualitatively: "correlates pretty well", "does not fit all the data well", "little visual correlation", "weak fit", "slightly weak".

### C-Conf-2024_game-load-fdg-24 (claypool_lab)
Waiting to Play - Measuring Game Load Times and their Effects on Player Quality of Experience (C-Conf-2024_game-load-fdg-24)

- Time: "seconds" spelled out in prose with numerals ("2.5 seconds", "under 27 seconds", "about 10 to 80 seconds", "every 0.5 seconds"); "(s)" only on axis labels ("Time (s)"); slopes "for each minute"; "about 6 hours"; "1 ms response time"; "ten seconds" spelled out once in the intro [P2].
- Hardware: "@" before clocks with inconsistent spacing ("@3.4 GHz", "@4 GHz", "@ 3.50GHz"); memory "16 GB RAM" vs "32GB DDR4 3200" vs "500GB"; display "1920x1080 16:9 pixels @240 Hz" and "1920x1080p"; mouse "12k DPI with a 1000 Hz polling rate"; monitor size "25"".
- Percent and multiples: "%" closed up ("50%", "less than 3%", "25% to 125%", "95% confidence intervals"); "6-fold", "15-fold"; money "$10 USD".
- Counts: word + numeral on first mention ("twelve (12) games", "six (6) genres"); numerals otherwise ("54 participants", "3 of the games", "10 times", "(3 × 2 × 5)"); sentence-initial words ("Twenty-three users" [P23]); per-group N in parentheses ("Minecraft (19)").
- Rating scale: "5-point scale", "5 point scale" and "five-point scale" all appear; anchors "1-low to 5-high"; prior-work scale "(on a 1-5 scale)"; threshold "(average QoE 3.5+)"; levels as decimals in Methods ("0.25, 0.5, 0.75, 1.0 and 1.25") but percents in Results ("100% is the original time").
- Descriptives: "(mean 3.4)"; "(mean 0.94, SD 0.03)"; "the values are means with standard deviations in parentheses"; CIs always "95% confidence interval(s)", drawn as error bars.
- Fit statistics: "Pearson’s correlation (R) ... is -0.56 ... and -0.6" (trailing zero dropped), strength in words ("a medium strength of downward trend"); "R2 near 1"; "adjusted R2 of 0.70"; "adjusted R2 from 0.87 to 1.00"; RMSE only in Table 3; R2 is italic R with superscript 2 in the PDF; two decimals throughout.
- Equations: displayed and numbered "(1)", "(2)", "·" for multiplication, then "where 𝑏 is the base encoding time in seconds and 𝑙 is the actual encoded time in seconds" [P50]; later ones "with variables as for the previous model" [P52].
- Significance and effect sizes: no p-values, test statistics or standardized effect sizes; significance = "statistically significant difference (the confidence intervals do not overlap)"; effects stated practically ("degrades 1.9 points ... for each minute", "about 4% per CPU generation", "within 10% of the “best-case” per-game load models").

### C-Conf-2025_reflex-qomex-25 (claypool_lab)
Reflex - An Open-source Tool for Measuring Human Reaction Times (C-Conf-2025_reflex-qomex-25)

- ms: number + space + "ms" in prose: "about 280 ms" [P7], "about a 45 ms shorter reaction time" [P7], "(typically, around 300 ms)" [P33], "about 220 ms" [P33], "about 50 ms faster" [P37].
- The word is spelled out when qualitative or in parentheses: "even a few milliseconds" [P2], "(in milliseconds)" [P24]. No space only in the UI and subcaption: "209ms", "1-3s".
- Seconds spelled out: "between 1 and 3 seconds" [P18]; caption "lasts for 1-3 seconds (random)" (Fig. 1).
- Percent and money: "10% or more" [P2]; "$25 million USD", "about $2 to $20 million USD" [P2] (dollar sign and USD together).
- Counts: "81 million users" [P7]; digits for quantities with units ("over 4 hours on average") [P7].
- Study count: words in abstract, intro, section opener and summary ("eight previous user studies" [P1, P25], "eight user studies" [P4, P37]); digits in the caption and analysis ("8 user studies" Fig. 2, [P33]; "all 8 studies" [P33]).
- Study labels are digits: "Study 1" ... "Study 8"; ranges use a spaced hyphen ("Studies 4 - 7"); "Studies 2 and study 3".
- Small counts in words ("three parts" [P18], "one reaction time test" [P22], "one per user" [P33]); data values in digits ("(default is 10)" [P14], "10 reaction time measurements", "1 (the last number) bad click" [P24]).
- Ranges: "between 1 and 3 seconds", "1-3 seconds", "$2 to $20 million", "Studies 4 - 7".
- No decimals anywhere. Approximations are always flagged ("about" x6, "around", "typically, around").
- Mean vocabulary: "average" in the results prose ("an average of about 220 ms" [P33], "their average reaction time" [P37]); "mean" for method and shape ("as the mean of their Reflex samples", "means above the median", "the population mean" [P33]).
- Inconsistencies: the population reference is "about 280 ms" [P7] but "typically, around 300 ms" [P33]; the headline is "the 300 participants" [P37] while the Fig. 2 Ns sum to 310.
- Statistics: none. No SD, SE, CI, test statistic, df, p-value, effect size or "significant". Differences are given in graded words: "low compared to", "slightly skewed", "somewhat higher", "similar".
- Equation inline in prose, with single-letter subscripts: "Tr = Td −Tc" [P20]. Code identifiers appear inline in running text: "defaultTestNum" [P21], "saveBtn.onclick" [P24].
- Raw output is shown verbatim with no spaces: "293,219,229,203,283,210,283,239,266,306,1" [P24].
- Cross-refs: "Section II-A"; "Figure 1" in the text vs "Fig. 1" in captions; "Listing 1". Numeric bracket citations go before the verb ("Kosinski [4] finds") or at the end of the sentence.
- Typography: spaced en dash " – " for asides ("reaction times – and analysis thereof – is", "Reflex – a tool"); spaced hyphen in names/ranges ("Red Light - Green Light"); capitalized "Web" ("Web browser", "Web page"); curly quotes for “bad” and “Get started”.

### C-Jour-2013_dragonfly-projects (claypool_first)
Dragonfly - Strengthening Programming Skills by Building a Game Engine from Scratch (C-Jour-2013_dragonfly-projects)

- Percentages: digits with "%" and no space, almost always integers in parentheses after a quantifier: "The large majority (89%)", "about half (47%)", "predominantly male (91%) and white (68%)". When the percentage is the subject it goes inline: "an 89% completion rate", "over 90% of the students", "adding 10% or more functionality".
- Fractions use a slash, sometimes with an ordinal suffix: "about 1/3", "The first 2/3rds", "The last 1/3rd", "about 1/6th", "a bit over 1/2".
- Counts have no thousands separator ("about 5500 lines of code"). Approximate counts are hedged with "about" ("about 350 lines of engine code", "about a dozen base classes", "about 40 total students"). Vague sizes are written in words ("hundreds of lines of code, perhaps up to even a thousand lines of code", "typically thousands of lines of code").
- Words vs digits are mixed. Small counts are usually spelled out ("two separate course offerings", "three manageable sized phases", "teams of two", "about four computer science programming courses", "six main design patterns"). Digits still appear in "3 courses at a time", "2 terms each semester", "5 or 6 courses" and "4 hours a week", and for enrollment (14, 24).
- Units: "30 Hz" (with a space), "15.9 hours", "about 17 hours per week", "7 week term"/"14 week semester" (no hyphen), "2-3 pages", bins "0-8, 9-12, 13-16, 17-20 and 21+". "milliseconds of granularity" is spelled out. "2d"/"3d" are lowercase. "5-point scale" is hyphenated.
- Means have one decimal, with no SD, CI or N: "the mean 4.5", "the mean 4.7", "(the mean is 3.3)", "the mean (4.0)", "(the mean is 4.4)". The mode is given by its anchor label: "the mode “excellent”".
- There are no inferential tests, p-values, effect sizes or confidence intervals anywhere. "significantly stronger C++ programmers" (P10) is meant in the everyday sense, with no test behind it. Strength words stand in for significance: "overwhelming majority", "large majority", "majority", "most", "heavily skewed to the right".
- Grades: letter-grade plurals take an apostrophe ("A’s and B’s", "Those that earned B’s"), and a grade is quoted when it is a target ("earning a “B” grade"). Category labels are quoted ("completed", "good", "excellent"). The case of project IDs varies ("project 2B", "Project 2B", "project 2b", "part 2C").
- Other forms: "Spring 2012"/"Fall 2012"; "C/C++"; gender-neutral slashes "s/he" and "him/herself".

### C-Jour-2020_delay-motion-tomm (claypool_first)
The Impact of Motion and Delay on Selecting Game Targets with a Mouse (C-Jour-2020_delay-motion-tomm)

- Delay: prose spells out "milliseconds" ("of up to 240 milliseconds [20]", "using delays of 50 to 300 milliseconds"). Level lists in parentheses and Sec. 5 use "ms" ("(8.3, 25, 75, and 225 ms)", "The x-axis is the delay (in ms)"), and so does some prose ("delays as low as 50 ms"). Axis labels spell it out: "Delay (milliseconds)".
- Rates, resolution, hardware: "33 f/s", "1000 f/s" (never fps); "1920x1200 pixels @ 59 Hz"; "1080p resolution (1920x1080 pixels)"; "24′′"; "4 GHz", "16 GB of RAM"; physics in "5 pixels/s2" and "50 pixels/s"; speeds written "mm/s", "mm per second" and "mm/sec" (inconsistent).
- Counts: numbers that start a sentence are spelled out ("Fifty-six users played about 13,000 rounds", "Sixteen users were female and 40 male.", "Fifty-two were right-handed, 3 left-handed and 1 ambidextrous."). Elsewhere digits ("56 participants", "5 times", "3 angles"), but counts that structure the paper are words ("three main areas", "seven previous papers", "two primary metrics", "four workstations"). Compound adjective: "a 56-person user study".
- Ranges use hyphens: "aged 17-26 years", "(50-300 milliseconds)", "0-360 angle range", "38-150 mm/sec". Arithmetic is shown: "3 + (36 + 4 + 4) × 5 = 223 rounds". Design shorthand: "(4 delays x 3 intervals x 3 angles)", "5x shuffled".
- Descriptives: "(mean and median 20)", "had a mean of 3.5". No SDs. CIs appear only as error bars: "shown with a 95% confidence interval"; "Data points are still means with 95% confidence intervals."
- Tests: the prose names effects but gives no statistics ("there were significant main effects of delay, jink angle and jink interval, and significant interaction effects for delay-angle, and delay-interval"). The numbers live in Table 3 ("Factor | F value | p", with R-style p values "<2e-16"). No df, effect sizes or post-hoc tests; ANOVA details go to a footnote.
- Effect size is given as relative change: "decreasing 4-fold", "(40% difference)", "(up to 30% difference)", "Error rates increase more than 200%", "about a 15% degradation". Fits: "The coefficient of determination (R2)". Models are displayed equations, plus inline "T = a + (b + c × D)ID".
- "Significant" is also used loosely for a gap that was never tested ("the top 5% of the distribution significantly higher than the body"). Money: "$25 gift card", "90 billion U.S. dollars". The Oxford comma is inconsistent ("50, 49, 52, 53 and 48 milliseconds" vs "(8.3, 25, 75, and 225 ms)").
- Punctuation and citations: "(e.g., ...)" and "(i.e., ...)" always in parentheses with a comma. A spaced en dash marks asides ("two parameters for the target motion – turn frequency and turn angle"). Numeric ACM citations "[2, 4, 33]"; market sources by name and year "(DigiWorld, 2016)"; URLs in footnotes.
