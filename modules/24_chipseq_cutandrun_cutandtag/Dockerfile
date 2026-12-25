# Module 24: ChIP-seq, CUT&RUN and CUT&Tag (Jupyter lessons).
# Adds Jupyter to the shared image of the chromatin tools (env/epigenome.yml).
#   docker build -t goldstandard/m24-epigenome:1.0 modules/24_chipseq_cutandrun_cutandtag
FROM goldstandard/epigenome:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge \
      jupyterlab=4.* notebook ipykernel papermill matplotlib pandas numpy scipy pysam \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
