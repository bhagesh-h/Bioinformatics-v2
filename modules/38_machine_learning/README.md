# Topic 38: Machine learning and foundation models

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-38-machine-learning-and-foundation-models.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **38a** A model that looks right | A model that reads DNA and says where a protein binds can reach a score of 0.9 and still be worthless. The score depends on which windows we call negative, on how the windows are split into training and test, and on how many negatives the test holds. How do we build such a model, and how do we tell a real result from a result that comes from the way the data were arranged? | [Jupyter notebook](38a_a_model_that_looks_right.ipynb) | [HTML](38a_a_model_that_looks_right.html) |
| **38b** What the model learned | The model of lesson 38a counts words of six letters and reaches an AUROC of 0.79 against negatives of the same base composition. The protein itself reads one pattern of nineteen letters. What does that pattern look like as mathematics, how much better is a model that is given it, and why does a perfect match still not mean that the protein is there? | [Jupyter notebook](38b_what_the_model_learned.ipynb) | [HTML](38b_what_the_model_learned.html) |
| **38c** When someone else tests the model | A new model is published with a number that beats the old one. Before that number means anything, two things have to be true. The new model has to beat the simplest thing that could work, and the gap has to be larger than the noise of the test. How do we build that ladder of simple models, how do we put an interval on a difference, and what happened when outside groups did this for the foundation models of biology? | [Jupyter notebook](38c_when_someone_else_tests.ipynb) | [HTML](38c_when_someone_else_tests.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh scpy                                                      # the tools, once
docker build -t goldstandard/m38-scpy:1.0 modules/38_machine_learning  # this module
DATA_RW=1 tools/render.sh m38-scpy modules/38_machine_learning/38a_a_model_that_looks_right.ipynb
DATA_RW=1 tools/render.sh m38-scpy modules/38_machine_learning/38b_what_the_model_learned.ipynb
DATA_RW=1 tools/render.sh m38-scpy modules/38_machine_learning/38c_when_someone_else_tests.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| CTCF ChIP-seq, two replicates and input, chr20-22 | ENCODE ENCSR000DZN, control ENCSR000EYX | open (ENCODE) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
