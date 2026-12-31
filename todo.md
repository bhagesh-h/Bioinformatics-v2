# TODO: one learning resource for all bioinformatics methods

State of 2026-12-26. **44 of 49 modules written: 01, 02, 03, 04, 05, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 48.** The others are planned only. This file is generated: edit `papers/plan.txt` or `tools/make_todo.py`, then run `python3 tools/make_todo.py`.

**Goal.** One course that takes each sequencing and bioinformatics method from the biology and the mathematics to a tested analysis on real open data. Every tool and every step rests on its original paper or a gold-standard protocol. Figures come from the papers. Style and layout follow [the statistics course](../learn/README.md), which stays the place for statistics; this course links to it.

## Contents

1. [Where things are](#where-things-are)
2. [State](#state)
3. [Rules for every module](#rules-for-every-module)
4. [Decisions for you](#decisions-for-you)
5. [Order of work](#order-of-work)
6. [The course page](#the-course-page)
7. [Shared data](#shared-data)
8. [Modules](#modules)
9. [Papers to download by hand](#papers-to-download-by-hand)
10. [Not covered yet](#not-covered-yet)

## Where things are

| What | Where |
|---|---|
| Paper PDFs, one folder per module | [GoldStandard](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/) |
| Paper list with DOI, PMID, PMC | [papers/catalogue.tsv](papers/catalogue.tsv), [papers/references.bib](papers/references.bib) |
| Licence, source and SHA-256 of each PDF | [papers/files.tsv](papers/files.tsv) |
| Data, one folder per data set | `/home/bhagesh/Documents/data/OpenAccess/<technique>/<Author year_content_accession>/` |
| Data register | [data/datasets.tsv](data/datasets.tsv), [data/files.tsv](data/files.tsv) |
| Software, one image per tool family | [env/](env/) |
| Lessons: Jupyter (Python) or R Markdown (R), each with an HTML page | [modules/](modules/) |

## State

| Part | Done | Open |
|---|---|---|
| Papers found and checked (title, first author, year) | 745 | |
| Papers stored as PDF | 629 (572 original or open copies, 57 made from PMC text, without figures) | 113 need your library access, [listed below](#papers-to-download-by-hand) |
| Papers whose figures may be reused | 386 | |
| Figures chosen, licence and image checked | 324 | placing them |
| Rules read in the paper itself | 71 | 18 marked "to check", and every number written later |
| Data sets chosen | 102 | fetched one module at a time; a first part (1.8 GB) is already on disk |
| Software images built | 17: assembly, crispr, cytometry, epigenome, hic, imaging, metagenome, nanopore, pathogen, popgen, proteins, r, reads, scpy, variants, viral, workflow | the others, when their module is built; `reads` and `r` were tested by module 14 |
| Modules written | 44 | 5 |

## Rules for every module

**Steps, in this order.** Finish and test one module before the next one starts.

1. Read the papers of the module. Fetch the missing ones from the list below.
2. **One language per lesson.** Python at the core: Jupyter notebook. R at the core: R Markdown. Never both in one file; a module that needs both gets one lesson for each.
3. **The lesson downloads its own data, in a code cell near the top.** Address and SHA-256 stand in the cell. It skips files that are already there, writes to `/data/<folder>/data/`, and records the source in `provenance.tsv`. No external download script. Ask before anything above 2 GB.
4. **Look at [Shared data](#shared-data) first.** If a data set is already used by another module, use the same folder, the same address and the same checksum.
5. Write `modules/NN_*/Dockerfile` on top of an image from `env/`. `DATA_RW=1 tools/render.sh mNN-<image> <lesson>` runs the lesson in it and writes the HTML page next to it. Nothing is installed on the host. It must run from an empty work folder without manual steps.
6. Write the lesson around the results that were really obtained. **Go easy on the computer:** `tools/run.sh` allows 4 cores and 12 GB, gives way to other programs, and runs at most two course jobs at the same time. Look at the free memory before a larger job, and choose data that fits.
7. Copy the figures: `python3 tools/paper_figure.py get NN <paper> <figure number>`.
8. Check, then tick the boxes.
9. Free the space: `python3 tools/clean_data.py --delete` removes a data set once every module that uses it is finished. It also clears the test results of finished modules in `work/`. **Never clear anything in `OpenAccess/cytometry` or `OpenAccess/Olink`.** The script refuses these two folders.
10. **Push to [GitHub](https://github.com/bhagesh-h/Bioinformatics-v2).** All work goes to the branch `dev`: `tools/push_dev.sh "what is new"`. No other branches. One single pull request from `dev` to `main` is made only when the user asks for it. Large files, data, paper PDFs and paper texts stay in `.gitignore`; the script stops at files above 10 MB. Commit messages and pull requests describe the lesson only: no `Co-Authored-By` line, no mention of an assistant.
11. **README, `docs/` and the web site follow [the statistics course](../learn/README.md) exactly**: README as contents page, topic pages, term pages, guide pages, home page and lesson bar in the same design. After each lesson: `python3 tools/build_docs.py` (topic pages, tables, README lists), new words get a page in `docs/terms/`, `python3 tools/check_docs.py`, and `python3 tools/build_html.py` to look at the site in `html/`. `tools/push_dev.sh` runs the first and the check by itself.

`tools/fetch_data.py`, `tools/slice_data.sh` and `tools/export_bioc_data.R` are not used by any lesson. They only keep addresses and cutting commands that move into the notebooks one by one, and they go when the last one has moved.

**Fixed rules for the form**

- **Every lesson has an HTML page** next to its source, written by `tools/render.sh`, with all figures inside the file. After any change, render it again and look at it.
- **All pages look the same, whether Jupyter or R Markdown:** theme Cosmo, contents floating on the left with the current section marked, code in grey boxes, results in white boxes, no cell numbers. For Jupyter this comes from the template `tools/nbconvert/lesson/`, which `tools/render.sh` applies by itself. For R Markdown it comes from the header of the file: copy it from `modules/14_bulk_rnaseq/14b_counts_to_results.Rmd`. Change one side only together with the other.
- **Headings:** one `#` title, then `##` for each section. The contents are built from the `##` headings.
- **Every figure from a paper has a description, not only a citation.** Three parts: what it shows, panel by panel, with symbols and colours explained; **What to take from it**, in one or two sentences; the source with DOI and licence. Read the full original caption and look at the image before writing. Number the figures within the lesson.
- **The biology section has at least one figure that explains the concept** (the mechanism, the molecule, or how the experiment works), taken from an openly licensed paper. If the module's papers have none, look for a review under CC BY and add it to the collection.
- **Our own plots get a short "What you see".**
- **No notes about our own filing in a lesson.** Do not say where the PDFs are stored or name `papers/catalogue.tsv`. The reference table with DOI links is enough.

**Fixed rules for the language**

- **Simple words, short sentences.** One idea per sentence. Explain a technical term the first time it appears. After a formula, give a small example with numbers.
- **No em dashes.** Use a full stop, a comma, a colon or brackets. Write ranges as "10 to 20". `tools/render.sh` stops if it finds a dash of this kind in a lesson.
- **No AI slop.** No dramatic openings, no praise for the method, no filler ("it is worth noting", "crucially"), no clever closing lines, no "not X, but Y" for effect. If a sentence teaches nothing, delete it.
- **Check the language before a lesson is pushed:** `python3 tools/check_language.py modules/NN_name/lesson.ipynb`. It lists filler words, sentences with more than 32 words, and dashes. Rewrite what it finds, unless it is a technical term ("robust" in statistics) or a list. The script checks only the style. Whether a statement is true is checked against its source.
- **Nothing made up.** Every fact comes from a source that was opened (paper, manual, data page) and is named beside it, or was measured in the lesson itself. If it cannot be checked, leave it out. If only the abstract was read, say so. This also holds for numbers, figure descriptions and reasons ("this is because").

**Each lesson contains**

- Where we are: the question and why it matters
- The biology, in plain words, with at least one explaining figure
- The mathematics: each symbol explained, one small example by hand
- The gold-standard workflow as a table: step, tool, why, main settings, paper
- The analysis with real data, and after each output "What you see"
- What goes wrong: one mistake made on purpose, with its effect
- Best practice and a reporting checklist
- Exercises with solutions
- References with DOI links

**Quality**

- A statement with a number, a threshold or "best" needs a paper that was opened and searched, not remembered. Use `papers/text/` for this.
- Where good papers disagree, say so (for example trimming, module 03; rarefying, module 28).
- Prefer data with a known truth: reference samples, spike-ins, mock communities, simulation.
- State the version of every tool, and the date when a recommendation was checked. Look for newer benchmarks when a module is written.
- Figures: only CC BY, CC0 or CC BY-NC, unchanged, with source and licence below. Author manuscripts (licence "TDM") are for reading only.
- Stored PDFs stay out of the repository. The repository links to the DOI for other readers.

## Decisions for you

- [x] **Format of the lessons.** Jupyter for Python, R Markdown for R, both rendered as HTML. They download their own data.
- [ ] **Languages.** Proposal: the language of the gold-standard tool (R for DESeq2, Python for scanpy), not everything twice.
- [ ] **CC BY-NC figures.** Fine as long as the course is free. If it may ever be sold, they have to go.
- [ ] **Paywalled papers.** 113 papers need your login at the university library.
- [ ] **Large downloads.** Module 24 about 1 GB of alignments (cut to three chromosomes afterwards).
- [ ] **Order.** See the next section.

## Order of work

- [x] **Pilot: module 14, bulk RNA-seq.** Written and run: 14a reads to counts ([notebook](modules/14_bulk_rnaseq/14a_reads_to_counts.ipynb), [HTML](modules/14_bulk_rnaseq/14a_reads_to_counts.html)), 14b counts to results ([R Markdown](modules/14_bulk_rnaseq/14b_counts_to_results.Rmd), [HTML](modules/14_bulk_rnaseq/14b_counts_to_results.html)). Please say whether form and length suit you.
- [ ] **Wave 1, the base:** 01, 02, 03, 04
- [ ] **Wave 2, expression:** 18, 15, 35, 19, 20, 21, 22
- [ ] **Wave 3, DNA variants:** 05, 06, 07, 12, 13, 11
- [ ] **Next, proteomics first (decided 25 December 2026, right after 13, 11 and 10):** 31, 48
- [ ] **Wave 4, regulation:** 24, 25, 26, 27, 16, 17
- [ ] **Wave 5, genomes and microbes:** 08, 09, 10, 28, 29, 30
- [ ] **Aging clocks (added 26 December 2026), right after module 30:** lesson 26e (DNA methylation), lesson 48c (Olink), and one step in module 49 (nanopore)
- [ ] **Wave 6, small molecules, cells, protein structure, screens:** 32, 33, 34, 23, 37
- [ ] **Wave 7, joining everything:** 36, 38
- [ ] **Wave 8, platforms, imaging, editing:** 39, 40, 49, 41, 42, 43, 44, 45, 46, 47
- [ ] **At the end:** README with reading order, glossary linked to the statistics course, table "which method for which question", link and citation check
- [ ] **Last of all:** the last checks of [the course page](#the-course-page), once every lesson is rendered and tested

Modules that need others first: 35 after 14; 49 after 40; 38 after 24; 09 after 08; 25 is better after 24; 13 after 12; 20 to 22 after 19.

## The course page

The README, `docs/` and the web site exist and grow with every lesson. They follow [the statistics course](../learn/README.md) in structure and design (rule 11).

**What exists**

- [x] Home page with a search field and a switch between reading order and kind of data, written by `tools/build_site.py` from `tools/course.py`.
- [x] A topic page for each module that has a lesson, written by `tools/build_docs.py` from the lessons; term pages in `docs/terms/`; guide pages in `docs/guide/`.
- [x] Lesson pages with links to the home page and to the previous and next lesson, the same for Jupyter and R Markdown.
- [x] `tools/check_docs.py` checks the links and the course map.

**Last checks, once every lesson is done**

- [ ] Every lesson has been run from an empty work folder in its image, without errors.
- [ ] Every module of the plan is on the home page, and the search finds it.
- [ ] The pages are readable on a phone.
- [ ] No paper PDFs and no raw data in `html/`; source and licence below every figure.
- [ ] One pull request from `dev` to `main`, only when the user asks. The site is published from `main` with GitHub Pages (repository setting Pages, source "GitHub Actions").

## Shared data

One folder on disk serves all modules in the row.

| Data set | Modules |
|---|---|
| `reference/GRCh38_chr20-chr22` | 05, 06, 07, 09, 17, 24, 25, 38, 47, 49 |
| `reference/Ecoli-K12-MG1655_GCF_000005845.2` | 02, 03, 04, 08, 09, 39, 40, 41 |
| `long_and_short_read_genomics/Ecoli-K12-Illumina_DRR171217` | 01, 02, 03, 04, 08, 41 |
| `bulk_rnaseq/Griffith_HBR-UHR-ERCC-chr22_genomedata` | 03, 09, 14, 42 |
| `chipseq/ENCODE_CTCF-GM12878_ENCSR000DZN` | 24, 25, 38, 47 |
| `long_and_short_read_genomics/Wenger2019_Ecoli-K12-HiFi_SRR10971019` | 02, 08, 41 |
| `somatic_variants/Fang2021_HCC1395-SEQC2_v1.2.1` | 06, 07 |
| `population_genetics/Auton2015_1000G-phase3-chr22` | 11, 12 |
| `gwas/Willer2013_LDL-GLGC` | 12, 13 |
| `bulk_rnaseq/Himes2014_airway_GSE52778` | 14, 35 |
| `protein/TP53-and-globins_uniprot-pdb-alphafold` | 04, 34 |
| `nanopore/Ecoli-K12-ONT_ERR14686181` | 02, 40 |

## Modules

In the lists: a link opens the stored PDF; **\*** means not stored, the link goes to the publisher. "Checked" means that the statement was found in the text of the paper.

| Module | Papers | Stored | Data | Image |
|---|---|---|---|---|
| [01 Reproducible workflows](#01-reproducible-workflows) | 11 | 10 | 0 of 1 on disk | workflow |
| [02 Sequencing technologies](#02-sequencing-technologies) | 12 | 8 | 0 of 4 on disk | reads |
| [03 Read quality control](#03-read-quality-control) | 8 | 7 | 0 of 3 on disk | reads |
| [04 Sequence alignment](#04-sequence-alignment) | 15 | 10 | 0 of 3 on disk | reads |
| [05 Germline small variants](#05-germline-small-variants) | 17 | 15 | 1 of 2 on disk | variants |
| [06 Somatic variants and cancer genomes](#06-somatic-variants-and-cancer-genomes) | 13 | 11 | 1 of 4 on disk | variants |
| [07 Structural and copy-number variants](#07-structural-and-copy-number-variants) | 10 | 9 | 1 of 3 on disk | variants |
| [08 Genome assembly](#08-genome-assembly) | 15 | 9 | 0 of 3 on disk | assembly |
| [09 Genome annotation](#09-genome-annotation) | 12 | 8 | 1 of 3 on disk | assembly |
| [10 Phylogenetics](#10-phylogenetics) | 16 | 10 | 0 of 1 on disk | popgen |
| [11 Population genetics](#11-population-genetics) | 13 | 7 | 0 of 1 on disk | popgen |
| [12 Genome-wide association studies](#12-genome-wide-association-studies) | 16 | 13 | 0 of 3 on disk | popgen |
| [13 After a GWAS](#13-after-a-gwas) | 17 | 16 | 0 of 4 on disk | r |
| [14 Bulk RNA-seq](#14-bulk-rna-seq) | 22 | 20 | 0 of 2 on disk | r |
| [15 Isoforms, splicing and long-read RNA](#15-isoforms-splicing-and-long-read-rna) | 18 | 16 | 0 of 1 on disk | r |
| [16 Small RNA](#16-small-rna) | 11 | 11 | 0 of 5 on disk | proteins |
| [17 Translation and RNA-binding proteins](#17-translation-and-rna-binding-proteins) | 9 | 8 | 1 of 6 on disk | r |
| [18 Microarrays](#18-microarrays) | 9 | 6 | 0 of 1 on disk | r |
| [19 Single-cell RNA-seq](#19-single-cell-rna-seq) | 25 | 25 | 0 of 2 on disk | scpy |
| [20 Trajectories and RNA velocity](#20-trajectories-and-rna-velocity) | 13 | 11 | 0 of 1 on disk | scpy |
| [21 Single-cell multimodal data](#21-single-cell-multimodal-data) | 8 | 8 | 0 of 2 on disk | scpy |
| [22 Spatial transcriptomics](#22-spatial-transcriptomics) | 15 | 13 | 0 of 2 on disk | scpy |
| [23 Immune repertoires](#23-immune-repertoires) | 12 | 8 | 0 of 1 on disk | scpy |
| [24 ChIP-seq, CUT&RUN and CUT&Tag](#24-chip-seq-cutrun-and-cuttag) | 19 | 17 | 2 of 5 on disk | epigenome |
| [25 ATAC-seq](#25-atac-seq) | 10 | 10 | 2 of 5 on disk | epigenome |
| [26 DNA methylation](#26-dna-methylation) | 43 | 39 | 0 of 13 on disk | r |
| [27 Hi-C and the 3D genome](#27-hi-c-and-the-3d-genome) | 19 | 19 | 0 of 4 on disk | hic |
| [28 Amplicon microbiome (16S)](#28-amplicon-microbiome-16s) | 17 | 13 | 0 of 2 on disk | r |
| [29 Shotgun metagenomics](#29-shotgun-metagenomics) | 16 | 16 | 0 of 1 on disk | metagenome |
| [30 Pathogen genomics](#30-pathogen-genomics) | 14 | 14 | 1 of 5 on disk | pathogen |
| [31 Proteomics](#31-proteomics) | 21 | 12 | 0 of 3 on disk | r |
| [32 Metabolomics](#32-metabolomics) | 15 | 9 | 0 of 1 on disk | r |
| [33 Cytometry](#33-cytometry) | 26 | 21 | 3 of 4 on disk | cytometry |
| [34 Protein sequence and structure](#34-protein-sequence-and-structure) | 24 | 18 | 0 of 1 on disk | proteins |
| [35 Functional enrichment](#35-functional-enrichment) | 14 | 11 | 0 of 2 on disk | r |
| [36 Networks and multi-omics](#36-networks-and-multi-omics) | 11 | 9 | 0 of 4 on disk | r |
| [37 CRISPR screens](#37-crispr-screens) | 16 | 14 | 0 of 2 on disk | crispr |
| [38 Machine learning and foundation models](#38-machine-learning-and-foundation-models) | 16 | 13 | 2 of 2 on disk | scpy |
| [39 Viral genomics and viromes](#39-viral-genomics-and-viromes) | 21 | 17 | 0 of 5 on disk | viral |
| [40 Nanopore sequencing](#40-nanopore-sequencing) | 17 | 16 | 0 of 2 on disk | nanopore |
| [41 PacBio HiFi sequencing](#41-pacbio-hifi-sequencing) | 7 | 7 | 0 of 3 on disk | assembly |
| [42 Multiplexing and demultiplexing](#42-multiplexing-and-demultiplexing) | 8 | 7 | 0 of 1 on disk | reads |
| [43 Microscopy and bioimage analysis](#43-microscopy-and-bioimage-analysis) | 31 | 28 | 2 of 2 on disk | imaging |
| [44 Image-based profiling (Cell Painting)](#44-image-based-profiling-cell-painting) | 7 | 7 | 0 of 1 on disk | profiling (to build) |
| [45 Multiplexed tissue imaging](#45-multiplexed-tissue-imaging) | 9 | 7 | 0 of 1 on disk | imaging |
| [46 CRISPR editing outcomes](#46-crispr-editing-outcomes) | 14 | 14 | 0 of 1 on disk | editing (to build) |
| [47 Integrative epigenomics](#47-integrative-epigenomics) | 9 | 9 | 2 of 4 on disk | chromatin (to build) |
| [48 Affinity proteomics: Olink](#48-affinity-proteomics-olink) | 13 | 13 | 1 of 3 on disk | r |
| [49 Epigenome with nanopore reads](#49-epigenome-with-nanopore-reads) | 11 | 10 | 1 of 2 on disk | nanopore |

### 01 Reproducible workflows

**Question.** How can somebody else, or you in two years, get the same result?

**Biology.** None. This module is the frame for all others: project folders, metadata, software versions, workflow managers.

**Mathematics.** A workflow as a directed acyclic graph; which jobs must run again when one input changes.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Project layout and naming | [Noble2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Noble2009_A-quick-guide-to-organizing-computational-biology-projects.pdf), [Wilson2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Wilson2017_Good-enough-practices-in-scientific-computing.pdf) |
| Metadata and data sharing | [Wilkinson2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Wilkinson2016_The-FAIR-Guiding-Principles-for-scientific-data-management-and-steward.pdf) |
| Software: packages, then containers | [Gruning2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Gruning2018_Bioconda-sustainable-and-comprehensive-software-distribution-for-the-l.pdf), [daVeigaLeprevost2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/daVeigaLeprevost2017_BioContainers-an-open-source-and-community-driven-framework-for-softwa.pdf), [Kurtzer2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Kurtzer2017_Singularity-Scientific-containers-for-mobility-of-compute.pdf) |
| Workflow manager: Snakemake or Nextflow | [Molder2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Molder2021_Sustainable-data-analysis-with-Snakemake.pdf), [DiTommaso2017](https://doi.org/10.1038/nbt.3820)\* |
| Community pipelines | [Ewels2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Ewels2020_The-nf-core-framework-for-community-curated-bioinformatics-pipelines.pdf) |
| R/Bioconductor data containers | [Huber2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Huber2015_Orchestrating-high-throughput-genomic-analysis-with-Bioconductor.pdf) |

**Rules to teach**

- Record versions, seeds and every manual step ([Sandve2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Sandve2013_Ten-simple-rules-for-reproducible-computational-research.pdf), to check)

**Figures to reuse**

- Noble2009, Figure 1 (CC BY): Directory structure for a sample project.Directory names are in large typeface, and filenames are in smaller ...
- Molder2021, Figure 3 (CC BY): Example Snakemake workflow.( a) workflow definition; hypothesized knowledge requirement for line readability ...
- Kurtzer2017, Figure 1 (CC0): Singularity usage workflow.The standard Singularity Usage Workflow involves a working endpoint (left) where ...

**Data**

- `long_and_short_read_genomics/Ecoli-K12-Illumina_DRR171217`: E. coli K-12, Illumina MiSeq paired reads, complete run. Source: SRA DRR171217. *not fetched*

**To do**

- [ ] Fetch by hand: DiTommaso2017
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `workflow`, module Dockerfile on top
- [x] Analysis: The same three-step workflow in Snakemake and Nextflow; change one input and show that only the dependent jobs run again.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 11 papers of module 01</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Ewels2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Ewels2020_The-nf-core-framework-for-community-curated-bioinformatics-pipelines.pdf) | [The nf-core framework for community-curated bioinformatics pipelines](https://doi.org/10.1038/s41587-020-0439-x) | Nature biotechnology, 2020 | original | PDF |
| [DiTommaso2017](https://doi.org/10.1038/nbt.3820)\* | [Nextflow enables reproducible computational workflows](https://doi.org/10.1038/nbt.3820) | Nature biotechnology, 2017 | original | no |
| [Molder2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Molder2021_Sustainable-data-analysis-with-Snakemake.pdf) | [Sustainable data analysis with Snakemake](https://doi.org/10.12688/f1000research.29032.3) | F1000Research, 2021 | original | PDF, CC BY |
| [Gruning2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Gruning2018_Bioconda-sustainable-and-comprehensive-software-distribution-for-the-l.pdf) | [Bioconda: sustainable and comprehensive software distribution for the life sciences](https://doi.org/10.1038/s41592-018-0046-7) | Nature methods, 2018 | original | PDF |
| [daVeigaLeprevost2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/daVeigaLeprevost2017_BioContainers-an-open-source-and-community-driven-framework-for-softwa.pdf) | [BioContainers: an open-source and community-driven framework for software standardization](https://doi.org/10.1093/bioinformatics/btx192) | Bioinformatics (Oxford, England), 2017 | original | PDF, CC BY |
| [Kurtzer2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Kurtzer2017_Singularity-Scientific-containers-for-mobility-of-compute.pdf) | [Singularity: Scientific containers for mobility of compute](https://doi.org/10.1371/journal.pone.0177459) | PloS one, 2017 | original | PDF, CC0 |
| [Wilkinson2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Wilkinson2016_The-FAIR-Guiding-Principles-for-scientific-data-management-and-steward.pdf) | [The FAIR Guiding Principles for scientific data management and stewardship](https://doi.org/10.1038/sdata.2016.18) | Scientific data, 2016 | guideline | PDF, CC BY |
| [Sandve2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Sandve2013_Ten-simple-rules-for-reproducible-computational-research.pdf) | [Ten simple rules for reproducible computational research](https://doi.org/10.1371/journal.pcbi.1003285) | PLoS computational biology, 2013 | guideline | PDF, CC BY |
| [Wilson2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Wilson2017_Good-enough-practices-in-scientific-computing.pdf) | [Good enough practices in scientific computing](https://doi.org/10.1371/journal.pcbi.1005510) | PLoS computational biology, 2017 | guideline | PDF, CC BY |
| [Noble2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Noble2009_A-quick-guide-to-organizing-computational-biology-projects.pdf) | [A quick guide to organizing computational biology projects](https://doi.org/10.1371/journal.pcbi.1000424) | PLoS computational biology, 2009 | guideline | PDF, CC BY |
| [Huber2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/01_reproducible_workflows/Huber2015_Orchestrating-high-throughput-genomic-analysis-with-Bioconductor.pdf) | [Orchestrating high-throughput genomic analysis with Bioconductor](https://doi.org/10.1038/nmeth.3252) | Nature methods, 2015 | original | PDF |

</details>

### 02 Sequencing technologies

**Question.** What does a sequencer really measure, and which errors does each machine make?

**Biology.** DNA as a double strand, polymerase, reversible terminators, zero-mode waveguides, nanopore current; library, fragment, read, UMI.

**Mathematics.** Lander-Waterman: coverage $c = NL/G$, share of the genome without a read $e^{-c}$, expected contigs $N e^{-c}$; UMI collisions $K(1-e^{-n/K})$.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Short reads by reversible terminators | [Bentley2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Bentley2008_Accurate-whole-human-genome-sequencing-using-reversible-terminator-che.pdf) |
| Single-molecule real-time reads, then circular consensus (HiFi) | [Eid2009](https://doi.org/10.1126/science.1162986)\*, [Wenger2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Wenger2019_Accurate-circular-consensus-long-read-sequencing-improves-variant-dete.pdf) |
| Nanopore reads | [Jain2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Jain2018_Nanopore-sequencing-and-assembly-of-a-human-genome-with-ultra-long-rea.pdf) |
| How the machines work, in pictures | [Heather2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Heather2016_The-sequence-of-sequencers-The-history-of-sequencing-DNA_from-PMC-XML.pdf) |
| Comparing platforms | [Goodwin2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Goodwin2016_Coming-of-age-ten-years-of-next-generation-sequencing-technologies_from-PMC-XML.pdf), [Logsdon2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Logsdon2020_Long-read-human-genome-sequencing-and-its-applications_from-PMC-XML.pdf) |
| Coverage theory and how deep to sequence | [Lander1988](https://doi.org/10.1016/0888-7543%2888%2990007-9)\*, [Sims2014](https://doi.org/10.1038/nrg3642)\* |
| Reads along a bacterial genome | [Skovgaard2011](https://doi.org/10.1101/gr.117416.110)\* |
| Counting molecules with UMIs | [Kivioja2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Kivioja2012_Counting-absolute-numbers-of-molecules-using-unique-molecular-identifi.pdf), [Smith2017umi](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Smith2017umi_UMI-tools-modeling-sequencing-errors-in-Unique-Molecular-Identifiers-t.pdf) |
| Newer chemistries | [Simmons2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Simmons2023_Mostly-natural-sequencing-by-synthesis-for-scRNA-seq-using-Ultima-sequ.pdf), [Carroll2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Carroll2025_Accurate-human-genome-analysis-with-element-avidity-sequencing.pdf) |

**Figures to reuse**

- Jain2018, Figure 1 (CC BY): Summary of data set.(a) Read length N50s by flow cell, colored by sequencing center. Cells: DNA extracted ...
- Smith2017umi, Figure 1 (CC BY): Modeling errors in UMIs. (A) Schematic representation of how UMIs are used to count unique molecules. ...

**Data**

- `long_and_short_read_genomics/Wenger2019_Ecoli-K12-HiFi_SRR10971019`: E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514. Source: SRA SRR10971019 (PRJNA603343). *not fetched*
- `long_and_short_read_genomics/Ecoli-K12-Illumina_DRR171217`: E. coli K-12, Illumina MiSeq paired reads, complete run. Source: SRA DRR171217. *not fetched*
- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*
- `nanopore/Ecoli-K12-ONT_ERR14686181`: E. coli K-12, a ciprofloxacin-resistant mutant, on a MinION, about 57,000 reads, 206 Mb. Source: ENA ERR14686181 (PRJEB86481). *not fetched*

**Notes**

- Modules 40 (nanopore), 41 (PacBio) and 42 (multiplexing) go deeper into single platforms.

**To do**

- [ ] Fetch by hand: Eid2009, Lander1988, Sims2014, Skovgaard2011
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `reads`, module Dockerfile on top
- [x] Analysis: Subsample real E. coli reads to 1x, 2x, 5x, 10x and compare uncovered bases with $e^{-c}$.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 12 papers of module 02</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Bentley2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Bentley2008_Accurate-whole-human-genome-sequencing-using-reversible-terminator-che.pdf) | [Accurate whole human genome sequencing using reversible terminator chemistry](https://doi.org/10.1038/nature07517) | Nature, 2008 | original | PDF |
| [Eid2009](https://doi.org/10.1126/science.1162986)\* | [Real-time DNA sequencing from single polymerase molecules](https://doi.org/10.1126/science.1162986) | Science (New York, N.Y.), 2009 | original | no |
| [Wenger2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Wenger2019_Accurate-circular-consensus-long-read-sequencing-improves-variant-dete.pdf) | [Accurate circular consensus long-read sequencing improves variant detection and assembly of a human genome](https://doi.org/10.1038/s41587-019-0217-9) | Nature biotechnology, 2019 | original | PDF |
| [Jain2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Jain2018_Nanopore-sequencing-and-assembly-of-a-human-genome-with-ultra-long-rea.pdf) | [Nanopore sequencing and assembly of a human genome with ultra-long reads](https://doi.org/10.1038/nbt.4060) | Nature biotechnology, 2018 | original | PDF, CC BY |
| [Goodwin2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Goodwin2016_Coming-of-age-ten-years-of-next-generation-sequencing-technologies_from-PMC-XML.pdf) | [Coming of age: ten years of next-generation sequencing technologies](https://doi.org/10.1038/nrg.2016.49) | Nature reviews. Genetics, 2016 | review | text PDF, no figures |
| [Logsdon2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Logsdon2020_Long-read-human-genome-sequencing-and-its-applications_from-PMC-XML.pdf) | [Long-read human genome sequencing and its applications](https://doi.org/10.1038/s41576-020-0236-x) | Nature reviews. Genetics, 2020 | review | text PDF, no figures |
| [Lander1988](https://doi.org/10.1016/0888-7543%2888%2990007-9)\* | [Genomic mapping by fingerprinting random clones: a mathematical analysis](https://doi.org/10.1016/0888-7543%2888%2990007-9) | Genomics, 1988 | statistics | no |
| [Sims2014](https://doi.org/10.1038/nrg3642)\* | [Sequencing depth and coverage: key considerations in genomic analyses](https://doi.org/10.1038/nrg3642) | Nature reviews. Genetics, 2014 | guideline | no |
| [Kivioja2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Kivioja2012_Counting-absolute-numbers-of-molecules-using-unique-molecular-identifi.pdf) | [Counting absolute numbers of molecules using unique molecular identifiers](https://doi.org/10.1038/nmeth.1778) | Nature methods, 2011 | original | PDF |
| [Smith2017umi](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Smith2017umi_UMI-tools-modeling-sequencing-errors-in-Unique-Molecular-Identifiers-t.pdf) | [UMI-tools: modeling sequencing errors in Unique Molecular Identifiers to improve quantification accuracy](https://doi.org/10.1101/gr.209601.116) | Genome research, 2017 | original | PDF, CC BY |
| [Heather2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Heather2016_The-sequence-of-sequencers-The-history-of-sequencing-DNA_from-PMC-XML.pdf) | [The sequence of sequencers: The history of sequencing DNA](https://doi.org/10.1016/j.ygeno.2015.11.003) | Genomics, 2016 | review | text PDF, no figures, CC BY |
| [Skovgaard2011](https://doi.org/10.1101/gr.117416.110)\* | [Genome-wide detection of chromosomal rearrangements, indels, and mutations in circular chromosomes by short read sequencing](https://doi.org/10.1101/gr.117416.110) | Genome research, 2011 | method | no |

</details>

### 03 Read quality control

**Question.** Can these reads be trusted, and should they be trimmed?

**Biology.** Adapters, read-through of short fragments, falling quality along the read, duplicates, contamination.

**Mathematics.** Phred score $Q = -10\log_{10} p$; expected errors per read $\sum 10^{-Q_i/10}$; Solexa against Sanger scale.

**Workflow and its sources**

| Step | Papers |
|---|---|
| FASTQ format and quality scale | [Cock2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Cock2010_The-Sanger-FASTQ-file-format-for-sequences-with-quality-scores-and-the.pdf), [Ewing1998](https://doi.org/10.1101/gr.8.3.186)\* |
| Adapter and quality trimming | [Bolger2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Bolger2014_Trimmomatic-a-flexible-trimmer-for-Illumina-sequence-data.pdf), [Chen2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Chen2018_fastp-an-ultra-fast-all-in-one-FASTQ-preprocessor.pdf) |
| One report for all samples | [Ewels2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Ewels2016_MultiQC-summarize-analysis-results-for-multiple-tools-and-samples-in-a.pdf) |
| Long reads | [DeCoster2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/DeCoster2018_NanoPack-visualizing-and-processing-long-read-sequencing-data.pdf) |

**Rules to teach**

- Trimming is not required for gene-level RNA-seq counts ([Liao2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Liao2020_Read-trimming-is-not-required-for-mapping-and-quantification-of-RNA-se.pdf), checked)
- Aggressive trimming changes expression estimates; a minimum length after trimming removes most of the effect ([Williams2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Williams2016_Trimming-of-sequence-reads-alters-RNA-Seq-gene-expression-estimates.pdf), checked)

**Figures to reuse**

- Cock2010, Figure 1 (CC BY-NC): Visual representation of the mapping between PHRED and Solexa quality scores. Vertical layout represents the ...
- Bolger2014, Figure 2 (CC BY): Putative sequence alignments as tested in palindrome mode. The alignment process begins with the adapters ...
- Chen2018, Figure 1 (CC BY-NC): Workflow of fastp. (a) Main workflow of paired-end data processing, and (b) paired-end preprocessor of one ...
- Ewels2016, Figure 1 (CC BY): Top of a typical MultiQC report. The general statistics table can be seen with metrics from a number of ...
- Williams2016, Figure 5 (CC BY): Isoform and gene expression levels after length-filtering. a The distribution of input read lengths before ...

**Data**

- `long_and_short_read_genomics/Ecoli-K12-Illumina_DRR171217`: E. coli K-12, Illumina MiSeq paired reads, complete run. Source: SRA DRR171217. *not fetched*
- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*
- `bulk_rnaseq/Griffith_HBR-UHR-ERCC-chr22_genomedata`: Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22. Source: genomedata.org rnaseq-tutorial. *not fetched*

**To do**

- [ ] Fetch by hand: Ewing1998
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `reads`, module Dockerfile on top
- [x] Analysis: fastp and FastQC on the HBR/UHR reads; count genes with and without trimming and compare.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 8 papers of module 03</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Ewing1998](https://doi.org/10.1101/gr.8.3.186)\* | [Base-calling of automated sequencer traces using phred. II. Error probabilities](https://doi.org/10.1101/gr.8.3.186) | Genome research, 1998 | statistics | no |
| [Cock2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Cock2010_The-Sanger-FASTQ-file-format-for-sequences-with-quality-scores-and-the.pdf) | [The Sanger FASTQ file format for sequences with quality scores, and the Solexa/Illumina FASTQ variants](https://doi.org/10.1093/nar/gkp1137) | Nucleic acids research, 2010 | resource | PDF, CC BY-NC |
| [Bolger2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Bolger2014_Trimmomatic-a-flexible-trimmer-for-Illumina-sequence-data.pdf) | [Trimmomatic: a flexible trimmer for Illumina sequence data](https://doi.org/10.1093/bioinformatics/btu170) | Bioinformatics (Oxford, England), 2014 | original | PDF, CC BY |
| [Chen2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Chen2018_fastp-an-ultra-fast-all-in-one-FASTQ-preprocessor.pdf) | [fastp: an ultra-fast all-in-one FASTQ preprocessor](https://doi.org/10.1093/bioinformatics/bty560) | Bioinformatics (Oxford, England), 2018 | original | PDF, CC BY-NC |
| [Ewels2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Ewels2016_MultiQC-summarize-analysis-results-for-multiple-tools-and-samples-in-a.pdf) | [MultiQC: summarize analysis results for multiple tools and samples in a single report](https://doi.org/10.1093/bioinformatics/btw354) | Bioinformatics (Oxford, England), 2016 | original | PDF, CC BY |
| [Williams2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Williams2016_Trimming-of-sequence-reads-alters-RNA-Seq-gene-expression-estimates.pdf) | [Trimming of sequence reads alters RNA-Seq gene expression estimates](https://doi.org/10.1186/s12859-016-0956-2) | BMC bioinformatics, 2016 | benchmark | PDF, CC BY |
| [Liao2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Liao2020_Read-trimming-is-not-required-for-mapping-and-quantification-of-RNA-se.pdf) | [Read trimming is not required for mapping and quantification of RNA-seq reads at the gene level](https://doi.org/10.1093/nargab/lqaa068) | NAR genomics and bioinformatics, 2020 | benchmark | PDF, CC BY-NC |
| [DeCoster2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/DeCoster2018_NanoPack-visualizing-and-processing-long-read-sequencing-data.pdf) | [NanoPack: visualizing and processing long-read sequencing data](https://doi.org/10.1093/bioinformatics/bty149) | Bioinformatics (Oxford, England), 2018 | original | PDF, CC BY |

</details>

### 04 Sequence alignment

**Question.** Where in the genome does a read come from, and how sure are we?

**Biology.** Homology, mutation, insertion and deletion; repeats and why some reads cannot be placed.

**Mathematics.** Dynamic programming recurrences (global, local, affine gaps); log-odds scores; E-value $E = Kmn e^{-\lambda S}$; Burrows-Wheeler transform and backward search; minimizers and chaining; mapping quality.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Related genes, in pictures | [Fang2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Fang2010_Getting-started-in-gene-orthology-and-functional-analysis.pdf) |
| How read aligners work | [Alser2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Alser2021_Technology-dictates-algorithms-recent-developments-in-read-alignment.pdf) |
| Global and local alignment | [Needleman1970](https://doi.org/10.1016/0022-2836%2870%2990057-4)\*, [Smith1981](https://doi.org/10.1016/0022-2836%2881%2990087-5)\* |
| Substitution scores | [Henikoff1992](https://doi.org/10.1073/pnas.89.22.10915)\* |
| Database search | [Altschul1990](https://doi.org/10.1016/s0022-2836%2805%2980360-2)\*, [Altschul1997](https://doi.org/10.1093/nar/25.17.3389)\* |
| Short reads: FM-index | [Li2009bwa](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2009bwa_Fast-and-accurate-short-read-alignment-with-Burrows-Wheeler-transform.pdf), [Li2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2013_Aligning-sequence-reads-clone-sequences-and-assembly-contigs-with-BWA.pdf), [Langmead2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Langmead2012_Fast-gapped-read-alignment-with-Bowtie-2_from-PMC-XML.pdf), [Vasimuddin2019](https://doi.org/10.1109/ipdps.2019.00041)\* |
| Long reads: minimizers | [Li2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2018_Minimap2-pairwise-alignment-for-nucleotide-sequences.pdf) |
| SAM/BAM, sorting, statistics, viewing | [Li2009sam](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2009sam_The-Sequence-Alignment-Map-format-and-SAMtools.pdf), [Danecek2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Danecek2021_Twelve-years-of-SAMtools-and-BCFtools.pdf), [Robinson2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Robinson2011_Integrative-genomics-viewer.pdf) |
| Interval arithmetic | [Quinlan2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Quinlan2010_BEDTools-a-flexible-suite-of-utilities-for-comparing-genomic-features.pdf) |

**Figures to reuse**

- Fang2010, Figure 2 (CC BY): Phylogeny-based ortholog group construction.(a) On the upper left panel, a tree delineates the phylogenetic ...
- Alser2021, Figure 1 (CC BY): Overview of a read alignment algorithm. a The seeds from the reference genome sequence are extracted. b Each ...
- Li2009bwa, Figure 2 (CC BY-NC): Constructing suffix array and BWT string for X=googol$. String X is circulated to generate seven strings, ...
- Li2009sam, Figure 1 (CC BY-NC): Example of extended CIGAR and the pileup output. (a) Alignments of one pair of reads and three single-end ...

**Data**

- `long_and_short_read_genomics/Ecoli-K12-Illumina_DRR171217`: E. coli K-12, Illumina MiSeq paired reads, complete run. Source: SRA DRR171217. *not fetched*
- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*
- `protein/TP53-and-globins_uniprot-pdb-alphafold`: Human proteins, globin family alignment, crystals 1TUP, 1C26, 1MBN and 1A3N, and 213 AlphaFold models. Source: UniProt, PDB, AlphaFold DB. *not fetched*

**To do**

- [ ] Fetch by hand: Needleman1970, Smith1981, Altschul1990, Altschul1997, Vasimuddin2019
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `reads`, module Dockerfile on top
- [x] Analysis: Write Needleman-Wunsch, Smith-Waterman and a small BWT search by hand (human and mouse TP53); then BWA-MEM and minimap2 on E. coli, with simulated reads of known origin to test mapping quality.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 15 papers of module 04</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Needleman1970](https://doi.org/10.1016/0022-2836%2870%2990057-4)\* | [A general method applicable to the search for similarities in the amino acid sequence of two proteins](https://doi.org/10.1016/0022-2836%2870%2990057-4) | Journal of molecular biology, 1970 | original | no |
| [Smith1981](https://doi.org/10.1016/0022-2836%2881%2990087-5)\* | [Identification of common molecular subsequences](https://doi.org/10.1016/0022-2836%2881%2990087-5) | Journal of molecular biology, 1981 | original | no |
| [Altschul1990](https://doi.org/10.1016/s0022-2836%2805%2980360-2)\* | [Basic local alignment search tool](https://doi.org/10.1016/s0022-2836%2805%2980360-2) | Journal of molecular biology, 1990 | original | no |
| [Altschul1997](https://doi.org/10.1093/nar/25.17.3389)\* | [Gapped BLAST and PSI-BLAST: a new generation of protein database search programs](https://doi.org/10.1093/nar/25.17.3389) | Nucleic acids research, 1997 | original | no |
| [Li2009bwa](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2009bwa_Fast-and-accurate-short-read-alignment-with-Burrows-Wheeler-transform.pdf) | [Fast and accurate short read alignment with Burrows-Wheeler transform](https://doi.org/10.1093/bioinformatics/btp324) | Bioinformatics (Oxford, England), 2009 | original | PDF, CC BY-NC |
| [Li2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2013_Aligning-sequence-reads-clone-sequences-and-assembly-contigs-with-BWA.pdf) | [Aligning sequence reads, clone sequences and assembly contigs with BWA-MEM](https://doi.org/10.48550/arXiv.1303.3997) | arXiv, 2013 | original | PDF |
| [Langmead2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Langmead2012_Fast-gapped-read-alignment-with-Bowtie-2_from-PMC-XML.pdf) | [Fast gapped-read alignment with Bowtie 2](https://doi.org/10.1038/nmeth.1923) | Nature methods, 2012 | original | text PDF, no figures |
| [Li2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2018_Minimap2-pairwise-alignment-for-nucleotide-sequences.pdf) | [Minimap2: pairwise alignment for nucleotide sequences](https://doi.org/10.1093/bioinformatics/bty191) | Bioinformatics (Oxford, England), 2018 | original | PDF |
| [Li2009sam](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2009sam_The-Sequence-Alignment-Map-format-and-SAMtools.pdf) | [The Sequence Alignment/Map format and SAMtools](https://doi.org/10.1093/bioinformatics/btp352) | Bioinformatics (Oxford, England), 2009 | original | PDF, CC BY-NC |
| [Danecek2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Danecek2021_Twelve-years-of-SAMtools-and-BCFtools.pdf) | [Twelve years of SAMtools and BCFtools](https://doi.org/10.1093/gigascience/giab008) | GigaScience, 2021 | original | PDF, CC BY |
| [Robinson2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Robinson2011_Integrative-genomics-viewer.pdf) | [Integrative genomics viewer](https://doi.org/10.1038/nbt.1754) | Nature biotechnology, 2011 | original | PDF |
| [Quinlan2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Quinlan2010_BEDTools-a-flexible-suite-of-utilities-for-comparing-genomic-features.pdf) | [BEDTools: a flexible suite of utilities for comparing genomic features](https://doi.org/10.1093/bioinformatics/btq033) | Bioinformatics (Oxford, England), 2010 | original | PDF, CC BY-NC |
| [Vasimuddin2019](https://doi.org/10.1109/ipdps.2019.00041)\* | [Efficient Architecture-Aware Acceleration of BWA-MEM for Multicore Systems](https://doi.org/10.1109/ipdps.2019.00041) | 2019 IEEE International Parallel and Distributed Processing Symposium (IPDPS), 2019 | original | no |
| [Alser2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Alser2021_Technology-dictates-algorithms-recent-developments-in-read-alignment.pdf) | [Technology dictates algorithms: recent developments in read alignment](https://doi.org/10.1186/s13059-021-02443-7) | Genome biology, 2021 | review | PDF, CC BY |
| [Fang2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Fang2010_Getting-started-in-gene-orthology-and-functional-analysis.pdf) | [Getting started in gene orthology and functional analysis](https://doi.org/10.1371/journal.pcbi.1000703) | PLoS computational biology, 2010 | review | PDF, CC BY |

Stored with another module: [Henikoff1992](https://doi.org/10.1073/pnas.89.22.10915)\*

</details>

### 05 Germline small variants

**Question.** Which positions differ from the reference in this person, and which calls are real?

**Biology.** SNVs, indels, zygosity, ploidy, segmental duplications; what a variant does to a protein.

**Mathematics.** Genotype likelihood $P(D\mid G)=\prod_i\left[\tfrac12 P(d_i\mid A_1)+\tfrac12 P(d_i\mid A_2)\right]$; Bayes' theorem with a population prior; precision, recall, F1.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Align, mark duplicates, recalibrate | [VanderAuwera2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/VanderAuwera2013_From-FastQ-data-to-high-confidence-variant-calls-the-Genome-Analysis-T_from-PMC-XML.pdf), [DePristo2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/DePristo2011_A-framework-for-variation-discovery-and-genotyping-using-next-generati.pdf), [McKenna2010](https://doi.org/10.1101/gr.107524.110)\* |
| Call: HaplotypeCaller with GVCF, or DeepVariant | [Poplin2018gatk](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Poplin2018gatk_Scaling-accurate-genetic-variant-discovery-to-tens-of-thousands-of-sam.pdf), [Poplin2018dv](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Poplin2018dv_A-universal-SNP-and-small-indel-variant-caller-using-deep-neural-netwo.pdf) |
| Genotype theory | [Li2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Li2011_A-statistical-framework-for-SNP-calling-mutation-discovery-association.pdf) |
| VCF handling | [Danecek2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Danecek2011_The-variant-call-format-and-VCFtools.pdf) |
| Compare with a truth set | [Krusche2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Krusche2019_Best-practices-for-benchmarking-germline-small-variant-calls-in-human.pdf), [Zook2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Zook2019_An-open-resource-for-accurately-benchmarking-small-variant-and-referen.pdf), [Wagner2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Wagner2022_Benchmarking-challenging-small-variants-with-linked-and-long-reads.pdf), [Olson2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Olson2022_PrecisionFDA-Truth-Challenge-V2-Calling-variants-from-short-and-long-r.pdf) |
| Annotate and interpret | [Danecek2017csq](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Danecek2017csq_BCFtools-csq-haplotype-aware-variant-consequences.pdf), [McLaren2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/McLaren2016_The-Ensembl-Variant-Effect-Predictor.pdf), [Cingolani2012](https://doi.org/10.4161/fly.19695)\*, [Karczewski2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Karczewski2020_The-mutational-constraint-spectrum-quantified-from-variation-in-141-45.pdf), [Richards2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Richards2015_Standards-and-guidelines-for-the-interpretation-of-sequence-variants-a.pdf) |

**Rules to teach**

- Report performance separately by variant type and genome context ([Krusche2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Krusche2019_Best-practices-for-benchmarking-germline-small-variant-calls-in-human.pdf), checked)
- Benchmark v4.2.1 covers 92.2% of GRCh38 autosomes: results say nothing about the rest ([Wagner2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Wagner2022_Benchmarking-challenging-small-variants-with-linked-and-long-reads.pdf), checked)
- Typical depth: genome about 30-60x, exome above 100x ([Koboldt2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Koboldt2020_Best-practices-for-variant-calling-in-clinical-sequencing.pdf), checked)
- "Likely pathogenic" means more than 90% certainty, in a five-tier system ([Richards2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Richards2015_Standards-and-guidelines-for-the-interpretation-of-sequence-variants-a.pdf), checked)

**Figures to reuse**

- Koboldt2020, Figure 1 (CC BY): Standard pipelines for NGS analysis. a Alignment and pre-processing of NGS data for an individual sample. Raw ...
- Koboldt2020, Figure 2 (CC BY): Common artifacts in NGS alignments that gave rise to a false-positive de novo mutation call in a family trio. ...
- Danecek2011, Figure 1 (CC BY-NC): (a) Example of valid VCF. The header lines ##fileformat and #CHROM are mandatory, the rest is optional but ...
- Olson2022, Figure 3 (CC BY): Submission performance comparison for F1 metric between MHC, all benchmark regions, and difficult-to-map ...
- Danecek2017csq, Figure 1 (CC BY): Three types of compound variants that lead to incorrect consequence prediction when handled in a localized ...
- Karczewski2020, Figure 3 (CC BY): The functional spectrum of pLoF impact.a, The percentage of genes in a set of curated gene lists represented ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `germline_variants/Zook2019_GIAB-trio_chr20-10-13Mb`: HG002, HG003, HG004: Illumina reads, truth sets and difficult regions for chr20:10-13 Mb, cut out of the remote files by the lesson. Source: GIAB NIST HiSeq 60x, NISTv4.2.1, stratifications v3.6; ClinVar; gnomAD v4.1. *not fetched*

**To do**

- [ ] Fetch by hand: McKenna2010, Cingolani2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `variants`, module Dockerfile on top
- [x] Analysis: HG002, chr20:10-13 Mb: reads to VCF with our own genotype caller, bcftools and HaplotypeCaller, then vcfeval against v4.2.1 by type and region; filters, duplicates, depth. Then the trio: GVCF, joint calling, inheritance, new variants, protein effect, gnomAD, ClinVar, ACMG rules.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 17 papers of module 05</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [DePristo2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/DePristo2011_A-framework-for-variation-discovery-and-genotyping-using-next-generati.pdf) | [A framework for variation discovery and genotyping using next-generation DNA sequencing data](https://doi.org/10.1038/ng.806) | Nature genetics, 2011 | original | PDF |
| [McKenna2010](https://doi.org/10.1101/gr.107524.110)\* | [The Genome Analysis Toolkit: a MapReduce framework for analyzing next-generation DNA sequencing data](https://doi.org/10.1101/gr.107524.110) | Genome research, 2010 | original | no |
| [VanderAuwera2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/VanderAuwera2013_From-FastQ-data-to-high-confidence-variant-calls-the-Genome-Analysis-T_from-PMC-XML.pdf) | [From FastQ data to high confidence variant calls: the Genome Analysis Toolkit best practices pipeline](https://doi.org/10.1002/0471250953.bi1110s43) | Current protocols in bioinformatics, 2013 | protocol | text PDF, no figures |
| [Poplin2018gatk](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Poplin2018gatk_Scaling-accurate-genetic-variant-discovery-to-tens-of-thousands-of-sam.pdf) | [Scaling accurate genetic variant discovery to tens of thousands of samples](https://doi.org/10.1101/201178) | bioRxiv, 2017 | original | PDF |
| [Poplin2018dv](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Poplin2018dv_A-universal-SNP-and-small-indel-variant-caller-using-deep-neural-netwo.pdf) | [A universal SNP and small-indel variant caller using deep neural networks](https://doi.org/10.1038/nbt.4235) | Nature biotechnology, 2018 | original | PDF |
| [Zook2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Zook2019_An-open-resource-for-accurately-benchmarking-small-variant-and-referen.pdf) | [An open resource for accurately benchmarking small variant and reference calls](https://doi.org/10.1038/s41587-019-0074-6) | Nature biotechnology, 2019 | resource | PDF |
| [Wagner2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Wagner2022_Benchmarking-challenging-small-variants-with-linked-and-long-reads.pdf) | [Benchmarking challenging small variants with linked and long reads](https://doi.org/10.1016/j.xgen.2022.100128) | Cell genomics, 2022 | resource | PDF, CC BY |
| [Krusche2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Krusche2019_Best-practices-for-benchmarking-germline-small-variant-calls-in-human.pdf) | [Best practices for benchmarking germline small-variant calls in human genomes](https://doi.org/10.1038/s41587-019-0054-x) | Nature biotechnology, 2019 | guideline | PDF |
| [Olson2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Olson2022_PrecisionFDA-Truth-Challenge-V2-Calling-variants-from-short-and-long-r.pdf) | [PrecisionFDA Truth Challenge V2: Calling variants from short and long reads in difficult-to-map regions](https://doi.org/10.1016/j.xgen.2022.100129) | Cell genomics, 2022 | benchmark | PDF, CC BY |
| [Li2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Li2011_A-statistical-framework-for-SNP-calling-mutation-discovery-association.pdf) | [A statistical framework for SNP calling, mutation discovery, association mapping and population genetical parameter estimation from sequencing data](https://doi.org/10.1093/bioinformatics/btr509) | Bioinformatics (Oxford, England), 2011 | statistics | PDF |
| [Danecek2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Danecek2011_The-variant-call-format-and-VCFtools.pdf) | [The variant call format and VCFtools](https://doi.org/10.1093/bioinformatics/btr330) | Bioinformatics (Oxford, England), 2011 | resource | PDF, CC BY-NC |
| [McLaren2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/McLaren2016_The-Ensembl-Variant-Effect-Predictor.pdf) | [The Ensembl Variant Effect Predictor](https://doi.org/10.1186/s13059-016-0974-4) | Genome biology, 2016 | original | PDF, CC BY |
| [Cingolani2012](https://doi.org/10.4161/fly.19695)\* | [A program for annotating and predicting the effects of single nucleotide polymorphisms, SnpEff: SNPs in the genome of Drosophila melanogaster strain w1118; iso-2; iso-3](https://doi.org/10.4161/fly.19695) | Fly, 2012 | original | no |
| [Karczewski2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Karczewski2020_The-mutational-constraint-spectrum-quantified-from-variation-in-141-45.pdf) | [The mutational constraint spectrum quantified from variation in 141,456 humans](https://doi.org/10.1038/s41586-020-2308-7) | Nature, 2020 | resource | PDF, CC BY |
| [Richards2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Richards2015_Standards-and-guidelines-for-the-interpretation-of-sequence-variants-a.pdf) | [Standards and guidelines for the interpretation of sequence variants: a joint consensus recommendation of the American College of Medical Genetics and Genomics and the Association for Molecular Pathology](https://doi.org/10.1038/gim.2015.30) | Genetics in medicine : official journal of the American College of Medical Genetics, 2015 | guideline | PDF |
| [Koboldt2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Koboldt2020_Best-practices-for-variant-calling-in-clinical-sequencing.pdf) | [Best practices for variant calling in clinical sequencing](https://doi.org/10.1186/s13073-020-00791-w) | Genome medicine, 2020 | guideline | PDF, CC BY |
| [Danecek2017csq](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Danecek2017csq_BCFtools-csq-haplotype-aware-variant-consequences.pdf) | [BCFtools/csq: haplotype-aware variant consequences](https://doi.org/10.1093/bioinformatics/btx100) | Bioinformatics (Oxford, England), 2017 | original | PDF, CC BY |

</details>

### 06 Somatic variants and cancer genomes

**Question.** Which mutations belong to the tumour only?

**Biology.** Tumour purity, ploidy, clones and subclones, driver and passenger, mutational processes, germline contamination.

**Mathematics.** Expected allele fraction $f = \frac{p\,m}{p\,C_T + 2(1-p)}$ (purity $p$, multiplicity $m$, tumour copies $C_T$); tumour against error log-odds; signatures as non-negative matrix factorisation $V\approx WH$.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Matched tumour and normal calling | [Cibulskis2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Cibulskis2013_Sensitive-detection-of-somatic-point-mutations-in-impure-and-heterogen.pdf), [Benjamin2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Benjamin2019_Calling-Somatic-SNVs-and-Indels-with-Mutect2.pdf), [Kim2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Kim2018_Strelka2-fast-and-accurate-calling-of-germline-and-somatic-variants.pdf) |
| Best practice and reference samples | [Xiao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Xiao2021_Toward-best-practice-in-cancer-mutation-detection-with-whole-genome-an.pdf), [Fang2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Fang2021_Establishing-community-reference-samples-data-and-call-sets-for-benchm.pdf), [Koboldt2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Koboldt2020_Best-practices-for-variant-calling-in-clinical-sequencing.pdf) |
| Purity, ploidy and clones | [Carter2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Carter2012_Absolute-quantification-of-somatic-DNA-alterations-in-human-cancer.pdf), [Roth2014](https://doi.org/10.1038/nmeth.2883)\* |
| Copy number from the index of a BAM file | [Pedersen2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Pedersen2017_Indexcov-fast-coverage-quality-control-for-whole-genome-sequencing.pdf) |
| Mutational signatures | [Alexandrov2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Alexandrov2013_Signatures-of-mutational-processes-in-human-cancer.pdf), [Alexandrov2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Alexandrov2020_The-repertoire-of-mutational-signatures-in-human-cancer.pdf), [NikZainal2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/NikZainal2012_Mutational-processes-molding-the-genomes-of-21-breast-cancers.pdf) |
| Summaries for a cohort | [Mayakonda2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Mayakonda2018_Maftools-efficient-and-comprehensive-analysis-of-somatic-variants-in-c.pdf) |
| Clinical reporting | [Li2017amp](https://doi.org/10.1016/j.jmoldx.2016.10.002)\* |

**Rules to teach**

- The SEQC2 truth set rests on 21 repeated genomes at 50x to 100x ([Fang2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Fang2021_Establishing-community-reference-samples-data-and-call-sets-for-benchm.pdf), checked)

**Figures to reuse**

- Alexandrov2020, Figure 1 (CC BY): Mutation burdens of SBSs, DBSs and small indels across PCAWG tumour types.The numbers of cases of each tumour ...
- Koboldt2020, Figure 4 (CC BY): Detecting somatic rearrangements in cancer using NGS. Shown is whole-genome sequencing data for chromosome 1 ...
- NikZainal2012, Figure 2 (CC BY): Five Mutational Signatures Extracted by NMF in 21 Breast Cancers, Related to Figure S1(A) Fraction of ...
- Alexandrov2020, Figure 3 (CC BY): The number of mutations contributed by each mutational signature to the PCAWG tumours.The size of each dot ...
- NikZainal2012, Figure 3 (CC BY): Kataegis, Regional Hypermutation of Base Substitutions, Related to Figure S2(A) Rainfall plot of PD4107a. ...
- Mayakonda2018, Figure 2 (CC BY-NC): Key plots generated by Maftools visualization module. (A) Oncoplot displaying the somatic landscape of ESCA ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `somatic_variants/Fang2021_HCC1395-SEQC2_v1.2.1`: Tumour line HCC1395 and matched normal HCC1395BL, WGS, region chr20:31.5-50 Mb, with the consensus truth set. Source: SEQC2 (PRJNA489865). *not fetched*
- `somatic_variants/Alexandrov2013_mutation-catalogues`: Counts of 96 mutation types for 507 cancer genomes, and the COSMIC signatures. Source: Sanger Institute FTP; COSMIC v3.4. *not fetched*
- `somatic_variants/Mayakonda2018_TCGA-LAML`: Mutations of 193 patients with acute myeloid leukaemia. Source: maftools example file. *not fetched*

**To do**

- [ ] Fetch by hand: Li2017amp, Roth2014
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `variants`, module Dockerfile on top
- [x] Analysis: HCC1395 against HCC1395BL, chr20:31.5-50 Mb: own caller, then Mutect2 with and without the matched normal, compared with the SEQC2 truth; copy number, purity and subclones. Part b: signatures of 119 breast tumours, and 193 patients of TCGA-LAML.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 13 papers of module 06</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Cibulskis2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Cibulskis2013_Sensitive-detection-of-somatic-point-mutations-in-impure-and-heterogen.pdf) | [Sensitive detection of somatic point mutations in impure and heterogeneous cancer samples](https://doi.org/10.1038/nbt.2514) | Nature biotechnology, 2013 | original | PDF |
| [Benjamin2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Benjamin2019_Calling-Somatic-SNVs-and-Indels-with-Mutect2.pdf) | [Calling Somatic SNVs and Indels with Mutect2](https://doi.org/10.1101/861054) | bioRxiv, 2019 | original | PDF |
| [Kim2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Kim2018_Strelka2-fast-and-accurate-calling-of-germline-and-somatic-variants.pdf) | [Strelka2: fast and accurate calling of germline and somatic variants](https://doi.org/10.1038/s41592-018-0051-x) | Nature methods, 2018 | original | PDF |
| [Fang2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Fang2021_Establishing-community-reference-samples-data-and-call-sets-for-benchm.pdf) | [Establishing community reference samples, data and call sets for benchmarking cancer mutation detection using whole-genome sequencing](https://doi.org/10.1038/s41587-021-00993-6) | Nature biotechnology, 2021 | resource | PDF |
| [Xiao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Xiao2021_Toward-best-practice-in-cancer-mutation-detection-with-whole-genome-an.pdf) | [Toward best practice in cancer mutation detection with whole-genome and whole-exome sequencing](https://doi.org/10.1038/s41587-021-00994-5) | Nature biotechnology, 2021 | benchmark | PDF |
| [Alexandrov2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Alexandrov2020_The-repertoire-of-mutational-signatures-in-human-cancer.pdf) | [The repertoire of mutational signatures in human cancer](https://doi.org/10.1038/s41586-020-1943-3) | Nature, 2020 | resource | PDF, CC BY |
| [Alexandrov2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Alexandrov2013_Signatures-of-mutational-processes-in-human-cancer.pdf) | [Signatures of mutational processes in human cancer](https://doi.org/10.1038/nature12477) | Nature, 2013 | original | PDF |
| [Li2017amp](https://doi.org/10.1016/j.jmoldx.2016.10.002)\* | [Standards and Guidelines for the Interpretation and Reporting of Sequence Variants in Cancer: A Joint Consensus Recommendation of the Association for Molecular Pathology, American Society of Clinical Oncology, and College of American Pathologists](https://doi.org/10.1016/j.jmoldx.2016.10.002) | The Journal of molecular diagnostics : JMD, 2017 | guideline | no |
| [Mayakonda2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Mayakonda2018_Maftools-efficient-and-comprehensive-analysis-of-somatic-variants-in-c.pdf) | [Maftools: efficient and comprehensive analysis of somatic variants in cancer](https://doi.org/10.1101/gr.239244.118) | Genome research, 2018 | original | PDF, CC BY-NC |
| [Carter2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Carter2012_Absolute-quantification-of-somatic-DNA-alterations-in-human-cancer.pdf) | [Absolute quantification of somatic DNA alterations in human cancer](https://doi.org/10.1038/nbt.2203) | Nature biotechnology, 2012 | original | PDF |
| [Roth2014](https://doi.org/10.1038/nmeth.2883)\* | [PyClone: statistical inference of clonal population structure in cancer](https://doi.org/10.1038/nmeth.2883) | Nature methods, 2014 | original | no |
| [Pedersen2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Pedersen2017_Indexcov-fast-coverage-quality-control-for-whole-genome-sequencing.pdf) | [Indexcov: fast coverage quality control for whole-genome sequencing](https://doi.org/10.1093/gigascience/gix090) | GigaScience, 2017 | original | PDF, CC BY |
| [NikZainal2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/NikZainal2012_Mutational-processes-molding-the-genomes-of-21-breast-cancers.pdf) | [Mutational processes molding the genomes of 21 breast cancers](https://doi.org/10.1016/j.cell.2012.04.024) | Cell, 2012 | original | PDF, CC BY |

Stored with another module: [Koboldt2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Koboldt2020_Best-practices-for-variant-calling-in-clinical-sequencing.pdf)

</details>

### 07 Structural and copy-number variants

**Question.** How do we find changes that are longer than a read?

**Biology.** Deletion, duplication, inversion, translocation, mobile elements, dosage.

**Mathematics.** Depth as Poisson counts; discordant pairs under a fragment-length distribution; circular binary segmentation; reciprocal overlap.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Short reads: pairs, split reads, depth | [Rausch2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Rausch2012_DELLY-structural-variant-discovery-by-integrated-paired-end-and-split.pdf), [Chen2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Chen2016_Manta-rapid-detection-of-structural-variants-and-indels-for-germline-a.pdf), [Talevich2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Talevich2016_CNVkit-Genome-Wide-Copy-Number-Detection-and-Visualization-from-Target.pdf) |
| Segmentation of copy ratios | [Olshen2004](https://doi.org/10.1093/biostatistics/kxh008)\* |
| Long reads | [Sedlazeck2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Sedlazeck2018_Accurate-detection-of-complex-structural-variations-using-single-molec.pdf), [Smolka2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Smolka2024_Detection-of-mosaic-and-population-level-structural-variants-with-Snif.pdf) |
| Benchmark and comparison | [Zook2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Zook2020_A-robust-benchmark-for-detection-of-germline-large-deletions-and-inser.pdf), [English2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/English2022_Truvari-refined-structural-variant-comparison-preserves-allelic-divers.pdf) |
| Population frequency | [Collins2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Collins2020_A-structural-variation-reference-for-medical-and-population-genetics.pdf) |
| Copy number of a tumour from the index of a BAM file | [Pedersen2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Pedersen2017_Indexcov-fast-coverage-quality-control-for-whole-genome-sequencing.pdf), [Fang2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/06_somatic_variants/Fang2021_Establishing-community-reference-samples-data-and-call-sets-for-benchm.pdf) |
| Overview | [Mahmoud2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Mahmoud2019_Structural-variant-calling-the-long-and-the-short-of-it.pdf) |

**Figures to reuse**

- Collins2020, Figure 1 (CC BY): Properties of SVs across human populations.a, SV classes catalogued in this study. We also documented ...
- Mahmoud2019, Figure 1 (CC BY): Comparison between de novo assembly, short-read and long-read mapping approaches to identify structural ...
- Collins2020, Figure 4 (CC BY): Pervasive selection against SVs in genes mirrors coding short variants.a, Four categories of gene-overlapping ...
- English2022, Figure 1 (CC BY): Overview of the Truvari method and comparison metrics. a Schematic illustrating the Truvari bench matching ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `structural_variants/Zook2020_HG002-HiFi_T2TQ100-v1.1`: HG002, both ends of chr20: PacBio HiFi Revio (48x), Illumina NovaSeq (30x), the draft T2T-Q100 structural variant benchmark, and the gnomAD-SV v4.1 list of chr20. Source: GIAB defrabb V0.020. *not fetched*
- `somatic_variants/Fang2021_HCC1395-SEQC2_v1.2.1`: Tumour line HCC1395 and matched normal HCC1395BL, WGS, region chr20:31.5-50 Mb, with the consensus truth set. Source: SEQC2 (PRJNA489865). *not fetched*

**To do**

- [ ] Fetch by hand: Olshen2004
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `variants`, module Dockerfile on top
- [x] Analysis: Two lessons. 07a: HG002 on both ends of chr20, own callers for read pairs and for gaps, DELLY, Sniffles2 at a depth of 48 down to 3, a 33 kb deletion counted by depth. 07b: own similarity measures against Truvari, four ways to score one list, gnomAD-SV v4.1 on chr20, own segmentation of the tumour HCC1395 against CNVkit.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 10 papers of module 07</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Talevich2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Talevich2016_CNVkit-Genome-Wide-Copy-Number-Detection-and-Visualization-from-Target.pdf) | [CNVkit: Genome-Wide Copy Number Detection and Visualization from Targeted DNA Sequencing](https://doi.org/10.1371/journal.pcbi.1004873) | PLoS computational biology, 2016 | original | PDF, CC BY |
| [Chen2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Chen2016_Manta-rapid-detection-of-structural-variants-and-indels-for-germline-a.pdf) | [Manta: rapid detection of structural variants and indels for germline and cancer sequencing applications](https://doi.org/10.1093/bioinformatics/btv710) | Bioinformatics (Oxford, England), 2016 | original | PDF |
| [Rausch2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Rausch2012_DELLY-structural-variant-discovery-by-integrated-paired-end-and-split.pdf) | [DELLY: structural variant discovery by integrated paired-end and split-read analysis](https://doi.org/10.1093/bioinformatics/bts378) | Bioinformatics (Oxford, England), 2012 | original | PDF, CC BY |
| [Sedlazeck2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Sedlazeck2018_Accurate-detection-of-complex-structural-variations-using-single-molec.pdf) | [Accurate detection of complex structural variations using single-molecule sequencing](https://doi.org/10.1038/s41592-018-0001-7) | Nature methods, 2018 | original | PDF |
| [Smolka2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Smolka2024_Detection-of-mosaic-and-population-level-structural-variants-with-Snif.pdf) | [Detection of mosaic and population-level structural variants with Sniffles2](https://doi.org/10.1038/s41587-023-02024-y) | Nature biotechnology, 2024 | original | PDF, CC BY |
| [Zook2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Zook2020_A-robust-benchmark-for-detection-of-germline-large-deletions-and-inser.pdf) | [A robust benchmark for detection of germline large deletions and insertions](https://doi.org/10.1038/s41587-020-0538-8) | Nature biotechnology, 2020 | resource | PDF |
| [Mahmoud2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Mahmoud2019_Structural-variant-calling-the-long-and-the-short-of-it.pdf) | [Structural variant calling: the long and the short of it](https://doi.org/10.1186/s13059-019-1828-7) | Genome biology, 2019 | review | PDF, CC BY |
| [English2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/English2022_Truvari-refined-structural-variant-comparison-preserves-allelic-divers.pdf) | [Truvari: refined structural variant comparison preserves allelic diversity](https://doi.org/10.1186/s13059-022-02840-6) | Genome biology, 2022 | original | PDF, CC BY |
| [Olshen2004](https://doi.org/10.1093/biostatistics/kxh008)\* | [Circular binary segmentation for the analysis of array-based DNA copy number data](https://doi.org/10.1093/biostatistics/kxh008) | Biostatistics (Oxford, England), 2004 | statistics | no |
| [Collins2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/07_structural_variants/Collins2020_A-structural-variation-reference-for-medical-and-population-genetics.pdf) | [A structural variation reference for medical and population genetics](https://doi.org/10.1038/s41586-020-2287-8) | Nature, 2020 | resource | PDF, CC BY |

Stored with another module: [Wenger2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Wenger2019_Accurate-circular-consensus-long-read-sequencing-improves-variant-dete.pdf)

</details>

### 08 Genome assembly

**Question.** How do we build a genome without a reference?

**Biology.** Repeats, haplotypes, heterozygosity, centromeres and telomeres; bacterial against human genomes.

**Mathematics.** de Bruijn graph and Eulerian path; string graph; k-mer spectrum, genome size = k-mers / peak depth; N50; $QV=-10\log_{10}\left(1-(k_{shared}/k_{total})^{1/k}\right)$.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Look at the k-mers first | [Marcais2011](https://doi.org/10.1093/bioinformatics/btr011)\*, [Ranallo2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Ranallo2020_GenomeScope-2-0-and-Smudgeplot-for-reference-free-profiling-of-polyplo.pdf) |
| Short reads | [Pevzner2001](https://doi.org/10.1073/pnas.171285098)\*, [Bankevich2012](https://doi.org/10.1089/cmb.2012.0021)\* |
| Hybrid, for bacteria | [Wick2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Wick2017_Unicycler-Resolving-bacterial-genome-assemblies-from-short-and-long-se.pdf) |
| Long reads | [Kolmogorov2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Kolmogorov2019_Assembly-of-long-error-prone-reads-using-repeat-graphs.pdf), [Cheng2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Cheng2021_Haplotype-resolved-de-novo-assembly-using-phased-assembly-graphs-with.pdf) |
| Error or true difference between two stocks of a strain | [Freddolino2012](https://doi.org/10.1128/jb.06087-11)\* |
| Quality: contiguity, completeness, correctness | [Gurevich2013](https://doi.org/10.1093/bioinformatics/btt086)\*, [Simao2015](https://doi.org/10.1093/bioinformatics/btv351)\*, [Manni2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Manni2021_BUSCO-Update-Novel-and-Streamlined-Workflows-along-with-Broader-and-De.pdf), [Rhie2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Rhie2020_Merqury-reference-free-quality-completeness-and-phasing-assessment-for.pdf) |
| Standards and complete genomes | [Rhie2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Rhie2021_Towards-complete-and-error-free-genome-assemblies-of-all-vertebrate-sp.pdf), [Nurk2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Nurk2022_The-complete-sequence-of-a-human-genome.pdf), [Liao2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Liao2023_A-draft-human-pangenome-reference.pdf) |

**Figures to reuse**

- Nurk2022, Figure 2 (CC BY): High-resolution assembly string graph of the CHM13 genome.(A) Bandage (60) visualization, where nodes ...
- Ranallo2020, Figure 1 (CC BY): GenomeScope plots for heterozygous species.K-mer spectra and fitted models for (a) diploid Arabidopsis ...
- Wick2017, Figure 1 (CC BY): Key steps in the Unicycler pipeline.
- Rhie2020, Figure 1 (CC BY): Merqury copy number spectrum plots for haploid and diploid assemblies of an Arabidopsis thaliana F1 hybrid ...

**Data**

- `long_and_short_read_genomics/Wenger2019_Ecoli-K12-HiFi_SRR10971019`: E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514. Source: SRA SRR10971019 (PRJNA603343). *not fetched*
- `long_and_short_read_genomics/Ecoli-K12-Illumina_DRR171217`: E. coli K-12, Illumina MiSeq paired reads, complete run. Source: SRA DRR171217. *not fetched*
- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*

**To do**

- [ ] Fetch by hand: Pevzner2001, Bankevich2012, Gurevich2013, Simao2015, Marcais2011, Freddolino2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `assembly`, module Dockerfile on top
- [x] Analysis: 08a: words, graph, genome size and the best possible assembly of E. coli K-12. 08b: SPAdes, hifiasm and Flye on real reads; QUAST; each difference checked in the raw reads; Merqury QV; planted errors; how much depth is needed.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 15 papers of module 08</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Pevzner2001](https://doi.org/10.1073/pnas.171285098)\* | [An Eulerian path approach to DNA fragment assembly](https://doi.org/10.1073/pnas.171285098) | Proceedings of the National Academy of Sciences of the United States of America, 2001 | statistics | no |
| [Bankevich2012](https://doi.org/10.1089/cmb.2012.0021)\* | [SPAdes: a new genome assembly algorithm and its applications to single-cell sequencing](https://doi.org/10.1089/cmb.2012.0021) | Journal of computational biology : a journal of computational molecular cell biology, 2012 | original | no |
| [Cheng2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Cheng2021_Haplotype-resolved-de-novo-assembly-using-phased-assembly-graphs-with.pdf) | [Haplotype-resolved de novo assembly using phased assembly graphs with hifiasm](https://doi.org/10.1038/s41592-020-01056-5) | Nature methods, 2021 | original | PDF |
| [Kolmogorov2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Kolmogorov2019_Assembly-of-long-error-prone-reads-using-repeat-graphs.pdf) | [Assembly of long, error-prone reads using repeat graphs](https://doi.org/10.1038/s41587-019-0072-8) | Nature biotechnology, 2019 | original | PDF |
| [Gurevich2013](https://doi.org/10.1093/bioinformatics/btt086)\* | [QUAST: quality assessment tool for genome assemblies](https://doi.org/10.1093/bioinformatics/btt086) | Bioinformatics (Oxford, England), 2013 | original | no |
| [Simao2015](https://doi.org/10.1093/bioinformatics/btv351)\* | [BUSCO: assessing genome assembly and annotation completeness with single-copy orthologs](https://doi.org/10.1093/bioinformatics/btv351) | Bioinformatics (Oxford, England), 2015 | original | no |
| [Manni2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Manni2021_BUSCO-Update-Novel-and-Streamlined-Workflows-along-with-Broader-and-De.pdf) | [BUSCO Update: Novel and Streamlined Workflows along with Broader and Deeper Phylogenetic Coverage for Scoring of Eukaryotic, Prokaryotic, and Viral Genomes](https://doi.org/10.1093/molbev/msab199) | Molecular biology and evolution, 2021 | original | PDF, CC BY |
| [Rhie2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Rhie2020_Merqury-reference-free-quality-completeness-and-phasing-assessment-for.pdf) | [Merqury: reference-free quality, completeness, and phasing assessment for genome assemblies](https://doi.org/10.1186/s13059-020-02134-9) | Genome biology, 2020 | original | PDF, CC BY |
| [Rhie2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Rhie2021_Towards-complete-and-error-free-genome-assemblies-of-all-vertebrate-sp.pdf) | [Towards complete and error-free genome assemblies of all vertebrate species](https://doi.org/10.1038/s41586-021-03451-0) | Nature, 2021 | guideline | PDF, CC BY |
| [Nurk2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Nurk2022_The-complete-sequence-of-a-human-genome.pdf) | [The complete sequence of a human genome](https://doi.org/10.1126/science.abj6987) | Science (New York, N.Y.), 2022 | resource | PDF, CC BY |
| [Wick2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Wick2017_Unicycler-Resolving-bacterial-genome-assemblies-from-short-and-long-se.pdf) | [Unicycler: Resolving bacterial genome assemblies from short and long sequencing reads](https://doi.org/10.1371/journal.pcbi.1005595) | PLoS computational biology, 2017 | original | PDF, CC BY |
| [Marcais2011](https://doi.org/10.1093/bioinformatics/btr011)\* | [A fast, lock-free approach for efficient parallel counting of occurrences of k-mers](https://doi.org/10.1093/bioinformatics/btr011) | Bioinformatics (Oxford, England), 2011 | original | no |
| [Ranallo2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Ranallo2020_GenomeScope-2-0-and-Smudgeplot-for-reference-free-profiling-of-polyplo.pdf) | [GenomeScope 2.0 and Smudgeplot for reference-free profiling of polyploid genomes](https://doi.org/10.1038/s41467-020-14998-3) | Nature communications, 2020 | original | PDF, CC BY |
| [Liao2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Liao2023_A-draft-human-pangenome-reference.pdf) | [A draft human pangenome reference](https://doi.org/10.1038/s41586-023-05896-x) | Nature, 2023 | resource | PDF, CC BY |
| [Freddolino2012](https://doi.org/10.1128/jb.06087-11)\* | [Newly identified genetic variations in common Escherichia coli MG1655 stock cultures](https://doi.org/10.1128/jb.06087-11) | Journal of bacteriology, 2012 | resource | no |

</details>

### 09 Genome annotation

**Question.** Where are the genes in a new genome?

**Biology.** Open reading frames, start sites, operons; exons and introns, splice sites, UTRs.

**Mathematics.** Hidden Markov models, Viterbi path, codon usage as log-likelihood ratio; sensitivity and precision for genes.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Bacteria: gene finding | [Hyatt2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Hyatt2010_Prodigal-prokaryotic-gene-recognition-and-translation-initiation-site.pdf), [Nakagawa2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Nakagawa2017_Comparative-genomic-analysis-of-translation-initiation-mechanisms-for.pdf) |
| Bacteria: full annotation | [Seemann2014](https://doi.org/10.1093/bioinformatics/btu153)\*, [Schwengers2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Schwengers2021_Bakta-rapid-and-standardized-annotation-of-bacterial-genomes-via-align.pdf), [Tatusova2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Tatusova2016_NCBI-prokaryotic-genome-annotation-pipeline.pdf) |
| Names from relatives, and how they go wrong | [Zallot2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Zallot2016_Functional-Annotations-of-Paralogs-A-Blessing-and-a-Curse.pdf) |
| Eukaryotes: models | [Burge1997](https://doi.org/10.1006/jmbi.1997.0951)\*, [Stanke2003](https://doi.org/10.1093/bioinformatics/btg1080)\*, [Scalzitti2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Scalzitti2020_A-benchmark-study-of-ab-initio-gene-prediction-methods-in-diverse-euka.pdf) |
| Eukaryotes: RNA and protein evidence | [Gabriel2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Gabriel2024_BRAKER3-Fully-automated-genome-annotation-using-RNA-seq-and-protein-ev.pdf), [Yandell2012](https://doi.org/10.1038/nrg3174)\* |
| Reference annotation | [Frankish2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Frankish2021_GENCODE-2021.pdf) |

**Figures to reuse**

- Hyatt2010, Figure 2 (CC BY): Illustration of the dynamic programming connections in Prodigal. The red arrows represent gene connections, ...
- Nakagawa2017, Figure 3 (CC BY): Average Gibbs energy changes of SD and non-SD genes in bacteria and archaea. The Gibbs energy changes, ΔG, of ...
- Zallot2016, Figure 2 (CC BY): Differential gene loss can obscure the identification of paralogous genes. (A) A hypothetical example showing ...
- Schwengers2021, Figure 1 (CC BY): Overview of the Bakta annotation workflow.
- Gabriel2024, Figure 1 (CC BY-NC): Schematic view of the BRAKER3 pipeline. Required inputs are genomic sequences, short-read RNA-seq data, and a ...
- Scalzitti2020, Figure 5 (CC BY): Overall performance of the five gene prediction programs, using the 889 Confirmed sequences with 150 bp ...
- Griffith2015rnaseq, Figure 1 (CC BY): An overview of the central dogma of molecular biology.The flow of genetic information from double-stranded ...

**Data**

- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*
- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `bulk_rnaseq/Griffith_HBR-UHR-ERCC-chr22_genomedata`: Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22. Source: genomedata.org rnaseq-tutorial. *not fetched*

**To do**

- [ ] Fetch by hand: Seemann2014, Stanke2003, Yandell2012, Burge1997
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `assembly`, module Dockerfile on top
- [x] Analysis: 09a: an own gene finder for E. coli and Prodigal, both compared with RefSeq. 09b: Prokka, the E-value by hand, and how good a name is when only distant relatives are known. 09c: human genes with introns; an own hidden Markov model learned on chr20 and tested on chr22, without and with introns seen in RNA reads. BRAKER3 is explained, not run.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 12 papers of module 09</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Seemann2014](https://doi.org/10.1093/bioinformatics/btu153)\* | [Prokka: rapid prokaryotic genome annotation](https://doi.org/10.1093/bioinformatics/btu153) | Bioinformatics (Oxford, England), 2014 | original | no |
| [Schwengers2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Schwengers2021_Bakta-rapid-and-standardized-annotation-of-bacterial-genomes-via-align.pdf) | [Bakta: rapid and standardized annotation of bacterial genomes via alignment-free sequence identification](https://doi.org/10.1099/mgen.0.000685) | Microbial genomics, 2021 | original | PDF, CC BY |
| [Hyatt2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Hyatt2010_Prodigal-prokaryotic-gene-recognition-and-translation-initiation-site.pdf) | [Prodigal: prokaryotic gene recognition and translation initiation site identification](https://doi.org/10.1186/1471-2105-11-119) | BMC bioinformatics, 2010 | original | PDF, CC BY |
| [Stanke2003](https://doi.org/10.1093/bioinformatics/btg1080)\* | [Gene prediction with a hidden Markov model and a new intron submodel](https://doi.org/10.1093/bioinformatics/btg1080) | Bioinformatics (Oxford, England), 2003 | original | no |
| [Gabriel2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Gabriel2024_BRAKER3-Fully-automated-genome-annotation-using-RNA-seq-and-protein-ev.pdf) | [BRAKER3: Fully automated genome annotation using RNA-seq and protein evidence with GeneMark-ETP, AUGUSTUS, and TSEBRA](https://doi.org/10.1101/gr.278090.123) | Genome research, 2024 | original | PDF, CC BY-NC |
| [Yandell2012](https://doi.org/10.1038/nrg3174)\* | [A beginner's guide to eukaryotic genome annotation](https://doi.org/10.1038/nrg3174) | Nature reviews. Genetics, 2012 | review | no |
| [Frankish2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Frankish2021_GENCODE-2021.pdf) | [GENCODE 2021](https://doi.org/10.1093/nar/gkaa1087) | Nucleic acids research, 2021 | resource | PDF |
| [Burge1997](https://doi.org/10.1006/jmbi.1997.0951)\* | [Prediction of complete gene structures in human genomic DNA](https://doi.org/10.1006/jmbi.1997.0951) | Journal of molecular biology, 1997 | statistics | no |
| [Tatusova2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Tatusova2016_NCBI-prokaryotic-genome-annotation-pipeline.pdf) | [NCBI prokaryotic genome annotation pipeline](https://doi.org/10.1093/nar/gkw569) | Nucleic acids research, 2016 | original | PDF |
| [Scalzitti2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Scalzitti2020_A-benchmark-study-of-ab-initio-gene-prediction-methods-in-diverse-euka.pdf) | [A benchmark study of ab initio gene prediction methods in diverse eukaryotic organisms](https://doi.org/10.1186/s12864-020-6707-9) | BMC genomics, 2020 | benchmark | PDF, CC BY |
| [Nakagawa2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Nakagawa2017_Comparative-genomic-analysis-of-translation-initiation-mechanisms-for.pdf) | [Comparative genomic analysis of translation initiation mechanisms for genes lacking the Shine-Dalgarno sequence in prokaryotes](https://doi.org/10.1093/nar/gkx124) | Nucleic acids research, 2017 | original | PDF, CC BY |
| [Zallot2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Zallot2016_Functional-Annotations-of-Paralogs-A-Blessing-and-a-Curse.pdf) | [Functional Annotations of Paralogs: A Blessing and a Curse](https://doi.org/10.3390/life6030039) | Life (Basel, Switzerland), 2016 | review | PDF, CC BY |

</details>

### 10 Phylogenetics

**Question.** Who is related to whom, and how sure is each branch?

**Biology.** Homology, orthologues, substitution, long-branch attraction, gene trees against species trees.

**Mathematics.** Jukes-Cantor $d=-\tfrac34\ln(1-\tfrac43 p)$; GTR rate matrix, $P(t)=e^{Qt}$; Felsenstein's pruning; AIC and BIC; bootstrap.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Align and trim | [Katoh2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Katoh2013_MAFFT-multiple-sequence-alignment-software-version-7-improvements-in-p.pdf), [Capella2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Capella2009_trimAl-a-tool-for-automated-alignment-trimming-in-large-scale-phylogen.pdf) |
| Distance tree | [Saitou1987](https://doi.org/10.1093/oxfordjournals.molbev.a040454)\* |
| Likelihood tree and model choice | [Felsenstein1981](https://doi.org/10.1007/bf01734359)\*, [Minh2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Minh2020_IQ-TREE-2-New-Models-and-Efficient-Methods-for-Phylogenetic-Inference.pdf), [Kalyaanamoorthy2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Kalyaanamoorthy2017_ModelFinder-fast-model-selection-for-accurate-phylogenetic-estimates.pdf), [Kozlov2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Kozlov2019_RAxML-NG-a-fast-scalable-and-user-friendly-tool-for-maximum-likelihood.pdf) |
| Support | [Felsenstein1985](https://doi.org/10.1111/j.1558-5646.1985.tb00420.x)\*, [Hoang2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Hoang2018_UFBoot2-Improving-the-Ultrafast-Bootstrap-Approximation.pdf) |
| Bayesian and dated trees | [Bouckaert2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Bouckaert2019_BEAST-2-5-An-advanced-software-platform-for-Bayesian-evolutionary-anal.pdf) |
| Overview and data | [Kapli2020](https://doi.org/10.1038/s41576-020-0233-0)\*, [Chiari2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Chiari2012_Phylogenomic-analyses-support-the-position-of-turtles-as-the-sister-gr.pdf) |
| Test data with a known tree | [LyTrong2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/LyTrong2022_AliSim-A-Fast-and-Versatile-Phylogenetic-Sequence-Simulator-for-the-Ge.pdf) |
| Single genes that decide the tree, paralogues | [Brown2017](https://doi.org/10.1093/sysbio/syw101)\* |
| Compare trees, concordance factors | [Shimodaira2002](https://doi.org/10.1080/10635150290069913)\*, [Minh2020b](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Minh2020b_New-Methods-to-Calculate-Concordance-Factors-for-Phylogenomic-Datasets.pdf) |

**Figures to reuse**

- Chiari2012, Figure 1 (CC BY): Phylogenetic relationships of amniotes as inferred from analyses of the 248-gene dataset. (a) Bayesian ...
- Chiari2012, Figure 2 (CC BY): Analyses of substitution saturation at each codon position. Maximum likelihood saturation plots [34] were ...
- Hoang2018, Figure 1 (CC BY-NC): Accuracy of the standard bootstrap (SBS), RAxML rapid bootstrap (RBS), ultrafast bootstrap (UFBoot2) and ...
- Bouckaert2019, Figure 4 (CC BY): The multispecies coalescent (MSC) model with three species and a single gene tree.A separate coalescent ...

**Data**

- `phylogenetics/Chiari2012_turtle-29genes_iqtree-workshop`: Alignment of 29 genes from 16 vertebrates: where do turtles belong?. Source: IQ-TREE workshop. *not fetched*

**To do**

- [ ] Fetch by hand: Felsenstein1981, Felsenstein1985, Saitou1987, Kapli2020, Brown2017, Shimodaira2002
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `popgen`, module Dockerfile on top
- [x] Analysis: The turtle data: one model against a partitioned model, ultrafast bootstrap, comparison of competing trees.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 16 papers of module 10</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Felsenstein1981](https://doi.org/10.1007/bf01734359)\* | [Evolutionary trees from DNA sequences: a maximum likelihood approach](https://doi.org/10.1007/bf01734359) | Journal of molecular evolution, 1981 | statistics | no |
| [Felsenstein1985](https://doi.org/10.1111/j.1558-5646.1985.tb00420.x)\* | [CONFIDENCE LIMITS ON PHYLOGENIES: AN APPROACH USING THE BOOTSTRAP](https://doi.org/10.1111/j.1558-5646.1985.tb00420.x) | Evolution; international journal of organic evolution, 1985 | statistics | no |
| [Saitou1987](https://doi.org/10.1093/oxfordjournals.molbev.a040454)\* | [The neighbor-joining method: a new method for reconstructing phylogenetic trees](https://doi.org/10.1093/oxfordjournals.molbev.a040454) | Molecular biology and evolution, 1987 | original | no |
| [Katoh2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Katoh2013_MAFFT-multiple-sequence-alignment-software-version-7-improvements-in-p.pdf) | [MAFFT multiple sequence alignment software version 7: improvements in performance and usability](https://doi.org/10.1093/molbev/mst010) | Molecular biology and evolution, 2013 | original | PDF, CC BY-NC |
| [Minh2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Minh2020_IQ-TREE-2-New-Models-and-Efficient-Methods-for-Phylogenetic-Inference.pdf) | [IQ-TREE 2: New Models and Efficient Methods for Phylogenetic Inference in the Genomic Era](https://doi.org/10.1093/molbev/msaa015) | Molecular biology and evolution, 2020 | original | PDF, CC BY |
| [Kalyaanamoorthy2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Kalyaanamoorthy2017_ModelFinder-fast-model-selection-for-accurate-phylogenetic-estimates.pdf) | [ModelFinder: fast model selection for accurate phylogenetic estimates](https://doi.org/10.1038/nmeth.4285) | Nature methods, 2017 | original | PDF |
| [Hoang2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Hoang2018_UFBoot2-Improving-the-Ultrafast-Bootstrap-Approximation.pdf) | [UFBoot2: Improving the Ultrafast Bootstrap Approximation](https://doi.org/10.1093/molbev/msx281) | Molecular biology and evolution, 2018 | original | PDF, CC BY-NC |
| [Kozlov2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Kozlov2019_RAxML-NG-a-fast-scalable-and-user-friendly-tool-for-maximum-likelihood.pdf) | [RAxML-NG: a fast, scalable and user-friendly tool for maximum likelihood phylogenetic inference](https://doi.org/10.1093/bioinformatics/btz305) | Bioinformatics (Oxford, England), 2019 | original | PDF, CC BY-NC |
| [Bouckaert2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Bouckaert2019_BEAST-2-5-An-advanced-software-platform-for-Bayesian-evolutionary-anal.pdf) | [BEAST 2.5: An advanced software platform for Bayesian evolutionary analysis](https://doi.org/10.1371/journal.pcbi.1006650) | PLoS computational biology, 2019 | original | PDF, CC BY |
| [Kapli2020](https://doi.org/10.1038/s41576-020-0233-0)\* | [Phylogenetic tree building in the genomic age](https://doi.org/10.1038/s41576-020-0233-0) | Nature reviews. Genetics, 2020 | review | no |
| [Chiari2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Chiari2012_Phylogenomic-analyses-support-the-position-of-turtles-as-the-sister-gr.pdf) | [Phylogenomic analyses support the position of turtles as the sister group of birds and crocodiles (Archosauria)](https://doi.org/10.1186/1741-7007-10-65) | BMC biology, 2012 | data | PDF, CC BY |
| [Capella2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Capella2009_trimAl-a-tool-for-automated-alignment-trimming-in-large-scale-phylogen.pdf) | [trimAl: a tool for automated alignment trimming in large-scale phylogenetic analyses](https://doi.org/10.1093/bioinformatics/btp348) | Bioinformatics (Oxford, England), 2009 | original | PDF, CC BY-NC |
| [LyTrong2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/LyTrong2022_AliSim-A-Fast-and-Versatile-Phylogenetic-Sequence-Simulator-for-the-Ge.pdf) | [AliSim: A Fast and Versatile Phylogenetic Sequence Simulator for the Genomic Era](https://doi.org/10.1093/molbev/msac092) | Molecular biology and evolution, 2022 | tool | PDF, CC BY |
| [Brown2017](https://doi.org/10.1093/sysbio/syw101)\* | [Bayes Factors Unmask Highly Variable Information Content, Bias, and Extreme Influence in Phylogenomic Analyses](https://doi.org/10.1093/sysbio/syw101) | Systematic biology, 2017 | method | no |
| [Minh2020b](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/10_phylogenetics/Minh2020b_New-Methods-to-Calculate-Concordance-Factors-for-Phylogenomic-Datasets.pdf) | [New Methods to Calculate Concordance Factors for Phylogenomic Datasets](https://doi.org/10.1093/molbev/msaa106) | Molecular biology and evolution, 2020 | method | PDF, CC BY |
| [Shimodaira2002](https://doi.org/10.1080/10635150290069913)\* | [An approximately unbiased test of phylogenetic tree selection](https://doi.org/10.1080/10635150290069913) | Systematic biology, 2002 | method | no |

</details>

### 11 Population genetics

**Question.** How do history and migration shape genomes?

**Biology.** Drift, mutation, selection, recombination, admixture; ancestry is not a fixed group.

**Mathematics.** Hardy-Weinberg; $F_{ST}$ (Weir-Cockerham, Hudson); linkage disequilibrium $r^2$; $\theta_W$, $\pi$, Tajima's $D$; PCA of genotypes; admixture likelihood; the coalescent.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Reference panel | [Auton2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Auton2015_A-global-reference-for-human-genetic-variation.pdf) |
| Structure by PCA | [Patterson2006](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Patterson2006_Population-structure-and-eigenanalysis.pdf), [Price2006](https://doi.org/10.1038/ng1847)\* |
| Ancestry proportions and tests for mixture | [Pritchard2000](https://doi.org/10.1093/genetics/155.2.945)\*, [Alexander2009](https://doi.org/10.1101/gr.094052.109)\*, [Lawson2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Lawson2018_A-tutorial-on-how-not-to-over-interpret-STRUCTURE-and-ADMIXTURE-bar-pl.pdf), [Patterson2012](https://doi.org/10.1534/genetics.112.145037)\* |
| Differentiation | [Weir1984](https://doi.org/10.1111/j.1558-5646.1984.tb05657.x)\*, [Bhatia2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Bhatia2013_Estimating-and-interpreting-FST-the-impact-of-rare-variants.pdf) |
| Neutrality | [Tajima1989](https://doi.org/10.1093/genetics/123.3.585)\* |
| Low-coverage data | [Korneliussen2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Korneliussen2014_ANGSD-Analysis-of-Next-Generation-Sequencing-Data.pdf) |
| Simulation as a check | [Kelleher2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Kelleher2016_Efficient-Coalescent-Simulation-and-Genealogical-Analysis-for-Large-Sa.pdf), [Baumdicker2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Baumdicker2022_Efficient-ancestry-and-mutation-simulation-with-msprime-1-0.pdf) |

**Rules to teach**

- Different histories can give the same ADMIXTURE bar plot ([Lawson2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Lawson2018_A-tutorial-on-how-not-to-over-interpret-STRUCTURE-and-ADMIXTURE-bar-pl.pdf), to check)

**Figures to reuse**

- Baumdicker2022, Figure 1 (CC BY): Visualization of the separation between ancestry and mutation simulation. (A) The result of an invocation of ...
- Lawson2018, Figure 2 (CC BY): Three scenarios that give indistinguishable ADMIXTURE results. a Simplified schematic of each simulation ...
- Lawson2018, Figure 5 (CC BY): STRUCTURE results for global human genetic data sets. Panels a–e reproduced from Friedlaender et al.18 and f ...
- Bhatia2013, Figure 1 (CC BY-NC): Allele frequency dependence of FST under different ascertainment schemes. This shows FST for CEU and CHB as a ...

**Data**

- `population_genetics/Auton2015_1000G-phase3-chr22`: Chromosome 22 genotypes of 2,504 people from 26 populations. Source: 1000 Genomes 20130502. *not fetched*

**To do**

- [ ] Fetch by hand: Price2006, Alexander2009, Pritchard2000, Weir1984, Tajima1989, Patterson2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `popgen`, module Dockerfile on top
- [x] Analysis: 1000 Genomes chr22: LD pruning, PCA, ADMIXTURE for K = 3 to 7, $F_{ST}$ between populations; msprime simulation with a known answer.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 13 papers of module 11</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Patterson2006](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Patterson2006_Population-structure-and-eigenanalysis.pdf) | [Population structure and eigenanalysis](https://doi.org/10.1371/journal.pgen.0020190) | PLoS genetics, 2006 | statistics | PDF |
| [Price2006](https://doi.org/10.1038/ng1847)\* | [Principal components analysis corrects for stratification in genome-wide association studies](https://doi.org/10.1038/ng1847) | Nature genetics, 2006 | original | no |
| [Alexander2009](https://doi.org/10.1101/gr.094052.109)\* | [Fast model-based estimation of ancestry in unrelated individuals](https://doi.org/10.1101/gr.094052.109) | Genome research, 2009 | original | no |
| [Pritchard2000](https://doi.org/10.1093/genetics/155.2.945)\* | [Inference of population structure using multilocus genotype data](https://doi.org/10.1093/genetics/155.2.945) | Genetics, 2000 | original | no |
| [Weir1984](https://doi.org/10.1111/j.1558-5646.1984.tb05657.x)\* | [ESTIMATING F-STATISTICS FOR THE ANALYSIS OF POPULATION STRUCTURE](https://doi.org/10.1111/j.1558-5646.1984.tb05657.x) | Evolution; international journal of organic evolution, 1984 | statistics | no |
| [Tajima1989](https://doi.org/10.1093/genetics/123.3.585)\* | [Statistical method for testing the neutral mutation hypothesis by DNA polymorphism](https://doi.org/10.1093/genetics/123.3.585) | Genetics, 1989 | statistics | no |
| [Auton2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Auton2015_A-global-reference-for-human-genetic-variation.pdf) | [A global reference for human genetic variation](https://doi.org/10.1038/nature15393) | Nature, 2015 | resource | PDF |
| [Bhatia2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Bhatia2013_Estimating-and-interpreting-FST-the-impact-of-rare-variants.pdf) | [Estimating and interpreting FST: the impact of rare variants](https://doi.org/10.1101/gr.154831.113) | Genome research, 2013 | statistics | PDF, CC BY-NC |
| [Lawson2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Lawson2018_A-tutorial-on-how-not-to-over-interpret-STRUCTURE-and-ADMIXTURE-bar-pl.pdf) | [A tutorial on how not to over-interpret STRUCTURE and ADMIXTURE bar plots](https://doi.org/10.1038/s41467-018-05257-7) | Nature communications, 2018 | guideline | PDF, CC BY |
| [Korneliussen2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Korneliussen2014_ANGSD-Analysis-of-Next-Generation-Sequencing-Data.pdf) | [ANGSD: Analysis of Next Generation Sequencing Data](https://doi.org/10.1186/s12859-014-0356-4) | BMC bioinformatics, 2014 | original | PDF, CC BY |
| [Kelleher2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Kelleher2016_Efficient-Coalescent-Simulation-and-Genealogical-Analysis-for-Large-Sa.pdf) | [Efficient Coalescent Simulation and Genealogical Analysis for Large Sample Sizes](https://doi.org/10.1371/journal.pcbi.1004842) | PLoS computational biology, 2016 | original | PDF, CC BY |
| [Patterson2012](https://doi.org/10.1534/genetics.112.145037)\* | [Ancient admixture in human history](https://doi.org/10.1534/genetics.112.145037) | Genetics, 2012 | core | no |
| [Baumdicker2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/11_population_genetics/Baumdicker2022_Efficient-ancestry-and-mutation-simulation-with-msprime-1-0.pdf) | [Efficient ancestry and mutation simulation with msprime 1.0](https://doi.org/10.1093/genetics/iyab229) | Genetics, 2022 | core | PDF, CC BY |

</details>

### 12 Genome-wide association studies

**Question.** Which common variants go together with a trait?

**Biology.** Tag SNPs and linkage, polygenic traits, population stratification, relatedness.

**Mathematics.** Linear and logistic regression per variant; genomic control $\lambda=\mathrm{median}(\chi^2)/0.4549$; mixed models; threshold $5\times10^{-8}$; inverse-variance meta-analysis.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Quality control | [Anderson2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Anderson2010_Data-quality-control-in-genetic-case-control-association-studies_from-PMC-XML.pdf), [Marees2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Marees2018_A-tutorial-on-conducting-genome-wide-association-studies-Quality-contr.pdf) |
| Tools | [Purcell2007](https://doi.org/10.1086/519795)\*, [Chang2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Chang2015_Second-generation-PLINK-rising-to-the-challenge-of-larger-and-richer-d.pdf) |
| Stratification | [Price2006](https://doi.org/10.1038/ng1847)\*, [Devlin1999](https://doi.org/10.1111/j.0006-341x.1999.00997.x)\* |
| Large cohorts and unbalanced traits | [Zhou2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Zhou2018_Efficiently-controlling-for-case-control-imbalance-and-sample-relatedn.pdf), [Mbatchou2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Mbatchou2021_Computationally-efficient-whole-genome-regression-for-quantitative-and.pdf) |
| Imputation | [Howie2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Howie2009_A-flexible-and-accurate-genotype-imputation-method-for-the-next-genera.pdf), [Das2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Das2016_Next-generation-genotype-imputation-service-and-methods_from-PMC-XML.pdf), [Browning2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Browning2018_A-One-Penny-Imputed-Genome-from-Next-Generation-Reference-Panels.pdf) |
| Meta-analysis | [Willer2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Willer2010_METAL-fast-and-efficient-meta-analysis-of-genomewide-association-scans.pdf), [Winkler2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Winkler2014_Quality-control-and-conduct-of-genome-wide-association-meta-analyses.pdf) |
| Overview and data | [Bush2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Bush2012_Chapter-11-Genome-wide-association-studies.pdf), [Uffelmann2021](https://doi.org/10.1038/s43586-021-00056-9)\*, [Bycroft2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Bycroft2018_The-UK-Biobank-resource-with-deep-phenotyping-and-genomic-data.pdf), [Willer2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Willer2013_Discovery-and-refinement-of-loci-associated-with-lipid-levels.pdf) |

**Rules to teach**

- Filter missingness in two rounds, 0.2 and then 0.02, and SNPs before individuals ([Marees2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Marees2018_A-tutorial-on-conducting-genome-wide-association-studies-Quality-contr.pdf), checked)

**Figures to reuse**

- Bycroft2018, Figure 2 (CC BY): Summary of genotype data quality and content.All plots show properties of the UK Biobank genotype data after ...
- Bycroft2018, Figure 3 (CC BY): Ancestral diversity and familial relatedness.a, Each point represents a UK Biobank participant (n = 488,377 ...
- Bush2012, Figure 1 (CC BY): Spectrum of Disease Allele Effects.Disease associations are often conceptualized in two dimensions: allele ...
- Bush2012, Figure 2 (CC BY): Linkage and Linkage Disequilibrium.Within a family, linkage occurs when two genetic markers (points on a ...
- Bush2012, Figure 3 (CC BY): Indirect Association.Genotyped SNPs often lie in a region of high linkage disequilibrium with an influential ...
- Howie2009, Figure 1 (CC BY): Schematic drawing of imputation Scenario A.In this drawing, haplotypes are represented as horizontal boxes ...
- Bycroft2018, Figure 4 (CC BY): Association statistics for human height.Results (P values) of association tests between human height and ...

**Data**

- `population_genetics/Auton2015_1000G-phase3-chr22`: Chromosome 22 genotypes of 2,504 people from 26 populations. Source: 1000 Genomes 20130502. *not fetched*
- `gwas/Marees2018_HapMap3-tutorial_github`: HapMap 3 genotypes with a simulated phenotype, the data of the GWAS tutorial. Source: github MareesAT/GWA_tutorial. *not fetched*
- `gwas/Willer2013_LDL-GLGC`: Summary statistics for LDL cholesterol, HDL cholesterol and triglycerides, and the gene positions of RefSeq Select on hg19 (UCSC). Source: GLGC 2013 joint GWAS. *not fetched*

**To do**

- [ ] Fetch by hand: Purcell2007, Uffelmann2021, Devlin1999
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `popgen`, module Dockerfile on top
- [x] Analysis: Three lessons. 12a: the HapMap tutorial data, each quality step written by hand and compared with PLINK, families and sequenced people as judges. 12b: planted causes on real genotypes of 1000 Genomes: fine location, limits per population, ancestry, families with mixed models and REGENIE, few cases with the saddlepoint. 12c: own mosaic model against Beagle, reference panels, claimed against real quality, meta-analysis, the LDL result of 2013.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 16 papers of module 12</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Marees2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Marees2018_A-tutorial-on-conducting-genome-wide-association-studies-Quality-contr.pdf) | [A tutorial on conducting genome-wide association studies: Quality control and statistical analysis](https://doi.org/10.1002/mpr.1608) | International journal of methods in psychiatric research, 2018 | protocol | PDF, CC BY-NC |
| [Anderson2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Anderson2010_Data-quality-control-in-genetic-case-control-association-studies_from-PMC-XML.pdf) | [Data quality control in genetic case-control association studies](https://doi.org/10.1038/nprot.2010.116) | Nature protocols, 2010 | protocol | text PDF, no figures |
| [Purcell2007](https://doi.org/10.1086/519795)\* | [PLINK: a tool set for whole-genome association and population-based linkage analyses](https://doi.org/10.1086/519795) | American journal of human genetics, 2007 | original | no |
| [Chang2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Chang2015_Second-generation-PLINK-rising-to-the-challenge-of-larger-and-richer-d.pdf) | [Second-generation PLINK: rising to the challenge of larger and richer datasets](https://doi.org/10.1186/s13742-015-0047-8) | GigaScience, 2015 | original | PDF, CC BY |
| [Uffelmann2021](https://doi.org/10.1038/s43586-021-00056-9)\* | [Genome-wide association studies](https://doi.org/10.1038/s43586-021-00056-9) | Nature Reviews Methods Primers, 2021 | review | no |
| [Mbatchou2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Mbatchou2021_Computationally-efficient-whole-genome-regression-for-quantitative-and.pdf) | [Computationally efficient whole-genome regression for quantitative and binary traits](https://doi.org/10.1038/s41588-021-00870-7) | Nature genetics, 2021 | original | PDF |
| [Zhou2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Zhou2018_Efficiently-controlling-for-case-control-imbalance-and-sample-relatedn.pdf) | [Efficiently controlling for case-control imbalance and sample relatedness in large-scale genetic association studies](https://doi.org/10.1038/s41588-018-0184-y) | Nature genetics, 2018 | original | PDF |
| [Devlin1999](https://doi.org/10.1111/j.0006-341x.1999.00997.x)\* | [Genomic control for association studies](https://doi.org/10.1111/j.0006-341x.1999.00997.x) | Biometrics, 1999 | statistics | no |
| [Das2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Das2016_Next-generation-genotype-imputation-service-and-methods_from-PMC-XML.pdf) | [Next-generation genotype imputation service and methods](https://doi.org/10.1038/ng.3656) | Nature genetics, 2016 | original | text PDF, no figures |
| [Browning2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Browning2018_A-One-Penny-Imputed-Genome-from-Next-Generation-Reference-Panels.pdf) | [A One-Penny Imputed Genome from Next-Generation Reference Panels](https://doi.org/10.1016/j.ajhg.2018.07.015) | American journal of human genetics, 2018 | original | PDF |
| [Bycroft2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Bycroft2018_The-UK-Biobank-resource-with-deep-phenotyping-and-genomic-data.pdf) | [The UK Biobank resource with deep phenotyping and genomic data](https://doi.org/10.1038/s41586-018-0579-z) | Nature, 2018 | resource | PDF, CC BY |
| [Winkler2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Winkler2014_Quality-control-and-conduct-of-genome-wide-association-meta-analyses.pdf) | [Quality control and conduct of genome-wide association meta-analyses](https://doi.org/10.1038/nprot.2014.071) | Nature protocols, 2014 | protocol | PDF |
| [Willer2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Willer2010_METAL-fast-and-efficient-meta-analysis-of-genomewide-association-scans.pdf) | [METAL: fast and efficient meta-analysis of genomewide association scans](https://doi.org/10.1093/bioinformatics/btq340) | Bioinformatics (Oxford, England), 2010 | original | PDF, CC BY-NC |
| [Willer2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Willer2013_Discovery-and-refinement-of-loci-associated-with-lipid-levels.pdf) | [Discovery and refinement of loci associated with lipid levels](https://doi.org/10.1038/ng.2797) | Nature genetics, 2013 | data | PDF |
| [Bush2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Bush2012_Chapter-11-Genome-wide-association-studies.pdf) | [Chapter 11: Genome-wide association studies](https://doi.org/10.1371/journal.pcbi.1002822) | PLoS computational biology, 2012 | review | PDF, CC BY |
| [Howie2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Howie2009_A-flexible-and-accurate-genotype-imputation-method-for-the-next-genera.pdf) | [A flexible and accurate genotype imputation method for the next generation of genome-wide association studies](https://doi.org/10.1371/journal.pgen.1000529) | PLoS genetics, 2009 | original | PDF, CC BY |

Stored with another module: [Price2006](https://doi.org/10.1038/ng1847)\*

</details>

### 13 After a GWAS

**Question.** From an associated region to a gene, a mechanism and a cause.

**Biology.** eQTL, credible sets, pleiotropy, causal against correlated.

**Mathematics.** LD score regression $E[\chi^2_j]=\frac{Nh^2}{M}\ell_j+Na+1$; SuSiE and posterior inclusion probability; colocalisation $H_0$ to $H_4$; polygenic scores; inverse-variance MR, Egger intercept.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Confounding or polygenic? | [BulikSullivan2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/BulikSullivan2015_LD-Score-regression-distinguishes-confounding-from-polygenicity-in-gen.pdf) |
| Fine-mapping | [Wang2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Wang2020_A-simple-new-approach-to-variable-selection-in-regression-with-applica.pdf), [Zou2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Zou2022_Fine-mapping-from-summary-data-with-the-Sum-of-Single-Effects-model.pdf) |
| Shared signal with expression | [Giambartolomei2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Giambartolomei2014_Bayesian-test-for-colocalisation-between-pairs-of-genetic-association.pdf), [GTEx2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/GTEx2020_The-GTEx-Consortium-atlas-of-genetic-regulatory-effects-across-human-t.pdf), [Kerimov2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Kerimov2021_A-compendium-of-uniformly-processed-human-gene-expression-and-splicing.pdf), [Vosa2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Vosa2021_Large-scale-cis-and-trans-eQTL-analyses-identify-thousands-of-genetic.pdf) |
| Annotation | [Watanabe2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Watanabe2017_Functional-mapping-and-annotation-of-genetic-associations-with-FUMA.pdf) |
| Polygenic scores | [Choi2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Choi2020_Tutorial-a-guide-to-performing-polygenic-risk-score-analyses.pdf), [Prive2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Prive2020_LDpred2-better-faster-stronger.pdf), [Wand2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Wand2021_Improving-reporting-standards-for-polygenic-scores-in-risk-prediction.pdf) |
| Mendelian randomisation | [Hemani2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Hemani2018_The-MR-Base-platform-supports-systematic-causal-inference-across-the-h.pdf), [Bowden2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Bowden2015_Mendelian-randomization-with-invalid-instruments-effect-estimation-and.pdf), [Burgess2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Burgess2019_Guidelines-for-performing-Mendelian-randomization-investigations-updat.pdf), [Skrivankova2021](https://doi.org/10.1001/jama.2021.18236)\* |
| Example trait and region | [VanderHarst2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/VanderHarst2018_Identification-of-64-Novel-Genetic-Loci-Provides-an-Expanded-View-on-t.pdf), [Willer2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/12_gwas/Willer2013_Discovery-and-refinement-of-loci-associated-with-lipid-levels.pdf), [Musunuru2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Musunuru2010_From-noncoding-variant-to-phenotype-via-SORT1-at-the-1p13-cholesterol_from-PMC-XML.pdf) |

**Rules to teach**

- Overlap between base and target samples inflates a polygenic score ([Choi2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Choi2020_Tutorial-a-guide-to-performing-polygenic-risk-score-analyses.pdf), checked)
- LD from another population breaks fine-mapping; check for allele flips ([Zou2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Zou2022_Fine-mapping-from-summary-data-with-the-Sum-of-Single-Effects-model.pdf), to check)

**Figures to reuse**

- Marees2018, Figure 4 (CC BY-NC): Working example of three single nucleotide polymorphisms (SNPs) aggregated into a single individual polygenic ...
- Prive2020, Figure 4 (CC BY): LDpred2 is compared with C+T, SCT, lassosum, PRS-CS and SBayesR in the real data applications using published ...
- Giambartolomei2014, Figure 1 (CC BY): Example of one configuration under different hypotheses.A configuration is represented by one binary vector ...
- Giambartolomei2014, Figure 2 (CC BY): Illustration of the colocalisation results.Negative [SPACE] (A–B, FRK gene and LDL, PP3 >90%) and positive ...
- Zou2022, Figure 1 (CC BY): Example illustrating importance of identifying and correcting allele flips in fine-mapping.In this simulated ...
- Hemani2018, Figure 1 (CC BY): Principles and assumptions behind Mendelian randomization.(A) Diagram illustrating the analogy between ...
- Burgess2019, Figure 4 (CC BY): Directed acyclic graphs illustrating validity and invalidity of instrumental variable assumptions in ...

**Data**

- `gwas/Willer2013_LDL-GLGC`: Summary statistics for LDL cholesterol, HDL cholesterol and triglycerides, and the gene positions of RefSeq Select on hg19 (UCSC). Source: GLGC 2013 joint GWAS. *not fetched*
- `gwas/VanDerHarst2018_CAD_GCST005194`: Summary statistics for coronary artery disease, 122,733 patients and 424,528 others. Source: GWAS Catalog GCST005194. *not fetched*
- `gwas/LDscores_1000G-EUR_zenodo-8182036`: LD scores of European 1000 Genomes samples. Source: Zenodo 8182036. *not fetched*
- `gwas/SORT1-region_1000G-GTEx`: Genotypes of chromosome 1, 109.3 to 110.5 Mb, and the liver eQTL results of the same region. Source: 1000 Genomes; eQTL Catalogue QTD000266. *not fetched*

**To do**

- [ ] Fetch by hand: Skrivankova2021
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Done in three lessons. 13a: LD scores by hand, LD score regression on planted and real results, polygenic scores in five ancestry groups. 13b: SORT1 region with credible sets, SuSiE and coloc by hand, liver eQTL; the result is checked against the variant proven in the laboratory. 13c: Mendelian randomisation of LDL cholesterol on coronary disease, compared with Hemani2018.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 17 papers of module 13</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [BulikSullivan2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/BulikSullivan2015_LD-Score-regression-distinguishes-confounding-from-polygenicity-in-gen.pdf) | [LD Score regression distinguishes confounding from polygenicity in genome-wide association studies](https://doi.org/10.1038/ng.3211) | Nature genetics, 2015 | original | PDF |
| [Wang2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Wang2020_A-simple-new-approach-to-variable-selection-in-regression-with-applica.pdf) | [A simple new approach to variable selection in regression, with application to genetic fine mapping](https://doi.org/10.1111/rssb.12388) | Journal of the Royal Statistical Society. Series B, Statistical methodology, 2020 | original | PDF |
| [Zou2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Zou2022_Fine-mapping-from-summary-data-with-the-Sum-of-Single-Effects-model.pdf) | [Fine-mapping from summary data with the "Sum of Single Effects" model](https://doi.org/10.1371/journal.pgen.1010299) | PLoS genetics, 2022 | original | PDF, CC BY |
| [Giambartolomei2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Giambartolomei2014_Bayesian-test-for-colocalisation-between-pairs-of-genetic-association.pdf) | [Bayesian test for colocalisation between pairs of genetic association studies using summary statistics](https://doi.org/10.1371/journal.pgen.1004383) | PLoS genetics, 2014 | original | PDF, CC BY |
| [Choi2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Choi2020_Tutorial-a-guide-to-performing-polygenic-risk-score-analyses.pdf) | [Tutorial: a guide to performing polygenic risk score analyses](https://doi.org/10.1038/s41596-020-0353-1) | Nature protocols, 2020 | protocol | PDF |
| [Prive2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Prive2020_LDpred2-better-faster-stronger.pdf) | [LDpred2: better, faster, stronger](https://doi.org/10.1093/bioinformatics/btaa1029) | Bioinformatics (Oxford, England), 2021 | original | PDF, CC BY |
| [Hemani2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Hemani2018_The-MR-Base-platform-supports-systematic-causal-inference-across-the-h.pdf) | [The MR-Base platform supports systematic causal inference across the human phenome](https://doi.org/10.7554/elife.34408) | eLife, 2018 | original | PDF, CC BY |
| [Burgess2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Burgess2019_Guidelines-for-performing-Mendelian-randomization-investigations-updat.pdf) | [Guidelines for performing Mendelian randomization investigations: update for summer 2023](https://doi.org/10.12688/wellcomeopenres.15555.3) | Wellcome open research, 2019 | guideline | PDF, CC BY |
| [Skrivankova2021](https://doi.org/10.1001/jama.2021.18236)\* | [Strengthening the Reporting of Observational Studies in Epidemiology Using Mendelian Randomization: The STROBE-MR Statement](https://doi.org/10.1001/jama.2021.18236) | JAMA, 2021 | guideline | no |
| [Bowden2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Bowden2015_Mendelian-randomization-with-invalid-instruments-effect-estimation-and.pdf) | [Mendelian randomization with invalid instruments: effect estimation and bias detection through Egger regression](https://doi.org/10.1093/ije/dyv080) | International journal of epidemiology, 2015 | original | PDF, CC BY |
| [GTEx2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/GTEx2020_The-GTEx-Consortium-atlas-of-genetic-regulatory-effects-across-human-t.pdf) | [The GTEx Consortium atlas of genetic regulatory effects across human tissues](https://doi.org/10.1126/science.aaz1776) | Science (New York, N.Y.), 2020 | resource | PDF |
| [Vosa2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Vosa2021_Large-scale-cis-and-trans-eQTL-analyses-identify-thousands-of-genetic.pdf) | [Large-scale cis- and trans-eQTL analyses identify thousands of genetic loci and polygenic scores that regulate blood gene expression](https://doi.org/10.1038/s41588-021-00913-z) | Nature genetics, 2021 | resource | PDF |
| [Watanabe2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Watanabe2017_Functional-mapping-and-annotation-of-genetic-associations-with-FUMA.pdf) | [Functional mapping and annotation of genetic associations with FUMA](https://doi.org/10.1038/s41467-017-01261-5) | Nature communications, 2017 | original | PDF, CC BY |
| [Wand2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Wand2021_Improving-reporting-standards-for-polygenic-scores-in-risk-prediction.pdf) | [Improving reporting standards for polygenic scores in risk prediction studies](https://doi.org/10.1038/s41586-021-03243-6) | Nature, 2021 | guideline | PDF |
| [VanderHarst2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/VanderHarst2018_Identification-of-64-Novel-Genetic-Loci-Provides-an-Expanded-View-on-t.pdf) | [Identification of 64 Novel Genetic Loci Provides an Expanded View on the Genetic Architecture of Coronary Artery Disease](https://doi.org/10.1161/circresaha.117.312086) | Circulation research, 2018 | data | PDF |
| [Musunuru2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Musunuru2010_From-noncoding-variant-to-phenotype-via-SORT1-at-the-1p13-cholesterol_from-PMC-XML.pdf) | [From noncoding variant to phenotype via SORT1 at the 1p13 cholesterol locus](https://doi.org/10.1038/nature09266) | Nature, 2010 | original | text PDF, no figures |
| [Kerimov2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/13_post_gwas/Kerimov2021_A-compendium-of-uniformly-processed-human-gene-expression-and-splicing.pdf) | [A compendium of uniformly processed human gene expression and splicing quantitative trait loci](https://doi.org/10.1038/s41588-021-00924-w) | Nature genetics, 2021 | core | PDF, CC BY |

</details>

### 14 Bulk RNA-seq

**Question.** Which genes change, by how much, and how sure are we?

**Biology.** Transcription, mRNA, poly-A selection, library composition, biological against technical replicates.

**Mathematics.** TPM; median-of-ratios and TMM; negative binomial $\mathrm{Var}=\mu+\alpha\mu^2$; shrinkage of dispersion and fold change; GLM with design matrix, Wald and likelihood-ratio tests; Benjamini-Hochberg.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Origin and overall plan | [Mortazavi2008](https://doi.org/10.1038/nmeth.1226)\*, [Conesa2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Conesa2016_A-survey-of-best-practices-for-RNA-seq-data-analysis.pdf) |
| Align and count | [Dobin2013](https://doi.org/10.1093/bioinformatics/bts635)\*, [Kim2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Kim2019_Graph-based-genome-alignment-and-genotyping-with-HISAT2-and-HISAT-geno_from-PMC-XML.pdf), [Liao2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Liao2014_featureCounts-an-efficient-general-purpose-program-for-assigning-seque.pdf) |
| Or quantify transcripts directly | [Patro2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Patro2017_Salmon-provides-fast-and-bias-aware-quantification-of-transcript-expre.pdf), [Bray2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Bray2016_Near-optimal-probabilistic-RNA-seq-quantification.pdf), [Soneson2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Soneson2015_Differential-analyses-for-RNA-seq-transcript-level-estimates-improve-g.pdf) |
| Normalise | [Robinson2010tmm](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Robinson2010tmm_A-scaling-normalization-method-for-differential-expression-analysis-of.pdf) |
| Test | [Love2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Love2014_Moderated-estimation-of-fold-change-and-dispersion-for-RNA-seq-data-wi.pdf), [Robinson2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Robinson2010_edgeR-a-Bioconductor-package-for-differential-expression-analysis-of-d.pdf), [Law2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Law2014_voom-Precision-weights-unlock-linear-model-analysis-tools-for-RNA-seq.pdf), [Ritchie2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Ritchie2015_limma-powers-differential-expression-analyses-for-RNA-sequencing-and-m.pdf), [Smyth2004](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Smyth2004_Linear-models-and-empirical-bayes-methods-for-assessing-differential-e.pdf) |
| Shrink fold changes | [Zhu2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Zhu2019_Heavy-tailed-prior-distributions-for-sequence-count-data-removing-the.pdf) |
| Multiple testing | [Benjamini1995](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Benjamini1995_Controlling-the-False-Discovery-Rate-A-Practical-and-Powerful-Approach.pdf) |
| Complete protocols | [Love2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Love2015_RNA-Seq-workflow-gene-level-exploratory-analysis-and-differential-expr.pdf), [Chen2016edger](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Chen2016edger_From-reads-to-genes-to-pathways-differential-expression-analysis-of-RN.pdf), [Law2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Law2016_RNA-seq-analysis-is-easy-as-1-2-3-with-limma-Glimma-and-edgeR.pdf) |
| Biology, in pictures | [Griffith2015rnaseq](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Griffith2015rnaseq_Informatics-for-RNA-Sequencing-A-Web-Resource-for-Analysis-on-the-Clou.pdf), [EscoterTorres2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/EscoterTorres2019_Fighting-the-Fire-Mechanisms-of-Inflammatory-Gene-Regulation-by-the-Gl.pdf) |
| Example data | [Himes2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Himes2014_RNA-Seq-transcriptome-profiling-identifies-CRISPLD2-as-a-glucocorticoi.pdf), [Griffith2015rnaseq](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Griffith2015rnaseq_Informatics-for-RNA-Sequencing-A-Web-Resource-for-Analysis-on-the-Clou.pdf) |

**Rules to teach**

- Three replicates are the minimum for any inference ([Conesa2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Conesa2016_A-survey-of-best-practices-for-RNA-seq-data-analysis.pdf), checked)
- At least six per group, and twelve when small changes matter ([Schurch2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Schurch2016_How-many-biological-replicates-are-needed-in-an-RNA-seq-experiment-and.pdf), checked)
- In large population samples the real FDR of DESeq2 and edgeR can exceed 20% at a target of 5%; the Wilcoxon test held ([Li2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Li2022_Exaggerated-false-positives-by-popular-differential-expression-methods.pdf), checked)

**Figures to reuse**

- Conesa2016, Figure 1 (CC BY): A generic roadmap for RNA-seq computational analyses. The major analysis steps are listed above the lines for ...
- Griffith2015rnaseq, Figure 1 (CC BY): An overview of the central dogma of molecular biology.The flow of genetic information from double-stranded ...
- Griffith2015rnaseq, Figure 2 (CC BY): RNA-seq data generation.A typical RNA-seq experimental workflow involves the isolation of RNA from samples of ...
- Griffith2015rnaseq, Figure 4 (CC BY): RNA-seq library enrichment strategies that influence interpretation and analysis.RNA-seq library construction ...
- Griffith2015rnaseq, Figure 6 (CC BY): Comparison of stranded and unstranded RNA-seq library methods and their influence on interpretation and ...
- EscoterTorres2019, Figure 3 (CC BY): Models for inflammatory gene regulation by the glucocorticoid receptor. Upon ligand binding (GCs), the ...
- Robinson2010tmm, Figure 1 (CC BY): Normalization is required for RNA-seq data. Data from [6] comparing log ratios of (a) technical replicates ...
- Love2014, Figure 1 (CC BY): Shrinkage estimation of dispersion. Plot of dispersion estimates over the average expression strength (A) for ...
- Love2014, Figure 2 (CC BY): Effect of shrinkage on logarithmic fold change estimates. Plots of the (A) MLE (i.e., no shrinkage) and (B) ...
- Schurch2016, Figure 1 (CC BY): Statistical properties of edgeR (exact) as a function of /log2(FC)/ threshold, T, and the number of ...
- Li2022, Figure 1 (CC BY): Exaggerated false DEGs identified by DESeq2 and edgeR from anti-PD-1 therapy RNA-seq datasets. A Barplot ...

**Data**

- `bulk_rnaseq/Himes2014_airway_GSE52778`: Gene counts, airway smooth muscle cells of four donors, with and without dexamethasone. Source: GEO GSE52778, Bioconductor airway. *not fetched*
- `bulk_rnaseq/Griffith_HBR-UHR-ERCC-chr22_genomedata`: Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22. Source: genomedata.org rnaseq-tutorial. *not fetched*

**To do**

- [ ] Fetch by hand: Mortazavi2008, Dobin2013
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: HBR/UHR from FASTQ to counts with the spike-ins as truth; airway with DESeq2, edgeR and limma-voom, design ~ cell + dex; forgetting the pairing as a counter-example.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 22 papers of module 14</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Mortazavi2008](https://doi.org/10.1038/nmeth.1226)\* | [Mapping and quantifying mammalian transcriptomes by RNA-Seq](https://doi.org/10.1038/nmeth.1226) | Nature methods, 2008 | original | no |
| [Conesa2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Conesa2016_A-survey-of-best-practices-for-RNA-seq-data-analysis.pdf) | [A survey of best practices for RNA-seq data analysis](https://doi.org/10.1186/s13059-016-0881-8) | Genome biology, 2016 | guideline | PDF, CC BY |
| [Dobin2013](https://doi.org/10.1093/bioinformatics/bts635)\* | [STAR: ultrafast universal RNA-seq aligner](https://doi.org/10.1093/bioinformatics/bts635) | Bioinformatics (Oxford, England), 2013 | original | no |
| [Patro2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Patro2017_Salmon-provides-fast-and-bias-aware-quantification-of-transcript-expre.pdf) | [Salmon provides fast and bias-aware quantification of transcript expression](https://doi.org/10.1038/nmeth.4197) | Nature methods, 2017 | original | PDF |
| [Kim2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Kim2019_Graph-based-genome-alignment-and-genotyping-with-HISAT2-and-HISAT-geno_from-PMC-XML.pdf) | [Graph-based genome alignment and genotyping with HISAT2 and HISAT-genotype](https://doi.org/10.1038/s41587-019-0201-4) | Nature biotechnology, 2019 | original | text PDF, no figures |
| [Liao2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Liao2014_featureCounts-an-efficient-general-purpose-program-for-assigning-seque.pdf) | [featureCounts: an efficient general purpose program for assigning sequence reads to genomic features](https://doi.org/10.1093/bioinformatics/btt656) | Bioinformatics (Oxford, England), 2014 | original | PDF |
| [Soneson2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Soneson2015_Differential-analyses-for-RNA-seq-transcript-level-estimates-improve-g.pdf) | [Differential analyses for RNA-seq: transcript-level estimates improve gene-level inferences](https://doi.org/10.12688/f1000research.7563.2) | F1000Research, 2015 | original | PDF, CC BY |
| [Love2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Love2014_Moderated-estimation-of-fold-change-and-dispersion-for-RNA-seq-data-wi.pdf) | [Moderated estimation of fold change and  dispersion for RNA-seq data with DESeq2](https://doi.org/10.1186/s13059-014-0550-8) | Genome biology, 2014 | original | PDF, CC BY |
| [Robinson2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Robinson2010_edgeR-a-Bioconductor-package-for-differential-expression-analysis-of-d.pdf) | [edgeR: a Bioconductor package for differential expression analysis of digital gene expression data](https://doi.org/10.1093/bioinformatics/btp616) | Bioinformatics (Oxford, England), 2010 | original | PDF, CC BY-NC |
| [Robinson2010tmm](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Robinson2010tmm_A-scaling-normalization-method-for-differential-expression-analysis-of.pdf) | [A scaling normalization method for differential expression analysis of RNA-seq data](https://doi.org/10.1186/gb-2010-11-3-r25) | Genome biology, 2010 | statistics | PDF, CC BY |
| [Law2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Law2014_voom-Precision-weights-unlock-linear-model-analysis-tools-for-RNA-seq.pdf) | [voom: Precision weights unlock linear model analysis tools for RNA-seq read counts](https://doi.org/10.1186/gb-2014-15-2-r29) | Genome biology, 2014 | original | PDF, CC BY |
| [Love2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Love2015_RNA-Seq-workflow-gene-level-exploratory-analysis-and-differential-expr.pdf) | [RNA-Seq workflow: gene-level exploratory analysis and differential expression](https://doi.org/10.12688/f1000research.7035.1) | F1000Research, 2015 | protocol | PDF, CC BY |
| [Chen2016edger](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Chen2016edger_From-reads-to-genes-to-pathways-differential-expression-analysis-of-RN.pdf) | [From reads to genes to pathways: differential expression analysis of RNA-Seq experiments using Rsubread and the edgeR quasi-likelihood pipeline](https://doi.org/10.12688/f1000research.8987.2) | F1000Research, 2016 | protocol | PDF, CC BY |
| [Law2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Law2016_RNA-seq-analysis-is-easy-as-1-2-3-with-limma-Glimma-and-edgeR.pdf) | [RNA-seq analysis is easy as 1-2-3 with limma, Glimma and edgeR](https://doi.org/10.12688/f1000research.9005.3) | F1000Research, 2016 | protocol | PDF, CC BY |
| [Schurch2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Schurch2016_How-many-biological-replicates-are-needed-in-an-RNA-seq-experiment-and.pdf) | [How many biological replicates are needed in an RNA-seq experiment and which differential expression tool should you use?](https://doi.org/10.1261/rna.053959.115) | RNA (New York, N.Y.), 2016 | benchmark | PDF, CC BY |
| [Himes2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Himes2014_RNA-Seq-transcriptome-profiling-identifies-CRISPLD2-as-a-glucocorticoi.pdf) | [RNA-Seq transcriptome profiling identifies CRISPLD2 as a glucocorticoid responsive gene that modulates cytokine function in airway smooth muscle cells](https://doi.org/10.1371/journal.pone.0099625) | PloS one, 2014 | data | PDF, CC BY |
| [Zhu2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Zhu2019_Heavy-tailed-prior-distributions-for-sequence-count-data-removing-the.pdf) | [Heavy-tailed prior distributions for sequence count data: removing the noise and preserving large differences](https://doi.org/10.1093/bioinformatics/bty895) | Bioinformatics (Oxford, England), 2019 | statistics | PDF, CC BY-NC |
| [Li2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Li2022_Exaggerated-false-positives-by-popular-differential-expression-methods.pdf) | [Exaggerated false positives by popular differential expression methods when analyzing human population samples](https://doi.org/10.1186/s13059-022-02648-4) | Genome biology, 2022 | benchmark | PDF, CC BY |
| [Ritchie2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Ritchie2015_limma-powers-differential-expression-analyses-for-RNA-sequencing-and-m.pdf) | [limma powers differential expression analyses for RNA-sequencing and microarray studies](https://doi.org/10.1093/nar/gkv007) | Nucleic acids research, 2015 | original | PDF, CC BY |
| [Benjamini1995](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Benjamini1995_Controlling-the-False-Discovery-Rate-A-Practical-and-Powerful-Approach.pdf) | [Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x) | Journal of the Royal Statistical Society Series B: Statistical Methodology, 1995 | statistics | PDF |
| [Griffith2015rnaseq](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Griffith2015rnaseq_Informatics-for-RNA-Sequencing-A-Web-Resource-for-Analysis-on-the-Clou.pdf) | [Informatics for RNA Sequencing: A Web Resource for Analysis on the Cloud](https://doi.org/10.1371/journal.pcbi.1004393) | PLoS computational biology, 2015 | protocol | PDF, CC BY |
| [EscoterTorres2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/EscoterTorres2019_Fighting-the-Fire-Mechanisms-of-Inflammatory-Gene-Regulation-by-the-Gl.pdf) | [Fighting the Fire: Mechanisms of Inflammatory Gene Regulation by the Glucocorticoid Receptor](https://doi.org/10.3389/fimmu.2019.01859) | Frontiers in immunology, 2019 | review | PDF, CC BY |

Stored with another module: [Williams2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Williams2016_Trimming-of-sequence-reads-alters-RNA-Seq-gene-expression-estimates.pdf), [Liao2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/03_read_quality_control/Liao2020_Read-trimming-is-not-required-for-mapping-and-quantification-of-RNA-se.pdf), [Smyth2004](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Smyth2004_Linear-models-and-empirical-bayes-methods-for-assessing-differential-e.pdf)

</details>

### 15 Isoforms, splicing and long-read RNA

**Question.** Does the gene change, or the mixture of its transcripts?

**Biology.** Alternative splicing, exon usage, isoform switches, full-length reads.

**Mathematics.** Percent spliced in; exon-by-condition interaction in a GLM; Dirichlet-multinomial proportions; two-stage FDR; assembly as network flow.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Exon usage | [Anders2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Anders2012_Detecting-differential-usage-of-exons-from-RNA-seq-data.pdf) |
| Splicing events | [Shen2014](https://doi.org/10.1073/pnas.1419161111)\*, [Li2018leafcutter](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Li2018leafcutter_Annotation-free-quantification-of-RNA-splicing-using-LeafCutter.pdf) |
| Transcript usage | [Love2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Love2018_Swimming-downstream-statistical-analysis-of-differential-transcript-us.pdf), [Nowicka2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Nowicka2016_DRIMSeq-a-Dirichlet-multinomial-framework-for-multivariate-count-outco.pdf), [VandenBerge2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/VandenBerge2017_stageR-a-general-stage-wise-method-for-controlling-the-gene-level-fals.pdf) |
| Assembly | [Pertea2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Pertea2015_StringTie-enables-improved-reconstruction-of-a-transcriptome-from-RNA_from-PMC-XML.pdf), [Pertea2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Pertea2016_Transcript-level-expression-analysis-of-RNA-seq-experiments-with-HISAT_from-PMC-XML.pdf), [Kovaka2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Kovaka2019_Transcriptome-assembly-from-long-read-RNA-seq-alignments-with-StringTi.pdf), [Pertea2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Pertea2020_GFF-Utilities-GffRead-and-GffCompare.pdf), [Haas2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Haas2013_De-novo-transcript-sequence-reconstruction-from-RNA-seq-using-the-Trin_from-PMC-XML.pdf) |
| Long reads | [Chen2023bambu](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Chen2023bambu_Context-aware-transcript-quantification-from-long-read-RNA-seq-data-wi.pdf), [Tardaguila2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Tardaguila2018_SQANTI-extensive-characterization-of-long-read-transcript-sequences-fo.pdf), [PardoPalacios2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/PardoPalacios2024_Systematic-assessment-of-long-read-RNA-seq-methods-for-transcript-iden.pdf), [ZareJousheghani2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/ZareJousheghani2025_Oarfish-enhanced-probabilistic-modeling-leads-to-improved-accuracy-in.pdf), [Chen2025sgnex](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Chen2025sgnex_A-systematic-benchmark-of-Nanopore-long-read-RNA-sequencing-for-transc.pdf) |
| Spike-ins with known isoforms | [Hardwick2016](https://doi.org/10.1038/nmeth.3958)\*, [Chen2025sgnex](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Chen2025sgnex_A-systematic-benchmark-of-Nanopore-long-read-RNA-sequencing-for-transc.pdf) |
| Biology | [Liu2022splicing](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Liu2022splicing_Alternative-Splicing-and-Isoforms-From-Mechanisms-to-Diseases.pdf) |

**Figures to reuse**

- Liu2022splicing, Figure 1 (CC BY): Schematic figure representing seven modes of alternative splicing of pre-mRNA: cassette exon, intron ...
- Liu2022splicing, Figure 2 (CC BY): Schematic representation of CCND1 pre-mRNA splicing mechanism, isoforms, and nuclear transport.
- Liu2022splicing, Figure 4 (CC BY): Graphical representation of assembly of alternative splicing factors (hnRNPA1, SRSF7, SRSF3, and NOVA1) on ...
- Chen2025sgnex, Figure 1 (CC BY): Overview of the SG-NEx datasets and processing pipeline.a, Seven human cell lines were sequenced with ...
- Tardaguila2018, Figure 1 (CC BY): Overview of the experimental model and SQANTI analysis. (A) SQANTI workflow. Two main functions are part of ...
- Anders2012, Figure 1 (CC BY-NC): Flattening of gene models: This (fictional) gene has three annotated transcripts involving three exons (light ...
- Anders2012, Figure 3 (CC BY-NC): The treatment of knocking down the splicing factor pasilla affects the fourth exon (counting bin E004) of the ...
- Love2018, Figure 1 (CC BY): Diagram of the methods presented in this workflow.The left side shows two paths for performing differential ...

**Data**

- `isoforms/Chen2025_SG-NEx-sequins`: Sequin spike-ins with known isoforms and amounts (mixtures V1 and V2), nanopore and Illumina reads, 40 % and 10 % of the reads. The pasilla exon counts of part B come with the Bioconductor package. Source: SG-NEx, AWS open data sg-nex-data. *not fetched*

**To do**

- [ ] Fetch by hand: Shen2014, Hardwick2016
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Sequins from SG-NEx (known isoforms, known amounts): tails, introns, EM, assembly, hidden isoforms, long against short reads; DEXSeq on pasilla with Ten-m and a mock comparison; DRIMSeq and stageR on sequins with known changes.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 18 papers of module 15</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Anders2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Anders2012_Detecting-differential-usage-of-exons-from-RNA-seq-data.pdf) | [Detecting differential usage of exons from RNA-seq data](https://doi.org/10.1101/gr.133744.111) | Genome research, 2012 | original | PDF, CC BY-NC |
| [Shen2014](https://doi.org/10.1073/pnas.1419161111)\* | [rMATS: robust and flexible detection of differential alternative splicing from replicate RNA-Seq data](https://doi.org/10.1073/pnas.1419161111) | Proceedings of the National Academy of Sciences of the United States of America, 2014 | original | no |
| [Pertea2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Pertea2015_StringTie-enables-improved-reconstruction-of-a-transcriptome-from-RNA_from-PMC-XML.pdf) | [StringTie enables improved reconstruction of a transcriptome from RNA-seq reads](https://doi.org/10.1038/nbt.3122) | Nature biotechnology, 2015 | original | text PDF, no figures |
| [Pertea2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Pertea2016_Transcript-level-expression-analysis-of-RNA-seq-experiments-with-HISAT_from-PMC-XML.pdf) | [Transcript-level expression analysis of RNA-seq experiments with HISAT, StringTie and Ballgown](https://doi.org/10.1038/nprot.2016.095) | Nature protocols, 2016 | protocol | text PDF, no figures |
| [Li2018leafcutter](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Li2018leafcutter_Annotation-free-quantification-of-RNA-splicing-using-LeafCutter.pdf) | [Annotation-free quantification of RNA splicing using LeafCutter](https://doi.org/10.1038/s41588-017-0004-9) | Nature genetics, 2018 | original | PDF |
| [Love2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Love2018_Swimming-downstream-statistical-analysis-of-differential-transcript-us.pdf) | [Swimming downstream: statistical analysis of differential transcript usage following Salmon quantification](https://doi.org/10.12688/f1000research.15398.3) | F1000Research, 2018 | protocol | PDF, CC BY |
| [PardoPalacios2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/PardoPalacios2024_Systematic-assessment-of-long-read-RNA-seq-methods-for-transcript-iden.pdf) | [Systematic assessment of long-read RNA-seq methods for transcript identification and quantification](https://doi.org/10.1038/s41592-024-02298-3) | Nature methods, 2024 | benchmark | PDF, CC BY |
| [Chen2023bambu](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Chen2023bambu_Context-aware-transcript-quantification-from-long-read-RNA-seq-data-wi.pdf) | [Context-aware transcript quantification from long-read RNA-seq data with Bambu](https://doi.org/10.1038/s41592-023-01908-w) | Nature methods, 2023 | original | PDF |
| [Tardaguila2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Tardaguila2018_SQANTI-extensive-characterization-of-long-read-transcript-sequences-fo.pdf) | [SQANTI: extensive characterization of long-read transcript sequences for quality control in full-length transcriptome identification and quantification](https://doi.org/10.1101/gr.222976.117) | Genome research, 2018 | original | PDF, CC BY |
| [Haas2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Haas2013_De-novo-transcript-sequence-reconstruction-from-RNA-seq-using-the-Trin_from-PMC-XML.pdf) | [De novo transcript sequence reconstruction from RNA-seq using the Trinity platform for reference generation and analysis](https://doi.org/10.1038/nprot.2013.084) | Nature protocols, 2013 | protocol | text PDF, no figures |
| [Chen2025sgnex](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Chen2025sgnex_A-systematic-benchmark-of-Nanopore-long-read-RNA-sequencing-for-transc.pdf) | [A systematic benchmark of Nanopore long-read RNA sequencing for transcript-level analysis in human cell lines](https://doi.org/10.1038/s41592-025-02623-4) | Nature methods, 2025 | data | PDF, CC BY |
| [Liu2022splicing](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Liu2022splicing_Alternative-Splicing-and-Isoforms-From-Mechanisms-to-Diseases.pdf) | [Alternative Splicing and Isoforms: From Mechanisms to Diseases](https://doi.org/10.3390/genes13030401) | Genes, 2022 | review | PDF, CC BY |
| [Hardwick2016](https://doi.org/10.1038/nmeth.3958)\* | [Spliced synthetic genes as internal controls in RNA sequencing experiments](https://doi.org/10.1038/nmeth.3958) | Nature methods, 2016 | original | no |
| [Kovaka2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Kovaka2019_Transcriptome-assembly-from-long-read-RNA-seq-alignments-with-StringTi.pdf) | [Transcriptome assembly from long-read RNA-seq alignments with StringTie2](https://doi.org/10.1186/s13059-019-1910-1) | Genome biology, 2019 | original | PDF, CC BY |
| [Pertea2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Pertea2020_GFF-Utilities-GffRead-and-GffCompare.pdf) | [GFF Utilities: GffRead and GffCompare](https://doi.org/10.12688/f1000research.23297.2) | F1000Research, 2020 | original | PDF, CC BY |
| [ZareJousheghani2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/ZareJousheghani2025_Oarfish-enhanced-probabilistic-modeling-leads-to-improved-accuracy-in.pdf) | [Oarfish: enhanced probabilistic modeling leads to improved accuracy in long read transcriptome quantification](https://doi.org/10.1093/bioinformatics/btaf240) | Bioinformatics (Oxford, England), 2025 | original | PDF, CC BY |
| [Nowicka2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/Nowicka2016_DRIMSeq-a-Dirichlet-multinomial-framework-for-multivariate-count-outco.pdf) | [DRIMSeq: a Dirichlet-multinomial framework for multivariate count outcomes in genomics](https://doi.org/10.12688/f1000research.8900.2) | F1000Research, 2016 | original | PDF, CC BY |
| [VandenBerge2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/15_isoforms_and_splicing/VandenBerge2017_stageR-a-general-stage-wise-method-for-controlling-the-gene-level-fals.pdf) | [stageR: a general stage-wise method for controlling the gene-level false discovery rate in differential expression and differential transcript usage](https://doi.org/10.1186/s13059-017-1277-0) | Genome biology, 2017 | original | PDF, CC BY |

</details>

### 16 Small RNA

**Question.** Which microRNAs are present, what do they regulate, and can the counts be trusted?

**Biology.** Biogenesis (Drosha, Dicer), hairpin, star strand, seed, isomiRs, target repression, ligation of adapters.

**Mathematics.** Folding as counting pairs; log-odds score of a hairpin; seed-match search with a second reason; r2 of a prediction; why ratios can be right when counts are wrong; TMM.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Biology | [Bartel2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Bartel2018_Metazoan-MicroRNAs_from-PMC-XML.pdf), [OBrien2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/OBrien2018_Overview-of-MicroRNA-Biogenesis-Mechanisms-of-Actions-and-Circulation.pdf) |
| Discover and count | [Friedlander2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Friedlander2012_miRDeep2-accurately-identifies-known-and-hundreds-of-novel-microRNA-ge.pdf) |
| Folding | [Lorenz2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Lorenz2011_ViennaRNA-Package-2-0.pdf) |
| Reference collections | [Kozomara2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Kozomara2019_miRBase-from-microRNA-sequences-to-function.pdf), [Fromm2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Fromm2022_MirGeneDB-2-1-toward-a-complete-sampling-of-all-major-animal-phyla.pdf) |
| Targets | [Agarwal2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Agarwal2015_Predicting-effective-microRNA-target-sites-in-mammalian-mRNAs.pdf) |
| Seventeen microRNAs put into cells (data) | [McGeary2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/McGeary2019_The-biochemical-basis-of-microRNA-targeting-efficacy.pdf) |
| Ligation bias | [Fuchs2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Fuchs2015_Bias-in-ligation-based-small-RNA-sequencing-library-construction-is-de.pdf) |
| Pools of known content (data) | [Giraldez2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Giraldez2018_Comprehensive-multi-center-assessment-of-small-RNA-seq-methods-for-qua.pdf) |
| Workflow advice | [Potla2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Potla2021_A-bioinformatics-approach-to-microRNA-sequencing-analysis.pdf) |

**Figures to reuse**

- OBrien2018, Figure 1 (CC BY): MicroRNA biogenesis and mechanism of action. Canonical miRNA biogenesis begins with the generation of the ...
- Friedlander2012, Figure 2 (CC BY-NC): Novel human miRNA detected in three independent liver samples. The upper left table gives the miRDeep2 score ...
- Agarwal2015, Figure 7 (CC BY): Example display of TargetScan7 predictions.The example shows a TargetScanHuman page for the 3′ UTR of the ...
- Agarwal2015, Figure 1 (CC BY): Inefficacy of recently reported non-canonical sites.(A) Response of mRNAs to the loss of miRNAs, comparing ...
- Fuchs2015, Figure 1 (CC BY): Typical HTS library construction scheme for miRNAs.An RNA sample is subjected to a ligation reaction to ...
- Fuchs2015, Figure 6 (CC BY): HTS results from libraries made with the miRXplore Universal Reference and new adaptors.The adaptors used in ...

**Data**

- `small_rna/Friedlander2012_miRDeep2-tutorial_github`: C. elegans small RNA reads and one genome cluster, the miRDeep2 tutorial. Source: github rajewsky-lab/mirdeep2. *not fetched*
- `small_rna/Kozomara2019_miRBase`: hairpins and mature sequences of all described microRNAs. Source: miRBase 23.1. *not fetched*
- `small_rna/Fromm2022_MirGeneDB`: hand-checked hairpins of worm and human, mature sequences of human. Source: MirGeneDB. *not fetched*
- `small_rna/McGeary2019_HeLa-transfections_GSE140217`: messengers of HeLa cells after 17 microRNA transfections, with annotation and sequences. Source: GEO GSE140217, NCBI nuccore. *not fetched*
- `small_rna/Giraldez2018_known-pools_GSE94586`: counts of synthetic small RNA pools with known amounts, 25 sets of laboratory and protocol. Source: GEO GSE94584 and GSE94585. *not fetched*

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `proteins`, module Dockerfile on top
- [x] Analysis: Done, three lessons. 16a (Python): worm reads to microRNAs, own steps against mapper.pl, bowtie, RNAfold and miRDeep2; one hidden microRNA must be found; the score rebuilt by hand. 16b (Python): a blind word search finds the seed of 17 given microRNAs; site types, places and a prediction for unseen microRNAs. 16c (R): synthetic pools of known content; wrong counts, right ratios, twins, TMM and its limit, edgeR against the truth, mixed protocols.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 11 papers of module 16</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Friedlander2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Friedlander2012_miRDeep2-accurately-identifies-known-and-hundreds-of-novel-microRNA-ge.pdf) | [miRDeep2 accurately identifies known and hundreds of novel microRNA genes in seven animal clades](https://doi.org/10.1093/nar/gkr688) | Nucleic acids research, 2012 | original | PDF, CC BY-NC |
| [Kozomara2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Kozomara2019_miRBase-from-microRNA-sequences-to-function.pdf) | [miRBase: from microRNA sequences to function](https://doi.org/10.1093/nar/gky1141) | Nucleic acids research, 2019 | resource | PDF, CC BY |
| [Fromm2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Fromm2022_MirGeneDB-2-1-toward-a-complete-sampling-of-all-major-animal-phyla.pdf) | [MirGeneDB 2.1: toward a complete sampling of all major animal phyla](https://doi.org/10.1093/nar/gkab1101) | Nucleic acids research, 2022 | resource | PDF, CC BY |
| [Bartel2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Bartel2018_Metazoan-MicroRNAs_from-PMC-XML.pdf) | [Metazoan MicroRNAs](https://doi.org/10.1016/j.cell.2018.03.006) | Cell, 2018 | review | text PDF, no figures |
| [Potla2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Potla2021_A-bioinformatics-approach-to-microRNA-sequencing-analysis.pdf) | [A bioinformatics approach to microRNA-sequencing analysis](https://doi.org/10.1016/j.ocarto.2020.100131) | Osteoarthritis and cartilage open, 2021 | guideline | PDF |
| [Agarwal2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Agarwal2015_Predicting-effective-microRNA-target-sites-in-mammalian-mRNAs.pdf) | [Predicting effective microRNA target sites in mammalian mRNAs](https://doi.org/10.7554/elife.05005) | eLife, 2015 | original | PDF, CC BY |
| [Giraldez2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Giraldez2018_Comprehensive-multi-center-assessment-of-small-RNA-seq-methods-for-qua.pdf) | [Comprehensive multi-center assessment of small RNA-seq methods for quantitative miRNA profiling](https://doi.org/10.1038/nbt.4183) | Nature biotechnology, 2018 | data | PDF |
| [McGeary2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/McGeary2019_The-biochemical-basis-of-microRNA-targeting-efficacy.pdf) | [The biochemical basis of microRNA targeting efficacy](https://doi.org/10.1126/science.aav1741) | Science (New York, N.Y.), 2019 | data | PDF |
| [OBrien2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/OBrien2018_Overview-of-MicroRNA-Biogenesis-Mechanisms-of-Actions-and-Circulation.pdf) | [Overview of MicroRNA Biogenesis, Mechanisms of Actions, and Circulation](https://doi.org/10.3389/fendo.2018.00402) | Frontiers in endocrinology, 2018 | review | PDF, CC BY |
| [Lorenz2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Lorenz2011_ViennaRNA-Package-2-0.pdf) | [ViennaRNA Package 2.0](https://doi.org/10.1186/1748-7188-6-26) | Algorithms for molecular biology : AMB, 2011 | tool | PDF, CC BY |
| [Fuchs2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/16_small_rna/Fuchs2015_Bias-in-ligation-based-small-RNA-sequencing-library-construction-is-de.pdf) | [Bias in ligation-based small RNA sequencing library construction is determined by adaptor and RNA structure](https://doi.org/10.1371/journal.pone.0126049) | PloS one, 2015 | method | PDF, CC BY |

</details>

### 17 Translation and RNA-binding proteins

**Question.** Which mRNAs are translated, and which proteins sit on them?

**Biology.** Ribosome footprints, reading frame, uORFs, translation efficiency, crosslinking, m6A.

**Mathematics.** P-site offset, 3-nt periodicity; translation efficiency as an interaction term in a GLM; enrichment over size-matched input.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Ribosome profiling | [Ingolia2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Ingolia2009_Genome-wide-analysis-in-vivo-of-translation-with-nucleotide-resolution_from-PMC-XML.pdf), [Ingolia2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Ingolia2012_The-ribosome-profiling-strategy-for-monitoring-translation-in-vivo-by_from-PMC-XML.pdf) |
| P-sites and frame | [Lauria2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Lauria2018_riboWaltz-Optimization-of-ribosome-P-site-positioning-in-ribosome-prof.pdf) |
| Change in translation | [Xiao2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Xiao2016_Genome-wide-assessment-of-differential-translations-with-ribosome-prof.pdf), [Chothani2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Chothani2019_deltaTE-Detection-of-Translationally-Regulated-Genes-by-Integrative-An.pdf) |
| CLIP | [VanNostrand2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/VanNostrand2016_Robust-transcriptome-wide-discovery-of-RNA-binding-protein-binding-sit.pdf), [VanNostrand2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/VanNostrand2020_Principles-of-RNA-processing-from-analysis-of-enhanced-CLIP-maps-for-1.pdf) |
| RNA methylation | [Dominissini2012](https://doi.org/10.1038/nature11112)\*, [Linder2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Linder2015_Single-nucleotide-resolution-mapping-of-m6A-and-m6Am-throughout-the-tr.pdf) |

**Figures to reuse**

- Lauria2018, Figure 1 (CC BY): (A) Schematic representation of the P-site offset. Two offsets can be defined, one for each extremity of the ...
- Lauria2018, Figure 3 (CC BY): (A) Percentage of P-sites in the three frames (Periodicity score) along the 5’ UTR, CDS and 3’ UTR from ...
- Chothani2019, Figure 1 (CC BY): Transcriptional and translational regulation (A). Genome‐wide quantification of mRNA counts and ...
- VanNostrand2020, Figure 1 (CC BY): Two hundred twenty-three eCLIP datasets profile targets for 150 RNA binding proteins. a Colors indicate RBPs ...
- VanNostrand2020, Figure 6 (CC BY): Meta-exon plots reveal intronic regulatory roles. a Each line indicates the presence (in blue) of a ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `ribosome_profiling/Lauria2018_riboWaltz-example_bioconductor`: Mouse ribosome footprints in transcript coordinates. Source: riboWaltz package. *not fetched*
- `translation/Ingolia2009_yeast-footprints_GSE13750`: yeast ribosome footprints and mRNA pieces, fed and starved; genome and genes of 2008. Source: GEO GSE13750, UCSC sacCer2. *not fetched*
- `translation/Chothani2019_deltaTE-fibroblasts_github`: counts of footprints and RNA of fibroblasts of 4 donors, with the published results. Source: GitHub SGDDNB/translational_regulation. *not fetched*
- `translation/VanNostrand2020_eCLIP-peaks_ENCODE`: eCLIP peaks of RBFOX2, TARDBP, HNRNPC, U2AF2 and PUM2. Source: ENCODE. *not fetched*
- `translation/Linder2015_miCLIP-m6A_GSE63753`: m6A sites of HEK293 cells at single letters. Source: GEO GSE63753. *not fetched*

**Notes**

- The package riboWaltz is not in Bioconductor 3.24. It is installed from its own source at a fixed commit, in the Dockerfile of this module.

**To do**

- [ ] Fetch by hand: Dominissini2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Done in three lessons in R. (a) Yeast footprints of Ingolia 2009: genome version, length, offset by hand and with riboWaltz, reading frame, codons, the small frames of GCN4, a blind search for genes that change the frame. (b) Translation efficiency: GCN4 in starved yeast; the published fibroblast analysis repeated with the same 1,009 genes; four methods on simulated counts with known truth. (c) eCLIP peaks of five proteins: input control, repeats, blind search for words, exact position, splice sites; m6A sites from miCLIP, moved from hg19 to hg38, DRACH and the stop codon.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 9 papers of module 17</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Ingolia2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Ingolia2009_Genome-wide-analysis-in-vivo-of-translation-with-nucleotide-resolution_from-PMC-XML.pdf) | [Genome-wide analysis in vivo of translation with nucleotide resolution using ribosome profiling](https://doi.org/10.1126/science.1168978) | Science (New York, N.Y.), 2009 | original | text PDF, no figures |
| [Ingolia2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Ingolia2012_The-ribosome-profiling-strategy-for-monitoring-translation-in-vivo-by_from-PMC-XML.pdf) | [The ribosome profiling strategy for monitoring translation in vivo by deep sequencing of ribosome-protected mRNA fragments](https://doi.org/10.1038/nprot.2012.086) | Nature protocols, 2012 | protocol | text PDF, no figures |
| [Lauria2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Lauria2018_riboWaltz-Optimization-of-ribosome-P-site-positioning-in-ribosome-prof.pdf) | [riboWaltz: Optimization of ribosome P-site positioning in ribosome profiling data](https://doi.org/10.1371/journal.pcbi.1006169) | PLoS computational biology, 2018 | original | PDF, CC BY |
| [VanNostrand2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/VanNostrand2016_Robust-transcriptome-wide-discovery-of-RNA-binding-protein-binding-sit.pdf) | [Robust transcriptome-wide discovery of RNA-binding protein binding sites with enhanced CLIP (eCLIP)](https://doi.org/10.1038/nmeth.3810) | Nature methods, 2016 | original | PDF |
| [VanNostrand2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/VanNostrand2020_Principles-of-RNA-processing-from-analysis-of-enhanced-CLIP-maps-for-1.pdf) | [Principles of RNA processing from analysis of enhanced CLIP maps for 150 RNA binding proteins](https://doi.org/10.1186/s13059-020-01982-9) | Genome biology, 2020 | guideline | PDF, CC BY |
| [Xiao2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Xiao2016_Genome-wide-assessment-of-differential-translations-with-ribosome-prof.pdf) | [Genome-wide assessment of differential translations with ribosome profiling data](https://doi.org/10.1038/ncomms11194) | Nature communications, 2016 | original | PDF, CC BY |
| [Dominissini2012](https://doi.org/10.1038/nature11112)\* | [Topology of the human and mouse m6A RNA methylomes revealed by m6A-seq](https://doi.org/10.1038/nature11112) | Nature, 2012 | original | no |
| [Chothani2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Chothani2019_deltaTE-Detection-of-Translationally-Regulated-Genes-by-Integrative-An.pdf) | [deltaTE: Detection of Translationally Regulated Genes by Integrative Analysis of Ribo-seq and RNA-seq Data](https://doi.org/10.1002/cpmb.108) | Current protocols in molecular biology, 2019 | original | PDF, CC BY |
| [Linder2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/17_translation_and_rna_binding/Linder2015_Single-nucleotide-resolution-mapping-of-m6A-and-m6Am-throughout-the-tr.pdf) | [Single-nucleotide-resolution mapping of m6A and m6Am throughout the transcriptome](https://doi.org/10.1038/nmeth.3453) | Nature methods, 2015 | original | PDF |

</details>

### 18 Microarrays

**Question.** How do we read the largest archive of expression data?

**Biology.** Hybridisation, probe sets, background, batch.

**Mathematics.** Quantile normalisation; median polish (RMA); moderated $t$ with $\tilde s_g^2=\frac{d_0s_0^2+d_gs_g^2}{d_0+d_g}$; ComBat.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Normalise and summarise | [Irizarry2003](https://doi.org/10.1093/biostatistics/4.2.249)\*, [Bolstad2003](https://doi.org/10.1093/bioinformatics/19.2.185)\* |
| Test | [Smyth2004](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Smyth2004_Linear-models-and-empirical-bayes-methods-for-assessing-differential-e.pdf), [Ritchie2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Ritchie2015_limma-powers-differential-expression-analyses-for-RNA-sequencing-and-m.pdf) |
| Batch effects | [Leek2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Leek2010_Tackling-the-widespread-and-critical-impact-of-batch-effects-in-high-t_from-PMC-XML.pdf), [Johnson2007](https://doi.org/10.1093/biostatistics/kxj037)\* |
| Full protocol | [Klaus2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Klaus2018_An-end-to-end-workflow-for-differential-gene-expression-using-Affymetr.pdf), [Palmieri2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Palmieri2015_Genome-wide-Pathway-Analysis-Using-Gene-Expression-Data-of-Colonic-Muc.pdf) |
| Biology and review | [Jaksik2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Jaksik2015_Microarray-experiments-and-factors-which-affect-their-reliability.pdf), [Guan2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Guan2019_A-Comprehensive-Review-and-Update-on-the-Pathogenesis-of-Inflammatory.pdf) |

**Figures to reuse**

- Jaksik2015, Figure 1 (CC BY): Microarray schematics. a Probes corresponding to the characteristic fragments of a given gene are placed in ...
- Jaksik2015, Figure 2 (CC BY): Individual steps of a microarray experiment. After isolation of sample mRNA (1) synthesis of cDNA ...
- Ritchie2015, Figure 1 (CC BY): Schematic of the major components that are central to any limma analysis. For each gene g, we have a vector ...

**Data**

- `microarray/Klaus2018_Palmieri-IBD_E-MTAB-2967`: Affymetrix arrays, inflamed and non-inflamed colon of the same patients. Source: ArrayExpress E-MTAB-2967. *not fetched; the download step still has to be written*

**To do**

- [ ] Fetch by hand: Irizarry2003, Bolstad2003, Johnson2007
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: E-MTAB-2967 with the published workflow, inflamed against non-inflamed tissue of the same patient; RMA and moderated t by hand; mixed labels; three batch designs with a planted shift.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 9 papers of module 18</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Irizarry2003](https://doi.org/10.1093/biostatistics/4.2.249)\* | [Exploration, normalization, and summaries of high density oligonucleotide array probe level data](https://doi.org/10.1093/biostatistics/4.2.249) | Biostatistics (Oxford, England), 2003 | original | no |
| [Smyth2004](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Smyth2004_Linear-models-and-empirical-bayes-methods-for-assessing-differential-e.pdf) | [Linear models and empirical bayes methods for assessing differential expression in microarray experiments](https://doi.org/10.2202/1544-6115.1027) | Statistical applications in genetics and molecular biology, 2004 | statistics | PDF |
| [Bolstad2003](https://doi.org/10.1093/bioinformatics/19.2.185)\* | [A comparison of normalization methods for high density oligonucleotide array data based on variance and bias](https://doi.org/10.1093/bioinformatics/19.2.185) | Bioinformatics (Oxford, England), 2003 | statistics | no |
| [Klaus2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Klaus2018_An-end-to-end-workflow-for-differential-gene-expression-using-Affymetr.pdf) | [An end to end workflow for differential gene expression using Affymetrix microarrays](https://doi.org/10.12688/f1000research.8967.2) | F1000Research, 2018 | protocol | PDF |
| [Johnson2007](https://doi.org/10.1093/biostatistics/kxj037)\* | [Adjusting batch effects in microarray expression data using empirical Bayes methods](https://doi.org/10.1093/biostatistics/kxj037) | Biostatistics (Oxford, England), 2007 | statistics | no |
| [Leek2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Leek2010_Tackling-the-widespread-and-critical-impact-of-batch-effects-in-high-t_from-PMC-XML.pdf) | [Tackling the widespread and critical impact of batch effects in high-throughput data](https://doi.org/10.1038/nrg2825) | Nature reviews. Genetics, 2010 | review | text PDF, no figures |
| [Jaksik2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Jaksik2015_Microarray-experiments-and-factors-which-affect-their-reliability.pdf) | [Microarray experiments and factors which affect their reliability](https://doi.org/10.1186/s13062-015-0077-2) | Biology direct, 2015 | review | PDF, CC BY |
| [Guan2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Guan2019_A-Comprehensive-Review-and-Update-on-the-Pathogenesis-of-Inflammatory.pdf) | [A Comprehensive Review and Update on the Pathogenesis of Inflammatory Bowel Disease](https://doi.org/10.1155/2019/7247238) | Journal of immunology research, 2019 | review | PDF, CC BY |
| [Palmieri2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/18_microarrays/Palmieri2015_Genome-wide-Pathway-Analysis-Using-Gene-Expression-Data-of-Colonic-Muc.pdf) | [Genome-wide Pathway Analysis Using Gene Expression Data of Colonic Mucosa in Patients with Inflammatory Bowel Disease](https://doi.org/10.1097/mib.0000000000000370) | Inflammatory bowel diseases, 2015 | data | PDF |

Stored with another module: [Ritchie2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Ritchie2015_limma-powers-differential-expression-analyses-for-RNA-sequencing-and-m.pdf)

</details>

### 19 Single-cell RNA-seq

**Question.** Which cell types are here, and how do they differ between people?

**Biology.** Droplets, barcodes, UMIs, ambient RNA, doublets, dropouts as sampling, cell type against cell state.

**Mathematics.** Median absolute deviation; log-normalisation against Pearson residuals; PCA; k-nearest-neighbour graph; modularity and Leiden; UMAP objective; pseudobulk; neighbourhood abundance.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Platforms and counting | [Macosko2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Macosko2015_Highly-Parallel-Genome-wide-Expression-Profiling-of-Individual-Cells-U_from-PMC-XML.pdf), [Zheng2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Zheng2017_Massively-parallel-digital-transcriptional-profiling-of-single-cells.pdf), [Melsted2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Melsted2021_Modular-efficient-and-constant-memory-single-cell-RNA-seq-preprocessin.pdf) |
| Real cells, ambient RNA, doublets | [Lun2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Lun2019_EmptyDrops-distinguishing-cells-from-empty-droplets-in-droplet-based-s.pdf), [Young2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Young2020_SoupX-removes-ambient-RNA-contamination-from-droplet-based-single-cell.pdf), [Wolock2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Wolock2019_Scrublet-Computational-Identification-of-Cell-Doublets-in-Single-Cell.pdf) |
| Overall best practice | [Luecken2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Luecken2019_Current-best-practices-in-single-cell-RNA-seq-analysis-a-tutorial.pdf), [Heumos2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Heumos2023_Best-practices-for-single-cell-analysis-across-modalities.pdf), [Amezquita2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Amezquita2020_Orchestrating-single-cell-analysis-with-Bioconductor.pdf) |
| Toolkits | [Wolf2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Wolf2018_SCANPY-large-scale-single-cell-gene-expression-data-analysis.pdf), [Hao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Hao2021_Integrated-analysis-of-multimodal-single-cell-data.pdf) |
| Normalise | [Hafemeister2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Hafemeister2019_Normalization-and-variance-stabilization-of-single-cell-RNA-seq-data-u.pdf), [AhlmannEltze2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/AhlmannEltze2023_Comparison-of-transformations-for-single-cell-RNA-seq-data.pdf) |
| Integrate | [Korsunsky2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Korsunsky2019_Fast-sensitive-and-accurate-integration-of-single-cell-data-with-Harmo.pdf), [Lopez2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Lopez2018_Deep-generative-modeling-for-single-cell-transcriptomics.pdf), [Luecken2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Luecken2022_Benchmarking-atlas-level-data-integration-in-single-cell-genomics.pdf) |
| Cluster and draw | [Traag2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Traag2019_From-Louvain-to-Leiden-guaranteeing-well-connected-communities.pdf), [McInnes2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/McInnes2018_UMAP-Uniform-Manifold-Approximation-and-Projection.pdf), [Chari2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Chari2023_The-specious-art-of-single-cell-genomics.pdf) |
| Name the cells | [Dominguez2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Dominguez2022_Cross-tissue-immune-cell-analysis-reveals-tissue-specific-features-in.pdf) |
| Compare conditions | [Squair2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Squair2021_Confronting-false-discoveries-in-single-cell-differential-expression.pdf), [Crowell2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Crowell2020_muscat-detects-subpopulation-specific-state-transitions-from-multi-sam.pdf), [Dann2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Dann2022_Differential-abundance-testing-on-single-cell-data-using-k-nearest-nei.pdf) |
| Interferon, the known answer | [Mazewski2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Mazewski2020_Type-I-Interferon-IFN-Regulated-Activation-of-Canonical-and-Non-Canoni.pdf) |
| Example data | [Kang2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Kang2018_Multiplexed-droplet-single-cell-RNA-sequencing-using-natural-genetic-v.pdf) |

**Rules to teach**

- Pseudobulk methods beat methods that treat cells as replicates; ignoring the donor gives false discoveries ([Squair2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Squair2021_Confronting-false-discoveries-in-single-cell-differential-expression.pdf), checked)
- Distances and densities in a UMAP must not be interpreted ([Chari2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Chari2023_The-specious-art-of-single-cell-genomics.pdf), to check)

**Figures to reuse**

- Luecken2019, Figure 1 (CC BY): Schematic of a typical single‐cell RNA‐seq analysis workflowRaw sequencing data are processed and aligned to ...
- Lun2019, Figure 1 (CC BY): Cell-calling results from different algorithms in simulations based on the PBMC dataset. Simulation scenarios ...
- Young2020, Figure 1 (CC BY): A visual summary of the SoupX method, using data from the PBMC dataset.
- Traag2019, Figure 2 (CC BY): Disconnected community. Consider the partition shown in (a). When node 0 is moved to a different community, ...
- AhlmannEltze2023, Figure 2 (CC BY): Benchmark results.a, Overlap between the k-NN inferred separately on two halves of the data. The colored ...
- Squair2021, Figure 3 (CC BY): DE analysis of single-cell data must account for biological replicates.a Schematic illustration of the ...
- Luecken2022, Figure 5 (CC BY): Guidelines to choose an integration method.a, Table of criteria to consider when choosing an integration ...
- Chari2023, Figure 2 (CC BY): Distortion of necessary properties in embeddings.(a) (i) Distribution of Jaccard distance of cell neighbors ...

**Data**

- `single_cell/Zheng2017_PBMC3k_10x`: 2,700 blood cells of one donor. Source: 10x Genomics pbmc3k. *not fetched*
- `single_cell/Kang2018_lupus-IFNb_GSE96583`: Blood cells of eight patients with and without interferon beta. Source: GEO GSE96583, Bioconductor muscData. *not fetched*

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `scpy`, module Dockerfile on top
- [x] Analysis: PBMC3k from raw droplets to named clusters; Kang data with pseudobulk against a per-cell test, plus shuffled labels to count false positives.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 25 papers of module 19</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Heumos2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Heumos2023_Best-practices-for-single-cell-analysis-across-modalities.pdf) | [Best practices for single-cell analysis across modalities](https://doi.org/10.1038/s41576-023-00586-w) | Nature reviews. Genetics, 2023 | guideline | PDF |
| [Luecken2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Luecken2019_Current-best-practices-in-single-cell-RNA-seq-analysis-a-tutorial.pdf) | [Current best practices in single-cell RNA-seq analysis: a tutorial](https://doi.org/10.15252/msb.20188746) | Molecular systems biology, 2019 | guideline | PDF, CC BY |
| [Amezquita2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Amezquita2020_Orchestrating-single-cell-analysis-with-Bioconductor.pdf) | [Orchestrating single-cell analysis with Bioconductor](https://doi.org/10.1038/s41592-019-0654-x) | Nature methods, 2020 | protocol | PDF |
| [Macosko2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Macosko2015_Highly-Parallel-Genome-wide-Expression-Profiling-of-Individual-Cells-U_from-PMC-XML.pdf) | [Highly Parallel Genome-wide Expression Profiling of Individual Cells Using Nanoliter Droplets](https://doi.org/10.1016/j.cell.2015.05.002) | Cell, 2015 | original | text PDF, no figures |
| [Zheng2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Zheng2017_Massively-parallel-digital-transcriptional-profiling-of-single-cells.pdf) | [Massively parallel digital transcriptional profiling of single cells](https://doi.org/10.1038/ncomms14049) | Nature communications, 2017 | original | PDF, CC BY |
| [Wolf2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Wolf2018_SCANPY-large-scale-single-cell-gene-expression-data-analysis.pdf) | [SCANPY: large-scale single-cell gene expression data analysis](https://doi.org/10.1186/s13059-017-1382-0) | Genome biology, 2018 | original | PDF, CC BY |
| [Hao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Hao2021_Integrated-analysis-of-multimodal-single-cell-data.pdf) | [Integrated analysis of multimodal single-cell data](https://doi.org/10.1016/j.cell.2021.04.048) | Cell, 2021 | original | PDF |
| [Lun2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Lun2019_EmptyDrops-distinguishing-cells-from-empty-droplets-in-droplet-based-s.pdf) | [EmptyDrops: distinguishing cells from empty droplets in droplet-based single-cell RNA sequencing data](https://doi.org/10.1186/s13059-019-1662-y) | Genome biology, 2019 | original | PDF, CC BY |
| [Wolock2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Wolock2019_Scrublet-Computational-Identification-of-Cell-Doublets-in-Single-Cell.pdf) | [Scrublet: Computational Identification of Cell Doublets in Single-Cell Transcriptomic Data](https://doi.org/10.1016/j.cels.2018.11.005) | Cell systems, 2019 | original | PDF |
| [Young2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Young2020_SoupX-removes-ambient-RNA-contamination-from-droplet-based-single-cell.pdf) | [SoupX removes ambient RNA contamination from droplet-based single-cell RNA sequencing data](https://doi.org/10.1093/gigascience/giaa151) | GigaScience, 2020 | original | PDF, CC BY |
| [Traag2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Traag2019_From-Louvain-to-Leiden-guaranteeing-well-connected-communities.pdf) | [From Louvain to Leiden: guaranteeing well-connected communities](https://doi.org/10.1038/s41598-019-41695-z) | Scientific reports, 2019 | original | PDF, CC BY |
| [Hafemeister2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Hafemeister2019_Normalization-and-variance-stabilization-of-single-cell-RNA-seq-data-u.pdf) | [Normalization and variance stabilization of single-cell RNA-seq data using regularized negative binomial regression](https://doi.org/10.1186/s13059-019-1874-1) | Genome biology, 2019 | statistics | PDF, CC BY |
| [AhlmannEltze2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/AhlmannEltze2023_Comparison-of-transformations-for-single-cell-RNA-seq-data.pdf) | [Comparison of transformations for single-cell RNA-seq data](https://doi.org/10.1038/s41592-023-01814-1) | Nature methods, 2023 | benchmark | PDF, CC BY |
| [Korsunsky2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Korsunsky2019_Fast-sensitive-and-accurate-integration-of-single-cell-data-with-Harmo.pdf) | [Fast, sensitive and accurate integration of single-cell data with Harmony](https://doi.org/10.1038/s41592-019-0619-0) | Nature methods, 2019 | original | PDF |
| [Lopez2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Lopez2018_Deep-generative-modeling-for-single-cell-transcriptomics.pdf) | [Deep generative modeling for single-cell transcriptomics](https://doi.org/10.1038/s41592-018-0229-2) | Nature methods, 2018 | original | PDF |
| [Luecken2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Luecken2022_Benchmarking-atlas-level-data-integration-in-single-cell-genomics.pdf) | [Benchmarking atlas-level data integration in single-cell genomics](https://doi.org/10.1038/s41592-021-01336-8) | Nature methods, 2022 | benchmark | PDF, CC BY |
| [Squair2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Squair2021_Confronting-false-discoveries-in-single-cell-differential-expression.pdf) | [Confronting false discoveries in single-cell differential expression](https://doi.org/10.1038/s41467-021-25960-2) | Nature communications, 2021 | benchmark | PDF, CC BY |
| [Crowell2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Crowell2020_muscat-detects-subpopulation-specific-state-transitions-from-multi-sam.pdf) | [muscat detects subpopulation-specific state transitions from multi-sample multi-condition single-cell transcriptomics data](https://doi.org/10.1038/s41467-020-19894-4) | Nature communications, 2020 | original | PDF, CC BY |
| [Kang2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Kang2018_Multiplexed-droplet-single-cell-RNA-sequencing-using-natural-genetic-v.pdf) | [Multiplexed droplet single-cell RNA-sequencing using natural genetic variation](https://doi.org/10.1038/nbt.4042) | Nature biotechnology, 2018 | data | PDF |
| [Dominguez2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Dominguez2022_Cross-tissue-immune-cell-analysis-reveals-tissue-specific-features-in.pdf) | [Cross-tissue immune cell analysis reveals tissue-specific features in humans](https://doi.org/10.1126/science.abl5197) | Science (New York, N.Y.), 2022 | original | PDF, CC BY |
| [Dann2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Dann2022_Differential-abundance-testing-on-single-cell-data-using-k-nearest-nei.pdf) | [Differential abundance testing on single-cell data using k-nearest neighbor graphs](https://doi.org/10.1038/s41587-021-01033-z) | Nature biotechnology, 2022 | original | PDF |
| [McInnes2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/McInnes2018_UMAP-Uniform-Manifold-Approximation-and-Projection.pdf) | [UMAP: Uniform Manifold Approximation and Projection](https://doi.org/10.21105/joss.00861) | Journal of Open Source Software, 2018 | original | PDF |
| [Chari2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Chari2023_The-specious-art-of-single-cell-genomics.pdf) | [The specious art of single-cell genomics](https://doi.org/10.1371/journal.pcbi.1011288) | PLoS computational biology, 2023 | benchmark | PDF, CC BY |
| [Melsted2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Melsted2021_Modular-efficient-and-constant-memory-single-cell-RNA-seq-preprocessin.pdf) | [Modular, efficient and constant-memory single-cell RNA-seq preprocessing](https://doi.org/10.1038/s41587-021-00870-2) | Nature biotechnology, 2021 | original | PDF |
| [Mazewski2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Mazewski2020_Type-I-Interferon-IFN-Regulated-Activation-of-Canonical-and-Non-Canoni.pdf) | [Type I Interferon (IFN)-Regulated Activation of Canonical and Non-Canonical Signaling Pathways](https://doi.org/10.3389/fimmu.2020.606456) | Frontiers in immunology, 2020 | biology | PDF, CC BY |

Stored with another module: [Smith2017umi](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Smith2017umi_UMI-tools-modeling-sequencing-errors-in-Unique-Molecular-Identifiers-t.pdf)

</details>

### 20 Trajectories and RNA velocity

**Question.** Can the order of a process be read from one snapshot?

**Biology.** Differentiation, branching, spliced and unspliced RNA.

**Mathematics.** Diffusion maps; principal curves; $\dot u=\alpha-\beta u,\ \dot s=\beta u-\gamma s$; Markov chains and absorption probabilities; GAMs along pseudotime.

**Workflow and its sources**

| Step | Papers |
|---|---|
| How the pancreas develops | [Wu2021pancreas](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Wu2021pancreas_Hippo-Signaling-Pathway-in-Pancreas-Development.pdf) |
| Choose a method | [Saelens2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Saelens2019_A-comparison-of-single-cell-trajectory-inference-methods.pdf) |
| Pseudotime | [Haghverdi2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Haghverdi2016_Diffusion-pseudotime-robustly-reconstructs-lineage-branching.pdf), [Street2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Street2018_Slingshot-cell-lineage-and-pseudotime-inference-for-single-cell-transc.pdf), [Wolf2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Wolf2019_PAGA-graph-abstraction-reconciles-clustering-with-trajectory-inference.pdf) |
| Genes along a path | [VandenBerge2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/VandenBerge2020_Trajectory-based-differential-expression-analysis-for-single-cell-sequ.pdf) |
| Velocity | [LaManno2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/LaManno2018_RNA-velocity-of-single-cells.pdf), [Bergen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Bergen2020_Generalizing-RNA-velocity-to-transient-cell-states-through-dynamical-m.pdf) |
| Limits of velocity | [Bergen2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Bergen2021_RNA-velocity-current-challenges-and-future-perspectives.pdf), [Gorin2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Gorin2022_RNA-velocity-unraveled.pdf) |
| Fate | [Lange2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Lange2022_CellRank-for-directed-single-cell-fate-mapping.pdf) |
| Example data | [BastidasPonce2019](https://doi.org/10.1242/dev.173849)\*, [Paul2015](https://doi.org/10.1016/j.cell.2015.12.046)\* |

**Rules to teach**

- Standard velocity assumes constant rates; when that is violated the arrows can be wrong ([Bergen2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Bergen2021_RNA-velocity-current-challenges-and-future-perspectives.pdf), checked)

**Figures to reuse**

- Street2018, Figure 1 (CC BY): Schematics of Slingshot’s main steps. The main steps for Slingshot are shown for: Panel (a) a simple ...
- Wolf2019, Figure 1 (CC BY): Partition-based graph abstraction generates a topology-preserving map of single cells. High-dimensional gene ...
- Bergen2021, Figure 1 (CC BY): Current state of RNA velocity modeling(A) Transcription of pre‐mRNAs, their conversion into spliced mRNAs, ...
- Bergen2021, Figure 2 (CC BY): Examples illustrating limitations of current RNA velocity models(A) A UMAP‐based representation (left) and ...
- Gorin2022, Figure 2 (CC BY): An RNA velocity workflow, beginning with read processing and ending with two-dimensional projection, and the ...
- Lange2022, Figure 1 (CC BY): Combining RNA velocity with cell–cell similarity to determine initial and terminal states and compute a ...

**Data**

- `single_cell/BastidasPonce2019_pancreas-E15.5_GSE132188`: Mouse pancreas development with spliced and unspliced counts. Source: GEO GSE132188 (scVelo notebooks). *not fetched*

**To do**

- [ ] Fetch by hand: BastidasPonce2019, Paul2015
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `scpy`, module Dockerfile on top
- [x] Analysis: Pancreas data: PAGA, diffusion pseudotime from right and wrong starts, velocity on simulated cells with a known clock, three velocity models, 30 versions with spoiled velocities, fates against the published ones.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 13 papers of module 20</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Saelens2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Saelens2019_A-comparison-of-single-cell-trajectory-inference-methods.pdf) | [A comparison of single-cell trajectory inference methods](https://doi.org/10.1038/s41587-019-0071-9) | Nature biotechnology, 2019 | benchmark | PDF |
| [Haghverdi2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Haghverdi2016_Diffusion-pseudotime-robustly-reconstructs-lineage-branching.pdf) | [Diffusion pseudotime robustly reconstructs lineage branching](https://doi.org/10.1038/nmeth.3971) | Nature methods, 2016 | original | PDF |
| [Street2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Street2018_Slingshot-cell-lineage-and-pseudotime-inference-for-single-cell-transc.pdf) | [Slingshot: cell lineage and pseudotime inference for single-cell transcriptomics](https://doi.org/10.1186/s12864-018-4772-0) | BMC genomics, 2018 | original | PDF, CC BY |
| [LaManno2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/LaManno2018_RNA-velocity-of-single-cells.pdf) | [RNA velocity of single cells](https://doi.org/10.1038/s41586-018-0414-6) | Nature, 2018 | original | PDF |
| [Bergen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Bergen2020_Generalizing-RNA-velocity-to-transient-cell-states-through-dynamical-m.pdf) | [Generalizing RNA velocity to transient cell states through dynamical modeling](https://doi.org/10.1038/s41587-020-0591-3) | Nature biotechnology, 2020 | original | PDF |
| [Bergen2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Bergen2021_RNA-velocity-current-challenges-and-future-perspectives.pdf) | [RNA velocity-current challenges and future perspectives](https://doi.org/10.15252/msb.202110282) | Molecular systems biology, 2021 | review | PDF, CC BY |
| [Lange2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Lange2022_CellRank-for-directed-single-cell-fate-mapping.pdf) | [CellRank for directed single-cell fate mapping](https://doi.org/10.1038/s41592-021-01346-6) | Nature methods, 2022 | original | PDF, CC BY |
| [VandenBerge2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/VandenBerge2020_Trajectory-based-differential-expression-analysis-for-single-cell-sequ.pdf) | [Trajectory-based differential expression analysis for single-cell sequencing data](https://doi.org/10.1038/s41467-020-14766-3) | Nature communications, 2020 | original | PDF, CC BY |
| [Wolf2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Wolf2019_PAGA-graph-abstraction-reconciles-clustering-with-trajectory-inference.pdf) | [PAGA: graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells](https://doi.org/10.1186/s13059-019-1663-x) | Genome biology, 2019 | original | PDF, CC BY |
| [BastidasPonce2019](https://doi.org/10.1242/dev.173849)\* | [Comprehensive single cell mRNA profiling reveals a detailed roadmap for pancreatic endocrinogenesis](https://doi.org/10.1242/dev.173849) | Development (Cambridge, England), 2019 | data | no |
| [Paul2015](https://doi.org/10.1016/j.cell.2015.12.046)\* | [Transcriptional Heterogeneity and Lineage Commitment in Myeloid Progenitors](https://doi.org/10.1016/j.cell.2015.12.046) | Cell, 2016 | data | no |
| [Gorin2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Gorin2022_RNA-velocity-unraveled.pdf) | [RNA velocity unraveled](https://doi.org/10.1371/journal.pcbi.1010492) | PLoS computational biology, 2022 | benchmark | PDF, CC BY |
| [Wu2021pancreas](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/20_trajectories_and_velocity/Wu2021pancreas_Hippo-Signaling-Pathway-in-Pancreas-Development.pdf) | [Hippo Signaling Pathway in Pancreas Development](https://doi.org/10.3389/fcell.2021.663906) | Frontiers in cell and developmental biology, 2021 | review | PDF, CC BY |

</details>

### 21 Single-cell multimodal data

**Question.** What do we gain from measuring RNA, protein and chromatin in the same cell?

**Biology.** Surface protein tags, background of free antibody, open chromatin, gene activity.

**Mathematics.** Centred log-ratio and background correction; TF-IDF and SVD; weighted nearest neighbours; factor models and variational autoencoders.

**Workflow and its sources**

| Step | Papers |
|---|---|
| RNA and protein | [Stoeckius2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Stoeckius2017_Simultaneous-epitope-and-transcriptome-measurement-in-single-cells.pdf), [Mule2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Mule2022_Normalizing-and-denoising-protein-expression-data-from-droplet-based-s.pdf), [Gayoso2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Gayoso2021_Joint-probabilistic-modeling-of-single-cell-multi-omic-data-with-total.pdf) |
| Joint neighbours | [Hao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Hao2021_Integrated-analysis-of-multimodal-single-cell-data.pdf) |
| Chromatin | [Chen2019scatac](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Chen2019scatac_Assessment-of-computational-methods-for-the-analysis-of-single-cell-AT.pdf), [Stuart2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Stuart2021_Single-cell-chromatin-state-analysis-with-Signac.pdf), [Granja2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Granja2021_ArchR-is-a-scalable-software-package-for-integrative-single-cell-chrom.pdf) |
| Joint factors | [Argelaguet2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Argelaguet2020_MOFA-a-statistical-framework-for-comprehensive-integration-of-multi-mo.pdf) |
| Containers and advice | [Bredikhin2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Bredikhin2022_MUON-multimodal-omics-analysis-framework.pdf), [Heumos2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Heumos2023_Best-practices-for-single-cell-analysis-across-modalities.pdf), [Cossarizza2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Cossarizza2021_Guidelines-for-the-use-of-flow-cytometry-and-cell-sorting-in-immunolog.pdf) |

**Figures to reuse**

- Mule2022, Figure 1 (CC BY): Antibody-derived protein UMI count data noise source assessment.a 1 and 2: Experimental setup and potential ...
- Hao2021, Figure 1 (CC BY): Schematic overview of multimodal integration using weighted nearest neighbor analysis(A and B) Independent ...
- Chen2019scatac, Figure 1 (CC BY): Schematic overview of single-cell ATAC-seq assays and analysis steps. a Single-cell ATAC libraries are ...
- Granja2021, Figure 2 (CC BY): Optimized gene score inference models improve prediction of gene expression from scATAC-seq data.a, UMAPs of ...
- Argelaguet2020, Figure 1 (CC BY): Multi-Omics Factor Analysis v2 (MOFA+) provides an unsupervised framework for the integration of multi-group ...

**Data**

- `single_cell/10x_PBMC5k-CITEseq_v3`: RNA and 32 surface proteins in the same blood cells. Source: 10x Genomics 5k_pbmc_protein_v3. *not fetched*
- `single_cell/10x_PBMC3k-multiome_arc2`: RNA and open chromatin in the same blood cell nuclei, 2711 cells. Source: 10x Genomics pbmc_granulocyte_sorted_3k (Cell Ranger ARC 2.0.0). *not fetched*

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `scpy`, module Dockerfile on top
- [x] Analysis: Two lessons. 21a: 10x PBMC 5k CITE-seq, dsb by hand with empty droplets against published numbers, RNA against protein, joint neighbours. 21b: 10x multiome PBMC 3k, LSI, gene activity, matching after taking the pairs apart, peak to gene links, MOFA.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 8 papers of module 21</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Stoeckius2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Stoeckius2017_Simultaneous-epitope-and-transcriptome-measurement-in-single-cells.pdf) | [Simultaneous epitope and transcriptome measurement in single cells](https://doi.org/10.1038/nmeth.4380) | Nature methods, 2017 | original | PDF |
| [Gayoso2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Gayoso2021_Joint-probabilistic-modeling-of-single-cell-multi-omic-data-with-total.pdf) | [Joint probabilistic modeling of single-cell multi-omic data with totalVI](https://doi.org/10.1038/s41592-020-01050-x) | Nature methods, 2021 | original | PDF |
| [Stuart2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Stuart2021_Single-cell-chromatin-state-analysis-with-Signac.pdf) | [Single-cell chromatin state analysis with Signac](https://doi.org/10.1038/s41592-021-01282-5) | Nature methods, 2021 | original | PDF |
| [Granja2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Granja2021_ArchR-is-a-scalable-software-package-for-integrative-single-cell-chrom.pdf) | [ArchR is a scalable software package for integrative single-cell chromatin accessibility analysis](https://doi.org/10.1038/s41588-021-00790-6) | Nature genetics, 2021 | original | PDF, CC BY |
| [Argelaguet2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Argelaguet2020_MOFA-a-statistical-framework-for-comprehensive-integration-of-multi-mo.pdf) | [MOFA+: a statistical framework for comprehensive integration of multi-modal single-cell data](https://doi.org/10.1186/s13059-020-02015-1) | Genome biology, 2020 | original | PDF, CC BY |
| [Mule2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Mule2022_Normalizing-and-denoising-protein-expression-data-from-droplet-based-s.pdf) | [Normalizing and denoising protein expression data from droplet-based single cell profiling](https://doi.org/10.1038/s41467-022-29356-8) | Nature communications, 2022 | original | PDF, CC BY |
| [Bredikhin2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Bredikhin2022_MUON-multimodal-omics-analysis-framework.pdf) | [MUON: multimodal omics analysis framework](https://doi.org/10.1186/s13059-021-02577-8) | Genome biology, 2022 | original | PDF, CC BY |
| [Chen2019scatac](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Chen2019scatac_Assessment-of-computational-methods-for-the-analysis-of-single-cell-AT.pdf) | [Assessment of computational methods for the analysis of single-cell ATAC-seq data](https://doi.org/10.1186/s13059-019-1854-5) | Genome biology, 2019 | benchmark | PDF, CC BY |

Stored with another module: [Heumos2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Heumos2023_Best-practices-for-single-cell-analysis-across-modalities.pdf), [Hao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Hao2021_Integrated-analysis-of-multimodal-single-cell-data.pdf)

</details>

### 22 Spatial transcriptomics

**Question.** Where in the tissue are genes active?

**Biology.** Tissue architecture, spots against single cells, segmentation, layers and niches.

**Mathematics.** Moran's $I$; Gaussian process variance split; deconvolution as Poisson or negative binomial regression; Markov random field for domains.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Technologies | [Stahl2016](https://doi.org/10.1126/science.aaf2403)\*, [Chen2015merfish](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Chen2015merfish_RNA-imaging-Spatially-resolved-highly-multiplexed-RNA-profiling-in-sin_from-PMC-XML.pdf), [Moses2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Moses2022_Museum-of-spatial-transcriptomics.pdf), [Rao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Rao2021_Exploring-tissue-architecture-using-spatial-transcriptomics_from-PMC-XML.pdf) |
| Toolkit | [Palla2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Palla2022_Squidpy-a-scalable-framework-for-spatial-omics-analysis.pdf) |
| Spatially variable genes | [Moran1950](https://doi.org/10.1093/biomet/37.1-2.17)\*, [Svensson2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Svensson2018_SpatialDE-identification-of-spatially-variable-genes.pdf) |
| Deconvolution | [Kleshchevnikov2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Kleshchevnikov2022_Cell2location-maps-fine-grained-cell-types-in-spatial-transcriptomics.pdf), [Cable2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Cable2022_Robust-decomposition-of-cell-type-mixtures-in-spatial-transcriptomics.pdf), [Li2023spatial](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Li2023spatial_A-comprehensive-benchmarking-with-practical-guidelines-for-cellular-de.pdf) |
| Domains | [Zhao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Zhao2021_Spatial-transcriptomics-at-subspot-resolution-with-BayesSpace.pdf) |
| Segmentation | [Stringer2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Stringer2021_Cellpose-a-generalist-algorithm-for-cellular-segmentation.pdf) |
| Example data and biology | [Maynard2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Maynard2021_Transcriptome-scale-spatial-gene-expression-in-the-human-dorsolateral.pdf), [Lake2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Lake2018_Integrative-single-cell-analysis-of-transcriptional-and-epigenetic-sta.pdf), [Wagstyl2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Wagstyl2020_BigBrain-3D-atlas-of-cortical-layers-Cortical-and-laminar-thickness-gr.pdf) |

**Figures to reuse**

- Wagstyl2020, Figure 1 (CC BY): Cortical layers in 3D.Six cortical layers segmented on the 3D volume on 3 orthogonal planes: A = coronal, B = ...
- Palla2022, Figure 2 (CC BY): Analysis of spatial omics datasets across diverse experimental techniques using Squidpy.a, Example of ...
- Li2023spatial, Figure 1 (CC BY): The summarization of benchmarking pipeline.A Eighteen cellular deconvolution methods, classified based on ...
- Li2023spatial, Figure 4 (CC BY): Scenario-specific decision-tree-style guidelines for users.Four common scenarios are included, and three ...

**Data**

- `spatial/Maynard2021_DLPFC-151673_spatialLIBD`: Visium section of human prefrontal cortex with hand-drawn layers. Source: spatialLIBD 151673. *not fetched*
- `single_cell/Lake2018_frontal-cortex-nuclei_GSE97930`: Counts of 10,319 nuclei from human frontal cortex with cell types. Source: GEO GSE97930. *not fetched*

**Notes**

- Modules 43 and 45 treat segmentation and imaging properly.

**To do**

- [ ] Fetch by hand: Stahl2016, Moran1950
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `scpy`, module Dockerfile on top
- [x] Analysis: Two lessons. 22a: DLPFC section 151673, Moran's I, regions with and without position, adjusted Rand index against hand-drawn layers. 22b: deconvolution with nuclei of Lake 2018, artificial spots, missing types, effect of the technology.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 15 papers of module 22</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Stahl2016](https://doi.org/10.1126/science.aaf2403)\* | [Visualization and analysis of gene expression in tissue sections by spatial transcriptomics](https://doi.org/10.1126/science.aaf2403) | Science (New York, N.Y.), 2016 | original | no |
| [Chen2015merfish](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Chen2015merfish_RNA-imaging-Spatially-resolved-highly-multiplexed-RNA-profiling-in-sin_from-PMC-XML.pdf) | [RNA imaging. Spatially resolved, highly multiplexed RNA profiling in single cells](https://doi.org/10.1126/science.aaa6090) | Science (New York, N.Y.), 2015 | original | text PDF, no figures |
| [Palla2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Palla2022_Squidpy-a-scalable-framework-for-spatial-omics-analysis.pdf) | [Squidpy: a scalable framework for spatial omics analysis](https://doi.org/10.1038/s41592-021-01358-2) | Nature methods, 2022 | original | PDF, CC BY |
| [Kleshchevnikov2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Kleshchevnikov2022_Cell2location-maps-fine-grained-cell-types-in-spatial-transcriptomics.pdf) | [Cell2location maps fine-grained cell types in spatial transcriptomics](https://doi.org/10.1038/s41587-021-01139-4) | Nature biotechnology, 2022 | original | PDF |
| [Cable2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Cable2022_Robust-decomposition-of-cell-type-mixtures-in-spatial-transcriptomics.pdf) | [Robust decomposition of cell type mixtures in spatial transcriptomics](https://doi.org/10.1038/s41587-021-00830-w) | Nature biotechnology, 2022 | original | PDF |
| [Svensson2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Svensson2018_SpatialDE-identification-of-spatially-variable-genes.pdf) | [SpatialDE: identification of spatially variable genes](https://doi.org/10.1038/nmeth.4636) | Nature methods, 2018 | original | PDF |
| [Maynard2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Maynard2021_Transcriptome-scale-spatial-gene-expression-in-the-human-dorsolateral.pdf) | [Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex](https://doi.org/10.1038/s41593-020-00787-0) | Nature neuroscience, 2021 | data | PDF |
| [Zhao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Zhao2021_Spatial-transcriptomics-at-subspot-resolution-with-BayesSpace.pdf) | [Spatial transcriptomics at subspot resolution with BayesSpace](https://doi.org/10.1038/s41587-021-00935-2) | Nature biotechnology, 2021 | original | PDF |
| [Moses2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Moses2022_Museum-of-spatial-transcriptomics.pdf) | [Museum of spatial transcriptomics](https://doi.org/10.1038/s41592-022-01409-2) | Nature methods, 2022 | review | PDF |
| [Stringer2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Stringer2021_Cellpose-a-generalist-algorithm-for-cellular-segmentation.pdf) | [Cellpose: a generalist algorithm for cellular segmentation](https://doi.org/10.1038/s41592-020-01018-x) | Nature methods, 2021 | original | PDF |
| [Moran1950](https://doi.org/10.1093/biomet/37.1-2.17)\* | [Notes on continuous stochastic phenomena](https://doi.org/10.1093/biomet/37.1-2.17) | Biometrika, 1950 | statistics | no |
| [Li2023spatial](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Li2023spatial_A-comprehensive-benchmarking-with-practical-guidelines-for-cellular-de.pdf) | [A comprehensive benchmarking with practical guidelines for cellular deconvolution of spatial transcriptomics](https://doi.org/10.1038/s41467-023-37168-7) | Nature communications, 2023 | benchmark | PDF, CC BY |
| [Rao2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Rao2021_Exploring-tissue-architecture-using-spatial-transcriptomics_from-PMC-XML.pdf) | [Exploring tissue architecture using spatial transcriptomics](https://doi.org/10.1038/s41586-021-03634-9) | Nature, 2021 | review | text PDF, no figures |
| [Lake2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Lake2018_Integrative-single-cell-analysis-of-transcriptional-and-epigenetic-sta.pdf) | [Integrative single-cell analysis of transcriptional and epigenetic states in the human adult brain](https://doi.org/10.1038/nbt.4038) | Nature biotechnology, 2018 | resource | PDF |
| [Wagstyl2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Wagstyl2020_BigBrain-3D-atlas-of-cortical-layers-Cortical-and-laminar-thickness-gr.pdf) | [BigBrain 3D atlas of cortical layers: Cortical and laminar thickness gradients diverge in sensory and motor cortices](https://doi.org/10.1371/journal.pbio.3000678) | PLoS biology, 2020 | review | PDF, CC BY |

</details>

### 23 Immune repertoires

**Question.** Which T cell clones are present, and which have expanded?

**Biology.** V(D)J recombination, CDR3, clonal selection, public and private receptors.

**Mathematics.** Hill numbers and rarefaction; single linkage on a distance; TCRdist from BLOSUM62; controls by shuffling.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Assign V, D and J | [Ye2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Ye2013_IgBLAST-an-immunoglobulin-variable-domain-sequence-analysis-tool.pdf), [Bolotin2015](https://doi.org/10.1038/nmeth.3364)\* |
| Bulk workflow | [VanderHeiden2014](https://doi.org/10.1093/bioinformatics/btu138)\*, [Gupta2015](https://doi.org/10.1093/bioinformatics/btv359)\*, [Yaari2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Yaari2015_Practical-guidelines-for-B-cell-receptor-repertoire-sequencing-analysi.pdf) |
| Standard format | [VanderHeiden2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/VanderHeiden2018_AIRR-Community-Standardized-Representations-for-Annotated-Immune-Reper.pdf) |
| Single cell | [Sturm2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Sturm2020_Scirpy-a-Scanpy-extension-for-analyzing-single-cell-T-cell-receptor-se.pdf) |
| Receptor biology | [Rosati2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Rosati2017_Overview-of-methodologies-for-T-cell-receptor-repertoire-analysis.pdf) |
| Specificity groups | [Glanville2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Glanville2017_Identifying-specificity-groups-in-the-T-cell-receptor-repertoire_from-PMC-XML.pdf), [Dash2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Dash2017_Quantifiable-predictive-features-define-epitope-specific-T-cell-recept_from-PMC-XML.pdf), [ZhangH2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/ZhangH2021_GIANA-allows-computationally-efficient-TCR-clustering-and-multi-diseas.pdf) |
| Substitution matrices | [Henikoff1992](https://doi.org/10.1073/pnas.89.22.10915)\* |
| Example data | [Wu2020](https://doi.org/10.1038/s41586-020-2056-8)\* |

**Figures to reuse**

- Rosati2017, Figure 1 (CC BY): Interaction between an antigen presenting cell (APC) and a T cell, and V(D)J recombination. a Interaction ...
- Yaari2015, Figure 2 (CC BY): The essential steps in repertoire sequencing analysis. Repertoire sequencing (Rep-seq) analysis can be ...
- ZhangH2021, Figure 1 (CC BY): Schematic illustration of GIANA.GIANA workflow. GIANA began with encoding of short CDR3 peptide sequences ...

**Data**

- `immune_repertoire/Wu2020_scTCR-3k_GSE139555`: 3,000 T cells of 14 patients with cancer: gene expression, cell state, tissue and the receptor chains. Source: GEO GSE139555 (scirpy example). *not fetched*

**Notes**

- The file holds 3,000 cells that the scirpy authors prepared from the data of Wu et al., so clone sizes and diversity describe this sample and not the whole study.
- Our TCRdist agrees exactly with the one of scirpy for pairs of equal length; for different lengths we put the gaps in the middle and the tool tries several places.
- The J piece writes the end of the CDR3, which our distance compares, so agreement in J is no evidence. The V piece is kept out and is used as the check.

**To do**

- [ ] Fetch by hand: Bolotin2015, Gupta2015, VanderHeiden2014, Wu2020
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `scpy`, module Dockerfile on top
- [x] Analysis: Two lessons. (a) chains per cell, three clone rules against the published grouping, clone sizes by tissue and cell state, clones shared by blood and tumour, diversity by Hill numbers with rarefaction. (b) V usage and CDR3 length, our own TCRdist against scirpy, a limit chosen with shuffled letters, groups by single linkage and how they collapse, public sequences.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 12 papers of module 23</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Bolotin2015](https://doi.org/10.1038/nmeth.3364)\* | [MiXCR: software for comprehensive adaptive immunity profiling](https://doi.org/10.1038/nmeth.3364) | Nature methods, 2015 | original | no |
| [Gupta2015](https://doi.org/10.1093/bioinformatics/btv359)\* | [Change-O: a toolkit for analyzing large-scale B cell immunoglobulin repertoire sequencing data](https://doi.org/10.1093/bioinformatics/btv359) | Bioinformatics (Oxford, England), 2015 | original | no |
| [VanderHeiden2014](https://doi.org/10.1093/bioinformatics/btu138)\* | [pRESTO: a toolkit for processing high-throughput sequencing raw reads of lymphocyte receptor repertoires](https://doi.org/10.1093/bioinformatics/btu138) | Bioinformatics (Oxford, England), 2014 | original | no |
| [Yaari2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Yaari2015_Practical-guidelines-for-B-cell-receptor-repertoire-sequencing-analysi.pdf) | [Practical guidelines for B-cell receptor repertoire sequencing analysis](https://doi.org/10.1186/s13073-015-0243-2) | Genome medicine, 2015 | guideline | PDF, CC BY |
| [Sturm2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Sturm2020_Scirpy-a-Scanpy-extension-for-analyzing-single-cell-T-cell-receptor-se.pdf) | [Scirpy: a Scanpy extension for analyzing single-cell T-cell receptor-sequencing data](https://doi.org/10.1093/bioinformatics/btaa611) | Bioinformatics (Oxford, England), 2020 | original | PDF, CC BY |
| [Glanville2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Glanville2017_Identifying-specificity-groups-in-the-T-cell-receptor-repertoire_from-PMC-XML.pdf) | [Identifying specificity groups in the T cell receptor repertoire](https://doi.org/10.1038/nature22976) | Nature, 2017 | original | text PDF, no figures |
| [Dash2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Dash2017_Quantifiable-predictive-features-define-epitope-specific-T-cell-recept_from-PMC-XML.pdf) | [Quantifiable predictive features define epitope-specific T cell receptor repertoires](https://doi.org/10.1038/nature22383) | Nature, 2017 | original | text PDF, no figures |
| [Ye2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Ye2013_IgBLAST-an-immunoglobulin-variable-domain-sequence-analysis-tool.pdf) | [IgBLAST: an immunoglobulin variable domain sequence analysis tool](https://doi.org/10.1093/nar/gkt382) | Nucleic acids research, 2013 | original | PDF |
| [VanderHeiden2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/VanderHeiden2018_AIRR-Community-Standardized-Representations-for-Annotated-Immune-Reper.pdf) | [AIRR Community Standardized Representations for Annotated Immune Repertoires](https://doi.org/10.3389/fimmu.2018.02206) | Frontiers in immunology, 2018 | resource | PDF, CC BY |
| [Wu2020](https://doi.org/10.1038/s41586-020-2056-8)\* | [Peripheral T cell expansion predicts tumour infiltration and clinical response](https://doi.org/10.1038/s41586-020-2056-8) | Nature, 2020 | data | no |
| [Rosati2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/Rosati2017_Overview-of-methodologies-for-T-cell-receptor-repertoire-analysis.pdf) | [Overview of methodologies for T-cell receptor repertoire analysis](https://doi.org/10.1186/s12896-017-0379-9) | BMC biotechnology, 2017 | review | PDF, CC BY |
| [ZhangH2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/23_immune_repertoire/ZhangH2021_GIANA-allows-computationally-efficient-TCR-clustering-and-multi-diseas.pdf) | [GIANA allows computationally-efficient TCR clustering and multi-disease repertoire classification by isometric transformation](https://doi.org/10.1038/s41467-021-25006-7) | Nature communications, 2021 | statistics | PDF, CC BY |

</details>

### 24 ChIP-seq, CUT&RUN and CUT&Tag

**Question.** Where does a protein bind, or a histone mark sit?

**Biology.** Crosslinking, antibody specificity, input control, narrow against broad signal, tethered enzymes.

**Mathematics.** Local Poisson $\lambda$; strand cross-correlation; irreproducible discovery rate as a copula mixture; motif information content; negative binomial differential binding.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Origin and guideline | [Johnson2007chip](https://doi.org/10.1126/science.1141319)\*, [Landt2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Landt2012_ChIP-seq-guidelines-and-practices-of-the-ENCODE-and-modENCODE-consorti.pdf), [ENCODE2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/ENCODE2020_Expanded-encyclopaedias-of-DNA-elements-in-the-human-and-mouse-genomes.pdf) |
| Peaks | [Zhang2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Zhang2008_Model-based-analysis-of-ChIP-Seq-MACS.pdf), [Meers2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Meers2019_Peak-calling-by-Sparse-Enrichment-Analysis-for-CUT-RUN-chromatin-profi.pdf) |
| Reproducibility | [Li2011idr](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Li2011idr_Measuring-reproducibility-of-high-throughput-experiments.pdf) |
| Blacklist and tracks | [Amemiya2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Amemiya2019_The-ENCODE-Blacklist-Identification-of-Problematic-Regions-of-the-Geno.pdf), [Ramirez2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Ramirez2016_deepTools2-a-next-generation-web-server-for-deep-sequencing-data-analy.pdf) |
| Low-input methods | [Skene2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Skene2017_An-efficient-targeted-nuclease-strategy-for-high-resolution-mapping-of.pdf), [KayaOkur2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/KayaOkur2019_CUT-Tag-for-efficient-epigenomic-profiling-of-small-samples-and-single.pdf), [KayaOkur2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/KayaOkur2020_Efficient-low-cost-chromatin-profiling-with-CUT-Tag_from-PMC-XML.pdf) |
| Differential binding | [RossInnes2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/RossInnes2012_Differential-oestrogen-receptor-binding-is-associated-with-clinical-ou.pdf), [Lun2016csaw](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Lun2016csaw_csaw-a-Bioconductor-package-for-differential-binding-analysis-of-ChIP.pdf) |
| Spike-in control | [Guertin2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Guertin2018_Parallel-factor-ChIP-provides-essential-internal-control-for-quantitat.pdf) |
| Motifs and annotation | [Heinz2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Heinz2010_Simple-combinations-of-lineage-determining-transcription-factors-prime_from-PMC-XML.pdf), [Bailey2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Bailey2015_The-MEME-Suite.pdf), [Yu2015](https://doi.org/10.1093/bioinformatics/btv145)\*, [Rauluseviciute2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Rauluseviciute2024_JASPAR-2024-20th-anniversary-of-the-open-access-database-of-transcript.pdf) |
| Chromatin states | [Ernst2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Ernst2012_ChromHMM-automating-chromatin-state-discovery-and-characterization_from-PMC-XML.pdf) |

**Rules to teach**

- At least 10 million uniquely mapped reads per replicate for point-source factors in mammals (human, mouse) ([Landt2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Landt2012_ChIP-seq-guidelines-and-practices-of-the-ENCODE-and-modENCODE-consorti.pdf), checked)
- Remove blacklisted regions before thresholds and normalisation ([Amemiya2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Amemiya2019_The-ENCODE-Blacklist-Identification-of-Problematic-Regions-of-the-Geno.pdf), checked)

**Figures to reuse**

- Landt2012, Figure 4 (CC BY-NC): Criteria for assessing the quality of a ChIP-seq experiment. (A) Library complexity. Individual reads mapping ...
- Landt2012, Figure 6 (CC BY-NC): The irreproducible discovery rate (IDR) framework for assessing reproducibility of ChIP-seq data sets. (A–C) ...
- Amemiya2019, Figure 2 (CC BY): Blacklist regions account for a significant portion of ChIP-seq reads, are driven by artifacts in genome ...
- Skene2017, Figure 1 (CC BY): CUT&RUN produces limit digestion TF-DNA complexes.(A) Schematic diagram of the CUT&RUN strategy. Nuclei ...
- KayaOkur2019, Figure 1 (CC BY): In situ tethering for CUT&Tag chromatin profiling. a The steps in CUT&Tag. Added antibody (green) binds to ...
- Meers2019, Figure 1 (CC BY): SEACR enforces peak calling specificity across a range of read depths. a Schematic of SEACR methodology. ...
- Meers2019, Figure 2 (CC BY): SEACR minimizes true negative detection from a gold standard dataset. a Schematic of SEACR threshold ...
- Guertin2018, Figure 1 (CC BY): MA plots showing ER binding before and after treatment with fulvestrant including matched Dm H2Av spike-in ...
- Guertin2018, Figure 2 (CC BY): CTCF peak height remains constant while ER peaks change upon treatment with fulvestrant. As the binding of ...
- Lun2016csaw, Figure 5 (CC BY): Examples of complex DB events in the H3K4me3 dataset, detected by csaw but not DiffBind at a FDR threshold of ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `chipseq/ENCODE_CTCF-GM12878_ENCSR000DZN`: CTCF ChIP-seq, two replicates and input, chr20-22. Source: ENCODE ENCSR000DZN, control ENCSR000EYX. *on disk (93.6 MB)*
- `chipseq/Meers2019_SEACR-test_CUTnRUN-CTCF`: CUT&RUN of CTCF and IgG, chr1 to 100 Mb, and the peaks written by SEACR. Source: GitHub FredHutch/SEACR 5172210. *not fetched*
- `reference/hg19_chr1`: Chromosome 1 of hg19 for the motif check. Source: UCSC hg19. *not fetched*
- `reference/hg38_chr1`: Chromosome 1 of hg38 for the motif check. Source: UCSC hg38. *not fetched*

**Notes**

- Module 47 builds a full chromatin-state map; module 45 images the same proteins in tissue.

**To do**

- [ ] Fetch by hand: Johnson2007chip, Yu2015
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `epigenome`, module Dockerfile on top
- [x] Analysis: CTCF in GM12878, chr20-22: MACS3 with and without input, IDR between replicates, motif share, overlap with ENCODE (first by hand, then with the tools); CUT&RUN with the test files of SEACR; differential binding with the DiffBind tamoxifen data and a spike-in example.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 19 papers of module 24</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Landt2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Landt2012_ChIP-seq-guidelines-and-practices-of-the-ENCODE-and-modENCODE-consorti.pdf) | [ChIP-seq guidelines and practices of the ENCODE and modENCODE consortia](https://doi.org/10.1101/gr.136184.111) | Genome research, 2012 | guideline | PDF, CC BY-NC |
| [Johnson2007chip](https://doi.org/10.1126/science.1141319)\* | [Genome-wide mapping of in vivo protein-DNA interactions](https://doi.org/10.1126/science.1141319) | Science (New York, N.Y.), 2007 | original | no |
| [Zhang2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Zhang2008_Model-based-analysis-of-ChIP-Seq-MACS.pdf) | [Model-based analysis of ChIP-Seq (MACS)](https://doi.org/10.1186/gb-2008-9-9-r137) | Genome biology, 2008 | original | PDF, CC BY |
| [Li2011idr](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Li2011idr_Measuring-reproducibility-of-high-throughput-experiments.pdf) | [Measuring reproducibility of high-throughput experiments](https://doi.org/10.1214/11-aoas466) | The Annals of Applied Statistics, 2011 | statistics | PDF |
| [Skene2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Skene2017_An-efficient-targeted-nuclease-strategy-for-high-resolution-mapping-of.pdf) | [An efficient targeted nuclease strategy for high-resolution mapping of DNA binding sites](https://doi.org/10.7554/elife.21856) | eLife, 2017 | original | PDF, CC BY |
| [KayaOkur2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/KayaOkur2019_CUT-Tag-for-efficient-epigenomic-profiling-of-small-samples-and-single.pdf) | [CUT&Tag for efficient epigenomic profiling of small samples and single cells](https://doi.org/10.1038/s41467-019-09982-5) | Nature communications, 2019 | original | PDF, CC BY |
| [KayaOkur2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/KayaOkur2020_Efficient-low-cost-chromatin-profiling-with-CUT-Tag_from-PMC-XML.pdf) | [Efficient low-cost chromatin profiling with CUT&Tag](https://doi.org/10.1038/s41596-020-0373-x) | Nature protocols, 2020 | protocol | text PDF, no figures |
| [Meers2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Meers2019_Peak-calling-by-Sparse-Enrichment-Analysis-for-CUT-RUN-chromatin-profi.pdf) | [Peak calling by Sparse Enrichment Analysis for CUT&RUN chromatin profiling](https://doi.org/10.1186/s13072-019-0287-4) | Epigenetics & chromatin, 2019 | original | PDF, CC BY |
| [Amemiya2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Amemiya2019_The-ENCODE-Blacklist-Identification-of-Problematic-Regions-of-the-Geno.pdf) | [The ENCODE Blacklist: Identification of Problematic Regions of the Genome](https://doi.org/10.1038/s41598-019-45839-z) | Scientific reports, 2019 | resource | PDF, CC BY |
| [Ramirez2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Ramirez2016_deepTools2-a-next-generation-web-server-for-deep-sequencing-data-analy.pdf) | [deepTools2: a next generation web server for deep-sequencing data analysis](https://doi.org/10.1093/nar/gkw257) | Nucleic acids research, 2016 | original | PDF, CC BY-NC |
| [RossInnes2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/RossInnes2012_Differential-oestrogen-receptor-binding-is-associated-with-clinical-ou.pdf) | [Differential oestrogen receptor binding is associated with clinical outcome in breast cancer](https://doi.org/10.1038/nature10730) | Nature, 2012 | original | PDF |
| [Heinz2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Heinz2010_Simple-combinations-of-lineage-determining-transcription-factors-prime_from-PMC-XML.pdf) | [Simple combinations of lineage-determining transcription factors prime cis-regulatory elements required for macrophage and B cell identities](https://doi.org/10.1016/j.molcel.2010.05.004) | Molecular cell, 2010 | original | text PDF, no figures |
| [Bailey2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Bailey2015_The-MEME-Suite.pdf) | [The MEME Suite](https://doi.org/10.1093/nar/gkv416) | Nucleic acids research, 2015 | original | PDF, CC BY |
| [Yu2015](https://doi.org/10.1093/bioinformatics/btv145)\* | [ChIPseeker: an R/Bioconductor package for ChIP peak annotation, comparison and visualization](https://doi.org/10.1093/bioinformatics/btv145) | Bioinformatics (Oxford, England), 2015 | original | no |
| [Ernst2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Ernst2012_ChromHMM-automating-chromatin-state-discovery-and-characterization_from-PMC-XML.pdf) | [ChromHMM: automating chromatin-state discovery and characterization](https://doi.org/10.1038/nmeth.1906) | Nature methods, 2012 | original | text PDF, no figures |
| [ENCODE2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/ENCODE2020_Expanded-encyclopaedias-of-DNA-elements-in-the-human-and-mouse-genomes.pdf) | [Expanded encyclopaedias of DNA elements in the human and mouse genomes](https://doi.org/10.1038/s41586-020-2493-4) | Nature, 2020 | resource | PDF, CC BY |
| [Lun2016csaw](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Lun2016csaw_csaw-a-Bioconductor-package-for-differential-binding-analysis-of-ChIP.pdf) | [csaw: a Bioconductor package for differential binding analysis of ChIP-seq data using sliding windows](https://doi.org/10.1093/nar/gkv1191) | Nucleic acids research, 2016 | original | PDF, CC BY |
| [Guertin2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Guertin2018_Parallel-factor-ChIP-provides-essential-internal-control-for-quantitat.pdf) | [Parallel factor ChIP provides essential internal control for quantitative differential ChIP-seq](https://doi.org/10.1093/nar/gky252) | Nucleic acids research, 2018 | original | PDF, CC BY |
| [Rauluseviciute2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Rauluseviciute2024_JASPAR-2024-20th-anniversary-of-the-open-access-database-of-transcript.pdf) | [JASPAR 2024: 20th anniversary of the open-access database of transcription factor binding profiles](https://doi.org/10.1093/nar/gkad1059) | Nucleic acids research, 2024 | data | PDF, CC BY |

</details>

### 25 ATAC-seq

**Question.** Which parts of the genome are open?

**Biology.** Tn5 transposition, nucleosome-free and mono-nucleosome fragments, mitochondrial reads, footprints.

**Mathematics.** Fragment-length distribution; TSS enrichment; Tn5 bias; background-corrected deviation scores; normalisation choices.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Method | [Buenrostro2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Buenrostro2013_Transposition-of-native-chromatin-for-fast-and-sensitive-epigenomic-pr_from-PMC-XML.pdf), [Buenrostro2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Buenrostro2015_ATAC-seq-A-Method-for-Assaying-Chromatin-Accessibility-Genome-Wide_from-PMC-XML.pdf), [Corces2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Corces2017_An-improved-ATAC-seq-protocol-reduces-background-and-enables-interroga.pdf), [Grandi2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Grandi2022_Chromatin-accessibility-profiling-by-ATAC-seq_from-PMC-XML.pdf) |
| Analysis roadmap | [Yan2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Yan2020_From-reads-to-insight-a-hitchhiker-s-guide-to-ATAC-seq-data-analysis.pdf) |
| Peaks and blacklist | [Zhang2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Zhang2008_Model-based-analysis-of-ChIP-Seq-MACS.pdf), [Amemiya2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Amemiya2019_The-ENCODE-Blacklist-Identification-of-Problematic-Regions-of-the-Geno.pdf) |
| Differential accessibility | [Reske2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Reske2020_ATAC-seq-normalization-method-can-significantly-affect-differential-ac.pdf) |
| Footprints and motif activity | [Bentsen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Bentsen2020_ATAC-seq-footprinting-unravels-kinetics-of-transcription-factor-bindin.pdf), [Schep2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Schep2017_chromVAR-inferring-transcription-factor-associated-accessibility-from.pdf) |
| Example data and biology | [Alasoo2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Alasoo2018_Shared-genetic-effects-on-chromatin-and-gene-expression-indicate-a-rol_from-PMC-XML.pdf), [Michalska2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Michalska2018_A-Positive-Feedback-Amplifier-Circuit-That-Regulates-Interferon-IFN-St.pdf) |

**Rules to teach**

- Mapped reads in mammals: 50 million for open regions, 200 million for footprints ([Yan2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Yan2020_From-reads-to-insight-a-hitchhiker-s-guide-to-ATAC-seq-data-analysis.pdf), checked)
- Shift reads by +4 and -5 bp ([Yan2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Yan2020_From-reads-to-insight-a-hitchhiker-s-guide-to-ATAC-seq-data-analysis.pdf), checked)
- The normalisation method can change the conclusion ([Reske2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Reske2020_ATAC-seq-normalization-method-can-significantly-affect-differential-ac.pdf), checked)

**Figures to reuse**

- Yan2020, Figure 1 (CC BY): Overview of ATAC-seq datasets increase and sample output for pre-analysis and advanced analysis. a The number ...
- Yan2020, Figure 2 (CC BY): Roadmap of a typical ATAC-seq analysis. Four major steps are listed, including pre-analysis, core analysis, ...
- Yan2020, Figure 3 (CC BY): Schematic and real ATAC-seq data from core and advanced analyses. a In an ATAC-seq experiment, Tn5 binds and ...
- Bentsen2020, Figure 1 (CC BY): The TOBIAS digital genomic footprinting framework.a The concept of footprinting using ATAC-seq. Tn5 ...
- Michalska2018, Figure 3 (CC BY): IFN-dependent and -independent ISG transcription mediated by IRF1. According to the current state of ...
- Reske2020, Figure 1 (CC BY): DA distributions from the same ATAC-seq data set analyzed by 8 different DA approaches. Example MA plots for ...
- Reske2020, Figure 2 (CC BY): Output comparison of approaches for computing differential accessibility. a Output comparison of 8 approaches ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `chipseq/ENCODE_CTCF-GM12878_ENCSR000DZN`: CTCF ChIP-seq, two replicates and input, chr20-22. Source: ENCODE ENCSR000DZN, control ENCSR000EYX. *on disk (93.6 MB)*
- `atacseq/Buenrostro2013_GM12878-chr22_zenodo-3862793`: ATAC-seq of 50,000 GM12878 cells, enriched for chr22. Source: SRA SRR891268, Zenodo 3862793. *not fetched*
- `atacseq/ENCODE_GM12878-K562_ENCSR637XSC-ENCSR868FGK`: Deep ATAC-seq of GM12878 and K562, first replicate, chr20, and the GM12878 peak list. Source: ENCODE ENCSR637XSC, ENCSR868FGK. *not fetched*
- `atacseq/Alasoo2018_macrophages-IFNg-Salmonella_zenodo-1188300`: ATAC-seq counts of 145 macrophage samples in four conditions. Source: Zenodo 1188300. *not fetched*

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `epigenome`, module Dockerfile on top
- [x] Analysis: GM12878 chr22 reads from trimming to peaks (fragment sizes, the 9-base shift, TSS enrichment, depth); footprints in GM12878 and K562 on chr20 with an own Tn5 bias model and TOBIAS; macrophages with and without interferon gamma: four ways to scale, two planted experiments, motif activity by hand and with chromVAR.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 10 papers of module 25</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Buenrostro2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Buenrostro2013_Transposition-of-native-chromatin-for-fast-and-sensitive-epigenomic-pr_from-PMC-XML.pdf) | [Transposition of native chromatin for fast and sensitive epigenomic profiling of open chromatin, DNA-binding proteins and nucleosome position](https://doi.org/10.1038/nmeth.2688) | Nature methods, 2013 | original | text PDF, no figures |
| [Buenrostro2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Buenrostro2015_ATAC-seq-A-Method-for-Assaying-Chromatin-Accessibility-Genome-Wide_from-PMC-XML.pdf) | [ATAC-seq: A Method for Assaying Chromatin Accessibility Genome-Wide](https://doi.org/10.1002/0471142727.mb2129s109) | Current protocols in molecular biology, 2015 | protocol | text PDF, no figures |
| [Corces2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Corces2017_An-improved-ATAC-seq-protocol-reduces-background-and-enables-interroga.pdf) | [An improved ATAC-seq protocol reduces background and enables interrogation of frozen tissues](https://doi.org/10.1038/nmeth.4396) | Nature methods, 2017 | protocol | PDF |
| [Yan2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Yan2020_From-reads-to-insight-a-hitchhiker-s-guide-to-ATAC-seq-data-analysis.pdf) | [From reads to insight: a hitchhiker's guide to ATAC-seq data analysis](https://doi.org/10.1186/s13059-020-1929-3) | Genome biology, 2020 | guideline | PDF, CC BY |
| [Bentsen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Bentsen2020_ATAC-seq-footprinting-unravels-kinetics-of-transcription-factor-bindin.pdf) | [ATAC-seq footprinting unravels kinetics of transcription factor binding during zygotic genome activation](https://doi.org/10.1038/s41467-020-18035-1) | Nature communications, 2020 | original | PDF, CC BY |
| [Schep2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Schep2017_chromVAR-inferring-transcription-factor-associated-accessibility-from.pdf) | [chromVAR: inferring transcription-factor-associated accessibility from single-cell epigenomic data](https://doi.org/10.1038/nmeth.4401) | Nature methods, 2017 | original | PDF |
| [Reske2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Reske2020_ATAC-seq-normalization-method-can-significantly-affect-differential-ac.pdf) | [ATAC-seq normalization method can significantly affect differential accessibility analysis and interpretation](https://doi.org/10.1186/s13072-020-00342-y) | Epigenetics & chromatin, 2020 | benchmark | PDF, CC BY |
| [Grandi2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Grandi2022_Chromatin-accessibility-profiling-by-ATAC-seq_from-PMC-XML.pdf) | [Chromatin accessibility profiling by ATAC-seq](https://doi.org/10.1038/s41596-022-00692-9) | Nature protocols, 2022 | protocol | text PDF, no figures |
| [Alasoo2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Alasoo2018_Shared-genetic-effects-on-chromatin-and-gene-expression-indicate-a-rol_from-PMC-XML.pdf) | [Shared genetic effects on chromatin and gene expression indicate a role for enhancer priming in immune response](https://doi.org/10.1038/s41588-018-0046-7) | Nature genetics, 2018 | data | text PDF, no figures |
| [Michalska2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Michalska2018_A-Positive-Feedback-Amplifier-Circuit-That-Regulates-Interferon-IFN-St.pdf) | [A Positive Feedback Amplifier Circuit That Regulates Interferon (IFN)-Stimulated Gene Expression and Controls Type I and Type II IFN Responses](https://doi.org/10.3389/fimmu.2018.01135) | Frontiers in immunology, 2018 | review | PDF, CC BY |

Stored with another module: [Zhang2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Zhang2008_Model-based-analysis-of-ChIP-Seq-MACS.pdf), [Amemiya2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Amemiya2019_The-ENCODE-Blacklist-Identification-of-Problematic-Regions-of-the-Geno.pdf)

</details>

### 26 DNA methylation

**Question.** Which cytosines are methylated, and what does it tell us?

**Biology.** CpG islands, 5mC and 5hmC, bisulfite and enzymatic conversion, cell composition, epigenetic age.

**Mathematics.** $\beta=\frac{M}{M+U+100}$, $M=\log_2\frac{\beta}{1-\beta}$; beta-binomial; smoothing; constrained regression for cell mixtures; penalised regression clocks.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Bisulfite reads | [Krueger2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Krueger2011_Bismark-a-flexible-aligner-and-methylation-caller-for-Bisulfite-Seq-ap.pdf), [Krueger2012](https://doi.org/10.1038/nmeth.1828)\*, [Merkel2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Merkel2019_gemBS-high-throughput-processing-for-DNA-methylation-data-from-bisulfi.pdf) |
| Smoothing and regions from sequencing | [Hansen2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Hansen2012_BSmooth-from-whole-genome-bisulfite-sequencing-reads-to-differentially.pdf), [Hansen2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Hansen2011_Increased-methylation-variation-in-epigenetic-domains-across-cancer-ty.pdf) |
| A region with one methylated parent | [Court2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Court2014_Genome-wide-parent-of-origin-DNA-methylation-analysis-reveals-the-intr.pdf) |
| Enzymatic conversion and benchmarks | [Vaisvila2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Vaisvila2021_Enzymatic-methyl-sequencing-detects-DNA-methylation-at-single-base-res.pdf), [Foox2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Foox2021_The-SEQC2-epigenomics-quality-control-EpiQC-study.pdf) |
| Arrays | [Aryee2014](https://doi.org/10.1093/bioinformatics/btu049)\*, [Triche2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Triche2013_Low-level-processing-of-Illumina-Infinium-DNA-Methylation-BeadArrays.pdf), [Pidsley2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Pidsley2016_Critical-evaluation-of-the-Illumina-MethylationEPIC-BeadChip-microarra.pdf), [Maksimovic2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Maksimovic2016_A-cross-package-Bioconductor-workflow-for-analysing-methylation-array.pdf) |
| Scale | [Du2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Du2010_Comparison-of-Beta-value-and-M-value-methods-for-quantifying-methylati.pdf) |
| Regions | [Peters2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Peters2015_De-novo-identification-of-differentially-methylated-regions-in-the-hum.pdf) |
| Sorted T cells (data) | [Zhang2013](https://doi.org/10.1182/blood-2013-02-481788)\* |
| Cell mixture | [Houseman2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Houseman2012_DNA-methylation-arrays-as-surrogate-measures-of-cell-mixture-distribut.pdf), [Koestler2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Koestler2016_Improving-cell-mixture-deconvolution-by-identifying-optimal-DNA-methyl.pdf), [Jaffe2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Jaffe2014_Accounting-for-cellular-heterogeneity-is-critical-in-epigenome-wide-as.pdf), [Teschendorff2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Teschendorff2017_A-comparison-of-reference-based-algorithms-for-correcting-cell-type-he.pdf), [Salas2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Salas2018_An-optimized-library-for-reference-based-deconvolution-of-whole-blood.pdf), [Salas2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Salas2022_Enhanced-cell-deconvolution-of-peripheral-blood-using-DNA-methylation.pdf) |
| Large cohorts | [Min2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Min2018_Meffil-efficient-normalization-and-analysis-of-very-large-DNA-methylat.pdf) |
| Clocks | [Horvath2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Horvath2013_DNA-methylation-age-of-human-tissues-and-cell-types.pdf), [Heyn2012](https://doi.org/10.1073/pnas.1120658109)\* |
| Aging clocks, first kind: trained on age | [Hannum2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Hannum2013_Genome-wide-methylation-profiles-reveal-quantitative-views-of-human-ag_from-PMC-XML.pdf), [Horvath2018skin](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Horvath2018skin_Epigenetic-clock-for-skin-and-blood-cells-applied-to-Hutchinson-Gilfor.pdf) |
| Aging clocks, second kind: trained on health and death | [Levine2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Levine2018_An-epigenetic-biomarker-of-aging-for-lifespan-and-healthspan.pdf), [Lu2019grimage](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Lu2019grimage_DNA-methylation-GrimAge-strongly-predicts-lifespan-and-healthspan.pdf) |
| Aging clocks, third kind: the speed of aging | [Belsky2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Belsky2022_DunedinPACE-a-DNA-methylation-biomarker-of-the-pace-of-aging.pdf) |
| Aging clocks: noise between repeats, and what to be careful with | [HigginsChen2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/HigginsChen2022_A-computational-solution-for-bolstering-reliability-of-epigenetic-cloc.pdf), [Bell2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Bell2019_DNA-methylation-aging-clocks-challenges-and-recommendations.pdf), [Sugden2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Sugden2020_Patterns-of-Reliability-Assessing-the-Reproducibility-and-Integrity-of.pdf) |
| Aging clocks from open chromatin and histone marks | [Morandini2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Morandini2024_ATAC-clock-An-aging-clock-based-on-chromatin-accessibility.pdf), [deLimaCamillo2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/deLimaCamillo2025_Histone-mark-age-of-human-tissues-and-cell-types.pdf) |
| Which probes to drop, and why: SNPs, cross-reactive probes, sex chromosomes | [Chen2013probes](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Chen2013probes_Discovery-of-cross-reactive-probes-and-polymorphic-CpGs-in-the-Illumin.pdf), [Zhou2017probes](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Zhou2017probes_Comprehensive-characterization-annotation-and-innovative-use-of-Infini.pdf), [Pidsley2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Pidsley2016_Critical-evaluation-of-the-Illumina-MethylationEPIC-BeadChip-microarra.pdf) |
| Quality control before a clock: sex check, identity, contamination | [Heiss2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Heiss2018_Identifying-mislabeled-and-contaminated-DNA-methylation-microarray-dat.pdf), [Wang2021sex](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Wang2021sex_DNA-methylation-based-sex-classifier-to-predict-sex-and-identify-sex-c.pdf) |
| How a clock is fitted: penalised regression, training size, data leakage | [Friedman2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Friedman2010_Regularization-Paths-for-Generalized-Linear-Models-via-Coordinate-Desc_from-PMC-XML.pdf), [Zhang2019clock](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Zhang2019clock_Improved-precision-of-epigenetic-clock-estimates-across-tissues-and-it.pdf), [Kapoor2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kapoor2023_Leakage-and-the-reproducibility-crisis-in-machine-learning-based-scien.pdf) |
| Array generations and missing clock CpGs | [McEwen2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/McEwen2018_Systematic-evaluation-of-DNA-methylation-age-estimation-with-common-pr.pdf), [Lussier2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Lussier2024_Technical-variability-across-the-450K-EPICv1-and-EPICv2-DNA-methylatio.pdf) |
| Blood of a whole population, 14 to 94 years (data) | [Johansson2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Johansson2013_Continuous-Aging-of-the-Human-DNA-Methylome-Throughout-the-Human-Lifes.pdf) |

**Rules to teach**

- Technical noise alone moves six major clocks by up to 3 to 9 years between repeats of the same sample ([HigginsChen2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/HigginsChen2022_A-computational-solution-for-bolstering-reliability-of-epigenetic-cloc.pdf), checked)
- Mask probes whose measured C or whose extension base carries a SNP, and probes that are not unique in the bisulfite genome ([Zhou2017probes](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Zhou2017probes_Comprehensive-characterization-annotation-and-innovative-use-of-Infini.pdf), checked)
- Autosomal probes that also stick to a sex chromosome show an apparent difference in methylation between men and women ([Chen2013probes](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Chen2013probes_Discovery-of-cross-reactive-probes-and-polymorphic-CpGs-in-the-Illumin.pdf), checked)
- 19 of the 353 CpGs of the Horvath clock are not on the EPIC array, so say which array and which filling method was used ([McEwen2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/McEwen2018_Systematic-evaluation-of-DNA-methylation-age-estimation-with-common-pr.pdf), checked)
- Check the sex predicted from methylation against the reported sex before any clock ([Heiss2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Heiss2018_Identifying-mislabeled-and-contaminated-DNA-methylation-microarray-dat.pdf), checked)
- Check results against the published list of EPIC probes affected by cross-hybridisation or nearby variants ([Pidsley2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Pidsley2016_Critical-evaluation-of-the-Illumina-MethylationEPIC-BeadChip-microarra.pdf), checked)

**Figures to reuse**

- Krueger2011, Figure 1 (CC BY-NC): Bismark's approach to bisulfite mapping and methylation calling. (A) Reads from a BS-Seq experiment are ...
- Vaisvila2021, Figure 2 (CC BY-NC): Enzymatic methyl-seq (EM-seq) mechanism of action and workflow. (A) Principle pathways that are important for ...
- Court2014, Figure 3 (CC BY-NC): H3K4me3 chromatin profile and DNA methylation at imprinted loci. (A) Map of the human GNAS locus on ...
- Hansen2012, Figure 1 (CC BY): The need for biological replicates. We show smoothed methylation profiles for three normal samples (blue) and ...
- Hansen2012, Figure 2 (CC BY): Quality control plots. (a) M-bias plot for the Hansen data, a WGBS experiment on cancer samples. Each sample ...
- Hansen2012, Figure 3 (CC BY): The advantages of smoothing. (a) Points represent single-CpG methylation estimates plotted against their ...
- Maksimovic2016, Figure 1 (CC BY): Illumina Infinium HumanMethylation450 assay, reproduced from Maksimovic et al., 2012.( a) Infinium I assay. ...
- Du2010, Figure 1 (CC BY): The relationship curve between M-value and Beta-value.
- Jaffe2014, Figure 1 (CC BY): Illustration of how blood composition drives observed age differences. (A) Heatmap of the cell sorted data ...
- Houseman2012, Figure 3 (CC BY): Results of cell mixture reconstruction experiments validating prediction of individual profiles. Expected and ...
- Horvath2013, Figure 2 (CC BY): Chronological age (y-axis) versus DNAm age (x-axis) in the test data. (A) Across all test data, the age ...
- Wang2021sex, Figure 1 (CC BY): Females and males exhibit distinct methylation patterns at sex-associated CpG sites on the two sex ...
- Heiss2018, Figure 3 (CC BY): Average fluorescence intensities of probes targeting the X chromosome (x-axis) or targeting the Y chromosome ...
- McEwen2018, Figure 1 (CC BY): DNA methylation age comparison between 450K or EPIC Monocyte data across preprocessing methods. Identical ...
- Sugden2020, Figure 4 (CC BY): Reliabilities of Probes Included in Established, Publicly Available DNA Methylation Algorithms ...
- Zhang2019clock, Figure 1 (CC BY): The relationship between training sample size and predictor error measured at the square root of the mean ...

**Data**

- `dna_methylation/Zhang2013_sorted-T-cells-450k_GSE49667`: 450k arrays of sorted T cells of three donors. Source: GEO GSE49667, Bioconductor methylationArrayAnalysis. *not fetched*
- `dna_methylation/Bismark-test_github`: 10,000 bisulfite reads for a quick alignment test. Source: github FelixKrueger/Bismark. *not fetched; the registered address no longer works, find a new one*
- `dna_methylation/ENCODE_GM12878-WGBS_ENCSR890UQO`: Whole genome bisulfite sequencing of GM12878: reads and calls of parts of chr20. Source: ENCODE ENCSR890UQO. *not fetched*
- `dna_methylation/Hansen2011_colon-cancer-WGBS_bsseqData`: Bisulfite sequencing of colon tumours and normal tissue, chr21 and chr22. Source: Bioconductor bsseqData. *not fetched*
- `dna_methylation/Salas2018_blood-cells-mixtures_GSE110554`: EPIC arrays of 37 sorted blood cell samples and 12 mixtures with known shares. Source: GEO GSE110554. *not fetched*
- `dna_methylation/Koestler2016_blood-mixtures_GSE77797`: 450k arrays of 12 mixtures with known shares and 6 blood samples with counted cells. Source: GEO GSE77797. *not fetched*
- `dna_methylation/Horvath2013_clock`: 353 CpGs and weights of the epigenetic clock. Source: Additional file 3 of the paper. *not fetched*
- `dna_methylation/Hannum2013_clock`: 71 CpGs and weights of the blood clock. Source: Supplementary table mmc2 of the paper. *not fetched*
- `dna_methylation/Levine2018_phenoage_clock`: 513 CpGs and weights of DNAm PhenoAge. Source: Supplement SD2 of the paper. *not fetched*
- `dna_methylation/Johansson2013_blood-ageing-450k_GSE87571`: 450k arrays of whole blood of 122 people aged 14 to 91. Source: GEO GSE87571. *not fetched*
- `dna_methylation/Pidsley2016_same-DNA-two-arrays_GSE86833`: The same 15 DNA samples on the 450k and on the EPIC array, two of them in duplicate. Source: GEO GSE86833 and GSE86831. *not fetched*
- `dna_methylation/Pidsley2016_probe-lists`: Probes that bind in more than one place, and probes over a genetic variant. Source: Additional files 1, 4 and 5 of the paper. *not fetched*
- `reference/GRCh37`: CpG islands and RefSeq genes of hg19. Source: UCSC hg19. *not fetched*

**Notes**

- 26e explains GrimAge (Lu2019grimage) and DunedinPACE (Belsky2022) but calculates neither. The GrimAge weights are not published, and DunedinPACE needs the mean and the spread of 20,000 probes in its own reference cohort, which are part of its R package and not of the paper.
- Clocks from open chromatin and histone marks (Morandini2024, deLimaCamillo2025) are not built. They need ATAC or ChIP data and would belong to module 25 or 47.

**To do**

- [ ] Fetch by hand: Aryee2014, Krueger2012, Zhang2013, Heyn2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Five parts: (a) Bismark rebuilt by hand and checked against ENCODE; (b) BSmooth and regions in colon cancer; (c) 450k arrays of sorted T cells, checked against the published workflow; (d) cell mixtures with known shares and the Horvath clock by hand; (e) three clocks on 122 people of known age, the probe filters they survive, the same DNA on two arrays and twice on one, and a clock fitted here with glmnet.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 43 papers of module 26</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Krueger2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Krueger2011_Bismark-a-flexible-aligner-and-methylation-caller-for-Bisulfite-Seq-ap.pdf) | [Bismark: a flexible aligner and methylation caller for Bisulfite-Seq applications](https://doi.org/10.1093/bioinformatics/btr167) | Bioinformatics (Oxford, England), 2011 | original | PDF, CC BY-NC |
| [Aryee2014](https://doi.org/10.1093/bioinformatics/btu049)\* | [Minfi: a flexible and comprehensive Bioconductor package for the analysis of Infinium DNA methylation microarrays](https://doi.org/10.1093/bioinformatics/btu049) | Bioinformatics (Oxford, England), 2014 | original | no |
| [Du2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Du2010_Comparison-of-Beta-value-and-M-value-methods-for-quantifying-methylati.pdf) | [Comparison of Beta-value and M-value methods for quantifying methylation levels by microarray analysis](https://doi.org/10.1186/1471-2105-11-587) | BMC bioinformatics, 2010 | statistics | PDF, CC BY |
| [Houseman2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Houseman2012_DNA-methylation-arrays-as-surrogate-measures-of-cell-mixture-distribut.pdf) | [DNA methylation arrays as surrogate measures of cell mixture distribution](https://doi.org/10.1186/1471-2105-13-86) | BMC bioinformatics, 2012 | original | PDF, CC BY |
| [Horvath2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Horvath2013_DNA-methylation-age-of-human-tissues-and-cell-types.pdf) | [DNA methylation age of human tissues and cell types](https://doi.org/10.1186/gb-2013-14-10-r115) | Genome biology, 2013 | original | PDF, CC BY |
| [Hansen2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Hansen2012_BSmooth-from-whole-genome-bisulfite-sequencing-reads-to-differentially.pdf) | [BSmooth: from whole genome bisulfite sequencing reads to differentially methylated regions](https://doi.org/10.1186/gb-2012-13-10-r83) | Genome biology, 2012 | original | PDF, CC BY |
| [Maksimovic2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Maksimovic2016_A-cross-package-Bioconductor-workflow-for-analysing-methylation-array.pdf) | [A cross-package Bioconductor workflow for analysing methylation array data](https://doi.org/10.12688/f1000research.8839.3) | F1000Research, 2016 | protocol | PDF, CC BY |
| [Triche2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Triche2013_Low-level-processing-of-Illumina-Infinium-DNA-Methylation-BeadArrays.pdf) | [Low-level processing of Illumina Infinium DNA Methylation BeadArrays](https://doi.org/10.1093/nar/gkt090) | Nucleic acids research, 2013 | original | PDF, CC BY-NC |
| [Peters2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Peters2015_De-novo-identification-of-differentially-methylated-regions-in-the-hum.pdf) | [De novo identification of differentially methylated regions in the human genome](https://doi.org/10.1186/1756-8935-8-6) | Epigenetics & chromatin, 2015 | original | PDF, CC BY |
| [Vaisvila2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Vaisvila2021_Enzymatic-methyl-sequencing-detects-DNA-methylation-at-single-base-res.pdf) | [Enzymatic methyl sequencing detects DNA methylation at single-base resolution from picograms of DNA](https://doi.org/10.1101/gr.266551.120) | Genome research, 2021 | original | PDF, CC BY-NC |
| [Pidsley2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Pidsley2016_Critical-evaluation-of-the-Illumina-MethylationEPIC-BeadChip-microarra.pdf) | [Critical evaluation of the Illumina MethylationEPIC BeadChip microarray for whole-genome DNA methylation profiling](https://doi.org/10.1186/s13059-016-1066-1) | Genome biology, 2016 | benchmark | PDF, CC BY |
| [Krueger2012](https://doi.org/10.1038/nmeth.1828)\* | [DNA methylome analysis using short bisulfite sequencing data](https://doi.org/10.1038/nmeth.1828) | Nature methods, 2012 | guideline | no |
| [Foox2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Foox2021_The-SEQC2-epigenomics-quality-control-EpiQC-study.pdf) | [The SEQC2 epigenomics quality control (EpiQC) study](https://doi.org/10.1186/s13059-021-02529-2) | Genome biology, 2021 | benchmark | PDF, CC BY |
| [Teschendorff2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Teschendorff2017_A-comparison-of-reference-based-algorithms-for-correcting-cell-type-he.pdf) | [A comparison of reference-based algorithms for correcting cell-type heterogeneity in Epigenome-Wide Association Studies](https://doi.org/10.1186/s12859-017-1511-5) | BMC bioinformatics, 2017 | benchmark | PDF, CC BY |
| [Salas2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Salas2018_An-optimized-library-for-reference-based-deconvolution-of-whole-blood.pdf) | [An optimized library for reference-based deconvolution of whole-blood biospecimens assayed using the Illumina HumanMethylationEPIC BeadArray](https://doi.org/10.1186/s13059-018-1448-7) | Genome biology, 2018 | resource | PDF, CC BY |
| [Salas2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Salas2022_Enhanced-cell-deconvolution-of-peripheral-blood-using-DNA-methylation.pdf) | [Enhanced cell deconvolution of peripheral blood using DNA methylation for high-resolution immune profiling](https://doi.org/10.1038/s41467-021-27864-7) | Nature communications, 2022 | resource | PDF, CC BY |
| [Min2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Min2018_Meffil-efficient-normalization-and-analysis-of-very-large-DNA-methylat.pdf) | [Meffil: efficient normalization and analysis of very large DNA methylation datasets](https://doi.org/10.1093/bioinformatics/bty476) | Bioinformatics (Oxford, England), 2018 | original | PDF, CC BY |
| [Court2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Court2014_Genome-wide-parent-of-origin-DNA-methylation-analysis-reveals-the-intr.pdf) | [Genome-wide parent-of-origin DNA methylation analysis reveals the intricacies of human imprinting and suggests a germline methylation-independent mechanism of establishment](https://doi.org/10.1101/gr.164913.113) | Genome research, 2014 | application | PDF, CC BY-NC |
| [Merkel2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Merkel2019_gemBS-high-throughput-processing-for-DNA-methylation-data-from-bisulfi.pdf) | [gemBS: high throughput processing for DNA methylation data from bisulfite sequencing](https://doi.org/10.1093/bioinformatics/bty690) | Bioinformatics (Oxford, England), 2019 | original | PDF |
| [Zhang2013](https://doi.org/10.1182/blood-2013-02-481788)\* | [Genome-wide DNA methylation analysis identifies hypomethylated genes regulated by FOXP3 in human regulatory T cells](https://doi.org/10.1182/blood-2013-02-481788) | Blood, 2013 | application | no |
| [Hansen2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Hansen2011_Increased-methylation-variation-in-epigenetic-domains-across-cancer-ty.pdf) | [Increased methylation variation in epigenetic domains across cancer types](https://doi.org/10.1038/ng.865) | Nature genetics, 2011 | application | PDF |
| [Koestler2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Koestler2016_Improving-cell-mixture-deconvolution-by-identifying-optimal-DNA-methyl.pdf) | [Improving cell mixture deconvolution by identifying optimal DNA methylation libraries (IDOL)](https://doi.org/10.1186/s12859-016-0943-7) | BMC bioinformatics, 2016 | original | PDF, CC BY |
| [Heyn2012](https://doi.org/10.1073/pnas.1120658109)\* | [Distinct DNA methylomes of newborns and centenarians](https://doi.org/10.1073/pnas.1120658109) | Proceedings of the National Academy of Sciences of the United States of America, 2012 | data | no |
| [Jaffe2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Jaffe2014_Accounting-for-cellular-heterogeneity-is-critical-in-epigenome-wide-as.pdf) | [Accounting for cellular heterogeneity is critical in epigenome-wide association studies](https://doi.org/10.1186/gb-2014-15-2-r31) | Genome biology, 2014 | best-practice | PDF, CC BY |
| [Hannum2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Hannum2013_Genome-wide-methylation-profiles-reveal-quantitative-views-of-human-ag_from-PMC-XML.pdf) | [Genome-wide methylation profiles reveal quantitative views of human aging rates](https://doi.org/10.1016/j.molcel.2012.10.016) | Molecular cell, 2013 | original | text PDF, no figures |
| [Levine2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Levine2018_An-epigenetic-biomarker-of-aging-for-lifespan-and-healthspan.pdf) | [An epigenetic biomarker of aging for lifespan and healthspan](https://doi.org/10.18632/aging.101414) | Aging, 2018 | original | PDF, CC BY |
| [Lu2019grimage](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Lu2019grimage_DNA-methylation-GrimAge-strongly-predicts-lifespan-and-healthspan.pdf) | [DNA methylation GrimAge strongly predicts lifespan and healthspan](https://doi.org/10.18632/aging.101684) | Aging, 2019 | original | PDF, CC BY |
| [Belsky2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Belsky2022_DunedinPACE-a-DNA-methylation-biomarker-of-the-pace-of-aging.pdf) | [DunedinPACE, a DNA methylation biomarker of the pace of aging](https://doi.org/10.7554/elife.73420) | eLife, 2022 | original | PDF, CC0 |
| [HigginsChen2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/HigginsChen2022_A-computational-solution-for-bolstering-reliability-of-epigenetic-cloc.pdf) | [A computational solution for bolstering reliability of epigenetic clocks: Implications for clinical trials and longitudinal tracking](https://doi.org/10.1038/s43587-022-00248-2) | Nature aging, 2022 | original | PDF |
| [Horvath2018skin](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Horvath2018skin_Epigenetic-clock-for-skin-and-blood-cells-applied-to-Hutchinson-Gilfor.pdf) | [Epigenetic clock for skin and blood cells applied to Hutchinson Gilford Progeria Syndrome and ex vivo studies](https://doi.org/10.18632/aging.101508) | Aging, 2018 | original | PDF, CC BY |
| [Bell2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Bell2019_DNA-methylation-aging-clocks-challenges-and-recommendations.pdf) | [DNA methylation aging clocks: challenges and recommendations](https://doi.org/10.1186/s13059-019-1824-y) | Genome biology, 2019 | guideline | PDF, CC BY |
| [Morandini2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Morandini2024_ATAC-clock-An-aging-clock-based-on-chromatin-accessibility.pdf) | [ATAC-clock: An aging clock based on chromatin accessibility](https://doi.org/10.1007/s11357-023-00986-0) | GeroScience, 2024 | original | PDF, CC BY |
| [deLimaCamillo2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/deLimaCamillo2025_Histone-mark-age-of-human-tissues-and-cell-types.pdf) | [Histone mark age of human tissues and cell types](https://doi.org/10.1126/sciadv.adk9373) | Science advances, 2025 | original | PDF, CC BY-NC |
| [Zhou2017probes](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Zhou2017probes_Comprehensive-characterization-annotation-and-innovative-use-of-Infini.pdf) | [Comprehensive characterization, annotation and innovative use of Infinium DNA methylation BeadChip probes](https://doi.org/10.1093/nar/gkw967) | Nucleic acids research, 2017 | original | PDF, CC BY-NC |
| [Chen2013probes](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Chen2013probes_Discovery-of-cross-reactive-probes-and-polymorphic-CpGs-in-the-Illumin.pdf) | [Discovery of cross-reactive probes and polymorphic CpGs in the Illumina Infinium HumanMethylation450 microarray](https://doi.org/10.4161/epi.23470) | Epigenetics, 2013 | original | PDF, CC BY-NC |
| [Heiss2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Heiss2018_Identifying-mislabeled-and-contaminated-DNA-methylation-microarray-dat.pdf) | [Identifying mislabeled and contaminated DNA methylation microarray data: an extended quality control toolset with examples from GEO](https://doi.org/10.1186/s13148-018-0504-1) | Clinical epigenetics, 2018 | original | PDF, CC BY |
| [McEwen2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/McEwen2018_Systematic-evaluation-of-DNA-methylation-age-estimation-with-common-pr.pdf) | [Systematic evaluation of DNA methylation age estimation with common preprocessing methods and the Infinium MethylationEPIC BeadChip array](https://doi.org/10.1186/s13148-018-0556-2) | Clinical epigenetics, 2018 | benchmark | PDF, CC BY |
| [Friedman2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Friedman2010_Regularization-Paths-for-Generalized-Linear-Models-via-Coordinate-Desc_from-PMC-XML.pdf) | [Regularization Paths for Generalized Linear Models via Coordinate Descent](https://doi.org/) | Journal of statistical software, 2010 | original | text PDF, no figures |
| [Zhang2019clock](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Zhang2019clock_Improved-precision-of-epigenetic-clock-estimates-across-tissues-and-it.pdf) | [Improved precision of epigenetic clock estimates across tissues and its implication for biological ageing](https://doi.org/10.1186/s13073-019-0667-1) | Genome medicine, 2019 | original | PDF, CC BY |
| [Sugden2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Sugden2020_Patterns-of-Reliability-Assessing-the-Reproducibility-and-Integrity-of.pdf) | [Patterns of Reliability: Assessing the Reproducibility and Integrity of DNA Methylation Measurement](https://doi.org/10.1016/j.patter.2020.100014) | Patterns (New York, N.Y.), 2020 | benchmark | PDF, CC BY |
| [Wang2021sex](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Wang2021sex_DNA-methylation-based-sex-classifier-to-predict-sex-and-identify-sex-c.pdf) | [DNA methylation-based sex classifier to predict sex and identify sex chromosome aneuploidy](https://doi.org/10.1186/s12864-021-07675-2) | BMC genomics, 2021 | original | PDF, CC BY |
| [Lussier2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Lussier2024_Technical-variability-across-the-450K-EPICv1-and-EPICv2-DNA-methylatio.pdf) | [Technical variability across the 450K, EPICv1, and EPICv2 DNA methylation arrays: lessons learned for clinical and longitudinal studies](https://doi.org/10.1186/s13148-024-01761-4) | Clinical epigenetics, 2024 | benchmark | PDF, CC BY |
| [Johansson2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/26_dna_methylation/Johansson2013_Continuous-Aging-of-the-Human-DNA-Methylome-Throughout-the-Human-Lifes.pdf) | [Continuous Aging of the Human DNA Methylome Throughout the Human Lifespan](https://doi.org/10.1371/journal.pone.0067378) | PloS one, 2013 | data | PDF, CC BY |

</details>

### 27 Hi-C and the 3D genome

**Question.** Which parts of the genome touch each other?

**Biology.** Territories, compartments A and B, domains, loops, CTCF and cohesin.

**Mathematics.** Contact probability $P(s)\propto s^{-\gamma}$; iterative correction; eigenvector of the correlation matrix; insulation score; observed over expected.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Method | [LiebermanAiden2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/LiebermanAiden2009_Comprehensive-mapping-of-long-range-interactions-reveals-folding-princ_from-PMC-XML.pdf), [Rao2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Rao2014_A-3D-map-of-the-human-genome-at-kilobase-resolution-reveals-principles_from-PMC-XML.pdf) |
| Reads to pairs to matrix | [Open2C2024pairtools](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Open2C2024pairtools_Pairtools-From-sequencing-data-to-chromosome-contacts.pdf), [Abdennur2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Abdennur2020_Cooler-scalable-storage-for-Hi-C-data-and-other-genomically-labeled-ar.pdf) |
| Balance | [Imakaev2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Imakaev2012_Iterative-correction-of-Hi-C-data-reveals-hallmarks-of-chromosome-orga.pdf) |
| Compartments, domains, loops | [Open2C2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Open2C2024_Cooltools-Enabling-high-resolution-Hi-C-analysis-in-Python.pdf), [Dixon2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Dixon2012_Topological-domains-in-mammalian-genomes-identified-by-analysis-of-chr.pdf) |
| Loop extrusion | [Fudenberg2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Fudenberg2016_Formation-of-Chromosomal-Domains-by-Loop-Extrusion.pdf), [Barrington2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Barrington2017_Cohesin-biology-meets-the-loop-extrusion-model.pdf), [Hansen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Hansen2020_CTCF-as-a-boundary-factor-for-cohesin-mediated-loop-extrusion-evidence.pdf) |
| Guides and protocol | [Lajoie2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Lajoie2015_The-Hitchhiker-s-guide-to-Hi-C-analysis-practical-guidelines_from-PMC-XML.pdf), [Belton2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Belton2012_Hi-C-a-comprehensive-technique-to-capture-the-conformation-of-genomes_from-PMC-XML.pdf), [Pal2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Pal2019_Hi-C-analysis-from-data-generation-to-integration.pdf) |
| The yeast nucleus | [Duan2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Duan2010_A-three-dimensional-model-of-the-yeast-genome.pdf), [LazarStefanita2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/LazarStefanita2017_Cohesins-and-condensins-orchestrate-the-4D-dynamics-of-yeast-chromosom.pdf), [Belton2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Belton2015_The-Conformation-of-Yeast-Chromosome-III-Is-Mating-Type-Dependent-and_from-PMC-XML.pdf) |
| Micro-C maps (data) | [Krietenstein2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Krietenstein2020_Ultrastructural-Details-of-Mammalian-Chromosome-Architecture.pdf) |
| Cells without cohesin or CTCF | [Rao2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Rao2017_Cohesin-Loss-Eliminates-All-Loop-Domains.pdf), [Hsieh2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Hsieh2022_Enhancer-promoter-interactions-and-transcription-are-largely-maintaine.pdf) |

**Rules to teach**

- Iterative correction assumes that every locus is equally visible ([Imakaev2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Imakaev2012_Iterative-correction-of-Hi-C-data-reveals-hallmarks-of-chromosome-orga.pdf), checked)

**Figures to reuse**

- Pal2019, Figure 1 (CC BY): Hi-C data, from generation to contact matrix. The figure shows a schematic representation of Hi-C data ...
- LazarStefanita2017, Figure 1 (CC BY): Comparison of genome structures recovered from five synchronized stages over the cell cycle AOverview of the ...
- Open2C2024pairtools, Figure 1 (CC BY): Processing 3C+ data using pairtools.a. Outline of 3C+ data processing leveraging pairtools. First, a ...
- Hansen2020, Figure 1 (CC BY): A simplified illustration of how contact map features are shaped by A/B-compartmentalization and loop ...
- Open2C2024, Figure 2 (CC BY): Expected and contact frequency versus distance.a. Observed contact map for HFF Micro-C for chr2 and chr17 at ...
- Open2C2024, Figure 3 (CC BY): Compartments and eigenvectors.a. To obtain cis compartments profiles, observed maps are first divided by ...
- Open2C2024, Figure 5 (CC BY): Insulation and boundaries.a. Diamond insulation is calculated as the sum in a sliding window (gray) across ...
- Barrington2017, Figure 2 (CC BY): Models for domain formation by cohesin as a loop extruding factor. a Cohesin binds within a small genomic ...
- Hansen2020, Figure 2 (CC BY): Overview of cohesin, CTCF, and loop extrusion. (a) Overview of mammalian cohesin and some of its regulatory ...
- Open2C2024, Figure 6 (CC BY): Dots.a. Dots calls from a region of chromosome 17, highlighted by squares on the upper triangular portion of ...

**Data**

- `hic/Krietenstein2020_HFF-MicroC_osf-3h9js`: Micro-C contact map of human fibroblasts, chr2 and chr17. Source: OSF 3h9js (cooltools examples). *not fetched*
- `hic/Belton2015_yeast-mating-types_GSE73890`: Hi-C reads of baker's yeast, mating types alpha (one run) and a (first 1.84 million pairs). Source: GSE73890, SRR2601842 and SRR2601851. *not fetched*
- `hic/Hsieh2022_mESC-degrons_osf`: Micro-C maps of mouse stem cells: untreated, without RAD21, without CTCF. Source: OSF u75pd, 5xaut, xwy9j. *not fetched*
- `reference/sacCer3`: Genome of baker's yeast and the places of its centromeres. Source: UCSC sacCer3 (SGD). *not fetched*

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `hic`, module Dockerfile on top
- [x] Analysis: Three lessons. 27a: yeast reads to a contact map, each step by hand and compared with pairtools and cooler; centromeres, rDNA, mating types. 27b: distance, compartments, insulation and CTCF at the borders in human fibroblasts, compared with cooltools. 27c: search for loops by hand, direction of CTCF, mouse cells without cohesin or CTCF, and a small simulation of loop extrusion.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 19 papers of module 27</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [LiebermanAiden2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/LiebermanAiden2009_Comprehensive-mapping-of-long-range-interactions-reveals-folding-princ_from-PMC-XML.pdf) | [Comprehensive mapping of long-range interactions reveals folding principles of the human genome](https://doi.org/10.1126/science.1181369) | Science (New York, N.Y.), 2009 | original | text PDF, no figures |
| [Rao2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Rao2014_A-3D-map-of-the-human-genome-at-kilobase-resolution-reveals-principles_from-PMC-XML.pdf) | [A 3D map of the human genome at kilobase resolution reveals principles of chromatin looping](https://doi.org/10.1016/j.cell.2014.11.021) | Cell, 2014 | original | text PDF, no figures |
| [Imakaev2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Imakaev2012_Iterative-correction-of-Hi-C-data-reveals-hallmarks-of-chromosome-orga.pdf) | [Iterative correction of Hi-C data reveals hallmarks of chromosome organization](https://doi.org/10.1038/nmeth.2148) | Nature methods, 2012 | original | PDF |
| [Abdennur2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Abdennur2020_Cooler-scalable-storage-for-Hi-C-data-and-other-genomically-labeled-ar.pdf) | [Cooler: scalable storage for Hi-C data and other genomically labeled arrays](https://doi.org/10.1093/bioinformatics/btz540) | Bioinformatics (Oxford, England), 2020 | original | PDF |
| [Open2C2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Open2C2024_Cooltools-Enabling-high-resolution-Hi-C-analysis-in-Python.pdf) | [Cooltools: Enabling high-resolution Hi-C analysis in Python](https://doi.org/10.1371/journal.pcbi.1012067) | PLoS computational biology, 2024 | original | PDF, CC BY |
| [Dixon2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Dixon2012_Topological-domains-in-mammalian-genomes-identified-by-analysis-of-chr.pdf) | [Topological domains in mammalian genomes identified by analysis of chromatin interactions](https://doi.org/10.1038/nature11082) | Nature, 2012 | original | PDF |
| [Lajoie2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Lajoie2015_The-Hitchhiker-s-guide-to-Hi-C-analysis-practical-guidelines_from-PMC-XML.pdf) | [The Hitchhiker's guide to Hi-C analysis: practical guidelines](https://doi.org/10.1016/j.ymeth.2014.10.031) | Methods (San Diego, Calif.), 2015 | guideline | text PDF, no figures |
| [Open2C2024pairtools](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Open2C2024pairtools_Pairtools-From-sequencing-data-to-chromosome-contacts.pdf) | [Pairtools: From sequencing data to chromosome contacts](https://doi.org/10.1371/journal.pcbi.1012164) | PLoS computational biology, 2024 | original | PDF, CC BY |
| [Fudenberg2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Fudenberg2016_Formation-of-Chromosomal-Domains-by-Loop-Extrusion.pdf) | [Formation of Chromosomal Domains by Loop Extrusion](https://doi.org/10.1016/j.celrep.2016.04.085) | Cell reports, 2016 | original | PDF |
| [Krietenstein2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Krietenstein2020_Ultrastructural-Details-of-Mammalian-Chromosome-Architecture.pdf) | [Ultrastructural Details of Mammalian Chromosome Architecture](https://doi.org/10.1016/j.molcel.2020.03.003) | Molecular cell, 2020 | data | PDF |
| [Belton2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Belton2015_The-Conformation-of-Yeast-Chromosome-III-Is-Mating-Type-Dependent-and_from-PMC-XML.pdf) | [The Conformation of Yeast Chromosome III Is Mating Type Dependent and Controlled by the Recombination Enhancer](https://doi.org/10.1016/j.celrep.2015.10.063) | Cell reports, 2015 | data | text PDF, no figures |
| [Duan2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Duan2010_A-three-dimensional-model-of-the-yeast-genome.pdf) | [A three-dimensional model of the yeast genome](https://doi.org/10.1038/nature08973) | Nature, 2010 | original | PDF |
| [Hsieh2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Hsieh2022_Enhancer-promoter-interactions-and-transcription-are-largely-maintaine.pdf) | [Enhancer-promoter interactions and transcription are largely maintained upon acute loss of CTCF, cohesin, WAPL or YY1](https://doi.org/10.1038/s41588-022-01223-8) | Nature genetics, 2022 | data | PDF, CC BY |
| [Rao2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Rao2017_Cohesin-Loss-Eliminates-All-Loop-Domains.pdf) | [Cohesin Loss Eliminates All Loop Domains](https://doi.org/10.1016/j.cell.2017.09.026) | Cell, 2017 | original | PDF |
| [Belton2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Belton2012_Hi-C-a-comprehensive-technique-to-capture-the-conformation-of-genomes_from-PMC-XML.pdf) | [Hi-C: a comprehensive technique to capture the conformation of genomes](https://doi.org/10.1016/j.ymeth.2012.05.001) | Methods (San Diego, Calif.), 2012 | protocol | text PDF, no figures |
| [Pal2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Pal2019_Hi-C-analysis-from-data-generation-to-integration.pdf) | [Hi-C analysis: from data generation to integration](https://doi.org/10.1007/s12551-018-0489-1) | Biophysical reviews, 2019 | review | PDF, CC BY |
| [LazarStefanita2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/LazarStefanita2017_Cohesins-and-condensins-orchestrate-the-4D-dynamics-of-yeast-chromosom.pdf) | [Cohesins and condensins orchestrate the 4D dynamics of yeast chromosomes during the cell cycle](https://doi.org/10.15252/embj.201797342) | The EMBO journal, 2017 | data | PDF, CC BY |
| [Barrington2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Barrington2017_Cohesin-biology-meets-the-loop-extrusion-model.pdf) | [Cohesin biology meets the loop extrusion model](https://doi.org/10.1007/s10577-017-9550-3) | Chromosome research : an international journal on the molecular, supramolecular and evolutionary aspects of chromosome biology, 2017 | review | PDF, CC BY |
| [Hansen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Hansen2020_CTCF-as-a-boundary-factor-for-cohesin-mediated-loop-extrusion-evidence.pdf) | [CTCF as a boundary factor for cohesin-mediated loop extrusion: evidence for a multi-step mechanism](https://doi.org/10.1080/19491034.2020.1782024) | Nucleus (Austin, Tex.), 2020 | review | PDF, CC BY |

</details>

### 28 Amplicon microbiome (16S)

**Question.** Which bacteria are there, judged by one gene?

**Biology.** 16S variable regions, chimeras, contamination, gene copy number.

**Mathematics.** Error model behind ASVs; Shannon and Simpson; UniFrac; PERMANOVA; centred log-ratio; bias correction for sampling fraction.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Reads to sequence variants | [Callahan2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Callahan2016_DADA2-High-resolution-sample-inference-from-Illumina-amplicon-data.pdf), [Callahan2016wf](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Callahan2016wf_Bioconductor-Workflow-for-Microbiome-Data-Analysis-from-raw-reads-to-c.pdf), [Callahan2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Callahan2017_Exact-sequence-variants-should-replace-operational-taxonomic-units-in.pdf) |
| Platform | [Bolyen2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Bolyen2019_Reproducible-interactive-scalable-and-extensible-microbiome-data-scien_from-PMC-XML.pdf), [McMurdie2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/McMurdie2013_phyloseq-an-R-package-for-reproducible-interactive-analysis-and-graphi.pdf) |
| What the variable regions can tell | [Johnson2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Johnson2019_Evaluation-of-16S-rRNA-gene-sequencing-for-species-and-strain-level-mi.pdf) |
| Taxonomy | [Wang2007](https://doi.org/10.1128/aem.00062-07)\*, [Quast2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Quast2013_The-SILVA-ribosomal-RNA-gene-database-project-improved-data-processing.pdf) |
| Contaminants | [Salter2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Salter2014_Reagent-and-laboratory-contamination-can-critically-impact-sequence-ba.pdf), [Davis2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Davis2018_Simple-statistical-identification-and-removal-of-contaminant-sequences.pdf) |
| Composition and depth | [Gloor2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Gloor2017_Microbiome-Datasets-Are-Compositional-And-This-Is-Not-Optional.pdf), [McMurdie2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/McMurdie2014_Waste-not-want-not-why-rarefying-microbiome-data-is-inadmissible.pdf) |
| Diversity | [Lozupone2005](https://doi.org/10.1128/aem.71.12.8228-8235.2005)\* |
| Differential abundance | [Lin2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Lin2020_Analysis-of-compositions-of-microbiomes-with-bias-correction.pdf), [Nearing2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Nearing2022_Microbiome-differential-abundance-methods-produce-different-results-ac.pdf) |
| Advice and data | [Knight2018](https://doi.org/10.1038/s41579-018-0029-9)\*, [Kozich2013](https://doi.org/10.1128/aem.01043-13)\* |

**Rules to teach**

- Use exact sequence variants, not OTUs, as the unit ([Callahan2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Callahan2017_Exact-sequence-variants-should-replace-operational-taxonomic-units-in.pdf), checked)
- ALDEx2 and ANCOM-II agree best with the consensus of methods; run more than one ([Nearing2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Nearing2022_Microbiome-differential-abundance-methods-produce-different-results-ac.pdf), checked)

**Figures to reuse**

- Johnson2019, Figure 1 (CC BY): In-silico comparison of 16S rRNA variable regions. a Shannon entropy across the 16S gene based on the ...
- Callahan2017, Figure 1 (CC BY): The extent of the validity of de novo OTUs, closed-reference OTUs and ASVs determined from a focal data set.
- Gloor2017, Figure 1 (CC BY): High-throughput sequencing data are compositional. (A) illustrates that the data observed after sequencing a ...
- Lin2020, Figure 1 (CC BY): The distinction between absolute abundances and relative abundances.As shown in this figure, all taxa (in ...
- Salter2014, Figure 1 (CC BY): Summary of 16S rRNA gene sequencing taxonomic assignment from ten-fold diluted pure cultures and controls. ...
- Davis2018, Figure 1 (CC BY): Mixture model of contaminants and non-contaminants in MGS experiments. Contaminant DNA is expected to be ...

**Data**

- `amplicon/Kozich2013_MiSeq-SOP_mothur`: 16S V4 reads, stool of mice early and late after weaning, and a mock community. Source: mothur MiSeq SOP. *not fetched*
- `amplicon/Quast2013_SILVA-138.1_zenodo-4587955`: SILVA training set for DADA2. Source: Zenodo 4587955. *not fetched*

**To do**

- [ ] Fetch by hand: Kozich2013, Wang2007, Lozupone2005, Knight2018
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: 28a: MiSeq SOP with DADA2; the mock community as truth for raw reads, OTUs and ASVs; p-value and classifier by hand. 28b: diversity, distances and PERMANOVA by hand; planted changes in real samples show which abundance method can be trusted; early against late samples of one mouse. 28c: contamination in 569 mouth swabs and controls with decontam, both tests by hand.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 17 papers of module 28</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Callahan2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Callahan2016_DADA2-High-resolution-sample-inference-from-Illumina-amplicon-data.pdf) | [DADA2: High-resolution sample inference from Illumina amplicon data](https://doi.org/10.1038/nmeth.3869) | Nature methods, 2016 | original | PDF |
| [Callahan2016wf](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Callahan2016wf_Bioconductor-Workflow-for-Microbiome-Data-Analysis-from-raw-reads-to-c.pdf) | [Bioconductor Workflow for Microbiome Data Analysis: from raw reads to community analyses](https://doi.org/10.12688/f1000research.8986.2) | F1000Research, 2016 | protocol | PDF, CC BY |
| [Callahan2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Callahan2017_Exact-sequence-variants-should-replace-operational-taxonomic-units-in.pdf) | [Exact sequence variants should replace operational taxonomic units in marker-gene data analysis](https://doi.org/10.1038/ismej.2017.119) | The ISME journal, 2017 | guideline | PDF, CC BY |
| [Bolyen2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Bolyen2019_Reproducible-interactive-scalable-and-extensible-microbiome-data-scien_from-PMC-XML.pdf) | [Reproducible, interactive, scalable and extensible microbiome data science using QIIME 2](https://doi.org/10.1038/s41587-019-0209-9) | Nature biotechnology, 2019 | original | text PDF, no figures |
| [Kozich2013](https://doi.org/10.1128/aem.01043-13)\* | [Development of a dual-index sequencing strategy and curation pipeline for analyzing amplicon sequence data on the MiSeq Illumina sequencing platform](https://doi.org/10.1128/aem.01043-13) | Applied and environmental microbiology, 2013 | data | no |
| [Quast2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Quast2013_The-SILVA-ribosomal-RNA-gene-database-project-improved-data-processing.pdf) | [The SILVA ribosomal RNA gene database project: improved data processing and web-based tools](https://doi.org/10.1093/nar/gks1219) | Nucleic acids research, 2013 | resource | PDF, CC BY-NC |
| [Wang2007](https://doi.org/10.1128/aem.00062-07)\* | [Naive Bayesian classifier for rapid assignment of rRNA sequences into the new bacterial taxonomy](https://doi.org/10.1128/aem.00062-07) | Applied and environmental microbiology, 2007 | original | no |
| [McMurdie2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/McMurdie2013_phyloseq-an-R-package-for-reproducible-interactive-analysis-and-graphi.pdf) | [phyloseq: an R package for reproducible interactive analysis and graphics of microbiome census data](https://doi.org/10.1371/journal.pone.0061217) | PloS one, 2013 | original | PDF, CC BY |
| [McMurdie2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/McMurdie2014_Waste-not-want-not-why-rarefying-microbiome-data-is-inadmissible.pdf) | [Waste not, want not: why rarefying microbiome data is inadmissible](https://doi.org/10.1371/journal.pcbi.1003531) | PLoS computational biology, 2014 | statistics | PDF, CC BY |
| [Gloor2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Gloor2017_Microbiome-Datasets-Are-Compositional-And-This-Is-Not-Optional.pdf) | [Microbiome Datasets Are Compositional: And This Is Not Optional](https://doi.org/10.3389/fmicb.2017.02224) | Frontiers in microbiology, 2017 | statistics | PDF, CC BY |
| [Davis2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Davis2018_Simple-statistical-identification-and-removal-of-contaminant-sequences.pdf) | [Simple statistical identification and removal of contaminant sequences in marker-gene and metagenomics data](https://doi.org/10.1186/s40168-018-0605-2) | Microbiome, 2018 | original | PDF, CC BY |
| [Lin2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Lin2020_Analysis-of-compositions-of-microbiomes-with-bias-correction.pdf) | [Analysis of compositions of microbiomes with bias correction](https://doi.org/10.1038/s41467-020-17041-7) | Nature communications, 2020 | original | PDF, CC BY |
| [Nearing2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Nearing2022_Microbiome-differential-abundance-methods-produce-different-results-ac.pdf) | [Microbiome differential abundance methods produce different results across 38 datasets](https://doi.org/10.1038/s41467-022-28034-z) | Nature communications, 2022 | benchmark | PDF, CC BY |
| [Lozupone2005](https://doi.org/10.1128/aem.71.12.8228-8235.2005)\* | [UniFrac: a new phylogenetic method for comparing microbial communities](https://doi.org/10.1128/aem.71.12.8228-8235.2005) | Applied and environmental microbiology, 2005 | original | no |
| [Knight2018](https://doi.org/10.1038/s41579-018-0029-9)\* | [Best practices for analysing microbiomes](https://doi.org/10.1038/s41579-018-0029-9) | Nature reviews. Microbiology, 2018 | guideline | no |
| [Salter2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Salter2014_Reagent-and-laboratory-contamination-can-critically-impact-sequence-ba.pdf) | [Reagent and laboratory contamination can critically impact sequence-based microbiome analyses](https://doi.org/10.1186/s12915-014-0087-z) | BMC biology, 2014 | benchmark | PDF, CC BY |
| [Johnson2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/28_amplicon_microbiome/Johnson2019_Evaluation-of-16S-rRNA-gene-sequencing-for-species-and-strain-level-mi.pdf) | [Evaluation of 16S rRNA gene sequencing for species and strain-level microbiome analysis](https://doi.org/10.1038/s41467-019-13036-1) | Nature communications, 2019 | benchmark | PDF, CC BY |

</details>

### 29 Shotgun metagenomics

**Question.** Who is there and what can they do, from all DNA?

**Biology.** Strains, genes and pathways, host DNA, unknown species, genome bins.

**Mathematics.** Minimizers and lowest common ancestor; Bayesian re-estimation of abundance; tetranucleotide and coverage distance; completeness from marker genes.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Overview | [Quince2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Quince2017_Shotgun-metagenomics-from-sampling-to-analysis.pdf), [Knight2018](https://doi.org/10.1038/s41579-018-0029-9)\*, [Sharpton2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Sharpton2014_An-introduction-to-the-analysis-of-shotgun-metagenomic-data.pdf) |
| Classify reads | [Wood2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Wood2014_Kraken-ultrafast-metagenomic-sequence-classification-using-exact-align.pdf), [Wood2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Wood2019_Improved-metagenomic-analysis-with-Kraken-2.pdf), [Lu2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Lu2017_Bracken-estimating-species-abundance-in-metagenomics-data.pdf), [Lu2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Lu2022_Metagenome-analysis-using-the-Kraken-software-suite_from-PMC-XML.pdf) |
| Marker genes and function | [BlancoMiguez2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/BlancoMiguez2023_Extending-and-improving-metagenomic-taxonomic-profiling-with-uncharact.pdf), [Beghini2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Beghini2021_Integrating-taxonomic-functional-and-strain-level-profiling-of-diverse.pdf) |
| Assemble and bin | [Li2015megahit](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Li2015megahit_MEGAHIT-an-ultra-fast-single-node-solution-for-large-and-complex-metag.pdf), [Kang2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Kang2019_MetaBAT-2-an-adaptive-binning-algorithm-for-robust-and-efficient-genom.pdf) |
| Judge and name bins | [Parks2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Parks2015_CheckM-assessing-the-quality-of-microbial-genomes-recovered-from-isola.pdf), [Chklovski2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Chklovski2023_CheckM2-a-rapid-scalable-and-accurate-tool-for-assessing-microbial-gen.pdf), [Chaumeil2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Chaumeil2020_GTDB-Tk-a-toolkit-to-classify-genomes-with-the-Genome-Taxonomy-Databas.pdf), [Bowers2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Bowers2017_Minimum-information-about-a-single-amplified-genome-MISAG-and-a-metage.pdf) |
| Benchmark and data | [Meyer2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Meyer2022_Critical-Assessment-of-Metagenome-Interpretation-the-second-round-of-c.pdf), [Nicholls2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Nicholls2019_Ultra-deep-long-read-nanopore-sequencing-of-mock-microbial-community-s.pdf) |

**Rules to teach**

- High-quality draft: above 90% complete, below 5% contamination, with 5S, 16S, 23S and at least 18 tRNAs ([Bowers2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Bowers2017_Minimum-information-about-a-single-amplified-genome-MISAG-and-a-metage.pdf), checked)

**Figures to reuse**

- Sharpton2014, Figure 2 (CC BY): Analytical strategies to determine which taxa are present in a metagenome. A metagenome (colored lines, left) ...
- Wood2014, Figure 1 (CC BY): The Kraken sequence classification algorithm. To classify a sequence, each k-mer in the sequence is mapped to ...
- Lu2017, Figure 1 (CC BY): Schematic showing a partial taxonomic tree for the Mycobacteriaceae family.
- Bowers2017, Figure 2 (CC BY): Generation of SAGs and MAGs.Flow diagram outlining the typical pipeline for the production of both SAGs and ...
- Parks2015, Figure 2 (CC BY-NC): CheckM consists of a workflow for precomputing lineage-specific marker genes for each branch within a ...

**Data**

- `metagenomics/Nicholls2019_Zymo-mock_ERR2984773`: Mock community of ten microbes in known amounts, Illumina. Source: ENA ERR2984773 (PRJEB29504). *not fetched*

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `metagenome`, module Dockerfile on top
- [x] Analysis: Zymo mock: a small Kraken 2 collection built in the lesson, compared with the known mixture; Bracken; a species missing from the collection; MEGAHIT, own binning against MetaBAT 2, completeness from marker genes; what a second sample adds (made from the first one).
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 16 papers of module 29</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Quince2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Quince2017_Shotgun-metagenomics-from-sampling-to-analysis.pdf) | [Shotgun metagenomics, from sampling to analysis](https://doi.org/10.1038/nbt.3935) | Nature biotechnology, 2017 | review | PDF |
| [Wood2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Wood2019_Improved-metagenomic-analysis-with-Kraken-2.pdf) | [Improved metagenomic analysis with Kraken 2](https://doi.org/10.1186/s13059-019-1891-0) | Genome biology, 2019 | original | PDF, CC BY |
| [Lu2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Lu2017_Bracken-estimating-species-abundance-in-metagenomics-data.pdf) | [Bracken: estimating species abundance in metagenomics data](https://doi.org/10.7717/peerj-cs.104) | PeerJ. Computer science, 2017 | original | PDF, CC BY |
| [Lu2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Lu2022_Metagenome-analysis-using-the-Kraken-software-suite_from-PMC-XML.pdf) | [Metagenome analysis using the Kraken software suite](https://doi.org/10.1038/s41596-022-00738-y) | Nature protocols, 2022 | protocol | text PDF, no figures |
| [BlancoMiguez2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/BlancoMiguez2023_Extending-and-improving-metagenomic-taxonomic-profiling-with-uncharact.pdf) | [Extending and improving metagenomic taxonomic profiling with uncharacterized species using MetaPhlAn 4](https://doi.org/10.1038/s41587-023-01688-w) | Nature biotechnology, 2023 | original | PDF, CC BY |
| [Beghini2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Beghini2021_Integrating-taxonomic-functional-and-strain-level-profiling-of-diverse.pdf) | [Integrating taxonomic, functional, and strain-level profiling of diverse microbial communities with bioBakery 3](https://doi.org/10.7554/elife.65088) | eLife, 2021 | original | PDF, CC BY |
| [Li2015megahit](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Li2015megahit_MEGAHIT-an-ultra-fast-single-node-solution-for-large-and-complex-metag.pdf) | [MEGAHIT: an ultra-fast single-node solution for large and complex metagenomics assembly via succinct de Bruijn graph](https://doi.org/10.1093/bioinformatics/btv033) | Bioinformatics (Oxford, England), 2015 | original | PDF |
| [Kang2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Kang2019_MetaBAT-2-an-adaptive-binning-algorithm-for-robust-and-efficient-genom.pdf) | [MetaBAT 2: an adaptive binning algorithm for robust and efficient genome reconstruction from metagenome assemblies](https://doi.org/10.7717/peerj.7359) | PeerJ, 2019 | original | PDF, CC0 |
| [Parks2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Parks2015_CheckM-assessing-the-quality-of-microbial-genomes-recovered-from-isola.pdf) | [CheckM: assessing the quality of microbial genomes recovered from isolates, single cells, and metagenomes](https://doi.org/10.1101/gr.186072.114) | Genome research, 2015 | original | PDF, CC BY-NC |
| [Chklovski2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Chklovski2023_CheckM2-a-rapid-scalable-and-accurate-tool-for-assessing-microbial-gen.pdf) | [CheckM2: a rapid, scalable and accurate tool for assessing microbial genome quality using machine learning](https://doi.org/10.1038/s41592-023-01940-w) | Nature methods, 2023 | original | PDF |
| [Chaumeil2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Chaumeil2020_GTDB-Tk-a-toolkit-to-classify-genomes-with-the-Genome-Taxonomy-Databas.pdf) | [GTDB-Tk: a toolkit to classify genomes with the Genome Taxonomy Database](https://doi.org/10.1093/bioinformatics/btz848) | Bioinformatics (Oxford, England), 2019 | original | PDF, CC BY |
| [Bowers2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Bowers2017_Minimum-information-about-a-single-amplified-genome-MISAG-and-a-metage.pdf) | [Minimum information about a single amplified genome (MISAG) and a metagenome-assembled genome (MIMAG) of bacteria and archaea](https://doi.org/10.1038/nbt.3893) | Nature biotechnology, 2017 | guideline | PDF, CC BY |
| [Meyer2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Meyer2022_Critical-Assessment-of-Metagenome-Interpretation-the-second-round-of-c.pdf) | [Critical Assessment of Metagenome Interpretation: the second round of challenges](https://doi.org/10.1038/s41592-022-01431-4) | Nature methods, 2022 | benchmark | PDF, CC BY |
| [Nicholls2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Nicholls2019_Ultra-deep-long-read-nanopore-sequencing-of-mock-microbial-community-s.pdf) | [Ultra-deep, long-read nanopore sequencing of mock microbial community standards](https://doi.org/10.1093/gigascience/giz043) | GigaScience, 2019 | data | PDF, CC BY |
| [Wood2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Wood2014_Kraken-ultrafast-metagenomic-sequence-classification-using-exact-align.pdf) | [Kraken: ultrafast metagenomic sequence classification using exact alignments](https://doi.org/10.1186/gb-2014-15-3-r46) | Genome biology, 2014 | method | PDF, CC BY |
| [Sharpton2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/29_shotgun_metagenomics/Sharpton2014_An-introduction-to-the-analysis-of-shotgun-metagenomic-data.pdf) | [An introduction to the analysis of shotgun metagenomic data](https://doi.org/10.3389/fpls.2014.00209) | Frontiers in plant science, 2014 | review | PDF, CC BY |

Stored with another module: [Knight2018](https://doi.org/10.1038/s41579-018-0029-9)\*

</details>

### 30 Pathogen genomics

**Question.** Which variant is this, who infected whom, will the drug work?

**Biology.** Tiled amplicons, consensus genomes, lineages, within-host variants, resistance genes, recombination.

**Mathematics.** Binomial calling of minor variants; MinHash $\hat j$ and Mash distance $-\frac1k\ln\frac{2j}{1+j}$; molecular clock.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Tiled amplicons and iVar | [Quick2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Quick2017_Multiplex-PCR-method-for-MinION-and-Illumina-sequencing-of-Zika-and-ot.pdf), [Grubaugh2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Grubaugh2019_An-amplicon-based-sequencing-framework-for-accurately-measuring-intrah.pdf) |
| Lineages and clades | [Rambaut2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Rambaut2020_A-dynamic-nomenclature-proposal-for-SARS-CoV-2-lineages-to-assist-geno.pdf), [OToole2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/OToole2021_Assignment-of-epidemiological-lineages-in-an-emerging-pandemic-using-t.pdf), [Aksamentov2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Aksamentov2021_Nextclade-clade-assignment-mutation-calling-and-quality-control-for-vi.pdf) |
| Reference and tracking | [Wu2020sars](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Wu2020sars_A-new-coronavirus-associated-with-human-respiratory-disease-in-China.pdf), [Hadfield2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Hadfield2018_Nextstrain-real-time-tracking-of-pathogen-evolution.pdf) |
| Data with a known answer: synthetic mixtures and patient swabs | [Valesano2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Valesano2021_Temporal-dynamics-of-SARS-CoV-2-mutation-accumulation-within-and-acros.pdf) |
| Bacteria: typing and resistance genes | [Jolley2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Jolley2018_Open-access-bacterial-population-genomics-BIGSdb-software-the-PubMLST.pdf), [Feldgarden2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Feldgarden2021_AMRFinderPlus-and-the-Reference-Gene-Catalog-facilitate-examination-of.pdf), [Lam2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Lam2021_A-genomic-surveillance-framework-and-genotyping-tool-for-Klebsiella-pn.pdf) |
| How well resistance genes predict the laboratory result | [Feldgarden2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Feldgarden2019_Validating-the-AMRFinder-Tool-and-Resistance-Gene-Database-by-Using-An.pdf) |
| Fast distance | [Ondov2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Ondov2016_Mash-fast-genome-and-metagenome-distance-estimation-using-MinHash.pdf) |
| Recombination inside one lineage | [Croucher2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Croucher2015_Rapid-phylogenetic-analysis-of-large-samples-of-recombinant-bacterial.pdf) |

**Rules to teach**

- Minor variants above 3% need at least 1,000 virus copies and 400x depth ([Grubaugh2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Grubaugh2019_An-amplicon-based-sequencing-framework-for-accurately-measuring-intrah.pdf), checked)
- Gene calls and laboratory results agreed in 98.4% of 87,679 tests, PPV 0.955, NPV 0.992; an intermediate result counts as susceptible ([Feldgarden2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Feldgarden2019_Validating-the-AMRFinder-Tool-and-Resistance-Gene-Database-by-Using-An.pdf), checked)
- qnr genes predict resistance badly: PPV 0.3, and 71.4% of the isolates that carry one stayed susceptible to nalidixic acid ([Feldgarden2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Feldgarden2019_Validating-the-AMRFinder-Tool-and-Resistance-Gene-Database-by-Using-An.pdf), checked)
- The intrinsic oqxAB, fosA and ampH of this species are not reported, because they are not linked to resistance in the patient; the intrinsic SHV is reported, because it makes the species resistant to the penicillins ([Lam2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Lam2021_A-genomic-surveillance-framework-and-genotyping-tool-for-Klebsiella-pn.pdf), checked)

**Figures to reuse**

- Grubaugh2019, Figure 6 (CC BY): Experimental and computational workflow for measuring intrahost virus diversity using PrimalSeq
- OToole2021, Figure 2 (CC BY): Workflow describing the process of Pango lineage designation and assignment of lineages to SARS-CoV-2 genome ...
- Valesano2021, Figure 2 (CC BY): Assessing accuracy of intrahost variant detection by sequencing defined viral mixtures.(A) Schematic of the ...
- Jolley2018, Figure 4 (CC BY): Analysis pipeline for short read data.PubMLST and BIGSdb, its underlying genomics platform, links provenance ...
- Feldgarden2021, Figure 1 (CC BY): Overview of AMRFinderPlus gene identification method using protein and nucleotide sequences. When ...
- Lam2021, Figure 3 (CC BY): Distribution of meropenem MIC, stratified by Kleborate-detected carbapenemase genes and OmpK35/36 porin ...
- Ondov2016, Figure 1 (CC BY): Overview of the MinHash bottom sketch strategy for estimating the Jaccard index. First, the sequences of two ...

**Data**

- `pathogen/SARS-CoV-2_reference_NC_045512.2`: Reference genome Wuhan-Hu-1. Source: RefSeq NC_045512.2. *not fetched*
- `pathogen/ARTIC-nCoV-2019-V3_primer-scheme`: Primer places and reference of the ARTIC V3 tiled scheme. Source: artic-network/primer-schemes, nCoV-2019 V3. *not fetched*
- `pathogen/Valesano2021_SARS-CoV-2-ARTIC_PRJNA682212`: ARTIC V3 reads: two synthetic controls, two patient swabs, and 32 mixtures of two known RNAs. Source: SRA PRJNA682212. *not fetched*
- `pathogen/MRSN-Klebsiella_PRJNA717739`: 99 complete Klebsiella pneumoniae genomes with their laboratory susceptibility results. Source: NCBI PRJNA717739 (RefSeq assemblies and BioSample antibiograms). *not fetched*
- `pathogen/AMRFinderPlus_database`: The curated catalogue and models that AMRFinderPlus searches. Source: NCBI Bacterial Antimicrobial Resistance Reference Gene Database. *on disk (256.4 MB)*

**Notes**

- Module 39 covers viruses that nobody has named yet, found in metagenomes.
- Lesson 30c uses the MRSN diversity panel, in which almost every isolate has its own sequence type. Recombination needs a set of close relatives, so lesson 30d needs other data, for example the PMEN1 pneumococci of Croucher 2015.

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `pathogen`, module Dockerfile on top
- [x] Analysis: Four runs of Valesano 2021 (ARTIC V3, two synthetic controls and two swabs): scheme, trimming, depth, consensus, lineage, compared with the published genomes. Then the 32 synthetic mixtures for minor variants. Then 99 complete Klebsiella genomes with published antibiograms (PRJNA717739): sequence types, resistance genes, three prediction rules against 2,967 MIC results, and Mash distances.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 14 papers of module 30</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Quick2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Quick2017_Multiplex-PCR-method-for-MinION-and-Illumina-sequencing-of-Zika-and-ot.pdf) | [Multiplex PCR method for MinION and Illumina sequencing of Zika and other virus genomes directly from clinical samples](https://doi.org/10.1038/nprot.2017.066) | Nature protocols, 2017 | protocol | PDF |
| [Grubaugh2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Grubaugh2019_An-amplicon-based-sequencing-framework-for-accurately-measuring-intrah.pdf) | [An amplicon-based sequencing framework for accurately measuring intrahost virus diversity using PrimalSeq and iVar](https://doi.org/10.1186/s13059-018-1618-7) | Genome biology, 2019 | original | PDF, CC BY |
| [OToole2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/OToole2021_Assignment-of-epidemiological-lineages-in-an-emerging-pandemic-using-t.pdf) | [Assignment of epidemiological lineages in an emerging pandemic using the pangolin tool](https://doi.org/10.1093/ve/veab064) | Virus evolution, 2021 | original | PDF, CC BY |
| [Aksamentov2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Aksamentov2021_Nextclade-clade-assignment-mutation-calling-and-quality-control-for-vi.pdf) | [Nextclade: clade assignment, mutation calling and quality control for viral genomes](https://doi.org/10.21105/joss.03773) | Journal of Open Source Software, 2021 | original | PDF |
| [Rambaut2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Rambaut2020_A-dynamic-nomenclature-proposal-for-SARS-CoV-2-lineages-to-assist-geno.pdf) | [A dynamic nomenclature proposal for SARS-CoV-2 lineages to assist genomic epidemiology](https://doi.org/10.1038/s41564-020-0770-5) | Nature microbiology, 2020 | guideline | PDF |
| [Hadfield2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Hadfield2018_Nextstrain-real-time-tracking-of-pathogen-evolution.pdf) | [Nextstrain: real-time tracking of pathogen evolution](https://doi.org/10.1093/bioinformatics/bty407) | Bioinformatics (Oxford, England), 2018 | original | PDF, CC BY-NC |
| [Wu2020sars](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Wu2020sars_A-new-coronavirus-associated-with-human-respiratory-disease-in-China.pdf) | [A new coronavirus associated with human respiratory disease in China](https://doi.org/10.1038/s41586-020-2008-3) | Nature, 2020 | resource | PDF, CC BY |
| [Feldgarden2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Feldgarden2021_AMRFinderPlus-and-the-Reference-Gene-Catalog-facilitate-examination-of.pdf) | [AMRFinderPlus and the Reference Gene Catalog facilitate examination of the genomic links among antimicrobial resistance, stress response, and virulence](https://doi.org/10.1038/s41598-021-91456-0) | Scientific reports, 2021 | resource | PDF, CC BY |
| [Jolley2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Jolley2018_Open-access-bacterial-population-genomics-BIGSdb-software-the-PubMLST.pdf) | [Open-access bacterial population genomics: BIGSdb software, the PubMLST.org website and their applications](https://doi.org/10.12688/wellcomeopenres.14826.1) | Wellcome open research, 2018 | resource | PDF, CC BY |
| [Ondov2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Ondov2016_Mash-fast-genome-and-metagenome-distance-estimation-using-MinHash.pdf) | [Mash: fast genome and metagenome distance estimation using MinHash](https://doi.org/10.1186/s13059-016-0997-x) | Genome biology, 2016 | original | PDF, CC BY |
| [Croucher2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Croucher2015_Rapid-phylogenetic-analysis-of-large-samples-of-recombinant-bacterial.pdf) | [Rapid phylogenetic analysis of large samples of recombinant bacterial whole genome sequences using Gubbins](https://doi.org/10.1093/nar/gku1196) | Nucleic acids research, 2015 | original | PDF, CC BY |
| [Valesano2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Valesano2021_Temporal-dynamics-of-SARS-CoV-2-mutation-accumulation-within-and-acros.pdf) | [Temporal dynamics of SARS-CoV-2 mutation accumulation within and across infected hosts](https://doi.org/10.1371/journal.ppat.1009499) | PLoS pathogens, 2021 | data | PDF, CC BY |
| [Feldgarden2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Feldgarden2019_Validating-the-AMRFinder-Tool-and-Resistance-Gene-Database-by-Using-An.pdf) | [Validating the AMRFinder Tool and Resistance Gene Database by Using Antimicrobial Resistance Genotype-Phenotype Correlations in a Collection of Isolates](https://doi.org/10.1128/aac.00483-19) | Antimicrobial agents and chemotherapy, 2019 | benchmark | PDF |
| [Lam2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/30_pathogen_genomics/Lam2021_A-genomic-surveillance-framework-and-genotyping-tool-for-Klebsiella-pn.pdf) | [A genomic surveillance framework and genotyping tool for Klebsiella pneumoniae and its related species complex](https://doi.org/10.1038/s41467-021-24448-3) | Nature communications, 2021 | resource | PDF, CC BY |

</details>

### 31 Proteomics

**Question.** Which proteins are present, and which change?

**Biology.** Digestion, peptides, fragment ions, isotopes, DDA and DIA, shared peptides, ubiquitin and other modifications.

**Mathematics.** $m/z$; target-decoy FDR; semi-supervised rescoring; MaxLFQ as least squares on ratios; missing-at-random against censored values; robust ridge regression.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Overview | [Aebersold2016](https://doi.org/10.1038/nature19949)\*, [Dupree2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Dupree2020_A-Critical-Review-of-Bottom-Up-Proteomics-The-Good-the-Bad-and-the-Fut.pdf), [Jiang2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Jiang2024_Comprehensive-Overview-of-Bottom-Up-Proteomics-Using-Mass-Spectrometry.pdf) |
| Search | [Cox2008](https://doi.org/10.1038/nbt.1511)\*, [Kong2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Kong2017_MSFragger-ultrafast-and-comprehensive-peptide-identification-in-mass-s.pdf), [Lazear2023](https://doi.org/10.1021/acs.jproteome.3c00486)\* |
| FDR | [Elias2007](https://doi.org/10.1038/nmeth1019)\*, [Kall2007](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Kall2007_Semi-supervised-learning-for-peptide-identification-from-shotgun-prote.pdf) |
| Quantify | [Cox2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Cox2014_Accurate-proteome-wide-label-free-quantification-by-delayed-normalizat.pdf), [Ting2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Ting2011_MS3-eliminates-ratio-distortion-in-isobaric-multiplexed-quantitative-p.pdf) |
| DIA | [Gillet2012](https://doi.org/10.1074/mcp.o111.016717)\*, [Ludwig2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Ludwig2018_Data-independent-acquisition-based-SWATH-MS-for-quantitative-proteomic.pdf), [Demichev2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Demichev2020_DIA-NN-neural-networks-and-interference-correction-enable-deep-proteom.pdf), [Staes2024](https://doi.org/10.1021/acs.jproteome.4c00048)\* |
| Statistics | [Choi2014](https://doi.org/10.1093/bioinformatics/btu305)\*, [Goeminne2016](https://doi.org/10.1074/mcp.m115.055897)\*, [Sticker2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Sticker2020_Robust-Summarization-and-Inference-in-Proteome-wide-Label-free-Quantif.pdf), [Lazar2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Lazar2016_Accounting-for-the-Multiple-Natures-of-Missing-Values-in-Label-Free-Qu.pdf) |
| Protocol and repository | [Zhang2018](https://doi.org/10.1038/nprot.2017.147)\*, [PerezRiverol2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/PerezRiverol2022_The-PRIDE-database-resources-in-2022-a-hub-for-mass-spectrometry-based.pdf) |
| Data for the search | [Gatto2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Gatto2014_Using-R-and-Bioconductor-for-proteomics-data-analysis.pdf) |

**Rules to teach**

- Values near the detection limit are missing not at random; choose the imputation for that mechanism ([Lazar2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Lazar2016_Accounting-for-the-Multiple-Natures-of-Missing-Values-in-Label-Free-Qu.pdf), checked)

**Figures to reuse**

- Dupree2020, Figure 1 (CC BY): Workflow in a bottom-up proteomics experiment.
- Dupree2020, Figure 2 (CC BY): Correspondence between the peptide’s amino acid sequence and the fragment ion peaks that are produced in ...
- Ludwig2018, Figure 1 (CC BY): Principle of sequentially windowed data‐independent acquisition in SWATH‐MS (A) SWATH‐MS measurements are ...
- Ludwig2018, Figure 6 (CC BY): Principle of peptide‐centric scoring of SWATH‐MS data(A) Peptide‐centric scoring begins with a set of peptide ...

**Data**

- `proteomics/Goeminne2016_CPTAC-study6_msqrob2data`: 48 human proteins (UPS1) spiked into yeast in five known amounts, 45 runs in three labs, peptide table of MaxQuant. Source: github statOmics/msqrob2data 6338dcf. *not fetched*
- `proteomics/Gatto2014_TMT-spikes_PXD000001`: Erwinia carotovora with six TMT labels and four spiked proteins in planted ratios, one run of 60 minutes. Source: PRIDE PXD000001. *not fetched*
- `proteomics/Staes2024_DIA-spikein_msqrob2data`: UPS2 in yeast in the amounts 2, 4 and 8, nine DIA runs, reports of DIA-NN 2.2.0 and Spectronaut. Source: github statOmics/msqrob2data 6338dcf. *not fetched*

**To do**

- [ ] Fetch by hand: Cox2008, Elias2007, Lazear2023, Choi2014, Goeminne2016, Zhang2018, Aebersold2016, Gillet2012, Staes2024
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Done in three lessons in R. (a) From spectra to peptides: one run with TMT labels and spiked proteins with planted ratios (PXD000001); masses, digestion and a small search engine by hand, the full search with Sage 0.14.7, a correction of the masses (they jump three times in this run), FDR with decoys tested with trap proteins, the idea of Percolator, reporter ions against the planted ratios and why the ratios shrink. (b) From peptides to proteins that change: CPTAC study 6 with 48 human proteins in five known amounts; missing values, normalisation, five ways to join peptides (MaxLFQ by hand), t test, limma, msqrob2, filling of missing values. (c) DIA: unmixing by hand, then the reports of DIA-NN and Spectronaut for a benchmark with planted changes: limits for one run and for all runs, filled values, and how far two programs agree. One more figure comes from the PDF of the preprint of Sticker2020 (supplementary figure 1, CC BY-NC).
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 21 papers of module 31</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Cox2008](https://doi.org/10.1038/nbt.1511)\* | [MaxQuant enables high peptide identification rates, individualized p.p.b.-range mass accuracies and proteome-wide protein quantification](https://doi.org/10.1038/nbt.1511) | Nature biotechnology, 2008 | original | no |
| [Cox2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Cox2014_Accurate-proteome-wide-label-free-quantification-by-delayed-normalizat.pdf) | [Accurate proteome-wide label-free quantification by delayed normalization and maximal peptide ratio extraction, termed MaxLFQ](https://doi.org/10.1074/mcp.m113.031591) | Molecular & cellular proteomics : MCP, 2014 | original | PDF |
| [Elias2007](https://doi.org/10.1038/nmeth1019)\* | [Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry](https://doi.org/10.1038/nmeth1019) | Nature methods, 2007 | statistics | no |
| [Kall2007](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Kall2007_Semi-supervised-learning-for-peptide-identification-from-shotgun-prote.pdf) | [Semi-supervised learning for peptide identification from shotgun proteomics datasets](https://doi.org/10.1038/nmeth1113) | Nature methods, 2007 | original | PDF |
| [Demichev2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Demichev2020_DIA-NN-neural-networks-and-interference-correction-enable-deep-proteom.pdf) | [DIA-NN: neural networks and interference correction enable deep proteome coverage in high throughput](https://doi.org/10.1038/s41592-019-0638-x) | Nature methods, 2020 | original | PDF |
| [Kong2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Kong2017_MSFragger-ultrafast-and-comprehensive-peptide-identification-in-mass-s.pdf) | [MSFragger: ultrafast and comprehensive peptide identification in mass spectrometry-based proteomics](https://doi.org/10.1038/nmeth.4256) | Nature methods, 2017 | original | PDF |
| [Lazear2023](https://doi.org/10.1021/acs.jproteome.3c00486)\* | [Sage: An Open-Source Tool for Fast Proteomics Searching and Quantification at Scale](https://doi.org/10.1021/acs.jproteome.3c00486) | Journal of proteome research, 2023 | original | no |
| [Choi2014](https://doi.org/10.1093/bioinformatics/btu305)\* | [MSstats: an R package for statistical analysis of quantitative mass spectrometry-based proteomic experiments](https://doi.org/10.1093/bioinformatics/btu305) | Bioinformatics (Oxford, England), 2014 | original | no |
| [Goeminne2016](https://doi.org/10.1074/mcp.m115.055897)\* | [Peptide-level Robust Ridge Regression Improves Estimation, Sensitivity, and Specificity in Data-dependent Quantitative Label-free Shotgun Proteomics](https://doi.org/10.1074/mcp.m115.055897) | Molecular & cellular proteomics : MCP, 2016 | statistics | no |
| [Zhang2018](https://doi.org/10.1038/nprot.2017.147)\* | [Proteome-wide identification of ubiquitin interactions using UbIA-MS](https://doi.org/10.1038/nprot.2017.147) | Nature protocols, 2018 | protocol | no |
| [Lazar2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Lazar2016_Accounting-for-the-Multiple-Natures-of-Missing-Values-in-Label-Free-Qu.pdf) | [Accounting for the Multiple Natures of Missing Values in Label-Free Quantitative Proteomics Data Sets to Compare Imputation Strategies](https://doi.org/10.1021/acs.jproteome.5b00981) | Journal of proteome research, 2016 | statistics | PDF |
| [Aebersold2016](https://doi.org/10.1038/nature19949)\* | [Mass-spectrometric exploration of proteome structure and function](https://doi.org/10.1038/nature19949) | Nature, 2016 | review | no |
| [Gillet2012](https://doi.org/10.1074/mcp.o111.016717)\* | [Targeted data extraction of the MS/MS spectra generated by data-independent acquisition: a new concept for consistent and accurate proteome analysis](https://doi.org/10.1074/mcp.o111.016717) | Molecular & cellular proteomics : MCP, 2012 | original | no |
| [PerezRiverol2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/PerezRiverol2022_The-PRIDE-database-resources-in-2022-a-hub-for-mass-spectrometry-based.pdf) | [The PRIDE database resources in 2022: a hub for mass spectrometry-based proteomics evidences](https://doi.org/10.1093/nar/gkab1038) | Nucleic acids research, 2022 | resource | PDF, CC BY |
| [Ludwig2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Ludwig2018_Data-independent-acquisition-based-SWATH-MS-for-quantitative-proteomic.pdf) | [Data-independent acquisition-based SWATH-MS for quantitative proteomics: a tutorial](https://doi.org/10.15252/msb.20178126) | Molecular systems biology, 2018 | review | PDF, CC BY |
| [Gatto2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Gatto2014_Using-R-and-Bioconductor-for-proteomics-data-analysis.pdf) | [Using R and Bioconductor for proteomics data analysis](https://doi.org/10.1016/j.bbapap.2013.04.032) | Biochimica et biophysica acta, 2014 | data | PDF |
| [Dupree2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Dupree2020_A-Critical-Review-of-Bottom-Up-Proteomics-The-Good-the-Bad-and-the-Fut.pdf) | [A Critical Review of Bottom-Up Proteomics: The Good, the Bad, and the Future of this Field](https://doi.org/10.3390/proteomes8030014) | Proteomes, 2020 | review | PDF, CC BY |
| [Ting2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Ting2011_MS3-eliminates-ratio-distortion-in-isobaric-multiplexed-quantitative-p.pdf) | [MS3 eliminates ratio distortion in isobaric multiplexed quantitative proteomics](https://doi.org/10.1038/nmeth.1714) | Nature methods, 2011 | original | PDF |
| [Staes2024](https://doi.org/10.1021/acs.jproteome.4c00048)\* | [Benefit of In Silico Predicted Spectral Libraries in Data-Independent Acquisition Data Analysis Workflows](https://doi.org/10.1021/acs.jproteome.4c00048) | Journal of proteome research, 2024 | data | no |
| [Jiang2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Jiang2024_Comprehensive-Overview-of-Bottom-Up-Proteomics-Using-Mass-Spectrometry.pdf) | [Comprehensive Overview of Bottom-Up Proteomics Using Mass Spectrometry](https://doi.org/10.1021/acsmeasuresciau.3c00068) | ACS measurement science au, 2024 | review | PDF |
| [Sticker2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/31_proteomics/Sticker2020_Robust-Summarization-and-Inference-in-Proteome-wide-Label-free-Quantif.pdf) | [Robust Summarization and Inference in Proteome-wide Label-free Quantification](https://doi.org/10.1074/mcp.ra119.001624) | Molecular & cellular proteomics : MCP, 2020 | statistics | PDF |

</details>

### 32 Metabolomics

**Question.** Which small molecules differ, and do we know what they are?

**Biology.** Polarity, adducts, isotopes, retention time, pooled quality controls.

**Mathematics.** Continuous wavelet peak detection; retention-time alignment; probabilistic quotient normalisation; ppm error; cosine similarity of spectra.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Protocol and quality control | [Dunn2011](https://doi.org/10.1038/nprot.2011.335)\*, [Broadhurst2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Broadhurst2018_Guidelines-and-considerations-for-the-use-of-system-suitability-and-qu.pdf) |
| Features | [Smith2006](https://doi.org/10.1021/ac051437y)\*, [Tautenhahn2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Tautenhahn2008_Highly-sensitive-feature-detection-for-high-resolution-LC-MS.pdf), [Schmid2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Schmid2023_Integrative-analysis-of-multimodal-mass-spectrometry-data-in-MZmine-3_from-PMC-XML.pdf) |
| Normalise | [Dieterle2006](https://doi.org/10.1021/ac051632c)\* |
| Identify | [Schymanski2014](https://doi.org/10.1021/es5002105)\*, [Sumner2007](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Sumner2007_Proposed-minimum-reporting-standards-for-chemical-analysis-Chemical-An.pdf), [Duhrkop2019](https://doi.org/10.1038/s41592-019-0344-8)\* |
| Networks and libraries | [Wang2016gnps](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Wang2016gnps_Sharing-and-community-curation-of-mass-spectrometry-data-with-Global-N.pdf), [Nothias2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Nothias2020_Feature-based-molecular-networking-in-the-GNPS-analysis-environment.pdf) |
| Example data | [Saghatelian2004](https://doi.org/10.1021/bi0480335)\* |
| Biology | [Ramer2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Ramer2019_Modulation-of-the-Endocannabinoid-System-as-a-Potential-Anticancer-Str.pdf), [Rankin2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Rankin2020_The-Basal-Pharmacology-of-Palmitoylethanolamide.pdf) |
| Identification in practice | [Blazenovic2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Blazenovic2018_Software-Tools-and-Approaches-for-Compound-Identification-of-LC-MS-MS.pdf) |

**Rules to teach**

- A fixed model peak width misses peaks of other widths, which is why the wavelet runs many widths at once ([Tautenhahn2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Tautenhahn2008_Highly-sensitive-feature-detection-for-high-resolution-LC-MS.pdf), checked)
- Keep a feature only if it is detected in over 70 per cent of samples, its spread in the pooled quality controls is under 20 to 30 per cent, and its dispersion ratio is under 50 per cent ([Broadhurst2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Broadhurst2018_Guidelines-and-considerations-for-the-use-of-system-suitability-and-qu.pdf), checked)

**Figures to reuse**

- Tautenhahn2008, Figure 2 (CC BY): Region Of Interest (ROI) detection. Raw data in the chromatographic and m/z region around the [M + H]+ mass ...
- Tautenhahn2008, Figure 5 (CC BY): Mexican Hat Wavelet. Mexican hat wavelet at different scales.
- Tautenhahn2008, Figure 6 (CC BY): centWave results for example region 1. centWave results for example region 1. The lower part shows the same ...
- Broadhurst2018, Figure 2 (CC BY): Visualisation of how a pooled QC sample is prepared from aliquots of the study biological samples from which ...
- Broadhurst2018, Figure 3 (CC BY): A typical PCA scores plot for a data set deemed of high quality, as the QC data points cluster tightly in ...
- Broadhurst2018, Figure 4 (CC BY): For a given metabolite peak, the measured response can be plotted against injection order (excluding ...
- Broadhurst2018, Figure 6 (CC BY): A typical analysis order applied for an untargeted metabolomics assay is composed of system suitability ...
- Ramer2019, Figure 1 (CC BY): Signaling and degradation of endocannabinoid compounds within the extended endocannabinoid system. CB1 and ...
- Rankin2020, Figure 5 (CC BY): The canonical pathway for the synthesis of PEA via N-acyltransferases (NATs) and ...
- Blazenovic2018, Figure 2 (CC BY): In silico fragmentation tools such as MS-Finder, CFM-ID, CSI:FingerID and Metfrag utilized known compounds ...

**Data**

- `metabolomics/Saghatelian2004_faahKO_bioconductor`: LC-MS of spinal cord, FAAH knock-out and wild-type mice. Source: Bioconductor faahKO. *not fetched*

**Notes**

- The faahKO package ships the study description in ISA-Tab form, with the column, the gradient, the mass range and the manual analysis of 2004.
- The files are MS1 only and the m/z sits on a grid of 0.1, so nothing in this module can be identified above a mass match.
- No download: the 44.5 MB of CDF files come with the Bioconductor data package, so there is nothing to clear afterwards.

**To do**

- [ ] Fetch by hand: Smith2006, Schymanski2014, Dunn2011, Duhrkop2019, Dieterle2006, Saghatelian2004
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Three lessons on faahKO with xcms. (a) raw files to a table of features: centWave, a parameter sweep, the peak list that ships with the package, alignment, correspondence, gap filling. (b) quality control and normalisation: holes, drift along the run, spread inside a group, total area against median against probabilistic quotient, a dilution we apply ourselves and a change we apply ourselves. (c) which features differ and what they could be: 25 at a 5 per cent false discovery rate, carbon 13 partners, mass matching, how many formulas fit, shuffled labels.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 15 papers of module 32</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Smith2006](https://doi.org/10.1021/ac051437y)\* | [XCMS: processing mass spectrometry data for metabolite profiling using nonlinear peak alignment, matching, and identification](https://doi.org/10.1021/ac051437y) | Analytical chemistry, 2006 | original | no |
| [Tautenhahn2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Tautenhahn2008_Highly-sensitive-feature-detection-for-high-resolution-LC-MS.pdf) | [Highly sensitive feature detection for high resolution LC/MS](https://doi.org/10.1186/1471-2105-9-504) | BMC bioinformatics, 2008 | original | PDF, CC BY |
| [Sumner2007](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Sumner2007_Proposed-minimum-reporting-standards-for-chemical-analysis-Chemical-An.pdf) | [Proposed minimum reporting standards for chemical analysis Chemical Analysis Working Group (CAWG) Metabolomics Standards Initiative (MSI)](https://doi.org/10.1007/s11306-007-0082-2) | Metabolomics : Official journal of the Metabolomic Society, 2007 | guideline | PDF |
| [Schymanski2014](https://doi.org/10.1021/es5002105)\* | [Identifying small molecules via high resolution mass spectrometry: communicating confidence](https://doi.org/10.1021/es5002105) | Environmental science & technology, 2014 | guideline | no |
| [Wang2016gnps](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Wang2016gnps_Sharing-and-community-curation-of-mass-spectrometry-data-with-Global-N.pdf) | [Sharing and community curation of mass spectrometry data with Global Natural Products Social Molecular Networking](https://doi.org/10.1038/nbt.3597) | Nature biotechnology, 2016 | resource | PDF |
| [Nothias2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Nothias2020_Feature-based-molecular-networking-in-the-GNPS-analysis-environment.pdf) | [Feature-based molecular networking in the GNPS analysis environment](https://doi.org/10.1038/s41592-020-0933-6) | Nature methods, 2020 | original | PDF |
| [Schmid2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Schmid2023_Integrative-analysis-of-multimodal-mass-spectrometry-data-in-MZmine-3_from-PMC-XML.pdf) | [Integrative analysis of multimodal mass spectrometry data in MZmine 3](https://doi.org/10.1038/s41587-023-01690-2) | Nature biotechnology, 2023 | original | text PDF, no figures |
| [Dunn2011](https://doi.org/10.1038/nprot.2011.335)\* | [Procedures for large-scale metabolic profiling of serum and plasma using gas chromatography and liquid chromatography coupled to mass spectrometry](https://doi.org/10.1038/nprot.2011.335) | Nature protocols, 2011 | protocol | no |
| [Duhrkop2019](https://doi.org/10.1038/s41592-019-0344-8)\* | [SIRIUS 4: a rapid tool for turning tandem mass spectra into metabolite structure information](https://doi.org/10.1038/s41592-019-0344-8) | Nature methods, 2019 | original | no |
| [Broadhurst2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Broadhurst2018_Guidelines-and-considerations-for-the-use-of-system-suitability-and-qu.pdf) | [Guidelines and considerations for the use of system suitability and quality control samples in mass spectrometry assays applied in untargeted clinical metabolomic studies](https://doi.org/10.1007/s11306-018-1367-3) | Metabolomics : Official journal of the Metabolomic Society, 2018 | guideline | PDF, CC BY |
| [Dieterle2006](https://doi.org/10.1021/ac051632c)\* | [Probabilistic quotient normalization as robust method to account for dilution of complex biological mixtures. Application in 1H NMR metabonomics](https://doi.org/10.1021/ac051632c) | Analytical chemistry, 2006 | statistics | no |
| [Saghatelian2004](https://doi.org/10.1021/bi0480335)\* | [Assignment of endogenous substrates to enzymes by global metabolite profiling](https://doi.org/10.1021/bi0480335) | Biochemistry, 2004 | data | no |
| [Ramer2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Ramer2019_Modulation-of-the-Endocannabinoid-System-as-a-Potential-Anticancer-Str.pdf) | [Modulation of the Endocannabinoid System as a Potential Anticancer Strategy](https://doi.org/10.3389/fphar.2019.00430) | Frontiers in pharmacology, 2019 | background | PDF, CC BY |
| [Blazenovic2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Blazenovic2018_Software-Tools-and-Approaches-for-Compound-Identification-of-LC-MS-MS.pdf) | [Software Tools and Approaches for Compound Identification of LC-MS/MS Data in Metabolomics](https://doi.org/10.3390/metabo8020031) | Metabolites, 2018 | review | PDF, CC BY |
| [Rankin2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/32_metabolomics/Rankin2020_The-Basal-Pharmacology-of-Palmitoylethanolamide.pdf) | [The Basal Pharmacology of Palmitoylethanolamide](https://doi.org/10.3390/ijms21217942) | International journal of molecular sciences, 2020 | background | PDF, CC BY |

</details>

### 33 Cytometry

**Question.** Which cell populations change, measured cell by cell?

**Biology.** Fluorescence and metal tags, spillover, autofluorescence, gating.

**Mathematics.** $\mathrm{arcsinh}(x/c)$; compensation as a linear system; self-organising maps; GLMM for abundance; limma on medians.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Reporting standard | [Lee2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Lee2008_MIFlowCyt-the-minimum-information-about-a-Flow-Cytometry-Experiment_from-PMC-XML.pdf) |
| Guidelines | [Cossarizza2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Cossarizza2021_Guidelines-for-the-use-of-flow-cytometry-and-cell-sorting-in-immunolog.pdf), [denBraanker2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/denBraanker2021_How-to-Prepare-Spectral-Flow-Cytometry-Datasets-for-High-Dimensional-D.pdf) |
| Spectral cytometry and panels | [Nolan2022](https://doi.org/10.1002/cyto.a.24566)\*, [Robinson2019](https://doi.org/10.1002/cyto.a.23779)\*, [FerrerFont2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/FerrerFont2020_Panel-Design-and-Optimization-for-High-Dimensional-Immunophenotyping-A.pdf), [Park2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Park2020_OMIP-069-Forty-Color-Full-Spectrum-Flow-Cytometry-Panel-for-Deep-Immun.pdf), [Kare2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Kare2023_OMIP-095-40-Color-spectral-flow-cytometry-delineates-all-major-leukocy_from-PMC-XML.pdf) |
| Spillover and unmixing | [Roca2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Roca2021_AutoSpill-is-a-principled-framework-that-simplifies-the-analysis-of-mu.pdf) |
| Mass cytometry | [Bendall2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Bendall2011_Single-cell-mass-cytometry-of-differential-immune-and-drug-responses-a_from-PMC-XML.pdf), [Maecker2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Maecker2015_Immune-monitoring-technology-primer-flow-and-mass-cytometry.pdf), [ZhangT2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/ZhangT2020_Progress-and-applications-of-mass-cytometry-in-sketching-immune-landsc.pdf), [Crowell2020catalyst](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Crowell2020catalyst_An-R-based-reproducible-and-user-friendly-preprocessing-pipeline-for-C.pdf) |
| Clustering | [VanGassen2015](https://doi.org/10.1002/cyto.a.22625)\*, [Quintelier2021](https://doi.org/10.1038/s41596-021-00550-0)\*, [Weber2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Weber2016_Comparison-of-clustering-methods-for-high-dimensional-single-cell-flow.pdf), [Liu2019cytof](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Liu2019cytof_A-comparison-framework-and-guideline-of-clustering-methods-for-mass-cy.pdf), [Couckuyt2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Couckuyt2024_Efficient-cytometry-analysis-with-FlowSOM-in-Python-boosts-interoperab.pdf) |
| Differential analysis | [Nowicka2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Nowicka2017_CyTOF-workflow-differential-discovery-in-high-throughput-high-dimensio.pdf), [Weber2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Weber2019_diffcyt-Differential-discovery-in-high-dimensional-cytometry-via-high.pdf) |
| Batches | [VanGassen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/VanGassen2020_CytoNorm-A-Normalization-Algorithm-for-Cytometry-Data.pdf) |
| Biology | [Bao2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Bao2019_The-genetics-of-human-hematopoiesis-and-its-disruption-in-disease.pdf), [ProfitosPeleja2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/ProfitosPeleja2022_Regulation-of-B-Cell-Receptor-Signaling-and-Its-Therapeutic-Relevance.pdf) |
| Example data | [White2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/White2021_FlowKit-A-Python-Toolkit-for-Integrated-Manual-and-Automated-Cytometry.pdf), [Levine2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Levine2015_Data-Driven-Phenotypic-Dissection-of-AML-Reveals-Progenitor-like-Cells_from-PMC-XML.pdf), [Bodenmiller2012](https://doi.org/10.1038/nbt.2317)\* |

**Rules to teach**

- FlowSOM is among the best methods and by far the fastest ([Weber2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Weber2016_Comparison-of-clustering-methods-for-high-dimensional-single-cell-flow.pdf), checked)
- Cluster with FlowSOM; merging clusters by hand is optional but must be reproducible ([Nowicka2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Nowicka2017_CyTOF-workflow-differential-discovery-in-high-throughput-high-dimensio.pdf), checked)

**Figures to reuse**

- Maecker2015, Figure 1 (CC BY): a Example of emission spectra of several dyes used in fluorescence flow cytometry, showing the degree of ...
- Cossarizza2021, Figure 7 (CC BY): Gating strategy to study human CD4+ and CD8+ T cells in the peripheral blood. Lymphocytes are identified ...
- Roca2021, Figure 2 (CC BY): Robust linear regression effectively estimates spillover coefficients.Each row a–d, e–h, i–l, m–p shows a ...
- Cossarizza2021, Figure 4 (CC BY): Spreading error and fluorochrome brightness in panel design and common compensation artifacts in quality ...
- denBraanker2021, Figure 3 (CC BY): Finding the right cofactor for arcsinh transformation. (A) Representative CD4 pseudocolor plot. (B) ...
- White2021, Figure 1 (CC BY): Basic elements provided by FlowKit for generating reports and downstream analysis. Clockwise from top left – ...
- Bao2019, Figure 1 (CC BY): Overview of hematopoiesis(A) Schematic of the human hematopoietic hierarchy. Dashed lines indicate recently ...
- ZhangT2020, Figure 1 (CC BY): Overview of CyTOF analysis
- Couckuyt2024, Figure 1 (CC BY): Overview of FlowSOM functionalities in Python. (A) A star plot of a FlowSOM object made in matplotlib. Each ...
- ProfitosPeleja2022, Figure 1 (CC BY): Regulation of BCR signaling and the therapeutic inhibition of BTK and PI3K in DLBCL and MCL. (Left panel) ...
- Weber2019, Figure 1 (CC BY): Schematic overview of diffcyt methodology. The diffcyt framework applies high-resolution clustering and ...
- Nowicka2017, Figure 3 (CC BY): MDS plot for the unstimulated (Ref) and stimulated with BCR/FcR-XL (BCRXL) samples obtained for each of the 8 ...
- Nowicka2017, Figure 24 (CC BY): DS test results and normalized expression of signaling markers in PBMC populations in BCR/FcR- XL stimulated ...

**Data**

- `cytometry_links/Bodenmiller2012_BCR-XL_HDCytoData`: CyTOF of blood of eight people, with and without BCR/FcR-XL stimulation. Source: ExperimentHub EH2254 (HDCytoData). *not fetched*
- `cytometry/conventional_flow/Hammill2020_CytoExploreRData-compensation_github`: Control tubes with one dye each. Source: CytoExploreRData 1.0.3. *on disk (16.8 MB)*
- `cytometry/conventional_flow/White2021_FlowKit-8-colour-ICS_github`: Three wells of an intracellular cytokine staining with FlowJo gates. Source: FlowKit test data. *on disk (52.0 MB)*
- `cytometry/mass_cytometry/Levine2015_bone-marrow-32dim_github`: CyTOF of bone marrow of two people with 14 manual gates. Source: lmweber/benchmark-data-Levine-32-dim. *on disk (43.6 MB)*

**Notes**

- This module has its own environment, env/cytometry.yml, with CATALYST, diffcyt, FlowSOM and flowCore from Bioconda.
- CytoNorm for R is on no channel, so batch correction is explained and not run.
- Figure 1 of Weber and Robinson 2016 comes from the CC BY preprint, 10.1101/047613, page 17.
- The panel of the BCR-XL data has no CD8 antibody and its CD4 signal changes with the stimulation, so changes in the number of T cells cannot be read as biology.

**To do**

- [ ] Fetch by hand: VanGassen2015, Quintelier2021, Nolan2022, Robinson2019, Bodenmiller2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `cytometry`, module Dockerfile on top
- [x] Analysis: Three lessons. (a) control tubes to a spillover matrix by medians and by robust regression, the spreading error in a simulation, the cofactor, FlowJo gates applied by our own code and compared with 42 counts. (b) FlowSOM on the Levine 2015 bone marrow against 14 manual gates: number of clusters, ten random starts, names carried over to a second person, cells stuck together. (c) BCR-XL, paired by person: cells against people as the unit, limma, 15 known signals, swapped labels, abundance, our own clusters with diffcyt.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 26 papers of module 33</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Nowicka2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Nowicka2017_CyTOF-workflow-differential-discovery-in-high-throughput-high-dimensio.pdf) | [CyTOF workflow: differential discovery in high-throughput high-dimensional cytometry datasets](https://doi.org/10.12688/f1000research.11622.3) | F1000Research, 2017 | protocol | PDF, CC BY |
| [VanGassen2015](https://doi.org/10.1002/cyto.a.22625)\* | [FlowSOM: Using self-organizing maps for visualization and interpretation of cytometry data](https://doi.org/10.1002/cyto.a.22625) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2015 | original | no |
| [Quintelier2021](https://doi.org/10.1038/s41596-021-00550-0)\* | [Analyzing high-dimensional cytometry data using FlowSOM](https://doi.org/10.1038/s41596-021-00550-0) | Nature protocols, 2021 | protocol | no |
| [Weber2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Weber2016_Comparison-of-clustering-methods-for-high-dimensional-single-cell-flow.pdf) | [Comparison of clustering methods for high-dimensional single-cell flow and mass cytometry data](https://doi.org/10.1002/cyto.a.23030) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2016 | benchmark | PDF |
| [Weber2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Weber2019_diffcyt-Differential-discovery-in-high-dimensional-cytometry-via-high.pdf) | [diffcyt: Differential discovery in high-dimensional cytometry via high-resolution clustering](https://doi.org/10.1038/s42003-019-0415-5) | Communications biology, 2019 | original | PDF, CC BY |
| [Cossarizza2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Cossarizza2021_Guidelines-for-the-use-of-flow-cytometry-and-cell-sorting-in-immunolog.pdf) | [Guidelines for the use of flow cytometry and cell sorting in immunological studies (third edition)](https://doi.org/10.1002/eji.202170126) | European journal of immunology, 2021 | guideline | PDF, CC BY |
| [Levine2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Levine2015_Data-Driven-Phenotypic-Dissection-of-AML-Reveals-Progenitor-like-Cells_from-PMC-XML.pdf) | [Data-Driven Phenotypic Dissection of AML Reveals Progenitor-like Cells that Correlate with Prognosis](https://doi.org/10.1016/j.cell.2015.05.047) | Cell, 2015 | data | text PDF, no figures |
| [Bendall2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Bendall2011_Single-cell-mass-cytometry-of-differential-immune-and-drug-responses-a_from-PMC-XML.pdf) | [Single-cell mass cytometry of differential immune and drug responses across a human hematopoietic continuum](https://doi.org/10.1126/science.1198704) | Science (New York, N.Y.), 2011 | original | text PDF, no figures |
| [denBraanker2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/denBraanker2021_How-to-Prepare-Spectral-Flow-Cytometry-Datasets-for-High-Dimensional-D.pdf) | [How to Prepare Spectral Flow Cytometry Datasets for High Dimensional Data Analysis: A Practical Workflow](https://doi.org/10.3389/fimmu.2021.768113) | Frontiers in immunology, 2021 | guideline | PDF, CC BY |
| [VanGassen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/VanGassen2020_CytoNorm-A-Normalization-Algorithm-for-Cytometry-Data.pdf) | [CytoNorm: A Normalization Algorithm for Cytometry Data](https://doi.org/10.1002/cyto.a.23904) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2020 | original | PDF, CC BY |
| [Lee2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Lee2008_MIFlowCyt-the-minimum-information-about-a-Flow-Cytometry-Experiment_from-PMC-XML.pdf) | [MIFlowCyt: the minimum information about a Flow Cytometry Experiment](https://doi.org/10.1002/cyto.a.20623) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2008 | guideline | text PDF, no figures |
| [FerrerFont2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/FerrerFont2020_Panel-Design-and-Optimization-for-High-Dimensional-Immunophenotyping-A.pdf) | [Panel Design and Optimization for High-Dimensional Immunophenotyping Assays Using Spectral Flow Cytometry](https://doi.org/10.1002/cpcy.70) | Current protocols in cytometry, 2020 | protocol | PDF |
| [Nolan2022](https://doi.org/10.1002/cyto.a.24566)\* | [The evolution of spectral flow cytometry](https://doi.org/10.1002/cyto.a.24566) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2022 | review | no |
| [Robinson2019](https://doi.org/10.1002/cyto.a.23779)\* | [Spectral flow cytometry-Quo vadimus?](https://doi.org/10.1002/cyto.a.23779) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2019 | review | no |
| [Park2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Park2020_OMIP-069-Forty-Color-Full-Spectrum-Flow-Cytometry-Panel-for-Deep-Immun.pdf) | [OMIP-069: Forty-Color Full Spectrum Flow Cytometry Panel for Deep Immunophenotyping of Major Cell Subsets in Human Peripheral Blood](https://doi.org/10.1002/cyto.a.24213) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2020 | protocol | PDF |
| [Kare2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Kare2023_OMIP-095-40-Color-spectral-flow-cytometry-delineates-all-major-leukocy_from-PMC-XML.pdf) | [OMIP-095: 40-Color spectral flow cytometry delineates all major leukocyte populations in murine lymphoid tissues](https://doi.org/10.1002/cyto.a.24788) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2023 | protocol | text PDF, no figures |
| [Roca2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Roca2021_AutoSpill-is-a-principled-framework-that-simplifies-the-analysis-of-mu.pdf) | [AutoSpill is a principled framework that simplifies the analysis of multichromatic flow cytometry data](https://doi.org/10.1038/s41467-021-23126-8) | Nature communications, 2021 | original | PDF, CC BY |
| [White2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/White2021_FlowKit-A-Python-Toolkit-for-Integrated-Manual-and-Automated-Cytometry.pdf) | [FlowKit: A Python Toolkit for Integrated Manual and Automated Cytometry Analysis Workflows](https://doi.org/10.3389/fimmu.2021.768541) | Frontiers in immunology, 2021 | data | PDF, CC BY |
| [Bodenmiller2012](https://doi.org/10.1038/nbt.2317)\* | [Multiplexed mass cytometry profiling of cellular states perturbed by small-molecule regulators](https://doi.org/10.1038/nbt.2317) | Nature biotechnology, 2012 | data | article XML only |
| [Crowell2020catalyst](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Crowell2020catalyst_An-R-based-reproducible-and-user-friendly-preprocessing-pipeline-for-C.pdf) | [An R-based reproducible and user-friendly preprocessing pipeline for CyTOF data](https://doi.org/10.12688/f1000research.26073.2) | F1000Research, 2020 | original | PDF, CC BY |
| [Maecker2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Maecker2015_Immune-monitoring-technology-primer-flow-and-mass-cytometry.pdf) | [Immune monitoring technology primer: flow and mass cytometry](https://doi.org/10.1186/s40425-015-0085-x) | Journal for immunotherapy of cancer, 2015 | review | PDF, CC BY |
| [ZhangT2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/ZhangT2020_Progress-and-applications-of-mass-cytometry-in-sketching-immune-landsc.pdf) | [Progress and applications of mass cytometry in sketching immune landscapes](https://doi.org/10.1002/ctm2.206) | Clinical and translational medicine, 2020 | review | PDF, CC BY |
| [Couckuyt2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Couckuyt2024_Efficient-cytometry-analysis-with-FlowSOM-in-Python-boosts-interoperab.pdf) | [Efficient cytometry analysis with FlowSOM in Python boosts interoperability with other single-cell tools](https://doi.org/10.1093/bioinformatics/btae179) | Bioinformatics (Oxford, England), 2024 | original | PDF, CC BY |
| [Liu2019cytof](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Liu2019cytof_A-comparison-framework-and-guideline-of-clustering-methods-for-mass-cy.pdf) | [A comparison framework and guideline of clustering methods for mass cytometry data](https://doi.org/10.1186/s13059-019-1917-7) | Genome biology, 2019 | benchmark | PDF, CC BY |
| [Bao2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/Bao2019_The-genetics-of-human-hematopoiesis-and-its-disruption-in-disease.pdf) | [The genetics of human hematopoiesis and its disruption in disease](https://doi.org/10.15252/emmm.201910316) | EMBO molecular medicine, 2019 | background | PDF, CC BY |
| [ProfitosPeleja2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/33_cytometry/ProfitosPeleja2022_Regulation-of-B-Cell-Receptor-Signaling-and-Its-Therapeutic-Relevance.pdf) | [Regulation of B-Cell Receptor Signaling and Its Therapeutic Relevance in Aggressive B-Cell Lymphomas](https://doi.org/10.3390/cancers14040860) | Cancers, 2022 | background | PDF, CC BY |

</details>

### 34 Protein sequence and structure

**Question.** What does a protein look like and do, starting from its sequence?

**Biology.** Domains, families, folds, active sites, disorder.

**Mathematics.** Profiles as tables of log-odds, weights and pseudocounts; E-values; best rotation by singular value decomposition; RMSD, lDDT, TM-score, pLDDT and PAE; attention.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Databases | [UniProt2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/UniProt2023_UniProt-the-Universal-Protein-Knowledgebase-in-2023.pdf), [Mistry2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Mistry2021_Pfam-The-protein-families-database-in-2021.pdf), [Varadi2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Varadi2022_AlphaFold-Protein-Structure-Database-massively-expanding-the-structura.pdf) |
| Substitution matrices and pseudocounts | [Henikoff1992](https://doi.org/10.1073/pnas.89.22.10915)\*, [Altschul2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Altschul2009_PSI-BLAST-pseudocounts-and-the-minimum-description-length-principle.pdf) |
| Family search | [Eddy2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Eddy2011_Accelerated-Profile-HMM-Searches.pdf), [Jones2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Jones2014_InterProScan-5-genome-scale-protein-function-classification.pdf), [Steinegger2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Steinegger2017_MMseqs2-enables-sensitive-protein-sequence-searching-for-the-analysis.pdf) |
| Structure prediction | [Jumper2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Jumper2021_Highly-accurate-protein-structure-prediction-with-AlphaFold.pdf), [Mirdita2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Mirdita2022_ColabFold-making-protein-folding-accessible-to-all.pdf), [Lin2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Lin2023_Evolutionary-scale-prediction-of-atomic-level-protein-structure-with-a.pdf), [Abramson2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Abramson2024_Accurate-structure-prediction-of-biomolecular-interactions-with-AlphaF.pdf) |
| Comparing structures | [Kabsch1976](https://doi.org/10.1107/s0567739476001873)\*, [ZhangY2004](https://doi.org/10.1002/prot.20264)\*, [ZhangY2005](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/ZhangY2005_TM-align-a-protein-structure-alignment-algorithm-based-on-the-TM-score.pdf), [XuJ2010](https://doi.org/10.1093/bioinformatics/btq066)\*, [Mariani2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Mariani2013_lDDT-a-local-superposition-free-score-for-comparing-protein-structures.pdf) |
| Structure search and docking | [vanKempen2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/vanKempen2024_Fast-and-accurate-protein-structure-search-with-Foldseek.pdf), [Eberhardt2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Eberhardt2021_AutoDock-Vina-1-2-0-New-Docking-Methods-Expanded-Force-Field-and-Pytho_from-PMC-XML.pdf) |
| Crystals of p53 | [Cho1994](https://doi.org/10.1126/science.8023157)\*, [Jeffrey1995](https://doi.org/10.1126/science.7878469)\* |
| Biology | [DeSimone2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/DeSimone2021_Structural-and-Pseudo-Enzymatic-Properties-of-Neuroglobin-Its-Possible.pdf), [Reeder2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Reeder2024_The-circularly-permuted-globin-domain-of-androglobin-exhibits-atypical.pdf), [Uversky2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Uversky2016_p53-Proteoforms-and-Intrinsic-Disorder-An-Illustration-of-the-Protein.pdf) |

**Figures to reuse**

- DeSimone2021, Figure 1 (CC BY): (A) Three-dimensional structure of wild-type human Ngb (ID PDB code: 4MPM) [53]. A, B, E, F, G, and H ...
- Eddy2011, Figure 1 (CC BY): The MSV profile.A: Profile HMM architecture used by HMMER3 [4], [5], [31]. Regions homologously aligned to ...
- Eddy2011, Figure 6 (CC BY): Benchmark of search sensitivity and specificity.For different programs, searches are performed either by ...
- Reeder2024, Figure 2 (CC BY): Androglobin heme-binding globin domain alignment. The alignment of the traditional globins was generated by ...
- Uversky2016, Figure 2 (CC BY): Schematic representation of the energy landscapes for (a) an ordered protein; (b) an IDP; and (c) a close-up ...
- Uversky2016, Figure 5 (CC BY): Modeled structure of the DNA-bound 1–360 region of p53. Here, the average ensemble structure of the ...
- Varadi2022, Figure 3 (CC BY): Visualization of Predicted Aligned Errors. Protein-specific pages contain an interactive 2D plot of the PAE ...
- Jumper2021, Figure 1 (CC BY): AlphaFold produces highly accurate structures.a, The performance of AlphaFold on the CASP14 dataset (n = 87 ...
- Jumper2021, Figure 3 (CC BY): Architectural details.a, Evoformer block. Arrows show the information flow. The shape of the arrays is shown ...
- Reeder2024, Figure 3 (CC BY): Structures of the heme-binding globin domain of androglobin. (A) The complex 1 structure determined using ...
- vanKempen2024, Figure 1 (CC BY): Foldseek workflow.a, Foldseek searches a set of query structures through a set of target structures. (1) ...

**Data**

- `protein/TP53-and-globins_uniprot-pdb-alphafold`: Human proteins, globin family alignment, crystals 1TUP, 1C26, 1MBN and 1A3N, and 213 AlphaFold models. Source: UniProt, PDB, AlphaFold DB. *not fetched*

**Notes**

- AlphaFold learned from the Protein Data Bank up to 30 April 2018, so the comparison with crystal 1TUP is no test of AlphaFold.
- The AlphaFold server answers "too many requests" to fast downloads. The notebook waits 1.5 seconds after each file.
- Docking and own predictions are explained and not run.

**To do**

- [ ] Fetch by hand: Henikoff1992, ZhangY2004, Cho1994, Kabsch1976, XuJ2010, Jeffrey1995
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `proteins`, module Dockerfile on top
- [x] Analysis: Three lessons. (a) a globin profile by hand against 20,414 human proteins, compared with HMMER and BLAST: 12 of 13 globins with certainty, E-values tested on shuffled proteins, androglobin left open. (b) the AlphaFold model of p53 against three crystal copies: RMSD, lDDT against pLDDT, PAE, what the model leaves out. (c) search with one shape in 213 models, with our own aligner, TM-align and Foldseek; androglobin with its pieces swapped, 126 controls.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 24 papers of module 34</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Eddy2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Eddy2011_Accelerated-Profile-HMM-Searches.pdf) | [Accelerated Profile HMM Searches](https://doi.org/10.1371/journal.pcbi.1002195) | PLoS computational biology, 2011 | original | PDF, CC BY |
| [Mistry2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Mistry2021_Pfam-The-protein-families-database-in-2021.pdf) | [Pfam: The protein families database in 2021](https://doi.org/10.1093/nar/gkaa913) | Nucleic acids research, 2021 | resource | PDF |
| [Jumper2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Jumper2021_Highly-accurate-protein-structure-prediction-with-AlphaFold.pdf) | [Highly accurate protein structure prediction with AlphaFold](https://doi.org/10.1038/s41586-021-03819-2) | Nature, 2021 | original | PDF, CC BY |
| [Mirdita2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Mirdita2022_ColabFold-making-protein-folding-accessible-to-all.pdf) | [ColabFold: making protein folding accessible to all](https://doi.org/10.1038/s41592-022-01488-1) | Nature methods, 2022 | original | PDF, CC BY |
| [Varadi2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Varadi2022_AlphaFold-Protein-Structure-Database-massively-expanding-the-structura.pdf) | [AlphaFold Protein Structure Database: massively expanding the structural coverage of protein-sequence space with high-accuracy models](https://doi.org/10.1093/nar/gkab1061) | Nucleic acids research, 2022 | resource | PDF, CC BY |
| [vanKempen2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/vanKempen2024_Fast-and-accurate-protein-structure-search-with-Foldseek.pdf) | [Fast and accurate protein structure search with Foldseek](https://doi.org/10.1038/s41587-023-01773-0) | Nature biotechnology, 2024 | original | PDF, CC BY |
| [Steinegger2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Steinegger2017_MMseqs2-enables-sensitive-protein-sequence-searching-for-the-analysis.pdf) | [MMseqs2 enables sensitive protein sequence searching for the analysis of massive data sets](https://doi.org/10.1038/nbt.3988) | Nature biotechnology, 2017 | original | PDF |
| [Lin2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Lin2023_Evolutionary-scale-prediction-of-atomic-level-protein-structure-with-a.pdf) | [Evolutionary-scale prediction of atomic-level protein structure with a language model](https://doi.org/10.1126/science.ade2574) | Science (New York, N.Y.), 2023 | original | PDF |
| [UniProt2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/UniProt2023_UniProt-the-Universal-Protein-Knowledgebase-in-2023.pdf) | [UniProt: the Universal Protein Knowledgebase in 2023](https://doi.org/10.1093/nar/gkac1052) | Nucleic acids research, 2023 | resource | PDF, CC BY |
| [Henikoff1992](https://doi.org/10.1073/pnas.89.22.10915)\* | [Amino acid substitution matrices from protein blocks](https://doi.org/10.1073/pnas.89.22.10915) | Proceedings of the National Academy of Sciences of the United States of America, 1992 | statistics | no |
| [Jones2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Jones2014_InterProScan-5-genome-scale-protein-function-classification.pdf) | [InterProScan 5: genome-scale protein function classification](https://doi.org/10.1093/bioinformatics/btu031) | Bioinformatics (Oxford, England), 2014 | original | PDF, CC BY |
| [Abramson2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Abramson2024_Accurate-structure-prediction-of-biomolecular-interactions-with-AlphaF.pdf) | [Accurate structure prediction of biomolecular interactions with AlphaFold 3](https://doi.org/10.1038/s41586-024-07487-w) | Nature, 2024 | original | PDF, CC BY |
| [Eberhardt2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Eberhardt2021_AutoDock-Vina-1-2-0-New-Docking-Methods-Expanded-Force-Field-and-Pytho_from-PMC-XML.pdf) | [AutoDock Vina 1.2.0: New Docking Methods, Expanded Force Field, and Python Bindings](https://doi.org/10.1021/acs.jcim.1c00203) | Journal of chemical information and modeling, 2021 | original | text PDF, no figures |
| [Reeder2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Reeder2024_The-circularly-permuted-globin-domain-of-androglobin-exhibits-atypical.pdf) | [The circularly permuted globin domain of androglobin exhibits atypical heme stabilization and nitric oxide interaction](https://doi.org/10.1039/d4sc00953c) | Chemical science, 2024 | background | PDF, CC BY |
| [DeSimone2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/DeSimone2021_Structural-and-Pseudo-Enzymatic-Properties-of-Neuroglobin-Its-Possible.pdf) | [Structural and (Pseudo-)Enzymatic Properties of Neuroglobin: Its Possible Role in Neuroprotection](https://doi.org/10.3390/cells10123366) | Cells, 2021 | background | PDF, CC BY |
| [Altschul2009](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Altschul2009_PSI-BLAST-pseudocounts-and-the-minimum-description-length-principle.pdf) | [PSI-BLAST pseudocounts and the minimum description length principle](https://doi.org/10.1093/nar/gkn981) | Nucleic acids research, 2009 | statistics | PDF, CC BY-NC |
| [ZhangY2005](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/ZhangY2005_TM-align-a-protein-structure-alignment-algorithm-based-on-the-TM-score.pdf) | [TM-align: a protein structure alignment algorithm based on the TM-score](https://doi.org/10.1093/nar/gki524) | Nucleic acids research, 2005 | original | PDF |
| [ZhangY2004](https://doi.org/10.1002/prot.20264)\* | [Scoring function for automated assessment of protein structure template quality](https://doi.org/10.1002/prot.20264) | Proteins, 2004 | statistics | no |
| [Mariani2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Mariani2013_lDDT-a-local-superposition-free-score-for-comparing-protein-structures.pdf) | [lDDT: a local superposition-free score for comparing protein structures and models using distance difference tests](https://doi.org/10.1093/bioinformatics/btt473) | Bioinformatics (Oxford, England), 2013 | statistics | PDF, CC BY-NC |
| [Uversky2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Uversky2016_p53-Proteoforms-and-Intrinsic-Disorder-An-Illustration-of-the-Protein.pdf) | [p53 Proteoforms and Intrinsic Disorder: An Illustration of the Protein Structure-Function Continuum Concept](https://doi.org/10.3390/ijms17111874) | International journal of molecular sciences, 2016 | background | PDF, CC BY |
| [Cho1994](https://doi.org/10.1126/science.8023157)\* | [Crystal structure of a p53 tumor suppressor-DNA complex: understanding tumorigenic mutations](https://doi.org/10.1126/science.8023157) | Science (New York, N.Y.), 1994 | background | no |
| [Kabsch1976](https://doi.org/10.1107/s0567739476001873)\* | [A solution for the best rotation to relate two sets of vectors](https://doi.org/10.1107/s0567739476001873) | Acta Crystallographica Section A, 1976 | statistics | no |
| [XuJ2010](https://doi.org/10.1093/bioinformatics/btq066)\* | [How significant is a protein structure similarity with TM-score = 0.5?](https://doi.org/10.1093/bioinformatics/btq066) | Bioinformatics (Oxford, England), 2010 | statistics | no |
| [Jeffrey1995](https://doi.org/10.1126/science.7878469)\* | [Crystal structure of the tetramerization domain of the p53 tumor suppressor at 1.7 angstroms](https://doi.org/10.1126/science.7878469) | Science (New York, N.Y.), 1995 | background | no |

</details>

### 35 Functional enrichment

**Question.** What do the changed genes have in common?

**Biology.** Pathways, ontologies, annotation bias.

**Mathematics.** Hypergeometric test; running-sum statistic; competitive against self-contained null; variance inflation $1+(m-1)\bar\rho$; length bias.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Gene sets | [Ashburner2000](https://doi.org/10.1038/75556)\*, [Liberzon2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Liberzon2015_The-Molecular-Signatures-Database-MSigDB-hallmark-gene-set-collection_from-PMC-XML.pdf), [Gillespie2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Gillespie2022_The-reactome-pathway-knowledgebase-2022.pdf) |
| Over-representation | [Wu2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wu2021_clusterProfiler-4-0-A-universal-enrichment-tool-for-interpreting-omics.pdf), [Young2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Young2010_Gene-ontology-analysis-for-RNA-seq-accounting-for-selection-bias.pdf) |
| Ranked lists | [Subramanian2005](https://doi.org/10.1073/pnas.0506580102)\*, [Korotkevich2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Korotkevich2021_Fast-gene-set-enrichment-analysis.pdf) |
| Theory | [Goeman2007](https://doi.org/10.1093/bioinformatics/btm051)\*, [Wu2012camera](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wu2012camera_Camera-a-competitive-gene-set-test-accounting-for-inter-gene-correlati.pdf) |
| Activity of factors and pathways | [Badia2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Badia2022_decoupleR-ensemble-of-computational-methods-to-infer-biological-activi.pdf), [MullerDott2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/MullerDott2023_Expanding-the-coverage-of-regulons-from-high-confidence-prior-knowledg.pdf) |
| Protocol, benchmarks, pitfalls | [Reimand2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Reimand2019_Pathway-enrichment-analysis-and-visualization-of-omics-data-using-g-Pr.pdf), [Geistlinger2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Geistlinger2021_Toward-a-gold-standard-for-benchmarking-gene-set-enrichment-analysis.pdf), [Wijesooriya2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wijesooriya2022_Urgent-need-for-consistent-standards-in-functional-enrichment-analysis.pdf) |

**Rules to teach**

- Give the background gene list: 95% of the over-representation analyses surveyed used a wrong one or did not say ([Wijesooriya2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wijesooriya2022_Urgent-need-for-consistent-standards-in-functional-enrichment-analysis.pdf), checked)
- Tests that permute genes are very sensitive to correlation between genes ([Wu2012camera](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wu2012camera_Camera-a-competitive-gene-set-test-accounting-for-inter-gene-correlati.pdf), checked)

**Figures to reuse**

- Wijesooriya2022, Figure 2 (CC BY): Findings from the survey of published enrichment analyses.(A) Representation of different gene set libraries. ...
- Wu2012camera, Figure 1 (CC BY-NC): Histograms of P-values from different gene set tests in the absence of any true differential expression, but ...
- Young2010, Figure 2 (CC BY): Differential expression as a function of gene length and read count. (a) The proportion of DE genes is ...
- Badia2022, Figure 1 (CC BY): Inference of biological activities with decoupleR’s workflow. (A) decoupleR’s workflow, it contains a ...

**Data**

- `bulk_rnaseq/Himes2014_airway_GSE52778`: Gene counts, airway smooth muscle cells of four donors, with and without dexamethasone. Source: GEO GSE52778, Bioconductor airway. *not fetched*
- `genesets/MSigDB_CollecTRI`: Gene sets (hallmark, Reactome, GO biological process, published experiments) and signed regulator-target pairs. Source: MSigDB 2026.2.Hs (msigdbr 26.2.0), CollecTRI (OmniPath). *not fetched*

**To do**

- [ ] Fetch by hand: Subramanian2005, Ashburner2000, Goeman2007
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: airway result of module 14 with known answers: random genes against three backgrounds, swapped labels for ORA, fgsea, camera and fry, activity of the receptor of the drug (NR3C1) by regression, length correction, overlap of sets.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 14 papers of module 35</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Subramanian2005](https://doi.org/10.1073/pnas.0506580102)\* | [Gene set enrichment analysis: a knowledge-based approach for interpreting genome-wide expression profiles](https://doi.org/10.1073/pnas.0506580102) | Proceedings of the National Academy of Sciences of the United States of America, 2005 | original | no |
| [Ashburner2000](https://doi.org/10.1038/75556)\* | [Gene ontology: tool for the unification of biology. The Gene Ontology Consortium](https://doi.org/10.1038/75556) | Nature genetics, 2000 | resource | no |
| [Liberzon2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Liberzon2015_The-Molecular-Signatures-Database-MSigDB-hallmark-gene-set-collection_from-PMC-XML.pdf) | [The Molecular Signatures Database (MSigDB) hallmark gene set collection](https://doi.org/10.1016/j.cels.2015.12.004) | Cell systems, 2015 | resource | text PDF, no figures |
| [Wu2012camera](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wu2012camera_Camera-a-competitive-gene-set-test-accounting-for-inter-gene-correlati.pdf) | [Camera: a competitive gene set test accounting for inter-gene correlation](https://doi.org/10.1093/nar/gks461) | Nucleic acids research, 2012 | statistics | PDF, CC BY-NC |
| [Goeman2007](https://doi.org/10.1093/bioinformatics/btm051)\* | [Analyzing gene expression data in terms of gene sets: methodological issues](https://doi.org/10.1093/bioinformatics/btm051) | Bioinformatics (Oxford, England), 2007 | statistics | no |
| [Geistlinger2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Geistlinger2021_Toward-a-gold-standard-for-benchmarking-gene-set-enrichment-analysis.pdf) | [Toward a gold standard for benchmarking gene set enrichment analysis](https://doi.org/10.1093/bib/bbz158) | Briefings in bioinformatics, 2021 | benchmark | PDF, CC BY |
| [Wijesooriya2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wijesooriya2022_Urgent-need-for-consistent-standards-in-functional-enrichment-analysis.pdf) | [Urgent need for consistent standards in functional enrichment analysis](https://doi.org/10.1371/journal.pcbi.1009935) | PLoS computational biology, 2022 | benchmark | PDF, CC BY |
| [Reimand2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Reimand2019_Pathway-enrichment-analysis-and-visualization-of-omics-data-using-g-Pr.pdf) | [Pathway enrichment analysis and visualization of omics data using g:Profiler, GSEA, Cytoscape and EnrichmentMap](https://doi.org/10.1038/s41596-018-0103-9) | Nature Protocols, 2019 | protocol | PDF |
| [Wu2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Wu2021_clusterProfiler-4-0-A-universal-enrichment-tool-for-interpreting-omics.pdf) | [clusterProfiler 4.0: A universal enrichment tool for interpreting omics data](https://doi.org/10.1016/j.xinn.2021.100141) | Innovation (Cambridge (Mass.)), 2021 | original | PDF |
| [Korotkevich2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Korotkevich2021_Fast-gene-set-enrichment-analysis.pdf) | [Fast gene set enrichment analysis](https://doi.org/10.1101/060012) | bioRxiv, 2016 | original | PDF |
| [Badia2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Badia2022_decoupleR-ensemble-of-computational-methods-to-infer-biological-activi.pdf) | [decoupleR: ensemble of computational methods to infer biological activities from omics data](https://doi.org/10.1093/bioadv/vbac016) | Bioinformatics advances, 2022 | original | PDF, CC BY |
| [Young2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Young2010_Gene-ontology-analysis-for-RNA-seq-accounting-for-selection-bias.pdf) | [Gene ontology analysis for RNA-seq: accounting for selection bias](https://doi.org/10.1186/gb-2010-11-2-r14) | Genome biology, 2010 | statistics | PDF, CC BY |
| [Gillespie2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/Gillespie2022_The-reactome-pathway-knowledgebase-2022.pdf) | [The reactome pathway knowledgebase 2022](https://doi.org/10.1093/nar/gkab1028) | Nucleic acids research, 2022 | resource | PDF, CC BY |
| [MullerDott2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/35_functional_enrichment/MullerDott2023_Expanding-the-coverage-of-regulons-from-high-confidence-prior-knowledg.pdf) | [Expanding the coverage of regulons from high-confidence prior knowledge for accurate estimation of transcription factor activities](https://doi.org/10.1093/nar/gkad841) | Nucleic acids research, 2023 | resource | PDF, CC BY |

Stored with another module: [Himes2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Himes2014_RNA-Seq-transcriptome-profiling-identifies-CRISPLD2-as-a-glucocorticoi.pdf)

</details>

### 36 Networks and multi-omics

**Question.** Which genes move together, which of them drives the rest, and how do several kinds of measurement join?

**Biology.** Co-expression modules in mouse liver, transcription factors and their targets, four kinds of measurement on one set of leukaemia patients.

**Mathematics.** Soft threshold $a_{ij}=|r_{ij}|^\beta$ with the scale free criterion; topological overlap and the dynamic tree cut; module eigengenes and module membership; sparse factor analysis with the variance explained per view and factor; forests of regression trees for the importance of a regulator; similarity network fusion.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Co-expression | [Zhang2005](https://doi.org/10.2202/1544-6115.1128)\*, [Langfelder2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Langfelder2008_WGCNA-an-R-package-for-weighted-correlation-network-analysis.pdf) |
| Regulators | [HuynhThu2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/HuynhThu2010_Inferring-regulatory-networks-from-expression-data-using-tree-based-me.pdf), [Aibar2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Aibar2017_SCENIC-single-cell-regulatory-network-inference-and-clustering.pdf) |
| Factors | [Argelaguet2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Argelaguet2018_Multi-Omics-Factor-Analysis-a-framework-for-unsupervised-integration-o.pdf), [Argelaguet2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Argelaguet2020_MOFA-a-statistical-framework-for-comprehensive-integration-of-multi-mo.pdf) |
| Other integration | [Rohart2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Rohart2017_mixOmics-An-R-package-for-omics-feature-selection-and-multiple-data-in.pdf), [Wang2014snf](https://doi.org/10.1038/nmeth.2810)\*, [Cantini2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Cantini2021_Benchmarking-joint-multi-omics-dimensionality-reduction-approaches-for.pdf) |
| Known interactions | [Szklarczyk2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Szklarczyk2023_The-STRING-database-in-2023-protein-protein-association-networks-and-f.pdf) |
| Biology | [Michalska2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/25_atacseq/Michalska2018_A-Positive-Feedback-Amplifier-Circuit-That-Regulates-Interferon-IFN-St.pdf) |
| Example data | [Ghazalpour2006](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Ghazalpour2006_Integrating-genetic-and-network-analysis-to-characterize-genes-related.pdf), [Dietrich2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Dietrich2018_Drug-perturbation-based-stratification-of-blood-cancer.pdf) |

**Figures to reuse**

- Langfelder2008, Figure 2 (CC BY): Network visualization plots. A. Log-log plot of whole-network connectivity distribution. The x-axis shows the ...
- Dietrich2018, Figure 10 (CC BY): Impact of IGHV and trisomy 12 status on drug sensitivity in CLL.(A) Drug responses are modulated by IGHV ...
- Argelaguet2018, Figure 2 (CC BY): Application of MOFA to a study of chronic lymphocytic leukaemia AStudy overview and data types. Data ...
- Argelaguet2018, Figure 3 (CC BY): Characterization of the inferred factor associated with the differentiation state of the cell of origin ...
- Argelaguet2018, Figure EV4 (CC BY): Imputation of missing values in the drug response assay of the CLL data A, BConsidered were MOFA, SoftImpute, ...
- Michalska2018, Figure 3 (CC BY): IFN-dependent and -independent ISG transcription mediated by IRF1. According to the current state of ...
- HuynhThu2010, Figure 1 (CC BY): GENIE3 procedure.For each gene , a learning sample is generated with expression levels of j as output values ...
- Cantini2021, Figure 1 (CC BY): Joint Dimensionality Reduction methods and benchmark workflow overview.a Multiomics are profiled from the ...

**Data**

- `networks/Ghazalpour2006_mouse-liver_GSE2814`: Liver expression of 311 mice of an F2 cross on 23,390 probes, with the sex of each mouse. Source: GEO GSE2814. *not fetched*
- `networks/Ghazalpour2006_published-network_plos`: The published network of the same study: 3,421 genes with their module colour, connectivity and expression in 135 female mice, and the 535 blue module genes with their correlation to body weight. Source: PLoS Genet supporting information. *not fetched*
- `networks/STRING-v12_mouse`: Known and predicted links between mouse proteins with a combined score, and the name of each protein. Source: STRING v12.0, Mus musculus. *not fetched*
- `multiomics/Dietrich2018_CLL_MOFAdata`: 200 leukaemia patients: drugs, methylation, RNA and mutations. Source: Bioconductor MOFAdata. *not fetched*

**Notes**

- The three figures of Ghazalpour et al. 2006 are not in the open access package of PMC, so they are listed in papers/figures.tsv by hand with the PLOS figure address. Their licence is CC BY.
- GEO holds 134 of the 135 female mice of the paper, and lists 4 of them as male. The body weights were never deposited, so the gene significance for weight is read from the published supplement.
- MOFA fits its model in Python through reticulate. The Python side prints every iteration, which R cannot catch with capture.output, so the call is wrapped in reticulate::py_capture_output.
- Lesson 36c reuses the network of 36a and the patients of 36b, so the three lessons run in order.

**To do**

- [ ] Fetch by hand: Zhang2005, Wang2014snf
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Three lessons. (a) genes that move together: 23,388 probes on 311 mice from GSE2814, the soft threshold scan rebuilt by hand and checked against pickSoftThreshold, topological overlap, the dynamic tree cut over eight settings, 10 modules against the 12 published ones at an adjusted Rand index of 0.661, eigengenes, hub genes and the gene significance for body weight from the published supplement. (b) four views one patient: 310 drug measurements, 4,248 methylation sites, 5,000 transcripts and 69 mutations on 200 CLL patients, principal components of the glued matrix against MOFA, ten factors, factor 1 as the IGHV status at p 4e-28 and factor 3 as trisomy 12, the weights that carry a factor, hidden drug values predicted back at a correlation of 0.955, and what the seed, the likelihood and the number of factors change. (c) which gene drives which: 243 regulators from the array annotation, GENIE3 over 3,421 targets with 500 trees, a control with the mice shuffled inside every gene, the links against the modules and against the plain correlation, 15.9 per cent of the best 1,000 links found again in STRING against 2.5 per cent for random pairs, and similarity network fusion on the patients of 36b agreeing with MOFA for 95.9 per cent of them.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 11 papers of module 36</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Langfelder2008](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Langfelder2008_WGCNA-an-R-package-for-weighted-correlation-network-analysis.pdf) | [WGCNA: an R package for weighted correlation network analysis](https://doi.org/10.1186/1471-2105-9-559) | BMC bioinformatics, 2008 | original | PDF, CC BY |
| [Zhang2005](https://doi.org/10.2202/1544-6115.1128)\* | [A general framework for weighted gene co-expression network analysis](https://doi.org/10.2202/1544-6115.1128) | Statistical applications in genetics and molecular biology, 2005 | statistics | no |
| [Argelaguet2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Argelaguet2018_Multi-Omics-Factor-Analysis-a-framework-for-unsupervised-integration-o.pdf) | [Multi-Omics Factor Analysis-a framework for unsupervised integration of multi-omics data sets](https://doi.org/10.15252/msb.20178124) | Molecular systems biology, 2018 | original | PDF, CC BY |
| [Dietrich2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Dietrich2018_Drug-perturbation-based-stratification-of-blood-cancer.pdf) | [Drug-perturbation-based stratification of blood cancer](https://doi.org/10.1172/jci93801) | The Journal of clinical investigation, 2018 | data | PDF, CC BY |
| [Aibar2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Aibar2017_SCENIC-single-cell-regulatory-network-inference-and-clustering.pdf) | [SCENIC: single-cell regulatory network inference and clustering](https://doi.org/10.1038/nmeth.4463) | Nature methods, 2017 | original | PDF |
| [HuynhThu2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/HuynhThu2010_Inferring-regulatory-networks-from-expression-data-using-tree-based-me.pdf) | [Inferring regulatory networks from expression data using tree-based methods](https://doi.org/10.1371/journal.pone.0012776) | PloS one, 2010 | original | PDF, CC BY |
| [Rohart2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Rohart2017_mixOmics-An-R-package-for-omics-feature-selection-and-multiple-data-in.pdf) | [mixOmics: An R package for 'omics feature selection and multiple data integration](https://doi.org/10.1371/journal.pcbi.1005752) | PLoS computational biology, 2017 | original | PDF, CC BY |
| [Szklarczyk2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Szklarczyk2023_The-STRING-database-in-2023-protein-protein-association-networks-and-f.pdf) | [The STRING database in 2023: protein-protein association networks and functional enrichment analyses for any sequenced genome of interest](https://doi.org/10.1093/nar/gkac1000) | Nucleic acids research, 2023 | resource | PDF, CC BY |
| [Wang2014snf](https://doi.org/10.1038/nmeth.2810)\* | [Similarity network fusion for aggregating data types on a genomic scale](https://doi.org/10.1038/nmeth.2810) | Nature methods, 2014 | original | no |
| [Cantini2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Cantini2021_Benchmarking-joint-multi-omics-dimensionality-reduction-approaches-for.pdf) | [Benchmarking joint multi-omics dimensionality reduction approaches for the study of cancer](https://doi.org/10.1038/s41467-020-20430-7) | Nature communications, 2021 | benchmark | PDF, CC BY |
| [Ghazalpour2006](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/36_networks_and_multiomics/Ghazalpour2006_Integrating-genetic-and-network-analysis-to-characterize-genes-related.pdf) | [Integrating genetic and network analysis to characterize genes related to mouse weight](https://doi.org/10.1371/journal.pgen.0020130) | PLoS genetics, 2006 | data | PDF |

Stored with another module: [Argelaguet2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/21_single_cell_multimodal/Argelaguet2020_MOFA-a-statistical-framework-for-comprehensive-integration-of-multi-mo.pdf)

</details>

### 37 CRISPR screens

**Question.** Which genes does a cell need, and how sure can a screen be?

**Biology.** Cas9 cuts, guides as labels, dropping out and enrichment, controls with and without a target, guides that cut in several places, Perturb-seq.

**Mathematics.** Median normalisation and size factors; a mean variance fit and a negative binomial guide test; rank aggregation with the beta distribution; Bayes factors from the ratio of two trained densities; precision, recall and AUROC against reference gene sets.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Origin and protocol | [Shalem2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Shalem2014_Genome-scale-CRISPR-Cas9-knockout-screening-in-human-cells_from-PMC-XML.pdf), [Wang2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Wang2014_Genetic-screens-in-human-cells-using-the-CRISPR-Cas9-system_from-PMC-XML.pdf), [Joung2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Joung2017_Genome-scale-CRISPR-Cas9-knockout-and-transcriptional-activation-scree.pdf) |
| Guide design | [Doench2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Doench2016_Optimized-sgRNA-design-to-maximize-activity-and-minimize-off-target-ef.pdf) |
| Counting and testing | [Li2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Li2014_MAGeCK-enables-robust-identification-of-essential-genes-from-genome-sc.pdf), [Wang2019mageck](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Wang2019mageck_Integrative-analysis-of-pooled-CRISPR-genetic-screens-using-MAGeCKFlut_from-PMC-XML.pdf) |
| Evidence instead of a p value | [Hart2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Hart2016_BAGEL-a-computational-framework-for-identifying-essential-genes-from-p.pdf), [Kim2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Kim2021_Improved-analysis-of-CRISPR-fitness-screens-and-reduced-off-target-eff.pdf) |
| Rank aggregation | [Kolde2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Kolde2012_Robust-rank-aggregation-for-gene-list-integration-and-meta-analysis.pdf) |
| Reference genes and screen design | [Hart2015](https://doi.org/10.1016/j.cell.2015.11.015)\*, [Hart2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Hart2017_Evaluation-and-Design-of-Genome-Wide-CRISPR-SpCas9-Knockout-Screens.pdf) |
| Cuts, copy number and the cell line | [Meyers2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Meyers2017_Computational-correction-of-copy-number-effect-improves-specificity-of.pdf), [Essletzbichler2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Essletzbichler2014_Megabase-scale-deletion-using-CRISPR-Cas9-to-generate-a-fully-haploid.pdf) |
| Single-cell readout | [Dixit2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Dixit2016_Perturb-Seq-Dissecting-Molecular-Circuits-with-Scalable-Single-Cell-RN_from-PMC-XML.pdf), [Replogle2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Replogle2022_Mapping-information-rich-genotype-phenotype-landscapes-with-genome-sca.pdf) |
| Biology | [Dibble2012](https://doi.org/10.1016/j.molcel.2012.06.009)\* |

**Figures to reuse**

- Hart2016, Figure 1 (CC BY): BAGEL overview. a Simulated growth curves of wildtype cells (blue), which double at every time increment. ...
- Li2014, Figure 1 (CC BY): Overview of the MAGeCK algorithm. Raw read counts corresponding to single-guided RNAs (sgRNAs) from different ...
- Hart2017, Figure 4 (CC BY): Sequence signature of high-performing guides. (A) Heatmap of the guide score derived from high-performing ...
- Kim2021, Figure 3 (CC BY): Variable screen performance. a Kernel density estimates of reference core-essential genes (red) and ...
- Hart2016, Figure 4 (CC BY): Comparing BAGEL with MAGeCK. For each cell line, precision-recall curves were plotted for BAGEL and MAGeCK ...
- Hart2017, Figure 2 (CC BY): Effect of experimental design on screen performance. (A and B) Effect of number of gRNA per gene. (A) Subsets ...
- Hart2017, Figure 3 (CC BY): Nonessentials vs. nontargeting controls. The distribution of observed fold-changes of gRNA targeting ...
- Kim2021, Figure 2 (CC BY): The multi-targeting effect correction reduces false positives from off-targets with 1-bp mismatch. a, b ...
- Replogle2022, Figure 1 (CC BY): Genome-scale Perturb-seq via multiplexed CRISPRi(A) Experimental strategy.(B) On-target knockdown statistics ...

**Data**

- `crispr/Wang2014_leukaemia-screen_mageck`: MAGeCK's own demo: reads of a small screen with its guide library, and counts of two leukaemia cell lines. Source: MAGeCK source, demo. *not fetched*
- `crispr/Kim2021_HAP1-TKOv3-screen_bagel2`: A genome-wide knockout screen in HAP1 cells: guide counts at day 0, 3 and 18 in two conditions, the guide library with positions and target sites, and the reference gene sets. Source: github hart-lab/bagel (BAGEL2). *not fetched*

**Notes**

- The MAGeCK demo counts hold only the first 1,000 genes in alphabetical order and no ribosomal genes, so they are used for `mageck count` alone. Every measurement comes from the HAP1 screen of Kim and Hart.
- HAP1 carries one copy of every chromosome and a second copy of a 30 megabase piece of chromosome 15. The region was found from the fold changes alone and matches Essletzbichler et al. 2014.
- Nothing is corrected here. The price of a cut, the effect of guides that cut in several places and the extra copy of chromosome 15 are measured and left in, and the tools that correct them are named.
- Module 46 measures the edit itself; this module measures what the cell does afterwards.

**To do**

- [ ] Fetch by hand: Hart2015, Dibble2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `crispr`, module Dockerfile on top
- [x] Analysis: Three lessons on a genome-wide knockout screen in HAP1 cells, 70,877 guides read at day 0, 3 and 18. (a) counts to genes: `mageck count` on the demo reads, library evenness, median normalisation against read totals, guide fold changes by reference set, gene ranking with precision, recall and AUROC, and `mageck test`. (b) how sure a gene is: a binned mean variance fit, our own negative binomial guide test, the rank aggregation rule rebuilt and fed with MAGeCK's p values, a Bayes factor from two trained densities with held out scoring, four rankings compared, and what guides, flasks and depth are worth. (c) what a screen measures besides the gene: the price of one cut from controls without a target, guides that cut in several places, the extra piece of chromosome 15 found from the data, starved against fed cells with `mageck test`, and Perturb-seq as the readout that answers more than one question.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 16 papers of module 37</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Li2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Li2014_MAGeCK-enables-robust-identification-of-essential-genes-from-genome-sc.pdf) | [MAGeCK enables robust identification of essential  genes from genome-scale CRISPR/Cas9 knockout  screens](https://doi.org/10.1186/s13059-014-0554-4) | Genome biology, 2014 | original | PDF, CC BY |
| [Shalem2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Shalem2014_Genome-scale-CRISPR-Cas9-knockout-screening-in-human-cells_from-PMC-XML.pdf) | [Genome-scale CRISPR-Cas9 knockout screening in human cells](https://doi.org/10.1126/science.1247005) | Science (New York, N.Y.), 2014 | original | text PDF, no figures |
| [Wang2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Wang2014_Genetic-screens-in-human-cells-using-the-CRISPR-Cas9-system_from-PMC-XML.pdf) | [Genetic screens in human cells using the CRISPR-Cas9 system](https://doi.org/10.1126/science.1246981) | Science (New York, N.Y.), 2014 | data | text PDF, no figures |
| [Joung2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Joung2017_Genome-scale-CRISPR-Cas9-knockout-and-transcriptional-activation-scree.pdf) | [Genome-scale CRISPR-Cas9 knockout and transcriptional activation screening](https://doi.org/10.1038/nprot.2017.016) | Nature protocols, 2017 | protocol | PDF |
| [Doench2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Doench2016_Optimized-sgRNA-design-to-maximize-activity-and-minimize-off-target-ef.pdf) | [Optimized sgRNA design to maximize activity and minimize off-target effects of CRISPR-Cas9](https://doi.org/10.1038/nbt.3437) | Nature biotechnology, 2016 | original | PDF |
| [Hart2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Hart2016_BAGEL-a-computational-framework-for-identifying-essential-genes-from-p.pdf) | [BAGEL: a computational framework for identifying essential genes from pooled library screens](https://doi.org/10.1186/s12859-016-1015-8) | BMC bioinformatics, 2016 | original | PDF, CC BY |
| [Hart2015](https://doi.org/10.1016/j.cell.2015.11.015)\* | [High-Resolution CRISPR Screens Reveal Fitness Genes and Genotype-Specific Cancer Liabilities](https://doi.org/10.1016/j.cell.2015.11.015) | Cell, 2015 | resource | no |
| [Dixit2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Dixit2016_Perturb-Seq-Dissecting-Molecular-Circuits-with-Scalable-Single-Cell-RN_from-PMC-XML.pdf) | [Perturb-Seq: Dissecting Molecular Circuits with Scalable Single-Cell RNA Profiling of Pooled Genetic Screens](https://doi.org/10.1016/j.cell.2016.11.038) | Cell, 2016 | original | text PDF, no figures |
| [Replogle2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Replogle2022_Mapping-information-rich-genotype-phenotype-landscapes-with-genome-sca.pdf) | [Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq](https://doi.org/10.1016/j.cell.2022.05.013) | Cell, 2022 | resource | PDF, CC BY |
| [Meyers2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Meyers2017_Computational-correction-of-copy-number-effect-improves-specificity-of.pdf) | [Computational correction of copy number effect improves specificity of CRISPR-Cas9 essentiality screens in cancer cells](https://doi.org/10.1038/ng.3984) | Nature genetics, 2017 | original | PDF |
| [Wang2019mageck](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Wang2019mageck_Integrative-analysis-of-pooled-CRISPR-genetic-screens-using-MAGeCKFlut_from-PMC-XML.pdf) | [Integrative analysis of pooled CRISPR genetic screens using MAGeCKFlute](https://doi.org/10.1038/s41596-018-0113-7) | Nature protocols, 2019 | protocol | text PDF, no figures |
| [Kim2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Kim2021_Improved-analysis-of-CRISPR-fitness-screens-and-reduced-off-target-eff.pdf) | [Improved analysis of CRISPR fitness screens and reduced off-target effects with the BAGEL2 gene essentiality classifier](https://doi.org/10.1186/s13073-020-00809-3) | Genome medicine, 2021 | original | PDF, CC BY |
| [Hart2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Hart2017_Evaluation-and-Design-of-Genome-Wide-CRISPR-SpCas9-Knockout-Screens.pdf) | [Evaluation and Design of Genome-Wide CRISPR/SpCas9 Knockout Screens](https://doi.org/10.1534/g3.117.041277) | G3 (Bethesda, Md.), 2017 | resource | PDF, CC BY |
| [Dibble2012](https://doi.org/10.1016/j.molcel.2012.06.009)\* | [TBC1D7 is a third subunit of the TSC1-TSC2 complex upstream of mTORC1](https://doi.org/10.1016/j.molcel.2012.06.009) | Molecular cell, 2012 | biology | article XML only |
| [Kolde2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Kolde2012_Robust-rank-aggregation-for-gene-list-integration-and-meta-analysis.pdf) | [Robust rank aggregation for gene list integration and meta-analysis](https://doi.org/10.1093/bioinformatics/btr709) | Bioinformatics (Oxford, England), 2012 | original | PDF, CC BY-NC |
| [Essletzbichler2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Essletzbichler2014_Megabase-scale-deletion-using-CRISPR-Cas9-to-generate-a-fully-haploid.pdf) | [Megabase-scale deletion using CRISPR/Cas9 to generate a fully haploid human cell line](https://doi.org/10.1101/gr.177220.114) | Genome research, 2014 | resource | PDF, CC BY-NC |

</details>

### 38 Machine learning and foundation models

**Question.** When does a trained model really predict biology?

**Biology.** CTCF reads nineteen letters with eleven zinc fingers, about half of its places are bound at any moment, and nearly all matches of its pattern in the genome are never bound.

**Mathematics.** Counts of six-letter words and logistic regression with a ridge penalty; cross-entropy; AUROC against AUPRC when the classes are unbalanced; convolution and max pooling as a motif scan; the exact distribution of a profile score on random DNA; the paired bootstrap; learning curves.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Pitfalls and reporting | [Whalen2022](https://doi.org/10.1038/s41576-021-00434-9)\*, [Kapoor2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kapoor2023_Leakage-and-the-reproducibility-crisis-in-machine-learning-based-scien.pdf), [Walsh2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Walsh2021_DOME-recommendations-for-supervised-machine-learning-validation-in-bio.pdf) |
| Overview | [Eraslan2019](https://doi.org/10.1038/s41576-019-0122-6)\* |
| Sequence to function | [Zhou2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Zhou2015_Predicting-effects-of-noncoding-variants-with-deep-learning-based-sequ_from-PMC-XML.pdf), [Kelley2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kelley2016_Basset-learning-the-regulatory-code-of-the-accessible-genome-with-deep.pdf), [Avsec2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Avsec2021_Effective-gene-expression-prediction-from-sequence-by-integrating-long.pdf), [Ji2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Ji2021_DNABERT-pre-trained-Bidirectional-Encoder-Representations-from-Transfo.pdf) |
| Variant effect | [Cheng2023](https://doi.org/10.1126/science.adg7492)\*, [Poplin2018dv](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Poplin2018dv_A-universal-SNP-and-small-indel-variant-caller-using-deep-neural-netwo.pdf) |
| Protein models | [Lin2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Lin2023_Evolutionary-scale-prediction-of-atomic-level-protein-structure-with-a.pdf) |
| Cell models | [Lopez2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Lopez2018_Deep-generative-modeling-for-single-cell-transcriptomics.pdf), [Theodoris2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Theodoris2023_Transfer-learning-enables-predictions-in-network-biology_from-PMC-XML.pdf), [Cui2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Cui2024_scGPT-toward-building-a-foundation-model-for-single-cell-multi-omics-u.pdf) |
| Independent tests | [Kedzierska2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kedzierska2025_Zero-shot-evaluation-reveals-limitations-of-single-cell-foundation-mod.pdf), [AhlmannEltze2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/AhlmannEltze2025_Deep-learning-based-gene-perturbation-effect-prediction-does-not-yet-o.pdf) |
| Features and scanning | [Ghandi2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Ghandi2014_Enhanced-regulatory-sequence-prediction-using-gapped-k-mer-features.pdf), [Grant2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Grant2011_FIMO-scanning-for-occurrences-of-a-given-motif.pdf), [Rauluseviciute2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Rauluseviciute2024_JASPAR-2024-20th-anniversary-of-the-open-access-database-of-transcript.pdf) |
| Measures | [Saito2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Saito2015_The-precision-recall-plot-is-more-informative-than-the-ROC-plot-when-e.pdf) |
| The example data | [ENCODE2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/ENCODE2020_Expanded-encyclopaedias-of-DNA-elements-in-the-human-and-mouse-genomes.pdf), [Landt2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Landt2012_ChIP-seq-guidelines-and-practices-of-the-ENCODE-and-modENCODE-consorti.pdf), [Amemiya2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Amemiya2019_The-ENCODE-Blacklist-Identification-of-Problematic-Regions-of-the-Geno.pdf), [Hansen2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/27_hic_3d_genome/Hansen2020_CTCF-as-a-boundary-factor-for-cohesin-mediated-loop-extrusion-evidence.pdf) |

**Rules to teach**

- In zero-shot use, Geneformer and scGPT were in some cases outperformed by simpler methods ([Kedzierska2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kedzierska2025_Zero-shot-evaluation-reveals-limitations-of-single-cell-foundation-mod.pdf), checked)
- No tested deep model beat simple baselines for perturbation effects ([AhlmannEltze2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/AhlmannEltze2025_Deep-learning-based-gene-perturbation-effect-prediction-does-not-yet-o.pdf), checked)

**Figures to reuse**

- Kelley2016, Figure 1 (CC BY): Deep convolutional neural network (CNN) for DNA sequence analysis. Basset predicts the cell-specific ...
- Kelley2016, Figure 3 (CC BY): Basset initial convolutional layer discovers known and novel sequence motifs. (A) In the scatter plot, the ...
- Avsec2021, Figure 1 (CC BY): Enformer improves gene expression prediction in held-out genes by using a larger receptive field.a, Enformer ...
- AhlmannEltze2025, Figure 2 (CC BY): Single perturbation prediction.a, Beeswarm plot of the prediction errors for 134, 210 and 24 unseen single ...
- Kedzierska2025, Figure 1 (CC BY): Evaluation of the cell embedding space generated by the models. A Overview of the evaluation setup. We ...
- Kapoor2023, Figure 1 (CC BY): Survey of 22 papers that identify pitfalls in the adoption of ML methods across 17 fields, collectively ...
- Grant2011, Figure 1 (CC BY-NC): Using FIMO to identify candidate CTCF binding sites in the human genome. (A) Sample FIMO HTML output, showing ...
- Hansen2020, Figure 2 (CC BY): Overview of cohesin, CTCF, and loop extrusion. (a) Overview of mammalian cohesin and some of its regulatory ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `chipseq/ENCODE_CTCF-GM12878_ENCSR000DZN`: CTCF ChIP-seq, two replicates and input, chr20-22. Source: ENCODE ENCSR000DZN, control ENCSR000EYX. *on disk (93.6 MB)*

**Notes**

- The three lessons use the CTCF peaks of module 24 and the three chromosomes of the reference folder, so they need no data of their own.
- The peak file of ENCODE holds 44,217 peaks of the whole genome, of which 2,536 lie on chromosomes 20 to 22. That is a small training set, and the lessons say so rather than hiding it.
- Figure 1 of Kelley et al. 2016 was fetched for the module and is not used in a lesson. It is kept in the folder with the others.
- No deep network is trained anywhere in the module. The scpy image has no framework for it, and the point of the module is the comparison, not the fitting.

**To do**

- [ ] Fetch by hand: Whalen2022, Eraslan2019, Cheng2023
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `scpy`, module Dockerfile on top
- [x] Analysis: Three lessons. (a) a model that looks right: 2,536 CTCF peak windows of 150 bp against plain and GC matched negatives, 2,080 counts of six-letter words, AUROC 0.875 on a random split and 0.798 once the negatives are matched for GC content, GC alone 0.759 against the plain negatives, shuffled labels 0.522, five overlapping windows per peak giving 0.924 split at random against 0.890 kept together, and AUPRC falling from 0.795 to 0.214 as the test goes from one negative per positive to twenty. (b) what the model learned: the JASPAR profile MA0139.1 with 17.00 bits and the exact null distribution of its score, one motif score reaching AUROC 0.937 against 0.785 for all 2,080 words, 80.7 per cent of peak windows holding a match that sits 5 bp from the summit in the median, 12,360 matches on chromosome 22 of which 6.3 per cent are bound, and word weights that find the motif only as a group and are unstable one by one. (c) when someone else tests the model: seven models on one split with bootstrap intervals, boosted trees on words and motif at 0.952 beating the motif score by 0.015 with an interval of 0.009 to 0.021, learning curves still rising at 3,045 windows, and the published independent tests of Geneformer, scGPT and perturbation prediction.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 16 papers of module 38</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Whalen2022](https://doi.org/10.1038/s41576-021-00434-9)\* | [Navigating the pitfalls of applying machine learning in genomics](https://doi.org/10.1038/s41576-021-00434-9) | Nature reviews. Genetics, 2022 | guideline | no |
| [Avsec2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Avsec2021_Effective-gene-expression-prediction-from-sequence-by-integrating-long.pdf) | [Effective gene expression prediction from sequence by integrating long-range interactions](https://doi.org/10.1038/s41592-021-01252-x) | Nature methods, 2021 | original | PDF, CC BY |
| [Zhou2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Zhou2015_Predicting-effects-of-noncoding-variants-with-deep-learning-based-sequ_from-PMC-XML.pdf) | [Predicting effects of noncoding variants with deep learning-based sequence model](https://doi.org/10.1038/nmeth.3547) | Nature methods, 2015 | original | text PDF, no figures |
| [Kelley2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kelley2016_Basset-learning-the-regulatory-code-of-the-accessible-genome-with-deep.pdf) | [Basset: learning the regulatory code of the accessible genome with deep convolutional neural networks](https://doi.org/10.1101/gr.200535.115) | Genome research, 2016 | original | PDF, CC BY |
| [Ji2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Ji2021_DNABERT-pre-trained-Bidirectional-Encoder-Representations-from-Transfo.pdf) | [DNABERT: pre-trained Bidirectional Encoder Representations from Transformers model for DNA-language in genome](https://doi.org/10.1093/bioinformatics/btab083) | Bioinformatics (Oxford, England), 2021 | original | PDF |
| [Theodoris2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Theodoris2023_Transfer-learning-enables-predictions-in-network-biology_from-PMC-XML.pdf) | [Transfer learning enables predictions in network biology](https://doi.org/10.1038/s41586-023-06139-9) | Nature, 2023 | original | text PDF, no figures |
| [Cui2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Cui2024_scGPT-toward-building-a-foundation-model-for-single-cell-multi-omics-u.pdf) | [scGPT: toward building a foundation model for single-cell multi-omics using generative AI](https://doi.org/10.1038/s41592-024-02201-0) | Nature methods, 2024 | original | PDF |
| [Kedzierska2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kedzierska2025_Zero-shot-evaluation-reveals-limitations-of-single-cell-foundation-mod.pdf) | [Zero-shot evaluation reveals limitations of single-cell foundation models](https://doi.org/10.1186/s13059-025-03574-x) | Genome biology, 2025 | benchmark | PDF, CC BY |
| [AhlmannEltze2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/AhlmannEltze2025_Deep-learning-based-gene-perturbation-effect-prediction-does-not-yet-o.pdf) | [Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines](https://doi.org/10.1038/s41592-025-02772-6) | Nature methods, 2025 | benchmark | PDF, CC BY |
| [Eraslan2019](https://doi.org/10.1038/s41576-019-0122-6)\* | [Deep learning: new computational modelling techniques for genomics](https://doi.org/10.1038/s41576-019-0122-6) | Nature reviews. Genetics, 2019 | review | no |
| [Walsh2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Walsh2021_DOME-recommendations-for-supervised-machine-learning-validation-in-bio.pdf) | [DOME: recommendations for supervised machine learning validation in biology](https://doi.org/10.1038/s41592-021-01205-4) | Nature methods, 2021 | guideline | PDF |
| [Kapoor2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Kapoor2023_Leakage-and-the-reproducibility-crisis-in-machine-learning-based-scien.pdf) | [Leakage and the reproducibility crisis in machine-learning-based science](https://doi.org/10.1016/j.patter.2023.100804) | Patterns (New York, N.Y.), 2023 | guideline | PDF, CC BY |
| [Cheng2023](https://doi.org/10.1126/science.adg7492)\* | [Accurate proteome-wide missense variant effect prediction with AlphaMissense](https://doi.org/10.1126/science.adg7492) | Science (New York, N.Y.), 2023 | original | no |
| [Ghandi2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Ghandi2014_Enhanced-regulatory-sequence-prediction-using-gapped-k-mer-features.pdf) | [Enhanced regulatory sequence prediction using gapped k-mer features](https://doi.org/10.1371/journal.pcbi.1003711) | PLoS computational biology, 2014 | original | PDF, CC BY |
| [Saito2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Saito2015_The-precision-recall-plot-is-more-informative-than-the-ROC-plot-when-e.pdf) | [The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets](https://doi.org/10.1371/journal.pone.0118432) | PloS one, 2015 | guideline | PDF, CC BY |
| [Grant2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/38_machine_learning/Grant2011_FIMO-scanning-for-occurrences-of-a-given-motif.pdf) | [FIMO: scanning for occurrences of a given motif](https://doi.org/10.1093/bioinformatics/btr064) | Bioinformatics (Oxford, England), 2011 | original | PDF, CC BY-NC |

Stored with another module: [Poplin2018dv](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/05_germline_variants/Poplin2018dv_A-universal-SNP-and-small-indel-variant-caller-using-deep-neural-netwo.pdf), [Lopez2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/19_single_cell_rnaseq/Lopez2018_Deep-generative-modeling-for-single-cell-transcriptomics.pdf), [Lin2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Lin2023_Evolutionary-scale-prediction-of-atomic-level-protein-structure-with-a.pdf)

</details>

### 39 Viral genomics and viromes

**Question.** Which viruses are in this sample, including the ones nobody has named?

**Biology.** Viruses share no single gene, so there is no 16S for them. A phage can burst its host or paste itself into the chromosome as a prophage, and a prophage that has decayed is cryptic. Most viral sequence in a metagenome matches nothing known.

**Mathematics.** Marker profiles sorted by which class they are specific to; a neural branch and a tree branch combined by attention; a conditional random field over the genes of a contig; completeness as a length ratio to the closest complete genome, with an error table for confidence; precision, sensitivity and the Matthews correlation on an unbalanced problem; protein clusters and the Jaccard index; the L1 distance between tetranucleotide profiles.

**Workflow and its sources**

| Step | Papers |
|---|---|
| How a virus is recognised in a contig | [Camargo2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Camargo2024_Identification-of-mobile-genetic-elements-with-geNomad.pdf), [Guo2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Guo2021_VirSorter2-a-multi-classifier-expert-guided-approach-to-detect-diverse.pdf) |
| Is the piece a whole virus? | [Nayfach2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Nayfach2021_CheckV-assesses-the-quality-and-completeness-of-metagenome-assembled-v.pdf), [Roux2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Roux2019_Minimum-Information-about-an-Uncultivated-Virus-Genome-MIUViG.pdf) |
| Name it and group it | [BinJang2019](https://doi.org/10.1038/s41587-019-0100-8)\*, [Simmonds2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Simmonds2017_Consensus-statement-Virus-taxonomy-in-the-age-of-metagenomics.pdf), [Camargo2023](https://doi.org/10.1093/nar/gkac1037)\*, [Turner2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Turner2023_Abolishment-of-morphology-based-taxa-and-change-to-binomial-species-na.pdf) |
| Which host? | [Roux2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Roux2023_iPHoP-An-integrated-machine-learning-framework-to-maximize-host-predic.pdf) |
| Annotate a phage genome | [Bouras2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Bouras2023_Pharokka-a-fast-scalable-bacteriophage-annotation-tool.pdf) |
| Reference collections | [Nayfach2021gvd](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Nayfach2021gvd_Metagenomic-compendium-of-189-680-DNA-viruses-from-the-human-gut-micro.pdf) |
| Sample preparation decides the result | [ConceicaoNeto2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/ConceicaoNeto2015_Modular-approach-to-customise-sample-preparation-procedures-for-viral.pdf) |
| Benchmarks | [Ho2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Ho2023_Gauge-your-phage-benchmarking-of-bacteriophage-identification-tools-in.pdf), [Wu2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Wu2024_Benchmarking-bioinformatic-virus-identification-tools-using-real-world.pdf), [deVries2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/deVries2021_Benchmark-of-thirteen-bioinformatic-pipelines-for-metagenomic-virus-di.pdf), [Cook2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Cook2024_The-long-and-short-of-it-benchmarking-viromics-using-Illumina-Nanopore.pdf) |
| Remove the human reads first | [Forbes2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Forbes2025_Benchmarking-of-human-read-removal-strategies-for-viral-and-microbial.pdf) |
| What the cryptic prophages of E. coli still do | [Wang2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Wang2010_Cryptic-prophages-help-bacteria-cope-with-adverse-environments.pdf) |
| The genome the module runs on | [Blattner1997](https://doi.org/10.1126/science.277.5331.1453)\* |
| The tools underneath | [Hyatt2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Hyatt2010_Prodigal-prokaryotic-gene-recognition-and-translation-initiation-site.pdf), [Steinegger2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Steinegger2017_MMseqs2-enables-sensitive-protein-sequence-searching-for-the-analysis.pdf), [Buchfink2015](https://doi.org/10.1038/nmeth.3176)\*, [Laslett2004](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Laslett2004_ARAGORN-a-program-to-detect-tRNA-genes-and-tmRNA-genes-in-nucleotide-s.pdf), [Eddy2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/34_protein_sequence_and_structure/Eddy2011_Accelerated-Profile-HMM-Searches.pdf) |

**Rules to teach**

- Combining several identification tools raises the false-positive rate, it does not lower it ([Wu2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Wu2024_Benchmarking-bioinformatic-virus-identification-tools-using-real-world.pdf), checked)
- Report completeness and contamination for every viral genome, as for bacterial MAGs ([Nayfach2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Nayfach2021_CheckV-assesses-the-quality-and-completeness-of-metagenome-assembled-v.pdf), to check)
- A tool that recognises viruses by their genes cannot find a prophage that has lost its genes: four of the nine large prophages of E. coli K-12 were missed by geNomad and are also missed when given to it on their own ([Camargo2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Camargo2024_Identification-of-mobile-genetic-elements-with-geNomad.pdf), checked)
- Score host prediction at the genus or family level: on five known phages neither homology nor composition named E. coli itself ([Roux2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Roux2023_iPHoP-An-integrated-machine-learning-framework-to-maximize-host-predic.pdf), to check)

**Figures to reuse**

- Guo2021, Figure 2 (CC BY): Boxplot of different features across non-viral and viral groups. “Nonviral” includes bacteria and archaea, ...
- Camargo2024, Figure 1 (CC BY): A hybrid framework for identifying and annotating plasmids and viruses.a, geNomad processes user-provided ...
- Camargo2024, Figure 4 (CC BY): geNomad uses marker information to demarcate provirus boundaries.a, Provirus identification starts by ...
- Nayfach2021, Figure 1 (CC BY): A framework for assessing the quality of single-contig viral genomes.a–c, CheckV estimates the quality of ...
- Nayfach2021, Figure 3 (CC BY): Benchmarking completeness estimation for CheckV and existing tools.a–d, Benchmarking completeness for a mock ...
- Nayfach2021gvd, Figure 1 (CC BY): Thousands of high-quality viral genomes recovered from human gut metagenomes.a, Overview of viral discovery ...
- Nayfach2021gvd, Figure 2 (CC BY): Viral connections to human gut Bacteria and Archaea.a, Bar plots indicating the number of CRISPR spacers ...
- Roux2023, Figure 1 (CC BY): Comparison of different host prediction approaches on a single test dataset.(A) Total number of predictions ...
- Ho2023, Figure 2 (CC BY): Comparison of viral identification tools on artificial RefSeq contigs. Contigs were generated by randomly ...
- Wu2024, Figure 3 (CC BY): Percentage of contigs identified as viral in the viral (true positive rate, blue) and microbial (false ...

**Data**

- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*
- `viral/Ecoli-prophages-and-RefSeq-phages`: Prophages inside the E. coli K-12 genome, plus five known phage genomes as positive controls. Source: RefSeq, reuses the E. coli genome of module 04. *not fetched*
- `viral/geNomad-database-v1.9_zenodo-14886553`: Marker and classifier database that geNomad needs. 842 MB: ask first. Source: Zenodo 14886553. *not fetched*
- `viral/CheckV-database-v1.5_nersc`: Reference viral genomes and marker genes that CheckV needs. 1.7 GB. Source: CheckV release v1.5. *not fetched*
- `viral/Candidate-host-genomes_RefSeq`: Five finished bacterial genomes used as candidate hosts for phage host prediction. 6.8 MB. Source: RefSeq. *not fetched*

**Notes**

- The module uses the E. coli K-12 genome of module 04, five RefSeq phage genomes as positive controls, and five more finished bacterial genomes as candidate hosts. The two databases, geNomad 842 MB and CheckV 1.7 GB, are the only large downloads.
- Figures Guo2021:1 and Nayfach2021gvd fig 1 panel b were fetched and are not used in a lesson. They are kept in the folder with the others.
- The nine prophages of E. coli K-12 longer than 6 kb add up to 166,108 bp, the same 166 kb that Wang et al. 2010 deleted one by one.
- geNomad and CheckV are not in the Ho2023 or Wu2024 benchmarks: both benchmarks predate or exclude them, and the module says so instead of borrowing their numbers.

**To do**

- [ ] Fetch by hand: BinJang2019, Camargo2023, Blattner1997, Buchfink2015
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `viral`, module Dockerfile on top
- [x] Analysis: Three lessons. (a) which pieces are virus: geNomad on one FASTA holding the whole E. coli K-12 chromosome and five RefSeq phages, all five phages called virus at 0.9631 to 0.9837, five proviruses found, precision 0.8604 and sensitivity 0.5177 and MCC 0.6584 against the twelve annotated prophage regions, five of the nine large prophages found and the four missed carrying at most two virus-marker genes and no hallmark gene, and the conservative and relaxed presets giving exactly the same ten calls. (b) is the piece a whole virus: CheckV on those ten plus twenty pieces cut to known length, correlation 0.9977 and median unsigned error 0.52 points over 25 sequences with a known answer, 27 answers from the reference method and 2 marker-based lower bounds and 1 terminal repeat, T7 closed by a 160 bp direct repeat, and two proviruses still 52 and 38 per cent host. (c) naming, grouping and the host: taxonomy reaching the family only for T4 and T7 because the morphology-based families were abolished in 2022, 676 proteins in 616 clusters with lambda sharing 8 with DLP12 and T7 sharing nothing with anything, nine CRISPR spacers of E. coli K-12 matching none of the five phages, and homology and composition both right at the family level four times in five and never naming E. coli itself.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 21 papers of module 39</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Camargo2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Camargo2024_Identification-of-mobile-genetic-elements-with-geNomad.pdf) | [Identification of mobile genetic elements with geNomad](https://doi.org/10.1038/s41587-023-01953-y) | Nature biotechnology, 2024 | original | PDF, CC BY |
| [Guo2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Guo2021_VirSorter2-a-multi-classifier-expert-guided-approach-to-detect-diverse.pdf) | [VirSorter2: a multi-classifier, expert-guided approach to detect diverse DNA and RNA viruses](https://doi.org/10.1186/s40168-020-00990-y) | Microbiome, 2021 | original | PDF, CC BY |
| [Nayfach2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Nayfach2021_CheckV-assesses-the-quality-and-completeness-of-metagenome-assembled-v.pdf) | [CheckV assesses the quality and completeness of metagenome-assembled viral genomes](https://doi.org/10.1038/s41587-020-00774-7) | Nature biotechnology, 2021 | original | PDF, CC BY |
| [Nayfach2021gvd](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Nayfach2021gvd_Metagenomic-compendium-of-189-680-DNA-viruses-from-the-human-gut-micro.pdf) | [Metagenomic compendium of 189,680 DNA viruses from the human gut microbiome](https://doi.org/10.1038/s41564-021-00928-6) | Nature microbiology, 2021 | resource | PDF, CC BY |
| [BinJang2019](https://doi.org/10.1038/s41587-019-0100-8)\* | [Taxonomic assignment of uncultivated prokaryotic virus genomes is enabled by gene-sharing networks](https://doi.org/10.1038/s41587-019-0100-8) | Nature biotechnology, 2019 | original | no |
| [Roux2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Roux2023_iPHoP-An-integrated-machine-learning-framework-to-maximize-host-predic.pdf) | [iPHoP: An integrated machine learning framework to maximize host prediction for metagenome-derived viruses of archaea and bacteria](https://doi.org/10.1371/journal.pbio.3002083) | PLoS biology, 2023 | original | PDF, CC BY |
| [Bouras2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Bouras2023_Pharokka-a-fast-scalable-bacteriophage-annotation-tool.pdf) | [Pharokka: a fast scalable bacteriophage annotation tool](https://doi.org/10.1093/bioinformatics/btac776) | Bioinformatics (Oxford, England), 2023 | original | PDF, CC BY |
| [Camargo2023](https://doi.org/10.1093/nar/gkac1037)\* | [IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata](https://doi.org/10.1093/nar/gkac1037) | Nucleic acids research, 2023 | resource | no |
| [Simmonds2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Simmonds2017_Consensus-statement-Virus-taxonomy-in-the-age-of-metagenomics.pdf) | [Consensus statement: Virus taxonomy in the age of metagenomics](https://doi.org/10.1038/nrmicro.2016.177) | Nature reviews. Microbiology, 2017 | guideline | PDF |
| [Ho2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Ho2023_Gauge-your-phage-benchmarking-of-bacteriophage-identification-tools-in.pdf) | [Gauge your phage: benchmarking of bacteriophage identification tools in metagenomic sequencing data](https://doi.org/10.1186/s40168-023-01533-x) | Microbiome, 2023 | benchmark | PDF, CC BY |
| [Wu2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Wu2024_Benchmarking-bioinformatic-virus-identification-tools-using-real-world.pdf) | [Benchmarking bioinformatic virus identification tools using real-world metagenomic data across biomes](https://doi.org/10.1186/s13059-024-03236-4) | Genome biology, 2024 | benchmark | PDF, CC BY |
| [deVries2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/deVries2021_Benchmark-of-thirteen-bioinformatic-pipelines-for-metagenomic-virus-di.pdf) | [Benchmark of thirteen bioinformatic pipelines for metagenomic virus diagnostics using datasets from clinical samples](https://doi.org/10.1016/j.jcv.2021.104908) | Journal of clinical virology : the official publication of the Pan American Society for Clinical Virology, 2021 | benchmark | PDF |
| [Cook2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Cook2024_The-long-and-short-of-it-benchmarking-viromics-using-Illumina-Nanopore.pdf) | [The long and short of it: benchmarking viromics using Illumina, Nanopore and PacBio sequencing technologies](https://doi.org/10.1099/mgen.0.001198) | Microbial genomics, 2024 | benchmark | PDF, CC BY |
| [ConceicaoNeto2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/ConceicaoNeto2015_Modular-approach-to-customise-sample-preparation-procedures-for-viral.pdf) | [Modular approach to customise sample preparation procedures for viral metagenomics: a reproducible protocol for virome analysis](https://doi.org/10.1038/srep16532) | Scientific reports, 2015 | protocol | PDF |
| [Forbes2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Forbes2025_Benchmarking-of-human-read-removal-strategies-for-viral-and-microbial.pdf) | [Benchmarking of human read removal strategies for viral and microbial metagenomics](https://doi.org/10.1016/j.crmeth.2025.101218) | Cell reports methods, 2025 | benchmark | PDF, CC BY |
| [Wang2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Wang2010_Cryptic-prophages-help-bacteria-cope-with-adverse-environments.pdf) | [Cryptic prophages help bacteria cope with adverse environments](https://doi.org/10.1038/ncomms1146) | Nature communications, 2010 | background | PDF |
| [Blattner1997](https://doi.org/10.1126/science.277.5331.1453)\* | [The complete genome sequence of Escherichia coli K-12](https://doi.org/10.1126/science.277.5331.1453) | Science (New York, N.Y.), 1997 | background | no |
| [Laslett2004](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Laslett2004_ARAGORN-a-program-to-detect-tRNA-genes-and-tmRNA-genes-in-nucleotide-s.pdf) | [ARAGORN, a program to detect tRNA genes and tmRNA genes in nucleotide sequences](https://doi.org/10.1093/nar/gkh152) | Nucleic acids research, 2004 | original | PDF |
| [Roux2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Roux2019_Minimum-Information-about-an-Uncultivated-Virus-Genome-MIUViG.pdf) | [Minimum Information about an Uncultivated Virus Genome (MIUViG)](https://doi.org/10.1038/nbt.4306) | Nature biotechnology, 2019 | standard | PDF, CC BY |
| [Buchfink2015](https://doi.org/10.1038/nmeth.3176)\* | [Fast and sensitive protein alignment using DIAMOND](https://doi.org/10.1038/nmeth.3176) | Nature methods, 2015 | original | no |
| [Turner2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/39_viral_genomics_and_viromes/Turner2023_Abolishment-of-morphology-based-taxa-and-change-to-binomial-species-na.pdf) | [Abolishment of morphology-based taxa and change to binomial species names: 2022 taxonomy update of the ICTV bacterial viruses subcommittee](https://doi.org/10.1007/s00705-022-05694-2) | Archives of virology, 2023 | standard | PDF, CC BY |

</details>

### 40 Nanopore sequencing

**Question.** What can a nanopore read that short reads cannot, and how far can we trust it?

**Biology.** DNA pulled through a protein pore by a motor that ratchets it one base at a time; the current depends on several bases at once, so the letter is never read alone. One read is one molecule, so an error in a read is not an error in the sample. The errors are not spread evenly: they gather in runs of the same letter and at the motifs a bacterium methylates. A read long enough to cross a repeat tells an assembler which copy is which, and sequence that is in the sample but not in the reference has nowhere to map at all.

**Mathematics.** Phred quality, and why the mean of the Q values of a read is not the quality of that read; read identity from the CIGAR, and the gap between claimed and achieved quality; error rates per aligned base split into mismatch, insertion and deletion; the consensus as a majority vote, and the quality value of what it produces; a repeat graph, and the number of reads expected to span a repeat of length R; recurrent models over a pile of reads, for polishing and for variant calling.

**Workflow and its sources**

| Step | Papers |
|---|---|
| What a nanopore run looks like, and how long the reads are | [Jain2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Jain2016_The-Oxford-Nanopore-MinION-delivery-of-nanopore-sequencing-to-the-geno.pdf), [Rang2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Rang2018_From-squiggle-to-basepair-computational-approaches-for-improving-nanop.pdf) |
| Basecalling, and how good it is | [Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf), [PagesGallego2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/PagesGallego2023_Comprehensive-benchmark-and-architectural-analysis-of-deep-learning-mo.pdf) |
| Where the errors sit: runs of one letter, and methylated motifs | [Rang2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Rang2018_From-squiggle-to-basepair-computational-approaches-for-improving-nanop.pdf), [Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf) |
| Variants from long reads | [Zheng2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Zheng2022_Symphonizing-pileup-and-full-alignment-for-deep-learning-based-long-re.pdf), [Hall2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Hall2024_Benchmarking-reveals-superiority-of-deep-learning-variant-callers-on-b.pdf) |
| Quinolone resistance, and what one letter does | [Hooper2015](https://doi.org/10.1111/nyas.12830)\*, [Sokurenko2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Sokurenko2026_Fluoroquinolone-resistance-without-fluoroquinolone-use-the-genie-is-tr.pdf) |
| Assembly from nanopore reads alone | [Kolmogorov2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Kolmogorov2019_Assembly-of-long-error-prone-reads-using-repeat-graphs.pdf), [Koren2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Koren2024_Gapless-assembly-of-complete-human-and-plant-chromosomes-using-only-na.pdf) |
| Polishing a consensus | [Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf), [Amarasinghe2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Amarasinghe2020_Opportunities-and-challenges-in-long-read-sequencing-data-analysis.pdf) |
| Judging an assembly | [Rhie2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Rhie2020_Merqury-reference-free-quality-completeness-and-phasing-assessment-for.pdf) |
| Modified bases from the signal | [Simpson2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Simpson2017_Detecting-DNA-cytosine-methylation-using-nanopore-sequencing.pdf), [Flusberg2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Flusberg2010_Direct-detection-of-DNA-methylation-during-single-molecule-real-time-s.pdf) |
| Which methylation caller | [Liu2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Liu2021_DNA-methylation-calling-tools-for-Oxford-Nanopore-sequencing-a-survey.pdf), [Yuen2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Yuen2021_Systematic-benchmarking-of-tools-for-CpG-methylation-detection-from-na.pdf), [Kulkarni2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Kulkarni2026_Comprehensive-benchmarking-of-tools-for-nanopore-based-detection-of-DN.pdf) |
| Direct RNA | [Garalde2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Garalde2018_Highly-parallel-direct-RNA-sequencing-on-an-array-of-nanopores.pdf), [Workman2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Workman2019_Nanopore-native-RNA-sequencing-of-a-human-poly-A-transcriptome.pdf), [Chen2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Chen2025_A-systematic-benchmark-of-Nanopore-long-read-RNA-sequencing-for-transc.pdf) |
| The human genome by long reads | [Jain2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Jain2018_Nanopore-sequencing-and-assembly-of-a-human-genome-with-ultra-long-rea.pdf), [Logsdon2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Logsdon2020_Long-read-human-genome-sequencing-and-its-applications_from-PMC-XML.pdf) |
| The tools underneath | [Li2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2018_Minimap2-pairwise-alignment-for-nucleotide-sequences.pdf), [Danecek2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Danecek2021_Twelve-years-of-SAMtools-and-BCFtools.pdf), [Blattner1997](https://doi.org/10.1126/science.277.5331.1453)\* |

**Rules to teach**

- State the basecalling model and its version, because the same reads give a different answer under a different one ([Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf), to check)
- Say which Clair3 model was used: on one alignment the general model passed 106 variants and the bacteria-finetuned model 187 ([Hall2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Hall2024_Benchmarking-reveals-superiority-of-deep-learning-variant-callers-on-b.pdf), to check)
- The errors are not spread evenly: 4.95 per cent of positions hold 20.7 per cent of them, and the indel rate climbs from 2.7 per cent in a lone base to 23.2 per cent in a run of nine ([Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf), checked)
- Most indel calls from a long-read caller sit in a run of the same letter: 85.9 per cent for the general model and 95.3 per cent for the finetuned one, and dropping them leaves 33 and 25 calls ([Hall2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Hall2024_Benchmarking-reveals-superiority-of-deep-learning-variant-callers-on-b.pdf), checked)
- Depth helps the consensus far more than it helps a read: at 44x a read of median quality 14 becomes a consensus of QV 34.9, which is 123 times fewer errors ([Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf), checked)
- An assembly finds what mapping cannot: a copy of IS1 777 bases long inside dgcJ, which the caller never reported, and a plasmid of 85,315 bases holding 1,118 of the 5,193 reads the reference could not place ([Koren2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Koren2024_Gapless-assembly-of-complete-human-and-plant-chromosomes-using-only-na.pdf), checked)

**Figures to reuse**

- Jain2016, Figure 1 (CC BY): Data for a 2D read of a full-length λ phage dsDNA from the MinION nanopore sequencer. a Steps in DNA ...
- Rang2018, Figure 2 (CC BY): Overview of MinION nanopore sequencing. The left panel shows sources of errors during MinION sequencing and ...
- Rang2018, Figure 3 (CC BY): Schematic overview of the algorithms underlying nanopore base callers. a Nanocall uses a Hidden Markov Model ...
- Wick2019, Figure 1 (CC BY): Read accuracy, consensus accuracy and speed performance for each basecaller version, plotted against the ...
- Wick2019, Figure 3 (CC BY): Consensus errors per basecaller for the K. pneumoniae benchmarking set, broken down by type. Dcm refers to ...
- Wick2019, Figure 4 (CC BY): Consensus accuracy before (red) and after Nanopolish (blue) for the assemblies of K. pneumoniae benchmarking ...
- Amarasinghe2020, Figure 2 (CC BY): Paradigms of error correction (a) and polishing (b). Errors in long reads and assembly are denoted by red ...
- Hall2024, Figure 1 (CC BY): Median alignment-based read identity (x-axis) for each sample (points) stratified by basecalling model ...
- Hall2024, Figure 2 (CC BY): The highest F1 score for each sample (points), stratified by basecalling model (colours), variant type ...
- Hall2024, Figure 5 (CC BY): Clair3 sup model recall (y-axis) at the highest F1 score for each sample (x-axis), stratified by variant type ...
- Koren2024, Figure 2 (CC BY-NC): Duplex data from ONT is accurate and long. A comparison of human HG002 sequencing read length and quality for ...
- Koren2024, Figure 3 (CC BY-NC): ONT-only assemblies accurately resolve centromeric arrays for both haplotypes. The figure shows StainedGlass ...

**Data**

- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*
- `nanopore/Ecoli-K12-ONT_ERR14686181`: E. coli K-12, a ciprofloxacin-resistant mutant, on a MinION, about 57,000 reads, 206 Mb. Source: ENA ERR14686181 (PRJEB86481). *not fetched*

**Notes**

- The module uses one MinION run of E. coli K-12, ENA ERR14686181, 57,437 reads and 206,232,451 bases, which is 44.4x of the 4,641,652 base genome. The sample is labelled a ciprofloxacin-resistant mutant, and the lessons find the change that makes it one without being told where to look. The reference and its annotation are the same files module 04 uses.
- Methylation from the nanopore signal is listed here as part of the field, but no lesson in this module does it. Module 49 does, with data of its own, because these reads were basecalled without modified-base tags.
- Figure PagesGallego2023:1 was fetched and is not used in a lesson. It is kept in the folder with the others.
- No open-access figure was found for the mechanism of quinolone resistance, so lesson 40b tells it in prose and cites Hooper and Jacoby 2015.

**To do**

- [ ] Fetch by hand: Hooper2015
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `nanopore`, module Dockerfile on top
- [x] Analysis: Three lessons. (a) one long read: 57,437 reads, N50 7,938 and longest 72,300, median read quality 13.72 against a median identity of 0.9602, the mean of the Q values of one read overstating its quality by four times, 4.829 per cent of aligned bases wrong split into 1.733 mismatch and 1.072 insertion and 2.024 deletion, the indel rate rising from 0.0273 in a lone base to 0.2324 in a run of nine, the Dcm motif CCWGG carrying 1.6 to 1.7 times the error of its control at two positions, 4.95 per cent of positions holding 20.7 per cent of the errors, and all seven ribosomal operons and all fifty mobile elements crossed end to end by 13 to 24 reads. (b) from many wrong reads to one right answer: samtools consensus at 5x, 10x, 20x and 44x giving QV 20.06, 29.11, 34.00 and 34.90, 68.4 per cent of the remaining wrong positions in a run of four or more, Clair3 with two models giving 106 and 187 passing calls of which 85.9 and 95.3 per cent of the indels sit in a run of five or more, gyrA D87Y found at quality 36 and 17 with all 44 reads carrying it and found again at 10x and 20x, sixteen single-letter calls in fimA at allele fractions 0.11 to 0.94 explained by eighteen reads carrying a deletion of about 427 bases, and sixteen reads carrying an insertion of about 772 bases at 1,873,031 that the caller never reported. (c) a genome from nanopore reads alone: Flye in 133 seconds giving two closed circles of 4,642,018 and 85,315 bases, QV 37.08 against the parent genome and 38.26 after medaka with 214 of the 216 repairs being missing bases put back, every ribosomal operon found as often in the assembly as in the real genome, 777 bases inserted in dgcJ matching seven annotated IS1 elements, 534 bases of fimA reduced to 88, two prophage stretches different rather than missing, a plasmid of 85,315 bases at 47.58 per cent GC holding 1,118 of the unmapped reads, and 10x giving 21 pieces at QV 28.26 against 20x giving 7 at 34.99.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 17 papers of module 40</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf) | [Performance of neural network basecalling tools for Oxford Nanopore sequencing](https://doi.org/10.1186/s13059-019-1727-y) | Genome biology, 2019 | benchmark | PDF, CC BY |
| [PagesGallego2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/PagesGallego2023_Comprehensive-benchmark-and-architectural-analysis-of-deep-learning-mo.pdf) | [Comprehensive benchmark and architectural analysis of deep learning models for nanopore sequencing basecalling](https://doi.org/10.1186/s13059-023-02903-2) | Genome biology, 2023 | benchmark | PDF, CC BY |
| [Simpson2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Simpson2017_Detecting-DNA-cytosine-methylation-using-nanopore-sequencing.pdf) | [Detecting DNA cytosine methylation using nanopore sequencing](https://doi.org/10.1038/nmeth.4184) | Nature methods, 2017 | original | PDF |
| [Liu2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Liu2021_DNA-methylation-calling-tools-for-Oxford-Nanopore-sequencing-a-survey.pdf) | [DNA methylation-calling tools for Oxford Nanopore sequencing: a survey and human epigenome-wide evaluation](https://doi.org/10.1186/s13059-021-02510-z) | Genome biology, 2021 | benchmark | PDF, CC BY |
| [Yuen2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Yuen2021_Systematic-benchmarking-of-tools-for-CpG-methylation-detection-from-na.pdf) | [Systematic benchmarking of tools for CpG methylation detection from nanopore sequencing](https://doi.org/10.1038/s41467-021-23778-6) | Nature communications, 2021 | benchmark | PDF, CC BY |
| [Kulkarni2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Kulkarni2026_Comprehensive-benchmarking-of-tools-for-nanopore-based-detection-of-DN.pdf) | [Comprehensive benchmarking of tools for nanopore-based detection of DNA methylation](https://doi.org/10.1038/s41467-026-75183-6) | Nature communications, 2026 | benchmark | PDF, CC BY |
| [Garalde2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Garalde2018_Highly-parallel-direct-RNA-sequencing-on-an-array-of-nanopores.pdf) | [Highly parallel direct RNA sequencing on an array of nanopores](https://doi.org/10.1038/nmeth.4577) | Nature methods, 2018 | original | PDF |
| [Workman2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Workman2019_Nanopore-native-RNA-sequencing-of-a-human-poly-A-transcriptome.pdf) | [Nanopore native RNA sequencing of a human poly(A) transcriptome](https://doi.org/10.1038/s41592-019-0617-2) | Nature methods, 2019 | original | PDF |
| [Chen2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Chen2025_A-systematic-benchmark-of-Nanopore-long-read-RNA-sequencing-for-transc.pdf) | [A systematic benchmark of Nanopore long-read RNA sequencing for transcript-level analysis in human cell lines](https://doi.org/10.1038/s41592-025-02623-4) | Nature methods, 2025 | benchmark | PDF, CC BY |
| [Zheng2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Zheng2022_Symphonizing-pileup-and-full-alignment-for-deep-learning-based-long-re.pdf) | [Symphonizing pileup and full-alignment for deep learning-based long-read variant calling](https://doi.org/10.1038/s43588-022-00387-x) | Nature computational science, 2022 | original | PDF |
| [Hall2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Hall2024_Benchmarking-reveals-superiority-of-deep-learning-variant-callers-on-b.pdf) | [Benchmarking reveals superiority of deep learning variant callers on bacterial nanopore sequence data](https://doi.org/10.7554/elife.98300) | eLife, 2024 | benchmark | PDF, CC BY |
| [Koren2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Koren2024_Gapless-assembly-of-complete-human-and-plant-chromosomes-using-only-na.pdf) | [Gapless assembly of complete human and plant chromosomes using only nanopore sequencing](https://doi.org/10.1101/gr.279334.124) | Genome research, 2024 | original | PDF, CC BY-NC |
| [Jain2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Jain2016_The-Oxford-Nanopore-MinION-delivery-of-nanopore-sequencing-to-the-geno.pdf) | [The Oxford Nanopore MinION: delivery of nanopore sequencing to the genomics community](https://doi.org/10.1186/s13059-016-1103-0) | Genome biology, 2016 | review | PDF, CC BY |
| [Rang2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Rang2018_From-squiggle-to-basepair-computational-approaches-for-improving-nanop.pdf) | [From squiggle to basepair: computational approaches for improving nanopore sequencing read accuracy](https://doi.org/10.1186/s13059-018-1462-9) | Genome biology, 2018 | review | PDF, CC BY |
| [Amarasinghe2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Amarasinghe2020_Opportunities-and-challenges-in-long-read-sequencing-data-analysis.pdf) | [Opportunities and challenges in long-read sequencing data analysis](https://doi.org/10.1186/s13059-020-1935-5) | Genome biology, 2020 | review | PDF, CC BY |
| [Sokurenko2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Sokurenko2026_Fluoroquinolone-resistance-without-fluoroquinolone-use-the-genie-is-tr.pdf) | [Fluoroquinolone resistance without fluoroquinolone use; the genie is truly out of the bottle](https://doi.org/10.3389/fmicb.2026.1842637) | Frontiers in microbiology, 2026 | review | PDF, CC BY |
| [Hooper2015](https://doi.org/10.1111/nyas.12830)\* | [Mechanisms of drug resistance: quinolone resistance](https://doi.org/10.1111/nyas.12830) | Annals of the New York Academy of Sciences, 2015 | review | no |

</details>

### 41 PacBio HiFi sequencing

**Question.** How does reading the same molecule many times make a long read accurate, and what does that buy downstream?

**Biology.** The library is a closed circle, because the two adapters are hairpins. One polymerase in one well holds that circle and copies round it, so the same insert is read again and again, and each time round is a pass. One pass is worse than a nanopore read; the consensus of many passes is far better than one. The insert has to be short enough for the polymerase to go round it many times, which is why HiFi reads stop near 20 kilobases while nanopore reads do not. The kinetics of the polymerase also carry the modified bases, in the timing rather than in the letters.

**Mathematics.** The consensus of n independent passes as a binomial tail, and the quality it reaches; the number of passes as polymerase read length divided by insert length; Phred quality taken over error probabilities and not over Q values; read identity from the CIGAR; the quality value of an assembly from a reference, and from the k-mers of short reads with no reference at all; k-mer completeness; the depth at which a read is expected to span a repeat.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Circular consensus, and what it gives | [Wenger2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Wenger2019_Accurate-circular-consensus-long-read-sequencing-improves-variant-dete.pdf), [Hon2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Hon2020_Highly-accurate-long-read-HiFi-sequencing-data-for-five-complex-genome.pdf) |
| CLR and CCS, and where HiFi is used | [Wang2025hifi](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Wang2025hifi_Long-and-Accurate-How-HiFi-Sequencing-is-Transforming-Genomics.pdf) |
| Better consensus by deep learning | [Baid2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Baid2023_DeepConsensus-improves-the-accuracy-of-sequences-with-a-gap-aware-sequ.pdf) |
| Assembly with HiFi | [Cheng2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Cheng2021_Haplotype-resolved-de-novo-assembly-using-phased-assembly-graphs-with.pdf), [Nurk2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Nurk2022_The-complete-sequence-of-a-human-genome.pdf) |
| Judging an assembly without a reference | [Rhie2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Rhie2020_Merqury-reference-free-quality-completeness-and-phasing-assessment-for.pdf) |
| Methylation from the polymerase | [Flusberg2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Flusberg2010_Direct-detection-of-DNA-methylation-during-single-molecule-real-time-s.pdf), [Ni2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Ni2023_DNA-5-methylcytosine-detection-and-methylation-phasing-using-PacBio-ci.pdf), [Amarasinghe2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Amarasinghe2020_Opportunities-and-challenges-in-long-read-sequencing-data-analysis.pdf) |
| Full-length transcripts | [Shi2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Shi2023_High-throughput-and-high-accuracy-single-cell-RNA-isoform-analysis-usi.pdf), [Guizard2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Guizard2023_nf-core-isoseq-simple-gene-and-isoform-annotation-with-PacBio-Iso-Seq.pdf) |
| Gene prediction on a finished genome | [Hyatt2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/09_genome_annotation/Hyatt2010_Prodigal-prokaryotic-gene-recognition-and-translation-initiation-site.pdf) |
| The tools underneath | [Li2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/04_sequence_alignment/Li2018_Minimap2-pairwise-alignment-for-nucleotide-sequences.pdf), [Blattner1997](https://doi.org/10.1126/science.277.5331.1453)\* |

**Rules to teach**

- HiFi quality rises with the number of passes: report the pass distribution, not only the mean quality ([Wenger2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Wenger2019_Accurate-circular-consensus-long-read-sequencing-improves-variant-dete.pdf), to check)
- Judge an assembly twice, once against a reference and once from the k-mers of independent reads, and say which k-mers were counted as solid ([Rhie2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Rhie2020_Merqury-reference-free-quality-completeness-and-phasing-assessment-for.pdf), to check)
- A read quality must be taken over the error probabilities: on these reads the mean of the Q values gives a median of 76.35 where the right calculation gives 30.00 ([Wenger2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Wenger2019_Accurate-circular-consensus-long-read-sequencing-improves-variant-dete.pdf), checked)
- The errors that survive the consensus are the ones the passes share: 96 per cent of what is left is an indel, and the indel rate climbs from 0.0010 at a lone base to 0.0267 in a run of nine ([Wick2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Wick2019_Performance-of-neural-network-basecalling-tools-for-Oxford-Nanopore-se.pdf), checked)
- A longer insert is a worse read, because it gets fewer passes: reads under 12 kb claim Q33.3 and reads over 16 kb claim Q28.6 in the same run ([Wenger2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/02_sequencing_technologies/Wenger2019_Accurate-circular-consensus-long-read-sequencing-improves-variant-dete.pdf), checked)
- At 20x these reads give the finished chromosome, and every one of the four differences from the published genome is a real difference of the strain, not an error ([Cheng2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/08_genome_assembly/Cheng2021_Haplotype-resolved-de-novo-assembly-using-phased-assembly-graphs-with.pdf), checked)

**Figures to reuse**

- Wang2025hifi, Figure 1 (CC BY): PacBio HiFi sequencing modesThe PacBio platform produces long reads with two types of sequencing modes: CLR ...
- Amarasinghe2020, Figure 3 (CC BY): Methods to detect base modifications in long-read sequencing. Base modifications can be inferred from their ...
- Nurk2022, Figure 2 (CC BY): High-resolution assembly string graph of the CHM13 genome.(A) Bandage (60) visualization, where nodes ...
- Rhie2020, Figure 1 (CC BY): Merqury copy number spectrum plots for haploid and diploid assemblies of an Arabidopsis thaliana F1 hybrid ...

**Data**

- `long_and_short_read_genomics/Wenger2019_Ecoli-K12-HiFi_SRR10971019`: E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514. Source: SRA SRR10971019 (PRJNA603343). *not fetched*
- `long_and_short_read_genomics/Ecoli-K12-Illumina_DRR171217`: E. coli K-12, Illumina MiSeq paired reads, complete run. Source: SRA DRR171217. *not fetched*
- `reference/Ecoli-K12-MG1655_GCF_000005845.2`: Reference genome, proteins and annotation of E. coli K-12 MG1655. Source: RefSeq GCF_000005845.2. *not fetched*

**Notes**

- The module uses the first 24,000 reads of SRR10971019, from Wenger et al. 2019: E. coli K-12 MG1655 on a Sequel II, 349,523,318 bases and 75.3x. Module 08 assembled the same file. The Illumina reads of DRR171217, also from module 08, are used only to judge the assembly without a reference.
- The file at the archive is named SRR10971019_subreads.fastq.gz, but it holds finished circular consensus reads. Lesson 41a checks this from the data: the lowest read quality in the file is exactly Q20, which is the HiFi cut-off, and the median read achieves 99.88 per cent identity. Raw passes reach neither.
- The archive copy carries no pass count, so the pass effect is measured through read length instead. With the instrument BAM the np tag gives it directly.
- Figures Hon2020:1, Hon2020:2, Hon2020:3 and Wang2025hifi:4 were fetched and are not used in a lesson. They are kept in the folder with the others.
- Three of the four differences from the reference found in module 40, in a ciprofloxacin-resistant mutant sequenced on a nanopore in another laboratory, are found again here in an unrelated culture: the IS1 in dgcJ, the insertion near 1,097,159 and the deletion near 4,296,270. The fimA deletion of module 40 is absent here.

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `assembly`, module Dockerfile on top
- [x] Analysis: Two lessons. (a) one molecule read many times: 24,000 reads of median length 14,305 at 75.3x, all of them mapping, median read identity 0.9988 against a claimed median of exactly Q30.00, the mean of the Q values giving a median of 76.35 instead, mismatch 0.0105 and insertion 0.1354 and deletion 0.1041 per cent of aligned bases against the nanopore figures of 1.733 and 1.072 and 2.024, Spearman 0.944 between claimed quality and achieved identity, claimed quality falling from 33.28 to 28.57 as read length rises from under 12 kb to over 16 kb, 88.76 per cent of positions with no error in any read, 2.93 per cent of positions holding half the errors with 63.5 per cent of those in a run of three or more, the indel rate rising from 0.0010 to 0.0267 between a lone base and a run of nine, the Dam motif GATC carrying 3.25 and 3.46 times the error of positions with the same run length while the Dcm motif cannot be separated from its context, and three places where every spanning read disagrees with the reference. (b) the genome that falls out: hifiasm in about three minutes giving one circular piece of 4,642,499 bases, 4 wrong letters and no short indel against the reference for QV 60.65, all four of those letters being real differences of the strain, three long differences matching the ones module 40 found, QV 56.57 and completeness 99.53 per cent from the k-mers of independent short reads with no reference, every ribosomal operon found as often as in the real genome, 4,319 predicted proteins against the reference's 4,319 with 4,309 of identical length, and 20x giving the same final answer as 76x while 10x gives three pieces and 5x gives 43.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 7 papers of module 41</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Baid2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Baid2023_DeepConsensus-improves-the-accuracy-of-sequences-with-a-gap-aware-sequ.pdf) | [DeepConsensus improves the accuracy of sequences with a gap-aware sequence transformer](https://doi.org/10.1038/s41587-022-01435-7) | Nature biotechnology, 2023 | original | PDF |
| [Flusberg2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Flusberg2010_Direct-detection-of-DNA-methylation-during-single-molecule-real-time-s.pdf) | [Direct detection of DNA methylation during single-molecule, real-time sequencing](https://doi.org/10.1038/nmeth.1459) | Nature methods, 2010 | original | PDF |
| [Ni2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Ni2023_DNA-5-methylcytosine-detection-and-methylation-phasing-using-PacBio-ci.pdf) | [DNA 5-methylcytosine detection and methylation phasing using PacBio circular consensus sequencing](https://doi.org/10.1038/s41467-023-39784-9) | Nature communications, 2023 | original | PDF, CC BY |
| [Shi2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Shi2023_High-throughput-and-high-accuracy-single-cell-RNA-isoform-analysis-usi.pdf) | [High-throughput and high-accuracy single-cell RNA isoform analysis using PacBio circular consensus sequencing](https://doi.org/10.1038/s41467-023-38324-9) | Nature communications, 2023 | original | PDF, CC BY |
| [Guizard2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Guizard2023_nf-core-isoseq-simple-gene-and-isoform-annotation-with-PacBio-Iso-Seq.pdf) | [nf-core/isoseq: simple gene and isoform annotation with PacBio Iso-Seq long-read sequencing](https://doi.org/10.1093/bioinformatics/btad150) | Bioinformatics (Oxford, England), 2023 | original | PDF, CC BY |
| [Hon2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Hon2020_Highly-accurate-long-read-HiFi-sequencing-data-for-five-complex-genome.pdf) | [Highly accurate long-read HiFi sequencing data for five complex genomes](https://doi.org/10.1038/s41597-020-00743-4) | Scientific data, 2020 | resource | PDF, CC BY |
| [Wang2025hifi](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/41_pacbio_hifi_sequencing/Wang2025hifi_Long-and-Accurate-How-HiFi-Sequencing-is-Transforming-Genomics.pdf) | [Long and Accurate: How HiFi Sequencing is Transforming Genomics](https://doi.org/10.1093/gpbjnl/qzaf003) | Genomics, proteomics & bioinformatics, 2025 | review | PDF, CC BY |

</details>

### 42 Multiplexing and demultiplexing

**Question.** Many samples share one run. How do reads find their sample, when do they go wrong, and what does that do to the answer?

**Biology.** A sequencing library is the sample's DNA with an adapter at each end, and the index is a short sequence inside the adapter. It is read as a separate short read, which keeps phasing out of it and lets it be skipped. Two things move a read to the wrong sample, and they have nothing in common. A sequencing error in the index read is a damaged index, and a well separated barcode set survives it. Index hopping is a correct reading of the wrong index, put there by a free adapter extended during exclusion amplification on a patterned flow cell, and no barcode design and no quality filter can see it.

**Mathematics.** Hamming distance between barcodes, the number of errors a minimum distance corrects, and the binomial probability of that many errors; the hopping rate as a probability and the foreign share h(1-f) it leaves in each file; the expected number of reads that survive unique dual indexing in the wrong sample; estimating the hopping rate from the off-diagonal cells of the index table, and the bias of the quick estimator; the count matrix as C times a mixing matrix, and the closed-form inverse of that matrix.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Why an index is read on its own, and why two are better than one | [Kircher2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Kircher2012_Double-indexing-overcomes-inaccuracies-in-multiplex-sequencing-on-the.pdf) |
| Designing a barcode set, and what its minimum distance buys | [Kircher2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Kircher2012_Double-indexing-overcomes-inaccuracies-in-multiplex-sequencing-on-the.pdf) |
| Index hopping and how to stop it | [Sinha2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Sinha2017_Index-switching-causes-spreading-of-signal-among-multiplexed-samples-i.pdf), [Costello2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Costello2018_Characterization-and-remediation-of-sample-index-swaps-by-non-redundan.pdf) |
| Measuring the hopping rate from the run itself | [Kircher2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Kircher2012_Double-indexing-overcomes-inaccuracies-in-multiplex-sequencing-on-the.pdf), [Costello2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Costello2018_Characterization-and-remediation-of-sample-index-swaps-by-non-redundan.pdf) |
| What it does to a count matrix and a fold change | [vanderValk2020](https://doi.org/)\*, [Sinha2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Sinha2017_Index-switching-causes-spreading-of-signal-among-multiplexed-samples-i.pdf) |
| Correcting it afterwards | [Larsson2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Larsson2018_Computational-correction-of-index-switching-in-multiplexed-sequencing.pdf), [Farouni2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Farouni2020_Model-based-analysis-of-sample-index-hopping-reveals-its-widespread-ar.pdf) |
| Other platforms, other error patterns | [Simmons2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Simmons2023_Mostly-natural-sequencing-by-synthesis-for-scRNA-seq-using-Ultima-sequ.pdf), [Carroll2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Carroll2025_Accurate-human-genome-analysis-with-element-avidity-sequencing.pdf) |

**Rules to teach**

- Unique dual indexes let hopped reads be thrown away; combinatorial indexes do not: at a 2 per cent rate the same reads and the same hops leave 0.006 per cent in the wrong file with unique indexes and 2.27 per cent with combinatorial ones ([Costello2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Costello2018_Characterization-and-remediation-of-sample-index-swaps-by-non-redundan.pdf), checked)
- A sequencing error in the index read costs reads and never costs correctness, as long as the set is well separated: 5,773 reads undetermined, 0 in the wrong sample, and a set at distance 1 puts 274 in the wrong sample from the same errors ([Kircher2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Kircher2012_Double-indexing-overcomes-inaccuracies-in-multiplex-sequencing-on-the.pdf), checked)
- A quality filter on the index read cannot see a hopped read: the mean lowest index quality is 31.78 for hopped reads and 31.75 for the rest, and a cutoff of 30 removes them at the same rate as everything else ([Costello2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Costello2018_Characterization-and-remediation-of-sample-index-swaps-by-non-redundan.pdf), checked)
- The hopping rate can be read off the run with no special experiment: the 30 off-diagonal cells of the index table give 0.00993 against a true 0.01, and the quick estimate of half the off-diagonal share is low by exactly the factor 1 minus the sum of squared library shares ([Costello2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Costello2018_Characterization-and-remediation-of-sample-index-swaps-by-non-redundan.pdf), checked)
- At realistic rates an ordinary fold change between two very different tissues barely moves, and the genes that are silent in one group are the ones that are damaged ([Costello2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Costello2018_Characterization-and-remediation-of-sample-index-swaps-by-non-redundan.pdf), checked)

**Figures to reuse**

- Kircher2012, Figure 1 (CC BY-NC): (A) Regular Illumina multiplex library design. The grafting sequences (P5 and P7) are used for template ...
- Kircher2012, Figure 2 (CC BY-NC): Changes in the fraction of false (blue) and correct (red) index pairs when applying two different types of ...
- Farouni2020, Figure 1 (CC BY): A model for sample index hopping.a A schematic representation of sample index hopping. b A toy example ...
- Costello2018, Figure 2 (CC BY): Contamination for single versus dual indexed pooled PCR-free libraries on HiSeqX. Percent contamination month ...
- Costello2018, Figure 5 (CC BY): Characterization of index swapping mechanism. a Diagram of a HiSeqX flow cell lane colored by number of index ...
- Costello2018, Figure 3 (CC BY): Index swapping leads to incorrect assignment of reads from fusion transcripts in cell line RNA-seq data. ...

**Data**

- `bulk_rnaseq/Griffith_HBR-UHR-ERCC-chr22_genomedata`: Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22. Source: genomedata.org rnaseq-tutorial. *not fetched*

**Notes**

- The module builds its own pooled run from the six HBR and UHR libraries of module 14, because every file in an archive has already been demultiplexed. The reads are real, the index reads and the hopping are simulated, and the true sample of every read is written to a file the demultiplexer never sees.
- The index read of these files does not exist, so it is given the quality of the first eight cycles of read 1 and each base is then changed with the probability that quality states. That gives 0.075 per cent of index bases wrong, a little under the 0.5 per cent Kircher et al. assumed for their arithmetic.
- The hopping model replaces a read's index with one drawn from the pool in proportion to library size, which is what free adapter abundance follows. It gives a foreign share of h(1-f) in each file, so a small library in a large pool is hurt most, and that is the formula the lessons check.
- Figure Kircher2012:3, the heat map of all index combinations, was fetched and is not used. Lesson 42b draws the same table from its own run and uses Costello2018:5 instead.
- Lesson 42c aligns with HISAT2 rather than STAR, which module 14 used, because featureCounts -R CORE is wanted for the per-read gene assignment and HISAT2 is lighter on memory. The alignment is of the original per-sample files, which are what the demultiplexer returns unchanged.

**To do**

- [ ] Fetch by hand: vanderValk2020
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `reads`, module Dockerfile on top
- [x] Analysis: Three lessons. (a) how a read finds its sample: 968,390 read pairs from six libraries pooled into one run, 12 barcodes designed at a minimum distance of 3 with the six used here at 5, the whole 8-base space holding 736 barcodes at distance 3, Kircher's 4.31 per million and 172 reads per lane reproduced exactly, 99.404 per cent of index reads perfect against 99.402 predicted by the quality scores, 5,705 with one error and 68 with two, exact matching leaving 5,773 undetermined and 0 misplaced, one mismatch leaving 68 and still 0, a set at distance 1 putting 274 in the wrong sample from the same errors with 182 of them in one file, and a minimum index quality of 15 removing 1.04 per cent of reads to catch 42 per cent of the misread indexes. (b) when a read finds the wrong sample: at a 1 per cent hopping rate every file holds 0.74 to 0.91 per cent foreign reads against h(1-f) of 0.77 to 0.88, nothing at all in the undetermined pile and file sizes unchanged, a library cut to 1 per cent of the pool reaching 1.15 per cent foreign against 0.75 for the largest, unique dual indexes at 2 per cent throwing away 3.27 per cent of reads and leaving 55 in the wrong file against the formula's 55, combinatorial indexes throwing away nothing and leaving 22,006, the 30 off-diagonal cells of the index table estimating the rate at 0.00993, and the index read quality of hopped reads being 31.78 against 31.75 for the rest. (c) what it does to the answer: 781,825 of 981,494 fragments assigned to one of 923 genes, the ERCC spike-ins measuring their known ratios with a slope of 0.960, hopping at 2 per cent moving the median gene by 0.022 in log2 and the spike-in slope only to 0.942, the 159 strongest fold changes shrinking by 0.43, 292 genes above a log2 fold change of 1 becoming 290, six genes with no HBR fragment at all picking up 51, three of them immunoglobulin lambda genes and one PRAME, the foreign part of each file matching h f (N - C) with a correlation of 0.995, and unmixing with the closed-form inverse cutting the mean error per cell from 1.26 to 0.76 and the silent genes from 51 fragments to 13.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 8 papers of module 42</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Kircher2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Kircher2012_Double-indexing-overcomes-inaccuracies-in-multiplex-sequencing-on-the.pdf) | [Double indexing overcomes inaccuracies in multiplex sequencing on the Illumina platform](https://doi.org/10.1093/nar/gkr771) | Nucleic acids research, 2012 | original | PDF, CC BY-NC |
| [Costello2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Costello2018_Characterization-and-remediation-of-sample-index-swaps-by-non-redundan.pdf) | [Characterization and remediation of sample index swaps by non-redundant dual indexing on massively parallel sequencing platforms](https://doi.org/10.1186/s12864-018-4703-0) | BMC genomics, 2018 | original | PDF, CC BY |
| [Larsson2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Larsson2018_Computational-correction-of-index-switching-in-multiplexed-sequencing.pdf) | [Computational correction of index switching in multiplexed sequencing libraries](https://doi.org/10.1038/nmeth.4666) | Nature methods, 2018 | original | PDF |
| [Farouni2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Farouni2020_Model-based-analysis-of-sample-index-hopping-reveals-its-widespread-ar.pdf) | [Model-based analysis of sample index hopping reveals its widespread artifacts in multiplexed single-cell RNA-sequencing](https://doi.org/10.1038/s41467-020-16522-z) | Nature communications, 2020 | original | PDF, CC BY |
| [vanderValk2020](https://doi.org/)\* | [Index hopping on the Illumina HiseqX platform and its consequences for ancient DNA studies](https://doi.org/) | Molecular Ecology Resources., 2020 | benchmark | no |
| [Simmons2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Simmons2023_Mostly-natural-sequencing-by-synthesis-for-scRNA-seq-using-Ultima-sequ.pdf) | [Mostly natural sequencing-by-synthesis for scRNA-seq using Ultima sequencing](https://doi.org/10.1038/s41587-022-01452-6) | Nature biotechnology, 2023 | original | PDF, CC BY |
| [Carroll2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Carroll2025_Accurate-human-genome-analysis-with-element-avidity-sequencing.pdf) | [Accurate human genome analysis with element avidity sequencing](https://doi.org/10.1186/s12859-025-06191-4) | BMC bioinformatics, 2025 | benchmark | PDF, CC BY |
| [Sinha2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/42_multiplexing_and_demultiplexing/Sinha2017_Index-switching-causes-spreading-of-signal-among-multiplexed-samples-i.pdf) | [Index switching causes “spreading-of-signal” among multiplexed samples in Illumina HiSeq 4000 DNA sequencing](https://doi.org/10.1101/125724) | bioRxiv, 2017 | original | PDF |

</details>

### 43 Microscopy and bioimage analysis

**Question.** How does a picture of cells become a number you can count on?

**Biology.** A fluorescence image is a count of photons that a stain gave back, and a brightfield image is a count of the light a stain removed. What the microscope could resolve was fixed by the objective and the pixel before any software ran. A cell in an image is a decision about which pixels belong together, and the decision is made by a threshold, by a trained model or by a person. Nuclei are the usual handle on a cell because they are compact, separate and brightly stained, and that handle breaks as soon as the nucleus stops being in the middle of its cell, as it does in fat and in muscle.

**Mathematics.** An image as a matrix; Gaussian filtering, Otsu's threshold, the distance transform and watershed; a star-convex polygon and a flow field as two ways to predict an object; intersection over union and greedy matching; F1, precision and recall as functions of the matching threshold; integrated intensity as a sum over a mask, and why it tracks DNA content; the Abbe limit and the Nyquist condition; optical density as minus the logarithm of transmitted light; holes in a mask as the complement of a filled set.

**Workflow and its sources**

| Step | Papers |
|---|---|
| From a picture to a count | [Carpenter2006](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Carpenter2006_CellProfiler-image-analysis-software-for-identifying-and-quantifying-c.pdf), [Caicedo2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Caicedo2019_Evaluation-of-Deep-Learning-Strategies-for-Nucleus-Segmentation-in-Flu.pdf), [Ljosa2012](https://doi.org/10.1038/nmeth.2083)\*, [Stirling2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Stirling2021_CellProfiler-4-improvements-in-speed-utility-and-usability.pdf) |
| Trained segmentation, and what it buys | [Schmidt2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Schmidt2018_Cell-Detection-with-Star-Convex-Polygons.pdf), [Stringer2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/22_spatial_transcriptomics/Stringer2021_Cellpose-a-generalist-algorithm-for-cellular-segmentation.pdf), [Pachitariu2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Pachitariu2022_Cellpose-2-0-how-to-train-your-own-model.pdf), [Stringer2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Stringer2025_Cellpose3-one-click-image-restoration-for-improved-cellular-segmentati.pdf), [Pachitariu2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Pachitariu2026_Cellpose4-improved-generalization-for-biological-segmentation.pdf), [Archit2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Archit2025_Segment-Anything-for-Microscopy.pdf), [Greenwald2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Greenwald2022_Whole-cell-segmentation-of-tissue-images-with-human-level-performance.pdf), [Berg2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Berg2019_ilastik-interactive-machine-learning-for-bio-image-analysis.pdf), [Ma2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Ma2024_The-multimodality-cell-segmentation-challenge-toward-universal-solutio_from-PMC-XML.pdf) |
| The number you report, and what else is in it | [Nelson2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Nelson2021_QUAREP-LiMi-A-community-driven-initiative-to-establish-guidelines-for.pdf), [Rigano2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Rigano2021_Micro-Meta-App-an-interactive-tool-for-collecting-microscopy-metadata.pdf), [Sarkans2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Sarkans2021_REMBI-Recommended-Metadata-for-Biological-Images-enabling-reuse-of-mic.pdf), [Moore2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Moore2023_OME-Zarr-a-cloud-optimized-bioimaging-file-format-with-international-c.pdf), [Boehm2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Boehm2021_QUAREP-LiMi-a-community-endeavor-to-advance-quality-assessment-and-rep.pdf), [Montero2021](https://doi.org/10.1038/s41592-021-01156-w)\* |
| When the nucleus is not in the middle | [Tratwal2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Tratwal2020_MarrowQuant-Across-Aging-and-Aplasia-A-Digital-Pathology-Workflow-for.pdf), [Sarkis2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Sarkis2023_MarrowQuant-2-0-A-Digital-Pathology-Workflow-Assisting-Bone-Marrow-Eva.pdf), [Waisman2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Waisman2021_Automatic-and-unbiased-segmentation-and-quantification-of-myofibers-in.pdf), [Bankhead2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Bankhead2017_QuPath-Open-source-software-for-digital-pathology-image-analysis.pdf) |
| Classical tools and time lapse | [Schneider2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Schneider2012_NIH-Image-to-ImageJ-25-years-of-image-analysis_from-PMC-XML.pdf), [Schindelin2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Schindelin2012_Fiji-an-open-source-platform-for-biological-image-analysis_from-PMC-XML.pdf), [Rueden2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Rueden2017_ImageJ2-ImageJ-for-the-next-generation-of-scientific-image-data.pdf), [Tinevez2017](https://doi.org/10.1016/j.ymeth.2016.09.016)\*, [Ershov2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Ershov2022_TrackMate-7-integrating-state-of-the-art-segmentation-algorithms-into.pdf) |
| Formats, metadata and archives | [Moore2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Moore2021_OME-NGFF-a-next-generation-file-format-for-expanding-bioimaging-data-a.pdf), [Allan2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Allan2012_OMERO-flexible-model-driven-data-management-for-experimental-biology.pdf), [Williams2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Williams2017_The-Image-Data-Resource-A-Bioimage-Data-Integration-and-Publication-Pl.pdf), [Hartley2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Hartley2022_The-BioImage-Archive-Building-a-Home-for-Life-Sciences-Microscopy-Data.pdf) |

**Rules to teach**

- A threshold and a watershed, with no training at all, reach F1 0.893 against hand-drawn nuclei, inside the 0.790 to 0.898 range the benchmark paper reports for five deep learning strategies ([Caicedo2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Caicedo2019_Evaluation-of-Deep-Learning-Strategies-for-Nucleus-Segmentation-in-Flu.pdf), checked)
- Training buys fewer merges, not a different kind of answer: hand-built, StarDist and Cellpose-SAM score 0.893, 0.951 and 0.960, and the merges fall from 156 to 66 to 46 while the time per field rises from 0.03 to 0.21 to 10.9 seconds ([Pachitariu2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Pachitariu2026_Cellpose4-improved-generalization-for-biological-segmentation.pdf), checked)
- A trained model degrades far more slowly than a threshold: at three parts in a thousand of the light, the hand-built pipeline falls from 0.893 to 0.603 and StarDist from 0.951 to 0.882 ([Stringer2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Stringer2025_Cellpose3-one-click-image-restoration-for-improved-cellular-segmentati.pdf), checked)
- The pixel size is in the file, in a place most software never looks: the vendor tag says 0.645 micrometres, the paper says 0.656, and the standard resolution field says 72 dots per inch, which would be 353 micrometres per pixel ([Rigano2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Rigano2021_Micro-Meta-App-an-interactive-tool-for-collecting-microscopy-metadata.pdf), checked)
- Which background you subtract is part of the measurement: subtracting none inflates the median integrated intensity by 41 per cent, and the three sensible estimates differ from each other by four ([Carpenter2006](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Carpenter2006_CellProfiler-image-analysis-software-for-identifying-and-quantifying-c.pdf), checked)
- Per field counts from three very different segmentations correlate above 0.997, so a screen that ranks wells survives an imperfect segmentation, while a statement about individual cells does not ([Caicedo2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Caicedo2019_Evaluation-of-Deep-Learning-Strategies-for-Nucleus-Segmentation-in-Flu.pdf), checked)
- When the nucleus is not in the middle of the cell, nucleus detection does not approximately work, it scores exactly zero: 1,095 nuclei found in bone marrow fat match none of the 592 adipocytes, and growing them by 10, 20 or 40 micrometres changes nothing ([Tratwal2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Tratwal2020_MarrowQuant-Across-Aging-and-Aplasia-A-Digital-Pathology-Workflow-for.pdf), checked)
- Defining the object correctly matters more than the model: Cellpose on the inverted image scores 0.338, and keeping only the objects whose inside is empty raises the same objects to 0.828 ([Tratwal2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Tratwal2020_MarrowQuant-Across-Aging-and-Aplasia-A-Digital-Pathology-Workflow-for.pdf), checked)

**Figures to reuse**

- Carpenter2006, Figure 1 (CC BY): CellProfiler overview and features. (a) Main CellProfiler interface, with an analysis pipeline displayed. (b) ...
- Stirling2021, Figure 2 (CC BY): Approaches for combining object sets within the CombineObjects module. Results represent the output from ...
- Caicedo2019, Figure 1 (CC BY-NC): Strategy of the evaluated deep learning approaches. Our main goal is to follow the popular strategy of ...
- Caicedo2019, Figure 2 (CC BY-NC): Segmentation performance of five strategies compared against ground‐truth expert segmentations. (a) Average F ...
- Pachitariu2022, Figure 1 (CC BY): Diverse annotation styles across ground-truth datasets.These are examples of images that the human annotators ...
- Stringer2025, Figure 3 (CC BY): Denoising nuclei.a, Example ground-truth image crops from the nuclei test set (top), with Poisson noise added ...
- Archit2025, Figure 1 (CC BY): Overview of μSAM.a, We provide a napari plugin for segmenting multidimensional microscopy data. This tool ...
- Bankhead2017, Figure 1 (CC BY): Illustration of QuPath’s use and functionality. (a) A typical workflow for TMA analysis (here, p53) ...
- Nelson2021, Figure 1 (CC BY): Acquiring imaging data that is both quantifiable and reproducible involves a myriad of factors, few of which ...
- Moore2023, Figure 2 (CC BY): By making use of an annotated hierarchy of arrays, OME-Zarr can represent complex relationships between ...
- Tratwal2020, Figure 2 (CC BY): Extramedullary adipocyte fragmentation by AdipoQuant. (A) unprocessed image, (B) adipocyte ghost membrane ...
- Tratwal2020, Figure 3 (CC BY): Flow diagram of MarrowQuant logic. (A) A slidescan is acquired of an H&E stained bone section and loaded into ...
- Waisman2021, Figure 2 (CC BY): Myofiber segmentation using Cellpose. (a) Schematic of the experimental design. (b) Cross section of a ...

**Data**

- `imaging/BBBC039_nuclei-U2OS_broad`: 200 fields of stained nuclei with hand-drawn masks: the truth for segmentation. Source: Broad Bioimage Benchmark Collection BBBC039. *on disk (80.7 MB)*
- `imaging/adipocytes_bone-marrow_HE_marrowquant`: 292 patches of human bone marrow stained with haematoxylin and eosin, with every adipocyte outlined by hand. Source: Zenodo 7003909, the training data of MarrowQuant 2.0. *on disk (182.2 MB)*

**Notes**

- The module uses BBBC039, 200 fields of Hoechst stained U2OS nuclei with hand-drawn masks, for lessons a to c, and the MarrowQuant 2.0 training patches of haematoxylin and eosin stained mouse bone marrow for lesson d.
- The BBBC039 masks are graph coloured, not labelled: each file holds only a handful of distinct values and touching nuclei are given different colours. Separating each colour and then taking connected components recovers 5,720 nuclei in the 50 test fields, which is the number the benchmark paper reports.
- Figure Rigano2021:1 was fetched and is not used. Lesson 43c reads the acquisition settings out of the files themselves instead.
- The MarrowQuant test folder holds 29 files but only 15 different images. Several patches are repeated under new names, and the lesson removes them before scoring.
- The pixel size of the MarrowQuant patches, 1.819 micrometres, is read from the ImageJ resolution tag. It is confirmed independently by the adipocyte sizes, 89.7 per cent of which fall in the 120 to 5,000 square micrometre window the paper recommends for bone marrow.

**To do**

- [ ] Fetch by hand: Tinevez2017, Montero2021, Ljosa2012
- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `imaging`, module Dockerfile on top
- [x] Analysis: Four lessons. (a) from a picture to a count: 200 fields holding 23,615 hand-drawn nuclei with 29.3 per cent of them touching another, a median nucleus of 626 pixels or 18.5 micrometres, Otsu at 352 giving 28.1 per cent foreground against 31.0 drawn, 145 regions becoming 132 after a 40 pixel cut and 175 after watershed against 191 drawn, pooled F1 0.893 with precision 0.946 and recall 0.847, 4,842 matched against 277 extra and 878 missed, F1 falling from 0.886 to 0.252 as the required overlap rises from 0.5 to 0.95 for an average of 0.742 against the paper's 0.790 to 0.898, a best field of 1.000 and a worst of 0.230 whose nuclei have a median area of 131 pixels against 628 over the test set, and sweeps showing the threshold is the dangerous parameter at 0.900 to 0.120 while min_distance, min_area and sigma each move F1 by less than 0.02. (b) teaching a computer what a nucleus looks like: StarDist with 1.43 million weights and Cellpose-SAM with 304.6 million on the same 50 fields, 5,129 against 5,289 against 5,491 objects, F1 0.893, 0.951 and 0.960, averaged over the overlap curve 0.742, 0.824 and 0.865, mean intersection over union 0.893, 0.910 and 0.926, 0.034, 0.205 and 10.9 seconds a field, missed 541, 392 and 260, invented 14, 12 and 57, merged 156, 66 and 46, split 113, 18 and 22, the hardest field scoring 0.230, 0.580 and 0.720, Cellpose unchanged within 0.03 over diameters of 20 to 45 and StarDist within 0.02 over probabilities of 0.30 to 0.70, and a light sweep down to three parts in a thousand taking the hand-built pipeline from 0.893 to 0.603 and StarDist from 0.951 to 0.882. (c) the number you report: the pixel size read out of the vendor tag at 0.645 micrometres against 0.656 in the paper and 72 dots per inch in the standard field, an objective of 20x NA 0.45 resolving 512 nanometres and needing 256 nanometre pixels against the 645 it had, 5,256 nuclei from 48 fields giving a DNA content histogram with a G1 peak and a second peak one log2 unit above it holding 20.2 per cent of the nuclei, the same measurement from three segmentations differing by 4 per cent in median area and 7 per cent in the G2 window, five background estimates differing by 41 per cent between subtracting none and subtracting any, per field counts correlating above 0.997 between methods and three of four unusual fields agreed on by all three, and the field written back as OME-TIFF and OME-Zarr with the pixel size, the axes and the processing steps travelling with the pixels. (d) when the nucleus is not in the middle: 15 different patches out of 29 files, 592 hand-drawn adipocytes with a median of 1,989 square micrometres or 50 micrometres across and 89.7 per cent inside the paper's size window, a model trained on this very stain finding 1,095 nuclei and scoring F1 0.000 against the adipocytes, none of the 472 nuclei in the patches with fat lying in the inner half of an adipocyte and 94.9 per cent lying beyond its rim at a median of 1.44 radii from its centre, only 5 of 592 adipocytes carrying a nucleus within 5 micrometres, growing the nuclei by 10, 20 or 40 micrometres still scoring 0.000, segmenting the hole in the tissue instead reaching 0.485, Cellpose on the inverted image finding 2,103 objects for 0.338, and keeping only objects whose inside is empty leaving 486 of them for 0.828 with 446 of the 592 matched and 40 extra.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 31 papers of module 43</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Schindelin2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Schindelin2012_Fiji-an-open-source-platform-for-biological-image-analysis_from-PMC-XML.pdf) | [Fiji: an open-source platform for biological-image analysis](https://doi.org/10.1038/nmeth.2019) | Nature methods, 2012 | original | text PDF, no figures |
| [Rueden2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Rueden2017_ImageJ2-ImageJ-for-the-next-generation-of-scientific-image-data.pdf) | [ImageJ2: ImageJ for the next generation of scientific image data](https://doi.org/10.1186/s12859-017-1934-z) | BMC bioinformatics, 2017 | original | PDF, CC BY |
| [Schneider2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Schneider2012_NIH-Image-to-ImageJ-25-years-of-image-analysis_from-PMC-XML.pdf) | [NIH Image to ImageJ: 25 years of image analysis](https://doi.org/10.1038/nmeth.2089) | Nature methods, 2012 | original | text PDF, no figures |
| [Carpenter2006](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Carpenter2006_CellProfiler-image-analysis-software-for-identifying-and-quantifying-c.pdf) | [CellProfiler: image analysis software for identifying and quantifying cell phenotypes](https://doi.org/10.1186/gb-2006-7-10-r100) | Genome biology, 2006 | original | PDF, CC BY |
| [Stirling2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Stirling2021_CellProfiler-4-improvements-in-speed-utility-and-usability.pdf) | [CellProfiler 4: improvements in speed, utility and usability](https://doi.org/10.1186/s12859-021-04344-9) | BMC bioinformatics, 2021 | original | PDF, CC BY |
| [Berg2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Berg2019_ilastik-interactive-machine-learning-for-bio-image-analysis.pdf) | [ilastik: interactive machine learning for (bio)image analysis](https://doi.org/10.1038/s41592-019-0582-9) | Nature methods, 2019 | original | PDF |
| [Pachitariu2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Pachitariu2022_Cellpose-2-0-how-to-train-your-own-model.pdf) | [Cellpose 2.0: how to train your own model](https://doi.org/10.1038/s41592-022-01663-4) | Nature methods, 2022 | original | PDF, CC BY |
| [Stringer2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Stringer2025_Cellpose3-one-click-image-restoration-for-improved-cellular-segmentati.pdf) | [Cellpose3: one-click image restoration for improved cellular segmentation](https://doi.org/10.1038/s41592-025-02595-5) | Nature methods, 2025 | original | PDF, CC BY |
| [Greenwald2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Greenwald2022_Whole-cell-segmentation-of-tissue-images-with-human-level-performance.pdf) | [Whole-cell segmentation of tissue images with human-level performance using large-scale data annotation and deep learning](https://doi.org/10.1038/s41587-021-01094-0) | Nature biotechnology, 2022 | original | PDF |
| [Archit2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Archit2025_Segment-Anything-for-Microscopy.pdf) | [Segment Anything for Microscopy](https://doi.org/10.1038/s41592-024-02580-4) | Nature methods, 2025 | original | PDF, CC BY |
| [Ma2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Ma2024_The-multimodality-cell-segmentation-challenge-toward-universal-solutio_from-PMC-XML.pdf) | [The multimodality cell segmentation challenge: toward universal solutions](https://doi.org/10.1038/s41592-024-02233-6) | Nature methods, 2024 | benchmark | text PDF, no figures |
| [Bankhead2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Bankhead2017_QuPath-Open-source-software-for-digital-pathology-image-analysis.pdf) | [QuPath: Open source software for digital pathology image analysis](https://doi.org/10.1038/s41598-017-17204-5) | Scientific reports, 2017 | original | PDF, CC BY |
| [Tinevez2017](https://doi.org/10.1016/j.ymeth.2016.09.016)\* | [TrackMate: An open and extensible platform for single-particle tracking](https://doi.org/10.1016/j.ymeth.2016.09.016) | Methods (San Diego, Calif.), 2017 | original | no |
| [Ershov2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Ershov2022_TrackMate-7-integrating-state-of-the-art-segmentation-algorithms-into.pdf) | [TrackMate 7: integrating state-of-the-art segmentation algorithms into tracking pipelines](https://doi.org/10.1038/s41592-022-01507-1) | Nature methods, 2022 | original | PDF |
| [Allan2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Allan2012_OMERO-flexible-model-driven-data-management-for-experimental-biology.pdf) | [OMERO: flexible, model-driven data management for experimental biology](https://doi.org/10.1038/nmeth.1896) | Nature methods, 2012 | original | PDF |
| [Williams2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Williams2017_The-Image-Data-Resource-A-Bioimage-Data-Integration-and-Publication-Pl.pdf) | [The Image Data Resource: A Bioimage Data Integration and Publication Platform](https://doi.org/10.1038/nmeth.4326) | Nature methods, 2017 | resource | PDF, CC BY |
| [Hartley2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Hartley2022_The-BioImage-Archive-Building-a-Home-for-Life-Sciences-Microscopy-Data.pdf) | [The BioImage Archive - Building a Home for Life-Sciences Microscopy Data](https://doi.org/10.1016/j.jmb.2022.167505) | Journal of molecular biology, 2022 | resource | PDF |
| [Moore2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Moore2021_OME-NGFF-a-next-generation-file-format-for-expanding-bioimaging-data-a.pdf) | [OME-NGFF: a next-generation file format for expanding bioimaging data-access strategies](https://doi.org/10.1038/s41592-021-01326-w) | Nature methods, 2021 | original | PDF, CC BY |
| [Moore2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Moore2023_OME-Zarr-a-cloud-optimized-bioimaging-file-format-with-international-c.pdf) | [OME-Zarr: a cloud-optimized bioimaging file format with international community support](https://doi.org/10.1007/s00418-023-02209-1) | Histochemistry and cell biology, 2023 | original | PDF, CC BY |
| [Sarkans2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Sarkans2021_REMBI-Recommended-Metadata-for-Biological-Images-enabling-reuse-of-mic.pdf) | [REMBI: Recommended Metadata for Biological Images-enabling reuse of microscopy data in biology](https://doi.org/10.1038/s41592-021-01166-8) | Nature methods, 2021 | guideline | PDF |
| [Boehm2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Boehm2021_QUAREP-LiMi-a-community-endeavor-to-advance-quality-assessment-and-rep.pdf) | [QUAREP-LiMi: a community endeavor to advance quality assessment and reproducibility in light microscopy](https://doi.org/10.1038/s41592-021-01162-y) | Nature methods, 2021 | guideline | PDF |
| [Nelson2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Nelson2021_QUAREP-LiMi-A-community-driven-initiative-to-establish-guidelines-for.pdf) | [QUAREP-LiMi: A community-driven initiative to establish guidelines for quality assessment and reproducibility for instruments and images in light microscopy](https://doi.org/10.1111/jmi.13041) | Journal of microscopy, 2021 | guideline | PDF, CC BY |
| [Rigano2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Rigano2021_Micro-Meta-App-an-interactive-tool-for-collecting-microscopy-metadata.pdf) | [Micro-Meta App: an interactive tool for collecting microscopy metadata based on community specifications](https://doi.org/10.1038/s41592-021-01315-z) | Nature methods, 2021 | original | PDF, CC BY |
| [Montero2021](https://doi.org/10.1038/s41592-021-01156-w)\* | [Best practices and tools for reporting reproducible fluorescence microscopy methods](https://doi.org/10.1038/s41592-021-01156-w) | Nature methods, 2021 | guideline | no |
| [Schmidt2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Schmidt2018_Cell-Detection-with-Star-Convex-Polygons.pdf) | [Cell Detection with Star-Convex Polygons](https://doi.org/10.1007/978-3-030-00934-2_30) | Lecture Notes in Computer Science Medical Image Computing and Computer Assisted Intervention – MICCAI 2018, 2018 | original | PDF |
| [Caicedo2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Caicedo2019_Evaluation-of-Deep-Learning-Strategies-for-Nucleus-Segmentation-in-Flu.pdf) | [Evaluation of Deep Learning Strategies for Nucleus Segmentation in Fluorescence Images](https://doi.org/10.1002/cyto.a.23863) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2019 | benchmark | PDF, CC BY-NC |
| [Ljosa2012](https://doi.org/10.1038/nmeth.2083)\* | [Annotated high-throughput microscopy image sets for validation](https://doi.org/10.1038/nmeth.2083) | Nature methods, 2012 | resource | article XML only |
| [Sarkis2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Sarkis2023_MarrowQuant-2-0-A-Digital-Pathology-Workflow-Assisting-Bone-Marrow-Eva.pdf) | [MarrowQuant 2.0: A Digital Pathology Workflow Assisting Bone Marrow Evaluation in Experimental and Clinical Hematology](https://doi.org/10.1016/j.modpat.2022.100088) | Modern pathology : an official journal of the United States and Canadian Academy of Pathology, Inc, 2023 | original | PDF |
| [Tratwal2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Tratwal2020_MarrowQuant-Across-Aging-and-Aplasia-A-Digital-Pathology-Workflow-for.pdf) | [MarrowQuant Across Aging and Aplasia: A Digital Pathology Workflow for Quantification of Bone Marrow Compartments in Histological Sections](https://doi.org/10.3389/fendo.2020.00480) | Frontiers in endocrinology, 2020 | original | PDF, CC BY |
| [Waisman2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Waisman2021_Automatic-and-unbiased-segmentation-and-quantification-of-myofibers-in.pdf) | [Automatic and unbiased segmentation and quantification of myofibers in skeletal muscle](https://doi.org/10.1038/s41598-021-91191-6) | Scientific reports, 2021 | original | PDF, CC BY |
| [Pachitariu2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Pachitariu2026_Cellpose4-improved-generalization-for-biological-segmentation.pdf) | [Cellpose4: improved generalization for biological segmentation](https://doi.org/10.1038/s41592-026-03283-8) | Nature methods, 2026 | original | PDF |

</details>

### 44 Image-based profiling (Cell Painting)

**Question.** Can the look of a cell say what was done to it?

**Biology.** Six dyes, eight organelles, one assay; a morphological fingerprint; batch and plate effects; the edge of the plate is different.

**Mathematics.** Thousands of features per cell; aggregation to a well profile; normalisation against the controls on the same plate; whitening and correlation between profiles; nearest neighbours as a prediction of mechanism.

**Workflow and its sources**

| Step | Papers |
|---|---|
| The assay | [Bray2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Bray2016_Near-optimal-probabilistic-RNA-seq-quantification.pdf), [Cimini2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Cimini2023_Optimizing-the-Cell-Painting-assay-for-image-based-profiling.pdf) |
| How to analyse it | [Caicedo2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Caicedo2017_Data-analysis-strategies-for-image-based-cell-profiling.pdf), [Serrano2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Serrano2025_Reproducible-image-based-profiling-with-Pycytominer.pdf) |
| Public data | [Bray2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Bray2017_A-dataset-of-images-and-morphological-profiles-of-30-000-small-molecul.pdf), [Chandrasekaran2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Chandrasekaran2024_Three-million-images-and-morphological-profiles-of-cells-treated-with.pdf) |
| Learned instead of measured features | [Moshkov2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Moshkov2024_Learning-representations-for-image-based-profiling-of-perturbations.pdf) |

**Rules to teach**

- Normalise against the controls on the same plate; otherwise the plate is the strongest signal ([Caicedo2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Caicedo2017_Data-analysis-strategies-for-image-based-cell-profiling.pdf), to check)

**Figures to reuse**

- Caicedo2017, Figure 1 (CC BY): Representative workflow for image-based cell profiling.Eight main steps transform images into quantitative ...
- Caicedo2017, Figure 4 (CC BY): Example diagnostic plots for detecting batch effects and plate-layout effects.(a) Process of detecting batch ...
- Bray2017, Figure 1 (CC BY): Sample images of U2OS cells from the small-molecule Cell Painting experiment. Images are shown from a DMSO ...
- Chandrasekaran2024, Figure 4 (CC BY): Benchmark results for progressively more difficult retrieval tasks.a, Perturbation detection: retrieving ...
- Moshkov2024, Figure 1 (CC BY): Framework for analyzing image-based profiling experiments.A Example Cell Painting images from the BBBC037 ...

**Data**

- `imaging/BBBC021_MCF7-compounds_broad`: Breast cancer cells after compound treatment, three channels, with known mechanisms of action. 839 MB: ask first. Source: BBBC021 week 1, plate 22123, with the mechanism table. *not fetched*

**To do**

- [ ] Cell that downloads the data and checks the checksums
- [ ] Build and test the image `profiling`, module Dockerfile on top
- [ ] Analysis: One BBBC021 plate: CellProfiler features, well profiles, normalisation against DMSO, then nearest-neighbour prediction of the mechanism, scored leaving one compound out.
- [ ] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [ ] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 7 papers of module 44</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Bray2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/14_bulk_rnaseq/Bray2016_Near-optimal-probabilistic-RNA-seq-quantification.pdf) | [Near-optimal probabilistic RNA-seq quantification](https://doi.org/10.1038/nbt.3519) | Nature biotechnology, 2016 | protocol | PDF |
| [Cimini2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Cimini2023_Optimizing-the-Cell-Painting-assay-for-image-based-profiling.pdf) | [Optimizing the Cell Painting assay for image-based profiling](https://doi.org/10.1038/s41596-023-00840-9) | Nature protocols, 2023 | protocol | PDF |
| [Caicedo2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Caicedo2017_Data-analysis-strategies-for-image-based-cell-profiling.pdf) | [Data-analysis strategies for image-based cell profiling](https://doi.org/10.1038/nmeth.4397) | Nature methods, 2017 | guideline | PDF, CC BY |
| [Serrano2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Serrano2025_Reproducible-image-based-profiling-with-Pycytominer.pdf) | [Reproducible image-based profiling with Pycytominer](https://doi.org/10.1038/s41592-025-02611-8) | Nature methods, 2025 | original | PDF |
| [Chandrasekaran2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Chandrasekaran2024_Three-million-images-and-morphological-profiles-of-cells-treated-with.pdf) | [Three million images and morphological profiles of cells treated with matched chemical and genetic perturbations](https://doi.org/10.1038/s41592-024-02241-6) | Nature methods, 2024 | resource | PDF, CC BY |
| [Moshkov2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Moshkov2024_Learning-representations-for-image-based-profiling-of-perturbations.pdf) | [Learning representations for image-based profiling of perturbations](https://doi.org/10.1038/s41467-024-45999-1) | Nature communications, 2024 | benchmark | PDF, CC BY |
| [Bray2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/44_image_based_profiling/Bray2017_A-dataset-of-images-and-morphological-profiles-of-30-000-small-molecul.pdf) | [A dataset of images and morphological profiles of 30 000 small-molecule treatments using the Cell Painting assay](https://doi.org/10.1093/gigascience/giw014) | GigaScience, 2017 | data | PDF, CC BY |

</details>

### 45 Multiplexed tissue imaging

**Question.** How do we see forty proteins at once, in the tissue, and read the neighbourhood of each cell?

**Biology.** Metal-tagged or barcoded antibodies, cycles of staining, ablation; the tissue stays whole, so position means something.

**Mathematics.** Stitching and registration; spillover between metal channels; segmentation into cells; expression per cell as the mean inside the mask; neighbourhood graphs and permutation tests for cell types sitting together.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Technologies | [Giesen2014](https://doi.org/10.1038/nmeth.2869)\*, [Goltsev2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Goltsev2018_Deep-Profiling-of-Mouse-Splenic-Architecture-with-CODEX-Multiplexed-Im.pdf) |
| Pipelines | [Schapiro2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Schapiro2022_MCMICRO-a-scalable-modular-image-processing-pipeline-for-multiplexed-t.pdf), [Windhager2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Windhager2023_An-end-to-end-workflow-for-multiplexed-image-processing-and-analysis.pdf) |
| Noise | [Lu2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Lu2023_IMC-Denoise-a-content-aware-denoising-pipeline-to-enhance-Imaging-Mass.pdf) |
| Segmentation for tissue | [Greenwald2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/43_microscopy_and_bioimage_analysis/Greenwald2022_Whole-cell-segmentation-of-tissue-images-with-human-level-performance.pdf), [Sankaranarayanan2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Sankaranarayanan2025_Quantitative-benchmarking-of-nuclear-segmentation-algorithms-in-multip.pdf) |
| Neighbourhoods | [Patrick2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Patrick2023_Spatial-analysis-for-highly-multiplexed-imaging-data-to-identify-tissu.pdf) |
| Data structures | [Marconato2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Marconato2025_SpatialData-an-open-and-universal-data-framework-for-spatial-omics.pdf) |
| Where the field stands | [Bussi2024](https://doi.org/10.1038/s41592-024-02539-5)\* |

**Rules to teach**

- Segmentation errors mix neighbouring cells, so a marker can appear in the wrong cell type ([Sankaranarayanan2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Sankaranarayanan2025_Quantitative-benchmarking-of-nuclear-segmentation-algorithms-in-multip.pdf), to check)

**Figures to reuse**

- Goltsev2018, Figure 1 (CC BY): Sequential Primer Extension on Samples Stained with DNA-Barcoded Antibodies Enables Unlimited Level of ...
- Goltsev2018, Figure 4 (CC BY): Unbiased Identification of i-niches in Multidimensional CODEX Data(A) On the left diagram explaining the ...
- Lu2023, Figure 1 (CC BY): General principle and validation of IMC-Denoise on the human bone marrow IMC dataset.a Schematic of ...
- Marconato2025, Figure 1 (CC BY): Design overview and core functionality of SpatialData.a, The SpatialData storage format represents raw and ...

**Data**

- `multiplexed_imaging/IMC-example`: A small imaging-mass-cytometry or CODEX example. Picked when the module is built. Source: still to be chosen (steinbock tutorial or MCMICRO exemplar). *not fetched*

**To do**

- [ ] Fetch by hand: Giesen2014, Bussi2024
- [ ] Cell that downloads the data and checks the checksums
- [ ] Test the image `imaging`, module Dockerfile on top
- [ ] Analysis: Still to be fixed with the data set: segment, measure per cell, cluster into cell types, then test which types sit next to each other against a permutation null.
- [ ] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [ ] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 9 papers of module 45</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Giesen2014](https://doi.org/10.1038/nmeth.2869)\* | [Highly multiplexed imaging of tumor tissues with subcellular resolution by mass cytometry](https://doi.org/10.1038/nmeth.2869) | Nature methods, 2014 | original | no |
| [Goltsev2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Goltsev2018_Deep-Profiling-of-Mouse-Splenic-Architecture-with-CODEX-Multiplexed-Im.pdf) | [Deep Profiling of Mouse Splenic Architecture with CODEX Multiplexed Imaging](https://doi.org/10.1016/j.cell.2018.07.010) | Cell, 2018 | original | PDF, CC BY |
| [Schapiro2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Schapiro2022_MCMICRO-a-scalable-modular-image-processing-pipeline-for-multiplexed-t.pdf) | [MCMICRO: a scalable, modular image-processing pipeline for multiplexed tissue imaging](https://doi.org/10.1038/s41592-021-01308-y) | Nature methods, 2022 | original | PDF |
| [Windhager2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Windhager2023_An-end-to-end-workflow-for-multiplexed-image-processing-and-analysis.pdf) | [An end-to-end workflow for multiplexed image processing and analysis](https://doi.org/10.1038/s41596-023-00881-0) | Nature protocols, 2023 | protocol | PDF |
| [Lu2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Lu2023_IMC-Denoise-a-content-aware-denoising-pipeline-to-enhance-Imaging-Mass.pdf) | [IMC-Denoise: a content aware denoising pipeline to enhance Imaging Mass Cytometry](https://doi.org/10.1038/s41467-023-37123-6) | Nature communications, 2023 | original | PDF, CC BY |
| [Patrick2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Patrick2023_Spatial-analysis-for-highly-multiplexed-imaging-data-to-identify-tissu.pdf) | [Spatial analysis for highly multiplexed imaging data to identify tissue microenvironments](https://doi.org/10.1002/cyto.a.24729) | Cytometry. Part A : the journal of the International Society for Analytical Cytology, 2023 | original | PDF |
| [Marconato2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Marconato2025_SpatialData-an-open-and-universal-data-framework-for-spatial-omics.pdf) | [SpatialData: an open and universal data framework for spatial omics](https://doi.org/10.1038/s41592-024-02212-x) | Nature methods, 2025 | original | PDF, CC BY |
| [Sankaranarayanan2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/45_multiplexed_tissue_imaging/Sankaranarayanan2025_Quantitative-benchmarking-of-nuclear-segmentation-algorithms-in-multip.pdf) | [Quantitative benchmarking of nuclear segmentation algorithms in multiplexed immunofluorescence imaging for translational studies](https://doi.org/10.1038/s42003-025-08184-8) | Communications biology, 2025 | benchmark | PDF |
| [Bussi2024](https://doi.org/10.1038/s41592-024-02539-5)\* | [Multiplexed image analysis: what have we achieved and where are we headed?](https://doi.org/10.1038/s41592-024-02539-5) | Nature methods, 2024 | review | no |

</details>

### 46 CRISPR editing outcomes

**Question.** Was the edit made, in how many cells, and what else was hit?

**Biology.** Cut and repair (NHEJ and HDR), indels, base editors, prime editors, large unintended deletions, off-targets, mosaics.

**Mathematics.** Alignment of amplicon reads to the expected sequence; the indel spectrum; editing efficiency as a proportion with a confidence interval; sequence decomposition from a Sanger trace; off-target score models.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Guide design | [Concordet2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Concordet2018_CRISPOR-intuitive-guide-selection-for-CRISPR-Cas9-genome-editing-exper.pdf), [Doench2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/37_crispr_screens/Doench2016_Optimized-sgRNA-design-to-maximize-activity-and-minimize-off-target-ef.pdf), [Listgarten2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Listgarten2018_Prediction-of-off-target-activities-for-the-end-to-end-design-of-CRISP_from-PMC-XML.pdf) |
| Editing from amplicon reads | [Clement2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Clement2019_CRISPResso2-provides-accurate-and-rapid-genome-editing-sequence-analys_from-PMC-XML.pdf), [Labun2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Labun2019_Accurate-analysis-of-genuine-CRISPR-editing-events-with-ampliCan.pdf) |
| From a Sanger trace | [Brinkman2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Brinkman2014_Easy-quantitative-assessment-of-genome-editing-by-sequence-trace-decom.pdf), [Brinkman2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Brinkman2018_Easy-quantification-of-template-directed-CRISPR-Cas9-editing.pdf), [Kluesner2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Kluesner2018_EditR-A-Method-to-Quantify-Base-Editing-from-Sanger-Sequencing.pdf) |
| Base and prime editing | [Komor2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Komor2016_Programmable-editing-of-a-target-base-in-genomic-DNA-without-double-st.pdf), [Gaudelli2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Gaudelli2017_Programmable-base-editing-of-AT-to-GC-in-genomic-DNA-without-DNA-cleav.pdf), [Anzalone2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Anzalone2019_Search-and-replace-genome-editing-without-double-strand-breaks-or-dono.pdf) |
| Off-targets, measured | [Tsai2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Tsai2015_GUIDE-seq-enables-genome-wide-profiling-of-off-target-cleavage-by-CRIS.pdf), [Tsai2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Tsai2017_CIRCLE-seq-a-highly-sensitive-in-vitro-screen-for-genome-wide-CRISPR-C.pdf), [Kleinstiver2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Kleinstiver2016_High-fidelity-CRISPR-Cas9-nucleases-with-no-detectable-genome-wide-off.pdf) |
| What the short reads miss | [Park2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Park2022_Comprehensive-analysis-and-accurate-quantification-of-unintended-large.pdf) |

**Rules to teach**

- Amplicon reads miss large deletions, because the primer site is gone ([Park2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Park2022_Comprehensive-analysis-and-accurate-quantification-of-unintended-large.pdf), to check)

**Figures to reuse**

- Labun2019, Figure 1 (CC BY): Overview of ampliCan pipeline and normalization. (A) Estimation of mutation efficiency consists of multiple ...
- Brinkman2014, Figure 1 (CC BY): Assessment of genome editing by sequence trace decomposition. (a) Due to imperfect repair after cutting by a ...
- Concordet2018, Figure 1 (CC BY): Main output of CRISPOR. At the top, a graphical representation of the input sequence with variants and CRISPR ...
- Park2022, Figure 2 (CC BY): Comprehensive quantification of gene editing outcomes using SMRT-seq with UMI.(A) Schematics of SMRT-seq with ...

**Data**

- `crispr_editing/CRISPResso2-test-amplicons_github`: Amplicon reads of edited and unedited cells, the package's own test set. Source: github pinellolab/CRISPResso2. *not fetched*

**To do**

- [ ] Cell that downloads the data and checks the checksums
- [ ] Build and test the image `editing`, module Dockerfile on top
- [ ] Analysis: The CRISPResso2 test amplicons: efficiency and indel spectrum for an edited and an unedited sample, with a confidence interval, and the unedited sample as the false-positive check.
- [ ] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [ ] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 14 papers of module 46</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Clement2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Clement2019_CRISPResso2-provides-accurate-and-rapid-genome-editing-sequence-analys_from-PMC-XML.pdf) | [CRISPResso2 provides accurate and rapid genome editing sequence analysis](https://doi.org/10.1038/s41587-019-0032-3) | Nature biotechnology, 2019 | original | text PDF, no figures |
| [Labun2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Labun2019_Accurate-analysis-of-genuine-CRISPR-editing-events-with-ampliCan.pdf) | [Accurate analysis of genuine CRISPR editing events with ampliCan](https://doi.org/10.1101/gr.244293.118) | Genome research, 2019 | original | PDF, CC BY |
| [Brinkman2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Brinkman2014_Easy-quantitative-assessment-of-genome-editing-by-sequence-trace-decom.pdf) | [Easy quantitative assessment of genome editing by sequence trace decomposition](https://doi.org/10.1093/nar/gku936) | Nucleic acids research, 2014 | original | PDF, CC BY |
| [Brinkman2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Brinkman2018_Easy-quantification-of-template-directed-CRISPR-Cas9-editing.pdf) | [Easy quantification of template-directed CRISPR/Cas9 editing](https://doi.org/10.1093/nar/gky164) | Nucleic acids research, 2018 | original | PDF, CC BY-NC |
| [Kluesner2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Kluesner2018_EditR-A-Method-to-Quantify-Base-Editing-from-Sanger-Sequencing.pdf) | [EditR: A Method to Quantify Base Editing from Sanger Sequencing](https://doi.org/10.1089/crispr.2018.0014) | The CRISPR journal, 2018 | original | PDF, CC BY-NC |
| [Concordet2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Concordet2018_CRISPOR-intuitive-guide-selection-for-CRISPR-Cas9-genome-editing-exper.pdf) | [CRISPOR: intuitive guide selection for CRISPR/Cas9 genome editing experiments and screens](https://doi.org/10.1093/nar/gky354) | Nucleic acids research, 2018 | original | PDF, CC BY |
| [Listgarten2018](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Listgarten2018_Prediction-of-off-target-activities-for-the-end-to-end-design-of-CRISP_from-PMC-XML.pdf) | [Prediction of off-target activities for the end-to-end design of CRISPR guide RNAs](https://doi.org/10.1038/s41551-017-0178-6) | Nature biomedical engineering, 2018 | original | text PDF, no figures |
| [Tsai2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Tsai2015_GUIDE-seq-enables-genome-wide-profiling-of-off-target-cleavage-by-CRIS.pdf) | [GUIDE-seq enables genome-wide profiling of off-target cleavage by CRISPR-Cas nucleases](https://doi.org/10.1038/nbt.3117) | Nature biotechnology, 2015 | original | PDF |
| [Tsai2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Tsai2017_CIRCLE-seq-a-highly-sensitive-in-vitro-screen-for-genome-wide-CRISPR-C.pdf) | [CIRCLE-seq: a highly sensitive in vitro screen for genome-wide CRISPR-Cas9 nuclease off-targets](https://doi.org/10.1038/nmeth.4278) | Nature methods, 2017 | original | PDF |
| [Kleinstiver2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Kleinstiver2016_High-fidelity-CRISPR-Cas9-nucleases-with-no-detectable-genome-wide-off.pdf) | [High-fidelity CRISPR-Cas9 nucleases with no detectable genome-wide off-target effects](https://doi.org/10.1038/nature16526) | Nature, 2016 | original | PDF |
| [Komor2016](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Komor2016_Programmable-editing-of-a-target-base-in-genomic-DNA-without-double-st.pdf) | [Programmable editing of a target base in genomic DNA without double-stranded DNA cleavage](https://doi.org/10.1038/nature17946) | Nature, 2016 | original | PDF |
| [Gaudelli2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Gaudelli2017_Programmable-base-editing-of-AT-to-GC-in-genomic-DNA-without-DNA-cleav.pdf) | [Programmable base editing of A•T to G•C in genomic DNA without DNA cleavage](https://doi.org/10.1038/nature24644) | Nature, 2017 | original | PDF |
| [Anzalone2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Anzalone2019_Search-and-replace-genome-editing-without-double-strand-breaks-or-dono.pdf) | [Search-and-replace genome editing without double-strand breaks or donor DNA](https://doi.org/10.1038/s41586-019-1711-4) | Nature, 2019 | original | PDF |
| [Park2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/46_crispr_editing_outcomes/Park2022_Comprehensive-analysis-and-accurate-quantification-of-unintended-large.pdf) | [Comprehensive analysis and accurate quantification of unintended large gene modifications induced by CRISPR-Cas9 gene editing](https://doi.org/10.1126/sciadv.abo7676) | Science advances, 2022 | benchmark | PDF, CC BY |

</details>

### 47 Integrative epigenomics

**Question.** Many marks, one genome. How do they become a map of what each piece does?

**Biology.** Histone marks and what they usually mean; promoters, enhancers, insulators, repressed and quiescent chromatin; the same DNA, different states in different cells.

**Mathematics.** A multivariate hidden Markov model over binarised marks; emission and transition matrices; choosing the number of states; imputation of a missing mark; enrichment of a state in annotated features.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Reference collections | [Roadmap2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Roadmap2015_Integrative-analysis-of-111-reference-human-epigenomes.pdf), [ENCODE2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/ENCODE2012_An-integrated-encyclopedia-of-DNA-elements-in-the-human-genome.pdf), [ENCODE2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/ENCODE2020_Expanded-encyclopaedias-of-DNA-elements-in-the-human-and-mouse-genomes.pdf) |
| Segmentation into states | [Ernst2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/24_chipseq_cutandrun_cutandtag/Ernst2012_ChromHMM-automating-chromatin-state-discovery-and-characterization_from-PMC-XML.pdf), [Ernst2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Ernst2017_Chromatin-state-discovery-and-genome-annotation-with-ChromHMM_from-PMC-XML.pdf), [Hoffman2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Hoffman2012_Unsupervised-pattern-discovery-in-human-chromatin-structure-through-ge_from-PMC-XML.pdf), [Hoffman2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Hoffman2013_Integrative-annotation-of-chromatin-elements-from-ENCODE-data.pdf) |
| When a mark is missing | [Ernst2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Ernst2015_Large-scale-imputation-of-epigenomic-datasets-for-systematic-annotatio.pdf) |
| Many data sets at once | [Vu2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Vu2022_Universal-annotation-of-the-human-genome-through-integration-of-over-a.pdf) |
| Regulatory elements as a registry | [Moore2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Moore2026_An-expanded-registry-of-candidate-cis-regulatory-elements.pdf) |
| From states to disease loci | [Boix2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Boix2021_Regulatory-genomic-circuitry-of-human-disease-loci-by-integrative-epig.pdf) |

**Rules to teach**

- A state is named by what it overlaps, not by what it does; the name is a hypothesis ([Ernst2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Ernst2017_Chromatin-state-discovery-and-genome-annotation-with-ChromHMM_from-PMC-XML.pdf), to check)

**Figures to reuse**

- Hoffman2013, Figure 1 (CC BY-NC): Enrichment of various segment labels (vertically, labeled by green panels) from (A) Segway and (B) ChromHMM ...
- Vu2022, Figure 1 (CC BY): Illustration of full-stack modeling annotations. The figure illustrates the full-stack modeling at two loci. ...
- Vu2022, Figure 2 (CC BY): Full-stack state emission parameters. A Each of the 100 rows in the heatmap corresponds to a full-stack ...
- Boix2021, Figure 1 (CC BY): EpiMap resource overview.a, We created a compendium of over 17,000 epigenomic tracks across 18 marks by ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `chipseq/ENCODE_CTCF-GM12878_ENCSR000DZN`: CTCF ChIP-seq, two replicates and input, chr20-22. Source: ENCODE ENCSR000DZN, control ENCSR000EYX. *on disk (93.6 MB)*
- `epigenomics/Roadmap-GM12878-chromatin-states_E116`: The 15-state ChromHMM segmentation of GM12878, to compare your own against. Source: Roadmap Epigenomics, segmentation E116. *not fetched*
- `epigenomics/ENCODE-cCRE-registry-V4`: Candidate regulatory elements of the human genome. Source: SCREEN registry V4, GRCh38. *not fetched*

**To do**

- [ ] Cell that downloads the data and checks the checksums
- [ ] Build and test the image `chromatin`, module Dockerfile on top
- [ ] Analysis: ChromHMM on GM12878 chr20-22 with the ChIP-seq of module 24 plus three histone marks: learn a 10-state model, name the states by their overlap with promoters and enhancers, and compare with the published Roadmap segmentation E116.
- [ ] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [ ] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 9 papers of module 47</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Roadmap2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Roadmap2015_Integrative-analysis-of-111-reference-human-epigenomes.pdf) | [Integrative analysis of 111 reference human epigenomes](https://doi.org/10.1038/nature14248) | Nature, 2015 | resource | PDF |
| [ENCODE2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/ENCODE2012_An-integrated-encyclopedia-of-DNA-elements-in-the-human-genome.pdf) | [An integrated encyclopedia of DNA elements in the human genome](https://doi.org/10.1038/nature11247) | Nature, 2012 | resource | PDF |
| [Ernst2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Ernst2017_Chromatin-state-discovery-and-genome-annotation-with-ChromHMM_from-PMC-XML.pdf) | [Chromatin-state discovery and genome annotation with ChromHMM](https://doi.org/10.1038/nprot.2017.124) | Nature protocols, 2017 | protocol | text PDF, no figures |
| [Hoffman2012](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Hoffman2012_Unsupervised-pattern-discovery-in-human-chromatin-structure-through-ge_from-PMC-XML.pdf) | [Unsupervised pattern discovery in human chromatin structure through genomic segmentation](https://doi.org/10.1038/nmeth.1937) | Nature methods, 2012 | original | text PDF, no figures |
| [Hoffman2013](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Hoffman2013_Integrative-annotation-of-chromatin-elements-from-ENCODE-data.pdf) | [Integrative annotation of chromatin elements from ENCODE data](https://doi.org/10.1093/nar/gks1284) | Nucleic acids research, 2013 | original | PDF, CC BY-NC |
| [Ernst2015](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Ernst2015_Large-scale-imputation-of-epigenomic-datasets-for-systematic-annotatio.pdf) | [Large-scale imputation of epigenomic datasets for systematic annotation of diverse human tissues](https://doi.org/10.1038/nbt.3157) | Nature biotechnology, 2015 | original | PDF |
| [Vu2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Vu2022_Universal-annotation-of-the-human-genome-through-integration-of-over-a.pdf) | [Universal annotation of the human genome through integration of over a thousand epigenomic datasets](https://doi.org/10.1186/s13059-021-02572-z) | Genome biology, 2022 | original | PDF, CC BY |
| [Moore2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Moore2026_An-expanded-registry-of-candidate-cis-regulatory-elements.pdf) | [An expanded registry of candidate cis-regulatory elements](https://doi.org/10.1038/s41586-025-09909-9) | Nature, 2026 | resource | PDF |
| [Boix2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/47_integrative_epigenomics/Boix2021_Regulatory-genomic-circuitry-of-human-disease-loci-by-integrative-epig.pdf) | [Regulatory genomic circuitry of human disease loci by integrative epigenomics](https://doi.org/10.1038/s41586-020-03145-z) | Nature, 2021 | original | PDF, CC BY |

</details>

### 48 Affinity proteomics: Olink

**Question.** Which proteins in blood change, when they are measured with pairs of antibodies and not with a mass spectrometer?

**Biology.** The proximity extension assay: two antibodies with a DNA tail bind the same protein, the tails meet, a polymerase makes a new piece of DNA, and qPCR or sequencing counts it. Plasma proteins from very rare to very common, dilution blocks, proteins that leak from tissue. Why two platforms can disagree on the same protein: epitopes, isoforms, changed amino acids. SomaScan as the other affinity method (one modified DNA strand for each protein).

**Mathematics.** NPX $= \log_2$(counts / extension control) minus the median of the plate controls; intensity normalisation; bridge samples between runs; limit of detection as mean plus 3 standard deviations of the blanks; coefficient of variation from doubles; linear and mixed models for repeated samples; Spearman correlation between platforms.

**Workflow and its sources**

| Step | Papers |
|---|---|
| The assay | [Lundberg2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Lundberg2011_Homogeneous-antibody-based-proximity-extension-assays-provide-sensitiv.pdf), [Assarsson2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Assarsson2014_Homogenous-96-plex-PEA-immunoassay-exhibiting-high-sensitivity-specifi.pdf) |
| Read-out by sequencing, NPX and normalisation | [Wik2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Wik2021_Proximity-Extension-Assay-in-Combination-with-Next-Generation-Sequenci.pdf) |
| Large studies: quality control, doubles, protein QTL | [Sun2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Sun2023_Plasma-proteomic-associations-with-genetics-and-health-in-the-UK-Bioba.pdf) |
| Compare platforms | [Eldjarn2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Eldjarn2023_Large-scale-plasma-proteomics-comparisons-through-genetics-and-disease.pdf), [Gold2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Gold2010_Aptamer-based-multiplexed-proteomic-technology-for-biomarker-discovery.pdf) |
| Example data | [Filbin2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Filbin2021_Longitudinal-proteomic-analysis-of-severe-COVID-19-reveals-survival-as.pdf) |
| Aging clocks from plasma proteins | [Argentieri2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Argentieri2024_Proteomic-aging-clock-predicts-mortality-and-risk-of-common-age-relate.pdf), [Kuo2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Kuo2024_Proteomic-aging-clock-PAC-predicts-age-related-outcomes-in-middle-aged.pdf), [Lehallier2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Lehallier2019_Undulating-changes-in-human-plasma-proteome-profiles-across-the-lifesp.pdf) |
| Aging clocks for single organs | [Oh2023organ](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Oh2023organ_Organ-aging-signatures-in-the-plasma-proteome-track-health-and-disease.pdf), [Goeminne2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Goeminne2025_Plasma-protein-based-organ-specific-aging-and-mortality-models-unveil.pdf) |
| Data with a young and an old group | [Kirsher2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Kirsher2025_Current-landscape-of-plasma-proteomics-from-technical-innovations-to-b.pdf) |

**Rules to teach**

- NPX is a relative value on a log2 scale: compare one protein between samples, never two proteins with each other ([Wik2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Wik2021_Proximity-Extension-Assay-in-Combination-with-Next-Generation-Sequenci.pdf), checked)
- Olink and SomaScan agree only partly (median Spearman correlation 0.33 for 1,848 matched assays), so confirm a finding with a second method ([Eldjarn2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Eldjarn2023_Large-scale-plasma-proteomics-comparisons-through-genetics-and-disease.pdf), checked)
- Spread cases and controls over all plates, and measure the same bridge samples again in each new run ([Wik2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Wik2021_Proximity-Extension-Assay-in-Combination-with-Next-Generation-Sequenci.pdf), to check)
- Report how many samples lie under the limit of detection for each protein; do not delete these values without a word ([Sun2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Sun2023_Plasma-proteomic-associations-with-genetics-and-health-in-the-UK-Bioba.pdf), to check)
- A clock predicts only inside the ages it was trained on: the UK Biobank models saw people of 40 to 69 years and read 41.4 years for people of 18 to 22 ([Goeminne2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Goeminne2025_Plasma-protein-based-organ-specific-aging-and-mortality-models-unveil.pdf), checked)
- The proteins one clock picks hardly overlap with those another picks, so a protein list is not by itself the finding ([Argentieri2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Argentieri2024_Proteomic-aging-clock-predicts-mortality-and-risk-of-common-age-relate.pdf), checked)

**Figures to reuse**

- Assarsson2014, Figure 1 (CC BY): Design and description of 96-plex PEA.(A) 94 pairs of specific antibodies are equipped with oligonucletotides ...
- Lundberg2011, Figure 1 (CC BY-NC): Schematic description of the PEA. Upon sample incubation, the proximity probe pair binds its specific ...
- Sun2023, Figure 1 (CC BY): Overview of UKB-PPP.a, Sample set-up and protein measurements. The number of individuals comprising each ...
- Eldjarn2023, Figure 1 (CC BY): Protein levels measured by individual assays.Left, repeatability of measurements by platform. The CV for ...
- Oh2023organ, Figure 1 (CC BY): Plasma proteins can model organ aging.a, Study design to estimate organ-specific biological age. A gene was ...
- Kuo2024, Figure 2 (CC BY): Associations of biological age acceleration based on different biological age measures with all‐cause ...
- Argentieri2024, Figure 2 (CC BY): Proteomic aging clock performance across cohorts.a, Density plot of age at recruitment in the UKB, CKB and ...
- Argentieri2024, Figure 9 (CC BY): Overlap of ProtAge APs with existing DNAm and proteomic clock publications.a) Overlap between genes coding ...

**Data**

- `proteomics/Filbin2021_COVID-plasma-Olink-SomaScan_mendeley-nf853r8xsj`: Plasma of 306 patients with COVID-19 and 78 others on days 0, 3 and 7, measured with Olink Explore 1536 and SomaScan. Source: Mendeley Data nf853r8xsj. *not fetched*
- `Olink/Kirsher2025_explore3072-platform-comparison_pride-PAD000022`: Plasma of 78 people, 40 aged 55 to 65 and 38 aged 18 to 22, on Olink Explore 3072: 88 samples of people, 6 control samples, 2,943 assays. Source: PRIDE PAD000022. *on disk (30.7 MB)*
- `proteomics/Goeminne2025_plasma-aging-models`: The weights of the plasma aging models, 24 models in two generations, the five folds of the conventional model, and the spread of each protein in the training data. Source: github ludgergoeminne/organAging 5147b03. *not fetched*

**Notes**

- Lesson 48c runs the published Olink aging models of Goeminne 2025 on the plasma of Kirsher 2025. The weights are free for academic and non-commercial use, so the lesson downloads them at a fixed commit and keeps no copy. The sample sheets give no age, so the clock defines the two groups itself and the counts are checked against the 40 aged and 38 young people of the paper.
- Module 31 measures proteins with a mass spectrometer, module 13 explains QTL and colocalisation, module 33 measures single cells with antibodies.

**To do**

- [x] Cell that downloads the data and checks the checksums
- [x] Test the image `r`, module Dockerfile on top
- [x] Analysis: Done in three lessons in R with Olink's own package OlinkAnalyze 5.1.0. (a) From barcode reads to NPX: a small FASTQ file with planted barcode pairs, counting, NPX by hand, check_npx, clean_npx, read_npx, olink_plate_randomizer, olink_display_plate_layout, olink_qc_plot, olink_pca_plot, olink_lod, olink_bridge_selector, olink_normalization; joining two runs with bridge samples. (b) Plasma of patients with COVID-19 (Olink Explore 1536, Mendeley nf853r8xsj): t test by hand and with olink_ttest, a linear model with age and illnesses, olink_lmer and olink_lmer_posthoc compared with the 251, 694 and 767 proteins of the paper, olink_volcano_plot, and the same people measured with SomaScan. Not used in the lessons: olink_wilcox, olink_anova, olink_ordinal_regression, olink_umap_plot, olink_heatmap_plot, olink_boxplot, olink_bridgeability_plot and the pathway functions. (c) Aging clocks from plasma proteins (Olink Explore 3072, PRIDE PAD000022): quality control, the limit of detection, six proteins measured four times, coverage of the 2,916 proteins the model asks for, the conventional clock, the five folds, three samples of one person, what losing proteins costs, 20 organ models, the mortality model turned into years, and the model fitted on 1,451 proteins. Olink binaries: NPX Map (desktop and command line) and NPX Signature need a bought licence according to olink.com/software/download (seen on 25 December 2026), so they are explained in lesson a and not run.
- [x] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [x] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 13 papers of module 48</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Lundberg2011](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Lundberg2011_Homogeneous-antibody-based-proximity-extension-assays-provide-sensitiv.pdf) | [Homogeneous antibody-based proximity extension assays provide sensitive and specific detection of low-abundant proteins in human blood](https://doi.org/10.1093/nar/gkr424) | Nucleic acids research, 2011 | original | PDF, CC BY-NC |
| [Assarsson2014](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Assarsson2014_Homogenous-96-plex-PEA-immunoassay-exhibiting-high-sensitivity-specifi.pdf) | [Homogenous 96-plex PEA immunoassay exhibiting high sensitivity, specificity, and excellent scalability](https://doi.org/10.1371/journal.pone.0095192) | PloS one, 2014 | original | PDF, CC BY |
| [Wik2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Wik2021_Proximity-Extension-Assay-in-Combination-with-Next-Generation-Sequenci.pdf) | [Proximity Extension Assay in Combination with Next-Generation Sequencing for High-throughput Proteome-wide Analysis](https://doi.org/10.1016/j.mcpro.2021.100168) | Molecular & cellular proteomics : MCP, 2021 | original | PDF |
| [Sun2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Sun2023_Plasma-proteomic-associations-with-genetics-and-health-in-the-UK-Bioba.pdf) | [Plasma proteomic associations with genetics and health in the UK Biobank](https://doi.org/10.1038/s41586-023-06592-6) | Nature, 2023 | best | PDF, CC BY |
| [Eldjarn2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Eldjarn2023_Large-scale-plasma-proteomics-comparisons-through-genetics-and-disease.pdf) | [Large-scale plasma proteomics comparisons through genetics and disease associations](https://doi.org/10.1038/s41586-023-06563-x) | Nature, 2023 | best | PDF, CC BY |
| [Gold2010](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Gold2010_Aptamer-based-multiplexed-proteomic-technology-for-biomarker-discovery.pdf) | [Aptamer-based multiplexed proteomic technology for biomarker discovery](https://doi.org/10.1371/journal.pone.0015004) | PloS one, 2010 | original | PDF, CC BY |
| [Filbin2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Filbin2021_Longitudinal-proteomic-analysis-of-severe-COVID-19-reveals-survival-as.pdf) | [Longitudinal proteomic analysis of severe COVID-19 reveals survival-associated signatures, tissue-specific cell death, and cell-cell interactions](https://doi.org/10.1016/j.xcrm.2021.100287) | Cell reports. Medicine, 2021 | data | PDF |
| [Argentieri2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Argentieri2024_Proteomic-aging-clock-predicts-mortality-and-risk-of-common-age-relate.pdf) | [Proteomic aging clock predicts mortality and risk of common age-related diseases in diverse populations](https://doi.org/10.1038/s41591-024-03164-7) | Nature medicine, 2024 | original | PDF, CC BY |
| [Goeminne2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Goeminne2025_Plasma-protein-based-organ-specific-aging-and-mortality-models-unveil.pdf) | [Plasma protein-based organ-specific aging and mortality models unveil diseases as accelerated aging of organismal systems](https://doi.org/10.1016/j.cmet.2024.10.005) | Cell metabolism, 2025 | original | PDF |
| [Kuo2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Kuo2024_Proteomic-aging-clock-PAC-predicts-age-related-outcomes-in-middle-aged.pdf) | [Proteomic aging clock (PAC) predicts age-related outcomes in middle-aged and older adults](https://doi.org/10.1111/acel.14195) | Aging cell, 2024 | original | PDF, CC BY |
| [Oh2023organ](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Oh2023organ_Organ-aging-signatures-in-the-plasma-proteome-track-health-and-disease.pdf) | [Organ aging signatures in the plasma proteome track health and disease](https://doi.org/10.1038/s41586-023-06802-1) | Nature, 2023 | original | PDF, CC BY |
| [Lehallier2019](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Lehallier2019_Undulating-changes-in-human-plasma-proteome-profiles-across-the-lifesp.pdf) | [Undulating changes in human plasma proteome profiles across the lifespan](https://doi.org/10.1038/s41591-019-0673-2) | Nature medicine, 2019 | original | PDF |
| [Kirsher2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/48_affinity_proteomics/Kirsher2025_Current-landscape-of-plasma-proteomics-from-technical-innovations-to-b.pdf) | [Current landscape of plasma proteomics from technical innovations to biological insights and biomarker discovery](https://doi.org/10.1038/s42004-025-01665-1) | Communications chemistry, 2025 | data | PDF |

</details>

### 49 Epigenome with nanopore reads

**Question.** One long DNA molecule carries its sequence, its methylation and, after a trick in the lab, its open chromatin and its bound proteins. How do we read all of this from the same molecule?

**Biology.** 5mC and 5hmC stay on the DNA because nothing is copied and no bisulfite is used; the two parental copies told apart on one read; imprinted genes; enzymes that write a mark on open DNA (GpC or adenine) or next to one protein; repeats and centromeres that short reads cannot reach.

**Mathematics.** From the raw signal to a probability for each base (hidden Markov model, neural network); the threshold on this probability and its two kinds of error; share of methylated reads as a binomial number with its interval; phasing as a vote over heterozygous positions; difference between the two copies as a test on reads; runs of protected letters as footprints on one molecule.

**Workflow and its sources**

| Step | Papers |
|---|---|
| Modified bases from the signal | [Simpson2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Simpson2017_Detecting-DNA-cytosine-methylation-using-nanopore-sequencing.pdf), [Rand2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Rand2017_Mapping-DNA-methylation-with-high-throughput-nanopore-sequencing.pdf) |
| How good are the calls | [Yuen2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Yuen2021_Systematic-benchmarking-of-tools-for-CpG-methylation-detection-from-na.pdf), [Liu2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Liu2021_DNA-methylation-calling-tools-for-Oxford-Nanopore-sequencing-a-survey.pdf), [Sigurpalsdottir2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Sigurpalsdottir2024_A-comparison-of-methods-for-detecting-DNA-methylation-from-long-read-s.pdf), [Kulkarni2026](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/40_nanopore_sequencing/Kulkarni2026_Comprehensive-benchmarking-of-tools-for-nanopore-based-detection-of-DN.pdf) |
| Methylation of each parental copy | [Akbari2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Akbari2021_Megabase-scale-methylation-phasing-using-nanopore-long-reads-and-NanoM.pdf), [Kolmogorov2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Kolmogorov2023_Scalable-Nanopore-sequencing-of-human-genomes-provides-a-comprehensive.pdf) |
| Look at single molecules | [Cheetham2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Cheetham2022_Methylartist-tools-for-visualizing-modified-bases-from-nanopore-sequen.pdf) |
| Open chromatin and methylation on one molecule | [Lee2020nano](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Lee2020nano_Simultaneous-profiling-of-chromatin-accessibility-and-methylation-on-h.pdf), [Shipony2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Shipony2020_Long-range-single-molecule-mapping-of-chromatin-accessibility-in-eukar.pdf), [Stergachis2020](https://doi.org/10.1126/science.aaz1646)\* |
| Where a protein sits, on long molecules | [Altemose2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Altemose2022_DiMeLo-seq-a-long-read-single-molecule-method-for-mapping-protein-DNA.pdf) |
| Regions that short reads cannot reach | [Gershman2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Gershman2022_Epigenetic-patterns-in-a-complete-human-genome.pdf) |
| An aging clock from nanopore methylation | [Gaitanaru2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Gaitanaru2025_Exploring-Epigenetic-Ageing-Using-Direct-Methylome-Sequencing.pdf) |

**Rules to teach**

- The pore chemistry and the version of the basecalling model change the methylation calls; state both ([Sigurpalsdottir2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Sigurpalsdottir2024_A-comparison-of-methods-for-detecting-DNA-methylation-from-long-read-s.pdf), checked)
- When an enzyme writes the mark, sequence a control with a general antibody and one without treatment ([Altemose2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Altemose2022_DiMeLo-seq-a-long-read-single-molecule-method-for-mapping-protein-DNA.pdf), checked)
- About 12 reads per site and sample are advised, 20 or more are better ([Sigurpalsdottir2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Sigurpalsdottir2024_A-comparison-of-methods-for-detecting-DNA-methylation-from-long-read-s.pdf), to check)
- Compare the methylation shares with a second method on the same sample before trusting small differences ([Sigurpalsdottir2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Sigurpalsdottir2024_A-comparison-of-methods-for-detecting-DNA-methylation-from-long-read-s.pdf), to check)

**Figures to reuse**

- Akbari2021, Figure 1 (CC BY): Methylation calling from nanopore data and comparison to gold standard platforms. a UpSet plot of the ...
- Akbari2021, Figure 3 (CC BY): NanoMethPhase workflow and read phasing. a, b Haplotype block sizes following phasing of NA19240 and ...
- Sigurpalsdottir2024, Figure 1 (CC BY): Nanopore sequencing and oxBS performance in the same DNA samples. The consistency in 5-mCpG rates measured by ...
- Sigurpalsdottir2024, Figure 3 (CC BY): Comparison of CpG methylation detection by method. CpG methylation rates (ranging from 0 to 1) averaged ...

**Data**

- `reference/GRCh38_chr20-chr22`: Single chromosomes of GRCh38 for the region-sized human examples. Source: UCSC hg38. *on disk (48.6 MB)*
- `nanopore/modified-base-example`: A small alignment with MM/ML tags, for methylation from the raw signal. Picked when the module is built. Source: still to be chosen. *not fetched*

**Notes**

- One step of module 49 is an aging clock on nanopore reads: which clock CpGs are covered at which depth, how a methylation share from a few reads differs from an array beta value, and how far a low depth moves the age.
- Module 40 explains the nanopore itself, basecalling and direct RNA. Module 26 has bisulfite sequencing and arrays, module 25 ATAC-seq, module 24 ChIP-seq. This module needs 40 first. RNA modifications read directly by nanopore belong to module 40. The tools for modified bases of Oxford Nanopore (Dorado, modkit) have no original paper in this list; cite their documentation and version when the lesson is built.

**To do**

- [ ] Fetch by hand: Stergachis2020
- [ ] Cell that downloads the data and checks the checksums
- [ ] Test the image `nanopore`, module Dockerfile on top
- [ ] Analysis: Planned as Jupyter lessons. (a) A small region of a public human sample with modified-base calls, read from the remote file and not downloaded as a whole: thresholds, methylation shares, comparison with bisulfite or enzymatic data of the same sample. (b) The two parental copies: phasing, an imprinted region as the known answer. (c) Open chromatin on single molecules around CTCF sites, checked against modules 24 and 25. The data sets are chosen and their sizes checked when the module is built.
- [ ] Lesson: biology with a figure, mathematics, workflow, results, pitfalls, checklist, exercises
- [ ] Check the rules marked "to check"
- [ ] Figures described, with source and licence; HTML page rendered and looked at; claims checked; clean run from the start

<details><summary>All 11 papers of module 49</summary>

| Paper | Title | Journal, year | Role | Stored |
|---|---|---|---|---|
| [Rand2017](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Rand2017_Mapping-DNA-methylation-with-high-throughput-nanopore-sequencing.pdf) | [Mapping DNA methylation with high-throughput nanopore sequencing](https://doi.org/10.1038/nmeth.4189) | Nature methods, 2017 | original | PDF |
| [Lee2020nano](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Lee2020nano_Simultaneous-profiling-of-chromatin-accessibility-and-methylation-on-h.pdf) | [Simultaneous profiling of chromatin accessibility and methylation on human cell lines with nanopore sequencing](https://doi.org/10.1038/s41592-020-01000-7) | Nature methods, 2020 | original | PDF |
| [Shipony2020](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Shipony2020_Long-range-single-molecule-mapping-of-chromatin-accessibility-in-eukar.pdf) | [Long-range single-molecule mapping of chromatin accessibility in eukaryotes](https://doi.org/10.1038/s41592-019-0730-2) | Nature methods, 2020 | original | PDF |
| [Stergachis2020](https://doi.org/10.1126/science.aaz1646)\* | [Single-molecule regulatory architectures captured by chromatin fiber sequencing](https://doi.org/10.1126/science.aaz1646) | Science (New York, N.Y.), 2020 | original | no |
| [Altemose2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Altemose2022_DiMeLo-seq-a-long-read-single-molecule-method-for-mapping-protein-DNA.pdf) | [DiMeLo-seq: a long-read, single-molecule method for mapping protein-DNA interactions genome wide](https://doi.org/10.1038/s41592-022-01475-6) | Nature methods, 2022 | original | PDF |
| [Gershman2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Gershman2022_Epigenetic-patterns-in-a-complete-human-genome.pdf) | [Epigenetic patterns in a complete human genome](https://doi.org/10.1126/science.abj5089) | Science (New York, N.Y.), 2022 | original | PDF |
| [Akbari2021](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Akbari2021_Megabase-scale-methylation-phasing-using-nanopore-long-reads-and-NanoM.pdf) | [Megabase-scale methylation phasing using nanopore long reads and NanoMethPhase](https://doi.org/10.1186/s13059-021-02283-5) | Genome biology, 2021 | original | PDF, CC BY |
| [Kolmogorov2023](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Kolmogorov2023_Scalable-Nanopore-sequencing-of-human-genomes-provides-a-comprehensive.pdf) | [Scalable Nanopore sequencing of human genomes provides a comprehensive view of haplotype-resolved variation and methylation](https://doi.org/10.1038/s41592-023-01993-x) | Nature methods, 2023 | protocol | PDF |
| [Cheetham2022](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Cheetham2022_Methylartist-tools-for-visualizing-modified-bases-from-nanopore-sequen.pdf) | [Methylartist: tools for visualizing modified bases from nanopore sequence data](https://doi.org/10.1093/bioinformatics/btac292) | Bioinformatics (Oxford, England), 2022 | original | PDF, CC BY |
| [Sigurpalsdottir2024](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Sigurpalsdottir2024_A-comparison-of-methods-for-detecting-DNA-methylation-from-long-read-s.pdf) | [A comparison of methods for detecting DNA methylation from long-read sequencing of human genomes](https://doi.org/10.1186/s13059-024-03207-9) | Genome biology, 2024 | benchmark | PDF, CC BY |
| [Gaitanaru2025](../../sync_laptop/2026/ReadingList/Personal/GoldStandard/49_nanopore_epigenome/Gaitanaru2025_Exploring-Epigenetic-Ageing-Using-Direct-Methylome-Sequencing.pdf) | [Exploring Epigenetic Ageing Using Direct Methylome Sequencing](https://doi.org/10.3390/epigenomes9030025) | Epigenomes, 2025 | original | PDF, CC BY |

</details>

## Papers to download by hand

These 113 papers have no open PDF that a program may download. Open the DOI with your library access; where a PMC number is given, the paper can be read free of charge there. Save the file as `<key>.pdf` in the module folder under GoldStandard. A small script to register them (size, checksum, title check) is still to be written.

| Key | Module | Title | DOI | Free in PMC |
|---|---|---|---|---|
| DiTommaso2017 | 01 | Nextflow enables reproducible computational workflows | [10.1038/nbt.3820](https://doi.org/10.1038/nbt.3820) |  |
| Eid2009 | 02 | Real-time DNA sequencing from single polymerase molecules | [10.1126/science.1162986](https://doi.org/10.1126/science.1162986) |  |
| Lander1988 | 02 | Genomic mapping by fingerprinting random clones: a mathematical analysis | [10.1016/0888-7543(88)90007-9](https://doi.org/10.1016/0888-7543%2888%2990007-9) |  |
| Sims2014 | 02 | Sequencing depth and coverage: key considerations in genomic analyses | [10.1038/nrg3642](https://doi.org/10.1038/nrg3642) |  |
| Ewing1998 | 03 | Base-calling of automated sequencer traces using phred. II. Error probabilities | [10.1101/gr.8.3.186](https://doi.org/10.1101/gr.8.3.186) |  |
| Needleman1970 | 04 | A general method applicable to the search for similarities in the amino acid sequence of two proteins | [10.1016/0022-2836(70)90057-4](https://doi.org/10.1016/0022-2836%2870%2990057-4) |  |
| Smith1981 | 04 | Identification of common molecular subsequences | [10.1016/0022-2836(81)90087-5](https://doi.org/10.1016/0022-2836%2881%2990087-5) |  |
| Altschul1990 | 04 | Basic local alignment search tool | [10.1016/s0022-2836(05)80360-2](https://doi.org/10.1016/s0022-2836%2805%2980360-2) |  |
| Altschul1997 | 04 | Gapped BLAST and PSI-BLAST: a new generation of protein database search programs | [10.1093/nar/25.17.3389](https://doi.org/10.1093/nar/25.17.3389) | [PMC146917](https://pmc.ncbi.nlm.nih.gov/articles/PMC146917/) |
| Vasimuddin2019 | 04 | Efficient Architecture-Aware Acceleration of BWA-MEM for Multicore Systems | [10.1109/ipdps.2019.00041](https://doi.org/10.1109/ipdps.2019.00041) |  |
| McKenna2010 | 05 | The Genome Analysis Toolkit: a MapReduce framework for analyzing next-generation DNA sequencing data | [10.1101/gr.107524.110](https://doi.org/10.1101/gr.107524.110) | [PMC2928508](https://pmc.ncbi.nlm.nih.gov/articles/PMC2928508/) |
| Cingolani2012 | 05 | A program for annotating and predicting the effects of single nucleotide polymorphisms, SnpEff: SNPs in the genome of Drosophila melanogaster strain w1118; iso-2; iso-3 | [10.4161/fly.19695](https://doi.org/10.4161/fly.19695) | [PMC3679285](https://pmc.ncbi.nlm.nih.gov/articles/PMC3679285/) |
| Li2017amp | 06 | Standards and Guidelines for the Interpretation and Reporting of Sequence Variants in Cancer: A Joint Consensus Recommendation of the Association for Molecular Pathology, American Society of Clinical Oncology, and College of American Pathologists | [10.1016/j.jmoldx.2016.10.002](https://doi.org/10.1016/j.jmoldx.2016.10.002) | [PMC5707196](https://pmc.ncbi.nlm.nih.gov/articles/PMC5707196/) |
| Roth2014 | 06 | PyClone: statistical inference of clonal population structure in cancer | [10.1038/nmeth.2883](https://doi.org/10.1038/nmeth.2883) | [PMC4864026](https://pmc.ncbi.nlm.nih.gov/articles/PMC4864026/) |
| Olshen2004 | 07 | Circular binary segmentation for the analysis of array-based DNA copy number data | [10.1093/biostatistics/kxh008](https://doi.org/10.1093/biostatistics/kxh008) |  |
| Pevzner2001 | 08 | An Eulerian path approach to DNA fragment assembly | [10.1073/pnas.171285098](https://doi.org/10.1073/pnas.171285098) | [PMC55524](https://pmc.ncbi.nlm.nih.gov/articles/PMC55524/) |
| Bankevich2012 | 08 | SPAdes: a new genome assembly algorithm and its applications to single-cell sequencing | [10.1089/cmb.2012.0021](https://doi.org/10.1089/cmb.2012.0021) | [PMC3342519](https://pmc.ncbi.nlm.nih.gov/articles/PMC3342519/) |
| Gurevich2013 | 08 | QUAST: quality assessment tool for genome assemblies | [10.1093/bioinformatics/btt086](https://doi.org/10.1093/bioinformatics/btt086) | [PMC3624806](https://pmc.ncbi.nlm.nih.gov/articles/PMC3624806/) |
| Simao2015 | 08 | BUSCO: assessing genome assembly and annotation completeness with single-copy orthologs | [10.1093/bioinformatics/btv351](https://doi.org/10.1093/bioinformatics/btv351) |  |
| Marcais2011 | 08 | A fast, lock-free approach for efficient parallel counting of occurrences of k-mers | [10.1093/bioinformatics/btr011](https://doi.org/10.1093/bioinformatics/btr011) | [PMC3051319](https://pmc.ncbi.nlm.nih.gov/articles/PMC3051319/) |
| Seemann2014 | 09 | Prokka: rapid prokaryotic genome annotation | [10.1093/bioinformatics/btu153](https://doi.org/10.1093/bioinformatics/btu153) |  |
| Stanke2003 | 09 | Gene prediction with a hidden Markov model and a new intron submodel | [10.1093/bioinformatics/btg1080](https://doi.org/10.1093/bioinformatics/btg1080) |  |
| Yandell2012 | 09 | A beginner's guide to eukaryotic genome annotation | [10.1038/nrg3174](https://doi.org/10.1038/nrg3174) |  |
| Burge1997 | 09 | Prediction of complete gene structures in human genomic DNA | [10.1006/jmbi.1997.0951](https://doi.org/10.1006/jmbi.1997.0951) |  |
| Felsenstein1981 | 10 | Evolutionary trees from DNA sequences: a maximum likelihood approach | [10.1007/bf01734359](https://doi.org/10.1007/bf01734359) |  |
| Felsenstein1985 | 10 | CONFIDENCE LIMITS ON PHYLOGENIES: AN APPROACH USING THE BOOTSTRAP | [10.1111/j.1558-5646.1985.tb00420.x](https://doi.org/10.1111/j.1558-5646.1985.tb00420.x) |  |
| Saitou1987 | 10 | The neighbor-joining method: a new method for reconstructing phylogenetic trees | [10.1093/oxfordjournals.molbev.a040454](https://doi.org/10.1093/oxfordjournals.molbev.a040454) |  |
| Kapli2020 | 10 | Phylogenetic tree building in the genomic age | [10.1038/s41576-020-0233-0](https://doi.org/10.1038/s41576-020-0233-0) |  |
| Price2006 | 11,12 | Principal components analysis corrects for stratification in genome-wide association studies | [10.1038/ng1847](https://doi.org/10.1038/ng1847) |  |
| Alexander2009 | 11 | Fast model-based estimation of ancestry in unrelated individuals | [10.1101/gr.094052.109](https://doi.org/10.1101/gr.094052.109) | [PMC2752134](https://pmc.ncbi.nlm.nih.gov/articles/PMC2752134/) |
| Pritchard2000 | 11 | Inference of population structure using multilocus genotype data | [10.1093/genetics/155.2.945](https://doi.org/10.1093/genetics/155.2.945) | [PMC1461096](https://pmc.ncbi.nlm.nih.gov/articles/PMC1461096/) |
| Weir1984 | 11 | ESTIMATING F-STATISTICS FOR THE ANALYSIS OF POPULATION STRUCTURE | [10.1111/j.1558-5646.1984.tb05657.x](https://doi.org/10.1111/j.1558-5646.1984.tb05657.x) |  |
| Tajima1989 | 11 | Statistical method for testing the neutral mutation hypothesis by DNA polymorphism | [10.1093/genetics/123.3.585](https://doi.org/10.1093/genetics/123.3.585) | [PMC1203831](https://pmc.ncbi.nlm.nih.gov/articles/PMC1203831/) |
| Purcell2007 | 12 | PLINK: a tool set for whole-genome association and population-based linkage analyses | [10.1086/519795](https://doi.org/10.1086/519795) | [PMC1950838](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950838/) |
| Uffelmann2021 | 12 | Genome-wide association studies | [10.1038/s43586-021-00056-9](https://doi.org/10.1038/s43586-021-00056-9) |  |
| Devlin1999 | 12 | Genomic control for association studies | [10.1111/j.0006-341x.1999.00997.x](https://doi.org/10.1111/j.0006-341x.1999.00997.x) |  |
| Skrivankova2021 | 13 | Strengthening the Reporting of Observational Studies in Epidemiology Using Mendelian Randomization: The STROBE-MR Statement | [10.1001/jama.2021.18236](https://doi.org/10.1001/jama.2021.18236) |  |
| Mortazavi2008 | 14 | Mapping and quantifying mammalian transcriptomes by RNA-Seq | [10.1038/nmeth.1226](https://doi.org/10.1038/nmeth.1226) | [PMC13303166](https://pmc.ncbi.nlm.nih.gov/articles/PMC13303166/) |
| Dobin2013 | 14 | STAR: ultrafast universal RNA-seq aligner | [10.1093/bioinformatics/bts635](https://doi.org/10.1093/bioinformatics/bts635) | [PMC3530905](https://pmc.ncbi.nlm.nih.gov/articles/PMC3530905/) |
| Shen2014 | 15 | rMATS: robust and flexible detection of differential alternative splicing from replicate RNA-Seq data | [10.1073/pnas.1419161111](https://doi.org/10.1073/pnas.1419161111) | [PMC4280593](https://pmc.ncbi.nlm.nih.gov/articles/PMC4280593/) |
| Dominissini2012 | 17 | Topology of the human and mouse m6A RNA methylomes revealed by m6A-seq | [10.1038/nature11112](https://doi.org/10.1038/nature11112) |  |
| Irizarry2003 | 18 | Exploration, normalization, and summaries of high density oligonucleotide array probe level data | [10.1093/biostatistics/4.2.249](https://doi.org/10.1093/biostatistics/4.2.249) |  |
| Bolstad2003 | 18 | A comparison of normalization methods for high density oligonucleotide array data based on variance and bias | [10.1093/bioinformatics/19.2.185](https://doi.org/10.1093/bioinformatics/19.2.185) |  |
| Johnson2007 | 18 | Adjusting batch effects in microarray expression data using empirical Bayes methods | [10.1093/biostatistics/kxj037](https://doi.org/10.1093/biostatistics/kxj037) |  |
| BastidasPonce2019 | 20 | Comprehensive single cell mRNA profiling reveals a detailed roadmap for pancreatic endocrinogenesis | [10.1242/dev.173849](https://doi.org/10.1242/dev.173849) |  |
| Paul2015 | 20 | Transcriptional Heterogeneity and Lineage Commitment in Myeloid Progenitors | [10.1016/j.cell.2015.12.046](https://doi.org/10.1016/j.cell.2015.12.046) |  |
| Stahl2016 | 22 | Visualization and analysis of gene expression in tissue sections by spatial transcriptomics | [10.1126/science.aaf2403](https://doi.org/10.1126/science.aaf2403) |  |
| Moran1950 | 22 | Notes on continuous stochastic phenomena | [10.1093/biomet/37.1-2.17](https://doi.org/10.1093/biomet/37.1-2.17) |  |
| Bolotin2015 | 23 | MiXCR: software for comprehensive adaptive immunity profiling | [10.1038/nmeth.3364](https://doi.org/10.1038/nmeth.3364) |  |
| Gupta2015 | 23 | Change-O: a toolkit for analyzing large-scale B cell immunoglobulin repertoire sequencing data | [10.1093/bioinformatics/btv359](https://doi.org/10.1093/bioinformatics/btv359) | [PMC4793929](https://pmc.ncbi.nlm.nih.gov/articles/PMC4793929/) |
| VanderHeiden2014 | 23 | pRESTO: a toolkit for processing high-throughput sequencing raw reads of lymphocyte receptor repertoires | [10.1093/bioinformatics/btu138](https://doi.org/10.1093/bioinformatics/btu138) | [PMC4071206](https://pmc.ncbi.nlm.nih.gov/articles/PMC4071206/) |
| Wu2020 | 23 | Peripheral T cell expansion predicts tumour infiltration and clinical response | [10.1038/s41586-020-2056-8](https://doi.org/10.1038/s41586-020-2056-8) |  |
| Johnson2007chip | 24 | Genome-wide mapping of in vivo protein-DNA interactions | [10.1126/science.1141319](https://doi.org/10.1126/science.1141319) |  |
| Yu2015 | 24 | ChIPseeker: an R/Bioconductor package for ChIP peak annotation, comparison and visualization | [10.1093/bioinformatics/btv145](https://doi.org/10.1093/bioinformatics/btv145) |  |
| Aryee2014 | 26 | Minfi: a flexible and comprehensive Bioconductor package for the analysis of Infinium DNA methylation microarrays | [10.1093/bioinformatics/btu049](https://doi.org/10.1093/bioinformatics/btu049) | [PMC4016708](https://pmc.ncbi.nlm.nih.gov/articles/PMC4016708/) |
| Krueger2012 | 26 | DNA methylome analysis using short bisulfite sequencing data | [10.1038/nmeth.1828](https://doi.org/10.1038/nmeth.1828) |  |
| Kozich2013 | 28 | Development of a dual-index sequencing strategy and curation pipeline for analyzing amplicon sequence data on the MiSeq Illumina sequencing platform | [10.1128/aem.01043-13](https://doi.org/10.1128/aem.01043-13) | [PMC3753973](https://pmc.ncbi.nlm.nih.gov/articles/PMC3753973/) |
| Wang2007 | 28 | Naive Bayesian classifier for rapid assignment of rRNA sequences into the new bacterial taxonomy | [10.1128/aem.00062-07](https://doi.org/10.1128/aem.00062-07) | [PMC1950982](https://pmc.ncbi.nlm.nih.gov/articles/PMC1950982/) |
| Lozupone2005 | 28 | UniFrac: a new phylogenetic method for comparing microbial communities | [10.1128/aem.71.12.8228-8235.2005](https://doi.org/10.1128/aem.71.12.8228-8235.2005) | [PMC1317376](https://pmc.ncbi.nlm.nih.gov/articles/PMC1317376/) |
| Knight2018 | 28,29 | Best practices for analysing microbiomes | [10.1038/s41579-018-0029-9](https://doi.org/10.1038/s41579-018-0029-9) |  |
| Cox2008 | 31 | MaxQuant enables high peptide identification rates, individualized p.p.b.-range mass accuracies and proteome-wide protein quantification | [10.1038/nbt.1511](https://doi.org/10.1038/nbt.1511) |  |
| Elias2007 | 31 | Target-decoy search strategy for increased confidence in large-scale protein identifications by mass spectrometry | [10.1038/nmeth1019](https://doi.org/10.1038/nmeth1019) |  |
| Lazear2023 | 31 | Sage: An Open-Source Tool for Fast Proteomics Searching and Quantification at Scale | [10.1021/acs.jproteome.3c00486](https://doi.org/10.1021/acs.jproteome.3c00486) |  |
| Choi2014 | 31 | MSstats: an R package for statistical analysis of quantitative mass spectrometry-based proteomic experiments | [10.1093/bioinformatics/btu305](https://doi.org/10.1093/bioinformatics/btu305) |  |
| Goeminne2016 | 31 | Peptide-level Robust Ridge Regression Improves Estimation, Sensitivity, and Specificity in Data-dependent Quantitative Label-free Shotgun Proteomics | [10.1074/mcp.m115.055897](https://doi.org/10.1074/mcp.m115.055897) | [PMC4739679](https://pmc.ncbi.nlm.nih.gov/articles/PMC4739679/) |
| Zhang2018 | 31 | Proteome-wide identification of ubiquitin interactions using UbIA-MS | [10.1038/nprot.2017.147](https://doi.org/10.1038/nprot.2017.147) |  |
| Aebersold2016 | 31 | Mass-spectrometric exploration of proteome structure and function | [10.1038/nature19949](https://doi.org/10.1038/nature19949) |  |
| Gillet2012 | 31 | Targeted data extraction of the MS/MS spectra generated by data-independent acquisition: a new concept for consistent and accurate proteome analysis | [10.1074/mcp.o111.016717](https://doi.org/10.1074/mcp.o111.016717) | [PMC3433915](https://pmc.ncbi.nlm.nih.gov/articles/PMC3433915/) |
| Smith2006 | 32 | XCMS: processing mass spectrometry data for metabolite profiling using nonlinear peak alignment, matching, and identification | [10.1021/ac051437y](https://doi.org/10.1021/ac051437y) |  |
| Schymanski2014 | 32 | Identifying small molecules via high resolution mass spectrometry: communicating confidence | [10.1021/es5002105](https://doi.org/10.1021/es5002105) |  |
| Dunn2011 | 32 | Procedures for large-scale metabolic profiling of serum and plasma using gas chromatography and liquid chromatography coupled to mass spectrometry | [10.1038/nprot.2011.335](https://doi.org/10.1038/nprot.2011.335) |  |
| Duhrkop2019 | 32 | SIRIUS 4: a rapid tool for turning tandem mass spectra into metabolite structure information | [10.1038/s41592-019-0344-8](https://doi.org/10.1038/s41592-019-0344-8) |  |
| Dieterle2006 | 32 | Probabilistic quotient normalization as robust method to account for dilution of complex biological mixtures. Application in 1H NMR metabonomics | [10.1021/ac051632c](https://doi.org/10.1021/ac051632c) |  |
| Saghatelian2004 | 32 | Assignment of endogenous substrates to enzymes by global metabolite profiling | [10.1021/bi0480335](https://doi.org/10.1021/bi0480335) |  |
| VanGassen2015 | 33 | FlowSOM: Using self-organizing maps for visualization and interpretation of cytometry data | [10.1002/cyto.a.22625](https://doi.org/10.1002/cyto.a.22625) |  |
| Quintelier2021 | 33 | Analyzing high-dimensional cytometry data using FlowSOM | [10.1038/s41596-021-00550-0](https://doi.org/10.1038/s41596-021-00550-0) |  |
| Henikoff1992 | 34,04 | Amino acid substitution matrices from protein blocks | [10.1073/pnas.89.22.10915](https://doi.org/10.1073/pnas.89.22.10915) | [PMC50453](https://pmc.ncbi.nlm.nih.gov/articles/PMC50453/) |
| Subramanian2005 | 35 | Gene set enrichment analysis: a knowledge-based approach for interpreting genome-wide expression profiles | [10.1073/pnas.0506580102](https://doi.org/10.1073/pnas.0506580102) | [PMC1239896](https://pmc.ncbi.nlm.nih.gov/articles/PMC1239896/) |
| Ashburner2000 | 35 | Gene ontology: tool for the unification of biology. The Gene Ontology Consortium | [10.1038/75556](https://doi.org/10.1038/75556) | [PMC3037419](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037419/) |
| Goeman2007 | 35 | Analyzing gene expression data in terms of gene sets: methodological issues | [10.1093/bioinformatics/btm051](https://doi.org/10.1093/bioinformatics/btm051) |  |
| Zhang2005 | 36 | A general framework for weighted gene co-expression network analysis | [10.2202/1544-6115.1128](https://doi.org/10.2202/1544-6115.1128) |  |
| Wang2014snf | 36 | Similarity network fusion for aggregating data types on a genomic scale | [10.1038/nmeth.2810](https://doi.org/10.1038/nmeth.2810) |  |
| Hart2015 | 37 | High-Resolution CRISPR Screens Reveal Fitness Genes and Genotype-Specific Cancer Liabilities | [10.1016/j.cell.2015.11.015](https://doi.org/10.1016/j.cell.2015.11.015) |  |
| Whalen2022 | 38 | Navigating the pitfalls of applying machine learning in genomics | [10.1038/s41576-021-00434-9](https://doi.org/10.1038/s41576-021-00434-9) |  |
| Eraslan2019 | 38 | Deep learning: new computational modelling techniques for genomics | [10.1038/s41576-019-0122-6](https://doi.org/10.1038/s41576-019-0122-6) |  |
| Cheng2023 | 38 | Accurate proteome-wide missense variant effect prediction with AlphaMissense | [10.1126/science.adg7492](https://doi.org/10.1126/science.adg7492) |  |
| BinJang2019 | 39 | Taxonomic assignment of uncultivated prokaryotic virus genomes is enabled by gene-sharing networks | [10.1038/s41587-019-0100-8](https://doi.org/10.1038/s41587-019-0100-8) |  |
| Camargo2023 | 39 | IMG/VR v4: an expanded database of uncultivated virus genomes within a framework of extensive functional, taxonomic, and ecological metadata | [10.1093/nar/gkac1037](https://doi.org/10.1093/nar/gkac1037) | [PMC9825611](https://pmc.ncbi.nlm.nih.gov/articles/PMC9825611/) |
| vanderValk2020 | 42 | Index hopping on the Illumina HiseqX platform and its consequences for ancient DNA studies | [](https://doi.org/) |  |
| Tinevez2017 | 43 | TrackMate: An open and extensible platform for single-particle tracking | [10.1016/j.ymeth.2016.09.016](https://doi.org/10.1016/j.ymeth.2016.09.016) |  |
| Montero2021 | 43 | Best practices and tools for reporting reproducible fluorescence microscopy methods | [10.1038/s41592-021-01156-w](https://doi.org/10.1038/s41592-021-01156-w) |  |
| Giesen2014 | 45 | Highly multiplexed imaging of tumor tissues with subcellular resolution by mass cytometry | [10.1038/nmeth.2869](https://doi.org/10.1038/nmeth.2869) |  |
| Bussi2024 | 45 | Multiplexed image analysis: what have we achieved and where are we headed? | [10.1038/s41592-024-02539-5](https://doi.org/10.1038/s41592-024-02539-5) |  |
| Nolan2022 | 33 | The evolution of spectral flow cytometry | [10.1002/cyto.a.24566](https://doi.org/10.1002/cyto.a.24566) |  |
| Robinson2019 | 33 | Spectral flow cytometry-Quo vadimus? | [10.1002/cyto.a.23779](https://doi.org/10.1002/cyto.a.23779) |  |
| Skovgaard2011 | 02 | Genome-wide detection of chromosomal rearrangements, indels, and mutations in circular chromosomes by short read sequencing | [10.1101/gr.117416.110](https://doi.org/10.1101/gr.117416.110) | [PMC3149504](https://pmc.ncbi.nlm.nih.gov/articles/PMC3149504/) |
| Hardwick2016 | 15 | Spliced synthetic genes as internal controls in RNA sequencing experiments | [10.1038/nmeth.3958](https://doi.org/10.1038/nmeth.3958) |  |
| Patterson2012 | 11 | Ancient admixture in human history | [10.1534/genetics.112.145037](https://doi.org/10.1534/genetics.112.145037) | [PMC3522152](https://pmc.ncbi.nlm.nih.gov/articles/PMC3522152/) |
| Brown2017 | 10 | Bayes Factors Unmask Highly Variable Information Content, Bias, and Extreme Influence in Phylogenomic Analyses | [10.1093/sysbio/syw101](https://doi.org/10.1093/sysbio/syw101) |  |
| Shimodaira2002 | 10 | An approximately unbiased test of phylogenetic tree selection | [10.1080/10635150290069913](https://doi.org/10.1080/10635150290069913) |  |
| Staes2024 | 31 | Benefit of In Silico Predicted Spectral Libraries in Data-Independent Acquisition Data Analysis Workflows | [10.1021/acs.jproteome.4c00048](https://doi.org/10.1021/acs.jproteome.4c00048) |  |
| Zhang2013 | 26 | Genome-wide DNA methylation analysis identifies hypomethylated genes regulated by FOXP3 in human regulatory T cells | [10.1182/blood-2013-02-481788](https://doi.org/10.1182/blood-2013-02-481788) | [PMC3798997](https://pmc.ncbi.nlm.nih.gov/articles/PMC3798997/) |
| Heyn2012 | 26 | Distinct DNA methylomes of newborns and centenarians | [10.1073/pnas.1120658109](https://doi.org/10.1073/pnas.1120658109) | [PMC3387108](https://pmc.ncbi.nlm.nih.gov/articles/PMC3387108/) |
| Stergachis2020 | 49 | Single-molecule regulatory architectures captured by chromatin fiber sequencing | [10.1126/science.aaz1646](https://doi.org/10.1126/science.aaz1646) |  |
| Freddolino2012 | 08 | Newly identified genetic variations in common Escherichia coli MG1655 stock cultures | [10.1128/jb.06087-11](https://doi.org/10.1128/jb.06087-11) | [PMC3256642](https://pmc.ncbi.nlm.nih.gov/articles/PMC3256642/) |
| ZhangY2004 | 34 | Scoring function for automated assessment of protein structure template quality | [10.1002/prot.20264](https://doi.org/10.1002/prot.20264) |  |
| Cho1994 | 34 | Crystal structure of a p53 tumor suppressor-DNA complex: understanding tumorigenic mutations | [10.1126/science.8023157](https://doi.org/10.1126/science.8023157) |  |
| Kabsch1976 | 34 | A solution for the best rotation to relate two sets of vectors | [10.1107/s0567739476001873](https://doi.org/10.1107/s0567739476001873) |  |
| XuJ2010 | 34 | How significant is a protein structure similarity with TM-score = 0.5? | [10.1093/bioinformatics/btq066](https://doi.org/10.1093/bioinformatics/btq066) |  |
| Jeffrey1995 | 34 | Crystal structure of the tetramerization domain of the p53 tumor suppressor at 1.7 angstroms | [10.1126/science.7878469](https://doi.org/10.1126/science.7878469) |  |
| Blattner1997 | 39 | The complete genome sequence of Escherichia coli K-12 | [10.1126/science.277.5331.1453](https://doi.org/10.1126/science.277.5331.1453) |  |
| Buchfink2015 | 39 | Fast and sensitive protein alignment using DIAMOND | [10.1038/nmeth.3176](https://doi.org/10.1038/nmeth.3176) |  |
| Hooper2015 | 40 | Mechanisms of drug resistance: quinolone resistance | [10.1111/nyas.12830](https://doi.org/10.1111/nyas.12830) |  |

- [ ] Download the papers above
- [ ] Write `tools/register_pdf.py` for them

Some stored copies are not the final published version: Bray2016, Melsted2021 and Bergen2020 are preprints, Smyth2004 is the author's own copy. Cite the published version and compare any number with it.

## Not covered yet

Candidates for later modules, without papers so far:

- [ ] Ancient DNA
- [ ] Cell-free DNA and minimal residual disease
- [ ] eQTL mapping from raw data (module 13 only uses finished results)
- [ ] Rare-variant burden tests
- [ ] Phosphoproteomics
- [ ] Metatranscriptomics and viromics
- [ ] Imaging-based spatial data (Xenium, MERFISH, CosMx) and spatial proteomics
- [ ] Massively parallel reporter assays and deep mutational scanning
- [ ] Lineage tracing and clonal haematopoiesis
- [ ] Pangenome graphs as a reference
- [ ] Direct RNA sequencing and RNA modifications by nanopore
- [ ] RNA structure (SHAPE)
