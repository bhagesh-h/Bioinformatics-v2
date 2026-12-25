# Module 16: small RNA (Jupyter lessons 16a and 16b).
# Adds Jupyter, matplotlib and cutadapt to the shared image that holds miRDeep2, bowtie and the Vienna RNA package (env/proteins.yml).
# cutadapt has no build for Python 3.14 yet, so it lives in its own environment.
#   docker build -t goldstandard/m16-proteins:1.0 modules/16_small_rna
FROM goldstandard/proteins:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base \
 && micromamba create -y -q -n cutadapt -c conda-forge -c bioconda python=3.13 cutadapt=5.* \
 && ln -s /opt/conda/envs/cutadapt/bin/cutadapt /usr/local/bin/cutadapt \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
