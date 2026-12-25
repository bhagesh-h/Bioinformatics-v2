#!/usr/bin/env bash
# Add one paper: catalogue entry (checked title, author, year), PDF, and a line in the module's plan if it has a step for it.
#   tools/add_paper.sh Heather2016 02 review 2016 "The sequence of sequencers: The history of sequencing DNA"
set -euo pipefail; cd "$(dirname "$0")/.."
grep -q "^$1|" papers/seed.psv || printf '%s|%s|%s|%s|%s\n' "$1" "$2" "$3" "$4" "$5" >> papers/seed.psv
python3 tools/resolve_papers.py | tail -2; python3 tools/fetch_papers.py --only "$1" | tail -3
awk -F'\t' -v k="$1" '$1==k {print $1,"|",$4,"|",$7,$8,"| doi",$12,"|",$NF}' papers/catalogue.tsv; awk -F'\t' -v k="$1" '$1==k {print "stored:",$4,"licence:",$3}' papers/files.tsv
