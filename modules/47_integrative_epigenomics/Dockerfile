# Module 47: Integrative epigenomics.
# A start for a planned module: not built or tested yet. The tools come from the shared image env/chromatin.yml.
#   env/build.sh chromatin
#   docker build -t goldstandard/m47-chromatin:1.0 modules/47_integrative_epigenomics
FROM goldstandard/chromatin:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
