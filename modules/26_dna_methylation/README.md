# Topic 26: DNA methylation

**Status: 5 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-26-dna-methylation.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **26a** DNA methylation: from bisulfite reads to methylation calls | Some C's in our DNA carry a small chemical mark, a methyl group. A sequencer cannot see it. How do we make it visible, how do we count it at every single C, and how far can we trust the numbers? | [Jupyter notebook](26a_from_bisulfite_reads_to_calls.ipynb) | [HTML](26a_from_bisulfite_reads_to_calls.html) |
| **26b** DNA methylation: from whole genomes to changed regions | We have the methylation of whole genomes from tumours and from normal tissue. Which regions differ? The sequencing is not deep, only about 4 reads per CpG. How can that be enough? | [R Markdown](26b_differentially_methylated_regions.Rmd) | [HTML](26b_differentially_methylated_regions.html) |
| **26c** DNA methylation: arrays | An array measures the methylation of 450,000 chosen CpGs without any sequencing. How does this work, what must be cleaned, and which CpGs differ between two kinds of T cells? | [R Markdown](26c_arrays.Rmd) | [HTML](26c_arrays.html) |
| **26d** DNA methylation: mixed cells and the epigenetic clock | Blood is a mixture of cells. Can methylation tell us how much of each kind is in it, and what goes wrong if we ignore this? And how can methylation tell a person's age? | [R Markdown](26d_cell_mixtures_and_clock.Rmd) | [HTML](26d_cell_mixtures_and_clock.html) |
| **26e** DNA methylation: aging clocks compared | Several published clocks read a person's age out of the same methylation array. Do they agree? Which CpGs does each one need, which probes must be thrown away before any clock is run, and what happens when you build a clock on your own samples? | [R Markdown](26e_aging_clocks_compared.Rmd) | [HTML](26e_aging_clocks_compared.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh epigenome                                                    # the tools, once
docker build -t goldstandard/m26-epigenome:1.0 modules/26_dna_methylation # settings for this module
DATA_RW=1 tools/render.sh m26-epigenome modules/26_dna_methylation/26a_from_bisulfite_reads_to_calls.ipynb
env/build.sh r                                                     # the packages, once
docker build -t goldstandard/m26-r:1.0 -f modules/26_dna_methylation/Dockerfile.r modules/26_dna_methylation
DATA_RW=1 tools/render.sh m26-r modules/26_dna_methylation/26b_differentially_methylated_regions.Rmd
tools/render.sh m26-r modules/26_dna_methylation/26c_arrays.Rmd
DATA_RW=1 tools/render.sh m26-r modules/26_dna_methylation/26d_cell_mixtures_and_clock.Rmd
DATA_RW=1 tools/render.sh m26-r modules/26_dna_methylation/26e_aging_clocks_compared.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| 450k arrays of sorted T cells of three donors | GEO GSE49667, Bioconductor methylationArrayAnalysis | open (GEO) |
| 10,000 bisulfite reads for a quick alignment test | github FelixKrueger/Bismark | GPL-3 |
| Whole genome bisulfite sequencing of GM12878: reads and calls of parts of chr20 | ENCODE ENCSR890UQO | open (ENCODE) |
| Bisulfite sequencing of colon tumours and normal tissue, chr21 and chr22 | Bioconductor bsseqData | Artistic-2.0 (package) |
| EPIC arrays of 37 sorted blood cell samples and 12 mixtures with known shares | GEO GSE110554 | open (GEO) |
| 450k arrays of 12 mixtures with known shares and 6 blood samples with counted cells | GEO GSE77797 | open (GEO) |
| 353 CpGs and weights of the epigenetic clock | Additional file 3 of the paper | CC BY |
| 71 CpGs and weights of the blood clock | Supplementary table mmc2 of the paper | see source |
| 513 CpGs and weights of DNAm PhenoAge | Supplement SD2 of the paper | CC BY |
| 450k arrays of whole blood of 122 people aged 14 to 91 | GEO GSE87571 | open (GEO) |
| The same 15 DNA samples on the 450k and on the EPIC array, two of them in duplicate | GEO GSE86833 and GSE86831 | open (GEO) |
| Probes that bind in more than one place, and probes over a genetic variant | Additional files 1, 4 and 5 of the paper | CC BY |
| CpG islands and RefSeq genes of hg19 | UCSC hg19 | open (UCSC) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
