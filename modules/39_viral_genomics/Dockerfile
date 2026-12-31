# Module 39: Viral genomics and viromes.
# All three lessons are Python. geNomad and CheckV come from the shared image env/viral.yml; this one adds Jupyter.
#   env/build.sh viral
#   docker build -t goldstandard/m39-viral:1.0 modules/39_viral_genomics
FROM goldstandard/viral:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
