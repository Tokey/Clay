# Voice: Grayscale Portrait Colorization using CNNs and Pretrained VGG-Face Descriptor (T-ICCIT-2019-Grayscale-Portrait-Colorization-using-CNNs-and-Pre)
tokey_coauthor | 2019 | ICCIT 2019
## A. Section by section
### Abstract
- Moves in order:
  - definition: defines the task in one plain sentence.
  - traditional method: scribbles plus optimization.
  - recency: neural networks succeeded thanks to data.
  - paper claim: "This paper attempts to ..."
  - finding in passive: "It has been shown that ..."
  - instantiation with "we used".
  - metric introduction and evaluation metrics.
- Sentence shapes: "Colorization problem is a", "Traditionally it requires human-labeled", "It is not very", "Recently colorization using Neural", "This paper attempts to", "To measure the colorfulness". Past and present perfect mixed; "we" appears twice, "this paper" once; sentences 15 to 55 words; no numbers except "3x3".
- Templates:
  - {Task} is a process of {doing X} to {input}.
  - Recently {approach} has achieved big success due to {reason}.
  - This paper attempts to {do X} using {method} along with {component}.
  - To evaluate {performance} we used {metric A} and {metric B}.
- Quotes:
  - "This paper attempts to color only portrait images using Convolutional Neural Networks" [P1]
  - "It is not very long ago that colorization without the intervention of human was almost impossible." [P1]
### Introduction
- Moves in order: context value of colorization [P2]; conventional method [P2]; difficulty and expert labor [P3]; history of automation with citations [P3]; two-CNN architecture and origin [P3]; paper statement [P3]; transfer learning background [P4]; contribution and metrics [P4]; roadmap [P5].
- Sentence shapes: "Colorization of historical black", "The experts have to", "Despite the struggle, researchers", "In recent attempts, the", "In a similar attempt,", "In this paper, we". Mostly present and present perfect; prior work described as "uses", "used" and "have given"; actor is "researchers" or a named system; long sentences (30+ words) with embedded clauses; citations as [n] after names.
- Templates:
  - {Task} not only {benefit} but also {benefit} since {reason}.
  - {Fully automated X} has been done only in recent years with {method} [n].
  - In a similar attempt, {System} [n] used {component} as {role}.
  - In this paper, we demonstrate the use of {model} [n] as {role}.
  - In Section {N}, {content}. In Section {N}, {content}.
- Quotes:
  - "In recent attempts, the coloring architecture uses two CNNs" [P3]
  - "This paper shows a similar approach using VGGFace to color only portrait images." [P3]
  - "In Section II, the approach is broken down" [P5]
### Related work
- Absent as a section; prior work appears inside the introduction [P3, P4] as a short chain of named systems and citations.
- Sentence shapes: "This technique is first", "In a similar attempt", "In recent past, coloring". Present-perfect and past mixed; cited system as subject.
- Templates:
  - This technique is first introduced in {System} [n], where {detail}.
  - {System} [n] used {component} as {role}.
- Quotes:
  - "Deep Koalarization [4] used Inception-resnet-v2 as the global feature extractor." [P3]
### Methodology or system
- Moves in order: color space definition and justification [P6, P7]; dataset [P8]; descriptor [P9]; architecture overview [P10]; encoder, global extractor, fusion, decoder [P11-P16]; metrics, each with definition and a "lacks" limitation [P17-P23]; training with hardware and hyperparameters [P24]; batch norm [P25]; Adam [P26].
- Sentence shapes: "The architecture is similar", "The encoding network takes", "The decoder takes this", "To measure the colorfulness", "The network is trained", "The batch normalization is". Mostly present tense, passive for setup ("is trained", "is added"), "we" for choices ("we used", "we resized"); short declarative sentences; numbers as digits with dimensions.
- Templates:
  - The {items} that we used to train our model {are} gathered from {dataset} [n].
  - The architecture consists of {k} main components.
  - The network is trained on {N} images for approximately {time} on {GPU}.
  - To measure {property}, we use {metric} [n].
  - The {metric} can give us good insights about {X} but it lacks to measure {Y}.
- Quotes:
  - "We gathered 2000 images for a training set and 800 for the validation set." [P8]
  - "The architecture consists of four main components." [P10]
  - "The batch normalization is added after every convolution layer." [P25]
### Results or analysis
- Moves in order: figure walk-through of one example [P27]; color distribution and numbers [P28]; table of colorfulness per model [P29]; MSE and MAE table [P30]; caveat [P31]; visual comparison [P32].
- Sentence shapes: "The Figure 3 shows", "The colorfulness of the", "The average colorfulness is", "To evaluate the final", "From the table, it", "VGG19 gives more". Present tense; passive for calculation ("is calculated"), "the figure" or "the metrics" as actor; sentences 15 to 40 words; one or two numbers per sentence.
- Templates:
  - The Figure N shows {content} at the leftmost, {content} in the middle while {content} at the right.
  - The {metric} is calculated from the test set of {N} images.
  - From the table, it can be inferred that {A} performs slightly better than {B}.
  - {A} gives {more X} but this does not imply that {A} performs better in {Y}.
- Quotes:
  - "The colorfulness of the colorized image and the actual image is approximately 26 and 47, respectively." [P28]
  - "the metrics suggest the VGGFace model's performance is better with respect to ground truth images" [P32]
### Discussion
- Absent as a section; interpretation of results is in the Results paragraphs [P31, P32] and the Conclusion [P34-P36].
### Limitations
- Moves in order: capacity versus data [P33]; resource shortfall [P33]; sepia artifact and cause [P34]; underperformance and dataset size [P35].
- Sentence shapes: "The networks are easily", "The lack of resources", "The results obtained had", "One of the reason", "This is because of". Present and past; causes stated flatly; "we" appears once ("compelled us").
- Templates:
  - The networks are easily over-fitted if the {data} is little.
  - The lack of {resource} compelled us to narrow down {scope}.
  - This is because of our {limit} that might be {problem}.
- Quotes:
  - "The lack of resources compelled us to narrow down our problem domain" [P33]
  - "The results obtained are not as good as previous works are concerned." [P35]
### Conclusion and future work
- Moves in order: limitation [P33]; artifact [P34]; admission plus first future work [P35]; metric summary with potential [P36]; recap of transfer learning, extension, proposed fine-tuning, second future work [P37]; epochs future work [P38].
- Sentence shapes: "In the future, we", "In future, we are", "We extended this idea", "The value of MSE", "The analysis from the". Three future-work sentences; "we look forward to" repeated; a broad background sentence reappears in the conclusion.
- Templates:
  - In the future, we look forward to {doing X} with {more Y}.
  - We extended this idea and used {X} as {role} for {task}.
  - {A} has the potential to {do X} if {condition}.
- Quotes:
  - "In the future, we look forward to training the Networks with larger datasets." [P35]
  - "In future, we are looking for to train the model in larger epoch size with larger dataset." [P38]
## B. Results reporting
- How a figure or table is brought in and read: (1) a sentence "The Figure N shows ..." naming layout or variable; (2) a number or qualitative reading; (3) an interpretation with "it can be inferred" or "suggest". Examples: "The Figure 3 shows the result of colorization grayscale image at the leftmost" [P27]; "The Figure 5 shows the comparison of the results using different pretrained models." [P32]
- Formats for statistics and numbers:
  - Approximate pair: "approximately 26 and 47, respectively" [P28]
  - Sample size: "the test set of 799 output color images" [P29]
  - Percent: "correlating these categories with 90% of the experimental data" [P17]
  - Dimension: "resized the images into 256 × 256 dimension" [P8]
  - Training count: "trained for 21 epochs with 40 iterations in each epochs" [P24]
  - No SD, CI, p-value or effect size anywhere.
- Tense, person and hedging: present tense with passive; "we" rare in results; hedges "slightly", "quite similar", "nuanced differences", "it can be inferred". Before a number: a definition of the metric; after: a qualitative reading or caveat.
- Number load: numbers live in tables (V, VI); prose carries 0 to 2 per sentence. Most number-dense prose sentence: "The colorfulness of the colorized image and the actual image is approximately 26 and 47, respectively." [P28]
## C. Characteristic words
1. "The Figure N shows" (introduces figures) [P10]
2. "respectively" ("approximately 26 and 47, respectively") [P28]
3. "in respect to" ("in respect to MSE and MAE metric") [P30]
4. "with respect to" ("with respect to ground truth images") [P32]
5. "recent(ly)" ("Recently colorization using Neural Networks") [P1]
6. "the potential" ("has the potential to be used") [P36]
7. "lacks" ("it lacks to measure the perceptual colorfulness") [P21]
8. "It is seen that" [P3]
9. "it can be inferred" [P30]
10. "slightly better" [P30]
11. "perceptual" ("perceptual colorfulness") [P29]
12. "similar" ("a similar approach", "Similar to MSE") [P3, P23]
13. "results in" ("results in better coloring") [P3]
14. "In the future, we look forward to" [P35]
15. "because" ("because the problem with RGB") [P7]
16. "Another reason is that" [P7]
17. "while" ("while ground truth image at the right") [P27]
18. "also" ("We also evaluate our results") [P4]
19. "only" ("color only portrait images") [P1]
20. "huge" ("huge datasets", "huge amounts of reference images") [P1, P3]
## D. Against the reference profiles
- Mean sentence length | matches neither (long, informal, about 25 words per sentence in intro, rough impression) | "Fully automated Colorization has been done only in the recent years..." [P3]
- Short sentences (share) | matches neither (few short sentences, roughly 1 in 8) | "The metric can be used to get the sense of..." [P18]
- One-sentence paragraphs | matches advisor (many, about 10 of 38 paragraphs, rough count, partly PDF artifacts) | [P18], [P20]
- "we" per 1k words | matches student (low, about 2 to 3 per 1k, rough) | "we used", "we demonstrate" [P1, P4]
- "our" per 1k | matches student (frequent) | "our model", "our global feature extractor", "our method"
- Past-tense verb share | matches neither (mostly present; some past in the "we gathered" lines) | "We gathered 2000 images" [P8]
- Related work tense | matches advisor (present) | "the coloring architecture uses two CNNs" [P3]
- Own earlier work | matches neither (none cited) | absent
- Subordinator-initial sentences | matches student (rare) | "Despite the struggle, researchers have tried" [P3]
- "since" per 1k | matches student (low) | one use in P2, one in P38
- "while" per 1k | matches student | "in the middle while ground truth image at the right" [P27]
- Oxford comma share | matches neither (mixed) | "ethnic groups, gender, and age" [P37] vs "Mean Squared Errors (MSE) and Mean Absolute Errors" [P1]
- Spaced units | matches neither (almost none) | "approximately an hour" [P24]
- Decimals per 1k | matches advisor (few) | "2.6M", "2.6k" [P9]
- Headline N | matches neither | "799 output color images" [P29]
- Person noun | matches neither | "researchers", "experts" [P3]
- Descriptives | matches neither | no M or SD reported
- Effect sizes | matches advisor (none) | absent
- Caption style | matches student (fragment with final period) | "A result of colorization with VGGFace." (Fig. 3)
- Definition before use | matches student (inside the figure paragraph) | "The Table VI summarizes ... In case of colorfulness metric (∆M)" [P30]
- Conclusion future work | matches student ("we look forward to") | "In the future, we look forward to training" [P35]
- Roadmap | matches advisor and student (two sentences, not semicolon-joined) | "In Section II ... In Section III" [P5]
- Method design sentence | matches advisor (generic "the paper shows") | "This paper shows a similar approach" [P3]
## E. If a writer with the advisor's habits imitated this paper
1. They would write precise, mostly standard English; this paper has frequent grammar slips ("It normalize", "is trained ... using adam optimizer").
2. They would add a related-work section; this paper has none and merges prior work into the introduction.
3. They would report means, SDs and tests; this paper reports raw metric values only in tables, no statistics.
4. They would keep the abstract numerical and finding-first; this paper gives no numbers in the abstract.
5. They would use "users" or "participants"; this paper has no human subjects at all.
6. They would write semicolon-joined roadmaps; this paper uses two plain sentences.
7. They would put limitations in a separate section; this paper puts them in the Conclusion.
8. They would avoid inflated phrasing like "unprecedented" and "commendable output"; this paper uses both.
## F. Register and word choice
- Academic vocabulary (15):
  - "unprecedented": "colored images ... which is unprecedented" [P4]
  - "commendable": "have given commendable output" [P4]
  - "intervention": "without the intervention of human" [P1]
  - "propagating": "propagating the scribbled colors" [P1]
  - "encodes": "encodes a grayscale portrait into a vector" [P1]
  - "perceptual": "perceptual colorfulness essence" [P1]
  - "nuanced": "similar with nuanced differences" [P32]
  - "compelled": "The lack of resources compelled us" [P33]
  - "conventionally": "Conventionally, the process initiate" [P2]
  - "dictate": "The two other components dictate the chrominance" [P6]
  - "diffuse": "L* = 100 indicates diffuse white" [P6]
  - "stripped off": "can stripped off" [P37]
  - "plateau": "any kind of plateau is not visible" [P38]
  - "resultant": "colorfulness of resultant images" [P29]
  - "quantifies": "The metric quantifies the overall colorfulness" [P17]
- Nominal style (8):
  - "the availability of huge datasets" [P1]
  - "the intervention of human" [P1]
  - "the automation of colorization" [P4]
  - "perceptual colorfulness" [P29]
  - "optimization techniques" [P1]
  - "the quality to be modeled with neural networks" [P7]
  - "the advance of machine learning and deep learning" [P4]
  - "Internal Covariate Shift" [P25]
- Plain spots:
  - "Despite the struggle, researchers have tried to automate the colorization" [P3]
  - "The lack of resources compelled us to narrow down our problem domain" [P33]
  - "The results obtained are not as good as previous works are concerned." [P35]
- Verbs: (a) authors: used, demonstrate, evaluate, resized, gathered, extended, measure, introduce, compare, train. (b) data: shows, performs, suggest, confirms, gives, summarizes, results in, calculated.
  - "we demonstrate the use of pre-trained model VGGFace [8]" [P4]
  - "The figure further confirms the bad performance of Inception-Resnet-v2" [P32]
  - "VGG19 gives more colorfulness images closer to ground truth images" [P31]
  - "We extended this idea and used a facial descriptor VGGFace" [P37]
- One-sentence fingerprint:
  1. "Colorization problem is a process of adding colors to a grayscale image." [P1]
  2. "It is not very long ago that colorization without the intervention of human was almost impossible." [P1]
  3. "The Figure 1 shows the architecture of our model." [P10]
  4. "From the table, it can be inferred that VGGFace performs slightly better than Inception-Resnet-v2 and VGG19" [P30]
  5. "In the future, we look forward to training the Networks with larger datasets." [P35]
