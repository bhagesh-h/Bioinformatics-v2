#!/usr/bin/env bash
# Cut the regions that the lessons need out of very large public files (up to 126 GB).
# samtools reads only the needed blocks over HTTPS, so little is transferred.
# One module at a time:   DATA_RW=1 tools/run.sh reads bash tools/slice_data.sh 05
# Modules with slices: 05 07 06 24 08
set -euo pipefail
[ $# -eq 1 ] || { echo "name one module: 05, 06, 07, 08 or 24"; exit 2; }
cd /tmp   # samtools puts the downloaded indexes here
GIAB=https://ftp-trace.ncbi.nlm.nih.gov/ReferenceSamples/giab/data/AshkenazimTrio/HG002_NA24385_son
SEQC=https://ftp-trace.ncbi.nlm.nih.gov/ReferenceSamples/seqc/Somatic_Mutation_WG/data/WGS
slice() { # url index region out
  [ -s "$4" ] && { echo "have $4"; return; }
  mkdir -p "$(dirname "$4")"
  samtools view -@4 -b -X -o "$4.part" "$1" "$2" $3 && mv "$4.part" "$4" && samtools index -@4 "$4" && echo "ok $4 $(samtools view -c "$4") reads"
}
case "$1" in
05)
D=/data/germline_variants/Zook2019_HG002-GIAB_v4.2.1/data
U=$GIAB/NIST_HiSeq_HG002_Homogeneity-10953946/NHGRI_Illumina300X_AJtrio_novoalign_bams/HG002.GRCh38.60x.1.bam
slice $U $U.bai chr20:10000001-13000000 $D/HG002.chr20_10-13Mb.novoalign.bam
;;
07)
D=/data/structural_variants/Zook2020_HG002-HiFi_T2TQ100-v1.1/data
U=$GIAB/PacBio_CCS_15kb_20kb_chemistry2/GRCh38/HG002.SequelII.merged_15kb_20kb.pbmm2.GRCh38.haplotag.10x.bam
slice $U $U.bai chr20 $D/HG002.hifi10x.chr20.bam
;;
06)
D=/data/somatic_variants/Fang2021_HCC1395-SEQC2_v1.2.1/data
for s in T N; do
  U=$SEQC/WGS_NS_${s}_1.bwa.dedup
  slice $U.bam $U.bai chr20:30000001-50000000 $D/HCC1395_$s.chr20_30-50Mb.bam
done
;;
24)
# ENCODE: complete filtered alignments are downloaded once, then cut to chr20-22
D=/data/chipseq/ENCODE_CTCF-GM12878_ENCSR000DZN/data; mkdir -p $D
for p in "ctcf_rep1 ENCFF162QXM" "ctcf_rep2 ENCFF033WII" "input ENCFF157YWH"; do
  set -- $p
  [ -s $D/$1.chr20-22.bam ] && continue
  curl -sSL --retry 3 -o /work/$2.bam https://www.encodeproject.org/files/$2/@@download/$2.bam
  samtools index -@4 /work/$2.bam
  samtools view -@4 -b -o $D/$1.chr20-22.bam /work/$2.bam chr20 chr21 chr22
  samtools index $D/$1.chr20-22.bam
  echo "$1 $2 all=$(samtools view -c /work/$2.bam) kept=$(samtools view -c $D/$1.chr20-22.bam)" | tee -a $D/PROVENANCE.txt
  rm -f /work/$2.bam /work/$2.bam.bai
done
[ -s $D/encode_idr_peaks.bed.gz ] || curl -sSL -o $D/encode_idr_peaks.bed.gz https://www.encodeproject.org/files/ENCFF796WRU/@@download/ENCFF796WRU.bed.gz
;;
08)
# E. coli HiFi: the first 24,000 reads of the run
D=/data/long_and_short_read_genomics/Wenger2019_Ecoli-K12-HiFi_SRR10971019/data; mkdir -p $D
if [ ! -s $D/reads.fastq.gz ]; then
  U=$(curl -s "https://www.ebi.ac.uk/ena/portal/api/filereport?accession=SRR10971019&result=read_run&fields=fastq_ftp&format=tsv" | tail -1 | tr '\t' '\n' | grep -o 'ftp[^;]*gz' | head -1)
  set +o pipefail; curl -sS "https://$U" | zcat 2>/dev/null | head -n 96000 | gzip > $D/reads.fastq.gz; set -o pipefail
  echo "first 24,000 reads of https://$U" > $D/PROVENANCE.txt
fi
;;
*) echo "module $1 has no slices"; exit 2 ;;
esac
