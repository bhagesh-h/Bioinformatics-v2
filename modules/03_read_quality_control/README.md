# Topic 3: Read quality control

**Status: 1 lesson written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-3-read-quality-control.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **03** Read quality control | You have new sequencing reads. Can you trust them, and should you trim them? | [Jupyter notebook](03_read_quality_control.ipynb) | [HTML](03_read_quality_control.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh reads                                                           # the tools, once
docker build -t goldstandard/m03-reads:1.0 modules/03_read_quality_control   # plus Jupyter
DATA_RW=1 tools/render.sh m03-reads modules/03_read_quality_control/03_read_quality_control.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Two reference RNAs with spike-ins of known amounts, three replicates each, reads of chr22 | genomedata.org rnaseq-tutorial | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
