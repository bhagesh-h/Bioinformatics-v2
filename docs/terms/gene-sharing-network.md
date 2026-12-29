# Gene-sharing network

<!-- find: gene-sharing network|gene sharing network|shared protein clusters|protein clusters -->

**In words.** A way to group genomes without naming them. Every protein is put into a cluster with the proteins it resembles, and two genomes are joined when they share enough clusters. The groups that come out are used in place of families where the taxonomy has nothing to offer.

**Formula.** $J(i, j) = \dfrac{|C_i \cap C_j|}{|C_i \cup C_j|}$, with $C_i$ the clusters sequence $i$ touches.

**Example.** 676 proteins of ten viral sequences fall into 616 clusters. Lambda shares 8 clusters with the DLP12 prophage and 2 to 5 with the other four, T7 shares none with anything, and the taxonomy had put nine of the ten in one undivided class.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lesson `39c`.
<!-- END crossref:where -->
