# Topic 14: Bulk RNA-seq

**Notebook:** `14a` [Python](../../modules/14_bulk_rnaseq/14a_reads_to_counts.ipynb), `14b` [R](../../modules/14_bulk_rnaseq/14b_counts_to_results.Rmd), step 18 of 42 in the [reading order](../guide/reading-order.md).

## The question

- **14a, Bulk RNA-seq, part A: from [reads](../terms/read.md) to a count matrix.** You have the reads of six RNA-seq [libraries](../terms/library.md). How do you turn them into a table of counts per gene, and how do you know that the table is right?
- **14b, Bulk RNA-seq, part B: from counts to [differentially expressed](../terms/differential-expression.md) genes.** You have a table of counts, genes in rows and samples in columns. Which genes differ between two conditions, by how much, and how far can you trust the list?

## The biology in one picture

![From DNA to pre-mRNA, mature mRNA and protein](../../modules/14_bulk_rnaseq/figures/Griffith2015rnaseq_fig1.jpg)

**Figure 2. From gene to protein.** From top to bottom: the gene on the DNA, with [exons](../terms/exon-and-intron.md) as boxes and introns as the line between them; the pre-mRNA, a full copy with a cap at one end and a poly(A) tail at the other; the mature mRNA, with the introns cut out and the exons joined; and the protein. D and A mark the splice sites where an intron starts and ends. The small coloured boxes labelled ESE, ESS, ISE and ISS are signals that help or hinder [splicing](../terms/splicing.md); you can ignore them for now.

**What to take from it:** RNA-seq usually measures the third row, the mature mRNA. Compare it with the first row: exon 1 and exon 2 touch in the mRNA but lie far apart in the DNA. A read across that border has to be split when it is placed on the genome.

*Source: Fig. 1 of Griffith et al. (2015), PLoS Computational Biology 11:e1004393, [10.1371/journal.pcbi.1004393](https://doi.org/10.1371/journal.pcbi.1004393). CC BY.*

## Key equations

### 14b: Bulk RNA-seq, part B: from counts to differentially expressed genes

**1. [Normalisation](../terms/normalisation.md).** Counts depend on sequencing depth, and a few very active genes can take reads away from all others.

![Log-ratios between replicates and between two tissues](../../modules/14_bulk_rnaseq/figures/Robinson2010tmm_fig1.jpg)

**Figure 2. Why dividing by [library size](../terms/library-size.md) is not enough.** (a) The same kidney sample measured twice: the log-ratios centre on zero, as they should. (b) Liver against kidney, after dividing by library size: the whole distribution, and the housekeeping genes (green), are shifted to the left. (c) The same comparison gene by gene, strong genes on the right. The green cloud lies below zero. The black arrow marks a small group of very active liver genes that cause the shift, and the red line is the correction the authors propose (TMM).

**What to take from it:** a few very active genes use up reads, so all others look lower than they are. Normalisation has to remove this shift.

*Source: Fig. 1 of Robinson & Oshlack (2010), Genome Biology 11:R25, [10.1186/gb-2010-11-3-r25](https://doi.org/10.1186/gb-2010-11-3-r25). CC BY.*

DESeq2 assumes that **most genes do not change**. It compares every sample $j$ with a reference sample (the geometric mean over all samples) and takes the median ratio as the size factor:

$$s_j = \operatorname*{median}_{g}\; \frac{K_{gj}}{\left(\prod_{v=1}^{m} K_{gv}\right)^{1/m}} \tag{14.1}$$

**2. The count model.** Sampling alone would give a [Poisson](../terms/poisson-distribution.md) distribution, with variance equal to the mean. [Biological replicates](../terms/replicate.md) vary more, so a second term is added, the [negative binomial](../terms/negative-binomial-distribution.md):

$$K_{gj} \sim \mathrm{NB}(\mu_{gj}, \alpha_g), \qquad \operatorname{Var}(K_{gj}) = \mu_{gj} + \alpha_g\,\mu_{gj}^2 \tag{14.2}$$

The [dispersion](../terms/dispersion.md) $\alpha_g$ is the squared biological coefficient of variation: $\alpha = 0.04$ means that replicates differ by about 20 %.

**3. Borrowing strength.** Four pairs are far too few to estimate a variance for each gene alone. DESeq2 fits a trend across all genes and pulls each estimate towards it.

![Dispersion estimates pulled towards a trend](../../modules/14_bulk_rnaseq/figures/Love2014_fig1.jpg)

**Figure 3. Borrowing strength between genes.** Each black dot is the dispersion of one gene, estimated from that gene alone; the mean count grows from left to right. The red curve is the trend over all genes. The blue arrows show how far each estimate is pulled towards the curve. Points in blue circles vary so much that they are treated as outliers and left where they are. (A) Six samples; (B) five samples from another study.

**What to take from it:** with few samples, single-gene estimates scatter widely. Genes of similar strength tell us what is plausible. The same plot for our own data follows in step 4.

*Source: Fig. 1 of Love et al. (2014), Genome Biology 15:550, [10.1186/s13059-014-0550-8](https://doi.org/10.1186/s13059-014-0550-8). CC BY.*

**4. The linear model.** With a log link, donor and treatment simply add up:

$$\log_2 \mu_{gj} = \log_2 s_j + \beta_{g,\text{donor}(j)} + \beta_{g,\text{dex}}\,x_j \tag{14.3}$$

$\beta_{g,\text{dex}}$ is the [log2 fold change](../terms/fold-change.md). The Wald test divides it by its standard error and compares the result with a normal distribution.

**5. [Many tests](../terms/multiple-testing.md).** At p < 0.05, testing 16 000 genes gives 800 hits when nothing is going on. [Benjamini](../terms/benjamini-hochberg.md) & Hochberg (1995) control the **[false discovery rate](../terms/false-discovery-rate.md)**, the expected share of false hits in the list. Sort the $m$ [p-values](../terms/p-value.md), and

$$q_{(i)} = \min_{k \ge i} \frac{m\,p_{(k)}}{k} \tag{14.4}$$

## The steps, and where they come from

### 14b: Bulk RNA-seq, part B: from counts to differentially expressed genes

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Filter | base R | untestable genes cost power | blind to the groups | Chen 2016, Love 2015 |
| Normalise | DESeq2 size factors, TMM | robust to a few huge genes | assumes that most genes do not change | Love 2014, Robinson & Oshlack 2010 |
| Test | DESeq2, edgeR, limma-voom | made for few replicates | `~ donor + treatment` | Love 2014, Chen 2016, Law 2014 |
| Multiple testing | Benjamini-Hochberg | controls the share of false hits | FDR 5 % | Benjamini & Hochberg 1995 |
| Effect size | apeglm | tames noisy fold changes | for ranking and plots | Zhu 2019 |

## Diagnostics

### 14a: Bulk RNA-seq, part A: from reads to a count matrix

- [ ] I read the quality report of **every** library and can explain any that differs.
- [ ] [Adapters](../terms/adapter.md) removed, minimum length set, no strong quality [trimming](../terms/trimming.md).
- [ ] Genome and gene annotation belong to the same version, and I wrote both down.
- [ ] Strand setting **measured**, and confirmed with a second tool.
- [ ] Fragments counted, not reads, for paired reads.
- [ ] Mapping rate and share of counted fragments compared between libraries.
- [ ] Raw counts kept for the test. TPM only for reporting.
- [ ] Tool versions and commands written down.

### 14b: Bulk RNA-seq, part B: from counts to differentially expressed genes

- [ ] Design written down **before** the analysis, with pairing and [batches](../terms/batch-effect.md) in the model.
- [ ] Treatment not mixed up with batch. No software can repair that.
- [ ] Raw counts go into the test, never TPM or batch-corrected values.
- [ ] [PCA](../terms/principal-component-analysis.md) and p-value histogram looked at.
- [ ] Minimum effect size tested with a threshold, not filtered afterwards.
- [ ] FDR reported with fold change and interval, not p-values alone.
- [ ] One method chosen in advance. Versions, filter and design formula reported.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Gene counts, airway smooth muscle cells of four donors, with and without dexamethasone | GEO GSE52778, Bioconductor airway | open (GEO) |
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

## Sources

- Benjamini Y, Hochberg Y (1995). Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing. *Journal of the Royal Statistical Society Series B: Statistical Methodology* 57:289-300. [doi](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)
- Bray NL, Pimentel H, Melsted P, Pachter L (2016). Near-optimal probabilistic RNA-seq quantification. *Nature biotechnology* 34:525-527. [doi](https://doi.org/10.1038/nbt.3519)
- Chen S, Zhou Y, Chen Y, Gu J (2018). fastp: an ultra-fast all-in-one [FASTQ](../terms/fasta-and-fastq.md) preprocessor. *Bioinformatics (Oxford, England)* 34:i884-i890. [doi](https://doi.org/10.1093/bioinformatics/bty560)
- Chen Y, Lun AT, Smyth GK (2016). From reads to genes to pathways: differential expression analysis of RNA-Seq experiments using Rsubread and the edgeR quasi-likelihood pipeline. *F1000Research* 5:1438. [doi](https://doi.org/10.12688/f1000research.8987.2)
- Conesa A, et al. (2016). A survey of best practices for RNA-seq data analysis. *Genome biology* 17:13. [doi](https://doi.org/10.1186/s13059-016-0881-8)
- Dobin A, et al. (2013). STAR: ultrafast universal RNA-seq aligner. *Bioinformatics (Oxford, England)* 29:15-21. [doi](https://doi.org/10.1093/bioinformatics/bts635)
- Escoter-Torres L, et al. (2019). Fighting the Fire: Mechanisms of Inflammatory Gene Regulation by the Glucocorticoid Receptor. *Frontiers in immunology* 10:1859. [doi](https://doi.org/10.3389/fimmu.2019.01859)
- Ewels P, Magnusson M, Lundin S, Käller M (2016). MultiQC: summarize analysis results for multiple tools and samples in a single report. *Bioinformatics (Oxford, England)* 32:3047-3048. [doi](https://doi.org/10.1093/bioinformatics/btw354)
- Griffith M, Walker JR, Spies NC, Ainscough BJ, Griffith OL (2015). Informatics for RNA Sequencing: A Web Resource for Analysis on the Cloud. *PLoS computational biology* 11:e1004393. [doi](https://doi.org/10.1371/journal.pcbi.1004393)
- Himes BE, et al. (2014). RNA-Seq transcriptome profiling identifies CRISPLD2 as a glucocorticoid responsive gene that modulates cytokine function in airway smooth muscle cells. *PloS one* 9:e99625. [doi](https://doi.org/10.1371/journal.pone.0099625)
- Kim D, Paggi JM, Park C, Bennett C, Salzberg SL (2019). Graph-based genome [alignment](../terms/alignment.md) and genotyping with HISAT2 and HISAT-genotype. *Nature biotechnology* 37:907-915. [doi](https://doi.org/10.1038/s41587-019-0201-4)
- Law CW, Chen Y, Shi W, Smyth GK (2014). voom: [Precision](../terms/precision-and-recall.md) weights unlock linear model analysis tools for RNA-seq read counts. *Genome biology* 15:R29. [doi](https://doi.org/10.1186/gb-2014-15-2-r29)
- Law CW, et al. (2016). RNA-seq analysis is easy as 1-2-3 with limma, Glimma and edgeR. *F1000Research* 5:ISCB Comm J-1408. [doi](https://doi.org/10.12688/f1000research.9005.3)
- Li Y, Ge X, Peng F, Li W, Li JJ (2022). Exaggerated false positives by popular differential expression methods when analyzing human population samples. *Genome biology* 23:79. [doi](https://doi.org/10.1186/s13059-022-02648-4)
- Liao Y, Shi W (2020). Read trimming is not required for mapping and quantification of RNA-seq reads at the gene level. *NAR genomics and bioinformatics* 2:lqaa068. [doi](https://doi.org/10.1093/nargab/lqaa068)
- Liao Y, Smyth GK, Shi W (2014). featureCounts: an efficient general purpose program for assigning sequence reads to genomic features. *Bioinformatics (Oxford, England)* 30:923-930. [doi](https://doi.org/10.1093/bioinformatics/btt656)
- Love MI, Anders S, Kim V, Huber W (2015). RNA-Seq [workflow](../terms/workflow.md): gene-level exploratory analysis and differential expression. *F1000Research* 4:1070. [doi](https://doi.org/10.12688/f1000research.7035.1)
- Love MI, Huber W, Anders S (2014). Moderated estimation of fold change and  dispersion for RNA-seq data with DESeq2. *Genome biology* 15:550. [doi](https://doi.org/10.1186/s13059-014-0550-8)
- Mortazavi A, Williams BA, McCue K, Schaeffer L, Wold B (2008). Mapping and quantifying mammalian transcriptomes by RNA-Seq. *Nature methods* 5:621-628. [doi](https://doi.org/10.1038/nmeth.1226)
- Patro R, Duggal G, Love MI, Irizarry RA, Kingsford C (2017). Salmon provides fast and bias-aware quantification of [transcript](../terms/transcript.md) expression. *Nature methods* 14:417-419. [doi](https://doi.org/10.1038/nmeth.4197)
- Robinson MD, Oshlack A (2010). A scaling normalization method for differential expression analysis of RNA-seq data. *Genome biology* 11:R25. [doi](https://doi.org/10.1186/gb-2010-11-3-r25)
- Schurch NJ, et al. (2016). How many biological replicates are needed in an RNA-seq experiment and which differential expression tool should you use?. *RNA (New York, N.Y.)* 22:839-851. [doi](https://doi.org/10.1261/rna.053959.115)
- Smith T, Heger A, Sudbery I (2017). UMI-tools: modeling sequencing errors in Unique Molecular Identifiers to improve quantification accuracy. *Genome research* 27:491-499. [doi](https://doi.org/10.1101/gr.209601.116)
- Soneson C, Love MI, Robinson MD (2015). Differential analyses for RNA-seq: transcript-level estimates improve gene-level inferences. *F1000Research* 4:1521. [doi](https://doi.org/10.12688/f1000research.7563.2)
- Williams CR, Baccarella A, Parrish JZ, Kim CC (2016). Trimming of sequence reads alters RNA-Seq gene expression estimates. *BMC bioinformatics* 17:103. [doi](https://doi.org/10.1186/s12859-016-0956-2)
- Zhu A, Ibrahim JG, Love MI (2019). Heavy-tailed prior distributions for sequence count data: removing the noise and preserving large differences. *Bioinformatics (Oxford, England)* 35:2084-2092. [doi](https://doi.org/10.1093/bioinformatics/bty895)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 39: Viral genomics and viromes](topic-39-viral-genomics-and-viromes.md) | Next: [Topic 35: Functional enrichment](topic-35-functional-enrichment.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
