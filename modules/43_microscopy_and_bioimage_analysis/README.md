# Topic 43: Microscopy and bioimage analysis

**Status: 4 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-43-microscopy-and-bioimage-analysis.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **43a** From a picture to a count | A microscope image of stained nuclei is a grid of numbers. Counting the cells in it means deciding, for every pixel, whether it belongs to a nucleus and to which one. How is that decision made, how close does it come to what an expert drew by hand, and how much does the count depend on the numbers we picked along the way? | [Jupyter notebook](43a_from_a_picture_to_a_count.ipynb) | [HTML](43a_from_a_picture_to_a_count.html) |
| **43b** Teaching a computer what a nucleus looks like | The pipeline in lesson 43a needed four numbers chosen by eye, and it still missed 878 of the 5,720 nuclei in the test fields. Two networks trained on other people's images have never seen this screen. Point them at the same 50 fields: how much better are they, where exactly do they get better, and what have we handed over in exchange? | [Jupyter notebook](43b_teaching_a_computer_what_a_nucleus_looks_like.ipynb) | [HTML](43b_teaching_a_computer_what_a_nucleus_looks_like.html) |
| **43c** The number you report | Two lessons found the nuclei. A screen does not report nuclei, it reports numbers: how many cells, how big they are, how much DNA they hold. What is in those numbers besides biology, and what has to be written down for anyone, including you next year, to get them again? | [Jupyter notebook](43c_the_number_you_report.ipynb) | [HTML](43c_the_number_you_report.html) |
| **43d** When the nucleus is not in the middle | The three lessons before this one found nuclei and treated one nucleus as one cell. That rule holds for a monolayer of cultured cells. It fails completely for fat. A mature adipocyte is a droplet of lipid 50 micrometres across with a thin rim of cytoplasm. Its nucleus is flattened against the outside of that droplet, sometimes against a neighbouring cell. What do you count, and how, when the nucleus is not in the middle of the cell? | [Jupyter notebook](43d_when_the_nucleus_is_not_in_the_middle.ipynb) | [HTML](43d_when_the_nucleus_is_not_in_the_middle.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh imaging                                                             # the tools, once
docker build -t goldstandard/m43-imaging:1.0 modules/43_microscopy_and_bioimage_analysis
DATA_RW=1 tools/render.sh m43-imaging modules/43_microscopy_and_bioimage_analysis/43a_from_a_picture_to_a_count.ipynb
DATA_RW=1 tools/render.sh m43-imaging modules/43_microscopy_and_bioimage_analysis/43b_teaching_a_computer_what_a_nucleus_looks_like.ipynb
DATA_RW=1 tools/render.sh m43-imaging modules/43_microscopy_and_bioimage_analysis/43c_the_number_you_report.ipynb
DATA_RW=1 tools/render.sh m43-imaging modules/43_microscopy_and_bioimage_analysis/43d_when_the_nucleus_is_not_in_the_middle.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| 200 fields of stained nuclei with hand-drawn masks: the truth for segmentation | Broad Bioimage Benchmark Collection BBBC039 | CC0 / open, see source |
| 292 patches of human bone marrow stained with haematoxylin and eosin, with every adipocyte outlined by hand | Zenodo 7003909, the training data of MarrowQuant 2.0 | CC BY 4.0 |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
