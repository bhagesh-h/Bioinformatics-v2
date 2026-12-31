# Topic 39: Viral genomics and viromes

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-39-viral-genomics-and-viromes.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **39a** Which pieces are virus | Bacteria can be named from one gene that every one of them carries. Viruses have no such gene. Given a pile of DNA, how do we decide which pieces came from a virus, and how do we find a virus that is sitting inside a bacterial genome? | [Jupyter notebook](39a_which_pieces_are_virus.ipynb) | [HTML](39a_which_pieces_are_virus.html) |
| **39b** Is the piece a whole virus? | Lesson 39a ended with ten sequences that geNomad calls virus. A piece of a virus is also a virus, so that call says nothing about how much of a genome we are holding. How much of each genome is there, how much of what is left is host DNA that should not be there, and when can we say a genome is finished? | [Jupyter notebook](39b_is_the_piece_a_whole_virus.ipynb) | [HTML](39b_is_the_piece_a_whole_virus.html) |
| **39c** Naming it, grouping it, and finding its host | We have ten viral sequences, and for five of them we know how much of a genome is there. None of that says what they are. What can we call a virus when its closest named relative is far away, which of our sequences belong together, and which bacterium does each one infect? | [Jupyter notebook](39c_naming_grouping_and_the_host.ipynb) | [HTML](39c_naming_grouping_and_the_host.html) |

## How to run them

From the top folder of the repository:

```bash
env/build.sh viral                                                    # the tools, once
docker build -t goldstandard/m39-viral:1.0 modules/39_viral_genomics  # this module
DATA_RW=1 tools/render.sh m39-viral modules/39_viral_genomics/39a_which_pieces_are_virus.ipynb
DATA_RW=1 tools/render.sh m39-viral modules/39_viral_genomics/39b_is_the_piece_a_whole_virus.ipynb
DATA_RW=1 tools/render.sh m39-viral modules/39_viral_genomics/39c_naming_grouping_and_the_host.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Reference genome, proteins and annotation of E. coli K-12 MG1655 | RefSeq GCF_000005845.2 | public domain (NCBI) |
| Prophages inside the E. coli K-12 genome, plus five known phage genomes as positive controls | RefSeq, reuses the E. coli genome of module 04 | public domain (NCBI) |
| Marker and classifier database that geNomad needs. 842 MB: ask first | Zenodo 14886553 | CC BY 4.0 |
| Reference viral genomes and marker genes that CheckV needs. 1.7 GB | CheckV release v1.5 | public domain (JGI) |
| Five finished bacterial genomes used as candidate hosts for phage host prediction. 6.8 MB | RefSeq | public domain (NCBI) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
