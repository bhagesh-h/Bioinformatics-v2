# Benjamini-Hochberg

<!-- find: Benjamini-Hochberg|Benjamini -->

**In words.** The usual way to turn many p-values into a list with a known share of false results. It controls the false discovery rate.

**Formula.** Sort the $m$ p-values from small to large. Find the largest rank $k$ with $p_{(k)} \le \frac{k}{m}\,q$. Accept the first $k$. Here $q$ is the share of false results that we accept.

**Example.** Four p-values 0.001, 0.02, 0.03, 0.8 and $q = 0.05$. The limits are 0.0125, 0.025, 0.0375, 0.05. The first three pass.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 14: Bulk RNA-seq](../topics/topic-14-bulk-rna-seq.md), lesson `14b`; [Topic 28: Amplicon microbiome (16S)](../topics/topic-28-amplicon-microbiome-16s.md), lesson `28b`; [Topic 32: Metabolomics](../topics/topic-32-metabolomics.md), lesson `32c`; [Topic 33: Cytometry](../topics/topic-33-cytometry.md), lesson `33c`; [Topic 48: Affinity proteomics: Olink](../topics/topic-48-affinity-proteomics-olink.md), lesson `48b`.
<!-- END crossref:where -->
