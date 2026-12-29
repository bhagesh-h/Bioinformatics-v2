# Unique dual index

<!-- find: unique dual index\w*|dual index\w*|combinatorial index\w*|non-redundant dual -->

**In words.** An indexing scheme in which every sample has its own barcode at both ends of the molecule, used by no other sample. A hop changes one end, the pair of indexes stops being a combination anyone ordered, and the read can be thrown away. In a combinatorial scheme a small set of one index is crossed with a small set of the other, every combination is a real sample, and nothing can be thrown away.

**Formula.** $T h^2 \left( \sum_k f_k^2 - \sum_k f_k^3 \right)$ reads survive in the wrong file

**Example.** On the same reads with the same hops at a 2 per cent rate, unique dual indexes discarded 3.27 per cent of the run and left 55 reads of 968,390 in the wrong file. Combinatorial indexes discarded nothing and left 22,006. See [[index-hopping-and-barcodes]].

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 42: Multiplexing and demultiplexing](../topics/topic-42-multiplexing-and-demultiplexing.md), lessons `42a`, `42b`, `42c`.
<!-- END crossref:where -->
