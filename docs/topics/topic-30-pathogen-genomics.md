# Topic 30: Pathogen genomics

**Notebook:** `30a` [Python](../../modules/30_pathogen_genomics/30a_from_amplicons_to_a_consensus_genome.ipynb), step 16 of 32 in the [reading order](../guide/reading-order.md).

## The question

A swab from a patient holds a little virus RNA and a great deal of human RNA. How do we [read](../terms/read.md) the whole virus genome out of it, and how do we know that the genome we get is right?

## The biology in one picture

![Experimental and computational workflow of PrimalSeq and iVar](../../modules/30_pathogen_genomics/figures/Grubaugh2019_fig6.jpg)

**Figure 1. The whole way from the tube to the variants.** The left column names each step, the middle shows the material splitting into two [PCR](../terms/pcr.md) reactions and coming back together, and the right column gives the authors' recommendation for that step. The upper part, on the light [background](../terms/background.md), is the laboratory work called PrimalSeq: RNA extraction, qRT-PCR to measure how much virus is there, cDNA synthesis, the multiplex PCR in two reactions with overlapping amplicons, [library](../terms/library.md) preparation and deep sequencing. The lower part, on the blue background, is the program iVar: [alignment](../terms/alignment.md) to a reference, [trimming](../terms/trimming.md) of the primers and of low quality reads, variant calling, and combining technical [replicates](../terms/replicate.md).

**What to take from it:** the right column holds the numbers we work with. **More than 1,000 virus copies per sample, more than 400 reads on each place, and only variants above 3 % that are seen in all replicates.** The other recommendations are the two pools and the paired reads of 250 letters. This lesson walks the upper half of the computational part, as far as the [consensus genome](../terms/consensus-genome.md). Lesson 30b does the lower half, the variants inside one host.

*Source: Grubaugh ND, Gangavarapu K, Quick J, et al. An amplicon-based sequencing framework for accurately measuring intrahost virus diversity using PrimalSeq and iVar. Genome Biology 2019, Figure 6. DOI: [10.1186/s13059-018-1618-7](https://doi.org/10.1186/s13059-018-1618-7). Licence: CC BY 4.0.*

## Key equations

**1. How many amplicons does a genome need?** The amplicons must overlap, otherwise the places between them would be read by nobody. If the genome has $G$ letters, each product is $L$ letters long and neighbours share $v$ letters, then every new amplicon adds $L - v$ new letters, and the number of amplicons is

$$n \approx \frac{G - v}{L - v}. \tag{30.1}$$

With the numbers we measure below, $G = 29{,}903$, $L = 392$ and $v = 88$, this gives $(29{,}903 - 88) / (392 - 88) = 98.1$. The scheme has 98 amplicons.

**2. Why two pools?** Neighbours overlap, so the right primer of amplicon 1 lies inside amplicon 2. In one tube these two primers would make a short product, and a PCR prefers short products (Quick *et al.*, 2017). The scheme therefore puts the odd amplicons in one tube and the even ones in the other. Amplicon 1 and amplicon 3 do not overlap, so inside one pool no primer sits inside another product.

**3. The consensus rule.** At each place we take the letter that most reads show, if it has more than half of them, and write an N if fewer than 10 reads lie there. Ten reads is not a large number. Still, random error alone almost never wins such a vote. With a chance of error of $0.001$ per letter, the chance that 6 of 10 reads carry the same wrong letter is

$$\binom{10}{6} \, 0.001^{6} = 210 \cdot 10^{-18} \approx 2 \cdot 10^{-16}. \tag{30.2}$$

What really goes wrong at a depth of ten is something else. The virus in the patient is a mixture, or the ten reads all come from one amplicon, or all from one strand. This is why a low depth is reported, not hidden.

**4. How deep must a sample be read?** To see a variant that is in a share $f$ of the virus genomes, and to see it with at least $k$ reads, we need a depth of about

$$d \ge \frac{k}{f}. \tag{30.3}$$

For the 3 % limit of Grubaugh *et al.* (2019) and 10 reads, that is $10 / 0.03 = 333$. Their recommendation of more than 400 reads per place is this number with a little room.

**5. From the cycle number to the number of copies.** The laboratory measures the amount of virus as a **[Ct value](../terms/ct-value.md)**, the number of PCR cycles until the signal is seen. Each cycle doubles at best, so ten times more RNA at the start means the signal comes about $\log_2 10 \approx 3.3$ cycles earlier. In the authors' own mixtures the four amounts of RNA have Ct 21.2, 24.8, 28.6 and 32.5, which is $(32.5 - 21.2) / 3 = 3.77$ cycles per factor of ten. From this the efficiency of the reaction follows:

$$10^{1/3.77} = 1.84, \tag{30.4}$$

so each cycle made 1.84 copies out of one, not the perfect 2. A Ct value is therefore not a number of copies by itself. It becomes one only together with a standard curve. This is why the authors give copies per microlitre beside the Ct.

## The steps, and where they come from

| Step | Program | What it does | Source |
| --- | --- | --- | --- |
| Tile the genome with PCR | ARTIC nCoV-2019 V3 primers | copies the virus, and only the virus | Quick *et al.*, 2017 |
| Align the reads | `bwa mem` 0.7.19 | puts every read on the reference genome | Li and Durbin, 2009 (lesson 04) |
| Cut the primers off | `ivar trim` 1.4.4 | removes the letters that came from the tube | Grubaugh *et al.*, 2019 |
| Count the letters at each place | `samtools mpileup` 1.24 | how often each letter was read | Li *et al.*, 2009 |
| Call the consensus | `ivar consensus` 1.4.4 | the most common letter, or N where the depth is too low | Grubaugh *et al.*, 2019 |
| Name the genome | `nextclade` 3.31.0 | clade, Pango lineage, mutations, quality | Aksamentov *et al.*, 2021 |

The settings for the consensus are the ones Valesano *et al.* (2021) used for this data. The most common letter wins when it has more than 50 % of the reads. Where fewer than 10 reads lie, the place becomes an N.

## Diagnostics

* the reference used for the alignment is the same genome the primer file was made for, checked letter by letter;
* the primers were trimmed, and the trimming was checked, for example by the read starts before and after;
* the depth is reported per sample and per amplicon, never as one average alone;
* places with fewer than 10 reads are N, and the number of Ns is given with every genome;
* the amount of virus RNA is known and is reported with the genome;
* the lineage comes with the name and version of the program and of the designation list;
* a negative control went through the whole process.

## What goes wrong

* **Forgetting to trim the primers.** The reads then carry the primer letters, and a real mutation under a primer is diluted. In step 3 the share of a pure mutation fell to 51.1 %. A sixth of this genome lies under a primer.
* **Taking the reference from somewhere else.** The primer file holds places, not sequences. Against another version of the genome the numbers can point to other letters, and the trimming cuts the wrong places.
* **Believing a letter because many reads show it.** With few virus copies, hundreds of reads can come from one molecule. Look at the amount of virus as well as the depth.
* **Reading an N as "no mutation".** An N means we did not look. A sample with 19,750 Ns has not shown that it lacks a mutation anywhere.
* **Believing a lineage without the quality.** Nextclade gives a lineage for a genome that is two thirds unknown. The quality column, the number of missing places and the depth must be reported with it.
* **Trusting the frequency of a variant under a primer.** Even after trimming, an amplicon whose primer has a mismatch can give a biased frequency (Grubaugh *et al.*, 2019). Minority variants from such amplicons need care, which is the subject of lesson 30b.
* **Comparing Ct values between laboratories.** Without a standard curve a Ct is not a number of copies, and two laboratories with different efficiencies give different Ct for the same sample.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Reference genome Wuhan-Hu-1 | RefSeq NC_045512.2 | public domain (NCBI) |

## Sources

- Aksamentov I, Roemer C, Hodcroft E, Neher R (2021). Nextclade: clade assignment, mutation calling and quality control for viral genomes. *Journal of Open Source Software* 6:3773. [doi](https://doi.org/10.21105/joss.03773)
- Grubaugh ND, et al. (2019). An amplicon-based sequencing framework for accurately measuring intrahost virus diversity using PrimalSeq and iVar. *Genome biology* 20:8. [doi](https://doi.org/10.1186/s13059-018-1618-7)
- Hadfield J, et al. (2018). Nextstrain: real-time tracking of pathogen evolution. *Bioinformatics (Oxford, England)* 34:4121-4123. [doi](https://doi.org/10.1093/bioinformatics/bty407)
- Li H, Durbin R (2009). Fast and accurate short read alignment with Burrows-Wheeler transform. *Bioinformatics (Oxford, England)* 25:1754-1760. [doi](https://doi.org/10.1093/bioinformatics/btp324)
- Li H, et al. (2009). The Sequence Alignment/Map format and SAMtools. *Bioinformatics (Oxford, England)* 25:2078-2079. [doi](https://doi.org/10.1093/bioinformatics/btp352)
- O'Toole Á, et al. (2021). Assignment of epidemiological lineages in an emerging pandemic using the [pangolin](../terms/pango-lineage.md) tool. *Virus evolution* 7:veab064. [doi](https://doi.org/10.1093/ve/veab064)
- Quick J, et al. (2017). Multiplex PCR method for MinION and Illumina sequencing of Zika and other virus genomes directly from clinical samples. *Nature protocols* 12:1261-1276. [doi](https://doi.org/10.1038/nprot.2017.066)
- Rambaut A, et al. (2020). A dynamic nomenclature proposal for SARS-CoV-2 lineages to assist genomic epidemiology. *Nature microbiology* 5:1403-1407. [doi](https://doi.org/10.1038/s41564-020-0770-5)
- Valesano AL, et al. (2021). Temporal dynamics of SARS-CoV-2 mutation accumulation within and across infected hosts. *PLoS pathogens* 17:e1009499. [doi](https://doi.org/10.1371/journal.ppat.1009499)
- Wu F, et al. (2020). A new coronavirus associated with human respiratory disease in China. *Nature* 579:265-269. [doi](https://doi.org/10.1038/s41586-020-2008-3)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 29: Shotgun metagenomics](topic-29-shotgun-metagenomics.md) | Next: [Topic 14: Bulk RNA-seq](topic-14-bulk-rna-seq.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
