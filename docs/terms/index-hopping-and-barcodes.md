# Index hopping and barcodes

<!-- find: barcode|barcodes|index hopping|index swapping|sample index|index read|i7|i5 -->

**In words.** A barcode, also called an index, is a short known sequence placed in the adapter of a library so that reads can be sorted back to their sample after several libraries have been sequenced together. Index hopping is the molecule picking up another sample's index during the run, usually from a free adapter extended during exclusion amplification on a patterned flow cell. The index is then read perfectly and is still wrong.

**Formula.** A library that is a share $f_j$ of the pool ends with a foreign share of about $h(1-f_j)$ of its file, for a hopping rate $h$.

**Example.** Costello et al. measured 0.2 to 6 per cent across library types and instruments, with PCR-free genomes worst at 3.01 per cent on a HiSeq X. In a simulated run of six libraries at 1 per cent, every file held 0.74 to 0.91 per cent foreign reads, the undetermined pile stayed empty and no file changed size. See [[unique-dual-index]] for the only way to remove them and [[mixing-matrix]] for what is left.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 19: Single-cell RNA-seq](../topics/topic-19-single-cell-rna-seq.md), lesson `19a`; [Topic 23: Immune repertoires](../topics/topic-23-immune-repertoires.md), lesson `23a`; [Topic 42: Multiplexing and demultiplexing](../topics/topic-42-multiplexing-and-demultiplexing.md), lessons `42a`, `42b`, `42c`; [Topic 48: Affinity proteomics: Olink](../topics/topic-48-affinity-proteomics-olink.md), lesson `48a`.
<!-- END crossref:where -->
