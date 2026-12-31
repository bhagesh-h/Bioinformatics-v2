# Sequence profile

<!-- find: profile hidden|a profile is|sequence profile|the profile -->

**In words.** A table made from many related sequences. It says for each place which letters fit and which do not. A search with a profile finds more distant relatives than a search with one sequence.

**Formula.** $s_k(a) = \log_2 \dfrac{p_k(a)}{f(a)}$, with $p_k(a)$ how often letter $a$ stands at place $k$ and $f(a)$ how often it stands anywhere.

**Example.** In the globin family one histidine holds the iron. The profile gives this place a high score for H and a low score for everything else.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 19: Single-cell RNA-seq](../topics/topic-19-single-cell-rna-seq.md), lesson `19a`; [Topic 22: Spatial transcriptomics](../topics/topic-22-spatial-transcriptomics.md), lesson `22b`; [Topic 34: Protein sequence and structure](../topics/topic-34-protein-sequence-and-structure.md), lesson `34a`; [Topic 37: CRISPR screens](../topics/topic-37-crispr-screens.md), lesson `37c`; [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lesson `38b`; [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lesson `39b`.
<!-- END crossref:where -->
