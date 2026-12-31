# Topic 27: Hi-C and the 3D genome

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-27-hi-c-and-the-3d-genome.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **27a** Hi-C: from reads to a contact map | Which parts of the genome touch each other inside the nucleus? How do millions of short reads become a map of these contacts, and which reads must be thrown away? | [Jupyter notebook](27a_from_reads_to_a_contact_map.ipynb) | [HTML](27a_from_reads_to_a_contact_map.html) |
| **27b** Reading a contact map: distance, compartments and domains | A contact map is full of patterns: a dark diagonal, a chessboard, small squares. What does each pattern mean, and how do we turn it into numbers? | [Jupyter notebook](27b_distance_compartments_domains.ipynb) | [HTML](27b_distance_compartments_domains.html) |
| **27c** Loops, CTCF, and how the cell makes them | Some pairs of places meet much more often than their neighbours. How do we find these loops? And which proteins make them? | [Jupyter notebook](27c_loops_and_loop_extrusion.ipynb) | [HTML](27c_loops_and_loop_extrusion.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh hic                                                  # the tools, once
docker build -t goldstandard/m27-hic:1.0 modules/27_hic_3d_genome # settings for this module
DATA_RW=1 tools/render.sh m27-hic modules/27_hic_3d_genome/27a_from_reads_to_a_contact_map.ipynb
DATA_RW=1 tools/render.sh m27-hic modules/27_hic_3d_genome/27b_distance_compartments_domains.ipynb
DATA_RW=1 tools/render.sh m27-hic modules/27_hic_3d_genome/27c_loops_and_loop_extrusion.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Micro-C contact map of human fibroblasts, chr2 and chr17 | OSF 3h9js (cooltools examples) | open, see source |
| Hi-C reads of baker's yeast, mating types alpha (one run) and a (first 1.84 million pairs) | GSE73890, SRR2601842 and SRR2601851 | open, see source |
| Micro-C maps of mouse stem cells: untreated, without RAD21, without CTCF | OSF u75pd, 5xaut, xwy9j | open, see source |
| Genome of baker's yeast and the places of its centromeres | UCSC sacCer3 (SGD) | open, see source |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
