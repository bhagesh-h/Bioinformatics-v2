# Convolution

<!-- find: convolution|convolutional -->

**In words.** Sliding a small matrix along a sequence and taking the weighted sum at every offset. For DNA that matrix is a motif, and the output is the score of the motif at every position. Keeping only the largest value is max pooling, which turns a window into one number.

**Example.** Sliding the CTCF profile along one window of 150 bp gives 132 scores. In the strongest peak of chromosomes 20 to 22 two of them stand out, 18.60 and 17.56, while the rest sit near the value of random DNA.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lesson `38b`; [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lessons `39a`, `39c`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40a`; [Topic 43: Microscopy and bioimage analysis](../topics/topic-43-microscopy-and-bioimage-analysis.md), lessons `43a`, `43b`.
<!-- END crossref:where -->
