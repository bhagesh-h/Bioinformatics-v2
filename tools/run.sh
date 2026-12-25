#!/usr/bin/env bash
# Run a command inside one of the course images, as yourself.
#   tools/run.sh reads samtools --version
#   tools/run.sh r Rscript modules/14_bulk_rnaseq/analysis.R
#   PORT=8888 tools/run.sh m14-reads jupyter lab --ip 0.0.0.0 --no-browser     (reachable from this computer only)
# Inside: /course = this repository, /data = the open data (read-only unless DATA_RW=1), /work = scratch space
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DATA="${GOLDSTANDARD_DATA:-$HOME/Documents/data/OpenAccess}"; [ -n "${GOLDSTANDARD_DATA:-}" ] || [ -d "$DATA" ] || DATA="$HOME/course_data"; mkdir -p "$DATA"
WORK="${GOLDSTANDARD_WORK:-$ROOT/work}"; mkdir -p "$WORK"
IMAGE="$1"; shift
MODE=ro; [ "${DATA_RW:-0}" = 1 ] && MODE=rw
EXTRA=(); [ -n "${PORT:-}" ] && EXTRA+=(-p "127.0.0.1:$PORT:8888"); REF="$(dirname "$DATA")"
for d in databases references; do [ -d "$REF/$d" ] && EXTRA+=(-v "$REF/$d:/$d:ro"); done
# Be careful with the computer: other work runs here too. At most THREADS cores (4) and MEM memory (12g), lowest priority,
# and at most two course jobs at a time (a third one waits). JOBS=1 goes back to one. An interactive Jupyter (PORT set) does not block others.
T="${THREADS:-4}"; MEM="${MEM:-12g}"
[ "$T" -le 8 ] || { echo "THREADS=$T is too many for a shared computer, the limit is 8" >&2; exit 1; }
if [ -z "${PORT:-}" ]; then
  got=""
  until [ -n "$got" ]; do
    for s in $(seq "${JOBS:-2}"); do exec 9>"$WORK/.job_slot_$s"; if flock -n 9; then got=$s; break; fi; done
    [ -n "$got" ] || sleep 2
  done
fi
exec nice -n 19 docker run --rm --cpus "$T" --memory "$MEM" --memory-swap "$MEM" --cpu-shares 128 -u "$(id -u):$(id -g)" -e HOME=/tmp \
  -e OMP_NUM_THREADS="$T" -e OPENBLAS_NUM_THREADS="$T" -e MKL_NUM_THREADS="$T" -e THREADS="$T" \
  -v "$ROOT:/course" -v "$DATA:/data:$MODE" -v "$WORK:/work" "${EXTRA[@]}" -w /course "goldstandard/$IMAGE:1.0" "$@"
