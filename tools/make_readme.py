#!/usr/bin/env python3
"""Write README.md: what this is, how to run a lesson, and a list of all lessons that exist."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOPIC = {}
for line in (ROOT / "papers/plan.txt").read_text().splitlines():
    if line.startswith("@"):
        number, rest = line[1:].split(" ", 1)
        TOPIC[number] = rest.split("|")[0]


def title(path):
    if path.suffix == ".Rmd":
        return re.search(r'^title:\s*"?(.*?)"?\s*$', path.read_text(), re.M).group(1)
    for cell in json.loads(path.read_text())["cells"]:
        found = re.search(r"^#\s+(.*)$", "".join(cell["source"]), re.M)
        if cell["cell_type"] == "markdown" and found:
            return found.group(1)
    return path.stem


rows = []
for module in sorted((ROOT / "modules").iterdir()):
    number = module.name[:2]
    for lesson in sorted([*module.glob("*.ipynb"), *module.glob("*.Rmd")]):
        page = lesson.with_suffix(".html")
        if not page.exists():
            continue
        name = re.sub(r"^\d\d[a-z]?\s*[·.:]\s*", "", title(lesson))
        kind = "Python" if lesson.suffix == ".ipynb" else "R"
        rows.append(f"| {lesson.stem.split('_')[0]} | {TOPIC.get(number, '')} | [{name}]({lesson.relative_to(ROOT)}) | {kind} | [page]({page.relative_to(ROOT)}) |")

(ROOT / "README.md").write_text(f"""# Bioinformatics, one method at a time

Lessons for the analysis of sequencing, proteomics and imaging data. Each lesson explains the biology and the mathematics in simple words, runs the analysis on open data, and checks the result against something that is known. Each step names the paper or protocol it comes from.

The full plan, with all modules and papers, is in [todo.md](todo.md).

## How to run a lesson

You need Linux, Docker and an internet connection. Example for lesson 14b:

```bash
export GOLDSTANDARD_DATA=$HOME/course_data        # where the open data go
mkdir -p "$GOLDSTANDARD_DATA"
env/build.sh r                                    # the shared image with the tools
docker build -t goldstandard/m14-r:1.0 -f modules/14_bulk_rnaseq/Dockerfile.r modules/14_bulk_rnaseq
DATA_RW=1 tools/render.sh m14-r modules/14_bulk_rnaseq/14b_counts_to_results.Rmd
```

The exact commands stand at the top of each lesson. A lesson downloads its own data and checks them. By default it uses at most 4 cores and 12 GB of memory.

To read a lesson without running it, download its HTML page and open it in a browser. Everything is inside this one file.

## Lessons

{len(rows)} lessons are written. New ones are prepared on the branch `dev`. Each finished lesson comes to `main` with its own pull request, so a link below works on `main` once the lesson is merged.

| Lesson | Module | Title | Language | HTML |
|---|---|---|---|---|
""" + "\n".join(rows) + """

## Folders

| Folder | What is inside |
|---|---|
| `modules/` | the lessons, their Dockerfiles and the figures they show |
| `env/` | the lists of tools for the shared Docker images |
| `tools/` | scripts that run and render the lessons and build the paper list |
| `papers/` | the list of papers with DOI, and the plan of all modules. The papers themselves are not here. |
| `data/` | the list of data sets with source and licence. The data themselves are not here. |

## Figures from papers

Figures taken from papers keep the licence of their paper (CC BY, CC BY-NC or CC0). Source, DOI and licence stand below each figure and in [papers/figures.tsv](papers/figures.tsv).
""")
print(len(rows), "lessons in README.md")
