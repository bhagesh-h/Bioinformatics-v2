#!/usr/bin/env bash
# Build all images, or the named ones:  env/build.sh [reads variants ...]
cd "$(dirname "$0")"; mkdir -p versions logs
[ $# -gt 0 ] || set -- $(ls *.yml | sed 's/.yml//') r
for n in "$@"; do
  if [ -f "Dockerfile.$n" ]; then docker build -f "Dockerfile.$n" -t "goldstandard/$n:1.0" . >"logs/$n.log" 2>&1   # r and epigenome have their own file
  else docker build -f Dockerfile --build-arg NAME="$n" -t "goldstandard/$n:1.0" . >"logs/$n.log" 2>&1; fi \
  && { docker run --rm "goldstandard/$n:1.0" cat /versions.txt > "versions/$n.txt"; echo "ok     $n"; } || echo "FAILED $n (env/logs/$n.log)"
done
