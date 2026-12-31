# Topic 8: Genome assembly

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-8-genome-assembly.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **08a** Genome assembly: why is it hard? | A sequencing machine gives millions of short pieces of a genome. Nobody tells us where they belong. How do we put them together, and why does it so often stay incomplete? | [Jupyter notebook](08a_why_assembly_is_hard.ipynb) | [HTML](08a_why_assembly_is_hard.html) |
| **08b** Three real assemblies, and how to judge them | We put the genome of *E. coli* together from short reads and from long reads. Which result is better, and how can we find its errors, also when no known genome exists? | [Jupyter notebook](08b_three_assemblies.ipynb) | [HTML](08b_three_assemblies.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh assembly                                                          # the tools, once
docker build -t goldstandard/m08-assembly:1.0 modules/08_genome_assembly       # adds Jupyter
DATA_RW=1 tools/render.sh m08-assembly modules/08_genome_assembly/08a_why_assembly_is_hard.ipynb
DATA_RW=1 tools/render.sh m08-assembly modules/08_genome_assembly/08b_three_assemblies.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514 | SRA SRR10971019 (PRJNA603343) | INSDC open data |
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
