# Conditional random field

<!-- find: conditional random field -->

**In words.** A model for labelling a chain of items where a label depends both on its own evidence and on its neighbours. The whole path of labels is scored at once and the best path is found by dynamic programming, so a single odd item cannot flip the label on its own.

**Formula.** $\Pr(y \mid x) = \tfrac{1}{Z(x)} \exp\left( \sum_i \psi(y_i, x_i) + \sum_i \phi(y_i, y_{i-1}) \right)$

**Example.** geNomad gives each gene of a contig a hidden label, virus or chromosome, and the runs labelled virus become the proviruses. On the E. coli chromosome it proposed five candidates out of 4,319 genes, and no change to the downstream filters could add a sixth.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lesson `39a`.
<!-- END crossref:where -->
