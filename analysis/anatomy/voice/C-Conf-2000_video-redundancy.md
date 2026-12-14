# Voice: Using Redundancy to Repair Video Damaged by Network Data Loss (C-Conf-2000_video-redundancy)
claypool_lab | 2000 | Proceedings of the ACM Multimedia Computing and Networking (MMCN) Conference
## A. Section by section
No headings are extracted except Abstract. Mapping follows the paper's own roadmap [P8]: Intro = P2-P8; Related work = P9-P17; Approach and user study = P18-P46; Overhead = P47-P54; Future work = P55; Conclusion = P56-P60.
### abstract
- Moves: problem: Internet multimedia suffers delay, jitter and loss, and loss "has the largest impact on quality" [P1]
- Moves: proposal: "we propose a new forward error correction technique for video" [P1]
- Moves: mechanism: "Our approach transmits a small, low-quality redundant frame after each full-quality primary frame." [P1]
- Moves: fallback: show the low-quality frame, not the previous frame or a retransmission [P1]
- Moves: evaluation: simulated MPEG loss, user studies, overhead [P1]
- Moves: findings: "We find that video redundancy can greatly improve" perceived quality [P1]
- Moves: cost: one number, overhead as a share of primary frames [P1]
- Sentence shapes: about 11 sentences, roughly 230 words. Openers "With rapid progress in both computers" [P1], "Since the Internet was designed" [P1], "In this paper, we propose" [P1]. Claims present, setup past ("we simulated"). Active, "we" and "this paper" as agents. Long, no parentheses, one number.
- Templates: "In this paper, we propose a new {technique} for {medium} that compensates for {problem}."
- Templates: "{Approach} transmits a small {secondary item} after each {primary item}."
- Templates: "A typical {overhead} will be approximately {x}% of {baseline}."
- Quotes: [P1] "In the event the primary frame is lost, we display the low-quality frame, rather than display the previous frame or retransmit the primary frame."
- Quotes: [P1] "a typical redundancy overhead will be approximately 10% that of primary frames alone."
### introduction
- Moves: context: new OS and protocols give "great opportunity" for multimedia [P2]
- Moves: scale: loss "can be extremely high on the Internet, often as much as 40%" with three citations [P2]
- Moves: tolerance: "multimedia applications can tolerate some data loss" [P2]
- Moves: prior audio work: "These techniques have proven to be effective for audio stream data loss" [P3]
- Moves: gap: video work covers scalability, concealment, retransmission, each with a limit [P3]
- Moves: own approach with figure pointer: "we apply an existing forward error correction technique used for audio" [P4]
- Moves: encoding and evaluation plan, with figure pointers [P6, P7]
- Moves: roadmap, one sentence per section, not semicolon-joined [P8]
- Sentence shapes: openers "Emerging new technologies", "Data loss in particular", "A small gap in a video stream", "To evaluate our approach, we first". Background present, own work present, one past-tense claim ("There has been much work"). 15-30 words. Hedged ("may not significantly impair").
- Templates: "{Medium} transmission on the {network} often suffers from {problem}, {problem}, and {problem}."
- Templates: "{Technique} has proven to be effective for {medium A}, but may have yet to be applied to {medium B}."
- Templates: "The remainder of the paper is as follows. In Section {n}, we {verb} {topic}."
- Quotes: [P2] "Data loss in particular can be extremely high on the Internet, often as much as 40%"
- Quotes: [P4] "A lost packet is replaced by the redundancy transmitted within the next packet."
### related work
- Moves: scope: "The goals of this section are to present related research in multimedia repair" [P9]
- Moves: rationale: "we build our work upon past research in audio over the Internet" [P10]
- Moves: taxonomy: sender-based versus receiver-based, with a figure [P10, P13]
- Moves: sender-based detail: passive coding (FEC, interleaving) versus active retransmission [P11]
- Moves: receiver-based detail: insertion, interpolation, regeneration [P14]
- Moves: other video work with a critique: "We seek to improve the quality of video streams" [P15]
- Moves: MPEG background and I/P/B frame dependencies [P16, P17]
- Sentence shapes: openers "There are two types of audio repair techniques" [P10], "Receiver-based repair techniques are also called error concealment." [P14]. Present tense throughout, including for cited work. Cited authors as subjects. 25-35 words, lists, acronyms in parentheses. Numbers as words only.
- Templates: "There are {n} types of {technique}: {A} and {B}, as depicted in Figure {n}."
- Templates: "{Author} et al. {present verb} {object} during {condition} [{cite}]."
- Templates: "{Technique} can serve for all types of {networks}, but it is not appropriate for {applications} that {constraint}."
- Quotes: [P10] "Receiverbase repair techniques rely only on information in the correctly received packets to ameliorate the effect of lost packets."
- Quotes: [P11] "The sender is not informed whether or not the loss is repaired."
- Quotes: [P15] "Kanakia et al. dynamically change the video quality level during network congestion [KMR93]."
### methodology or system
- Moves: purpose: "we simulate the effects of our technique on MPEG video streams in the presence of packet loss" [P18]
- Moves: baseline: repetition, with "the perceptual quality of the video may decrease" [P19]
- Moves: system: primary frames sent first, secondary piggybacked on the next primary [P20]
- Moves: fallback when both are lost: repetition, with "sudden stops and abrupt jumps may still exist" [P21]
- Moves: simulation steps as bullets, each opening with a sequencer ("First we break", "Then, we adjust", "Next, we adjust", "Lastly, we adjust") [P24-P34]
- Moves: encoding quality choice with a pilot-test reason [P35]
- Moves: user-study design: 22 clips, machines, a program, priming, ordering, slider, two weeks [P36-P39]
- Sentence shapes: procedure opens with the actor ("We wrote a Perl script" [P23], "We encoded the primary frames" [P35]). Setup in past ("The study was done" [P37]) and present ("We record the user information" [P38]). Numbers dense: rates, loss levels, clip counts.
- Templates: "We use a {technique} to compensate for the loss by {action} the {frame} received before the lost one."
- Templates: "We chose a quality level of {x} for the {type} based on pilot tests that indicated {users} could notice {effect}."
- Templates: "Since {constraint}, we {adjust} {parameter} by {method}."
- Quotes: [P25] "we simulate 5 fps by duplicating some the frames in the video stream and dropping others."
- Quotes: [P27] "Although the stream will be played out at 30 fps, the frame rate perceived by the user will be 5fps."
- Quotes: [P34] "it is impossible to play a B-frame without first receiving the frames it depends upon."
### results or analysis
- Moves: comparison: "we examine the data to compare the average scores" [P40]
- Moves: error bars: "We calculated a 95% confidence interval for each data point" [P40]
- Moves: headline effect as a percent: "We can see that the redundancy repair technique improves the quality of the video by 20%" [P41]
- Moves: anchor values in prose: no-loss score "is 72", 1% with repair "is 69" [P41]
- Moves: gap at 10%, then "there is no overlap between the confidence intervals" [P42]
- Moves: loss-pattern interpretation: "Note that the average quality increases" plus a reason [P43]
- Moves: frame-level explanation with figure and frame counts [P44-P45]
- Moves: consecutive loss: "Consecutive loss also makes redundancy less useful." [P46]
- Moves: overhead reframing, packet-count argument, per-type sizes with CIs, content comparison [P47-P54]
- Sentence shapes: openers "We can see that" [P41], "Figure 3.4 shows that" [P41], "Figure 3.4 plots the average quality scores" [P40], "Our research shows that" [P54]. Claims present, setup past. "we" as analyst, "users" as perceivers. Hedges beside plain claims ("seemingly", "in some cases", "very close").
- Templates: "{Figure} plots the average {measure} for {condition}."
- Templates: "With {x}% {condition} and no {technique}, the average {measure} is {v1}, while with {technique} it is {v2}."
- Templates: "{Result} falls within the confidence interval range of {baseline}."
- Quotes: [P41] "We can see that the redundancy repair technique improves the quality of the video by 20%"
- Quotes: [P42] "With 10% loss and no redundancy, the average quality score is 30, while the average quality score with redundancy is 49."
- Quotes: [P46] "For single losses, the redundancy can always be received and thus the loss can always be repaired."
### discussion
- Moves: consecutive loss restated as a limit on repaired video [P58]
- Moves: scope: "video redundancy is a reasonable repair method when the loss rate is under 20%" [P58]
- Moves: trade-off: "The advantage of video redundancy is that it improves video quality" [P59]
- Moves: cost: "Low quality frames need time and space to be read, multiplexed, transmitted, and extracted." [P59]
- Moves: design point and reduced option (repair only I- and P-frames) [P59]
- Sentence shapes: "It is unlikely that" [P58], "However, video redundancy is a reasonable" [P58]. Present tense, hedged with "unlikely", "reasonable", "can".
- Templates: "The advantage of {technique} is that it improves {measure}, while the disadvantage is that it adds {cost}."
- Quotes: [P58] "It is unlikely that redundancy will make significant differences in the presence of bursty loss."
### limitations
- No limitations section and no "our study has limitations" sentence. Limits appear as scope inside other paragraphs.
- Burst loss defeats repair: "the secondary frame might also not be able to reach the receiver" [P21]
- High loss excluded: "we focused our attention to loss regions where repair techniques may acceptably improve" [P30]
- Jitter and delay not measured: "there will be added delay during the display when one packet is lost" [P55]
### conclusion and future work
- Moves: restatement: "In this paper, we present a solution to ameliorate the effects of network data loss" [P56]
- Moves: key finding: "We find most single frame loss can be repaired by the redundancy" [P57]
- Moves: overclaim: "We conclude that video redundancy competely repairs the perceptual quality" [P57]
- Moves: overhead summary: "Results of the user study indicate that with the addition of about 10% overhead" [P60]
- Moves: contributions, semicolon-separated, with "and" before the last item [P60]
- Moves: future work as open questions: "can be an interesting issue for future research" [P55]; "is another area for further study" [P55]
- Sentence shapes: "In this paper, we present" [P56], "We conclude that" [P57], "Results of the user study indicate that" [P60]. Present tense, "we" as subject.
- Templates: "In this paper, we present a {solution} to {ameliorate} the effects of {problem} that {damages} {medium}."
- Templates: "{Analysis} can be an interesting issue for future research."
- Quotes: [P56] "In this paper, we present a solution to ameliorate the effects of network data loss that damages video stream."
- Quotes: [P57] "We conclude that video redundancy competely repairs the perceptual quality in the presence of single consequent packet loss"
## B. Results reporting
- Figure bring-in, step 1: a sentence before the number names figure and variable: "Figure 3.4 plots the average quality scores for the videos that have no consecutive loss." [P40]
- Figure bring-in, step 2: "We can see that" states the effect with a number [P41]
- Figure bring-in, step 3: anchor values come from prose, not the plot: "the average score for 0% loss ... is 72" [P41]
- Figure bring-in, step 4: comparison with error bars: "Figure 3.4 shows that the average score for 1% loss with redundancy repair falls within the confidence interval range" [P41]
- Figure bring-in, step 5: interpretation: "Users can easily notice the degradation in quality from the seemingly small amount of loss." [P41]
- Second example: "Figure 3.5 shows that with a consecutive loss number of 4" [P46]. Captions hold the axis key: "The x-axis represents percent loss, ranging from 0% to 20%." (Figure 3.4)
- Formats (each once): CI with no space, "95% confidence interval" [P40]; CI as a range, "between 11.6% and 14.1%" [P51]; bare mean, no SD, "is 72" [P41]; two-decimal ratio, "is about 14.25%" (Figure 4.1 caption); spaced units, "23.8 Kbytes" [P50]; unspaced, "5fps" [P27]; setting, "an MPEG-quality of 25 (out of 31)" [P35]; fraction glyph, "about ¼ the size" [P51]; relative change with no base, "by 65%" [P41]; significance in words only, "there is no statistical difference" [P46].
- Tense and person: present for values and figure claims; past for setup ("The study lasted for two weeks and included 42 users" [P39]); "we" for inference ("We believe this is because" [P43]); "users" as perceivers.
- Hedging: "seemingly", "in some cases", "very close", "is unlikely", "may". Before a number: a condition ("With 10% loss and no redundancy"). After: a comparison and an interpretation.
- Number load: values in prose (72, 69, 58, 30, 49) and in figures; no tables. Typical results sentence carries 1-3 numbers; results run about 4-5 per 100 words, introduction and related work about 1.
- Most number-dense sentence: "with the probability confidence of 95%, the confidence interval is between 11.6% and 14.1%." [P51] (three numbers, 15 words)
## C. Characteristic words
1. "we can see that": "We can see that the redundancy repair technique improves" [P41]
2. "is bound to": "the quality is bound to suffer greatly under all kinds of repair" [P30]
3. "may": "the perceptual quality of the video may decrease" [P19]
4. "Thus": "Thus the compression sequence and transmission sequence for the frames are different" [P34]
5. "Therefore": "Therefore, for this video clip" [P52]
6. "Although": "Although the stream will be played out at 30 fps" [P27]
7. "Since": "Since video data are usually too large for raw transmission" [P16]
8. "However,": "However, the redundancy adds to the overall bytes transmitted." [P48]
9. "In fact": "In fact, their confidence intervals overlap." [P46]
10. "quite": "are quite similar to each other" [P54]
11. "extremely": "which is extremely low" [P50]
12. "relatively": "P-frames are relatively important within the MPEG frames" [P54]
13. "Note that": "Note that the average quality increases as the number of consecutive packet losses increases." [P43]
14. "We believe this is because": [P43]
15. "seemingly": "the seemingly small amount of loss" [P41]
16. "totally different": "a big jump from one scene to a totally different one" [P19]
17. "much less": "decreases much less than without" [P41]
18. "statistically the same": "statistically the same as that of perfect video" [P41]
19. "in some cases": "cannot be noticed in some cases" [P41]
20. "as much as": "often as much as 40%" [P2]
## D. Against the reference profiles
- Oxford comma share | matches student | rough: "delay, jitter, and data loss" [P2]; abstract drops it once [P1]
- Decimals per 1k | matches student | rough, about 7 per 1k: "1.8%", "11.6%", "14.25%" [P50-P51]
- Hedges per 1k | matches advisor | rough, about 12 per 1k: "may", "approximately", "is unlikely"
- Subordinator-initial sentences | matches advisor | rough, about 5%: "Since the Internet was designed" [P1], "Although the stream" [P27]
- Transition-initial sentences | matches advisor | rough, about 5%: "However, most existing media scaling techniques" [P3], "Thus the compression sequence" [P34]
- "since" per 1k | matches advisor | rough, about 2 per 1k: "Since the redundancy added to the video stream" [P7]
- "while" per 1k | matches advisor | rough, about 2 per 1k: "while the average quality score with redundancy is 49" [P42]
- Citation rate per 1k | matches student | rough, about 5 per 1k: "[GBC98, Ma94, Pax99]" [P2]
- "our" per 1k | matches student | rough, frequent: "In our research" [P4], "our redundancy scheme" [P20]
- Spaced units | matches neither | "30 fps", "23.8 Kbytes" spaced; "5fps" [P27] and "600MHz" [P37] not
- Person noun | matches advisor | "users": "could notice" [P35], "included 42 users" [P39]
- Descriptives | matches neither | means only, no SD: "is 72" [P41]
- Effect sizes | matches advisor | none; 95% CIs only [P40]
- Caption style | matches advisor | title fragment, no final period: "Figure 3.4 Effects of Loss Rate to the Perceptual Quality"
- Definition before use | matches student | defined inside the paragraph that brings the figure: "The high quality frames we call primary frames" [P20]
- Conclusion future work | matches neither | "can be an interesting issue for future research" [P55]; not "Future work could"
- Roadmap | matches neither | several sentences, one per section [P8]
- Method sentence about the design | matches advisor | "We conducted a user study to measure the effects of this repair technique." [P60]
- Present-tense share | matches advisor | claims and background present throughout
- Related work tense | matches advisor | "Kanakia et al. dynamically change the video quality level" [P15]
- Past-tense share | matches neither | rough: setup past, claims present
- Numbers per 100 words | matches student | rough, about 4 in Sections 3-4, about 1 in Sections 1-2
- Headline N | matches neither | "Twenty-two unique video clips" [P36] and "included 42 users" [P39]
## E. If a writer with the student's habits imitated this paper
1. Adds SD or dz beside means. The paper gives means and 95% CIs only: "is 72" [P41].
2. Writes related work in past tense ("found", "showed"). The paper uses present: "Kanakia et al. dynamically change" [P15].
3. Calls participants "players". The paper says "users": "indicated users could notice" [P35].
4. Writes a semicolon one-sentence roadmap. The paper writes "In Section 2, we discuss related work." [P8] as one of several sentences.
5. Puts a final period after a caption title. The paper's titles have none: "Figure 3.4 Effects of Loss Rate to the Perceptual Quality".
6. Writes "Future work could ...". The paper writes "can be an interesting issue for future research" [P55].
7. Writes flat claims in the body. The paper hedges the body ("is bound to suffer greatly" [P30]) and overclaims only in the conclusion ("competely repairs" [P57]). Copy the body's scope, not the overclaim.
8. Writes "Thirty-one participants" with a spelled-out N. The paper spells the clip count ("Twenty-two unique video clips" [P36]) but uses numerals for users ("included 42 users" [P39]).
## F. Register and word choice
- Academic vocabulary (plainer word in brackets):
- "ameliorate" ["reduce"]: "to ameliorate the effect of lost packets" [P10]
- "impair" ["hurt"]: "may not significantly impair media quality" [P2]
- "in the presence of" ["with"]: "in the presence of packet loss" [P60]
- "in the event" ["if"]: "In the event the primary frame is lost" [P1]
- "approximately" ["about"]: "approximately 10% that of primary frames" [P1]
- "decreases dramatically" ["drops sharply"]: "decreases dramatically to 58" [P41]
- "decreases exponentially" ["falls off fast"]: "decreases exponentially" [P41]
- "subsequent" ["later"]: "the subsequent frames will appear lost as well" [P19]
- "relatively" ["fairly"]: "relatively important within the MPEG frames" [P54]
- "extremely low" ["very low"]: "which is extremely low" [P50]
- "bound to suffer" ["will suffer"]: "is bound to suffer greatly" [P30]
- "Therefore" ["So"]: "Therefore, for this video clip" [P52]
- "In addition" ["Also"]: "In addition we analyzed the system overhead" [P1]
- "The remainder of the paper is as follows." ["The rest of the paper"] [P8]
- "statistically the same" ["about the same"]: "statistically the same as that of perfect video" [P41]
- Nominal style (noun-heavy): "error concealment" [P3]; "the degradation in quality" [P41]; "the transmission sequence" [P34]; "the probability confidence of 95%" [P51]; "the confidence interval" [P42]; "Forward Error Correction" [P11]; "Multimedia data transmission" [P2]; "The compression rate of the I-frames is the lowest" [P17]
- Plain spots: "a big jump from one scene to a totally different one" [P19]; "Users can easily notice the degradation in quality" [P41]; "so that the user can easily move it up" [P39]
- Verbs for (a) what authors do: simulate, encode, examine, build, conduct, design, analyze, use, adjust, propose. Typical: "We conducted a user study to measure the effects of this repair technique." [P60]; "We encoded the primary frames with an MPEG-quality of 1" [P35]; "We build upon the user-study techniques of other researchers" [P36]; "we simulate 5 fps by duplicating some the frames" [P25]
- Verbs for (b) what data show: show, indicate, see, conclude, find, suggest, improve, decrease, match, rate. Typical: "Figure 3.4 shows that the average score" [P41]; "Our research shows that ratios for sports, sitcom, and news are quite similar" [P54]; "We can see that the redundancy repair technique improves" [P41]; "We conclude that video redundancy competely repairs" [P57]
- Fingerprint sentences (verbatim):
- [P10] "Receiverbase repair techniques rely only on information in the correctly received packets to ameliorate the effect of lost packets."
- [P57] "We conclude that video redundancy competely repairs the perceptual quality in the presence of single consequent packet loss"
- [P41] "Users can easily notice the degradation in quality from the seemingly small amount of loss."
- [P36] "We build upon the user-study techniques of other researchers study [RH97, GT98, WS98] in designing our user study."
- [P43] "Note that the average quality increases as the number of consecutive packet losses increases."
