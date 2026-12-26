# Topic 28: Amplicon microbiome (16S)

**Notebook:** `28a` [R](../../modules/28_amplicon_microbiome/28a_reads_to_sequence_variants.Rmd), `28b` [R](../../modules/28_amplicon_microbiome/28b_comparing_samples.Rmd), `28c` [R](../../modules/28_amplicon_microbiome/28c_contamination.Rmd), step 14 of 32 in the [reading order](../guide/reading-order.md).

## The question

- **28a, Which bacteria are there? From [16S](../terms/16s-rrna-gene.md) [reads](../terms/read.md) to exact sequences.** A stool sample holds many kinds of bacteria. We read one gene that all of them have. How do we get from the reads to a list of bacteria, and how many entries of this list are only sequencing errors?
- **28b, Which bacteria changed? Comparing samples without being fooled by shares.** We have a table of bacteria for each sample. Which bacteria differ between two groups of samples? And why can a simple comparison of shares give the wrong answer?
- **28c, Is it in the sample or in the kit? Finding [contamination](../terms/completeness-and-contamination.md).** The chemicals of the laboratory contain traces of bacterial DNA. How do we know which bacteria come from the sample, and which from the kit?

## The biology in one picture

![Variable regions of the 16S gene](../../modules/28_amplicon_microbiome/figures/Johnson2019_fig1.jpg)

**Figure 1. How much does each part of the 16S gene tell us?** All of this was calculated from known sequences. **a:** how different the letters are between species along the gene. High means variable. The grey bands are the regions V1 to V9, the red lines below are parts that are often sequenced. **b:** for each part, the share of sequences that could **not** be given to the right species. **c:** the same on the tree of bacteria: the more red, the more species fail. **d:** the number of different sequences that are left if all sequences with at least 99 % identity are joined. The dashed line is the true number.

**What to take from it:** the whole gene (V1 to V9) is the best. The part V4 is the worst: 56 % of the sequences cannot be given to a species. **Our data are V4.** So we can hope for the genus, but often not for the species.

*Source: Fig. 1 of Johnson et al. (2019), Nature Communications 10:5029, [10.1038/s41467-019-13036-1](https://doi.org/10.1038/s41467-019-13036-1). CC BY.*

## Key equations

### 28a: Which bacteria are there? From 16S reads to exact sequences

**1. Expected errors.** A quality value $Q$ means an error probability of $10^{-Q/10}$ (module 02). The expected number of errors in a read is the sum over its letters:

$$EE = \sum_i 10^{-Q_i/10} \tag{28.1}$$

**Example:** 240 letters with $Q = 30$ give $240 \cdot 0.001 = 0.24$ errors. Ten letters with $Q = 10$ alone give $10 \cdot 0.1 = 1$ error. A few bad letters count more than many good ones.

**2. Is a rare sequence an error?** Take a frequent sequence $j$ with $n_j$ reads, and a similar, rare sequence $i$. The probability that one read of $j$ is read as $i$ is the product over all letters:

$$\lambda_{ji} = \prod_l p\big(j_l \to i_l \mid Q_l\big) \tag{28.2}$$

Then we expect $n_j \lambda_{ji}$ reads of $i$ by error. If we see $a$ of them, the [p-value](../terms/p-value.md) comes from the [Poisson](../terms/poisson-distribution.md) distribution, under the condition that we see the sequence at all:

$$p = \frac{P(X \ge a)}{1 - P(X = 0)}, \qquad X \sim \text{Poisson}(n_j \lambda_{ji}) \tag{28.3}$$

If $p$ is below $10^{-40}$, DADA2 calls the sequence real. This limit is very strict.

**3. Which genus?** Cut a sequence into all [words of](../terms/k-mer.md) eight letters. For each genus $G$, count in how many of its $M$ reference sequences the word $w$ occurs, $m(w)$. Then

$$P(w \mid G) = \frac{m(w) + P_w}{M + 1} \tag{28.4}$$

$P_w$ is the share of all reference sequences with this word. It prevents zeros. The score of a genus is the sum of $\ln P(w \mid G)$ over all words, and the genus with the highest score wins. To see how sure this is, repeat it 100 times with one eighth of the words. The share of the same answer is the **[bootstrap](../terms/bootstrap.md)** support.

### 28b: Which bacteria changed? Comparing samples without being fooled by shares

**1. Shannon [index](../terms/index-hopping-and-barcodes.md).** With the shares $p_i$ of all kinds:

$$H = -\sum_i p_i \ln p_i \tag{28.5}$$

**Example:** four kinds with 25 % each give $H = \ln 4 = 1.39$. With 97, 1, 1 and 1 % we get $H = 0.17$. $e^H$ is the number of equally frequent kinds that would give the same $H$: 4 in the first case, 1.2 in the second.

**2. The centered log-ratio (CLR).** We compare each kind with the average of all kinds in the same sample, on the log scale:

$$\text{clr}(x_i) = \ln x_i - \frac{1}{D} \sum_{j=1}^{D} \ln x_j \tag{28.6}$$

Zero has no logarithm, so we add 0.5 to all counts.

**Example:** a sample has 100 A, 100 B and 200 C. In a second sample, only A has grown, to 500.

| | A | B | C | B : C |
|---|---|---|---|---|
| shares, sample 1 | 25 % | 25 % | 50 % | 0.5 |
| shares, sample 2 | 62.5 % | 12.5 % | 25 % | 0.5 |
| CLR, sample 1 | −0.23 | −0.23 | 0.46 | |
| CLR, sample 2 | 0.84 | −0.77 | −0.07 | |

The shares of B and C fall by half, and their CLR values fall by 0.54, although nothing happened to them. **So the CLR does not repair everything.** The shift is $\ln(5)/D$. With 3 kinds it is large, with 100 kinds it is only 0.016. The ratio B : C never changes.

**3. [Distances between](../terms/distance-matrix.md) two samples.**

* **Bray-Curtis**, on shares: $1 - \sum_i \min(p_i, q_i)$. 0 means equal, 1 means no common kind. Frequent kinds decide.
* **Aitchison**: the usual straight distance, but on CLR values. Rare kinds count as much as frequent ones.
* **UniFrac**: uses the family tree. It is the share of the length of all branches that leads to only one of the two samples. Two samples with different, but closely related bacteria are then similar. The weighted form also uses how frequent they are.

**4. [PERMANOVA](../terms/permanova.md).** Are the distances between groups larger than inside the groups? With $N$ samples in $a$ groups, and $d_{ij}$ the distance of two samples:

$$SS_{total} = \frac{1}{N}\sum_{i<j} d_{ij}^2, \qquad SS_{within} = \sum_{groups} \frac{1}{n_g} \sum_{i<j \in g} d_{ij}^2, \qquad F = \frac{(SS_{total}-SS_{within})/(a-1)}{SS_{within}/(N-a)} \tag{28.7}$$

To get a p-value, we shuffle the [labels](../terms/permutation-test.md) of the groups many times and count how often $F$ is at least as large. $R^2 = 1 - SS_{within}/SS_{total}$ is the share of the differences that the groups explain.

### 28c: Is it in the sample or in the kit? Finding contamination

**1. Frequency.** Let $C$ be the foreign DNA, the same in each tube, and $T$ all DNA in the tube. The share of a contaminant is $f = C/T$. On the log scale:

$$\ln f = \ln C - \ln T \tag{28.8}$$

This is a line with slope $-1$. For a true bacterium, the share does not depend on $T$: a line with slope 0. We fit both lines, which have only their height as a free number, and compare the squares of the errors:

$$F = \frac{SS_{slope\,-1}}{SS_{slope\,0}} \tag{28.9}$$

If the falling line fits better, $F$ is small. The p-value comes from the F distribution with $n-1$ and $n-1$ degrees of freedom, where $n$ is the number of samples with this sequence.

**2. Prevalence.** In how many controls and in how many samples was the sequence seen? A test for two proportions asks if the share is higher in the controls.

**Example:** a sequence is seen in 29 of 30 controls (97 %), and in 260 of 539 samples (48 %). It is a clear contaminant, although it was seen in many more samples than controls.

**Note:** in `decontam`, a **small** value means contamination. The usual limit is 0.1 for the frequency test. For the prevalence test, 0.5 means: seen more often in controls than in samples.

## The steps, and where they come from

### 28a: Which bacteria are there? From 16S reads to exact sequences

| step | what happens | source |
|---|---|---|
| 1 look at the quality | how good are the letters along the read? | module 03 |
| 2 filter | cut the bad ends, remove bad reads | Callahan *et al.* 2016b |
| 3 error model | how often is an A read as a C? | DADA2: Callahan *et al.* 2016a |
| 4 denoise | error or real sequence? p-value by hand | DADA2: Callahan *et al.* 2016a |
| 5 join and clean | forward and reverse read, chimeras | DADA2: Callahan *et al.* 2016a, b |
| 6 compare with the truth | the mock community; raw reads, OTUs, ASVs | our own code |
| 7 names | the classifier with words of eight letters | Wang *et al.* 2007†; SILVA: Quast *et al.* 2013 |
| 8 first look | the bacteria of one mouse over time | data: Kozich *et al.* 2013† |

† We could not open these two papers. What we say about the data comes from the course page of the authors, the [MiSeq SOP of mothur](https://mothur.org/wiki/miseq_sop/).

### 28b: Which bacteria changed? Comparing samples without being fooled by shares

| step | what happens | source |
|---|---|---|
| 1 how many kinds | depth, rarefying, Shannon index | McMurdie and Holmes 2014 |
| 2 how different | Bray-Curtis, Aitchison, UniFrac | Gloor *et al.* 2017; Lozupone and Knight 2005† |
| 3 two groups | PERMANOVA, by hand | `vegan` |
| 4 which method is right | planted changes in real samples | our own code; data: Davis *et al.* 2018 |
| 5 which bacteria | ALDEx2 and ANCOM-BC | Nearing *et al.* 2022; Lin and Peddada 2020 |

† We could not open this paper.

**Why these methods?** Nearing *et al.* (2022) compared 14 methods on 38 data sets. The methods found very different numbers of bacteria. ALDEx2 and ANCOM-II agreed best with the [consensus](../terms/consensus-genome.md) of all methods, and the authors advise to use several methods. ANCOM-BC is a later method of the ANCOM family (Lin and Peddada, 2020).

### 28c: Is it in the sample or in the kit? Finding contamination

| step | what happens | source |
|---|---|---|
| 1 look at the controls | reads and DNA in samples and controls | our own code |
| 2 the simple rule | remove all that was seen in a control | shown as a warning |
| 3 frequency test | share against DNA, by hand | Davis *et al.* 2018 |
| 4 prevalence test | more often in controls than in samples | Davis *et al.* 2018 |
| 5 compare | both tests, and the list of known contaminants | Salter *et al.* 2014 |
| 6 clean | how much changes, and in which samples | our own code |

## Diagnostics

### 28a: Which bacteria are there? From 16S reads to exact sequences

* [ ] Region, primers and read length are written down.
* [ ] The error model was looked at: the line follows the points.
* [ ] A table shows how many reads are left after each step.
* [ ] A [mock community](../terms/mock-community.md) was sequenced in the same run and checked.
* [ ] Negative controls were sequenced (lesson 28c).
* [ ] Version of the reference collection and the bootstrap limit are written down.
* [ ] The sequences themselves are published together with the names.

### 28b: Which bacteria changed? Comparing samples without being fooled by shares

* [ ] The unit of the study is clear (mouse, cage, patient), and there are enough of them.
* [ ] Sequences from chloroplasts and mitochondria were removed, and it is written down.
* [ ] Reads per sample are reported. The number of kinds is compared at equal depth.
* [ ] The distance was chosen for a reason, and the result does not depend on it alone.
* [ ] Very rare sequences were removed before the tests, without looking at the groups.
* [ ] Two methods for changed bacteria were used, and both results are reported.
* [ ] The text says "relative to the other bacteria", not "increased".

### 28c: Is it in the sample or in the kit? Finding contamination

* [ ] Empty controls went through all steps, from the extraction on, in each [batch](../terms/batch-effect.md).
* [ ] The DNA concentration of each sample was measured and kept.
* [ ] The histogram or table of the scores was looked at before choosing a limit.
* [ ] The removed sequences are published in a table.
* [ ] Samples with mostly foreign reads were excluded. Cleaning is not enough for them.
* [ ] Numbers of the batches of all kits are written down.

## What goes wrong

### 28a: Which bacteria are there? From 16S reads to exact sequences

* **To count raw sequences as bacteria.** Most of them are errors.
* **To forget to remove the primers.** Here the reads begin after the primer. If they do not, the primers must be cut off first, or many real sequences look like [chimeras](../terms/chimera.md).
* **To cut the reads too short.** Forward and reverse read must still overlap.
* **To mix several sequencing runs in one error model.** Each run has its own error rates.
* **To write a species name from V4.** Two species can have the same sequence.
* **To read "not found" as "not there".** The primer may not fit, as for *P. acnes*.
* **To read [shares of reads](../terms/compositional-data.md) as shares of cells.** The [copy number](../terms/copy-number.md) and the [PCR](../terms/pcr.md) change them.

### 28b: Which bacteria changed? Comparing samples without being fooled by shares

* **To read a larger share as growth.** Something else may have become less. To know real numbers, measure the total too, for example with cell counts or added DNA of known amount.
* **To compare the number of kinds at different depth.** More reads, more kinds.
* **To use a test on shares.** It is wrong when frequent bacteria change.
* **To take the wrong column of a result.** Read the help page. A test with shuffled groups shows quickly if a method gives false hits.
* **To count samples of one animal as independent.** Also mice in one cage are not independent, because they share their bacteria.
* **To try many methods and report the one with the nicest result.** Choose before you look, or report all.

### 28c: Is it in the sample or in the kit? Finding contamination

* **No controls.** Without them and without DNA values, nobody can tell contamination from a discovery.
* **To remove everything that is in a control.** True bacteria also reach the controls.
* **To use only a list of known contaminants.** *Streptococcus* is on the list, and it is also the main genus of the mouth.
* **To trust the frequency test in very poor samples.** It assumes that there is much more true DNA than foreign DNA. Davis *et al.* advise to use the prevalence test there.
* **To test samples of one group with one kit, and the other group with another.** Then the kits differ, and it looks like biology. Mix the groups over all kits and days.
* **To clean, and then believe that all is clean.** Rare contaminants are not found, because they are seen in too few tubes.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| 16S V4 reads, stool of mice early and late after weaning, and a mock community | mothur MiSeq SOP | open, see source |
| SILVA training set for DADA2 | Zenodo 4587955 | CC BY 4.0 |

## Sources

- Callahan BJ, McMurdie PJ, Holmes SP (2017). Exact sequence variants should replace operational taxonomic units in marker-gene data analysis. *The ISME journal* 11:2639-2643. [doi](https://doi.org/10.1038/ismej.2017.119)
- Callahan BJ, Sankaran K, Fukuyama JA, McMurdie PJ, Holmes SP (2016). Bioconductor [Workflow](../terms/workflow.md) for Microbiome Data Analysis: from raw reads to community analyses. *F1000Research* 5:1492. [doi](https://doi.org/10.12688/f1000research.8986.2)
- Callahan BJ, et al. (2016). DADA2: High-resolution sample inference from Illumina amplicon data. *Nature methods* 13:581-583. [doi](https://doi.org/10.1038/nmeth.3869)
- Davis NM, Proctor DM, Holmes SP, Relman DA, Callahan BJ (2018). Simple statistical identification and removal of contaminant sequences in marker-gene and [metagenomics](../terms/metagenome.md) data. *Microbiome* 6:226. [doi](https://doi.org/10.1186/s40168-018-0605-2)
- Gloor GB, Macklaim JM, Pawlowsky-Glahn V, Egozcue JJ (2017). Microbiome Datasets Are Compositional: And This Is Not Optional. *Frontiers in microbiology* 8:2224. [doi](https://doi.org/10.3389/fmicb.2017.02224)
- Johnson JS, et al. (2019). Evaluation of 16S rRNA gene sequencing for species and strain-level microbiome analysis. *Nature communications* 10:5029. [doi](https://doi.org/10.1038/s41467-019-13036-1)
- Kozich JJ, Westcott SL, Baxter NT, Highlander SK, Schloss PD (2013). Development of a dual-index sequencing strategy and curation pipeline for analyzing amplicon sequence data on the MiSeq Illumina sequencing platform. *Applied and environmental microbiology* 79:5112-5120. [doi](https://doi.org/10.1128/aem.01043-13)
- Lin H, Peddada SD (2020). Analysis of compositions of microbiomes with bias correction. *Nature communications* 11:3514. [doi](https://doi.org/10.1038/s41467-020-17041-7)
- Lozupone C, Knight R (2005). UniFrac: a new phylogenetic method for comparing microbial communities. *Applied and environmental microbiology* 71:8228-8235. [doi](https://doi.org/10.1128/aem.71.12.8228-8235.2005)
- McMurdie PJ, Holmes S (2013). phyloseq: an R package for [reproducible](../terms/reproducibility.md) interactive analysis and graphics of microbiome census data. *PloS one* 8:e61217. [doi](https://doi.org/10.1371/journal.pone.0061217)
- McMurdie PJ, Holmes S (2014). Waste not, want not: why rarefying microbiome data is inadmissible. *PLoS computational biology* 10:e1003531. [doi](https://doi.org/10.1371/journal.pcbi.1003531)
- Nearing JT, et al. (2022). Microbiome differential abundance methods produce different results across 38 datasets. *Nature communications* 13:342. [doi](https://doi.org/10.1038/s41467-022-28034-z)
- Quast C, et al. (2013). The SILVA ribosomal RNA gene database project: improved data processing and web-based tools. *Nucleic acids research* 41:D590-6. [doi](https://doi.org/10.1093/nar/gks1219)
- Salter SJ, et al. (2014). Reagent and laboratory contamination can critically impact sequence-based microbiome analyses. *BMC biology* 12:87. [doi](https://doi.org/10.1186/s12915-014-0087-z)
- Wang Q, Garrity GM, Tiedje JM, Cole JR (2007). Naive Bayesian classifier for rapid assignment of rRNA sequences into the new bacterial [taxonomy](../terms/taxonomy.md). *Applied and environmental microbiology* 73:5261-5267. [doi](https://doi.org/10.1128/aem.00062-07)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 13: After a GWAS](topic-13-after-a-gwas.md) | Next: [Topic 29: Shotgun metagenomics](topic-29-shotgun-metagenomics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
