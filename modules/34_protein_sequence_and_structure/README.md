# Topic 34: Protein sequence and structure

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-34-protein-sequence-and-structure.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **34a** Finding the family of a protein | Two proteins can do the same job with the same shape and still share fewer than one letter in five. A search with one sequence misses such relatives. Can a search with a whole family find them? | [Jupyter notebook](34a_finding_the_family.ipynb) | [HTML](34a_finding_the_family.html) |
| **34b** A predicted shape against a measured one | AlphaFold gives a shape for nearly every known protein. How close is such a model to a crystal, and can the model tell us itself which parts to trust? | [Jupyter notebook](34b_predicted_and_measured_shape.ipynb) | [HTML](34b_predicted_and_measured_shape.html) |
| **34c** Searching with a shape | In lesson 34a one sequence was not enough to find all globins, and the lupin globin found none of the human ones. Is one *shape* enough? And can shapes settle the open case of androglobin, whose parts stand in another order? | [Jupyter notebook](34c_searching_with_a_shape.ipynb) | [HTML](34c_searching_with_a_shape.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh proteins                                                                            # the tools, once
docker build -t goldstandard/m34-proteins:1.0 modules/34_protein_sequence_and_structure          # this module
DATA_RW=1 tools/render.sh m34-proteins modules/34_protein_sequence_and_structure/34a_finding_the_family.ipynb
DATA_RW=1 tools/render.sh m34-proteins modules/34_protein_sequence_and_structure/34b_predicted_and_measured_shape.ipynb
DATA_RW=1 tools/render.sh m34-proteins modules/34_protein_sequence_and_structure/34c_searching_with_a_shape.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Human proteins, globin family alignment, crystals 1TUP, 1C26, 1MBN and 1A3N, and 213 AlphaFold models | UniProt, PDB, AlphaFold DB | CC BY 4.0 / CC0 |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
