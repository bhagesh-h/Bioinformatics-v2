# Topic 17: Translation and RNA-binding proteins

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-17-translation-and-rna-binding-proteins.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **17a** Ribosome profiling: where exactly are the ribosomes? | RNA sequencing tells us which messenger RNAs are there. It does not tell us which ones are being read into protein. Can we see the ribosomes at work, down to the single letter? | [R Markdown](17a_ribosome_footprints.Rmd) | [HTML](17a_ribosome_footprints.html) |
| **17b** Translation efficiency: which genes are read more, and which less? | A cell can make more of a protein in two ways: it makes more messenger RNA, or it reads each messenger RNA more often. How do we tell the two apart, and how do we test it? | [R Markdown](17b_translation_efficiency.Rmd) | [HTML](17b_translation_efficiency.html) |
| **17c** Proteins on RNA: where do they sit, and what do they read? | Hundreds of proteins bind RNA. They decide how it is cut, joined, moved, read and destroyed. How do we find their places, and how do we know that a place is real? At the end we ask the same for a small chemical mark on RNA, m6A. | [R Markdown](17c_proteins_on_rna.Rmd) | [HTML](17c_proteins_on_rna.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                                 # the tools, once
docker build -t goldstandard/m17-r:1.0 modules/17_translation_and_rna_binding  # adds riboWaltz
DATA_RW=1 tools/render.sh m17-r modules/17_translation_and_rna_binding/17a_ribosome_footprints.Rmd
docker build -t goldstandard/m17-r:1.0 modules/17_translation_and_rna_binding
DATA_RW=1 tools/render.sh m17-r modules/17_translation_and_rna_binding/17b_translation_efficiency.Rmd
DATA_RW=1 tools/render.sh m17-r modules/17_translation_and_rna_binding/17c_proteins_on_rna.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| Mouse ribosome footprints in transcript coordinates | riboWaltz package | MIT |
| yeast ribosome footprints and mRNA pieces, fed and starved; genome and genes of 2008 | GEO GSE13750, UCSC sacCer2 | open (GEO) |
| counts of footprints and RNA of fibroblasts of 4 donors, with the published results | GitHub SGDDNB/translational_regulation | no licence stated |
| eCLIP peaks of RBFOX2, TARDBP, HNRNPC, U2AF2 and PUM2 | ENCODE | open (ENCODE) |
| m6A sites of HEK293 cells at single letters | GEO GSE63753 | open (GEO) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
