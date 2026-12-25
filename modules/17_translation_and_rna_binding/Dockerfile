# Module 17: translation and RNA-binding proteins (R Markdown).
# The shared Bioconductor image already holds DESeq2, edgeR, rtracklayer, Biostrings, rmarkdown and pandoc.
# riboWaltz 2.0 is not in Bioconductor. It is installed from its own source, at one fixed commit.
#   env/build.sh r
#   docker build -t goldstandard/m17-r:1.0 modules/17_translation_and_rna_binding
FROM goldstandard/r:1.0
USER root
ARG COMMIT=eed9c3a5e656ba8b993dddaf74471661df9f8fd7
RUN curl -fsSL "https://github.com/LabTranslationalArchitectomics/riboWaltz/archive/${COMMIT}.tar.gz" -o /tmp/riboWaltz.tar.gz \
 && mkdir /tmp/rw && tar -xzf /tmp/riboWaltz.tar.gz -C /tmp/rw --strip-components=1 \
 && rm -rf /tmp/rw/vignettes \
 && R CMD INSTALL --no-docs /tmp/rw \
 && rm -rf /tmp/rw /tmp/riboWaltz.tar.gz \
 && Rscript -e 'library(riboWaltz); packageVersion("riboWaltz")'
ENV HOME=/tmp
WORKDIR /course
