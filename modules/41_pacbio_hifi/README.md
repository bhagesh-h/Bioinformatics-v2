# Topic 41: PacBio HiFi sequencing

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-41-pacbio-hifi-sequencing.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **41a** One molecule, read many times | A nanopore read of E. coli is about 96 per cent right. A PacBio HiFi read of the same species is 99.9 per cent right, and it comes off a machine whose raw signal is no cleaner. Where does the difference come from, what is left over when it is used up, and does the machine know how good each of its own reads is? | [Jupyter notebook](41a_one_molecule_read_many_times.ipynb) | [HTML](41a_one_molecule_read_many_times.html) |
| **41b** The genome that falls out | Lesson 40c needed 44 nanopore reads deep, an assembler, and a trained polisher to reach one error in 5,000 bases. What happens when the same genome is assembled from reads that are already 99.9 per cent right? How little of it is needed, and how would we know the answer was good with no reference? | [Jupyter notebook](41b_the_genome_that_falls_out.ipynb) | [HTML](41b_the_genome_that_falls_out.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh assembly                                                 # the tools, once
docker build -t goldstandard/m41-assembly:1.0 modules/41_pacbio_hifi  # plus Jupyter
DATA_RW=1 tools/render.sh m41-assembly modules/41_pacbio_hifi/41a_one_molecule_read_many_times.ipynb
DATA_RW=1 tools/render.sh m41-assembly modules/41_pacbio_hifi/41b_the_genome_that_falls_out.ipynb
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
