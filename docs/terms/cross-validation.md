# Cross-validation

<!-- find: cross-validation|cross validation -->

**In words.** A way to choose a setting of a model without using the test data. The training data is cut into parts, usually five or ten. The model is fitted on all parts but one and checked on the part left out, and this is repeated until every part has been left out once. The setting with the smallest average error wins.

**Example.** An elastic net fitted five times on five parts of the UK Biobank keeps between 2,288 and 2,315 proteins. Only 1,600 proteins are kept every time, so the choice of which protein carries the weight is itself uncertain.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 11: Population genetics](../topics/topic-11-population-genetics.md), lesson `11b`; [Topic 26: DNA methylation](../topics/topic-26-dna-methylation.md), lesson `26e`; [Topic 32: Metabolomics](../topics/topic-32-metabolomics.md), lesson `32b`; [Topic 48: Affinity proteomics: Olink](../topics/topic-48-affinity-proteomics-olink.md), lesson `48c`.
<!-- END crossref:where -->
