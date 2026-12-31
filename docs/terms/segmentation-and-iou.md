# Segmentation and intersection over union

<!-- find: segmentation|segment\w*|intersection over union|iou|dice coefficient -->

**In words.** Segmentation is deciding which pixels of an image belong to the same object. The result is a label image, one integer per object. To score it against objects drawn by a person, each found object is paired with a drawn one and the pair is accepted only if they overlap enough. The usual measure of overlap is the intersection over union: the number of pixels in both, divided by the number in either.

**Formula.** $\mathrm{IoU} = |A \cap B| / |A \cup B|$, and $F_1 = 2\mathrm{TP} / (2\mathrm{TP} + \mathrm{FP} + \mathrm{FN})$

**Example.** On 50 fields of hand-drawn nuclei, a threshold and a watershed matched 4,842 of 5,720 nuclei at an overlap of 0.5, with 277 extra objects, for an F1 of 0.893. Raising the required overlap to 0.9 dropped the same pipeline to 0.549, because a match that is good enough to count is not the same as a mask that is good enough to measure. See [[watershed-and-the-distance-transform]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 7: Structural and copy-number variants](../topics/topic-7-structural-and-copy-number-variants.md), lesson `07b`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40a`; [Topic 43: Microscopy and bioimage analysis](../topics/topic-43-microscopy-and-bioimage-analysis.md), lessons `43a`, `43b`, `43c`, `43d`.
<!-- END crossref:where -->
