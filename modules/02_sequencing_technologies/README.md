# Topic 2: Sequencing technologies

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-2-sequencing-technologies.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **02** Sequencing technologies | What does a sequencer really measure, which errors does each machine make, and how much must you sequence? | [Jupyter notebook](02_sequencing_technologies.ipynb) | [HTML](02_sequencing_technologies.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh reads                                                              # the tools, once
docker build -t goldstandard/m02-reads:1.0 modules/02_sequencing_technologies   # plus Jupyter
DATA_RW=1 tools/render.sh m02-reads modules/02_sequencing_technologies/02_sequencing_technologies.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| E. coli K-12 MG1655, PacBio HiFi. First 24,000 reads (about 75x); the full run has 95,514 | SRA SRR10971019 (PRJNA603343) | INSDC open data |
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| E. coli K-12, a ciprofloxacin-resistant mutant, on a MinION, about 57,000 reads, 206 Mb | ENA ERR14686181 (PRJEB86481) | INSDC open data |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
