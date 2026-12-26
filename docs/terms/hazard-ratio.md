# Hazard ratio

<!-- find: hazard ratio|log hazard -->

**In words.** How much more likely an event, usually death, is in one group than in another at any moment, when both groups are still at risk. A ratio of 1 means no difference. It comes from a Cox proportional hazards model, which assumes the ratio stays the same over time.

**Formula.** $h_i(t) = h_0(t)\exp\left(\sum_p \beta_p x_{ip}\right)$. The baseline $h_0(t)$ is never estimated, so the model gives only the ratio, and a model fitted this way returns a relative log hazard, not a number of years.

**Example.** A proteomic clock gives a hazard ratio of 3.47 for death per standard deviation of age acceleration, see [[age-acceleration]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 48: Affinity proteomics: Olink](../topics/topic-48-affinity-proteomics-olink.md), lesson `48c`.
<!-- END crossref:where -->
