#!/usr/bin/env python3
"""Look for filler words, long sentences and dashes in the text of the lessons.
   tools/check_language.py [lesson ...]      without arguments: all lessons"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILLER = r"""delv\w+|leverag\w+|seamless\w*|robust(?:ly|ness)?|crucial\w*|pivotal|landscape|tapestry|realm|testament|underscor\w+|showcas\w+|harness\w*|unlock\w*|unleash\w*|
elevat\w+|empower\w*|cutting-edge|state-of-the-art|groundbreaking|game.chang\w+|revolutioni\w+|holistic\w*|synerg\w+|paradigm|plethora|myriad|multifaceted|intricat\w+|nuanced?|
comprehensive\w*|meticulous\w*|vibrant|transformative|ever-evolving|navigat\w+|embark\w*|journey|foster\w*|paramount|noteworthy|notabl[ey]|moreover|furthermore|additionally|
in conclusion|it is important to note|it is worth noting|worth noting|importantly|interestingly|remarkabl[ey]|dive into|deep dive|at its core|in essence|in the world of|
not only|powerful|elegant\w*|beautiful\w*|magic\w*|utili[sz]\w+|facilitat\w+|aforementioned|thereby|whereby|hence|thus"""
FILLER = re.compile(r"\b(" + FILLER.replace("\n", "") + r")\b", re.I)


def prose(path):
    "The text of a lesson without code, tables, formulas, links and figure sources."
    if path.suffix == ".ipynb":
        t = "\n\n".join("".join(c["source"]) for c in json.loads(path.read_text())["cells"] if c["cell_type"] == "markdown")
    else:
        t = re.sub(r"\A---.*?\n---\n", "", path.read_text(), flags=re.S)
    t = re.sub(r"```.*?```", "", t, flags=re.S)
    t = re.sub(r"\$\$.*?\$\$", " FORMULA. ", t, flags=re.S)
    t = re.sub(r"\$[^$\n]+\$", "X", t)
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)|</?[a-zA-Z][^>]*>|`[^`]*`", " X ", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return "\n".join(l for l in t.splitlines() if not l.lstrip().startswith(("|", "#", "*Source")))


def sentences(t):
    t = re.sub(r"et al\.", "et al", re.sub(r"\*+(?=\S)|(?<=\S)\*+", "", t))
    for block in re.split(r"\n\s*\n|\n(?=\s*(?:[*-]|\d+\.) )", t):
        yield from (s.strip() for s in re.split(r"(?<=[.!?:;])\s+(?=[A-Z0-9(])", re.sub(r"\s+", " ", block)) if len(s.split()) > 1)


files = [Path(f) for f in sys.argv[1:] if f != "-v"] or sorted([*ROOT.glob("modules/*/*.ipynb"), *ROOT.glob("modules/*/*.Rmd")])
total = 0
for f in files:
    t = prose(f); s = list(sentences(t)); n = [len(x.split()) for x in s]
    hits = [m.group(0) for m in FILLER.finditer(t)]
    long = [x for x in s if len(x.split()) > 32]
    dash = len(re.findall("[\u2013\u2014]", t))
    total += len(s)
    print(f"{f.stem:44s} sentences {len(s):4d}  words per sentence {sum(n) / max(len(n), 1):5.1f}  over 32 words {len(long):2d}  dashes {dash}  filler {', '.join(hits) or '-'}")
    if len(files) <= 3 or "-v" in sys.argv:
        for x in long: print("     long:", x)
        for m in FILLER.finditer(t): print("     filler:", re.sub(r"\\s+", " ", t[max(0, m.start() - 50) : m.end() + 50]))
print(total, "sentences in", len(files), "lessons")
