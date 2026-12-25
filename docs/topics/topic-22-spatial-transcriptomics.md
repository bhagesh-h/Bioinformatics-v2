# Topic 22: Spatial transcriptomics

**Notebook:** `22a` [Python](../../modules/22_spatial_transcriptomics/22a_genes_and_regions.ipynb), `22b` [Python](../../modules/22_spatial_transcriptomics/22b_cells_in_a_spot.ipynb), step 25 of 31 in the [reading order](../guide/reading-order.md).

## The question

- **22a, Spatial transcriptomics: genes and regions in a tissue.** We count RNA at thousands of places in a slice of brain. Which genes have a pattern? And can we find the regions of the tissue from the RNA alone?
- **22b, Which cells are in a spot? ([deconvolution](../terms/deconvolution.md)).** A Visium spot covers several cells. Their RNA is mixed. Can we say which [cell types](../terms/cell-type-annotation.md) are in each spot, with the help of single-cell data?

## The biology in one picture

![The six layers of the human cortex](../../modules/22_spatial_transcriptomics/figures/Wagstyl2020_fig1.jpg)

**Figure 1. The six layers in a human brain.** (A) to (C) Three cuts through one human brain, in three directions. The grey [background](../terms/background.md) is the stained tissue. The colours are the layers: I dark blue (outermost), II yellow, III orange, IV violet, V green, VI pink (innermost). The coloured lines show where the other cuts are. (D) The whole brain with the three cuts.

**What to take from it:** the layers follow every fold like a ribbon. Some are thick (III), some very thin (II, IV). In our slice we expect **bands**, and the thin bands will be hard to find.

*Source: Fig. 1 of Wagstyl et al. (2020), PLOS Biology 18:e3000678, [10.1371/journal.pbio.3000678](https://doi.org/10.1371/journal.pbio.3000678). CC BY.*

## Key equations

### 22a: Spatial transcriptomics: genes and regions in a tissue

**1. [Moran](../terms/moran-s-i.md)'s I.** Do [neighbours](../terms/neighbour-graph.md) have similar values? With value $x_i$ in spot $i$, mean $\bar x$, and $w_{ij} = 1$ if $i$ and $j$ are neighbours (else 0):

$$I = \frac{n}{\sum_{ij} w_{ij}} \cdot \frac{\sum_{ij} w_{ij}\,(x_i - \bar x)(x_j - \bar x)}{\sum_i (x_i - \bar x)^2} \tag{22.1}$$

*Example.* Four spots in a row with values 1, 1, 0, 0. The mean is 0.5, the differences are 0.5, 0.5, −0.5, −0.5. The three pairs of neighbours give 0.25, −0.25 and 0.25, each counted twice: 0.5. There are 6 entries in $w$, and the sum of squares is 1. So $I = \frac{4}{6} \cdot \frac{0.5}{1} = 0.33$. For 1, 0, 1, 0 all three pairs give −0.25, and $I = -1$. No pattern means $I = -1/(n-1)$, which is almost 0 for many spots.

**2. SpatialDE.** Here the values of a gene are one draw from a normal distribution whose covariance has two parts: $\Sigma = \sigma_s^2 K + \sigma_e^2 \mathbf{1}$, with $K_{ij} = \exp(-d_{ij}^2 / 2l^2)$. The first part makes near spots similar, the second is noise. The share $\sigma_s^2/(\sigma_s^2 + \sigma_e^2)$ says how spatial the gene is, and $l$ says how large the pattern is.

**3. A vote of the neighbours** (Potts model, used by BayesSpace). For spot $i$ and region $k$, add how well the genes fit and how many neighbours are already in $k$:

$$\log P(z_i = k) = \log N(y_i \mid \mu_k, \Sigma) + 2\gamma \cdot \frac{\text{neighbours in } k}{\text{all neighbours}} + \text{constant} \tag{22.2}$$

*Example.* By its genes a spot fits region B better than A: −10 against −12. But five of its six neighbours are in A. With $\gamma = 3$: A gets $-12 + 6 \cdot 5/6 = -7$, B gets $-10 + 6 \cdot 1/6 = -9$. Now A wins, with probability $1/(1 + e^{-2}) = 0.88$.

**4. Adjusted Rand [index](../terms/index-hopping-and-barcodes.md) (ARI).** Take all pairs of spots. Count the pairs on which two drawings agree ("together" in both, or "apart" in both), and correct for chance. Two equal drawings give 1. Random [labels](../terms/permutation-test.md) give about 0. The names of the [clusters](../terms/clustering.md) do not matter.

### 22b: Which cells are in a spot? (deconvolution)

**1. A spot is a sum.** Let $\mu_{kj}$ be the share of gene $j$ in the RNA of cell type $k$. In a spot with $N$ molecules, of which type $k$ gives the share $\beta_k$, we expect $N \sum_k \beta_k \mu_{kj}$ molecules of gene $j$.

*Example.* Two types, two genes. Type A: 80 % gene 1, 20 % gene 2. Type B: 10 % and 90 %. A spot has 45 % gene 1. Then $0.8\beta + 0.1(1 - \beta) = 0.45$, so $\beta = 0.5$. Half of the RNA is from A.

**2. Least squares.** Find $\beta_k \ge 0$ with the smallest squared difference between expected and seen. Genes with high counts vary more, so each gene is divided by the square root of its mean.

**3. [Poisson](../terms/poisson-distribution.md) model.** Counts scatter around the expected value: $Y_j \sim \mathrm{Poisson}(N \sum_k \beta_k \mu_{kj})$. We look for the $\beta$ that makes the seen counts most likely. A simple rule, repeated many times, finds it: $\beta_k \leftarrow \beta_k \sum_j \frac{Y_j}{N \sum_l \beta_l \mu_{lj}}\, \mu_{kj}$.

**4. Technology.** RCTD (Cable 2022) adds a factor for each gene: $\log \lambda_j = \log \sum_k \beta_k \mu_{kj} + \gamma_j$. The $\gamma_j$ says that this gene is caught better or worse on the slide than in the reference.

**5. RNA is not cells.** Types with much RNA look too frequent. With $m_k$ molecules per cell, the share of cells is $\frac{\beta_k / m_k}{\sum_l \beta_l / m_l}$. *Example (our reference):* excitatory neurons have 1412 molecules, oligodendrocytes 558. If each gives half of the RNA, then only $\frac{0.5/1412}{0.5/1412 + 0.5/558} = 28$ % of the cells are neurons.

## The steps, and where they come from

### 22a: Spatial transcriptomics: genes and regions in a tissue

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Neighbours | spots that touch | the grid is known | one ring or more | Palla 2022 |
| Genes with a pattern | Moran's I | simple, fast, no model of the shape | normalise first | Moran 1950†, Palla 2022 |
| Same, with a model | SpatialDE | says how much of the variation is spatial, and on which scale | not run here | Svensson 2018 |
| Regions | clusters with a vote of the neighbours | tissue regions are connected | genes, strength of the vote | Zhao 2021 (BayesSpace) |
| Compare with the drawing | adjusted Rand index | 0 means chance, 1 means equal | | Maynard 2021 |

![Who is a neighbour?](../../modules/22_spatial_transcriptomics/figures/Palla2022_fig2.jpg)

**Figure 2. Neighbours, and what they are good for.** (a) Five ways to say who is next to whom. Visium is the second one: spots in a honeycomb, six neighbours each. The three on the right are for cells at free positions. (b) and (e) Which cell types are often neighbours (red) or rarely (blue). (c), (d), (f), (h) Data from four other methods, coloured by cell type or part of the cell. (g), (i), (j) How the neighbourhood changes with distance. (k) Three genes with a strong pattern, found with Moran's I.

**What to take from it:** every spatial method starts with a **list of neighbours**. If the list is wrong, all that follows is wrong.

*Source: Fig. 2 of Palla et al. (2022), Nature Methods 19:171, [10.1038/s41592-021-01358-2](https://doi.org/10.1038/s41592-021-01358-2). CC BY.*

### 22b: Which cells are in a spot? (deconvolution)

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Reference | nuclei with known types | same region of the brain | all types must be there | Lake 2018 |
| Solve the mixture | least squares; Poisson model, both programmed here | the core of most methods | which genes | Cable 2022 |
| Real work, R | RCTD | Poisson model, corrects each gene for the technology | one or many cells per spot | Cable 2022 |
| Real work, Python | cell2location | estimates **numbers** of cells | cells per spot, given by you | Kleshchevnikov 2022 |
| Which method? | comparison of 18 | 50 data sets | | Li 2023 |

![Which method for which data?](../../modules/22_spatial_transcriptomics/figures/Li2023spatial_fig4.jpg)

**Figure 2. A guide to choose a method.** Start on the left. Is there single-cell data from the same tissue? If not, only three methods work. If yes: many spots or few? Do you need speed? Do you have many cell types? At each end stand three methods. The coloured boxes show how good they were: grey overall, red accuracy, blue robustness, green ease of use. Darker is better.

**What to take from it:** there is no single winner. Cell2location, Tangram and CARD appear most often.

*Source: Fig. 4 of Li et al. (2023), Nature Communications 14:1548, [10.1038/s41467-023-37168-7](https://doi.org/10.1038/s41467-023-37168-7). CC BY.*

## Diagnostics

### 22a: Spatial transcriptomics: genes and regions in a tissue

- [ ] I drew the number of molecules, the genes and the mitochondrial share on the tissue.
- [ ] The positions fit the photo (no slice is turned or mirrored).
- [ ] Neighbours are those of the grid: six for Visium.
- [ ] I shuffled the spots once, and almost no gene was left.
- [ ] I compared regions with and without position.
- [ ] I ran the clustering with several starts and several numbers of regions.
- [ ] I checked each region with genes that are known for this tissue, and with the photo.

### 22b: Which cells are in a spot? (deconvolution)

- [ ] The reference is from the same tissue, and has all types I expect.
- [ ] Each type has enough cells. (Here 96 were not enough.)
- [ ] I tested with artificial spots, and I know this is the best case.
- [ ] I used a method that corrects for the technology.
- [ ] I kept some [marker genes](../terms/marker-gene.md) out and compared them with the estimates.
- [ ] The result fits what I see in the photo.
- [ ] I show only the types that passed.

## What goes wrong

### 22a: Spatial transcriptomics: genes and regions in a tissue

* **Removing spots with few molecules without drawing them.** You may remove a layer.
* **Moran's I on raw counts.** You find the number of molecules, not the gene.
* **A tiny [p-value](../terms/p-value.md) taken for a strong pattern.** With 3600 spots, $I = 0.02$ is significant. Look at $I$ itself.
* **"Spatial gene" taken for "layer gene".** Vessels and immune cells make patterns too.
* **Too much smoothing.** It removes thin layers first.
* **One run, one number.** Use several starts.
* **Choosing the settings with the ARI.** You have no drawing for your own tissue.

### 22b: Which cells are in a spot? (deconvolution)

* **A type missing in the reference.** Another type takes its place.
* **Share of RNA [read](../terms/read.md) as share of cells.**
* **Nuclei as reference for whole cells** without a correction. Use a tool that has a factor for each gene (RCTD, cell2location).
* **Only one set of genes.** Compare two. If the amounts change much, do not report amounts.
* **Too fine types.**
* **A test only with artificial spots from the same reference.**

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Visium section of human prefrontal cortex with hand-drawn layers | spatialLIBD 151673 | open, see source |
| Counts of 10,319 nuclei from human frontal cortex with cell types | GEO GSE97930 | open, see source |

## Sources

- Cable DM, et al. (2022). Robust decomposition of cell type mixtures in spatial transcriptomics. *Nature biotechnology* 40:517-526. [doi](https://doi.org/10.1038/s41587-021-00830-w)
- Chen KH, Boettiger AN, Moffitt JR, Wang S, Zhuang X (2015). RNA imaging. Spatially resolved, highly multiplexed RNA profiling in single cells. *Science (New York, N.Y.)* 348:aaa6090. [doi](https://doi.org/10.1126/science.aaa6090)
- Kleshchevnikov V, et al. (2022). Cell2location maps fine-grained cell types in spatial transcriptomics. *Nature biotechnology* 40:661-671. [doi](https://doi.org/10.1038/s41587-021-01139-4)
- Lake BB, et al. (2018). Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain. *Nature biotechnology* 36:70-80. [doi](https://doi.org/10.1038/nbt.4038)
- Li H, et al. (2023). A comprehensive benchmarking with practical guidelines for cellular deconvolution of spatial transcriptomics. *Nature communications* 14:1548. [doi](https://doi.org/10.1038/s41467-023-37168-7)
- Maynard KR, et al. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. *Nature neuroscience* 24:425-436. [doi](https://doi.org/10.1038/s41593-020-00787-0)
- MORAN PA (1950). Notes on continuous stochastic phenomena. *Biometrika* 37:17-23. [doi](https://doi.org/10.1093/biomet/37.1-2.17)
- Moses L, Pachter L (2022). Museum of spatial transcriptomics. *Nature methods* 19:534-546. [doi](https://doi.org/10.1038/s41592-022-01409-2)
- Palla G, et al. (2022). Squidpy: a scalable framework for spatial omics analysis. *Nature methods* 19:171-178. [doi](https://doi.org/10.1038/s41592-021-01358-2)
- Rao A, Barkley D, França GS, Yanai I (2021). Exploring tissue architecture using spatial transcriptomics. *Nature* 596:211-220. [doi](https://doi.org/10.1038/s41586-021-03634-9)
- Ståhl PL, et al. (2016). Visualization and analysis of gene expression in tissue sections by spatial transcriptomics. *Science (New York, N.Y.)* 353:78-82. [doi](https://doi.org/10.1126/science.aaf2403)
- Svensson V, Teichmann SA, Stegle O (2018). SpatialDE: identification of spatially variable genes. *Nature methods* 15:343-346. [doi](https://doi.org/10.1038/nmeth.4636)
- Wagstyl K, et al. (2020). BigBrain 3D atlas of cortical layers: Cortical and laminar thickness gradients diverge in sensory and motor cortices. *PLoS biology* 18:e3000678. [doi](https://doi.org/10.1371/journal.pbio.3000678)
- Zhao E, et al. (2021). Spatial transcriptomics at subspot resolution with BayesSpace. *Nature biotechnology* 39:1375-1384. [doi](https://doi.org/10.1038/s41587-021-00935-2)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 21: Single-cell multimodal data](topic-21-single-cell-multimodal-data.md) | Next: [Topic 24: ChIP-seq, CUT&RUN and CUT&Tag](topic-24-chip-seq-cutandrun-and-cutandtag.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
