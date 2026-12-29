# Repeat graph

<!-- find: repeat graph|disjointig|disjointigs -->

**In words.** A graph in which the edges are the stretches of a genome that occur once and the nodes are the repeats where those stretches meet. An assembler of noisy long reads builds it by gluing reads into rough stretches and aligning the result against itself, because with one error in twenty-five no two reads share a long exact word. Each read that crosses a repeat resolves one node.

**Example.** Flye built such a graph from 44x of nanopore reads in 133 seconds and resolved every node, giving one closed circle of 4,642,018 bases and one of 85,315. At a quarter of the reads the same assembler left 21 pieces.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 40: Nanopore sequencing](../topics/topic-40-nanopore-sequencing.md), lesson `40c`.
<!-- END crossref:where -->
