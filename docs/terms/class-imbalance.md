# Class imbalance

<!-- find: class imbalance|unbalanced classes|balance of the test -->

**In words.** The case where one class is much rarer than the other. The AUROC does not notice, because it is a statement about pairs. The AUPRC falls, because every added negative can become a false positive. A score that looks useful at one negative per positive can be useless at the rate of the real genome.

**Example.** The same CTCF model on chromosome 22 gives an AUROC of 0.813, 0.806 and 0.807 at one, five and twenty negatives per positive, while its AUPRC falls from 0.795 to 0.482 to 0.214. In the genome itself about one window of 150 bp in 353 touches a peak.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lesson `38a`.
<!-- END crossref:where -->
