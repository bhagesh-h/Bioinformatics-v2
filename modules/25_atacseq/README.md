# Topic 25: ATAC-seq

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-25-atac-seq.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **25a** ATAC-seq: from reads to open chromatin | Which parts of the genome are open, so that proteins can reach the DNA? How do we get from the reads to a list of open places, and how do we know that the experiment worked? | [Jupyter notebook](25a_atacseq_from_reads_to_peaks.ipynb) | [HTML](25a_atacseq_from_reads_to_peaks.html) |
| **25b** ATAC-seq: footprints of proteins | A protein that sits on the DNA protects it from the enzyme Tn5. This leaves a small hole in the cuts. Can we use these holes to tell *which* proteins are bound, and how they differ between two kinds of cells? | [Jupyter notebook](25b_footprints.ipynb) | [HTML](25b_footprints.html) |
| **25c** ATAC-seq: what opens and closes? Comparing conditions | We have ATAC-seq from cells with and without a treatment. Which places open or close? Which proteins are behind it? And how much does the answer depend on the way we scale the samples? | [R Markdown](25c_differential_accessibility.Rmd) | [HTML](25c_differential_accessibility.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh epigenome                                              # the tools, once
docker build -t goldstandard/m25-epigenome:1.0 modules/25_atacseq   # settings for this module
DATA_RW=1 tools/render.sh m25-epigenome modules/25_atacseq/25a_atacseq_from_reads_to_peaks.ipynb
DATA_RW=1 tools/render.sh m25-epigenome modules/25_atacseq/25b_footprints.ipynb
env/build.sh r                                       # Bioconductor, once
docker build -f modules/25_atacseq/Dockerfile.r -t goldstandard/m25-r:1.0 modules/25_atacseq
DATA_RW=1 tools/render.sh m25-r modules/25_atacseq/25c_differential_accessibility.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| CTCF ChIP-seq, two replicates and input, chr20-22 | ENCODE ENCSR000DZN, control ENCSR000EYX | open (ENCODE) |
| ATAC-seq of 50,000 GM12878 cells, enriched for chr22 | SRA SRR891268, Zenodo 3862793 | CC BY 4.0 (Zenodo) |
| Deep ATAC-seq of GM12878 and K562, first replicate, chr20, and the GM12878 peak list | ENCODE ENCSR637XSC, ENCSR868FGK | open (ENCODE) |
| ATAC-seq counts of 145 macrophage samples in four conditions | Zenodo 1188300 | CC BY 4.0 |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
