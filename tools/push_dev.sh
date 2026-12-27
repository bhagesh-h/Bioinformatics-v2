#!/usr/bin/env bash
# Save the current state on the branch dev and push it.   tools/push_dev.sh "Module 08: draft of the assembly lesson"
set -euo pipefail; cd "$(dirname "$0")/.."
[ "$(git branch --show-current)" = dev ] || { echo "this folder must stay on the branch dev" >&2; exit 1; }
python3 tools/build_docs.py; python3 tools/build_readmes.py; python3 tools/check_docs.py; git add -A
# nothing large may slip in
big=$(git diff --cached --name-only --diff-filter=AM -z | xargs -0 -r stat -c '%s %n' | awk '$1 > 10e6') || true
[ -z "$big" ] || { echo "larger than 10 MB, add it to .gitignore first:"; echo "$big"; exit 1; } >&2
git diff --cached --quiet && { echo "nothing new"; exit 0; }
git commit -q -m "${1:?a short message, please}"; git push -q origin dev; git log --oneline -1
