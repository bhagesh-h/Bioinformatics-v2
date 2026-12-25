# Hypergeometric test

<!-- find: hypergeometric|Fisher's exact test|Fisher -->

**In words.** A test for the question: are more genes of a set in our list than chance would give?

**Formula.** $P(X \ge k) = \sum_{i \ge k} \dfrac{\binom{K}{i}\binom{N-K}{n-i}}{\binom{N}{n}}$ with $N$ genes in total, $K$ in the set, $n$ in our list and $k$ in both.

**Example.** $N = 10$, $K = 3$, $n = 3$, all three in the set: $1/\binom{10}{3} = 1/120$.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 3: Read quality control](../topics/topic-3-read-quality-control.md), lesson `03`; [Topic 5: Germline small variants](../topics/topic-5-germline-small-variants.md), lesson `05a`; [Topic 6: Somatic variants and cancer genomes](../topics/topic-6-somatic-variants-and-cancer-genomes.md), lesson `06b`; [Topic 14: Bulk RNA-seq](../topics/topic-14-bulk-rna-seq.md), lesson `14a`; [Topic 17: Translation and RNA-binding proteins](../topics/topic-17-translation-and-rna-binding-proteins.md), lesson `17c`; [Topic 26: DNA methylation](../topics/topic-26-dna-methylation.md), lesson `26b`.
<!-- END crossref:where -->
