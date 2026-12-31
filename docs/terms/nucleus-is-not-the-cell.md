# When the nucleus is not the cell

<!-- find: adipocyte|ghost cell|cell expansion|multinucleat\w*|nucleus is not|optical density -->

**In words.** Nucleus detection followed by expansion recovers a cell only when the nucleus lies inside the cell and near its middle. A mature fat cell is a droplet with its nucleus flattened against the outside, and a muscle fibre has many nuclei along its length, so in both the rule fails outright rather than approximately. The answer is to segment the compartment or a stained boundary, and to use the nucleus only to count or to check.

**Formula.** $\mathrm{OD} = -\log_{10}(I/I_0)$, near zero inside an adipocyte

**Example.** In bone marrow, a nucleus model trained on the same stain found 1,095 nuclei and matched none of the 592 hand-drawn adipocytes. Growing every nucleus by up to 40 micrometres still matched none. Segmenting the hole in the tissue reached F1 0.485, and keeping only the objects whose inside was empty raised a general model from 0.338 to 0.828. See [[segmentation-and-iou]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 43: Microscopy and bioimage analysis](../topics/topic-43-microscopy-and-bioimage-analysis.md), lessons `43c`, `43d`.
<!-- END crossref:where -->
