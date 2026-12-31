# Topic 40: Nanopore sequencing

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-40-nanopore-sequencing.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **40a** One long read, and how much of it is right | A nanopore read can be seventy thousand letters long, and about one letter in twenty of it is wrong. Which letters are wrong, can the machine tell us in advance which read to trust, and what do we get for living with that error rate? | [Jupyter notebook](40a_one_long_read.ipynb) | [HTML](40a_one_long_read.html) |
| **40b** From many wrong reads to one right answer | Every read is four per cent wrong. Lay forty of them on top of each other and most of that disappears. How much disappears, what is left, and can we pick out the one letter in this genome that makes the bacterium survive an antibiotic? | [Jupyter notebook](40b_from_reads_to_consensus.ipynb) | [HTML](40b_from_reads_to_consensus.html) |
| **40c** A genome from nanopore reads alone | No reference, no short reads, nothing but 57,000 noisy long reads. Can we put the chromosome back together, how right is the result, and does it tell us anything that mapping to a reference could not? | [Jupyter notebook](40c_assembly_from_nanopore.ipynb) | [HTML](40c_assembly_from_nanopore.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh nanopore                                                       # the tools, once
docker build -t goldstandard/m40-nanopore:1.0 modules/40_nanopore_sequencing  # plus Jupyter
DATA_RW=1 tools/render.sh m40-nanopore modules/40_nanopore_sequencing/40a_one_long_read.ipynb
env/build.sh nanopore                                                         # the tools, once
DATA_RW=1 tools/render.sh m40-nanopore modules/40_nanopore_sequencing/40b_from_reads_to_consensus.ipynb
DATA_RW=1 tools/render.sh m40-nanopore modules/40_nanopore_sequencing/40c_assembly_from_nanopore.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| E. coli K-12, a ciprofloxacin-resistant mutant, on a MinION, about 57,000 reads, 206 Mb | ENA ERR14686181 (PRJEB86481) | INSDC open data |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
