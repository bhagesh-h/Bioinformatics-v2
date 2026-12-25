# Module 48: the R image, plus Olink's own package OlinkAnalyze (AGPL 3 or later) in a fixed version
FROM goldstandard/r:1.0
RUN Rscript -e 'BiocManager::install(c("OlinkAnalyze", "emmeans", "ordinal", "FSA", "umap", "ggpubr", "ggplotify", "readxl", "writexl", "rstatix"), ask = FALSE, update = FALSE, Ncpus = 2); if (packageVersion("OlinkAnalyze") != "5.1.0") install.packages("https://cran.r-project.org/src/contrib/Archive/OlinkAnalyze/OlinkAnalyze_5.1.0.tar.gz", repos = NULL); stopifnot(packageVersion("OlinkAnalyze") == "5.1.0")'
ENV HOME=/tmp
WORKDIR /course
