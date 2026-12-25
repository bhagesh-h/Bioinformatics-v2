# Topic 25: ATAC-seq

**Notebook:** `25a` [Python](../../modules/25_atacseq/25a_atacseq_from_reads_to_peaks.ipynb), `25b` [Python](../../modules/25_atacseq/25b_footprints.ipynb), `25c` [R](../../modules/25_atacseq/25c_differential_accessibility.Rmd), step 27 of 31 in the [reading order](../guide/reading-order.md).

## The question

- **25a, [ATAC-seq](../terms/atac-seq.md): from [reads](../terms/read.md) to open [chromatin](../terms/chromatin.md).** Which parts of the genome are open, so that proteins can reach the DNA? How do we get from the reads to a list of open places, and how do we know that the experiment worked?
- **25b, ATAC-seq: [footprints](../terms/footprint.md) of proteins.** A protein that sits on the DNA protects it from the enzyme [Tn5](../terms/tn5-transposase.md). This leaves a small hole in the cuts. Can we use these holes to tell *which* proteins are bound, and how they differ between two kinds of cells?
- **25c, ATAC-seq: what opens and closes? Comparing conditions.** We have ATAC-seq from cells with and without a treatment. Which places open or close? Which proteins are behind it? And how much does the answer depend on the way we scale the samples?

## The biology in one picture

![How ATAC-seq sees open chromatin](../../modules/25_atacseq/figures/Yan2020_fig3.jpg)

**Figure 1. From cuts to [peaks](../terms/peak.md).** (A) Grey balls are [nucleosomes](../terms/nucleosome.md), light blue shapes are Tn5, the hexagon is a [transcription factor](../terms/transcription-factor.md). Below: the bars count the cuts. Fragments (black, with an [adapter](../terms/adapter.md) at each end) are short where no nucleosome is in between (NFR, "nucleosome-free region"), and longer when they span one nucleosome. (B) A real place in the genome. Orange: the signal. Red, blue and black: the peaks and footprints that different programs find. The box on the right shows a trick that we use in step 7: move each read end outwards, then make it longer, so that the cut lies in the middle. (C) With peaks and [motifs](../terms/motif.md) together one can guess which factor controls which gene.

**What to take from it:** in [ChIP-seq](../terms/chip-seq.md) the *middle* of the fragment is interesting, because the protein sits there. In ATAC-seq it is the *ends*, because Tn5 cut there. Look at the third peak in (A): under the transcription factor there is a small valley. This is a footprint, the topic of part b.

*Source: Fig. 3 of Yan et al. (2020), Genome Biology 21:22, [10.1186/s13059-020-1929-3](https://doi.org/10.1186/s13059-020-1929-3). CC BY.*

## Key equations

### 25a: ATAC-seq: from reads to open chromatin

**The place of the cut.** Tn5 works as a pair. The two halves cut the two strands 9 bases apart. Later the gap is filled, so these 9 bases exist twice: at the end of the left fragment and at the start of the right one. If the right fragment starts at base $s$, the shared bases are $s, s+1, \dots, s+8$, and the middle is

$$\text{cut} = s + 4 \tag{25.1}$$

The left fragment ends with base $s+8$. In BED files the end is the first base *after* the fragment, so $e = s + 9$, and the same middle is

$$\text{cut} = e - 5 \tag{25.2}$$

This is the famous "+4 and -5". In step 5 we see the 9 bases in the data.

**Example.** A fragment covers the bases 1,000 to 1,079, so $s = 1000$ and $e = 1080$. Its cuts are at 1,004 and 1,075.

**TSS [enrichment](../terms/enrichment.md).** We put all gene starts on top of each other and count the cuts at each distance $d$. With $c(d)$ for these counts, and "edges" for the outer 100 bases on both sides (1,900 to 2,000 bases away):

$$\text{enrichment}(d) = \frac{c(d)}{\text{mean of } c \text{ at the edges}} \tag{25.3}$$

The score is the highest value, after smoothing over 51 bases. **Example** from our data: at the edges there are 2.37 cuts per base, at the top about 21. The score is $21 / 2.37 = 8.9$.

**Peaks.** MACS3 asks: how likely is such a pile of cuts by chance? It uses the [Poisson](../terms/poisson-distribution.md) distribution, as in module 24a. **Example:** we have 134,480 cuts on 39.2 million bases. Each one is made 150 bases wide. So on average $\lambda = 134{,}480 \cdot 150 / 39{,}159{,}782 = 0.52$ cuts cover a base. A pile of 5 or more then has a probability of about 0.0002.

### 25b: ATAC-seq: footprints of proteins

**The taste of the enzyme.** We look at the 25 letters around each cut. For neighbouring letters $x_i, x_{i+1}$ at place $i$ we count how often they occur at cuts ($p$) and 100 bases away ($q$). The bias score of a place adds up over all positions:

$$b = \log_2 \frac{p(x_0)}{q(x_0)} + \sum_{i} \log_2 \frac{p(x_{i+1} \mid x_i)}{q(x_{i+1} \mid x_i)} \tag{25.4}$$

Pairs of letters are used and not single letters, because [neighbours](../terms/neighbour-graph.md) depend on each other. A score of $b = 1$ means: twice as likely to be cut.

**Expected cuts.** Take a window of 101 bases around the place $j$, with $N_j$ cuts in it. If only the taste mattered, the place would get this share of them:

$$E_j = N_j \cdot \frac{2^{b_j}}{\sum_{k \in \text{window}} 2^{b_k}} \tag{25.5}$$

The corrected signal is observed minus expected. **Example:** 200 cuts in the window. The place has $2^{b} = 4$, and the sum over the window is 100. Then $E = 200 \cdot 4 / 100 = 8$. If we see 3 cuts, the corrected value is $3 - 8 = -5$. Something protects this base.

**The footprint score** of TOBIAS, for a middle part of width $w$ and two flanks of width $f$, uses the corrected signal $s$:

$$\text{score} = \underbrace{\text{mean of the positive values of } s \text{ in the flanks}}_{\text{how open}} - \underbrace{\text{mean of the negative values of } s \text{ in the middle}}_{\text{how deep}} \tag{25.6}$$

All widths $w$ from 20 to 50 and $f$ from 10 to 30 bases are tried, and the best score counts. (In both means, values with the wrong sign count as zero.)

**How good is a score?** We use the area under the ROC curve (AUC). Take one bound and one unbound place at random. The AUC is the chance that the bound one has the higher score. 0.5 is guessing, 1 is perfect.

### 25c: ATAC-seq: what opens and closes? Comparing conditions

**The problem.** Sample B has 20 million reads, sample A has 10 million. So we must divide by something. But by what?

| divide by | this assumes that |
|---|---|
| all reads of the sample | the share of reads in peaks can really differ between conditions |
| reads in peaks | the sum over all peaks is the same in both |
| TMM factor | most peaks do not change |
| loess curve | most peaks do not change, *at every signal strength* |

**TMM** ([trimmed](../terms/trimming.md) mean of M-values) compares each sample with a reference sample. For each peak it takes the change $M$ and the mean signal $A$:

$$M = \log_2 \frac{x / n_x}{y / n_y}, \qquad A = \frac{1}{2} \log_2 \left( \frac{x}{n_x} \cdot \frac{y}{n_y} \right) \tag{25.7}$$

Here $x, y$ are the counts of the peak and $n_x, n_y$ the sums of all peaks. The highest and lowest 30 % of $M$ and 5 % of $A$ are thrown away. The factor is $2$ to the power of the weighted mean of the remaining $M$.

**Example.** Four peaks have the counts 100, 100, 100, 900 in A and 200, 200, 200, 900 in B. Is B just sequenced deeper, and the last peak closes? Or do the first three really open? The numbers cannot tell. Exercise 1 shows both answers.

**A loess curve** goes one step further. It draws a smooth line through the plot of $M$ against $A$ and subtracts it. Each signal strength gets its own factor.

![Eight analyses of the same data](../../modules/25_atacseq/figures/Reske2020_fig1.jpg)

**Figure 2. The same data, eight answers.** Each panel shows the same ATAC-seq experiment: mouse cells in which a protein that moves nucleosomes (ARID1A) was damaged, together with a cancer gene. Each dot is a place. Across: signal strength. Up: change. Red: significant. Look at III and IV. The test is the same, only the scaling is different: TMM in III, loess in IV.

**What to take from it:** in III the whole cloud sits above zero, in IV it is flat. Is the upward shift biology or a technical fault? The picture does not say.

*Source: Fig. 1 of Reske et al. (2020), Epigenetics & Chromatin 13:22, [10.1186/s13072-020-00342-y](https://doi.org/10.1186/s13072-020-00342-y). CC BY.*

![Numbers for the eight analyses](../../modules/25_atacseq/figures/Reske2020_fig2.jpg)

**Figure 3. How different the lists are.** (a) Number of places that open (red) or close (blue) in the eight analyses, on a logarithmic scale. (b) Share near gene starts (purple) and far away (yellow). (c) Near gene starts: share that opens or closes. (d) How many genes are found by how many of the analyses. (e) Groups of genes that come out.

**What to take from it:** approach III finds 20,094 opening places, IV finds 210. No gene was found by all eight, see (d).

*Source: Fig. 2 of Reske et al. (2020), Epigenetics & Chromatin 13:22, [10.1186/s13072-020-00342-y](https://doi.org/10.1186/s13072-020-00342-y). CC BY.*

**Motif activity** (`chromVAR`, Schep *et al.*, 2017). A single peak has few reads. But all peaks with the same motif together have many. For sample $j$ and the peaks $i$ with motif $m$:

$$\text{raw}_{mj} = \frac{\text{reads in these peaks} - \text{expected reads}}{\text{expected reads}} \tag{25.8}$$

"Expected" means: this sample has the same share of its reads in these peaks as all samples together. Samples also differ in how well they read GC-rich or very open places. So the same is done for 50 sets of *other* peaks with the same [GC content](../terms/gc-content.md) and the same mean signal. Their mean is subtracted. The result is the **corrected deviation**.

**Example** from step 7: in one treated sample the peaks with an IRF1 motif have 4.0 % more reads than expected. The [background](../terms/background.md) sets have 2.4 % fewer. The corrected value is $0.040 - (-0.024) = 0.064$ (0.065 without rounding).

## The steps, and where they come from

### 25a: ATAC-seq: from reads to open chromatin

![Steps of an ATAC-seq analysis](../../modules/25_atacseq/figures/Yan2020_fig2.jpg)

**Figure 3. The whole way.** Orange: before the peaks (quality, [alignment](../terms/alignment.md), cleaning, shifting). Blue: peak calling. Pink: what can be done with the peaks. Green: together with other data.

**What to take from it:** this notebook does the orange and the blue boxes. Parts b and c do most of the pink ones.

*Source: Fig. 2 of Yan et al. (2020), Genome Biology 21:22, [10.1186/s13059-020-1929-3](https://doi.org/10.1186/s13059-020-1929-3). CC BY.*

| step | what happens | source |
|---|---|---|
| 1 trim | short fragments end in the adapter, cut it off | Grandi *et al.* 2022 |
| 2 align | find the place of each pair | Yan *et al.* 2020 |
| 3 clean | remove mitochondria, unclear places, duplicates, the blacklist | Yan *et al.* 2020, Amemiya *et al.* 2019 |
| 4 fragment lengths | do we see nucleosomes? | Buenrostro *et al.* 2013 |
| 5 the shift | why +4 and -5 | Buenrostro *et al.* 2013 |
| 6 gene starts | the TSS enrichment score | Grandi *et al.* 2022 |
| 7 peaks | MACS3 with the shift trick, compared with ENCODE | Zhang *et al.* 2008, Grandi *et al.* 2022 |
| 8 depth | how many reads are enough? | Yan *et al.* 2020 |

### 25b: ATAC-seq: footprints of proteins

| step | what happens | source |
|---|---|---|
| 1 look at the data | quality of the two samples, peaks | Yan *et al.* 2020 |
| 2 the taste of Tn5 | which letters does the enzyme like? | Bentsen *et al.* 2020 |
| 3 expected cuts | share the cuts of a window by the taste alone | Bentsen *et al.* 2020 |
| 4 CTCF | average over all places, bound and not bound | Buenrostro *et al.* 2013 |
| 5 TOBIAS | the program, and the score by hand | Bentsen *et al.* 2020 |
| 6 test | does the score find the places of the ChIP-seq? | |
| 7 two cell types | which factors change? | Bentsen *et al.* 2020 |
| 8 depth | how many reads does a footprint need? | Yan *et al.* 2020 |

### 25c: ATAC-seq: what opens and closes? Comparing conditions

| step | what happens | source |
|---|---|---|
| 1 data and quality | reads in peaks, mitochondria, map of the samples | Alasoo *et al.* 2018 |
| 2 TMM by hand | one number per sample | Robinson and Oshlack 2010 |
| 3 four ways to scale | what changes in the result? | Reske *et al.* 2020 |
| 4 check in other donors | do the changes come again? | |
| 5 planted changes | which way is right, and when? | idea from Reske *et al.* 2020 |
| 6 genes | what is near the places that open? | |
| 7 motif activity | which proteins are behind it? | Schep *et al.* 2017 |

## Diagnostics

### 25a: ATAC-seq: from reads to open chromatin

* [ ] Adapters (Nextera: `CTGTCTCTTATACACATCT`) were removed.
* [ ] The share of mitochondrial reads is written down.
* [ ] [Duplicates](../terms/duplicate.md), reads with low [mapping quality](../terms/mapping-quality.md) and the [blacklist](../terms/blacklist.md) were removed.
* [ ] Fragment lengths and TSS enrichment were plotted for every sample.
* [ ] Cuts were shifted once, by +4 and -5.
* [ ] Peaks were called on cuts, with the settings written down.
* [ ] The depth fits the question.

### 25b: ATAC-seq: footprints of proteins

* [ ] The depth is near 200 million mapped reads, or footprints are only used as averages.
* [ ] The bias was learned outside the peaks.
* [ ] Observed, expected and corrected cuts were plotted for the important motifs.
* [ ] At least one factor was checked with ChIP-seq or [CUT&RUN](../terms/cutandrun-and-cutandtag.md).
* [ ] Changes between conditions come from several samples per group.
* [ ] The genes of the reported factors are switched on in these cells.

### 25c: ATAC-seq: what opens and closes? Comparing conditions

* [ ] One list of peaks for all samples.
* [ ] Reads in peaks, mitochondrial share and a map of the samples were looked at.
* [ ] The plot of change against signal was made.
* [ ] At least two ways of scaling were compared, and the choice is explained.
* [ ] Donor or [batch](../terms/batch-effect.md) is in the model.
* [ ] The size of the change is reported, not only the [FDR](../terms/false-discovery-rate.md).
* [ ] Motif results name families, not single proteins.

## What goes wrong

### 25a: ATAC-seq: from reads to open chromatin

* **No trimming.** Almost all fragments shorter than the read are lost (exercise 2). In ATAC-seq this is a large part.
* **To align only to a part of the genome.** We did it here to keep the download small. Do not copy this.
* **To shift twice.** Some tools do +4 and -5 on their own. Look it up first.
* **To use the ChIP-seq settings.** There is no input sample, and MACS3 would move the reads *towards* each other. This is wrong for cuts.
* **To judge a sample by the bumps alone.** Grandi *et al.* (2022) show good samples without clear bumps. The TSS score is the better sign.
* **To stop at a peak list.** With few reads it is always incomplete.

### 25b: ATAC-seq: footprints of proteins

* **No bias correction.** Each motif has its own letters, so each has its own false pattern.
* **To trust a single footprint.** Averages over hundreds of places look clear (step 4). A single place is noisy (step 6).
* **To name the protein.** You see a motif, not a protein.
* **Too few reads**, see step 8.
* **To forget the number of copies.** K562 is a cancer cell line with changed chromosomes (Lieberman-Aiden *et al.*, 2009). A region with more copies gets more cuts without being more open.
* **To shift the reads twice** or not at all (exercise 3).

### 25c: ATAC-seq: what opens and closes? Comparing conditions

* **To compare peak lists** ("only in A"). Count all samples at one common list.
* **To use one scaling without looking at the plot.**
* **To forget the pairs.** With samples from the same donors, put the donor into the model (exercise 2).
* **To correct a real effect away.** Loess and quantile [normalisation](../terms/normalisation.md) are strong tools. They can remove biology (experiment 1).
* **To name one protein from a motif.** Look at which gene of the family is expressed.
* **Technical groups.** If all treated samples were made on another day, no method can help.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| CTCF ChIP-seq, two replicates and input, chr20-22 | ENCODE ENCSR000DZN, control ENCSR000EYX | open (ENCODE) |
| ATAC-seq of 50,000 GM12878 cells, enriched for chr22 | SRA SRR891268, Zenodo 3862793 | CC BY 4.0 (Zenodo) |
| Deep ATAC-seq of GM12878 and K562, first replicate, chr20, and the GM12878 peak list | ENCODE ENCSR637XSC, ENCSR868FGK | open (ENCODE) |
| ATAC-seq counts of 145 macrophage samples in four conditions | Zenodo 1188300 | CC BY 4.0 |

## Sources

- Alasoo K, et al. (2018). Shared genetic effects on chromatin and gene expression indicate a role for [enhancer](../terms/enhancer.md) priming in immune response. *Nature genetics* 50:424-431. [doi](https://doi.org/10.1038/s41588-018-0046-7)
- Amemiya HM, Kundaje A, Boyle AP (2019). The ENCODE Blacklist: Identification of Problematic Regions of the Genome. *Scientific reports* 9:9354. [doi](https://doi.org/10.1038/s41598-019-45839-z)
- Bentsen M, et al. (2020). ATAC-seq footprinting unravels kinetics of transcription factor binding during zygotic genome activation. *Nature communications* 11:4267. [doi](https://doi.org/10.1038/s41467-020-18035-1)
- Buenrostro JD, Giresi PG, Zaba LC, Chang HY, Greenleaf WJ (2013). Transposition of native chromatin for fast and sensitive epigenomic profiling of open chromatin, DNA-binding proteins and nucleosome position. *Nature methods* 10:1213-1218. [doi](https://doi.org/10.1038/nmeth.2688)
- Buenrostro JD, Wu B, Chang HY, Greenleaf WJ (2015). ATAC-seq: A Method for Assaying Chromatin Accessibility Genome-Wide. *Current protocols in molecular biology* 109:21.29.1-21.29.9. [doi](https://doi.org/10.1002/0471142727.mb2129s109)
- Corces MR, et al. (2017). An improved ATAC-seq protocol reduces background and enables interrogation of frozen tissues. *Nature methods* 14:959-962. [doi](https://doi.org/10.1038/nmeth.4396)
- ENCODE Project Consortium (2012). An integrated encyclopedia of DNA elements in the human genome. *Nature* 489:57-74. [doi](https://doi.org/10.1038/nature11247)
- Grandi FC, Modi H, Kampman L, Corces MR (2022). Chromatin accessibility profiling by ATAC-seq. *Nature protocols* 17:1518-1552. [doi](https://doi.org/10.1038/s41596-022-00692-9)
- Heinz S, et al. (2010). Simple combinations of lineage-determining transcription factors prime cis-regulatory elements required for macrophage and B cell identities. *Molecular cell* 38:576-589. [doi](https://doi.org/10.1016/j.molcel.2010.05.004)
- Lieberman-Aiden E, et al. (2009). Comprehensive mapping of long-range interactions reveals folding principles of the human genome. *Science (New York, N.Y.)* 326:289-293. [doi](https://doi.org/10.1126/science.1181369)
- Lun AT, Smyth GK (2016). csaw: a Bioconductor package for differential binding analysis of ChIP-seq data using sliding windows. *Nucleic acids research* 44:e45. [doi](https://doi.org/10.1093/nar/gkv1191)
- Michalska A, Blaszczyk K, Wesoly J, Bluyssen HAR (2018). A Positive Feedback Amplifier Circuit That Regulates Interferon (IFN)-Stimulated Gene Expression and Controls Type I and Type II IFN Responses. *Frontiers in immunology* 9:1135. [doi](https://doi.org/10.3389/fimmu.2018.01135)
- Moore JE, et al. (2026). An expanded registry of candidate cis-regulatory elements. *Nature*. [doi](https://doi.org/10.1038/s41586-025-09909-9)
- Rauluseviciute I, et al. (2024). JASPAR 2024: 20th anniversary of the open-access database of transcription factor binding profiles. *Nucleic acids research* 52:D174-D182. [doi](https://doi.org/10.1093/nar/gkad1059)
- Reske JJ, Wilson MR, Chandler RL (2020). ATAC-seq normalization method can significantly affect differential accessibility analysis and interpretation. *Epigenetics & chromatin* 13:22. [doi](https://doi.org/10.1186/s13072-020-00342-y)
- Robinson MD, McCarthy DJ, Smyth GK (2010). edgeR: a Bioconductor package for [differential expression](../terms/differential-expression.md) analysis of digital gene expression data. *Bioinformatics (Oxford, England)* 26:139-140. [doi](https://doi.org/10.1093/bioinformatics/btp616)
- Robinson MD, Oshlack A (2010). A scaling normalization method for differential expression analysis of RNA-seq data. *Genome biology* 11:R25. [doi](https://doi.org/10.1186/gb-2010-11-3-r25)
- Schep AN, Wu B, Buenrostro JD, Greenleaf WJ (2017). chromVAR: inferring transcription-factor-associated accessibility from single-cell epigenomic data. *Nature methods* 14:975-978. [doi](https://doi.org/10.1038/nmeth.4401)
- Yan F, Powell DR, Curtis DJ, Wong NC (2020). From reads to insight: a hitchhiker's guide to ATAC-seq data analysis. *Genome biology* 21:22. [doi](https://doi.org/10.1186/s13059-020-1929-3)
- Zhang Y, et al. (2008). Model-based analysis of ChIP-Seq (MACS). *Genome biology* 9:R137. [doi](https://doi.org/10.1186/gb-2008-9-9-r137)
- Zhao E, et al. (2021). Spatial transcriptomics at subspot resolution with BayesSpace. *Nature biotechnology* 39:1375-1384. [doi](https://doi.org/10.1038/s41587-021-00935-2)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 24: ChIP-seq, CUT&RUN and CUT&Tag](topic-24-chip-seq-cutandrun-and-cutandtag.md) | Next: [Topic 26: DNA methylation](topic-26-dna-methylation.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
