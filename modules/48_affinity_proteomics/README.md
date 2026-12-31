# Topic 48: Affinity proteomics: Olink

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-48-affinity-proteomics-olink.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **48a** Olink: from barcode reads to NPX | Olink measures thousands of proteins in one drop of blood plasma. The result is a table with values called NPX. How are these numbers made, and what can go wrong on the way? | [R Markdown](48a_from_barcode_reads_to_npx.Rmd) | [HTML](48a_from_barcode_reads_to_npx.html) |
| **48b** Plasma proteins in COVID-19: Olink in real patients | Which proteins in blood plasma differ between people with and without COVID-19, and between severe and less severe cases? And would another method find the same? | [R Markdown](48b_covid_plasma.Rmd) | [HTML](48b_covid_plasma.html) |
| **48c** Aging clocks from plasma proteins | Can the proteins in a drop of blood plasma tell how old a person is? And if two clocks disagree, how do we find out which one to believe? | [R Markdown](48c_aging_clocks_from_plasma.Rmd) | [HTML](48c_aging_clocks_from_plasma.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                          # Bioconductor, once
docker build -t goldstandard/m48-r:1.0 modules/48_affinity_proteomics   # this module, with OlinkAnalyze
tools/render.sh m48-r modules/48_affinity_proteomics/48a_from_barcode_reads_to_npx.Rmd
DATA_RW=1 tools/render.sh m48-r modules/48_affinity_proteomics/48b_covid_plasma.Rmd
DATA_RW=1 tools/render.sh m48-r modules/48_affinity_proteomics/48c_aging_clocks_from_plasma.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Plasma of 306 patients with COVID-19 and 78 others on days 0, 3 and 7, measured with Olink Explore 1536 and SomaScan | Mendeley Data nf853r8xsj | CC BY 4.0 |
| Plasma of 78 people, 40 aged 55 to 65 and 38 aged 18 to 22, on Olink Explore 3072: 88 samples of people, 6 control samples, 2,943 assays | PRIDE PAD000022 | CC0 |
| The weights of the plasma aging models, 24 models in two generations, the five folds of the conventional model, and the spread of each protein in the training data | github ludgergoeminne/organAging 5147b03 | academic and non-commercial |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
