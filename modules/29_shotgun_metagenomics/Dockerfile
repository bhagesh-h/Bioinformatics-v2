# Module 29: shotgun metagenomics.
# Adds Jupyter, matplotlib, the NCBI download tool and two finders of RNA genes (barrnap, aragorn) to the shared image (env/metagenome.yml).
#   env/build.sh metagenome
#   docker build -t goldstandard/m29-metagenome:1.0 modules/29_shotgun_metagenomics
FROM goldstandard/metagenome:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy scipy "sra-tools>=3" barrnap aragorn \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
