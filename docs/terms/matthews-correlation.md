# Matthews correlation

<!-- find: Matthews correlation|MCC -->

**In words.** One number for a yes-or-no classifier that uses all four counts of the confusion table. It runs from minus one to one, is zero for guessing, and unlike accuracy it does not look good merely because one class is rare.

**Formula.** $\mathrm{MCC} = \dfrac{TP \cdot TN - FP \cdot FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}$

**Example.** geNomad's proviruses against the annotated prophages of E. coli K-12: 87,058 letters right, 14,123 called wrongly, 81,107 missed and 4,459,364 correctly left alone, giving precision 0.8604, sensitivity 0.5177 and MCC 0.6584.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lessons `39a`, `39c`.
<!-- END crossref:where -->
