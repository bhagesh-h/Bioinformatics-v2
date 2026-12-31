# Topic 12: Genome-wide association studies

**Notebook:** `12a` [Python](../../modules/12_gwas/12a_quality_control.ipynb), `12b` [Python](../../modules/12_gwas/12b_association.ipynb), `12c` [Python](../../modules/12_gwas/12c_imputation_and_meta_analysis.ipynb), step 12 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **12a, Genome-wide association: is the data good enough?** We have the [genotypes](../terms/genotype.md) of a group of people. Which of them can we trust?
- **12b, Genome-wide association: which variants go with the trait?** We have clean genotypes and a trait, for example height or a disease. Which variants belong together with the trait, and which results only look like it?
- **12c, [Imputation](../terms/imputation.md) and [meta-analysis](../terms/meta-analysis.md): more variants, more people.** Our array measured 15,000 variants of a chromosome, but there are many more. And one study is too small. How do we fill in the missing variants, and how do we combine studies?

## The biology in one picture

![Quality control in the UK Biobank](../../modules/12_gwas/figures/Bycroft2018_fig2.jpg)

**Figure 1. Quality of the genotypes of 488,377 people of the UK Biobank.** (a) How common is the rarer letter of each variant (MAF, minor [allele frequency](../terms/allele-frequency.md))? The inset shows the rarest ones. (b) In how many [batches](../terms/batch-effect.md) did a variant fail a test? The colours are classes of frequency. (c) The same letters in two studies: frequency in the UK Biobank and in ExAC. (d) Each point is a person. Horizontal: signal from chromosome X. Vertical: signal from chromosome Y.

**What to take from it:** in (c) nearly all points lie on the diagonal, as they should. About 300 variants do not. Their frequencies are far apart, so at least one of the two studies is probably wrong there. In (d) men are top left and women bottom right. Some points lie between or outside of the groups. At α, θ and π people have one sex chromosome too many. At λ they have one X only, or have it in a part of their cells. We will meet such a person in step 3.

*Source: Fig. 2 of Bycroft et al. (2018), Nature 562:203, [10.1038/s41586-018-0579-z](https://doi.org/10.1038/s41586-018-0579-z). CC BY.*

## Key equations

### 12a: Genome-wide association: is the data good enough?

**[Hardy-Weinberg](../terms/hardy-weinberg-equilibrium.md).** If the two copies of a person come together by chance, and a letter has the frequency $p$, then the three genotypes have the frequencies $p^2$, $2pq$ and $q^2$, with $q = 1-p$. A bad measurement often breaks this rule, for example if heterozygous people are [read](../terms/read.md) as homozygous.

**Example:** 100 people, 60 are AA, 30 AG, 10 GG. The frequency of A is $(2 \cdot 60 + 30)/200 = 0.75$. We expect $2 \cdot 0.75 \cdot 0.25 \cdot 100 = 37.5$ heterozygous people and see 30. Is that too few? The **exact test** takes the 150 A and 50 G as given and lists all possible numbers of heterozygous people $h$:

$$P(h) \;\propto\; \frac{2^{h}}{n_{AA}!\; h!\; n_{GG}!} \tag{12.1}$$

The [p-value](../terms/p-value.md) is the sum of all $P(h)$ that are not larger than that of the observed number. Here it is 0.059.

**The inbreeding coefficient $F$** compares the homozygous genotypes of one person, $O$, with the number we expect, $E$, among $N$ variants:

$$F = \frac{O - E}{N - E} \tag{12.2}$$

If there is no heterozygous genotype at all, $O = N$ and $F = 1$. This is the case for chromosome X in men, who have only one copy.

**How much do two people share?** At each place in the genome two people have 0, 1 or 2 copies that come from the same recent ancestor. The parts are $z_0$, $z_1$ and $z_2$.

| relationship | $z_0$ | $z_1$ | $z_2$ | shared part $\hat\pi = z_1/2 + z_2$ |
|---|---|---|---|---|
| parent and child | 0 | 1 | 0 | 0.5 |
| brothers and sisters | 1/4 | 1/2 | 1/4 | 0.5 |
| uncle and niece | 1/2 | 1/2 | 0 | 0.25 |
| not related | 1 | 0 | 0 | 0 |

We cannot see shared ancestors directly, but we can count opposite genotypes, such as AA in one person and GG in the other. If two people share a copy, this cannot happen. If they share none, it happens with probability $2p^2q^2$. So

$$z_0 = \frac{\text{variants with opposite genotypes}}{\sum 2p^2q^2} \tag{12.3}$$

The number of variants with one difference gives $z_1$ in the same way.

**How large is chance?** With $n$ cases and $n$ controls, let a letter have the frequency $p_1$ in cases and $p_0$ in controls. The test statistic is then on average

$$1 + \frac{(p_1 - p_0)^2}{\bar p(1-\bar p)\cdot 2/(2n)} \tag{12.4}$$

A result counts if it reaches 29.7, which is $p = 5\times10^{-8}$. **Example:** 2,000 cases, 2,000 controls, $p_0 = 0.30$ and $p_1 = 0.34$ (odds ratio 1.2) gives about 15.5. This is far below 29.7, so we will miss it most of the time.

### 12b: Genome-wide association: which variants go with the trait?

**One regression per variant.** Let $x_i$ be the number of copies of the second letter in person $i$ (0, 1 or 2), and $y_i$ the trait. The model is $y_i = a + b\,x_i + e_i$. Then

$$\hat b = \frac{\sum (x_i-\bar x)(y_i-\bar y)}{\sum (x_i-\bar x)^2}, \qquad \mathrm{se} = \sqrt{\frac{s^2}{\sum (x_i-\bar x)^2}}, \qquad t = \hat b/\mathrm{se} \tag{12.5}$$

Here $s^2$ is the sum of the squared errors divided by $n-2$.

**Example:** six people with $x = 0,0,1,1,2,2$ and $y = 1,2,2,3,4,4$. The top sum is 5, the bottom one 4, so $\hat b = 1.25$: each copy adds 1.25 to the trait. The squared errors sum to 1.083, so $s^2 = 0.271$, $\mathrm{se} = 0.26$ and $t = 4.8$. The p-value is 0.009.

**How strong is the signal?** If a variant explains the share $h$ of the trait, then $t^2$ is about $n\,h/(1-h)$. The usual limit $p = 5\times10^{-8}$ needs $t^2 = 29.7$. **Example:** with 503 people, $h = 0.12$ gives $t^2 = 69$, which is far above. A neighbour with $r^2 = 0.5$ explains only half as much, 0.06, and gives 32.

**The inflation $\lambda$.** If no variant acts, half of all $t^2$ values are below 0.4549. So we compare:

$$\lambda = \frac{\text{median of } t^2}{0.4549} \tag{12.6}$$

$\lambda = 1$ is what chance gives. If $\lambda$ is 1.3, then the typical variant looks more connected with the trait than it should.

**Why ancestry misleads.** Two groups of equal size, a letter with frequency 0.8 in one and 0.2 in the other, and a trait that is 1 unit higher in the first group for other reasons. The mean of $x$ is 1.6 and 0.4. The variance of $x$ is 0.32 inside each group and 0.36 between the groups, together 0.68. The covariance of $x$ and $y$ is $0.6 \cdot 0.5 = 0.3$. So $\hat b = 0.3/0.68 = 0.44$. The letter does nothing, but it seems to add 0.44.

**Principal components** are axes along which the genotypes of people differ most. If we add them to the model, we compare only people with similar ancestry.

**Mixed models.** For relatives the errors are not independent. The model says so:

$$y = Xa + x\,b + u + e, \qquad \mathrm{Var}(u) = \sigma_g^2 K, \qquad \mathrm{Var}(e) = \sigma_e^2 I \tag{12.7}$$

$K$ contains the relatedness of each pair of people, computed from their genotypes. **Example:** if 60 % of the trait is genetic, two siblings with a relatedness of 0.5 have a correlation of $0.6 \cdot 0.5 = 0.3$. The model expects this and does not count it as evidence. The chromosome that we test is left out of $K$. Otherwise $u$ would already explain the signal that we look for. (LOCO: leave one chromosome out.)

**Few cases.** The test statistic is the number of letters in the cases compared with the expected number. The usual p-value assumes a bell curve. With few cases and a rare letter this is wrong. **Example:** we expect 0.65 copies in the cases and see 6. The bell curve gives $1.6\times10^{-11}$. Counting with the [Poisson](../terms/poisson-distribution.md) distribution gives $6\times10^{-5}$. The first number is wrong by a factor of 3 million. The **saddlepoint approximation** uses the complete distribution of the statistic and not only its mean and variance.

### 12c: Imputation and meta-analysis: more variants, more people

**The mosaic model** (Li and Stephens). A chromosome of our study is a path through the $H$ chromosomes of the reference. At each marker it copies one of them. Between two markers it stays on the same one or jumps. Here $d$ is the distance in letters and $N_e$ is a population size, which we set to 10,000:

$$P(\text{jump}) = 1 - e^{-4 N_e\, r\, d / H}, \qquad r = 10^{-8} \text{ per letter} \tag{12.8}$$

**Example:** 626 reference chromosomes and $d$ = 2,500 letters give $4 \cdot 10^4 \cdot 10^{-8} \cdot 2500/626 = 0.0016$. Jumps are rare. With more reference chromosomes they get even rarer, because there is a better match for each piece.

If the copied letter does not fit, the model allows an error with probability 0.001. Going once from left to right and once from right to left gives the probability $p_h$ of each reference chromosome $h$ at each place. The imputed value is the mean of their letters $a_h$:

$$\text{dosage} = \sum_h p_h\, a_h \tag{12.9}$$

So the result is not 0, 1 or 2. It can be 1.7. This number contains how sure we are.

**How good is it?** We take $r^2$, the squared correlation between the imputed values and the truth. It has a simple meaning: 1,000 people with $r^2 = 0.6$ give as much information as 600 people with perfect genotypes (Das *et al.*, 2016).

**Meta-analysis.** Study $i$ reports the effect $b_i$ and its standard error $s_i$. A precise study gets more weight:

$$w_i = \frac{1}{s_i^2}, \qquad b = \frac{\sum w_i b_i}{\sum w_i}, \qquad s = \frac{1}{\sqrt{\sum w_i}}, \qquad z = b/s \tag{12.10}$$

**Do the studies agree?** 

$$Q = \sum w_i (b_i-b)^2, \qquad I^2 = \frac{Q-(k-1)}{Q} \tag{12.11}$$

for $k$ studies. $I^2$ is set to 0 if it is negative.

**Example:** study A has 0.30 ± 0.10 and study B has 0.10 ± 0.05. The weights are 100 and 400. So $b = (30+40)/500 = 0.14$, $s = 0.045$ and $z = 3.1$. Then $Q = 100 \cdot 0.16^2 + 400 \cdot 0.04^2 = 3.2$ and $I^2 = 2.2/3.2 = 69\,\%$.

## The steps, and where they come from

### 12a: Genome-wide association: is the data good enough?

| step | what happens | source |
|---|---|---|
| 1 the file | reading genotypes from 2 bits each | Chang *et al.* 2015; Purcell *et al.* 2007‡ |
| 2 missing genotypes | first variants, then people | Marees *et al.* 2018 |
| 3 sex | does chromosome X fit to the sex in the file? | Anderson *et al.* 2010; Bycroft *et al.* 2018 |
| 4 rare variants and Hardy-Weinberg | which variants have odd genotypes? | Marees *et al.* 2018; Anderson *et al.* 2010 |
| 5 heterozygosity | which people have odd genotypes? | Anderson *et al.* 2010 |
| 6 relatives | the part of the genome that two people share | Purcell *et al.* 2007‡; Anderson *et al.* 2010 |
| 7 a second measurement | the same people in another study | Auton *et al.* 2015 |
| 8 ancestry | where do our people lie on the map of the world? | Price *et al.* 2006‡; Marees *et al.* 2018 |
| 9 a first association | and why it finds nothing | Marees *et al.* 2018 |

‡ We read only the abstract of this paper, on PubMed.

### 12b: Genome-wide association: which variants go with the trait?

| step | what happens | source |
|---|---|---|
| 1 one test per variant | linear regression, Manhattan plot | Marees *et al.* 2018; Chang *et al.* 2015 |
| 2 the best variant | is it the causal one? | Bush and Moore 2012 |
| 3 the limit | how small must a p-value be? | Marees *et al.* 2018 |
| 4 ancestry | $\lambda$, components, groups apart | Devlin and Roeder 1999‡; Price *et al.* 2006‡; Marees *et al.* 2018 |
| 5 relatives | mixed models | Zhou *et al.* 2018; Mbatchou *et al.* 2021 (we read the preprint of 2020) |
| 6 few cases | saddlepoint, Firth | Zhou *et al.* 2018; Mbatchou *et al.* 2021 |

‡ We read only the abstract of this paper, on PubMed.

### 12c: Imputation and meta-analysis: more variants, more people

| step | what happens | source |
|---|---|---|
| 1 our own imputation | a hidden Markov model of mosaics | Howie *et al.* 2009; Browning *et al.* 2018 |
| 2 Beagle | which reference panel is best? | Browning *et al.* 2018; Das *et al.* 2016 |
| 3 quality | which imputed variants can we trust? | Das *et al.* 2016 |
| 4 meta-analysis | combining studies, and what goes wrong | Willer *et al.* 2010; Winkler *et al.* 2014 |
| 5 a real result | LDL cholesterol in up to 173,082 people | Willer *et al.* 2013 |

For Browning *et al.* 2018 we read the preprint.

## Diagnostics

### 12a: Genome-wide association: is the data good enough?

- [ ] Number of variants and people is written down before and after each step.
- [ ] Variants were filtered before people.
- [ ] Missing genotypes were also checked per chromosome, and in cases and controls apart.
- [ ] Every person with a wrong sex or an odd heterozygosity was looked at.
- [ ] Relatives were found from the data, not from the questionnaire.
- [ ] Genome version and strand of every data set are known.
- [ ] Ancestry was compared with a reference such as the 1000 Genomes.
- [ ] Power was computed before the study.

### 12b: Genome-wide association: which variants go with the trait?

- [ ] The trait was looked at: outliers, units, and who has no value.
- [ ] The number of components was chosen from their sizes, and $\lambda$ was compared with and without them.
- [ ] Components were computed from thinned variants, and without relatives.
- [ ] There is a QQ plot and a Manhattan plot.
- [ ] Relatives are in the model or were removed.
- [ ] For cases and controls: the expected number of copies in the cases is known for every hit, and the test can deal with few cases.
- [ ] Each hit is reported as a region with its variants, not as one causal variant.
- [ ] The hit was found again in other people.

### 12c: Imputation and meta-analysis: more variants, more people

- [ ] Study and reference use the same genome version and strand.
- [ ] The reference contains people of similar ancestry.
- [ ] The limit for the imputation quality is written down, for rare and common variants.
- [ ] The test uses dosages.
- [ ] For each study: number of people, $\lambda$, frequency plot, and P from the table against P from effect and error.
- [ ] The meaning of the effect letter is known for each study.
- [ ] $Q$ or $I^2$ was looked at for every hit.
- [ ] No person is in two studies.

## What goes wrong

### 12a: Genome-wide association: is the data good enough?

* **Filtering people before variants** (step 2).
* **Looking only at the average of the whole genome.** Problems can sit on one chromosome (steps 2, 3 and 5).
* **Treating a wrong sex as a swapped tube** without looking further (step 3).
* **Trusting Hardy-Weinberg in a small study** (step 4).
* **Believing the family tree** (step 6).
* **Merging two data sets without comparing letters** (steps 7 and 8).
* **Reading the smallest p-value of a small study as a result** (step 9).

### 12b: Genome-wide association: which variants go with the trait?

* **Calling the best variant the cause** (step 2).
* **Trusting the effect size of the first study** (step 2).
* **Using $5\times10^{-8}$ for every population** (step 3).
* **Believing that all is well because nothing [passes](../terms/circular-consensus.md) the limit.** The Finnish example has $\lambda$ = 1.37 and no hit (step 4).
* **Using components against relatives** (step 5).
* **Leaving the tested chromosome in $K$**, so that the model explains the signal away (the mathematics).
* **Using the bell curve with few cases** (step 6).
* **Reading a high $\lambda$ always as an error.** In a very large study a trait with many causes raises $\lambda$ too. Module 13 shows how to separate the two.

### 12c: Imputation and meta-analysis: more variants, more people

* **Taking a reference panel of another ancestry** (step 2).
* **Using the same quality limit for rare and common variants** (step 3).
* **Rounding dosages to 0, 1 and 2.** This throws away how sure we are.
* **Combining studies without looking at the frequencies** (step 4).
* **Trusting A/T and C/G variants with a frequency close to 0.5** (step 4).
* **Guessing what `A1` means** (step 5).
* **Reading the nearest gene as the cause** (step 5).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Chromosome 22 genotypes of 2,504 people from 26 populations | 1000 Genomes 20130502 | open (IGSR) |
| HapMap 3 genotypes with a simulated phenotype, the data of the GWAS tutorial | github MareesAT/GWA_tutorial | open, see repository |
| Summary statistics for LDL cholesterol, HDL cholesterol and triglycerides, and the gene positions of RefSeq Select on hg19 (UCSC) | GLGC 2013 joint GWAS | open for research |

## Sources

- 1000 Genomes Project Consortium, et al. (2015). A global reference for human genetic variation. *Nature* 526:68-74. [doi](https://doi.org/10.1038/nature15393)
- Anderson CA, et al. (2010). Data quality control in genetic case-control association studies. *Nature protocols* 5:1564-1573. [doi](https://doi.org/10.1038/nprot.2010.116)
- Browning BL, Zhou Y, Browning SR (2018). A One-Penny Imputed Genome from Next-Generation Reference Panels. *American journal of human genetics* 103:338-348. [doi](https://doi.org/10.1016/j.ajhg.2018.07.015)
- Burgess S, et al. (2019). Guidelines for performing Mendelian randomization investigations: update for summer 2023. *Wellcome open research* 4:186. [doi](https://doi.org/10.12688/wellcomeopenres.15555.3)
- Bush WS, Moore JH (2012). Chapter 11: Genome-wide association studies. *PLoS computational biology* 8:e1002822. [doi](https://doi.org/10.1371/journal.pcbi.1002822)
- Bycroft C, et al. (2018). The UK Biobank resource with deep phenotyping and genomic data. *Nature* 562:203-209. [doi](https://doi.org/10.1038/s41586-018-0579-z)
- Chang CC, et al. (2015). Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience* 4:7. [doi](https://doi.org/10.1186/s13742-015-0047-8)
- Das S, et al. (2016). Next-generation genotype imputation service and methods. *Nature genetics* 48:1284-1287. [doi](https://doi.org/10.1038/ng.3656)
- Devlin B, Roeder K (1999). Genomic control for association studies. *Biometrics* 55:997-1004. [doi](https://doi.org/10.1111/j.0006-341X.1999.00997.x)
- Howie BN, Donnelly P, Marchini J (2009). A flexible and accurate genotype imputation method for the next generation of [genome-wide association](../terms/gwas.md) studies. *PLoS genetics* 5:e1000529. [doi](https://doi.org/10.1371/journal.pgen.1000529)
- Marees AT, et al. (2018). A tutorial on conducting genome-wide association studies: Quality control and statistical analysis. *International journal of methods in psychiatric research* 27:e1608. [doi](https://doi.org/10.1002/mpr.1608)
- Mbatchou J, et al. (2021). Computationally efficient whole-genome regression for quantitative and binary traits. *Nature genetics* 53:1097-1103. [doi](https://doi.org/10.1038/s41588-021-00870-7)
- Price AL, et al. (2006). Principal components analysis corrects for stratification in genome-wide association studies. *Nature genetics* 38:904-909. [doi](https://doi.org/10.1038/ng1847)
- Purcell S, et al. (2007). PLINK: a tool set for whole-genome association and population-based linkage analyses. *American journal of human genetics* 81:559-575. [doi](https://doi.org/10.1086/519795)
- Willer CJ, Li Y, Abecasis GR (2010). METAL: fast and efficient meta-analysis of genomewide association scans. *Bioinformatics (Oxford, England)* 26:2190-2191. [doi](https://doi.org/10.1093/bioinformatics/btq340)
- Willer CJ, et al. (2013). Discovery and refinement of loci associated with lipid levels. *Nature genetics* 45:1274-1283. [doi](https://doi.org/10.1038/ng.2797)
- Winkler TW, et al. (2014). Quality control and conduct of genome-wide association meta-analyses. *Nature protocols* 9:1192-1212. [doi](https://doi.org/10.1038/nprot.2014.071)
- Zhou W, et al. (2018). Efficiently controlling for case-control imbalance and sample relatedness in large-scale genetic association studies. *Nature genetics* 50:1335-1341. [doi](https://doi.org/10.1038/s41588-018-0184-y)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 11: Population genetics](topic-11-population-genetics.md) | Next: [Topic 13: After a GWAS](topic-13-after-a-gwas.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
