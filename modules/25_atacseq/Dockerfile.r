# Module 25, part C: differential accessibility and motif activity (R Markdown).
# The shared Bioconductor image already holds edgeR, DESeq2, csaw, chromVAR, motifmatchr, TFBSTools, rmarkdown and pandoc.
#   env/build.sh r
#   docker build -f modules/25_atacseq/Dockerfile.r -t goldstandard/m25-r:1.0 modules/25_atacseq
FROM goldstandard/r:1.0
ENV HOME=/tmp
WORKDIR /course
