# Target and decoy

<!-- find: decoy|decoys -->

**In words.** A trick to count false results. We also search in sequences that cannot exist, for example reversed proteins. Hits there are false for sure, and among the real sequences there are about as many false ones.

**Formula.** $\text{FDR} \approx \dfrac{\text{decoy hits}}{\text{target hits}}$

**Example.** 1,000 target hits and 10 decoy hits above a limit: about 1 % are false.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 14: Bulk RNA-seq](../topics/topic-14-bulk-rna-seq.md), lesson `14a`; [Topic 31: Proteomics](../topics/topic-31-proteomics.md), lessons `31a`, `31b`, `31c`; [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lesson `39c`.
<!-- END crossref:where -->
