# Module 03: read quality control.
# Adds Jupyter to the shared image of the read-level tools (env/reads.yml).
#   docker build -t goldstandard/m03-reads:1.0 modules/03_read_quality_control
FROM goldstandard/reads:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge \
      jupyterlab=4.* notebook ipykernel papermill matplotlib pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
