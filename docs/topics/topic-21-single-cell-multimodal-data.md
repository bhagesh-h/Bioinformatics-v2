# Topic 21: Single-cell multimodal data

**Notebook:** `21a` [Python](../../modules/21_single_cell_multimodal/21a_rna_and_protein.ipynb), `21b` [Python](../../modules/21_single_cell_multimodal/21b_rna_and_chromatin.ipynb), step 26 of 43 in the [reading order](../guide/reading-order.md).

## The question

- **21a, RNA and protein in the same cell (CITE-seq).** We count RNA and surface protein in the same cell. What does the protein tell us that the RNA does not? And how do we put the two together?
- **21b, RNA and open [chromatin](../terms/chromatin.md) in the same cell (multiome).** We measure RNA and open chromatin in the same cell. Do they tell the same story? Which stretch of DNA controls which gene? And what if the two were measured in **different** cells?

## The biology in one picture

![Where the noise of CITE-seq comes from](../../modules/21_single_cell_multimodal/figures/Mule2022_fig1.jpg)

**Figure 1. How protein is measured, and where the noise comes from.** (a) Column 1: cells are stained, washed, and put into droplets. The authors also added cells that were **never stained** (red). Column 2: inside a droplet there are two kinds of unwanted antibody. Some float freely in the liquid (red), some stick to the cell without their target (yellow). Columns 3 and 4: how the authors test the two sources. (b) Each point is a protein. The unstained cells (up) carry the same amounts as the empty droplets (right), correlation 0.99. (c) Protein in three [cell types](../terms/cell-type-annotation.md): stained cells grey, unstained cells red. (d) In each cell, the proteins fall into a low group (blue) and a high group (red). (e) Two groups describe most cells best. (f) to (h) The low group of a cell and its isotype controls go up and down together.

**What to take from it:** an unstained cell shows protein counts, although it has no antibody of its own. These counts come from the **liquid**. An empty droplet contains the same liquid, so **empty droplets measure the [background](../terms/background.md)**. We should not throw them away.

*Source: Fig. 1 of Mulè, Martins and Tsang (2022), Nature Communications 13:2099, [10.1038/s41467-022-29356-8](https://doi.org/10.1038/s41467-022-29356-8). CC BY.*

## Key equations

### 21a: RNA and protein in the same cell (CITE-seq)

**1. CLR** (centred log ratio). Compare each protein with the typical protein of the same cell. For counts $x_1 \dots x_p$ of one cell, with the typical value $g$:

$$g = \exp\Big(\frac{1}{p}\sum_i \ln(1+x_i)\Big), \qquad \mathrm{clr}_i = \ln\Big(1 + \frac{x_i}{g}\Big) \tag{21.1}$$

*Example.* Three proteins with 0, 7 and 63 molecules. The logarithms are 0, 2.08 and 4.16, their mean is 2.08, so $g = 8$. The CLR values are 0, $\ln(1.875) = 0.63$ and $\ln(8.875) = 2.18$. CLR knows nothing about the background: the 7 molecules could be pure noise.

**2. dsb, step I.** Compare each protein with the same protein in empty droplets. With mean $\mu_i$ and standard deviation $\sigma_i$ of $\ln(x+10)$ in the empty droplets:

$$z_i = \frac{\ln(x_i + 10) - \mu_i}{\sigma_i} \tag{21.2}$$

*Example (from our data).* For CD3, $\mu = 2.61$ and $\sigma = 0.21$. A T cell with 612 molecules gets $(\ln 622 - 2.61)/0.21 \approx 18$. A cell with 11 molecules gets $(\ln 21 - 2.61)/0.21 \approx 2$. So 18 means "18 standard deviations above the liquid".

**3. dsb, step II.** Some cells are high in everything, for example because their droplet caught tags better. Two things show this: the isotype controls, and the mean of the proteins the cell does **not** have (the low group of Figure 1d). dsb puts them together into one number per cell, $t$ (the first [principal component](../terms/principal-component-analysis.md)), fits a line $z_i = a_i + b_i t$ for each protein and keeps what $t$ cannot explain:

$$\mathrm{dsb}_i = z_i - b_i\, t \tag{21.3}$$

**4. Why RNA is often zero.** If a cell shows on average $m$ molecules of a gene, the chance to see none is $e^{-m}$ ([Poisson](../terms/poisson-distribution.md)). *Example:* our CD4 T cells show 0.47 molecules of `CD4` RNA on average. $e^{-0.47} = 0.63$. So about 63 % of true CD4 T cells should show no `CD4` RNA at all. We measure 65 % (step 4).

**5. Weighted [nearest neighbours](../terms/neighbour-graph.md).** For one cell, let $\hat r_{R}$ be its RNA predicted from its RNA neighbours, and $\hat r_{P}$ its RNA predicted from its protein neighbours. Turn the error $d$ into a similarity with $\theta(d) = \exp\big(-(d - d_1)/(\sigma - d_1)\big)$. Here $d_1$ is the distance to the nearest neighbour and $\sigma$ a width for this cell. Then

$$s_{R} = \frac{\theta(r, \hat r_{R})}{\theta(r, \hat r_{P}) + \varepsilon}, \qquad s_{P} \text{ in the same way for protein}, \qquad w_{P} = \frac{e^{s_P}}{e^{s_R} + e^{s_P}} \tag{21.4}$$

*Example.* RNA is predicted equally well by both kinds of neighbours: $s_R = 1$. Protein is predicted twice as well by protein neighbours: $s_P = 2$. Then $w_P = e^2/(e^1 + e^2) = 0.73$. The new similarity of two cells is $w_R\,\theta_R + w_P\,\theta_P$. The 20 most similar cells are the joint neighbours.

**6. How good is a prediction?** $R^2 = 1 - \sum (y - \hat y)^2 / \sum (y - \bar y)^2$. It is 1 for a perfect prediction, and 0 if the prediction is no better than the mean.

### 21b: RNA and open chromatin in the same cell (multiome)

**1. TF-IDF.** The idea comes from searching texts: a word that is in every text says little. Let $c_{ij}$ be the count of [peak](../terms/peak.md) $j$ in cell $i$, and $N$ the number of cells.

$$\mathrm{TF}_{ij} = \frac{c_{ij}}{\sum_j c_{ij}}, \qquad \mathrm{IDF}_j = \frac{N}{\sum_i c_{ij}}, \qquad t_{ij} = \ln\big(1 + 10^4 \cdot \mathrm{TF}_{ij}\,\mathrm{IDF}_j\big) \tag{21.5}$$

*Example.* A cell has 20,000 cuts, 2 of them in a peak: TF = 0.0001. The peak has 500 cuts in all 2500 cells: IDF = 5. Then $t = \ln(1 + 10^4 \cdot 0.0001 \cdot 5) = \ln 6 = 1.79$. For a common peak with 5000 cuts, IDF = 0.5 and $t = \ln 1.5 = 0.41$.

**2. LSI.** The table of $t_{ij}$ is split into components with the singular value decomposition, $T \approx U \Sigma V^{\top}$. This is like PCA, but the mean is not subtracted, so the zeros stay zeros and the table fits in memory. The price: the first component describes the mean, that is mostly **how much we sequenced each cell**.

**3. Matching with CCA** (canonical correlation analysis). Let $A$ be the scaled RNA of the same genes in some cells, and $B$ the scaled gene activity in other cells. The SVD of $A B^{\top}$ (cells times cells) finds directions that both tables share. In this common space we can measure [distances between](../terms/distance-matrix.md) an RNA cell and a chromatin cell.

**4. Links against background.** Let $r$ be the correlation between a gene and a nearby peak. Take many peaks on **other** chromosomes that are open in about as many cells. Their correlations with the gene have mean $\mu$ and standard deviation $\sigma$:

$$z = \frac{r - \mu}{\sigma} \tag{21.6}$$

*Example.* $r = 0.40$ looks strong. But if background peaks have $\mu = 0.15$ and $\sigma = 0.20$, then $z = 1.25$, and the one-sided $p$ is 0.11. This is not convincing.

**5. Variance explained in MOFA.** For view $m$ with data $Y^m$, weights $w$ and factor $z_k$: $R^2_{m,k} = 1 - \sum (Y^m - z_k w_k^{m\top})^2 / \sum (Y^m)^2$.

## The steps, and where they come from

### 21a: RNA and protein in the same cell (CITE-seq)

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Find empty droplets | histogram of protein per droplet | the raw file of Cell Ranger has them all | the lower and upper limit | Mulè 2022 |
| Remove the background | dsb, programmed here | uses empty droplets and isotypes | the isotype controls must be in the panel | Mulè 2022 |
| Simple alternative | CLR | needs only the cells | across proteins or across cells | Stoeckius 2017 |
| Neighbours from both | WNN, programmed here | weighs RNA and protein **for each cell** | number of components and neighbours | Hao 2021 |
| One model for all | totalVI | background, batches and tests in one model | needs training, best with a graphics card; not run here | Gayoso 2021 |
| Quality control | separately for RNA and protein | a cell can be good in one and bad in the other | | Heumos 2023 |

![The idea of weighted nearest neighbours](../../modules/21_single_cell_multimodal/figures/Hao2021_fig1.jpg)

**Figure 2. How WNN decides which measurement to trust.** Take one CD8 T cell (blue dot). (A) Its nearest cells by RNA (red) are spread over CD8 and CD4 T cells. (B) Its nearest cells by protein are all CD8 T cells. (C) Predict the cell from the average of its RNA neighbours: RNA fits (left), but the proteins CD4 and CD8 do not (right). (D) Predict it from its protein neighbours: both fit. So for this cell protein is the better guide. (E) The map made with both. (F) The mean weight per cell type: red is high. T cells rely on protein. Dendritic cells (cDC), mouse cells and red blood cell precursors rely on RNA, because the panel had no antibody for them.

**What to take from it:** the question to each cell is "whose neighbours describe you better?". The answer is a weight between 0 and 1, and it can differ from cell to cell.

*Source: Fig. 1 of Hao et al. (2021), Cell 184:3573, [10.1016/j.cell.2021.04.048](https://doi.org/10.1016/j.cell.2021.04.048). CC BY.*

### 21b: RNA and open chromatin in the same cell (multiome)

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Weigh the peaks | TF-IDF | rare peaks say more than common ones | the form of the logarithm | Stuart 2021 |
| Few numbers per cell | SVD (together: LSI) | works on tables with mostly zeros | **leave out component 1** | Stuart 2021 |
| Joint neighbours | WNN | a weight for each cell | components, neighbours | Hao 2021 |
| Peaks to genes | gene activity (gene score) | gives chromatin and RNA the same names | which peaks count for a gene | Granja 2021 |
| Match cells without pairs | CCA on gene activity | the way used in Seurat and by Granja *et al.* | the genes | Granja 2021 |
| Peak to gene links | correlation against background peaks | takes chance into account | distance, number of background peaks | Stuart 2021 |
| Joint factors | MOFA+ | says what is shared and what is not | number of factors | Argelaguet 2020 |

Heumos *et al.* (2023) give this advice: there is no best method to join the two, so **analyse each one alone first**. Then you can judge the joint result.

![Gene scores from open chromatin](../../modules/21_single_cell_multimodal/figures/Granja2021_fig2.jpg)

**Figure 2. How well can open chromatin stand in for RNA?** (a) Maps of blood and bone marrow cells made from open chromatin. (b) 56 ways to compute a gene score (rows), each tested four times on two data sets. Yellow is best, blue is worst. (c) The best one, number 42. The gene and 5 kb before it count fully. Further away a peak counts less and less, and at the next gene the counting stops (red area). (d) For five genes: gene score (left) next to RNA (right). (e) and (f) RNA and gene scores of 1000 genes side by side.

**What to take from it:** the score only from the [promoter](../terms/promoter.md) is not at the top of the list. **Peaks in and around the gene help.** And a peak loses value with distance.

*Source: Fig. 2 of Granja et al. (2021), Nature Genetics 53:403, [10.1038/s41588-021-00790-6](https://doi.org/10.1038/s41588-021-00790-6). CC BY.*

![The model of MOFA](../../modules/21_single_cell_multimodal/figures/Argelaguet2020_fig1.jpg)

**Figure 3. MOFA looks for common causes.** (a) Left: the data. Each row of blocks is one kind of measurement ("view"), each column one group of cells. The model writes all of them as weights (W) times factors (Z). A cell has **one** value per factor, for all views. (b) What you get: how much each factor explains in each view (purple), which features carry it, and which cells have it.

**What to take from it:** PCA for two tables at once. If a factor explains something in **both** tables, RNA and chromatin change together. If it explains only one, it is special to that one. It can also be noise of that one.

*Source: Fig. 1 of Argelaguet et al. (2020), Genome Biology 21:111, [10.1186/s13059-020-02015-1](https://doi.org/10.1186/s13059-020-02015-1). CC BY.*

## Diagnostics

### 21a: RNA and protein in the same cell (CITE-seq)

- [ ] I have the raw matrix with all droplets.
- [ ] I did quality control for RNA and for protein separately.
- [ ] The background droplets are a clear hill, and no called cells are among them.
- [ ] The isotype controls are near zero after correction, in all cell types.
- [ ] I looked at the histogram of every protein before I set a cutoff.
- [ ] I compared the proteins with cell types from RNA.
- [ ] I looked at RNA, protein and joint [clusters](../terms/clustering.md), not only at the joint ones.

### 21b: RNA and open chromatin in the same cell (multiome)

- [ ] Quality control for RNA and chromatin separately, then the cells that [pass](../terms/circular-consensus.md) both. (For chromatin also look at the [enrichment](../terms/enrichment.md) at gene starts and at the fragment lengths, module 25.)
- [ ] I looked at the correlation of **every** component with depth.
- [ ] I analysed RNA alone and chromatin alone before I joined them.
- [ ] I know if my cells are paired. If not, I speak only about cell types.
- [ ] Links are tested against background peaks, and I checked how many links I get on other chromosomes.
- [ ] I repeated the joint analysis with shuffled cells.

## What goes wrong

### 21a: RNA and protein in the same cell (CITE-seq)

* **Throwing the raw file away.** Without empty droplets you cannot measure the background.
* **No isotype controls in the panel.** Then the noise per cell is harder to estimate. Order them with the panel.
* **A hill taken for signal.** CLR and log counts draw a hill for every antibody, also for one without a target.
* **One cutoff without looking.** Check the histogram of each protein, and the raw counts of rare ones.
* **Calling CD4 T cells by `CD4` RNA.** Most of them show none.
* **Checking a joint analysis with the proteins that went into it.** Leave them out once, or hide them.
* **Joining at any price.** A weak second measurement can make the neighbours worse, also with automatic weights (exercise 4).

### 21b: RNA and open chromatin in the same cell (multiome)

* **Keeping LSI component 1.** It is the sequencing depth.
* **Reading 2 as two open copies.** It is one piece of DNA with two ends.
* **"Open" taken as "active".** Gene activity follows RNA, but not closely.
* **Trusting single matches after unpaired integration.** Types yes, cells no.
* **Links from a plain correlation test.** More than half of all peaks in the genome pass.
* **Links called "[enhancers](../terms/enhancer.md)".** They are candidates.
* **Naming a factor without looking at depth.**

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| RNA and 32 surface proteins in the same blood cells | 10x Genomics 5k_pbmc_protein_v3 | CC BY 4.0 (10x) |
| RNA and open chromatin in the same blood cell nuclei, 2711 cells | 10x Genomics pbmc_granulocyte_sorted_3k (Cell Ranger ARC 2.0.0) | CC BY 4.0 (10x) |

## Sources

- Argelaguet R, et al. (2020). MOFA+: a statistical framework for comprehensive integration of multi-modal single-cell data. *Genome biology* 21:111. [doi](https://doi.org/10.1186/s13059-020-02015-1)
- Bredikhin D, Kats I, Stegle O (2022). MUON: multimodal omics analysis framework. *Genome biology* 23:42. [doi](https://doi.org/10.1186/s13059-021-02577-8)
- Chen H, et al. (2019). Assessment of computational methods for the analysis of single-cell [ATAC-seq](../terms/atac-seq.md) data. *Genome biology* 20:241. [doi](https://doi.org/10.1186/s13059-019-1854-5)
- Cossarizza A, et al. (2021). Guidelines for the use of [flow cytometry](../terms/flow-and-mass-cytometry.md) and cell sorting in immunological studies (third edition). *European journal of immunology* 51:2708-3145. [doi](https://doi.org/10.1002/eji.202170126)
- Gayoso A, et al. (2021). Joint probabilistic modeling of single-cell multi-omic data with totalVI. *Nature methods* 18:272-282. [doi](https://doi.org/10.1038/s41592-020-01050-x)
- Granja JM, et al. (2021). ArchR is a scalable software package for integrative single-cell chromatin accessibility analysis. *Nature genetics* 53:403-411. [doi](https://doi.org/10.1038/s41588-021-00790-6)
- Hao Y, et al. (2021). Integrated analysis of multimodal single-cell data. *Cell* 184:3573-3587.e29. [doi](https://doi.org/10.1016/j.cell.2021.04.048)
- Heumos L, et al. (2023). Best practices for single-cell analysis across modalities. *Nature reviews. Genetics* 24:550-572. [doi](https://doi.org/10.1038/s41576-023-00586-w)
- Mulè MP, Martins AJ, Tsang JS (2022). Normalizing and denoising protein expression data from droplet-based single cell profiling. *Nature communications* 13:2099. [doi](https://doi.org/10.1038/s41467-022-29356-8)
- Stoeckius M, et al. (2017). Simultaneous epitope and transcriptome measurement in single cells. *Nature methods* 14:865-868. [doi](https://doi.org/10.1038/nmeth.4380)
- Stuart T, Srivastava A, Madad S, Lareau CA, Satija R (2021). Single-cell chromatin state analysis with Signac. *Nature methods* 18:1333-1341. [doi](https://doi.org/10.1038/s41592-021-01282-5)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 20: Trajectories and RNA velocity](topic-20-trajectories-and-rna-velocity.md) | Next: [Topic 22: Spatial transcriptomics](topic-22-spatial-transcriptomics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
