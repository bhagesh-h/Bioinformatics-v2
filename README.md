# Bioinformatics, one method at a time

Lessons for the analysis of sequencing, proteomics and imaging data. Each lesson explains the biology and the mathematics in simple words, runs the analysis on open data, and checks the result against something that is known. Each step names the paper or protocol it comes from.

The full plan, with all modules and papers, is in [todo.md](todo.md).

## How to run a lesson

You need Linux, Docker and an internet connection. Example for lesson 14b:

```bash
export GOLDSTANDARD_DATA=$HOME/course_data        # where the open data go
mkdir -p "$GOLDSTANDARD_DATA"
env/build.sh r                                    # the shared image with the tools
docker build -t goldstandard/m14-r:1.0 -f modules/14_bulk_rnaseq/Dockerfile.r modules/14_bulk_rnaseq
DATA_RW=1 tools/render.sh m14-r modules/14_bulk_rnaseq/14b_counts_to_results.Rmd
```

The exact commands stand at the top of each lesson. A lesson downloads its own data and checks them. By default it uses at most 4 cores and 12 GB of memory.

To read a lesson without running it, download its HTML page and open it in a browser. Everything is inside this one file.

## Lessons

66 lessons are written. All work happens on the branch `dev`, which always holds every finished lesson. `main` is updated from `dev` from time to time.

| Lesson | Module | Title | Language | HTML |
|---|---|---|---|---|
| 01 | Reproducible workflows | [Reproducible workflows](modules/01_reproducible_workflows/01_reproducible_workflows.ipynb) | Python | [page](modules/01_reproducible_workflows/01_reproducible_workflows.html) |
| 02 | Sequencing technologies | [Sequencing technologies](modules/02_sequencing_technologies/02_sequencing_technologies.ipynb) | Python | [page](modules/02_sequencing_technologies/02_sequencing_technologies.html) |
| 03 | Read quality control | [Read quality control](modules/03_read_quality_control/03_read_quality_control.ipynb) | Python | [page](modules/03_read_quality_control/03_read_quality_control.html) |
| 04 | Sequence alignment | [Sequence alignment](modules/04_sequence_alignment/04_sequence_alignment.ipynb) | Python | [page](modules/04_sequence_alignment/04_sequence_alignment.html) |
| 05a | Germline small variants | [Germline small variants: from reads to calls](modules/05_germline_variants/05a_from_reads_to_calls.ipynb) | Python | [page](modules/05_germline_variants/05a_from_reads_to_calls.html) |
| 05b | Germline small variants | [Germline small variants: a family, and what a variant means](modules/05_germline_variants/05b_family_and_meaning.ipynb) | Python | [page](modules/05_germline_variants/05b_family_and_meaning.html) |
| 06a | Somatic variants and cancer genomes | [Somatic variants: finding the mutations of a tumour](modules/06_somatic_variants/06a_finding_somatic_mutations.ipynb) | Python | [page](modules/06_somatic_variants/06a_finding_somatic_mutations.html) |
| 06b | Somatic variants and cancer genomes | [Somatic variants: what caused the mutations, and which genes matter](modules/06_somatic_variants/06b_signatures_and_cohorts.ipynb) | Python | [page](modules/06_somatic_variants/06b_signatures_and_cohorts.html) |
| 07a | Structural and copy-number variants | [Structural variants: finding changes that are longer than a read](modules/07_structural_variants/07a_finding_structural_variants.ipynb) | Python | [page](modules/07_structural_variants/07a_finding_structural_variants.html) |
| 07b | Structural and copy-number variants | [Structural variants: when are two the same, how common are they, what do they do?](modules/07_structural_variants/07b_comparing_and_interpreting.ipynb) | Python | [page](modules/07_structural_variants/07b_comparing_and_interpreting.html) |
| 08a | Genome assembly | [Genome assembly: why is it hard?](modules/08_genome_assembly/08a_why_assembly_is_hard.ipynb) | Python | [page](modules/08_genome_assembly/08a_why_assembly_is_hard.html) |
| 08b | Genome assembly | [Three real assemblies, and how to judge them](modules/08_genome_assembly/08b_three_assemblies.ipynb) | Python | [page](modules/08_genome_assembly/08b_three_assemblies.html) |
| 09a | Genome annotation | [Where are the genes? A gene finder for bacteria](modules/09_genome_annotation/09a_finding_genes_in_bacteria.ipynb) | Python | [page](modules/09_genome_annotation/09a_finding_genes_in_bacteria.html) |
| 09b | Genome annotation | [What do the genes do? Names from relatives](modules/09_genome_annotation/09b_names_for_genes.ipynb) | Python | [page](modules/09_genome_annotation/09b_names_for_genes.html) |
| 09c | Genome annotation | [Genes with introns: finding human genes](modules/09_genome_annotation/09c_genes_with_introns.ipynb) | Python | [page](modules/09_genome_annotation/09c_genes_with_introns.html) |
| 10a | Phylogenetics | [From sequences to a tree](modules/10_phylogenetics/10a_from_sequences_to_a_tree.ipynb) | Python | [page](modules/10_phylogenetics/10a_from_sequences_to_a_tree.html) |
| 10b | Phylogenetics | [Which tree is right, and how sure are we?](modules/10_phylogenetics/10b_which_tree_is_right.ipynb) | Python | [page](modules/10_phylogenetics/10b_which_tree_is_right.html) |
| 11a | Population genetics | [Diversity: what chance and history do to genomes](modules/11_population_genetics/11a_diversity_and_the_coalescent.ipynb) | Python | [page](modules/11_population_genetics/11a_diversity_and_the_coalescent.html) |
| 11b | Population genetics | [Structure: groups, mixtures and what a bar plot cannot tell](modules/11_population_genetics/11b_structure_and_ancestry.ipynb) | Python | [page](modules/11_population_genetics/11b_structure_and_ancestry.html) |
| 12a | Genome-wide association studies | [Genome-wide association: is the data good enough?](modules/12_gwas/12a_quality_control.ipynb) | Python | [page](modules/12_gwas/12a_quality_control.html) |
| 12b | Genome-wide association studies | [Genome-wide association: which variants go with the trait?](modules/12_gwas/12b_association.ipynb) | Python | [page](modules/12_gwas/12b_association.html) |
| 12c | Genome-wide association studies | [Imputation and meta-analysis: more variants, more people](modules/12_gwas/12c_imputation_and_meta_analysis.ipynb) | Python | [page](modules/12_gwas/12c_imputation_and_meta_analysis.html) |
| 13a | After a GWAS | [After a GWAS: is the signal real, and can it predict?](modules/13_post_gwas/13a_ld_scores_and_polygenic_scores.Rmd) | R | [page](modules/13_post_gwas/13a_ld_scores_and_polygenic_scores.html) |
| 13b | After a GWAS | [From a region to a variant and a gene](modules/13_post_gwas/13b_fine_mapping_and_colocalisation.Rmd) | R | [page](modules/13_post_gwas/13b_fine_mapping_and_colocalisation.html) |
| 13c | After a GWAS | [Mendelian randomisation: does LDL cause heart disease?](modules/13_post_gwas/13c_mendelian_randomisation.Rmd) | R | [page](modules/13_post_gwas/13c_mendelian_randomisation.html) |
| 14a | Bulk RNA-seq | [Bulk RNA-seq, part A: from reads to a count matrix](modules/14_bulk_rnaseq/14a_reads_to_counts.ipynb) | Python | [page](modules/14_bulk_rnaseq/14a_reads_to_counts.html) |
| 14b | Bulk RNA-seq | [Bulk RNA-seq, part B: from counts to differentially expressed genes](modules/14_bulk_rnaseq/14b_counts_to_results.Rmd) | R | [page](modules/14_bulk_rnaseq/14b_counts_to_results.html) |
| 15a | Isoforms, splicing and long-read RNA | [Isoforms, part A: which versions of a gene are there, and how much of each?](modules/15_isoforms_and_splicing/15a_find_and_count_isoforms.ipynb) | Python | [page](modules/15_isoforms_and_splicing/15a_find_and_count_isoforms.html) |
| 15b | Isoforms, splicing and long-read RNA | [Isoforms, part B: do the shares change?](modules/15_isoforms_and_splicing/15b_do_the_shares_change.Rmd) | R | [page](modules/15_isoforms_and_splicing/15b_do_the_shares_change.html) |
| 16a | Small RNA | [MicroRNAs: from short reads to genes](modules/16_small_rna/16a_from_reads_to_micrornas.ipynb) | Python | [page](modules/16_small_rna/16a_from_reads_to_micrornas.html) |
| 16b | Small RNA | [What does a microRNA do to its target genes?](modules/16_small_rna/16b_targets_and_seeds.ipynb) | Python | [page](modules/16_small_rna/16b_targets_and_seeds.html) |
| 16c | Small RNA | [Can you trust the counts? Small RNA measured with a known answer](modules/16_small_rna/16c_counts_with_a_known_answer.Rmd) | R | [page](modules/16_small_rna/16c_counts_with_a_known_answer.html) |
| 17a | Translation and RNA-binding proteins | [Ribosome profiling: where exactly are the ribosomes?](modules/17_translation_and_rna_binding/17a_ribosome_footprints.Rmd) | R | [page](modules/17_translation_and_rna_binding/17a_ribosome_footprints.html) |
| 17b | Translation and RNA-binding proteins | [Translation efficiency: which genes are read more, and which less?](modules/17_translation_and_rna_binding/17b_translation_efficiency.Rmd) | R | [page](modules/17_translation_and_rna_binding/17b_translation_efficiency.html) |
| 17c | Translation and RNA-binding proteins | [Proteins on RNA: where do they sit, and what do they read?](modules/17_translation_and_rna_binding/17c_proteins_on_rna.Rmd) | R | [page](modules/17_translation_and_rna_binding/17c_proteins_on_rna.html) |
| 18 | Microarrays | [Microarrays: from CEL files to a list of genes](modules/18_microarrays/18_microarrays.Rmd) | R | [page](modules/18_microarrays/18_microarrays.html) |
| 19a | Single-cell RNA-seq | [Single-cell RNA-seq, part A: from droplets to named cell types](modules/19_single_cell_rnaseq/19a_droplets_to_cell_types.ipynb) | Python | [page](modules/19_single_cell_rnaseq/19a_droplets_to_cell_types.html) |
| 19b | Single-cell RNA-seq | [Single-cell RNA-seq, part B: comparing people and conditions](modules/19_single_cell_rnaseq/19b_compare_conditions.ipynb) | Python | [page](modules/19_single_cell_rnaseq/19b_compare_conditions.html) |
| 20 | Trajectories and RNA velocity | [Trajectories and RNA velocity](modules/20_trajectories_and_velocity/20_trajectories_and_velocity.ipynb) | Python | [page](modules/20_trajectories_and_velocity/20_trajectories_and_velocity.html) |
| 21a | Single-cell multimodal data | [RNA and protein in the same cell (CITE-seq)](modules/21_single_cell_multimodal/21a_rna_and_protein.ipynb) | Python | [page](modules/21_single_cell_multimodal/21a_rna_and_protein.html) |
| 21b | Single-cell multimodal data | [RNA and open chromatin in the same cell (multiome)](modules/21_single_cell_multimodal/21b_rna_and_chromatin.ipynb) | Python | [page](modules/21_single_cell_multimodal/21b_rna_and_chromatin.html) |
| 22a | Spatial transcriptomics | [Spatial transcriptomics: genes and regions in a tissue](modules/22_spatial_transcriptomics/22a_genes_and_regions.ipynb) | Python | [page](modules/22_spatial_transcriptomics/22a_genes_and_regions.html) |
| 22b | Spatial transcriptomics | [Which cells are in a spot? (deconvolution)](modules/22_spatial_transcriptomics/22b_cells_in_a_spot.ipynb) | Python | [page](modules/22_spatial_transcriptomics/22b_cells_in_a_spot.html) |
| 24a | ChIP-seq, CUT&RUN and CUT&Tag | [ChIP-seq: from reads to peaks](modules/24_chipseq_cutandrun_cutandtag/24a_chipseq_from_reads_to_peaks.ipynb) | Python | [page](modules/24_chipseq_cutandrun_cutandtag/24a_chipseq_from_reads_to_peaks.html) |
| 24b | ChIP-seq, CUT&RUN and CUT&Tag | [CUT&RUN and CUT&Tag: peaks when there is almost no background](modules/24_chipseq_cutandrun_cutandtag/24b_cutandrun.ipynb) | Python | [page](modules/24_chipseq_cutandrun_cutandtag/24b_cutandrun.html) |
| 24c | ChIP-seq, CUT&RUN and CUT&Tag | [Does a protein bind differently? Differential binding](modules/24_chipseq_cutandrun_cutandtag/24c_differential_binding.Rmd) | R | [page](modules/24_chipseq_cutandrun_cutandtag/24c_differential_binding.html) |
| 25a | ATAC-seq | [ATAC-seq: from reads to open chromatin](modules/25_atacseq/25a_atacseq_from_reads_to_peaks.ipynb) | Python | [page](modules/25_atacseq/25a_atacseq_from_reads_to_peaks.html) |
| 25b | ATAC-seq | [ATAC-seq: footprints of proteins](modules/25_atacseq/25b_footprints.ipynb) | Python | [page](modules/25_atacseq/25b_footprints.html) |
| 25c | ATAC-seq | [ATAC-seq: what opens and closes? Comparing conditions](modules/25_atacseq/25c_differential_accessibility.Rmd) | R | [page](modules/25_atacseq/25c_differential_accessibility.html) |
| 26a | DNA methylation | [DNA methylation: from bisulfite reads to methylation calls](modules/26_dna_methylation/26a_from_bisulfite_reads_to_calls.ipynb) | Python | [page](modules/26_dna_methylation/26a_from_bisulfite_reads_to_calls.html) |
| 26b | DNA methylation | [DNA methylation: from whole genomes to changed regions](modules/26_dna_methylation/26b_differentially_methylated_regions.Rmd) | R | [page](modules/26_dna_methylation/26b_differentially_methylated_regions.html) |
| 26c | DNA methylation | [DNA methylation: arrays](modules/26_dna_methylation/26c_arrays.Rmd) | R | [page](modules/26_dna_methylation/26c_arrays.html) |
| 26d | DNA methylation | [DNA methylation: mixed cells and the epigenetic clock](modules/26_dna_methylation/26d_cell_mixtures_and_clock.Rmd) | R | [page](modules/26_dna_methylation/26d_cell_mixtures_and_clock.html) |
| 27a | Hi-C and the 3D genome | [Hi-C: from reads to a contact map](modules/27_hic_3d_genome/27a_from_reads_to_a_contact_map.ipynb) | Python | [page](modules/27_hic_3d_genome/27a_from_reads_to_a_contact_map.html) |
| 27b | Hi-C and the 3D genome | [Reading a contact map: distance, compartments and domains](modules/27_hic_3d_genome/27b_distance_compartments_domains.ipynb) | Python | [page](modules/27_hic_3d_genome/27b_distance_compartments_domains.html) |
| 27c | Hi-C and the 3D genome | [Loops, CTCF, and how the cell makes them](modules/27_hic_3d_genome/27c_loops_and_loop_extrusion.ipynb) | Python | [page](modules/27_hic_3d_genome/27c_loops_and_loop_extrusion.html) |
| 28a | Amplicon microbiome (16S) | [Which bacteria are there? From 16S reads to exact sequences](modules/28_amplicon_microbiome/28a_reads_to_sequence_variants.Rmd) | R | [page](modules/28_amplicon_microbiome/28a_reads_to_sequence_variants.html) |
| 28b | Amplicon microbiome (16S) | [Which bacteria changed? Comparing samples without being fooled by shares](modules/28_amplicon_microbiome/28b_comparing_samples.Rmd) | R | [page](modules/28_amplicon_microbiome/28b_comparing_samples.html) |
| 28c | Amplicon microbiome (16S) | [Is it in the sample or in the kit? Finding contamination](modules/28_amplicon_microbiome/28c_contamination.Rmd) | R | [page](modules/28_amplicon_microbiome/28c_contamination.html) |
| 29a | Shotgun metagenomics | [Who is there? Naming the reads of a mixture](modules/29_shotgun_metagenomics/29a_who_is_there.ipynb) | Python | [page](modules/29_shotgun_metagenomics/29a_who_is_there.html) |
| 31a | Proteomics | [From spectra to peptides](modules/31_proteomics/31a_spectra_to_peptides.Rmd) | R | [page](modules/31_proteomics/31a_spectra_to_peptides.html) |
| 31b | Proteomics | [From peptides to proteins that change](modules/31_proteomics/31b_peptides_to_proteins.Rmd) | R | [page](modules/31_proteomics/31b_peptides_to_proteins.html) |
| 31c | Proteomics | [DIA: break everything, sort it out later](modules/31_proteomics/31c_dia.Rmd) | R | [page](modules/31_proteomics/31c_dia.html) |
| 35 | Functional enrichment | [Functional enrichment: what do the changed genes have in common?](modules/35_functional_enrichment/35_functional_enrichment.Rmd) | R | [page](modules/35_functional_enrichment/35_functional_enrichment.html) |
| 48a | Affinity proteomics: Olink | [Olink: from barcode reads to NPX](modules/48_affinity_proteomics/48a_from_barcode_reads_to_npx.Rmd) | R | [page](modules/48_affinity_proteomics/48a_from_barcode_reads_to_npx.html) |
| 48b | Affinity proteomics: Olink | [Plasma proteins in COVID-19: Olink in real patients](modules/48_affinity_proteomics/48b_covid_plasma.Rmd) | R | [page](modules/48_affinity_proteomics/48b_covid_plasma.html) |

## Folders

| Folder | What is inside |
|---|---|
| `modules/` | the lessons, their Dockerfiles and the figures they show |
| `env/` | the lists of tools for the shared Docker images |
| `tools/` | scripts that run and render the lessons and build the paper list |
| `papers/` | the list of papers with DOI, and the plan of all modules. The papers themselves are not here. |
| `data/` | the list of data sets with source and licence. The data themselves are not here. |

## Figures from papers

Figures taken from papers keep the licence of their paper (CC BY, CC BY-NC or CC0). Source, DOI and licence stand below each figure and in [papers/figures.tsv](papers/figures.tsv).
