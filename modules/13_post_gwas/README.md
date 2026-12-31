# Topic 13: After a GWAS

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-13-after-a-gwas.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **13a** After a GWAS: is the signal real, and can it predict? | A GWAS gives a table with millions of p-values. Many are a little too small. Is this an error, or do many variants each have a small effect? And if they do, can we add them up and predict the trait of a person? | [R Markdown](13a_ld_scores_and_polygenic_scores.Rmd) | [HTML](13a_ld_scores_and_polygenic_scores.html) |
| **13b** From a region to a variant and a gene | A GWAS finds a region, not a cause. On chromosome 1 hundreds of variants near the gene *SORT1* are linked to LDL cholesterol. Which of them does the work? And which gene does it change? | [R Markdown](13b_fine_mapping_and_colocalisation.Rmd) | [HTML](13b_fine_mapping_and_colocalisation.html) |
| **13c** Mendelian randomisation: does LDL cause heart disease? | People with high LDL cholesterol have more heart attacks. Does LDL cause them? Or do both come from something else, such as food or age? Genes can help to answer this, without an experiment. | [R Markdown](13c_mendelian_randomisation.Rmd) | [HTML](13c_mendelian_randomisation.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                # Bioconductor, once
docker build -t goldstandard/m13-r:1.0 modules/13_post_gwas   # this module
DATA_RW=1 tools/render.sh m13-r modules/13_post_gwas/13a_ld_scores_and_polygenic_scores.Rmd
DATA_RW=1 tools/render.sh m13-r modules/13_post_gwas/13b_fine_mapping_and_colocalisation.Rmd
DATA_RW=1 tools/render.sh m13-r modules/13_post_gwas/13c_mendelian_randomisation.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Summary statistics for LDL cholesterol, HDL cholesterol and triglycerides, and the gene positions of RefSeq Select on hg19 (UCSC) | GLGC 2013 joint GWAS | open for research |
| Summary statistics for coronary artery disease, 122,733 patients and 424,528 others | GWAS Catalog GCST005194 | open, see source |
| LD scores of European 1000 Genomes samples | Zenodo 8182036 | open, see source |
| Genotypes of chromosome 1, 109.3 to 110.5 Mb, and the liver eQTL results of the same region | 1000 Genomes; eQTL Catalogue QTD000266 | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
