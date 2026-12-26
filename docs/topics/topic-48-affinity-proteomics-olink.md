# Topic 48: Affinity proteomics: Olink

**Notebook:** `48a` [R](../../modules/48_affinity_proteomics/48a_from_barcode_reads_to_npx.Rmd), `48b` [R](../../modules/48_affinity_proteomics/48b_covid_plasma.Rmd), step 32 of 32 in the [reading order](../guide/reading-order.md).

## The question

- **48a, Olink: from [barcode](../terms/index-hopping-and-barcodes.md) [reads](../terms/read.md) to [NPX](../terms/npx.md).** Olink measures thousands of proteins in one drop of blood plasma. The result is a table with values called NPX. How are these numbers made, and what can go wrong on the way?
- **48b, Plasma proteins in COVID-19: Olink in real patients.** Which proteins in blood plasma differ between people with and without COVID-19, and between severe and less severe cases? And would another method find the same?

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

**Limit of detection (LOD).** From the negative controls (at least 10 wells over all plates):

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

## Sources

- Assarsson E, et al. (2014). Homogenous 96-plex PEA immunoassay exhibiting high [sensitivity](../terms/precision-and-recall.md), specificity, and excellent scalability. *PloS one* 9:e95192. [doi](https://doi.org/10.1371/journal.pone.0095192)
- Eldjarn GH, et al. (2023). Large-scale plasma proteomics comparisons through genetics and disease associations. *Nature* 622:348-358. [doi](https://doi.org/10.1038/s41586-023-06563-x)
- Filbin MR, et al. (2021). Longitudinal proteomic analysis of severe COVID-19 reveals survival-associated [signatures](../terms/mutational-signature.md), tissue-specific cell death, and cell-cell interactions. *Cell reports. Medicine* 2:100287. [doi](https://doi.org/10.1016/j.xcrm.2021.100287)
- Gold L, et al. (2010). Aptamer-based multiplexed proteomic technology for biomarker discovery. *PloS one* 5:e15004. [doi](https://doi.org/10.1371/journal.pone.0015004)
- Lundberg M, Eriksson A, Tran B, Assarsson E, Fredriksson S (2011). Homogeneous antibody-based proximity extension assays provide sensitive and specific detection of low-abundant proteins in human blood. *Nucleic acids research* 39:e102. [doi](https://doi.org/10.1093/nar/gkr424)
- Sun BB, et al. (2023). Plasma proteomic associations with genetics and health in the UK Biobank. *Nature* 622:329-338. [doi](https://doi.org/10.1038/s41586-023-06592-6)
- Wik L, et al. (2021). Proximity Extension Assay in Combination with Next-Generation Sequencing for High-throughput Proteome-wide Analysis. *Molecular & cellular proteomics : MCP* 20:100168. [doi](https://doi.org/10.1016/j.mcpro.2021.100168)

<!-- BEGIN crossref:nav -->
---

Previous: [Topic 31: Proteomics](topic-31-proteomics.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
