# Topological overlap

<!-- find: topological overlap -->

**In words.** A second measure of closeness between two genes: not only how strongly they are connected to each other, but how far they are connected to the same other genes. Two genes with the same neighbours stay close even when their own correlation is noisy, which makes the modules steadier.

**Formula.** $\omega_{ij} = \dfrac{\sum_{u} a_{iu} a_{uj} + a_{ij}}{\min(k_i, k_j) + 1 - a_{ij}}$, with $k_i$ the sum of the links of gene $i$.

**Example.** Among the 3,421 probes of the mouse liver the median adjacency is 0.000025 and the median overlap 0.0015. Clustering on the adjacency instead leaves 544 probes unassigned, against 136, and lowers the agreement with the published modules from 0.66 to 0.41.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 36: Networks and multi-omics](../topics/topic-36-networks-and-multi-omics.md), lessons `36a`, `36c`.
<!-- END crossref:where -->
