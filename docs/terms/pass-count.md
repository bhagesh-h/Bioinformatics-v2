# Pass count

<!-- find: pass count|number of passes|np tag -->

**In words.** How many times the polymerase went round the circle for one read. It is the single number that decides how good that read is, and it falls as the insert grows, because one polymerase lifetime is a fixed length of template however it is spent.

**Formula.** $n \approx P / (L + 2a)$ for polymerase read length $P$ and insert length $L$

**Example.** Reads under 12 kilobases in this run claim Q33.3 and achieve 99.925 per cent; reads over 16 kilobases claim Q28.6 and achieve 99.842. Archive copies usually drop the count; the instrument BAM keeps it in the np tag.

<!-- BEGIN crossref:where -->
**Where it appears.** [Topic 41: PacBio HiFi sequencing](../topics/topic-41-pacbio-hifi-sequencing.md), lesson `41a`.
<!-- END crossref:where -->
