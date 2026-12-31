# Arcsinh and cofactor

<!-- find: arcsinh|cofactor -->

**In words.** A scale for cytometry data. It is a straight line near zero and a logarithm for large values, so it also works for values below zero. The cofactor says where one turns into the other.

**Formula.** $\mathrm{arcsinh}(x/c) = \ln\left(\dfrac{x}{c} + \sqrt{\dfrac{x^2}{c^2} + 1}\right)$, with $c$ the cofactor.

**Example.** With $c = 5$ a count of 100 becomes 3.7 and a count of 1,000 becomes 6.0.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 33: Cytometry](../topics/topic-33-cytometry.md), lessons `33a`, `33b`, `33c`.
<!-- END crossref:where -->
