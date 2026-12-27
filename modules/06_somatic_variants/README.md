# Topic 6: Somatic variants and cancer genomes

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-6-somatic-variants-and-cancer-genomes.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **06a** Somatic variants: finding the mutations of a tumour | Which mutations belong to the tumour only? | [Jupyter notebook](06a_finding_somatic_mutations.ipynb) | [HTML](06a_finding_somatic_mutations.html) |
| **06b** Somatic variants: what caused the mutations, and which genes matter | Which processes made the mutations of a tumour, and which genes are hit again and again in many patients? | [Jupyter notebook](06b_signatures_and_cohorts.ipynb) | [HTML](06b_signatures_and_cohorts.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh variants                                                       # the tools, once
docker build -t goldstandard/m06-variants:1.0 modules/06_somatic_variants   # settings for this module
DATA_RW=1 tools/render.sh m06-variants modules/06_somatic_variants/06a_finding_somatic_mutations.ipynb
DATA_RW=1 tools/render.sh m06-variants modules/06_somatic_variants/06b_signatures_and_cohorts.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| Tumour line HCC1395 and matched normal HCC1395BL, WGS, region chr20:31.5-50 Mb, with the consensus truth set | SEQC2 (PRJNA489865) | public domain (NCBI) |
| Counts of 96 mutation types for 507 cancer genomes, and the COSMIC signatures | Sanger Institute FTP; COSMIC v3.4 | free download, see source |
| Mutations of 193 patients with acute myeloid leukaemia | maftools example file | open (MIT package) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
