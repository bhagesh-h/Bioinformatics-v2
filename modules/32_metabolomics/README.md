# Topic 32: Metabolomics

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-32-metabolomics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **32a** From raw files to a table of features | Twelve mice, six of them missing one enzyme. Which small molecules pile up when that enzyme is gone, and how do we get from raw instrument files to a table we can count? | [R Markdown](32a_from_raw_files_to_features.Rmd) | [HTML](32a_from_raw_files_to_features.html) |
| **32b** Quality control and normalisation | Lesson 32a turned twelve files into a table of 662 features. How much of that table is the mouse, and how much is the run? And what should we divide by before we compare anything? | [R Markdown](32b_quality_control_and_normalisation.Rmd) | [HTML](32b_quality_control_and_normalisation.html) |
| **32c** Which molecules differ, and what are they? | Six mice are missing the enzyme FAAH and six are not. Which of the 662 features differ, how sure are we, and can we say what any of them is? | [R Markdown](32c_which_molecules_differ.Rmd) | [HTML](32c_which_molecules_differ.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh r                                                      # Bioconductor, once
docker build -t goldstandard/m32-r:1.0 modules/32_metabolomics      # this module
tools/render.sh m32-r modules/32_metabolomics/32a_from_raw_files_to_features.Rmd
tools/render.sh m32-r modules/32_metabolomics/32b_quality_control_and_normalisation.Rmd
tools/render.sh m32-r modules/32_metabolomics/32c_which_molecules_differ.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| LC-MS of spinal cord, FAAH knock-out and wild-type mice | Bioconductor faahKO | open, see package |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
