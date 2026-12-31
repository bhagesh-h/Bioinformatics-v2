# Watershed and the distance transform

<!-- find: watershed|distance transform|peak_local_max|seeded watershed -->

**In words.** A way of splitting a mask that holds several touching objects. The distance transform replaces every pixel of the mask by its distance to the nearest background pixel, so the middle of each object becomes a peak. Treating the negative of that surface as a landscape and flooding it from the peaks puts a line wherever two floods meet. The number of objects found is set by how far apart two peaks must be before they count as separate.

**Example.** In one field, 145 connected regions became 175 objects after a watershed, against 191 drawn by hand. Over 50 fields the watershed recovered most of the 29.3 per cent of nuclei that touch a neighbour, and the 156 merges that remained were the largest single error of the pipeline. See [[segmentation-and-iou]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 43: Microscopy and bioimage analysis](../topics/topic-43-microscopy-and-bioimage-analysis.md), lessons `43a`, `43b`, `43d`.
<!-- END crossref:where -->
