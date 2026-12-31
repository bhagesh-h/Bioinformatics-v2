# Topic 35: Functional enrichment

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-35-functional-enrichment.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **35** Functional enrichment: what do the changed genes have in common? | Module 14 ended with 4081 genes that change when airway cells get dexamethasone. Nobody can read 4081 genes one by one. What do they have in common? | [R Markdown](35_functional_enrichment.Rmd) | [HTML](35_functional_enrichment.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                                         # Bioconductor, once
docker build -t goldstandard/m35-r:1.0 modules/35_functional_enrichment                # this module
DATA_RW=1 tools/render.sh m35-r modules/35_functional_enrichment/35_functional_enrichment.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Gene counts, airway smooth muscle cells of four donors, with and without dexamethasone | GEO GSE52778, Bioconductor airway | open (GEO) |
| Gene sets (hallmark, Reactome, GO biological process, published experiments) and signed regulator-target pairs | MSigDB 2026.2.Hs (msigdbr 26.2.0), CollecTRI (OmniPath) | see the licence pages of MSigDB and OmniPath |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
