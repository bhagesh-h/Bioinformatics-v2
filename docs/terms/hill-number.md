# Hill number

<!-- find: hill number|hill numbers|hill 1|hill 2 -->

**In words.** One family of diversity measures. The order q says how much weight the large groups get: q = 0 counts the groups, q = 1 is the exponential of the Shannon entropy, q = 2 weights the large ones more. The unit is always a number of equally large groups.

**Formula.** $D_q = \left(\sum_i p_i^{\,q}\right)^{1/(1-q)}$, with $p_i$ the share of group $i$.

**Example.** Ten clones of one cell each give 10 for every order. One clone of 91 cells and nine single cells give 10, 1.6 and 1.2.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 23: Immune repertoires](../topics/topic-23-immune-repertoires.md), lesson `23a`.
<!-- END crossref:where -->
