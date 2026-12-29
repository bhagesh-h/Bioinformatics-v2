# Topic 36: Networks and multi-omics

**Notebook:** `36a` [R](../../modules/36_networks_and_multiomics/36a_genes_that_move_together.Rmd), `36b` [R](../../modules/36_networks_and_multiomics/36b_four_views_one_patient.Rmd), `36c` [R](../../modules/36_networks_and_multiomics/36c_which_gene_drives_which.Rmd), step 39 of 42 in the [reading order](../guide/reading-order.md).

## The question

- **36a, Genes that move together.** Measure 23,388 probes in the livers of 134 mice. Some genes rise and fall together from mouse to mouse. Can those groups be found without knowing anything about the genes, and do the groups mean something?
- **36b, Four kinds of measurement, one set of patients.** 200 patients with the same leukaemia were measured in four ways. How their cells react to 62 drugs, the [methylation](../terms/methylation.md) of 4,248 places in the genome, the amount of 5,000 messenger RNAs, and 69 mutations. Many patients are missing a whole kind of measurement. What differs between these patients, and does every measurement see the same difference?
- **36c, Which gene drives which.** A module says which genes move together. It does not say which of them moves first. Can a model name the regulators from expression alone, and how far can those links be trusted? And when two kinds of measurement have to be joined, does the method matter?

## The biology in one picture

![Module significance of the blue module for 22 physiological traits](../../modules/36_networks_and_multiomics/figures/Ghazalpour2006_fig2.png)

**Figure 1. One group of genes follows the weight of the mouse.** Each bar is one measured trait of the animal, 22 of them, and the height is the module significance of a single group of genes, the blue module. Module significance is the mean over the genes of the group of the absolute correlation between that gene and the trait. Weight is the highest bar at 0.395, followed by total fat, leptin, insulin, abdominal fat and other fat. Cholesterol, glucose and the aortic lesions stay near 0.2 or below. The thin lines on the bars are standard errors.

**What to take from it:** a group that was built from gene to gene correlations alone can line up with the size of the animal. The correlation of any single gene with weight is small, around 0.4, but it points the same way for hundreds of genes at once.

*Source: Fig. 2 of Ghazalpour et al. (2006), PLoS Genet 2:e130, [10.1371/journal.pgen.0020130](https://doi.org/10.1371/journal.pgen.0020130). CC BY.*

## Key equations

### 36a: Genes that move together

**Similarity.** The [co-expression](../terms/co-expression-module.md) similarity of two genes is the absolute Pearson correlation of their profiles over the mice, $s_{ij} = |\mathrm{cor}(x_i, x_j)|$. It is a number between 0 and 1 and says nothing about direction.

**A [soft threshold](../terms/soft-threshold.md).** A hard threshold would keep every pair above some limit and throw the rest away. A soft threshold keeps everything and bends the scale instead,

$$a_{ij} = s_{ij}^{\,\beta} \tag{36.1}$$

With $\beta = 6$ a similarity of 0.9 becomes 0.53 and a similarity of 0.3 becomes 0.0007. Weak pairs almost vanish without a cut having been made anywhere.

**Connectivity and the choice of $\beta$.** The connectivity of a gene is $k_i = \sum_{j \ne i} a_{ij}$. In many measured networks the number of genes with connectivity $k$ falls as a power of $k$, which is called scale free. The rule of Zhang and Horvath is to take the smallest $\beta$ for which the fit of $\log p(k)$ on $\log k$ reaches an $R^2$ of 0.8.

**[Topological overlap](../terms/topological-overlap.md).** Two genes can have a low correlation and still belong together, if they are both strongly connected to the same other genes. The topological overlap measures that,

$$\omega_{ij} = \frac{\sum_u a_{iu} a_{uj} + a_{ij}}{\min(k_i, k_j) + 1 - a_{ij}} \tag{36.2}$$

It is again a number between 0 and 1. The distance $1 - \omega_{ij}$ is what the [clustering](../terms/clustering.md) works on.

**[Eigengene](../terms/module-eigengene.md).** The first [principal component](../terms/principal-component-analysis.md) of the genes of a module is called its eigengene. It is one number per mouse that stands for the whole module. The correlation of a gene with its own eigengene, written kME, says how central the gene is in its module.

**Gene significance and module significance.** For a trait such as weight, the gene significance is $\mathrm{GS}_i = |\mathrm{cor}(x_i, \text{weight})|$. The mean of the gene significance over a module is the module significance.

### 36b: Four kinds of measurement, one set of patients

**One shared set of factors.** Each view $m$ is a matrix $Y_m$ with $N$ patients and $D_m$ features. The model writes every view as the same $N \times K$ matrix of factors $Z$ times its own weights,

$$Y_m = Z W_m^{\top} + \varepsilon_m \tag{36.3}$$

The factors are shared, the weights are not. A factor can therefore load on one view, on two, or on all four.

**Sparsity in two places.** Most factors should use few views, and most features should not care about most factors. The model puts a prior on each view and factor pair that can switch the pair off, and a second prior that pushes single weights to zero. Factors that end up explaining nothing are dropped.

**Variance explained.** For view $m$ and factor $k$ the model reports

$$R^2_{m,k} = 1 - \frac{\sum (Y_m - z_k w_{m,k}^{\top})^2}{\sum Y_m^2} \tag{36.4}$$

which is the share of the sum of squares of that view taken by that factor. This is the table that tells which measurement carries which factor.

**Missing values need no filling.** The fit is done by maximising a bound on the likelihood, and a value that was never measured simply does not appear in the sum. A patient with no messenger RNA still has a position on every factor, taken from the views that exist.

**Why not principal components.** Principal components of the glued matrix maximise explained variance over all features at once. The view with the most features wins, patients with a missing view have to be dropped, and the result cannot say how much of each view a component explains.

### 36c: Which gene drives which

**A regression per gene.** For each target gene $j$, the model learns to predict its expression from the expression of the candidate regulators,

$$x_j = f_j(x_{R \setminus j}) + \varepsilon \tag{36.5}$$

The function $f_j$ is a forest of [regression trees](../terms/random-forest.md). Each tree splits the mice by the value of one regulator at a time, chosen to lower the squared error inside the two halves.

**Importance is variance removed.** Every split in a tree removes some of the variance of the target. The importance of a regulator is the sum, over all splits that use it and over all trees, of the variance removed, divided by the number of mice. A link is a pair of a regulator and a target with its importance.

**Why a forest and not a correlation.** A tree can use a regulator that acts only above a threshold, and it can use two regulators that are needed together. A correlation sees neither. The price is that importance has no scale of its own, which is why it needs a control.

**[Similarity network fusion](../terms/similarity-network-fusion.md).** Each view gives a patient by patient similarity matrix $W_m$. The method keeps for each patient only the $K$ [nearest neighbours](../terms/neighbour-graph.md), then updates every view with the others,

$$W_m^{(t+1)} = S_m \times \left( \frac{1}{M-1} \sum_{l \ne m} W_l^{(t)} \right) \times S_m^{\top} \tag{36.6}$$

where $S_m$ holds the neighbours of view $m$. After a few rounds the views agree, and the average is one network of patients. Groups are then cut out of that network by spectral clustering.

## The steps, and where they come from

### 36a: Genes that move together

| step | what we do | source |
|---|---|---|
| 1 the data | 311 mouse livers, the 134 females of the published analysis | Ghazalpour *et al.* 2006 |
| 2 which genes | the 8,000 that vary most | Ghazalpour *et al.* 2006 |
| 3 soft threshold | correlation to the power $\beta$, $\beta$ from the scale free criterion | Zhang and Horvath 2005 |
| 4 topological overlap | neighbours of neighbours, by hand and with the package | Zhang and Horvath 2005, Langfelder and Horvath 2008 |
| 5 modules | average linkage, dynamic tree cut, compared with the published modules | Langfelder and Horvath 2008 |
| 6 module eigengenes | first principal component per module, connectivity | Langfelder and Horvath 2008 |
| 7 module and trait | gene significance, module significance, hub genes | Ghazalpour *et al.* 2006 |

### 36b: Four kinds of measurement, one set of patients

| step | what we do | source |
|---|---|---|
| 1 the four views | sizes, missing patients, scales | Dietrich *et al.* 2018 |
| 2 one matrix | principal components of the glued data, for comparison | Argelaguet *et al.* 2018 |
| 3 the model | ten factors over four views, variance explained | Argelaguet *et al.* 2018 |
| 4 what a factor is | factors against known mutations, with and without the mutation view | Argelaguet *et al.* 2018 |
| 5 the weights | which genes and which drugs carry a factor | Argelaguet *et al.* 2018 |
| 6 missing values | hide 10 per cent of the drug values and predict them back | Argelaguet *et al.* 2018 |
| 7 settings | another random start, another number of factors, another likelihood | Argelaguet *et al.* 2020 |

### 36c: Which gene drives which

| step | what we do | source |
|---|---|---|
| 1 the network again | the 3,421 genes and the modules of lesson 36a | Ghazalpour *et al.* 2006 |
| 2 regulators | transcription factors from the array annotation | GEO platform GPL2510 |
| 3 random forests | predict each gene from the factors, rank the predictors | Huynh-Thu *et al.* 2010 |
| 4 a shuffled control | the same with the mice shuffled inside each gene | Huynh-Thu *et al.* 2010 |
| 5 inside or outside the module | the links against the modules and against the plain correlation | Langfelder and Horvath 2008 |
| 6 an outside check | the links against known protein links | Szklarczyk *et al.* 2023 |
| 7 joining layers a second way | similarity network fusion on the patients of lesson 36b | Wang *et al.* 2014, Cantini *et al.* 2021 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Liver expression of 311 mice of an F2 cross on 23,390 probes, with the sex of each mouse | GEO GSE2814 | open (GEO) |
| The published network of the same study: 3,421 genes with their module colour, connectivity and expression in 135 female mice, and the 535 blue module genes with their correlation to body weight | PLoS Genet supporting information | CC BY |
| Known and predicted links between mouse proteins with a combined score, and the name of each protein | STRING v12.0, Mus musculus | CC BY |
| 200 leukaemia patients: drugs, methylation, RNA and mutations | Bioconductor MOFAdata | open, see package |

## Sources

- Aibar S, et al. (2017). SCENIC: single-cell regulatory network inference and clustering. *Nature methods* 14:1083-1086. [doi](https://doi.org/10.1038/nmeth.4463)
- Argelaguet R, et al. (2018). Multi-Omics Factor Analysis-a framework for unsupervised integration of multi-omics data sets. *Molecular systems biology* 14:e8124. [doi](https://doi.org/10.15252/msb.20178124)
- Argelaguet R, et al. (2020). MOFA+: a statistical framework for comprehensive integration of multi-modal single-cell data. *Genome biology* 21:111. [doi](https://doi.org/10.1186/s13059-020-02015-1)
- Cantini L, et al. (2021). Benchmarking joint multi-omics dimensionality reduction approaches for the study of cancer. *Nature communications* 12:124. [doi](https://doi.org/10.1038/s41467-020-20430-7)
- Dietrich S, et al. (2018). Drug-perturbation-based stratification of blood cancer. *The Journal of clinical investigation* 128:427-445. [doi](https://doi.org/10.1172/JCI93801)
- Ghazalpour A, et al. (2006). Integrating genetic and network analysis to characterize genes related to mouse weight. *PLoS genetics* 2:e130. [doi](https://doi.org/10.1371/journal.pgen.0020130)
- Huynh-Thu VA, Irrthum A, Wehenkel L, Geurts P (2010). Inferring regulatory networks from expression data using tree-based methods. *PloS one* 5:e12776. [doi](https://doi.org/10.1371/journal.pone.0012776)
- Langfelder P, Horvath S (2008). WGCNA: an R package for weighted correlation network analysis. *BMC bioinformatics* 9:559. [doi](https://doi.org/10.1186/1471-2105-9-559)
- Michalska A, Blaszczyk K, Wesoly J, Bluyssen HAR (2018). A Positive Feedback Amplifier Circuit That Regulates Interferon (IFN)-Stimulated Gene Expression and Controls Type I and Type II IFN Responses. *Frontiers in immunology* 9:1135. [doi](https://doi.org/10.3389/fimmu.2018.01135)
- Rohart F, Gautier B, Singh A, Lê Cao KA (2017). mixOmics: An R package for 'omics feature selection and multiple data integration. *PLoS computational biology* 13:e1005752. [doi](https://doi.org/10.1371/journal.pcbi.1005752)
- Szklarczyk D, et al. (2023). The [STRING](../terms/string-database.md) database in 2023: protein-protein association networks and functional [enrichment](../terms/enrichment.md) analyses for any sequenced genome of interest. *Nucleic acids research* 51:D638-D646. [doi](https://doi.org/10.1093/nar/gkac1000)
- Wang B, et al. (2014). Similarity network fusion for aggregating data types on a genomic scale. *Nature methods* 11:333-337. [doi](https://doi.org/10.1038/nmeth.2810)
- Zhang B, Horvath S (2005). A general framework for weighted gene co-expression network analysis. *Statistical applications in genetics and molecular biology* 4:Article17. [doi](https://doi.org/10.2202/1544-6115.1128)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 37: CRISPR screens](topic-37-crispr-screens.md) | Next: [Topic 38: Machine learning and foundation models](topic-38-machine-learning-and-foundation-models.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
