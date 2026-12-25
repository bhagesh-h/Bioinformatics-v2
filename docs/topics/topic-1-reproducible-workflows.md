# Topic 1: Reproducible workflows

**Notebook:** `01` [Python](../../modules/01_reproducible_workflows/01_reproducible_workflows.ipynb), step 1 of 31 in the [reading order](../guide/reading-order.md).

## The question

How can somebody else, or you in two years, get the same result?

## The biology in one picture

![Folder structure of a sample project](../../modules/01_reproducible_workflows/figures/Noble2009_fig1.jpg)

**Figure 1. One project, one folder.** Large names are folders, small names are files. `msms` is the project. `doc` holds the paper, `data` the raw data, `src` the source code, `bin` the programs, `results` the experiments. Data and results are sorted by date, written as year, month, day, so that they stand in the right order. Each data folder has a `README` that says who downloaded the files, from where and when. The script `runall` runs a whole experiment again.

**What to take from it:** somebody who does not know the project should understand from the folders what was done and why.

*Source: Fig. 1 of Noble (2009), PLoS Computational Biology 5:e1000424, [10.1371/journal.pcbi.1000424](https://doi.org/10.1371/journal.pcbi.1000424). CC BY.*

## Key equations

**A [workflow](../terms/workflow.md) is a graph.** Each job is a point. An arrow from $a$ to $b$ means that $b$ needs the result of $a$. No path may lead back to its start, because then no job could begin. Such a graph is called a **directed acyclic graph**, in short DAG.

**What must run again?** If $x$ changes, exactly those jobs must run again that can be reached from $x$ by following the arrows:

$$R(x) = \{\, j : \text{there is a path from } x \text{ to } j \,\} \tag{1.1}$$

*Example.* Three samples are [trimmed](../terms/trimming.md), then measured, then joined in one table. That makes $3 + 3 + 1 = 7$ jobs. If the data of one sample change, its trimming, its measurement and the table must run again. That makes 3 jobs.

**How fast can it be?** Let $T_1$ be the time of all jobs added up, and $T_\infty$ the time of the longest chain of jobs that wait for each other. With $p$ cores (and one core per job) the time $T_p$ cannot be shorter than

$$T_p \;\ge\; \max\left(\frac{T_1}{p},\; T_\infty\right) \tag{1.2}$$

The first limit says that work must be done by somebody. The second says that a chain cannot be split. From a certain $p$ on, more cores do not help.

## The steps, and where they come from

| Step | Tool | Why | Source |
|---|---|---|---|
| Folders and names | one folder per project, dates, README | others can find their way | Noble 2009, Wilson 2017 |
| Data and their description | checksum, source, date, licence | we know what we have | Wilkinson 2016, Sandve 2013 |
| Software | conda and Bioconda, then a container | same versions everywhere | Grüning 2018, da Veiga Leprevost 2017, Kurtzer 2017 |
| Order of the steps | Snakemake or Nextflow | only the needed steps run again | Mölder 2021, Di Tommaso 2017† |
| Ready-made pipelines | nf-core | tested and maintained by many people | Ewels 2020 |
| Rules for daily work | ten simple rules | a good checklist | Sandve 2013 |

## Diagnostics

- [ ] One folder per project, with a README that says what it is and how to run it.
- [ ] Raw data are write-protected, have a second copy, and their source, date and checksum are written down.
- [ ] Every step is in a script or a workflow. None is done by hand.
- [ ] Settings stand in one file.
- [ ] Every random step has a seed.
- [ ] Software versions are fixed: a conda file or a container.
- [ ] Scripts are under version control, for example with git.
- [ ] I started once from an empty folder and got the same result.

## What goes wrong

* **Steps done by hand** cannot be repeated by a program. If you cannot avoid one, write it down (Sandve *et al.*, 2013).
* **"Latest version"** means something else next year. Write exact versions.
* **An old result next to a failed run** looks like a new one (step 3).
* **Settings hidden in scripts.** Put them in one settings file.
* **Raw data in the results folder**, or results in the data folder. Then nobody knows what can be deleted.

## Real data to try

The lessons download these open data themselves.

| Data | Where from | Licence |
|---|---|---|
| E. coli K-12, Illumina MiSeq paired reads, complete run | SRA DRR171217 | INSDC open data |

## Sources

- da Veiga Leprevost F, et al. (2017). BioContainers: an open-source and community-driven framework for software standardization. *Bioinformatics (Oxford, England)* 33:2580-2582. [doi](https://doi.org/10.1093/bioinformatics/btx192)
- Di Tommaso P, et al. (2017). Nextflow enables [reproducible](../terms/reproducibility.md) computational workflows. *Nature biotechnology* 35:316-319. [doi](https://doi.org/10.1038/nbt.3820)
- Ewels PA, et al. (2020). The nf-core framework for community-curated bioinformatics pipelines. *Nature biotechnology* 38:276-278. [doi](https://doi.org/10.1038/s41587-020-0439-x)
- Grüning B, et al. (2018). Bioconda: sustainable and comprehensive software distribution for the life sciences. *Nature methods* 15:475-476. [doi](https://doi.org/10.1038/s41592-018-0046-7)
- Kurtzer GM, Sochat V, Bauer MW (2017). Singularity: Scientific containers for mobility of compute. *PloS one* 12:e0177459. [doi](https://doi.org/10.1371/journal.pone.0177459)
- Mölder F, et al. (2021). Sustainable data analysis with Snakemake. *F1000Research* 10:33. [doi](https://doi.org/10.12688/f1000research.29032.3)
- Noble WS (2009). A quick guide to organizing computational biology projects. *PLoS computational biology* 5:e1000424. [doi](https://doi.org/10.1371/journal.pcbi.1000424)
- Sandve GK, Nekrutenko A, Taylor J, Hovig E (2013). Ten simple rules for reproducible computational research. *PLoS computational biology* 9:e1003285. [doi](https://doi.org/10.1371/journal.pcbi.1003285)
- Wilkinson MD, et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific data* 3:160018. [doi](https://doi.org/10.1038/sdata.2016.18)
- Wilson G, et al. (2017). Good enough practices in scientific computing. *PLoS computational biology* 13:e1005510. [doi](https://doi.org/10.1371/journal.pcbi.1005510)

<!-- BEGIN crossref:nav -->
---

Next: [Topic 2: Sequencing technologies](topic-2-sequencing-technologies.md) | [All topics](../../README.md#topics)
<!-- END crossref:nav -->
