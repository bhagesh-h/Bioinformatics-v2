# Topic 9: Genome annotation

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-9-genome-annotation.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **09a** Where are the genes? A gene finder for bacteria | An assembly is a long row of four letters. How does a program find the genes in it, without knowing any gene before? | [Jupyter notebook](09a_finding_genes_in_bacteria.ipynb) | [HTML](09a_finding_genes_in_bacteria.html) |
| **09b** What do the genes do? Names from relatives | A gene finder gives us places in the genome, but no names. Where do names such as *dnaE* or "DNA polymerase" come from, and when can we trust them? | [Jupyter notebook](09b_names_for_genes.ipynb) | [HTML](09b_names_for_genes.html) |
| **09c** Genes with introns: finding human genes | In bacteria, a gene is one piece. In humans, it is cut into many short pieces with long gaps between them. How does a program find the pieces, and how much do RNA reads help? | [Jupyter notebook](09c_genes_with_introns.ipynb) | [HTML](09c_genes_with_introns.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh assembly
docker build -t goldstandard/m08-assembly:1.0 modules/08_genome_assembly
docker build -t goldstandard/m09-assembly:1.0 modules/09_genome_annotation
DATA_RW=1 tools/render.sh m09-assembly modules/09_genome_annotation/09a_finding_genes_in_bacteria.ipynb
DATA_RW=1 tools/render.sh m09-assembly modules/09_genome_annotation/09b_names_for_genes.ipynb
env/build.sh reads
docker build -t goldstandard/m14-reads:1.0 modules/14_bulk_rnaseq
docker build -f modules/09_genome_annotation/Dockerfile.reads -t goldstandard/m09-reads:1.0 modules/09_genome_annotation
DATA_RW=1 tools/render.sh m09-reads modules/09_genome_annotation/09c_genes_with_introns.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
