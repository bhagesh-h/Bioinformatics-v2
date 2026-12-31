# Module 23: Immune repertoires.
# The shared image env/scpy.yml holds scanpy, scirpy, muon and awkward; Biopython comes on top for BLOSUM62.
#   env/build.sh scpy
#   docker build -t goldstandard/m23-scpy:1.0 modules/23_immune_repertoire
FROM goldstandard/scpy:1.0
ENV HOME=/tmp MPLCONFIGDIR=/tmp NUMBA_CACHE_DIR=/tmp JUPYTER_PLATFORM_DIRS=1
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda biopython \
 && micromamba clean -a -y -q && micromamba list -n tools > /versions_m23.txt
WORKDIR /course
