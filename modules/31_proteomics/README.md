# Topic 31: Proteomics

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-31-proteomics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **31a** From spectra to peptides | A mass spectrometer measures the mass of small pieces of proteins. How do we find out which proteins were in the tube, and how many of our answers are wrong? | [R Markdown](31a_spectra_to_peptides.Rmd) | [HTML](31a_spectra_to_peptides.html) |
| **31b** From peptides to proteins that change | We have a table with the amount of each peptide in each run. Which proteins changed, and by how much? | [R Markdown](31b_peptides_to_proteins.Rmd) | [HTML](31b_peptides_to_proteins.html) |
| **31c** DIA: break everything, sort it out later | In parts a and b the machine picked single peptides and missed many. In DIA it breaks all peptides, many at a time. How can a program make sense of such mixed spectra, and what must we check in its report? | [R Markdown](31c_dia.Rmd) | [HTML](31c_dia.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                             # Bioconductor, once
docker build -t goldstandard/m31-r:1.0 modules/31_proteomics   # this module, with the search engine Sage
DATA_RW=1 tools/render.sh m31-r modules/31_proteomics/31a_spectra_to_peptides.Rmd
docker build -t goldstandard/m31-r:1.0 modules/31_proteomics   # this module
DATA_RW=1 tools/render.sh m31-r modules/31_proteomics/31b_peptides_to_proteins.Rmd
DATA_RW=1 tools/render.sh m31-r modules/31_proteomics/31c_dia.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| 48 human proteins (UPS1) spiked into yeast in five known amounts, 45 runs in three labs, peptide table of MaxQuant | github statOmics/msqrob2data 6338dcf | CC BY-NC-SA 4.0 |
| Erwinia carotovora with six TMT labels and four spiked proteins in planted ratios, one run of 60 minutes | PRIDE PXD000001 | open, see source |
| UPS2 in yeast in the amounts 2, 4 and 8, nine DIA runs, reports of DIA-NN 2.2.0 and Spectronaut | github statOmics/msqrob2data 6338dcf | CC BY-NC-SA 4.0 |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
