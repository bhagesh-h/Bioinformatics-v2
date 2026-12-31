# Module 44: Image-based profiling (Cell Painting).
# All three lessons are Python. The tools come from the shared image env/profiling.yml; this one adds Jupyter.
# CellProfiler 4.2 pins h5py and wxpython, so the whole environment is on python 3.9.
#   env/build.sh profiling
#   docker build -t goldstandard/m44-profiling:1.0 modules/44_cell_painting
FROM goldstandard/profiling:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
