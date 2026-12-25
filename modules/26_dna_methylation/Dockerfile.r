# Module 26, parts B to D (R Markdown).
# The shared Bioconductor image already holds bsseq, minfi, limma, DMRcate, missMethyl, methylationArrayAnalysis, rmarkdown and pandoc.
#   env/build.sh r
#   docker build -f modules/26_dna_methylation/Dockerfile.r -t goldstandard/m26-r:1.0 modules/26_dna_methylation
FROM goldstandard/r:1.0
ENV HOME=/tmp
WORKDIR /course
