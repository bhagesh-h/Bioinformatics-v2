# Strand bias

<!-- find: strand bias|strand test -->

**In words.** A variant is seen mostly on reads of one direction, although the normal letter is seen in both directions. This is a sign of an error.

**Example.** The normal letter has 480 forward and 500 reverse reads. A variant with 20 forward and no reverse reads is suspicious: Fisher's exact test gives a p-value of 0.0000016. If all reads of a place come from one strand, the test cannot help.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 5: Germline small variants](../topics/topic-5-germline-small-variants.md), lesson `05a`; [Topic 30: Pathogen genomics](../topics/topic-30-pathogen-genomics.md), lesson `30b`.
<!-- END crossref:where -->
