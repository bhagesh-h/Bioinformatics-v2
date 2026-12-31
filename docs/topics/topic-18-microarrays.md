# Topic 18: Microarrays

**Notebook:** `18` [R](../../modules/18_microarrays/18_microarrays.Rmd), step 20 of 44 in the [reading order](../guide/reading-order.md).

## The question

Before RNA-seq, gene expression was measured with microarrays, and the public archives are full of them. How do we get from the raw files of such a study to a list of genes that we can trust?

## The biology in one picture

![Probes and probe sets](../../modules/18_microarrays/figures/Jaksik2015_fig1.jpg)

**Figure 1. One gene has many probes.** A: probes for one gene (blue lines) are chosen from different places in it. On the plate they are spread out, so that a scratch does not hit all of them. B: the probes of one gene region form a probe set. Below: labelled pieces of the sample (green) stick to the probes that fit. The more pieces stick, the brighter the spot.

**What to take from it:** look at S1, S2 and S3 in the lower row. They belong to the same gene, but they are not equally bright. So one spot alone says little about a gene, and we need a good way to put several spots together (step 1).

*Source: Fig. 1 of Jaksik et al. (2015), Biology Direct 10:46, [10.1186/s13062-015-0077-2](https://doi.org/10.1186/s13062-015-0077-2). CC BY.*

## Key equations

**Quantile [normalisation](../terms/normalisation.md).** All arrays get the same distribution. Sort each array, take the mean of the smallest values, of the second smallest, and so on. Then put these means back at the old positions.

**Example** with three spots on two arrays, $A = (2, 4, 6)$ and $B = (3, 9, 6)$:

* sorted: $(2, 4, 6)$ and $(3, 6, 9)$. Means: $(2.5, 5, 7.5)$;
* back in place: $A = (2.5, 5, 7.5)$ and $B = (2.5, 7.5, 5)$.

The order inside an array stays, the overall brightness is gone. This assumes that most genes do not change.

**Median [polish](../terms/polishing.md).** The log2 brightness of probe $i$ on array $j$ is split into parts:

$$y_{ij} = \mu + \text{probe}_i + \text{array}_j + \varepsilon_{ij} \tag{18.1}$$

The value of the gene on array $j$ is $\mu + \text{array}_j$. To find it, we take away the median of each row, then of each column, and repeat. **Example** with three probes on three arrays. The last spot is dirty:

| | array 1 | array 2 | array 3 |
|---|---:|---:|---:|
| probe 1 | 5 | 6 | 5 |
| probe 2 | 8 | 9 | 8 |
| probe 3 | 6 | 7 | **12** |
| mean | 6.3 | 7.3 | 8.3 |
| median polish | 6 | 7 | 6 |

The means say that array 3 has the most RNA. Median polish is not misled by the one bad spot.

**The paired model.** For each gene:

$$y = \text{patient} + \beta \cdot \text{inflamed} + \varepsilon \tag{18.2}$$

$\beta$ is the mean difference between the two samples of one patient, as a [log2 fold change](../terms/fold-change.md). What differs between people drops out.

**The moderated t test.** With 14 patients, the variance $s_g^2$ of one gene is not known well. By chance it is far too small for some genes, and these get a huge t value. So `limma` pulls each variance towards a common value $s_0^2$ that it learns from all genes (Smyth, 2004):

$$\tilde s_g^2 = \frac{d_0 s_0^2 + d\, s_g^2}{d_0 + d}, \qquad \tilde t_g = \frac{\hat\beta_g}{\tilde s_g \sqrt{v}} \tag{18.3}$$

$d$ is the number of degrees of freedom of the gene, $d_0$ says how many the common value is worth, and $v$ comes from the design. **Example** with our UC data ($d = 13$, $d_0 = 4.31$, $s_0^2 = 0.040$): a gene with $s_g^2 = 0.01$ gets $(4.31 \cdot 0.040 + 13 \cdot 0.01) / 17.31 = 0.0175$. Its standard deviation goes from 0.10 to 0.13, so its t value gets a quarter smaller.

![The parts of limma](../../modules/18_microarrays/figures/Ritchie2015_fig1.jpg)

**Figure 3. What `limma` does.** Left: a table with one row for each gene. For each gene a linear model is fitted: the expected value is $X\beta_g$, where $X$ is the design. Middle: four ways to make the result better. Right: for each gene we get an estimate of the change and of the variance.

**What to take from it:** the top one, "information borrowing", is the formula above. The table can come from arrays or from RNA-seq. After this point the analysis is the same.

*Source: Figure 1 of Ritchie et al. (2015), Nucleic Acids Research 43:e47, [10.1093/nar/gkv007](https://doi.org/10.1093/nar/gkv007). CC BY.*

## The steps, and where they come from

| step | what happens | source |
|---|---|---|
| 1 from spots to genes | background, normalisation, median polish (together: RMA) | Irizarry *et al.* 2003 †, Bolstad *et al.* 2003 † |
| 2 quality | odd arrays, swapped samples | Klaus and Reisenauer 2018 |
| 3 which genes change? | filter, linear model, moderated t test | Smyth 2004, Ritchie *et al.* 2015 |
| 4 can we trust the test? | mixed labels, test without the patient | |
| 5 batches | three designs, two corrections | Leek *et al.* 2010, Johnson *et al.* 2007 † |

† We could not open this paper. What we say about the method comes from the other papers and from the program itself.

## Diagnostics

* [ ] Raw files, sample table and array type are known.
* [ ] Distributions before and after normalisation were looked at.
* [ ] The sex of the samples fits, and both samples of a patient agree.
* [ ] The design (pairs, [batches](../terms/batch-effect.md)) is in the model.
* [ ] The dates of processing were compared with the groups.
* [ ] [FDR](../terms/false-discovery-rate.md) and size of the change are both reported.
* [ ] A test with mixed [labels](../terms/permutation-test.md) finds nothing.

## What goes wrong

* **Using a processed table from an archive without reading how it was made.** Some are log2 values, some are not, and some were already corrected for batches. Start from the CEL files if they exist.
* **Normalising twice**, or normalising after a filter by [p-value](../terms/p-value.md).
* **Comparing brightness between genes.** Probes differ by a factor of 10.
* **Forgetting the pairs** (step 4).
* **Testing data cleaned by ComBat as if they were raw.** Use ComBat for pictures and put the batch into the model for the test.
* **Old gene names.** The probes stay the same, but the annotation changes. Write down its version.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Affymetrix arrays, inflamed and non-inflamed colon of the same patients | ArrayExpress E-MTAB-2967 | open (EBI) |

## Sources

- Bolstad BM, Irizarry RA, Astrand M, Speed TP (2003). A comparison of normalization methods for high density oligonucleotide array data based on variance and bias. *Bioinformatics (Oxford, England)* 19:185-193. [doi](https://doi.org/10.1093/bioinformatics/19.2.185)
- Guan Q (2019). A Comprehensive Review and Update on the Pathogenesis of Inflammatory Bowel Disease. *Journal of immunology research* 2019:7247238. [doi](https://doi.org/10.1155/2019/7247238)
- Irizarry RA, et al. (2003). Exploration, normalization, and summaries of high density oligonucleotide array probe level data. *Biostatistics (Oxford, England)* 4:249-264. [doi](https://doi.org/10.1093/biostatistics/4.2.249)
- Jaksik R, Iwanaszko M, Rzeszowska-Wolny J, Kimmel M (2015). Microarray experiments and factors which affect their reliability. *Biology direct* 10:46. [doi](https://doi.org/10.1186/s13062-015-0077-2)
- Johnson WE, Li C, Rabinovic A (2007). Adjusting batch effects in microarray expression data using empirical Bayes methods. *Biostatistics (Oxford, England)* 8:118-127. [doi](https://doi.org/10.1093/biostatistics/kxj037)
- Klaus B, Reisenauer S (2018). An end to end [workflow](../terms/workflow.md) for differential gene expression using Affymetrix microarrays. *F1000Research* 5:1384. [doi](https://doi.org/10.12688/f1000research.8967.2)
- Leek JT, et al. (2010). Tackling the widespread and critical impact of batch effects in high-throughput data. *Nature reviews. Genetics* 11:733-739. [doi](https://doi.org/10.1038/nrg2825)
- Palmieri O, et al. (2015). Genome-wide Pathway Analysis Using Gene Expression Data of Colonic Mucosa in Patients with Inflammatory Bowel Disease. *Inflammatory bowel diseases* 21:1260-1268. [doi](https://doi.org/10.1097/mib.0000000000000370)
- Ritchie ME, et al. (2015). limma powers [differential expression](../terms/differential-expression.md) analyses for RNA-sequencing and microarray studies. *Nucleic acids research* 43:e47. [doi](https://doi.org/10.1093/nar/gkv007)
- Smyth GK (2004). Linear models and empirical bayes methods for assessing differential expression in microarray experiments. *Statistical applications in genetics and molecular biology* 3:Article3. [doi](https://doi.org/10.2202/1544-6115.1027)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 35: Functional enrichment](topic-35-functional-enrichment.md) | Next: [Topic 15: Isoforms, splicing and long-read RNA](topic-15-isoforms-splicing-and-long-read-rna.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
