# Topic 37: CRISPR screens

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-37-crispr-screens.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **37a** From guide counts to the genes a cell needs | In a pooled CRISPR screen every cell loses one gene, and all the cells grow together in one flask. A cell that lost a gene it needs grows slower or dies, so the guide RNA of that gene becomes rare. How do we get from counts of guide RNAs to a list of the genes a cell needs, and how do we know that the list is right? | [Jupyter notebook](37a_counts_to_genes.ipynb) | [HTML](37a_counts_to_genes.html) |
| **37b** How sure is essential? | Lesson 37a ranked the genes by the mean fold change of their guides and stopped there. A published tool does more. It asks how far a guide can move by chance alone. It puts the guides of a gene together into one number, and it attaches a p value or a Bayes factor to that number. What do those numbers mean, how are they built, and what do they buy? | [Jupyter notebook](37b_how_sure_is_essential.ipynb) | [HTML](37b_how_sure_is_essential.html) |
| **37c** What a screen measures besides the gene | A screen is read as a statement about genes, but a guide does not know what a gene is. It knows a place in the genome, and Cas9 cuts there. What else does the measurement pick up: the cut itself, the number of places a guide fits, where those places lie on the chromosomes, and what the cells were fed? | [Jupyter notebook](37c_beyond_the_gene.ipynb) | [HTML](37c_beyond_the_gene.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh crispr                                                        # the tools, once
docker build -t goldstandard/m37-crispr:1.0 modules/37_crispr_screens      # this module
DATA_RW=1 tools/render.sh m37-crispr modules/37_crispr_screens/37a_counts_to_genes.ipynb
DATA_RW=1 tools/render.sh m37-crispr modules/37_crispr_screens/37b_how_sure_is_essential.ipynb
DATA_RW=1 tools/render.sh m37-crispr modules/37_crispr_screens/37c_beyond_the_gene.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| MAGeCK's own demo: reads of a small screen with its guide library, and counts of two leukaemia cell lines | MAGeCK source, demo | BSD |
| A genome-wide knockout screen in HAP1 cells: guide counts at day 0, 3 and 18 in two conditions, the guide library with positions and target sites, and the reference gene sets | github hart-lab/bagel (BAGEL2) | MIT |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
