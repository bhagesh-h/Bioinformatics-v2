# Module 43: Microscopy and bioimage analysis.
# All three lessons are Python. The tools come from the shared image env/imaging.yml; this one adds Jupyter.
#   env/build.sh imaging
#   docker build -t goldstandard/m43-imaging:1.0 modules/43_microscopy_and_bioimage_analysis
FROM goldstandard/imaging:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
# USER is set because torch reads it for its cache folder, and the container has no entry in /etc/passwd.
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1 \
    USER=course KERAS_BACKEND=tensorflow TF_CPP_MIN_LOG_LEVEL=2
WORKDIR /course
