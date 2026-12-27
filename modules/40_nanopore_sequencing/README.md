# 40 · Nanopore sequencing

**Status: planned.** The lessons of this module are not written yet.

**The question.** What can a nanopore read that short reads cannot, and how far can we trust it?

**Biology.** DNA or RNA pulled through a protein pore; the current depends on several bases at once; modified bases change the current; RNA can be read directly, without copying.

**Mathematics.** The signal as a hidden Markov or neural model; CTC loss for basecalling; read identity against reference identity; consensus accuracy against depth; log-likelihood ratio for a modified base.

## Planned steps

| step | papers |
|---|---|
| Basecalling, and how good it is | [Wick 2019](https://doi.org/10.1186/s13059-019-1727-y), [Pagès-Gallego 2023](https://doi.org/10.1186/s13059-023-02903-2) |
| Modified bases from the signal | [Simpson 2017](https://doi.org/10.1038/nmeth.4184), [Flusberg 2010](https://doi.org/10.1038/nmeth.1459) |
| Which methylation caller | [Liu 2021](https://doi.org/10.1186/s13059-021-02510-z), [Yuen 2021](https://doi.org/10.1038/s41467-021-23778-6), [Kulkarni 2026](https://doi.org/10.1038/s41467-026-75183-6) |
| Direct RNA | [Garalde 2018](https://doi.org/10.1038/nmeth.4577), [Workman 2019](https://doi.org/10.1038/s41592-019-0617-2), [Chen 2025](https://doi.org/10.1038/s41592-025-02623-4) |
| Variants from long reads | [Zheng 2022](https://doi.org/10.1038/s43588-022-00387-x), [Hall 2024](https://doi.org/10.7554/elife.98300) |
| Assembly from nanopore alone | [Koren 2024](https://doi.org/10.1101/gr.279334.124) |
| The human genome by long reads | [Jain 2018](https://doi.org/10.1038/nbt.4060), [Logsdon 2020](https://doi.org/10.1038/s41576-020-0236-x) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
