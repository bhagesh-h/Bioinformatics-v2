# Intraclass correlation

<!-- find: intraclass correlation|intraclass -->

**In words.** How much of the spread of a measurement is real difference between the things measured, and how much is noise in the measuring. It runs from 0, all noise, to 1, no noise. It needs the same thing measured at least twice.

**Formula.** $\mathrm{ICC} = \frac{\sigma^2_{\text{between}}}{\sigma^2_{\text{between}} + \sigma^2_{\text{within}}}$, with the variance between the things measured and the variance between repeats of the same thing.

**Example.** Over 438,593 probes measured twice on the same DNA, the middle probe of a methylation array reaches 0.09. The probes used by the published aging clocks are better than that, but they still run from near 0 to near 1.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 19: Single-cell RNA-seq](../topics/topic-19-single-cell-rna-seq.md), lesson `19b`; [Topic 26: DNA methylation](../topics/topic-26-dna-methylation.md), lesson `26e`.
<!-- END crossref:where -->
