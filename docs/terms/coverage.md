# Coverage

<!-- find: coverage -->

**In words.** How many times a place in the genome was read. Also called depth.

**Formula.** $C = \dfrac{N L}{G}$ for $N$ reads of length $L$ and a genome of $G$ letters. The expected share of places without any read is $e^{-C}$.

**Example.** 100,000 reads of 150 letters and a genome of 5 million letters: $C = 3$. About $e^{-3} = 5$ % of the places have no read.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 2: Sequencing technologies](../topics/topic-2-sequencing-technologies.md), lesson `02`; [Topic 15: Isoforms, splicing and long-read RNA](../topics/topic-15-isoforms-splicing-and-long-read-rna.md), lesson `15a`; [Topic 26: DNA methylation](../topics/topic-26-dna-methylation.md), lesson `26e`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40a`; [Topic 42: Multiplexing and demultiplexing](../topics/topic-42-multiplexing-and-demultiplexing.md), lesson `42b`; [Topic 48: Affinity proteomics: Olink](../topics/topic-48-affinity-proteomics-olink.md), lesson `48c`.
<!-- END crossref:where -->
