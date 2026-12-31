# Topic 14: Bulk RNA-seq

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-14-bulk-rna-seq.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **14a** Bulk RNA-seq, part A: from reads to a count matrix | You have the reads of six RNA-seq libraries. How do you turn them into a table of counts per gene, and how do you know that the table is right? | [Jupyter notebook](14a_reads_to_counts.ipynb) | [HTML](14a_reads_to_counts.html) |
| **14b** Bulk RNA-seq, part B: from counts to differentially expressed genes | You have a table of counts, genes in rows and samples in columns. Which genes differ between two conditions, by how much, and how far can you trust the list? | [R Markdown](14b_counts_to_results.Rmd) | [HTML](14b_counts_to_results.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh reads                                                  # the tools, once
docker build -t goldstandard/m14-reads:1.0 modules/14_bulk_rnaseq   # plus Jupyter
DATA_RW=1 PORT=8888 tools/run.sh m14-reads jupyter lab --ip 0.0.0.0 --no-browser
# or run everything and write the HTML page:
DATA_RW=1 tools/render.sh m14-reads modules/14_bulk_rnaseq/14a_reads_to_counts.ipynb
env/build.sh r                                                                                         # Bioconductor, once
docker build -f modules/14_bulk_rnaseq/Dockerfile.r -t goldstandard/m14-r:1.0 modules/14_bulk_rnaseq   # this module
DATA_RW=1 tools/render.sh m14-r modules/14_bulk_rnaseq/14b_counts_to_results.Rmd                       # run it, write the HTML
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Gene counts, airway smooth muscle cells of four donors, with and without dexamethasone | GEO GSE52778, Bioconductor airway | open (GEO) |
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
