# Topic 12: Genome-wide association studies

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-12-genome-wide-association-studies.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **12a** Genome-wide association: is the data good enough? | We have the genotypes of a group of people. Which of them can we trust? | [Jupyter notebook](12a_quality_control.ipynb) | [HTML](12a_quality_control.html) |
| **12b** Genome-wide association: which variants go with the trait? | We have clean genotypes and a trait, for example height or a disease. Which variants belong together with the trait, and which results only look like it? | [Jupyter notebook](12b_association.ipynb) | [HTML](12b_association.html) |
| **12c** Imputation and meta-analysis: more variants, more people | Our array measured 15,000 variants of a chromosome, but there are many more. And one study is too small. How do we fill in the missing variants, and how do we combine studies? | [Jupyter notebook](12c_imputation_and_meta_analysis.ipynb) | [HTML](12c_imputation_and_meta_analysis.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh popgen                                        # the tools, once
docker build -t goldstandard/m12-popgen:1.0 modules/12_gwas   # settings for this module
DATA_RW=1 tools/render.sh m12-popgen modules/12_gwas/12a_quality_control.ipynb
DATA_RW=1 tools/render.sh m12-popgen modules/12_gwas/12b_association.ipynb
DATA_RW=1 tools/render.sh m12-popgen modules/12_gwas/12c_imputation_and_meta_analysis.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Chromosome 22 genotypes of 2,504 people from 26 populations | 1000 Genomes 20130502 | open (IGSR) |
| HapMap 3 genotypes with a simulated phenotype, the data of the GWAS tutorial | github MareesAT/GWA_tutorial | open, see repository |
| Summary statistics for LDL cholesterol, HDL cholesterol and triglycerides, and the gene positions of RefSeq Select on hg19 (UCSC) | GLGC 2013 joint GWAS | open for research |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
