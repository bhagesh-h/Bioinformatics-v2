# Topic 26: DNA methylation

**Notebook:** `26a` [Python](../../modules/26_dna_methylation/26a_from_bisulfite_reads_to_calls.ipynb), `26b` [R](../../modules/26_dna_methylation/26b_differentially_methylated_regions.Rmd), `26c` [R](../../modules/26_dna_methylation/26c_arrays.Rmd), `26d` [R](../../modules/26_dna_methylation/26d_cell_mixtures_and_clock.Rmd), `26e` [R](../../modules/26_dna_methylation/26e_aging_clocks_compared.Rmd), step 31 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **26a, DNA [methylation](../terms/methylation.md): from [bisulfite](../terms/bisulfite-conversion.md) [reads](../terms/read.md) to methylation calls.** Some C's in our DNA carry a small chemical mark, a methyl group. A sequencer cannot see it. How do we make it visible, how do we count it at every single C, and how far can we trust the numbers?
- **26b, DNA methylation: from whole genomes to changed regions.** We have the methylation of whole genomes from tumours and from normal tissue. Which regions differ? The sequencing is not deep, only about 4 reads per [CpG](../terms/cpg.md). How can that be enough?
- **26c, DNA methylation: arrays.** An array measures the methylation of 450,000 chosen CpGs without any sequencing. How does this work, what must be cleaned, and which CpGs differ between two kinds of T cells?
- **26d, DNA methylation: mixed cells and the [epigenetic clock](../terms/epigenetic-clock.md).** Blood is a mixture of cells. Can methylation tell us how much of each kind is in it, and what goes wrong if we ignore this? And how can methylation tell a person's age?
- **26e, DNA methylation: aging clocks compared.** Several published clocks read a person's age out of the same methylation array. Do they agree? Which CpGs does each one need, which probes must be thrown away before any clock is run, and what happens when you build a clock on your own samples?

## The biology in one picture

![How Bismark works](../../modules/26_dna_methylation/figures/Krueger2011_fig1.jpg)

**Figure 1. How bisulfite reads are mapped, and how a call is made.** (A) At the top, a piece of DNA with two methyl marks (me). Below it, the same piece after the treatment: plain C's have become T (bold), marked C's are still C. The read no longer fits to the genome. So every C in the read is changed to T, and in a second copy every G to A. The same is done with the genome. Now read and genome fit again. There are four combinations, (1) to (4), one for each strand that the read can come from. The best one wins. (B) After the place is found, the *original* read is laid next to the *original* genome. Capital letters mean methylated, small letters mean not methylated. Z stands for CpG, X for CHG, H for CHH.

**What to take from it:** the change to three letters is only a trick to find the place. The information about the mark is read afterwards from the untouched read. In this lesson we build both parts.

*Source: Fig. 1 of Krueger and Andrews (2011), Bioinformatics 27:1571, [10.1093/bioinformatics/btr167](https://doi.org/10.1093/bioinformatics/btr167). CC BY-NC.*

## Key equations

### 26a: DNA methylation: from bisulfite reads to methylation calls

**What three letters cost.** How often do we find a random piece of $k$ letters by chance? If all letters are equally frequent, there are $4^k$ different pieces, but only $3^k$ with three letters. The human genome has about 6.2 billion places on both strands. For $k = 20$:

$$\frac{6.2 \cdot 10^9}{4^{20}} = 0.006 \qquad\qquad \frac{6.2 \cdot 10^9}{3^{20}} = 1.8 \tag{26.1}$$

With four letters, 20 letters are enough to name a place. With three letters, the same piece fits about twice by pure chance. **So bisulfite reads must be longer.**

**The methylation level** of a CpG is the share of reads with a C: $\hat p = m / n$, with $m$ methylated reads of $n$. Each read is a draw, so $m$ follows a [binomial](../terms/binomial-distribution.md) distribution, and the typical error is

$$\text{SE} = \sqrt{\frac{p (1-p)}{n}} \tag{26.2}$$

**Example:** at $p = 0.5$ and $n = 30$ reads the error is $\sqrt{0.25 / 30} = 0.09$. So even with 30 reads we only know that the value is roughly between 32 and 68 %.

**Interval for few reads.** For small $n$, or near 0 and 100 %, the simple formula fails: 0 of 5 would give an error of zero. The Wilson interval repairs this:

$$\frac{\hat p + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}, \qquad z = 1.96 \tag{26.3}$$

**Conversion.** If a share $r$ of the plain C's escapes the chemical, the measured level is $p_{\text{seen}} = p + (1 - p)\, r$. Turned around: $p = (p_{\text{seen}} - r)/(1 - r)$. **Example:** we see 42 %, and $r = 0.85$ %. Then $p = (0.42 - 0.0085)/0.9915 = 0.415$. For CpGs this is a small change. For a true level near 0 it matters.

**All or nothing.** A read covers 5 CpGs, and the mean level is 50 %. If each CpG were marked independently, all five would be equal with the chance $2 \cdot 0.5^5 = 6$ %. If one chromosome copy is marked and the other is bare, it is 100 %.

### 26b: DNA methylation: from whole genomes to changed regions

![How BSmooth works](../../modules/26_dna_methylation/figures/Hansen2012_fig3.jpg)

**Figure 2. Smoothing step by step.** (a) Each point is one CpG: position from left to right, methylation from bottom to top. We want the level at the orange circle. Only the blue points nearby are used. A parabola (orange line) is fitted through them, and its height at the circle is the answer. This is repeated at every CpG, and gives the black line. (b) The weights: near points count more, and points with many reads count more. (c) Pink: smoothed from deep data (25 reads). Black: smoothed from a fifth of the reads. The lines are almost the same. (d) Tumour (red) and normal (blue): the black lines come from only 4 reads per CpG, the points from an independent experiment with 35.

**What to take from it:** where many neighbours tell the same story, few reads per CpG are enough.

*Source: Fig. 3 of Hansen et al. (2012), Genome Biology 13:R83, [10.1186/gb-2012-13-10-r83](https://doi.org/10.1186/gb-2012-13-10-r83). CC BY.*

**The smoothing.** For the place $x_0$ we choose a window that reaches at least 1,000 bases to both sides and holds at least 70 CpGs with reads. A CpG at the distance $d$ gets the weight

$$w = \left(1 - \left(\frac{d}{h}\right)^3\right)^3 \tag{26.4}$$

where $h$ is the width of the window to one side. **Example:** at half the width, $w = (1 - 0.125)^3 = 0.67$. At the edge it is 0. Inside the window we assume that the level follows a parabola on the logit scale:

$$\log \frac{p(x)}{1-p(x)} = a + b\,(x - x_0) + c\,(x - x_0)^2 \tag{26.5}$$

The three numbers are fitted so that the observed counts of methylated reads become most likely. A CpG with 10 reads counts more than one with 1 read, without extra effort. At $x_0$ the last two terms are zero, so the answer is $e^a / (1 + e^a)$.

**The t-statistic** compares the difference of the group means with the variation between people:

$$t = \frac{\bar p_{\text{cancer}} - \bar p_{\text{normal}}}{\sigma \sqrt{\frac{1}{n_1} + \frac{1}{n_2}}} \tag{26.6}$$

**Example:** 0.40 against 0.04, with $\sigma = 0.03$ and three samples each: $t = 0.36 / (0.03 \cdot 0.816) = 14.7$. Two details are important:

* $\sigma$ comes only from the *normal* samples, because tumours vary so much;
* a standard deviation from three values is very unsure. By chance it can be almost zero, and then $t$ explodes. So all small values are raised to the 75 % quantile, and then averaged over 101 neighbouring CpGs.

**The local correction.** Large blocks shift $t$ over millions of bases. To find the *small* regions inside, a very smooth curve (window 25,000 bases to each side) is subtracted from $t$.

### 26c: DNA methylation: arrays

**Beta and M.** With the brightness $M_{\text{eth}}$ and $U$ of the two signals:

$$\beta = \frac{M_{\text{eth}}}{M_{\text{eth}} + U + 100} \qquad\qquad M = \log_2 \frac{M_{\text{eth}}}{U} \tag{26.7}$$

Beta is the methylated share, from 0 to 1. The 100 keeps very weak signals from giving wild numbers. **Example:** 3,000 and 1,000 give $\beta = 0.73$ and $M = 1.58$. The two are connected by

$$M = \log_2 \frac{\beta}{1 - \beta} \tag{26.8}$$

![Beta against M](../../modules/26_dna_methylation/figures/Du2010_fig1.jpg)

**Figure 2. The same information on two scales.** Horizontal: M. Vertical: beta. The red circles: $M = 0$ is half methylated, $M = 2$ is 80 %, $M = -2$ is 20 %. In the middle the curve is nearly a straight line. At both ends beta hardly moves, while M still changes a lot.

**What to take from it:** beta is easy to understand, so we use it for pictures. M stretches the ends, and this makes the scatter more equal. That is what a test needs.

*Source: Fig. 1 of Du et al. (2010), BMC Bioinformatics 11:587, [10.1186/1471-2105-11-587](https://doi.org/10.1186/1471-2105-11-587). CC BY.*

**The detection [p-value](../terms/p-value.md)** asks: is this brightness more than [background](../terms/background.md)? The array has probes that fit nowhere. Their middle value $m$ and spread $s$ describe the background. The p-value is the chance that a normal distribution with $m$ and $s$ gives a value as high as the one we see.

**DMRcate.** Each CpG has a t-value from limma. DMRcate takes $t^2$ and adds up the neighbours with a bell-shaped weight:

$$S_i = \sum_j K_{ij}\, t_j^2, \qquad K_{ij} = \exp\left(-\frac{(x_i - x_j)^2}{2\sigma^2}\right), \qquad \sigma = \frac{\lambda}{C} = \frac{1000}{2} = 500 \text{ bases} \tag{26.9}$$

**Example:** a CpG at a distance of 500 bases counts $e^{-0.5} = 0.61$, one at 1,000 bases $e^{-2} = 0.14$. Without any effect, each $t^2$ has the mean 1. So $S_i$ is compared with a $\chi^2$ distribution whose scale and degrees of freedom are chosen to fit the number of neighbours: scale $a = \sum K^2 / \sum K$ and degrees of freedom $b = (\sum K)^2 / \sum K^2$. A CpG alone has $a = b = 1$. A CpG with many close neighbours has a larger $b$.

### 26d: DNA methylation: mixed cells and the epigenetic clock

**A mixture is a weighted sum.** At one CpG, let the methylation be 0.90 in T cells and 0.10 in neutrophils. A blood sample with 30 % T cells and 70 % neutrophils then shows $0.3 \cdot 0.90 + 0.7 \cdot 0.10 = 0.34$. With $K$ [cell types](../terms/cell-type-annotation.md) and the shares $w_k$:

$$y_i = \sum_{k=1}^{K} w_k R_{ik} + \text{error} \tag{26.10}$$

$y_i$ is what we measure at CpG $i$, and $R_{ik}$ is the mean of cell type $k$ from sorted cells.

**Turn it around.** We know $y$ and $R$ and look for $w$. From the one CpG above: $w_T = (0.34 - 0.10)/(0.90 - 0.10) = 0.30$. With hundreds of CpGs we take the $w$ that fits best to all of them. Two limits make sense: a share is not negative, and the sum is not above 1.

$$\min_w \sum_i \Big(y_i - \sum_k w_k R_{ik}\Big)^2 \qquad \text{with } w_k \ge 0, \;\; \sum_k w_k \le 1 \tag{26.11}$$

This kind of problem is called quadratic programming. Houseman *et al.* (2012) proposed it for methylation.

![Known mixtures and their estimates](../../modules/26_dna_methylation/figures/Houseman2012_fig3.jpg)

**Figure 3. The first test of the method.** Each column is one of 12 mixtures made in the lab. Top: what was put in, in percent. Bottom: what the method finds. The left half mixes monocytes and B cells, the right half granulocytes and T cells.

**What to take from it:** the estimates follow the truth, for example 90 becomes 86. But there are small shares of cells that were never put in, like 10 % granulocytes in a mixture of monocytes and B cells. The authors report a typical error of 8.2 points. We will see how much better this is today.

*Source: Fig. 3 of Houseman et al. (2012), BMC Bioinformatics 13:86, [10.1186/1471-2105-13-86](https://doi.org/10.1186/1471-2105-13-86). CC BY.*

**The clock** is also a weighted sum. With the 353 weights $b_i$ and the start value $b_0 = 0.6955$:

$$s = b_0 + \sum_{i=1}^{353} b_i \beta_i \qquad\qquad \text{age} = \begin{cases} 21\, e^{s} - 1 & \text{if } s < 0 \\ 21\, s + 20 & \text{if } s \ge 0 \end{cases}$$

Why two cases? Methylation changes fast in children and slowly in adults. Below 20 years the scale is logarithmic, above it is a straight line. **Example:** $s = 0$ is 20 years, $s = 1$ is 41 years, and $s = -1$ is $21 \cdot 0.368 - 1 = 6.7$ years. The paper describes this in words and gives the formula in an additional file. We could not open that file, so we took the formula from the [source code of the program methylclock](https://github.com/isglobal-brge/methylclock/blob/HEAD/R/transforms.R).

### 26e: DNA methylation: aging clocks compared

**A clock is a weighted sum.** With the methylated share $\beta_i$ at CpG $i$, a weight $b_i$ and a start value $b_0$:

$$s = b_0 + \sum_i b_i \beta_i \tag{26.12}$$

For Hannum and for PhenoAge, $s$ is the age in years. For Horvath, $s$ is on a stretched scale and has to be turned back into years, because methylation changes fast in children and slowly in adults:

$$\text{age} = \begin{cases} 21 \cdot e^{s} - 1 & s < 0 \\ 21 \cdot s + 20 & s \ge 0\end{cases}$$

**Example.** $s = 0$ is 20 years, $s = 1$ is 41 years, $s = -1$ is 6.7 years.

**How we score a clock.** With the true age $a_j$ and the clock $c_j$ of person $j$, the median error is $\operatorname{median}_j |c_j - a_j|$ and the bias is $\operatorname{median}_j (c_j - a_j)$. A clock can be shifted by ten years and still follow age perfectly, so we always print both, and the correlation as well.

**[Age acceleration](../terms/age-acceleration.md).** Fit the straight line $c = \alpha + \gamma a$ through the group. What is left over for each person, $c_j - \alpha - \gamma a_j$, is the age acceleration. It is positive for people whose clock runs ahead of their birthday.

**[Elastic net](../terms/elastic-net.md).** To fit our own clock we have 20,000 CpGs and 91 people, so there are far more unknowns than samples. The elastic net (Friedman *et al.* 2010) solves

$$\min_{b} \; \frac{1}{2n} \sum_j \Big(a_j - b_0 - \sum_i b_i \beta_{ij}\Big)^2 + \lambda \Big(\alpha \sum_i |b_i| + \frac{1 - \alpha}{2} \sum_i b_i^2\Big) \tag{26.13}$$

The first penalty, the sum of the absolute weights, pushes most weights to exactly zero, so the fit chooses the CpGs itself. The second penalty, the sum of the squares, shares the weight between CpGs that look alike. We use $\alpha = 0.5$, which means both penalties count the same, and pick $\lambda$ by ten-fold [cross-validation](../terms/cross-validation.md).

## The steps, and where they come from

### 26a: DNA methylation: from bisulfite reads to methylation calls

| step | what happens | source |
|---|---|---|
| 1 map with three letters | our own small program | Krueger and Andrews 2011 |
| 2 call each C | our own program against Bismark | Krueger and Andrews 2011 |
| 3 real reads | what to filter, against ENCODE | Merkel *et al.* 2019, ENCODE 2020 |
| 4 M-bias and conversion | do the calls depend on the position in the read? | Hansen *et al.* 2012 |
| 5 depth | how exact is a percentage from a few reads? | Hansen *et al.* 2012 |
| 6 the landscape | islands, gene starts, CTCF | Liu *et al.* 2021 |
| 7 imprinting | all or nothing in single reads | Court *et al.* 2014 |

### 26b: DNA methylation: from whole genomes to changed regions

| step | what happens | source |
|---|---|---|
| 1 look at the data | depth and level of each sample | Hansen *et al.* 2012 |
| 2 smooth | borrow information from the neighbours (BSmooth) | Hansen *et al.* 2012 |
| 3 what smoothing gives | tested with a second, deeper data set | own test |
| 4 t-statistic | difference compared with the variation between people | Hansen *et al.* 2012 |
| 5 regions | join neighbouring CpGs with a large t | Hansen *et al.* 2012 |
| 6 is it real? | swap the samples | own test |
| 7 why not Fisher? | a test that ignores the people | Hansen *et al.* 2012 |
| 8 where are the regions? | islands, genes, large blocks | Hansen *et al.* 2011 |

### 26c: DNA methylation: arrays

| step | what happens | source |
|---|---|---|
| 1 read | from two colours to beta and M | Maksimovic *et al.* 2016 |
| 2 quality | is the signal above the background? | Maksimovic *et al.* 2016 |
| 3 normalise | make samples and probe types comparable | Maksimovic *et al.* 2016 |
| 4 filter | remove probes that cannot be trusted | Maksimovic *et al.* 2016 |
| 5 beta or M? | which scale is good for a test? | Du *et al.* 2010 |
| 6 overview | what separates the samples? | Maksimovic *et al.* 2016 |
| 7 test each CpG | limma | Maksimovic *et al.* 2016 |
| 8 regions | DMRcate, also by hand | Peters *et al.* 2015 |
| 9 known genes | *TIGIT* and *FOXP3* | Zhang *et al.* 2013 ‡ |
| 10 groups of genes | why genes with many probes cheat | Maksimovic *et al.* 2016 |

‡ We could only read the abstract of this paper.

### 26d: DNA methylation: mixed cells and the epigenetic clock

| step | what happens | source |
|---|---|---|
| 1 reference | sorted cells, and how they differ | Salas *et al.* 2018 |
| 2 marker CpGs | choose those that separate the cell types | Salas *et al.* 2018, Koestler *et al.* 2016 |
| 3 estimate the shares | regression with limits | Houseman *et al.* 2012 |
| 4 compare with the truth | mixtures and counted blood | Salas *et al.* 2018, Koestler *et al.* 2016 |
| 5 break it | a missing cell type, fewer CpGs | Teschendorff *et al.* 2017 |
| 6 compare groups | with and without the shares | Jaffe and Irizarry 2014 |
| 7, 8 the clock | 353 CpGs, by hand | Horvath 2013 |

### 26e: DNA methylation: aging clocks compared

| step | what happens | source |
|---|---|---|
| 1 pick | 122 people over the whole age range | Johansson *et al.* 2013 |
| 2 detection | is each sample above the background? | Aryee *et al.* 2014 |
| 3 sex | the sex from the array against the sheet | Heiss and Just 2018, Wang *et al.* 2021 |
| 4 identity | 65 SNP probes as a fingerprint | Heiss and Just 2018 |
| 5 clocks | 353, 71 and 513 CpGs with their weights | Horvath 2013, Hannum *et al.* 2013, Levine *et al.* 2018 |
| 6 coverage | which clock CpGs each array carries | McEwen *et al.* 2018 |
| 7 cleaning | raw, noob and quantile | Triche *et al.* 2013, Aryee *et al.* 2014 |
| 8 ages | the three clocks on the same people | as above |
| 9 cleaning again | what the cleaning does to the age | McEwen *et al.* 2018 |
| 10 acceleration | who is old for their age | Horvath 2013 |
| 11 filters | which probes to drop, and what it costs | Chen *et al.* 2013, Zhou *et al.* 2017, Pidsley *et al.* 2016 |
| 12 two arrays | the same DNA on 450k and EPIC | Pidsley *et al.* 2016, McEwen *et al.* 2018 |
| 13 repeats | the same DNA twice | Sugden *et al.* 2020, Higgins-Chen *et al.* 2022 |
| 14 our own clock | elastic net | Friedman *et al.* 2010, Zhang *et al.* 2019 |
| 15 leakage | how a clock can look perfect | Kapoor and Narayanan 2023 |

## Diagnostics

### 26a: DNA methylation: from bisulfite reads to methylation calls

* [ ] The [library](../terms/library.md) type (two or four strands) is known and set.
* [ ] Copies were removed. (Not for methods that cut the DNA with an enzyme at fixed places. There many real reads begin at the same place.)
* [ ] M-bias plots for CpG and CHH were looked at, and the bad positions were cut.
* [ ] The conversion rate is reported, best from a [spike-in](../terms/spike-in.md).
* [ ] The depth per CpG is reported, and single CpGs with few reads are not trusted.
* [ ] Both strands were added up.

### 26b: DNA methylation: from whole genomes to changed regions

* [ ] At least three samples per group, better more.
* [ ] CpGs with too few reads were removed, and the rule is written down.
* [ ] The variation between people is part of the test.
* [ ] The best regions were looked at, sample by sample.
* [ ] The groups were swapped as a control.
* [ ] Large blocks and small regions were looked at separately.

### 26c: DNA methylation: arrays

* [ ] Failed samples and failed probes were removed, and the numbers are reported.
* [ ] Groups are spread over slides and positions.
* [ ] The [normalisation](../terms/normalisation.md) fits the question.
* [ ] Tests use M, reports show beta.
* [ ] The model contains the person or other known sources of variation.
* [ ] Tests of gene groups correct for the number of probes.

### 26d: DNA methylation: mixed cells and the epigenetic clock

* [ ] The reference contains all important cell types of the tissue, measured on a similar array.
* [ ] The cell shares were estimated and compared between the groups.
* [ ] The model for each CpG contains the shares.
* [ ] The t-values do not follow the difference between cell types.
* [ ] For a clock: how many of its CpGs are missing, and how were they filled?
* [ ] Clock ages are compared only inside one data set.

## What goes wrong

### 26a: DNA methylation: from bisulfite reads to methylation calls

* **To map treated reads with a normal program.** Most reads are lost (exercise 3), and marked reads have fewer changes and are found more easily.
* **Not to know the library type.** In most libraries reads come only from two strands. The test data here come from all four, so Bismark needs `--non_directional`.
* **To skip the M-bias plot**, or to look only at CpG.
* **To count both reads of a pair** where they overlap. It is the same molecule. For real pairs, count the overlap only once.
* **A letter that differs from the reference.** If a person has T instead of C, it looks like "not methylated". This is one reason to look at levels of exactly 0 or 50 % twice.
* **5-hydroxymethylcytosine** is counted as methylation by both methods.
* **Settings from outside.** Bismark needs the answers of Bowtie 2 in the order of the reads. On our system the variable `OMP_NUM_THREADS=4` made Bowtie 2 mix the order, and Bismark stopped with an error about read names. That is why step 2 sets it to 1.

### 26b: DNA methylation: from whole genomes to changed regions

* **One sample per group.** See Figure 1. Reads are not people.
* **To add up the reads of a group** and test them like one sample.
* **To smooth and then trust a single CpG.** See step 3.
* **To forget the blocks.** Without the local correction, the list is full of pieces of them (exercise 3).
* **Purity.** A tumour sample also contains normal cells. A level of 40 % can mean that 40 % of the cells are changed. Part d is about mixtures.
* **Changed [copy numbers](../terms/copy-number.md) and letters.** A C that became a T in the tumour looks like a loss of methylation.

### 26c: DNA methylation: arrays

* **To test the array layout instead of the biology.** If all patients are on one slide and all controls on another, slide and disease cannot be separated.
* **To look only at the p-value.** A change of 2 points can be significant and mean nothing (exercise 2).
* **To forget the sex.** In mixed groups, the X and Y chromosomes separate men and women. Then remove their probes.
* **To keep probes with a variant.** They measure the DNA letter and not the mark (exercise 3).
* **Mixed cells.** Here the cells were sorted. In whole blood, a difference can simply mean "more of this kind of cell". This is the topic of part d.

### 26d: DNA methylation: mixed cells and the epigenetic clock

* **To compare whole blood between groups without the cell shares.** Step 6 shows the result.
* **To use a reference from the wrong tissue.** The method finds an answer for any tissue. Cells that are not in the reference are given to others without a warning.
* **To adjust without thinking.** If the disease acts by changing the mixture, the shares are a result, not a disturbance. Then report both models.
* **To read the clock as health.** It gives an age. A difference of a few years can come from the array, the normalisation or the cells.
* **To expect that all programs agree.** Teschendorff *et al.* (2017) compared this method with others and found that one without limits (robust partial correlations) is more stable across tissues.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| 450k arrays of sorted T cells of three donors | GEO GSE49667, Bioconductor methylationArrayAnalysis | open (GEO) |
| 10,000 bisulfite reads for a quick alignment test | github FelixKrueger/Bismark | GPL-3 |
| Whole genome bisulfite sequencing of GM12878: reads and calls of parts of chr20 | ENCODE ENCSR890UQO | open (ENCODE) |
| Bisulfite sequencing of colon tumours and normal tissue, chr21 and chr22 | Bioconductor bsseqData | Artistic-2.0 (package) |
| EPIC arrays of 37 sorted blood cell samples and 12 mixtures with known shares | GEO GSE110554 | open (GEO) |
| 450k arrays of 12 mixtures with known shares and 6 blood samples with counted cells | GEO GSE77797 | open (GEO) |
| 353 CpGs and weights of the epigenetic clock | Additional file 3 of the paper | CC BY |
| 71 CpGs and weights of the blood clock | Supplementary table mmc2 of the paper | see source |
| 513 CpGs and weights of DNAm PhenoAge | Supplement SD2 of the paper | CC BY |
| 450k arrays of whole blood of 122 people aged 14 to 91 | GEO GSE87571 | open (GEO) |
| The same 15 DNA samples on the 450k and on the EPIC array, two of them in duplicate | GEO GSE86833 and GSE86831 | open (GEO) |
| Probes that bind in more than one place, and probes over a genetic variant | Additional files 1, 4 and 5 of the paper | CC BY |
| CpG islands and RefSeq genes of hg19 | UCSC hg19 | open (UCSC) |

## Sources

- Aryee MJ, et al. (2014). Minfi: a flexible and comprehensive Bioconductor package for the analysis of Infinium DNA methylation microarrays. *Bioinformatics (Oxford, England)* 30:1363-1369. [doi](https://doi.org/10.1093/bioinformatics/btu049)
- Belsky DW, et al. (2022). DunedinPACE, a DNA methylation biomarker of the pace of aging. *eLife* 11:e73420. [doi](https://doi.org/10.7554/eLife.73420)
- Chen YA, et al. (2013). Discovery of cross-reactive probes and polymorphic CpGs in the Illumina Infinium HumanMethylation450 microarray. *Epigenetics* 8:203-209. [doi](https://doi.org/10.4161/epi.23470)
- Court F, et al. (2014). Genome-wide parent-of-origin DNA methylation analysis reveals the intricacies of human imprinting and suggests a germline methylation-independent mechanism of establishment. *Genome research* 24:554-569. [doi](https://doi.org/10.1101/gr.164913.113)
- Du P, et al. (2010). Comparison of Beta-value and M-value methods for quantifying methylation levels by microarray analysis. *BMC bioinformatics* 11:587. [doi](https://doi.org/10.1186/1471-2105-11-587)
- ENCODE Project Consortium, et al. (2020). Expanded encyclopaedias of DNA elements in the human and mouse genomes. *Nature* 583:699-710. [doi](https://doi.org/10.1038/s41586-020-2493-4)
- Hannum G, et al. (2013). Genome-wide methylation profiles reveal quantitative views of human aging rates. *Molecular cell* 49:359-367. [doi](https://doi.org/10.1016/j.molcel.2012.10.016)
- Hansen KD, Langmead B, Irizarry RA (2012). BSmooth: from whole genome bisulfite sequencing reads to differentially methylated regions. *Genome biology* 13:R83. [doi](https://doi.org/10.1186/gb-2012-13-10-r83)
- Hansen KD, et al. (2011). Increased methylation variation in epigenetic domains across cancer types. *Nature genetics* 43:768-775. [doi](https://doi.org/10.1038/ng.865)
- Heiss JA, Just AC (2018). Identifying mislabeled and contaminated DNA methylation microarray data: an extended quality control toolset with examples from GEO. *Clinical epigenetics* 10:73. [doi](https://doi.org/10.1186/s13148-018-0504-1)
- Heyn H, et al. (2012). Distinct DNA methylomes of newborns and centenarians. *Proceedings of the National Academy of Sciences of the United States of America* 109:10522-10527. [doi](https://doi.org/10.1073/pnas.1120658109)
- Higgins-Chen AT, et al. (2022). A computational solution for bolstering reliability of epigenetic clocks: Implications for clinical trials and longitudinal tracking. *Nature aging* 2:644-661. [doi](https://doi.org/10.1038/s43587-022-00248-2)
- Horvath S (2013). DNA methylation age of human tissues and cell types. *Genome biology* 14:R115. [doi](https://doi.org/10.1186/gb-2013-14-10-r115)
- Houseman EA, et al. (2012). DNA methylation arrays as surrogate measures of cell mixture distribution. *BMC bioinformatics* 13:86. [doi](https://doi.org/10.1186/1471-2105-13-86)
- Jaffe AE, Irizarry RA (2014). Accounting for cellular heterogeneity is critical in epigenome-wide association studies. *Genome biology* 15:R31. [doi](https://doi.org/10.1186/gb-2014-15-2-r31)
- Johansson A, Enroth S, Gyllensten U (2013). Continuous Aging of the Human DNA Methylome Throughout the Human Lifespan. *PloS one* 8:e67378. [doi](https://doi.org/10.1371/journal.pone.0067378)
- Kapoor S, Narayanan A (2023). [Leakage](../terms/data-leakage.md) and the [reproducibility](../terms/reproducibility.md) crisis in machine-learning-based science. *Patterns (New York, N.Y.)* 4:100804. [doi](https://doi.org/10.1016/j.patter.2023.100804)
- Koestler DC, et al. (2016). Improving cell mixture [deconvolution](../terms/deconvolution.md) by identifying optimal DNA methylation libraries (IDOL). *BMC bioinformatics* 17:120. [doi](https://doi.org/10.1186/s12859-016-0943-7)
- Krueger F, Andrews SR (2011). Bismark: a flexible aligner and methylation [caller](../terms/variant-calling.md) for Bisulfite-Seq applications. *Bioinformatics (Oxford, England)* 27:1571-1572. [doi](https://doi.org/10.1093/bioinformatics/btr167)
- Levine ME, et al. (2018). An epigenetic biomarker of aging for lifespan and healthspan. *Aging* 10:573-591. [doi](https://doi.org/10.18632/aging.101414)
- Liu Y, et al. (2021). DNA methylation-calling tools for Oxford [Nanopore](../terms/nanopore-sequencing.md) sequencing: a survey and human epigenome-wide evaluation. *Genome biology* 22:295. [doi](https://doi.org/10.1186/s13059-021-02510-z)
- Lu AT, et al. (2019). DNA methylation GrimAge strongly predicts lifespan and healthspan. *Aging* 11:303-327. [doi](https://doi.org/10.18632/aging.101684)
- Maksimovic J, Phipson B, Oshlack A (2016). A cross-package Bioconductor [workflow](../terms/workflow.md) for analysing methylation array data. *F1000Research* 5:1281. [doi](https://doi.org/10.12688/f1000research.8839.3)
- McEwen LM, et al. (2018). Systematic evaluation of DNA methylation age estimation with common preprocessing methods and the Infinium MethylationEPIC BeadChip array. *Clinical epigenetics* 10:123. [doi](https://doi.org/10.1186/s13148-018-0556-2)
- Merkel A, et al. (2019). gemBS: high throughput processing for DNA methylation data from bisulfite sequencing. *Bioinformatics (Oxford, England)* 35:737-742. [doi](https://doi.org/10.1093/bioinformatics/bty690)
- Peters TJ, et al. (2015). De novo identification of differentially methylated regions in the human genome. *Epigenetics & chromatin* 8:6. [doi](https://doi.org/10.1186/1756-8935-8-6)
- Pidsley R, et al. (2016). Critical evaluation of the Illumina MethylationEPIC BeadChip microarray for whole-genome DNA methylation profiling. *Genome biology* 17:208. [doi](https://doi.org/10.1186/s13059-016-1066-1)
- Salas LA, et al. (2018). An optimized library for reference-based deconvolution of whole-blood biospecimens assayed using the Illumina HumanMethylationEPIC BeadArray. *Genome biology* 19:64. [doi](https://doi.org/10.1186/s13059-018-1448-7)
- Salas LA, et al. (2022). Enhanced cell deconvolution of peripheral blood using DNA methylation for high-resolution immune profiling. *Nature communications* 13:761. [doi](https://doi.org/10.1038/s41467-021-27864-7)
- Sugden K, et al. (2020). Patterns of Reliability: Assessing the Reproducibility and Integrity of DNA Methylation Measurement. *Patterns (New York, N.Y.)* 1:100014. [doi](https://doi.org/10.1016/j.patter.2020.100014)
- Teschendorff AE, Breeze CE, Zheng SC, Beck S (2017). A comparison of reference-based algorithms for correcting cell-type heterogeneity in Epigenome-Wide Association Studies. *BMC bioinformatics* 18:105. [doi](https://doi.org/10.1186/s12859-017-1511-5)
- Triche TJ, Weisenberger DJ, Van Den Berg D, Laird PW, Siegmund KD (2013). Low-level processing of Illumina Infinium DNA Methylation BeadArrays. *Nucleic acids research* 41:e90. [doi](https://doi.org/10.1093/nar/gkt090)
- Vaisvila R, et al. (2021). Enzymatic methyl sequencing detects DNA methylation at single-base resolution from picograms of DNA. *Genome research* 31:1280-1289. [doi](https://doi.org/10.1101/gr.266551.120)
- Wang Y, et al. (2021). DNA methylation-based sex classifier to predict sex and identify sex chromosome aneuploidy. *BMC genomics* 22:484. [doi](https://doi.org/10.1186/s12864-021-07675-2)
- Zhang Q, et al. (2019). Improved [precision](../terms/precision-and-recall.md) of epigenetic clock estimates across tissues and its implication for biological ageing. *Genome medicine* 11:54. [doi](https://doi.org/10.1186/s13073-019-0667-1)
- Zhang Y, et al. (2013). Genome-wide DNA methylation analysis identifies hypomethylated genes regulated by FOXP3 in human regulatory T cells. *Blood* 122:2823-2836. [doi](https://doi.org/10.1182/blood-2013-02-481788)
- Zhou W, Laird PW, Shen H (2017). Comprehensive characterization, annotation and innovative use of Infinium DNA methylation BeadChip probes. *Nucleic acids research* 45:e22. [doi](https://doi.org/10.1093/nar/gkw967)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 25: ATAC-seq](topic-25-atac-seq.md) | Next: [Topic 27: Hi-C and the 3D genome](topic-27-hi-c-and-the-3d-genome.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
