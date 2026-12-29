# Topic 6: Somatic variants and cancer genomes

**Notebook:** `06a` [Python](../../modules/06_somatic_variants/06a_finding_somatic_mutations.ipynb), `06b` [Python](../../modules/06_somatic_variants/06b_signatures_and_cohorts.ipynb), step 6 of 42 in the [reading order](../guide/reading-order.md).

## The question

- **06a, [Somatic](../terms/somatic-mutation.md) variants: finding the mutations of a tumour.** Which mutations belong to the tumour only?
- **06b, Somatic variants: what caused the mutations, and which genes matter.** Which processes made the mutations of a tumour, and which genes are hit again and again in many patients?

## The biology in one picture

![Mutations in 26 kinds of tumours](../../modules/06_somatic_variants/figures/Alexandrov2020_fig1.jpg)

**Figure 1. How many mutations do tumours have?** Each dot is one tumour, each row one kind of tumour. The axis is logarithmic: 0 means one mutation per million bases, 1 means ten, -1 means one in ten million. Left: single letters replaced (SBS). Middle: two neighbouring letters replaced (DBS). Right: small insertions and deletions. The grey line in each row is the median. The coloured strips show which letters are replaced by which.

**What to take from it:** the numbers differ by a factor of more than one hundred between kinds of tumours, and also within one kind. Melanoma of the skin is at the top, a childhood brain tumour (pilocytic astrocytoma) at the bottom. Most tumours have between 0.1 and 10 replaced letters per million bases. Inherited variants are about one per thousand bases. **So for each somatic mutation there are hundreds or thousands of inherited variants that look the same in the tumour's [reads](../terms/read.md).** This is the main problem of this lesson.

*Source: Fig. 1 of Alexandrov et al. (2020), Nature 578:94, [10.1038/s41586-020-1943-3](https://doi.org/10.1038/s41586-020-1943-3). CC BY.*

## Key equations

### 06a: Somatic variants: finding the mutations of a tumour

**Is there a mutation in the tumour?** Take one position. $d$ reads cover it. Read $i$ says letter $b_i$, and its quality gives the error probability $e_i = 10^{-q_i/10}$. Suppose that a share $f$ of the DNA has the letter $m$ instead of the reference letter $r$. Then (Cibulskis *et al.*, 2013):

$$P(b_i \mid f) = \begin{cases} f\,\frac{e_i}{3} + (1-f)(1-e_i) & b_i = r \\ f\,(1-e_i) + (1-f)\,\frac{e_i}{3} & b_i = m \\ \frac{e_i}{3} & \text{otherwise} \end{cases} \qquad\quad L(f) = \prod_{i=1}^{d} P(b_i \mid f)$$

No mutation means $f = 0$. For the other side we take the share that we see, $\hat f$ = reads with $m$ / all reads. The [caller](../terms/variant-calling.md) asks how much better the second story is:

$$\text{LOD}_T = \log_{10} \frac{L(\hat f)}{L(0)} \; \geq \; 6.3 \tag{6.1}$$

**Why 6.3?** Mutations are rare. The paper assumes 3 per million bases, and one third of this for each of the three possible letters: $10^{-6}$. We want to be at least twice as sure of a mutation as of an error. So the reads must speak for the mutation by a factor of $2 / 10^{-6} = 2 \cdot 10^{6}$, and $\log_{10}(2 \cdot 10^6) = 6.3$.

**Example.** 40 reads, 4 of them with the new letter, all with quality 30 ($e = 0.001$), so $\hat f = 0.1$. A read with the new letter is about $0.1 / 0.00033 = 300$ times more likely under the mutation: $\log_{10} = 2.48$. A read with the old letter speaks a little against it: $\log_{10} 0.9 = -0.046$. Together $4 \cdot 2.48 - 36 \cdot 0.046 = 8.3$. This [passes](../terms/circular-consensus.md). With 3 of 40 reads the same sum gives 5.8, which does not.

**Is it inherited?** Now the normal sample must speak **against** an inherited variant with one copy, $f = 0.5$:

$$\text{LOD}_N = \log_{10} \frac{L(0)}{L(0.5)} \; \geq \; 2.2 \quad (\text{or } 5.5 \text{ at places that are known to vary in the population}) \tag{6.2}$$

Each clean read of the normal sample gives $\log_{10} 2 = 0.3$. So 8 clean reads are enough at an unknown place, and 19 are needed at a known one.

**How large should the [allele](../terms/allele.md) fraction be?** Let $p$ be the purity, $C$ the number of copies in the tumour cells at this place, and $m$ the number of these copies that carry the mutation. Normal cells have two copies. Count the copies in the tube (Carter *et al.*, 2012, equation 2):

$$f = \frac{p\,m}{p\,C + 2\,(1-p)} \tag{6.3}$$

**Example.** Purity 1, two copies, one mutated: $f = 0.5$. Purity 0.6 in the same place: $0.6 / (1.2 + 0.8) = 0.3$. Purity 0.6 and four copies, one mutated: $0.6 / (2.4 + 0.8) = 0.19$. Our tumour is a cell line without normal cells, so $p = 1$ and the formula is just $f = m / C$.

### 06b: Somatic variants: what caused the mutations, and which genes matter

**[Signatures](../terms/mutational-signature.md) as a product of two tables.** Let $V$ be a table with 96 rows (types) and one column per tumour. It holds counts. We look for two smaller tables:

$$V \approx W H \tag{6.4}$$

Each column of $W$ is a signature: 96 shares that add up to 1. Each column of $H$ says how many mutations of one tumour come from each signature. Nothing can be negative, because there is no negative number of mutations. This is **non-negative matrix factorisation** (NMF).

**Example with two types and two signatures.** Signature 1 makes 80 % type a and 20 % type b, signature 2 makes 10 % and 90 %. A tumour with 100 mutations from the first and 50 from the second has $100 \cdot 0.8 + 50 \cdot 0.1 = 85$ of type a and $100 \cdot 0.2 + 50 \cdot 0.9 = 65$ of type b. NMF goes the other way: it sees only the 85 and 65 of many tumours, and has to find both tables.

It starts with random numbers and repeats two steps. Each step multiplies with a factor that is above 1 where the product is too small, and below 1 where it is too large:

$$H_{kj} \leftarrow H_{kj} \, \frac{\sum_i W_{ik} \, V_{ij} / (WH)_{ij}}{\sum_i W_{ik}} \qquad\quad W_{ik} \leftarrow W_{ik} \, \frac{\sum_j H_{kj} \, V_{ij} / (WH)_{ij}}{\sum_j H_{kj}} \tag{6.5}$$

**How similar are two signatures?** We use the cosine of the angle between them, $\frac{a \cdot b}{|a|\,|b|}$. It is 1 for the same shape and 0 if they share nothing.

**How many signatures?** More signatures always fit better. So we also ask whether the same signatures come back when the data change a little. We replace each count by a random count around it ([Poisson](../terms/poisson-distribution.md)), run again, and compare.

**Do two genes avoid each other?** Of $N$ patients $a$ have a mutation in gene A and $b$ in gene B. If the genes have nothing to do with each other, the number $x$ with both follows the [hypergeometric](../terms/hypergeometric-test.md) distribution (Fisher's exact test):

$$P(x) = \frac{\binom{a}{x}\binom{N-a}{b-x}}{\binom{N}{b}} \tag{6.6}$$

**Example.** 193 patients, 52 with *FLT3*, 15 with *TP53*. By chance we expect $52 \cdot 15 / 193 = 4.0$ with both. We will see none. The formula gives $P(0) = 0.007$.

## The steps, and where they come from

### 06a: Somatic variants: finding the mutations of a tumour

| step | what happens | source |
|---|---|---|
| 1 look | the same places in tumour and normal | Koboldt 2020 |
| 2 our own caller | log odds in the tumour, log odds in the normal, filters | Cibulskis *et al.* 2013 |
| 3 Mutect2 | local assembly and a filter that learns from the data; with and without the normal sample | Benjamin *et al.* 2019 (preprint) |
| 4 what was missed | recall for each allele fraction, compared with theory | Cibulskis *et al.* 2013; Xiao *et al.* 2021 |
| 5 purity | the tumour diluted with normal reads | Fang *et al.* 2021; Xiao *et al.* 2021 |
| 6 copy number | the whole genome from two small index files | Pedersen *et al.* 2017; Carter *et al.* 2012 |
| 7 copies and allele fraction | the formula, and subclones | Carter *et al.* 2012; Roth *et al.* 2014‡ |
| 8 parental copies | inherited variants and mutations tell the same story | Koboldt 2020 |

**Other callers.** Strelka2 is another widely used caller. Its model allows that some tumour cells are in the normal sample, which is important for tumours of the blood (Kim *et al.*, 2018). Koboldt (2020) advises to combine two or more callers, because no single one is best everywhere. Xiao *et al.* (2021) saw that more callers raise the [precision](../terms/precision-and-recall.md) but cost recall, and that repeating the [library](../terms/library.md) is worth more than adding callers.

‡ We read only the abstract of this paper, on PubMed.

### 06b: Somatic variants: what caused the mutations, and which genes matter

| step | what happens | source |
|---|---|---|
| 1 two hits | the reads at three genes, tumour and normal | Fang *et al.* 2021 |
| 2 the spectrum | 96 types, and the distances | Alexandrov *et al.* 2013; Nik-Zainal *et al.* 2012 |
| 3 and 4 clusters | real showers, and a false one | Alexandrov *et al.* 2013 |
| 5 find signatures | non-negative matrix factorisation | Alexandrov *et al.* 2013; Alexandrov *et al.* 2020 |
| 6 test | who carries *BRCA1* or *BRCA2*? | Nik-Zainal *et al.* 2012 |
| 7 one new tumour | known signatures are fitted to HCC1395 | Alexandrov *et al.* 2020 |
| 8 and 9 many patients | which genes, which places, which pairs | Mayakonda *et al.* 2018 |
| 10 report | four classes of clinical meaning | Li *et al.* 2017‡ |

‡ We read only the abstract of this paper, on PubMed.

## Diagnostics

### 06a: Somatic variants: finding the mutations of a tumour

- [ ] A normal sample of the same person was sequenced, and the match was checked.
- [ ] Depth fits the question: which allele fraction must I find, and how many reads does this need?
- [ ] Mutect2 ran with the normal sample, gnomAD frequencies and a panel of normals, then `FilterMutectCalls`.
- [ ] For FFPE samples the orientation model was used.
- [ ] [Contamination](../terms/completeness-and-contamination.md) was estimated.
- [ ] Purity and [copy number](../terms/copy-number.md) were estimated, and allele fractions were read with the formula.
- [ ] Important mutations were looked at by eye in both samples.
- [ ] Caller versions, reference and list versions are written down.

### 06b: Somatic variants: what caused the mutations, and which genes matter

- [ ] Somatic calls are filtered, and mutations in antibody genes were looked at.
- [ ] The number of mutations per tumour is reported, and signatures only where there are enough.
- [ ] The list of signatures that I offered is written down, with the COSMIC version.
- [ ] The fit was repeated with resampled mutations, and ranges are given.
- [ ] A signature is supported by other evidence, for example a lost gene.
- [ ] Driver genes were judged by a test that knows gene length and mutation rate.
- [ ] P values for pairs were corrected for the number of pairs.
- [ ] [Transcript](../terms/transcript.md), database versions and dates are written down.

## What goes wrong

### 06a: Somatic variants: finding the mutations of a tumour

* **Calling a tumour without its normal sample** and reporting the calls as somatic (step 3).
* **Removing everything that is in dbSNP.** This list also contains well-known mutations of tumours, for example in *PIK3CA* and *IDH1*. Use a list with frequencies, and remove only what is common (Koboldt, 2020).
* **Tumour cells in the normal sample.** The caller then takes a true mutation for inherited (exercise 3).
* **Mixed-up samples.** Check that tumour and normal come from the same person: their inherited variants must agree, as in the left plot of step 2.
* **Trusting allele fractions near the limit** (step 5).
* **Counting letters where letters are lost.** Next to insertions and deletions single-letter callers see mutations that are not there (step 3).
* **Reading a copy number from depth alone.** Depth gives a ratio. The scale needs purity and ploidy, and more than one answer can fit (step 6).

**Two filters we did not run.** `CalculateContamination` estimates how much DNA of another person is in the tube. `LearnReadOrientationModel` finds damage that affects only one strand of the original DNA. Benjamin *et al.* (2019) say that FFPE samples need this second model.

### 06b: Somatic variants: what caused the mutations, and which genes matter

* **Fitting all known signatures to one tumour** (step 7).
* **Signatures from few mutations.** With 50 mutations the share of SBS3 in our tumour can come out anywhere between 0 and 67 % (exercise 2).
* **Believing that every signature is biology.** Errors of the sequencer make signatures, too (step 5).
* **Exomes and genomes mixed.** Exomes contain other three-letter words than the whole genome. The counts must be corrected first (Alexandrov *et al.*, 2013).
* **Frequent is not the same as important.** Long genes are hit by chance (step 9).
* **"Never together" without a test.** Rare genes are seldom together anyway. Compute how many you expect.
* **The normal sample is blood.** Look twice at antibody and T-cell receptor genes (step 4).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| Tumour line HCC1395 and matched normal HCC1395BL, WGS, region chr20:31.5-50 Mb, with the consensus truth set | SEQC2 (PRJNA489865) | public domain (NCBI) |
| Counts of 96 mutation types for 507 cancer genomes, and the COSMIC signatures | Sanger Institute FTP; COSMIC v3.4 | free download, see source |
| Mutations of 193 patients with acute myeloid leukaemia | maftools example file | open (MIT package) |

## Sources

- Alexandrov LB, et al. (2013). Signatures of mutational processes in human cancer. *Nature* 500:415-421. [doi](https://doi.org/10.1038/nature12477)
- Alexandrov LB, et al. (2020). The repertoire of mutational signatures in human cancer. *Nature* 578:94-101. [doi](https://doi.org/10.1038/s41586-020-1943-3)
- Benjamin D, et al. (2019). Calling Somatic SNVs and [Indels](../terms/indel.md) with Mutect2. *bioRxiv*. [doi](https://doi.org/10.1101/861054)
- Carter SL, et al. (2012). Absolute quantification of somatic DNA alterations in human cancer. *Nature biotechnology* 30:413-421. [doi](https://doi.org/10.1038/nbt.2203)
- Cibulskis K, et al. (2013). Sensitive detection of somatic point mutations in impure and heterogeneous cancer samples. *Nature biotechnology* 31:213-219. [doi](https://doi.org/10.1038/nbt.2514)
- Fang LT, et al. (2021). Establishing community reference samples, data and call sets for benchmarking cancer mutation detection using whole-genome sequencing. *Nature biotechnology* 39:1151-1160. [doi](https://doi.org/10.1038/s41587-021-00993-6)
- Karczewski KJ, et al. (2020). The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. [doi](https://doi.org/10.1038/s41586-020-2308-7)
- Kim S, et al. (2018). Strelka2: fast and accurate calling of germline and somatic variants. *Nature methods* 15:591-594. [doi](https://doi.org/10.1038/s41592-018-0051-x)
- Koboldt DC (2020). Best practices for variant calling in clinical sequencing. *Genome medicine* 12:91. [doi](https://doi.org/10.1186/s13073-020-00791-w)
- Li MM, et al. (2017). Standards and Guidelines for the Interpretation and Reporting of Sequence Variants in Cancer: A Joint [Consensus](../terms/consensus-genome.md) Recommendation of the Association for Molecular Pathology, American Society of Clinical Oncology, and College of American Pathologists. *The Journal of molecular diagnostics : JMD* 19:4-23. [doi](https://doi.org/10.1016/j.jmoldx.2016.10.002)
- Mayakonda A, Lin DC, Assenov Y, Plass C, Koeffler HP (2018). Maftools: efficient and comprehensive analysis of somatic variants in cancer. *Genome research* 28:1747-1756. [doi](https://doi.org/10.1101/gr.239244.118)
- McLaren W, et al. (2016). The Ensembl Variant Effect Predictor. *Genome biology* 17:122. [doi](https://doi.org/10.1186/s13059-016-0974-4)
- Nik-Zainal S, et al. (2012). Mutational processes molding the genomes of 21 breast cancers. *Cell* 149:979-993. [doi](https://doi.org/10.1016/j.cell.2012.04.024)
- Pedersen BS, Collins RL, Talkowski ME, Quinlan AR (2017). Indexcov: fast [coverage](../terms/coverage.md) quality control for whole-genome sequencing. *GigaScience* 6:1-6. [doi](https://doi.org/10.1093/gigascience/gix090)
- Roth A, et al. (2014). PyClone: statistical inference of clonal population structure in cancer. *Nature methods* 11:396-398. [doi](https://doi.org/10.1038/nmeth.2883)
- Xiao W, et al. (2021). Toward best practice in cancer mutation detection with whole-genome and whole-exome sequencing. *Nature biotechnology* 39:1141-1150. [doi](https://doi.org/10.1038/s41587-021-00994-5)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 5: Germline small variants](topic-5-germline-small-variants.md) | Next: [Topic 7: Structural and copy-number variants](topic-7-structural-and-copy-number-variants.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
