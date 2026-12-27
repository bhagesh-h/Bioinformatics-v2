# Topic 48: Affinity proteomics: Olink

**Notebook:** `48a` [R](../../modules/48_affinity_proteomics/48a_from_barcode_reads_to_npx.Rmd), `48b` [R](../../modules/48_affinity_proteomics/48b_covid_plasma.Rmd), `48c` [R](../../modules/48_affinity_proteomics/48c_aging_clocks_from_plasma.Rmd), step 33 of 37 in the [reading order](../guide/reading-order.md).

## The question

- **48a, Olink: from [barcode](../terms/index-hopping-and-barcodes.md) [reads](../terms/read.md) to [NPX](../terms/npx.md).** Olink measures thousands of proteins in one drop of blood plasma. The result is a table with values called NPX. How are these numbers made, and what can go wrong on the way?
- **48b, Plasma proteins in COVID-19: Olink in real patients.** Which proteins in blood plasma differ between people with and without COVID-19, and between severe and less severe cases? And would another method find the same?
- **48c, Aging [clocks](../terms/epigenetic-clock.md) from plasma proteins.** Can the proteins in a drop of blood plasma tell how old a person is? And if two clocks disagree, how do we find out which one to believe?

## The biology in one picture

![The proximity extension assay](../../modules/48_affinity_proteomics/figures/Lundberg2011_fig1.jpg)

**Figure 1. One protein, two antibodies.** From left to right: two antibodies with DNA tails; both bind the same protein (black ball) and the tails pair; the polymerase fills in the missing part (dashed line); the finished DNA; the DNA is counted, here with a qPCR machine.

**What to take from it:** the protein itself is never counted. The new DNA is counted. It can only be made if two different antibodies are close to each other.

*Source: Figure 1 of Lundberg et al. (2011), Nucleic Acids Research 39:e102, [10.1093/nar/gkr424](https://doi.org/10.1093/nar/gkr424). CC BY-NC.*

## Key equations

### 48a: Olink: from barcode reads to NPX

**NPX** means Normalized Protein eXpression. For protein $i$ in sample $j$:

$$\mathrm{ExtNPX}_{ij} = \log_2 \frac{\mathrm{count}_{ij}}{\mathrm{count\ of\ the\ extension\ control}_j}, \qquad \mathrm{NPX}_{ij} = \mathrm{ExtNPX}_{ij} - \mathrm{median}_{\,\mathrm{plate\ controls}}(\mathrm{ExtNPX}_i) \tag{48.1}$$

**Example** (IL6 in the first well of our plate 1, see step 3): 2,052 reads for IL6 and 872 for the extension control. $\log_2(2052 / 872) = 1.23$. The three plate controls have 1.08, 0.97 and 1.04, so the median is 1.04. NPX $= 1.23 - 1.04 = 0.19$. The sample has $2^{0.19} = 1.14$ times as much IL6 as the pool of plasma.

**One step of NPX is a factor of two.** NPX 3 against NPX 1 is a factor of $2^{2} = 4$.

**Intensity [normalisation](../terms/normalisation.md)** is an extra step for several plates. It sets the median of each protein to the same value on each plate:

$$\mathrm{NPX}^{\mathrm{int}}_{ij} = \mathrm{NPX}_{ij} - \mathrm{median}_{\mathrm{plate}}(\mathrm{NPX}_i) + \mathrm{median}_{\mathrm{all}}(\mathrm{NPX}_i) \tag{48.2}$$

**[Limit of detection](../terms/limit-of-detection.md) (LOD).** From the negative controls (at least 10 wells over all plates):

$$\mathrm{LOD}_i = \mathrm{median}(\mathrm{NPX}_i) + \max(0.2,\; 3 \cdot \mathrm{SD}(\mathrm{NPX}_i)) \tag{48.3}$$

If no negative control has more than 150 reads, a count is used as limit: 150, or two times the largest count of the negative controls, whichever is larger. **Example:** the largest count is 10. $\max(150, 20) = 150$ reads.

**Coefficient of variation (CV).** NPX is a logarithm, so we calculate back. With $s$ as the SD of repeated NPX values:

$$\mathrm{CV} = \sqrt{e^{(s \ln 2)^2} - 1} \tag{48.4}$$

**Example:** $s = 0.12$ gives $\sqrt{e^{0.0069} - 1} = 0.083$, or 8.3 %.

**Bridge samples.** The same samples are measured in run 1 and in run 2. For each protein:

$$\mathrm{shift}_i = \mathrm{median}_{\,\mathrm{bridge}\ j}(\mathrm{NPX}^{(1)}_{ij} - \mathrm{NPX}^{(2)}_{ij}) \tag{48.5}$$

We add this shift to all values of run 2.

### 48b: Plasma proteins in COVID-19: Olink in real patients

**t test.** The difference of two means, divided by its standard error:

$$t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{s_1^2/n_1 + s_2^2/n_2}} \tag{48.6}$$

NPX is a log2 value, so a difference of 2.42 is a factor of $2^{2.42} = 5.4$.

**Linear model.** The value of person $j$ is a sum of parts:

$$\mathrm{NPX}_j = \beta_0 + \beta_1 \cdot \mathrm{COVID}_j + \beta_2 \cdot \mathrm{age}_j + \beta_3 \cdot \mathrm{heart\ disease}_j + \dots + \varepsilon_j \tag{48.7}$$

$\beta_1$ is the difference between two people who are the same in everything else.

**Mixed model.** For several samples of one person, we add a part $u_j$ that belongs to the person:

$$\mathrm{NPX}_{jt} = \text{severity} + \text{day} + \text{severity} \times \text{day} + \text{age and illnesses} + u_j + \varepsilon_{jt}, \qquad u_j \sim N(0, \sigma_u^2) \tag{48.8}$$

The share $\sigma_u^2 / (\sigma_u^2 + \sigma^2)$ says how similar two samples of one person are. **Example:** for KRT19 it is $1.13 / (1.13 + 0.76) = 0.60$. Three samples of one person are then worth only $3 / (1 + 2 \cdot 0.60) = 1.4$ independent samples. A simple model counts them as 3.

**The interaction** severity × day asks: is the difference between the groups larger on some days than on others?

**[Many tests](../terms/multiple-testing.md).** 1,429 proteins are tested, so all [p-values](../terms/p-value.md) are corrected ([Benjamini-Hochberg](../terms/benjamini-hochberg.md), module 14).

### 48c: Aging clocks from plasma proteins

**NPX.** The Olink read-out is a count of DNA pieces. It is turned into NPX, a value on a log2 scale, by dividing by an extension control and subtracting the median of the plate controls. Lesson 48a builds one by hand. NPX is relative: you may compare one protein between samples, never two proteins with each other.

**The clock.** For person $i$,

$$\text{age}_i = \beta_0 + \sum_{p} \beta_p \, x_{ip} \tag{48.9}$$

where $x_{ip}$ is the NPX of protein $p$ and $\beta_p$ its weight. The weights come from [elastic net](../terms/elastic-net.md) regression, the same method as in lesson 26e:

$$\hat{\beta} = \arg\min_\beta \left\{ \frac{1}{2n}\sum_i \left(\text{age}_i - \beta_0 - \sum_p \beta_p x_{ip}\right)^2 + \lambda \left[ \alpha \sum_p |\beta_p| + \frac{1-\alpha}{2} \sum_p \beta_p^2 \right] \right\} \tag{48.10}$$

The penalty $\lambda$ pushes most weights to zero. Of 2,916 proteins offered, 2,315 keep a weight that is not zero. The intercept, 57.12 years, is close to the mean age of the training group.

**The second-generation model** is fitted with Cox regression instead, on the time to death. Its output is a relative [log hazard](../terms/hazard-ratio.md), not a number of years. The authors publish a straight line to turn one into the other, fitted in their own data.

**[Age acceleration](../terms/age-acceleration.md)** is what is left when the predicted age is regressed on the real age. We cannot measure it here, because the exact ages of these people are not public. We measure the difference between the two groups instead.

![Proteomic aging clock performance across cohorts](../../modules/48_affinity_proteomics/figures/Argentieri2024_fig2.jpg)

**Figure 3. A clock is only tested where the training data reached.** Panel a gives the ages of the three groups used, the UK Biobank, the China Kadoorie Biobank and FinnGen. Panel b gives the ages at death. Panel c counts the people with each disease. Panels d to f show the age the clock gives against the real age in each group, with the correlation and the mean absolute error. Panels g to i show the difference between predicted and real age, by sex, by ethnic group and by region.

**What to take from it:** in d the points cover 40 to 70 years, because that is who the UK Biobank recruited. The error grows from 2.85 years at home to 4.12 years in FinnGen. Nothing in this figure says what the clock does in a person of twenty.

*Source: Fig. 2 of Argentieri et al. (2024), Nature Medicine 30:2450, [10.1038/s41591-024-03164-7](https://doi.org/10.1038/s41591-024-03164-7). CC BY.*

## The steps, and where they come from

### 48a: Olink: from barcode reads to NPX

| step | what happens | source |
|---|---|---|
| 1 plant | barcodes, plates and known amounts | Wik *et al.* 2021 |
| 2 count | FASTQ to a table of counts | Wik *et al.* 2021 |
| 3 NPX | extension control, log2, plate control | Wik *et al.* 2021 |
| 4 check each well | internal controls, number of reads | Wik *et al.* 2021 |
| 5 limit of detection | what is only background? | `olink_lod` in OlinkAnalyze |
| 6 repeat | the coefficient of variation | Wik *et al.* 2021 |
| 7 plan the plates | cases and controls on each plate | Wik *et al.* 2021; `olink_plate_randomizer` |
| 8 read and check | a file from Olink, outliers | OlinkAnalyze |
| 9 join two runs | bridge samples | `olink_normalization` in OlinkAnalyze |

**Olink's own programs.** In a real project you do not do steps 2 to 4 yourself. The program **NPX Map** (with windows, or for the command line) reads the [FASTQ](../terms/fasta-and-fastq.md) files of the sequencer and writes a table with counts and NPX. **NPX Signature** does the same for the qPCR machine. Both are on [olink.com/software/download](https://olink.com/software/download), and the page says that you need a licence. So this lesson does not use them. Their output table is what `read_npx()` of the free package `OlinkAnalyze` reads. Here you see what happens inside.

### 48b: Plasma proteins in COVID-19: Olink in real patients

| step | what happens | source |
|---|---|---|
| 1 read and look | table, missing people, values under the limit | OlinkAnalyze |
| 2 one protein, two groups | t test by hand and with `olink_ttest` | OlinkAnalyze |
| 3 age and other illnesses | linear model | Filbin *et al.* 2021 |
| 4 the same person again | why a mixed model is needed | |
| 5 severity and time | `olink_lmer`, compared with the paper | Filbin *et al.* 2021 |
| 6 day by day | `olink_lmer_posthoc`, who is missing | Filbin *et al.* 2021 |
| 7 the second method | correlation with SomaScan | Eldjarn *et al.* 2023 |
| 8 does it confirm? | the same test in both methods | |

### 48c: Aging clocks from plasma proteins

| step | what happens | source |
|---|---|---|
| 1 read and look | 94 samples, 8 panels, 2,943 assays | OlinkAnalyze |
| 2 who is in the file | samples, people, repeats, controls | Kirsher *et al.* 2025 |
| 3 quality control | warnings, the limit of detection | Wik *et al.* 2021 |
| 4 one value per protein | six proteins are measured four times | this lesson |
| 5 the weights | 2,916 proteins, 2,315 weights that are not zero | Goeminne *et al.* 2025 |
| 6 coverage | which model proteins this panel carries | this lesson |
| 7 run the clock | predicted age, and the split it finds | Goeminne *et al.* 2025, example script |
| 8 the optional rescaling | our spread replaced by the training spread | the same script |
| 9 five folds | the same model fitted five times | Goeminne *et al.* 2025 |
| 10 the same person again | three people, three samples each | this lesson |
| 11 warnings | what happens if we repair them | this lesson |
| 12 losing proteins | how far the clock bends | this lesson |
| 13 organ by organ | 20 organ models on the same people | Goeminne *et al.* 2025 |
| 14 a second clock | the mortality model, and a smaller model | Goeminne *et al.* 2025 |

## Diagnostics

### 48a: Olink: from barcode reads to NPX

* [ ] The samples were spread over the plates by chance, and I looked at the plan.
* [ ] All samples of one person are on the same plate.
* [ ] I know which normalisation was used (column `Normalization`).
* [ ] The internal controls were checked for each well.
* [ ] The share of values under the limit is reported for each protein.
* [ ] The CV within and between plates is reported.
* [ ] Runs were joined with 8 or more bridge samples.
* [ ] The versions of OlinkAnalyze and of the Olink software are written down.

### 48b: Plasma proteins in COVID-19: Olink in real patients

* [ ] There is a table with people per group and day, and I know why samples are missing.
* [ ] Age, sex and the important illnesses are in the model.
* [ ] Repeated samples are handled with a mixed model.
* [ ] The number of proteins is given without doubles.
* [ ] Values under the limit of detection are reported for the proteins that I name.
* [ ] The normalisation is written down (plate control or intensity).
* [ ] Important proteins were confirmed with a second method.

## What goes wrong

### 48a: Olink: from barcode reads to NPX

* **Comparing two proteins by their NPX** (step 3).
* **Healthy and ill people on different plates** (step 7).
* **Intensity normalisation without spreading the samples by chance** (step 7).
* **Joining two runs without bridge samples.** The illness and the run cannot be separated afterwards.
* **Deleting values under the limit without a word** (step 5).
* **Deleting each sample with a warning without looking** (step 4).

### 48b: Plasma proteins in COVID-19: Olink in real patients

* **Forgetting that samples belong to people** (step 4).
* **A control group with other illnesses** (step 3).
* **Reading a time line as if the same people were there on each day** (step 6).
* **Counting a protein more than once**, because it is in several panels (step 6).
* **Trusting the name of the assay** (step 7).
* **Comparing results of two methods without asking how each was normalised** (step 8).
* **Calling a marker a cause.** KRT19 shows that cells die, it does not kill them.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| Plasma of 306 patients with COVID-19 and 78 others on days 0, 3 and 7, measured with Olink Explore 1536 and SomaScan | Mendeley Data nf853r8xsj | CC BY 4.0 |
| Plasma of 78 people, 40 aged 55 to 65 and 38 aged 18 to 22, on Olink Explore 3072: 88 samples of people, 6 control samples, 2,943 assays | PRIDE PAD000022 | CC0 |
| The weights of the plasma aging models, 24 models in two generations, the five folds of the conventional model, and the spread of each protein in the training data | github ludgergoeminne/organAging 5147b03 | academic and non-commercial |

## Sources

- Argentieri MA, et al. (2024). Proteomic aging clock predicts mortality and risk of common age-related diseases in diverse populations. *Nature medicine* 30:2450-2460. [doi](https://doi.org/10.1038/s41591-024-03164-7)
- Assarsson E, et al. (2014). Homogenous 96-plex PEA immunoassay exhibiting high [sensitivity](../terms/precision-and-recall.md), specificity, and excellent scalability. *PloS one* 9:e95192. [doi](https://doi.org/10.1371/journal.pone.0095192)
- Eldjarn GH, et al. (2023). Large-scale plasma proteomics comparisons through genetics and disease associations. *Nature* 622:348-358. [doi](https://doi.org/10.1038/s41586-023-06563-x)
- Filbin MR, et al. (2021). Longitudinal proteomic analysis of severe COVID-19 reveals survival-associated [signatures](../terms/mutational-signature.md), tissue-specific cell death, and cell-cell interactions. *Cell reports. Medicine* 2:100287. [doi](https://doi.org/10.1016/j.xcrm.2021.100287)
- Goeminne LJE, et al. (2025). Plasma protein-based organ-specific aging and mortality models unveil diseases as accelerated aging of organismal systems. *Cell metabolism* 37:205-222.e6. [doi](https://doi.org/10.1016/j.cmet.2024.10.005)
- Gold L, et al. (2010). Aptamer-based multiplexed proteomic technology for biomarker discovery. *PloS one* 5:e15004. [doi](https://doi.org/10.1371/journal.pone.0015004)
- Horvath S (2013). DNA [methylation](../terms/methylation.md) age of human tissues and [cell types](../terms/cell-type-annotation.md). *Genome biology* 14:R115. [doi](https://doi.org/10.1186/gb-2013-14-10-r115)
- Kirsher DY, et al. (2025). Current landscape of plasma proteomics from technical innovations to biological insights and biomarker discovery. *Communications chemistry* 8:279. [doi](https://doi.org/10.1038/s42004-025-01665-1)
- Kuo CL, et al. (2024). Proteomic aging clock (PAC) predicts age-related outcomes in middle-aged and older adults. *Aging cell* 23:e14195. [doi](https://doi.org/10.1111/acel.14195)
- Lehallier B, et al. (2019). Undulating changes in human plasma proteome profiles across the lifespan. *Nature medicine* 25:1843-1850. [doi](https://doi.org/10.1038/s41591-019-0673-2)
- Levine ME, et al. (2018). An epigenetic biomarker of aging for lifespan and healthspan. *Aging* 10:573-591. [doi](https://doi.org/10.18632/aging.101414)
- Lundberg M, Eriksson A, Tran B, Assarsson E, Fredriksson S (2011). Homogeneous antibody-based [proximity extension](../terms/proximity-extension-assay.md) assays provide sensitive and specific detection of low-abundant proteins in human blood. *Nucleic acids research* 39:e102. [doi](https://doi.org/10.1093/nar/gkr424)
- Oh HS, et al. (2023). Organ aging signatures in the plasma proteome track health and disease. *Nature* 624:164-172. [doi](https://doi.org/10.1038/s41586-023-06802-1)
- Sun BB, et al. (2023). Plasma proteomic associations with genetics and health in the UK Biobank. *Nature* 622:329-338. [doi](https://doi.org/10.1038/s41586-023-06592-6)
- Wik L, et al. (2021). Proximity Extension Assay in Combination with Next-Generation Sequencing for High-throughput Proteome-wide Analysis. *Molecular & cellular proteomics : MCP* 20:100168. [doi](https://doi.org/10.1016/j.mcpro.2021.100168)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 31: Proteomics](topic-31-proteomics.md) | Next: [Topic 32: Metabolomics](topic-32-metabolomics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
