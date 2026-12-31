# Topic 40: Nanopore sequencing

**Notebook:** `40a` [Python](../../modules/40_nanopore_sequencing/40a_one_long_read.ipynb), `40b` [Python](../../modules/40_nanopore_sequencing/40b_from_reads_to_consensus.ipynb), `40c` [Python](../../modules/40_nanopore_sequencing/40c_assembly_from_nanopore.ipynb), step 42 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **40a, One [long read](../terms/long-reads.md), and how much of it is right.** A [nanopore](../terms/nanopore-sequencing.md) [read](../terms/read.md) can be seventy thousand letters long, and about one letter in twenty of it is wrong. Which letters are wrong, can the machine tell us in advance which read to trust, and what do we get for living with that error rate?
- **40b, From many wrong reads to one right answer.** Every read is four per cent wrong. Lay forty of them on top of each other and most of that disappears. How much disappears, what is left, and can we pick out the one letter in this genome that makes the bacterium survive an antibiotic?
- **40c, A genome from nanopore reads alone.** No reference, no short reads, nothing but 57,000 noisy long reads. Can we put the chromosome back together, how right is the result, and does it tell us anything that mapping to a reference could not?

## The biology in one picture

![The steps of a DNA molecule going through a nanopore, with the measured current for each step](../../modules/40_nanopore_sequencing/figures/Jain2016_fig1.jpg)

**Figure 1. What the machine actually measures.** **a:** the eight steps of one molecule, read left to right. (i) the empty pore; (ii) double-stranded DNA with its [adapter](../terms/adapter.md) is caught; (iii) the motor protein starts to unwind it; (iv) the first strand, in yellow, is pulled through; (v) the hairpin that joins the two strands [passes](../terms/circular-consensus.md); (vi) the second strand, in blue, follows; (vii) the end of the molecule; (viii) the pore is empty again. **b:** the current over the whole hour and a half this one molecule took. The yellow stretch is the first strand, the blue stretch the second. The current sits near 70 picoampere while DNA is in the pore. It jumps to over 200 when the pore is open. **c:** Five short windows of the same trace, one second each, where the steps are visible as a staircase.

**What to take from it:** panel c is the data. Each step of that staircase is a group of letters sitting in the pore, not a single letter, and the height of the step is all the information there is. Two different groups of letters can give almost the same height, and a group that does not change when the strand moves on gives no step at all. Everything measured in this lesson follows from those two facts.

*Source: Fig. 1 of Jain et al. (2016), Genome Biology 17:239, [10.1186/s13059-016-1103-0](https://doi.org/10.1186/s13059-016-1103-0), CC BY.*

## Key equations

### 40a: One long read, and how much of it is right

**A [quality score](../terms/phred-quality.md) is a probability.** The score next to each base is a [Phred](../terms/base-quality.md) score, defined as

$$Q = -10 \log_{10} P(\text{this base is wrong}) \tag{40.1}$$

so $Q=10$ means one error in ten, $Q=20$ one in a hundred, $Q=30$ one in a thousand. The scores are stored as one character per base, the character for $Q+33$ in the ASCII table.

**The mean of the scores is not the score of the mean.** To summarise a read with one number we need the error rate of the whole read. That is the mean of the per-base error probabilities, not the mean of the $Q$ values:

$$Q_{\text{read}} = -10 \log_{10}\left( \frac{1}{n} \sum_{i=1}^{n} 10^{-q_i/10} \right) \tag{40.2}$$

The two differ because the logarithm is not linear, and the difference is large, not cosmetic. A read with half its bases at $Q=30$ and half at $Q=10$ has a mean $Q$ of 20, but its real error rate is $(0.001 + 0.1)/2 = 0.0505$, which is $Q=13.0$. The few bad bases dominate. Step 2 shows this on one real read.

**[Read identity](../terms/read-identity.md).** Once a read is on the genome, the [alignment](../terms/alignment.md) is a string of operations: matches, mismatches, insertions and deletions. The identity of the read is

$$\text{identity} = \frac{M}{M + X + I + D} \tag{40.3}$$

where $M$ counts matching bases, $X$ mismatches, $I$ inserted bases and $D$ deleted bases. This is the definition Wick *et al.* (2019) use, and it is the one that treats a ten-base deletion as ten errors. The other common definition, gap-compressed identity, counts a gap of any length as one error and therefore reads higher. Which one a paper used is worth checking before comparing numbers.

**From identity to a qscore.** The same transformation as above turns an identity into a score, so that read accuracy and the quality the machine claims can be put on one axis:

$$Q_{\text{measured}} = -10 \log_{10}(1 - \text{identity}) \tag{40.4}$$

An identity of 0.96 is $Q=14$, 0.99 is $Q=20$, 0.999 is $Q=30$.

**What the [basecaller](../terms/basecalling.md) is doing.** The basecaller is a function from a current trace to a string of letters. The two are not the same length: thousands of samples, hundreds of letters, and nothing that says which sample belongs to which letter. Figure 3 shows the three generations of answer to that problem.

![Four basecaller designs: a hidden Markov model, a recurrent network on events, and two networks on the raw signal](../../modules/40_nanopore_sequencing/figures/Rang2018_fig3.jpg)

**Figure 3. Four ways to turn a current trace into letters.** **a:** Nanocall, a [hidden Markov](../terms/hidden-markov-model.md) model. The hidden state is the group of letters in the pore, here written as [words of](../terms/k-mer.md) four. From `AGGT` the strand can stay, step on to one of `GGTA`, `GGTC`, `GGTG`, `GGTT`, or skip two letters, and each state emits a current level. Viterbi decoding finds the most likely path, and the overlapping words are glued back into a sequence. **b:** DeepNano, a recurrent network with three hidden layers that reads the segmented events instead and outputs letters directly. **c:** BasecRAWller, which works on the raw signal with one network that proposes the [segmentation](../terms/segmentation-and-iou.md) and a second that reads it. **d:** Chiron, [convolution](../terms/convolution.md) layers followed by recurrent layers and a CTC decoder, which needs no segmentation at all.

**What to take from it:** the move from **a** to **d** is the move from a model of the physics to a model fitted to data. A hidden Markov model has to be told that the pore holds five letters and that the strand sometimes stays or skips. A network with a CTC output is told none of that; it is given traces and the right answers and learns the rest. That is why basecalling accuracy has kept improving without any change to the hardware.

*Source: Fig. 3 of Rang et al. (2018), Genome Biology 19:90, [10.1186/s13059-018-1462-9](https://doi.org/10.1186/s13059-018-1462-9), CC BY.*

**Connectionist temporal classification, in one line.** The network outputs, for every sample of the trace, a distribution over the five symbols A, C, G, T and blank. A path is one symbol per sample; collapsing a path means dropping repeats and then dropping the blanks, so that `AA-CC-G` becomes `ACG`. The loss used in training is the probability of the right sequence, summed over every path that collapses to it:

$$\mathcal{L} = -\log \sum_{\pi \,:\, \mathcal{B}(\pi) = y} \prod_{t} p_t(\pi_t) \tag{40.5}$$

This is what lets the network be trained without anyone marking where in the trace each letter sits. It also explains the [homopolymer](../terms/homopolymer.md) problem exactly. The blank symbol is the only thing that separates two real A's from one A read twice. The length of a run of A's rests entirely on the network putting a blank in the right place.

**What you see**

* One fastq file of 186 MB and one [reference genome](../terms/reference-genome.md). Everything else in this lesson is computed from those two.
* The run is ERR14686181 of project PRJEB86481, deposited in 2025: E. coli K-12 MG1655, a ciprofloxacin-resistant mutant, on a MinION.
* The file carries no record of which basecalling model was used, and that is a real gap. The basecaller and its model change every number in this lesson, so both belong in the methods of any paper. Step 5 shows how far the data itself can be made to answer the question.

### 40b: From many wrong reads to one right answer

**Why the vote works.** Suppose each read is wrong at a given position with probability $e$, independently, and that when it is wrong it picks one of the three other letters at random. With $n$ reads, the [consensus](../terms/consensus-genome.md) is wrong only if more reads carry some wrong letter than the right one. For $e$ small the chance of that falls off roughly like

$$P(\text{consensus wrong}) \approx \binom{n}{\lceil n/2 \rceil} \left(\frac{e}{3}\right)^{\lceil n/2 \rceil} \tag{40.6}$$

With $e = 0.05$ and $n = 20$ this is smaller than $10^{-15}$. In words: if the errors really were independent, twenty reads would be enough to make the consensus perfect, and a hundred reads would be absurdly perfect. Step 1 measures what actually happens.

**Why it stops working.** Split the error at a position into two parts, one that is independent between reads and one that every read shares:

$$P(\text{read wrong here}) = e_{\text{random}} + e_{\text{systematic}} \tag{40.7}$$

The vote averages away the first and does nothing at all to the second. If $e_{\text{systematic}} > 1/2$ at some position, the consensus is wrong there at every depth. The accuracy of a consensus therefore approaches a floor set by how many such positions the genome has, and not zero. Written as a [quality value](../terms/quality-value.md),

$$\mathrm{QV} = -10 \log_{10}\left(\frac{\text{wrong bases}}{\text{bases compared}}\right) \tag{40.8}$$

so a QV of 30 is one error in a thousand and a QV of 40 one in ten thousand. Lesson 08 uses the same measure on assemblies.

**What a variant [caller](../terms/variant-calling.md) does instead of counting.** A caller does not take the majority. It asks which [genotype](../terms/genotype.md) makes the observed pile of reads most likely. For a haploid genome with candidate genotypes $g$,

$$\Pr(g \mid \text{reads}) \;\propto\; \Pr(g) \prod_{i} \Pr(\text{read}_i \mid g) \tag{40.9}$$

and the call is reported with a quality

$$\mathrm{QUAL} = -10 \log_{10}\big(1 - \Pr(\hat{g} \mid \text{reads})\big) \tag{40.10}$$

The older callers write $\Pr(\text{read}_i \mid g)$ down by hand from the base qualities. Clair3 does not. It takes two pictures of the pile: a summary of the counts at the position, and a full picture of the aligned bases around it. Both go to networks that were trained on genomes where the right answer was known. That is why it comes with a model, and why the model has to match the chemistry and the basecaller. Step 3 shows what happens when it does not.

**[Allele](../terms/allele.md) fraction.** For each candidate the caller also reports the share of reads supporting it. In a haploid clonal sample a real difference should sit near 1. Anything near one half is a mixed culture, a repeat where reads from two copies pile up together, or an artefact. We use that number in steps 5 and 6.

**What you see**

* The alignment is the same one lesson 40a made, with the same command. If you ran 40a first, this cell finds it on disk and does nothing.
* Clair3 and samtools come from the shared image. The Clair3 models ship with the program, so nothing is downloaded here either.

### 40c: A genome from nanopore reads alone

**A [repeat graph](../terms/repeat-graph.md), in one paragraph.** Flye does not start from a graph of exact words, because with one error in twenty-five no two reads share a long exact word. It first glues reads into rough, error-filled stretches called disjointigs, concatenates them, and maps that concatenation against itself. The places where it aligns to itself are the repeats, and collapsing those self-alignments gives a graph whose edges are unique stretches and whose nodes are the repeats. Reads that cross a repeat then say which incoming edge joins which outgoing edge, and each such read removes one ambiguity. The genome comes out in one piece when every node has been resolved.

**How long a read has to be.** A repeat of length $R$ is resolved by a read that covers it with $a$ unique letters on each side. Such a read has to be at least $R + 2a$ long, and it has to start in the right place. If reads of length $L$ start uniformly along a genome of length $G$ at depth $d$, the expected number of reads spanning one such repeat is

$$E[\text{spanning reads}] = \frac{d}{L}\,\max(0,\; L - R - 2a) \tag{40.11}$$

For our run, taking $L$ as the [N50](../terms/n50.md) of 7,938, $R = 5{,}100$ for a ribosomal operon, $a = 500$ and $d = 44$, this comes to about 10. Lesson 40a counted 13 to 23. The formula is crude, because the read lengths are far from uniform, but the shape is right. The number of useful reads falls to zero as $L$ approaches $R + 2a$, and no extra depth brings it back.

**Quality value of an [assembly](../terms/assembly.md).** The same measure as in lesson 08 and lesson 40b:

$$\mathrm{QV} = -10 \log_{10}\left(\frac{\text{wrong bases}}{\text{bases compared}}\right) \tag{40.12}$$

Here it is computed against the published genome of the parent strain, which is not quite the right yardstick, because the mutant really does differ from its parent. We handle that by counting only differences shorter than 50 bases as errors and listing the longer ones separately. That rule is a convention, not a law: a real single letter change is still counted as an error by it, and this sample has a handful. With about 700 differences over 4.6 million bases, a handful does not move the number.

**What [polishing](../terms/polishing.md) does.** A polisher takes the assembly as a first guess and asks, for each short window, which sequence makes the reads most likely. Medaka turns the pile of reads over a window into a matrix of counts. That goes to a recurrent network, trained on genomes where the answer was known, which reads the sequence out. The network sees a whole window rather than one column at a time, so it can learn that a run of seven A's in the reads usually means eight. That is exactly the error a column by column vote cannot fix.

**What you see**

* Nothing is downloaded that the earlier lessons did not already fetch. The reference is here only as the yardstick at the end, and the assembler never sees it.

## The steps, and where they come from

### 40a: One long read, and how much of it is right

| step | what happens | source |
|---|---|---|
| 1 the run | read lengths and yield from the fastq file | ENA run ERR14686181 |
| 2 the scores | the quality the basecaller claims for each read | Ewing *et al.* 1998, Cock *et al.* 2010 |
| 3 the alignment | the reads on the genome with minimap2 in `map-ont` mode | Li 2018 |
| 4 read identity | matches over alignment length, read by read | Wick *et al.* 2019 |
| 5 calibration | the claimed quality against the measured identity | Hall *et al.* 2024 |
| 6 the error profile | which letters go wrong, and where in the genome | Wick *et al.* 2019 |
| 7 what we get for it | reads that cross the repeats short reads cannot | Jain *et al.* 2018 |

### 40b: From many wrong reads to one right answer

| step | what happens | source |
|---|---|---|
| 1 the majority | one letter per position, by vote, at four depths | Danecek *et al.* 2021 |
| 2 the floor | where the errors that survive the vote sit | Wick *et al.* 2019 |
| 3 a trained caller | Clair3 on the same alignment, with two models | Zheng *et al.* 2022 |
| 4 the indel problem | the calls against the runs of equal letters | Hall *et al.* 2024 |
| 5 the real change | the quinolone resistance-determining region of `gyrA` | Hooper and Jacoby 2015 |
| 6 the two hard places | where reads and reference are not the same DNA | Hall *et al.* 2024 |
| 7 enough depth | the same caller at 10x, 20x and 44x | Hall *et al.* 2024 |

### 40c: A genome from nanopore reads alone

| step | what happens | source |
|---|---|---|
| 1 assembly | Flye builds a repeat graph from the reads and resolves it | Kolmogorov *et al.* 2019 |
| 2 accuracy | the assembly laid on the reference, differences counted by size | Rhie *et al.* 2020 |
| 3 polishing | medaka rewrites the consensus with a trained model | Wick *et al.* 2019 |
| 4 repeats | the ribosomal operons, found again in the assembly | Jain *et al.* 2018 |
| 5 real differences | the long changes, and what the inserted piece is | Hall *et al.* 2024 |
| 6 the second circle | a replicon the reference does not contain | Koren *et al.* 2024 |
| 7 depth | the same assembler at 10x, 20x and 44x | Koren *et al.* 2024 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| E. coli K-12, a ciprofloxacin-resistant mutant, on a MinION, about 57,000 reads, 206 Mb | ENA ERR14686181 (PRJEB86481) | INSDC open data |

## Sources

- Amarasinghe SL, et al. (2020). Opportunities and challenges in long-read sequencing data analysis. *Genome biology* 21:30. [doi](https://doi.org/10.1186/s13059-020-1935-5)
- Blattner FR, et al. (1997). The complete genome sequence of Escherichia coli K-12. *Science (New York, N.Y.)* 277:1453-1462. [doi](https://doi.org/10.1126/science.277.5331.1453)
- Cock PJ, Fields CJ, Goto N, Heuer ML, Rice PM (2010). The Sanger [FASTQ](../terms/fasta-and-fastq.md) file format for sequences with quality scores, and the Solexa/Illumina FASTQ variants. *Nucleic acids research* 38:1767-1771. [doi](https://doi.org/10.1093/nar/gkp1137)
- Danecek P, et al. (2021). Twelve years of SAMtools and BCFtools. *GigaScience* 10:giab008. [doi](https://doi.org/10.1093/gigascience/giab008)
- Hall MB, et al. (2024). Benchmarking reveals superiority of deep learning variant callers on bacterial nanopore sequence data. *eLife* 13:RP98300. [doi](https://doi.org/10.7554/eLife.98300)
- Hooper D, Jacoby G (2015). Mechanisms of drug resistance: quinolone resistance. *Annals of the New York Academy of Sciences* 1354:12-31. [doi](https://doi.org/10.1111/nyas.12830)
- Jain M, Olsen HE, Paten B, Akeson M (2016). The Oxford Nanopore MinION: delivery of nanopore sequencing to the genomics community. *Genome biology* 17:239. [doi](https://doi.org/10.1186/s13059-016-1103-0)
- Jain M, et al. (2018). Nanopore sequencing and assembly of a human genome with ultra-long reads. *Nature biotechnology* 36:338-345. [doi](https://doi.org/10.1038/nbt.4060)
- Kolmogorov M, Yuan J, Lin Y, Pevzner PA (2019). Assembly of long, error-prone reads using repeat graphs. *Nature biotechnology* 37:540-546. [doi](https://doi.org/10.1038/s41587-019-0072-8)
- Koren S, et al. (2024). Gapless assembly of complete human and plant chromosomes using only nanopore sequencing. *Genome research* 34:1919-1930. [doi](https://doi.org/10.1101/gr.279334.124)
- Li H (2018). Minimap2: pairwise alignment for nucleotide sequences. *Bioinformatics (Oxford, England)* 34:3094-3100. [doi](https://doi.org/10.1093/bioinformatics/bty191)
- Pagès-Gallego M, de Ridder J (2023). Comprehensive benchmark and architectural analysis of deep learning models for nanopore sequencing basecalling. *Genome biology* 24:71. [doi](https://doi.org/10.1186/s13059-023-02903-2)
- Rang FJ, Kloosterman WP, de Ridder J (2018). From squiggle to basepair: computational approaches for improving nanopore sequencing read accuracy. *Genome biology* 19:90. [doi](https://doi.org/10.1186/s13059-018-1462-9)
- Rhie A, Walenz BP, Koren S, Phillippy AM (2020). [Merqury](../terms/reference-free-quality.md): reference-free quality, [completeness](../terms/completeness-and-contamination.md), and phasing assessment for genome assemblies. *Genome biology* 21:245. [doi](https://doi.org/10.1186/s13059-020-02134-9)
- Wick RR, Judd LM, Holt KE (2019). Performance of neural network basecalling tools for Oxford Nanopore sequencing. *Genome biology* 20:129. [doi](https://doi.org/10.1186/s13059-019-1727-y)
- Zheng Z, et al. (2022). Symphonizing pileup and full-alignment for deep learning-based long-read variant calling. *Nature computational science* 2:797-803. [doi](https://doi.org/10.1038/s43588-022-00387-x)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 42: Multiplexing and demultiplexing](topic-42-multiplexing-and-demultiplexing.md) | Next: [Topic 41: PacBio HiFi sequencing](topic-41-pacbio-hifi-sequencing.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
