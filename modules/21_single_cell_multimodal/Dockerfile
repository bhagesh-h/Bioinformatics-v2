# Module 21: RNA with protein (part A), RNA with chromatin (part B). Both lessons are Python.
# The shared image already holds scanpy, muon and Jupyter. MOFA+ is added here.
#   env/build.sh scpy
#   docker build -t goldstandard/m21-scpy:1.0 modules/21_single_cell_multimodal
FROM goldstandard/scpy:1.0
RUN pip install --no-cache-dir mofapy2==0.7.5
ENV HOME=/tmp MPLCONFIGDIR=/tmp NUMBA_CACHE_DIR=/tmp JUPYTER_PLATFORM_DIRS=1 TQDM_DISABLE=1
WORKDIR /course
