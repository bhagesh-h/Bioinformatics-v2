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


def plain(text):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", re.sub(r"\$([^$]*)\$", r"\1", text))
    return html.escape(re.sub(r"\*\*|\*|`", "", text), quote=False)


def collect():
    modules = course.modules()
    lessons = {l.key: l for m in modules for l in m.lessons}
    nodes, edges = [], []
    for m in modules:
        for l in m.lessons:
            nodes.append(dict(key=l.key, id=l.id, track=m.track, title=plain(l.title), topic=html.escape(m.heading, quote=False),
                              desc=plain(l.question), math=m.topic, lang=l.lang, file=l.repo))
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
