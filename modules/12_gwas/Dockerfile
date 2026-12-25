# Module 12: the course's population genetics image (PLINK, PLINK 2, Jupyter), plus REGENIE and Beagle in an environment of their own.
# Their requirements do not fit together with the other tools.
# Build:  docker build -t goldstandard/m12-popgen:1.0 modules/12_gwas
FROM goldstandard/popgen:1.0
RUN micromamba create -y -q -n more -c conda-forge -c bioconda regenie beagle && micromamba clean -a -y -q
RUN for t in regenie beagle; do printf '#!/bin/bash\nexport PATH=/opt/conda/envs/more/bin:$PATH\nexec /opt/conda/envs/more/bin/%s "$@"\n' $t > /usr/local/bin/$t; chmod 755 /usr/local/bin/$t; done
ENV HOME=/tmp MPLCONFIGDIR=/tmp JUPYTER_PLATFORM_DIRS=1
WORKDIR /course
