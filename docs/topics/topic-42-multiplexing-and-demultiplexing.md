# Topic 42: Multiplexing and demultiplexing

**Notebook:** `42a` [Python](../../modules/42_multiplexing_and_demultiplexing/42a_how_a_read_finds_its_sample.ipynb), `42b` [Python](../../modules/42_multiplexing_and_demultiplexing/42b_when_a_read_finds_the_wrong_sample.ipynb), `42c` [Python](../../modules/42_multiplexing_and_demultiplexing/42c_what_it_does_to_the_answer.ipynb), step 41 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **42a, How a [read](../terms/read.md) finds its sample.** Six [libraries](../terms/library.md) share one sequencing run. Nothing in a read says which library it came from, except eight bases of index sequence that the machine reads separately. How are those eight bases chosen, what happens when the machine misreads one of them, and how many reads does that cost?
- **42b, When a read finds the wrong sample.** Lesson 42a built a demultiplexer that never put a read in the wrong file. Real runs put between 0.2 and 6 per cent of their reads in the wrong file. Where does that come from, which samples pay for it, what stops it, and can the rate be measured from the run itself?
- **42c, What it does to the answer.** Lesson 42b moved about one read in a hundred into the wrong file and nothing in the data showed it. Those reads come from genes. What does one per cent of the wrong sample do to a measured [fold change](../terms/fold-change.md), which genes feel it, and how much of it can be taken back out afterwards?

## The biology in one picture

![Two diagrams of an Illumina library, one with a single index and one with an index at each end](../../modules/42_multiplexing_and_demultiplexing/figures/Kircher2012_fig1.jpg)

**Figure 1. Where the index sits.** Panel A is the ordinary single index design. The molecule runs from the P5 grafting sequence on the left, through the insert in the middle, to the P7 grafting sequence on the right. The index, labelled in the [adapter](../terms/adapter.md) near the P7 end, is separated from the insert by a short stretch of adapter. Three primers are drawn, each starting its own read: (1) the forward read primer, reading into the insert from the left, (2) the [index read](../terms/index-hopping-and-barcodes.md) primer, reading the index, and (3) the reverse read primer, reading the insert from the right. Panel B is the double index design of this paper. A second index, marked index2, is placed in the left adapter, and a fourth primer, (4) the second index read primer, reads it. The rest of the molecule is unchanged.

**What to take from it:** the index is a piece of the adapter, not a piece of the sample, and in panel A there is only one of it. A single index is a single witness. If it is misread, or if it is replaced during the chemistry, nothing in the read contradicts it. Panel B adds a second witness at the other end, and the whole of lesson 42b is about what that second witness is for.

*Source: Figure 1 of Kircher, Sawyer and Meyer (2012), Nucleic Acids Research 40:e3, [10.1093/nar/gkr771](https://doi.org/10.1093/nar/gkr771), CC BY-NC.*

## Key equations

### 42a: How a read finds its sample

**Distance between barcodes.** The [Hamming distance](../terms/hamming-distance.md) between two sequences of the same length is the number of positions where they differ. For a set of barcodes, the number that matters is the smallest distance between any two of them, written $d$. A sequencing error moves an index one step away from the barcode it should be.

**What a given distance buys.** If every pair in the set is at least $d$ apart, then a read whose index has $e$ errors can be assigned to its own barcode without ambiguity whenever

$$e \;\le\; \left\lfloor \frac{d-1}{2} \right\rfloor \tag{42.1}$$

and any number of errors up to $d-1$ can at least be noticed, because the result is not a valid barcode. So $d = 3$ corrects one error, $d = 5$ corrects two, and $d = 1$ corrects nothing and notices nothing. The proof is the triangle inequality. If the true barcode is at distance 1 and another is at distance 2 or more, the nearest one is the right one.

**How often an index is read wrong.** If each base of the index is read wrongly with probability $p$, independently, then an index of length $L$ survives intact with probability $(1-p)^L$, and carries exactly $k$ errors with probability

$$P(k) \;=\; \binom{L}{k} p^k (1-p)^{L-k} \tag{42.2}$$

**Kircher's number.** With $L = 7$ and $p = 0.005$, the chance of three or more wrong bases is $4.31 \times 10^{-6}$. In a lane of 40 million reads that is about 172 reads whose index could in principle have reached another barcode of a set with $d = 3$. Step 2 reproduces both numbers. The point of the paper is that the measured rate of misassignment was near 0.3 per cent, which is about a thousand times higher than this. The arithmetic was not wrong. It was answering a question about sequencing errors, and most misassignment does not come from sequencing errors.

**Why a small sample is not special here.** A sequencing error in the index read happens to each read on its own, with the same probability whatever sample it came from. So a small library loses the same fraction of its reads as a large one. That is the opposite of what happens in lesson 42b, and it is worth holding on to the difference.

**What you see**

* The data is the HBR and UHR tutorial set of Griffith and colleagues, the same one module 14 used. HBR is Human Brain Reference RNA and UHR is Universal Human Reference RNA, three [replicates](../terms/replicate.md) each.
* The reads are paired, 100 bases long, and already cut down to chromosome 22 and the ERCC [spike-in](../terms/spike-in.md) [transcripts](../terms/transcript.md). They arrive in one file per sample, which is to say already demultiplexed.
* That is why this lesson has to pool them first. The archives of the world hand out reads that have already found their sample. To watch them find it, we have to put them back.

### 42b: When a read finds the wrong sample

**The model.** Write $h$ for the probability that a read's index is replaced during the run. If it is replaced, the new index comes from the free adapters floating in the pool, and those are there in proportion to how much of the pool each library is. Let $f_k$ be library $k$'s share of the pool. Then a read truly from library $t$ is seen as library $k$ with probability

$$P(k \mid t) \;=\; (1-h)\,[k = t] \;+\; h f_k \tag{42.3}$$

**What lands in each file.** Library $j$'s file receives $h f_j$ of every other library's reads, which is $h f_j (T - n_j)$ reads in total, where $T$ is the whole run and $n_j = f_j T$. It also keeps almost all of its own, because the reads that hop away are replaced in number by the reads that hop in. The foreign share of the file is therefore

$$\frac{h f_j (T - n_j)}{n_j} \;=\; h\,(1 - f_j) \tag{42.4}$$

**Who pays.** That formula says a small library is hurt more. A library that is one per cent of the pool gets a foreign share of $0.99h$. A library that is half the pool gets $0.5h$. The difference is not large between libraries of similar size, and it becomes large as soon as one library is small. Step 3 makes one small and measures it.

**Two indexes, used well.** With a unique index at each end, and each end hopping on its own with probability $h$, a read survives filtering only when both ends agree. It is discarded when exactly one end hopped to a different sample, which happens for about $2h(1-f_t)$ of the reads. It is kept in the wrong file only when both ends hopped to the same other sample, and the expected number of those in a run of $T$ reads is

$$T h^2 \left( \sum_k f_k^2 - \sum_k f_k^3 \right) \tag{42.5}$$

which at $h = 0.02$ is about six reads in a hundred thousand. The cure costs a few per cent of the data and removes almost all of the harm.

**Two indexes, used badly.** In a combinatorial design a small set of i7 barcodes is crossed with a small set of i5 barcodes, so every combination of the two is a real sample. A hopped index then lands on a combination that is on the [sample sheet](../terms/demultiplexing.md), and nothing can be thrown away. The rate of reads in the wrong file is back to roughly the single index rate.

**Measuring $h$ without being told it.** With unique dual indexes, count the reads in every combination of the two indexes. For $a \neq b$ the expected count in cell $(a, b)$ is about $2 h T f_a f_b$, so each off-diagonal cell gives an estimate

$$\hat h_{ab} \;=\; \frac{\text{count}(a,b)}{2 T f_a f_b} \tag{42.6}$$

Adding the cells first gives a simpler estimate, half the off-diagonal share of the run. That one is biased low by a factor of $1 - \sum_k f_k^2$, because a hop that lands back on the sample it started from is invisible. Dividing by that factor repairs it. Step 6 checks all three numbers against the rate we set.

**What you see**

* The same six libraries as lesson 42a. This lesson does not move the reads themselves, because hopping does not change a read. It changes the label on it.
* So we read each file once, to count its reads and to keep the lowest quality of the first eight cycles of each one. The second number is used in step 7 and nowhere else.

### 42c: What it does to the answer

**The count matrix under hopping.** Let $C$ be the true matrix of counts, genes down and samples across, and $f_j$ the share of the run that library $j$ is. A read of gene $g$ truly from sample $t$ is counted in sample $j$ with the probability of lesson 42b, so the expected observed matrix is

$$\mathbb{E}[O] \;=\; C M, \qquad M_{tj} \;=\; (1-h)\,[t = j] \;+\; h f_j \tag{42.7}$$

$M$ is a [mixing matrix](../terms/mixing-matrix.md): each column of $O$ is its own column of $C$, faded by $1-h$, plus a share $h f_j$ of every column added together.

**How much of a gene is foreign.** The number of fragments of gene $g$ that reach file $j$ from somewhere else is

$$h f_j \left( N_g - C_{gj} \right) \tag{42.8}$$

where $N_g$ is the gene's total across the whole run. Written per million, a gene that the pool carries at $x$ counts per million appears in every file at about $h x$ counts per million, whether the sample expresses it or not. Step 6 checks this against the recount.

**What it does to a ratio.** For a gene with true group means $u$ and $b$, the observed means are near $(1-h)u + h\bar{x}$ and $(1-h)b + h\bar{x}$, where $\bar{x}$ is the gene's pool average. Both are pulled towards $\bar{x}$, so every log ratio shrinks towards the ratio of the pool with itself, which is zero. The shrinkage is small when $u$ and $b$ are both far from zero. It is unbounded when one of them is zero, because a log ratio from zero is infinite and any [contamination](../terms/completeness-and-contamination.md) at all makes it finite.

**Taking it back out.** $M$ has a closed-form inverse. Writing $\mathbf{1}$ for a column of ones and $f$ for the vector of shares, $M = (1-h) I + h \mathbf{1} f^{\top}$, and because $f$ sums to one,

$$M^{-1} \;=\; \frac{I - h \mathbf{1} f^{\top}}{1-h} \tag{42.9}$$

So the correction is: take each count, subtract $h f_j$ of the gene's row total, and divide by $1-h$. It is unbiased, it needs an estimate of $h$, which lesson 42b showed how to get, and it cannot undo the particular reads that moved, only their expected effect. It also produces negative counts where the subtraction overshoots.

**What you see**

* The same six libraries as the two lessons before. To them we add the chromosome 22 reference, with the 92 ERCC transcripts as extra [contigs](../terms/contig.md), and the table of what is in each spike-in mix.
* The annotation holds 1,410 genes, of which 92 are the spike-ins. Chromosome 22 is a small chromosome and these are 5 per cent downsampled files, so this is a small experiment by design. It runs in minutes, and nothing about the effect we are measuring depends on its size.

## The steps, and where they come from

### 42a: How a read finds its sample

| step | what happens | source |
|---|---|---|
| 1 the pool | six libraries of different size, and what sharing a run means | Kircher *et al.* 2012 |
| 2 the barcodes | designing a set, and measuring how far apart it is | Kircher *et al.* 2012 |
| 3 the run | attaching the indexes and misreading some of them | Kircher *et al.* 2012 |
| 4 exact matching | the simplest demultiplexer, and what it loses | Kircher *et al.* 2012 |
| 5 one mismatch | error correction, and why distance 3 makes it safe | Kircher *et al.* 2012 |
| 6 a set too close | the same reads, a badly designed set, and reads in the wrong file | Kircher *et al.* 2012 |
| 7 a quality filter | throwing away index reads the machine was unsure of | Kircher *et al.* 2012 |
| 8 the round trip | six files back, compared with the six we started from | Costello *et al.* 2018 |

### 42b: When a read finds the wrong sample

| step | what happens | source |
|---|---|---|
| 1 the pool | the six libraries again, and the rate we are going to set | Costello *et al.* 2018 |
| 2 one index | what hopping does to each sample's file | Sinha *et al.* 2017, Costello *et al.* 2018 |
| 3 an uneven pool | who pays when one library is small | Sinha *et al.* 2017 |
| 4 unique dual indexes | the fix, and what it costs | Costello *et al.* 2018 |
| 5 combinatorial dual indexes | two indexes that do not help | Costello *et al.* 2018 |
| 6 the heat map | measuring the rate from the counts alone | Kircher *et al.* 2012, Costello *et al.* 2018 |
| 7 quality | why the filter of lesson 42a is no use here | Costello *et al.* 2018 |

### 42c: What it does to the answer

| step | what happens | source |
|---|---|---|
| 1 reads to genes | align and count, once, with no hopping | Kim *et al.* 2019, Liao *et al.* 2014 |
| 2 the ruler | the ERCC spike-ins against their known ratios | Griffith *et al.* 2015 |
| 3 hopping | move the reads, count the genes again | Costello *et al.* 2018 |
| 4 fold changes | what moves and what does not | Costello *et al.* 2018 |
| 5 reads from nothing | genes that are silent in one group | Sinha *et al.* 2017, Costello *et al.* 2018 |
| 6 the rule | every file holds h times the pool | Sinha *et al.* 2017 |
| 7 taking it back out | unmixing the count matrix | Larsson *et al.* 2018, Farouni *et al.* 2020 |

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

## Sources

- Costello M, et al. (2018). Characterization and remediation of sample index swaps by [non-redundant dual](../terms/unique-dual-index.md) indexing on massively parallel sequencing platforms. *BMC genomics* 19:332. [doi](https://doi.org/10.1186/s12864-018-4703-0)
- Farouni R, Djambazian H, Ferri LE, Ragoussis J, Najafabadi HS (2020). Model-based analysis of sample index hopping reveals its widespread artifacts in multiplexed single-cell RNA-sequencing. *Nature communications* 11:2704. [doi](https://doi.org/10.1038/s41467-020-16522-z)
- Griffith M, Walker JR, Spies NC, Ainscough BJ, Griffith OL (2015). Informatics for RNA Sequencing: A Web Resource for Analysis on the Cloud. *PLoS computational biology* 11:e1004393. [doi](https://doi.org/10.1371/journal.pcbi.1004393)
- Kim D, Paggi JM, Park C, Bennett C, Salzberg SL (2019). Graph-based genome [alignment](../terms/alignment.md) and genotyping with HISAT2 and HISAT-genotype. *Nature biotechnology* 37:907-915. [doi](https://doi.org/10.1038/s41587-019-0201-4)
- Kircher M, Sawyer S, Meyer M (2012). Double indexing overcomes inaccuracies in multiplex sequencing on the Illumina platform. *Nucleic acids research* 40:e3. [doi](https://doi.org/10.1093/nar/gkr771)
- Larsson AJM, Stanley G, Sinha R, Weissman IL, Sandberg R (2018). Computational correction of index switching in multiplexed sequencing libraries. *Nature methods* 15:305-307. [doi](https://doi.org/10.1038/nmeth.4666)
- Liao Y, Smyth GK, Shi W (2014). featureCounts: an efficient general purpose program for assigning sequence reads to genomic features. *Bioinformatics (Oxford, England)* 30:923-930. [doi](https://doi.org/10.1093/bioinformatics/btt656)
- Sinha R, et al. (2017). Index switching causes “spreading-of-signal” among multiplexed samples in Illumina HiSeq 4000 DNA sequencing. *bioRxiv*. [doi](https://doi.org/10.1101/125724)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 38: Machine learning and foundation models](topic-38-machine-learning-and-foundation-models.md) | Next: [Topic 40: Nanopore sequencing](topic-40-nanopore-sequencing.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
