# Completeness and contamination

<!-- find: completeness|contamination -->

**In words.** Two numbers for the quality of a genome. Completeness: the share of the genes that must be there and are found. Contamination: material from something else, for example genes twice that should be there once.

**Formula.** $\text{completeness} = \dfrac{\text{marker genes found}}{\text{all marker genes}}$

**Example.** 95 of 100 marker genes are found, and 3 of them twice. Completeness 95 %, contamination 3 %.

**For viruses this does not work.** No gene is in every virus, so there is no set of markers to count. CheckV compares the length of the viral part of a contig with the length of the closest complete genome in its collection instead, and contamination is the share of the contig it judges to be host. A prophage of E. coli K-12 comes out as 16 to 42 per cent of a genome, and two of five still hold 52 and 38 per cent host DNA.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 6: Somatic variants and cancer genomes](../topics/topic-6-somatic-variants-and-cancer-genomes.md), lesson `06a`; [Topic 8: Genome assembly](../topics/topic-8-genome-assembly.md), lesson `08b`; [Topic 28: Amplicon microbiome (16S)](../topics/topic-28-amplicon-microbiome-16s.md), lesson `28c`; [Topic 29: Shotgun metagenomics](../topics/topic-29-shotgun-metagenomics.md), lesson `29b`; [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lessons `39a`, `39b`.
<!-- END crossref:where -->
