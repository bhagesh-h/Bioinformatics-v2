# Topic 7: Structural and copy-number variants

**Notebook:** `07a` [Python](../../modules/07_structural_variants/07a_finding_structural_variants.ipynb), `07b` [Python](../../modules/07_structural_variants/07b_comparing_and_interpreting.ipynb), step 7 of 44 in the [reading order](../guide/reading-order.md).

## The question

- **07a, [Structural variants](../terms/structural-variant.md): finding changes that are longer than a [read](../terms/read.md).** How do we find changes that are longer than a read?
- **07b, Structural variants: when are two the same, how common are they, what do they do?** We have a list of structural variants. Is it right, are the variants common, and do they matter?

## The biology in one picture

![Kinds and numbers of structural variants](../../modules/07_structural_variants/figures/Collins2020_fig1.jpg)

**Figure 1. Structural variants in 14,237 people.** (a) The kinds. A is a piece of DNA. It can be deleted, doubled, or present in many copies (these three change the [copy number](../terms/copy-number.md)). Other changes are an insertion, an inversion (turned round), a translocation (joined to another chromosome) and mixtures of these. (b, c) Number of people and of variants in this study, gnomAD-SV, and in three older ones. (d) The people, sorted by ancestry. (e) Variants per genome. (f) Sizes. (g) How many variants are rare. (h) Share of variants that were seen only once, by size.

**What to take from it:** most structural variants are small. In (f) the insertions have three sharp [peaks](../terms/peak.md), at 300, 2,100 and 6,000 letters. These are *Alu*, SVA and L1, **mobile elements**: pieces of DNA that can copy themselves to a new place. In (h), the larger a variant, the more often it was seen in one person only. This fits the idea that large changes are more often harmful and do not spread. We test it in part b.

*Source: Fig. 1 of Collins et al. (2020), Nature 581:444, [10.1038/s41586-020-2287-8](https://doi.org/10.1038/s41586-020-2287-8). CC BY.*

## Key equations

### 07a: Structural variants: finding changes that are longer than a read

**When is a pair too wide?** The distance between the outer ends of a pair is random, with median $\tilde d$. To measure the spread we use the MAD, the median distance from the median. A few extreme pairs do not change it. A deletion of $s$ letters between the two reads makes the distance on the reference larger by $s$. We can see it if

$$\tilde d + s \;>\; \tilde d + k \cdot \mathrm{MAD} \quad\Longleftrightarrow\quad s > k \cdot \mathrm{MAD} \tag{7.1}$$

The first DELLY used 3 standard deviations (Rausch *et al.*, 2012). The version we use takes $k = 9$ MAD for deletions. **Example:** our [library](../terms/library.md) has a MAD of 112. So with $k = 9$ only deletions above 1,008 letters are visible in the pairs.

**How many pairs cross a place?** Reads of length $R$ and depth $c$, pairs of length $d$. The unread part in the middle has $d - 2R$ letters. On one of the two parental copies we expect

$$\text{pairs} = \frac{c}{2}\cdot\frac{d - 2R}{2R} \qquad \text{and} \qquad \text{cut reads} = \frac{c}{2}\cdot\frac{R - 2m}{R} \tag{7.2}$$

if at least $m$ letters are needed on each side of the cut. **Example:** $c = 33$, $R = 151$, $d = 380$, $m = 20$ gives 4 pairs and 12 cut reads.

**How many copies are there?** The number of reads that start in a piece of DNA follows a [Poisson](../terms/poisson-distribution.md) distribution. If two copies give $\lambda$ reads, then $C$ copies give $\lambda C / 2$:

$$P(n \mid C) = \frac{(\lambda C/2)^n}{n!}\, e^{-\lambda C/2} \tag{7.3}$$

We take the $C$ with the highest probability. **Example:** two copies would give 1,658 reads, and we count 653. One copy gives 829, much closer than 1,658 or 0. So $C = 1$.

**How many [long reads](../terms/long-reads.md) do we need?** A variant on one copy is on half of the reads. With depth $c$ and at least $m$ reads needed, the chance to find it is $P(X \ge m)$ for a Poisson number $X$ with mean $c/2$. For $m = 5$ and $c = 10$ this is only 56 %.

### 07b: Structural variants: when are two the same, how common are they, what do they do?

**How similar are two variants?** Let $A$ and $B$ be the added or lost letters, with lengths $|A|$ and $|B|$. Truvari uses (English *et al.*, 2022):

$$\text{size} = \frac{\min(|A|, |B|)}{\max(|A|, |B|)} \qquad\qquad \text{letters} = 1 - \frac{e(A, B)}{|A| + |B|} \tag{7.4}$$

$e(A,B)$ is the **[edit distance](../terms/hamming-distance.md)**: the smallest number of letters to change, add or remove to turn $A$ into $B$. **Example:** ACTG and CTGA. Remove the A in front and add one at the end: $e = 2$, similarity $1 - 2/8 = 0.75$. If we turn the word like a wheel, CTGA becomes ACTG, and the similarity is 1.

The standard limits are 0.7 for both, and a distance of 500 letters.

**Is a group of variants under selection?** Harmful variants stay rare. A simple measure is the share of variants that were seen in one chromosome only. But large variants are also seen less often, whatever they hit. So we compare variants of the **same size**: for each deletion that breaks a gene we draw a deletion of similar size between genes, and repeat this 2,000 times.

**Where does the copy number change?** We have $n$ windows along a chromosome with values $x_1 \dots x_n$. Take a piece from window $i+1$ to $j$ with $k$ windows. Compare its mean with the mean of the rest:

$$t_{ij} = \frac{\bar x_{\text{in}} - \bar x_{\text{out}}}{\sigma \sqrt{\frac{1}{k} + \frac{1}{n-k}}} \tag{7.5}$$

Search the piece with the largest $|t|$. Then shuffle the windows many times. If shuffled data seldom reach this value, the piece is real. Cut it out and go on inside each part. This is **circular binary [segmentation](../terms/segmentation-and-iou.md)** (Olshen *et al.*, 2004‡). "Circular" because the two ends are joined, so that a piece in the middle can be cut out with two borders at once.

**Example:** $n = 200$ windows with noise $\sigma = 0.2$. A piece of 4 windows that is lower by 0.5 gives $t = 0.5 / (0.2 \cdot \sqrt{1/4 + 1/196}) = 4.95$. A piece of 20 windows gives 10.6.

## The steps, and where they come from

### 07a: Structural variants: finding changes that are longer than a read

| step | what happens | source |
|---|---|---|
| 1 the truth | sizes and kinds of the true variants | Zook *et al.* 2020; Collins *et al.* 2020 |
| 2 one deletion | all traces at one place | Mahmoud *et al.* 2019 |
| 3 pairs | our own caller for short reads | Rausch *et al.* 2012 |
| 4 long reads | our own caller for gaps | Smolka *et al.* 2024 |
| 5 and 6 programs | DELLY and Sniffles2, by size and by repeat | Rausch *et al.* 2012; Smolka *et al.* 2024 |
| 7 depth | a deletion that both programs describe wrongly | Rausch *et al.* 2012 |
| 8 two copies | calling each parental copy alone | Zook *et al.* 2020 |
| 9 how many reads | fewer reads, compared with theory | Smolka *et al.* 2024 |

**Other [callers](../terms/variant-calling.md).** Manta uses pairs and cut reads, and then puts the reads at a place together to a longer piece (Chen *et al.*, 2016). It is a common choice for short reads.

### 07b: Structural variants: when are two the same, how common are they, what do they do?

| step | what happens | source |
|---|---|---|
| 1 the same or not | our own measures against Truvari | English *et al.* 2022 |
| 2 and 3 strictness | one list, many scores | English *et al.* 2022; Zook *et al.* 2020 |
| 4 a population | sizes and frequencies in 63,046 people | Collins *et al.* 2020 |
| 5 our person | how common are the variants of HG002? | Collins *et al.* 2020 |
| 6 genes | are variants that break genes rarer? | Collins *et al.* 2020 |
| 7 copy number | finding the borders in a tumour | Olshen *et al.* 2004‡; Talevich *et al.* 2016 |

‡ We read only the abstract of this paper, on PubMed.

## Diagnostics

### 07a: Structural variants: finding changes that are longer than a read

- [ ] The question is known: which sizes and types matter?
- [ ] Read type and depth fit to it.
- [ ] Median and spread of the pair distance were checked (short reads).
- [ ] Reads were sorted by parental copy, if they are long enough.
- [ ] Depth was compared with the calls for all large deletions and duplications.
- [ ] Important variants were looked at by eye.
- [ ] A sample with known truth went through the same steps.
- [ ] Caller versions and settings are written down.

### 07b: Structural variants: when are two the same, how common are they, what do they do?

- [ ] Tool, version, limits and regions of the comparison are written down.
- [ ] A comparison by finished sequence was used, at least in repeats.
- [ ] Frequencies come from a data set that can see this type of variant.
- [ ] For each important variant: type, size, both borders, genes, frequency, and number of reads.
- [ ] The list of [transcripts](../terms/transcript.md) is written down.
- [ ] Segments were checked against single windows by eye.
- [ ] Variants with a possible meaning for a patient were confirmed by a second method and judged by trained people.

## What goes wrong

### 07a: Structural variants: finding changes that are longer than a read

* **"No variant found" from short reads.** For insertions and repeats it means very little (step 6).
* **One kind of trace only.** Pairs, cut reads, gaps and depth fail at different places (step 7).
* **Similar sequences at both ends.** They cause variants and hide them (step 7).
* **One call for two copies.** Look at the reads by parental copy where it matters (step 8).
* **Forgetting the library.** The spread of the pair distance decides which deletions can be seen (step 3).
* **A reference is one genome.** An "insertion" can be a sequence that is only missing in the reference (step 1).

### 07b: Structural variants: when are two the same, how common are they, what do they do?

* **[Recall](../terms/precision-and-recall.md) without the limits** (step 2).
* **Comparing lines instead of sequences** in repeats (step 3).
* **"Deleted" read as "damaged".** The reference can be the exception (step 5).
* **"Rare" in a repeat.** It may only be hard to see (step 5).
* **Comparing groups with different sizes** (step 6).
* **Too many segments.** Decide which step matters before you count borders (step 7).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| HG002, both ends of chr20: PacBio HiFi Revio (48x), Illumina NovaSeq (30x), the draft T2T-Q100 structural variant benchmark, and the gnomAD-SV v4.1 list of chr20 | GIAB defrabb V0.020 | public domain (NIST) |
| Tumour line HCC1395 and matched normal HCC1395BL, WGS, region chr20:31.5-50 Mb, with the consensus truth set | SEQC2 (PRJNA489865) | public domain (NCBI) |

## Sources

- Chen X, et al. (2016). Manta: rapid detection of structural variants and [indels](../terms/indel.md) for germline and cancer sequencing applications. *Bioinformatics (Oxford, England)* 32:1220-1222. [doi](https://doi.org/10.1093/bioinformatics/btv710)
- Collins RL, et al. (2020). A structural variation reference for medical and population genetics. *Nature* 581:444-451. [doi](https://doi.org/10.1038/s41586-020-2287-8)
- English AC, Menon VK, Gibbs RA, Metcalf GA, Sedlazeck FJ (2022). Truvari: refined structural variant comparison preserves allelic diversity. *Genome biology* 23:271. [doi](https://doi.org/10.1186/s13059-022-02840-6)
- Fang LT, et al. (2021). Establishing community reference samples, data and call sets for benchmarking cancer mutation detection using whole-genome sequencing. *Nature biotechnology* 39:1151-1160. [doi](https://doi.org/10.1038/s41587-021-00993-6)
- Mahmoud M, et al. (2019). Structural variant calling: the long and the short of it. *Genome biology* 20:246. [doi](https://doi.org/10.1186/s13059-019-1828-7)
- Olshen AB, Venkatraman ES, Lucito R, Wigler M (2004). Circular binary segmentation for the analysis of array-based DNA copy number data. *Biostatistics (Oxford, England)* 5:557-572. [doi](https://doi.org/10.1093/biostatistics/kxh008)
- Pedersen BS, Collins RL, Talkowski ME, Quinlan AR (2017). Indexcov: fast [coverage](../terms/coverage.md) quality control for whole-genome sequencing. *GigaScience* 6:1-6. [doi](https://doi.org/10.1093/gigascience/gix090)
- Rausch T, et al. (2012). DELLY: structural variant discovery by integrated paired-end and split-read analysis. *Bioinformatics (Oxford, England)* 28:i333-i339. [doi](https://doi.org/10.1093/bioinformatics/bts378)
- Smolka M, et al. (2024). Detection of mosaic and population-level structural variants with Sniffles2. *Nature biotechnology* 42:1571-1580. [doi](https://doi.org/10.1038/s41587-023-02024-y)
- Talevich E, Shain AH, Botton T, Bastian BC (2016). CNVkit: Genome-Wide Copy Number Detection and Visualization from Targeted DNA Sequencing. *PLoS computational biology* 12:e1004873. [doi](https://doi.org/10.1371/journal.pcbi.1004873)
- Zook JM, et al. (2020). A robust benchmark for detection of germline large deletions and insertions. *Nature biotechnology* 38:1347-1355. [doi](https://doi.org/10.1038/s41587-020-0538-8)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 6: Somatic variants and cancer genomes](topic-6-somatic-variants-and-cancer-genomes.md) | Next: [Topic 8: Genome assembly](topic-8-genome-assembly.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
