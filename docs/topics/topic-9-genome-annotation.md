# Topic 9: Genome annotation

**Notebook:** `09a` [Python](../../modules/09_genome_annotation/09a_finding_genes_in_bacteria.ipynb), `09b` [Python](../../modules/09_genome_annotation/09b_names_for_genes.ipynb), `09c` [Python](../../modules/09_genome_annotation/09c_genes_with_introns.ipynb), step 9 of 32 in the [reading order](../guide/reading-order.md).

## The question

- **09a, Where are the genes? A gene finder for bacteria.** An [assembly](../terms/assembly.md) is a long row of four letters. How does a program find the genes in it, without knowing any gene before?
- **09b, What do the genes do? Names from relatives.** A gene finder gives us places in the genome, but no names. Where do names such as *dnaE* or "DNA polymerase" come from, and when can we trust them?
- **09c, Genes with [introns](../terms/exon-and-intron.md): finding human genes.** In bacteria, a gene is one piece. In humans, it is cut into many short pieces with long gaps between them. How does a program find the pieces, and how much do RNA [reads](../terms/read.md) help?

## The biology in one picture

![Genes on both strands](../../modules/09_genome_annotation/figures/Hyatt2010_fig2.jpg)

**Figure 1. A row of genes as a path.** Blue boxes are genes. They point in the direction in which they are read. Boxes above the grey line lie on one strand, boxes below on the other. The program walks from left to right. A red arrow from the begin of a box to its end is a gene **(a, f)**. A black arrow is the free space between two genes **(b, e, h, i)**. Other red arrows **(c, d, g)** join two genes that overlap a little.

**What to take from it:** genes lie on [both strands](../terms/strand-bias.md), close together, and may overlap by a few letters. So the task is not to judge each [open reading frame](../terms/open-reading-frame.md) alone. The task is to find the best **row** of genes. **We do this in step 3.**

*Source: Fig. 2 of Hyatt et al. (2010), BMC Bioinformatics 11:119, [10.1186/1471-2105-11-119](https://doi.org/10.1186/1471-2105-11-119). CC BY.*

## Key equations

### 09a: Where are the genes? A gene finder for bacteria

**1. How long are frames by chance?** Three of the 64 [codons](../terms/codon.md) are stops. If all codons were equally frequent, a row of $n$ codons without a stop has the probability $(61/64)^n$. **Example:** 0.8 % for 100 codons, and 0.00006 % for 300 codons. Long frames are rarely an accident.

**2. The coding score.** Count all [words of](../terms/k-mer.md) six letters (two codons) inside the training genes, and in the whole genome. The score of a word $w$ is

$$C(w) = \ln \frac{\text{share of } w \text{ in genes}}{\text{share of } w \text{ in the genome}} \tag{9.1}$$

**Example:** a word that makes up 0.10 % of the words in genes and 0.05 % of the genome has $\ln 2 = 0.7$. A word that is half as frequent in genes has $-0.7$. The score of a gene is the sum over its words.

**3. The best row.** Sort all candidates by their end. $B_i$ is the best sum that uses only the first $i$ candidates. For each candidate there are two choices: leave it out, or take it and add the best sum of everything that ends in front of it:

$$B_i = \max\left(B_{i-1},\; s_i + B_{j(i)}\right) \tag{9.2}$$

$s_i$ is its score, and $j(i)$ is the last candidate that ends before this one begins (60 shared letters are allowed). **Example:** A has score 50 and B has score 40, and they overlap. C has score 30 and fits to both. The best row is A and C with 80.

This way of working is called **dynamic programming**. Module 04 uses it to [align](../terms/alignment.md) two sequences.

**4. The start score.** The same idea: how frequent is a signal in front of our genes, compared with any possible start? Both start scores are added and multiplied by 4.25. This factor is from the Prodigal paper, where it was found by trying.

**5. Judge the result.** A gene counts as found if its stop codon is right. **[Sensitivity](../terms/precision-and-recall.md)** is the share of known genes that we find. **Precision** is the share of our genes that are known.

### 09b: What do the genes do? Names from relatives

**1. The [E-value](../terms/e-value.md).** How many hits with at least this score would we expect by chance? It depends on the bit score $S$, the length $m$ of our protein, and the number $n$ of all amino acids in the collection:

$$E = m \cdot n \cdot 2^{-S} \tag{9.3}$$

**Example:** a protein of 300 amino acids, a collection of 9 million, and a score of 50 bits: $E = 300 \cdot 9{,}000{,}000 \cdot 2^{-50} = 0.0000024$. Each bit more halves the E-value.

**What it does not say:** a small E-value means "these two are related". It does not mean "these two do the same".

**2. A profile of a family.** Instead of one relative, one can use many. Align all proteins of a family, and count for each position how often each amino acid is there. The score of an amino acid is

$$\log_2 \frac{\text{share at this position}}{\text{share in all proteins}} \tag{9.4}$$

**Example:** a position is glycine in 80 % of the family, and 7 % of all amino acids are glycine. Glycine scores $\log_2(0.80/0.07) = 3.5$ bits. An amino acid with a share of 1 % at this position and 7 % in general scores $-2.8$. So a profile knows which positions matter. With extra rules for missing and added letters, this is a **profile [hidden Markov](../terms/hidden-markov-model.md) model**. The collection HAMAP in step 3 consists of such models. Lesson 09c explains hidden Markov models.

### 09c: Genes with introns: finding human genes

**1. Points for a signal.** At each position $j$ of a signal we compare the share $p_j$ of a letter at real sites with its share $q$ everywhere:

$$\text{points} = \sum_j \ln \frac{p_j(\text{letter})}{q(\text{letter})} \tag{9.5}$$

**Example:** G is the fifth letter of the intron at 81 % of the real donors, but only 23 % of all letters are G. A G at this place gives $\ln(0.81/0.23) = 1.3$ points. A letter that is rare at real sites gives negative points.

**2. Points for coding sequence.** Words of six letters (two codons) have different frequencies in exons and introns. For each word we take $\ln(\text{share in coding sequence} / \text{share in introns})$. This is the same idea as in lesson 09a.

**3. A hidden Markov model.** We see the letters, but not the **state** of each letter: outside, exon or intron. The model has

* a probability for each letter in each state;
* a probability to move from one state to the next.

Each possible labelling of the sequence then has a probability. We multiply all steps, or add their logarithms.

**4. The algorithm of Viterbi.** A sequence of 60,000 letters has far too many labellings to try them all. But we do not need to. The best path that ends in state $s$ at letter $i$ must come from the best path to one of the states at letter $i-1$:

$$V_s(i) = \ln e_s(x_i) + \max_r \left[ V_r(i-1) + \ln a_{rs} \right] \tag{9.6}$$

Here $e_s(x_i)$ is the probability of the letter $x_i$ in state $s$, and $a_{rs}$ is the probability to move from $r$ to $s$. We go through the sequence once and remember where each maximum came from. At the end we walk back.

**Example:** two states. L likes A and T (0.4 each; C and G 0.1 each). H likes C and G (0.4 each; A and T 0.1 each). To stay costs $\ln 0.9 = -0.105$, to change costs $\ln 0.1 = -2.303$. Both states are equally likely at the start. The sequence begins with A, T:

* A in L: $\ln 0.5 + \ln 0.4 = -1.61$. A in H: $\ln 0.5 + \ln 0.1 = -3.00$.
* T in L: from L we get $-1.61 - 0.105 + \ln 0.4 = -2.63$. From H we get $-3.00 - 2.303 + \ln 0.4 = -6.21$. The maximum is $-2.63$, and it came from L.

Step 3 does the rest of this example.

## The steps, and where they come from

### 09a: Where are the genes? A gene finder for bacteria

| step | what happens | source |
|---|---|---|
| 1 all open reading frames | six frames, from 90 letters | Hyatt *et al.* 2010 |
| 2 learn what a gene looks like | words of six letters in long frames | Hyatt *et al.* 2010 |
| 3 the best row of genes | dynamic programming | Hyatt *et al.* 2010 |
| 4 the right start | start codon and Shine-Dalgarno sequence | Hyatt *et al.* 2010; Nakagawa *et al.* 2017 |
| 5 compare | our finder, Prodigal, the list of the NCBI | our own code |
| 6 errors in the assembly | missing letters break genes | our own code |

Our version is simpler than Prodigal. It takes the first training genes by length. Prodigal looks at [G and C](../terms/gc-content.md) in the three positions of the codon. Ours also knows fewer kinds of start signals, and it has one rule for all overlaps.

### 09b: What do the genes do? Names from relatives

| step | what happens | source |
|---|---|---|
| 1 run Prokka | genes, RNA and names in one command | Seemann 2014† |
| 2 RNA genes | compare with the known ones | our own code |
| 3 names | where they come from, and how many are the same | our own code |
| 4 the E-value | how surprising is a similarity? | module 04 |
| 5 distant relatives | names if all close relatives are hidden | our own code; the problem: Zallot *et al.* 2016 |

† We could not open this paper. What we say about Prokka comes from its own messages and results.

**Why Prokka and not Bakta?** Prokka brings its small collection with it. Bakta gives a name to more proteins (Schwengers *et al.*, 2021), but its database has a size of 53 GB in that paper. For your own work, Bakta is worth this space.

### 09c: Genes with introns: finding human genes

| step | what happens | source |
|---|---|---|
| 1 anatomy | lengths of exons and introns | Ensembl; Frankish *et al.* 2021 |
| 2 signals | the letters at the ends of introns | our own code |
| 3 the best path | the algorithm of Viterbi on a small example | our own code |
| 4 the gene model | a hidden Markov model with exons and introns | our own code; the idea: Burge and Karlin 1997†, Stanke and Waack 2003† |
| 5 RNA reads | align, count the introns | HISAT2: Kim *et al.* 2019 |
| 6 both together | extra points for introns seen in RNA | our own code; the idea of hints: Gabriel *et al.* 2024 |

† We could not open these two papers. They are the original papers of the programs Genscan and AUGUSTUS. Scalzitti *et al.* (2020) describe both programs as hidden Markov models.

**Why our own model and not AUGUSTUS or BRAKER3?** To see what happens inside. For a new genome, use BRAKER3. The exercises of this lesson show what our small model lacks.

## Diagnostics

### 09a: Where are the genes? A gene finder for bacteria

* [ ] The quality of the assembly was checked first.
* [ ] The number of genes and their mean length fit to related species.
* [ ] The genetic code is right for the species.
* [ ] Known genes that must be there were looked for.
* [ ] The version of the program is written down.

### 09b: What do the genes do? Names from relatives

* [ ] Program, version and database (with its date) are written down.
* [ ] The right kingdom and genetic code were chosen.
* [ ] The numbers of rRNA and tRNA genes fit to the species.
* [ ] The share of proteins without a name is reported.
* [ ] For important genes: identity and length of the hit were looked at, not only the name.
* [ ] All compared genomes were annotated in the same way.

### 09c: Genes with introns: finding human genes

* [ ] Repeats in the genome are masked before the search (lesson 08a shows how frequent they can be).
* [ ] The program was trained for this species, or trains itself.
* [ ] RNA from several tissues or conditions was used, and known proteins of related species.
* [ ] For each gene it is clear which evidence supports it.
* [ ] Number of genes, exons per gene and lengths were compared with related species.
* [ ] [Completeness](../terms/completeness-and-contamination.md) was tested with genes that all related species have (BUSCO).
* [ ] Program, versions, and the release of the reference are written down.

## What goes wrong

### 09a: Where are the genes? A gene finder for bacteria

* **To trust the number of genes.** Errors in the assembly raise it.
* **To trust each start.** Even Prodigal has 6 % other starts than the list. This matters if you look at the begin of a protein or at the region in front of the gene.
* **To expect short genes.** Below 90 letters, these programs do not search.
* **To use a bacterial gene finder for plants or animals.** It knows no introns. See 09b.

### 09b: What do the genes do? Names from relatives

* **To read the E-value as "same function".** It says only "related".
* **To trust an exact name from a distant relative.** Below about 50 % identical amino acids, write "similar to" or name the family only.
* **To copy a name that was itself copied.** Wrong names spread this way from genome to genome (Zallot *et al.*, 2016). Swiss-Prot is checked by experts, many other collections are not.
* **To count "hypothetical protein" as an error.** It is the honest answer if nothing is known.
* **To compare genomes that were annotated with different programs.** Many differences then come from the programs. Annotate all genomes again in the same way.

### 09c: Genes with introns: finding human genes

* **To use a bacterial gene finder for a genome with introns.** It looks for genes in one piece.
* **To use tables from another species, or from regions with another share of G and C.** In our test, one table for all regions cost 6 points of sensitivity and 20 points of precision.
* **To trust a predicted gene without evidence.** From the sequence alone, 45 of 367 genes were completely right.
* **To read "no RNA" as "no gene".** The gene may be silent in this sample.
* **To forget other [transcripts](../terms/transcript.md).** Many genes have more than one, and our model gives only one.
* **To give the reference as absolute truth.** The human list still changes: genes are added, corrected and removed (Frankish *et al.*, 2021).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

## Sources

- Burge C, Karlin S (1997). Prediction of complete gene structures in human genomic DNA. *Journal of molecular biology* 268:78-94. [doi](https://doi.org/10.1006/jmbi.1997.0951)
- Frankish A, et al. (2021). GENCODE 2021. *Nucleic acids research* 49:D916-D923. [doi](https://doi.org/10.1093/nar/gkaa1087)
- Gabriel L, et al. (2024). BRAKER3: Fully automated genome annotation using RNA-seq and protein evidence with GeneMark-ETP, AUGUSTUS, and TSEBRA. *Genome research* 34:769-777. [doi](https://doi.org/10.1101/gr.278090.123)
- Griffith M, Walker JR, Spies NC, Ainscough BJ, Griffith OL (2015). Informatics for RNA Sequencing: A Web Resource for Analysis on the Cloud. *PLoS computational biology* 11:e1004393. [doi](https://doi.org/10.1371/journal.pcbi.1004393)
- Hyatt D, et al. (2010). Prodigal: prokaryotic gene recognition and translation initiation site identification. *BMC bioinformatics* 11:119. [doi](https://doi.org/10.1186/1471-2105-11-119)
- Kim D, Paggi JM, Park C, Bennett C, Salzberg SL (2019). Graph-based genome alignment and genotyping with HISAT2 and HISAT-genotype. *Nature biotechnology* 37:907-915. [doi](https://doi.org/10.1038/s41587-019-0201-4)
- Nakagawa S, Niimura Y, Gojobori T (2017). Comparative genomic analysis of translation initiation mechanisms for genes lacking the Shine-Dalgarno sequence in prokaryotes. *Nucleic acids research* 45:3922-3931. [doi](https://doi.org/10.1093/nar/gkx124)
- Scalzitti N, Jeannin-Girardon A, Collet P, Poch O, Thompson JD (2020). A benchmark study of ab initio gene prediction methods in diverse eukaryotic organisms. *BMC genomics* 21:293. [doi](https://doi.org/10.1186/s12864-020-6707-9)
- Schwengers O, et al. (2021). Bakta: rapid and standardized annotation of bacterial genomes via alignment-free sequence identification. *Microbial genomics* 7. [doi](https://doi.org/10.1099/mgen.0.000685)
- Seemann T (2014). Prokka: rapid prokaryotic genome annotation. *Bioinformatics (Oxford, England)* 30:2068-2069. [doi](https://doi.org/10.1093/bioinformatics/btu153)
- Stanke M, Waack S (2003). Gene prediction with a hidden Markov model and a new intron submodel. *Bioinformatics (Oxford, England)* 19 Suppl 2:ii215-25. [doi](https://doi.org/10.1093/bioinformatics/btg1080)
- Yandell M, Ence D (2012). A beginner's guide to eukaryotic genome annotation. *Nature reviews. Genetics* 13:329-342. [doi](https://doi.org/10.1038/nrg3174)
- Zallot R, Harrison KJ, Kolaczkowski B, de Crécy-Lagard V (2016). Functional Annotations of Paralogs: A Blessing and a Curse. *Life (Basel, Switzerland)* 6:E39. [doi](https://doi.org/10.3390/life6030039)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 8: Genome assembly](topic-8-genome-assembly.md) | Next: [Topic 10: Phylogenetics](topic-10-phylogenetics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
