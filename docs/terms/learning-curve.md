# Learning curve

<!-- find: learning curve -->

**In words.** The score of the same model trained on more and more examples. A curve that is still rising says that more data would help. A flat curve says that only different features or a different model could.

**Example.** The CTCF word model goes from AUROC 0.671 at 200 training windows to 0.785 at 3,045, and the model with the motif score from 0.728 to 0.895. Both are still rising at the largest training set, so the data run out before the model does.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lesson `38c`.
<!-- END crossref:where -->
