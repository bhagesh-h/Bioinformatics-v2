# Topic 15: Isoforms, splicing and long-read RNA

**Notebook:** `15a` [Python](../../modules/15_isoforms_and_splicing/15a_find_and_count_isoforms.ipynb), `15b` [R](../../modules/15_isoforms_and_splicing/15b_do_the_shares_change.Rmd), step 21 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **15a, [Isoforms](../terms/isoform.md), part A: which versions of a gene are there, and how much of each?** One gene can make several different messages. Which ones are in the sample, and in what amounts? And do [long reads](../terms/long-reads.md) answer this better than short [reads](../terms/read.md)?
- **15b, Isoforms, part B: do the shares change?** Two groups of samples. A gene can change its amount, or it can change the mixture of its isoforms. How do we find the second kind of change?

## The biology in one picture

![Seven ways to splice](../../modules/15_isoforms_and_splicing/figures/Liu2022splicing_fig1.jpg)

**Figure 1. Seven ways to get different messages from one gene.** Boxes are [exons](../terms/exon-and-intron.md), thin lines are introns. Purple exons are always used, orange parts are used only sometimes. The solid and the dashed lines show the two choices. *Cassette exon*: an exon is used or skipped. *Intron retention*: an intron stays in. *Alternative 5' or 3' splice site*: an exon ends or starts at another place. *Mutually exclusive exons*: one or the other, never both. *Alternative promoters*: the message starts at another first exon (P1 or P2). *Alternative polyadenylation*: it ends at another place (AAA is the poly-A tail).

**What to take from it:** isoforms of one gene share most of their sequence. They often differ in one exon only. A read that does not touch this difference cannot tell us which isoform it came from. This is the main problem of the whole lesson.

*Source: Fig. 1 of Liu et al. (2022), Genes 13:401, [10.3390/genes13030401](https://doi.org/10.3390/genes13030401). CC BY.*

## Key equations

### 15a: Isoforms, part A: which versions of a gene are there, and how much of each?

**1. The share of an isoform.** If isoform $t$ of a gene has the amount $a_t$, its share is

$$\psi_t = \frac{a_t}{\sum_{s \in \text{gene}} a_s} \tag{15.1}$$

*Example.* The gene `R1_22` has two isoforms. In mixture V1 the amounts are 53.7 and 429.7, so the first has the share $53.7/483.4 = 11\,\%$. In mixture V2 it is 94 %.

For one single exon the same idea is called **percent [spliced](../terms/splicing.md) in** (PSI). Reads over the two junctions of the exon count for it ($I$, take the mean of the two), reads over the junction that skips it count against it ($E$): $\text{PSI} = I / (I + E)$.

**2. Reads that fit several isoforms.** We cannot simply throw them away and we cannot count them twice. The usual answer is the **EM algorithm**. Start with equal amounts. Then repeat two steps: (a) divide every unclear read between its isoforms in proportion to the current amounts, (b) add up and get new amounts. For a group $c$ of $k_c$ reads that fit the set of isoforms $S_c$:

$$n_t \leftarrow \sum_{c:\,t \in S_c} k_c \cdot \frac{n_t w_t}{\sum_{s \in S_c} n_s w_s} \tag{15.2}$$

*Example.* 30 reads fit only A, 10 fit only B, 100 fit both (and $w = 1$). First round: 50 of the 100 go to each, so A = 80 and B = 60. Second round: A gets $100 \cdot 80/140 = 57$, so A = 87 and B = 53. It ends at A = 105 and B = 35. This is 3 to 1, exactly the ratio of the clear reads.

The weight $w_t$ corrects for length. A long message breaks into more short pieces, so it gives more short reads. For short reads $w_t = 1/(\text{length} - \text{mean fragment} + 1)$. For long reads one message gives one read, so $w_t = 1$.

**3. Building isoforms from reads.** Exons are points, junctions are lines between them. Each way from the start to the end is a possible isoform. StringTie looks for the **heaviest path**, the way with most reads. It then calculates the largest number of reads that can belong to it (a **maximum flow**), takes these reads away, and starts again with the rest (Pertea *et al.*, 2015).

*Example.* Exons 1 and 3 have a [coverage](../terms/coverage.md) of 40, exon 2 has 30. The heaviest path is 1-2-3. Exon 2 limits it to 30. If we remove 30, then 10 remain in exons 1 and 3 and none in exon 2. So the second isoform is 1-3 with 10.

**4. Our error measure.** We compare found and known amounts as $r_t = \log_2(\text{found}_t / \text{known}_t)$ and subtract the median, because reads and amounts have different units. The *typical error* is $2^{\text{SD}(r)}$. A value of 2 means: usually wrong by a factor of 2.

### 15b: Isoforms, part B: do the shares change?

**1. Counting bins.** Exons of different isoforms can overlap. DEXSeq cuts them into pieces so that each piece is either inside an exon or not.

![How exons are cut into bins](../../modules/15_isoforms_and_splicing/figures/Anders2012_fig1.jpg)

**Figure 3. From isoforms to counting bins.** Top three rows (light): three isoforms of an invented gene. Its first exon starts at two different places, and the middle exon is missing in the second isoform. Bottom row (dark): the counting bins. The first exon is cut into two bins at the place where the shorter version starts.

**What to take from it:** we count reads per bin. A read that lies over two bins counts for both.

*Source: Fig. 1 of Anders et al. (2012), Genome Research 22:2008, [10.1101/gr.133744.111](https://doi.org/10.1101/gr.133744.111). CC BY-NC.*

**2. Usage as an interaction.** For one bin we compare two numbers in every sample: reads in **this** bin and reads in the **rest** of the gene. The counts follow a [negative binomial](../terms/negative-binomial-distribution.md) distribution, as in module 14. For the expected count $\mu$ we write

$$\log \mu = \underbrace{\text{sample}}_{\text{amount of the gene in this sample}} + \underbrace{\text{exon}}_{\text{this bin or the rest}} + \underbrace{\text{exon} : \text{condition}}_{\text{does the usage change?}} \tag{15.3}$$

*Example.* Untreated: 50 reads in this bin, 1000 in the rest. Treated: 20 in this bin, 2000 in the rest. The gene doubled. The ratio was 0.05 and is now 0.01. So the usage of this bin fell to one fifth, and this is what the interaction measures: $\log_2(0.01/0.05) = -2.3$. The change of the whole gene goes into the sample term and does no harm.

**3. The test.** We fit the model twice, with and without the last term. $D$ is the difference of the two deviances (how badly each model fits). If nothing changes, $D$ follows a $\chi^2$ distribution with one degree of freedom.

**4. Shares of isoforms: the Dirichlet-multinomial.** DRIMSeq takes the total $n$ of a gene as given and asks how it is divided. If all [replicates](../terms/replicate.md) had exactly the same share $\pi$, the count of an isoform would have the variance $n\pi(1-\pi)$. Real replicates differ, so there is one more number per gene, the **[precision](../terms/precision-and-recall.md)** $\gamma$:

$$\text{Var} = n\,\pi\,(1-\pi)\,\frac{n+\gamma}{1+\gamma} \tag{15.4}$$

*Example.* $n = 1000$ and $\pi = 0.3$. With equal replicates the standard deviation is $\sqrt{210} = 14.5$ reads. With $\gamma = 50$ it is $\sqrt{210 \cdot 1050/51} = 66$ reads. If we forget this, small differences look important.

**5. Two stages.** A gene has several isoforms, so there are several [p-values](../terms/p-value.md) per gene. stageR first asks: does *anything* change in this gene? Only for these genes it asks: which isoform? This controls the share of wrong genes in the final list (Van den Berge *et al.*, 2017).

## The steps, and where they come from

### 15a: Isoforms, part A: which versions of a gene are there, and how much of each?

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Cut tails | own code | poly-A tails and adapters make false introns | do it before the alignment | step 2 |
| Align long reads | minimap2 | made for long reads with errors, can jump over introns | `-ax splice` | Li 2018 |
| Align short reads | HISAT2 | can jump over introns | `--dta` for a later assembly | Kim 2019 |
| Count short reads | salmon | shares reads between isoforms, corrects for length | a complete list of isoforms | Patro 2017 |
| Count long reads | oarfish | made for long reads that cover only a part | `--model-coverage` | Zare Jousheghani 2025 |
| Build isoforms | StringTie | works with short reads, long reads and both | `-L`, `--mix` | Pertea 2015, Kovaka 2019 |
| Compare with known isoforms | gffcompare | one letter says how two isoforms relate | `-r` | Pertea 2020 |
| Judge new isoforms | rules of SQANTI | sorts them by known and new splice sites | support by reads, GT-AG | Tardaguila 2018 |

If there is no genome, reads can also be put together without one, for example with Trinity (Haas *et al.*, 2013). We do not need this here.

### 15b: Isoforms, part B: do the shares change?

![Ways to test isoforms and genes](../../modules/15_isoforms_and_splicing/figures/Love2018_fig1.jpg)

**Figure 2. Which tool for which question.** Salmon counts isoforms, tximport brings the counts into R. Left (DTU, differential [transcript](../terms/transcript.md) usage): DRIMSeq or DEXSeq test whether the shares change, and stageR turns the results into a list of genes and isoforms. Right (DGE, differential gene expression): DESeq2 or edgeR test the amount of the gene, as in module 14. Bold text: the recommended kind of counts for each way.

**What to take from it:** both questions start from the same counts. They need different tests, and different counts: for shares use counts that do not grow with the length of the isoform (`scaledTPM`).

*Source: Fig. 1 of Love et al. (2018), F1000Research 7:952, [10.12688/f1000research.15398.3](https://doi.org/10.12688/f1000research.15398.3). CC BY.*

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Count exons | DEXSeq scripts | needs no list of complete isoforms | bins, see below | Anders 2012 |
| Test exons | DEXSeq | uses replicates | `condition:exon` in the model | Anders 2012 |
| Test isoforms | DRIMSeq | tests all isoforms of a gene together | filter first | Nowicka 2016, Love 2018 |
| From genes to isoforms | stageR | controls the errors in both steps | gene first, then isoform | Van den Berge 2017 |
| Test junctions | rMATS, LeafCutter | sees new exons and introns | not run here | Shen 2014‡, Li 2018 |

## Diagnostics

### 15a: Isoforms, part A: which versions of a gene are there, and how much of each?

- [ ] I know the kit, and whether tails and [adapters](../terms/adapter.md) are already removed.
- [ ] The aligner runs in its mode for spliced reads.
- [ ] Genome and list of isoforms belong to the same version.
- [ ] I looked at the share of reads that fit a known isoform.
- [ ] New isoforms: at least 3 reads, known splice signals, at least a few percent of the gene, seen in more than one sample.
- [ ] I looked at the most important isoforms by eye, for example in IGV.
- [ ] If [spike-ins](../terms/spike-in.md) were added, I compared them with their known amounts.

### 15b: Isoforms, part B: do the shares change?

- [ ] I decided before the test: amount, usage, or both.
- [ ] At least three replicates per group. More is better.
- [ ] Known disturbing factors ([batch](../terms/batch-effect.md), [library](../terms/library.md) type, donor) are in the model.
- [ ] Genes and isoforms with few reads were removed before the test.
- [ ] I set a limit for the size of the change, not only for the p-value.
- [ ] I checked merged genes by eye.
- [ ] I looked at the best hits as plots, and at the reads in a genome browser.
- [ ] I tested the most important hits with a second method, for example RT-PCR.

## What goes wrong

### 15a: Isoforms, part A: which versions of a gene are there, and how much of each?

* **Tails and adapters left in long reads** make false introns (step 3).
* **An unclear read is not a useless read.** Dropping reads that fit several isoforms makes isoforms with few unique parts look rare.
* **A wrong list of isoforms gives wrong amounts.** Salmon and oarfish can only count what is on the list.
* **"New isoform" means nothing without numbers**: how many reads, which share of the gene, which splice sites, how many samples.
* **Short reads: do not compare the amounts of a long and a short isoform** in one sample (step 5).
* **Good results on spike-ins are the best case.** These genes have few isoforms, no relatives in the genome, and no broken RNA.

### 15b: Isoforms, part B: do the shares change?

* **Merged genes** look like changed usage (step 5).
* **No filter, many false results.** Isoforms with almost no reads disturb the test (Love *et al.*, 2018).
* **Different preparation in the two groups** cannot be repaired by statistics.
* **A bin is not an isoform.** DEXSeq names the exon. Which isoform it belongs to, you have to look up.
* **A hit is not yet a change in the protein.** The exon can lie outside the coding part.
* **New exons are not seen** by tools that count on known exons. Use junction methods or long reads (part A).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Sequin spike-ins with known isoforms and amounts (mixtures V1 and V2), nanopore and Illumina reads, 40 % and 10 % of the reads. The pasilla exon counts of part B come with the Bioconductor package | SG-NEx, AWS open data sg-nex-data | open (AWS open data) |

## Sources

- Anders S, Reyes A, Huber W (2012). Detecting differential usage of exons from RNA-seq data. *Genome research* 22:2008-2017. [doi](https://doi.org/10.1101/gr.133744.111)
- Chen Y, et al. (2023). Context-aware transcript quantification from long-read RNA-seq data with Bambu. *Nature methods* 20:1187-1195. [doi](https://doi.org/10.1038/s41592-023-01908-w)
- Chen Y, et al. (2025). A systematic benchmark of [Nanopore](../terms/nanopore-sequencing.md) long-read RNA sequencing for transcript-level analysis in human cell lines. *Nature methods* 22:801-812. [doi](https://doi.org/10.1038/s41592-025-02623-4)
- Haas BJ, et al. (2013). De novo transcript sequence reconstruction from RNA-seq using the Trinity platform for reference generation and analysis. *Nature protocols* 8:1494-1512. [doi](https://doi.org/10.1038/nprot.2013.084)
- Hardwick SA, et al. (2016). Spliced synthetic genes as internal controls in RNA sequencing experiments. *Nature methods* 13:792-798. [doi](https://doi.org/10.1038/nmeth.3958)
- Kim D, Paggi JM, Park C, Bennett C, Salzberg SL (2019). Graph-based genome [alignment](../terms/alignment.md) and genotyping with HISAT2 and HISAT-genotype. *Nature biotechnology* 37:907-915. [doi](https://doi.org/10.1038/s41587-019-0201-4)
- Kovaka S, et al. (2019). Transcriptome [assembly](../terms/assembly.md) from long-read RNA-seq alignments with StringTie2. *Genome biology* 20:278. [doi](https://doi.org/10.1186/s13059-019-1910-1)
- Li H (2018). Minimap2: pairwise alignment for nucleotide sequences. *Bioinformatics (Oxford, England)* 34:3094-3100. [doi](https://doi.org/10.1093/bioinformatics/bty191)
- Li YI, et al. (2018). Annotation-free quantification of RNA splicing using LeafCutter. *Nature genetics* 50:151-158. [doi](https://doi.org/10.1038/s41588-017-0004-9)
- Liu Q, Fang L, Wu C (2022). Alternative Splicing and Isoforms: From Mechanisms to Diseases. *Genes* 13:401. [doi](https://doi.org/10.3390/genes13030401)
- Love MI, Huber W, Anders S (2014). Moderated estimation of [fold change](../terms/fold-change.md) and  [dispersion](../terms/dispersion.md) for RNA-seq data with DESeq2. *Genome biology* 15:550. [doi](https://doi.org/10.1186/s13059-014-0550-8)
- Love MI, Soneson C, Patro R (2018). Swimming downstream: statistical analysis of differential transcript usage following Salmon quantification. *F1000Research* 7:952. [doi](https://doi.org/10.12688/f1000research.15398.3)
- Nowicka M, Robinson MD (2016). DRIMSeq: a Dirichlet-multinomial framework for multivariate count outcomes in genomics. *F1000Research* 5:1356. [doi](https://doi.org/10.12688/f1000research.8900.2)
- Pardo-Palacios FJ, et al. (2024). Systematic assessment of long-read RNA-seq methods for transcript identification and quantification. *Nature methods* 21:1349-1363. [doi](https://doi.org/10.1038/s41592-024-02298-3)
- Patro R, Duggal G, Love MI, Irizarry RA, Kingsford C (2017). Salmon provides fast and bias-aware quantification of transcript expression. *Nature methods* 14:417-419. [doi](https://doi.org/10.1038/nmeth.4197)
- Pertea G, Pertea M (2020). GFF Utilities: GffRead and GffCompare. *F1000Research* 9:ISCB Comm J-304. [doi](https://doi.org/10.12688/f1000research.23297.2)
- Pertea M, Kim D, Pertea GM, Leek JT, Salzberg SL (2016). Transcript-level expression analysis of RNA-seq experiments with HISAT, StringTie and Ballgown. *Nature protocols* 11:1650-1667. [doi](https://doi.org/10.1038/nprot.2016.095)
- Pertea M, et al. (2015). StringTie enables improved reconstruction of a transcriptome from RNA-seq reads. *Nature biotechnology* 33:290-295. [doi](https://doi.org/10.1038/nbt.3122)
- Shen S, et al. (2014). rMATS: robust and flexible detection of differential alternative splicing from replicate RNA-Seq data. *Proceedings of the National Academy of Sciences of the United States of America* 111:E5593-601. [doi](https://doi.org/10.1073/pnas.1419161111)
- Tardaguila M, et al. (2018). SQANTI: extensive characterization of long-read transcript sequences for quality control in full-length transcriptome identification and quantification. *Genome research* 28:396-411. [doi](https://doi.org/10.1101/gr.222976.117)
- Van den Berge K, Soneson C, Robinson MD, Clement L, Clement L (2017). stageR: a general stage-wise method for controlling the gene-level [false discovery rate](../terms/false-discovery-rate.md) in [differential expression](../terms/differential-expression.md) and differential transcript usage. *Genome biology* 18:151. [doi](https://doi.org/10.1186/s13059-017-1277-0)
- Zare Jousheghani Z, Singh NP, Patro R (2025). Oarfish: enhanced probabilistic modeling leads to improved accuracy in long read transcriptome quantification. *Bioinformatics (Oxford, England)* 41:i304-i313. [doi](https://doi.org/10.1093/bioinformatics/btaf240)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 18: Microarrays](topic-18-microarrays.md) | Next: [Topic 16: Small RNA](topic-16-small-rna.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
