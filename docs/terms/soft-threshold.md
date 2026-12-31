# Soft threshold

<!-- find: soft threshold|soft thresholding|scale free -->

**In words.** A way of turning correlations into a network without cutting at a hard line. Every correlation is raised to a power, which pushes weak links towards zero and leaves strong ones almost unchanged. The power is chosen so that a few genes have many partners and most have few, the shape seen in real networks.

**Formula.** $a_{ij} = |r_{ij}|^{\beta}$, with $\beta$ the smallest power whose connectivity distribution is close to a straight line on a log log plot.

**Example.** In the mouse liver the first power whose fit passes 0.8 is 6, at an $R^2$ of 0.943. The mean number of partners per gene falls from 1,074 at a power of 1 to 10.8 at a power of 6.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 36: Networks and multi-omics](../topics/topic-36-networks-and-multi-omics.md), lesson `36a`.
<!-- END crossref:where -->
