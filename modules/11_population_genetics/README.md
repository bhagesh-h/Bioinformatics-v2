# Topic 11: Population genetics

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-11-population-genetics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **11a** Diversity: what chance and history do to genomes | Two copies of chromosome 22 differ at tens of thousands of letters. Where do the differences come from, and why are there more in some populations than in others? | [Jupyter notebook](11a_diversity_and_the_coalescent.ipynb) | [HTML](11a_diversity_and_the_coalescent.html) |
| **11b** Structure: groups, mixtures and what a bar plot cannot tell | Can we see from the genomes alone where the ancestors of people lived? Which groups are mixed? And how different are groups really? | [Jupyter notebook](11b_structure_and_ancestry.ipynb) | [HTML](11b_structure_and_ancestry.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh popgen                                                     # the tools, once
docker build -t goldstandard/m11-popgen:1.0 modules/11_population_genetics   # settings for this module
DATA_RW=1 tools/render.sh m11-popgen modules/11_population_genetics/11a_diversity_and_the_coalescent.ipynb
DATA_RW=1 tools/render.sh m11-popgen modules/11_population_genetics/11b_structure_and_ancestry.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Chromosome 22 genotypes of 2,504 people from 26 populations | 1000 Genomes 20130502 | open (IGSR) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
