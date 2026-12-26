# Topic 17: Translation and RNA-binding proteins

**Notebook:** `17a` [R](../../modules/17_translation_and_rna_binding/17a_ribosome_footprints.Rmd), `17b` [R](../../modules/17_translation_and_rna_binding/17b_translation_efficiency.Rmd), `17c` [R](../../modules/17_translation_and_rna_binding/17c_proteins_on_rna.Rmd), step 22 of 32 in the [reading order](../guide/reading-order.md).

## The question

- **17a, [Ribosome profiling](../terms/ribosome-profiling.md): where exactly are the ribosomes?** RNA sequencing tells us which messenger RNAs are there. It does not tell us which ones are being [read](../terms/read.md) into protein. Can we see the ribosomes at work, down to the single letter?
- **17b, Translation efficiency: which genes are read more, and which less?** A cell can make more of a protein in two ways: it makes more messenger RNA, or it reads each messenger RNA more often. How do we tell the two apart, and how do we test it?
- **17c, Proteins on RNA: where do they sit, and what do they read?** Hundreds of proteins bind RNA. They decide how it is cut, joined, moved, read and destroyed. How do we find their places, and how do we know that a place is real? At the end we ask the same for a small chemical mark on RNA, m6A.

## The biology in one picture

![Ribosome and footprint](../../modules/17_translation_and_rna_binding/figures/Lauria2018_fig1.jpg)

**Figure 1. From a [footprint](../terms/footprint.md) to the exact place.** **A:** a ribosome on the RNA. It has three seats for tRNAs. In the **A site** the next tRNA arrives. In the **P site** sits the tRNA that holds the growing protein. The **E site** is the exit. The footprint (grey bar) has 28 letters. The P site begins 12 letters after its first letter. This distance is the **offset**. **C:** how the offset is found. At the start of a gene, all ribosomes wait with their P site on AUG. So the first letters of the reads pile up at one place before AUG (red line), and the last letters at another place behind it (blue line). **B:** the steps of the package riboWaltz.

**What to take from it:** the read itself does not say where the P site is. We learn it once, at the start [codons](../terms/codon.md), and use it everywhere.

*Source: Fig. 1 of Lauria et al. (2018), PLoS Computational Biology 14:e1006169, [10.1371/journal.pcbi.1006169](https://doi.org/10.1371/journal.pcbi.1006169). CC BY.*

## Key equations

### 17a: Ribosome profiling: where exactly are the ribosomes?

**1. The offset.** For reads of length $L$, we count how many begin $x$ letters from the start codon. The offset is the distance with the most reads:

$$o_L = -\arg\max_{x<0}\; n_L(x) \tag{17.1}$$

The P site of a read that begins at position $s$ is then $s + o_L$.

**2. The frame.** Let $p$ be the P site, counted from the A of ATG, beginning with 0. The frame is the rest after dividing by 3: $f = p \bmod 3$. **Example:** $p = 30$ gives 0, the ribosome sits on a codon. $p = 31$ gives 1.

If the reads had nothing to do with translation, each frame would get one third.

**3. A change of the frame.** Let $u_0, u_1, u_2$ be the usual shares of the three frames. In a gene that shifts by one letter at codon $c$, the reads behind $c$ have these shares in another order. For each possible place $c$ we compare the two stories with the logarithm of their likelihoods:

$$G(c) = \sum_{\text{reads behind } c} \ln\frac{u_{(f-1) \bmod 3}}{u_f} \tag{17.2}$$

The place with the highest $G$ wins. **Example:** with $u = (0.64, 0.14, 0.22)$, a read in frame 1 behind $c$ adds $\ln(0.64/0.14) = +1.5$. A read in frame 0 adds $\ln(0.22/0.64) = -1.1$. We also draw frames by chance, to see how large $G$ gets without any shift.

### 17b: Translation efficiency: which genes are read more, and which less?

**1. The efficiency.** A gene has $F$ footprints and $M$ pieces of messenger RNA. The samples have $N_F$ and $N_M$ reads in total. Then

$$TE = \frac{F / N_F}{M / N_M} \tag{17.3}$$

The length of the gene is not needed, because it is the same above and below the line.

**Example (GCN4, second fed sample, step 3):** $F = 117$, $N_F = 2.92$ million, $M = 2075$, $N_M = 3.33$ million. So $TE = 40.1 / 623 = 0.06$. The gene is almost silent.

**2. The change as an interaction.** For the test, all counts of a gene go into one model:

$$\log_2 \mu = \beta_0 + \beta_{\text{donor}} + \beta_{\text{time}}\, t + \beta_{\text{type}}\, r + \beta_{TE}\; t \cdot r \tag{17.4}$$

$\mu$ is the expected count. $t$ is 0 before and 1 after the treatment. $r$ is 0 for messenger RNA and 1 for footprints. Now we look at the change from before to after:

* messenger RNA ($r = 0$): $\beta_{\text{time}}$
* footprints ($r = 1$): $\beta_{\text{time}} + \beta_{TE}$

The difference between the two is $\beta_{TE}$. **It is the change of the efficiency, on the log2 scale.** The term $t \cdot r$ is called the **interaction**. The test asks if it is zero.

**3. The noise of a ratio.** A change of the efficiency is made from four counts. Each one brings its own noise. If there were only counting noise, the standard error of the natural logarithm would be about

$$\sqrt{\tfrac{1}{F_1} + \tfrac{1}{M_1} + \tfrac{1}{F_2} + \tfrac{1}{M_2}} \tag{17.5}$$

**Example (GCN4, first repeat, whole gene, step 3):** $\sqrt{1/61 + 1/750 + 1/110 + 1/460} = 0.17$. This is a factor of $e^{0.17} = 1.19$. The smallest count decides. Real repeats differ more than this, so we need several of them.

### 17c: Proteins on RNA: where do they sit, and what do they read?

**1. More than the input.** A place has $a$ reads in the protein sample and $b$ in the input. The samples have $N_a$ and $N_b$ reads in total. The [enrichment](../terms/enrichment.md) is

$$\log_2 \frac{a / N_a}{b / N_b} \tag{17.6}$$

**Example (place 1 in step 1):** $a = 382$ of 4.26 million, $b = 0$ of 3.82 million. We cannot divide by 0, so we take $b = 1$. Then $(382/4.26) / (1/3.82) = 342$, and $\log_2 342 = 8.4$.

Whether this could be chance is tested with [Fisher's exact test](../terms/hypergeometric-test.md) on the four numbers $a$, $N_a - a$, $b$, $N_b - b$.

**2. More of a word than expected.** Of $n$ [peaks](../terms/peak.md), $x$ contain a word. Of $m$ control places, $y$ contain it. If peaks were nothing special, the $x + y$ places with the word would be spread by chance. The chance of $x$ or more among the peaks is

$$p = \sum_{i \ge x} \frac{\binom{x+y}{i}\binom{n+m-x-y}{n-i}}{\binom{n+m}{n}} \tag{17.7}$$

There are $4^5 = 1024$ [words of](../terms/k-mer.md) five letters. So a [p-value](../terms/p-value.md) of 0.05 means nothing here: about 50 words would reach it by chance. We need values far below $0.05/1024 = 0.00005$.

**3. How special is DRACH?** Take any A, and let all letters be equally common. The chance that the letters around it fit is $\tfrac34 \cdot \tfrac12 \cdot \tfrac14 \cdot \tfrac34 = 0.07$. So 7 % of all A would fit by chance.

## The steps, and where they come from

### 17a: Ribosome profiling: where exactly are the ribosomes?

| step | what happens | source |
|---|---|---|
| 1 the right genome | do the positions fit to our genome file? | our own check |
| 2 length | footprints have about 28 letters | Ingolia *et al.* 2009 |
| 3 offset | from the read to the P site | Lauria *et al.* 2018 |
| 4 frame and codons | the three quality checks | Lauria *et al.* 2018 |
| 5 GCN4 | small reading frames | Ingolia *et al.* 2009 |
| 6 blind search | genes that change the frame | our own code, idea in Ingolia *et al.* 2009 |

### 17b: Translation efficiency: which genes are read more, and which less?

| step | what happens | source |
|---|---|---|
| 1 count | reads in the coding part of each gene | Ingolia *et al.* 2009 |
| 2 efficiency | footprints divided by messenger RNA | Ingolia *et al.* 2009 |
| 3 one known gene | GCN4 | Ingolia *et al.* 2009 |
| 4 test | a model with an interaction | Chothani *et al.* 2019; DESeq2: Love *et al.* 2014 |
| 5 classes | forwarded, exclusive, buffered, intensified | Chothani *et al.* 2019 |
| 6 which method is right | data with known truth | our own simulation |

Another program for the same question is Xtail (Xiao *et al.*, 2016). We do not run it here.

### 17c: Proteins on RNA: where do they sit, and what do they read?

| step | what happens | source |
|---|---|---|
| 1 one good and one false place | reads of the protein against reads of the input | Van Nostrand *et al.* 2016 |
| 2 all peaks | keep at least 8-fold, p < 0.001, in both repeats | ENCODE peak files; Van Nostrand *et al.* 2020 |
| 3 part of the gene | intron, coding part, UTR | Van Nostrand *et al.* 2020 |
| 4 words | which five letters are more common than expected | our own code |
| 5 exact position | around the peak, around the splice site | Van Nostrand *et al.* 2016, 2020 |
| 6 m6A | pattern and distance to the stop codon | Linder *et al.* 2015 |

## Diagnostics

### 17a: Ribosome profiling: where exactly are the ribosomes?

* [ ] The lengths have a peak at 28 to 30 letters.
* [ ] The offset was found for each length.
* [ ] At least half of the P sites are in one frame.
* [ ] Stop codons are almost never in the P site.
* [ ] Few reads lie behind the stop codon.
* [ ] The version of the genome was checked.

### 17b: Translation efficiency: which genes are read more, and which less?

* [ ] Footprints and messenger RNA come from the same cells.
* [ ] Both are counted in the coding part, without the first codons.
* [ ] There are more than two repeats of each kind (exercise 1).
* [ ] The design has the interaction, and the donor or [batch](../terms/batch-effect.md).
* [ ] The classes come from three tests: footprints, messenger RNA, efficiency.
* [ ] A known gene behaves as expected.

### 17c: Proteins on RNA: where do they sit, and what do they read?

* [ ] There is a size-matched input.
* [ ] There are two repeats, and only peaks in both are used.
* [ ] The peaks are filtered by enrichment and by p-value.
* [ ] The known word of the protein comes out of a blind search.
* [ ] The strand was used everywhere.
* [ ] The peaks lie in a part of the gene that fits to the job of the protein.

## What goes wrong

### 17a: Ribosome profiling: where exactly are the ribosomes?

* **To use another version of the genome.** Check with perfect reads that the positions fit.
* **To use one offset for all lengths.** Find it for each length, and look at the picture.
* **To skip the control.** Without the pieces of messenger RNA we would not know that one third is the value for "nothing".
* **To call each peak in front of a gene a uORF.** Look for a start, a stop, and the right frame.
* **To count the peak at the start as normal translation.** Ribosomes are denser at the beginning of genes (Ingolia *et al.*, 2009). For counting, it is safer to leave out the first codons. We do this in 17b.

### 17b: Translation efficiency: which genes are read more, and which less?

* **To compare two lists of significant genes.** Test the difference itself, with the interaction.
* **To forget the donor or the batch.** In these data the donors make about 25 % of the variance (Chothani *et al.*, 2019).
* **To count footprints outside the coding part.** The messenger RNA must be counted in the same part.
* **To read the efficiency as an absolute number.** It only compares genes inside one experiment. Exercise 2 shows what this hides.
* **To believe that more ribosomes always mean more protein.** A slow or stopped ribosome also leaves a footprint.

### 17c: Proteins on RNA: where do they sit, and what do they read?

* **To trust peaks without an input.** Very common RNAs always give peaks (step 1).
* **To forget the strand.** RNA has a direction. Exercise 1 shows the damage.
* **To compare the words with the whole genome.** Take the control from the same kind of sequence.
* **To believe that each frequent word is read by the protein.** Repeats bring their own words.
* **To mix genome versions.** Check with the sequence.
* **To read "bound" as "has an effect".** CLIP shows contact. If the RNA changes without the protein is another experiment.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| Mouse ribosome footprints in transcript coordinates | riboWaltz package | MIT |
| yeast ribosome footprints and mRNA pieces, fed and starved; genome and genes of 2008 | GEO GSE13750, UCSC sacCer2 | open (GEO) |
| counts of footprints and RNA of fibroblasts of 4 donors, with the published results | GitHub SGDDNB/translational_regulation | no licence stated |
| eCLIP peaks of RBFOX2, TARDBP, HNRNPC, U2AF2 and PUM2 | ENCODE | open (ENCODE) |
| m6A sites of HEK293 cells at single letters | GEO GSE63753 | open (GEO) |

## Sources

- Chothani S, et al. (2019). deltaTE: Detection of Translationally Regulated Genes by Integrative Analysis of Ribo-seq and RNA-seq Data. *Current protocols in molecular biology* 129:e108. [doi](https://doi.org/10.1002/cpmb.108)
- Duan Z, et al. (2010). A three-dimensional model of the yeast genome. *Nature* 465:363-367. [doi](https://doi.org/10.1038/nature08973)
- Ingolia NT, Brar GA, Rouskin S, McGeachy AM, Weissman JS (2012). The ribosome profiling strategy for monitoring translation in vivo by deep sequencing of ribosome-protected mRNA fragments. *Nature protocols* 7:1534-1550. [doi](https://doi.org/10.1038/nprot.2012.086)
- Ingolia NT, Ghaemmaghami S, Newman JR, Weissman JS (2009). Genome-wide analysis in vivo of translation with nucleotide resolution using ribosome profiling. *Science (New York, N.Y.)* 324:218-223. [doi](https://doi.org/10.1126/science.1168978)
- Lauria F, et al. (2018). riboWaltz: Optimization of ribosome P-site positioning in ribosome profiling data. *PLoS computational biology* 14:e1006169. [doi](https://doi.org/10.1371/journal.pcbi.1006169)
- Linder B, et al. (2015). Single-nucleotide-resolution mapping of m6A and m6Am throughout the transcriptome. *Nature methods* 12:767-772. [doi](https://doi.org/10.1038/nmeth.3453)
- Love MI, Huber W, Anders S (2014). Moderated estimation of [fold change](../terms/fold-change.md) and  [dispersion](../terms/dispersion.md) for RNA-seq data with DESeq2. *Genome biology* 15:550. [doi](https://doi.org/10.1186/s13059-014-0550-8)
- Van Nostrand EL, et al. (2016). Robust transcriptome-wide discovery of RNA-binding protein binding sites with enhanced CLIP (eCLIP). *Nature methods* 13:508-514. [doi](https://doi.org/10.1038/nmeth.3810)
- Van Nostrand EL, et al. (2020). Principles of RNA processing from analysis of enhanced CLIP maps for 150 RNA binding proteins. *Genome biology* 21:90. [doi](https://doi.org/10.1186/s13059-020-01982-9)
- Xiao Z, Zou Q, Liu Y, Yang X (2016). Genome-wide assessment of differential translations with ribosome profiling data. *Nature communications* 7:11194. [doi](https://doi.org/10.1038/ncomms11194)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 16: Small RNA](topic-16-small-rna.md) | Next: [Topic 19: Single-cell RNA-seq](topic-19-single-cell-rna-seq.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
