# Probabilistic quotient normalisation

<!-- find: probabilistic quotient normalisation|quotient normalisation -->

**In words.** A way to divide out how concentrated a sample is. For every feature, divide the sample by a reference sample. Most features do not really differ, so most of those ratios are the dilution and nothing else. The median ratio is taken as the sample's factor.

**Formula.** With $x_{ij}$ the value of feature $i$ in sample $j$ and $r_i$ the reference, $f_j = \mathrm{median}_i (x_{ij} / r_i)$, and the corrected values are $x_{ij} / f_j$. The reference is usually the median sample after a first pass of total area normalisation.

**Why not the total.** Dividing by the sum of all features works only if the sum is unchanged. A few large features that really differ move the sum, and then every other feature in that sample is pushed the other way.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 32: Metabolomics](../topics/topic-32-metabolomics.md), lesson `32b`.
<!-- END crossref:where -->
