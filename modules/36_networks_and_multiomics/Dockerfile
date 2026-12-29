# Module 36: networks and multi-omics (R Markdown).
# The shared image env/Dockerfile.r holds WGCNA, MOFA2, MOFAdata, mixOmics, SNFtool, GENIE3, rmarkdown and pandoc.
# MOFA2 fits its model in Python, so mofapy2 is added here.
#   env/build.sh r
#   docker build -t goldstandard/m36-r:1.0 modules/36_networks_and_multiomics
FROM goldstandard/r:1.0
USER root
RUN pip3 install --no-cache-dir --break-system-packages mofapy2==0.7.5 \
 && pip3 list > /versions_python.txt
ENV RETICULATE_PYTHON=/usr/bin/python3 HOME=/tmp
WORKDIR /course
