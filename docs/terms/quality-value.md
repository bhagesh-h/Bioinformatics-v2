# Quality value

<!-- find: quality value|QV|consensus accuracy -->

**In words.** The same Phred scale applied to a finished sequence rather than to one base: the number of wrong bases per base of the consensus or assembly, on a log scale. QV 30 is one error in a thousand, QV 40 one in ten thousand.

**Formula.** $\mathrm{QV} = -10\log_{10}\!\left(\frac{\text{wrong bases}}{\text{bases compared}}\right)$

**Example.** On one E. coli run: a single read is near QV 14, the majority vote of 44 reads reaches QV 34.90, the Flye assembly QV 37.08, and the same assembly after medaka QV 38.26. Each step is a factor of several in the error rate.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 8: Genome assembly](../topics/topic-8-genome-assembly.md), lesson `08b`; [Topic 28: Amplicon microbiome (16S)](../topics/topic-28-amplicon-microbiome-16s.md), lesson `28a`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lessons `40b`, `40c`; [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lessons `41a`, `41b`.
<!-- END crossref:where -->
