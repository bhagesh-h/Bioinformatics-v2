# Topic 4: Sequence alignment

**Notebook:** `04` [Python](../../modules/04_sequence_alignment/04_sequence_alignment.ipynb), step 4 of 37 in the [reading order](../guide/reading-order.md).

## The question

Where in the genome does a [read](../terms/read.md) come from, and how sure are we? And how do we see that two proteins are related?

## The biology in one picture

![How genes multiply and split](../../modules/04_sequence_alignment/figures/Fang2010_fig2.jpg)

**Figure 1. The history of one gene in six species.** (a) Top left: the tree of the species A to F. Bottom left: the tree of the genes `a1` to `f2`, one letter per species. Right: both trees laid on top of each other. The dashed tube is the species tree, the solid lines are the genes inside it. At a star the gene was copied within a genome (**duplication**). At an equals sign a copy was lost. D1 happened only in species B. D2 and D3 happened before later species split, so several species carry both copies. (b) The same tree again, with D1 seen closely: a very young copy, which may still do the same work.

**What to take from it:** there are two ways to be related. Genes that were separated because the **species** split are called **orthologs**. Genes that were separated because the **gene** was copied are called **paralogs**. The alpha and beta chains of haemoglobin, which we compare below, are two different genes in the same genome.

*Source: Fig. 2 of Fang et al. (2010), PLoS Computational Biology 6:e1000703, [10.1371/journal.pcbi.1000703](https://doi.org/10.1371/journal.pcbi.1000703). CC BY.*

## Key equations

**Global [alignment](../terms/alignment.md).** Give each pair of equal letters a reward, each mismatch and each gap a penalty $g$. $H_{ij}$ is the best score for the first $i$ letters of one sequence and the first $j$ of the other. The last column of such an alignment has only three forms: two letters, or a gap on either side. So

$$H_{ij} = \max \begin{cases} H_{i-1,\,j-1} + s(a_i, b_j) & \text{two letters}\\ H_{i-1,\,j} + g & \text{gap in } b\\ H_{i,\,j-1} + g & \text{gap in } a \end{cases}$$

Fill the table from the top left. The score stands at the bottom right. This way of building a big answer from small ones is called **dynamic programming**.

**Local alignment.** Add a fourth choice: 0. It means "start fresh here". The best score can now stand anywhere in the table.

**Gaps.** One event can remove several letters at once. So a gap of length $l$ costs $o + l \cdot e$, with a high cost $o$ for opening it and a low cost $e$ for each letter. We use $11 + l$. The first missing letter costs 12, each further one 1.

**Letter scores.** For proteins, some exchanges are common in related sequences and others are rare. The score is a log ratio

$$s(a,b) \propto \log \frac{\text{how often } a \text{ and } b \text{ stand together in related proteins}}{\text{how often this would happen by chance}} \tag{4.1}$$

A positive value means "more often than by chance". The table [BLOSUM62](../terms/substitution-matrix.md) comes from conserved blocks of related proteins (Henikoff & Henikoff, 1992‡).

**Is the score good, or just luck?** A large database always holds something that fits a little. The expected number of chance hits with score $S$ or more is the **[E-value](../terms/e-value.md)**

$$E = K\, m\, n\, e^{-\lambda S} \tag{4.2}$$

with the length $m$ of your sequence and the total length $n$ of the database. $K$ and $\lambda$ depend on the scoring. *Example.* If the database becomes ten times larger, the same score has a ten times larger E-value.

**A compressed index.** Write down all rotations of the text, sort them, and keep the last letter of each line. This is the Burrows-Wheeler transform, $B$. The list of starting places in the sorted order is the **suffix array**.

![Building the index for the word googol](../../modules/04_sequence_alignment/figures/Li2009bwa_fig2.jpg)

**Figure 3. The index of the word "googol".** Left: the word with an end mark `$`, turned by one letter each time. The dashed box gives the starting place. Right: the same seven lines in alphabetical order. The dashed box now reads 6, 3, 0, 5, 2, 4, 1. This is the suffix array. The last column, read downwards, is `lo$oogg`. This is $B$.

**What to take from it:** in the sorted list, all places that start with the same letters lie next to each other. A search only has to find the first and the last line of this block.

*Source: Fig. 2 of Li & Durbin (2009), Bioinformatics 25:1754, [10.1093/bioinformatics/btp324](https://doi.org/10.1093/bioinformatics/btp324). CC BY-NC.*

**Search from the end.** Let $C(a)$ be the number of letters in the text smaller than $a$, and $O(a,i)$ the number of $a$ in the first part of $B$ up to line $i$. If the block for a word $W$ goes from line $\underline R$ to line $\overline R$, then the block for $aW$ is

$$\underline R(aW) = C(a) + O(a, \underline R(W) - 1) + 1, \qquad \overline R(aW) = C(a) + O(a, \overline R(W)) \tag{4.3}$$

The work grows with the length of the word, not with the size of the genome (Li & Durbin, 2009).

**Mapping quality.** It uses the scale of module 03, but for the place, not for a letter:

$$Q = -10 \log_{10} P(\text{the place is wrong}) \tag{4.4}$$

$Q = 20$ states a chance of 1 in 100, and $Q = 0$ means "I do not know". Aligners estimate it from the distance between the best and the second best place. For example, minimap2 uses

$$Q = 40\,\left(1 - \frac{f_2}{f_1}\right) \cdot \min\!\left(1, \frac{m}{10}\right) \cdot \ln f_1 \tag{4.5}$$

where $f_1$ and $f_2$ are the scores of the best and the second best chain and $m$ is the number of seeds (Li, 2018). If both places are equally good, $f_1 = f_2$ and $Q = 0$.

## The steps, and where they come from

| Step | Tool | Why this one | Setting that matters | Source |
|---|---|---|---|---|
| Compare two whole sequences | global alignment | uses every letter | letter scores, gap costs | Needleman & Wunsch 1970† |
| Find the best common part | local alignment | ignores ends that do not fit | the same | Smith & Waterman 1981† |
| Search a protein database | BLAST | local alignment made fast, with E-values | E-value limit | Altschul 1990‡, 1997‡ |
| Short reads on a genome | BWA-MEM, Bowtie 2 | exact seeds from a compressed index | largest fragment length | Li 2013, Langmead 2012 |
| Long reads on a genome | minimap2 | few seeds per read, then chaining | preset for the read type | Li 2018 |
| Sort, index, count, view | SAMtools, IGV | the standard file format | flags, mapping quality | Li 2009, Danecek 2021, Robinson 2011 |
| Compare with genes and regions | BEDTools | fast overlap of places | minimum overlap | Quinlan 2010 |

## Diagnostics

- [ ] The aligner fits the read type (short, long, [spliced](../terms/splicing.md) RNA) and the read length.
- [ ] The reference is written down with its version.
- [ ] For pairs: the largest fragment length fits my [library](../terms/library.md).
- [ ] I looked at `samtools flagstat`: share aligned, share of proper pairs.
- [ ] I chose the [mapping quality](../terms/mapping-quality.md) filter for this aligner, not from habit.
- [ ] [BAM](../terms/bam-and-sam.md) files are sorted and indexed, and carry a read group with the sample name.
- [ ] I looked at some important places by eye, for example in IGV.

## What goes wrong

* **Percent equal letters without the length** says nothing (step 1).
* **E-values depend on the database.** The same hit can be good in a small database and worthless in a big one (exercise 2).
* **Mapping quality is not alignment quality.** A perfect alignment has quality 0 if it fits two places.
* **Do not compare mapping qualities between tools.**
* **Counting from 0 or from 1.** SAM and GFF count from 1, BED counts from 0 and leaves the end out. In step 5 we subtract 1 for this reason.
* **Same genome version everywhere.** Reads, genes and regions must use the same reference file.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Human proteins, globin family alignment, crystals 1TUP, 1C26, 1MBN and 1A3N, and 213 AlphaFold models | UniProt, PDB, AlphaFold DB | CC BY 4.0 / CC0 |

## Sources

- Alser M, et al. (2021). Technology dictates algorithms: recent developments in read alignment. *Genome biology* 22:249. [doi](https://doi.org/10.1186/s13059-021-02443-7)
- Altschul SF, et al. (1997). Gapped [BLAST](../terms/blast.md) and PSI-BLAST: a new generation of protein database search programs. *Nucleic acids research* 25:3389-3402. [doi](https://doi.org/10.1093/nar/25.17.3389)
- Danecek P, et al. (2021). Twelve years of SAMtools and BCFtools. *GigaScience* 10:giab008. [doi](https://doi.org/10.1093/gigascience/giab008)
- Fang G, Bhardwaj N, Robilotto R, Gerstein MB (2010). Getting started in gene orthology and functional analysis. *PLoS computational biology* 6:e1000703. [doi](https://doi.org/10.1371/journal.pcbi.1000703)
- Henikoff S, Henikoff JG (1992). Amino acid substitution matrices from protein blocks. *Proceedings of the National Academy of Sciences of the United States of America* 89:10915-10919. [doi](https://doi.org/10.1073/pnas.89.22.10915)
- Langmead B, Salzberg SL (2012). Fast gapped-read alignment with Bowtie 2. *Nature methods* 9:357-359. [doi](https://doi.org/10.1038/nmeth.1923)
- Li, Heng (2013). Aligning sequence reads, clone sequences and [assembly](../terms/assembly.md) [contigs](../terms/contig.md) with BWA-MEM. *arXiv*. [doi](https://doi.org/10.48550/arXiv.1303.3997)
- Li H (2018). Minimap2: pairwise alignment for nucleotide sequences. *Bioinformatics (Oxford, England)* 34:3094-3100. [doi](https://doi.org/10.1093/bioinformatics/bty191)
- Li H, Durbin R (2009). Fast and accurate short read alignment with Burrows-Wheeler transform. *Bioinformatics (Oxford, England)* 25:1754-1760. [doi](https://doi.org/10.1093/bioinformatics/btp324)
- Li H, et al. (2009). The Sequence Alignment/Map format and SAMtools. *Bioinformatics (Oxford, England)* 25:2078-2079. [doi](https://doi.org/10.1093/bioinformatics/btp352)
- Quinlan AR, Hall IM (2010). BEDTools: a flexible suite of utilities for comparing genomic features. *Bioinformatics (Oxford, England)* 26:841-842. [doi](https://doi.org/10.1093/bioinformatics/btq033)
- Robinson JT, et al. (2011). Integrative genomics viewer. *Nature biotechnology* 29:24-26. [doi](https://doi.org/10.1038/nbt.1754)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 3: Read quality control](topic-3-read-quality-control.md) | Next: [Topic 5: Germline small variants](topic-5-germline-small-variants.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
