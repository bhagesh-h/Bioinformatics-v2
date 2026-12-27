# Topic 11: Population genetics

**Notebook:** `11a` [Python](../../modules/11_population_genetics/11a_diversity_and_the_coalescent.ipynb), `11b` [Python](../../modules/11_population_genetics/11b_structure_and_ancestry.ipynb), step 11 of 35 in the [reading order](../guide/reading-order.md).

## The question

- **11a, Diversity: what chance and history do to genomes.** Two copies of chromosome 22 differ at tens of thousands of letters. Where do the differences come from, and why are there more in some populations than in others?
- **11b, Structure: groups, mixtures and what a bar plot cannot tell.** Can we see from the genomes alone where the ancestors of people lived? Which groups are mixed? And how different are groups really?

## The biology in one picture

![Trees and mutations](../../modules/11_population_genetics/figures/Baumdicker2022_fig1.jpg)

**Figure 1. Six chromosomes and their ancestors.** Three people (blue, orange, green) with two chromosomes each. Time runs upwards into the past. A: the genome of 1,000 letters has two trees, one for positions 0 to 686 and one for the rest, because a recombination took place between them. B: mutations (red) are put on the branches. All chromosomes below a mutation carry the new letter.

**What to take from it:** a mutation on a long branch near the top is found in many chromosomes. One near the bottom is found in a single one. So the frequencies of the letters tell us about the shape of the tree, and the shape tells us about the history of the population. The two blue chromosomes of one person can be further apart than chromosomes of two different people (right tree).

*Source: Fig. 1 of Baumdicker et al. (2022), Genetics 220:iyab229, [10.1093/genetics/iyab229](https://doi.org/10.1093/genetics/iyab229). CC BY.*

## Key equations

### 11a: Diversity: what chance and history do to genomes

$N$ is the number of people, so there are $2N$ copies of each chromosome. $n$ is the number of chromosomes in our sample.

**Drift.** Each generation the diversity shrinks by the factor $1 - \frac{1}{2N}$. A letter with frequency $p$ will be the only one left in the end with probability $p$. **Example:** a letter that was just born has $p = 1/(2N)$. With 10,000 people it wins with a chance of 1 in 20,000.

**Two lines meet.** The chance that two chromosomes have the same parent copy one generation ago is $1/(2N)$. So two lines need on average $2N$ generations to meet. With $k$ lines there are $k(k-1)/2$ pairs, and one of them meets much sooner. In units of $2N$ generations the mean waiting time is

$$E[T_k] = \frac{2}{k(k-1)} \tag{11.1}$$

**Example:** 10 lines wait $2/90 = 0.02$ for the first meeting. The last 2 lines wait 1.0. **The last step takes more than half of the whole time.** The age of the common ancestor of all is $2(1 - 1/n)$ on average.

**Two ways to measure diversity.** If each chromosome gets $\mu$ new mutations for each letter in each generation, then with $\theta = 4N\mu$:

* $\pi$: the mean number of differences between two chromosomes. For a letter with $x$ copies in the sample it is $\frac{2x(n-x)}{n(n-1)}$. We add this over all letters.
* $\theta_W = S / a_1$, where $S$ is the number of variants and $a_1 = 1 + \frac12 + \frac13 + \dots + \frac{1}{n-1}$ (Watterson's estimator).

If the population has a constant size and there is no selection, both estimate the same number.

**Example:** 4 chromosomes, 3 variants with 1, 1 and 2 copies. $\pi = \frac{2\cdot1\cdot3}{12} + \frac{2\cdot1\cdot3}{12} + \frac{2\cdot2\cdot2}{12} = 0.5 + 0.5 + 0.67 = 1.67$. $a_1 = 1.83$, so $\theta_W = 3/1.83 = 1.64$.

**Tajima's D** is $\pi - \theta_W$, divided by its standard error. Rare letters add little to $\pi$, but each counts as one in $S$. So:

* $D < 0$: many rare letters. Growth, or selection that has just swept through.
* $D > 0$: many letters of middle frequency. Bottleneck, or two groups mixed.

**The spectrum.** With constant size we expect $\theta / k$ letters that are found in $k$ copies. So letters with one copy are twice as common as those with two.

### 11b: Structure: groups, mixtures and what a bar plot cannot tell

**[PCA](../terms/principal-component-analysis.md).** Let $g_{ij}$ be the number of copies (0, 1, 2) of a letter in person $i$ at variant $j$, and $p_j$ its frequency. We centre and scale each variant:

$$x_{ij} = \frac{g_{ij} - 2p_j}{\sqrt{2 p_j (1 - p_j)}} \tag{11.2}$$

Then we compute how similar each pair of people is, $XX^T / m$ for $m$ variants. The first eigenvector of this table is the direction in which people differ most, the second one the next, and so on.

**ADMIXTURE.** Person $i$ gets a part $q_{ik}$ of the genome from ancestral group $k$ (the parts add up to 1). In group $k$ the letter $j$ has the frequency $f_{kj}$. Then the chance that a copy in person $i$ is this letter is $\sum_k q_{ik} f_{kj}$. The program looks for the $q$ and $f$ that make the [genotypes](../terms/genotype.md) most likely.

**Example:** a person has 80 % of group 1 and 20 % of group 2. A letter has the frequency 0.1 in group 1 and 0.9 in group 2. The chance is $0.8 \cdot 0.1 + 0.2 \cdot 0.9 = 0.26$.

**$f_3$, a test for mixture.** Let $a$, $b$, $c$ be the frequencies in three populations. If C is a mixture of relatives of A and B, its frequencies lie between those of A and B. Then $(c-a)$ and $(c-b)$ have opposite signs, and

$$f_3 = \text{mean of } (c-a)(c-b) \tag{11.3}$$

is negative. Without mixture it cannot be negative (except by chance). **Example:** $a = 0.2$, $b = 0.8$, $c = 0.5$: $0.3 \cdot (-0.3) = -0.09$. Strong drift in C can hide a mixture, so a positive value proves nothing.

**$F_{ST}$** is the part of the variation that lies between two populations. 0: the same frequencies. 1: no letter in common. Hudson's estimator for one variant is

$$F_{ST} = \frac{(p_1 - p_2)^2 - \frac{p_1(1-p_1)}{n_1 - 1} - \frac{p_2(1-p_2)}{n_2 - 1}}{p_1(1-p_2) + p_2(1-p_1)} \tag{11.4}$$

$n_1$ and $n_2$ are the numbers of chromosomes. The two small terms above remove the error of small samples. **Example:** $p_1 = 0.5$, $p_2 = 0.2$, large samples: $0.09 / (0.4 + 0.1) = 0.18$.

To join many variants, add up all numerators, add up all denominators, and divide (ratio of averages). Do not take the mean of the single $F_{ST}$ values. Step 6 shows why.

## The steps, and where they come from

### 11a: Diversity: what chance and history do to genomes

| step | what happens | source |
|---|---|---|
| 1 drift | the frequency of a letter by chance | Wright-Fisher model |
| 2 diversity | variants, π, θ and Tajima's D for 26 populations | Auton *et al.* 2015; Tajima 1989 ‡ |
| 3 spectrum | how many letters are rare? | Auton *et al.* 2015 |
| 4 LD | how far do neighbours stay together? | Auton *et al.* 2015 |
| 5 coalescent | trees by hand and with `msprime` | Kelleher *et al.* 2016; Baumdicker *et al.* 2022 |
| 6 histories | growth, bottleneck, hidden groups | |
| 7 real windows | Tajima's D along chromosome 22 | |

### 11b: Structure: groups, mixtures and what a bar plot cannot tell

| step | what happens | source |
|---|---|---|
| 1 thin out | keep variants that are nearly independent | Lawson *et al.* 2018 |
| 2 PCA | the main axes of difference between people | Patterson *et al.* 2006; Price *et al.* 2006 ‡ |
| 3 traps of PCA | LD and unequal samples | Patterson *et al.* 2006 |
| 4 ADMIXTURE | each person as a mixture of $K$ groups | Alexander *et al.* 2009 ‡ |
| 5 is it history? | three simulated histories, and a test for mixture | Lawson *et al.* 2018; Patterson *et al.* 2012 ‡ |
| 6 $F_{ST}$ | how different are two populations? | Bhatia *et al.* 2013 |

## Diagnostics

### 11a: Diversity: what chance and history do to genomes

- [ ] All populations have the same number of chromosomes in the comparison.
- [ ] The number of letters that could be [read](../terms/read.md) is known, if you report π for each letter.
- [ ] The depth of the data and the loss of rare letters are reported.
- [ ] Related people were removed.
- [ ] The sample was checked for hidden groups.
- [ ] Windows are compared with the whole genome or with a simulation of a fitting history.
- [ ] The names of the populations say where the people were sampled.

### 11b: Structure: groups, mixtures and what a bar plot cannot tell

- [ ] Related people were removed, and the variants were thinned for [LD](../terms/linkage-disequilibrium.md).
- [ ] Long regions of LD were removed, or the weights of the axes were looked at.
- [ ] The numbers of people for each group are given.
- [ ] For ADMIXTURE: several K, several starts, [cross-validation](../terms/cross-validation.md) error shown.
- [ ] Mixture was tested with a second method such as $f_3$.
- [ ] The estimator of $F_{ST}$, the choice of variants and the way of averaging are written down.
- [ ] The words for groups describe the sample, not a "race".

## What goes wrong

### 11a: Diversity: what chance and history do to genomes

* **Comparing the number of variants of samples with different sizes.** Use π, or bring all to the same number of chromosomes (step 3, exercise 3).
* **Reading a negative D as selection.** Growth does the same to the whole genome.
* **Mixing two groups without knowing it** (step 6).
* **Forgetting the data.** Low depth loses rare letters, and this pushes D up.
* **Trusting the ancestral letter.** A few errors make a false bump of very common new letters.
* **Telling a story from one tree.** Chance alone gives very different trees.
* **Reading $N$ as the number of people who lived.** It is the size of a simple model population with the same drift.

### 11b: Structure: groups, mixtures and what a bar plot cannot tell

* **PCA or ADMIXTURE without thinning for LD** (step 3).
* **Reading distances or empty spaces in a PCA plot as history.** They depend on the sample.
* **Telling a story of mixture from a bar plot alone** (step 5).
* **Showing one K and one start.** Show several.
* **Giving colours the names of peoples.** "Like the CHB sample" is correct, "Chinese ancestry" is not.
* **Averaging $F_{ST}$ over variants.** Divide the sums (step 6).
* **Taking a positive $f_3$ as proof against mixture.**
* **Using population names as if they were biology.** They say where people were sampled.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Chromosome 22 genotypes of 2,504 people from 26 populations | 1000 Genomes 20130502 | open (IGSR) |

## Sources

- 1000 Genomes Project Consortium, et al. (2015). A global reference for human genetic variation. *Nature* 526:68-74. [doi](https://doi.org/10.1038/nature15393)
- Alexander DH, Novembre J, Lange K (2009). Fast model-based estimation of ancestry in unrelated individuals. *Genome research* 19:1655-1664. [doi](https://doi.org/10.1101/gr.094052.109)
- Baumdicker F, et al. (2022). Efficient ancestry and mutation simulation with msprime 1.0. *Genetics* 220:iyab229. [doi](https://doi.org/10.1093/genetics/iyab229)
- Bhatia G, Patterson N, Sankararaman S, Price AL (2013). Estimating and interpreting [FST](../terms/fst.md): the impact of rare variants. *Genome research* 23:1514-1521. [doi](https://doi.org/10.1101/gr.154831.113)
- Chang CC, et al. (2015). Second-generation PLINK: rising to the challenge of larger and richer datasets. *GigaScience* 4:7. [doi](https://doi.org/10.1186/s13742-015-0047-8)
- Kelleher J, Etheridge AM, McVean G (2016). Efficient [Coalescent](../terms/coalescent.md) Simulation and Genealogical Analysis for Large Sample Sizes. *PLoS computational biology* 12:e1004842. [doi](https://doi.org/10.1371/journal.pcbi.1004842)
- Lawson DJ, van Dorp L, Falush D (2018). A tutorial on how not to over-interpret STRUCTURE and ADMIXTURE bar plots. *Nature communications* 9:3258. [doi](https://doi.org/10.1038/s41467-018-05257-7)
- Patterson N, Price AL, Reich D (2006). Population structure and eigenanalysis. *PLoS genetics* 2:e190. [doi](https://doi.org/10.1371/journal.pgen.0020190)
- Patterson N, et al. (2012). Ancient admixture in human history. *Genetics* 192:1065-1093. [doi](https://doi.org/10.1534/genetics.112.145037)
- Price AL, et al. (2006). Principal components analysis corrects for stratification in [genome-wide association](../terms/gwas.md) studies. *Nature genetics* 38:904-909. [doi](https://doi.org/10.1038/ng1847)
- Tajima F (1989). Statistical method for testing the neutral mutation hypothesis by DNA polymorphism. *Genetics* 123:585-595. [doi](https://doi.org/10.1093/genetics/123.3.585)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 10: Phylogenetics](topic-10-phylogenetics.md) | Next: [Topic 12: Genome-wide association studies](topic-12-genome-wide-association-studies.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
