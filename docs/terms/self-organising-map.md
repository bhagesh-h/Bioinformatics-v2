# Self-organising map

<!-- find: self-organising map|flowsom -->

**In words.** A net of nodes that is laid over the data. Each cell pulls the nearest node and its neighbours in the net towards itself. At the end each node stands for a small group of similar cells.

**Formula.** $w_j \leftarrow w_j + \alpha\,(x - w_j)$ for all nodes $j$ close to the winner in the net.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 33: Cytometry](../topics/topic-33-cytometry.md), lessons `33b`, `33c`.
<!-- END crossref:where -->
