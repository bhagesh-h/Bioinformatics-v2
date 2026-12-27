# Module 37: CRISPR screens (Jupyter notebooks).
# The shared image env/crispr.yml holds MAGeCK 0.5.9.5 with its own numpy, scipy and R.
#   env/build.sh crispr
#   docker build -t goldstandard/m37-crispr:1.0 modules/37_crispr_screens
FROM goldstandard/crispr:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
