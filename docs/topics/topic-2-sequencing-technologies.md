# Topic 2: Sequencing technologies

**Notebook:** `02` [Python](../../modules/02_sequencing_technologies/02_sequencing_technologies.ipynb), step 2 of 44 in the [reading order](../guide/reading-order.md).

## The question

What does a sequencer really measure, which errors does each machine make, and how much must you sequence?

## The biology in one picture

![Copying fragments into beads or clusters](../../modules/02_sequencing_technologies/figures/Heather2016_fig2.jpg)

**Figure 1. Two ways to copy a fragment before reading it.** (a) Beads in oil droplets, used by the older 454 and Ion Torrent machines. Each droplet holds one bead and one fragment, and at the end the bead is covered with copies. (b) Bridge amplification, used by Illumina. [Read](../terms/read.md) it from left to right. A single strand lands on the glass surface, the **flow cell**, which is covered with short DNA pieces (black and white boxes). The strand bends over, touches a neighbouring piece and is copied. This is repeated until a small group of equal molecules stands there, a **[cluster](../terms/clustering.md)**. (c) The beads are placed in tiny wells, one bead per well. (d) The clusters lie spread over the flow cell. Each colour is a different fragment.

**What to take from it:** an Illumina read comes from a whole cluster, not from one molecule.

*Source: Fig. 2 of Heather & Chain (2016), Genomics 107:1, [10.1016/j.ygeno.2015.11.003](https://doi.org/10.1016/j.ygeno.2015.11.003). CC BY.*

## Key equations

**[Coverage](../terms/coverage.md).** With $N$ reads of length $L$ and a genome of $G$ bases, the coverage is

$$c = \frac{N L}{G} \tag{2.1}$$

*Example.* 100,000 reads of 300 bases on a genome of 4.6 million bases: $c = 30{,}000{,}000 / 4{,}600{,}000 = 6.5$. We write 6.5x.

**How much of the genome is missed?** Assume that every read lands at a random place. One read covers a given base with probability $L/G$, and misses it with $1 - L/G$. All $N$ reads miss it with

$$\left(1 - \frac{L}{G}\right)^N \approx e^{-NL/G} = e^{-c} \tag{2.2}$$

*Example.* At 1x you miss $e^{-1} = 37\,\%$ of the genome, although you sequenced as many bases as it has. At 5x you miss 0.7 %, at 10x 0.005 %.

**How many separate pieces?** Reads that overlap form a piece. A piece ends with a read after which no other read starts before it is over. The chance for that is again $e^{-c}$. So there are about

$$N e^{-c} \text{ pieces.} \tag{2.3}$$

This is the main idea of Lander & Waterman (1988)†.

**How even is it?** With random reads, the number of reads over one place follows the [Poisson](../terms/poisson-distribution.md) distribution, $P(k) = e^{-c} c^k / k!$. Its variance is equal to its mean. If the measured variance is larger, the reads are not random.

**How many [UMIs](../terms/molecular-identifier-umi.md) are enough?** A tag of $m$ letters has $K = 4^m$ versions. A given tag stays unused by $n$ molecules with probability $(1 - 1/K)^n \approx e^{-n/K}$. So $n$ molecules show only

$$K\left(1 - e^{-n/K}\right) \text{ different tags.} \tag{2.4}$$

*Example.* 6 letters give $K = 4096$ tags. 1000 molecules show 887 different tags, so 11 % are missed, because two molecules got the same tag by chance.

## Diagnostics

- [ ] I know the machine, the chemistry version and the software that called the letters.
- [ ] I chose the machine for the question, not the other way round.
- [ ] I calculated the coverage before ordering, and planned more than $e^{-c}$ suggests.
- [ ] I looked at the read lengths (median and [N50](../terms/n50.md)) and at the error rates.
- [ ] I looked at coverage against GC.
- [ ] If there are UMIs: they are long enough, and misread tags are joined.

## What goes wrong

* **Average coverage hides gaps.** Always look at the share of the genome with too few reads as well.
* **Long does not mean wrong, and short does not mean right.** [HiFi](../terms/circular-consensus.md) reads had fewer errors than the Illumina reads in this test.
* **Do not trust the length of long runs of equal letters** in [long reads](../terms/long-reads.md) without a second source.
* **More coverage removes random errors only.** An error that comes back in every read stays.
* **Copies are not evidence.** Ten copies of one molecule carry the information of one molecule.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514 | SRA SRR10971019 (PRJNA603343) | INSDC open data |
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| E. coli K-12, a ciprofloxacin-resistant mutant, on a MinION, about 57,000 reads, 206 Mb | ENA ERR14686181 (PRJEB86481) | INSDC open data |

## Sources

- Bentley DR, et al. (2008). Accurate whole human genome sequencing using reversible terminator chemistry. *Nature* 456:53-59. [doi](https://doi.org/10.1038/nature07517)
- Carroll A, et al. (2025). Accurate human genome analysis with element avidity sequencing. *BMC bioinformatics* 26:194. [doi](https://doi.org/10.1186/s12859-025-06191-4)
- Goodwin S, McPherson JD, McCombie WR (2016). Coming of age: ten years of next-generation sequencing technologies. *Nature reviews. Genetics* 17:333-351. [doi](https://doi.org/10.1038/nrg.2016.49)
- Heather JM, Chain B (2016). The sequence of sequencers: The history of sequencing DNA. *Genomics* 107:1-8. [doi](https://doi.org/10.1016/j.ygeno.2015.11.003)
- Jain M, et al. (2018). [Nanopore](../terms/nanopore-sequencing.md) sequencing and [assembly](../terms/assembly.md) of a human genome with ultra-long reads. *Nature biotechnology* 36:338-345. [doi](https://doi.org/10.1038/nbt.4060)
- Kivioja T, et al. (2011). Counting absolute numbers of molecules using unique molecular identifiers. *Nature methods* 9:72-74. [doi](https://doi.org/10.1038/nmeth.1778)
- Li H (2018). Minimap2: pairwise [alignment](../terms/alignment.md) for nucleotide sequences. *Bioinformatics (Oxford, England)* 34:3094-3100. [doi](https://doi.org/10.1093/bioinformatics/bty191)
- Logsdon GA, Vollger MR, Eichler EE (2020). Long-read human genome sequencing and its applications. *Nature reviews. Genetics* 21:597-614. [doi](https://doi.org/10.1038/s41576-020-0236-x)
- Simmons SK, et al. (2023). Mostly natural sequencing-by-synthesis for scRNA-seq using Ultima sequencing. *Nature biotechnology* 41:204-211. [doi](https://doi.org/10.1038/s41587-022-01452-6)
- Skovgaard O, Bak M, Løbner-Olesen A, Tommerup N (2011). Genome-wide detection of chromosomal rearrangements, [indels](../terms/indel.md), and mutations in circular chromosomes by short read sequencing. *Genome research* 21:1388-1393. [doi](https://doi.org/10.1101/gr.117416.110)
- Smith T, Heger A, Sudbery I (2017). UMI-tools: modeling sequencing errors in Unique Molecular Identifiers to improve quantification accuracy. *Genome research* 27:491-499. [doi](https://doi.org/10.1101/gr.209601.116)
- Wenger AM, et al. (2019). Accurate circular [consensus](../terms/consensus-genome.md) long-read sequencing improves variant detection and assembly of a human genome. *Nature biotechnology* 37:1155-1162. [doi](https://doi.org/10.1038/s41587-019-0217-9)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 1: Reproducible workflows](topic-1-reproducible-workflows.md) | Next: [Topic 3: Read quality control](topic-3-read-quality-control.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
