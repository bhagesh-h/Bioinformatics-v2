# Base quality

<!-- find: base quality|quality score|quality scores|Phred -->

**In words.** How sure the machine is about one letter, as a whole number. Higher is better.

**Formula.** $Q = -10 \log_{10} p$, where $p$ is the probability that the letter is wrong.

**Example.** $Q = 30$ means $p = 10^{-3}$: one wrong letter in 1,000.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 3: Read quality control](../topics/topic-3-read-quality-control.md), lesson `03`; [Topic 5: Germline small variants](../topics/topic-5-germline-small-variants.md), lesson `05a`; [Topic 25: ATAC-seq](../topics/topic-25-atac-seq.md), lesson `25a`; [Topic 37: CRISPR screens](../topics/topic-37-crispr-screens.md), lesson `37b`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40a`; [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lesson `41a`.
<!-- END crossref:where -->
