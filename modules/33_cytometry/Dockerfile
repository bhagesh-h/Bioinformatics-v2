# Module 33: cytometry (R Markdown).
# The shared image env/cytometry.yml holds flowCore, FlowSOM, CATALYST, diffcyt, CytoML, rmarkdown and pandoc from Bioconda.
# The general R image cannot be used: cytolib does not compile there.
#   env/build.sh cytometry
#   docker build -t goldstandard/m33-cytometry:1.0 modules/33_cytometry
FROM goldstandard/cytometry:1.0
ENV HOME=/tmp
WORKDIR /course
