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
home page (the list of lessons, from `docs/_template.html`), every lesson, the README and every page
under `docs/`. It needs only Python and `pandoc`, or Docker with the shared R
image. On every push to `main`, the `site` workflow
(`.github/workflows/site.yml`) builds the site in the same way and publishes it on
GitHub Pages. In the repository settings, Pages must use "GitHub Actions" as its
source.

| File | What it does |
|---|---|
| `docs/_template.html` | The home page: the list, the search, what you have read |
| `docs/_site.css`, `docs/_site.js` | Style and small helpers of all other pages |
| `tools/render_lessons.py` | Turns the finished lessons of both languages into the same plain HTML |
| `tools/build_site.py` | Collects the lessons, what each one needs and what it does |

The first build downloads the fonts and the formula program (MathJax) into
`html/vendor/`, at fixed versions and with a checksum. Later builds reuse
them. The finished site loads nothing from other servers.

The lessons a reader marks as read are kept in that reader's browser only.
