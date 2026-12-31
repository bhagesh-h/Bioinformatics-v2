# Topic 21: Single-cell multimodal data

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-21-single-cell-multimodal-data.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **21a** RNA and protein in the same cell (CITE-seq) | We count RNA and surface protein in the same cell. What does the protein tell us that the RNA does not? And how do we put the two together? | [Jupyter notebook](21a_rna_and_protein.ipynb) | [HTML](21a_rna_and_protein.html) |
| **21b** RNA and open chromatin in the same cell (multiome) | We measure RNA and open chromatin in the same cell. Do they tell the same story? Which stretch of DNA controls which gene? And what if the two were measured in **different** cells? | [Jupyter notebook](21b_rna_and_chromatin.ipynb) | [HTML](21b_rna_and_chromatin.html) |

## How to run them

From the top folder of the repository:

```bash
docker build -t goldstandard/m21-scpy:1.0 modules/21_single_cell_multimodal
DATA_RW=1 tools/render.sh m21-scpy modules/21_single_cell_multimodal/21a_rna_and_protein.ipynb
DATA_RW=1 tools/render.sh m21-scpy modules/21_single_cell_multimodal/21b_rna_and_chromatin.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| RNA and 32 surface proteins in the same blood cells | 10x Genomics 5k_pbmc_protein_v3 | CC BY 4.0 (10x) |
| RNA and open chromatin in the same blood cell nuclei, 2711 cells | 10x Genomics pbmc_granulocyte_sorted_3k (Cell Ranger ARC 2.0.0) | CC BY 4.0 (10x) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
