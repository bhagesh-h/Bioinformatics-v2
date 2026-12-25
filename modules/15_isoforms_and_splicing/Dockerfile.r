# Module 15, part B: do the proportions change? (R Markdown)
# The shared Bioconductor image already holds DEXSeq, DRIMSeq, stageR, pasilla, rmarkdown and pandoc.
#   env/build.sh r
#   docker build -f modules/15_isoforms_and_splicing/Dockerfile.r -t goldstandard/m15-r:1.0 modules/15_isoforms_and_splicing
FROM goldstandard/r:1.0
ENV HOME=/tmp
WORKDIR /course
