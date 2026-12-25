# Topic 27: Hi-C and the 3D genome

**Notebook:** `27a` [Python](../../modules/27_hic_3d_genome/27a_from_reads_to_a_contact_map.ipynb), `27b` [Python](../../modules/27_hic_3d_genome/27b_distance_compartments_domains.ipynb), `27c` [Python](../../modules/27_hic_3d_genome/27c_loops_and_loop_extrusion.ipynb), step 29 of 31 in the [reading order](../guide/reading-order.md).

## The question

- **27a, [Hi-C](../terms/hi-c.md): from [reads](../terms/read.md) to a [contact map](../terms/contact-map.md).** Which parts of the genome touch each other inside the nucleus? How do millions of short reads become a map of these contacts, and which reads must be thrown away?
- **27b, Reading a contact map: distance, compartments and domains.** A contact map is full of patterns: a dark diagonal, a chessboard, small squares. What does each pattern mean, and how do we turn it into numbers?
- **27c, Loops, [CTCF](../terms/ctcf.md), and how the cell makes them.** Some pairs of places meet much more often than their [neighbours](../terms/neighbour-graph.md). How do we find these loops? And which proteins make them?

## The biology in one picture

![Hi-C from the cell to the matrix](../../modules/27_hic_3d_genome/figures/Pal2019_fig1.jpg)

**Figure 1. The way from the nucleus to the matrix.** Top left: folded DNA with the cutting places (red). In the circle, two pieces that lay next to each other. The dotted line is the new join. The two arrows are the two reads: the red one from the one piece, the blue one from the other. Top right: each read is mapped on its own. Bottom, from right to left: the two halves are paired again, bad pairs are removed, and the rest is counted in a matrix.

**What to take from it:** in other methods, the two reads of a pair should lie close together. In Hi-C the interesting pairs are those that do not. So the mapping program must not try to keep the two reads together.

*Source: Fig. 1 of Pal et al. (2019), Biophysical Reviews 11:67, [10.1007/s12551-018-0489-1](https://doi.org/10.1007/s12551-018-0489-1). CC BY.*

## Key equations

### 27a: Hi-C: from reads to a contact map

**The matrix.** The genome is cut into bins of 10,000 bases. $A_{ij}$ is the number of contacts between bin $i$ and bin $j$. Yeast has 12 million bases, so about 1,200 bins and 0.7 million different pairs of bins.

**Balancing.** Some bins are seen more often than others for reasons that have nothing to do with folding: more cutting places, or a sequence that is easier to map. The idea of Imakaev *et al.* (2012): each bin $i$ has its own visibility, and it multiplies all its contacts. We look for one weight $w_i$ per bin such that all rows have the same sum:

$$B_{ij} = w_i\, A_{ij}\, w_j \qquad \text{with} \qquad \sum_j B_{ij} = 1 \text{ for every } i \tag{27.1}$$

**Example with three bins.** $A_{12} = 20$, $A_{13} = 10$, $A_{23} = 5$. If all rows have the sum 1, then all three $B$ must be 0.5. This gives $w_1 = 0.112$, $w_2 = 0.224$, $w_3 = 0.447$. Check: $0.112 \cdot 20 \cdot 0.224 = 0.5$. So the three contacts are equally strong. Bin 1 only was four times easier to see than bin 3.

For many bins there is no direct solution, so it is done in rounds: divide each weight by the sum of its row, and repeat until all sums are equal.

**How many different molecules are in the tube?** If the [library](../terms/library.md) has $L$ different molecules, and we read $N$ of them by chance, we expect $L\,(1 - e^{-N/L})$ different ones. **Example:** $L = 2.39$ million and $N = 0.646$ million give 0.566 million. The rest are copies.

### 27b: Reading a contact map: distance, compartments and domains

**1. Contacts and distance.** $P(s)$ is the mean contact of all pairs of places with the distance $s$. Drawn on two logarithmic axes it is nearly a line, and its slope tells how fast the contacts get rarer. **Example:** with slope $-1$, a ten times longer distance means 10 times fewer contacts. With slope $-1.5$ it means $10^{1.5} = 32$ times fewer.

**2. Observed / expected.** We divide each pixel by the mean of its distance:

$$O_{ij} = \frac{B_{ij}}{P(|i-j|)} \tag{27.2}$$

1 means: as many contacts as usual for this distance. 2 means twice as many.

![Expected contacts](../../modules/27_hic_3d_genome/figures/Open2C2024_fig2.jpg)

**Figure 2. The map and its expected map.** (a) The same data as in this lesson: chromosome 2 and chromosome 17. The bars at the top are the chromosome arms, light and dark. (b) The expected map. Along each line parallel to the diagonal, all values are the same. The arrows show the direction in which the distance grows. (c) The curves P(s), with the colours of the arrows. Orange and blue are inside one arm, green is between the two arms of a chromosome. The dashed line is the mean between two different chromosomes.

**What to take from it:** contacts between the two arms (green) are rarer than contacts inside one arm. So the expected values are calculated for each arm alone.

*Source: Fig. 2 of Open2C et al. (2024), PLoS Computational Biology 20:e1012067, [10.1371/journal.pcbi.1012067](https://doi.org/10.1371/journal.pcbi.1012067). CC BY.*

**3. The chessboard as one row of numbers.** Give each bin a number $e_i$, positive for A and negative for B. The product $e_i e_j$ is positive for A with A and for B with B, and negative for A with B. This is a chessboard. We look for the numbers whose products fit best to the map:

$$O_{ij} - 1 \;\approx\; \lambda\, e_i\, e_j \tag{27.3}$$

The best answer is the **first eigenvector** $e$ of the matrix, and $\lambda$ is its eigenvalue. **Example:** four bins A, B, A, B. Pairs of the same kind have $O - 1 = +0.5$, other pairs $-0.5$. Then $e = (0.5, -0.5, 0.5, -0.5)$ and $\lambda = 2$. Check for the first two bins: $2 \cdot 0.5 \cdot (-0.5) = -0.5$.

**The sign is free.** $(-0.5, 0.5, -0.5, 0.5)$ gives the same products. So the mathematics cannot tell which side is A. We must decide with other knowledge, here with the [GC content](../terms/gc-content.md) of the DNA.

![Eigenvectors](../../modules/27_hic_3d_genome/figures/Open2C2024_fig3.jpg)

**Figure 3. From the map to the compartments.** (a) The map divided by the expected map gives the chessboard (red: more than expected, blue: less). (b) This chessboard is written as a sum of simple chessboards. Each one comes from a single row of numbers, drawn at its edges. The first one already explains the main pattern. (c) The sign: grey is the result of the mathematics. It is turned such that it goes up and down together with the GC content (orange line).

*Source: Fig. 3 of Open2C et al. (2024), PLoS Computational Biology 20:e1012067, [10.1371/journal.pcbi.1012067](https://doi.org/10.1371/journal.pcbi.1012067). CC BY.*

**4. Insulation.** We take the mean contact in a square that lies directly over the bin $i$, between the left and the right neighbours. We divide it by the median of all bins and take $\log_2$. **Example:** the mean in the square is 0.005, and the median of all bins is 0.02. Then the score is $\log_2(0.25) = -2$: four times fewer contacts cross this place than usual.

![Insulation](../../modules/27_hic_3d_genome/figures/Open2C2024_fig5.jpg)

**Figure 4. The insulation score.** (a) A turned map of chromosome 2. The grey square slides along the bottom line. (b) The mean in the square at each place. When it stands between two domains, it is nearly empty, and the curve has a low point. Orange: strong borders. Blue: weak ones that are removed. The grey arrow shows the strength of a border: the way up from the low point to the highest point beside it.

*Source: Fig. 5 of Open2C et al. (2024), PLoS Computational Biology 20:e1012067, [10.1371/journal.pcbi.1012067](https://doi.org/10.1371/journal.pcbi.1012067). CC BY.*

### 27c: Loops, CTCF, and how the cell makes them

**1. The local [background](../terms/background.md).** A loop is a pixel that is brighter than its **neighbours**. It is not enough to be brighter than usual for its distance, because all pixels inside a domain are. So for each pixel we take a shape $K$ of neighbouring pixels, and ask how much brighter this neighbourhood is than expected:

$$E^{*}_{ij} \;=\; E_{ij} \cdot \frac{\sum_{K} B}{\sum_{K} E} \tag{27.4}$$

$B$ are the balanced contacts and $E$ the expected ones. At the end, $E^{*}$ is divided by the two weights of the bins, so that we get a number of contacts and can compare it with the raw count.

![Dots and their neighbourhoods](../../modules/27_hic_3d_genome/figures/Open2C2024_fig6.jpg)

**Figure 3. Loops and the four shapes.** (a) A turned map of chromosome 17. The squares mark the loops that were found. (b) Four times the same loop in the middle. The grey pixels are the neighbours that are used: a ring around it (the donut), above and below, left and right, and the corner towards the diagonal.

**What to take from it:** each shape removes another kind of mistake. A pixel on a dark stripe is brighter than the donut, but not brighter than the other pixels of the stripe. A pixel at the corner of a domain is brighter than the donut, but not brighter than the inside of the domain. Only a real dot is brighter than all four.

*Source: Fig. 6 of Open2C et al. (2024), PLoS Computational Biology 20:e1012067, [10.1371/journal.pcbi.1012067](https://doi.org/10.1371/journal.pcbi.1012067). CC BY.*

**2. The test.** Counts follow a [Poisson](../terms/poisson-distribution.md) distribution. **Example:** the background is 10 contacts, and we see 22. The chance of 22 or more is 0.0007. This looks small. But with 885,000 pixels, chance alone gives about 600 pixels like this one. So we must correct for the number of tests.

Bright and pale pixels are tested in separate groups, by the size of their background. Each group has its own limit such that at most 10 % of the pixels above it are false ([FDR](../terms/false-discovery-rate.md)). Between two groups the background grows by the factor $2^{1/3}$, as in cooltools.

**3. The size of a loop.** A ring that pulls on both sides with the speed $v$ and stays for the time $\tau$ makes a loop of the size $2 v \tau$, if nothing stops it. This is called processivity. **Example** from our simulation in step 8: one unit (3 kb) per step on each side, for 33 steps, gives $2 \cdot 3 \cdot 33 = 198$ kb.

## The steps, and where they come from

### 27a: Hi-C: from reads to a contact map

| step | what happens | source |
|---|---|---|
| 1 look at the reads | the join leaves its own word | Lieberman-Aiden *et al.* 2009 |
| 2 map | each read on its own | Open2C *et al.* 2024 (pairtools) |
| 3 find the contacts | from alignments to pairs | Open2C *et al.* 2024 (pairtools) |
| 4 remove copies | one molecule counts once | Open2C *et al.* 2024 (pairtools) |
| 5 remove false contacts | pieces that were never joined | Lajoie *et al.* 2015 |
| 6 count | the matrix | Abdennur and Mirny 2020 (cooler) |
| 7 balance | every place gets the same chance | Imakaev *et al.* 2012 |
| 8 centromeres and rDNA | the known shape of the nucleus | Duan *et al.* 2010 |
| 9 mating types | chromosome III | Belton *et al.* 2015 |

![The steps of pairtools](../../modules/27_hic_3d_genome/figures/Open2C2024pairtools_fig1.jpg)

**Figure 3. The files on the way.** (a) From left to right: reads, [alignments](../terms/alignment.md), contact pairs, the map. In the third box, each line is one contact: two places and two directions. The last column is the type, for example `UU` if both sides are unique, `NN` if nothing fits. (b) The three steps in the middle: find the pairs (parse), sort them, remove copies (dedup). The bracket marks two orange pairs at the same place. Only one is kept.

*Source: Fig. 1 of Open2C et al. (2024), PLoS Computational Biology 20:e1012164, [10.1371/journal.pcbi.1012164](https://doi.org/10.1371/journal.pcbi.1012164). CC BY.*

### 27b: Reading a contact map: distance, compartments and domains

| step | what happens | source |
|---|---|---|
| 1 look | four levels of zoom | Krietenstein *et al.* 2020 |
| 2 distance | the curve P(s) and the expected map | Lieberman-Aiden *et al.* 2009; Open2C *et al.* 2024 |
| 3 compartments | eigenvector of observed / expected | Lieberman-Aiden *et al.* 2009; Imakaev *et al.* 2012 |
| 4 what are A and B? | compare with marks on the chromatin | ENCODE |
| 5 strength | the saddle plot | Open2C *et al.* 2024 |
| 6 insulation | a square that slides along the diagonal | Open2C *et al.* 2024 |
| 7 borders | low points, and CTCF | Dixon *et al.* 2012; Open2C *et al.* 2024 |

### 27c: Loops, CTCF, and how the cell makes them

| step | what happens | source |
|---|---|---|
| 1 neighbourhoods | four kinds of background | Rao *et al.* 2014 |
| 2 test each pixel | Poisson test in groups | Rao *et al.* 2014 |
| 3 from pixels to loops | group, then filter | Rao *et al.* 2014; Open2C *et al.* 2024 |
| 4 all loops | both chromosomes | Open2C *et al.* 2024 |
| 5 CTCF and its direction | the rule | Rao *et al.* 2014 |
| 6 and 7 without cohesin, without CTCF | loops, domains, compartments | Hsieh *et al.* 2022 |
| 8 the model | rings on a computer | Fudenberg *et al.* 2016 |

## Diagnostics

### 27a: Hi-C: from reads to a contact map

* [ ] The share of mapped reads is reported, and the lost reads were looked at.
* [ ] Copies were removed, and their share is known.
* [ ] The four directions are equal from some distance on, and this distance is known.
* [ ] The share of contacts between chromosomes is reported without the very short pairs.
* [ ] The bins are not smaller than the data allow.
* [ ] Balanced and raw matrix are both stored.

### 27b: Reading a contact map: distance, compartments and domains

* [ ] The map is balanced, and the first two diagonals are left out.
* [ ] The curve P(s) and its slope are drawn before any other step.
* [ ] The expected values are calculated for each arm.
* [ ] The sign of E1 is set with a second source, and the correlation is written down.
* [ ] Second and third eigenvectors were looked at.
* [ ] The size of the insulation square is reported with the number of borders.

### 27c: Loops, CTCF, and how the cell makes them

* [ ] The bins are small enough for loops (10 kb or less), and the map has enough contacts for them.
* [ ] The expected values were calculated with the same map and the same regions.
* [ ] The number of loops is given together with the number of contacts.
* [ ] CTCF at the ends was compared with shifted loops.
* [ ] Samples are compared by the mean around the same places.

## What goes wrong

### 27a: Hi-C: from reads to a contact map

* **To trust "76 % inside a chromosome".** Most of these pairs were never joined. Count only distances over 1,000 bases.
* **To let the program pair the reads.** Without `-SP`, the mapping program prefers places close to each other. This is the opposite of what we want.
* **To balance a map with too few contacts.** Bins with a few contacts get very large weights. Then the noise is multiplied.
* **To compare raw counts between samples.** MATa has 2.5 times more contacts here. Compare balanced maps, and compare the change with other places (step 9).
* **To read a missing contact as a barrier.** The gap may simply be longer in the cell than in the genome file (step 8).

### 27b: Reading a contact map: distance, compartments and domains

* **To trust the sign of E1.** It is free. Always set it with the GC content or with the genes, and for each arm alone.
* **To take the first vector without looking.** If both arms are taken together, one of the first vectors can show the two arms (exercise 1). Lieberman-Aiden *et al.* (2009) had to take the second one for chromosomes 4 and 5.
* **To speak of "the" number of domains.** It depends on the size of the square (exercise 2), on the bins, and on the depth of the data.
* **To divide by one expected value for the whole genome.** Contacts between arms are rarer. Use one curve for each arm.
* **To compare compartments with bins of 10 kb.** They are a pattern of long distances, where contacts are rare. Take 100 kb, unless you have very many contacts.

### 27c: Loops, CTCF, and how the cell makes them

* **To call every dark pixel a loop.** Without the four neighbourhoods, the corners of domains and the stripes would be loops too.
* **To compare the number of loops between samples with different depth.** More contacts give more loops. Here it goes in the other direction, so the result is safe. In other cases, take the same number of contacts from each sample, or measure the mean around given places as in step 6.
* **To take all CTCF places in a wide region.** Then you find CTCF at every end, but the direction means nothing (exercise 1).
* **To think that a loop is always closed.** The map is a mean over many cells.
* **To think that a loop proves an effect on a gene.** Three hours without cohesin or CTCF change only few genes (Hsieh *et al.*, 2022).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Micro-C contact map of human fibroblasts, chr2 and chr17 | OSF 3h9js (cooltools examples) | open, see source |
| Hi-C reads of baker's yeast, mating types alpha (one run) and a (first 1.84 million pairs) | GSE73890, SRR2601842 and SRR2601851 | open, see source |
| Micro-C maps of mouse stem cells: untreated, without RAD21, without CTCF | OSF u75pd, 5xaut, xwy9j | open, see source |
| Genome of baker's yeast and the places of its centromeres | UCSC sacCer3 (SGD) | open, see source |

## Sources

- Abdennur N, Mirny LA (2020). Cooler: scalable storage for Hi-C data and other genomically labeled arrays. *Bioinformatics (Oxford, England)* 36:311-316. [doi](https://doi.org/10.1093/bioinformatics/btz540)
- Barrington C, Finn R, Hadjur S (2017). Cohesin biology meets the loop extrusion model. *Chromosome research : an international journal on the molecular, supramolecular and evolutionary aspects of chromosome biology* 25:51-60. [doi](https://doi.org/10.1007/s10577-017-9550-3)
- Belton JM, et al. (2012). Hi-C: a comprehensive technique to capture the conformation of genomes. *Methods (San Diego, Calif.)* 58:268-276. [doi](https://doi.org/10.1016/j.ymeth.2012.05.001)
- Belton JM, et al. (2015). The Conformation of Yeast Chromosome III Is Mating Type Dependent and Controlled by the Recombination [Enhancer](../terms/enhancer.md). *Cell reports* 13:1855-1867. [doi](https://doi.org/10.1016/j.celrep.2015.10.063)
- Dixon JR, et al. (2012). Topological domains in mammalian genomes identified by analysis of [chromatin](../terms/chromatin.md) interactions. *Nature* 485:376-380. [doi](https://doi.org/10.1038/nature11082)
- Duan Z, et al. (2010). A three-dimensional model of the yeast genome. *Nature* 465:363-367. [doi](https://doi.org/10.1038/nature08973)
- Fudenberg G, et al. (2016). Formation of Chromosomal Domains by Loop Extrusion. *Cell reports* 15:2038-2049. [doi](https://doi.org/10.1016/j.celrep.2016.04.085)
- Hansen AS (2020). CTCF as a boundary factor for cohesin-mediated loop extrusion: evidence for a multi-step mechanism. *Nucleus (Austin, Tex.)* 11:132-148. [doi](https://doi.org/10.1080/19491034.2020.1782024)
- Hsieh TS, et al. (2022). Enhancer-promoter interactions and transcription are largely maintained upon acute loss of CTCF, cohesin, WAPL or YY1. *Nature genetics* 54:1919-1932. [doi](https://doi.org/10.1038/s41588-022-01223-8)
- Imakaev M, et al. (2012). Iterative correction of Hi-C data reveals hallmarks of chromosome organization. *Nature methods* 9:999-1003. [doi](https://doi.org/10.1038/nmeth.2148)
- Krietenstein N, et al. (2020). Ultrastructural Details of Mammalian Chromosome Architecture. *Molecular cell* 78:554-565.e7. [doi](https://doi.org/10.1016/j.molcel.2020.03.003)
- Lajoie BR, Dekker J, Kaplan N (2015). The Hitchhiker's guide to Hi-C analysis: practical guidelines. *Methods (San Diego, Calif.)* 72:65-75. [doi](https://doi.org/10.1016/j.ymeth.2014.10.031)
- Lazar-Stefanita L, et al. (2017). Cohesins and condensins orchestrate the 4D dynamics of yeast chromosomes during the cell cycle. *The EMBO journal* 36:2684-2697. [doi](https://doi.org/10.15252/embj.201797342)
- Lieberman-Aiden E, et al. (2009). Comprehensive mapping of long-range interactions reveals folding principles of the human genome. *Science (New York, N.Y.)* 326:289-293. [doi](https://doi.org/10.1126/science.1181369)
- Open2C, et al. (2024). Cooltools: Enabling high-resolution Hi-C analysis in Python. *PLoS computational biology* 20:e1012067. [doi](https://doi.org/10.1371/journal.pcbi.1012067)
- Open2C, et al. (2024). Pairtools: From sequencing data to chromosome contacts. *PLoS computational biology* 20:e1012164. [doi](https://doi.org/10.1371/journal.pcbi.1012164)
- Pal K, Forcato M, Ferrari F (2019). Hi-C analysis: from data generation to integration. *Biophysical reviews* 11:67-78. [doi](https://doi.org/10.1007/s12551-018-0489-1)
- Rao SS, et al. (2014). A 3D map of the human genome at kilobase resolution reveals principles of chromatin looping. *Cell* 159:1665-1680. [doi](https://doi.org/10.1016/j.cell.2014.11.021)
- Rao SSP, et al. (2017). Cohesin Loss Eliminates All Loop Domains. *Cell* 171:305-320.e24. [doi](https://doi.org/10.1016/j.cell.2017.09.026)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 26: DNA methylation](topic-26-dna-methylation.md) | Next: [Topic 31: Proteomics](topic-31-proteomics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
