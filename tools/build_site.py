#!/usr/bin/env python3
"""Write the course map, the home page of the web site, from the lessons.

Every title, question and link between lessons is read out of the lessons, so the
page cannot say something else than they do. The design lives in
docs/_template.html. tools/build_html.py calls this; on its own:

    python3 tools/build_site.py            # writes html/index.html
    python3 tools/build_site.py --check    # only check that the lessons can be read
    python3 tools/build_site.py --list     # the list of lessons, as text
"""
import html
import json
import re
import sys

import course
from course import ROOT


def needs(lesson, keys):
    "Lessons and modules named in the part 'What you need' at the top."
    top = lesson.text.split("## ")[0]
    part = re.search(r"\*\*What you need.*?\n(.*?)(?=\n\*\*|\n```|\Z)", top, re.S)
    out = []
    for first, rest in re.findall(r"\b(?:lessons?|modules?|parts?)\s+(\d\d[a-z]?)((?:(?:,| and|, and| to)\s+\d\d[a-z]?)*)", part.group(1) if part else ""):
        for key in [first] + re.findall(r"\d\d[a-z]?", rest):
            hits = [key] if key in keys else [k for k in keys if k[:2] == key[:2]] if len(key) == 2 else []
            out += [k for k in hits if k < lesson.key or k[:2] != lesson.key[:2]]
    return [k for k in dict.fromkeys(out) if k != lesson.key]


SYMBOLS = {"alpha": "\u03b1", "beta": "\u03b2", "tau": "\u03c4", "omega": "\u03c9", "lambda": "\u03bb", "rho": "\u03c1",
           "pi": "\u03c0", "sigma": "\u03c3", "mu": "\u03bc", "varepsilon": "\u03b5", "Delta": "\u0394", "phi": "\u03c6",
           "times": "\u00d7", "chi": "\u03c7", "theta": "\u03b8", "gamma": "\u03b3", "delta": "\u03b4"}
DIGITS = {"^": "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079",
          "_": "\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089"}


def plain_math(tex):
    """Short LaTeX as readable text: '\\\\hat\\\\pi_0' becomes a pi with a small 0."""
    tex = re.sub(r"\\(?:hat|mathbf|boldsymbol|mathrm|text)(?![A-Za-z])\s*", "", tex)
    tex = re.sub(r"\\([A-Za-z]+)", lambda m: SYMBOLS.get(m.group(1), m.group(1)), tex)
    tex = re.sub(r"([_^])(\d|\{\d+\})",
                 lambda m: "".join(DIGITS[m.group(1)][int(d)] for d in m.group(2).strip("{}")), tex)
    return re.sub(r"[{}]", "", tex)


def plain(text):
    text = re.sub(r"\$([^$]*)\$", lambda m: plain_math(m.group(1)), text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return html.escape(re.sub(r"\*\*|\*|`", "", text), quote=False)


def learn_list(lesson):
    "What a lesson does: the headings of its steps."
    steps = [re.sub(r"^Step \d+\s*[.:]\s*", "", name) for name in lesson.sections if re.match(r"Step \d+", name)]
    return [plain(s[:1].upper() + s[1:]) for s in steps]


def collect():
    modules = course.modules()
    lessons = {l.key: l for m in modules for l in m.lessons}
    nodes, edges = [], []
    for m in modules:
        for l in m.lessons:
            nodes.append(dict(key=l.key, id=l.id, track=m.track, title=plain(l.title), topic=html.escape(m.heading, quote=False),
                              learn=learn_list(l), math=m.topic, lang=l.lang))
            edges += [{"from": lessons[k].id, "to": l.id, "kind": "dep"} for k in needs(l, list(lessons))]
    stages = [{"name": s, "ids": [l.id for m in modules if m.stage == s for l in m.lessons]} for s in dict.fromkeys(m.stage for m in modules)]
    return {"nodes": nodes, "edges": edges, "stages": stages}


def write(path):
    data = collect()
    page = (ROOT / "docs/_template.html").read_text(encoding="utf-8").replace("__DATA__", json.dumps(data, separators=(",", ":"), ensure_ascii=False))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(page, encoding="utf-8")
    print(f"{path.relative_to(ROOT)}: {len(data['nodes'])} lessons, {len(data['edges'])} links between them")


if __name__ == "__main__":
    if "--list" in sys.argv:
        for i, stage in enumerate(dict.fromkeys(m.stage for m in course.modules()), 1):
            print(f"\n{i}. {stage}")
            for m in course.modules():
                if m.stage == stage:
                    for l in m.lessons:
                        print(f"   {l.key:4s} {l.title}")
    elif "--check" in sys.argv:
        print(f"course map: {len(collect()['nodes'])} lessons can be read")
    else:
        write(ROOT / "html/index.html")
