# Demultiplexing

<!-- find: demultiplex\w*|undetermined|sample sheet|bcl-convert|bcl2fastq -->

**In words.** Splitting the reads of one sequencing run back into one file per sample, by matching each read's index against the list of barcodes that were ordered. A read whose index matches nothing goes to the undetermined file. Most pipelines allow one mismatch against each barcode and refuse any index that is equally close to two of them.

**Example.** In a pooled run of 968,390 read pairs, exact matching left 5,773 reads undetermined, 0.596 per cent. Allowing one mismatch left 68, and in neither case did a read reach the wrong sample, because the barcodes were five apart.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 39: Viral genomics and viromes](../topics/topic-39-viral-genomics-and-viromes.md), lesson `39b`; [Topic 42: Multiplexing and demultiplexing](../topics/topic-42-multiplexing-and-demultiplexing.md), lessons `42a`, `42b`; [Topic 48: Affinity proteomics: Olink](../topics/topic-48-affinity-proteomics-olink.md), lesson `48c`.
<!-- END crossref:where -->
