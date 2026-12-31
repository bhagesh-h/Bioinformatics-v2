# Topic 41: PacBio HiFi sequencing

**Notebook:** `41a` [Python](../../modules/41_pacbio_hifi/41a_one_molecule_read_many_times.ipynb), `41b` [Python](../../modules/41_pacbio_hifi/41b_the_genome_that_falls_out.ipynb), step 43 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **41a, One molecule, [read](../terms/read.md) many times.** A [nanopore](../terms/nanopore-sequencing.md) read of E. coli is about 96 per cent right. A PacBio [HiFi](../terms/circular-consensus.md) read of the same species is 99.9 per cent right, and it comes off a machine whose raw signal is no cleaner. Where does the difference come from, what is left over when it is used up, and does the machine know how good each of its own reads is?
- **41b, The genome that falls out.** Lesson 40c needed 44 nanopore reads deep, an [assembler](../terms/assembly.md), and a trained polisher to reach one error in 5,000 bases. What happens when the same genome is assembled from reads that are already 99.9 per cent right? How little of it is needed, and how would we know the answer was good with no reference?

## The biology in one picture

![Two columns comparing CLR and CCS sequencing modes on the PacBio platform](../../modules/41_pacbio_hifi/figures/Wang2025hifi_fig1.jpg)

**Figure 1. The same chemistry used in two ways.** On the left, CLR mode: a long insert of 25 to 175 kilobases in a SMRTbell, read once by the polymerase. Many different molecules are read once each, every one of them carrying its own base errors, shown in red, and the result is a read of about 90 per cent accuracy. On the right, CCS mode: an insert of 10 to 25 kilobases, short enough that the polymerase goes round it many times. The drawing shows the strand folded back on itself, once for each pass over the same molecule. The errors fall in different places on different passes, so the [consensus](../terms/consensus-genome.md) of the passes is a single read of about 99.9 per cent accuracy.

**What to take from it:** the left column averages nothing, because each molecule is seen once. The right column averages a single molecule against itself. That is the whole of the idea. It is also why the insert has to be short: a long insert means fewer passes in one polymerase lifetime, and fewer passes means a worse read. Step 4 measures that trade in our own reads.

*Source: Figure 1 of Wang et al. (2025), Genomics, Proteomics & Bioinformatics 23:qzaf003, [10.1093/gpbjnl/qzaf003](https://doi.org/10.1093/gpbjnl/qzaf003), CC BY.*

## Key equations

### 41a: One molecule, read many times

**A consensus of passes.** Take one base of the insert. Each pass reads it, and gets it wrong with probability $p$, independently of the other passes. Taking the letter that most passes agree on is wrong when more than half of them are wrong:

$$P(\text{consensus wrong}) \;=\; \sum_{k > n/2} \binom{n}{k} p^k (1-p)^{n-k} \tag{41.1}$$

With $p = 0.12$, which is about the raw error rate of one pass, five passes give about $1.4 \times 10^{-3}$ and ten passes about $2.3 \times 10^{-5}$. On the [Phred](../terms/phred-quality.md) scale that is [QV](../terms/quality-value.md) 28 and QV 46. The real [caller](../terms/variant-calling.md) does better than a plain vote, because it weighs each pass by the signal behind it, and worse than this arithmetic, because the independence assumed above is not exact.

**How many passes there are.** A polymerase keeps going for a fixed length of template, call it $P$, before it is spent. Going round a circle of insert length $L$ plus two [adapters](../terms/adapter.md) gives

$$n \approx \frac{P}{L + 2a} \tag{41.2}$$

so the [number of passes](../terms/pass-count.md) falls as the insert grows. That is a hard trade, not a detail of the chemistry: doubling the read length halves the passes, and the quality follows. Step 4 measures it on these reads.

**The [Phred](../terms/base-quality.md) scale, and the trap from lesson 40a.** A quality of $Q$ means an error probability of $10^{-Q/10}$. The quality of a whole read has to be taken over the probabilities and converted back, never as the mean of the $Q$ values:

$$Q_{\text{read}} = -10\log_{10}\left(\frac{1}{L}\sum_i 10^{-Q_i/10}\right) \tag{41.3}$$

With nanopore reads that mistake cost four times the error rate. With HiFi reads it is far worse, because the quality string is full of very high values and the arithmetic mean is pulled up by all of them. Step 1 shows the size of it.

**Independence is the whole thing.** If the errors of the passes were perfectly correlated, averaging would gain nothing at all, and the consensus would be as wrong as one pass. If they are independent, the error falls off exponentially in the number of passes. Real errors are mostly independent and partly not, and the part that is not is what we measure in steps 5 and 6.

**What you see**

* The run is SRR10971019 from Wenger *et al.* 2019: E. coli K-12 MG1655 on a PacBio Sequel II. We keep the first 24,000 reads of it, which is 335 MB and plenty for this genome.
* The file at the archive is named `SRR10971019_subreads.fastq.gz`. That name says raw passes, which would be 90 per cent reads, not 99.9 per cent reads. Step 1 settles what is really in it.

### 41b: The genome that falls out

**Why [k-mers](../terms/k-mer.md) can judge an assembly without a reference.** Take every word of length $k$ in a set of short reads from the same DNA. Words that appear many times are from the genome; words that appear once or twice are mostly sequencing errors. Now take every word of length $k$ in the assembly. A word that is in the assembly and nowhere in the reads is a word the assembler invented, which is to say an error. Counting those gives a quality value with no reference in sight:

$$\mathrm{QV} = -10\log_{10}\left(1 - \left(\frac{K_{\text{shared}}}{K_{\text{assembly}}}\right)^{1/k}\right) \tag{41.4}$$

The $k$-th root is there because one wrong base spoils $k$ different words. Undoing that power turns the share of surviving words back into a per-base error rate.

**The other direction is [completeness](../terms/completeness-and-contamination.md).** A word that is solidly in the reads and absent from the assembly is a piece of the genome that did not make it in:

$$\text{completeness} = \frac{|\{\text{solid read words}\} \cap \{\text{assembly words}\}|}{|\{\text{solid read words}\}|} \tag{41.5}$$

**Which words count as solid.** Plot how many distinct words occur once, twice, three times and so on. Errors make a huge spike at low [multiplicity](../terms/k-mer-spectrum.md); the genome makes a bump at the sequencing depth. The valley between them is the threshold. Step 4 finds it in our own data rather than assuming a number.

**What depth buys an assembler.** Lesson 40c gave the expected number of reads spanning a repeat of length $R$ at depth $d$ with reads of length $L$ and anchors $a$:

$$E[\text{spanning reads}] = \frac{d}{L}\max(0, L - R - 2a) \tag{41.6}$$

With $L = 14{,}305$, $R = 5{,}100$ for a ribosomal operon and $a = 500$, one spanning read is expected at a depth of just 2.4, and ten at 24. The nanopore run of lesson 40a, with an [N50](../terms/n50.md) of 7,938, needed 44x for the same job. Longer reads make depth cheap.

**What you see**

* The HiFi reads are the ones lesson 41a measured. The Illumina reads are the ones module 08 assembled with SPAdes, and they are here only to judge the finished assembly in step 4.
* The two read sets come from different cultures of K-12. That matters in step 4 and the step says how much.

## The steps, and where they come from

### 41a: One molecule, read many times

| step | what happens | source |
|---|---|---|
| 1 the reads | length, claimed quality, and what kind of read this file holds | Wenger *et al.* 2019, Hon *et al.* 2020 |
| 2 mapping | identity against the reference, and the three kinds of error | Li 2018 |
| 3 calibration | the quality the machine claims against the identity it achieved | Wenger *et al.* 2019 |
| 4 passes | why a longer read is a worse read | Wang *et al.* 2025 |
| 5 the residue | which positions of the genome hold the errors | Wick *et al.* 2019 |
| 6 modified bases | whether methylation leaves a mark on the letters | Flusberg *et al.* 2010, Amarasinghe *et al.* 2020 |
| 7 real differences | where the reads disagree with the reference on purpose | Hall *et al.* 2024 |

### 41b: The genome that falls out

| step | what happens | source |
|---|---|---|
| 1 assembly | hifiasm builds a graph from the reads and resolves it | Cheng *et al.* 2021 |
| 2 accuracy | the assembly laid on the reference | Rhie *et al.* 2020 |
| 3 differences | every disagreement examined one at a time | Hall *et al.* 2024 |
| 4 no reference | k-mers of short reads judge the assembly on their own | Rhie *et al.* 2020 |
| 5 repeats | the ribosomal operons, found again | Jain *et al.* 2018 |
| 6 genes | what the quality is worth to the thing most people want | Hyatt *et al.* 2010 |
| 7 depth | the same assembler at 5x, 10x, 20x and 76x | Wenger *et al.* 2019 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514 | SRA SRR10971019 (PRJNA603343) | INSDC open data |
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |

## Sources

- Amarasinghe SL, et al. (2020). Opportunities and challenges in long-read sequencing data analysis. *Genome biology* 21:30. [doi](https://doi.org/10.1186/s13059-020-1935-5)
- Blattner FR, et al. (1997). The complete genome sequence of Escherichia coli K-12. *Science (New York, N.Y.)* 277:1453-1462. [doi](https://doi.org/10.1126/science.277.5331.1453)
- Cheng H, Concepcion GT, Feng X, Zhang H, Li H (2021). Haplotype-resolved de novo assembly using phased assembly graphs with hifiasm. *Nature methods* 18:170-175. [doi](https://doi.org/10.1038/s41592-020-01056-5)
- Flusberg BA, et al. (2010). Direct detection of DNA [methylation](../terms/methylation.md) during single-molecule, real-time sequencing. *Nature methods* 7:461-465. [doi](https://doi.org/10.1038/nmeth.1459)
- Hall MB, et al. (2024). Benchmarking reveals superiority of deep learning variant callers on bacterial nanopore sequence data. *eLife* 13:RP98300. [doi](https://doi.org/10.7554/eLife.98300)
- Hon T, et al. (2020). Highly accurate long-read HiFi sequencing data for five complex genomes. *Scientific data* 7:399. [doi](https://doi.org/10.1038/s41597-020-00743-4)
- Hyatt D, et al. (2010). Prodigal: prokaryotic gene recognition and translation initiation site identification. *BMC bioinformatics* 11:119. [doi](https://doi.org/10.1186/1471-2105-11-119)
- Jain M, et al. (2018). Nanopore sequencing and assembly of a human genome with ultra-long reads. *Nature biotechnology* 36:338-345. [doi](https://doi.org/10.1038/nbt.4060)
- Li H (2018). Minimap2: pairwise [alignment](../terms/alignment.md) for nucleotide sequences. *Bioinformatics (Oxford, England)* 34:3094-3100. [doi](https://doi.org/10.1093/bioinformatics/bty191)
- Nurk S, et al. (2022). The complete sequence of a human genome. *Science (New York, N.Y.)* 376:44-53. [doi](https://doi.org/10.1126/science.abj6987)
- Rhie A, Walenz BP, Koren S, Phillippy AM (2020). [Merqury](../terms/reference-free-quality.md): reference-free quality, completeness, and phasing assessment for genome assemblies. *Genome biology* 21:245. [doi](https://doi.org/10.1186/s13059-020-02134-9)
- Wang B, et al. (2025). Long and Accurate: How HiFi Sequencing is Transforming Genomics. *Genomics, proteomics & bioinformatics* 23:qzaf003. [doi](https://doi.org/10.1093/gpbjnl/qzaf003)
- Wenger AM, et al. (2019). Accurate circular consensus long-read sequencing improves variant detection and assembly of a human genome. *Nature biotechnology* 37:1155-1162. [doi](https://doi.org/10.1038/s41587-019-0217-9)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 40: Nanopore sequencing](topic-40-nanopore-sequencing.md) | Next: [Topic 43: Microscopy and bioimage analysis](topic-43-microscopy-and-bioimage-analysis.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
