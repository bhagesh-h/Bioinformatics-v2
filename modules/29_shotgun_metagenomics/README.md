# Topic 29: Shotgun metagenomics

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-29-shotgun-metagenomics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **29a** Who is there? Naming the reads of a mixture | We break all DNA of a sample into short pieces and read them. The pieces come from many species, all mixed together. How do we find out which species each piece came from, and how much DNA of each species there was? | [Jupyter notebook](29a_who_is_there.ipynb) | [HTML](29a_who_is_there.html) |
| **29b** Genomes from a mixture: assembly, binning and quality | We have short reads from ten species, all mixed together. Can we put the genome of each species together again, without knowing the genomes before? And how good are the genomes that we get? | [Jupyter notebook](29b_genomes_from_the_mixture.ipynb) | [HTML](29b_genomes_from_the_mixture.html) |

## How to run them

From the top folder of the repository:

```bash
DATA_RW=1 tools/render.sh m29-metagenome modules/29_shotgun_metagenomics/29a_who_is_there.ipynb
DATA_RW=1 tools/render.sh m29-metagenome modules/29_shotgun_metagenomics/29b_genomes_from_the_mixture.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Mock community of ten microbes in known amounts, Illumina | ENA ERR2984773 (PRJEB29504) | INSDC open data |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
