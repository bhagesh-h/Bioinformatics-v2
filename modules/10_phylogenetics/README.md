# Topic 10: Phylogenetics

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-10-phylogenetics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **10a** From sequences to a tree | We have the same genes from 16 animals. How do we find out who is related to whom? | [Jupyter notebook](10a_from_sequences_to_a_tree.ipynb) | [HTML](10a_from_sequences_to_a_tree.html) |
| **10b** Which tree is right, and how sure are we? | The same DNA gives two different trees for the turtles, and one of them comes with high support. How do we notice that something is wrong? | [Jupyter notebook](10b_which_tree_is_right.ipynb) | [HTML](10b_which_tree_is_right.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh popgen                                                   # the tools, once
docker build -t goldstandard/m10-popgen:1.0 modules/10_phylogenetics     # settings for this module
DATA_RW=1 tools/render.sh m10-popgen modules/10_phylogenetics/10a_from_sequences_to_a_tree.ipynb
DATA_RW=1 tools/render.sh m10-popgen modules/10_phylogenetics/10b_which_tree_is_right.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Alignment of 29 genes from 16 vertebrates: where do turtles belong? | IQ-TREE workshop | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
