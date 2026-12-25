# Module 15, part A: finding and counting isoforms.
# Adds Jupyter, pyreadr (opens the table of known amounts) and oarfish (counts long reads) to the shared image of the read-level tools (env/reads.yml).
#   docker build -t goldstandard/m15-reads:1.0 modules/15_isoforms_and_splicing
FROM goldstandard/reads:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge \
      jupyterlab=4.* notebook ipykernel papermill matplotlib pandas numpy \
 && micromamba clean -a -y -q
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda pyreadr oarfish \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
