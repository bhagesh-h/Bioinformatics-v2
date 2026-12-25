# Topic 29: Shotgun metagenomics

**Notebook:** `29a` [Python](../../modules/29_shotgun_metagenomics/29a_who_is_there.ipynb), step 15 of 31 in the [reading order](../guide/reading-order.md).

## The question

We break all DNA of a sample into short pieces and [read](../terms/read.md) them. The pieces come from many species, all mixed together. How do we find out which species each piece came from, and how much DNA of each species there was?

## The biology in one picture

![Three ways to find the species](../../modules/29_shotgun_metagenomics/figures/Sharpton2014_fig2.jpg)

**Figure 1. From mixed reads to a list of species.** Left: the reads. Each color is a species, but in reality we do not see the colors. There are three ways. **Top, [marker genes](../terms/marker-gene.md):** use only the reads that hit certain well-known genes, and ignore the others. **Middle, [binning](../terms/binning.md):** give a name to every read. This can be done by the composition of the sequence, by a comparison with a collection of sequences, or by [alignment](../terms/alignment.md) to whole genomes. **Bottom, [assembly](../terms/assembly.md):** first join the reads to longer pieces, or even to whole genomes.

**What to take from it:** all three ways end with a table of species and amounts. **This lesson takes the middle way: each read is compared with a collection of genomes.** Lesson 29b takes the way at the bottom.

*Source: Fig. 2 of Sharpton (2014), Frontiers in Plant Science 5:209, [10.3389/fpls.2014.00209](https://doi.org/10.3389/fpls.2014.00209). CC BY.*

## Key equations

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

## The steps, and where they come from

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

## Diagnostics

* [ ] Empty controls and, if possible, a [mock community](../terms/mock-community.md) were sequenced with the samples.
* [ ] Reads were checked and [trimmed](../terms/trimming.md) (module 03), and host reads were removed.
* [ ] Name, date and content of the collection are written down.
* [ ] The confidence limit was chosen before looking at the result, and is written down.
* [ ] The share of reads without a name is reported.
* [ ] Bracken was used with the right read length.
* [ ] Important or surprising species were checked: different words, or an alignment to the genome.
* [ ] The text says whether the shares are shares of DNA or of cells.

## What goes wrong

* **To trust each name in the list.** Eight species that were not there got up to 287 of 2 million pairs. Set a lower limit, and look at the different words.
* **To forget what is not in the collection.** Its reads do not only stay without a name. In our test, half of them went to a relative.
* **To compare results from two different collections.** The names and the shares depend on the collection. Use one for the whole study.
* **To leave out the host.** In samples from people, include the human genome in the collection, or remove human reads before (Lu *et al.*, 2022).
* **To use only the reads at the species level.** Reads from shared parts stop higher. Use Bracken.
* **To mix up shares of DNA and shares of cells.** They can differ by more than a factor of two.
* **To read "DNA is there" as "the species is alive".** DNA stays in the environment after a cell has died (Quince *et al.*, 2017).
* **To forget the controls.** Lesson 28c shows how DNA from the laboratory gets into the list.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Mock community of ten microbes in known amounts, Illumina | ENA ERR2984773 (PRJEB29504) | INSDC open data |

## Sources

- Blanco-Míguez A, et al. (2023). Extending and improving metagenomic taxonomic profiling with uncharacterized species using MetaPhlAn 4. *Nature biotechnology* 41:1633-1644. [doi](https://doi.org/10.1038/s41587-023-01688-w)
- Lu J, Breitwieser FP, Thielen P, Salzberg SL (2017). Bracken: estimating species abundance in [metagenomics](../terms/metagenome.md) data. *PeerJ. Computer science* 3:e104. [doi](https://doi.org/10.7717/peerj-cs.104)
- Lu J, et al. (2022). Metagenome analysis using the Kraken software suite. *Nature protocols* 17:2815-2839. [doi](https://doi.org/10.1038/s41596-022-00738-y)
- Meyer F, et al. (2022). Critical Assessment of Metagenome Interpretation: the second round of challenges. *Nature methods* 19:429-440. [doi](https://doi.org/10.1038/s41592-022-01431-4)
- Nicholls SM, Quick JC, Tang S, Loman NJ (2019). Ultra-deep, long-read nanopore sequencing of mock microbial community standards. *GigaScience* 8:giz043. [doi](https://doi.org/10.1093/gigascience/giz043)
- Quince C, Walker AW, Simpson JT, Loman NJ, Segata N (2017). Shotgun metagenomics, from sampling to analysis. *Nature biotechnology* 35:833-844. [doi](https://doi.org/10.1038/nbt.3935)
- Sharpton TJ (2014). An introduction to the analysis of shotgun metagenomic data. *Frontiers in plant science* 5:209. [doi](https://doi.org/10.3389/fpls.2014.00209)
- Wood DE, Lu J, Langmead B (2019). Improved metagenomic analysis with Kraken 2. *Genome biology* 20:257. [doi](https://doi.org/10.1186/s13059-019-1891-0)
- Wood DE, Salzberg SL (2014). Kraken: ultrafast metagenomic sequence classification using exact alignments. *Genome biology* 15:R46. [doi](https://doi.org/10.1186/gb-2014-15-3-r46)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 28: Amplicon microbiome (16S)](topic-28-amplicon-microbiome-16s.md) | Next: [Topic 14: Bulk RNA-seq](topic-14-bulk-rna-seq.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
