#!/usr/bin/env python3
"""Write the README.md of every module folder.

    python3 tools/build_readmes.py

A module with lessons gets the list of its lessons, how to run them, its data and a link to its topic page.
A module without lessons gets its plan from papers/plan.txt, and its folder if there is none yet.
Do not edit these files by hand. tools/push_dev.sh runs this tool before every push.
"""
import csv
import re

import course
from course import ROOT

NEW = {"39": "viral_genomics", "40": "nanopore_sequencing", "41": "pacbio_hifi", "42": "multiplexing_and_demultiplexing",
       "43": "microscopy_and_bioimage_analysis", "44": "cell_painting", "45": "multiplexed_tissue_imaging",
       "46": "crispr_editing_outcomes", "47": "integrative_epigenomics"}
LANG = {"python": "Jupyter notebook", "r": "R Markdown"}


def table(path):
    return list(csv.DictReader(open(ROOT / path, encoding="utf-8"), delimiter="\t"))


PAPERS = {r["key"]: r for r in table("papers/catalogue.tsv")}
DATA = table("data/datasets.tsv")
LINKS = "[All topics](../../README.md#topics) | [Module map](../../docs/guide/module-map.md)"


def cite(key):
    p = PAPERS.get(key)
    return f"[{p['first_author']} {p['year']}](https://doi.org/{p['doi']})" if p and p["doi"] else key


def written(m):
    out = [f"# {m.heading}", "", f"**Status: {len(m.lessons)} lesson{'s' if len(m.lessons) > 1 else ''} written and run.** "
           f"Summary with the equations and sources: [topic page](../../docs/topics/{m.topic}.md).", "", "## Lessons", "",
           "| lesson | the question | source | page |", "|---|---|---|---|"]
    for l in m.lessons:
        file = l.repo.rsplit("/", 1)[1]
        page = re.sub(r"\.(ipynb|Rmd)$", ".html", file)
        out.append(f"| **{l.key}** {l.title} | {' '.join(l.question.split()).replace('|', '/')} | [{LANG[l.lang]}]({file}) | [HTML]({page}) |")
    runs = [r.strip() for l in m.lessons for r in re.findall(r"```bash\n(.*?)```", l.text, flags=re.S) if "tools/render.sh" in r]
    lines = list(dict.fromkeys(x.rstrip() for r in runs for x in r.splitlines() if x.strip()))
    if lines:
        out += ["", "## How to run them", "", "From the top folder of the repository:", "", "```bash", *lines, "```"]
    data = [d for d in DATA if m.key in d["modules"].split(",")]
    if data:
        out += ["", "## Data", "", "The lessons download what they need.", "", "| data | from | licence |", "|---|---|---|"]
        out += ["| " + " | ".join(d[k].replace("|", "/") for k in ("what", "accession", "licence")) + " |" for d in data]
    return out


def planned(block):
    lines = block.splitlines()
    number, title = lines[0].split("|")[0].split(" ", 1)

    def part(tag):
        return [x[len(tag) + 1:].strip() for x in lines[1:] if x.startswith(tag + " ")]
    out = [f"# {number} · {title}", "", "**Status: planned.** The lessons of this module are not written yet.", ""]
    for name, tag in (("The question", "Q"), ("Biology", "B"), ("Mathematics", "M")):
        out += [f"**{name}.** {x}\n" for x in part(tag)]
    steps = [s.split("|") for s in part("S")]
    out += ["## Planned steps", "", "| step | papers |", "|---|---|"]
    return out + [f"| {s[0]} | {', '.join(cite(k) for k in s[1].split())} |" for s in steps if len(s) > 1]


def main():
    done = {m.key: m for m in course.modules()}
    count = 0
    for block in re.split(r"^@", (ROOT / "papers/plan.txt").read_text(encoding="utf-8"), flags=re.M)[1:]:
        number = block[:2]
        folder = next(ROOT.glob(f"modules/{number}_*"), None) or ROOT / f"modules/{number}_{NEW[number]}"
        (folder / "figures").mkdir(parents=True, exist_ok=True)
        out = written(done[number]) if number in done else planned(block)
        text = "\n".join(out).rstrip() + f"\n\n---\n\n{LINKS}\n"
        page = folder / "README.md"
        if not page.exists() or page.read_text(encoding="utf-8") != text:
            page.write_text(text, encoding="utf-8")
            count += 1
    print(f"module pages: {len(done)} with lessons, {count} changed")


main()
