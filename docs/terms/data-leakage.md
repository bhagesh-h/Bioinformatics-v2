# Leakage

<!-- find: leakage -->

**In words.** Anything from the test samples that reaches the model before it is tested. The model then looks better than it is, because it has already seen part of the answer.

**Example.** Choosing the 500 CpGs that follow age best over all 122 people, and only then splitting into 91 for training and 31 for testing, gives a test error of 1.30 years. Choosing the 500 CpGs on the 91 training people alone gives 2.32 years. The two lists of 500 share 429 CpGs, so almost the same choice, made in the wrong order, hides a year of error.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 26: DNA methylation](../topics/topic-26-dna-methylation.md), lesson `26e`; [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lessons `38a`, `38b`, `38c`.
<!-- END crossref:where -->
