# Topic 38: Machine learning and foundation models

**Notebook:** `38a` [Python](../../modules/38_machine_learning/38a_a_model_that_looks_right.ipynb), `38b` [Python](../../modules/38_machine_learning/38b_what_the_model_learned.ipynb), `38c` [Python](../../modules/38_machine_learning/38c_when_someone_else_tests.ipynb), step 40 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **38a, A model that looks right.** A model that [reads](../terms/read.md) DNA and says where a protein binds can reach a score of 0.9 and still be worthless. The score depends on which windows we call negative, on how the windows are split into training and test, and on how many negatives the test holds. How do we build such a model, and how do we tell a real result from a result that comes from the way the data were arranged?
- **38b, What the model learned.** The model of lesson 38a counts [words of](../terms/k-mer.md) six letters and reaches an [AUROC](../terms/auroc.md) of 0.79 against negatives of the same base composition. The protein itself reads one pattern of nineteen letters. What does that pattern look like as mathematics, how much better is a model that is given it, and why does a perfect match still not mean that the protein is there?
- **38c, When someone else tests the model.** A new model is published with a number that beats the old one. Before that number means anything, two things have to be true. The new model has to beat the simplest thing that could work, and the gap has to be larger than the noise of the test. How do we build that ladder of simple models, how do we put an interval on a difference, and what happened when outside groups did this for the [foundation models](../terms/foundation-model.md) of biology?

## The biology in one picture

![Cohesin, CTCF with its eleven zinc fingers, loop extrusion, and measured numbers for both proteins](../../modules/38_machine_learning/figures/Hansen2020_fig2.jpg)

**Figure 1. What [CTCF](../terms/ctcf.md) is and how much of it there is.** (a) Cohesin and the proteins that control it. (b) CTCF: a short N-terminal part, eleven zinc fingers in the middle, a C-terminal part, and under it the piece of DNA the fingers read. (c) Cohesin pulls DNA through its ring and stops when it meets CTCF bound in the opposite direction, which is how a loop is made. (d) Measured numbers for mouse stem cells and HeLa cells. About 217,200 CTCF proteins per cell in mouse stem cells and about 180,000 in HeLa. About half of the CTCF places are occupied at any moment, and a bound protein stays for one to four minutes.

**What to take from it:** the same sequence is bound in one cell and free in the next, and panel d says so in numbers. About half of the places that can bind CTCF are bound at any moment. A model that reads sequence alone cannot know which half, so there is a ceiling on how well it can do, and that ceiling has nothing to do with the model.

*Source: Fig. 2 of Hansen (2020), Nucleus 11:132, [10.1080/19491034.2020.1782024](https://doi.org/10.1080/19491034.2020.1782024), CC BY.*

## Key equations

### 38a: A model that looks right

**The features.** A window of $L = 150$ letters holds $L - k + 1$ words of $k = 6$ letters. DNA has two strands, and a protein can bind either way round, so a word and its reverse complement are the same event and are counted together. Of the $4^6 = 4096$ words this leaves 2080 counts. Window $i$ becomes a vector $x_i$ of those counts.

**The model.** [Logistic regression](../terms/logistic-regression.md) gives the chance that a window is a [peak](../terms/peak.md):

$$\Pr(y_i = 1 \mid x_i) = \frac{1}{1 + e^{-(w^{\top} x_i + b)}} \tag{38.1}$$

The weights $w$ are chosen to make the training [labels](../terms/permutation-test.md) as likely as possible, with a penalty that keeps them small:

$$\min_{w, b} \; \frac{1}{2} \lVert w \rVert^2 + C \sum_i \left[ -y_i \log p_i - (1 - y_i) \log (1 - p_i) \right] \tag{38.2}$$

The sum is the [cross-entropy](../terms/cross-entropy.md), which is small when the model gives a high chance to the label that is true. $C$ says how much the fit matters against the penalty. We use $C = 0.003$, which is a strong penalty, because there are 2080 features and a few thousand windows. Every feature is standardised first, so that a common word and a rare word start on the same scale.

**The two scores.** The AUROC is the chance that a random peak window gets a higher score than a random window without a peak. It does not change when negatives are added, because it is a statement about pairs. The AUPRC is the area under the curve of [precision](../terms/precision-and-recall.md) against recall, and precision is the share of true peaks among the windows the model calls peaks. Adding negatives adds false positives, so the AUPRC falls. A useless model has an AUROC of 0.5 and an AUPRC equal to the share of positives in the test set (Saito and Rehmsmeier 2015).

**[Leakage](../terms/data-leakage.md).** Leakage is any way in which the training set can tell us something about the test set that we would not have before the test. Two windows that overlap in the genome are nearly the same window, so putting one in training and the other in the test is leakage. Kapoor and Narayanan (2023) sort the cases into eight kinds, and step 7 builds one of them on purpose.

**What you see**

* The three chromosomes are 64.4, 46.7 and 50.8 million letters long. A large part of chromosomes 21 and 22 is N, which means the [assembly](../terms/assembly.md) has no sequence there. Those pieces are the short arms, which hold repeats that no one has pieced together.
* The sequence is read once into memory as numbers, 0 to 3 for the four letters. Every later step is arithmetic on those numbers, which is what makes the notebook fast.

### 38b: What the model learned

**From counts to a score.** [The profile](../terms/sequence-profile.md) is a table $n_{b,j}$: how often base $b$ was seen at position $j$ among the known sites. One pseudo-count is added, so that a base never seen does not give minus infinity:

$$f_{b,j} = \frac{n_{b,j} + 1}{\sum_{b'} n_{b',j} + 4}, \qquad w_{b,j} = \log_2 \frac{f_{b,j}}{0.25} \tag{38.3}$$

A table of these numbers is called a [position weight matrix](../terms/position-weight-matrix.md). The score of a piece of DNA $s_1 \dots s_{19}$ is $\sum_j w_{s_j, j}$. It is the log of the odds that the piece came from the profile rather than from DNA with equal base frequencies. The information content of a position is $\sum_b f_{b,j} \log_2 (f_{b,j} / 0.25)$, and it is 2 bits when one base is certain and 0 bits when all four are equally likely.

**The scan is a [convolution](../terms/convolution.md).** Sliding $w$ along the sequence and taking the sum at every offset is exactly the convolution of the one-hot coded sequence with a filter. Taking the largest value over all offsets is max pooling. A convolutional network of the kind in Figure 2 does the same thing with filters it learns from the data instead of a filter taken from a database (Kelley *et al.* 2016). The first layer of such a network is a set of [motif](../terms/motif.md) scans.

**The threshold.** We need a score above which a match counts. The score of a random piece of DNA is a sum of 19 independent draws, one per position. Its distribution can be computed exactly, by convolving the 19 small distributions on a grid of 0.01. A threshold with $p < 10^{-4}$ means that one random piece in ten thousand scores this high, which is the usual choice (Grant *et al.* 2011).

**Choosing a knob.** The penalty $C$ of lesson 38a is a knob. Choosing it by looking at the test chromosome is leakage, so we choose it on chromosome 21 and then train on chromosomes 20 and 21 together. Step 8 measures how much that honesty costs.

**What you see**

* This cell repeats lesson 38a in one piece: the three chromosomes, the peaks, the windows of 150 bp at the summits, and two sets of negatives. The numbers are the same, because the seed is the same.
* From here on the windows do not change. Only what we compute from them changes.

### 38c: When someone else tests the model

**The [bootstrap](../terms/bootstrap.md).** The test set is 2,027 windows. Draw 2,027 of them with replacement, compute the AUROC on that draw, and repeat 2,000 times. The middle 95 % of those values is an interval for the AUROC. It answers one question only: how much would the number move if we had tested on another sample of windows of the same kind. It says nothing about another [cell type](../terms/cell-type-annotation.md), another protein or another genome.

**Paired differences.** To compare two models, compute both on the same draw and keep the difference. Scores of two models on the same windows move together, so the interval of the difference is much narrower than the two separate intervals suggest. If the interval of the difference contains zero, the test cannot tell the two models apart.

**The [learning curve](../terms/learning-curve.md).** Train the same model on $n$ windows for several values of $n$ and plot the score against $n$. If the curve is still rising at the largest $n$, more data would help. If it is flat, more data would not, and only a different model or different features could.

**Trees instead of a line.** A boosted tree model adds small trees one after another, each fitted to what the ones before got wrong. It can use a feature in one range and ignore it in another, which a linear model cannot. The price is more knobs, longer fitting and no single weight per feature to read.

**What you see**

* The cell rebuilds everything the earlier lessons made: the windows, the GC matched negatives, the word counts and the motif score. The seed is the same, so the numbers are the same.
* 3,045 windows go into training and 2,027 into the test. Half of each are peak windows.

## The steps, and where they come from

### 38a: A model that looks right

| step | what happens | source |
|---|---|---|
| 1 the labels | peaks of a CTCF experiment, called by the ENCODE pipeline | Landt *et al.* 2012, ENCODE Consortium 2020 |
| 2 the windows | 150 bp at every summit; negatives drawn away from peaks and away from the blacklist | Amemiya *et al.* 2019, Kelley *et al.* 2016 |
| 3 the features | how often each word of six letters occurs, a word and its reverse complement counted together | Ghandi *et al.* 2014 |
| 4 the model | logistic regression with a ridge penalty | Ghandi *et al.* 2014 |
| 5 the controls | shuffled labels, GC content alone, negatives matched for GC content | Whalen *et al.* 2022 |
| 6 the split | by chromosome instead of at random | Whalen *et al.* 2022, Kapoor and Narayanan 2023 |
| 7 the test balance | the same model scored at one negative per positive and at twenty | Saito and Rehmsmeier 2015 |

### 38b: What the model learned

| step | what happens | source |
|---|---|---|
| 1 the profile | counts of bases at 19 positions, turned into log odds against a flat background | Rauluseviciute *et al.* 2024 |
| 2 the threshold | the distribution of the score on random DNA, worked out exactly | Grant *et al.* 2011 |
| 3 the scan | the matrix is slid along the window on both strands | Grant *et al.* 2011 |
| 4 one filter | the strongest match in a window as the only feature | Kelley *et al.* 2016 |
| 5 the summit | how far the best match sits from the highest point of the peak | Landt *et al.* 2012 |
| 6 the whole chromosome | every match on chromosome 22, and how many of them are bound | Grant *et al.* 2011 |
| 7 the word weights | what the model of lesson 38a put its weight on | Ghandi *et al.* 2014 |
| 8 the penalty | chosen on a chromosome that is not the test chromosome | Walsh *et al.* 2021 |

### 38c: When someone else tests the model

| step | what happens | source |
|---|---|---|
| 1 the ladder | seven models on the same split, from one number to boosted trees | Walsh *et al.* 2021 |
| 2 the interval | 2,000 bootstrap draws of the test windows | Saito and Rehmsmeier 2015 |
| 3 the difference | the same draws for two models, so the difference is paired | Walsh *et al.* 2021 |
| 4 more data or more model | the same model trained on 200 to 3,045 windows | Eraslan *et al.* 2019 |
| 5 the published tests | what outside groups found for cell models | Kedzierska *et al.* 2025, Ahlmann-Eltze *et al.* 2025 |
| 6 the report | what has to be written down for the result to be repeatable | Walsh *et al.* 2021, Kapoor and Narayanan 2023 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| CTCF ChIP-seq, two replicates and input, chr20-22 | ENCODE ENCSR000DZN, control ENCSR000EYX | open (ENCODE) |

## Sources

- Ahlmann-Eltze C, Huber W, Anders S (2025). Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines. *Nature methods* 22:1657-1661. [doi](https://doi.org/10.1038/s41592-025-02772-6)
- Amemiya HM, Kundaje A, Boyle AP (2019). The ENCODE [Blacklist](../terms/blacklist.md): Identification of Problematic Regions of the Genome. *Scientific reports* 9:9354. [doi](https://doi.org/10.1038/s41598-019-45839-z)
- Avsec Ž, et al. (2021). Effective gene expression prediction from sequence by integrating long-range interactions. *Nature methods* 18:1196-1203. [doi](https://doi.org/10.1038/s41592-021-01252-x)
- Cui H, et al. (2024). scGPT: toward building a foundation model for single-cell multi-omics using generative AI. *Nature methods* 21:1470-1480. [doi](https://doi.org/10.1038/s41592-024-02201-0)
- ENCODE Project Consortium, et al. (2020). Expanded encyclopaedias of DNA elements in the human and mouse genomes. *Nature* 583:699-710. [doi](https://doi.org/10.1038/s41586-020-2493-4)
- Eraslan G, Avsec Ž, Gagneur J, Theis FJ (2019). Deep learning: new computational modelling techniques for genomics. *Nature reviews. Genetics* 20:389-403. [doi](https://doi.org/10.1038/s41576-019-0122-6)
- Ghandi M, Lee D, Mohammad-Noori M, Beer MA (2014). Enhanced regulatory sequence prediction using gapped k-mer features. *PLoS computational biology* 10:e1003711. [doi](https://doi.org/10.1371/journal.pcbi.1003711)
- Grant CE, Bailey TL, Noble WS (2011). FIMO: scanning for occurrences of a given motif. *Bioinformatics (Oxford, England)* 27:1017-1018. [doi](https://doi.org/10.1093/bioinformatics/btr064)
- Hansen AS (2020). CTCF as a boundary factor for cohesin-mediated loop extrusion: evidence for a multi-step mechanism. *Nucleus (Austin, Tex.)* 11:132-148. [doi](https://doi.org/10.1080/19491034.2020.1782024)
- Ji Y, Zhou Z, Liu H, Davuluri RV (2021). DNABERT: pre-trained Bidirectional Encoder Representations from Transformers model for DNA-language in genome. *Bioinformatics (Oxford, England)* 37:2112-2120. [doi](https://doi.org/10.1093/bioinformatics/btab083)
- Kapoor S, Narayanan A (2023). Leakage and the [reproducibility](../terms/reproducibility.md) crisis in machine-learning-based science. *Patterns (New York, N.Y.)* 4:100804. [doi](https://doi.org/10.1016/j.patter.2023.100804)
- Kedzierska KZ, Crawford L, Amini AP, Lu AX (2025). [Zero-shot](../terms/zero-shot.md) evaluation reveals limitations of single-cell foundation models. *Genome biology* 26:101. [doi](https://doi.org/10.1186/s13059-025-03574-x)
- Kelley DR, Snoek J, Rinn JL (2016). Basset: learning the regulatory code of the accessible genome with deep convolutional neural networks. *Genome research* 26:990-999. [doi](https://doi.org/10.1101/gr.200535.115)
- Landt SG, et al. (2012). [ChIP-seq](../terms/chip-seq.md) guidelines and practices of the ENCODE and modENCODE consortia. *Genome research* 22:1813-1831. [doi](https://doi.org/10.1101/gr.136184.111)
- Rauluseviciute I, et al. (2024). JASPAR 2024: 20th anniversary of the open-access database of [transcription factor](../terms/transcription-factor.md) binding profiles. *Nucleic acids research* 52:D174-D182. [doi](https://doi.org/10.1093/nar/gkad1059)
- Saito T, Rehmsmeier M (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PloS one* 10:e0118432. [doi](https://doi.org/10.1371/journal.pone.0118432)
- Theodoris CV, et al. (2023). Transfer learning enables predictions in network biology. *Nature* 618:616-624. [doi](https://doi.org/10.1038/s41586-023-06139-9)
- Walsh I, et al. (2021). DOME: recommendations for supervised machine learning validation in biology. *Nature methods* 18:1122-1127. [doi](https://doi.org/10.1038/s41592-021-01205-4)
- Whalen S, Schreiber J, Noble WS, Pollard KS (2022). Navigating the pitfalls of applying machine learning in genomics. *Nature reviews. Genetics* 23:169-181. [doi](https://doi.org/10.1038/s41576-021-00434-9)
- Zhou J, Troyanskaya OG (2015). Predicting effects of noncoding variants with deep learning-based sequence model. *Nature methods* 12:931-934. [doi](https://doi.org/10.1038/nmeth.3547)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 36: Networks and multi-omics](topic-36-networks-and-multi-omics.md) | Next: [Topic 42: Multiplexing and demultiplexing](topic-42-multiplexing-and-demultiplexing.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
