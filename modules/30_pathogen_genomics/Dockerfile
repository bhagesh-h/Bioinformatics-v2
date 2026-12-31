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
# Mash 2 needs a newer gsl library than the other programs allow, so it gets its own small environment.
# Without this, conda installs Mash 1.1 and says nothing.
RUN micromamba create -y -q -n mash -c conda-forge -c bioconda "mash=2.3" \
 && micromamba clean -a -y -q \
 && ln -sf /opt/conda/envs/mash/bin/mash /opt/conda/envs/tools/bin/mash \
 && test "$(/opt/conda/envs/tools/bin/mash --version)" = "2.3"
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
