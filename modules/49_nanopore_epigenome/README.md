# 49 · Epigenome with nanopore reads

<!-- written by tools/planned_modules.py -->

**Status: planned.** The lessons of this module are not written yet.

**The question.** One long DNA molecule carries its sequence, its methylation and, after a trick in the lab, its open chromatin and its bound proteins. How do we read all of this from the same molecule?

**Biology.** 5mC and 5hmC stay on the DNA because nothing is copied and no bisulfite is used; the two parental copies told apart on one read; imprinted genes; enzymes that write a mark on open DNA (GpC or adenine) or next to one protein; repeats and centromeres that short reads cannot reach.

**Mathematics.** From the raw signal to a probability for each base (hidden Markov model, neural network); the threshold on this probability and its two kinds of error; share of methylated reads as a binomial number with its interval; phasing as a vote over heterozygous positions; difference between the two copies as a test on reads; runs of protected letters as footprints on one molecule.

| step | papers |
|---|---|
| Modified bases from the signal | [Simpson 2017](https://doi.org/10.1038/nmeth.4184), [Rand 2017](https://doi.org/10.1038/nmeth.4189) |
| How good are the calls | [Yuen 2021](https://doi.org/10.1038/s41467-021-23778-6), [Liu 2021](https://doi.org/10.1186/s13059-021-02510-z), [Sigurpalsdottir 2024](https://doi.org/10.1186/s13059-024-03207-9), [Kulkarni 2026](https://doi.org/10.1038/s41467-026-75183-6) |
| Methylation of each parental copy | [Akbari 2021](https://doi.org/10.1186/s13059-021-02283-5), [Kolmogorov 2023](https://doi.org/10.1038/s41592-023-01993-x) |
| Look at single molecules | [Cheetham 2022](https://doi.org/10.1093/bioinformatics/btac292) |
| Open chromatin and methylation on one molecule | [Lee 2020](https://doi.org/10.1038/s41592-020-01000-7), [Shipony 2020](https://doi.org/10.1038/s41592-019-0730-2), [Stergachis 2020](https://doi.org/10.1126/science.aaz1646) |
| Where a protein sits, on long molecules | [Altemose 2022](https://doi.org/10.1038/s41592-022-01475-6) |
| Regions that short reads cannot reach | [Gershman 2022](https://doi.org/10.1126/science.abj5089) |
| An aging clock from nanopore methylation | [Găitănaru 2025](https://doi.org/10.3390/epigenomes9030025) |

The pictures in `figures/` were fetched ahead of time from open access papers.
