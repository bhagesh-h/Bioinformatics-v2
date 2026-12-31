# Topic 43: Microscopy and bioimage analysis

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-43-microscopy-and-bioimage-analysis.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **43a** From a picture to a count | A microscope image of stained nuclei is a grid of numbers. Counting the cells in it means deciding, for every pixel, whether it belongs to a nucleus and to which one. How is that decision made, how close does it come to what an expert drew by hand, and how much does the count depend on the numbers we picked along the way? | [Jupyter notebook](43a_from_a_picture_to_a_count.ipynb) | [HTML](43a_from_a_picture_to_a_count.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh imaging                                                             # the tools, once
docker build -t goldstandard/m43-imaging:1.0 modules/43_microscopy_and_bioimage_analysis
DATA_RW=1 tools/render.sh m43-imaging modules/43_microscopy_and_bioimage_analysis/43a_from_a_picture_to_a_count.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| 200 fields of stained nuclei with hand-drawn masks: the truth for segmentation | Broad Bioimage Benchmark Collection BBBC039 | CC0 / open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
