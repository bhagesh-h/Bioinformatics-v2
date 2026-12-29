# Latent factor

<!-- find: factor model|latent factor -->

**In words.** A column of numbers, one per sample, that is shared by several kinds of measurement. Each feature gets a weight that says how strongly it follows the factor. The factor itself is never measured; it is the direction in which the samples differ most, once all views are read at once.

**Formula.** $Y_m = Z W_m^{\top} + \varepsilon_m$, the same factors $Z$ for every view $m$ and its own weights $W_m$.

**Example.** Ten factors over four views of 200 leukaemia patients take 40 per cent of the drug screen, 38 per cent of the messenger RNA, 26 per cent of the methylation and 18 per cent of the mutations. Factor 1 separates the two IGHV groups at $p = 4 	imes 10^{-28}$.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 36: Networks and multi-omics](../topics/topic-36-networks-and-multi-omics.md), lesson `36c`.
<!-- END crossref:where -->
