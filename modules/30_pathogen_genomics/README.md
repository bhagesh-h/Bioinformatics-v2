# Topic 30: Pathogen genomics

**Status: 3 lessons written and run.** Summary with the equations and sources: [topic page](../../docs/topics/topic-30-pathogen-genomics.md).

## Lessons

| lesson | the question | source | page |
|---|---|---|---|
| **30a** From tiled amplicons to a consensus genome | A swab from a patient holds a little virus RNA and a great deal of human RNA. How do we read the whole virus genome out of it, and how do we know that the genome we get is right? | [Jupyter notebook](30a_from_amplicons_to_a_consensus_genome.ipynb) | [HTML](30a_from_amplicons_to_a_consensus_genome.html) |
| **30b** Rare variants inside one patient | The virus genomes inside one patient are not all the same. How rare can a variant be so that we still find it? And how do we know that it is real? | [Jupyter notebook](30b_rare_variants_inside_one_patient.ipynb) | [HTML](30b_rare_variants_inside_one_patient.html) |
| **30c** From a bacterial genome to a resistance report | A patient has an infection with *Klebsiella pneumoniae*. The laboratory grows the bacterium and tests it against one drug after another, which takes a day or two. The genome can be read in the same time. Does the genome say which drug still works, and how often is it right? | [Jupyter notebook](30c_from_a_genome_to_a_resistance_report.ipynb) | [HTML](30c_from_a_genome_to_a_resistance_report.html) |

## How to run them

From the top folder of the repository:

```bash
DATA_RW=1 tools/render.sh m30-pathogen modules/30_pathogen_genomics/30a_from_amplicons_to_a_consensus_genome.ipynb
DATA_RW=1 tools/render.sh m30-pathogen modules/30_pathogen_genomics/30b_rare_variants_inside_one_patient.ipynb
DATA_RW=1 tools/render.sh m30-pathogen modules/30_pathogen_genomics/30c_from_a_genome_to_a_resistance_report.ipynb
```

## Data

The lessons download what they need.

| data | from | licence |
|---|---|---|
| Reference genome Wuhan-Hu-1 | RefSeq NC_045512.2 | public domain (NCBI) |
| Primer places and reference of the ARTIC V3 tiled scheme | artic-network/primer-schemes, nCoV-2019 V3 | MIT |
| ARTIC V3 reads: two synthetic controls, two patient swabs, and 32 mixtures of two known RNAs | SRA PRJNA682212 | INSDC open data |
| 99 complete Klebsiella pneumoniae genomes with their laboratory susceptibility results | NCBI PRJNA717739 (RefSeq assemblies and BioSample antibiograms) | public domain (NCBI) |
| The curated catalogue and models that AMRFinderPlus searches | NCBI Bacterial Antimicrobial Resistance Reference Gene Database | public domain (NCBI) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
