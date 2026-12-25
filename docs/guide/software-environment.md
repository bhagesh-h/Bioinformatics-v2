# The software environment

All programs run in Docker images. There are two layers:

| Layer | Where | What it holds |
|---|---|---|
| shared images | `env/*.yml`, `env/r-packages.R`, built with `env/build.sh NAME` | the programs for a whole field, for example `reads`, `variants`, `r`, `scpy` |
| images of a topic | `modules/*/Dockerfile` | a shared image plus Jupyter and what only this topic needs |

```bash
env/build.sh reads                                                        # a shared image
docker build -t goldstandard/m14-reads:1.0 modules/14_bulk_rnaseq         # the image of a topic
```

`bash start.sh 14a` does both. The exact versions of all programs in the shared
images are in `env/versions/`. The Python programs come from conda-forge and
Bioconda, the R packages from CRAN and Bioconductor.
