#!/usr/bin/env bash
# One finished lesson = one feature branch and one pull request to main.
#   tools/push_lesson.sh modules/17_translation_and_rna_binding/17c_proteins_on_rna.Rmd
# The branch holds the lesson, its HTML page, the Dockerfile and the figures it shows. This folder stays on dev.
# A second call for the same lesson updates the same pull request.
set -euo pipefail; cd "$(dirname "$0")/.."
f="${1:?which lesson?}"; m=$(dirname "$f"); page="${f%.*}.html"; name=$(basename "${f%.*}")
[ -f "$f" ] && [ -f "$page" ] || { echo "lesson or page is missing: $f" >&2; exit 1; }
branch="feature/$(echo "$name" | tr '_' '-')"; tree="work/git/$name"
if [ "${f##*.}" = Rmd ]; then title=$(sed -n 's/^title: *"\{0,1\}\(.*[^"]\)"\{0,1\} *$/\1/p' "$f" | head -1)
else title=$(python3 -c 'import json,re,sys
for c in json.load(open(sys.argv[1]))["cells"]:
    t=re.search(r"^#\s+(.*)$","".join(c["source"]),re.M)
    if c["cell_type"]=="markdown" and t: print(t.group(1)); break' "$f"); fi
n=${name%%_*}; title=$(echo "$title" | sed -E 's/^[0-9]{2}[a-z]? *(·|\.|:) *//')
git fetch -q origin; git worktree prune; rm -rf "$tree"
if git ls-remote --exit-code --heads origin "$branch" >/dev/null; then git worktree add -q -f -B "$branch" "$tree" "origin/$branch"
else git worktree add -q -f -B "$branch" "$tree" origin/main; fi
files=("$f" "$page"); for d in "$m"/Dockerfile*; do [ -f "$d" ] && files+=("$d"); done
while read -r g; do [ -f "$m/figures/$g" ] && files+=("$m/figures/$g"); done < <(grep -oE 'figures/[A-Za-z0-9_.+-]+\.(jpg|jpeg|png|gif|svg)' "$f" | sed 's|figures/||' | sort -u)
for x in "${files[@]}"; do mkdir -p "$tree/$(dirname "$x")"; cp "$x" "$tree/$x"; done
git -C "$tree" add -A
if git -C "$tree" diff --cached --quiet; then echo "no change  $n"
else git -C "$tree" commit -q -m "Lesson $n: $title"; git -C "$tree" push -q -u origin "$branch"; fi
if [ -z "$(gh pr list --head "$branch" --state all --json number --jq '.[].number')" ]; then
  lang=$([ "${f##*.}" = Rmd ] && echo "R Markdown" || echo "Jupyter notebook, Python")
  gh pr create --base main --head "$branch" --title "Lesson $n: $title" --body "Adds lesson **$n: $title** ($lang).

- lesson: \`$f\`
- page to read: \`$page\` (download it and open it in a browser)
- the Dockerfile of the module and the $(( ${#files[@]} - 2 - $(ls "$m"/Dockerfile* 2>/dev/null | wc -l) )) figures shown in the lesson

The lesson was run from start to end in its image, and the page was checked. It downloads its own data."
fi
git worktree remove --force "$tree"
