# Meta-analysis

<!-- find: meta-analysis -->

**In words.** Joining the results of several studies. More precise studies get more weight.

**Formula.** $\hat{b} = \dfrac{\sum_i w_i b_i}{\sum_i w_i}$ with $w_i = 1/\text{SE}_i^2$

**Example.** Effects 0.2 (SE 0.1) and 0.5 (SE 0.2): weights 100 and 25, so $\hat{b} = (20 + 12.5)/125 = 0.26$.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 12: Genome-wide association studies](../topics/topic-12-genome-wide-association-studies.md), lesson `12c`.
<!-- END crossref:where -->
