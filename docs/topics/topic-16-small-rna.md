# Topic 16: Small RNA

**Notebook:** `16a` [Python](../../modules/16_small_rna/16a_from_reads_to_micrornas.ipynb), `16b` [Python](../../modules/16_small_rna/16b_targets_and_seeds.ipynb), `16c` [R](../../modules/16_small_rna/16c_counts_with_a_known_answer.Rmd), step 20 of 31 in the [reading order](../guide/reading-order.md).

## The question

- **16a, [MicroRNAs](../terms/microrna.md): from short [reads](../terms/read.md) to genes.** Which microRNAs are in a sample? And how do we recognise a microRNA that nobody has described before?
- **16b, What does a microRNA do to its target genes?** A microRNA has 22 letters. Which messenger RNAs does it find? How strongly do they go down? And how well can we predict it from the sequence alone?
- **16c, Can you trust the counts? Small RNA measured with a known answer.** One microRNA has 10,000 reads, another one has 100. Is there really 100 times more of the first? And if a microRNA has twice as many reads in sample B as in sample A, is *that* true?

## The biology in one picture

![How a microRNA is made](../../modules/16_small_rna/figures/OBrien2018_fig1.jpg)

**Figure 1. How a microRNA is made and what it does.** Follow the middle column ("Canonical"). The gene is copied into a long RNA that folds back on itself, like a hairpin (Pri-miRNA). In the nucleus, Drosha and DGCR8 cut the hairpin off. Exportin 5 carries it out of the nucleus. There **Dicer** cuts off the loop. A short double strand is left. One of the two strands, green or blue, goes into the protein Argonaute (AGO2). Together they are the complex miRISC. At the bottom, miRISC sits on a messenger RNA. It calls other proteins that shorten the tail of the messenger and stop its translation. The two outer columns show rare other ways.

**What to take from it:** two scissors, Drosha and Dicer, cut at fixed places of a hairpin. So the pieces that we read are not random. They pile up at two places of the hairpin, one on each arm. This is the fingerprint that we look for.

*Source: Fig. 1 of O'Brien et al. (2018), Frontiers in Endocrinology 9:402, [10.3389/fendo.2018.00402](https://doi.org/10.3389/fendo.2018.00402). CC BY.*

## Key equations

### 16a: MicroRNAs: from short reads to genes

**1. Folding as counting.** RNA folds because its letters pair: G with C, A with U, and also G with U. Let $M(i,j)$ be the largest number of pairs in the piece from letter $i$ to letter $j$. Letter $i$ is either free, or it pairs with some letter $k$:

$$M(i,j) = \max\Big( M(i+1,j),\;\; \max_{k}\; 1 + M(i+1,k-1) + M(k+1,j) \Big) \tag{16.1}$$

We fill a table from short pieces to long ones. **Example:** GGGAAAACCC gives 3 pairs, `(((....)))`.

Real programs do the same with **energies** instead of pairs. Pairs that lie on top of each other give energy, loops cost energy (Lorenz *et al.*, 2011). The result is the energy in kcal/mol. The lower it is, the more stable is the fold.

**2. Is the fold special?** Every RNA folds somehow. So we shuffle the letters many times and fold again. We keep the number of each pair of [neighbours](../terms/neighbour-graph.md), because the energy depends on neighbours. The p value is the share of the shuffled ones that fold at least as well.

**3. The score is a sum of logarithms.** For each observation we ask: how likely is it for a real microRNA, and how likely is it for a random hairpin? The score is the logarithm of this ratio. Independent observations are added.

For $n$ reads, miRDeep2 uses

$$\ln\frac{(1-0.999)\cdot 0.999^{\,n}}{(1-0.6)\cdot 0.6^{\,n}} \;=\; -5.99 + 0.51\, n \tag{16.2}$$

**Example:** 10 reads give $-0.9$, and 20 reads give $+4.2$. The numbers 0.999 and 0.6 are in the source code of the program. They say: a random hairpin rarely has many reads, a real one often has.

The energy has a similar ratio. For the other three observations there are fixed points: star strand at the right place $+3.9$ or $-1.3$; folds better than shuffled $+1.6$ or $-2.2$; seed known from another species $+3$ or $-0.6$. **Without a star strand, the reads cannot give more than 0 points.** Many reads alone prove nothing.

### 16b: What does a microRNA do to its target genes?

**1. The change.** The table gives $\log_2$ of the amount of each messenger. For messenger $g$ in experiment $m$ we take the mean of the 16 other experiments as the normal state:

$$d_{gm} = x_{gm} - \frac{1}{16}\sum_{k \neq m} x_{gk} \tag{16.3}$$

Then we subtract the median, so that the typical messenger has 0. **Example:** $d=-0.32$ means $2^{-0.32} = 0.80$. So 80 % of the messenger is left.

**2. How often does a site appear by chance?** There are $4^7 = 16{,}384$ [words of](../terms/k-mer.md) 7 letters. A 3' UTR with 635 letters has 629 places. If all letters were equally frequent, a given word would appear in $1-(1-1/16384)^{629} = 3.8\,\%$ of such UTRs. **So a site alone is weak proof: chance gives many.**

**3. Search with a second reason.** Long UTRs contain more words, and long UTRs may also change for other reasons. So for each word we fit

$$d_g = a + b\cdot[\text{word is in the 3' UTR of } g] + c\cdot\log(\text{length}_g) + \text{error} \tag{16.4}$$

The t value is $b$ divided by its uncertainty. We do this for all words at once: first remove from $d$ and from each word column what the length explains, then compare the rests.

**4. Compare two groups.** The Kolmogorov Smirnov test takes the largest vertical distance between two lines like those in Figure 2.

**5. How good is a prediction?** $r^2$ is the share of the differences between the messengers that the prediction explains: 0 is nothing, 1 is all.

### 16c: Can you trust the counts? Small RNA measured with a known answer

**1. Why ratios can be right when counts are wrong.** Let $a_g$ be the true amount of RNA $g$, and $e_g$ how well it is glued. The count is about

$$n_g \approx N \cdot \frac{a_g\, e_g}{\sum_k a_k\, e_k} \tag{16.5}$$

where $N$ is the number of reads. The factor $e_g$ is unknown and can be 1,000 times larger for one RNA than for another. But if we compare the **same** RNA in two samples, made with the **same** protocol, it cancels:

$$\frac{n_{gB}}{n_{gA}} \approx \frac{a_{gB}\, e_g}{a_{gA}\, e_g}\cdot c = \frac{a_{gB}}{a_{gA}}\cdot c \tag{16.6}$$

**Example:** an RNA has 100 units in A and 200 in B, and only 1 % is glued. We read 1 and 2. The counts are wrong, the ratio is right.

**2. The number $c$ is the same for all RNAs.** It contains the number of reads and the two sums. If a few RNAs go up strongly, they take reads away from all others. Then $c$ is less than 1, and RNAs that did not change seem to go down. **Example:** in A, ten RNAs have 100 reads each. In B, one of them is 11 times higher, and we read 1,000 in total again. The amounts are now $11 + 9 = 20$ parts, so each unchanged RNA gets 50 reads instead of 100. It looks like half.

**3. TMM finds $c$.** It calculates the log ratio of each RNA, throws away the highest and the lowest ones, and takes a weighted mean of the rest. This works when **most RNAs do not change** (Robinson and Oshlack, 2010).

## The steps, and where they come from

### 16a: MicroRNAs: from short reads to genes

| step | what happens | source |
|---|---|---|
| 1 cut the adapter | the read is longer than the RNA | Potla *et al.* 2021 |
| 2 count equal reads | one line for each sequence | Friedländer *et al.* 2012 |
| 3 map | find the place in the genome | Friedländer *et al.* 2012 |
| 4 fold | is there a hairpin? | Lorenz *et al.* 2011 |
| 5 and 6 find and score | miRDeep2 | Friedländer *et al.* 2012 |
| 7 the ends | how exact are the cuts? | Bartel 2018 |
| 8 two databases | miRBase and MirGeneDB | Kozomara *et al.* 2019; Fromm *et al.* 2022 |

### 16b: What does a microRNA do to its target genes?

| step | what happens | source |
|---|---|---|
| 1 fold changes | one experiment against the 16 others | our choice, explained below |
| 2 blind search | which word of 7 letters explains the change? | our own code |
| 3 a wrong start | one microRNA does not fit | Fromm *et al.* 2022 |
| 4 site types | 8mer, 7mer-m8, 7mer-A1, 6mer | Agarwal *et al.* 2015 |
| 5 number and place | two sites, sites in the coding part | Agarwal *et al.* 2015 |
| 6 surroundings | length, position, A and U | Agarwal *et al.* 2015 |
| 7 prediction | a linear model for new microRNAs | the idea of Agarwal *et al.* 2015 |

### 16c: Can you trust the counts? Small RNA measured with a known answer

| step | what happens | source |
|---|---|---|
| 1 equal pool | how far are the counts from the truth? | Fuchs *et al.* 2015; Giraldez *et al.* 2018 |
| 2 repeat | is the error always the same? | Giraldez *et al.* 2018 |
| 3 ratios | does the error cancel out? | Giraldez *et al.* 2018 |
| 4 twins | RNAs that share letters | our own check |
| 5 normalise | what if a few RNAs dominate? | Robinson and Oshlack 2010 |
| 6 test | edgeR against the truth | Robinson *et al.* 2010; Chen *et al.* 2016 |
| 7 mix protocols | what must not be done, and what can be done | Giraldez *et al.* 2018 |

## Diagnostics

### 16a: MicroRNAs: from short reads to genes

* [ ] The [adapter](../terms/adapter.md) sequence is known, and the share of reads with adapter is reported.
* [ ] The lengths have a [peak](../terms/peak.md) at 21 to 23 letters.
* [ ] The most frequent sequences without a place in the genome were looked at.
* [ ] New microRNAs have reads on both arms, with ends shifted by two letters.
* [ ] The version of the database is written down.

### 16b: What does a microRNA do to its target genes?

* [ ] The sequence and the start of the microRNA were checked in MirGeneDB.
* [ ] The 3' UTRs are those that your cells use.
* [ ] The site types are reported separately.
* [ ] The prediction is compared with measured changes, where there are any.
* [ ] A control with shuffled seeds was made.

### 16c: Can you trust the counts? Small RNA measured with a known answer

* [ ] The [library](../terms/library.md) kit and its adapters are named.
* [ ] All samples were made with the same kit, or each group has all kits.
* [ ] Only ratios of the same microRNA between samples are reported.
* [ ] The share of reads of the ten most frequent microRNAs is known.
* [ ] The size of the change is reported, not only the p value.
* [ ] Surprising microRNAs were checked for twins.

## What goes wrong

### 16a: MicroRNAs: from short reads to genes

* **To forget the adapter.** Then almost no read finds a place (exercise 1).
* **To believe a microRNA because it has many reads.** Pieces of other RNAs can have many reads too. Look for the star strand and for exact starts.
* **To use the default limits without reading them.** Here one known microRNA was lost because it is 26 letters long.
* **To give a genome with small letters to miRDeep2.** Convert it to capital letters first.
* **To take each entry of miRBase as proven.**

### 16b: What does a microRNA do to its target genes?

* **To take a list of predicted targets as facts.** Most lists contain hundreds of genes, and many of them hardly change.
* **To use the wrong start of the microRNA.** See miR-144.
* **To search with DNA letters in one list and RNA letters in the other.** U and T must be made equal first.
* **To test which pathways the targets belong to against all genes.** Long UTRs have more sites by chance. Compare with genes that are present in your cells and have a similar UTR length.
* **To forget the dose.** In this experiment a lot of microRNA was put into the cells. In a tissue the effect can be smaller.

### 16c: Can you trust the counts? Small RNA measured with a known answer

* **To compare different microRNAs by their counts.** The gluing step can change them 1,000-fold.
* **To trust a result because the repeats agree.** They share the same error.
* **To add samples from another study that used another kit.**
* **To use TMM without thinking.** Look at the plot of the changes first: is there a large group in the middle that does not change?
* **To count repeats of one tube as biological repeats.**
* **To forget relatives:** let-7a, let-7b and let-7c differ by one or two letters.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| C. elegans small RNA reads and one genome cluster, the miRDeep2 tutorial | github rajewsky-lab/mirdeep2 | GPL-3 |
| hairpins and mature sequences of all described microRNAs | miRBase 23.1 | CC0 |
| hand-checked hairpins of worm and human, mature sequences of human | MirGeneDB | CC0 |
| messengers of HeLa cells after 17 microRNA transfections, with annotation and sequences | GEO GSE140217, NCBI nuccore | open (GEO) |
| counts of synthetic small RNA pools with known amounts, 25 sets of laboratory and protocol | GEO GSE94584 and GSE94585 | open (GEO) |

## Sources

- Agarwal V, Bell GW, Nam JW, Bartel DP (2015). Predicting effective microRNA target sites in mammalian mRNAs. *eLife* 4. [doi](https://doi.org/10.7554/eLife.05005)
- Bartel DP (2018). Metazoan MicroRNAs. *Cell* 173:20-51. [doi](https://doi.org/10.1016/j.cell.2018.03.006)
- Chen Y, Lun AT, Smyth GK (2016). From reads to genes to pathways: [differential expression](../terms/differential-expression.md) analysis of RNA-Seq experiments using Rsubread and the edgeR quasi-likelihood pipeline. *F1000Research* 5:1438. [doi](https://doi.org/10.12688/f1000research.8987.2)
- Friedländer MR, Mackowiak SD, Li N, Chen W, Rajewsky N (2012). miRDeep2 accurately identifies known and hundreds of novel microRNA genes in seven animal clades. *Nucleic acids research* 40:37-52. [doi](https://doi.org/10.1093/nar/gkr688)
- Fromm B, et al. (2022). MirGeneDB 2.1: toward a complete sampling of all major animal phyla. *Nucleic acids research* 50:D204-D210. [doi](https://doi.org/10.1093/nar/gkab1101)
- Fuchs RT, Sun Z, Zhuang F, Robb GB (2015). Bias in ligation-based small RNA sequencing library construction is determined by adaptor and RNA structure. *PloS one* 10:e0126049. [doi](https://doi.org/10.1371/journal.pone.0126049)
- Giraldez MD, et al. (2018). Comprehensive multi-center assessment of small RNA-seq methods for quantitative miRNA profiling. *Nature biotechnology* 36:746-757. [doi](https://doi.org/10.1038/nbt.4183)
- Kozomara A, Birgaoanu M, Griffiths-Jones S (2019). miRBase: from microRNA sequences to function. *Nucleic acids research* 47:D155-D162. [doi](https://doi.org/10.1093/nar/gky1141)
- Lorenz R, et al. (2011). ViennaRNA Package 2.0. *Algorithms for molecular biology : AMB* 6:26. [doi](https://doi.org/10.1186/1748-7188-6-26)
- McGeary SE, et al. (2019). The biochemical basis of microRNA targeting efficacy. *Science (New York, N.Y.)* 366:eaav1741. [doi](https://doi.org/10.1126/science.aav1741)
- O'Brien J, Hayder H, Zayed Y, Peng C (2018). Overview of MicroRNA Biogenesis, Mechanisms of Actions, and Circulation. *Frontiers in endocrinology* 9:402. [doi](https://doi.org/10.3389/fendo.2018.00402)
- Potla P, Ali SA, Kapoor M (2021). A bioinformatics approach to microRNA-sequencing analysis. *Osteoarthritis and cartilage open* 3:100131. [doi](https://doi.org/10.1016/j.ocarto.2020.100131)
- Robinson MD, McCarthy DJ, Smyth GK (2010). edgeR: a Bioconductor package for differential expression analysis of digital gene expression data. *Bioinformatics (Oxford, England)* 26:139-140. [doi](https://doi.org/10.1093/bioinformatics/btp616)
- Robinson MD, Oshlack A (2010). A scaling normalization method for differential expression analysis of RNA-seq data. *Genome biology* 11:R25. [doi](https://doi.org/10.1186/gb-2010-11-3-r25)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 15: Isoforms, splicing and long-read RNA](topic-15-isoforms-splicing-and-long-read-rna.md) | Next: [Topic 17: Translation and RNA-binding proteins](topic-17-translation-and-rna-binding-proteins.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
