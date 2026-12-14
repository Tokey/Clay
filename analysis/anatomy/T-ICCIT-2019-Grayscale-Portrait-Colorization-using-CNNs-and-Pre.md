# Anatomy: Grayscale Portrait Colorization using CNNs and Pretrained VGG-Face Descriptor (T-ICCIT-2019-Grayscale-Portrait-Colorization-using-CNNs-and-Pre)
## 1. Study type and thinking process
- Study type: model / system/implementation (deep-learning model comparison; no user study, no human participants in this paper)
- Research questions / goals (verbatim if stated, else inferred and marked "inferred"):
  - No numbered RQs. Stated goal [P1]: "This paper attempts to color only portrait images using Convolutional Neural Networks along with a pretrained VGGFace descriptor"
  - Stated aim [P4]: "we demonstrate the use of pre-trained model VGGFace [8] as global feature extractor"
  - Inferred: does a face-identity descriptor as global feature extractor beat Inception-ResNet-v2 and VGG19 for portrait colorization (MSE, MAE, colorfulness)?
- Motivation chain:
  - Context: colorizing old black and white photos "give new insights about those photos since color carries a great deal of information" [P2]
  - Problem: manual colorization needs scribbles and expert history knowledge; labor-heavy [P2, P3]
  - Gap: earlier global-feature networks use object classifiers (Let there be Color!, Deep Koalarization), none a face descriptor; portrait colorization "unprecedented" [P4]
  - This paper: CNN encoder-decoder plus VGGFace as global feature extractor, fused [P1, P10]
  - Approach: Helen dataset, 2000 train / 800 validation, CIELAB, MSE loss, Adam, 21 epochs [P8, P24]
  - Findings: VGGFace slightly better on MSE and MAE; VGG19 more colorful; outputs have a "Sepia" cast [P30, P34]
  - Implications: small dataset causes overfitting; "VGGFace has the potential to be used for portrait colorization" [P36]; future: larger data, fine-tuned descriptor [P37, P38]
- Design decisions with their stated justification:
  - CIELAB instead of RGB | predict only 2 channels, separate luminance | "It puts us in the advantage to predict only 2 color channels instead of 3." [P6]
  - Two networks (local and global) | higher quality | "using separate networks, one to extract 3x3 patch sized features or local features and another to extract global features" [P1]
  - VGGFace as global extractor | encodes identity vector; gender, age, ethnicity cues | "can be trained to color based on ethnic groups, gender, and age" [P37]
  - Helen dataset only | lack of resources | "The lack of resources compelled us to narrow down our problem domain" [P33]
  - Batch normalization after every conv layer | speeds learning, reduces Internal Covariate Shift [P25]
  - Adam optimizer | combines AdaGrad and RMSProp [P26]
  - Colorfulness metric added | MSE and MAE miss perception | "it lacks to measure the perceptual colorfulness" [P21]
  - Images resized 256x256 for CNN, 224x224 for VGGFace [P8]
- If a user study: not applicable. The only human-derived element is the cited colorfulness metric, "built by asking people to rate images using 7 categories of colorfulness" [P17] (from [9], not run here). No N, no IVs, no compensation.
- Analysis actually performed: MSE and MAE per model (Table VI), average colorfulness over 799 test images (Table V), color-channel distribution (Fig. 4), loss-vs-epoch curve (Fig. 2), qualitative image comparison (Figs. 3, 5). Order: single result example, colorfulness of one result, per-model colorfulness, MSE/MAE, caveat, figure comparison [P27-P32]. No significance tests, no CIs, no repeated runs.
- How claims are scoped, generalized and hedged: modest and self-critical; conclusion admits "The results obtained are not as good as previous works are concerned." [P35]. Hedges: "can be inferred", "slightly better", "has the potential to", "might be overfitting". Explicit caveat that colorfulness does not equal pixel-wise quality [P31].

## 2. Section-by-section move map
### Abstract - purpose: compress problem, method, claim, metrics (single paragraph, 7 sentences)
[P1] problem definition: defines colorization | template: {Problem} is a process of {doing X} to {input}.
[P1] traditional approach: scribbles and propagation | template: Traditionally it requires {human labor} and {output} is produced by {optimization}.
[P1] recency/gap: neural nets succeeded | template: Recently {approach} has achieved big success due to {data availability}.
[P1] paper claim: scope | template: This paper attempts to {do X} using {method} along with {component} as {role}.
[P1] finding stated as passive: "It has been shown that ..." | template: It has been shown that using {design}, result in higher quality of {outputs}.
[P1] specific instantiation: "we used" | template: In {task}, we used {component} that {does X}.
[P1] metric introduction + evaluation | template: To measure {property} of the output we introduce {metric}. To evaluate {performance} we used {metrics}.
### I Introduction - purpose: motivate colorization, position prior CNN approaches, announce contribution and roadmap
[P2] context: value of colorization | template: {Task} not only {benefit 1} but also {benefit 2} since {reason}.
[P2] conventional approach | template: Conventionally, the process initiate with {manual step} and {propagation step}.
[P3] difficulty + prior work: labor, history of automation, [1][2][3][4] citations | template: {Fully automated X} has been done only in the recent years with the help of {method} [n].
[P3] description of prior architecture | template: In recent attempts, the coloring architecture uses two CNNs: one as {A}, the other is to {B}.
[P3] attribution of origin | template: This technique is first introduced in {Name} [n], where {detail}.
[P3] paper statement | template: This paper shows a similar approach using {component} to {task}.
[P4] transfer-learning background | template: With the advance of {field}, researchers took {X} more seriously [n] [n] [n].
[P4] contribution + evaluation plan | template: In this paper, we demonstrate the use of {model} [n] as {role} and measure {property} using {metric} [n].
[P4] extra comparisons | template: We also evaluate our results using {metrics}, compare the results with {baseline} [n] and by using {alternative}.
[P5] roadmap: two sentences, "In Section II ... In Section III ..." | template: In Section {N}, {content}. In Section {N}, {content}.
### II.A CIE L*a*b* color space - purpose: justify the color space
[P6] definition: component ranges | template: {Term} [n] is a {type} that {property}.
[P7] justification: why used | template: {Term} has been used in {problem} because {reason}.
### II.B Dataset - purpose: source, size, preprocessing
[P8] dataset description in one paragraph | template: The {items} that we used to train our model {is} gathered from {dataset} [n] which is {description}.
### II.C VGG-Face descriptor - purpose: describe the pretrained model
[P9] model description: training data, input, output | template: {Model} [n] is {type} which generates {output}. This CNN is trained on {data}.
### II.D Architecture - purpose: describe four components
[P10] overview with Figure 1 | template: The Figure N shows the architecture of our model. The architecture consists of {k} main components.
[P11] encoder details | template: 1) Encoder / Local Feature Extractor: Let, the input {X} has dimension {N x M}.
[P12] global extractor | template: As the Figure N shows {Model} which is our {role} encodes {input} and output {vector}.
[P13-P15] fragments (PDF-extracted equation text) on fusion layer (repeat vector, concatenate, 1x1 convolution)
[P16] decoder | template: The decoder takes this volume and after series of {layers} in order to obtain {output}.
### II.E Evaluation Metrics - purpose: define three metrics
[P17] colorfulness metric (definition, origin, Table IV pointer) | template: To measure {property}, we use the {metric} [n].
[P18] use of metric | template: The metric can be used to get the sense of {difference}.
[P19] equation caption fragment
[P20] MSE definition | template: One of the metric to evaluate this kind of {problem} is to measure {metric} between {x} and {y}.
[P21] limitation of MSE | template: The {metric} can give us good insights about {what} but it lacks to measure {what}.
[P22] MAE definition
[P23] limitation of MAE | template: Similar to {metric}, this metric lacks to capture {property}, yet it is very {useful} to evaluate our output.
### II.F Training - purpose: training setup
[P24] hardware and hyperparameters | template: The network is trained on {N} images for approximately {time} on {GPU}.
[P25] batch normalization | template: The {technique} is added after {location}.
[P26] Adam optimization, ends with Figure 2 pointer | template: The Figure 2 shows the MSE loss for each epoch for up to 21 epochs.
### III Results - purpose: show outputs, report metrics, compare models
[P27] Fig. 3 introduction | template: The Figure N shows the result of {X} at the leftmost, ... in the middle while ... at the right.
[P28] Fig. 4 and colorfulness numbers | template: The colorfulness of {A} and {B} is approximately {a} and {b}, respectively.
[P29] Table V, test set size, claim | template: The average {metric} is calculated from the test set of {N} output images.
[P30] Table VI, evaluation, inference | template: From the table, it can be inferred that {A} performs slightly better than {B} in respect to {metrics}.
[P31] caveat on colorfulness | template: {A} gives more {X} but this does not imply that {A} performs better in {Y}.
[P32] Fig. 5 comparison | template: The Figure N shows the comparison of the results using different pretrained models.
### IV Conclusion - purpose: limitations, interpretation, future work (no separate limitations or discussion section)
[P33] limitation: overfitting, resources | template: The networks are easily over-fitted if the size of the dataset is little.
[P34] observed artifact: sepia hue and explanation | template: The results obtained had {artifact}. One of the reason is that {cause}.
[P35] admission + future | template: The results obtained are not as good as previous works are concerned. In the future, we look forward to {X}.
[P36] summary of metric finding | template: The value of MSE and MAE of {A} is less than that of {B} and {C} which {implies} {A} has the potential to {use}.
[P37] extended recap of transfer learning plus future work on fine-tuning | template: We extended this idea and used {X} as {role} for {task}.
[P38] training can be extended, future work | template: In future, we are looking for to train the model in larger epoch size with larger dataset.

## 3. Signature phrasing (verbatim)
### section openers
- "Colorization problem is a process of adding colors to a grayscale image." [P1]
- "Colorization of historical black and white photos not only fade away years of separation but also give new insights" [P2]
- "The Colorization problem is a difficult problem that requires extensive labor" [P3]
- "The portrait images that we used to train our model is gathered from Helen dataset [14]" [P8]
- "The network is trained on 2000 training images for approximately an hour on Tesla K80 GPU." [P24]
- "The CNNs that are used have lots of layers and many filters in each layer" [P33]
### paragraph openers
- "With the advance of machine learning and deep learning, researchers took the automation of colorization more seriously" [P4]
- "The results obtained had brownish hue which is also known as the 'Sepia' effect" [P34]
- "The results obtained are not as good as previous works are concerned." [P35]
- "The transfer learning technique, which is a machine learning method where a model developed for a task is reused" [P37]
### transitions
- "In a similar attempt, Deep Koalarization [4] used Inception-resnet-v2 as the global feature extractor." [P3]
- "Despite the struggle, researchers have tried to automate the colorization" [P3]
- "Another reason is that CIELAB is designed to be perceptually similar to how humans perceive colors" [P7]
- "Similar to MSE, this metric lacks to capture the perceptual colorfulness from the image" [P23]
- "We also evaluate our results using Mean Squared Errors (MSE) and Mean Absolute Errors (MAE)" [P4]
### introducing figures/tables
- "The Figure 1 shows the architecture of our model." [P10]
- "The Figure 2 shows the MSE loss for each epoch for up to 21 epochs." [P26]
- "The Figure 4 shows the color distribution of 3 color channels of colorized and ground truth image." [P28]
- "Table V show colorfulness of resultant images when colorization is done separately for VGGFace" [P29]
- "The Table VI summarizes the performance of our method compared to methods" [P30]
- "The Figure 5 shows the comparison of the results using different pretrained models." [P32]
### reporting results and numbers
- "The colorfulness of the colorized image and the actual image is approximately 26 and 47, respectively." [P28]
- "The average colorfulness is calculated from the test set of 799 output color images." [P29]
- "VGGFace performs slightly better than Inception-Resnet-v2 and VGG19 in respect to MSE and MAE metric" [P30]
- "We gathered 2000 images for a training set and 800 for the validation set." [P8]
- "This CNN is trained on 2.6M face images from 2.6k different people." [P9]
### statistical reporting
- "To evaluate the model performance we used Mean Squared Errors (MSE) and Mean Absolute Errors (MAE)." [P1]
- "From the table, it can be inferred that VGGFace performs slightly better" [P30]
- "the metrics suggest the VGGFace model's performance is better with respect to ground truth images" [P32]
- (no p-values, CIs, SDs or effect sizes anywhere)
### describing the game/system
- "The architecture consists of four main components." [P10]
- "VGG-Face [8] descriptor is Convolutional Neural Network (CNN) which generates a vector coding for a subjects identity." [P9]
- "The decoder takes this volume and after series of convolutional and up-sampling layers" [P16]
- "The batch normalization is added after every convolution layer." [P25]
### describing procedure/participants/hardware
- "For our use, we resized the images into 256 × 256 dimension for CNNs." [P8]
- "A batch size of 50 for each epoch of learning using Adam optimizer" [P24]
- "MSE loss function is used as the cost function to train the model using adam optimizer." [P24]
### citing prior work
- "This technique is first introduced in the Let there be Color! [3], where the second network is an object classifier." [P3]
- "Inception-resnet-v2 is Google's of one the latest object classifiers, which is trained and ready to use." [P3]
- "coloring images with Inception-ResNet-v2 [7] have given commendable output" [P4]
- "researchers took the automation of colorization more seriously [1] [5] [3]" [P4]
### hedging/limiting
- "It is seen that having a piece of prior knowledge about what is seen in the image scene results in better coloring." [P3]
- "This is because of our smaller dataset that might be overfitting our networks as they are very large." [P35]
- "the performance of the VGG19 and VGGFace is quite similar with nuanced differences" [P32]
### limitations
- "The lack of resources compelled us to narrow down our problem domain" [P33]
- "One of the reason is that the CNNs are overfitted to the training data and more data is needed" [P34]
- "The MSE metric can give us good insights about how well the model is working in respect to coloring" [P21]
### future work
- "In the future, we look forward to training the Networks with larger datasets." [P35]
- "In future, we are looking forward to do that and measure the performance of the output images." [P37]
- "In future, we are looking for to train the model in larger epoch size with larger dataset." [P38]
### conclusion closers
- "VGGFace has the potential to perform with higher accuracy if the dataset can be increased." [P36]
- "since the any kind of plateau is not visible in the optimization" [P38]
### abstract sentences
- "Recently colorization using Neural Networks has achieved big success due to the availability of huge datasets." [P1]
- "It is not very long ago that colorization without the intervention of human was almost impossible." [P1]
- "To measure the colorfulness of the output image we introduce the use of colorfulness metric" [P1]

## 4. Figures and tables
- Fig. 1 | II.D Architecture | block/network diagram | encoder, VGG-Face branch, fusion, decoder | sentence-like noun phrase, final period: "Portrait Colorization CNN Architecture with VGG-Face descriptor as the global feature extractor." | "The Figure 1 shows the architecture of our model." | referenced in the same paragraph, figure placed near it (inferred)
- Table I | II.D | layer spec table | encoder layers | all-caps title, no period: "ENCODER FOR PORTRAIT COLORIZATION" | no explicit text reference found (inferred from P11) | after architecture text
- Table II | II.D | layer spec | fusion | "FUSION FOR PORTRAIT COLORIZATION" | none quoted | after text
- Table III | II.D | layer spec | decoder | "DECODER FOR PORTRAIT COLORIZATION" | none quoted | after text
- Table IV | II.E | lookup table | 7 colorfulness categories and values | "CORRESPONDENCE BETWEEN THE COLOURFULNESS METRIC, AND THE" (truncated in extraction) | "Table IV shows the attributes and their corresponding colorfulness value in this metric." [P17] | table follows the sentence
- Fig. 2 | II.F | line chart | MSE loss by epoch | fragment with final period: "The loss vs epoch diagram for 21 total epochs." | "The Figure 2 shows the MSE loss for each epoch for up to 21 epochs." [P26] | later re-read in Conclusion [P38]
- Fig. 3 | III | image triptych | grayscale, colorized, ground truth | fragment, final period: "A result of colorization with VGGFace." | "The Figure 3 shows the result of colorization grayscale image at the leftmost" [P27] | first paragraph of Results
- Fig. 4 | III | color-distribution plot | 3 channels, colorized vs ground truth | fragment, final period: "Color distribution of the results of VGGFace." | "The Figure 4 shows the color distribution of 3 color channels" [P28] | directly after reference
- Table V | III | table | average colorfulness by model | all-caps: "AVERAGE COLORFULNESS OF 799 OBTAINED USING" (truncated) | "Table V show colorfulness of resultant images" [P29] | after reference
- Table VI | III | table | MSE, MAE, delta M for three models | all-caps: "MSE, MAE AND ∆Mi OF 799 OBTAINED FOR INCEPTION-RESNET-V2," (truncated) | "The Table VI summarizes the performance of our method" [P30] | after reference
- Fig. 5 | III | image grid | grayscale, three models, ground truth | multi-sentence caption with final period: "Comparisons among the coloring results for different global feature extractors." plus a long reading guide | "The Figure 5 shows the comparison of the results using different pretrained models." [P32] | after reference
- Style: figure captions use "Fig. N." with fragments or short sentences; table captions are IEEE all-caps with Roman numerals. Body text writes "The Figure N" and "The Table N" with a definite article, and the figure is announced as "shows".

## 5. Numbers, units and statistics conventions
- Counts written as digits: "2000 images", "800", "799 output color images", "21 epochs", "40 iterations", "batch size of 50". No thousands separators; "2.6M" and "2.6k" abbreviations used [P9].
- Dimensions: "256 × 256", "224×224" (inconsistent spacing); "N × M × 256".
- Time: "approximately an hour" (spelled out, no unit symbol) [P24].
- Colorfulness: "approximately 26 and 47, respectively" [P28]; percent: "90% of the experimental data" [P17].
- Errors: MSE and MAE reported only in Table VI; prose says "slightly better", "less than", with no values in running text.
- No means with SD, no CIs, no p-values, no effect sizes, no test statistics. Significance wording absent; comparison is by raw metric values and eyeballing.
- Abbreviation defined at first use: "Mean Squared Errors (MSE)", "Convolutional Neural Networks (CNN)".
- Citations are bracketed numerals [n] placed after the name or claim; consecutive citations written as "[1] [5] [3]".
- Headline N: none (no participants); sample sizes are image counts.

## 6. Notable absences (things this paper never does)
- No user study, participants, questionnaire, IVs or DVs.
- No related-work section; prior work lives inside the introduction.
- No discussion or limitations section; limitations sit in the Conclusion.
- No statistical testing, variance, repeated runs or confidence intervals.
- No numbered research questions or contribution bullets.
- No abstract keywords-as-RQ; no mention of ethical review or dataset bias despite a face dataset.
- No numbers in the results prose beyond 26, 47 and 799; values are in tables.
- No definition sentence before figure paragraphs beyond the metric section.
- No title-case or sentence-case consistency in captions (mix of fragments and all-caps table titles).
- No Oxford-comma habit evident; lists are short ("ethnic groups, gender, and age" is an exception).

## 7. The 12 most specific rules an imitator must follow
1. Open the abstract with a plain definition: "Colorization problem is a process of adding colors to a grayscale image."
2. Use a single-paragraph abstract that moves definition, traditional approach, recent neural success, "This paper attempts to ...", metrics.
3. Cite prior work with bracketed numerals placed directly after the named system, e.g. "Deep Koalarization [4]".
4. Close the introduction with a two-sentence roadmap beginning "In Section II, ... In Section III, ...".
5. Introduce each figure with "The Figure N shows ..." and each table with "The Table N summarizes ...", as a stand-alone sentence.
6. Number sub-subsections in the method paragraph itself ("1) Encoder / Local Feature Extractor:") and run in with the paragraph.
7. Define each metric in its own paragraph, then add a limitation sentence beginning "it lacks to ...".
8. Report headline numbers sparsely in prose ("approximately 26 and 47, respectively") and leave detail to tables.
9. Use "we" for the design choices ("we used", "we demonstrate") and passive for setup ("The network is trained on ...").
10. Interpret results modestly with "it can be inferred that", "slightly better", "has the potential to".
11. Put limitations, causes (overfitting, sepia hue) and future work in the Conclusion, with "In the future, we look forward to ...".
12. Write table captions in ALL CAPS with Roman numerals and no final period; write figure captions as a short fragment with a final period.
