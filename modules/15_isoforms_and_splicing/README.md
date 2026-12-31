# Topic 15: Isoforms, splicing and long-read RNA

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-15-isoforms-splicing-and-long-read-rna.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **15a** Isoforms, part A: which versions of a gene are there, and how much of each? | One gene can make several different messages. Which ones are in the sample, and in what amounts? And do long reads answer this better than short reads? | [Jupyter notebook](15a_find_and_count_isoforms.ipynb) | [HTML](15a_find_and_count_isoforms.html) |
| **15b** Isoforms, part B: do the shares change? | Two groups of samples. A gene can change its amount, or it can change the mixture of its isoforms. How do we find the second kind of change? | [R Markdown](15b_do_the_shares_change.Rmd) | [HTML](15b_do_the_shares_change.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh reads                                                              # the tools, once
docker build -t goldstandard/m15-reads:1.0 modules/15_isoforms_and_splicing     # plus Jupyter, pyreadr and oarfish
DATA_RW=1 tools/render.sh m15-reads modules/15_isoforms_and_splicing/15a_find_and_count_isoforms.ipynb
env/build.sh r                                                                                                       # Bioconductor, once
docker build -f modules/15_isoforms_and_splicing/Dockerfile.r -t goldstandard/m15-r:1.0 modules/15_isoforms_and_splicing   # this module
tools/render.sh m15-r modules/15_isoforms_and_splicing/15b_do_the_shares_change.Rmd                                    # run it, write the HTML
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Sequin spike-ins with known isoforms and amounts (mixtures V1 and V2), nanopore and Illumina reads, 40 % and 10 % of the reads. The pasilla exon counts of part B come with the Bioconductor package | SG-NEx, AWS open data sg-nex-data | open (AWS open data) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
