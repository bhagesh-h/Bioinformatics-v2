# Similarity network fusion

<!-- find: similarity network fusion -->

**In words.** A way of joining kinds of measurement without a shared set of factors. Each view becomes a network of patients, every patient keeping only the nearest neighbours. A few rounds then pull each network towards the others, and the groups are cut out of the one network that is left.

**Formula.** $W_m^{(t+1)} = S_m \times \left( \dfrac{1}{M-1} \sum_{l \neq m} W_l^{(t)} \right) \times S_m^{\top}$, with $S_m$ the nearest neighbours of view $m$.

**Example.** On 121 leukaemia patients the fused network splits in two groups that match the IGHV status for 95.5 per cent of them, against 93.8 per cent for the methylation alone and 51.8 per cent for the messenger RNA.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 36: Networks and multi-omics](../topics/topic-36-networks-and-multi-omics.md), lesson `36c`.
<!-- END crossref:where -->
