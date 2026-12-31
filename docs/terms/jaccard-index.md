# Jaccard index

<!-- find: Jaccard index|Jaccard -->

**In words.** The share of things that two sets have in common, counted against everything in either set: the size of the intersection divided by the size of the union. It runs from 0, nothing shared, to 1, the same set. For two genomes the things are usually the pieces of $k$ letters that each one contains.

**Example.** Mash does not build the two full sets. It hashes every piece and keeps the $s$ smallest hashes of each genome, then counts how many of those are shared. With a sketch of $s$ hashes the error on the estimate is about $1/\sqrt{s}$, so 10,000 hashes give about 1 %. The Mash distance follows from the estimate as $D = -\frac{1}{k}\ln\frac{2j}{1+j}$, which is close to the share of letters that differ.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 30: Pathogen genomics](../topics/topic-30-pathogen-genomics.md), lesson `30c`; [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lesson `39c`.
<!-- END crossref:where -->
