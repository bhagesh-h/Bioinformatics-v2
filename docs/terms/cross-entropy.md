# Cross-entropy

<!-- find: cross-entropy|cross entropy -->

**In words.** The loss a classifier is fitted on. For every example it takes the chance the model gave to the label that is true and adds the negative logarithm of it. A confident wrong answer costs a great deal, a confident right answer almost nothing.

**Formula.** $-\sum_i \left[ y_i \log p_i + (1 - y_i) \log (1 - p_i) \right]$

**Example.** Fitting the word model means making this sum as small as possible over 3,045 windows, with a penalty that keeps the 2,080 weights small.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lesson `38a`.
<!-- END crossref:where -->
