# Choosing a method

## From the question to the lesson

Cover the right-hand columns and decide first, then compare. The numbers are
lesson numbers.

| Situation | Method | Lesson |
|---|---|---|
| New reads: are they good, must they be trimmed? | FastQC, fastp | 03 |
| Which letters differ from the reference? | align, then a variant caller | 04, 05a |
| Is a new mutation in the child real? | call the family together | 05b |
| Which mutations are only in the tumour? | tumour and normal sample together | 06a |
| A piece of several hundred letters is lost | split and distant read pairs, or long reads | 07a |
| No reference genome | assembly, better with long reads | 08a, 08b |
| Where are the genes, and what do they do? | gene finder, then relatives with a known function | 09a, 09b, 09c |
| Who is related to whom? | orthologues, alignment, a tree with a model | 10a, 10b |
| Which variants go with a trait? | GWAS after quality control | 12a, 12b |
| A GWAS region: which variant, which gene? | fine-mapping, colocalisation | 13b |
| Which genes change between two conditions? | RNA-seq, counts, DESeq2 | 14a, 14b |
| Does the mixture of isoforms change? | exon or transcript usage, long reads | 15a, 15b |
| Thousands of changed genes | enrichment with the right background | 35 |
| Is a gene read more often into protein? | ribosome profiling and RNA-seq together | 17a, 17b |
| Which cell types are there? | single-cell RNA-seq | 19a |
| What changes in each cell type between people? | add up the cells per person, then test | 19b |
| Where in the tissue? | spatial transcriptomics | 22a, 22b |
| Where does a protein sit on the DNA? | ChIP-seq, or CUT&RUN with few cells | 24a, 24b |
| Which DNA is open? | ATAC-seq | 25a, 25c |
| Methylation of the whole genome, few samples | bisulfite sequencing, regions | 26a, 26b |
| Methylation of many people | array | 26c, 26d |
| Which places of the genome touch each other? | Hi-C | 27a, 27b, 27c |
| Which bacteria, many samples, low cost | 16S gene | 28a, 28b |
| Which species, and their whole genomes | shotgun metagenomics | 29a |
| Which proteins are there, and which change? | mass spectrometry | 31a, 31b, 31c |
| Proteins in a drop of plasma | Olink | 48a, 48b |

## Before you start: four questions

1. **What is the independent sample?** People, animals or cultures, not cells and
   not reads.
2. **What do I compare with?** A control, an input, a normal sample, an empty tube.
3. **How will I notice a wrong result?** A known mixture, a known sample, or a
   second method.
4. **Is everything mixed well over the days and plates?** If all patients are on
   one plate, no program can repair it.
