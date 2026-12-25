# Module 27: Hi-C and the 3D genome (Jupyter lessons).
# Adds Jupyter and pyBigWig to the shared image of the Hi-C tools (env/hic.yml).
#   docker build -t goldstandard/m27-hic:1.0 modules/27_hic_3d_genome
FROM goldstandard/hic:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill pybigwig \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
