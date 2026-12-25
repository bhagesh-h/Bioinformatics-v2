# Module 26: DNA methylation (Jupyter lessons).
# Adds Jupyter to the shared image of the chromatin tools (env/epigenome.yml).
#   docker build -t goldstandard/m26-epigenome:1.0 modules/26_dna_methylation
FROM goldstandard/epigenome:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge \
      jupyterlab=4.* notebook ipykernel papermill matplotlib pandas numpy scipy pysam \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
