# Module 25: ATAC-seq (Jupyter lessons).
# Adds Jupyter and TOBIAS (footprints) to the shared image of the chromatin tools (env/Dockerfile.epigenome).
#   env/build.sh epigenome
#   docker build -t goldstandard/m25-epigenome:1.0 modules/25_atacseq
FROM goldstandard/epigenome:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge \
      jupyterlab=4.* notebook ipykernel papermill matplotlib pandas numpy scipy pysam \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
RUN micromamba create -y -q -n tobias -c conda-forge -c bioconda tobias=0.17.5 "python=3.11" \
 && micromamba clean -a -y -q \
 && micromamba list -n tobias > /versions_tobias.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
