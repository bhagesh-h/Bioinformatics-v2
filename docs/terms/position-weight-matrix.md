# Position weight matrix

<!-- find: position weight matrix|weight matrix|profile of a motif -->

**In words.** A short pattern written as numbers: for every position, how often each of the four bases was seen among the sequences a protein binds. The frequencies are turned into log odds against a background, so the score of a piece of DNA is the sum of one number per position.

**Formula.** $w_{b,j} = \log_2 \dfrac{f_{b,j}}{0.25}$, with $f_{b,j}$ the frequency of base $b$ at position $j$.

**Example.** The CTCF profile MA0139.1 was built from 913 sequences, is 19 positions long and carries 17.00 bits. Its consensus TGGCCACCAGGGGGCGCTA scores 26.05, and no place on chromosome 22 matches it exactly.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 38: Machine learning and foundation models](../topics/topic-38-machine-learning-and-foundation-models.md), lesson `38b`.
<!-- END crossref:where -->
