# Topic 30: Pathogen genomics

**Notebook:** `30a` [Python](../../modules/30_pathogen_genomics/30a_from_amplicons_to_a_consensus_genome.ipynb), `30b` [Python](../../modules/30_pathogen_genomics/30b_rare_variants_inside_one_patient.ipynb), `30c` [Python](../../modules/30_pathogen_genomics/30c_from_a_genome_to_a_resistance_report.ipynb), step 16 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **30a, From [tiled amplicons](../terms/primer-scheme.md) to a [consensus genome](../terms/consensus-genome.md).** A swab from a patient holds a little virus RNA and a great deal of human RNA. How do we [read](../terms/read.md) the whole virus genome out of it, and how do we know that the genome we get is right?
- **30b, Rare variants inside one patient.** The virus genomes inside one patient are not all the same. How rare can a variant be so that we still find it? And how do we know that it is real?
- **30c, From a bacterial genome to a resistance report.** A patient has an infection with *Klebsiella pneumoniae*. The laboratory grows the bacterium and tests it against one drug after another, which takes a day or two. The genome can be read in the same time. Does the genome say which drug still works, and how often is it right?

## The biology in one picture

![Experimental and computational workflow of PrimalSeq and iVar](../../modules/30_pathogen_genomics/figures/Grubaugh2019_fig6.jpg)

**Figure 1. The whole way from the tube to the variants.** The left column names each step, the middle shows the material splitting into two [PCR](../terms/pcr.md) reactions and coming back together, and the right column gives the authors' recommendation for that step. The upper part, on the light [background](../terms/background.md), is the laboratory work called PrimalSeq: RNA extraction, qRT-PCR to measure how much virus is there, cDNA synthesis, the multiplex PCR in two reactions with overlapping amplicons, [library](../terms/library.md) preparation and deep sequencing. The lower part, on the blue background, is the program iVar: [alignment](../terms/alignment.md) to a reference, [trimming](../terms/trimming.md) of the primers and of low quality reads, variant calling, and combining technical [replicates](../terms/replicate.md).

**What to take from it:** the right column holds the numbers we work with. **More than 1,000 virus copies per sample, more than 400 reads on each place, and only variants above 3 % that are seen in all replicates.** The other recommendations are the two pools and the paired reads of 250 letters. This lesson walks the upper half of the computational part, as far as the consensus genome. Lesson 30b does the lower half, the variants inside one host.

*Source: Grubaugh ND, Gangavarapu K, Quick J, et al. An amplicon-based sequencing framework for accurately measuring intrahost virus diversity using PrimalSeq and iVar. Genome Biology 2019, Figure 6. DOI: [10.1186/s13059-018-1618-7](https://doi.org/10.1186/s13059-018-1618-7). Licence: CC BY 4.0.*

## Key equations

### 30a: From tiled amplicons to a consensus genome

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

### 30b: Rare variants inside one patient

**1. Is the depth enough?** A variant has the frequency $f$, and $d$ reads lie on the place. The number of reads that show the variant follows a [binomial](../terms/binomial-distribution.md) distribution. We ask for at least 10 such reads, so the chance to find the variant is

$$P(X \ge 10) = 1 - \sum_{i=0}^{9} \binom{d}{i} f^i (1-f)^{d-i}. \tag{30.5}$$

**Example:** for $f = 2\,\%$ the chance is 28 % with 400 reads, and 99.5 % with 1,000 reads.

**2. Are there enough molecules?** Reads are copies of molecules. If only a few molecules with the variant went into the tube, more reads do not help. The number of these molecules follows a [Poisson](../terms/poisson-distribution.md) distribution with mean $\lambda$. The chance to have none at all is

$$P(0) = e^{-\lambda}. \tag{30.6}$$

**Example:** take one microlitre with 100 virus copies and a variant of 2 %. We expect $\lambda = 2$ molecules. The chance to have none is $e^{-2} = 13.5\,\%$. The chance to have five or more, so that the variant looks more than twice as common, is 5.3 %. With 1,000 copies $\lambda$ is 20, and both cases almost never happen.

**3. Do both strands agree?** A true variant should appear on reads of both strands. We write the reads as a table with two rows (variant, reference) and two columns (forward, reverse). [Fisher's exact test](../terms/hypergeometric-test.md) gives the chance to see such a table, or a more uneven one, if the strand does not matter.

**Example:** the reference has 480 forward and 500 reverse reads. A variant with 11 forward and 9 reverse reads gives $p = 0.66$, so there is no sign of a problem. A variant with 20 forward and 0 reverse reads gives $p = 1.6 \cdot 10^{-6}$, and we remove it.

**4. [Many tests](../terms/multiple-testing.md).** We test thousands of places, so some small [p-values](../terms/p-value.md) appear by chance. The Bonferroni correction multiplies each p-value by the number of tests. With 2,718 tests, a variant is removed only if its own p-value is below $0.05 / 2718 = 1.8 \cdot 10^{-5}$.

### 30c: From a bacterial genome to a resistance report

**1. How a [sequence type](../terms/sequence-type.md) is built.** Seven housekeeping genes are cut out of the genome and compared with every [allele](../terms/allele.md) that PubMLST holds for that gene. Each gene gets the number of the allele it matches exactly. The seven numbers together are the **allelic profile**, and a profile that has been seen before has a number, the **sequence type (ST)**. With $n_i$ known alleles at gene $i$ the number of possible profiles is

$$\prod_{i=1}^{7} n_i, \tag{30.7}$$

which for *Klebsiella* is far larger than the number of profiles that exist. A match has to be exact: one letter of difference makes a new allele, and a profile with a new allele has no number until a curator gives it one.

**2. How good is a prediction.** Each test of one isolate against one antibiotic gives two words: what the genes predict, and what the laboratory measured. Four counts follow.

|  | laboratory resistant | laboratory susceptible |
| --- | --- | --- |
| **predicted resistant** | $TP$ | $FP$ |
| **predicted susceptible** | $FN$ | $TN$ |

$$\text{consistency} = \frac{TP + TN}{TP + FP + FN + TN}, \qquad \text{PPV} = \frac{TP}{TP + FP}, \qquad \text{NPV} = \frac{TN}{TN + FN}. \tag{30.8}$$

PPV asks: if the genes say resistant, how often is the isolate resistant? NPV asks the same for susceptible. An intermediate result counts as susceptible, as in the paper, because the gene list cannot tell an intermediate isolate from a susceptible one.

**3. The distance between two genomes without an alignment.** Mash cuts each genome into all its pieces of $k$ letters, hashes them, and keeps only the $s$ smallest hashes. This small set is the **sketch**. The share of hashes that two sketches share estimates the **[Jaccard index](../terms/jaccard-index.md)**

$$j = \frac{|A \cap B|}{|A \cup B|}, \tag{30.9}$$

the share of pieces that the two genomes have in common. From $j$ comes the Mash distance

$$D = -\frac{1}{k} \ln \frac{2j}{1 + j}, \tag{30.10}$$

which estimates the share of letters that differ. One minus $D$ is close to the average nucleotide identity. The sketch has $s$ hashes, so the error on $j$ is about $1/\sqrt{s}$: with $s = 10{,}000$ that is 1 %.

## The steps, and where they come from

### 30a: From tiled amplicons to a consensus genome

| Step | Program | What it does | Source |
| --- | --- | --- | --- |
| Tile the genome with PCR | ARTIC nCoV-2019 V3 primers | copies the virus, and only the virus | Quick *et al.*, 2017 |
| Align the reads | `bwa mem` 0.7.19 | puts every read on the reference genome | Li and Durbin, 2009 (lesson 04) |
| Cut the primers off | `ivar trim` 1.4.4 | removes the letters that came from the tube | Grubaugh *et al.*, 2019 |
| Count the letters at each place | `samtools mpileup` 1.24 | how often each letter was read | Li *et al.*, 2009 |
| Call the consensus | `ivar consensus` 1.4.4 | the most common letter, or N where the depth is too low | Grubaugh *et al.*, 2019 |
| Name the genome | `nextclade` 3.31.0 | clade, Pango lineage, mutations, quality | Aksamentov *et al.*, 2021 |

The settings for the consensus are the ones Valesano *et al.* (2021) used for this data. The most common letter wins when it has more than 50 % of the reads. Where fewer than 10 reads lie, the place becomes an N.

### 30b: Rare variants inside one patient

| Step | Program | What it does | Source |
| --- | --- | --- | --- |
| Align and trim | `bwa mem`, `ivar trim` | the same as in lesson 30a | Grubaugh *et al.*, 2019 |
| Count the letters | `samtools mpileup` 1.24 | which letters the reads show at each place | Li *et al.*, 2009 |
| List the variants | `ivar variants` 1.4.4 | frequency, depth, strand, quality and p-value for each variant | Grubaugh *et al.*, 2019 |
| Filter | our own code | the rules of the authors, one by one | Valesano *et al.*, 2021 |
| Compare the strands | Fisher's exact test (`scipy`) | removes variants seen mostly on one strand | Valesano *et al.*, 2021 |

### 30c: From a bacterial genome to a resistance report

| Step | Program | What it does | Source |
| --- | --- | --- | --- |
| Name the lineage | `mlst` 2.35.0 | seven housekeeping genes, compared with PubMLST | Jolley *et al.*, 2018 |
| Find resistance genes | `amrfinder` 4.2.22 | proteins against a curated catalogue and 798 models | Feldgarden *et al.*, 2021 |
| Predict the laboratory result | our own code | one rule per antibiotic, from the label of each gene | Feldgarden *et al.*, 2019 |
| Measure the distance between genomes | `mash` 2.3 | a sketch of hashed pieces instead of an alignment | Ondov *et al.*, 2016 |

## Diagnostics

### 30a: From tiled amplicons to a consensus genome

* the reference used for the alignment is the same genome the primer file was made for, checked letter by letter;
* the primers were trimmed, and the trimming was checked, for example by the read starts before and after;
* the depth is reported per sample and per amplicon, never as one average alone;
* places with fewer than 10 reads are N, and the number of Ns is given with every genome;
* the amount of virus RNA is known and is reported with the genome;
* the lineage comes with the name and version of the program and of the designation list;
* a negative control went through the whole process.

### 30b: Rare variants inside one patient

* the amount of virus is known, and samples with too little are left out;
* primers are trimmed (lesson 30a, step 3);
* the limits for frequency, depth, reads and quality are written in the report;
* both strands were compared, and places with reads from one strand only are marked;
* insertions, deletions and groups of close variants were checked in the reads;
* the method was tested with a known mixture;
* places that are wrong again and again are on a list.

### 30c: From a bacterial genome to a resistance report

* the version of the program and of the database are written in the report;
* the prediction table says, for every drug, which genes count and which do not;
* the intrinsic genes of the species are named, and it is clear whether they were used;
* the drugs without a rule are listed as "no prediction", not as "susceptible";
* intermediate results are counted one way, and that way is stated;
* the typing database and its date are given with the sequence type;
* a complete genome is used when the question is chromosome or [plasmid](../terms/plasmid.md).

## What goes wrong

### 30a: From tiled amplicons to a consensus genome

* **Forgetting to trim the primers.** The reads then carry the primer letters, and a real mutation under a primer is diluted. In step 3 the share of a pure mutation fell to 51.1 %. A sixth of this genome lies under a primer.
* **Taking the reference from somewhere else.** The primer file holds places, not sequences. Against another version of the genome the numbers can point to other letters, and the trimming cuts the wrong places.
* **Believing a letter because many reads show it.** With few virus copies, hundreds of reads can come from one molecule. Look at the amount of virus as well as the depth.
* **Reading an N as "no mutation".** An N means we did not look. A sample with 19,750 Ns has not shown that it lacks a mutation anywhere.
* **Believing a lineage without the quality.** Nextclade gives a lineage for a genome that is two thirds unknown. The quality column, the number of missing places and the depth must be reported with it.
* **Trusting the frequency of a variant under a primer.** Even after trimming, an amplicon whose primer has a mismatch can give a biased frequency (Grubaugh *et al.*, 2019). Minority variants from such amplicons need care, which is the subject of lesson 30b.
* **Comparing Ct values between laboratories.** Without a standard curve a Ct is not a number of copies, and two laboratories with different efficiencies give different Ct for the same sample.

### 30b: Rare variants inside one patient

* **Trusting the depth.** Our samples with 100 copies had a good depth and about 90 false variants each.
* **Trusting the p-value of the program.** After the p-value filter, 2,639 false variants were still there. The test asks if the machine misread the letters. An error made by the PCR is copied into many good reads, and this test cannot see it.
* **Comparing patients with different amounts of virus.** The one with less virus seems to have more variants. This is an effect of the method.
* **Believing shared variants.** Place 3,350 is "shared" by 30 of our 32 samples. Among patients this would look like an infection chain.
* **Copying a command without testing its flags.** One flag added three variants to most samples.

### 30c: From a bacterial genome to a resistance report

* **Counting intrinsic genes as resistance.** Every *K. pneumoniae* carries *fosA* and *oqxAB*. Counting them makes almost every isolate look resistant to the quinolones, and the consistency fell from 85.0 % to 77.1 % when we did.
* **Reading a gene as an [MIC](../terms/minimum-inhibitory-concentration.md).** A gene says that the cell can make an enzyme. Whether the drug still works depends on how much enzyme, on the porins, and on the drug. Our *bla*<sub>CTX-M-15</sub> isolates were 98 % resistant to cefotaxime and 81 % to ceftazidime.
* **Taking a sequence type as a distance.** ST258 and ST512 differ at one allele and are 99.9 % identical over the whole genome. Two isolates with unrelated numbers can be just as close.
* **Trusting a prediction for an inhibitor combination.** Six of the 30 drugs in this panel got no rule, and four of them are beta-lactams with an inhibitor. The gene list does not say how much enzyme the cell makes.
* **Mixing [contigs](../terms/contig.md) and complete genomes.** The question of chromosome or plasmid needs a complete genome. With contigs, a resistance gene sits on a piece whose home is unknown.
* **Forgetting that an intermediate result was counted as susceptible.** 135 of our 2,967 tests were intermediate. Another convention gives other numbers, so the convention belongs next to the result.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Reference genome Wuhan-Hu-1 | RefSeq NC_045512.2 | public domain (NCBI) |
| Primer places and reference of the ARTIC V3 tiled scheme | artic-network/primer-schemes, nCoV-2019 V3 | MIT |
| ARTIC V3 reads: two synthetic controls, two patient swabs, and 32 mixtures of two known RNAs | SRA PRJNA682212 | INSDC open data |
| 99 complete Klebsiella pneumoniae genomes with their laboratory susceptibility results | NCBI PRJNA717739 (RefSeq assemblies and BioSample antibiograms) | public domain (NCBI) |
| The curated catalogue and models that AMRFinderPlus searches | NCBI Bacterial Antimicrobial Resistance Reference Gene Database | public domain (NCBI) |

## Sources

- Aksamentov I, Roemer C, Hodcroft E, Neher R (2021). Nextclade: clade assignment, mutation calling and quality control for viral genomes. *Journal of Open Source Software* 6:3773. [doi](https://doi.org/10.21105/joss.03773)
- Feldgarden M, et al. (2019). Validating the AMRFinder Tool and Resistance Gene Database by Using Antimicrobial Resistance Genotype-Phenotype Correlations in a Collection of Isolates. *Antimicrobial agents and chemotherapy* 63:e00483-19. [doi](https://doi.org/10.1128/aac.00483-19)
- Feldgarden M, et al. (2021). AMRFinderPlus and the Reference Gene Catalog facilitate examination of the genomic links among antimicrobial resistance, stress response, and virulence. *Scientific reports* 11:12728. [doi](https://doi.org/10.1038/s41598-021-91456-0)
- Grubaugh ND, et al. (2019). An amplicon-based sequencing framework for accurately measuring intrahost virus diversity using PrimalSeq and iVar. *Genome biology* 20:8. [doi](https://doi.org/10.1186/s13059-018-1618-7)
- Hadfield J, et al. (2018). Nextstrain: real-time tracking of pathogen evolution. *Bioinformatics (Oxford, England)* 34:4121-4123. [doi](https://doi.org/10.1093/bioinformatics/bty407)
- Jolley KA, Bray JE, Maiden MCJ (2018). Open-access bacterial population genomics: BIGSdb software, the PubMLST.org website and their applications. *Wellcome open research* 3:124. [doi](https://doi.org/10.12688/wellcomeopenres.14826.1)
- Lam MMC, et al. (2021). A genomic surveillance framework and genotyping tool for Klebsiella pneumoniae and its related species complex. *Nature communications* 12:4188. [doi](https://doi.org/10.1038/s41467-021-24448-3)
- Li H, Durbin R (2009). Fast and accurate short read alignment with Burrows-Wheeler transform. *Bioinformatics (Oxford, England)* 25:1754-1760. [doi](https://doi.org/10.1093/bioinformatics/btp324)
- Li H, et al. (2009). The Sequence Alignment/Map format and SAMtools. *Bioinformatics (Oxford, England)* 25:2078-2079. [doi](https://doi.org/10.1093/bioinformatics/btp352)
- O'Toole Á, et al. (2021). Assignment of epidemiological lineages in an emerging pandemic using the [pangolin](../terms/pango-lineage.md) tool. *Virus evolution* 7:veab064. [doi](https://doi.org/10.1093/ve/veab064)
- Ondov BD, et al. (2016). Mash: fast genome and [metagenome](../terms/metagenome.md) distance estimation using MinHash. *Genome biology* 17:132. [doi](https://doi.org/10.1186/s13059-016-0997-x)
- Quick J, et al. (2017). Multiplex PCR method for [MinION](../terms/nanopore-sequencing.md) and Illumina sequencing of Zika and other virus genomes directly from clinical samples. *Nature protocols* 12:1261-1276. [doi](https://doi.org/10.1038/nprot.2017.066)
- Rambaut A, et al. (2020). A dynamic nomenclature proposal for SARS-CoV-2 lineages to assist genomic epidemiology. *Nature microbiology* 5:1403-1407. [doi](https://doi.org/10.1038/s41564-020-0770-5)
- Valesano AL, et al. (2021). Temporal dynamics of SARS-CoV-2 mutation accumulation within and across infected hosts. *PLoS pathogens* 17:e1009499. [doi](https://doi.org/10.1371/journal.ppat.1009499)
- Wu F, et al. (2020). A new coronavirus associated with human respiratory disease in China. *Nature* 579:265-269. [doi](https://doi.org/10.1038/s41586-020-2008-3)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 29: Shotgun metagenomics](topic-29-shotgun-metagenomics.md) | Next: [Topic 39: Viral genomics and viromes](topic-39-viral-genomics-and-viromes.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
