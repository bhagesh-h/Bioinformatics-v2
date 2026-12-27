# Rank aggregation

<!-- find: rank aggregation -->

**In words.** A way of turning several ranked measurements into one score. Each guide of a gene gets its position in the whole list as a share between 0 and 1. The score asks how surprising the best of those positions is for its rank, which keeps one strong guide from deciding alone.

**Formula.** $\rho = \min_{i\,:\,r_i \le \alpha} \mathrm{Beta}(r_i;\, i,\, k - i + 1)$, with $r_i$ the $i$-th smallest share of $k$ guides and $\alpha$ a cutoff, 0.25 in MAGeCK.

**Example.** Fed with MAGeCK's own guide p values, the rule returns the same 100 best genes as MAGeCK and 499 of the same 500.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 37: CRISPR screens](../topics/topic-37-crispr-screens.md), lesson `37b`.
<!-- END crossref:where -->
