# Topic 13: After a GWAS

**Notebook:** `13a` [R](../../modules/13_post_gwas/13a_ld_scores_and_polygenic_scores.Rmd), `13b` [R](../../modules/13_post_gwas/13b_fine_mapping_and_colocalisation.Rmd), `13c` [R](../../modules/13_post_gwas/13c_mendelian_randomisation.Rmd), step 13 of 31 in the [reading order](../guide/reading-order.md).

## The question

- **13a, After a [GWAS](../terms/gwas.md): is the signal real, and can it predict?** A GWAS gives a table with millions of [p-values](../terms/p-value.md). Many are a little too small. Is this an error, or do many variants each have a small effect? And if they do, can we add them up and predict the trait of a person?
- **13b, From a region to a variant and a gene.** A GWAS finds a region, not a cause. On chromosome 1 hundreds of variants near the gene *SORT1* are linked to LDL cholesterol. Which of them does the work? And which gene does it change?
- **13c, [Mendelian randomisation](../terms/mendelian-randomisation.md): does LDL cause heart disease?** People with high LDL cholesterol have more heart attacks. Does LDL cause them? Or do both come from something else, such as food or age? Genes can help to answer this, without an experiment.

## The biology in one picture

![How a polygenic score is computed](../../modules/13_post_gwas/figures/Marees2018_fig4.jpg)

**Figure 1. A [polygenic score](../terms/polygenic-score.md) with three variants.** Top: the GWAS gives a weight and a risk letter for each variant. Middle: the [genotypes](../terms/genotype.md) of ten people. Bottom: for each risk letter that a person carries we add the weight. The sum is the score (PRS, polygenic risk score).

**What to take from it:** person 7 has AA at the first variant, which gives 0.2 + 0.2. At the second variant they have no C, so 0. At the third they have GG, 0.1 + 0.1. The sum is 0.6, the highest score. The computation is simple. The hard part is which variants to take, and which weights.

*Source: Fig. 4 of Marees et al. (2018), International Journal of Methods in Psychiatric Research 27:e1608, [10.1002/mpr.1608](https://doi.org/10.1002/mpr.1608). CC BY-NC.*

## Key equations

### 13a: After a GWAS: is the signal real, and can it predict?

**The [LD](../terms/linkage-disequilibrium.md) score** of variant $j$ is the sum of its $r^2$ with all variants $k$ nearby, itself included:

$$\ell_j = \sum_k r_{jk}^2 \tag{13.1}$$

A small sample gives $r^2$ values that are too high. With $n$ people we correct each one: $r^2 - (1-r^2)/(n-2)$.

**The regression.** Let $N$ be the number of people, $M$ the number of variants, $h^2$ the part of the trait that these variants explain, and $a$ the strength of [confounding](../terms/confounder.md). Then the expected test statistic is

$$E[\chi^2_j] = \frac{N h^2}{M}\,\ell_j + N a + 1 \tag{13.2}$$

This is a straight line. The **slope** comes from real effects. The **intercept** is 1 if there is no confounding, and larger if there is.

**Example:** variants with an LD score of 10 have a mean $\chi^2$ of 1.10, those with 60 have 1.35. The slope is $0.25/50 = 0.005$ and the intercept is $1.10 - 0.05 = 1.05$. With $N = 100{,}000$ and $M = 1{,}173{,}569$ we get $h^2 = 0.005 \cdot 1173569/100000 = 0.059$.

**Weights and errors.** Variants with a high LD score vary more, and they are counted several times because they share their [neighbours](../terms/neighbour-graph.md). So they get less weight. The error comes from a **jackknife**: leave out one of 200 blocks of the genome, compute again, and see how much the result moves.

**Polygenic score.** For person $i$ with $x_{ij}$ copies of a letter:

$$S_i = \sum_j w_j\, x_{ij} \tag{13.3}$$

* **Clumping and a limit:** take the best variant, remove its neighbours, take the next one, and so on. Keep only those below a p-value limit. The weight is the estimated effect.
* **Shrinking with LD:** use all variants, but correct for neighbours and for noise. If all variants have small effects, the best weights are

$$w = \left(R + \frac{M}{N h^2} I\right)^{-1} \hat b \tag{13.4}$$

$R$ is the table of correlations between variants, $\hat b$ are the estimated effects. This is the simplest version of LDpred (called "inf"). **Example with one variant** ($R = 1$, $M = N h^2$): the weight is $\hat b/2$. Half of what we see is noise.

### 13b: From a region to a variant and a gene

**Bayes factor.** For each variant we have an effect with its standard error $s$, and $z$ = effect divided by $s$. How much better does "this variant has an effect" explain the data than "it has none"? If real effects are spread around 0 with variance $W$, then with $r = W/(W+s^2)$

$$\log \mathrm{BF} = \tfrac{1}{2}\left[\log(1-r) + r z^2\right] \tag{13.5}$$

**Example** with $W = 0.15^2$ and $s = 0.0025$: $r = 0.9997$. For $z = 5$ we get $\log \mathrm{BF} = 8.40$, a BF of about 4,460. For $z = 4$ it is 3.90, a BF of about 50.

**[Posterior](../terms/posterior-probability.md) inclusion probability (PIP).** If exactly one variant in the region is the cause, and each is equally likely before we look, then

$$\mathrm{PIP}_j = \frac{\mathrm{BF}_j}{\sum_k \mathrm{BF}_k} \tag{13.6}$$

If the region has only the two variants of the example, the first has a PIP of $4460/(4460+50) = 0.99$. For a **95 % [credible set](../terms/credible-set.md)**, sort the variants by PIP and take the best ones until the sum reaches 0.95.

**SuSiE** (Sum of Single Effects) allows several causes. It writes the effects as a sum of $L$ parts, and each part has exactly one cause. It fits one part to what the other parts leave over, then the next one, and repeats this until nothing changes. Each part gives its own credible set. A set whose variants are not well correlated with each other is thrown away.

**[Colocalisation](../terms/colocalisation.md).** Let $a_j$ and $b_j$ be the Bayes factors of variant $j$ in the two studies. The support for each hypothesis is

$$H_0: 1 \qquad H_1: p_1 \sum_j a_j \qquad H_2: p_2 \sum_j b_j \tag{13.7}$$
$$H_3: p_1 p_2 \sum_{j \neq k} a_j b_k \qquad H_4: p_{12} \sum_j a_j b_j \tag{13.8}$$

Divide each by the sum of all five, and you get probabilities (PP0 to PP4). $p_1$ and $p_2$ are the chances, before we look, that a variant acts on the first or the second trait (here $10^{-4}$). $p_{12}$ is the chance that it acts on both. The program `coloc` uses $10^{-5}$ if you say nothing. Giambartolomei *et al.* used $10^{-6}$ in the paper. We test both.

### 13c: Mendelian randomisation: does LDL cause heart disease?

For variant $j$: $b_j$ is its effect on LDL, $y_j$ its effect on the disease (log odds), $s_j$ the standard error of $y_j$.

**One variant** gives the ratio

$$\theta_j = \frac{y_j}{b_j} \tag{13.9}$$

**Example:** rs6511720 near *LDLR* has $b = 0.2209$ and $y = 0.1134$. The ratio is 0.513. This is a log odds, so the odds ratio is $e^{0.513} = 1.67$ for each standard deviation of LDL.

**All variants together (IVW,** inverse-variance weighted). This is a line through zero, with the weights $1/s_j^2$:

$$\hat\theta = \frac{\sum_j b_j y_j / s_j^2}{\sum_j b_j^2 / s_j^2} \tag{13.10}$$

**Example** with *LDLR* ($s = 0.0091$) and *HMGCR* ($b = 0.0727$, $y = 0.0184$, $s = 0.0052$): the sum on top is $302.5 + 49.5 = 352.0$, below it is $589.3 + 195.5 = 784.8$. So $\hat\theta = 0.449$ and the odds ratio is 1.57. *LDLR* has more weight, because its effect is larger.

**Do the variants agree?** Cochran's $Q = \sum_j (y_j - \hat\theta b_j)^2 / s_j^2$. If all variants tell the same story, $Q$ is about the number of variants minus 1. $I^2 = 1 - (J-1)/Q$ is the part of the disagreement that is more than chance. If $Q$ is too large, we make the standard error larger by $\sqrt{Q/(J-1)}$.

**MR-Egger** (Bowden *et al.*, 2015) allows an intercept: $y_j = \alpha + \theta b_j$. The intercept $\alpha$ is the mean side effect. The method is right only if the size of the side effects has nothing to do with the strength of the variants (the InSIDE condition).

**Weighted median:** sort the ratios $\theta_j$ and take the one in the middle, where each variant counts by its weight. It is right if at least half of the weight comes from good variants.

**Strength of a variant:** $F = (b_j / \mathrm{se}_j)^2$. A small $F$ means a weak instrument, and this gives wrong results (step 7).

## The steps, and where they come from

### 13a: After a GWAS: is the signal real, and can it predict?

| step | what happens | source |
|---|---|---|
| 1 LD scores | how many neighbours does a variant have? | Bulik-Sullivan *et al.* 2015 |
| 2 test the method | planted causes against planted errors | Bulik-Sullivan *et al.* 2015 |
| 3 real results | LDL cholesterol and coronary artery disease | Willer *et al.* 2013; van der Harst and Verweij 2018 |
| 4 polygenic scores | clumping, limits, shrinking; other populations | Choi *et al.* 2020; Privé *et al.* 2020 |
| 5 a trap | testing the score in the people it was made from | Choi *et al.* 2020 |

For Bulik-Sullivan *et al.* and Choi *et al.* we [read](../terms/read.md) the preprints.

### 13b: From a region to a variant and a gene

| step | what happens | source |
|---|---|---|
| 1 region | LDL results of the region with their LD | Willer *et al.* 2013; Auton *et al.* 2015 |
| 2 one cause | credible sets by hand, tested with planted causes | Giambartolomei *et al.* 2014 (Bayes factor) |
| 3 several causes | SuSiE by hand and with `susieR` | Wang *et al.* 2020; Zou *et al.* 2022 |
| 4 mistakes | wrong LD panel, turned letters | Zou *et al.* 2022 |
| 5 real data | fine-mapping of LDL at *SORT1* | Musunuru *et al.* 2010 as the truth |
| 6 which gene? | colocalisation with expression in the liver | Giambartolomei *et al.* 2014; GTEx 2020; Kerimov *et al.* 2021 |
| 7 how sure? | planted shared and separate causes | |

### 13c: Mendelian randomisation: does LDL cause heart disease?

| step | what happens | source |
|---|---|---|
| 1 choose the variants | strong, independent, letters compared | Hemani *et al.* 2018 |
| 2 estimate | IVW, Egger, weighted median | Hemani *et al.* 2018; Bowden *et al.* 2015 |
| 3 test the methods | planted side effects | |
| 4 look for trouble | outliers, leave one out, single genes | Hemani *et al.* 2018; Burgess *et al.* 2019 |
| 5 three lipids together | multivariable MR | Burgess *et al.* 2019 |
| 6 the other direction | does the disease change LDL? | Burgess *et al.* 2019 |
| 7 the same people twice | weak instruments and overlap | Burgess *et al.* 2019 |

## Diagnostics

### 13a: After a GWAS: is the signal real, and can it predict?

- [ ] The statistics are not corrected with $\lambda$, or you know that they are.
- [ ] LD scores come from people of similar ancestry.
- [ ] Intercept, slope and their errors are reported, not only $\lambda$.
- [ ] No person is in both the GWAS and the test of the score, and no close relatives.
- [ ] Letters of GWAS and test data were compared, and unclear A/T and C/G variants removed.
- [ ] The limit was chosen in one group of people and tested in another.
- [ ] The ancestry of all groups is reported, and the accuracy for each group.

### 13b: From a region to a variant and a gene

- [ ] All letters were compared with the LD panel, and turned ones corrected.
- [ ] The LD panel fits the people of the GWAS and is large. Best is the LD of the study itself.
- [ ] The disagreement between $z$ and LD was measured and looked at.
- [ ] Variants with far fewer people were removed.
- [ ] The number of causes that was allowed ($L$) is reported.
- [ ] For colocalisation: PP0 to PP4 are reported, with the values of $p_1$, $p_2$ and $p_{12}$.
- [ ] The tissue makes sense for the trait.
- [ ] Both curves were plotted.

### 13c: Mendelian randomisation: does LDL cause heart disease?

- [ ] Variants are strong ($F$ is reported) and independent.
- [ ] Letters were compared, unclear A/T and C/G variants removed, and the numbers are given.
- [ ] Both studies are from people of similar ancestry.
- [ ] The overlap of people is known and reported.
- [ ] IVW, Egger and median are all shown, with $Q$ and the Egger intercept.
- [ ] A scatter plot is shown, and outliers were looked at one by one.
- [ ] Leave one out was done.
- [ ] The other direction was tested.
- [ ] If there are genes with a known function, they are shown alone.

## What goes wrong

### 13a: After a GWAS: is the signal real, and can it predict?

* **Correcting every $\lambda$ away.** This removes real signal (step 3).
* **LD scores of the wrong population.** The scores must fit to the people of the GWAS.
* **Mixing arrays made for suspected regions with others** (step 3).
* **Choosing the p-value limit in the test people** (step 5).
* **Reading a score as a diagnosis** (Figure 2).
* **Using a European score for everybody** (step 4).

### 13b: From a region to a variant and a gene

* **Naming the nearest gene.**
* **Naming the best variant.** It is often not the cause (step 2).
* **Using an LD panel of other people, or a small one** (step 4).
* **Using variants that were tested in very different numbers of people** (step 5).
* **Looking up the best variant in an [eQTL](../terms/eqtl.md) list, and calling it proof** (step 6, *SYPL2*).
* **Reading a low PP4 as "different variants".** Look at PP3. If PP1 is high, the expression study was just too small.
* **Forgetting that the cause may not be in the data.** If it was not measured, the credible set names a neighbour (exercise 3).

### 13c: Mendelian randomisation: does LDL cause heart disease?

* **Not comparing the letters** (step 1).
* **Reporting only IVW** (step 3).
* **Reading a quiet Egger intercept as proof** (step 3).
* **Using variants of a related trait without noticing** (step 5).
* **Using variants of the outcome as instruments** (step 6).
* **The same people in both studies with weak variants** (step 7).
* **Reading the result as the effect of a drug.** The variants act for a whole life, a drug for some years.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Summary statistics for LDL cholesterol, HDL cholesterol and triglycerides, and the gene positions of RefSeq Select on hg19 (UCSC) | GLGC 2013 joint GWAS | open for research |
| Summary statistics for coronary artery disease, 122,733 patients and 424,528 others | GWAS Catalog GCST005194 | open, see source |
| LD scores of European 1000 Genomes samples | Zenodo 8182036 | open, see source |
| Genotypes of chromosome 1, 109.3 to 110.5 Mb, and the liver eQTL results of the same region | 1000 Genomes; eQTL Catalogue QTD000266 | open, see source |

## Sources

- 1000 Genomes Project Consortium, et al. (2015). A global reference for human genetic variation. *Nature* 526:68-74. [doi](https://doi.org/10.1038/nature15393)
- Bowden J, Davey Smith G, Burgess S (2015). Mendelian randomization with invalid instruments: effect estimation and bias detection through Egger regression. *International journal of epidemiology* 44:512-525. [doi](https://doi.org/10.1093/ije/dyv080)
- Bulik-Sullivan BK, et al. (2015). LD Score regression distinguishes confounding from polygenicity in genome-wide association studies. *Nature genetics* 47:291-295. [doi](https://doi.org/10.1038/ng.3211)
- Burgess S, et al. (2019). Guidelines for performing Mendelian randomization investigations: update for summer 2023. *Wellcome open research* 4:186. [doi](https://doi.org/10.12688/wellcomeopenres.15555.3)
- Choi SW, Mak TS, O'Reilly PF (2020). Tutorial: a guide to performing polygenic risk score analyses. *Nature protocols* 15:2759-2772. [doi](https://doi.org/10.1038/s41596-020-0353-1)
- Giambartolomei C, et al. (2014). Bayesian test for colocalisation between pairs of genetic association studies using summary statistics. *PLoS genetics* 10:e1004383. [doi](https://doi.org/10.1371/journal.pgen.1004383)
- GTEx Consortium (2020). The GTEx Consortium atlas of genetic regulatory effects across human tissues. *Science (New York, N.Y.)* 369:1318-1330. [doi](https://doi.org/10.1126/science.aaz1776)
- Hemani G, et al. (2018). The MR-Base platform supports systematic causal inference across the human phenome. *eLife* 7:e34408. [doi](https://doi.org/10.7554/eLife.34408)
- Kerimov N, et al. (2021). A compendium of uniformly processed human gene expression and [splicing](../terms/splicing.md) quantitative trait loci. *Nature genetics* 53:1290-1299. [doi](https://doi.org/10.1038/s41588-021-00924-w)
- Marees AT, et al. (2018). A tutorial on conducting genome-wide association studies: Quality control and statistical analysis. *International journal of methods in psychiatric research* 27:e1608. [doi](https://doi.org/10.1002/mpr.1608)
- Musunuru K, et al. (2010). From noncoding variant to phenotype via SORT1 at the 1p13 cholesterol locus. *Nature* 466:714-719. [doi](https://doi.org/10.1038/nature09266)
- Privé F, Arbel J, Vilhjálmsson BJ (2021). LDpred2: better, faster, stronger. *Bioinformatics (Oxford, England)* 36:5424-5431. [doi](https://doi.org/10.1093/bioinformatics/btaa1029)
- van der Harst P, Verweij N (2018). Identification of 64 Novel Genetic Loci Provides an Expanded View on the Genetic Architecture of Coronary Artery Disease. *Circulation research* 122:433-443. [doi](https://doi.org/10.1161/circresaha.117.312086)
- Wand H, et al. (2021). Improving reporting standards for polygenic scores in risk prediction studies. *Nature* 591:211-219. [doi](https://doi.org/10.1038/s41586-021-03243-6)
- Wang G, Sarkar A, Carbonetto P, Stephens M (2020). A simple new approach to variable selection in regression, with application to genetic fine mapping. *Journal of the Royal Statistical Society. Series B, Statistical methodology* 82:1273-1300. [doi](https://doi.org/10.1111/rssb.12388)
- Willer CJ, et al. (2013). Discovery and refinement of loci associated with lipid levels. *Nature genetics* 45:1274-1283. [doi](https://doi.org/10.1038/ng.2797)
- Zou Y, Carbonetto P, Wang G, Stephens M (2022). "[Fine-mapping](../terms/fine-mapping.md) from summary data with the ""Sum of Single Effects"" model". *PLoS genetics* 18:e1010299. [doi](https://doi.org/10.1371/journal.pgen.1010299)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 12: Genome-wide association studies](topic-12-genome-wide-association-studies.md) | Next: [Topic 28: Amplicon microbiome (16S)](topic-28-amplicon-microbiome-16s.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
