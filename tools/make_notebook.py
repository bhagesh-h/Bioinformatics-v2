#!/usr/bin/env python3
"""Turn a plain text draft into a Jupyter notebook.

    python3 tools/make_notebook.py draft.txt modules/03_read_quality_control/03_read_quality_control.ipynb

In the draft a line "%% md" starts a text cell and "%% code" a code cell. "@@SETUP@@", "@@FETCH@@" and "@@FETCHHEAD@@" are replaced by
tools/lesson/setup.py, fetch.py and fetch_head.py, so every notebook holds the same tested code itself. Later changes are made in the notebook.
"""
import json, re, sys
from pathlib import Path
here = Path(__file__).parent / "lesson"; draft, out = map(Path, sys.argv[1:])
cells = []
if bad := re.findall(r"^.+%% (?:md|code)$", draft.read_text(), flags=re.M): sys.exit(f"a cell mark must stand on its own line: {bad}")
for i, (kind, body) in enumerate(re.findall(r"^%% (md|code)\n(.*?)(?=^%% (?:md|code)\n|\Z)", draft.read_text(), flags=re.M | re.S)):
    body = body.strip("\n")
    if kind == "code":
        for mark, f in (("@@SETUP@@", "setup.py"), ("@@FETCH@@", "fetch.py"), ("@@FETCHHEAD@@", "fetch_head.py")):
            body = body.replace(mark, (here / f).read_text().rstrip("\n"))
        body = body.replace("@@MODULE@@", out.parent.name)
    c = {"cell_type": "markdown" if kind == "md" else "code", "id": f"cell{i:02d}", "metadata": {}, "source": body.splitlines(True)}
    if kind == "code": c |= {"execution_count": None, "outputs": []}
    cells.append(c)
nb = {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}
out.parent.mkdir(parents=True, exist_ok=True); out.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n"); print(out, len(cells), "cells")
