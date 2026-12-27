# Rebuilding the lessons and the web site

```bash
bash start.sh 14b                         # run a lesson again and write its page
python3 tools/build_docs.py               # topic pages, terms, tables, README lists
python3 tools/build_readmes.py            # the README.md of every module folder
python3 tools/build_html.py               # the web site, in html/
```

The lessons are committed with their results and with their finished HTML pages.
The `html/` folder is built, not committed.

**Topic pages are generated** from the lessons. To change one, change the lesson
and run `build_docs.py`. Term pages and guide pages are written by hand, except
for the parts between the `crossref` markers.

**The web site.** `tools/build_html.py` writes the whole site into `html/`: the
home page (from `docs/_template.html`), every lesson, the README and every page
under `docs/`. It needs only Python and `pandoc`, or Docker with the shared R
image. On every push to `main`, the `site` workflow
(`.github/workflows/site.yml`) builds the site in the same way and publishes it on
GitHub Pages. In the repository settings, Pages must use "GitHub Actions" as its
source.
