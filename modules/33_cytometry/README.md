# Topic 33: Cytometry

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-33-cytometry.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **33a** From coloured light to counted cells | A flow cytometer sends cells past a laser one by one and records coloured light. How do we get from that light to a sentence such as "261 of 10,000 CD8 T cells make interferon gamma"? And how wrong does that number become if one step is left out? | [R Markdown](33a_from_light_to_cells.Rmd) | [HTML](33a_from_light_to_cells.html) |
| **33b** Groups of cells without gates | With 32 markers there are 496 pairs of markers to plot. Nobody draws gates on all of them. Can a program find the cell types by itself, and how do we know that its groups are right? | [R Markdown](33b_groups_without_gates.Rmd) | [HTML](33b_groups_without_gates.html) |
| **33c** Which cells respond | Blood cells of eight people were measured at rest and after 30 minutes of stimulation. Which cell types react, and with which signals? And what is the sample size here: 172,791 cells, or eight people? | [R Markdown](33c_which_cells_respond.Rmd) | [HTML](33c_which_cells_respond.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh cytometry                                                    # the tools, once
docker build -t goldstandard/m33-cytometry:1.0 modules/33_cytometry       # this module
DATA_RW=1 tools/render.sh m33-cytometry modules/33_cytometry/33a_from_light_to_cells.Rmd
DATA_RW=1 tools/render.sh m33-cytometry modules/33_cytometry/33b_groups_without_gates.Rmd
DATA_RW=1 tools/render.sh m33-cytometry modules/33_cytometry/33c_which_cells_respond.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| CyTOF of blood of eight people, with and without BCR/FcR-XL stimulation | ExperimentHub EH2254 (HDCytoData) | open, see package |
| Control tubes with one dye each | CytoExploreRData 1.0.3 | GPL-2 |
| Three wells of an intracellular cytokine staining with FlowJo gates | FlowKit test data | BSD-3-Clause |
| CyTOF of bone marrow of two people with 14 manual gates | lmweber/benchmark-data-Levine-32-dim | open, see repository |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
