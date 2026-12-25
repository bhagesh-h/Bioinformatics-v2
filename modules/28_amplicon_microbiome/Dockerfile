# Module 28: which bacteria are in a sample, judged by one gene (R Markdown).
# The shared Bioconductor image already holds dada2, phyloseq, decontam, ANCOMBC, vegan, DECIPHER and phangorn.
# ALDEx2 is added from the same Bioconductor release.
#   env/build.sh r
#   docker build -t goldstandard/m28-r:1.0 modules/28_amplicon_microbiome
FROM goldstandard/r:1.0
USER root
RUN Rscript -e 'BiocManager::install("ALDEx2", ask = FALSE, update = FALSE, Ncpus = 2); library(ALDEx2); packageVersion("ALDEx2")'
ENV HOME=/tmp
WORKDIR /course
