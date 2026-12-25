# Running a lesson from the command line

The top of each lesson shows its command. It has two parts, the image and the
file:

```bash
export GOLDSTANDARD_DATA=$HOME/course_data        # where the open data go
mkdir -p "$GOLDSTANDARD_DATA"
env/build.sh r                                    # the shared image, once
docker build -f modules/14_bulk_rnaseq/Dockerfile.r -t goldstandard/m14-r:1.0 modules/14_bulk_rnaseq
DATA_RW=1 tools/render.sh m14-r modules/14_bulk_rnaseq/14b_counts_to_results.Rmd
```

`tools/render.sh` runs the lesson from start to end and writes the HTML page next
to it. It stops at the first error.

| Setting | What it does |
|---|---|
| `DATA_RW=1` | allows the lesson to write into the data folder. Needed the first time, for the download. Without it, the data can only be read. |
| `HTML_ONLY=1` | writes the page of a Jupyter notebook again without running the code |
| `THREADS=2` | how many cores to use (usual: 4) |
| `GOLDSTANDARD_DATA` | the folder for the data |

By default a lesson uses at most 4 cores and 12 GB of memory, and it runs with the
lowest priority, so other work on the computer goes first.
