# Topic 36: Networks and multi-omics

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-36-networks-and-multi-omics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **36a** Genes that move together | Measure 23,388 probes in the livers of 134 mice. Some genes rise and fall together from mouse to mouse. Can those groups be found without knowing anything about the genes, and do the groups mean something? | [R Markdown](36a_genes_that_move_together.Rmd) | [HTML](36a_genes_that_move_together.html) |
| **36b** Four kinds of measurement, one set of patients | 200 patients with the same leukaemia were measured in four ways. How their cells react to 62 drugs, the methylation of 4,248 places in the genome, the amount of 5,000 messenger RNAs, and 69 mutations. Many patients are missing a whole kind of measurement. What differs between these patients, and does every measurement see the same difference? | [R Markdown](36b_four_views_one_patient.Rmd) | [HTML](36b_four_views_one_patient.html) |
| **36c** Which gene drives which | A module says which genes move together. It does not say which of them moves first. Can a model name the regulators from expression alone, and how far can those links be trusted? And when two kinds of measurement have to be joined, does the method matter? | [R Markdown](36c_which_gene_drives_which.Rmd) | [HTML](36c_which_gene_drives_which.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                                  # the tools, once
docker build -t goldstandard/m36-r:1.0 modules/36_networks_and_multiomics       # this module
DATA_RW=1 tools/render.sh m36-r modules/36_networks_and_multiomics/36a_genes_that_move_together.Rmd
tools/render.sh m36-r modules/36_networks_and_multiomics/36b_four_views_one_patient.Rmd
DATA_RW=1 tools/render.sh m36-r modules/36_networks_and_multiomics/36c_which_gene_drives_which.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Liver expression of 311 mice of an F2 cross on 23,390 probes, with the sex of each mouse | GEO GSE2814 | open (GEO) |
| The published network of the same study: 3,421 genes with their module colour, connectivity and expression in 135 female mice, and the 535 blue module genes with their correlation to body weight | PLoS Genet supporting information | CC BY |
| Known and predicted links between mouse proteins with a combined score, and the name of each protein | STRING v12.0, Mus musculus | CC BY |
| 200 leukaemia patients: drugs, methylation, RNA and mutations | Bioconductor MOFAdata | open, see package |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
