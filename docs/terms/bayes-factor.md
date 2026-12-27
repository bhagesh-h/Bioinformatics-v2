# Bayes factor

<!-- find: bayes factor|bayes factors -->

**In words.** How much better the data fit one explanation than another. Here the two explanations are the two reference sets: the fold change of a guide is read against the density of essential guides and against the density of nonessential guides. The values of all guides of a gene are added up.

**Formula.** $\mathrm{BF}(f) = \log_2 \dfrac{P(f \mid \text{essential})}{P(f \mid \text{nonessential})}$, added over the guides of the gene.

**Example.** In the HAP1 screen one guide at a fold change of minus 8 is worth 24.4 and one at zero is worth minus 2.5. The median core essential gene reaches 50.9, the median nonessential gene minus 27.2.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 13: After a GWAS](../topics/topic-13-after-a-gwas.md), lesson `13b`; [Topic 37: CRISPR screens](../topics/topic-37-crispr-screens.md), lessons `37a`, `37b`, `37c`.
<!-- END crossref:where -->
