# Topic 29: Shotgun metagenomics

**Notebook:** `29a` [Python](../../modules/29_shotgun_metagenomics/29a_who_is_there.ipynb), `29b` [Python](../../modules/29_shotgun_metagenomics/29b_genomes_from_the_mixture.ipynb), step 15 of 41 in the [reading order](../guide/reading-order.md).

## The question

- **29a, Who is there? Naming the [reads](../terms/read.md) of a mixture.** We break all DNA of a sample into short pieces and read them. The pieces come from many species, all mixed together. How do we find out which species each piece came from, and how much DNA of each species there was?
- **29b, Genomes from a mixture: [assembly](../terms/assembly.md), [binning](../terms/binning.md) and quality.** We have short reads from ten species, all mixed together. Can we put the genome of each species together again, without knowing the genomes before? And how good are the genomes that we get?

## The biology in one picture

![Three ways to find the species](../../modules/29_shotgun_metagenomics/figures/Sharpton2014_fig2.jpg)

**Figure 1. From mixed reads to a list of species.** Left: the reads. Each color is a species, but in reality we do not see the colors. There are three ways. **Top, [marker genes](../terms/marker-gene.md):** use only the reads that hit certain well-known genes, and ignore the others. **Middle, binning:** give a name to every read. This can be done by the composition of the sequence, by a comparison with a collection of sequences, or by [alignment](../terms/alignment.md) to whole genomes. **Bottom, assembly:** first join the reads to longer pieces, or even to whole genomes.

**What to take from it:** all three ways end with a table of species and amounts. **This lesson takes the middle way: each read is compared with a collection of genomes.** Lesson 29b takes the way at the bottom.

*Source: Fig. 2 of Sharpton (2014), Frontiers in Plant Science 5:209, [10.3389/fpls.2014.00209](https://doi.org/10.3389/fpls.2014.00209). CC BY.*

## Key equations

### 29a: Who is there? Naming the reads of a mixture

**1. The best path.** Let $n_t$ be the number of [words of](../terms/k-mer.md) a read whose [lowest common ancestor](../terms/lowest-common-ancestor.md) is $t$. The score of a [taxon](../terms/taxonomy.md) adds up everything on the path from the root down to it:

$$\text{score}(t) = \sum_{a \,\text{on the path from the root to}\, t} n_a \tag{29.1}$$

The read gets the taxon with the highest score. If several taxa share the highest score, it gets their lowest common ancestor.

**2. The confidence of a name.** Let $C$ be the number of words that belong to the taxon $t$ or to something below it, and $Q$ the number of all words of the read. The confidence is $C/Q$. If it is below a limit that we choose, the program moves one step up in the tree and tests again. If even the root is below the limit, the read gets no name.

**Example:** a read has 100 words. 30 are typical for *E. coli*, 20 for the genus *Escherichia*, and 50 are unknown. The confidence is 0.3 for *E. coli* and 0.5 for *Escherichia*. With a limit of 0.4 the read is called *Escherichia*.

**3. Moving reads down with the rule of Bayes.** A read stopped at the genus $G$. Did it come from species $S_1$ or $S_2$?

$$P(S_i \mid G) = \frac{P(G \mid S_i)\,P(S_i)}{\sum_j P(G \mid S_j)\,P(S_j)} \tag{29.2}$$

* $P(G \mid S_i)$ is the probability that a read of this species stops at the genus. We get it by cutting the known genome into pieces and naming the pieces;
* $P(S_i)$ is the amount of the species. We estimate it from the reads that did reach the species.

**Example:** species A has 900 reads at the species and B has 100. In both genomes, 90 % of the pieces reach the species and 10 % stop at the genus. Then $P(A \mid G) = 0.1 \cdot 1000 / (0.1 \cdot 1000 + 0.1 \cdot 111) = 0.9$. Of 50 reads at the genus, A gets 45 and B gets 5.

**4. From DNA to genome copies.** A species with a large genome has more DNA per cell. If $d_i$ is the share of the DNA and $L_i$ the genome size:

$$\text{share of the genome copies}_i = \frac{d_i / L_i}{\sum_j d_j / L_j} \tag{29.3}$$

**Example:** two species have the same amount of DNA. One genome has 2 million letters, the other 6 million. Then the first has three times as many genome copies: 75 % against 25 %.

### 29b: Genomes from a mixture: assembly, binning and quality

**1. The signature.** There are $4^4 = 256$ words of four letters. We do not know which strand of the DNA a [contig](../terms/contig.md) shows. So a word and its reverse complement count as one: `AAAC` and `GTTT` are the same. 16 words are their own reverse complement, such as `ACGT`. This leaves

$$\frac{256 - 16}{2} + 16 = 136 \tag{29.4}$$

different words. The signature of a contig is the share of each of these 136 words.

**2. Joining signature and depth.** MetaBAT 2 gives each pair of contigs one score for the signature, $T$, and one for the depth, $D$. It multiplies them (Kang *et al.*, 2019):

$$S = T^{\,1-w} \cdot D^{\,w}, \qquad w = \frac{n}{n+1} \tag{29.5}$$

Here $n$ is the number of samples in which the contigs have enough reads. With one sample, $w = 1/2$, and both scores count the same. With nine samples, $w = 0.9$. **The more samples, the more the depth counts.** The contigs become the points of a network, the scores become its lines, and the program cuts the network into groups.

**3. Quality from marker genes.** Some genes occur exactly once in almost every bacterium. We take a list of $M$ such **marker genes** and look for them in a bin (Bowers *et al.*, 2017):

$$\text{completeness} = \frac{\text{markers found at least once}}{M}, \qquad \text{contamination} = \frac{\text{markers found at least twice}}{M} \tag{29.6}$$

**Example:** the list has 100 genes. In a bin we find 92 of them, and 3 of these twice. The [completeness](../terms/completeness-and-contamination.md) is 92 %, the contamination 3 %. The idea: if a gene that should be there once is there twice, the second copy probably comes from another genome.

![How CheckM works](../../modules/29_shotgun_metagenomics/figures/Parks2015_fig2.jpg)

**Figure 2. The program CheckM.** Upper box, done once by the authors: they take good known genomes and build a tree from them. For each branch of the tree, they find the genes that occur once in almost all of its members. Lower box, done for each new genome: find its place in the tree, then look for the marker genes of this branch.

**What to take from it:** the list of marker genes depends on the branch. A list for one group of bacteria can be longer than a list that must fit all bacteria. **More marker genes give a more exact estimate.** We make a simpler version in step 5: one list for all our bacteria.

*Source: Fig. 2 of Parks et al. (2015), Genome Research 25:1043, [10.1101/gr.186072.114](https://doi.org/10.1101/gr.186072.114). CC BY-NC.*

**4. Classes of quality** (Bowers *et al.*, 2017):

| class | completeness | contamination | also needed |
|---|---|---|---|
| high-quality draft | more than 90 % | less than 5 % | genes for 23S, 16S and 5S rRNA, and at least 18 tRNAs |
| medium-quality draft | 50 % or more | less than 10 % | |
| low-quality draft | less than 50 % | less than 10 % | |

## The steps, and where they come from

### 29a: Who is there? Naming the reads of a mixture

| step | what happens | source |
|---|---|---|
| 1 store fewer words | minimizers | Wood *et al.* 2019 |
| 2 our own classifier | words, lowest common ancestor, best path | our own code, after Wood and Salzberg 2014 |
| 3 Kraken 2 | the same with the real program | Wood *et al.* 2019 |
| 4 check | alignment to the ten true genomes | our own code |
| 5 correct the amounts | Bracken, and the same by hand | Lu *et al.* 2017 |
| 6 DNA or cells? | divide by the genome size | our own code |
| 7 a species is missing | the confidence limit, different words | manual of Kraken 2; Lu *et al.* 2022 |

**In real work** you do not build such a small collection. The authors of Kraken 2 offer ready ones with many thousands of genomes. A small collection has two advantages here: it needs 173 MB of memory, and we know exactly what is in it.

**Marker genes** are the other common way. MetaPhlAn 4 knows genes that occur in one species only. It has them for 26,970 groups at the level of species, and 4,992 of these groups have no species name yet (Blanco-Míguez *et al.*, 2023). It uses how often these genes were read, so a large genome does not count more than a small one (see step 6).

### 29b: Genomes from a mixture: assembly, binning and quality

| step | what happens | source |
|---|---|---|
| 1 assembly | join the reads to contigs with MEGAHIT | Li *et al.* 2015 |
| 2 where do the contigs come from? | alignment to the ten true genomes, for the check only | our own code |
| 3 signature and depth | count words of four letters, count reads | Kang *et al.* 2019 |
| 4 binning | MetaBAT 2 | Kang *et al.* 2019 |
| 5 quality | marker genes, by hand | Bowers *et al.* 2017, Parks *et al.* 2015 |
| 6 what is missing? | ribosomal genes | Bowers *et al.* 2017 |
| 7 the same by hand | our own grouping | our own code |
| 8 a second sample | binning with two depths per contig | Kang *et al.* 2019, Quince *et al.* 2017 |

## Diagnostics

### 29a: Who is there? Naming the reads of a mixture

* [ ] Empty controls and, if possible, a [mock community](../terms/mock-community.md) were sequenced with the samples.
* [ ] Reads were checked and [trimmed](../terms/trimming.md) (module 03), and host reads were removed.
* [ ] Name, date and content of the collection are written down.
* [ ] The confidence limit was chosen before looking at the result, and is written down.
* [ ] The share of reads without a name is reported.
* [ ] Bracken was used with the right read length.
* [ ] Important or surprising species were checked: different words, or an alignment to the genome.
* [ ] The text says whether the shares are shares of DNA or of cells.

### 29b: Genomes from a mixture: assembly, binning and quality

* [ ] Reads were checked, and reads of the host were removed.
* [ ] The share of reads that fit on the contigs is reported.
* [ ] The depth was calculated for all samples of the study, not only for one.
* [ ] Completeness and contamination are reported for each bin, with program and version.
* [ ] The class (high, medium, low) follows Bowers *et al.* 2017, including rRNA and tRNA genes.
* [ ] Bins with 10 % contamination or more were removed or sorted again.
* [ ] Contigs and reads without a bin are mentioned in the text.
* [ ] Missing genes are not called "absent in the species" without a check.

## What goes wrong

### 29a: Who is there? Naming the reads of a mixture

* **To trust each name in the list.** Eight species that were not there got up to 287 of 2 million pairs. Set a lower limit, and look at the different words.
* **To forget what is not in the collection.** Its reads do not only stay without a name. In our test, half of them went to a relative.
* **To compare results from two different collections.** The names and the shares depend on the collection. Use one for the whole study.
* **To leave out the host.** In samples from people, include the human genome in the collection, or remove human reads before (Lu *et al.*, 2022).
* **To use only the reads at the species level.** Reads from shared parts stop higher. Use Bracken.
* **To mix up shares of DNA and shares of cells.** They can differ by more than a factor of two.
* **To read "DNA is there" as "the species is alive".** DNA stays in the environment after a cell has died (Quince *et al.*, 2017).
* **To forget the controls.** Lesson 28c shows how DNA from the laboratory gets into the list.

### 29b: Genomes from a mixture: assembly, binning and quality

* **To call each bin a genome.** Two of our three largest bins held two species. Check the contamination first.
* **To take a mixed bin for a new species.** It seems to have the genes of both. This can lead to wrong conclusions about what a species can do.
* **To trust the completeness to the last percent.** One contig with many marker genes moved it by 13 points.
* **To expect the [16S](../terms/16s-rrna-gene.md) gene in the bin.** It can be missing because of its high depth.
* **To compare genes that are "missing" in a bin.** They may be in the genome, but in a contig without a bin.
* **To think of a bin as one strain.** If the sample has several strains of a species, a bin is a mixture of them. Bowers *et al.* (2017) speak of "population genomes". Close relatives also make the assembly worse. In a test with many strains, genomes with a close relative in the sample had 511 wrong letters per 100,000, the others 199 (Meyer *et al.*, 2022).
* **To forget the rare species.** Both yeasts were in the reads (lesson 29a), but not in the bins.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Mock community of ten microbes in known amounts, Illumina | ENA ERR2984773 (PRJEB29504) | INSDC open data |

## Sources

- Blanco-Míguez A, et al. (2023). Extending and improving metagenomic taxonomic profiling with uncharacterized species using MetaPhlAn 4. *Nature biotechnology* 41:1633-1644. [doi](https://doi.org/10.1038/s41587-023-01688-w)
- Bowers RM, et al. (2017). Minimum information about a single amplified genome (MISAG) and a [metagenome-assembled genome](../terms/metagenome-assembled-genome.md) (MIMAG) of bacteria and archaea. *Nature biotechnology* 35:725-731. [doi](https://doi.org/10.1038/nbt.3893)
- Chaumeil PA, Mussig AJ, Hugenholtz P, Parks DH (2019). GTDB-Tk: a toolkit to classify genomes with the Genome Taxonomy Database. *Bioinformatics (Oxford, England)*:btz848. [doi](https://doi.org/10.1093/bioinformatics/btz848)
- Chklovski A, Parks DH, Woodcroft BJ, Tyson GW (2023). CheckM2: a rapid, scalable and accurate tool for assessing microbial genome quality using machine learning. *Nature methods* 20:1203-1212. [doi](https://doi.org/10.1038/s41592-023-01940-w)
- Hyatt D, et al. (2010). Prodigal: prokaryotic gene recognition and translation initiation site identification. *BMC bioinformatics* 11:119. [doi](https://doi.org/10.1186/1471-2105-11-119)
- Kang DD, et al. (2019). MetaBAT 2: an adaptive binning algorithm for robust and efficient genome reconstruction from [metagenome](../terms/metagenome.md) assemblies. *PeerJ* 7:e7359. [doi](https://doi.org/10.7717/peerj.7359)
- Li D, Liu CM, Luo R, Sadakane K, Lam TW (2015). MEGAHIT: an ultra-fast single-node solution for large and complex metagenomics assembly via succinct [de Bruijn](../terms/de-bruijn-graph.md) graph. *Bioinformatics (Oxford, England)* 31:1674-1676. [doi](https://doi.org/10.1093/bioinformatics/btv033)
- Lu J, Breitwieser FP, Thielen P, Salzberg SL (2017). Bracken: estimating species abundance in metagenomics data. *PeerJ. Computer science* 3:e104. [doi](https://doi.org/10.7717/peerj-cs.104)
- Lu J, et al. (2022). Metagenome analysis using the Kraken software suite. *Nature protocols* 17:2815-2839. [doi](https://doi.org/10.1038/s41596-022-00738-y)
- Meyer F, et al. (2022). Critical Assessment of Metagenome Interpretation: the second round of challenges. *Nature methods* 19:429-440. [doi](https://doi.org/10.1038/s41592-022-01431-4)
- Nicholls SM, Quick JC, Tang S, Loman NJ (2019). Ultra-deep, long-read [nanopore](../terms/nanopore-sequencing.md) sequencing of mock microbial community standards. *GigaScience* 8:giz043. [doi](https://doi.org/10.1093/gigascience/giz043)
- Parks DH, Imelfort M, Skennerton [CT](../terms/ct-value.md), Hugenholtz P, Tyson GW (2015). CheckM: assessing the quality of microbial genomes recovered from isolates, single cells, and metagenomes. *Genome research* 25:1043-1055. [doi](https://doi.org/10.1101/gr.186072.114)
- Quince C, Walker AW, Simpson JT, Loman NJ, Segata N (2017). Shotgun metagenomics, from sampling to analysis. *Nature biotechnology* 35:833-844. [doi](https://doi.org/10.1038/nbt.3935)
- Sharpton TJ (2014). An introduction to the analysis of shotgun metagenomic data. *Frontiers in plant science* 5:209. [doi](https://doi.org/10.3389/fpls.2014.00209)
- Wood DE, Lu J, Langmead B (2019). Improved metagenomic analysis with Kraken 2. *Genome biology* 20:257. [doi](https://doi.org/10.1186/s13059-019-1891-0)
- Wood DE, Salzberg SL (2014). Kraken: ultrafast metagenomic sequence classification using exact alignments. *Genome biology* 15:R46. [doi](https://doi.org/10.1186/gb-2014-15-3-r46)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 28: Amplicon microbiome (16S)](topic-28-amplicon-microbiome-16s.md) | Next: [Topic 30: Pathogen genomics](topic-30-pathogen-genomics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
