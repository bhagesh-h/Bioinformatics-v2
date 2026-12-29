# Logistic regression

<!-- find: logistic regression -->

**In words.** A model that turns a weighted sum of the features into a chance between zero and one. The weights are chosen to make the labels of the training data as likely as possible. It is the simplest model that gives a score rather than a yes or no, and it is the baseline a new model has to beat.

**Formula.** $\Pr(y = 1 \mid x) = \dfrac{1}{1 + e^{-(w^{\top} x + b)}}$

**Example.** Over 2,080 counts of six-letter words the model separates CTCF peak windows from windows matched for GC content with an AUROC of 0.785 on a held out chromosome.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 12: Genome-wide association studies](../topics/topic-12-genome-wide-association-studies.md), lesson `12a`; [Topic 33: Cytometry](../topics/topic-33-cytometry.md), lesson `33c`; [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lessons `38a`, `38c`.
<!-- END crossref:where -->
