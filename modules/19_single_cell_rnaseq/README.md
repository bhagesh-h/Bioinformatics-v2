# Topic 19: Single-cell RNA-seq

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-19-single-cell-rna-seq.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **19a** Single-cell RNA-seq, part A: from droplets to named cell types | Which kinds of cells are in a blood sample, and how sure can we be of each group? | [Jupyter notebook](19a_droplets_to_cell_types.ipynb) | [HTML](19a_droplets_to_cell_types.html) |
| **19b** Single-cell RNA-seq, part B: comparing people and conditions | Blood cells of eight patients were treated with interferon beta, or left alone. Which genes change in which cell type? And how many of the "changes" are only differences between people? | [Jupyter notebook](19b_compare_conditions.ipynb) | [HTML](19b_compare_conditions.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh scpy                                                                # Python for single cells, once
docker build -t goldstandard/m19-scpy:1.0 modules/19_single_cell_rnaseq          # this module
DATA_RW=1 tools/render.sh m19-scpy modules/19_single_cell_rnaseq/19a_droplets_to_cell_types.ipynb
docker build -t goldstandard/m19-scpy:1.0 modules/19_single_cell_rnaseq          # if you skipped part A
DATA_RW=1 tools/render.sh m19-scpy modules/19_single_cell_rnaseq/19b_compare_conditions.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| 2,700 blood cells of one donor | 10x Genomics pbmc3k | CC BY 4.0 (10x) |
| Blood cells of eight patients with and without interferon beta | GEO GSE96583, Bioconductor muscData | open (GEO) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
