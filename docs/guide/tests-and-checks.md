# Tests and checks

```bash
bash start.sh 14b                         # a lesson is its own test: it stops at the first error
python3 tools/check_docs.py               # fast checks of the pages (no Docker)
python3 tools/check_language.py modules/14_bulk_rnaseq/14b_counts_to_results.Rmd
```

`check_docs.py` checks that all links between pages lead to a file, that the
generated pages and tables are up to date, that every lesson has its finished
page, and that the home page of the web site can be built. When it says that
something is out of date, run:

```bash
python3 tools/build_docs.py               # topic pages, terms, tables, README lists
```

`check_language.py` finds long sentences, dashes and empty phrases. It cannot see
whether a sentence is true. For this, each claim needs a paper or a result in the
lesson.
