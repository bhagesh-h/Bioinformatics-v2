# Module 42: Multiplexing and demultiplexing.
# A start for a planned module: not built or tested yet. The tools come from the shared image env/reads.yml.
#   env/build.sh reads
#   docker build -t goldstandard/m42-reads:1.0 modules/42_multiplexing_and_demultiplexing
FROM goldstandard/reads:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
