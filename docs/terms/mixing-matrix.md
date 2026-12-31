# Mixing matrix

<!-- find: mixing matrix|unmix\w*|index swap correction|hopping rate -->

**In words.** The matrix that turns a true count matrix into the one a hopped run produces. Each column keeps a fraction one minus the hopping rate of its own counts and gains a share of every other column. It has a closed-form inverse, so the expected contamination can be subtracted afterwards if the rate is known.

**Formula.** $M = (1-h)I + h\mathbf{1}f^{\top}, \quad M^{-1} = (I - h\mathbf{1}f^{\top})/(1-h)$

**Example.** Correcting a matrix hopped at 2 per cent cut the mean absolute error per cell from 1.26 to 0.76 fragments and the fragments on genes the sample cannot express from 51 to 13. Fifteen cells were pushed below zero and had to be clipped.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 42: Multiplexing and demultiplexing](../topics/topic-42-multiplexing-and-demultiplexing.md), lessons `42b`, `42c`.
<!-- END crossref:where -->
