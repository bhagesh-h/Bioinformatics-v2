# Topic 23: Immune repertoires

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-23-immune-repertoires.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **23a** From receptor chains to clones | Every T cell carries its own receptor, built by cutting and joining gene pieces. Cells that come from the same mother cell carry the same receptor. How do we group cells into such families, and what do the families tell us about a tumour? | [Jupyter notebook](23a_chains_to_clones.ipynb) | [HTML](23a_chains_to_clones.html) |
| **23b** Receptors that look alike | Two T cells of different people can recognise the same antigen with receptors that are not equal but similar. Can we find such pairs in a small dataset, and how do we know that a resemblance is more than chance? | [Jupyter notebook](23b_receptors_that_look_alike.ipynb) | [HTML](23b_receptors_that_look_alike.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh scpy                                                                     # the tools, once
docker build -t goldstandard/m23-scpy:1.0 modules/23_immune_repertoire                # this module
DATA_RW=1 tools/render.sh m23-scpy modules/23_immune_repertoire/23a_chains_to_clones.ipynb
DATA_RW=1 tools/render.sh m23-scpy modules/23_immune_repertoire/23b_receptors_that_look_alike.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| 3,000 T cells of 14 patients with cancer: gene expression, cell state, tissue and the receptor chains | GEO GSE139555 (scirpy example) | open (GEO) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
