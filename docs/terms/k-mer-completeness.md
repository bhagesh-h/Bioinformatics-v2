# K-mer completeness

<!-- find: k-mer completeness|kmer completeness|completeness of an assembly -->

**In words.** The share of the words of length k that are solidly present in a set of reads and also present in an assembly. It measures what the assembly left out, and it needs no reference, only reads from the same DNA that were not used to build it.

**Formula.** $\text{completeness} = |K_{\text{reads}} \cap K_{\text{asm}}| \,/\, |K_{\text{reads}}|$

**Example.** Short reads of E. coli gave 4,561,650 distinct 21-mers above the threshold, of which 4,540,375 are in the HiFi assembly, so completeness is 99.53 per cent. The missing half per cent is mostly sequence the other culture has and this one does not.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40c`.
<!-- END crossref:where -->
