# Topic 33: Cytometry

**Notebook:** `33a` [R](../../modules/33_cytometry/33a_from_light_to_cells.Rmd), `33b` [R](../../modules/33_cytometry/33b_groups_without_gates.Rmd), `33c` [R](../../modules/33_cytometry/33c_which_cells_respond.Rmd), step 36 of 39 in the [reading order](../guide/reading-order.md).

## The question

- **33a, From coloured light to counted cells.** A [flow cytometer](../terms/flow-and-mass-cytometry.md) sends cells past a laser one by one and records coloured light. How do we get from that light to a sentence such as "261 of 10,000 CD8 T cells make interferon gamma"? And how wrong does that number become if one step is left out?
- **33b, Groups of cells without [gates](../terms/gate.md).** With 32 markers there are 496 pairs of markers to plot. Nobody draws gates on all of them. Can a program find the [cell types](../terms/cell-type-annotation.md) by itself, and how do we know that its groups are right?
- **33c, Which cells respond.** Blood cells of eight people were measured at rest and after 30 minutes of stimulation. Which cell types react, and with which signals? And what is the sample size here: 172,791 cells, or eight people?

## The biology in one picture

![Emission spectra of dyes, and ion signals of a mass cytometer](../../modules/33_cytometry/figures/Maecker2015_fig1.jpg)

**Figure 1. Why colours get mixed up.** Panel A shows the light of eight dyes. The horizontal axis is the wavelength in nanometres and the vertical axis is the brightness. Each dye has one [peak](../terms/peak.md) and a long tail to the right, and the tails run under the peaks of the next dyes. Panel B shows the signal of a mass cytometer, where the [labels](../terms/permutation-test.md) are metals and not dyes. Each metal gives a thin line of its own. The vertical axis is on a log scale.

**What to take from it:** a detector for one dye always catches some light from its neighbours. That is called **[spillover](../terms/spillover-and-compensation.md)**. It is a property of the dyes, so it cannot be avoided. It can be measured and subtracted.

*Source: Fig. 1 of Maecker and Harari (2015), J Immunother Cancer 3:44, [10.1186/s40425-015-0085-x](https://doi.org/10.1186/s40425-015-0085-x). CC BY.*

## Key equations

### 33a: From coloured light to counted cells

**Spillover is a set of linear equations.** Let $x_j$ be the true amount of dye $j$ on a cell. Detector $k$ sees its own dye and a share of every other dye:

$$y_k = \sum_j x_j\, S_{jk}, \qquad S_{jj} = 1 \tag{33.1}$$

$S_{jk}$ is the share of dye $j$ that lands in detector $k$. Written for all detectors at once this is $y = xS$. To get the true amounts back, multiply by the inverse matrix:

$$x = y\,S^{-1} \tag{33.2}$$

This step is called **compensation**.

**Finding S.** Take a tube that holds only dye $j$. In that tube every bit of light in detector $k$ is either spillover or [background](../terms/background.md). So $S_{jk}$ is the slope of the line that relates detector $k$ to detector $j$. There are two ways to get the slope.

* Difference of medians. Take the bright cells and the dark cells, and divide the difference in detector $k$ by the difference in detector $j$.
* Robust regression. Fit a line through all cells, and give less weight to cells that lie far away from it.

**Noise cannot be subtracted.** Light arrives as photons, and photons are counted. A count with mean $\lambda$ has a standard deviation of $\sqrt{\lambda}$. Suppose a share $s$ of a bright dye lands in the neighbour. Compensation removes the mean $s\lambda$, but the noise that came with it stays. The neighbour is left with a spread that grows with $\sqrt{\lambda}$. This is the **spreading error**.

**The scale.** Compensated values run from below zero to above one hundred thousand. A logarithm cannot take values below zero. The inverse hyperbolic sine can:

$$\mathrm{arcsinh}\!\left(\frac{x}{c}\right) = \ln\!\left(\frac{x}{c} + \sqrt{\frac{x^2}{c^2} + 1}\right) \tag{33.3}$$

For $x$ much smaller than the **[cofactor](../terms/arcsinh-and-cofactor.md)** $c$ it is close to $x/c$, a straight line. For $x$ much larger than $c$ it is close to $\ln(2x/c)$, a logarithm. The cofactor decides where one turns into the other.

![Robust regression for spillover](../../modules/33_cytometry/figures/Roca2021_fig2.jpg)

**Figure 3. Spillover is a slope.** Each row is one pair of detectors. The dye's own detector is on the vertical axis and the neighbour on the horizontal axis. Blue points are the cells as measured and black points the same cells after compensation. The left half uses medians, the right half robust regression. Within each half, the first column has the display scale of a cytometer and the second a plain linear scale. The small number in each panel is the slope that is left after compensation, which should be zero.

**What to take from it:** on the display scale the blue cloud looks bent. On the linear scale it is a straight line, as the equations say. In all four rows the leftover slope is smaller with regression, for example 0.000098 against 0.0051 in the last row.

*Source: Fig. 2 of Roca et al. (2021), Nature Communications 12:2890, [10.1038/s41467-021-23126-8](https://doi.org/10.1038/s41467-021-23126-8). CC BY.*

### 33b: Groups of cells without gates

**A [self-organising map](../terms/self-organising-map.md)** is a net thrown over the data. It has $10 \times 10$ nodes. Each node $j$ has a fixed place in the net and a movable position $w_j$ among the cells, with one number per marker. Take one cell $x$ and find the nearest node, the winner:

$$b = \arg\min_j \lVert x - w_j \rVert \tag{33.4}$$

Then pull the winner and its neighbours in the net a little towards the cell:

$$w_j \leftarrow w_j + \alpha\,(x - w_j) \qquad \text{for all } j \text{ within distance } r \text{ of } b \text{ in the net} \tag{33.5}$$

Repeat this for all cells, ten times over. The step $\alpha$ shrinks from 0.05 to 0.01 and the radius $r$ shrinks to zero. At first whole regions of the net move together. At the end each node settles at the centre of its own cells.

**Why a net and not just centres?** Neighbours in the net are pulled together, so they end up with similar cells. No node is left behind in an empty place.

**From 100 nodes to a few [clusters](../terms/clustering.md).** The nodes are grouped by hierarchical clustering. To make this stable it is done 100 times, each time with 90 per cent of the nodes. For every pair of nodes one counts how often they fell into the same group. This table of agreement is clustered once more, which gives the final groups. The method is called **[consensus](../terms/consensus-genome.md) clustering**. FlowSOM calls the result metaclusters. We simply say clusters.

**Is a cluster the same as a gate?** Compare cluster $c$ with gate $g$:

$$P = \frac{\text{cells in both}}{\text{gated cells in the cluster}}, \qquad R = \frac{\text{cells in both}}{\text{cells in the gate}}, \qquad F_1 = \frac{2PR}{P + R} \tag{33.6}$$

$P$ is the [precision](../terms/precision-and-recall.md) and $R$ the recall. $F_1$ is high only if both are high. Each gate gets one cluster of its own, chosen so that the sum of all $F_1$ is as large as possible. The **mean [F1](../terms/f1-score.md)** is the average over the 14 gates. A gate with 304 cells counts as much as one with 26,366.

**A second score.** The [adjusted Rand index](../terms/adjusted-rand-index.md) looks at pairs of cells. Are two cells that share a gate also in one cluster? It is 1 for perfect agreement and about 0 for chance. Here large populations dominate.

![FlowSOM as a tree, and its performance](../../modules/33_cytometry/figures/Couckuyt2024_fig1.jpg)

**Figure 3. What FlowSOM gives back.** Panel A shows the nodes as circles. Larger circles hold more cells. The wedges inside show the level of each marker, with the key at the top right. The coloured rings show which nodes were joined to one cluster, and the lines connect similar nodes. Panels B and C compare the time and memory of the programs in Python and R. Panel D shows the F1 score on six data sets for both programs, ten runs each.

**What to take from it:** look at `Levine_32dim` in panel D. That is the data set of this lesson. The points sit near 0.7 and differ from run to run although nothing changed except the random start.

*Source: Fig. 1 of Couckuyt et al. (2024), Bioinformatics 40:btae179, [10.1093/bioinformatics/btae179](https://doi.org/10.1093/bioinformatics/btae179). CC BY.*

### 33c: Which cells respond

**What is one observation?** Take $n$ people and $m$ cells from each. People differ from each other with variance $\sigma_b^2$, and cells within one person with variance $\sigma_w^2$. The variance of the group mean is

$$\frac{\sigma_b^2}{n} + \frac{\sigma_w^2}{n\,m} \tag{33.7}$$

More cells make only the second part small. The first part stays, however many cells you measure. A test on single cells uses $\sigma^2/(nm)$ and forgets the first part. Its p values are then far too small. The mistake is called **[pseudoreplication](../terms/pseudoreplication.md)**.

**One number per person.** The remedy is simple. For each person, condition, cell type and state marker take the **median** over the cells. That leaves 16 numbers per comparison, however many cells there were.

**Pairs.** Each person was measured twice. For person $i$ in condition $c$ the model is

$$y_{ic} = \text{person}_i + \beta \cdot \text{stimulated}_c + \varepsilon_{ic} \tag{33.8}$$

Each person has a level of their own, and $\beta$ is the change that all share. Differences between people drop out.

**Borrowing strength.** Eight pairs give an uncertain variance $s^2$ for each comparison. limma pulls it towards a value $s_0^2$ that is learned from all 112 comparisons:

$$\tilde s^2 = \frac{d_0 s_0^2 + d\, s^2}{d_0 + d} \tag{33.9}$$

Here $d$ is the number of degrees of freedom of the comparison, and $d_0$ says how much the common value counts. Lesson 14 explains this in detail. Then the p values are corrected for 112 tests by the method of [Benjamini](../terms/benjamini-hochberg.md) and Hochberg. The result is $q$, and we call $q < 0.05$ a finding.

![The diffcyt scheme](../../modules/33_cytometry/figures/Weber2019_fig1.jpg)

**Figure 2. From cells to a test, as in diffcyt.** Panel a shows one table per sample, with type markers on the left and state markers on the right. Panel b groups the cells by the type markers. Panel c makes two new tables with one column per sample: the number of cells per cluster, and the median of each state marker per cluster. Panel d lists the tests for the two tables. Panel e shows two results. In the right heatmap pS6 is high, in yellow, only in the stimulated samples and only in a few clusters. The black bars mark those that are truly B cells.

**What to take from it:** in panel c the cells are gone. From there on each sample is one column, and the test sees samples only.

*Source: Fig. 1 of Weber et al. (2019), Communications Biology 2:183, [10.1038/s42003-019-0415-5](https://doi.org/10.1038/s42003-019-0415-5). CC BY.*

## The steps, and where they come from

### 33a: From coloured light to counted cells

| step | what happens | source |
|---|---|---|
| 1 control tubes | one dye per tube, plus one tube without dye | Cossarizza *et al.* 2021 |
| 2 the spillover matrix | by medians, and by robust regression | Roca *et al.* 2021 |
| 3 compensation | solve a linear system for every cell | Roca *et al.* 2021 |
| 4 what is left | the spreading error, simulated and measured | Cossarizza *et al.* 2021 |
| 5 the scale | arcsinh, and how to pick the cofactor | den Braanker *et al.* 2021 |
| 6 the gates | read from the FlowJo file, applied with our own code | White *et al.* 2021 |
| 7 without compensation | the same gates on the raw values | this lesson |
| 8 the answer | cells per 10,000, with an interval | this lesson |

### 33b: Groups of cells without gates

| step | what happens | source |
|---|---|---|
| 1 read the cells | 32 markers and the labels of the manual gates | Levine *et al.* 2015, Weber and Robinson 2016 |
| 2 the scale | arcsinh with cofactor 5 | Bendall *et al.* 2011, Weber and Robinson 2016 |
| 3 the map | a self-organising map with 100 nodes | Van Gassen *et al.* 2015, Quintelier *et al.* 2021 |
| 4 the clusters and their score | consensus clustering of the 100 nodes, then F1 with one cluster per gate | Van Gassen *et al.* 2015, Weber and Robinson 2016 |
| 5 how many clusters | the score for 5 to 100 clusters | Weber and Robinson 2016 |
| 6 chance | ten starts from different random numbers | Weber and Robinson 2016 |
| 7 the names | learned on one person, tested on the other | this lesson |
| 8 cells in no gate | what they are, with DNA and time in the detector | this lesson |

### 33c: Which cells respond

| step | what happens | source |
|---|---|---|
| 1 read the cells | eight people, two conditions, eight published cell types | Bodenmiller *et al.* 2012, Nowicka *et al.* 2017 |
| 2 look at the samples | a map of the 16 samples | Nowicka *et al.* 2017 |
| 3 cells or people | a comparison in which nothing should be found | this lesson |
| 4 the test | medians per person, limma, paired | Weber *et al.* 2019 |
| 5 the known signals | 15 changes named in the paper | Weber *et al.* 2019 |
| 6 swapped labels | all 127 ways to swap | this lesson |
| 7 numbers of cells | a mixed model for proportions | Nowicka *et al.* 2017 |
| 8 a warning sign | the CD4 signal itself | this lesson |
| 9 our own clusters | FlowSOM and diffcyt | Weber *et al.* 2019, Crowell *et al.* 2020 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| CyTOF of blood of eight people, with and without BCR/FcR-XL stimulation | ExperimentHub EH2254 (HDCytoData) | open, see package |
| Control tubes with one dye each | CytoExploreRData 1.0.3 | GPL-2 |
| Three wells of an intracellular cytokine staining with FlowJo gates | FlowKit test data | BSD-3-Clause |
| CyTOF of bone marrow of two people with 14 manual gates | lmweber/benchmark-data-Levine-32-dim | open, see repository |

## Sources

- Bao EL, Cheng AN, Sankaran VG (2019). The genetics of human hematopoiesis and its disruption in disease. *EMBO molecular medicine* 11:e10316. [doi](https://doi.org/10.15252/emmm.201910316)
- Bendall SC, et al. (2011). Single-cell mass cytometry of differential immune and drug responses across a human hematopoietic continuum. *Science (New York, N.Y.)* 332:687-696. [doi](https://doi.org/10.1126/science.1198704)
- Bodenmiller B, et al. (2012). Multiplexed mass cytometry profiling of cellular states perturbed by small-molecule regulators. *Nature biotechnology* 30:858-867. [doi](https://doi.org/10.1038/nbt.2317)
- Cossarizza A, et al. (2021). Guidelines for the use of flow cytometry and cell sorting in immunological studies (third edition). *European journal of immunology* 51:2708-3145. [doi](https://doi.org/10.1002/eji.202170126)
- Couckuyt A, Rombaut B, Saeys Y, Van Gassen S (2024). Efficient cytometry analysis with FlowSOM in Python boosts interoperability with other single-cell tools. *Bioinformatics (Oxford, England)* 40:btae179. [doi](https://doi.org/10.1093/bioinformatics/btae179)
- Crowell HL, et al. (2020). An R-based [reproducible](../terms/reproducibility.md) and user-friendly preprocessing pipeline for CyTOF data. *F1000Research* 9:1263. [doi](https://doi.org/10.12688/f1000research.26073.2)
- den Braanker H, Bongenaar M, Lubberts E (2021). How to Prepare Spectral Flow Cytometry Datasets for High Dimensional Data Analysis: A Practical [Workflow](../terms/workflow.md). *Frontiers in immunology* 12:768113. [doi](https://doi.org/10.3389/fimmu.2021.768113)
- Lee JA, et al. (2008). MIFlowCyt: the minimum information about a Flow Cytometry Experiment. *Cytometry. Part A : the journal of the International Society for Analytical Cytology* 73:926-930. [doi](https://doi.org/10.1002/cyto.a.20623)
- Levine JH, et al. (2015). Data-Driven Phenotypic Dissection of AML Reveals Progenitor-like Cells that Correlate with Prognosis. *Cell* 162:184-197. [doi](https://doi.org/10.1016/j.cell.2015.05.047)
- Liu X, et al. (2019). A comparison framework and guideline of clustering methods for mass cytometry data. *Genome biology* 20:297. [doi](https://doi.org/10.1186/s13059-019-1917-7)
- Maecker HT, Harari A (2015). Immune monitoring technology primer: flow and mass cytometry. *Journal for immunotherapy of cancer* 3:44. [doi](https://doi.org/10.1186/s40425-015-0085-x)
- Nowicka M, et al. (2017). CyTOF workflow: differential discovery in high-throughput high-dimensional cytometry datasets. *F1000Research* 6:748. [doi](https://doi.org/10.12688/f1000research.11622.3)
- Profitós-Pelejà N, Santos JC, Marín-Niebla A, Roué G, Ribeiro ML (2022). Regulation of B-Cell Receptor Signaling and Its Therapeutic Relevance in Aggressive B-Cell Lymphomas. *Cancers* 14:860. [doi](https://doi.org/10.3390/cancers14040860)
- Quintelier K, et al. (2021). Analyzing high-dimensional cytometry data using FlowSOM. *Nature protocols* 16:3775-3801. [doi](https://doi.org/10.1038/s41596-021-00550-0)
- Roca CP, et al. (2021). AutoSpill is a principled framework that simplifies the analysis of multichromatic flow cytometry data. *Nature communications* 12:2890. [doi](https://doi.org/10.1038/s41467-021-23126-8)
- Van Gassen S, Gaudilliere B, Angst MS, Saeys Y, Aghaeepour N (2020). CytoNorm: A Normalization Algorithm for Cytometry Data. *Cytometry. Part A : the journal of the International Society for Analytical Cytology* 97:268-278. [doi](https://doi.org/10.1002/cyto.a.23904)
- Van Gassen S, et al. (2015). FlowSOM: Using self-organizing maps for visualization and interpretation of cytometry data. *Cytometry. Part A : the journal of the International Society for Analytical Cytology* 87:636-645. [doi](https://doi.org/10.1002/cyto.a.22625)
- Weber LM, Nowicka M, Soneson C, Robinson MD (2019). diffcyt: Differential discovery in high-dimensional cytometry via high-resolution clustering. *Communications biology* 2:183. [doi](https://doi.org/10.1038/s42003-019-0415-5)
- Weber LM, Robinson MD (2016). Comparison of clustering methods for high-dimensional single-cell flow and mass cytometry data. *Cytometry. Part A : the journal of the International Society for Analytical Cytology* 89:1084-1096. [doi](https://doi.org/10.1002/cyto.a.23030)
- White S, et al. (2021). FlowKit: A Python Toolkit for Integrated Manual and Automated Cytometry Analysis Workflows. *Frontiers in immunology* 12:768541. [doi](https://doi.org/10.3389/fimmu.2021.768541)
- Zhang T, Warden AR, Li Y, Ding X (2020). Progress and applications of mass cytometry in sketching immune landscapes. *Clinical and translational medicine* 10:e206. [doi](https://doi.org/10.1002/ctm2.206)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 34: Protein sequence and structure](topic-34-protein-sequence-and-structure.md) | Next: [Topic 37: CRISPR screens](topic-37-crispr-screens.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
