# R1 - Evaluator methods: authorship verification, style similarity, calibration and validation for Project Clay

Status: research report for the Project Clay evaluator, ClayValuator (`evaluator/clayvaluator`). Written 2026-12-03.
Scope: Delta family, General Imposters, character/POS n-grams with topic masking, grammar-model likelihood ratios,
PAN verification metrics, topic leakage, neural style embeddings that fit a 10 GB GPU, authorial language models,
calibration into an honest "% similarity", and leave-one-work-out validation with near-duplicate versions.
Sources marked [disk] were read in full or in part from the PDFs/text already downloaded to
`scratchpad/research_dl/{stylometry,neural_style}`; [web] were checked this session; [unverified] were not confirmed.

## Summary

- No single method is enough. The literature favours extrinsic verification (General Imposters), Cosine Delta for
  word profiles, topic-masked char n-grams, grammar-model likelihood ratios (LambdaG) and, at scale, fine-tuned or
  contrastive neural models. Fusing stylometric and embedding systems with logistic regression gives calibrated
  log-likelihood ratios (Morrison 2013; Ghatpande et al. 2026). Plan: 8 component scorers per author, LR fusion,
  a copy guard, and window-level localisation.
- Clay's main risks are not modelling but leakage: (1) topic (both authors write on one topic cluster: Sawatphol et al.
  2024; Wegmann et al. 2022); (2) PDF-vs-LaTeX pipeline artefacts (Bevendorff et al. 2019, B3); (3) cross-work text
  reuse (measured: same-author cross-work 7-gram containment p99 0.036, max 0.262); (4) LLMs that "imitate" by copying
  (Gupta & Ishihara 2026); (5) Goodhart, since the writing loop optimises against the evaluator.
- "% similarity" = calibrated P(author) against a stated equal-prior mix of topic-matched human and LLM papers, shown
  with an interval and the percentile among the author's own held-out works; validated by family-grouped LOWO with PAN
  metrics (AUC, c@1, F0.5u, Brier), Cllr and ECE; final numbers come from a sealed evaluator the loop never saw.

## Findings

### F1. Delta family: Burrows, Cosine (Wurzburg) Delta, MFW sizes

- Burrows' Delta = mean absolute difference (Manhattan) of z-scored relative frequencies of the n_w most frequent words
  (MFW); Quadratic Delta = squared Euclidean on the same z-scores; Cosine Delta (Smith & Aldridge 2011) = cosine distance
  on the z-score vectors, i.e. Delta with vector-length normalisation (Evert et al. 2015 [disk]).
- Evert et al. (2015) [disk], 3 x 25-author novel corpora (EN/DE/FR), PAM clustering, adjusted Rand index:
  * B and Q equal for n_w <= ~500; Q degrades above 500.
  * Cosine Delta "consistently outperforms the other Delta measures, regardless of the choice of n_w. It is robust for
    values up to n_w = 10 000, degrading much more slowly than B and Q", ARI > 90% over a wide n_w range.
  * B is robust because it down-weights noisy words above rank ~5000 and words concentrated in few texts (names, plot
    words) - the same reason we must stop paper-specific nouns (game titles, "frame rate") from dominating.
- Evert et al. (2017, DSH 32(suppl_2):ii4-ii16) [web]: scaling each feature vector to unit length is "the decisive
  factor" behind the improved Delta variants; the related DH2016 abstract "Outliers or key profiles?" (cited in Eder
  2017 [disk]) found that normalisation barely reduces outliers, while clamping outliers also helps - i.e. the
  authorial signal is the profile of over/under-use, not the magnitude of a few extreme words [web snippet].
- Ishihara (2022, DSH 37(4), "Mahalanobis distance with an adapted within-author covariance matrix") [disk]: L2-normalised
  Quadratic Delta is virtually identical to cosine; 500 MFW used for 1,400-2,100-word documents; a Mahalanobis distance
  with a within-author covariance only beats cosine with a lot of training data ("the higher the order of the vector,
  the more data are required"). With 19 first-author papers for one author, stay with cosine.
- stylo (Eder, Rybicki & Kestemont 2016, R Journal) [disk] implements delta, argamon, eder, simple, canberra, manhattan,
  euclidean, cosine, "wurzburg" (Cosine Delta) and minmax; Eder's blog notes the "reasonable improvement of Wurzburg
  Delta over the other measures" [disk].

### F2. Minimum text length and per-text variability (Eder 2015, 2017)

- Eder (2015, DSH 30(2):167-182) concluded a sample needs at least ~5,000 running words to be attributable (as summarised
  by Eder 2017 [disk]).
- Eder (2017, DH2017 "Short samples in authorship attribution: a new approach") [disk]: leave-one-text-out on 100 English
  and 100 Polish novels, 100 random word samples per length, MFW vectors of 100/200/300/500/750/1,000, classic, Cosine,
  min-max and Eder's Delta, SVM, NSC. Accuracy rises steeply and plateaus; "the amount of text needed for a reliable
  attribution is less than 2,000 words" for texts with a clear authorial signal; "using shorter vectors of features
  requires longer samples"; some texts are never attributed at any length. He proposes the Simpson index over the
  100 resampled decisions as a consistency check (1 = consistent).
- Implication: a full paper body (our corpus: Claypool-first median 4,596 words, user-first median 3,739 words, min ~1,050)
  is long enough for word-level Delta at 300-1,000 MFW; a single section (300-1,000 words) is not. Section- and
  paragraph-level scores must therefore come from different, short-text-capable components (char n-grams, embeddings,
  LM likelihoods) and carry wider uncertainty.
- Kestemont et al. (2016) cut Latin prose into 1,000-word slices ("a challengingly limited document size") [disk];
  Bevendorff et al. (2019, NAACL) generalised unmasking from book length down to about four printed pages [disk].

### F3. General Imposters (GI): algorithm and parameters

- Koppel & Winter (2014, JASIST 65(1):178-187) [disk, slides version]: verification is turned into a many-candidates
  problem. For k = 100 random feature subsets, count how often the questioned text X is more similar (min-max) to Y than
  to every impostor; repeat with roles swapped and average; same-author if score > threshold. Baselines on 500 blog
  pairs (500-word fragments): tf-idf char 4-gram cosine 70.6%, min-max 74.2%, supervised SVM on difference vectors 79.8%.
  "Too few or unconvincing impostors will produce too many false positives. Too many impostors or genre imbalance will
  produce too many false negatives"; "the better the impostors, the fewer are needed". Apuleius case: 125,000 of
  250,000 word uni+bigrams per iteration (50%), background 180 texts by 36 authors of similar genre/period, 50 impostors.
- Seidman (2013, PAN, GenIM, 1st overall) [disk], tuned per language: English = word unigrams tf-idf, directional
  min-max, 25 iterations, impostor pool 1,095, 250 impostors per problem, 100 per iteration, 40% of features per
  iteration; Greek = unigrams min-max, 25 it., 250/50, 60%; Spanish = char 4-grams min-max, 50 it., 250/50, 40%.
- Kestemont et al. (2016, Expert Systems with Applications 63:86-96) [disk]: O2 (GI) beats O1 (first-order distance) on
  PAN 2014 and Latin; min-max and cosine clearly beat Manhattan/cng for sparse vectors; word unigrams gave the strongest
  results; "the effect of VSMs is much less pronounced than distance metrics"; full vocabularies; impostors were the other
  known documents in the problem set, which hurt English essays because impostors were "too similar in content".
  Evaluation AUC x c@1, significance by approximate randomisation.
- stylo `imposters()` defaults [disk]: iterations = 100, features = 0.5, imposters = 0.5, distance = classic delta
  (options include "wurzburg" and "minmax"); `imposters.optimize()` grid-searches the abstention band [p1, p2] with the
  c@1-based score-shifting of Kestemont et al. 2016 (example output 0.43-0.55: below p1 = "no", above p2 = "yes").
- Khonji & Iraqi (2014, ASGALF, PAN 2014 winner) [disk]: GI with a modified min-max combination over many feature types
  (letter, word, function word, word shape, POS-tag n-grams).

### F4. Character n-grams, typed n-grams and text distortion for topic masking

- Character n-grams are the most effective single feature family across studies, including cross-topic (Stamatatos 2009,
  JASIST survey; 2013), but "unavoidably capture information related to theme and genre" (Stamatatos 2017 [disk]).
- Sapkota et al. (2015, NAACL, "Not all character n-grams are created equal") [disk]: affix and punctuation n-grams
  "account for almost all of the power of character n-grams", in single- and cross-topic settings.
- Stamatatos (2017, EACL, "Authorship attribution using text distortion") [disk]: keep the k most frequent words of a
  reference corpus (BNC), replace every other token's letters with '*' and digits with '#' (DV-MA keeps word length;
  DV-SA collapses runs to one symbol); punctuation and capitalisation stay. Then char n-grams (frequency threshold ft)
  + linear SVM. Cross-topic Guardian corpus: best at low k and accuracy falls as k rises (average chosen settings
  n ~ 4, k ~ 150-700); on topic-homogeneous CCAT-10 the undistorted baseline wins (k ~ 3,500 needed to tie). Fixed-n
  sweep used n = 4, ft = 5, k in {100,...,1000,1500,...,5000}. DV-MA slightly better than DV-SA. On PAN-14/15
  verification a tuned DV model beat both PAN winners on average.
- Halvani & Graner (2021, POSNoise, arXiv 2005.06605) [disk]: replace topic-bearing words by POS tags while keeping a
  curated list of function words, transitional phrases, generic adverbs and empty verbs; better than TextDistortion in
  34 of 42 method x corpus cases (up to +10% accuracy). Nini et al. report it helps cross-domain but often hurts
  same-domain cases [disk]. Their CACL corpus is 466 ACL paper excerpts from 233 researchers (two papers per author from
  different periods) with tables, formulas, citations, quotes and references removed - the closest public analogue to
  our academic-paper setting.

### F5. POS n-grams and grammar-model likelihood ratios (LambdaG)

- Syntactic/POS features rarely beat word-level markers on their own (Kestemont et al. 2016 review [disk]) but are the
  most topic-robust family. Sundararajan & Woodard (2018, COLING, "What constitutes 'style' in authorship attribution?")
  [disk] model style with a purely syntactic language model and study the role of lexical words (nouns, verbs,
  adjectives, adverbs) for cross-domain robustness.
- Nini, Halvani, Graner, Titze, Gherardi & Ishihara ("Grammar as a behavioral biometric", arXiv 2403.08462 v3, 2026)
  [disk] - LambdaG: POSNoise each document, split into sentences, train an author grammar model (token n-gram LM,
  N = 10, Kneser-Ney, D = 0.75) on the known author's sentences and r reference models on equally sized random samples
  of reference-population sentences; LambdaG = sum over the questioned text's tokens of log P(author) - mean log
  P(reference). r = 100 used, performance "stabilizes at r = 30"; r = 1 is not enough. Beats seven baselines, including
  neural AV systems, on twelve datasets; robust to the composition of the reference population; LambdaG is an
  uncalibrated log-LR that is turned into a forensic log-LR by logistic-regression calibration (Cllr and Cllr_min
  reported). Token-level contributions give colour-coded text, i.e. localized explanations for free.
- Zeng & Nini (2026, arXiv 2603.29454) [disk]: GPT-4o impersonations (four prompting conditions; emails, texts, social
  posts) did not evade n-gram tracing, Ranking-Based Impostors, LambdaG, AdHominem, LUAR or STAR in an LR framework;
  some methods rejected impersonations more easily than genuine different-author texts.

### F6. PAN authorship-verification protocol, metrics and what wins

- Score convention: a scalar in [0,1]; > 0.5 same author, < 0.5 different, exactly 0.5 = abstain (PAN 2014-2023)
  [disk]. Metrics (PAN 2020-2023): ROC-AUC; c@1 (Penas & Rodrigo 2011) = (n_ac + n_ac * n_u / n) / n, which credits
  abstentions at the system's accuracy; F1 (ignores abstentions); F0.5u (Bevendorff et al. 2019 NAACL) = 1.25*n_tp /
  (1.25*n_tp + 0.25*(n_fn + n_u) + n_fp), which treats abstentions as false negatives and weights precision; complement
  of the Brier score (added 2021, "a straightforward, strictly proper scoring rule"); final ranking = mean of the
  five [disk]. Kestemont et al. 2016 report AUC x c@1 and use approximate randomisation for significance [disk].
- PAN 2021 open-set fanfiction (19,999 test pairs): top boenninghoff21 AUC 0.987, c@1 0.950, F1 0.952, F0.5u 0.938,
  Brier 0.945, overall 0.955; baselines = PPM compression + logistic regression, naive char-4-gram cosine, short-text
  unmasking [disk]. Systems "benefitted from the abundant calibration materials".
- PAN 2022 cross-discourse (essays, emails, texts, memos): near chance; the char-n-gram cosine baseline
  (cngdist) ranked first overall (0.600; AUROC 0.546) above all neural submissions [disk]. PAN 2023 (essays, emails,
  interviews, speech): "overall effectiveness ... quite low"; best systems = pretrained LM + contrastive learning, but
  "a naive distance-based baseline trained on character n-grams is very competitive" [disk].
- PAN 2024 "Voight-Kampff" generative-AI AV (with ELOQUENT): pairwise "which of these two texts is human"; 70 builder
  datasets, 34 teams; submitted classifiers "handily" separated human from machine text, yet every breaker dataset fooled
  some classifier; 2025 moved to single-text human-vs-AI with more obfuscation [web: CEUR Vol-3740 paper 225; Vol-4038
  paper 277]. Huang, Murakami & Grieve's ALM-based entry reported a mean score of 0.979 [web: CEUR Vol-3740 paper 245].

### F7. Biases, topic leakage and shortcut features

- Bevendorff et al. (2019, "Bias analysis and mitigation in the evaluation of authorship verification", ACL) [disk]:
  a "Basic and Fairly Flawed" verifier topped PAN by exploiting (B1) corpus-relative features (IDF computed on the test
  corpus), (B2) feature scaling, (B3) plain-text heterogeneity - converter/transcriber artefacts such as ASCII vs Unicode
  ellipses, quote marks, em dashes, encodings, (B4) population homogeneity, (B5) accidental text overlap.
  For Clay, B3 is the big one: genuine papers are PDF extractions (ligatures, hyphenation, curly quotes, page furniture),
  generated papers are LaTeX/Markdown. Unless both pass through the same pipeline, any classifier will learn the
  converter, not the author.
- Wegmann, Schraagen & Nguyen (2022, RepL4NLP, arXiv 2204.04907) [disk]: AV-trained style embeddings encode topic
  because authors write about recurring topics; controlling content with conversation labels (contrastive CAV setup)
  gives the most content-independent representation; STEL-or-Content probes whether a model prefers same-style over
  same-content alternatives.
- Sawatphol, Udomcharoenchaikit & Nutanong (2024, TACL 12:1363-1377, arXiv 2407.19164) [web]: topic leakage persists
  in "cross-topic" AV test sets, inflating scores and destabilising rankings; HITS samples topic-heterogeneous
  evaluation sets; RAVEN adds a topic-shortcut test. Per Wang's survey [disk], conventional cross-topic splits have
  train-test topic similarity above 0.960 and a content-words-only model reached AUC 0.95 on a "cross-topic" benchmark.
- H. Wang (arXiv 2310.00436 v2, 2026, survey of authorship identification under domain shift) [disk]: "no stylistic
  feature should be assumed to identify authors independently of topic"; how long texts are chunked can reverse model
  rankings (Rivera Soto et al. 2026; Kiefer et al. 2026, as cited); retraining a Siamese RoBERTa on content-masked text
  costs only 0.045 F1 on Amazon (Zhu & Jurgens 2021, as cited).
- Clay-specific consequence: Claypool's and the user's papers share one topic cluster (latency, frame rate, games, QoE).
  Random impostors from other fields would let any model win on topic. Impostors and "generic LLM" negatives must be
  topic-matched (the existing `scripts/download_impostors.py` arXiv queries already target the same topics), and
  validation must include a topic-shortcut probe.

### F8. Neural style/authorship embeddings that fit a 10 GB GPU

| Model (HF id) | Backbone, size | Training data / objective | Notes for Clay |
|---|---|---|---|
| rrivera1849/LUAR-MUD | DistilRoBERTa, 82.5M params, 512-d | Reddit Million User Dataset, episodes of texts per author (card example: 16 texts x 32 tokens) | needs fixed episode_length; one vector per episode; Apache-2.0 [disk] |
| rrivera1849/LUAR-CRUD | same | 5M Reddit users, 2015-2019 | Apache-2.0 [disk] |
| rrivera1849/LUAR-MUD-MV-Qwen | Qwen3-0.6B, 0.60B params | MUD, multi-vector (one vector per text, MaxSim) | MRR 0.5706 -> 0.6564 vs LUAR-MUD on MUD test; ~2.4 GB fp32 [disk] |
| AnnaWegmann/Style-Embedding | RoBERTa-base, 768-d | Reddit CAV triplets with conversation content control, TripletLoss cosine margin 0.5, 4 epochs | sentence-transformers; sentence/paragraph level [disk] |
| StyleDistance/styledistance | RoBERTa-base, 124.6M | SynthSTEL synthetic near-paraphrases over 40 style features + Wegmann Reddit data | strongest content independence on STEL-or-Content; MIT [disk] |
| AIDA-UPM/star | RobertaModel; card loads the roberta-large tokenizer | supervised contrastive pretraining on social media (Huertas-Tato et al., arXiv 2310.11081) | baseline in Zeng & Nini 2026 and OSST [disk] |

- All of these run comfortably in fp16 on an RTX 3080 (10 GB); even a 7-8B LM fits only in 4-bit, so the embedding
  models are the practical neural layer.
- They are trained on Reddit/forums: domain shift to academic prose is untested, and LUAR is explicitly an AV model
  with no content control (StyleDistance paper: LUAR is "content-aware") [disk]. Their raw cosine is therefore an
  input to a calibrated stack, never a score shown directly.
- Rivera Soto et al. (ICLR 2024, arXiv 2401.06712) [disk]: style representations estimated from human text detect
  machine-generated text few-shot, without samples from the generator at training time - so LUAR-type vectors also
  serve the "generic LLM vs human" axis.
- Miralles-Gonzalez et al. (arXiv 2510.13302 v4, 2026, OSST) [disk]: unsupervised AV/AA from LLM log-probabilities
  of a target text conditioned on a one-shot example of the candidate author; beats prompting baselines, competitive
  with LUAR/STAR/StyleEmbedding/StyleDistance at sufficient model scale; performance rises with model size.

### F9. Authorial language models and LM-likelihood-ratio scoring

- Huang, Murakami & Grieve (2024, arXiv 2401.12005; journal version PLOS ONE 2025, doi 10.1371/journal.pone.0327081)
  [web: ar5iv full text]: fine-tune one causal LM per candidate author (GPT-2, 100 epochs) and attribute a questioned
  text to the author whose model gives the lowest perplexity. Macro-accuracy 83.6% on Blogs50 (best of all methods) and
  74.9% on CCAT50 (about equal to the best), data from Tyo et al.'s Valla repo; CCAT50 = 50 authors x 100 texts, about
  50k tokens per author and 506-token test texts - the same order as our 19-paper / ~95k-token user corpus. To reach
  70% accuracy ALMs needed ~40 tokens per test text on Blogs50 but ~400 on CCAT50. Wang's survey [disk] adds that the
  n-gram baseline stayed better on CCAT50 and that these are within-domain results.
- Precursors cited by ALMs [web]: Fourkioti et al. 2019 (perplexity of an LM trained on POS tags); Barlas &
  Stamatatos 2020 (multi-head classifier over a pretrained LM's cross-entropy). Tyo, Dhingra & Lipton (2022, arXiv
  2209.06869, Valla benchmark, 15 datasets) [web]: an n-gram model was best on 5 of 7 attribution tasks (mean 76.50%
  vs 66.71% for BERT); BERT won only where words per author were largest and on AV datasets.
- For verification (one author vs everyone), lowest-perplexity attribution becomes a likelihood ratio:
  mean token log p(x | author LM) - mean token log p(x | reference LM), where the reference LM is trained the same way
  on an equal amount of topic-matched text by other authors. This mirrors LambdaG's design (equal-size reference
  samples, r repetitions) and the score-based LR literature (Ishihara 2022 [disk]); it cancels topic and genre
  predictability that both LMs share. [Design inference; not a published Clay-scale result.]
- OSST (Miralles-Gonzalez et al. 2026) [disk] is a training-free cousin: log p(target | one-shot author example) minus
  a zero-shot or random-anchor baseline; quality grows with model size, which a 10 GB GPU caps (inference: roughly
  <= 3B in fp16 or 7-8B in 4-bit; LoRA training is comfortable at <= 1.5B).

### F10. Evidence on LLM imitation of individual authors (what the evaluator must catch)

- Wang, Tripto et al. (2025, arXiv 2509.14543) [disk]: >40,000 generations per model, 400+ real authors, ensemble of
  attribution, verification, style-matching and AI-detection evaluators; LLMs approximate style in structured formats
  (news, email) but not in blogs/forums.
- Gupta & Ishihara (2026, arXiv 2611.05771) [disk]: six frontier LLMs impersonating product-review authors; the model
  with the best apparent mimicry "extensively copied and reused sentences and phrases from the training texts, at
  levels far exceeding those observed among human authors". A Clay evaluator that rewards similarity without a copy
  guard would reward plagiarism of the authors' own papers.
- Zeng & Nini (2026) [disk]: prompted GPT-4o impersonation failed against six AV systems (F5). Wang's survey [disk]
  cites a char 3-5-gram SVM falling from 0.966 to 0.664 accuracy on LLM imitations of French literary authors, with the
  surviving signal depending on the imitating model (Icard et al. 2026), and post-editing an LLM draft raising its LUAR
  similarity to the writer (Baumler et al.). So imitations can partially fool single-family detectors; fusion of
  families with LLM-imitation negatives in training is the defence.
- PAN 2024 [web]: human-vs-machine was easy for most detectors, but every obfuscated breaker set fooled some detector.
- Binoculars (Hans et al. 2024, arXiv 2401.12070) [web]: zero-shot machine-text detector from the ratio of
  log-perplexity under an observer LM to cross-perplexity with a performer LM; best pair Falcon-7B / Falcon-7B-instruct,
  TPR ~0.87-0.98 at 0.01% FPR on news, creative writing and essays. Two 7B models do not fit 10 GB in fp16; a same-family
  1.5B base/instruct pair is the feasible variant [unverified performance at that size].

### F11. Calibration and an honest "% similarity"

- Raw AV scores are not probabilities. PAN only demands [0,1] scores with 0.5 as the decision point; Brier entered in
  2021 to measure "probabilistic confidence ... in a more fine-grained manner" [disk].
- scikit-learn docs [web]: sigmoid (Platt 1999) vs isotonic (Zadrozny & Elkan 2002); isotonic "is more prone to
  overfitting, especially on small datasets" and matches or beats sigmoid only "when there is enough data (greater than
  ~1000 samples)" (Niculescu-Mizil & Caruana 2005); `CalibratedClassifierCV` fits calibrators on out-of-fold
  predictions (`ensemble=True` averages k pairs); `FrozenEstimator` calibrates a pre-fitted model on disjoint data; a
  lower Brier "does not necessarily mean a better calibrated model"; use reliability diagrams.
- Forensic practice: logistic-regression calibration turns a score into a log-likelihood ratio and logistic-regression
  fusion combines parallel systems into one log-LR (Morrison 2013, Aust. J. Forensic Sci. 45:173-197, arXiv
  2104.08846) [web]; quality is measured by Cllr, Cllr_min (after optimal PAV recalibration) and Ccal_llr = Cllr -
  Cllr_min (Brummer & du Preez 2006) [web; Ishihara 2022 disk]. Faststylometry calibrates Burrows' Delta exactly this
  way: leave-one-book-out Delta values -> `LogisticRegression(class_weight="balanced")` [disk code].
- Ghatpande, Tsuge, Ishihara, Zaitsu & Inaba (2026, arXiv 2606.13991) [web]: fusing stylometric-feature systems with
  embedding-based systems in the LR framework kept "excellent calibration", raised consistent-with-fact LRs, lowered
  contrary-to-fact LRs, improved discriminability; best fused Cllr 0.325 on ~1,000-character blog excerpts.
- An honest headline therefore states its reference class and prior: "P(author | text) = 0.93 against an equal-prior
  mix of topic-matched human papers and LLM papers" is meaningful; "93% similar" with no reference class is not. A
  posterior is also not typicality: a genuine held-out paper can be atypical. Report both the calibrated posterior and
  the percentile of the score among the author's own held-out works, with an interval.

### F12. Validation with few works and near-duplicate versions

- Eder (2017) [disk] and fastStylometry [disk] use leave-one-text-out; Kestemont et al. (2016) split Latin authors
  into disjoint development/test halves and calibrated on development only [disk]. Bevendorff et al. (2019) show that
  reusing texts or chunks across same-author cases (B4) and accidental overlap (B5) inflate AV scores [disk].
- Clay corpus facts (computed this session from `corpus/corpus_index.csv` and `corpus/text/*.json`): usable documents
  = claypool_first 43 (median 4,596 words), claypool_lab 147, tokey_first 19 (median 3,739; ~71k words in total),
  tokey_coauthor 3, impostor 25 (+82 topic-matched arXiv papers, pdf+json, in `corpus/impostors/arxiv`);
  227 distinct works, 40 with several versions (TR -> conference -> journal). `build_corpus.py` links versions by
  7-word-shingle containment >= 0.12 with union-find.
- Cross-work self-reuse (my measurement, alphanumeric 7-grams, 237 docs, pairs with different `work_id`): same-group
  median 0.000, p95 0.0027, p99 0.036, p99.9 0.158, max 0.262 (satellite-TCP series; the user's QoMEX 2025 and i3D 2026
  stutter papers share 0.190); different-group p99 0.0042, max 0.117. Project "families" therefore leak text across
  work_ids, and a new paper on one of these topics belongs to that topic's family.
- sklearn `LeaveOneGroupOut` / `GroupKFold` / `StratifiedGroupKFold` implement grouped CV; groups must be families, and
  everything fitted on data (MFW list, z-score means/SDs, IDF, impostor selection, LoRA adapters, calibrator) must be
  refit inside each fold, otherwise B1-type leakage returns.

## Existing tools and code

- Clay already has: `evaluator/clayvaluator/ingest.py` (PDF/LaTeX/Markdown/text -> structured doc; `normalize_chars`,
  `Dehyphenator`, `body_paragraphs`, `plain_text`), `evaluator/clayvaluator/lexicons.py` (function words, hedges,
  boosters, attitude, self-mention, transitions, frame markers, reporting verbs, `LLM_TELL_CANDIDATES`),
  `scripts/build_corpus.py` (7-gram containment links, union-find `work_id`), `scripts/download_impostors.py`
  (topic-matched arXiv impostors, one per first author).
- stylo (R; Eder, Rybicki & Kestemont 2016): `imposters()`, `imposters.optimize()`, `dist.wurzburg`, `dist.minmax`,
  `classify`, `rolling.classify`, `samplesize.penalize` [disk]. GI reference code with min-max:
  github.com/mikekestemont/ruzicka (linked from Eder's blog) [disk].
- faststylometry (Python, MIT): Burrows' Delta + leave-one-out logistic calibration [disk].
- LUAR training/eval code github.com/llnl/luar; HF `rrivera1849/LUAR-MUD`, `-CRUD`, `-MUD-MV-Qwen` [disk].
  Style-Embedding code github.com/nlpsoc/Style-Embeddings, HF `AnnaWegmann/Style-Embedding`; HF
  `StyleDistance/styledistance` (+ `styledistance_synthetic_only`, multilingual `mstyledistance`); HF `AIDA-UPM/star`.
- ALMs scripts: anonymous.4open.science/r/ALMs-4DC5 (from the paper) [web]; Valla benchmark github.com/JacobTyo/Valla
  [web]. LoRA via `peft` + `transformers` (+ `bitsandbytes` for 4-bit) - standard, nothing Clay-specific.
- LambdaG: algorithm fully specified in arXiv 2403.08462 [disk]; Nini's R package `idiolect` is reported to implement
  it [unverified]; a Python port (POSNoise via spaCy + interpolated Kneser-Ney, N = 10) is ~200 lines.
- POSNoise / TextDistortion: algorithms in the papers [disk]; TextDistortion code linked from paperswithcode [disk];
  official POSNoise keep-list availability [unverified].
- PAN 2024 GenAI-AV code and data: github.com/pan-webis-de/pan24-generative-ai-authorship-verification [web].
  Binoculars reference implementation exists (HF blog, arXiv 2401.12070) [web; repo not checked].
- scikit-learn: `LogisticRegression`, `CalibratedClassifierCV`, `FrozenEstimator`, `calibration_curve`,
  `brier_score_loss`, `roc_auc_score`, `GroupKFold`, `StratifiedGroupKFold`, `LeaveOneGroupOut` [web].
- LLM excess-vocabulary list (Kobak et al.): `research_dl/llm_tells/kobak_excess_words.csv` (downloaded earlier) [disk].

## DECISIONS for Project Clay

D1. Architecture. Two independent verifiers, one per target author (A1 = user, first-author works only; A2 = Claypool,
    first-author works), each = component scorers C0-C7 -> logistic-regression fusion -> calibrated posterior, plus a
    copy-guard gate (D3) and a localizer (D13). Claypool-lab papers with other first authors are hard negatives for A1
    and a reported intermediate class for A2 (not training negatives for A2). Output per author: P(author), log10 LR,
    typicality percentile, 90% interval, inconclusive flag, and sub-scores vs humans and vs LLMs.

D2. One text pipeline for everything (bias B3). Generated papers are compiled with Tectonic and re-extracted with
    `ingest.extract_pdf`, exactly like the corpus; then one normaliser: drop references, captions, tables, equations,
    footnotes, headings; citations -> `<CIT>`, numbers -> `#`, URLs removed, quotes/dashes/ligatures unified.
    Acceptance test: on papers with LaTeX sources (the user's own, else generated ones), |score(PDF route) -
    score(LaTeX route)| <= 3 points; otherwise the normaliser is fixed before any model is trusted.

D3. Copy guard. Before any scoring, mask every span covered by a 7-gram (alphanumeric, lowercased) shared with any
    corpus document; report max per-document containment. Flag "verbatim reuse" if > 0.036 (p99 of same-author
    cross-work pairs, F12) and "copying" if > 0.158 (p99.9). Scores are always computed on the masked text, so copying
    can never raise a score (Gupta & Ishihara 2026).

D4. C1 Cosine Delta (doc level only). Word tokens; MFW list and z-score means/SDs fitted on the fold's reference set
    (author training works + background impostors, never the test text); n_w = 500 with 20% culling (sweep 300/500/
    1,000 and a POS-filtered "no nouns/proper nouns" variant); similarity = cosine to the author centroid. Not reported
    below 1,500 body words (Eder 2015/2017).

D5. C2 General Imposters. Two runs, averaged: (a) word unigram relative frequencies, top 2,000 MFW; (b) char 4-grams
    of DV-MA text (D6). Distance min-max (Ruzicka); 100 iterations; 50% of features per iteration; impostor pool per
    problem = the 200 background documents (all, if fewer) nearest to the test text (cosine on the same features); 50%
    per iteration; each author training work is a separate candidate. Score = proportion of wins, logit with (s*100+0.5)/
    101 smoothing for fusion; abstention band [p1, p2] grid-searched on c@1 for PAN-style reporting only.

D6. C3 Topic-masked char n-grams. DV-MA (Stamatatos 2017) keeping the k = 300 most frequent words of a general-English
    list such as `wordfreq.top_n_list("en", k)` (not the Clay corpus, which would keep "latency"/"frame"); sweep k in
    {100, 300, 1,000}. Char 4-grams (+3, 5
    typed variants), min count 5 in the training fold, sublinear tf-idf with idf from the training fold only, L2 norm,
    L2 logistic regression (C = 1) author-vs-negatives. Usable from ~300 words, so it also scores sections.

D7. C4 LambdaG grammar LR. POSNoise via spaCy, sentence split, author grammar model = interpolated Kneser-Ney token
    n-gram LM, N = 10, D = 0.75; r = 30 reference models, each on a random sample of background-impostor sentences equal
    in count to the author's; score = mean per-token log-ratio. Keep per-token contributions for advice.

D8. C5 ALM likelihood ratio. Base `Qwen2.5-1.5B` in bf16 (fallback GPT-2-medium); LoRA r = 16, alpha = 32, dropout 0.05,
    lr 2e-4, seq 1,024, 3 epochs fixed (sweep {1, 3, 10}) - identical recipe for the author adapter and for r = 3
    reference adapters trained on equal-token samples of topic-matched impostor text. Score = mean token log p_author -
    mean_r log p_ref over masked text, plus per-sentence values. Retrain per fold (user: 19 LOWO folds; Claypool: 10
    grouped folds); cache adapters.

D9. C6 Neural style embeddings, frozen (no fine-tuning: too few positives). LUAR-MUD with episodes of 16 chunks x 64
    tokens (sweep 32/64/128: chunking changes rankings), StyleDistance and Style-Embedding on <=128-token paragraph
    windows averaged per document. Score = mean cosine to author centroid minus mean cosine to background-impostor
    centroid; alternate = share of author items among k = 10 nearest neighbours. LUAR-MUD-MV-Qwen (0.6B) as an
    ablation arm.

D10. C7 LLM-likeness and C0 interpretable profile. C7 = base-model mean log-perplexity (free from D8), Kobak
    excess-word rate per 1,000 words, `LLM_TELL_CANDIDATES` rate, and optionally Binoculars-small (Qwen2.5-1.5B base vs
    instruct) kept only if it adds AUC in ablation. C0 = `lexicons.py` + sentence/paragraph-length features as z-scores
    against the author's LOWO distribution; fused as a diagonal-Mahalanobis distance and reused for advice.

D11. Fusion and calibration. Standardise each component score inside the fold; L2 logistic regression on out-of-fold
    scores, C picked by nested grouped CV from {0.01, 0.1, 1, 10}, `class_weight="balanced"` (equal priors), i.e.
    logistic-regression fusion = calibration (Morrison 2013). No isotonic at document level (n << 1,000). Fit the final
    model on all folds and score new text with the mean log-odds of the K fold models (spread -> interval). Window
    scores get a separate Platt fit on window-level out-of-fold data.

D12. What "% similarity" means. Headline = 100 x P(author | text) against a stated equal-prior reference mix of 50%
    topic-matched human papers and 50% LLM papers (generic + imitation), shown with a 90% interval and the percentile of
    the score among the author's own held-out works. "Inconclusive" if < 1,500 body words or interval width > 30
    points. The 95% goal = P(user) >= 0.95 AND typicality >= 25th percentile of genuine held-out user works AND copy
    guard passed AND the sealed evaluator (D15) agrees; if genuine held-out works themselves rarely reach 0.95, report
    that and use "inside the genuine band" instead of moving the goalposts silently.

D13. Localized advice. Score paragraph windows (>= 80 words) with C3, C4, C5, C6 window scores and a window-level
    fusion; show the 5 lowest windows, each with: largest C0/C1 profile deviations (feature, value vs author mean +- SD,
    direction), the LambdaG/ALM tokens with the most negative contributions, LLM-tell hits, and the counterfactual gain
    in document P(author) when that window is removed.

D14. Validation design.
    - Groups = families: union-find over 7-gram containment >= 0.05 (stricter than the build's 0.12, because cross-work
      reuse reaches 0.26); report LOWO-by-family (primary) and LOWO-by-work_id (secondary).
    - Positives: one canonical version per work (most complete, usually the journal or latest), scored out-of-fold;
      every fitted object (MFW, z-scores, idf, impostor ranking, adapters, calibrator) refit inside each fold.
    - Negatives (grouped by first author or generating prompt): topic-matched human >= 150 docs (extend the arXiv pull
      from 82 to >= 300 and split it 50/50 by first author into a background half used inside C2/C4/C5/C6 and a test
      half used only as negatives); claypool_lab first-author papers (A1 only); LLM content-matched papers >= 60
      (2-3 model families, each generated from a held-out genuine work's abstract, outline and results); LLM imitations
      prompted with author samples >= 40; skill outputs tracked separately and never used to fit the final calibrator.
    - Metrics with 95% group-bootstrap CIs (2,000 resamples): AUC, c@1, F0.5u, Brier complement, PAN mean; Cllr,
      Cllr_min, Ccal_llr; ECE (10 equal-mass bins); TPR at 5% FPR against LLM imitations.
    - Probes: topic-shortcut model (noun-only TF-IDF) must score AUC <= 0.65 on the same splits, else negatives are not
      topic-matched enough; length curve at 250/500/1,000/2,000/4,000 words (minimum reportable length = shortest
      with AUC >= 0.90); component ablations; Claypool drift check (train all years vs 2010+, test on 2015+).
    - Plots: ROC per negative class; reliability diagram; strip/violin of P(author) per class (genuine held-out, lab,
      topic-matched human, LLM generic, LLM imitation, skill outputs); length curve; ablation bars; Tippett plot.

D15. Guard against Goodhart. Freeze component hyperparameters at the D4-D10 defaults (sweeps only on the background
    half) and freeze the evaluator before the writing loop. The loop may only see a "dev" evaluator (C0, C1, C3, C6,
    cross-validated fusion on the background half); final numbers come from a "sealed" evaluator (all of C0-C7,
    calibrated on the test half and validation negatives) that the loop never queried, plus a blind human pairwise test
    (advisor + two peers) of genuine vs generated paragraphs reported with a binomial CI.

## References

Tags: [web] = seen this session; [disk] = read from the earlier download; [unverified] = not confirmed here.
- Bevendorff, Stein, Hagen & Potthast (2019). Generalizing Unmasking for Short Texts. NAACL-HLT 2019. [disk]
- Bevendorff, Stein, Hagen & Potthast (2019). Bias Analysis and Mitigation in the Evaluation of Authorship Verification. ACL 2019. [disk]
- Bevendorff et al. (2024). Overview of the "Voight-Kampff" Generative AI Authorship Verification Task at PAN and ELOQUENT 2024. CEUR-WS Vol-3740, 2486-2506. https://ceur-ws.org/Vol-3740/paper-225.pdf [web]; PAN 2025 overview https://ceur-ws.org/Vol-4038/paper_277.pdf [web, not read]
- Brummer & du Preez (2006). Application-independent evaluation of speaker detection (Cllr). Computer Speech & Language 20. [unverified details]
- Eder (2015). Does size matter? Authorship attribution, small samples, big problem. DSH 30(2):167-182. [as cited in Eder 2017, disk]
- Eder (2017). Short samples in authorship attribution: a new approach. DH2017 abstract. [disk]
- Eder, Rybicki & Kestemont (2016). Stylometry with R: a package for computational text analysis. R Journal 8(1):107-121. [disk]; stylo `imposters` manual (rdrr.io) and Eder's imposters blog post [disk]
- Evert, Proisl, Jannidis, Pielstrom, Schoch & Vitt (2015). Towards a better understanding of Burrows's Delta in literary authorship attribution. CLfL@NAACL 2015, 79-88. https://preview.aclanthology.org/moar-dois/W15-0709.pdf [web+disk]
- Evert, Proisl, Jannidis, Reger, Pielstrom, Schoch & Vitt (2017). Understanding and explaining Delta measures for authorship attribution. DSH 32(suppl_2):ii4-ii16. https://doi.org/10.1093/llc/fqx023 [web]
- Fast Data Science. faststylometry (Burrows' Delta + calibration). https://github.com/fastdatascience/faststylometry [disk]
- Ghatpande, Tsuge, Ishihara, Zaitsu & Inaba (2026). Fusing Stylometric and Embedding Systems to Estimate Authorship Likelihood Ratios in Japanese. arXiv 2606.13991. https://arxiv.org/abs/2606.13991 [web]
- Gupta & Ishihara (2026). How Well Can Large Language Models Impersonate Individual Authors? A Comparative Evaluation. arXiv 2611.05771. [disk]
- Halvani & Graner (2021). POSNoise: An Effective Countermeasure Against Topic Biases in Authorship Analysis. arXiv 2005.06605. [disk]
- Hans et al. (2024). Spotting LLMs With Binoculars: Zero-Shot Detection of Machine-Generated Text. ICML 2024. https://arxiv.org/abs/2401.12070 [web]
- Huang, Murakami & Grieve (2024). ALMs: Authorial Language Models for Authorship Attribution. https://arxiv.org/abs/2401.12005 (full text via ar5iv) [web]; PLOS ONE 2025, doi 10.1371/journal.pone.0327081 [web, not read]
- Ishihara (2022). Mahalanobis distance with an adapted within-author covariance matrix: an authorship verification experiment. DSH 37(4):1051ff. https://academic.oup.com/dsh/article/37/4/1051/6547740 [disk]
- Kestemont, Stover, Koppel, Karsdorp & Daelemans (2016). Authenticating the writings of Julius Caesar. Expert Systems with Applications 63:86-96. [disk]
- Kestemont, Manjavacas, Markov, Bevendorff, Wiegmann, Stamatatos, Stein & Potthast (2020; 2021). Overview of the Cross-Domain Authorship Verification Task at PAN 2020 / PAN 2021. CLEF Working Notes. [disk]
- Khonji & Iraqi (2014). A Slightly-modified GI-based Author-verifier with Lots of Features (ASGALF). PAN@CLEF 2014. [disk]
- Kobak, Gonzalez-Marquez, Horvat & Lause (2024/2025). Delving into LLM-assisted writing in biomedical publications through excess vocabulary. arXiv 2406.07016. [disk]
- Koppel & Winter (2014). Determining if two documents are written by the same author. JASIST 65(1):178-187. [disk, slide version]
- Miralles-Gonzalez, Huertas-Tato, Martin & Camacho (2026). One-shot style transfer LLM log-probabilities for authorship attribution and verification. arXiv 2510.13302. [disk]
- Morrison (2013). Tutorial on logistic-regression calibration and fusion: converting a score to a likelihood ratio. Aust. J. Forensic Sci. 45:173-197. https://arxiv.org/abs/2104.08846 [web]
- Niculescu-Mizil & Caruana (2005). Predicting good probabilities with supervised learning. ICML 2005; Platt (1999); Zadrozny & Elkan (2002) - as cited by scikit-learn. [web]
- Nini, Halvani, Graner, Titze, Gherardi & Ishihara (v3 2026). Grammar as a behavioral biometric: Using cognitively motivated grammar models for authorship verification (LambdaG). arXiv 2403.08462. [disk]
- Patel, Zhu, Qiu, Horvitz, Apidianaki, McKeown & Callison-Burch (2025). StyleDistance: Stronger Content-Independent Style Embeddings with Synthetic Parallel Examples. arXiv 2410.12757. [disk]
- Penas & Rodrigo (2011). A Simple Measure to Assess Non-response (c@1). ACL-HLT 2011. [disk]
- Rivera-Soto et al. (2021). Learning Universal Authorship Representations (LUAR). EMNLP 2021. https://aclanthology.org/2021.emnlp-main.70.pdf (linked from the HF card) [disk]
- Rivera Soto, Koch, Khan, Chen, Bishop & Andrews (2024). Few-Shot Detection of Machine-Generated Text Using Style Representations. ICLR 2024, arXiv 2401.06712. [disk]
- Sapkota, Bethard, Montes-y-Gomez & Solorio (2015). Not All Character N-grams Are Created Equal: A Study in Authorship Attribution. NAACL-HLT 2015. [disk]
- Sawatphol, Udomcharoenchaikit & Nutanong (2024). Addressing Topic Leakage in Cross-Topic Evaluation for Authorship Verification. TACL 12:1363-1377. https://aclanthology.org/2024.tacl-1.75 [web]
- scikit-learn developers. Probability calibration, User Guide 1.16. https://scikit-learn.org/stable/modules/calibration.html [web, fetched 2026-12-03]
- Seidman (2013). Authorship Verification Using the Impostors Method (GenIM). PAN@CLEF 2013. [disk]
- Smith & Aldridge (2011). Improving authorship attribution: optimizing Burrows' Delta method. J. Quantitative Linguistics 18(1):63-88. [cited by Kestemont 2016 and Evert 2015; not read]
- Stamatatos (2009). A survey of modern authorship attribution methods. JASIST 60(3):538-556. [not re-read]
- Stamatatos (2017). Authorship Attribution Using Text Distortion. EACL 2017. [disk]
- Stamatatos, Kestemont, Kredens, Pezik, Heini, Bevendorff, Stein & Potthast (2022); Stamatatos, Kredens, Pezik, Heini, Bevendorff, Stein & Potthast (2023). Overview of the Authorship Verification Task at PAN 2022 / PAN 2023. CLEF Working Notes. [disk]
- Sundararajan & Woodard (2018). What constitutes "style" in authorship attribution? COLING 2018. [disk]
- Tyo, Dhingra & Lipton (2022). On the State of the Art in Authorship Attribution and Authorship Verification. https://arxiv.org/abs/2209.06869 [web]
- Wang, H. (v2 2026). Authorship identification under domain shift: a survey of stylistic measures and learned author representations. arXiv 2310.00436. [disk]
- Wang, Tripto, Park, Li & Zhou (2025). Catch Me If You Can? Not Yet: LLMs Still Struggle to Imitate the Implicit Writing Styles of Everyday Authors. arXiv 2509.14543. [disk]
- Wegmann, Schraagen & Nguyen (2022). Same Author or Just Same Topic? Towards Content-Independent Style Representations. RepL4NLP 2022, 249-268. https://aclanthology.org/2022.repl4nlp-1.26/ [disk]
- Zeng & Nini (2026). Authorship Impersonation via LLM Prompting does not Evade Authorship Verification Methods. arXiv 2603.29454. [disk]
