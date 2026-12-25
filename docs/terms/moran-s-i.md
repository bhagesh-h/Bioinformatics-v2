# Moran's I

<!-- find: Moran -->

**In words.** A number for the question: are neighbours similar? Near 1: yes. Near 0: no pattern. Below 0: neighbours are different.

**Formula.** $I = \dfrac{n}{\sum_{ij} w_{ij}} \cdot \dfrac{\sum_{ij} w_{ij} (x_i - \bar{x})(x_j - \bar{x})}{\sum_i (x_i - \bar{x})^2}$ with $w_{ij} = 1$ for neighbours and 0 for others.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 22: Spatial transcriptomics](../topics/topic-22-spatial-transcriptomics.md), lesson `22a`.
<!-- END crossref:where -->
