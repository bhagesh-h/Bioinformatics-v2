# One image per tool family:  docker build --build-arg NAME=reads -t goldstandard/reads:1.0 env/
FROM mambaorg/micromamba:2-debian12-slim
ARG NAME
COPY ${NAME}.yml /tmp/env.yml
USER root
RUN apt-get update -qq && apt-get install -y -qq procps curl file >/dev/null && rm -rf /var/lib/apt/lists/* \
 && micromamba create -y -q -n tools -f /tmp/env.yml && micromamba clean -a -y -q \
 && micromamba list -n tools > /versions.txt
ENV PATH=/opt/conda/envs/tools/bin:$PATH HOME=/tmp MPLCONFIGDIR=/tmp NUMBA_CACHE_DIR=/tmp
ENTRYPOINT []
CMD ["bash"]
