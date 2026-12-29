# Precision and recall

<!-- find: precision|recall|sensitivity -->

**In words.** Two numbers for the quality of a list. Precision: which share of the list is right? Recall (also: sensitivity): which share of the true things is in the list?

**Formula.** $\text{precision} = \dfrac{TP}{TP + FP}$, $\text{recall} = \dfrac{TP}{TP + FN}$, with TP right results, FP false results, FN missed results.

**Example.** 100 true variants. The list has 90 entries, 80 are right. Precision $80/90 = 0.89$, recall $80/100 = 0.8$.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 5: Germline small variants](../topics/topic-5-germline-small-variants.md), lesson `05a`; [Topic 6: Somatic variants and cancer genomes](../topics/topic-6-somatic-variants-and-cancer-genomes.md), lesson `06a`; [Topic 9: Genome annotation](../topics/topic-9-genome-annotation.md), lesson `09a`; [Topic 37: CRISPR screens](../topics/topic-37-crispr-screens.md), lesson `37b`; [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lessons `38a`, `38b`.
<!-- END crossref:where -->
