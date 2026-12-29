# K-mer spectrum

<!-- find: k-mer spectrum|kmer spectrum|k-mer histogram|multiplicity -->

**In words.** A count of how many distinct words of length k occur once, twice, three times and so on in a set of reads. Sequencing errors make a huge spike at the left, because a wrong base creates words that occur once. The genome makes a bump at the sequencing depth. The valley between them is where the threshold for a solid word belongs.

**Example.** The Illumina run used here has 104,216,296 distinct 21-mers seen exactly once, a peak at multiplicity 54, and its valley at 15. Taking 15 as the threshold leaves 4,561,650 words, close to the 4.64 million positions of the genome, as it should be.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lesson `41b`.
<!-- END crossref:where -->
