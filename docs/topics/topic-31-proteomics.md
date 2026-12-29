# Topic 31: Proteomics

**Notebook:** `31a` [R](../../modules/31_proteomics/31a_spectra_to_peptides.Rmd), `31b` [R](../../modules/31_proteomics/31b_peptides_to_proteins.Rmd), `31c` [R](../../modules/31_proteomics/31c_dia.Rmd), step 33 of 42 in the [reading order](../guide/reading-order.md).

## The question

- **31a, From spectra to [peptides](../terms/peptide.md).** A [mass spectrometer](../terms/mass-spectrometry.md) measures the mass of small pieces of proteins. How do we find out which proteins were in the tube, and how many of our answers are wrong?
- **31b, From peptides to proteins that change.** We have a table with the amount of each peptide in each run. Which proteins changed, and by how much?
- **31c, DIA: break everything, sort it out later.** In parts a and b the machine picked single peptides and missed many. In DIA it breaks all peptides, many at a time. How can a program make sense of such mixed spectra, and what must we check in its report?

## The biology in one picture

![From the sample to the protein](../../modules/31_proteomics/figures/Dupree2020_fig1.jpg)

**Figure 1. The whole experiment.** Top left: proteins are taken from cells, blood or tissue. In the older way (black arrows) they are separated on a gel, and a piece of the gel is cut out. In the common way today (red arrows) all proteins are cut in solution. The peptides go through a column, which separates them by time, and then into the mass spectrometer. It makes two kinds of spectra: MS (all peptides at this moment) and MS/MS (the pieces of one peptide). A program compares them with a database of proteins.

**What to take from it:** we never see a protein. We see peptides and conclude that the protein was there. All steps of this lesson follow the way back, from spectrum to protein.

*Source: Fig. 1 of Dupree et al. (2020), Proteomes 8:14, [10.3390/proteomes8030014](https://doi.org/10.3390/proteomes8030014). CC BY.*

## Key equations

### 31a: From spectra to peptides

**Mass over charge.** A peptide of mass $M$ with $z$ extra protons is seen at

$$\frac{m}{z} = \frac{M + z \cdot 1.00728}{z} \tag{31.1}$$

**Example:** $M = 1000$, two charges: $m/z = 501.007$. Some carbon atoms are heavier by 1.003 (the isotope $^{13}$C). So each peptide gives a row of [peaks](../terms/peak.md) with a distance of $1.003/z$. **If the peaks are 0.5 apart, the charge is 2.**

**Mass of a peptide.** Add the masses of the amino acids and one water (18.011). For GAVK: $57.021 + 71.037 + 99.068 + 128.095 + 18.011 = 373.232$.

**Pieces.** $b_i$ is the sum of the first $i$ amino acids plus a proton. $y_i$ is the sum of the last $i$ plus water plus a proton.

**The error in ppm.** An error of 0.005 at a mass of 1000 is 5 [parts per million](../terms/parts-per-million.md). Orbitrap machines can be that good, so a spectrum is only compared with peptides of nearly the same mass. Step 5 shows what happens if the machine is not well adjusted.

**The score.** Count how many pieces of the candidate are in the spectrum. The *hyperscore* rewards many hits:

$$\log(n_b!) + \log(n_y!) + \log\Big(\sum I_b\Big) + \log\Big(\sum I_y\Big) \tag{31.2}$$

$n_b$ and $n_y$ are the numbers of b and y pieces that were found, $I$ their heights.

**Target and [decoy](../terms/target-and-decoy.md).** Each spectrum gets a best hit, also if its peptide is not in the database. How many hits are wrong? We add **decoys**: peptides that do not exist, here real ones [read](../terms/read.md) backwards. A wrong hit falls on a decoy as often as on a real sequence. So the number of decoys above a limit tells the number of wrong hits among the real ones:

$$\text{FDR} \approx \frac{\text{decoys above the limit} + 1}{\text{targets above the limit}} \tag{31.3}$$

**Example:** above a score of 30 there are 2,000 targets and 19 decoys. The [FDR](../terms/false-discovery-rate.md) is $20/2000 = 1\,\%$. The **q-value** of a hit is the smallest FDR at which it is still accepted.

### 31b: From peptides to proteins that change

**The model for one protein.** Peptide $p$ in run $r$ has the log2 height

$$y_{pr} = \text{run}_r + \text{peptide}_p + \varepsilon_{pr} \tag{31.4}$$

$\text{peptide}_p$ is the layer of the peptide, $\text{run}_r$ is what we want.

**Why not a mean?** **Example:** peptide 1 has the values 10 and 12 in two runs, so it goes up by 2. Peptide 2 has 14 in the first run and is missing in the second. The means are 12 and 12: no change. The model says +2, because it only compares each peptide with itself.

**Three ways to solve the model:**

* **median [polish](../terms/polishing.md):** take away the median of each row, then of each column, and repeat;
* **robust regression:** least squares, but a value far away from the rest gets a small weight;
* **MaxLFQ** (Cox *et al.*, 2014): for each pair of runs $i$, $j$ take the median difference $r_{ij}$ of the peptides seen in both. Then find the values that fit best to all pairs:

$$\min_I \sum_{i<j} (I_j - I_i - r_{ij})^2 \tag{31.5}$$

**The test.** For each protein, a linear model with the amount and the lab:

$$I_r = \text{condition} + \text{lab} + \varepsilon_r \tag{31.6}$$

With few runs the variance of one protein is uncertain. `limma` and `msqrob2` pull it towards the variance of all proteins (module 14).

**What we know.** Condition A has 0.25 and B has 0.74 fmol of each human protein per microlitre. The true log2 change is $\log_2(0.74/0.25) = 1.57$. From A to E it is $\log_2(20/0.25) = 6.32$. For yeast it is 0.

### 31c: DIA: break everything, sort it out later

**A mixed spectrum is a sum.** Peptide $k$ has the [library](../terms/library.md) spectrum $L_k$ (heights of its pieces). If there are the amounts $a_1, a_2, \dots$, the machine sees

$$s = \sum_k a_k L_k + \text{noise} \tag{31.7}$$

We know $s$ and $L$ and look for the amounts, which cannot be negative:

$$\min_{a \ge 0} \Big\| s - \sum_k a_k L_k \Big\|^2 \tag{31.8}$$

**Example:** piece 1 belongs only to peptide A (height 10 for one unit), piece 2 to A (5) and B (8). We see 30 and 47. From piece 1: $a_A = 3$. In piece 2 the part of A is 15, so $a_B = 32/8 = 4$.

**One limit for one run, one for all runs.** At 1 % FDR a run with 34,000 peptides has about 340 wrong ones. The right peptides are the same in each run. The wrong ones are different each time. So in the list of all runs together the wrong ones pile up, and we need a second limit for the whole experiment.

## The steps, and where they come from

### 31a: From spectra to peptides

| step | what happens | source |
|---|---|---|
| 1 look | the run, one spectrum, isotopes and charge | Gatto and Christoforou 2014 ‡ |
| 2 masses | mass of a peptide and of its pieces | |
| 3 digest | cut all proteins in the computer | Dupree *et al.* 2020 |
| 4 search | our own small search engine | Lazear 2023 ‡; Kong *et al.* 2017 |
| 5 full search | Sage, and a correction of the masses | Lazear 2023 ‡ |
| 6 how many are wrong? | FDR with decoys, tested with traps | Elias and Gygi 2007 ‡ |
| 7 better scores | learn from the data | Käll *et al.* 2007 |
| 8 amounts | reporter ions against the planted ratios | Ting *et al.* 2011 |
| 9 proteins | from peptides to proteins | |

### 31b: From peptides to proteins that change

| step | what happens | source |
|---|---|---|
| 1 filter | remove decoys, contaminants and unclear peptides | |
| 2 missing values | how many, and where? | Lazar *et al.* 2016 |
| 3 normalise | make runs comparable | |
| 4 summarise | peptides to proteins, six ways | Cox *et al.* 2014; Sticker *et al.* 2020 |
| 5 test | t test, `limma`, `msqrob2` | Smyth 2004; Ritchie *et al.* 2015; Goeminne *et al.* 2016 ‡ |
| 6 look twice | why does yeast "change"? | |
| 7 fill the gaps? | zero, low values, neighbours | Lazar *et al.* 2016 |
| 8 nothing changed | random labels | |
| 9 all peptides in one model | without a summary first | Goeminne *et al.* 2016 ‡ |

### 31c: DIA: break everything, sort it out later

| step | what happens | source |
|---|---|---|
| 1 a small mixture | unmix three peptides by hand | Ludwig *et al.* 2018 |
| 2 how full is a window? | count peptides that come together | |
| 3 limits | q-values for one run and for all runs | Ludwig *et al.* 2018; Demichev *et al.* 2020 |
| 4 gaps and noise | missing values, repeated runs | |
| 5 proteins | MaxLFQ, by hand and by DIA-NN | Cox *et al.* 2014 |
| 6 which proteins change? | `limma` against the planted amounts | Ritchie *et al.* 2015 |
| 7 the second program | values that are filled in | |
| 8 do they agree? | DIA-NN against Spectronaut | Staes *et al.* 2024 ‡ |

## Diagnostics

### 31a: From spectra to peptides

- [ ] I plotted the mass error against time.
- [ ] Enzyme, [labels](../terms/permutation-test.md) and the block of cysteine are the ones of the experiment.
- [ ] The database has the right species, and common contaminants such as trypsin and keratin.
- [ ] The FDR is given for spectra, peptides and proteins.
- [ ] Each label channel has a signal in most spectra.
- [ ] The versions of the program and of the database are written down.

### 31b: From peptides to proteins that change

- [ ] Decoys and contaminants are removed.
- [ ] I looked at the gaps: how many, and more in weak peptides or in one group?
- [ ] I plotted the runs before and after the [normalisation](../terms/normalisation.md), and looked at the middle of all changes.
- [ ] The summary compares each peptide with itself (MaxLFQ, median polish or robust).
- [ ] [Batch](../terms/batch-effect.md), day or lab are in the model.
- [ ] If values were filled, the method is named, and the result without filling was compared.
- [ ] The number of peptides is given for each protein.

### 31c: DIA: break everything, sort it out later

- [ ] The program, its version, the library and the protein database are written down.
- [ ] Limits: 1 % for peptides and proteins, in the run and over all runs.
- [ ] I know if values were filled in, how many, and in which group.
- [ ] I plotted the number of peptides for each run, and the noise between repeated runs.
- [ ] Important proteins have at least two peptides.
- [ ] Important results were looked at in the raw signal, or found with a second method.

## What goes wrong

### 31a: From spectra to peptides

* **A narrow mass window without a look at the errors.** Here it cost half of the spectra (step 5).
* **Wrong chemistry in the settings** (steps 4 and 8, exercise 3). You get fewer peptides and no error message.
* **Reporting without an FDR.** The best hit of a bad spectrum is still wrong (step 6).
* **Learning and testing on the same spectra** (step 7).
* **Taking the FDR of spectra for the FDR of proteins** (step 9).
* **Believing the size of TMT ratios.** They are too small (step 8).
* **Reading "not found" as "not there".** The machine did not choose every peptide.

### 31b: From peptides to proteins that change

* **Adding up or averaging peptides** (step 4).
* **Filling gaps with zero** (step 7).
* **Forgetting the lab, the day or the batch** (steps 5 and 8).
* **Normalising as if nothing changed, when much changed** (steps 3 and 6). Look at the middle of all changes.
* **Small [p-value](../terms/p-value.md), tiny change.** With many runs everything is significant (step 6).
* **Taking three runs of one sample for three samples.** Here all runs of a condition come from the same tube. This tells how good the machine is, and nothing about how people or animals differ.
* **Trusting proteins with one peptide** (exercise 4).

### 31c: DIA: break everything, sort it out later

* **Using only the q-value of the single run.** Also ask for the limit over all runs (step 3).
* **Taking a full table for a complete measurement** (step 7).
* **Joining two reports by name without a look.** DIA-NN writes `UPS|P04040ups|CATA_HUMAN_UPS`, Spectronaut `P04040ups`. Without our correction in the data step not a single human protein would be "found by both".
* **Calling two programs two confirmations.** They read the same files (step 8).
* **Counting peptides to choose a program.** A program can find more by being less strict. Compare with planted amounts.
* **Trusting a protein with one peptide** (exercise 4).

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| 48 human proteins (UPS1) spiked into yeast in five known amounts, 45 runs in three labs, peptide table of MaxQuant | github statOmics/msqrob2data 6338dcf | CC BY-NC-SA 4.0 |
| Erwinia carotovora with six TMT labels and four spiked proteins in planted ratios, one run of 60 minutes | PRIDE PXD000001 | open, see source |
| UPS2 in yeast in the amounts 2, 4 and 8, nine DIA runs, reports of DIA-NN 2.2.0 and Spectronaut | github statOmics/msqrob2data 6338dcf | CC BY-NC-SA 4.0 |

## Sources

- Cox J, et al. (2014). Accurate proteome-wide [label-free](../terms/label-free-quantification.md) quantification by delayed normalization and maximal peptide ratio extraction, termed MaxLFQ. *Molecular & cellular proteomics : MCP* 13:2513-2526. [doi](https://doi.org/10.1074/mcp.m113.031591)
- Demichev V, Messner CB, Vernardis SI, Lilley KS, Ralser M (2020). DIA-NN: neural networks and interference correction enable deep proteome [coverage](../terms/coverage.md) in high throughput. *Nature methods* 17:41-44. [doi](https://doi.org/10.1038/s41592-019-0638-x)
- Dupree EJ, et al. (2020). A Critical Review of Bottom-Up Proteomics: The Good, the Bad, and the Future of this Field. *Proteomes* 8:14. [doi](https://doi.org/10.3390/proteomes8030014)
- Elias JE, Gygi SP (2007). Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry. *Nature methods* 4:207-214. [doi](https://doi.org/10.1038/nmeth1019)
- Gatto L, Christoforou A (2014). Using R and Bioconductor for proteomics data analysis. *Biochimica et biophysica acta* 1844:42-51. [doi](https://doi.org/10.1016/j.bbapap.2013.04.032)
- Gillet LC, et al. (2012). Targeted data extraction of the MS/MS spectra generated by data-independent acquisition: a new concept for consistent and accurate proteome analysis. *Molecular & cellular proteomics : MCP* 11:O111.016717. [doi](https://doi.org/10.1074/mcp.o111.016717)
- Goeminne LJ, Gevaert K, Clement L (2016). Peptide-level Robust Ridge Regression Improves Estimation, [Sensitivity](../terms/precision-and-recall.md), and Specificity in Data-dependent Quantitative Label-free Shotgun Proteomics. *Molecular & cellular proteomics : MCP* 15:657-668. [doi](https://doi.org/10.1074/mcp.m115.055897)
- Kong AT, Leprevost FV, Avtonomov DM, Mellacheruvu D, Nesvizhskii AI (2017). MSFragger: ultrafast and comprehensive peptide identification in mass spectrometry-based proteomics. *Nature methods* 14:513-520. [doi](https://doi.org/10.1038/nmeth.4256)
- Käll L, Canterbury JD, Weston J, Noble WS, MacCoss MJ (2007). Semi-supervised learning for peptide identification from shotgun proteomics datasets. *Nature methods* 4:923-925. [doi](https://doi.org/10.1038/nmeth1113)
- Lazar C, Gatto L, Ferro M, Bruley C, Burger T (2016). Accounting for the Multiple Natures of Missing Values in Label-Free Quantitative Proteomics Data Sets to Compare [Imputation](../terms/imputation.md) Strategies. *Journal of proteome research* 15:1116-1125. [doi](https://doi.org/10.1021/acs.jproteome.5b00981)
- Lazear MR (2023). Sage: An Open-Source Tool for Fast Proteomics Searching and Quantification at Scale. *Journal of proteome research* 22:3652-3659. [doi](https://doi.org/10.1021/acs.jproteome.3c00486)
- Ludwig C, et al. (2018). Data-independent acquisition-based SWATH-MS for quantitative proteomics: a tutorial. *Molecular systems biology* 14:e8126. [doi](https://doi.org/10.15252/msb.20178126)
- Ritchie ME, et al. (2015). limma powers [differential expression](../terms/differential-expression.md) analyses for RNA-sequencing and microarray studies. *Nucleic acids research* 43:e47. [doi](https://doi.org/10.1093/nar/gkv007)
- Smyth GK (2004). Linear models and empirical bayes methods for assessing differential expression in microarray experiments. *Statistical applications in genetics and molecular biology* 3:Article3. [doi](https://doi.org/10.2202/1544-6115.1027)
- Staes A, et al. (2024). Benefit of In Silico Predicted Spectral Libraries in Data-Independent Acquisition Data Analysis [Workflows](../terms/workflow.md). *Journal of proteome research* 23:2078-2089. [doi](https://doi.org/10.1021/acs.jproteome.4c00048)
- Sticker A, Goeminne L, Martens L, Clement L (2020). Robust Summarization and Inference in Proteome-wide Label-free Quantification. *Molecular & cellular proteomics : MCP* 19:1209-1219. [doi](https://doi.org/10.1074/mcp.ra119.001624)
- Ting L, Rad R, Gygi SP, Haas W (2011). MS3 eliminates ratio distortion in isobaric multiplexed quantitative proteomics. *Nature methods* 8:937-940. [doi](https://doi.org/10.1038/nmeth.1714)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 27: Hi-C and the 3D genome](topic-27-hi-c-and-the-3d-genome.md) | Next: [Topic 48: Affinity proteomics: Olink](topic-48-affinity-proteomics-olink.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
