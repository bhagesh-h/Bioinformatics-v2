# Module 46: CRISPR editing outcomes.
# A start for a planned module: not built or tested yet. The tools come from the shared image env/editing.yml.
#   env/build.sh editing
#   docker build -t goldstandard/m46-editing:1.0 modules/46_crispr_editing_outcomes
FROM goldstandard/editing:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
