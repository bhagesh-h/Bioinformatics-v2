# Topic 35: Functional enrichment

**Notebook:** `35` [R](../../modules/35_functional_enrichment/35_functional_enrichment.Rmd), step 19 of 44 in the [reading order](../guide/reading-order.md).

## The question

Module 14 ended with 4081 genes that change when airway cells get dexamethasone. Nobody can [read](../terms/read.md) 4081 genes one by one. What do they have in common?

## The biology in one picture

![The glucocorticoid receptor on DNA with its helper proteins](../../modules/35_functional_enrichment/figures/EscoterTorres2019_fig2.jpg)

**Figure 1. One receptor, many pathways.** Two copies of the glucocorticoid receptor (GR, red) sit on their binding site (GBS) in open DNA, next to other [transcription factors](../terms/transcription-factor.md) (TFs). They bring in helpers. Green: co-activators (SRC-1 to SRC-3). Blue: proteins that change how the DNA is packed (CBP/p300, SWI/SNF, HDACs) and co-repressors (NCOR/SMRT). Right: pathways that go down (blocked line) and pathways that go up (arrow).

**What to take from it:** the changed genes are the end of a chain. [Enrichment](../terms/enrichment.md) asks "which named groups are in my list?". Activity methods ask one step earlier: "which regulator could have caused this list?". We do both.

*Source: Fig. 2 of Escoter-Torres et al. (2019), Frontiers in Immunology 10:1859, [10.3389/fimmu.2019.01859](https://doi.org/10.3389/fimmu.2019.01859). CC BY.*

## Key equations

**1. Over-representation: drawing balls.** The [background](../terms/background.md) has $N$ genes, $n$ of them changed. A set has $m$ genes. If the set has nothing to do with the experiment, its number of changed genes $K$ behaves like drawing $m$ balls from a bag with $n$ orange balls among $N$:

$$P(K \ge k) = \sum_{i=k}^{\min(m,n)} \frac{\binom{m}{i}\binom{N-m}{n-i}}{\binom{N}{n}}, \qquad \text{expected number} = \frac{n\,m}{N} \tag{35.1}$$

*Example.* $N = 3519$ genes, $n = 735$ changed, a set of $m = 172$. Expected: $735 \cdot 172 / 3519 = 35.9$. If we see 62, that is 1.7 times as many.

**$N$ is your choice, and it decides the result.** With a larger $N$ the expected number falls, and everything looks enriched.

**2. The running sum.** GSEA needs no cut-off. Sort all genes by their statistic $r_j$. Walk down the list. Go up at each gene of the set $S$, in proportion to $|r_j|$, and down at every other gene:

$$\text{ES} = \text{largest deviation from zero of } \sum_{j \le i,\; j \in S} \frac{|r_j|}{\sum_{l \in S} |r_l|} \;-\; \sum_{j \le i,\; j \notin S} \frac{1}{N - m} \tag{35.2}$$

If the set is spread evenly, the two sums cancel. The **[normalised](../terms/normalisation.md) score** (NES) divides ES by the mean score of random sets of the same size.

**3. Two different questions** (Goeman & Bühlmann, 2007‡)

* **Competitive:** do the genes of the set change *more than the other genes*? ORA, fgsea and camera ask this.
* **Self-contained:** do the genes of the set change *at all*? fry asks this.

**4. Correlation makes shuffled genes too optimistic.** ORA and fgsea compare the set with random genes. This treats genes as independent. But genes of one pathway go up and down together, also without any treatment. For $m$ genes with mean correlation $\bar\rho$, the variance of their mean is larger by the factor

$$\text{VIF} = 1 + (m-1)\,\bar\rho \tag{35.3}$$

*Example.* $m = 100$ and $\bar\rho = 0.05$, a correlation too small to see in a plot. Then VIF $= 1 + 99 \cdot 0.05 = 5.95$. The set moves $\sqrt{5.95} = 2.4$ times as far by chance as we think.

![Histograms of p-values from six tests when nothing is different](../../modules/35_functional_enrichment/figures/Wu2012camera_fig1.jpg)

**Figure 2. What a small correlation does to [p-values](../terms/p-value.md).** Simulated data in which **no** gene differs, but the genes of the set are slightly correlated. Each panel is one test. Correct p-values would be flat: every value equally likely. Panels A to D (geneSetTest in two versions, sigPathway, PAGE) have a tall bar near zero, which means false hits. Panels E and F (camera, in two versions) are flat.

**What to take from it:** a test that ignores correlation reports sets that are not there. Step 5 repeats this with our own simulation.

*Source: Fig. 1 of Wu & Smyth (2012), Nucleic Acids Research 40:e133, [10.1093/nar/gks461](https://doi.org/10.1093/nar/gks461). CC BY-NC.*

**5. Activity as a slope.** For one regulator, give each gene a weight $w_g$: $+1$ if the regulator raises it, $-1$ if it lowers it, 0 if it is no target. Then fit a line through all genes, $r_g = a + b\,w_g$. The $t$-value of the slope $b$ is the activity. decoupleR calls this the univariate linear model (ulm).

## The steps, and where they come from

| Step | Tool | What it asks | Setting that matters | Source |
|---|---|---|---|---|
| Rank the genes | DESeq2 | how strongly does each gene change? | keep **all** tested genes | Love 2014 |
| Over-representation (ORA) | `phyper`, clusterProfiler | are there more hits in the set than expected? | the **background** | Wu 2021 |
| ORA with length correction | goseq | the same, for genes of different length | gene lengths | Young 2010 |
| Ranked list (GSEA) | fgsea | do the genes of the set sit near one end of the list? | the ranking value | Subramanian 2005‡, Korotkevich 2021 |
| Test with correlation | camera (limma) | does the set change **more than other genes**? | the correlation used | Wu & Smyth 2012 |
| Test of the set alone | fry (limma) | does the set change **at all**? | the design | Goeman & Bühlmann 2007‡ for the idea |
| Activity | regression, as in decoupleR | which regulator explains the changes? | signs of the targets | Badia-i-Mompel 2022 |

## Diagnostics

- [ ] The background is the list of tested genes, and I say so in the methods.
- [ ] I report the database, its version and the limits for the set size.
- [ ] I corrected for the number of sets tested.
- [ ] I chose the method and the question (competitive or self-contained) before I looked.
- [ ] I ran the analysis once with random genes or swapped [labels](../terms/permutation-test.md).
- [ ] I looked at the genes behind each set that I discuss.
- [ ] Overlapping sets are grouped.
- [ ] The full result table is in the supplement.

## What goes wrong

* **No background, or the whole genome.** The largest error here (step 3).
* **Raised and lowered genes in one list.** Test them separately, or use a ranked list.
* **Ranked-list p-values taken as proof.** They ignore the correlation between genes (step 5).
* **Names taken literally.** See TNF signalling in step 2.
* **Only the pleasing sets shown.** Publish the full table.
* **Expression of a regulator taken for its activity** (step 7).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Gene counts, airway smooth muscle cells of four donors, with and without dexamethasone | GEO GSE52778, Bioconductor airway | open (GEO) |
| Gene sets (hallmark, Reactome, GO biological process, published experiments) and signed regulator-target pairs | MSigDB 2026.2.Hs (msigdbr 26.2.0), CollecTRI (OmniPath) | see the licence pages of MSigDB and OmniPath |

## Sources

- Ashburner M, et al. (2000). Gene ontology: tool for the unification of biology. The Gene Ontology Consortium. *Nature genetics* 25:25-29. [doi](https://doi.org/10.1038/75556)
- Badia-I-Mompel P, et al. (2022). decoupleR: ensemble of computational methods to infer biological activities from omics data. *Bioinformatics advances* 2:vbac016. [doi](https://doi.org/10.1093/bioadv/vbac016)
- Escoter-Torres L, et al. (2019). Fighting the Fire: Mechanisms of Inflammatory Gene Regulation by the Glucocorticoid Receptor. *Frontiers in immunology* 10:1859. [doi](https://doi.org/10.3389/fimmu.2019.01859)
- Geistlinger L, et al. (2021). Toward a gold standard for benchmarking gene set enrichment analysis. *Briefings in bioinformatics* 22:545-556. [doi](https://doi.org/10.1093/bib/bbz158)
- Gillespie M, et al. (2022). The reactome pathway knowledgebase 2022. *Nucleic acids research* 50:D687-D692. [doi](https://doi.org/10.1093/nar/gkab1028)
- Goeman JJ, Bühlmann P (2007). Analyzing gene expression data in terms of gene sets: methodological issues. *Bioinformatics (Oxford, England)* 23:980-987. [doi](https://doi.org/10.1093/bioinformatics/btm051)
- Himes BE, et al. (2014). RNA-Seq transcriptome profiling identifies CRISPLD2 as a glucocorticoid responsive gene that modulates cytokine function in airway smooth muscle cells. *PloS one* 9:e99625. [doi](https://doi.org/10.1371/journal.pone.0099625)
- Korotkevich G, et al. (2016). Fast gene set enrichment analysis. *bioRxiv*. [doi](https://doi.org/10.1101/060012)
- Liberzon A, et al. (2015). The Molecular [Signatures](../terms/mutational-signature.md) Database (MSigDB) [hallmark gene](../terms/hallmark-gene.md) set collection. *Cell systems* 1:417-425. [doi](https://doi.org/10.1016/j.cels.2015.12.004)
- Love MI, Huber W, Anders S (2014). Moderated estimation of [fold change](../terms/fold-change.md) and  [dispersion](../terms/dispersion.md) for RNA-seq data with DESeq2. *Genome biology* 15:550. [doi](https://doi.org/10.1186/s13059-014-0550-8)
- Müller-Dott S, et al. (2023). Expanding the [coverage](../terms/coverage.md) of regulons from high-confidence prior knowledge for accurate estimation of transcription factor activities. *Nucleic acids research* 51:10934-10949. [doi](https://doi.org/10.1093/nar/gkad841)
- Reimand J, et al. (2019). Pathway enrichment analysis and visualization of omics data using g:Profiler, GSEA, Cytoscape and EnrichmentMap. *Nature Protocols* 14:482-517. [doi](https://doi.org/10.1038/s41596-018-0103-9)
- Subramanian A, et al. (2005). Gene set enrichment analysis: a knowledge-based approach for interpreting genome-wide expression profiles. *Proceedings of the National Academy of Sciences of the United States of America* 102:15545-15550. [doi](https://doi.org/10.1073/pnas.0506580102)
- Wijesooriya K, Jadaan SA, Perera KL, Kaur T, Ziemann M (2022). Urgent need for consistent standards in functional enrichment analysis. *PLoS computational biology* 18:e1009935. [doi](https://doi.org/10.1371/journal.pcbi.1009935)
- Wu D, Smyth GK (2012). Camera: a competitive gene set test accounting for inter-gene correlation. *Nucleic acids research* 40:e133. [doi](https://doi.org/10.1093/nar/gks461)
- Wu T, et al. (2021). clusterProfiler 4.0: A universal enrichment tool for interpreting omics data. *Innovation (Cambridge (Mass.))* 2:100141. [doi](https://doi.org/10.1016/j.xinn.2021.100141)
- Young MD, Wakefield MJ, Smyth GK, Oshlack A (2010). Gene ontology analysis for RNA-seq: accounting for selection bias. *Genome biology* 11:R14. [doi](https://doi.org/10.1186/gb-2010-11-2-r14)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 14: Bulk RNA-seq](topic-14-bulk-rna-seq.md) | Next: [Topic 18: Microarrays](topic-18-microarrays.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
