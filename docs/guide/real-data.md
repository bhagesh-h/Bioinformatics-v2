# Real data

Every lesson works with real, open data. Where possible, we choose data with a
known answer: a sample that many laboratories have measured, a mixture of known
species, or molecules that were added in known amounts. Then we can say how good a
result is, not only what it looks like.

Some lessons also use small made-up examples, to show how a method works, and
planted changes in real data, to test it. The text always says so.

**The data are not in this repository.** Each lesson downloads what it needs, once,
and checks the files. Often it takes only a part: one chromosome, or the first
million reads. The lesson says which part.

<!-- BEGIN crossref:data -->
| Data | Used in topic | Where from | Licence |
|---|---|---|---|
| E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514 | 2, 8, 41 | SRA SRR10971019 (PRJNA603343) | INSDC open data |
| E. coli K-12, Illumina MiSeq paired reads, complete run | 1, 2, 3, 4, 8, 41 | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | 2, 3, 4, 8, 9, 39, 40, 41 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Single chromosomes of GRCh38 for the region-sized human examples | 5, 6, 7, 9, 17, 24, 25, 38, 47, 49 | UCSC hg38 | public domain (UCSC) |
| HG002, HG003, HG004: Illumina reads, truth sets and difficult regions for chr20:10-13 Mb, cut out of the remote files by the lesson | 5 | GIAB NIST HiSeq 60x, NISTv4.2.1, stratifications v3.6; ClinVar; gnomAD v4.1 | public domain (NIST, NCBI); gnomAD open |
| HG002, both ends of chr20: PacBio HiFi Revio (48x), Illumina NovaSeq (30x), the draft T2T-Q100 structural variant benchmark, and the gnomAD-SV v4.1 list of chr20 | 7 | GIAB defrabb V0.020 | public domain (NIST) |
| Tumour line HCC1395 and matched normal HCC1395BL, WGS, region chr20:31.5-50 Mb, with the consensus truth set | 6, 7 | SEQC2 (PRJNA489865) | public domain (NCBI) |
| Counts of 96 mutation types for 507 cancer genomes, and the COSMIC signatures | 6 | Sanger Institute FTP; COSMIC v3.4 | free download, see source |
| Mutations of 193 patients with acute myeloid leukaemia | 6 | maftools example file | open (MIT package) |
| Alignment of 29 genes from 16 vertebrates: where do turtles belong? | 10 | IQ-TREE workshop | open, see source |
| Chromosome 22 genotypes of 2,504 people from 26 populations | 11, 12 | 1000 Genomes 20130502 | open (IGSR) |
| HapMap 3 genotypes with a simulated phenotype, the data of the GWAS tutorial | 12 | github MareesAT/GWA_tutorial | open, see repository |
| Summary statistics for LDL cholesterol, HDL cholesterol and triglycerides, and the gene positions of RefSeq Select on hg19 (UCSC) | 12, 13 | GLGC 2013 joint GWAS | open for research |
| Summary statistics for coronary artery disease, 122,733 patients and 424,528 others | 13 | GWAS Catalog GCST005194 | open, see source |
| LD scores of European 1000 Genomes samples | 13 | Zenodo 8182036 | open, see source |
| Genotypes of chromosome 1, 109.3 to 110.5 Mb, and the liver eQTL results of the same region | 13 | 1000 Genomes; eQTL Catalogue QTD000266 | open, see source |
| Gene counts, airway smooth muscle cells of four donors, with and without dexamethasone | 14, 35 | GEO GSE52778, Bioconductor airway | open (GEO) |
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | 3, 9, 14, 42 | genomedata.org rnaseq-tutorial | open, see source |
| Sequin spike-ins with known isoforms and amounts (mixtures V1 and V2), nanopore and Illumina reads, 40 % and 10 % of the reads. The pasilla exon counts of part B come with the Bioconductor package | 15 | SG-NEx, AWS open data sg-nex-data | open (AWS open data) |
| C. elegans small RNA reads and one genome cluster, the miRDeep2 tutorial | 16 | github rajewsky-lab/mirdeep2 | GPL-3 |
| Mouse ribosome footprints in transcript coordinates | 17 | riboWaltz package | MIT |
| Affymetrix arrays, inflamed and non-inflamed colon of the same patients | 18 | ArrayExpress E-MTAB-2967 | open (EBI) |
| 2,700 blood cells of one donor | 19 | 10x Genomics pbmc3k | CC BY 4.0 (10x) |
| Blood cells of eight patients with and without interferon beta | 19 | GEO GSE96583, Bioconductor muscData | open (GEO) |
| Mouse pancreas development with spliced and unspliced counts | 20 | GEO GSE132188 (scVelo notebooks) | open (GEO) |
| RNA and 32 surface proteins in the same blood cells | 21 | 10x Genomics 5k_pbmc_protein_v3 | CC BY 4.0 (10x) |
| Visium section of human prefrontal cortex with hand-drawn layers | 22 | spatialLIBD 151673 | open, see source |
| 3,000 T cells of 14 patients with cancer: gene expression, cell state, tissue and the receptor chains | 23 | GEO GSE139555 (scirpy example) | open (GEO) |
| CTCF ChIP-seq, two replicates and input, chr20-22 | 24, 25, 38, 47 | ENCODE ENCSR000DZN, control ENCSR000EYX | open (ENCODE) |
| ATAC-seq of 50,000 GM12878 cells, enriched for chr22 | 25 | SRA SRR891268, Zenodo 3862793 | CC BY 4.0 (Zenodo) |
| 450k arrays of sorted T cells of three donors | 26 | GEO GSE49667, Bioconductor methylationArrayAnalysis | open (GEO) |
| 10,000 bisulfite reads for a quick alignment test | 26 | github FelixKrueger/Bismark | GPL-3 |
| Micro-C contact map of human fibroblasts, chr2 and chr17 | 27 | OSF 3h9js (cooltools examples) | open, see source |
| 16S V4 reads, stool of mice early and late after weaning, and a mock community | 28 | mothur MiSeq SOP | open, see source |
| SILVA training set for DADA2 | 28 | Zenodo 4587955 | CC BY 4.0 |
| Mock community of ten microbes in known amounts, Illumina | 29 | ENA ERR2984773 (PRJEB29504) | INSDC open data |
| Reference genome Wuhan-Hu-1 | 30 | RefSeq NC_045512.2 | public domain (NCBI) |
| Primer places and reference of the ARTIC V3 tiled scheme | 30 | artic-network/primer-schemes, nCoV-2019 V3 | MIT |
| ARTIC V3 reads: two synthetic controls, two patient swabs, and 32 mixtures of two known RNAs | 30 | SRA PRJNA682212 | INSDC open data |
| 99 complete Klebsiella pneumoniae genomes with their laboratory susceptibility results | 30 | NCBI PRJNA717739 (RefSeq assemblies and BioSample antibiograms) | public domain (NCBI) |
| The curated catalogue and models that AMRFinderPlus searches | 30 | NCBI Bacterial Antimicrobial Resistance Reference Gene Database | public domain (NCBI) |
| LC-MS of spinal cord, FAAH knock-out and wild-type mice | 32 | Bioconductor faahKO | open, see package |
| CyTOF of blood of eight people, with and without BCR/FcR-XL stimulation | 33 | ExperimentHub EH2254 (HDCytoData) | open, see package |
| Control tubes with one dye each | 33 | CytoExploreRData 1.0.3 | GPL-2 |
| Three wells of an intracellular cytokine staining with FlowJo gates | 33 | FlowKit test data | BSD-3-Clause |
| CyTOF of bone marrow of two people with 14 manual gates | 33 | lmweber/benchmark-data-Levine-32-dim | open, see repository |
| Human proteins, globin family alignment, crystals 1TUP, 1C26, 1MBN and 1A3N, and 213 AlphaFold models | 4, 34 | UniProt, PDB, AlphaFold DB | CC BY 4.0 / CC0 |
| Liver expression of 311 mice of an F2 cross on 23,390 probes, with the sex of each mouse | 36 | GEO GSE2814 | open (GEO) |
| The published network of the same study: 3,421 genes with their module colour, connectivity and expression in 135 female mice, and the 535 blue module genes with their correlation to body weight | 36 | PLoS Genet supporting information | CC BY |
| Known and predicted links between mouse proteins with a combined score, and the name of each protein | 36 | STRING v12.0, Mus musculus | CC BY |
| 200 leukaemia patients: drugs, methylation, RNA and mutations | 36 | Bioconductor MOFAdata | open, see package |
| MAGeCK's own demo: reads of a small screen with its guide library, and counts of two leukaemia cell lines | 37 | MAGeCK source, demo | BSD |
| A genome-wide knockout screen in HAP1 cells: guide counts at day 0, 3 and 18 in two conditions, the guide library with positions and target sites, and the reference gene sets | 37 | github hart-lab/bagel (BAGEL2) | MIT |
| Prophages inside the E. coli K-12 genome, plus five known phage genomes as positive controls | 39 | RefSeq, reuses the E. coli genome of module 04 | public domain (NCBI) |
| Marker and classifier database that geNomad needs. 842 MB: ask first | 39 | Zenodo 14886553 | CC BY 4.0 |
| Reference viral genomes and marker genes that CheckV needs. 1.7 GB | 39 | CheckV release v1.5 | public domain (JGI) |
| Five finished bacterial genomes used as candidate hosts for phage host prediction. 6.8 MB | 39 | RefSeq | public domain (NCBI) |
| E. coli K-12, a ciprofloxacin-resistant mutant, on a MinION, about 57,000 reads, 206 Mb | 2, 40 | ENA ERR14686181 (PRJEB86481) | INSDC open data |
| 200 fields of stained nuclei with hand-drawn masks: the truth for segmentation | 43 | Broad Bioimage Benchmark Collection BBBC039 | CC0 / open, see source |
| 292 patches of human bone marrow stained with haematoxylin and eosin, with every adipocyte outlined by hand | 43 | Zenodo 7003909, the training data of MarrowQuant 2.0 | CC BY 4.0 |
| Gene sets (hallmark, Reactome, GO biological process, published experiments) and signed regulator-target pairs | 35 | MSigDB 2026.2.Hs (msigdbr 26.2.0), CollecTRI (OmniPath) | see the licence pages of MSigDB and OmniPath |
| RNA and open chromatin in the same blood cell nuclei, 2711 cells | 21 | 10x Genomics pbmc_granulocyte_sorted_3k (Cell Ranger ARC 2.0.0) | CC BY 4.0 (10x) |
| Counts of 10,319 nuclei from human frontal cortex with cell types | 22 | GEO GSE97930 | open, see source |
| Plasma of 306 patients with COVID-19 and 78 others on days 0, 3 and 7, measured with Olink Explore 1536 and SomaScan | 48 | Mendeley Data nf853r8xsj | CC BY 4.0 |
| Plasma of 78 people, 40 aged 55 to 65 and 38 aged 18 to 22, on Olink Explore 3072: 88 samples of people, 6 control samples, 2,943 assays | 48 | PRIDE PAD000022 | CC0 |
| The weights of the plasma aging models, 24 models in two generations, the five folds of the conventional model, and the spread of each protein in the training data | 48 | github ludgergoeminne/organAging 5147b03 | academic and non-commercial |
| 48 human proteins (UPS1) spiked into yeast in five known amounts, 45 runs in three labs, peptide table of MaxQuant | 31 | github statOmics/msqrob2data 6338dcf | CC BY-NC-SA 4.0 |
| Erwinia carotovora with six TMT labels and four spiked proteins in planted ratios, one run of 60 minutes | 31 | PRIDE PXD000001 | open, see source |
| UPS2 in yeast in the amounts 2, 4 and 8, nine DIA runs, reports of DIA-NN 2.2.0 and Spectronaut | 31 | github statOmics/msqrob2data 6338dcf | CC BY-NC-SA 4.0 |
| CUT&RUN of CTCF and IgG, chr1 to 100 Mb, and the peaks written by SEACR | 24 | GitHub FredHutch/SEACR 5172210 | GPL-2 |
| Chromosome 1 of hg19 for the motif check | 24 | UCSC hg19 | public domain (UCSC) |
| Chromosome 1 of hg38 for the motif check | 24 | UCSC hg38 | public domain (UCSC) |
| Deep ATAC-seq of GM12878 and K562, first replicate, chr20, and the GM12878 peak list | 25 | ENCODE ENCSR637XSC, ENCSR868FGK | open (ENCODE) |
| ATAC-seq counts of 145 macrophage samples in four conditions | 25 | Zenodo 1188300 | CC BY 4.0 |
| Whole genome bisulfite sequencing of GM12878: reads and calls of parts of chr20 | 26 | ENCODE ENCSR890UQO | open (ENCODE) |
| Bisulfite sequencing of colon tumours and normal tissue, chr21 and chr22 | 26 | Bioconductor bsseqData | Artistic-2.0 (package) |
| EPIC arrays of 37 sorted blood cell samples and 12 mixtures with known shares | 26 | GEO GSE110554 | open (GEO) |
| 450k arrays of 12 mixtures with known shares and 6 blood samples with counted cells | 26 | GEO GSE77797 | open (GEO) |
| 353 CpGs and weights of the epigenetic clock | 26 | Additional file 3 of the paper | CC BY |
| 71 CpGs and weights of the blood clock | 26 | Supplementary table mmc2 of the paper | see source |
| 513 CpGs and weights of DNAm PhenoAge | 26 | Supplement SD2 of the paper | CC BY |
| 450k arrays of whole blood of 122 people aged 14 to 91 | 26 | GEO GSE87571 | open (GEO) |
| The same 15 DNA samples on the 450k and on the EPIC array, two of them in duplicate | 26 | GEO GSE86833 and GSE86831 | open (GEO) |
| Probes that bind in more than one place, and probes over a genetic variant | 26 | Additional files 1, 4 and 5 of the paper | CC BY |
| CpG islands and RefSeq genes of hg19 | 26 | UCSC hg19 | open (UCSC) |
| Hi-C reads of baker's yeast, mating types alpha (one run) and a (first 1.84 million pairs) | 27 | GSE73890, SRR2601842 and SRR2601851 | open, see source |
| Micro-C maps of mouse stem cells: untreated, without RAD21, without CTCF | 27 | OSF u75pd, 5xaut, xwy9j | open, see source |
| Genome of baker's yeast and the places of its centromeres | 27 | UCSC sacCer3 (SGD) | open, see source |
| hairpins and mature sequences of all described microRNAs | 16 | miRBase 23.1 | CC0 |
| hand-checked hairpins of worm and human, mature sequences of human | 16 | MirGeneDB | CC0 |
| messengers of HeLa cells after 17 microRNA transfections, with annotation and sequences | 16 | GEO GSE140217, NCBI nuccore | open (GEO) |
| counts of synthetic small RNA pools with known amounts, 25 sets of laboratory and protocol | 16 | GEO GSE94584 and GSE94585 | open (GEO) |
| yeast ribosome footprints and mRNA pieces, fed and starved; genome and genes of 2008 | 17 | GEO GSE13750, UCSC sacCer2 | open (GEO) |
| counts of footprints and RNA of fibroblasts of 4 donors, with the published results | 17 | GitHub SGDDNB/translational_regulation | no licence stated |
| eCLIP peaks of RBFOX2, TARDBP, HNRNPC, U2AF2 and PUM2 | 17 | ENCODE | open (ENCODE) |
| m6A sites of HEK293 cells at single letters | 17 | GEO GSE63753 | open (GEO) |
<!-- END crossref:data -->
