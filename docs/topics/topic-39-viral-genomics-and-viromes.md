# Topic 39: Viral genomics and viromes

**Notebook:** `39a` [Python](../../modules/39_viral_genomics/39a_which_pieces_are_virus.ipynb), `39b` [Python](../../modules/39_viral_genomics/39b_is_the_piece_a_whole_virus.ipynb), `39c` [Python](../../modules/39_viral_genomics/39c_naming_grouping_and_the_host.ipynb), step 17 of 42 in the [reading order](../guide/reading-order.md).

## The question

- **39a, Which pieces are virus.** Bacteria can be named from one gene that every one of them carries. Viruses have no such gene. Given a pile of DNA, how do we decide which pieces came from a virus, and how do we find a virus that is sitting inside a bacterial genome?
- **39b, Is the piece a whole virus?** Lesson 39a ended with ten sequences that geNomad calls virus. A piece of a virus is also a virus, so that call says nothing about how much of a genome we are holding. How much of each genome is there, how much of what is left is host DNA that should not be there, and when can we say a genome is finished?
- **39c, Naming it, grouping it, and finding its host.** We have ten viral sequences, and for five of them we know how much of a genome is there. None of that says what they are. What can we call a virus when its closest named relative is far away, which of our sequences belong together, and which bacterium does each one infect?

## The biology in one picture

![Six measured features of viral and non-viral sequence, as boxplots by group](../../modules/39_viral_genomics/figures/Guo2021_fig2.jpg)

**Figure 1. The features that separate a viral sequence from a cellular one.** Six measurements over genomes of six kinds: non-viral (bacteria, archaea, fungi, protozoa and [plasmids](../terms/plasmid.md)), double-stranded DNA phages, nucleocytoplasmic large DNA viruses, RNA viruses, single-stranded DNA viruses, and Lavidaviridae. Top left: the share of genes that match a viral profile. It sits near zero for non-viral sequence and between a fifth and two thirds for the viral groups. Top right: the share of genes that match a bacterial profile, the mirror image. Middle left: how often the next gene is on the other strand. Middle right: genes per kilobase. Bottom left: [GC content](../terms/gc-content.md), which overlaps heavily between groups. Bottom right: a [ribosome](../terms/ribosome-profiling.md) binding [motif](../terms/motif.md) that only one group uses.

**What to take from it:** look at any one panel and the boxes overlap. GC content is useless on its own, gene density nearly so. The share of genes that match a viral profile is the strongest single feature, and even that has a long tail of non-viral sequence reaching up to 100 per cent. A tool that calls viruses has to combine the panels, and that is what both tools in this lesson do.

*Source: Fig. 2 of Guo et al. (2021), Microbiome 9:37, [10.1186/s40168-020-00990-y](https://doi.org/10.1186/s40168-020-00990-y), CC BY.*

## Key equations

### 39a: Which pieces are virus

**Two branches, two kinds of evidence.** geNomad scores a sequence twice (Figure 2). One branch [reads](../terms/read.md) the letters: the sequence is cut into [words of](../terms/k-mer.md) four, encoded, and passed through a neural network that returns three numbers, one each for chromosome, plasmid and virus. The other branch reads the genes: Prodigal finds the [open reading frames](../terms/open-reading-frame.md) and each one is matched against more than 200,000 marker profiles. From those matches come 25 summary features: how many genes hit a viral marker, how many hit a chromosomal one, gene density, the ribosome binding motif, and so on. They go into a tree ensemble that returns the same three numbers.

**Putting the branches together.** The two sets of scores form a matrix $S$ with two rows and three columns. The weight each branch gets is not fixed. It is computed from how many of the genes hit a marker at all, because a sequence with no marker hits has nothing for the gene branch to say:

$$A = \operatorname{softmax}\!\left(W_1 f + W_2\right), \qquad \text{aggregated score} = \operatorname{colmean}(S \odot A) \tag{39.1}$$

where $f$ holds the marker frequencies. Figure 2c shows the result: with no marker hits the gene branch gets half the weight, and as marker frequency rises its weight approaches one.

**From a score to a probability.** A score near one is not the same as a chance of one. geNomad can be calibrated. It first estimates what the sample is made of, then rescales the scores, so that a score of 0.9 means a nine in ten chance of being right. Figure 2d shows the mean absolute error between score and true probability falling from 0.2250, 0.1553 and 0.1149 to 0.0276, 0.0459 and 0.0251 for chromosome, plasmid and virus. We do not calibrate here, because calibration assumes the input is a [metagenome](../terms/metagenome.md) with a mixture of sources, and our input is one genome plus five controls.

**The [false discovery rate](../terms/false-discovery-rate.md).** For a set of sequences called at a given score, the false discovery rate is the share of them expected to be wrong:

$$\mathrm{FDR} = \frac{\text{false positives}}{\text{false positives} + \text{true positives}} \tag{39.2}$$

geNomad estimates it from its training data: for every score it knows how often a sequence of that score was in fact not a virus. Raising the cutoff lowers the FDR and loses true viruses. There is no cutoff that avoids both.

**Finding the border of a [prophage](../terms/prophage.md).** A prophage is a stretch of virus inside a long piece of host. geNomad walks along the genes of the [contig](../terms/contig.md) and gives each one a hidden label, virus or chromosome. The [labels](../terms/permutation-test.md) are not chosen one at a time, because a virus gene is far more likely next to another virus gene. A [conditional random field](../terms/conditional-random-field.md) models the chain: the probability of a whole path of labels $y$ given the observed gene evidence $x$ is

$$\Pr(y \mid x) = \frac{1}{Z(x)} \exp\left( \sum_i \psi(y_i, x_i) + \sum_i \phi(y_i, y_{i-1}) \right) \tag{39.3}$$

The first term rewards a label that fits the gene's own marker evidence, the second rewards a label that fits its neighbour, and $Z(x)$ makes the probabilities sum to one. The best path is found by dynamic programming. The stretches labelled virus become candidate islands. Those are merged, scored for marker [enrichment](../terms/enrichment.md), and [trimmed](../terms/trimming.md) back to a tRNA or an integrase, the genes that mark where a phage cut itself in (Figure 3a).

**How we score the result.** For each letter of the chromosome we know two things: whether RefSeq marks it as prophage, and whether geNomad calls it part of a provirus. That gives four counts, and from them

$$\text{precision} = \frac{TP}{TP + FP}, \qquad \text{sensitivity} = \frac{TP}{TP + FN}, \qquad \mathrm{MCC} = \frac{TP \cdot TN - FP \cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}} \tag{39.4}$$

[Precision](../terms/precision-and-recall.md) asks how much of what was called is right, sensitivity how much of what is right was called. The [Matthews correlation](../terms/matthews-correlation.md) combines all four counts. It stays honest when one class is far larger than the other, which is the case here: the prophages are 3.6 per cent of the chromosome.

**What you see**

* The genome, the annotation and the five phage genomes are small. The database is not: it holds the marker profiles and the trained models, and it is the reason this module needs 850 MB on disk.
* geNomad calls genes with a copy of Prodigal that knows the alternative genetic codes some phages use, which is why the version line names `prodigal-gv` and not `prodigal`.

### 39b: Is the piece a whole virus?

**[Completeness](../terms/completeness-and-contamination.md) from the closest relative.** CheckV predicts the proteins of the query and [aligns](../terms/alignment.md) them against the proteins of every genome in its collection of complete viral genomes. For each reference it computes two numbers: the [average amino acid identity](../terms/average-amino-acid-identity.md) of the aligned proteins, $\mathrm{AAI}$, and the alignment fraction, $\mathrm{AF}$, the share of the query's proteins that align at all. The reference with the highest

$$\text{alignment score} = \mathrm{AAI}(\%) \times \mathrm{AF}(\%) \tag{39.5}$$

is taken as the closest relative, and completeness is the length of the query's viral part against the length of that genome:

$$\text{completeness} = 100 \times \frac{\text{viral length of the query}}{\text{length of the closest complete genome}} \tag{39.6}$$

A query of 50 kb whose closest complete relative is 100 kb long is half a genome (Figure 2b).

**How sure that answer is.** The alignment score and the query length together say how much the estimate can be trusted. CheckV holds a table of error rates measured on sequences whose true completeness was known, indexed by those two numbers, and reads the expected error out of it. An expected error under 5 per cent is called high confidence, 5 to 10 per cent medium, and above 10 per cent low.

**When no relative is close enough.** If the AAI-based answer is low confidence, CheckV falls back to the [marker genes](../terms/marker-gene.md). Each of its HMMs comes with the lengths of all the complete genomes that carry it, so a query that hits that HMM can be compared with that distribution. The 90 per cent interval of those lengths gives an interval of completeness rather than a number, and CheckV reports its lower bound. A lower bound is a weaker claim than an estimate, and it is honest about being one.

**A closed genome without any reference.** A [direct terminal repeat](../terms/terminal-repeat.md) is a sequence that occurs at both ends of the contig. CheckV looks for one, checks that it is not a simple repeat by looking at how often the commonest base occurs in it, and reports it with the number of copies. This is evidence from the contig itself, so it does not depend on any reference being close.

**The error we measure.** For the twenty cut pieces and the five whole genomes we know the true completeness, so for each sequence the unsigned error is $|\hat{c} - c|$. We report the median of those and the Pearson correlation between estimate and truth, which is how Nayfach *et al.* report theirs (Figure 3).

**What you see**

* The archive is 1.7 GB and unpacks to 5.5 GB, and 6.4 GB once DIAMOND has indexed it. Most of that is the protein file of the [reference genomes](../terms/reference-genome.md).
* Building the index is a step the download does not do for you. It takes about twelve seconds and has to be done once.
* The reference collection holds complete viral genomes, both from GenBank and from metagenomes whose contigs ended in a direct terminal repeat. Everything this lesson says about completeness is relative to that collection.
* Release v1.5 is newer than the paper, and larger: 62,895 reference genomes against the 52,356 the paper describes. The marker set is unchanged at 15,958 profiles.

### 39c: Naming it, grouping it, and finding its host

**A name from many genes.** Every gene that hits a marker inherits that marker's [taxonomy](../terms/taxonomy.md). geNomad walks down the lineage from the root and keeps going while enough of the genes agree. The share that agrees at a rank is

$$\text{agreement} = \frac{\text{genes assigned at or below this rank}}{\text{genes with any taxonomy}} \tag{39.7}$$

and the lineage is cut where that share falls below the threshold. The output therefore carries two numbers worth reading: how many genes had any taxonomy at all, and how well they agreed.

**[Clustering](../terms/clustering.md) proteins.** MMseqs2 compares every protein against every other. Two proteins join a cluster when their identity is at least 30 per cent and the alignment covers at least half of the target sequence. Those two numbers are the `--min-seq-id` and `-c` settings in the command below. The output is a set of clusters, each with one representative. A cluster is a protein family, and no name is needed to make one.

**Counting what two genomes share.** With the proteins in clusters, two sequences $i$ and $j$ share a cluster if both contribute at least one protein to it. Write $C_i$ for the set of clusters sequence $i$ touches. The raw count is $|C_i \cap C_j|$. A share that does not grow with genome size is

$$J(i, j) = \frac{|C_i \cap C_j|}{|C_i \cup C_j|} \tag{39.8}$$

the [Jaccard index](../terms/jaccard-index.md). Both are used. A [gene-sharing network](../terms/gene-sharing-network.md) draws an edge when the count is high enough, and the count is usually judged against what two unrelated genomes of the same sizes would share by chance.

**A CRISPR array.** A CRISPR array is a repeat of fixed sequence occurring several times with spacers of similar length in between. We find one by looking for a word of 29 letters that occurs four or more times with every gap between consecutive copies in a narrow range, all inside a few kilobases. The pieces between the copies are the spacers, and each one is a record of a virus the host or its ancestors met. A spacer is a match to a phage when it aligns over its whole length with at most one or two mismatches, on either strand.

**Composition.** Count every word of four letters in a genome, add each word to its reverse complement because DNA has two strands, and divide by the total. That gives a vector $p$ of 256 numbers on the simplex. The distance between a phage and a candidate host is

$$d(v, h) = \sum_{w} \left| p_v(w) - p_h(w) \right| \tag{39.9}$$

the L1 distance between the two profiles. It is zero for identical composition and at most two. The candidate with the smallest distance is the [predicted host](../terms/host-prediction.md), and the method has no idea whether that candidate is even the right phylum.

**What you see**

* Five candidate hosts besides E. coli. *Shigella flexneri* is the near decoy: it sits inside the E. coli group in every phylogeny, and its GC content is within half a point of E. coli's. *Salmonella* is a more distant relative, and *Bacillus*, *Pseudomonas* and *Staphylococcus* are from other orders or phyla.
* GC content alone already separates the far candidates. E. coli is at 0.508, *Pseudomonas* at 0.666 and *Staphylococcus* at 0.329. It does nothing at all to separate E. coli from *Shigella*, which is at 0.507.
* The right answer for all five phages is E. coli. Whether a method that names *Shigella* instead should count as wrong is a question the last step comes back to.

## The steps, and where they come from

### 39a: Which pieces are virus

| step | what happens | source |
|---|---|---|
| 1 the input | the E. coli K-12 chromosome and five RefSeq phage genomes in one FASTA | NCBI RefSeq |
| 2 the truth | the prophage regions that RefSeq marks in the annotation | Wang *et al.* 2010 |
| 3 gene calling | genes predicted with Prodigal and matched against geNomad's marker profiles | Hyatt *et al.* 2010, Camargo *et al.* 2024 |
| 4 the two branches | a neural network on the sequence, a tree ensemble on the gene features | Camargo *et al.* 2024 |
| 5 proviruses | a conditional random field finds the border between host and virus | Camargo *et al.* 2024 |
| 6 the call | the score, the false discovery rate, and what moving the cutoff does | Camargo *et al.* 2024 |
| 7 the comparison | geNomad's boundaries against the annotated ones, letter by letter | Camargo *et al.* 2024 |

### 39b: Is the piece a whole virus?

| step | what happens | source |
|---|---|---|
| 1 the input | the ten calls of lesson 39a, plus twenty pieces cut to known lengths | Camargo *et al.* 2024 |
| 2 the database | CheckV's reference genomes and marker HMMs, with a DIAMOND index built once | Nayfach *et al.* 2021, Buchfink *et al.* 2015 |
| 3 contamination | genes annotated, host and viral regions separated, host regions trimmed | Nayfach *et al.* 2021 |
| 4 completeness | proteins aligned to the closest complete reference genome, length compared | Nayfach *et al.* 2021 |
| 5 the fallback | where no reference is close enough, a range from the lengths of genomes that carry the same HMM | Nayfach *et al.* 2021 |
| 6 closed genomes | direct and inverted terminal repeats, and complete proviruses | Nayfach *et al.* 2021 |
| 7 the report | five quality tiers, and the two the MIUViG standard asks for | Roux *et al.* 2019 |

### 39c: Naming it, grouping it, and finding its host

| step | what happens | source |
|---|---|---|
| 1 the name | geNomad's per-gene taxonomy, and the rank where the genes stop agreeing | Camargo *et al.* 2024, Turner *et al.* 2023 |
| 2 the groups | proteins clustered with MMseqs2, then counted pairwise | Steinegger and Söding 2017, Bin Jang *et al.* 2019 |
| 3 reading the groups | which sequences share proteins, and how many | Bin Jang *et al.* 2019 |
| 4 host by CRISPR | the repeat array found in the host genome, its spacers searched in the phages | Roux *et al.* 2023 |
| 5 host by homology | each phage aligned against five candidate genomes with BLAST | Roux *et al.* 2023 |
| 6 host by composition | tetranucleotide profiles of phage and candidate, compared | Roux *et al.* 2023 |
| 7 what to expect | the published evaluation of eleven host predictors, and of twelve identifiers | Roux *et al.* 2023, Ho *et al.* 2023, Wu *et al.* 2024 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Prophages inside the E. coli K-12 genome, plus five known phage genomes as positive controls | RefSeq, reuses the E. coli genome of module 04 | public domain (NCBI) |
| Marker and classifier database that geNomad needs. 842 MB: ask first | Zenodo 14886553 | CC BY 4.0 |
| Reference viral genomes and marker genes that CheckV needs. 1.7 GB | CheckV release v1.5 | public domain (JGI) |
| Five finished bacterial genomes used as candidate hosts for phage host prediction. 6.8 MB | RefSeq | public domain (NCBI) |

## Sources

- Bin Jang H, et al. (2019). Taxonomic assignment of uncultivated prokaryotic virus genomes is enabled by gene-sharing networks. *Nature biotechnology* 37:632-639. [doi](https://doi.org/10.1038/s41587-019-0100-8)
- Blattner FR, et al. (1997). The complete genome sequence of Escherichia coli K-12. *Science (New York, N.Y.)* 277:1453-1462. [doi](https://doi.org/10.1126/science.277.5331.1453)
- Buchfink B, Xie C, Huson DH (2015). Fast and sensitive protein alignment using DIAMOND. *Nature methods* 12:59-60. [doi](https://doi.org/10.1038/nmeth.3176)
- Camargo AP, et al. (2024). Identification of [mobile genetic elements](../terms/insertion-sequence.md) with geNomad. *Nature biotechnology* 42:1303-1312. [doi](https://doi.org/10.1038/s41587-023-01953-y)
- Eddy SR (2011). Accelerated Profile HMM Searches. *PLoS computational biology* 7:e1002195. [doi](https://doi.org/10.1371/journal.pcbi.1002195)
- Guo J, et al. (2021). VirSorter2: a multi-classifier, expert-guided approach to detect diverse DNA and RNA viruses. *Microbiome* 9:37. [doi](https://doi.org/10.1186/s40168-020-00990-y)
- Ho SFS, Wheeler NE, Millard AD, van Schaik W (2023). Gauge your phage: benchmarking of bacteriophage identification tools in metagenomic sequencing data. *Microbiome* 11:84. [doi](https://doi.org/10.1186/s40168-023-01533-x)
- Hyatt D, et al. (2010). Prodigal: prokaryotic gene recognition and translation initiation site identification. *BMC bioinformatics* 11:119. [doi](https://doi.org/10.1186/1471-2105-11-119)
- Laslett D, Canback B (2004). ARAGORN, a program to detect tRNA genes and tmRNA genes in nucleotide sequences. *Nucleic acids research* 32:11-16. [doi](https://doi.org/10.1093/nar/gkh152)
- Nayfach S, et al. (2021). CheckV assesses the quality and completeness of metagenome-assembled viral genomes. *Nature biotechnology* 39:578-585. [doi](https://doi.org/10.1038/s41587-020-00774-7)
- Nayfach S, et al. (2021). Metagenomic compendium of 189,680 DNA viruses from the human gut microbiome. *Nature microbiology* 6:960-970. [doi](https://doi.org/10.1038/s41564-021-00928-6)
- Roux S, et al. (2019). Minimum Information about an Uncultivated Virus Genome (MIUViG). *Nature biotechnology* 37:29-37. [doi](https://doi.org/10.1038/nbt.4306)
- Roux S, et al. (2023). iPHoP: An integrated machine learning framework to maximize host prediction for metagenome-derived viruses of archaea and bacteria. *PLoS biology* 21:e3002083. [doi](https://doi.org/10.1371/journal.pbio.3002083)
- Steinegger M, Söding J (2017). MMseqs2 enables sensitive protein sequence searching for the analysis of massive data sets. *Nature biotechnology* 35:1026-1028. [doi](https://doi.org/10.1038/nbt.3988)
- Turner D, et al. (2023). Abolishment of morphology-based taxa and change to [binomial](../terms/binomial-distribution.md) species names: 2022 taxonomy update of the ICTV bacterial viruses subcommittee. *Archives of virology* 168:74. [doi](https://doi.org/10.1007/s00705-022-05694-2)
- Wang X, et al. (2010). Cryptic prophages help bacteria cope with adverse environments. *Nature communications* 1:147. [doi](https://doi.org/10.1038/ncomms1146)
- Wu LY, et al. (2024). Benchmarking bioinformatic virus identification tools using real-world metagenomic data across biomes. *Genome biology* 25:97. [doi](https://doi.org/10.1186/s13059-024-03236-4)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 30: Pathogen genomics](topic-30-pathogen-genomics.md) | Next: [Topic 14: Bulk RNA-seq](topic-14-bulk-rna-seq.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
