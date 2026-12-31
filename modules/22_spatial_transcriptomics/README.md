# Topic 22: Spatial transcriptomics

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-22-spatial-transcriptomics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **22a** Spatial transcriptomics: genes and regions in a tissue | We count RNA at thousands of places in a slice of brain. Which genes have a pattern? And can we find the regions of the tissue from the RNA alone? | [Jupyter notebook](22a_genes_and_regions.ipynb) | [HTML](22a_genes_and_regions.html) |
| **22b** Which cells are in a spot? (deconvolution) | A Visium spot covers several cells. Their RNA is mixed. Can we say which cell types are in each spot, with the help of single-cell data? | [Jupyter notebook](22b_cells_in_a_spot.ipynb) | [HTML](22b_cells_in_a_spot.html) |

## How to run them

From the top folder of the repository:

```bash
docker build -t goldstandard/m22-scpy:1.0 modules/22_spatial_transcriptomics
DATA_RW=1 tools/render.sh m22-scpy modules/22_spatial_transcriptomics/22a_genes_and_regions.ipynb
DATA_RW=1 tools/render.sh m22-scpy modules/22_spatial_transcriptomics/22b_cells_in_a_spot.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Visium section of human prefrontal cortex with hand-drawn layers | spatialLIBD 151673 | open, see source |
| Counts of 10,319 nuclei from human frontal cortex with cell types | GEO GSE97930 | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
