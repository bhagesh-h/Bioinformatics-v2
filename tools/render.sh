#!/usr/bin/env bash
# Run a lesson from start to end in its image and write the HTML page next to it.
#   tools/render.sh m14-reads modules/14_bulk_rnaseq/14a_reads_to_counts.ipynb     Python lesson: Jupyter notebook
#   tools/render.sh m14-r     modules/14_bulk_rnaseq/14b_counts_to_results.Rmd     R lesson: R Markdown
# HTML_ONLY=1 in front: a notebook is not run again, only its page is written (after a change of text).
# Put DATA_RW=1 in front the first time, so that the lesson can download its data.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
[ $# = 2 ] || { sed -n '2,6p' "$0"; exit 1; }
# Language rule in todo.md: no em dashes (and no en dashes) in a lesson
if grep -nE '—|–|\\u201[34]' "$2" | cut -c1-160 | grep .; then echo "dashes found in $2, please rewrite these lines" >&2; exit 1; fi
# Form rule in todo.md: no notes about where the papers are stored
if grep -nE 'GoldStandard|catalogue\.tsv|PDFs are in' "$2" | cut -c1-160 | grep .; then echo "note about the paper folder found in $2, please remove it" >&2; exit 1; fi
# Layout rule in todo.md: Cosmo theme and floating contents
case "$2" in *.Rmd) for k in 'theme: cosmo' 'toc_float: true'; do grep -q "$k" "$2" || { echo "$k is missing in the header of $2" >&2; exit 1; }; done ;; esac
# Same layout as the R Markdown pages: theme and floating contents come from tools/nbconvert/lesson
page_from_notebook() {
  tools/run.sh "$1" jupyter nbconvert --to html --embed-images --no-prompt --CoalesceStreamsPreprocessor.enabled=True --template lesson \
    --TemplateExporter.extra_template_basedirs=/course/tools/nbconvert "$2"
}
case "$2" in
  *.ipynb) [ "${HTML_ONLY:-0}" = 1 ] || tools/run.sh "$1" jupyter nbconvert --execute --to notebook --inplace "$2"
           page_from_notebook "$1" "$2" ;;
  *.Rmd)   tools/run.sh "$1" Rscript -e 'rmarkdown::render(commandArgs(TRUE)[1], quiet = TRUE)' "$2" ;;
  *) echo "expected a .ipynb or .Rmd file" >&2; exit 1 ;;
esac
# The page must stand alone: every picture has to be inside the file.
page="${2%.*}.html"
if missing=$(grep -oE '<img[^>]*src="[^"]{0,80}' "$page" | grep -v 'src="data:'); then echo "not embedded in $page: $missing" >&2; exit 1; fi
echo "wrote $page"
