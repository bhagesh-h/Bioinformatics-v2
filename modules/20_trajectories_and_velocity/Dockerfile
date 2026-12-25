# Module 20: trajectories and RNA velocity (Python).
# The shared image already holds scanpy, scvelo, cellrank and Jupyter.
#   env/build.sh scpy
#   docker build -t goldstandard/m20-scpy:1.0 modules/20_trajectories_and_velocity
FROM goldstandard/scpy:1.0
# scVelo 0.3.4 stops with errors under pandas 3 and numpy 2.5 (seen here, December 2026). These two versions work.
RUN pip install --no-cache-dir numpy==2.3.5 pandas==2.3.3 pytz==2026.6
ENV HOME=/tmp MPLCONFIGDIR=/tmp NUMBA_CACHE_DIR=/tmp JUPYTER_PLATFORM_DIRS=1 TQDM_DISABLE=1 PETSC_OPTIONS=-no_signal_handler
WORKDIR /course
