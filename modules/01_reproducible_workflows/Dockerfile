# Module 01: reproducible workflows.
# Adds Jupyter to the shared image of the workflow tools (env/workflow.yml).
#   docker build -t goldstandard/m01-workflow:1.0 modules/01_reproducible_workflows
FROM goldstandard/workflow:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge \
      jupyterlab=4.* notebook ipykernel papermill matplotlib pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
