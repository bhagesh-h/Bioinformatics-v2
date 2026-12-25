# Module 24, part C: differential binding (R Markdown).
# The shared Bioconductor image already holds DiffBind, DESeq2, csaw, ChIPseeker, rmarkdown and pandoc.
#   env/build.sh r
#   docker build -f modules/24_chipseq_cutandrun_cutandtag/Dockerfile.r -t goldstandard/m24-r:1.0 modules/24_chipseq_cutandrun_cutandtag
FROM goldstandard/r:1.0
ENV HOME=/tmp
WORKDIR /course
