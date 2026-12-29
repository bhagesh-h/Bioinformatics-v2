# Circular consensus

<!-- find: circular consensus|CCS|HiFi|HiFi read|SMRTbell|pass|passes -->

**In words.** A way of reading one molecule many times. The two adapters of the library are hairpins, so the fragment and its adapters form a closed circle called a SMRTbell. A single polymerase copies round that circle for as long as it survives, and each time round is a pass. The read handed to the user is the consensus of the passes, not any single one of them.

**Formula.** $P(\text{consensus wrong}) = \sum_{k > n/2} \binom{n}{k} p^k (1-p)^{n-k}$

**Example.** One pass is over ten per cent wrong, which is worse than a nanopore read. The consensus of enough passes reaches Q30: in this run the median read is 99.88 per cent right, every read maps, and the lowest quality in the file is exactly Q20 because reads below it are discarded.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 2: Sequencing technologies](../topics/topic-2-sequencing-technologies.md), lesson `02`; [Topic 12: Genome-wide association studies](../topics/topic-12-genome-wide-association-studies.md), lesson `12b`; [Topic 21: Single-cell multimodal data](../topics/topic-21-single-cell-multimodal-data.md), lesson `21b`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40c`; [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lessons `41a`, `41b`.
<!-- END crossref:where -->
