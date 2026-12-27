# TM-score

<!-- find: tm-score -->

**In words.** A score from 0 to 1 for how alike two protein shapes are. Each pair of amino acids gives its own points, so one loose end does little harm. Above 0.5 two proteins mostly have the same fold.

**Formula.** $\mathrm{TM} = \tfrac{1}{L}\sum_i \dfrac{1}{1+(d_i/d_0)^2}$, with $d_0 = 1.24\sqrt[3]{L-15}-1.8$ and $L$ the length of the protein.

**Example.** Whale myoglobin and human haemoglobin alpha have 27 % equal letters and a TM-score of 0.84.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 34: Protein sequence and structure](../topics/topic-34-protein-sequence-and-structure.md), lesson `34c`.
<!-- END crossref:where -->
