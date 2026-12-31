# Topic 4: Sequence alignment

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-4-sequence-alignment.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **04** Sequence alignment | Where in the genome does a read come from, and how sure are we? And how do we see that two proteins are related? | [Jupyter notebook](04_sequence_alignment.ipynb) | [HTML](04_sequence_alignment.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh reads                                                      # the tools, once
docker build -t goldstandard/m04-reads:1.0 modules/04_sequence_alignment   # plus Jupyter
DATA_RW=1 tools/render.sh m04-reads modules/04_sequence_alignment/04_sequence_alignment.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Human proteins, globin family alignment, crystals 1TUP, 1C26, 1MBN and 1A3N, and 213 AlphaFold models | UniProt, PDB, AlphaFold DB | CC BY 4.0 / CC0 |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
