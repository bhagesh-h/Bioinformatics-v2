FROM bioconductor/bioconductor_docker:RELEASE_3_24-R-4.6.2
COPY r-packages.R /tmp/r-packages.R
RUN Rscript /tmp/r-packages.R
ENTRYPOINT []
