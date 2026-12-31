# Topic 8: Genome assembly

**Notebook:** `08a` [Python](../../modules/08_genome_assembly/08a_why_assembly_is_hard.ipynb), `08b` [Python](../../modules/08_genome_assembly/08b_three_assemblies.ipynb), step 8 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **08a, Genome [assembly](../terms/assembly.md): why is it hard?** A sequencing machine gives millions of short pieces of a genome. Nobody tells us where they belong. How do we put them together, and why does it so often stay incomplete?
- **08b, Three real assemblies, and how to judge them.** We put the genome of *E. coli* together from short [reads](../terms/read.md) and from [long reads](../terms/long-reads.md). Which result is better, and how can we find its errors, also when no known genome exists?

## The biology in one picture

![The human genome as a graph](../../modules/08_genome_assembly/figures/Nurk2022_fig2.jpg)

**Figure 1. A whole human genome as a graph.** Each line is a piece of the genome that could be put together without doubt. Where lines meet, there are several ways to go on. **A:** most chromosomes are one long line. The grey boxes are the centromeres, the middle parts of the chromosomes, which are full of repeats. The dense coloured balls are the genes for ribosomal RNA, with a very high number of copies. They join five chromosomes, because their short arms are so similar. **B, C, D:** three difficult places, enlarged. The numbers and colours show the way through them that was found with longer reads.

**What to take from it:** the genome is not lost, it is all in the graph. The question is only which way to take at each crossing. For the human genome this took until 2022.

*Source: Fig. 2 of Nurk et al. (2022), Science 376:44, [10.1126/science.abj6987](https://doi.org/10.1126/science.abj6987). CC BY.*

## Key equations

### 08a: Genome assembly: why is it hard?

**1. The graph.** Take each word of $k$ letters in the reads. Draw an arrow from its first $k-1$ letters to its last $k-1$ letters. **Example, $k = 4$:** the word GATT gives an arrow from GAT to ATT. This is a **[de Bruijn](../terms/de-bruijn-graph.md) graph**. The genome is a way through this graph that uses the arrows. As long as each point has one arrow in and one arrow out, there is only one way to go. At a repeat, several arrows meet, and the piece ends.

**2. How long must a word be?** A repeat of $r$ letters is passed only if a word covers it and one more letter on each side: $k \ge r + 2$.

**3. Depth of words.** A read of $L$ letters has $L - k + 1$ words. So the depth of the words is lower than the depth $C$ of the letters:

$$C_k = C \cdot \frac{L - k + 1}{L} \tag{8.1}$$

**4. Genome size.** Each place of the genome begins one word. Each word is seen about $C_k$ times. So

$$\text{genome size} \approx \frac{\text{all words in the reads, without the errors}}{C_k} \tag{8.2}$$

$C_k$ is the [peak](../terms/peak.md) of the curve. **Example (step 2):** $260{,}766{,}594 / 54 = 4.83$ million.

**5. Errors.** One wrong letter in a read spoils up to $k$ words. If each letter is wrong with probability $e$, a word is right with probability $(1-e)^k$. So from the share $w$ of wrong words we get $e = 1 - (1-w)^{1/k}$.

**6. [N50](../terms/n50.md).** Sort the pieces by length, longest first, and add them up. N50 is the length of the piece with which we [pass](../terms/circular-consensus.md) half of the sum. **Example:** pieces of 5, 3, 2, 1 and 1. The sum is 12. $5 + 3 = 8$ passes 6, so N50 is 3.

### 08b: Three real assemblies, and how to judge them

**1. N50 and NG50.** N50 (lesson 08a) takes half of the **assembly**. NG50 takes half of the **genome**. If half of the genome is missing, N50 can still be high. NG50 falls.

**2. Quality value.** Cut the assembly into [words of](../terms/k-mer.md) $k = 21$ letters. $K_\text{total}$ is their number. $K_\text{shared}$ of them are also in the reads. A word is right only if all its $k$ letters are right. So the probability that one letter is wrong is

$$E = 1 - \left(\frac{K_\text{shared}}{K_\text{total}}\right)^{1/k} \qquad QV = -10 \log_{10} E \tag{8.3}$$

**Example:** 100 single wrong letters in 4.64 million. Each spoils 21 words, together 2,100. $E = 1 - (1 - 2{,}100/4{,}642{,}479)^{1/21} = 0.0000215$, and [QV](../terms/quality-value.md) is 46.7. QV 40 means one error in 10,000 letters, QV 50 one in 100,000.

**3. [Completeness](../terms/completeness-and-contamination.md).** Take all words that are in the reads often enough to be real. The share of them that is also in the assembly is the completeness.

## The steps, and where they come from

### 08a: Genome assembly: why is it hard?

| step | what happens | source |
|---|---|---|
| 1 a toy genome | reads to words, words to a graph, graph to pieces | the idea: Pevzner *et al.* 2001† |
| 2 count the words | genome size and error rate from the reads | Jellyfish: Marçais and Kingsford 2011†; GenomeScope: Ranallo-Benavidez *et al.* 2020 |
| 3 the best possible assembly | the graph of the known genome, for word lengths from 15 to 7,001 | our own code |
| 4 look at the repeats | which repeats break the assembly | annotation of the genome, NCBI |

† We could not open this paper. The step is described from the other sources and from our own calculation.

### 08b: Three real assemblies, and how to judge them

| step | what happens | source |
|---|---|---|
| 1 assemble | short reads with SPAdes, long reads with hifiasm and Flye | Bankevich *et al.* 2012†; Cheng *et al.* 2021; Kolmogorov *et al.* 2019 |
| 2 look at the pieces | N50, comparison with the known genome, where the pieces end | QUAST: Gurevich *et al.* 2013† |
| 3 error or true difference? | count the letters around each difference in the raw reads | our own code; Freddolino *et al.* 2012‡ |
| 4 judge without a known genome | quality value and completeness from words | Merqury: Rhie *et al.* 2020 |
| 5 planted errors | which measure sees which error? | our own code |
| 6 how much depth? | long reads from 3x to 30x | our own code |

† We could not open this paper. We cite it as the origin of the program and take no detail from it. ‡ We could read only the abstract.

**Other programs.** For a species without a known genome, one also looks for genes that nearly all relatives have exactly once. The program for this is BUSCO (Manni *et al.*, 2021). We do not need it here, because all genes of *E. coli* are known.

## Diagnostics

### 08a: Genome assembly: why is it hard?

* [ ] The spectrum of the words was drawn before the assembly.
* [ ] The peak lies clearly to the right of the errors.
* [ ] The genome size fits to what is known about the species.
* [ ] The number of peaks fits to the number of chromosome sets.
* [ ] It is known which repeats are longer than the reads.

### 08b: Three real assemblies, and how to judge them

* [ ] The assembly size fits to the genome size from the words (lesson 08a).
* [ ] N50, QV, completeness and duplication are all reported.
* [ ] QV was measured with reads that were not used for the assembly, or this is written down.
* [ ] Pieces with very low depth were looked at.
* [ ] Large differences to a known genome were checked in the raw reads.
* [ ] Culture or sample of all reads is the same.

## What goes wrong

### 08a: Genome assembly: why is it hard?

* **To blame the program.** Compare with the best that is possible for this read length.
* **To take the longest possible word every time.** Long words need more depth, and one error spoils more of them. SPAdes uses several lengths one after the other.
* **To skip the curve of the words.** It shows a wrong genome size, a second organism or bad reads before days of computing.
* **To read N50 alone.** An assembly with wrong joints also has a high N50. See 08b.

### 08b: Three real assemblies, and how to judge them

* **To judge by N50 alone.** Glue all pieces together in any order, and N50 is as large as the genome (exercise 3).
* **To call each difference an error.** The strain in your tube is not the strain in the database. Ask the raw reads.
* **To test an assembly with its own reads.** QV is then always too good.
* **To mix reads from two cultures** in one assembly.
* **To keep pieces with very low depth.** They are noise or foreign DNA.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514 | SRA SRR10971019 (PRJNA603343) | INSDC open data |
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |

## Sources

- Bankevich A, et al. (2012). SPAdes: a new genome assembly algorithm and its applications to single-cell sequencing. *Journal of computational biology : a journal of computational molecular cell biology* 19:455-477. [doi](https://doi.org/10.1089/cmb.2012.0021)
- Cheng H, Concepcion GT, Feng X, Zhang H, Li H (2021). Haplotype-resolved de novo assembly using phased assembly graphs with hifiasm. *Nature methods* 18:170-175. [doi](https://doi.org/10.1038/s41592-020-01056-5)
- Freddolino L, Amini S, Tavazoie S (2012). Newly identified genetic variations in common Escherichia coli MG1655 stock cultures. *Journal of bacteriology* 194:303-306. [doi](https://doi.org/10.1128/JB.06087-11)
- Gurevich A, Saveliev V, Vyahhi N, Tesler G (2013). QUAST: quality assessment tool for genome assemblies. *Bioinformatics (Oxford, England)* 29:1072-1075. [doi](https://doi.org/10.1093/bioinformatics/btt086)
- Kolmogorov M, Yuan J, Lin Y, Pevzner PA (2019). Assembly of long, error-prone reads using [repeat graphs](../terms/repeat-graph.md). *Nature biotechnology* 37:540-546. [doi](https://doi.org/10.1038/s41587-019-0072-8)
- Manni M, Berkeley MR, Seppey M, Simão FA, Zdobnov EM (2021). BUSCO Update: Novel and Streamlined [Workflows](../terms/workflow.md) along with Broader and Deeper Phylogenetic [Coverage](../terms/coverage.md) for Scoring of Eukaryotic, Prokaryotic, and Viral Genomes. *Molecular biology and evolution* 38:4647-4654. [doi](https://doi.org/10.1093/molbev/msab199)
- Marçais G, Kingsford C (2011). A fast, lock-free approach for efficient parallel counting of occurrences of k-mers. *Bioinformatics (Oxford, England)* 27:764-770. [doi](https://doi.org/10.1093/bioinformatics/btr011)
- Nurk S, et al. (2022). The complete sequence of a human genome. *Science (New York, N.Y.)* 376:44-53. [doi](https://doi.org/10.1126/science.abj6987)
- Pevzner PA, Tang H, Waterman MS (2001). An Eulerian path approach to DNA fragment assembly. *Proceedings of the National Academy of Sciences of the United States of America* 98:9748-9753. [doi](https://doi.org/10.1073/pnas.171285098)
- Ranallo-Benavidez TR, Jaron KS, Schatz MC (2020). GenomeScope 2.0 and Smudgeplot for [reference-free](../terms/reference-free-quality.md) profiling of polyploid genomes. *Nature communications* 11:1432. [doi](https://doi.org/10.1038/s41467-020-14998-3)
- Rhie A, Walenz BP, Koren S, Phillippy AM (2020). Merqury: reference-free quality, completeness, and phasing assessment for genome assemblies. *Genome biology* 21:245. [doi](https://doi.org/10.1186/s13059-020-02134-9)
- Wick RR, Judd LM, Gorrie CL, Holt KE (2017). Unicycler: Resolving bacterial genome assemblies from short and long sequencing reads. *PLoS computational biology* 13:e1005595. [doi](https://doi.org/10.1371/journal.pcbi.1005595)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 7: Structural and copy-number variants](topic-7-structural-and-copy-number-variants.md) | Next: [Topic 9: Genome annotation](topic-9-genome-annotation.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
