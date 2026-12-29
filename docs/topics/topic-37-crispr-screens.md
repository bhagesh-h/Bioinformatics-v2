# Topic 37: CRISPR screens

**Notebook:** `37a` [Python](../../modules/37_crispr_screens/37a_counts_to_genes.ipynb), `37b` [Python](../../modules/37_crispr_screens/37b_how_sure_is_essential.ipynb), `37c` [Python](../../modules/37_crispr_screens/37c_beyond_the_gene.ipynb), step 37 of 38 in the [reading order](../guide/reading-order.md).

## The question

- **37a, From guide counts to the genes a cell needs.** In a [pooled CRISPR screen](../terms/pooled-screen.md) every cell loses one gene, and all the cells grow together in one flask. A cell that lost a gene it needs grows slower or dies, so the [guide RNA](../terms/guide-rna.md) of that gene becomes rare. How do we get from counts of guide RNAs to a list of the genes a cell needs, and how do we know that the list is right?
- **37b, How sure is essential?** Lesson 37a ranked the genes by the mean [fold change](../terms/fold-change.md) of their guides and stopped there. A published tool does more. It asks how far a guide can move by chance alone. It puts the guides of a gene together into one number, and it attaches a p value or a [Bayes factor](../terms/bayes-factor.md) to that number. What do those numbers mean, how are they built, and what do they buy?
- **37c, What a screen measures besides the gene.** A screen is [read](../terms/read.md) as a statement about genes, but a guide does not know what a gene is. It knows a place in the genome, and Cas9 cuts there. What else does the measurement pick up: the cut itself, the number of places a guide fits, where those places lie on the chromosomes, and what the cells were fed?

## The biology in one picture

![Growth curves of cells in a screen and the fold changes they produce](../../modules/37_crispr_screens/figures/Hart2016_fig1.jpg)

**Figure 1. What dropping out looks like.** (A) Simulated cells over time. Blue, cells that double at every step. Red, cells with a fitness defect, which grow slower, and cells with growth arrest, which stay as they are. Black, cells that die. The axis on the right turns the number of cells into the fold change that the sequencing measures. (B) Density of the fold change in a real screen: all guides in black, guides against [core essential genes](../terms/core-essential-gene.md) in red, guides against nonessential genes in blue. (C) The same two densities read as evidence. The left axis gives the log likelihood of each curve, the right axis their ratio, which is the log Bayes factor.

**What to take from it:** a needed gene does not give a yes or a no. It shifts the whole distribution of its guides, and the shift grows with time. Lesson 37b builds a score from exactly the two densities in panel B.

*Source: Fig. 1 of Hart and Moffat (2016), BMC Bioinformatics 17:164, [10.1186/s12859-016-1015-8](https://doi.org/10.1186/s12859-016-1015-8). CC BY.*

## Key equations

### 37a: From guide counts to the genes a cell needs

**From counts to a fold change.** Let $c_{gs}$ be the number of reads of guide $g$ in sample $s$. Half a read is added to every count, so that a zero does not break the logarithm. The samples were read to different depths, so each sample $s$ gets a [size factor](../terms/library-size.md)

$$d_s = \operatorname{median}_g \frac{c_{gs} + 0.5}{\left(\prod_{t=1}^{m} (c_{gt} + 0.5)\right)^{1/m}} \tag{37.1}$$

The denominator is the geometric mean of that guide over all $m$ samples. The fraction therefore asks how much larger this sample is than the typical sample of this guide, and the median over all guides answers it for the sample as a whole. The fold change of a guide between the end and the start of the screen is

$$f_g = \log_2 \frac{(c_{g,\mathrm{end}} + 0.5) / d_{\mathrm{end}}}{(c_{g,\mathrm{start}} + 0.5) / d_{\mathrm{start}}} \tag{37.2}$$

A value of $-1$ means half as many cells, a value of $-3$ means eight times fewer.

**Why the read total is the wrong yardstick.** Every sample is sequenced to a fixed number of reads. If many guides disappear, the reads they would have taken are shared out over the guides that stay. Dividing by the read total then lifts every surviving guide, and the screen looks as if many genes slow the cells down. The median of ratios asks for the typical guide instead, and the typical guide does nothing. That is the assumption we want, and it is the same argument as for bulk RNA-seq in lesson 14.

**One number per gene.** The simplest gene score is the mean of the fold changes of its guides, averaged over the three flasks. It uses no statistics at all, which makes it a fair yardstick for the tools that do.

**How a ranking is measured.** Sort all genes by their score and walk down the list. [Precision](../terms/precision-and-recall.md) is the share of core essential genes among the genes seen so far. Recall is the share of all core essential genes that have been passed. The [AUROC](../terms/auroc.md) is the chance that a core essential gene drawn at random has a lower score than a nonessential gene drawn at random. A coin gives 0.5 and a perfect ranking gives 1.

### 37b: How sure is essential?

**Counts vary more than counting.** If reads were drawn at random from a fixed pool, the number of reads of a guide would be [Poisson](../terms/poisson-distribution.md), and its variance would equal its mean. Real flasks differ by more: the cells are split, grown and harvested separately. MAGeCK writes the variance as a function of the mean, $\operatorname{Var} = \mathrm{mean} + k \cdot \mathrm{mean}^{b}$, and fits $k$ and $b$ across all guides (Li *et al.* 2014). We fit the same shape as a straight line in a log plot, after averaging means and variances inside 50 bins so that one noisy guide cannot bend the fit.

**The test for one guide.** A [negative binomial](../terms/negative-binomial-distribution.md) is a Poisson whose mean is itself random. With a mean $\mu$ and a variance $v > \mu$ it is written with

$$p = \frac{\mu}{v}, \qquad r = \frac{\mu p}{1 - p} \tag{37.3}$$

where $r$ is the number of failures and $p$ the success probability. We take $\mu$ from the start sample and $v$ from the fitted curve, and ask for the probability that the end sample is as small as it is or smaller. That is the one sided p value of a guide that dropped out.

**From guides to a gene: [rank aggregation](../terms/rank-aggregation.md).** Sort all guides of the screen by their p value and give each guide its position as a share $r \in (0, 1]$. A gene with $k$ guides has shares $r_1 \le r_2 \le \dots \le r_k$. If the gene does nothing, each $r_i$ is the $i$-th smallest of $k$ draws from a uniform distribution, which follows a beta distribution with parameters $i$ and $k - i + 1$. The score of the gene is

$$\rho = \min_{i\,:\,r_i \le \alpha} \; \mathrm{Beta}(r_i;\, i,\, k - i + 1) \tag{37.4}$$

In words: take the guide whose position is most surprising for its rank, and report how surprising it is. The cutoff $\alpha$, which MAGeCK sets to 0.25, keeps guides that did nothing out of the calculation. This is the rule of Kolde *et al.* 2012, which MAGeCK uses.

**Evidence instead of a p value.** A p value asks how unlikely the data are if the gene does nothing. A Bayes factor asks which of two known distributions the data fit better. The two distributions are measured on the reference genes: $P(f \mid \text{essential})$ from the guides of the 684 core essential genes and $P(f \mid \text{nonessential})$ from the guides of the 926 nonessential genes. For one guide with fold change $f$,

$$\mathrm{BF}(f) = \log_2 \frac{P(f \mid \text{essential})}{P(f \mid \text{nonessential})} \tag{37.5}$$

and the Bayes factors of all guides of a gene, in all flasks, are added up. This is the method of BAGEL (Hart *et al.* 2016). Adding them is what makes a gene with four mediocre guides come out above a gene with one strong guide.

**Why the curve is made monotone.** Far on the left there are almost no nonessential guides, so the ratio of the two densities becomes noisy, and it even rises again on the right where both densities are small. A guide that dropped less cannot be stronger evidence for an essential gene, so we force the curve to fall from left to right. BAGEL solves the same problem by drawing the training genes again and again and averaging.

### 37c: What a screen measures besides the gene

**All of it is a comparison of medians.** A fold change is noisy and its distribution has a long tail to the left, so every group in this lesson is described by its median and not by its mean. Where a difference between two medians matters, it is given with an interval from 500 draws with replacement from the two groups.

**Why core essential genes are removed before looking at positions.** Genes are not spread evenly over the chromosomes. A region full of ribosomal proteins would look like a region with extra copies. We therefore drop every guide against a gene in the core essential list before any regional number, which leaves 68,213 of the 70,737 placed guides. What remains is a mixture of genes with no strong effect, so a regional shift is a property of the region.

**The paired comparison inside a gene.** The guides of one gene share the gene, so a difference between them cannot come from the gene. For every gene that has both kinds, we take the mean of its guides that cut in several places minus the mean of its guides that cut once. The median of that difference over genes is reported. This is the cleanest measurement of the cutting effect that the data allow.

**Neighbours.** If a region is present in two copies, all guides in it drop a little further, so two guides that lie close together are more alike than two guides drawn at random. We pair every guide with the next guide of a different gene within 2 megabases and correlate the two fold changes. Shuffling one side of the pairs then shows what the same calculation gives when the position is destroyed.

## The steps, and where they come from

### 37a: From guide counts to the genes a cell needs

| step | what happens | source |
|---|---|---|
| 1 the counts | one row per guide, one column per sample | Li *et al.* 2014 |
| 2 reads to counts | the 20 letters of every read are matched against the library | Li *et al.* 2014 |
| 3 the library at the start | how evenly the guides were read, how many are missing | Joung *et al.* 2017, Hart *et al.* 2017 |
| 4 normalisation | size factors by median of ratios, not by read totals | Li *et al.* 2014 |
| 5 fold change per guide | day 18 against day 0, in three flasks | Hart *et al.* 2016 |
| 6 from guides to genes | mean of the guides, then precision and recall against the reference sets | Hart *et al.* 2015, Hart *et al.* 2017 |
| 7 the published tool | `mageck test` with its own guide test and gene ranking | Li *et al.* 2014, Wang *et al.* 2019 |

### 37b: How sure is essential?

| step | what happens | source |
|---|---|---|
| 1 counts and tool output | the same counts as in 37a, and `mageck test` run once | Li *et al.* 2014 |
| 2 the variance model | fit how much counts vary around their mean | Li *et al.* 2014 |
| 3 a test for one guide | negative binomial, one p value per guide | Li *et al.* 2014 |
| 4 guides to a gene | rank aggregation, rebuilt and checked against MAGeCK | Li *et al.* 2014, Kolde *et al.* 2012 |
| 5 evidence instead of a p value | Bayes factor from the two reference distributions | Hart *et al.* 2016, Kim and Hart 2021 |
| 6 four rankings | precision, recall and AUROC on the same genes | Hart *et al.* 2016 |
| 7 how big a screen must be | guides per gene, flasks, read depth | Hart *et al.* 2017, Li *et al.* 2014 |

### 37c: What a screen measures besides the gene

| step | what happens | source |
|---|---|---|
| 1 counts, target sites and positions | three files of the same library joined by the name of the guide | Kim and Hart 2021, Hart *et al.* 2017 |
| 2 what a cut costs | guides with no target against guides that cut once | Hart *et al.* 2017 |
| 3 guides that cut in several places | fold change by number of perfect matches, inside and between genes | Kim and Hart 2021 |
| 4 where the guide sits | medians by chromosome, a running median along chromosome 15, neighbouring guides | Meyers *et al.* 2017, Essletzbichler *et al.* 2014 |
| 5 two conditions | `mageck test` of the starved flasks against the fed flasks | Li *et al.* 2014 |
| 6 what a single cell readout would add | Perturb-seq, as an outlook | Dixit *et al.* 2016, Replogle *et al.* 2022 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| MAGeCK's own demo: reads of a small screen with its guide library, and counts of two leukaemia cell lines | MAGeCK source, demo | BSD |
| A genome-wide knockout screen in HAP1 cells: guide counts at day 0, 3 and 18 in two conditions, the guide library with positions and target sites, and the reference gene sets | github hart-lab/bagel (BAGEL2) | MIT |

## Sources

- Dibble CC, et al. (2012). TBC1D7 is a third subunit of the TSC1-TSC2 complex upstream of mTORC1. *Molecular cell* 47:535-546. [doi](https://doi.org/10.1016/j.molcel.2012.06.009)
- Dixit A, et al. (2016). Perturb-Seq: Dissecting Molecular Circuits with Scalable Single-Cell RNA Profiling of Pooled Genetic Screens. *Cell* 167:1853-1866.e17. [doi](https://doi.org/10.1016/j.cell.2016.11.038)
- Doench JG, et al. (2016). Optimized sgRNA design to maximize activity and minimize off-target effects of CRISPR-Cas9. *Nature biotechnology* 34:184-191. [doi](https://doi.org/10.1038/nbt.3437)
- Essletzbichler P, et al. (2014). Megabase-scale deletion using CRISPR/Cas9 to generate a fully haploid human cell line. *Genome research* 24:2059-2065. [doi](https://doi.org/10.1101/gr.177220.114)
- Hart T, Moffat J (2016). BAGEL: a computational framework for identifying essential genes from pooled [library](../terms/library.md) screens. *BMC bioinformatics* 17:164. [doi](https://doi.org/10.1186/s12859-016-1015-8)
- Hart T, et al. (2015). High-Resolution CRISPR Screens Reveal Fitness Genes and Genotype-Specific Cancer Liabilities. *Cell* 163:1515-1526. [doi](https://doi.org/10.1016/j.cell.2015.11.015)
- Hart T, et al. (2017). Evaluation and Design of Genome-Wide CRISPR/SpCas9 Knockout Screens. *G3 (Bethesda, Md.)* 7:2719-2727. [doi](https://doi.org/10.1534/g3.117.041277)
- Joung J, et al. (2017). Genome-scale CRISPR-Cas9 knockout and transcriptional activation screening. *Nature protocols* 12:828-863. [doi](https://doi.org/10.1038/nprot.2017.016)
- Kim E, Hart T (2021). Improved analysis of CRISPR fitness screens and reduced off-target effects with the BAGEL2 gene essentiality classifier. *Genome medicine* 13:2. [doi](https://doi.org/10.1186/s13073-020-00809-3)
- Kolde R, Laur S, Adler P, Vilo J (2012). Robust rank aggregation for gene list integration and [meta-analysis](../terms/meta-analysis.md). *Bioinformatics (Oxford, England)* 28:573-580. [doi](https://doi.org/10.1093/bioinformatics/btr709)
- Li W, et al. (2014). MAGeCK enables robust identification of essential  genes from genome-scale CRISPR/Cas9 knockout  screens. *Genome biology* 15:554. [doi](https://doi.org/10.1186/s13059-014-0554-4)
- Meyers RM, et al. (2017). Computational correction of [copy number](../terms/copy-number.md) effect improves specificity of CRISPR-Cas9 essentiality screens in cancer cells. *Nature genetics* 49:1779-1784. [doi](https://doi.org/10.1038/ng.3984)
- Replogle JM, et al. (2022). Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq. *Cell* 185:2559-2575.e28. [doi](https://doi.org/10.1016/j.cell.2022.05.013)
- Shalem O, et al. (2014). Genome-scale CRISPR-Cas9 knockout screening in human cells. *Science (New York, N.Y.)* 343:84-87. [doi](https://doi.org/10.1126/science.1247005)
- Wang B, et al. (2019). Integrative analysis of pooled CRISPR genetic screens using MAGeCKFlute. *Nature protocols* 14:756-780. [doi](https://doi.org/10.1038/s41596-018-0113-7)
- Wang T, Wei JJ, Sabatini DM, Lander ES (2014). Genetic screens in human cells using the CRISPR-Cas9 system. *Science (New York, N.Y.)* 343:80-84. [doi](https://doi.org/10.1126/science.1246981)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 33: Cytometry](topic-33-cytometry.md) | Next: [Topic 36: Networks and multi-omics](topic-36-networks-and-multi-omics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
