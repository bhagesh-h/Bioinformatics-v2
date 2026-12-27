# Topic 1: Reproducible workflows

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-1-reproducible-workflows.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **01** Reproducible workflows | How can somebody else, or you in two years, get the same result? | [Jupyter notebook](01_reproducible_workflows.ipynb) | [HTML](01_reproducible_workflows.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh workflow                                                            # the tools, once
docker build -t goldstandard/m01-workflow:1.0 modules/01_reproducible_workflows   # plus Jupyter
DATA_RW=1 tools/render.sh m01-workflow modules/01_reproducible_workflows/01_reproducible_workflows.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
