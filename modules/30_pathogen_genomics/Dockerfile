# Module 30: pathogen genomics.
# Adds Jupyter, matplotlib and the NCBI download tool to the shared image (env/pathogen.yml).
#   env/build.sh pathogen
#   docker build -t goldstandard/m30-pathogen:1.0 modules/30_pathogen_genomics
FROM goldstandard/pathogen:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel matplotlib-base pandas numpy scipy "sra-tools>=3" \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
