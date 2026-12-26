# Topic 5: Germline small variants

**Notebook:** `05a` [Python](../../modules/05_germline_variants/05a_from_reads_to_calls.ipynb), `05b` [Python](../../modules/05_germline_variants/05b_family_and_meaning.ipynb), step 5 of 32 in the [reading order](../guide/reading-order.md).

## The question

- **05a, Germline small variants: from [reads](../terms/read.md) to calls.** At which positions does this person differ from the [reference genome](../terms/reference-genome.md), and which of these calls are real?
- **05b, Germline small variants: a family, and what a variant means.** Which variants did a child inherit, which ones are new, and does any of them matter?

## The biology in one picture

![How variants are written down](../../modules/05_germline_variants/figures/Danecek2011_fig1.jpg)

**Figure 1. The variant call format, [VCF](../terms/vcf.md).** (a) A small VCF file. Lines with `##` explain the fields. Then comes one line per variant: chromosome, position, name, reference letters, other letters, quality, filter, further information, and one column per person. (b) to (e) Four small variants, each as an [alignment](../terms/alignment.md) and as a VCF line: one letter replaced, one inserted, two deleted, a replacement of two letters by one. (f) A large deletion, written with a symbol. (g) The same difference can be written in several ways. The recommended way uses the shortest form and the lowest position.

**What to take from it:** in the [genotype](../terms/genotype.md), 0 means the reference and 1 the first other form. A deletion is written with the letter **before** it, so the position is one less than you may expect. And one variant can have several correct spellings. This becomes a real problem in step 5.

*Source: Fig. 1 of Danecek et al. (2011), Bioinformatics 27:2156, [10.1093/bioinformatics/btr330](https://doi.org/10.1093/bioinformatics/btr330). CC BY-NC.*

## Key equations

### 05a: Germline small variants: from reads to calls

**The probability of the reads.** Take one position. The reference has the letter R there, some reads say A. Each letter has an error probability $\varepsilon$, given by its quality $q$: $\varepsilon = 10^{-q/10}$. Let $g$ be the number of reference copies in a person with two copies. A read comes from either copy with the same chance, so for a read $j$:

$$P(\text{read } j \text{ says R} \mid g) = \frac{g(1-\varepsilon_j) + (2-g)\,\varepsilon_j}{2} \qquad P(\text{read } j \text{ says A} \mid g) = \frac{(2-g)(1-\varepsilon_j) + g\,\varepsilon_j}{2} \tag{5.1}$$

The product over all reads is the **[genotype likelihood](../terms/genotype-likelihood.md)** $L(g)$ (Li, 2011, equation 2). For $g = 1$ every read has the probability $\tfrac12$, whatever its quality.

**Example.** 10 reads, all with $q = 30$ ($\varepsilon = 0.001$). Six say R, four say A.

* `0/0`: $0.999^6 \cdot 0.001^4 \approx 10^{-12}$
* `0/1`: $0.5^{10} \approx 10^{-3}$
* `1/1`: $0.001^6 \cdot 0.999^4 \approx 10^{-18}$

**From likelihood to answer: the theorem of Bayes.** Most positions are like the reference. We knew this before we saw a read, and it must count. With a prior $P(G)$:

$$P(G \mid \text{reads}) = \frac{P(G)\,L(G)}{\sum_{G'} P(G')\,L(G')} \tag{5.2}$$

We use 0.001 for `0/1`, the value that HaplotypeCaller uses for the rate of SNPs (Poplin *et al.*, 2018a), and half of it for `1/1` (our choice). In the example `0/1` wins easily: $10^{-3} \cdot 10^{-3}$ against $10^{-12}$.

**The quality of a call** is $\text{QUAL} = -10 \log_{10} P(\texttt{0/0} \mid \text{reads})$. QUAL 30 means: a chance of 1 in 1000 that there is no variant.

**How good is a list of calls?** (Krusche *et al.*, 2019)

$$\text{recall} = \frac{\text{true variants found}}{\text{all true variants}} \qquad \text{precision} = \frac{\text{right calls}}{\text{all calls}} \qquad F_1 = \frac{2 \cdot \text{precision} \cdot \text{recall}}{\text{precision} + \text{recall}} \tag{5.3}$$

The share of correct "no variant" positions is not used. Almost the whole genome is such a position, so this number would always look perfect.

### 05b: Germline small variants: a family, and what a variant means

**How many new mutations do we expect?** Two copies, $\ell$ bases, rate $\mu$ per base:

$$E = 2 \mu \ell = 2 \cdot 1.29 \times 10^{-8} \cdot 3 \times 10^6 = 0.08 \tag{5.4}$$

in our 3 million bases. So most likely there is none.

**Why new mutations are hard.** About 50,000 inherited variants lie in the coding part of a genome, against one new mutation. A [caller](../terms/variant-calling.md) with 99.9 % [precision](../terms/precision-and-recall.md) still makes 50 false calls there. So 50 of 51 "new" variants would be errors (Koboldt, 2020). The rarer the thing you look for, the more false hits stand next to each true one.

**[Transitions](../terms/transitions-and-transversions.md) and transversions.** Changes between A and G or between C and T are **transitions** (Ti). All other changes are **transversions** (Tv). Each letter has one possible transition and two transversions. If errors hit letters at random, then $\text{Ti/Tv} = 0.5$. True variants in human genomes have about 2.1, because transitions happen more often (DePristo *et al.* (2011) report 2.15 and 2.05 for their final calls). So the ratio of a call set tells us how many errors it holds, even without a truth list.

**Rules for the meaning.** The ACMG guideline (Richards *et al.*, 2015) gives each piece of evidence a code and a weight. PVS1 is very strong: loss of function in a gene where this is known to cause disease. BA1 is enough alone: the letter makes up more than 5 % of all copies in the population. The codes are then added up by fixed rules to one of five classes: pathogenic, likely pathogenic, uncertain significance, likely benign, benign. "Likely" means more than 90 % certain.

## The steps, and where they come from

### 05a: Germline small variants: from reads to calls

![Standard pipelines](../../modules/05_germline_variants/figures/Koboldt2020_fig1.jpg)

**Figure 3. Three standard pipelines.** (a) From raw reads to a file that is ready for calling. White boxes are optional. (b) A family of three: the three files are called together, then the paths for inherited and for new variants split. (c) Tumour and normal tissue of one person.

**What to take from it:** this lesson follows (a) and then calls one person. Part b of this module follows (b). Module 06 follows (c). Recalibration of base qualities (BQSR) is drawn as optional.

*Source: Fig. 1 of Koboldt (2020), Genome Medicine 12:91, [10.1186/s13073-020-00791-w](https://doi.org/10.1186/s13073-020-00791-w). CC BY.*

| step | what happens | source |
|---|---|---|
| 1 align, mark duplicates | reads get a place; copies of the same DNA piece are marked | Van der Auwera *et al.* 2013; DePristo *et al.* 2011; McKenna *et al.* 2010† |
| 2 and 3 genotypes by hand | the probability of the reads under each genotype | Li 2011 |
| 4 HaplotypeCaller | rebuilds the local sequence, then calls | Poplin *et al.* 2018a |
| 5 compare with the truth | recall and precision, by type and by region | Krusche *et al.* 2019; Zook *et al.* 2019; Wagner *et al.* 2022; Olson *et al.* 2022 |
| 6 filter | fixed limits on quality measures | Van der Auwera *et al.* 2013 |
| 7 depth | how many reads are enough | Koboldt 2020 |

**Another way: DeepVariant.** It turns the reads around a possible variant into an image, and a neural network that was trained on known genotypes reads the genotype from it (Poplin *et al.*, 2018b). We do not run it here. In the comparison of Olson *et al.* (2022), most of the submitted programs used deep learning. Among those that used only short reads, the best were statistical methods with a graph as reference.

† We could not open this paper. We cite it as the origin of the method and take no detail from it.

### 05b: Germline small variants: a family, and what a variant means

| step | what happens | source |
|---|---|---|
| 1 one file per person | HaplotypeCaller writes a GVCF, which also describes the places without a variant | Poplin *et al.* 2018 |
| 2 joint calling | one table with all people and all variant places | Poplin *et al.* 2018; Koboldt 2020 |
| 3 and 4 the family test | genotypes against the law of inheritance, new mutations | Zook *et al.* 2019; Wagner *et al.* 2022 |
| 5 quality numbers | transitions and transversions, who passed on what | DePristo *et al.* 2011 |
| 6 effect on proteins | position and letters against the list of genes | Danecek & McCarthy 2017; McLaren *et al.* 2016; Cingolani *et al.* 2012† |
| 7 frequency and meaning | public databases, rules of the ACMG | Karczewski *et al.* 2020; Richards *et al.* 2015 |

† We could not open this paper (SnpEff). We cite it as another tool for the same job and take no detail from it.

## Diagnostics

### 05a: Germline small variants: from reads to calls

- [ ] The reference version is written down, and all files use it.
- [ ] Reads are aligned to the whole genome, sorted, with [duplicates](../terms/duplicate.md) marked and a read group with the sample name.
- [ ] I know the average depth, and the share of positions with too few reads.
- [ ] I ran the whole pipeline on a sample with known truth, such as HG002, prepared like my own samples.
- [ ] I report recall and precision by type and by region.
- [ ] I looked at the reads of every variant that matters.
- [ ] Variants are [normalised](../terms/normalisation.md) before I compare or join lists.

### 05b: Germline small variants: a family, and what a variant means

- [ ] One GVCF per person, then joint calling of all people of the study.
- [ ] The family relations are confirmed from the data.
- [ ] Share of places that do not fit the family, by type and by region.
- [ ] Ti/Tv is near 2.1 for a whole genome.
- [ ] New mutations: strict limits, reads of all three people looked at, confirmed by a second method.
- [ ] I know whether the DNA comes from blood, saliva or a cell line.
- [ ] [Transcript](../terms/transcript.md), gene list version, database version and date are written down.
- [ ] Medical conclusions were drawn by people trained for it.

## What goes wrong

### 05a: Germline small variants: from reads to calls

* **One number for the whole genome.** Report SNVs and [indels](../terms/indel.md) apart, and easy and difficult regions apart (step 5).
* **Comparing VCF files as text.** Normalise first, and use a tool that compares sequences (step 5).
* **Missing is not the same as reference.** A normal VCF lists only variants. If a position is not in the file, the person may be `0/0`, or there may have been no reads. Part b shows the solution.
* **Copying filter limits.** They can cost more than they gain (step 6).
* **Different references.** GRCh37 and GRCh38 have different positions, and `chr20` and `20` are two names for the same thing. Reads, truth and region lists must match.
* **Counting from 0 or 1.** VCF counts from 1, BED from 0.
* **Trusting a truth list everywhere.** It is valid only inside its own region file.

### 05b: Germline small variants: a family, and what a variant means

* **Three separate VCF files instead of joint calling.** Missing in the parents' files does not mean `0/0` (step 2).
* **Believing a new mutation because its quality is high.** Quality speaks about the sample, not about where the change happened (step 4).
* **Mixed-up samples.** If the wrong parent is in the family, a large share of the places will not fit (exercise 3). Check this first.
* **Reading variants one by one.** Two variants in one [codon](../terms/codon.md) must be read together (Figure 1).
* **Using a frequency from another population.** A variant can be rare in one group and common in another.
* **Old databases.** Write down the version and the date of ClinVar and gnomAD.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| HG002, HG003, HG004: Illumina reads, truth sets and difficult regions for chr20:10-13 Mb, cut out of the remote files by the lesson | GIAB NIST HiSeq 60x, NISTv4.2.1, stratifications v3.6; ClinVar; gnomAD v4.1 | public domain (NIST, NCBI); gnomAD open |

## Sources

- Cingolani P, et al. (2012). A program for annotating and predicting the effects of single nucleotide polymorphisms, SnpEff: SNPs in the genome of Drosophila melanogaster strain w1118; iso-2; iso-3. *Fly* 6:80-92. [doi](https://doi.org/10.4161/fly.19695)
- Danecek P, McCarthy SA (2017). BCFtools/csq: haplotype-aware variant consequences. *Bioinformatics (Oxford, England)* 33:2037-2039. [doi](https://doi.org/10.1093/bioinformatics/btx100)
- Danecek P, et al. (2011). The variant call format and VCFtools. *Bioinformatics (Oxford, England)* 27:2156-2158. [doi](https://doi.org/10.1093/bioinformatics/btr330)
- Danecek P, et al. (2021). Twelve years of SAMtools and BCFtools. *GigaScience* 10:giab008. [doi](https://doi.org/10.1093/gigascience/giab008)
- DePristo MA, et al. (2011). A framework for variation discovery and genotyping using next-generation DNA sequencing data. *Nature genetics* 43:491-498. [doi](https://doi.org/10.1038/ng.806)
- Karczewski KJ, et al. (2020). The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature* 581:434-443. [doi](https://doi.org/10.1038/s41586-020-2308-7)
- Koboldt DC (2020). Best practices for variant calling in clinical sequencing. *Genome medicine* 12:91. [doi](https://doi.org/10.1186/s13073-020-00791-w)
- Krusche P, et al. (2019). Best practices for benchmarking germline small-variant calls in human genomes. *Nature biotechnology* 37:555-560. [doi](https://doi.org/10.1038/s41587-019-0054-x)
- Li H (2011). A statistical framework for SNP calling, mutation discovery, association mapping and population genetical parameter estimation from sequencing data. *Bioinformatics (Oxford, England)* 27:2987-2993. [doi](https://doi.org/10.1093/bioinformatics/btr509)
- McKenna A, et al. (2010). The Genome Analysis Toolkit: a MapReduce framework for analyzing next-generation DNA sequencing data. *Genome research* 20:1297-1303. [doi](https://doi.org/10.1101/gr.107524.110)
- McLaren W, et al. (2016). The Ensembl Variant Effect Predictor. *Genome biology* 17:122. [doi](https://doi.org/10.1186/s13059-016-0974-4)
- Olson ND, et al. (2022). PrecisionFDA Truth Challenge V2: Calling variants from short and [long reads](../terms/long-reads.md) in difficult-to-map regions. *Cell genomics* 2:S2666-979X(22)00058-1. [doi](https://doi.org/10.1016/j.xgen.2022.100129)
- Poplin R, et al. (2017). Scaling accurate genetic variant discovery to tens of thousands of samples. *bioRxiv*. [doi](https://doi.org/10.1101/201178)
- Poplin R, et al. (2018). A universal SNP and small-indel variant caller using deep neural networks. *Nature biotechnology* 36:983-987. [doi](https://doi.org/10.1038/nbt.4235)
- Richards S, et al. (2015). Standards and guidelines for the interpretation of sequence variants: a joint [consensus](../terms/consensus-genome.md) recommendation of the American College of Medical Genetics and Genomics and the Association for Molecular Pathology. *Genetics in medicine : official journal of the American College of Medical Genetics* 17:405-424. [doi](https://doi.org/10.1038/gim.2015.30)
- Van der Auwera GA, et al. (2013). From FastQ data to high confidence variant calls: the Genome Analysis Toolkit best practices pipeline. *Current protocols in bioinformatics* 43:11.10.1-11.10.33. [doi](https://doi.org/10.1002/0471250953.bi1110s43)
- Wagner J, et al. (2022). Benchmarking challenging small variants with linked and long reads. *Cell genomics* 2. [doi](https://doi.org/10.1016/j.xgen.2022.100128)
- Zook JM, et al. (2019). An open resource for accurately benchmarking small variant and reference calls. *Nature biotechnology* 37:561-566. [doi](https://doi.org/10.1038/s41587-019-0074-6)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 4: Sequence alignment](topic-4-sequence-alignment.md) | Next: [Topic 6: Somatic variants and cancer genomes](topic-6-somatic-variants-and-cancer-genomes.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
