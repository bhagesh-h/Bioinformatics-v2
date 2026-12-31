# Hamming distance

<!-- find: hamming distance|minimum distance|edit distance -->

**In words.** The number of positions at which two sequences of the same length differ. For a set of barcodes the number that matters is the smallest distance between any two of them, because that is what decides how many sequencing errors can be corrected and how many can at least be noticed.

**Formula.** $e \le \lfloor (d-1)/2 \rfloor$ errors corrected, up to $d-1$ detected

**Example.** A set at minimum distance 3 corrects one error, a set at 5 corrects two, and a set at 1 corrects nothing and hides its mistakes. With a set at distance 1, 274 of 968,390 reads went to the wrong sample while the undetermined pile looked smaller than with a good set.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 7: Structural and copy-number variants](../topics/topic-7-structural-and-copy-number-variants.md), lesson `07b`; [Topic 42: Multiplexing and demultiplexing](../topics/topic-42-multiplexing-and-demultiplexing.md), lesson `42a`.
<!-- END crossref:where -->
