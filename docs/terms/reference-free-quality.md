# Reference-free quality

<!-- find: reference-free|reference free quality|merqury|assembly-only k-mers -->

**In words.** A quality value for an assembly computed without any reference: every word of length k in the assembly that appears in no read from the same DNA is counted as an error, and the share is turned back into a per-base rate. It catches the errors a reference comparison would blame on strain differences, and it costs one independent read set.

**Formula.** $\mathrm{QV} = -10\log_{10}\left(1 - (K_{\text{shared}}/K_{\text{asm}})^{1/k}\right)$

**Example.** Merqury found 215 of the 4,642,479 21-mers of the HiFi assembly in no short read, giving QV 56.57. The same assembly against the published genome gave QV 60.65, where all four apparent errors turned out to be real differences of the strain.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 8: Genome assembly](../topics/topic-8-genome-assembly.md), lesson `08b`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40c`; [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lesson `41b`.
<!-- END crossref:where -->
