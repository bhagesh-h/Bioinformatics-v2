# Read identity

<!-- find: read identity|per cent identity|identity of a read -->

**In words.** The share of a read that matches the reference where it aligns, counting matches against matches plus mismatches plus inserted plus deleted bases. It is what a read actually achieved, as opposed to the quality the basecaller claimed for it.

**Formula.** $\text{identity} = \dfrac{M}{M + X + I + D}$ over one alignment

**Example.** The median nanopore read in this module achieved 0.9602, which is Q 14.00, against a median claimed quality of 13.72. The two agree in the middle and disagree at the ends, with a Spearman correlation of 0.938.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lessons `39b`, `39c`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lessons `40a`, `40c`; [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lesson `41a`.
<!-- END crossref:where -->
