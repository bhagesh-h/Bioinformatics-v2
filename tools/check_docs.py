#!/usr/bin/env python3
"""Fast consistency checks that need nothing but the standard library.

  1. every tool compiles
  2. every lesson has its finished page, a question and references
  3. every heading link and every link to a file leads somewhere
  4. every footnote has a definition
  5. the generated pages, tables and lists are up to date
  6. no formula is split so that the web pages would print it as raw code
  7. the home page of the site can be built
"""
import re
import subprocess
import sys

import course
from course import ROOT

DOCS = [ROOT / "README.md"] + sorted((ROOT / "docs").glob("*/*.md")) + sorted((ROOT / "modules").glob("*/README.md"))
fail = []


def slug(heading):
    return re.sub(r"\s", "-", re.sub(r"[^\w\s-]", "", heading.strip().lower()))


for tool in (ROOT / "tools").glob("*.py"):
    try:
        compile(tool.read_text(encoding="utf-8"), str(tool), "exec")
    except SyntaxError as e:
        fail.append(f"{tool.name}:{e.lineno}: {e.msg}")

for folder in sorted((ROOT / "modules").iterdir()):
    for lesson in [*folder.glob("*.ipynb"), *folder.glob("*.Rmd")]:
        if not lesson.with_suffix(".html").exists():
            fail.append(f"{lesson.relative_to(ROOT)}: the finished page is missing")
for module in course.modules():
    for lesson in module.lessons:
        if not lesson.question:
            fail.append(f"{lesson.repo}: no question at the top")
        if not lesson.section("References"):
            fail.append(f"{lesson.repo}: no references")

for path in DOCS:
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    name = path.relative_to(ROOT)
    heads = {slug(h) for h in re.findall(r"^#{1,6}\s+(.*)$", text, re.M)}
    titles = len(re.findall(r"^# .+$", text, re.M))
    if titles != 1:
        fail.append(f"{name}: {titles} page titles (lines starting with '# '), expected 1")
    # the converter of the site reads a formula line that starts with - + or * as a bullet point
    fail += [f"{name}: a formula line starts with - + or *: {m.group(1).strip()[:60]}" for m in re.finditer(r"\$\$(.+?)\$\$", text, re.S) if re.search(r"\n\s*[-+*] ", m.group(1))]
    fail += [f"{name}: heading link #{l} leads nowhere" for l in re.findall(r"\]\(#([^)]+)\)", text) if l not in heads]
    for target in re.findall(r"\]\(([^)\s]+)\)", text) + re.findall(r'src="([^"]+)"', text):
        if not re.match(r"^([a-z]+:|#)", target) and not (path.parent / target.split("#")[0]).exists():
            fail.append(f"{name}: {target} does not exist")
    used, defined = set(re.findall(r"\[\^([\w-]+)\](?!:)", text)), set(re.findall(r"^\[\^([\w-]+)\]:", text, re.M))
    fail += [f"{name}: footnote {f} has no definition" for f in used - defined]
    if re.search("[\u2013\u2014]", text) and "topics" not in str(name) and "references" not in str(name):
        fail.append(f"{name}: long dash found")

for command in (["tools/build_docs.py", "--check"], ["tools/build_site.py", "--check"]):
    done = subprocess.run([sys.executable, *command], cwd=ROOT, capture_output=True, text=True)
    print(done.stdout.strip())
    if done.returncode:
        fail.append(f"{' '.join(command)}: {done.stderr.strip() or 'out of date'}")

print(f"{len(DOCS)} pages checked, {len(fail)} problems")
print(*fail, sep="\n")
sys.exit(bool(fail))
