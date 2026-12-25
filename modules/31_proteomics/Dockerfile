# Module 31: the R image, plus the search engine Sage 0.14.7 (MIT licence, github.com/lazear/sage)
FROM goldstandard/r:1.0
RUN curl -sL -o /tmp/sage.tgz https://github.com/lazear/sage/releases/download/v0.14.7/sage-v0.14.7-x86_64-unknown-linux-musl.tar.gz \
 && echo "7d7ea76e40a1f300dd2e01a68763a0e192a61f9fa7e6466c43961435861d17fe  /tmp/sage.tgz" | sha256sum -c \
 && tar xzf /tmp/sage.tgz -C /tmp && install -m 755 /tmp/sage-*/sage /usr/local/bin/sage && rm -r /tmp/sage*
RUN Rscript -e 'BiocManager::install("iq", ask = FALSE, update = FALSE, Ncpus = 2); stopifnot(requireNamespace("iq"))'
ENV HOME=/tmp
WORKDIR /course
