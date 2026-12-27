# Topic 5: Germline small variants

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-5-germline-small-variants.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **05a** Germline small variants: from reads to calls | At which positions does this person differ from the reference genome, and which of these calls are real? | [Jupyter notebook](05a_from_reads_to_calls.ipynb) | [HTML](05a_from_reads_to_calls.html) |
| **05b** Germline small variants: a family, and what a variant means | Which variants did a child inherit, which ones are new, and does any of them matter? | [Jupyter notebook](05b_family_and_meaning.ipynb) | [HTML](05b_family_and_meaning.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh variants                                                        # the tools, once
docker build -t goldstandard/m05-variants:1.0 modules/05_germline_variants   # settings for this module
DATA_RW=1 tools/render.sh m05-variants modules/05_germline_variants/05a_from_reads_to_calls.ipynb
docker build -t goldstandard/m05-variants:1.0 modules/05_germline_variants
DATA_RW=1 tools/render.sh m05-variants modules/05_germline_variants/05b_family_and_meaning.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| HG002, HG003, HG004: Illumina reads, truth sets and difficult regions for chr20:10-13 Mb, cut out of the remote files by the lesson | GIAB NIST HiSeq 60x, NISTv4.2.1, stratifications v3.6; ClinVar; gnomAD v4.1 | public domain (NIST, NCBI); gnomAD open |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
