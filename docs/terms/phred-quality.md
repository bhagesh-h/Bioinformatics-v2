# Phred quality

<!-- find: Phred|Phred quality|quality score|Q score -->

**In words.** A base quality written as $Q = -10\log_{10} p$, where $p$ is the chance that the base is wrong. Q 10 is one error in ten, Q 20 one in a hundred, Q 30 one in a thousand. A read-level quality has to be computed from the error probabilities and converted back, never as the mean of the Q values.

**Formula.** $Q_{\text{read}} = -10\log_{10}\!\left(\frac{1}{L}\sum_i 10^{-Q_i/10}\right)$

**Example.** One read of 2,799 bases has a mean Q value of 16.07, which claims one error in forty. Averaging the error probabilities instead and converting back gives Q 9.81, one error in ten, four times worse and much closer to what the read achieved.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 2: Sequencing technologies](../topics/topic-2-sequencing-technologies.md), lesson `02`; [Topic 3: Read quality control](../topics/topic-3-read-quality-control.md), lesson `03`; [Topic 25: ATAC-seq](../topics/topic-25-atac-seq.md), lesson `25a`; [Topic 37: CRISPR screens](../topics/topic-37-crispr-screens.md), lesson `37b`; [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40a`; [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lesson `41a`.
<!-- END crossref:where -->
