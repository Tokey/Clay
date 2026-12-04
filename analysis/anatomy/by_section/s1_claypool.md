# Anatomy section 1 (study type and thinking process), claypool papers

### C-Conf-2009_perspective (claypool_first)
Perspectives, Frame Rates and Resolutions: It's all in the Game (C-Conf-2009_perspective)

- Study type: user study (within-subjects lab experiment). A custom-built game and a Visual Basic test harness are the instruments, not the contribution.
- Research questions / goals (verbatim hypotheses, [P5]): "We hypothesize that the impact of frame rate and resolution varies depending upon the action required by the game. Specifically, we hypothesize: 1) the fundamental action of shooting requires the user to react to game events in a short amount of time and is greatly impacted by frame rate; in contrast, 2) the fundamental action of navigating is more forgiving of delayed or inaccurate user response, hence is less impacted by frame rate; 3) resolution, while important for improving the appearance of a game, has relatively little impact on performance; and 4) hypotheses 1-3 hold across different game genres categorized by the perspective as identified by the camera angle and by the visual size of objects in relationship to the camera." Goal (inferred): extend FPS-only frame rate/resolution results to "many computer games" through a perspective taxonomy. The hypotheses are never revisited by number.
- Motivation chain:
  - Context: games "continue to drive innovation in multimedia", from desktop hardware to hand-held devices [P2].
  - Problem: hardware forces "a direct tradeoff between resolution and frame rate"; PC players tune "in an ad-hoc fashion until the game “feels” right", while console players cannot [P3].
  - Gap, tiered by interactivity: numerous video studies -> fewer interactive-multimedia studies -> "The few known studies [3, 5]" on games, all FPS only [P4]; "a quantitative understanding ... is missing" [P5].
  - This paper: four hypotheses [P5]; "a carefully designed user study" built on a perspective taxonomy plus isolated actions [P6].
  - Approach: Game Maker game with 6 levels (2 actions x 3 perspectives); the harness randomizes frame rate and resolution and logs score and opinions [P6, P15, P24].
  - Findings: frame rate dominates performance and playability, a “knee” at 15 frames per second, shooting slightly more sensitive, isometric easiest; resolution has no performance effect and only a non-significant upward trend in quality [P7, P34, P38, P59].
  - Implications: guide players' settings and purchases, hardware and device designers, game designers; game QoS "appears to be significantly different" from video [P1, P58, P62].
- Design decisions with their stated justification (decision | reason given | quote):
  - Perspective taxonomy (camera placement + change in object size) | generalize beyond one genre | "our approach allows generalization to many computer games" [P6]
  - Isolate two canonical actions that differ in deadline and precision | expected to differ in frame-rate sensitivity | "identification and isolation of fundamental gameplay actions" [P6]
  - Custom game with 6 parallel levels instead of a commercial title | repeatable, isolated tests | "to allow repeated testing ... for each game action (navigation and shooting) in isolation" [P15]
  - Normalize motion and firing (4 s to cross the room, 2 s full turn, 1 s to the sword, 500 msec between bullets) | fair comparison across perspectives | "normalized to ensure a fair comparison across the levels" [P15, P23]
  - Empty square rooms | movement not constrained | "to ensure that avatar actions were not especially restricted" [P16]
  - Sword at a fixed distance, decoys placed at random | constant difficulty | "to ensure consistency in the difficulty of the navigation action" [P18]
  - 500 msec minimum between shots | force aiming | "To encourage the user to aim before firing" [P19]
  - Shooting score = hits x accuracy | no reason given | "measured by the number of hits times accuracy" [P19]
  - Randomize level, frame rate and resolution inside each perspective block | avoid order patterns | "to minimize any coincidental effects from a particular pattern of display settings" [P27]
  - Two unscored practice ("dummy") rounds at the best settings | familiarization | "provided user with basic experience with the game" [P26]
  - 15 s rounds | no reason given | "Each game session was run for fifteen seconds" [P27]
  - Seat users one computer apart | reduce distraction | "to reduce distraction from adjacent people" [P29]
  - Plot only playability vs frame rate and quality vs resolution | each IV's "primary effect" | "only the playability versus frame rate and quality versus resolution analysis is shown" [P37]
- User study:
  - IVs and levels: frame rate 7, 15, 30 frames per second (only the top level, 30, is named in Method; the full set appears in Results text and Fig. 7/9 ticks); resolution 800x600 vs 1280x1024 (Fig. 8/10/11 ticks); perspective = first-person (linear), third-person linear, third-person isometric; action = navigation, shooting.
  - Design: within-subjects full factorial, 3 x 2 x 3 x 2 = 36 rounds per user (inferred: "twelve game sessions" per perspective = 2 actions x 3 frame rates x 2 resolutions). Perspectives were "executed sequentially" as blocks with random order inside each block; whether block order was counterbalanced is not stated.
  - Performance DVs: navigation = swords collected per 15 s round; shooting = hits x accuracy, "accuracy = hits ÷ total shots fired".
  - QoE DVs: after every round, playability and picture quality on 5-point radio buttons, "Worst (1)" ... "Best (5)", with the prompts "Rate the game playability:" and "Rate the picture quality:" (Fig. 5 UI).
  - N = 27 ("over 25" in the abstract); mostly CS undergraduates; 89% male; 74% aged 16-25; 60% play 6+ h/week; about a quarter casual, about half "hardcore or almost hardcore".
  - Recruitment: campus flyers, oral announcements in courses, email to student groups. Compensation: raffle of $25 Best Buy gift certificates; extra credit in select courses.
  - Session length: about 15 minutes per user, 15 s per round. Hardware: campus lab; Dell Precision 380, Pentium D 3.0 GHz Dual Core, 2 GB RAM, Dell 1907 flat panel, default 1280x1024; harness in Visual Basic, game in Game Maker v6.
  - Questionnaires: pre-study demographics (gender, age group, hours/week, gamer self-rating, optional email; Fig. 4); per-round opinion dialog headed "Game 1 / 38" (36 rounds + 2 practice, inferred).
  - Practice: two dummy rounds (one per action) at 30 frames per second and 1280X1024, preceded by control instructions; "No user performance data was collected". Exclusions, consent and IRB: not reported. The "qualitative user comments" the harness collected are never reported.
- Analysis actually performed and order of presentation:
  - Descriptives only: demographic percentages; per-condition mean score or rating with 90% confidence intervals; mean score by weekly-hours bin (bars, no CIs). No inferential test anywhere. "Statistically insignificant" means overlapping 90% CIs. Hours vs score is "generally correlated" with no coefficient given.
  - Order: 4.1 Demographics [P31] -> score definitions [P32] -> experience effect, Fig. 6 [X1] -> 4.2 Navigating: frame rate (Fig. 7), then resolution (Fig. 8) -> 4.3 Shooting: frame rate (Fig. 9), then resolution (Fig. 10), then an aside on CI width [P36] -> 4.4 Player Perception: playability vs frame rate (Fig. 11a, c), then quality vs resolution (Fig. 11b, d).
  - Each results paragraph: walk through the axes and data sets -> compare perspectives by CI overlap -> name the threshold (“knee”) -> give the size in score units -> offer one causal guess ("likely because").
- How claims are scoped, generalized and hedged:
  - Generality comes from the taxonomy ("many computer games can be classified as one of three types" [P13]); results are then stated universally: "This trend holds for all game perspectives and user actions." [P59]
  - Novelty and contrast words are strong: "first-of-its-kind study" [P59], "dramatically different" [P62], "remarkably different" [P7], "Across the board" [P62].
  - Mechanisms are hedged: "likely because" [P34], "perhaps because" [P60], "may account for" [P36]; every CI reading uses "suggesting" or "This suggests".
  - Ranges bound the claims ("resolutions from 800x600, a low-end computer setting, up to 1280x1024, a higher-end setting" [P59]); significance is claimed "for most of the data analyzed" [P7]; sample skew is treated as normal ("As is typical of CS undergraduates" [P31]), not flagged.

### C-Conf-2010_precision-deadline-mmsys (claypool_first)
Latency Can Kill: Precision and Deadline in Online Games (C-Conf-2010_precision-deadline-mmsys)

- Study type: model + measurement study (controlled bot-vs-bot experiments in a modified open-source game) with a system/implementation component (BZFlag source changes). Empirical follow-up to the authors' own position paper [3]. No human participants. MMSys 2010 full paper, 8 pages, two-column ACM, 7 references.
- Research questions / goals: no RQs or hypotheses are labeled. Verbatim goals: "This paper describes game genres and player actions and revisits the proposed precision-deadline model to provide a clear point of reference through which to view player actions. The paper also provides experimental data to support the proposed precision-deadline model." [P8]; "Our approach to evaluate and empirically validate our precision-deadline model (Section 4) and insights (Section 5) was to modify an open source, online game to allow for controlled precision-deadline experiments over a range of latencies." [P34]. The two "insights" work as hypotheses: "For a given game action, the higher the precision required the greater the impact of latency on performance." [P31]; "For a given game action, the tighter the deadline the greater the impact of latency on performance." [P33]. Inferred RQ: does latency hurt performance more for actions that need higher precision and have tighter deadlines?
- Motivation chain:
  - Context: network growth "has spurred the development of online games" and widened genre variety [P2].
  - Problem: on the best-effort Internet, bitrate and loss are handled, so delay "remains as the primary bottleneck for online game performance" [P3]; latency spans "10s of milliseconds into the 100s of milliseconds and even 1 second" [P4].
  - Narrowing: setup, synchronization and transition phases are immune and only play is vulnerable [P5]; demands differ across and even within genres [P6].
  - Gap: specific games have been studied, but "knowledge about the effects of latency on classes of games and about the effects of latency on different player actions is lacking" [P1]; the folk 100 ms threshold ignores genre [P13].
  - This paper: revisits the model from "our position paper [3]" and grounds it in a perspective-based classification (avatar/omnipresent x first/third person) [P7, P8, P14].
  - Approach: modify BZFlag so that tank size = precision, bullet speed = deadline, plus per-tank induced latency; "Hours of experiments" [P8].
  - Findings: smaller tanks and faster bullets "were generally more affected by latencies", but player variance can outweigh latency [P9].
  - Implications: game designers (latency compensation), network designers (QoS), players (connection choices) [P10, P60]; next step is latency compensation [P61].
- Design decisions (decision | reason given | quote):
  - Bots only, no humans | remove skill differences | "in order to decrease differences in performance that might be caused by differences in skill" [P45]
  - BZFlag as testbed | open source third person avatar game that is still played | "met our criteria for game selection" + "an average of 20 servers with 2+ players" [P35]
  - Score = kills - deaths | evenly matched bots score zero, so differences come from latency | "any observed differences in scores between players can be attributed to differences in latencies" [P36]
  - Precision = tank size; deadline = bullet speed | one game knob per model axis | "Smaller tanks are a smaller target requiring more precision to hit" / "Faster bullets reached their targets more quickly and so had tighter deadlines" [P39]
  - Bot firing threshold cut from 1/2 to 1/8 tank length | bots played poorly with small tanks | "produced better bot performance at all bullet speeds and reasonable performance even with small tank sizes" [P40]
  - Millisecond timer added | native timing too coarse (fidelity still bounded by the ~60 Hz engine) | "insufficient for our measurement purposes" [P41]
  - LatencyManager proxy lags only shot messages | real games detect collisions on the trusted server | "Since our intent was to explore the effects of latency for more typical game architectures, only shooting messages were lagged." [P43]
  - Six-hour 1v1 pilot tests | check the code changes first | "pilot tests used to validate our code changes" [P44]
  - 8 bots in 4 teams of 2 | enough action, uncrowded map, tournament norm | "Eight is also a common limit for online, FPS game tournaments." [P45]
  - Two-hour games | between-tank variance levels off by 2 h (Fig 12); short-vs-long trade-off | "Thus, two-hours was chosen as the test duration for all subsequent tests." [P47]
  - Binary increments around defaults | defaults assumed balanced | "Assuming BZFlag had been balanced for fair and fun gameplay in its latest incarnation" [P48]
  - Latency levels 0/100/500/1000 ms | each level tied to a meaning or a citation | "A latency of 500 milliseconds provides a measurable degradation for third person avatar games [5]." [P49]
  - Extreme combinations (0.25x, 4x) at 1000 ms | look for interaction | "in order to observe any compound effects" [P52]
- If a user study: not one (no humans). The bot-experiment equivalent: IVs = induced latency on one tank (0, 100, 500, 1000 ms; the other 7 tanks at 0) crossed with tank size (precision: 0.25x, 0.5x, default, 2x, 4x) or bullet speed (deadline: same multipliers). These run as two one-factor sweeps, plus a 2x2 of the extremes at 1000 ms (Tables 3-4). DVs: score (kills - deaths), with hit rate and shots fired also recorded; per-tank hit fraction is used to choose game duration; no QoE measure. Each condition is a separate 2-hour game, compared within the game against 7 unlagged bots in 4 teams of 2 (pilots: 6 h, 1v1; duration probes up to 12 h). Hardware: only "machines that more than met the modest hardware requirements" [P50]. Not reported: repetitions per condition, counterbalancing, exclusions. Not applicable: questionnaires, practice, recruitment, compensation.
- Analysis performed, in order (descriptive only): (1) pilot tables of Hit%, Kills, Deaths and Score (Tables 1-2, inside 6.2); (2) per-tank hit fraction vs duration with a line through the means, used to choose 2 h (Fig 12, 6.4); (3) factor table (Table 3); (4) Results: score vs latency by tank size (Fig 13), then by bullet speed (Fig 14), then the 2x2 extremes table (Table 4). Claims rest on the visual "fan" of lines and on the table corners. There are no tests, CIs, error bars or fitted parameters.
- Scoping and hedging: the verbs are "support" (abstract [P1], conclusions [P59]), "generally support" [P9] and "suggests" [P51]; only the intro says "validate" [P10]. Caveats: variance "can, at times, be more pronounced than the effects of latency itself" [P9]; the classification "really only provides tendencies" [P58]; "individual games may vary" [P22]. Method limits are stated inline in Methods: 15 ms fidelity [P41], shot-only lag [P43], assumed balance [P48]. The paper generalizes from 8 bots in one game to "online games" and three stakeholder groups, and never flags the gap between bots and humans.

### C-Conf-2014_cloud-games (claypool_first)
The Effects of Latency on Player Performance in Cloud-based Games (C-Conf-2014_cloud-games)

- Study type: user study (two independent within-subjects user studies, one per cloud game system), plus a comparison against normalized curves from earlier latency studies of traditional games. 5-page NetGames 2014 paper in IEEE two-column format, with Roman-numeral sections and lettered subsections (III-A, IV-C).
- Research questions / goals (inferred; the paper states no RQs or hypotheses): G1 "measure the objective and subjective effects of latency on cloud-based games" [P1]; G2 compare "the impact of latency on user performance in cloud-based games to the impact of latency on user performance in traditional network games" [P52]. Contributions are listed only in the conclusion: "1) specific results of the objective and subjective impact of latency on cloud-based game systems currently in use; and 2) comparison ..." [P52].
- Motivation chain:
  - Context: more powerful networks and popular games "has enabled cloud-based games as a new method for distributing and playing computer games" [P2].
  - Problem narrowed by ruling things out: bitrate is available and packet loss is tolerated, so "This leaves latency as the dominant network degradation" [P3].
  - Prior work: "numerous studies on the effects of latency and games", and "at least as many" on audio/video conferencing [P4].
  - Gap: "the lightweight client in cloud-based games cannot respond to user input in the same fashion as can a client in a traditional game", so genre effects "may be different"; "To the best of our knowledge, there has yet to be a scientific exploration ..." [P5].
  - This paper: two user studies (commercial OnLive, academic GamingAnywhere), "over 30 users" each, a third person avatar game, "with the users blind to controlled amounts of added latency" [P6].
  - Findings: performance "degrades directly" with latency, about "a 25% decrease" per 100 milliseconds; cloud games behave like first person games even though both test games are third person [P7, P49].
  - Implications: third person games "can generally tolerate up to 500 milliseconds", while first person games degrade at "as little as 100 milliseconds" [P7]; providers "must be aware of system latency for all games" [P53].
- Design decisions (decision | reason given | quote):
  - Manipulate latency only | bitrate needs are met and packet loss is tolerated [1] | "This leaves latency as the dominant network degradation that can affect a user’s experience playing cloud-based games." [P3]
  - Two systems, one commercial and one academic | not argued; differences between the studies are blamed on separate teams | "two different, independent research teams conducted the experiments" [P36]
  - Games that are easy to learn but unfamiliar | avoid learning/familiarity effects (implied, not stated) | "games that were easy to learn, but not likely to be frequently played by participants" [P35]
  - Neverball, which uses only the arrow keys | novices can play it | "making it relatively easy for even novices to understand the controls and play the game" [P24]
  - Fixed Crazy Taxi start position and traffic, so games last about 1 minute | pilot studies | "so that each game took about 1 minute, based on pilot studies" [P16]
  - Latency levels for each system | pilot studies | "Based on pilot studies, seven different latencies were chosen" [P19]; "Based on pilot studies, six different added latencies were chosen" [P29]
  - Repeat 0, 75 and 150 ms in the OnLive study | no reason given | "Values of 0, 75 and 150 milliseconds were repeated to provide 10 trials total." [P19]
  - Split added latency evenly between uplink and downlink | no reason given | "with the added latency split evenly between the uplink and downlink" [P19]
  - Level seven of the "easy" set; 800x600 at 50 frames/s | pilot studies | "Based on pilot studies, we chose level seven from the “easy” Neverball level set." [P25]; "Pilot studies indicated the server could render and stream Neverball at 50 frames/s" [P27]
  - Use GamingAnywhere's ready-made Neverball configuration | the system supplies it | "We used the Neverball configuration files provided by GamingAnywhere for our user study." [P26]
  - Change the order of latency groups across users (GamingAnywhere) | counterbalancing is implied but never named | "in order of one of the six combinations of these groups" [P31]
  - Combine the 7-point items into one QoE score | follows a prior method | "combined into a quality of experience metric (QoE) as in [12]" [P40]
  - Rescale performance to 0-1 and overlay earlier exponential fits | lets the paper compare games and game classes | "user objective performance results are normalized from 0 (worst) to 1 (best)" [P47]
  - Show tolerance as a gray band, not a line | the threshold is fuzzy | "(hence the gray color and the rectangle shape rather than a line)" [P47b]
- User study details:
  - OnLive / Crazy Taxi. IV: added latency 0-150 ms in 25 ms steps (7 levels; 0, 75 and 150 repeated, giving 10 trials) on top of about 50 ms baseline. DVs: points earned, plus per-trial 7-point opinions (1 worst, 7 best) combined into QoE [12]. Within-subjects with NO counterbalancing: every user got one hand-shuffled order, "0, 50, 25, 75, 150, 100, 125, 75, 0, and 150 milliseconds" [P19]. N = 49. Recruitment: mass email, posters, Psychology Participant Pool (course credit). Compensation: refreshments plus a raffle for a $50 Visa gift card. Session length not stated (5-minute practice plus 10 trials of about 1 minute). Hardware: OnLive console and game pad, 65” LCD TV, MacBook Pro (OS X 10.9.2, i7 2.3 GHz, 4 GB) running Dummynet, campus 10 Gbit/s LAN with about 1 Gbit/s to the Internet. Demographics (gender, age, major, game experience) and per-trial ratings on an iPad via Qualtrics. Practice: 5 minutes with no added latency. No exclusions reported.
  - GamingAnywhere / Neverball. IV: added latency 0, 33, 66, 100, 150, 200 ms on a baseline under 1 ms. DVs: time to goal (in-game timer), plus per-trial 5-point items (1 worst, 5 best), one of them an explicit QoE question. Within-subjects with partial counterbalancing: a practice round at 0 ms, then the groups {33, 66}, {100}, {150, 200} in one of six group orders. N = 34. Recruitment: mass email and word of mouth. Compensation: a raffle for a $75 Newegg.com gift card. Session about 10 minutes. Hardware: Windows laptop server (i7 2.4 GHz, GTX 675M, 16 GB), Windows desktop client (i7 2.4 GHz, onboard graphics, 8 GB), 1 Gbit/s crossover cable, Dummynet on the server, 800x600 at 50 frames/s. Demographics: age, gender, game experience. No exclusions reported.
  - The paper never gives the question wording; scale and test notes sit in footnotes, and per-study detail is left to "the appropriate technical reports [10], [11]" [P37].
- Analysis actually performed, in order: IV-A demographics as percentages per study -> IV-B subjective: OnLive mean QoE with standard error bars and a linear regression (R2 about 0.92); Neverball Friedman test (p=0.002), then mean rank of QoE with standard error bars (R2 about 0.86) -> IV-C objective: OnLive points (R2 about 0.87), Neverball time (R2 about 0.70) -> definitions of game perspective (first and third person avatar, omnipresent) -> performance rescaled to 0-1 and overlaid on earlier exponential fits (Fig. 8) -> how traditional game classes rank -> the cloud result -> the "We surmise" explanation. OnLive always comes before GamingAnywhere. There is no statistical test for the OnLive data or for either performance measure, and no slopes or equations, although the intro states the 25%-per-100-ms figure.
- How claims are scoped, generalized and hedged: results from two third person games are generalized to "cloud-based games" in the abstract and conclusion. The only scoping is "Two third person avatar games are studied" [P52] and future work with "other genres" [P54]. Nearly every number carries "about". Fit quality is described in words ("almost linear", "somewhat linear", "a more modest 0.70"). The explanation is marked as a guess with "We surmise" [P50], and the novelty claim is hedged with "To the best of our knowledge" [P5]. The headline shifts from "about a 25% decrease" [P7] to "by up to 25%" [P53]. The caveat that the two studies differ opens with "Note," [P36].

### C-Conf-2015_twitch-tv (claypool_first)
Measurement-based Analysis of the Video Characteristics of Twitch.tv (C-Conf-2015_twitch-tv)

- Study type: measurement study. Short IEEE GEM 2015 conference paper: 4 pages including references; Claypool plus two undergraduate co-authors, whose IQP report is cited as [10]; about 2,000 words, 25 paragraphs, 5 figures, 0 tables, 11 references.
- Research questions / goals: no RQs stated. Verbatim goals: "In order to better understand the characteristics of live streaming systems, we analyze Twitch.tv, currently the most popular live streaming service." [P5]; "This work seeks to complement previous live streaming characterization by confirming select previous results and filling the gap in live streaming knowledge with video characteristics." [P23]. Inferred questions: (a) how does the live-stream count vary by hour and weekday/weekend, and has it grown since 2011/2014? (b) are VoD lengths heavy-tailed? (c) which resolutions, frame rates and bitrates do popular streams use?
- Motivation chain:
  - Context: "inexpensive, yet powerful end-user devices" -> user-generated content -> live streaming (YouTube, Twitch.tv) [P2].
  - Problem: planning "online infrastructures and network management" requires understanding these emerging systems [P3].
  - Gap: VoD has been studied thoroughly [2], [3]; "relatively fewer studies for live streaming systems [4]–[7]"; frame rate and resolution have never been measured [P3], [P5].
  - This paper: crawl Twitch.tv in January 2015, chosen for its size (1.5 million broadcasters a month, 1.8% of U.S. peak traffic) [P5].
  - Approach: an hourly Scrapy crawler on the Twitch API plus a stream analyzer run on the top-10 streams twice a day [P12]-[P15].
  - Findings: time-of-day/day-of-week correlation (confirming earlier work) and about twice as many streams as in 2014; VoD lengths look heavy-tailed; 720p/1080p dominate; about 40% of streams run at 60 f/s [P6], [P24].
  - Implications: "capacity planning, management of streaming networks, the design of new live streaming systems"; adds to Internet traffic self-similarity [P20], [P23].
- Design decisions with their stated justification:
  - Twitch.tv as the target | largest live game-streaming service, large traffic share | "Twitch.tv already ranks fourth in the U.S. for peak Internet traffic, accounting for 1.8% of all traffic during peak hours [9]."
  - Fresh data (Jan 2015) | the systems change quickly | "frequent analysis is needed in order to represent and understand current behavior and ascertain trends."
  - Add frame rate and resolution | never analyzed before | "Our analysis describes live streaming characteristics that have not been analyzed, including frame rates and frame resolutions."
  - Compare each result with past work | reproducibility | "comparison with past results for reproducibility, one of the main principles of the scientific method"
  - Crawler built on Scrapy | only "open source", Python | "an open source Web crawler built in Python, which we modified to obtain information from the Twitch.tv API"
  - Third-party stream analyzer | to get per-stream video data | "In order to gather technical information about an active stream, we used a stream analyzer"
  - Top-10 streams by viewers, at 4 p.m. and 11 p.m. | no reason given | "the analyzer was used on the ten most popular streams (based on number of viewers) twice a day"
  - Log-log CCDF for VoD lengths | makes the tail visible | "shown in its complement (a CCDF) with logscale axes to allow for clearer examination of the tail"
  - Tail judged by eye against a stated criterion, no fit | stated test | "The definitive test for a long-tailed distribution is that the steepness of the slope in the graph does not increase in the extreme tail."
  - Extra fields moved to the student report | space (implied) | "Analysis of the additional data can be found in our full report [10]."
- If a user study / measurement study: not a user study (no participants, IVs or questionnaires). What was measured: hourly counts of live streams and VoDs plus every VoD length (crawler); resolution, frame rate and bitrate per stream (analyzer). Also collected but not analyzed: encoding, broadcast delay, timestamps, viewers, VoD views, game name [P16]. Tools: Scrapy (Python) on the Twitch.tv RESTful API, and the r-1.ch analyzer; both URLs are footnotes. Period: Jan 1-23, 2015, called "about one month". Repetitions: hourly crawl; analyzer on 10 streams x 2 per day. No N is ever reported (inferred: about 552 crawls, at most about 460 stream samples). Metrics: counts, median, mean, max, %. All times are U.S. EST.
- Analysis actually performed: descriptive statistics and plots only, no tests. Order: (1) aggregate: stream count by hour for a "representative" weekday vs weekend (Fig. 1), then growth vs 2011/2014; (2) VoD-length CCDF (Fig. 2): median and max, compared with YouTube and earlier live durations, then the heavy-tail and self-similarity argument; (3) per stream: resolution histogram (Fig. 3) plus mean bitrate by resolution; (4) frame-rate CDF (Fig. 4); (5) bitrate CDF (Fig. 5), compared with 2014. Aggregate first, then individual streams; 3 of the 5 figure discussions include a dated prior-work comparison.
- How claims are scoped, generalized and hedged: novelty is hedged ("to the best of our knowledge"). The heavy tail is hedged in the intro and results ("appear to be", "may contribute", "By visual inspection ... appears") but stated flatly in the conclusion ("are heavy-tailed"). The causal guess uses "likely because". Top-10 samples are generalized to "live streams" / "almost 95% of all Twitch.tv live streams", although the intro and conclusion do say "the most popular streams". 23 days are rounded to "about one month". No limitations are discussed.

### C-Conf-2016_delay-action-ism (claypool_first)
On Models for Game Input with Delay - Moving Target Selection with a Mouse (C-Conf-2016_delay-action-ism)

- Study type: user study + model (regression model fit to the study data), plus a small measurement component (base-delay calibration with a 1000 f/s camera). IEEE ISM 2016 conference paper; 6 sections, 10 figures, 2 tables, 9 numbered equations, 10 footnotes.
- Research questions / goals: no explicit RQs or hypotheses. Inferred: (1) how does input delay change the time to select a moving target with a mouse; (2) does target speed interact with delay; (3) can an analytic, Fitts-like model predict mean selection time from delay and speed. Stated goal: "Our work takes a step towards providing such a model." [P6]; plan: "To model user input and delay, we: 1) developed a game ... 2) conducted a user study ... and 3) analyzed the results" [P31].
- Motivation chain:
  - Context: real-time game actions "can suffer when the computer responses lag behind player input"; example of aiming a virtual weapon at a moving target, hurting score and QoE [P2].
  - Problem: compensation techniques exist [1], but "an understanding of how latency affects fundamental player actions in games is needed" to choose among them [P3].
  - Gap 1 (top-down): game studies "may obfuscate important system details, making it difficult to pertain to other games and to analytic modeling" [P4]; Fig. 1 draws the dichotomy.
  - Gap 2 (bottom-up): user-input studies [8]-[10] "have not focused on game actions ... nor ... on delay ranges present in networked games" [P6].
  - This paper: wants a model "as far reaching and robust as Fitts’ Law [8]" for game actions under delay, but claims only "a step towards" it [P6].
  - Approach: custom game (Puck Hunt) isolating one action and controlling target speed and delay; user study with "over 30 participants" [P7].
  - Findings: selection time "increases exponentially with delay"; speed matters only at high delay (interaction); QoE shows "a pronounced linear decrease" [P7]; model is exponential in delay with a delay x speed interaction term [P8].
  - Implications: low-delay systems can model speed linearly, Internet games exponentially [P67]; skill "may dominate the effects of delay" [P71]; results apply most directly to cloud games [P72].
- Design decisions with their stated justification:
  - Custom game, single action | isolate the action under controlled delay | "allows for the study of a single user action with controlled amounts of delay" [P32]
  - Moving 2d target selected with a mouse | common across PC genres | "is common to many PC game genres, such as first person shooters (FPS)" [P33]
  - C++/OpenGL/Angel 2d engine | low software latency | "to minimize the latency inherent in the software" [P34]
  - Three target speeds | speed as difficulty | "Effectively, these speeds create levels of difficulty." [P35]
  - Delay set dense to 200 ms, sparse above | mirror real network ranges | "explore in detail delays up to 200 ms (common in many broadband networks and systems)" [P35]
  - Delay on all mouse movement and clicks for the whole round | no reason given | "added to all mouse movements and button clicks for the duration of the round" [P35]
  - 5 repetitions per combination, fully shuffled | none stated (order effects implied) | "the entire set of combinations is shuffled into a random order" [P35]
  - QoE asked once per combination, not every round | none stated | "Exactly once for each combination of delay & speed" [P36]
  - Forced rest every 30 rounds | fatigue | "to allow the user to rest/regain concentration" [P37]
  - Measure base delay and add it to all delays | prior evidence it matters | "Since such base delays have been shown to be significant [20]" [P42]
  - Split users by self-rated skill | skill is a confound | "one confounding effect to any model of target selection is the skill of the user" [P48]
  - Exponential model with interaction term | plot curvature + speed effect only at high delay | "This points to important interactions between speed and delay to incorporate into a model." [P51]
  - Normalize to 0-1 and subtract base delay | comparability with the authors' prior game curves | "In order to make our data comparable to the previously published results" [P62]
- User study:
  - IVs: added delay (Table Ib), "0 to 400 milliseconds" [P7], i.e., 100-500 ms total after the measured 100 ms base; 11 levels inferred from Fig. 4 (25 ms steps to 300 ms total, then 400, 500; mean 245 matches "d = D−245") and 11 x 3 x 5 = 165 rounds. Target speed (Table Ia): 3 levels, "150 to 450 pixels/second" [P7].
  - DVs: performance = selection time (s), mouse clicks to select, hit fraction (1/clicks); QoE = one responsiveness rating "1 (low) to 5 (high)" per delay & speed combination [P36].
  - Design: within-subjects; every combination 5x in fully random order (no counterbalancing scheme); 165 recorded rounds per user [P41]; about 5280 performance observations and 1056 ratings ("over 5000" / "over 1000" [P74]).
  - N and recruitment: "Thirty-two users" [P45]; ages 18-26 (mean and median 21); 23 male, 8 female, 1 unspecified; mean PC-gamer self-rating 3.6/5; half played 6+ h/week; "volunteers solicited through WPI email lists", "raffle for a $25 gift card" [P38].
  - Session: scripted brief, IRB consent, chair/monitor adjustment, mouse hand of choice, demographics + gaming-experience survey, then play; 2 unrecorded practice rounds; rest of at least 20 s every 30 rounds with countdown; "about 15 minutes" total [P41].
  - Hardware: windowless lab, fluorescent lighting; Dell PCs, Intel i7-4790 4 GHz, 4 GB GeForce GTX 960, 16 GB RAM, Windows 7; 24" Dell U2412M LCD 1920x1200 at "59p Hz" [sic]; game fullscreen 1920x1080; target 100 px, cursor 25 px diameter.
  - Base-delay testbed: LED on a breadboard wired to the mouse button, Casio EX-ZR200 filming at 1000 f/s, manual frame counting, 5 repetitions (93, 99, 101, 101, 112 ms), rounded to 100 ms.
  - Questionnaires: pre-survey (demographics, gaming hours, PC-gamer skill 1-5); in-game single QoE item. Exclusions: none reported. Skill groups 6/15/12 sum to 33 vs N = 32 (unexplained).
- Analysis actually performed (in order): demographics [P45] -> selection time vs delay by speed (Fig. 4), vs speed by delay (Fig. 5), vs delay by skill (Fig. 6), all means with 95% CIs -> regression on standardized data (Table II): adjusted R2, F, p, term significance [P54]-[P56] -> clicks vs delay (Fig. 7) and hit fraction vs UT 2003 (Fig. 8) -> normalized performance against the authors' prior game-perspective curves (Fig. 9) -> QoE vs delay (Fig. 10) -> Discussion: Hoffman, Jagacinski vs Hoffmann, Brady (correlation -0.88), then limits (target size, skill) and applicability (cloud vs traditional games). No ANOVA or t-tests; the plots carry the argument.
- Scoping and hedging: "a step towards" framing at both ends [P6], [P74]; Analysis hedges curve shape ("perhaps exponential" [P47]; "possibly a linear, but more likely an exponential" [P51]) while Abstract/Intro state it flatly ("target selection time is exponential with delay" [P1]); disagreements with prior models are explained by differing delay ranges ("may be because" [P58], [P66]; "likely because" [P64]); ranges qualified ("for the range of target speeds tested" [P47]); model scoped to tested target size and resolution [P69]; generalized to "all forms of input delay", then narrowed to cloud vs traditional network games [P72].

### C-Conf-2018_bbr-prime (claypool_first)
BBR’ - An Implementation of Bottleneck Bandwidth and Round-trip Time Congestion Control for ns-3 (C-Conf-2018_bbr-prime)

- Study type: system/implementation + measurement study. All work is in ns-3 simulation: validation against the spec and against published Linux BBR graphs, then a BBR’-vs-CUBIC performance comparison. WNS3 2018 workshop paper, 8 pages, ACM two-column, 3 authors (Claypool, WPI; Chung and Li, Verizon Labs), 12 references. It is the short version of a TR with the same title [7]; the code is in a git repo [6]. No human participants.
- Research questions / goals: none are labeled. Verbatim goal: "This paper presents our design, implementation and evaluation of BBR’, an implementation of BBR for ns-3." [P6]. Inferred: (1) can BBR be added to ns-3 as an ordinary congestion-control module with minimal core changes? (2) does BBR’ behave like BBR (spec; published results [3])? (3) how does BBR’ compare with CUBIC on wired and 4G LTE paths?
- Motivation chain:
  - Context: TCP "was developed for traditional wired networks in an era with limited network resources (low bandwidths and small router queues)" [P2]. Its two core assumptions (loss means congestion; fill queues to find the limit) do not fit wireless loss or today's large queues.
  - Concession: TCP "has proven adaptable"; CUBIC is "today’s dominant congestion control algorithm for TCP" [P2].
  - Candidate: BBR [2, 3] sends at the bottleneck rate, with "the potential to offer higher throughputs" and "lower queuing delays"; Google has deployed it [P3].
  - Gap 1 (evidence): "BBR has not been thoroughly vetted"; it is "yet to be evaluated over 4G LTE wireless" [P4].
  - Gap 2 (tooling): "there is not yet an implementation of BBR for ns-3", so ns-3 "cannot be brought to bear on evaluating, and potentially improving, BBR" [P5].
  - This paper: BBR’, a separate ns-3 module that changes only the sender [P6].
  - Findings: BBR’ behaves like BBR. Against CUBIC it shows "similar throughputs, but with dramatically lower round-trip times" [P7].
  - Implications: easy "to deploy and test" [P76]; five extensions are listed as future work [P78-P82].
- Design decisions (decision | reason given | quote):
  - Separate congestion-control module (TcpCongestionOps subclass) | reuse every existing TCP mechanism and layer | "allowing full compatibility with all the existing TCP mechanisms (e.g., connections, retransmissions, and flow control)" [P6]; "without requiring special code" [P28]
  - Sender-side changes only | matches BBR | "BBR’ only requires changes to the sender side, not to the network nor to the receiver side" [P6]
  - Minimal ns-3 core patch | leave ns-3 intact | "designed to avoid modifications to the existing ns-3 code base as much as possible" [P30]
  - Virtual Send() hook at the top of SendDataPacket() | lets the CC module act before every send (bandwidth bookkeeping) | "performs appropriate congestion actions before sending" [P31]
  - Make BytesInFlight() public | needed for the DRAIN exit test | "so that BBR’ can decide when to exit the DRAIN state" [P34]
  - Pacing by "hijacking" sends into a queue drained by an ns-3 timer | the spec makes pacing mandatory | "Packet pacing, as required by the BBR specification [4], requires a somewhat more substantial change" [P35]
  - Validate first on a single bottleneck with known parameters | behavior can be checked against expectation | "align with expectations, giving some confidence in the implementation" [P56]
  - Re-create three published Cardwell et al. scenarios side by side | compares the simulation with real-world BBR | "BBR’ in simulation performs similarly to BBR in the real world" [P7]
  - Validate the steady state (PROBE_BW) only | target flows spend most of their time there | "long-lived, throughput intensive flows (BBR’s target) by far spend most of their time in this state" [P56]
  - CUBIC as the baseline, using Levasseur et al. [10] | CUBIC is dominant, and ns-3 has none built in | "Since ns-3 does not come with a built-in version of TCP CUBIC" [P62]
  - Wired server-router-client topology | the canonical case | "the canonical congestion scenario of a network constrained by an interior bottleneck of a router" [P59]
  - 60-packet router queue | about one BDP | "The router queue size of 60 packets is about the bandwidth-delay product." [after P61, PDF only]
  - Stationary UE swept over distance | covers a range of LTE channel conditions | "In order to analyze performance over a range of 4G LTE conditions" [P70]
- System/measurement study details (not a user study: no participants, questionnaires or QoE measures):
  - Built: the ns-3 module TcpBbr plus BBR’ state objects, and an ns-3.27 patch to tcp-socket-base.cc (tcp_pacing_struct, m_pacing_packets, m_pacing_event, SendDataPacketReal(), PacePackets()): "about 75 new lines of code to 3 different files" [P30]. Version v1.7 is the one evaluated [P57].
  - Testbed/tools: ns-3 only (LTE models: eNodeB, PGW, UE). Hooks record RTT estimates, BW estimates and protocol states; traces give queue occupancy and throughput [P43].
  - Validation workloads: one bulk download over 10 Mb/s, 22 ms RTT, a 100-packet queue, for 12 s [P43]. Re-creations of [3]: 10 Mb/s, 40 ms RTT steady state (700 ms window) [P50]; doubling to 20 Mb/s at 20 s [P52]; halving from 20 to 10 Mb/s at 40 s [P54].
  - Evaluation workloads: wired ds 10 ms, dc 1 ms, bs 150 Mb/s, bc 20 Mb/s, 1000-byte packets, 60-packet queue; one bulk flow, BBR’ and then CUBIC, first 3 s plotted [P60-P62]. LTE: UE at 5 km [P67]. Distance sweep from 0 m to over 20 km, one 5-second bulk download per protocol per distance [P70-P71]; footnote 6: nothing was delivered at 22 km.
  - Metrics: throughput (Mb/s), queue occupancy (packets), RTT (seconds), bytes inflight (kB), delivery rate, estimate vs ground truth, time per state, mean throughput, average RTT vs distance. Repetitions: one run per condition; no seeds or variance are reported.
- Analysis performed, in order (descriptive and visual only): state-time table -> Fig 3 estimate-vs-truth time series (top, then bottom) -> three side-by-side visual replications (Figs 4-6) -> 4.5 summary -> wired panels left to right (throughput, queue, RTT; Fig 8) -> LTE at 5 km (throughput with two means, then RTT; Fig 10) -> LTE vs distance (throughput, then RTT; Fig 11) -> agreement with a real-world LTE study [11]. Every results paragraph follows: what the graph shows -> similar or different -> mechanism ("due to", "since", "owing to"). There are no tests, CIs, error bars or models.
- Scoping and hedging: "Preliminary" appears twice in the abstract and once in the conclusion. Results are scoped to "some wired and 4G LTE wireless scenarios" [P1]. Validation is "giving some confidence" and "helps validate" [P56]; the two protocols "generally behave the same" [P53, P55]; "about" appears 17 times. The PROBE_BW-only limitation is conceded and defended in one sentence [P56]. Missing eNodeB queue data is acknowledged and inferred from RTT [P67]. Generalization leans on the authors' own road measurements [11] [P74]. Even so, "significantly lower" [P1] and "dramatically lower" [P7] have no statistics behind them.

### C-Conf-2021_csgo-lag-21 (claypool_lab)
Lower is Better? The Effects of Local Latencies on Competitive First-Person Shooter Game Players (C-Conf-2021_csgo-lag-21)

- Study type: user study (within-subjects, 43 experienced CS:GO players, contactless at-home "lab brought to the participants") + small measurement study (base system latency filmed at 1000 f/s) + system/implementation piece (custom EvLag input-delay tool for Linux).
- Research questions / goals: no formal RQs or hypotheses. Gap (verbatim): "But how much small reductions in local latencies benefit competitive players is not known." [P1]. Aim (verbatim): "To investigate how low amounts of system latency affect competitive First-Person Shooter (FPS) gamers" [P28]. Inferred: (a) effect of 25-125 ms total local latency on accuracy and score; (b) effect on QoE; (c) whether a high-precision weapon (sniper) suffers more than a low-precision one (automatic); (d) whether latency changes play style. Verbatim (e): "to asses whether good players are skilled with both weapons or if, instead, players tend to specialize" [P75].
- Motivation chain:
  - Context: games are "one of the world’s most popular forms of entertainment"; growth, prize-pool and viewer statistics, each cited [P2].
  - Problem: latency "makes games less responsive, degrading player performance and hurting the quality of experience", so serious gamers buy fast mice and monitors [P3].
  - Gap 1: "faster is better" is only conventional wisdom; network-latency studies are confounded by latency compensation and mix network with local latency [P4].
  - Gap 2: input/action studies do not show how effects "translate to game performance" [P5]; "there have not been studies of local latencies on complete games" [P6].
  - This paper: COVID-era user study that hand-delivers instrumented laptops to 43 screened CS:GO players [P8], targeting competitive FPS players because they care most about low latency [P7].
  - Findings: 10 ms less latency gives 0.8 percent accuracy and 1.2 score points ("about an extra kill per game") and ~5 percent better QoE, though players "could not really tell the difference" [P9].
  - Implications: inform gamers' purchases, developers, researchers and models; also applies to low-latency cloud streaming [P80, P82].
- Design decisions with their stated justification (decision | reason | quote):
  - Lab brought to homes; 11 identical laptops hand-delivered contactless | COVID closed campuses; equal conditions | "instead of bringing participants to the lab, brought the lab to the participants" [P29]
  - High-end Aero 15 laptop + G502 mouse | lowest base latency, leaving room to add delay | "to assess “best case” latency conditions while allowing room for emulating slightly higher latencies" [P30]
  - Film base latency externally at 1000 f/s, 10 repetitions; add 25 ms to every reported latency | report the latency users actually had | "To provide for accurate assessment of the latencies user experienced" [P31]
  - Custom EvLag adds 0/25/50/75/100 ms to all mouse and keyboard input | latencies above the base, sub-ms timing | "In order to test the effects of latencies above the baseline 25 ms" [P32]
  - CS:GO played offline | esports title, large player base, no network confound | "so as to remove the confounding effect of uncontrollable network latencies from the study" [P35]
  - Deathmatch free-for-all vs 20 bots at "2 - hard" | individual skill rather than team strategy | "the focus of this study is on the effects of latency on individual player tactics" [P36]
  - Bots instead of human opponents | relative effects should transfer | "the relative effects should be similar since the latency affects the ability to aim and shoot" [P36]
  - Small, most popular map (Mirage); fixed 4-minute rounds | maximize combat | "A small map was desired to limit the need for the player to explore and wander and to maximize combat." [P39]
  - AK-47 vs AWP, 2 vs 3 sessions | precision contrast; the sniper fires less often | "to get more action data (shots fired) for the sniper" [P46]
  - One-click "Play" harness runs every condition, survey and log archive | prevent user error | "with minimal instructions so as to reduce user error" [P40]
  - Latency-free practice round per weapon (discarded); breaks of at least an hour | familiarity; fatigue | "To allow users to get familiar with the map and the weapon" [P49]; "to avoid fatigue" [P48]
  - Two pilots; settings locked; screening by hours played; 40-mile radius | tune procedure; identical conditions; delivery | "since customizations that deviated from our settings create a difference in test conditions between users" [P79]
- If a user study:
  - IVs and levels: total system latency, 5 levels (25, 50, 75, 100, 125 ms = measured 25 ms base + 0-100 ms added); weapon, 2 levels (AK-47 automatic rifle, AWP sniper rifle). Both within-subjects.
  - DVs: performance = accuracy ("shots hit divided by shots fired") and score ("score = 2 × kills + assists"), mined from CS:GO and EvLag logs; play style = shots per minute and movement (W/A/S/D presses per minute); QoE = 4 items after every round.
  - QoE items (5-point discrete Likert, 1-low to 5-high): Q1 "I was frustrated by the round" (GEQ [23]); Q2 "The delayed reactions of the round annoyed me" (TLX [18]); Q3 "How well I did was completely due to me" (Attribution [11]); Q4 "Rate the responsiveness of the round" (Survey [37]). Composite = Q1 and Q2 flipped, equal-weight mean.
  - Order: latencies "randomly shuffled" within each 5-round session (each latency once per session); weapon order fixed (sessions 1-2 AK-47, 3-5 AWP), so weapon is not counterbalanced.
  - N and recruitment: 43 of 248 respondents, via University email lists + screener (PC experience, prior CS:GO, >= 100 h CS:GO and/or high FPS self-rating, within 40 miles); 42 male / 1 female; 12-45 years; 70-5000 CS:GO hours (mean 664, SD 827); IRB approved; "$75 USD Visa gift card".
  - Session: ~30 s reaction-time test (10 clicks, Javascript in Chrome), then 5 sessions x 5 rounds x 4 min = 25 rounds, "100 total minutes of gameplay"; ~25 min per session (30 min in Limitations); breaks of 1 h or more; post-study demographics survey; proctor on call by message/phone.
  - Hardware: Gigabyte Aero 15 (i7 9750H, 16 GB, RTX 2070, 1920x1080 at 240 Hz), Logitech G502 (1 kHz polling), Ubuntu 20.04 / Linux 5.4; base latency 25.2 ms (SD 2.8; Casio EX-ZR100 at 1000 f/s, 10 trials), "the lowest of 5 gaming systems we tested".
  - Practice/pilots/exclusions: 1 latency-free practice round at the first session with each weapon (discarded); two pilots (3 then 4 friends/family); removed 3 of 430 reaction trials (> 700 ms) and 17 of 1075 rounds with truncated logs.
- Analysis actually performed and order of results: demographics table + boxplots (Table 4, Figs 3-4) -> data cleaning -> mean (SD) performance table (Table 5) -> simple linear regressions of the 5 condition means on latency: accuracy per weapon (Figs 5-6), score per weapon (Figs 7-8), weapons pooled (Figs 9-10), each with R2, p and a per-10-ms take-away, then summary Tables 6-7 -> QoE per item by weapon (Fig 11, CI overlap read by eye) and composite QoE fits (Figs 12-13) -> play-style means with CIs (Figs 14-17, no fit reported) -> per-user normalized scatter plots with Pearson R (Figs 18-19). No ANOVA, no per-participant tests.
- How claims are scoped, generalized and hedged: bots-to-humans transfer limited to "relative effects" [P36]; misfit flagged ("may not follow this same linear trend") [P63]; causes of trends and exclusions marked "possibly"/"perhaps" [P58, P59, P73, P74]; one scope sentence, "The results apply to local latencies, typical of high-end to mid-range personal computers.", then an extension to low-latency cloud streaming [P82]; practical weight argued from game facts, not statistics ("often less than a single point separates the scores of top CS:GO players") [P65]; threats (home setting, team play, gender skew, locked settings) confined to Limitations [P76-P79].

### C-Conf-2022_game-stream-imc-22 (claypool_lab)
Measurement of Cloud-based Game Streaming System Response to Competing TCP Cubic or TCP BBR Flows (C-Conf-2022_game-stream-imc-22)

- Study type: measurement study (comparative black-box network measurement of three commercial cloud game streaming systems through an Internet-connected testbed with a controlled bottleneck; no human participants). Running header: Xiaokun Xu and Mark Claypool, IMC '22, ACM two-column.
- Research questions / goals: no RQs or hypotheses are stated. Stated goal [P26]: "Our goal is to assess the response and recovery for the cloud-based game streaming systems considering congestion arising from both network capacity limits and competing traffic, and explore the difference in adaptation when facing TCP Cubic versus TCP BBR flows."
  - Inferred: RQ1 how fairly do Stadia, GeForce Now and Luna share a bottleneck with one TCP Cubic vs. TCP BBR flow across capacities and queue sizes; RQ2 how fast does each contract when the flow arrives and re-expand when it leaves; RQ3 what happens to QoE indicators (loss, round-trip time, frame rate).
- Motivation chain:
  - Context: cloud plus high-capacity networks "have created the emerging market"; "$865.8 million USD in 2021", growth "48.2%" [14] [P2].
  - Problem: server-side game processing keeps the client light but brings "increased traffic" and "added round-trip latency"; bitrates "can cause congestion, degrading player quality of experience and impacting co-located network traffic" [P3].
  - Gap 1: per-system traffic studies exist, but "lacking are comparative aspects across systems, especially how cloud-based game streams respond to congestion" [P4].
  - Gap 2: prior congestion comparison was "only for TCP Cubic" while BBR "has gained traction"; response/recovery speed is "missing in previous work" [P5].
  - This paper: "a direct comparison of their bitrates over time and impact on network congestion" vs. TCP Cubic and TCP BBR "over a range of network conditions" [P6].
  - Approach: "a novel methodology" (scripted play, interlaced runs, "15 runs for each test condition") [P6].
  - Findings: similar constrained bitrates; the fairness ranking of the three systems changes from Cubic to BBR; small queues worsen unfairness, large queues slow response/recovery [P7].
  - Implication: results "should be useful to better plan for, and hopefully deter, resulting network congestion" [P74].
- Design decisions (decision | reason given | short quote):
  - Stadia, GeForce Now, Luna | popularity | "based on their current and likely future popularity for game players" [P23]
  - Chrome as client for all three | fairness | "we use Chrome as the game client for a fair comparison across systems" [P23]
  - One game common to all (Ys VIII) | availability, fairness | "we sought a game that could be played on each system to allow for a fair comparison" [P24]
  - Scripted bot gameplay | streamed visuals depend on player actions | "thus providing identical, repeatable gameplay conditions across runs and across platforms" [P25]
  - Capacities 35/25/15 Mb/s | above / at / below measured unconstrained bitrates (Table 1) | "Based on these rates, we tested 3 network conditions" [P36]
  - Queues 0.5x/2x/7x BDP | rule of thumb plus buffer bloat | "shallow, at about one-half the BDP" ... "bloated, at about 7x the BDP" [P27]
  - RTT equalized to ~16.5 ms with netem delay | equal comparison | "For equal comparison across systems, our router adds 4.5 ms round-trip delay to Stadia" [P34]
  - 3 min before / 3 min with / 3 min after the TCP flow; gameplay-only traces | pilot steady state | "Our pilot studies determined 3 minutes of gameplay provided for a steady state" [P35]
  - Bottleneck validity checks | campus link and iperf | "our campus network is not the bottleneck" [P33]; "We verified a solo iperf flow can saturate the link" [P36]
  - Striped run order, system in innermost loop | Internet drift | "we stripe across game service to keep system comparisons as temporally close as possible" [P41]
  - 15 runs per condition over ~48 h | sample size, time of day | "to provide for a large sample" [P6]; "accounts for any time-of-day affects" [P42]
  - Fairness window 220s-370s | skip transient | "deliberately not computing the bitrates during the initial response to congestion" [P47]
  - Adaptiveness = max-normalized response + recovery time, 1-SD convergence rule | one comparable score | "to normalize the results" [P53]
  - Frame rate only with competing flow; loss tables offloaded | no-flow case near 60 f/s; space | "so only frame rate analysis with competing TCP flows is presented" [P64]; "can be found in our technical report [31]" [P60]
- Measurement study:
  - Measured: game downstream bitrate (Wireshark on router, "computed every 0.5 seconds"), iperf TCP throughput (Wireshark on client), loss rate, RTT (ping client to game server), client frame rate (presentmon).
  - Testbed: Windows 10 Pro PC (Intel i7 eight-core @ 2.0 GHz, 64 GB RAM, 1 Gb/s NIC, 1920x1080 60 Hz LED monitor) with Chrome 98.0.4758.102; Alienware iperf client/server (i7-4790K @ 4 GHz, 16 GB, Ubuntu 20.04 LTS, kernel 5.4); Raspberry Pi 4 router (tc, netem, tbf); 1 Gb/s switch; campus uplink (>900 Mb/s down, >200 Mb/s up per M-Lab); servers on U.S. east coast.
  - Workload: Ys VIII scripted 9-minute session; bulk-download iperf TCP flow (Cubic or BBR v1.0) from 185s to 370s.
  - Design/repetitions: 3 systems x 3 capacities x 3 queue sizes x 2 TCP variants, 15 iterations each (810 runs implied, never stated); ~48 h over two consecutive weekdays, March 2022.
  - Metrics: bitrate (Mb/s); normalized bitrate difference (fairness, -1 to 1); response time C and recovery time E (s); adaptiveness A (0 to 1); loss rate; RTT (ms); frame rate (f/s).
- Analysis and presentation order: 4.1 mean-bitrate time series with 95% CI shading, 25 Mb/s only (Fig 2) -> heatmaps of normalized bitrate difference for all 9 capacity x queue cells (Fig 3); 4.2 definitions (response/recovery time, adaptiveness formula, fairness) -> adaptiveness-vs-fairness scatter with per-system ovals (Fig 4); 4.3 QoE indicators: loss (text only), RTT (Tables 3-4), frame rate (Table 5). Purely descriptive (means, SDs, CI shading, visual reading); no hypothesis tests.
- Scoping and hedging: explicit scope "our focus is on a comparison of congestion response, not necessarily the quality of the individual connections" [P34]; qualifiers "generally", "mostly", "about", "slightly", "in some cases"; mechanisms tied to protocol design ("This difference is explained by the BBR protocol") or hedged ("likely because"); QoE impact borrowed from cited models ([1], [24]); generalization limits deferred to Section 5 (one game, three systems, drop-tail queue, indicator-level QoE, throughput fairness, single bulk flow).

### C-Conf-2022_nav-chi-22 (claypool_lab)
The Impact of Latency on Navigation in a First-Person Perspective Game (C-Conf-2022_nav-chi-22)

- Study type: user study (30 users; within-subjects, 3 local x 3 network latency conditions in a custom two-player "Hide and Seek" game) + model (Weibull fits of hider/seeker interval CDFs). CHI 2022 full paper, group claypool_lab.
- Research questions / goals: no numbered RQs or hypotheses. Verbatim: "In order to assess the effects of latency on navigation in a first-person game, we built a custom game that isolates the navigation action" [P24]; "Our study allows comparison of player performance with local latency versus network latency in the absence of latency compensation." [P52]. Inferred: (a) how total latency changes navigation score and QoE; (b) whether local and network latency differ without compensation; (c) whether seeking and hiding are affected differently; (d) whether interval lengths can be modeled for later FPS simulation.
- Motivation chain:
  - Context: games/esports are huge (sales growth "10% or more", "$25 million USD" prize pools, 300 million viewers) [P2]; FPS is "one of the most popular" genres [P3].
  - Problem: local and network latency make FPS games "less responsive, degrading player performance and hurting quality of experience" [P3].
  - Method gap: whole-game user studies "can be expensive and time-consuming" and cannot cover all game configurations [P4].
  - Field's answer: study "individual game actions", which generalize; target selection is well studied and has analytic models [P5].
  - Gap: "the other first-person shooter action that has received little attention is navigation" [P6]; steering-law work lacks latency, opponents and keyboard locomotion [P6, P11].
  - This paper: custom Unity game isolating navigation, 9 latency conditions, 30 users, score / role-time / APM / MOS measures [P1, P24].
  - Findings: no local-vs-network difference; score and QoE fall linearly; seeking degrades but hiding does not; APM drops about 30% [P75, Table 3].
  - Implications: supports shooter-favoring lag compensation [P20, P60]; interval models can combine with target-selection models to simulate FPS play [P63, P72].
- Design decisions (decision | reason given | quote):
  - Custom game isolating one action | per-action results generalize | "isolated the action of first-person navigation in an environment akin to a first-person shooter" [P25]
  - Roles switch randomly every 2-6 s; hider exactly 20 s of each 40 s round | mimic FPS hunting/hunted dynamics | "means to capture the dynamics in a first-person shooter game where a player is both hunting ... and hunted" [P25]
  - 36 m square room with cube obstacles | FPS-like terrain | "to mimic maps in typical first-person shooter games where terrain can play a role in the combat" [P27]
  - Gaming mouse + 240 Hz monitor; base latency camera-measured (22 ms, SD 5) | low, known local latency | "so as to minimize local system latency and maintain consistency" [P29]
  - Local totals 25/100/175 ms via EvLag (adds 3/78/153 ms); network 0/100/200 ms via tc/Netem | typical PC and Internet ranges [21, 36]; comparability | "to allow for comparison with previous results" [P23]
  - One human control opponent; latency applied only to the participant | bots behave unlike humans | "Since realistic opponent behavior was deemed essential, ... we used the same human opponent for all users" [P38]
  - Single MOS item per round | fatigue; prior correlation with other items [30] | "we only asked the one question to avoid fatigue" [P39]
  - Pilot with 3 volunteers | tune round length, map, latencies, instructions | "to test the viability of the procedure and tune the study settings" [P35]
  - Settings and devices locked | equal conditions | "create a difference in test conditions between users" [P71]
  - Pool local + network into total latency | type parameter p = 0.36, KS p = 0.29 | "adds local latency and network latency together" [F5-text]
  - Weibull for interval lengths | CDF shape | "appear to be exponential, but with a heavy tail" [P64]
- User study details:
  - IVs: local latency (25, 100, 175 ms total) x network latency (0, 100, 200 ms) = 9 combinations, later analyzed as 9 total latencies (25-375 ms).
  - DVs: performance = score percent (points / 2000 x 100; 50 = even), seeker time and hider time (s per minute), actions per minute (WASD presses / 40 s x 60). QoE = one MOS item per round, "Rate the quality of the previous game round", Excellent/Good/Fair/Poor/Bad mapped to 1-5.
  - Design: within-subjects; conditions "randomly shuffled" (no Latin square); each combination 3 times = 27 rounds of 40 s, plus 1 practice round with no added latency ("This data was not analyzed.").
  - N = 30 (26 male, 4 female, 18-31 years); "solicited via university email lists" after a screener; IRB-approved; COVID masks and sanitizing; about 30 minutes; proctor present.
  - Compensation: raffle for a "$25 USD Amazon gift card" plus "playtesting credit for relevant classes".
  - Hardware: Alienware PCs, i7-4790K @4 GHz, 16 GB RAM, Intel HD 4600; 25" Lenovo Legion 1920x1080 at 240 Hz with FreeSync; Logitech G502 at 1000 Hz; Ubuntu 20.04 LTS, kernel 5.4; LAN client-server with authoritative server.
  - Other instruments: browser reaction-time test (10 clicks, averaged); post-questionnaire on weekly hours and self-rated skill (general and FPS, 1-low to 5-high). Exclusions: none reported.
- Analysis, in presentation order: Table 2 demographics -> Table 3 regression summary -> opponent-consistency regression over participant order (Fig 4, p = 0.54) -> local vs network: unified regression with a type parameter (p = 0.36) and two-sample KS test (D = 0.08, p = 0.29) (Fig 5) -> pooled score vs total latency (Fig 6) -> cross-study % comparison -> QoE (Fig 7) -> seeker and hider time (Figs 8-9) -> APM (Fig 10) -> Weibull fits + autocorrelation (Table 4). Every trend is a linear regression through condition means (R2, p), plotted with 95% CIs.
- Scoping and hedging: mechanisms flagged "possibly because" [P55, P62], "As a possible explanation" and "would appear to" [P60]; models useful only "Once validated" [P63]; linearity caveat given in-line [P57]; Section 6 limits generalization ("may not generalize", "the relative amounts may differ") then argues relevance back ("our results should still be relevant") [P69, P70].

### C-Conf-2023_frame-variation-chi-23 (claypool_lab)
The Effects of Frame Rate Variation on Game Player Quality of Experience (C-Conf-2023_frame-variation-chi-23)

- Study type: user study (33-person within-subjects lab study, 3 commercial PC games) + measurement study (PresentMon frame-time logs, high-speed-camera latency check) + model (linear regressions of condition-mean QoE on frame-time metrics). CHI 2023 full paper, claypool_lab group.
- Research questions / goals: no RQs or hypotheses stated. Verbatim goal: "This paper presents a 33-person user study that evaluates the impact of frame rate variation on users playing three different computer games." [P1]. Inferred: (1) does average frame rate predict QoE when frame times vary; (2) which variation metric (frame time SD vs. 90/95/99% frame rate floor) predicts QoE overall and per game; (3) what floor gives acceptable QoE.
- Motivation chain:
  - Context: games are a huge, growing entertainment form that drives hardware; "A key factor to the player experience is the frame rate" [P2].
  - Problem: a high average is not enough, since "variation in frame rates can degrade the player’s experience even while the average stays high" [P2]; variation is common on diverse PC hardware [P6].
  - Gap: video and game studies "have only examined the average frame rate, with no consideration for frame rate variation" [P5]; "there is no quantitative understanding" [P6].
  - Value: (1) players, (2) game developers, (3) computer system developers, plus cloud game streaming [P7].
  - This paper: within-subjects study; variation induced by CPU-bound Python "counters"; 60 Hz and 120 Hz targets; MOS + acceptability after every 1-minute round [P15-P36].
  - Findings: average is a poor predictor (R^2 0.74 / 0.16); frame time SD fits overall means (R^2 0.99) but not per game (R^2 -0.95 to 0.63); 95% floor as percent of target fits both (R^2 0.97; 0.82-0.93 per game) [Sec. 4, P70].
  - Implications: thresholds (floor ~42% almost always acceptable, ~83% always acceptable); a practitioner recipe; HCI researchers should measure variation, not just the average [P59-P62].
- Design decisions | reason given | quote:
  - Three games differing in camera and input | QoE effect "may depend upon the visuals ... and type of player input" | "we chose three games for study that vary along these dimensions" [P16]
  - High-end PC | stable base condition, representative of gamers | "providing for high stable frame rates for the base condition" [P18]; "represents a state-of-the-art PC" [P19]
  - Measure local latency (camera, 5 repetitions) | show the base system is responsive | "low, as is typically desired by gamers" [P20]
  - 60 Hz and 120 Hz targets | typical now vs. future high end | "60 Hz is a typical update rate for many game engines and monitors and 120 Hz helps assess higher-end game systems" [P21]
  - Variation via CPU-bound Fibonacci counters | controllable competition for the CPU | "By controlling the number of counters ... different amounts of frame rate variation can be observed" [P22]
  - Levels calibrated by a pilot (3 volunteers) | tune variation, round length, rounds, instructions | "The pilot study results helped adjust the amount of frame variation induced" [P25]
  - Perceptual anchors for levels | span just-noticeable to barely playable | "a “noticeable” condition where the counters cause frame rate variation that is just noticeable to players" [P26]
  - More counters for Rocket League | game load differs | "due to differences in gameplay and the game’s processing load" [P26]
  - Three "chaos" (time-varying) conditions | mimic load-driven variation | "meant to provide frame rate variations that arise due to varied gameplay load" [P27]
  - Favor familiar, regular players | no reason given | "favoring participants that played games regularly and had played our three games" [P28]
  - Self-paced rest between rounds | fatigue (implied) | "allowing the users to rest as long as needed" [P30]
  - Pool 60/120 Hz for SD; normalize floor to % of target | metric independent of target rate | "To make frame rate floor independent of the frame rate, the frame rate floor is normalized" [P50]
  - Per-game model checks | games differ in QoE (ANOVA) | "We use these differences as motivation to assess ... the QoE for individual games" [P41]
  - No player-adjusted settings | equal conditions across users | "we did not allow any changes to the computer settings" [P67]
- User study:
  - IVs/levels: game (Rocket League, Valorant, Strange Brigade; Table 1) x target frame rate (60 Hz, 120 Hz; capped with RTSS) x variation condition (7 per target): "perfect" (0 counters), "noticeable", "mid", "severe" (constant, game-specific counter counts in Table 2) and 3 "chaos" (random switching every 1-2 s between lowest/highest counts; every 0.25-0.5 s; every 4-6 s across all counts).
  - DVs: QoE only. Post-round pop-up survey: MOS "Please rate your experience" (text box, 1.0-5.0 numeric entry, labels Excellent/Good/Fair/Poor/Bad) and yes/no "Is the experience acceptable?". Predictors from PresentMon frame times: frame rate average, frame time SD (ms), 90/95/99% floor (f/s and % of target). No in-game performance analysed.
  - Within-subjects; order of games, base frame rates and counter conditions "randomly shuffled" (no Latin square); all rounds at one target rate before the other; one game finished before the next.
  - N = 33 (26 male, 6 female, 1 unspecified; 18-26 years; gamer self-rating mean 3.6 of 5); familiar: 22 Rocket League, 19 Valorant, 0 Strange Brigade.
  - Recruitment: university email lists + familiarity screener; IRB approved; dedicated on-campus lab; proctor present.
  - Compensation: "$15 USD Amazon gift card" plus playtesting class credit for many.
  - Session: about 60 minutes; 1-minute rounds; 45 rounds each (3 games x [1 practice + 14]); self-paced rest.
  - Hardware: RTX 2080, i9-11900K @ 3.50 GHz, 32 GB RAM, Windows 10 Pro; Logitech G502 (12k DPI, 1000 Hz); 25" Lenovo Legion 1920x1080 @ 240 Hz, FreeSync, 1 ms; local latency 17.7 ms (SD 2.3 ms).
  - Practice: one round per game, no counters, discarded. Pilot: 3 volunteers. Final questionnaire: demographics, playing time, "rate your experience as a gamer" (1-low to 5-high). Exclusions: none reported.
- Analysis performed, in presentation order: (1) Table 3 demographics, mean (SD); (2) per-game QoE box plots, M/SD, one-way ANOVA, Bonferroni pairwise t tests (Fig 6); (3) per-condition mean QoE with 95% CIs vs. frame rate average + linear regression, R^2 per target rate (Figs 7-8); (4) vs. frame time SD pooled, equation, per-game R^2 (Figs 9-10); (5) vs. 95% floor in f/s (Figs 11-12), as % of target (Fig 13), per game (Fig 14), 90/95/99% compared (Fig 15), models (Table 4); (6) fraction acceptable per QoE rating with 95% CIs and n (Fig 16), thresholds projected onto the floor model (Fig 17).
- Scoping and hedging:
  - Predictors framed as "can be an effective predictor" / "appears to be"; the per-game failure is "may not be accurate", with a guessed cause ("may be because ... perhaps").
  - Explicit range limit: "applicable to the range of frame rates we tested, so 60 Hz to 120 Hz" [P59]; extrapolation "should be done cautiously".
  - Generalization: "likely pertain to other human-computer interactions" [P62]; separate Limitations section: CPU-only load, one hardware setup, male/college sample, 3 genres, unfamiliar game, home setups, fixed settings.

### C-Conf-2024_frame-variation-mmsys-24 (claypool_lab)
User Study-based Models of Game Player Quality of Experience with Frame Display Variation (C-Conf-2024_frame-variation-mmsys-24)

- Study type: user study + model. It pools four within-subjects lab user studies: S1 and S2 cloud-streaming, S3 a prior team's traditional-PC study [12], S4 traditional. The pooled data are used to fit and cross-validate regression models of QoE. Venue MMSys 2024; running header "Xu and Claypool".
- Research questions / goals: no RQs or hypotheses are stated. Verbatim goal: "To approach finding a robust model for predicting game quality with frame jitter that works across many game types and works for both traditional games and cloud-based streamed games" [P14]. Inferred: (1) which frame-jitter metric (AFR, FRF, IF, IM, FTSD) best predicts QoE across 11 games; (2) whether interrupt size or interrupt frequency matters; (3) whether a linear model is enough, and whether it over-fits.
- Motivation chain:
  - Context: games are a huge, visual medium, and frame rate is "a key factor impacting player experience" [P2].
  - Problem: a high average frame rate can hide variation that degrades experience [12]; cloud streaming adds network variation, and small playout buffers leave "residual frame jitter likely" [P2].
  - Prior work: video streaming equates buffering delay with playback interrupts; interactive-media studies show that interaction type matters [P3].
  - Gap: earlier models are "limited in their prediction ability for conditions not yet tested" [P1]; video work does "not apply to games" [P9]; cloud work does "not directly analyze QoE and frame jitter nor produce models" [P11]; the closest study [12] covers only 3 games [P12].
  - This paper: pools four user studies "differing in games, game systems, and method of inducing frame jitter" [P4].
  - Approach: testbeds that control frame delivery; short rounds with one QoE rating per round; linear regression on per-condition mean QoE; stratified 10-fold and leave-one-out cross-validation [P4, P68].
  - Findings: AFR, FTSD and IM fit well (R2 0.92, 0.92, 0.93), FRF reaches only 0.61 and IF 0.18; "playout interruption sizes matter while interrupt frequencies do not" [P1, P69].
  - Implications: one model serves both cloud and traditional games [P72]; guidance for players, game developers and system developers [P5, P74]; a delay vs. jitter trade-off for playout buffers [P73].
- Design decisions (decision | reason given | quote):
  - Pool four studies | more generalizable than any single study | "combined the data sets provide a base for more powerful, generalizable models ... than can be done by any one study" [P4]
  - Measure frame times at the display, not network jitter | covers both cloud and traditional games | "By focusing on the variation in the frame timings that the user experiences (versus, say, network packet delay jitter)" [P19]
  - Choose games by visuals, camera and interactivity | genre alone is not enough | "traditional classification of game genres are not sufficient for assessing game QoE [26]" [P16]
  - Dedicated lab with powerful PCs | only the controlled jitter is present | "powerful enough so as not to induce frame jitter save for the amount controlled" [P18]
  - Three jitter levels tuned in pilots | low = perceptible, high = tolerable | "perceptibility of each combination – that determines the low point – and maximum tolerance of each combination – that determines the high point" [P24]
  - Single MOS-type item | long questionnaires are impractical; industry precedent | "commercial cloud-based game streaming providers like Amazon Luna use a single MOS-type question, which we also employ" [P28]
  - Moonlight + Sunshine (S1, S2) | quality like commercial systems | "had a quality akin to commercial systems – streaming 60 Hz @ 1080p" [P36]
  - Bespoke Robot Rampage (S2) | one game with three cameras | "allowed the same game to be played with three different camera perspectives" [P39]
  - Open-source SuperTuxKart (S4) | the engine can be edited to inject sleeps | "(hence, our choice of an open-source game)" [P52]
  - Rounds of 30-60 s | long enough to judge the game | "Rounds lasting 30-60 seconds allowed for enough time for players to evaluate the interactivity and visual characteristics" [Table 2 text]
  - No per-game normalization | base-condition QoE means are 4.2-4.3 | "do not need to be normalized to an individual game baseline" [P56]
  - Linear rather than quadratic model | the gain is negligible | "the differences in adjusted 𝑅2 between Equation #2 and Equation #5 is minimal in all cases" [P67]
  - Stratified 10-fold CV | only 30 data points | "Since our sample pool is only 30 points (one for each jitter condition), to avoid imbalanced sampling" [P68]
- User study specifics:
  - IVs/levels: frame jitter at "three levels of frame jitter: low, medium, and high" for S1, S2 and S4 (Table 1 targets: interrupt frequency in interrupts/s, magnitude in ms). S3 instead has 4 CPU-load conditions ("perfect", "low", "mid", "high") x target frame rate (60 Hz, 120 Hz). Also game (11) and camera (S2: first-person, third-person, overhead). In total 30 jitter groupings (S1 10, S2 3, S3 7, S4 10).
  - Jitter induction: S1/S2 use netem on a Raspberry Pi 4 router with custom delay-distribution files; S3 runs CPU-bound Python Fibonacci counters; S4 inserts a sleep in the game loop.
  - DVs: QoE only, from "Please rate your experience" with a 1.0-5.0 numeric text box and the labels Bad, Poor, Fair, Good, Excellent. Frame times are logged with PresentMon [13]. Performance is not analyzed: "the primary focus in this paper is the relationship between QoE and frame jitter" [P31].
  - Design: within subjects. The order of games and conditions is "randomly shuffled for each participant", and all rounds of one game come before the next game. Each game is practiced first; pauses are allowed and participants may quit [P26, P29].
  - N/recruitment: "Over 130 participants" [P80] (per-study N appears only in Table 4). Students aged 18-26, mostly CS or Game Development majors, recruited through mailing lists and game-centric groups; IRB approved. S3 favored players familiar with its games [P48].
  - Pay/session: S1 $10, 50 s rounds, about an hour; S2 $10, 30 s rounds, about 40 minutes; S3 $15, 1-minute rounds, about 60 minutes; S4 a track of about 1 minute, pay not stated. Class credit "as appropriate".
  - Hardware: S1/S2 client and server are both Intel i7 eight-core @ 2.0 GHz, 64 GB, with a 1920x1080 60 Hz monitor on a Gb/s LAN (~1 ms RTT). S3/S4 use an Intel i9 + RTX 2080, 32 GB, Logitech G502 and a 240 Hz Lenovo Legion, on Windows 10 Pro.
  - Questionnaires: post-study gaming time and self-rated expertise ("rate your experience as a gamer", 1-low to 5-high); pre-screening familiarity. Exclusions: none reported (RR overhead is flagged but kept).
- Analysis and order: Table 4 demographics (mean, SD in parentheses) -> base-condition QoE check -> definitions of the 5 metrics -> Figure 5 panels a-e (mean QoE per grouping with 95% CI, overall linear trendline, overall + per-study R2) -> per-game adjusted R2 (Table 5) -> model forms (constant, linear, exponential, 2nd-order, 1st+2nd-order; Table 6) -> stratified 10-fold CV and leave-one-out MSE -> linear-model summary (Table 7, ordered by adjusted R2). No significance tests.
- Scoping and hedging: claims are tied to the tested range ("over the range of 11 games tested" [P4]; "within the tested range" [P70]). Causes are offered with "likely", "perhaps", "may be" [P56, P60, P61, P64], and generality with "should" [P1, P14, P19]. The system claim is "mostly independent of the underlying system" [P72]. Contradicting [12] is framed as a lesson about reproduction [P71]. Each limitation is paired with future work.

### C-Conf-2024_game-load-fdg-24 (claypool_lab)
Waiting to Play - Measuring Game Load Times and their Effects on Player Quality of Experience (C-Conf-2024_game-load-fdg-24)

- Study type: user study + measurement study (two studies in one paper), plus a model component (linear-regression QoE models). FDG 2024 conference paper (camera-ready, ACM two-column), claypool_lab group.
- Research questions / goals: no numbered RQs or hypotheses. Stated goal (verbatim): "This paper seeks to better understand game load times and QoE via a user study that assesses the QoE for users waiting for a game to load." [P5]. Inferred: (1) how much do game launch and level load times degrade QoE; (2) can QoE for untested games be predicted from load time plus visual content (SI/TI, scene changes, progress indicators); (3) which hardware component (CPU, GPU, storage) most reduces load times.
- Motivation chain:
  - Context: users routinely wait (download, Web page, video buffering); early studies set "a commonly agreed “acceptable” waiting threshold of about ten seconds" [P2], with degradation that "depends upon the application" [P2].
  - Problem: "Computer game players often face considerable wait times since the game needs to load before play can commence." [P3] Loading has two waits, game launch and level load (Figure 1).
  - Gap 1: how much feedback and load content "impacts player quality of experience (QoE) is not well-known" [P4].
  - Gap 2: "It is unknown how standard hardware upgrades, such as improved processor, storage device or graphics card, can decrease game load times." [P4]
  - This paper / approach: 12 popular games recorded as load videos, "re-encoding them to different lengths"; 54 familiar users each load 3 games in "our custom application"; then scripted load-time measurements on a component-swapping testbed [P5].
  - Key findings: "a marked decrease in QoE with increased game load times with results that vary from game to game"; "processor and graphics card have a significant effect on game load times, while storage device type less so" [P5].
  - Implications: "players and computer system developers may see benefits ... and better decide how to upgrade the systems" [P5]; the Discussion hands the main lever to game developers [P77].
- Design decisions with their stated justification (decision | reason given | short quote):
  - 12 popular games over 6 genres | familiarity + coverage | "based on their popularity to make it more likely participants in our sample pool would have some familiarity with them" [P26]
  - Record every load video on one reference PC | common baseline | "on the same PC in order to provide for a single point of reference" [P26]
  - Five scales 0.25-1.25, weighted toward faster | upgrades make loads faster | "our scales deliberately concentrate on decreasing load times from our reference PC since hardware trends tend to improve performance over time" [P27]
  - Shorten only non-animated portions | keep visuals intact | "in order to minimally distort the visuals" [P27]
  - Simulated loading (video + required clicks) instead of real games | control + reproducibility | "in order to minimize human errors and ensure reproducibility of the study" [P79]
  - Invite users familiar with at least 3 games; test their 3 most familiar | familiarity may shape ratings | "Since a user’s opinion of a game load’s time may depend upon their familiarity with the game" [P29]
  - Modest test PC but 240 Hz monitor + gaming mouse | app is light, I/O must be fast | "needing only processing akin to that needed for a streaming video player" [P31]
  - Screenshot-matching Python click scripts | survive game patches | "allows for relatively easy update to the script when a publisher’s game update changes the load sequence" [P60]
  - Always skip skippable screens | fastest possible load | "(i.e., the game loading is done as fast as possible)" [P61]
  - Offline/bot modes for multiplayer games | remove network confound | "so as not to have the load times dependent upon other player’s networks" [P68]
  - Swap one component at a time from a base system; 10 runs per load | isolate components; capture variance | "Each game load was executed 10 times in order to understand variation across runs." [P68]
  - Unified model keyed on reference-PC load time | generalize beyond tested games | "games that have not been tested (and may not have even been invented yet)" [P48]
  - Add SI/TI and hand-coded features | load time alone does not explain per-game differences | "the differences in QoE across games does not appear to be only based on game load times" [P51]
- User study: IVs = game (12; each user gets 3), load type (game launch, level load), scale (0.25, 0.5, 0.75, 1.0, 1.25 of reference length). DVs = QoE only, no performance measure: MOS "Please rate your experience" (typed 1.0-5.0, labels Excellent, Good, Fair, Poor, Bad) and yes/no "Is the experience acceptable?". Labelled "a between-subjects design" [P30] though load type and scale vary within subject (3 × 2 × 5 = 30 game loads per user). Order: games shuffled; launches before level loads; scales shuffled; no practice round reported. N = 54 (40 male; "17-24 years" [P39] but "18-22 years" [P80]); familiarity screener, university email lists; "$10 USD Amazon gift card" plus academic credit; under 30 minutes; IRB; proctor present. Hardware: Windows 10 Alienware, Intel i7-4790K @4 GHz, 16 GB RAM, Intel HD 4600; 25" Lenovo Legion 1920x1080 @240 Hz, 1 ms; Logitech G502, 12k DPI, 1000 Hz. Post-session demographics (weekly play hours, 1-5 gamer self-rating). No exclusions reported.
- Measurement study: Python scripts (button screenshots, poll every 0.5 s, at least 1.5 s between presses) plus Open Hardware Monitor sampling every second (< 3% CPU overhead); open-air testbed (Figure 6, Table 4); base = 10th-gen Intel i5 + Crucial MX500 SSD + AMD Radeon RX 5600XT; varied CPU (6th, 7th, 10th gen), GPU (integrated UHD 630 up to RX 5600XT), storage (BarraCuda HDD vs MX500 SSD); extra "state of the art" i9-11900K/RTX 2080 rig; 12 games × launch/level × 10 iterations (~6 h per round), fixed 1920x1080, March 2022; failed or patched games excluded per platform [P69]; averages use "9 iterations" [P72].
- Analysis actually performed and order of results: (1) demographics, Table 2; (2) QoE vs actual load time, Figure 2 scatter + linear trendline, Pearson R, slope per minute; (3) QoE vs scale, Figure 3 means + 95% CI + linear fits, R2; (4) fraction unacceptable vs QoE in 0.5-point bins, Figure 4, 3.5 threshold converted to 27 s / 33 s; (5) models: per-game (Figure 5), unified, +SI/TI, +scene changes/progress, combined, ranked by adjusted R2 and RMSE (Table 3); (6) hardware: per-game base load times (Figures 7-8), CPU/GPU % (Table 5), CPU generation, GPU, storage (Figures 9-11, bars + 95% CI). No ANOVA, t-tests or p-values; "statistically significant" means non-overlapping 95% CIs.
- How claims are scoped, generalized and hedged: bounded to the tested range ("Across the range of game load times studied (about 10 to 80 seconds)" [P84]; "appear linear over the range of times tested" [P76]); models only "have the potential to accurately predict QoE" [P5]; novelty hedged as "the first we know of" [P24]; ecological validity conceded ("is unknown" [P79]); advice softened ("would be advised", "likely have" [P75, P77]); explanations offered as possibilities ("may stem from", "could come from" [P76]).

### C-Conf-2025_reflex-qomex-25 (claypool_lab)
Reflex - An Open-source Tool for Measuring Human Reaction Times (C-Conf-2025_reflex-qomex-25)

- Study type: tool/demo (open-source Web tool) + dataset. The "IV EVALUATION" is only a descriptive secondary analysis of Reflex data pooled from 8 earlier user studies; no new study is run. QoMEX 2025 short paper, IEEE format (Roman-numeral sections, "Fig.", "Listing 1"), about 3 pages, 18 refs. The 8 source studies [11]-[18] are the lab's own earlier FPS/latency papers, each cited by full title.
- Research questions / goals: no RQs or hypotheses stated. Verbatim goals: "To address these shortcomings, this paper presents Reflex an open-source tool for measuring human reaction times." [P1]; "This paper also presents a dataset combining Reflex data previously gathered from eight user studies with summary analysis to illustrate use of Reflex." [P4]. Inferred: show how gamer reaction times compare with the general population and across studies (inferred).
- Motivation chain:
  - Context: games are a top entertainment form, and esports prize pools (about $25M) exceed those of traditional sports [P2]. The abstract opens with the lab's stock latency framing instead, though this paper never studies latency [P1].
  - Stakes: "even a few milliseconds can make the difference between winning or losing", so reaction time indexes skill and performance [P2].
  - Opportunity: lab user studies can measure reaction time, either in a demographics survey or during gameplay [P3].
  - Gap: existing tests are "not designed for research purposes" (not configurable, not standalone, no raw data) [P3], so reaction time is "not done in many user studies" [P1].
  - This paper: Reflex, written in basic HTML and standard JavaScript. It runs locally in any major browser and outputs raw data [P4].
  - Approach: pool Reflex data from 8 prior studies, take each user's mean, and draw a boxplot by study [P25, P33].
  - Findings: every study falls below the population norm of about 300 ms. The distributions are right-skewed, Studies 2-3 are higher (beginners), Studies 4-7 are about 220 ms, and overall reaction time is about 50 ms faster [P33, P37].
  - Implication: the tool is usable outside games. Future work could tie reaction time to spatial relationship for FPS/RTS games [P38].
- Design decisions with their stated justification:
  - Plain HTML/CSS/JS run from a local file | portable, no online dependence, raw data | "works on most Web browsers including Mozilla Firefox, Google Chrome, Apple Safari, and Microsoft Edge" [P4]
  - Random floating-point wait of 1-3 s (blue screen) | prevents anticipation | "randomized so users cannot anticipate the change." [P18] (plus footnote 1, truncated in extraction)
  - Early click = "bad" click; the round restarts and the count is kept in the output | data validity | "it is recorded as a “bad” click and the round is restarted" [P18]
  - Reaction time = mouse press-down time minus color-change time | definition only | "to get the reaction time: Tr = Td −Tc" [P20]
  - Configurable rounds, default 10 (constant defaultTestNum) | configurable for research | "Configuration of number of test rounds (default is 10)" [P14]
  - Output as a comma-separated text file, changeable in saveBtn.onclick | raw data for later analysis | "The output format can be adjusted by modifying the saveBtn.onclick event" [P24]
  - Code and dataset in public git repositories | reuse and further analysis | "available in the public git repository:" [P16]
  - Reflex given after consent, before the main game tests | no reason given | "after signing an informed consent, but before the main game tests" [P33]
  - Per-user mean as the summary statistic | for illustration only | "to illustrate one possible use of Reflex data" [P35]
- If a user study: this is not one (no new participants). System and measurement details instead:
  - Built: a three-part Web app (HTML for structure, CSS for layout/style, JS for functionality). One trial goes blue (random 1-3 s) -> brown (click as soon as possible) -> red (result: average, best, progress) [P18-P19].
  - Usage: the researcher sets defaultTestNum. For each participant: 1) proctor opens the HTML file 2) user reads the instructions 3) user clicks "Get started" 4) user does one test [P21-P22].
  - Metric: reaction time (ms) per round, plus a bad-click count; 10 rounds by default [P24].
  - Dataset: 8 prior studies. Per-study N appears only in the Fig. 2 tick labels (43, 30, 36, 39, 42, 38, 44, 38 = 310), while the text says "the 300 participants (mostly gamers)" [P37]. All 8 studies "solicited participation from game players", and some screened for experienced FPS players [P33].
  - Not reported: hardware, display refresh rate, mouse, browser timer resolution, compensation, session length, exclusions, or any check of timing accuracy.
- Analysis actually performed: per-user mean of samples -> boxplot by study (quartiles, median, min-max whiskers, white-circle means) -> purely visual, qualitative comparison; no inferential tests. Order: list of the 8 studies (full titles) -> where Reflex sat in each protocol -> computation -> "Figure 2 depicts" -> axes and glyphs -> "From the graph" population comparison + reason -> skew + reason -> higher Studies 2 and 3 + reason -> similar Studies 4-7 -> variance attribution -> "For instance" -> repository pointer -> caveat on other statistics.
- How claims are scoped, generalized and hedged: every number carries "about" or "around". Causal readings are offered after the fact without tests ("explained since", "explained by", "can be attributed to"). The gap is hedged with "likely because" [P1], and reaction time "can be a key determinant" [P1, P36]. Comparisons use graded words ("slightly skewed", "somewhat higher", "similar"). The mean is framed as "one possible use" [P35]. At the end the scope widens to "other studies where reaction time measurement is relevant" [P38].

### C-Jour-2013_dragonfly-projects (claypool_first)
Dragonfly - Strengthening Programming Skills by Building a Game Engine from Scratch (C-Jour-2013_dragonfly-projects)

- Study type: education (course design: a sequence of game-engine projects) + system/implementation (the Dragonfly teaching engine). The evaluation is descriptive and uses course grades and an end-of-course survey. Journal article in a Computer Science Education special issue on games. There is no experiment and there are no conditions.
- Research questions / goals: no RQs or hypotheses are stated. Stated goals are "the goal is for students to build a fully functional game engine from scratch" (P33), "Beyond developing the engine, the goal is for students to build games using the engine" (P39) and "strengthening programming was a major goal of the Dragonfly approach" (P117). The six numbered course objectives (P88) serve as the evaluation criteria. Inferred RQs: can juniors build a whole engine solo in one course, do they meet the objectives, and do they feel they learned more and got better at C++ (inferred).
- Motivation chain:
  - Context: by the end of second year, students know the foundations but have written only "hundreds of lines of code". They need projects that reinforce, connect and inspire (P1).
  - Lever: games are familiar and motivating ("over 90% of kids aged 12-17 playing computer games"), and "Educators can harness this passion" (P2).
  - Prior work: games already teach recursion, design patterns and software architecture (P3-P4).
  - Gap: "to the best of our knowledge there have not been systematic efforts for class projects where students build a game engine" (P4). Books give "pages of code that are unexplained and incomplete" (P7). Engine courses lack depth and lack "substantive evaluation of the merits" (P8).
  - This paper: projects that "lead students through building a game engine (named Dragonfly) from scratch, culminating in their creation of a game" (P9).
  - Evidence and findings: two offerings with "about 40 total students". Objective results (grades) show that students working solo can build a full engine. Subjective results (survey) show that students learn a lot and become "significantly stronger" C++ programmers (P10).
  - Implications: a book with source code for instructors is underway (P10, P125), and extensions and alternatives are discussed (P120-P121).
- Design decisions (decision | reason given | quote):
  - Build the engine in three phases (2A Egg, 2B Naiad, 2C) | an engine is "typically thousands of lines of code", juniors have written only “toy” programs, and a partial engine leaves students "unable to use their engine to make games" | "Break the development of the game engine up into three manageable sized phases" (P33-P34)
  - Use C++ | object-oriented languages matter for other courses and for industry, and engines are written in C/C++ | "nearly all game engines and engine-type development (e.g., database management systems and operating systems) is done in C/C++" (P35-P36)
  - Text-only 2d graphics via curses | real-time graphics "could easily dwarf the rest of the engine", and students spend too much time on art | "Text graphics (using curses), only requires about 350 lines of engine code" (P37-P38)
  - Two projects from the game programmer's side (tutorial game, own game) | the fun comes from making games, and making them cements the engine knowledge | "the “fun factor” motivating students stems from game development" (P39-P40)
  - Build the engine solo | gives deep understanding, and nobody can free-ride | "there is no way to “hide” behind a more experienced teammate" (P59)
  - Parts A+B give a working engine; due dates and points are staggered (2B earns a "B", 2C an "A") | robust code comes first, with headroom for top students | "much better have tested, trusted robust code that only implements part A and part B" (P56-P58)
  - Project 3 in pairs, with plan/alpha/final milestones | mirrors industry practice | "Like a typical large game development effort, the project is broken into several milestones" (P74-P75)
  - Pre-compiled fallback engine for project 3 | for students whose engine is not finished | "Under exceptional circumstances (e.g., both partners not completing project 2b)" (P76)
  - Two short exams | programming alone does not show conceptual understanding | "programming alone does not adequately reflect understanding of the concept" (P93)
  - Pool the two offerings | their grades were similar | "for all subsequent grade analysis the scores for the two offerings are combined" (P99)
- Classroom evaluation (the closest thing to a user study): no IVs (one condition, offerings pooled), so no within/between design and no counterbalancing. DVs are letter grades for the course and for each project, binned as completed (C or higher), good (B or higher) and excellent (A) (P100), plus survey ratings. N: Spring 2012 = 14, Fall 2012 = 24 (written as "about 40" in P10 and "over 35" in P123). Recruitment was course enrollment. Students were mostly juniors, "predominantly male (91%) and white (68%)" (P96), with about four prior programming courses, and about 1/3 had taken software engineering (P89). No compensation is mentioned. Length: one 7-week WPI term with 4 lecture hours a week and a reported mean of 15.9 h/week of total effort (P112-P114). Practice: the Project 1 tutorial serves as onboarding. Exclusions and response counts are not reported.
- Instrument: anonymous survey, filled in during class at the end of the term (P106). Seven items on 5-point scales, with only the endpoints labeled. Q1 overall quality (very poor-excellent). Q2 educational value of the assigned work. Q3 amount learned (much less-much more). Q4 hours per week (0-8, 9-12, 13-16, 17-20, 21+). Q5-Q7 are agreement items (strongly disagree-strongly agree) on building their own engine vs using a commercial one, text vs "real" graphics, and improved C++ skills. Q1-Q3 read like the university's standard course-evaluation items (inferred).
- System built: Dragonfly, a text-based (curses) 2d C++ engine with a game loop at a fixed rate ("e.g. 30 Hz", P63), singleton managers, observer-pattern events, sprites, collisions and a viewport. A typical student engine is "about 5500 lines of code, spread over 30 classes" (P46). Tools: Linux or Cygwin, gdb/ddd and Makefiles.
- Analysis actually performed: descriptive only, in this order. Enrollment (Table 2), then letter grades per offering (Table 3), then grades per project (Table 4), then completed/good/excellent percentages (Table 5). Next, each objective is mapped to those percentages (6.3). Last, survey items Q1-Q7 appear in questionnaire order, each as a percentage histogram with the mean marked and the mode named in the text. Mean hours use bin midpoints and "22.5 for the 21+ bar" (P114).
- How claims are scoped and hedged: the evidence is split into "Objective results indicate..." and "Subjective results indicate..." (P10). Nearly every interpretation is a "suggests" clause. The authors concede "While this is a subjective opinion, the results are encouraging" (P117) and add a caveat that WPI's 7-week terms are unusual (P114). An untested fix is flagged with "Although we have not tried it" (P119). Novelty is claimed only "to the best of our knowledge" (P4), and the evaluation is called just "some evaluation of the merits of the approach" (P31).

### C-Jour-2020_delay-motion-tomm (claypool_first)
The Impact of Motion and Delay on Selecting Game Targets with a Mouse (C-Jour-2020_delay-motion-tomm)

- Study type: user study + journal extension. Sec. 4 is the 56-person MMSys user study [11]. The new Sec. 5 is a survey-like comparative re-analysis of seven prior papers on delay and target selection. TOMM, Claypool first author.
- Research questions / goals: no numbered RQs or hypotheses. Goals are stated as a need (P4): "(1) provide a better understanding for game developers who need to design levels and choose target motion parameters to account for delay, (2) provide insights that will aid in developing and deploying delay-mitigation techniques for local systems and cloud-based games, and (3) construct or improve models of the effects of delay on player actions useful for game designers." Restated (P103): "Our three goals in this research were to provide a better understanding of delay for game developers, to inform the design of delay-mitigation schemes, and to construct models of the effects of delay." Comparative intent (P60): "help draw stronger inferences about the effects of delay on target selection where results align". Inferred RQs: how selection time and accuracy change with delay for force-based moving targets; how jink interval and jink angle change that; whether seven prior studies agree.
- Motivation chain:
  - Context: the market is "over 90 billion U.S. dollars by 2020", with "more than 2.5 billion computer gamers"; cloud games are resurging in 2020 (Stadia, xCloud) (P2).
  - Problem: network and local delay (local delay "of up to 240 milliseconds [20]") degrades time-sensitive actions, such as hitting a moving target (P3).
  - Remedies are partial: compensation techniques "are not effective for local delays nor can all of them be used for cloud-based games" (P4).
  - Gap 1: genre-level studies of commercial games "cannot tease out specifics on how delay affects individual game actions" (P5).
  - Gap 2: the moving-target delay model [12] was built "only for targets with constant velocity", but real games use force-based physics and abrupt turns (Halo, Battlefield, Madden NFL) (P6).
  - This paper: the custom game Juke! isolates selecting a realistically moving target and controls delay, turn frequency and turn angle; 56 participants (P7).
  - Findings: time and accuracy both degrade linearly with delay; frequent or sharp turns slow targets (easier to hit) but make them less predictable (slower to select) (P8).
  - Implications: cross-study support for a delay term in Fitts' law; super-linear delay effects for fast targets; path complexity as a new way to mitigate delay (P104-P108).
- Design decisions (decision | reason given | quote):
  - Custom game, not a commercial one | isolate one action; game engines hide details | "game design and game engines may obfuscate important system details" (P18)
  - Force-based motion with sharp turns (jinks) | realism common to many games | "Juke! uses complicated target motion common to many games" (P30)
  - 2D mouse selection | common to top-down shooters, FPS and MOBAs | "is common to many PC game genres" (P32)
  - Parameter combinations mapped to target archetypes | show the range is like real games | "fast, predictable targets (jink angle 0, jink interval 0)" (P39)
  - Green start circle every round | same starting position each round | "This situates the user’s mouse cursor at the same starting location each round." (P34)
  - Constant delay on all input, no jitter | local delay varies little | "input delay usually has much lower variance than does network delay" (P40)
  - 5 repetitions in a per-user random order | none stated | "shuffled into a different random order for each user" (P41)
  - 3 practice rounds (no delay, half acceleration) | familiarization (implicit) | "the results were not recorded" (P48)
  - Measure base delay and add it to every level | base delays matter | "Since such base delays have been shown to be significant [20, 35]" (P49)
  - Drop failed (off-screen) rounds in Sec. 4, reuse them as errors in Sec. 5 | <5% of rounds | "removed from analysis in this section, but are analyzed in Section 5" (P54)
  - Compare only papers that used a mouse | the usual device for competitive games | "often the input device of choice for many competitive games" (P61)
  - Keep a study run on CRT-era hardware | its delay was carefully measured | "their results should be independent of the underlying system" (P62)
  - Convert sizes to mm and speeds to mm/s; cluster close IDs | make studies comparable | "Hence, we cluster IDs that are close." (P82)
- User study:
  - IVs: delay (4 levels, Table 2(c); total 50-300 ms including the 50 ms base delay; Fig. 5 points at about 50/110/175/300 ms); jink interval (3 levels, Table 2(a); the text names 30 and 150 ms); jink angle (3 levels, Table 2(b); the text names 0, 90 and 360 degrees). No-turn and stationary rounds are also played at each delay.
  - DVs: selection time ("the elapsed time from the start of the round until the mouse button is clicked") and accuracy ("the distance from the mouse cursor to the target when the mouse button is clicked", in pixels). Failures are used only in Sec. 5. There are no QoE or subjective measures.
  - Design: within-subjects; every combination played 5 times, fully shuffled for each user; "3 + (36 + 4 + 4) × 5 = 223 rounds"; play "typically takes less than 15 minutes"; free pauses between rounds; 3 practice rounds (no delay, half acceleration, interval 150 ms, angle 90).
  - Participants: N = 56 (17-26 years, mean and median 20; 16 female, 40 male; 52 right-handed), recruited by University email and a Psychology class-credit pool. Compensation: a raffle for a "$25 gift card", a $25 gift card for the best score, and "1 extra point on an exam" for one author's class.
  - Hardware: Intel i7-4790 4 GHz, 16 GB RAM, GTX 960, Windows 10, Dell U2412M 24′′ LCD at 1920x1200 @ 59 Hz. Juke! is in Python/tkinter at 1920x1080 and 33 f/s; target force 5 pixels/s2, max speed 50 pixels/s, width 8 mm. Four workstations face the walls, with the experimenter in the center.
  - Survey: Qualtrics demographics and gaming questions, including a PC-gamer self-rating "(scale 1-low to 5-high)" and hours per week.
  - Exclusions: failed rounds only (<5%); no participants excluded.
  - Base delay: an LED on the mouse filmed by a 1000 f/s camera, repeated 5 times, gives 50 ms.
- Analysis, in presentation order: demographics -> metric definitions -> CDFs by delay (Fig. 3) -> means with 95% CI vs delay (Fig. 4; called "linear") -> grouped by jink angle (Fig. 5) -> the mechanism, shown with sample paths (Fig. 6) -> means vs angle (Fig. 7) -> grouped by jink interval (Fig. 8) -> a 3-factor ANOVA for each DV (Table 3, last).
  - Sec. 5: a fixed-format summary for each paper + Table 4 -> dimensions of comparison -> stationary targets: Fitts ID clusters with linear fits and R2 in the subcaptions (Fig. 9) and the MacKenzie-Ware model -> moving targets: time grouped by speed in mm/s (Fig. 10a), distance (Fig. 10b), errors (Fig. 11), path complexity (Fig. 12) -> mechanism -> boundary condition.
  - The conclusion gives numbers: "4-fold", "40% difference", "up to 30% difference", "up to 15% difference".
- Scoping and hedging: repeats "over the range of delays tested" (P8, P55, P111); uses tentative verbs ("We surmise", "this suggests", "appears linear", "The likely reason", "may be accounted for", "We estimate"); explains why its result differs from its own earlier exponential result by the delay range tested (P55); limits the path-complexity benefit to games with realistic physics (P102); turns findings into advice for designers; puts the sample limitation (university students) last in Future Work. Sec. 4 calls the trend "linear" but Secs. 5-6 call most data "super-linear", and the paper never reconciles the two.
