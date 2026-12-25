# Mapping quality

<!-- find: mapping quality|mapping qualities|MAPQ -->

**In words.** How sure the program is that a read belongs to this place and not to another one. It says nothing about how well the letters fit.

**Formula.** $\text{MAPQ} = -10 \log_{10} P(\text{the place is wrong})$

**Example.** A read that fits two places equally well: the chance of a wrong place is 0.5, so the value is about 3. Many programs write 0.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 4: Sequence alignment](../topics/topic-4-sequence-alignment.md), lesson `04`; [Topic 5: Germline small variants](../topics/topic-5-germline-small-variants.md), lesson `05a`; [Topic 6: Somatic variants and cancer genomes](../topics/topic-6-somatic-variants-and-cancer-genomes.md), lesson `06a`; [Topic 24: ChIP-seq, CUT&RUN and CUT&Tag](../topics/topic-24-chip-seq-cutandrun-and-cutandtag.md), lesson `24a`; [Topic 25: ATAC-seq](../topics/topic-25-atac-seq.md), lesson `25a`.
<!-- END crossref:where -->
