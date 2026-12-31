# Integrated intensity

<!-- find: integrated intensity|integrated density|total intensity|dna content -->

**In words.** The sum of pixel values inside an object, after subtracting a background estimate. It tracks how much stain the object holds, which for a DNA stain tracks how much DNA. The mean intensity does not, because a nucleus that spreads out keeps its stain and loses its mean. Which background is subtracted is part of the measurement and belongs in the methods.

**Formula.** $T = \sum_{(y,x) \in S} \bigl(I(y,x) - b\bigr)$

**Example.** Scaling each nucleus by the median of its own field and taking the logarithm to base two gives a histogram with a peak at zero and a second peak one unit above it, the cells that have copied their DNA. In 5,256 nuclei, 20.2 per cent fell in that second peak. Subtracting no background at all inflated the median by 41 per cent. See [[pixel-size-and-sampling]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 43: Microscopy and bioimage analysis](../topics/topic-43-microscopy-and-bioimage-analysis.md), lessons `43a`, `43c`.
<!-- END crossref:where -->
