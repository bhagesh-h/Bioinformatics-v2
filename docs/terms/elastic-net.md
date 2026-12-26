# Elastic net

<!-- find: elastic net|lasso -->

**In words.** A way to fit a straight-line model when there are far more measurements per sample than samples. A penalty is added to the usual sum of squares, and it pushes most of the weights to exactly zero, so the fit also chooses which measurements to use.

**Formula.** $\min_{b} \frac{1}{2n}\sum_j\left(y_j - b_0 - \sum_i b_i x_{ij}\right)^2 + \lambda\left(\alpha\sum_i |b_i| + \frac{1-\alpha}{2}\sum_i b_i^2\right)$. With $\alpha = 1$ only the absolute weights are penalised, which is the lasso, and with $\alpha = 0$ only the squares, which is ridge regression.

**Example.** 20,000 CpGs and 91 people, $\alpha = 0.5$, and $\lambda$ picked by ten-fold cross-validation. The fit keeps 98 CpGs and sets the other 19,902 weights to zero.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 26: DNA methylation](../topics/topic-26-dna-methylation.md), lesson `26e`; [Topic 48: Affinity proteomics: Olink](../topics/topic-48-affinity-proteomics-olink.md), lesson `48c`.
<!-- END crossref:where -->
