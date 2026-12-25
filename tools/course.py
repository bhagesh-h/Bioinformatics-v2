#!/usr/bin/env python3
"""What is in the course: the reading order, the lessons and their text.

The other documentation tools (build_docs.py, build_site.py, build_html.py,
check_docs.py) read everything from here. A module exists for them as soon as
its first lesson and the HTML page of that lesson exist.
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/bhagesh-h/Bioinformatics-v2/"
SITE = "https://bhagesh-h.github.io/Bioinformatics-v2/"
NAME = "Bioinformatics, one method at a time"

# The reading order is a teaching decision. It is stated once, here:
# (stage, track, modules in the order to read them)
STAGES = [
    ("Foundations", "foundations", "01 02 03 04"),
    ("DNA variants", "dna", "05 06 07"),
    ("Genomes and evolution", "dna", "08 09 10 11"),
    ("Genetics of traits", "dna", "12 13"),
    ("Microbes and viruses", "dna", "28 29 30 39"),
    ("RNA", "rna", "14 35 18 15 16 17"),
    ("Single cells and tissues", "rna", "19 20 21 22 23"),
    ("Chromatin and methylation", "rna", "24 25 26 27 47 49"),
    ("Proteins, metabolites and cells", "proteins", "31 48 32 34 33"),
    ("Screens, networks and learning", "proteins", "37 46 36 38"),
    ("Platforms", "proteins", "42 40 41"),
    ("Images", "proteins", "43 44 45"),
]
TRACKS = [("foundations", "Foundations"), ("dna", "DNA"), ("rna", "RNA and chromatin"),
          ("proteins", "Proteins, cells and platforms")]


def rows(path):
    with open(ROOT / path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def markdown(path):
    "The text of a lesson without its code."
    if path.suffix == ".ipynb":
        cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
        return "\n\n".join("".join(c["source"]) for c in cells if c["cell_type"] == "markdown")
    text = re.sub(r"\A---\n.*?\n---\n", "", path.read_text(encoding="utf-8"), flags=re.S)
    return re.sub(r"^```\{.*?^```[ \t]*$", "", text, flags=re.S | re.M)


def sections(text):
    "Heading of level 2 -> the text below it. Headings inside code are ignored."
    out, name, code = {"": []}, "", False
    for line in text.split("\n"):
        if line.startswith("```"):
            code = not code
        if line.startswith("## ") and not code:
            name = line[3:].strip()
            out[name] = []
        else:
            out[name].append(line)
    return {k: "\n".join(v).strip() for k, v in out.items()}


class Lesson:
    def __init__(self, path):
        self.path, self.id = path, path.stem
        self.key = path.stem.split("_")[0]
        self.lang = "python" if path.suffix == ".ipynb" else "r"
        self.repo = str(path.relative_to(ROOT))
        self.page = path.with_suffix(".html")
        self.text = markdown(path)
        self.sections = sections(self.text)
        if path.suffix == ".Rmd":
            title = re.search(r'^title:\s*"?(.*?)"?\s*$', path.read_text(encoding="utf-8"), re.M).group(1)
        else:
            title = re.search(r"^#\s+(.*)$", self.text, re.M).group(1)
        self.title = re.sub(r"^\d\d[a-z]?\s*[·.:]\s*", "", title)
        q = re.search(r"\*\*The question\.?\*\*\.?\s*(.*?)(?=\n\n|\Z)", self.text, re.S)
        self.question = re.sub(r"\s+", " ", q.group(1)).strip() if q else ""

    def section(self, *starts):
        "The first section whose heading begins with one of these words."
        for s in starts:
            for name, text in self.sections.items():
                if name.lower().startswith(s.lower()):
                    return text
        return ""


class Module:
    def __init__(self, key, title, folder, lessons, stage, track):
        self.key, self.title, self.folder, self.lessons = key, title, folder, lessons
        self.stage, self.track = stage, track
        slug = re.sub(r"[^a-z0-9]+", "-", title.lower().replace("&", "and")).strip("-")
        self.topic = f"topic-{int(key)}-{slug}"
        self.heading = f"Topic {int(key)}: {title}"


def titles():
    return {l[1:3]: l[4:].split("|")[0].strip() for l in (ROOT / "papers/plan.txt").read_text().splitlines() if l.startswith("@")}


def modules():
    "All modules with at least one finished lesson, in reading order."
    name, out = titles(), []
    placed = {k for _, _, keys in STAGES for k in keys.split()}
    if placed != set(name):
        raise SystemExit(f"STAGES in tools/course.py and papers/plan.txt differ: {sorted(placed ^ set(name))}")
    for stage, track, keys in STAGES:
        for key in keys.split():
            for folder in (ROOT / "modules").glob(f"{key}_*"):
                files = [p for p in folder.iterdir() if p.suffix in (".ipynb", ".Rmd") and p.with_suffix(".html").exists()]
                lessons = [Lesson(p) for p in sorted(files)]
                if lessons:
                    out.append(Module(key, name[key], folder, lessons, stage, track))
    return out
