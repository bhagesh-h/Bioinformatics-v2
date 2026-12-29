# Topic 3: Read quality control

**Notebook:** `03` [Python](../../modules/03_read_quality_control/03_read_quality_control.ipynb), step 3 of 42 in the [reading order](../guide/reading-order.md).

## The question

You have new sequencing [reads](../terms/read.md). Can you trust them, and should you [trim](../terms/trimming.md) them?

## The biology in one picture

![From tissue to a library with adapters](../../modules/03_read_quality_control/figures/Griffith2015rnaseq_fig3.jpg)

**Figure 1. How a sequencing [library](../terms/library.md) is made, here from RNA.** Follow the middle column from top to bottom: RNA is isolated, cleaned, cut into pieces and copied into cDNA. The pieces are then selected by size, and [adapters](../terms/adapter.md) (blue and green dots) are attached to both ends. The curves on the right show the sizes after each step, with most pieces near 300 bases. The left side shows how RNA quality is checked before all this. Good RNA has two sharp [peaks](../terms/peak.md) (18S and 28S), damaged RNA has a smear of short pieces. RIN is a score for this, 10 is best.

**What to take from it:** the fragments are not all equally long. Some short ones always remain, and these cause the adapter problem below.

*Source: Fig. 3 of Griffith et al. (2015), PLoS Computational Biology 11:e1004393, [10.1371/journal.pcbi.1004393](https://doi.org/10.1371/journal.pcbi.1004393). CC BY.*

## Key equations

**[Quality score](../terms/phred-quality.md).** The sequencer gives each base a probability $p$ of being wrong. It is stored as

$$Q = -10 \log_{10} p \qquad\text{and back:}\qquad p = 10^{-Q/10} \tag{3.1}$$

*Example.* $Q = 20$ means $p = 10^{-2} = 0.01$, one error in 100 bases. $Q = 30$ means one in 1000. Each step of 10 makes errors ten times rarer.

**In the file, each score is one sign.** The number of the sign in the ASCII table, minus 33, is the score (Cock *et al.*, 2010). The sign `I` has number 73, so $Q = 73 - 33 = 40$.

**Expected errors in a read.** Add up the error probabilities of all bases:

$$E = \sum_{i=1}^{L} 10^{-Q_i/10} \tag{3.2}$$

*Example.* Two bases with $Q = 10$ and $Q = 30$: $E = 0.1 + 0.001 = 0.101$. The mean score is 20, which would give $2 \times 0.01 = 0.02$. That is five times too low. **Do not calculate errors from a mean score.** One poor base counts far more than a good base can make up for.

## The steps, and where they come from

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Report for each file | FastQC | checks quality, adapters, duplicates and more | none, but read the manual | FastQC manual |
| One report for all | MultiQC | odd samples are easy to miss one by one | none | Ewels 2016 |
| Remove adapters | fastp | compares both reads of a pair | `--detect_adapter_for_pe` | Chen 2018 |
| the same, by sequence | cutadapt, Trimmomatic | also works for single reads | adapter sequence, minimum overlap | Bolger 2014 |
| Cut poor ends | only if needed | strong cutting changes results | minimum length | Williams 2016, Liao 2020 |
| Long reads | NanoPlot | made for long reads (module 40) | none | De Coster 2018 |

## Diagnostics

- [ ] I looked at the report of every file, side by side in MultiQC.
- [ ] For every WARN or FAIL I know whether it is normal for this kind of library.
- [ ] I checked the overrepresented sequences for adapter dimers.
- [ ] Adapters removed, or a reason why not.
- [ ] Quality cutting is light, with a minimum length.
- [ ] Number of reads before and after written down.
- [ ] Tool versions and settings written down.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

## Sources

- Bolger AM, Lohse M, Usadel B (2014). Trimmomatic: a flexible trimmer for Illumina sequence data. *Bioinformatics (Oxford, England)* 30:2114-2120. [doi](https://doi.org/10.1093/bioinformatics/btu170)
- Chen S, Zhou Y, Chen Y, Gu J (2018). fastp: an ultra-fast all-in-one [FASTQ](../terms/fasta-and-fastq.md) preprocessor. *Bioinformatics (Oxford, England)* 34:i884-i890. [doi](https://doi.org/10.1093/bioinformatics/bty560)
- Cock PJ, Fields CJ, Goto N, Heuer ML, Rice PM (2010). The Sanger FASTQ file format for sequences with [quality scores](../terms/base-quality.md), and the Solexa/Illumina FASTQ variants. *Nucleic acids research* 38:1767-1771. [doi](https://doi.org/10.1093/nar/gkp1137)
- De Coster W, D'Hert S, Schultz DT, Cruts M, Van Broeckhoven C (2018). NanoPack: visualizing and processing long-read sequencing data. *Bioinformatics (Oxford, England)* 34:2666-2669. [doi](https://doi.org/10.1093/bioinformatics/bty149)
- Ewels P, Magnusson M, Lundin S, Käller M (2016). MultiQC: summarize analysis results for multiple tools and samples in a single report. *Bioinformatics (Oxford, England)* 32:3047-3048. [doi](https://doi.org/10.1093/bioinformatics/btw354)
- Griffith M, Walker JR, Spies NC, Ainscough BJ, Griffith OL (2015). Informatics for RNA Sequencing: A Web Resource for Analysis on the Cloud. *PLoS computational biology* 11:e1004393. [doi](https://doi.org/10.1371/journal.pcbi.1004393)
- Liao Y, Shi W (2020). Read trimming is not required for mapping and quantification of RNA-seq reads at the gene level. *NAR genomics and bioinformatics* 2:lqaa068. [doi](https://doi.org/10.1093/nargab/lqaa068)
- Williams CR, Baccarella A, Parrish JZ, Kim CC (2016). Trimming of sequence reads alters RNA-Seq gene expression estimates. *BMC bioinformatics* 17:103. [doi](https://doi.org/10.1186/s12859-016-0956-2)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 2: Sequencing technologies](topic-2-sequencing-technologies.md) | Next: [Topic 4: Sequence alignment](topic-4-sequence-alignment.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
