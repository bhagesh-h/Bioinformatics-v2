# Topic 7: Structural and copy-number variants

**Status: 2 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-7-structural-and-copy-number-variants.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **07a** Structural variants: finding changes that are longer than a read | How do we find changes that are longer than a read? | [Jupyter notebook](07a_finding_structural_variants.ipynb) | [HTML](07a_finding_structural_variants.html) |
| **07b** Structural variants: when are two the same, how common are they, what do they do? | We have a list of structural variants. Is it right, are the variants common, and do they matter? | [Jupyter notebook](07b_comparing_and_interpreting.ipynb) | [HTML](07b_comparing_and_interpreting.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh variants                                                         # the tools, once
docker build -t goldstandard/m07-variants:1.0 modules/07_structural_variants  # settings for this module
DATA_RW=1 tools/render.sh m07-variants modules/07_structural_variants/07a_finding_structural_variants.ipynb
DATA_RW=1 tools/render.sh m07-variants modules/07_structural_variants/07b_comparing_and_interpreting.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Single chromosomes of GRCh38 for the region-sized human examples | UCSC hg38 | public domain (UCSC) |
| HG002, both ends of chr20: PacBio HiFi Revio (48x), Illumina NovaSeq (30x), the draft T2T-Q100 structural variant benchmark, and the gnomAD-SV v4.1 list of chr20 | GIAB defrabb V0.020 | public domain (NIST) |
| Tumour line HCC1395 and matched normal HCC1395BL, WGS, region chr20:31.5-50 Mb, with the consensus truth set | SEQC2 (PRJNA489865) | public domain (NCBI) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
