# Module 16: small RNA, lesson 16c (R Markdown).
# The shared Bioconductor image already holds edgeR, limma, rmarkdown and pandoc.
#   env/build.sh r
#   docker build -f modules/16_small_rna/Dockerfile.r -t goldstandard/m16-r:1.0 modules/16_small_rna
FROM goldstandard/r:1.0
ENV HOME=/tmp
WORKDIR /course
