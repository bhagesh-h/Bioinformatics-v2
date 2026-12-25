# Module 08: genome assembly.
# Adds Jupyter and matplotlib to the shared image with the assemblers (env/assembly.yml).
# Unicycler and BUSCO have their own environments, because they need other versions of the same libraries.
#   env/build.sh assembly
#   docker build -t goldstandard/m08-assembly:1.0 modules/08_genome_assembly
FROM goldstandard/assembly:1.0
USER root
RUN micromamba install -y -q -n tools -c conda-forge -c bioconda \
      jupyterlab=4.* notebook ipykernel papermill matplotlib-base pandas numpy scipy kmer-jellyfish \
 && micromamba create -y -q -n unicycler -c conda-forge -c bioconda unicycler \
 && micromamba create -y -q -n busco -c conda-forge -c bioconda "busco>=5.8" \
 && ln -s /opt/conda/envs/unicycler/bin/unicycler /usr/local/bin/unicycler \
 && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions_jupyter.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
