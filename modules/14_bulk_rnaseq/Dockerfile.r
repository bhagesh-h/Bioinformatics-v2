# Module 14, part B: counts to results (R Markdown).
# The shared Bioconductor image already holds DESeq2, edgeR, limma, rmarkdown and pandoc.
#   env/build.sh r
#   docker build -f modules/14_bulk_rnaseq/Dockerfile.r -t goldstandard/m14-r:1.0 modules/14_bulk_rnaseq
FROM goldstandard/r:1.0
ENV HOME=/tmp
WORKDIR /course
