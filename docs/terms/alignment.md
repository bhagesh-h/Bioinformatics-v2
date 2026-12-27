# Alignment

<!-- find: alignment|align|aligned -->

**In words.** Placing two sequences on top of each other so that equal letters stand together. Letters that do not fit are mismatches, and missing letters are gaps. For a read, the alignment says where in the genome it probably came from.

**Formula.** $\text{score} = \text{matches} \cdot a - \text{mismatches} \cdot b - \text{gaps} \cdot c$, where $a$ is the reward for a match, and $b$ and $c$ are the penalties.

**Example.** With $a = 1$, $b = 1$, $c = 2$: 10 matches, 1 mismatch and 1 gap give $10 - 1 - 2 = 7$.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 4: Sequence alignment](../topics/topic-4-sequence-alignment.md), lesson `04`; [Topic 5: Germline small variants](../topics/topic-5-germline-small-variants.md), lesson `05a`; [Topic 10: Phylogenetics](../topics/topic-10-phylogenetics.md), lesson `10a`; [Topic 14: Bulk RNA-seq](../topics/topic-14-bulk-rna-seq.md), lesson `14a`; [Topic 15: Isoforms, splicing and long-read RNA](../topics/topic-15-isoforms-splicing-and-long-read-rna.md), lesson `15a`; [Topic 34: Protein sequence and structure](../topics/topic-34-protein-sequence-and-structure.md), lesson `34a`.
<!-- END crossref:where -->
