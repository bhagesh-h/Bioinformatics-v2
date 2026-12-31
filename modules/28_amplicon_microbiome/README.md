# Topic 28: Amplicon microbiome (16S)

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-28-amplicon-microbiome-16s.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **28a** Which bacteria are there? From 16S reads to exact sequences | A stool sample holds many kinds of bacteria. We read one gene that all of them have. How do we get from the reads to a list of bacteria, and how many entries of this list are only sequencing errors? | [R Markdown](28a_reads_to_sequence_variants.Rmd) | [HTML](28a_reads_to_sequence_variants.html) |
| **28b** Which bacteria changed? Comparing samples without being fooled by shares | We have a table of bacteria for each sample. Which bacteria differ between two groups of samples? And why can a simple comparison of shares give the wrong answer? | [R Markdown](28b_comparing_samples.Rmd) | [HTML](28b_comparing_samples.html) |
| **28c** Is it in the sample or in the kit? Finding contamination | The chemicals of the laboratory contain traces of bacterial DNA. How do we know which bacteria come from the sample, and which from the kit? | [R Markdown](28c_contamination.Rmd) | [HTML](28c_contamination.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                       # Bioconductor, once
docker build -t goldstandard/m28-r:1.0 modules/28_amplicon_microbiome   # this module, with ALDEx2
DATA_RW=1 tools/render.sh m28-r modules/28_amplicon_microbiome/28a_reads_to_sequence_variants.Rmd
DATA_RW=1 tools/render.sh m28-r modules/28_amplicon_microbiome/28b_comparing_samples.Rmd
tools/render.sh m28-r modules/28_amplicon_microbiome/28c_contamination.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| 16S V4 reads, stool of mice early and late after weaning, and a mock community | mothur MiSeq SOP | open, see source |
| SILVA training set for DADA2 | Zenodo 4587955 | CC BY 4.0 |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
