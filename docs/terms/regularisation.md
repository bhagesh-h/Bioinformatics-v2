# Regularisation

<!-- find: regularisation|ridge penalty|penalty term -->

**In words.** A term added to the loss that punishes large weights, so that the fit cannot follow every detail of the training data. How hard it punishes is a knob, and the knob has to be set on data that is not the test set.

**Formula.** $\min_{w,b} \; \tfrac{1}{2}\lVert w \rVert^2 + C \sum_i \ell_i$, with a small $C$ meaning a hard penalty.

**Example.** With 2,080 features and 3,045 windows the penalty matters: the six settings tried in lesson 38b give AUROC between 0.870 and 0.895 on the test chromosome. The setting chosen on a validation chromosome was also the best one there.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lesson `38a`.
<!-- END crossref:where -->
