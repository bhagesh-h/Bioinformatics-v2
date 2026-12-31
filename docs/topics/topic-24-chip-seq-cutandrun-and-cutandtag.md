# Topic 24: ChIP-seq, CUT&RUN and CUT&Tag

**Notebook:** `24a` [Python](../../modules/24_chipseq_cutandrun_cutandtag/24a_chipseq_from_reads_to_peaks.ipynb), `24b` [Python](../../modules/24_chipseq_cutandrun_cutandtag/24b_cutandrun.ipynb), `24c` [R](../../modules/24_chipseq_cutandrun_cutandtag/24c_differential_binding.Rmd), step 29 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **24a, [ChIP-seq](../terms/chip-seq.md): from [reads](../terms/read.md) to [peaks](../terms/peak.md).** At which places in the genome does a protein sit? And how sure can we be?
- **24b, [CUT&RUN](../terms/cutandrun-and-cutandtag.md) and CUT&Tag: peaks when there is almost no [background](../terms/background.md).** Newer methods cut out only the DNA next to the protein. What changes in the data, and how do we find peaks then?
- **24c, Does a protein bind differently? Differential binding.** We have peaks from several samples. At which places does the protein bind more strongly in one condition than in the other?

## The biology in one picture

![What a good ChIP-seq looks like](../../modules/24_chipseq_cutandrun_cutandtag/figures/Landt2012_fig4.jpg)

**Figure 1. Signs of quality.** (A) Reads on the plus strand (red) and minus strand (blue) around a site. Top: a normal peak, with reads at many positions. Below: a peak of low complexity, where a few pieces were copied many times. (B) Known switches of muscle genes have weak and strong signals, so weak peaks can matter. (C) Each point is an experiment: number of regions found against the share of reads in them ([FRiP](../terms/frip.md)). (D) The two strands are moved over each other by $k$ bases. In a good experiment they fit at one distance. (E) The fit for each distance: one peak at the length of the DNA pieces, and a "phantom" peak at the length of the reads. (F) A better fit goes with a higher FRiP. (G) A good, a medium and a failed experiment, and how the two numbers NSC and RSC are made.

**What to take from it:** look at A and D. We sequence only the *ends* of the pieces. So a binding site has a hill of plus reads on its left and a hill of minus reads on its right. The distance between them is the length of the DNA pieces. Noise has no such pair of hills.

*Source: Figure 4 of Landt et al. (2012), Genome Research 22:1813, [10.1101/gr.136184.111](https://doi.org/10.1101/gr.136184.111). CC BY-NC.*

## Key equations

### 24a: ChIP-seq: from reads to peaks

**The shift.** Let $x_i$ be 1 if a plus read starts at base $i$, and $y_i$ the same for minus reads. The cross-correlation is $c(k) = \mathrm{cor}(x_i, y_{i+k})$. It is highest at the length of the DNA pieces. Two numbers come from it:

$$\mathrm{NSC} = \frac{c(\text{piece length})}{\min c}, \qquad \mathrm{RSC} = \frac{c(\text{piece length}) - \min c}{c(\text{read length}) - \min c} \tag{24.1}$$

ENCODE repeats an experiment if NSC is under 1.05 or RSC under 0.8 (Landt *et al.*, 2012).

**The peak test** (Zhang *et al.*, 2008). Each read is made as long as the DNA pieces ($d$). Then we count how many pieces cover each base. If reads fell at random, this count would follow a [Poisson](../terms/poisson-distribution.md) distribution with mean $\lambda$. For the whole genome $\lambda_{BG} = N d / G$, with $N$ reads and $G$ bases. But the background is not the same everywhere. So MACS looks at the input around each base, and takes the worst case:

$$\lambda = \max(\lambda_{BG},\ \lambda_{d},\ \lambda_{1\,\mathrm{kb}},\ \lambda_{10\,\mathrm{kb}}), \qquad p = P(X > \text{count} \mid \lambda) \tag{24.2}$$

**Example.** At a base we expect $\lambda = 3$ pieces and see 69. The probability of this by chance is about $10^{-67}$. If a neighbouring region of the input were high and gave $\lambda = 30$, the same 69 pieces would have only $p \approx 10^{-9}$.

**The [motif](../terms/motif.md) as a score.** For each position $j$ of the motif we know how often each letter occurs, $p_{bj}$. The score of a sequence is the sum of $\log_2 (p_{bj} / q_b)$ over its letters, where $q_b$ is the share of this letter in the genome. A score of 13 means: this sequence is $2^{13} = 8192$ times more likely under the motif than by chance.

**IDR, the irreproducible discovery rate** (Li *et al.*, 2011). Rank the peaks in both [replicates](../terms/replicate.md). Real peaks have similar ranks, noise has not. The method describes the pairs of ranks as a mixture of two clouds:

* **real:** a cloud with a higher mean $\mu$, spread $\sigma$ and correlation $\rho$;
* **noise:** a cloud around 0 without correlation.

For each peak we get the probability that it belongs to the noise. The IDR of a list is the mean of these probabilities. An IDR of 5 % means: about 5 % of the list are not [reproducible](../terms/reproducibility.md). It is like the [FDR](../terms/false-discovery-rate.md), but it needs no model of the background, only two replicates.

![IDR for a good and a bad pair of replicates](../../modules/24_chipseq_cutandrun_cutandtag/figures/Landt2012_fig6.jpg)

**Figure 2. How IDR looks.** Top (A to C): two good replicates of the protein RAD21. A: signal in one against the other. B: the same with ranks. Black peaks [pass](../terms/circular-consensus.md) an IDR of 1 %. C: IDR against the number of peaks: it stays low for about 20,000 peaks and then rises. Bottom (D to F): two bad replicates of SPT20. Almost no peak passes.

**What to take from it:** look at B and E. In B the black points lie along the diagonal: a strong peak in one replicate is strong in the other. In E there is no diagonal. Both experiments gave thousands of peaks, but only one of them is worth something.

*Source: Figure 6 of Landt et al. (2012), Genome Research 22:1813, [10.1101/gr.136184.111](https://doi.org/10.1101/gr.136184.111). CC BY-NC.*

### 24b: CUT&RUN and CUT&Tag: peaks when there is almost no background

**Why not a Poisson model as in part a?** It needs a background to compare with. Here most of the genome has *no read at all*. Then $\lambda$ is close to 0, and one or two stray reads already look like a wonder. SEACR (Meers *et al.*, 2019) uses no model. It asks the control.

![How SEACR works](../../modules/24_chipseq_cutandrun_cutandtag/figures/Meers2019_fig1.jpg)

**Figure 3. The idea of SEACR.** a, left: signal of the target (blue) and of the IgG control. Touching pieces form **blocks** (red and yellow brackets). Right: for each possible limit, the share of blocks above it. The best limit is where the target is most ahead of IgG. Lower left: only blocks above the limit stay, and those that overlap with an IgG block are removed. b: how good the ranking of peaks is with more and more reads (higher is better), for SEACR and two other programs.

**What to take from it:** the control decides twice. It sets the limit, and it removes places where IgG is high too.

*Source: Fig. 1 of Meers et al. (2019), Epigenetics & Chromatin 12:42, [10.1186/s13072-019-0287-4](https://doi.org/10.1186/s13072-019-0287-4). CC BY.*

**The signal of a block** is the area under it: height times length, summed up. A wide low block can have the same signal as a narrow high one.

**The limit.** For a limit $x$ let $T(x)$ be the number of target blocks with more signal, and $C(x)$ the same for the control, after scaling. SEACR takes the $x$ with the largest

$$F(x) = \frac{T(x)}{T(x) + C(x)} \tag{24.3}$$

This is the **stringent** limit. $1 - F$ is an estimate for the share of false blocks. **Example** from our data: above the limit there are 782 blocks in [CTCF](../terms/ctcf.md) and 4 in IgG. $F = 782 / 786 = 0.995$, so about 0.5 % may be false. The **relaxed** limit is lower. It lies halfway between the best limit and the "knee" of the curve.

**Scaling.** The two samples have different numbers of reads. SEACR compares the weak blocks of both, finds the most common signal in each, and multiplies IgG so that they are equal.

![SEACR against other programs](../../modules/24_chipseq_cutandrun_cutandtag/figures/Meers2019_fig2.jpg)

**Figure 4. A test with a known answer.** a: the two limits. b: peaks for the proteins Sox2 and FoxA2. Stem cells (hESC) have Sox2 but no FoxA2. Endoderm cells have FoxA2 but no Sox2. So every peak in the wrong cell is false.

**What to take from it:** SEACR (stringent) finds 17,523 and 6,083 peaks in the right cells, and 1 and 2 in the wrong ones. MACS2 finds 10,728 and 7,386 in the right cells, but 858 and 695 in the wrong ones.

*Source: Fig. 2 of Meers et al. (2019), Epigenetics & Chromatin 12:42, [10.1186/s13072-019-0287-4](https://doi.org/10.1186/s13072-019-0287-4). CC BY.*

### 24c: Does a protein bind differently? Differential binding

**The model.** The count $K_{ij}$ at place $i$ in sample $j$ follows a [negative binomial](../terms/negative-binomial-distribution.md) distribution (module 14):

$$K_{ij} \sim \mathrm{NB}(s_j\, q_{ij}, \alpha_i), \qquad \log_2 q_{ij} = \beta_0 + \beta_\text{cell line} + \beta_\text{condition} \tag{24.4}$$

$s_j$ is the **[size factor](../terms/library-size.md)** of the sample. It says what "the same amount" means. This small number decides more than the test.

**Two ways to get it:**

* **all reads:** $s_j$ is the total number of reads. Most reads lie outside the peaks, so the binding hardly changes this number;
* **median of ratios:** for each place, divide the count by the mean of this place. $s_j$ is the median of these ratios. This is the usual way for RNA-seq. It assumes that **most places do not change**.

**Example.** Four places have 100 reads each in sample A. In sample B, three of them lose half of their binding: 50, 50, 50, 100. Both samples have 10 million reads in total.

| | place 1 | place 2 | place 3 | place 4 |
|---|---:|---:|---:|---:|
| B / A, all reads | 0.5 | 0.5 | 0.5 | 1 |
| median of the ratios | 0.5 | | | |
| B / A, after the median | 1 | 1 | 1 | **2** |

After the second way, the three places that lose binding look unchanged, and the one that did not change looks twice as strong. **The result is turned around.**

## The steps, and where they come from

### 24a: ChIP-seq: from reads to peaks

| step | what happens | source |
|---|---|---|
| 1 clean the reads | mapping quality, duplicates, blacklist | Landt *et al.* 2012, Amemiya *et al.* 2019 |
| 2 did it work? | cross-correlation, NSC, RSC | Landt *et al.* 2012 |
| 3 peaks | local Poisson model, by hand and with `macs3` | Zhang *et al.* 2008 |
| 4 is the motif there? | scan with a known motif, search without one | Rauluseviciute *et al.* 2024, Bailey *et al.* 2015 |
| 5 do the replicates agree? | IDR, by hand and with `idr` | Li *et al.* 2011 |
| 6 compare with ENCODE | overlap of the peaks | ENCODE Project Consortium 2020 |
| 7 what if the control is missing? | input against input, no input, no blacklist | Zhang *et al.* 2008 |
| 8 how many reads? | throw reads away | Landt *et al.* 2012 |

### 24b: CUT&RUN and CUT&Tag: peaks when there is almost no background

| step | what happens | source |
|---|---|---|
| 1 look at the signal | how much of the genome is empty? | |
| 2 blocks | touching pieces are joined | Meers *et al.* 2019 |
| 3 the limit | from the IgG control, by hand | Meers *et al.* 2019 |
| 4 SEACR | the program, compared with the published output | Meers *et al.* 2019 |
| 5 the motif | is this really CTCF, is it the right genome, and where does the signal lie? | Rauluseviciute *et al.* 2024, Skene and Henikoff 2017 |
| 6 other settings | swap, no control, no scaling | |

### 24c: Does a protein bind differently? Differential binding

| step | what happens | source |
|---|---|---|
| 1 one list of places | peaks of all samples are joined, reads are counted | `DiffBind`, Ross-Innes *et al.* 2012 |
| 2 look at the samples | what makes them different? | |
| 3 the test | one factor, two factors, by hand and with `DiffBind` | `DiffBind` guide, Love *et al.* 2014 |
| 4 which samples decide? | mixed labels | |
| 5 the ruler | how a wrong normalisation turns the result around | Lun and Smyth 2016 |
| 6 a known answer | fulvestrant and fly chromatin | Guertin *et al.* 2018 |
| 7 where are these places? | distance to genes | Yu *et al.* 2015 † |

† We could not open this paper. We use the program that belongs to it.

## Diagnostics

### 24a: ChIP-seq: from reads to peaks

* [ ] The antibody was tested, and the test is documented.
* [ ] There are at least two replicates, and an input that is as deep as the ChIP.
* [ ] NRF, NSC, RSC and FRiP are reported.
* [ ] [Duplicates](../terms/duplicate.md) and [blacklist](../terms/blacklist.md) regions were removed.
* [ ] The final list comes from IDR or another rule that uses both replicates.
* [ ] The known motif is in the peaks and not next to them.
* [ ] Program versions, genome size and limits are written down.

### 24b: CUT&RUN and CUT&Tag: peaks when there is almost no background

* [ ] An IgG control was made in the same way and in the same run.
* [ ] Length of the pieces was looked at. Short and long pieces were separated for [transcription factors](../terms/transcription-factor.md).
* [ ] The version of the genome is written next to the data.
* [ ] The limit (stringent or relaxed) and the scaling are written down.
* [ ] The swap finds (almost) nothing.
* [ ] The motif, or known places of the histone mark, are in the peaks.

### 24c: Does a protein bind differently? Differential binding

* [ ] All samples were counted at the same list of places.
* [ ] Reads, FRiP and a map of the samples were looked at.
* [ ] Known groups (cell line, [batch](../terms/batch-effect.md), patient) are in the model, and the table of groups was checked.
* [ ] The [normalisation](../terms/normalisation.md) is written down, and a second one was tried.
* [ ] If binding can change everywhere: a [spike-in](../terms/spike-in.md) or a protein that does not change.
* [ ] Positions are compared with random places.

## What goes wrong

### 24a: ChIP-seq: from reads to peaks

* **No input, or a small one.** The first gives false peaks, the second hides real ones.
* **To call a peak list "all binding sites".** The number of peaks depends on the number of reads and on the limit.
* **To join the replicates and call the peaks once.** Then you cannot see that one replicate has failed. Look at both, then use IDR.
* **To forget the blacklist** when you compare experiments.
* **To use the settings for sharp peaks for wide histone marks.**
* **To believe a peak without a motif is false.** The protein can be held by another protein.

### 24b: CUT&RUN and CUT&Tag: peaks when there is almost no background

* **To use `macs3` with the settings for ChIP-seq.** With almost no background it can find too many peaks. If you use it, compare with IgG.
* **To give SEACR single reads.** It wants whole pieces from read pairs.
* **To remove duplicates without thinking.** When there are few cells and an enzyme that likes certain places, different pieces can have the same ends. Look at the number first.
* **To forget the scaling**, or to scale twice (with a spike-in *and* `norm`).
* **To read open DNA as a result in CUT&Tag.** Compare with [ATAC-seq](../terms/atac-seq.md) (module 25) and with IgG.

### 24c: Does a protein bind differently? Differential binding

* **To compare two lists of peaks** ("in A but not in B"). A place just above and just below the limit looks like a difference. Count and test instead.
* **To take the normalisation from RNA-seq without thinking.** If a drug or a mutation can change the binding everywhere, plan a spike-in before the experiment.
* **To forget that all samples of one group come from one cell line.** Then the result is about that cell line.
* **Peaks found with the same samples as the test.** Use one list for all samples, which was made without looking at the groups.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| CTCF ChIP-seq, two replicates and input, chr20-22 | ENCODE ENCSR000DZN, control ENCSR000EYX | open (ENCODE) |
| CUT&RUN of CTCF and IgG, chr1 to 100 Mb, and the peaks written by SEACR | GitHub FredHutch/SEACR 5172210 | GPL-2 |
| Chromosome 1 of hg19 for the motif check | UCSC hg19 | public domain (UCSC) |
| Chromosome 1 of hg38 for the motif check | UCSC hg38 | public domain (UCSC) |

## Sources

- Amemiya HM, Kundaje A, Boyle AP (2019). The ENCODE Blacklist: Identification of Problematic Regions of the Genome. *Scientific reports* 9:9354. [doi](https://doi.org/10.1038/s41598-019-45839-z)
- Bailey TL, Johnson J, Grant CE, Noble WS (2015). The MEME Suite. *Nucleic acids research* 43:W39-49. [doi](https://doi.org/10.1093/nar/gkv416)
- ENCODE Project Consortium, et al. (2020). Expanded encyclopaedias of DNA elements in the human and mouse genomes. *Nature* 583:699-710. [doi](https://doi.org/10.1038/s41586-020-2493-4)
- Guertin MJ, Cullen AE, Markowetz F, Holding AN (2018). Parallel factor ChIP provides essential internal control for quantitative differential ChIP-seq. *Nucleic acids research* 46:e75. [doi](https://doi.org/10.1093/nar/gky252)
- Kaya-Okur HS, Janssens DH, Henikoff JG, Ahmad K, Henikoff S (2020). Efficient low-cost [chromatin](../terms/chromatin.md) profiling with CUT&Tag. *Nature protocols* 15:3264-3283. [doi](https://doi.org/10.1038/s41596-020-0373-x)
- Kaya-Okur HS, et al. (2019). CUT&Tag for efficient epigenomic profiling of small samples and single cells. *Nature communications* 10:1930. [doi](https://doi.org/10.1038/s41467-019-09982-5)
- Landt SG, et al. (2012). ChIP-seq guidelines and practices of the ENCODE and modENCODE consortia. *Genome research* 22:1813-1831. [doi](https://doi.org/10.1101/gr.136184.111)
- Li Q, Brown J, Huang H, Bickel P (2011). Measuring reproducibility of high-throughput experiments. *The Annals of Applied Statistics* 5:1752-1779. [doi](https://doi.org/10.1214/11-AOAS466)
- Love MI, Huber W, Anders S (2014). Moderated estimation of [fold change](../terms/fold-change.md) and  [dispersion](../terms/dispersion.md) for RNA-seq data with DESeq2. *Genome biology* 15:550. [doi](https://doi.org/10.1186/s13059-014-0550-8)
- Lun AT, Smyth GK (2016). csaw: a Bioconductor package for differential binding analysis of ChIP-seq data using sliding windows. *Nucleic acids research* 44:e45. [doi](https://doi.org/10.1093/nar/gkv1191)
- Meers MP, Tenenbaum D, Henikoff S (2019). Peak calling by Sparse [Enrichment](../terms/enrichment.md) Analysis for CUT&RUN chromatin profiling. *Epigenetics & chromatin* 12:42. [doi](https://doi.org/10.1186/s13072-019-0287-4)
- Rao SS, et al. (2014). A 3D map of the human genome at kilobase resolution reveals principles of chromatin looping. *Cell* 159:1665-1680. [doi](https://doi.org/10.1016/j.cell.2014.11.021)
- Rauluseviciute I, et al. (2024). JASPAR 2024: 20th anniversary of the open-access database of transcription factor binding profiles. *Nucleic acids research* 52:D174-D182. [doi](https://doi.org/10.1093/nar/gkad1059)
- Ross-Innes CS, et al. (2012). Differential oestrogen receptor binding is associated with clinical outcome in breast cancer. *Nature* 481:389-393. [doi](https://doi.org/10.1038/nature10730)
- Skene PJ, Henikoff S (2017). An efficient targeted nuclease strategy for high-resolution mapping of DNA binding sites. *eLife* 6:e21856. [doi](https://doi.org/10.7554/eLife.21856)
- Yu G, Wang LG, He QY (2015). ChIPseeker: an R/Bioconductor package for ChIP peak annotation, comparison and visualization. *Bioinformatics (Oxford, England)* 31:2382-2383. [doi](https://doi.org/10.1093/bioinformatics/btv145)
- Zhang Y, et al. (2008). Model-based analysis of ChIP-Seq (MACS). *Genome biology* 9:R137. [doi](https://doi.org/10.1186/gb-2008-9-9-r137)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 23: Immune repertoires](topic-23-immune-repertoires.md) | Next: [Topic 25: ATAC-seq](topic-25-atac-seq.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
