# Topic 19: Single-cell RNA-seq

**Notebook:** `19a` [Python](../../modules/19_single_cell_rnaseq/19a_droplets_to_cell_types.ipynb), `19b` [Python](../../modules/19_single_cell_rnaseq/19b_compare_conditions.ipynb), step 24 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **19a, Single-cell RNA-seq, part A: from droplets to named [cell types](../terms/cell-type-annotation.md).** Which kinds of cells are in a blood sample, and how sure can we be of each group?
- **19b, Single-cell RNA-seq, part B: comparing people and conditions.** Blood cells of eight patients were treated with interferon beta, or left alone. Which genes change in which cell type? And how many of the "changes" are only differences between people?

## The biology in one picture

![Principle of droplet-based single-cell RNA-seq](../../modules/19_single_cell_rnaseq/figures/Zheng2017_fig1.jpg)

**Figure 1. How single cells get their label.** (a) Cells, reagents and gel beads meet in a chip with eight channels. Then come reverse transcription (RT), amplification and sequencing. (b) At a crossing of thin channels, oil cuts the stream into droplets. A droplet ideally holds one bead and one cell. (c) About 80 % of the droplets hold exactly one bead. (d) Each bead carries many copies of a DNA strand with three parts that matter. The **[barcode](../terms/index-hopping-and-barcodes.md)** is the same on the whole bead. The **[UMI](../terms/molecular-identifier-umi.md)** is different on each strand. A row of T catches the poly-A tail of messenger RNA. (e) The finished molecule. (f) The computer steps from [reads](../terms/read.md) to the table of genes and cells.

**What to take from it:** the barcode says *which cell*, the UMI says *which molecule*. Copies made by amplification have the same UMI and are counted once. So the table counts molecules, not reads.

*Source: Fig. 1 of Zheng et al. (2017), Nature Communications 8:14049, [10.1038/ncomms14049](https://doi.org/10.1038/ncomms14049). CC BY.*

## Key equations

### 19a: Single-cell RNA-seq, part A: from droplets to named cell types

**1. Is a droplet different from the [background](../terms/background.md)?** All droplets with at most 100 molecules together give the background: a share $p_g$ for each gene. If a droplet with $n$ molecules is empty, its counts $y_g$ are $n$ random draws from these shares:

$$\log L = \log n! + \sum_g \left( y_g \log p_g - \log y_g! \right) \tag{19.1}$$

We do not need a formula for the [p-value](../terms/p-value.md). We draw many artificial empty droplets with the same $n$ and count how many are as unlikely as ours: $p = (1 + \text{number as unlikely}) / (1 + \text{number drawn})$.

**2. A limit that ignores outliers.** The mean and the standard deviation are pulled by the bad cells that we want to find. The median is not. The **median absolute deviation** is

$$\text{MAD} = 1.4826 \cdot \operatorname{median}\left(|x_i - \operatorname{median}(x)|\right) \tag{19.2}$$

*Example.* 1, 2, 3, 4, 100: the median is 3, the distances are 2, 1, 0, 1, 97, their median is 1. MAD = 1.48. The value 100 has no influence. The factor 1.4826 makes MAD equal to the standard deviation for a normal distribution.

**3. Why the logarithm.** For counts, the variance grows with the mean: $\text{Var} = \mu + \alpha\mu^2$. Without a transformation, a few very active genes decide everything. Two ways out:

$$\text{log: } \log\left(\frac{y_{gc}}{s_c} + 1\right) \qquad\qquad \text{Pearson residual: } \frac{y_{gc} - \mu_{gc}}{\sqrt{\mu_{gc} + \alpha\mu_{gc}^2}} \tag{19.3}$$

$s_c$ is the [size factor](../terms/library-size.md) of the cell: its total, divided by the mean total.

![Four ways to transform counts](../../modules/19_single_cell_rnaseq/figures/AhlmannEltze2023_fig1.jpg)

**Figure 3. What a transformation should do.** The columns are raw counts and three transformations. (a) Droplets that all hold the same RNA solution, so nothing should differ. The colour is the number of molecules. In the first two columns the colour runs from left to right: the depth of sequencing still decides the position. (b) Variance against mean, one point per gene. (c) One [marker gene](../terms/marker-gene.md) in lung cells. Purple: the cell type that makes it.

**What to take from it:** no transformation is perfect. After the logarithm, some influence of the depth remains. In their benchmark the simple logarithm followed by a [principal component](../terms/principal-component-analysis.md) analysis still did as well as or better than the more complex methods.

*Source: Fig. 1 of Ahlmann-Eltze & Huber (2023), Nature Methods 20:665, [10.1038/s41592-023-01814-1](https://doi.org/10.1038/s41592-023-01814-1). CC BY.*

**4. A good division of a network.** Connect each cell with its [nearest neighbours](../terms/neighbour-graph.md). $A_{ij}$ is the strength of a connection, $k_i$ the sum of the connections of cell $i$, $2m$ the sum over all cells. The **modularity** compares the connections inside groups with those expected by chance:

$$Q = \frac{1}{2m}\sum_{ij}\left(A_{ij} - \gamma\,\frac{k_i k_j}{2m}\right)\delta(c_i, c_j) \tag{19.4}$$

$\delta$ is 1 if both cells are in the same group. $\gamma$ is the **resolution**: a larger value gives more and smaller groups. **You choose it. The data do not.**

![A community that falls apart](../../modules/19_single_cell_rnaseq/figures/Traag2019_fig2.jpg)

**Figure 4. Why Leiden replaced Louvain.** (a) Node 0 holds the red group together. (b) The older algorithm moves node 0 to the blue group, because that improves $Q$. The red group now consists of two parts with no connection between them, and stays like this.

**What to take from it:** Leiden checks for this and guarantees connected groups. In the tests of the authors up to 16 % of the Louvain groups were disconnected.

*Source: Fig. 2 of Traag et al. (2019), Scientific Reports 9:5233, [10.1038/s41598-019-41695-z](https://doi.org/10.1038/s41598-019-41695-z). CC BY.*

### 19b: Single-cell RNA-seq, part B: comparing people and conditions

**1. What is a [replicate](../terms/replicate.md)?** We measure gene $g$ in cell $c$ of person $d$:

$$y_{dc} = \mu + b_d + e_{dc}, \qquad \operatorname{Var}(b_d) = \sigma_b^2, \quad \operatorname{Var}(e_{dc}) = \sigma_e^2 \tag{19.5}$$

$b_d$ is what makes the **person** special, $e_{dc}$ what makes the single **cell** special. With $D$ people and $n$ cells each, the mean of a group has the variance

$$\operatorname{Var}(\bar y) = \frac{\sigma_b^2}{D} + \frac{\sigma_e^2}{D\,n} \tag{19.6}$$

More cells ($n$) make only the second part smaller. **The first part stays, no matter how many cells you measure.** Only more people help.

**2. How much does that matter?** The share of the variance that belongs to the person is the **[intraclass correlation](../terms/intraclass-correlation.md)** $\rho = \sigma_b^2 / (\sigma_b^2 + \sigma_e^2)$. A test that treats cells as independent underestimates the variance by the factor

$$\text{design effect} = 1 + (n - 1)\,\rho \tag{19.7}$$

*Example.* $\rho = 0.01$ looks like nothing. With 333 cells per person the factor is $1 + 332 \cdot 0.01 = 4.3$. The test statistic is $\sqrt{4.3} = 2.1$ times too large. It is the same formula as for gene sets in module 35, only with cells in place of genes.

**3. The way out: [pseudobulk](../terms/pseudobulk.md).** Add up the counts of all cells of one type from one person:

$$Y_{gd} = \sum_{c \in d} y_{gdc} \tag{19.8}$$

Now there is one number per person, as in bulk RNA-seq, and the tools of module 14 apply. The differences between people are visible to the test.

![False discoveries when replicates are ignored](../../modules/19_single_cell_rnaseq/figures/Squair2021_fig4.jpg)

**Figure 2. The same problem in 14 studies.** (a) Simulated people that differ a little (top) or a lot (bottom), divided at random into "control" and "treatment". (b) Number of genes that seem to differ, although nothing does. The more people differ, the more false genes appear with a test on single cells (green) and with invented replicates (red). With real people as replicates (dark blue) there are almost none. (c) The false genes are those that vary most between people. (d) T cells of the **data set of this lesson**, untreated people only: 7 against 120 genes. (e) Untreated people in 14 studies: methods on single cells (blue) find hundreds, pseudobulk methods (red) few. (f, g) The same in spinal cord sections, and the lost variance in many data sets.

**What to take from it:** the number of cells is not the number of replicates. We repeat panel d ourselves in step 4.

*Source: Fig. 4 of Squair et al. (2021), Nature Communications 12:5692, [10.1038/s41467-021-25960-2](https://doi.org/10.1038/s41467-021-25960-2). CC BY.*

## The steps, and where they come from

### 19a: Single-cell RNA-seq, part A: from droplets to named cell types

![Workflow of a single-cell analysis](../../modules/19_single_cell_rnaseq/figures/Luecken2019_fig1.jpg)

**Figure 2. The usual path of an analysis.** Left: preparation. The counts are checked for quality, [normalised](../terms/normalisation.md) and corrected, informative genes are selected, and the cells are drawn on a map. Right: what comes next. [Clusters](../terms/clustering.md) are found and named. Then follow trajectories (module 20), [differential expression](../terms/differential-expression.md) and changes in composition (part B).

**What to take from it:** every box is a decision that changes all boxes after it.

*Source: Fig. 1 of Luecken & Theis (2019), Molecular Systems Biology 15:e8746, [10.15252/msb.20188746](https://doi.org/10.15252/msb.20188746). CC BY.*

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Find the cells | test against background, as in EmptyDrops | also finds small cells | limit for "empty" | Lun 2019 |
| Quality | median absolute deviation | limits follow from the data | how many deviations | Heumos 2023 |
| Ambient RNA | idea of SoupX | uses the empty droplets | genes that a cell type cannot make | Young 2020 |
| Doublets | Scrublet | makes artificial doublets and compares | expected rate | Wolock 2019 |
| Normalise | log of scaled counts | as good as more complex methods | size factor | Ahlmann-Eltze 2023 |
| Cluster | Leiden | well-connected groups | resolution | Traag 2019 |
| Draw | UMAP | for looking only | seed, neighbours | McInnes 2018, Chari 2023 |
| Name | marker genes and CellTypist | two independent ways | reference cells | Domínguez Conde 2022 |

All steps run in scanpy (Wolf *et al.*, 2018).

### 19b: Single-cell RNA-seq, part B: comparing people and conditions

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Doublets | demuxlet (given), Scrublet | genetic truth against prediction | expected rate | Kang 2018, Wolock 2019 |
| Join conditions | Harmony | fast, changes only the components | what counts as "batch" | Korsunsky 2019, Luecken 2022 |
| Sum per person | matrix product | one value per person and cell type | at least 10 cells | Squair 2021, Crowell 2020 |
| Test | DESeq2 (here pydeseq2) | made for few replicates | `~ donor + condition` | Love 2014 |
| Cell numbers | paired test on proportions | people are the replicates | the unit of counting | Heumos 2023, Dann 2022 |

## Diagnostics

### 19a: Single-cell RNA-seq, part A: from droplets to named cell types

- [ ] I looked at the barcode rank plot and know how the cells were chosen.
- [ ] Limits for quality follow from my data, and I counted what each one removes.
- [ ] I know the share of ambient RNA.
- [ ] [Doublets](../terms/doublet.md) were searched **per sample**, before samples were joined.
- [ ] No principal component simply shows the number of molecules, or I know which one does.
- [ ] I tried several resolutions and seeds, and I report the ones I used.
- [ ] Every cell type has markers **and** a second source for its name.
- [ ] All claims are made from the data, not from the map.

### 19b: Single-cell RNA-seq, part B: comparing people and conditions

- [ ] There are at least three people (or animals) per condition. More people are better than more cells.
- [ ] Conditions are spread over the runs, or people are mixed within runs.
- [ ] The test uses one value per person and cell type.
- [ ] If the same people are in both conditions, the person is in the model.
- [ ] Samples with fewer than 10 cells of a type were left out for that type.
- [ ] I compared control with control once, and found almost nothing.
- [ ] I report how many people **and** how many cells.

## What goes wrong

### 19a: Single-cell RNA-seq, part A: from droplets to named cell types

* **Starting from the filtered table.** You cannot see what was thrown away, and you lose [the profile](../terms/sequence-profile.md) of the background.
* **Fixed limits copied from a tutorial.** "At most 5 % mitochondrial" removes whole cell types in some tissues. Look at your distribution.
* **Clusters taken as facts.** The resolution made them. A cluster becomes a cell type only with independent evidence.
* **P-values of marker genes.** The same data made the clusters and test them. The p-values are always too small. Use markers as a ranking.
* **Distances and sizes read from a [UMAP](../terms/umap.md).**
* **A cluster between two others.** Before you call it a transition, check its doublet scores.

### 19b: Single-cell RNA-seq, part B: comparing people and conditions

* **Cells taken as replicates.** The most common error in the field, and the most expensive one.
* **Invented replicates.** Splitting the cells of a group into random portions does not help. The portions are too similar.
* **All cells of one condition in one run.** Then a difference between runs looks like an effect. This is also true for the data of this lesson: the two conditions are two runs.
* **Corrected values in a test.** Harmony changes components, other methods change expression values. Test the **counts**, and put the [batch](../terms/batch-effect.md) into the model.
* **Number of changed genes compared between cell types.** It mostly follows the number of cells.
* **Clusters found separately in each condition.** Name the cells after joining, then compare the same type.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| 2,700 blood cells of one donor | 10x Genomics pbmc3k | CC BY 4.0 (10x) |
| Blood cells of eight patients with and without interferon beta | GEO GSE96583, Bioconductor muscData | open (GEO) |

## Sources

- Ahlmann-Eltze C, Huber W (2023). Comparison of transformations for single-cell RNA-seq data. *Nature methods* 20:665-672. [doi](https://doi.org/10.1038/s41592-023-01814-1)
- Amezquita RA, et al. (2020). Orchestrating single-cell analysis with Bioconductor. *Nature methods* 17:137-145. [doi](https://doi.org/10.1038/s41592-019-0654-x)
- Chari T, Pachter L (2023). The specious art of single-cell genomics. *PLoS computational biology* 19:e1011288. [doi](https://doi.org/10.1371/journal.pcbi.1011288)
- Crowell HL, et al. (2020). muscat detects subpopulation-specific state [transitions](../terms/transitions-and-transversions.md) from multi-sample multi-condition single-cell transcriptomics data. *Nature communications* 11:6077. [doi](https://doi.org/10.1038/s41467-020-19894-4)
- Dann E, Henderson NC, Teichmann SA, Morgan MD, Marioni JC (2022). Differential abundance testing on single-cell data using k-nearest neighbor graphs. *Nature biotechnology* 40:245-253. [doi](https://doi.org/10.1038/s41587-021-01033-z)
- Domínguez Conde C, et al. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. *Science (New York, N.Y.)* 376:eabl5197. [doi](https://doi.org/10.1126/science.abl5197)
- Hafemeister C, Satija R (2019). Normalization and variance stabilization of single-cell RNA-seq data using regularized [negative binomial](../terms/negative-binomial-distribution.md) regression. *Genome biology* 20:296. [doi](https://doi.org/10.1186/s13059-019-1874-1)
- Hao Y, et al. (2021). Integrated analysis of multimodal single-cell data. *Cell* 184:3573-3587.e29. [doi](https://doi.org/10.1016/j.cell.2021.04.048)
- Heumos L, et al. (2023). Best practices for single-cell analysis across modalities. *Nature reviews. Genetics* 24:550-572. [doi](https://doi.org/10.1038/s41576-023-00586-w)
- Kang HM, et al. (2018). Multiplexed droplet single-cell RNA-sequencing using natural genetic variation. *Nature biotechnology* 36:89-94. [doi](https://doi.org/10.1038/nbt.4042)
- Korsunsky I, et al. (2019). Fast, sensitive and accurate integration of single-cell data with Harmony. *Nature methods* 16:1289-1296. [doi](https://doi.org/10.1038/s41592-019-0619-0)
- Liberzon A, et al. (2015). The Molecular [Signatures](../terms/mutational-signature.md) Database (MSigDB) [hallmark gene](../terms/hallmark-gene.md) set collection. *Cell systems* 1:417-425. [doi](https://doi.org/10.1016/j.cels.2015.12.004)
- Lopez R, Regier J, Cole MB, Jordan MI, Yosef N (2018). Deep generative modeling for single-cell transcriptomics. *Nature methods* 15:1053-1058. [doi](https://doi.org/10.1038/s41592-018-0229-2)
- Love MI, Huber W, Anders S (2014). Moderated estimation of [fold change](../terms/fold-change.md) and  [dispersion](../terms/dispersion.md) for RNA-seq data with DESeq2. *Genome biology* 15:550. [doi](https://doi.org/10.1186/s13059-014-0550-8)
- Luecken MD, Theis FJ (2019). Current best practices in single-cell RNA-seq analysis: a tutorial. *Molecular systems biology* 15:e8746. [doi](https://doi.org/10.15252/msb.20188746)
- Luecken MD, et al. (2022). Benchmarking atlas-level data integration in single-cell genomics. *Nature methods* 19:41-50. [doi](https://doi.org/10.1038/s41592-021-01336-8)
- Lun ATL, et al. (2019). EmptyDrops: distinguishing cells from empty droplets in droplet-based single-cell RNA sequencing data. *Genome biology* 20:63. [doi](https://doi.org/10.1186/s13059-019-1662-y)
- Macosko EZ, et al. (2015). Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets. *Cell* 161:1202-1214. [doi](https://doi.org/10.1016/j.cell.2015.05.002)
- Mazewski C, Perez RE, Fish EN, Platanias LC (2020). Type I Interferon (IFN)-Regulated Activation of Canonical and Non-Canonical Signaling Pathways. *Frontiers in immunology* 11:606456. [doi](https://doi.org/10.3389/fimmu.2020.606456)
- McInnes L, Healy J, Saul N, Großberger L (2018). UMAP: Uniform Manifold Approximation and Projection. *Journal of Open Source Software* 3:861. [doi](https://doi.org/10.21105/joss.00861)
- Melsted P, et al. (2021). Modular, efficient and constant-memory single-cell RNA-seq preprocessing. *Nature biotechnology* 39:813-818. [doi](https://doi.org/10.1038/s41587-021-00870-2)
- Squair JW, et al. (2021). Confronting false discoveries in single-cell differential expression. *Nature communications* 12:5692. [doi](https://doi.org/10.1038/s41467-021-25960-2)
- Traag VA, Waltman L, van Eck NJ (2019). From Louvain to Leiden: guaranteeing well-connected communities. *Scientific reports* 9:5233. [doi](https://doi.org/10.1038/s41598-019-41695-z)
- Wolf FA, Angerer P, Theis FJ (2018). SCANPY: large-scale single-cell gene expression data analysis. *Genome biology* 19:15. [doi](https://doi.org/10.1186/s13059-017-1382-0)
- Wolock SL, Lopez R, Klein AM (2019). Scrublet: Computational Identification of Cell Doublets in Single-Cell Transcriptomic Data. *Cell systems* 8:281-291.e9. [doi](https://doi.org/10.1016/j.cels.2018.11.005)
- Young MD, Behjati S (2020). SoupX removes ambient RNA [contamination](../terms/completeness-and-contamination.md) from droplet-based single-cell RNA sequencing data. *GigaScience* 9:giaa151. [doi](https://doi.org/10.1093/gigascience/giaa151)
- Zheng GX, et al. (2017). Massively parallel digital transcriptional profiling of single cells. *Nature communications* 8:14049. [doi](https://doi.org/10.1038/ncomms14049)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 17: Translation and RNA-binding proteins](topic-17-translation-and-rna-binding-proteins.md) | Next: [Topic 20: Trajectories and RNA velocity](topic-20-trajectories-and-rna-velocity.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
