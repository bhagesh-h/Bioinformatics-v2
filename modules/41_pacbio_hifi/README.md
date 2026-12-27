# 41 · PacBio HiFi sequencing

**Status: planned.** The lessons of this module are not written yet.

**The question.** How does reading the same molecule many times make a long read accurate?

**Biology.** A circular library, the polymerase going round and round, subreads of one molecule; the kinetics of the polymerase reveal modified bases; full-length transcripts without assembly.

**Mathematics.** Consensus of subreads, accuracy against the number of passes; quality as $Q=-10\log_{10}P(\text{error})$; interpulse duration for methylation; the transformer that replaces the old consensus.

## Planned steps

| step | papers |
|---|---|
| Circular consensus | [Wenger 2019](https://doi.org/10.1038/s41587-019-0217-9) |
| Better consensus by deep learning | [Baid 2023](https://doi.org/10.1038/s41587-022-01435-7) |
| Methylation from the polymerase | [Flusberg 2010](https://doi.org/10.1038/nmeth.1459), [Ni 2023](https://doi.org/10.1038/s41467-023-39784-9) |
| Full-length transcripts | [Shi 2023](https://doi.org/10.1038/s41467-023-38324-9), [Guizard 2023](https://doi.org/10.1093/bioinformatics/btad150) |
| Assembly with HiFi | [Cheng 2021](https://doi.org/10.1038/s41592-020-01056-5), [Nurk 2022](https://doi.org/10.1126/science.abj6987) |

---

[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)
