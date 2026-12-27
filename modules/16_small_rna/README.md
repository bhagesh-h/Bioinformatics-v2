# Topic 16: Small RNA

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-16-small-rna.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **16a** MicroRNAs: from short reads to genes | Which microRNAs are in a sample? And how do we recognise a microRNA that nobody has described before? | [Jupyter notebook](16a_from_reads_to_micrornas.ipynb) | [HTML](16a_from_reads_to_micrornas.html) |
| **16b** What does a microRNA do to its target genes? | A microRNA has 22 letters. Which messenger RNAs does it find? How strongly do they go down? And how well can we predict it from the sequence alone? | [Jupyter notebook](16b_targets_and_seeds.ipynb) | [HTML](16b_targets_and_seeds.html) |
| **16c** Can you trust the counts? Small RNA measured with a known answer | One microRNA has 10,000 reads, another one has 100. Is there really 100 times more of the first? And if a microRNA has twice as many reads in sample B as in sample A, is *that* true? | [R Markdown](16c_counts_with_a_known_answer.Rmd) | [HTML](16c_counts_with_a_known_answer.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh proteins                                             # the tools, once
docker build -t goldstandard/m16-proteins:1.0 modules/16_small_rna # settings for this module
DATA_RW=1 tools/render.sh m16-proteins modules/16_small_rna/16a_from_reads_to_micrornas.ipynb
DATA_RW=1 tools/render.sh m16-proteins modules/16_small_rna/16b_targets_and_seeds.ipynb
env/build.sh r                                                                                  # the tools, once
docker build -f modules/16_small_rna/Dockerfile.r -t goldstandard/m16-r:1.0 modules/16_small_rna # settings for this module
DATA_RW=1 tools/render.sh m16-r modules/16_small_rna/16c_counts_with_a_known_answer.Rmd
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| C. elegans small RNA reads and one genome cluster, the miRDeep2 tutorial | github rajewsky-lab/mirdeep2 | GPL-3 |
| hairpins and mature sequences of all described microRNAs | miRBase 23.1 | CC0 |
| hand-checked hairpins of worm and human, mature sequences of human | MirGeneDB | CC0 |
| messengers of HeLa cells after 17 microRNA transfections, with annotation and sequences | GEO GSE140217, NCBI nuccore | open (GEO) |
| counts of synthetic small RNA pools with known amounts, 25 sets of laboratory and protocol | GEO GSE94584 and GSE94585 | open (GEO) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
