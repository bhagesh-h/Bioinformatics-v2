# Topic 24: ChIP-seq, CUT&RUN and CUT&Tag

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-24-chip-seq-cutandrun-and-cutandtag.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **24a** ChIP-seq: from reads to peaks | At which places in the genome does a protein sit? And how sure can we be? | [Jupyter notebook](24a_chipseq_from_reads_to_peaks.ipynb) | [HTML](24a_chipseq_from_reads_to_peaks.html) |
| **24b** CUT&RUN and CUT&Tag: peaks when there is almost no background | Newer methods cut out only the DNA next to the protein. What changes in the data, and how do we find peaks then? | [Jupyter notebook](24b_cutandrun.ipynb) | [HTML](24b_cutandrun.html) |
| **24c** Does a protein bind differently? Differential binding | We have peaks from several samples. At which places does the protein bind more strongly in one condition than in the other? | [R Markdown](24c_differential_binding.Rmd) | [HTML](24c_differential_binding.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh epigenome                                                                    # the tools, once
docker build -t goldstandard/m24-epigenome:1.0 modules/24_chipseq_cutandrun_cutandtag     # settings for this module
DATA_RW=1 tools/render.sh m24-epigenome modules/24_chipseq_cutandrun_cutandtag/24a_chipseq_from_reads_to_peaks.ipynb
DATA_RW=1 tools/render.sh m24-epigenome modules/24_chipseq_cutandrun_cutandtag/24b_cutandrun.ipynb
env/build.sh r                                       # Bioconductor, once
docker build -f modules/24_chipseq_cutandrun_cutandtag/Dockerfile.r \
  -t goldstandard/m24-r:1.0 modules/24_chipseq_cutandrun_cutandtag
tools/render.sh m24-r modules/24_chipseq_cutandrun_cutandtag/24c_differential_binding.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| CTCF ChIP-seq, two replicates and input, chr20-22 | ENCODE ENCSR000DZN, control ENCSR000EYX | open (ENCODE) |
| CUT&RUN of CTCF and IgG, chr1 to 100 Mb, and the peaks written by SEACR | GitHub FredHutch/SEACR 5172210 | GPL-2 |
| Chromosome 1 of hg19 for the motif check | UCSC hg19 | public domain (UCSC) |
| Chromosome 1 of hg38 for the motif check | UCSC hg38 | public domain (UCSC) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
