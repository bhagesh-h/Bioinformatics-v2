# Topic 18: Microarrays

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-18-microarrays.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **18** Microarrays: from CEL files to a list of genes | Before RNA-seq, gene expression was measured with microarrays, and the public archives are full of them. How do we get from the raw files of such a study to a list of genes that we can trust? | [R Markdown](18_microarrays.Rmd) | [HTML](18_microarrays.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                     # Bioconductor, once
docker build -t goldstandard/m18-r:1.0 modules/18_microarrays      # this module
DATA_RW=1 tools/render.sh m18-r modules/18_microarrays/18_microarrays.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Affymetrix arrays, inflamed and non-inflamed colon of the same patients | ArrayExpress E-MTAB-2967 | open (EBI) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
