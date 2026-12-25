# Module 07: the course's variant image (samtools, bcftools, sniffles, truvari, cnvkit, Jupyter), plus a DELLY that starts.
# The DELLY of the package manager misses a library here. This is the self-contained file of the authors, same version.
# Build:  docker build -t goldstandard/m07-variants:1.0 modules/07_structural_variants
FROM goldstandard/variants:1.0
ADD https://github.com/dellytools/delly/releases/download/v1.2.6/delly_v1.2.6_linux_x86_64bit /usr/local/bin/delly
RUN echo "f4663690302a5e6d0d4848039aa5a1db92de490b497cb3655f8e3692c3af67d4  /usr/local/bin/delly" | sha256sum -c && chmod 755 /usr/local/bin/delly && rm -f /opt/conda/envs/tools/bin/delly
ENV HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
